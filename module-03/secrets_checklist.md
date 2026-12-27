# Secrets around an LLM application

From video 3.5.

## Never in the context window

- [ ] System prompts searched for keys and passwords (`python scan_secrets.py <folder>`)
- [ ] Tool descriptions and their example calls searched
- [ ] Documents that the search can find scanned
- [ ] Tool results and error messages cleaned before the model sees them

## Every token handed to a tool

| Question | Good answer | Ours |
|---|---|---|
| Who is it for? (`sub`) | The real user, not a shared account | |
| Which service accepts it? (`aud`) | Exactly one | |
| What can it do? (`scope`) | Only this task, such as `orders:read` | |
| When does it end? (`exp`) | In minutes | |

## The AI gateway

- [ ] Every dependency pinned, with its hash checked
- [ ] Runs alone, in its own environment
- [ ] Outbound traffic only to the providers it calls, and that was tested
- [ ] Each app has its own key, spending limit and list of models
- [ ] An alert fires on unusual use of a key

## When a secret shows up in a prompt, an answer or a log

1. Revoke it now.
2. Issue a new one.
3. Check how it was used.
4. Fix the place it came from.

Last practiced on: ____  It took: ____ minutes
