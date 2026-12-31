#!/usr/bin/env python3
"""Draw the two animated pictures of the README, each as dark, light and phone files.

    python scripts/build_pictures.py

install: the two result lines are what `claude plugin install` printed in a real terminal
(Claude Code 2.1.358, 2026-12-31). The rules and the answer are read from the cost-mode
skill, the prices from tools/claude-rate/rate.py.

how-it-works: the session of the README's "Before vs After", billed turn by turn with the
rates of rate.py. It is arithmetic, not a measurement. The script stops when the README, a
rate or a tool no longer says what the pictures say.
"""

from __future__ import annotations

import html
import importlib.util
import re
import sys
from dataclasses import dataclass, field
from itertools import pairwise
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "docs" / "readme"

THEMES = {
    "dark": {
        "canvas": "#0b1012",
        "paper": "#12191d",
        "edge": "rgba(255,255,255,.13)",
        "bar": "rgba(255,255,255,.15)",
        "text": "#eef2f5",
        "dim": "#9ba8b2",
        "accent": "#60a5fa",
        "tint": "rgba(96,165,250,.14)",
        "done": "#4ade80",
        "bad": "#f87171",
    },
    "light": {
        "canvas": "#f4f6f8",
        "paper": "#ffffff",
        "edge": "rgba(11,16,18,.16)",
        "bar": "rgba(11,16,18,.13)",
        "text": "#10181d",
        "dim": "#56636d",
        "accent": "#2563eb",
        "tint": "rgba(37,99,235,.09)",
        "done": "#15803d",
        "bad": "#b91c1c",
    },
}

SANS = (
    "-apple-system,BlinkMacSystemFont,'Segoe UI','Noto Sans',Helvetica,Arial,sans-serif"
)
MONO = (
    "ui-monospace,SFMono-Regular,'SF Mono',Menlo,Consolas,'Liberation Mono',monospace"
)

Box = tuple[float, float, float, float]


# ------------------------------------------------------------------------ one picture


def num(value: float) -> str:
    return f"{value:.4f}".rstrip("0").rstrip(".")


def wrap(text: str, width: int) -> list[str]:
    lines = [""]
    for word in text.split():
        if lines[-1] and len(lines[-1]) + 1 + len(word) > width:
            lines.append("")
        lines[-1] = f"{lines[-1]} {word}".strip()
    return lines


def say(x: float, y: float, text: str, kind: str = "", anchor: str = "") -> str:
    """One text. kind: m mono, b bold, d dim, a accent, and the size classes of write()."""
    label = f' class="{kind}"' if kind else ""
    place = f' text-anchor="{anchor}"' if anchor else ""
    return f'<text{label} x="{num(x)}" y="{num(y)}"{place}>{html.escape(text)}</text>'


def pair(
    x: float, y: float, kind: str, first: str, second: str, kinds: tuple[str, str]
) -> str:
    """Two texts in one line, the second right behind the first in every font."""
    return (
        f'<text class="{kind}" x="{num(x)}" y="{num(y)}">'
        f'<tspan class="{kinds[0]}">{html.escape(first)}</tspan>'
        f'<tspan class="{kinds[1]}" dx="7">{html.escape(second)}</tspan></text>'
    )


class Picture:
    """Opens on its finished state, clears it, and builds it again on one clock."""

    def __init__(
        self, ident: str, theme: str, phone: bool, clock: float, clear: float
    ) -> None:
        self.ident = ident
        self.color = THEMES[theme]
        self.phone = phone
        self.file = f"-{theme}{'-phone' if phone else ''}"
        self.width = 340 if phone else 880
        self.clock = clock
        self.clear = clear
        self.parts: list[str] = []

    def add(self, *parts: str) -> None:
        self.parts.extend(parts)

    def track(self, name: str, points: list[tuple], jump: bool = False) -> str:
        """One attribute over the whole loop. It holds a value or eases to the next one."""
        points = [*points, (self.clock, points[-1][1])]
        times = ";".join(num(at / self.clock) for at, _ in points)
        values = ";".join(
            " ".join(map(num, value)) if isinstance(value, tuple) else num(value)
            for _, value in points
        )
        mode = 'calcMode="discrete"'
        if not jump:
            eases = [
                "0 0 1 1" if a[1] == b[1] else ".3 .7 .2 1" for a, b in pairwise(points)
            ]
            mode = f'calcMode="spline" keySplines="{";".join(eases)}"'
        return (
            f'<animate attributeName="{name}" dur="{num(self.clock)}s" '
            f'repeatCount="indefinite" keyTimes="{times}" values="{values}" {mode}/>'
        )

    def enter(
        self, at: float, content: str, back: tuple[float, float] | None = None
    ) -> str:
        """There at rest, gone at the clear, in again at its beat. `back` dims it."""
        points = [
            (0, 1),
            (self.clear, 1),
            (self.clear + 0.3, 0),
            (at, 0),
            (at + 0.3, 1),
        ]
        if back:
            start, end = back
            points += [(start, 1), (start + 0.3, 0.4), (end, 0.4), (end + 0.3, 1)]
        return f'<g opacity="1">{self.track("opacity", points)}{content}</g>'

    def carry(
        self, leave: float, start: Box, place: Box, content: str, late: float = 0
    ) -> str:
        """Like enter, but it travels with the frame from one box to its own place."""
        gone, way = self.clear + 0.3, (start[0] - place[0], start[1] - place[1])
        shown = [
            (0, 1),
            (self.clear, 1),
            (gone, 0),
            (leave + late, 0),
            (leave + 0.3 + late, 1),
        ]
        moves = [(0, (0, 0)), (gone, (0, 0)), (gone + 0.01, way), (leave, way)]
        moves.append((leave + 0.6, (0, 0)))
        slide = self.track("transform", moves).replace(
            "<animate ", '<animateTransform type="translate" ', 1
        )
        return f'<g opacity="1">{self.track("opacity", shown)}{slide}{content}</g>'

    def typed(
        self, name: str, box: Box, beat: Box, count: int, content: str, stays: bool
    ) -> str:
        """Uncovers a line character by character. beat: start, end, gone, back."""
        x, y, width, height = box
        start, end, gone, back = beat
        steps = [
            (start + (end - start) * i / count, width * i / count)
            for i in range(1, count + 1)
        ]
        clip = [(0, width), (back, 0), *steps] if stays else [(0, 0), *steps, (gone, 0)]
        shown = [(0, 1), (gone, 1), (gone + 0.3, 0), (back, 0), (back + 0.02, 1)]
        fade = self.track("opacity", shown) if stays else ""
        ident = f"{self.ident}-{name}"
        return (
            f'<clipPath id="{ident}"><rect x="{num(x)}" y="{num(y)}" '
            f'width="{num(clip[0][1])}" height="{num(height)}">'
            f"{self.track('width', clip, jump=True)}</rect></clipPath>"
            f'<g clip-path="url(#{ident})"><g opacity="1">{fade}{content}</g></g>'
        )

    def frame(self, stops: list[tuple[float, Box]]) -> str:
        """The one blue frame: it fades in at the first stop and moves to the others."""
        rest, gone = stops[-1][1], self.clear + 0.3
        shown = stops[0][0]
        moves = self.track(
            "opacity",
            [(0, 1), (self.clear, 1), (gone, 0), (shown - 0.3, 0), (shown, 1)],
        )
        for i, name in enumerate(("x", "y", "width", "height")):
            points = [(0, rest[i]), (gone, rest[i]), (gone + 0.01, stops[0][1][i])]
            for (_, before), (at, box) in pairwise(stops):
                points += [(at - 0.6, before[i]), (at, box[i])]
            if len({value for _, value in points}) > 1:
                moves += self.track(name, points)
        return self.box(
            rest, 6, "tint", f'{self.color["accent"]}" stroke-width="1.5', moves
        )

    def box(
        self, box: Box, radius: float, fill: str, stroke: str = "", inside: str = ""
    ) -> str:
        x, y, width, height = map(num, box)
        return (
            f'<rect x="{x}" y="{y}" width="{width}" height="{height}" '
            f'rx="{num(radius)}" fill="{self.color[fill]}" '
            f'stroke="{stroke or self.color["edge"]}"'
            f"{f'>{inside}</rect>' if inside else '/>'}"
        )

    def line(
        self, path: str, color: str = "edge", width: float = 1, fill: str = "none"
    ) -> str:
        return (
            f'<path d="{path}" fill="{self.color.get(fill, fill)}" '
            f'stroke="{self.color[color]}" stroke-width="{width}" '
            'stroke-linecap="round" stroke-linejoin="round"/>'
        )

    def check(self, x: float, y: float) -> str:
        return self.line(f"M{num(x)} {num(y)}l3.6 3.8 7-8", "done", 2.2)

    def cross(self, x: float, y: float) -> str:
        return self.line(f"M{num(x + 1)} {num(y - 4)}l8 8m0-8l-8 8", "bad", 2.2)

    def sheet(self, box: Box) -> str:
        """A page with its corner turned down."""
        x, y, width, height = box
        edge = (
            f"M{num(x)} {num(y)}h{num(width - 14)}l14 14v{num(height - 14)}"
            f"h-{num(width)}z"
        )
        fold = f"M{num(x + width - 14)} {num(y)}v14h14"
        return self.line(edge, fill="paper") + self.line(fold)

    def bars(self, x: float, y: float, *widths: float, gap: float = 9) -> str:
        """Lines of text too small to read."""
        return "".join(
            f'<rect x="{num(x)}" y="{num(y + i * gap)}" width="{num(width)}" '
            f'height="3" rx="1.5" fill="{self.color["bar"]}"/>'
            for i, width in enumerate(widths)
        )

    def panel(self, box: Box, head: float, pad: float, title: str, where: str) -> str:
        """A paper card with a title on the left and its place on the right."""
        x, y, width, _ = box
        low = y + head / 2 + 5
        return (
            self.box(box, 10, "paper")
            + self.line(f"M{num(x)} {num(y + head + 0.5)}h{num(width)}")
            + say(x + pad, low, title, "t b")
            + say(x + width - pad, low, where, "s d", "end")
        )

    def write(
        self, name: str, height: float, title: str, about: str, sizes: dict
    ) -> None:
        """sizes: class name to font size in px. about: the whole story in words."""
        width, color, ident = self.width, self.color, self.ident
        size = "".join(f".{key}{{font-size:{value}px}}" for key, value in sizes.items())
        body = "\n".join(self.parts)
        text = (
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" '
            f'height="{num(height)}" viewBox="0 0 {width} {num(height)}" role="img" '
            f'aria-labelledby="{ident}-t {ident}-d">\n'
            f'<title id="{ident}-t">{html.escape(title)}</title>\n'
            f'<desc id="{ident}-d">{html.escape(about)}</desc>\n'
            f"<style>text{{font-family:{SANS};fill:{color['text']}}}"
            f".m{{font-family:{MONO}}}.d{{fill:{color['dim']}}}"
            f".a{{fill:{color['accent']}}}.b{{font-weight:600}}{size}</style>\n"
            f"{self.box((0.5, 0.5, width - 1, height - 1), 14, 'canvas')}\n"
            f"{body}\n</svg>\n"
        )
        OUT.mkdir(parents=True, exist_ok=True)
        path = OUT / f"{name}{self.file}.svg"
        path.write_bytes(text.encode("utf-8"))
        print(f"{path.name}: {len(text.encode('utf-8')) / 1024:.1f} KB")


# ---------------------------------------------------------------------------- install


@dataclass
class Install:
    """Left: what is typed, what it prints, what is there now. Right: one ask."""

    lines: list[tuple[str, str]]  # ("run", command), ("ok", output), ("out", output)
    lands: str  # what the list below the output is
    items: list[tuple[str, str]]  # name, a few words
    pick: int  # the item that the ask uses
    request: str
    chip: str  # what happens to the picked item: "skill loaded", "tool called"
    answer: list[tuple[str, str]]  # kinds: "", b, d, m, ok, bad, gap, head, row
    prompt: str = "$"
    title: str = "Install once"
    where: str = "your terminal"
    then: str = "Then just ask"
    agent: str = "your agent"
    about: str = field(default="", kw_only=True)


def install(data: Install, theme: str, phone: bool, name: str = "install") -> None:
    if phone:
        x, y, width, ax, awidth, pad = 10, 10, 320, 10, 320, 14
        head, mono, small, row, field_h, space, line = 36, 11, 11, 20, 32, 12, 18
        sizes = {"t": 14, "s": 11, "c": 11, "n": 11, "r": 12.5, "k": 11}
    else:
        x, y, width, ax, awidth, pad = 20, 20, 412, 446, 414, 16
        head, mono, small, row, field_h, space, line = 40, 13, 12, 23, 34, 16, 21
        sizes = {"t": 15, "s": 12.5, "c": 13, "n": 12, "r": 13.5, "k": 12.5}
    char = 0.6 * mono
    columns = int((width - 2 * pad - 2 * char) / char)

    # The beats: every line of the terminal, the list, the ask, the answer.
    rows, at = [], 1.4
    for kind, text in data.lines:
        parts = wrap(text, columns)
        if kind == "run":
            took = min(max(len(text) / 30, 0.8), 2.2)
            rows.append((kind, parts, at, at + took))
            at += took + 0.35
        else:
            rows.append((kind, parts, at, at))
            at += 0.35
    listed, picked = at + 0.1, at + 1.2
    ask = picked + 0.4
    sent = ask + min(max(len(data.request) / 26, 0.8), 1.6) + 0.2
    chosen, answered = sent + 0.9, sent + 1.3
    pic = Picture(name[:2], theme, phone, round(answered + 4, 1), 0.9)

    # The terminal.
    ink, low = x + pad, y + head + (24 if phone else 29)
    under, last = [], (0.0, 0.0, 0.0, 0.0)
    for i, (kind, parts, start, end) in enumerate(rows):
        if kind == "run":
            if i:
                low += 6
            under.append(say(ink, low, data.prompt, "m c a"))
            total = sum(map(len, parts))
            for j, part in enumerate(parts):
                took = (end - start) * len(part) / total
                under.append(
                    pic.typed(
                        f"c{i}{j}",
                        (ink + 2 * char - 1, low - mono - 2, len(part) * char + 14, 20),
                        (start, start + took, 0.9, 1.25),
                        len(part),
                        say(ink + 2 * char, low, part, "m c b"),
                        stays=True,
                    )
                )
                start += took
                low += row
        else:
            mark = pic.check(ink, low - 0.34 * mono) if kind == "ok" else ""
            texts = "".join(
                say(ink + 2 * char + 3, low + j * (row - 3), part, "m c d")
                for j, part in enumerate(parts)
            )
            under.append(pic.enter(start, mark + texts))
            last = (
                ink - 6,
                low - mono - 3,
                width - 2 * pad + 12,
                (row - 3) * len(parts) + 5,
            )
            low += (row - 3) * len(parts) + 4
    top = low - 4

    # The answer.
    ay = 0.0 if phone else y
    left, right = ax + pad - 2, ax + awidth - pad + 2
    wide = min(len(data.request) * (6.3 if phone else 6.9) + 28, right - left)
    pitch = 24 if phone else 27
    list_h = 30 + pitch * len(data.items)
    note_h = sum(8 if kind == "gap" else line for kind, _ in data.answer) + 18
    end = top + list_h + 12
    if phone:
        ay = end + 10
    bubble: Box = (right - wide, ay + head + space, wide, field_h)
    chip: Box = (left, bubble[1] + field_h + space, 0, field_h - 5)
    note_y = chip[1] + chip[3] + space
    done = note_y + note_h + space + field_h + 12
    if not phone:
        end = done = max(end, done)
    field_y = done - 12 - field_h
    note_h = field_y - space - note_y
    list_h = end - 12 - top
    pitch = min((list_h - 34) / len(data.items), pitch + 8)

    pic.add(
        pic.panel((x, y, width, end - y), head, pad, data.title, data.where),
        pic.panel((ax, ay, awidth, done - ay), head, pad, data.then, data.agent),
    )
    shelf: Box = (ink - 6, top, width - 2 * pad + 12, list_h)
    names = max(len(item) for item, _ in data.items) * 0.6 * small + 14
    spots = [
        (ink - 1, top + 27 + pitch * i, width - 2 * pad + 2, pitch - 2)
        for i in range(len(data.items))
    ]
    chip_w = (len(data.items[data.pick][0]) * 0.6 + len(data.chip) * 0.52) * small + 48
    chip = (*chip[:2], min(chip_w, right - left), chip[3])
    stops = [(rows[-1][3] + 0.3, last), (picked, spots[data.pick]), (chosen, chip)]
    cards = pic.box(shelf, 8, "canvas") + say(ink + 6, top + 18, data.lands, "s d")
    words = "".join(
        say(ink + 8, spot[1] + pitch / 2 + 3, item, "m n b")
        + say(ink + 8 + names, spot[1] + pitch / 2 + 3, text, "s d")
        for spot, (item, text) in zip(spots, data.items)
    )
    pic.add(pic.enter(listed, cards), pic.frame(stops), *under)
    pic.add(pic.enter(listed, words))

    base = field_y + field_h / 2 + 4.6
    hint = [(0, 1), (ask - 0.02, 1), (ask, 0), (sent, 0), (sent + 0.3, 1)]
    icon_x, icon_y = chip[0] + 11, chip[1] + chip[3] / 2
    icon = f"M{num(icon_x)} {num(icon_y - 6.5)}h6l4 4v9h-10zm6 0v4h4"
    pic.add(
        pic.box((left, field_y, right - left, field_h), field_h / 2, "canvas"),
        f'<g opacity="1">{pic.track("opacity", hint)}'
        f"{say(left + 16, base, 'Ask for anything', 'r d')}</g>",
        pic.typed(
            "ask",
            (left + 12, field_y + 2, right - left - 24, field_h - 4),
            (ask, sent - 0.2, sent, 0),
            len(data.request),
            say(left + 16, base, data.request, "r"),
            stays=False,
        ),
        pic.enter(
            sent,
            pic.box(bubble, 12, "canvas")
            + say(
                bubble[0] + bubble[2] / 2,
                bubble[1] + field_h / 2 + 4.6,
                data.request,
                "r",
                "middle",
            ),
        ),
        pic.carry(
            chosen - 0.6,
            (ink + 8, spots[data.pick][1] + pitch / 2 + 3, 0, 0),
            (icon_x + 18, icon_y + 4.4, 0, 0),
            pic.line(icon, "accent", 1.3)
            + pair(
                icon_x + 18,
                icon_y + 4.4,
                "k",
                data.items[data.pick][0],
                data.chip,
                ("m b", "d"),
            ),
        ),
    )
    reply, low = pic.box((left, note_y, right - left, note_h), 8, "canvas"), note_y + 24
    for kind, text in data.answer:
        if kind == "gap":
            low += 8
            continue
        if kind in ("head", "row"):
            first, *cells = text.split("|")
            reply += say(left + 13, low, first, "k d" if kind == "head" else "k b")
            for i, cell in enumerate(reversed(cells)):
                spot = right - 13 - i * (62 if phone else 78)
                reply += say(spot, low, cell, "k d" if kind == "head" else "k", "end")
            low += line
            continue
        mark = {"ok": pic.check, "bad": pic.cross}.get(kind)
        if mark:
            reply += mark(left + 13, low - 4)
        look = {"b": "k b", "d": "k d", "m": "m n"}.get(kind, "k")
        reply += say(left + (31 if mark else 13), low, text, look)
        low += line
    pic.add(pic.enter(answered, reply))
    pic.write(
        name, done + (10 if phone else 20), f"{data.title}, then ask", data.about, sizes
    )


def draw(*pictures) -> None:
    """Every picture as dark, light, dark for phones and light for phones."""
    for theme in THEMES:
        for phone in (False, True):
            for picture in pictures:
                picture(theme, phone)


# ------------------------------------------------------------------------ this repo


def load_rates():
    """tools/claude-rate/rate.py, the canonical copy of the prices."""
    path = ROOT / "tools" / "claude-rate" / "rate.py"
    spec = importlib.util.spec_from_file_location("rate", path)
    sys.modules["rate"] = module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def flat(path: str) -> str:
    return " ".join((ROOT / path).read_text(encoding="utf-8").split())


def needs(path: str, *words: str) -> None:
    text = flat(path)
    for word in words:
        assert word in text, f"{path} no longer says: {word}"


RATE = load_rates()
OPUS, HAIKU = RATE.MODELS["opus-5-6"], RATE.MODELS["haiku-5-5"]
READ_AT = RATE._PRICING_VERIFIED_DATE
SKILL = flat("skills/cost-mode/SKILL.md")

# The row of the skill's Model Routing table that the request falls under.
ROW = re.search(
    r"\| (Single file: tests)[^|]*\| \"([^`]*) `(/model haiku)`\" \|", SKILL
)
assert ROW, "the Model Routing table of cost-mode changed"
TASK, ADVICE, SWITCH = ROW.groups()
assert "1/40" in ADVICE and "100K" in ADVICE
assert HAIKU["long_prompt"]["threshold"] == 100_000
assert all(round(OPUS[key] / HAIKU[key], 6) == 40 for key in ("input", "output")), (
    "Haiku 5.5 is no longer 1/40 of Opus 5.6"
)

RULES = [
    ("Response Rules", "the answer first, no filler"),
    ("Model Routing", "the cheapest that will do"),
    ("Session Awareness", "keeps the cache warm"),
    ("Workflow Levers", "a CLI before an MCP server"),
    ("Code Generation", "edits, not full rewrites"),
]
needs(
    "skills/cost-mode/SKILL.md",
    *(f"## {name}" for name, _ in RULES),
    "Lead with the answer or action",
    "suggest the cheapest model likely to finish it",
    "The prompt cache is what makes long sessions cheap. Protect it",
    "prefer it over that service's MCP server",
    "Show diffs or targeted edits over full file rewrites",
)


def price(row: str, model: dict) -> tuple[str, str]:
    return "row", f"{row}|${model['input']:.2f}|${model['output']:.2f}"


INSTALL = Install(
    lines=[
        (
            "run",
            "claude plugin install cost-mode --marketplace Sagargupta16/claude-cost-optimizer",
        ),
        (
            "ok",
            "Added marketplace: claude-cost-optimizer (declared in user settings)",
        ),
        (
            "ok",
            "Installed plugin: cost-mode@claude-cost-optimizer (scope: user)",
        ),
    ],
    lands="The rules in the skill",
    items=RULES,
    pick=1,
    title="Install once",
    then="Then switch it on",
    agent="Claude Code",
    request="/cost-mode add tests for ratelimit.py",
    chip=TASK.lower(),
    answer=[
        *(("b", part) for part in wrap(ADVICE, 46)),
        ("m", SWITCH),
        ("gap", ""),
        ("head", "Price per 1M tokens|input|output"),
        price(OPUS["name"], OPUS),
        price(f"{HAIKU['name']}, up to 100K", HAIKU),
    ],
    about="In a terminal, claude plugin install adds the marketplace claude-cost-optimizer and "
    f"the plugin cost-mode. The skill holds rules for {', '.join(name for name, _ in RULES)}. In "
    "Claude Code someone types /cost-mode add tests for ratelimit.py. The Model Routing rule for "
    f"a single file of tests answers: {ADVICE} {SWITCH}. Per 1M tokens, {OPUS['name']} costs "
    f"${OPUS['input']:.2f} for input and ${OPUS['output']:.2f} for output, {HAIKU['name']} "
    f"${HAIKU['input']:.2f} and ${HAIKU['output']:.2f}.",
)


# The session of "Before vs After" in the README: one request per turn, a warm cache.
TURNS, PREFIX = 30, 15_000
PROMPTS = [
    PREFIX + RATE.TOKENS_PER_FILE_READ + turn * RATE.HISTORY_GROWTH_PER_TURN
    for turn in range(TURNS)
]
SENT = [0, *PROMPTS[:-1]]  # what each turn reads back: the request before it
NEW = [size - sent for size, sent in zip(PROMPTS, SENT)]
ANSWER = RATE.OUTPUT_TOKENS_PER_TURN
TOKENS = [sum(SENT), sum(NEW), TURNS * ANSWER]
RATES = [OPUS["cache_hit"], OPUS["cache_5m_write"], OPUS["output"]]
DOLLARS = [tokens * rate / 1e6 for tokens, rate in zip(TOKENS, RATES)]
needs(
    "README.md",
    f"{TURNS}-turn session on {OPUS['name']}",
    f"~{PREFIX:,} tokens",
    f"${sum(DOLLARS):.4f}",
)


def shares(values: list[float]) -> list[int]:
    rounded = [round(100 * value / sum(values)) for value in values]
    assert sum(rounded) == 100, f"the shares no longer add up: {rounded}"
    return rounded


# What a request is made of, its price, and the parts of this repo that act on it.
PARTS = [
    ("Sent again", "read from the cache", "bar"),
    ("New this turn", "written to the cache", "dim"),
    ("Output", "answers and thinking", "accent"),
]
ACTS = [
    [
        ("templates/", "a short CLAUDE.md"),
        ("cache-guard.sh", "warns before a cache break"),
    ],
    [
        ("claude-rate --fix", "Read rules for build files"),
        ("output-trim.sh", "trims long build and test output"),
    ],
    [("cost-mode", "shorter answers"), ("/effort low", "suggested for routine turns")],
]
needs(
    "hooks/README.md",
    "what a cache break costs before the request that pays it",
    "trims the output of green build and test runs before Claude reads it",
)
needs("templates/CLAUDE.md/minimal.md", "25 lines of actual content")
needs("tools/claude-rate/rate.py", "def _detected_read_deny", "By token class")
needs(
    "skills/cost-mode/SKILL.md",
    "Cuts visible output",
    "suggest `/effort low` for routine turns",
)
for script in ("cache-guard.sh", "output-trim.sh"):
    assert (ROOT / "hooks" / script).is_file(), f"hooks/{script} is gone"


def how_it_works(theme: str, phone: bool) -> None:
    """One session: what every turn sends, what all of it costs, what acts on which part."""
    pic = Picture("how", theme, phone, clock=14, clear=0.9)
    in_tokens, in_dollars = shares(TOKENS), shares(DOLLARS)
    if phone:
        x, width, base, high, pitch, fat = 12, 316, 152, 68, 316 / TURNS, 7.5
        tokens_y, bill_y, thick = 182, 220, 14
        cards = [(x, 262 + 84 * i, width, 78) for i in range(3)]
        foot = (x, 514, width, 48)
        sizes = {"t": 14, "s": 11, "n": 11, "r": 12.5, "k": 11}
    else:
        x, width, base, high, pitch, fat = 128, 728, 168, 100, 728 / TURNS, 17
        tokens_y, bill_y, thick = 206, 272, 24
        foot = (x, 480, width, 36)
        sizes = {"t": 15, "s": 12.5, "n": 12, "r": 13.5, "k": 12}
    edges = []
    for values, y in ((TOKENS, tokens_y), (DOLLARS, bill_y)):
        at, spans = float(x), []
        for value in values:
            spans.append((at, width * value / sum(values)))
            at += spans[-1][1]
        edges.append((y, spans))
    (_, thin), (_, wide) = edges
    if not phone:
        cards = [
            (
                at + (3 if i else 0),
                306,
                span - (3 if i else 0) - (3 if i < 2 else 0),
                160,
            )
            for i, (at, span) in enumerate(wide)
        ]

    # What stays: the title, the names of the rows, the empty bars and cards.
    head = f"One session: {TURNS} turns on {OPUS['name']}"
    first, last = f"{PROMPTS[0]:,}", f"{PROMPTS[-1]:,}"
    if phone:
        pic.add(
            say(x, 25, head, "t b"),
            say(x, 43, f"an example, at the posted rates of {READ_AT}", "s d"),
            say(x, 68, "Every turn sends it all again:", "k b"),
            say(x, 84, f"{first} tokens, then {last}", "k d"),
            say(x, tokens_y - 7, f"All {TURNS} turns: {sum(TOKENS):,} tokens", "k b"),
            say(x, bill_y + thick + 15, f"The bill: ${sum(DOLLARS):.2f}", "k b"),
        )
    else:
        pic.add(
            say(24, 39, head, "t b"),
            say(
                856,
                39,
                f"an example, at the posted rates of {READ_AT}, per 1M tokens",
                "s d",
                "end",
            ),
            say(x, 82, "Every turn sends the whole talk again:", "r b"),
            say(x, 101, f"{first} tokens on turn 1, {last} on turn {TURNS}", "s d"),
        )
        for y, name, more in (
            (base - 18, "Each turn", "what it sends"),
            (tokens_y + 9, f"{sum(TOKENS):,}", "tokens in all"),
            (bill_y + 9, f"${sum(DOLLARS):.2f}", "the bill"),
            (cards[0][1] + 92, "This repo", "acts here"),
            (foot[1] + 15, "Your own", "split"),
        ):
            pic.add(say(24, y, name, "r b"), say(24, y + 17, more, "s d"))
    pic.add(
        pic.line(f"M{x} {base + 0.5}h{width}"),
        *(pic.line(f"M{x} {y}h{width}v{thick}h-{width}z") for y in (tokens_y, bill_y)),
        *(pic.box(card, 8, "paper") for card in cards),
        pic.box(foot, 8, "paper"),
        pic.frame([(5.2 + 1.6 * i, card) for i, card in enumerate(cards)]),
    )

    # The turns: what was sent before, what is new, what comes back.
    scale, stacks = high / (max(PROMPTS) + ANSWER), ["", "", ""]
    for turn in range(TURNS):
        low = float(base)
        for i, tokens in enumerate((SENT[turn], NEW[turn], ANSWER)):
            tall = tokens * scale
            if tall:
                left = x + pitch * turn + (pitch - fat) / 2
                stacks[i] += f"M{left:.1f} {low:.2f}h{fat}v-{tall:.2f}h-{fat}z"
                low -= tall + 0.8
    turns = "".join(
        f'<path d="{stack}" fill="{pic.color[kind]}"/>'
        for stack, (*_, kind) in reversed(list(zip(stacks, PARTS)))
    )
    whole = (x, base - high - 2, width, high + 2)
    pic.add(pic.typed("turns", whole, (1.4, 3.9, 0.9, 1.25), TURNS, turns, stays=True))

    # All tokens in one bar, then each part of it as its part of the bill.
    bar = "".join(
        pic.box((at + 1, tokens_y, span - 2, thick), 0, kind, "none")
        for (at, span), (*_, kind) in zip(thin, PARTS)
    )
    pic.add(pic.enter(4.3, bar))
    for i, (name, price_of, kind) in enumerate(PARTS):
        beat = 5.2 + 1.6 * i
        (a, span_a), (b, span_b) = thin[i], wide[i]
        top, low = tokens_y + thick, bill_y
        fan = (
            f'<path d="M{num(a)} {top}h{num(span_a)}L{num(b + span_b)} {low}h-{num(span_b)}z" '
            f'fill="{pic.color[kind]}" fill-opacity="{0.6 if kind == "bar" else 0.22}"/>'
        )
        pic.add(
            pic.enter(beat - 0.5, fan),
            pic.enter(
                beat - 0.25,
                pic.box((b + 1, bill_y, span_b - 2, thick), 0, kind, "none"),
            ),
        )
        left, y, wide_card, _ = cards[i]
        share = f"{in_tokens[i]}% of tokens, {in_dollars[i]}% of the bill"
        cost = f"{price_of}, ${RATES[i]:.2f}"
        if phone:
            words = (
                pic.box((left + 12, y + 11, 9, 9), 2, kind)
                + say(left + 28, y + 20, name, "r b")
                + say(left + wide_card - 12, y + 20, share, "k b", "end")
                + say(left + 12, y + 37, f"{cost} per 1M tokens", "k d")
            )
            for j, act in enumerate(ACTS[i]):
                words += pair(left + 12, y + 54 + 16 * j, "k", *act, ("m b a", "d"))
        else:
            words = (
                say(left + 12, y + 23, name, "r b")
                + say(left + 12, y + 42, cost, "k d")
                + say(left + 12, y + 61, share, "k b")
                + pic.line(f"M{num(left + 12)} {y + 73.5}h{num(wide_card - 24)}")
            )
            for j, (tool, does) in enumerate(ACTS[i]):
                words += say(left + 12, y + 93 + 36 * j, tool, "m n b a")
                words += say(left + 12, y + 109 + 36 * j, does, "k d")
        pic.add(pic.enter(beat, words))
    tool, does = "claude-rate --usage", "prints it from your last 30 days"
    if phone:
        end = say(foot[0] + 12, foot[1] + 20, tool, "m n b a") + say(
            foot[0] + 12, foot[1] + 37, f"{does}, on your machine", "k d"
        )
    else:
        end = pair(
            foot[0] + 12,
            foot[1] + 23,
            "k",
            tool,
            f"{does}, read on your machine",
            ("m b a", "d"),
        )
    pic.add(pic.enter(10, end))
    pic.write(
        "how-it-works",
        foot[1] + foot[3] + (12 if phone else 22),
        "What a session costs, and where this repo acts",
        f"{head}, an example at the posted rates of {READ_AT}. Every turn sends the whole talk "
        f"again: {first} tokens on turn 1, {last} on turn {TURNS}, {sum(TOKENS):,} in all, for "
        f"${sum(DOLLARS):.2f}. "
        + " ".join(
            f"{name}, {cost}, ${rate:.2f} per 1M tokens: {a}% of the tokens, {b}% of the bill; "
            + " and ".join(f"{tool} {does}" for tool, does in acts)
            + "."
            for (name, cost, _), rate, a, b, acts in zip(
                PARTS, RATES, in_tokens, in_dollars, ACTS
            )
        )
        + f" {tool} {does}.",
        sizes,
    )


def install_once(theme: str, phone: bool) -> None:
    install(INSTALL, theme, phone)


draw(install_once, how_it_works)
