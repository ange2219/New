import json, sys, time, urllib.parse, urllib.request, urllib.error, re, html
UA = {"User-Agent": "BeninGuideResearch/1.0 (editorial research; respects rate limits)"}
OK = re.compile(r"^(CC0|Public domain|PD|CC BY(-SA)? ?\d|CC-BY(-SA)?-\d|CC BY(-SA)?$)", re.I)
def get(u):
    while True:
        try:
            return json.load(urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60))
        except urllib.error.HTTPError as e:
            if e.code == 429:
                w = int(e.headers.get("retry-after", "60")) + 5
                print(f"429, attente {w}s", flush=True); time.sleep(w); continue
            raise
qs = [l.strip() for l in open(sys.argv[1], encoding="utf-8") if l.strip()]
out = open(sys.argv[2], "a", encoding="utf-8")
for q in qs:
    u = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(dict(action="query", format="json",
        generator="search", gsrsearch=q + " filetype:bitmap", gsrnamespace=6, gsrlimit=15,
        prop="imageinfo", iiprop="url|size|extmetadata", iiurlwidth=1800))
    d = get(u)
    for p in (d.get("query", {}).get("pages", {}) or {}).values():
        ii = p["imageinfo"][0]; md = ii.get("extmetadata", {})
        lic = md.get("LicenseShortName", {}).get("value", "")
        rec = dict(query=q, title=p["title"], w=ii["width"], h=ii["height"], license=lic, ok=bool(OK.match(lic)),
            license_url=md.get("LicenseUrl", {}).get("value", ""),
            artist=re.sub("<[^>]+>", "", html.unescape(md.get("Artist", {}).get("value", ""))).strip()[:120],
            page=ii["descriptionurl"], thumb=ii.get("thumburl"),
            date=re.sub("<[^>]+>", "", md.get("DateTimeOriginal", {}).get("value", ""))[:20],
            desc=re.sub("<[^>]+>", "", html.unescape(md.get("ImageDescription", {}).get("value", "")))[:200])
        out.write(json.dumps(rec, ensure_ascii=False) + "\n"); out.flush()
    print("ok", q, flush=True)
    time.sleep(8)
