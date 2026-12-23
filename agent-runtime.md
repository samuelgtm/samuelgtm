# What an autonomous GTM agent can change

[Profile](README.md) · [Revenue systems](systems.md) · [Motive Graph](https://github.com/MotiveGraph)

I split agent work into evidence extraction, deal state, planning and execution. Each job has a typed output, a timeout and a spend limit. A planner can propose an action. The harness decides whether that exact action is still valid at execution.

This is a design walkthrough. The linked public components can be inspected independently. They do not share a live event bus.

## From a buyer reply to a ranked day

A reply can change both the deal and the seller’s best use of time. I use the account graph to find the affected offer and the calendar to identify the last time a seller can still influence the decision. The planner ranks specific conversations inside those constraints. The execution harness separately checks which changes an agent can make.

[Replay an 8:57 pricing request](seller-day.md) · [Read the scheduling and pricing code](seller_day.py)

## A booking overtakes an outbound task

Consider a buyer who returns directly to book after an earlier campaign touch. The booking arrives late. A meeting brief is due and an outbound step is already queued.

| Input | What the system does | What it must preserve |
| --- | --- | --- |
| Booking with a verified person and site | Stop the matching prospecting sequence and prepare a brief for the accepted owner. | The earlier eligible campaign touch and the direct booking event. |
| Booking with two possible sites | Hold the ambiguous handoff. Give the routing owner both candidates. | The arrival time and original response deadline. |
| Buyer adds another site to the quote | Retain the first offer at its original scope. Request an updated commercial review. | The original proposal, the new request and the dependency between them. |
| Buyer withdraws marketing permission | Block the affected channel and purpose, including already queued work. | The service request and the independent suppression record. |

When the booking feed is behind, I want a pending message held for a fresh eligibility check. A successful check during planning can be stale by the time the worker wakes up.

## The graph carries evidence across time

I use a context graph for people, operating sites, roles and commitments. I use a second graph for dependencies between those facts and decisions. A person can request a price, read a proposal or approve an order. Each relationship needs its own evidence.

| Record | Identity | Time and scope |
| --- | --- | --- |
| Observation | Source plus event ID and revision | Effective time, recorded time, source reference and visibility |
| Relationship | Subject, predicate and object | Valid interval, evidence version and competing assertions |
| Decision | Target, policy version and evidence set | Decision time, alternatives considered and accountable owner |
| Action | Operation key, payload revision and target | Grant, expiry, attempted effect and verified receipt |

To reconstruct a decision, first select the versions known by the review cutoff. Then resolve which versions applied at the event time. A later correction can change the current answer. Selecting the latest row before applying the knowledge cutoff can erase the version the seller actually saw.

[Inspect how a brief handles contradictory evidence](https://github.com/ai-gtm-co/revenue-skills/tree/main/skills/gtm-motive-brief) · [Follow changed dependencies](https://github.com/MotiveGraph/approval-graph)

## Which office could the agent see?

This is the query shape I use for an as-of lookup. Each assertion has a stable ID. A new revision replaces the previous description of that assertion. The input view is already scoped to an authorized reader and account, with complete revision history for the permitted assertions. The timestamps are UTC.

~~~sql
WITH known AS (
  SELECT assertion_id, revision, subject_id, predicate, object_id,
         valid_from, valid_until, withdrawn,
         ROW_NUMBER() OVER (
           PARTITION BY assertion_id
           ORDER BY recorded_at DESC, revision DESC
         ) AS position
  FROM permitted_versions
  WHERE recorded_at <= :known_at
)
SELECT assertion_id, revision, object_id
FROM known
WHERE position = 1 AND withdrawn = 0
  AND subject_id = :person_id AND predicate = 'operating_site'
  AND valid_from <= :event_at
  AND (valid_until IS NULL OR :event_at < valid_until)
ORDER BY assertion_id;
~~~

A withdrawal must take part in the ranking. Excluding it earlier would bring an obsolete office back into view. The upper bound is exclusive, so a handoff at exactly the expiry instant needs new evidence. When independent assertions still point to different offices, the planner holds the assignment and keeps the original deadline.

A historical replay can explain an old action. A new write always needs a fresh permission check.

## The harness checks each side effect

1. **Extract.** Return the source ID, span, speaker and proposed fact. Match the quote to the original text. A verbatim quote can still be attributed to the wrong person.
2. **Plan.** Generate feasible actions within the seller’s calendar, consent limits and deadlines. Protect due commitments before ranking the remaining work.
3. **Authorize.** Bind a grant to one role, operation, target and document revision. Recheck scope and policy at execution. Permission to save an internal draft cannot send it.
4. **Record intent.** Persist the operation key and intended field values before calling a connector. A retried task must carry the same business identity.
5. **Reconcile.** Compare the resulting fields and receipt with the intended change. A timeout leaves the outcome unknown. Look up the original effect before considering another attempt.
6. **Learn.** Preserve the candidate actions, selected action, seller override and delayed buyer outcome separately. Review a new policy against a held-out period under the prior permission boundary.

[Inspect the local delivery journal](https://github.com/MotiveGraph/delivery-recovery/blob/main/motivegraph_ledger/delivery.py) · [Evaluate an alternative schedule](morning.md)

## What I watch after launch

| Failure | Signal I inspect | Next move |
| --- | --- | --- |
| An outbound message survives a booking | Booking ingestion lag, queue cancellation time and last permission check | Hold the affected journey and reconcile all queued steps for the identity. |
| Two enrichment feeds agree on the wrong office | Shared upstream source and evidence age | Reopen the match and require independent site evidence. |
| CRM accepted a write but the worker timed out | Operation key, stored receipt and field-level readback | Reconcile the original intent. Keep unknown outcomes out of the retry queue. |
| The new ranker looks better after a backfill | Feature availability at decision time and outcome maturity | Recreate the historical cut and rerun at fixed seller capacity. |

The point of a replay is to recover the decision a system could have made at the time. The latest account record alone cannot tell that story.
