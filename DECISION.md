# DECISION

**Recommendation: TEST A PAID PILOT**

Do not dedicate the next development cycle to building continuous compatibility
infrastructure. Run the seven-day paid validation experiment in `work/PILOT_DESIGN.md`
first.

## Evidence in one page

**Technical claim — confirmed.**
- 14 released Codex CLI binaries against a scripted Responses endpoint plus a real local MCP
  fixture: releases through 0.150.0 emitted `function_call_output.output` as a string; 0.151.0
  through 0.180.0 emitted an array of `input_text` parts. All 42 normal tool calls returned the
  expected marker.
- SGLang v0.5.16's converter rejected the array under its chat schema (18/42 preserved; 24
  schema rejections); v0.5.23 flattened it (42/42). Independent fresh-npm reproduction matched
  the supplied SHA-256 hashes and results.
- SGLang later fixed this: PR #38690 merged 2026-09-12 (released v0.5.20); media preservation
  followed in PR #52650 (merged 2026-12-01, v1.0.1). The narrow PR #33990 was closed unmerged;
  broader Codex compatibility PR #35216 remains open.
- The v0.5.23 flattening is itself lossy: joins text parts with an empty separator and drops
  `input_image`/`input_file` parts.

**Commercial claim — challenged, and the decisive variable is unmeasured.**
- 31 public compatibility incidents confirm a recurring failure class (namespaced tools,
  silent dropping, array/string tool output), but no public evidence shows any organization
  paying for compatibility review.
- Existing tools cover slices: Kong tests Claude Code hourly (one agent, latest-only); LiteLLM
  built an internal matrix (PRD closed as not planned); CompatCanary runs 7 live probes;
  Open Responses runs 10 browser/HTTP tests plus CLI WebSocket tests; MCP conformance covers
  the MCP protocol only; Codex's own tests encode arrays as expected.
- Cheap substitutes catch the specific case: an 18-line schema check in 0.73 s; a recorded
  replay plus assertions in hours; CI cost ~$0.60/month at 20 runs.
- Buyer pool is small and consolidating (~12 gateways, ~18–22 inference providers, a handful of
  observability vendors); funded incumbents build internally.
- Maintenance economics are labor-heavy: plausible 576-cell matrix = 96 h/sweep; ~$615/mo weekly
  to ~$4,300/mo daily CI; ~2.5 FTE = $31k–$52k/mo; total $5k–$60k/mo. A $500 review with 8–11
  hours of delivery is below cost at $100/hour.
- Bottom-up serviceable market: ~$9k–$40k/yr across 50–300 firms, ~$245k/yr in a generous
  1,000-firm case; $1M ARR needs ~830 subscribers at $100/mo or ~2,000 reviews/year.
- Defensibility is weak: copyable artifact, public data, free trackers (agentbreakingchanges,
  apiwatch, breakwatch), bundling by gateways/observability vendors, standards bodies, and
  OpenAI's model-access intermediary approval policy.

## What the recommendation means

The pilot is a zero-build test of willingness to pay: 8 commercial teams, personalized outreach,
two historical incidents reproduced locally under NDA, one fixed-scope review at $500, and one
$2,500 anchor probe. Success requires:
1. Two independent teams demonstrate a repeated gap beyond their existing checks.
2. At least one pays $500 without discount.
3. Delivery fits ≤5 execution hours and ≤2 setup hours.
4. A buyer names a second release or a recurring need.
5. Recorded replay alone does not cover the need.

If any kill criterion in `work/PILOT_DESIGN.md` is hit (<2 replies, 0 trace shares, 0 paid
commitments, replay alone sufficient, model-dependent failures, inaccessible staging), end the
investigation.

## Verification statement

- Local reproduction (`verify.py`, fresh npm binaries, `check_adapter.py`, `replay.py`) passed.
- Upstream source hashes matched; converter call path confirmed by source inspection.
- 31 public incidents verified from GitHub pages; one read-only adversarial verifier audited the
  claims and returned 20 corrections, all resolved in `work/VERIFICATION_RESOLUTION.md`.
- No paid inference, no customer contact, no private accounts, no publishing, no external repo
  changes, no product development.
- No `GOAL.md` existed in the supplied workspace; acceptance criteria were reconstructed from the
  assignment prompt and recorded in `work/STATE.md`.
- Residual limitations: no willingness-to-pay data, no customer interviews, no full inference
  server/GPU run, one synthetic text-only MCP tool, no model behavior, several secondary pricing
  sources, founder note not present on disk.
