---
title: Settings
description: Where Adroit keeps its settings, and what the settings file holds.
---

<kbd>Cmd+,</kbd> opens the settings. They are in two groups:

- Those of **this machine** are kept in a file on the machine and hold for every window that works with it.
- Those under **All machines**, such as the appearance, the keys and the details panel, are kept in the app or browser you change them in.

## The file

A machine's settings are in `~/.config/adroit/settings.toml`. Everything in it is optional. The settings pages write into it and leave your comments alone.

```toml
keep_awake = true
serve_page = false
scratch_dir = "~/scratch"

[sessions]
idle_seconds = 1800
kept_days = 30

[picker]
ghq = true
roots = ["~/src"]

[shell]
command = ["/opt/homebrew/bin/fish"]

[neovim]
command = ["nvim"]
env = { NVIM_APPNAME = "nvim" }

[delegation]
enabled = true
requests = true

[link]
announce = true
```

### General

| Key | What it does |
| --- | --- |
| `keep_awake` | Keeps the machine from sleeping while a session runs. On unless you turn it off. |
| `serve_page` | Serves Adroit [as a page](/docs/machines/#a-browser-or-a-phone). Off unless you turn it on. |
| `scratch_dir` | Where [scratch](/docs/sessions/#scratch) work goes: an absolute path or one under `~/`. Without it, `~/.local/share/adroit/scratch`. |

### Sessions

`idle_seconds` in `[sessions]` is how long an idle session waits before it [sleeps](/docs/sessions/#sleep). `0` turns this off for sessions started from then on. `kept_days` is how many days a stopped session stays in the tree after it was last touched.

### Picker

In `[picker]`, `ghq` offers the repositories ghq keeps, and `roots` names folders whose subfolders are offered.

### Programs

`[shell]` and `[neovim]` each take a `command`, the program and its arguments, and an `env` table. They apply to [terminals](/docs/terminals/) started afterwards.

### Between sessions

In `[delegation]`, `enabled` lets agents [open sessions](/docs/opening-sessions/), and `requests` lets sessions ask one another for work.

### Network

`announce` in `[link]` makes the machine known [on the local network](/docs/machines/#on-the-local-network).

### Agents, environments and variables

`[[agents]]` holds your [profiles](/docs/agents/#profiles), `[[environments]]` your [environments](/docs/environments/), and `[env]` variables for all that Adroit runs. `default_profile` names the profile a session [opened by an agent](/docs/opening-sessions/) gets when the agent names none.

Each environment has a settings file of its own. `serve_page`, `[link]` and `[[environments]]` count only in the one above, and another environment keeps its scratch work in its own folder.
