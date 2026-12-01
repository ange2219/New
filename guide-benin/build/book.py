"""Format livre vertical (lecture sur téléphone) : contenu (content/*.py) -> book.html -> PDF.

Deux passes : la première produit le PDF, on y repère la page de chaque chapitre,
puis la seconde remplit le sommaire avec les bons numéros (liens internes cliquables).
Usage : python3 book.py   (le PDF est écrit dans ../Benin-Guide-Immersif-2027.pdf)
"""
import os, re, subprocess, sys
from jinja2 import Environment, BaseLoader
import build as B

BASE = B.BASE
OUT_HTML = os.path.join(BASE, "book.html")
OUT_PDF = os.path.join(BASE, "..", "Benin-Guide-Immersif-2027.pdf")

env = Environment(loader=BaseLoader(), autoescape=False, trim_blocks=True, lstrip_blocks=True)
env.globals.update(B.env.globals)

T = env.from_string(r"""
{% macro whole(key, maxh=900, label='') %}{% set p = photo(key) %}{% if p %}{% if p.width >= p.height %}<img class="whole" src="{{p.file}}" alt="">{% else %}<div class="portrait" style="height:{{maxh}}px"><img src="{{p.file}}" alt="" style="height:{{maxh}}px;width:auto"></div>{% endif %}{% else %}<div class="ph-empty"><div class="nophoto"><span>{{label}}</span></div></div>{% endif %}{% endmacro %}
{% macro img(key, label='') %}{% set p = photo(key) %}{% if p %}<img src="{{p.file}}" alt="" style="width:100%;height:100%;object-fit:cover;object-position: {{ POS.get(key, 'center') }}">{% else %}<div class="nophoto"><span>{{label}}</span></div>{% endif %}{% endmacro %}
{% macro cred(key) %}{% if photo(key) %}<div class="credit">{{ credit(key) }}</div>{% endif %}{% endmacro %}
{% macro flag(f) %}{% if f == 'soon' %}<span class="flag">Bientôt</span>{% endif %}{% endmacro %}
{% macro head(pg) %}<div class="sect-head"><span class="kicker">{{pg.chapter}}</span><h2>{{pg.title}}</h2></div>{% endmacro %}
{% macro box(bx) %}<div class="box{% if bx.dark %} dark{% endif %}"><h4>{{bx.h}}</h4>{% if bx.rows %}{% for k, v in bx.rows %}<div class="row"><b>{{k}}</b>{{v}}</div>{% endfor %}{% else %}{{bx.text}}{% endif %}</div>{% endmacro %}
{% macro videos(ids) %}<div class="videos"><h4>À voir en vidéo · scannez ou touchez</h4>{% for i in ids %}{% set v = VIDEOS[i] %}<a class="qr" href="{{v.url}}"><img src="{{v.qr}}" alt=""><div class="q"><b>{{v.label}}</b><span>{{v.channel}}{% if v.date %} · {{ frdate(v.date) }}{% endif %}</span><em>Regarder sur YouTube ↗</em></div></a>{% endfor %}</div>{% endmacro %}

<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>Bénin — Le guide immersif</title><link rel="stylesheet" href="book.css"></head><body>
{% for pg in pages %}
{% if pg.type == 'cover' %}
<section class="full cover">{{ img(pg.photo) }}<div class="shade"></div>
 <div class="top"><div class="kicker">{{pg.kicker}}</div><h1>{{pg.title}}</h1><div class="sub">{{pg.sub}}</div></div>
 <div class="bottom">{{pg.list}}<div class="ed">{{pg.edition}}</div></div>
 <div class="credit">{{ credit(pg.photo) }}</div></section>

{% elif pg.type in ('opener', 'compact') %}
<section class="full opener" id="ch{{pg.num}}"><div class="oph">{{ whole(pg.photo, 820) }}</div>{% if photo(pg.photo) %}<div class="credit" style="padding:0 64px">{{ credit(pg.photo) }}</div>{% endif %}
 <div class="txt"><div class="num">Chapitre {{ '%02d' % pg.num }}</div><h1>{{pg.title}}</h1><div class="region">{{pg.region}}</div><div class="lede">{{pg.lede}}</div></div></section>
<section class="sect cont" style="margin-top:0">
 {% for b in pg.body %}<p>{{b}}</p>{% endfor %}
 {% if pg.warn %}<div class="warn">{{pg.warn}}</div>{% endif %}
 {% if pg.facts %}<div class="facts">{% for k, v in pg.facts %}<div><b>{{k}}</b>{{v}}</div>{% endfor %}</div>{% endif %}
 {% for bx in pg.get('boxes', []) %}{{ box(bx) }}{% endfor %}
 {% if pg.videos %}{{ videos(pg.videos) }}{% endif %}
</section>

{% elif pg.type == 'places' %}
<section class="sect">{{ head(pg) }}
 {% for it in pg['items'] %}<div class="card"><div class="top">{{ whole(it.photo, 760, 'Bientôt' if it.flag == 'soon' else it.name) }}{{ cred(it.photo) }}
  <div class="kicker tag">{{it.tag}}{{ flag(it.flag) }}</div><h3>{{it.name}}</h3></div><p>{{it.text}}</p>
  {% if it.info %}<div class="info">{{it.info}}</div>{% endif %}
  <div class="links">{% if it.place %}<a href="{{ maps_link(it.place) }}">Voir sur Google Maps ↗</a>{% endif %}{% for l in it.get('links', []) %}<a class="terra" href="{{ href(l[1]) }}">{{l[0]}} ↗</a>{% endfor %}</div>
 </div>{% endfor %}</section>

{% elif pg.type == 'feature' %}
<section class="sect">{{ head(pg) }}
 <div class="fig">{{ whole(pg.photo, 860) }}{{ cred(pg.photo) }}</div>
 {% if pg.kicker %}<div class="kicker">{{pg.kicker}}</div>{% endif %}<h3 style="font-size:50px;line-height:1.12;margin:8px 0 18px">{{pg.h}}</h3>
 {% if pg.lede %}<div class="lede">{{pg.lede}}</div>{% endif %}
 {% for b in pg.paras %}<p>{{b}}</p>{% endfor %}
 {% for bx in pg.get('boxes', []) %}{{ box(bx) }}{% endfor %}
 {% if pg.videos %}{{ videos(pg.videos) }}{% endif %}</section>

{% elif pg.type == 'lists' %}
<section class="sect">{{ head(pg) }}
 {% for g in pg.groups %}<div class="group"><h3>{{g.h}}</h3>{% if g.intro %}<div class="intro">{{g.intro}}</div>{% endif %}
  {% for e in g.entries %}<div class="entry"><div class="n">{{e.n}}{{ flag(e.flag) }}</div><div class="t">{{e.t}}</div>{% if e.p %}<p>{{e.p}}</p>{% endif %}
   <div class="meta">{% set a = e.addr or (address(e.place) if e.place else '') %}{% if a %}{{a}}<br>{% endif %}{% set r = rating(e.place) if e.place else '' %}{% if r %}{{r}}<br>{% endif %}{% if e.place %}<a href="{{ maps_link(e.place) }}">Google Maps ↗</a>{% endif %}{% for l in e.get('links', []) %}{% if e.place or not loop.first %} · {% endif %}<a href="{{ href(l[1]) }}">{{l[0]}} ↗</a>{% endfor %}{% if e.meta %}<br>{{e.meta}}{% endif %}</div></div>{% endfor %}
 </div>{% endfor %}</section>

{% elif pg.type == 'practical' %}
<section class="sect">{{ head(pg) }}
 {% if pg.map %}<div class="map"><img src="{{pg.map}}" alt=""></div><div class="osm">Carte © contributeurs OpenStreetMap</div>{% endif %}
 {% if pg.points %}<ul class="legend">{% for p in pg.points %}<li><span>{{loop.index}}</span><a href="{{ maps_link(p[1]) }}">{{p[0]}}</a></li>{% endfor %}</ul>{% endif %}
 {% for bx in pg.boxes %}{{ box(bx) }}{% endfor %}
 {% if pg.videos %}{{ videos(pg.videos) }}{% endif %}
 <div class="verif">{{pg.verif or 'Informations vérifiées le 1er décembre 2026.'}}</div></section>

{% elif pg.type == 'html' %}
<section class="sect newpage">{% if pg.title %}{{ head(pg) }}{% endif %}{{pg.html}}</section>
{% endif %}
{% endfor %}
</body></html>
""")


def toc_html(pages, pagemap):
    rows = []
    for label, anchor in [("Le Bénin en bref", "intro"), ("Informations pratiques", "pratique")]:
        rows.append(f'<a href="#{anchor}"><span>{label}</span><span class="pg">{pagemap.get(anchor, "")}</span></a>')
    for pg in pages:
        if pg["type"] in ("opener", "compact"):
            a = f'ch{pg["num"]}'
            rows.append(f'<a href="#{a}"><span><b>{pg["num"]:02d}</b>{pg["title"]}</span><span class="pg">{pagemap.get(a, "")}</span></a>')
    for label, anchor in [("Circuits", "circuits"), ("Infos utiles et crédits", "fin")]:
        rows.append(f'<a href="#{anchor}"><span>{label}</span><span class="pg">{pagemap.get(anchor, "")}</span></a>')
    return '<div class="toc">' + "".join(rows) + "</div>"


def render(pagemap):
    pages = B.load_content()
    for pg in pages:
        if pg["type"] == "html":
            pg["html"] = pg["html"].replace("{TOC}", toc_html(pages, pagemap)).replace("{CREDITS}", credits_book())
    open(OUT_HTML, "w", encoding="utf-8").write(T.render(pages=pages))
    subprocess.run(["node", os.path.join(BASE, "render_book.cjs"), OUT_HTML, OUT_PDF], check=True,
                   env={**os.environ, "NODE_PATH": subprocess.check_output(["npm", "root", "-g"], text=True).strip()})
    return pages


def credits_book():
    used = set()
    def walk(o):
        if isinstance(o, dict):
            for k, v in o.items():
                if k == "photo" and isinstance(v, str): used.add(v)
                else: walk(v)
        elif isinstance(o, list): [walk(x) for x in o]
    walk(B.load_content())
    rows = "".join(f'<div><b>{B.html.escape(B.CAPTIONS.get(k, v.get("caption", k)))}</b> — {B.html.escape(v["author"])}, <a href="{v["page"]}">{B.html.escape(v["license"])}</a>, Wikimedia Commons</div>'
                   for k, v in sorted(B.PHOTOS.items()) if k in used)
    return ('<p>Toutes les photographies proviennent de Wikimedia Commons, sous licence libre autorisant un usage commercial (CC0, domaine public, CC BY, CC BY-SA). Elles sont reproduites avec le nom de leur auteur et leur licence ; seul un recadrage d\'affichage a été appliqué.</p>'
            '<p>Cartes : © contributeurs OpenStreetMap (licence ODbL). Polices : Playfair Display et Inter (SIL Open Font License). Vidéos : liens vers les publications originales de leurs auteurs sur YouTube.</p>'
            f'<div class="credits">{rows}</div>'
            '<p class="muted" style="margin-top:24px;font-size:24px">Principales sources : gouv.bj, Bénin Tourisme, AFD, African Parks, France Diplomatie, SPF Affaires étrangères (Belgique), La Nouvelle Tribune, Bénin Web TV, Africanews, Tourmag, iCotonou, Benin360, Wikipédia, fiches Google Maps (consultées le 01/12/2026). Le détail figure dans le dossier « Sources et vérifications ».</p>')


def find_pages():
    import pymupdf
    doc = pymupdf.open(OUT_PDF)
    return {k: v["page"] + 1 for k, v in doc.resolve_names().items()}, len(doc)


if __name__ == "__main__":
    render({})
    pm, n = find_pages()
    render(pm)
    pm2, n2 = find_pages()
    print(n2, "pages ; sommaire :", pm2, "(stable)" if pm2 == pm else "(ÉCART : relancer)")
