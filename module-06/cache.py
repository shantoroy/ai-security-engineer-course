"""Videos 6.5 and 6.8: a semantic cache that can't answer across companies or groups."""
import json
import math
import re
import time
from hashlib import sha256

PERSONAL = re.compile(r"\b(my|me|i|mine|balance|account)\b", re.I)


def is_personal(question):
    """shortcut: a word list, use your own list of topics in production"""
    return bool(PERSONAL.search(question))


def box(tenant, groups, index_version):
    """Who may share an answer. JSON keeps the parts apart, so ("a", "b,c") and ("a,b", "c") differ."""
    return sha256(json.dumps([tenant, sorted(groups), index_version]).encode()).hexdigest()


def closeness(a, b):
    return sum(x * y for x, y in zip(a, b)) / (math.hypot(*a) * math.hypot(*b))


class Cache:
    def __init__(self, min_score=0.95, ttl_seconds=3600, clock=time.monotonic):
        self.min_score, self.ttl, self.clock, self.entries = min_score, ttl_seconds, clock, {}

    def find(self, box, vector):
        alive = [e for e in self.entries.get(box, []) if e["expires"] > self.clock()]
        self.entries[box] = alive
        best = max(alive, key=lambda e: closeness(e["vector"], vector), default=None)
        return best["answer"] if best and closeness(best["vector"], vector) >= self.min_score else None

    def save(self, box, vector, answer):
        self.entries.setdefault(box, []).append({"vector": vector, "answer": answer, "expires": self.clock() + self.ttl})


if __name__ == "__main__":
    cache, question = Cache(), (0.114, -0.302, 0.9)
    cache.save(box("company-a", ["director"], 1), question, "18 percent, until June 2027.")
    for who in (("company-a", ["director"], 1), ("company-b", ["director"], 1), ("company-a", ["intern"], 1), ("company-a", ["director"], 2)):
        print(who, "->", cache.find(box(*who), question))
