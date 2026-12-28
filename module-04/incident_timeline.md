# One incident, two frameworks

From video 4.9. The incident is made up. List the steps in the order they happened.

| When | What happened | Framework | ID | What would have stopped it? |
|---|---|---|---|---|
| 09:02 | Phishing email | ATT&CK | T1566 Phishing | Mail filtering, training |
| 09:40 | Stolen login used | ATT&CK | T1078 Valid Accounts | Stronger sign-in |
| 10:15 | Prompt injection | ATLAS | AML.T0051 LLM Prompt Injection | Untrusted text can't act |
| 10:16 | Data out through the model | ATLAS | Exfiltration, for example AML.T0077 LLM Response Rendering | Block unknown addresses |
| | | | | |

ATLAS version used: ____ (a new one comes out about once a month)

## Monday's plan

- [ ] Pick one system: ____
- [ ] Read three [case studies](https://atlas.mitre.org/studies) that look like it
- [ ] Make a layer in the [ATLAS Navigator](https://mitre-atlas.github.io/atlas-navigator/), or open `support-copilot.layer.json` and change it
- [ ] Choose the reddest square, and write the ID in the ticket
