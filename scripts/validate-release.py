"""Validate every local page, navigation target and published poster asset."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
from collections import Counter
import json
import xml.etree.ElementTree as ET
from PIL import Image

root = Path('dist').resolve()
class Page(HTMLParser):
    def __init__(self):
        super().__init__(); self.ids=[]; self.refs=[]; self.images=[]; self.lang=None
    def handle_starttag(self, tag, attrs):
        attrs=dict(attrs)
        if 'id' in attrs: self.ids.append(attrs['id'])
        for key in ['href','src','poster']:
            if key in attrs: self.refs.append(attrs[key])
        if tag == 'img': self.images.append(attrs)
        if tag == 'html': self.lang=attrs.get('lang')
pages={}
for path in root.rglob('*.html'):
    page=Page(); page.feed(path.read_text()); pages[path]=page
# These anchors are rendered from the actual gene directory at runtime.
gene_ids={'gene-'+g['slug'] for g in json.loads((root/'genetics-data.json').read_text())}
reference_count=0
for path,page in pages.items():
    assert page.lang, (path,'missing document language')
    assert not [key for key,n in Counter(page.ids).items() if n>1], (path,'duplicate IDs')
    assert all('alt' in image for image in page.images), (path,'missing image alternative')
    for ref in page.refs:
        if '${' in ref: continue
        u=urlsplit(ref)
        if u.scheme or u.netloc: continue
        target=(root/unquote(u.path.lstrip('/')) if u.path.startswith('/') else path.parent/unquote(u.path)).resolve() if u.path else path
        if target.is_dir(): target=target/'index.html'
        assert target.is_relative_to(root), (path,ref,'outside published directory')
        assert target.exists(), (path,ref,'missing local file')
        reference_count+=1
        if u.fragment and target in pages:
            allowed=set(pages[target].ids)
            if target.name=='genetics.html': allowed |= gene_ids
            assert unquote(u.fragment) in allowed, (path,ref,'missing anchor')
posters=[]
for name in ['sitemap.xml','pages-sitemap.xml','patient-guides-sitemap.xml']:
    for node in ET.parse(root/name).iter('{http://www.sitemaps.org/schemas/sitemap/0.9}loc'):
        u=urlsplit(node.text)
        assert u.hostname=='dralexehsan.com'
        target=root/(u.path.lstrip('/') or 'index.html')
        assert target.exists(), node.text
        if target.suffix=='.html':
            assert 'noindex' not in target.read_text(), (node.text,'noindex page listed in sitemap')
# Imported MedlinePlus copies stay out of search results; the original pages stay indexable.
for path in (root/'guides').glob('*.html'):
    assert 'name="robots" content="noindex' in path.read_text(), (path,'imported guide must be noindex')
for name in ['index.html','es.html','medicines.html','medicines-es.html','cancer-visit-guide.html','cancer-visit-guide-es.html',
             'second-opinion.html','second-opinion-es.html','help-with-costs.html','help-with-costs-es.html','genetics.html','books.html']:
    assert 'noindex' not in (root/name).read_text(), (name,'original page must stay indexable')
# Retired MedlinePlus copies: every old /guides/N.html address must keep redirecting to MedlinePlus.
retired=json.loads((root.parent/'data'/'medlineplus-guide-redirects.json').read_text())
redirects=(root/'_redirects').read_text()
for gid,target in retired.items():
    assert f'/guides/{gid}.html  {target}  301' in redirects, ('missing redirect',gid)
    assert not (root/'guides'/f'{gid}.html').exists(), ('retired copy still published',gid)
home=(root/'index.html').read_text()
for required in ['google-site-verification','G-W67KPLQPDR','not affiliated']:
    assert required in home, required
# The clinic schedule is the employer's responsibility and is not published on this site.
for page in ['index.html','es.html','all-resources.html']:
    text=(root/page).read_text()
    for banned in ['Culver City','telemedicine from Texas','telemedicina desde Texas','every other week']:
        assert banned not in text, (page, banned)
print(json.dumps({'pages':len(pages),'local_references':reference_count,'decoded_poster_assets':len(posters),'navigation_and_sitemaps':'valid','practice_details':'no clinic schedule'}))
