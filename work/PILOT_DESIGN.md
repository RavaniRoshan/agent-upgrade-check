# Measurable paid validation experiment (plan only — no contact made)

Purpose: settle the one question desk research cannot answer — whether two independent commercial
teams have a compatibility gap their existing checks miss, and whether at least one will pay for a
fixed-scope review. This is a 7-day, zero-build test. No product code, no hosted platform.

## Hypothesis

H1: At least two commercial teams supporting Codex/Claude Code traffic have experienced a
client/gateway/inference compatibility break that their existing connection test or contract
test missed.

H2: At least one team will pay $500 for a fixed-scope review that reproduces the first
incompatible request, produces a minimal synthetic reproduction, and provides evidence for a
workaround.

H3: Recorded request replay alone does not cover the buyer's need (otherwise the service has no
reason to exist).

## Setup

- Population: commercial gateways/routers and hosted inference vendors advertising Codex or
  Claude Code support. Desk shortlist of 12 in `work/PROSPECTS.md`; 8 targeted first.
- Sample: 8 firms, one engineering lead each, personalized outreach only (no bulk email).
- Price test: $500 fixed-scope review (primary). After a team expresses interest, probe a
  $2,500 anchor for a release-gate retainer or a second release. Record both responses.
- Constraints: no paid model inference; customer-hosted or customer-keyed runs; NDA before any
  trace sharing; never modify Claude Code binaries; do not test Claude Code in a way that
  violates its terms (no reselling/intermediating Claude usage); no public naming.
- Effort cap: 7 calendar days. Track hours per activity so the cost side is measured, not assumed.

## Day 1-2 — identify and contact 8 teams

1. Pick 8 from the shortlist (Fireworks, Baseten, LiteLLM, TrueFoundry, Together, Vercel,
   Kong, Bifrost; fallback: Langfuse, NeMo Relay, Cloudflare, OpenRouter).
2. Find one public engineering contact per firm (docs issues, release notes, GitHub maintainers).
   Do not use private accounts or scraped personal data beyond public professional channels.
3. Send the opening note (below). Log: date, firm, channel, reply.

Opening note:
> When did a coding agent last pass your connection test but fail on a customer's actual task?
> Which versions were involved, and how did your team reproduce it? A public issue or a
> description without logs is enough.

Follow-up questions on a call:
- How often does this happen? How many staff-hours did the last two cases consume?
- Do you have a release checklist? What does it test?
- Why was pinning the client or an existing contract test insufficient?
- Which client versions do you support, and when does the gateway change?
- Who owns the release gate and what budget would a review come from?

## Day 3-4 — screen and reproduce two historical incidents locally

For each qualified team:
1. Ask for one historical incident: client version, gateway/server version, and a request/response
   or description. Offer NDA.
2. Offer to run it in the customer's environment or locally with a redacted payload. Withhold the
   known failing version from the investigator where possible; give the investigator a known-working
   and a known-failing case to test whether the method actually discriminates.
3. Compare against (a) the team's existing connection/contract check, and (b) a cheap recorded
   request replay plus schema assertion (the `experiments/minimal_check.py` shape).
4. Record: reproduced or not; whether the team already knew; time-to-reproduce; whether replay
   catches it; whether the failure needs a live model to manifest.

Deliverable for an incident (even pre-paid): a one-page memo with the first incompatible request,
the smallest synthetic reproduction, and what is still unknown.

## Day 5-7 — offer the paid review and close

If the replay helped, offer one fixed-scope review at $500:
- Scope: one client version pair x one gateway/server route x one failing path (plus one known-
  working control). Customer-hosted or customer-keyed.
- Deliverables:
  1. First incompatible request (redacted) and version matrix.
  2. Smallest synthetic reproduction (script + payload).
  3. Evidence for/against a proposed workaround.
  4. Explicit list of untested routes marked unknown.
  5. Re-run against the proposed fix; a pass/fail statement.
  6. A line-item time log (setup, reproduction, report).
- Payment: invoice on delivery or 50% upfront. No discount, no favor pricing. If a team wants a
  recurring release gate, quote $2,500 per release or a monthly retainer; record whether they
  accept, hesitate, or decline.

## Metrics and targets

| Metric | Definition | Target for success |
|---|---|---|
| Substantive reply rate | Replies with a real incident or call interest / 8 | >=2 |
| Calls completed | 30-min screens / 8 | >=3 |
| Trace sharing | Teams sharing a redacted trace or reproducing live under NDA | >=2 |
| Repeated gap confirmed | Teams whose incident is unknown to them or recurs after a check they already run | >=2 |
| Paid reviews | Teams paying $500 | >=1 |
| Repeat demand | Teams naming a second release or accepting a $2,500 anchor | >=1 |
| Delivery time | Founder hours from kickoff to report | <=5 hours execution, <=2 hours setup |
| Replay sufficiency | Teams for whom recorded replay alone answers the question | Record; if all -> stop |
| Avoided hours | Buyer-estimated staff-hours saved by the memo (setup + triage) | >=5 per incident |

Track every number in a spreadsheet with dates and evidence links. Do not count a friendly
conversation as a sale.

## Success / kill rules

**Proceed to a narrow v1 only if all are true:**
- Two independent teams demonstrate a repeated gap beyond their existing checks.
- At least one pays $500 without discount.
- Delivery fits <=5 execution hours and <=2 setup hours with a reusable harness.
- At least one buyer names a second release or a recurring release-gate need.
- The buyer's need is not fully covered by a recorded replay alone.

**STOP if any is true:**
- <2 substantive replies or 0 trace shares.
- 0 paid commitments at $500 and $2,500.
- Every interviewed team's need is fully covered by a recorded replay/schema test.
- Failures are mostly model-behavior-dependent (fixtures cannot test them).
- Staging/route access is refused by all.
- One sale occurs but the buyer cannot name a repeat need and delivery exceeds 5 hours.

**Inconclusive (extend once, max 7 more days) if:** replies are positive but procurement delays
payment, or one team shows a gap but cannot get security approval to share traces. Cap effort
at one extension; otherwise STOP.

## Measurement of avoided hours

The $500 price is only justified if a buyer avoids about 5 hours at $100/hour. Measure:
1. Before the memo: ask the buyer to estimate hours spent on the last two similar incidents
   (diagnosis + triage + fix verification).
2. After delivery: ask whether the memo would have reduced those hours and by how much; log a
   range.
3. Record actual founder hours per review. If founder hours > buyer-avoided hours, the price is
   below cost or the value is not there.
4. Present honestly: founder estimate and buyer estimate, with the difference.

## Legal and privacy guardrails

- NDA before trace review; redact secrets, API keys, customer identifiers.
- Customer-hosted or customer-keyed runs only; do not store credentials.
- Do not modify or redistribute Claude Code binaries; each user runs under their own credentials.
- No public claims naming a vendor as non-compliant without written permission.
- No paid model inference; fixtures only, unless the customer supplies and pays for their own
  inference environment.
- Record consent for any data kept beyond the review; default is delete after delivery.

## Budget (planning estimate)

- Founder time: 7 days (assumed 4-8 h/day; record actual). At $100/h: $2,800-$5,600 loaded.
- Tools: existing local environment; no new spend.
- Expected revenue if successful: 1 x $500 (test price).
- Note: the test is a learning experiment, not expected to be profitable at $500. Its output is
  the go/no-go evidence for a development cycle.

## What this experiment does not test

- Full SGLang/vLLM server behavior with live models.
- Whether a hosted platform or subscription is viable (only one price probe).
- Enterprise procurement beyond a single $500 invoice.
- Statistical frequency of compatibility failures across the market.

## Output

A one-page decision memo at the end of Day 7 with the metric table, the two incident memos, the
invoice(s), and a single recommendation: STOP or build a narrow v1 (one client pair/Responses
path, customer-hosted, incident-history-backed).
