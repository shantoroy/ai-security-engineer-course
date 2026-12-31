"""Video 7.7: a yes for one exact call, caps on the damage, and no double payment.  Run: python approval_gate.py"""
import json
import time
from collections import Counter
from hashlib import sha256
from pathlib import Path

LIMITS = json.loads(Path(__file__).with_name("limits.json").read_text())


def fingerprint(tool, args, user, task):
    return sha256(json.dumps([tool, args, user, task], sort_keys=True).encode()).hexdigest()


class Approvals:
    def __init__(self):
        self.waiting = {}

    def approve(self, person, tool, args, user, task, now=None):
        self.waiting[fingerprint(tool, args, user, task)] = {"by": person, "until": (now or time.time()) + 600}

    def may_run(self, tool, args, user, task, now=None):
        yes = self.waiting.pop(fingerprint(tool, args, user, task), None)      # works once
        return yes is not None and (now or time.time()) < yes["until"]


class Caps:
    """Pair a size with a count. A tool without limits doesn't run."""

    def __init__(self, limits=LIMITS):
        self.limits, self.calls, self.money = limits, Counter(), Counter()

    def check(self, tool, task, day, amount=0, records=0):
        limit = self.limits.get(tool)
        if limit is None:
            return "no limits written for this tool"
        if amount < 0 or records < 0:
            return "a negative size"
        if amount > limit.get("max_amount", 0) or records > limit.get("max_records", 0):
            return "too big"
        if self.calls[tool, task] >= limit["per_task"]:
            return "too often in this task"
        if self.calls[tool, day] >= limit.get("per_day", float("inf")):
            return "too often today"
        if self.money[tool, day] + amount > limit.get("per_day_total", float("inf")):
            return "daily total reached"
        self.calls[tool, task] += 1
        self.calls[tool, day] += 1
        self.money[tool, day] += amount
        return "ok"


class Payments:
    """Remembers action numbers, so a restart can't pay twice."""

    def __init__(self):
        self.done = {}

    def pay(self, action_no, supplier, amount):
        if action_no in self.done:
            return "already done"
        self.done[action_no] = (supplier, amount)
        return "paid"


if __name__ == "__main__":
    a = Approvals()
    a.approve("dana", "pay", {"supplier": 12, "amount": 1840}, "maya", "t-1")
    print("98,000 to supplier 90:", a.may_run("pay", {"supplier": 90, "amount": 98000}, "maya", "t-1"))
    print("1,840 to supplier 12: ", a.may_run("pay", {"supplier": 12, "amount": 1840}, "maya", "t-1"))
    print("the same yes again:   ", a.may_run("pay", {"supplier": 12, "amount": 1840}, "maya", "t-1"))
    caps = Caps()
    paid = sum(100 for i in range(300) if caps.check("refund", f"task {i}", "monday", amount=100) == "ok")
    print(f"300 bad refunds of $100: ${paid:,} gone, then it stops")
    bank = Payments()
    print("invoice 31:", bank.pay("a-207", 12, 1840), "| after a restart:", bank.pay("a-207", 12, 1840))
