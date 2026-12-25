[Integrations](https://langfuse.com/integrations) [Developer Tools](https://langfuse.com/integrations#developer-tools) [Codex (gateway)](https://langfuse.com/integrations/developer-tools/codex-gateway)

# [Codex with the Langfuse AI Gateway](https://langfuse.com/integrations/developer-tools/codex-gateway\#codex-with-the-langfuse-ai-gateway)

> **What is Codex?** [Codex](https://github.com/openai/codex) is OpenAI's agentic coding tool. It runs in your terminal (and IDE), understands your codebase, edits code, runs commands, and can spawn subagents to work on tasks in parallel.

> **What is Langfuse?** [Langfuse](https://langfuse.com/) is an open-source AI engineering platform. It helps teams trace agentic applications, debug issues, evaluate quality, and monitor costs in production. The [Langfuse AI Gateway](https://langfuse.com/docs/gateway/overview) is a central entry point for your AI traffic: it relays model calls to your providers, traces every call in Langfuse, and tracks its cost, without the Langfuse SDK. Use [Langfuse Cloud](https://langfuse.com/cloud) (hosted by Langfuse, free tier, no infrastructure to run) or [self-host](https://langfuse.com/self-hosting) it.

**Requires** Codex CLI 0.157 or later and an `OPENAI` provider connection. Verified with Codex 0.157.0.

For tracing Codex without the gateway, see the [Codex integration](https://langfuse.com/integrations/developer-tools/codex).

## [Setup](https://langfuse.com/integrations/developer-tools/codex-gateway\#setup)

### [Create a gateway API key](https://langfuse.com/integrations/developer-tools/codex-gateway\#create-a-key)

Create a gateway API key under **AI Gateway → Gateway keys**. See [API keys](https://langfuse.com/docs/gateway/features/api-keys#create-a-key).

### [Save the gateway key](https://langfuse.com/integrations/developer-tools/codex-gateway\#save-the-key)

Add the key to `~/.codex/.env` (`$CODEX_HOME/.env` if you set `CODEX_HOME`). Create the file if it doesn't exist. Codex loads it on startup:

~/.codex/.env

```
LANGFUSE_GATEWAY_KEY="<your-gateway-key>"
```

The key is stored in plain text. Run `chmod 600 ~/.codex/.env` so only your user can read it.

### [Add the gateway provider](https://langfuse.com/integrations/developer-tools/codex-gateway\#add-the-provider)

Add this to `~/.codex/config.toml` (`$CODEX_HOME/config.toml` if you set `CODEX_HOME`). Put `model_provider` next to your other top-level keys, before any `[table]` section, and the `[model_providers.langfuse]` table after them:

~/.codex/config.toml

```
model_provider = "langfuse"

[model_providers.langfuse]
name = "Langfuse AI Gateway"
# Replace gateway.cloud.langfuse.com (EU region) for other regions: 🇺🇸 US gateway.us.cloud.langfuse.com, 🇯🇵 Japan gateway.jp.cloud.langfuse.com, ⚕️ HIPAA gateway.hipaa.cloud.langfuse.com, or <your-gateway-url> (self-hosted)
base_url = "https://gateway.cloud.langfuse.com/openai/v1"
env_key = "LANGFUSE_GATEWAY_KEY"   # sent as Authorization: Bearer
wire_api = "responses"
```

To pick a model, add `model = "<model-id>"` next to `model_provider`, using an ID from [`/models`](https://langfuse.com/docs/gateway/get-started/first-request#list-models). To add tags or other headers, use `http_headers`. See [request headers](https://langfuse.com/docs/gateway/features/tracing#request-headers).

### [Start Codex](https://langfuse.com/integrations/developer-tools/codex-gateway\#start-codex)

If Codex was already running, run `codex app-server daemon restart` first so it picks up the new key.

```
codex
```

Each turn appears in Langfuse as [one trace](https://langfuse.com/integrations/developer-tools/codex-gateway#turn-grouping).

## [Turn grouping](https://langfuse.com/integrations/developer-tools/codex-gateway\#turn-grouping)

The gateway groups everything Codex does in a turn into one trace, with no extra setup. This includes subagents and [MCP Gateway](https://langfuse.com/docs/gateway/features/mcp-gateway) tool calls. All turns of a conversation share one session.

- The trace's input and output come from the main agent's **last** model call, not from subagents.
- MCP tool calls made by a subagent appear in the same session but in their own trace.

## [Troubleshooting and FAQ](https://langfuse.com/integrations/developer-tools/codex-gateway\#troubleshooting-and-faq)

For `400` errors and other error messages, see [gateway error codes](https://langfuse.com/faq/all/ai-gateway-error-codes).

Codex still uses old credentials after a change

+

Restart the Codex app-server daemon with `codex app-server daemon restart`. The daemon keeps the credentials it started with, so it ignores later changes to `~/.codex/.env` and variables you export in a new terminal.

If `LANGFUSE_GATEWAY_KEY` is set in both places, the value in `~/.codex/.env` wins.

Why is the input missing on long sessions?

+

Codex sends `store: false` and replays the **whole conversation** on every round. Each generation's input is the full history, so long sessions can exceed the 5 MiB input capture limit, and the input is then dropped. See [known limitations](https://langfuse.com/faq/all/ai-gateway-known-limitations).

Why does a trace contain several generations for one call?

+

Codex retries failed requests (`request_max_retries`, `stream_max_retries`). Each retry is its own generation in the same trace.

Why do cancelled or failed calls show high cost?

+

As of November 6, 2026, Langfuse no longer tokenizes request or response text to fill missing usage. Older generations may still show inflated costs estimated from that text. For new writes, calls without provider usage or submitted cost have empty usage and cost breakdowns; historical estimates are not bulk-rewritten. See [token and cost tracking](https://langfuse.com/docs/observability/features/token-and-cost-tracking#troubleshooting).

Can I use websocket features?

+

No. Keep websocket features off for this provider. The gateway serves HTTP server-sent events only.

Why can't Codex generate images through the gateway?

+

Codex offers its built-in `image_gen` tool only when the model provider is OpenAI itself, so it hides the tool for the gateway provider. Codex may then suggest the `imagegen` skill's CLI fallback instead. Support for custom providers in Codex is tracked in [openai/codex#24465](https://github.com/openai/codex/issues/24465).

The `imagegen` CLI fallback calls OpenAI directly with `OPENAI_API_KEY`, so
those calls bypass the gateway and are not traced in Langfuse. The gateway
does not serve the OpenAI Images API (`/images/generations`, `/images/edits`)
yet either; see [supported endpoints](https://langfuse.com/docs/gateway/features/rest-api#routes).

* * *

Was this page helpful?

* * *

Last updated on 12/23/2026

[PreviousCodex](https://langfuse.com/integrations/developer-tools/codex) [NextCursor](https://langfuse.com/integrations/developer-tools/cursor)