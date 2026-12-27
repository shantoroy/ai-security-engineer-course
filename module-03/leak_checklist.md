# Seven places data can leak

From video 3.3. In a design review, walk down the list. In an incident, walk up it, from what leaked to where it came from.

| Stop | Who can read it here? | How long is it kept? | Does it cross a trust boundary? | Control from the video | In place? |
|---|---|---|---|---|---|
| 1. Prompt | | | | Mask at the front door | |
| 2. Retrieved chunks | | | | Filter by the user's access, before the search | |
| 3. Tool arguments | | | | Check destination, schema, length and content | |
| 4. Reasoning | | | | Hide it, or protect it like the data | |
| 5. Logs and traces | | | | Mask before storing, set a deletion date, limit readers | |
| 6. Embeddings | | | | Protect and delete them like the documents | |
| 7. Response | | | | Clean it before it's displayed | |

## Ask your model provider, in writing

- [ ] Do you keep our prompts and answers? For how long?
- [ ] Do you train on them?
- [ ] Who else can read them?
