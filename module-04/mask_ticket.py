"""Video 4.3: mask a support ticket before a model learns from it.

shortcut: simple patterns and known customer names only. For real tickets, use a tool that finds personal data.
"""
import re

PATTERNS = [
    (r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+", "[EMAIL]"),
    (r"\b\d{2}-\d{4}\b", "[ACCOUNT]"),
    (r"\b(?:\d{3}[-. ])?\d{3}[-. ]\d{4}\b", "[PHONE]"),
]


def mask(text, names=()):
    for pattern, label in PATTERNS:                  # emails first: they often contain the name
        text = re.sub(pattern, label, text)
    for name in names:
        text = re.sub(rf"\b{re.escape(name)}\b", "[NAME]", text, flags=re.I)
    return text


if __name__ == "__main__":
    ticket = "From: Dana Reyes <dana@example.com>\nMy account 88-2041 was charged twice.\nCall me on 555-0142."
    thread = [ticket, ticket, ticket]                # the same ticket, quoted in every reply
    clean = list(dict.fromkeys(mask(t, names=["Dana Reyes"]) for t in thread))
    print(f"{ticket}\n\n--- masked, {len(thread)} copies became {len(clean)} ---\n{clean[0]}")
    assert clean == ["From: [NAME] <[EMAIL]>\nMy account [ACCOUNT] was charged twice.\nCall me on [PHONE]."]
