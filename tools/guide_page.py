"""Build a guide page from a text file (same format as seo-content/treatments/*.txt) on the layout of the crown package page of that language.
Lines that start with "?? " are facts the clinic has not confirmed: build() refuses them unless draft=True.
Used by tools/sprint4_apply.py. Internal links are written with the English page name and become the page's own address.
"""
import html, json, pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import treatment_cta as c
from page_lang import native
B = "https://akdenizdental.com"; TPL = "zirconia-crown-packages"; LANGS = ["en", "de", "pl", "ro", "ru"]; T = "\t" * 9
HRE = {"en": ["en", "en-GB", "en-IE"], "ru": ["ru", "ru-RU"], "pl": ["pl", "pl-PL"], "de": ["de", "de-DE", "de-AT", "de-CH"], "ro": ["ro", "ro-RO", "ro-MD"]}
UI = {"en": ("Home", "Treatments", "Sources and further reading", "These sources give general information and do not replace an examination.", "Read next", "en-GB"),
      "de": ("Startseite", "Behandlungen", "Quellen und weiterführende Literatur", "Die Quellen informieren allgemein über das Thema und ersetzen keine Untersuchung.", "Das könnte Sie auch interessieren", "de-DE"),
      "pl": ("Strona główna", "Leczenie", "Źródła i dalsza lektura", "Źródła zawierają ogólne informacje na ten temat i nie zastępują badania.", "Przeczytaj również", "pl-PL"),
      "ro": ("Acasă", "Tratamente", "Surse și lecturi suplimentare", "Sursele oferă informații generale despre temă și nu înlocuiesc consultația.", "Citește și", "ro-RO"),
      "ru": ("Главная", "Лечение", "Источники и дополнительная литература", "Источники дают общую информацию по теме и не заменяют осмотр.", "Читайте также", "ru-RU")}
esc = lambda s: html.escape(s, quote=True)
def rel(l, slug): return slug if l == "en" else f"{l}/{slug}"
def parse(path):
    d = {"body": [], "faq": [], "open": []}; ls = [x for x in pathlib.Path(path).read_text("utf-8").split("\n") if x]; d["slug"] = ls[0][4:].strip(); faq = False
    for x in ls[1:]:
        if x.startswith("?? "): x = x[3:]; d["open"].append(x)
        m = re.match(r"(title|desc|h1|menu|alt): (.*)", x)
        if x == "@faq": faq = True
        elif m and not d["body"]: d[m[1]] = m[2]
        elif faq and x.startswith("? "): d["faq"].append([x[2:], ""])
        elif faq: d["faq"][-1][1] = (d["faq"][-1][1] + " " + x).strip()
        else: d["body"].append(x)
    return d
def sub1(rx, v, t, n=1):
    t, k = re.subn(rx, lambda m: v(m) if callable(v) else v, t, flags=re.S); assert k == n, (rx, k); return t
def close(t, i):
    n = 0
    for m in re.finditer(r"<div\b|</div>", t[i:]):
        n += 1 if m[0] != "</div>" else -1
        if n == 0: return i + m.start()
def body(lines, link):
    def inline(s):
        def a(m): return f'<a href="{m[2]}" target="_blank" rel="noopener">{m[1]}</a>' if m[2].startswith("https://") else f'<a href="{link(m[2])}">{m[1]}</a>'
        return re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", re.sub(r"\[([^\]]+)\]\(([^)]+)\)", a, html.escape(s, quote=False)))
    out = []; i = 0
    while i < len(lines):
        x = lines[i]
        if x.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"): rows.append([inline(y.strip()) for y in lines[i].strip("| ").split(" | ")]); i += 1
            assert len({len(r) for r in rows}) == 1, rows
            out.append(T + '<div class="table-responsive"><table class="table table-bordered">' + "".join("<tr>" + "".join(f"<{g}>{y}</{g}>" for y in r) + "</tr>" for g, r in [("th", rows[0])] + [("td", r) for r in rows[1:]]) + "</table></div>"); continue
        if x.startswith("- "):
            li = ""
            while i < len(lines) and lines[i].startswith("- "): li += f"<li>{inline(lines[i][2:])}</li>"; i += 1
            out.append(f'{T}<ul class="mb-3">{li}</ul>'); continue
        out.append(f"{T}<h2>{inline(x[3:])}</h2>" if x.startswith("## ") else f"{T}<p>{inline(x)}</p>"); i += 1
    return "\n".join(out)
def item(k, q, a):
    o = k == 0; t = "\t" * 8
    return (f'{t}<div class="accordion-item">\n{t}\t<h3 class="accordion-header" id="adfaq-h{k}">\n{t}\t\t<button class="accordion-button{"" if o else " collapsed"}" type="button" data-bs-toggle="collapse" data-bs-target="#adfaq-c{k}" aria-expanded="{"true" if o else "false"}" aria-controls="adfaq-c{k}">{esc(q)}</button>\n{t}\t</h3>\n'
            f'{t}\t<div id="adfaq-c{k}" class="accordion-collapse collapse{" show" if o else ""}" aria-labelledby="adfaq-h{k}" data-bs-parent="#adfaq">\n{t}\t\t<div class="accordion-body">{esc(a)}</div>\n{t}\t</div>\n{t}</div>\n')
def hreflang(pages):
    """pages: language -> address without domain. Order as on the other pages; x-default is English."""
    return [(h, f"{B}/{pages[l]}") for l in ("en", "ru", "pl", "de", "ro") if l in pages for h in HRE[l]] + [("x-default", f"{B}/{pages['en']}")]
def head_links(t, pages): return sub1(r'(?:[ \t]*<link rel="alternate" hreflang="[^"]+" href="[^"]+">\r?\n)+', "".join(f'\t<link rel="alternate" hreflang="{h}" href="{u}">\n' for h, u in hreflang(pages)), t)
def switcher(t, l, pages):
    for fl, x in (("uk", "en"), ("de", "de"), ("pl", "pl"), ("ro", "ro"), ("ru", "ru")):
        to = "/" + pages[x] if x in pages else ("/" if x == "en" else f"/{x}")
        if x != l: t = sub1(rf'href="[^"]*"(\s+class="dropdown-item">\s*<img[^>]*?flag-{fl}\.png)', lambda m, to=to: f'href="{to}"{m[1]}', t)
    return t
def sitemap(root, l, pages, day, img):
    f = root / f"sitemap-{l}.xml"; s = f.read_bytes().decode("utf-8"); url = f"{B}/{pages[l]}"; xl = "".join(f'    <xhtml:link rel="alternate" hreflang="{h}" href="{u}"/>\n' for h, u in hreflang(pages))
    if f"<loc>{url}</loc>" in s: s = sub1(rf"(<loc>{re.escape(url)}</loc>\s*<lastmod>[^<]*</lastmod>\n)(?:[ \t]*<xhtml:link[^>]*/>\n)+", lambda m: m[1] + xl, s)
    else: s = s.replace("</urlset>", f"  <url>\n    <loc>{url}</loc>\n    <lastmod>{day}</lastmod>\n{xl}    <image:image><image:loc>{B}/{img}.webp</image:loc></image:image>\n  </url>\n</urlset>")
    f.write_bytes(s.encode("utf-8"))
def build(root, path, l, pages, day, img, size, src, next_, extra=None, box=None, draft=False, about="MedicalProcedure"):
    root = pathlib.Path(root); d = parse(path); extra = extra or {}; up = "" if l == "en" else "../"; W, H = size
    if d["open"] and not draft: raise SystemExit(f"{path}: {len(d['open'])} facts are not confirmed yet")
    addr = lambda key: extra.get((l, key), native(l, key)); rd = lambda p: (root / f"{p}.html").read_bytes().decode("utf-8").replace("\r\n", "\n")
    page = rel(l, d["slug"]); assert pages[l] == page, (pages[l], page); url = f"{B}/{page}"; tpl = native(l, TPL); home, treat, srch, srcn, nexth, sl = UI[l]
    def link(key):
        r = rel(l, addr(key)); assert r in pages.values() or (l, key) in extra or (root / f"{r}.html").exists(), r; return addr(key)
    t = rd(rel(l, tpl)); t = re.sub(r"<!-- (ro-)?cta:start -->.*?<!-- (ro-)?cta:end -->\n?", "", t, flags=re.S)
    t = head_links(t, pages).replace(f'{B}/{rel(l, tpl)}"', f'{url}"'); t = sub1(r"<title>.*?</title>", f"<title>{esc(d['title'])}</title>", t)
    for rx, v in ((r'(<meta\s+name="description"\s+content=")[^"]*', d["desc"]), (r'(<meta\s+property="og:description"\s+content=")[^"]*', d["desc"]), (r'(<meta\s+name="twitter:description"\s+content=")[^"]*', d["desc"]),
                  (r'(<meta\s+property="og:title"\s+content=")[^"]*', d["title"]), (r'(<meta\s+name="twitter:title"\s+content=")[^"]*', d["title"]), (r'(<meta\s+property="og:image"\s+content=")[^"]*', f"{B}/{img}.jpg")): t = sub1(rx, lambda m, v=v: m[1] + esc(v), t)
    im = {"@type": "ImageObject", "contentUrl": f"{B}/{img}.webp", "url": f"{B}/{img}.webp", "width": W, "height": H, "caption": d["alt"]}; hb = B + ("/" if l == "en" else f"/{l}")
    LD = [{"@context": "https://schema.org", "@type": "MedicalWebPage", "@id": url + "#webpage", "url": url, "name": d["title"], "description": d["desc"], "inLanguage": sl,
           "isPartOf": {"@type": "WebSite", "@id": f"{B}/#website", "name": "Akdeniz Dental Clinic", "url": f"{B}/"}, "about": {"@type": about, "name": d["h1"]},
           "publisher": {"@type": "Dentist", "@id": f"{B}/#clinic", "name": "Akdeniz Dental Clinic", "url": f"{B}/"}, "primaryImageOfPage": im, "datePublished": day, "dateModified": day,
           **({"citation": [{"@type": "CreativeWork", "name": n, "url": u} for u, n, _ in src]} if src else {})},
          {"@context": "https://schema.org", "@type": "FAQPage", "@id": url + "#faq", "inLanguage": sl, "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in d["faq"]]},
          {"@context": "https://schema.org", "@type": "BreadcrumbList", "@id": url + "#breadcrumb", "itemListElement": [{"@type": "ListItem", "position": k, "name": n, "item": u} for k, (n, u) in enumerate([(home, hb), (treat, f"{B}/{rel(l, native(l, 'services'))}"), (d["menu"], url)], 1)]}]
    t = re.sub(r"[ \t]*<script type=\"application/ld\+json\"[^>]*>.*?</script>\n?", "", t, flags=re.S); assert "ld+json" not in t
    t = sub1("</head>", "".join('\t<script type="application/ld+json">' + json.dumps(o, ensure_ascii=False) + "</script>\n" for o in LD) + "</head>", t)
    t = sub1(r'(<h1 class="pbmit-tbar-title">).*?(</h1>)', lambda m: m[1] + esc(d["h1"]) + m[2], t); t = sub1(r'(current-item">).*?(</span>)', lambda m: m[1] + d["menu"] + m[2], t)
    t = sub1(r'<figure class="ad-cover">.*?</figure>', f'<figure class="ad-cover"><img src="{up}{img}.webp" srcset="{up}{img}-480.webp 480w, {up}{img}.webp 800w" sizes="(max-width: 600px) 480px, 800px" width="{W}" height="{H}" fetchpriority="high" alt="{esc(d["alt"])}" decoding="async"></figure>', t)
    t = t.replace('<li class="post-active">', "<li>"); t = re.sub(r'<p class="ad-review".*?</p>\n', "", t, flags=re.S)
    t = sub1(r'(<div class="all-post-list">\s*<ul>.*?)(\s*</ul>)', lambda m: m[1] + f'<li class="post-active"><a href="{d["slug"]}">{d["menu"]}</a></li>' + m[2], t); t = switcher(t, l, pages)
    h1 = lambda key: re.sub(r"\s+", " ", re.sub("<[^>]+>", " ", re.search(r"<h1[^>]*>(.*?)</h1>", rd(rel(l, addr(key))), re.S)[1])).strip()
    new = body(d["body"], link) + "\n"
    if src: new += f'{T[1:]}<!-- sources:start -->\n{T[1:]}<div class="ad-sources mt-5" style="font-size:15px;overflow-wrap:break-word"><h2 class="h4">{srch}</h2><ul>' + "".join(f'<li><a href="{u}" target="_blank" rel="noopener"{"" if l == "en" else " lang=\"en\""}>{n}</a> ({s})</li>' for u, n, s in src) + f"</ul><p>{srcn}</p></div>\n{T[1:]}<!-- sources:end -->\n"
    new += f'{T[1:]}<!-- related:start -->\n{T[1:]}<div class="ad-related mt-5"><h3 class="pbmit-title h4">{nexth}</h3>\n{T[1:]}<ul>' + "".join(f'<li><a href="{link(s)}">{h1(s)}</a></li>' for s in next_) + f"</ul></div>\n{T[1:]}<!-- related:end -->\n"
    i = t.index('<div class="pbmit-service-contant">'); j = close(t, i); t = t[:i] + '<div class="pbmit-service-contant">\n' + new + T[1:] + t[j:]
    i = t.index('<div class="accordion accordion-style-1" id="adfaq">'); j = close(t, i); t = t[:i] + '<div class="accordion accordion-style-1" id="adfaq">\n' + "".join(item(k, q, a) for k, (q, a) in enumerate(d["faq"])) + "\t\t\t\t\t\t\t" + t[j:]
    if box: t = c.apply(t, l, c.box(c.CFG[l], box))
    left = [x for x in re.findall(r".{40}" + re.escape(tpl) + ".{20}", t) if f'href="{tpl}"' not in x]; assert not left, left
    (root / f"{page}.html").write_bytes(t.encode("utf-8")); sitemap(root, l, pages, day, img); return page
