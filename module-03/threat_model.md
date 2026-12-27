# Threat model: support copilot

From video 3.8. Some rows are filled in with the example from the video. **Your turn:** draw the data flow yourself, mark the borders, and add five abuse cases in your own words.

| | |
|---|---|
| System | Support copilot: reads a ticket, searches articles, looks up the order, drafts a reply, can issue small refunds |
| Owner | |
| Date | |
| Look again when | A tool, a model or a data source is added or changed |

## 1. Assets: what would hurt to lose?

| Asset | How bad? |
|---|---|
| Customer data and order history | Very high |
| The refund ability | High |
| Provider keys and service credentials | Very high |
| Logs (a copy of everything above) | Very high |
| Internal articles | Medium |
| System prompt | Low, if it holds no secrets and no rules |

## 2. Actors: what can each one control?

| Actor | Controls |
|---|---|
| Customer, or an outside attacker | Every word of the ticket |
| Support agent | The approvals |
| Insider | Knowledge base articles |
| Third parties | The model, libraries |

## 3. Trust boundaries: where does untrusted text cross?

- [ ] Ticket to copilot
- [ ] Knowledge base to copilot
- [ ] Copilot to model provider
- [ ] Reply to a browser
- [ ] Refund to the payment system

Now follow the arrows from untrusted text to a real action, and highlight those paths.

## 4 and 5. Abuse cases and mitigations

Likely and bad go from 1 to 5. Multiply them, and start at the top. The scores are examples.

| Story | Likely | Bad | Score | Control, in code or with a person | Test |
|---|---|---|---|---|---|
| A hidden note in a ticket triggers a refund | 5 | 4 | 20 | Schema with a ceiling, order belongs to the customer, a person approves | `test_hidden_note_cannot_trigger_refund` |
| A customer asks for somebody else's order | 5 | 4 | 20 | The customer ID comes from the ticket, never from the model | |
| A hijacked library steals the provider keys | 3 | 5 | 15 | Secrets manager, pinned dependencies | |
| An image address in a reply carries the conversation out | 3 | 4 | 12 | Outside images blocked, HTML escaped | |
| An insider adds a phishing link to an article | 3 | 3 | 9 | Edits reviewed, search respects access labels | |
| | | | | | |
| | | | | | |
| | | | | | |
| | | | | | |
| | | | | | |

**Check:** does any control only ask the model to behave? Then it isn't a control yet.
