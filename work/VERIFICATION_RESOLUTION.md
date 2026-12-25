# Verification resolution log

Verifier: `agent-8` (read-only explore subagent), 2026-12-24.
Input: `work/findings_for_verification.md`.
Rule: every flagged issue is either corrected in the report or carried explicitly as a limitation.

| # | Claim IDs | Severity | Verifier verdict | Resolution |
|---|---|---|---|---|
| 1 | J1/A6 SGLang fix status | H | CONTRADICTED (Q1/Q4) | Corrected: array-output bug fixed by PR #38690 (merged 2026-09-12, first release v0.5.20 2026-09-18); media preservation by PR #52650 (merged 2026-12-01, v1.0.1). PR #33990 closed unmerged; PR #35216 (broader Codex compat) open. |
| 2 | A3 fidelity | M | SUPPORTED | No change. Reran `fidelity_check.py`; lossy join and media drops confirmed. |
| 3 | A6/J6 v1.0.1 date | M | CONTRADICTED (commit date) | Corrected: tagged commit 2026-12-18; release published 2026-12-22. |
| 4 | J3 apiwatch | M | CONTRADICTED | Corrected to 37 changes. |
| 5 | J4 MCS test count | M | CONTRADICTED | Corrected: 90 test functions (77 in suites, 14 unit), not 31. |
| 6 | J5 SGLang tests | L | SUPPORTED-WITH-CORRECTION | Corrected: main branch 2,185 lines / 46 tests; v1.0.1 1,702 lines / 34 tests. |
| 7 | J2/I19 "two paying validations" | M | UNVERIFIABLE/CONTRADICTED | Removed Q8's inconsistency claim. Note's actual rule is "one pays for a review". The founder note text itself is not on disk; limitation noted. |
| 8 | J7 LiteLLM quote | L | SUPPORTED-WITH-CORRECTION | Re-cited to `docs.litellm.ai/docs/proxy/client_setup/overview`. |
| 9 | J8 PRNewswire URL | L | STALE | Original PRNewswire URL resolves (HTTP 200 at recheck). Use original, keep Morningstar mirror; removed the "404" note. |
| 10 | J10 Portkey $117M | M | SINGLE-SOURCE-CONTESTED on price | Corrected: completion 2026-05-29 confirmed; $117M reported only, not in press release. |
| 11 | I13 OpenAI policy | M | SUPPORTED-WITH-CORRECTION | Corrected term to "model-access intermediary platform or other service that enables third parties to directly access OpenAI models"; effective 2026-11-20 confirmed. |
| 12 | E1 gateway quote | M | UNVERIFIABLE as quote | Replaced with actual checklist wording: "Record evidence for each deployed combination of client, gateway, and model"; "Test each client" is a paraphrase. |
| 13 | I16 vLLM guide | L | INFERENCE-AS-FACT | First clause sourced ("Codex requires a model with strong tool calling capabilities"); second clause labeled inference. |
| 14 | C3 Open Responses tests | L | SUPPORTED-WITH-CORRECTION | Corrected: 10 browser/HTTP tests incl. 2 compaction tests, plus CLI-only WebSocket tests; tool test checks `function_call` only. |
| 15 | C4 MCP conformance license | L | SUPPORTED-WITH-CORRECTION | Corrected: license in transition MIT -> Apache-2.0 (new code Apache-2.0). |
| 16 | I14 Codex stars/issues | L | SUPPORTED-WITH-CORRECTION | Approximate only: ~139.9k stars, ~30.7k open issues. |
| 17 | E14/F9 Codex alphas | L | SUPPORTED-WITH-CORRECTION | Corrected: at least 9 alpha tags on 2026-12-23, not ~13. |
| 18 | I12 CacheSentry | L | SUPPORTED-WITH-CORRECTION | 0 stars/0 forks/38 commits confirmed; last-commit date marked unverified. |
| 19 | B1/B2 incident details | L-M | SUPPORTED (sampled) | States/dates sampled from HTML. Close dates, duplicate lists and quoted comments in Q1 notes are carried as "from public GitHub pages; not all individually re-verified by verifier". |
| 20 | H1 Postman pricing | L | SUPPORTED-WITH-CORRECTION | Primary-confirmed annual only: Solo $9/mo annual, Team $19/user/mo annual; monthly variants and Enterprise $49 treated as unconfirmed secondary. |

## Explicit verifier answers

(a) SGLang array-output bug: fixed in released code by #38690 (v0.5.20); media by #52650 (v1.0.1); #35216 remains open; #33990 closed unmerged.
(b) "two paying validations" does not appear in any available record; Q8 claim dropped.
(c) No H-severity claim fabricated; Q1/Q4 SGLang status materially wrong; counts wrong; "two paying validations" unsubstantiated.
(d) Corrections do not change the top-line conclusion; they strengthen the bear case because the OSS fix shipped in September 2026.

## Residual limitations carried into the report

- Founder note is only available as quoted in the assignment prompt; cannot independently inspect it. Any note-internal claim (e.g. "two paying validations") is rejected for lack of evidence.
- Incident long tail: existence/state/date for sampled issues confirmed; some close dates, duplicate lists, and quoted comments were extracted from HTML but not re-verified by the verifier.
- Many pricing figures for monitoring/eval tools come from secondary aggregators; only annual Postman figures were primary-confirmed. Use them as directional bands.
- Market-size reports are vendor estimates with 3-5x disagreement; used only as directional context.
- No customer contacted; willingness to pay is unmeasured.
- No full SGLang server / GPU inference; only isolated converter+schema slice and real Codex + mock MCP fixtures.
