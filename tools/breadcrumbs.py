"""Add BreadcrumbList JSON-LD (Home > Treatments/Blog/Team > page) to pages that have none. Only adds an invisible
script block (id="ad-breadcrumb"); visible content is never touched. Idempotent: its own block is rebuilt, pages with
their own BreadcrumbList are skipped. Page names come from the visible breadcrumb, else the H1.
Usage: python3 tools/breadcrumbs.py [--dry]
"""
import re, sys, json, html, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent; sys.path.insert(0, str(ROOT / "tools"))
from page_lang import folder_lang, slug_of, content_lang
SITE = ROOT / "site"; BASE = "https://akdenizdental.com/"
N = {"en": ("Home", "Treatments", "Blog", "Our Team"), "de": ("Startseite", "Behandlungen", "Blog", "Unser Team"), "pl": ("Strona główna", "Leczenie", "Blog", "Nasz zespół"),
     "ro": ("Acasă", "Tratamente", "Blog", "Echipa noastră"), "ru": ("Главная", "Лечение", "Блог", "Наша команда")}
DOCTORS = set("mustafa-akca omer-isen ali-burak-bozkurt mehmet-onur-merey selen-elif-merey mehmet-buyuktarakci duygu-kolay-toklu funda-ozen ayse-kuskacmaz ozer-ilhan ali-burak-kacmaz ayse-boharali".split())
TREAT = set("dental-implants all-on-4 all-on-6 zirconium-crowns e-max hollywood-smile".split())
TOP = set("services blog our-team our-history faq contact-us before-after clinic-gallery akdeniz-dental-lab dental-finance-turkey".split())
EAT, ABROAD = "how-long-after-dental-implants-can-i-eat-normally", "all-on-4-dental-implants-abroad"
# the visible breadcrumb of these pages is copied from another page, in another language or too long
NAME = {"de/" + ABROAD: "All-on-4-Zahnimplantate im Ausland", "pl/" + ABROAD: "Implanty All-on-4 za granicą", "ro/" + ABROAD: "Implanturi All-on-4 în străinătate",
        EAT: "Eating After Dental Implants", "pl/" + EAT: "Jedzenie po wszczepieniu implantów", "ro/" + EAT: "Alimentația după implanturi dentare",
        "de/services": "Behandlungen", "de/zirconium-crowns": "Zirkonkronen", "emax-veneers-pros-and-cons": "Emax Veneers: Pros and Cons", "pl/our-history": "O nas",
        "ru/all-on-6": "All on 6", "ru/dental-implants": "Зубные импланты", "ru/contact-us": "Контакты",
        "before-after": "Before & After", "de/before-after": "Vorher & Nachher", "pl/before-after": "Przed i po", "ro/before-after": "Înainte și după", "ru/before-after": "До и после"}
SKIP = {"index", "thank-you"}
OWN = re.compile(r'\t<script type="application/ld\+json" id="ad-breadcrumb">.*?</script>\r?\n', re.S)
text = lambda s: re.sub(r"\s+", " ", html.unescape(re.sub("<[^>]+>", "", s))).strip()
def leaf(t):
    m = re.search(r'<div class="pbmit-breadcrumb-inner">(.*?)</div>', t, re.S)
    v = text(re.split(r'<span class="sep">.*?</span>', m[1])[-1]) if m else ""
    h = re.search(r"<h1\b.*?</h1>", t, re.S) or re.search(r"<h2\b.*?</h2>", t.split("</header>", 1)[-1], re.S)
    return v or text(h[0])
def main():
    n = 0
    for f in sorted(SITE.rglob("*.html")):
        rel = f.relative_to(SITE).as_posix()[:-5]; slug = slug_of(rel); src = f.read_bytes().decode("utf-8"); t = OWN.sub("", src)
        if slug in SKIP or '"BreadcrumbList"' in t: continue
        names = N[content_lang(rel)]; fl = folder_lang(rel); root = BASE if fl == "en" else BASE + fl; pre = BASE if fl == "en" else BASE + fl + "/"
        if slug in DOCTORS: name = text(re.search(r'<div class="col-md-3">.*?<h3[^>]*>(.*?)</h3>', t, re.S)[1])
        else: name = NAME.get(rel) or leaf(t)
        path = [(names[0], root)]
        if slug in DOCTORS: path.append((names[3], pre + "our-team"))
        elif slug in TREAT: path.append((names[1], pre + "services"))
        elif slug not in TOP: path.append((names[2], pre + "blog"))
        path.append((name, BASE + rel))
        if "--dry" in sys.argv: print(rel, "|", " > ".join(p[0] for p in path)); continue
        d = {"@context": "https://schema.org", "@type": "BreadcrumbList", "@id": BASE + rel + "#breadcrumb",
             "itemListElement": [{"@type": "ListItem", "position": i, "name": a, "item": u} for i, (a, u) in enumerate(path, 1)]}
        new = t.replace("</head>", '\t<script type="application/ld+json" id="ad-breadcrumb">' + json.dumps(d, ensure_ascii=False) + "</script>\n</head>", 1)
        assert new != t, rel
        if new != src: f.write_bytes(new.encode("utf-8")); n += 1
    print("changed pages:", n)
if __name__ == "__main__": main()
