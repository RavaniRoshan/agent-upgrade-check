# Claims for adversarial verification

> Note: this is the pre-verification claim list handed to the verifier. Corrections and
> resolutions are in `work/VERIFICATION_RESOLUTION.md` and the final report. Claims here such as
> "31 tests", "33 OpenAI changes", "v1.0.1 commit 2026-12-16", or Q8's "two paying validations"
> are recorded as they were submitted; several were contradicted by the verifier.

Compiled 2026-12-24 from the 8 research subagent reports (`work/subagent_reports/`), the
local experiments (`experiments/`, `agent-upgrade-replay/`), and main-agent spot checks.
Every claim below is intended to appear in the final report. Verify against primary sources.
Known contradictions/corrections are listed in Section J and must be adjudicated.

Tool notes (GitHub API core quota is exhausted; use HTML/raw, not `gh` auth):
- `firecrawl search "..."`, `firecrawl scrape <url> -o file`, `firecrawl developer ...` (Firecrawl CLI is authenticated)
- `curl -sL https://github.com/OWNER/REPO/issues/N` (HTML; parse embedded JSON with python; `jq` is a broken shim — use python)
- `curl -sL https://raw.githubusercontent.com/...` works
- `https://api.github.com/...` will usually 403 rate-limit; prefer HTML. The HTML page embeds `react-app` data including state/merged/closed dates.
- Local files are readable: `/home/shiva/projects/...` (do not write files).

Severity guide: H = would change the report's conclusion if wrong; M = changes a section;
L = cosmetic/citation.

---

## A. Local experiment claims (primary evidence on disk)

A1. `cd /home/shiva/projects/agent-upgrade-replay && python3 verify.py` prints
`Panel complete. 14 releases, 180 local sessions, 42 tool results, 4 format controls.`
v0.5.16 = `{'preserved': 18, 'schema_reject': 24}`; v0.5.23 = `{'preserved': 42}`.
(verify by running; no network needed)

A2. v0.5.16 SGLang `serving_responses.py:466-469` builds `ChatCompletionRequest` from
`_construct_input_messages`, which calls `_normalize_response_message_for_chat` (line 1076);
for `function_call_output` it sets `"content": output` unchanged. Chat schema
(`ChatCompletionMessageParam`, `protocol.py:641`) expects `{"type": "text"}` parts; Codex
0.151.0 emits `{"type": "input_text"}` -> Pydantic validation error -> 400.

A3. v0.5.23 adds `_flatten_tool_output` (`serving_responses.py:1535`, called at 1607) that
joins `p.get("text","")` with empty separator. `fidelity_check.py` shows `[PART_A, PART_B]`
-> `"PART_APART_B"`; `input_image` and `input_file` parts dropped; Codex 0.151 shape ->
`"Wall time: 0.0007 seconds\nOutput:TEST_RESULT_82471"`. (read `experiments/fidelity_check.json`)

A4. Independent real-client reproduction: fresh npm `@openai/codex@0.150.0-linux-x64` and
`0.151.0-linux-x64` SHA-256 match `packages.sha256`; `replay.py --cases text mcp_split --runs 3`
gives 0.150.0 string, 0.151.0 array; `check_adapter.py` on `experiments/pair.jsonl` gives
0.150.0 preserved/preserved and 0.151.0 schema_reject(v0.5.16)/preserved(v0.5.23).

A5. Negative claim: Codex 0.142.5 and 0.143.0 both accept plain `update_plan` and reject
duplicated namespace (6/6 each, `experiments/negative_claim.jsonl`). 0.180.0 still emits arrays
on mcp_split (`experiments/v180.jsonl`).

A6. SGLang git history (local clone `experiments/sglang-git/`):
- #33867 opened 2026-08-06, closed by inactivity bot 2026-10-06.
- PR #33990 closed unmerged 2026-08-12.
- PR #38690 merged 2026-09-12, contains `_flatten_tool_output`; tags v0.5.20+ include it.
- PR #35216 open; PR #52650 merged 2026-12-01 (`_tool_output_for_chat`, media preserved);
  v1.0.1 contains it.
- Tags: v0.5.16 2026-07-24, v0.5.20 2026-09-18, v0.5.23 2026-10-28, v1.0.1 commit 2026-12-16.

A7. Competitor clones:
- `experiments/compatcanary`: 7 probes, only `responses.basic`/`responses.streaming`; no
  `function_call_output`; v0.2.2 MIT.
- `experiments/mcs`: 77 test functions, Chat Completions `role: tool`, no `/v1/responses`.
- Open Responses acceptance page: 10 tests; tool-calling checks `function_call` only.
- `codex-rs/core/tests/common/responses.rs` ~1,949 lines; encodes `input_text` arrays as
  expected; `validate_request_body_invariants` only checks call_id/orphan pairing.
- `experiments/minimal_check.py` (18 LOC) catches the 0.150.0/0.151.0 difference in 0.73 s.

A8. Kit is 638 LOC total (`wc -l` over scripts); pair replay 12 sessions in ~4.8 s.

---

## B. Q1 — Public incident claims (verify existence, state, dates, quoted details)

B1. Founder-note citations all real:
- SGLang #33867 `[Bug] /v1/responses API fails with 400 when function_call_output output is an array`, opened 2026-08-06 by hhy-seven, closed by github-actions inactivity 2026-10-06, reporter names `_normalize_response_message_for_chat`.
  https://github.com/sgl-project/sglang/issues/33867
- vLLM #46737 `Responses API with Codex namespace tools returns flattened function names, causing unsupported call`, opened 2026-06-25, closed 2026-07-06; maintainer comment "vLLM does not yet support this style of tool calling"; close not a shipped fix.
  https://github.com/vllm-project/vllm/issues/46737
- llama.cpp #23229 `tools[].type = "namespace"` silently dropped, opened 2026-05-17, closed by stale bot 2026-07-04; reporter spent ~3 hours.
  https://github.com/ggml-org/llama.cpp/issues/23229
- openai/codex #31748 0.143.0 duplicated namespace (`update_planupdate_plan`), opened 2026-07-09, closed 6 min later as duplicate of #31746, #31697, #31665, #31617, #31744.
  https://github.com/openai/codex/issues/31748
- Dynamo #14804 open draft proposal 2026-09-14 for coding-agent compatibility CI gate.
  https://github.com/ai-dynamo/dynamo/issues/14804
- Grafana ai-sdk #1291 open 2026-12-17 capture requests from pinned Claude Code, Codex, Pi, OpenCode for replay.
  https://github.com/grafana/ai-sdk/issues/1291
- OmniRoute #14034 closed 2026-09-17/18 OpenAI-compatible multi-client conformance matrix for OpenCode, OpenClaw, Codex, DeepSeek.
  https://github.com/cheaper-inference/OmniRoute/issues/14034

B2. Additional incidents (verify each exists, state, date, and the key quoted detail):
- llama.cpp #30859 (open 2026-10-20): unrecognized Responses item type (`additional_tools` from Codex Code Mode) throws `Cannot determine type of 'item'`; "breaks every request sent by recent Codex CLI builds". https://github.com/ggml-org/llama.cpp/issues/30859
- llama.cpp #25193 (closed 2026-08-15, opened 2026-07-01): namespace flattening loses identity. https://github.com/ggml-org/llama.cpp/issues/25193
- vLLM #69459 (open 2026-11-23, maintainer robertgshaw2-redhat): Codex code mode `exec` custom tool in `functions` namespace silently dropped by `get_function_tools`.
  https://github.com/vllm-project/vllm/issues/69459
- SGLang PR #35216 (open 2026-08-17): "Responses API Codex compatibility: custom tools, namespace tools, agent_message, array tool output"; body says each item "kills a Codex conversation in a different way".
  https://github.com/sgl-project/sglang/pull/35216
- SGLang #42110 (open 2026-10-01): replayed Codex turn split into three assistant blocks by `_merge_consecutive_assistant_messages`.
  https://github.com/sgl-project/sglang/issues/42110
- Bifrost #10709 (open 2026-12-02): HTTP v2.7.0 omits `instructions` in Chat->Responses bridge, ~5,000 extra input tokens on Codex OAuth; mentions model `gpt-6.2-sol`. https://github.com/maximhq/bifrost/issues/10709
- LiteLLM #17507 (closed 2025-12-18, opened 2025-12-04): Chat->Responses bridge doesn't transform tool-output content types; multimodal tool results 400. https://github.com/BerriAI/litellm/issues/17507
- LiteLLM #57184 (open 2026-12-08): Claude Code auto mode `safeguards` field rejected by GitHub Copilot `/v1/messages` 400. https://github.com/BerriAI/litellm/issues/57184
- opencode #55936 (closed 2026-10-17): Cloudflare Workers AI 400 on `content: null` and array/string mix; "agentic use of the provider is impossible"; earlier report auto-closed by staleness bot. https://github.com/anomalyco/opencode/issues/55936
- opencode #58648 (open 2026-10-24): empty tool set serializes `"tools": []`, strict upstreams 400.
  https://github.com/anomalyco/opencode/issues/58648
- opencode #23622 (closed 2026-04-30): dotted provider name drops `providerOptions` (`reasoningEffort`). https://github.com/anomalyco/opencode/issues/23622
- Claude Code #21136 (closed 2026-07-09, opened 2026-01-27): MCP tool names >64 chars -> 400. https://github.com/anthropics/claude-code/issues/21136
- Claude Code #19882 (closed 2026-03-11, opened 2026-01-21): 64-char limit breaks tool search. https://github.com/anthropics/claude-code/issues/19882
- Gemini CLI #19599 (closed 2026-05-21, opened 2026-02-20): sub-agents fail "Invalid tool name" with MCP tools. https://github.com/google-gemini/gemini-cli/issues/19599
- Codex #42088 (open 2026-09-01): `function_call_output` emitted without `call_id` fails strict upstreams 400. https://github.com/openai/codex/issues/42088
- Codex #62562 (open 2026-11-19): Multi-Agent V2 unreadable worker messages via third-party Responses gateway. https://github.com/openai/codex/issues/62562
- SGLang #17853 (closed, 2026-01-28): `/v1/responses` limited compat when input is array. https://github.com/sgl-project/sglang/issues/17853
- llama.cpp #23553 (closed same day 2026-05-23): Responses tool output validation accepted only `input_text`, rejected `output_text`.
  https://github.com/ggml-org/llama.cpp/issues/23553
- LiteLLM #48832 (closed 2026-10-28 opened, fixed 2026-10-30): `responses()` sends `[{"type":"input_text","text":""}]` as literal JSON text to provider; reporter called it "low impact". https://github.com/BerriAI/litellm/issues/48832

B3. Frequency/severity: several reports describe total blockers; many closed by stale bots; no public per-release pass-rate denominator. (analysis; label as inference)

---

## C. Q2 — Competitor / substitute claims

C1. CompatCanary: MIT, v0.2.2, 7 deterministic live probes (model discovery, chat, chat streaming, forced tool call, strict JSON-schema output, Responses, Responses streaming), no coding-agent binary, no MCP, no version matrix. https://github.com/CognizenOrg/compatcanary
C2. LiteLLM documents CompatCanary as open-source conformance scanner (setup pinned LiteLLM 1.91.1). https://docs.litellm.ai/docs/projects/CompatCanary
C3. Open Responses spec v2026-04-24, Acceptance Tests = 10 HTTP tests (basic text, assistant phase, output phase schema, streaming, system prompt, tool calling, image input, multi-turn); tool test verifies `function_call` output, not tool-result arrays. https://www.openresponses.org/compliance ; https://www.openresponses.org/specification
C4. MCP conformance suite: official Apache-2.0, v0.2.0 dated 17 Dec 2026, spec revisions 2025-03-26 through 2026-07-28, runs client as command, MCP only. https://github.com/modelcontextprotocol/conformance
C5. Bifrost CLI tests (`cli/scripts/testconfigure.py`) build/run real CLI to check config output, no inference compat. https://github.com/maximhq/bifrost/blob/main/cli/scripts/testconfigure.py
C6. Bifrost provider harness: 725-request, 12-folder Postman/newman harness; no agent binaries. https://docs.getbifrost.ai/providers/test-harness-coverage
C7. Bifrost compat plugin does runtime transforms. https://docs.getbifrost.ai/features/compat-plugin
C8. LiteLLM PRD #26476 (opened 2026-04-25, closed as not planned) proposed Claude Code compat matrix: real headless CLI, 3 models per cell, daily cron, PR gate. https://github.com/BerriAI/litellm/issues/26476
C9. LiteLLM #26479 CircleCI PR gate: resolves Claude Code version >=3 days old from npm, boots proxy from PR, installs real CLI, blocks merge. Closed. https://github.com/BerriAI/litellm/issues/26479
C10. Kong: checks Claude Code `latest` hourly, tests each release through AI Gateway in 4 provider modes against a mock model provider; real CLI; tool calls/sub-agents, header/body forwarding; latest AI Gateway only; no Bedrock/Vertex modes; no public price. https://developer.konghq.com/ai-gateway/claude-code-compatibility/
C11. vLLM API-server tests cover its own surface, not external agent binaries. https://docs.vllm.ai/en/stable/serving/openai_compatible_server/
C12. SGLang test file exercises own OpenAI server; no Codex/gateway matrix. https://github.com/sgl-project/sglang/blob/main/test/registered/openai_server/basic/test_openai_server.py
C13. Promptfoo: MIT OSS eval/red-team, MCP proxy; Community free 10k probes/mo; ~28.8k GitHub stars. https://www.promptfoo.dev/pricing
C14. LangSmith: Developer $0/seat 5k traces/mo, Plus $39/seat/mo, Enterprise custom. https://www.langchain.com/pricing
C15. Braintrust Pro $249/mo. https://www.braintrust.dev/pricing
C16. Confident AI: $0 / $200/mo / $2,000/mo. https://www.confident-ai.com/pricing
C17. W&B Weave free 1GB/mo; Pro price unconfirmed. https://wandb.ai/site/evaluations/
C18. PactFlow: consumer-driven contract testing, MCP server; pricing now under SmartBear/Swagger, current public price not retrieved (Q7 lists $127/mo monthly, $115.42/mo yearly from a secondary source). https://pactflow.io/blog/pactflow-mcp-server/
C19. WireMock: record/replay, AI-native API simulation, MCP; Cloud free 1,000 calls/mo. https://www.wiremock.io/get-pricing ; https://wiremock.org/docs/record-playback/
C20. Checkly: Hobby $0; Starter $24/mo annual; Team $64/mo annual; status pages $9/$30/mo. https://www.checklyhq.com/pricing/
C21. Datadog synthetics per-run; secondary cites $5/10k API, $12/1k browser. https://www.datadoghq.com/pricing/
C22. Grafana Cloud synthetics $19/mo platform + usage; enterprise $25,000/yr minimum (Q2). https://grafana.com/pricing/
C23. Postman: Free $0, Solo $9/mo, Team $19/user/mo annual; no built-in agent conformance. https://www.postman.com/pricing/
C24. No surveyed tool combines real agent binaries × multiple versions × multiple gateways × multiple servers. (aggregate judgment; label as assessment, not a single-source fact)

---

## D. Q3 — Cheaper-alternative claims

D1. SGLang #33867 environment: sglang 0.5.16, Codex 0.151.0; reporter names root cause.
D2. Codex `codex-rs/core/tests/common/responses.rs` ~1,949 lines, WireMock mock responses, `function_call_output` helpers, `validate_request_body_invariants`. https://raw.githubusercontent.com/openai/codex/main/codex-rs/core/tests/common/responses.rs
D3. swiss-ai/model-compatibility-suite: Apache-2.0, 7 suites / 31 tests (Q3) — local clone counted 77 test functions; `--record-responses`; 58 commits 2026-06-29..2026-11-25. https://github.com/swiss-ai/model-compatibility-suite
D4. ngrok AI Gateway translates 5 API formats, reports removed/changed params in `Ngrok-AIG-Removed-Params` header. https://ngrok.com/docs/ai-gateway/guides/use-any-model-with-any-sdk
D5. Portkey canary 95/5; LiteLLM Gateway API weighted canary. https://portkey.ai/docs/product/ai-gateway/canary-testing ; https://docs.litellm.ai/docs/proxy/deploy/ha/canary
D6. SGLang fix PR #33990 touched 9 lines in `serving_responses.py` + 33 lines of regression test; PR #35216 added `test_responses_codex_compat.py` 190 lines. (verify via local git clone or GitHub HTML)
D7. LiteLLM #48832 fixed 2026-10-30.
D8. GitHub Actions $0.006/min Linux 2-core, $0.002 Linux 1-core, $0.010 Windows 2-core, $0.062 macOS; public repos standard runners free. https://docs.github.com/en/billing/concepts/product-billing/github-actions
D9. Checkly $24/mo Starter (25,000 API runs), $64/mo Team; PactFlow free Starter (2 integrations), $115.42/mo yearly ($127 monthly); WireMock Cloud free 1,000 calls/mo. (URLs as in C18-C20)
D10. Implementation effort: few hundred lines / 1-3 engineer-days for one recorded session + assertions (inference, label as such).
D11. Public substitute stack ~$0-130/month (derived from list prices; label as arithmetic).

---

## E. Q4 — Customer/budget claims

E1. OpenAI gateway compatibility page: qualification checklist covering SSE, conversation continuation, function-call/`function_call_output` pairing, auth, routing metadata, errors; warns "Test each client you plan to support." https://learn.chatgpt.com/docs/enterprise/gateway-compatibility ; https://learn.chatgpt.com/docs/enterprise/roll-out-a-gateway
E2. Vercel AI Gateway runs `/codex/v1` with proprietary `ModelsResponse`; docs say "Codex 0.160.1 through 0.165.0 load no models at all when the line is set." https://vercel.com/docs/ai-gateway/coding-agents/openai-codex
E3. LiteLLM docs: "There is no Codex compatibility matrix at this stage so you'll want to check the other features on your route prior to rollout." — search finds this quote on the client-setup overview page, not the `codex_cli` page (verify exact location). Also documents Codex CLI 0.159+ for catalog pull, tested on 0.154, `stream_idle_timeout_ms` 7,200,000. https://docs.litellm.ai/docs/proxy/client_setup/overview ; https://docs.litellm.ai/docs/proxy/client_setup/codex_cli
E4. TrueFoundry per-tool base-URL matrix for 15+ agents/IDEs. https://www.truefoundry.com/docs/ai-gateway/tool-endpoint-matrix
E5. Portkey is Prisma AIRS AI Gateway under Palo Alto Networks, quote-based pricing. https://portkey.ai/pricing
E6. Cloudflare AI Gateway Enterprise tier (invoiced, waived 5% credit fee, custom rate limits). https://developers.cloudflare.com/ai-gateway/reference/pricing/enterprise/
E7. Other Codex setup docs: Kong, ngrok, Coder, Glean AI Gateway, AI-Router, nanocode. (verify at least Kong/ngrok/Coder links)
E8. Fireworks docs document Codex namespace expansion constraints + troubleshooting table. https://docs.fireworks.ai/guides/response-api
E9. Baseten Switch local gateway + Grid. https://docs.baseten.co/inference/model-apis/coding-agents
E10. NVIDIA NeMo Relay support matrix pins Codex CLI minimum 0.143.0; rejects older/prerelease at install/diagnostics. https://docs.nvidia.com/nemo/relay/v0.11.3/reference/support-matrix
E11. Together Link for Claude Code, Codex, OpenCode, Pi Code. https://docs.together.ai/docs/using-together-with-litellm
E12. Fireworks $1.505B Series D at $17.5B on 2026-07-16; reported talks ~$32B by 2026-12-16 (low-reliability source). https://finance.yahoo.com/technology/ai/articles/fireworks-ai-raises-1-5-174637439.html ; https://aiweekly.co/alerts/fireworks-ai-nears-32b-valuation-in-atreides-valor-round
E13. Baseten $13B Series F June 2026; reportedly raised again Dec 2026 at $26-30B (low-reliability source); 118 open roles incl. Forward Deployed Engineer. https://finance.yahoo.com/technology/ai/articles/tsg-invest-adds-baseten-venture-150000726.html ; https://cryptobriefing.com/baseten-raises-3-billion-ai-inference ; https://jobs.ashbyhq.com/baseten
E14. Codex `rust-v0.180.0` published 2026-12-23 and ~13 `0.181.0-alpha.*` builds in 24h. https://api.github.com/repos/openai/codex/releases (API may be rate-limited; try HTML https://github.com/openai/codex/releases)
E15. 79 open Codex issues with "gateway" in title; 265 issues/PRs mention `function_call_output`. https://api.github.com/search/issues?q=repo:openai/codex+gateway+in:title (rate-limited; verify via HTML search if possible)
E16. SineFrame M3 (2026-10-10) test: 5 of 10 MCP features split Claude Code 2.1.287 and Codex 0.162.0; "never failed on the same feature"; "about 28 issues like these were open". https://m3.sineframe.com/blog/claude-code-vs-codex-mcp
E17. Claude Code docs vendor workarounds for JSON Schema combinators. https://code.claude.com/docs/en/mcp
E18. Langfuse Codex plugin + beta gateway, "Codex CLI 0.157 or later", "Verified with Codex 0.157.0". https://langfuse.com/integrations/developer-tools/codex-gateway
E19. LangSmith "coding agent metadata contract" with `ls_integration` values. https://docs.langchain.com/langsmith/coding-agent-metadata-contract
E20. OSS alternatives: `llm-compat` "coding-agent compatibility profiles" https://github.com/Cog241/llm-compat ; M3 Harness Quirks Matrix https://github.com/sineframe/m3
E21. Ranked shortlist / willingness-to-pay conclusions are inference (label clearly).

---

## F. Q5 — Feasibility / economics claims

F1. Codex core integration suite uses WireMock and `responses::start_mock_server()`/`sse()`. https://github.com/openai/codex/tree/main/codex-rs/core/tests/suite ; https://raw.githubusercontent.com/openai/codex/main/codex-rs/core/tests/responses_headers.rs
F2. Codex CLI surfaces: `codex exec`, `codex mcp`, `/permissions`. https://developers.openai.com/codex/cli/
F3. Codex release assets sizes: aarch64-darwin 121.7 MB, aarch64-linux-musl 128.8 MB, aarch64-windows 348.0 MB. https://api.github.com/repos/openai/codex/releases/tags/rust-v0.180.0
F4. OS-specific sandboxes: Seatbelt macOS, bubblewrap+seccomp Linux, Windows isolation; deny-read globs enumerated at process start. https://learn.chatgpt.com/docs/permissions
F5. Licensing: SGLang 1.0.1 Apache-2.0; vLLM 0.35.0 Apache-2.0; LiteLLM 1.115.0 MIT. https://pypi.org/pypi/sglang/json (and vllm, litellm PyPI)
F6. Codex Apache-2.0; OpenAI does not accept external PRs. https://api.github.com/repos/openai/codex ; https://raw.githubusercontent.com/openai/codex/main/docs/contributing.md
F7. Claude Code proprietary, npm license `SEE LICENSE IN README.md`; legal page: must not modify binary, must not remove auth, each end user must authenticate with own credentials, no paying/reselling/intermediating Claude usage. https://code.claude.com/docs/en/legal-and-compliance ; https://registry.npmjs.org/@anthropic-ai/claude-code
F8. Secret exposure incidents: Microsoft Threat Intelligence Claude Code GitHub Action (2026-06-05); Docker Sandboxes bug leaking API keys via agent kits. https://www.microsoft.com/en-us/security/blog/2026/06/05/securing-ci-cd-in-agentic-world-claude-code-github-action-case/ ; https://bleepingcomputer.com/news/security/docker-sandboxes-bug-could-leak-ai-api-keys-via-malicious-updates
F9. Cadence: `@openai/codex` 7,253 versions / 227 stable since 2025-04-16; Claude Code 592 versions since 2025-02-24; `opencode-ai` 12,268 since 2025-05-31; LiteLLM 100 releases 2026-11-11..2026-12-23 (~2.4/day); SGLang 66 releases, v1.0.1 2026-12-22; vLLM v0.35.0 2026-12-08, two-week cadence since Nov 2025. https://registry.npmjs.org/@openai/codex ; https://registry.npmjs.org/@anthropic-ai/claude-code ; https://registry.npmjs.org/opencode-ai ; https://api.github.com/repos/BerriAI/litellm/releases ; https://api.github.com/repos/sgl-project/sglang/releases ; https://vllm.ai/blog/2026-07-16-keeping-vllm-production-quality
F10. MCP: five dated revisions 2024-11-05 through 2026-07-28; 2026-07-28 removes sessions and `initialize`; modern/legacy/dual-era matrix; 12-month deprecation clock. https://nhimg.org/mcp-spec-version-tracker (secondary; verify against modelcontextprotocol.io spec/changelog if possible)
F11. Matrix 4 clients x 3 versions x 3 OS x 4 servers x 2 server versions x 2 MCP eras = 576 cells; 10 min/cell = 96 h/sweep. (arithmetic assumption)
F12. GitHub runner prices as D8; 576-cell weekly sweep ~$615/mo, daily ~$4,300/mo. (arithmetic)
F13. Hetzner prices: CX23 EUR 5.99, CX33 EUR 8.99, CX43 EUR 16.49, CPX22 EUR 19.99. https://vpsfor.dev/posts/hetzner-cx22-pricing-2026/ (secondary)
F14. vLLM CI June 2026: 13M job minutes, 1,400 concurrent runners peak, 37 test groups, 266 jobs, 58 runner queues, donated hardware; nightly CI-analyzer bot ~1.5 auto-revert PRs/day, culprit right ~70%; roadmap includes auto test selection, flaky quarantine, exit-code handling, infra detection. https://vllm.ai/blog/2026-07-16-keeping-vllm-production-quality
F15. arXiv 2609.20625 "Chronicle: Cut-Point Replay for Regression Testing of LLM Agents": stubbing every model boundary caught none of mutants cut-point replay caught; responses non-deterministic. https://arxiv.org/abs/2609.20625v1
F16. SGLang `test_serving_responses.py` 2,184 lines, 46 tests (Q5) — local v1.0.1 count was 34 tests; main branch may differ. Tests named `test_function_call_output_keeps_media_parts`, `test_function_call_output_image_flattens_on_a_text_only_model`, `test_previous_response_replays_assistant_text_not_instructions`. https://raw.githubusercontent.com/sgl-project/sglang/main/test/registered/unit/entrypoints/openai/test_serving_responses.py
F17. Cost model: 2.5 FTE, $12.5k-$21k/mo blended, labor 85-95%, total $5k-$60k/mo. (assumption; label)
F18. LiteLLM `tests/unit` "can only run mock tests"; suite "1000+ tests". https://github.com/BerriAI/litellm/tree/main/tests (verify quote)

---

## G. Q6 — Defensibility / strategic claims

G1. OGX provider compatibility matrix auto-generated by script from integration-test recordings; 103 passing OpenAI features vs 2 for vLLM and 6 for Ollama. https://ogx-ai.github.io/docs/api-openai/provider_matrix
G2. Bifrost per-provider support matrix; many gaps in Responses/batch/files/rerank. https://docs.getbifrost.ai/providers/supported-providers/overview
G3. agentbreakingchanges.com aggregates 23 coding agents, daily, weekly email. https://agentbreakingchanges.com/
G4. apiwatch tracks 33 OpenAI changes (our spot check observed 37) with dates/remediation. https://apiwatch.reignventures.co/vendors/openai
G5. breakwatch advertises free OpenAI changelog updated every few hours; radar URL returns HTTP 402. https://www.breakwatch.ai/radar/openai
G6. OpenAI `/v1/models` exposes `shutdown_date`; Anthropic `lifecycle`/`retires_at`; OpenAPI specs diffable on schedule. https://apibreak.dev/learn/llm-provider-breaking-changes
G7. OpenAI deprecation table: dozens of models/endpoints with shutdown dates through 2027; min notice 6 months GA, 3 months specialized, as little as 2 weeks preview. https://developers.openai.com/api/docs/deprecations
G8. Notice periods: Anthropic 60 days, Google no published minimum, Together 3-day redirects and 2-3 weeks serverless, OpenRouter single `v1` with no date pinning. https://apibreak.dev/learn/llm-provider-breaking-changes
G9. Vercel AI Gateway bundles failover, fallbacks, caching, logs, cost tracking, budgets, zero token markup; routes Codex/Claude Code. https://vercel.com/docs/ai-gateway
G10. Cloudflare AI Gateway all plans: retries, fallback, logging, analytics, caching, rate limiting. https://developers.cloudflare.com/ai-gateway/
G11. LiteLLM raised $24.7M led by Kleiner Perkins, >$25M ARR growing 6x in 12 months, 140+ providers, >half Fortune 1000, plans observability/autorouting/evals. Original PRNewswire URL from Q6 returns 404; verified via Morningstar mirror: https://www.morningstar.com/news/pr-newswire/20261208sf14234/litellm-raises-247m-led-by-kleiner-perkins-to-become-the-control-layer-for-enterprise-ai
G12. Vercel positions AI Gateway against Datadog AI Gateway, OpenRouter, Netlify, Neon. https://vercel.com/docs/ai-gateway
G13. MCP SDK tiers: 100% pass rate Tier 1, relegation after four weeks of failures. https://modelcontextprotocol.io/community/sdk-tiers
G14. A2A v1.0 with 150+ supporting orgs, Azure AI Foundry/Copilot Studio, AWS Bedrock AgentCore. https://www.linuxfoundation.org/press/a2a-protocol-surpasses-150-organizations-lands-in-major-cloud-platforms-and-sees-enterprise-production-use-in-first-year
G15. CNCF Kubernetes conformance: 90+ certified offerings, yearly re-certification, Sonobuoy. https://www.cncf.io/training/certification/software-conformance/
G16. Strix issue #1269 asks for Verified/Community/Untested provider conformance framework. https://github.com/usestrix/strix/issues/1269
G17. `vllm-sglang-tool-call-parser-debugger` on PyPI. https://pypi.org/project/vllm-sglang-tool-call-parser-debugger/
G18. futurefeed article: "$4B coding-agent ARR", "feature set that Microsoft and Google will commoditize within 24 months", vertical/workflow-specific defensibility. https://www.futurefeed.to/post/developer-tools-in-2026-where-the-next-1b-companies-are-built
G19. Vercel AI Gateway governed by provider terms + Vercel AI Product Terms; no source permits/forbids systematic compatibility testing. https://vercel.com/docs/ai-gateway
G20. Bull/bear/change-balance judgments are analysis (label).

---

## H. Q7 — Pricing / market claims

H1. Postman Solo $9/mo ($12 monthly), Team $19/user/mo annual ($23 monthly), Enterprise $49/user/mo. (secondary source https://devshot.co/blog/postman-pricing; cross-check primary https://www.postman.com/pricing/)
H2. LangSmith Plus $39/user/mo, free Developer tier. (secondary https://costbench.com/software/ai-observability/langsmith/; primary https://www.langchain.com/pricing)
H3. Checkly Detect Starter $29/mo ($24 annual), Team $80/mo ($64 annual), $163/mo full stack. (secondary https://hyperping.com/blog/checkly-pricing; primary https://www.checklyhq.com/pricing/)
H4. Datadog Synthetics $5/10k API runs, $12/1k browser runs. (secondary https://loadster.com/compare/datadog-synthetic-monitoring-alternatives/)
H5. Grafana Cloud synthetics per 10k executions. https://grafana.com/docs/grafana-cloud/platform/pricing-and-usage/synthetic-monitoring.md
H6. PactFlow Team $127/mo monthly or $115.42/mo yearly ($1,385/yr), free Starter. (secondary https://apis.io/plans/pactflow/pactflow-plans-pricing/)
H7. BrowserStack Live Desktop $29/user/mo, Automate from $99/mo per parallel, App Automate/Percy $199/mo annual. (secondary https://www.testmuai.com/blog/browserstack-pricing/)
H8. Braintrust Pro $249/mo; Arize AX Pro $50/mo; Confident AI $200/$2,000. https://docs.braintrust.dev/plans-and-limits ; https://arize.com/pricing/ ; (Confident secondary https://costbench.com/software/ai-evaluation/confident-ai/)
H9. Promptfoo MIT, free Community, contact-sales enterprise. (secondary https://toolradar.com/tools/promptfoo/pricing)
H10. SOC 2 Type II auditor fees $7,000-$20,000; first-year all-in $25,000-$50,000. https://www.aetos-data.com/answers-insights/how-much-is-a-soc-2-audit-and-how-long-does-it-take (vendor article; secondary)
H11. API integration consulting listings $40-$82/hr. https://lakewaywebdevelopment.com/blog/api-integration-consulting-rates (secondary)
H12. Market sizes: AI gateway $0.88B 2025 (Yahoo); API testing $1.52B; synthetic monitoring ~$1.59B 2025; AI inference $113.5B 2025. (vendor market-research; secondary, treat as directional)
H13. OpenRouter ~$140M annualized revenue July 2026. https://sacra.com/research/openrouter-growing-29-mom-at-140m-year/
H14. Named universe: 12 LLM gateways index; 18 GPU clouds; 160+ CLI agents. https://aiprosol.com/llm-gateways ; https://valueaddvc.com/blog/best-gpu-cloud-providers-2026-coreweave-lambda-nebius-together ; https://github.com/bradAGI/awesome-cli-coding-agents
H15. $500 = ~13 Postman Team seats for a month; 2-6 months of Checkly/Braintrust; 2.5 months of Confident AI Starter. (arithmetic)
H16. TAM scenarios ($9k/yr, $40k/yr, $245k/yr) and $1M ARR = ~830 subs at $100/mo or ~2,000 reviews/yr. (assumption; label explicitly)
H17. 3-6 setup/triage + 5 execution = 8-11h; at $100/hr = $800-1,100 > $500. (assumption; label)

---

## I. Q8 — Bear-case claims

I1. llama.cpp #23553 closed same day in May 2026. (see B2)
I2. vLLM publishes official Codex integration guide. https://docs.vllm.ai/en/latest/serving/integrations/codex/
I3. OpenRouter Responses docs: `function_call_output.output` accepts string or array of `input_text`/`input_image`/`input_file`. https://openrouter.ai/docs/api_reference/responses/tool-calling
I4. Codex churn: 13 stable releases in 30 days to 2026-12-23, median gap 1.9 days, 903 releases since April 2025. https://retroaitracker.com/codex/release-notes (secondary; verify via npm/GitHub releases if possible)
I5. LiteLLM $24.7M raise > $25M ARR (see G11); OpenRouter raised $113M at ~$1.3B post-money May 2026. https://techcrunch.com/2026/05/26/openrouter-more-than-doubles-valuation-to-1-3b-in-a-year/
I6. Portkey acquired by Palo Alto Networks for $117M; DeepInfra raised $107M. https://getnadir.com/blog/250m-ai-routing-funding-mandatory-infrastructure/ (secondary; verify Portkey price vs PANW press release)
I7. 22 inference providers in one directory. https://tokenmeter.info/
I8. CB Insights 2026: 431 VC-backed shutdowns; 43% poor PMF, 29% bad timing, 19% unit economics, 70% running out of capital. https://www.cbinsights.com/research/report/startup-failure-reasons-top/
I9. arXiv 2311.12139 (~75% startup failure); arXiv 1709.04749 (>90% software startup failure, self-destruction). https://arxiv.org/abs/2311.12139v1 ; https://arxiv.org/abs/1709.04749v1
I10. AI consulting rates 2026: $75-$350/hr, boutiques $150-$350+. https://www.groovyweb.co/blog/ai-consulting-rates-2026 (secondary)
I11. TareCount: $2,500 flat support-billing audit, free browser sample, ARS-1 standard. https://tarecount.com/
I12. CacheSentry: 0-star, 0-fork, 38 commits, last commit 2026-06-29. https://github.com/PS4Emp/cachesentry
I13. OpenAI usage policies: prior review/approval for model routers/AI gateways offering third-party access to OpenAI models, effective 2026-11-20. Primary pages: https://openai.com/index/broad-access-through-consistent-standards/ ; https://openai.com/policies/usage-policies/ ; https://help.openai.com/en/articles/12092907-november-2026-usage-policies-update (Q8 cited a cryptobriefing article; prefer primary)
I14. Codex repo 139,897 stars, 30,825 open issues (2026-12-24). https://api.github.com/repos/openai/codex (verify via HTML)
I15. Free alternatives: LLMCompat endpoint tester https://llmcompat.com/tools/openai-api-compatibility-tester ; llm-comply https://llm-rosetta.readthedocs.io/en/latest/gateway/validation-comply/ ; llm-test-studio https://github.com/894x/llm-test-studio ; DeltaLLM https://docs.deltallm.io/en/latest/api/openai-sdk-compatibility/
I16. vLLM Codex guide stresses strong tool-calling model needed; gateway accepting a field doesn't prove model capability. https://docs.vllm.ai/en/latest/serving/integrations/codex/
I17. Note decision rule: "Proceed when two teams demonstrate a repeated gap beyond their existing checks and one pays for a review." (check against the supplied note text)
I18. Q8 funnel arithmetic: 7d x 8h x $100 = $5,600; one $500 sale recovers 8.9%; break-even 11.2 sales. (arithmetic with unstated 8h/day assumption)
I19. Q8 claims "note is internally inconsistent ... elsewhere refers to 'two paying validations'". Search the supplied note text for "two paying validations" — if absent, flag as fabricated/incorrect.

---

## J. Known contradictions and corrections to adjudicate

J1. **SGLang fix status.** Q1 says SGLang #33867 "was never fixed, only abandoned"; Q4 says "upstream fix is still unmerged"; Q8 says "remaining work is PR #35216". Local git evidence says a fix for array tool output merged in PR #38690 on 2026-09-12 (v0.5.20+), but the narrow PR #33990 was closed unmerged and broader PR #35216 remains open. Verify PR #38690/#33990/#35216 state and what #38690 changed. If our git evidence holds, Q1/Q4 must be corrected: the array-output bug was fixed in September 2026; what remains open is broader Codex compat (custom/namespace tools, agent_message).
J2. **Q8 note inconsistency.** Verify whether the note ever says "two paying validations". If not, Q8's claim is wrong.
J3. **apiwatch count.** Q6 says 33; our check saw 37. Verify page.
J4. **MCS test count.** Q3 says 31 tests; local clone has 77 test functions. Verify repo README/npm output.
J5. **SGLang test count.** Q5 says 2,184 lines / 46 tests; local v1.0.1 has 34 tests. Check main branch.
J6. **SGLang v1.0.1 date.** Q5 says 2026-12-22 (GitHub release); git tag commit 2026-12-16. Probably release vs commit; confirm.
J7. **LiteLLM quote location.** Q4 cites `codex_cli` page; quote found on `client_setup/overview`.
J8. **LiteLLM PRNewswire URL** in Q6 404s; Morningstar mirror verified. Keep mirror, note original inaccessible.
J9. **Bifrost #10709 model name** `gpt-6.2-sol` — confirm exact string; flag if invented.
J10. **Portkey $117M** — completion verified via PANW press release (2026-05-29); price only in secondary.
J11. **Q7 prices** are mostly secondary (devshot, costbench, hyperping, loadster, apis.io, testmuai, toolradar, aetos-data, lakewaywebdevelopment). Verify a sample against primary vendor pages; flag any materially wrong.
J12. **Q4/Q8 funding valuations** from secondary sources for the highest numbers (Fireworks ~$32B talks; Baseten $26-30B). Confirm or mark as reported/unconfirmed.
J13. **Q5 MCP revision claims** rest on nhimg.org secondary tracker; verify against official MCP spec/changelog.
J14. **Q5/F15 arXiv ID** `2609.20625` — confirm the paper exists with that title and the mutation finding. (Also confirm whether v1 URL resolves.)
J15. **Q8/I8 CB Insights 431 shutdowns** — verify page/numbers.
J16. **Q6/G16 Strix issue #1269 and G13 MCP SDK tiers** — verify.
J17. **Q7/H12 market sizes** — secondary market-research vendors; keep only as directional or drop precise numbers.
J18. **Q2/C17 W&B Weave price** and **C18 PactFlow current price** — explicitly unconfirmed in Q2; Q7 supplies secondary numbers. Decide what to report.

## K. What the verifier must return

For each claim (or group), mark: SUPPORTED / INFERENCE-AS-FACT / CONTRADICTED / STALE /
SINGLE-SOURCE-CONTESTED / UNVERIFIABLE (give reason). Include a severity and a one-line
correction. At the end give an overall verdict: are any H-severity claims wrong, and does
any correction change the top-line conclusion that the technical failure is real but the
commercial case is unproven?
