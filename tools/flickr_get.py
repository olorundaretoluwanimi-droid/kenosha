# flickr_get.py <name> <owner_nsid> <photo_id>: download the largest public size of a CC-licensed Flickr photo → raw/<name>.jpg
# and log it (licence, author, page) to SOURCES.jsonl via footage.py. Refuses anything that is not CC BY / CC BY-SA / CC0 / PDM.
import sys, re, json, subprocess, urllib.request
UA = {'User-Agent': 'Mozilla/5.0 (documentary research)'}
LIC = {'4': 'CC BY 2.0', '5': 'CC BY-SA 2.0', '9': 'CC0 1.0', '10': 'Public Domain Mark 1.0', '7': 'No known copyright restrictions (Flickr Commons)', '8': 'United States Government Work'}
name, owner, pid = sys.argv[1:4]
page = f'https://www.flickr.com/photos/{owner}/{pid}/'
h = urllib.request.urlopen(urllib.request.Request(page, headers=UA), timeout=60).read().decode('utf-8', 'replace')
m = re.search(r'"license":(\d+)', h); lic = LIC.get(m.group(1)) if m else None
if not lic: sys.exit(f'{name}: licence not allowed or not found ({m.group(1) if m else None})')
author = (re.search(r'"realname":"([^"]*)"', h) or re.search(r'"username":"([^"]*)"', h)).group(1) or (re.search(r'"username":"([^"]*)"', h).group(1))
title = re.search(r'<meta property="og:title" content="([^"]*)"', h); title = title.group(1) if title else pid
best = None
for key in ['o', 'k', 'h', 'l', 'b', 'c', 'z']:
    mm = re.search(r'"' + key + r'":\{"data":\{"displayUrl":"([^"]+)","width":(\d+),"height":(\d+)', h)
    if mm: best = ('https:' + mm.group(1).replace('\\/', '/'), int(mm.group(2)), int(mm.group(3))); break
if not best: sys.exit(f'{name}: no size found')
import os, time
dest = f'raw/{name}.jpg'
for attempt in range(8):
    try:
        data = urllib.request.urlopen(urllib.request.Request(best[0], headers=UA), timeout=120).read(); break
    except Exception as e:
        time.sleep(15 * (attempt + 1))
else: sys.exit(f'{name}: download failed')
open(dest, 'wb').write(data)
rec = dict(name=name, file=dest, url=best[0], input=best[0], page=page, license=lic, credit=f'{title} — {author}, Flickr',
           w=best[1], h=best[2], fps='', dur=0, audio=False, note='', used=[], fetched=time.strftime('%Y-%m-%d %H:%M'))
open('SOURCES.jsonl', 'a', encoding='utf-8').write(json.dumps(rec, ensure_ascii=False) + chr(10))
print(name, lic, author, best[1], 'x', best[2])
