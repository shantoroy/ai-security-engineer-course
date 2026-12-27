"""Video 3.1: the model asks, and your code decides.

Everything the model writes is only a request. The user comes from the session, never from the model.
"""
from dataclasses import dataclass, field


@dataclass
class Call:                 # written by the model, so don't trust it
    name: str
    args: dict


@dataclass
class Tool:
    run: object
    schema: dict            # argument name -> type
    allowed: object         # (user, args) -> bool
    risky: bool = False


@dataclass
class Session:              # filled in at login
    user: str
    approved: set = field(default_factory=set)   # exact calls a person has said yes to


ORDERS = {5: {"owner": "maria", "status": "arrives Friday"}, 6: {"owner": "sam", "status": "lost"}}
LOG = []


def owns_order(user, args):
    return ORDERS.get(args["order_id"], {}).get("owner") == user


TOOLS = {
    "order_status": Tool(lambda order_id: ORDERS[order_id]["status"], {"order_id": int}, owns_order),
    "refund": Tool(lambda order_id, amount: f"refunded ${amount}", {"order_id": int, "amount": int}, owns_order, risky=True),
}


def key(call):
    return call.name, tuple(sorted(call.args.items()))


def decide(call, session):
    tool = TOOLS.get(call.name)                                   # known tools only
    if tool is None:
        return "DENIED: unknown tool"
    if call.args.keys() != tool.schema.keys() or any(type(call.args[k]) is not t for k, t in tool.schema.items()):
        return "DENIED: wrong arguments"                          # right shape
    if not tool.allowed(session.user, call.args):
        return "DENIED: not allowed for this user"                # right person
    if tool.risky and key(call) not in session.approved:
        return "WAIT: ask a person"                               # yes to this exact call
    session.approved.discard(key(call))                           # one yes, one run
    return tool.run(**call.args)


def run_tool(call, session):
    result = decide(call, session)
    LOG.append((session.user, call.name, result))                 # refusals are logged, too
    return result


if __name__ == "__main__":
    maria = Session("maria")
    refund = Call("refund", {"order_id": 5, "amount": 40})
    steps = [
        ("her own order", Call("order_status", {"order_id": 5}), "arrives Friday"),
        ("somebody else's order", Call("order_status", {"order_id": 6}), "DENIED: not allowed for this user"),
        ("a tool that doesn't exist", Call("delete_all", {}), "DENIED: unknown tool"),
        ("an extra argument", Call("order_status", {"order_id": 5, "user": "admin"}), "DENIED: wrong arguments"),
        ("a refund", refund, "WAIT: ask a person"),
    ]
    for name, call, expected in steps:
        result = run_tool(call, maria)
        print(f"{name:<27} {result}")
        assert result == expected

    maria.approved.add(key(refund))
    print(f"{'the refund, after a yes':<27} {run_tool(refund, maria)}")
    print(f"{'the same refund again':<27} {run_tool(refund, maria)}")
    assert [r for *_, r in LOG[-2:]] == ["refunded $40", "WAIT: ask a person"]
