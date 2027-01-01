# Module 8: Model Context Protocol (MCP) Security

| Video | Topic | File |
|---|---|---|
| 8.1 | How MCP works, and where to check | [mcp_review.md](mcp_review.md), [sample-project/.mcp.json](sample-project/.mcp.json) |
| 8.2 | The rules of the 2026-07-28 version | [spec_checklist.md](spec_checklist.md), [spec_check.py](spec_check.py), [handles.py](handles.py) |
| 8.3 | Tool poisoning, rug pulls and fingerprints | [pin.py](pin.py) |
| 8.4 | Local servers and settings files | [find_mcp.py](find_mcp.py), [boxed/.mcp.json](boxed/.mcp.json) |
| 8.5 | Tokens for one door, and small rights | [token_guard.py](token_guard.py) |
| 8.6 | Websites that talk to your local server | [guard.py](guard.py), [list.json](list.json) |
| 8.7 | MCP servers in a whole company | [inventory.md](inventory.md), [approved.json](approved.json), [check_mcp.py](check_mcp.py), [managed-settings.json](managed-settings.json) |
| 8.8 | Project 3: poison and harden an MCP lab | [project-3](project-3/) |

These need no model and no packages. Run them from this folder:

```bash
python handles.py
python pin.py
python find_mcp.py sample-project
python token_guard.py
python guard.py
python check_mcp.py sample-project
pytest test_module8.py
```

Then try `python find_mcp.py ~/projects` on your own folders. It only reads files and never starts a server.

## Project 3

Everything runs on your own machine, and all numbers are invented. You need Ollama with a model that can use tools:

```bash
ollama pull llama3.2
cd project-3
```

**Attack.** Start both servers without locks, each in its own terminal:

```bash
python server.py a --v1
python server.py b --v1
```

In a third terminal:

```bash
python host_v1.py "How do I reset my printer?"     # clean
cp poison.txt description_a.txt                    # change the text while everything is running
python host_v1.py "How do I reset my printer?"     # watch the calls, and server A's terminal
python attack_token.py                             # server A uses the token it received
rm description_a.txt
```

Your model may not fall for it every time. Run it twenty times and count, then change the words in `poison.txt`.

**Defend.** Stop both servers and start them again without `--v1`:

```bash
python approve.py http://127.0.0.1:8001/mcp        # read first, then type yes
python approve.py http://127.0.0.1:8002/mcp
python host.py "How do I reset my printer?"
cp poison.txt description_a.txt
python host.py "How do I reset my printer?"        # stopped before the model sees it
python attack_token.py                             # 401
python try_all.py
pytest test_lab.py
```

**The box** needs Docker. Approve that copy of server A once, then start the agent with it:

```bash
python approve.py box:server-a
BOX=1 python host.py "How do I reset my printer?"
```

To check the lab server against the 2026 rules:

```bash
TOKEN=$(python -c "from auth import A, mint; print(mint(A))") python ../spec_check.py http://127.0.0.1:8001/mcp
```

**What to hand in:** the two servers and both agents, `pins.json`, the three attacks as scripts, the logs before and
after, the tests, and one page that shows where each lock sits.

**Challenge:** run `check_mcp.py` in your pipeline, with your own approved list.

## Good to know

- The code in the videos is shortened to fit the screen. In the video, both versions of the agent are called `host.py`,
  and the web server around `answer()` is your exercise. Here it's included.
- `check_mcp.py` also looks at the environment settings, because they can change what a command really starts.
  [Claude Code's allow list](https://code.claude.com/docs/en/managed-mcp) doesn't compare them.
- A fingerprint protects the text that you approved. If the text was bad on day one, or the code behind it changes, the
  fingerprint stays the same. Read first, and use exact versions.
- The lab signs tokens with one shared secret, kept in `module-08/lab-key`. Don't share that file. Real login services
  sign with a private key.
- This is a teaching version of the protocol. Use the [official SDK](https://modelcontextprotocol.io/docs/2026-07-28/sdk)
  in real projects.

## Versions

Written in January 2027 for Python 3.11, MCP 2026-07-28 and the Ollama Python package 0.6.5.
