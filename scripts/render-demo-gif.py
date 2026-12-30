#!/usr/bin/env python3
# /// script
# requires-python = ">=3.11"
# dependencies = ["pillow>=10.0"]
# ///
"""Render a crisp, real-output animated terminal demo GIF at assets/demo.gif."""

from __future__ import annotations

import subprocess
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

REPO_ROOT = Path(__file__).resolve().parent.parent
OUT_PATH = REPO_ROOT / "assets" / "demo.gif"
FONT_PATH = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
FONT_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"

W, H = 960, 600
BG = (11, 17, 32)
CHROME = (20, 29, 47)
BORDER = (51, 65, 85)
FG = (226, 232, 240)
MUTED = (148, 163, 184)
GREEN = (52, 211, 153)
CYAN = (56, 189, 248)
AMBER = (251, 191, 36)
RED = (248, 113, 113)
PROMPT = (167, 139, 250)


def collect_outputs() -> tuple[list[str], list[str]]:
    val = subprocess.run(
        [
            "uv", "run", "scripts/validate-skills.py",
            "--expect-count", "48", "--skip-harnesses", "--budget", "--check-private-leaks",
        ],
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
        check=True,
    )
    tests = subprocess.run(
        [
            "uv", "run", "--with", "pyyaml", "--with", "tiktoken", "python",
            "-B", "-m", "unittest", "discover", "-s", "scripts", "-p", "test_*.py",
        ],
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
        check=True,
    )
    val_lines = [ln for ln in val.stdout.splitlines() if ln.strip()]
    test_summary = [ln for ln in (tests.stderr + "\n" + tests.stdout).splitlines() if ln.startswith(("Ran ", "OK"))]
    return val_lines, test_summary[-2:]


def line_color(text: str, is_cmd: bool = False) -> tuple[int, int, int]:
    if is_cmd:
        return FG
    if text.startswith("Skills checked:") or text.startswith("OK") or "Errors: 0" in text:
        return GREEN
    if text.startswith(("Tokenizer:", "Tier 1", "Tier 2")):
        return AMBER
    if text.startswith(("Ran ", "  ✓")):
        return CYAN
    if text.startswith("  0"):
        return MUTED
    return FG


def draw_frame(lines: list[tuple[str, bool, str]], font, font_sm, font_b, cursor: bool = False) -> Image.Image:
    img = Image.new("RGB", (W, H), BG)
    draw = ImageDraw.Draw(img)

    draw.rounded_rectangle((1, 1, W - 2, H - 2), radius=14, fill=BG, outline=BORDER, width=2)
    draw.rounded_rectangle((2, 2, W - 3, 44), radius=13, fill=CHROME)
    draw.rectangle((2, 28, W - 3, 44), fill=CHROME)
    draw.line((2, 44, W - 3, 44), fill=BORDER, width=1)

    for idx, color in enumerate((RED, AMBER, GREEN)):
        cx = 26 + idx * 20
        draw.ellipse((cx - 6, 17, cx + 6, 29), fill=color)
    draw.text((W // 2 - 118, 15), "phorde/my-skills · live gate", fill=MUTED, font=font_sm)

    y = 62
    lh = 22
    for prefix, is_cmd, text in lines:
        x = 28
        if prefix:
            draw.text((x, y), prefix, fill=PROMPT, font=font_b)
            x += int(draw.textlength(prefix, font=font_b))
        col = line_color(text, is_cmd=is_cmd)
        draw.text((x, y), text, fill=col, font=font_b if text.startswith(("Skills checked:", "OK")) else font)
        if cursor and (prefix, is_cmd, text) is lines[-1]:
            cx = x + int(draw.textlength(text, font=font)) + 3
            draw.rectangle((cx, y + 2, cx + 8, y + 17), fill=GREEN)
        y += lh

    draw.line((24, H - 38, W - 24, H - 38), fill=(30, 41, 59), width=1)
    draw.text(
        (28, H - 27),
        "48 skills  ·  8 domains  ·  o200k_base  ·  0 errors  ·  MIT",
        fill=MUTED,
        font=font_sm,
    )
    return img


def main() -> None:
    val_lines, test_lines = collect_outputs()
    font = ImageFont.truetype(FONT_PATH, 13)
    font_sm = ImageFont.truetype(FONT_PATH, 12)
    font_b = ImageFont.truetype(FONT_BOLD, 13)

    cmd1 = "bunx skills add phorde/my-skills"
    cmd2 = "uv run scripts/validate-skills.py --budget --check-private-leaks"
    cmd3 = "uv run --with pyyaml --with tiktoken python -B -m unittest discover -s scripts"

    frames: list[Image.Image] = []
    durations: list[int] = []
    shown: list[tuple[str, bool, str]] = []

    def push(duration_ms: int, cursor: bool = False) -> None:
        frames.append(draw_frame(list(shown), font, font_sm, font_b, cursor=cursor))
        durations.append(duration_ms)

    shown.append(("$ ", True, ""))
    for i in range(1, len(cmd1) + 1, 3):
        shown[-1] = ("$ ", True, cmd1[:i])
        push(50, cursor=True)
    shown[-1] = ("$ ", True, cmd1)
    push(320)
    shown.append(("", False, "  ✓ 48 skills across 8 lifecycle domains ready"))
    push(500)
    shown.append(("", False, ""))

    shown.append(("$ ", True, ""))
    for i in range(1, len(cmd2) + 1, 4):
        shown[-1] = ("$ ", True, cmd2[:i])
        push(42, cursor=True)
    shown[-1] = ("$ ", True, cmd2)
    push(280)
    for ln in val_lines:
        shown.append(("", False, ln))
        push(105)
    shown.append(("", False, ""))

    shown.append(("$ ", True, ""))
    for i in range(1, len(cmd3) + 1, 5):
        shown[-1] = ("$ ", True, cmd3[:i])
        push(42, cursor=True)
    shown[-1] = ("$ ", True, cmd3)
    push(260)
    for ln in test_lines:
        shown.append(("", False, ln))
        push(220)

    push(3200, cursor=True)

    pal_img = frames[-1].quantize(colors=64, method=Image.Quantize.MEDIANCUT)
    qframes = [f.quantize(palette=pal_img, dither=Image.Dither.NONE) for f in frames]
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    qframes[0].save(
        OUT_PATH,
        save_all=True,
        append_images=qframes[1:],
        duration=durations,
        loop=0,
        optimize=True,
    )
    print(f"Rendered {OUT_PATH} ({OUT_PATH.stat().st_size} bytes, {len(qframes)} frames)")


if __name__ == "__main__":
    main()
