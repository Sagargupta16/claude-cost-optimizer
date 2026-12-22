# Benchmarks

> Cost estimates for Claude Code development tasks, computed from posted prices. Each file says where its token counts come from; see [Where the Numbers Come From](#where-the-numbers-come-from).

## How to Read These Benchmarks

Each benchmark file compares costs along a specific dimension: task type, model choice, or context size. Every table entry includes:

- **Input tokens** -- tokens sent to Claude (system prompt + CLAUDE.md + conversation history + file contents + tool results). You pay for these every turn.
- **Output tokens** -- tokens Claude generates (responses, tool calls, code). These cost 5x more per token than input.
- **Estimated cost** -- calculated from the token counts using published pricing (see below).
- **Quality notes** -- subjective assessment of output correctness, completeness, and adherence to project conventions.

### Pricing Reference

All cost calculations use the following rates (verified 2026-12-22):

| Model | Input (per 1M tokens) | Output (per 1M tokens) | Cache Hit (per 1M tokens) |
|-------|:---------------------:|:----------------------:|:-------------------------:|
| Opus 5.6 (current) | $4.00 | $20.00 | $0.20 |
| Opus 5.5 (legacy) | $4.00 | $20.00 | $0.20 |
| Opus 5 (legacy) | $5.00 | $25.00 | $0.50 |
| Opus 4.8 (legacy) | $5.00 | $25.00 | $0.50 |
| Opus 4.7 (legacy) | $5.00 | $25.00 | $0.50 |
| Opus 4.6 (legacy) | $5.00 | $25.00 | $0.50 |
| Sonnet 5.6 (current) | $2.00 | $10.00 | $0.10 |
| Sonnet 5.5 (legacy) | $2.00 | $10.00 | $0.10 |
| Sonnet 5 (legacy) | $2.00 | $10.00 | $0.20 |
| Sonnet 4.6 | $3.00 | $15.00 | $0.30 |
| Haiku 5.5 (current), prompt <= 100K tokens | $0.10 | $0.50 | $0.01 |
| Haiku 5.5 (current), prompt > 100K tokens | $0.50 | $2.50 | $0.05 |
| Haiku 4.5 (legacy) | $1.00 | $5.00 | $0.10 |

Haiku 5.5 (released 2026-10-07) is the first model priced by prompt length: each request is priced on its own, its prompt length counts cache reads and writes, and a request over 100,000 prompt tokens pays the higher row for input, cache and output alike. It uses the newer tokenizer (~30% more tokens than Haiku 4.5 for the same text) and is not benchmarked here yet; the Haiku figures in these files are Haiku 4.5.

Batch API pricing is 50% off the standard rates above. The new tokenizer used by Opus 4.7 and later (including Opus 4.8, Opus 5, Opus 5.5, Opus 5.6, Sonnet 5, Sonnet 5.5, and Sonnet 5.6) produces about 30% more tokens for the same text ([Anthropic pricing page](https://platform.claude.com/docs/en/about-claude/pricing); the [Opus 4.7 launch post](https://www.anthropic.com/news/claude-opus-4-7) put it at roughly 1.0-1.35x by content type), so expect about 30% higher absolute cost than Opus 4.6 for identical workloads at the same per-token rate. Opus 5 needs no re-baselining from Opus 4.7 or 4.8 -- they share the same tokenizer. Note that Opus 5 enables adaptive thinking by default and bills reasoning tokens as output at the normal output rate, so an untuned Opus 5 run costs more than the same work on Opus 4.8 despite the identical posted rates. Opus 5.5 is $4/$20 (20% below Opus 5) and reads cache at 0.05x base input, but thinking is always on and effort defaults to `medium`, so re-baseline rather than scaling Opus 5 figures by 0.8. Sonnet 5 is $2/$10 -- permanent, after Anthropic cancelled the increase to $3/$15 that was scheduled for 2026-09-01. Sonnet 5.5 (released 2026-09-28) costs the same $2/$10 and uses the same tokenizer as Sonnet 5 (its cache read was cut to $0.10, 0.05x base input, on 2026-10-07, half Sonnet 5's $0.20), but adaptive thinking is on by default (reasoning bills as output) and its effort levels are recalibrated, so re-run your effort sweep rather than carrying Sonnet 5 figures over. Opus 5.6 and Sonnet 5.6 (released 2026-12-21) post the same rates as Opus 5.5 and Sonnet 5.5, cache reads included; on both, thinking is always on and effort defaults to `medium`. In Anthropic's testing Sonnet 5.6 cost around 10% more than Sonnet 5.5 at default effort levels in Claude Code, and `low` effort costs less than `medium` ([prompting guide](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-sonnet-5-6), read 2026-12-22).

### What "Estimated" Means

These benchmarks are **estimates**, not deterministic measurements. Every Claude Code session varies depending on:

- Exact prompt wording and follow-up turns
- Size and complexity of the codebase being worked on
- Contents of CLAUDE.md and other context files
- Whether prompt caching is active (cached input tokens cost 90% less; 95% on the Opus and Sonnet 5.5 and 5.6 models, 97.5% on Fable 5.2 and Fable 5.1)
- Network conditions and retries

Each figure is one number with its formula or source, never a range. The numbers are designed to show **relative differences** between approaches rather than exact dollar amounts you will see on your bill.

### Prompt Caching Effects

Claude Code automatically caches stable content (system prompt, CLAUDE.md, earlier conversation turns) between turns. This means:

- **First turn** of a session is always the most expensive because nothing is cached yet.
- **Subsequent turns** benefit from caching -- input tokens for unchanged content cost 90% less (0.1x input) on most models, 95% less on the Opus and Sonnet 5.5 and 5.6 models (0.05x), 97.5% less on Fable 5.2 and Fable 5.1 (0.025x) ([prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)).
- The benchmarks below show **pre-cache** token counts (worst case). Your actual costs will often be lower due to caching, especially in longer sessions.
- Strategies that keep content stable between turns (like a well-structured CLAUDE.md) benefit more from caching than strategies that change context frequently.

---

## Methodology

### Where the Numbers Come From

Each file states its evidence at the top. The task, model, context-size and leaderboard files predate [METHOD.md](METHOD.md), the rules this repo set on 2026-11-03 for measured runs, and none of the files below was run under it (Compact Flags is a deterministic character count and Delegation Break-Even a computation, not model runs); a number measured under it will say so.

| File | Token counts | Dollar figures |
|------|--------------|----------------|
| [Task Comparison](task-comparison.md) | Unsourced: no run log or raw data is kept in this repo | Computed with the no-cache formula below |
| [Model Comparison](model-comparison.md) | Labelled as measured on Opus 4.6, Sonnet 4.6 and Haiku 4.5; no run log or raw data is kept in this repo | Computed with the no-cache formula below |
| [Leaderboard](leaderboard.md) | Self-reported by the submitter; no run log is kept in this repo | As submitted, not recomputed |
| [Context Size Impact](context-size-impact.md) | Computed from this repo's calculator defaults; Benchmark 1's session totals are simulated (see its note) | Cache-aware formula below, except Benchmark 2's pre-cache file-read tables, which say so |
| [Compact Flags](search-ladder.md) | Exact character counts from a script at a pinned commit | None |
| [Delegation Break-Even](delegation-breakeven.md) | Illustrative inputs, stated in the file | Cache-aware formula in the file |

### How the Scenarios Are Built

1. **Task definition** -- Each benchmark scenario starts with a clearly described development task (e.g., "Add a React button component with tests").
2. **Environment setup** -- A representative codebase is used (React + TypeScript for frontend tasks, Node.js for backend tasks, Python for ML tasks).
3. **Configurations** -- Each scenario compares configurations for the same task (e.g., with/without CLAUDE.md optimization, with different models). No run log is kept for these comparisons, so they cannot be re-checked as repeated runs; the evidence table above says what each file's numbers rest on.
4. **Cost calculation** -- By file:
   - **No-cache** (task-comparison.md, model-comparison.md): `cost = input_tokens / 1M x input_rate + output_tokens / 1M x output_rate`. Every input token is priced as fresh input, so this is the pre-cache worst case (see [Prompt Caching Effects](#prompt-caching-effects)). Check: task-comparison.md Scenario 1, unoptimized, is 82,400 x $3 + 8,200 x $15 per 1M = $0.37 on Sonnet 4.6.
   - **Cache-aware** (context-size-impact.md from Benchmark 3 on and its Benchmark 1 CLAUDE.md overhead table; delegation-breakeven.md): turn 1 writes the whole prompt to cache at the 5-minute write rate (1.25x input); every later turn reads the previous prompt at the model's cache-hit rate and writes only the new tokens at the write rate; output bills at the output rate. This is how Claude Code bills a session, and how claude-rate and the calculator price one.
5. **Quality assessment** -- Output is reviewed for correctness, completeness, style adherence, and whether follow-up turns were needed to fix issues. The ratings are subjective.

### Assumptions

- **Session length**: Unless otherwise stated, benchmarks assume a single-task session (Claude Code launched, task completed, session ended).
- **CLAUDE.md size**: The "optimized" baseline uses the Standard template (~100 lines, counted as ~700 tokens in these runs; the current template measures ~1,200 tokens with tiktoken cl100k_base). The "unoptimized" baseline uses a bloated CLAUDE.md (~300 lines, counted as ~2,100 tokens).
- **Codebase size**: A medium-sized project (~50 files, ~15,000 lines of code) unless noted otherwise.
- **Turns**: A "turn" is one user message + one Claude response (which may include multiple tool calls).

### Limitations

- Results vary across codebases, prompt styles, and Claude model versions.
- Token counts can shift as Anthropic updates models and Claude Code internals.
- Quality ratings are subjective -- your team's standards may differ.
- Prompt caching makes real-world costs lower than raw token counts suggest, but caching behavior is not fully deterministic.

---

## Benchmark Files

| File | Question Answered |
|------|-------------------|
| [Task Comparison](task-comparison.md) | How much do I save by applying optimization strategies to common tasks? |
| [Model Comparison](model-comparison.md) | Which model gives the best cost-to-quality ratio for each task type? |
| [Context Size Impact](context-size-impact.md) | How much does CLAUDE.md size and file reading affect my costs over a session? |
| [Compact Flags](search-ladder.md) | How many characters do git's compact flags save on one repo, and when does the inline cap decide instead? |
| [Delegation Break-Even](delegation-breakeven.md) | When does a subagent cost less than reading on the main thread? |
| [Method](METHOD.md) and the [cost-mode harness](cost-mode-eval/README.md) | How will a measured run be taken and published? The harness is built; nothing has been run and no result is committed |

---

## Measure a Change Yourself

The files above compare approaches on paper. To see what one change did on your own work, compare two windows of your own transcripts with `claude-rate` (claude-rate 0.4.0 or later):

1. At the end of a normal week, run `claude-rate --usage 7 --history ~/cost-history`. `--history` is opt-in: it writes a snapshot of aggregates only (no paths or project names) into that directory.
2. Make **one** change: a trimmed CLAUDE.md, a cheaper subagent model, a different cache TTL.
3. A week later, run the same command. It compares the new window with the newest earlier snapshot and prints the differences neutrally. It marks the pair incomparable when the window length or snapshot format differs, and partial when transcript cleanup has already deleted part of the window, the pricing date changed or a different claude-rate version wrote one of the snapshots.

Read the deltas as one machine, list price, and everything else that changed that week too (different tasks, a new model version). A delta measures how the two weeks differed, not what the change caused.

---

## Contributing Your Own Benchmarks

We welcome community benchmark submissions. Your real-world data makes these estimates more accurate.

### How to Contribute

1. **Pick a scenario** -- either reproduce an existing benchmark or define a new one.
2. **Record your data** -- run the task and capture:
   - Token counts (use `/usage` in Claude Code or check the API response)
   - Model used
   - CLAUDE.md size (line count and approximate token count)
   - Number of turns to complete the task
   - Brief quality assessment
3. **Submit a PR or issue** -- use the [Benchmark Result](../.github/ISSUE_TEMPLATE/benchmark-result.md) issue template, or open a PR adding your data to the relevant benchmark file.

### Benchmark Submission Format

When submitting results, please include:

```markdown
### [Your Scenario Name]

**Environment:**
- Model: [Fable 5.2 / Opus 5.6 / Sonnet 5.6 / Haiku 5.5 / Fable 5.1 / Opus 5.5 / Sonnet 5.5 / Opus 5 / Sonnet 5 / Opus 4.8 / Opus 4.7 / Opus 4.6 / Sonnet 4.6 / Haiku 4.5 (legacy)]
- CLAUDE.md: [line count] lines (~[token count] tokens)
- Codebase: [language/framework], [approximate size]
- Date: [YYYY-MM-DD]

**Results:**
| Metric | Value |
|--------|-------|
| Turns to complete | X |
| Input tokens (total) | X,XXX |
| Output tokens (total) | X,XXX |
| Estimated cost | $X.XX |
| Quality (1-5) | X |

**Notes:**
[Any observations about the run -- retries needed, quality issues, caching effects, etc.]
```

### Guidelines for Good Benchmarks

- **Be specific** -- "Add a React form with validation" is better than "build a feature."
- **Report failures** -- if the task required retries or manual correction, note that. Failed attempts are still valuable data.
- **Include your CLAUDE.md** -- or at least its line count and a summary of its sections. This is a major variable.
- **Run multiple times if possible** -- variance between runs helps calibrate estimates.
- **Note your Claude Code version** -- found via `claude --version`. Model behavior can change between releases.

---

## Interpreting the Numbers

### Cost Estimates Are Directional

The primary value of these benchmarks is **relative comparison**, not absolute cost prediction. If benchmark A costs $0.12 and benchmark B costs $0.04, the takeaway is that B's approach is roughly 3x cheaper -- not that you will pay exactly $0.12 or $0.04.

### When to Optimize

Not every session needs optimization. Use these benchmarks to identify your highest-impact changes:

- If you run 50+ turns per session, **context size optimization** has the biggest payoff.
- If you use Opus for everything, **model selection** is your biggest lever.
- If you frequently do simple tasks (renames, formatting, small fixes), **switching to Haiku 5.5** for those tasks cuts the bill by their share of spend times 95% (from Sonnet 5.6) or 97.5% (from Opus 5.6): moving 30% of spend saves 28.5% or 29% (computed from the per-token rates above, prompts up to 100K tokens: 1 - 0.10/2 = 0.95, 1 - 0.10/4 = 0.975).

### Cost vs. Quality Tradeoffs

Some optimizations reduce cost at the expense of quality or developer experience. The benchmarks note these tradeoffs explicitly. For example:

- Haiku 5.5 is 40x cheaper per token than Opus 5.6 up to 100K prompt tokens and 8x above (legacy Haiku 4.5: 4x), but Haiku struggles with complex architectural reasoning (measured on Haiku 4.5).
- A minimal CLAUDE.md saves tokens but may require more follow-up turns to correct style violations.
- Subagent delegation reduces main context bloat but adds overhead for simple tasks.

Choose the combination that fits your budget and quality bar.
