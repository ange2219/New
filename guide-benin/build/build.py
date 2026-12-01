"""Assemble le guide : contenu (content/*.py) + registres (data/*.json) -> HTML -> PDF.

Usage : python3 build.py [--maps] [--pdf]
"""
import glob, html, importlib.util, json, os, re, sys, urllib.parse
from jinja2 import Environment, BaseLoader

BASE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(BASE, "..", "data")
OUT_HTML = os.path.join(BASE, "guide.html")


def load_json(name, default):
    p = os.path.join(DATA, name)
    return json.load(open(p, encoding="utf-8")) if os.path.exists(p) else default


PHOTOS = load_json("photos.json", {})          # clé -> {file, author, license, page, title}
PLACES = load_json("places.json", {})          # clé -> {name, address, rating, url, lat, lng, status}
VIDEOS = {v["id"]: v for lst in load_json("videos_verified.json", {}).values() for v in lst}


def maps_link(key):
    p = PLACES.get(key)
    if p and p.get("url"):
        return p["url"]
    q = key if not p else p.get("name", key)
    return "https://www.google.com/maps/search/?api=1&query=" + urllib.parse.quote(q)


MOIS = ["janv.", "févr.", "mars", "avr.", "mai", "juin", "juil.", "août", "sept.", "oct.", "nov.", "déc."]


def frdate(d):
    y, m, j = d.split("-")
    return f"{int(j)} {MOIS[int(m) - 1]} {y}"


def href(x):
    return maps_link(x[5:]) if x.startswith("MAPS:") else x


def photo(key):
    return PHOTOS.get(key)


def credit(key):
    p = PHOTOS.get(key)
    if not p:
        return ""
    return f'{CAPTIONS.get(key, p["caption"])} — {p["author"]} · {p["license"]} · Wikimedia Commons'


def rating(key):
    p = PLACES.get(key) or {}
    r = p.get("rating")
    if not r:
        return ""
    m = re.match(r"([\d,]+)\s*\(([\d\s \xa0]+)\)", r.replace("\n", " "))
    if not m:
        return ""
    return f'<span class="stars">★ {m.group(1)}</span> ({m.group(2).strip()} avis Google)'


def address(key):
    p = PLACES.get(key) or {}
    a = (p.get("address") or "").replace("Adresse: ", "").strip()
    a = re.sub(r"^[0-9A-Z]{4}\+[0-9A-Z]{2,3},?\s*", "", a)  # retire le code Plus
    return a.rstrip(", ")


def load_content():
    chapters = []
    for f in sorted(glob.glob(os.path.join(BASE, "content", "*.py"))):
        spec = importlib.util.spec_from_file_location(os.path.basename(f)[:-3], f)
        m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(m)
        chapters.extend(getattr(m, "PAGES"))
    return chapters


env = Environment(loader=BaseLoader(), autoescape=False, trim_blocks=True, lstrip_blocks=True)
POS = {"cot_amazone": "center 8%", "cot_etoile": "center 35%", "cot_bioguera": "center 25%", "oui_pythons": "center 35%", "pn_hero": "center 40%", "pn_mosquee": "center 35%",
       "pn_masques": "center 60%", "ket_hero": "center 30%", "intro_change": "center 30%", "abo_bas_relief": "center 40%", "gp_hero": "center 55%"}
CAPTIONS = {
 "cover": "Lever du soleil à la Bouche du Roy, Grand-Popo", "cot_amazone_hero": "L'esplanade de l'Amazone au lever du soleil, Cotonou", "cot_amazone": "Le monument de l'Amazone, Cotonou",
 "cot_etoile": "Place de l'Étoile Rouge, Cotonou", "cot_cathedrale": "Cathédrale Notre-Dame-de-Miséricorde, Cotonou", "cot_fidjrosse": "Plage de Fidjrossè, Cotonou",
 "cot_dantokpa": "Marché Dantokpa, Cotonou", "cot_bioguera": "Monument Bio Guéra, Cotonou", "cot_weloveya": "Bobo Wê sur scène, WeLovEya 2025, Cotonou",
 "oui_porte_hero": "La Porte du Non-Retour de nuit, Ouidah", "oui_route": "L'esplanade de la Porte du Non-Retour, Ouidah", "oui_porte": "La Porte du Non-Retour, Ouidah",
 "oui_pythons": "Entrée du temple des Pythons, Ouidah", "oui_vodun": "La Porte du Non-Retour pavoisée pour les Vodun Days", "oui_zinsou": "Villa Ajavon, musée de la Fondation Zinsou, Ouidah",
 "intro_change": "Le monument de l'Amazone, Cotonou", "circuit_fetes": "Cérémonie vodun (Atchinan)", "gan_hero": "Ganvié sur le lac Nokoué",
 "pn_hero": "La Grande Mosquée de Porto-Novo", "pn_mosquee": "La Grande Mosquée de Porto-Novo", "pn_masques": "Masques au Festival des Masques de Porto-Novo",
 "pn_ethno": "Masque gèlèdè", "pn_honme": "Cour du musée Honmè, Porto-Novo", "pn_dasilva": "Musée da Silva, Porto-Novo",
 "abo_hero": "Palais royaux d'Abomey", "abo_palais": "Cour des palais royaux d'Abomey", "abo_bas_relief": "Bas-reliefs des palais d'Abomey", "abo_kpengla": "Palais royaux d'Abomey",
 "gp_hero": "Plage de Grand-Popo", "gp_bouche": "Barque à la Bouche du Roy", "pos_hero": "Pirogue sur le lac Ahémé à Guézin", "das_hero": "Dassa-Zoumè vue des collines",
 "sav_hero": "Le site vodun de Dankoli, Savalou", "nat_hero": "Tata somba dans l'Atacora", "nat_tata": "Tata somba près de Natitingou", "nat_musee": "Musée Kaba, Natitingou",
 "nat_koussou": "Panorama depuis Koussoukoingou", "oui_kpasse": "Forêt sacrée de Kpassè, Ouidah", "oui_fort": "Le Fort portugais, Ouidah",
 "abo_agongointo": "Entrée d'un souterrain, Agongointo (Bohicon)", "nat_kota": "Les chutes de Kota, Natitingou", "nik_hero": "Salutations lors de la Gaani 2026, Nikki", "ket_hero": "Danseur gèlèdè masqué, Kétou",
}
env.globals.update(frdate=frdate, POS=POS, href=href, maps_link=maps_link, photo=photo, credit=credit, rating=rating, address=address, VIDEOS=VIDEOS)

T = env.from_string(r"""
{% macro img(key, cls='cover', label='') %}{% set p = photo(key) %}{% if p %}<img class="{{cls}}" src="{{p.file}}" alt="" style="object-position: {{ POS.get(key, 'center') }}">{% else %}<div class="nophoto"><span>{{label}}</span></div>{% endif %}{% endmacro %}
{% macro cred(key) %}{% if photo(key) %}<span class="credit">{{ credit(key) }}</span>{% endif %}{% endmacro %}
{% macro folio(pg) %}<div class="folio"><span>Bénin · Le guide immersif{% if pg.chapter %} · <b>{{pg.chapter}}</b>{% endif %}</span><span>{{pg.n}}</span></div>{% endmacro %}
{% macro flag(f) %}{% if f == 'soon' %}<span class="flag soon">Bientôt</span>{% elif f == 'social' %}<span class="flag social">Repéré sur les réseaux</span>{% elif f %}<span class="flag">{{f}}</span>{% endif %}{% endmacro %}
{% macro qrs(ids) %}<div class="qrs">{% for i in ids %}{% set v = VIDEOS[i] %}<a class="qr" href="{{v.url}}"><img src="{{v.qr}}" alt=""><b>{{v.label}}</b>{{v.channel}}{% if v.date %} · {{ frdate(v.date) }}{% endif %}</a>{% endfor %}</div>{% endmacro %}

<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>Bénin — Le guide immersif</title><link rel="stylesheet" href="style.css"></head><body>
{% for pg in pages %}
{% if pg.type == 'cover' %}
<section class="page cover-page on-dark">{{ img(pg.photo) }}<div class="shade"></div>
 <div class="title"><div class="kicker">{{pg.kicker}}</div><h1>{{pg.title}}</h1><div class="sub">{{pg.sub}}</div><div class="list">{{pg.list}}</div></div>
 <div class="edition">{{pg.edition}}</div><span class="credit" style="right:14px;bottom:12px">{{ credit(pg.photo) }}</span></section>

{% elif pg.type == 'opener' %}
<section class="page opener"><div class="photo">{{ img(pg.photo) }}{{ cred(pg.photo) }}</div>
 <div class="text">{% if pg.minimap %}<img class="minimap" src="{{pg.minimap}}" alt="">{% endif %}
  <div class="num">Chapitre {{ '%02d' % pg.num }}</div><h1>{{pg.title}}</h1><div class="region">{{pg.region}}</div>
  <div class="lede">{{pg.lede}}</div>{% for b in pg.body %}<p class="body">{{b}}</p>{% endfor %}
  {% if pg.warn %}<div class="warn">{{pg.warn}}</div>{% endif %}
  <div class="facts">{% for k, v in pg.facts %}<div><b>{{k}}</b>{{v}}</div>{% endfor %}</div>
 </div>{{ folio(pg) }}</section>

{% elif pg.type == 'compact' %}
<section class="page opener compact"><div class="photo">{{ img(pg.photo) }}{{ cred(pg.photo) }}</div>
 <div class="text">{% if pg.minimap %}<img class="minimap" src="{{pg.minimap}}" alt="">{% endif %}
  <div class="num">Chapitre {{ '%02d' % pg.num }}</div><h1>{{pg.title}}</h1><div class="region">{{pg.region}}</div>
  <div class="lede">{{pg.lede}}</div>{% for b in pg.body %}<p class="body">{{b}}</p>{% endfor %}
  {% if pg.warn %}<div class="warn">{{pg.warn}}</div>{% endif %}
  <div class="bottom"><div>{% for bx in pg.get('boxes', []) %}<div class="box"><h4>{{bx.h}}</h4><table>{% for k, v in bx.rows %}<tr><td>{{k}}</td><td>{{v}}</td></tr>{% endfor %}</table></div>{% endfor %}</div>
  {% if pg.videos %}{{ qrs(pg.videos) }}{% endif %}</div>
 </div>{{ folio(pg) }}</section>

{% elif pg.type == 'places' %}
<section class="page"><div class="head"><h2>{{pg.title}}</h2><span class="city">{{pg.chapter}}</span></div>
 <div class="body-area"><div class="cards c{{pg.cols or pg['items']|length}}">
 {% for it in pg['items'] %}<div class="card"><div class="ph">{{ img(it.photo, label=('Bientôt' if it.flag == 'soon' else it.name)) }}{{ cred(it.photo) }}</div>
  <div class="tag">{{it.tag}}{{ flag(it.flag) }}</div><h3>{{it.name}}</h3><p>{{it.text}}</p>
  {% if it.info %}<div class="info">{{it.info}}</div>{% endif %}
  <div class="links">{% if it.place %}<a class="btn" href="{{ maps_link(it.place) }}">Voir sur Google Maps ↗</a>{% endif %}{% for l in it.get('links', []) %}<a class="btn terra" href="{{ href(l[1]) }}">{{l[0]}} ↗</a>{% endfor %}</div>
 </div>{% endfor %}</div></div>{{ folio(pg) }}</section>

{% elif pg.type == 'feature' %}
<section class="page"><div class="head"><h2>{{pg.title}}</h2><span class="city">{{pg.chapter}}</span></div>
 <div class="body-area"><div class="split{% if pg.rev %} rev{% endif %}">
  {% if not pg.rev %}<div class="bigph">{{ img(pg.photo) }}{{ cred(pg.photo) }}</div>{% endif %}
  <div class="prose">{% if pg.kicker %}<div class="kicker">{{pg.kicker}}</div>{% endif %}<h3>{{pg.h}}</h3>{% if pg.lede %}<div class="lede">{{pg.lede}}</div>{% endif %}
   {% for b in pg.paras %}<p>{{b}}</p>{% endfor %}
   {% for bx in pg.get('boxes', []) %}<div class="box{% if bx.dark %} dark{% endif %}"><h4>{{bx.h}}</h4>{% if bx.rows %}<table>{% for k, v in bx.rows %}<tr><td>{{k}}</td><td>{{v}}</td></tr>{% endfor %}</table>{% else %}{{bx.text}}{% endif %}</div>{% endfor %}
   {% if pg.videos %}{{ qrs(pg.videos) }}{% endif %}
  </div>
  {% if pg.rev %}<div class="bigph">{{ img(pg.photo) }}{{ cred(pg.photo) }}</div>{% endif %}
 </div></div>{{ folio(pg) }}</section>

{% elif pg.type == 'lists' %}
<section class="page"><div class="head"><h2>{{pg.title}}</h2><span class="city">{{pg.chapter}}</span></div>
 <div class="body-area"><div class="lists l{{pg.groups|length}}">
 {% for g in pg.groups %}<div><h3>{{g.h}}</h3>{% if g.intro %}<div class="intro">{{g.intro}}</div>{% endif %}
  {% for e in g.entries %}<div class="entry"><div class="n">{{e.n}}{{ flag(e.flag) }}</div><div class="t">{{e.t}}</div>{% if e.p %}<p>{{e.p}}</p>{% endif %}
   <div class="meta">{% set a = e.addr or (address(e.place) if e.place else '') %}{% if a %}{{a}}<br>{% endif %}{% set r = rating(e.place) if e.place else '' %}{% if r %}{{r}} · {% endif %}{% if e.place %}<a href="{{ maps_link(e.place) }}">Google Maps ↗</a>{% endif %}{% for l in e.get('links', []) %} · <a href="{{ href(l[1]) }}">{{l[0]}} ↗</a>{% endfor %}{% if e.meta %}<br>{{e.meta}}{% endif %}</div></div>{% endfor %}
 </div>{% endfor %}</div></div>{{ folio(pg) }}</section>

{% elif pg.type == 'practical' %}
<section class="page"><div class="head"><h2>{{pg.title}}</h2><span class="city">{{pg.chapter}}</span></div>
 <div class="body-area"><div class="prac">
  <div><div class="mapbox" style="height:{{ 520 if pg.points else 700 }}px">{% if pg.map %}<img src="{{pg.map}}" alt=""><span class="osm">© contributeurs OpenStreetMap</span>{% endif %}</div>
   {% if pg.points %}<div class="legend">{% for p in pg.points %}<div><b>{{loop.index}}</b><a href="{{ maps_link(p[1]) }}">{{p[0]}}</a></div>{% endfor %}</div>{% endif %}</div>
  <div class="prose">{% for bx in pg.boxes %}<div class="box{% if bx.dark %} dark{% endif %}"><h4>{{bx.h}}</h4>{% if bx.rows %}<table>{% for k, v in bx.rows %}<tr><td>{{k}}</td><td>{{v}}</td></tr>{% endfor %}</table>{% else %}{{bx.text}}{% endif %}</div>{% endfor %}
   {% if pg.videos %}<div class="box" style="background:none;padding:10px 0 0"><h4>À voir en vidéo · scannez ou cliquez</h4>{{ qrs(pg.videos) }}</div>{% endif %}
   <div class="verif">{{pg.verif or 'Informations vérifiées le 1er décembre 2026.'}}</div></div>
 </div></div>{{ folio(pg) }}</section>

{% elif pg.type == 'html' %}
<section class="page {{pg.cls or ''}}">{% if pg.title %}<div class="head"><h2>{{pg.title}}</h2><span class="city">{{pg.chapter or ''}}</span></div>{% endif %}
 <div class="body-area" {% if pg.area_style %}style="{{pg.area_style}}"{% endif %}>{{pg.html}}</div>{{ folio(pg) }}</section>
{% endif %}
{% endfor %}
</body></html>
""")


def credits_html():
    used = sorted(PHOTOS.items(), key=lambda kv: kv[0])
    rows = "".join(f'<div><b>{html.escape(CAPTIONS.get(k, v.get("caption", k)))}</b> — {html.escape(v["author"])}, <a href="{v["page"]}">{html.escape(v["license"])}</a>, via Wikimedia Commons</div>' for k, v in used)
    return ('<div class="cols2" style="grid-template-columns: 1fr 380px">'
            f'<div><div class="kicker" style="margin-bottom:8px">Photographies</div><div class="credits">{rows}</div></div>'
            '<div class="prose" style="font-size:12px"><div class="kicker" style="margin-bottom:8px">Sources et licences</div>'
            '<p style="font-size:12px">Toutes les photographies proviennent de Wikimedia Commons, sous licence libre autorisant un usage commercial (CC0, CC BY, CC BY-SA). Elles sont reproduites sans modification, avec le nom de leur auteur et leur licence.</p>'
            '<p style="font-size:12px">Cartes : © contributeurs OpenStreetMap, licence ODbL. Polices : Playfair Display et Inter (SIL Open Font License).</p>'
            '<p style="font-size:12px">Vidéos : liens vers les publications originales de leurs auteurs sur YouTube ; elles restent la propriété de leurs chaînes.</p>'
            '<p style="font-size:12px">Principales sources : gouv.bj, Bénin Tourisme, AFD, African Parks, France Diplomatie, SPF Affaires étrangères (Belgique), Vatican News, La Nouvelle Tribune, Bénin Web TV, Africanews, Tourmag, iCotonou, Benin360, Wikipédia, fiches Google Maps (consultées le 01/12/2026).</p></div></div>')


def render():
    pages = load_content()
    for i, pg in enumerate(pages, 1):
        pg["n"] = i
    first = {}
    for pg in pages:
        if pg["type"] in ("opener", "compact"):
            first.setdefault(pg["num"], (pg["title"], pg["n"]))
    circ = next(pg["n"] for pg in pages if pg.get("chapter") == "Circuits")
    fin = next(pg["n"] for pg in pages if pg.get("chapter") == "Pour finir")
    chap = "".join(f'<div><span><b>{num:02d}</b> &nbsp;{t}</span><span>{n}</span></div>' for num, (t, n) in sorted(first.items()))
    for pg in pages:
        if pg["type"] == "html":
            pg["html"] = pg["html"].replace("{CHAPTERS}", chap).replace("{P_CIRC}", str(circ)).replace("{P_FIN}", str(fin)).replace("{CREDITS}", credits_html())
    open(OUT_HTML, "w", encoding="utf-8").write(T.render(pages=pages))
    print(f"{len(pages)} pages -> {OUT_HTML}")
    return pages


if __name__ == "__main__":
    render()
