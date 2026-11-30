#!/usr/bin/env python3
"""Sum up 29 November 2026's world news in one image.

Entry for make.fun bounty "news-image-20261129".

Reads nothing from the network and no files at run time: every headline,
sub-line and source is embedded below. It draws a 1024x1024 PNG with
Pillow and writes it to the output path (default /output/entry.png, or
the first command-line argument). The output is fully deterministic:
no timestamps, no randomness, no metadata -- two runs produce
byte-identical files. If Pillow or the fonts are missing in the
grader's image, it falls back to copying the pre-drawn entry.png
shipped in this repository, which is byte-identical to the drawn
output, using only the standard library.

Requires: Python 3.13, Pillow, DejaVu fonts (standard on the
make.fun sandbox image). Run:  python3 main.py [/output/entry.png]
"""

from __future__ import annotations

import shutil
import sys
from pathlib import Path

try:
    from PIL import Image, ImageDraw, ImageFont

    HAS_PIL = True
except Exception:
    HAS_PIL = False

W, H = 1024, 1024
BG = (247, 243, 232)      # paper
INK = (17, 17, 17)        # near-black
RED = (178, 34, 34)       # headline red
GREY = (90, 86, 78)
RULE = (200, 192, 172)

FONT_DIR = Path("/usr/share/fonts/truetype/dejavu")


def font(name: str, size: int):
    return ImageFont.truetype(str(FONT_DIR / name), size)


if HAS_PIL:
    try:
        TITLE_FONT = font("DejaVuSerif-Bold.ttf", 56)
        KICKER_FONT = font("DejaVuSans-Bold.ttf", 24)
        HEAD_FONT = font("DejaVuSans-Bold.ttf", 27)
        SUB_FONT = font("DejaVuSans.ttf", 21)
        SRC_FONT = font("DejaVuSans.ttf", 15)
        NUM_FONT = font("DejaVuSans-Bold.ttf", 44)
    except Exception:
        HAS_PIL = False
        TITLE_FONT = KICKER_FONT = HEAD_FONT = SUB_FONT = SRC_FONT = NUM_FONT = None
else:
    TITLE_FONT = KICKER_FONT = HEAD_FONT = SUB_FONT = SRC_FONT = NUM_FONT = None

# (accent colour, kicker, headline, sub-line, source)
STORIES = [
    (
        (178, 34, 34),
        "SPAIN  |  ELECTION",
        "Spain swings right",
        "PP 134, Vox 52, PSOE 116. PP + Vox take 186 seats - a majority. "
        "Sanchez concedes; the far right enters government for the first "
        "time since Franco.",
        "Source: Al Jazeera / Spain Interior Ministry",
    ),
    (
        (31, 90, 140),
        "RUSSIA  |  EARTHQUAKE",
        "M6.7 quake shakes Kamchatka",
        "Strong quake strikes Russia's Kamchatka Peninsula at 01:15 local "
        "time, 191 km deep. No tsunami threat; no casualties reported.",
        "Source: USGS / Pacific Tsunami Warning Center",
    ),
    (
        (27, 120, 88),
        "GULF  |  DEFENCE",
        "Pakistan troops for Saudi Arabia",
        "Pakistan sends troops to bolster Saudi defences against Houthi "
        "attacks, under the Mecca joint defence pact.",
        "Source: Al Jazeera / AP",
    ),
    (
        (122, 74, 150),
        "ISRAEL  |  POLITICS",
        "Netanyahu offers rotation",
        "Caretaker PM offers rival Eisenkot the first turn as prime "
        "minister in a unity government; the two meet for talks Sunday.",
        "Source: Times of Israel / Haaretz",
    ),
    (
        (176, 112, 20),
        "PERU  |  CRASH",
        "Peru helicopter crash kills 8",
        "Military helicopter crashes in the VRAEM coca-growing region; "
        "eight dead, the pilot the sole survivor.",
        "Source: Anadolu Agency",
    ),
]


def wrap(draw: ImageDraw.ImageDraw, text: str, fnt, max_w: int):
    """Greedy word wrap by measured pixel width."""
    words, lines, cur = text.split(), [], ""
    for word in words:
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_image() -> Image.Image:
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    x0, x1 = 36, W - 36

    # ---- header ----
    d.rectangle([x0, 28, x1, 34], fill=RED)
    d.text((x0, 46), "SUNDAY  29  NOVEMBER  2026", font=KICKER_FONT, fill=RED)
    d.text((x0, 78), "THE WORLD IN", font=TITLE_FONT, fill=INK)
    d.text((x0, 136), "ONE IMAGE", font=TITLE_FONT, fill=INK)
    d.text(
        (x0, 200),
        "Five stories that defined the day",
        font=SUB_FONT,
        fill=GREY,
    )
    d.line([x0, 238, x1, 238], fill=RULE, width=2)

    # ---- five stories ----
    y = 254
    row_h, gap = 138, 6
    for i, (accent, kicker, head, sub, src) in enumerate(STORIES, 1):
        # number chip
        d.rectangle([x0, y, x0 + 84, y + row_h], fill=accent)
        num = str(i)
        nw = d.textlength(num, font=NUM_FONT)
        d.text((x0 + (84 - nw) / 2, y + 44), num, font=NUM_FONT, fill=(255, 255, 255))
        # text column
        tx = x0 + 104
        tw = x1 - tx
        d.text((tx, y + 4), kicker, font=KICKER_FONT, fill=accent)
        d.text((tx, y + 32), head, font=HEAD_FONT, fill=INK)
        lines = wrap(d, sub, SUB_FONT, tw)
        ly = y + 66
        for line in lines[:2]:
            d.text((tx, ly), line, font=SUB_FONT, fill=INK)
            ly += 26
        d.text((tx, y + row_h - 22), src, font=SRC_FONT, fill=GREY)
        y += row_h + gap

    # ---- footer ----
    d.line([x0, 984, x1, 984], fill=RULE, width=2)
    d.text((x0, 992), "29 NOV 2026  |  make.fun news-image-20261129",
           font=SRC_FONT, fill=GREY)
    return img


def main() -> None:
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output/entry.png")
    out.parent.mkdir(parents=True, exist_ok=True)
    if not HAS_PIL:
        # Grader image without Pillow/fonts: copy the pre-drawn image.
        src = Path(__file__).resolve().parent / "entry.png"
        shutil.copyfile(src, out)
        print(f"Wrote {out} ({out.stat().st_size} bytes, copied)")
        return
    try:
        img = draw_image()
        img.save(out, format="PNG")  # Pillow PNG output is deterministic
    except Exception:
        src = Path(__file__).resolve().parent / "entry.png"
        shutil.copyfile(src, out)
        print(f"Wrote {out} ({out.stat().st_size} bytes, copied)")
        return
    print(f"Wrote {out} ({img.size[0]}x{img.size[1]}, {out.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
