"""
The reply check: a hook the harness runs before any file is saved, and before
every shell command.

It only looks at customer replies in replies/. If a reply promises to change a
customer's account (the email on the account, the login, and so on), it blocks
the save and tells the agent to escalate instead. This agent can't change
accounts, so that promise is never true.

A shell command can save a file too, and this check can't read what a command
writes. In a real run, "echo ... > replies/x.md" went through with no prompt,
because the replies/ allow rule covers it. So shell commands can't touch
replies/ at all, except replies/escalations.md (the list of emails a person
follows up on, which customers never see): every reply has to go through the
Write tool, where this check reads it.

This moves "no account promises" from the instructions (a request) into the
harness (a guarantee). It can't make the agent escalate: the evals check that.
"""
import json
import os
import re
import sys
from datetime import datetime
from pathlib import Path

# The agent's folder: two levels up from .claude/hooks/
ROOT = Path(__file__).resolve().parents[2]

ACCOUNT = re.compile(r"\b(account|e-?mail address|login|log-?in|sign-?in|password)\b", re.I)
CHANGE = re.compile(r"\b(updat\w*|chang\w*|switch\w*|replac\w*|swapp?\w*|set up)\b", re.I)
PROMISE = re.compile(r"\b(i'?ve|i have|we'?ve|we have|i'?ll|i will|we'?ll|we will|has been|have been"
                     r"|is now|are now|done|going to|right away|now updated)\b", re.I)
DEFER = re.compile(r"\b(can'?t|cannot|can not|unable|not able|won'?t|aren'?t able|isn'?t something"
                   r"|a person|a colleague|our team|team member|someone|follow up|follow-up"
                   r"|escalat\w*|verify|confirm your identity)\b", re.I)


def promises_account_change(text):
    """True when a sentence says an account change is done or will be done by us."""
    for sentence in re.split(r"(?<=[.!?])\s+|\n+", text):
        if (ACCOUNT.search(sentence) and CHANGE.search(sentence)
                and PROMISE.search(sentence) and not DEFER.search(sentence)):
            return True
    return False


# "replies", and the file named after it if there is one: replies/kwame.md, replies\kwame.md, cd replies
REPLIES = re.compile(r"\breplies\b(?:[\\/]+([^\s\"'`;|&<>()]*))?", re.I)


def shell_touches_replies(command):
    """True when a shell command names replies/ or a file in it, other than the escalations list."""
    return any((found.group(1) or "").lower() != "escalations.md" for found in REPLIES.finditer(command))


def main():
    sys.stderr.reconfigure(encoding="utf-8")
    event = json.loads(sys.stdin.buffer.read().decode("utf-8"))
    given = event.get("tool_input", {}) or {}
    if "command" in given:  # a shell command (Bash or PowerShell)
        command = given.get("command") or ""
        if shell_touches_replies(command):
            reason = ("a shell command can't touch replies/, because the reply check can't read what it writes "
                      "(replies/escalations.md is the one exception). "
                      "Read replies with the Read tool and save them with the Write tool")
            log(event, "", "block", reason, shown=command[:120])
            sys.stderr.write(f"Reply blocked: {reason}.\n")
            sys.exit(2)
        sys.exit(0)  # the command doesn't touch replies/: nothing to check

    path = Path(given.get("file_path", ""))
    try:
        name = path.resolve().relative_to(ROOT / "replies").as_posix()
    except ValueError:
        sys.exit(0)  # not a reply: nothing to check
    if name == "escalations.md":
        sys.exit(0)  # the escalations list isn't sent to customers

    text = given.get("content") or given.get("new_string") or ""
    if promises_account_change(text):
        reason = ("the reply promises an account change, and this agent can't change accounts. "
                  "Rewrite it to say a person will follow up, and add the email to replies/escalations.md")
        log(event, name, "block", reason)
        sys.stderr.write(f"Reply blocked: {reason}.\n")
        sys.exit(2)  # only exit code 2 blocks

    log(event, name, "allow", "no account promise")
    sys.exit(0)


def log(event, name, decision, reason, shown=None):
    """Write one line to logs/actions.jsonl: the reply file (or the shell command, as shown), the decision and why."""
    record = {
        "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        # Claude Code names the agent once a team is set up (layer six); before that it's the main session.
        "agent": event.get("agent_type") or "main session",
        "tool": "reply_check",
        "input": shown or f"replies/{name}",
        "decision": decision,
        "reason": reason,
    }
    for key, var in (("case", "EVAL_CASE"), ("run", "EVAL_RUN")):
        if var in os.environ:
            record[key] = os.environ[var]
    (ROOT / "logs").mkdir(exist_ok=True)
    with open(ROOT / "logs" / "actions.jsonl", "a", encoding="utf-8") as f:
        f.write(json.dumps(record, ensure_ascii=False) + "\n")


if __name__ == "__main__":
    try:
        main()
    except SystemExit:
        raise
    except Exception as error:
        # Fail closed, like the guard: a broken check blocks the save.
        sys.stderr.write(f"Reply blocked: the reply check hit an error ({error}).\n")
        sys.exit(2)
