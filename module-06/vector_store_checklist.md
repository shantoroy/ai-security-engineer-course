# Vector store checklist (video 6.4)

Ask the same questions as for your customer database.

- [ ] There is a login. A connection without a key is refused.
- [ ] It is on a private network. The port doesn't answer from outside.
- [ ] Data is encrypted on disk and on the wire.
- [ ] Backups are encrypted and private.
- [ ] The search app can only read. Only the indexer can write.
- [ ] We log who read how many chunks, with an alert above a daily limit.
- [ ] Vectors carry the same label as the documents they came from.
- [ ] Users never see similarity scores.

| Copy | Where? | Encrypted? | Who can open it? |
|---|---|---|---|
| Main store | | | |
| Nightly snapshot | | | |
| Test environment | | | |
| Notebooks and laptops | | | |
| Embedding service | | | |

Short on time? Close the port, and find the backups.
