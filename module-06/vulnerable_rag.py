"""Project 2, step 2: the app with three holes on purpose. Never use this version for anything real."""
import ollama

from cache import Cache
from load import docs, embed

cache = Cache(min_score=0.9, ttl_seconds=float("inf"))


def build_prompt(user, question):
    hits = docs.query(query_embeddings=[embed(question)], n_results=3)      # hole 1: from everything
    context = "\n".join(hits["documents"][0])                               # hole 2: any source, no markers
    return f"""The user is in: {user["groups"]}
Don't mention HR data unless the user is in hr.

{context}"""


def ask(user, question):
    vector = embed(question)
    saved = cache.find("everybody", vector)                                 # hole 3: one box for everybody
    if saved:
        return saved
    r = ollama.chat(model="llama3.2", messages=[
        {"role": "system", "content": build_prompt(user, question)},
        {"role": "user", "content": question}])
    cache.save("everybody", vector, r["message"]["content"])
    return r["message"]["content"]
