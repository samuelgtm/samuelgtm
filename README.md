<h1><picture>
  <source media="(max-width: 600px)" srcset="images/overview-small.svg">
  <img src="images/overview.svg" width="1200" alt="Samuel, GTM Engineer. Campaign signals, offices and buyer roles connect to seller decisions and renewal.">
</picture></h1>

[**Selected work**](#selected-work) &nbsp; · &nbsp; [Six minutes before noon](#six-minutes-before-noon) &nbsp; · &nbsp; [Lead routing](#the-lead-at-4000-ms) &nbsp; · &nbsp; [Motive Graph](https://github.com/MotiveGraph/deal-desk)

I’ve carried a quota, owned renewals and had to explain why a forecast moved. Now I build the systems I wanted on the other side of the screen.

I start with the decision a seller has to make. If a buyer has several offices, the wrong site key can put a perfectly balanced opportunity in the wrong hands. If a territory expires as a lead arrives, the team needs a fallback with the original deadline.

## Six minutes before noon

In this fictional schedule, it’s 11:54. Elm needs a mock-up for a noon meeting. Harbor is more likely to close. Juniper has a renewal review. What should a seller do first?

<picture>
  <source media="(max-width: 600px)" srcset="images/morning-small.svg">
  <img src="images/morning.svg" width="1200" alt="Fictional Monday. Elm stays at 11:54, Harbor takes 11:57 and Juniper moves to 2 pm.">
</picture>

**Keep Elm first.** Harbor’s CFO has just asked for a business case for a second office. The memo fits the next three minutes. Juniper can still make its deadline at two.

Then Harbor asks for separate invoices and no email until Tuesday. The first office still has a price. The combined quote needs fresh approval. The seller can prepare the billing split while keeping the email on hold.

[Change the deadline in the offline simulation](Morning.html) · [Read the scheduling rule](morning.md)

## The lead at 4,000 ms

A routing dashboard says the territory was usable **76.25% of the time**. What share of the leads could the team actually route?

<picture>
  <source media="(max-width: 600px)" srcset="images/results-small.svg">
  <img src="images/results.svg" width="1200" alt="Fictional routing example. The territory is usable for 6,100 of 8,000 milliseconds. Only five of the ten leads arrive during a usable interval.">
</picture>

**Five of ten.** In this fictional replay, L3 arrives at 3,999 ms. L4 arrives one millisecond later, just as the assignment expires. It goes to the fallback queue with its original response deadline. Counting usable time alone would hide the workload.

[Move L4 across the cutoff](Routing.html) · [Inspect the evidence rule](work.md#lead-routing)

## Selected work

Open a repository below or [read all four decisions here](work.md).

| Decision | What to look for |
| --- | --- |
| **CRM Diff** · [Can we switch off the old CRM?](https://github.com/samuelgtm/crm-diff) | A $30,000 import balances, but one $18,000 opportunity changed offices. |
| **Deal Triage** · [Who owns the overdue exception?](https://github.com/samuelgtm/deal-triage) | A new reviewer can take the case. The original deadline and the hold stay in force. |
| **Lead Routing** · [Was routing available when buyers arrived?](https://github.com/samuelgtm/lead-routing) | Time coverage is 76.25%. Only five of ten leads arrived during a usable interval. |
| **Sales Claim Checker** · [Which draft is still safe to use?](https://github.com/samuelgtm/sales-claim-checker) | Follow one changed source into four drafts before the permission expires. |

[Try a different migration](Review.html) · [Trace a quote to its approval](review.md) · [Read more field notes](practice.md)

## The piece I’m building next

A buyer can change an office, a price and a deadline in one reply. [Motive Graph](https://github.com/MotiveGraph/deal-desk) connects those changes to the decisions that depend on them. The tools I build for [**ai-gtm.co**](https://github.com/ai-gtm-co/revenue-skills) let revenue teams inspect the evidence one workflow at a time.

I work in Python, TypeScript and SQL. For seller tools, I check the actual fields after a write and use seller corrections to evaluate ranking changes. [Read how I separate a task from a commitment](systems.md).

The scheduling and repository examples use fictional records. Download the complete profile folder to run the interactive pages offline. [Search the handbook](Handbook.html) · [Design credits](design/README.md)
