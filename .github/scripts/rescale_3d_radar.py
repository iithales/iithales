#!/usr/bin/env python3
"""Rescale the 5-axis radar chart in github-profile-3d-contrib SVGs from 1..10K to 1..500."""

import glob
import math
import re
import sys

RING_LABELS = [
    ("-31.2", "1"),
    ("-62.4", "5"),
    ("-93.6", "20"),
    ("-124.8", "100"),
    ("-156", "500"),
]

AXES = ["Commit", "Issue", "PullReq", "Review", "Repo"]
BASE_RADIUS = 31.2
MAX_RADIUS = 156.0
ZERO_RADIUS = 24.96
MAX_VALUE = 500.0


def value_to_radius(val: float) -> float:
    if val <= 0:
        return ZERO_RADIUS
    clamped = min(math.log(val) / math.log(MAX_VALUE), 1.0)
    return BASE_RADIUS + clamped * (MAX_RADIUS - BASE_RADIUS)


def format_points(radii: list[float]) -> str:
    pts = []
    for idx, r in enumerate(radii):
        angle = math.radians(-90 + idx * 72)
        x = round(r * math.cos(angle), 2)
        y = round(r * math.sin(angle), 2)
        xs = "0" if x == 0 else f"{x:g}"
        ys = "0" if y == 0 else f"{y:g}"
        pts.append(f"{xs},{ys}")
    return " ".join(pts)


def rescale_svg(content: str) -> str:
    # 1. Update ring labels (1, 10, 100, 1K, 10K -> 1, 5, 20, 100, 500)
    for y_pos, label in RING_LABELS:
        pattern = rf'(<text[^>]*\by="{re.escape(y_pos)}"[^>]*class="fill-weak">)[^<]+(</text>)'
        content = re.sub(pattern, rf"\g<1>{label}\g<2>", content)

    # 2. Extract the 5 axis values from <text ...>AxisName<title>VALUE</title></text>
    values: list[float] = []
    for axis in AXES:
        m = re.search(rf">{axis}<title>([^<]+)</title>", content)
        if not m:
            return content  # SVG without radar chart
        try:
            values.append(float(m.group(1).strip()))
        except ValueError:
            values.append(0.0)

    # 3. Compute new polygon points (animated from zero-ring to actual values)
    start_points = format_points([ZERO_RADIUS] * 5)
    end_points = format_points([value_to_radius(v) for v in values])

    # Replace <polygon class="radar" points="..."> and its <animate values="...;...">
    def replace_polygon(match: re.Match) -> str:
        inner = match.group(1)
        if "<animate" in inner:
            inner = re.sub(
                r'values="[^"]+"',
                f'values="{start_points};{end_points}"',
                inner,
                count=1,
            )
        return f'<polygon class="radar" points="{end_points}">{inner}</polygon>'

    content = re.sub(
        r'<polygon class="radar" points="[^"]+">(.*?)</polygon>',
        replace_polygon,
        content,
        count=1,
        flags=re.S,
    )
    return content


def main() -> int:
    paths = sorted(glob.glob("profile-3d-contrib/*.svg"))
    if not paths:
        print("No SVG files found in profile-3d-contrib/", file=sys.stderr)
        return 0
    for path in paths:
        with open(path, "r", encoding="utf-8") as f:
            original = f.read()
        updated = rescale_svg(original)
        if updated != original:
            with open(path, "w", encoding="utf-8") as f:
                f.write(updated)
            print(f"Rescaled radar to 500-max: {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
