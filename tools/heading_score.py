"""Score H1/H2 of core treatment pages (now and with the H2 drafts) and of competitor pages with one rubric. Reads only. Usage: python3 tools/heading_score.py"""
import html, json, pathlib, re
R = pathlib.Path(__file__).resolve().parent.parent
PAGES = ["dental-implants", "all-on-4", "all-on-6", "full-mouth-dental-implants", "zirconium-crowns", "hollywood-smile", "e-max", "zirconia-crown-packages"]
LANGS = ["en", "de", "pl", "ro", "ru"]
KW = r"implant|имплант|all.?on.?[46]|zir[ck]on|cyrkon|циркон|crown|korony|koron|coroane|hollywood|голливуд|smile makeover|e-?max"
PLACE = r"(?:antaly|turk|türk|turc|анталь|турц)"
T = {"price": r"cost|price|how much|kost|preis|cen[aęy]|koszt|pre[țt]|цен|стоим|сто[ия]т|w cenie|enthalten|included?\b",
     "process": r"process|procedure|step|how .*(done|made|work)|nights|visit|trip|ablauf|läuft|schritt|durchgef|hergestellt|eingesetzt|nächt|reisen|besuch|przebi|procedur|etap|krok|wykonuje|robione|wizyt|nocy|pas cu pas|cum se (ob|pun|face)|decurge|nop[țt]i|vizit|как (проход|став)|процесс|визит|ноч",
     "who": r"suitab|suit |candidate|qualif|right for you|need|who |which|types|differen|\bvs\b|geeignet|kann jeder|wählen|passt|unterschied|arten|brauchen sie|option|dla kogo|każdy|różnic|rodzaj|którą|potrzebuj|czy all|pentru cine|candida|oricine|diferen|tipuri|variant|nevoie|potrive|кому|все ли|отлич|вариант|нужно",
     "risk": r"safe|risk|last|guarant|warrant|disadvant|recovery|complication|honest list|success|risik|sicher|halten|hält|garantie|nachsorge|bezpiecz|ryzyk|wytrzym|utrzym|gwaran|wady|sigur|risc|rezist|menți|durea|garan|recuper|безопас|риск|гарант|осложн"}
GEN = r"^(contact|kontakt|how can we|wie können wir|jak możemy|cu ce vă|чем мы|как мы|godziny|вы можете|но разве|ale czy|dar design|o altă|on this page|spis treści|related|verwandte|podobne|articole conexe|unternehmen|besuchen|companie|vizitați|behandlungen$|tratamente$|video$|install|your next chapter|bereit für|sunteți gata|get your|other treatments)"
clean = lambda s: re.sub(r"\s+", " ", html.unescape(re.sub("<[^>]+>", " ", s))).strip()
has = lambda r, s: bool(re.search(r, s, re.I))
def h1s(h):
    double = has(r"\(all on|\(hollyw|\(голли|\(zâmb|\(2026|im ausland|za granicą|comprehensive|akdeniz|\|", h) or has(PLACE + r".*,.*(" + PLACE + ")", re.sub(r"(?i)antaly\w*,? ?(w )?(turkey|türkei|turcia|turcji)|анталь\w*,? турц\w*", "X", h)) and h.count(",") > 0
    return 40 * has(KW, h) + 20 * has(PLACE, h) + 15 * has(T["price"], h) + (5 if double else 15) + 10 * (len(h) <= 65)
def h2s(hs):
    n = len(hs); bad = sum(has(GEN, x) for x in hs)
    return sum(20 * any(has(r, x) for x in hs) for r in T.values()) + max(0, 20 - 5 * bad - 10 * (n > 20) - 5 * (n < 6))
def page(l, f):
    t = re.sub(r"<!--.*?-->", "", (R / "site" / ("" if l == "en" else l) / f"{f}.html").read_text("utf-8"), flags=re.S)
    ti = clean(re.search("<title>(.*?)</title>", t, re.S)[1]); t = t.split("<footer")[0]
    g = lambda n: [clean(x) for x in re.findall(rf"<h{n}[^>]*>(.*?)</h{n}>", t, re.S)]
    return ti, g(1)[0], g(2)
if __name__ == "__main__":
    mean = lambda v: round(sum(v) / len(v)) if v else None
    for l in LANGS:
        a, b, c = [], [], []
        for f in PAGES:
            ti, h, hs = page(l, f); d = R / f"seo-content/drafts/h2-bolumleri/{l}-{f}.txt"
            new = hs + (re.findall(r"(?m)^## (.*)", d.read_text("utf-8")) if d.exists() else [])
            a.append(h1s(h)); b.append(h2s(hs)); c.append(h2s(new))
            print(f"  {l} {f}: H1 {a[-1]} H2 {b[-1]}" + (f" -> {c[-1]}" if d.exists() else ""), [k for k, r in T.items() if not any(has(r, x) for x in hs)])
        print(f"== {l} H1 {mean(a)} H2 {mean(b)} -> {mean(c)}")
    p = R / "seo-content/competitor_headings_2026-12.json"
    for l in LANGS:
        rows = [r for r in json.loads(p.read_text("utf-8")) if r[0] == l and r[1] in ("implant", "allon4", "crown", "full") and r[3] == "200" and r[5]]
        for r in rows: print("  rakip", l, r[2][8:70], h1s(r[5][0]), h2s(r[6]), [k for k, x in T.items() if not any(has(x, y) for y in r[6])])
        print("== rakip", l, len(rows), "H1", mean([h1s(r[5][0]) for r in rows]), "H2", mean([h2s(r[6]) for r in rows]))
