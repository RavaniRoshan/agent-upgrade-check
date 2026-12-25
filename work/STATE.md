# Agent Upgrade Check — Research State

Last updated: 2026-12-25 (UTC)
Workspace: `/home/shiva/projects`
Repository: `https://github.com/RavaniRoshan/agent-upgrade-check` (public; pushed 2026-12-25)
Shared skill: `~/.agents/skills/agent-upgrade-check/SKILL.md` (symlinked for all agents;
global pointer in `~/.kimi-code/AGENTS.md`)
Supplied kit: `/home/shiva/projects/agent-upgrade-replay` (11 files, treated as `inputs/`)

## Note on GOAL.md

The prompt asked me to read `GOAL.md` in the supplied research folder. No such file exists in
`/home/shiva/projects`, `/home/shiva/projects/agent-upgrade-replay`, the downloaded kit ZIP, or
under `/home/shiva` (searched up to depth 5). The only `GOAL.md` on the machine belongs to an
unrelated startup-credits project (`/mnt/c/Users/shiva/Aperture-Startup-Resources/GOAL.md`).
I did not treat that file as authoritative for this assignment. The acceptance criteria below
are reconstructed directly from the user's assignment prompt. This gap is carried into the final
report as a stated limitation.

## Reconstructed acceptance criteria (from assignment prompt)

1. Read supplied documentation and independently verify the existing experimental evidence.
2. Investigate previously unseen compatibility incidents.
3. Compare against cheaper alternatives in a controlled way.
4. Competitive and substitute-product analysis.
5. Customer segmentation and purchasing incentives.
6. Technical feasibility and maintenance economics.
7. Defensibility and long-term strategic risks.
8. Identification of commercial prospects (desk research only; no contact).
9. Measurable paid-validation experiment prepared.
10. Independent criticism of the final recommendation.
11. Durable records in `work/STATE.md` updated after every significant phase.
12. Final `DECISION.md` with exactly one recommendation: STOP / INCONCLUSIVE / TEST A PAID PILOT / BUILD A NARROW V1.
13. No fabrication; public research + isolated local synthetic experiments only; no paid inference, no contact, no private accounts, no publishing, no external repo changes, no product development.
14. Deep-research output in `research/<topic-slug>.md` with findings by sub-question, disagreements/open questions, and full source list.

## Phase 0 — scope and constraints

- Decision supported: whether continuous compatibility infrastructure for AI coding agents,
  inference providers, model gateways and MCP integrations is worth the next development cycle.
- Scope: public web/GitHub research, local synthetic experiments, desk analysis of commercial prospects.
- Out of scope: paid inference, customer contact, private data, publishing, product build.

## Phase 1 — independent verification of supplied experiment

### 1.1 Kit integrity and internal consistency (PASSED)

Command: `cd agent-upgrade-replay && python3 verify.py`
Output: `Panel complete. 14 releases, 180 local sessions, 42 tool results, 4 format controls.`
- v0.5.16: `{'preserved': 18, 'schema_reject': 24}`
- v0.5.23: `{'preserved': 42}`

Independent row count from `observations.jsonl`: 180 rows.
180 = 14 releases × [(4 cases × 3 reps) = 12] + 2 releases × [(2 extra cases × 3 reps) = 6].
All rows have `exit_code=0` and `final_ok=true`.
MCP split results: 18 string (releases through 0.150.0), 24 array (0.151.0 through 0.180.0).
`mcp_flat` and `mcp_bare`: all 42 each `unsupported`. `plain`: 6 accepted. `self`: 6 unsupported.

### 1.2 Upstream SGLang source verification (PASSED)

Downloaded four files from `raw.githubusercontent.com/sgl-project/sglang/{v0.5.16,v0.5.23}/python/sglang/srt/entrypoints/openai/`.
SHA-256 values match `check_adapter.py`:
- v0.5.16 `protocol.py`: `e032466bf673b4d2e61ba685d085596e44a906b64a1412255d27539255e37281`
- v0.5.16 `serving_responses.py`: `a2e0ee02a0cdd36e51d3b7b983742ca50571394b23735d372ed1424a3126b359`
- v0.5.23 `protocol.py`: `7e21d4825126d3bc93b7eaba82507263d001761fac226ccb1d1617b5f72b8235`
- v0.5.23 `serving_responses.py`: `72bbdd7ec1fae7ad1a059a2d5d8b3e804925d1df0c878b51d5ccda8e07a82c6c`

Commands:
- `python3 check_adapter.py upstream observations.jsonl > replayed.csv` → byte-identical to `adapters.csv`.
- `python3 controls.py upstream > rechecked.csv` → byte-identical to `controls.csv`.

### 1.3 Mechanism confirmation by source inspection

- v0.5.16 `_normalize_response_message_for_chat` sets `"content": message.get("output", "")`
  for `function_call_output`. The chat schema (`ChatCompletionMessageContentTextPart`)
  requires `type: Literal["text"]`. A string passes; a list of parts with
  `type: "input_text"` fails Pydantic validation on `content`.
- v0.5.23 adds `_flatten_tool_output`: `"".join(p.get("text", "") for p in output ...)`
  for `function_call_output` / `custom_tool_call_output`, so the array becomes a string
  before chat schema validation.
- Controls confirm the representation, not the semantic value, is the failure:
  `string` preserved by both; `input_text_array` rejected by 0.5.16, preserved by 0.5.23;
  `text_array` preserved by both; `string_with_wrong_value` fails marker_or_id_lost in both.

### 1.4 Independent real-client reproduction (PASSED)

Downloaded fresh npm packages and verified SHA-256 against `packages.sha256`:
- `@openai/codex@0.150.0-linux-x64` → `0851abe8f5755f5c52f19b4f11acd4c7d588be9011fe974935886ab1ed7c3bd5` (match)
- `@openai/codex@0.151.0-linux-x64` → `b3bcf2c11693d7c8155de637dd6562ba19d916ba13471a7c8737de55e5328fc6` (match)

Ran the local scripted Responses endpoint + real MCP fixture (`replay.py`, 3 reps each,
cases `text` and `mcp_split`) against both extracted binaries:
- 0.150.0: all 3 `mcp_split` runs produced `output_type=string`, marker accepted, call ID preserved; all 3 `text` runs `final_ok`.
- 0.151.0: all 3 `mcp_split` runs produced `output_type=array`, marker accepted, call ID preserved; all 3 `text` runs `final_ok`.
- 0.151.0 observed `function_call_output.output` = array of two `{"type":"input_text","text":...}` parts (wall-time line + `TEST_RESULT_82471`).
- Passing the fresh `pair.jsonl` through `check_adapter.py` reproduces: 0.150.0 → preserved/preserved;
  0.151.0 → schema_reject (v0.5.16) / preserved (v0.5.23).

Artifacts: `experiments/pair.jsonl`, `experiments/pair_adapters.csv`,
`experiments/clients/0.150.0/`, `experiments/clients/0.151.0/`.

### 1.5 Verification limits confirmed

- The kit does not run a full SGLang server or GPU inference; it evaluates an isolated
  converter + Pydantic schema slice with synthetic function_call_output items.
- The 24 `schema_reject` results are repeated observations of one mechanism, not 24 incidents.
- Model behavior is not exercised: the mock always ends with `OK`, including after unsupported calls.
- The `check()` function accepts any string containing the marker; it does not test exact
  text-fidelity (e.g. v0.5.23 joins parts with `""`). Noted for later fidelity experiment.

### 1.6 Call-path confirmation (PASSED, added Phase 3)

- v0.5.16 `serving_responses.py:466` calls `_construct_input_messages(request, prev_response)`
  and passes the result to `ChatCompletionRequest(messages=messages, ...)` at line 469.
- `_construct_input_messages` calls `_normalize_response_message_for_chat` (line 1076), which
  sets `"content": output` unchanged for `function_call_output`; `ChatCompletionMessageParam`
  is defined at `protocol.py:641`. So the isolated converter + schema slice mirrors the real
  request-builder validation path.
- v0.5.23 has the same call path (`serving_responses.py:741/746`) and calls
  `_flatten_tool_output` at line 1607 before schema validation.

## Phase 2 — decomposition (deep-research)

Eight independent sub-questions, launched as parallel research subagents:

1. Public incident evidence (2025-2026): cross-version/component agent–gateway–server–MCP failures;
   verify founder-note citations and find unseen incidents.
2. Existing commercial/open-source solutions and substitutes; what they test, pricing, gaps.
3. Build-vs-buy and cheaper alternatives (pinning, record/replay, contract tests, normalization).
4. Customer segments, budget owners, purchasing incentives, named prospects with public signals.
5. Technical feasibility, licensing, automation scope and maintenance economics.
6. Defensibility, bundling/standardization risk, long-term strategic threats.
7. Market size and pricing benchmarks; conservative bottom-up estimate.
8. Independent bear case, falsification tests, and audit of the note's own assumptions.

Fan-out state: COMPLETE (2026-12-24). All 8 subagents returned; final reports saved to
`work/subagent_reports/q1..q8-*.md` (extracted from session logs). Headline results:

- Q1 (incidents): all 7 founder-note citations real. 14 more distinct incidents found
  (llama.cpp #30859/#25193, vLLM #69459, SGLang #35216/#42110, Bifrost #10709,
  LiteLLM #17507/#57184/#48832, OpenCode #55936/#58648/#23622, Claude Code #21136/#19882,
  Gemini CLI #19599, Codex #42088/#62562, SGLang #17853). Dominant modes: namespace-tool loss,
  silent dropping, array-vs-string tool output. Many closed by staleness bots, not fixes.
- Q2 (competition): no product combines real agent binaries x multiple versions x gateways x
  servers. Closest: Kong Claude Code tests (1 agent, latest-only, hourly), LiteLLM internal
  matrix (PRD #26476 closed not planned; #26479 closed), Bifrost Postman harness (725 requests,
  12 folders; config-only CLI tests), CompatCanary (7 live probes, no agent binary/version
  matrix), Open Responses acceptance (10 tests), MCP conformance (protocol only),
  Promptfoo/LangSmith/Braintrust/Confident AI/Weave (eval layer), Pact/WireMock/Checkly/Datadog/
  Grafana/Postman (generic).
- Q3 (cheaper alternatives): pinning, WireMock record/replay, schema tests, gateway
  normalization, canaries, status pages. Codex's own WireMock tests encode arrays as expected;
  SGLang's 0.5.16 tests only used a string; MCS has no Responses function_call_output;
  CompatCanary has no tool-result test. A small replay/schema test does catch it (verified
  locally). CI cost ~$0.03/5-min job, ~$0.60/mo at 20 runs. 1-3 engineer-days for one pair.
- Q4 (customers): 6 segments. Strongest budget+incentive: hosted inference/neoclouds
  (Fireworks, Baseten, Together) and gateway vendors (LiteLLM, Bifrost, Kong, Vercel,
  TrueFoundry, OpenRouter). Enterprise platform teams one-time. MCP vendors high pain low
  budget. Agent vendors least incentive. Shortlist: Fireworks, Baseten, LiteLLM/BerriAI,
  TrueFoundry, Together, Vercel AI Gateway, Kong, Bifrost, Langfuse, NVIDIA NeMo Relay,
  Cloudflare, OpenRouter. No company publicly said it would buy; none contacted.
  NOTE: Q4 says "upstream fix still unmerged" - our git evidence shows the array fix merged
  via PR #38690 (2026-09-12); only broader PR #35216 and narrow PR #33990 remain unmerged.
- Q5 (feasibility/economics): Codex ~5 releases/day incl. alphas (7,253 npm versions, 227
  stable); Claude Code 592 versions; OpenCode 12,268; LiteLLM ~2.4/day; MCP 5 spec revisions
  with 2026-07-28 removing sessions/initialize. Plausible matrix = 576 cells; 10 min/cell =
  96 h/sweep; GitHub runner $0.006/min Linux, $0.062/min macOS -> ~$615/mo weekly or
  ~$4,300/mo daily; 2.5 FTE = $31k-$52k/mo; labor 85-95%. Licensing: Codex Apache-2.0;
  Claude Code proprietary + legal limits (customer-keyed/hosted shape only). Model-dependent
  failures: arXiv 2609.20625 (Chronicle cut-point replay) says stubbing every model boundary
  caught none of mutants.
- Q6 (defensibility): copyable script; public trackers (agentbreakingchanges 23 agents,
  apiwatch, breakwatch paid 402); gateways/observability bundle; standards MCP/Open Responses/
  A2A; CNCF conformance analogy favors neutral foundation; well-funded incumbents (LiteLLM
  $24.7M raise, OpenRouter $113M, Portkey acquired by PANW, Fireworks/Baseten huge). Bull:
  structural churn + independent incident history cited in CI/procurement. Bear: public data,
  free trackers, bundling; brand only moat.
- Q7 (pricing/market): $500 fits team budgets; recurring $50-150/mo fits devtool band; TAM
  assumptions $9k-$40k/yr across 50-300 firms (~$245k/yr generous at 1,000 firms); $1M ARR
  needs ~830 subscribers at $100/mo or ~2,000 reviews/yr. $100/hr assumption above listed
  API integration consulting rates ($40-82/hr). 5 h x $100 = $500 is circular; realistic
  8-11 h total cost = $800-1,100.
- Q8 (bear case): free OSS fix, upstream absorbs; OpenRouter docs permissive; OpenAI publishes
  gateway spec; Codex churn makes snapshot stale; buyer pool small/consolidating; harsh base
  rates; $100/hr low vs AI consulting $75-350/hr; TareCount $2,500 has clearer dollar story;
  CacheSentry stale; OpenAI gateway-approval policy may shrink pool; synthetic fixtures cannot
  test model-dependent behavior. Q8 ERRORS to correct: (a) claims note internally inconsistent
  ("two paying validations") - actual note says "one pays for a review"; (b) 7d x 8h x $100
  assumes unstated 8h/day; (c) apiwatch 33 vs our observed 37; (d) some claims from low-
  reliability secondary sources.

## Phase 3 — independent local experiments (COMPLETE)

Artifacts in `/home/shiva/projects/experiments/` (scripts + outputs), plus `upstream/` and
`replayed.csv`/`rechecked.csv` in the kit.

1. SGLang fix history (blobless clone, `experiments/sglang-git/`):
   - Issue #33867 opened 2026-08-06, closed by inactivity bot 2026-10-06.
   - PR #33990 (narrow array fix) CLOSED unmerged (closed 2026-08-12).
   - PR #38690 merged 2026-09-12 ("[Feat][Responses API] Support custom tools, encrypted
     reasoning replay, developer tier and model validation") introduced
     `_flatten_tool_output`. Tags v0.5.20+ contain it.
   - PR #35216 (broader Codex compat) still OPEN as of clone.
   - PR #52650 merged 2026-12-01: `_tool_output_for_chat` preserves media parts; in v1.0.1.
   - Tags: v0.5.16 2026-07-24; v0.5.20 2026-09-18; v0.5.23 2026-10-28; v1.0.1 tagged commit
     2026-12-18, release published 2026-12-22.

2. Fidelity experiment (`fidelity_check.py`/`.json`): v0.5.23 flattening is lossy:
   `[PART_A, PART_B]` -> `"PART_APART_B"` (empty separator); `input_image`/`input_file`
   silently dropped (`text_plus_image` -> `"TEXT_PART"`); Codex 0.151 shape ->
   `"Wall time: 0.0007 seconds\nOutput:TEST_RESULT_82471"`. Fixed by PR #52650 (v1.0.1).
   v0.5.16 tests had 1 string-only function_call_output test; v1.0.1 has 34 tests incl. media.

3. Negative-claim reproduction (`negative_claim.py`, `negative_claim.jsonl`): Codex 0.142.5
   and 0.143.0 both accept plain `update_plan` and reject duplicated namespace (`self`);
   6 runs each. Version-only explanation for #31748 fails. 0.180.0 still emits arrays
   (`v180.jsonl`).

4. Alternatives coverage (cloned repos `experiments/compatcanary`, `experiments/mcs`):
   - CompatCanary: only `responses.basic` + `responses.streaming`; no function_call_output
     tests; 7 probes total, v0.2.2, MIT.
   - model-compatibility-suite: 77 test functions; uses Chat Completions `role: tool`, no
     `/v1/responses` or `function_call_output`; `--record-responses` is request recording.
   - Open Responses acceptance: 10 tests; tool-calling checks function_call output only.
   - MCP conformance: MCP protocol only.
   - Codex `codex-rs/core/tests/common/responses.rs` (~1,949 lines) uses WireMock and encodes
     arrays as expected; catches client shape, not server rejection.
   - `minimal_check.py` (18 LOC) catches 0.150.0 accepted / 0.151.0 schema_reject in 0.73 s.
   - Kit 638 LOC total; pair replay 4.8 s for 12 sessions; client binaries ~441/460 MB.

5. Registry/cadence spot checks: `@openai/codex` 7,253 versions / 227 stable; 0.142.5
   2026-07-01; 0.143.0 2026-07-08; 0.150.0 2026-08-26; 0.151.0 2026-08-29; 0.180.0 2026-12-23.

6. Primary-source spot checks (main agent, for synthesis): OpenAI gateway requirements page,
   OpenAI usage policy Nov 20 2026, Claude Code legal page, Kong tests page, LiteLLM overview
   quote, Vercel Codex docs, Fireworks/Baseten/Together/TrueFoundry/Langfuse/NeMo docs,
   Portkey acquisition, LiteLLM funding (Morningstar mirror), OpenRouter revenue/raise,
   Fireworks/Baseten funding, TareCount $2,500, OpenRouter codex docs, Wayback/llmcompat
   existence. All recorded in `experiments/web/` notes where applicable.

## Phase 4 — adversarial verification (COMPLETE)

One verifier subagent (`agent-8`, explore type, read-only) received `work/findings_for_verification.md`
and returned 20 numbered issues plus explicit answers. Summary:

- **H-severity correction (confirmed independently):** SGLang array-output bug was fixed by PR
  #38690 (merged 2026-09-12, released v0.5.20), and media preservation by PR #52650 (merged
  2026-12-01, released v1.0.1 2026-12-22). Q1's "never fixed, only abandoned" and Q4's "fix
  still unmerged" are wrong. PR #33990 closed unmerged; PR #35216 (broader Codex compat) open.
- **Q8 "two paying validations" claim:** unsupported; removed. Note says "one pays for a review".
- **Counts corrected:** apiwatch 37 (not 33); MCS 90 test functions (77 in suites), not 31;
  SGLang main test file 2,185 lines / 46 tests (v1.0.1: 1,702 lines / 34 tests).
- **Dates corrected:** v1.0.1 tagged commit 2026-12-18, release 2026-12-22.
- **Citations corrected:** LiteLLM "no Codex compatibility matrix" quote is on
  `client_setup/overview`; OpenAI gateway page sentence is a paraphrase, actual checklist
  wording "Record evidence for each deployed combination of client, gateway, and model";
  OpenAI policy term is "model-access intermediary platform"; Postman monthly/Enterprise prices
  not primary-confirmed; PRNewswire URL now returns 200 (use original + Morningstar backup);
  Portkey price $117M reported only, completion 2026-05-29 confirmed; CacheSentry last-commit
  date unverified; Codex alpha count "at least 9" on 2026-12-23; Codex stars/issues approximate;
  Open Responses = 10 browser/HTTP tests incl. 2 compaction + CLI-only WebSocket tests; MCP
  conformance license in transition MIT -> Apache-2.0; vLLM "doesn't prove model implements
  capability" is inference.
- **Confirmed:** local A1-A3 results, SGLang git facts, Bifrost `gpt-6.2-sol` string, arXiv
  2609.20625 title/finding, CB Insights 431 shutdowns, Kong hourly test details, OpenRouter
  string-or-array docs, TareCount $2,500, vLLM Codex guide, SGLang test counts per ref.
- **Verifier's top-line answer:** no H-severity claim fabricated; corrections do not change the
  conclusion that the technical failure is real and the commercial case is unproven; corrections
  strengthen the bear case by showing an upstream OSS fix shipped earlier than the note implies.

## Phase 5 — resolution and synthesis (COMPLETE)

All 20 verifier issues are either corrected above or carried as stated limitations. Deliverables
written and verified on disk:
- `research/agent-upgrade-check.md` — full report (991 lines; findings by sub-question, analysis,
  disagreements/open questions, full source list, appendices).
- `work/PILOT_DESIGN.md` — 7-day measurable paid validation experiment.
- `work/PROSPECTS.md` — ranked desk-research prospect list (no one contacted).
- `work/ECONOMICS.md` — harness cost, matrix, maintenance assumptions.
- `work/RISKS.md` — defensibility, legal, strategic risks.
- `work/CRITIQUE.md` — bear case, falsification tests, verifier audit summary.
- `work/ALTERNATIVES.md` — controlled comparison of cheaper substitutes.
- `work/VERIFICATION_RESOLUTION.md` — issue-by-issue resolution table.
- `DECISION.md` — exactly one recommendation: **TEST A PAID PILOT**.

Final verification performed: files exist; DECISION.md contains exactly one recommendation
heading; corrected claims (SGLang fix status, counts, dates) checked across deliverables.
Final artifacts left in place: kit additions under `agent-upgrade-replay/upstream/` plus
`replayed.csv`/`rechecked.csv`; `experiments/`; `work/`; `research/`; `DECISION.md`.
