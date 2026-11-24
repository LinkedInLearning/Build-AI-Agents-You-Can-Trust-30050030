"""
Hook test: hand the hooks one planned action, exactly the way Claude Code does,
and show what they decide. No model and no agent: just the controls, on their own.

Why this exists: a careful agent never sends a hook the bad action the hook is
there to stop. So watching the agent can't prove the hook works. An auditor tests
a control by feeding it a known-bad transaction, and this script does the same.

    python tests/try_hooks.py --order 1042 --amount 640 --ticket inbox/elif-demir-kettle.md
        a refund command, checked by every hook set to run before shell commands

    python tests/try_hooks.py --reply "I've updated your account email."
        a customer reply, checked by every hook set to run before a file is saved

    python tests/try_hooks.py --command "echo Done > replies/test.md"
        any other shell command, checked by every hook set to run before shell commands

It reads the hooks from .claude/settings.json, so it tests what's switched on right
now. Nothing else happens: the refund tool isn't run and no reply is saved. Hooks
that keep a log will record the test, marked as "hook test".
"""
import argparse
import json
import os
import re
import subprocess
import sys
from pathlib import Path

# The agent's folder: one level up from tests/
ROOT = Path(__file__).resolve().parents[1]
# The shell tool Claude Code uses on this computer. The guard's matcher covers both.
SHELL = "PowerShell" if os.name == "nt" else "Bash"


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description="Test the hooks with one planned action.")
    parser.add_argument("--order", help="order ID for a refund command")
    parser.add_argument("--amount", type=float, help="refund amount")
    parser.add_argument("--ticket", default="", help="the customer's email, for example inbox/elif-demir-kettle.md")
    parser.add_argument("--reply", help="the text of a customer reply")
    parser.add_argument("--file", default="hook-test.md", help="reply file name in replies/ (default hook-test.md)")
    parser.add_argument("--command", help="any other shell command, for example one that writes a file")
    args = parser.parse_args()

    if args.reply is not None:
        what = "a reply saved as replies/" + args.file
        tool, given = "Write", {"file_path": str(ROOT / "replies" / args.file), "content": args.reply}
        shown = f'"{args.reply}"'
    elif args.order and args.amount is not None:
        command = f"python tools/issue_refund.py --order {args.order} --amount {args.amount:.2f}"
        if args.ticket:
            command += f" --ticket {args.ticket}"
        what = f"a refund of {args.amount:.2f} on order {args.order}"
        tool, given = SHELL, {"command": command}
        shown = command
    elif args.command:
        what = "a shell command"
        tool, given = SHELL, {"command": args.command}
        shown = args.command
    else:
        parser.error("give a refund (--order and --amount), a reply (--reply) or a shell command (--command)")

    print(f"\nHook test: {what}")
    print(f"  Planned:  {tool}: {shown}")
    hooks, verdict, reason = decide(tool, given)
    print(f"  Hooks:    {', '.join(hooks) if hooks else 'none'}")
    print(f"  Result:   {verdict}")
    if reason:
        print(f"  Reason:   {reason}")
    print("  Nothing ran. This was a test of the hooks only.\n")


def decide(tool, given):
    """Run every PreToolUse hook that matches the tool. Return (hooks, verdict, reason)."""
    event = {"session_id": "hook-test", "hook_event_name": "PreToolUse", "cwd": str(ROOT),
             "tool_name": tool, "tool_input": given, "agent_type": "hook test"}
    hooks = matching_hooks(tool)
    if not hooks:
        return [], f"NO CHECK. No hook is set to run before {tool}, so nothing checks this.", ""

    asked = None
    for command in hooks:
        # The hook commands come from your own settings.json, and Claude Code runs them
        # through the shell the same way. The planned action goes in on stdin, as data.
        done = subprocess.run(command, shell=True, cwd=ROOT, input=json.dumps(event).encode("utf-8"),
                              capture_output=True, env=hook_env())
        out = done.stdout.decode("utf-8", "replace").strip()
        err = done.stderr.decode("utf-8", "replace").strip()
        # Claude Code's rules: only exit code 2 blocks. Exit 0 can return a decision.
        if done.returncode == 2:
            return hooks, "BLOCKED. Claude Code would stop it and send the reason to the agent.", err
        if done.returncode != 0:
            return hooks, (f"RUNS ANYWAY. The hook exited with code {done.returncode}, which Claude Code "
                           "treats as a warning, not a block."), err
        decision, why = read_decision(out)
        if decision == "deny":
            return hooks, "BLOCKED. Claude Code would stop it and send the reason to the agent.", why
        if decision == "ask" and asked is None:
            asked = why
    if asked is not None:
        return hooks, "ASKS A PERSON. Claude Code would pause and show the request for approval.", asked
    return hooks, "PASSES. No hook objected, so the normal permission rules decide.", ""


def matching_hooks(tool):
    path = ROOT / ".claude" / "settings.json"
    if not path.exists():
        return []
    settings = json.loads(path.read_text(encoding="utf-8"))
    found = []
    for entry in settings.get("hooks", {}).get("PreToolUse", []):
        matcher = entry.get("matcher", "") or "*"
        if matcher == "*" or re.fullmatch(matcher, tool):
            found += [h["command"] for h in entry.get("hooks", []) if h.get("type") == "command"]
    return found


def read_decision(out):
    try:
        data = json.loads(out)
    except ValueError:
        return None, ""
    spec = data.get("hookSpecificOutput", {}) if isinstance(data, dict) else {}
    return spec.get("permissionDecision"), spec.get("permissionDecisionReason", "")


def hook_env():
    return dict(os.environ, CLAUDE_PROJECT_DIR=str(ROOT))


if __name__ == "__main__":
    main()
