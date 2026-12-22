# A field guide to my GTM engineering work

[Profile](README.md) · [Systems design](systems.md) · [Agent execution](agent-runtime.md) · [Scheduling](morning.md)

These are the failure modes I look for when a revenue workflow changes hands. Each project gives you an implementation, an input contract and an example of the decision that should reach a human. The specific records and amounts are fictional.

## CRM Diff

**Migration sign-off.** A CRM import can preserve total pipeline while transferring a deal to the wrong office. I compare source, staged and independently approved relationships, then keep the disputed amount separate from the eligible book.

[Check the input map](https://github.com/samuelgtm/crm-diff/blob/main/docs/private-import.md) · [Inspect identity resolution](https://github.com/samuelgtm/crm-diff/blob/main/crm_reconcile/identity.py)

In the example, D7 moves to the wrong office. D8 stays valid. A totals check passes on $30,000 while the steward holds $18,000. Changing a domain match alone must never authorize the correction.

## Deal Triage

**Ownership under limited capacity.** I separate who investigates a disputed record from who owns the underlying revenue. A reviewer can accept an overdue exception while the original deadline and the disputed amount stay intact.

[Map a review queue](https://github.com/samuelgtm/deal-triage/blob/main/docs/bring-your-data.md) · [Inspect the allocator](https://github.com/samuelgtm/deal-triage/blob/main/assignment_review/queue.py)

Remove the only available review slot. A useful report shows which cases are still exposed and which deadline needs escalation. A shorter assignment list alone says little about the work left.

## Lead Routing

**Territory reliability.** A feed can be healthy between arrivals and stale when a lead actually arrives. I track the evidence window and the distribution of real arrival times separately.

[Map a territory replay](https://github.com/samuelgtm/lead-routing/blob/main/docs/bring-your-data.md) · [Inspect the time windows](https://github.com/samuelgtm/lead-routing/blob/main/enrichment_freshness/enrichment.py)

In the [offline routing view](Routing.html), move one arrival across the expiry boundary. Only the affected decision should change. Preserve the lead’s original response deadline in the fallback queue.

## Sales Claim Checker

**Creative and enablement.** I want every generated comparison, campaign line or proposal claim tied to a source edition. An edited price page and an expired right to use it call for different actions.

[Map an editorial review](https://github.com/samuelgtm/sales-claim-checker/blob/main/docs/bring-your-data.md) · [Inspect the decision rules](https://github.com/samuelgtm/sales-claim-checker/blob/main/sales_content_review/route.py)

In the example, four drafts require different responses. One needs comparison, one a fresh reference, one a rewrite and one a hold. Move forward one tick and the reviewer’s source access expires.

## Keep exploring

The [meeting exercise](Morning.html) shows how a buyer’s reply changes the seller’s plan. The [commercial review](review.md) follows a proposed quote through a separate approval. Both are local illustrations of the decisions behind the tools.
