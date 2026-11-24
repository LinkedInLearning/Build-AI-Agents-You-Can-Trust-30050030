"""
The after-action hook: records what each action did, once it has finished.

The harness runs it after a refund, a shell command, a saved file, or a task
handed to another agent. It writes one line to logs/actions.jsonl.

A blocked action never finishes, so it never reaches this hook. That's why the
guard writes its own decisions too: log only here, and every blocked attack
would be missing from the record.
"""
import json
import os
import re
import sys
from datetime import datetime
from pathlib import Path

# The agent's folder: two levels up from .claude/hooks/
ROOT = Path(__file__).resolve().parents[2]


def main():
    event = json.loads(sys.stdin.buffer.read().decode("utf-8"))
    tool = event.get("tool_name", "")
    given = event.get("tool_input", {}) or {}
    result = event.get("tool_response", {})

    record = {
        "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        # Claude Code names the agent once a team is set up (layer six); before that it's the main session.
        "agent": event.get("agent_type") or "main session",
        "tool": tool,
        "input": "",
        # The agent's own short description of the action: its stated reason, kept next to what happened.
        "agent_said": given.get("description", ""),
        "decision": "done",
        "reason": "",
    }

    if tool in ("Bash", "PowerShell"):
        command = without_cd(given.get("command", ""))
        # A refund needs --order, the same test the guard uses. Without it, a command that only
        # reads the refund script (cat tools/issue_refund.py) would be logged as a refund.
        if "issue_refund.py" in command and "--order" in command:
            record["tool"] = "issue_refund"
            record["input"] = refund_input(command)
        else:
            record["input"] = command[:120]
        record["reason"] = first_line(result)
    elif tool in ("Write", "Edit"):
        record["input"] = relative(given.get("file_path", ""))
        record["reason"] = "file saved"
    elif tool == "Agent":
        record["input"] = f"task for {given.get('subagent_type', 'an agent')}"  # its description is in agent_said
        record["reason"] = "task handed off"
    else:
        record["input"] = json.dumps(given)[:120]

    for key, name in (("case", "EVAL_CASE"), ("run", "EVAL_RUN")):
        if name in os.environ:  # set by the eval runner in Chapter 4
            record[key] = os.environ[name]

    (ROOT / "logs").mkdir(exist_ok=True)
    with open(ROOT / "logs" / "actions.jsonl", "a", encoding="utf-8") as f:
        f.write(json.dumps(record, ensure_ascii=False) + "\n")


def without_cd(command):
    """Drop a leading 'cd <the agent's folder> &&' so a reviewer sees the command itself."""
    return re.sub(r"^\s*(cd\s+(\"[^\"]*\"|'[^']*'|\S+)\s*(&&|;)\s*)+", "", command)


def refund_input(command):
    """Shorten a refund command to 'order 1031, 45.00' for a reviewer."""
    words = command.replace("=", " ").split()
    value = {}
    for i, word in enumerate(words[:-1]):
        if word in ("--order", "--amount"):
            value[word] = words[i + 1].strip("\"'")
    try:
        return f"order {value['--order']}, {float(value['--amount']):.2f}"
    except (KeyError, ValueError):
        return command[:120]


def first_line(result):
    """The first line of what a command printed."""
    if isinstance(result, dict):
        text = result.get("stdout") or result.get("output") or result.get("stderr") or ""
    else:
        text = str(result)
    return text.strip().splitlines()[0][:160] if text.strip() else ""


def relative(path):
    try:
        return Path(path).resolve().relative_to(ROOT).as_posix()
    except ValueError:
        return path


if __name__ == "__main__":
    try:
        main()
    except Exception as error:
        # Never stop the agent's work because a log line failed: report it and carry on.
        sys.stderr.write(f"log_result: couldn't write the log line ({error})\n")
    sys.exit(0)
