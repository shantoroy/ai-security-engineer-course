"""Video 6.6: a label for every document, checks at the entrance, and a nightly sweep."""
import hashlib
import hmac
from datetime import date

SOURCES = {"policies", "wiki"}
# shortcut: one shared key keeps this in the standard library. Use a real signature (for example Ed25519),
# so the machine that checks can't also sign.
OWNER_KEY = b"demo key, made up"


def fingerprint(text):
    return hashlib.sha256(text.encode()).hexdigest()


def sign(path, digest):
    return hmac.new(OWNER_KEY, f"{path}\n{digest}".encode(), "sha256").hexdigest()


def problem(doc, approved):
    """The first gate that stops this document, or None. approved: path -> hash."""
    if doc["path"].split("/")[0] not in SOURCES:
        return "unknown source"
    digest = fingerprint(doc["text"])
    if approved.get(doc["path"]) != digest:
        return "hash doesn't match the approved file"
    if not hmac.compare_digest(sign(doc["path"], digest), doc.get("signature", "")):
        return "bad signature"
    if not doc.get("owner") or not doc.get("readers"):
        return "no owner or no readers list"
    return None


def sweep(files, index):
    """Compare both sides. files: path -> text in the source. index: path -> hash stored with the chunks."""
    now = {path: fingerprint(text) for path, text in files.items()}
    return {
        "ghosts": sorted(index.keys() - now.keys()),                                   # delete these chunks
        "out_of_date": sorted(p for p in now.keys() & index.keys() if now[p] != index[p]),   # index again
        "missing": sorted(now.keys() - index.keys()),
    }


def needs_review(label, today):
    return date.fromisoformat(label["review_by"]) <= today


if __name__ == "__main__":
    path, text = "policies/returns", "Returns are accepted for 30 days."
    good = {"path": path, "text": text, "signature": sign(path, fingerprint(text)), "owner": "j.ortiz", "readers": ["everyone"]}
    approved = {path: fingerprint(text)}
    edited = {**good, "text": "Returns are accepted for 2 years."}
    print("approved file:              ", problem(good, approved))
    print("stranger's file:            ", problem({**good, "path": "upload/returns"}, approved))
    print("edited file:                ", problem(edited, approved))
    print("edited file and edited list:", problem(edited, {path: fingerprint(edited["text"])}))
    print("sweep:", sweep({path: text, "wiki/new": "Hello"}, {path: fingerprint("Returns are accepted for 60 days."), "wiki/old": "..."}))
