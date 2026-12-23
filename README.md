[**ai-gtm.co** ↗](https://ai-gtm.co/) &nbsp; · &nbsp; [**Motive Graph** ↗](https://motivegraph.com/)

<h1><picture>
  <source media="(max-width: 660px)" srcset="images/overview-small.svg">
  <img src="images/overview.svg" width="1280" alt="Samuel · GTM Engineer. I build autonomous revenue systems from first touch to renewal. Motive Graph connects source adapters, an evidence log, the context graph, a decision matrix, the agent runtime and a receipt journal.">
</picture></h1>

**I came to engineering through sales.** I’ve carried a quota, owned renewals and walked finance through a forecast. A rep can read a buyer’s reply in seconds. My job is to make sure the next scheduled email, the open quote and Friday’s forecast all reflect what the buyer said.

I’ve built acquisition funnels, [lead routing](systems.md#from-a-lead-to-a-responsible-owner) and a [revenue warehouse](https://github.com/ai-gtm-co/revenue-skills/blob/main/warehouse/revenue.sql) that ties ad spend to meetings and pipeline. Now I’m building [**Motive Graph**](https://github.com/MotiveGraph) so agents can work from the same account history, each with its own permissions.

<picture>
  <source media="(max-width: 660px)" srcset="images/git-history-small.svg">
  <img src="images/git-history.svg" width="1200" alt="Public and private contributions across two GitHub profiles through December 22, 2026. Early projects in 2023–24. Each dot is one contribution. 258 in 2025 and 3,949 in 2026. Of 4,207 contributions, 4,128 were commits.">
</picture>

## How my agents work

Say a business announces a new location. An outbound agent researches the buying team. A campaign agent uses the same evidence to draft creative. When a buyer clicks an ad and comes back directly to book, the booking pauses prospecting. The original campaign keeps its credit and the right rep gets the meeting.

<picture>
  <source media="(max-width: 660px)" srcset="images/agent-path-small.svg">
  <img src="images/agent-path.svg" width="1200" alt="Acquisition, lead intelligence, outbound and buyer intent feed Motive Graph. Agents research, resolve identity, qualify, plan, draft and verify. The deal desk, proposals, closed sales and renewals share the same account context.">
</picture>

The deal desk approves a quote for one site. Then the buyer replies.

> We’re ready to sign for the first location. Can you add a second and still meet our opening date?

**The buyer is ready to sign for one site. The second is still a question.**

- A model extracts each claim. Python checks the cited words against the reply. The [context graph](agent-runtime.md) records the site, when the fact took effect and when we learned it.
- The [decision graph](https://github.com/MotiveGraph/approval-graph) traces which approvals depend on scope. The first quote stands. A planner checks capacity against the opening date before the agent drafts a two-site option for review.
- The [agent harness](agent-runtime.md#the-harness-checks-each-side-effect) checks the recipient, quote revision and permission again before sending. If a write times out, it [checks for a receipt](https://github.com/MotiveGraph/delivery-recovery) before it retries.

The second site stays out of the commit forecast. Finance can replay Friday’s numbers using only what was known at close. At renewal, the rep can trace each delivery promise to the offer the buyer signed.

## What I build in public

[**Explore the architecture**](https://motivegraph.com/#architecture) and trace a buyer’s reply through six layers. The public components run independently. Start with the [Python approval graph](https://github.com/MotiveGraph/approval-graph/blob/main/motivegraph/approval_impact.py) or the [deal desk planner](https://github.com/MotiveGraph/deal-desk/blob/main/src/retention.mjs).

[**Put an agent to work**](https://github.com/ai-gtm-co/revenue-skills/blob/main/docs/agents.md) on a local CRM export. The [ai-gtm.co toolkit](https://github.com/ai-gtm-co) includes [121 Revenue Skills](https://github.com/ai-gtm-co/revenue-skills) and [Weekly Close](https://github.com/ai-gtm-co/weekly-close), which separates real pipeline movement from changes in reporting rules.

[Engineering portfolio](work.md) · [Campaigns to cash](campaigns.md) · [GitHub activity by month](activity.md)
