#!/bin/sh
# Ends and forgets every demo session and terminal, to play them afresh.
set -eu
. "$HOME/.zprofile"
adroit session list --ended --json | python3 -c 'import json,sys; [print(s["code"]) for s in json.load(sys.stdin)]' | while read -r code; do
  adroit session end "$code" >/dev/null 2>&1 || true
  adroit session forget "$code" >/dev/null || true
done
adroit terminal list | awk 'NF { print $1 }' | while read -r id; do adroit terminal stop "$id"; done
rm -rf "$HOME/src/tidewatch-wt"
