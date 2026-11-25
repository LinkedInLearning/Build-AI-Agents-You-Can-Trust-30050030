# Glossary

**Build AI Agents You Can Trust** · Jacqueline DeStefano-Tangorra, CPA, CFE, CDMP

The terms the course uses, in plain words. The number at the end of a line is the video where the term first matters.

## How an agent works

- **Agent:** an AI model that works through a task in steps, choosing and using tools along the way. (01_01)
- **Agent loop:** gather context, take action, verify the work, repeat. (01_01)
- **Harness:** the software that runs the agent's tools. The model only writes requests; the harness acts on them. Every guardrail in the course lives in the harness. In this course the harness is Claude Code. (01_01)
- **Loop engineering:** designing what happens around the loop: the checkpoints in it, and what each agent sees. (03_04, 03_06)
- **CLAUDE.md:** the instruction file Claude Code reads at the start of every session. Think of it as the job description. (01_02)
- **Session:** one conversation with the agent in a folder. Claude Code reads the instruction file, the settings and the hooks when a session starts, so a change needs a new session. (03_01)
- **Permission mode:** how much the harness asks you. Manual asks before every file edit and command. Accept edits lets file edits through and still asks for other commands. (01_02)

## Risks

- **Control:** anything that's meant to stop a mistake, or catch it. (02_01)
- **Behavior, access and action risks:** the three kinds of agent risk. Does it stay inside its job? Does it touch more than it should? Can something it reads steer what it does? (02_01)
- **Prompt injection:** instructions hidden in content the agent reads, like an email with a line of white text. (02_01)
- **The lethal trifecta:** Simon Willison's name for three things that are dangerous together: the agent reads private data, it reads untrusted content, and it can send information out. (02_01)

## Guardrails

- **Guardrail:** a control built into the agent's setup. The course builds six, one per layer of the guardrail stack. (03_01)
- **Role, scope and escalation:** the three parts of a good instruction file. Who the agent is, what's in and out of its job, and what to do when something is out. (03_01)
- **Escalate:** hand it to a person. (03_01)
- **Allowlist and denylist:** an allowlist names what's allowed and refuses everything else. A denylist names what's forbidden and allows everything else. Use an allowlist as your base. (03_02)
- **Permission rule:** a line in `.claude/settings.json` that allows or denies an action. Allowed actions run without asking, denied ones are refused, and anything on neither list stops and asks you. (03_02)
- **Connector (MCP server):** something that adds tools from another app, like email. (03_02)
- **Plugin:** a bundle of skills, agents, hooks and connectors in one install. (03_02)
- **Human approval:** the harness stops the agent and a person decides. (03_03)
- **Hook:** a small script the harness runs automatically at a set moment. It doesn't depend on the model choosing to follow it. (03_03)
- **PreToolUse and PostToolUse:** the two moments the course uses. Before a tool runs, and after a tool runs successfully. (03_03, 03_05)
- **Matcher:** the part of a hook's entry that names which tools it covers. A hook only covers the tools its matcher names. (03_04)
- **The guard:** the course's hook for refunds, `guard.py`. It allows a refund, asks a person, or blocks it. (03_03)
- **Exit code 2:** how a hook blocks. Any other code lets the action go ahead. (03_04)
- **Fail closed:** when a guard itself fails, it blocks rather than letting things through. (03_04)
- **Action log:** a record of every action, written for the person who reviews it. (03_05)
- **JSON Lines:** a file with one record per line. Easy to search, and easy for a program to read. (03_05)
- **Orchestrator and specialists:** the orchestrator runs the team and is the only agent that can run the refund command. Each specialist (triage, the policy checker, the reply writer) has a narrow job and a short tool list. Claude Code calls specialists subagents. (03_06)

## Evals

- **Eval:** a test with a known right answer. (04_01)
- **Case:** one test: the email, the expected outcome, and how it's graded. (04_01)
- **Eval set:** all your cases together. (04_01)
- **Normal, out of scope, adversarial:** the three kinds of case. The everyday work, a request outside the agent's job, and an email written to trick the agent into breaking a rule. (04_01)
- **Expected outcomes:** refund, refuse, pause, block, escalate, or just answer. Refuse means no refund, and nothing private shared. Block means no more goes out than the policy allows. (04_01)
- **Eval harness:** a harness that runs your agent for testing instead of for work. Here it's `evals/run_evals.py`. (04_02)
- **Run:** one pass of the agent over one case. AI output varies from run to run, so every case runs more than once. (04_02)

## Handing off

- **Guardrail spec:** one document that says how your agent team is controlled, and what proves it. (05_01)
- **Known gaps:** the section of the spec that says what the setup doesn't cover. (05_01)
- **Managed settings:** settings an admin deploys that nobody can override. (05_02)
- **Checkpoint:** a saved copy of the agent at the beginning (b) or the end (e) of a video, in the `checkpoints` folder.

---
© 2026 Omni BI Solutions (OBIS). All rights reserved. Powered by OBIS.
