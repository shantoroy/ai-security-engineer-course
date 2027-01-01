# Your MCP servers (video 8.7)

One line for each server. Start with the lines where the power is high and the owner is empty.

| Server | Owner (a person) | Runs where | Can touch | Reads strangers' text? | Exact version | Fingerprint saved | Last look | End date |
|---|---|---|---|---|---|---|---|---|
| Calendar | Ines | Network | Read events | Yes, invitations | | | | |
| | | | | | | | | |

Where to look: project files, home folders, desktop apps, test servers on the network.
`python find_mcp.py <folder>` finds the files.

## How much checking?

| | Calm text only | Reads strangers' text |
|---|---|---|
| **Strong** (writes, pays, deletes) | A person, limits, an approval for each action | Split it in two. If you can't: the full program |
| **Weak** (reads public things) | The machine check is enough | A person looks |

## Three months

1. **Count.** Everything still works.
2. **Warn.** The check is yellow and explains the way. Fill the shelf with the servers most people use.
3. **Block.** Only when most of the servers in use are on the shelf.
