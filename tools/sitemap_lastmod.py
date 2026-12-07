#!/usr/bin/env python3
"""Refresh <lastmod> dates in dist/pages-sitemap.xml from git history.

Each page gets the date of the last commit that changed its file, but never an
earlier date than the one already in the sitemap. In a shallow clone the oldest
(boundary) commit is ignored, because it looks as if it touched every file.

Run from the repository root:  python3 tools/sitemap_lastmod.py
"""
import pathlib
import re
import subprocess

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITEMAP = ROOT / 'dist' / 'pages-sitemap.xml'
SITE = 'https://dralexehsan.com/'


def git(*args):
    return subprocess.run(['git', *args], cwd=ROOT, capture_output=True, text=True).stdout.strip()


shallow = ROOT / '.git' / 'shallow'
rev_range = ['HEAD']
if shallow.exists():
    rev_range = ['HEAD'] + ['^' + c for c in shallow.read_text().split()]


def last_changed(path):
    return git('log', '-1', '--format=%cs', *rev_range, '--', path)


text = SITEMAP.read_text(encoding='utf-8')
changed = 0


def update(m):
    global changed
    loc, old = m.group(1), m.group(2) or ''
    rel = loc[len(SITE):] or 'index.html'
    new = last_changed('dist/' + rel.split('#')[0])
    if new and new > old:
        changed += 1
        return f'<url><loc>{loc}</loc><lastmod>{new}</lastmod></url>'
    return m.group(0)


text = re.sub(r'<url><loc>([^<]+)</loc>(?:<lastmod>(\d{4}-\d{2}-\d{2})</lastmod>)?</url>', update, text)
SITEMAP.write_text(text, encoding='utf-8')
print(f'Updated {changed} lastmod dates in {SITEMAP.relative_to(ROOT)}')

# Keep the sitemap index (dist/sitemap.xml) in step with the newest page date.
newest = max(re.findall(r'<lastmod>(\d{4}-\d{2}-\d{2})</lastmod>', text))
index = ROOT / 'dist' / 'sitemap.xml'
idx = index.read_text(encoding='utf-8')
idx = re.sub(r'(<loc>https://dralexehsan.com/pages-sitemap.xml</loc><lastmod>)[^<]+(</lastmod>)',
             lambda m: m.group(1) + newest + m.group(2), idx)
# Other child sitemaps get the date their own file last changed, so Google re-reads them.
def child_date(m):
    d = last_changed('dist/' + m.group(2))
    return m.group(1) + (d if d and d > m.group(3) else m.group(3)) + m.group(4)
idx = re.sub(r'(<loc>https://dralexehsan.com/((?!pages-)[a-z-]+sitemap\.xml)</loc><lastmod>)([^<]+)(</lastmod>)', child_date, idx)
index.write_text(idx, encoding='utf-8')
