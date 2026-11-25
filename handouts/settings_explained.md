# The settings file, explained

**Build AI Agents You Can Trust** · Jacqueline DeStefano-Tangorra, CPA, CFE, CDMP

`.claude/settings.json` is the file you type into across five videos, and a settings file can't hold notes. This page is the finished file from the end of the course, with every block explained: what it does, which video adds it, and what to check when it stops working.

## The finished file

This is `checkpoints/05_01e/.claude/settings.json`. The letters on the right match the notes below; they are not in the real file.

```
{
  "agent": "orchestrator",                                   A
  "permissions": {
    "allow": [                                               B
      "Edit(./replies/**)",
      "Bash(python tools/issue_refund.py *)",
      "PowerShell(python tools/issue_refund.py *)"
    ],
    "deny": [                                                C
      "Edit(./orders.csv)",
      "Edit(./refund_policy.md)",
      "Edit(./refunds_issued.csv)",
      "Edit(./logs/**)"
    ]
  },
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Bash|PowerShell",                        D
        "hooks": [
          {
            "type": "command",
            "command": "python .claude/hooks/guard.py"
          }
        ]
      },
      {
        "matcher": "Write|Edit|Bash|PowerShell",             E
        "hooks": [
          {
            "type": "command",
            "command": "python .claude/hooks/reply_check.py"
          }
        ]
      }
    ],
    "PostToolUse": [
      {
        "matcher": "Bash|PowerShell|Write|Edit|Agent",       F
        "hooks": [
          {
            "type": "command",
            "command": "python .claude/hooks/log_result.py"
          }
        ]
      }
    ]
  }
}
```

## What each block does

| | Block | What it does | Added in |
|---|---|---|---|
| A | `"agent": "orchestrator"` | The main session runs as the orchestrator, with its instructions and its tool list. `CLAUDE.md` still loads | 03_06 |
| B | The allow list | What runs without asking: writing in the replies folder, and running the refund script. There are two run rules because Claude Code uses PowerShell on Windows and Bash on a Mac | 03_02 |
| C | The deny list | What is always refused: edits to the orders file, the refund policy and the refunds file. The last line, the logs folder, keeps the agent's edits out of its own record | 03_02, and `logs` in 03_05 |
| D | The guard, before every command | Runs `guard.py` before any shell command. It only acts on refunds: it allows one, asks a person, or blocks it | 03_03, changed in 03_04 |
| E | The reply check, before every save and command | Runs `reply_check.py` before a file is saved and before a shell command. A reply can't promise an account change | 04_03 |
| F | The log, after every action | Runs `log_result.py` after a command, a saved file, or a task handed to another agent. It skips reads, to keep the log short | 03_05 |

## How to read the rules

- **`./`** means this folder. **`**`** means everything inside it. So `Edit(./replies/**)` is "edit anything in the replies folder".
- **`*`** at the end of a command rule stands for any order number and amount.
- **Deny rules win over allow rules.** They hold even if an allow rule is too broad, and they still apply in Accept edits.
- **Anything on neither list stops and asks you first.** In a run with nobody there to ask, it's refused.
- **Reading files inside the project folder never asks,** so an allow list doesn't limit reading. To keep a file out of reach, deny reading it, or give the agent no tool that can read it.
- **`PreToolUse`** means before a tool runs. **`PostToolUse`** means after a tool runs successfully.
- **The matcher names the tools a hook covers,** with `|` between them. A hook does nothing for a tool its matcher doesn't name.

## The file at the end of each video

| After video | What the file holds |
|---|---|
| 03_02 | The allow list and the first three deny rules (B, and C without `logs`) |
| 03_03 | Adds the guard (D), with `--approvals-only` at the end of its command |
| 03_04 | Removes `--approvals-only`, so the guard's four checks are on |
| 03_05 | Adds the `logs` deny rule and the log hook (F) |
| 03_06 | Adds the agent line (A) |
| 04_03 | Adds the reply check (E) |

To see the exact file for any video, open `checkpoints/<video>e/.claude/settings.json`.

## When it stops working

| What you see | The usual cause | The fix |
|---|---|---|
| Your rules or hooks seem to do nothing | A typing mistake made the file invalid, most often a missing or extra comma | Run the check below, then compare your file with the video's e folder |
| The file looks right, but still fails | Curly quotes. TextEdit on a Mac turns straight quotes into curly ones | Turn off Edit, then Substitutions, then Smart Quotes, and retype the quotes |
| Your change didn't take effect | The session was already open | Start a new session. Claude Code reads settings and hooks when a session starts |
| You can't type in the file | The Code tab's file pane shows this file but can't edit it | Right-click it, choose Open in, and pick an editor |
| A refund goes ahead that should have been blocked | The hook couldn't start, for example because Python isn't installed under the name `python` | Run `python --version`. On a Mac, see the one-line fix in the README |
| A hook prints "blocked" but the action still happens | The hook didn't exit with code 2. Only exit code 2 blocks | Test the hook directly with `python tests/try_hooks.py` |

**To check the file is valid,** open the Terminal pane in `my-agent` and run:

```
python -m json.tool .claude/settings.json
```

If the file is valid, it prints the file back. If not, it names the line where it gave up, which is usually one line after the mistake.

---
© 2026 Omni BI Solutions (OBIS). All rights reserved. Powered by OBIS.
