"""Replace approved sentences in pages: visible text, meta tags and JSON-LD alike.
Usage: python3 tools/text_swap.py ROOT seo-content/FILE.json     rows: page, old, new, count (how often old must occur)
Spaces, line breaks and &nbsp; in the page do not matter. Nothing is written if any count differs. Safe to run twice.
"""
import json, pathlib, re, sys
ROOT, rows = pathlib.Path(sys.argv[1]), json.loads(pathlib.Path(sys.argv[2]).read_text("utf-8"))
rx = lambda s: re.compile(r"(?:\s|\u00a0|&nbsp;)+".join(map(re.escape, s.split())))
out, errors, done = {}, [], 0
for r in rows:
    f = ROOT / f'{r["page"]}.html'; t = out.get(f) or f.read_bytes().decode("utf-8")
    if " ".join(r["old"].split()) in " ".join(r["new"].split()) and rx(r["new"]).search(t): done += 1; continue  # text was inserted before
    n = len(rx(r["old"]).findall(t))
    if n == 0 and (not r["new"] or len(rx(r["new"]).findall(t)) >= r["count"]): done += 1; continue
    if n != r["count"]: errors.append((r["page"], n, r["count"], r["old"][:60])); continue
    out[f] = rx(r["old"]).sub(lambda m: r["new"], t)
if errors: sys.exit("nothing written: " + "; ".join(map(str, errors)))
for f, t in out.items():
    for x in re.findall(r"<script[^>]*ld\+json[^>]*>(.*?)</script>", t, re.S): json.loads(x)
    f.write_bytes(t.encode("utf-8"))
print(f"{len(rows)} sentences, {len(out)} pages written, {done} already done")
