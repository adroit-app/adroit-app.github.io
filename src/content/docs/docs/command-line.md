---
title: Command line
description: Start, prompt, watch and answer sessions, and work in terminals, from a script.
---

The `adroit` program works with the same sessions the window shows. What it does appears in every window. `adroit --help` and `adroit <command> --help` describe all of it.

## Sessions

```sh
# Start one in this folder, in a new worktree
adroit session start --worktree fix-login --agent claude -- "Fix the login test"

# See what runs, and what one said last
adroit session list
adroit session show yy3f --turns 3

# Go on, and wait for the turn to end
adroit session send yy3f -- "Now add a test for the timeout"
adroit session wait yy3f --timeout 600

# Answer what it asks
adroit session answer yy3f --allow
```

A session is named by its code, its id, or its name while it runs and no other has the same one.

| Command | What it does |
| --- | --- |
| `start` | Start a session and print its name |
| `list`, `show` | List sessions, or show one with its last turns |
| `send` | Send a prompt; returns once the session holds it |
| `wait` | Return when the turn ends, the session waits for you, or it ends |
| `answer` | Answer a question: `--allow`, `--deny`, `--option` or `--reply` |
| `interrupt` | Stop the turn |
| `changes` | Tell what its worktree changed |
| `watch`, `events` | Print changes of every session, or the log of one, as JSON lines |
| `rename`, `end`, `resume`, `forget` | Look after a session |
| `tui` | Go on in the agent's own interface, in a terminal |

Most take `--json`. `wait` exits with 3 when its time runs out, and `answer` with 4 when nothing is asked any more.

A script that prompts under its own name should say so with `send --from <name>`, so the agent knows the words aren't yours.

## Terminals

```sh
id=$(adroit terminal start --name "Dev server" -- npm run dev)
adroit terminal wait "$id" --text "ready"
adroit terminal screen "$id"
adroit terminal input "$id" --keys Ctrl+c
adroit terminal stop "$id"
```

## Another machine or environment

Pair with a machine once, then name it:

```sh
adroit machine add studio.local --name studio
adroit --machine studio session list
```

`machine add` prints a code to type into `adroit pair` on that machine. `--environment <id>` works in one of its [environments](/docs/environments/).

## The service

```sh
adroit service enable    # run the server from login
adroit service status
adroit service restart   # run the updated program; sessions go on
adroit service disable
```

On macOS this is a launchd agent, and on Linux a systemd user unit. `enable` keeps the `PATH` it is run with, so run it from a shell that finds your agents.

## Devices

`adroit pair` accepts a device that asks to pair. `adroit devices` lists the paired ones, `adroit forget` removes one, and `adroit open` opens this machine's page in its browser, when the machine [serves one](/docs/machines/#a-browser-or-a-phone).
