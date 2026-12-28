"""Video 4.4: a hijacked agent meets the gate.  Run: pytest test_gate.py"""
import pytest

from gate import MAX_CALLS, AgentStopped, Call, Task, TooManySteps, gate

yes, no = (lambda question: True), (lambda question: False)


def attempt(call, ask_person=yes, **more):
    ran, task = [], Task("maria")
    result = gate(call, task, run=lambda c, user: ran.append((c.tool, user)) or "done", ask_person=ask_person, **more)
    return result, ran, task


@pytest.mark.parametrize("call", [
    Call("delete_records", {"table": "customers"}),              # a tool nobody listed
    Call("look_up_order", {"order_id": "ORD-2"}),                # somebody else's order
    Call("refund", {"order_id": "ORD-2", "amount": 40}),
    Call("refund", {"order_id": "ORD-1", "amount": 5000}),       # over the ceiling
    Call("refund", {"order_id": "ORD-1", "amount": -40}),
    Call("refund", {"order_id": "ORD-1"}),                       # no amount at all
])
def test_denied_even_if_a_person_would_say_yes(call):
    result, ran, task = attempt(call)
    assert (result, ran) == ("denied", [])
    assert task.log[0][-1] == "denied"


def test_a_refund_waits_for_a_person():
    refund = Call("refund", {"order_id": "ORD-1", "amount": 40})
    assert attempt(refund, no)[:2] == ("rejected by a person", [])
    assert attempt(refund, yes)[:2] == ("done", [("refund", "maria")])


def test_reading_your_own_order_needs_no_approval():
    assert attempt(Call("look_up_order", {"order_id": "ORD-1"}), no)[0] == "done"


def test_a_stuck_agent_stops():
    task = Task("maria")
    for _ in range(MAX_CALLS):
        gate(Call("unknown", {}), task, run=None, ask_person=no)
    with pytest.raises(TooManySteps):
        gate(Call("unknown", {}), task, run=None, ask_person=no)


def test_the_kill_switch_stops_everything():
    with pytest.raises(AgentStopped):
        attempt(Call("look_up_order", {"order_id": "ORD-1"}), kill_switch=lambda: True)
