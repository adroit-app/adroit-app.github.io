---
title: Environments
description: Keep work for an employer and your own apart on one machine.
---

An environment is a named place to work on a machine. Each has its own sessions and terminals, agent profiles, settings, extensions and scratch folder. Until you add a second one there is nothing to choose.

:::caution
Environments keep work tidy, not secret. Their agents run as the same user and can read the same files.
:::

## Add one

Choose **Add environment…** below the tree, or run:

```sh
adroit environment add work --name "Work"
```

It starts empty, with the settings a new machine has. Set up its [profiles](/docs/agents/#profiles) so that its agents use the accounts you want there. Two environments share a login unless their profiles name different folders.

Each environment has a heading in the tree. What you start from its rows belongs to it.

## Accounts for git and GitHub

An `[env]` table in the environment's settings file sets variables for everything that runs in it, its agents and terminals included:

```toml
[env]
GH_CONFIG_DIR = "/Users/me/accounts/work-gh"
GIT_CONFIG_GLOBAL = "/Users/me/accounts/work-gitconfig"
```

The settings of the environment `work` are in `~/.config/adroit/environments/work/settings.toml`.

## Move a workspace

A workspace's menu moves it to another environment of its machine, with its sessions. Sessions that run are put to sleep, moved and woken there. The move is refused, and nothing moves, when a session can't sleep just then or the other environment has no profile of the same id.

Its terminals stay where they started.

## Remove or delete

**Remove** takes an environment out of your window only. Its sessions go on, and **Settings → Removed** brings it back.

**Delete** is for every window: the history of its sessions and its settings go. It is refused while something runs in it. Your folders and the agents' own records and logins stay.
