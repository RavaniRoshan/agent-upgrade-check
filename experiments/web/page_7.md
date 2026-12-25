# Claude Code compatibility testing

Uses: [AI Gateway](https://developer.konghq.com/ai-gateway/)

Related Documentation

[AI Gateway Documentation](https://developer.konghq.com/index/ai-gateway/)

Tags

[#ai](https://developer.konghq.com/search/?tags=ai) [#anthropic](https://developer.konghq.com/search/?tags=anthropic) [#cli](https://developer.konghq.com/search/?tags=cli) [#compatibility](https://developer.konghq.com/search/?tags=compatibility)

Related Resources

[Claude Code release known issues](https://developer.konghq.com/ai-gateway/claude-code-known-issues/)

[Proxy AI CLI tools through AI Gateway](https://developer.konghq.com/ai-gateway/ai-clis/)

[Route Claude CLI traffic through AI Gateway and Anthropic](https://developer.konghq.com/ai-gateway/use-claude-code-with-ai-gateway-anthropic/)

[Claude Code gateway compatibility guide](https://code.claude.com/docs/en/llm-gateway-protocol)

Kong runs automated compatibility tests on each new Claude Code release through AI Gateway.
These tests verify that AI Gateway forwards Claude Code requests to model providers without breaking tool calls, sub-agents, or required protocol fields.

When a release fails in a tested mode, Kong lists the affected release, what breaks, and how to avoid it in [Claude Code release known issues](https://developer.konghq.com/ai-gateway/claude-code-known-issues/).
For the kong-harnesses features on each AI Gateway version, see [kong-harnesses compatibility](https://developer.konghq.com/kong-harnesses/install/#compatibility).

## [Provider modes](https://developer.konghq.com/ai-gateway/claude-code-compatibility/\#provider-modes "Provider modes")

A Claude Code provider mode sets which provider API Claude Code calls and which settings point it at AI Gateway.
The cloud sign-in skip switch stops Claude Code from signing in to the cloud provider directly, so AI Gateway handles authentication.

Kong tests each release in the following provider modes:

| Provider mode | Mode switch | Gateway URL setting | Cloud sign-in skip switch | Other mode-specific settings |
| --- | --- | --- | --- | --- |
| Anthropic API | None (default) | `ANTHROPIC_BASE_URL` | None | None |
| Microsoft Foundry | `CLAUDE_CODE_USE_FOUNDRY=1` | `ANTHROPIC_FOUNDRY_BASE_URL` | `CLAUDE_CODE_SKIP_FOUNDRY_AUTH=1` | None |
| Claude Platform on AWS | `CLAUDE_CODE_USE_ANTHROPIC_AWS=1` | `ANTHROPIC_AWS_BASE_URL` | `CLAUDE_CODE_SKIP_ANTHROPIC_AWS_AUTH=1` | `ANTHROPIC_AWS_WORKSPACE_ID` |
| Amazon Bedrock Mantle | `CLAUDE_CODE_USE_MANTLE=1` | `ANTHROPIC_BEDROCK_MANTLE_BASE_URL` | `CLAUDE_CODE_SKIP_MANTLE_AUTH=1` | None |

The compatibility tests don’t cover the Amazon Bedrock mode (`CLAUDE_CODE_USE_BEDROCK`) or the Google Vertex AI mode (`CLAUDE_CODE_USE_VERTEX`).

## [When tests run](https://developer.konghq.com/ai-gateway/claude-code-compatibility/\#when-tests-run "When tests run")

Kong checks the Claude Code `latest` release channel every hour.
Each test run uses the newest Claude Code release with the `latest` AI Gateway image.
Kong runs the tests again whenever a new Claude Code release or a new `latest` AI Gateway image is available.

```

```

Test results apply only to the `latest` AI Gateway image.
Kong doesn’t test earlier AI Gateway releases again.

## [What the tests verify](https://developer.konghq.com/ai-gateway/claude-code-compatibility/\#what-the-tests-verify "What the tests verify")

The compatibility tests send each inference request through AI Gateway to a mock model provider that Kong runs for testing.
The gateway setup follows [Route Claude CLI traffic through AI Gateway and Anthropic](https://developer.konghq.com/ai-gateway/use-claude-code-with-ai-gateway-anthropic/).

Anthropic’s [gateway compatibility guide](https://code.claude.com/docs/en/llm-gateway-protocol) lists headers and body fields that a gateway forwards unchanged.
In each tested provider mode, the tests verify the following behaviors:

- **Tool calls and sub-agents**: Claude Code completes a session that includes a tool call and a sub-agent.
- **Header forwarding**: AI Gateway forwards the `anthropic-version` and `anthropic-beta` request headers unchanged.
In the Claude Platform on AWS mode, the tests also verify that AI Gateway forwards the `anthropic-workspace-id` header unchanged.
- **Request body forwarding**: AI Gateway forwards the `system`, `messages`, `tools`, `thinking`, `context_management`, and `output_config` request body fields unchanged.
AI Gateway can reorder JSON keys or change whitespace or encoding, because the tests compare field values.
- **Token counting (Anthropic API mode)**: A separate test sends a token count request to `/v1/messages/count_tokens` through AI Gateway.
The test verifies that the model provider receives the same `messages` field and that AI Gateway returns the model provider’s count unchanged.