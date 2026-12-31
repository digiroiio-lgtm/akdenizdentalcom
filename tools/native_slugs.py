"""Give DE/PL/RO/RU pages an address in their own language (seo-content/url_slugs_native.json).
Renames the files, points every internal link, hreflang, canonical, JSON-LD URL, sitemap and llms.txt entry to the new
address and adds a permanent redirect old -> new. Image names stay. Refuses pages with Google traffic. Safe to run again.
Usage: python3 tools/native_slugs.py"""
import json, pathlib, posixpath, re, subprocess, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from page_lang import NATIVE
ROOT = pathlib.Path(__file__).resolve().parent.parent; SITE = ROOT / "site"; BASE = "https://akdenizdental.com"
prot = {x.strip() for x in (ROOT / "seo-content/gsc_protected_pages.txt").read_text("utf-8").splitlines()}
MAP = {f"{l}/{k}": f"{l}/{v}" for (l, k), v in NATIVE.items()}
assert len(set(MAP.values())) == len(MAP) and not set(MAP) & prot
moved = 0
for a, b in MAP.items():
    fa, fb = SITE / f"{a}.html", SITE / f"{b}.html"
    if fa.exists(): assert not fb.exists(), b; subprocess.run(["git", "mv", str(fa), str(fb)], check=True, cwd=ROOT); moved += 1
    assert fb.exists(), b
alt = "|".join(sorted((re.escape(a) for a in MAP), key=len, reverse=True))
ABS = re.compile(r"(https?://(?:www\.)?akdenizdental\.com/)(" + alt + r")(?:\.html)?(?![\w./-])")
HREF = re.compile(r'(\bhref=")([^"#?:]+)([^"]*")')
n = 0
for f in [*SITE.rglob("*.html"), *SITE.glob("*.xml"), *SITE.glob("*.txt")]:
    raw = f.read_bytes().decode("utf-8"); t = ABS.sub(lambda m: m[1] + MAP[m[2]], raw)
    if f.suffix == ".html":
        here = posixpath.dirname(f.relative_to(SITE).as_posix())
        def fix(m):
            h = m[2]; p = h[1:] if h.startswith("/") else posixpath.normpath(posixpath.join(here, h)); p = p.removesuffix(".html")
            return m[1] + (h.removesuffix(".html").rsplit("/", 1)[0] + "/" if "/" in h else "") + MAP[p].split("/", 1)[1] + m[3] if p in MAP else m[0]
        t = HREF.sub(fix, t)
    if t != raw: f.write_bytes(t.encode("utf-8")); n += 1
v = ROOT / "vercel.json"; d = json.loads(v.read_text("utf-8")); have = {r["source"] for r in d["redirects"]}
new = [{"source": f"/{a}", "destination": f"/{b}", "permanent": True} for a, b in MAP.items() if f"/{a}" not in have]
for r in d["redirects"]:                                          # no chains
    if r["destination"].strip("/") in MAP: r["destination"] = "/" + MAP[r["destination"].strip("/")]
d["redirects"] = [r for r in d["redirects"]] + new; v.write_text(json.dumps(d, indent=2, ensure_ascii=False) + "\n", "utf-8")
print("renamed", moved, "files updated", n, "redirects added", len(new))
