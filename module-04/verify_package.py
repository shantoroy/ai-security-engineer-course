"""Video 4.7: the model suggests a package, plain code checks it.

python verify_package.py            uses a pretend registry
python verify_package.py requests   asks the real PyPI. It only reads, nothing is installed
"""
import json
import re
import sys
import urllib.error
import urllib.request
from datetime import datetime, timezone

APPROVED = {"requests", "pydantic", "fastapi"}
MIN_AGE_DAYS = 90


def pypi_age(name):
    """Age of the first upload in days, or None if there is nothing to install."""
    if not re.fullmatch(r"[A-Za-z0-9]([A-Za-z0-9._-]*[A-Za-z0-9])?", name):
        return None
    try:
        with urllib.request.urlopen(f"https://pypi.org/pypi/{name}/json", timeout=10) as r:
            releases = json.load(r)["releases"]
    except urllib.error.HTTPError as e:
        if e.code == 404:
            return None
        raise                                        # registry trouble isn't an answer
    uploads = [datetime.fromisoformat(f["upload_time_iso_8601"].replace("Z", "+00:00")) for files in releases.values() for f in files]
    return (datetime.now(timezone.utc) - min(uploads)).days if uploads else None


def ok_to_install(name, age=pypi_age):
    days = age(name)
    if days is None:
        return "REJECT: does not exist"
    if days < MIN_AGE_DAYS:
        return "REJECT: too new"
    if name.lower() not in APPROVED:
        return "ASK A PERSON: not on our list"
    return "ok"


if __name__ == "__main__":
    if sys.argv[1:]:
        for name in sys.argv[1:]:
            print(f"{name}: {ok_to_install(name)}")
    else:
        pretend = {"requests": 5000, "fast-json-helper": 6, "old-but-unknown": 900}.get
        expected = {"requests": "ok", "fast-json-helper": "REJECT", "old-but-unknown": "ASK", "invented-by-a-model": "REJECT"}
        for name, start in expected.items():
            verdict = ok_to_install(name, pretend)
            print(f"{name:<20} {verdict}")
            assert verdict.startswith(start)
