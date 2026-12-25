---
title: Sessions that open sessions
description: Let an agent open another session beside its own, and choose what sessions may ask of one another.
---

When a line of work turns up that you will want to steer yourself, the agent you are talking to can open it as a session of its own, usually in a new worktree and with a first prompt that carries what it needs. You can ask for it in plain words:

> Open a session for the flaky test, in a worktree of its own.

The new session answers to you, not to the one that opened it. It stands in the tree like any other, and the window doesn't jump to it.

## How agents do it

Each agent gets tools from Adroit through MCP. With them it can list the machine's sessions, start one, send one a message, read what one said, open terminals, and record [its plan](/docs/details/#timeline). They reach only the [environment](/docs/environments/) the session is in.

## Messages and requests

Sessions can write to each other. The **Messages** tab in the details shows what was said, both ways.

A message is information. It never counts as your words, never answers a permission question and gives no permission. For one session to have another take up work, it needs a work grant from you:

- A session may ask work of the ones it opened, from the start.
- For any other pair, turn on **Accept work from it** in the **Messages** of the session that receives. It is there once the two have spoken.

## Pass on your own words

An agent can propose to hand something to other sessions as your words. When it repeats a prompt you typed to it, whole and unchanged, Adroit passes it on at once. Anything else, such as a summary, waits: the window shows you the full text and who would get it, and you approve or decline.

## Turn it off

Under **Between sessions** in **Settings → General**, one switch lets sessions start others, and another lets them ask for work. With the second off, requests arrive as plain messages.
