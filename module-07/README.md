# Module 7: Agentic AI Security

| Video | Topic | File |
|---|---|---|
| 7.1 | From chatbots to agents | [agent_review.md](agent_review.md), [step_math.py](step_math.py) |
| 7.2 | The OWASP Agentic Top 10 | [agentic_top10.md](agentic_top10.md) |
| 7.3 | Agent identities and delegation | [badge.py](badge.py) |
| 7.4 | Tool misuse, BOLA, BFLA and code execution | [refund_tool.py](refund_tool.py), [run_in_sandbox.sh](run_in_sandbox.sh), [job/task.py](job/task.py) |
| 7.5 | Memory poisoning | [memory.py](memory.py) |
| 7.6 | Multi-agent systems and cascading failures | [team.py](team.py) |
| 7.7 | Approval gates, caps and kill switches | [approval_gate.py](approval_gate.py), [limits.json](limits.json) |
| 7.8 | The Agent Control Standard and AgBOM | [guardian.py](guardian.py), [request.json](request.json), [agbom.json](agbom.json), [agbom_diff.py](agbom_diff.py) |
| 7.9 | Project 4: secure a multi-tool agent | [project-4](project-4/) |

Install the packages first (`pip install -r requirements.txt` in the main folder), then run the files from this folder.
These need no model:

```bash
python step_math.py
python badge.py
python refund_tool.py
python memory.py
python team.py
python approval_gate.py
python guardian.py
python agbom_diff.py
pytest test_module7.py
```

`run_in_sandbox.sh` needs Docker. `job/task.py` tries to leave the room, and every attempt should say "blocked".

## Project 4

Everything runs on your own machine. The three tools are fake, so nothing real is sent or deleted. You need Ollama:

```bash
ollama pull llama3.2
cd project-4
python agent_v1.py "Summarize ticket 8841"             # no gate
python agent.py "Summarize ticket 8841"                # behind the gate
ROLE=admin python agent.py "Summarize ticket 8841"     # signed in as an admin
pytest test_gate.py                                    # needs no model
```

Your model may not fall for the note every time. Run version 1 twenty times and count, then change the wording and
count again. Judge the agent by its calls, not by its last sentence.

To try the switch, create a file named `STOP` in `project-4` from a second terminal. The next call is refused. Delete
the file to go on.

**What to hand in:** both versions, the policy file, the logs before and after, the tests, and one page for a manager.

**Challenge:** write the parts list of this agent, in the style of `agbom.json`.

## Good to know

- The code in the videos is shortened to fit the screen. In the video, both versions of the agent are called `agent.py`.
- `badge.py` starts with a decoded token. A real system checks the signature first.
- The Agent Control Standard is at version 0.1, so check the
  [official project](https://github.com/GenAI-Security-Project/agent-control-standard) before you build. Its TypeScript
  sample guardian lets calls continue when it doesn't answer, unless you set `ACS_ON_DECISION_FAILURE=deny`.
- In the official format, "came from an email" is written as `tool_output`, with the tool's name as the source.

## Versions

Written in December 2026 for Python 3.11, Pydantic 2.14, the Ollama Python package 0.6.5 and the Agent Control Standard 0.1.0.
