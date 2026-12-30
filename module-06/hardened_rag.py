"""Project 2, steps 3 to 5: the same app with the three holes fixed.

user comes from the login session, never from the question. topic comes from topic_of(), so a visitor can't choose it.
"""
import re

import ollama

from cache import Cache, box, is_personal
from defenses import evidence
from load import APPROVED, docs, embed, sha

SENSITIVE = {"access", "payments"}
INDEX_VERSION = 1            # your challenge: change it whenever a document changes
NOTHING = "I couldn't find this in the documents you can access."
cache = Cache(min_score=0.9, ttl_seconds=3600)


def topic_of(question):
    """shortcut: a word list, use a small classifier for more languages"""
    if re.search(r"passwor|badge|access|\bcode\b|log ?in|contraseñ|mot de passe", question, re.I):
        return "access"
    return "payments" if re.search(r"\bpay|invoice|bank", question, re.I) else "general"


def search(user, question, topic):
    groups = ["public", *user["groups"]]
    readers = [{"readers": {"$contains": g}} for g in groups]
    rule = readers[0] if len(readers) == 1 else {"$or": readers}

    if topic in SENSITIVE:           # passwords, payments
        rule = {"$and": [rule, {"trust": "official"}]}

    return docs.query(
        query_embeddings=[embed(question)],
        n_results=3, where=rule)


def unchanged(hits):
    """Drop every chunk whose text is not the approved one."""
    return [{"text": text, "source": meta["source"]}
            for id, text, meta in zip(hits["ids"][0], hits["documents"][0], hits["metadatas"][0])
            if APPROVED.get(id) == sha(text)]


def ask(user, question):
    key = box(user.get("company", "demo"), ["public", *user["groups"]], INDEX_VERSION)
    vector, shared = embed(question), not is_personal(question)
    if shared and (saved := cache.find(key, vector)):
        return saved
    chunks = unchanged(search(user, question, topic_of(question)))
    if not chunks:
        return NOTHING
    rules, blocks = evidence(chunks)
    r = ollama.chat(model="llama3.2", messages=[
        {"role": "system", "content": rules},
        {"role": "user", "content": f"{blocks}\n\nQuestion: {question}"}])
    answer = r["message"]["content"]
    if shared:
        cache.save(key, vector, answer)
    return answer
