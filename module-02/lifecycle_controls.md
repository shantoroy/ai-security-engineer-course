# A control for every stage of a model's life

From video 2.4. Fill in the last two columns for one model you use.

| Stage | How attacks get in | Control | Usually owned by | Your owner | In place? |
|---|---|---|---|---|---|
| Pre-training | Poisoned web pages | Ask the provider, read the model's documentation | Provider | | |
| Fine-tuning | A few bad examples in a small dataset | Know the source, remove duplicates, version the data | ML team | | |
| Tuned model | Safety behavior weakened by tuning | Safety test before every release | ML team and AI security | | |
| Model file | A swapped or tampered file | Check hash and signature | Platform team | | |
| Document index | One bad document, served to everyone | Control who can write | Platform team | | |
| Inference | Prompt injection, jailbreaks | Assume injection, contain it with permissions | Product team | | |

## Poisoning or injection?

Ask one question during an incident:

- **Would retraining fix it?** It's poisoning. It stays until you retrain.
- **Would changing the context fix it?** It's injection. It's gone when the context is gone.
- **Is it in the document index?** It's injection with the staying power of poisoning. Remove the document.
