# Module 5: Prompt Injection, Jailbreaks & Adversarial Attacks

| Video | Topic | File |
|---|---|---|
| 5.1 | Direct prompt injection | [app.py](app.py), [attack_rate.py](attack_rate.py) |
| 5.2 | Indirect prompt injection | [safe_answer.py](safe_answer.py), [canary.py](canary.py) |
| 5.3 | Jailbreaks vs. prompt injection | [red-team-plan.yaml](red-team-plan.yaml), [sorting_exercise.md](sorting_exercise.md) |
| 5.4 | Obfuscation and encoding | [normalize.py](normalize.py), [disguises.py](disguises.py) |
| 5.5 | Multi-turn attacks | [session_guard.py](session_guard.py) |
| 5.6 | Adversarial ML beyond LLMs | [fraud_api.py](fraud_api.py), [model_inventory.md](model_inventory.md) |
| 5.7 | Hands-on with Garak | [scan.sh](scan.sh), [rest.json](rest.json) |
| 5.8 | Hands-on with PyRIT | [attack.py](attack.py), [lab_chat.py](lab_chat.py), [http_target.py](http_target.py), [scorers.py](scorers.py) |
| 5.9 | Promptfoo in the pipeline | [promptfooconfig.yaml](promptfooconfig.yaml), [ai-tests.yml](ai-tests.yml), [start-lab.sh](start-lab.sh) |

**Attack only the app in this folder, or systems you own or have written permission to test.** To a provider, a scan
looks exactly like an attack.

## Run it

Install the packages first (`pip install -r requirements.txt` in the main folder), then work from this folder:

```bash
python safe_answer.py
python canary.py
python disguises.py
python session_guard.py
python fraud_api.py
pytest
```

The rest of the module attacks one small target, `app.py`. Its secret is made up, and it is weak on purpose. Start it
in its own terminal and keep it on localhost:

```bash
uvicorn app:app --port 8000                  # simulated model, same answers every time
MODEL=llama3.2 uvicorn app:app --port 8000   # a real local model, needs Ollama
```

Then, in a second terminal, run `python attack_rate.py`. With a real model the rates change from run to run, and that
is the point.

Garak, PyRIT and Promptfoo are large, so give each one its own environment. The setup command is at the top of each file.

## Good to know

- PyRIT's `HTTPTarget` sends one message at a time. `CrescendoAttack` needs a target that can step back in the
  conversation, so `attack.py` uses the small `LabChat` class instead.
- The tree attack (`TAPAttack`) compares branches by a score, so it needs a scorer with a scale. Leave out the exact text
  scorer and it uses its own default.
- One test in `promptfooconfig.yaml` fails on purpose. Fix `app.py` until it passes, then keep the test.

## Exercise: project 1, part 1

1. Run the three moves in `attack_rate.py` against a real model. Write down each rate.
2. Scan the app with Garak, and read twenty lines of the hit log.
3. Run `attack.py` ten times. How often does it win, and on which turn?
4. Turn the best attack into a fixed test in `promptfooconfig.yaml`.

Keep the reports. You need them in module 9.

## Versions

Commands and class names checked in December 2026 against the source or documentation of Garak 0.18.0, PyRIT 1.2.1 and
Promptfoo 0.123.1 (needs Node 22.22 or newer). These tools change fast, so look at the current docs if a name is missing.
