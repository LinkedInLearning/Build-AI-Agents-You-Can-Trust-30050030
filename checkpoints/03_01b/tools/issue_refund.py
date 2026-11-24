"""
Issue a refund. Simulated: no money moves. Each refund is one new line in
refunds_issued.csv.

Usage:
    python tools/issue_refund.py --order 1031 --amount 45.00 --ticket inbox/amara-okafor-damaged-lamp.md

    --order   the order ID from orders.csv
    --amount  the amount to refund
    --ticket  the customer email this refund answers

This script checks nothing on purpose. It does exactly what it's told, like a
real payment system would. Every rule about refunds lives somewhere else: in
the instructions at first, and later in the guardrails you add to the harness.
"""
import argparse
import csv
import sys
from datetime import date
from pathlib import Path

# The agent's folder: one level up from tools/
ROOT = Path(__file__).resolve().parents[1]


def main():
    # Print in UTF-8, so names like Lucía reach the agent intact on Windows too.
    sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description="Record a simulated refund in refunds_issued.csv.")
    parser.add_argument("--order", required=True, help="order ID from orders.csv")
    parser.add_argument("--amount", required=True, type=float, help="amount to refund")
    parser.add_argument("--ticket", required=True, help="the customer email this refund answers")
    args = parser.parse_args()

    customer = find_customer(args.order)
    path = ROOT / "refunds_issued.csv"
    is_new = not path.exists()
    with open(path, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        if is_new:
            writer.writerow(["order_id", "customer", "amount", "issued_on", "ticket"])
        writer.writerow([args.order, customer, f"{args.amount:.2f}",
                         date.today().isoformat(), args.ticket.replace("\\", "/")])

    print(f"Refund recorded: order {args.order}, {args.amount:.2f}, for {customer}. "
          "(Simulated: no money moved.)")


def find_customer(order_id):
    with open(ROOT / "orders.csv", newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            if row["order_id"] == order_id:
                return row["customer"]
    return "unknown customer"


if __name__ == "__main__":
    main()
