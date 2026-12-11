"""Protect pages that already rank in Google (GSC): restore their original title / meta description /
H1 / content-H2 texts from the first mirror commit, keeping later additions (price, FAQ sections).
Rules: title+description restored unless the original was the site-wide generic English text;
H1 + content H2 restored unless the original was in the wrong language (listed in WRONG_LANG).
Usage: python3 tools/gsc_protect.py [--dry] [--check] [--csv Pages.csv]   (CSV = GSC export, adds pages)
"""
import re, sys, html, difflib, subprocess, pathlib, csv
ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
ORIG = "58b48b2"  # first 1:1 mirror of the live site
GENERIC_TITLE = "Best Dental Clinic in Turkey, Dentist in Antalya, Akdeniz Dental"
GENERIC_DESC = "Looking for quality dental care in Antalya?"
WRONG_LANG = {"pl/what-are-screwless-dental-implants-screw-implant-or-bonding"}  # orig H1/H2 were German
FOOTER = {"COMPANY", "About Us", "Opening Hours", "FIRMA", "O nas", "Godziny otwarcia", "UNTERNEHMEN", "Über uns",
          "Öffnungszeiten", "COMPANIE", "Despre noi", "Orele de muncă", "КОМПАНИЯ", "О нас", "Часы работы",
          "Service Details", "Szczegóły dotyczące usług", "Dienstleistungsdetails", "Detalii serviciu", "Детали услуги",
          "How Can We Assist You ?", "How Can We Assist You?", "Jak możemy Ci pomóc ?", "Jak możemy Ci pomóc?",
          "Wie können wir Ihnen weiterhelfen?", "Cum vă putem ajuta?", "Чем мы можем помочь?"}
KEEP_NEW_H2 = {"Real Patient Stories from Antalya", "Prawdziwe historie pacjentów z Antalyi", "Uśmiechy naszych pacjentów"}
# GSC top pages (3 months to 09.12.2026), from the user's GSC screenshot; extend with --csv
PROTECT = ["b1-tooth-shade", "pl/b1-tooth-shade", "ro/b1-tooth-shade", "veneers-vs-crowns", "inlay-onlay-vs-crown",
           "de/b1-tooth-shade", "index", "pl/index", "pl/what-are-screwless-dental-implants-screw-implant-or-bonding",
           "pl/how-long-after-dental-implants-can-i-eat-normally"]

def orig(rel):
    try: return subprocess.check_output(["git", "-C", str(ROOT), "show", f"{ORIG}:site/{rel}.html"], stderr=subprocess.DEVNULL).decode()
    except subprocess.CalledProcessError: return None

txt = lambda s: re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", s))).strip()
def h2s(h): return [m for m in re.finditer(r"(<h2\b[^>]*>)(.*?)(</h2>)", h, re.S) if txt(m.group(2)) not in FOOTER and not txt(m.group(2)).startswith("+")]
def title(h): m = re.search(r"<title>(.*?)</title>", h, re.S); return m.group(1) if m else None
def desc(h): m = re.search(r'<meta name="description" content="([^"]*)"', h); return m.group(1) if m else None
def h1(h): m = re.search(r"(<h1\b[^>]*>)(.*?)(</h1>)", h, re.S); return m

def protect(rel, dry):
    o, f = orig(rel), SITE / f"{rel}.html"
    if o is None or not f.exists(): return [f"{rel}: skipped (no original or current file)"]
    t = f.read_text("utf-8"); log = []
    ot, ct = title(o), title(t)
    if ot and ct and ot != ct and ot != GENERIC_TITLE:
        t = t.replace(ct, ot); log.append(f"title: {ct!r} -> {ot!r}")
    od, cd = desc(o), desc(t)
    if od and cd and od != cd and not od.startswith(GENERIC_DESC):
        t = t.replace(cd, od); log.append("description restored")
    if rel not in WRONG_LANG:
        om, cm = h1(o), h1(t)
        if om and cm and txt(om.group(2)) != txt(cm.group(2)):
            new_inner = om.group(2).strip()
            t = t[:cm.start(2)] + new_inner + t[cm.end(2):]
            t = re.sub(r'(property="og:title"\s+content=")' + re.escape(txt(cm.group(2))) + '"', r"\g<1>" + txt(new_inner) + '"', t)
            log.append(f"h1: {txt(cm.group(2))!r} -> {txt(new_inner)!r}")
        oh, ch = h2s(o), h2s(t)
        a, b = [txt(m.group(2)) for m in oh], [txt(m.group(2)) for m in ch]
        # pair each new heading with the most similar removed original heading (order may have changed)
        gone = [i for i, x in enumerate(a) if x not in b and len(x) <= 120]
        added = [j for j, x in enumerate(b) if x not in a and x not in KEEP_NEW_H2]
        cand = sorted(((difflib.SequenceMatcher(None, a[i].lower(), b[j].lower()).ratio(), i, j) for i in gone for j in added), reverse=True)
        pairs, ui, uj = [], set(), set()
        for r, i, j in cand:
            if r >= 0.4 and i not in ui and j not in uj: pairs.append((i, j)); ui.add(i); uj.add(j)
        for i, j in sorted(pairs, key=lambda p: -p[1]):
            if b[j] in KEEP_NEW_H2: continue
            new = oh[i].group(2).strip().replace("Tooh ", "Tooth ")
            m = ch[j]; t = t[:m.start(2)] + new + t[m.end(2):]
            log.append(f"h2: {b[j]!r} -> {txt(new)!r}")
    if log and not dry: f.write_text(t, "utf-8")
    return [f"{rel}: " + (x) for x in (log or ["unchanged / already protected"])]

def pages_from_csv(p):
    out = []
    for row in csv.reader(open(p, encoding="utf-8-sig")):
        if not row or not row[0].startswith("http"): continue
        clicks = int(re.sub(r"\D", "", row[1]) or 0); imp = int(re.sub(r"\D", "", row[2]) or 0) if len(row) > 2 else 0
        if clicks >= 5 or imp >= 500:
            r = re.sub(r"^https?://[^/]+/?", "", row[0]).split("?")[0].split("#")[0].strip("/").removesuffix(".html") or "index"
            out.append(r)
    return out

if __name__ == "__main__":
    a = sys.argv[1:]; pages = list(PROTECT)
    if "--csv" in a: pages += [p for p in pages_from_csv(a[a.index("--csv") + 1]) if p not in pages]
    lines = [l for rel in pages for l in protect(rel, dry=("--dry" in a or "--check" in a))]
    print("\n".join(lines))
    if "--check" in a: sys.exit(1 if any("->" in l or "restored" in l for l in lines) else 0)
