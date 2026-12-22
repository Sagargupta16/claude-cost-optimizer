Analyze this project's Claude Code cost efficiency and provide an optimization report.

Do not ask clarifying questions. Run every step below, collect the data, and produce the final report.

## Steps

### 1. Check CLAUDE.md

Read `CLAUDE.md` in the project root. If it exists:
- Count the total number of lines.
- Flag if it exceeds 200 lines. Anthropic's guidance: "target under 200 lines per CLAUDE.md file. Longer files consume more context and reduce adherence." There is no character limit (the only size cap: Claude Code skips a file over 4 MiB); the whole file loads at launch and costs tokens every session. `@path` imports do not help here: imported files load at launch alongside the CLAUDE.md that references them.
- Check whether it contains large code blocks, verbose examples, or workflow-specific sections (PR reviews, DB migrations) that could move into skills, path-scoped `.claude/rules/` files (with `paths:` frontmatter) or a subdirectory CLAUDE.md so they load on demand. Files that load on demand are capped per file (since v2.1.309: 40,000 characters at a 200K window, 150,000 at 1M; https://code.claude.com/docs/en/memory, read 2026-11-01), so keep each one under the cap.
- Note whether it uses a concise, structured format (headings, bullet points, tables) vs. prose paragraphs.

If it does not exist, record that as a finding -- projects without CLAUDE.md cause Claude to spend extra tokens exploring the codebase on every session.

### 2. Check file-read exclusions (Read deny rules)

Claude Code keeps its file tools out of paths through `Read(...)` rules in `permissions.deny`. It does not read a `.claudeignore` file: the permissions page says the file has no effect and to move its entries into Read deny rules (https://code.claude.com/docs/en/permissions, read 2026-11-01). A Read deny also blocks Edit and Write on that path, but it does not cover commands that read without naming a file (`grep -r pattern .`).

Read `permissions.deny` in `.claude/settings.json` (fall back to `.claude/settings.local.json`) and count the entries of the form `Read(...)`. If there are any:
- Assess coverage: do they exclude common high-token directories and files? Check for these specifically:
  - `node_modules/`, `dist/`, `build/`, `.next/`, `__pycache__/`, `.venv/`, `venv/`
  - Lock files: `package-lock.json`, `pnpm-lock.yaml`, `yarn.lock`, `poetry.lock`, `Pipfile.lock`
  - Generated files: `*.min.js`, `*.min.css`, `*.map`, `*.bundle.js`
  - Large data: `*.csv`, `*.parquet`, `*.sqlite`, `*.db`
  - Media: `*.png`, `*.jpg`, `*.gif`, `*.mp4`, `*.ico`
- List any obvious gaps (common expensive directories or files that are not excluded).

Rules use gitignore syntax: `Read(./dist/**)` is relative to the project, and a bare name such as `Read(.env)` matches at any depth.

If there are no `Read(...)` rules, record that as a significant finding and include this starter block in the recommendation (do not edit settings files during the audit):

```json
{
  "permissions": {
    "deny": [
      "Read(./node_modules/**)",
      "Read(./dist/**)",
      "Read(./build/**)",
      "Read(./coverage/**)",
      "Read(./.env)",
      "Read(./.env.*)",
      "Read(*.min.js)",
      "Read(./package-lock.json)"
    ]
  }
}
```

If a `.claudeignore` exists in the project root, record that it is not read by Claude Code, and include its patterns converted to `Read(...)` rules in the recommendation: a line `dir/` becomes `Read(./dir/**)`; a line containing `/` elsewhere becomes `Read(./line)` (strip a leading `/`); a bare name or glob with no `/` becomes `Read(line)`. Skip blank lines, `#` comments and `!` negations.

No published measurement exists for what Read deny rules save. Do not put a percentage on this recommendation; say the effect depends on how often Claude would otherwise open those files.

### 3. Check .claude/settings.json

Check whether `.claude/settings.json` exists. If it exists:
- Read it and note:
  - Which model is configured as default (if any).
  - Whether any permission allowlists or denylists are set (Read deny rules are scored in step 2).
  - Whether any cost-related settings are configured, such as `env.CLAUDE_CODE_MAX_TURNS` (the settings form of `--max-turns`), `promptCacheTtl`, per-model effort in `modelSettings`, `maxEffortLevel` (caps effort on any plan and provider), `availableModels` with `enforceAvailableModels`, or `fastModePerSessionOptIn`.
  - Effort facts for that check (https://code.claude.com/docs/en/model-config and https://code.claude.com/docs/en/settings-reference, read 2026-11-01): `effortLevel` and `modelSettings` accept only `low`, `medium`, `high` and `xhigh` (`max` is session-only, so `"effortLevel": "max"` in a settings file is not a valid setting). A top-level `effortLevel` in user settings does not apply to Opus 5.5 and newer; in project, local or managed settings it applies to every model. Claude Code's own default is `medium` on Opus 5.5 and later, Sonnet 5.5 and later and Haiku 5.5. `alwaysThinkingEnabled: false` has no effect on Opus 5.5 and later, Sonnet 5.5 and later, Haiku 5.5 or the Fable models (https://code.claude.com/docs/en/model-config, read 2026-12-22), so do not report it as a saving.
- Flag if Opus is the default for a project where Sonnet or Haiku would suffice for most tasks. Opus 5.6 is $4/$20 per 1M input/output tokens; Sonnet 5.6 ($2/$10, the same as legacy Sonnet 5.5 and 5) is 2x cheaper and Haiku 5.5 ($0.10/$0.50 up to 100K prompt tokens, $0.50/$2.50 above) is 40x cheaper per token at or under 100K and 8x above.

If it does not exist, note that the project is using global defaults.

### 4. Check MCP Servers

Run `claude mcp list` in the project root using Bash. If the command is not available or fails, read the `mcpServers` object in `.mcp.json` at the project root (project scope) and in `~/.claude.json` (user scope, plus per-project entries under `projects`). MCP servers are not configured in `settings.json`.

- Count the number of MCP servers connected.
- Check whether tool search is on. It is on by default: only tool names and server instructions enter context until Claude uses a specific tool. It is off when `ENABLE_TOOL_SEARCH=false` or `CLAUDE_CODE_DISABLE_EXPERIMENTAL_BETAS=1` is set (check the `env` blocks of both settings files and the shell environment), in a HIPAA configuration, or on Microsoft Foundry deployments hosted on Azure; then full tool schemas load up front on every request. A custom `ANTHROPIC_BASE_URL` no longer turns it off: it is on by default behind one since v2.1.304 (https://code.claude.com/docs/en/mcp#configure-tool-search, read 2026-11-01).
- No per-server token figure is published. Do not estimate one; tell the user to run `/context` to see what MCP tools actually consume.
- Flag if more than 3 servers are connected (each adds its tool names and server instructions even with tool search on).
- Flag any servers that appear unused or redundant (disable them with `/mcp`), and any server that duplicates an installed CLI such as `gh`, `aws`, `gcloud` or `sentry-cli`. Anthropic recommends the CLI when available because it adds no per-tool listing.

### 5. Check Conversation Patterns

Look for signs of common cost pitfalls:
- Check if there are custom commands in `.claude/commands/` that could reduce repetitive prompting.
- Check if the project has large files (>500 lines) that Claude is likely to read in full when targeted reads would suffice.
- Count the total number of files in the project (excluding ignored directories) to estimate codebase complexity.

## Scoring

Calculate a letter grade based on these criteria. Start at 100 points and subtract:

| Finding | Penalty |
|---------|---------|
| No CLAUDE.md | -20 |
| CLAUDE.md over 200 lines | -10 |
| CLAUDE.md over 300 lines | -20 (replaces the -10) |
| No `Read(...)` rules in `permissions.deny` (a `.claudeignore` does not count) | -20 |
| Read deny rules exist but miss 3+ common exclusions | -10 |
| No .claude/settings.json (using global defaults only) | -5 |
| Default model is Opus with no task-based switching configured | -10 |
| 4+ MCP servers connected | -10 |
| 6+ MCP servers connected | -15 (replaces the -10) |
| No custom commands defined | -5 |

Grade scale:
- 90-100: A+ (Highly optimized)
- 80-89: A (Well optimized)
- 70-79: B (Good, room for improvement)
- 60-69: C (Average, notable savings available)
- 50-59: D (Below average, significant waste)
- Below 50: F (Unoptimized, immediate action needed)

## Cost Estimate

Estimate the per-session cost using these assumptions:
- Average session: 40 turns
- CLAUDE.md is loaded every turn (line count x ~10 tokens per line, measured on this repo's root CLAUDE.md and 14 CLAUDE.md templates: 20,161 cl100k tokens over 2,048 lines, 9.8 per line; the Claude 4.7+ tokenizer gives about 30% more)
- MCP servers: leave them out of the per-turn number (no per-server figure is published) and say so; if tool search is off, note that the estimate is low because full tool schemas load up front
- Base system prompt: ~3,500 tokens per turn. This is the repo's modelling assumption, not a published figure; Claude Code's real system prompt plus its built-in tool definitions is larger, and `/context` shows the actual number, or `claude-rate --usage` (claude-rate 0.4.0 or later) for the user's own history: its startup floor line is the prompt size of each session's first request
- Average output per turn: ~500 tokens
- Use the pricing for the configured model (default to Opus 5.6 at $4/$20 per 1M input/output tokens if no model is set). Rates per 1M input/output: Opus 5.6 $4/$20 (legacy Opus 5.5 the same), Sonnet 5.6 $2/$10 (cache read $0.10, 0.05x input; legacy Sonnet 5.5 the same), Haiku 5.5 $0.10/$0.50 when a request's prompt is at most 100,000 tokens and $0.50/$2.50 above, Fable 5.2 $8/$40 (legacy Fable 5.1 $10/$50); legacy Opus 5 and Opus 4.x $5/$25, legacy Sonnet 5 $2/$10, legacy Haiku 4.5 $1/$5, legacy Sonnet 4.6 $3/$15, and Sonnet 4.5 $3/$15 (retired on the Claude API on 2026-11-30, still served on Bedrock; migrate to Sonnet 5.6). Haiku 5.5 prices each request on its own, its prompt length counts cache reads and writes, and a request over the threshold pays the higher rates on all of it: a 100,000-token prompt is $0.010 of input, a 100,001-token prompt $0.050 (5x). Price each turn at the tier its own prompt falls in. From Claude Code v2.1.354 the `sonnet` alias is Sonnet 5.6 and `opus` is Opus 5.6 on the Anthropic API, Claude Platform on AWS, Bedrock, Google Cloud and Foundry (exceptions: Bedrock EU, Japan and Australia regions can keep Opus 5.5 and Sonnet 4.5 where there is no 5.6 profile, Mantle does not have 5.6 yet, and Claude apps gateway sessions stay on 5.5). Earlier versions resolve `sonnet` to an older model on the cloud providers, on Bedrock to Sonnet 4.5 ($3/$15). The `haiku` alias is Haiku 5.5 on the Anthropic API (Claude Code v2.1.293+) but Haiku 4.5 ($1/$5) on Claude Platform on AWS, Bedrock, Google Cloud and Foundry
- Caching: the system prompt and CLAUDE.md are a stable prefix, so bill it the way Claude Code caches a conversation. Turn 1 writes it at the 5-minute cache-write rate (1.25x input); the other 39 turns read it at the model's cache-read rate (0.05x input on Opus 5.6, Opus 5.5, Sonnet 5.6 and Sonnet 5.5, 0.025x on Fable 5.2 and Fable 5.1, 0.1x on the other models). If the prefix is under the model's minimum cacheable prompt (512 tokens on the current models, 1,024 on Opus 4.8, Sonnet 5 and Sonnet 4.6, 2,048 on Opus 4.7, 4,096 on Opus 4.6 and Haiku 4.5), bill every turn at full input. Conversation history is not modeled, so say the estimate runs low for long sessions

Show the math briefly, then give the final estimate.

## Report Format

Present findings in exactly this format:

```
CLAUDE CODE COST OPTIMIZATION REPORT
=====================================
Project: {project name from directory or CLAUDE.md}
Date:    {today's date}

CONFIGURATION AUDIT
-------------------
CLAUDE.md:          {EXISTS / MISSING} ({n} lines)
Read deny rules:    {n} in permissions.deny{; .claudeignore found (not read by Claude Code)}
settings.json:      {EXISTS / MISSING} (model: {model or "default"})
MCP servers:        {n} connected (tool search: {ON / OFF})
Custom commands:    {n} defined

COST ESTIMATE
-------------
Model:              {model}
Est. input/turn:    ~{n} tokens
Est. output/turn:   ~{n} tokens
Est. session cost:  ~${n.nn} (40 turns)
Est. monthly cost:  ~${n.nn} (assuming 5 sessions/day, 22 workdays)

GRADE: {letter grade} ({score}/100)

ISSUES FOUND
------------
1. {issue description}
2. {issue description}
...

RECOMMENDATIONS (ranked by impact)
-----------------------------------
1. [{HIGH/MED/LOW}] {recommendation} -- saves ~{n}% per session
2. [{HIGH/MED/LOW}] {recommendation} -- saves ~{n}% per session
...

ESTIMATED SAVINGS IF ALL APPLIED: ~{n}% reduction (~${n.nn}/session -> ~${n.nn}/session)
```

Keep the report factual and specific. Do not pad with generic advice. Every recommendation must reference a concrete finding from the audit above. Where no measurement exists (Read deny rules, MCP servers), write "no published figure" in place of the percentage and leave it out of the total.
