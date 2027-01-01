"""Video 8.7: compare the settings files in a project with the approved list.  Run: python check_mcp.py sample-project

It ends with an error if something isn't approved, so a pipeline stops. The video shows the idea. This version also
checks the environment settings, because they can change what a command really starts.
"""
import json
import sys
from pathlib import Path

from find_mcp import CHANGES_PROGRAM, settings

OK = json.loads(Path(__file__).with_name("approved.json").read_text())
KNOWN = {"type", "command", "args", "env", "url", "headers"}


def approved(server):
    """By command or address, never by name."""
    if server is None or set(server) - KNOWN or ("url" in server) == ("command" in server):
        return False
    if "url" in server:
        return any(server["url"] == ok.get("url") for ok in OK)
    what, env = [server["command"], *server.get("args", [])], set(server.get("env", {}))
    return not env & CHANGES_PROGRAM and any(what == ok.get("command") and env <= set(ok.get("env", [])) for ok in OK)


def main(folder):
    bad = 0
    for file, name, server in settings(folder):
        if not approved(server):
            bad += 1
            s = server or {}
            print(f"{file}: {name} is not approved: {s.get('url') or [s.get('command'), *s.get('args', [])]}")
            if s.get("env"):
                print("  sets:", ", ".join(s["env"]))          # names only: the values may be secret
            print("  Ask here: https://wiki.acme.com/mcp (usually two days)")
    print(bad, "not approved")
    return bad


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else ".") > 0)
