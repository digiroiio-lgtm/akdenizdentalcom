"""Pages whose content language differs from their folder, and pages kept out of hreflang/sitemap.
Used by rebuild_links, lang_switch, lang_smoke, hreflang_audit.

/pl/what-are-screwless-… has carried GERMAN content on the live site and ranks for German searches
(~1,700 of its 2,337 clicks in 16 months). It stays German on the same URL for the go-live; the new
/de/ copy is noindex until the planned 301 move (/pl/… -> /de/…) 4-6 weeks after go-live (see TODO.md).
"""
LANGS = ["en", "de", "pl", "ro", "ru"]
SCREW = "what-are-screwless-dental-implants-screw-implant-or-bonding"
LANG_OVERRIDE = {f"pl/{SCREW}": "de"}      # rel -> real content language
HIDDEN = {f"de/{SCREW}"}                   # noindex: no hreflang, not in sitemap

PILOT = ["nl", "pt", "es"]  # language pilots (tools/pilot_pages.py): pages without counterpart in other languages, no hreflang

def folder_lang(rel):
    if rel.split("/")[0] in PILOT: return rel.split("/")[0]
    return rel.split("/")[0] if "/" in rel and rel.split("/")[0] in LANGS[1:] else "en"
# DE/PL/RO/RU pages can have an address in their own language. The English slug stays the common key of a page
# in all languages: slug_of() returns that key, native(lang, key) returns the real address part.
import json as _j, pathlib as _p
_d = _j.loads((_p.Path(__file__).resolve().parent.parent / "seo-content/url_slugs_native.json").read_text("utf-8"))
NATIVE = {(l, k): v for g in _d.values() for k, vs in g.items() for l, v in zip(LANGS[1:], vs) if v}  # null = English address kept
_KEY = {(l, v): k for (l, k), v in NATIVE.items()}
def native(lang, key): return NATIVE.get((lang, key), key)
def slug_of(rel):
    if folder_lang(rel) == "en": return rel
    l, s = rel.split("/", 1); return _KEY.get((l, s), s)
def content_lang(rel):
    return LANG_OVERRIDE.get(rel, folder_lang(rel))

def read_sitemaps(site):
    """Text of all <url> sitemaps: follows sitemap.xml when it is a sitemap index."""
    import re, pathlib
    site = pathlib.Path(site); top = (site / "sitemap.xml").read_text("utf-8")
    if "<sitemapindex" not in top: return top
    parts = []
    for loc in re.findall(r"<loc>https?://[^/]+/([^<]+)</loc>", top):
        parts.append((site / loc).read_text("utf-8"))
    return "\n".join(parts)
