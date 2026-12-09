"""Checks the patient guide search index (dist/patient-guide-index.json).

Since Dec 2, 2026 the copied MedlinePlus pages are retired: MedlinePlus entries link to
medlineplus.gov, and original entries link to pages in dist/. This checks both kinds.
"""
from pathlib import Path
from urllib.parse import urlparse
import json
import xml.etree.ElementTree as ET

root = Path('dist')
index = json.loads((root / 'patient-guide-index.json').read_text())
assert isinstance(index, list) and index, 'index is empty'

seen = set()
originals = medline = 0
for entry in index:
    for key in ('title', 'url', 'language'):
        assert entry.get(key), (key, entry)
    assert entry['language'] in ('English', 'Spanish', 'Español'), entry
    pair = (entry['url'], entry['language'])
    assert pair not in seen, ('duplicate entry', pair)
    seen.add(pair)
    parsed = urlparse(entry['url'])
    if parsed.scheme:
        assert parsed.scheme == 'https', entry['url']
        assert parsed.netloc.endswith('medlineplus.gov'), entry['url']
        medline += 1
    else:
        path = root / entry['url'].split('#')[0]
        assert path.exists(), ('missing original page', entry['url'])
        originals += 1

ET.parse(root / 'sitemap.xml')
print(f'PASS {len(index)} index entries: {originals} original pages found, '
      f'{medline} MedlinePlus links on https://medlineplus.gov, sitemap XML valid')
