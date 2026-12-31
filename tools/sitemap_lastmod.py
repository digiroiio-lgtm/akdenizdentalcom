"""Set <lastmod> in the sitemaps to the day the page text, title or description last changed (from git history).
Menu, footer, price boxes and hidden data do not count as a change. Dates are only moved forward, never back.
Usage: python3 tools/sitemap_lastmod.py site 2026-12-27 [--write]   (first day to look at)
"""
import datetime, html, io, json, pathlib, re, subprocess, sys, tarfile
site, first, write = pathlib.Path(sys.argv[1]), datetime.date.fromisoformat(sys.argv[2]), "--write" in sys.argv
BASE = "https://akdenizdental.com"
red = {r["source"].strip("/"): r["destination"].strip("/") for r in json.loads(pathlib.Path("vercel.json").read_text())["redirects"]}

def key(t):
    t = re.sub(r"<!-- (cta|ro-cta):start -->.*?<!-- \1:end -->", "", t, flags=re.S)  # price boxes repeat prices of the page
    i = t.find("pbmit-title-bar"); b = t[max(i, 0):]; j = b.find("<footer"); b = b[:j] if j > 0 else b
    b = re.sub(r"<(script|style|noscript)\b.*?</\1>|<!--.*?-->", "", b, flags=re.S)
    b = re.sub(r"\W+", " ", html.unescape(re.sub(r"<[^>]+>", " ", b))).lower()
    ti = re.search(r"<title>(.*?)</title>", t, re.S); d = re.search(r'name="description"\s+content="([^"]*)"', t)
    return b, ti and ti[1], d and d[1]
def load(rev):
    raw = subprocess.run(["git", "archive", rev, str(site)], capture_output=True, check=True).stdout
    tar, out = tarfile.open(fileobj=io.BytesIO(raw)), {}
    for m in tar:
        if not m.name.endswith(".html"): continue
        u = re.sub(r"(^|/)index$", "", str(pathlib.PurePosixPath(m.name).relative_to(site))[:-5])
        for _ in range(3): u = red.get(u, u)
        out[u] = key(tar.extractfile(m).read().decode())
    return out
today = (datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(hours=3)).date()
last, prev, day = {}, None, first
while day <= today:
    rev = subprocess.run(["git", "rev-list", "-1", f"--before={day} 23:59:59 +0300", "HEAD"], capture_output=True, text=True).stdout.strip()
    cur = load(rev)
    if prev is not None:
        for u, v in cur.items():
            if prev.get(u) != v: last[u] = str(day)
    prev, day = cur, day + datetime.timedelta(days=1)
n, newest = 0, {}
for f in sorted(site.glob("sitemap-*.xml")):
    def fix(m):
        global n
        u = re.search(r"<loc>(.*?)</loc>", m[0])[1].replace(BASE, "").strip("/")
        old = re.search(r"<lastmod>(.*?)</lastmod>", m[0])[1]; new = max(old[:10], last.get(u, ""))
        n += new != old[:10]; newest[f.name] = max(newest.get(f.name, ""), new)
        return m[0].replace(f"<lastmod>{old}<", f"<lastmod>{new}<", 1) if new != old[:10] else m[0]
    t = re.sub(r"<url>.*?</url>", fix, f.read_text("utf-8"), flags=re.S)
    if write: f.write_text(t, "utf-8")
t = (site / "sitemap.xml").read_text("utf-8")
for name, d in newest.items(): t = re.sub(rf"({re.escape(name)}</loc>\s*<lastmod>)[^<]*", rf"\g<1>{d}", t)
if write: (site / "sitemap.xml").write_text(t, "utf-8")
print("pages with a newer date:", n, "| index:", newest, "| written" if write else "| dry run")
