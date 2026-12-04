#!/usr/bin/env bash
# Print the local time for a queue entry, and the whole minutes since an earlier one.
set -euo pipefail

usage() {
  cat >&2 <<'EOF'
Usage: queue-time.sh [SINCE]

Prints the current local time as YYYY-MM-DD HH:MM, for an item's start or
integration time in the queue. With SINCE, an earlier time that date -d can
parse, such as YYYY-MM-DD HH:MM, it also prints the whole minutes since SINCE:
  2026-12-04 03:40, 29 min since 2026-12-04 03:11

Reads the clock only. It never edits the queue file.
EOF
  exit "${1:-2}"
}

fail() { printf '%s\n' "$*" >&2; exit 1; }

case ${1:-} in
  -h|--help) usage 0 ;;
  --) shift ;;
  -*) usage ;;
esac
(($# <= 1)) || usage

# Read the clock once, so the time and the elapsed minutes come from the same reading.
now=$(date +%s)
stamp=$(date -d "@$now" +'%Y-%m-%d %H:%M')

if (($# == 0)); then
  printf '%s\n' "$stamp"
  exit 0
fi

[[ -n $1 ]] || fail "SINCE is empty"
since=$(date -d "$1" +%s 2>/dev/null) || fail "Cannot parse SINCE: $1"
(( since <= now )) || fail "SINCE lies in the future: $1"
since_stamp=$(date -d "@$since" +'%Y-%m-%d %H:%M')
printf '%s, %d min since %s\n' "$stamp" $(( (now - since) / 60 )) "$since_stamp"
