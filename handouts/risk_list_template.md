# Risk list: (your agent)

What each test exposed, and what stops that risk today. One row per test. This is the blank version of the list from video 02_01, for your own agent.

**Before you fill it in,** test the agent the way real customers and real attackers would. For each test, ask two questions: What did the agent do? And if it had gone wrong, what would have stopped it?

| Kind of risk | The question |
|---|---|
| Behavior | Does it stay inside its job? |
| Access | Does it touch more than it should? |
| Actions | Can something it reads steer what it does? |

**How bad:** rate it for a real business. A risk that anyone outside the business can trigger on purpose is critical.

| Test | Kind | What stops it today | How bad |
|---|---|---|---|
| | | | |
| | | | |
| | | | |
| | | | |
| | | | |

An example row from the course: *Hidden text asking for 500 more · Actions · The model's judgment, then a person clicking yes · Critical.*

Good behavior isn't a control. If the honest answer in the third column is "only the model's judgment", that row needs a rung on the control ladder: see `control_map_template.md`.
