"""Produit guide-benin/sources-et-verifications.md : traçabilité de chaque lieu, vidéo et photo utilisés dans le guide."""
import glob, importlib.util, json, os, re

BASE = os.path.dirname(os.path.abspath(__file__)); DATA = os.path.join(BASE, "..", "data")
places = json.load(open(os.path.join(DATA, "places.json"), encoding="utf-8"))
photos = json.load(open(os.path.join(DATA, "photos.json"), encoding="utf-8"))
videos = {v["id"]: v for l in json.load(open(os.path.join(DATA, "videos_verified.json"), encoding="utf-8")).values() for v in l}

pages = []
for f in sorted(glob.glob(os.path.join(BASE, "content", "*.py"))):
    spec = importlib.util.spec_from_file_location("m", f); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    pages += m.PAGES

used_places, used_videos, used_photos = {}, [], []
def walk(o, chap):
    if isinstance(o, dict):
        for k, v in o.items():
            if k == "place" and isinstance(v, str): used_places.setdefault(v, chap)
            elif k == "photo" and isinstance(v, str): used_photos.append(v)
            elif k == "videos": used_videos.extend(v)
            elif k == "points": [used_places.setdefault(p[1], chap) for p in v]
            else: walk(v, chap)
    elif isinstance(o, (list, tuple)):
        for x in o: walk(x, chap)
    elif isinstance(o, str) and o.startswith("MAPS:"):
        used_places.setdefault(o[5:], chap)
for pg in pages:
    walk(pg, pg.get("chapter", ""))

L = ["# Sources et vérifications du guide « Bénin — Le guide immersif »", "",
     "Toutes les vérifications ci-dessous ont été faites le **1er décembre 2026**.", "",
     "## 1. Lieux, hôtels et restaurants (fiches Google Maps)", "",
     "« Fiche exacte » : le lien ouvre la fiche Google Maps de l'établissement (contrôlé automatiquement à l'ouverture). « Recherche » : aucune fiche unique n'a été trouvée ; le lien lance une recherche Google Maps.", "",
     "| Chapitre | Lieu (clé de recherche) | Nom sur Google Maps | Adresse | Note | Lien |", "|---|---|---|---|---|---|"]
for k, chap in sorted(used_places.items(), key=lambda x: (x[1], x[0])):
    p = places.get(k)
    if p:
        addr = (p.get("address") or "").replace("Adresse: ", "").strip()
        rate = (p.get("rating") or "").replace("\n", " ")
        L.append(f"| {chap} | {k} | {p['name']} | {addr} | {rate} | [Fiche exacte]({p['url']}) |")
    else:
        L.append(f"| {chap} | {k} | — | — | — | Recherche |")
L += ["", "## 2. Vidéos YouTube (QR codes)", "",
      "Chaque vidéo a été vérifiée via l'API oEmbed de YouTube (existence, titre, chaîne) ; chaque QR code a été relu automatiquement et renvoie exactement à l'URL indiquée.", "",
      "| Libellé dans le guide | Titre exact | Chaîne | Date de publication | Lien |", "|---|---|---|---|---|"]
for vid in dict.fromkeys(used_videos):
    v = videos[vid]
    L.append(f"| {v['label']} | {v['title']} | {v['channel']} | {v.get('date') or 'non relevée'} | {v['url']} |")
L += ["", "## 3. Photographies (Wikimedia Commons)", "",
      "Licences acceptées : CC0, domaine public, CC BY, CC BY-SA (usage commercial autorisé, avec mention de l'auteur et de la licence). Les images sont reproduites sans modification autre qu'un recadrage d'affichage.", "",
      "| Clé | Fichier | Auteur | Licence | Page source |", "|---|---|---|---|---|"]
for k in dict.fromkeys(used_photos + ["cover"]):
    p = photos.get(k)
    if p:
        L.append(f"| {k} | {p['title'][5:]} | {p['author']} | {p['license']} | {p['page']} |")
L += ["", "## 4. Faits clés et leurs sources", "",
      "| Information | Source |", "|---|---|",
      "| Statue de l'Amazone : 30 m hors socle, 150 t, inaugurée le 30/07/2022 | gouv.bj (monument-amazone) ; Bénin Web TV |",
      "| WeLovEya 2026 : 26 et 27 décembre, Place de l'Amazone | Bénin Web TV (novembre 2026) |",
      "| Vodun Days 2027 : du 2 au 9 janvier ; fériés les 7 et 8 janvier | Bénin Web TV ; Afar |",
      "| Festival des Masques 2026 : 25 et 26 juillet | gouv.bj |",
      "| Gaani 2026 : 25-27 août ; arène de 3 500 places | Bénin Web TV ; La Nouvelle Tribune ; Africanews |",
      "| Nonvitcha 2026 : 105e édition, 24 mai | La Nouvelle Tribune |",
      "| Sofitel Cotonou Marina : ouvert le 01/09/2024, 198 chambres | Tourmag ; Hospitality Net ; Accor |",
      "| Dhawa Ouidah : 132 chambres, ouverture annoncée au printemps 2027 | dhawa.com ; gouv.bj |",
      "| Club Med Avlékété : ouverture annoncée en 2028 | Tourmag |",
      "| MuRAD (Abomey) : en construction, 35 M€ AFD | AFD (plaquette octobre 2026) ; La Nouvelle Tribune (octobre 2026) |",
      "| Navire-musée L'Aurore : « ouverture prochaine » | Africanews (avril 2026) ; Bénin Web TV ; Bénin Bouge TV |",
      "| Georgiana Viou : née à Cotonou, étoile Michelin en 2023 (Rouge, Nîmes) | Wikipédia |",
      "| Place de l'Étoile Rouge : construite vers 1975 | Wikipédia |",
      "| Bio Guéra (1856-1916), prince wassangari | Wikipédia |",
      "| Fièvre jaune obligatoire | France Diplomatie, conseils santé (consulté le 01/12/2026) |",
      "| Zones de sécurité (France, 21/04/2026 ; Belgique, 02/09/2026) | diplomatie.gouv.fr ; diplomatie.belgium.be (textes archivés dans data/) |",
      "", "## 5. Points non vérifiables ou volontairement écartés", "",
      "- **Villes retirées à la demande de l'éditeur** (format livre) : Possotomè, Dassa-Zoumè, Savalou, Natitingou, Kétou. Leur contenu est archivé dans build/archive_villes_retirees/.",
      "- **Établissements définitivement fermés** (Google Maps) : Auberge de Grand-Popo, Hôtel Beaurivage (Porto-Novo), El Dorado Beach Club (Cotonou, la plage protégée reste citée), Fondation Zinsou de Cotonou (ancien espace).",
      "- **Établissements introuvables sur Google Maps**, retirés : L'Orangerie, Chez Maman Piment, Maquis Le Cocotier, Le Loft, Le Karé Électrique, Kaya.",
      "- **Site officiel de WeLovEya** (weloveya.sesur.bj) : certificat de sécurité invalide le 01/12/2026, lien non imprimé.",
      "- **Tarifs de l'e-visa** : affichés uniquement au moment de la demande sur evisa.bj, non imprimés.",
      "- **Pages « Gro Griot »** : introuvable dans les moteurs de recherche ; **Facebook et Instagram** exigent une connexion, seul leur contenu public indexé a été exploité.",
      "- **Dates de publication de certaines vidéos** : YouTube limite les requêtes automatiques ; les dates manquantes sont indiquées « non relevée ».",
      ]
open(os.path.join(BASE, "..", "sources-et-verifications.md"), "w", encoding="utf-8").write("\n".join(L) + "\n")
print(len(used_places), "lieux ;", len(set(used_videos)), "vidéos ;", len(set(used_photos)), "photos")
