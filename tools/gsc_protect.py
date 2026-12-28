"""Protect pages that already rank in Google (GSC): restore their original title / meta description /
H1 / content-H2 texts from the first mirror commit, keeping later additions (price, FAQ sections).
Rules: title+description restored unless the original was the site-wide generic English text;
H1 + content H2 restored unless the original was in the wrong language (listed in WRONG_LANG).
Usage: python3 tools/gsc_protect.py [--dry] [--check] [--csv Pages.csv [--min-clicks N] [--min-imp N] [--en-only]]
"""
import re, sys, html, difflib, subprocess, pathlib, csv
ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
ORIG = "58b48b2"  # first 1:1 mirror of the live site
GENERIC_TITLE = "Best Dental Clinic in Turkey, Dentist in Antalya, Akdeniz Dental"
GENERIC_DESC = "Looking for quality dental care in Antalya?"
WRONG_LANG = set()  # pl/what-are-screwless… now keeps its original German content (see tools/page_lang.py)
FOOTER = {"COMPANY", "About Us", "Opening Hours", "FIRMA", "O nas", "Godziny otwarcia", "UNTERNEHMEN", "Über uns",
          "Öffnungszeiten", "COMPANIE", "Despre noi", "Orele de muncă", "КОМПАНИЯ", "О нас", "Часы работы",
          "Service Details", "Szczegóły dotyczące usług", "Dienstleistungsdetails", "Detalii serviciu", "Детали услуги",
          "How Can We Assist You ?", "How Can We Assist You?", "Jak możemy Ci pomóc ?", "Jak możemy Ci pomóc?",
          "Wie können wir Ihnen weiterhelfen?", "Cum vă putem ajuta?", "Чем мы можем помочь?"}
# original headings in the wrong language copied from another page, or with an academic title the doctor does not hold (checked by hand): keep the new localized heading
WRONG_LANG_HEADINGS = {("de/services", "Лечение"), ("ro/all-on-4", "All-on-4 Zahnimplantate im Ausland, Türkei, Antalya"),
                       ("pl/all-on-4", "Зубные имплантаты All-on-4"),
                       ("de/zirconium-crowns", "Smile-Design in Antalya"), ("ro/services", "Akdeniz Dental Behandlungen"),
                       ("pl/ayse-boharali", "Dr n. med. Ayşe")}  # prefix match
def wrong_lang(rel, text): return (rel.startswith(LANG_PREFIX) and text == "BLOGS") or any(r == rel and text.startswith(x) for r, x in WRONG_LANG_HEADINGS)
LANG_PREFIX = ("de/", "pl/", "ro/", "ru/")
# checked by hand: same section, wording and following paragraph both rewritten
MANUAL_PAIRS = {("dental-implants", "Dental implant types"): "What Types of Dental Implants Are There?"}
KEEP_NEW_H2 = {"Real Patient Stories from Antalya", "Prawdziwe historie pacjentów z Antalyi", "Uśmiechy naszych pacjentów"}
# GSC top pages (3 months to 09.12.2026), from the user's GSC screenshot; extend with --csv
PROTECT = ["b1-tooth-shade", "pl/b1-tooth-shade", "ro/b1-tooth-shade", "veneers-vs-crowns", "inlay-onlay-vs-crown",
           "de/b1-tooth-shade", "index", "pl/index", "pl/what-are-screwless-dental-implants-screw-implant-or-bonding",
           "pl/how-long-after-dental-implants-can-i-eat-normally"]

def orig(rel):
    try: return subprocess.check_output(["git", "-C", str(ROOT), "show", f"{ORIG}:site/{rel}.html"], stderr=subprocess.DEVNULL).decode()
    except subprocess.CalledProcessError: return None

txt = lambda s: re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", s))).strip()
def in_comment(h, pos): return h.rfind("<!--", 0, pos) > h.rfind("-->", 0, pos)
def h2s(h): return [m for m in re.finditer(r"(<h2\b[^>]*>)(.*?)(</h2>)", h, re.S) if not in_comment(h, m.start()) and txt(m.group(2)) not in FOOTER and not txt(m.group(2)).startswith("+")]
def title(h): m = re.search(r"<title>(.*?)</title>", h, re.S); return m.group(1) if m else None
def desc(h): m = re.search(r'<meta name="description" content="([^"]*)"', h); return m.group(1) if m else None
def h1(h): m = re.search(r"(<h1\b[^>]*>)(.*?)(</h1>)", h, re.S); return m

def protect(rel, dry):
    o, f = orig(rel), SITE / f"{rel}.html"
    if o is None or not f.exists(): return [f"{rel}: skipped (no original or current file)"]
    t = f.read_text("utf-8"); log = []
    ot, ct = title(o), title(t)
    en = not rel.startswith(LANG_PREFIX)  # non-EN: old titles/descriptions were generic English, keep new localized ones
    if en and ot and ct and ot != ct and ot != GENERIC_TITLE:
        t = t.replace(ct, ot); log.append(f"title: {ct!r} -> {ot!r}")
    od, cd = desc(o), desc(t)
    if en and od and cd and od != cd and not od.startswith(GENERIC_DESC):
        t = t.replace(cd, od); log.append("description restored")
    if en and ot and ot != GENERIC_TITLE:  # social titles follow the original page title
        for k in ("og:title", "twitter:title"):
            om_ = re.search(r'(?:property|name)="' + k + r'"\s+content="([^"]*)"', o)
            cm_ = re.search(r'((?:property|name)="' + k + r'"\s+content=")([^"]*)"', t)
            if om_ and cm_ and om_.group(1) != cm_.group(2):
                t = t[:cm_.start(2)] + om_.group(1) + t[cm_.end(2):]; log.append(f"{k} restored")
    if rel not in WRONG_LANG:
        om, cm = h1(o), h1(t)
        if om and cm and txt(om.group(2)) != txt(cm.group(2)) and not wrong_lang(rel, txt(om.group(2))):
            new_inner = om.group(2).strip()
            t = t[:cm.start(2)] + new_inner + t[cm.end(2):]
            log.append(f"h1: {txt(cm.group(2))!r} -> {txt(new_inner)!r}")
        oh, ch = h2s(o), h2s(t)
        a, b = [txt(m.group(2)) for m in oh], [txt(m.group(2)) for m in ch]
        # pair a changed heading with the original heading whose following paragraph is the same text
        # (reliable even when headings were reordered or reworded); unpaired headings are left as they are
        ctx = lambda h, m: txt(h[m.end():m.end() + 1500])[:80].lower()
        oc, cc = [ctx(o, m) for m in oh], [ctx(t, m) for m in ch]
        gone = [i for i, x in enumerate(a) if x not in b and len(x) <= 120]
        added = [j for j, x in enumerate(b) if x not in a and x not in KEEP_NEW_H2]
        pairs, ui, uj = [], set(), set()
        cand = sorted(((difflib.SequenceMatcher(None, oc[i], cc[j]).ratio(), i, j) for i in gone for j in added), reverse=True)
        for r, i, j in cand:
            if r >= 0.85 and len(oc[i]) >= 30 and i not in ui and j not in uj: pairs.append((i, j)); ui.add(i); uj.add(j)
        # second pass: same slot between unchanged headings (block replaced 1:1 in the same order)
        for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
            if op == "replace" and i2 - i1 == j2 - j1:
                for i, j in zip(range(i1, i2), range(j1, j2)):
                    if i in gone and j in added and i not in ui and j not in uj:
                        pairs.append((i, j)); ui.add(i); uj.add(j); log.append(f"(slot-paired) {a[i]!r}")
        for i in gone:
            j = b.index(MANUAL_PAIRS[(rel, a[i])]) if (rel, a[i]) in MANUAL_PAIRS and MANUAL_PAIRS[(rel, a[i])] in b else None
            if i not in ui and j is not None and j not in uj: pairs.append((i, j)); ui.add(i); uj.add(j)
        for i in gone:
            if i not in ui: log.append(f"h2 NOT PAIRED (original kept out): {a[i]!r}")
        for i, j in sorted(pairs, key=lambda p: -p[1]):
            if b[j] in KEEP_NEW_H2: continue
            if wrong_lang(rel, a[i]): log.append(f"h2 kept (original in wrong language): {a[i]!r}"); continue
            new = oh[i].group(2).strip().replace("Tooh ", "Tooth ")
            m = ch[j]; t = t[:m.start(2)] + new + t[m.end(2):]
            log.append(f"h2: {b[j]!r} -> {txt(new)!r}")
    if log and not dry: f.write_text(t, "utf-8")
    return [f"{rel}: " + (x) for x in (log or ["unchanged / already protected"])]

LANGS = ("de/", "pl/", "ro/", "ru/")
def norm(u):
    r = re.sub(r"^https?://[^/]+/?", "", u).split("?")[0].split("#")[0].strip("/")
    r = r.removesuffix(".html")
    return r or "index"

def pages_from_csv(p, min_clicks=5, min_imp=500, en_only=False):
    out = []
    for row in csv.reader(open(p, encoding="utf-8-sig")):
        if not row or not row[0].startswith("http"): continue
        clicks = int(re.sub(r"\D", "", row[1]) or 0); imp = int(re.sub(r"\D", "", row[2]) or 0) if len(row) > 2 else 0
        if clicks >= min_clicks or imp >= min_imp:
            r = norm(row[0])
            if re.search(r"\.(jpe?g|png|webp|gif|pdf|svg)$", r, re.I): continue
            if r.endswith("/index"): r = r[:-6]  # /pl/index -> pl/index.html
            if r in ("pl", "de", "ro", "ru"): r += "/index"
            if en_only and r.startswith(LANGS): continue
            if r not in out: out.append(r)
    return out

if __name__ == "__main__":
    a = sys.argv[1:]; pages = list(PROTECT)
    opt = lambda k, d: type(d)(a[a.index(k) + 1]) if k in a else d
    if "--csv" in a:
        pages += [p for p in pages_from_csv(a[a.index("--csv") + 1], opt("--min-clicks", 5), opt("--min-imp", 500), "--en-only" in a) if p not in pages]
    lines = [l for rel in pages for l in protect(rel, dry=("--dry" in a or "--check" in a))]
    print("\n".join(lines))
    if "--check" in a: sys.exit(1 if any("->" in l or "restored" in l for l in lines) else 0)
