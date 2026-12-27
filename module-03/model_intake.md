# Before a model, adapter or dataset comes in

From video 3.6. A model file is software. If you can't answer three of the five questions, don't run it.

| Question | Answer |
|---|---|
| Who published it, and is the account verified? | |
| What was it trained on? | |
| Which exact version, by commit? | |
| What's the license? | |
| Has anybody outside looked at it? | |

## The road into production

- [ ] Downloaded into a sandbox with no network and no secrets
- [ ] Format is safetensors, or a pickle was converted there
- [ ] No remote code, or the code was read and pinned to a commit
- [ ] Dataset loading scripts and templates were read
- [ ] Scanned, then loaded for the first time in the sandbox
- [ ] Copied to the internal registry, and the hash recorded
- [ ] Added to [ai-bom.yaml](ai-bom.yaml)
- [ ] Production can only load from the registry

## Loading it (Transformers)

```python
model = AutoModel.from_pretrained(
    "registry.internal/cool-model",     # your own copy
    revision="<full commit hash>",
    use_safetensors=True,
    trust_remote_code=False,
)
```
