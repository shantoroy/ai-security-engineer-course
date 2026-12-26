"""Video 2.6: filter by user first, then rank.

The vectors are tiny and made up. A real embedding model returns hundreds of numbers or more.
"""
from math import hypot

CHUNKS = [
    {"text": "Memo: the Berlin office will close.", "vector": (0.99, 0.10), "allowed_groups": {"executives"}},
    {"text": "The Berlin office opens at 9.", "vector": (0.90, 0.40), "allowed_groups": {"staff", "executives"}},
    {"text": "How to book a desk in Berlin.", "vector": (0.80, 0.60), "allowed_groups": {"staff", "executives"}},
    {"text": "Lunch menu.", "vector": (0.05, 0.99), "allowed_groups": {"staff", "executives"}},
]


def cosine(a, b):
    return (a[0] * b[0] + a[1] * b[1]) / (hypot(*a) * hypot(*b))


def search(query_vector, top_k, groups=None):
    """With groups, only chunks those groups may read are ever considered."""
    candidates = [c for c in CHUNKS if groups is None or c["allowed_groups"] & groups]
    return sorted(candidates, key=lambda c: cosine(query_vector, c["vector"]), reverse=True)[:top_k]


if __name__ == "__main__":
    question = (1.0, 0.1)            # "What are the plans for the Berlin office?"
    junior = {"staff"}

    print("Wrong: rank first, hope to filter later")
    pulled = search(question, top_k=2)
    print("  pulled out of the database:", [c["text"] for c in pulled])
    print("  left after filtering:      ", [c["text"] for c in pulled if c["allowed_groups"] & junior])

    print("Right: only allowed chunks are considered")
    hits = search(question, top_k=2, groups=junior)
    print("  pulled out of the database:", [c["text"] for c in hits])

    assert all(c["allowed_groups"] & junior for c in hits)
    assert len(hits) == 2
