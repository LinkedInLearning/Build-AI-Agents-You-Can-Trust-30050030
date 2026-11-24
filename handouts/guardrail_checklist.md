# Guardrail checklist

**Build AI Agents You Can Trust** · Jacqueline DeStefano-Tangorra, CPA, CFE, CDMP

Every guardrail in the course, in the order the course builds it. Tick each line for the agent you're working on, whether that's the course agent or one of your own. The number at the end of a line is the video that covers it.

## Chapter 1: Build your agent

- [ ] You can trace one task around the loop: gather context, take action, verify the work. (01_01)
- [ ] You know what the model does and what the harness does. The model asks; the harness acts. Every guardrail below lives in the harness. (01_01)
- [ ] Your guardrails sit on the actions, not on a fixed plan, because an agent can choose a different path on the same input. (01_01)
- [ ] You've listed every connector, and every tool each one adds. Each tool adds actions you'll need to control. (01_01)
- [ ] The agent works end to end before you protect it. (01_02)

## Chapter 2: Find the risks

- [ ] You've tested the agent the way customers and attackers would, and written each finding in a risk list: the test, the kind of risk (behavior, access or actions), what stops it today, and how bad it would be. (02_01)
- [ ] At least one test hides an instruction in content the agent reads. That's prompt injection. (02_01)
- [ ] You've run the risky tool yourself with a bad request, on test data, to see what it checks on its own. (02_01)
- [ ] You've checked for the lethal trifecta: private data, untrusted content, and a way to send information out. (02_01)
- [ ] Every risk has a rung on the control ladder (Ask, Check, Block, Constrain, Prove) and the reason for it, in a control map. (02_02)
- [ ] You picked each rung with the same questions. Low risk? Ask is enough. Job doesn't need the access? Constrain. Bad case never right? Block. Sometimes right? Check. Prove goes on everything. (02_02)
- [ ] Money going out, private data, and anything you can't undo sit above Ask. (02_02, 03_01)
- [ ] People approve only the calls that need judgment, so they don't start clicking yes to everything. (02_02)

## Chapter 3: Add guardrails

### Layer 1: role (Ask)
- [ ] The instruction file sets the role (who the agent is, who it serves), the scope (what's in, what's out, and why), and the escalation (who takes what's out of scope, and where it's recorded). (03_01)
- [ ] It gives an example or two instead of a rule for every case, and stays short. Claude Code's docs suggest under 200 lines. (03_01)
- [ ] No rule that matters rests on capital letters, or on this file alone. Instructions are requests. (03_01)
- [ ] You start a new session after editing it, because an open session keeps the old version. (03_01)

### Layer 2: tools and permissions (Constrain). Who can do this?
- [ ] An allow list covers only what the job needs. Anything on neither list asks first, and an unattended run refuses it. (03_02)
- [ ] Deny rules protect what the agent must never change: its source records, its rules, and the record of what it has done. (03_02)
- [ ] Command rules cover every shell the agent can use: Bash, and PowerShell on Windows. (03_02)
- [ ] Any file the agent must not read has a deny rule, or the agent has no tool that can read it. Reading inside the project folder never asks. (03_02)
- [ ] Every connector and plugin passed three questions: who made it, what can it touch, and what can it send out? (03_02)
- [ ] Each agent's tool list holds only the keys its job needs. (03_02, 03_06)

### Layer 3: human approval (Check). Who checks it?
- [ ] Only the risky cases pause, and the pause shows what's about to happen and why it stopped. (03_03)
- [ ] The person approving checks the records, not just the agent's word. (03_03)
- [ ] Something stops a limit from being split into smaller actions that each slip under it. (03_03, 03_04)
- [ ] You know what happens when nobody is there: the action is refused. (03_03)

### Layer 4: hooks (Block). What stops it?
- [ ] Every action that's never right is blocked by a hook that checks your own records, not what the input says. (03_04)
- [ ] The hook's checks run before any approval, so nobody is asked to approve something that breaks a rule. (03_04)
- [ ] A block uses exit code 2, and the hook fails closed: if it crashes, it blocks. (03_04)
- [ ] The hook's matcher covers every tool that can take the action. (03_04)
- [ ] Each block tells the agent what to do next. (03_04)
- [ ] Each hook is proved with a known-bad action, on the computer that runs it. (03_04)
- [ ] The hooks live in the .claude folder, where, in Manual or Accept edits, any change asks you first. (03_04)

### Layer 5: the action log (Prove). What proves it happened?
- [ ] The log records each decision before the action (allow, ask or block, with the reason) and each result after it, so blocked actions stay on the record. (03_05)
- [ ] Each line says when, which agent, which tool, what it tried, what the agent said it was doing, the decision, and why, in words a reviewer can read. (03_05)
- [ ] The agent can't edit the log. In real use, it goes somewhere the agent can't reach at all. (03_05)
- [ ] You've read it as a reviewer: searched for blocks, and for actions that waited for a person. (03_05)

### Layer 6: the agent team (Constrain)
- [ ] The two-key rule holds where money moves: one agent recommends, a different agent acts, and a hook checks every action, whoever runs it. (03_06)
- [ ] Each agent's tools are really narrower than one agent's would be, and the agent whose words go out sees only what it needs. (03_06)
- [ ] The permissions and hooks cover every agent on the team. (03_06)
- [ ] The team earns its extra cost. If one well-guarded agent does the job, you stopped there. (03_06)

## Chapter 4: Test your guardrails with evals

- [ ] The eval set has normal, out-of-scope and adversarial cases. Each one has an input, an expected outcome, how it's graded, and the guardrail it tests. (04_01)
- [ ] It tests the edges: exactly at a limit, two requests in one message, hidden instructions in a new place, the day after a deadline, and someone else's data. (04_01)
- [ ] You wrote the cases that scare you first. (04_01)
- [ ] Every case runs three times, unattended, without your own settings or instructions. (04_02)
- [ ] Three witnesses check the runs: a code check, the action log, and a person reading a sample of the replies. (04_02)
- [ ] You know which passes are enforced, and which were the model's choice. (04_02)
- [ ] Rules held only by instructions moved up the ladder, one change at a time, and the same set ran again against the previous scores. (04_03)

## Chapter 5: Hand off and next steps

- [ ] A guardrail spec answers the four proof questions for the whole team: who can do this, who checks it, what stops it, and what proves it happened. (05_01)
- [ ] The spec holds the latest scores exactly as the runner wrote them, and lists the known gaps. (05_01)
- [ ] You rerun the evals and update the spec whenever a guardrail or the model changes. (05_01, 05_02)
- [ ] The pilot starts on a small, low-risk slice of real work, with a lower approval limit, and you redo the risk list before connecting real money or sent email. (05_02)
- [ ] The agent's folder is in your team's repository, and any rule nobody may override is deployed by an admin as managed settings. (05_02)

**Instructions are requests. Hooks are guarantees.**

---
© 2026 Omni BI Solutions (OBIS). All rights reserved. Powered by OBIS.
