"""Sprint 3 (January 2027): build the English implant price guide from seo-content/drafts/price-guide-en.txt and apply the approved texts.
The page is built from site/zirconia-crown-packages.html (same layout). The reviewing doctor line is for Dr Merey, who read this text; remove it if the text changes and he has not read the new one.
Usage: python3 tools/sprint3_apply.py ROOT [YYYY-MM-DD]     (a copy first; `site` only after approval). Safe to run twice.
"""
import datetime, html, json, pathlib, re, subprocess, sys
HERE = pathlib.Path(__file__).resolve().parent.parent; sys.path.insert(0, str(HERE / "tools")); sys.dont_write_bytecode = True
root = pathlib.Path(sys.argv[1]); DAY = sys.argv[2] if len(sys.argv) > 2 else (datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(hours=3)).date().isoformat()
import treatment_cta as c
B = "https://akdenizdental.com"; OLD = "zirconia-crown-packages"; RO = "ro/pret-implant-dentar-turcia"
rd = lambda p: (root / p).read_bytes().decode("utf-8")
def wr(p, t): (root / p).write_bytes(t.encode("utf-8"))
esc = lambda s: html.escape(s, quote=True)
def sub1(rx, v, t, n=1):
    t, k = re.subn(rx, lambda m: v(m) if callable(v) else v, t, flags=re.S); assert k == n, (rx, k); return t
d = {"body": [], "faq": []}; ls = [x for x in (HERE / "seo-content/drafts/price-guide-en.txt").read_text("utf-8").split("\n") if x]; slug = ls[0][4:].strip(); faq = False
for x in ls[1:]:
    m = re.match(r"(title|desc|h1|menu|alt): (.*)", x)
    if x == "@faq": faq = True
    elif m and not d["body"]: d[m[1]] = m[2]
    elif faq and x.startswith("? "): d["faq"].append([x[2:], ""])
    elif faq: d["faq"][-1][1] = (d["faq"][-1][1] + " " + x).strip()
    else: d["body"].append(x)
def inline(s):
    def a(m):
        if m[2].startswith("https://"): return f'<a href="{m[2]}" target="_blank" rel="noopener">{m[1]}</a>'
        assert (root / f"{m[2]}.html").exists(), m[2]; return f'<a href="{m[2]}">{m[1]}</a>'
    return re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", re.sub(r"\[([^\]]+)\]\(([^)]+)\)", a, html.escape(s, quote=False)))
out = []; T = "\t" * 9; i = 0; L = d["body"]
while i < len(L):
    x = L[i]
    if x.startswith("|"):
        rows = []
        while i < len(L) and L[i].startswith("|"): rows.append([inline(y.strip()) for y in L[i].strip("| ").split(" | ")]); i += 1
        assert len({len(r) for r in rows}) == 1, rows
        out.append(T + '<div class="table-responsive"><table class="table table-bordered">' + "".join("<tr>" + "".join(f"<{g}>{y}</{g}>" for y in r) + "</tr>" for g, r in [("th", rows[0])] + [("td", r) for r in rows[1:]]) + "</table></div>"); continue
    if x.startswith("- "):
        li = ""
        while i < len(L) and L[i].startswith("- "): li += f"<li>{inline(L[i][2:])}</li>"; i += 1
        out.append(f"{T}<ul>{li}</ul>"); continue
    out.append(f"{T}<h2>{inline(x[3:])}</h2>" if x.startswith("## ") else f"{T}<p>{inline(x)}</p>"); i += 1
def close(t, i):
    n = 0
    for m in re.finditer(r"<div\b|</div>", t[i:]):
        n += 1 if m[0] != "</div>" else -1
        if n == 0: return i + m.start()
h1 = lambda p: re.sub(r"\s+", " ", re.sub("<[^>]+>", " ", re.search(r"<h1[^>]*>(.*?)</h1>", rd(f"{p}.html"), re.S)[1])).strip()
def item(k, q, a):
    o = k == 0
    return (f'\t\t\t\t\t\t\t\t<div class="accordion-item">\n\t\t\t\t\t\t\t\t\t<h3 class="accordion-header" id="adfaq-h{k}">\n\t\t\t\t\t\t\t\t\t\t<button class="accordion-button{"" if o else " collapsed"}" type="button" data-bs-toggle="collapse" data-bs-target="#adfaq-c{k}" '
            f'aria-expanded="{"true" if o else "false"}" aria-controls="adfaq-c{k}">{esc(q)}</button>\n\t\t\t\t\t\t\t\t\t</h3>\n\t\t\t\t\t\t\t\t\t<div id="adfaq-c{k}" class="accordion-collapse collapse{" show" if o else ""}" aria-labelledby="adfaq-h{k}" data-bs-parent="#adfaq">\n'
            f'\t\t\t\t\t\t\t\t\t\t<div class="accordion-body">{esc(a)}</div>\n\t\t\t\t\t\t\t\t\t</div>\n\t\t\t\t\t\t\t\t</div>\n')
url = f"{B}/{slug}"; img = "images/treatments/dental-implant-crown"; HRE = [("en", url), ("en-GB", url), ("en-IE", url), ("ro", f"{B}/{RO}"), ("ro-RO", f"{B}/{RO}"), ("ro-MD", f"{B}/{RO}"), ("x-default", url)]
t = rd(f"{OLD}.html"); t = re.sub(re.escape(c.A) + ".*?" + re.escape(c.Z) + "\n?", "", t, flags=re.S)
t = sub1(r'(?:[ \t]*<link rel="alternate" hreflang="[^"]+" href="[^"]+">\r?\n)+', "".join(f'\t<link rel="alternate" hreflang="{h}" href="{u}">\n' for h, u in HRE), t)
t = t.replace(f"{B}/{OLD}\"", f"{url}\""); t = sub1(r"<title>.*?</title>", f"<title>{esc(d['title'])}</title>", t)
for rx, v in ((r'(<meta\s+name="description"\s+content=")[^"]*', d["desc"]), (r'(<meta\s+property="og:description"\s+content=")[^"]*', d["desc"]), (r'(<meta\s+name="twitter:description"\s+content=")[^"]*', d["desc"]),
              (r'(<meta\s+property="og:title"\s+content=")[^"]*', d["title"]), (r'(<meta\s+name="twitter:title"\s+content=")[^"]*', d["title"]), (r'(<meta\s+property="og:image"\s+content=")[^"]*', f"{B}/{img}.jpg")):
    t = sub1(rx, lambda m, v=v: m[1] + esc(v), t)
W = ("https://whito.co.uk/dentists/uk-private-dental-price-index/", "UK private dental price index (Whito, 4 December 2026)", "Whito"); SRC = [
    (W[0], "UK private dental price index, December 2026", "Whito"), ("https://www.gdc-uk.org/standards-guidance/information-for-patients-public/going-abroad-for-dental-treatment", "Going abroad for dental treatment", "General Dental Council (GDC), UK"),
    ("https://www.fda.gov/medical-devices/dental-devices/dental-implants-what-you-should-know", "Dental Implants: What You Should Know", "U.S. Food and Drug Administration (FDA)"), ("https://pmc.ncbi.nlm.nih.gov/articles/PMC8780868/", "Smoking and Dental Implants: A Systematic Review and Meta-Analysis", "PubMed Central")]
im = {"@type": "ImageObject", "contentUrl": f"{B}/{img}.webp", "url": f"{B}/{img}.webp", "width": 800, "height": 540, "caption": d["alt"]}
LD = [{"@context": "https://schema.org", "@type": "MedicalWebPage", "@id": url + "#webpage", "url": url, "name": d["title"], "description": d["desc"], "inLanguage": "en-GB",
       "isPartOf": {"@type": "WebSite", "@id": f"{B}/#website", "name": "Akdeniz Dental Clinic", "url": f"{B}/"}, "about": {"@type": "MedicalProcedure", "name": "Dental implants"},
       "publisher": {"@type": "Dentist", "@id": f"{B}/#clinic", "name": "Akdeniz Dental Clinic", "url": f"{B}/"}, "primaryImageOfPage": im, "datePublished": DAY, "dateModified": DAY, "citation": [{"@type": "CreativeWork", "name": n, "url": u} for u, n, _ in SRC]},
      {"@context": "https://schema.org", "@type": "FAQPage", "@id": url + "#faq", "inLanguage": "en-GB", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in d["faq"]]},
      {"@context": "https://schema.org", "@type": "BreadcrumbList", "@id": url + "#breadcrumb", "itemListElement": [{"@type": "ListItem", "position": k, "name": n, "item": u} for k, (n, u) in enumerate([("Home", f"{B}/"), ("Treatments", f"{B}/services"), (d["menu"], url)], 1)]}]
t = re.sub(r"[ \t]*<script type=\"application/ld\+json\"[^>]*>.*?</script>\n?", "", t, flags=re.S); assert "ld+json" not in t
t = sub1("</head>", "".join('\t<script type="application/ld+json">' + json.dumps(o, ensure_ascii=False) + "</script>\n" for o in LD) + "</head>", t)
t = sub1(r'(<h1 class="pbmit-tbar-title">).*?(</h1>)', lambda m: m[1] + esc(d["h1"]) + m[2], t); t = sub1(r'(current-item">).*?(</span>)', lambda m: m[1] + d["menu"] + m[2], t)
t = sub1(r'<figure class="ad-cover">.*?</figure>', f'<figure class="ad-cover"><img src="{img}.webp" srcset="{img}-480.webp 480w, {img}.webp 800w" sizes="(max-width: 600px) 480px, 800px" width="800" height="540" fetchpriority="high" alt="{esc(d["alt"])}" decoding="async"></figure>', t)
t = t.replace('<li class="post-active">', "<li>"); t = re.sub(r'<p class="ad-review".*?</p>\n', "", t, flags=re.S)
t = sub1(r'(<div class="all-post-list">\s*<ul>.*?)(\s*</ul>)', lambda m: m[1] + f'<li class="post-active"><a href="{slug}">{d["menu"]}</a></li>' + m[2], t)
for fl, lk in (("ru", "ru"), ("pl", "pl"), ("de", "de"), ("ro", RO)): t = sub1(rf'href="[^"]*"(\s+class="dropdown-item"><img[^>]*?flag-{fl}\.png)', lambda m, lk=lk: f'href="/{lk}"{m[1]}', t)
NEXT = ["full-mouth-dental-implants", "how-long-after-dental-implants-can-i-eat-normally", "can-you-have-dental-implants-with-gum-disease"]
new = ("\n".join(out) + f'\n{T[1:]}<!-- sources:start -->\n{T[1:]}<div class="ad-sources mt-5" style="font-size:15px;overflow-wrap:break-word"><h2 class="h4">Sources and further reading</h2><ul>' + "".join(f'<li><a href="{u}" target="_blank" rel="noopener">{n}</a> ({s})</li>' for u, n, s in SRC)
       + f'</ul><p>These sources give general information and do not replace an examination.</p></div>\n{T[1:]}<!-- sources:end -->\n{T[1:]}<!-- related:start -->\n{T[1:]}<div class="ad-related mt-5"><h3 class="pbmit-title h4">Read next</h3>\n{T[1:]}<ul>' + "".join(f'<li><a href="{s}">{h1(s)}</a></li>' for s in NEXT) + f'</ul></div>\n{T[1:]}<!-- related:end -->\n')
i = t.index('<div class="pbmit-service-contant">'); j = close(t, i); t = t[:i] + '<div class="pbmit-service-contant">\n' + new + T[1:] + t[j:]
i = t.index('<div class="accordion accordion-style-1" id="adfaq">'); j = close(t, i); t = t[:i] + '<div class="accordion accordion-style-1" id="adfaq">\n' + "".join(item(k, q, a) for k, (q, a) in enumerate(d["faq"])) + "\t\t\t\t\t\t\t" + t[j:]
BOX = ["EN-GUIDE", "Get your exact implant price", "dental implants", [["Single implant", "from €300"], ["All-on-4, one jaw", "from €3,500"], ["All-on-6, one jaw", "from €4,000"]], "free"]
t = c.apply(t, "en", c.box(c.CFG["en"], BOX)); left = [x for x in re.findall(r'.{30}' + OLD + '.{20}', t) if f'href="{OLD}"' not in x]; assert not left, left
# Dr Mehmet Onur Merey read this text (clinic statement, 1 January 2027)
REV = {"@type": "Person", "@id": f"{B}/mehmet-onur-merey#person", "name": "Dr Mehmet Onur Merey", "jobTitle": "Oral & Maxillofacial Surgeon", "url": f"{B}/mehmet-onur-merey"}
t = t.replace('<div class="pbmit-service-contant">\n', f'<div class="pbmit-service-contant">\n{T}<p class="ad-review" style="font-size:15px;margin:0 0 16px">Medically reviewed by <a href="/mehmet-onur-merey" style="text-decoration:underline">Dr Mehmet Onur Merey</a>, Oral &amp; Maxillofacial Surgeon</p>\n', 1)
t = sub1(r'("@type": "MedicalWebPage", )', lambda m: m[1] + '"reviewedBy": ' + json.dumps(REV, ensure_ascii=False) + ', "lastReviewed": "2027-01-01", ', t)
wr(f"{slug}.html", t); print("page", slug, len(d["faq"]), "questions")
# Romanian guide and the sitemaps: the two guides are versions of the same page
r = rd(f"{RO}.html"); wr(f"{RO}.html", sub1(r'(?:[ \t]*<link rel="alternate" hreflang="[^"]+" href="[^"]+">\r?\n)+', "".join(f'\t<link rel="alternate" hreflang="{h}" href="{u}">\n' for h, u in HRE), r) if f'hreflang="en" href="{url}"' not in r else r)
r = rd(f"{RO}.html"); k = re.search(r'href="([^"]*)"\s+class="dropdown-item"><img[^>]*?flag-uk\.png', r)
if k and k[1] != f"/{slug}": wr(f"{RO}.html", r.replace(k[0], k[0].replace(f'href="{k[1]}"', f'href="/{slug}"', 1), 1))
xl = "".join(f'    <xhtml:link rel="alternate" hreflang="{h}" href="{u}"/>\n' for h, u in HRE)
s = rd("sitemap-ro.xml"); s = re.sub(rf"(<loc>{re.escape(B + '/' + RO)}</loc>\s*<lastmod>[^<]*</lastmod>\n)(?:\s*<xhtml:link[^>]*/>\n)+", lambda m: m[1] + xl, s); assert url in s; wr("sitemap-ro.xml", s)
s = rd("sitemap-en.xml")
if f"{url}</loc>" not in s:
    s = s.replace("</urlset>", f"  <url>\n    <loc>{url}</loc>\n    <lastmod>{DAY}</lastmod>\n{xl}    <image:image><image:loc>{B}/{img}.webp</image:loc></image:image>\n  </url>\n</urlset>"); wr("sitemap-en.xml", s)
subprocess.run([sys.executable, str(HERE / "tools/text_swap.py"), str(root), str(HERE / "seo-content/sprint3_2027-01.json")], check=True)
