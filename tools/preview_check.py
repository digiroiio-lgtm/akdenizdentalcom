"""Go-live safety check: open every URL Google knows (GSC "Pages" CSV exports) on a deployed copy of the new site,
follow redirects hop by hop, and compare title / H1 / H2 with the live akdenizdental.com. Also checks that every
sitemap URL answers 200 without a redirect and has a self canonical.
Read-only. Writes seo-content/preview_check_report.md.

Usage: python3 tools/preview_check.py <preview base url> <cookie header or ''> Pages_16m.csv [Pages_28d.csv ...]
(protected Vercel previews: open a share link once and pass the _vercel_jwt cookie as "name=value")
"""
import csv, json, re, sys, pathlib, collections, urllib.request, urllib.error, urllib.parse, concurrent.futures as cf
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import gsc_protect as g
from page_lang import HIDDEN

ROOT = pathlib.Path(__file__).resolve().parent.parent
LIVE = "https://akdenizdental.com"
PREVIEW, COOKIE, CSVS = sys.argv[1].rstrip("/"), sys.argv[2], sys.argv[3:]
REDIR = {r["source"]: r["destination"] for r in json.load(open(ROOT / "vercel.json"))["redirects"]}
RAW = re.compile(r"\.(jpe?g|png|webp|gif|svg|pdf)$", re.I)
# heading differences that are on purpose (see TODO.md / seo-content reports)
INTENTIONAL_H2 = {"Tooh shade categories: VITA scale as tooth shade chart", "TREATMENTS", "Working Time", "BLOGS",
                  "Зубные имплантаты All-on-4: революционный подход к полному восстановлению полости рта!"}
INTENTIONAL_H1 = {"Лечение", "All-on-4 Zahnimplantate im Ausland, Türkei, Antalya"}  # live H1 in the wrong language
INTENTIONAL_TITLE = {"/pl/what-are-screwless-dental-implants-screw-implant-or-bonding"}  # live title was generic English

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a, **k): return None
opener = urllib.request.build_opener(NoRedirect)

def get(base, path, cookie=""):
    req = urllib.request.Request(base + path, headers={"User-Agent": "Mozilla/5.0 (golive-check)", **({"Cookie": cookie} if cookie else {})})
    try:
        r = opener.open(req, timeout=40); return r.status, r.headers.get("Location"), r.read()
    except urllib.error.HTTPError as e:
        return e.code, e.headers.get("Location"), e.read() if e.code < 300 or e.code >= 400 else b""
    except Exception as e:
        return 0, None, str(e).encode()

def follow(base, path, cookie=""):
    hops, cur = [], path
    for _ in range(6):
        st, loc, body = get(base, cur, cookie)
        hops.append((st, cur))
        if st in (301, 302, 307, 308) and loc:
            nxt = urllib.parse.urlparse(loc)
            cur = nxt.path + (("?" + nxt.query) if nxt.query else "")
            continue
        return hops, body
    return hops, b""

def heads(body):
    h = body.decode("utf-8", "replace")
    t = g.txt(g.title(h) or ""); m = g.h1(h)
    return h, t, g.txt(m.group(2)) if m else None, [g.txt(x.group(2)) for x in g.h2s(h)]

# ---- URLs from GSC ----
gsc = collections.OrderedDict()
for i, p in enumerate(CSVS):
    for r in list(csv.reader(open(p, encoding="utf-8-sig")))[1:]:
        if not r or not r[0].startswith("http"): continue
        path = urllib.parse.urlparse(r[0]).path or "/"
        d = gsc.setdefault(path, [0, 0, 0])
        if i == 0: d[0] += int(r[1]); d[1] += int(r[2])
        else: d[2] += int(r[1])

def check(path):
    hops, body = follow(PREVIEW, path, COOKIE)
    final_st, final_path = hops[-1]
    res = dict(path=path, hops=hops, final=final_path, status=final_st, problems=[], notes=[])
    if final_st != 200: res["problems"].append(f"son durum {final_st}")
    redirects = [h for h in hops[:-1]]
    exp = REDIR.get(path.rstrip("/") or "/")
    if exp and final_path.rstrip("/") != exp.rstrip("/"): res["problems"].append(f"beklenen hedef {exp}")
    if len(redirects) > 1: res["notes"].append(f"{len(redirects)} adımlı yönlendirme")
    if final_st == 200 and not RAW.search(path):
        h, t, h1, h2 = heads(body)
        if re.search(r'name="robots"[^>]*noindex', h) and final_path.strip("/") not in HIDDEN:
            res["problems"].append("noindex")
        lhops, lbody = follow(LIVE, path)
        if lhops[-1][0] == 200:
            _, lt, lh1, lh2 = heads(lbody)
            lang = final_path.strip("/").split("/")[0]
            lang = lang if lang in ("pl", "de", "ro", "ru") else "en"
            en = lang == "en"  # non-EN live titles were the generic English text: new localized titles are intended
            if en and final_path not in INTENTIONAL_TITLE and lt != t: res["problems"].append(f"title farklı: canlı={lt!r} yeni={t!r}")
            if lh1 and lh1 != h1 and lh1 not in INTENTIONAL_H1: res["problems"].append(f"H1 farklı: canlı={lh1!r} yeni={h1!r}")
            miss = [x for x in lh2 if x not in h2 and len(x) <= 120 and x not in INTENTIONAL_H2 and x not in g.FOOTER]
            if miss and lang in ("en", "pl"):
                res["problems"].append(f"canlıdaki H2 yok: {miss[:3]}")
            elif miss: res["notes"].append(f"canlıdaki H2 yok (DE/RO/RU): {miss[:3]}")
        else:
            res["notes"].append(f"canlıda {lhops[-1][0]}")
    return res

with cf.ThreadPoolExecutor(8) as ex: results = list(ex.map(check, gsc))

# ---- sitemaps ----
sm_problems, sm_count = [], 0
st, _, idx = get(PREVIEW, "/sitemap.xml", COOKIE)
subs = [urllib.parse.urlparse(u).path for u in re.findall(r"<loc>([^<]+)</loc>", idx.decode())]
locs = []
for s in subs:
    _, _, b = get(PREVIEW, s, COOKIE); locs += [urllib.parse.urlparse(u).path or "/" for u in re.findall(r"<loc>([^<]+)</loc>", b.decode())]
def sm_check(path):
    st, loc, body = get(PREVIEW, path, COOKIE)
    if st != 200: return f"{path}: {st} {loc or ''}"
    can = re.findall(r'<link rel="canonical" href="([^"]+)"', body.decode("utf-8", "replace"))
    if can != [LIVE + (path if path != "/" else "/")]: return f"{path}: canonical {can}"
with cf.ThreadPoolExecutor(8) as ex:
    for r in ex.map(sm_check, locs):
        sm_count += 1
        if r: sm_problems.append(r)

# ---- report ----
bad = [r for r in results if r["problems"]]
clicked_bad = [r for r in bad if gsc[r["path"]][0] > 0 or gsc[r["path"]][2] > 0]
redir = [r for r in results if len(r["hops"]) > 1]
lines = ["# Canlıya geçiş öncesi test sitesi kontrolü", "",
         f"Test sitesi: {PREVIEW}", "",
         "| Kontrol | Sonuç |", "|---|---|",
         f"| Google'da görünen adres | {len(results)} |",
         f"| Sorunsuz | {len(results) - len(bad)} |",
         f"| Sorunlu | {len(bad)} (tık alan: {len(clicked_bad)}) |",
         f"| Yönlendirilen | {len(redir)} |",
         f"| Site haritasındaki adres | {sm_count} (sorunlu: {len(sm_problems)}) |", ""]
if bad:
    lines += ["## Sorunlu adresler", "", "| Adres | Tık 16 ay | Tık 28 gün | Sorun |", "|---|---|---|---|"]
    for r in sorted(bad, key=lambda r: -gsc[r["path"]][0]):
        lines.append(f"| {r['path']} | {gsc[r['path']][0]} | {gsc[r['path']][2]} | {'; '.join(r['problems'])} |")
    lines.append("")
if sm_problems: lines += ["## Site haritası sorunları", ""] + [f"- {x}" for x in sm_problems] + [""]
lines += ["## Yönlendirmeler", "", "| Adres | Tık 16 ay | Zincir | Not |", "|---|---|---|---|"]
for r in sorted(redir, key=lambda r: -gsc[r["path"]][0]):
    chain = " → ".join(f"{p} ({s})" for s, p in r["hops"])
    lines.append(f"| {r['path']} | {gsc[r['path']][0]} | {chain} | {'; '.join(r['notes'])} |")
notes = [r for r in results if r["notes"] and len(r["hops"]) == 1]
if notes:
    lines += ["", "## Notlar (sorun değil)", ""] + [f"- {r['path']}: {'; '.join(r['notes'])}" for r in notes]
(ROOT / "seo-content" / "preview_check_report.md").write_text("\n".join(lines) + "\n", "utf-8")
print(json.dumps({"urls": len(results), "problems": len(bad), "clicked_problems": len(clicked_bad), "redirected": len(redir),
                  "sitemap_urls": sm_count, "sitemap_problems": len(sm_problems)}, ensure_ascii=False))
for r in bad[:30]: print(r["path"], gsc[r["path"]], r["problems"], [h[0] for h in r["hops"]])
for x in sm_problems[:20]: print("SM", x)
