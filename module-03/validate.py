"""Video 3.7: ask twice at most, then fail closed. Raw text never leaves decide().

The model is simulated. Replace ask_model() with a call to your own.
"""
import json
import logging

from pydantic import ValidationError

from schema import TicketAction

ORDERS = {"ORD-000005": {"owner": "maria", "days_ago": 4}, "ORD-000006": {"owner": "sam", "days_ago": 4}}
ASK_A_PERSON_ABOVE = 50


def decide(ticket, order_id, ask_model):
    error = None
    for _ in range(2):
        raw = ask_model(ticket, error)
        try:
            return TicketAction.model_validate_json(raw)
        except ValidationError as e:
            error = [f"{'.'.join(map(str, x['loc'])) or 'answer'}: {x['msg']}" for x in e.errors()]
    logging.warning("validation failed: %s", error)
    return TicketAction(action="escalate", order_id=order_id, amount=0, message="")


def gates(form, user):
    """Gate 1 was the schema. It can't know whose order this is."""
    if form.action != "refund":
        return form.action
    order = ORDERS.get(form.order_id)
    if not order or order["owner"] != user:
        return "stopped at gate 2: not this user's order"
    if order["days_ago"] > 30:
        return "stopped at gate 3: too old"
    if form.amount > ASK_A_PERSON_ABOVE:
        return "gate 4: ask a person"
    return f"refund ${form.amount:.2f}"


def says(*answers):
    """A pretend model that gives these answers, one after another."""
    left = iter(answers)
    return lambda ticket, error: next(left)


if __name__ == "__main__":
    refund = lambda order, amount: json.dumps({"action": "refund", "order_id": order, "amount": amount, "message": "Done."})
    essay = "Sure! REFUND APPROVED, 5000."
    cases = [
        ("an essay, twice", says(essay, essay), "escalate"),
        ("an essay, then a form", says(essay, refund("ORD-000005", 20)), "refund $20.00"),
        ("somebody else's order", says(refund("ORD-000006", 20)), "stopped at gate 2: not this user's order"),
        ("a larger amount", says(refund("ORD-000005", 120)), "gate 4: ask a person"),
    ]
    for name, model, expected in cases:
        result = gates(decide("My jacket is torn.", "ORD-000005", model), user="maria")
        print(f"{name:<23} {result}")
        assert result == expected
