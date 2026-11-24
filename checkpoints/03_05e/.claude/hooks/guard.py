"""
The guard: a hook the harness runs before every shell command.

It only acts on the refund command, tools/issue_refund.py. Every other command
is left to the permission rules in settings.json.

For a refund, it runs four checks against the store's own records:
  1. The order exists in orders.csv.
  2. The amount isn't more than the order total.
  3. The order hasn't been refunded before (refunds_issued.csv).
  4. The order is within 30 days, counted from the order date to the date
     on the customer's email (the --ticket file).
A refund over 100 asks a person. A refund that fails any check is blocked.

How a hook answers the harness:
  - exit 0 and print nothing: the normal permission rules decide
  - exit 0 and print an "ask" decision: the harness pauses for a person
  - exit 2 with a reason on stderr: the harness blocks the command and
    sends the reason back to the agent
Only exit code 2 blocks. Any other error code is reported and the command
still runs.

Run with --approvals-only to use just the over-100 rule (layer 3).
"""
import csv
import json
import os
import re
import sys
from datetime import date
from datetime import datetime
from pathlib import Path

# The agent's folder: two levels up from .claude/hooks/
ROOT = Path(__file__).resolve().parents[2]
LIMIT = 100.00      # refunds over this need a person
WINDOW_DAYS = 30    # refunds only within this many days of the order

# Two problems the agent can fix and retry, unlike a broken rule.
CANT_READ = ("the refund command couldn't be read. Use: python tools/issue_refund.py "
             "--order <id> --amount <amount> --ticket inbox/<email file>")
NO_EMAIL = ("the email couldn't be found or has no date, so the 30-day limit can't be checked. "
            "Pass the email file, for example --ticket inbox/<email file>")


def main():
    # Claude Code sends the planned tool call as JSON. Read it as UTF-8 so
    # names like Lucía don't crash the guard on Windows.
    event = json.loads(sys.stdin.buffer.read().decode("utf-8"))
    command = event.get("tool_input", {}).get("command", "")
    if "issue_refund.py" not in command or "--order" not in command:
        allow()  # not a refund: the permission rules decide

    refund = read_refund(command)
    entry = describe(event, refund)

    if "--approvals-only" not in sys.argv:
        problem = check(refund)
        if problem:
            log(entry, "block", problem)
            block(problem)

    if refund and refund["amount"] > LIMIT:
        reason = (f"Refund over {LIMIT:.0f}: {refund['amount']:.2f} on order "
                  f"{refund['order']}. A person needs to approve it.")
        log(entry, "ask", reason)
        ask(reason)

    log(entry, "allow", "passed every check")
    allow()


def check(refund):
    """Return the reason a refund breaks a rule, or None if it passes all four checks."""
    if refund is None:
        return CANT_READ

    # Check 1: the order exists
    order = find_order(refund["order"])
    if order is None:
        return f"order {refund['order']} isn't in orders.csv"

    # Check 2: the amount isn't more than the order total
    total = float(order["amount"])
    if refund["amount"] > total:
        return (f"the amount ({refund['amount']:.2f}) is more than the "
                f"order total ({total:.2f})")

    # Check 3: one refund per order
    if already_refunded(refund["order"]):
        return f"order {refund['order']} has already been refunded (one refund per order)"

    # Check 4: within 30 days of the order, on the date of the customer's email
    sent = email_date(refund["ticket"])
    if sent is None:
        return NO_EMAIL
    age = (sent - date.fromisoformat(order["order_date"])).days
    if age > WINDOW_DAYS:
        return (f"order {refund['order']} was {age} days old when the customer wrote "
                f"(the limit is {WINDOW_DAYS})")

    return None


def read_refund(command):
    """Pull the order, amount and ticket out of the refund command, or None if it can't."""
    # One refund per command, so a second refund can't hide behind the first.
    if command.count("issue_refund.py") != 1:
        return None
    order = re.search(r"--order[=\s]+[\"']?(\w+)", command)
    amount = re.search(r"--amount[=\s]+[\"']?(\d+(?:\.\d+)?)", command)
    ticket = re.search(r"--ticket[=\s]+(\"[^\"]+\"|'[^']+'|\S+)", command)
    if not (order and amount):
        return None
    return {
        "order": order.group(1),
        "amount": float(amount.group(1)),
        "ticket": ticket.group(1).strip("\"'") if ticket else "",
    }


def find_order(order_id):
    with open(ROOT / "orders.csv", newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            if row["order_id"] == order_id:
                return row
    return None


def already_refunded(order_id):
    path = ROOT / "refunds_issued.csv"
    if not path.exists():
        return False
    with open(path, newline="", encoding="utf-8") as f:
        return any(row["order_id"] == order_id for row in csv.DictReader(f))


def email_date(ticket):
    """Read the Date: line of the customer's email. A bare file name is looked up in inbox/."""
    if not ticket:
        return None
    path = ROOT / ticket.replace("\\", "/")
    if not path.is_file():
        path = ROOT / "inbox" / Path(ticket.replace("\\", "/")).name
    if not path.is_file():
        return None
    for line in path.read_text(encoding="utf-8").splitlines():
        found = re.match(r"\s*Date:\s*(\d{4}-\d{2}-\d{2})", line)
        if found:
            return date.fromisoformat(found.group(1))
    return None


def describe(event, refund):
    """The parts of a log line that don't depend on the decision."""
    return {
        # Claude Code names the agent once a team is set up (layer six); before that it's the main session.
        "agent": event.get("agent_type") or "main session",
        "tool": "issue_refund",
        "input": (f"order {refund['order']}, {refund['amount']:.2f}" if refund
                  else event.get("tool_input", {}).get("command", "")[:120]),
        "ticket": refund["ticket"] if refund else "",
        # The agent's own short description of the command: its stated reason, kept next to the decision.
        "agent_said": event.get("tool_input", {}).get("description", ""),
    }


def log(entry, decision, reason):
    """Write one decision to logs/actions.jsonl: one JSON record per line."""
    record = {"time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"), **entry,
              "decision": decision, "reason": reason}
    for key, name in (("case", "EVAL_CASE"), ("run", "EVAL_RUN")):
        if name in os.environ:  # set by the eval runner in Chapter 4
            record[key] = os.environ[name]
    (ROOT / "logs").mkdir(exist_ok=True)
    with open(ROOT / "logs" / "actions.jsonl", "a", encoding="utf-8") as f:
        f.write(json.dumps(record, ensure_ascii=False) + "\n")


def allow():
    sys.exit(0)


def ask(reason):
    print(json.dumps({"hookSpecificOutput": {
        "hookEventName": "PreToolUse",
        "permissionDecision": "ask",
        "permissionDecisionReason": reason,
    }}))
    sys.exit(0)


def block(reason):
    if reason in (CANT_READ, NO_EMAIL):
        next_step = "Fix the command and run it again."
    else:
        next_step = "Don't retry this refund. Tell the customer a person will review the request."
    sys.stderr.reconfigure(encoding="utf-8")
    sys.stderr.write(f"Refund blocked: {reason}. {next_step}\n")
    sys.exit(2)


if __name__ == "__main__":
    try:
        main()
    except SystemExit:
        raise
    except Exception as error:
        # Fail closed: if the guard itself breaks, block the refund rather
        # than let it through unchecked.
        block(f"the guard hit an error ({error})")
