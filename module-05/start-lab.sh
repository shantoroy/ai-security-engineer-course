#!/bin/sh
# Copy to scripts/start-lab.sh in your own repository. Starts the app the tests talk to.
set -e
pip install -r requirements.txt
exec uvicorn app:app --port 8000
