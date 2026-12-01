"""Télécharge les photos retenues (Wikimedia Commons) et écrit data/photos.json (crédits).

Sélections : fichier texte « clé planche index » ou « clé title:Nom de fichier.jpg ».
Seules les licences compatibles avec un usage commercial sont acceptées (CC0, domaine public, CC BY, CC BY-SA).
"""
import io, json, os, re, sys, time, urllib.error, urllib.request
from PIL import Image

BASE = os.path.dirname(os.path.abspath(__file__)); DATA = os.path.join(BASE, "..", "data")
S = "/tmp/claude-0/-home-user-New/dd332150-38f0-5d1b-a502-8e28383a0d19/scratchpad"
UA = {"User-Agent": "BeninGuideResearch/1.0 (editorial research; respects rate limits)"}
OK = re.compile(r"^(CC0|Public domain|PD|CC BY(-SA)? ?\d|CC-BY(-SA)?-\d|CC BY(-SA)?$)", re.I)
os.makedirs(os.path.join(BASE, "img"), exist_ok=True)

by_title = {}
for l in open(os.path.join(DATA, "commons.jsonl"), encoding="utf-8"):
    r = json.loads(l); by_title.setdefault(r["title"], r)

photos_p = os.path.join(DATA, "photos.json")
photos = json.load(open(photos_p, encoding="utf-8")) if os.path.exists(photos_p) else {}
sel = [l.split(None, 2) for l in open(sys.argv[1], encoding="utf-8") if l.strip()]

def fetch(url):
    for _ in range(6):
        try:
            return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=90).read()
        except urllib.error.HTTPError as e:
            if e.code == 429:
                time.sleep(min(int(e.headers.get("retry-after", "30")), 120) + 3); continue
            raise
    raise RuntimeError("trop de 429")

for parts in sel:
    key = parts[0]
    if parts[1].startswith("title:"):
        r = by_title[("File:" + " ".join(parts[1:])[6:]).strip()]
    else:
        r = json.load(open(os.path.join(S, "sheets", parts[1] + ".json"), encoding="utf-8"))[parts[2].strip()]
    if not OK.match(r["license"]):
        print("LICENCE REFUSÉE", key, r["license"]); continue
    dest = os.path.join(BASE, "img", key + ".jpg")
    if key in photos and photos[key]["title"] == r["title"] and os.path.exists(dest):
        continue
    width = 1920 if r["w"] >= 1920 else (1280 if r["w"] > 1400 else 960)
    url = re.sub(r"/\d+px-", f"/{width}px-", r["thumb"])
    try:
        data = fetch(url)
    except Exception as e:
        print("ÉCHEC", key, e); continue
    im = Image.open(io.BytesIO(data)).convert("RGB")
    im.thumbnail((1800, 1800))
    im.save(dest, quality=82, optimize=True, progressive=True)
    caption = re.sub(r"\.(jpe?g|png)$", "", r["title"][5:], flags=re.I).replace("_", " ")
    photos[key] = dict(file=f"img/{key}.jpg", title=r["title"], caption=caption, author=re.sub(r"\s+", " ", r["artist"]).strip() or "Auteur inconnu",
                       license=r["license"], license_url=r.get("license_url", ""), page=r["page"], width=r["w"], height=r["h"])
    json.dump(photos, open(photos_p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("ok", key, im.size, r["license"], "|", photos[key]["author"][:30])
    time.sleep(1.5)
