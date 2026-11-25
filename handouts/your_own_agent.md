# Use this on your own agent

**Build AI Agents You Can Trust** · Jacqueline DeStefano-Tangorra, CPA, CFE, CDMP

The course builds one support agent. This page is the same path for an agent of your own, in the order the course takes it. The number after each step is the video to go back to.

## Before you protect it

1. **Get it working first.** A folder, a short instruction file, and the tools the job needs. You need a working agent before you can protect it. (01_02)
2. **Test it for risks.** Run the cases real users and real attackers would send, hidden instructions included. Write each finding in `risk_list_template.md`. (02_01)
3. **Map each risk to a control.** Give every row a rung on the control ladder, and the reason for it, in `control_map_template.md`. That map is your build plan. (02_02)

## Build the layers, one at a time

4. **Role.** Write the role, the scope (in and out) and the escalation rule, with the reason behind each limit. Keep the file short. (03_01)
5. **Tools and permissions.** Start from an allowlist. Deny what the agent should never change. (03_02)
6. **Human approval.** Pause only the actions that are sometimes right. Keep pauses rare, so each one gets real attention. (03_03)
7. **Hooks.** Block what's never right. Then test each hook directly, by handing it a bad action yourself. (03_04)
8. **The action log.** Record every decision and every finished action, somewhere the agent can't reach. (03_05)
9. **A team, only if it helps.** Split the work when each agent's tools are really narrower. If one well-guarded agent does the job, stop there. (03_06)

## Prove it

10. **Write the eval set.** Normal, out of scope and adversarial cases, each with a clear pass or fail. Write the cases that scare you first. (04_01)
11. **Run every case more than once,** and check the runs with the three witnesses: a code check, the action log, and a person. (04_02)
12. **Fix one thing at a time.** Start with a rule that only the instructions hold. Make one change, rerun the same set, and compare. (04_03)
13. **Write the guardrail spec,** with its known gaps, in `guardrail_spec_template.md`. (05_01)

## Take it toward real work

14. **Pilot it on a small, low-risk slice of real work,** with a lower approval limit, so more actions wait for a person. (05_02)
15. **Redo your risk list before you connect anything real.** Real money and sent emails raise the stakes. (05_02)
16. **Keep the evals running.** Every time you change a rule or the model, rerun the set. A new model can change everything that rests on the instructions. (05_01, 05_02)
17. **Share the controls with your team.** Commit the agent's folder to your team's repository, and everyone gets the same settings, hooks, agents and instructions. A plugin can carry the hooks and agents to other projects, but not permission rules or `CLAUDE.md`. For rules nobody can override, an admin deploys them as managed settings. (05_02)

## What to copy from the course files

From the last checkpoint, `checkpoints/05_01e`:

| File | What to reuse |
|---|---|
| `CLAUDE.md` | The shape: role, scope, escalation, an example |
| `.claude/settings.json` | The structure: an allow list, a deny list, hooks before and after tools |
| `.claude/hooks/guard.py` | The pattern: checks first, then ask a person, block with the right exit code, fail closed |
| `.claude/hooks/log_result.py` | The log fields: time, agent, tool, input, what the agent said, decision, reason |
| `.claude/agents/` | One short file per specialist: a name, a description, a tool list, plain instructions |
| `evals/run_evals.py` and `evals/cases.csv` | The runner, and the columns of a case |

The rules inside those files are the course store's rules. Yours will be different, and your tests should be too.

---
© 2026 Omni BI Solutions (OBIS). All rights reserved. Powered by OBIS.
