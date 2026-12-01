# tc_text.py <date> <page>...: fetch OCR text of Telegraph-Courier pages (LoC Chronicling America) → research/tc/<date>_p<n>.txt
import json, urllib.request, sys, time, os, re
H = {'User-Agent': 'documentary-research/1.0'}
def get(u, js=True):
    for a in range(5):
        try:
            r = urllib.request.urlopen(urllib.request.Request(u, headers=H), timeout=90).read()
            return json.loads(r) if js else r.decode('utf-8', 'replace')
        except Exception as e: err = e; time.sleep(8)
    print('ERR', u, err); return None
args = sys.argv[1:]
for a in args:
    date, p = a.split(':')
    out = f'research/tc/{date}_p{p}.txt'
    if os.path.exists(out): continue
    d = get(f'https://www.loc.gov/resource/sn85040310/{date}/ed-1/?sp={p}&fo=json')
    if not d: continue
    txt = ''
    for res in d.get('resource', {}).get('fulltext_file', []) if isinstance(d.get('resource', {}).get('fulltext_file'), list) else [d.get('resource', {}).get('fulltext_file')]:
        if res: t = get(res, js=False); txt += re.sub(r'<[^>]+>', ' ', t or '')
    if not txt:
        for k in ('page', 'segments'):
            pass
    open(out, 'w', encoding='utf-8').write(txt); print(out, len(txt)); time.sleep(2)
