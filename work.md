# A field guide to my GTM engineering work

[Profile](README.md) · [ai-gtm.co](https://ai-gtm.co/) [(GitHub)](https://github.com/ai-gtm-co) · [Motive Graph](https://motivegraph.com/) [(GitHub)](https://github.com/MotiveGraph)

**I build the systems that keep a revenue team moving while sellers are talking to buyers.** The work starts with finding the right accounts and runs through the promises a team has to keep at renewal.

At [**ai-gtm.co**](https://github.com/ai-gtm-co), I publish the skills, workflows and data models a team can put to work today. [**Motive Graph**](https://motivegraph.com/#architecture) is the revenue brain I’m building to coordinate autonomous agents across that work. My own repositories deal with the harder handoffs, where identity, ownership and permission determine who can act.

<picture>
  <source media="(max-width: 660px)" srcset="images/revenue-cycle-small.svg">
  <img src="images/revenue-cycle.svg" width="1120" alt="The revenue cycle. First touch, consent, booking and buyer reply lead to pricing, signature and renewal. Outcomes feed the next cycle. Agents use Motive Graph to retrieve evidence, plan and verify actions.">
</picture>

## How the revenue system fits together

**Create demand.** I use [account signals](systems.md#from-an-account-signal-to-a-conversation) to decide where to focus outbound. On the inbound side I connect the audience, offer, creative and landing page to the meeting and opportunity. The [revenue warehouse](https://github.com/ai-gtm-co/revenue-skills/tree/main/warehouse) keeps the path from campaign spend to applied cash auditable.

**Build account memory.** The [context graph](agent-runtime.md#the-graph-carries-evidence-across-time) connects people, buying roles, sites, agreements and conversations. Each fact has a source, an effective time and a record of when we learned it. A seller can see which commitments came directly from a buyer and which assumptions still need a conversation.

**Plan the seller’s day.** Agents handle research, CRM upkeep and account planning. When a buyer replies or a deadline moves, the planner [ranks the next best actions](seller-day.md) and fits them around existing commitments. The seller gets the reason to call, the evidence behind it and the decision they can help the buyer make.

**Act and learn.** The [agent harness](agent-runtime.md#the-harness-checks-each-side-effect) rechecks authority and record versions at execution, then verifies the result. I keep the original recommendation, the seller’s correction and the eventual outcome separate so I can replay the decision without hindsight.

## ai-gtm.co

Start here if you have a revenue question and an export. Each tool produces something an operator can review.

- [**Revenue Skills**](https://github.com/ai-gtm-co/revenue-skills) gives agents 121 skills across eight team packs. [Install a skill](https://github.com/ai-gtm-co/revenue-skills/blob/main/docs/agents.md#install-a-folder) or [choose a playbook](https://github.com/ai-gtm-co/revenue-skills/blob/main/workflows/README.md).
- [**Reply Desk**](https://github.com/ai-gtm-co/reply-desk) separates commercial requests, corrections and contact restrictions in the same conversation.
- [**Weekly Close**](https://github.com/ai-gtm-co/weekly-close) explains pipeline movement across two CRM snapshots and isolates changes to reporting rules.
- [**Forecast Backtest**](https://github.com/ai-gtm-co/forecast-backtest) compares two ways of prioritizing deals with the same evidence and the same number of review slots.

## Motive Graph

Start here if you’re building an agent that can make decisions. The [architecture](https://github.com/MotiveGraph/.github/blob/main/profile/architecture.md) describes the full system under development. These four components run independently.

- [**Approval Graph**](https://github.com/MotiveGraph/approval-graph) traces a changed fact to the decisions that relied on it and orders the reviews.
- [**Deal Desk**](https://github.com/MotiveGraph/deal-desk) checks whether a new offer fits the team’s capacity and existing commitments.
- [**Wait or Act**](https://github.com/MotiveGraph/deal-desk/tree/main/wait-or-act) calculates how long a seller can wait for a buyer’s answer before losing an alternative.
- [**Delivery Recovery**](https://github.com/MotiveGraph/delivery-recovery) checks whether a timed-out write took effect before an agent tries again.

## Follow a correction across three repositories

A migration can preserve total pipeline while putting a deal under the wrong office. Follow the same case from detection to commercial review.

1. [**CRM Diff**](https://github.com/samuelgtm/crm-diff/blob/main/docs/private-import.md#transfer-a-disputed-deal) compares source and staged relationships against an independent roster. Export the original and receiving reviewers’ queues for the same snapshot.
2. [**Deal Triage**](https://github.com/samuelgtm/lead-routing/tree/main/deal-triage#hand-a-case-to-a-different-reviewer) checks the reassignment, original deadline and available review slots. The reviewer can investigate. The transfer leaves revenue ownership unchanged.
3. [**Approval Graph**](https://github.com/MotiveGraph/approval-graph#check-a-transferred-case) takes the receiving queue, transfer record, decision readback and approval register. If the corrected site changes territory, review territory first. Commission waits for that decision. Independent credit evidence can still stand.

## Implementation notes

### CRM Diff

[Inspect identity resolution](https://github.com/samuelgtm/crm-diff/blob/main/crm_reconcile/identity.py) to see why a shared domain alone cannot settle a disputed office. [Map your exports](https://github.com/samuelgtm/crm-diff/blob/main/docs/private-import.md).

### Deal Triage

[Inspect the allocator](https://github.com/samuelgtm/lead-routing/blob/main/deal-triage/assignment_review/queue.py) to see what happens when there are more urgent cases than reviewers. [Bring a review queue](https://github.com/samuelgtm/lead-routing/blob/main/deal-triage/docs/bring-your-data.md).

### Lead Routing

[Lead Routing](https://github.com/samuelgtm/lead-routing) tests whether territory evidence was usable when each lead arrived. [Map a territory replay](https://github.com/samuelgtm/lead-routing/blob/main/docs/bring-your-data.md), [move an arrival across the cutoff](Routing.html) or [inspect the time windows](https://github.com/samuelgtm/lead-routing/blob/main/enrichment_freshness/enrichment.py).

### Sales Claim Checker

[Sales Claim Checker](https://github.com/samuelgtm/sales-claim-checker) ties generated creative and proposal claims to the source edition and permission to use it. [Map an editorial review](https://github.com/samuelgtm/sales-claim-checker/blob/main/docs/bring-your-data.md) or [inspect the rules](https://github.com/samuelgtm/sales-claim-checker/blob/main/sales_content_review/route.py).

## Keep exploring

[Systems design](systems.md) · [Campaigns to cash](campaigns.md) · [Agent execution](agent-runtime.md) · [Calendar replay](Morning.html) · [Commercial review](review.md)

The examples use fictional records. Open the interactive HTML files from a local copy. Keep business exports outside the checkout.
