#!/usr/bin/env bash
# Suggest codenames that are free for a new project, or check whether given names are free.
set -euo pipefail

# gh lists 30 repositories unless told otherwise. This limit is meant to cover all of an owner's.
limit=100000

usage() {
  cat >&2 <<'EOF'
Usage: suggest-codenames.sh OWNER_FOLDER [COUNT]
       suggest-codenames.sh --check OWNER_FOLDER NAME...

A name is free when OWNER_FOLDER has no entry of that name and the GitHub owner
named like the folder has no repository of that name. Case is ignored.

The first form picks names at random from references/codenames.md and prints
COUNT free ones, 3 by default, one per line. It prints fewer when fewer are free.

--check prints one line for each NAME and exits with status 1 when any is taken
or on an error, which it reports on standard error instead:
  NAME: free
  NAME: taken, folder exists
  NAME: taken, GitHub repository exists

When GitHub cannot be checked, or only in part, standard error says so, and a
free name is only known to be free as a folder. The script changes nothing.
EOF
  exit "${1:-2}"
}

fail() { printf '%s\n' "$*" >&2; exit 1; }
lower() { tr '[:upper:]' '[:lower:]'; }

check=false
case ${1:-} in
  -h|--help) usage 0 ;;
  --check) check=true; shift ;;
  --) shift ;;
  -*) usage ;;
esac
count=3
if $check; then
  (($# >= 2)) || usage
else
  (($# == 1 || $# == 2)) || usage
  count=${2:-$count}
  [[ $count =~ ^[1-9][0-9]*$ ]] || fail "COUNT is not a positive whole number: $count"
fi
[[ -d $1 ]] || fail "No such owner folder: $1"
folder=$(realpath -s -- "$1")
owner=$(basename -- "$folder")
shift

folders=$(ls -A -- "$folder" | lower)
if repos=$(gh repo list "$owner" --json name --jq '.[].name' --limit "$limit"); then
  if [[ -n $repos ]] && (($(wc -l <<<"$repos") >= limit)); then
    printf 'GitHub was checked only in part: %s has %d repositories or more\n' "$owner" "$limit" >&2
  fi
  repos=$(lower <<<"$repos")
else
  repos=
  printf 'GitHub was not checked: listing the repositories of %s failed\n' "$owner" >&2
fi

# Print why a name is taken, or nothing when it is free.
taken() {
  local name
  name=$(lower <<<"$1")
  if grep -qxF -- "$name" <<<"$folders"; then
    echo 'folder exists'
  elif grep -qxF -- "$name" <<<"$repos"; then
    echo 'GitHub repository exists'
  fi
}

if $check; then
  status=0
  for name in "$@"; do
    [[ -n $name ]] || fail "NAME is empty"
    reason=$(taken "$name")
    if [[ -n $reason ]]; then
      printf '%s: taken, %s\n' "$name" "$reason"
      status=1
    else
      printf '%s: free\n' "$name"
    fi
  done
  exit "$status"
fi

# Skills are installed as links, so find the list from the script's real location.
list=$(dirname -- "$(realpath -- "${BASH_SOURCE[0]}")")/../references/codenames.md
# Headings start with #. Every other line holds names separated by commas.
names=$(sed '/^#/d; s/,/\n/g' "$list" | sed 's/^[[:space:]]*//; s/[[:space:]]*$//; /^$/d' | sort -u | shuf)

found=0
while IFS= read -r name; do
  [[ -z $(taken "$name") ]] || continue
  printf '%s\n' "$name"
  ((++found < count)) || break
done <<<"$names"
