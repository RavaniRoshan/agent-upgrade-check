# Commercial prospects (desk research only)

No company was contacted. Nothing below is a statement of interest or intent. Rankings are
analyst judgments based on public artifacts: public docs showing manual compatibility work,
release velocity, funding, and whether the organization sits in the request path.

| Rank | Prospect | Segment | Public evidence of compatibility work / budget | Why fit | Contact status |
|---|---|---|---|---|---|
| 1 | **Fireworks AI** | Hosted inference | Codex `namespace` tool expansion docs with explicit rejection constraints and troubleshooting table: https://docs.fireworks.ai/guides/response-api . $1.505B Series D at $17.5B (2026-07-16): https://finance.yahoo.com/technology/ai/articles/fireworks-ai-raises-1-5-174637439.html | Coding-agent traffic is direct inference revenue; already hand-maintains Responses/Codex behavior; large budget | Not contacted |
| 2 | **Baseten** | Hosted inference | Ships Baseten Switch (local gateway for Claude Code/Codex CLI) and Grid: https://docs.baseten.co/inference/model-apis/coding-agents . $13B Series F June 2026: https://finance.yahoo.com/technology/ai/articles/tsg-invest-adds-baseten-venture-150000726.html ; 118 open roles incl. Forward Deployed Engineer: https://jobs.ashbyhq.com/baseten | Owns client-facing compatibility surface; fast-growing; can fund external verification | Not contacted |
| 3 | **LiteLLM / BerriAI** | Gateway | Docs: "There is no Codex compatibility matrix at this stage...": https://docs.litellm.ai/docs/proxy/client_setup/overview . Internal Claude Code matrix PRD #26476 (closed as not planned): https://github.com/BerriAI/litellm/issues/26476 . $24.7M raise, >$25M ARR: https://www.prnewswire.com/news-releases/litellm-raises-24-7m-led-by-kleiner-perkins-to-become-the-control-layer-for-enterprise-ai-302960566.html | Publicly admits matrix gap; deep version-specific docs; 140+ providers; closes issues fast | Not contacted |
| 4 | **TrueFoundry** | Gateway | Per-tool base-URL matrix for 15+ coding agents/IDEs, maintained by hand: https://www.truefoundry.com/docs/ai-gateway/tool-endpoint-matrix | The matrix is exactly the kind of artifact the service would sell; high fragmentation across tools | Not contacted |
| 5 | **Together AI** | Hosted inference | Together Link runs Claude Code, Codex, OpenCode, Pi Code without hosting a proxy: https://docs.together.ai/docs/using-together-with-litellm | Agent compatibility is a product feature for inference revenue; can sponsor testing | Not contacted |
| 6 | **Vercel AI Gateway** | Gateway | Runs proprietary `/codex/v1` endpoint; documents "Codex 0.160.1 through 0.165.0 load no models at all when the line is set": https://vercel.com/docs/ai-gateway/coding-agents/openai-codex ; bundles failover/caching/budgets: https://vercel.com/docs/ai-gateway | Version cliffs already documented publicly; funded platform vendor; likely to build in-house | Not contacted |
| 7 | **Kong** | Gateway | Tests Claude Code `latest` hourly through AI Gateway in 4 provider modes against a mock model; latest image only: https://developer.konghq.com/ai-gateway/claude-code-compatibility/ | Closest existing internal substitute; likely to see value in Codex/Responses and multi-version coverage | Not contacted |
| 8 | **Bifrost (Maxim AI)** | Gateway | 725-request provider harness: https://docs.getbifrost.ai/providers/test-harness-coverage ; CLI configure tests: https://github.com/maximhq/bifrost/blob/main/cli/scripts/testconfigure.py ; open bug #10709 on instructions loss: https://github.com/maximhq/bifrost/issues/10709 | Broad harness but no agent binaries; visible incident shows ongoing translation bugs | Not contacted |
| 9 | **Langfuse** | Observability | Codex gateway integration pinned to "Codex CLI 0.157 or later", verified with 0.157.0, troubleshooting FAQ: https://langfuse.com/integrations/developer-tools/codex-gateway | Sits next to coding-agent traffic; version-pinned integration coverage is part of its product | Not contacted |
| 10 | **NVIDIA NeMo Relay** | Agent security/observability | Support matrix pins Codex CLI min 0.143.0 and rejects older/prerelease versions at install/diagnostics: https://docs.nvidia.com/nemo/relay/v0.11.3/reference/support-matrix | Version-gated support burden; enterprise distribution; could consume fixtures/CI coverage | Not contacted |
| 11 | **Cloudflare AI Gateway** | Gateway | AI Gateway features on all plans; Enterprise tier with custom limits/volume discounts: https://developers.cloudflare.com/ai-gateway/reference/pricing/enterprise/ ; https://developers.cloudflare.com/ai-gateway/ | Large platform; likely builds internal tests; possible partner for public conformance data | Not contacted |
| 12 | **OpenRouter** | Router | ~$140M annualized revenue July 2026: https://sacra.com/research/openrouter-growing-29-mom-at-140m-year/ ; $113M at ~$1.3B May 2026: https://techcrunch.com/2026/05/26/openrouter-more-than-doubles-valuation-to-1-3b-in-a-year/ ; permissive Responses docs accepting string or array: https://openrouter.ai/docs/api_reference/responses/tool-calling | High traffic, high compatibility surface; very likely to have internal test capacity | Not contacted |

## Segments deliberately ranked lower

- **Enterprise platform/developer-experience teams:** one-time gateway rollout pain, large budget,
  but likely to buy through a systems integrator or bundled support, not a $500 one-off.
- **Coding-agent vendors (OpenAI, Anthropic):** source of churn, least incentive to fund an
  external compatibility service; produce requirements instead.
- **MCP/tool vendors:** high pain (SineFrame M3 documented 5/10 MCP features splitting Claude Code
  2.1.287 vs Codex 0.162.0), low budget; best as self-serve or bundled.
- **Observability/security vendors:** moderate budget; may bundle rather than buy; Langfuse and
  NeMo Relay are the strongest in this group.

## Qualification questions for a pilot call

1. When did a coding agent last pass your connection test but fail on a customer's actual task?
   Which versions were involved, and how did your team reproduce it?
2. How often does this happen, and how many staff-hours did the last two cases consume?
3. Do you have a release checklist? Why was pinning the client or an existing contract test
   insufficient?
4. Which versions of clients do you support, and do you test older versions after a new gateway
   release?
5. Who owns the release gate, and what budget line would a review come from?

## Status

All 12 are desk-research candidates only. No emails, calls, forms, or messages were sent. Any
pilot must start with permission and a customer-hosted or customer-keyed test environment.
