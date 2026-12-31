"""Video 7.8: which agents use this part, and what changed since yesterday?  Run: python agbom_diff.py"""
import copy
import json
from pathlib import Path


def find(boms, name, version=None):
    return [(b["agent"]["agent_id"], c["version"]) for b in boms for c in b["components"]
            if c["name"] == name and version in (None, c["version"])]


def diff(old, new):
    a, b = ({c["id"]: c for c in x["components"]} for x in (old, new))
    out = [f"+ {b[i]['type']} {b[i]['name']}" + (" (added while running)" if b[i].get("registration_provenance", {}).get("origin") != "system" else "")
           for i in b.keys() - a.keys()]
    out += [f"- {a[i]['type']} {a[i]['name']}" for i in a.keys() - b.keys()]
    out += [f"~ {b[i]['type']} {b[i]['name']} changed" for i in a.keys() & b.keys() if a[i] != b[i]]
    return sorted(out)


if __name__ == "__main__":
    yesterday = json.loads(Path(__file__).with_name("agbom.json").read_text())
    today = copy.deepcopy(yesterday)
    today["components"].append({"id": "tool-mail", "type": "tool", "name": "send_email", "version": "0.1.0",
                                "registration_provenance": {"provenance_id": "r9", "origin": "tool_output"}})
    print("who uses refund?", find([today], "refund"))
    print("since yesterday:", diff(yesterday, today) or "no change")
