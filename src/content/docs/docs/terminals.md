---
title: Terminals
description: Open shells beside your sessions and leave them running.
---

<kbd>Cmd+t</kbd> opens your shell in the folder you are in, in the focused pane. In the [picker](/docs/window/#find-anything), <kbd>Ctrl+s</kbd> opens one in the folder you have found.

A terminal runs apart from the window. Close its pane and it goes on; open it again from the tree and its screen is as it was. Restarting the server leaves it running too.

- Terminals opened from a session, by you or its agent, are listed under it. Others are listed by the folder they started in.
- An agent names each terminal it opens for what it is for. One you open is listed by the title its program sets.
- <kbd>Ctrl+q</kbd> and a motion moves out of a terminal, as it does everywhere.
- The wheel scrolls back. When a program takes the mouse, hold <kbd>Shift</kbd> to scroll or select text.
- Images drawn with kitty's graphics protocol are shown.

## End one

<kbd>Ctrl+q</kbd> <kbd>C</kbd> ends a terminal. When something still runs in it, Adroit asks first, and pressing the keys again says yes. When its program ends by itself, its pane closes.

## Shell and font

**Settings → Programs** sets the command and the environment variables for your shell, and for Neovim when a terminal runs `nvim`. Without a command, your login shell is used.

**Settings → Console panel** sets the font and size of new terminals. A terminal is drawn in the window's theme.

## From a script

`adroit terminal` starts terminals, types into them, reads their screen and waits for a line of output. See [the command line](/docs/command-line/#terminals).
