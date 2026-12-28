"""Language/country smoke test: html lang, hreflang (codes, self, x-default, reciprocity, targets, canonical match),
canonical, og:locale, JSON-LD inLanguage/country, sitemap xhtml parity, language switcher, body-language heuristic.
Usage: python3 tools/lang_smoke.py   (exit 1 on failures)"""
import re, pathlib, json, html, collections, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from page_lang import content_lang, read_sitemaps
SITE = pathlib.Path(__file__).resolve().parent.parent / "site"; BASE = "https://akdenizdental.com"
LANGS = ["en", "de", "pl", "ro", "ru"]
CODES = {"en": {"en", "en-GB", "en-IE"}, "de": {"de", "de-DE", "de-AT", "de-CH"}, "pl": {"pl", "pl-PL"}, "ro": {"ro", "ro-RO", "ro-MD"}, "ru": {"ru", "ru-RU"}}
LOCALE = {"en": "en_GB", "de": "de_DE", "pl": "pl_PL", "ro": "ro_RO", "ru": "ru_RU"}
STOP = {"en": {"the", "and", "of", "to", "with", "your"}, "de": {"und", "die", "der", "mit", "für", "sie"}, "pl": {"i", "w", "na", "się", "z", "jest"},
        "ro": {"și", "de", "în", "cu", "pentru", "este"}, "ru": {"и", "в", "на", "с", "для", "это"}}
fails = collections.defaultdict(list); stats = collections.Counter()
def url_of(rel): return BASE + ("/" if rel == "index" else "/" + (rel[:-6] if rel.endswith("/index") else rel))
def rel_of(u):
    p = u.replace(BASE, "").strip("/"); p = p or "index"
    return p + "/index" if p in LANGS else p
pages = {}
for f in SITE.rglob("*.html"):
    rel = str(f.relative_to(SITE))[:-5]
    if rel.startswith(("404", "google")) or "/" in rel and rel.split("/")[0] not in LANGS: continue
    t = f.read_text("utf-8")
    if re.search(r'name="robots"[^>]*noindex', t): continue
    pages[rel] = t
def lang_of(rel): return content_lang(rel)  # folder language, except tools/page_lang.py overrides
head_alt = {}
for rel, t in pages.items():
    L = lang_of(rel); stats["pages"] += 1; stats[f"pages_{L}"] += 1
    m = re.search(r"<html[^>]*\blang=\"([^\"]+)\"", t)
    if not m or m.group(1).split("-")[0] != L: fails["html_lang"].append((rel, m and m.group(1)))
    can = re.findall(r'<link\s+rel="canonical"\s+href="([^"]+)"', t)
    if can != [url_of(rel)]: fails["canonical"].append((rel, can))
    alts = re.findall(r'<link\s+rel="alternate"\s+hreflang="([^"]+)"\s+href="([^"]+)"', t)
    d = {}
    for c, u in alts:
        if c in d: fails["hreflang_duplicate"].append((rel, c))
        d[c] = u
    head_alt[rel] = d
    if not d: fails["hreflang_missing"].append(rel); continue
    for c, u in d.items():
        if c == "x-default":
            if lang_of(rel_of(u)) != "en": fails["xdefault_not_en"].append((rel, u))
            continue
        cl = c.split("-")[0]
        if c not in CODES.get(cl, set()): fails["hreflang_bad_code"].append((rel, c))
        if lang_of(rel_of(u)) != cl: fails["hreflang_wrong_folder"].append((rel, c, u))
        if rel_of(u) not in pages: fails["hreflang_target_missing"].append((rel, c, u))
        if not u.startswith(BASE + "/") or u.endswith(".html") or (u.endswith("/") and u != BASE + "/"): fails["hreflang_url_format"].append((rel, u))
    if d.get(L) != url_of(rel): fails["hreflang_no_self"].append(rel)
    if "x-default" not in d: fails["xdefault_missing"].append(rel)
    present = {c.split("-")[0] for c in d if c != "x-default"}
    for cl in present:
        if {c for c in d if c.split("-")[0] == cl} != CODES[cl]: fails["hreflang_incomplete_region_set"].append((rel, cl))
    stats["hreflang_tags"] += len(d)
    loc = re.findall(r'property="og:locale"\s+content="([^"]+)"', t)
    if loc != [LOCALE[L]]: fails["og_locale"].append((rel, loc))
    for il in set(re.findall(r'"inLanguage":\s*"([^"]+)"', t)):
        if il.split("-")[0] != L: fails["jsonld_inLanguage"].append((rel, il))
    for cc in set(re.findall(r'"addressCountry":\s*"([^"]+)"', t)):
        if cc not in ("TR", "Turkey", "Türkiye"): fails["addressCountry"].append((rel, cc))
    # body language heuristic
    body = re.sub(r"<(script|style)\b.*?</\1>", " ", t, flags=re.S); body = re.sub(r"<!--.*?-->|<[^>]+>", " ", body)
    words = re.findall(r"[^\W\d_]+", html.unescape(body).lower())
    sc = {k: sum(w in v for w in words) for k, v in STOP.items()}
    top = max(sc, key=sc.get)
    if top != L: fails["body_language"].append((rel, sc))
    # language switcher: links to other-language versions of the same page
    for m2 in re.finditer(r'<a[^>]*href="(/(?:de|pl|ro|ru)/[^"#?]*|/[^"#?]*)"[^>]*hreflang="([a-z]{2})"', t):
        pass
# reciprocity
for rel, d in head_alt.items():
    for c, u in d.items():
        if c == "x-default": continue
        tr = rel_of(u)
        if tr in head_alt and url_of(rel) not in head_alt[tr].values(): fails["hreflang_not_reciprocal"].append((rel, tr))
# sitemap parity
sm = read_sitemaps(SITE)
smap = {}
for blk in re.findall(r"<url>(.*?)</url>", sm, re.S):
    loc = re.search(r"<loc>(.*?)</loc>", blk).group(1)
    smap[rel_of(loc)] = dict(re.findall(r'hreflang="([^"]+)"\s+href="([^"]+)"', blk))
for rel in pages:
    if rel not in smap: fails["sitemap_missing_page"].append(rel)
    elif smap[rel] != head_alt.get(rel): fails["sitemap_hreflang_mismatch"].append(rel)
for rel in smap:
    if rel not in pages: fails["sitemap_extra_url"].append(rel)
# language switcher (flag dropdown): every link must be an hreflang target of the page (EN-only pages: other-lang homepages)
import posixpath
sw_ok = 0
for rel, t in pages.items():
    m = re.search(r'dropdown-menu[^>]*>(.*?)</div>', t, re.S)
    if not m: continue
    alts = {rel_of(u) for c, u in head_alt.get(rel, {}).items()}
    for h in re.findall(r'href="([^"]+)"', m.group(1)):
        p = h if h.startswith("/") else "/" + posixpath.normpath(posixpath.join(posixpath.dirname(rel), h))
        tgt = p.strip("/").removesuffix(".html").removesuffix("/index"); tgt = "index" if tgt in ("", ".") else tgt
        tgt = tgt + "/index" if tgt in LANGS else tgt
        home_lang = tgt.removesuffix("/index") if tgt.endswith("/index") else None
        no_version = home_lang in LANGS[1:] and home_lang not in {lang_of(a) for a in alts}
        if tgt in alts or no_version: sw_ok += 1
        else: fails["switcher_wrong_target"].append((rel, h))
stats["switcher_links_ok"] = sw_ok
for rel, t in pages.items():
    cl = re.findall(r'name="content-language" content="([^"]+)"', t)
    if cl != [lang_of(rel)]: fails["meta_content_language"].append((rel, cl))
codes = collections.Counter(c for d in head_alt.values() for c in d)
out = {"stats": dict(stats), "hreflang_codes": dict(codes), "fail_counts": {k: len(v) for k, v in fails.items()},
       "examples": {k: v[:5] for k, v in fails.items()}}
print(json.dumps(out, ensure_ascii=False, indent=1, default=str))
sys.exit(1 if fails else 0)
