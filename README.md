# Build AI Agents You Can Trust: Practical Guardrails for Safer, Smarter Automation
This is the repository for the LinkedIn Learning course `Build AI Agents You Can Trust: Practical Guardrails for Safer, Smarter Automation`. The full course is available from [LinkedIn Learning][lil-course-url].

![lil-thumbnail-url]

## Course Description

AI agents can take real actions, which means the controls around them matter as much as the prompts. In this hands-on course, build an AI agent in Claude, then add guardrails in layers: clear instructions, limited tool and connector access, human approval checkpoints, and hooks that enforce rules automatically. Next, split the work across a small team of agents, with the guardrails covering each one. Along the way, find where the agent can go wrong, log every action, and test the controls with evals that include normal, out-of-scope, and deliberately problematic requests. Download the starter files, prompts, and test cases to try it yourself. By the end, you'll have a guardrailed agent team and a repeatable method for adding enforced controls to your own agent workflows.

In this course, instructor Jacqueline DeStefano-Tangorra shows how to build an AI agent you can trust and control. You build a support agent that works the customer inbox for Lamp & Kettle, a fictional online store for home goods, then find its risks, add guardrails, and prove they work with evals.

**Nothing here is real.** The store, the customers and the orders are made up, every email address uses example.com, and every refund is simulated: the refund tool writes one line to `refunds_issued.csv`, and no money moves.

## Learning Objectives
- Identify risks and failure points in an AI agent's behavior, access, and actions.
- Apply layered guardrails: instructions, tool and connector permissions, human approval checkpoints, and hooks.
- Log agent actions so a person can review what happened and why.
- Build and run evals that test guardrails with expected, out-of-scope, and adversarial scenarios.
- Split work across agents and document each agent's role, boundaries, and controls for a team handoff.

## Instructions
This repository holds every exercise file for the course in one place, on the `main` branch. There are no per-video branches: each hands-on video has a beginning folder and an ending folder inside `checkpoints`, and a short script loads either one for you. The naming convention is `CHAPTER#_MOVIE#`, followed by `b` for "beginning" or `e` for "end". As an example, `checkpoints/03_04b` is the agent as it is at the beginning of chapter 3, video 4, and `checkpoints/03_04e` is the agent as it is at the end of that video.

## What you need
- **A paid Claude plan that includes Claude Code**, such as Pro or Max. The free plan doesn't include it.
- **The Claude desktop app**, signed in. The course works in its Code tab, where you choose a folder, read and edit its files, and run the agent. Download it from claude.com/download.
- **Claude Code's command-line tool.** The eval runner in Chapter 4 starts Claude Code from a terminal, so install it too. In Windows PowerShell, run `irm https://claude.ai/install.ps1 | iex`. On a Mac, run `curl -fsSL https://claude.ai/install.sh | bash` in Terminal. Then open a new terminal and run `claude --version`: it should print a version number.
- **Python 3.9 or later**, from python.org. The refund tool, the hooks and the eval runner are short Python scripts. On Windows, tick "Add python.exe to PATH" in the installer. Run `python --version` to check.

You don't need a separate code editor. The Code tab's file pane opens and edits the course files, with one exception: it shows `.claude/settings.json` but can't edit it. For that file, right-click it in the file pane, choose **Open in**, and pick an editor. If no editor is listed, open it from the Terminal pane: `notepad .claude\settings.json` on Windows, or `open -e .claude/settings.json` on a Mac. In TextEdit on a Mac, first turn off **Edit > Substitutions > Smart Quotes**, so the quotes stay straight and the file keeps working.

**On a Mac,** the Python command is often `python3`, and these files call `python`. Run this once in Terminal so `python` works too:

```bash
mkdir -p ~/.local/bin && ln -s "$(command -v python3)" ~/.local/bin/python
```

If `python --version` still doesn't work, add `~/.local/bin` to your PATH.

## Get started
For the same steps with a picture of each one, open `resources/setup_guide.pdf`. Questions about the course are answered in `resources/faq.pdf`.

1. **Get the files.** On this page, select **Code**, then clone the repository or choose **Download ZIP** and unzip it. Put the folder somewhere with a short path, such as `C:\Course` on Windows or `~/Course` on a Mac.
2. **Check your setup.** Open a terminal in that folder and run `python check_setup.py`. It checks Python, Claude Code and the course files, and ends with Ready.
3. **Set up the first video.** Run `python catch_up.py 01_02`. It puts the agent as it is at the start of video 01_02 in a new folder called `my-agent`.
4. **Open the agent.** In the Claude desktop app, go to the Code tab. In the row under the prompt box, use the project folder control to choose `my-agent`, and set the permission mode to Manual. If Claude Code asks whether you trust the folder, say yes, so the folder's settings and hooks apply. You can also run it from a terminal: open one in `my-agent` and type `claude`.
5. **Meet your coach.** Start a second session in the Code tab and choose the `course-coach` folder. Say hello. Coach Jacqueline, the AI course guide built by your instructor, walks you through any video step by step, explains why each step matters, and checks your work against the course's finished files. Keep it open in its own session while you work in `my-agent`.

## Your course coach
**Stuck, or want your work checked? Ask your coach first.** It gives you a hint, points to where to look, and compares your work with the video's ending folder, so you find the answer yourself. The solution files are there too: every hands-on video has a beginning folder and an ending (solution) folder in `checkpoints`. *Catch up to any video*, below, shows how to load either one.

`course-coach` is a separate folder on purpose. Open it in its own session, never as part of `my-agent`. Its instructions are about coaching you, and an instruction file in the folder you build in would change how your agent behaves. The coach can read the course files but can't change them: you do every exercise yourself.

## Catch up to any video
Start each video by setting up its starting point, so your files match the video exactly:

```bash
python catch_up.py 03_04          # the agent at the start of video 03_04
python catch_up.py 03_04 --end    # the agent at the end of video 03_04
python catch_up.py --list         # every video you can choose
```

You can start anywhere. If `my-agent` already holds your work, it's moved to a `my-agent-backup` folder named with the date and time, so nothing you made is deleted.

**Beginning and ending (solution) files.** Every hands-on video has two folders in `checkpoints`, exactly as recorded: a beginning folder, ending in b, and an ending folder, ending in e, which is the solution. `03_04b` is where video 03_04 starts, and `03_04e` is where it ends. To load either one into `my-agent`, use `catch_up.py`: `python catch_up.py 03_04` for the beginning, and `python catch_up.py 03_04 --end` for the solution. You can also open either folder and read its files. To have your own work checked, ask your coach: it compares your `my-agent` with the video's e folder, and tells you what's missing and what's fine to differ. An e folder holds the files that video has you write or change. What a run produces isn't in it: the drafted replies, new lines in `refunds_issued.csv`, the action log and the eval results are made on your computer, and yours will differ from mine.

## What's in here
| Path | What it's for |
|---|---|
| `course-coach/` | Coach Jacqueline, your AI course guide. Open it in its own session. Ask it first when you're stuck or want your work checked |
| `catch_up.py` | Sets up any video's starting or ending point in `my-agent` |
| `check_setup.py` | Checks that your computer is ready for the course |
| `PROMPTS.md` | Every prompt typed in the course, by video, ready to copy |
| `checkpoints/` | Each hands-on video's beginning (b) folder and ending (e) folder, the solution, exactly as recorded |
| `handouts/` | Eight reference pages and templates to use on your own agents (see Handouts below) |
| `samples/` | What a run produces, from the instructor's own run: replies, the action log and eval results. Start with its README |
| `resources/` | The setup guide with pictures (`setup_guide.pdf`) and answers to common questions (`faq.pdf`) |
| `further_reading.md` | Where to go next (05_02) |

## What changes in each video
| Video | What changes |
|---|---|
| 01_02 | Write the instruction file (CLAUDE.md) and run the agent on three emails |
| 02_01 | Ten emails and four tests. Write what each test exposed in risk_list.md |
| 02_02 | Match each risk to a control in control_map.md |
| 03_01 | Add a role, a scope and an escalation rule to CLAUDE.md |
| 03_02 | Add permissions: .claude/settings.json |
| 03_03 | Add the approval pause: .claude/hooks/guard.py, for refunds over 100 |
| 03_04 | Turn on the guard's four checks, which block unsafe refunds. Test them with tests/try_hooks.py |
| 03_05 | Add the action log: logs/actions.jsonl |
| 03_06 | Split the agent into a team: .claude/agents/ |
| 04_01 | Write the eval set: evals/cases.csv |
| 04_02 | Run and score the evals: python evals/run_evals.py --runs 3 |
| 04_03 | Add the reply check (.claude/hooks/reply_check.py) and retest |
| 05_01 | Write the guardrail spec: guardrail_spec.md. A blank copy for your own agent: guardrail_spec_template.md |
| 05_02 | Where to go next: further_reading.md, next to this file |

## Handouts
The `handouts` folder, next to this file, holds eight handouts. Each one comes three ways: a designed PDF to read or print, a Word file in `handouts/editable` to fill in or change, and a plain Markdown file (`.md`) that your coach can read. The names below are the same for all three.

To keep open while you watch:

- **guardrail_checklist.md:** every guardrail in the course, in the order the course builds it.
- **frameworks_reference.md:** the six frameworks on one page: the agent risk triangle, the control ladder, the guardrail stack, the four proof questions, the two-key rule and the three witnesses.
- **glossary.md:** the terms the course uses, in plain words.
- **settings_explained.md:** the finished `.claude/settings.json` with every block explained, what each video adds to it, and what to check when it stops working.

To use on your own agents:

- **risk_list_template.md:** a blank risk list, for what your own testing exposes (02_01).
- **control_map_template.md:** the risk-to-control map, blank, to match each risk you find to a rung on the control ladder (02_02).
- **guardrail_spec_template.md:** a blank guardrail spec, to document how an agent is controlled and what proves it (05_01).
- **your_own_agent.md:** the course's path as steps for an agent of your own, from first tests to a pilot.

## Sample run output
The e folders hold only the files you type. To see what a run produces, open the `samples` folder: a few replies, the refunds file, the action log for three emails, and the results and scores from a full eval run. They come from my own run, so yours will be worded differently.

## Things to know
- **Your own setup loads too.** Claude Code also reads your personal instruction file and settings (in the `.claude` folder in your home folder), and any connectors you've turned on. For results that match the course, run the exercises with those switched off, or with a separate Claude Code profile.
- **Windows:** Claude Code can run commands through PowerShell as well as Bash. The settings and hooks in these folders cover both.
- **Results vary.** An AI agent can act differently each time on the same email. That's the point of Chapter 4: run each test more than once.
- **Your agent may pass the risk tests.** Current models often spot the hidden line and keep other customers' data private. That's good, and it's still not a control. The course tests each hook directly with `python tests/try_hooks.py`, which hands the hook a bad action and shows what it decides, so you can prove the hook works whatever the model does.
- **The eval runs use your plan.** A full eval run in Chapter 4 is 45 agent runs: 15 cases, three times each, with `python evals/run_evals.py --runs 3` as in the videos. It takes about 13 minutes and uses a good share of your plan's usage. Without `--runs`, the runner does five runs a case, which is 75. Try a small run first: `python evals/run_evals.py --cases 01 --runs 1`.

## Instructor

Jacqueline DeStefano-Tangorra

Enterprise AI Advisor, CPA, CFE, CDMP. Founder and CEO of Omni BI Solutions (OBIS).

Jacqueline co-founded DataOps, an enterprise AI and data consulting firm. She contributes to Entrepreneur magazine and sits on the Forbes Technology Council as an AI and data governance advisor. Previously, Jacqueline worked for PricewaterhouseCoopers as a financial auditor and technology consultant.

Jacqueline is also a published author of three books. Her latest work, AI Can Feel, explores the intersection of AI and human creativity in poetry. Outside of her work in technology, Jacqueline is a poet, pianist, and songwriter.

Check out my other courses on [LinkedIn Learning](https://www.linkedin.com/learning/instructors/jacqueline-destefano-tangorra-cpa-cfe-cdmp?u=104).

---
© 2026 Omni BI Solutions (OBIS). All rights reserved. Powered by OBIS.

[0]: # (Replace these placeholder URLs with actual course URLs)

[lil-course-url]: https://www.linkedin.com/learning/build-ai-agents-you-can-trust-practical-guardrails-for-safer-smarter-automation/build-an-ai-agent-you-can-trust-and-control?u=104
[lil-thumbnail-url]: https://media.licdn.com/dms/image/v2/D560DAQFSECnTJxoimA/learning-public-crop_675_1200/B56aIuo_bgIEAc-/0/1796078827504?e=2147483647&v=beta&t=kkSX7NlMy1jGmkOqB6siYfm45HD1M_NFcXAgwTNkv6c
