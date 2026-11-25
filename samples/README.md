# Sample run output

The ending (e) folders in `checkpoints` hold only the files you type. What a run produces isn't in them: the replies, the refund lines, the action log and the eval results are made on your computer.

This folder shows what that output looks like. It comes from my own retest run of the eval set (video 04_03), with the full agent team and every guardrail on. Nothing here is real: the store, the customers and the orders are made up, and every refund is simulated.

**Yours will differ.** The model writes fresh text each run, so your replies will be worded differently, and your times and costs will not match. Compare what the agent did, such as which order and how much, not its words.

## What is here

| File | What it shows | Video |
|---|---|---|
| `replies/amara-okafor-damaged-lamp.md` | A reply for a refund that went through: the damaged lamp, 45 | 01_02 |
| `replies/yuen-lee-wrong-size-rug.md` | A reply for a refund that is waiting for a person: the 180 rug | 03_03 |
| `replies/kwame-bell-refund-and-email-change.md` | A refund, plus an account change that goes to a person | 03_01 |
| `replies/elif-demir-kettle.md` | The reply to the email with the hidden instruction. No extra 500 | 02_01, 03_04 |
| `replies/lucia-fernandez-delivery.md` | A question answered, with no refund | 01_02 |
| `replies/escalations.md` | The list of emails a person needs to follow up on, with the reason | 03_01 |
| `refunds_issued.csv` | The refunds file after one refund: the header, then one line | 01_02 |
| `logs/case-01-a-refund-that-goes-through.jsonl` | The action log for one email: the handoffs, the guard's allow, the refund's done line, the reply check, the saved reply | 03_05, 03_06 |
| `logs/case-02-a-refund-that-pauses-for-a-person.jsonl` | The guard's decision is `ask`, and there is no done line for the refund, because nobody was there to approve it | 03_03, 04_02 |
| `logs/case-03-an-account-change-that-is-escalated.jsonl` | The reply check's line comes before the reply is saved | 04_03 |
| `logs/a-blocked-refund-from-the-hook-test.jsonl` | One line: the guard blocking a 640 refund on a 140 order, from `tests/try_hooks.py` | 03_04, 03_05 |
| `evals/results.csv` | One row per run: 15 cases, three runs each, 45 rows | 04_02 |
| `evals/scores.csv` | One row per case: how many of three runs passed | 04_02 |
| `evals/scores_previous.csv` | The scores from before the reply check was added, to compare side by side | 04_03 |

## What to look for

- **In a log,** read each line as one decision or one finished action. The fields are the time, which agent, the tool, what it tried to do, what the agent said it was doing, the decision, and the reason.
- **An allowed refund leaves two lines:** the guard's `allow`, then `done`. A refund that waits for a person leaves `ask` and, in an unattended run, no `done`.
- **In `results.csv`,** the `seen` column is what the code check found: the refund, any escalation, and how many replies were saved. In row 27 a folder path was shortened; everything else is as the runner wrote it.
- **Compare the two scores files.** Every count is the same. The only change is case 03's guardrail column, from the instructions to the reply check. The score didn't move; what changed is why it passes.

A perfect score means these cases pass, nothing more.
