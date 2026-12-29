"""Rebuild site/llms.txt (the plain-text guide for AI assistants) from the site itself: for every language the
treatments, clinic pages, dentists and articles, with the page H1 as link text. Keeps the clinic summary header.
Honours tools/page_lang.py (German content in a /pl/ URL is listed under Deutsch, hidden pages are skipped).
Usage: python3 tools/build_llms.py site
"""
import re, sys, html, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from page_lang import HIDDEN, slug_of, content_lang
ROOT = pathlib.Path(sys.argv[1]); BASE = "https://akdenizdental.com"
TREAT = ["dental-implants", "all-on-4", "all-on-6", "full-mouth-dental-implants", "full-mouth-rehabilitation", "zirconium-crowns", "e-max", "hollywood-smile", "dental-bridges", "sedation-dentistry", "bone-graft-sinus-lift", "zirconia-crown-packages", "dental-finance-turkey"]
CLINIC = ["index", "our-history", "our-team", "how-to-choose-a-dental-clinic-in-turkey", "editorial-policy", "before-after", "clinic-gallery", "akdeniz-dental-lab", "faq", "contact-us", "blog"]
DOCTORS = ["mustafa-akca", "mehmet-onur-merey", "selen-elif-merey", "ali-burak-bozkurt", "ali-burak-kacmaz", "ayse-boharali",
           "ayse-kuskacmaz", "duygu-kolay-toklu", "funda-ozen", "mehmet-buyuktarakci", "omer-isen", "ozer-ilhan"]
SKIP = set(TREAT) | set(CLINIC) | set(DOCTORS) | {"thank-you", "services", "404"}
LANGS = [("en", "English"), ("de", "Deutsch"), ("pl", "Polski"), ("ro", "Română"), ("ru", "Русский")]
HEAD = {"en": ("Treatments", "Clinic", "Dentists", "Articles"), "de": ("Behandlungen", "Klinik", "Zahnärzte", "Ratgeber"),
        "pl": ("Leczenie", "Klinika", "Lekarze", "Artykuły"), "ro": ("Tratamente", "Clinica", "Medici", "Articole"),
        "ru": ("Лечение", "Клиника", "Врачи", "Статьи")}
txt = lambda s: re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", s))).strip()

pages = {}
for p in ROOT.rglob("*.html"):
    rel = str(p.relative_to(ROOT))[:-5]
    if rel in HIDDEN or rel.startswith(("404", "google")): continue
    t = p.read_text("utf-8")
    if re.search(r'name="robots"[^>]*noindex', t): continue
    m = re.search(r"<h1[^>]*>(.*?)</h1>", t, re.S) or re.search(r"<title>(.*?)</title>", t, re.S)
    pages[rel] = txt(m.group(1)) if m else slug_of(rel)
def url(rel): return BASE + ("/" if rel == "index" else "/" + (rel[:-6] if rel.endswith("/index") else rel))
def rel_for(lang, slug):  # page serving this language/slug (honours content-language overrides)
    for r in pages:
        if content_lang(r) == lang and slug_of(r) == slug: return r
    return None

old = (ROOT / "llms.txt").read_text("utf-8")
header = old.split("\n## ", 1)[0].rstrip()
out = [header, ""]
for lang, name in LANGS:
    h_t, h_c, h_d, h_a = HEAD[lang]
    out.append(f"## {name}" + ("" if lang == "en" else f" ({BASE}/{lang})"))
    for title, slugs in ((h_t, TREAT), (h_c, CLINIC), (h_d, DOCTORS)):
        items = [(rel_for(lang, s)) for s in slugs]
        items = [r for r in items if r]
        if items:
            out.append(f"### {title}")
            out += [f"- [{pages[r]}]({url(r)})" for r in items]
    arts = sorted((r for r in pages if content_lang(r) == lang and slug_of(r) not in SKIP), key=lambda r: pages[r].lower())
    if arts:
        out.append(f"### {h_a}")
        out += [f"- [{pages[r]}]({url(r)})" for r in arts]
    out.append("")
out += ["## Optional", f"- [Sitemap index]({BASE}/sitemap.xml)"] + [f"- [Sitemap {n}]({BASE}/sitemap-{l}.xml)" for l, n in LANGS] + [""]
(ROOT / "llms.txt").write_text("\n".join(out), "utf-8")
print("llms.txt:", sum(1 for x in out if x.startswith("- [")), "links")
