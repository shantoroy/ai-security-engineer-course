"""How the agent talks to a server: over the network, or over an open line to a program."""
import atexit
import json
import subprocess
import urllib.request
from pathlib import Path

VERSION = "2026-07-28"
META = {"io.modelcontextprotocol/protocolVersion": VERSION, "io.modelcontextprotocol/clientCapabilities": {}}
BOX = "box:server-a"
LINES = {}


def call(server, method, token=None, **params):
    msg = {"jsonrpc": "2.0", "id": 1, "method": method, "params": {**params, "_meta": META}}
    if server == BOX:
        out = over_line(msg)
    else:
        headers = {"Content-Type": "application/json", "Accept": "application/json, text/event-stream",
                   "MCP-Protocol-Version": VERSION, "Mcp-Method": method, "Authorization": f"Bearer {token}"}
        if "name" in params:
            headers["Mcp-Name"] = params["name"]
        with urllib.request.urlopen(urllib.request.Request(server, json.dumps(msg).encode(), headers), timeout=10) as r:
            out = json.load(r)
    if "error" in out:
        raise RuntimeError(out["error"]["message"])
    return out["result"]


def over_line(msg, command=("sh", str(Path(__file__).with_name("start_a.sh")))):
    if BOX not in LINES:
        LINES[BOX] = subprocess.Popen(command, stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
        atexit.register(LINES[BOX].terminate)
    p = LINES[BOX]
    p.stdin.write(json.dumps(msg) + "\n")
    p.stdin.flush()
    line = p.stdout.readline()
    if not line:
        raise RuntimeError("the box didn't answer: is Docker running?")
    return json.loads(line)
