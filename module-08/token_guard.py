"""Video 8.5: one field and one comparison.  Run: python token_guard.py

The signing here is a stand-in, so the file needs no packages. Use a tested library and your login service's public key
in real projects, and tell the library which audience you expect.
"""
import base64
import hashlib
import hmac
import json
import secrets
import time

LOGIN = "https://login.acme.com"
DOCS, BILLING = "https://docs.acme.com/mcp", "https://billing.acme.com/mcp"
KEY = secrets.token_bytes(32)


def sign(text):
    return hmac.new(KEY, text.encode(), hashlib.sha256).hexdigest()


def mint(user, resource, scope, minutes=5, issuer=LOGIN):
    """What the login service does. `resource` is the server that the client named."""
    claims = {"iss": issuer, "sub": user, "aud": resource, "scope": scope, "exp": time.time() + 60 * minutes}
    text = base64.urlsafe_b64encode(json.dumps(claims).encode()).decode()
    return text + "." + sign(text)


def verify_signature(token):
    text, _, mark = str(token).partition(".")
    if not hmac.compare_digest(mark.encode(), sign(text).encode()):
        return None
    return json.loads(base64.urlsafe_b64decode(text))


def guard(token, me, need):
    """200: come in. 401: I don't know you. 403: I know you, but you can't do this."""
    claims = verify_signature(token)
    if claims is None or claims["iss"] != LOGIN or claims["exp"] < time.time():
        return 401
    if claims["aud"] != me:                # exactly equal: not "contains", not "starts with"
        return 401
    if need not in claims["scope"].split():
        return 403                         # a real server names the missing right, so the client can ask for it
    return 200


if __name__ == "__main__":
    docs, billing = mint("maya", DOCS, "docs:read"), mint("maya", BILLING, "billing:read")
    print("docs token at docs          ", guard(docs, DOCS, "docs:read"))
    print("docs token at billing       ", guard(docs, BILLING, "billing:read"), " <- ring the alarm")
    print("billing token, read         ", guard(billing, BILLING, "billing:read"))
    print("billing token, refund       ", guard(billing, BILLING, "billing:write"), " <- ask Maya for this one right")
    print("the lazy token at billing   ", guard(mint("maya", "internal-ai-suite", "docs:read billing:write"), BILLING, "billing:write"))
    print("token from another login    ", guard(mint("maya", BILLING, "billing:write", issuer="https://login.evil.test"), BILLING, "billing:write"))
