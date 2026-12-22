# Building the revenue system

[Profile](README.md) · [Agent execution](agent-runtime.md) · [Public projects](work.md)

My starting point is a decision someone has to make. Can a seller contact this person? Which office should get the lead? Can finance reproduce the pipeline number that was on screen at close? Each answer needs a different record and a different clock.

## From spend to a qualified meeting

I built an acquisition funnel and a revenue warehouse that connect ad clicks, bookings, attendance, calls and CRM changes. The hard part is preserving the path when someone returns directly to book.

- Store the first eligible touch and the booked meeting as distinct events. Resolve the person, operating site and buying role separately. Preserve a direct return visit in its own right.
- Keep spend at campaign, creative and delivery-period grain. Aggregate qualified outcomes to that grain before joining cost. A meeting with three attendees must not triple spend.
- Generate creative from a brief that names the segment, trigger, supporting claim, offer and next step. Track changes to copy and destination independently. An approved headline can still land on a page whose offer has changed.
- Compare creative only after each cohort has had time to book. I use a cost model to estimate the likely advantage, then check delivery volume, attendance and downstream qualification before changing allocation.

[Explore the agent and creative workflow](campaigns.md) · [Trace campaign value to payment](https://github.com/ai-gtm-co/revenue-skills/blob/main/workflows/campaigns.md) · [Inspect the SQL](https://github.com/ai-gtm-co/revenue-skills/blob/main/warehouse/revenue.sql)

## From an account signal to a conversation

I’ve built crawlers and enrichment jobs that turn changing public records into timestamped account evidence. A parent firm can have multiple offices, and two sources can repeat one observation. I keep the source, observed location and match confidence alongside the signal. A second lookup that finds no support cannot silently overwrite a verified result.

I use the trigger to draft an opening message and a call opener. Before enrollment, the system checks the contact, channel, purpose, suppression state and accountable owner. Mailbox health and capacity are separate decisions. A provider incident can pause one sending pool while the healthy pool keeps its own limits.

[Plan the enrichment order](https://github.com/ai-gtm-co/revenue-skills/tree/main/skills/gtm-enrichment-plan) · [Detect competing journeys](https://github.com/ai-gtm-co/revenue-skills/tree/main/skills/gtm-journey-collision)

## From a lead to a responsible owner

I built intake around a durable record and a separate notification. Record the lead first, resolve the office, check assignment at arrival and request acceptance. If the notification fails after the record was saved, retry the notification independently. An attempted assignment and an accepted handoff are different events.

I measure time to the first human response against the staffed calendar. A bot acknowledgment is useful operational evidence. Counting it as a seller reply makes the queue look healthier than it is.

[Audit owner acceptance](https://github.com/ai-gtm-co/revenue-skills/tree/main/skills/gtm-owner-acceptance) · [Check staffed response time](https://github.com/ai-gtm-co/revenue-skills/tree/main/skills/gtm-lead-response)

## From a call to the forecast

I keep the transcript span behind a commitment, who made it and when it is due. A model can retrieve candidates using keyword and vector search. Access, account and effective-date filters narrow the evidence first. I combine keyword and vector results with reciprocal rank fusion, verify the quoted text against the source and preserve disagreements for review.

I compare predicted probabilities with observed win rates by band and report how many outcomes have matured. I use Brier scores for overall probability error. A fixed-capacity replay tells me whether a ranking puts more eventual wins in front of the team. To estimate the effect of acting on a recommendation, I need a separate intervention study.

[Inspect forecast calibration](https://github.com/ai-gtm-co/revenue-skills/tree/main/skills/gtm-forecast-audit) · [Compare review queues](https://github.com/ai-gtm-co/forecast-backtest)

## From a renewal date to a plan

I’ve owned renewals and expansion. A slipped conversation shouldn’t move the contractual notice window. I anchor the commercial deadlines to the agreement and schedule the conversation separately. Recompute a notice deadline when the applicable contract changes. Recompute a seller’s next call when their schedule changes.

I keep issue resolution and commercial upside separate. A verified fix can remove a renewal risk without establishing a reason to expand.

[Inspect renewal exposure](https://github.com/ai-gtm-co/revenue-skills/tree/main/skills/gtm-renewal-exposure) · [Review expansion signals](https://github.com/ai-gtm-co/revenue-skills/tree/main/skills/gtm-expansion-signals)
