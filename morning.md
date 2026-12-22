# The morning after a reply

[Profile](README.md) · [Interactive schedule](Morning.html) · [Engineering notes](systems.md)

A seller has three short review windows and three jobs. In the fictional exercise, each job takes three minutes. The first slot ends at 11:57, the next at noon and the afternoon slot at 2:03 pm. A task can end exactly on its deadline.

| Task | Due | Work |
| --- | --- | --- |
| Elm | Noon | Review the mock-up before the seller meets the buyer. |
| Juniper | 2:15 pm | Check the renewal with the account owner. |
| Harbor | 3 pm | Review the follow-up internally. The content changes with the reply. |

The exercise tries all six orders. It discards any order that misses a deadline. Among feasible orders, it gives the earliest available slot to the most urgent work. Before the reply, Juniper takes priority over a routine Harbor follow-up. After the CFO asks for a memo, Harbor has priority over Juniper. Elm retains the first slot because it has the earliest deadline.

## Change one constraint

Set Juniper’s deadline to noon. With two slots left before noon, Elm and Juniper must go first. Harbor can wait until two. Then remove the afternoon slot. No order fits. The seller needs another owner or a renegotiated deadline.

## Trace the permission separately

1. The CFO asks for a second-office memo. Keep the term “sellers” unresolved until a person confirms whether the buyer means homeowners or agents.
2. The later reply adds East, requests separate invoices and pauses email until Tuesday. Keep the original price attached to the first office. Prepare the split internally. Withhold the combined quote.
3. A slot on the calendar grants no authority to send, change terms or accept a price. When the pause ends, recheck current permissions.

This is a small teaching model. It assumes equal task duration, one seller, one time zone, no interruptions and fixed priority within each scenario. The model does not estimate close probability or the causal impact of working a deal.
