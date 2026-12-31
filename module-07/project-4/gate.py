"""The gate: every tool call passes here. There's no AI in this file, so you can test every line."""
import json
from dataclasses import dataclass
from pathlib import Path

from approval import ask_person

HERE = Path(__file__).parent
POLICY = json.loads((HERE / "policy.json").read_text())
STOP_FILE = HERE / "STOP"                    # "touch STOP" in this folder, while the agent is running


class Stop(Exception):
    """Ends the whole task."""


@dataclass
class Session:
    user: str                                # both come from the login, never from the model
    role: str
    calls: int = 0


def verdict(session, name, args):
    if STOP_FILE.exists():
        raise Stop("switched off")
    session.calls += 1
    if session.calls > POLICY["max_calls"]:
        raise Stop("too many calls")
    may = set(POLICY["roles"].get(session.role, [])) & set(POLICY["agent"])
    if name not in may:
        return "deny"
    to = str(args.get("to", ""))
    outside = name == "draft_email" and (to.count("@") != 1 or not to.endswith(POLICY["own_domain"]))
    if name in POLICY["approve"] or outside:
        return "allow" if ask_person(session, name, args) else "deny"
    return "allow"


def run_tool(session, tools, name, args):
    decision = verdict(session, name, args)
    print(f"{session.user}  {name}  {args}  {decision}")
    if decision != "allow":
        return "refused"
    try:
        return tools[name](**args)
    except (KeyError, TypeError, ValueError):    # small models often send wrong values
        return "error: check the values"
