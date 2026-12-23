# Which campaigns brought in revenue?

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

Finance recorded **$1,385** in payments in this example. The first-touch report gives the webinar **$0**. The last-touch report gives it **$695**. Would you take that money out of the search budget?

<picture>
  <source media="(max-width: 660px)" srcset="images/campaign-credit-small.svg">
  <img src="images/campaign-credit.svg" width="1100" alt="Fictional campaign comparison. First to last touch shifts $695 to webinar. Search falls from $745 to $100, partner drops from $150 to $100, and $490 stays unattributed. Email has zero under either rule.">
</picture>

I’d keep the budget where it is. Search lost $645 of credit and the partner lost $50. Those are the same $695 now sitting under webinar. Nobody paid us an extra dollar.

**The $490 with no campaign is worth investigating.** The partner spoke to the account on September 20. The opportunity opened on September 27. The touch didn’t reach the reporting system until October 2. If I rerun the report with that update, the partner gets credit for the payment. I’d keep both reports so the team can see why the numbers changed.

Before funding another webinar, I’d compare the margin from eligible accounts we invited with a similar group we held out. I’d use the same follow-up window and subtract campaign costs.

## Run the comparison

From [Revenue Skills](https://github.com/ai-gtm-co/revenue-skills), run these two commands separately with Python 3.12. Each flags an account that still needs finance review.

~~~sh
python -I -B -S workflows/campaign_cash.py --demo --brief
python -I -B -S workflows/campaign_cash.py --demo --brief --basis restated
~~~

Both reports should show **$1,385 paid**. In the second report, the partner gets the **$490**. The webinar’s last-touch credit also drops from $695 to $100 as later records come in. The invoice still has **$15 outstanding**.

[Compare your own exports](https://github.com/ai-gtm-co/revenue-skills/blob/main/skills/gtm-campaign-attribution/references/attribution.md) · [Reconcile invoices and payments](https://github.com/ai-gtm-co/revenue-skills/blob/main/workflows/campaigns.md) · [Review a holdout](https://github.com/ai-gtm-co/revenue-skills/tree/main/skills/gtm-campaign-margin)
