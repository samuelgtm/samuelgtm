# Four worked decisions

[Profile](README.md) · [Interactive example](Review.html) · [Additional scenarios](practice.md)

Use the questions before reading the answer. Every example uses fictional data. The cases use separate records and assumptions.

## CRM Diff

**Can this migration be signed off?**

A shared domain put D7 at West. Its approved site and contact still point to East. D8 is correctly placed.

**Decision**

Keep $12,000 eligible and hold $18,000. Confirm D7 with the steward, then verify the corrected export and replay the event.

**Change one input**

Change the site on D7 while leaving the total untouched. A totals-only comparison will miss the error.

## Deal Triage

**Which exception gets the next slot?**

A separate $46,500.01 exception reaches its 15:00 UTC deadline. A reviewer becomes available.

**Decision**

Allocate the review. Keep the branch dispute open and mark it overdue after 15:00. The original clock stays with the item.

**Change one input**

Set capacity to zero. The item must move to waiting while the amount and original deadline stay fixed.

## Lead Routing

**Can routing trust a recently fetched territory?**

Two independent feeds agree for 6,100 of 8,000 milliseconds. A retry of a prior observation arrives at 3,900 ms.

**Decision**

Use observation time to determine expiry. The retry leaves a continuous 1,300 ms interruption between 4,000 and 5,300 ms. On a separate ten-arrival sample only five arrivals have a usable route. Check both clocks.

**Change one input**

Remove the duplicate fetch. Usable time should still be 76.25%. Delay the last recovery by 700 ms and it drops to 67.50%.

## Sales Claim Checker

**Which drafts still have support?**

A policy shortens approval from 30 days to 14 and removes support for a trial extension. A different instruction simply moves.

**Decision**

Rewrite the renewal deadline. Relink the moved instruction, compare the new evidence language and withhold the unsupported trial claim.

**Change one input**

Advance from tick 28 to 29. A source permission expires and the entire draft list becomes unavailable.

## Keep exploring

Trace the approved branch, check a company claim and challenge a commercial decision. [Open the field notes](practice.md) or [follow the decision](review.md).
