"""Fixes found by the full sitemap crawl. Idempotent. Usage: python3 tools/fix_crawl.py
1. <a href="x.html"> internal links -> clean root-relative URLs (avoids Vercel cleanUrls 308 hop)
2. og meta hygiene: duplicate og:image / legacy OG+Twitter block, broken "og: image", missing og:image/og:locale,
   bad before-afterN placeholder, og:site_name given as a URL
3. JSON-LD @id with trailing slash before '#'
"""
import re, html, pathlib, posixpath, urllib.parse
SITE = pathlib.Path(__file__).resolve().parent.parent / "site"; BASE = "https://akdenizdental.com"
LANGS = ("de", "pl", "ro", "ru")
pages = {str(p.relative_to(SITE))[:-5]: p for p in SITE.rglob("*.html")}
stats = dict(links=0, files=0)

def clean_url(rel):  # same rule as tools/rebuild_links.py url_of
    return "/" if rel == "index" else "/" + rel

def fix_links(rel, t):
    base_dir = posixpath.dirname(rel)
    def sub(m):
        h = html.unescape(m.group(2)); orig = m.group(0)
        if re.match(r"^(https?:)?//", h):
            if not re.match(r"^(https?:)?//(www\.)?akdenizdental\.com/", h): return orig
            h = "/" + h.split("/", 3)[3]
        path, sep, frag = h.partition("#"); path, qs, query = path.partition("?")
        if not path.endswith(".html"): return orig
        p = urllib.parse.unquote(path)
        target = posixpath.normpath(p.lstrip("/") if p.startswith("/") else posixpath.join(base_dir, p))[:-5]
        if target not in pages: return orig
        new = clean_url(target) + (qs + query) + (sep + frag)
        stats["links"] += 1
        return f'{m.group(1)}"{html.escape(new, quote=True)}"'
    return re.sub(r'(<a\b[^>]*?\bhref=)"([^"]+)"', sub, t)

def og(t, prop):
    return re.findall(rf'<meta\s+property="og:{prop}"\s+content="\s*([^"]*)"', t)

for rel, f in sorted(pages.items()):
    t = f.read_text("utf-8"); o = t
    lang = rel.split("/")[0] if rel.split("/")[0] in LANGS and "/" in rel else "en"
    t = fix_links(rel, t)
    # broken attribute "og: image"
    t = t.replace('property="og: image"', 'property="og:image"')
    # zirconium-crowns style: a legacy OG/Twitter block duplicated by the SEO block -> drop legacy lines (those ending " />")
    if len(og(t, "title")) > 1:
        t = re.sub(r'\n\t<meta (?:property="og:[a-z_]+"|name="twitter:(?:card|title|description)")\s*\n?\s*content="[^"]*" />', "", t)
    # duplicate og:image: keep the last (the one followed by og:image:alt), drop earlier ones
    imgs = list(re.finditer(r'\n\s*<meta\s+property="og:image"\s+content="[^"]*"\s*/?>', t))
    for m in reversed(imgs[:-1]):
        t = t[:m.start()] + t[m.end():]
    # missing og:image -> copy from EN counterpart
    if not og(t, "image") and lang != "en":
        en = pages.get(rel.split("/", 1)[1])
        src = og(en.read_text("utf-8"), "image") if en else []
        if src:
            t = re.sub(r'(<meta\s+property="og:url"[^>]*>)', rf'\1\n\t<meta property="og:image" content="{src[0]}" />', t, count=1)
    # placeholder before-afterN
    if "before-afterN" in t:
        en = og(pages["before-after"].read_text("utf-8"), "image")[0]
        t = re.sub(r'https://akdenizdental\.com/images/gallery/before-afterN\.webp', en, t)
    # missing og:locale
    if not re.search(r'property="og:locale"', t):
        loc = {"en": "en_GB", "de": "de_DE", "pl": "pl_PL", "ro": "ro_RO", "ru": "ru_RU"}[lang]
        t = re.sub(r'(\n(\s*)<meta\s+property="og:type")', rf'\n\2<meta property="og:locale" content="{loc}" />\1', t, count=1) \
            if 'property="og:type"' in t else t.replace("</title>", f'</title>\n\t<meta property="og:locale" content="{loc}" />', 1)
    # og:site_name must be a name, not a URL
    t = re.sub(r'(property="og:site_name"\s+content=")https?://[^"]*(")', r"\1Akdeniz Dental Clinic\2", t)
    # JSON-LD ids like https://akdenizdental.com/slug/#x -> /slug#x
    t = re.sub(r'("@id":\s*"https://akdenizdental\.com/(?!(?:de|pl|ro|ru)/#)[^"#\s]+?)/#', r"\1#", t)
    if t != o: f.write_text(t, "utf-8"); stats["files"] += 1
print(stats)
