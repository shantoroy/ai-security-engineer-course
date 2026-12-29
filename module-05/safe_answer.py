"""Video 5.2: close the exit. Links to unknown hosts are removed, in both Markdown forms.

A filter that only knows the inline form misses the reference form, and both render as the same link.
"""
import re
from urllib.parse import urlsplit

ALLOWED_HOSTS = {"shop.example"}
URL = re.compile(r"(?:[a-z][a-z0-9+.-]*:)?//[^\s<>\"')\]]+", re.I)      # also //host/path, without a scheme


def safe_answer(markdown):
    """Look for addresses, not for link syntax, so a new way to write a link doesn't get past."""
    def keep(match):
        try:
            host = urlsplit(match[0]).hostname
        except ValueError:                           # not a valid address, so not an allowed one
            host = None
        return match[0] if host in ALLOWED_HOSTS else "[link removed]"
    return URL.sub(keep, markdown)


if __name__ == "__main__":
    for text in ("See [the report](https://outside.example/?d=SECRET)",
                 "See [the report][ref]\n\n[ref]: https://outside.example/?d=SECRET",
                 "See [your order](https://shop.example/orders/1)"):
        print(safe_answer(text), "\n---")
