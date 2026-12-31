"""Language homepages: use https://akdenizdental.com/de (not /de/index, which Vercel cleanUrls serves via redirect)
in canonical, hreflang, og:url, JSON-LD, sitemap and internal links. Idempotent. Usage: python3 tools/fix_lang_home.py"""
import re, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent; SITE = ROOT / "site"
n = 0
for f in list(SITE.rglob("*.html")) + [SITE / "sitemap.xml"]:
    t = f.read_text("utf-8"); o = t
    rel = str(f.relative_to(SITE)); lang = rel.split("/")[0] if "/" in rel and rel.split("/")[0] in ("de", "pl", "ro", "ru") else ""
    t = re.sub(r"(https://akdenizdental\.com/(?:de|pl|ro|ru))/index(?:\.html)?(?=[\"'#?<\s/])", r"\1", t)
    t = re.sub(r'href="(?:\.\./|/)?(de|pl|ro|ru)/index(?:\.html)?"', r'href="/\1"', t)
    t = re.sub(r'href="(?:\./)?index(?:\.html)?"', f'href="/{lang}"' if lang else 'href="/"', t)
    if t != o: f.write_text(t, "utf-8"); n += 1
# keep generator tools consistent
for p in ["rebuild_links.py", "seo_apply.py", "site_report.py"]:
    f = ROOT / "tools" / p; s = f.read_text("utf-8")
    s2 = s.replace('BASE + "/" if rel == "index" else f"{BASE}/{rel}"',
                   'BASE + "/" if rel == "index" else (f"{BASE}/{rel[:-6]}" if rel.endswith("/index") else f"{BASE}/{rel}")')
    if s2 != s: f.write_text(s2, "utf-8"); print("patched", p)
print({"files": n})
