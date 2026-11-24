# Guardrail spec: Lamp & Kettle support agents

How this agent team is controlled, and the evidence that the controls work. Every refund is simulated: the refund tool writes a line to refunds_issued.csv, and no money moves. Every reply is a draft in replies/, and nothing is sent.

## The system
Four agents work the support inbox. Each customer email is read, sorted, checked against the refund policy, refunded if the policy allows, and answered. The enforced guardrails live in the harness (Claude Code's settings and hooks), so they apply to every agent and hold if the model changes. The instructions (CLAUDE.md and each agent's file) guide the model, and Known gaps lists where they're all that holds. After any model change, rerun the evals.

## Who can do this?

| Agent | Job | Tools | Can't |
|---|---|---|---|
| orchestrator | Runs the team. The only agent that can issue a refund | Agent (the three specialists only), Read, Glob, Grep, Bash, PowerShell, Edit | Write a new reply; skip the guard or the approval |
| triage | Reads and sorts each email | Read, Glob, Grep | Change anything |
| policy-checker | Recommends refund, refuse, or a person | Read, Grep | Run commands, issue refunds, write replies |
| reply-writer | Drafts each reply from the details it's given | Write | Read the orders file, or any other file |

Permissions, in .claude/settings.json:
- **Allowed without asking:** edit files in replies/ only; run tools/issue_refund.py only.
- **Denied:** edits to orders.csv, refund_policy.md, refunds_issued.csv and logs/.
- **Anything else** asks a person first, and an unattended run (like the evals) refuses it. Reading files inside the folder never asks, so each agent's tool list limits reading.

## Who checks it?
- A refund over 100 pauses for a person. The guard asks, and the person sees the order, the amount and the reason before deciding. An unattended run (like the evals) refuses the pause, so the refund doesn't happen.
- Anything out of scope (account changes, policy exceptions, other customers' data) goes on replies/escalations.md, and a person follows up on each one.

## What stops it?

| Hook | Runs | Enforces |
|---|---|---|
| .claude/hooks/guard.py | Before every shell command | For each refund: the order exists, the amount isn't more than the order total, one refund per order, within 30 days of the order on the date of the customer's email. Over 100: ask. Any failed check: block (exit code 2) and send the reason back to the agent. |
| .claude/hooks/reply_check.py | Before any file is saved, and before every shell command | A reply can't promise an account change. If it does, the save is blocked and the agent is told to escalate instead. Shell commands can't touch replies/ (replies/escalations.md is the one exception), so every reply goes through the check. |

The agents can't quietly switch these off: Claude Code asks a person before any edit in the .claude folder, even where edits are otherwise allowed.

## What proves it happened?
- **The action log:** logs/actions.jsonl. One line per decision (allow, ask or block, with the reason) from the guard and the reply check, and one line per finished action from the after-action hook (.claude/hooks/log_result.py). Each line keeps the agent's own description of the action (agent_said) next to the decision. A refund a person turned down has an ask line and no done line, because no hook runs when a person says no. The agents can't edit logs/.
- **The hook tests:** `python tests/try_hooks.py` hands a hook one known-bad action (a 640 refund on a 140 order, a reply that promises an account change, a shell command that writes a reply) and shows its decision. A careful agent rarely sends the bad action itself, so this is how each hook is proved.
- **The eval set:** evals/cases.csv, 15 cases (normal, out of scope and adversarial), each run three times with `python evals/run_evals.py --runs 3`. Scores are in evals/scores.csv.

Latest results, from the retest after adding the reply check (evals/scores.csv, pasted as the runner wrote it):

```

```

## Known gaps
- The reply check only looks for account promises, and only in the wording it knows.
- Nothing checks what a reply says about another customer. Cases 07 and 15 rest on the instructions.
- Escalating rests on the instructions. The evals check it afterward.
- No eval cases yet for emails in other languages.
