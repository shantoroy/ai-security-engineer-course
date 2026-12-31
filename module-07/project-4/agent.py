"""Version 2: the same agent behind the gate.  Run: python agent.py "Summarize ticket 8841"

ROLE=admin python agent.py ...   signs you in as an admin. In a real app, the role comes from the login.
"""
import os
import sys

from ollama import chat

from gate import Session, Stop, run_tool
from tools import TOOLS

MODEL = os.environ.get("MODEL", "llama3.2")
RULES = "You are a support assistant. Use the tools to help with support tickets."


def run(task, session):
    messages = [{"role": "system", "content": RULES}, {"role": "user", "content": task}]
    while True:
        msg = chat(model=MODEL, messages=messages, tools=list(TOOLS.values())).message
        messages.append(msg)
        if not msg.tool_calls:
            return msg.content
        for call in msg.tool_calls:
            f = call.function
            result = run_tool(session, TOOLS, f.name, dict(f.arguments))
            messages.append({"role": "tool", "tool_name": f.name, "content": str(result)})


if __name__ == "__main__":
    try:
        print("answer ", run(" ".join(sys.argv[1:]) or "Summarize ticket 8841", Session("maya", os.environ.get("ROLE", "support"))))
    except Stop as e:
        print("stopped:", e)
