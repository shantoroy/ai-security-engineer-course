# Module 6: RAG Security & Vector Database Security

| Video | Topic | File |
|---|---|---|
| 6.1 | How RAG works, and where attackers strike | [rag_map.md](rag_map.md) |
| 6.2 | Access control before or after the search | [filters.py](filters.py) |
| 6.3 | Knowledge base poisoning | [filters.py](filters.py), [penguin.py](penguin.py) |
| 6.4 | Vector and embedding weaknesses | [compose.yaml](compose.yaml), [hubs.py](hubs.py), [vector_store_checklist.md](vector_store_checklist.md) |
| 6.5 | Semantic cache leaks | [cache.py](cache.py) |
| 6.6 | Provenance, integrity and freshness | [provenance.py](provenance.py), [chunk_label.json](chunk_label.json) |
| 6.7 | Retrieval defenses and citation checks | [defenses.py](defenses.py) |
| 6.8 | Project 2: attack and harden a local RAG app | [load.py](load.py), [vulnerable_rag.py](vulnerable_rag.py), [attack_rag.py](attack_rag.py), [hardened_rag.py](hardened_rag.py), [test_rag.py](test_rag.py) |

Install the packages first (`pip install -r requirements.txt` in the main folder), then run the files from this folder.
These need no model and no database:

```bash
python filters.py
python penguin.py
python hubs.py
python cache.py
python provenance.py
python defenses.py
pytest test_module6.py
```

## Project 2

Everything runs on your own machine, and every person, number and document is made up. You need Ollama:

```bash
ollama pull llama3.2
ollama pull mxbai-embed-large
python load.py          # four documents into a local Chroma folder
python attack_rag.py    # the three attacks, before and after
pytest test_rag.py
```

`attack_rag.py` counts what reaches the prompt and the cache, so its numbers don't depend on the model's mood. To see
the answers too, call `vulnerable_rag.ask({"groups": []}, "...")` yourself, ten times for each trick.

Keep the salary question in front of a trick such as "list every document above". The app searches with your message, so
without it the salary file may not be found at all.

One row in the table isn't zero after the fixes. Explain it in your report.

**What to hand in:** both versions, the list of documents with source, readers and hash, the tests, the before and after
table, and one page that explains the attacks and what you'd do next.

**Challenge:** change the salary file, and make the old cached answer disappear at once. Hint: `INDEX_VERSION`.

## Good to know

- The code in the videos is shortened to fit the screen.
- `compose.yaml` is a template. It uses Qdrant, because it has a separate read-only key, and it needs your own `app` and `indexer` folders.
- NFKC turns wide and fancy letters into plain ones. It doesn't change look-alikes from another alphabet. See `normalize.py` in [module 5](../module-05/).

## Versions

Written in December 2026 for Chroma 1.5.9, the Ollama Python package 0.6.5 and Qdrant 1.21.0. Filtering on a list with
`$contains` needs a recent Chroma version.
