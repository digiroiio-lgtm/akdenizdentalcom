"""Keyword-placement score v2: treatment + country/city + price across title, meta description, H1, H2, body density.
Usage: python3 tools/kw_score_v2.py [--json]"""
import re, pathlib, html, json, sys
SITE = pathlib.Path(__file__).resolve().parent.parent / "site"
PAGES = ["dental-implants", "all-on-4", "all-on-6", "hollywood-smile", "zirconium-crowns", "e-max",
         "teeth-whitening-turkey-antalya", "gum-contouring", "veneers-vs-crowns", "index"]
# stems (regex, lowercase) per lang
COUNTRY = {"en": r"turkey|antalya", "de": r"türkei|antalya", "pl": r"turcj|turcji|antaly", "ro": r"turcia|antalya", "ru": r"турци|анталь|анталь"}
PRICE = {"en": r"price|cost|£|€|\$", "de": r"kosten|preis|£|€", "pl": r"cen[aeyę]|koszt|£|€", "ro": r"pre[țt]|cost|£|€", "ru": r"цен|стоимост|стоит|£|€|\$"}
T = {  # primary treatment term (regex stem)
 "en": {"dental-implants": r"dental implants?", "all-on-4": r"all[- ]on[- ]4", "all-on-6": r"all[- ]on[- ]6", "hollywood-smile": r"hollywood smile",
        "zirconium-crowns": r"zirconi(a|um) crowns?", "e-max": r"e-?max veneers?", "teeth-whitening-turkey-antalya": r"teeth whitening",
        "gum-contouring": r"gum contouring", "veneers-vs-crowns": r"veneers? (vs\.?|or|and) crowns?", "index": r"dental clinic|dentist"},
 "de": {"dental-implants": r"zahnimplantat", "all-on-4": r"all[- ]on[- ]4", "all-on-6": r"all[- ]on[- ]6", "hollywood-smile": r"hollywood[- ]smile",
        "zirconium-crowns": r"zirkonkrone", "e-max": r"e-?max[- ]veneers?", "teeth-whitening-turkey-antalya": r"bleaching|zahnaufhellung",
        "gum-contouring": r"zahnfleisch(korrektur|konturierung)", "veneers-vs-crowns": r"veneers (oder|vs\.?) kronen", "index": r"zahnklinik|zahnarzt"},
 "pl": {"dental-implants": r"implant\w* zęb|implanty", "all-on-4": r"all[- ]on[- ]4", "all-on-6": r"all[- ]on[- ]6", "hollywood-smile": r"hollywood smile|hollywoodzki\w* uśmiech",
        "zirconium-crowns": r"koron\w* cyrkonow", "e-max": r"licówk\w* e-?max", "teeth-whitening-turkey-antalya": r"wybielani\w* zębów",
        "gum-contouring": r"plastyk\w* dziąseł|konturowani\w* dziąseł", "veneers-vs-crowns": r"licówki (czy|a) korony", "index": r"klinik\w* stomatologiczn|dentyst"},
 "ro": {"dental-implants": r"implant\w* dentar", "all-on-4": r"all[- ]on[- ]4", "all-on-6": r"all[- ]on[- ]6", "hollywood-smile": r"hollywood smile|zâmbet\w* hollywood",
        "zirconium-crowns": r"coroan\w* (de )?zirconiu", "e-max": r"fațet\w* (dentare )?e-?max", "teeth-whitening-turkey-antalya": r"albire\w* din",
        "gum-contouring": r"gingivoplasti|contur\w* ging", "veneers-vs-crowns": r"fațete (sau|vs\.?) coroane", "index": r"clinic\w* dentar|stomatolog"},
 "ru": {"dental-implants": r"имплантаци\w* зуб|зубн\w* имплант", "all-on-4": r"all[- ]on[- ]4", "all-on-6": r"all[- ]on[- ]6", "hollywood-smile": r"голливудск\w* улыбк",
        "zirconium-crowns": r"циркониев\w* коронк", "e-max": r"винир\w* e-?max", "teeth-whitening-turkey-antalya": r"отбеливани\w* зуб",
        "gum-contouring": r"гингивопласти|пластик\w* десн", "veneers-vs-crowns": r"винир\w* или коронк", "index": r"стоматологи\w* клиник|стоматолог"},
}
def text(s): return html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", s))).strip()
def has(rx, s): return bool(re.search(rx, s, re.I))
rows = []
for l in ["en", "de", "pl", "ro", "ru"]:
    for p in PAGES:
        f = SITE / (p + ".html" if l == "en" else f"{l}/{p}.html")
        if not f.exists(): continue
        t = f.read_text("utf-8")
        title = text(re.search(r"<title>(.*?)</title>", t, re.S).group(1))
        m = re.search(r'<meta\s+name="description"\s+content="([^"]*)"', t); desc = html.unescape(m.group(1)) if m else ""
        h1 = text(re.search(r"<h1[^>]*>(.*?)</h1>", t, re.S).group(1))
        h2 = [text(x) for x in re.findall(r"<h2[^>]*>(.*?)</h2>", t, re.S)]
        body = re.sub(r"<(script|style|header|footer|nav|aside)\b.*?</\1>", " ", t, flags=re.S | re.I)
        body = re.sub(r"<!--.*?-->", " ", body, flags=re.S)
        m = re.search(r'class="pbmit-tbar-title"', body); body = body[m.start():] if m else body
        bt = text(body).lower(); words = len(bt.split()) or 1
        tr, co, pr = T[l][p], COUNTRY[l], PRICE[l]
        n_tr = len(re.findall(tr, bt, re.I)); dens = 100 * n_tr * len(tr.split()) / words if p != "index" else 0
        dens = 100 * n_tr / words * (2 if " " in T[l][p] else 1)
        n_co = len(re.findall(co, bt, re.I)); n_pr = len(re.findall(pr, bt, re.I))
        price_page = p not in ("veneers-vs-crowns", "index", "gum-contouring")
        s = {}
        s["title"] = 10*has(tr, title) + 8*has(co, title) + (7*has(pr, title) if price_page else 7) + 0  # 25
        s["desc"] = 5*has(tr, desc) + 4*has(co, desc) + (4*has(pr, desc) if price_page else 4) + 2*(110 <= len(desc) <= 165)  # 15
        s["h1"] = 12*has(tr, h1) + 8*has(co, h1)  # 20
        h2tr = sum(has(tr, x) for x in h2); h2co = sum(has(co, x) for x in h2); h2pr = sum(has(pr, x) for x in h2)
        s["h2"] = min(8, 3*h2tr) + min(6, 3*h2co) + (6 if (h2pr or not price_page) else 0)  # 20
        ds = 10 if 0.8 <= dens <= 3 else (6 if 0.4 <= dens < 0.8 or 3 < dens <= 4 else 2)
        s["density"] = ds + min(5, n_co // 2) + (min(5, n_pr) if price_page else 5)  # 20
        total = sum(s.values())
        rows.append(dict(lang=l, page=p, total=total, **s, dens=round(dens, 2), words=words, n_tr=n_tr, n_co=n_co, n_pr=n_pr,
                         title_txt=title, desc_txt=desc, desc_len=len(desc), h1_txt=h1, h2_tr=h2tr, h2_co=h2co, h2_pr=h2pr))
if "--json" in sys.argv: print(json.dumps(rows, ensure_ascii=False, indent=1)); sys.exit()
for l in ["en", "de", "pl", "ro", "ru"]:
    r = [x for x in rows if x["lang"] == l]
    print(f"\n== {l}  avg {sum(x['total'] for x in r)/len(r):.0f}")
    for x in r:
        print(f"{x['page'][:22]:22} {x['total']:3}  T{x['title']:2} D{x['desc']:2} H1{x['h1']:2} H2{x['h2']:2} K{x['density']:2} dens={x['dens']}% w={x['words']} co={x['n_co']} pr={x['n_pr']} dlen={x['desc_len']}")
