"""Compare Search Console page clicks before and after the move, page by page (read-only, no site change).
Old and new addresses are joined through the redirects in vercel.json. "No data" is kept apart from "0 clicks".
Clicks are compared per day, so a 7-day export can be set against a 28-day one. A drop is only called a drop
when it is over 20% AND larger than normal day-to-day chance; small pages are marked "az veri".
Days with more than 4x the median clicks (12-13 November 2026: 1,401 clicks in two days, not normal traffic) are
reported, and the site total is compared by the median day. For a clean page-by-page start, export a period without
them (14 November - 27 December 2026).
Usage: python3 tools/traffic_compare.py BEFORE_DIR AFTER_DIR OUT.html
Each folder is an unzipped Search Console export (the Pages CSV and Grafik.csv / Chart.csv).
"""
import csv, html, json, math, pathlib, re, statistics, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from gsc_match import RAW, ROOT, rel_of
REDIR = {r["source"].strip("/"): r["destination"] for r in json.load(open(ROOT / "vercel.json"))["redirects"]}
PROTECTED = {l.strip() for l in open(ROOT / "seo-content/gsc_protected_pages.txt") if l.strip() and l[0] != "#"}
GROUPS = json.load(open(ROOT / "seo-content/change_groups.json", encoding="utf-8"))
num = lambda x: float(re.sub(r"[^\d.]", "", x.replace(",", ".")) or 0)

def final(url):
    rel = rel_of(url)
    for _ in range(5):
        if rel not in REDIR: break
        rel = rel_of(REDIR[rel])
    rel = rel.removesuffix("/index")
    return f"{rel}/index" if rel in ("de", "pl", "ro", "ru") else rel

def load(d):
    rows, raw, days = {}, 0, None
    for f in sorted(pathlib.Path(d).glob("*.csv")):
        R = list(csv.reader(open(f, encoding="utf-8-sig")))
        if len(R) > 1 and R[1][0].startswith("http"):
            for r in R[1:]:
                c, i, p = int(num(r[1])), int(num(r[2])), num(r[4]); raw += c
                x = rows.setdefault(final(r[0]), [0, 0, 0.0]); x[0] += c; x[1] += i; x[2] += p * i
        elif len(R) > 1 and re.match(r"\d{4}-\d\d-\d\d$", R[1][0]):
            q = sorted((r[0], int(num(r[1]))) for r in R[1:]); med = statistics.median(c for _, c in q)
            days = (len(q), q[0][0], q[-1][0], sum(c for _, c in q), med, [x for x in q if x[1] > 4 * max(med, 5)])
    if not rows or not days: sys.exit(f"{d}: page CSV or daily chart CSV missing")
    assert sum(r[0] for r in rows.values()) == raw, "click total lost while joining addresses"
    return rows, days, raw

def verdict(b, a, db, da):
    if b is None: return "yeni", None
    exp = b[0] * da / db
    if a is None: return ("raporda yok" if exp >= 3 else "az veri"), None
    ch = (a[0] - exp) / exp if exp else None
    noise = 2 * math.sqrt(a[0] + exp * da / db) if exp or a[0] else 0
    if abs(a[0] - exp) <= noise or exp < 3: return ("normal" if exp >= 20 else "az veri"), ch
    return ("DÜŞÜŞ" if ch < -.2 else "artış" if ch > .2 else "normal"), ch

def main(bd, ad, out):
    (B, (nb, b0, b1, tb, mb, sb), rb), (A, (na, a0, a1, ta, ma, sa), ra) = load(bd), load(ad)
    pages = sorted((set(A) | set(B)), key=lambda p: -(B.get(p, [0])[0]))
    rows = [(p, B.get(p), A.get(p), *verdict(B.get(p), A.get(p), nb, na)) for p in pages if not RAW.search(p)]
    pos = lambda x: f"{x[2]/x[1]:.1f}" if x and x[1] else "–"
    def table(sel):
        t = "<table><tr><th>Sayfa<th>Önce, günde<th>Şimdi, günde<th>Değişim<th>Sıra önce → şimdi<th>Sonuç</tr>"
        for p, b, a, v, ch in sel:
            t += (f"<tr class={'bad' if v in ('DÜŞÜŞ','raporda yok') else 'ok'}><td>/{html.escape(p)}{' 🔒' if p in PROTECTED else ''}<td>{f'{b[0]/nb:.2f}' if b else 'veri yok'}"
                  f"<td>{f'{a[0]/na:.2f}' if a else 'veri yok'}<td>{'–' if ch is None else f'{ch:+.0%}'}<td>{pos(b)} → {pos(a)}<td>{v}</tr>")
        return t + "</table>"
    tot = ma / mb - 1 if mb else 0
    H = ["<!doctype html><html lang=tr><meta charset=utf-8><meta name=viewport content='width=device-width,initial-scale=1'><title>Trafik karşılaştırması</title>"
         "<style>body{font:16px/1.5 system-ui;margin:24px auto;max-width:980px;padding:0 16px;color:#1c2530;background:#fff}table{border-collapse:collapse;width:100%;font-size:14px;display:block;overflow-x:auto}td,th{border-bottom:1px solid #dde3ea;padding:6px 8px;text-align:left}.bad td{background:#fdecea}</style>",
         f"<h1>Trafik karşılaştırması</h1><p>Önce: {b0} – {b1} ({nb} gün). Şimdi: {a0} – {a1} ({na} gün).</p>",
         f"<p><b>Tüm site, normal bir günde tıklama: {mb:.0f} → {ma:.0f} ({tot:+.0%})</b></p>",
         "<p>🔒 = trafik alan, korunan sayfa. “Veri yok”, Google raporunda satır yok demektir; sıfır tıklama demek değildir. “Az veri”, sayı küçük olduğu için hüküm verilemez demektir. Search Console dosyası en fazla 1.000 sayfa gösterir.</p>"]
    if a0 < "2026-12-28": H.append("<p><b>Not:</b> Bu dönem taşınmadan önceki günleri de içeriyor (taşınma 28 Aralık 2026).</p>")
    for n, sp in (("Önceki", sb), ("Şimdiki", sa)):
        if sp: H.append(f"<p><b>Dikkat:</b> {n} dönemde olağan dışı günler var ({', '.join(f'{d}: {c} tıklama' for d, c in sp)}). Sayfa tablosundaki ortalamalar bu günlerden etkilenir.</p>")
    bad = [r for r in rows if r[3] in ("DÜŞÜŞ", "raporda yok")]
    H += [f"<h2>Önce bakılacaklar ({len(bad)})</h2>", table(bad) if bad else "<p>Yok.</p>"]
    for name, g in GROUPS.items():
        s = [r for r in rows if r[0] in set(g)]; b = sum(r[1][0] for r in s if r[1]) / nb; a = sum(r[2][0] for r in s if r[2]) / na
        H += [f"<h2>{html.escape(name)}</h2><p>{len(s)} / {len(g)} sayfa raporda var. Günde {b:.1f} → {a:.1f}{f' ({a/b-1:+.0%})' if b else ''}</p>", table(s[:40])]
    H += [f"<h2>Bütün sayfalar ({len(rows)})</h2>", table(rows)]
    open(out, "w", encoding="utf-8").write("\n".join(H))
    print(f"before {nb}d pages-sum {rb} chart {tb}; after {na}d pages-sum {ra} chart {ta}; median day {mb} -> {ma} ({tot:+.1%}); unusual days {sb + sa}; rows {len(rows)}; flagged {len(bad)}")
    for r in bad[:15]: print(r[3], r[0], r[1][0], r[2] and r[2][0])

if __name__ == "__main__": main(*sys.argv[1:4])
