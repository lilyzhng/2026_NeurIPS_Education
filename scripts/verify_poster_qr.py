#!/usr/bin/env python3
"""Decode every QR code in a rendered poster PDF and compare with the expected links.

Usage: uv run --with opencv-python-headless --with numpy python scripts/verify_poster_qr.py <poster.pdf>
"""
import subprocess
import sys
import tempfile

import cv2

EXPECTED = ['https://x.com/lily_gpupoor', 'https://x.com/Madisonkanna',
            'https://neurips2026-speculative-decoding.vercel.app/']
pdf = sys.argv[1]
base = tempfile.mkdtemp() + '/p'
subprocess.run(['pdftoppm', '-r', '100', '-png', '-singlefile', pdf, base], check=True, stderr=subprocess.DEVNULL)
img = cv2.imread(base + '.png')
ok, texts, points, _ = cv2.QRCodeDetector().detectAndDecodeMulti(img)
found = sorted(zip([p[:, 0].min() for p in points], texts, [p[:, 0].max() - p[:, 0].min() for p in points])) if ok else []
decoded = [t for _, t, _ in found]
for x, t, w in found:
    print(f'x={x / 100 * 25.4:6.1f} mm  size={w / 100 * 25.4:5.1f} mm  {t}')
print('MATCH' if decoded == EXPECTED else f'MISMATCH: expected {EXPECTED}')
sys.exit(0 if decoded == EXPECTED else 1)
