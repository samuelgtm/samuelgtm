<h1><picture>
  <source media="(max-width: 600px)" srcset="images/overview-small.svg">
  <img src="images/overview.svg" width="1200" alt="Samuel · GTM Engineer. Autonomous agents, context graphs and revenue systems.">
</picture></h1>

<picture>
  <source media="(max-width: 660px)" srcset="images/git-history-small.svg">
  <img src="images/git-history.svg" width="1200" alt="GitHub activity across two accounts through December 22, 2026. Early projects in 2023–24. Each dot is one contribution. 258 in 2025 and 3,949 in 2026. Of 4,207 contributions, 4,128 were commits.">
</picture>

**I’ve carried a quota, built forecasts for finance and owned renewals.** Now I build the autonomous agents I wanted as a seller. They find accounts worth pursuing, generate campaign creative, route inbound demand and flag deals where the buyer’s last commitment no longer matches the forecast.

[**Agent architecture**](#how-my-agents-work) &nbsp; · &nbsp; [Campaigns to cash](campaigns.md) &nbsp; · &nbsp; [Revenue workflows](#what-i-build) &nbsp; · &nbsp; [Systems design](systems.md) &nbsp; · &nbsp; [121 GTM skills](https://github.com/ai-gtm-co/revenue-skills)

## How my agents work

A prospect books a meeting while an outbound sequence is running. I want the sequence paused, the original campaign preserved and a sourced brief waiting for the seller. The seller shouldn’t have to ask three systems to catch up.

<picture>
  <source media="(max-width: 660px)" srcset="images/agent-path-small.svg">
  <img src="images/agent-path.svg" width="1100" alt="Booking workflow. Match the person and office, stop the matching sequence, preserve acquisition credit and prepare a brief for the owner. Confirm each effect separately.">
</picture>

I’m building [**Motive Graph**](https://github.com/MotiveGraph) around two connected graphs and an execution harness.

- **Context graph.** I link people, offices, opportunities and buyer commitments to the events that support them. I store when a fact applied and when we learned it. A late correction can change today’s plan while yesterday’s forecast stays reproducible.
- **Decision graph.** I track which draft, price or approval used each fact. If the buyer adds a second office, the original quote still covers the first. The combined offer needs a new review.
- **Agent harness.** A model extracts a claim and cites its source. Python checks the cited text. A TypeScript planner schedules work around deadlines and seller capacity. Before a tool acts, the runner rechecks the target, revision and permission. Afterward it reads the result back.

[Trace a buyer correction](agent-runtime.md) · [Inspect a dependency traversal](https://github.com/MotiveGraph/approval-graph/blob/main/motivegraph/approval_impact.py) · [Recover a lost write](https://github.com/MotiveGraph/delivery-recovery/blob/main/docs/retry-or-not.md)

## What I build

| Revenue motion | Engineering work | Public implementation |
| --- | --- | --- |
| Account intelligence | Resolve parent accounts, operating sites and buying roles. Rank verified triggers and keep the source behind each opener. | [Signal lineage](https://github.com/ai-gtm-co/revenue-skills/tree/main/skills/gtm-signal-lineage) |
| Creative and acquisition | Generate message variants from a segment brief. Pair each ad with a landing-page revision. Follow spend through bookings, attendance and qualified pipeline. | [Creative clearance](https://github.com/ai-gtm-co/revenue-skills/tree/main/skills/gtm-creative-clearance) |
| Outbound | Build personalized sequences, manage mailbox capacity and stop conflicting touches on replies, bookings or opt-outs. | [Sequence health](https://github.com/ai-gtm-co/revenue-skills/tree/main/skills/gtm-sequence-health) |
| Inbound and routing | Deduplicate intake, verify the office, check territory freshness and transfer the original response deadline with the lead. | [Lead Routing](https://github.com/samuelgtm/lead-routing) |
| Pipeline and forecasting | Extract commitments from calls, rank follow-ups, separate stage changes from real movement and backtest the ranking at fixed capacity. | [Forecast Backtest](https://github.com/ai-gtm-co/forecast-backtest) |
| Deal operations | Check decision rights, compare feasible offers and reopen only the approvals affected by a change. | [Deal Desk](https://github.com/MotiveGraph/deal-desk) |
| Retention and expansion | Work backward from notice dates. Keep unresolved service issues, renewal deadlines and expansion signals separate. | [Renewal calendar](https://github.com/ai-gtm-co/revenue-skills/tree/main/skills/gtm-renewal-calendar) |
| Revenue data | Reconcile CRM migrations and model campaign, deal and payment records at their own grain. | [CRM Diff](https://github.com/samuelgtm/crm-diff) · [Warehouse SQL](https://github.com/ai-gtm-co/revenue-skills/tree/main/warehouse) |

## Two questions I bring to a revenue review

**Do we fund another webinar?** On the same $1,385 of customer payments, first and last touch disagree about $695. [Follow the payments and see what arrived late](campaigns.md).

**Did pipeline grow?** I price both exports under the same rule before explaining the difference to finance. A deal that disappears gets an owner and a deadline. [Run the weekly close on your own exports](https://github.com/ai-gtm-co/weekly-close/blob/main/docs/friday.md).

## One routing metric I distrust

A territory can be available most of the day and still miss the leads that matter. I measure coverage twice, once by elapsed time and once at the instant each lead arrives.

<picture>
  <source media="(max-width: 600px)" srcset="images/results-small.svg">
  <img src="images/results.svg" width="1200" alt="Fictional routing replay. The territory is usable for 6.1 of 8 seconds. Only five of ten leads arrive during a usable interval.">
</picture>

At 3,999 ms the assignment is valid. At 4,000 ms it expires. The next lead needs a fallback owner with the same response deadline. Averaging uptime would hide half the queue in this fictional replay.

[Inspect the routing algorithm](https://github.com/samuelgtm/lead-routing/blob/main/enrichment_freshness/enrichment.py) · [Assign a held deal](https://github.com/samuelgtm/deal-triage) · [Check the claim behind a draft](https://github.com/samuelgtm/sales-claim-checker)

## How I evaluate the system

A seller moving a task up the queue tells me something about priority. A buyer eventually closing tells me something different. I log those signals separately, replay the alternatives using only evidence available at the time, and compare the new ranking against the same review capacity. I keep the previous version available for rollback.

[**Read the engineering portfolio**](work.md) · [GitHub activity by month](activity.md) · [Compare two scheduling decisions](morning.md) · [Explore ai-gtm.co](https://github.com/ai-gtm-co)

The public projects isolate parts of this work in local tools. Their examples use fictional records. The live integrations and commercial data stay private.
