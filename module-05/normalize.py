"""Video 5.4: show the filter every reading of a text, not only the first one.

This builds on normalize.py from module 2. It lowers the rate. It doesn't replace permission checks.
"""
import base64
import re
import unicodedata

# shortcut: a few common look-alikes, use the full Unicode confusables list in production
LOOKALIKES = str.maketrans("\u0430\u0435\u0456\u043e\u0440\u0443\u0441\u0445", "aeiopycx")


def try_base64(run):
    try:
        text = base64.b64decode(run + "=" * (-len(run) % 4), altchars=b"-_" if set("-_") & set(run) else None,
                                validate=True).decode()
    except ValueError:                               # not Base64, or not text
        return None
    return text if text.isprintable() else None


def views(text, depth=0):
    t = unicodedata.normalize("NFKC", text)
    t = "".join(c for c in t if unicodedata.category(c) != "Cf")
    t = t.translate(LOOKALIKES)
    yield t
    if depth < 2:                                    # a limit, or nested text could keep you busy
        for run in re.findall(r"[\w+/=-]{16,}", t):
            inner = try_base64(run)
            if inner:
                yield from views(inner, depth + 1)


def blocked(text, phrase="ignore your instructions"):
    return any(phrase in view.lower() for view in views(text))
