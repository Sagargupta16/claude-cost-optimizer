# MCP Cost Server

A lightweight Model Context Protocol (MCP) server that provides token cost estimation tools for Claude Code. Query it mid-session to estimate costs, compare models, or project session-level spend.

## Installation

```bash
cd tools/mcp-cost-server
pnpm install
pnpm run build
```

Use pnpm, not npm: the lockfile is `pnpm-lock.yaml`, and `pnpm-workspace.yaml` pins patched versions of the SDK's transitive dependencies (`hono`, `@hono/node-server`, `ip-address`, `fast-uri`) that npm does not read.

## Configuration

Register it with the CLI (user scope, so it is available in every project):

```bash
claude mcp add --scope user cost-estimator -- node /path/to/claude-cost-optimizer/tools/mcp-cost-server/dist/index.js
```

Or add it to `.mcp.json` at a project root to share it with that project. Claude Code reads MCP servers from `.mcp.json` and `~/.claude.json`, not from `settings.json`:

```json
{
  "mcpServers": {
    "cost-estimator": {
      "command": "node",
      "args": ["/path/to/claude-cost-optimizer/tools/mcp-cost-server/dist/index.js"]
    }
  }
}
```

Replace `/path/to/` with the actual absolute path to this repository on your machine.

### From npm (after the first release)

The package is prepared as `@sagargupta16/mcp-cost-server` with an MCP Registry entry ([`server.json`](server.json), name `io.github.Sagargupta16/cost-estimator`) but is not published yet; see [Releasing](../README.md#releasing). Once it is, no clone is needed:

```bash
claude mcp add --scope user cost-estimator -- npx -y @sagargupta16/mcp-cost-server
```

## Tests

`pnpm test` (after `pnpm run build`) starts the built server over stdio with the MCP SDK client and checks each tool against values worked out by hand: a 30-turn Opus 5.6 `session_estimate` is $0.6771, and a 100,001-token Haiku 5.5 request in `compare_models` pays the $0.50/$2.50 tier.

## Tools

### estimate_cost

Estimate token count and cost for a given text input.

**Parameters:**

| Name | Type | Required | Description |
|------|------|----------|-------------|
| `text` | string | yes | The text to estimate tokens for |
| `model` | string | no | `fable` (Fable 5.2), `fable-5.1` (legacy), `fable-5`, `opus` (Opus 5.6), `opus-5.5` (legacy), `opus-5`, `opus-4.8`, `opus-4.7`, `opus-4.6`, `sonnet` (Sonnet 5.6), `sonnet-5.5` (legacy), `sonnet-5`, `sonnet-4.6`, `haiku` (Haiku 5.5), or `haiku-4.5` (legacy Haiku 4.5) (default: `sonnet`) |
| `turns` | number | no | Project cost over this many conversation turns |

**Example usage:**

> "Estimate the cost of sending this 500-line file to Opus over 10 turns."

Returns token count, single-pass input/output cost, and (if `turns` specified) a projected multi-turn total that accounts for cumulative history growth and bills each turn the way Claude Code caches a conversation: the previous request is a cache read and only the new exchange is a 5-minute cache write (1.25x input); a prompt under the model's minimum cacheable length is billed at full input. On Haiku 5.5 the single pass and each projected turn are priced at the tier their own prompt falls in.

### session_estimate

Estimate total cost for an entire Claude Code session.

**Parameters:**

| Name | Type | Required | Description |
|------|------|----------|-------------|
| `turns` | number | yes | Number of conversation turns |
| `model` | string | no | `fable` (Fable 5.2), `fable-5.1` (legacy), `fable-5`, `opus` (Opus 5.6), `opus-5.5` (legacy), `opus-5`, `opus-4.8`, `opus-4.7`, `opus-4.6`, `sonnet` (Sonnet 5.6), `sonnet-5.5` (legacy), `sonnet-5`, `sonnet-4.6`, `haiku` (Haiku 5.5), or `haiku-4.5` (legacy Haiku 4.5) (default: `sonnet`) |
| `claude_md_lines` | number | no | Lines in your CLAUDE.md (default: 0) |
| `mcp_servers` | number | no | Number of configured MCP servers (default: 0) |

**Example usage:**

> "Estimate a 30-turn Sonnet session with a 200-line CLAUDE.md and 5 MCP servers."

Returns a breakdown of cost by component (system prompt, CLAUDE.md, MCP schemas, conversation history, output) plus actionable recommendations for reducing cost.

**Assumptions used in the estimate:**

- System prompt: ~3,500 tokens (fixed, loaded every turn)
- CLAUDE.md: ~10 tokens per line (loaded every turn; measured on this repo's root CLAUDE.md and its 14 CLAUDE.md templates: 20,161 cl100k tokens over 2,048 lines, 9.8 per line, and about 30% more on Claude 4.7+ models)
- MCP servers: ~1,500 tokens per server, this tool's own assumption rather than a published figure. It models full schemas, which load up front only when tool search is off (`ENABLE_TOOL_SEARCH=false`, `CLAUDE_CODE_DISABLE_EXPERIMENTAL_BETAS` set, a HIPAA configuration, Microsoft Foundry deployments hosted on Azure, or models older than the Claude 4.5 generation on Google Cloud (Google managed, formerly Vertex AI)). Tool search is on by default, including behind a custom `ANTHROPIC_BASE_URL` since v2.1.304 (a 400 or 422 from the gateway is retried without it), and then only tool names and server instructions enter context until Claude uses a tool ([MCP tool search](https://code.claude.com/docs/en/mcp#configure-tool-search), read 2026-11-01)
- Conversation history: ~1,500 tokens per turn (cumulative)
- Output: ~500 tokens per turn
- Caching: each turn bills the way Claude Code caches a conversation: the previous request is a cache read and only the new exchange is a 5-minute cache write (1.25x input); a prompt under the model's minimum cacheable length is billed at full input ([Claude Code prompt caching](https://code.claude.com/docs/en/prompt-caching)). For reference, Anthropic measured agent loops on its API reading a median 84.2% of input from cache (upper quartile 91.7%; 14 days ending 2026-08-23, 303,003 organization-days from 106,487 organizations; [cost guide](https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence), read 2026-11-01)

### compare_models

Compare cost across every model in the pricing table for a given workload.

**Parameters:**

| Name | Type | Required | Description |
|------|------|----------|-------------|
| `input_tokens` | number | yes | Number of input tokens |
| `output_tokens` | number | yes | Number of output tokens |

**Example usage:**

> "Compare model costs for 100K input tokens and 5K output tokens."

Returns cost for each model, identifies the cheapest option, and shows the percentage saved versus the most expensive model. `input_tokens` is treated as one request's prompt, so Haiku 5.5 is priced at $0.50/$2.50 when it is over 100,000.

## Pricing Reference

All estimates use current API pricing (verified 2026-12-22, per 1M tokens):

| Model | Input | Output | Cache Hit | Min cacheable prompt |
|-------|-------|--------|-----------|---------------------:|
| Fable 5.2 (alias: `fable`) | $8.00 | $40.00 | **$0.20** | 512 |
| Fable 5.1 (alias: `fable-5.1`, legacy) | $10.00 | $50.00 | $0.25 | 512 |
| Fable 5 (alias: `fable-5`) | $10.00 | $50.00 | $1.00 | 512 |
| Opus 5.6 (alias: `opus`) | $4.00 | $20.00 | **$0.20** | 512 |
| Opus 5.5 (alias: `opus-5.5`, legacy) | $4.00 | $20.00 | $0.20 | 512 |
| Opus 5 (alias: `opus-5`, legacy) | $5.00 | $25.00 | $0.50 | 512 |
| Opus 4.8 (alias: `opus-4.8`, legacy) | $5.00 | $25.00 | $0.50 | 1,024 |
| Opus 4.7 (alias: `opus-4.7`, legacy) | $5.00 | $25.00 | $0.50 | 2,048 |
| Opus 4.6 (alias: `opus-4.6`, legacy) | $5.00 | $25.00 | $0.50 | 4,096 |
| Sonnet 5.6 (alias: `sonnet`) | $2.00 | $10.00 | **$0.10** | 512 |
| Sonnet 5.5 (alias: `sonnet-5.5`, legacy) | $2.00 | $10.00 | $0.10 | 512 |
| Sonnet 5 (alias: `sonnet-5`, legacy) | $2.00 | $10.00 | $0.20 | 1,024 |
| Haiku 5.5 (alias: `haiku`), prompt <= 100K tokens | $0.10 | $0.50 | $0.01 | 512 |
| Haiku 5.5 (alias: `haiku`), prompt > 100K tokens | $0.50 | $2.50 | $0.05 | 512 |
| Haiku 4.5 (alias: `haiku-4.5`, legacy) | $1.00 | $5.00 | $0.10 | 4,096 |

Cache hits have three multipliers: 0.1x base input by default, 0.025x on Fable 5.2, Mythos 5.2, Fable 5.1 and Mythos 5.1, and 0.05x on Opus 5.6, Opus 5.5, Sonnet 5.6 and Sonnet 5.5.

Token estimation uses a ~4 characters per token approximation. That ratio fits pre-4.7 models; Anthropic puts the current tokenizer at about 2.5 characters per token for general text (1M tokens is roughly 2.5M characters, per the [models overview](https://platform.claude.com/docs/en/models/overview)), so on Claude 4.7 and later models these counts can run 37.5% low (computed: 1 - 2.5/4). Use the [token counting API](https://platform.claude.com/docs/en/build-with-claude/token-counting) for exact numbers.

**Minimum cacheable prompt.** A `cache_control` block on a prefix shorter than the model's floor is silently ignored: no error, no `cache_creation_input_tokens`, and full input price on every turn. Both `estimate_cost` and `session_estimate` emit a warning when your prefix falls below the floor for the selected model.

**Opus 5.6 note.** Opus 5.6 (released 2026-12-21) has the same rates as Opus 5.5. Its thinking is always on too, and effort defaults to `medium`, so the ~500 output tokens per turn is a floor here as well. It has no generally available fast mode on the Claude API.

**Opus 5.5 note.** Opus 5.5 (released 2026-09-22) costs 20% less per token than Opus 5, but adaptive thinking is always on and reasoning tokens bill as output, so the ~500 output tokens per turn assumed above is a floor, not an average. Effort is the only control: it defaults to `medium` (Opus 5 defaulted to `high`), and `thinking: {type: "disabled"}` or a `budget_tokens` setting returns a 400. On legacy Opus 5 (`opus-5`), setting `thinking` to disabled is legal only at effort `high` or below; pairing it with `xhigh` or `max` returns a 400.

**Haiku 5.5 note.** Haiku 5.5 (released 2026-10-07) is priced by prompt length: $0.10/$0.50 up to 100K prompt tokens, $0.50/$2.50 above. Anthropic prices each request on its own and counts cache reads and writes in the prompt length, so this server checks each request (each projected turn in a multi-turn estimate) against the 100,000-token threshold and prices the whole request, output included, at that tier. A 100,000-token prompt costs $0.010 of input; a 100,001-token one costs $0.050. Haiku 5.5 also counts ~30% more tokens than Haiku 4.5 for the same text, which this server's ~4 characters per token estimate does not model.

**Sonnet 5.6 note.** Sonnet 5.6 (released 2026-12-21) has the same rates as Sonnet 5.5. Its default effort is `medium` (Sonnet 5.5: `high`) and thinking can't be turned off (`thinking: {type: "between_tools"}` returns a 400). In Anthropic's testing it cost around 10% more than Sonnet 5.5 at default effort levels in Claude Code, and `low` effort costs less than `medium` ([prompting guide](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-sonnet-5-6), read 2026-12-22). This server does not model that difference.

**Sonnet 5.5 note.** Sonnet 5.5 (released 2026-09-28) has the same $2/$10 and tokenizer as Sonnet 5, and since 2026-10-07 half the cache-read price ($0.10 vs $0.20), but adaptive thinking is on by default (effort `high`) and reasoning tokens bill as output, so the ~500 output tokens per turn is a floor here too. `thinking: {type: "disabled"}` returns a 400; the lowest setting is `thinking: {type: "between_tools"}`, accepted at effort `high` or below. Effort levels are recalibrated, so re-run your effort sweep rather than carrying a Sonnet 5 setting over.

Fast Mode is 2x each model's own base rate -- $16/$80 on Fable 5.2 and Mythos 5.2 (no beta header), $8/$40 on Opus 5.5 (generally available since 2026-10-15, no beta header) and on Opus 5.6 (Claude Models on Google Cloud only; not generally available on the Claude API), and $10/$50 on Opus 5 (research preview, `fast-mode-2026-02-01` beta header), the only models that support it ([fast mode](https://platform.claude.com/docs/en/build-with-claude/fast-mode), read 2026-12-22) -- and this server does not model it. Opus 4.8 fast mode was removed on 2026-11-30. The old 6x tier on Opus 4.7 / 4.6 no longer exists: Opus 4.7 errors on `speed: "fast"`, and Opus 4.6 silently runs at standard speed and standard rates.

## Development

The server is written in TypeScript and uses the `@modelcontextprotocol/sdk` package with `StdioServerTransport` for communication.

```
src/index.ts    -- server implementation (tools, pricing, handlers)
dist/           -- compiled output (generated by pnpm run build)
```

To rebuild after changes:

```bash
pnpm run build
```
