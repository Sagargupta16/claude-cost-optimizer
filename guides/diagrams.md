# Visual Optimization Diagrams

Mermaid flowcharts for key cost optimization decisions. These render natively on GitHub.

---

## Table of Contents

- [Claude Model Family](#claude-model-family)
- [Model Selection Decision Tree](#model-selection-decision-tree)
- [Session Cost Optimization Flowchart](#session-cost-optimization-flowchart)
- [Cost Tier Strategy Map](#cost-tier-strategy-map)
- [Pricing Modifier Stack](#pricing-modifier-stack)

---

## Claude Model Family

The current Claude model lineup, their positioning, and cost tiers. Mythos 5 is the limited-availability sibling of Fable 5 -- same specs and price, no safety classifiers -- Mythos 5.1 is the sibling of Fable 5.1 (same specs, price and $0.25 cache read), and Mythos 5.2 is the sibling of Fable 5.2 (same capabilities and prices, including the $0.20 cache read and $16 / $80 Fast Mode; not on Claude Platform on AWS) ([what's new in Fable 5.2](https://platform.claude.com/docs/en/models/fable-5-2/whats-new-fable-5-2), read 2026-11-10). Both require verification through Anthropic's verification programs, such as the Cyber Verification Program, which Anthropic expanded on 2026-10-06 into Defense Access, Red Team Access and Specialized Access tiers; members of [Project Glasswing](https://www.anthropic.com/glasswing) moved to Specialized Access ([announcement](https://www.anthropic.com/news/cyber-verification-program), [Mythos 5.1](https://platform.claude.com/docs/en/models/mythos-5-1/overview) and [Mythos 5](https://platform.claude.com/docs/en/models/mythos-5/overview) model pages, read 2026-11-01).

> **Fable 5.2** (`claude-fable-5-2`, released 2026-11-09) is the most capable widely released model, at $8 / $40 -- 20% below Fable 5.1 on every rate and 2x Opus 5.6 and 5.5 (Fable 5.1 was 2.5x). It reads cache at $0.20 (0.025x), the same dollar rate as Opus 5.6, caches from 512 tokens and has Fast Mode at $16 / $80. Anthropic still says to start with an Opus model, now Opus 5.6, and move to Fable 5.2 when evals on Opus at higher effort fall short. Fable 5.1 moved to legacy (still available, not deprecated) ([what's new in Fable 5.2](https://platform.claude.com/docs/en/models/fable-5-2/whats-new-fable-5-2), [models overview](https://platform.claude.com/docs/en/about-claude/models/overview), [pricing page](https://platform.claude.com/docs/en/about-claude/pricing), read 2026-11-10).
>
> **Opus 5.6** (`claude-opus-5-6`, released 2026-12-21) is the Opus flagship and Anthropic's recommended starting model for most workloads, at $4 / $20, the same as Opus 5.5 on every rate. It reads cache at $0.20 (0.05x), has always-on thinking at default effort `medium`, and is not on Bedrock's `bedrock-mantle` endpoint yet. Opus 5.5 moved to legacy (Active, not deprecated). Fast Mode is Fable 5.2 and Mythos 5.2 ($16 / $80), Opus 5.5 ($8 / $40, generally available), Opus 5 ($10 / $50, research preview) and, on Google Cloud only, Opus 5.6 ($8 / $40), each at 2x its own base; Opus 4.8's was removed on 2026-11-30 ([fast mode docs](https://platform.claude.com/docs/en/build-with-claude/fast-mode), [pricing page](https://platform.claude.com/docs/en/about-claude/pricing), read 2026-12-22). Mythos Preview is **deprecated** -- retirement to be announced.
>
> **Sonnet 5.6** (`claude-sonnet-5-6`, released 2026-12-21) is the Sonnet flagship at Sonnet 5.5's rates, with always-on thinking at default effort `medium`; in Anthropic's testing it cost around 10% more than Sonnet 5.5 at default effort levels in Claude Code ([prompting guide](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-sonnet-5-6), read 2026-12-22). Sonnet 4.5 was retired on the Claude API on 2026-11-30 (Bedrock still serves it).
>
> **Sonnet 5.5** (`claude-sonnet-5-5`, released 2026-09-28; legacy since Sonnet 5.6) is at Sonnet 5's $2 / $10, with the same cache writes and tokenizer, a 512-token cache floor (Sonnet 5 was 1,024) and no Fast Mode. Since 2026-10-07 it reads cache at $0.10 (0.05x), half Sonnet 5's $0.20. Sonnet 5 moved to legacy.
>
> **Haiku 5.5** (`claude-haiku-5-5`, released 2026-10-07) is the current Haiku and the first model priced by prompt length: $0.10 / $0.50 up to 100K prompt tokens, $0.50 / $2.50 for the whole request above (cache reads and writes count toward the 100K). 1M context, 128K output, 512-token cache floor, adaptive thinking (default effort `medium`), no Fast Mode. Haiku 4.5 moved to legacy.

```mermaid
flowchart TB
    subgraph GA["Generally Available"]
        direction TB
        fable52["Fable 5.2 (most capable)<br/>$8 / $40 per 1M<br/>Cache reads $0.20 (0.025x)<br/>Always-on adaptive thinking · Fast Mode $16 / $80"]
        fable5["Fable 5.1 / Fable 5 (legacy)<br/>$10 / $50 per 1M<br/>Cache reads $0.25 (5.1) / $1.00 (5)<br/>Superseded by Fable 5.2 · No Fast Mode"]
        opus56["Opus 5.6 (Opus flagship)<br/>$4 / $20 per 1M<br/>Cache reads $0.20 (0.05x)<br/>Always-on adaptive thinking · Fast Mode on Google Cloud only"]
        opus55["Opus 5.5 (legacy)<br/>$4 / $20 per 1M<br/>Cache reads $0.20 (0.05x)<br/>Always-on adaptive thinking · Fast Mode $8 / $40"]
        opus5["Opus 5 (legacy)<br/>$5 / $25 per 1M<br/>1M context · 128K output<br/>Thinking ON by default · Fast Mode (research preview)"]
        opus8["Opus 4.8 (legacy)<br/>$5 / $25 per 1M<br/>1M context · 128K output<br/>Adaptive thinking · Fast Mode removed"]
        opus7["Opus 4.7 (legacy)<br/>$5 / $25 per 1M<br/>1M context · 128K output<br/>Adaptive thinking · Fast Mode removed"]
        opus6["Opus 4.6 (legacy)<br/>$5 / $25 per 1M<br/>1M context · 128K output<br/>Extended + adaptive · Fast Mode removed"]
        opus45["Opus 4.5 (deprecated)<br/>$5 / $25 per 1M<br/>200K context · 64K output<br/>Extended thinking · Retires 2027-01-22"]
        sonnet56["Sonnet 5.6 (safe default)<br/>$2 / $10 per 1M<br/>50% cheaper per token than Opus 5.6<br/>Cache reads $0.10 (0.05x)<br/>Always-on adaptive thinking · No Fast Mode"]
        sonnet55["Sonnet 5.5 (legacy)<br/>$2 / $10 per 1M<br/>Cache reads $0.10 (0.05x)<br/>Adaptive thinking · No Fast Mode"]
        sonnet5["Sonnet 5 (legacy)<br/>$2 / $10 per 1M<br/>Superseded by Sonnet 5.6<br/>Extended + adaptive thinking"]
        sonnet["Sonnet 4.6<br/>$3 / $15 per 1M<br/>1M context · 64K output<br/>Extended + adaptive thinking"]
        sonnet45["Sonnet 4.5 (retired on Claude API)<br/>$3 / $15 per 1M<br/>200K context · 64K output<br/>Extended thinking · Still on Bedrock"]
        haiku55["Haiku 5.5 (budget)<br/>$0.10 / $0.50 per 1M up to 100K prompt tokens<br/>$0.50 / $2.50 per 1M above 100K<br/>1M context · 128K output · No Fast Mode"]
        haiku["Haiku 4.5 (legacy)<br/>$1 / $5 per 1M<br/>200K context · 64K output<br/>Extended thinking · Superseded by Haiku 5.5"]
    end

    subgraph RP["Limited Availability (verification required)"]
        direction TB
        mythos5["Mythos 5<br/>$10 / $50 per 1M<br/>Fable 5 without safety classifiers<br/>Verified customers only (Cyber Verification Program)"]
        mythos["Mythos Preview<br/>Deprecated, no retirement date<br/>Migrate to Mythos 5"]
    end

    classDef flagship fill:#f4d0e0,stroke:#c94a7a,stroke-width:2px,color:#222
    classDef snapshot fill:#f4e0d0,stroke:#c97a4a,color:#222
    classDef default fill:#d0e8f4,stroke:#4a8ac9,stroke-width:2px,color:#222
    classDef budget fill:#d0f4d5,stroke:#4ac96a,color:#222
    classDef preview fill:#e8d0f4,stroke:#7a4ac9,color:#222

    class fable52,opus56 flagship
    class fable5,opus55,opus5,opus8,opus7,opus6,opus45,sonnet55,sonnet5,sonnet,sonnet45,haiku snapshot
    class sonnet56 default
    class haiku55 budget
    class mythos5,mythos preview
```

### Model Positioning

| Model | Access | Best For | Why Not |
|-------|--------|----------|---------|
| Fable 5.2 | **GA** (Anthropic API, Claude Platform on AWS, Bedrock, Google Cloud (Google managed, formerly Vertex AI, and Anthropic managed), Microsoft Foundry) | Demanding reasoning and long-horizon agentic work once evals on Opus at higher effort fall short; cache reads at 0.025x ($0.20, the same as Opus 5.6) | 2x Opus 5.6 pricing on input, output and cache writes; always-on thinking; forced tool use returns 400; editing earlier turns invalidates thinking blocks on every account (keep history append-only); 30-day data retention required; Fast Mode is 2x again ($16/$80) |
| Fable 5.1 | GA (legacy; still available, not deprecated) | Prompts pinned to this snapshot (`/model claude-fable-5-1` in Claude Code) | Fable 5.2 is 20% cheaper on every rate ($8/$40 and a $0.20 cache read vs $10/$50 and $0.25) and adds Fast Mode; no Fast Mode; no Priority Tier |
| Fable 5 | GA (legacy) | Prompts pinned to this snapshot | Same $10/$50 as 5.1 but 4x costlier cache reads ($1.00 vs $0.25), 5x Fable 5.2's ($1.00 vs $0.20) -- migrating is strictly cheaper |
| Opus 5.6 | **GA** (Anthropic API, Claude Platform on AWS, Bedrock `bedrock-runtime` but not Mantle yet, Google Cloud, Microsoft Foundry Hosted on Anthropic) | Anthropic's recommended starting model for most workloads: long-running agentic coding and knowledge work; cache reads at 0.05x | Thinking is always on; forced tool use returns 400; no 300K Batch output; 30-day data retention required unless eligible for zero data retention; no Fast Mode on the Claude API; no Priority Tier; earliest retirement 2027-12-21 |
| Opus 5.5 | GA (legacy; not deprecated) | Prompts tuned to this snapshot, Fast Mode on the Claude API, or 300K Batch output | Same price as Opus 5.6; earliest retirement 2027-09-22 |
| Opus 5 | GA (legacy) | Prompts tuned to this snapshot, or code that needs thinking disabled or forced `tool_choice` (both rejected by Opus 5.5) | Opus 5.6 costs 20% less ($4/$20) and reads cache at 0.05x instead of 0.1x |
| Opus 4.8 | GA (legacy) | Prompts already tuned to this snapshot; the fallback model Anthropic's refusal docs use in their examples; keeps Priority Tier, which Opus 5.5 and 5.6 lack | No cost argument to stay; its Fast Mode was removed on 2026-11-30; earliest retirement 2027-05-28 |
| Opus 4.7 | GA (legacy) | Pinned snapshots tuned to 4.7 | Fast Mode was removed: `speed: "fast"` now returns an error |
| Opus 4.6 | GA (legacy) | Workloads tuned to the older tokenizer; stable snapshot | Fast Mode was removed *silently*: the request succeeds at standard speed and standard rates |
| Opus 4.5 | **Deprecated** (retires 2027-01-22) | Pinned snapshots only; migrate to Opus 5.6 or 5.5 | 200K context (not 1M); no Fast Mode |
| Sonnet 5.6 | **GA** (Anthropic API, Claude Platform on AWS, Bedrock `bedrock-runtime` but not Mantle yet, Google Cloud, Microsoft Foundry) | Everyday development (the safe default) at Sonnet 5's input and output price, with cache reads at 0.05x ($0.10) and a 512-token cache floor | Stretched on complex architecture + long agentic runs; thinking can't be turned off; forced tool use returns 400; no 300K Batch output; no Fast Mode; earliest retirement 2027-12-21 |
| Sonnet 5.5 | GA (legacy; not deprecated) | Prompts tuned to this snapshot, `thinking: {type: "between_tools"}`, or 300K Batch output | Same rates as Sonnet 5.6; earliest retirement 2027-09-28 |
| Sonnet 5 | GA (legacy) | Prompts tuned to this snapshot, or code that sends `thinking: {type: "disabled"}` or forced `tool_choice` (both rejected by Sonnet 5.5) | Sonnet 5.5 costs the same per input and output token, reads cache at half the price ($0.10 vs $0.20) and caches from 512 tokens instead of 1,024; earliest retirement 2027-06-30 |
| Sonnet 4.6 | GA | Prompts tuned to this snapshot | Sonnet 5.6 is the current mid-tier and costs less ($2/$10 vs $3/$15) |
| Sonnet 4.5 | **Retired** on the Claude API (2026-11-30); deprecated on Bedrock | Pinned snapshots on Bedrock only; migrate to Sonnet 5.6 | 200K context (not 1M); $3/$15 vs Sonnet 5.6's $2/$10; still what `sonnet` means on Bedrock in Claude Code before v2.1.354 |
| Haiku 5.5 | **GA on every platform** (Anthropic API, Claude Platform on AWS, Bedrock, Google Cloud, Microsoft Foundry) | High-volume, latency-sensitive work: classification, extraction, routing, subagent tasks, formatting, simple edits, file lookups; $0.10/$0.50 up to 100K prompt tokens | A prompt over 100K tokens (cache reads and writes count) pays $0.50/$2.50 on the whole request; manual `budget_tokens`, non-default sampling params and prefill return 400; no Fast Mode; earliest retirement 2027-10-07 |
| Haiku 4.5 | GA (legacy) | Prompts pinned to this snapshot; what the Claude Code `haiku` alias still means outside the Anthropic API | Lacks reasoning depth for multi-file work; 200K context; 4,096-token cache floor; Haiku 5.5 is 10x cheaper per token up to 100K prompt tokens; Active, no retirement announced (its earliest date, 2026-10-15, has passed) |
| Mythos 5.2 | Verification required (Cyber Verification Program); Claude API, Bedrock, Google Cloud, Microsoft Foundry, not Claude Platform on AWS | Fable 5.2's capabilities and price (cache reads at 0.025x, Fast Mode $16/$80) for verified security work | No self-serve access; use Fable 5.2 instead |
| Mythos 5.1 | Verification required (Cyber Verification Program); legacy | Fable 5.1's specs and price (cache reads at 0.025x) for verified security work | No self-serve access; use Fable 5.2 instead |
| Mythos 5 | Verification required (Cyber Verification Program; Glasswing members moved to Specialized Access) | Fable 5's capabilities without safety classifiers (verified customers) | No self-serve access; use Fable 5.2 instead |
| Mythos Preview | **Deprecated** (retirement to be announced) | (superseded by Mythos 5) | Still functional but no longer recommended; migrate to Mythos 5 |

---

## Model Selection Decision Tree

Use this to pick the right model before starting a task. Starting with Sonnet is always a safe default.

```mermaid
flowchart TD
    A[Start: evaluate task] --> B{"Complex architecture,<br/>long agentic run, or<br/>multi-file refactor?"}
    B -- Yes --> C["Use Opus 5.6<br/>$4 / $20 per 1M"]
    B -- No --> D{"Standard feature work,<br/>code review, or<br/>writing tests?"}
    D -- Yes --> E["Use Sonnet 5.6<br/>$2 / $10 per 1M"]
    D -- No --> F{"Simple fix, formatting,<br/>boilerplate, or<br/>file lookup?"}
    F -- Yes --> G["Use Haiku 5.5<br/>$0.10 / $0.50 per 1M<br/>(prompts up to 100K tokens)"]
    F -- No --> H["Not sure?<br/>Start with Sonnet 5.6"]

    C -. "latency-critical?" .-> C2["Use Fast Mode<br/>on Opus 5.5, $8 / $40<br/>(2x rate, 2.5x OTPS)"]
    C -. "cost-sensitive?" .-> C3["Lower output_config.effort<br/>(default medium, thinking<br/>cannot be disabled)"]

    classDef flagship fill:#f4d0e0,stroke:#c94a7a,stroke-width:2px,color:#222
    classDef fast fill:#f4e0d0,stroke:#c97a4a,color:#222
    classDef mid fill:#d0e8f4,stroke:#4a8ac9,stroke-width:2px,color:#222
    classDef low fill:#d0f4d5,stroke:#4ac96a,color:#222

    class C flagship
    class C2 fast
    class C3,E,H mid
    class G low
```

### Quick Reference

| Complexity | Model | Cost (Input/Output per 1M) | Examples |
|------------|-------|:--------------------------:|----------|
| Maximum | Fable 5.2 | $8 / $40 | Hardest reasoning, longest autonomous agentic runs; cache reads at 0.025x ($0.20) |
| Maximum (Fast Mode) | Fable 5.2 | $16 / $80 | Latency-critical work that needs Fable (2x premium, up to 2.5x output tokens/sec) |
| Maximum (legacy) | Fable 5.1 | $10 / $50 | Pinned snapshots only; Fable 5.2 is 20% cheaper and has Fast Mode |
| High | Opus 5.6 | $4 / $20 | Architecture design, complex debugging, large refactors, long agentic runs; cache reads at 0.05x |
| High (Fast Mode) | Opus 5.5 | $8 / $40 | Latency-critical urgent work (2x premium, 2.5x output tokens/sec); Opus 5.6 has Fast Mode on Google Cloud only; legacy Opus 5 Fast Mode is $10 / $50 |
| High (legacy) | Opus 5.5 | $4 / $20 | Pinned snapshots, Fast Mode or 300K Batch output; same rates as Opus 5.6 |
| High (legacy) | Opus 5 / 4.8 / 4.7 / 4.6 | $5 / $25 | Pinned snapshots only; Opus 5.6 is 20% cheaper. Fast Mode is gone on 4.8 and 4.7 (errors) and 4.6 (silently runs standard) |
| Medium | Sonnet 5.6 | $2 / $10 | Feature implementation, code review, test writing; 512-token cache floor |
| Medium (legacy) | Sonnet 5.5 / Sonnet 5 | $2 / $10 | Pinned snapshots only (same input and output rates as Sonnet 5.6) |
| Low | Haiku 5.5 | $0.10 / $0.50 up to 100K prompt tokens; $0.50 / $2.50 above | Formatting, renaming, boilerplate, lookups, classification, extraction, routing, subagent tasks; 512-token cache floor |
| Low (legacy) | Haiku 4.5 | $1 / $5 | Pinned snapshots only; 200K context, 4,096-token cache floor |

> **Opus 5.6 and 5.5 caveat.** The posted rate is 20% below Opus 5, but thinking is always on and can't be disabled, and reasoning tokens bill as output. `output_config.effort` is the only control and defaults to `medium` (Opus 5 defaulted to `high`). Re-baseline after migrating: a request that omits effort thinks less than it did on Opus 5, but code that disabled thinking on Opus 5 now pays for thinking tokens. `max_tokens` caps thinking plus text combined, so raise it before running at high effort.

---

## Session Cost Optimization Flowchart

Follow this checklist at the start of every Claude Code session to minimize waste.

```mermaid
flowchart TD
    A[Start session] --> B{"CLAUDE.md<br/>over 150 lines?"}
    B -- Yes --> C["Trim CLAUDE.md<br/>under 150 lines"]
    B -- No --> D
    C --> D{"Read deny rules in<br/>permissions.deny?"}
    D -- No --> E["Add Read deny rules<br/>(node_modules, dist,<br/>lock files)"]
    D -- Yes --> F
    E --> F["Choose model<br/>by task complexity"]
    F --> G{"Task is complex?"}
    G -- Yes --> H["Use Plan Mode<br/>before coding"]
    G -- No --> I
    H --> I["Work on task"]
    I --> J["Monitor with /usage"]
    J --> K{"Context<br/>getting large?"}
    K -- Yes --> L["Run /compact"]
    K -- No --> M
    L --> M{"Starting a<br/>new task?"}
    M -- Yes --> N["Start fresh session<br/>to reset context"]
    M -- No --> J

    classDef action fill:#d0f4d5,stroke:#4ac96a,color:#222
    classDef warn fill:#f4ead0,stroke:#c9a84a,color:#222
    classDef check fill:#d0e8f4,stroke:#4a8ac9,color:#222

    class A,F,I,J check
    class C,E,H,L,N action
```

### Key Checkpoints

1. **CLAUDE.md size** -- Every line loads on every turn. Keep it under 150 lines to avoid recurring token waste.
2. **File-read exclusions** -- `Read(...)` rules under `permissions.deny` in `.claude/settings.json` keep Claude's file tools out of large generated or vendored files. (A `.claudeignore` file has no effect in Claude Code; move any patterns you put there into Read deny rules. A Read deny also blocks Edit and Write on that path, but it does not cover commands that read without naming a file, such as `grep -r pattern .`; [permissions docs](https://code.claude.com/docs/en/permissions), read 2026-11-01.)
3. **Model selection** -- Match model to task complexity (see decision tree above).
4. **Plan Mode** -- For complex tasks, plan first to avoid expensive iterative dead ends.
5. **/compact** -- Summarizes conversation history to reduce context size mid-session.
6. **Fresh sessions** -- New tasks should get new sessions. Stale context from prior tasks is pure waste.

---

## Cost Tier Strategy Map

Which strategies matter most depends on your monthly spend. Focus on high-impact changes first.

```mermaid
flowchart TD
    A[Monthly Claude Code spend] --> B{"Less than<br/>$50 / month?"}
    B -- Yes --> T1
    B -- No --> D{"$50 to<br/>$200 / month?"}
    D -- Yes --> T2
    D -- No --> T3

    subgraph T1["Tier 1: Basics"]
        direction TB
        C1["Select models by task complexity"]
        C2["Trim CLAUDE.md under 150 lines"]
        C3["Use /compact when context grows"]
    end

    subgraph T2["Tier 2: Intermediate"]
        direction TB
        E1["Everything in Tier 1"]
        E2["Add Read deny rules to all projects"]
        E3["Delegate searches to subagents"]
        E4["Build /compact + Plan Mode habits"]
    end

    subgraph T3["Tier 3: Full Optimization"]
        direction TB
        F1["Everything in Tiers 1 and 2"]
        F2["Set per-developer budgets"]
        F3["Run claude-rate --usage --by session weekly"]
        F4["Use token estimator on large prompts"]
        F5["Evaluate Batch API for bulk work"]
    end

    classDef tier1 fill:#d0f4d5,stroke:#4ac96a,color:#222
    classDef tier2 fill:#f4ead0,stroke:#c9a84a,color:#222
    classDef tier3 fill:#f4d0d0,stroke:#c94a4a,color:#222

    class T1 tier1
    class T2 tier2
    class T3 tier3
```

### Strategy Summary by Tier

| Tier | Monthly Spend | Focus Areas | Published number |
|------|:------------:|-------------|:----------------:|
| 1 - Basics | < $50 | Model selection, CLAUDE.md trimming, /compact | Haiku 5.5 at 1/40 of Opus 5.6 per token |
| 2 - Intermediate | $50-200 | Add Read deny rules, subagents, Plan Mode habits | No published figure |
| 3 - Full Optimization | > $200 | Team budgets, `claude-rate --usage --by session`, token estimator, Batch API | Batch 50% off |

No one has published a combined saving for any tier. The two numbers above are list prices from [Anthropic's pricing page](https://platform.claude.com/docs/en/about-claude/pricing): Haiku 5.5 $0.10/$0.50 vs Opus 5.6 $4/$20 per 1M tokens on prompts up to 100K (8x above), and Batch at 50% off input and output. Each applies only to the spend it touches; measure your own before and after with `/usage`.

---

## Pricing Modifier Stack

How the various multipliers combine on top of the base $/MTok rate. Each modifier stacks multiplicatively.

```mermaid
flowchart LR
    base["Base rate<br/>Opus 5.6 $4 / $20"] --> cache{"Cache hit<br/>or write?"}

    cache -- "Cache read hit" --> cacheRead["× 0.05 on Opus and<br/>Sonnet 5.6 / 5.5<br/>(× 0.1 most models,<br/>× 0.025 Fable and<br/>Mythos 5.2 / 5.1)"]
    cache -- "5-min write" --> write5m["× 1.25"]
    cache -- "1-hour write" --> write1h["× 2.0"]
    cache -- "No cache" --> normal["× 1.0"]

    cacheRead --> batch{"Batch API?"}
    write5m --> batch
    write1h --> batch
    normal --> batch

    batch -- "Yes" --> batchYes["× 0.5<br/>(50% off)"]
    batch -- "No" --> batchNo["× 1.0"]

    batchYes --> region{"Platform /<br/>region?"}
    batchNo --> region

    region -- "Global / API" --> regGlobal["× 1.0"]
    region -- "Regional endpoint" --> regRegional["× 1.1<br/>(+10%)"]
    region -- "US-only data<br/>residency" --> regData["× 1.1<br/>(+10%)"]

    regGlobal --> fast{"Fast Mode?<br/>(Fable 5.2, Mythos 5.2,<br/>Opus 5.5, Opus 5;<br/>Opus 5.6 on Google Cloud)"}
    regRegional --> fast
    regData --> fast

    fast -- "Yes (Fable 5.2 / Mythos 5.2 / Opus 5.6 / 5.5 / 5)" --> fastYes["× 2<br/>(up to 2.5x OTPS)"]
    fast -- "Opus 4.8 / 4.7" --> fastErr["Error<br/>(Fast Mode removed)"]
    fast -- "Opus 4.6" --> fastSilent["× 1.0<br/>(silently standard)"]
    fast -- "No" --> fastNo["× 1.0"]

    fastYes --> final["Final $/MTok"]
    fastSilent --> final
    fastNo --> final

    classDef discount fill:#d0f4d5,stroke:#4ac96a,color:#222
    classDef premium fill:#f4ead0,stroke:#c9a84a,color:#222
    classDef expensive fill:#f4d0d0,stroke:#c94a4a,color:#222
    classDef result fill:#d0e8f4,stroke:#4a8ac9,stroke-width:2px,color:#222

    class cacheRead,batchYes discount
    class write5m,write1h,regRegional,regData premium
    class fastYes,fastErr expensive
    class final result
```

### Stacking Examples (Opus 5.6 or 5.5 input at $4/MTok base)

Both have the same rates. The Fast Mode rows apply to Opus 5.5 on the Claude API; Opus 5.6 has Fast Mode on Google Cloud only, where Google sets the price on the Google-managed offering.

| Scenario | Calculation | Effective rate |
|----------|-------------|---------------:|
| Standard API call | $4 × 1 | $4.00 |
| Cache read hit | $4 × 0.05 | $0.20 |
| Batch API | $4 × 0.5 | $2.00 |
| Batch + cache read | $4 × 0.5 × 0.05 | $0.10 |
| Regional endpoint on Bedrock | $4 × 1.1 | $4.40 |
| Regional + data residency | $4 × 1.1 × 1.1 | $4.84 |
| Fast Mode (Opus 5.5) | $4 × 2 | $8.00 |
| Fast Mode + cache read | $4 × 2 × 0.05 | $0.40 |
| Fast Mode + 5m cache write | $4 × 2 × 1.25 | $10.00 |
| Fast Mode + 1h cache write | $4 × 2 × 2 | $16.00 |
| Fast Mode + data residency | $4 × 2 × 1.1 | $8.80 |

On legacy Opus 5 ($5 base, 0.1x cache hits) the same rows are $5.00, $0.50, $2.50, $0.25, $5.50, $6.05, $10.00, $1.00, $12.50, $20.00 and $11.00. On Fable 5.2 ($8 base, 0.025x cache hits) they are $8.00, $0.20, $4.00, $0.10, $8.80, $9.68, $16.00, $0.40, $20.00, $32.00 and $17.60 (computed with the same multipliers, for example $8 × 2 × 0.025 = $0.40).

> **Notes**:
> - Fast Mode is now a **flat 2x on Fable 5.2, Mythos 5.2, Opus 5.6, Opus 5.5 and Opus 5** -- $16 / $80 on Fable 5.2 and Mythos 5.2, $8 / $40 on Opus 5.6 (Google Cloud only) and 5.5, $10 / $50 on Opus 5. The old 6x tier ($30 / $150 on Opus 4.7 and 4.6) no longer exists: `speed: "fast"` returns an error on Opus 4.8 (since 2026-11-30) and Opus 4.7, and Opus 4.6 accepts it but silently runs at standard speed and standard rates. Check `usage.speed` in the response -- if it comes back `"standard"`, you did not get Fast Mode.
> - Fast Mode **cannot** combine with Batch API or Priority Tier.
> - Switching between Fast and Standard speeds invalidates the prompt cache (different speed prefixes don't share cache).
> - Cache-write/hit multipliers DO stack on top of Fast Mode rates.
> - Data residency (`inference_geo: "us"`) only applies to Opus 4.6, Sonnet 4.6, and all later models (Opus 5, Opus 5.5, Opus 5.6, Sonnet 5.5, Sonnet 5.6 and Haiku 5.5 included) on the Anthropic API, Claude Platform on AWS and Google Cloud (Anthropic managed); on Microsoft Foundry the same 1.1x applies to the US Data Zone Standard deployment type, and Bedrock and Google Cloud (Google managed) have their own regional pricing ([pricing page](https://platform.claude.com/docs/en/about-claude/pricing#data-residency-pricing), read 2026-12-22). Earlier models error if the parameter is set.
> - **Haiku 5.5's base rate itself depends on prompt length**: $0.10 / $0.50 up to 100K prompt tokens, $0.50 / $2.50 above, with cache reads and writes counted toward the 100K. Every multiplier in the stack applies to the request's own tier (cache hit $0.01 or $0.05; Batch $0.05 / $0.25 or $0.25 / $1.25; regional $0.11 / $0.55 or $0.55 / $2.75).
> - **Not shown on the diagram:** extended thinking has no multiplier -- reasoning tokens simply bill as output at the normal rate. On Opus 5.6 and 5.5 thinking is always on and cannot be disabled, so code that disabled thinking on Opus 5 now bills thinking tokens as output.

### Minimum Cacheable Prompt Length

A `cache_control` block below the model's floor is **silently ignored**. No error, no `cache_creation_input_tokens`, full input price on every turn.

| Model | Minimum cacheable prompt |
|-------|-------------------------:|
| Opus 5.6 | 512 tokens |
| Opus 5.5 (legacy) | 512 tokens |
| Opus 5 (legacy) | 512 tokens |
| Fable 5.2 / Mythos 5.2 | 512 tokens |
| Fable 5.1 / Mythos 5.1 (legacy) | 512 tokens |
| Fable 5 / Mythos 5 (legacy) | 512 tokens |
| Opus 4.8 | 1,024 tokens |
| Opus 4.7 | 2,048 tokens |
| Opus 4.6 / Opus 4.5 | 4,096 tokens |
| Opus 4.1 | 1,024 tokens |
| Sonnet 5.6 | 512 tokens |
| Sonnet 5.5 (legacy) | 512 tokens |
| Sonnet 5 (legacy) / 4.6 / 4.5 | 1,024 tokens |
| Haiku 5.5 | 512 tokens |
| Haiku 4.5 (legacy) | 4,096 tokens |

Size your cached prefix against the **highest** floor you route to. A 2,000-token prefix caches on Fable 5.2, Opus 5.6, Sonnet 5.6 and Haiku 5.5 but not on legacy Haiku 4.5, so a Haiku tier still pinned to Haiku 4.5 (the Claude Code `haiku` alias on Claude Platform on AWS, Bedrock, Google Cloud and Foundry) can quietly pay full price while your Opus tier looks fine.

---

## Related Guides

- [Model Selection](03-model-selection.md) -- Detailed model comparison with cost-per-task data
- [Context Optimization](02-context-optimization.md) -- CLAUDE.md trimming and file-read exclusions
- [Workflow Patterns](04-workflow-patterns.md) -- Plan Mode, subagents, and /compact usage
- [Team Budgeting](05-team-budgeting.md) -- Per-developer budgets and ROI tracking
- [Access Methods and Pricing](06-access-methods-pricing.md) -- Platform comparison, endpoint premiums, Fast Mode
- [Speed vs Cost](11-speed-vs-cost.md) -- Free latency levers first, Fast Mode economics last
