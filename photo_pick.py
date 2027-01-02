# Ajout de photos Wikimedia Commons au site.
# python photo_pick.py sheet <clé> "<recherche>"      -> _cand/<clé>.json + _cand/<clé>.jpg (planche numérotée)
# python photo_pick.py get <clé> <n> "<légende>"      -> img/<clé>.webp (1200x800) + entrée dans photos.json
import io, json, os, re, sys, time, urllib.parse, urllib.request
from PIL import Image, ImageDraw, ImageOps

HERE = os.path.dirname(os.path.abspath(__file__))
UA = {"User-Agent": "chinemodedemploi-bot/1.0"}
API = "https://commons.wikimedia.org/w/api.php?"
CAND = os.path.join(HERE, "_cand"); os.makedirs(CAND, exist_ok=True)

def get(url, tries=6):
    for a in range(tries):
        try: return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=90).read()
        except Exception as e:
            if a == tries - 1: raise
            time.sleep(40 * (a + 1) if "429" in str(e) else 6)

def query(params, w=330):
    params.update(prop="imageinfo", iiprop="url|size|extmetadata", iiextmetadatafilter="LicenseShortName|Artist", iiurlwidth=w, format="json")
    for a in range(8):
        d = json.loads(get(API + urllib.parse.urlencode(params)))
        if "error" not in d: return list(d.get("query", {}).get("pages", {}).values())
        time.sleep(20 * (a + 1))
    raise RuntimeError(d["error"])

def cats(prefix):
    d = json.loads(get(API + urllib.parse.urlencode(dict(action="query", list="allcategories", acprefix=prefix, aclimit=15, acprop="size", format="json"))))
    return [c["*"] for c in d.get("query", {}).get("allcategories", []) if c.get("files", 0) >= 3]

def sheet(key, search):
    if search.startswith("cat:"):                      # cat:Préfixe de catégorie (évite le moteur de recherche saturé)
        cs = cats(search[4:]); print(key, "catégories :", cs[:6]); pages = []
        for c in cs[:4]:
            pages += query(dict(action="query", generator="categorymembers", gcmtitle="Category:" + c, gcmtype="file", gcmlimit=40))
            time.sleep(1)
    else:
        pages = sorted(query(dict(action="query", generator="search", gsrsearch=search + " filetype:bitmap", gsrnamespace=6, gsrlimit=50)), key=lambda p: p.get("index", 0))
    cand = []
    for p in pages:
        if "imageinfo" not in p: continue
        i = p["imageinfo"][0]; lic = i.get("extmetadata", {}).get("LicenseShortName", {}).get("value", "")
        if i["width"] >= 1500 and i["width"] >= i["height"] * 1.2 and (lic.startswith("CC") or "Public" in lic):
            cand.append((p["title"], lic, i["thumburl"]))
    cand = cand[:12]
    json.dump(cand, open(f"{CAND}/{key}.json", "w", encoding="utf-8"), ensure_ascii=False)
    s = Image.new("RGB", (6 * 330, 2 * 240), "white"); dr = ImageDraw.Draw(s)
    for k, c in enumerate(cand):
        try: im = Image.open(io.BytesIO(get(c[2], 2))).convert("RGB"); im.thumbnail((330, 220))
        except Exception: im = Image.new("RGB", (330, 220), "red")
        x, y = k % 6 * 330, k // 6 * 240; s.paste(im, (x, y)); dr.rectangle((x, y, x + 34, y + 22), fill="yellow"); dr.text((x + 6, y + 5), str(k), fill="black")
        time.sleep(0.3)
    s.save(f"{CAND}/{key}.jpg", quality=72); print(key, len(cand))

def fetch(key, n, cap):
    t = json.load(open(f"{CAND}/{key}.json", encoding="utf-8"))[n][0]
    p = query(dict(action="query", titles=t), w=1800)[0]; i = p["imageinfo"][0]
    im = ImageOps.exif_transpose(Image.open(io.BytesIO(get(i["thumburl"])))).convert("RGB")
    im = ImageOps.fit(im, (1200, 800), Image.LANCZOS)
    im.save(f"{HERE}/img/{key}.webp", quality=80)
    art = re.sub("<[^>]+>", "", i["extmetadata"].get("Artist", {}).get("value", "")).strip()[:60] or "auteur inconnu"
    lic = i["extmetadata"].get("LicenseShortName", {}).get("value", "")
    pj = f"{HERE}/photos.json"; d = json.load(open(pj, encoding="utf-8"))
    name = t.split(":", 1)[1].rsplit(".", 1)[0]
    d[key] = [cap, name, art, lic, "https://commons.wikimedia.org/wiki/" + urllib.parse.quote(t.replace(" ", "_"))]
    json.dump(d, open(pj, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(key, "ok", art, lic)

if __name__ == "__main__":
    if sys.argv[1] == "sheet": sheet(sys.argv[2], sys.argv[3])
    else: fetch(sys.argv[2], int(sys.argv[3]), sys.argv[4])
