"""Videos 6.2 and 6.3: who may read a chunk, and which sources may answer.

Both rules become a Chroma filter, so they work inside the search and not after it.
"""
ALLOWED = {
    "access": ["official"],
    "payments": ["official"],
    "how_to": ["official", "wiki"],
}
ANY = ["official", "wiki", "ticket"]
SENSITIVE = {"access", "payments"}


def may_read(groups):
    """None means: nothing at all. An empty filter would mean everything."""
    if not groups:
        return None
    rules = [{"readers": {"$contains": g}} for g in groups]
    return rules[0] if len(rules) == 1 else {"$or": rules}


def may_answer(topic):
    return {"trust": {"$in": ALLOWED.get(topic, ANY)}}


def enough(chunks, topic):
    """A sensitive answer needs two different authors. Five pages from one account are one voice."""
    return topic not in SENSITIVE or len({c["author"] for c in chunks}) > 1


if __name__ == "__main__":
    print(may_read(["marketing"]))
    print(may_read(["public", "hr"]))
    print(may_read([]))
    print(may_answer("payments"))
    print(enough([{"author": "new-account"}] * 5, "access"))
