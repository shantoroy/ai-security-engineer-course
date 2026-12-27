"""Video 3.3: mask private values at the front door, and again before text is stored.

Patterns catch things with a recognizable shape. They miss names, addresses and anything unusual,
so this is one layer, not the whole answer. Also used in video 3.5.
"""
import re

SECRETS = [
    r"(?i)(?<=bearer )[\w.~+/=-]{8,}",
    r"\bsk-[\w-]{8,}",                                     # the style several model providers use
    r"\bAKIA[A-Z0-9]{16}\b",                               # AWS access key ID
    r"(?i)(?<=password=)\S+", r"(?i)(?<=password: )\S+",
]
CARD = re.compile(r"\b\d(?:[ -]?\d){12,18}\b")


def is_card(text):
    """The Luhn check: real card numbers pass it, most other long numbers don't."""
    digits = [int(c) for c in text if c.isdigit()][::-1]
    return sum(d if i % 2 == 0 else sum(divmod(2 * d, 10)) for i, d in enumerate(digits)) % 10 == 0


def mask(text):
    """Returns the masked text, and what was found."""
    found = []

    def replace(label):
        def inner(match):
            found.append(label)
            return f"[{label} REMOVED]"
        return inner

    text = CARD.sub(lambda m: replace("CARD NUMBER")(m) if is_card(m[0]) else m[0], text)
    for pattern in SECRETS:
        text = re.sub(pattern, replace("SECRET"), text)
    return text, found


if __name__ == "__main__":
    # made-up values; the card number is a well-known test number
    samples = {
        "My card 4242 4242 4242 4242 was charged twice.": ["CARD NUMBER"],
        "Why does this fail? Authorization: Bearer abc123def456ghi789": ["SECRET"],
        "password: hunter2-example": ["SECRET"],
        "My order number is 1234567890123.": [],           # long, but not a card
    }
    for raw, expected in samples.items():
        safe, found = mask(raw)
        print(f"{safe}   {found}")
        assert found == expected
