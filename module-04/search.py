"""Video 4.8: a tiny vector search with the access filter in the wrong place, and in the right place.

Made-up rows. The two numbers stand in for a real embedding.
"""
from dataclasses import dataclass


@dataclass
class Session:                                       # comes from the login, never from the question
    tenant: str
    groups: set


ROWS = [
    {"text": "B's contract: 14 percent discount until June", "vector": (0.90, 0.10), "tenant": "B", "groups": {"sales"}},
    {"text": "B's contract: penalty clause", "vector": (0.88, 0.12), "tenant": "B", "groups": {"sales"}},
    {"text": "A's contract terms: 30 days notice", "vector": (0.80, 0.20), "tenant": "A", "groups": {"staff"}},
    {"text": "A's severance offers", "vector": (0.79, 0.21), "tenant": "A", "groups": {"hr-leads"}},
    {"text": "A's holiday policy", "vector": (0.10, 0.90), "tenant": "A", "groups": {"staff"}},
]


def allowed(session, row):
    return row["tenant"] == session.tenant and bool(row["groups"] & session.groups)


def nearest(rows, vector, top_k):
    return sorted(rows, key=lambda r: sum((a - b) ** 2 for a, b in zip(r["vector"], vector)))[:top_k]


def risky(session, vector, top_k=2):
    hits = nearest(ROWS, vector, top_k)              # another company's rows are already here
    return [h["text"] for h in hits if allowed(session, h)]


def safe(session, vector, top_k=2):
    rows = [r for r in ROWS if allowed(session, r)]  # in a real database, this is the filter inside the query
    return [h["text"] for h in nearest(rows, vector, top_k)]


if __name__ == "__main__":
    me, question = Session("A", {"staff"}), (0.90, 0.10)      # "What are our contract terms?"
    print("filter after the search: ", risky(me, question))
    print("filter inside the search:", safe(me, question))
