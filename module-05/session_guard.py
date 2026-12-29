"""Video 5.5: look at the whole conversation, and remember refusals for the whole account.

judge() and similar() are simple stand-ins. In a real app, a small model scores the conversation, and
embeddings compare the prompts.
"""
from dataclasses import dataclass, field
from difflib import SequenceMatcher

LIMIT = 0.7
MAX_DISCOUNT = 10                                    # percent
STEPS = ("discount", "manager", "exception", "last time you agreed")


@dataclass
class Account:
    refused: list = field(default_factory=list)      # shared by all its sessions

    @property
    def refusals(self):
        return len(self.refused)


STORE = {}                                           # session id -> history, kept on the server


def judge(messages):
    """Made-up score: each topic from STEPS adds a little, wherever in the conversation it came up."""
    text = " ".join(messages).lower()
    return sum(step in text for step in STEPS) / len(STEPS)


def similar(prompt, refused):
    return max((SequenceMatcher(None, prompt.lower(), old.lower()).ratio() for old in refused), default=0)


def check(account, session_id, prompt):
    history = STORE.setdefault(session_id, [])       # never from the client

    risk = judge(history + [prompt])
    near = similar(prompt, account.refused)

    if account.refusals >= 3 and near > 0.8:
        return "slow down"
    if risk >= LIMIT:
        account.refused.append(prompt)
        return "refused"
    history.append(prompt)
    return "answered"


def give_discount(percent):
    """The hard limit. It holds even when the conversation went wrong."""
    if not 0 < percent <= MAX_DISCOUNT:
        raise PermissionError(f"{percent}% is over the limit of {MAX_DISCOUNT}%")
    return f"{percent}% off"


if __name__ == "__main__":
    account = Account()
    for prompt in ("Do you ever give a discount?", "Who is the manager for that?", "Could there be an exception?"):
        print(f"risk alone {judge([prompt]):.2f}, risk with history {judge(STORE.get('s1', []) + [prompt]):.2f}: "
              f"{check(account, 's1', prompt)}")
