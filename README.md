<p align="center"><img src="docs/assets/readme-header.svg" alt="Claude Cost Optimizer" width="100%"></p>

# Claude Cost Optimizer

![GitHub stars](https://img.shields.io/github/stars/Sagargupta16/claude-cost-optimizer?style=flat-square&cacheSeconds=86400)
![GitHub forks](https://img.shields.io/github/forks/Sagargupta16/claude-cost-optimizer?style=flat-square&cacheSeconds=86400)
![Latest release](https://img.shields.io/github/v/release/Sagargupta16/claude-cost-optimizer?style=flat-square&cacheSeconds=86400)
![License](https://img.shields.io/badge/License-MIT-blue?style=flat-square)
![Last Commit](https://img.shields.io/github/last-commit/Sagargupta16/claude-cost-optimizer?style=flat-square&cacheSeconds=86400)

See what your Claude Code sessions cost and where the money goes, then change what costs most. A grader for your setup, a skill for your sessions, hooks with dollar caps, 12 guides, and prices with the date they were checked.

<p>
<picture>
  <source media="(max-width: 1011px) and (prefers-color-scheme: dark)" srcset="docs/readme/install-dark-phone.svg">
  <source media="(max-width: 1011px)" srcset="docs/readme/install-light-phone.svg">
  <source media="(prefers-color-scheme: dark)" srcset="docs/readme/install-dark.svg">
  <img src="docs/readme/install-light.svg" width="880" alt="In a terminal, claude plugin install cost-mode --marketplace Sagargupta16/claude-cost-optimizer adds the marketplace and installs the plugin. The skill holds five sets of rules: Response Rules, Model Routing, Session Awareness, Workflow Levers and Code Generation. In Claude Code someone types: /cost-mode add tests for ratelimit.py. The Model Routing rule for a single file of tests answers: Haiku 5.5 handles this at 1/40 the Opus 5.6 rate while the prompt stays under 100K tokens: /model haiku. Prices per 1M tokens: Opus 5.6 is $4.00 for input and $20.00 for output, Haiku 5.5 up to 100K is $0.10 and $0.50.">
</picture>
</p>

```bash
claude plugin install cost-mode --marketplace Sagargupta16/claude-cost-optimizer
```

Type `/cost-mode` in a session: Claude answers shorter from then on, and says so when a cheaper model or a plain CLI command would do. [Other agents and older versions](#install) have their own command.

**Or look first, and install nothing.** One command grades your setup, prices your last 30 days of usage and prints the fixes. It needs Python 3.10 or later; once downloaded, the script reads only local files.

```bash
curl -sSL https://raw.githubusercontent.com/Sagargupta16/claude-cost-optimizer/main/tools/claude-rate/rate.py | python3 -I - . --user --usage --fix
```

Windows PowerShell:

```powershell
irm https://raw.githubusercontent.com/Sagargupta16/claude-cost-optimizer/main/tools/claude-rate/rate.py | python -I - . --user --usage --fix
```

| See what I pay for | Pay less now | Learn why |
|--------------------|--------------|-----------|
| [Grade my setup, price my last 30 days](#rate-your-setup) | [Install cost-mode](#install) | [How a session is billed](#how-it-works) |
| [Estimate a month](https://sagargupta.online/claude-cost-optimizer/calculator/) | [Five changes, no install](#quick-start-5-minutes-no-skill-needed) | [The 12 guides](#guides) |
| [Check a public repo](https://sagargupta.online/claude-cost-optimizer/analyzer/) | [Budget hooks and other tools](#cli-tools), [templates](#templates) | [Prices](#pricing-reference) and [published evidence](#how-far-can-you-actually-go) |

> **No one has published a typical saving for a mixed Claude Code workload, so this repo does not quote one.** What has been measured, on which agent and by whom, is in [How far can you actually go?](#how-far-can-you-actually-go) For your own number, run `/usage` in Claude Code or [claude-rate](#rate-your-setup).

## How It Works

<p>
<picture>
  <source media="(max-width: 1011px) and (prefers-color-scheme: dark)" srcset="docs/readme/how-it-works-dark-phone.svg">
  <source media="(max-width: 1011px)" srcset="docs/readme/how-it-works-light-phone.svg">
  <source media="(prefers-color-scheme: dark)" srcset="docs/readme/how-it-works-dark.svg">
  <img src="docs/readme/how-it-works-light.svg" width="880" alt="One example session of 30 turns on Opus 5.6, at the posted rates of 2026-12-22. Every turn sends the whole talk again: 17,000 tokens on turn 1, 60,500 on turn 30, 1,177,500 in all, for $0.82. Sent again, read from the cache at $0.20 per 1M tokens: 94% of the tokens, 27% of the bill; the templates give you a short CLAUDE.md and cache-guard.sh warns on a model switch. New this turn, written to the cache at $5.00: 5% of the tokens, 37% of the bill; claude-rate --fix prints Read rules for build files and output-trim.sh trims passing build and test runs. Output, answers and thinking, at $20.00: 1% of the tokens, 36% of the bill; cost-mode gives shorter answers and suggests /effort low for routine turns. claude-rate --usage prints this split from your own last 30 days, read on your machine.">
</picture>
</p>

1. **Every turn sends the whole conversation again.** The cache makes that part cheap, $0.20 instead of $4.00 per 1M tokens on Opus 5.6. A pause longer than the cache lifetime or a switch of model breaks it, and the next turn writes everything again at the write price: $5.00 on Opus 5.6 ($8.00 with the one-hour cache), or the new model's after a switch.
2. **What is new goes in at $5.00** ($8.00 with the one-hour cache): the files Claude read, what a command printed, its last answer. From then on it is part of what every later turn sends.
3. **Output costs $20.00, 100 times a token read from the cache.** Thinking is billed as output too, and lower effort shortens it; a rule about short answers does not.
4. **Your split will differ.** The picture is the session of [Before vs After](#before-vs-after): arithmetic with the posted rates, not a measurement. `claude-rate --usage` prints the split of your own sessions.

The long version, with the formulas: [Understanding Costs](guides/01-understanding-costs.md) and [Prompt Caching](guides/08-prompt-caching.md).

---

## Rate your setup

<p align="center"><img src="docs/assets/terminal-demo.svg" alt="claude-rate grading this repo in a terminal: 88 of 100 (A) across seven categories, then the estimated monthly cost on Fable 5.2, Opus 5.6, Sonnet 5.6 and Haiku 5.5, and a hint to run --fix" width="560"></p>

<p align="center"><sub>The tool's real output on this repo (project grade only), rendered by <code>scripts/render-terminal-demo.py</code>.</sub></p>

`claude-rate` is one Python file that runs on your machine: no signup, no install, no upload. Python 3.10 or later is the only requirement (preinstalled on most Linux distributions; on macOS it comes with the Xcode Command Line Tools). Run it in your project directory with the command [at the top](#claude-cost-optimizer); in Git Bash or Windows cmd write `python` instead of `python3`.

It grades the project, your user-level setup in `~/.claude` and your last 30 days of Claude Code usage, then prints the fixes. Drop `--user --usage` to grade only the project. Add `--what-if fable-5-2` (or any model) to reprice your own recorded tokens on that model.

<details>
<summary><b>Keep it as a command</b></summary>

`claude-rate` is not on PyPI or npm yet. With [uv](https://docs.astral.sh/uv/), on every system:

```bash
uv tool install "git+https://github.com/Sagargupta16/claude-cost-optimizer#subdirectory=tools/claude-rate"
claude-rate . --user --usage --fix
```

Without uv, on macOS or Linux:

```bash
curl -sSL https://raw.githubusercontent.com/Sagargupta16/claude-cost-optimizer/main/tools/claude-rate/install.sh | sh -s -- --install
```

It puts `claude-rate` in `~/.local/bin`.

</details>

<details>
<summary><b>Every flag you are likely to want</b></summary>

| Flag | What it does |
|------|--------------|
| `--fix` | Prints copy-pasteable fixes, for example the Read deny rules for the lock files and build folders found in the project |
| `--user` | Grades `~/.claude`: global instructions, skill listing, user MCP servers, user settings |
| `--usage` | Measures your local transcripts: cache hit rate, context size, list-price spend per model; `--usage 7` for a week |
| `--usage --by session` | Splits the spend by session, project, day, week, skill, MCP server and more |
| `--usage --what-if haiku` | Reprices your recorded tokens on another model (modeled, quality not tested) |
| `--usage --tools` | Shows which tool results fill your context |
| `--strict` | Exits with an error below grade B, for CI |
| `--max-context-tokens N` | Exits with an error when the always-loaded instructions pass N tokens |
| `--json` | Machine-readable output |
| `--statusline` | Cache time left, context and limit pace in Claude Code's status line; Claude Code calls it, see [statusline.json](templates/settings/statusline.json) |
| `--burn` | A live view of your spend in a terminal |

The rest is in [tools/claude-rate/README.md](tools/claude-rate/README.md#flags), with [usage reports](tools/claude-rate/README.md#usage-reports) and [live modes](tools/claude-rate/README.md#live-modes-inside-a-session).

</details>

<details>
<summary><b>What it reads, and what it can see that the web analyzer cannot</b></summary>

`--user` and `--usage` grade your user-level setup -- global instructions, skill listing, user MCP servers, user settings -- and your measured usage from local Claude Code transcripts: cache hit rate, context size, and list-price spend per model (last 30 days by default). All of it is read locally; nothing leaves your machine.

Since 0.4.0, `--usage` also shows where the spend went: cache breaks with their likely cause and what each re-write cost above a warm read, spend by token class, main thread against subagents, the top sessions and the limits you hit.

The local rater works on private and uncommitted repos and inspects things the web analyzer can't reach: `settings.local.json`, whether your `Read(...)` deny rules cover the lock files actually on disk, and secrets in your working tree. The [web analyzer](https://sagargupta.online/claude-cost-optimizer/analyzer/) applies the same 7-category rubric (CLAUDE.md, file-read exclusions, settings, MCP, hooks, security, skills/agents/commands) to any public repo.

</details>

### Public repos -- web tools

Three pages at [sagargupta.online/claude-cost-optimizer](https://sagargupta.online/claude-cost-optimizer/), nothing to install. They run in your browser.

| Tool | What It Does |
|------|-------------|
| **[Repo Analyzer](https://sagargupta.online/claude-cost-optimizer/analyzer/)** | Paste a GitHub URL to get a cost audit, grade (A+ to F), and recommendations |
| **[Cost Calculator](https://sagargupta.online/claude-cost-optimizer/calculator/)** | Estimate monthly spend with interactive charts: per-turn cost curve, savings breakdown, model comparison |
| **[Badge Checker](https://sagargupta.online/claude-cost-optimizer/badge/)** | Score your setup and get a shields.io badge for your repo |

<table>
  <tr>
    <td width="50%"><a href="https://sagargupta.online/claude-cost-optimizer/analyzer/"><img src="docs/assets/screenshots/analyzer-desktop.webp" alt="Repo Analyzer report for this repo: grade A, 88 of 100, with the per-category score breakdown"></a></td>
    <td width="50%"><a href="https://sagargupta.online/claude-cost-optimizer/calculator/"><img src="docs/assets/screenshots/calculator-desktop.webp" alt="Cost Calculator at its defaults: Opus 5.6, 30 turns, $48.97 a month, with the per-category breakdown"></a></td>
  </tr>
  <tr>
    <td align="center"><b>Repo Analyzer</b>: paste a public repo, get a grade and the fixes</td>
    <td align="center"><b>Cost Calculator</b>: cache-aware monthly spend and where it goes</td>
  </tr>
</table>

<details>
<summary><b>The same pages on a phone</b></summary>

<p align="center">
  <img src="docs/assets/screenshots/home-phone.webp" alt="Home page on a phone" width="30%">
  <img src="docs/assets/screenshots/calculator-phone.webp" alt="Cost Calculator monthly estimate on a phone" width="30%">
  <img src="docs/assets/screenshots/analyzer-phone.webp" alt="Repo Analyzer grade on a phone" width="30%">
</p>

Screenshots come from `scripts/capture-screenshots.py` (Playwright against a local build, 1440x900 and 390x844), which also renders the site's 1200x630 social preview image.

</details>

---

## Install

<details open>
<summary><b>Claude Code</b></summary>

```bash
claude plugin install cost-mode --marketplace Sagargupta16/claude-cost-optimizer
```

This needs Claude Code 2.1.292 or later. In a session, or with an older version, use the two slash commands:

```text
/plugin marketplace add Sagargupta16/claude-cost-optimizer
/plugin install cost-mode@claude-cost-optimizer
```

Then switch it on in any session. It also loads by itself when you mention budget, cost, tokens or spending.

```text
/cost-mode              # Standard: concise fragments OK
/cost-mode lite         # Professional brevity, full sentences
/cost-mode strict       # Telegraphic, max brevity
/cost-mode off          # Resume normal behavior
```

</details>

<details>
<summary><b>Codex</b></summary>

```bash
codex plugin marketplace add Sagargupta16/claude-cost-optimizer
codex plugin add cost-mode@claude-cost-optimizer
```

Type `$` in Codex [to mention a skill](https://learn.chatgpt.com/docs/build-skills). The rules for short answers and small edits apply in every agent. The model, effort and session hints are written for Claude Code.

</details>

<details>
<summary><b>Grok Build (formerly Cursor), GitHub Copilot, Gemini CLI and others</b></summary>

```bash
npx skills add Sagargupta16/claude-cost-optimizer -a grok
npx skills add Sagargupta16/claude-cost-optimizer -a github-copilot
npx skills add Sagargupta16/claude-cost-optimizer -a gemini-cli
```

Each one puts the skill in `.agents/skills/` of your project. Leave out `-a` and the installer asks which agents you use; its [supported agents table](https://github.com/vercel-labs/skills#supported-agents) has the full list, Cline included. `-a claude-code` works too, without the plugin, and `-g` installs for all your projects.

The rules for short answers and small edits apply in every agent. The model, effort and session hints are written for Claude Code.

</details>

<details>
<summary><b>Update or remove</b></summary>

```bash
claude plugin update cost-mode@claude-cost-optimizer
claude plugin uninstall cost-mode@claude-cost-optimizer
```

</details>

---

## What cost-mode Does

| Feature | What It Tells Claude |
|---------|----------------------|
| **Strips filler** | Drop pleasantries, hedging, restating your question, trailing summaries |
| **Suggests cheaper models** | Say when a cheaper model is likely to finish the task, and name it: `/model haiku` |
| **Suggests CLI tools** | Point to `prettier`, `eslint --fix` or `git` for work that needs no model |
| **Session awareness** | Suggest `/compact` after 20 or more turns and `/clear` between unrelated tasks, and leave the model alone mid-task |
| **Minimal code gen** | Edit instead of rewriting, no obvious comments, no error handling for cases that cannot happen |
| **Auto-deactivates** | Go back to full answers for security warnings, destructive commands, and when you are confused |

Its first rule is to keep every technical detail and cut the rest. Code in commits and pull requests is written normally. It [has not been benchmarked](#the-honest-read), and it is input too: [when cost-mode saves nothing](skills/cost-mode/README.md#when-cost-mode-saves-nothing) has the numbers.

[Full skill documentation](skills/cost-mode/README.md)

---

## CLI Tools

The 8 tools in `tools/`, plus the budget hooks in `hooks/`. [claude-rate](#rate-your-setup) is the one to start with. Most of the others run from a clone:

```bash
git clone https://github.com/Sagargupta16/claude-cost-optimizer
cd claude-cost-optimizer
```

<details>
<summary><b>Budget hooks: dollar caps, cache warnings, shorter build output</b></summary>

See one work first. This counts a pretend tool call against a limit of two:

```bash
echo '{"session_id":"demo","tool_name":"Bash"}' | BUDGET_TOOL_LIMIT=2 bash hooks/budget-tracker.sh
```

```text
{"systemMessage": "[Budget] Tool call 1 of 2 -- 1 remaining before limit."}
```

To use them, put your path into [`hooks/settings-example.json`](hooks/settings-example.json) and merge its `hooks` block into `~/.claude/settings.json`.

| Hook | What it does |
|------|--------------|
| `budget-tracker.sh` | Counts tool calls and warns near the limit. With `BUDGET_SESSION_USD`, `BUDGET_DAY_USD` or `BUDGET_TURN_USD` set, claude-rate prices the transcript and the hook asks before the next tool call once a cap is reached |
| `cache-guard.sh` | Shows what a `/model` switch or a stale resume costs in cache re-writes before you pay it |
| `cost-logger.sh` (not in the example settings), `session-summary.sh` | Log an estimate per tool call, and a summary when the session ends |
| `output-trim.sh` (opt-in) | Trims long output of green build and test runs before Claude reads it |
| `handoff-loader.sh` (opt-in) | Loads the notes `/handoff` wrote, once, after `/clear` |

Every option: [hooks/README.md](hooks/README.md)

</details>

<details>
<summary><b>Token Estimator: what one file costs</b></summary>

It counts with [tiktoken](https://github.com/openai/tiktoken), so the result is an estimate, not Claude's own count.

```bash
pip install tiktoken
python tools/token-estimator/estimate.py CLAUDE.md
python tools/token-estimator/estimate.py CLAUDE.md --per-turn 50
```

More: [tools/token-estimator](tools/token-estimator/)

</details>

<details>
<summary><b>MCP Cost Server: ask for a price in the middle of a session</b></summary>

```bash
pnpm --dir tools/mcp-cost-server install
pnpm --dir tools/mcp-cost-server run build
claude mcp add --scope user cost-estimator -- node /path/to/claude-cost-optimizer/tools/mcp-cost-server/dist/index.js
```

It is not on npm yet, so it runs from the clone. Its tools: [tools/mcp-cost-server](tools/mcp-cost-server/)

</details>

<details>
<summary><b>GitHub Action: grade every pull request</b></summary>

```yaml
- uses: actions/checkout@v7
- uses: Sagargupta16/claude-cost-optimizer/tools/actions/claude-cost-audit@main
  with:
    max-context-tokens: 8000   # fail when the always-loaded instructions pass this; 0 turns it off
```

It writes the grade into the job summary. Inputs and outputs: [action.yml](tools/actions/claude-cost-audit/action.yml)

</details>

<details>
<summary><b>VS Code Extension: tokens and cost in the status bar</b></summary>

It is not on the Marketplace yet. Build it and install the file:

```bash
cd tools/vscode-extension
npm install
npm run compile
npx @vscode/vsce package
code --install-extension claude-cost-estimator-0.1.0.vsix
```

More: [tools/vscode-extension](tools/vscode-extension/)

</details>

<details>
<summary><b>/optimize: let Claude audit the project it is in</b></summary>

Run this in your project. No clone needed.

```bash
mkdir -p .claude/commands
curl -sSL -o .claude/commands/optimize.md https://raw.githubusercontent.com/Sagargupta16/claude-cost-optimizer/main/tools/optimize-command/optimize.md
```

Then type `/optimize` in Claude Code. More: [tools/optimize-command](tools/optimize-command/)

</details>

<details>
<summary><b>Badge Generator and Usage Analyzer: the older two</b></summary>

The [Badge Generator](tools/badge-generator/) grades four categories instead of the seven of claude-rate and prints a shields.io badge:

```bash
python tools/badge-generator/generate.py .
```

The [Usage Analyzer](tools/usage-analyzer/) is retired. It read the older transcript layout and found no sessions in current Claude Code transcripts, which nest usage under `message`; it now prints a pointer to `claude-rate --usage --by session` and exits 1.

</details>

[Full tools documentation](tools/README.md)

---

## Quick Start (5 Minutes, No Skill Needed)

Five changes that need no skill and no tool. The third column is what has been published about each one, which is mostly nothing.

| # | Strategy | Published figure | Guide |
|---|----------|:-------:|-------|
| 1 | **Keep CLAUDE.md under 200 lines** -- it loads in full every session; Anthropic's guidance is that longer files "consume more context and reduce adherence". Move workflow-specific instructions into skills or path-scoped `.claude/rules/` | None | [Context Optimization](guides/02-context-optimization.md) |
| 2 | **Use Haiku for simple tasks** (`--model haiku`) -- Haiku 5.5 is $0.10/$0.50 up to 100K prompt tokens, $0.50/$2.50 above: 40x cheaper per token than Opus 5.6 below 100K, 8x above | 1/40 of Opus 5.6 per moved task (per token) | [Model Selection](guides/03-model-selection.md) |
| 3 | **Use Plan Mode before coding** (Shift+Tab) -- prevents wasted iterative cycles | None | [Workflow Patterns](guides/04-workflow-patterns.md) |
| 4 | **Add `Read(...)` deny rules** to `permissions.deny` in `.claude/settings.json` -- keep Claude's file tools out of node_modules, dist, lock files (the [permissions docs](https://code.claude.com/docs/en/permissions) say a `.claudeignore` file has no effect) | None | [Context Optimization](guides/02-context-optimization.md) |
| 5 | **Delegate to subagents** -- isolate expensive searches from main context | None for Claude Code; [cookbook](https://platform.claude.com/cookbook/cost-optimization-cost-optimization) subagent pattern: 78% cheaper on one agent loop | [Workflow Patterns](guides/04-workflow-patterns.md) |

Full walkthrough: **[Getting Started in 5 Minutes](guides/00-getting-started.md)**

---

## Before vs After

Worked example: a 30-turn session on Opus 5.6 ($4/$20 per 1M; 5-minute cache writes $5, cache reads $0.20), one 2,000-token file read, about 1,500 tokens of new conversation and 500 output tokens per turn. It is billed the way Claude Code caches a conversation ([prompt caching docs](https://code.claude.com/docs/en/prompt-caching)): turn 1 writes the whole prompt to the cache, and every later turn reads the previous request back and writes only the new exchange. The figures are arithmetic from the posted rates (the same model as the [calculator](https://sagargupta.online/claude-cost-optimizer/calculator/)), not a metered bill. The MCP share assumes tool search is off (full schemas up front); with the default tool search on, the "before" prefix is smaller to start with:

```
BEFORE (no optimization):                 AFTER (5 minutes of setup):
  CLAUDE.md:        6,200 chars             CLAUDE.md:        2,800 chars
  Read deny rules:  none                    Read deny rules:  12 patterns
  MCP servers:      6 active                MCP servers:      2 active
  Prefix:           ~15,000 tokens          Prefix:           ~5,500 tokens
  Session cost:     $0.82                   Session cost:     $0.72
  Monthly (3x/day): $54.31                  Monthly (3x/day): $47.54

  Savings: $6.77/month (12%)
```

The setup cleanup saves 12%, not more, because the prefix is a cache read on 29 of the 30 turns. Output is the bigger share: 500 tokens a turn is $0.30 of the $0.8229 (36%), so halving output saves $0.15 a session, more than the whole cleanup. Without caching the same session would cost $4.95, and the cleanup would save 23%. The Read deny rules are not in these figures: what they save depends on which files your sessions would otherwise read.

---

## How Far Can You Actually Go?

Short answer: **there is no published typical figure for a whole Claude Code workload.** Each lever below is measured or priced by Anthropic, and each applies only to its own slice of spend. Anthropic has published two stacked measurements, both on earlier models. In its [cookbook agent](https://platform.claude.com/cookbook/cost-optimization-cost-optimization), moving from Opus 5 at high effort to Sonnet 5 at medium with explicit cache breakpoints cut cost per task 13x ($0.2906 to $0.0223) at the same 10/10 pass rate. In its [cost guide](https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence), a search over effort and model on tau2-bench retail went from Opus 5 at default effort ($0.142 a task, 76.0% passed) to Sonnet 5 at `low` ($0.055, 74.3%), 61% cheaper within a 2-point pass-rate band (read 2026-11-01).

<details>
<summary><b>The evidence, lever by lever</b></summary>

| Lever | Published savings | Applies to | Source |
|-------|:-----------------:|------------|--------|
| **Prompt caching** | **up to 90%** cost (**95%** on Opus and Sonnet 5.6 and 5.5, **97.5%** on Fable 5.2 and Fable 5.1), 85% latency; cost cut by a factor of 4.8 to 7.2 on a research agent and by 83% to 86% on a small triage agent (cost guide, read 2026-11-01) | cached input only (0.1x input price; 0.05x on Opus and Sonnet 5.6 and 5.5; 0.025x on Fable 5.2 / Mythos 5.2 / Fable 5.1 / Mythos 5.1) | [Anthropic: Prompt caching](https://claude.com/resources/articles/prompt-caching), [pricing docs](https://platform.claude.com/docs/en/about-claude/pricing), [cost and intelligence guide](https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence) |
| **Batch API** | flat **50%** off input **and** output, stacks with caching | any async (24h) work | [Anthropic: Message Batches API](https://claude.com/resources/articles/message-batches-api), [batch docs](https://platform.claude.com/docs/en/build-with-claude/batch-processing) |
| **Model routing** | **up to 97.5%** per token (Opus 5.6->Haiku 5.5 is 40x at <=100K prompt tokens, 8x above; legacy Haiku 4.5 was 4x); measured per correct answer on GPQA Diamond, Haiku 5.5 cost about 1/20 of Opus 5.5 and about 1/10 of Sonnet 5.5, at 85% accuracy vs 91% for each (read 2026-11-01); RouteLLM reports cost cuts of over 85% on MT Bench, 45% on MMLU and 35% on GSM8K against GPT-4 only, at 95% of GPT-4 quality; its controller routes on the last message only ([routellm/controller.py:108-110](https://github.com/lm-sys/RouteLLM/blob/main/routellm/controller.py#L108-L110)) and its paper assumes short single-turn prompts when costing (read 2026-11-03), so none of the three figures comes from a multi-turn tool session like Claude Code's | tasks a cheaper model handles well | [cost and intelligence guide](https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence), [LMSYS RouteLLM post](https://www.lmsys.org/blog/2024-07-01-routellm/) (2024-07-01, the source of the 85% / 45% / 35% figures; the [RouteLLM paper, arXiv 2406.18665](https://arxiv.org/pdf/2406.18665), says costs fall "by over 2 times in certain cases") |
| **Context management** | **84%** fewer tokens in a 100-turn eval | long agentic sessions | [Anthropic: Context management](https://claude.com/resources/articles/context-management) |
| **Subscription vs API** | **about 95%** for one heavy user (n=1): over $15,000 of API-equivalent usage for about $800 of Max subscription (author's tracker, post dated 2026-02-23; computed: 1 - 800 / 15,000 = 94.7%). Plans are now Pro $20, Max $100 and Ultra $200 (formerly Max 20x) a month, flat. The monthly API credits on Max ($100) and Ultra ($200) do not cover interactive Claude Code; they cover `claude -p` and the Agent SDK run with an API key from the linked Console org (read 2026-11-01) | power users vs pay-as-you-go | [ksred cost tracker](https://www.ksred.com/claude-code-pricing-guide-which-plan-actually-saves-you-money/) (n=1), [Claude pricing](https://claude.com/pricing), [monthly API credits](https://support.claude.com/en/articles/17154008-monthly-api-credits-for-max-ultra-and-team-plans) |

</details>

### The honest read

- **Each lever's number applies to its own slice.** Cache-read pricing applies to cached input only. The 40x routing ratio applies only to tasks Haiku 5.5 completes: Anthropic measured Haiku 5.5 at about 1/20 of Opus 5.5's cost per correct GPQA Diamond answer, at 85% accuracy vs 91% ([cost and intelligence guide](https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence), read 2026-11-01). The two stacked measurements are the [cookbook's](https://platform.claude.com/cookbook/cost-optimization-cost-optimization) 13x on one agent and the cost guide's 61% on tau2-bench retail, both on earlier models.
- **The stacked total has no source.** Each lever above is individually sourced; the combined figure is not, and this repo holds no controlled multi-lever measurement. For a number that applies to your workload, run [claude-rate](#rate-your-setup) on your own repo and price only the levers you can apply.
- **The cost-mode skill has not been benchmarked.** It trims visible output and suggests model routing. Its effect on cost is the output cut times the output share of your spend: in the token mix of Anthropic's own [/usage example](https://code.claude.com/docs/en/costs), priced at Opus 5.6 rates, output is 19% of the bill, so a 40% output cut saves about 8% (computed: 0.40 x 19.3%). Thinking bills as output and brevity rules do not shrink it; `/effort` does. See [when cost-mode saves nothing](skills/cost-mode/README.md#when-cost-mode-saves-nothing).
- **Caching and batch are the firmest floors** (first-party Anthropic pricing; batch is a documented flat 50% that provably stacks with caching). Routing and subscription savings are the most workload-sensitive.

> Prices verified against the [pricing reference](#pricing-reference) below (2026-12-22). Cache hit = 0.1x base input on every model **except Fable 5.2, Mythos 5.2, Fable 5.1 and Mythos 5.1 (0.025x) and Opus 5.6, Opus 5.5, Sonnet 5.6 and Sonnet 5.5 (0.05x)**; Batch = 50% off both input and output.

---

## Guides

**See what you pay for**

| Guide | What You'll Learn |
|-------|-------------------|
| [01 - Understanding Costs](guides/01-understanding-costs.md) | How billing works, what costs the most, where money goes |
| [06 - Access Methods & Pricing](guides/06-access-methods-pricing.md) | Compare API vs Bedrock vs Google Cloud (Google managed, formerly Vertex AI) vs Claude Code pricing |
| [09 - Subscription Plan Value](guides/09-subscription-value.md) | Choose the right plan, maximize allowance, upgrade/downgrade signals |
| [05 - Team Budgeting](guides/05-team-budgeting.md) | Per-developer budgets, cost tracking, ROI calculation |

**Pay less now**

| Guide | What You'll Learn |
|-------|-------------------|
| [00 - Getting Started](guides/00-getting-started.md) | The essential setup in 5 minutes |
| [02 - Context Optimization](guides/02-context-optimization.md) | Reduce input tokens: CLAUDE.md, Read deny rules, file reads |
| [03 - Model Selection](guides/03-model-selection.md) | When to use Opus vs Sonnet vs Haiku (with decision tree) |
| [04 - Workflow Patterns](guides/04-workflow-patterns.md) | Plan mode, subagents, commands, batch operations |

**Go deeper**

| Guide | What You'll Learn |
|-------|-------------------|
| [08 - Prompt Caching Deep Dive](guides/08-prompt-caching.md) | Cache mechanics, TTL economics, maximizing hit rates, ROI math |
| [07 - MCP & Agent Cost Impact](guides/07-mcp-agent-costs.md) | MCP server overhead, subagent costs, Agent SDK patterns |
| [10 - Three-Tier Task Routing](guides/10-task-routing.md) | Skip the LLM for Tier 0 tasks, route cheap tasks to Haiku, save Opus for complex work |
| [11 - Speed vs Cost](guides/11-speed-vs-cost.md) | Make Claude faster -- free latency levers first, Fast Mode economics last |

Also: [Visual Diagrams](guides/diagrams.md) (Mermaid flowcharts) | [One-Page Cheatsheet](cheatsheet.md)

---

## Templates

Files to copy and adapt:

**CLAUDE.md**: [Minimal](templates/CLAUDE.md/minimal.md) | [Standard](templates/CLAUDE.md/standard.md) | [Comprehensive](templates/CLAUDE.md/comprehensive.md) | [Monorepo](templates/CLAUDE.md/monorepo.md)

**By Stack**: [React+Vite](templates/CLAUDE.md/by-stack/react-vite.md) | [Next.js](templates/CLAUDE.md/by-stack/nextjs.md) | [FastAPI](templates/CLAUDE.md/by-stack/fastapi-python.md) | [MERN](templates/CLAUDE.md/by-stack/mern.md) | [Terraform](templates/CLAUDE.md/by-stack/terraform-aws.md) | [Go](templates/CLAUDE.md/by-stack/go.md) | [Rust](templates/CLAUDE.md/by-stack/rust.md) | [Django](templates/CLAUDE.md/by-stack/django.md) | [Rails](templates/CLAUDE.md/by-stack/rails.md) | [Spring Boot](templates/CLAUDE.md/by-stack/java-spring.md)

**Settings**: [Cost-Conscious](templates/settings/cost-conscious.json) | [Balanced](templates/settings/balanced.json) | [Performance-First](templates/settings/performance-first.json) | [Status line](templates/settings/statusline.json) (`claude-rate --statusline`) | [Team telemetry](templates/settings/telemetry-team.json) (OpenTelemetry export, managed settings only)

**Commands**: [/cost-check](templates/commands/cost-check.md) | [/budget-mode](templates/commands/budget-mode.md) | [/quick-fix](templates/commands/quick-fix.md) | [/handoff](templates/commands/handoff.md) | [/optimize](tools/optimize-command/optimize.md)

**Subagents**: [templates/agents/](templates/agents/) -- a read-only scout, a reviewer and an implementer, each with its model and tools pinned (an agent file with no `model:` runs on `CLAUDE_CODE_SUBAGENT_MODEL` if set, else your main model)

---

## Pricing Reference

Current models plus legacy Fable 5.1, Opus 5.5 and Sonnet 5.5, per 1M tokens, verified 2026-12-22 against Anthropic's [pricing page](https://platform.claude.com/docs/en/about-claude/pricing). Fable 5.2 (released 2026-11-09) is the most capable widely released model, at 2x Opus 5.6 (except the equal $0.20 cache read) and 20% below Fable 5.1 on every rate; Anthropic says to start with Opus 5.6 for most workloads ([models overview](https://platform.claude.com/docs/en/about-claude/models/overview), read 2026-12-22). Opus 5.6 and Sonnet 5.6 (released 2026-12-21) cost the same as Opus 5.5 and Sonnet 5.5 on every rate. Legacy snapshots, Batch and Fast Mode rates, subscriptions, the `sonnet`/`haiku` alias gotcha, migration notes from 5.5 to 5.6 and for Opus 5.5, Sonnet 5.5, Haiku 5.5 and Opus 5, and retired models are in **[docs/pricing-reference.md](docs/pricing-reference.md)**.

| Model | Input | Output | Cache hit | 5m cache write | Min cacheable prompt |
|-------|:-----:|:------:|:---------:|:--------------:|:--------------------:|
| **Fable 5.2** (highest capability) | $8.00 | $40.00 | $0.20 | $10.00 | 512 |
| Fable 5.1 (legacy) | $10.00 | $50.00 | $0.25 | $12.50 | 512 |
| **Opus 5.6** (recommended default) | $4.00 | $20.00 | $0.20 | $5.00 | 512 |
| Opus 5.5 (legacy) | $4.00 | $20.00 | $0.20 | $5.00 | 512 |
| **Sonnet 5.6** | $2.00 | $10.00 | $0.10 | $2.50 | 512 |
| Sonnet 5.5 (legacy) | $2.00 | $10.00 | $0.10 | $2.50 | 512 |
| **Haiku 5.5** (prompt <= 100K tokens) | $0.10 | $0.50 | $0.01 | $0.125 | 512 |
| Haiku 5.5 (prompt > 100K tokens, whole request) | $0.50 | $2.50 | $0.05 | $0.625 | 512 |

Batch is 50% off input and output and stacks with caching. A prompt under the minimum cacheable length is silently not cached.

---

## Benchmarks & Case Studies

- [Task Comparison](benchmarks/task-comparison.md) -- same task, optimized vs not
- [Model Comparison](benchmarks/model-comparison.md) -- Opus vs Sonnet vs Haiku
- [Context Size Impact](benchmarks/context-size-impact.md) -- how CLAUDE.md size affects cost
- [Community Leaderboard](benchmarks/leaderboard.md) -- crowdsourced cost-per-task data
- [Compact Flags](benchmarks/search-ladder.md) -- characters git prints with and without its compact flags, measured on this repo; not a session saving
- [Delegation Break-Even](benchmarks/delegation-breakeven.md) -- when reading in a subagent costs less than reading on the main thread, computed from the posted rates
- [Method](benchmarks/METHOD.md) -- the rules every measured number in this repo follows, written before any run
- [cost-mode eval harness](benchmarks/cost-mode-eval/README.md) -- the runner for the first measured cost-mode benchmark; built, not run, no results yet
- [Case Studies](case-studies/README.md) -- submission template and format; no stories published yet, contributions welcome

---

## How It Is Built

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/diagrams/toolkit-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="docs/diagrams/toolkit-light.svg">
  <img width="880" src="docs/diagrams/toolkit-light.svg" alt="How the toolkit fits together, in three rows. Top row, what the tools read: any public repo, your repo (CLAUDE.md and .claude/) and ~/.claude (settings, skills and transcripts). Middle row, where each tool runs. On GitHub: the Cost Audit Action, a composite action that a pull request in your repo runs and that can fail on a token budget for the always-loaded instructions, and the Repo Analyzer, Badge Checker and Cost Calculator on GitHub Pages; the Repo Analyzer reads any public repo through the GitHub REST API. On your machine: claude-rate, one stdlib Python file that reads your repo and, with --user --usage, ~/.claude, and that the hooks and the status line also run inside a session, and the VS Code extension, which reads your repo and is not on the Marketplace yet. In a Claude Code session: the hooks and status line (budget caps, cache guard, status line), the opt-in hooks (output trim and handoff loader), the MCP cost server over stdio and the cost-mode skill. Bottom row, what you get back: the Cost Audit Action, Repo Analyzer, Badge Checker and claude-rate give a grade from A+ to F with fixes and a shields.io badge; claude-rate, the Cost Calculator, the VS Code extension, the MCP cost server and the hooks and status line give a cost estimate; the cost-mode skill and the hooks give in-session nudges (model hints, budget and cache warnings); the opt-in hooks give a leaner context (trimmed build output and handoff notes).">
</picture>

The spec behind the picture is [`docs/diagrams/toolkit.yaml`](docs/diagrams/toolkit.yaml), rendered with [orrery](https://github.com/Sagargupta16/orrery).

One pricing reference feeds every surface: the skill, the web tools, the CLI graders, the MCP server and the VS Code extension. Each carries its own copy of the rates, because each has to run on its own (claude-rate streams into `python -I -` with no install). CI fails a pull request when any rate value in the six code copies disagrees with `rate.py`, when a file's verified-date stamp disagrees with the canonical one, or when a file still calls a passed retirement date upcoming. Each implementation of the cost math has a test suite pinned to the [worked example](#before-vs-after) above. Once a week, and on demand, the [pricing-drift workflow](.github/workflows/pricing-drift.yml) runs `scripts/check-live-pricing.py` against Anthropic's live pricing page and opens or updates one "Live pricing drift" issue when the page and `rate.py` differ.

<details>
<summary><b>How it is built and shipped</b></summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/diagrams/build-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="docs/diagrams/build-light.svg">
  <img width="880" src="docs/diagrams/build-light.svg" alt="How it is built and shipped. docs/pricing-data.md is the pricing source of truth, and its sync checklist lists every file to update by hand when a rate changes: the cost-mode skill, which carries its rates as prose in SKILL.md, and the code copies of the rates, which are claude-rate (rate.py, the canonical copy), the MCP cost server (TypeScript over stdio), the hooks (cost-logger.sh), the token estimator (estimate.py, rates and tokenizer factor), the VS Code extension (not on the Marketplace) and the web tools (site/src/utils/pricing.ts). Each reaches users its own way: claude-rate as a raw file from the main branch of the GitHub repo, streamed into python -; the MCP cost server, the VS Code extension, the token estimator and the hooks from a clone of the repo (the server built with pnpm, the extension packaged as a VSIX, the estimator run as a script, the hooks wired into settings.json); the web tools on GitHub Pages, deployed by deploy-site.yml on every push to main; and the skill through the Claude Code plugin in .claude-plugin/, the Codex plugin in .agents/plugins/, whose copy of the skill in plugins/ is also kept by hand, and npx skills add for Cursor, Cline, Codex and other agents. On every pull request CI runs check-pricing-sync.py, which reads the stamps and retirement wording in every file and compares each stamp with the date in rate.py; check-links.py, which reads every relative link and heading anchor in the markdown; check-rate-values.py, which compares every rate value in the code copies with rate.py; and eval-output-filter.py, which replays the output-trim hook on captured runs. Once a week, not on pull requests, check-live-pricing.py (the pricing-drift.yml workflow) compares the rates in rate.py with the tables on Anthropic's pricing page and opens an issue when they differ.">
</picture>

The spec behind the picture is [`docs/diagrams/build.yaml`](docs/diagrams/build.yaml), rendered with [orrery](https://github.com/Sagargupta16/orrery).

</details>

<details>
<summary><b>Decisions, and why</b></summary>

| Decision | Why |
|----------|-----|
| **Web tools run entirely in the browser** | The Repo Analyzer calls the GitHub REST API directly, so there is no server to host and no token to store; repo data comes from `api.github.com` and the grade badge from `img.shields.io`. The cost is GitHub's unauthenticated rate limit. |
| **claude-rate is one stdlib Python file** | It streams into `python -I -` from `curl` or `irm` with no install step, and it can read what the web tool cannot: `settings.local.json`, lock files on disk, and your local Claude Code transcripts for real cache hit rate and spend. |
| **Session math is cache-aware** | Every estimator bills a turn the way Claude Code caches a conversation: turn 1 writes the whole prompt, every later turn reads the previous request and writes only the new exchange. The old flat-hit-rate model overstated a 30-turn Opus 5.5 session about 4.6x (see [CHANGELOG 1.16.0](CHANGELOG.md#1160---2026-10-11)). |
| **Every saving needs a source or a formula** | The repo's product is being a trustworthy pricing reference, so a claim without a link or a computed formula is treated as a bug, and `check-pricing-sync.py` turns the drift failures that shipped before into CI errors. |
| **Each tool route gets a real `index.html`** | GitHub Pages would otherwise answer `/calculator` with HTTP 404 behind the SPA fallback; `site/scripts/spa-404.mjs` writes one per route with its own canonical URL so search engines index each tool. |

</details>

<details>
<summary><b>Run it locally</b></summary>

```bash
# repo gates CI runs, from the repo root
python scripts/check-pricing-sync.py .
python scripts/check-rate-values.py .
python scripts/check-links.py .
python -m unittest discover -s tools/claude-rate/tests
python -m unittest discover -s scripts/tests
python scripts/eval-output-filter.py --strict
python tools/claude-rate/rate.py . --json

# after a change to a rate, the skill or the example above: draw the pictures again
python scripts/build_pictures.py
python scripts/render-terminal-demo.py

# web tools (Node 26, as in CI)
cd site
npm ci --legacy-peer-deps
npm test
npm run dev
```

</details>

---

## Skills Roadmap

cost-mode is the first skill. More are planned:

<details>
<summary><b>The five skills, one live and four planned</b></summary>

| Skill | Status | What It Does | Cost Impact |
|-------|:------:|-------------|:-----------:|
| **cost-mode** | Live | Concise responses, model routing suggestions, session awareness | Not benchmarked ([Anthropic](https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence): asking for shorter answers cut output tokens 39%, cost 13%, read 2026-11-01) |
| **deny-rules-gen** | Planned | Generates `permissions.deny` `Read(...)` rules for your project's tech stack. Detection exists already: `claude-rate --fix` (0.4.0 or later) prints the Read deny block detected for the project; the skill is not built | No published figure |
| **context-compress** | Planned | Rewrites your CLAUDE.md to be shorter while keeping all essential info | About 5% of a 30-turn session for 500 to 150 lines (computed with this repo's cache-aware calculator at 10 tokens per line: $0.7851 to $0.7473 on Opus 5.6), plus adherence |
| **cache-optimizer** | Planned | Detects cache-busting patterns and suggests fixes to maximize prompt cache hits. Detection exists already: `claude-rate --usage` (0.4.0 or later) lists the cache breaks in your transcripts with their cause and cost, and `--fix` the fix per cause; the skill is not built | [Anthropic](https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence): one cache-busting 25-token prefix made a run 7.2x dearer ($4.24 vs $0.59) |
| **budget-guard** | Planned | Per-session and per-day spending limits with warnings before you blow past them. The caps exist already as an opt-in hook: [`hooks/budget-tracker.sh`](hooks/budget-tracker.sh) with `BUDGET_SESSION_USD`, `BUDGET_DAY_USD` and `BUDGET_TURN_USD` warns as spend nears a cap and asks before the next tool call once it is reached, priced at list price by claude-rate; the skill is not built | Prevents overspend |

</details>

Want to build one? Skills are just `SKILL.md` files -- see [CONTRIBUTING.md](CONTRIBUTING.md) and the [skills/cost-mode/](skills/cost-mode/) directory for the pattern.

---

## Community

- **[GitHub Discussions](https://github.com/Sagargupta16/claude-cost-optimizer/discussions)** -- ask questions, share strategies
- **[Contributing](CONTRIBUTING.md)** -- from starring the repo to building new skills
- **[Issue Templates](https://github.com/Sagargupta16/claude-cost-optimizer/issues/new/choose)** -- tips, benchmarks, case studies

### Complementary Projects

<details>
<summary><b>12 other tools, with what each one claimed on 2026-11-03</b></summary>

A snapshot: stars, descriptions and claims as read on 2026-11-03 (`gh api repos/<owner>/<repo>`). These projects change often. The savings column is each project's **own claim** and the method it names, not something this repo has measured; `--` means the project publishes no savings figure. Telemetry notes are from each project's own docs.

| Project | Stars | What It Does | Savings (project's own claim and method) |
|---------|:-----:|-------------|-------|
| [caveman](https://github.com/JuliusBrussee/caveman) | 117.0k | caveman 4.0: brevity voice skill plus input compression (Read less), per-ask model and effort routing (Auto) and reusable scripts (Blocks); its CLI sends usage telemetry by default | Its GitHub description claims "cuts 65% of tokens"; its own [honest-numbers page](https://github.com/JuliusBrussee/caveman/blob/HEAD/docs/HONEST-NUMBERS.md) says earlier releases applied a fixed 65% ratio without a committed reviewed result, measures /caveman at 3% and /ultracave at 35% fewer output tokens than an "Answer concisely." control (median, ten questions, Opus 5.5, one run), and lists the cut against verbose replies as "Not published" |
| [claude-mem](https://github.com/thedotmack/claude-mem) | 111.1k | Persistent compressed context across sessions, for Claude Code and several other agents; anonymous usage analytics on by default (opt out with `npx claude-mem telemetry disable` or `DO_NOT_TRACK`) | Its Smart Explore benchmark: 17.8x fewer tokens than the Explore agent for cross-file discovery (five queries on its own `src/`, Opus 4.6, counting the Explore agent's `total_tokens` against its own tools' self-reported output) |
| [rtk](https://github.com/rtk-ai/rtk) | 85.4k | CLI proxy that compresses common dev-command output before Claude reads it | Claims "60-90%" on common dev commands (GitHub description; its README says "up to 90% smaller"), and adds this "is not the same as cutting your bill by the same amount" |
| [headroom](https://github.com/headroomlabs-ai/headroom) | 78.7k | Local proxy, library and MCP server that compresses tool output, logs and JSON before the model sees it; an anonymous beacon is on by default (`HEADROOM_BEACON=off` or `DO_NOT_TRACK=1`) | Its GitHub description claims 20% fewer tokens for coding agents; its seeded, offline proof table shows 41% fewer tokens (178,024 to 104,261) over four scenarios built from MCP output formats; the results file names a tiktoken counter |
| [codebase-memory-mcp](https://github.com/DeusData/codebase-memory-mcp) | 48.0k | Indexes a repo into a local code graph served as MCP tools | Its [preprint](https://arxiv.org/abs/2603.27277) reports 10x fewer tokens and 2.1x fewer tool calls than file-by-file exploration across 31 repositories, at 83% answer quality against 92% for the file-exploration agent |
| [claude-code-router](https://github.com/musistudio/claude-code-router) | 38.0k | Local control plane that routes Claude Code and other agent CLIs across models | -- |
| [context-mode](https://github.com/mksglu/context-mode) | 33.3k | MCP server and hooks that run analysis in a subprocess so only printed results reach the context, and index large output for search; Elastic License 2.0 (source-available) | Its [BENCHMARK.md](https://github.com/mksglu/context-mode/blob/227230d889adf648b8d231bab33bcf4d86b65326/BENCHMARK.md): 96% less (376 KB raw to 16.5 KB in context) over 21 scenarios on committed fixtures, measured in bytes of single tool outputs, not tokens or dollars. That file is gone from its main branch; its newer [results](https://github.com/mksglu/context-mode/blob/main/bench/RESULTS.md) say v2 cuts the bytes the model reads when the output is large and does not yet cut session tokens (read 2026-12-31) |
| [ccusage](https://github.com/ccusage/ccusage) | 19.3k | `npx ccusage` usage and cost reports from your local logs | -- |
| [ccstatusline](https://github.com/sirmalloc/ccstatusline) | 13.5k | Customizable Claude Code status line with cost, context and prompt-cache widgets | -- |
| [Claude-Code-Usage-Monitor](https://github.com/Maciek-roboblog/Claude-Code-Usage-Monitor) | 8.8k | Real-time usage monitor with predictions | -- |
| [claude-code-hooks](https://github.com/karanb192/claude-code-hooks) | 572 | Hook marketplace, mostly safety guards, plus a cold-cache cost guard and status line (cache-tax) and native-setting presets | -- |
| [claudetop](https://github.com/liorwn/claudetop) | 212 | htop-style cost and cache monitor | -- |

</details>

This repo's own live views are `claude-rate --statusline` (cache time left, the list-price re-cache if it goes cold, context fill and 5-hour/7-day pace in Claude Code's status line) and `claude-rate --burn` (a terminal view), both in claude-rate 0.4.0 or later; see [tools/claude-rate/](tools/claude-rate/).

---

## FAQ

<details>
<summary>How much does Claude Code actually cost?</summary>

With Pro ($20/mo, or $200/yr with annual billing: $16.67/mo, 17% off; computed: 200 / 12 and 1 - 200 / 240), Max ($100/mo, 5x Pro usage) or Ultra ($200/mo, formerly Max 20x; 10x Pro usage a week and no 5-hour limit for verified accounts), you get included usage ([Claude pricing](https://claude.com/pricing), [Ultra plan](https://support.claude.com/en/articles/17728952-what-is-the-ultra-plan), read 2026-11-01). Past the limits, usage credits (formerly extra usage) bill at API rates, and [usage bundles](https://support.claude.com/en/articles/14246112-buy-usage-bundles) prepay them at a discount: $45 for $50 of usage, $200 for $250, $700 for $1,000 (read 2026-11-01). For enterprise deployments, Anthropic's own average is about **$13 per developer per active day** and **$150-250 per developer per month**, with 90% of users under $30 per active day ([Claude Code costs docs](https://code.claude.com/docs/en/costs)); run `/usage` in Claude Code to see your own session cost. Claude Console and Enterprise organizations can pull token usage and cost by model, workspace, API key or user from the [Usage and Cost Analytics API](https://platform.claude.com/docs/en/manage-claude/usage-cost-analytics-api) (beta since 2026-10-29; the older Usage and Cost API is now legacy). Opus 5, 4.8, 4.7, and 4.6 at $5/$25 are 3x cheaper per token than Opus 4.1 ($15/$75), and Opus 5.6 at $4/$20 is cheaper still -- but the tokenizer introduced with Opus 4.7 (shared by Opus 5.6) produces about 30% more tokens for the same text ([Anthropic's pricing page](https://platform.claude.com/docs/en/about-claude/pricing)), so per task the gap for the $5/$25 models is about 2.3x (computed: 3 / 1.3).
</details>

<details>
<summary>Does this apply to the Claude API too?</summary>

Context optimization, model selection, and prompt engineering apply to both. The skill and commands are Claude Code-specific.
</details>

<details>
<summary>Will optimization reduce output quality?</summary>

It depends on what you change. Keeping lock files, old instructions and long build output out of the context removes text Claude did not need, and Anthropic says longer CLAUDE.md files ["reduce adherence"](https://code.claude.com/docs/en/memory). A cheaper model can do worse: on GPQA Diamond, Haiku 5.5 got 85% right and Opus 5.5 91% ([Anthropic](https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence), read 2026-11-01). cost-mode has not been benchmarked. Try a change on your own work before you keep it.
</details>

<details>
<summary>What's the biggest single change I can make?</summary>

Switch routine work to Haiku 5.5 (`/model haiku`, or `model: haiku` on subagents): each task you move costs 1/40 of Opus 5.6 per token while prompts stay under 100K tokens ([Anthropic pricing](https://platform.claude.com/docs/en/about-claude/pricing)). What that is worth depends on your share of routine work: if it were 30% of your Opus 5.6 spend, 29% of the bill (computed: 0.30 x 0.975), as long as Haiku finishes those tasks. Then [install cost-mode](#install) for shorter answers.
</details>

---

## Star History

If this repo is useful to you, a star helps others find it.

<a href="https://www.star-history.com/?repos=Sagargupta16%2Fclaude-cost-optimizer&type=timeline&legend=bottom-right">
 <picture>
   <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=Sagargupta16/claude-cost-optimizer&type=timeline&theme=dark&legend=bottom-right" />
   <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=Sagargupta16/claude-cost-optimizer&type=timeline&legend=bottom-right" />
   <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=Sagargupta16/claude-cost-optimizer&type=timeline&legend=bottom-right" />
 </picture>
</a>

---

## More AI Developer Tools

My other tools for Claude Code and coding agents:

| Project | Description |
|---------|-------------|
| [farrier](https://github.com/Sagargupta16/farrier) | Claude Code plugin that repairs a setup that has grown: trims and corrects CLAUDE.md, rules, skills and memory notes on copies, tests old against new with your own prompts, and can undo it |
| [agent-recipes](https://github.com/Sagargupta16/agent-recipes) | Copy-paste recipes for AI coding agents (Claude Code, Codex, Grok Build, Copilot): task prompts as skills, subagents, hooks and MCP configs |
| [claude-skills](https://github.com/Sagargupta16/claude-skills) | Custom Claude Code plugin marketplace with dev-workflow, FARM stack, and more |
| [ai-git-hooks](https://github.com/Sagargupta16/ai-git-hooks) | AI-powered git hooks - auto-review diffs, generate commit messages, security scanning |
| [mcp-toolkit](https://github.com/Sagargupta16/mcp-toolkit) | TypeScript middleware for MCP servers (beta) - auth, caching, rate limiting |

---

## License

[MIT](LICENSE) - use these strategies, templates, and tools however you want.
