# From a campaign brief to applied cash

[Profile](README.md) · [Agent architecture](agent-runtime.md) · [Revenue systems](systems.md)

When a seller says a campaign sent the wrong leads, I start with a recent conversation. Which promise got the buyer to respond? Which person and office did we reach? Did the owner accept the lead while the request was still timely? A channel average can hide a failure at any of those steps.

## Decide what the agent may change

I separate the jobs that can run on a signal from those that need an operator. An agent can prepare tomorrow’s account queue, pause a conflicting sequence or flag a landing page whose approval expired. Each action needs a narrow grant. A new offer, a new audience and a change in spend each get their own review.

| Trigger | Work the agent can prepare | Condition for action |
| --- | --- | --- |
| A new account signal | Resolve the operating site, identify the likely role and draft an opener with a source. | Verify the observation is current, independent and usable for that purpose. |
| A creative revision | Generate a headline, landing-page variant and follow-up against one approved brief. | Check the exact claim, destination revision, market and flight dates together. |
| A form submission | Join the response to its original touch. Create a routing task with a deadline. | Preserve the intake event even if assignment or notification fails. |
| A meeting or reply | Pause the matching outbound work and prepare the seller’s next step. | Match the person and purpose. Honor an opt-out independently of any service request. |
| A deal stalls | Compare the last buyer commitment with the next step and close date. | Show the quote and due date. A seller’s note alone cannot establish buyer intent. |

[Inspect signal provenance](https://github.com/ai-gtm-co/revenue-skills/tree/main/skills/gtm-signal-lineage) · [Check a creative revision](https://github.com/ai-gtm-co/revenue-skills/tree/main/skills/gtm-creative-clearance) · [Review a proposed CRM change](https://github.com/ai-gtm-co/revenue-skills/tree/main/skills/gtm-deal-suggestions)

## What I keep in the data model

I version the creative brief, generated copy, approved asset and destination separately. Each variant carries an audience definition, hypothesis, source for the claim, approval window and a stable creative ID. The delivery record identifies what actually ran.

I keep a second set of records for the buyer path. A person can return directly to book, invite colleagues and attend once. I preserve every event and count the meeting at its own grain. For the funnel review, I reconcile assigned leads to accepted leads, held meetings and qualified opportunities. For finance, I reconcile an invoice to the payments applied to it.

[Inspect a campaign diagnosis](https://github.com/ai-gtm-co/revenue-skills/tree/main/skills/gtm-campaign-diagnosis) · [Check spend maturity](https://github.com/ai-gtm-co/revenue-skills/tree/main/skills/gtm-spend-efficiency) · [Trace the warehouse keys](https://github.com/ai-gtm-co/revenue-skills/blob/main/schemas/README.md)

## Would you move the budget?

In the fictional ledger below, webinar goes from **$0 to $695** of credited payments. The only change is the attribution rule. The buyers, invoices and cash are identical.

<picture>
  <source media="(max-width: 660px)" srcset="images/campaign-credit-small.svg">
  <img src="images/campaign-credit.svg" width="1100" alt="Fictional campaign comparison. First to last touch shifts $695 to webinar. Search falls from $745 to $100, partner drops from $150 to $100, and $490 stays unattributed. Email has zero under either rule.">
</picture>

Search gives up $645 and partner gives up $50. Webinar receives the same $695. Adding the absolute changes would count that transfer twice. The remaining $490 still has no qualifying campaign in the evidence available when the opportunity opened.

**My call is to keep the allocation in place.** I’d check the missing evidence, wait for comparable cohorts to mature and compare contribution against a holdout before changing spend. Campaign credit answers a reporting question. Incremental return needs a counterfactual.

## Reproduce the comparison

Run these commands from a complete copy of [Revenue Skills](https://github.com/ai-gtm-co/revenue-skills) with Python 3.12.

~~~sh
python -I -B -S workflows/campaign_cash.py --demo --model first
python -I -B -S workflows/campaign_cash.py --demo --model last
~~~

Compare `campaigns[].applied_minor` and `totals.applied_minor`. The total stays at 138,500 cents. The field `first_to_last_shift.applied_minor` reports 69,500 cents.

[Open the attribution method](https://github.com/ai-gtm-co/revenue-skills/blob/main/workflows/campaigns.md) · [Read the calculation](https://github.com/ai-gtm-co/revenue-skills/blob/main/workflows/campaign_cash.py) · [Evaluate the holdout](https://github.com/ai-gtm-co/revenue-skills/tree/main/skills/gtm-campaign-margin)
