# Génère le site statique « Chine mode d'emploi » (FR + /en) dans le dossier courant.
# Lancer : python build.py   (depuis C:\Users\nilsv\chine-voyage\site)
import json, os, html, datetime
from content_fr import ARTICLES as FR
from content_en import ARTICLES as EN
from content_regions import ARTICLES as REG
import re

SHOW_GUIDE = False  # encart du guide Gumroad, désactivé pour le moment
SLIDES = ["yuanyang", "tulou", "zhangjiajie", "yangshuo", "templeheaven", "danxia"]

DOMAIN = "https://chinemodedemploi.fr"
GUIDE = "https://nilsvance.gumroad.com/l/heqkti"
AFF = "Allianceid=11877727&amp;SID=339321641"
TODAY = datetime.date.today().isoformat()
MAJ_FR = "décembre 2026"
MAJ_EN = "December 2026"

PHOTOS = {  # fichier: (lieu, titre, auteur, licence, url)
 "zhaoxing": ("Zhaoxing, Guizhou", "Sunset in Zhaoxing", "ogwen", "CC BY-SA 3.0", "https://commons.wikimedia.org/wiki/File:Sunset_in_Zhaoxing_-_panoramio.jpg"),
 "bund": ("Le Bund, Shanghai", "Shanghai-Bund-20-Skyline-2012-gje", "Gerd Eichmann", "CC BY-SA 4.0", "https://commons.wikimedia.org/wiki/File:Shanghai-Bund-20-Skyline-2012-gje.jpg"),
 "streetfood": ("Street food", "Chinese street food", "Jidda3711", "CC0", "https://commons.wikimedia.org/wiki/File:Chinese_street_food.jpg"),
 "train": ("Gare de Pékin Ouest", "G category high speed train, Beijing West Railway Station", "Fabio Achilli", "CC BY 2.0", "https://commons.wikimedia.org/wiki/File:G_category_high_speed_train,_Beijing_West_Railway_Station,_China.jpg"),
 "metro": ("Métro de Shanghai", "Shanghai Metro - Line 7 - South Yanggao Road", "Azylber", "CC BY-SA 3.0", "https://commons.wikimedia.org/wiki/File:Shanghai_Metro_-_Line_7_-_South_Yanggao_Road.JPG"),
 "traininside": ("TGV chinois", "Interior of China Railway High-speed train", "HKFumi", "CC BY-SA 3.0", "https://commons.wikimedia.org/wiki/File:Interior_of_China_Railway_High-speed_train.jpg"),
 "hotpot": ("Hotpot de Chongqing", "Yuanyang Chongqing Hotpot Box Hill", "Akira CA", "CC0", "https://commons.wikimedia.org/wiki/File:Yuanyang_Chongqing_Hotpot_Box_Hill.jpg"),
 "tulou": ("Tulou de Tianluokeng, Fujian", "Earth buildings-Tianluokeng", "Gisling", "CC BY-SA 3.0", "https://commons.wikimedia.org/wiki/File:Earth_buildings-Tianluokeng.jpg"),
 "jinshanling": ("Grande Muraille à Jinshanling", "Jinshanling Great Wall, near Beijing, 2026 (1)", "Richard Mortel", "CC BY 4.0", "https://commons.wikimedia.org/wiki/File:Jinshanling_Great_Wall,_near_Beijing,_2026_(1).jpg"),
 "shaxi": ("Shaxi, Yunnan", "Shaxi, Yunnan, China", "Matthieu Lelievre", "CC BY-SA 2.0", "https://commons.wikimedia.org/wiki/File:Shaxi,_Yunnan,_China.jpg"),
 "xingping": ("Xingping, Guangxi", "Xingping 114", "ReeveJ", "CC BY-SA 3.0", "https://commons.wikimedia.org/wiki/File:Xingping_114.JPG"),
 "sanqingshan": ("Sanqingshan, Jiangxi", "19190-SanQingShan", "xiquinhosilva", "CC BY 2.0", "https://commons.wikimedia.org/wiki/File:19190-SanQingShan_(45434925915).jpg"),
 "xitang": ("Xitang, Zhejiang", "1 xitang zhejiang 2023", "Chensiyuan", "CC BY-SA 4.0", "https://commons.wikimedia.org/wiki/File:1_xitang_zhejiang_2023.jpg"),
 "danba": ("Danba, Sichuan", "Danba diaolou", "Munford", "CC BY-SA 3.0", "https://commons.wikimedia.org/wiki/File:Danba_diaolou.jpg"),
 "tagong": ("Tagong, Sichuan", "Jinlong Gompa monastery a Zhara Lhatse massif", "Honza.jerman", "CC BY-SA 4.0", "https://commons.wikimedia.org/wiki/File:Jinlong_Gompa_monastery_a_Zhara_Lhatse_massif.jpg"),
 "langmusi": ("Langmusi, Gansu", "Langmusi - 3", "明雨卿晨", "CC BY-SA 2.5", "https://commons.wikimedia.org/wiki/File:Langmusi_-_3.jpg"),
 "kaiping": ("Kaiping, Guangdong", "18075-Kaiping", "xiquinhosilva", "CC BY 2.0", "https://commons.wikimedia.org/wiki/File:18075-Kaiping_(25798329718).jpg"),
 "quanzhou": ("Quanzhou, Fujian", "The courtyard of Quanzhou Kaiyuan Temple", "Tyg728", "CC BY-SA 4.0", "https://commons.wikimedia.org/wiki/File:The_courtyard_of_Quanzhou_Kaiyuan_Temple_20170727.jpg"),
}

CSS = """
:root{--jade:#0f5c4d;--deep:#0f3d34;--red:#d7263d;--mint:#e4f1ec;--pink:#fde8eb;--ink:#17211e;--mute:#5b6b66;--line:#e7dccb;--paper:#f8f3ea;--mint:#e6f0ea}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%}
body{margin:0;font:17px/1.65 Inter,system-ui,-apple-system,Segoe UI,Roboto,sans-serif;color:var(--ink);background:var(--paper)}
a{color:var(--jade)}img{max-width:100%;display:block}
h1,h2,h3{font-family:Outfit,Inter,system-ui,sans-serif;line-height:1.2;color:var(--deep)}
h1{font-size:clamp(30px,5vw,46px);margin:.2em 0 .4em}h2{font-size:26px;margin:1.8em 0 .5em}h3{font-size:19px;margin:1.4em 0 .3em}
.wrap{max-width:760px;margin:0 auto;padding:0 20px}.wide{max-width:1100px}
header.top{border-bottom:1px solid var(--line);background:rgba(248,243,234,.92);backdrop-filter:blur(8px);position:sticky;top:0;z-index:5}
header.top .wrap{display:flex;align-items:center;gap:18px;height:58px}
.logo{font-family:Outfit,sans-serif;font-weight:700;font-size:19px;color:var(--deep);text-decoration:none;display:flex;align-items:center;gap:8px;white-space:nowrap}
.logo span{background:var(--red);color:#fff;border-radius:6px;width:28px;height:28px;display:grid;place-items:center;font-size:15px}
nav.menu{margin-left:auto;display:flex;gap:16px;font-size:15px;overflow-x:auto}nav.menu a{text-decoration:none;color:var(--ink);white-space:nowrap}
.lang{font-size:13px;border:1px solid var(--line);border-radius:6px;padding:2px 7px;text-decoration:none}
.hero{position:relative;color:#fff;background:var(--deep)}
.hero img{width:100%;max-width:none;height:clamp(260px,44vw,480px);object-fit:cover;opacity:.95}
.hero .txt{position:absolute;inset:auto 0 0 0;padding:70px 0 30px;background:linear-gradient(transparent,rgba(9,35,30,.55) 45%,rgba(9,35,30,.88));text-shadow:0 1px 8px rgba(0,0,0,.35)}
.hero h1{color:#fff;margin:0 0 6px}.hero p{margin:0;font-size:18px;max-width:640px}
.cr{font-size:11px;color:var(--mute);margin:6px 0 0}.hero .cr{position:absolute;right:10px;left:10px;text-align:right;top:8px;color:#fff;opacity:.8}
.hero .cr a{color:#fff}
.meta{color:var(--mute);font-size:14px;margin:18px 0 0}
.lead{font-size:19px;color:#2c3a36}
.box{background:var(--mint);border-radius:12px;padding:16px 20px;margin:22px 0}
.warn{background:var(--pink)}
.box p:first-child{margin-top:0}.box p:last-child{margin-bottom:0}
.toc{background:#fff;border:1px solid var(--line);border-radius:12px;padding:12px 20px;margin:22px 0;font-size:15px}
.toc ol{margin:6px 0;padding-left:20px}
table{border-collapse:collapse;width:100%;background:#fff;font-size:15px;margin:16px 0;display:block;overflow-x:auto}
th,td{border-bottom:1px solid var(--line);padding:9px 10px;text-align:left;vertical-align:top}th{background:var(--deep);color:#fff;font-weight:600}
.cta{background:var(--deep);color:#fff;border-radius:16px;padding:24px;margin:34px 0;display:grid;gap:16px;grid-template-columns:110px 1fr;align-items:center}
.cta img{border-radius:8px;box-shadow:0 6px 18px rgba(0,0,0,.35)}
.cta h3{color:#fff;margin:0 0 4px}.cta p{margin:0 0 12px;color:#cfe7df}
.btn{display:inline-block;background:var(--red);color:#fff;font-weight:600;text-decoration:none;border-radius:999px;padding:11px 20px}
.btn.alt{background:var(--jade)}
.aff{display:flex;gap:10px;flex-wrap:wrap;margin:14px 0}
figure{margin:24px 0}figure img{border-radius:12px;width:100%;height:auto;aspect-ratio:16/9;object-fit:cover}
figcaption{font-size:13px;color:var(--mute);margin-top:6px}
.faq details{border-bottom:1px solid var(--line);padding:10px 0}.faq summary{font-weight:600;cursor:pointer}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:20px;margin:20px 0 40px}
.card{text-decoration:none;color:var(--ink);border:1px solid var(--line);border-radius:14px;overflow:hidden;background:#fff;transition:transform .15s,box-shadow .15s;box-shadow:0 2px 10px rgba(60,40,10,.06)}
.card:hover{transform:translateY(-3px)}.card img{aspect-ratio:16/10;object-fit:cover;width:100%;height:auto}
.card div{padding:12px 16px 16px}.card h3{margin:0 0 4px;font-size:18px}.card p{margin:0;font-size:14px;color:var(--mute)}
.related{border-top:1px solid var(--line);margin-top:40px;padding-top:10px}
footer{background:var(--deep);color:#cfe7df;font-size:14px;margin-top:50px;padding:30px 0}footer a{color:#fff}
.slides{height:clamp(300px,48vw,520px);overflow:hidden}
.slide{position:absolute;inset:0;opacity:0;animation:fade 30s infinite}
.slide img{width:100%;height:100%;object-fit:cover;opacity:1}
.slide span{position:absolute;right:14px;top:10px;font-size:13px;background:rgba(0,0,0,.35);padding:3px 9px;border-radius:999px}
.slides .txt{z-index:2}
@keyframes fade{0%{opacity:0}3%{opacity:1}17%{opacity:1}20%{opacity:0}100%{opacity:0}}
@media(prefers-reduced-motion:reduce){.slide{animation:none}.slide:first-child{opacity:1}}
.credits{border-top:1px solid var(--line);margin-top:40px;padding:14px 0 4px;font-size:12px;color:var(--mute)}
.credits h2{font-size:14px;margin:0 0 6px;color:var(--mute)}.credits ul{margin:0;padding-left:18px;columns:2 320px}.credits a{color:var(--mute)}
.brief{display:grid;grid-template-columns:repeat(auto-fit,minmax(160px,1fr));gap:1px;background:var(--line);border:1px solid var(--line);border-radius:14px;overflow:hidden;margin:24px 0}
.brief div{background:#fff;padding:12px 16px}.brief span{display:block;font-size:12px;text-transform:uppercase;letter-spacing:.06em;color:var(--mute)}.brief strong{font-size:15px;color:var(--deep)}
.classics{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:16px}
.cl img,.cl .ph{width:100%;aspect-ratio:3/2;object-fit:cover;height:auto;border-radius:10px}
.cl.txtonly{background:#fff;border-radius:10px;padding:14px 16px;border-top:4px solid var(--jade)}.cl.txtonly h3{margin-top:0}
.cl h3{margin:10px 0 4px;font-size:17px}.cl p{margin:0;font-size:15px;color:#3b4a45}
.spot{position:relative;margin:46px 0 0;padding-top:6px}
.spot .num{font-family:Outfit,sans-serif;font-size:54px;font-weight:700;color:var(--red);line-height:1;opacity:.9}
.spot h3{font-size:27px;margin:4px 0 2px}.spot .where{margin:0 0 14px;color:var(--mute);font-size:14px;text-transform:uppercase;letter-spacing:.05em}
figure.big{margin:0 calc(50% - min(48vw,520px)) 16px}figure.big img{border-radius:14px;aspect-ratio:16/9;width:100%;height:auto;object-fit:cover;max-height:560px}
figure.big figcaption{text-align:center}
.chips{list-style:none;padding:0;margin:0 0 14px;display:flex;flex-wrap:wrap;gap:8px}
.chips li{background:var(--mint);border-radius:10px;padding:6px 12px;font-size:14px}.chips span{display:block;font-size:11px;text-transform:uppercase;letter-spacing:.05em;color:var(--jade);font-weight:600}
.tip{background:var(--pink);border-left:4px solid var(--red);padding:10px 14px;border-radius:0 10px 10px 0}
.route{list-style:none;padding:0;margin:20px 0;border-left:3px solid var(--jade)}
.route li{position:relative;padding:0 0 18px 24px}.route li::before{content:"";position:absolute;left:-9px;top:4px;width:15px;height:15px;border-radius:50%;background:#fff;border:3px solid var(--jade)}
.route em{color:var(--red);font-style:normal;font-size:14px;margin-left:6px}.route p{margin:2px 0 0}
.disc{font-size:13px;color:var(--mute)}
@media(max-width:600px){.cta{grid-template-columns:1fr}.cta img{max-width:120px}nav.menu{display:none}}
"""

L = {
 "fr": dict(home="/", lang="fr", other="/en/", other_label="EN", menu=[("Régions","/#regions"),("Payer","/payer-en-chine/"),("Internet","/internet-chine-esim-vpn/"),("Visa","/visa-chine/"),("Trains","/train-chine/"),("Itinéraire","/itineraire-chine-2-semaines/")],
   maj="Mis à jour en "+MAJ_FR, toc="Sommaire", faq="Questions fréquentes", related="À lire aussi", photo="Photo",
   foot='Chine mode d\'emploi, guide indépendant écrit par un ancien étudiant à Shanghai. Site non officiel, sans lien avec les autorités chinoises. Certains liens sont affiliés : si tu réserves ou achètes via ces liens, le site touche une petite commission, sans surcoût pour toi. <a href="/a-propos/">À propos et mentions légales</a> · <a href="/a-propos/#confidentialite">Cookies et confidentialité</a>',
   cta_t="Le guide complet en PDF", cta_p="49 pages illustrées : paiement, internet, 11 régions, 6 itinéraires, décodeur de menu et cartes en chinois à montrer.", cta_b="Voir le guide · 19 €",
   trip_train="Réserver un train sur Trip.com", trip_hotel="Trouver un hôtel sur Trip.com", trip_home="Ouvrir Trip.com", tripbase="https://fr.trip.com"),
 "en": dict(home="/en/", lang="en", other="/", other_label="FR", menu=[("Pay","/en/pay-in-china/"),("Internet","/en/internet-china-esim-vpn/"),("Visa","/en/china-visa-free/"),("Trains","/en/china-train/"),("Itinerary","/en/china-itinerary-2-weeks/")],
   maj="Updated "+MAJ_EN, toc="Contents", faq="FAQ", related="Read next", photo="Photo",
   foot='China How-To is an independent guide written by a former student in Shanghai. Not an official site, no link to Chinese authorities. Some links are affiliate links: if you book through them, the site earns a small commission at no extra cost to you. <a href="/en/about/">About</a> · <a href="/en/about/#privacy">Privacy</a>',
   cta_t=None, trip_train="Book a train on Trip.com", trip_hotel="Find a hotel on Trip.com", trip_home="Open Trip.com", tripbase="https://www.trip.com"),
}

def esc(s): return html.escape(s, quote=True)

if os.path.exists("photos.json"):
    with open("photos.json", encoding="utf-8") as _f:
        for _k, _v in json.load(_f).items():
            PHOTOS.setdefault(_k, tuple(_v))

def has(img): return bool(img) and img in PHOTOS and os.path.exists(f"img/{img}.webp")

def region_body(a):
    o = ['<div class="brief">' + "".join(f'<div><span>{esc(k)}</span><strong>{esc(v)}</strong></div>' for k, v in a["brief"]) + '</div>']
    o.append('<h2 id="classiques">Les classiques, en bref</h2><div class="classics">')
    for name, img, txt in a["classics"]:
        if has(img):
            o.append(f'<div class="cl"><img src="/img/{img}.webp" alt="{esc(name)}" loading="lazy" width="600" height="400"><h3>{esc(name)}</h3><p>{esc(txt)}</p></div>')
        else:
            o.append(f'<div class="cl txtonly"><h3>{esc(name)}</h3><p>{esc(txt)}</p></div>')
    o.append('</div><h2 id="differents">Les endroits qui changent</h2>')
    for i, sp in enumerate(a["spots"], 1):
        fig = f'<figure class="big"><img src="/img/{sp["img"]}.webp" alt="{esc(sp["cap"])}" loading="lazy" width="1200" height="675"><figcaption>{esc(sp["cap"])}</figcaption></figure>' if has(sp.get("img")) else ""
        chips = "".join(f'<li><span>{esc(k)}</span>{esc(v)}</li>' for k, v in sp["tags"])
        paras = "".join(f"<p>{esc(t)}</p>" for t in sp["text"])
        tip = f'<p class="tip"><strong>Bon à savoir :</strong> {esc(sp["tip"])}</p>' if sp.get("tip") else ""
        o.append(f'<article class="spot"><div class="num">{i:02d}</div><h3>{esc(sp["name"])}</h3><p class="where">{esc(sp["where"])}</p>{fig}<ul class="chips">{chips}</ul>{paras}{tip}</article>')
    o.append('<h2 id="itineraire">Itinéraire conseillé</h2><ol class="route">')
    for step, days, txt in a["route"]:
        o.append(f'<li><strong>{esc(step)}</strong> <em>{esc(days)}</em><p>{esc(txt)}</p></li>')
    o.append('</ol>[[TRIP_TRAIN]]')
    return "".join(o)

def credit(img, lang):
    p = PHOTOS[img]
    by = "par" if lang == "fr" else "by"
    return f'{esc(p[0])} · <a href="{p[4]}" rel="nofollow">{esc(p[1])}</a>, {by} {esc(p[2])}, {p[3]}'

def trip(kind, lang):
    t = L[lang]; base = t["tripbase"]
    url = {"train": f"{base}/trains/china/?{AFF}", "hotel": f"{base}/hotels/?{AFF}", "home": f"{base}/?{AFF}"}[kind]
    lab = t["trip_"+kind]
    return f'<a class="btn alt" href="{url}" rel="sponsored nofollow" target="_blank">{lab}</a>'

def guide_cta(lang):
    t = L[lang]
    if not SHOW_GUIDE or not t["cta_t"]:
        return ""
    return f'''<aside class="cta"><img src="/img/cover-guide.webp" alt="Couverture du guide Chine mode d'emploi" width="110" height="155" loading="lazy">
<div><h3>{t["cta_t"]}</h3><p>{t["cta_p"]}</p><a class="btn" href="{GUIDE}" target="_blank">{t["cta_b"]}</a></div></aside>'''

HOLAFLY = "https://holafly.sjv.io/c/8543606/3856277/24764"

def expand(body, lang):
    body = body.replace("[[GUIDE]]", guide_cta(lang))
    lab = "Voir les eSIM Holafly pour la Chine" if lang == "fr" else "See Holafly eSIMs for China"
    body = body.replace("[[HOLAFLY]]", f'<div class="aff"><a class="btn alt" href="{HOLAFLY}" rel="sponsored nofollow" target="_blank">{lab}</a></div>')
    for k in ("train", "hotel", "home"):
        body = body.replace(f"[[TRIP_{k.upper()}]]", f'<div class="aff">{trip(k, lang)}</div>')
    import re
    def fig(m):
        img, cap = m.group(1), m.group(2)
        return f'<figure><img src="/img/{img}.webp" alt="{esc(cap)}" loading="lazy" width="1200" height="675"><figcaption>{esc(cap)}</figcaption></figure>'
    body = re.sub(r"\[\[IMG (\w+)\|([^\]]+)\]\]", fig, body)
    return body

def head(lang, title, desc, path, img, alt_path=None, schema=None):
    t = L[lang]
    alts = ""
    if alt_path:
        fr, en = (path, alt_path) if lang == "fr" else (alt_path, path)
        alts = f'<link rel="alternate" hreflang="fr" href="{DOMAIN}{fr}"><link rel="alternate" hreflang="en" href="{DOMAIN}{en}"><link rel="alternate" hreflang="x-default" href="{DOMAIN}{fr}">'
    sch = "".join(f'<script type="application/ld+json">{json.dumps(s, ensure_ascii=False)}</script>' for s in (schema or []))
    menu = "".join(f'<a href="{u}">{n}</a>' for n, u in t["menu"])
    other = alt_path or t["other"]
    logo = "Chine mode d'emploi" if lang == "fr" else "China How-To"
    return f'''<!DOCTYPE html>
<html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title><meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{DOMAIN}{path}">{alts}
<meta property="og:type" content="article"><meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:image" content="{DOMAIN}/img/{img}.webp"><meta property="og:url" content="{DOMAIN}{path}"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600&family=Outfit:wght@600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/style.css">{sch}
<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-1106922570547405" crossorigin="anonymous"></script>
<script data-goatcounter="https://copo2.goatcounter.com/count" async src="//gc.zgo.at/count.js"></script></head><body>
<header class="top"><div class="wrap wide"><a class="logo" href="{t["home"]}"><span>游</span>{logo}</a><nav class="menu">{menu}</nav><a class="lang" href="{other}" hreflang="{"en" if lang=="fr" else "fr"}">{t["other_label"]}</a></div></header>
'''

def foot(lang):
    return f'<footer><div class="wrap wide"><p>{L[lang]["foot"]}</p><p>© {datetime.date.today().year}</p></div></footer></body></html>\n'

def credits_block(s):
    lang = "en" if '<html lang="en"' in s else "fr"
    imgs = []
    for m in re.findall(r'/img/(\w+)\.webp', s):
        if m in PHOTOS and m not in imgs:
            imgs.append(m)
    if not imgs:
        return s
    t = "Crédits photos" if lang == "fr" else "Photo credits"
    lis = "".join(f"<li>{credit(i, lang)}</li>" for i in imgs)
    return s.replace("<footer>", f'<section class="credits"><div class="wrap wide"><h2>{t}</h2><ul>{lis}</ul></div></section><footer>', 1)

def write(path, s):
    s = credits_block(s)
    out = path.strip("/")
    d = os.path.join(out) if out else "."
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, "index.html"), "w", encoding="utf-8") as f:
        f.write(s)

def article_page(a, lang, all_arts, pair):
    t = L[lang]
    path = a["path"]
    crumbs = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Accueil" if lang == "fr" else "Home", "item": DOMAIN + t["home"]},
        {"@type": "ListItem", "position": 2, "name": a["short"], "item": DOMAIN + path}]}
    art = {"@context": "https://schema.org", "@type": "Article", "headline": a["h1"], "description": a["desc"], "image": f"{DOMAIN}/img/{a['img']}.webp",
           "dateModified": TODAY, "datePublished": "2026-12-29", "inLanguage": lang,
           "author": {"@type": "Person", "name": "Chine mode d'emploi", "description": "Ancien étudiant à Shanghai" if lang == "fr" else "Former student in Shanghai"},
           "publisher": {"@type": "Organization", "name": "Chine mode d'emploi", "url": DOMAIN}}
    schema = [art, crumbs]
    if a.get("faq"):
        schema.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": r}} for q, r in a["faq"]]})
    if a.get("spots"):
        a = dict(a, body=region_body(a))
    h2s = re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', a["body"])
    toc = ""
    if len(h2s) >= 3:
        toc = f'<nav class="toc"><strong>{t["toc"]}</strong><ol>' + "".join(f'<li><a href="#{i}">{h}</a></li>' for i, h in h2s) + "</ol></nav>"
    faq = ""
    if a.get("faq"):
        faq = f'<h2 id="faq">{t["faq"]}</h2><div class="faq">' + "".join(f"<details><summary>{esc(q)}</summary><p>{esc(r)}</p></details>" for q, r in a["faq"]) + "</div>"
    rel = [x for x in all_arts if x["path"] in a.get("related", [])]
    relh = ""
    if rel:
        relh = f'<div class="related"><h2>{t["related"]}</h2><div class="grid">' + "".join(card(x) for x in rel) + "</div></div>"
    body = expand(a["body"], lang)
    s = head(lang, a["title"], a["desc"], path, a["img"], pair, schema)
    s += f'''<div class="hero"><img src="/img/{a["img"]}.webp" alt="{esc(PHOTOS[a["img"]][0])}" width="1200" height="675">
<div class="txt"><div class="wrap"><h1>{esc(a["h1"])}</h1></div></div></div>
<main class="wrap"><p class="meta">{t["maj"]}</p><p class="lead">{a["lead"]}</p>{toc}{body}{faq}{guide_cta(lang)}{relh}</main>'''
    s += foot(lang)
    write(path, s)

def card(a):
    return f'<a class="card" href="{a["path"]}"><img src="/img/{a["img"]}.webp" alt="{esc(PHOTOS[a["img"]][0])}" loading="lazy" width="1200" height="750"><div><h3>{esc(a["short"])}</h3><p>{esc(a["desc"][:120])}…</p></div></a>'

def home(lang, arts):
    t = L[lang]
    if lang == "fr":
        title = "Chine mode d'emploi : préparer son voyage en Chine (2027)"
        desc = "Payer avec Alipay, internet sans VPN, visa, trains, hôtels, budget et itinéraires : tout pour préparer un premier voyage en Chine, par un ancien étudiant à Shanghai."
        h1, sub = "Voyager en Chine sans se perdre", "Payer, se connecter, réserver un train, trouver un hôtel : le mode d'emploi pratique, par un ancien étudiant à Shanghai."
        sec1, sec2 = "Les indispensables avant de partir", "Organiser ton voyage"
        intro = "<p class=\"lead\">La Chine est devenue très simple à visiter… à condition d'avoir préparé trois choses avant de partir : <strong>un moyen de payer</strong>, <strong>internet</strong> et <strong>les bonnes applis</strong>. Commence par là.</p>"
    else:
        title = "China How-To: plan your trip to China (2027)"
        desc = "Pay with Alipay, stay online, visa-free entry, trains, hotels and itineraries: a practical guide to your first trip to China, by a former student in Shanghai."
        h1, sub = "Travel China without the hassle", "Paying, staying online, booking trains, finding hotels: the practical how-to, by a former student in Shanghai."
        sec1, sec2 = "Sort these out before you go", "Plan your trip"
        intro = "<p class=\"lead\">China is now easy to visit, as long as you sort out three things before you fly: <strong>a way to pay</strong>, <strong>internet access</strong> and <strong>the right apps</strong>. Start here.</p>"
    ess = [a for a in arts if a.get("group") == 1]
    org = [a for a in arts if a.get("group") == 2]
    reg = [a for a in arts if a.get("group") == 3]
    sec3 = "Par région : des endroits qui changent" if lang == "fr" else "By region"
    sec3p = "Pour chaque grande région, les classiques en deux lignes, puis les villages, montagnes et villes que peu de voyageurs connaissent." if lang == "fr" else ""
    slides = "".join(f'<div class="slide" style="animation-delay:{i*5-1}s"><img src="/img/{im}.webp" alt="{esc(PHOTOS[im][0])}" width="1200" height="675"{"" if i==0 else " loading=\"lazy\""}><span>{esc(PHOTOS[im][0])}</span></div>' for i, im in enumerate(SLIDES))
    regh = f'<h2 id="regions">{sec3}</h2><p>{sec3p}</p><div class="grid">{"".join(card(a) for a in reg)}</div>' if reg else ""
    pair = "/en/" if lang == "fr" else "/"
    site = {"@context": "https://schema.org", "@type": "WebSite", "name": "Chine mode d'emploi", "url": DOMAIN + t["home"], "inLanguage": lang}
    s = head(lang, title, desc, t["home"], "zhaoxing", pair, [site])
    s += f'''<div class="hero slides">{slides}
<div class="txt"><div class="wrap wide"><h1>{h1}</h1><p>{sub}</p></div></div></div>
<main class="wrap wide">{intro}<h2>{sec1}</h2><div class="grid">{"".join(card(a) for a in ess)}</div>{regh}<h2>{sec2}</h2><div class="grid">{"".join(card(a) for a in org)}</div>
<div class="wrap" style="padding:0">{guide_cta(lang)}</div></main>'''
    s += foot(lang)
    write(t["home"], s)

def about(lang):
    if lang == "fr":
        path, title = "/a-propos/", "À propos et mentions légales | Chine mode d'emploi"
        body = f"""<h1>À propos</h1>
<p>Chine mode d'emploi est un site indépendant écrit par un ancien étudiant à Shanghai, qui a profité de ses années en Chine pour voyager dans une grande partie du pays. Le but : rassembler au même endroit ce qu'il faut régler avant de partir, en français, sans jargon.</p>
<h2>Site non officiel</h2><p>Ce site n'a aucun lien avec le gouvernement chinois, ses ambassades ou ses centres de visa. Les règles d'entrée et les conditions des applis changent régulièrement : vérifie toujours auprès des sources officielles (ambassade de Chine, <a href="https://www.diplomatie.gouv.fr/fr/conseils-aux-voyageurs/conseils-par-pays-destination/chine/">Conseils aux voyageurs</a>) avant de partir.</p>
<h2>Comment le site est financé</h2><p>Certains liens, notamment vers Trip.com et Holafly, sont des liens affiliés : si tu réserves via ces liens, le site touche une commission, sans surcoût pour toi. Ça ne change pas les recommandations.</p>
<h2>Photos</h2><p>Les photos proviennent de Wikimedia Commons, sous licences Creative Commons. L'auteur et la licence sont indiqués en bas de chaque page.</p>
<h2>Mentions légales</h2><p>Éditeur : particulier, publication non professionnelle. Contact via la page du guide sur Gumroad.<br>Hébergement : GitHub Inc., 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, États-Unis.<br></p>
<h2 id="confidentialite">Cookies et publicité</h2><p>Ce site affiche des publicités fournies par Google AdSense. Google et ses partenaires peuvent utiliser des cookies pour diffuser des annonces en fonction de tes visites sur ce site et sur d'autres sites. Lors de ta première visite, une bannière te permet d'accepter ou de refuser ces cookies ; tu peux changer d'avis à tout moment via le lien « Paramètres de confidentialité » proposé par la bannière. Pour en savoir plus ou désactiver la publicité personnalisée : <a href="https://policies.google.com/technologies/ads?hl=fr">règles de Google sur la publicité</a> et <a href="https://adssettings.google.com">paramètres des annonces Google</a>.</p><p>Le site ne collecte lui-même aucune donnée personnelle : pas de compte, pas de formulaire. Il compte les visites de façon anonyme avec <a href="https://www.goatcounter.com">GoatCounter</a>, sans cookie ni suivi d'une visite à l'autre.</p>"""
        img = "bund"
    else:
        path, title = "/en/about/", "About | China How-To"
        body = f"""<h1>About</h1>
<p>China How-To is an independent site written by a former student in Shanghai who travelled across much of the country. The goal: one place with everything you need to sort out before your trip, in plain English.</p>
<h2>Not an official site</h2><p>This site has no link to the Chinese government, its embassies or visa centres. Entry rules and app conditions change often: always check official sources before you travel.</p>
<h2>How the site is funded</h2><p>Some links, including to Trip.com and Holafly, are affiliate links: if you book through them, the site earns a commission at no extra cost to you. It does not change the recommendations.</p>
<h2>Photos</h2><p>Photos come from Wikimedia Commons under Creative Commons licences. Author and licence are listed at the bottom of each page.</p>
<p>Hosting: GitHub Inc., 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, USA. </p>
<h2 id="privacy">Cookies and advertising</h2><p>This site shows ads served by Google AdSense. Google and its partners may use cookies to serve ads based on your visits to this and other sites. On your first visit, a banner lets you accept or refuse these cookies. Learn more or opt out of personalised ads: <a href="https://policies.google.com/technologies/ads">Google advertising policies</a> and <a href="https://adssettings.google.com">Google ad settings</a>. The site itself collects no personal data; visits are counted anonymously with <a href="https://www.goatcounter.com">GoatCounter</a>, without cookies.</p>"""
        img = "bund"
    s = head(lang, title, title, path, img) + f'<main class="wrap" style="padding-top:20px">{body}</main>' + foot(lang)
    write(path, s)

def main():
    with open("ads.txt", "w", encoding="utf-8") as f:
        f.write("google.com, pub-1106922570547405, DIRECT, f08c47fec0942fa0\n")
    with open("style.css", "w", encoding="utf-8") as f:
        f.write(CSS.strip())
    with open("favicon.svg", "w", encoding="utf-8") as f:
        f.write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#d7263d"/><text x="32" y="45" font-size="38" text-anchor="middle" fill="#fff" font-family="sans-serif">游</text></svg>')
    pairs = {}
    for a in FR:
        if a.get("en"): pairs[a["path"]] = a["en"]; pairs[a["en"]] = a["path"]
    for a in FR: article_page(a, "fr", FR + REG, pairs.get(a["path"]))
    for a in REG: article_page(a, "fr", FR + REG, None)
    for a in EN: article_page(a, "en", EN, pairs.get(a["path"]))
    home("fr", FR + REG); home("en", EN); about("fr"); about("en")
    urls = ["/", "/en/", "/a-propos/", "/en/about/"] + [a["path"] for a in FR + REG + EN]
    with open("sitemap.xml", "w", encoding="utf-8") as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"<url><loc>{DOMAIN}{u}</loc><lastmod>{TODAY}</lastmod></url>\n" for u in urls) + "</urlset>\n")
    with open("robots.txt", "w") as f:
        f.write(f"User-agent: *\nAllow: /\n\nSitemap: {DOMAIN}/sitemap.xml\n")
    s = head("fr", "Page introuvable | Chine mode d'emploi", "Page introuvable", "/404.html", "bund") + '<main class="wrap" style="padding:40px 20px"><h1>Page introuvable</h1><p><a href="/">Retour à l\'accueil</a> · <a href="/en/">English</a></p></main>' + foot("fr")
    with open("404.html", "w", encoding="utf-8") as f: f.write(s)
    open(".nojekyll", "w").close()
    print(len(urls), "pages")

if __name__ == "__main__":
    main()
