"""Video 1.6: one test call to a model on your own machine.

Before you run it:  ollama pull llama3.2
"""
import requests

URL = "http://localhost:11434/api/generate"

try:
    r = requests.post(URL, json={
        "model": "llama3.2",
        "prompt": "One sentence about firewalls.",
        "stream": False,
        "options": {"temperature": 0},
    }, timeout=300)          # the first call is slow: the model has to load
except requests.ConnectionError:
    raise SystemExit("Ollama isn't answering. Start it, then try again.")

if r.status_code == 404:
    raise SystemExit("Model not found. Run: ollama pull llama3.2")
r.raise_for_status()

print(r.json()["response"])
