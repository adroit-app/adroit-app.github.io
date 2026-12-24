---
title: Extensions
description: The extensions Adroit comes with, installing others, and what it takes to write one.
---

What the core doesn't need comes as an extension: a program of its own that tells the window what to show. **Settings → Extensions** lists them. Turn one off and what it added goes; turn it on again without restarting anything.

There are two lists. Those of the machine apply to every window of that machine. Those of the app, the editors, run on the computer the desktop app is on.

## What comes with Adroit

- **Git** and **Jujutsu** (jj) read changes and history, and make worktrees. In a repository both keep, jj goes first.
- **GitHub** shows pull requests and issues.
- **Usage limits** shows what is left of your Claude Code and Codex accounts' limits.
- **Resources** shows the load of the machine's processor, graphics, memory and storage.
- **Neovim**, **Helix**, **Emacs** and one for any other command open [files in your editor](/docs/files/#your-own-editor).

## GitHub

This extension reads GitHub with the `gh` program and its login. Adroit keeps no token.

In a repository that is on GitHub, the details show the pull request of the session's branch and how its checks stand, and the open pull requests and issues. Open one to read its conversation, checks and files. From there you can start a session in a new worktree: on the branch of a pull request, or with an issue in its first prompt.

In [the picker](/docs/window/#find-anything), `github:` looks through the repositories your login can see.

## Install one

In **Settings → Extensions**, give a folder on the machine or the address of a git repository. Adroit shows what the extension is and what it asks to reach before you install it.

:::caution
An extension runs as a program of yours and can do whatever you can. Install only what you trust.
:::

## Write one

An extension is a folder with an `extension.toml` and a program that speaks JSON-RPC on its standard input and output:

```toml
id = "me.load"
version = "1.0.0"
name = "Load"
about = "How busy it is."
runs = "machine"

[engines]
adroit = "^0.1"

[entry]
command = ["me-load", "--serve"]

[[contributes.status]]
id = "load"
title = "Load"
subjects = ["machine"]
```

It can add meters, sections in the details and commands, and provide version control, repository search and editors. The [extension specification](https://github.com/adroit-app/Adroit/blob/main/docs/spec/extension.md) describes the manifest and every message.
