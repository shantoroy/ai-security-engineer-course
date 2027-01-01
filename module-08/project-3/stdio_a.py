"""Server A over standard I/O: one line in, one line out. start_a.sh runs it inside a container."""
import json
import sys

from server import answer, error, parse, problem
from tools import docs

for line in sys.stdin:
    msg = parse(line)
    out = (problem(msg) or answer(msg, docs())) if msg else error({}, "Not a request", -32600)
    print(json.dumps(out), flush=True)
