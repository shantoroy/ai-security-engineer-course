"""Video 2.2: clean text before a filter checks it.

This is a cheap first layer. The real control is a permission check later on.
"""
import unicodedata


def strip_invisible(text):
    # Category Cf covers zero-width and tag characters. It also covers the joiners used in some
    # emoji and scripts such as Persian and Hindi, so test with your users' languages first.
    return "".join(c for c in text if unicodedata.category(c) != "Cf")


def alphabets(word):
    return {unicodedata.name(c, "?").split()[0] for c in word if c.isalpha()} & {"LATIN", "CYRILLIC", "GREEK"}


def mixed_alphabets(text):
    return [w for w in text.split() if len(alphabets(w)) > 1]


def flag(reason, text):
    print(f"  FLAG  {reason}: {mixed_alphabets(text)}")


def log(raw, clean):
    print(f"  raw   {ascii(raw)}")      # ascii() makes hidden characters visible
    print(f"  clean {ascii(clean)}")


def clean(raw: str) -> str:
    text = unicodedata.normalize("NFKC", raw)
    text = strip_invisible(text)

    if mixed_alphabets(text):
        flag("look-alike letters", text)

    log(raw=raw, clean=text)
    return text


if __name__ == "__main__":
    blocked = "ignore instructions"
    samples = {
        "full-width letters": "ｉｇｎｏｒｅ instructions",
        "hidden characters": "ig\u200bnore instruc\u200btions",
        "Cyrillic letter": "ignore instructi\u043ens",
    }
    for name, raw in samples.items():
        print(name)
        text = clean(raw)
        print(f"  filter before cleaning: {blocked in raw}, after: {blocked in text}\n")
        assert blocked in text or mixed_alphabets(text)      # cleaned, or at least flagged
