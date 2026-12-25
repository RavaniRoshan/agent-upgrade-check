# Technical feasibility and maintenance economics

All dollar figures are estimates from public list prices and stated assumptions; no vendor
quotes or customer data were used.

## Harness requirements

- Real client binaries: Codex npm package per platform is ~441-460 MB extracted for a pair;
  GitHub release assets range 121.7 MB (aarch64-darwin) to 348.0 MB (aarch64-windows).
- A scripted Responses endpoint plus a local MCP fixture (the supplied kit) is sufficient for
  wire-level tool-call tests. Codex's own integration tests use `wiremock` and scripted SSE.
- OS-specific sandboxes: Seatbelt on macOS, bubblewrap+seccomp on Linux, process isolation on
  Windows; deny-read globs are enumerated at process start, so late-created files remain readable.
- Secret isolation is nontrivial: Microsoft Threat Intelligence documented Claude Code GitHub
  Action secret exposure (2026-06-05); a Docker Sandboxes flaw leaked AI API keys via third-party
  agent kits. A service handling provider keys inherits this risk.
- Licensing:
  - Codex CLI Apache-2.0; OpenAI does not accept external PRs, so harness changes cannot be
    upstreamed into Codex.
  - Claude Code proprietary; binary must not be modified; each end user must authenticate with
    own credentials; paying/reselling/intermediating Claude usage is prohibited. A permissible
    shape is customer-hosted, customer-keyed, or report-only.

## Release cadence (as of 2026-12-24)

| Component | Cadence / count | Source |
|---|---|---|
| `@openai/codex` | 7,253 npm versions, 227 stable since 2025-04-16; ~5 releases/day incl. alphas; at least 9 `0.181.0-alpha` tags on 2026-12-23 | registry.npmjs.org/@openai/codex; GitHub releases |
| Claude Code | 592 npm versions since 2025-02-24 (~27/month) | registry.npmjs.org/@anthropic-ai/claude-code |
| OpenCode | 12,268 npm versions since 2025-05-31 | registry.npmjs.org/opencode-ai |
| LiteLLM | 100 releases 2026-11-11..2026-12-23 (~2.4/day) | GitHub releases |
| SGLang | 66 releases; v1.0.1 released 2026-12-22 (tag commit 2026-12-18) | GitHub releases / local git |
| vLLM | v0.35.0 2026-12-08; two-week cadence since Nov 2025 | vllm.ai blog |
| MCP spec | five dated revisions 2024-11-05..2026-07-28; 2026-07-28 removes sessions/initialize | nhimg.org tracker (secondary) |

## Matrix size

Plausible continuous scope: 4 clients x last 3 versions x 3 OS/arch x 4 servers x 2 server
versions x 2 MCP eras = **576 cells**. At 10 minutes per cell: 5,760 runner-minutes = **96
hours per full sweep**.

## Cost model

GitHub-hosted runner rates: Linux 2-core $0.006/min, Linux 1-core $0.002/min, Windows 2-core
$0.010/min, macOS $0.062/min. Public repos: standard runners free.

- 576 cells x 10 min = 5,760 min; one-third macOS: 1,920 min x $0.062 = $119.04; 3,840 min x
  $0.006 = $23.04; total ~$142/week -> **~$615/month weekly**, **~$4,300/month daily**.
- Self-hosted Linux (Hetzner CX23 EUR 5.99/mo, CX33 EUR 8.99, CX43 EUR 16.49, CPX22 EUR 19.99)
  is far cheaper for Linux cells; macOS still needs hosted or Mac hardware.
- Binary storage: ~227 stable Codex versions x several platforms x ~150 MB = a few hundred GB;
  tens to ~$100/month at $0.25/GB-month, less on object storage.

Labor dominates:

- Assumption: 2.5 FTE for harness/adapter development, triage, on-call.
- Blended fully loaded cost: $12.5k/month (mid-market) to $21k/month (US senior).
- Labor: **$31k-$52k/month**; 85-95% of total.
- Total: **~$5k-$60k/month** across thin scope/cheap labor/weekly sweep to broad scope/US
  team/daily sweeps/live-model smoke tests.
- Triage anchor: vLLM's CI-analyzer bot drafts ~1.5 auto-revert PRs/day with correct failure and
  culprit ~70% of the time; a human still reviews. Auto test selection, flaky quarantine,
  exit-code handling, and infra detection remain unsolved even there.

## Model-dependence

- A stubbing study (arXiv 2609.20625, "Chronicle: Cut-Point Replay for Regression Testing of LLM
  Agents") found that a baseline stubbing every model boundary caught none of the mutants that
  cut-point replay caught. Scripted fixtures systematically miss some failures.
- SGLang has separate tests for image-bearing tool output on multimodal vs text-only models, so
  the same wire payload has different correct outcomes per served model.
- vLLM's CI treats correctness as unobservable from unit tests alone and runs separate nightly
  accuracy/performance/BFCL layers across 17 model-hardware recipes.

## Feasibility verdict

- **One pinned pair + one payload shape:** feasible in hours to 1-3 engineer-days.
- **Continuous multi-client, multi-version, multi-gateway, multi-OS matrix:** technically
  feasible, but labor-heavy, triage-heavy, secret-sensitive, and exposed to model-dependent
  failures that fixtures cannot reproduce.
- The marginal cost of a $500 one-off review (8-11 h total at $100/hr = $800-1,100) exceeds the
  price unless templated and setup is under ~2 hours.
