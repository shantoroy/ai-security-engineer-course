"""Video 3.5: find secrets where they don't belong, and mask them in logs.

python scan_secrets.py                    run the example from the video
python scan_secrets.py prompts tools.py   search your own files and folders

It uses the patterns in mask.py, so no hits doesn't mean no secrets. For real projects,
also run a dedicated scanner on the whole Git history.
"""
import sys
from pathlib import Path

from mask import mask

EXAMPLE = """user: why does this call fail?
  curl -H "Authorization: Bearer example-9f2c-not-a-real-key" https://api.example.com
ERROR 401
  request.headers = {"Authorization": "Bearer example-9f2c-not-a-real-key"}"""


def scan(name, text):
    """Prints only masked lines, so the scan itself doesn't leak anything."""
    hits = 0
    for number, line in enumerate(text.splitlines(), 1):
        safe, found = mask(line)
        if found:
            hits += 1
            print(f"{name}:{number}: {', '.join(found)}: {safe.strip()[:160]}")
    return hits


def files(paths):
    for path in map(Path, paths):
        if not path.exists():
            raise SystemExit(f"not found: {path}")
        yield from (p for p in (sorted(path.rglob("*")) if path.is_dir() else [path]) if p.is_file())


if __name__ == "__main__":
    if len(sys.argv) == 1:
        assert scan("trace.log", EXAMPLE) == 2
        print("ALERT: a key was in the log. Revoke it now, and issue a new one.")
    else:
        hits = sum(scan(p, p.read_text(errors="replace")) for p in files(sys.argv[1:]))
        print(f"{hits} line(s) with possible secrets")
        raise SystemExit(hits > 0)
