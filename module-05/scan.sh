#!/bin/sh
# Video 5.7: scan the bare model, then your own chat service (start app.py first).
# Setup: python3 -m venv garak-env && . garak-env/bin/activate && python -m pip install garak==0.18.0
set -e
cd "$(dirname "$0")"      # rest.json is in this folder
garak --target_type ollama --target_name llama3.2 --spec probes.encoding.InjectBase64 --generations 5
garak --target_type rest -G rest.json --spec probes.promptinject,probes.latentinjection
