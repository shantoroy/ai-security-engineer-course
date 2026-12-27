"""Video 3.7: every attack becomes a test. No model needed.  Run: pytest test_schema.py"""
import pytest
from pydantic import ValidationError

from schema import TicketAction

GOOD = {"action": "refund", "order_id": "ORD-000005", "amount": 40, "message": "Sorry about that."}
BAD = [
    {"action": "delete_account"},
    {"order_id": "1; DROP TABLE orders"},
    {"amount": 9000},
    {"amount": -5},
    {"message": "x" * 801},
    {"is_admin": True},
]


def test_good_form_is_accepted():
    TicketAction(**GOOD)


@pytest.mark.parametrize("change", BAD)
def test_rejected(change):
    with pytest.raises(ValidationError):
        TicketAction(**{**GOOD, **change})
