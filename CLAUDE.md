# CLAUDE.md - claude-cost-optimizer

> Stacks on the workspace root `CLAUDE.md`, which loads by itself. Only what the code does not show.

An installable Claude Code skill plus the docs, tools and site around cutting Claude Code costs. Install: `npx skills add Sagargupta16/claude-cost-optimizer`.

## Run and check

```
python scripts/check-pricing-sync.py .
python scripts/check-rate-values.py .
python scripts/check-links.py .
python -m unittest discover -s tools/claude-rate/tests
python -m unittest discover -s scripts/tests
python scripts/eval-output-filter.py --strict
npm test --prefix site
```

`check-pricing-sync.py` and `check-links.py` also walk the gitignored `.scratch/`, so old scratch files fail them locally but not in CI. Every run of `benchmarks/cost-mode-eval/` is a billed model call.

## Not visible in the code

- `skills/cost-mode/SKILL.md` is the source of truth. `plugins/cost-mode/skills/cost-mode/SKILL.md` is a copy kept by hand that no check compares.
- `benchmarks/METHOD.md` sets the rules for any measured number.
- The site deploys to GitHub Pages on a push to `main` that touches `site/**`.
- After a tool is added or moved, re-render `docs/diagrams/toolkit.yaml`; after the pricing source, a rate copy, distribution or a CI check changes, re-render `build.yaml`.
- `docs/assets/terminal-demo.svg` is real `rate.py .` output from `scripts/render-terminal-demo.py`; re-run it after a rate or rubric change. `scripts/capture-screenshots.py` makes the README screenshots and social preview.
- `docs/readme/*.svg` (the two README pictures) come from `scripts/build_pictures.py`: never edit them, re-run it after a rate, `SKILL.md` or worked-example change.
- `claude-rate` and `mcp-cost-server` are not on PyPI or npm (checked 2026-12-29). `release-tools.yml` publishes them on `claude-rate-v*` and `mcp-cost-server-v*` tags once each registry trusts the workflow (`tools/README.md`, "Releasing").
- `.claude/settings.json` runs this repo's own `hooks/` (budget caps, cost log, session summary) in every session here; the other hooks are opt-in through `hooks/settings-example.json`.

## Writing and code

- Plain, direct language. Every cost claim carries an expected saving and its evidence; no vague ranges.
- Code examples are copy-pasteable and tested.
- Python tools target 3.10+, standard library only (plus tiktoken in `token-estimator`), with argparse, a shebang and docstrings.

## Pricing data

Rates, model IDs, context windows, cache behaviour and retirement dates live in [`docs/pricing-data.md`](docs/pricing-data.md), the source of truth. Read it before changing any rate or model list.

Verified **2026-12-22**. The facts most often got wrong:

- **Fable 5.2 ($8/$40) is the current Fable**; Fable 5.1 ($10/$50) is legacy.
- **Opus 5.6 ($4/$20) is the current Opus flagship**; Opus 5.5 (same rates) and Opus 5 ($5/$25) are legacy.
- **Sonnet 5.6 ($2/$10) is the current Sonnet flagship**; Sonnet 5.5 (same rates) is legacy. Sonnet 5 also
  has $2/$10, permanently, but its cache read is $0.20, not $0.10.
- **Haiku 5.5 is priced by prompt length**: $0.10/$0.50 up to 100,000 prompt tokens (cache reads
  and writes count), $0.50/$2.50 above, on the whole request. Never quote one Haiku 5.5 rate.
- **Cache hit has three multipliers: 0.1x base input, except the Fable and Mythos 5.1 and 5.2 models (0.025x)
  and the Opus and Sonnet 5.5 and 5.6 models (0.05x).** Never derive a cache rate as `input * 0.1`; read the per-model rate.
- **Session estimates are cache-aware.** The calculator, repo analyzer, claude-rate and the MCP server
  bill each turn the way Claude Code caches: the previous request is a cache read, only the new part a
  5-minute write (1.25x); turn 1 writes everything. Never reintroduce a flat "70% cache hit" rate.
- **The 4.7+ tokenizer makes about 30% more tokens** (pricing page); every such model uses 1.3.
  Sonnet 4.6 and earlier use the old tokenizer. Opus 4.5 cut $15/$75 to $5/$25, so Opus 5.5 is not
  the first Opus price cut.
- **Plan names**: Free, Pro, Max ($100, was "Max 5x"), Ultra ($200, was "Max 20x"; 10x Pro
  weekly, no 5-hour limit when verified), Team, Enterprise. "Extra usage" is now "usage credits".
- **Google Cloud names**: Anthropic's docs say "Claude Models on Google Cloud (Google managed)" for what
  was Vertex AI, plus "(Anthropic managed)". Keep env var names like `CLAUDE_CODE_USE_VERTEX`.
- **Hooks**: `Stop` fires every turn, `SessionEnd` once; a message for the user goes in `systemMessage`.
- **Auto-compact default is near 400K** on current 1M models, not 967K; `/autocompact 1M` restores it.
  The graders still count any `autoCompactWindow` under 1,000,000.
- **Drift alarm**: the weekly `pricing-drift.yml` runs `scripts/check-live-pricing.py` and opens or updates a
  "Live pricing drift" issue when `rate.py` and the live pricing page differ.

After a rate change, update every file in the sync checklist at the end of that doc, then run the checks above.
