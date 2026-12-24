---
title: Keys
description: The keys that move you around the window, and how to change them.
---

Press <kbd>F1</kbd> at any time for the full list, with the keys of the area you are in first.

On macOS these are as written. On Linux, read <kbd>Cmd</kbd> as <kbd>Ctrl+Shift</kbd>. Keys written one after another, such as <kbd>Ctrl+q</kbd> <kbd>h</kbd>, are pressed in turn. After <kbd>Ctrl+q</kbd> you may keep holding <kbd>Ctrl</kbd>.

## Everywhere

| Keys | What they do |
| --- | --- |
| <kbd>F1</kbd> | Show the key list |
| <kbd>Cmd+p</kbd> | Find a session or folder |
| <kbd>Cmd+j</kbd> <kbd>Cmd+k</kbd> | Show the next or previous session that needs you |
| <kbd>Cmd+n</kbd> | Draft a session in the folder selected or shown |
| <kbd>Cmd+t</kbd> | Open a terminal there |
| <kbd>Cmd+b</kbd> | Show or hide the tree |
| <kbd>Cmd+d</kbd> | Show or hide the details |
| <kbd>Cmd+,</kbd> | Open the settings |

<kbd>Cmd+n</kbd> and <kbd>Cmd+t</kbd> open in the focused pane. With <kbd>Shift</kbd> they open in a tab of their own, on macOS.

A browser keeps some of these for itself. There, and to open in a tab of its own on Linux, use the sequences: <kbd>Ctrl+q</kbd> <kbd>g</kbd> and then <kbd>n</kbd>, <kbd>t</kbd> or <kbd>w</kbd>, or <kbd>N</kbd> and <kbd>T</kbd> for a tab of its own.

## Tabs

| Keys | What they do |
| --- | --- |
| <kbd>Cmd+]</kbd> <kbd>Cmd+[</kbd> | Show the next or previous tab |
| <kbd>Ctrl+Tab</kbd> <kbd>Ctrl+Shift+Tab</kbd> | The same |
| <kbd>Cmd+1</kbd> to <kbd>Cmd+9</kbd> | Show that tab |
| <kbd>Ctrl+q</kbd> <kbd>g</kbd> <kbd>Tab</kbd> | Show the tab you were in before |
| <kbd>Ctrl+q</kbd> <kbd>g</kbd> <kbd>&gt;</kbd> or <kbd>&lt;</kbd> | Move the tab |
| <kbd>Cmd+w</kbd> | Close the tab; what it shows keeps running |

## Panes

Each begins with <kbd>Ctrl+q</kbd>.

| Then | What it does |
| --- | --- |
| <kbd>h</kbd> <kbd>j</kbd> <kbd>k</kbd> <kbd>l</kbd> | Move to the pane that way, or on to the tree or the details |
| <kbd>q</kbd> <kbd>Q</kbd> | Go round the panes, forward or back |
| <kbd>t</kbd> <kbd>b</kbd> | Go to the first or last pane |
| <kbd>s</kbd> | Split below |
| <kbd>v</kbd> | Split to the right |
| <kbd>c</kbd> | Close the pane |
| <kbd>o</kbd> | Close the other panes |
| <kbd>H</kbd> <kbd>J</kbd> <kbd>K</kbd> <kbd>L</kbd> | Move the pane to that edge |
| <kbd>x</kbd> <kbd>r</kbd> | Exchange or rotate panes |
| <kbd>&gt;</kbd> <kbd>&lt;</kbd> <kbd>+</kbd> <kbd>-</kbd> | Make the pane wider, narrower, taller or shorter |
| <kbd>=</kbd> | Give the panes equal sizes |
| <kbd>C</kbd> | Stop the session, terminal or editor |

A key that steps, such as <kbd>&gt;</kbd>, repeats without <kbd>Ctrl+q</kbd> until you press something else. The footer says `REPEAT` meanwhile.

## In the tree

| Keys | What they do |
| --- | --- |
| <kbd>j</kbd> <kbd>k</kbd> | Move down or up |
| <kbd>g</kbd> <kbd>g</kbd>, <kbd>G</kbd> | Go to the first or last row |
| <kbd>l</kbd> or <kbd>Enter</kbd> | Open the row, or fold and unfold it |
| <kbd>Shift+Enter</kbd> | Open it in a tab of its own |
| <kbd>h</kbd> | Fold the row, or go to the one it is under |
| <kbd>/</kbd> | Narrow the tree |
| <kbd>R</kbd> | Rename the session |

## In a conversation

| Keys | What they do |
| --- | --- |
| <kbd>i</kbd> <kbd>a</kbd> <kbd>o</kbd> | Write in the prompt |
| <kbd>Ctrl+q</kbd> <kbd>k</kbd> | Go from the prompt to the conversation |
| <kbd>Ctrl+q</kbd> <kbd>j</kbd> | Go back to the prompt |
| <kbd>Esc</kbd> | Leave a plain text prompt; in Neovim, return to normal mode |
| <kbd>Cmd+Enter</kbd>, on Linux <kbd>Ctrl+Enter</kbd> | Send |
| <kbd>R</kbd> | Rename the session |

While you read, Vim's keys also move, scroll, search, fold and copy in the conversation. <kbd>F1</kbd> lists them.

## In the files

These work in the **Files** tab of the details.

| Keys | What they do |
| --- | --- |
| <kbd>N</kbd> <kbd>K</kbd> | Make a file or a directory |
| <kbd>-</kbd> | Mark or unmark |
| <kbd>C</kbd> <kbd>M</kbd> <kbd>P</kbd> | Copy, cut and paste |
| <kbd>D</kbd> | Move to the trash, after asking |
| <kbd>Cmd+s</kbd> | Save the file open in the built-in editor |

## Change them

**Settings → Keys** lists every binding of the window. The keys inside a conversation and its prompt, such as the one that sends, are fixed. Press the keys you want, and it warns you when they clash with others. The changes are kept as a `keys.toml`, which you can also write there by hand:

```toml
[tree]
"Ctrl+n" = "cursor.down"
j = "none"

[global]
"Ctrl+q w" = "pane.next"
```

Each table is an area: `tree`, `content`, `details`, `files`, `prompt`, `editor`, `terminal`, or `global` for all of them. `none` takes a key away. The key list names the action behind each binding. Write `Mod` for the key that is <kbd>Cmd</kbd> on macOS and <kbd>Ctrl+Shift</kbd> elsewhere.

The keys are kept in the app or browser you change them in.
