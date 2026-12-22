import json
import os
import shutil
import subprocess
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path


SCRIPTS = Path(__file__).resolve().parents[1]
REQUIRED = ('writing-skills', 'writing-text', 'tidy-docs')
ZERO = '0' * 40
# The remote's last skill change. Other times are minutes from it.
BASE = datetime(2026, 12, 1, 12, 0, tzinfo=timezone.utc)


def at(minutes):
    return BASE + timedelta(minutes=minutes)


class LogEntries:
    """Builds session log entries in the format that Claude Code writes."""

    def __init__(self, cwd):
        self.cwd = str(cwd)
        self.calls = 0

    def entry(self, kind, minutes, content, **fields):
        return {'parentUuid': None, 'type': kind, 'timestamp': at(minutes).isoformat(),
                'cwd': self.cwd, 'message': {'content': content}, **fields}

    def call(self, minutes, name, tool_input, is_error=False, result=True):
        self.calls += 1
        call_id = f'toolu_{self.calls}'
        entries = [self.entry('assistant', minutes, [
            {'type': 'tool_use', 'id': call_id, 'name': name, 'input': tool_input}])]
        if result:
            entries.append(self.entry('user', minutes, [
                {'type': 'tool_result', 'tool_use_id': call_id, 'content': 'result',
                 **({'is_error': True} if is_error else {})}]))
        return entries

    def loads(self, minutes, *skills, **options):
        return [entry for skill in skills
                for entry in self.call(minutes, 'Skill', {'skill': skill}, **options)]

    def typed(self, minutes, skill, kind='human', **fields):
        text = f'<command-message>{skill}</command-message>\n<command-name>/{skill}</command-name>'
        return self.entry('user', minutes, text, origin={'kind': kind}, **fields)


class CheckSkillStepsTests(unittest.TestCase):
    """Pushes from a temporary repository, with session logs under a temporary HOME."""

    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.base = Path(temp.name).resolve()
        self.home = self.base / 'home'
        self.projects = self.home / '.claude/projects'
        self.projects.mkdir(parents=True)
        self.global_config = self.base / 'gitconfig'
        self.global_config.write_text(
            '[user]\n\tname = Test\n\temail = test@example.com\n[init]\n\tdefaultBranch = master\n')
        self.env = {key: value for key, value in os.environ.items() if not key.startswith('GIT_')}
        self.env |= {'HOME': str(self.home), 'GIT_CONFIG_GLOBAL': str(self.global_config),
                     'GIT_CONFIG_NOSYSTEM': '1'}
        self.remote = self.base / 'remote.git'
        self.repo = self.base / 'repo'
        self.git('init', '--quiet', '--bare', str(self.remote), cwd=self.base)
        self.git('init', '--quiet', str(self.repo), cwd=self.base)
        self.git('remote', 'add', 'origin', str(self.remote))
        (self.repo / 'scripts').mkdir()
        for name in ('check-skill-steps.py', 'sync-skills.sh'):
            shutil.copy2(SCRIPTS / name, self.repo / 'scripts')
        (self.repo / '.gitignore').write_text('/.agents/skills/\n/.claude/\n')
        self.commit(0, 'skills/docs/example/SKILL.md')
        self.git('push', '--quiet', 'origin', 'master')
        self.log = LogEntries(self.repo)

    def run_command(self, *command, cwd=None, env=None, **options):
        return subprocess.run(command, cwd=cwd or self.repo, env=env or self.env,
                              capture_output=True, text=True, **options)

    def git(self, *args, cwd=None, env=None):
        result = self.run_command('git', *args, cwd=cwd, env=env)
        self.assertEqual(result.returncode, 0, result.stderr)
        return result.stdout.strip()

    def commit(self, minutes, path, cwd=None, committed=None):
        """Commit a change of path, written at minutes and optionally rebased later."""
        file = (cwd or self.repo) / path
        file.parent.mkdir(parents=True, exist_ok=True)
        with file.open('a') as text:
            text.write(f'{minutes}\n')
        self.git('add', '.', cwd=cwd)
        self.git('commit', '--quiet', '-m', path, cwd=cwd, env={
            **self.env, 'GIT_AUTHOR_DATE': at(minutes).isoformat(),
            'GIT_COMMITTER_DATE': at(minutes if committed is None else committed).isoformat()})

    def write_log(self, entries, name='-repo/session.jsonl', tail=''):
        path = self.projects / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(''.join(json.dumps(entry, separators=(',', ':')) + '\n'
                                for entry in entries) + tail)
        return path

    def check(self, remote='origin', local='refs/heads/master', local_oid=None, remote_oid=None):
        """Run the script with the input that Git gives it for a push."""
        if local_oid is None:
            local_oid = self.git('rev-parse', local)
        if remote_oid is None:
            remote_oid = self.git('rev-parse', 'origin/master')
        return self.run_command(
            str(self.repo / 'scripts/check-skill-steps.py'), remote, str(self.remote),
            input=f'{local} {local_oid} refs/heads/master {remote_oid}\n')

    def assert_blocked(self, result, *missing):
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertIn('Push blocked', result.stderr)
        named = result.stderr.split('Push blocked')[1].splitlines()
        self.assertEqual([line.strip() for line in named if line.startswith('  ')], list(missing))

    def assert_passes(self, result):
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertNotIn('Push blocked', result.stderr)

    # What needs the steps

    def test_push_without_skill_changes_passes_without_logs(self):
        shutil.rmtree(self.projects)
        self.commit(10, 'README.md')
        result = self.check()
        self.assert_passes(result)
        self.assertEqual(result.stderr, '')

    def test_deleting_a_branch_passes(self):
        self.assert_passes(self.check(local_oid=ZERO))

    def test_skill_changes_the_remote_has_on_another_branch_pass(self):
        self.commit(10, 'skills/new/SKILL.md')
        self.git('push', '--quiet', 'origin', 'master:other')
        self.assert_passes(self.check())

    def test_new_branch_with_a_skill_change_needs_the_steps(self):
        self.commit(10, 'skills/new/SKILL.md')
        self.assert_blocked(self.check(remote_oid=ZERO), *REQUIRED)

    def test_push_to_a_url_compares_with_the_ref_on_the_remote(self):
        self.commit(10, 'skills/new/SKILL.md')
        self.write_log(self.log.loads(-5, *REQUIRED))
        self.assert_blocked(self.check(remote=str(self.remote)), *REQUIRED)

    def test_new_branch_pushed_to_a_url_compares_with_the_known_remotes(self):
        url = str(self.remote)
        self.assert_passes(self.check(remote=url, remote_oid=ZERO))
        self.commit(10, 'skills/new/SKILL.md')
        self.write_log(self.log.loads(-5, *REQUIRED))
        self.assert_blocked(self.check(remote=url, remote_oid=ZERO), *REQUIRED)

    def test_remote_commit_unknown_here_is_ignored(self):
        self.commit(10, 'skills/new/SKILL.md')
        self.assert_blocked(self.check(remote_oid='1' * 40), *REQUIRED)

    def test_local_ref_may_contain_spaces(self):
        self.commit(10, 'skills/new/SKILL.md')
        oid = self.git('rev-parse', 'master')
        self.assert_blocked(self.check(local='HEAD^{/new skill}', local_oid=oid), *REQUIRED)

    def test_unknown_input_from_git_blocks(self):
        result = self.check(local_oid='unknown')
        self.assertEqual(result.returncode, 1)
        self.assertIn('unknown form', result.stderr)

    # Which loads count

    def test_skill_calls_and_the_users_slash_commands_count(self):
        self.commit(10, 'skills/new/SKILL.md')
        self.write_log(self.log.loads(5, 'writing-skills'))
        self.write_log(self.log.loads(6, 'writing-text'), '-repo/session/subagents/agent-a.jsonl')
        self.assert_blocked(self.check(), 'tidy-docs')
        self.write_log([self.log.typed(12, 'tidy-docs')], '-repo/other.jsonl')
        self.assert_passes(self.check())

    def test_text_about_a_skill_does_not_count(self):
        self.commit(10, 'skills/new/SKILL.md')
        tag = '<command-message>tidy-docs</command-message>\n<command-name>/tidy-docs</command-name>'
        self.write_log([
            self.log.entry('user', 5, f'Run tidy-docs. {tag}', origin={'kind': 'human'}),
            self.log.typed(5, 'tidy-docs', isSidechain=True),
            self.log.typed(5, 'tidy-docs', kind='peer'),
            self.log.entry('assistant', 5, [{'type': 'text', 'text': tag}]),
            *self.log.call(5, 'Bash', {'command': 'cat skills/docs/tidy-docs/SKILL.md'}),
            *self.log.loads(5, 'other:tidy-docs', 'writing-skills', 'writing-text'),
        ])
        self.assert_blocked(self.check(), 'tidy-docs')

    def test_failed_and_unfinished_loads_do_not_count(self):
        self.commit(10, 'skills/new/SKILL.md')
        self.write_log([*self.log.loads(5, 'writing-skills', is_error=True),
                        *self.log.loads(5, 'writing-text', result=False),
                        *self.log.loads(5, 'tidy-docs')])
        self.assert_blocked(self.check(), 'writing-skills', 'writing-text')

    def test_older_loads_copied_into_a_forks_log_do_not_count(self):
        self.commit(10, 'skills/new/SKILL.md')
        self.write_log([*self.log.loads(-5, *REQUIRED), *self.log.loads(5, 'writing-text')],
                       '-repo/session/subagents/agent-fork.jsonl')
        self.assert_blocked(self.check(), 'writing-skills', 'tidy-docs')

    def test_only_loads_in_this_repository_count(self):
        self.commit(10, 'skills/new/SKILL.md')
        self.write_log(LogEntries(f'{self.repo}-other').loads(5, *REQUIRED))
        self.assert_blocked(self.check(), *REQUIRED)

    def test_loads_in_worktrees_count(self):
        self.commit(10, 'skills/new/SKILL.md')
        outside = self.base / 'worktree'
        self.git('worktree', 'add', '--quiet', str(outside))
        removed = self.repo / '.claude/worktrees/agent-a'
        self.write_log([*LogEntries(outside).loads(5, 'writing-skills', 'writing-text'),
                        *LogEntries(removed).loads(5, 'tidy-docs')])
        self.assert_passes(self.check())

    # When the work began

    def test_a_push_without_skill_changes_does_not_move_the_start(self):
        self.write_log(self.log.loads(5, *REQUIRED))
        self.commit(8, 'README.md')
        self.git('push', '--quiet', 'origin', 'master')
        self.commit(10, 'skills/new/SKILL.md')
        self.assert_passes(self.check())

    def test_a_skill_change_pushed_after_the_work_was_written_does_not_move_the_start(self):
        self.write_log(self.log.loads(5, *REQUIRED))
        self.commit(20, 'skills/theirs/SKILL.md')
        self.git('push', '--quiet', 'origin', 'master')
        self.commit(10, 'skills/new/SKILL.md', committed=30)
        self.assert_passes(self.check())

    def test_the_first_of_several_skill_changes_decides_the_start(self):
        self.write_log(self.log.loads(5, *REQUIRED))
        self.commit(20, 'skills/theirs/SKILL.md')
        self.git('push', '--quiet', 'origin', 'master')
        self.commit(10, 'skills/new/SKILL.md', committed=30)
        self.commit(35, 'skills/new/SKILL.md')
        self.assert_passes(self.check())

    def test_each_push_of_skill_changes_needs_the_steps(self):
        self.write_log(self.log.loads(5, *REQUIRED))
        self.commit(10, 'skills/new/SKILL.md')
        self.assert_passes(self.check())
        self.git('push', '--quiet', 'origin', 'master')
        self.commit(20, 'skills/new/SKILL.md')
        self.assert_blocked(self.check(), *REQUIRED)

    # Logs that cannot be used

    def test_missing_logs_block(self):
        self.commit(10, 'skills/new/SKILL.md')
        shutil.rmtree(self.projects)
        result = self.check()
        self.assertEqual(result.returncode, 1)
        self.assertIn('were not found at', result.stderr)

    def test_no_session_in_the_repository_blocks_and_says_so(self):
        self.commit(10, 'skills/new/SKILL.md')
        result = self.check()
        self.assert_blocked(result, *REQUIRED)
        self.assertIn('show no Claude Code session in this repository', result.stderr)
        self.assertIn('Codex logs are not supported', result.stderr)

    def test_unrecognized_formats_block_and_say_so(self):
        self.commit(10, 'skills/new/SKILL.md')
        for entries, message in (
                ([{'kind': 'assistant', 'skill': 'tidy-docs'}], 'was not recognized'),
                ([{'type': 'assistant', 'time': 5}], 'was not recognized'),
                ([*self.log.loads(5, 'tidy-docs'), {'type': 'assistant'}], '1 session log entries'),
                (self.log.call(5, 'Skill', {'name': 'tidy-docs'}), '1 session log entries')):
            with self.subTest(entries=entries):
                self.write_log(entries)
                result = self.check()
                self.assertEqual(result.returncode, 1)
                self.assertIn(message, result.stderr)

    @unittest.skipIf(os.geteuid() == 0, 'root can read every file')
    def test_unreadable_log_blocks_and_is_named(self):
        self.commit(10, 'skills/new/SKILL.md')
        path = self.write_log(self.log.loads(5, *REQUIRED))
        path.chmod(0)
        result = self.check()
        self.assert_blocked(result, *REQUIRED)
        self.assertIn(str(path), result.stderr)

    def test_a_last_line_still_being_written_is_no_format_problem(self):
        self.commit(10, 'skills/new/SKILL.md')
        self.write_log(self.log.loads(5, 'tidy-docs'), tail='{"type":"assistant","timest')
        result = self.check()
        self.assert_blocked(result, 'writing-skills', 'writing-text')
        self.assertNotIn('expected format', result.stderr)

    # The warning about Markdown files

    def test_unopened_markdown_files_are_listed_without_blocking(self):
        names = ('read', 'shown', 'matched', 'old', 'unopened')
        for name in names:
            self.commit(10, f'skills/{name}/SKILL.md')
        self.commit(10, 'README.md')
        (self.repo / 'link.md').symlink_to('README.md')
        self.commit(10, 'notes.txt')
        worktree = self.repo / '.claude/worktrees/agent-a'
        self.write_log([
            *self.log.loads(5, *REQUIRED),
            *self.log.call(-5, 'Read', {'file_path': f'{self.repo}/skills/old/SKILL.md'}),
            *self.log.call(5, 'Read', {'file_path': f'{worktree}/skills/read/SKILL.md'}),
            *self.log.call(5, 'Bash', {'command': "sed -n '1,9p' skills/shown/SKILL.md; ls"}),
            *self.log.call(5, 'Bash', {'command': 'cat skills/match*/SKILL.md'}),
            *self.log.call(5, 'Bash', {'command': 'grep -r --include=*.md word .'}),
        ])
        result = self.check()
        self.assert_passes(result)
        listed = [line.strip() for line in result.stderr.splitlines() if line.startswith('  ')]
        self.assertEqual(listed, ['README.md', 'skills/docs/example/SKILL.md',
                                  'skills/old/SKILL.md', 'skills/unopened/SKILL.md'])

    # The hook that sync-skills.sh sets

    def sync(self, *args):
        result = self.run_command('bash', 'scripts/sync-skills.sh', *args)
        self.assertEqual(result.returncode, 0, result.stderr)
        return result.stdout

    def test_sync_sets_the_hook_once_in_the_local_configuration_only(self):
        global_config = self.global_config.read_text()
        self.assertIn('hook.skill-steps', self.sync())
        local_config = (self.repo / '.git/config').read_text()
        self.assertEqual(self.git('config', 'get', '--local', '--all', 'hook.skill-steps.event'),
                         'pre-push')
        self.assertEqual(self.sync(), '')
        self.assertEqual((self.repo / '.git/config').read_text(), local_config)
        self.assertEqual(self.global_config.read_text(), global_config)

    def test_user_sync_sets_no_hook(self):
        self.sync('--user')
        self.assertNotIn('hook', (self.repo / '.git/config').read_text())

    def test_sync_in_a_copy_inside_another_repository_sets_no_hook(self):
        copy = self.repo / 'copy'
        shutil.copytree(self.repo / 'scripts', copy / 'scripts')
        shutil.copytree(self.repo / 'skills', copy / 'skills')
        result = self.run_command('bash', str(copy / 'scripts/sync-skills.sh'))
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertNotIn('hook', (self.repo / '.git/config').read_text())

    def test_git_push_runs_the_check_beside_a_global_hook(self):
        ran = self.base / 'global-hook-ran'
        with self.global_config.open('a') as config:
            config.write(f'[hook "other"]\n\tevent = pre-push\n\tcommand = touch {ran}; :\n')
        self.sync()
        before = self.git('rev-parse', 'master', cwd=self.remote)
        self.commit(10, 'skills/new/SKILL.md')

        blocked = self.run_command('git', 'push', 'origin', 'master')
        self.assertNotEqual(blocked.returncode, 0)
        self.assertIn('Push blocked', blocked.stderr)
        self.assertEqual(self.git('rev-parse', 'master', cwd=self.remote), before)
        self.assertTrue(ran.exists())

        ran.unlink()
        self.write_log(self.log.loads(15, *REQUIRED))
        passed = self.run_command('git', 'push', 'origin', 'master')
        self.assertEqual(passed.returncode, 0, passed.stderr)
        self.assertEqual(self.git('rev-parse', 'master', cwd=self.remote),
                         self.git('rev-parse', 'master'))
        self.assertTrue(ran.exists())

    def test_git_push_from_a_checkout_without_the_script_is_blocked_with_a_reason(self):
        self.sync()
        (self.repo / 'scripts/check-skill-steps.py').unlink()
        self.commit(10, 'notes.txt')
        blocked = self.run_command('git', 'push', 'origin', 'master')
        self.assertNotEqual(blocked.returncode, 0)
        self.assertIn('this checkout has no scripts/check-skill-steps.py', blocked.stderr)

    def test_sync_says_when_git_does_not_support_configured_hooks(self):
        tools = self.base / 'bin'
        tools.mkdir()
        stub = tools / 'git'
        stub.write_text('#!/bin/sh\ncase " $* " in *" hook list "*) exit 129 ;; esac\n'
                        f'exec {shutil.which("git")} "$@"\n')
        stub.chmod(0o755)
        result = self.run_command('bash', 'scripts/sync-skills.sh', env={
            **self.env, 'PATH': f'{tools}:{self.env["PATH"]}'})
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('does not support hooks in its configuration', result.stderr)
        self.assertNotIn('skill-steps', (self.repo / '.git/config').read_text())

    def test_git_push_from_a_worktree_runs_the_check(self):
        self.sync()
        worktree = self.base / 'worktree'
        self.git('worktree', 'add', '--quiet', '-b', 'work', str(worktree))
        self.commit(10, 'skills/new/SKILL.md', cwd=worktree)
        blocked = self.run_command('git', 'push', 'origin', 'work', cwd=worktree)
        self.assertNotEqual(blocked.returncode, 0)
        self.assertIn('Push blocked', blocked.stderr)
        self.write_log(LogEntries(worktree).loads(5, *REQUIRED))
        passed = self.run_command('git', 'push', 'origin', 'work', cwd=worktree)
        self.assertEqual(passed.returncode, 0, passed.stderr)


if __name__ == '__main__':
    unittest.main()
