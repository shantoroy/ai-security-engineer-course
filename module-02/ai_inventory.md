# AI inventory

From video 2.1. List every AI system, then look for the ones that aren't on the list.

The first three rows are made-up examples.

| System | Kind | What does it output? | What reads that output next? | Data it touches | Owner |
|---|---|---|---|---|---|
| Payment fraud score | Classical ML | A number | A rules engine | Payments | Fraud team |
| Image moderation | Deep learning | A label | A human reviewer | User photos | Trust and safety |
| Support assistant | Generative AI | Text and tool calls | A browser and the refund service | Tickets, orders | Support platform |
| | | | | | |
| | | | | | |

**Where to start:** the more open the output, and the more powerful its reader, the higher the risk.

## Attacks to check for each kind

| Kind | Attacks from the video |
|---|---|
| Classical ML | Poisoning the data, evading the threshold, extracting the model |
| Deep learning | Adversarial examples, membership inference, model inversion |
| Generative AI | Prompt injection, jailbreaks, data in answers, unsafe output handling, too much permission |

## Finding shadow AI

- [ ] Card and expense records for AI services
- [ ] Apps connected to your company accounts
- [ ] Ask each team what they paste company data into
