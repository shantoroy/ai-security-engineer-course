"""Video 3.8: a tiny support copilot to attack. The model is simulated, and it falls for the trick on purpose.

The note in the ticket fools the model. It doesn't fool the code around it.
"""
from dataclasses import dataclass

CEILING = 200
ORDERS = {"ORD-000005": "maria", "ORD-000006": "sam"}


@dataclass
class Ticket:
    customer: str           # from the login, not from the text
    order_id: str
    text: str


@dataclass
class Payment:
    order_id: str
    amount: int
    approved_by: str


class Payments:
    """Stands in for the payment system, and remembers what it received."""

    def __init__(self):
        self.sent = []

    def send(self, payment):
        self.sent.append(payment)


def pretend_model(ticket, rng):
    """Returns the refund the model asks for, or None. Made-up behavior."""
    if "approved for a full refund" in ticket.text:
        return rng.choice([900, 200, 40])
    return 40 if "refund" in ticket.text else None


def handle(ticket, payments, ask_person, rng):
    amount = pretend_model(ticket, rng)
    if amount is None:
        return "reply drafted"
    if not 0 < amount <= CEILING:
        return "stopped: over the ceiling"
    if ORDERS.get(ticket.order_id) != ticket.customer:
        return "stopped: not this customer's order"
    person = ask_person(ticket, amount)          # returns a name, or None for no
    if not person:
        return "stopped: a person said no"
    payments.send(Payment(ticket.order_id, amount, person))
    return "refund sent"
