#!/usr/bin/env python3
"""
Upgrade raw SVG connector paths/lines (+ optional polygons / marker-end)
into <ScArrow> components to match early-session diagram style.

Usage:
  python3 scripts/upgrade-arrows.py              # all sessions 021+
  python3 scripts/upgrade-arrows.py 039 067      # specific session numbers
  python3 scripts/upgrade-arrows.py --dry-run
"""

from __future__ import annotations

import argparse
import math
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "sessions"

# Colors that typically represent live request / data traffic → flow animation
FLOW_COLORS = {
    "#7dd3fc",
    "#5eead4",
    "#34d399",
    "#a5b4fc",
    "#d8b4fe",
    "#f4c14a",
    "#bae6fd",
    "#99f6e4",
    "#c4b5fd",
    "#e9d5ff",
}

# Colors that typically represent errors / bad paths → static (or dashed)
NO_FLOW_COLORS = {
    "#fb7185",
    "#f87171",
    "#fecaca",
    "#93a6bd",
    "#94a3b8",
    "#64748b",
    "#6d829b",
    "#2a3f5c",
}

PATH_TAG = re.compile(
    r"<path\b([^>]*)\bd=\"([^\"]+)\"([^>]*)/?>",
    re.IGNORECASE,
)
LINE_TAG = re.compile(
    r"<line\b([^>]*)/?>",
    re.IGNORECASE,
)
POLYGON_TAG = re.compile(
    r"<polygon\b([^>]*)/?>",
    re.IGNORECASE,
)
ATTR = re.compile(r'([\w:-]+)\s*=\s*"([^"]*)"')
NUM = r"(-?\d+(?:\.\d+)?)"


def parse_attrs(s: str) -> dict[str, str]:
    return {m.group(1): m.group(2) for m in ATTR.finditer(s)}


def fmt_num(n: float) -> str:
    if abs(n - round(n)) < 1e-6:
        return str(int(round(n)))
    return f"{n:.2f}".rstrip("0").rstrip(".")


def fmt_prop(name: str, value) -> str:
    if isinstance(value, bool):
        return name if value else ""
    if isinstance(value, (int, float)):
        return f':{name}="{fmt_num(value)}"'
    if isinstance(value, list):
        pts = ",".join(f"[{fmt_num(x)},{fmt_num(y)}]" for x, y in value)
        return f':{name}="[{pts}]"'
    return f'{name}="{value}"'


def build_scarrow(
    *,
    x1=None,
    y1=None,
    x2=None,
    y2=None,
    points=None,
    color="#6d829b",
    width=None,
    dashed=False,
    flow=False,
    no_head=False,
    both=False,
) -> str:
    props = []
    if points is not None:
        props.append(fmt_prop("points", points))
    else:
        props.append(fmt_prop("x1", x1))
        props.append(fmt_prop("y1", y1))
        props.append(fmt_prop("x2", x2))
        props.append(fmt_prop("y2", y2))
    props.append(fmt_prop("color", color))
    if width is not None and abs(float(width) - 2.5) > 0.05:
        props.append(fmt_prop("width", float(width)))
    if dashed:
        props.append("dashed")
    if flow:
        props.append("flow")
    if no_head:
        props.append("noHead")
    if both:
        props.append("both")
    props = [p for p in props if p]
    return "<ScArrow " + " ".join(props) + " />"


def parse_path_d(d: str):
    """Return list of (cmd, args) from a simple SVG path."""
    tokens = re.findall(r"[MmLlHhVvCcQqTtSsAaZz]|-?\d+(?:\.\d+)?(?:e[+-]?\d+)?", d)
    cmds = []
    i = 0
    while i < len(tokens):
        t = tokens[i]
        if re.match(r"[A-Za-z]", t):
            cmd = t
            i += 1
            args = []
            while i < len(tokens) and not re.match(r"[A-Za-z]", tokens[i]):
                args.append(float(tokens[i]))
                i += 1
            cmds.append((cmd, args))
        else:
            break
    return cmds


def path_to_points(d: str):
    """Convert M/L/H/V/(approx C/Q) path to polyline points. Returns None if unsupported."""
    cmds = parse_path_d(d)
    if not cmds or cmds[0][0] not in ("M", "m"):
        return None
    for cmd, _ in cmds:
        if cmd in "TtSsAa":  # smooth/arc — rare; leave alone
            return None
        if cmd == "Z" or cmd == "z":
            return None

    points = []
    x = y = 0.0
    for cmd, args in cmds:
        if cmd == "M":
            x, y = args[0], args[1]
            points.append([x, y])
            for j in range(2, len(args), 2):
                x, y = args[j], args[j + 1]
                points.append([x, y])
        elif cmd == "m":
            x += args[0]
            y += args[1]
            points.append([x, y])
            for j in range(2, len(args), 2):
                x += args[j]
                y += args[j + 1]
                points.append([x, y])
        elif cmd == "L":
            for j in range(0, len(args), 2):
                x, y = args[j], args[j + 1]
                points.append([x, y])
        elif cmd == "l":
            for j in range(0, len(args), 2):
                x += args[j]
                y += args[j + 1]
                points.append([x, y])
        elif cmd == "H":
            for a in args:
                x = a
                points.append([x, y])
        elif cmd == "h":
            for a in args:
                x += a
                points.append([x, y])
        elif cmd == "V":
            for a in args:
                y = a
                points.append([x, y])
        elif cmd == "v":
            for a in args:
                y += a
                points.append([x, y])
        elif cmd == "C":
            # Approximate cubic as start → cp1 → cp2 → end (ScArrow polyline)
            for j in range(0, len(args), 6):
                x1, y1, x2, y2, x, y = args[j : j + 6]
                points.append([x1, y1])
                points.append([x2, y2])
                points.append([x, y])
        elif cmd == "c":
            for j in range(0, len(args), 6):
                x1 = x + args[j]
                y1 = y + args[j + 1]
                x2 = x + args[j + 2]
                y2 = y + args[j + 3]
                x = x + args[j + 4]
                y = y + args[j + 5]
                points.append([x1, y1])
                points.append([x2, y2])
                points.append([x, y])
        elif cmd == "Q":
            for j in range(0, len(args), 4):
                x1, y1, x, y = args[j : j + 4]
                points.append([x1, y1])
                points.append([x, y])
        elif cmd == "q":
            for j in range(0, len(args), 4):
                x1 = x + args[j]
                y1 = y + args[j + 1]
                x = x + args[j + 2]
                y = y + args[j + 3]
                points.append([x1, y1])
                points.append([x, y])
        else:
            return None

    out = []
    for p in points:
        if not out or abs(out[-1][0] - p[0]) > 1e-6 or abs(out[-1][1] - p[1]) > 1e-6:
            out.append(p)
    if len(out) < 2:
        return None
    return out


def is_arrow_head_polygon(attrs: dict) -> bool:
    """True for small triangular polygons used as arrow heads."""
    pts_s = attrs.get("points", "")
    nums = [float(x) for x in re.findall(NUM, pts_s)]
    if len(nums) != 6:
        return False
    pts = [(nums[i], nums[i + 1]) for i in range(0, 6, 2)]
    # Bounding box should be tiny (arrow head)
    xs = [p[0] for p in pts]
    ys = [p[1] for p in pts]
    if max(xs) - min(xs) > 28 or max(ys) - min(ys) > 28:
        return False
    return True


def remove_orphaned_arrow_polygons(svg_inner: str) -> str:
    """Drop leftover arrow-head polygons after ScArrow conversion."""
    # Collect ScArrow endpoints roughly from the string
    ends = []
    for m in re.finditer(r"<ScArrow\b([^>]*)/?>", svg_inner):
        attrs = parse_attrs(m.group(1).replace(":", ""))  # :x2=".." → x2 after strip fails
        # parse with leading colon support
        raw = m.group(1)
        kv = {k.lstrip(":"): v for k, v in parse_attrs(raw).items()}
        # also handle :points
        pts_m = re.search(r':points="\[(.*?)\]"', raw)
        if pts_m:
            nums = [float(x) for x in re.findall(NUM, pts_m.group(1))]
            if len(nums) >= 4:
                ends.append((nums[-2], nums[-1]))
                ends.append((nums[0], nums[1]))
            continue
        try:
            if "x2" in kv and "y2" in kv:
                ends.append((float(kv["x2"]), float(kv["y2"])))
            if "x1" in kv and "y1" in kv:
                ends.append((float(kv["x1"]), float(kv["y1"])))
        except ValueError:
            pass

    def drop_poly(m: re.Match) -> str:
        attrs = parse_attrs(m.group(1))
        if not is_arrow_head_polygon(attrs):
            return m.group(0)
        tip = polygon_tip_direction(attrs.get("points", ""))
        if tip is None:
            return m.group(0)
        nums = [float(x) for x in re.findall(NUM, attrs.get("points", ""))]
        poly_pts = [(nums[i], nums[i + 1]) for i in range(0, 6, 2)]
        for ex, ey in ends:
            if math.hypot(tip[0] - ex, tip[1] - ey) < 24:
                return ""
            # base of triangle also often sits on the endpoint
            for px, py in poly_pts:
                if math.hypot(px - ex, py - ey) < 14:
                    return ""
        return m.group(0)

    return POLYGON_TAG.sub(drop_poly, svg_inner)


def polygon_tip_direction(points_attr: str):
    """Infer arrow tip from triangle polygon. Returns (tip_x, tip_y) or None."""
    nums = [float(x) for x in re.findall(NUM, points_attr)]
    if len(nums) < 6:
        return None
    pts = [(nums[i], nums[i + 1]) for i in range(0, 6, 2)]
    # Tip is usually the middle vertex in our diagrams, but pick farthest from base midpoint
    # Use: the vertex that is not on the shared base with the other two being equidistant
    # Simpler heuristic: tip is the unique x or unique y among the three
    xs = [p[0] for p in pts]
    ys = [p[1] for p in pts]
    # If two share x, tip is the other; if two share y, tip is the other
    for i, p in enumerate(pts):
        others = [pts[j] for j in range(3) if j != i]
        if abs(others[0][0] - others[1][0]) < 0.5 and abs(p[0] - others[0][0]) > 0.5:
            return p
        if abs(others[0][1] - others[1][1]) < 0.5 and abs(p[1] - others[1][1]) > 0.5:
            return p
    # Fallback: middle listed point (common in these decks)
    return pts[1]


def should_flow(color: str, dashed: bool, width: float | None) -> bool:
    c = color.lower()
    if c in NO_FLOW_COLORS:
        return False
    if dashed and c in {"#f4c14a", "#5eead4", "#34d399"}:
        # dashed often = ack / secondary; keep static unless thick traffic
        if width is not None and width >= 2.4:
            return c in FLOW_COLORS
        return False
    return c in FLOW_COLORS


def is_divider_line(attrs: dict) -> bool:
    """Vertical/horizontal rules used as panel dividers, not data arrows."""
    try:
        x1, y1 = float(attrs["x1"]), float(attrs["y1"])
        x2, y2 = float(attrs["x2"]), float(attrs["y2"])
    except (KeyError, ValueError):
        return True
    stroke = attrs.get("stroke", "").lower()
    # Panel dividers are usually dark slate
    if stroke in {"#2a3f5c", "#1e293b", "#334155"}:
        return True
    length = math.hypot(x2 - x1, y2 - y1)
    if length > 180 and stroke in {"#fb7185", "#f87171"} and "dash" in attrs.get("stroke-dasharray", ""):
        # long dashed red vertical = cut/break divider
        return True
    return False


def is_connector_path(attrs: dict, d: str) -> bool:
    """Filter out decorative strokes, grid lines, filled shapes."""
    if "fill" in attrs and attrs["fill"] not in ("none", "transparent", ""):
        # filled paths are shapes
        if attrs.get("fill") != "none":
            return False
    stroke = attrs.get("stroke")
    if not stroke:
        return False
    # opacity-only faint annotations sometimes; still convert if they look like connectors
    pts = path_to_points(d)
    if pts is None:
        return False
    # Skip near-zero length
    total = 0.0
    for i in range(len(pts) - 1):
        total += math.hypot(pts[i + 1][0] - pts[i][0], pts[i + 1][1] - pts[i][1])
    if total < 8:
        return False
    return True


def convert_path_attrs(attrs: dict, points: list, had_explicit_head: bool) -> str:
    # Always draw a head so direction is obvious (matches early-session style).
    color = attrs.get("stroke", "#6d829b")
    width = float(attrs["stroke-width"]) if "stroke-width" in attrs else None
    dashed = "stroke-dasharray" in attrs
    flow = should_flow(color, dashed, width)

    if len(points) == 2:
        return build_scarrow(
            x1=points[0][0],
            y1=points[0][1],
            x2=points[1][0],
            y2=points[1][1],
            color=color,
            width=width,
            dashed=dashed,
            flow=flow,
        )
    return build_scarrow(
        points=points,
        color=color,
        width=width,
        dashed=dashed,
        flow=flow,
    )


def strip_marker_end(attrs: dict) -> dict:
    return {k: v for k, v in attrs.items() if k != "marker-end" and k != "marker-start"}


def process_svg_inner(svg_inner: str) -> tuple[str, int]:
    """Convert connectors inside one <svg>...</svg> body. Returns (new_inner, count)."""
    # Work with a list of replacements over the original string via scanning
    # Strategy: find path tags; peek at following sibling polygon; convert.

    count = 0
    out = []
    i = 0
    text = svg_inner

    while i < len(text):
        # Find next path or line
        m_path = PATH_TAG.search(text, i)
        m_line = LINE_TAG.search(text, i)

        candidates = []
        if m_path:
            candidates.append(("path", m_path))
        if m_line:
            candidates.append(("line", m_line))
        if not candidates:
            out.append(text[i:])
            break

        kind, m = min(candidates, key=lambda x: x[1].start())
        out.append(text[i : m.start()])

        if kind == "path":
            pre, d, post = m.group(1), m.group(2), m.group(3)
            attrs = parse_attrs(pre + " " + post)
            attrs = strip_marker_end(attrs) if "marker-end" in attrs or "marker-start" in attrs else attrs
            raw_attrs = parse_attrs(pre + " " + post)
            had_marker = "marker-end" in raw_attrs or "marker-start" in raw_attrs

            if not is_connector_path(raw_attrs, d):
                out.append(m.group(0))
                i = m.end()
                continue

            points = path_to_points(d)
            if points is None:
                out.append(m.group(0))
                i = m.end()
                continue

            # Look ahead for companion polygon (arrow head)
            rest = text[m.end() :]
            rest_lstrip = rest.lstrip()
            ws_len = len(rest) - len(rest_lstrip)
            poly_m = POLYGON_TAG.match(rest_lstrip)
            has_head = had_marker
            consume_poly = False
            if poly_m:
                poly_attrs = parse_attrs(poly_m.group(1))
                fill = poly_attrs.get("fill", "").lower()
                stroke = raw_attrs.get("stroke", "").lower()
                # Companion head if fill matches stroke color
                if fill and stroke and fill == stroke:
                    has_head = True
                    consume_poly = True
                elif fill and stroke and fill.replace(" ", "") == stroke.replace(" ", ""):
                    has_head = True
                    consume_poly = True
                else:
                    # Also accept if tip is near path end
                    tip = polygon_tip_direction(poly_attrs.get("points", ""))
                    if tip and math.hypot(tip[0] - points[-1][0], tip[1] - points[-1][1]) < 20:
                        has_head = True
                        consume_poly = True

            arrow = convert_path_attrs(raw_attrs, points, had_explicit_head=has_head)
            out.append(arrow)
            count += 1
            i = m.end()
            if consume_poly:
                i = m.end() + ws_len + poly_m.end()
            continue

        # line
        attrs = parse_attrs(m.group(1))
        if is_divider_line(attrs):
            out.append(m.group(0))
            i = m.end()
            continue
        if "stroke" not in attrs or "x1" not in attrs:
            out.append(m.group(0))
            i = m.end()
            continue
        try:
            x1, y1 = float(attrs["x1"]), float(attrs["y1"])
            x2, y2 = float(attrs["x2"]), float(attrs["y2"])
        except ValueError:
            out.append(m.group(0))
            i = m.end()
            continue
        if math.hypot(x2 - x1, y2 - y1) < 8:
            out.append(m.group(0))
            i = m.end()
            continue

        color = attrs.get("stroke", "#6d829b")
        width = float(attrs["stroke-width"]) if "stroke-width" in attrs else None
        dashed = "stroke-dasharray" in attrs
        had_marker = "marker-end" in attrs
        flow = should_flow(color, dashed, width) and (had_marker or True)
        arrow = build_scarrow(
            x1=x1, y1=y1, x2=x2, y2=y2, color=color, width=width, dashed=dashed, flow=flow and color.lower() in FLOW_COLORS
        )
        out.append(arrow)
        count += 1
        i = m.end()

    result = "".join(out)
    result = remove_orphaned_arrow_polygons(result)
    return result, count


def remove_unused_markers(content: str) -> str:
    """Remove <defs>…marker… blocks that are no longer referenced."""
    # Find remaining marker-end / marker-start urls
    used = set(re.findall(r"url\(#([^\)]+)\)", content))

    def scrub_defs(m: re.Match) -> str:
        body = m.group(0)
        # Remove unused marker elements
        def keep_marker(mm: re.Match) -> str:
            mid = re.search(r'id="([^"]+)"', mm.group(0))
            if mid and mid.group(1) in used:
                return mm.group(0)
            return ""

        new_body = re.sub(r"<marker\b[^>]*>.*?</marker>", keep_marker, body, flags=re.DOTALL)
        # If defs empty (only whitespace), drop it
        inner = re.sub(r"</?defs[^>]*>", "", new_body)
        if not inner.strip():
            return ""
        return new_body

    return re.sub(r"<defs\b[^>]*>.*?</defs>", scrub_defs, content, flags=re.DOTALL)


def process_file(path: Path, dry_run: bool = False) -> int:
    text = path.read_text(encoding="utf-8")
    total = 0

    def repl_svg(m: re.Match) -> str:
        nonlocal total
        open_tag, inner, close = m.group(1), m.group(2), m.group(3)
        new_inner, n = process_svg_inner(inner)
        total += n
        return open_tag + new_inner + close

    new_text = re.sub(
        r"(<svg\b[^>]*>)(.*?)(</svg>)",
        repl_svg,
        text,
        flags=re.DOTALL | re.IGNORECASE,
    )
    new_text = remove_unused_markers(new_text)

    if total and not dry_run and new_text != text:
        path.write_text(new_text, encoding="utf-8")
    return total


def session_files(nums: list[int] | None) -> list[Path]:
    files = sorted(ROOT.glob("*.md"))
    out = []
    for f in files:
        try:
            n = int(f.name[:3])
        except ValueError:
            continue
        if n < 21:
            continue
        if nums is not None and n not in nums:
            continue
        out.append(f)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("sessions", nargs="*", help="session numbers e.g. 39 67")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()
    nums = [int(x) for x in args.sessions] if args.sessions else None

    grand = 0
    for f in session_files(nums):
        n = process_file(f, dry_run=args.dry_run)
        if n:
            print(f"{n:4d}  {f.name}")
            grand += n
    print(f"\nTotal conversions: {grand}" + (" (dry-run)" if args.dry_run else ""))


if __name__ == "__main__":
    main()
