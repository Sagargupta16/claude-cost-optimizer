# Claude Cost Estimator - VS Code Extension

A lightweight VS Code extension that shows estimated token count and Claude API cost for the active file, directly in the status bar. All estimation runs locally with no API calls.

## Features

- **Status bar token count**: Shows `~1,247 tokens | $0.004` for the active file, updated in real time as you type.
- **Estimate Current File**: Detailed breakdown of input/output costs across all Claude model tiers (Fable 5.2, Opus 5.6, Sonnet 5.6, Haiku 5.5, legacy Fable/Opus/Sonnet/Haiku snapshots including Opus 5.5, Sonnet 5.5 and Haiku 4.5).
- **Estimate CLAUDE.md Per-Turn Cost**: Finds all CLAUDE.md files in the workspace and calculates how much they add to each turn of a Claude Code session. Warns when the file is too small to be cacheable on the selected model.
- **Check Project Configuration**: Audits your workspace for CLAUDE.md and .claude/settings.json, including file-read exclusions (`Read(...)` rules under `permissions.deny`). Reports missing files and suggests improvements. A `.claudeignore` file has no effect in Claude Code (the [permissions page](https://code.claude.com/docs/en/permissions), read 2026-11-01, says to use Read deny rules instead), so move its patterns into `permissions.deny`.
- **CLAUDE.md size warning**: The status bar turns yellow when a CLAUDE.md file exceeds the configured line threshold, since large instruction files increase per-turn costs.

## Installation

This extension is not yet published to the VS Code Marketplace. To run it in development mode:

```bash
cd tools/vscode-extension
npm install
npm run compile
```

Then open VS Code, press `F5` (or Run > Start Debugging), and select "VS Code Extension Development Host". The extension will activate in the new window.

Alternatively, to install locally as a VSIX:

```bash
npm install -g @vscode/vsce
cd tools/vscode-extension
npm install
npm run compile
vsce package
code --install-extension claude-cost-estimator-0.1.0.vsix
```

## Commands

Open the command palette (`Ctrl+Shift+P` / `Cmd+Shift+P`) and search for:

| Command | Description |
|---------|-------------|
| Claude Cost: Estimate Current File | Show token count and cost breakdown for the active file |
| Claude Cost: Estimate CLAUDE.md Per-Turn Cost | Calculate per-turn and 20-turn session costs for all CLAUDE.md files |
| Claude Cost: Check Project Configuration | Audit workspace for Claude Code config files |

## Configuration

| Setting | Default | Description |
|---------|---------|-------------|
| `claudeCost.defaultModel` | `sonnet` | Model for cost estimation: `fable` (Fable 5.2), `fable-5.1` (legacy), `fable-5`, `opus` (Opus 5.6), `opus-5.5` (legacy), `opus-5`, `opus-4.8`, `opus-4.7`, `opus-4.6`, `sonnet` (Sonnet 5.6), `sonnet-5.5` (legacy), `sonnet-5`, `sonnet-4.6`, `haiku` (Haiku 5.5), or `haiku-4.5` (legacy Haiku 4.5) |
| `claudeCost.showInStatusBar` | `true` | Show the token count status bar item |
| `claudeCost.claudeMdWarningThreshold` | `150` | Line count above which CLAUDE.md triggers a warning |

## How Token Estimation Works

The extension uses a character-based heuristic rather than a real BPE tokenizer:

- Code files average ~4 characters per token
- Prose files average ~3.5 characters per token
- The ratio is blended based on how many syntax characters the file contains

This is fast and dependency-free but not calibrated against Claude's tokenizer: Anthropic gives about 2.5 characters per token for general text on the current tokenizer (1M tokens is roughly 2.5M characters, per the [models overview](https://platform.claude.com/docs/en/models/overview)), below the 3.5-4 used here. For exact counts use the [token counting API](https://platform.claude.com/docs/en/build-with-claude/token-counting).

## Pricing Data

Costs are based on Claude API pricing as of 2026-12-22:

| Model | Input (per 1M tokens) | Output (per 1M tokens) | Min cacheable prompt |
|-------|:---------------------:|:----------------------:|:--------------------:|
| Fable 5.2 (alias: `fable`) | $8.00 | $40.00 | 512 |
| Fable 5.1, legacy (alias: `fable-5.1`) | $10.00 | $50.00 | 512 |
| Fable 5 (alias: `fable-5`) | $10.00 | $50.00 | 512 |
| Opus 5.6 (alias: `opus`) | $4.00 | $20.00 | 512 |
| Opus 5.5, legacy (alias: `opus-5.5`) | $4.00 | $20.00 | 512 |
| Opus 5, legacy (alias: `opus-5`) | $5.00 | $25.00 | 512 |
| Opus 4.8, legacy (alias: `opus-4.8`) | $5.00 | $25.00 | 1,024 |
| Opus 4.7, legacy (alias: `opus-4.7`) | $5.00 | $25.00 | 2,048 |
| Opus 4.6, legacy (alias: `opus-4.6`) | $5.00 | $25.00 | 4,096 |
| Sonnet 5.6 (alias: `sonnet`) | $2.00 | $10.00 | 512 |
| Sonnet 5.5, legacy (alias: `sonnet-5.5`) | $2.00 | $10.00 | 512 |
| Sonnet 5, legacy (alias: `sonnet-5`) | $2.00 | $10.00 | 1,024 |
| Haiku 5.5 (alias: `haiku`), prompt <= 100K tokens | $0.10 | $0.50 | 512 |
| Haiku 5.5 (alias: `haiku`), prompt > 100K tokens | $0.50 | $2.50 | 512 |
| Haiku 4.5, legacy (alias: `haiku-4.5`) | $1.00 | $5.00 | 4,096 |

The `opus` alias points at Opus 5.6 (released 2026-12-21), Anthropic's recommended default, at $4/$20 -- 20% below Opus 5 and the same rates as Opus 5.5, which stays as a legacy snapshot under `opus-5.5`. Opus 5, 4.8, 4.7, and 4.6 stay in the table as legacy snapshots at $5/$25 so you can price an older pinned model, not because you should pick one. The `sonnet` alias points at Sonnet 5.6 (released 2026-12-21), the current Sonnet flagship at the same $2/$10 as Sonnet 5.5 and Sonnet 5, which stay as legacy snapshots under `sonnet-5.5` and `sonnet-5`. In Anthropic's testing Sonnet 5.6 cost around 10% more than Sonnet 5.5 at default effort levels in Claude Code, and `low` effort costs less than `medium` ([prompting guide](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-sonnet-5-6), read 2026-12-22). The `haiku` alias points at Haiku 5.5 (released 2026-10-07): $0.10/$0.50 up to 100K prompt tokens, $0.50/$2.50 above. The extension prices each request at its own tier: a file, or a per-turn estimate, whose prompt is over 100,000 tokens pays the higher rates for input and output. Legacy Haiku 4.5 stays under `haiku-4.5` at $1/$5.

Cache reads have three multipliers: 0.1x base input by default, 0.025x on Fable 5.2 ($0.20/MTok) and Fable 5.1 ($0.25/MTok), and 0.05x on Opus 5.6 and 5.5 ($0.20/MTok) and Sonnet 5.6 and 5.5 ($0.10/MTok).

Sonnet 5 is $2/$10 permanently -- the launch rate was labelled introductory through 2026-08-31, but Anthropic made it standard and cancelled the increase to $3/$15.

**Minimum cacheable prompt.** A `cache_control` block on a prefix shorter than the listed floor is silently ignored: no error, no `cache_creation_input_tokens`, and full input price on every turn. "Estimate CLAUDE.md Per-Turn Cost" adds a note when your CLAUDE.md falls below the floor for the selected model. Watch this on legacy Haiku 4.5 especially -- its 4,096-token floor is 8x Opus 5.6's (Haiku 5.5's is 512), so a CLAUDE.md that caches fine on Opus quietly pays full price on Haiku 4.5.

> **Opus 5.6 and 5.5 note.** Both run adaptive thinking always on and reasoning tokens bill as output. The per-turn output figure here assumes a flat 500 tokens, which is a floor rather than an average. Thinking cannot be disabled on either (`thinking: {type: "disabled"}` returns a 400), so lower `output_config.effort` for routine turns -- it defaults to `medium`. On legacy Opus 5, setting `thinking` to disabled is legal only at effort `high` or below.

## Publishing to the Marketplace (Future)

To publish as a proper VS Code extension:

1. Create a publisher account at https://marketplace.visualstudio.com/manage
2. Add a `publisher` field to package.json
3. Add an icon (128x128 PNG) and set the `icon` field
4. Run `vsce publish`

See the [VS Code publishing docs](https://code.visualstudio.com/api/working-with-extensions/publishing-extension) for details.
