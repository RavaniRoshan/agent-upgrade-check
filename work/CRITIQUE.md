# Independent bear case and falsification tests

This is the strongest evidence-based case against dedicating the next development cycle to the
proposed service, plus the evidence that would overturn it.

## Bear case

1. **The technical failure is real, but the free fix shipped.** SGLang #33867 reported the exact
   array `function_call_output.output` 400; the reporter named the root cause and a patch. PR
   #38690 merged 2026-09-12 (released v0.5.20) and fixed it. PR #52650 merged 2026-12-01 (v1.0.1)
   preserved media parts. The narrow PR #33990 was closed unmerged; broader Codex work (#35216)
   remains open. The "never fixed" framing is wrong.
2. **Other engines handled it quickly too.** llama.cpp #23553 (only `input_text` accepted) was
   closed the same day in May 2026. vLLM publishes an official Codex integration guide. OpenRouter's
   docs accept a string or an array of content parts, showing the de facto ecosystem is permissive;
   the fix is small normalization.
3. **OpenAI publishes the checklist for free.** The gateway compatibility page specifies endpoints,
   SSE streaming, continuation, function-call/`function_call_output` pairing, auth, routing, and
   errors. A paid review would mostly check a public specification.
4. **Codex's own tests cover the client side; the server side is a schema fix.** Codex's WireMock
   tests encode arrays as expected; they cannot catch a downstream server rejecting them, but the
   server's fix is a converter change and regression test (SGLang's was 9 lines plus 33 test lines).
5. **Cheap substitutes cover the specific case.** `experiments/minimal_check.py` (18 LOC) catches
   the 0.150.0 vs 0.151.0 difference in 0.73 s; a recorded replay plus schema assertion covers a
   pinned pair in hours. CI cost is ~$0.03 per 5-minute job, ~$0.60/month at 20 runs.
6. **The buyer pool is small and consolidating.** ~12 gateways, ~18-22 inference providers, a
   handful of observability vendors. LiteLLM ($24.7M raise, >$25M ARR), OpenRouter ($113M at ~$1.3B),
   Fireworks ($1.505B Series D), Baseten ($13B Series F) have in-house capacity; Portkey was
   acquired by Palo Alto Networks. OpenRouter/Google-scale gateways build internal suites.
7. **Base rates are harsh.** CB Insights 2026: 431 VC-backed shutdowns, 43% poor product-market
   fit, 29% bad timing, 19% unsustainable unit economics, 70% ran out of capital. Broader startup
   failure studies put failure around 75% (general) and >90% (software, largely self-destruction).
8. **The note's own funnel arithmetic is negative.** 7 days x 8 hours x $100/hour = $5,600 loaded
   cost. One $500 sale recovers 8.9%; break-even needs 11.2 sales. The note calls "one pays"
   success, but that outcome is a $5,100 loss at that assumed daily effort. (The 8h/day figure is
   an assumption; the note does not state hours/day. Even at 2h/day, 7 days = $1,400, still above
   one $500 sale.)
9. **$100/hour is low for specialist AI infrastructure work.** Listed API-integration consulting
   rates run $40-$82/hour (secondary source), while 2026 AI consulting is commonly $75-$350/hour,
   specialists $150-$350+. At $150-$350/hour, $500 buys 1.4-3.3 hours, less than the claimed 5
   execution hours. A fixed-scope review needs 3-6 setup/triage hours plus 5 execution hours
   (8-11 total) -> $800-$1,100 at $100/hour, above the $500 price.
10. **The adjacent benchmark suggests the price is too low, not too high.** TareCount charges
    $2,500 flat for a support-billing audit with a free sample and a published standard. If that
    is sellable at $2,500, a $500 wire-format review either is less valuable or leaves value on the
    table. If $500 is already hard to sell, the value story is weak.
11. **The "avoided 5 hours" premise is unsupported.** The SGLang reporter diagnosed the bug for
    free; the fix was small; a gateway can upgrade, cherry-pick the fix, or accept strings. Avoided
    hours may be near zero.
12. **Trust is the binding constraint.** The review needs production traces or incident payloads,
    triggering NDA, security review, and customer-data concerns. A $500 check avoids procurement
    but not the trust needed to share traces.
13. **Churn makes a one-off snapshot stale.** Codex ships ~5 releases/day including alphas (at
    least 9 alpha tags on 2026-12-23); 13 stable Codex releases in the 30 days to 2026-12-23,
    median gap 1.9 days. A snapshot decays within days; the recurring need, if any, is CI/retainer.
14. **Synthetic fixtures cannot test model-dependent failures.** arXiv 2609.20625 found a
    stub-every-boundary baseline caught none of the mutants cut-point replay caught. If the
    buyer's pain is mostly "the model didn't use the tool correctly", a wire fixture will not
    resolve it; the note's own stop condition covers this.
15. **Platform policy may shrink the pool.** OpenAI's usage policies (effective 2026-11-20)
    require prior review/approval for a "model-access intermediary platform or other service that
    enables third parties to directly access OpenAI models". This may formalize or chill small
    gateways.
16. **The "AI-created problem" treadmill is a moat for no one.** Codex changes shape often, OpenAI
    publishes the requirements, and engine vendors absorb fixes because Codex users are their users.
17. **Opportunity cost.** TareCount is live with a clearer dollar story (recovering overbilling);
    CacheSentry is a stale 0-star repo. Neither alternative is validated, but the compatibility
    review has the weakest unit economics of the three.

## Audit of founder-note assumptions

| Note assumption | Verdict |
|---|---|
| "Technical failure is reproducible at one specific interface" | Confirmed locally and against source. |
| "The business still needs a paying customer" | Confirmed; no public evidence of purchase. |
| "First customer is a small commercial gateway or hosted inference vendor" | Partly supported: small gateways show manual work, but budget concentrates in larger inference vendors and gateways that build internally. |
| "An upgrade recommendation needs a staging test through the buyer's actual route" | Sound, but raises delivery cost and access friction. |
| "At an assumed $100 per loaded engineering hour, five genuinely avoided hours cover the fee" | Circular and below realistic hourly rates; setup/triage makes 8-11h likely. |
| "Proceed when two teams demonstrate a repeated gap beyond existing checks and one pays" | Reasonable gate; one sale at $500 does not prove recurring demand. The note does not say "two paying validations" (Q8's claim is unsupported). |
| "Stop if recorded replay alone covers the buyer's needs" | Likely true for the specific array bug; the pilot must test whether buyers need more. |
| "Stop if failures mostly depend on model decisions a fixture cannot test" | Plausible and unresolved; Chronicle evidence suggests a meaningful fraction. |
| "Cap the effort where staging is inaccessible" | Sound. |

## Evidence that would falsify the bear case

- At least 2 independent teams pay $500 (not discounted, not a favor) within 7 days, or 1 team
  pays $2,500+ for the same review.
- At least 2 teams report the same failure recurring twice in 90 days with no internal or upstream
  fix within a week.
- A buyer states a recorded replay would not cover their need because the failure depends on model
  behavior, not wire shape.
- Cold outreach to 8 teams yields >=2 substantive replies and >=2 agreements to share a trace
  under NDA.
- The review can be delivered in <=5 hours with a reusable harness and a second sale is possible
  without rebuilding it.
- Public OSS issues of this class stay open >30 days with production impact, showing upstream fix
  capacity is insufficient.

## Falsification checklist for the pilot

- If <2 replies, 0 trace shares, or 0 paid commitments at either price -> STOP.
- If recorded replay alone covers every interviewed team's need -> STOP.
- If failures are mostly model-behavior-dependent -> STOP.
- If staging access is refused by all -> STOP the service shape (or pivot to fixture-only).
- If one team pays but cannot name a second release needing the check -> do not build; remain
  services-only.

## Verifier audit of this critique

The independent verifier (`agent-8`) confirmed the bear case's core facts, corrected the SGLang
status (making the "free fix" argument stronger), rejected the "two paying validations" claim,
and found no H-severity fabrication. Residual limitations: no customer interviews, no WTP data,
no full server/GPU run, secondary pricing sources, and incident close-date details not all
re-verified.
