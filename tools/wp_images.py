# wp_images.py <article titles...>: list images used on English Wikipedia articles
import json,urllib.request,urllib.parse,sys,time
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
H={"User-Agent":"lemo-film-research/1.0 (documentary research)"}
for t in sys.argv[1:]:
    u="https://en.wikipedia.org/w/api.php?"+urllib.parse.urlencode({"action":"query","titles":t,"prop":"images","imlimit":200,"format":"json","redirects":1})
    d=json.load(urllib.request.urlopen(urllib.request.Request(u,headers=H),timeout=60))
    for p in d["query"]["pages"].values():
        print("##",p.get("title"))
        for i in p.get("images",[]):
            n=i["title"]
            if not n.lower().endswith((".svg",".png")) or "map" in n.lower(): print("   ",n[5:])
    time.sleep(4)
