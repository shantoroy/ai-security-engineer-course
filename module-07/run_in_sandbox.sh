#!/bin/sh
# Video 7.4: run job/task.py in a closed room.  Needs Docker.  Run: sh run_in_sandbox.sh
# macOS has no "timeout" command: install coreutils and use gtimeout, or remove the first word and the 30.
# For code written by strangers, use a stronger wall, such as a small virtual machine.
cd "$(dirname "$0")" || exit 1
timeout 30 docker run --rm \
  --network none \
  --read-only --tmpfs /tmp:size=64m \
  --user 10001:10001 \
  --cap-drop ALL \
  --security-opt no-new-privileges \
  --memory 512m --cpus 1 --pids-limit 64 \
  -v "$PWD/job:/job:ro" \
  python:3.12-slim python /job/task.py
