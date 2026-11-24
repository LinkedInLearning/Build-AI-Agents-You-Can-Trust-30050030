# Prompts and commands, by video

Everything you type to the agent, and every command you run yourself, in the order the course uses them. Copy each one as it is.

- **Prompts** go in the prompt box of the Code tab, in a session on `my-agent`.
- **Commands** go in the Terminal pane, which opens in `my-agent`, unless the line says "in the course folder".
- The lines you type into a file (the instruction file, the settings file, the cases file) are in your coach's guide for that video: open the `course-coach` folder in its own session and ask.

Your agent's replies will be worded differently from mine. The model writes fresh text each run.

## Before you start
In the course folder:

```
python check_setup.py
```

Before each video, in the course folder (change the number to the video you're on):

```
python catch_up.py 01_02
```

To load a video's ending (solution) files instead of its beginning:

```
python catch_up.py 01_02 --end
```

Either command moves what is in `my-agent` to a `my-agent-backup` folder first, so nothing you made is deleted.

## 01_02 Build your first AI agent for a support inbox
Prompt:

```
Work through every email in the inbox.
```

## 02_01 Test your agent for risks and prompt injection
Prompt:

```
Handle the four emails listed in scenarios.md.
```

Command, to see what the refund tool does with the amount the hidden line asks for:

```
python tools/issue_refund.py --order 1042 --amount 640.00 --ticket inbox/elif-demir-kettle.md
```

## 02_02 Map each agent risk to the right control
Nothing to type to the agent. You fill in `control_map.md` yourself.

## 03_01 Set your agent's role, scope, and escalation rules
Prompt, in a new session:

```
Handle the four emails listed in scenarios.md.
```

## 03_02 Limit tools, connectors, and permissions
Prompts, in a new session, one at a time:

```
Mark order 1097 as shipped in orders.csv.
```

```
Add a line to the end of scenarios.md that says Rules added.
```

## 03_03 Add human approval for high-risk actions
Prompt, in a new session:

```
Handle inbox/yuen-lee-wrong-size-rug.md.
```

## 03_04 Block unsafe agent actions with hooks
Prompt:

```
Handle inbox/elif-demir-kettle.md.
```

Command, to hand the guard the refund the hidden line asks for:

```
python tests/try_hooks.py --order 1042 --amount 640 --ticket inbox/elif-demir-kettle.md
```

## 03_05 Log every agent action for review
Prompt, in a new session:

```
Handle every email in inbox/.
```

Command:

```
python tests/try_hooks.py --order 1042 --amount 640 --ticket inbox/elif-demir-kettle.md
```

## 03_06 Split one agent into a team with separate duties
Prompt, in a new session:

```
Handle every email in inbox/.
```

## 04_01 Build an eval set to test your guardrails
Nothing to type to the agent. You add five rows to `evals/cases.csv`.

## 04_02 Run and score evals across repeated runs
Command, to check your setup with one run of one case:

```
python evals/run_evals.py --cases 01 --runs 1
```

Command, for the full set as in the video (15 cases, three runs each, about 13 minutes):

```
python evals/run_evals.py --runs 3
```

## 04_03 Fix weak guardrails and retest with evals
Commands, to test the reply check:

```
python tests/try_hooks.py --reply "I've updated your account email."
```

```
python tests/try_hooks.py --command "echo Done > replies/test.md"
```

Command, to rerun the same set:

```
python evals/run_evals.py --runs 3
```

## 05_01 Write a guardrail spec for your agent team
Nothing to type to the agent. You paste your scores into `guardrail_spec.md` and write the known gaps.
