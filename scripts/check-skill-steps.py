#!/usr/bin/env python3
"""Block a push of skill changes whose required steps did not run.

AGENTS.md requires writing-skills, writing-text, and tidy-docs for every skill
change. Git runs this script before each push, as the pre-push hook that
scripts/sync-skills.sh configures. When the pushed commits change files under
skills/, the script looks in Claude Code's session logs for each of those skills
being loaded for this repository since the work began, and fails if one is
missing. It passes once all three are found, whatever else it could not read.

When the work began
    At the commit time of the newest commit changing skills/ that the remote
    already has and that is older than the first pushed skill change. In short:
    each push of skill changes needs the steps since the last skill change that
    was pushed before them.
    - Work before its own first commit counts, because the start is the previous
      skill change, not the first pushed commit.
    - The first pushed skill change is dated by its author time, which amending
      and rebasing keep. A skill change pushed from other work after it was
      written therefore does not move the start past the work's own steps.
    - Loads after the last pushed commit count, because a tidy-docs run that
      finds nothing to change makes no commit.
    - A push to a URL shows what the remote has only for refs that exist there.
      For a new ref, the branches known from all remotes stand in.
    - When no such commit is known, a load at any time counts.

What counts as a load
    A Skill tool call that succeeded, or the user's own slash command, made in
    this repository or one of its worktrees. Text that names a skill does not
    count. Neither does a fork's copy of an older load, which keeps the time of
    the original.

What it cannot detect
    - Whether a loaded skill was applied, or applied well.
    - Whether every skill change in a push had the steps. One load of each skill
      covers them all, however many changes the push holds and whenever each was
      made. A draft with an old author time moves the start back for all of them.
    - Which work a load belongs to. A load for other work in this repository
      counts when it falls after the start, such as one for a change in another
      worktree, or a run for the previous skill change after its last commit.
    - A step that ran before a skill change pushed from other work, including
      your own parallel work, when this work's first commit came after that one.
      The skill has to be loaded again.
    - Steps run in Codex, from a directory outside the repository, in a worktree
      that was outside the repository and is now removed, or in a session whose
      log was deleted. They count as missing.
    - A changed author time, or a push that skips the hook.
    - Whether a push from a checkout without this script changes skills. The hook
      blocks every such push.

Relies on Claude Code's session log format, which is undocumented. The user
accepted relying on it. Tested by scripts/tests/test_check_skill_steps.py.
    - Sessions and their subagents keep *.jsonl files, at any depth, under
      ~/.claude/projects, with one JSON object on each line.
    - "assistant" and "user" entries carry timestamp, cwd, and message.content.
    - A tool call is a "tool_use" block with id, name, and input, and the Skill
      tool's input.skill names the skill. Its result is a "tool_result" block
      with tool_use_id, and is_error when it failed.
    - A slash command is a "user" entry with origin.kind "human" whose content
      is text that starts with <command-message> and <command-name> tags.

To push once without this check, when the user decides to:
    git -c hook.skill-steps.enabled=false push
"""

import fnmatch
import json
import os
import re
import subprocess
import sys
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path

REQUIRED_SKILLS = ('writing-skills', 'writing-text', 'tidy-docs')

# The local ref is as the user gave it, so it may hold spaces.
PUSHED_REF = re.compile(r'.+ (?P<local_oid>[0-9a-f]+) \S+ (?P<remote_oid>[0-9a-f]+)')
SLASH_COMMAND = re.compile(
    r'\s*<command-message>[^<]*</command-message>\s*<command-name>/([^<]+)</command-name>')
MARKDOWN_PATH = re.compile(r'[^\s\'"`:;|&<>()=]+\.md\b')
AGENT_WORKTREE = re.compile(r'\.claude/worktrees/[^/]+/')


class CheckError(Exception):
    """The check could not run, so the push must not pass."""


@dataclass
class Evidence:
    """What the session logs show for this repository since the work began."""
    loaded: set[str] = field(default_factory=set)
    opened: set[str] = field(default_factory=set)
    files: int = 0
    recognized: int = 0
    in_repository: int = 0
    unrecognized: int = 0
    unreadable: list[str] = field(default_factory=list)


def git(*args):
    result = subprocess.run(['git', *args], capture_output=True, text=True)
    if result.returncode:
        raise CheckError(f'git {args[0]} failed: {result.stderr.strip()}')
    return result.stdout


def has_commit(oid):
    return subprocess.run(['git', 'cat-file', '-e', f'{oid}^{{commit}}'],
                          capture_output=True).returncode == 0


def work_start(remote, ref_lines):
    """Return when the pushed skill work began, or None without skill changes."""
    named_remote = remote in git('remote').splitlines()
    pushed, held = [], [f'--remotes={remote}'] if named_remote else []
    for line in ref_lines:
        ref = PUSHED_REF.fullmatch(line)
        if not ref:
            raise CheckError(f'Git described a pushed ref in an unknown form: {line}')
        local_oid, remote_oid = ref['local_oid'], ref['remote_oid']
        # An all-zero ID stands for a ref that is deleted or does not exist yet.
        if local_oid.strip('0') and has_commit(local_oid):
            pushed.append(local_oid)
        if remote_oid.strip('0') and has_commit(remote_oid):
            held.append(remote_oid)
        elif not named_remote:
            held.append('--remotes')
    if not pushed:
        return None
    written = git('log', '--full-history', '--format=%at', *pushed, '--not', *held,
                  '--', 'skills').split()
    if not written:
        return None
    first_written = datetime.fromtimestamp(min(map(int, written)), timezone.utc)
    previous = git('log', '-1', '--full-history', '--format=%ct',
                   f'--before={first_written.isoformat()}', *held, '--', 'skills').strip()
    return datetime.fromtimestamp(int(previous or 0), timezone.utc)


def tracked_markdown():
    """Return the tracked Markdown files, without symlinks."""
    entries = git('ls-files', '--stage', '-z', '*.md').split('\0')
    return {entry.split('\t', 1)[1] for entry in entries
            if entry and not entry.startswith('120000 ')}


def worktree_roots():
    fields = git('worktree', 'list', '--porcelain', '-z').split('\0')
    return [value.removeprefix('worktree ') for value in fields if value.startswith('worktree ')]


def is_inside(path, roots):
    return any(path == root or path.startswith(root + '/') for root in roots)


def relative_path(path, roots):
    """Return path relative to the worktree that holds it, or None outside all."""
    for root in sorted(roots, key=len, reverse=True):
        if path.startswith(root + '/'):
            # An agent's worktree may be removed by now, so Git no longer lists it.
            return AGENT_WORKTREE.sub('', path[len(root) + 1:], count=1)
    return None


def matching_files(pattern, tracked):
    """Return the tracked files that a shell pattern matches, where * stays within a name."""
    parts = pattern.split('/')
    return {path for path in tracked if len(path.split('/')) == len(parts)
            and all(map(fnmatch.fnmatchcase, path.split('/'), parts))}


def opened_files(tool_input, cwd, roots, tracked):
    """Return the tracked files that a tool call names, by path or by pattern."""
    named = ' '.join(value for key in ('file_path', 'command')
                     if isinstance(value := tool_input.get(key), str))
    opened = set()
    for token in MARKDOWN_PATH.findall(named):
        path = relative_path(os.path.normpath(os.path.join(cwd, token)), roots)
        if path in tracked:
            opened.add(path)
        # A bare *.md is usually a search filter, such as grep's --include=*.md.
        elif path and '*' in token and '/' in token:
            opened |= matching_files(path, tracked)
    return opened


def parse_fields(entry):
    """Return an entry's (time, cwd, content), or None for an unexpected form."""
    try:
        time = datetime.fromisoformat(entry['timestamp'])
        cwd, content = entry['cwd'], entry['message']['content']
    except (ValueError, KeyError, TypeError):
        return None
    if not isinstance(cwd, str) or time.tzinfo is None:
        return None
    return time, cwd, content


def slash_command(entry, content):
    """Return the command that the user typed in this entry, or None."""
    origin = entry.get('origin')
    by_user = isinstance(origin, dict) and origin.get('kind') == 'human'
    match = SLASH_COMMAND.match(content)
    return match[1] if match and by_user and not entry.get('isSidechain') else None


def scan_log(lines, start, roots, tracked, evidence):
    """Add what one session log shows to evidence."""
    calls = {}  # Skill calls that wait for their result, by ID.
    for line in lines:
        # Skip the other kinds of entries, some of them large, without parsing them.
        if b'"type":"assistant"' not in line and b'"type":"user"' not in line:
            continue
        try:
            entry = json.loads(line)
        except ValueError:
            # A running session may still be writing its last line.
            evidence.unrecognized += line.endswith(b'\n')
            continue
        if not isinstance(entry, dict) or entry.get('type') not in ('assistant', 'user'):
            continue
        fields = parse_fields(entry)
        if fields is None:
            evidence.unrecognized += 1
            continue
        evidence.recognized += 1
        time, cwd, content = fields
        if time < start or not is_inside(cwd, roots):
            continue
        evidence.in_repository += 1
        if isinstance(content, str):
            if command := slash_command(entry, content):
                evidence.loaded.add(command)
            continue
        for block in content if isinstance(content, list) else ():
            kind = block.get('type') if isinstance(block, dict) else None
            if kind == 'tool_use' and isinstance(block.get('input'), dict):
                evidence.opened |= opened_files(block['input'], cwd, roots, tracked)
                if block.get('name') == 'Skill':
                    skill = block['input'].get('skill')
                    if isinstance(skill, str):
                        calls[block.get('id')] = skill
                    else:
                        evidence.unrecognized += 1
            elif kind == 'tool_result' and not block.get('is_error'):
                if skill := calls.get(block.get('tool_use_id')):
                    evidence.loaded.add(skill)


def read_logs(projects, start, roots, tracked):
    if not projects.is_dir():
        raise CheckError(f"Claude Code's session logs were not found at {projects}.")
    evidence = Evidence()

    def note(error):
        evidence.unreadable.append(f'{error.filename}: {error.strerror}')

    for directory, _, names in os.walk(projects, onerror=note):
        for name in names:
            path = os.path.join(directory, name)
            try:
                # A log last written before the work began holds nothing newer.
                if not name.endswith('.jsonl') or os.stat(path).st_mtime < start.timestamp():
                    continue
                with open(path, 'rb') as log:
                    evidence.files += 1
                    scan_log(log, start, roots, tracked, evidence)
            except OSError as error:
                note(error)
    return evidence


def log_problems(evidence, projects):
    """Say why the logs may not show steps that did run."""
    problems = []
    if evidence.unreadable:
        problems.append('Some session logs could not be read: ' + '; '.join(evidence.unreadable))
    if evidence.files and not evidence.recognized:
        problems.append(f'The format of the session logs under {projects} was not recognized. '
                        'Claude Code may have changed it, and this script then needs an update.')
    elif evidence.unrecognized:
        problems.append(f'{evidence.unrecognized} session log entries were not in the expected '
                        'format. Claude Code may have changed it.')
    if not evidence.in_repository and not problems:
        problems.append(f'The logs under {projects} show no Claude Code session in this '
                        'repository since then.')
    return problems


def main():
    remote = sys.argv[1]
    start = work_start(remote, sys.stdin.read().splitlines())
    if start is None:
        return 0

    projects = Path.home() / '.claude/projects'
    tracked = tracked_markdown()
    evidence = read_logs(projects, start, worktree_roots(), tracked)
    since = f'{start.astimezone():%Y-%m-%d %H:%M:%S}'

    unopened = sorted(tracked - evidence.opened)
    if unopened:
        print(f'Warning: these Markdown files seem not to have been opened since {since}, '
              'although tidy-docs covers the whole repository. This does not block the push.',
              *(f'  {path}' for path in unopened), sep='\n', file=sys.stderr)

    missing = [skill for skill in REQUIRED_SKILLS if skill not in evidence.loaded]
    if not missing:
        return 0
    print('Push blocked: it changes files under skills/, but these required skills were not '
          f'loaded for this repository since {since}, when the work began:',
          *(f'  {skill}' for skill in missing),
          *log_problems(evidence, projects),
          'Load each one in Claude Code, apply writing-skills and writing-text to the changed '
          'skills, and run tidy-docs with its default scope. Commit any edits and push again.',
          'Only Claude Code sessions count. Codex logs are not supported.',
          'If the steps did run, ask the user before skipping this check. The comment at the top '
          'of scripts/check-skill-steps.py says what it cannot detect.',
          sep='\n', file=sys.stderr)
    return 1


if __name__ == '__main__':
    try:
        sys.exit(main())
    except CheckError as error:
        sys.exit(f'Push blocked: the check for required skill steps could not run. {error}')
