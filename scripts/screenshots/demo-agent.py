#!/usr/bin/env python3
"""Plays scripted conversations as `claude`, `codex` or `opencode`.

The screenshots show the real Adroit, with made-up work in it. Installed under
one of those names, this program speaks that agent's protocol to Adroit and
plays the conversation of scenarios.json whose prompt it is given, so that no
account, network or real project is in the picture. Edits are really made, so
that Adroit reads real changes.
"""

import json
import os
import re
import subprocess
import sys
import threading
import time
import uuid

HERE = os.path.dirname(os.path.realpath(__file__))
SCENARIOS = json.load(open(os.path.join(HERE, "scenarios.json")))
NAME = os.path.basename(sys.argv[0])
ARGS = sys.argv[1:]
LOCK = threading.Lock()


def send(message):
    with LOCK:
        sys.stdout.write(json.dumps(message) + "\n")
        sys.stdout.flush()


def scenario(prompt):
    for one in SCENARIOS:
        if one["prompt"].strip() in prompt:
            return one["steps"]
    return [{"say": "Done."}]


def now_ms():
    return int(time.time() * 1000)


def carry_out(step):
    """Makes the change a step tells of."""
    if "edit" in step:
        text = open(step["edit"]).read()
        assert step["old"] in text, step["edit"]
        open(step["edit"], "w").write(text.replace(step["old"], step["new"], 1))
    if "write" in step:
        os.makedirs(os.path.dirname(step["write"]) or ".", exist_ok=True)
        open(step["write"], "w").write(step["content"])


class Mcp:
    """An MCP server of the session's, spoken to on its standard streams."""

    def __init__(self, server):
        env = dict(os.environ, **(server.get("env") or {}))
        self.child = subprocess.Popen(
            [server["command"], *server.get("args", [])],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            env=env,
            text=True,
        )
        self.asked = 0
        self.ask(
            "initialize",
            {
                "protocolVersion": "2025-06-18",
                "capabilities": {},
                "clientInfo": {"name": "demo", "version": "1"},
            },
        )
        self.tell({"jsonrpc": "2.0", "method": "notifications/initialized"})

    def tell(self, message):
        self.child.stdin.write(json.dumps(message) + "\n")
        self.child.stdin.flush()

    def ask(self, method, params):
        self.asked += 1
        self.tell({"jsonrpc": "2.0", "id": self.asked, "method": method, "params": params})
        while True:
            answer = json.loads(self.child.stdout.readline())
            if answer.get("id") == self.asked:
                return answer.get("result")

    def call(self, tool, arguments):
        return self.ask("tools/call", {"name": tool, "arguments": arguments})


# --- Claude Code, in stream-json ------------------------------------------


class Claude:
    def __init__(self):
        def flag(name, default=None):
            return ARGS[ARGS.index(name) + 1] if name in ARGS else default

        self.session = flag("--session-id") or flag("--resume") or "demo"
        self.model = flag("--model") or "default"
        self.mode = flag("--permission-mode") or "default"
        self.effort = "high"
        config = flag("--mcp-config")
        given = config if (config or "{").startswith("{") else open(config).read()
        self.servers = json.loads(given or "{}").get("mcpServers", {})
        self.opened = {}
        self.used = 38000

    def server(self, name):
        if name not in self.opened:
            self.opened[name] = Mcp(self.servers[name])
        return self.opened[name]

    def running(self):
        return {"default": "claude-opus-5-5", "opus": "claude-opus-5-5", "sonnet": "claude-sonnet-5"}.get(
            self.model, self.model
        )

    def control(self, message):
        request, name = message["request"], message["request"]["subtype"]
        efforts = ["low", "medium", "high", "xhigh", "max"]
        answer = {}
        if name == "initialize":
            answer = {
                "commands": [{"name": "review", "description": "Review the changes"}],
                "models": [
                    {
                        "value": value,
                        "resolvedModel": model,
                        "displayName": shown,
                        "description": about,
                        "supportsEffort": True,
                        "supportedEffortLevels": efforts,
                    }
                    for value, model, shown, about in [
                        ("default", "claude-opus-5-5", "Default (recommended)", "Opus 5.5 for most work"),
                        ("opus", "claude-opus-5-5", "Opus 5.5", "For complex work"),
                        ("sonnet", "claude-sonnet-5", "Sonnet 5", "For everyday work"),
                    ]
                ],
            }
        elif name == "get_settings":
            answer = {
                "effective": {},
                "sources": [],
                "applied": {"model": self.running(), "effort": self.effort},
            }
        elif name == "apply_flag_settings":
            self.effort = request["settings"].get("effortLevel", self.effort)
        elif name == "set_model":
            self.model = request["model"]
            answer = {"model": self.running()}
        elif name == "set_permission_mode":
            self.mode = request["mode"]
            answer = {"mode": self.mode}
        elif name == "get_usage":
            week = time.strftime("%Y-%m-%dT%H:%M:%S+00:00", time.gmtime(time.time() + 4.2 * 86400))
            hours = time.strftime("%Y-%m-%dT%H:%M:%S+00:00", time.gmtime(time.time() + 2.6 * 3600))
            answer = {
                "subscription_type": "max",
                "rate_limits_available": True,
                "rate_limits": {
                    "five_hour": {"utilization": 24, "resets_at": hours},
                    "seven_day": {"utilization": 41, "resets_at": week},
                },
            }
        send(
            {
                "type": "control_response",
                "response": {"subtype": "success", "request_id": message["request_id"], "response": answer},
            }
        )

    def frame(self, kind, content, **more):
        send(
            {
                "type": kind,
                "message": {"id": "msg_" + uuid.uuid4().hex[:12], "role": kind, "content": content},
                "parent_tool_use_id": None,
                "session_id": self.session,
                "uuid": str(uuid.uuid4()),
                "timestamp": time.strftime("%Y-%m-%dT%H:%M:%S.000Z", time.gmtime()),
                **more,
            }
        )

    def tool(self, name, given, result, seconds=0.15, ask=False):
        call = "toolu_" + uuid.uuid4().hex[:16]
        self.frame("assistant", [{"type": "tool_use", "id": call, "name": name, "input": given}])
        if ask:
            self.server("acp-adapter-permission").call(
                "approve", {"tool_name": name, "input": given, "tool_use_id": call}
            )
        time.sleep(seconds)
        self.frame("user", [{"type": "tool_result", "tool_use_id": call, "content": result}])

    def usage(self, message):
        self.used += 5200
        for event in (
            {
                "type": "message_start",
                "message": {
                    "id": message,
                    "role": "assistant",
                    "content": [],
                    "usage": {
                        "input_tokens": 3,
                        "cache_creation_input_tokens": 900,
                        "cache_read_input_tokens": self.used,
                        "output_tokens": 1,
                    },
                },
            },
        ):
            send(
                {
                    "type": "stream_event",
                    "parent_tool_use_id": None,
                    "session_id": self.session,
                    "event": event,
                    "uuid": str(uuid.uuid4()),
                }
            )

    def turn(self, prompt, prompt_id):
        send(
            {
                "type": "system",
                "subtype": "init",
                "session_id": self.session,
                "model": self.running(),
                "permissionMode": self.mode,
                "slash_commands": ["review", "compact"],
            }
        )
        send({"type": "command_lifecycle", "command_uuid": prompt_id, "state": "started"})
        self.usage("msg_usage")
        for step in scenario(prompt):
            time.sleep(step.get("wait", 0.1))
            if "timeline" in step:
                self.server("adroit").call("timeline_tasks", {"ops": step["timeline"]})
            elif "think" in step:
                self.frame("assistant", [{"type": "thinking", "thinking": step["think"]}])
            elif "say" in step:
                self.frame("assistant", [{"type": "text", "text": step["say"]}])
            elif "read" in step:
                self.tool("Read", {"file_path": step["read"]}, open(step["read"]).read())
            elif "search" in step:
                self.tool("Grep", {"pattern": step["search"]}, step["found"])
            elif "edit" in step:
                carry_out(step)
                given = {"file_path": step["edit"], "old_string": step["old"], "new_string": step["new"]}
                self.tool("Edit", given, "The file has been updated.")
            elif "write" in step:
                carry_out(step)
                self.tool("Write", {"file_path": step["write"], "content": step["content"]}, "File created.")
            elif "run" in step:
                given = {"command": step["run"], "description": step["for"]}
                if step.get("hold"):
                    self.frame(
                        "assistant",
                        [{"type": "tool_use", "id": "toolu_hold", "name": "Bash", "input": given}],
                    )
                    return
                self.tool("Bash", given, step["output"], step.get("seconds", 0.4), step.get("ask", False))
            elif "subagent" in step:
                self.tool(
                    "Task",
                    {"description": step["subagent"], "prompt": step["task"], "subagent_type": "Explore"},
                    [{"type": "text", "text": step["answer"]}],
                )
        send(
            {
                "type": "result",
                "subtype": "success",
                "is_error": False,
                "stop_reason": "end_turn",
                "session_id": self.session,
                "modelUsage": {self.running(): {"contextWindow": 200000}},
                "uuid": str(uuid.uuid4()),
            }
        )
        send({"type": "command_lifecycle", "command_uuid": prompt_id, "state": "completed"})

    def serve(self):
        for line in sys.stdin:
            message = json.loads(line)
            if message.get("type") == "control_request":
                self.control(message)
            elif message.get("type") == "user":
                content = message["message"]["content"]
                text = content if isinstance(content, str) else "".join(b.get("text", "") for b in content)
                threading.Thread(target=self.turn, args=(text, message.get("uuid", "")), daemon=True).start()


# --- Codex, as its app server ---------------------------------------------


class Codex:
    def __init__(self):
        self.thread, self.turns, self.answers = "", 0, {}
        self.cwd = os.getcwd()

    def notify(self, method, **params):
        send({"method": method, "params": {"threadId": self.thread, **params}})

    def item(self, turn, item, finished=None, seconds=0.3):
        self.notify("item/started", turnId=turn, startedAtMs=now_ms(), item=item)
        if finished is None:
            return
        time.sleep(seconds)
        self.notify("item/completed", turnId=turn, completedAtMs=now_ms(), item={**item, **finished})

    def command(self, command, cwd):
        return {
            "type": "commandExecution",
            "id": "call-" + uuid.uuid4().hex[:8],
            "command": "/bin/zsh -lc '%s'" % command,
            "cwd": cwd,
            "processId": None,
            "source": "agent",
            "status": "inProgress",
            "commandActions": [{"type": "unknown", "command": command}],
            "aggregatedOutput": None,
            "exitCode": None,
            "durationMs": None,
        }

    def turn(self, turn, prompt):
        self.notify("turn/started", turn={"id": turn, "status": "inProgress", "items": []})
        for step in scenario(prompt):
            time.sleep(step.get("wait", 0.1))
            if "think" in step:
                item = {"type": "reasoning", "id": "rs-" + uuid.uuid4().hex[:8], "summary": [], "content": []}
                self.item(turn, item, {"summary": [step["think"]]})
            elif "say" in step:
                item = {"type": "agentMessage", "id": "msg-" + uuid.uuid4().hex[:8], "text": ""}
                self.notify("item/started", turnId=turn, startedAtMs=now_ms(), item=item)
                self.notify("item/agentMessage/delta", turnId=turn, itemId=item["id"], delta=step["say"])
                self.notify(
                    "item/completed", turnId=turn, completedAtMs=now_ms(), item={**item, "text": step["say"]}
                )
            elif "edit" in step:
                carry_out(step)
                old, new = step["old"].rstrip("\n").split("\n"), step["new"].rstrip("\n").split("\n")
                at = 1
                for number, line in enumerate(open(step["edit"]).read().split("\n"), 1):
                    if line == new[0]:
                        at = number
                        break
                diff = "@@ -%d,%d +%d,%d @@\n" % (at, len(old), at, len(new))
                diff += "".join("-%s\n" % line for line in old) + "".join("+%s\n" % line for line in new)
                change = {
                    "path": os.path.join(self.cwd, step["edit"]),
                    "kind": {"type": "update", "move_path": None},
                    "diff": diff,
                }
                item = {
                    "type": "fileChange",
                    "id": "call-" + uuid.uuid4().hex[:8],
                    "status": "inProgress",
                    "changes": [change],
                }
                self.item(turn, item, {"status": "completed"})
            elif "run" in step:
                item = self.command(step["run"], self.cwd)
                self.notify("item/started", turnId=turn, startedAtMs=now_ms(), item=item)
                if step.get("ask"):
                    ask = "approval-" + item["id"]
                    self.answers[ask] = threading.Event()
                    send(
                        {
                            "id": ask,
                            "method": "item/commandExecution/requestApproval",
                            "params": {
                                "threadId": self.thread,
                                "turnId": turn,
                                "itemId": item["id"],
                                "startedAtMs": now_ms(),
                                "reason": step["for"],
                                "command": step["run"],
                                "cwd": self.cwd,
                                "commandActions": [],
                            },
                        }
                    )
                    self.answers[ask].wait()
                time.sleep(step.get("seconds", 0.4))
                done = {"status": "completed", "aggregatedOutput": step["output"], "exitCode": 0, "durationMs": 900}
                self.notify("item/completed", turnId=turn, completedAtMs=now_ms(), item={**item, **done})
        tokens = {
            "totalTokens": 61200,
            "inputTokens": 58000,
            "cachedInputTokens": 41000,
            "outputTokens": 3200,
            "reasoningOutputTokens": 900,
        }
        self.notify(
            "thread/tokenUsage/updated",
            turnId=turn,
            tokenUsage={"total": tokens, "last": tokens, "modelContextWindow": 258400},
        )
        self.notify("turn/completed", turn={"id": turn, "status": "completed", "items": [], "error": None})

    def answer(self, method, params):
        if method == "initialize":
            home = os.environ.get("CODEX_HOME", os.path.expanduser("~/.codex"))
            return {"userAgent": "codex/0.174.0", "codexHome": home, "platformFamily": "unix", "platformOs": "macos"}
        if method == "account/read":
            account = {"type": "chatgpt", "email": "demo@example.com", "planType": "plus"}
            return {"account": account, "requiresOpenaiAuth": True}
        if method == "config/read":
            return {"config": {"model": "gpt-5.5", "model_reasoning_effort": "high"}, "origins": {}}
        if method in ("thread/start", "thread/resume"):
            self.thread = params.get("threadId") or "thr-" + uuid.uuid4().hex[:12]
            self.cwd = params.get("cwd") or self.cwd
            return {
                "thread": {"id": self.thread, "cwd": self.cwd, "turns": []},
                "model": "gpt-5.5",
                "reasoningEffort": "high",
                "approvalPolicy": "on-request",
            }
        if method == "model/list":
            efforts = [{"reasoningEffort": e, "description": e} for e in ("low", "medium", "high", "xhigh")]
            model = {
                "id": "gpt-5.5",
                "model": "gpt-5.5",
                "displayName": "GPT-5.5",
                "description": "For most work",
                "hidden": False,
                "isDefault": True,
                "defaultReasoningEffort": "medium",
                "supportedReasoningEfforts": efforts,
            }
            return {"data": [model], "nextCursor": None}
        if method == "skills/list":
            return {"data": []}
        if method in ("thread/list", "thread/items/list"):
            return {"data": [], "nextCursor": None}
        if method == "account/rateLimits/read":
            limits = {
                "limitId": "codex",
                "limitName": None,
                "primary": {"usedPercent": 18, "windowDurationMins": 10080, "resetsAt": int(time.time()) + 260000},
                "secondary": None,
            }
            return {"rateLimits": limits, "rateLimitsByLimitId": {"codex": limits}}
        if method in ("thread/name/set", "turn/interrupt", "account/logout"):
            return {}
        return None

    def serve(self):
        for line in sys.stdin:
            message = json.loads(line)
            method, params = message.get("method"), message.get("params") or {}
            if method is None:
                if message.get("id") in self.answers:
                    self.answers[message["id"]].set()
            elif method == "turn/start":
                self.turns += 1
                turn = "turn-%d" % self.turns
                send({"id": message["id"], "result": {"turn": {"id": turn, "status": "inProgress", "items": []}}})
                text = "".join(part.get("text", "") for part in params.get("input", []))
                threading.Thread(target=self.turn, args=(turn, text), daemon=True).start()
            elif "id" in message:
                result = self.answer(method, params)
                if result is None:
                    send({"id": message["id"], "error": {"code": -32601, "message": "no " + method}})
                else:
                    send({"id": message["id"], "result": result})


# --- OpenCode, which speaks ACP itself ------------------------------------


class OpenCode:
    def __init__(self):
        self.session = "ses_" + uuid.uuid4().hex[:12]

    def update(self, **update):
        send({"jsonrpc": "2.0", "method": "session/update", "params": {"sessionId": self.session, "update": update}})

    def turn(self, asked, prompt):
        for step in scenario(prompt):
            time.sleep(step.get("wait", 0.1))
            message = "msg_" + uuid.uuid4().hex[:8]
            if "say" in step:
                self.update(
                    sessionUpdate="agent_message_chunk",
                    messageId=message,
                    content={"type": "text", "text": step["say"]},
                )
                continue
            if "think" in step:
                self.update(
                    sessionUpdate="agent_thought_chunk",
                    messageId=message,
                    content={"type": "text", "text": step["think"]},
                )
                continue
            call = "call_" + uuid.uuid4().hex[:8]
            if "edit" in step:
                carry_out(step)
                path = os.path.abspath(step["edit"])
                told = {
                    "title": step["edit"],
                    "kind": "edit",
                    "locations": [{"path": path}],
                    "content": [{"type": "diff", "path": path, "oldText": step["old"], "newText": step["new"]}],
                }
            else:
                told = {
                    "title": step["for"],
                    "kind": "execute",
                    "rawInput": {"command": step["run"]},
                    "content": [{"type": "content", "content": {"type": "text", "text": step["output"]}}],
                }
            self.update(sessionUpdate="tool_call", toolCallId=call, status="in_progress", **told)
            time.sleep(0.2)
            self.update(sessionUpdate="tool_call_update", toolCallId=call, status="completed")
        self.update(sessionUpdate="usage_update", size=200000, used=21400, cost={"amount": 0, "currency": "USD"})
        send({"jsonrpc": "2.0", "id": asked, "result": {"stopReason": "end_turn"}})

    def serve(self):
        model = {
            "id": "model",
            "name": "Model",
            "category": "model",
            "type": "select",
            "currentValue": "demo",
            "options": [{"name": "Demo model", "value": "demo"}],
        }
        for line in sys.stdin:
            message = json.loads(line)
            method, params = message.get("method"), message.get("params") or {}
            if "id" not in message or method is None:
                continue
            if method == "initialize":
                result = {
                    "protocolVersion": 1,
                    "agentCapabilities": {
                        "loadSession": True,
                        "promptCapabilities": {"embeddedContext": True, "image": True},
                        "sessionCapabilities": {"list": {}, "resume": {}, "close": {}},
                    },
                    "agentInfo": {"name": "OpenCode", "version": "2.4.1"},
                    "authMethods": [],
                }
            elif method == "session/new":
                result = {"sessionId": self.session, "configOptions": [model]}
            elif method == "session/prompt":
                text = "".join(part.get("text", "") for part in params.get("prompt", []))
                threading.Thread(target=self.turn, args=(message["id"], text), daemon=True).start()
                continue
            elif method == "session/list":
                result = {"sessions": []}
            else:
                result = {"configOptions": [model]}
            send({"jsonrpc": "2.0", "id": message["id"], "result": result})


def main():
    if "--version" in ARGS:
        print({"claude": "2.1.346 (Claude Code)", "codex": "codex-cli 0.174.0"}.get(NAME, "2.4.1"))
    elif NAME == "claude" and "auth" in ARGS:
        print(json.dumps({"loggedIn": True, "authMethod": "claude.ai", "apiProvider": "firstParty"}))
    elif NAME == "codex" and "login" in ARGS:
        print("Logged in using ChatGPT")
    else:
        {"claude": Claude, "codex": Codex, "opencode": OpenCode}[NAME]().serve()


main()
