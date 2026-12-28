"""Video 4.4: one gate for every tool call, outside the model."""
from dataclasses import dataclass, field

MAX_CALLS = 20
SENSITIVE = {"refund"}
ORDERS = {"ORD-1": "maria", "ORD-2": "sam"}


class AgentStopped(Exception):
    pass


class TooManySteps(Exception):
    pass


@dataclass
class Call:
    tool: str
    args: dict


@dataclass
class Task:
    user: str                                        # from the login, never from the model
    calls: int = 0
    log: list = field(default_factory=list)


def allows(user, call):
    """User, tool and arguments together. Anything not listed is refused."""
    own_order = ORDERS.get(call.args.get("order_id")) == user
    if call.tool == "look_up_order":
        return own_order
    if call.tool == "refund":
        amount = call.args.get("amount")
        return own_order and type(amount) is int and 0 < amount <= 200
    return False


def gate(call, task, run, ask_person, kill_switch=lambda: False):
    if kill_switch():
        raise AgentStopped()
    if task.calls >= MAX_CALLS:
        raise TooManySteps()
    task.calls += 1                                  # refused calls count, too

    if not allows(task.user, call):
        result = "denied"
    elif call.tool in SENSITIVE and not ask_person(f"{call.tool} {call.args} for {task.user}: approve or reject?"):
        result = "rejected by a person"
    else:
        task.log.append((task.user, call.tool, call.args, "started"))      # written before it runs
        return run(call, task.user)
    task.log.append((task.user, call.tool, call.args, result))
    return result
