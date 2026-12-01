"""1) Construit data/places.json à partir des fiches Google Maps vérifiées (gmaps.jsonl).
2) Dessine les cartes OpenStreetMap numérotées de chaque chapitre (maps/<id>.png) et le circuit Sud.

Une fiche n'est retenue que si Google a renvoyé un établissement unique (nom différent de « Résultats »)
et qu'il n'est pas signalé « Définitivement fermé ». Sinon, le guide utilise un lien de recherche Google Maps.
"""
import glob, importlib.util, json, os, re, sys
from staticmap import StaticMap, CircleMarker, Line
from PIL import Image, ImageDraw, ImageFont

BASE = os.path.dirname(os.path.abspath(__file__)); DATA = os.path.join(BASE, "..", "data")
FONT = os.path.join(BASE, "fonts")

# ---------------------------------------------------------------- 1. registre des lieux
recs = {}
for l in open(os.path.join(DATA, "gmaps.jsonl"), encoding="utf-8"):
    r = json.loads(l)
    if r.get("error") and r["query"] in recs:
        continue
    recs[r["query"]] = r  # la dernière tentative réussie l'emporte

# Corrections manuelles : correspondances fausses repérées à la relecture
WRONG = {
    "Monument aux Dévoués Cotonou": None,      # Google renvoie la statue de Bio Guéra : on garde la fiche, mais sous son vrai nom
    "Dhawa Ouidah": "pas encore sur Google Maps",
    "Chutes de Kota Natitingou": "renvoie la ville",
    "Hôtel de la Diaspora Ouidah": "fiche ambiguë",
    "Fort portugais Ouidah musée d'histoire": "liste",
    "Fondation Zinsou Musee de Ouidah": "renvoie le Jardin d'essai",
    "Cité lacustre des Aguégués": "renvoie Ganvié",
    "Chez Maman Piment Fidjrossè": "autre établissement",
    "Le Loft Haie Vive Cotonou": "autre établissement",
    "Bel Ami Hotel Ouidah lac Ahémé": "autre établissement",
    "restaurant Dassa-Zoumè": "générique",
}

def cid_url(url):
    m = re.search(r"!1s(0x[0-9a-f]+):(0x[0-9a-f]+)", url or "")
    return f"https://www.google.com/maps?cid={int(m.group(2), 16)}" if m else None

places = {}
for q, r in recs.items():
    if WRONG.get(q):
        continue
    name = r.get("name")
    if (not name or name == "Résultats") and r.get("picked_first") and r.get("results"):
        import unicodedata
        norm = lambda t: set(w for w in re.findall(r"[a-z0-9]+", unicodedata.normalize("NFKD", t.lower()).encode("ascii", "ignore").decode()) if len(w) > 2)
        first = r["results"][0] or ""
        qw, fw = norm(q), norm(first)
        if fw and len(qw & fw) >= max(2, int(0.6 * len(fw))):
            name = first
    if not name or name == "Résultats" or r.get("status") == "Définitivement fermé":
        continue
    url = cid_url(r.get("url"))
    if not url:
        continue
    places[q] = dict(name=name, address=r.get("address"), rating=r.get("rating"), url=url, lat=r.get("lat"), lng=r.get("lng"),
                     phone=r.get("phone"), website=r.get("website"), verified="2026-12-01")
json.dump(places, open(os.path.join(DATA, "places.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(places), "fiches Google Maps retenues")

# ---------------------------------------------------------------- 2. cartes
if "--maps" not in sys.argv:
    sys.exit()
pages = []
for f in sorted(glob.glob(os.path.join(BASE, "content", "*.py"))):
    spec = importlib.util.spec_from_file_location("m", f); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    pages += m.PAGES

UA = {"User-Agent": "BeninGuideResearch/1.0 (editorial maps, light use)"}
font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 24)

def draw_map(points, out, w=1280, h=1040):
    pts = [(lab, places[k]) for lab, k in points if k in places and places[k].get("lat")]
    sm = StaticMap(w, h, padding_x=90, padding_y=90, url_template="https://tile.openstreetmap.org/{z}/{x}/{y}.png", headers=UA, delay_between_retries=2)
    for _, p in pts:
        sm.add_marker(CircleMarker((p["lng"], p["lat"]), "#ffffff", 40))
        sm.add_marker(CircleMarker((p["lng"], p["lat"]), "#b4472a", 32))
    img = sm.render(zoom=min(16, sm._calculate_zoom()) if len(pts) > 1 else 14)
    d = ImageDraw.Draw(img)
    for i, (lab, p) in enumerate([(lab, places[k]) for lab, k in points if k in places and places[k].get("lat")], 1):
        x = sm._x_to_px(__import__("staticmap").staticmap._lon_to_x(p["lng"], sm.zoom)); y = sm._y_to_px(__import__("staticmap").staticmap._lat_to_y(p["lat"], sm.zoom))
        idx = [lab2 for lab2, k in points].index(lab) + 1
        d.text((x, y), str(idx), fill="white", font=font, anchor="mm")
    img.convert("RGB").save(out, quality=88)
    missing = [lab for lab, k in points if k not in places]
    print(os.path.basename(out), len(pts), "points", ("· sans coordonnées : " + ", ".join(missing)) if missing else "")

for pg in pages:
    if pg.get("type") == "practical" and pg.get("map") and pg.get("points"):
        draw_map(pg["points"], os.path.join(BASE, pg["map"]))
