# Changelog

## [1.21.0] - 2026-12-22

Claude Opus 5.6 and Claude Sonnet 5.6 are added. Both launched on 2026-12-21 at the same rates as their 5.5 versions, so 5.5 becomes legacy with no price change. The weekly pricing-drift job flagged the launch in [#80](https://github.com/Sagargupta16/claude-cost-optimizer/issues/80), and this release clears it. Every fact was read from a live Anthropic page on 2026-12-22.

### Added
- **Claude Opus 5.6** (`claude-opus-5-6`, Bedrock `global.anthropic.claude-opus-5-6`, released 2026-12-21, earliest retirement 2027-12-21) in the pricing tables, guides, tools and the web calculator.
  - **$4/$20 per 1M**, the same as Opus 5.5 on every rate: cache read $0.20 (0.05x), 5m write $5, 1h write $8, Batch $2/$10. 1M context, 128K output, min cacheable prompt 512.
  - Requires 30-day data retention unless the organization is eligible for zero data retention. Opus 5.5 has no such requirement.
  - Microsoft Foundry: hosted on Anthropic only.
  - **Fast Mode ($8/$40) on Claude Models on Google Cloud only.** It is not generally available on the Claude API.
- **Claude Sonnet 5.6** (`claude-sonnet-5-6`, Bedrock `global.anthropic.claude-sonnet-5-6`, released 2026-12-21, earliest retirement 2027-12-21).
  - **$2/$10 per 1M**, the same as Sonnet 5.5 on every rate: cache read $0.10 (0.05x), 5m write $2.50, 1h write $4, Batch $1/$5.
  - Default effort is `medium` (Sonnet 5.5's was `high`).
  - Thinking can't be turned off: `between_tools`, which Sonnet 5.5 accepts, returns 400.
  - In Anthropic's testing it pulls more tools into context and cost around 10% more than Sonnet 5.5 at default levels in Claude Code.
- **Both models:** thinking is always on, no 300K batch output, and editing earlier turns returns a 400 by default. Claude Code needs v2.1.354 or later.
- **Legacy keys for 5.5:** `opus-5.5` and `sonnet-5.5` in the MCP server, VS Code extension and usage-analyzer, `opus_5_5` and `sonnet_5_5` in token-estimator.
- **cost-mode eval harness** accepts `--model opus-5-6` and `--model sonnet-5-6`. The default stays `opus-5-5`, the first run set declared in `benchmarks/METHOD.md`.

### Changed
- **Bare `opus` and `sonnet` keys now mean 5.6** in token-estimator, the MCP server, the VS Code extension, usage-analyzer and `hooks/cost-logger.sh`.
- **Claude Code aliases:** from v2.1.354, `opus` and `sonnet` resolve to 5.6 on the Anthropic API, Claude Platform on AWS, Bedrock, Google Cloud and Foundry. This ends the earlier warning that `sonnet` meant Sonnet 4.5 on Bedrock, Google Cloud and Foundry; some Bedrock regions, Mantle and the Claude apps gateway can still give an older model, and a saved `opus` alias with fast mode on stays on Opus 5.5. `haiku` is unchanged.
- **Saved picks:** saved Opus 5.5 and Sonnet 5.5 picks move to 5.6, while model IDs written in settings stay. Effort and the auto-compact window saved for 5.5 do not carry over.
- **Opus 5.5 and Sonnet 5.5 are legacy** (still Active, not deprecated). claude-rate's migration suggestions point to 5.6, and `claude-rate --usage` now counts 5.5 spend as legacy.
- **Agentic `max_tokens` guidance** in the cost-mode skill is 128,000 for Opus 5.6 (was 64,000), per Anthropic's Opus 5.6 prompting guide.
- **Claude Code's default auto-compact window** on current 1M-window models is near 400K since v2.1.334 (rolling out; compaction runs at about 367K), not about 967K. `/autocompact 1M` restores about 967K. The guides, cheatsheet, cost-mode skill and grader messages now say so. The graders' auto-compact signal is unchanged and still counts any window under 1,000,000.
- **claude-rate `--usage`** still bills Opus 4.8 Fast Mode requests recorded before its removal at 2x, and from Claude Code v2.1.347 no longer counts an effort change on Bedrock or Google Cloud model IDs as a cache break.
- claude-rate 0.4.2; the pricing verified date is 2026-12-22.

### Lifecycle
- Opus 4.5 is deprecated (2026-11-23) and retires on the Claude API on 2027-01-22.
- Sonnet 4.5 was retired on the Claude API on 2026-11-30. It is still on Bedrock, deprecated.
- Opus 4.8 Fast Mode was removed on 2026-11-30. Opus 4.8 itself stays Active.
- Sonnet 4.6 left Claude Code's model list on Pro, Max and Ultra on 2026-12-17; `--model claude-sonnet-4-6` still works.

### Security
- `hooks/cost-logger.sh` and the routing hook example in `guides/10-task-routing.md` run Python in isolated mode (`-I`). If you copied either one, copy it again.
- The no-install commands for claude-rate are now `... | python3 -I - .` and `... | python -I - .`. Without `-I`, Python imports from the current folder first, so a repo with its own `argparse.py` or `json.py` ran that file when you graded it. Use the new form, also where you saved the old one.
- On Windows, a `git.exe`, `py.exe` or `claude-rate.bat` in the folder being graded could run instead of the installed program. `rate.py`, the npm shim, `hooks/budget-tracker.sh` and `hooks/session-summary.sh` no longer look there. If you copied either hook or `rate.py`, copy it again. `rate.py` also no longer starts a program that the graded project's own git config names (`core.fsmonitor`, or `remote.<name>.uploadpack` when an object is missing).
- GitHub Actions in the workflows and in `tools/actions/claude-cost-audit` are pinned to commit SHAs.

## [1.20.0] - 2026-11-10

Claude Fable 5.2 is added. It launched on 2026-11-09 as the most capable widely released model, and it costs less than the Fable model it replaces. Mythos 5.2 comes with it, and Fable 5.1 and Mythos 5.1 become legacy. The weekly pricing-drift job caught the launch by itself: it opened [#73](https://github.com/Sagargupta16/claude-cost-optimizer/issues/73) on 2026-11-09, and this release clears it. Every fact was read from a live Anthropic page on 2026-11-10.

### Added
- **Claude Fable 5.2** (`claude-fable-5-2`, Bedrock `anthropic.claude-fable-5-2`, released 2026-11-09, earliest retirement 2027-11-09) in every pricing table, guide, tool and the web calculator.
  - **$8/$40 per 1M**: 20% below Fable 5.1's $10/$50 on every rate (computed: 1 - 8/10), and 2x Opus 5.5 (Fable 5.1 was 2.5x).
  - Cache read $0.20 (0.025x, the same multiplier as Fable 5.1 and the same dollars as Opus 5.5's read). 5m write $10, 1h write $16, Batch $4/$20, min cacheable prompt 512, 1M context, 128K output.
  - **First Fable model with Fast Mode**: $16/$80 (2x), no beta header. Available on the Claude API, both Google Cloud offerings (Google sets the price on the Google-managed one) and Microsoft Foundry hosted on Anthropic as `claude-fable-5-2-fast`. Computed Fast Mode cache rates: read $0.40, 5m write $20, 1h write $32.
- **Claude Mythos 5.2** (`claude-mythos-5-2`): Fable 5.2's prices and capabilities for verified organizations. claude-rate prices it through `_PRICE_ALIASES`.
- **Guide 03: a "Migrating to Fable 5.2" section** with the four breaking changes vs Fable 5.1:
  - The prefix check now applies on every account.
  - Only Fable 5.2 and Mythos 5.2 read Fable 5.2 thinking blocks.
  - `computer_20251124` returns 400 except on Bedrock.
  - An advisor-tool executor on Fable 5.2 needs a Fable 5.2 or Mythos 5.2 advisor.
- **Guide 03: the two cost habits Anthropic reports for Fable 5.2:**
  - It keeps thinking at `medium` and above even when the prompt asks it not to, so lower the effort for easy turns.
  - It delegates readily to subagents, which "can account for a large part of what a session costs".
- **Claude Code facts for Fable 5.2:**
  - The `fable` alias resolves to Fable 5.2 from v2.1.321.
  - Saved `claude-fable-5-1` picks move to `fable` on Pro and Max.
  - Its Claude Code default effort is `medium` (the API default is `high`).
  - Effort changes keep the cache on Fable 5.1 and later.
  - `ultrathink` raises a Fable 5.2 turn to `xhigh`.
  - `/fast` works on Fable 5.2 from v2.1.321.
- **Fable 5.2 on subscription plans:**
  - It is included the same way as Fable 5.1 (up to half the weekly limit on Max, Ultra and Team Premium; usage credits on Pro and Team Standard).
  - Pro and Team Standard get Fable included through 2026-11-16 as a launch offer.
  - Max, Ultra and Team Premium get one to three Fable limit resets by subscription length, expiring 2027-03-08.

### Changed
- **Fable 5.1 and Mythos 5.1 are legacy** (still Active, not deprecated, earliest retirement 2027-09-01). claude-rate's `_legacy_fixes` now suggests Fable 5.2 for Fable 5.1 and Fable 5 spend, and the calculator's Fable migration tip points to Fable 5.2.
- **The 0.025x cache-read group** is Fable 5.2, Mythos 5.2, Fable 5.1 and Mythos 5.1, so the "`input * 0.1` is wrong" note now covers six models.
- **Fast Mode lists** name Fable 5.2 and Mythos 5.2 beside Opus 5.5, Opus 5 and Opus 4.8. Every "Fast Mode is Opus only" line is fixed.
- **The `fable` key** in token-estimator, the MCP server, the VS Code extension, usage-analyzer and `hooks/cost-logger.sh` now means Fable 5.2. Fable 5.1 keeps its own legacy key (`fable-5.1` or `fable_5_1`).
- claude-rate 0.4.1; the pricing verified date is 2026-11-10.

### Removed
- **Haiku 3.5's rate rows.** Anthropic's pricing, prompt-caching and models pages no longer list it (it was on the pricing page on 2026-11-03, gone by 2026-11-09). Following the "rows stay while any platform serves the model" rule in `docs/pricing-data.md`, it was removed from `rate.py`, usage-analyzer and `hooks/cost-logger.sh`. Its last posted rate ($0.80/$4) stays in the retired-models list.

### Fixed
- `scripts/check-live-pricing.py` looked up Fast Mode names in `MODELS` without resolving `_PRICE_ALIASES`. It would have reported every aliased Fast Mode model (Mythos 5.2 is the first) as missing.

## [1.19.0] - 2026-11-03

A comparison against the 104 most-starred Claude Code and LLM cost, token and usage tools on GitHub (from 897 search hits; each read from its own README and source through `gh api`, never installed or run). 95 were relevant. Their ideas were merged into 30 proposals, each checked twice: once against this repo's rules and once against the cited source file. What they did better is now in this repo, rebuilt from the ideas (no code copied) and held to the same rule as before: every number is a first-party fact with a read date, a project's own labelled claim, or computed with its formula shown. Credits are at the end.

### Added
- **claude-rate 0.4.0 `--usage` shows where the money went.** New blocks, each with its formula printed and full detail in `--json` under `usage.facts`:
  - Spend by token class (cache read, 5m and 1h writes, output, fresh input) and what caching saved per model (`by_class`, `caching_net`).
  - Main thread vs subagents, split by agent type from each subagent's `agent-<id>.meta.json`, and the top 5 sessions with a `claude --resume` hint (`by_agent_type`, `top_sessions`).
  - A cache-break ledger: every rebuild of a cached prefix with its cause (the API's own `cache_miss_reason` first, then compaction, model switch, Fast Mode toggle, idle gap past the TTL, effort change where it breaks the cache, Claude Code version, else unknown) and its extra list-price dollars (`cache_breaks`).
  - A 1-hour cache TTL what-if for the main thread and for subagents separately, with a do / not yet / skip verdict. Break-even rebuild share = (1h write - 5m write) / (1h write - cache read), 38.5% on Opus 5.5 (computed: (8 - 5) / (8 - 0.20)); a negative net is shown as negative (`ttl_what_if`).
  - Compactions by trigger, the Haiku 5.5 over-100K premium paid, rate-limit and billing errors by week, every unpriced model id with its count, an output-share ceiling, the startup floor (first main-thread request per session), dollars per active hour and a month-end projection.
  - A hypothetical cost-mode break-even, printed only when its SKILL.md is installed.
- **`--by project,branch,session,day,week,version,skill,mcp,plugin,agent`**: list-price spend per view. Worktrees count toward their repo, subagents roll into the session that started them, and tag views say "requests Claude Code tagged with X" with coverage and an unattributed row. Every view sums to the total.
- **`--what-if MODEL[,MODEL]`** with `--scope all|main|subagents`: reprices your recorded tokens on other models (tokenizer scaling, the Haiku 5.5 tier on the scaled prompt, a context-window guard), labelled modeled and quality not tested. **`--budget USD`** (crossing date), **`--plan pro|max|ultra`** (30-day list price over the plan price, with the shared-pool caveat), **`--history DIR`** (an opt-in, aggregates-only snapshot with neutral deltas) and **`--burn [MINUTES]`** with `--watch SECONDS` (a live view).
- **`--tools`** (opt-in, with `--usage`): which tool results fill context, priced at a cache-aware carry cost (an upper bound), identical re-reads before and after compaction, a `bashOutputMaxChars` what-if, failures by class with a fix each, repeated failing calls and empty searches. It reads tool inputs and results locally and prints aggregates only.
- **`--statusline`**: two status rows from Claude Code's statusLine JSON (context fill, 5h and 7d windows with pace and run-out time, cache countdown, and the net list price of a cold re-cache). Snippet: `templates/settings/statusline.json`.
- **`--transcript PATH [--state FILE]`** prices one session plus its subagents, and **`--max-context-tokens N`** exits 1 when the always-loaded instructions estimate is over N (also a `max-context-tokens` input on the Cost Audit Action).
- **Dollar caps for interactive sessions.** `hooks/budget-tracker.sh` takes opt-in `BUDGET_SESSION_USD`, `BUDGET_DAY_USD`, `BUDGET_TURN_USD` and `BUDGET_SESSION_USD_WARN`: warnings at 70/80/90%, an ask at 100% and every +25%, and deny from 120% with `BUDGET_HARD_DENY=1`, priced from the transcript at list price.
- **New opt-in hooks.** `hooks/cache-guard.sh` prices a mid-task `/model` switch or a stale resume before it re-writes the cache (systemMessage only, never blocks). `hooks/handoff-loader.sh` with `templates/commands/handoff.md` keeps task notes across `/clear` (git-ignored file only, loaded once). `hooks/output-trim.sh` shortens green build, install and test output (PostToolUse on Bash, never-worse guard, full output saved to a file), checked by `scripts/eval-output-filter.py --strict` against captured fixtures in CI.
- **Subagent templates** (`templates/agents/`: scout on Haiku 5.5 read-only, reviewer and implementer on Sonnet 5.5) and claude-rate findings for agents with no model, `model: haiku` on Bedrock, Google Cloud or Foundry, and legacy model ids.
- **Calculator session events**: idle breaks (count and length), a 5-minute or 1-hour cache TTL, `/compact` at a chosen turn, an editable base prompt with its own row, and what-ifs for a tool-output cut and brevity rules (the cost-mode SKILL.md, 3,771 tokens measured 2026-11-03). Totals at the defaults are unchanged ($0.7419 a session, $48.97 a month). On phones the new controls fold into groups.
- **A weekly pricing drift alarm.** `scripts/check-live-pricing.py` compares every rate in `rate.py` and the Fast Mode table with Anthropic's pricing page (0 drift across 113 values on 2026-11-03), and `.github/workflows/pricing-drift.yml` opens or updates one "Live pricing drift" issue when they differ.
- **A measurement method and the first cost-mode benchmark harness, not yet run.** `benchmarks/METHOD.md` fixes the rules before any run (a terse "Answer concisely." control, a noise arm, n declared up front, cost per passed task, losing arms published). `benchmarks/cost-mode-eval/` runs 6 arms x 8 cases x 5 reps per model and refuses to start without `--yes`, `--max-cost-usd` and a pinned CLI version. No results yet, so cost-mode stays "not benchmarked".
- **Docs**: a search ladder and compact command flags (measured on this repo, `benchmarks/search-ladder.md`), Claude Code's native output and compaction caps, "See Cost Live", "Diagnose a Miss", "Hand Off, Then /clear", "Blocked by a Limit Right Now", "Pace Your Limits", an OpenTelemetry recipe and how to reconcile estimates with the bill, `ENABLE_TOOL_SEARCH` values, code search and retrieval servers with each project's own claims, a delegation fit test and break-even table (`benchmarks/delegation-breakeven.md`), and a thinking-effort column in cost-mode's routing table.

### Changed
- **`--usage` totals change.** Records are now windowed by their own timestamp (a file modified today can hold weeks-old records), each message id is counted once at its final usage snapshot (the first snapshot undercounts output), and sessions are distinct session ids instead of transcript files. A footer says when transcripts on disk start inside the window.
- **Model ids are matched whole** (family, version, region prefix, date and Bedrock suffixes) instead of by substring, so an unknown release such as `claude-opus-5-6` is listed as unpriced instead of priced at Opus 5 rates. Opus 4.1 (still on Bedrock and Google Cloud) and Haiku 3.5 (still on Google Cloud) have price rows, and `docs/pricing-data.md` states the rule.
- **`--fix` builds the `permissions.deny` block from the project** (.env, root lock files, gitignored generated folders with nothing tracked under them, tracked generated globs) instead of a fixed list that could block edits to a committed `dist/`.
- **Three more cost controls count in every grader** (claude-rate, badge generator, Cost Audit Action, Repo Analyzer, Badge Checker): an auto-compact window under 1,000,000, `MAX_MCP_OUTPUT_TOKENS` under 25000, and `CLAUDE_CODE_SUBAGENT_MODEL` with `CLAUDE_CODE_SUBAGENT_MODEL_FORCE=1`. New findings with no score change: stale paths and repeated lines in always-loaded instruction files, hook hygiene (handlers that never run, missing or relative scripts, `claude -p` in a hook, blocking hooks on Windows without Git Bash), the dead `CLAUDE_CODE_MAX_SUBAGENTS_PER_SESSION` key, and Haiku 5.5's 100K price line.
- **`--user`** applies the skill-listing cap (`skillListingBudgetFraction` x the pinned model's window), `skillOverrides` and `skillListingMaxDescChars`, counts subagent descriptions, and prints startup tokens.
- **token-estimator** scales the cl100k count by each model's tokenizer overhead (1.3 on the 4.7+ tokenizer) and shows both counts; `check-rate-values.py` checks that copy against `rate.py`.
- **cost-mode**: a thinking-effort column from Anthropic's per-level table, security audits on their own row, a read-by-intent search ladder (unmeasured habits), compact command flags, an Explanatory/Learning output-style rule, and publishable prose kept normal. `skills/cost-mode/README.md` gains "When cost-mode saves nothing", and the caveman figures follow its own honest-numbers page.
- **The README's Complementary Projects table** lists 12 tools with stars read 2026-11-03 and each claim's method; **benchmarks** now say where each number comes from and drop "measured" and "ranges" wording.
- **tools/usage-analyzer is retired.** It read a transcript layout Claude Code no longer writes and found no sessions; it now points to `claude-rate --usage --by session`.

### Fixed
- **The 30-day `--usage` spend counted records older than 30 days** whenever their file was touched recently, and undercounted output.
- **On Windows the session summary never saw the tool-call count**: the counter and the summary used different temp folders. Both use `%TEMP%\claude-budget` now.
- The MCP finding and a site pricing note still said a custom `ANTHROPIC_BASE_URL` turns tool search off (it has been on there since v2.1.304); the no-hooks fix showed an invalid hooks block; the summary hook was named on `Stop`; `output_share` skipped the Fast Mode 2x.

### Credits (ideas only, paraphrased; licenses read 2026-11-03)
JuliusBrussee/caveman (Apache-2.0), thedotmack/claude-mem (Apache-2.0), rtk-ai/rtk (Apache-2.0), headroomlabs-ai/headroom (Apache-2.0), mksglu/context-mode, ccusage/ccusage (MIT), sirmalloc/ccstatusline (MIT), Maciek-roboblog/Claude-Code-Usage-Monitor (MIT), Piebald-AI/splitrail (MIT), Abinesh-L/claude-crusts (MIT), foyzulkarim/claude-lens (MIT), lambdalisue/cclens (MIT), thomaschill/unclog (MIT), karanb192/claude-code-hooks (MIT), parcadei/Continuous-Claude-v3 (MIT), JayPokale/Chisle (MIT), Green-PT/honey-for-devs (MIT), yamadashy/repomix (MIT), TrNgTien/vfs (MIT), oratelecom/tokenwar (MIT), Northwood-Systems/millwright (Apache-2.0), houtini-ai/houtini-lm (Apache-2.0), tzachbon/claude-model-router-hook (MIT), langfuse/langfuse, lm-sys/RouteLLM (Apache-2.0), anthropics/claude-cookbooks (MIT).

## [1.18.0] - 2026-11-01

A line-by-line freshness pass against Anthropic's live pages. No API rate changed and no model was released since 2026-10-07, but plan names, a Google Cloud product name, Fast Mode status and many measured figures did, and three repo hooks and five graders had bugs the docs now expose. Every stamp moves to verified 2026-11-01.

### Changed
- **Plan names.** Max 5x is now **Max** ($100) and Max 20x is now **Ultra** ($200, 10x Pro usage a week, no 5-hour limit for verified accounts; [claude.com/pricing](https://claude.com/pricing)). Every guide, table and template uses the new names; Ultra is never described as 20x Pro. Team Standard and Premium seats (1.25x and 6.25x Pro), the new Enterprise seat ($20 plus usage at API rates), usage credits (formerly extra usage) and prepaid usage bundles are documented. Monthly API credits cover `claude -p` and the Agent SDK with a Console API key, not interactive Claude Code.
- **Google Cloud naming.** Anthropic's docs call the Google-operated offering Claude Models on Google Cloud (Google managed), formerly Vertex AI, and a new Claude Models on Google Cloud (Anthropic managed) launched 2026-10-22. Guide 06 gets a section for it.
- **Fast Mode.** Opus 5.5 is out of research preview (2026-10-15, no beta header) on the Claude API, Google Cloud (Anthropic managed) and Foundry on Azure; Opus 5 and 4.8 stay in research preview; **Opus 4.8 Fast Mode is removed on 2026-11-30**. Fast and standard speed keep separate caches. The calculator labels each model's status.
- **Cost guide figures** (Anthropic rewrote [the page](https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence)): caching is now a factor of 4.8 to 7.2 on a research agent and 83% to 86% on a triage agent (was 2.7x to 5.3x); the coding-loop "median 88.5%, upper quartile 93.4%" is gone (agent loops: 84.2% median, 91.7% upper quartile); 5-minute vs 1-hour cache is about 19% on Sonnet 5.5; shorter answers cut cost 13% (not 14%); Haiku 5.5 is about 1/20 of Opus 5.5 per correct GPQA answer (not per question); Fable 5.1's effort results on DeepResearch Bench II are restated; the cookbook is no longer the only stacked measurement.
- **Claude Code facts**: the effort-change cache exemption now covers Opus 5.5, Sonnet 5.5, Haiku 5.5 and Fable 5.1 (not on Bedrock, Agent Platform or gateways); on-demand CLAUDE.md files are capped per file since v2.1.309; tool search is on by default behind a custom `ANTHROPIC_BASE_URL`; Claude Code's default effort for Sonnet 5.5 is `medium`; TodoWrite is off by default on current models; Glob and Grep run through Bash on macOS and Linux; the "background usage under $0.04 per session" figure is gone from the costs page and removed here.
- **New developments documented**: idle compaction, the resume warning, `CLAUDE_CODE_SUBAGENT_EFFORT`, `maxEffortLevel`, `ultrathink` at `xhigh`, `/usage` fixes, fork subagents, pooled gateway budgets, the Usage and Cost Analytics API, API version `2026-10-21` (sampling parameters return 400 on every model), 128 MB requests and OpenTelemetry export.
- **Links** repointed where Anthropic moved pages (models overview, Opus 5 migration guide, the claude.com blog and anthropic.com engineering posts, the Vertex page) and the project site URL moved to sagargupta.online. Community tool star counts read 2026-11-01.
- **claude-rate 0.3.0** and every other grader (badge generator, CI audit action, web analyzer, badge checker): `alwaysThinkingEnabled: false` no longer counts as a cost control (it has no effect on the always-thinking 5.5 and Fable models); `maxEffortLevel` and `fastModePerSessionOptIn: true` now do. The `.claudeignore` finding cites the permissions page, which now says the file has no effect.

### Fixed
- **The session-summary hook ran on `Stop`**, which fires after every response, and deleted the budget tracker's counter, so the tool-call budget never counted past one turn. It now runs on `SessionEnd`.
- **Hook warnings were never shown**: the scripts printed `message` and `result`, which are not hook output fields. They now print `systemMessage`.
- **`cost-logger.sh` logged every call as "unknown"**: it read `HOOK_TOOL_NAME`, which Claude Code does not set. It now reads `tool_name` and `session_id` from stdin and keeps one log per session instead of per day.
- Tool token overheads in the pricing data: text editor +974 tokens on Claude 4.7 and later (+745 earlier), not +700; bash +325 on every Claude 4.7+ model.
- Guide 05's usage-analyzer examples used flags the tool does not have.

## [1.17.2] - 2026-10-24

### Changed
- **Redrew the toolkit map with orrery 0.12.0's 64 px icons.** The old layout put all nine tools in one row, 1317 px wide, so the README showed it at two thirds size: the new icons would have come out at 43 px and the labels at 8.7 px. The three places a tool runs are now columns side by side (GitHub as a 2x2 grid, your machine and the Claude Code session stacked), which brings it to 809 px wide, shown at full size with 13 px labels. Every node, edge and `evidence:` path is unchanged, and `orrery verify` still finds all 15.

## [1.17.1] - 2026-10-21

### Added
- **A toolkit map at the top of the README's How It Is Built section.** The section's Mermaid diagram shows how the pricing reference feeds each surface (it stays as it was), but nothing showed what each tool reads, where it runs and what it gives back. The new figure shows the three inputs (your repo, `~/.claude`, any public repo), the nine tools grouped by where they run (GitHub, your machine, a Claude Code session) and the three things you get back (a grade and badge, a cost estimate, in-session nudges). It is drawn with [orrery](https://github.com/Sagargupta16/orrery) from [`docs/diagrams/toolkit.yaml`](docs/diagrams/toolkit.yaml) as light and dark SVGs that follow the reader's theme, and each of its 15 nodes carries an `evidence:` path to the file and line it comes from, which `orrery verify` checks.

## [1.17.0] - 2026-10-18

The cost math is the product, and until now nothing tested it. Each implementation now has a suite pinned to values worked out by hand, CI compares every code copy of the rates instead of only their date stamps, the two standalone tools are packaged for their registries, and the README shows the tools instead of a 143-line pricing section.

### Added
- **Golden-value tests for the cost math in all three implementations.** `site/src/utils/*.test.ts` (vitest, 27 tests, `npm test`) pin `pricing.ts` and `calculator.ts` to the README's Before vs After ($0.8229 and $0.7203 a session, $4.95 uncached, 12% and 23% savings), the calculator default ($0.7419 a session, $48.97 a month) and the Haiku 5.5 boundary (100,000 tokens bills $0.10, 100,001 bills $0.50, and the turn-62 warning lands on the first high-tier turn). `tools/claude-rate/tests/` (stdlib unittest, 13 tests) covers per-request billing with every token class, the boundary and Fast Mode, and the session estimate against a closed form. `tools/mcp-cost-server/test/` (node:test, 5 tests) starts the built server over stdio with the MCP SDK client: a 30-turn Opus 5.5 `session_estimate` returns $0.6771. CI runs all three.
- **`scripts/check-rate-values.py`: CI now checks the rate values, not just the dates.** `check-pricing-sync.py` compared verified-date stamps, so a typo in one copy of a rate passed. The new check reads the six code copies (`pricing.ts`, the MCP server, the VS Code extension, the token estimator, the usage analyzer and the cost-logger hook's `case` branches) and compares 344 values against `rate.py`'s `MODELS`, cache floors against `pricing.ts`, and models `rate.py` lacks across the copies. Every model key is mapped explicitly, so a new model without a mapping fails instead of being skipped. Mutating one value in each file makes it fail.
- **claude-rate is packaged for PyPI** (`tools/claude-rate/pyproject.toml`: the wheel ships `rate.py` as the `claude_rate` module with a `claude-rate` console script, so `uvx claude-rate .` works once published), and **the MCP cost server for npm and the MCP Registry** (`@sagargupta16/mcp-cost-server` with a `mcp-cost-server` bin, `mcpName` and a `server.json` that validates against the 2025-12-11 schema). Nothing is published yet.
- **`.github/workflows/release-tools.yml`** publishes on a `claude-rate-v*` or `mcp-cost-server-v*` tag with OIDC trusted publishing on PyPI and npm and `mcp-publisher login github-oidc`, and refuses to run when the tag and the tool's version strings disagree (for the server that includes the version it reports in `src/index.ts`). It skips npm when the version is already there and passes `skip-existing` to PyPI, so the tag for the hand-published first version still works and a failed run can be re-run. CI also builds the claude-rate wheel and runs its console script on every PR. One-time registry setup is in `tools/README.md` under Releasing.
- **A social preview image.** `twitter:card` was `summary_large_image` with no image declared, so shared links rendered bare. `site/public/og-image.png` (1200x630) is now set as `og:image` and `twitter:image` on every route, and CI fails the build if it is missing.
- **README screenshots** of a live Repo Analyzer run on this repo, the calculator and the home page at desktop and phone widths, all from `scripts/capture-screenshots.py` (Playwright against a local build), which also renders the preview image.

### Changed
- **The pricing reference moved to [docs/pricing-reference.md](docs/pricing-reference.md).** The README keeps a five-row table of current models; the full table, Batch and Fast Mode notes, the alias gotcha, the four migration guides and the retired-model tables moved unchanged. The README went from 52,793 to 31,607 bytes.

### Fixed
- **The README said output was 37% of the worked example's session.** That came from the rounded figures ($0.30 of $0.82); from the unrounded $0.8229 it is 36%. The new tests caught it.
- **`TOKENS_PER_CLAUDE_MD_LINE` in `rate.py` still read 7** under a comment saying it mirrors `pricing.ts`, which moved to 10 in 1.16.0. Nothing reads the constant, so no output changes.

## [1.16.2] - 2026-10-18

### Fixed
- **Every tool page told search engines it was a copy of the home page.** `site/scripts/spa-404.mjs` copied `index.html` byte for byte into `calculator/`, `badge/` and `analyzer/`, so all three shipped `<link rel="canonical" href=".../claude-cost-optimizer/">`, the opposite of what writing a real `index.html` per route was for. Each route copy now carries its own canonical and `og:url`, and the CI route check fails a PR whose route page does not declare its own URL.
- **The canonical and `og:url` pointed at a redirect.** Both named `sagargupta16.github.io/claude-cost-optimizer/`, which answers 301 to `sagargupta.online/claude-cost-optimizer/`, the repo's homepage. They now name the final URL.
- **`tools/README.md` said the web tools were "not yet live"**; all three return 200 on the deployed site. The section now links each one.
- **The MCP cost server docs said `npm install`**, but its lockfile is `pnpm-lock.yaml` and the patched transitive pins (`hono`, `@hono/node-server`, `ip-address`, `fast-uri`) live in `pnpm-workspace.yaml`, which npm does not read. The tool and tools READMEs now say pnpm and why.
- **`tools/claude-rate/package-lock.json` still said 0.1.0** after `package.json` moved to 0.2.0.

### Added
- **TypeScript tools build in CI.** Neither the MCP cost server nor the VS Code extension was compiled by any workflow, so a type error or a breaking SDK bump in either could merge green. A `ts-tools` job now builds both on every PR.
- **README: a live-site line under the headline, and a "How It Is Built" section** with a Mermaid diagram of how the pricing reference feeds the skill, web tools, CLI graders, MCP server and extension, the design decisions behind each, and the commands to run the site and the CI gates locally.

### Changed
- Site dependencies to the latest minor releases: React and React DOM 19.3.1, React Router 7.18.4, Vite 8.3.4, `@vitejs/plugin-react` 6.1.2, React type packages 19.3.0. MCP cost server: `@modelcontextprotocol/sdk` 1.32.1. `npm audit` and `pnpm audit` report 0 vulnerabilities.

## [1.16.1] - 2026-10-14

### Fixed
- **The repo's own hooks failed on every tool call once Claude left the repo root.** `.claude/settings.json` ran `bash hooks/budget-tracker.sh`, `bash hooks/cost-logger.sh` and `bash hooks/session-summary.sh` with bare relative paths, and a hook runs in the session's current directory. Across the 12 local sessions in this repo between 2026-09-14 and 2026-10-11, 2,452 hook runs ended in `bash: hooks/budget-tracker.sh: No such file or directory` (or the cost-logger equivalent), so the budget hook enforced nothing while the session sat in a subfolder. All three now run as `bash "$CLAUDE_PROJECT_DIR"/hooks/...`, which Claude Code sets to the project root for every hook. The same fix is applied to the snippet in guide 10 and the header comment in `cost-logger.sh` (whose example was also not valid hook syntax), and `hooks/README.md` now says why a bare relative path breaks.

## [1.16.0] - 2026-10-11

Three things land together. Every cost estimator in the repo now bills a turn the way Claude Code actually caches a conversation, which cuts the modelled 30-turn Opus 5.5 session from $3.44 to $0.74. Every vague savings range ("30-90%", "30-60% typical", "up to 35%") is replaced with a sourced or computed number: the claim regex goes from 257 hits to 54, and each remaining hit carries its source. And the site is rebuilt around animated charts and SVG explainers, with `claude-rate` gaining `--user` and `--usage` so anyone can grade their whole setup and their real usage locally.

### Added
- **`claude-rate --user`** grades `~/.claude` (or `$CLAUDE_CONFIG_DIR`): always-loaded instructions (`CLAUDE.md` plus `rules/` files without `paths:`), the skill listing (descriptions are in context every turn unless `disable-model-invocation: true`; the fix points at `/skill-doctor`), user and local MCP servers from `~/.claude.json`, cost controls in user settings (a top-level `effortLevel` is not counted: Opus 5.5 and later ignore it), and user-level `Read(...)` deny rules. It reads counts and setting names, never values.
- **`claude-rate --usage [DAYS]`** reads local transcripts (`~/.claude/projects/**/*.jsonl`, 30 days by default), dedupes the per-content-block records by message id, prices each request the way Anthropic bills it (5-minute and 1-hour writes, the Haiku 5.5 tier, Fast Mode at 2x), and grades cache hit rate (50), context size (30) and model mix (20), with list-price spend per model and migration and routing fixes. claude-rate is now 0.2.0, and the docs and the analyzer page lead with a no-install one-liner for every shell: `irm .../rate.py | python - .` in PowerShell, `curl -sSL .../rate.py | python3 - .` elsewhere (the `install.sh | sh` form failed in PowerShell, which has no `sh`).
- **Animated SVG explainers** in `site/public/anim/`: how one Claude Code turn is billed (`token-flow.svg`), the three cache-read multipliers (`cache-multipliers.svg`) and the price ladder (`model-ladder.svg`), plus an animated README header (`docs/assets/readme-header.svg`).
- **Calculator:** a headline figure, a what-if chart that halves one input at a time, ranked recommendation cards, and a per-turn chart split into cache reads, cache writes and output, with a caption that names turn 1's cache write.
- **Repo analyzer:** the report is rebuilt into a grade hero, category breakdown, CLAUDE.md, cost, detail, recommendation and badge panels.
- **Home:** a price ladder and cache-read chart computed from `pricing.ts`, and a "Before and After, in Dollars" chart of Anthropic's published runs (cookbook agent $0.2906 to $0.0223 per task; a cache-busting 25-token prefix $4.24 to $0.59 per run; memo to one-line answers $1.40 to $0.49; Opus 5.5 low-then-retry $0.29 to $0.17). Mobile nav menu, skip link, scroll-to-top on navigation.
- **New sourced facts** across the guides, cheatsheet and skill, each with its link: caching cut agent-loop cost 2.7x to 5.3x on Anthropic's benchmarks; coding agent loops read a median 88.5% of input from cache; Haiku 5.5 answered GPQA questions at about 1/20 of Opus 5.5's cost (85% vs 91%); MCP tool search measurements; the built-in Explore subagent runs on the main model; `/skill-doctor` and the 1,536-character skill-listing cap; and the Opus 5.5 effort and retry runs.

### Changed
- **Cache-aware session billing everywhere** (site calculator, repo analyzer, `claude-rate`, MCP cost server). Claude Code's [prompt caching docs](https://code.claude.com/docs/en/prompt-caching) say "the prefix is the entire previous request and only the latest exchange is new". The old model billed history at the full input rate every turn and applied a flat 70% hit rate to the prefix only, overstating a 30-turn Opus 5.5 session about 4.6x. Now turn 1 writes the whole prompt at the 5-minute write rate (1.25x), every later turn reads the previous request and writes only the new part, and a prompt under the model's minimum cacheable length pays full input. `pricing.ts` exports `turnInputCost()`; `TOKEN_ESTIMATES.cacheHitRate` and `CACHE_HIT_RATE` are gone.
- **Headline:** "Cache reads at 5% of input, Haiku 5.5 at 1/40 of Opus 5.5" replaces "Save 30-90%" on the site, in the meta tags, the README and the plugin and marketplace descriptions. The cost-mode skill's own effect is labelled "not measured", with Anthropic's closest measurement beside it (shorter answers: 39% fewer output tokens, 14% lower cost).
- **CLAUDE.md is modelled at 10 tokens per line, not 7** (calculator, analyzer inputs, MCP `session_estimate`): this repo's 15 CLAUDE.md files measure 20,161 cl100k tokens over 2,048 lines, 9.8 per line counting blank lines. The 30-turn Opus 5.5 default moves from $0.7387 to $0.7419, and every doc figure built on the per-line value is re-derived.
- **Tokenizer overhead is 1.3 for every Claude 4.7+ tokenizer model** (the Opus rows were 1.35), matching the pricing page's "approximately 30% more tokens"; every "up to 35%" and "20-35%" becomes "about 30%".
- **The README's Before vs After is re-derived:** cutting the prefix from 15,000 to 5,500 tokens saves 12% ($0.82 to $0.72 per session), not 61%, because the prefix is a cache read on 29 of 30 turns.
- **Effort and retry figures are Opus 5.5's:** low with failures re-run at high gave about 97% at $0.17 per task vs 95.3% at $0.29 all at high; medium costs about 70% of high for about 2.5 points; a 16,384 `max_tokens` cap ended about a quarter of Opus 5.5's attempts and 43% of Fable 5.1's.

### Fixed
- **"Opus 5.5 is the first Opus release to lower the rate" was false:** Opus 4.5 cut $15/$75 to $5/$25 on 2025-11-24. 1.13.0 repeated it; it now reads "20% below Opus 5's $5/$25" everywhere.
- **Sonnet 4.6 was listed as a new-tokenizer model**; it uses the previous tokenizer.
- **The Home "Token Reduction by Task" chart had no source** anywhere in the repo; it is replaced by the published-runs chart. The before/after sample's token counts are now real cl100k counts (72 and 13, not 69 and 14).
- **"7 CLI tools"** on the site is 8; the `claude-rate` README no longer says the web analyzer is not live.
- **Claude Code's auto-compact default is about 967K tokens** (configurable 100K to 1M with `/autocompact`), not the "~10,000 tokens" the cheatsheet and guide 04 gave; `/compact` keeps a summary plus re-reads of up to 5 recent files, not "the 4 most recent messages".
- **Guide 06's "$300 for a 10M token job"** was 10M input plus 10M output at legacy Opus 5 rates; on Opus 5.5 that job is $240, or $120 on Batch. The regional-premium tables now state their input/output split. Bedrock's no-approval quota is now 5M input and 500K output TPM, and Google Cloud single-region endpoints serve only Sonnet 4.6 and earlier.
- **The README worked example, the context-size benchmark and guides 01, 04, 05, 08 and 10** were built on the uncached model; every figure is re-derived with its formula shown (for example, splitting a 30-turn Sonnet 4.6 session into three saves 12%, not 70%).
- **Calculator tier warning was one turn late** when the prompt hit the 100K line exactly.
- **SonarCloud and ruff findings on main**: shell `[[ ]]` and default cases in the hooks, a shared `copyWithFeedback` clipboard helper, extracted analyzer and usage-analyzer helpers (output byte-identical on fixtures), `node:` imports and awaited promises in the VS Code extension, and the ruff import, SIM103 and UP032 hits. After the merge, the last two (a trailing-slash regex in `parseRepoUrl`, now a loop with the same result on every input tried, and a repeated `subscriptions.push` in the extension) took main from 45 open SonarCloud issues to 0.

## [1.15.0] - 2026-10-09

Claude Haiku 5.5 is added, and it is the first Claude model whose price depends on how long the prompt is, so every tool's cost math now picks a tier per request. Five other changes Anthropic shipped since 1.14.0 are folded in. Every fact was read from a live Anthropic page on 2026-10-09.

### Added
- **Claude Haiku 5.5** (`claude-haiku-5-5`, Bedrock `anthropic.claude-haiku-5-5`, released 2026-10-07, earliest retirement 2027-10-07) across every pricing table, guide, tool and the web calculator. **$0.10/$0.50 per 1M for prompts up to 100,000 tokens, $0.50/$2.50 above** -- the prompt counts cache reads and writes, and a request over the line pays the higher rates on all of it, output included, so a 100,001-token prompt costs 5x a 100,000-token one per token. Cache reads are 0.1x of each tier ($0.01 / $0.05), Batch is half ($0.05/$0.25 or $0.25/$1.25). 1M context, 128K output, a 512-token cache floor (Haiku 4.5: 4,096), adaptive thinking with effort defaulting to `medium`, no Fast Mode. Per token in the low tier it is 10x below Haiku 4.5, 20x below Sonnet 5.5 and 40x below Opus 5.5; it uses the Claude 4.7+ tokenizer, so the same text is ~30% more tokens than on Haiku 4.5 (about 7.7x cheaper per task, not 10x). In every tool the `haiku` key now means Haiku 5.5, with an explicit legacy Haiku 4.5 key.
- **Tiered pricing in the tools.** `pricing.ts` gains a `longPrompt` tier and a `ratesForPrompt()` helper; the calculator and repo analyzer now cost each turn at its own tier (a 30-turn session at the default estimates stays under 100K, a long one crosses it). claude-rate, token-estimator, mcp-cost-server and the VS Code extension apply the same per-request rule; usage-analyzer prices each logged request by its own prompt, including cache reads and writes. For every flat-rate model the per-turn sums equal the old session totals exactly.
- **Calculator:** a "Migrate to Haiku 5.5" recommendation for Haiku 4.5 users, a warning naming the turn where a Haiku 5.5 session crosses 100K, and the 30% "simple tasks" share now delegates to Haiku 5.5.
- **Haiku 5.5's breaking changes vs Haiku 4.5:** `budget_tokens`, non-default sampling params and assistant prefill return 400, `computer_20250124` is rejected on the Claude API and Google Cloud, and editing earlier turns invalidates thinking blocks.
- **Max and Team plans now include monthly API credits** (2026-10-07): Max 5x $100, Max 20x $200, Team $20 per Standard and $100 per Premium seat, pooled and capped at $500. They do not cover Claude Code, apply to the Claude Console only, and do not roll over.
- **Claude Code `haiku` alias:** Haiku 5.5 only on the Anthropic API (v2.1.293+); Haiku 4.5 on Claude Platform on AWS, Bedrock, Google Cloud and Foundry. Added beside the `sonnet` alias gotcha, with `ANTHROPIC_DEFAULT_HAIKU_MODEL` as the pin.
- usage-analyzer gains a Haiku 3.5 row ($0.80/$4), so its version-first IDs no longer fall through to Haiku 5.5's rate.

### Changed
- **Sonnet 5.5's cache read was cut to $0.10 (0.05x) on 2026-10-07**, half Sonnet 5's $0.20. 1.14.0 called Sonnet 5.5 "identical to Sonnet 5, including caching"; that is no longer true, and every such line is fixed. The 0.05x cache group is now Opus 5.5 and Sonnet 5.5.
- **Sonnet 4.5 is deprecated** (2026-09-30); retirement is scheduled for 2026-11-30 on the Claude API, and the recommended replacement is Sonnet 5.5. Note that Claude Code's `sonnet` alias still resolves to Sonnet 4.5 on Bedrock, Google Cloud and Foundry.
- **Haiku 4.5 is legacy** (still Active, earliest retirement 2026-10-15).
- **Mythos 5.1** is now available through Anthropic's verification programs (such as the Cyber Verification Program) rather than described as Glasswing-only, and has its own model page.

## [1.14.0] - 2026-09-29

Claude Sonnet 5.5 is added and becomes the recommended Sonnet. It costs exactly what Sonnet 5 does, so no dollar figure in the repo moves; what changes is which model the advice points at, the cache floor, and five ways old Sonnet 5 code now fails. Every fact was read from a live Anthropic page on 2026-09-29.

### Added
- **Claude Sonnet 5.5** (`claude-sonnet-5-5`, Bedrock `anthropic.claude-sonnet-5-5`, released 2026-09-28, earliest retirement 2027-09-28) across every pricing table, guide, tool and the web calculator. **$2/$10 per 1M -- identical to Sonnet 5**, including cache writes ($2.50 / $4), cache reads ($0.20, the normal 0.1x) and Batch ($1/$5). Same tokenizer, so the same text gives the same token count. 1M context, 128K output (300K on Batch via beta), knowledge cutoff Jun 2026, on all five platforms. No Fast Mode. In every tool the `sonnet` key now means Sonnet 5.5, and legacy Sonnet 5 gets an explicit key (`sonnet-5`, or `sonnet_5` in token-estimator).
- **Where Sonnet 5.5 is cheaper than Sonnet 5 at the same price:** the minimum cacheable prompt halves to **512 tokens** (Sonnet 5: 1,024), so short system prompts that never cached now do; the tool-use system prompt is **286 tokens** (Sonnet 5: 354); and mid-conversation tool changes, mid-conversation system messages and per-message effort are supported, so tools and instructions can change without losing the prompt cache.
- **Its five breaking changes, documented where they cost money:** `thinking: {type: "disabled"}` returns 400 (the lowest setting is `between_tools`, no up-front thinking, and only at `high` effort or below); forced `tool_choice` returns 400; thinking blocks are tied to the model and conversation; `computer_20251124` is rejected on the Claude API and Google Cloud; the advisor tool rejects Opus 4.8, Opus 4.7 and Sonnet 5 as advisors. Effort levels are **recalibrated** (default `high`), so an effort setting tuned on Sonnet 5 does not carry over.
- **The Claude Code `sonnet` alias gotcha.** `sonnet` resolves to Sonnet 5.5 only on the Anthropic API (Claude Code v2.1.284+). On Bedrock, Google Cloud and Microsoft Foundry it resolves to **Sonnet 4.5** ($3/$15, 200K context), and on Claude Platform on AWS to Sonnet 4.6 ($3/$15) -- 1.5x the Sonnet 5.5 rate for the same habit. Documented in the guides, cheatsheet, README, `balanced.json` and the cost-mode skill, with `ANTHROPIC_DEFAULT_SONNET_MODEL` as the fix.
- **Calculator:** a "Migrate to Sonnet 5.5" recommendation for Sonnet 5 (same price, 512-token cache floor) and Sonnet 4.6 / 4.5 (33% cheaper).
- **cost-mode skill:** Sonnet 5.5 is the standard-work suggestion, plus a routing row for Sonnet 4.6 / 4.5 and the alias gotcha.

### Changed
- **Sonnet 5 is legacy.** Anthropic's models overview moved it to "Legacy models (still available)". It is still Active on the deprecations page, not deprecated, with an earliest retirement of 2027-06-30, and its $2/$10 price stays permanent.
- This repo's own `.claude/settings.json` pins `claude-sonnet-5-5`.

### Fixed
- **Two templates priced "Sonnet 5 standard rates" at $3/1M.** `templates/CLAUDE.md/minimal.md` said $0.16 and `monorepo.md` $0.15 for 53,400 and 50,100 input tokens; at $2/1M those are $0.11 and $0.10.

## [1.13.0] - 2026-09-28

Two things land together. Claude Opus 5.5 is added, and it is the first Opus release to cut the price. And a fact audit against Anthropic's live Claude Code docs found that several claims this repo was built on are not true -- two of them sat inside the grading rubric, so published grades change. Every fact below was re-read from a live Anthropic page on 2026-09-28.

### Added
- **Claude Opus 5.5** (`claude-opus-5-5`, released 2026-09-22, earliest retirement 2027-09-22) across every pricing table, guide, tool and the web calculator. **$4/$20 per 1M -- 20% below Opus 5's $5/$25.** Cache writes $5 (5m) / $8 (1h), cache reads **$0.20, which is 0.05x base input (95% off)**, Batch $2/$10, Fast Mode $8/$40 (2x its own base, so it undercuts the $10/$50 Fast rate of Opus 5 and 4.8). 1M context, 128K output (300K on Batch via beta), 512-token cache floor, knowledge cutoff Jun 2026. Bedrock `anthropic.claude-opus-5-5`; on all five platforms. Anthropic's models overview now tells people to start with it, so it is this repo's default Opus: the `opus` alias in every tool resolves to Opus 5.5, Opus 5 gets its own explicit key, and the calculator defaults to it.
- **Opus 5.5's four breaking changes, documented where they cost money:** thinking cannot be disabled (`thinking: {type: "disabled"}` and `budget_tokens` both 400), forced `tool_choice` (`any`/`tool`) returns 400, thinking blocks are tied to the model and conversation, and `computer_20251124` is rejected on the Claude API and Google Cloud. Also: default effort drops to `medium` (Opus 5 was `high`), and there is no Priority Tier. The cost consequence cuts both ways -- a request that omits effort now thinks less, but code that disabled thinking on Opus 5 now pays for thinking tokens it did not pay for before.
- **A third cache-read multiplier.** Cache hits are 0.1x everywhere except Fable 5.1 / Mythos 5.1 (0.025x) and now Opus 5.5 (0.05x). `site/src/utils/pricing.ts` exports `CACHE_HIT_MULTIPLIER_OPUS_5_5`, and every "the only exception is Fable 5.1" line is gone.
- **Cost levers from Anthropic's own measurements** (the [cost-and-intelligence guide](https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence) and the [cost-optimization cookbook](https://platform.claude.com/cookbook/cost-optimization-cost-optimization)), quoted as published runs: judge cost per completed task, run at `low` effort and re-run only failures (~93% pass at ~$0.70/task vs 91.7% at $1.39), keep `max_tokens` at 64,000 for agentic work (a 16,384 cap left 15% of Opus 5's coding attempts unsolved), and audit prompts after a migration (prompts written for Opus 4.8 cost 36% more per ticket on Opus 5).
- **Claude Code cost habits from its [costs](https://code.claude.com/docs/en/costs) and [prompt-caching](https://code.claude.com/docs/en/prompt-caching) pages**, in the cost-mode skill and the guides: `/clear` is free, `/compact` is cheap only while the cache is warm, `/rewind` returns to an already-cached prefix, pick model and effort at session start, `/usage` now shows a `Prompt cache (main)` hit line, hooks that trim test output before Claude reads it, and `model: haiku` subagents for simple delegated work.
- **Community tools, with live GitHub numbers and their own claims labelled as claims:** rtk, ccusage, claude-code-router and Claude-Code-Usage-Monitor join caveman, claude-mem and claudetop.

### Fixed -- facts that were wrong
- **`.claudeignore` is not a Claude Code feature.** It appears nowhere in Claude Code's documentation (the full 391-page [docs index](https://code.claude.com/docs/llms.txt) has zero mentions). The documented mechanism is `permissions.deny` with `Read(...)` rules in `.claude/settings.json`, which cover Claude's file tools and `cat`/`head`/`tail`/`sed`/`tee` in Bash. Every `.claudeignore` instruction (32 files) now points there, the "saves 5-15%" figure is dropped because no measurement exists for either mechanism, and the templates ship a Read-deny block.
- **CLAUDE.md is not truncated at 4,000 characters, and there is no 12,000-character total.** Claude Code loads CLAUDE.md in full; the [memory docs](https://code.claude.com/docs/en/memory) say to "target under 200 lines per CLAUDE.md file". The only real truncation is auto memory's `MEMORY.md` (first 200 lines or 25KB). The reason to keep CLAUDE.md small is token cost on every session plus adherence, and that is now what the docs say.
- **Editing CLAUDE.md mid-session keeps the prompt cache.** The edit also does not apply until `/clear`, `/compact` or a restart. The cache-breaker tables had it as a HIGH-severity invalidator.
- **Claude Code's cache TTL is one hour on a subscription**, for the main conversation within plan usage; five minutes on an API key, a cloud provider or usage credits, and always five minutes for subagents unless `subagentPromptCacheTtl` says otherwise. The guides said five minutes flat.
- **MCP tool search is on by default**, so a server adds its tool names and instructions, not full schemas, and connecting one does not break the cache. The "each MCP server adds ~1,500 tokens per turn" claim is removed; the calculator keeps 1,500 only as a labelled worst case for tool search off.
- **Sonnet 4.5, Haiku 4.5 and Opus 4.5 are Active, not deprecated.** Their dates are Anthropic's "not sooner than" commitments. Three lines said Sonnet 4.5 "retires 2026-09-29", which was wrong and would also have failed `check-pricing-sync.py` on every pull request from 2026-09-29 on.
- **`--max-budget-usd` and `--max-turns` work in print mode only** ([CLI reference](https://code.claude.com/docs/en/cli-reference)). The cheatsheet's "Budget-Conscious Launch Command", its session workflow and guide 01 put them on interactive `claude` launches, where they do nothing. They now show `claude -p ... "task"`, and interactive sessions point to `/usage`, a spend limit or the budget hook. There is also **no `--plan` flag**: guides 04 and 09 now use `--permission-mode plan` or Shift+Tab.
- **Subscription limits reset on a rolling 5-hour window plus a weekly window, not monthly**, and hitting one stops requests until it resets rather than slowing or queuing them. Guide 09's "Rate Limiting vs. Overage" table is rewritten from the costs page, including model-specific limits (`/model` to another family keeps you working) and usage credits, which do bill past the limit up to a spend limit you set.
- **MCP servers are configured in `.mcp.json` (project) and `~/.claude.json` (user), not `settings.json`.** Guides 07 and 08 and the `mcp-cost-server` README told readers to put `mcpServers` in `settings.json`, where Claude Code never reads it. The README now gives the `claude mcp add --scope user` command.
- **Sonnet 5 was still priced at $3/$15 in guide 03's per-turn table and all five cost-per-task examples**, and guide 06 listed Sonnet 5 Batch at $1.50/$7.50 (it is $1/$5) and an "Optimal Stack" at Sonnet $3/$15 and Opus $5/$25. All recomputed at current rates.
- **`usage-analyzer` mispriced two legacy models.** Opus 4.1 logs fell through to the generic `opus` row and were billed at $5/$25, a third of its $15/$75; Sonnet 4.5 fell through to Sonnet 5's $2/$10 instead of $3/$15. Both, and Opus 4.5, now have explicit rows (checked against 21 real model IDs).
- **Guide 02's caching examples counted only the uncached share of input.** The blended per-turn costs and the carry-cost column are recomputed.
- **This repo shipped a `.claudeignore` as its "working example" (added in 1.12.0).** Its patterns are now 24 `Read(...)` deny rules in `.claude/settings.json` and the file is gone. The repo grades **88/100 (A)** on `claude-rate` and **90 (A)** on the badge and Action graders, up from 81 and 78 under the new rubric.

### Changed -- the grading rubric
Two categories were grading things Claude Code does not do. Category maxima and the 100-point total are unchanged. The six graders (`claude-rate`, `badge-generator`, the GitHub Action, the web analyzer, the badge checker, and the VS Code extension) share one definition of these two categories; `badge-generator` and the Action keep their 25-point scale and report the unscaled `rubric_score` next to it, so all three Python graders can be compared directly.
- **`.claudeignore` (15) becomes File-read exclusions (15):** scored from `Read(...)` rules in `permissions.deny`, tiered at 1 / 5 / 10 rules, plus 2 when every root lock file is covered. A `.claudeignore` scores nothing and produces a finding with its patterns converted to Read rules.
- **CLAUDE.md (20)** is scored on line count against the 200-line guidance plus total instruction tokens, instead of character tiers built around a truncation limit that does not exist.
- **MCP servers (15):** tiers unchanged; the text now describes tool search instead of a per-server token figure.

### Security
- **Closed code-scanning alert #13** (`actions/missing-workflow-permissions`): `cost-audit.yml` now sets `permissions: contents: read`. It also stops triggering on `.claudeignore`.

## [1.12.1] - 2026-09-06

Propagation release. v1.12.0's pricing numbers were correct and are unchanged here -- Sonnet 5 stays $2/$10, Fable 5.1 / Mythos 5.1 keep the 0.025x cache read. What 1.12.0 got wrong was applying its own changelog: two entries ("Opus 4.1 moved to the retired list", "'verified' dates bumped from 2026-07-25") landed in a handful of files and were missed in the rest. This release finishes both, and adds automated checks so the next one cannot half-apply.

### Fixed
- **Opus 4.1 is described as retired everywhere, not as an upcoming migration.** It retired **2026-08-05** on the Claude API (still served on Bedrock and Google Cloud, which set their own schedules), but 8 places still called it "deprecated, retiring soon" or "still callable": the README's `Deprecated, retiring soon` table and its `Older snapshots still callable` row, `cheatsheet.md` (upcoming-retirements table, the `Deprecated (still working, retiring soon)` section, the historical-pricing note, and the still-active snapshots table), `guides/01`, and `guides/03` (twice) and `guides/06`. Opus 4.1 now sits in every "recently retired" table, and the retired-model rows that remain in pricing tables are annotated as such.
- **Mythos Preview is deprecated, not retired, and the 2026-06-30 date it carried is unsourced.** The deprecations page carries a Note reading "Claude Mythos Preview (`claude-mythos-preview`) is deprecated" and recommends Claude Mythos 5. The model has **no row in the model-status table and no published retirement date anywhere on that page**. This repo asserted "retired 2026-06-30" in 22 places across `README.md`, `cheatsheet.md`, `docs/pricing-data.md`, `guides/01`, `guides/03`, `guides/06`, `guides/08`, `guides/diagrams.md`, `site/src/utils/pricing.ts`, `tools/token-estimator/estimate.py` and `tools/usage-analyzer/README.md`; all 22 now say deprecated rather than retired, and the model is out of every "recently retired (requests will fail)" table. Earlier entries in this file (1.11.x and 1.12.0) assert that retirement date; they are wrong.
- **Mythos Preview is therefore the one model in Deprecated state.** `README.md` and `cheatsheet.md` name it explicitly instead of claiming nothing is deprecated, and the "no forced migration outstanding" line is scoped to *dated* migrations rather than stated absolutely.
- **Fable 5.1's release date is 2026-09-01, not 2026-09-04.** The [Fable 5.1 model page](https://platform.claude.com/docs/en/models/fable-5-1/overview) states "Released September 1, 2026"; 2026-09-04 appears on no Anthropic page. Corrected in `docs/pricing-data.md`, `site/src/utils/pricing.ts` and `tools/token-estimator/estimate.py`.
- **Sonnet 4.5's minimum cacheable prompt is 1,024, not 4,096.** The [prompt-caching page](https://platform.claude.com/docs/en/build-with-claude/prompt-caching) lists it in the 1,024-token group; `docs/pricing-data.md` had it at 4,096 in two places while every table in the repo already said 1,024. Mythos Preview's 2,048 floor was also missing from that list.
- **Removed a rotting countdown.** `cheatsheet.md` read "Opus 4.1 is the only near-term forced migration left -- it retires August 5, 2026 (about 11 days out) ... Everything else on this list is a year or more away." Every clause had gone false: the date had passed, "11 days out" was frozen at the 2026-07-25 verification pass, and Sonnet 4.5 (2026-09-29) and Haiku 4.5 (2026-10-15) were both listed in the table directly above it. Replaced with absolute dates and no countdown.
- **Every pricing-provenance stamp now agrees at 2026-09-05** -- 23 stamps across 18 files, counted with the checker's own patterns. The drift ran both ways: files lagged at 2026-07-25 while `CLAUDE.md`, `README.md`, `site/src/utils/pricing.ts`, `tools/mcp-cost-server/src/index.ts`, `tools/token-estimator/estimate.py` and `tools/vscode-extension/src/costEstimator.ts` were already current, so `claude-rate` printed "Verified against Anthropic pricing as of: 2026-07-25" while listing Fable 5.1, released 2026-09-01.
- **Five date references were not stamps at all and survived the first pass.** `guides/03` (twice), `guides/06`, `guides/11` and `guides/diagrams.md` carried "Updated 2026-07-25", "As of 2026-07-25" and "at the time of writing (2026-07-25)", which the stamp patterns deliberately do not match, so the checker reported "all stamps agree" with all five still in the tree. Each one is gone -- the substantive content stays, and the file's own verified stamp carries the provenance -- and `check-pricing-sync.py` gained a fourth check for that phrasing.
- **Mythos 5.1 was missing from the README pricing table.** It is one of only two models with the 0.025x cache read, and README text pointed readers at that table to find it. Added at $10 / $50 / $0.25 cache hit / $12.50 5m-write / $20 1h-write.
- **Dead and broken links.** The Opus 5 migration guide URL cited in `README.md`, `cheatsheet.md`, and `site/src/utils/pricing.ts` returned 404; the live path is `/docs/en/models/opus-5/migration-guide`. `case-studies/README.md` linked `/CONTRIBUTING.md` and `/.github/ISSUE_TEMPLATE/case-study.md` root-relative, which resolve against github.com rather than the repo. `guides/06` pointed at a README anchor whose section no longer exists. The README's own `#pricing-reference-verified-2026-09-05` anchor did not match its `verified 2026-07-25` heading; the date is now a line beneath the heading so the anchor is stable across future verification passes.
- **The three web tools returned HTTP 404.** `/calculator`, `/badge`, and `/analyzer` rendered correctly for a human but answered 404, because `spa-404.mjs` only wrote `dist/404.html`. That de-indexes the repo's main public draw and trips every link checker. The build now also emits a real `index.html` per route, with the route list documented as needing to match `src/App.tsx`.
- **Sonnet 5 was missing from guide 01's 1M-context lists.** Both enumerations omitted the current Sonnet flagship (and Fable 5.1 / Mythos 5.1), so a reader of that guide alone would conclude the cheapest 1M-context option did not exist and reach for a 2.5x more expensive Opus tier.
- **Removed the one unsourced number in the section built to prove every number is sourced.** README claimed "measured real-world totals cluster around 70-73% ... e.g. a 6-person team cutting $2,400 -> $680/mo (72%)". That figure appears exactly once in the repo, has no citation, and cannot be sourced internally because `case-studies/` contains no case studies. Replaced with a statement of what the repo can actually back, and `case-studies/` is no longer advertised as containing stories until one exists.
- Corrected the cross-repo table's "50+ copy-paste recipes" to 47 (claude-code-recipes' own description), and set Fable 5.1's tentative retirement to 2027-09-01 per the deprecations page.
- **The README CLI Tools table now matches `tools/`.** It listed 8 rows, but the set mixed in Budget Hooks (which lives in `hooks/`) and omitted `tools/optimize-command`, so it disagreed with `tools/README.md` and with `CLAUDE.md`'s "8 CLI tools". Added the missing `claude-rate` and `/optimize` rows, and the count now says what it counts: the 8 tools in `tools/`, plus the hooks.
- **`.claude/settings.json`, `hooks/settings-example.json`, `hooks/README.md` and `guides/10` wired hooks in a shape Claude Code does not accept.** Each entry was a bare command string; the schema requires an object with `"type": "command"` and `"command"`, and a bare string means the hook silently never runs. All four are fixed and both JSON files now validate clean against the `claude-code-settings.json` schema they declare. `templates/settings/balanced.json` already used the correct shape.
- **Dropped `maxMonthlyCost` from `.claude/settings.json`.** It is not a Claude Code setting -- it appears nowhere in the settings schema, and Claude Code has no spend cap. `claude-rate` accepts it as one of six budget-cap keys, which is what awarded the repo 5 points for a key the product ignores; the settings category now scores 10/15 honestly. The rubric itself is fixed in the Changed entry below.
- Dropped two unused imports (`datetime`, `timezone`) from `tools/usage-analyzer/analyze.py`.

### Added
- **The repo now passes its own audit.** `claude-rate` scored this repo **35/100 (F)** and `.github/workflows/cost-audit.yml` published a **D (45/100)** grade to the Actions tab on every push to main -- the config grader failing its own rubric in public. Root causes, all fixed: no `.claudeignore` (0/15) though README Quick Start item #4 tells readers to add one; no tracked `.claude/settings.json` (0/15); no hooks wired (0/10) despite the repo shipping three budget hooks; and a `CLAUDE.md` of **14,224 chars** against the 4,000-char hard limit its own README tells readers to respect (2/20, "massively bloated"), meaning ~10,000 chars of its pricing detail were silently truncated and never reached the model. Now **86/100 (A)**, with the settings category at 10/15 rather than 15/15 because the repo does not ship a budget key Claude Code cannot read.
- `.claudeignore` at the repo root -- a working example from the project that recommends the practice, covering the site and both TypeScript tools' `node_modules`/build output, `__pycache__`, `*.tsbuildinfo`, and the lock files.
- `.claude/settings.json`, tracked, pinning a default model and permissions, and wiring `budget-tracker.sh`, `cost-logger.sh`, and `session-summary.sh` with repo-relative paths. It validates against the schema it declares. `hooks/README.md` points at it as a block you can copy instead of a placeholder template; whether the hooks fire in a live session is not something this PR demonstrates.
- `docs/pricing-data.md` -- the per-model pricing block moved out of `CLAUDE.md`, which is now **2,927 chars** and comfortably inside the limit. This is also the worked demonstration of the split-a-large-CLAUDE.md advice the guides give but never showed.
- `scripts/check-pricing-sync.py` -- four checks: verified-date drift between files, any model described as "retiring" on a date that has already passed, relative countdowns like "about 11 days out", and a doc-freshness date older than the canonical verified date. Run against the pre-fix tree it reports 14 problems: 7 stale "retires \<past date\>" occurrences, 1 countdown, and 6 verified-date mismatches. **Read what those 6 point at before trusting the check**: on that tree the canonical date is 2026-07-25, so the mismatches name the 6 files that were already correct at 2026-09-05 and the check is silent on the ones still lagging. Check 1 enforces *agreement* with `_PRICING_VERIFIED_DATE` in `rate.py`, not correctness -- bump that constant only after re-reading Anthropic's pages, and the check then names every file left behind. It reports 0 on this tree.
- `scripts/check-links.py` -- offline checker for relative links and heading anchors. Verified against the pre-fix tree: it reports exactly the 4 broken internal links with no false positives. It reproduces GitHub's anchor slug including the double-hyphen that `&` and `+` produce, which is what makes naive slugifiers report false positives on headings like "Legacy & Retired Models". External URLs are deliberately not checked: they rot for reasons outside this repo's control, which makes them a flaky gate.
- `.github/workflows/ci.yml` -- PR-time verification, which did not exist for a repo with a TypeScript SPA, 5 Python tools, and 63 markdown files. Typechecks and builds the site (paths-filtered so docs-only PRs stay fast), asserts every advertised route has a real entry point, byte-compiles the tools, lints them for genuine errors (`ruff --select E9,F`), smoke-tests both graders that CI and the README depend on, and runs the two consistency checkers. Previously the first build of a site change happened after merge, on main, where a failure meant a broken Pages deploy instead of a red PR.

### Changed
- **The settings rubric now scores cost controls Claude Code actually reads, instead of a spend cap that does not exist.** All four graders awarded points for the presence of `budgetCap` / `costLimit` / `maxCost` / `maxMonthlyCost` / `maxCostPerSession` / `budget`, and each one tested a *different subset*, so they already disagreed with each other. Checked on 2026-09-06 against [the settings schema](https://www.schemastore.org/claude-code-settings.json): **none of the six is among its 142 top-level properties.** Claude Code has no spend-cap setting -- the only budget-shaped key is `skillListingBudgetFraction`, a context fraction. So a third of the 15-point settings category went to a key the product ignores, and `claude-rate`'s fix text told users to add `"maxMonthlyCost": 100`. The 5 points now go to real settings, and the check is value-aware because presence is not enough: `"fastMode": true` doubles the bill and `"effortLevel": "max"` raises it. Credited: `effortLevel` at `low`/`medium` (reasoning tokens bill as output and effort defaults to `high`), `fastMode: false` (declines the flat 2x), `alwaysThinkingEnabled: false`, `autoCompactEnabled: true`, and `enforceAvailableModels: true` with a non-empty `availableModels` (the closest real analogue of a cap: it can keep Opus- and Fable-tier models out of a project entirely). All four graders plus the badge self-report UI were changed together and cross-checked over 24 shared inputs with 0 disagreements. Category maxima and the 100-point total are unchanged, so published grades stay comparable; this repo's own score is unaffected at 86/100 because it ships no budget key either way. For an actual spend ceiling, the advice now points at a `PreToolUse` hook, which is what `hooks/budget-tracker.sh` already does.
- `.github/workflows/cost-audit.yml` now grades with `claude-rate` instead of `badge-generator`. The two disagreed on identical input (35/F vs 45/D) because `badge-generator` scores 4 categories while `claude-rate` scores the 7 the README advertises, so the job was publishing a number the docs do not describe. `badge-generator` is unchanged and still documented as the 4-category precursor.

## [1.12.0] - 2026-09-05

### Added
- **Claude Fable 5.1 support** (`claude-fable-5-1`, GA 2026-09-04) across all pricing tables, guides, tools, templates, and the web calculator. Same posted rate as Fable 5 ($10/$50), 1M context (default and max), 128K max output, 512-token cache floor, Batch $5/$25, no Fast Mode, no Priority Tier, 30-day retention required. Adaptive thinking always on -- `thinking: {type: "disabled"}` and `budget_tokens` both return 400; depth comes from `effort` (`low` through `xhigh` and `max`). Documented the three breaking changes versus Fable 5: forced tool use (`tool_choice` `any`/`tool`) returns 400, thinking blocks are bound to the producing model, and editing earlier turns invalidates thinking blocks ("preserved thinking" -- accounts created on/after 2026-08-31 get a 400 on edited history). Also noted the new per-message `effort`, turn-scoped `clear_at` system messages, and `thinking.display: "updates"` betas.
- **Claude Mythos 5.1 entry** (`claude-mythos-5-1`): same specs, pricing, and cache rate as Fable 5.1, but under Project Glasswing and running access-program safeguards (so `refusal` can occur, unlike Mythos 5). Not offered on Claude Platform on AWS. Flagged `inviteOnly`.
- **The 0.025x cache-read tier is now modeled as a first-class exception.** `site/src/utils/pricing.ts` exports `CACHE_HIT_MULTIPLIER_DEFAULT` / `CACHE_HIT_MULTIPLIER_FABLE_5_1` plus a `cacheDiscountShare()` helper, and every tool table carries an explicit comment that the rate must be read, never derived as `input * 0.1`. The VS Code extension gained a `CACHE_HIT_PRICING` map it previously lacked entirely.

### Changed
- **Corrected a live pricing error: Sonnet 5 is $2/$10, not $3/$15.** Anthropic made the launch "introductory" rate permanent and **cancelled the increase to $3/$15** that was scheduled for 2026-09-01. Every tool in this repo was projecting Sonnet 5 at $3/$15 (cache hit $0.30, 5m-write $3.75, 1h-write $6.00), overstating Sonnet 5 cost by 50% -- fixed in the site calculator, MCP cost server, VS Code extension (+ its settings enum), token-estimator, usage-analyzer, and claude-rate, along with every guide, benchmark, cheatsheet, and tool README table. The Sonnet-vs-Opus gap is therefore a durable **2.5x (60% cheaper)**, not 1.67x/40%, and legacy Sonnet 4.6 at $3/$15 is now strictly more expensive than the current flagship.
- **Fable 5 and Mythos 5 moved to `legacy`.** Same posted price as 5.1 but 4x costlier cache reads ($1.00 vs $0.25), so migrating up is strictly cheaper on any cached workload; the calculator now emits that as a recommendation.
- **Opus 4.1 moved to the retired list** -- it retired **2026-08-05** on the Claude API (still served on Bedrock and Google Cloud). Sonnet 4.5 (2026-09-29) is now the next retirement due.
- Guide 08's framing corrected throughout: the "every model is 90% off" rule no longer holds, the per-model cache table gained a Fable 5.1 row at 97.5% off, and the TTL guidance now recommends a `max_tokens: 0` keep-alive on the 5-minute TTL over the 2x 1-hour write for Fable 5.1's 5-to-60-minute gaps.
- `usage-analyzer` model detection distinguishes Fable/Mythos 5.1 from 5.0 (they cannot share a pricing key now that cache rates diverge) and recognizes `sonnet-4.6` separately from the `sonnet` flagship alias.
- Removed the Bedrock-specific minimum-cacheable-prompt override note for Fable 5.1 -- Anthropic dropped it, so the 512-token floor applies on every platform.
- All pricing re-verified against Anthropic's pricing docs on 2026-09-05; "verified" dates bumped from 2026-07-25.

## [1.11.1] - 2026-08-15

### Security
- **Cleared all 10 open Dependabot alerts.** In `tools/mcp-cost-server` (all four are transitive dependencies of `@modelcontextprotocol/sdk`): `ip-address` 10.2.0 -> 10.5.0 (three SSRF / trust-boundary bypasses -- octal decoding of leading-zero octets, IPv4-mapped/NAT64 misclassification, and a CIDR suffix suppressing special-use classification), `hono` 4.12.31 -> 4.13.2 (CORS ReDoS, language-middleware algorithmic DoS, `memo()` retaining SSR output across requests, and the proxy helper leaking `Connection`-listed headers), `@hono/node-server` 1.19.14 -> 2.1.0 (`serve-static` path traversal on Windows via encoded backslash), and `fast-uri` 3.1.4 -> 4.1.2 (host confusion via backslash authority introducer). In `site`: `react-router` / `react-router-dom` 7.18.1 -> 7.18.2 (RSC-mode CSRF bypass executing actions before the 400 response), plus `nanoid` -> 3.3.18 from an `npm audit fix` in the same pass. `pnpm audit` and `npm audit` both report zero known vulnerabilities.
- **Fixed the root cause behind the mcp-cost-server drift: pnpm 11 silently ignores the `pnpm` field in `package.json`.** The `ip-address` and `hono` overrides added in 1.8.0 lived there, so once the toolchain reached pnpm 11 they stopped applying (pnpm only warns "the following keys were ignored") and the pinned transitive versions rolled back to vulnerable ranges. Moved them to `tools/mcp-cost-server/pnpm-workspace.yaml`, which is the supported home for the setting, raised each floor to the first patched version, and added `fast-uri` and `@hono/node-server`. Verified the overrides now take effect: pnpm rejected the old lockfile with `ERR_PNPM_LOCKFILE_CONFIG_MISMATCH` before regenerating it. Removed the dead `pnpm` block from `package.json` so it cannot mislead again.
- **Closed SonarCloud code-scanning alert #8** (`tssecurity:S8476`, high, "Client-side requests should not be vulnerable to forging attacks") in `site/src/utils/repoAnalyzer.ts`. Request URLs are no longer assembled by string concatenation: `buildApiUrl` now encodes each path segment individually, resolves them against a fixed base with the `URL` constructor, and **drops any request whose parsed `origin` is not `https://api.github.com`** -- a backstop that holds even if a segment smuggles in a scheme or a protocol-relative `//host`. Empty, `.`, and `..` segments are rejected outright. Verified by driving `analyzeRepo` directly with hostile input (`evil.test`, `..`, `a/../../evil`, and a `../../../other` branch): zero off-origin requests were issued, hostile owner/repo values produced no request at all, and the traversal branch fell back to `main`.

### Removed
- Deleted the stray untracked `site/pnpm-lock.yaml`. The site is an npm project -- it tracks `site/package-lock.json` and CI builds it with `npm ci` -- so a second pnpm lockfile would have drifted from the one actually used on the next dependency bump.

## [1.11.0] - 2026-07-25

### Added
- **Claude Opus 5 support** (`claude-opus-5`, GA 2026-07-24) across all pricing tables, guides, tools, templates, and the web calculator. Opus 5 is the new Opus-tier flagship at **$5/$25 per 1M input/output -- exactly what Opus 4.8 cost**, so posted rates do not move. What moves is the shape of the bill: adaptive thinking is **on by default**, reasoning tokens bill as output at $25/1M, and `max_tokens` caps thinking **plus** text. 1M context at standard rates, 128K max output (300K on Batch via beta), cache hit $0.50, 5m-write $6.25, 1h-write $10, Batch $2.50/$12.50. Knowledge cutoff May 2026. Earliest retirement 2027-07-24. Bedrock `anthropic.claude-opus-5` (legacy InvokeModel/Converse: `us.anthropic.claude-opus-5`), Vertex AI `claude-opus-5`.
- **Minimum cacheable prompt length is now first-class, not just prose.** A `cache_control` block on a prefix below the model's floor is silently ignored -- no error, no `cache_creation_input_tokens`, and full input price on every turn. Opus 5 halves the Opus 4.8 floor from 1,024 to **512 tokens**, so prefixes that never cached on 4.8 start caching on 5. Added a 13-model threshold table to guide 01, a 14-row table plus `usage`-field detection to guide 08, a new section to `guides/diagrams.md`, and rows to `CLAUDE.md` and the tool READMEs. The MCP cost server now carries a typed `minCacheTokens` field per model and emits a `cache_warning` when your prefix falls short; the VS Code extension exports `MIN_CACHE_TOKENS` and adds the same note to its CLAUDE.md per-turn report. Haiku 4.5's 4,096 floor is 8x Opus 5's, so a Haiku-first routing tier can quietly pay full price on a prefix that caches fine on Opus.
- **Opus 5 migration guidance** in README and guide 03: `output_config.effort` (defaults `high`) as the primary cost dial, `thinking: {type: "disabled"}` being legal only at effort `high` or below (`xhigh`/`max` + disabled returns 400), cybersecurity classifiers returning `stop_reason: "refusal"` with the server-side `fallbacks` param (beta `server-side-fallback-2026-07-01`) as the recovery path, and beta `mid-conversation-tool-changes-2026-07-01` for changing tool definitions between turns without busting the cache.
- New "The Opus 5 Default-Thinking Effect" (guide 09) and "Opus 5 and the Default-On Thinking Tax" (guide 11) sections: why an unchanged workload costs more on Opus 5 than Opus 4.8 despite identical per-token rates, and which levers claw it back.
- Tool-token overhead figures in guide 07, which previously omitted them entirely: tool-use system prompt 286 (`auto`/`none`) / 406 (`any`/`tool`) on Opus 5, plus the bash and text-editor per-tool costs.

### Changed
- **Fast Mode economics rewritten everywhere -- the 6x tier no longer exists.** Fast Mode is now **Opus 5 and Opus 4.8 only, both at a flat 2x ($10/$50)**. Opus 4.7 **errors** on `speed: "fast"`; Opus 4.6 **silently runs standard** and reports `usage.speed: "standard"` rather than failing, which is the dangerous case -- check that field instead of assuming you got what you paid for. Removed the `fast_mode_legacy` ($30/$150) entry from the token-estimator, deleted the `$5 x 6 = $30.00` row from the diagrams stacking table, and recomputed every figure that was derived from the dead rate (cache-hit floor $3.00 -> $1.00, cache rewrite $37.50 -> $12.50).
- `opus` alias now resolves to **Opus 5** in the site calculator, MCP cost server, VS Code extension, token-estimator, usage-analyzer, and claude-rate. Opus 4.8 is flagged `legacy` and gained its own explicit key (`opus-4.8` / `opus_4_8`) in every tool so a pinned 4.8 can still be priced. `claude-rate` positions Opus 5 as flagship directly after Fable 5.
- Opus 4.8 repositioned from flagship to "previous flagship" -- still the right pin if prompts are tuned to it or you need thinking off at `xhigh`/`max`, and the fallback target for Opus 5 refusals.
- **Corrected two stale figures in `CLAUDE.md`** that predate this release: the bash tool adds **325** tokens on Opus 5 / 4.8 / 4.7 and **244** on Opus 4.6 and earlier (was a flat "+245"), both verified live against Anthropic's bash-tool and tool-use pricing docs on 2026-07-25.
- Added **Sonnet 5** (`claude-sonnet-5`) rows alongside Opus 5: $3/$15 standard with an introductory **$2/$10 through 2026-08-31**, earliest retirement 2027-06-30. Tool tables use the standard rate so projections stay valid past the intro window.
- Mythos Preview moved to past tense (**retired 2026-06-30**); Sonnet 4 and Opus 4 moved to the retired list (2026-06-15). Opus 4.1 is now the next retirement due (2026-08-05) and the only $15/$75 model left.
- `guides/diagrams.md` Mermaid charts rebuilt: Opus 5 and Sonnet 5 nodes added, legacy snapshots restyled, the decision tree gained a cost-sensitive branch pointing at `effort`, and the pricing-modifier stack now shows all three Fast Mode outcomes (2x, error, silent standard).
- usage-analyzer `detect_model()` recognizes `opus-5` / `claude-opus-5` / the Bedrock-prefixed IDs, and distinguishes `opus-4-8` from the generic `opus` catch-all. Its README gained a "Models and Pricing" section -- it previously documented no pricing at all, so code and docs were silently out of sync.
- `CLAUDE.md` sync checklist expanded to name every file carrying a pricing table, including the per-tool sibling READMEs that were being missed.

## [1.10.0] - 2026-07-10

### Added
- **Guide 11: Speed vs Cost** (`guides/11-speed-vs-cost.md`) -- making Claude faster without burning money. Speed levers ranked by cost (cache warmth, shorter context, Haiku/Sonnet routing, `effort` control, then Fast Mode last), Fast Mode economics (2x on Opus 4.8 vs 6x on 4.7/4.6, the OTPS-vs-TTFT caveat, cache-pool invalidation on speed switch, compatibility matrix), deadline math for when the premium pays off, and the Batch API as the inverse lever. Every figure adversarially verified against the repo pricing block.
- **Interactive charts on the Cost Calculator** (`site/src/components/charts.tsx`): per-turn cost curve (line + area, crosshair hover), current-vs-optimized savings breakdown (paired bars with legend), and same-settings-on-other-models comparison (emphasis bars). Hand-rolled SVG, no new dependencies; palette validated for lightness band, chroma, CVD separation, and contrast against the site surface.
- **"How Far Can You Actually Go?" README section** -- per-lever savings table with primary sources (Anthropic prompt caching up to 90%, Batch flat 50%, RouteLLM routing, context management 84%, subscription economics) and the honest caveats separating typical results from stacked ceilings.
- SPA fallback for GitHub Pages (`site/scripts/spa-404.mjs` copies `index.html` to `404.html` at build) so deep links like `/calculator` load directly.

### Changed
- **Headline savings claim reframed from "30-60%" to the "30-90%" band** (30-60% typical for a mixed workload; up to 90% ceiling when every lever stacks against an unoptimized all-Opus baseline) across README, site title/meta/hero, and awesome-list submission entries. Backed by a deep-research pass: 103 agents, 20 sources, 25 claims adversarially verified (2 aggressive community claims refuted and excluded). The cost-mode skill's own claim stays 30-60% -- the skill alone does output reduction and routing hints, not batch/caching/subscription.
- **Calculator, Badge Checker, and Repo Analyzer pages are now routed and live** -- `App.tsx` previously routed every path to the landing page; added routes plus navbar links, and removed the README "Not live yet" notice.
- Guide counts updated to 12 across README, CLAUDE.md, site copy, cheatsheet links, awesome-list PR descriptions (which were stale at 7), and diagrams.md related-guides list.

## [1.9.0] - 2026-06-12

### Added
- **Claude Fable 5 support** (`claude-fable-5`) across all pricing tables, guides, tools, and the web calculator. Fable 5 is Anthropic's most capable widely released model -- a new Mythos-class tier above Opus at **$10/$50 per 1M input/output (2x Opus 4.8)**. 1M context at standard rates, 128K max output, cache hit $1, 5m-write $12.50, 1h-write $20, Batch $5/$25. Always-on adaptive thinking (`thinking: disabled` not supported; depth via `effort`). Safety classifiers can decline requests: HTTP 200 + `stop_reason: "refusal"`, pre-output refusals unbilled, beta `fallbacks` param + fallback credit for retries. No Fast Mode. Requires 30-day data retention. GA 2026-06-09 on Claude API, Claude Platform on AWS, Bedrock (`anthropic.claude-fable-5`), Vertex AI, and Microsoft Foundry.
- **Claude Mythos 5 entry** (`claude-mythos-5`): same specs and pricing as Fable 5 but without the safety classifiers; limited availability to approved Project Glasswing customers. Successor to Mythos Preview. Flagged `inviteOnly` in the site registry (reference tables only, hidden from calculator selection).
- `fable` model alias in token-estimator, usage-analyzer, mcp-cost-server (tool enums + compare output), VS Code extension, and claude-rate cost projections.
- Fable 5 routing guidance: cheatsheet decision tree, guide 03 quick-reference card, guide 10 "Tier 2+" block, cost-mode skill model-routing table (downshift suggestion when running routine work on Fable 5), calculator and usage-analyzer recommendations for Fable-heavy usage.

### Changed
- **Mythos Preview marked retiring 2026-06-30** (announced with the Mythos 5 launch) -- lifecycle flipped to `legacy`, pricing rows annotated, retirement tables updated across README, cheatsheet, and CLAUDE.md. The token-estimator `mythos` alias now prices Mythos 5 ($10/$50) instead of Mythos Preview ($25/$125).
- Opus 4.8 repositioned from "most capable model" to "Opus-tier flagship" in copy across README, cheatsheet, guides, and the site registry; "most capable" now refers to Fable 5.
- usage-analyzer model detection extended: recognizes `fable`/`mythos` and distinguishes `opus-4.7` / `opus-4.6` from the `opus` alias; the Opus-share hotspot check now matches all Opus variants.
- All pricing references re-verified against Anthropic docs on 2026-06-12; "verified" dates bumped from 2026-06-06.
- Plugin-identity versions bumped to 1.9.0; plugin distribution copy of the cost-mode skill re-synced.

## [1.8.0] - 2026-06-06

### Added
- **Claude Opus 4.8 support** (`claude-opus-4-8`) across all pricing tables, guides, tools, and the web calculator. Opus 4.8 is Anthropic's new flagship and most capable model at $5/$25 per 1M input/output (same posted price as Opus 4.7 / 4.6). 1M context at standard rates (200K on Microsoft Foundry), 128K max output, adaptive thinking only, `effort` defaults to `high` on all surfaces, knowledge cutoff Jan 2026. Earliest retirement 2027-05-28. Bedrock ID `anthropic.claude-opus-4-8`.
- **Per-model Fast Mode pricing.** Promoted the single `FAST_MODE_MULTIPLIER` constant to a per-model `fastModeMultiplier` field on `ModelPricing` (site) and per-model entries in the standalone tool tables. Opus 4.8 Fast Mode is **2x** ($10/$50); Opus 4.7 / 4.6 remain **6x** ($30/$150). Opus 4.6 Fast Mode is deprecated as of the 4.8 launch (removed ~30 days later, then falls back to standard speed). Opus 4.8 Fast Mode is Claude API + Managed Agents only.
- `opus-4-7` model entry in `site/src/utils/pricing.ts` and the standalone tool tables.

### Changed
- **Default `opus` alias now resolves to Opus 4.8** in the site calculator, MCP cost server, VS Code extension, token-estimator, usage-analyzer, and claude-rate. Opus 4.7 / 4.6 / 4.5 and Sonnet 4.5 are now flagged `legacy`.
- Renamed the site `ModelId` `opus-legacy` key to `opus-4-6` and added an explicit `opus-4-7` entry; the Fast Mode UI label and savings recommendation are now computed from the per-model multiplier instead of a hardcoded "6x / 83%".
- Per-model tool-use system-prompt overhead documented in CLAUDE.md (Opus 4.8 = 290/410, Opus 4.7 = 675/804, Opus 4.6 + Sonnet 4.6 = 497/589) -- replaces the stale flat "346 / 313 tokens".
- Batch API extended-output note added (up to 300K output on Opus 4.8/4.7/4.6 + Sonnet 4.6 via `output-300k-2026-03-24`).
- Opus 4.1 marked deprecated with a firm 2026-08-05 retirement date (announced 2026-06-05). Migration targets across README + cheatsheet updated to Opus 4.8.
- All pricing references re-verified against Anthropic docs on 2026-06-06; "verified" dates bumped from 2026-05-22.
- **Reconciled plugin-identity versions to 1.8.0.** `.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json`, and `plugins/cost-mode/.codex-plugin/plugin.json` were stuck at 1.5.0 while the changelog had advanced to 1.7.0 -- bumped all three to match this release.

### Security
- **Updated `react-router-dom` to 7.17.0** in `site/` (was resolving to 7.14.0), clearing 3 Dependabot alerts: turbo-stream deserialization RCE (high), `__manifest` DoS (high), and protocol-relative open redirect (moderate).
- **Updated transitive `hono` to 4.12.23 and `qs` to 6.15.2** in `tools/mcp-cost-server/` (via `pnpm update`, both within existing semver ranges), clearing 5 Dependabot alerts: Set-Cookie injection, mount-prefix routing, IPv6 deny-rule bypass, JWT scheme acceptance (all moderate), and `qs.stringify` DoS (moderate). `npm audit` and `pnpm audit` both report 0 vulnerabilities.

## [1.7.0] - 2026-05-22

### Added
- **`claude-rate` CLI** at `tools/claude-rate/`. Local rater that scans a project directory and grades the Claude/AI setup across 7 categories (CLAUDE.md size discipline, .claudeignore coverage, settings.json model+budget+permissions, MCP server count, hooks, security/secrets hygiene, optimizer tooling). Returns 0-100 score, A+ to F letter grade, per-category breakdown with text bar charts, monthly-cost projection on every active model tier, copy-pasteable fix suggestions, and a shields.io badge URL.
  - **Three runners**: `npx -y @sagargupta16/claude-rate .`, `curl | sh` one-shot, persistent `curl | sh -- --install`. Plus direct `python rate.py`.
  - **Stdlib only** (Python 3.10+). No `pip install` needed for the rater itself.
  - **Flags**: `--fix` (copy-pasteable fix list), `--strict` (CI gate, exits 1 below grade B), `--json` (machine-readable output), `--version`.
  - **Why local?** Inspects things the deployed web analyzer can't see: real MCP server count from `.mcp.json`, hooks in settings.json, .claudeignore coverage gaps vs files actually on disk, accidentally-committed secrets (`sk-...`, `AKIA...`, `ghp_...`), missing `.env` entries in `.gitignore`, cost-mode skill installation status, custom slash command count.
  - Files: `tools/claude-rate/rate.py` (single-file Python CLI), `tools/claude-rate/bin/claude-rate.js` (npx shim that locates Python and forwards args), `tools/claude-rate/install.sh` (POSIX one-shot/persistent installer), `tools/claude-rate/package.json` (npm distribution metadata), `tools/claude-rate/README.md` (full docs with example output and CI snippet).
- **README "Rate your setup" section** -- new top-level entry point. Local `claude-rate` is the recommended path; web tools (analyzer, calculator, badge) remain available for browser-only / public-repo flows.
- **Legacy & Retired Models section** in README. Self-contained migration reference covering recently-retired models (Opus 3, Sonnet 3.7, Haiku 3 / 3.5, Sonnet 3.5 v1/v2, Sonnet 3, Claude 2.x, Claude 1.x, Instant 1.x), deprecated-soon models (Sonnet 4 / Opus 4 retiring 2026-06-15), still-callable older snapshots (Opus 4.5, Opus 4.1, Sonnet 4.5), and historical pricing patterns no longer in effect (the obsolete "2x over 200K" long-context premium, single-endpoint Bedrock, ARN-versioned-only model IDs). Cheatsheet got an expanded version of this in 1.6.0; this PR adds it to README too with last-known pricing for every retired tier.
- `tools/README.md` quick-reference table updated to lead with `claude-rate` as the recommended starting point.

## [1.5.0] - 2026-05-20

### Added
- Added repository-level `SECURITY.md` and `.github/pull_request_template.md` to align with community standard practices.

### Changed
- Resolved 3-way version drift across repository files, standardizing on version 1.5.0.

### Fixed
- Fixed uncommitted `CLAUDE.md` duplicate H1 header by merging headers and keeping the stacking blockquote intact.

## [1.4.0] - 2026-04-17

### Added
- **Claude Opus 4.7 support** across all tools, guides, pricing tables, and the web calculator. Opus 4.7 is Anthropic's current flagship (April 2026) at $5/$25 per 1M input/output -- same posted pricing as legacy Opus 4.6.
- **Claude Mythos Preview entry** in pricing tables, token-estimator, and the site's model registry. $25/$125 per MTok. Invite-only via [Project Glasswing](https://anthropic.com/glasswing) for defensive cybersecurity research. Added `inviteOnly` flag on ModelPricing so Mythos appears in reference tables but is filtered out of the calculator/analyzer selection UIs.
- `opus-legacy` model option in site/src/utils/pricing.ts (maps to Opus 4.6) to keep Fast Mode accessible for users who need it.
- `fastModeCapable` flag on ModelPricing type; calculator now scopes Fast Mode UI to the model that actually supports it (Opus 4.6) instead of hardcoding to `model === 'opus'`.
- Tokenizer overhead warning: Opus 4.7 introduced a new tokenizer that may use up to 35% more tokens for the same source text. Guides now recommend budgeting 20-35% higher for Opus 4.7 tasks vs Opus 4.6.
- Bedrock model ID reference table in guides/06 (includes `us.anthropic.claude-opus-4-7` cross-region profile + research-preview caveat).
- New Mermaid diagrams in guides/diagrams.md: "Claude Model Family (April 2026)" showing all GA + research-preview models with cost tiers, and "Pricing Modifier Stack" showing how cache/batch/regional/fast-mode multipliers compose.
- **Thinking modes table** in cheatsheet: clarifies Opus 4.7 uses adaptive thinking only (no extended thinking), Sonnet 4.6 supports both, Haiku 4.5 is extended-only.
- **Upcoming retirements table** in cheatsheet and README: Haiku 3 retires 2026-04-20 (corrected from April 19 in 1.6.0), Sonnet 4 / Opus 4 retire 2026-06-15.
- Published benchmark numbers (CyberGym, SWE-bench Verified/Pro, Terminal-Bench) in guides/03 comparing Opus 4.6 vs Mythos Preview.

### Changed
- **1M context pricing corrected**: Opus 4.7, Opus 4.6, and Sonnet 4.6 now bill the full 1M window at **standard per-token rates**. The earlier "2x input, 1.5x output over 200K" documentation was obsolete and applied only to Opus 4.1 and older. Removed the "Long Context Threshold Trap" anti-pattern section since it no longer applies.
- All pricing tables updated to April 2026 (was March 2026).
- `Max Output` column for Opus updated to 128K (was incorrectly listed as 32K).
- Default `opus` alias in the site calculator now refers to Opus 4.7; the calculator surface supports both.
- Regional endpoint +10% premium clarified to apply specifically to Sonnet 4.5+ and Haiku 4.5+ (global pricing structure changed with that generation).
- Data residency +10% multiplier clarified as `inference_geo: us-only` on Opus 4.7 and newer, not a blanket "Opus and above" rule.

### Fixed
- Token estimator Python CLI: removed obsolete `opus_4.6_1m` entry; added legacy `opus_4_6` explicitly.
- Cheatsheet: corrected max output per turn values and the historical Haiku-to-Opus cost ratio explanation.
- Benchmarks headers now include explicit "measured on Opus 4.6" note since Opus 4.7 benchmarks are not yet collected.
- **Comprehensive factual sweep**: updated every remaining "Opus 4.6" default-recommendation reference to "Opus 4.7" across guides/09-subscription-value.md (plan model lineup, allowance table, Batch API table), guides/08-prompt-caching.md (cache pricing table), guides/06-access-methods-pricing.md ("stay under 200K" tip rewritten for current standard-rate 1M context, March→April 2026 date), benchmarks/context-size-impact.md (file read budget table, context window reference), benchmarks/model-comparison.md (decision tree, recommendation labels), and benchmarks/leaderboard.md (pricing note).
- **Diagrams rewritten** (guides/diagrams.md): replaced `\n` line breaks with `<br/>` inside quoted labels (GitHub renders these correctly, `\n` showed as literal text), dropped inline `<b>` tags that GitHub's sanitizer strips, switched from inline `style` to `classDef` + `class` syntax, wrapped model groupings in `subgraph` blocks for proper boxed regions. All 5 diagrams validated via `@mermaid-js/mermaid-cli@11.12.0`.
- **Issue templates** (`.github/ISSUE_TEMPLATE/leaderboard-entry.md`, `case-study.md`): added Opus 4.7 option.
- **Case study template** (`case-studies/TEMPLATE.md`): added Opus 4.7 to example model list.
- **Context size benchmark**: corrected the "200K token context window" claim to reflect that Opus 4.7/4.6/Sonnet 4.6 are 1M and Haiku 4.5 is 200K.

## [1.3.0] - 2026-04-06

### Added
- **Installable cost-mode skill**: `npx skills add Sagargupta16/claude-cost-optimizer` then `/cost-mode`
- Plugin structure (.claude-plugin/, plugins/, skills/, .agents/) for Claude Code marketplace
- Three intensity levels for cost-mode: lite (20-40% output reduction), standard (40-60%), strict (60-70%)
- Guide 00: Getting Started in 5 Minutes -- zero to optimized in 5 steps
- Guide 10: Three-Tier Task Routing -- skip LLM for Tier 0, Haiku for Tier 1, Opus for Tier 2
- Repo Analyzer page -- paste a GitHub URL to get full cost audit, grade, and recommendations
- "Try it on our repo" prefilled demo on Analyzer page
- cost-logger.sh hook -- logs estimated tokens and cost per tool call
- Output Token Optimization section in cheatsheet (5 strategies + arXiv reference)
- Community Tools section in README referencing caveman project
- Before/after cost comparison example in README (61% savings)
- Star History chart in README with dark/light mode support
- SEO meta tags (Open Graph, Twitter Card, canonical URL, keywords)
- tools/README.md with quick reference table
- GitHub Discussions enabled on the repository

### Changed
- Repo transformed from docs-only to installable skill + docs
- README install command featured at the top
- Home page hero links to Repo Analyzer
- Repo Analyzer shows results for repos with no config files (was showing error)
- Cheatsheet links table updated with all new guides and tools
- CLAUDE.md updated with new file structure and skill directories
- Home page guide count updated to 10

## [1.2.0] - 2026-04-03

### Added
- Guide 08: Prompt Caching Deep Dive - cache mechanics, TTL economics, ROI math
- Guide 09: Maximizing Subscription Value - plan comparison, upgrade/downgrade signals
- Visual decision tree diagrams (Mermaid) for model selection, session optimization, cost tiers
- React site (Vite + React 19 + TypeScript) with cost calculator and badge checker for GitHub Pages
- MCP cost estimation server with estimate_cost, session_estimate, compare_models tools
- Claude Code budget enforcement hooks (budget-tracker, session-summary)
- Efficiency badge generator (A+ to F grading, shields.io badge output)
- VS Code extension for token count and cost estimation in status bar
- GitHub Action for automated cost auditing on PRs
- /optimize custom command for project cost-efficiency analysis
- Case studies directory with submission template and issue template
- Community benchmark leaderboard with seed data
- 5 new stack-specific CLAUDE.md templates: Go, Rust, Django, Rails, Java Spring Boot
- Leaderboard entry issue template
- Case study issue template
- Awesome-list submission preparation guide
- GitHub Pages deployment workflow (deploy-site.yml)
- Issue template config with quick-link cards

### Changed
- Simplified CONTRIBUTING.md with contribution ladder (Level 1-6) and "Your First PR in 5 Steps"
- Updated CLAUDE.md file size guidance with precise limits (4K chars/file, 12K total) based on community research
- Updated compaction docs with thresholds (10K tokens trigger, 4 messages preserved)
- Updated prompt caching guide with static/dynamic boundary explanation
- Updated hooks with correct JSON payload format and exit code semantics
- Updated cheatsheet with 7 new entries (character limits, compaction, output caps, token estimation)
- Cleaned up duplicate calculator files (replaced vanilla JS with React site)

## [1.1.0] - 2026-03-16

- Add regional pricing, PPP note, and cloud discount info
- Add off-peak 2x usage documentation
- Update 1M context from beta to native, add README badges

## [1.0.0] - 2026-03-08

- Add 1M context pricing, Fast Mode, and access methods guide
- Update all pricing to March 2026 (Opus 4.6, Haiku 4.5)
- Initial release: Claude Cost Optimizer
