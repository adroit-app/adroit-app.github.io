---
title: Agents and profiles
description: Which agents Adroit runs, how to set up several accounts or models, and how to sign in.
---

Adroit runs agents through the [Agent Client Protocol](https://agentclientprotocol.com), with the program on your machine and the account it is signed in to.

Claude Code, Codex, Pi and OpenCode are the ones Adroit is made for. Gemini CLI, Qwen Code, Goose, Antigravity and any other program that speaks ACP work too.

Without any setup, a new session offers those whose program is on the `PATH`. Pi needs a [profile](#profiles) that names its model, and a program Adroit doesn't know needs one with its command.

## Profiles

A profile is an agent under a name of its own. Make one for a second account, another model or your own defaults, in **Settings → Agents** or in [the settings file](/docs/settings/):

```toml
[[agents]]
id = "work"
name = "Work"
kind = "claude"
configDir = "/Users/me/accounts/work-claude"
defaults = { mode = "plan" }

[[agents]]
id = "personal"
kind = "codex"
home = "/Users/me/accounts/personal-codex"

[[agents]]
id = "pi-gpt"
kind = "pi"
model = "openai/gpt-5"

[[agents]]
id = "tool"
kind = "acp"
command = ["my-acp-agent", "--acp"]
env = { TOOL_ACCOUNT = "work" }
```

| Key | What it sets |
| --- | --- |
| `id` | The profile's id: letters, digits, `-` and `_` |
| `kind` | `claude`, `codex`, `pi`, `opencode`, `gemini`, `qwen`, `goose`, `antigravity`, or `acp` for any program that speaks ACP |
| `name` | What the profile is called |
| `program`, `args` | Another program to run for the kind, and arguments to add |
| `env` | Environment variables |
| `defaults` | The value each option of the agent starts with |
| `configDir` | For `claude`: the folder that holds the account's sign-in |
| `home` | For `codex`: the same |
| `model` | For `pi`, where it is required, `gemini` and `qwen` |
| `command` | For `acp`: the program and its arguments |

Once the file has an `agents` list, only the agents in it are offered. The settings page writes the ones offered until then into the file for you when you make your first profile.

A session keeps the setup it started with, also when you continue it after changing the profile.

## Sign in

When an agent needs its account signed in, the conversation offers to do it. The agent's own sign-in runs in a terminal, and the session goes on when it is done.

For Claude Code and Codex, **Settings → Agents** also checks whether a saved profile is signed in, and signs it in. Pointing a profile at another folder copies no login: sign in to it once.

## Usage limits

For Claude Code and Codex, the details show how much of the account's limits is left and when they reset. Each profile shows its own account's.
