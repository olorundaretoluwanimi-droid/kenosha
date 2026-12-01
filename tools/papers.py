# papers.py: Kenosha Telegraph-Courier pages (Library of Congress, Chronicling America; public domain) → raw/paper_<key>.jpg
# + research/papers.json: for each page the image size and the boxes (image pixels) of the phrases the film highlights.
# Word boxes come from the page's ALTO XML (NDNP); ALTO coordinates are scaled to the downloaded image.
import json, re, sys, time, urllib.request, os
H = {'User-Agent': 'documentary-research/1.0'}
PAGES = {   # key: (date, page, [phrases to box], headline phrase)
  'p1902': ('1902-06-19', 1, ['RAMBLER WAS FIRST', 'The great sale of the Rambler automobile is proving a surprise to even the managers of the factory']),
  'p1910': ('1910-04-07', 7, ['JEFFERY IS OEM', 'died at the Grand Hotel at Pompeii']),
  'p1915': ('1915-05-13', 2, ['miraculous escape of Charles T. Jeffery']),
  'p1916a': ('1916-07-13', 3, ['the world’s biggest metal bed factory', 'occupies 101 acres']),
  'p1916': ('1916-07-20', 4, ['The Sale of the Jeffery Plant', 'By far the biggest event in the recent history of Kenosha was the sale of the Jeffery plant',
                              'The Jeffery plant was regarded as a fixture in Kenosha']),
}
def get(u, js=True):
    for a in range(6):
        try:
            r = urllib.request.urlopen(urllib.request.Request(u, headers=H), timeout=120).read()
            return json.loads(r) if js else r
        except Exception as e: err = e; time.sleep(8 * (a + 1))
    sys.exit(f'failed {u}: {err}')
norm = lambda s: re.sub(r'[^a-z0-9]', '', s.lower())
out = json.load(open('research/papers.json', encoding='utf-8')) if os.path.exists('research/papers.json') else {}
for key, (date, p, phrases) in PAGES.items():
    d = get(f'https://www.loc.gov/resource/sn85040310/{date}/ed-1/?sp={p}&fo=json')
    pg = d['page'][0] if isinstance(d.get('page'), list) else {}
    info = get(pg['info']); W0, H0 = info['width'], info['height']
    img = f'raw/paper_{key}.jpg'
    if not os.path.exists(img):
        open(img, 'wb').write(get(pg['info'].replace('/info.json', '/full/pct:40/0/default.jpg'), js=False)); time.sleep(2)
    iw, ih = round(W0 * .4), round(H0 * .4)
    seg_ = re.search(r'segment=([^&]+)', d['resource']['fulltext_file']).group(1); alto = get('https://tile.loc.gov/storage-services' + seg_, js=False).decode('utf-8', 'replace')
    # the word-coordinate service returns ALTO XML (or JSON wrapping it)
    if alto.lstrip().startswith('{'):
        j = json.loads(alto); alto = next(iter(j.values())).get('alto_xml') or next(iter(j.values())).get('full_text', '')
    pw = re.search(r'<Page[^>]*WIDTH="([\d.]+)"[^>]*HEIGHT="([\d.]+)"', alto)
    words = [(m.group(1), float(m.group(2)), float(m.group(3)), float(m.group(4)), float(m.group(5)))
             for m in re.finditer(r'<String[^>]*?CONTENT="([^"]*)"[^>]*?HPOS="([\d.]+)"[^>]*?VPOS="([\d.]+)"[^>]*?WIDTH="([\d.]+)"[^>]*?HEIGHT="([\d.]+)"', alto)]
    if not words:   # attribute order differs on some pages
        for m in re.finditer(r'<String([^>]*)/?>', alto):
            a = dict(re.findall(r'(\w+)="([^"]*)"', m.group(1)))
            if 'CONTENT' in a: words.append((a['CONTENT'], float(a['HPOS']), float(a['VPOS']), float(a['WIDTH']), float(a['HEIGHT'])))
    pa = dict(re.findall(r'(\w+)="([^"]*)"', re.search(r'<Page([^>]*)>', alto).group(1)))
    sx = iw / float(pa['WIDTH']); sy = ih / float(pa['HEIGHT'])
    import difflib
    stream = ''; owner = []
    for k, w in enumerate(words):
        t = norm(w[0]); stream += t; owner += [k] * len(t)
    boxes = {}
    for ph in phrases:
        tg = norm(ph); best = None
        for st in range(len(stream) - 4):
            if stream[st:st + 3] != tg[:3]: continue
            win = stream[st:st + len(tg) + 6]
            sm = difflib.SequenceMatcher(None, tg, win, autojunk=False); r = sm.ratio()
            if best is None or r > best[0]:
                blocks = [b for b in sm.get_matching_blocks() if b.size]; end = st + (blocks[-1].b + blocks[-1].size if blocks else len(tg))
                best = (r, st, end)
        if not best or best[0] < .75: print(key, 'NOT FOUND:', ph, best and round(best[0], 2)); continue
        ws = words[owner[best[1]]:owner[min(best[2], len(owner)) - 1] + 1]; best = (best[0], 0); target = ws
        # one box per text line (words that share a baseline)
        lines = []
        for w in ws:
            if lines and abs(w[2] - lines[-1][1]) < w[4] * .6: l = lines[-1]; l[2] = max(l[2], w[1] + w[3]); l[3] = max(l[3], w[2] + w[4]); l[0] = min(l[0], w[1])
            else: lines.append([w[1], w[2], w[1] + w[3], w[2] + w[4]])
        boxes[ph] = [[round(a * sx), round(b * sy), round(c * sx), round(d_ * sy)] for a, b, c, d_ in lines]
        print(key, 'found', ph[:40], round(best[0],2), len(lines), 'lines')
    out[key] = dict(date=date, page=p, img=img, w=iw, h=ih, boxes=boxes, page_url=f'https://www.loc.gov/resource/sn85040310/{date}/ed-1/?sp={p}')
    json.dump(out, open('research/papers.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
