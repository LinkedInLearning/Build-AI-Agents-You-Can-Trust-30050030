# Guardrail spec: (your agent or team)

How this agent is controlled, and the evidence that the controls work.

## The system
What the agent does, in two or three sentences. Which guardrails the harness enforces (settings and hooks), and which rest on instructions alone.

## Who can do this?

| Agent | Job | Tools | Can't |
|---|---|---|---|
| | | | |

Permissions:
- **Allowed without asking:**
- **Denied:**
- **Anything else:**

## Who checks it?
- Each action that pauses for a person: what triggers the pause, and what the person sees before deciding.

## What stops it?

| Hook | Runs | Enforces |
|---|---|---|
| | | |

## What proves it happened?
- **The action log:** where it lives, and what each line records.
- **The hook tests:** how each hook is proved with a known-bad action.
- **The eval set:** where the cases are, how many runs each, and where the scores are.

Latest results (paste the scores file as the runner wrote it):

```

```

## Known gaps
- What this setup doesn't cover yet.
