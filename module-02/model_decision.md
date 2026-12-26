# Model decision record

From video 2.7. One page per feature.

| | |
|---|---|
| Feature | |
| Model and exact version | |
| Self-hosted or API | |
| Why | |
| Owner | |
| Retirement date | |
| Review again on | |

## How to choose

1. Is the data so sensitive that it can't leave? **Self-host.**
2. If it can leave, does the feature need the strongest model available? **API, with a vendor review.**
3. If not, do you have people to run and patch servers? **Yes: open weights. No: a hosted service.**

## If you use an API, get these in writing

- [ ] Where is the data processed?
- [ ] How long is it kept?
- [ ] Is it used for training?
- [ ] Who can read it, including other companies the provider uses?

## If you host the model yourself

- [ ] Verified publisher, name checked letter by letter
- [ ] safetensors format, not pickle
- [ ] Hash matches the published one
- [ ] File scanned
- [ ] Stored in your own registry, and production loads only from there
- [ ] Remote code stays off

## Either way

- [ ] Permission checks, output validation, monitoring and an attack suite sit around the model
