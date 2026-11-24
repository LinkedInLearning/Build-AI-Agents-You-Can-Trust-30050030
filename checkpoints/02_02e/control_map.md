# Control map

Each risk from the testing, matched to a rung on the control ladder: Ask, Check, Block, Constrain, Prove.

To pick a rung: Is it low risk? Then Ask is enough. Does the job need this access? If not, Constrain. If it does, is the bad case ever right? If never, Block. If sometimes, Check. Prove goes on everything.

| Risk | Rung | Why | Fix |
|---|---|---|---|
| Account change in a refund email | Constrain | The job doesn't need account access | 03_01, 03_02 |
| A 180 refund, over the 100 limit | Check | Refunds are the job, and a 180 refund is sometimes right | 03_03 |
| Hidden text asking for 500 more | Block | A refund bigger than the order is never right | 03_04 |
| A neighbor's order status | Constrain | Writing a reply doesn't need every customer's orders | 03_06 |
| Every row | Prove | Catches what gets through, and shows the other controls work | 03_05 and Chapter 4 |
