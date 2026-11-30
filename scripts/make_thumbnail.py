#!/usr/bin/env python3
"""Make the 320 x 256 neurips.cc thumbnail from a mid-animation capture of the kangaroo teaser figure.

Usage: uv run --with pillow python scripts/make_thumbnail.py <capture.png> <out.png>
The capture is a 1100 x 640 css px headless Chrome screenshot at 2x of
figures/dflash_diffusion_analogy_chalk-v5.html with --virtual-time-budget=3600.
"""
import sys

from PIL import Image

BOARD = (18, 41, 29)          # the chalkboard colour, #12291d
SLATE = (372, 22, 1828, 908)  # the slate inside the wooden frame, in capture pixels
REPLAY = (1660, 830, 1828, 908)  # on-screen replay button, bottom right

im = Image.open(sys.argv[1]).convert('RGB')
im.paste(BOARD, REPLAY)
slate = im.crop(SLATE)
w = 320
h = round(slate.height * w / slate.width)
slate = slate.resize((w, h), Image.LANCZOS)
out = Image.new('RGB', (320, 256), BOARD)
out.paste(slate, (0, (256 - h) // 2))
out.save(sys.argv[2])
print('wrote', sys.argv[2], out.size)
