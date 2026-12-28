# Module 4: AI Threat Landscape & OWASP LLM Top 10 (2026)

| Video | Topic | File |
|---|---|---|
| 4.1 | OWASP Top 10: 2025 to 2026 | [rerank.py](rerank.py), [owasp_2025_2026.md](owasp_2025_2026.md) |
| 4.2 | Prompt injection | [test_injection.py](test_injection.py) |
| 4.3 | Sensitive information disclosure | [mask_ticket.py](mask_ticket.py), [exit_scanner.py](exit_scanner.py) |
| 4.4 | Excessive agency | [gate.py](gate.py), [test_gate.py](test_gate.py), [agent_review.md](agent_review.md) |
| 4.5 | Supply chain and poisoning | [check_batch.py](check_batch.py), [model_comparison.md](model_comparison.md) |
| 4.6 | Unbounded consumption | [limits.py](limits.py) |
| 4.7 | Misinformation and hidden context | [verify_package.py](verify_package.py), [memory.yaml](memory.yaml), [hidden_context.md](hidden_context.md) |
| 4.8 | Vector weaknesses and output handling | [search.py](search.py), [test_isolation.py](test_isolation.py) |
| 4.9 | MITRE ATLAS | [support-copilot.layer.json](support-copilot.layer.json), [incident_timeline.md](incident_timeline.md) |
| 4.10 | One risk register | [risk_register.csv](risk_register.csv), [register.py](register.py), [risk-014.yaml](risk-014.yaml) |

Install the packages first (`pip install -r requirements.txt` in the main folder), then run the files from this folder:

```bash
python rerank.py
python mask_ticket.py
python exit_scanner.py
python check_batch.py
python limits.py
python verify_package.py             # or add a name to ask the real PyPI
python search.py
python register.py
pytest
```

The models here are simulated and the data is made up, so you get the same result every time.

The code in the videos is shortened to fit the screen. The layer file here has the full format, so the
[ATLAS Navigator](https://mitre-atlas.github.io/atlas-navigator/) can open it.

## Exercise

Take your threat list for the support copilot from [module 3](../module-03/threat_model.md). Add five rows to
`risk_register.csv`: one plain sentence each, then the OWASP, ATLAS, NIST and ISO labels where they fit, an owner,
a control and a test. Leave a gap where nothing fits. Then run `python register.py`, and show the first column to
somebody in another team.

## Versions

Checked in December 2026 against OWASP Top 10 for LLM applications 2026 and ATLAS 2026.12. Video 4.9 shows the
November version of ATLAS with 16 tactics. The December version has 17, because Defense Impairment was added.
