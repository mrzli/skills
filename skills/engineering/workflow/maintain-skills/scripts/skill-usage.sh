#!/usr/bin/env bash
# Summarize skill use recorded in local Claude Code and Codex transcripts.
#
# Relies on transcript layouts and records that Claude Code and Codex mostly do
# not document. The user accepted relying on them. Tested by
# scripts/tests/test_skill_usage.py.
# - Both keep *.jsonl files under ~/.claude/projects and ~/.codex/sessions, one
#   main session or background agent per file, with a timestamp on each record.
# - Claude Code documents that a background agent's file is in its session's
#   subagents folder, <project>/<session>/subagents/. The script takes every
#   file below that folder, at any depth, because workflow agents' files are
#   deeper, which the docs do not say.
# - Codex marks a background agent's file with "subagent" in the "session_meta"
#   record's payload.thread_source.
# - Claude Code records carry cwd. It reads "user" records' message.content
#   for <command-name> tags, and "assistant" records' tool_use blocks (name,
#   input; the Skill tool's input.skill).
# - Codex records the working directory once, in a "session_meta" record's
#   payload.cwd. It reads "response_item" records: user messages'
#   payload.content[].text for injected <skill><name> blocks, and tool calls
#   (payload.type ending in "call") through payload.input or payload.arguments.
set -euo pipefail

usage() { # [STATUS]: prints the usage to standard output for status 0, else to standard error
  local status=${1:-2}
  ((status == 0)) || exec 1>&2
  cat <<'EOF'
Usage: skill-usage.sh [--since YYYY-MM-DD] [--exclude-cwd PATH]... SKILLS_ROOT

Lists every skill under SKILLS_ROOT (directories containing SKILL.md) with:
  invoked        main sessions where the skill was invoked (slash command, $name,
                 or Skill tool)
  read           main sessions where the agent read the skill's SKILL.md without
                 invoking it
  agent_invoked  background agents (subagents) that invoked the skill
  agent_read     background agents that read its SKILL.md without invoking it
  last           date of the most recent invocation or read by either
Transcripts: ~/.claude/projects and ~/.codex/sessions (override with
CLAUDE_TRANSCRIPTS and CODEX_TRANSCRIPTS). Matching is by skill name only.
EOF
  exit "$status"
}

since=
excludes=()
while (($#)); do
  case $1 in
    --since) since=${2:?}; shift 2 ;;
    --exclude-cwd) excludes+=("$(realpath -m -- "${2:?}")"); shift 2 ;;
    -h|--help) usage 0 ;;
    -*) usage ;;
    *) break ;;
  esac
done
(($# == 1)) || usage
skills_root=$1
command -v jq >/dev/null || { printf 'jq is required\n' >&2; exit 1; }

mapfile -t skills < <(find "$skills_root" -name SKILL.md -printf '%h\n' | xargs -rn1 basename | sort -u)
((${#skills[@]})) || { printf 'No skills found under %s\n' "$skills_root" >&2; exit 1; }

claude_dir=${CLAUDE_TRANSCRIPTS:-$HOME/.claude/projects}
codex_dir=${CODEX_TRANSCRIPTS:-$HOME/.codex/sessions}

# Emits "kind<TAB>skill<TAB>date<TAB>cwd" for each transcript line that uses a skill.
extract='
  def skill_paths: [scan("([A-Za-z0-9_.-]+)/SKILL\\.md")[0]];
  def text_of: if type == "string" then . elif type == "array" then map(.text? // "") | join("\n") else "" end;
  (.timestamp // "")[0:10] as $date
  | (.cwd // .payload.cwd // "") as $cwd
  | (
      # Claude Code: slash commands, Skill tool, other tool calls reading SKILL.md
      (select(.type == "user") | .message.content | text_of
        | scan("<command-name>/?([^<]+)</command-name>")[0] | ["invoked", ., $date, $cwd]),
      (select(.type == "assistant") | .message.content[]? | select(.type == "tool_use")
        | if .name == "Skill" then ["invoked", .input.skill, $date, $cwd]
          elif (.name | IN("Read", "Bash", "Grep")) then (.input | tostring | skill_paths[] | ["read", ., $date, $cwd])
          else empty end),
      # Codex: injected <skill> blocks for $name, tool calls reading SKILL.md
      (select(.type == "response_item" and .payload.type == "message" and .payload.role == "user")
        | .payload.content | text_of
        | scan("<skill>\\s*<name>([^<]+)</name>")[0] | ["invoked", ., $date, $cwd]),
      (select(.type == "response_item" and ((.payload.type // "") | test("call$")))
        | (.payload.input // .payload.arguments // "") | tostring | skill_paths[] | ["read", ., $date, $cwd])
    )
  | @tsv'

{
  { find "$claude_dir" "$codex_dir" -name '*.jsonl' -print0 2>/dev/null || true; } |
    while IFS= read -r -d '' file; do
      session=${file##*/}
      # Codex records these once in session_meta; Claude records cwd on each line.
      mapfile -t meta < <(jq -r 'select(.type == "session_meta") | .payload | .thread_source // "", .cwd // ""' "$file" 2>/dev/null | head -n2)
      role=main
      if [[ ${meta[0]-} == subagent ]] ||
        [[ $file == "$claude_dir"* && ${file#"$claude_dir"} == */subagents/* ]]; then
        role=agent
      fi
      jq -r "$extract" "$file" 2>/dev/null |
        awk -F'\t' -v OFS='\t' -v s="$session" -v c="${meta[1]-}" -v r="$role" '{ if ($4 == "") $4 = c; print $1, $2, $3, $4, s, r }'
    done
} |
  awk -F'\t' -v OFS='\t' -v since="$since" -v excl="$(IFS=$'\n'; printf '%s' "${excludes[*]}")" \
    -v names="$(IFS=$'\n'; printf '%s' "${skills[*]}")" '
    BEGIN {
      n = split(names, list, "\n"); for (i = 1; i <= n; i++) known[list[i]] = 1
      m = split(excl, ex, "\n")
    }
    {
      kind = $1; skill = $2; date = $3; cwd = $4; session = $5; role = $6
      sub(/^.*:/, "", skill)
      if (!(skill in known) || (since != "" && date < since)) next
      for (i = 1; i <= m; i++) {
        if (ex[i] == "") continue
        sub_prefix = (ex[i] == "/") ? "/" : ex[i] "/"
        if (cwd == ex[i] || index(cwd, sub_prefix) == 1) next
      }
      seen[skill, kind, role, session] = 1
      if (date > last[skill]) last[skill] = date
    }
    END {
      for (key in seen) {
        split(key, part, SUBSEP)
        if (part[2] == "read" && (part[1], "invoked", part[3], part[4]) in seen) continue
        count[part[1], part[2], part[3]]++
      }
      print "skill", "invoked", "read", "agent_invoked", "agent_read", "last"
      for (i = 1; i <= n; i++) {
        s = list[i]
        print s, count[s, "invoked", "main"] + 0, count[s, "read", "main"] + 0,
          count[s, "invoked", "agent"] + 0, count[s, "read", "agent"] + 0,
          (s in last && last[s] != "" ? last[s] : "never")
      }
    }' |
  { IFS= read -r header; printf '%s\n' "$header"; sort -t$'\t' -k2,2n -k3,3n -k4,4n -k5,5n -k1,1; } |
  column -t -s$'\t'
