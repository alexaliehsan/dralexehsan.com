#!/usr/bin/env python3
"""Merge newly published public social posts into dist/social-posts.json.

Input: a JSON file {"Platform": [[YYYYMMDD, text, url], ...], ...} (rows as returned by
Metricool analytics: date, caption/title, public post URL). Existing posts are kept; a post
is added only if its normalized URL is not already in the library. Captions are condensed
the same way as earlier imports: hashtags and reference lists dropped, whitespace collapsed,
capped at 420 characters.

Usage: python3 tools/import_social.py rows.json "source note" [checkedAt ISO]
"""
import json, re, sys, datetime
from urllib.parse import urlsplit, urlunsplit

LIB = 'dist/social-posts.json'
CAP = 420

def norm_url(u):
    s = urlsplit(u.strip())
    host = s.netloc.lower().removeprefix('www.')
    path = s.path.rstrip('/')
    if host == 'youtube.com' and path == '/watch':
        m = re.search(r'(?:^|&)v=([\w-]+)', s.query)
        if m: return 'youtube/' + m.group(1)
    if host == 'youtube.com' and path.startswith('/shorts/'):
        return 'youtube/' + path.split('/')[2]
    return host + path

def clean_url(u):
    s = urlsplit(u.strip())
    if 'tiktok.com' in s.netloc:  # drop tracking parameters
        return urlunsplit((s.scheme, s.netloc, s.path, '', ''))
    return u.strip()

def condense(text):
    t = text.replace('\r', '')
    t = re.split(r'\n\s*(?:References?|Sources?):', t, maxsplit=1)[0]  # drop reference lists
    t = re.sub(r'(?:^|\s)#\w+', ' ', t)                                 # drop hashtags
    t = re.sub(r'\s+', ' ', t).strip()
    if len(t) > CAP:
        cut = t[:CAP - 1]
        cut = cut[:cut.rfind(' ')] if ' ' in cut else cut
        t = cut.rstrip(' ,;:-—') + '…'
    return t

def main():
    rows = json.load(open(sys.argv[1]))
    note = sys.argv[2]
    checked = sys.argv[3] if len(sys.argv) > 3 else datetime.datetime.utcnow().strftime('%Y-%m-%dT%H:%M:%S.000Z')
    lib = json.load(open(LIB))
    have = {norm_url(p['url']) for p in lib['posts']}
    added = []
    for platform, items in rows.items():
        for date, text, url in items:
            key = norm_url(url)
            if key in have or not re.fullmatch(r'\d{8}', date):
                continue
            have.add(key)
            added.append({'platform': platform, 'date': date, 'text': condense(text), 'url': clean_url(url)})
    lib['posts'] = sorted(added, key=lambda p: p['date'], reverse=True) + lib['posts']
    lib['posts'].sort(key=lambda p: p['date'], reverse=True)  # stable: keeps existing order within a day
    if added:
        lib['checkedAt'] = checked
        lib['from'] = note + '; ' + lib['from']
    with open(LIB, 'w') as f:
        json.dump(lib, f, ensure_ascii=False)
    print(f'added {len(added)} posts; library now {len(lib["posts"])}')
    for p in added: print(' ', p['date'], p['platform'], p['url'])

if __name__ == '__main__':
    main()
