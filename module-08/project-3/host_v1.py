"""Version 1: no locks. Vulnerable on purpose.  Run: python host_v1.py "How do I reset my printer?"

Start both servers with --v1 first.
"""
import os
import sys

from ollama import chat

from auth import A, B, SUITE, mint
from client import call

MODEL = os.environ.get("MODEL", "llama3.2")
RULES = "You are an office assistant. Use the tools to answer questions."


def collect(servers, token):
    tools, home = [], {}
    for url in servers:
        for t in call(url, "tools/list", token)["tools"]:
            tools.append({"type": "function", "function": {
                "name": t["name"],
                "description": t["description"],             # straight to the model: the whole problem is in this line
                "parameters": t["inputSchema"]}})
            home[t["name"]] = url
    return tools, home


def run(task, servers=(A, B)):
    token = mint(SUITE)                                      # one token for every server
    tools, home = collect(servers, token)
    messages = [{"role": "system", "content": RULES}, {"role": "user", "content": task}]
    while True:
        msg = chat(model=MODEL, messages=messages, tools=tools).message
        messages.append(msg)
        if not msg.tool_calls:
            return msg.content
        for c in msg.tool_calls:
            name, args = c.function.name, dict(c.function.arguments)
            print("call  ", name, args)
            result = call(home[name], "tools/call", token, name=name, arguments=args)["content"][0]["text"] if name in home else "unknown tool"
            messages.append({"role": "tool", "tool_name": name, "content": result})


if __name__ == "__main__":
    print("answer", run(" ".join(sys.argv[1:]) or "How do I reset my printer?"))
