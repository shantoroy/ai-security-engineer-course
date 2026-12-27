# Module 3: LLM Architecture & Application Security

| Video | Topic | File |
|---|---|---|
| 3.1 | Anatomy of an LLM application | [orchestrator.py](orchestrator.py), [stack_map.md](stack_map.md) |
| 3.2 | System prompts and user input | [prompt.py](prompt.py), [prompt_review.md](prompt_review.md) |
| 3.3 | Where data leaks | [mask.py](mask.py), [leak_checklist.md](leak_checklist.md) |
| 3.4 | Model output as untrusted input | [safe_fetch.py](safe_fetch.py), [ChatMessage.jsx](ChatMessage.jsx) |
| 3.5 | API keys and secrets | [scan_secrets.py](scan_secrets.py), [secrets_checklist.md](secrets_checklist.md) |
| 3.6 | AI supply chain | [pickle_demo.py](pickle_demo.py), [ai-bom.yaml](ai-bom.yaml), [model_intake.md](model_intake.md) |
| 3.7 | Structured outputs with Pydantic | [schema.py](schema.py), [validate.py](validate.py), [test_schema.py](test_schema.py) |
| 3.8 | Threat model of a support copilot | [threat_model.md](threat_model.md), [copilot.py](copilot.py), [test_abuse_cases.py](test_abuse_cases.py), [refund_note_attack.txt](refund_note_attack.txt) |

Install the packages first (`pip install -r requirements.txt` in the main folder), then run the files from this folder:

```bash
python orchestrator.py
python prompt.py
python mask.py
python safe_fetch.py
python scan_secrets.py       # finds two keys in the example on purpose
python pickle_demo.py        # harmless: it only prints a sentence
python validate.py
pytest
```

The models here are simulated and the data is made up, so you get the same result every time.
