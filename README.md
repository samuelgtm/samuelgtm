[**ai-gtm.co**](https://ai-gtm.co/) [(GitHub)](https://github.com/ai-gtm-co) · [**Motive Graph**](https://motivegraph.com/) [(GitHub)](https://github.com/MotiveGraph)

<h1><picture>
  <source media="(max-width: 660px)" srcset="images/overview-small.svg">
  <img src="images/overview.svg" width="1280" alt="Samuel · GTM Engineer. I build autonomous revenue systems from first touch to renewal. Motive Graph connects source adapters, an evidence log, the context graph, a decision matrix, the agent runtime and a receipt journal.">
</picture></h1>

**I came to engineering through sales.** I carried a quota, owned renewals and expansion, and built forecasts for finance.

I’m building an **agent-first revenue system** with [Motive Graph](https://motivegraph.com/) at its heart. My goal is for a seller to spend the day with buyers and finish with an up-to-date CRM, a defensible forecast and tomorrow’s best conversations already lined up.

<picture>
  <source media="(max-width: 660px)" srcset="images/git-history-small.svg">
  <img src="images/git-history.svg" width="1200" alt="Public and private contributions across two GitHub profiles through December 22, 2026. Early projects in 2023–24. Each dot is one contribution. 258 in 2025 and 3,949 in 2026. Of 4,207 contributions, 4,128 were commits.">
</picture>

## What sales taught me to build

*Who else needs to say yes?* That question shaped my data model. A champion, a budget owner and a signer can all be different people. Good sales judgment is knowing whose perspective is missing, when to ask for an introduction and when to give a buyer space.

I’ve built [signal-driven outbound campaigns](systems.md#from-an-account-signal-to-a-conversation), [inbound routing](systems.md#from-a-lead-to-a-responsible-owner) and a revenue warehouse that ties [ad spend and creative](campaigns.md) to pipeline. My deal planner uses language models to extract buyer commitments, Python to verify them against transcripts and TypeScript to schedule the work around meetings.

At [**ai-gtm.co**](https://github.com/ai-gtm-co), I publish the tools I wish I’d had in sales. [Revenue Skills](https://github.com/ai-gtm-co/revenue-skills) gives teams 121 skills they can install in their own agents.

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

## What deserves a seller’s attention

**Work an agent can finish safely should never land on a seller’s to-do list.** That means research, account planning and CRM upkeep happen in the background. Sellers get those hours back for discovery, building consensus and negotiating terms.

I’d measure the system by time back with buyers, qualified pipeline per selling hour and promises kept.

[Engineering portfolio](work.md) · [Systems design](systems.md) · [Motive Graph components](https://github.com/MotiveGraph) · [Install a skill](https://github.com/ai-gtm-co/revenue-skills/blob/main/docs/agents.md#install-a-folder)
