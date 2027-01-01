"""Version 2: fingerprints, and one token for each server.  Run: python host.py "How do I reset my printer?"

BOX=1 python host.py ...    server A runs in a container, without a network. Needs Docker.
"""
import os
import sys

from ollama import chat

from auth import A, B, mint
from client import BOX, call
from pin import Changed, check

MODEL = os.environ.get("MODEL", "llama3.2")
RULES = "You are an office assistant. Use the tools to answer questions."
MAX_CALLS = 10


def collect(servers, tokens):
    tools, home = [], {}
    for url in servers:
        tools_here = call(url, "tools/list", tokens[url])["tools"]
        for t in check(url, tools_here):                     # the changed line: only approved text goes on
            if t["name"] in home:
                raise Changed(f"two servers offer {t['name']}, ask a person")
            tools.append({"type": "function", "function": {
                "name": t["name"],
                "description": t["description"],
                "parameters": t["inputSchema"]}})
            home[t["name"]] = url
    return tools, home


def run(task, servers):
    tools, home = collect(servers, {url: mint(url) for url in servers})
    messages = [{"role": "system", "content": RULES}, {"role": "user", "content": task}]
    calls = 0
    while True:
        msg = chat(model=MODEL, messages=messages, tools=tools).message
        messages.append(msg)
        if not msg.tool_calls:
            return msg.content
        for c in msg.tool_calls:
            calls += 1
            if calls > MAX_CALLS:
                return "stopped: too many calls"
            name, args = c.function.name, dict(c.function.arguments)
            print("call  ", name, args)
            # a new token for each call, made for the one server it goes to
            result = call(home[name], "tools/call", mint(home[name]), name=name, arguments=args)["content"][0]["text"] if name in home else "unknown tool"
            messages.append({"role": "tool", "tool_name": name, "content": result})


if __name__ == "__main__":
    try:
        print("answer", run(" ".join(sys.argv[1:]) or "How do I reset my printer?", (BOX if os.environ.get("BOX") else A, B)))
    except Changed as e:
        sys.exit(f"Changed: {e}")
