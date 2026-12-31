"""Add a "related articles" block (same language, same topic, 4 links + the treatment hub) to blog posts that do
NOT get Google traffic yet. Pages in seo-content/gsc_protected_pages.txt are never touched (they can still be
link TARGETS). Idempotent: the block lives between <!-- related:start --> and <!-- related:end -->.
Usage: python3 tools/related_links.py site [--dry]
"""
import re, sys, html, pathlib, collections
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from page_lang import HIDDEN, content_lang, folder_lang, slug_of
ROOT = pathlib.Path(sys.argv[1]); DRY = "--dry" in sys.argv
PROTECTED = {l.strip() for l in (ROOT.parent / "seo-content" / "gsc_protected_pages.txt").read_text().splitlines()
             if l.strip() and not l.startswith("#")}
DOCTORS = {"ali-burak-bozkurt", "ali-burak-kacmaz", "ayse-boharali", "ayse-kuskacmaz", "duygu-kolay-toklu", "funda-ozen",
           "mehmet-buyuktarakci", "mehmet-onur-merey", "mustafa-akca", "omer-isen", "ozer-ilhan", "selen-elif-merey"}
NOT_BLOG = DOCTORS | {"index", "our-history", "our-team", "before-after", "faq", "services", "contact-us", "clinic-gallery",
                      "akdeniz-dental-lab", "blog", "dental-finance-turkey", "thank-you", "dental-implants", "all-on-4",
                      "all-on-6", "hollywood-smile", "zirconium-crowns", "e-max"}
# topic -> (slug keywords, treatment hub slug)
TOPICS = [("all-on", ("all-on-4", "all-on-6"), "all-on-4"),
          ("implant", ("implant", "denture", "missing-teeth", "eat-normally", "screwless"), "dental-implants"),
          ("veneer", ("veneer", "emax", "e-max", "hollywood", "b1-tooth-shade"), "e-max"),
          ("crown", ("crown", "inlay", "onlay", "zirconium"), "zirconium-crowns"),
          ("white", ("whiten", "peroxide", "coffee", "yellow", "vaping", "enamel", "stain"), "hollywood-smile"),
          ("pain", ("pain", "nerve", "sinus", "breath", "gum", "cheekbone", "extraction"), "dental-implants")]
NEIGHBOUR = {"all-on": ["implant"], "implant": ["all-on"], "veneer": ["crown", "white"], "crown": ["veneer"],
             "white": ["veneer"], "pain": ["implant"]}
LABEL = {"pl": ("Przeczytaj również", "Leczenie w Akdeniz Dental"),
         "de": ("Das könnte Sie auch interessieren", "Behandlung bei Akdeniz Dental"),
         "ro": ("Citește și", "Tratament la Akdeniz Dental"),
         "ru": ("Читайте также", "Лечение в Akdeniz Dental"),
         "en": ("Related articles", "Treatment at Akdeniz Dental")}

def topic(slug):
    for name, keys, _ in TOPICS:
        if any(k in slug for k in keys): return name
    return "pain"
HUB = {name: hub for name, _, hub in TOPICS}
txt = lambda s: re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", s))).strip()

pages = {str(p.relative_to(ROOT))[:-5]: p for p in ROOT.rglob("*.html")}
def h1_of(rel):
    m = re.search(r"<h1[^>]*>(.*?)</h1>", pages[rel].read_text("utf-8"), re.S)
    return txt(m.group(1)) if m else slug_of(rel).replace("-", " ")
def is_blog(rel): return slug_of(rel) not in NOT_BLOG and rel not in HIDDEN and not rel.startswith(("404", "google"))

by_lang = collections.defaultdict(list)
for rel in pages:
    # a page written in another language than its folder (German text under /pl/) is no target for that folder
    if is_blog(rel) and content_lang(rel) == folder_lang(rel): by_lang[folder_lang(rel)].append(rel)
tokens = lambda s: set(slug_of(s).split("-"))

changed, inbound = [], collections.Counter()
for rel in sorted(pages):
    lang = folder_lang(rel)
    if lang == "en" or not is_blog(rel) or rel in PROTECTED: continue
    t = pages[rel].read_text("utf-8")
    tp = topic(slug_of(rel))
    pool = [r for r in by_lang[lang] if r != rel]
    # prefer pages that still need links (not yet ranking, few inbound links so far), then the closest topic
    key = lambda r: (r in PROTECTED, inbound[r], -len(tokens(r) & tokens(rel)), r)
    same = sorted((r for r in pool if topic(slug_of(r)) == tp), key=key)
    near = sorted((r for r in pool if topic(slug_of(r)) in NEIGHBOUR[tp]), key=key)
    picks = (same + [r for r in near if r not in same])[:4]
    hub = f"{lang}/{HUB[tp]}"
    head, hub_label = LABEL[lang]
    items = "".join(f'\n\t\t\t\t\t\t\t\t\t\t\t<li><a href="{r.rsplit("/", 1)[-1]}">{html.escape(h1_of(r))}</a></li>' for r in picks)
    block = (f'<!-- related:start -->\n\t\t\t\t\t\t\t\t\t<div class="ad-related mt-5">\n\t\t\t\t\t\t\t\t\t\t<h3 class="pbmit-title h4">{head}</h3>'
             f'\n\t\t\t\t\t\t\t\t\t\t<ul>{items}\n\t\t\t\t\t\t\t\t\t\t</ul>'
             + (f'\n\t\t\t\t\t\t\t\t\t\t<p><strong>{hub_label}:</strong> <a href="{HUB[tp]}">{html.escape(h1_of(hub))}</a></p>' if hub in pages else "")
             + '\n\t\t\t\t\t\t\t\t\t</div>\n\t\t\t\t\t\t\t\t\t<!-- related:end -->')
    t2 = re.sub(r"<!-- related:start -->.*?<!-- related:end -->(?:\n\t{8})?", "", t, flags=re.S)
    # end of the main article column: the closing tag of <div class="pbmit-service-contant">
    i = t2.index('<div class="pbmit-service-contant">'); p, d = i + len('<div class="pbmit-service-contant">'), 1
    while d:
        m = re.compile(r"<div\b|</div>").search(t2, p); d += 1 if m.group(0) == "<div" else -1; p = m.end()
    t2 = t2[:m.start()] + block + "\n\t\t\t\t\t\t\t\t" + t2[m.start():]
    for r in picks: inbound[r] += 1
    if t2 != t:
        changed.append(rel)
        if not DRY: pages[rel].write_text(t2, "utf-8")
print("blok eklenen/güncellenen sayfa:", len(changed))
print("dillere göre:", dict(collections.Counter(folder_lang(r) for r in changed)))
open_pages = [r for r in pages if folder_lang(r) != "en" and is_blog(r) and r not in PROTECTED]
print("açık blog sayfası alan yeni iç link (min/ort):", min(inbound[r] for r in open_pages), round(sum(inbound[r] for r in open_pages) / len(open_pages), 1))
