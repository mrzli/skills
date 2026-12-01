#!/usr/bin/env bash
# Open forks of an agent session in terminal tabs and pass notes between them.
set -euo pipefail

usage() {
  cat >&2 <<'EOF'
Usage: agent-joins.sh spawn TOPIC < BRIEF
       agent-joins.sh yield < NOTE
       agent-joins.sh collect
       agent-joins.sh prune TREE...

spawn    Opens a fork of the current session in a new herdr or tmux tab in
         the current directory. The tab and the fork are named after the
         parent session, such as Claude-1 under Claude and Claude-1-1 under
         Claude-1, or Claude2-1 under a second main session, Claude2. The
         script saves the brief from standard input, and the fork starts by
         reading it. The fork's prompt starts with the topic, and so does
         its first reply. Forks only discuss. They are told not to change
         the checkout and cannot use the file-editing tools inside it, but
         may write temporary files, such as scripts, outside it.
yield    Stores standard input as the current fork's note, replacing any
         earlier version.
collect  Says whether the current session is a main session or a fork,
         and gives its tree's ID, which is the first 8 characters of the main
         session's session ID. That ID differs between main sessions. It
         also gives the time the tree started, when its first fork was
         spawned. It then prints the notes of the sessions below it, at any
         depth, that are new or changed since this session last collected,
         and records them as read. Deletes notes that every session above
         their fork has read, and lists trees with no activity for 14 days.
prune    Deletes everything recorded for the named trees, each given by the
         name of its main session.

State lives in <git common dir>/agent-joins/:
  forks.tsv       one line per session: name, parent, session ID, topic,
                  created, note version, updated ("-" marks an empty field)
  briefs/NAME.md  the brief fork NAME started from
  notes/NAME.md   the latest note yielded by fork NAME
  read/NAME.tsv   the notes session NAME has collected: fork name, version
Each session is found by its recorded session ID. Spawn chooses each fork's
session ID and records it when it opens the fork. AGENT_FORK_NAME, set on the
tab spawn opens, names the fork only for a row recorded without a session ID,
which takes the ID of the first session to use it. Any other session in a
fork's tab is not taken for the fork, and yield refuses to run in it unless
it is another recorded fork.
EOF
  exit 2
}

die() {
  printf '%s\n' "$*" >&2
  exit 1
}

stale_days=14

(($#)) || usage
command=$1
shift

git_dir=$(git rev-parse --path-format=absolute --git-common-dir 2>/dev/null) ||
  die 'Not in a Git repository. Notes are kept in the Git directory.'
state=$git_dir/agent-joins
forks_file=$state/forks.tsv
mkdir -p "$state/briefs" "$state/notes" "$state/read"
touch "$forks_file"
exec 9>"$state/lock"
flock 9

now=$(date -u +%Y-%m-%dT%H:%M:%SZ)
session_id=
[[ -n ${CLAUDECODE:-} ]] && session_id=${CLAUDE_CODE_SESSION_ID:-}

names=()
declare -A parent=() session=() topic=() created=() version=() updated=()
while IFS=$'\t' read -r n p s t c v u; do
  [[ -n $n ]] || continue
  names+=("$n")
  parent[$n]=$p session[$n]=$s topic[$n]=$t created[$n]=$c version[$n]=$v updated[$n]=$u
done <"$forks_file"

save() {
  local n
  for n in "${names[@]}"; do
    printf '%s\t%s\t%s\t%s\t%s\t%s\t%s\n' "$n" "${parent[$n]}" "${session[$n]}" \
      "${topic[$n]}" "${created[$n]}" "${version[$n]}" "${updated[$n]}"
  done >"$forks_file.tmp"
  mv "$forks_file.tmp" "$forks_file"
}

add_session() { # NAME PARENT SESSION TOPIC
  names+=("$1")
  parent[$1]=$2 session[$1]=$3 topic[$1]=$4 created[$1]=$now version[$1]=0 updated[$1]=-
}

# Sets `me` to the current session's name, or to nothing if it is not recorded.
# A recorded session ID decides first. AGENT_FORK_NAME stays set for every later
# session in the fork's tab, so it names the current session only when the
# fork's row has no session ID yet; otherwise `tab_fork` keeps the fork's name
# for yield's message.
me= tab_fork=
if [[ -n $session_id ]]; then
  for n in "${names[@]}"; do
    [[ ${session[$n]} == "$session_id" ]] && me=$n && break
  done
fi
if [[ -z $me && -n ${AGENT_FORK_NAME:-} ]]; then
  [[ -v parent[$AGENT_FORK_NAME] ]] ||
    die "This fork, $AGENT_FORK_NAME, is not recorded. Its tree may have been pruned."
  if [[ ${session[$AGENT_FORK_NAME]} == - ]]; then
    me=$AGENT_FORK_NAME
    # Rows written before spawn chose session IDs have none until the fork runs.
    [[ -n $session_id ]] && session[$me]=$session_id
  else
    tab_fork=$AGENT_FORK_NAME
  fi
fi

ancestors() { # NAME: prints the sessions above NAME, nearest first
  local n=$1
  while [[ ${parent[$n]} != - ]]; do
    n=${parent[$n]}
    printf '%s\n' "$n"
  done
}

root_of() {
  local n=$1
  while [[ ${parent[$n]} != - ]]; do n=${parent[$n]}; done
  printf '%s\n' "$n"
}

is_below() { # NAME SESSION: whether NAME is below SESSION at any depth
  local n=$1
  while [[ ${parent[$n]} != - ]]; do
    n=${parent[$n]}
    [[ $n == "$2" ]] && return 0
  done
  return 1
}

read_version() { # SESSION FORK: the version of FORK's note that SESSION has read
  local file=$state/read/$1.tsv
  [[ -f $file ]] || { echo 0; return; }
  awk -F'\t' -v f="$2" '$1 == f { v = $2 } END { print v + 0 }' "$file"
}

shown_topic() {
  [[ ${topic[$1]} == - ]] && return
  printf ': %s' "${topic[$1]}"
}

cmd_spawn() {
  (($# == 1)) || usage
  local new_topic=${1//[$'\t\n']/ }
  new_topic=${new_topic%.}
  [[ -n ${new_topic//[[:space:]]/} ]] || die 'A fork needs a topic.'
  [[ $new_topic != - ]] || die 'A topic of "-" is reserved.'
  local brief
  brief=$(cat)
  [[ -n ${brief//[[:space:]]/} ]] || die 'The brief is empty: pass it on standard input.'

  local fork_command prompt
  [[ -n $session_id ]] ||
    die 'Unsupported agent: only Claude Code sessions can be spawned (CLAUDECODE and CLAUDE_CODE_SESSION_ID are not set).'
  [[ -n ${HERDR_SESSION:-} || -n ${TMUX:-} ]] ||
    die 'No supported terminal multiplexer: run inside herdr or tmux.'

  if [[ -z $me ]]; then
    local i=1
    me=Claude
    while [[ -v parent[$me] ]]; do
      i=$((i + 1))
      me=Claude$i
    done
    add_session "$me" - "$session_id" -
  fi

  local n number highest=0
  for n in "${names[@]}"; do
    [[ ${parent[$n]} == "$me" ]] || continue
    number=${n##*-}
    ((number > highest)) && highest=$number
  done
  local child=$me-$((highest + 1))
  local discuss_only="Only discuss here. Do not create, edit, or delete files in the checkout, and do not commit. Reading is fine. Write temporary files outside the checkout, such as throwaway scripts in your session scratch folder, even where the project keeps temporary files inside it. Record each change the user approves, including choices the user accepts as their rules for approval say, so yield can pass it up to be implemented in the main session. Do not write handoffs to other repositories either. When the user asks for one or the work calls for one, note only which repository it is for and what change it should ask for, so yield passes that up and the main session writes the handoff."
  # An Edit rule covers every file-editing tool; the leading // makes the path absolute.
  # Another option, such as --session-id, must follow the tool list and end it,
  # so the prompt is not read as a tool.
  local checkout no_edits
  checkout=$(git rev-parse --show-toplevel)
  printf -v no_edits -- '--disallowedTools %q' "Edit(/$checkout/**)"
  local child_session
  child_session=$(</proc/sys/kernel/random/uuid)
  local brief_file=$state/briefs/$child.md
  {
    printf '# Brief for %s: %s\n\n' "$child" "$new_topic"
    printf 'Spawned from %s on %s.\n\n' "$me" "$now"
    printf '%s\n' "$brief"
  } >"$brief_file"
  prompt="Topic: $new_topic. You are $child, a fork of $me. Read the brief at $brief_file and work on its point with the user. Use the IDs the brief uses, and continue its numbering for new items. Its map gives each of the brief's IDs the ID it has in $me. The user has not seen the brief. Start your first reply with the topic, then list the brief's items with their IDs, each with a few words on what it is, before you discuss anything. After that, the first time you discuss one of the brief's items, introduce it as you would a new item, saying in a few words what it is. $discuss_only"
  printf -v fork_command 'claude %s --session-id %q -n %q %q' "$no_edits" "$child_session" "$child" "$prompt"

  if [[ -n ${HERDR_SESSION:-} ]]; then
    local create=(herdr tab create --cwd "$PWD" --label "$child" --env "AGENT_FORK_NAME=$child" --focus)
    [[ -n ${HERDR_WORKSPACE_ID:-} ]] && create+=(--workspace "$HERDR_WORKSPACE_ID")
    local created_tab pane_id
    created_tab=$("${create[@]}")
    pane_id=$(jq -er '.result.root_pane.pane_id' <<<"$created_tab") ||
      die "herdr tab create returned no pane ID: $created_tab"
    herdr pane run "$pane_id" "$fork_command" >/dev/null
  else
    tmux new-window -c "$PWD" -n "$child" -e "AGENT_FORK_NAME=$child" "$fork_command"
  fi

  add_session "$child" "$me" "$child_session" "$new_topic"
  save
  printf 'Opened %s, a fork of %s%s.\n' "$child" "$me" "$(shown_topic "$child")"
}

cmd_yield() {
  (($# == 0)) || usage
  if [[ -z $me || ${parent[$me]} == - ]]; then
    [[ -z $tab_fork ]] ||
      die "This session is not $tab_fork, the fork opened in this tab: its session ID is missing or differs from the one recorded for that fork. Reopen that fork with claude --resume ${session[$tab_fork]} and yield there."
    [[ -z $me ]] ||
      die "This session is not a fork opened by spawn: it is $me, a main session."
    die 'This session is not a fork opened by spawn (AGENT_FORK_NAME is not set, and its session ID is not recorded for a fork).'
  fi
  local body
  body=$(cat)
  [[ -n ${body//[[:space:]]/} ]] || die 'The note is empty: pass it on standard input.'

  local v=$((version[$me] + 1)) note=$state/notes/$me.md
  {
    printf '# %s%s\n\n' "$me" "$(shown_topic "$me")"
    printf 'Fork session: %s. Parent: %s. Version %s, %s.\n\n' \
      "${session[$me]/#-/unknown}" "${parent[$me]}" "$v" "$now"
    printf '%s\n' "$body"
  } >"$note.tmp"
  mv "$note.tmp" "$note"
  version[$me]=$v updated[$me]=$now
  save
  printf 'Saved version %s of the note of %s at %s.\n' "$v" "$me" "$note"
  printf 'Sessions above it: %s.\n' "$(ancestors "$me" | paste -sd, - | sed 's/,/, /g')"
}

cmd_collect() {
  (($# == 0)) || usage
  local tree=$session_id root=
  [[ -n $me ]] && root=$(root_of "$me") && tree=${session[$root]}
  [[ -n $tree && $tree != - ]] && tree=" (tree ${tree:0:8}" || tree=
  [[ -n $tree && -n $root ]] && tree+=", started ${created[$root]}"
  [[ -n $tree ]] && tree+=")"
  if [[ -n $me && ${parent[$me]} != - ]]; then
    printf 'This session: %s, a fork of %s%s.\n\n' "$me" "${parent[$me]}" "$tree"
  else
    printf 'This session: %s, a main session%s.\n\n' "${me:-unnamed}" "$tree"
  fi
  if [[ -z $me ]]; then
    echo 'No forks are recorded for this session.'
  else
    local -A seen=()
    local file=$state/read/$me.tsv fork v
    if [[ -f $file ]]; then
      while IFS=$'\t' read -r fork v; do seen[$fork]=$v; done <"$file"
    fi
    local count=0 n note via
    for n in "${names[@]}"; do
      note=$state/notes/$n.md
      is_below "$n" "$me" && [[ -f $note ]] || continue
      ((${seen[$n]:-0} < ${version[$n]})) || continue
      if ((${seen[$n]:-0} == 0)); then v=new; else v=changed; fi
      via=
      [[ ${parent[$n]} != "$me" ]] && via=", via $(ancestors "$n" | sed "/^$me\$/,\$d" | tac | paste -sd, - | sed 's/,/, /g')"
      printf '=== %s: %s note, version %s%s ===\n\n' "$n" "$v" "${version[$n]}" "$via"
      cat "$note"
      echo
      seen[$n]=${version[$n]}
      count=$((count + 1))
    done
    ((count)) || echo 'No new or changed notes.'
    for fork in "${!seen[@]}"; do
      printf '%s\t%s\n' "$fork" "${seen[$fork]}"
    done | sort >"$file.tmp"
    mv "$file.tmp" "$file"
    save
  fi

  # A note stays until every session above its fork has read its latest version.
  local n a waiting
  for n in "${names[@]}"; do
    [[ -f $state/notes/$n.md ]] || continue
    waiting=()
    while IFS= read -r a; do
      (($(read_version "$a" "$n") >= ${version[$n]})) || waiting+=("$a")
    done < <(ancestors "$n")
    if ((${#waiting[@]} == 0)); then
      rm "$state/notes/$n.md"
      printf 'Deleted the note of %s: every session above it has collected it.\n' "$n"
    elif [[ -n $me ]] && is_below "$n" "$me"; then
      printf 'Kept the note of %s: not yet collected by %s.\n' "$n" "$(printf '%s\n' "${waiting[@]}" | paste -sd, - | sed 's/,/, /g')"
    fi
  done

  # List trees with no activity for a while, for the user to prune.
  local -A last=()
  local r t stamp limit
  limit=$(($(date +%s) - stale_days * 86400))
  for n in "${names[@]}"; do
    r=$(root_of "$n")
    for stamp in "${created[$n]}" "${updated[$n]}"; do
      [[ $stamp == - ]] && continue
      t=$(date -d "$stamp" +%s)
      ((t > ${last[$r]:-0})) && last[$r]=$t
    done
    if [[ -f $state/read/$n.tsv ]]; then
      t=$(stat -c %Y "$state/read/$n.tsv")
      ((t > ${last[$r]:-0})) && last[$r]=$t
    fi
  done
  local sessions notes
  for r in "${!last[@]}"; do
    ((last[$r] < limit)) || continue
    sessions=0 notes=0
    for n in "${names[@]}"; do
      [[ $(root_of "$n") == "$r" ]] || continue
      sessions=$((sessions + 1))
      [[ -f $state/notes/$n.md ]] && notes=$((notes + 1))
    done
    printf 'Inactive since %s: the tree of %s (sessions: %s, notes left: %s). Delete it with: prune %s\n' \
      "$(date -d "@${last[$r]}" +%F)" "$r" "$sessions" "$notes" "$r"
  done
  return 0
}

cmd_prune() {
  (($#)) || usage
  local r n kept=()
  for r in "$@"; do
    [[ -v parent[$r] && ${parent[$r]} == - ]] || die "Not the main session of a recorded tree: $r"
  done
  for n in "${names[@]}"; do
    r=$(root_of "$n")
    if [[ " $* " == *" $r "* ]]; then
      rm -f "$state/briefs/$n.md" "$state/notes/$n.md" "$state/read/$n.tsv"
    else
      kept+=("$n")
    fi
  done
  names=("${kept[@]}")
  save
  printf 'Deleted the tree of %s.\n' "$@"
}

case $command in
  spawn | yield | prune) "cmd_$command" "$@" ;;
  collect)
    # Save all state before printing, so a closed output cannot lose a reading list.
    output=$state/collect.$$.tmp
    cmd_collect "$@" >"$output"
    cat "$output"
    rm "$output"
    ;;
  *) usage ;;
esac
