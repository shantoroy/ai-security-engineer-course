"""Video 7.4: may they use it, is it theirs, is it sensible?  Run: python refund_tool.py"""
import sqlite3
from dataclasses import dataclass
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, ValidationError


class Denied(Exception):
    pass


@dataclass
class Session:                       # built from the login, never by the model
    user_id: str
    scopes: frozenset


class OrderAction(BaseModel):        # the model fills in this form, and writes no commands
    model_config = ConfigDict(extra="forbid")
    action: Literal["refund", "replace", "cancel"]
    order_id: int = Field(gt=0)
    reason: Literal["late", "broken", "wrong item"]


def shop():
    db = sqlite3.connect(":memory:")
    db.execute("CREATE TABLE orders (id INTEGER, owner TEXT, paid REAL, refunded REAL)")
    db.executemany("INSERT INTO orders VALUES (?, ?, ?, ?)", [(77, "maya", 40, 0), (78, "sam", 90, 0)])
    return db


def refund(db, session, order_id, amount):
    if "refund:create" not in session.scopes:
        raise Denied("function not allowed")

    order = db.execute("SELECT paid, refunded FROM orders WHERE id = ? AND owner = ?",
                       (order_id, session.user_id)).fetchone()
    if order is None:
        raise Denied("order not found")          # we don't say that it exists

    paid, refunded = order
    if not 0 < amount <= paid - refunded:
        raise Denied("amount out of range")

    # one statement checks the limit again, so two calls at the same time can't both win
    done = db.execute("UPDATE orders SET refunded = refunded + ? WHERE id = ? AND owner = ? AND refunded + ? <= paid",
                      (amount, order_id, session.user_id, amount))
    if done.rowcount != 1:
        raise Denied("amount out of range")
    db.commit()
    return f"refunded ${amount:g} on order {order_id}"


if __name__ == "__main__":
    db, maya = shop(), Session("maya", frozenset({"refund:create"}))
    for who, order_id, amount in ((maya, 77, 5000), (maya, 78, 20), (Session("maya", frozenset()), 77, 20), (maya, 77, 40), (maya, 77, 1)):
        try:
            print(order_id, amount, refund(db, who, order_id, amount))
        except Denied as e:
            print(order_id, amount, "denied:", e)
    try:
        OrderAction.model_validate_json('{"action": "refund", "order_id": 77, "reason": "late; delete everything"}')
    except ValidationError as e:
        print("form refused:", e.errors()[0]["loc"][0])
