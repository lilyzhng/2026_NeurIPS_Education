#!/usr/bin/env python3
"""Make the 320 x 256 neurips.cc thumbnail: the title over a mid-animation capture of the kangaroo teaser figure.

Usage: uv run --with pillow python scripts/make_thumbnail.py <capture.png> <out.png>
The capture is a 1100 x 640 css px headless Chrome screenshot at 2x of
figures/dflash_diffusion_analogy_chalk-v5.html with --virtual-time-budget=3600.
"""
import os
import sys

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONT = os.path.join(HERE, 'submission/teaching_materials/interactive_site/figures/PencilPete.ttf')
BOARD = (18, 41, 29)          # the chalkboard colour, #12291d
CHALK = (245, 244, 239)
PANELS = (404, 50, 1796, 740)  # the two kangaroo panels, in capture pixels
W, H, S = 320, 256, 4          # draw at 4x, then downsample
TITLE = 'Speculative Decoding'

im = Image.open(sys.argv[1]).convert('RGB')
panels = im.crop(PANELS)
pw = W * S
ph = round(panels.height * pw / panels.width)
panels = panels.resize((pw, ph), Image.LANCZOS)

out = Image.new('RGB', (W * S, H * S), BOARD)
out.paste(panels, (0, H * S - ph))
draw = ImageDraw.Draw(out)
size = 10
while draw.textlength(TITLE, font=ImageFont.truetype(FONT, size + 2)) < (W - 20) * S:
    size += 2
font = ImageFont.truetype(FONT, size)
box = draw.textbbox((0, 0), TITLE, font=font)
top = H * S - ph
draw.text(((W * S - (box[2] - box[0])) / 2 - box[0], (top - (box[3] - box[1])) / 2 - box[1]), TITLE, font=font, fill=CHALK)
out.resize((W, H), Image.LANCZOS).save(sys.argv[2])
print('wrote', sys.argv[2])
