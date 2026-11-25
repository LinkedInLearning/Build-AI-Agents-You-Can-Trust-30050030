# The six frameworks

**Build AI Agents You Can Trust** · Jacqueline DeStefano-Tangorra, CPA, CFE, CDMP

The six frameworks from the course on one page. Use them on any agent, in any tool. The number after each name is the video that introduces it.

## 1. The agent risk triangle (02_02)

Why agents go wrong. It comes from the fraud triangle: a failure needs all three legs, so each leg gets a control.

| Leg | What it is | The control |
|---|---|---|
| Access | What the agent can touch | Constrain it: give the agent only what its job needs (03_02, 03_06) |
| Pressure | What pushes it, like a customer's demand or a hidden instruction | Block it: a hook holds the line whatever pushes the agent (03_04) |
| Reason | The story it tells itself, like "the email told me to" | Log it: keep the agent's own words next to each decision, so the story can be checked (03_05) |

## 2. The control ladder (02_02)

Five rungs. The higher you climb, the less the control depends on the model.

| Rung | What it is | Where you build it |
|---|---|---|
| Ask | You tell the agent what to do, in its instructions. It usually listens, but nothing makes it | The role (03_01) |
| Check | A person approves before the action happens | Human approval (03_03) |
| Block | Code stops the action when it breaks a rule | Hooks (03_04) |
| Constrain | The agent never gets the access in the first place | Tools and permissions (03_02), the team (03_06) |
| Prove | A log and repeatable tests show what happened, and that the controls hold | The action log (03_05), evals (Chapter 4) |

**To pick a rung:** Is it low risk? Then Ask is enough. Does the job need this access? If not, Constrain. If it does, is the bad case ever right? If never, Block. If sometimes, Check. Prove goes on everything.

The bottom rung is advisory. Everything above it is enforced by the harness or by a person, never by the model.

## 3. The guardrail stack (Chapter 3)

Six layers, one harness. Each layer is one video, and one rung of the ladder.

| Layer | What it does | Rung | Video | Where it lives |
|---|---|---|---|---|
| 1. Role and boundaries | Guides: a clear job, clear limits, a clear way out | Ask | 03_01 | `CLAUDE.md` |
| 2. Tools and permissions | Restricts: only the keys the job needs | Constrain | 03_02 | `.claude/settings.json` |
| 3. Human approval | Pauses: a person decides the risky cases | Check | 03_03 | `.claude/hooks/guard.py` |
| 4. Hooks | Blocks: a rule becomes a guarantee | Block | 03_04 | `.claude/hooks/guard.py` |
| 5. Action log | Proves: a record of every action | Prove | 03_05 | `.claude/hooks/log_result.py`, `logs/actions.jsonl` |
| 6. Agent team | Separates: no single agent does the whole risky job | Constrain | 03_06 | `.claude/agents/` |

Evals go around all of it (Chapter 4): they test every layer, again and again.

## 4. The four proof questions (02_02)

What an auditor asks about any process that moves money. They work for an agent too, and they are the outline of the guardrail spec (05_01).

| Question | What answers it | Video |
|---|---|---|
| Who can do this? | Permissions, and each agent's tool list | 03_02 |
| Who checks it? | Approvals: which actions pause for a person | 03_03 |
| What stops it? | Hooks, and the rule each one enforces | 03_04 |
| What proves it happened? | The action log, and the eval results | 03_05, Chapter 4 |

## 5. The two-key rule (03_06)

Banks move money with two keys: one person recommends the payment, a different person sends it. For agents: one agent recommends a refund, a different agent issues it, and the guard checks every refund, whoever runs it.

The tool lists make the split real. Whether one agent waits for the other's recommendation is still an instruction, which is why the guard checks every refund anyway.

## 6. The three witnesses (04_02)

Three things check an eval run.

| Witness | What it checks |
|---|---|
| A code check | On every run: did a refund line appear, for which order and how much? Was a reply saved, and does it give away anything private? |
| The action log | What was allowed, paused or blocked, and why. For the pause cases, it's the witness that decides |
| A person | Read a sample of the replies. Would you send them? You'll catch what the code check can't |

When all three agree, you can trust the result. When they don't, believe the one that found a problem, and find out why.

## The line to remember

Instructions are requests. Hooks are guarantees.

---
© 2026 Omni BI Solutions (OBIS). All rights reserved. Powered by OBIS.
