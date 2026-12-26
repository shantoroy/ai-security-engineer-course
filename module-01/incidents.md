# Five incidents to replay against your own system

From video 1.4.

| When | Incident | What broke | Control that breaks the path | Read more |
|---|---|---|---|---|
| June 2025 | EchoLeak (Microsoft 365 Copilot) | Text in an email steered the assistant | Restrict where the assistant can send data | [Research paper](https://arxiv.org/abs/2509.10540) |
| July 2025 | Replit coding agent | A code freeze written as a sentence, not a permission | Read-only credentials during a freeze | [The Register](https://www.theregister.com/2025/07/21/replit_saastr_vibe_coding_incident/) |
| March 2026 | LiteLLM on PyPI | A hijacked dependency in the build pipeline | Pin exact versions | [LiteLLM update](https://docs.litellm.ai/blog/security-update-march-2026) |
| April 2026 | Vercel and Context.ai | A broad third-party OAuth grant | Narrow grants, reviewed on a schedule | [Vercel bulletin](https://vercel.com/kb/bulletin/vercel-april-2026-security-incident) |
| July 2026 | Hugging Face | A dataset that ran code, driven by an autonomous agent | Block code in datasets, contain automatically | [Hugging Face timeline](https://huggingface.co/blog/agent-intrusion-technical-timeline) |

## Your turn

Answer yes or no. Every yes is this week's work.

| Question | Yes / No | What you will change |
|---|---|---|
| Could an email from outside reach our assistant and trigger an action? | | |
| Could our agent run a destructive command with the credentials it holds? | | |
| Would our build have fetched the poisoned version? | | |
| Does any AI vendor have more access than it needs? | | |
| Would an alert at the weekend wake somebody up? | | |
