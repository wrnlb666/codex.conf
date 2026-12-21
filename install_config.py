#!/usr/bin/env python3

import json
import subprocess

settings = {
    "agents.max_threads": None,
    "agents.enabled": True,
    "agents.max_concurrent_threads_per_session": 4,
    "agents.default_subagent_model": "gpt-6.2-sol",
    "agents.default_subagent_reasoning_effort": "medium",
}

with subprocess.Popen(
    ["codex", "app-server", "--listen", "stdio://"],
    stdin=subprocess.PIPE,
    stdout=subprocess.PIPE,
    text=True,
    encoding="utf-8",
) as server:

    def send(method, params=None, request_id=None):
        message = {"method": method}
        if params is not None:
            message["params"] = params
        if request_id is not None:
            message["id"] = request_id
        server.stdin.write(json.dumps(message) + "\n")
        server.stdin.flush()
        if request_id is None:
            return
        for line in server.stdout:
            reply = json.loads(line)
            if reply.get("id") == request_id:
                if "error" in reply:
                    raise SystemExit(reply["error"]["message"])
                return reply["result"]
        raise SystemExit("Codex app-server exited without a reply.")

    try:
        send("initialize", {"clientInfo": {"name": "config-cli", "version": "1"}}, 0)
        send("initialized")
        result = send(
            "config/batchWrite",
            {
                "edits": [
                    {"keyPath": key, "value": value, "mergeStrategy": "upsert"}
                    for key, value in settings.items()
                ]
            },
            1,
        )
        print(json.dumps(result, ensure_ascii=False))
    finally:
        server.stdin.close()
