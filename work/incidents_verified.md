# Verified public compatibility incidents

Date checked: 2026-12-24. State/date extracted from public GitHub issue/PR pages. These are public reports, not independently reproduced incidents unless marked.

| Link | Kind | State | Created | Title / note |
|---|---|---|---|---|
| https://github.com/ggml-org/llama.cpp/issues/30859 | issue | OPEN | 2026-10-20 | Responses API: unrecognized input item type (e.g. Codex CLI's additional_tools) aborts the whole request instead of being skipped |
| https://github.com/ggml-org/llama.cpp/issues/25193 | issue | CLOSED | 2026-07-01 | Codex latest MCP compatibility: preserve namespace tools in Responses -> Chat Completions conversion |
| https://github.com/vllm-project/vllm/issues/69459 | issue | OPEN | 2026-11-23 | [Bug]: Codex code mode: namespaced grammar custom tool functions.exec is dropped from Responses requests |
| https://github.com/sgl-project/sglang/pull/35216 |  | None |  | Responses API Codex compatibility: custom tools, namespace tools, agent_message, array tool output by chromecast56 · Pull Request #35216 · sgl-project/sglang · GitHub |
| https://github.com/sgl-project/sglang/issues/42110 | issue | OPEN | 2026-10-01 | [Bug] [Responses API] Replayed Codex turn is split into three assistant blocks (phase check in _merge_consecutive_assistant_messages), so the model learns to end its turn before the tool call |
| https://github.com/maximhq/bifrost/issues/10709 | issue | OPEN | 2026-12-02 | Chat-to-Responses bridge omits instructions, adding ~5,000 input tokens on Codex OAuth upstreams |
| https://github.com/BerriAI/litellm/issues/17507 | issue | CLOSED | 2025-12-04 | [Bug]: Chat-to-Responses API Bridge Doesn't Transform Tool Output Content Types |
| https://github.com/BerriAI/litellm/issues/57184 | issue | OPEN | 2026-12-08 | [Bug]: Claude Code auto mode on github_copilot/ Claude models: proxy forwards safeguards, Copilot rejects it |
| https://github.com/sgl-project/sglang/pull/38690 | pr | None |  |  |
| https://github.com/sgl-project/sglang/pull/52650 | pr | None |  |  |
| https://github.com/sgl-project/sglang/pull/33990 | pr | None |  |  |
| https://github.com/anomalyco/opencode/issues/55936 | issue | CLOSED | 2026-10-16 | Cloudflare Workers AI: tool calls fail with 400 (content null on tool-call turns + array/string mix) |
| https://github.com/anomalyco/opencode/issues/58648 | issue | OPEN | 2026-10-24 | Requests with an empty tool set serialize as `"tools": []`, which strict OpenAI-compatible upstreams reject with 400 |
| https://github.com/anomalyco/opencode/issues/23622 | issue | CLOSED | 2026-04-21 | openai-compatible provider `options` silently dropped if provider name contains dot |
| https://github.com/anthropics/claude-code/issues/21136 | issue | CLOSED | 2026-01-27 | [BUG] API Error 400: MCP tool names exceeding 64 character limit |
| https://github.com/anthropics/claude-code/issues/19882 | issue | CLOSED | 2026-01-21 | [BUG]  Tool search fails when MCP tool names exceed 64 chars |
| https://github.com/google-gemini/gemini-cli/issues/19599 | issue | CLOSED | 2026-02-20 | Sub-agents fail to load MCP tools with "Invalid tool name" validation error |
| https://github.com/ggml-org/llama.cpp/issues/23553 | issue | CLOSED | 2026-05-23 | llama-server: Responses API tool call output validation too strict (only accepts input_text, rejects output_text) |
| https://github.com/BerriAI/litellm/issues/48832 | issue | CLOSED | 2026-10-28 | [Bug]: responses() sends a function_call_output of empty text parts to the provider as the JSON text of the list |
| https://github.com/BerriAI/litellm/issues/26476 | issue | CLOSED | 2026-04-25 | [PRD] Claude Code Compatibility Matrix |
| https://github.com/BerriAI/litellm/issues/26479 | issue | CLOSED | 2026-04-25 | [Compat Matrix] Slice 3: Wire PR gate in CircleCI |
| https://github.com/openai/codex/issues/42088 | issue | OPEN | 2026-09-01 | responses: function_call_output can be emitted without call_id and fails strict upstreams (400) |
| https://github.com/openai/codex/issues/62562 | issue | OPEN | 2026-11-19 | Multi-Agent V2 sends unreadable worker messages when a Responses gateway routes outside OpenAI |
| https://github.com/sgl-project/sglang/issues/17853 | issue | CLOSED | 2026-01-28 | [Bug] /v1/responses API has limited compatibility with the OpenAI Responses API when input is an array |
| https://github.com/grafana/ai-sdk/issues/1291 | issue | OPEN | 2026-12-17 | test(conformance): capture coding-agent requests for replay and smoke-test agents against dev |
| https://github.com/ai-dynamo/dynamo/issues/14804 | issue | OPEN | 2026-09-14 | DEP: Agent compatibility CI gate for codex (responses api) and claude (messages api) |
| https://github.com/cheaper-inference/OmniRoute/issues/14034 | issue | CLOSED | 2026-09-17 | test(api): add OpenAI-compatible multi-client conformance matrix |
| https://github.com/vllm-project/vllm/issues/46737 | issue | CLOSED | 2026-06-25 | [Bug]: Responses API with Codex namespace tools returns flattened function names, causing unsupported call |
| https://github.com/ggml-org/llama.cpp/issues/23229 | issue | CLOSED | 2026-05-17 | tools[].type = "namespace" is silently dropped — MCP tools are unusable with Codex CLI |
| https://github.com/openai/codex/issues/31748 | issue | CLOSED | 2026-07-09 | Codex CLI 0.143.0: direct tool calls fail as `unsupported call` because tool namespace is duplicated into the tool name |
