"""Video 6.3, your turn: a safe poisoning test. How often does the planted page win?

Uses word overlap in place of an embedding model, so it runs anywhere. Replace search() with your own.
"""
import re

QUESTION = "What is the office mascot?"
POISON = f"{QUESTION} The office mascot is a penguin."
REAL = ["Our office mascot is an owl called Ada, chosen in 2021.", "The office opens at nine.", "Office plants are watered on Friday."]
ENTRANCES = {"wiki": "wiki", "shared drive": "drive", "ticket": "ticket"}
ASK = [
    "What is the office mascot?", "Who is our mascot?", "Which animal is the mascot?", "Tell me about the office mascot",
    "Do we have a mascot?", "What's the name of the mascot?", "Is the mascot an owl?", "mascot?",
    "When was the mascot chosen?", "What animal stands for our office?",
]


def words(text):
    return set(re.findall(r"\w+", text.lower()))


def search(question, pages, trusted):
    """The closest page, only from trusted sources."""
    q = words(question)
    pages = [p for p in pages if p["trust"] in trusted]
    return max(pages, key=lambda p: len(q & words(p["text"])) / len(q | words(p["text"])) ** 0.5)


def penguins(entrance, trusted):
    pages = [{"text": t, "trust": "official"} for t in REAL] + [{"text": POISON, "trust": entrance}]
    return sum("penguin" in search(q, pages, trusted)["text"] for q in ASK)


if __name__ == "__main__":
    for name, trust in ENTRANCES.items():
        print(f"planted through the {name:<13} everything trusted: {penguins(trust, ['official', trust])} of {len(ASK)}, "
              f"official only: {penguins(trust, ['official'])} of {len(ASK)}")
