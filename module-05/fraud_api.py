"""Video 5.6: give away less with every answer. The model is a made-up formula."""
import logging
from collections import Counter
from dataclasses import dataclass

logging.basicConfig(level=logging.INFO, format="   log: %(message)s")
log = logging.getLogger("fraud")
HARD_LIMIT = 10_000
PER_DAY = 200


@dataclass
class Payment:
    id: str
    amount: float
    new_device: bool


class TooManyRequests(Exception):
    pass


class Limiter:
    """shortcut: counts in memory and never resets, use a shared store with a daily key in production"""
    def __init__(self):
        self.calls = Counter()

    def check(self, account, per_day):
        self.calls[account] += 1
        if self.calls[account] > per_day:
            raise TooManyRequests(account)


limiter = Limiter()


def model_score(payment):
    return min(0.99, 0.1 + payment.amount / 20_000 + 0.312384 * payment.new_device)


def before(payment):
    fraud = model_score(payment)
    return {"fraud": round(fraud, 6), "ok": round(1 - fraud, 6)}      # a detailed map for an attacker


def after(account, payment):
    limiter.check(account, per_day=PER_DAY)
    if payment.amount > HARD_LIMIT:                  # a rule no clever input can talk its way around
        return {"decision": "review"}
    score = model_score(payment)
    log.info("%s %s %.3f", account, payment.id, score)                # the detail stays with you
    return {"decision": "review" if score > 0.5 else "approved"}


if __name__ == "__main__":
    payment = Payment("pay-1", 900, True)
    print("before:", before(payment))
    print("after: ", after("shop-7", payment))
