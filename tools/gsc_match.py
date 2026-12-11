"""Match every URL that gets Google traffic (GSC "Pages" CSV export) against our site.
For each URL: EXISTS (same page in site/), REDIRECT (vercel.json sends it elsewhere -> target), MISSING (would 404).
Also shows whether title/H1 still equal the original live site (first mirror commit 58b48b2).
Read-only. Usage: python3 tools/gsc_match.py Pages_3m.csv [Pages_16m.csv ...]  -> seo-content/gsc_match_report.md
"""
import csv, json, re, sys, html, pathlib, subprocess
ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE, ORIG = ROOT / "site", "58b48b2"
REDIR = {r["source"].strip("/"): r["destination"] for r in json.load(open(ROOT / "vercel.json"))["redirects"]}

RAW = re.compile(r"\.(jpe?g|png|webp|gif|svg|avif|pdf|ico|xml|txt)$", re.I)
def rel_of(url):
    p = re.sub(r"^https?://[^/]+", "", url).split("?")[0].split("#")[0].strip("/")
    if RAW.search(p): return p  # images / PDFs keep their extension
    p = p.removesuffix(".html")
    return p or "index"

def file_of(rel):
    if RAW.search(rel): return (SITE / rel) if (SITE / rel).exists() else None
    for c in (SITE / f"{rel}.html", SITE / rel / "index.html"):
        if c.exists(): return c
    return None

def orig(rel):
    for r in (rel, f"{rel}/index"):
        try: return subprocess.check_output(["git", "-C", str(ROOT), "show", f"{ORIG}:site/{r}.html"], stderr=subprocess.DEVNULL).decode()
        except subprocess.CalledProcessError: pass
    return None

txt = lambda s: re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", s or ""))).strip()
def tag(h, rx):
    m = re.search(rx, h or "", re.S); return txt(m.group(1)) if m else ""

def load(path):
    rows = {}
    for r in csv.reader(open(path, encoding="utf-8-sig")):
        if r and r[0].startswith("http"):
            num = lambda x: int(re.sub(r"[^\d]", "", x) or 0)
            rows[r[0]] = (num(r[1]), num(r[2]) if len(r) > 2 else 0)
    return rows

def main(paths):
    data = {p: load(p) for p in paths}
    urls = sorted({u for d in data.values() for u in d}, key=lambda u: -max(d.get(u, (0, 0))[0] for d in data.values()))
    out = ["| URL | " + " | ".join(f"Tık/Gösterim ({pathlib.Path(p).stem})" for p in paths) + " | Bizde | Title eskisiyle aynı | H1 eskisiyle aynı |",
           "|---" * (len(paths) + 4) + "|"]
    stat = {"EXISTS": 0, "REDIRECT": 0, "MISSING": 0}; miss_click = []
    for u in urls:
        rel = rel_of(u); f = file_of(rel)
        if rel in REDIR: status = f"REDIRECT → {REDIR[rel]}"; stat["REDIRECT"] += 1
        elif f: status = "EXISTS"; stat["EXISTS"] += 1
        else:
            status = "MISSING"; stat["MISSING"] += 1
            if any(d.get(u, (0, 0))[0] > 0 for d in data.values()): miss_click.append(u)
        raw = bool(RAW.search(rel))
        o = None if raw else orig(rel); n = f.read_text("utf-8") if f and not raw else None
        same = lambda rx: "—" if not (o and n) else ("✅" if tag(o, rx) == tag(n, rx) else "❌")
        cols = [f"{d[u][0]}/{d[u][1]}" if u in d else "-" for d in data.values()]
        out.append(f"| {u} | " + " | ".join(cols) + f" | {status} | {same(r'<title>(.*?)</title>')} | {same(r'<h1[^>]*>(.*?)</h1>')} |")
    head = f"# GSC sayfa eşleşmesi\n\nToplam URL: {len(urls)} · Bizde var: {stat['EXISTS']} · Yönleniyor: {stat['REDIRECT']} · Yok: {stat['MISSING']} (tıklaması olan yok: {len(miss_click)})\n\n"
    if miss_click: head += "**Tıklaması olan ama bizde olmayan:** " + ", ".join(miss_click) + "\n\n"
    (ROOT / "seo-content" / "gsc_match_report.md").write_text(head + "\n".join(out) + "\n", "utf-8")
    print(head.strip())

if __name__ == "__main__":
    main(sys.argv[1:])
