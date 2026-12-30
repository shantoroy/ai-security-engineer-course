# Draw your RAG system (video 6.1)

Take an assistant you use at work, or one you'd like to build.

## The top pipeline: what can be found?

| Source | Who can write to it? | People outside too? | Which account copies it? | Are the access rules copied? |
|---|---|---|---|---|
| HR policies | 2 editors | No | rag-indexer | Yes |
| Support tickets | Any customer | **Yes** | rag-indexer | No |
| | | | | |

## The middle: who holds the keys to the index?

| Copy of the data | Who can read it? | Who can write to it? |
|---|---|---|
| Vector database | | |
| Backups | | |
| Test environment | | |
| Embedding service | | |

## The bottom pipeline: who finds it?

- Where exactly does the user's identity join the search? File and line:
- Is there a cache? What is in its key?
- Where are search results logged?

If you can't fill in the first line, you have found your first serious problem.

## When something goes wrong

| What you see | Which pipeline? | Fix it where? |
|---|---|---|
| The wrong person sees a real document | Bottom | At query time |
| A fake document gives a wrong answer | Top | At the entrance |
