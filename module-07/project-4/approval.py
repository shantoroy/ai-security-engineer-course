"""Ask a person, and keep a signed record of every yes."""
import hmac
import json
import os
import secrets
import time

# Set APPROVAL_KEY to check records later. Without it, the key lasts for one run.
KEY = os.environ.get("APPROVAL_KEY", "").encode() or secrets.token_bytes(32)
RECORDS = []


def _signature(record):
    return hmac.new(KEY, json.dumps(record, sort_keys=True).encode(), "sha256").hexdigest()


def ask_person(session, name, args):
    print(f"{session.user} · {name} · {args}")       # the facts, from the call
    if input("Type the tool name to approve: ") != name:
        return False

    record = {"by": session.user, "tool": name, "args": args, "at": time.time()}
    RECORDS.append(record | {"signature": _signature(record)})
    return True


def unchanged(record):
    body = {k: v for k, v in record.items() if k != "signature"}
    return hmac.compare_digest(_signature(body), record["signature"])
