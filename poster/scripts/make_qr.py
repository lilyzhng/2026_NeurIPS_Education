#!/usr/bin/env python3
"""Write the poster's QR codes as SVG into ../qr/.

Usage: uv run --with segno python scripts/make_qr.py
"""
import os
import segno

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'qr')
LINKS = {
    'lily': 'https://x.com/lily_gpupoor',
    'madison': 'https://x.com/Madisonkanna',
    'site': 'https://neurips2026-speculative-decoding.vercel.app/',
}
os.makedirs(OUT, exist_ok=True)
for name, url in LINKS.items():
    path = os.path.join(OUT, name + '.svg')
    segno.make(url, error='m').save(path, scale=10, border=2, dark='#12291d', light=None, xmldecl=False, svgns=True, nl=False, omitsize=True)
    print('wrote', path)
