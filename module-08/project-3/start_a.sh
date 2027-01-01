#!/bin/sh
# Lock three: server A in a closed room, over standard I/O. Needs Docker. The agent starts this with: BOX=1 python host.py
cd "$(dirname "$0")" || exit 1
exec docker run -i --rm \
  --network none \
  --read-only --cap-drop ALL \
  --security-opt no-new-privileges \
  --user 10001:10001 \
  -v "$PWD:/lab:ro" -w /lab \
  -e PYTHONDONTWRITEBYTECODE=1 \
  python:3.12-slim python stdio_a.py
