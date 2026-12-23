[**ai-gtm.co**](https://ai-gtm.co/) [(GitHub)](https://github.com/ai-gtm-co) · [**Motive Graph**](https://motivegraph.com/) [(GitHub)](https://github.com/MotiveGraph)

<h1><picture>
  <source media="(max-width: 660px)" srcset="images/overview-small.svg">
  <img src="images/overview.svg" width="1280" alt="Samuel · GTM Engineer. I build autonomous revenue systems from first touch to renewal. Motive Graph connects source adapters, an evidence log, the context graph, a decision matrix, the agent runtime and a receipt journal.">
</picture></h1>

**I build autonomous revenue systems to give sellers their day back.** I’ve carried a quota, owned renewals and walked finance through a forecast. I put agents to work researching buying groups, updating account plans and keeping the CRM current. That leaves sellers more time for discovery, negotiation and closing.

[**Motive Graph**](https://motivegraph.com/#architecture) is the revenue brain I’m building. It connects market signals, campaign touches, buyer conversations, product usage, contracts and delivery capacity to each account and buying group. When a buyer replies, usage drops or a close date slips, agents proactively rank the next best actions and replan the day. The seller opens a calendar that tells them who to call, why now and what to ask.

<picture>
  <source media="(max-width: 660px)" srcset="images/git-history-small.svg">
  <img src="images/git-history.svg" width="1200" alt="Public and private contributions across two GitHub profiles through December 22, 2026. Early projects in 2023–24. Each dot is one contribution. 258 in 2025 and 3,949 in 2026. Of 4,207 contributions, 4,128 were commits.">
</picture>

## How the system decides what to do next

A customer announces a new location. That signal can trigger outbound research and a campaign brief for new creative. When a buyer books through a paid campaign, the agents match the site to the existing account, pause cold outreach and route the expansion to the account owner.

<picture>
  <source media="(max-width: 660px)" srcset="images/agent-path-small.svg">
  <img src="images/agent-path.svg" width="1200" alt="Acquisition, lead intelligence, outbound and buyer intent feed Motive Graph. Agents research, resolve identity, qualify, plan, draft and verify. The deal desk, proposals, closed sales and renewals share the same account context.">
</picture>

A model extracts claims and cites the original evidence. The [bitemporal context graph](agent-runtime.md#the-graph-carries-evidence-across-time) records when each fact took effect and when we learned it. The [decision graph](https://github.com/MotiveGraph/approval-graph) traces which quotes, approvals and forecasts need another look.

Each [agent harness](agent-runtime.md#the-harness-checks-each-side-effect) draws from Motive Graph through a view scoped to its role, account and purpose. Guardrails check permissions and record versions at execution, then [verify the result](https://github.com/MotiveGraph/delivery-recovery). An agent can prepare new terms. Only an authorized reviewer can approve them.

## A seller’s morning, replanned at 8:57

In this example, the buyer replies just before the seller’s first call.

> Our CFO has 15 minutes at 9:10. Can we get the 15% discount on the whole renewal?

The planner keeps the 9:00 callback and 9:30 discovery meeting fixed. It prioritizes the CFO conversation because that window closes at 9:25. A flexible follow-up moves to 11:00.

**The seller’s brief flags an $18,000 difference.** On a $120,000 renewal with a $48,000 expansion, discounting the expansion alone adds $40,800 in annual recurring revenue. Discounting the whole contract leaves $22,800 in net expansion.

The quote and forecast stay unchanged. The seller can use the call to find out what’s driving the request.

> Is the constraint this year’s budget or the price per site? Would phased billing let us keep the renewal terms intact?

[**Replay the morning**](seller-day.md) · [Inspect the Python planner](seller_day.py)

## What I build in public

I [backtest rankings](https://github.com/ai-gtm-co/forecast-backtest) with the same seller capacity and only the evidence available at each decision. In a live trial, I’d measure time back with buyers, commitments kept, qualified pipeline per selling hour and margin retained at renewal.

[**Revenue Skills**](https://github.com/ai-gtm-co/revenue-skills) gives operators 121 skills for agents. [Weekly Close](https://github.com/ai-gtm-co/weekly-close) reconciles pipeline movement from CRM exports. The [Motive Graph components](https://github.com/MotiveGraph) run independently as I build the full system.

[Engineering portfolio](work.md) · [Systems design](systems.md) · [Campaigns to cash](campaigns.md) · [GitHub activity](activity.md)
