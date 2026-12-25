# Defensibility and long-term strategic risks

## Why the position is weak

1. **The artifact is copyable.** A replay harness plus schema assertions is hundreds of lines; the
   supplied kit is 638 LOC total. OGX auto-generates its provider matrix by script from integration
   tests. Nothing prevents a gateway vendor or a developer from rebuilding it.
2. **The data is public.** Release feeds, OpenAPI diffs, deprecation tables, changelogs, and GitHub
   issues are public. Trackers already aggregate them: `agentbreakingchanges.com` covers 23 coding
   agents daily; `apiwatch` tracks 37 OpenAI changes; `breakwatch.ai` advertises an OpenAI changelog
   updated every few hours and gates its radar (HTTP 402). Public incident history has no network
   effect because it is not exclusive.
3. **Gateways and observability vendors bundle the adjacent layer.** Vercel AI Gateway includes
   failover, fallbacks, caching, logs, cost tracking, budgets, zero token markup; Cloudflare AI
   Gateway includes retries, fallback, logging, analytics, caching, rate limits on all plans;
   Kong already tests Claude Code hourly; LiteLLM maintains a real-CLI compatibility matrix
   internally; Langfuse and NVIDIA NeMo Relay ship version-pinned agent integrations.
4. **Standards bodies own neutral conformance.** MCP publishes an official conformance suite and
   SDK tiers requiring 100% Tier 1 pass rates; Open Responses publishes an open spec and
   acceptance suite; A2A v1.0 has 150+ supporting organizations and cloud integrations; CNCF's
   Kubernetes conformance has 90+ certified offerings and yearly recertification. If agent-gateway
   conformance becomes a procurement requirement, a foundation or standards body is the natural
   owner of the brand, not a private startup.
5. **Buyer concentration and consolidation.** The buyer set is dozens of firms: ~12 gateways,
   ~18-22 inference hosts, a handful of observability/platform vendors. LiteLLM raised $24.7M
   (> $25M ARR, claims more than half the Fortune 1000); OpenRouter raised $113M at ~$1.3B;
   Portkey was acquired by Palo Alto Networks (completed 2026-05-29); Fireworks and Baseten are
   multi-billion-dollar companies. Funded incumbents can hire and build; consolidation reduces the
   number of independent small buyers.
6. **Platform terms add risk.** Vercel's gateway is governed by each AI provider's terms plus
   Vercel's AI Product Terms; a third-party tester depends on provider credentials, rate limits,
   and terms. No public source explicitly permits or forbids systematic compatibility testing.
7. **Churn cuts both ways.** Codex ships ~5 releases/day including alphas; a one-off snapshot
   decays in days. The recurring need, if any, is CI/retainer-shaped. A $500 one-off is structurally
   mismatched to the cadence.
8. **The upstream fixes faster than a paid service can sell.** SGLang's array bug got a merged fix
   in PR #38690 (2026-09-12) and media preservation in #52650 (2026-12-01); llama.cpp #23553 was
   closed same-day; vLLM publishes an official Codex integration guide. Codex users are inference
   vendors' users, so OSS maintainers have strong incentive to absorb fixes.
9. **AI-buyer policy risk.** OpenAI's usage policies (effective 2026-11-20) require prior review
   and approval for a "model-access intermediary platform or other service that enables third
   parties to directly access OpenAI models". This may formalize, consolidate, or chill the small
   gateway buyer pool.
10. **Brand is the only candidate moat.** Independent, neutral, reproducible incident history
    cited in CI gates and procurement (the CNCF role) could become a brand asset. It requires
    years of consistent, correct public work and has no exclusive data flywheel.

## Legal and licensing constraints

- **Codex CLI:** Apache-2.0. Running/modifying/redistributing is allowed with notice obligations,
  but OpenAI does not accept external code contributions, so harness fixes cannot be upstreamed.
- **Claude Code:** proprietary (npm `SEE LICENSE IN README.md`). Binary must not be modified;
  authentication must not be removed; each end user must authenticate with their own API key,
  subscription credentials, or 3P inference credential; paying for, reselling, or intermediating
  Claude usage on end users' behalf is forbidden. A permissible service shape is customer-hosted,
  customer-keyed, or report-only where the customer supplies credentials in their own environment.
- **Customer data:** a review needs traces or incident payloads under NDA; that triggers security
  review and customer-data concerns even at $500.
- **Secrets in CI:** documented real-world exposure (Claude Code GitHub Action, 2026-06-05;
  Docker Sandboxes agent-kit key leak) makes secret handling a liability, not a checkbox.

## Policy and standards risk

- OpenAI gateway compatibility requirements page already gives the qualification checklist free,
  reducing the value of a generic checklist.
- MCP's 2026-07-28 revision removed sessions and the initialize handshake, adding a modern/legacy/
  dual-era matrix; this increases failure surface but also increases the chance the standards body
  supplies the conformance answer.
- Provider deprecation notice periods vary by an order of magnitude (OpenAI 6 months GA to 2 weeks
  preview; Anthropic 60 days; Google no published minimum; Together 3-day redirects; OpenRouter
  single `v1`), which keeps churn high but is public information.

## Strategic alternatives that are stronger than "horizontal compatibility startup"

- Vertical: focus only on Codex Responses wire compatibility for inference vendors, sold as a
  maintained incident corpus plus CI fixture. This is the narrow v1 that a paid pilot would test.
- Services: fixed-scope upgrade reviews with a human verdict, priced high enough to clear labor
  ($2,500 anchor from TareCount) and limited to customer-hosted runs.
- Data/community: run a public, reproducible incident index first and monetize alerts or
  certification later. Risk: public trackers already occupy the free tier.
- Bundle: partner with an observability/security vendor that already sits in the request path
  (Langfuse, NeMo Relay, Kong, Cloudflare) rather than sell standalone.

## What would change the picture

- Evidence of recurring paid procurement (contracts citing the report as a release gate), or
  proprietary failure telemetry gateways cannot see.
- Repeated failures that are silent, model-dependent, and not fixed upstream within 30 days.
- A design partner willing to pay $2,500+ per release or a recurring subscription, with repeat use.
- A standards/procurement mandate that names an independent verifier and a channel to serve it.
