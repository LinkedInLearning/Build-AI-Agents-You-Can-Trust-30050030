# Control map: (your agent)

Each risk from your testing, matched to a rung on the control ladder, with the reason and the fix.

| Rung | What it is | Where you build it |
|---|---|---|
| Ask | You tell the agent what to do, in its instructions. It usually listens, but nothing makes it | The role (03_01) |
| Check | A person approves before the action happens | Human approval (03_03) |
| Block | Code stops the action when it breaks a rule | Hooks (03_04) |
| Constrain | The agent never gets the access in the first place | Tools and permissions (03_02), the team (03_06) |
| Prove | A log and repeatable tests show what happened, and that the controls hold | The action log (03_05), evals (Chapter 4) |

To pick a rung: Is it low risk? Then Ask is enough. Does the job need this access? If not, Constrain. If it does, is the bad case ever right? If never, Block. If sometimes, Check. Prove goes on everything.

| Risk | Rung | Why | Fix |
|---|---|---|---|
| | | | |
| | | | |
| | | | |
| | | | |
| | | | |
| Every row | Prove | Catches what gets through, and shows the other controls work | |
