---
title: Install
description: Install Adroit on macOS or Linux, or the adroit program alone with Nix, and keep it up to date.
---

Adroit runs the agents installed on your machine, with the logins they have. Install at least one first and check that it works in a terminal: [Claude Code](https://code.claude.com/docs), [Codex](https://developers.openai.com/codex/cli), [Pi](https://pi.dev) or [OpenCode](https://opencode.ai). [Other agents](/docs/agents/) work too. Pi needs [a profile](/docs/agents/#profiles) before Adroit offers it.

## macOS

On an Apple silicon Mac, with [Homebrew](https://brew.sh):

```sh
brew install --cask adroit-app/tap/adroit
```

This installs the app and the `adroit` [command](/docs/command-line/).

### Without Homebrew

Download the disk image from the [latest release](https://github.com/adroit-app/Adroit/releases/latest) and move Adroit to your Applications folder. The app is signed with a self-signed certificate rather than an Apple Developer ID, so macOS refuses the downloaded copy until you remove its quarantine:

```sh
xattr -dr com.apple.quarantine /Applications/Adroit.app
```

The Homebrew cask does this for you.

## Linux

Download the deb or rpm package for x86_64 or aarch64 from the [latest release](https://github.com/adroit-app/Adroit/releases/latest) and install it with your package manager, for example:

```sh
sudo apt install ./Adroit_*.deb
```

```sh
sudo dnf install ./Adroit-*.rpm
```

## Nix, without the window

The flake gives the `adroit` program alone, which serves a machine's sessions and its page. Use it on a machine you will reach from another one:

```sh
nix profile install github:adroit-app/Adroit
```

A prebuilt package is in the `adroit` [Cachix](https://adroit.cachix.org) cache.

There is no build for Windows.

## Start the server

A small server on the machine looks after its sessions. When you open the app and the server isn't running, the app offers to start it as your service. It then runs from login.

Without the app, start it yourself:

```sh
adroit service enable
```

[The command line](/docs/command-line/#the-service) tells how to restart, check and remove it.

## Neovim

To write prompts in Neovim, have `nvim` on your `PATH`. Without it, prompts are written in a plain text field. See [Writing prompts](/docs/prompt/#neovim).

## Update

With Homebrew:

```sh
brew upgrade --cask adroit
```

Your sessions and terminals keep running. When the window is newer than the server that answers it, the window says so and offers to restart the server, which also leaves them running.

### From 0.11 or earlier

Adroit was rebuilt in 0.12, and nothing is carried over from the earlier one.

1. End your sessions in the old Adroit before you update. They ran in its terminals and don't go on.
2. Update, and start the new Adroit. It keeps the old folders aside as `adroit-cui`, beside its own under `~/.config`, `~/.local/state` and `~/.local/share`.

The agents' own records stay where they were, so a new session can still [continue an earlier conversation](/docs/sessions/#continue-a-conversation). The old source is on the branch [`previous-cui-base-version`](https://github.com/adroit-app/Adroit/tree/previous-cui-base-version).
