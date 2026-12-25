# Cheaper alternatives: controlled comparison

Question: what would a gateway or hosted-inference vendor actually use instead of paying for
an external compatibility review, and how far does each substitute go?

## What was tested locally

| Alternative | What it is | Does it catch the 0.150.0 -> 0.151.0 `function_call_output` change? | Effort / cost |
|---|---|---|---|
| Version pinning | Freeze Codex and gateway/server versions | Only if the pinned pair was tested; does not detect a new client | Near zero |
| Recorded request replay (WireMock / custom script) | Capture a real session, replay exact body through gateway/server | Yes, if the replay includes a `function_call_output` array and asserts acceptance/content | ~1-3 engineer-days for one pair; CI ~$0.03 per 5-min Linux job |
| Schema/converter unit test | Validate function_call_output against target chat schema | Yes; `experiments/minimal_check.py` (18 LOC) catches accept vs `schema_reject` in 0.73 s | Hours |
| Gateway normalization | Server/gateway converts arrays to strings or preserves media | Depends on gateway; hides upstream variance for that route | Product feature, not a test |
| Canary / weighted rollout | Route 5% traffic to new version | Detects breakage after users hit it; limits blast radius | Product feature |
| Status page | Communicate outage | No detection | Monitoring fee |
| MCP conformance suite | Tests MCP protocol, not model API | No | Free |
| CompatCanary | 7 live HTTP probes (model discovery, chat, streaming, forced tool call, JSON schema, Responses, Responses streaming) | No: no `function_call_output` test; no agent binary, no version matrix | Free/MIT |
| Open Responses acceptance suite | 10 browser/HTTP tests + CLI-only WebSocket tests; tool calling checks `function_call` only | No: tool-result array not exercised | Free |
| swiss-ai/model-compatibility-suite | 90 test functions (77 in suites), Chat Completions `role: tool`, `--record-responses` | No `/v1/responses` function_call_output tests | Free/Apache-2.0 |
| Codex's own WireMock tests | `codex-rs/core/tests/common/responses.rs` (~1,949 lines) | No: encodes `input_text` arrays as expected; checks client request shape, not server rejection | Internal to Codex |
| Kong AI Gateway tests | Real Claude Code latest, hourly, 4 provider modes, mock model | Only one agent, latest-only, Claude Code/Messages path, not Codex/Responses | Bundled commercial |
| LiteLLM internal matrix / PR gate | Real Claude Code CLI in headless mode, 3 models, PR gate | One agent, one gateway; PRD #26476 closed as not planned; #26479 closed | Internal |
| Bifrost provider harness | 725-request Postman/newman gateway translation suite | No agent binaries; broad gateway translation coverage | Bundled commercial |
| Promptfoo / LangSmith / Braintrust / Confident AI / Weave | Eval and observability | No wire-conformance model for agent payloads | $0-$2,000/mo |
| Pact / PactFlow, WireMock Cloud, Checkly, Datadog, Grafana, Postman | Generic contract/replay/synthetic monitoring | Requires hand-built AI-specific assertions | $0-$127/mo |

## Local experiment results

- `experiments/compatcanary`: only `responses.basic` and `responses.streaming` suites; no
  `function_call_output`; 7 probes total; v0.2.2 MIT.
- `experiments/mcs`: 90 test functions; uses Chat Completions `role: tool`; no `/v1/responses`
  or `function_call_output` coverage. `--record-responses` records requests, does not assert
  compatibility.
- `codex-rs/core/tests/common/responses.rs`: encodes arrays as expected; `validate_request_body_invariants`
  checks call_id/orphan pairing only. It cannot catch a downstream server rejecting the array.
- `experiments/minimal_check.py`: 18 lines, 0.73 s, distinguishes 0.150.0 accepted from 0.151.0
  `schema_reject`.
- Full kit is 638 LOC; replay of 12 sessions takes ~4.8 s; client binaries are ~441/460 MB each.

## Cost comparison

- GitHub Actions Linux 2-core: $0.006/min -> $0.03 per 5-min job -> ~$0.60/month at 20 runs.
- 576-cell matrix (4 clients x 3 versions x 3 OS x 4 servers x 2 server versions x 2 MCP eras):
  96 h/sweep at 10 min/cell -> ~$615/mo weekly, ~$4,300/mo daily (one-third macOS cells).
- External review price in the note: $500 one-off; realistic effort 8-11 h at $100/hr =
  $800-1,100, so it clears only if templated/setup <2 h.
- Substitute stack list price: roughly $0-130/month (Checkly/PactFlow/WireMock tiers), plus
  engineer time to build assertions.

## When a paid review adds value

1. A certified matrix across many client x gateway x server x model x version cells, not one pair.
2. Proprietary clients whose payloads cannot be inspected or redistributed.
3. Silent semantic corruption (e.g. assistant-turn splitting, instruction loss) where a 200
   response hides the failure.
4. Evidence required by a customer, SLA, security review, or procurement.
5. Maintaining a history of known breakages and re-test results over time.

## When it does not

- One pinned pair can be covered by a recorded session plus a schema assertion in hours.
- Gateway normalization absorbs the variance; canary rollout limits blast radius.
- Upstream fixes arrive: SGLang fixed the array bug in PR #38690 (2026-09-12) and media
  preservation in PR #52650 (2026-12-01).
- A free public tracker or conformance suite is enough for the buyer's decision.

## Verdict

For the specific founder experiment, a cheap recorded replay/schema test is a direct substitute.
A paid review can only defend itself on breadth (multi-version/multi-vendor matrix), maintained
history, and a human verdict. That is the narrow scope any v1 would have to prove.
