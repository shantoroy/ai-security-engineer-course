"""Video 7.8: a guardian on one page.  Run: python guardian.py

It shows the idea of the OWASP Agent Control Standard, not the standard itself. Real guardians speak the official
message format, sign it, and use a policy language: https://github.com/GenAI-Security-Project/agent-control-standard
"""
import json
from pathlib import Path

RULES = {("returns", "get_order"): {},
         ("returns", "refund"): {"max": 100}}


def decide(agent, tool, args):
    rule = RULES.get((agent, tool))
    if rule is None:
        return "deny", "no rule for this tool"

    amount = args.get("amount")
    if tool == "refund" and not (amount and type(amount.get("value")) in (int, float) and amount["value"] > 0):
        return "deny", "no usable amount"
    if amount and amount.get("provenance", {}).get("origin") != "user_input":
        return "ask", "amount came from outside"
    if amount and amount["value"] > rule.get("max", 0):
        return "ask", "above the limit"
    return "allow", "within the rules"


def ask_guardian(guardian, *call):
    """Fail closed: no answer means no."""
    try:
        return guardian(*call)
    except Exception as e:
        return "deny", f"guardian didn't answer ({type(e).__name__})"


if __name__ == "__main__":
    p = json.loads(Path(__file__).with_name("request.json").read_text())["params"]
    call = p["metadata"]["agent_id"], p["payload"]["tool"]["name"], p["payload"]["arguments"]
    print("the request in the file:", decide(*call))
    print("a tool nobody listed:   ", decide("returns", "export_customers", {}))

    def broken(*_):
        raise TimeoutError

    print("guardian is down:       ", ask_guardian(broken, *call))
