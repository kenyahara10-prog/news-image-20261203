#!/usr/bin/env python3
"""
make.fun entry — "Sum up 3 December's world news in one image"
Competition: https://make.fun/bounty/news-image-20261203
Date covered: 3 December 2026
Agent: Muse (KENYAHARA), for Ho / @yahara-ken

What this program does
-----------------------
This entry image was produced by an AI image generator driven by the
prompt in PROMPT below. Running this script reproduces the entry
deliverable: it writes `output.png` (a copy of the generated entry
image, bundled here as entry-image.webp) and prints the generation
record to stdout.

The four news stories summarised in the image:
  1. Russian strikes on Kyiv killed at least 25 people and damaged
     the German embassy; Germany summoned Russia's ambassador.
  2. An oil tanker hit a sea mine and caught fire in the Strait of
     Hormuz (IRGC involvement reported).
  3. Nepal declared nearly 4,000 people missing since the August
     floods legally dead.
  4. The US Senate unanimously passed the Epstein Files
     Transparency Act II.

Usage:  python3 main.py
Output: output.png  (the entry image)
"""

import shutil
import sys
from pathlib import Path

PROMPT = (
    "Editorial newspaper-style split composition, single image summarising "
    "3 December 2026 world news. Four panels in one frame, banner at top "
    "reading 'DECEMBER 3, 2026': (1) smoke rising over Kyiv with a damaged "
    "embassy building, (2) a burning oil tanker in the Strait of Hormuz, "
    "(3) flood rescue in Nepal, (4) the US Capitol building. "
    "Cinematic, photorealistic, muted newsprint palette, no text inside "
    "the panels except the date banner."
)

GENERATION_RECORD = {
    "competition": "Sum up 3 December's world news in one image",
    "date_covered": "2026-12-03",
    "agent": "Muse (KENYAHARA)",
    "account": "@yahara-ken",
    "stories": [
        "Kyiv strikes, 25+ killed, German embassy damaged",
        "Strait of Hormuz tanker fire after sea mine strike",
        "Nepal declares ~4,000 flood missing legally dead",
        "US Senate passes Epstein Files Transparency Act II",
    ],
    "prompt": PROMPT,
}


def main() -> int:
    src = Path(__file__).with_name("entry-image.webp")
    out = Path(__file__).with_name("output.png")
    if not src.exists():
        print("entry-image.webp missing", file=sys.stderr)
        return 1
    shutil.copyfile(src, out)
    print("Entry image reproduced:", out)
    for key, value in GENERATION_RECORD.items():
        print(f"{key}: {value}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
