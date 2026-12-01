import json, sys, time, urllib.parse, urllib.request, urllib.error
UA = {"User-Agent": "BeninGuideResearch/1.0 (editorial research; respects rate limits)"}
def get(u):
    while True:
        try: return json.load(urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60))
        except urllib.error.HTTPError as e:
            if e.code == 429: time.sleep(int(e.headers.get("retry-after", "60")) + 5); continue
            raise
out = open(sys.argv[2], "a", encoding="utf-8")
for t in [l.strip() for l in open(sys.argv[1], encoding="utf-8") if l.strip()]:
    u = "https://fr.wikipedia.org/w/api.php?" + urllib.parse.urlencode(dict(action="query", format="json", prop="extracts|coordinates", explaintext=1, exchars=3500, redirects=1, titles=t))
    d = get(u)
    for p in d["query"]["pages"].values():
        out.write(json.dumps(dict(q=t, title=p.get("title"), coords=p.get("coordinates"), text=p.get("extract", "")), ensure_ascii=False) + "\n"); out.flush()
    print("ok", t, flush=True); time.sleep(6)
