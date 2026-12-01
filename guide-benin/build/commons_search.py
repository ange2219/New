import json, sys, urllib.parse, urllib.request, re, html
UA = {"User-Agent": "BeninGuideResearch/1.0 (editorial research; contact via project)"}
OK = re.compile(r"^(CC0|Public domain|PD|CC BY(-SA)? ?\d|CC-BY(-SA)?-\d|CC BY(-SA)?$)", re.I)
def api(params):
    params.update(format="json")
    u = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(params)
    return json.load(urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=40))
def search(q, n=12):
    d = api(dict(action="query", generator="search", gsrsearch=q + " filetype:bitmap", gsrnamespace=6, gsrlimit=n,
                 prop="imageinfo", iiprop="url|size|extmetadata", iiurlwidth=1600))
    res = []
    for p in (d.get("query", {}).get("pages", {}) or {}).values():
        ii = p["imageinfo"][0]; md = ii.get("extmetadata", {})
        lic = md.get("LicenseShortName", {}).get("value", "")
        artist = re.sub("<[^>]+>", "", html.unescape(md.get("Artist", {}).get("value", ""))).strip()
        res.append(dict(title=p["title"], w=ii["width"], h=ii["height"], license=lic, ok=bool(OK.match(lic)),
                        artist=artist[:80], page=ii["descriptionurl"], thumb=ii.get("thumburl"),
                        desc=re.sub("<[^>]+>", "", html.unescape(md.get("ImageDescription", {}).get("value", "")))[:120]))
    return sorted(res, key=lambda r: -r["w"])
if __name__ == "__main__":
    for q in sys.argv[1:]:
        print("###", q)
        for r in search(q):
            if r["ok"] and r["w"] >= 1200:
                print(f'  {r["w"]}x{r["h"]} | {r["license"]} | {r["artist"][:40]} | {r["title"]} | {r["desc"][:70]}')
