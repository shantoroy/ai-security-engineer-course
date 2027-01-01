"""Video 8.2: three quick questions for a server.  Run: python spec_check.py http://127.0.0.1:8001/mcp

Set TOKEN if the server wants a login. It never calls a tool. Use it only on servers you own or may test.
"""
import json
import os
import sys
import urllib.error
import urllib.request

VERSION = "2026-07-28"
META = {"io.modelcontextprotocol/protocolVersion": VERSION, "io.modelcontextprotocol/clientCapabilities": {}}


def send(url, method, label=None, version=VERSION):
    """Returns (status, answer). `label` is what the outside of the request says."""
    headers = {"Content-Type": "application/json", "Accept": "application/json, text/event-stream", "Mcp-Method": label or method}
    params = {}
    if version:
        headers["MCP-Protocol-Version"] = version
        params["_meta"] = META
    if os.environ.get("TOKEN"):
        headers["Authorization"] = "Bearer " + os.environ["TOKEN"]
    body = json.dumps({"jsonrpc": "2.0", "id": 1, "method": method, "params": params}).encode()
    try:
        with urllib.request.urlopen(urllib.request.Request(url, body, headers), timeout=10) as r:
            status, text = r.status, r.read().decode()
    except urllib.error.HTTPError as e:
        status, text = e.code, e.read().decode(errors="replace")
    lines = [x[5:] for x in text.splitlines() if x.startswith("data:")]    # the answer may come as a stream
    try:
        return status, json.loads(lines[-1] if lines else text)
    except ValueError:
        return status, {}


def check(url):
    status, answer = send(url, "server/discover")
    if status in (401, 403):
        return [("needs a token first: set TOKEN", None)]
    versions = (answer.get("result") or {}).get("supportedVersions", [])
    return [(f"speaks {VERSION} (it says: {', '.join(versions) or 'nothing'})", VERSION in versions),
            ("refuses a request without a version", send(url, "tools/list", version=None)[0] == 400),
            ("refuses a label that lies", send(url, "tools/list", label="server/discover")[0] == 400)]


if __name__ == "__main__":
    for text, ok in check(sys.argv[1]):
        print({True: "ok  ", False: "FAIL", None: "??  "}[ok], text)
