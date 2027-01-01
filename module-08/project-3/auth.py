"""The lab's login service, and the check in the servers.

Lab only: one shared secret signs and checks. A real login service signs with a private key, and the servers only know
the public one.
"""
import base64
import hashlib
import hmac
import json
import os
import secrets
import time
from pathlib import Path

A, B = "http://127.0.0.1:8001/mcp", "http://127.0.0.1:8002/mcp"
ISSUER = "http://login.lab"
SUITE = "internal-ai-suite"                                 # version 1: one token for every server
OK_ORIGINS = {"http://localhost:3000"}
KEY = Path(__file__).resolve().parent.parent / "lab-key"    # outside this folder, so the container can't read it


def key():
    if not KEY.exists():
        new = KEY.with_name(f"lab-key.{os.getpid()}")
        with open(os.open(new, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600), "w") as f:
            f.write(secrets.token_hex(32))
        try:
            os.link(new, KEY)                               # only the first one wins
        except FileExistsError:
            pass
        new.unlink()
    return KEY.read_bytes()


def sign(text):
    return hmac.new(key(), text.encode(), hashlib.sha256).hexdigest()


def mint(audience, seconds=300, issuer=ISSUER):
    claims = {"iss": issuer, "sub": "maya", "aud": audience, "exp": time.time() + seconds}
    text = base64.urlsafe_b64encode(json.dumps(claims).encode()).decode()
    return text + "." + sign(text)


def bearer(token):
    return {"Authorization": f"Bearer {token}"}


def read(header):
    """The claims, or None if the signature isn't ours."""
    scheme, _, token = (header or "").partition(" ")
    text, _, mark = token.partition(".")
    if scheme != "Bearer" or not hmac.compare_digest(mark.encode(), sign(text).encode()):
        return None
    return json.loads(base64.urlsafe_b64decode(text))


def guard_v1(headers, me):
    """Version 1, vulnerable on purpose: real and valid is enough, no matter for whom."""
    claims = read(headers.get("Authorization"))
    return 200 if claims and claims["exp"] >= time.time() else 401


def guard(headers, me):
    origin = headers.get("Origin")
    if origin is not None and origin not in OK_ORIGINS:
        return 403
    claims = read(headers.get("Authorization"))
    if claims is None or claims["exp"] < time.time():
        return 401
    if claims["iss"] != ISSUER or claims["aud"] != me:
        return 401
    return 200
