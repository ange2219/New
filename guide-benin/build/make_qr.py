import json, urllib.request, urllib.parse, qrcode, cv2, os, sys
base = os.path.dirname(os.path.abspath(__file__))
V = json.load(open(os.path.join(base, "../data/videos.json"), encoding="utf-8"))
out = {}; bad = []
for ch, lst in V.items():
    for vid, label in lst:
        url = f"https://www.youtube.com/watch?v={vid}"
        try:
            o = json.load(urllib.request.urlopen("https://www.youtube.com/oembed?format=json&url=" + urllib.parse.quote(url), timeout=30))
        except Exception as e:
            bad.append((ch, vid, str(e))); continue
        png = os.path.join(base, "qr", f"{vid}.png")
        img = qrcode.make(url, box_size=10, border=4, error_correction=qrcode.constants.ERROR_CORRECT_M)
        img.save(png)
        dec, _, _ = cv2.QRCodeDetector().detectAndDecode(cv2.imread(png))
        ok = dec == url
        if not ok: bad.append((ch, vid, "QR decode mismatch: " + dec))
        out.setdefault(ch, []).append(dict(id=vid, url=url, label=label, title=o["title"], channel=o["author_name"], qr=f"qr/{vid}.png", qr_ok=ok))
        print(("OK " if ok else "KO ") + ch, vid, o["author_name"], "|", o["title"][:70])
json.dump(out, open(os.path.join(base, "../data/videos_verified.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("PROBLEMES:", bad)
