## Question

Who bears the cost of coding-agent compatibility failures, and which segments have a budget and incentive to pay an external service? (Segments: gateways/routers, hosted inference/neoclouds, enterprise platform teams, coding-agent vendors, MCP/tool vendors, observability/security vendors.)

## Findings

**The failure is real and publicly documented, but the upstream fix is still unmerged**

- SGLang issue #33867 reports exactly the premise: `function_call_output.output` as an array of content parts returns 400. It was opened 2026-08-06 by `hhy-seven` (a repo Contributor) against sglang 0.5.16, and the root cause is named in `serving_responses.py::_normalize_response_message_for_chat`. (source: https://github.com/sgl-project/sglang/issues/33867)
- That issue was then auto-closed by `github-actions` on 2026-10-05 with "This issue has been automatically closed due to inactivity" and labelled `inactive`. (source: https://github.com/sgl-project/sglang/issues/33867)
- The narrow fix PR #33990 ("[Fix] Normalize array function call outputs in Responses API") was **closed without being merged** (`merged: false`, closed 2026-08-07). (source: https://api.github.com/repos/sgl-project/sglang/pulls/33990)
- The broader PR #35216 ("Responses API Codex compatibility: custom tools, namespace tools, agent_message, array tool output") was opened 2026-08-17 and still shows `state: open, merged: false` via the GitHub API on 2026-12-24. Its own body says each item "kills a Codex conversation in a different way." (source: https://api.github.com/repos/sgl-project/sglang/pulls/35216)
- *Inference:* the cost is being borne by whoever operates the SGLang endpoint, because upstream maintenance is volunteer-driven and the report was a contributor's, not a paying customer's.

**Client churn is the underlying cost driver**

- Codex CLI published `rust-v0.180.0` on 2026-12-23 and roughly thirteen `0.181.0-alpha.*` builds between 2026-12-23 and 2026-12-24 alone. (source: https://api.github.com/repos/openai/codex/releases)
- 79 open Codex issues have "gateway" in the title; 265 issues/PRs mention `function_call_output`, several of them strict-upstream 400s, e.g. #42088 "responses: function_call_output can be emitted without call_id and fails strict upstreams (400)". (source: https://api.github.com/search/issues?q=repo:openai/codex+gateway+in:title)
- Codex issue #62562 (opened 2026-11-19) reports Multi-Agent V2 sending unreadable worker messages when a Responses gateway routes to a third-party model. (source: https://github.com/openai/codex/issues/62562)

**Segment (a) Commercial AI gateways / model routers**

- OpenAI itself publishes a "Gateway compatibility requirements" page with a qualification checklist covering SSE streaming, conversation continuation, function-call/`function_call_output` pairing, auth, routing metadata and error distinctions. (source: https://learn.chatgpt.com/docs/enterprise/gateway-compatibility)
- Vercel AI Gateway runs a dedicated Codex compatibility endpoint (`/codex/v1`) serving a proprietary `ModelsResponse` shape, and documents version-specific breakage: "Codex 0.160.1 through 0.165.0 load no models when you set it." (source: https://vercel.com/docs/ai-gateway/coding-agents/openai-codex)
- LiteLLM's Codex docs state plainly: "There is no Codex compatibility matrix at this stage so you'll want to check the other features on your route prior to rollout." It also documents version-gated behaviour (Codex CLI 0.159+ for catalog pull, tested on 0.154) and recommends raising `stream_idle_timeout_ms` to 7,200,000. (source: https://docs.litellm.ai/docs/proxy/client_setup/codex_cli)
- TrueFoundry maintains a per-tool base-URL matrix for 15+ coding agents/IDEs, explaining it exists "because tools use those labels inconsistently." (source: https://www.truefoundry.com/docs/ai-gateway/tool-endpoint-matrix)
- Portkey is now Prisma AIRS AI Gateway under Palo Alto Networks, sold on quote; enterprise pricing is decomposed into deployment pattern, number of production gateways, request volume and support level. (source: https://portkey.ai/pricing)
- Cloudflare AI Gateway has a distinct Enterprise tier (invoiced billing, waived 5% credit fee, custom rate limits, volume discounts) negotiated in the contract. (source: https://developers.cloudflare.com/ai-gateway/reference/pricing/enterprise/)
- Others publishing Codex/coding-agent setup docs: Kong, ngrok, Coder (AI Gateway is a Premium-licence feature), Glean AI Gateway, AI-Router, nanocode. (sources: https://developer.konghq.com/ai-gateway/ai-clis/ ; https://ngrok.com/docs/ai-gateway/agents/codex ; https://coder.com/docs/ai-governance/ai-gateway/clients/codex ; https://unite.ai/glean-adds-automatic-model-routing-for-claude-code-and-codex)
- *Inference:* budget owner is the gateway product/engineering lead; the willingness to pay is real but moderate, since these teams already treat compatibility as their own core competency and would rather build the adapter than outsource it.

**Segment (b) Hosted inference / GPU cloud / neocloud vendors**

- Fireworks AI documents Codex-specific `namespace` tool expansion with exact constraints ("Nested entries must be `function` tools... Flattened names must be unique... the request is rejected"), plus a troubleshooting table on its Responses page. (source: https://docs.fireworks.ai/guides/response-api)
- Baseten ships "Baseten Switch", a *local gateway* for Claude Code and Codex CLI that "routes narrowly identified compatibility requests to a harness's native provider," and Baseten Grid for org-wide agent routing. (source: https://docs.baseten.co/inference/model-apis/coding-agents)
- NVIDIA NeMo Relay's support matrix pins Codex CLI to a minimum 0.143.0 and states it "rejects prerelease, malformed, and older CLI versions during installation, diagnostics, and transparent runs." (source: https://docs.nvidia.com/nemo/relay/v0.11.3/reference/support-matrix)
- Together AI publishes "Together Link" so users can "Run Claude Code, Codex, OpenCode, and Pi Code on Together models without hosting a proxy." (source: https://docs.together.ai/docs/using-together-with-litellm)
- Capital available: Fireworks raised a $1.505B Series D at $17.5B on 2026-07-16 and was reported in talks at ~$32B by 2026-12-16. (sources: https://finance.yahoo.com/technology/ai/articles/fireworks-ai-raises-1-5-174637439.html ; https://aiweekly.co/alerts/fireworks-ai-nears-32b-valuation-in-atreides-valor-round)
- Baseten was valued at $13B in its June 2026 Series F and reportedly raised again in December 2026 at $26–30B; it lists 118 open roles including Forward Deployed Engineer. (sources: https://finance.yahoo.com/technology/ai/articles/tsg-invest-adds-baseten-venture-150000726.html ; https://cryptobriefing.com/baseten-raises-3-billion-ai-inference ; https://jobs.ashbyhq.com/baseten)
- *Inference:* this segment has the clearest budget and the strongest incentive, since every coding-agent customer they convert is inference revenue, and compatibility is a direct sales blocker.

**Segment (c) Enterprise platform / developer-experience teams**

- OpenAI publishes a full enterprise gateway rollout path (qualification checklist, "Roll out a gateway", "Connect to a gateway", admin setup) and warns "Test each client you plan to support." (sources: https://learn.chatgpt.com/docs/enterprise/gateway-compatibility ; https://learn.chatgpt.com/docs/enterprise/roll-out-a-gateway)
- Codex Enterprise/Edu is sold via "Contact sales" with "Priority request processing" and enterprise security controls. (source: https://learn.chatgpt.com/docs/pricing)
- *Inference:* large budget, but the pain is a one-time rollout rather than an ongoing release treadmill; they would more plausibly buy a bundled support/assessment line item than a standalone subscription.

**Segment (d) Coding-agent vendors**

- OpenAI, Anthropic and open-source agents are the *source* of churn, not the victim. OpenAI's own docs place the burden on gateways ("A working Chat Completions or Anthropic Messages endpoint doesn't establish Responses compatibility"). (source: https://learn.chatgpt.com/docs/enterprise/gateway-compatibility)
- *Inference:* they have the most budget but the least incentive to fund a third party; strategic interest is in publishing requirements (as OpenAI did) and in lock-in. A paid service aimed here should expect marketing/DevRel budget, not engineering budget.

**Segment (e) MCP / tool vendors**

- A third-party test (SineFrame M3, 2026-10-10) found 5 of 10 MCP features split Claude Code 2.1.287 and Codex 0.162.0, and that the two agents "never failed on the same feature." It notes "about 28 issues like these were open across agent repositories. None of them says which agent, at which version, breaks on which MCP feature." (source: https://m3.sineframe.com/blog/claude-code-vs-codex-mcp)
- Claude Code's docs describe vendor-specific workarounds for root-level JSON Schema combinators (`anyOf`/`oneOf`/`allOf`). (source: https://code.claude.com/docs/en/mcp)
- *Inference:* high pain, low budget; these are mostly small teams. Best served as a cheap self-serve product or bundled, not as the first enterprise customer.

**Segment (f) Observability / security vendors**

- Langfuse ships a Codex plugin and a beta AI Gateway integration pinned to "Codex CLI 0.157 or later," "Verified with Codex 0.157.0," plus a troubleshooting FAQ (5 MiB input capture limit, retries appearing as separate generations, no WebSocket support). (source: https://langfuse.com/integrations/developer-tools/codex-gateway)
- LangSmith implements a "coding agent metadata contract" with per-agent `ls_integration` values for `openai-codex`, `claude-code`, `cursor`, `pi`, `opencode`, `deepagents-code`. (source: https://docs.langchain.com/langsmith/coding-agent-metadata-contract)
- NVIDIA NeMo Relay (agent security/observability) publishes a version-gated support matrix as above. (source: https://docs.nvidia.com/nemo/relay/v0.11.3/reference/support-matrix)
- *Inference:* moderate budget, strong ongoing need, but they are already building integrations in-house and their differentiation is their own product, so they would buy test fixtures/CI coverage more readily than a full review service.

**Build-vs-buy**

- Existing open-source alternatives already occupy the cheap end: `llm-compat` advertises "coding-agent compatibility profiles," and M3's Harness Quirks Matrix is open source. (sources: https://github.com/Cog241/llm-compat ; https://github.com/sineframe/m3)
- *Inference:* a paid service must sell *maintained, versioned coverage plus a human verdict*, since the tooling is freely available but the matrix is not maintained by anyone.

**Ranked shortlist (product-focused inference over sourced facts)**

| Rank | Prospect | Why (evidence) |
|---|---|---|
| 1 | **Fireworks AI** | Advertises Codex/Claude Code support across Nexus CLI and Responses API; hand-writes Codex `namespace` expansion; $17.5B→~$32B valuations. (https://docs.fireworks.ai/guides/response-api) |
| 2 | **Baseten** | Ships its own local gateway (Switch) and Grid; $13B→$26–30B; 118 open roles. (https://docs.baseten.co/inference/model-apis/coding-agents) |
| 3 | **LiteLLM / BerriAI** | Publicly admits "no Codex compatibility matrix"; deep version-specific docs. (https://docs.litellm.ai/docs/proxy/client_setup/codex_cli) |
| 4 | **TrueFoundry** | Maintains a 15+ tool base-URL matrix by hand. (https://www.truefoundry.com/docs/ai-gateway/tool-endpoint-matrix) |
| 5 | **Together AI** | Ships Together Link for Codex/Claude Code/OpenCode/Pi. (https://docs.together.ai/docs/using-together-with-litellm) |
| 6 | **Vercel AI Gateway** | Runs a proprietary Codex endpoint with documented version cliffs. (https://vercel.com/docs/ai-gateway/coding-agents/openai-codex) |
| 7 | **Langfuse** | Per-agent plugins with pinned versions and a troubleshooting FAQ. (https://langfuse.com/integrations/developer-tools/codex-gateway) |

The founder hypothesis (first buyer = a small commercial gateway or hosted inference vendor) is **partly supported**: small gateways show the most visible manual compatibility work, but the largest budgets sit with Fireworks/Baseten/Together.

## Confidence

**Medium.** The integration burden is well sourced across six segments with primary vendor documentation, funding data and a live upstream issue; willingness to pay is inferred from artifacts and headcount, not from any public statement of intent, and no named company has publicly said it would buy such a service.

## Open questions

- Would SGLang's maintainers confirm whether 0.5.23's string flattening came from a different merged patch, given #33990 was closed unmerged and #35216 remains open? The public record is ambiguous here.
- No public evidence was found of any company *purchasing* compatibility review for coding agents, so pricing and contract shape are unvalidated.
- Job-posting evidence is thin: Baseten's 118 roles were visible via Ashby, but no posting specifically for a "compatibility" or "integration QA" engineer was confirmed at any inference vendor.
- Enterprise willingness to pay is inferred from OpenAI's published qualification checklist; I found no public budget line item or RFP for gateway qualification.
- Would gateways pay, or would they prefer to consume a free public matrix (as M3 published) and only buy the human escalation layer?