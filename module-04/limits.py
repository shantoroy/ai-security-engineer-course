"""Video 4.6: tie every request to someone, and give everything a budget. The model and its prices are pretend."""
from collections import defaultdict
from dataclasses import dataclass, field

MAX_INPUT = 2_000                                    # tokens
MAX_ANSWER = 800
MAX_STEPS = 20
PRICE = 0.00001                                      # made-up dollars per token


class Refused(Exception):
    pass


def count_tokens(text):
    return len(text) // 4 + 1                        # rough. Use your provider's counter


@dataclass
class Quota:
    """shortcut: kept in memory and for one process. A real gateway needs shared storage and atomic updates."""
    per_minute: int
    tokens_per_day: int
    dollars_per_month: float
    used: dict = field(default_factory=lambda: defaultdict(float))

    def check(self, now, tokens):
        minute, day, month = self.keys(now)
        if self.used[minute] >= self.per_minute:
            raise Refused("requests per minute")
        if self.used[day] + tokens > self.tokens_per_day:
            raise Refused("tokens per day")
        if self.used[month] + tokens * PRICE > self.dollars_per_month:
            raise Refused("money per month")
        self.used[minute] += 1

    def add(self, now, tokens):
        _, day, month = self.keys(now)
        self.used[day] += tokens
        self.used[month] += tokens * PRICE

    @staticmethod
    def keys(now):                                   # seconds. A month is 30 days here
        return ("minute", now // 60), ("day", now // 86_400), ("month", now // 2_592_000)


@dataclass
class Task:
    budget: float
    steps: int = 0
    cost: float = 0.0


def pretend_chat(prompt, max_tokens, timeout):
    return "ok", 100                                 # answer, tokens in the answer


def call_model(user, prompt, task, quotas, now, chat=pretend_chat):
    if user not in quotas:
        raise Refused("nobody to charge")
    size = count_tokens(prompt)
    if size > MAX_INPUT:
        raise Refused("too long")
    worst = size + MAX_ANSWER                        # check the most it could cost, before spending it
    if task.steps >= MAX_STEPS or task.cost + worst * PRICE > task.budget:
        raise Refused("task budget used up")
    quotas[user].check(now, worst)

    answer, answer_tokens = chat(prompt, max_tokens=MAX_ANSWER, timeout=30)
    task.steps += 1
    task.cost += (size + answer_tokens) * PRICE
    quotas[user].add(now, size + answer_tokens)
    return answer


def alert(spent, budget):
    share = spent / budget
    return "cut off" if share >= 1 else "somebody looks" if share >= 0.8 else "send a message" if share >= 0.5 else None


if __name__ == "__main__":
    def attack(name, expected, user="trial", prompt="hi", seconds=0, task=None, **quota):
        quotas = {"trial": Quota(**{"per_minute": 10, "tokens_per_day": 50_000, "dollars_per_month": 5, **quota})}
        task, served = task or Task(budget=1), 0
        try:
            while True:
                call_model(user, prompt, task if name == "looping agent" else Task(budget=1), quotas, now=served * seconds)
                served += 1
        except Refused as e:
            print(f"{name:<20} stopped after {served:>3} calls: {e}")
            assert str(e) == expected

    attack("no login", "nobody to charge", user=None)
    attack("script", "requests per minute")
    attack("patient script", "tokens per day", seconds=10)
    attack("very patient script", "money per month", seconds=600, dollars_per_month=0.05)
    attack("huge request", "too long", prompt="x" * 100_000)
    attack("looping agent", "task budget used up", seconds=10)
    assert [alert(s, 100) for s in (10, 50, 80, 100)] == [None, "send a message", "somebody looks", "cut off"]
