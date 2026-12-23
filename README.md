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

## How my agents work together

I connect [campaigns and creative](systems.md#from-spend-to-a-qualified-meeting), [lead routing](systems.md#from-a-lead-to-a-responsible-owner) and contract history to the same account. An agent preparing a renewal can trace which offer caught the buyer’s attention, what the seller promised and which terms made it into the signed agreement.

<picture>
  <source media="(max-width: 660px)" srcset="images/agent-path-small.svg">
  <img src="images/agent-path.svg" width="1200" alt="Acquisition, lead intelligence, outbound and buyer intent feed Motive Graph. Agents research, resolve identity, qualify, plan, draft and verify. The deal desk, proposals, closed sales and renewals share the same account context.">
</picture>

The [bitemporal context graph](agent-runtime.md#the-graph-carries-evidence-across-time) records when each fact took effect and when we learned it. The [decision graph](https://github.com/MotiveGraph/approval-graph) tracks which facts and permissions each decision relied on.

Each [agent harness](agent-runtime.md#the-harness-checks-each-side-effect) limits what the agent can read and change by role, account and purpose. It checks permissions and record versions again before a write, then [verifies the result](https://github.com/MotiveGraph/delivery-recovery).

## A second location and an $18,000 decision

In this example, a customer announces a second location six weeks before renewal. The research agent checks the signed order form. It covers only the original site. The agent puts one question at the top of the account owner’s call brief.

> Should we put both locations on one renewal, or does the new site have its own budget and buyer?

The buyer confirms both sites share a budget and asks for one agreement. The seller adds a $48,000 expansion to the $120,000 renewal. Deal desk approves a 15% discount on the new site only.

### At 8:57, the buyer replies

> Our CFO has 15 minutes at 9:10. Can we get the 15% discount on the whole renewal?

The planner suggests taking the CFO call and moving a flexible follow-up to 11:00. The seller keeps the promised 9:00 callback and the 9:30 discovery meeting.

**Extending the discount would cost $18,000 a year.** The approved offer adds $40,800 in annual recurring revenue. Discounting both sites leaves $22,800 in net expansion. The agent flags the change for a fresh pricing review.

The quote and forecast stay unchanged. The seller can use the call to find out what’s driving the request.

> Is the constraint this year’s budget or the price per site? Would phased billing let us keep the renewal terms intact?

[**Replay the morning**](seller-day.md) · [Inspect the Python planner](seller_day.py)

## What I build in public

I [backtest rankings](https://github.com/ai-gtm-co/forecast-backtest) with the same seller capacity and only the evidence available at each decision. In a live trial, I’d measure time back with buyers, commitments kept, qualified pipeline per selling hour and margin retained at renewal.

[**Revenue Skills**](https://github.com/ai-gtm-co/revenue-skills) gives operators 121 skills for agents. [Weekly Close](https://github.com/ai-gtm-co/weekly-close) reconciles pipeline movement from CRM exports. The [Motive Graph components](https://github.com/MotiveGraph) run independently as I build the full system.

[Engineering portfolio](work.md) · [Systems design](systems.md) · [Campaigns to cash](campaigns.md)
