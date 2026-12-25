---
title: Writing prompts
description: Send prompts, attach files and images, use slash commands, and set up the Neovim you write in.
---

Press <kbd>i</kbd> in a conversation to write, and <kbd>Cmd+Enter</kbd> to send, or <kbd>Ctrl+Enter</kbd> on Linux. <kbd>Ctrl+q</kbd> <kbd>k</kbd> goes from the prompt to the conversation, so you can read and move, and <kbd>Ctrl+q</kbd> <kbd>j</kbd> goes back. In a plain text field <kbd>Esc</kbd> leaves too; in [Neovim](#neovim) it is Neovim's own.

You can send while the agent works. It takes the prompt in when it can, and the conversation shows it as waiting until then.

What you have written but not sent is kept when you rearrange panes or go elsewhere. If the connection drops, a prompt the session never took comes back to you, and none is sent twice.

## Files, images and commands

- Type <kbd>@</kbd> to name a file under the session's folder. Files git ignores aren't offered.
- Paste an image, drop one in, or choose one with the image button.
- Type <kbd>/</kbd> for the commands the agent offers.
- `/context` shows what fills the context window, for an agent that tells. It adds nothing to the conversation. The ring beside the prompt shows how full it is.
- `/mcp` shows the agent's MCP servers, for an agent that manages them. You can turn one on or off, connect it again and sign in.

A first prompt that begins with a line `name: Fix the login` [names the session](/docs/sessions/#name-them).

## Mode, model and effort

Beside the prompt are the settings the agent offers. Change them at any time during a session. To start with your own choice, set `defaults` in [a profile](/docs/agents/#profiles).

## Answer questions

When an agent asks for permission, press the number of an answer, or <kbd>Enter</kbd> for the first. Write in the field below to say what to do instead. <kbd>Ctrl+C</kbd> stops the turn.

A question open in several windows, or on your phone, is answered once for all of them.

## Neovim

In the desktop app the prompt is a real Neovim, with your motions, registers, mappings and plugins. The footer follows its mode.

It needs `nvim` on your `PATH`, or on the one your login shell sets up. It uses its own configuration folder, so what suits an editor doesn't get in the way of a prompt:

```
~/.config/adroit-prompt/init.lua
```

To use your usual configuration as it is, link the folder:

```sh
ln -s ~/.config/nvim ~/.config/adroit-prompt
```

Neovim keeps the plugins and state of this configuration under the same name, `adroit-prompt`, apart from your editor's. Keys that belong to the conversation, such as the one that sends, act before Neovim sees them.

Where no Neovim can start, and in a browser or on a phone, you write in a text field instead.
