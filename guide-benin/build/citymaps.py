import json, os, time, urllib.parse, urllib.request
BASE = os.path.dirname(os.path.abspath(__file__)); DATA = os.path.join(BASE, "..", "data")
UA = {"User-Agent": "BeninGuideResearch/1.0 (editorial research)"}
CITIES = [("cotonou", "Cotonou", 1), ("ouidah", "Ouidah", 2), ("portonovo", "Porto-Novo", 3), ("abomey", "Abomey", 4), ("calavi", "Abomey-Calavi", 5),
          ("grandpopo", "Grand-Popo", 6), ("possotome", "Possotomè", 7), ("dassa", "Dassa-Zoumè", 8), ("savalou", "Savalou", 9),
          ("natitingou", "Natitingou", 10), ("nikki", "Nikki", 11), ("ketou", "Kétou", 12)]
cache_p = os.path.join(DATA, "cities.json")
cache = json.load(open(cache_p)) if os.path.exists(cache_p) else {}
for key, name, _ in CITIES:
    if key in cache: continue
    u = "https://nominatim.openstreetmap.org/search?" + urllib.parse.urlencode(dict(q=name + ", Bénin", format="json", limit=1))
    for _try in range(4):
        try:
            r = json.load(urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60)); break
        except Exception as e:
            print("retry", name, e); time.sleep(10)
    cache[key] = dict(name=name, lat=float(r[0]["lat"]), lon=float(r[0]["lon"]), osm=r[0]["display_name"]); time.sleep(1.2)
json.dump(cache, open(cache_p, "w"), ensure_ascii=False, indent=1)

g = json.load(open(os.path.join(DATA, "benin_outline.geojson")))["features"][0]["geometry"]
polys = g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]
ring = [[a, max(b, 6.235)] for a, b in max((p[0] for p in polys), key=len)]
lons = [c[0] for c in ring]; lats = [c[1] for c in ring]
W0, W1, S0, S1 = min(lons), max(lons), min(lats), max(lats)
def svg(highlight=None, w=300, labels=False):
    sc = (w - 20) / (W1 - W0); h = int((S1 - S0) * sc + 20)
    X = lambda lo: 10 + (lo - W0) * sc; Y = lambda la: 10 + (S1 - la) * sc
    path = "M" + " L".join(f"{X(a):.1f},{Y(b):.1f}" for a, b in ring) + " Z"
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">',
           f'<path d="{path}" fill="{"#efe4d1" if highlight else "#e9dcc6"}" stroke="#8c7b63" stroke-width="{1.5 if highlight else 1.2}"/>']
    for key, name, num in CITIES:
        c = cache[key]; x, y = X(c["lon"]), Y(c["lat"])
        if highlight:
            if key == highlight: out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{w*0.05:.1f}" fill="#b4472a"/>')
            else: out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{w*0.018:.1f}" fill="#8c7b63"/>')
        else:
            out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="6.5" fill="#b4472a" stroke="#fff" stroke-width="1.5"/>')
            SOUTH = ["portonovo", "calavi", "possotome", "cotonou", "ouidah", "grandpopo"]
            if labels and key in SOUTH:
                disp = {"calavi": "Ganvié (Abomey-Calavi)"}.get(key, name)
                lx = X(W1) - 60; ly = Y(7.0) + 26 * SOUTH.index(key)
                out.append(f'<polyline points="{x:.1f},{y:.1f} {lx-8:.1f},{ly-5:.1f}" fill="none" stroke="#8c7b63" stroke-width="1"/>')
                out.append(f'<text x="{lx:.1f}" y="{ly:.1f}" font-family="Inter" font-size="15" font-weight="600" fill="#1d1a16">{num:02d} {disp}</text>')
                continue
            if labels:
                right = key not in ("cotonou", "portonovo", "ketou", "nikki")
                dy = {"calavi": -9, "ouidah": 12, "grandpopo": 14, "possotome": -2, "cotonou": 12, "portonovo": -6, "savalou": 4}.get(key, 4)
                anchor = "start" if right else "end"; dx = 11 if right else -11
                out.append(f'<text x="{x+dx:.1f}" y="{y+dy:.1f}" font-family="Inter" font-size="15" font-weight="600" fill="#1d1a16" text-anchor="{anchor}">{num:02d} {name}</text>')
    out.append("</svg>"); return "\n".join(out)
open(os.path.join(BASE, "maps", "benin_cities.svg"), "w").write(svg(labels=True, w=460).replace("viewBox=\"0 0 460 ", "viewBox=\"0 0 700 ").replace("width=\"460\"", "width=\"700\""))
for key, _, _ in CITIES:
    open(os.path.join(BASE, "maps", f"mini_{key}.svg"), "w").write(svg(highlight=key, w=92))
print({k: (round(v["lat"], 3), round(v["lon"], 3)) for k, v in cache.items()})
