"""Rebuild site/llms.txt (the plain-text guide for AI assistants) from the site itself: for every language the
treatments, clinic pages, dentists and articles, with the page H1 as link text. Keeps the clinic summary header.
Page summaries, key facts and patient questions come from seo-content/llms_summaries.json. Every price and every
number in them must also be on the linked page, otherwise nothing is written.
Honours tools/page_lang.py (German content in a /pl/ URL is listed under Deutsch, hidden pages are skipped).
Usage: python3 tools/build_llms.py site
"""
import json, re, sys, html, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from page_lang import HIDDEN, slug_of, content_lang, PILOT
ROOT = pathlib.Path(sys.argv[1]); BASE = "https://akdenizdental.com"
TREAT = ["all-on-4", "all-on-6", "full-mouth-dental-implants", "zirconium-crowns", "dental-implants", "full-mouth-rehabilitation", "e-max", "hollywood-smile", "dental-bridges", "sedation-dentistry", "bone-graft-sinus-lift", "zirconia-crown-packages", "dental-finance-turkey"]
CLINIC = ["index", "services", "our-history", "our-team", "how-to-choose-a-dental-clinic-in-turkey", "editorial-policy", "before-after", "clinic-gallery", "akdeniz-dental-lab", "faq", "contact-us", "blog"]
DOCTORS = ["mustafa-akca", "mehmet-onur-merey", "selen-elif-merey", "ali-burak-bozkurt", "ali-burak-kacmaz", "ayse-boharali",
           "ayse-kuskacmaz", "duygu-kolay-toklu", "funda-ozen", "mehmet-buyuktarakci", "omer-isen", "ozer-ilhan"]
SKIP = set(TREAT) | set(CLINIC) | set(DOCTORS) | {"thank-you", "services", "404"}
LANGS = [("en", "English"), ("de", "Deutsch"), ("pl", "Polski"), ("ro", "Română"), ("ru", "Русский")]
HEAD = {"en": ("Treatments", "Clinic", "Dentists", "Articles"), "de": ("Behandlungen", "Klinik", "Zahnärzte", "Ratgeber"),
        "pl": ("Leczenie", "Klinika", "Lekarze", "Artykuły"), "ro": ("Tratamente", "Clinica", "Medici", "Articole"),
        "ru": ("Лечение", "Клиника", "Врачи", "Статьи")}
txt = lambda s: re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", s))).strip()

DATA = json.loads((pathlib.Path(__file__).resolve().parent.parent / "seo-content/llms_summaries.json").read_text("utf-8"))

pages, visible, desc = {}, {}, {}
for p in ROOT.rglob("*.html"):
    rel = str(p.relative_to(ROOT))[:-5]
    if rel in HIDDEN or rel.startswith(("404", "google")): continue
    t = p.read_text("utf-8")
    if re.search(r'name="robots"[^>]*noindex', t): continue
    m = re.search(r"<h1[^>]*>(.*?)</h1>", t, re.S) or re.search(r"<title>(.*?)</title>", t, re.S)
    pages[rel] = re.sub(r",(?=[^\W\d_])", ", ", txt(m.group(1))) if m else slug_of(rel)
    m = re.search(r'<meta\s+name="description"\s+content="([^"]*)"', t); desc[rel] = txt(m[1]) if m else ""
    visible[rel] = re.sub(r"<!--.*?-->|<(script|style)\b.*?</\1>", " ", t, flags=re.S)
def url(rel): return BASE + ("/" if rel == "index" else "/" + (rel[:-6] if rel.endswith("/index") else rel))
def rel_for(lang, slug):  # page serving this language/slug (honours content-language overrides)
    for r in pages:
        if content_lang(r) == lang and slug_of(r) == slug: return r
    return None

def numbers(s):  # prices ("€3500") and other numbers or ranges ("3-6") in one common spelling
    s = txt(re.sub(r"<[^>]+>", " ", s)).replace("\u00a0", " ").replace("\u202f", " ")
    s = re.sub(r"(?<=\d)[., ](?=\d{3}(?!\d))", "", s)
    s = re.sub(r"(?<=\d)\s*(?:€|euro\b|EUR\b)", "€", s, flags=re.I)
    s = re.sub(r"€\s*(\d+)", r"\1€", s)
    s = re.sub(r"(\d+)\s*(?:–|-|to|bis|do|până la|до)\s*(\d+)", r"\1-\2", s)
    return set(re.findall(r"\d+-\d+|\d+€|\d+", s))
errors, used = [], set()
def check(text, rels):
    have = set().union(*(numbers(visible[r]) for r in rels))
    plain = {n.rstrip("€") for h in have for n in h.split("-")}
    for n in numbers(re.sub(r"All-on-\d", "", text)):
        if n not in have and not ("-" not in n and "€" not in n and n in plain):
            if not (n.endswith("€") and any(n[:-1] in h.split("-") for h in have if "-" in h)): errors.append((rels, n, text[:70]))
def item(r, lang):
    s = DATA["pages"].get(lang, {}).get(slug_of(r)) or DATA["pages"].get(lang, {}).get(r.split("/")[-1])
    if not s: return f"- [{pages[r]}]({url(r)})"
    check(s, [r]); used.add((lang, s))
    return f"- [{pages[r]}]({url(r)}): {s}"

old = (ROOT / "llms.txt").read_text("utf-8")
header = old.split("\n## ", 1)[0].rstrip()
header = re.sub(r"\n- Last updated: .*", "", header) + f"\n- Last updated: {DATA['updated']}"
out = [header, "", "## Key facts"]
for fact in DATA["key_facts"]:
    for part in re.findall(r"(.*?)\(\[source\]\(/([^)]*)\)\)", fact): check(part[0], [part[1]])
    out.append("- " + re.sub(r"\]\(/", f"]({BASE}/", fact))
out += ["", "## Priority treatments"]
for name, slug in DATA["priority"]:
    out.append(f"- {name}: " + " · ".join(f"[{n}]({url(rel_for(l, slug))})" for l, n in LANGS))
out += ["", "## Common patient questions"]
for q, a, r in DATA["questions"]:
    check(a, [r]); out.append(f"- {q} {a} [Read more]({url(r)})")
out.append("")
for lang, name in LANGS:
    h_t, h_c, h_d, h_a = HEAD[lang]
    out.append(f"## {name}" + ("" if lang == "en" else f" ({BASE}/{lang})"))
    for title, slugs in ((h_t, TREAT), (h_c, CLINIC), (h_d, DOCTORS)):
        items = [(rel_for(lang, s)) for s in slugs]
        items = [r for r in items if r]
        if items:
            out.append(f"### {title}")
            out += [item(r, lang) for r in items]
    arts = sorted((r for r in pages if content_lang(r) == lang and slug_of(r) not in SKIP), key=lambda r: pages[r].lower())
    if arts:
        out.append(f"### {h_a}")
        out += [item(r, lang) for r in arts]
    out.append("")
PILOT_NAME = {"nl": "Nederlands", "pt": "Português", "es": "Español"}
for lang in PILOT:  # small language pilots: one short list, home page first, with the page's own meta description
    own = sorted((r for r in pages if content_lang(r) == lang), key=lambda r: (not r.endswith("/index"), r))
    if own: out += [f"## {PILOT_NAME[lang]} ({BASE}/{lang})"] + [f"- [{pages[r]}]({url(r)}): {desc[r]}" for r in own] + [""]
out += ["## Optional", f"- [Sitemap index]({BASE}/sitemap.xml)"] + [f"- [Sitemap {n}]({BASE}/sitemap-{l}.xml)" for l, n in LANGS + list(PILOT_NAME.items())] + [""]
unused = [k for l, d in DATA["pages"].items() for k, v in d.items() if (l, v) not in used]
if errors or unused:
    for e in errors: print("NOT ON PAGE:", *e)
    sys.exit(f"llms.txt not written: {len(errors)} number(s) missing on the linked page, unused summaries: {unused}")
(ROOT / "llms.txt").write_text("\n".join(out), "utf-8")
print("llms.txt:", sum(1 for x in out if x.startswith("- [")), "links")
