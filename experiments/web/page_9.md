[AI Gateway](https://vercel.com/docs/ai-gateway) [Coding Agents](https://vercel.com/docs/ai-gateway/coding-agents)

# OpenAI Codex with AI Gateway

[OpenAI Codex](https://github.com/openai/codex) is OpenAI's agentic coding tool, available as both the Codex CLI and Codex Desktop. Both read `~/.codex/config.toml`, so one configuration connects both to Vercel AI Gateway, enabling you to:

- Route requests through multiple AI providers
- Monitor traffic and spend in your AI Gateway Overview
- View detailed traces in Vercel Observability under AI
- Use models from other providers, not only OpenAI ones

## [ChatGPT API credit eligibility](https://vercel.com/docs/ai-gateway/coding-agents/openai-codex\#chatgpt-api-credit-eligibility)

OpenAI excludes Codex usage through API keys from the API credits included with eligible ChatGPT subscriptions. Connecting Codex to AI Gateway with BYOK doesn't change that exclusion, so fund coding requests separately. The grant also doesn't increase signed-in Codex usage limits.

For eligible application requests, follow [Use ChatGPT API credits with Vercel AI Gateway](https://vercel.com/i/chatgpt-api-credits-ai-gateway).

## [Set up with the Vercel CLI](https://vercel.com/docs/ai-gateway/coding-agents/openai-codex\#set-up-with-the-vercel-cli)

Run the [Vercel CLI setup command](https://vercel.com/docs/cli/ai-gateway#setup) for Codex:

terminal

```
npx vercel@latest ai-gateway setup --agent codex
```

The command configures everything Codex needs to route through the gateway:

- Provisions an AI Gateway API key, or reuses one you pass with `--key`
- Writes `~/.codex/config.toml` with a `vercel` model provider pointed at the [Codex compatibility endpoint](https://vercel.com/docs/ai-gateway/coding-agents/openai-codex#codex-compatibility-endpoint) (`wire_api = "responses"`)
- Exports `AI_GATEWAY_API_KEY` from a managed block in your shell startup file, backed by the macOS Keychain when available so the key stays out of plaintext config
- Copies your existing Codex Desktop sessions across (see [session migration](https://vercel.com/docs/cli/ai-gateway#desktop-session-migration))

Every file the command changes is backed up alongside as a `.bak` file. Pass `--dry-run` to preview the changes without writing them. For the full command reference, see [`vercel ai-gateway setup`](https://vercel.com/docs/cli/ai-gateway#setup).

To configure every installed supported agent at once, run the command without `--agent`. It detects and configures each supported agent it finds:

terminal

```
npx vercel@latest ai-gateway setup
```

To verify the setup, run Codex:

terminal

```
codex
```

The gateway routes your requests. Confirm they appear in your [AI Gateway Overview](https://vercel.com/d?to=%2F%5Bteam%5D%2F%7E%2Fai-gateway&title=Go+to+AI+Gateway) in the Vercel dashboard.

## [Manual setup](https://vercel.com/docs/ai-gateway/coding-agents/openai-codex\#manual-setup)

Only needed on machines where you can't use the Vercel CLI. When you use the CLI, it handles key storage for you, exporting `AI_GATEWAY_API_KEY` from a managed block in your shell startup file that is backed by the macOS Keychain when available. The steps below do the same configuration by hand.

### [Install OpenAI Codex CLI](https://vercel.com/docs/ai-gateway/coding-agents/openai-codex\#install-openai-codex-cli)

Follow the [installation instructions on the OpenAI Codex repository](https://github.com/openai/codex) to install the Codex CLI tool.

### [Configure environment variables](https://vercel.com/docs/ai-gateway/coding-agents/openai-codex\#configure-environment-variables)

Set your [AI Gateway API key](https://vercel.com/docs/ai-gateway/authentication-and-byok) in your shell configuration file, for example in `~/.zshrc` or `~/.bashrc`:

```
export AI_GATEWAY_API_KEY="your-ai-gateway-api-key"
```

After adding this, reload your shell configuration:

```
source ~/.zshrc  # or source ~/.bashrc
```

### [Set up the Codex config file](https://vercel.com/docs/ai-gateway/coding-agents/openai-codex\#set-up-the-codex-config-file)

Open `~/.codex/config.toml` and add the following:

~/.codex/config.toml

```
model_provider = "vercel"
model = "openai/gpt-6.3-astra"

[model_providers.vercel]
name = "Vercel AI Gateway"
base_url = "https://ai-gateway.vercel.sh/codex/v1"
model_catalog_url = "https://ai-gateway.vercel.sh/codex/v1/models?catalog=full"
env_key = "AI_GATEWAY_API_KEY"
wire_api = "responses"
```

The configuration above:

- Sets up a model provider named `vercel` that points to the [Codex compatibility endpoint](https://vercel.com/docs/ai-gateway/coding-agents/openai-codex#codex-compatibility-endpoint)
- References your `AI_GATEWAY_API_KEY` environment variable
- Sets the `vercel` provider as the default for all sessions
- Uses the Responses API, which is the only wire protocol current Codex versions support
- Specifies `openai/gpt-6.3-astra` as the default model

`model_catalog_url` makes Codex load every AI Gateway model it can use, so `/model` lists all of them. The key needs Codex 0.166.0 or later. On an older version, upgrade Codex or leave the line out, because Codex 0.160.1 through 0.165.0 load no models at all when the line is set.

### [Run Codex](https://vercel.com/docs/ai-gateway/coding-agents/openai-codex\#run-codex)

Start Codex:

```
codex
```

Vercel AI Gateway routes your requests. To confirm, check your [AI Gateway Overview](https://vercel.com/d?to=%2F%5Bteam%5D%2F%7E%2Fai-gateway&title=Go+to+AI+Gateway) in the Vercel dashboard.

## [Enable WebSocket streaming](https://vercel.com/docs/ai-gateway/coding-agents/openai-codex\#enable-websocket-streaming)

Codex can stream Responses API traffic over a persistent WebSocket connection, reducing per-turn latency. This uses AI Gateway's [Responses API WebSocket mode](https://vercel.com/docs/ai-gateway/sdks-and-apis/responses/websockets). Enable it in your config:

~/.codex/config.toml

```
[features]
responses_websockets_v2 = true

[model_providers.vercel]
name = "Vercel AI Gateway"
base_url = "https://ai-gateway.vercel.sh/codex/v1"
model_catalog_url = "https://ai-gateway.vercel.sh/codex/v1/models?catalog=full"
env_key = "AI_GATEWAY_API_KEY"
wire_api = "responses"
supports_websockets = true
```

Note

WebSocket streaming is available for OpenAI models such as `openai/gpt-6.3-astra`.
Other models return a `Model <name> is not available over WebSocket` error,
so remove `supports_websockets = true` when switching to a non-OpenAI model.

## [Choose a different model](https://vercel.com/docs/ai-gateway/coding-agents/openai-codex\#choose-a-different-model)

Run `/model` inside Codex to switch models without leaving your session. The picker also sets reasoning effort. Which models it lists depends on `model_catalog_url` in the `[model_providers.vercel]` block of `~/.codex/config.toml`:

- With `model_catalog_url` set, as in the [manual setup](https://vercel.com/docs/ai-gateway/coding-agents/openai-codex#manual-setup), the picker lists every AI Gateway model that Codex can use.
- Without it, Codex may list only the models built into Codex.

To start a session on a specific model, pass `--model` (or `-m`):

```
codex --model openai/gpt-5.5-pro
```

To change the model for every session, update the `model` field in your config:

~/.codex/config.toml

```
model = "openai/gpt-5.5-pro"
# Or try other models:
# model = "openai/gpt-5.4-mini"
# model = "openai/gpt-5.4-nano"
```

With `model_catalog_url` set, any model in the `/model` list works here, not only OpenAI ones. The examples stay on OpenAI models because Codex reads their metadata natively.

To apply AI Gateway settings such as provider order, model fallbacks, regional inference, or zero data retention to Codex requests, create a [virtual model](https://vercel.com/docs/ai-gateway/models-and-providers/virtual-models#using-a-virtual-model-with-claude-code-codex-and-other-coding-agents) and use its slug as the model. When `model_catalog_url` is set, Codex lists your team's virtual models in `/model`. The slug also works with `--model` and in `config.toml`:

```
codex --model vmc/coding-agent
```

Note

When Codex warns that model metadata wasn't found, it runs that model with its
default settings, which may not match the model's real context window. Set
`model_catalog_url` in your provider config so Codex loads AI Gateway's
metadata for the model.

## [Define multiple profiles](https://vercel.com/docs/ai-gateway/coding-agents/openai-codex\#define-multiple-profiles)

Profiles let you switch models from the CLI. Create a file named `~/.codex/<profile-name>.config.toml` for each profile, using top-level keys for the values that differ from your base config:

~/.codex/fast.config.toml

```
model = "openai/gpt-5.4-nano"
```

~/.codex/pro.config.toml

```
model = "openai/gpt-5.5-pro"
```

Codex loads `~/.codex/config.toml` first, then overlays the profile file, so `model_provider = "vercel"` is inherited from your base config.

Switch between profiles using the `--profile` flag:

```
codex --profile fast
codex --profile pro
```

Note

Codex 0.134.0 and later no longer reads `[profiles.<name>]` tables or the
`profile` selector from `config.toml`. If you have legacy profile tables,
move each one into its own `~/.codex/<profile-name>.config.toml` file.

## [Keeping your Codex Desktop sessions](https://vercel.com/docs/ai-gateway/coding-agents/openai-codex\#keeping-your-codex-desktop-sessions)

Codex records each session against the provider that served it, so switching to the gateway hides the sessions you created before the switch. To bring them across, re-run the Vercel CLI setup command:

terminal

```
npx vercel@latest ai-gateway setup --agent codex
```

The command copies each Codex Desktop rollout file under `sessions` and `archived_sessions` to a new deterministic session ID with `model_provider` set to `vercel`. Originals are never moved, edited, or deleted, and re-running never duplicates a session it already copied. Pass `--no-session-migration` to skip the step, and decompress any `.jsonl.zst` sessions first, since compressed rollouts can't be rewritten. See [session migration](https://vercel.com/docs/cli/ai-gateway#desktop-session-migration) for details.

## [Run Codex durably](https://vercel.com/docs/ai-gateway/coding-agents/openai-codex\#run-codex-durably)

To deploy Codex as a service that resumes after crashes, function timeouts, and deployments, use `durable-harness`. Codex runs in a Vercel Sandbox, while your function routes model calls through AI Gateway and persists the session's progress. Follow the [durable Codex guide](https://vercel.com/docs/agent-harnesses/codex) for agent, chat route, and queue setup.

## [Codex compatibility endpoint](https://vercel.com/docs/ai-gateway/coding-agents/openai-codex\#codex-compatibility-endpoint)

Point Codex at its own compatibility endpoint:

~/.codex/config.toml

```
[model_providers.vercel]
base_url = "https://ai-gateway.vercel.sh/codex/v1"
model_catalog_url = "https://ai-gateway.vercel.sh/codex/v1/models?catalog=full"
```

Use it everywhere on this page. It serves `/codex/v1/models` in the proprietary `ModelsResponse` shape that Codex decodes. The list omits models that a coding agent can't use for text responses, such as embedding, image, and video models. When Codex loads that list, the CLI attaches its shell tool and reads each model's settings, such as its context window. Set `model_catalog_url` to the list so Codex 0.166.0 and later load every model in it. On an older version, upgrade Codex or leave the key out, as the [manual setup](https://vercel.com/docs/ai-gateway/coding-agents/openai-codex#manual-setup) explains. Without the key, Codex may list only its built-in models in `/model`, as [Choose a different model](https://vercel.com/docs/ai-gateway/coding-agents/openai-codex#choose-a-different-model) describes. Every other path falls through to the standard handlers, so routing, billing, and errors are unchanged. To call the gateway from your own code rather than through Codex, see the [Responses API](https://vercel.com/docs/ai-gateway/sdks-and-apis/responses) instead.

`wire_api` must be `responses`. Codex removed Chat Completions support, and the gateway serves the Responses API at `/v1/responses`.

[PreviousConductor](https://vercel.com/docs/ai-gateway/coding-agents/conductor) [NextContinue CLI](https://vercel.com/docs/ai-gateway/coding-agents/continue)