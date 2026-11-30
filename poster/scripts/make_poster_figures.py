#!/usr/bin/env python3
"""Derive poster-only variants of site figures into ../figures/ (the site sources stay untouched).

figure7_chalk_modes.html: the cat/dog figure, with ?mode=relax selecting the relaxed-rule state
so the poster can print both states side by side. The setup line is hidden (the poster caption states it).

Usage: python3 scripts/make_poster_figures.py
"""
import os

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE_FIGS = '../../submission/teaching_materials/interactive_site/figures/'
src = open(os.path.join(HERE, SITE_FIGS.replace('../../', '../'), 'figure7_chalk.html')).read()

call = "  render('strict');\n"
assert src.count(call) == 1
out = src.replace(call, "  render(location.search.indexOf('relax') !== -1 ? 'relax' : 'strict');\n")
assert out.count('url("PencilPete.ttf")') == 1
out = out.replace('url("PencilPete.ttf")', f'url("{SITE_FIGS}PencilPete.ttf")')
# poster crop is narrower than the setup line, and the caption already states it; leave room for the larger dog
assert out.count('</head>') == 1
out = out.replace('</head>', '<style>.given{display:none}.modes{margin:10px 0 44px}.slate{min-height:560px}</style>\n</head>')
os.makedirs(os.path.join(HERE, 'figures'), exist_ok=True)
dst = os.path.join(HERE, 'figures', 'figure7_chalk_modes.html')
open(dst, 'w').write(out)
print('wrote', dst)
