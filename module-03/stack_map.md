# Map of an LLM application

From video 3.1. Draw your own application with these six boxes, then fill in the two tables.

| Box | Its one security job | In our app this is | Owner |
|---|---|---|---|
| Interface | Shows output safely | | |
| Gateway | Checks identity, limits use | | |
| Orchestrator and context builder | Decides what gets in, and labels it | | |
| Model | Writes, and is never trusted | | |
| Tools | Check permission on every call | | |
| Logs | Complete, masked and locked | | |

## Trust boundaries

| Where data crosses | What comes in that we didn't write? | What goes out that we'd regret? |
|---|---|---|
| Browser to gateway | | |
| Orchestrator to the model provider | | |
| Retrieved documents into the context | | |
| Orchestrator to a tool | | |
| Answer back to a browser | | |

**Check yourself:** mark where untrusted text comes in, and where actions go out.
