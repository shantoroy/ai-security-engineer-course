"""Lock one: a fingerprint of a server's tools. The same code as in video 8.3."""
import json
from hashlib import sha256
from pathlib import Path

PINS = Path(__file__).with_name("pins.json")      # keep this file in your repository, so a change needs a review


class Changed(Exception):
    pass


def fingerprint(tools):
    tools = sorted(tools, key=lambda t: t["name"])
    return sha256(json.dumps(tools, sort_keys=True).encode()).hexdigest()


def load():
    return json.loads(PINS.read_text()) if PINS.exists() else {}


def approve(server, tools):
    """Call this only after a person has read the full text."""
    PINS.write_text(json.dumps(load() | {server: fingerprint(tools)}, indent=2) + "\n")


def check(server, tools):
    if load().get(server) != fingerprint(tools):           # an unknown server is a no, too
        raise Changed(f"{server}: tools changed, ask a person")
    return tools


def show(tools):
    """Every character a model would read. Hidden ones show up as \\u codes."""
    return json.dumps(sorted(tools, key=lambda t: t["name"]), indent=2, sort_keys=True)

