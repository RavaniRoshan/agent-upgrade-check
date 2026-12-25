# Agent Upgrade Check — Deep Research Report

**Date:** 2026-12-24
**Decision question:** Is continuous compatibility infrastructure for AI coding agents, inference
providers, model gateways, and MCP integrations a commercially viable opportunity worth the next
development cycle?
**Recommendation:** **TEST A PAID PILOT** — do not build a platform yet. See `DECISION.md`.

---

## Executive summary

The technical failure is real and independently reproducible. In a panel of 14 released Codex CLI
binaries, releases through 0.150.0 sent `function_call_output.output` as a string and releases from
0.151.0 through 0.180.0 sent an array of `input_text` parts; SGLang v0.5.16's Responses-to-chat
converter rejected the array under its chat schema (18 of 42 tool results preserved) while v0.5.23
flattened it (42 of 42), and a fresh npm reproduction matched the supplied hashes and outputs.

The commercial case is not established. The array bug was fixed upstream in SGLang by PR #38690
(merged 2026-09-12, released in v0.5.20), with media preservation following in PR #52650
(2026-12-01, v1.0.1); 31 public incidents confirm a recurring failure class, but no public evidence
shows any organization paying for compatibility review, and existing free or bundled tools cover
significant slices. A cheap recorded replay plus an 18-line schema test catches the specific
case in under a second, while a credible continuous matrix implies roughly 2.5 FTE and $5k–$60k
per month against a buyer pool of dozens of firms and a bottom-up serviceable market of roughly
$9k–$40k per year.

The evidence does not support building a narrow v1 today, and it also does not justify abandoning
the thesis without testing the one unmeasured variable: willingness to pay. The recommendation is
a zero-build, seven-day paid pilot with eight named prospects, a $500 fixed-scope review, and
explicit kill criteria. Proceed to a narrow v1 only if two independent teams show a repeated gap
beyond their existing checks and at least one pays without discount.

---

## Scope, method, and limitations

**Inputs.** The supplied kit (`agent-upgrade-replay/`) contained the founder note's experiment,
14 Codex release observations, SGLang adapter slices, and verification scripts. The assignment
referenced `GOAL.md`; no such file exists in the workspace, the kit, or the project directories
searched. Acceptance criteria were reconstructed from the assignment prompt and documented in
`work/STATE.md`. This is a stated gap in this report.

**Method.**
1. Independent local verification of the supplied experiment: hashes, `verify.py`,
   `check_adapter.py`, `controls.py`, fresh npm binaries, real MCP fixture.
2. Eight parallel research subagents covering incidents, competitors, cheaper alternatives,
   customers, feasibility/economics, defensibility, pricing/market, and the bear case.
3. Independent local experiments: SGLang git history, fidelity of the v0.5.23 flattening,
   negative-claim reproduction (Codex 0.142.5/0.143.0), competitor repository inspection, and a
   minimal cheap-alternative check.
4. One read-only adversarial verifier checked every priority claim against primary sources and
   returned 20 corrections; all were resolved or carried as limitations
   (`work/VERIFICATION_RESOLUTION.md`).

**Constraints.** No paid model inference, no customer contact, no private accounts, no publishing,
no modification of external repositories, no commercial product development. All experiments are
local and synthetic.

**Limitations.**
- No customer interviews or willingness-to-pay measurement; all demand evidence is desk research.
- The kit evaluates an isolated converter plus Pydantic schema slice, not a full SGLang server or
  GPU inference; the real server path was confirmed by source inspection (request construction
  calls the same converter before `ChatCompletionRequest` validation) and by the public #33867
  report, but no end-to-end server was deployed.
- One text-only MCP tool, historical versions, synthetic messages. The 24 schema rejections are
  repeated observations of one mechanism, not 24 incidents.
- Model behavior is not exercised: the mock always ends with `OK`, including after unsupported
  calls.
- TAM, staffing, and price figures are estimates with stated assumptions; several pricing points
  come from secondary aggregators.
- The founder note itself is available only as quoted in the assignment prompt, so note-internal
  claims could not be independently inspected.
- Incident states and dates come from public GitHub pages; the verifier sampled issues and did not
  individually re-verify every close date or quoted comment.

---

## Background and key terms

- **Responses API / Chat Completions.** OpenAI's newer `/v1/responses` shape and the older
  `/v1/chat/completions` shape. A gateway or inference server often translates one into the other.
- **`function_call_output`.** The Responses item that carries a tool's result back to the model.
  In the tested Codex releases it changed from a plain string to an array of content parts.
- **`input_text` vs `text`.** Content-part labels: Codex 0.151.0 emits `{"type":"input_text"}`;
  the chat schema in SGLang v0.5.16 expects `{"type":"text"}`. The mismatch is a representation
  error, not a content error.
- **MCP (Model Context Protocol).** A protocol for agents to discover and call external tools.
  It has its own dated spec revisions and a conformance suite.
- **Gateway / model router.** A service between the agent and model providers (LiteLLM, Bifrost,
  Kong, Vercel AI Gateway, OpenRouter, TrueFoundry, Cloudflare AI Gateway, etc.) that chooses
  models, manages cost, or provides enterprise controls.
- **Hosted inference / neocloud.** A vendor serving models behind an API (Fireworks, Baseten,
  Together, etc.), often exposing an OpenAI-compatible or Responses endpoint.
- **Version skew.** Independently released components (agent client, gateway, inference server,
  MCP server) change their wire formats on different schedules; a pair that passed yesterday can
  fail after one side updates.

---

## Findings by sub-question

### Q1. What public incident evidence exists (2025–2026)?

**All seven founder-note citations are real** and resolve to primary GitHub items: SGLang #33867,
vLLM #46737, llama.cpp #23229, Codex #31748, Dynamo #14804, Grafana ai-sdk #1291, and OmniRoute
#14034. Twenty-four additional incident/PR items were checked and recorded in
`work/incidents_verified.md` (30 rows); with SGLang #33867 above, the combined set is 31 unique
items including all seven founder citations.

Representative incidents:

| Item | Date / state | What failed |
|---|---|---|
| SGLang #33867 | opened 2026-08-06; closed by inactivity bot 2026-10-06 | `/v1/responses` 400 when `function_call_output.output` is an array; reporter named the converter |
| vLLM #46737 | opened 2026-06-25; closed 2026-07-06 | Codex namespace tools flattened to function names -> unsupported call |
| llama.cpp #23229 | opened 2026-05-17; closed by stale bot 2026-07-04 | `tools[].type = "namespace"` silently dropped; MCP tools unusable |
| llama.cpp #30859 | open, 2026-10-20 | unrecognized `additional_tools` item aborts every recent Codex request |
| vLLM #69459 | open, 2026-11-23 | Codex code-mode `exec` custom tool silently dropped |
| SGLang #42110 | open, 2026-10-01 | replayed Codex turn split into three assistant blocks (silent semantic corruption) |
| Bifrost #10709 | open, 2026-12-02 | bridge omits `instructions`, ~5,000 extra input tokens |
| LiteLLM #17507 | closed 2025-12-18 | bridge does not transform tool-output content types; multimodal tool results 400 |
| LiteLLM #57184 | open, 2026-12-08 | Claude Code auto mode `safeguards` rejected by Copilot `/v1/messages` |
| opencode #55936 | closed 2026-10-17 | `content: null` and array/string mix cause 400 on Cloudflare Workers AI |
| opencode #58648 | open, 2026-10-24 | empty tool set serializes as `"tools": []`, strict upstreams 400 |
| Claude Code #21136 / #19882 | closed 2026-07-09 / 2026-03-11 | MCP tool names over 64 chars -> 400 / tool search failure |
| Gemini CLI #19599 | closed 2026-05-21 | sub-agents fail "Invalid tool name" with MCP tools |
| Codex #42088 | open, 2026-09-01 | `function_call_output` without `call_id` fails strict upstreams |
| Codex #62562 | open, 2026-11-19 | Multi-Agent V2 unreadable worker messages via third-party Responses gateway |
| Codex #31748 | opened/closed 2026-07-09 | 0.143.0 duplicated namespace into tool name; closed as duplicate of at least five other reports |

**Patterns.**
- Namespaced tools are the most repeated fault across vLLM, llama.cpp, SGLang, and Codex itself.
- The dominant failure mode is **silent dropping** (200 response, tool disappears) rather than a
  loud error, which makes detection harder.
- Failures go in both directions: servers mis-handle agent output, and agents produce malformed
  requests.
- Array-vs-string tool output recurs across SGLang, opencode, LiteLLM, and llama.cpp.
- Many issues are closed by staleness bots, not fixes, so their true incidence is invisible.

**Important correction.** Q1 initially reported that SGLang #33867 "was never fixed, only
abandoned." That is wrong. The narrow fix PR #33990 was closed unmerged, but the broader PR #38690
merged 2026-09-12 and added `_flatten_tool_output`; the fix shipped in v0.5.20 (2026-09-18).
Media preservation followed in PR #52650 (merged 2026-12-01, v1.0.1). Broader Codex work
(custom tools, namespace tools, `agent_message`) remains open in PR #35216.

**Frequency and severity.** Severity is high when hit (the conversation dies on a 400 or the tool
silently disappears). Recurrence is well supported across at least eight projects. No public
denominator exists for rate per release or per vendor. This is a structural, ongoing failure
class, not a one-off.

**Confidence:** High for existence and shape (every incident fetched from GitHub); medium for
frequency and market impact (no denominator).

---

### Q2. What existing products and substitutes cover this space?

The market is **layered, not unified**. No public product combines real coding-agent binaries,
multiple agent versions, multiple gateways, and multiple inference-server versions in one
compatibility matrix.

| Product / project | What it covers | What it misses | Price |
|---|---|---|---|
| **Kong AI Gateway Claude Code tests** | Real Claude Code CLI, hourly `latest`, 4 provider modes, mock model; tool calls/sub-agents; header/body forwarding | One agent; Claude Code/Messages path; latest-only; latest gateway image only; no Codex/Responses matrix | Bundled commercial |
| **LiteLLM Claude Code matrix / PR gate** | Real headless CLI, 3 models, daily cron, PR gate (#26479) | One agent, one gateway; PRD #26476 closed as not planned; internal | Internal |
| **Bifrost provider harness** | 725-request, 12-folder Postman/newman suite; drop-in routes; per-provider coverage | No agent binaries; config CLI tests only cover setup | Bundled commercial |
| **CompatCanary** | 7 live HTTP probes: model discovery, chat, chat streaming, forced tool call, strict JSON schema, Responses, Responses streaming; GitHub Action | No agent binary; no MCP; no version matrix; no `function_call_output` test; 7 probes total | Free / MIT |
| **Open Responses acceptance** | 10 browser/HTTP tests (incl. 2 compaction) + CLI-only WebSocket tests; spec v2026-04-24 | No agent binary; tool test checks `function_call` output only | Free / open spec |
| **MCP conformance** | Official suite, v0.2.0 (2026-12-17); spec revisions 2025-03-26..2026-07-28; runs client as command | MCP only; no model API path | Free (license in transition MIT -> Apache-2.0) |
| **swiss-ai model-compatibility-suite** | 90 test functions (77 in suites), Chat Completions `role: tool`, `--record-responses` | No `/v1/responses` or `function_call_output` cover | Free / Apache-2.0 |
| **Codex's own WireMock tests** | `codex-rs/core/tests/common/responses.rs` (~1,949 lines); `function_call_output` helpers; invariants | Encodes arrays as expected; checks client shape, not server rejection | Internal |
| **Promptfoo / LangSmith / Braintrust / Confident AI / Weave** | Prompt, agent, RAG, and model evals; tracing; red teaming | Output-quality evals, not wire conformance | $0–$2,000/mo |
| **Pact/PactFlow, WireMock, Checkly, Datadog, Grafana, Postman** | Contract testing, record/replay, synthetic monitoring | Generic; requires hand-built AI-specific assertions | $0–$127/mo typical |

**Closest substitutes.** Kong has the most credible real-agent testing, but for one agent, one
protocol family, latest-only, against a mock model. LiteLLM built a real-CLI matrix internally but
closed the PRD as not planned. CompatCanary is cheap and CI-ready but self-authored probes with no
agent binary, MCP, or version matrix. Codex's own tests cannot see a downstream schema rejection.

**Gap.** A test that drives the real Codex client (or replays its exact request body) across
client versions and gateway/server versions would catch the founder's case; none of the surveyed
tools does both across versions. That gap is real but narrow, and a recorded replay closes it
cheaply (see Q3).

**Confidence:** Medium. Inventory and most prices are sourced; current production status of
LiteLLM's matrix, PactFlow/Swagger pricing, W&B Weave Pro pricing, and full Open Responses
tool-result coverage are unconfirmed.

---

### Q3. What cheaper alternatives exist, and do they work?

| Alternative | Covers the 0.150.0 -> 0.151.0 array change? | Effort / cost |
|---|---|---|
| Version pinning | Only if the pinned pair was tested; no detection of new clients | Near zero |
| Recorded request replay (WireMock / custom) | Yes, with a `function_call_output` array and content assertion | ~1–3 engineer-days for one pair; CI ~$0.03 per 5-min Linux job |
| Schema/converter unit test | Yes: `experiments/minimal_check.py` (18 LOC) catches accept vs `schema_reject` in 0.73 s | Hours |
| Gateway normalization | Depends on gateway; hides variance for that route | Product feature |
| Canary / weighted rollout | Detects breakage after users hit it; limits blast radius | Product feature |
| Status page | No detection | Monitoring fee |
| CompatCanary / Open Responses / MCS / MCP conformance | No for the specific tool-result array test (see Q2) | Free |

**Controlled local finding.** Existing open-source suites did not catch this exact bug:
- CompatCanary has no `function_call_output` test.
- MCS uses Chat Completions `role: tool`, not `/v1/responses`.
- Open Responses' tool-calling test verifies `function_call` output only.
- Codex's own tests encode `input_text` arrays as expected; `validate_request_body_invariants`
  only checks call_id/orphan pairing, never whether a downstream schema accepts the array.
- SGLang v0.5.16's test suite had one `function_call_output` test using a string; it could not
  catch the array. (Main branch now has 46 tests; v1.0.1 has 34 and covers media parts.)

**Cost.** GitHub Actions Linux 2-core is $0.006/min -> $0.03 per 5-minute job -> ~$0.60/month at
20 runs. The full substitute stack is roughly $0–$130/month in list prices, plus engineer time for
assertions.

**When a paid review adds value.** A certified matrix across many cells; proprietary clients;
silent semantic corruption; evidence for a customer/SLA/security review; a maintained history of
known breakages. It adds little when one pinned pair is enough or a recorded replay covers the
case.

**Confidence:** Medium — practices and confirmed test gap are sourced; engineer-hours and
willingness to pay are not public.

---

### Q4. Who bears the cost, and which segments have budget and incentive?

| Segment | Pain | Budget | Incentive to buy external | Verdict |
|---|---|---|---|---|
| **Hosted inference / neoclouds** (Fireworks, Baseten, Together, NVIDIA NeMo Relay) | High — every coding-agent customer converting is inference revenue; Codex namespace and Responses quirks are product blockers | High — Fireworks $1.505B Series D at $17.5B; Baseten $13B Series F and later $3B at $30B reported | Strong — compatibility is a direct sales blocker; already hand-maintain docs/gateways | **Best first buyer profile**, but likely to build in-house |
| **Gateways / model routers** (LiteLLM, Bifrost, Kong, Vercel, TrueFoundry, Cloudflare, OpenRouter) | High — translation and version cliffs are their core product; many have public manual matrices | High — LiteLLM $24.7M raise and >$25M ARR; OpenRouter ~$140M annualized; Portkey acquired by PANO | Moderate — treat compatibility as core competency; prefer build or bundle | **Viable**, but sell to release lead, not product |
| **Enterprise platform / DevEx teams** | Medium — gateway rollout pain; one-time qualification | High | Low for recurring — likely bundle through SI/support | Not first buyer; possible one-off assessment |
| **Coding-agent vendors** (OpenAI, Anthropic) | They are the source of churn, not the victim | High | Low — publish requirements, prefer lock-in | Not a buyer; they define the spec |
| **MCP / tool vendors** | High — SineFrame M3 found 5 of 10 MCP features splitting Claude Code 2.1.287 and Codex 0.162.0; ~28 similar issues | Low — mostly small teams | Low | Self-serve/bundled only |
| **Observability / security vendors** (Langfuse, LangSmith, NeMo Relay) | Medium-high — pinned integrations and version support burden | Moderate | Moderate — already build integrations; may buy fixtures/CI | Partner or bundle channel |

**Evidence of internal build (substitute for purchase).**
- Kong checks Claude Code `latest` hourly in four provider modes against a mock model; latest AI
  Gateway image only; no bedrock/vertex; no public price.
- LiteLLM's PRD for a Claude Code compatibility matrix (#26476) was closed as not planned; the
  CircleCI PR gate implementation (#26479) was closed.
- Bifrost maintains a 725-request provider harness and CLI configuration tests.
- Vercel runs a proprietary `/codex/v1` endpoint and documents version cliffs ("Codex 0.160.1
  through 0.165.0 load no models at all when the line is set").
- TrueFoundry maintains a per-tool base-URL matrix for 15+ agents by hand.
- LiteLLM's docs state: "There is no Codex compatibility matrix at this stage so you'll want to
  check the other features on your route prior to rollout." (This quote is on the client-setup
  overview page.)

**Desk-research shortlist (12; none contacted):** Fireworks AI, Baseten, LiteLLM/BerriAI,
TrueFoundry, Together AI, Vercel AI Gateway, Kong, Bifrost, Langfuse, NVIDIA NeMo Relay,
Cloudflare AI Gateway, OpenRouter. Full evidence table in `work/PROSPECTS.md`.

**Confidence:** Medium. Integration burden is well sourced; no company publicly said it would buy,
and no public budget line item or RFP for gateway qualification was found.

---

### Q5. Technical feasibility and maintenance economics

**Harness requirements.**
- A scripted Responses endpoint plus local MCP fixture is sufficient for wire-level tests; the
  supplied kit does this. Codex's own integration tests use WireMock and scripted SSE.
- Real client binaries are large: GitHub assets range 121.7 MB (aarch64-darwin) to 348.0 MB
  (aarch64-windows); the extracted pair used here was ~441/460 MB.
- Behavior differs by OS (Seatbelt on macOS, bubblewrap+seccomp on Linux, Windows isolation).
- Secrets are a real risk: Microsoft Threat Intelligence documented Claude Code GitHub Action
  secret exposure (2026-06-05); a Docker Sandboxes flaw leaked AI API keys via third-party agent
  kits. A service handling provider keys inherits this liability.
- Licensing: Codex is Apache-2.0 (OpenAI does not accept external PRs). Claude Code is proprietary
  (`SEE LICENSE IN README.md`): must not modify the binary, must not remove auth, each user must
  authenticate with their own credentials, and paying for/reselling/intermediating Claude usage is
  prohibited. A permissible shape is customer-hosted, customer-keyed, or report-only.

**Release cadence (2026-12-24).**
- `@openai/codex`: 7,253 npm versions, 227 stable since 2025-04-16; ~5 releases/day incl. alphas;
  at least 9 `0.181.0-alpha` tags on 2026-12-23.
- Claude Code: 592 npm versions since 2025-02-24 (~27/month).
- OpenCode: 12,268 npm versions since 2025-05-31.
- LiteLLM: 100 releases 2026-11-11..2026-12-23 (~2.4/day).
- SGLang: 66 releases; v1.0.1 released 2026-12-22 (tag commit 2026-12-18).
- vLLM: v0.35.0 2026-12-08; two-week cadence since Nov 2025.
- MCP: five dated revisions 2024-11-05..2026-07-28; the 2026-07-28 revision removes sessions and
  the `initialize` handshake, creating modern/legacy/dual-era matrices.

**Matrix size and cost.**
- Plausible scope: 4 clients × 3 versions × 3 OS/arch × 4 servers × 2 server versions × 2 MCP eras
  = **576 cells**; at 10 min/cell = **96 hours per full sweep**.
- GitHub runner rates: Linux 2-core $0.006/min, Linux 1-core $0.002, Windows 2-core $0.010, macOS
  $0.062. A 576-cell sweep costs ~$142/week (~$615/month weekly) or ~$4,300/month daily.
- Self-hosted Linux is far cheaper (Hetzner CX23 EUR 5.99/mo, CX33 EUR 8.99, CX43 EUR 16.49,
  CPX22 EUR 19.99); macOS still needs hosted or Mac hardware.
- Labor dominates: 2.5 FTE at $12.5k–$21k/month blended = **$31k–$52k/month**; labor is 85–95% of
  total; total **$5k–$60k/month** across thin/cheap/weekly vs broad/US/daily/live-model scope.
- Triage anchor: vLLM's CI-analyzer bot drafts ~1.5 auto-revert PRs/day with correct failure and
  culprit ~70% of the time; a human still reviews. Auto test selection, flaky quarantine, better
  exit-code handling, and infra-issue detection remain unsolved even there.

**Model dependence.** arXiv 2609.20625 ("Chronicle: Cut-Point Replay for Regression Testing of LLM
Agents") found that stubbing every model boundary caught none of the mutants that cut-point replay
caught. SGLang has separate tests for image-bearing tool output on multimodal vs text-only models,
so the same wire payload has different correct outcomes per served model. vLLM's CI treats
correctness as unobservable from unit tests alone and runs separate nightly accuracy/performance/
BFCL layers across 17 model-hardware recipes.

**Verdict.** One pinned pair is feasible in hours to 1–3 engineer-days. A continuous multi-client,
multi-version, multi-gateway, multi-OS matrix is technically feasible but labor-heavy,
triage-heavy, secret-sensitive, and exposed to model-dependent failures fixtures cannot reproduce.

**Confidence:** Medium. Cadence, sizes, licensing, and runner prices are sourced; monthly cost
rests on stated staffing/scope assumptions; the fraction of failures needing live models is unknown.

---

### Q6. Defensibility and long-term strategic risk

**Weaknesses.**
1. **Copyable artifact.** The kit is 638 LOC; a replay harness plus schema assertions is hundreds
   of lines. OGX auto-generates its provider matrix from integration-test recordings.
2. **Public data.** Release feeds, OpenAPI diffs, deprecation tables, changelogs, and GitHub issues
   are public. `agentbreakingchanges.com` covers 23 coding agents daily; `apiwatch` tracks 37 OpenAI
   changes; `breakwatch.ai` advertises an OpenAI changelog updated every few hours and gates its
   radar (HTTP 402). Public incident history has no network effect because it is not exclusive.
3. **Bundling.** Vercel AI Gateway includes failover, fallbacks, caching, logs, cost tracking,
   budgets, zero token markup; Cloudflare AI Gateway includes retries, fallback, logging,
   analytics, caching, rate limits on all plans; Kong tests Claude Code hourly; LiteLLM maintains
   its own matrix; Langfuse and NeMo Relay ship version-pinned integrations.
4. **Standards bodies own neutral conformance.** MCP publishes an official conformance suite and
   SDK tiers requiring 100% Tier 1 pass rates; Open Responses publishes a spec and acceptance
   suite; A2A v1.0 has 150+ supporting organizations and cloud integrations; CNCF Kubernetes
   conformance has 90+ certified offerings and yearly recertification. If agent-gateway
   conformance becomes a procurement requirement, a foundation is the natural brand owner.
5. **Buyer concentration and consolidation.** Dozens of firms, not thousands: ~12 gateways,
   ~18–22 inference hosts, a handful of observability vendors. LiteLLM ($24.7M raise, >$25M ARR),
   OpenRouter ($113M at ~$1.3B), Fireworks ($1.505B Series D), Baseten ($13B Series F) can hire;
   Portkey was acquired by Palo Alto Networks (completed 2026-05-29; $117M reported, not in the
   press release).
6. **Platform terms and policy.** Vercel's gateway is governed by provider terms plus Vercel's AI
   Product Terms; no public source explicitly permits or forbids systematic compatibility testing.
   OpenAI's usage policies (effective 2026-11-20) require prior review and approval for a
   "model-access intermediary platform or other service that enables third parties to directly
   access OpenAI models", which can formalize or chill the small-gateway pool.
7. **Churn cuts both ways.** A one-off snapshot decays in days; the recurring need is
   CI/retainer-shaped. The $500 one-off is structurally mismatched to ~5 releases/day.
8. **Upstream fixes.** SGLang fixed the array bug in PR #38690 (2026-09-12) and media in #52650
   (2026-12-01); llama.cpp #23553 closed same-day; vLLM publishes an official Codex integration
   guide. Codex users are inference vendors' users, so OSS maintainers have strong incentive to
   absorb fixes.
9. **Brand is the only candidate moat.** An independent, reproducible incident history cited in CI
   and procurement could become a brand asset, but it requires years of consistent public work and
   has no exclusive data flywheel.

**Bull case (strongest).** Breakage supply is structural and accelerating: dozens of retirements
through 2027 with notices as short as two weeks, daily coding-agent releases, and persistent
implementation gaps under shared specs. A continuously updated, independent incident history with
reproductions and severity could become the neutral reference cited in CI gates and procurement.

**Bear case (strongest).** Public-data aggregation with near-zero copying cost, already replicated
by free and paid trackers and by well-funded gateways/observability vendors in the request path;
neutral conformance brands belong to standards bodies; brand is the only moat and the data is not
exclusive.

**Confidence:** Medium. Bundling, competitor, standards, and churn evidence is strong; what
customers would pay, at what price, and with what sales cycle is unknown.

---

### Q7. Pricing and market size

**Benchmarks (directional; several from secondary aggregators).**

| Benchmark | Price |
|---|---|
| Postman (primary-confirmed annual) | Solo $9/mo annual; Team $19/user/mo annual |
| Checkly | Starter $24/mo annual ($29 monthly); Team $64/mo annual; full stack ~$163/mo |
| PactFlow | Team ~$127/mo monthly or $115.42/mo yearly; free Starter |
| LangSmith | Plus $39/user/mo; free Developer tier |
| Braintrust | Pro $249/mo |
| Confident AI | $200/mo; $2,000/mo |
| Datadog Synthetics | $5 per 10k API runs; $12 per 1k browser runs (secondary) |
| TareCount (adjacent audit) | $2,500 flat; free one-month sample |
| SOC 2 Type II audit | $7,000–$20,000 auditor fees; $25k–$50k first-year all-in |
| API integration consulting listings | $40–$82/hr |
| AI consulting (2026) | $75–$350/hr; specialists $150–$350+ |

**$500 one-off** is plausible as a budget item: about 13 Postman Team seats for a month, 2–6
months of a Checkly/Braintrust team plan, or 2.5 months of Confident AI Starter. But it is
arithmetically circular: five hours × $100/hour = $500 assumes the price and rate it is meant to
justify. With 3–6 setup/triage hours plus 5 execution hours (8–11 total), cost is $800–$1,100 at
$100/hour. $100/hour is also below 2026 AI consulting rates. The review clears only if templated
and setup is under ~2 hours.

**Recurring $50–$150/month** fits the devtool band, but only if positioned as a maintained
failure-case library or release gate; unvalidated.

**Bottom-up TAM/SAM (assumptions explicit).**
- Core buyer universe ~50 firms (12 gateways + 18 GPU/inference + ~20 coding-agent/hosted
  platforms), 20% annual purchase propensity at $500, 30% of those subscribing at $100/mo:
  ~10 one-off buyers ($5,000/yr) + ~3 subscribers ($3,600/yr) = **~$9k/yr**.
- Broadening to ~300 firms at 15% one-off and 5% subscribing: **~$40k/yr**.
- Generous case: 1,000 firms at 25% one-off and 10% subscribing at $100/mo: **~$245k/yr**.
- $1M ARR requires ~830 subscribers at $100/mo or ~2,000 one-off reviews/year.

Adjacent market-size reports (AI gateway $0.88B enterprise value 2025; API testing $1.52B;
synthetic monitoring ~$1.59B; AI inference $113.5B) are directional only and disagree by 3–5x
within categories; they are not used as precise inputs.

**Confidence:** Medium for pricing bands; low for TAM/SAM because propensity, universe size, and
conversion are assumptions with no customer evidence.

---

### Q8. The bear case, falsification tests, and audit of the note

The full bear case is in `work/CRITIQUE.md`. Core points:
1. The technical failure is real, but the free fix shipped (#38690, v0.5.20); llama.cpp #23553
   closed same-day; vLLM publishes a Codex guide; OpenRouter docs accept string or array.
2. OpenAI publishes the gateway qualification checklist free; Codex's own tests cover the client
   side; the server-side fix is a small converter change.
3. Cheap substitutes cover the specific case: 18-line check in 0.73 s; recorded replay in hours;
   CI ~$0.60/month.
4. Buyer pool is small and consolidating; funded incumbents build internally.
5. Base rates are harsh: CB Insights 2026 (431 VC-backed shutdowns; 43% poor PMF, 29% bad timing,
   19% unit economics, 70% ran out of capital); broader startup failure ~75%–90%.
6. The note's funnel is negative at its own assumed rate: 7 days × 8 hours × $100 = $5,600; one
   $500 sale recovers 8.9%; break-even needs 11.2 sales. (The 8h/day figure is an unstated
   assumption; even 2h/day gives $1,400, above one $500 sale.)
7. $100/hour is low for specialist AI infrastructure work; $500 buys only 1.4–3.3 hours at
   $150–$350/hour.
8. TareCount's $2,500 audit is a higher anchor; $500 either undervalues the work or is hard to
   sell.
9. "5 avoided hours" is unsupported: the SGLang reporter diagnosed for free; the fix was small.
10. Trust is the binding constraint: traces trigger NDA/security/customer-data review.
11. Churn makes a one-off snapshot stale; synthetic fixtures cannot test model-dependent failures
    (Chronicle paper).
12. OpenAI's model-access intermediary approval policy may shrink or formalize the buyer pool.
13. Opportunity cost: TareCount is live with a clearer dollar story; CacheSentry is a stale 0-star
    repo (0 stars/0 forks/38 commits; last-commit date unverified).

**Corrections to the initial bear-case draft (from adversarial verification).**
- The note does **not** say "two paying validations" anywhere available; Q8's inconsistency claim
  was unsupported and is removed. The note says "Proceed when two teams demonstrate a repeated
  gap beyond their existing checks and one pays for a review."
- The 7-day × 8-hour arithmetic assumes an unstated 8h/day; label it as an assumption.
- apiwatch tracks 37 OpenAI changes (not 33).
- MCS has 90 test functions (77 in suites), not 31.
- v1.0.1 tag commit is 2026-12-18; release published 2026-12-22.
- LiteLLM's "no Codex compatibility matrix" quote is on the overview page, not the codex_cli page.
- Postman monthly/Enterprise prices are secondary; annual prices are primary-confirmed.
- Portkey's $117M is reported, not in the Palo Alto Networks press release.
- The OpenAI policy term is "model-access intermediary", not "model router/AI gateway".
- Codex stars/open issues are approximate (~139.9k / ~30.7k); at least 9 alpha tags on 2026-12-23.
- PRNewswire URL resolves now; the earlier 404 was transient.
- Open Responses has 10 browser/HTTP tests (incl. 2 compaction) plus CLI-only WebSocket tests.
- MCP conformance license is in transition MIT -> Apache-2.0.

**Falsification evidence (would overturn the bear case).**
- ≥2 independent teams pay $500 (not discounted, not a favor) within 7 days, or 1 team pays
  $2,500+ for the same review.
- ≥2 teams report the same failure recurring twice in 90 days with no fix within a week.
- A buyer says recorded replay would not cover their need because it depends on model behavior.
- Cold outreach to 8 teams yields ≥2 substantive replies and ≥2 trace-sharing agreements.
- Review delivered in ≤5 hours with a reusable harness; second sale without rebuilding.
- Public OSS issues of this class stay open >30 days with production impact.

**7-day test (summary; full plan in `work/PILOT_DESIGN.md`).**
- Days 1–2: identify 8 commercial teams; personalized outreach; no bulk pitches.
- Days 3–4: obtain permission for two teams to run a historical incident locally; compare their
  existing check vs cheap replay; require a known-working and a known-failing case; withhold the
  failing version where possible.
- Days 5–7: if replay helps, offer one fixed-scope review at $500; measure avoided hours and
  delivery time; probe a $2,500 anchor for a release gate.
- **Proceed** only if two teams show a repeated gap beyond existing checks and one pays; **stop**
  if replay alone covers the need, failures are model-dependent, staging is inaccessible, or the
  expense is too small.

**Confidence:** Medium-high on the bear case's factual core; willingness to pay and the note's
funnel remain unmeasured because they are private/local.

---

## Analysis and discussion

### Patterns

1. **The failure class is structural, but individual failures are transient.** Independently
   released clients, gateways, servers, and MCP implementations produce a steady supply of wire
   mismatches; at the same time, the most visible defects are fixed upstream within days to weeks.
   The technical hypothesis is confirmed; the business must be built on the residue that stays
   broken or is expensive to detect, not on one bug.
2. **The upstream absorbs fixes.** SGLang's array bug was fixed by a merged feature PR (#38690),
   not by the narrow fix PR (#33990). llama.cpp #23553 closed same-day. vLLM documents Codex
   integration. Engine vendors have a strong incentive to fix because Codex users are their users.
3. **Gateways normalize and test internally.** LiteLLM, Bifrost, Kong, Vercel, TrueFoundry, and
   ngrok already translate formats, report removed parameters, and run their own harnesses. A
   standalone compatibility vendor competes with the buyer's core engineering team.
4. **Standards cover protocol, not implementation.** MCP has an official conformance suite and SDK
   tiers; Open Responses has a spec and acceptance suite; A2A has broad organizational backing.
   These reduce schema drift but not implementation gaps (OGX shows 103 passing OpenAI features
   for some providers vs 2 for vLLM and 6 for Ollama). Standards make the *checklist* public and
   shift value to implementation-specific, versioned evidence.
5. **Pain and budget are misaligned.** Small gateways feel the pain but have limited budget; large
   gateways and inference vendors have budget but build in-house; MCP vendors have pain but are
   small; agent vendors create the churn and have no incentive to fund an external service.
6. **The proposed product is a service, not software.** The $500 fixed-scope review needs a human
   verdict and custom reproduction. The defensible asset would be a maintained incident history,
   which is public data and therefore hard to own.
7. **Public data undermines exclusivity.** Release feeds, deprecation tables, changelogs, and
   GitHub issues are public. Free and paid trackers already aggregate them. An independent
   incident history could earn brand trust, but not a data flywheel.
8. **Failure modes shift toward model-dependent behavior as wire formats stabilize.** The
   Chronicle paper's mutation result shows scripted fixtures can systematically miss real failures.
   If the buyer's pain is model behavior, a wire-level review addresses only part of it.

### Second-order and third-order effects

- **More agent adoption -> more gateways and neoclouds -> more fragmentation, but also more
  gateway-side normalization and standards.** The number of matrix cells grows, but so does the
  probability that the gateway itself absorbs the conversion. Net effect on external demand is
  ambiguous; the buyer pool does not necessarily grow in sync with agent usage.
- **OpenAI's model-access intermediary approval policy (effective 2026-11-20) may consolidate the
  small-gateway pool.** Fewer, larger approved intermediaries could raise willingness to pay for
  certification by survivors, but also give them more reason and capacity to test internally. It
  may formalize compliance and make a third-party check more valuable if buyers need evidence for
  approval — a possible upside the pilot should probe.
- **Observability and security vendors sit in the request path.** If compatibility testing becomes
  a feature of Langfuse, NeMo Relay, Kong, or Cloudflare, a standalone service is squeezed. The
  more likely successful shape is a partnership or an add-on fixture library, not a horizontal
  platform.
- **Standards maturation.** If MCP and Open Responses converge and gateways adopt them, wire
  mismatches become less frequent; remaining failures are implementation gaps and model behavior.
  The service's addressable surface shrinks at the high end and becomes more like a conformance
  audit.
- **If agent vendors publish their own conformance suites or certification**, the independent
  third-party role weakens. OpenAI already publishes gateway requirements; Anthropic's terms make
  third-party execution of Claude Code legally constrained.
- **Consolidation of gateways** concentrates purchasing into a few enterprise contracts. A solo
  founder cannot serve enterprise procurement cycles; a foundation or an observability vendor can.

### Multiple perspectives

- **Founder.** Deep technical insight and experience getting Codex to work with alternate
  providers; can ask good questions and reproduce failures. No distribution, no public brand, and
  the proposed service requires selling to infrastructure teams that prefer internal builds.
- **Buyer (engineering lead).** Wants to ship and keep customers working. Existing tools: pinning,
  CI contract tests, gateway normalization, vendor docs. Would pay a small fixed fee only if it
  saves a day and provides evidence they can show to a customer or release gate. Trust and NDA
  burden is real.
- **Gateway competitor.** Compatibility is core IP; they have the code, the request path, and the
  incentive to build. They might buy an incident corpus or a fixture library, not an external
  review brand.
- **OSS/maintainer.** Fixes for free; often closes stale issues without a fix (SGLang #33867,
  llama.cpp #23229, opencode #55936's predecessor). The maintainer's fix is the fastest path for
  the buyer; a third-party service can accelerate detection, not the fix.
- **Investor.** A small, services-heavy, copyable product in a market with well-funded incumbents
  and standards bodies. Only attractive if it becomes a neutral, trusted incident corpus/standard
  or a productized CI fixture with recurring revenue.

### Strengths and weaknesses of the evidence

**Strengths.**
- Local reproduction with matching SHA-256 hashes and fresh npm binaries.
- Source-level confirmation of the converter call path and schema.
- 30 primary GitHub incidents, verified dates/states from HTML; verifier sampled and confirmed.
- Adversarial verifier caught the material SGLang-status error and several count/citation errors.
- Funding, cadence, runner pricing, licensing, and policy from primary or near-primary sources.

**Weaknesses.**
- No customer contact, no willingness-to-pay measurement, no interviews.
- No full inference server or GPU run; synthetic messages and one text-only MCP tool.
- No model behavior; fixtures always ended `OK`.
- TAM and staffing are assumptions; several pricing points are secondary.
- The founder note is not on disk; cannot inspect its exact wording beyond the assignment prompt.
- No systematic Reddit/Hacker News community sentiment sample; GitHub issues are the primary
  signal.

### Decision logic: what must be true for a business here?

| Condition | Evidence so far | Status |
|---|---|---|
| Buyers experience frequent, silent compatibility failures not caught by existing checks | 31 incidents; patterns of silent dropping; no frequency denominator | Likely true, magnitude unknown |
| Existing checks are costly enough that an external review saves ≥5 hours | Existing CI/monitoring is cheap; upstream fixes fast; SGLang reporter diagnosed free | Uncertain; often false for one pair |
| Buyers will pay ≥$500, preferably recurring | No public purchase evidence; $500 below cost at 8–11h; TareCount anchor $2,500 | Unknown; must test |
| Delivery cost < price and repeat use exists | 638 LOC kit; pair replay 4.8s; but full matrix 2.5 FTE | Fails at $500 unless templated; unproven at $2,500 |
| Buyer pool large enough and defensible | ~50–300 firms; copyable script; public data; bundling; standards | Weak |

**Bottom line:** the technical hypothesis is confirmed, the commercial hypothesis is challenged on
every axis except the unmeasured willingness to pay. That is precisely the condition for a cheap
paid pilot, not a build.

---

## Conclusions and implications

1. **The technical failure is real and reproducible, but it is neither novel nor durable.** SGLang
   fixed the specific array bug in September 2026 (v0.5.20); media handling followed in December
   (v1.0.1). The broader Codex compatibility PR (#35216) is still open, so more work exists, but it
   is public OSS work.
2. **The proposed continuous platform is not supported by current evidence.** Market size is modest
   at best, buyers prefer internal builds, cheaper substitutes cover the specific case, the
   artifact is copyable, and labor economics are unfavorable at $500.
3. **The only remaining decisive unknown is willingness to pay.** Public evidence cannot answer
   it. A seven-day, zero-build paid pilot can, at low cost, with explicit kill criteria.
4. **If the pilot succeeds, the v1 must be narrow:** one client pair (Codex/Responses), customer-
   hosted or customer-keyed, a maintained incident corpus plus CI fixture, priced at $2,500 per
   release or a recurring retainer, possibly partnered with an observability or gateway vendor.
5. **If the pilot fails, stop.** A negative result is a successful outcome.

---

## Recommendations

### Immediate actions (next 7 days, no product build)

1. **Run the paid pilot** in `work/PILOT_DESIGN.md`: 8 named teams from `work/PROSPECTS.md`,
   personalized outreach, 30-minute screens, two historical incidents reproduced locally, one
   fixed-scope review at $500, one $2,500 anchor probe.
2. **Measure the six numbers:** reply rate, trace shares, repeated-gap confirmations, paid reviews,
   repeat demand, delivery hours. Log every activity and hour.
3. **Respect legal boundaries:** customer-hosted/customer-keyed only; no Claude Code binary
   modification; no reselling or intermediating Claude usage; NDA before traces; no public naming.
4. **Do not write platform code** until a buyer pays and names a second release.

### If the pilot passes

1. Build a narrow v1 for one client pair and one protocol family, with a reusable fixture and
   incident-history report. Customer-hosted, customer-keyed.
2. Price at $2,500 per release or a $500–$1,000/month release-gate retainer; test with the pilot
   buyer before building.
3. Secure an NDA/legal opinion on Claude Code testing; keep Codex-only until clear.
4. Approach one observability/gateway partner (Langfuse, NeMo Relay, Kong, Cloudflare) as a
   distribution channel before considering a standalone brand.

### Further research (only if pilot shows signal)

- Legal opinion on Anthropic terms for any paid Claude Code testing.
- What fraction of compatibility failures require a live model vs a fixture; design a
  cut-point/replay study with a design partner.
- Willingness to pay at $2,500 vs $500, and recurring vs one-off.
- Buyer-universe size: how many commercial teams actually advertise Codex/Claude Code support with
  a staging route.
- Effect of OpenAI's gateway-approval policy on the small-gateway pool.
- Whether standards bodies (MCP/Open Responses) or gateways absorb the remaining compatibility
  testing.

---

## Disagreements and open questions

### Resolved during verification (details in `work/VERIFICATION_RESOLUTION.md`)

- **SGLang fix status:** corrected — array fix merged in #38690 (v0.5.20), media in #52650
  (v1.0.1); #33990 closed unmerged; #35216 open.
- **Founder-note inconsistency:** Q8's "two paying validations" claim is unsupported and removed.
- **Counts/dates:** apiwatch 37; MCS 90 test functions (77 suites); SGLang main 2,185 lines/46
  tests (v1.0.1 1,702/34); v1.0.1 tag commit 2026-12-18 / release 2026-12-22; at least 9 Codex
  alpha tags on 2026-12-23.
- **Citations:** LiteLLM quote on overview page; OpenAI checklist wording "Record evidence for
  each deployed combination of client, gateway, and model"; OpenAI policy term "model-access
  intermediary"; Postman annual prices primary; Portkey $117M reported only; PRNewswire URL
  resolves; Open Responses 10 browser/HTTP tests plus CLI WebSocket tests; MCP conformance
  license transition; Codex counts approximate; CacheSentry last-commit date unverified.

### Open questions

1. **Willingness to pay.** Unmeasured. No public evidence any organization bought a coding-agent
   compatibility review.
2. **Buyer-universe size.** Public lists index ~12 gateways, ~18–22 inference providers; the
   private long tail is unknown.
3. **What fraction of failures need a live model?** No public measurement; Chronicle suggests a
   meaningful fraction.
4. **Will gateways outsource or keep building?** Public evidence points to building (Kong,
   LiteLLM, Bifrost, Vercel, TrueFoundry).
5. **Legal status of paid Claude Code testing.** Requires counsel; customer-keyed/customer-hosted
   is the only defensible shape found.
6. **OpenAI policy effect.** Does prior approval shrink, formalize, or grow demand for independent
   verification?
7. **Standards/procurement.** Will MCP/Open Responses conformance become a procurement mandate,
   and who owns the brand?
8. **Price point.** $500 one-off vs $2,500 audit anchor vs $50–$150/month subscription: untested.
9. **Is the real opportunity a service, a fixture library, or an incident-history brand?** The
   evidence does not distinguish; the pilot should ask buyers what they would pay for.
10. **Missing GOAL.md.** The assignment's source acceptance criteria could not be read; reconstructed
    criteria are in `work/STATE.md`.

### Genuine disagreements in the evidence

- **Public trackers: competitor or complement?** They occupy the free tier and may satisfy buyers,
  but could also serve as lead generation or a data source. No evidence either way.
- **Standards: substitute or tailwind?** They reduce schema drift (bad for a bug-checking service)
  but make implementation gaps more visible and could create a certification market (good for an
  independent verifier). The CNCF analogy favors a foundation, not a startup.
- **$500 vs $2,500.** The founder note tests $500 for learning; the TareCount anchor and labor math
  suggest $2,500 is the real price. The pilot should probe both.
- **"Severe but rare" vs "recurring."** 31 incidents over two years across many projects; no
  denominator. Both statements are compatible with the evidence.

---

## Full source list

### Supplied kit and local artifacts

- Kit: `agent-upgrade-replay/README.md`, `verify.py`, `check_adapter.py`, `replay.py`,
  `mock_mcp.py`, `run_mcp.py`, `controls.py`, `run_matrix.py`, `packages.sha256`, `adapters.csv`,
  `controls.csv`, `observations.jsonl`.
- Local outputs: `experiments/pair.jsonl`, `pair_adapters.csv`, `negative_claim.jsonl`,
  `v180.jsonl`, `fidelity_check.py`, `fidelity_check.json`, `minimal_check.py`,
  `minimal_check.out`, `incident_meta_1.jsonl`, `incident_meta_2.jsonl`.
- Clones: `experiments/sglang-git/`, `experiments/compatcanary/`, `experiments/mcs/`.
- Work papers: `work/STATE.md`, `work/incidents_verified.md`, `work/findings_for_verification.md`,
  `work/VERIFICATION_RESOLUTION.md`, `work/subagent_reports/q1..q8-*.md`, `work/ALTERNATIVES.md`,
  `work/ECONOMICS.md`, `work/PROSPECTS.md`, `work/RISKS.md`, `work/CRITIQUE.md`,
  `work/PILOT_DESIGN.md`.

### Incidents and issues (GitHub)

- SGLang #33867: https://github.com/sgl-project/sglang/issues/33867
- SGLang #35216: https://github.com/sgl-project/sglang/pull/35216
- SGLang #42110: https://github.com/sgl-project/sglang/issues/42110
- SGLang #33990: https://github.com/sgl-project/sglang/pull/33990
- SGLang #38690: https://github.com/sgl-project/sglang/pull/38690
- SGLang #52650: https://github.com/sgl-project/sglang/pull/52650
- SGLang #17853: https://github.com/sgl-project/sglang/issues/17853
- vLLM #46737: https://github.com/vllm-project/vllm/issues/46737
- vLLM #69459: https://github.com/vllm-project/vllm/issues/69459
- llama.cpp #23229: https://github.com/ggml-org/llama.cpp/issues/23229
- llama.cpp #25193: https://github.com/ggml-org/llama.cpp/issues/25193
- llama.cpp #23553: https://github.com/ggml-org/llama.cpp/issues/23553
- llama.cpp #30859: https://github.com/ggml-org/llama.cpp/issues/30859
- Codex #31748: https://github.com/openai/codex/issues/31748
- Codex #42088: https://github.com/openai/codex/issues/42088
- Codex #62562: https://github.com/openai/codex/issues/62562
- Bifrost #10709: https://github.com/maximhq/bifrost/issues/10709
- LiteLLM #17507: https://github.com/BerriAI/litellm/issues/17507
- LiteLLM #57184: https://github.com/BerriAI/litellm/issues/57184
- LiteLLM #48832: https://github.com/BerriAI/litellm/issues/48832
- LiteLLM #26476: https://github.com/BerriAI/litellm/issues/26476
- LiteLLM #26479: https://github.com/BerriAI/litellm/issues/26479
- opencode #55936: https://github.com/anomalyco/opencode/issues/55936
- opencode #58648: https://github.com/anomalyco/opencode/issues/58648
- opencode #23622: https://github.com/anomalyco/opencode/issues/23622
- Claude Code #21136: https://github.com/anthropics/claude-code/issues/21136
- Claude Code #19882: https://github.com/anthropics/claude-code/issues/19882
- Gemini CLI #19599: https://github.com/google-gemini/gemini-cli/issues/19599
- Dynamo #14804: https://github.com/ai-dynamo/dynamo/issues/14804
- Grafana ai-sdk #1291: https://github.com/grafana/ai-sdk/issues/1291
- OmniRoute #14034: https://github.com/cheaper-inference/OmniRoute/issues/14034
- Strix #1269: https://github.com/usestrix/strix/issues/1269
- Bifrost CLI tests: https://github.com/maximhq/bifrost/blob/main/cli/scripts/testconfigure.py
- LiteLLM tests: https://github.com/BerriAI/litellm/tree/main/tests
- Codex test suite: https://github.com/openai/codex/tree/main/codex-rs/core/tests/suite
- Codex WireMock helper: https://raw.githubusercontent.com/openai/codex/main/codex-rs/core/tests/common/responses.rs
- Codex responses headers test: https://raw.githubusercontent.com/openai/codex/main/codex-rs/core/tests/responses_headers.rs
- Codex contributing: https://raw.githubusercontent.com/openai/codex/main/docs/contributing.md
- SGLang test file: https://raw.githubusercontent.com/sgl-project/sglang/main/test/registered/unit/entrypoints/openai/test_serving_responses.py
- SGLang openai server test: https://github.com/sgl-project/sglang/blob/main/test/registered/openai_server/basic/test_openai_server.py

### Vendor and product documentation

- OpenAI gateway compatibility: https://learn.chatgpt.com/docs/enterprise/gateway-compatibility
- OpenAI gateway rollout: https://learn.chatgpt.com/docs/enterprise/roll-out-a-gateway
- OpenAI permissions: https://learn.chatgpt.com/docs/permissions
- OpenAI Codex CLI: https://developers.openai.com/codex/cli/
- OpenAI deprecations: https://developers.openai.com/api/docs/deprecations
- OpenAI pricing: https://learn.chatgpt.com/docs/pricing
- OpenAI usage policies: https://openai.com/policies/usage-policies/
- OpenAI policy announcement: https://openai.com/index/broad-access-through-consistent-standards/
- OpenAI Nov 2026 policy help: https://help.openai.com/en/articles/12092907-november-2026-usage-policies-update
- Claude Code legal: https://code.claude.com/docs/en/legal-and-compliance
- Claude Code MCP: https://code.claude.com/docs/en/mcp
- Vercel Codex: https://vercel.com/docs/ai-gateway/coding-agents/openai-codex
- Vercel AI Gateway: https://vercel.com/docs/ai-gateway
- LiteLLM client setup overview: https://docs.litellm.ai/docs/proxy/client_setup/overview
- LiteLLM Codex CLI: https://docs.litellm.ai/docs/proxy/client_setup/codex_cli
- LiteLLM CompatCanary: https://docs.litellm.ai/docs/projects/CompatCanary
- LiteLLM harness: https://docs.litellm.ai/docs/harness/codex
- LiteLLM canary: https://docs.litellm.ai/docs/proxy/deploy/ha/canary
- Kong Claude Code compatibility: https://developer.konghq.com/ai-gateway/claude-code-compatibility/
- Kong AI CLIs: https://developer.konghq.com/ai-gateway/ai-clis/
- TrueFoundry tool endpoint matrix: https://www.truefoundry.com/docs/ai-gateway/tool-endpoint-matrix
- Fireworks Responses API: https://docs.fireworks.ai/guides/response-api
- Baseten coding agents: https://docs.baseten.co/inference/model-apis/coding-agents
- Together + LiteLLM: https://docs.together.ai/docs/using-together-with-litellm
- NVIDIA NeMo Relay support matrix: https://docs.nvidia.com/nemo/relay/v0.11.3/reference/support-matrix
- Langfuse Codex gateway: https://langfuse.com/integrations/developer-tools/codex-gateway
- LangSmith coding agent metadata: https://docs.langchain.com/langsmith/coding-agent-metadata-contract
- LangSmith pricing: https://www.langchain.com/pricing
- Bifrost test harness: https://docs.getbifrost.ai/providers/test-harness-coverage
- Bifrost compat plugin: https://docs.getbifrost.ai/features/compat-plugin
- Bifrost CLI quickstart: https://docs.getbifrost.ai/quickstart/cli/getting-started
- Bifrost provider overview: https://docs.getbifrost.ai/providers/supported-providers/overview
- ngrok AI Gateway: https://ngrok.com/docs/ai-gateway/guides/use-any-model-with-any-sdk
- ngrok Codex: https://ngrok.com/docs/ai-gateway/agents/codex
- Coder AI gateway Codex: https://coder.com/docs/ai-governance/ai-gateway/clients/codex
- OpenRouter Responses tool calling: https://openrouter.ai/docs/api_reference/responses/tool-calling
- Portkey canary: https://portkey.ai/docs/product/ai-gateway/canary-testing
- Portkey pricing: https://portkey.ai/pricing
- Cloudflare AI Gateway: https://developers.cloudflare.com/ai-gateway/
- Cloudflare enterprise pricing: https://developers.cloudflare.com/ai-gateway/reference/pricing/enterprise/
- vLLM Codex guide: https://docs.vllm.ai/en/latest/serving/integrations/codex/
- vLLM OpenAI server: https://docs.vllm.ai/en/stable/serving/openai_compatible_server/
- vLLM CI blog: https://vllm.ai/blog/2026-07-16-keeping-vllm-production-quality
- GitHub Actions billing: https://docs.github.com/en/billing/concepts/product-billing/github-actions

### Competitors, standards, and substitutes

- CompatCanary: https://github.com/CognizenOrg/compatcanary
- Open Responses compliance: https://www.openresponses.org/compliance
- Open Responses spec: https://www.openresponses.org/specification
- MCP conformance: https://github.com/modelcontextprotocol/conformance
- MCP inspector: https://github.com/modelcontextprotocol/inspector
- MCP SDK tiers: https://modelcontextprotocol.io/community/sdk-tiers
- MCP spec version tracker: https://nhimg.org/mcp-spec-version-tracker
- swiss-ai model-compatibility-suite: https://github.com/swiss-ai/model-compatibility-suite
- Promptfoo pricing: https://www.promptfoo.dev/pricing
- Braintrust pricing: https://www.braintrust.dev/pricing
- Braintrust plans: https://docs.braintrust.dev/plans-and-limits
- Confident AI pricing: https://www.confident-ai.com/pricing
- Weave: https://wandb.ai/site/evaluations/
- PactFlow MCP: https://pactflow.io/blog/pactflow-mcp-server/
- PactFlow pricing: https://pactflow.io/pricing/
- WireMock record/replay: https://wiremock.org/docs/record-playback/
- WireMock pricing: https://www.wiremock.io/get-pricing
- Checkly pricing: https://www.checklyhq.com/pricing/
- Datadog pricing: https://www.datadoghq.com/pricing/
- Grafana pricing: https://grafana.com/pricing/
- Grafana synthetic monitoring docs: https://grafana.com/docs/grafana-cloud/platform/pricing-and-usage/synthetic-monitoring.md
- Postman pricing: https://www.postman.com/pricing/
- MCP security platforms: https://aembit.io/blog/top-9-mcp-security-platforms-and-gateways-in-2026/
- OGX provider matrix: https://ogx-ai.github.io/docs/api-openai/provider_matrix
- agentbreakingchanges: https://agentbreakingchanges.com/
- apiwatch OpenAI: https://apiwatch.reignventures.co/vendors/openai
- breakwatch OpenAI radar: https://www.breakwatch.ai/radar/openai
- apibreak provider breaking changes: https://apibreak.dev/learn/llm-provider-breaking-changes
- vllm-sglang-tool-call-parser-debugger: https://pypi.org/project/vllm-sglang-tool-call-parser-debugger/
- futurefeed devtools article: https://www.futurefeed.to/post/developer-tools-in-2026-where-the-next-1b-companies-are-built
- CNCF conformance: https://www.cncf.io/training/certification/software-conformance/
- A2A press release: https://www.linuxfoundation.org/press/a2a-protocol-surpasses-150-organizations-lands-in-major-cloud-platforms-and-sees-enterprise-production-use-in-first-year
- SineFrame M3 post: https://m3.sineframe.com/blog/claude-code-vs-codex-mcp
- M3 repo: https://github.com/sineframe/m3
- llm-compat: https://github.com/Cog241/llm-compat
- LLMCompat: https://llmcompat.com/tools/openai-api-compatibility-tester
- llm-comply: https://llm-rosetta.readthedocs.io/en/latest/gateway/validation-comply/
- llm-test-studio: https://github.com/894x/llm-test-studio
- DeltaLLM OpenAI SDK compat: https://docs.deltallm.io/en/latest/api/openai-sdk-compatibility/
- Codex release notes (secondary): https://retroaitracker.com/codex/release-notes

### Registries, releases, and cadence

- npm @openai/codex: https://registry.npmjs.org/@openai/codex
- npm @anthropic-ai/claude-code: https://registry.npmjs.org/@anthropic-ai/claude-code
- npm opencode-ai: https://registry.npmjs.org/opencode-ai
- npm @anthropic-ai/claude-code license: https://registry.npmjs.org/@anthropic-ai/claude-code
- Codex releases: https://api.github.com/repos/openai/codex/releases
- Codex repo metadata: https://api.github.com/repos/openai/codex
- LiteLLM releases: https://api.github.com/repos/BerriAI/litellm/releases
- SGLang releases: https://api.github.com/repos/sgl-project/sglang/releases
- SGLang v1.0.1 release: https://github.com/sgl-project/sglang/releases/tag/v1.0.1
- SGLang PyPI: https://pypi.org/pypi/sglang/json
- GitHub Codex releases page: https://github.com/openai/codex/releases

### Funding, market, and pricing

- Fireworks Series D: https://finance.yahoo.com/technology/ai/articles/fireworks-ai-raises-1-5-174637439.html
- Fireworks valuation talks (secondary): https://aiweekly.co/alerts/fireworks-ai-nears-32b-valuation-in-atreides-valor-round
- Baseten Series F: https://finance.yahoo.com/technology/ai/articles/tsg-invest-adds-baseten-venture-150000726.html
- Baseten Series G (secondary): https://cryptobriefing.com/baseten-raises-3-billion-ai-inference
- Baseten jobs: https://jobs.ashbyhq.com/baseten
- LiteLLM funding (PRNewswire): https://www.prnewswire.com/news-releases/litellm-raises-24-7m-led-by-kleiner-perkins-to-become-the-control-layer-for-enterprise-ai-302960566.html
- LiteLLM funding (Morningstar mirror): https://www.morningstar.com/news/pr-newswire/20261208sf14234/litellm-raises-247m-led-by-kleiner-perkins-to-become-the-control-layer-for-enterprise-ai
- OpenRouter Series B: https://techcrunch.com/2026/05/26/openrouter-more-than-doubles-valuation-to-1-3b-in-a-year/
- OpenRouter revenue estimate: https://sacra.com/research/openrouter-growing-29-mom-at-140m-year/
- Portkey acquisition completion (Palo Alto Networks): https://www.paloaltonetworks.com/company/press/2026/palo-alto-networks-completes-acquisition-of-portkey-to-secure-ai-agents
- Portkey acquisition announcement: https://www.prnewswire.com/news-releases/palo-alto-networks-to-acquire-portkey-to-secure-the-rise-of-ai-agents-302759436.html
- Portkey/DeepInfra funding roundup (secondary): https://getnadir.com/blog/250m-ai-routing-funding-mandatory-infrastructure/
- Inference provider directory: https://tokenmeter.info/
- CB Insights startup failure: https://www.cbinsights.com/research/report/startup-failure-reasons-top/
- arXiv 2311.12139: https://arxiv.org/abs/2311.12139v1
- arXiv 1709.04749: https://arxiv.org/abs/1709.04749v1
- arXiv 2609.20625 (Chronicle): https://arxiv.org/abs/2609.20625v1
- SOC 2 cost (vendor article): https://www.aetos-data.com/answers-insights/how-much-is-a-soc-2-audit-and-how-long-does-it-take
- API integration consulting rates (secondary): https://lakewaywebdevelopment.com/blog/api-integration-consulting-rates
- AI consulting rates (secondary): https://www.groovyweb.co/blog/ai-consulting-rates-2026
- TareCount: https://tarecount.com/
- CacheSentry: https://github.com/PS4Emp/cachesentry
- Postman pricing (secondary): https://devshot.co/blog/postman-pricing
- LangSmith pricing (secondary): https://costbench.com/software/ai-observability/langsmith/
- Checkly pricing (secondary): https://hyperping.com/blog/checkly-pricing
- Datadog synthetics (secondary): https://loadster.com/compare/datadog-synthetic-monitoring-alternatives/
- PactFlow plans (secondary): https://apis.io/plans/pactflow/pactflow-plans-pricing/
- BrowserStack pricing (secondary): https://www.testmuai.com/blog/browserstack-pricing/
- Arize pricing: https://arize.com/pricing/
- Confident AI pricing (secondary): https://costbench.com/software/ai-evaluation/confident-ai/
- Promptfoo pricing (secondary): https://toolradar.com/tools/promptfoo/pricing
- AI gateway market (secondary): https://finance.yahoo.com/technology/ai/articles/enterprise-ai-gateway-market-projected-183000044.html
- API testing market (secondary): https://www.reanin.com/reports/application-programming-interface-testing-market
- Synthetic monitoring market (secondary): https://www.imarcgroup.com/synthetic-monitoring-market
- AI inference market (secondary): https://www.grandviewresearch.com/industry-analysis/artificial-intelligence-ai-inference-market-report
- LLM gateways index: https://aiprosol.com/llm-gateways
- GPU clouds survey: https://valueaddvc.com/blog/best-gpu-cloud-providers-2026-coreweave-lambda-nebius-together
- Awesome CLI coding agents: https://github.com/bradAGI/awesome-cli-coding-agents

### Security and policy

- Microsoft Threat Intelligence Claude Code GitHub Action: https://www.microsoft.com/en-us/security/blog/2026/06/05/securing-ci-cd-in-agentic-world-claude-code-github-action-case/
- Docker Sandboxes key leak: https://bleepingcomputer.com/news/security/docker-sandboxes-bug-could-leak-ai-api-keys-via-malicious-updates
- Portkey pricing: https://portkey.ai/pricing

---

## Appendices

### Appendix A — Local reproduction commands and outputs

- `cd agent-upgrade-replay && python3 verify.py`
  -> `Panel complete. 14 releases, 180 local sessions, 42 tool results, 4 format controls.`
  v0.5.16 `{'preserved': 18, 'schema_reject': 24}`; v0.5.23 `{'preserved': 42}`.
- Fresh npm `@openai/codex@0.150.0-linux-x64` SHA-256
  `0851abe8f5755f5c52f19b4f11acd4c7d588be9011fe974935886ab1ed7c3bd5` (matches).
- Fresh npm `@openai/codex@0.151.0-linux-x64` SHA-256
  `b3bcf2c11693d7c8155de637dd6562ba19d916ba13471a7c8737de55e5328fc6` (matches).
- `replay.py --cases text mcp_split --runs 3` reproduced string vs array; observed 0.151.0
  output `[{type: input_text, text: "Wall time: 0.0007 seconds\nOutput:"}, {type: input_text,
  text: "TEST_RESULT_82471"}]`.
- `check_adapter.py` on fresh pair: 0.150.0 preserved/preserved; 0.151.0 schema_reject(v0.5.16)
  / preserved(v0.5.23).
- `fidelity_check.py`: `[PART_A, PART_B]` -> `"PART_APART_B"`; `text_plus_image` -> `"TEXT_PART"`;
  Codex shape -> `"Wall time: 0.0007 seconds\nOutput:TEST_RESULT_82471"` under v0.5.23.
- `negative_claim.py`: 0.142.5 and 0.143.0 both accept plain `update_plan` and reject duplicated
  namespace (6/6 each). 0.180.0 still emits arrays.
- `minimal_check.py` (18 LOC): catches 0.150.0 accepted / 0.151.0 `schema_reject` in 0.73 s.
- SGLang git: #38690 merged 2026-09-12; #52650 merged 2026-12-01; #33990 closed unmerged;
  #35216 open; tags v0.5.16 2026-07-24, v0.5.20 2026-09-18, v0.5.23 2026-10-28, v1.0.1 tagged
  commit 2026-12-18, release 2026-12-22.

### Appendix B — Incident data

The full 30-row table with links, states, and dates is `work/incidents_verified.md` (plus
SGLang #33867 above; 31 unique items). Summary:
- 7 founder-note citations verified.
- 24 additional incident/PR items; dominant modes: namespace tools, silent dropping,
  array/string representation, tool-name length, empty tool arrays, instruction omission.
- Many issues closed by staleness bots (SGLang #33867, llama.cpp #23229, opencode #55936's
  predecessor), not by fixes.

### Appendix C — Competitor and substitute matrix

See Q2 table and `work/ALTERNATIVES.md`. Key comparison:
- No product covers real agent binaries × multiple agent versions × multiple gateways × multiple
  servers.
- Kong: closest real-agent test, but one agent, latest-only, Claude Code/Messages, mock provider.
- LiteLLM: internal matrix; PRD closed as not planned.
- CompatCanary: 7 probes; no agent binary/MCP/version matrix; no `function_call_output`.
- Open Responses: 10 browser/HTTP tests + CLI WebSocket; tool test checks `function_call` only.
- MCP conformance: MCP only.
- Codex tests: encode arrays as expected; cannot catch server rejection.
- Generic monitoring/contract tools: require hand-built AI assertions.

### Appendix D — Pricing and TAM assumptions

- $500 one-off = 5 hours × $100/hour (circular; 8–11h realistic -> $800–$1,100).
- TAM scenarios: ~50 firms -> ~$9k/yr; ~300 firms -> ~$40k/yr; 1,000 firms -> ~$245k/yr;
  $1M ARR = ~830 subscribers at $100/mo or ~2,000 reviews/yr.
- Propensity, universe, and conversion are assumptions, not observed data.
- Recurring $50–$150/mo fits devtool band; $2,500 anchor from TareCount; $75–$350/hr AI consulting
  rates.

### Appendix E — Verification issues and resolutions

Full table in `work/VERIFICATION_RESOLUTION.md`. Summary: 20 issues; 1 H-severity correction
(SGLang fix status), several M-severity count/citation corrections, no fabrication found beyond
the unsupported "two paying validations" claim. None changes the top-line conclusion; the
SGLang correction strengthens the bear case.

### Appendix F — Artifact manifest

- `agent-upgrade-replay/` — supplied kit; added `upstream/` (four SHA-verified SGLang files),
  `replayed.csv`, `rechecked.csv` (byte-identical to supplied CSVs).
- `experiments/` — clients, pair/negative/v180 data, fidelity/minimal checks, SGLang clone,
  competitor clones, web notes, incident metadata.
- `work/` — state, incident table, subagent reports, claim list, verification resolution,
  alternatives, economics, prospects, risks, critique, pilot design.
- `research/agent-upgrade-check.md` — this report.
- `DECISION.md` — recommendation.

### Appendix G — Community sentiment

No systematic Hacker News/Reddit sample was performed; Q1 flagged this as a gap. The primary
community signal is GitHub issue threads (e.g., maintainers stating vLLM "does not yet support
this style of tool calling"; reporters describing total blockers such as "agentic use of the
provider is impossible"). Those are public reports, not a sentiment survey.
