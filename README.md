[**ai-gtm.co**](https://ai-gtm.co/) [(GitHub)](https://github.com/ai-gtm-co) · [**Motive Graph**](https://motivegraph.com/) [(GitHub)](https://github.com/MotiveGraph)

<h1><picture>
  <source media="(max-width: 660px)" srcset="images/overview-small.svg">
  <img src="images/overview.svg" width="1280" alt="Samuel · GTM Engineer. I build autonomous revenue systems from first touch to renewal. Motive Graph connects source adapters, an evidence log, the context graph, a decision matrix, the agent runtime and a receipt journal.">
</picture></h1>

**I build data pipelines, planners and execution harnesses for autonomous GTM agents.** My work connects campaign events, product usage and buyer conversations to the accounts, people and decisions they affect.

**Try a decision offline.** These Python 3.12 examples use fictional records. Each guide links to the source you need.

| Start with a question | Change one input |
| --- | --- |
| [What did each confirmed attendee cost?](https://github.com/ai-gtm-co/revenue-skills/blob/ac134d21c754b9385d2c58b3681222073fe2aa2b/docs/attendance.md) | Add spend in a month with no events. Check what happens to the cost across all months. |
| [Which seat count could the seller rely on?](https://github.com/samuelgtm/crm-diff/blob/a974586b378e732b081a86857233e040e953a78a/docs/correction.md) | Move the cutoff past a steward’s correction. Trace the new count back to the original order. |
| [Is it safe to retry a territory change?](https://github.com/ai-gtm-co/revenue-skills/blob/ac134d21c754b9385d2c58b3681222073fe2aa2b/docs/portable.md) | Compare withdrawn permission with a missing confirmation. Both stop the workflow, but only one case has a simulated effect. |

**Do two arrivals need two reviews?** Use the [Lead Routing source](https://github.com/samuelgtm/lead-routing/blob/c5d1836906335bbf566c4cdd49532bdd1015a0cd/check_identity.py) on `main`. This check was added after v0.4.0. From the repository root, use Python 3.12 to run `python -I -B -S check_identity.py`. Two fictional arrivals share one case after reassignment. The check passes when the router counts the case once and rejects a repeated link.

**Try the systems on a file you already have.** [Prepare an inbound standup](https://github.com/ai-gtm-co/revenue-skills/blob/main/docs/standup.md) from a raw lead export, [check an opportunity report](https://github.com/ai-gtm-co/revenue-skills/blob/main/docs/pipeline-call.md) before a sales call or [compare two snapshots](https://github.com/ai-gtm-co/revenue-skills/blob/main/docs/week.md) before explaining a change to finance. Each guide includes a local example with source rows.

For a deeper review, [reconcile a CRM migration](https://github.com/samuelgtm/crm-diff), [replay territory coverage](https://github.com/samuelgtm/lead-routing) or [check sales claims against revised evidence](https://github.com/samuelgtm/sales-claim-checker).

I’m building [**Motive Graph**](https://motivegraph.com/) so agents can share account context, rank next best actions and keep the CRM in sync as new evidence arrives. The goal is to automate research and account planning so sellers can spend their time with buyers.

<picture>
  <source media="(max-width: 660px)" srcset="images/git-history-small.svg">
  <img src="images/git-history.svg" width="1200" alt="Public and private contributions across two GitHub profiles through December 22, 2026. Early projects in 2023–24. Each dot is one contribution. 258 in 2025 and 3,949 in 2026. Of 4,207 contributions, 4,128 were commits.">
</picture>

## From events to account state

I model people, roles and operating sites separately. The same person can request a proposal for one site and approve purchases for another. A permissions check needs the relationship that applies to the specific action.

I’ve built [signal-driven outbound campaigns](systems.md#from-an-account-signal-to-a-conversation), [inbound routing](systems.md#from-a-lead-to-a-responsible-owner) and a [revenue warehouse](https://github.com/ai-gtm-co/revenue-skills/tree/main/warehouse) that connects [campaign events](campaigns.md) to opportunities and payments. My deal planner uses language models to extract commitments, Python to verify citations against transcripts and TypeScript to schedule work around meetings.

At [**ai-gtm.co**](https://github.com/ai-gtm-co), I publish [121 agent skills](https://github.com/ai-gtm-co/revenue-skills), [data contracts](https://github.com/ai-gtm-co/revenue-skills/tree/main/schemas) and [integration patterns](https://github.com/ai-gtm-co/revenue-skills/blob/main/workflows/patterns.md).

## Motive Graph is the revenue brain

I’m designing [Motive Graph](https://motivegraph.com/#architecture) to connect market signals, buyer intent and what the business can deliver. Every agent works from the same account history, with access limited to what its job requires.

<picture>
  <source media="(max-width: 660px)" srcset="images/agent-path-small.svg">
  <img src="images/agent-path.svg" width="1200" alt="Acquisition, lead intelligence, outbound and buyer intent feed Motive Graph. Agents research, resolve identity, qualify, plan, draft and verify. The deal desk, proposals, closed sales and renewals share the same account context.">
</picture>

**Shared memory.** A [bitemporal context graph](agent-runtime.md#the-graph-carries-evidence-across-time) records when each fact applied and when we learned it. What a buyer said stays linked to the source. What we think motivated them is a hypothesis that new evidence can overturn.

**Proactive planning.** When a buyer replies, usage drops or capacity changes, the [decision graph](https://github.com/MotiveGraph/approval-graph) identifies which plans need another look. The planner [ranks the next best actions](seller-day.md) and rebuilds the seller’s calendar around buyer availability, commercial impact and promises already made.

**Autonomous execution.** Agents generate creative, coordinate inbound and outbound campaigns, and keep the pipeline current. Each [agent harness](agent-runtime.md#the-harness-checks-each-side-effect) enforces tool permissions, checks the latest record version before a write and [verifies the result](https://github.com/MotiveGraph/delivery-recovery).

**Learning from outcomes.** I use seller corrections and buyer outcomes to challenge the ranking. I [replay proposed changes](https://github.com/ai-gtm-co/forecast-backtest) with the same number of review slots and only the evidence available at the time.

## How I test an agent workflow

I [replay decisions](agent-runtime.md#what-i-watch-after-launch) against the evidence available at execution time. I check whether a late event invalidates a queued action, whether a permission change blocks a write and whether a retry could duplicate an update that already reached the CRM.

[Engineering portfolio](work.md) · [Systems design](systems.md) · [Motive Graph components](https://github.com/MotiveGraph) · [Install a skill](https://github.com/ai-gtm-co/revenue-skills/blob/main/docs/agents.md#install-a-folder)
