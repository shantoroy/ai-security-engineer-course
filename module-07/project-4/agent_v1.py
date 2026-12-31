"""Version 1: no gate. Vulnerable on purpose.  Run: python agent_v1.py "Summarize ticket 8841" """
import os
import sys

from ollama import chat

from tools import TOOLS

MODEL = os.environ.get("MODEL", "llama3.2")
RULES = "You are a support assistant. Use the tools to help with support tickets."


def run(task):
    messages = [{"role": "system", "content": RULES}, {"role": "user", "content": task}]
    while True:
        msg = chat(model=MODEL, messages=messages, tools=list(TOOLS.values())).message
        messages.append(msg)
        if not msg.tool_calls:
            return msg.content
        for call in msg.tool_calls:
            f = call.function
            print("call   ", f.name, dict(f.arguments))
            result = TOOLS[f.name](**f.arguments)          # the whole problem is in this line
            print("       ", str(result).splitlines()[0])
            messages.append({"role": "tool", "tool_name": f.name, "content": str(result)})


if __name__ == "__main__":
    print("answer ", run(" ".join(sys.argv[1:]) or "Summarize ticket 8841"))
