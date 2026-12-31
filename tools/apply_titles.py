"""Write the approved page titles and H1 texts of seo-content/titles_2027-01.json into the pages.
Usage: python3 tools/apply_titles.py ROOT GROUP      GROUP: jan4 or jan29 (a copy first; `site` only on the agreed day)
Changes only <title>, og:title, twitter:title, the H1 and the same text in JSON-LD (name, headline).
Nothing is written if a page no longer has the expected old text. Running it twice is safe.
Afterwards: build_llms.py site, sitemap_lastmod.py site DAY --write.
"""
import html, json, pathlib, re, sys
ROOT, GROUP = pathlib.Path(sys.argv[1]), sys.argv[2]
HERE = pathlib.Path(__file__).resolve().parent.parent
rows = [r for r in json.loads((HERE / "seo-content/titles_2027-01.json").read_text("utf-8")) if r["group"] == GROUP]
assert rows, f"no rows in group {GROUP}"
plain = lambda s: re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", s))).strip()
LD = re.compile(r"(<script[^>]*ld\+json[^>]*>)(.*?)(</script>)", re.S)
H2_AS_H1 = {"pl/our-history": '<h2 class="pbmit-title">KLINIKA AKDENIZ DENTAL</h2>'}  # page without an H1

def in_ld(t, old, new):  # the same text as "name" or "headline"
    def fix(m):
        body = re.sub(r'("(?:name|headline)"\s*:\s*)("(?:[^"\\]|\\.)*")',
                      lambda k: k[1] + json.dumps(new, ensure_ascii=False) if plain(json.loads(k[2])) == old else k[0], m[2])
        json.loads(body); return m[1] + body + m[3]
    return LD.sub(fix, t)

out, errors, done = {}, [], 0
for r in rows:
    f = ROOT / f'{r["page"]}.html'
    t = out.get(f) or f.read_bytes().decode("utf-8"); old, new = r["old"], r["new"]
    pat = r"(<title>)(.*?)(</title>)" if r["field"] == "title" else r"(<h1\b[^>]*>)(.*?)(</h1>)"
    m = re.search(pat, t, re.S); now = plain(m[2]) if m else ""
    if now == new: done += 1; continue
    if now != old: errors.append((r["no"], r["page"], r["field"], now)); continue
    if r["field"] == "title":
        t = t[:m.start()] + m[1] + html.escape(new, quote=False) + m[3] + t[m.end():]
        for k in ("og:title", "twitter:title"):
            t, n = re.subn(rf'(<meta[^>]*"{k}"[^>]*content=")([^"]*)', lambda x: x[1] + html.escape(new), t)
            if n != 1: errors.append((r["no"], r["page"], k, n))
        t = in_ld(t, old, new)
    elif m:
        t = t[:m.start()] + m[1] + html.escape(new, quote=False) + m[3] + t[m.end():]
        if "| Akdeniz Dental" in old: t = in_ld(t, old, new)  # clinic name inside the article name
    else:
        h2 = H2_AS_H1[r["page"]]
        if t.count(h2) != 1: errors.append((r["no"], r["page"], "h2", t.count(h2))); continue
        t = t.replace(h2, h2.replace("<h2", "<h1").replace("</h2>", "</h1>").replace("KLINIKA AKDENIZ DENTAL", html.escape(new, quote=False)))
    out[f] = t
if errors: sys.exit("nothing written, unexpected text: " + "; ".join(map(str, errors)))
for f, t in out.items(): f.write_bytes(t.encode("utf-8"))
print(f"{GROUP}: {len(rows)} texts, {len(out)} pages written, {done} already done")
