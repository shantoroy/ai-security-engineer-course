"""Video 7.3: two names on every call, and only what both may do.  Run: python badge.py

The claims below are already decoded. In a real system, a JWT library checks the signature first, with the login
server's public key and a fixed list of algorithms. Never skip that step.
"""
import time

PERSON = {"alice@acme.com": {"reports:read", "reports:edit"}, "chief@acme.com": {"reports:read", "payroll:read"}}
AGENT = {"spiffe://acme.com/prod/agents/report-helper": {"reports:read", "customers:delete"},
         "spiffe://acme.com/prod/agents/chart": {"reports:read"}}
ISSUER, ME = "https://login.acme.com", "https://reports.acme.com"


def exchange(person, agent, scope, minutes=5, now=None):
    """What the login server does: trade two proofs for one small, short-lived token."""
    if scope not in PERSON.get(person, set()) & AGENT.get(agent, set()):
        raise PermissionError(f"{scope}: the person and the agent must both have it")
    return {"iss": ISSUER, "sub": person, "act": {"sub": agent}, "aud": ME, "scope": scope,
            "exp": (now or time.time()) + minutes * 60}


def allowed(token, action, now=None):
    """What the reports system does: every line must be right."""
    person, agent = token.get("sub"), token.get("act", {}).get("sub")
    return (token.get("iss") == ISSUER and token.get("aud") == ME
            and (now or time.time()) < token.get("exp", 0)
            and action in token.get("scope", "").split()
            and action in PERSON.get(person, set()) & AGENT.get(agent, set()))


def hand_on(token, agent, scope):
    """A second agent gets the same or less, never more. The chain of names stays in the token."""
    if not set(scope.split()) <= set(token["scope"].split()) & AGENT.get(agent, set()):
        raise PermissionError("rights can shrink on the way, never grow")
    return token | {"scope": scope, "act": {"sub": agent, "act": token["act"]}}


if __name__ == "__main__":
    helper = "spiffe://acme.com/prod/agents/report-helper"
    token = exchange("alice@acme.com", helper, "reports:read")
    print("read a report:       ", allowed(token, "reports:read"))
    print("edit a report:       ", allowed(token, "reports:edit"))
    print("same token, 6 min on:", allowed(token, "reports:read", now=time.time() + 360))
    for person, scope in (("alice@acme.com", "customers:delete"), ("chief@acme.com", "payroll:read")):
        try:
            exchange(person, helper, scope)
        except PermissionError as e:
            print(f"{person}: {e}")
