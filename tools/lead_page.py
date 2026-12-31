"""Turn old English articles into enquiry pages: short answer, comparison table, contact boxes, links to
treatments, wording fixes, real update date. Content: seo-content/drafts/lead-2027-01/pages.json
Usage: python3 tools/lead_page.py ROOT YYYY-MM-DD [--only slug,slug] [--reviewed slug,slug] [--boxes slug,slug]
--boxes adds only the two contact boxes: text, title, date and sitemap stay as they are.
--reviewed adds the dentist line. Use it ONLY after that dentist has read the final text of that page.
Nothing is written if any expected text is missing. Traffic pages: publish only with the user's approval."""
import html, json, pathlib, re, shutil, sys
from urllib.parse import quote_plus
HERE = pathlib.Path(__file__).resolve().parent.parent; SRC = HERE / "seo-content/drafts/lead-2027-01"
ROOT = pathlib.Path(sys.argv[1]); DAY = sys.argv[2]; BASE = "https://akdenizdental.com/"
opt = lambda n: set(sys.argv[sys.argv.index(n) + 1].split(",")) if n in sys.argv else set()
ONLY, REVIEWED, BOXES = opt("--only"), opt("--reviewed"), opt("--boxes")
load = lambda n: json.loads((SRC / n).read_text("utf-8"))
P = {**load("pages.json"), **load("pages2.json"), **load("pages_b1.json")}  # full text
B = load("boxes.json"); P.update({k: v for k, v in B.items() if k in BOXES or k not in P})  # boxes only, all languages
for k in P:
    if "answer" in P[k] and k in B: P[k] = {**B[k], **P[k]}  # local pages take their box from boxes.json
S = json.loads((HERE / "seo-content/sources.json").read_text("utf-8"))
MON = "January February March April May June July August September October November December".split()
NICE = f"{int(DAY[8:])} {MON[int(DAY[5:7]) - 1]} {DAY[:4]}"
DOC = {"mustafa-akca": ("Dr Mustafa Akça", "Aesthetic Dentist"), "mehmet-onur-merey": ("Dr Mehmet Onur Merey", "Oral & Maxillofacial Surgeon")}
T = {"en": ("Last updated: ", "Medically reviewed by", "Sources and further reading"), "pl": ("Aktualizacja: ", "Weryfikacja medyczna:", "Źródła (w języku angielskim)"),
     "ro": ("Actualizat: ", "Verificare medicală:", "Surse (în limba engleză)"), "de": ("Aktualisiert: ", "Medizinische Prüfung:", "Quellen (auf Englisch)")}
TITLE = {"pl": ("Dr", "lekarz dentysta"), "ro": ("Dr.", "medic dentist"), "de": ("Dr.", "Zahnarzt")}
LD = re.compile(r'(<script[^>]*ld\+json[^>]*>)(.*?)(</script>)', re.S)
rx = lambda s: r"\s+".join(map(re.escape, s.split()))
def sub(t, old, new, slug):
    t, n = re.subn(rx(old), lambda m: new, t); assert n == 1, (slug, n, old[:70]); return t
def box(b, code):
    msg = quote_plus(f"{b['msg']} ({code})")
    li = "".join(f"<li>{l}: <b>{p}</b></li>" for l, p in b["prices"])
    return (f'<div class="ad-lead"><p class="ad-lead-t">{b["title"]}</p><ul>{li}</ul><p class="ad-lead-n">{b["note"]}</p><p class="ad-lead-b">'
            f'<a class="ad-lead-wa" href="https://api.whatsapp.com/send/?phone=%2B{b.get("phone", "905412483562")}&amp;text={msg}&amp;type=phone_number&amp;app_absent=0" target="_blank" rel="noopener">{b["button"]}</a>'
            f'<a class="ad-lead-l" href="{b["link"][0]}">{b["link"][1]}</a></p></div>')
out = {}; dated = []
CSS = '<link rel="stylesheet" href="css/lead-page.css">\n</head>'
for slug, d in P.items():
    if ONLY and slug not in ONLY: continue
    f = ROOT / f"{slug}.html"; raw = f.read_bytes().decode("utf-8"); t = raw.replace("\r\n", "\n")
    if slug not in BOXES:  # full text replaces earlier boxes
        t = re.sub(r"<!-- (lead2?):start -->.*?<!-- \1:end -->\n?", "", t, flags=re.S).replace(CSS, "</head>")
    assert "ad-lead" not in t, slug
    if slug in BOXES or "answer" not in d:
        assert slug in BOXES, (slug, "has boxes only: use --boxes"); assert (ROOT / (d["box"]["link"][0].strip("/") + ".html")).exists(), slug
        a = t.index("<h2", t.index('<div class="pbmit-service-contant">', t.index('<div class="service-details">')))
        t = t[:a] + "<!-- lead:start -->" + box(d["box"], d["code"]) + "<!-- lead:end -->\n" + t[a:]
        e = t.rindex("</section>", 0, t.index("<!-- service Details End -->"))
        for _ in range(5): e = t.rindex("</div>", 0, e)
        t = t[:e] + "<!-- lead2:start -->" + box({**d["box"], "title": d["box2_title"]}, d["code"] + "2") + "<!-- lead2:end -->\n" + t[e:]
        t = t.replace("</head>", CSS.replace("css/", "../css/") if "/" in slug else CSS, 1); out[f] = t.replace("\n", "\r\n") if "\r\n" in raw else t; continue
    if d.get("title"):
        old = html.unescape(re.search(r"<title>(.*?)</title>", t, re.S)[1].strip())
        t = re.sub(r"<title>.*?</title>", lambda m: f"<title>{html.escape(d['title'], quote=False)}</title>", t, count=1, flags=re.S)
        for k in ("og:title", "twitter:title"): t, n = re.subn(rf'(<meta[^>]*"{k}"[^>]*content=")[^"]*', lambda m: m[1] + html.escape(d["title"]), t); assert n == 1, (slug, k, n)
    if d.get("desc"):
        for k in ("description", "og:description", "twitter:description"): t, n = re.subn(rf'(<meta[^>]*"{k}"[^>]*content=")[^"]*', lambda m: m[1] + html.escape(d["desc"]), t); assert n == 1, (slug, k, n)
    lang = slug[:2] if slug[2:3] == "/" else "en"
    if d.get("h1"): t, n = re.subn(r'(<h1[^>]*>).*?(</h1>)', lambda m: m[1] + d["h1"] + m[2], t, flags=re.S); assert n == 1
    for x in d.get("drop", []): t, n = re.subn(r"[ \t]*<p[^>]*>\s*" + rx(x) + r".*?</p>[ \t]*\r?\n?", "", t, flags=re.S); assert n == 1, (slug, n, x)
    for old, new in d.get("all", []): t, n = re.subn(rx(old), lambda m: new, t); assert n, (slug, old)
    for old, new in d["fix"]: t = sub(t, old, new, slug)
    head, rows = d["table"][0], d["table"][1:]
    tb = '<div class="ad-scroll"><table><thead><tr>' + "".join(f"<th>{c}</th>" for c in head) + "</tr></thead><tbody>" + "".join(f"<tr><th>{r[0]}</th>" + "".join(f"<td>{c}</td>" for c in r[1:]) + "</tr>" for r in rows) + "</tbody></table></div>"
    dn, dj = DOC[d["doctor"]]; loc = f'/{lang}/{d["doctor"]}' if lang != "en" else f'/{d["doctor"]}'
    if lang != "en": dn, dj = dn.replace("Dr", TITLE[lang][0], 1), TITLE[lang][1]
    by = T[lang][0] + (NICE if lang == "en" else f"{DAY[8:]}.{DAY[5:7]}.{DAY[:4]}")
    if slug in REVIEWED: by += f' | {T[lang][1]} <a href="{loc}">{dn}</a>, {dj}'
    b1, b2 = (box(d["box"], d["code"]), box({**d["box"], "title": d["box2_title"]}, d["code"] + "2")) if "box" in d else ("", "")
    top = (f'<!-- lead:start --><p class="ad-by">{by}</p><p>{d["answer"]}</p><h2>{d["table_h2"]}</h2>{"<p>" + d["table_p"] + "</p>" if "table_p" in d else ""}{tb}{b1}<div class="ad-guide"><h2>{d["guide_h2"]}</h2><ul>'
           + "".join(f"<li>{x}</li>" for x in d["guide"]) + f'</ul><p>{d["evidence"]}</p></div><!-- lead:end -->')
    end = (f'<!-- lead2:start --><div class="ad-guide"><h2>{d["trip_h2"]}</h2>' + "".join(f"<p>{x}</p>" for x in d["trip"]) + "</div>" + b2
           + '<div class="ad-guide" style="font-size:15px;overflow-wrap:break-word"><h2 class="h4">' + T[lang][2] + '</h2><ul>'
           + "".join(f'<li><a href="{S["sources"][k]["url"]}" target="_blank" rel="noopener">{html.escape(S["sources"][k]["title"])}</a></li>' for k in (d.get("sources") or S["topics"][slug])) + "</ul></div><!-- lead2:end -->")
    a = t.index('<div class="service-details">'); s0 = t.index('<div class="pbmit-service-contant">', a) + len('<div class="pbmit-service-contant">')
    i0 = t.index("<h2", s0); intro = t[s0:i0]
    keep = "".join(re.findall(r"<!-- keep:start -->(.*?)<!-- keep:end -->", intro, re.S))
    t = t[:s0] + "\n" + top + "\n" + keep + t[i0:]
    if "body" in d or "cut_from" in d:  # replace the old text, or drop its end
        e = t.rindex("</section>", 0, t.index("<!-- service Details End -->"))
        for _ in range(5): e = t.rindex("</div>", 0, e)
        i = t.index("<!-- lead:end -->") + 17 if "body" in d else t.index(d["cut_from"]); t = t[:i] + "\n" + d.get("body", "") + t[e:]
    for q, x in d.get("faq", {}).items():  # visible answer and FAQPage must stay equal
        t, n = re.subn(rf'(>\s*{re.escape(q)}</button>.*?<div class="accordion-body">).*?(</div>)', lambda m: m[1] + x + m[2], t, count=1, flags=re.S); assert n == 1, (slug, q)
        t, n = re.subn(rf'("name": {re.escape(json.dumps(q, ensure_ascii=False))},.*?"text": )"(?:[^"\\]|\\.)*"', lambda m: m[1] + json.dumps(x, ensure_ascii=False), t, count=1, flags=re.S); assert n == 1, (slug, q)
    e = t.index("<!-- service Details End -->"); e = t.rindex("</section>", 0, e)
    for _ in range(5): e = t.rindex("</div>", 0, e)  # section > container > row > col > details > content
    assert t.index("<!-- lead:end -->") < e; t = t[:e] + end + "\n" + t[e:]
    t = t.replace("</head>", CSS if lang == "en" else CSS.replace("css/", "../css/"), 1)
    hit = {"b": 0, "w": 0}
    def ld(m):
        o = json.loads(m[2]); ty = o.get("@type")
        if ty == "BlogPosting":
            hit["b"] += 1; o["headline"] = html.unescape(d["h1"]); o["dateModified"] = DAY
            o["author"] = {"@type": "Organization", "name": "Akdeniz Dental Clinic", "url": BASE}
            o["citation"] = [{"@type": "CreativeWork", "name": S["sources"][k]["title"], "url": S["sources"][k]["url"]} for k in (d.get("sources") or S["topics"][slug])]
        elif ty == "WebPage" and o.get("@id", "").endswith("#webpage"):
            hit["w"] += 1; o["dateModified"] = DAY
            if slug in REVIEWED: o["lastReviewed"] = d.get("reviewed_on", DAY); o["reviewedBy"] = {"@type": "Person", "@id": f"{BASE}{d['doctor']}#person", "name": dn, "jobTitle": dj, "url": BASE + loc[1:]}
        else: return m[0]
        return m[1] + "\n" + json.dumps(o, ensure_ascii=False, indent=1) + "\n" + m[3]
    t = LD.sub(ld, t); assert hit == {"b": int(lang == "en"), "w": 1}, (slug, hit)
    for h in re.findall(r'href="([^"]+)"', top + end):
        if not h.startswith("http"): assert (ROOT / (h.strip("/") + ".html")).exists(), (slug, h)
    out[f] = t.replace("\n", "\r\n") if "\r\n" in raw else t; dated.append(f)
for f, t in out.items(): f.write_bytes(t.encode("utf-8"))
shutil.copy(SRC / "lead-page.css", ROOT / "css/lead-page.css")
for f in dated:
    u = f.relative_to(ROOT).with_suffix("").as_posix(); sm = ROOT / f'sitemap-{u[:2] if u[2:3] == "/" else "en"}.xml'; s = sm.read_text("utf-8")
    s, n = re.subn(rf"(<loc>{BASE}{re.escape(u)}</loc>\s*<lastmod>)[^<]*", rf"\g<1>{DAY}", s); assert n == 1, u; sm.write_text(s, "utf-8")
print("pages updated:", len(out), "with dentist line:", sorted(REVIEWED & set(P)))
