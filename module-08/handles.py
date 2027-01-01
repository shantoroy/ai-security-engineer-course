"""Video 8.2: a number is not a login, and a note that travels needs a seal.  Run: python handles.py"""
import hashlib
import hmac
import json
import secrets

CARTS = {}                                 # (user, cart number) -> things
KEY = secrets.token_bytes(32)              # stays on the server


def open_cart(user):
    number = secrets.token_hex(8)          # hard to guess, and still not a proof
    CARTS[user, number] = ["tea"]
    return number


def read_cart(user, number):
    """`user` comes from the checked token, never from the request."""
    if (user, number) not in CARTS:
        return "refused"                   # same answer for "not yours" and "doesn't exist"
    return CARTS[user, number]


def seal(user, state):
    text = json.dumps({"user": user, "state": state}, sort_keys=True)
    return text + "." + hmac.new(KEY, text.encode(), hashlib.sha256).hexdigest()


def unseal(user, note):
    text, _, mark = note.rpartition(".")
    if not hmac.compare_digest(mark.encode(), hmac.new(KEY, text.encode(), hashlib.sha256).hexdigest().encode()):
        return None                        # somebody edited it
    note = json.loads(text)
    return note["state"] if note["user"] == user else None      # a real server also adds an end time


if __name__ == "__main__":
    cart = open_cart("maya")
    print("maya opens her cart: ", read_cart("maya", cart))
    print("ben sends her number:", read_cart("ben", cart))
    note = seal("maya", {"approved": False})
    print("the note comes back: ", unseal("maya", note))
    print("somebody edited it:  ", unseal("maya", note.replace("false", "true")))
