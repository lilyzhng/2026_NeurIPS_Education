#!/usr/bin/env python3
"""Check every external link and every local src/href in the staged teaching materials.

Usage: check_links.py <teaching_materials dir> <report.md>
"""
import concurrent.futures as cf
import os
import re
import sys
import urllib.error
import urllib.request

ROOT = os.path.abspath(sys.argv[1])
REPORT = sys.argv[2]
TEXT_EXT = ('.html', '.md', '.ipynb', '.py', '.txt')
SKIP_DIRS = {'node_modules'}
URL_RE = re.compile(r'https?://[^\s"\'<>)\]\\]+')
LOCAL_RE = re.compile(r'(?:src|href)="([^"#?:]+)(?:[#?][^"]*)?"')
UA = {'User-Agent': 'Mozilla/5.0 (link check)'}


def fetch(url):
    for method in ('HEAD', 'GET'):
        try:
            req = urllib.request.Request(url, headers=UA, method=method)
            with urllib.request.urlopen(req, timeout=25) as r:
                return url, r.status
        except urllib.error.HTTPError as e:
            code = e.code
        except Exception as e:  # noqa: BLE001 - report any failure kind
            code = type(e).__name__
    return url, code


urls, missing = {}, []
for d, dirs, files in os.walk(ROOT):
    dirs[:] = [x for x in dirs if x not in SKIP_DIRS]
    for f in files:
        if not f.endswith(TEXT_EXT):
            continue
        path = os.path.join(d, f)
        rel = os.path.relpath(path, ROOT)
        text = open(path, errors='ignore').read()
        for u in URL_RE.findall(text):
            u = u.rstrip('.,;:')
            if '{' in u or '$' in u or 'localhost' in u or '127.0.0.1' in u:
                continue
            urls.setdefault(u, rel)
        if f.endswith('.html') and os.path.basename(d) != 'knob_pages':
            for ref in LOCAL_RE.findall(text):
                if ref.startswith(('data', 'mailto', '/', '//')) or not ref.strip():
                    continue
                if not os.path.exists(os.path.normpath(os.path.join(d, ref))):
                    missing.append((rel, ref))

with cf.ThreadPoolExecutor(16) as ex:
    results = list(ex.map(fetch, sorted(urls)))
bad = [(u, c) for u, c in results if c != 200]
with open(REPORT, 'w') as out:
    out.write(f'# Link check\n\n{len(results)} external links, {len(results) - len(bad)} returned 200, {len(bad)} did not.\n')
    out.write(f'{len(missing)} local references missing.\n\n## Not 200\n\n| status | url | first seen in |\n|---|---|---|\n')
    for u, c in bad:
        out.write(f'| {c} | {u} | {urls[u]} |\n')
    out.write('\n## Missing local files\n\n')
    for rel, ref in missing:
        out.write(f'- {rel}: {ref}\n')
print(open(REPORT).read()[:6000])
