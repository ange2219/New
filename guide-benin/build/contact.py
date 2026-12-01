"""Planches-contact : python3 contact.py 'requête1' 'requête2' ... -> sheets/<n>.png (vignettes numérotées) + index json"""
import json, os, sys, time, hashlib, urllib.request, urllib.error, io
from PIL import Image, ImageDraw, ImageFont
S = "/tmp/claude-0/-home-user-New/dd332150-38f0-5d1b-a502-8e28383a0d19/scratchpad"
UA = {"User-Agent": "BeninGuideResearch/1.0 (editorial research; respects rate limits)"}
recs = [json.loads(l) for l in open(os.path.join(os.path.dirname(__file__), "../data/commons.jsonl"), encoding="utf-8")]
def thumb(r):
    fn = os.path.join(S, "thumbs", hashlib.md5(r["title"].encode()).hexdigest() + ".jpg")
    if os.path.exists(fn): return fn
    import re as _re
    u = _re.sub(r"/\d+px-", "/330px-", r["thumb"]) if r.get("thumb") else None
    if not u: return None
    for _ in range(5):
        try:
            data = urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60).read()
            Image.open(io.BytesIO(data)).convert("RGB").save(fn); time.sleep(0.7); return fn
        except urllib.error.HTTPError as e:
            if e.code == 429:
                ra = int(e.headers.get("retry-after", "20"))
                if ra > 60: return None
                time.sleep(ra + 2); continue
            return None
        except Exception: return None
name = sys.argv[1]; qs = sys.argv[2:]
seen = set(); sel = []
for r in recs:
    if r["query"] in qs and r["ok"] and r["w"] >= 1400 and r["title"] not in seen and r["w"] >= r["h"] * 0.6:
        seen.add(r["title"]); sel.append(r)
sel = sel[:40]
cells = []
for i, r in enumerate(sel):
    f = thumb(r)
    if f: cells.append((i, r, f))
cols = 8; cw, ch = 240, 180
sheet = Image.new("RGB", (cols * cw, ((len(cells) + cols - 1) // cols) * (ch + 16)), "white")
d = ImageDraw.Draw(sheet)
for k, (i, r, f) in enumerate(cells):
    im = Image.open(f); im.thumbnail((cw - 6, ch - 6))
    x, y = (k % cols) * cw, (k // cols) * (ch + 16)
    sheet.paste(im, (x + 3, y + 3)); d.rectangle([x + 3, y + 3, x + 34, y + 22], fill="black"); d.text((x + 6, y + 6), str(i), fill="yellow")
    d.text((x + 3, y + ch - 2), r["title"][5:38], fill="black")
sheet.save(os.path.join(S, "sheets", name + ".png"))
json.dump({str(i): r for i, r, f in cells}, open(os.path.join(S, "sheets", name + ".json"), "w"), ensure_ascii=False)
print(name, len(cells), "vignettes")
