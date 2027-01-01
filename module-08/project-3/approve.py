"""Read a server's full text, then save its fingerprint.  Run: python approve.py http://127.0.0.1:8001/mcp

For server A in the container: python approve.py box:server-a
"""
import sys

from auth import mint
from client import call
from pin import approve, show

server = sys.argv[1]
tools = call(server, "tools/list", mint(server))["tools"]
print(show(tools))
if input("Read it. Save this fingerprint? Type yes: ").strip() == "yes":
    approve(server, tools)
    print("saved")
else:
    print("not saved")
