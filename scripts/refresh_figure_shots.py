#!/usr/bin/env python3
"""Re-shoot final-frame screenshots of site figures into <site>/figures/print/.

Same capture settings as make_pdf.py's shoot(): 1100 css px wide, 2x, the
figure's finished state (?final=1 plus a virtual time budget), trimmed below.

Usage: refresh_figure_shots.py <interactive_site dir> <figures/x.html | demo/y.html> ...
"""
import os
import subprocess
import sys
import tempfile

from PIL import Image

CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
WIDTH, OVERSHOOT, BUDGET = 1100, 2600, 30000


def trim(png):
    im = Image.open(png).convert('RGB')
    bg = im.getpixel((im.width - 1, im.height - 1))
    w, h = im.size
    bottom = h
    for y in range(h - 1, 0, -1):
        row = [im.getpixel((x, y)) for x in range(0, w, 40)]
        if any(abs(p[0] - bg[0]) + abs(p[1] - bg[1]) + abs(p[2] - bg[2]) > 24 for p in row):
            bottom = min(h, y + 24)
            break
    im.crop((0, 0, w, bottom)).save(png)


def main():
    site = os.path.abspath(sys.argv[1])
    profile = tempfile.mkdtemp(prefix='chrome-shots-')
    for rel in sys.argv[2:]:
        name = os.path.basename(rel)[:-5]
        png = os.path.join(site, 'figures', 'print', name + '.png')
        url = 'file://' + os.path.join(site, rel) + '?final=1'
        subprocess.run([CHROME, '--headless=new', '--disable-gpu', f'--user-data-dir={profile}',
                        f'--window-size={WIDTH},{OVERSHOOT}', '--force-device-scale-factor=2',
                        '--hide-scrollbars', f'--virtual-time-budget={BUDGET}',
                        f'--screenshot={png}', url], check=True, capture_output=True)
        trim(png)
        print('shot', name, Image.open(png).size)


if __name__ == '__main__':
    main()
