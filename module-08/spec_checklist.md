# Six questions for an MCP server (video 8.2)

For protocol version 2026-07-28. The links go to the official specification.

| # | Question | How to test | Result |
|---|---|---|---|
| 1 | Does it speak the version from July 2026? | `python spec_check.py <address>` | |
| 2 | Does it refuse a request without a version, and one where the label lies? | `python spec_check.py <address>` | |
| 3 | Does it check that the token is for itself? | Send a real token made for another server. Expect 401 | |
| 4 | Does it look up who owns a number before it uses it? | Use one person's cart number with another person's token | |
| 5 | Does the client check the issuer, and keep keys apart per login service? | Read the client's code or ask the maker | |
| 6 | Do you have a fingerprint of its tools? | `pin.py` | |

`spec_check.py` sends three harmless requests and never calls a tool. Point it only at servers you own or may test.
`handles.py` shows question 4, and why a sealed note needs a signature.

## Marked as old

Still working, but don't build anything new on them. They can be removed from July 28, 2027, at the earliest.

| Search for | Use this |
|---|---|
| Dynamic Client Registration | Client ID Metadata Documents |
| Sampling | Call a model provider directly |
| Roots | A normal tool input |
| Logging in the protocol | stderr or OpenTelemetry |

Read more: [what changed](https://modelcontextprotocol.io/specification/2026-07-28/changelog),
[authorization](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
[deprecated features](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
