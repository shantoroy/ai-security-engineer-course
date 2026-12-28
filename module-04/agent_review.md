# Three dials: review one agent

From video 4.4. Fill in one table per agent.

| Agent | Its one job | Owner | Date |
|---|---|---|---|
| | | | |

## Dial 1: functionality. Which tools can it use?

List every function, also the ones that came along with a plugin.

| Function | Does the job stop without it? | Keep, narrow or remove | Narrow version |
|---|---|---|---|
| *Run any database query* | *Yes* | *Narrow* | *Look up one order* |
| | | | |
| | | | |

## Dial 2: permissions. How far does each tool reach?

- [ ] It acts with the user's own short-lived token, not one shared account
- [ ] The log shows the real user behind each request

## Dial 3: autonomy. Does anyone check first?

| Action | Can it be undone? | Run, log, or ask a person | What exactly does the person see? |
|---|---|---|---|
| *Write a draft* | *Easily* | *Run and log* | |
| *Delete records* | *No* | *Ask* | *"Delete 4,000 customer records from production, approve or reject?"* |
| | | | |

How many approvals does one person get per day? ____ If it's fifty, they've stopped reading.

## Around all of it

- [ ] One gate for every tool call, outside the model
- [ ] A step limit per task
- [ ] A kill switch, tested on: ____
