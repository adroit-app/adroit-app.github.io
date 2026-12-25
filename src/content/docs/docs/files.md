---
title: Files and editors
description: Browse a workspace's files, change them in the built-in editor or your own, and copy, move and trash them.
---

**Files** in the tree and in the [details panel](/docs/details/) lists the files of a workspace. In the details, a letter at the end of a row marks a file that git or jj sees as changed, and a dot marks a folder holding one.

## Open a file

Text opens in an editor, and anything else in a viewer. Files of UTF-8 text up to 4 MiB can be edited. A path the conversation mentions opens with a click: in Adroit, or in the system's application when the session runs on the desktop app's own machine.

### The built-in editor

Every window has one, on any machine it lists, in a browser too. It is Monaco, so it colours the languages it knows. On a touch device it is a plain text field. Completion and checking are off until you turn them on for a language in **Settings → Editor**.

<kbd>Cmd+s</kbd> saves. When something else changed the file meanwhile, Adroit asks before writing over it. Closing the last view of a file with unsaved changes asks first.

### Your own editor

The desktop app also offers the editors it finds on your computer: Neovim, Helix and Emacs, and any other that runs in a terminal once you give its command. They run with your own configuration. Choose the one files open in under **Settings → Editor**. The others are in a file's menu.

This works for files on another machine too. Adroit opens a copy and carries each save back. When the machine can't be reached, the save is kept and carried back later.

## Make, copy and move

In the **Files** tab of the details, <kbd>N</kbd> makes a file and <kbd>K</kbd> a directory. A name such as `docs/note.md` makes the folders it needs.

<kbd>-</kbd> marks files. <kbd>C</kbd>, <kbd>M</kbd> and <kbd>D</kbd> then copy, cut or trash all of them, or the selected one when none is marked. <kbd>P</kbd> pastes into the selected folder. Nothing already there is written over, and moving and trashing ask first.

A row's menu there has the same actions. On the computer the app runs on, the menu also shows the file in Finder or your file manager.
