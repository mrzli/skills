#!/usr/bin/env bash
# Check which skills a fresh agent loads for requests that do not name a skill.
#
# Relies on output that neither Claude Code nor Codex documents. The user
# accepted relying on it. Tested by scripts/tests/test_routing_test.py.
# - Claude Code stream-json: the "skills" field of the system/init event (the
#   event is documented, the field is not); the "skill" field of the Skill
#   tool's tool_use input (the tool is documented, its input is not); and
#   skill content injected inside <skill><name>NAME</name> tags; and SKILL.md
#   paths in the tool_use input of other tools, such as Read.
# - Codex "exec --json": SKILL.md paths appearing in item records. The JSONL
#   stream, its item.* events, and command_execution items with command text
#   are documented, but how file reads appear in them is not. That warnings
#   arrive as items of type "error" is not documented either.
# A run that failed is recognized by documented output: Claude's result record
# with is_error, whose subtype error_max_budget_usd marks a stop at the budget,
# or a Claude run with no result record, and Codex's turn.failed event.
set -euo pipefail

usage() { # [STATUS]: prints the usage to standard output for status 0, else to standard error
  local status=${1:-2}
  ((status == 0)) || exec 1>&2
  cat <<'EOF'
Usage: routing-test.sh [--agent claude|codex] [--budget USD] [--allow-api-key] CASES_FILE

CASES_FILE is tab-separated, one case per line, with "#" comments allowed:
  PROJECT_DIR<TAB>EXPECTED<TAB>REQUEST
EXPECTED is a comma-separated list. A plain name is an acceptable skill, at
least one of which must load. A name prefixed with "!" must not load.
"none" means no skill should load.

Each request runs once in a fresh, unsaved session. When PROJECT_DIR is a Git
repository, the run uses a temporary detached worktree of its HEAD, removed
afterward. Claude runs in dontAsk mode and is offered only Bash, Read, Skill,
ToolSearch, WebSearch, and WebFetch, with no MCP tools. So the agent can look at
the project and load the skills it would use, but it cannot edit files with a
tool, start agents, message sessions, or schedule work. Calls that need
permission, such as Bash commands that are not read-only, are denied unless the
user's or the project's settings allow them. Codex runs use a read-only
sandbox. It does not cover commands that the user's Codex rules allow, MCP
servers, apps, or web search.
Prints each case with the skills the agent invoked or read and a verdict:
  pass     an expected skill loaded (or nothing loaded for "none")
  missed   an expected skill did not load
  extra    a skill loaded when "none" was expected, or a "!" skill loaded
  absent   no expected skill was available to the agent (Claude only)
  error    no usable run: the project folder is missing, the run produced no
           agent output (such as when it could not reach the model), it failed
           partway (such as on a rate limit), or a Claude run ended without a
           result (such as after a crash)
A Claude run stopped by --budget has not failed and is judged as usual.
Runs use the skills installed for the agent, not the copies in this repository.
Claude runs stop if ANTHROPIC_API_KEY is set, since it would bill the API
instead of the subscription, unless --allow-api-key is given.
Raw output is kept in a temporary directory, printed at the end.
EOF
  exit "$status"
}

agent=claude
budget=0.50
allow_api_key=false
while (($#)); do
  case $1 in
    --agent) agent=${2:?}; shift 2 ;;
    --budget) budget=${2:?}; shift 2 ;;
    --allow-api-key) allow_api_key=true; shift ;;
    -h|--help) usage 0 ;;
    -*) usage ;;
    *) break ;;
  esac
done
(($# == 1)) || usage
[[ $agent == claude || $agent == codex ]] || usage
cases=$1
command -v jq >/dev/null || { printf 'jq is required\n' >&2; exit 1; }
command -v "$agent" >/dev/null || { printf '%s is not installed\n' "$agent" >&2; exit 1; }

if [[ $agent == claude && -n ${ANTHROPIC_API_KEY:-} && $allow_api_key == false ]]; then
  printf 'ANTHROPIC_API_KEY is set, so runs would bill the API. Unset it or pass --allow-api-key.\n' >&2
  exit 1
fi

out_dir=$(mktemp -d "${TMPDIR:-/tmp}/routing-test.XXXXXX")

run_case() {
  local dir=$1 request=$2 log=$3 work=$1 tree=
  if git -C "$dir" rev-parse --is-inside-work-tree >/dev/null 2>&1; then
    tree=$out_dir/tree-$n
    git -C "$dir" worktree add --quiet --detach "$tree" HEAD >/dev/null 2>&1 && work=$tree || tree=
  fi
  if [[ $agent == claude ]]; then
    (cd "$work" && claude -p "$request" --permission-mode dontAsk \
      --no-session-persistence --output-format stream-json --verbose \
      --max-budget-usd "$budget" --tools "Bash,Read,Skill,ToolSearch,WebSearch,WebFetch" \
      --disallowedTools "mcp__*" </dev/null) >"$log" 2>&1 || true
  else
    codex exec -C "$work" -s read-only --ephemeral --skip-git-repo-check --json "$request" \
      </dev/null >"$log" 2>&1 || true
  fi
  if [[ -n $tree ]]; then
    git -C "$dir" worktree remove --force "$tree" >/dev/null 2>&1 || true
  fi
}

# Skills named by Skill tool calls, injected <skill> blocks, or SKILL.md paths in tool input.
loaded_skills() {
  jq -R -r '
    fromjson? // empty
    | [
        (.. | objects | select(.type? == "tool_use" and .name? == "Skill") | .input.skill?),
        (tostring | scan("<skill>\\s*<name>([^<]+)</name>")[0]),
        (.. | objects | select(.type? == "tool_use" and .name? != "Skill") | .input | tostring
          | scan("([A-Za-z0-9_.-]+)/SKILL\\.md")[0]),
        (select(.type? | tostring | test("item")) | tostring | scan("([A-Za-z0-9_.-]+)/SKILL\\.md")[0])
      ]
    | .[] | select(. != null) | sub("^.*:"; "")' "$1" | sort -u | paste -sd, -
}

# Succeeds when the log holds output from the agent itself, not only session
# events or errors.
has_agent_output() {
  jq -e -R -n --arg agent "$agent" '
    any(inputs | fromjson? | objects;
      if $agent == "claude" then .type == "assistant" and .error == null
      else (.type | tostring | startswith("item.")) and .item.type? != "error"
      end)' "$1" >/dev/null
}

# Succeeds when the log reports that the run failed, or, for Claude, holds no
# result record. Claude's stop at the budget
# is part of the test's design, so it is not a failure.
run_failed() {
  jq -e -R -n --arg agent "$agent" '
    [inputs | fromjson? | objects] |
    if $agent == "claude" then
      map(select(.type == "result"))
      | length == 0 or any(.is_error == true and .subtype != "error_max_budget_usd")
    else any(.type == "turn.failed")
    end' "$1" >/dev/null
}

# Skills the session offered the agent, from Claude's init event. Empty for Codex.
available_skills() {
  jq -r 'select(.type? == "system" and .subtype? == "init") | .skills[]? | sub("^.*:"; "")' "$1" 2>/dev/null | sort -u | paste -sd, -
}

# Prints the verdict for the EXPECTED list, the LOADED skills, and the run's LOG.
judge() {
  local expected=$1 loaded=$2 log=$3 verdict=pass name skill available
  local -a names=() wanted=() forbidden=()
  if [[ $expected != none ]]; then
    IFS=, read -ra names <<<"$expected"
    for name in "${names[@]}"; do
      [[ $name == !* ]] && forbidden+=("${name#!}") || wanted+=("$name")
    done
  fi
  if [[ $expected == none ]]; then
    [[ -n $loaded ]] && verdict=extra
  elif ((${#wanted[@]})); then
    verdict=missed
    available=$(available_skills "$log")
    if [[ -n $available ]]; then
      verdict=absent
      for skill in "${wanted[@]}"; do
        [[ ",$available," == *",$skill,"* ]] && verdict=missed
      done
    fi
    for skill in "${wanted[@]}"; do
      [[ ",$loaded," == *",$skill,"* ]] && verdict=pass
    done
  fi
  for skill in "${forbidden[@]}"; do
    [[ ",$loaded," == *",$skill,"* ]] && verdict=extra
  done
  printf '%s\n' "$verdict"
}

n=0
printf 'case\texpected\tloaded\tverdict\trequest\n' >"$out_dir/results.tsv"
while IFS=$'\t' read -r dir expected request || [[ -n ${dir:-} ]]; do
  [[ -z ${dir:-} || $dir == \#* ]] && continue
  dir=${dir/#\~/$HOME}
  n=$((n + 1))
  log=$out_dir/case-$n.jsonl
  if [[ -d $dir ]]; then
    printf 'Running case %d in %s\n' "$n" "$dir" >&2
    run_case "$dir" "$request" "$log"
  else
    printf 'Case %d: no project folder %s\n' "$n" "$dir" >&2
    : >"$log"
  fi
  if has_agent_output "$log" && ! run_failed "$log"; then
    loaded=$(loaded_skills "$log")
    verdict=$(judge "$expected" "$loaded" "$log")
  else
    loaded= verdict=error
  fi
  printf '%d\t%s\t%s\t%s\t%s\n' "$n" "$expected" "${loaded:--}" "$verdict" "${request:0:60}" >>"$out_dir/results.tsv"
done <"$cases"

column -t -s$'\t' "$out_dir/results.tsv"
printf '\nRaw output: %s\n' "$out_dir"
