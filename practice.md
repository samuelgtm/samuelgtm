# How I review a revenue workflow

[Profile](README.md) · [Engineering work](work.md) · [Campaigns to cash](campaigns.md)

**The cases below use fictional accounts, amounts and deadlines.**

I’ve carried a sales quota and owned renewals. I build revenue systems that explain why a decision changed, down to the source record, the rule and the last person authorized to review it.

[Fix an import](#fix-an-import) · [Check a sales claim](#check-a-sales-claim) · [Challenge a decision](#challenge-a-decision)

## Fix an import

Both exports show **$30,000 open**. Would you hand the book to West?

| Deal | Approved branch | After import | Open USD |
|---|---|---|---:|
| D7 | East | West | 18,000 |
| D8 | West | West | 12,000 |

The two branches share a domain. D7’s contact is still at East. Hold D7, verify its site key and leave D8 eligible. After correcting one link, replay the same review. The second pass should change zero rows.

## Check a sales claim

A site qualified at 09:00. Its page times out. Keep the earlier source in the history and pause the draft. An explicit correction naming that source is different. It withdraws the qualification and tells you which draft to revisit.

## Challenge a decision

A visit still takes 22 distance units. The quote still reads $427.50. The route no longer visits the quoted site. Restoring its qualification fixes the route, but the previous approval covered different evidence.

[Follow the four decisions and challenge the approval](review.md)

These are invented cases. I use them to test data imports, evidence and recovery before connecting a system to customers. For a reproducible discrepancy, keep only the invented inputs, the expected result and the actual result. Leave personal records and logs out.
