# Agent Upgrade Check — Research

Repository: `https://github.com/RavaniRoshan/agent-upgrade-check` (private).

Research snapshot (2026-12-24) on whether continuous compatibility infrastructure for AI coding
agents, inference providers, model gateways, and MCP integrations is worth the next development
cycle.

## Decision

**TEST A PAID PILOT** — see [`DECISION.md`](DECISION.md). The technical failure is real and
reproduced locally; the commercial case is unproven. Run the seven-day paid validation before
building anything.

## Contents

- [`DECISION.md`](DECISION.md) — one-page recommendation and evidence summary.
- [`research/agent-upgrade-check.md`](research/agent-upgrade-check.md) — full report: findings by
  sub-question, analysis, disagreements and open questions, full source list, appendices.
- [`work/`](work/) — durable state and supporting papers:
  - `STATE.md` — phase-by-phase research record and verification status.
  - `incidents_verified.md` — 30-row public incident table (plus SGLang #33867 in the report).
  - `subagent_reports/` — eight question-specific research reports.
  - `PILOT_DESIGN.md` — measurable seven-day paid validation experiment.
  - `PROSPECTS.md` — ranked desk-research prospect list (none contacted).
  - `ECONOMICS.md`, `RISKS.md`, `CRITIQUE.md`, `ALTERNATIVES.md`.
  - `VERIFICATION_RESOLUTION.md` — 20 adversarial-verifier issues and their resolutions.
  - `findings_for_verification.md` — pre-verification claim list.
- [`agent-upgrade-replay/`](agent-upgrade-replay/) — supplied reproduction kit, plus SHA-verified
  upstream SGLang files (`upstream/`) and reproduced adapter/control outputs.
- [`experiments/`](experiments/) — local experiment scripts and small outputs. Large artifacts
  (client binaries, npm metadata, cloned repositories) are excluded from git; see
  [`experiments/README.md`](experiments/README.md).

## Reproducing the core result

```bash
cd agent-upgrade-replay
python3 verify.py
```

Expected: `Panel complete. 14 releases, 180 local sessions, 42 tool results, 4 format controls.`
SGLang v0.5.16 `{'preserved': 18, 'schema_reject': 24}`; v0.5.23 `{'preserved': 42}`.
The local Python environment used pydantic 2.13.4 and zstandard 0.25.0 (not committed).

## Scope and constraints

Public research and isolated local synthetic experiments only. No paid model inference, no customer
contact, no private accounts, no publishing, no external repository changes, and no product
development were performed. All source URLs are in the report. The assignment referenced `GOAL.md`,
which was not present in the workspace; reconstructed acceptance criteria are in `work/STATE.md`.
