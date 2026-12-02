"""Replace the imported MedlinePlus copies (dist/guides/N.html) with links to the live MedlinePlus pages.

The copies were frozen in September 2026 and go stale; MedlinePlus (U.S. National Library of Medicine)
keeps its pages current. Old /guides/N.html links keep working through 301 redirects in dist/_redirects.
dist/guides/guide.css stays (the 404 page and patient-guides.html use it).
"""
import json, re, pathlib
root = pathlib.Path(__file__).resolve().parent.parent / 'dist'
src = {}
for p in (root / 'guides').glob('*.html'):
    m = re.search(r'"isBasedOn":"(https://medlineplus\.gov/[^"]+)"', p.read_text())
    assert m, p
    src[p.stem] = m.group(1)
print('guides', len(src))
(root.parent / 'data' / 'medlineplus-guide-redirects.json').write_text(json.dumps(src, indent=0, sort_keys=True))

def url(i): return src[str(i)]
# 1. Search index: give each MedlinePlus entry its live URL.
idx = json.loads((root / 'patient-guide-index.json').read_text())
for x in idx:
    if x.get('kind') != 'original':
        x['url'] = url(x['id']); x['kind'] = 'medlineplus'
(root / 'patient-guide-index.json').write_text(json.dumps(idx, ensure_ascii=False, separators=(',', ':')))
# 2. Topic library mapping: add url, and link to it.
ml = (root / 'medical-library.js').read_text()
def fix(m):
    d = json.loads(m.group(1))
    for v in d.values(): v['url'] = url(v['id'])
    return 'patientGuideLinks=' + json.dumps(d, ensure_ascii=False, separators=(',', ':'))
ml, n = re.subn(r'patientGuideLinks=(\{.*?\}\})(?=[;,\n])', fix, ml, count=1); assert n == 1
ml = ml.replace('href="guides/${source.id}.html"', 'href="${source.url}"'); assert 'guides/${' not in ml
(root / 'medical-library.js').write_text(ml)
# 3. Static links in pages.
for p in root.glob('*.html'):
    s = p.read_text()
    t = re.sub(r'href="/?guides/(\d+)\.html"', lambda m: 'href="%s"' % url(m.group(1)), s)
    t = t.replace("a.href='guides/'+x.id+'.html'", "a.href=x.url||'guides/'+x.id+'.html'")
    if t != s: p.write_text(t); print('updated', p.name)
# 4. Redirects for old addresses, then remove the copies.
red = (root / '_redirects').read_text().rstrip('\n')
red += '\n\n# Retired MedlinePlus copies (December 2026): old addresses go to the live MedlinePlus page.\n'
red += ''.join('/guides/%s.html  %s  301\n' % (k, v) for k, v in sorted(src.items(), key=lambda kv: int(kv[0])))
(root / '_redirects').write_text(red)
for k in src: (root / 'guides' / f'{k}.html').unlink()
