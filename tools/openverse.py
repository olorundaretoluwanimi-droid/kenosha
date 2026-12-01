# openverse.py <query...>: search Openverse (CC images, mostly Flickr) — id | licence | creator | title | url
import sys, json, urllib.request, urllib.parse, time
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
for q in sys.argv[1:]:
    u = "https://api.openverse.org/v1/images/?" + urllib.parse.urlencode({"q": q, "page_size": 40, "license": "by,by-sa,cc0,pdm"})
    try: d = json.load(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "documentary-research/1.0"}), timeout=60))
    except Exception as e: print(q, "ERR", e); time.sleep(5); continue
    print("##", q, d.get("result_count"))
    for r in d["results"]: print("  ", r["license"], r.get("license_version"), "|", (r.get("creator") or "")[:25], "|", (r.get("title") or "")[:80], "|", r.get("width"), "x", r.get("height"), "|", r.get("foreign_landing_url"))
    time.sleep(3)
