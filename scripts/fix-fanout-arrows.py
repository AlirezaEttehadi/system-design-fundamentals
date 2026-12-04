#!/usr/bin/env python3
"""Rewrite floating parallel drop arrows so they originate from the parent box center."""

from __future__ import annotations

import re
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "sessions"
ARROW = re.compile(
    r'<ScArrow :x1="([^"]+)" :y1="([^"]+)" :x2="([^"]+)" :y2="([^"]+)"([^>]*)/>'
)
RECT = re.compile(r'<rect x="([^"]+)" y="([^"]+)" width="([^"]+)" height="([^"]+)"')


def fix_inner(inner: str) -> tuple[str, int]:
    rects = []
    for r in RECT.finditer(inner):
        x, y, w, h = map(float, r.groups())
        if w < 50 or h < 28:
            continue
        rects.append((x, y, w, h, x + w / 2, y + h))

    verts = []
    for a in ARROW.finditer(inner):
        x1, y1, x2, y2 = map(float, a.groups()[:4])
        if abs(x1 - x2) < 0.6 and y2 > y1 + 8:
            verts.append(
                {
                    "start": a.start(),
                    "end": a.end(),
                    "x": x1,
                    "y1": y1,
                    "y2": y2,
                    "attrs": a.group(5),
                }
            )

    by_y1: dict[float, list] = defaultdict(list)
    for v in verts:
        by_y1[round(v["y1"], 1)].append(v)

    ops = []
    for y1, group in by_y1.items():
        if len(group) < 2:
            continue
        xs = sorted(v["x"] for v in group)
        parents = [
            r
            for r in rects
            if abs(r[5] - y1) <= 16 and xs[0] - 20 <= r[4] <= xs[-1] + 20
        ]
        if not parents:
            continue
        mid = (xs[0] + xs[-1]) / 2
        parent = min(parents, key=lambda r: abs(r[4] - mid))
        # Only rewrite when drops do not already start near parent center
        if any(abs(v["x"] - parent[4]) < 35 for v in group):
            continue

        children = [
            r
            for r in rects
            if y1 + 5 <= r[1] <= group[0]["y2"] + 30 and xs[0] - 60 <= r[4] <= xs[-1] + 60
        ]
        attrs = group[0]["attrs"]
        color_m = re.search(r'color="([^"]+)"', attrs)
        width_m = re.search(r':width="([^"]+)"', attrs)
        color = color_m.group(1) if color_m else "#5eead4"
        width = width_m.group(1) if width_m else "2"
        flow = " flow"

        if len(children) >= 2:
            targets = sorted(children, key=lambda r: r[4])
            # Match closest child per vertical x
            new_lines = []
            used = set()
            for v in sorted(group, key=lambda v: v["x"]):
                cand = [c for i, c in enumerate(targets) if i not in used]
                if not cand:
                    break
                ch = min(cand, key=lambda c: abs(c[4] - v["x"]))
                used.add(targets.index(ch))
                new_lines.append(
                    f'<ScArrow :x1="{parent[4]:g}" :y1="{parent[5]:g}" :x2="{ch[4]:g}" :y2="{ch[1]:g}" color="{color}" :width="{width}"{flow} />'
                )
        else:
            new_lines = [
                f'<ScArrow :x1="{parent[4]:g}" :y1="{parent[5]:g}" :x2="{v["x"]:g}" :y2="{v["y2"]:g}" color="{color}" :width="{width}"{flow} />'
                for v in sorted(group, key=lambda v: v["x"])
            ]

        ops.append((group, "\n".join(new_lines)))

    if not ops:
        return inner, 0

    pieces = inner
    count = 0
    for group, newblock in sorted(ops, key=lambda o: -min(v["start"] for v in o[0])):
        for v in sorted(group, key=lambda v: -v["start"]):
            pieces = pieces[: v["start"]] + pieces[v["end"] :]
        insert_at = min(v["start"] for v in group)
        pieces = pieces[:insert_at] + newblock + pieces[insert_at:]
        count += 1
    return pieces, count


def main():
    grand = 0
    for path in sorted(ROOT.glob("*.md")):
        num = int(path.name[:3])
        if num < 21:
            continue
        text = path.read_text(encoding="utf-8")
        total = 0

        def repl(m: re.Match) -> str:
            nonlocal total
            open_t, inner, close = m.group(1), m.group(2), m.group(3)
            new_inner, n = fix_inner(inner)
            total += n
            return open_t + new_inner + close

        new_text = re.sub(
            r"(<svg\b[^>]*>)(.*?)(</svg>)",
            repl,
            text,
            flags=re.DOTALL | re.IGNORECASE,
        )
        if total and new_text != text:
            path.write_text(new_text, encoding="utf-8")
            print(f"{total:3d}  {path.name}")
            grand += total
    print(f"\nTotal fan-out groups fixed: {grand}")


if __name__ == "__main__":
    main()
