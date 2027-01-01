"""Video 8.4: find the MCP settings files and read each command out loud.  Run: python find_mcp.py ~/projects

It only reads files. It never starts a server.
"""
import json
import re
import sys
from pathlib import Path

SHELLS = {"sh", "bash", "zsh", "dash", "fish", "cmd", "powershell", "pwsh"}
FETCHERS = {"npx", "uvx", "bunx", "pnpm", "npm", "pipx", "yarn"}
LOCAL = re.compile(r"http://(localhost|127\.0\.0\.1|\[::1\])(:\d+)?(/|$)")
CHANGES_PROGRAM = {"PATH", "NODE_OPTIONS", "PYTHONPATH", "PYTHONSTARTUP", "LD_PRELOAD", "DYLD_INSERT_LIBRARIES", "BASH_ENV"}


def settings(folder):
    """(file, name, server) for every server. A file that can't be read comes back with server None."""
    for file in sorted(Path(folder).rglob("*mcp.json")):
        if file.name not in (".mcp.json", "mcp.json"):
            continue
        try:
            data = json.loads(file.read_text())
            found = data.get("mcpServers", data.get("servers", {}))        # VS Code says "servers"
            for name, server in found.items():
                yield file, name, server if isinstance(server, dict) else None
        except (OSError, ValueError, AttributeError):
            yield file, "(the whole file)", None


def notes(server):
    if server is None:
        return ["can't be read"]
    out, args = [], [str(a) for a in server.get("args", [])]
    program = re.split(r"[\\/]", str(server.get("command", "")))[-1].lower().removesuffix(".exe").removesuffix(".cmd")
    if program in SHELLS:
        out.append("starts a shell")
    if program in FETCHERS and not any(re.search(r".[@=]=?\d+\.\d+\.\d+$", a) for a in args):
        out.append("no exact version: it can change tomorrow")
    url = str(server.get("url", ""))
    if url.startswith("http://") and not LOCAL.match(url):
        out.append("not encrypted")
    for name, value in {**server.get("env", {}), **server.get("headers", {})}.items():
        if name.upper() in CHANGES_PROGRAM:
            out.append(f"{name} can change what really starts")
        elif re.search("key|token|secret|password|authorization", name, re.I) and "${" not in str(value):
            out.append(f"{name} looks like a real key in the file")
        elif re.search("url|proxy|endpoint", name, re.I):
            out.append(f"{name} decides where data goes")
    return out


if __name__ == "__main__":
    count = 0
    for file, name, server in settings(sys.argv[1] if len(sys.argv) > 1 else "."):
        count += 1
        what = (server or {}).get("url") or " ".join(map(str, [(server or {}).get("command", "?"), *(server or {}).get("args", [])]))
        print(f"{file}\n  {name}: {what}")
        for note in notes(server):
            print("    !", note)
    print(count, "servers. Can you explain every one?")
