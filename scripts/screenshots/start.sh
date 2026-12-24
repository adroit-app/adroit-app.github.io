#!/bin/sh
# Starts the demo sessions in the server of the account setup.sh prepared.
set -eu
. "$HOME/.zprofile"

prompt() { python3 -c 'import json,sys; print(json.load(open(sys.argv[1]))[int(sys.argv[2])]["prompt"], end="")' "$HOME/.local/share/demo-agent/scenarios.json" "$1"; }
start() {
  name=$1
  shift
  code=$(adroit session start --json "$@" | python3 -c 'import json,sys; print(json.load(sys.stdin)["code"])')
  adroit session rename "$code" "$name" >/dev/null
}

start "Draft the 2.0 notes" --dir "$HOME/src/lanternfish" --agent claude -- "$(prompt 3)"
start "Add a --quiet flag" --dir "$HOME/src/kettle" --agent opencode -- "$(prompt 2)"
start "Fix tides when clocks change" --dir "$HOME/src/tidewatch" --worktree clock-change --agent codex -- "$(prompt 1)"
start "Keep station lookups" --dir "$HOME/src/tidewatch" --agent claude -- "$(prompt 0)"
adroit terminal start --cwd "$HOME/src/tidewatch" --name "Watch the tests" -- /bin/zsh -l
