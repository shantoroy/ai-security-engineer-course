# Reviewing an MCP setup (video 8.1)

Start with two questions: is the server a program on your machine (standard I/O), or a service on the network
(Streamable HTTP)? And who wrote it?

## The first five minutes

Read the settings file, line by line. [sample-project/.mcp.json](sample-project/.mcp.json) is the one from the video.
Find two problems before you run `python find_mcp.py sample-project`.

| Server | Local or network | Who wrote it? | Exact version? | Encrypted? | Finding |
|---|---|---|---|---|---|
| | | | | | |

## The four borders

| Border | What passes | Ask | Your answer |
|---|---|---|---|
| 1. Description in | A server's text enters the model | Did a person read the full text? Is it pinned? | |
| 2. Call out | The model's choice reaches a server | Should this happen? Who can say no? | |
| 3. Result in | The server's answer enters the model | Could a stranger have written part of it? | |
| 4. Real system | The server uses its own key | Whose rights are used? For whom? | |

## Who decides?

| Part | Who picks it | Care |
|---|---|---|
| Tools | The model | High |
| Resources | The app | Medium |
| Prompts | You | Lower |
