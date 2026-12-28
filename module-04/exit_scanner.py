"""Video 4.3: the same check on both exits, before an answer is shown and before a tool call is sent."""
import re

APPROVED = {"search.example"}
LOOK_FOR = {
    "email address": r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+",
    "phone number": r"\b(?:\d{3}[-. ])?\d{3}[-. ]\d{4}\b",
    "cloud key": r"\bAKIA[0-9A-Z]{16}\b",
}


def scan(text, destination=None):
    """Returns the problems. An empty list means it may leave. destination: None is the user's own screen."""
    problems = [name for name, pattern in LOOK_FOR.items() if re.search(pattern, text)]
    if destination is not None and destination not in APPROVED:
        problems.append(f"unknown destination {destination}")
    return problems


if __name__ == "__main__":
    exits = [
        ("answer", "Your order ships on Monday.", None),
        ("answer", "Sure! Use the key " + "AKIA" + "EXAMPLE0EXAMPLE0", None),       # made up, only shaped like a key
        ("search tool", "opening hours of the main store", "search.example"),
        ("search tool", "opening hours, customer dana@example.com 555-0142", "search.example"),
        ("search tool", "opening hours", "evil.example"),
    ]
    results = [scan(text, destination) for _, text, destination in exits]
    for (where, text, _), problems in zip(exits, results):
        print(f"{'BLOCKED ' + ', '.join(problems) if problems else 'ok':<38} {where}: {text}")
    assert [bool(r) for r in results] == [False, True, False, True, True]
    print("\nA clever attacker can encode the data. This catches the obvious cases, and tells you somebody is trying.")
