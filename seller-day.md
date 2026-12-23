# Who gets the next 15 minutes?

[Profile](README.md) · [Planner source](seller_day.py) · [Agent harness](agent-runtime.md) · [Systems design](systems.md)

At 8:57 a buyer offers a short call with the CFO. They also ask to extend a discount from a new location to the entire renewal. The seller needs a calendar decision and a negotiating position before the call.

This worked example uses illustrative amounts. The [local Python replay](seller_day.py) takes a structured buyer window and two pricing scopes. It calculates the schedule and the annual revenue difference. It has no live calendar, CRM or messaging connection.

## What reaches the seller

**Take the 9:10 CFO call.** Keep the callback you promised. Move the flexible follow-up to 11:00. Find out whether phased billing solves the buyer’s budget problem before offering a lower rate on the renewal.

| Seller time | Before the reply | Proposed after the reply |
| --- | --- | --- |
| 9:00–9:10 | Promised callback | Keep the promise |
| 9:10–9:30 | Flexible follow-up | CFO call until 9:25, then five minutes free |
| 9:30–10:00 | Discovery meeting | Keep the meeting |
| 11:00–11:20 | Open | Flexible follow-up |

The CFO has offered a window. The seller still needs to confirm it. The planner preserves both prior commitments and shows what would move.

## What the discount costs

The renewal and expansion share a full annual term. The existing contract contributes $120,000 in annual recurring revenue. The new location adds $48,000 at list price. Each option applies the same 15% rate to a different set of lines.

| Annual USD | Expansion only | Whole contract |
| --- | ---: | ---: |
| Existing contract after discount | $120,000 | $102,000 |
| Expansion after discount | $40,800 | $40,800 |
| Proposed annual total | $160,800 | $142,800 |
| Net change against current ARR | **+$40,800** | **+$22,800** |

Extending the discount gives up another **$18,000 per year** on the existing contract. The examples assume no proration, volume changes or one-time fees. Both are options under review. Neither changes the booked amount or commit forecast.

## How the agents divide the work

The reply triggers the agents before the seller asks for help. In this design each agent gets a purpose-specific view of the same account history.

| Agent | Evidence and action | Where it stops |
| --- | --- | --- |
| Account research | Connect the location announcement to the parent account, existing contract and buying group. Update the account plan with the source. | An uncertain match goes to the owner before any external action. |
| Revenue operations | Match the inbound contact, retain the campaign touch, check the active sequence and prepare the CRM change. | A newer contact revision or conflicting suppression state requires a fresh read. |
| Seller planning | Extract the offered time and speaker from the reply. Recompute feasible conversations against the live calendar. | A proposed slot cannot displace an accepted meeting. |
| Deal desk | Compare the two annual totals and identify which price lines need approval. | Approval for the add-on cannot authorize a discount on the base. |
| Forecast | Record the open request separately from the approved offer. Preserve the evidence available at the prior close. | A question about price does not change the buyer’s commitment. |

A buyer’s request for a discount is evidence. Budget pressure is a hypothesis. The seller gets the supporting words and a question to test that hypothesis. After the call, the answer can update the account plan, next action and renewal assumptions separately.

[Trace a correction through the approval graph](https://github.com/MotiveGraph/approval-graph) · [Inspect the scoped account brief](https://github.com/ai-gtm-co/revenue-skills/tree/main/skills/gtm-motive-brief) · [Review proposed CRM changes](https://github.com/ai-gtm-co/revenue-skills/tree/main/skills/gtm-deal-suggestions)

## Run the decision locally

Save [seller_day.py](seller_day.py) and run it with Python 3.10 or later. The standard library is enough.

~~~sh
python seller_day.py
python seller_day.py --busy 09:10-09:25
python seller_day.py --busy 11:00-11:30
python seller_day.py --renewal 180000 --expansion 30000 --discount 12.5 --json
~~~

- Block the CFO window and the planner asks for another time. It never assumes permission to move a buyer’s availability.
- Block the late morning and the two optional conversations compete. The offered CFO window wins. The other conversation returns for rescheduling.
- Change the commercial inputs and the extra concession becomes $22,500. The JSON output keeps amounts as exact decimal strings.

## Why this order wins

The example uses one seller, one local day, two available blocks and five-minute start increments. The callback and discovery meeting are fixed. Any additional busy interval that overlaps either one triggers a calendar conflict.

The planner enumerates feasible placements, including leaving a conversation unassigned. It first maximizes buyer-offered windows kept, then conversations that fit, then favors earlier starts. This is an explicit priority policy for a small decision. With a larger book, I would compare policies at the same staffed capacity and check whose commitments went unserved.

[Compare a different scheduling constraint](morning.md) · [Backtest a ranking](https://github.com/ai-gtm-co/forecast-backtest) · [Reconcile the next pipeline review](https://github.com/ai-gtm-co/weekly-close)
