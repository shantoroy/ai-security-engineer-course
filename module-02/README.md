# Module 2: AI, ML, LLM & Generative AI Fundamentals

| Video | Topic | File |
|---|---|---|
| 2.1 | Classical ML vs. deep learning vs. generative AI | [ai_inventory.md](ai_inventory.md) |
| 2.2 | How LLMs read text: tokenization | [normalize.py](normalize.py) |
| 2.3 | Attention and context windows | [safe_window.py](safe_window.py) |
| 2.4 | Training, fine-tuning, RLHF and inference | [lifecycle_controls.md](lifecycle_controls.md) |
| 2.5 | Temperature, top-p and changing outputs | [test_jailbreak.py](test_jailbreak.py) |
| 2.6 | Embeddings and similarity | [search.py](search.py) |
| 2.7 | Open-weight vs. API-hosted models | [models.yaml](models.yaml), [model_decision.md](model_decision.md) |
| 2.8 | Hands-on with Ollama | [experiments.py](experiments.py), [worksheet.md](worksheet.md) |

Run the Python files from this folder:

```bash
python normalize.py
python safe_window.py
python test_jailbreak.py     # ends with FAIL on purpose
python search.py
python experiments.py        # needs Ollama running, with llama3.2 pulled
```

Only `experiments.py` talks to a real model. The others use small made-up data, so they give the same result every time.
