#!/usr/bin/env python3
"""
Token Estimator for Claude Code

Estimates token count for a file or text input and calculates
cost across Claude models (Fable, Opus, Sonnet, Haiku).

Counts with tiktoken's cl100k_base, then scales the count per model: x1.3 for
the models on the Claude 4.7+ tokenizer (the pricing page's "approximately 30%
more tokens"), x1.0 for Opus 4.6, Sonnet 4.6 and Haiku 4.5. Both numbers are
estimates, not Claude token counts.

Usage:
    python estimate.py path/to/file.py
    echo "some text" | python estimate.py -
    python estimate.py path/to/CLAUDE.md --per-turn 50
    python estimate.py path/to/file.py --model opus
"""

import argparse
import os
import sys

try:
    import tiktoken
except ImportError:
    print(
        "Error: tiktoken is required. Install it with:\n  pip install tiktoken",
        file=sys.stderr,
    )
    sys.exit(1)


# Claude model pricing per 1M tokens (verified 2026-12-22; Opus 5.6 and Sonnet 5.6 released 2026-12-21)
# NOTE: 1M context on Fable 5.2/Fable 5.1/Fable 5/Opus 5.6/5.5/Opus 5/Opus 4.8/4.7/4.6/Sonnet 5.6/5.5/Sonnet 5/Sonnet 4.6
# is billed at standard rates (no long-context premium). The old "2x over 200K" pricing
# only applied to Opus 4.1 and older.
# NOTE: cache_hit has three multipliers: 0.1x input by default, 0.025x on Fable 5.2 /
# Mythos 5.2 ($0.20/MTok) and Fable 5.1 / Mythos 5.1 ($0.25/MTok), and 0.05x on Opus 5.6 and 5.5 ($0.20/MTok) and
# Sonnet 5.6 and 5.5 ($0.10/MTok). Never derive a cache rate as input * 0.1.
# NOTE: Haiku 5.5 is priced by prompt length. "long_prompt" holds the rates a
# request pays when its prompt is over "threshold" tokens; calculate_cost picks
# the tier from the size of one request, not from a multi-turn total.
# NOTE: tokenizer_overhead mirrors tokenizer_overhead in tools/claude-rate/rate.py
# (scripts/check-rate-values.py compares the two): 1.3 for models on the Claude
# 4.7+ tokenizer, 1.0 for Opus 4.6, Sonnet 4.6 and Haiku 4.5. 1.3 is the pricing
# page's "approximately 30% more tokens" applied to a cl100k count, so a scaled
# count is an estimate; every cost below is priced on round(cl100k x overhead).
MODEL_PRICING = {
    "fable": {
        "input": 8.00,
        "output": 40.00,
        "cache_hit": 0.20,
        "tokenizer_overhead": 1.3,
        "name": "Fable 5.2",
        "note": (
            "Most capable widely released model (released 2026-11-09). 2x Opus 5.6 and 5.5 pricing "
            "(Fable 5.1 was 2.5x), 20% below Fable 5.1, and cache reads are $0.20/MTok -- "
            "0.025x base input, the same rate as Opus 5.6 and 5.5. Always-on adaptive thinking; Fast "
            "Mode at 2x ($16/$80, see fast_mode_fable); no Priority Tier; Batch $4/$20. "
            "Forced tool_choice returns 400."
        ),
    },
    "fable_5_1": {
        "input": 10.00,
        "output": 50.00,
        "cache_hit": 0.25,
        "tokenizer_overhead": 1.3,
        "name": "Fable 5.1 (legacy)",
        "note": (
            "Superseded by Fable 5.2, which is 20% cheaper on every rate. Still available "
            "by id (claude-fable-5-1); not deprecated. Cache reads $0.25/MTok (0.025x). "
            "No Fast Mode; Batch $5/$25."
        ),
    },
    "fable_5": {
        "input": 10.00,
        "output": 50.00,
        "cache_hit": 1.00,
        "tokenizer_overhead": 1.3,
        "name": "Fable 5 (legacy)",
        "note": (
            "Superseded by Fable 5.1 and Fable 5.2. Cache reads cost $1.00/MTok "
            "here versus $0.25 on Fable 5.1 and $0.20 on Fable 5.2, so migrating is strictly "
            "cheaper when cached."
        ),
    },
    "opus": {
        "input": 4.00,
        "output": 20.00,
        "cache_hit": 0.20,
        "tokenizer_overhead": 1.3,
        "name": "Opus 5.6",
        "note": (
            "Anthropic's recommended starting model for most workloads (released "
            "2026-12-21). $4/$20, the same rates as Opus 5.5, with cache reads at "
            "$0.20/MTok, 0.05x base input (95% off). Adaptive thinking is always on "
            "and reasoning tokens bill as output; effort defaults to medium. Requires "
            "30-day data retention unless eligible for zero data retention. No fast "
            "mode on the Claude API (Google Cloud only). Batch $2/$10. Minimum "
            "cacheable prompt is 512 tokens."
        ),
    },
    "opus_5_5": {
        "input": 4.00,
        "output": 20.00,
        "cache_hit": 0.20,
        "tokenizer_overhead": 1.3,
        "name": "Opus 5.5 (legacy)",
        "note": (
            "Superseded by Opus 5.6 at the same rates; not deprecated (released "
            "2026-09-22). $4/$20 -- 20% below Opus 5 (Opus 4.5 made the earlier cut, "
            "$15/$75 to $5/$25) -- with cache reads at $0.20/MTok, 0.05x base input (95% off). "
            "Adaptive thinking is always on (thinking disabled and budget_tokens both "
            "return 400) and reasoning tokens bill as output; effort defaults to "
            "medium. Same tokenizer as Opus 4.7+ (about 30% more tokens than Opus "
            "4.6). Batch $2/$10. Minimum cacheable prompt is 512 tokens."
        ),
    },
    "opus_5": {
        "input": 5.00,
        "output": 25.00,
        "cache_hit": 0.50,
        "tokenizer_overhead": 1.3,
        "name": "Opus 5 (legacy)",
        "note": (
            "Previous Opus-tier flagship (GA 2026-07-24), moved to legacy by the Opus "
            "5.5 launch; Opus 5.6 and 5.5 are 20% cheaper per token. Same posted rate as Opus "
            "4.8, but thinking is ON by default and reasoning tokens bill as output, so "
            "the effective cost runs higher until you lower output_config.effort. "
            "Minimum cacheable prompt is 512 tokens."
        ),
    },
    "opus_4_8": {
        "input": 5.00,
        "output": 25.00,
        "cache_hit": 0.50,
        "tokenizer_overhead": 1.3,
        "name": "Opus 4.8 (legacy)",
        "note": (
            "Same price as Opus 5. Still the server-side fallback target for Opus 5 "
            "cyber-classifier refusals. Fast Mode was removed on 2026-11-30. "
            "Minimum cacheable prompt is 1,024 tokens."
        ),
    },
    "opus_4_7": {
        "input": 5.00,
        "output": 25.00,
        "cache_hit": 0.50,
        "tokenizer_overhead": 1.3,
        "name": "Opus 4.7 (legacy)",
    },
    "opus_4_6": {
        "input": 5.00,
        "output": 25.00,
        "cache_hit": 0.50,
        "tokenizer_overhead": 1.0,
        "name": "Opus 4.6 (legacy)",
    },
    "sonnet": {
        "input": 2.00,
        "output": 10.00,
        "cache_hit": 0.10,
        "tokenizer_overhead": 1.3,
        "name": "Sonnet 5.6",
        "note": (
            "Current Sonnet-tier flagship (released 2026-12-21). Same rates and "
            "tokenizer as Sonnet 5.5. Adaptive thinking is always on and effort "
            "defaults to medium (Sonnet 5.5: high). In Anthropic's testing it cost "
            "around 10% more than Sonnet 5.5 at default levels in Claude Code; low "
            "effort costs less than medium. Batch $1/$5."
        ),
    },
    "sonnet_5_5": {
        "input": 2.00,
        "output": 10.00,
        "cache_hit": 0.10,
        "tokenizer_overhead": 1.3,
        "name": "Sonnet 5.5 (legacy)",
        "note": (
            "Superseded by Sonnet 5.6 at the same rates; not deprecated (released "
            "2026-09-28). Same $2/$10 and "
            "tokenizer as Sonnet 5, with cache reads at $0.10 (0.05x, cut from $0.20 on "
            "2026-10-07), half Sonnet 5's; half the price of Opus 5.5. Minimum cacheable prompt drops to 512 tokens. Adaptive "
            "thinking on by default (effort defaults to high, recalibrated); thinking "
            "disabled returns 400, the lowest setting is between_tools. Batch $1/$5."
        ),
    },
    "sonnet_5": {
        "input": 2.00,
        "output": 10.00,
        "cache_hit": 0.20,
        "tokenizer_overhead": 1.3,
        "name": "Sonnet 5 (legacy)",
        "note": (
            "Previous Sonnet-tier flagship (GA 2026-06-30), moved to legacy by the "
            "Sonnet 5.5 launch at the same price. $2/$10 is the permanent standard "
            "price -- the increase to $3/$15 scheduled for 2026-09-01 was cancelled. "
            "Minimum cacheable prompt is 1,024 tokens. Batch $1/$5."
        ),
    },
    "sonnet_4_6": {
        "input": 3.00,
        "output": 15.00,
        "cache_hit": 0.30,
        "tokenizer_overhead": 1.0,
        "name": "Sonnet 4.6 (legacy)",
    },
    "haiku": {
        "input": 0.10,
        "output": 0.50,
        "cache_hit": 0.01,
        "tokenizer_overhead": 1.3,
        "name": "Haiku 5.5",
        "long_prompt": {
            "threshold": 100_000,
            "input": 0.50,
            "output": 2.50,
            "cache_hit": 0.05,
        },
        "note": (
            "Current Haiku (released 2026-10-07). Priced by prompt length: $0.10/$0.50 "
            "up to 100,000 prompt tokens, $0.50/$2.50 above, on the whole request. "
            "The tier test uses the scaled count (cl100k x 1.3, an estimate, since Haiku "
            "5.5 counts ~30% more tokens than Haiku 4.5), so treat a prompt near 100K as "
            "borderline. 1M context, 512-token cache "
            "floor, adaptive thinking (effort defaults to medium). Batch $0.05/$0.25 in "
            "the low tier."
        ),
    },
    "haiku_4_5": {
        "input": 1.00,
        "output": 5.00,
        "cache_hit": 0.10,
        "tokenizer_overhead": 1.0,
        "name": "Haiku 4.5 (legacy)",
        "note": (
            "Legacy since the Haiku 5.5 launch (not deprecated). 200K context, 4,096-token "
            "cache floor. Haiku 5.5 is 10x cheaper per token up to 100K prompt tokens."
        ),
    },
    "fast_mode": {
        "input": 8.00,
        "output": 40.00,
        "cache_hit": None,
        "tokenizer_overhead": 1.3,
        "name": "Opus 5.5 (Fast Mode)",
        "note": (
            "Generally available since 2026-10-15 (no beta header) on the Claude API, "
            "Google Cloud (Anthropic managed) and Foundry on Azure. 2x Opus 5.5's own base "
            "rate ($8/$40), which undercuts the $10/$50 Fast rate on Opus 5 "
            "(fast_mode_opus_5). Opus 5.6 has no generally available fast mode on the "
            "Claude API (Google Cloud only)."
        ),
    },
    "fast_mode_fable": {
        "input": 16.00,
        "output": 80.00,
        "cache_hit": None,
        "tokenizer_overhead": 1.3,
        "name": "Fable 5.2 (Fast Mode)",
        "note": (
            "No beta header (speed: \"fast\"). Flat 2x Fable 5.2's own base rate ($16/$80); "
            "Mythos 5.2 Fast Mode has the same rate. Claude API, Google Cloud and Foundry "
            "(as claude-fable-5-2-fast). Not available with Batch API or Priority Tier. "
            "Up to 2.5x output tokens/sec."
        ),
    },
    "fast_mode_opus_5": {
        "input": 10.00,
        "output": 50.00,
        "cache_hit": None,
        "tokenizer_overhead": 1.3,
        "name": "Opus 5 (Fast Mode)",
        "note": (
            "Research preview (beta header fast-mode-2026-02-01); Opus 4.8 Fast Mode was "
            "removed on 2026-11-30. Flat 2x standard Opus 5 rates ($10/$50), "
            "Claude API + Managed Agents. Not available with Batch API. "
            "The old 6x tier is gone: Opus 4.7 errors on speed=fast, and Opus 4.6 "
            "silently runs standard speed at standard rates."
        ),
    },
    "mythos": {
        "input": 8.00,
        "output": 40.00,
        "cache_hit": 0.20,
        "tokenizer_overhead": 1.3,
        "name": "Mythos 5.2",
        "note": (
            "Fable 5.2 for organizations verified through Anthropic's verification "
            "programs (e.g. the Cyber Verification Program): same specs and pricing, including the "
            "$0.20/MTok (0.025x) cache read and Fast Mode at $16/$80. It runs access-program "
            "safeguards, so refusals can occur. Listed for reference only. "
            "(Mythos 5.1 is the legacy $10/$50 row, mythos_5_1; Mythos 5 reads at $1.00; "
            "Mythos Preview is deprecated.)"
        ),
    },
    "mythos_5_1": {
        "input": 10.00,
        "output": 50.00,
        "cache_hit": 0.25,
        "tokenizer_overhead": 1.3,
        "name": "Mythos 5.1 (legacy)",
        "note": (
            "Fable 5.1 for verified organizations: same specs and pricing, including the "
            "$0.25/MTok (0.025x) cache read. Superseded by Mythos 5.2. Listed for reference only."
        ),
    },
}

# ANSI color codes
BOLD = "\033[1m"
DIM = "\033[2m"
GREEN = "\033[32m"
YELLOW = "\033[33m"
CYAN = "\033[36m"
RED = "\033[31m"
RESET = "\033[0m"


def supports_color() -> bool:
    """Check if the terminal supports ANSI color codes."""
    if os.getenv("NO_COLOR"):
        return False
    if os.getenv("FORCE_COLOR"):
        return True
    if not hasattr(sys.stdout, "isatty"):
        return False
    return sys.stdout.isatty()


def c(code: str, text: str) -> str:
    """Conditionally apply ANSI color code."""
    if not supports_color():
        return text
    return f"{code}{text}{RESET}"


def count_tokens(text: str) -> int:
    """Count tokens with cl100k_base: a raw count, the same for every model."""
    encoder = tiktoken.get_encoding("cl100k_base")
    return len(encoder.encode(text))


def scaled_tokens(token_count: int, model: str) -> int:
    """The cl100k count scaled to the tokenizer `model` uses (an estimate)."""
    return round(token_count * MODEL_PRICING[model]["tokenizer_overhead"])


def basis_for(model: str) -> str:
    """How a model's token count was derived, for the JSON output."""
    overhead = MODEL_PRICING[model]["tokenizer_overhead"]
    return "cl100k" if overhead == 1 else f"cl100k x {overhead:g} (estimate)"


def format_number(n: int) -> str:
    """Format a number with comma separators."""
    return f"{n:,}"


def format_cost(cost: float) -> str:
    """Format a dollar amount with appropriate precision."""
    if cost < 0.01:
        return f"${cost:.4f}"
    if cost < 1.00:
        return f"${cost:.3f}"
    return f"${cost:.2f}"


def rate_for(model: str, direction: str, prompt_tokens: int) -> float:
    """Per-1M rate a request of `prompt_tokens` pays (Haiku 5.5 has two tiers)."""
    info = MODEL_PRICING[model]
    tier = info.get("long_prompt")
    if tier and prompt_tokens > tier["threshold"]:
        return tier[direction]
    return info[direction]


def calculate_cost(
    token_count: int, model: str, direction: str = "input", prompt_tokens: int | None = None
) -> float:
    """Calculate cost for a given token count and model.

    `prompt_tokens` is the size of one request and picks the price tier on a
    tiered model; it defaults to `token_count` (a single request).
    """
    request = token_count if prompt_tokens is None else prompt_tokens
    return (token_count / 1_000_000) * rate_for(model, direction, request)


def read_input(source: str) -> str:
    """Read text from a file path or stdin.

    Reads are contained to the current directory tree or home directory.
    """
    if source == "-":
        if sys.stdin.isatty():
            print(
                f"{c(DIM, 'Reading from stdin (Ctrl+D to finish)...')}",
                file=sys.stderr,
            )
        return sys.stdin.read()

    path = os.path.expanduser(source)
    if not os.path.exists(path):
        print(f"{c(RED, 'Error:')} File not found: {path}", file=sys.stderr)
        sys.exit(1)
    if not os.path.isfile(path):
        print(f"{c(RED, 'Error:')} Not a file: {path}", file=sys.stderr)
        sys.exit(1)

    resolved = os.path.realpath(path)
    allowed_roots = (
        os.path.realpath(os.getcwd()),
        os.path.realpath(os.path.expanduser("~")),
    )
    if not any(
        resolved == root or resolved.startswith(root + os.sep) for root in allowed_roots
    ):
        print(
            f"{c(RED, 'Error:')} Refusing to read outside the current directory or home: {path}",
            file=sys.stderr,
        )
        sys.exit(1)

    try:
        with open(resolved, "r", encoding="utf-8") as f:
            return f.read()
    except UnicodeDecodeError:
        try:
            with open(resolved, "r", encoding="latin-1") as f:
                return f.read()
        except OSError as e:
            print(
                f"{c(RED, 'Error:')} Could not read file: {e}",
                file=sys.stderr,
            )
            sys.exit(1)
    except PermissionError:
        print(
            f"{c(RED, 'Error:')} Permission denied: {path}",
            file=sys.stderr,
        )
        sys.exit(1)
    except OSError as e:
        print(f"{c(RED, 'Error:')} {e}", file=sys.stderr)
        sys.exit(1)


def name_width(models: dict) -> int:
    """Width of the model column: the longest display name, 14 at least."""
    return max([14] + [len(info["name"]) for info in models.values()])


def print_header(source: str, token_count: int, line_count: int, char_count: int):
    """Print the summary header."""
    print()
    print(c(BOLD, "  Token Estimate"))
    print(c(DIM, "  " + "-" * 50))

    label = "stdin" if source == "-" else os.path.basename(source)
    # The 4.7+ tokenizer factor: the largest overhead any model row carries.
    factor = max(info["tokenizer_overhead"] for info in MODEL_PRICING.values())
    scaled = "~" + format_number(round(token_count * factor))
    print(f"  Source:      {c(CYAN, label)}")
    print(f"  Lines:       {format_number(line_count)}")
    print(f"  Characters:  {format_number(char_count)}")
    print(f"  cl100k:      {c(BOLD, format_number(token_count))}")
    print(
        f"  4.7+ models: {c(BOLD, scaled)} "
        f"{c(DIM, f'(cl100k x {factor:g}, estimate)')}"
    )
    print()


def print_cost_table(token_count: int, model_filter: str | None = None):
    """Print per-model cost table for a single pass."""
    models = (
        {model_filter: MODEL_PRICING[model_filter]} if model_filter else MODEL_PRICING
    )

    print(c(BOLD, "  Cost Estimate (single input pass)"))
    print(c(DIM, "  " + "-" * 50))
    width = name_width(models)
    print(f"  {'Model':<{width}} {'Tokens':>9} {'Input Cost':>12} {'$/1M tokens':>14}")
    print(f"  {'':.<{width}} {'':.<9} {'':.<12} {'':.<14}")

    for key, info in models.items():
        tokens = scaled_tokens(token_count, key)
        cost = calculate_cost(tokens, key, "input")
        price_label = "${:.2f}".format(rate_for(key, "input", tokens))
        print(
            f"  {info['name']:<{width}} {format_number(tokens):>9} "
            f"{c(GREEN, f'{format_cost(cost):>12}')} "
            f"{c(DIM, f'{price_label:>14}')}"
        )
    print()


def print_per_turn_table(token_count: int, turns: int, model_filter: str | None = None):
    """Print cost projection over N turns."""
    models = (
        {model_filter: MODEL_PRICING[model_filter]} if model_filter else MODEL_PRICING
    )

    print(c(BOLD, f"  Per-Turn Projection ({turns} turns)"))
    print(c(DIM, "  " + "-" * 50))
    width = name_width(models)
    print(f"  {'Model':<{width}} {'Tokens/turn':>12} {'Total Cost':>12} {'Per Turn':>12}")
    print(f"  {'':.<{width}} {'':.<12} {'':.<12} {'':.<12}")

    for key, info in models.items():
        tokens = scaled_tokens(token_count, key)
        total_cost = calculate_cost(tokens * turns, key, "input", prompt_tokens=tokens)
        per_turn_cost = calculate_cost(tokens, key, "input")
        print(
            f"  {info['name']:<{width}} {format_number(tokens):>12} "
            f"{c(YELLOW, f'{format_cost(total_cost):>12}')} "
            f"{c(DIM, f'{format_cost(per_turn_cost):>12}')}"
        )

    print()
    print(
        c(
            DIM,
            "  Note: This estimates input cost only. CLAUDE.md and system prompt\n"
            "  are loaded as input on every turn, making this a recurring cost.",
        )
    )
    print()


def main():
    parser = argparse.ArgumentParser(
        description="Estimate token count and Claude API cost for a file or text.",
        epilog=(
            "Examples:\n"
            "  %(prog)s CLAUDE.md\n"
            "  %(prog)s CLAUDE.md --per-turn 50\n"
            "  %(prog)s src/app.py --model haiku\n"
            '  echo "Hello world" | %(prog)s -\n'
        ),
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument(
        "source",
        help='File path to analyze, or "-" to read from stdin',
    )
    parser.add_argument(
        "--per-turn",
        type=int,
        metavar="N",
        help="Project cost over N conversation turns (useful for CLAUDE.md analysis)",
    )
    parser.add_argument(
        "--model",
        choices=list(MODEL_PRICING.keys()),
        default=None,
        help=(
            "Show cost for a specific model only (default: show all). "
            "'opus' is Opus 5.6, the recommended default Opus. Use 'opus_5_5', 'opus_5', "
            "'opus_4_8', 'opus_4_7', or 'opus_4_6' for legacy Opus pricing. "
            "'fable' is Fable 5.2; 'fable_5_1' is legacy Fable 5.1 ($10/$50). "
            "'sonnet' is Sonnet 5.6; 'sonnet_5_5' and 'sonnet_5' are legacy Sonnet "
            "5.5 and 5 at the same input and output rates. "
            "'haiku' is Haiku 5.5 (tiered at 100K prompt tokens); 'haiku_4_5' is legacy "
            "Haiku 4.5. Use "
            "'fast_mode' for Opus 5.5 Fast Mode ($8/$40), 'fast_mode_fable' for "
            "Fable 5.2 Fast Mode ($16/$80) or 'fast_mode_opus_5' for "
            "Opus 5 Fast Mode ($10/$50); all are 2x their own base rate (the "
            "old 6x tier no longer exists)."
        ),
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Output results as JSON",
    )

    args = parser.parse_args()

    # Validate --per-turn
    if args.per_turn is not None and args.per_turn < 1:
        parser.error("--per-turn must be a positive integer")

    # Read and count
    text = read_input(args.source)
    token_count = count_tokens(text)
    line_count = text.count("\n") + (1 if text and not text.endswith("\n") else 0)
    char_count = len(text)

    # JSON output mode
    if args.json:
        import json

        result = {
            "source": args.source,
            "tokens": token_count,
            "tokens_basis": "cl100k",
            "lines": line_count,
            "characters": char_count,
            "costs": {},
        }
        models = (
            {args.model: MODEL_PRICING[args.model]} if args.model else MODEL_PRICING
        )
        for key, info in models.items():
            tokens = scaled_tokens(token_count, key)
            entry = {
                "model": info["name"],
                "tokens": tokens,
                "basis": basis_for(key),
                "input_cost": calculate_cost(tokens, key, "input"),
            }
            if args.per_turn:
                entry["per_turn_tokens"] = tokens
                entry["total_tokens"] = tokens * args.per_turn
                entry["total_cost"] = calculate_cost(
                    tokens * args.per_turn, key, "input", prompt_tokens=tokens
                )
                entry["turns"] = args.per_turn
            result["costs"][key] = entry
        print(json.dumps(result, indent=2))
        return

    # Terminal output
    print_header(args.source, token_count, line_count, char_count)
    print_cost_table(token_count, model_filter=args.model)

    if args.per_turn:
        print_per_turn_table(token_count, args.per_turn, model_filter=args.model)


if __name__ == "__main__":
    main()
