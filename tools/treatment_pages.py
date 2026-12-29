"""Build the extra treatment pages (6 topics x 5 languages) from seo-content/treatments/<lang>.txt, add them to the
sitemaps, to the "Treatments" menu of every page and to related blocks of articles WITHOUT Google traffic.
Text format: "## " heading, "- " list, "|" table (first row = header), other lines = paragraph, "? " question after @faq.
No reviewing doctor is shown: add the slug to tools/doctor_review.py only after a dentist has signed the text.
Safe to run again. Then run tools/doctor_review.py site (this script removes the line) and tools/build_llms.py site. Usage: python3 tools/treatment_pages.py"""
import html, json, pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from page_lang import HIDDEN, content_lang, folder_lang, native, slug_of
ROOT = pathlib.Path(__file__).resolve().parent.parent; SITE = ROOT / "site"; BASE = "https://akdenizdental.com"; TODAY = "2026-12-29"
TPL = "can-you-have-dental-implants-with-gum-disease"; LANGS = ["en", "de", "pl", "ro", "ru"]
SLUGS = ["full-mouth-dental-implants", "full-mouth-rehabilitation", "dental-bridges", "sedation-dentistry", "bone-graft-sinus-lift", "zirconia-crown-packages", "how-to-choose-a-dental-clinic-in-turkey"]
UI = {"en": ("Home", "Treatments", "Sources and further reading", "These sources are in English. They give general information and do not replace an examination.", "Read next", "en-GB"),
      "de": ("Startseite", "Behandlungen", "Quellen und weiterführende Literatur", "Die Quellen sind auf Englisch. Sie informieren allgemein über das Thema und ersetzen keine Untersuchung.", "Das könnte Sie auch interessieren", "de-DE"),
      "pl": ("Strona główna", "Leczenie", "Źródła i dalsza lektura", "Źródła są w języku angielskim. Zawierają ogólne informacje na ten temat i nie zastępują badania.", "Przeczytaj również", "pl-PL"),
      "ro": ("Acasă", "Tratamente", "Surse și lecturi suplimentare", "Sursele sunt în limba engleză. Oferă informații generale despre temă și nu înlocuiesc consultația.", "Citește și", "ro-RO"),
      "ru": ("Главная", "Лечение", "Источники и дополнительная литература", "Источники на английском языке. Они дают общую информацию по теме и не заменяют осмотр.", "Читайте также", "ru-RU")}
P = lambda n: f"https://pmc.ncbi.nlm.nih.gov/articles/PMC{n}/"; M = lambda n: f"https://pubmed.ncbi.nlm.nih.gov/{n}/"
FDA = ("Dental Implants: What You Should Know", "https://www.fda.gov/medical-devices/dental-devices/dental-implants-what-you-should-know")
SRC = {SLUGS[0]: [("Number of implants placed for complete-arch fixed prostheses: A systematic review and meta-analysis", M(30328199)), ("Smoking and Dental Implants: A Systematic Review and Meta-Analysis", P(8780868)), FDA],
       SLUGS[1]: [("Rehabilitation Strategies and Occlusal Vertical Dimension Considerations in the Management of Worn Dentitions: Consensus Statement From SSRD, SEPES, and PROSEC Conference on Minimally Invasive Restorations", M(39931975)), ("Importance of an Evaluation Phase When Increasing the Occlusal Vertical Dimension: A Systematic Review", P(12076109)), ("Onlays/partial crowns versus full crowns in restoring posterior teeth: a systematic review and meta-analysis", M(36411462))],
       SLUGS[2]: [("Comparison of survival and complication rates of tooth-supported fixed dental prostheses (FDPs) and implant-supported FDPs and single crowns (SCs)", M(17594374)), ("A systematic review of the survival and complication rates of implant-supported fixed dental prostheses (FDPs) after a mean observation period of at least 5 years", M(23062125))],
       SLUGS[3]: [("Effect of conscious sedation use on anxiety reduction, and patient and surgeon satisfaction in dental implant surgeries: A systematic review and meta-analysis", M(35403382)), ("Effectiveness and safety of oral sedation in adult patients undergoing dental procedures: a systematic review", P(7839856)), ("Current methods of sedation in dental patients - a systematic review of the literature", P(5005095))],
       SLUGS[4]: [("Effects of Maxillary Sinus Augmentation on Endosseous Dental Implant Survival: A Systematic Review and Meta-Analysis", M(41815628)), ("Survival rate of dental implant placed using various maxillary sinus floor elevation techniques: A systematic review and meta-analysis", P(9416960)), ("Maxillary Sinus Floor Augmentation: a Review of Selected Treatment Modalities", P(5676313)), ("Smoking and Dental Implants: A Systematic Review and Meta-Analysis", P(8780868))]}
SRC[SLUGS[5]] = [("All-ceramic or metal-ceramic tooth-supported fixed dental prostheses? A systematic review of the survival and complication rates. Part I: Single crowns", M(25842099)), ("Onlays/partial crowns versus full crowns in restoring posterior teeth: a systematic review and meta-analysis", M(36411462))]
SRC[SLUGS[6]] = [("Going abroad for dental treatment", "https://www.gdc-uk.org/standards-guidance/information-for-patients-public/going-abroad-for-dental-treatment"), FDA]
SITES = {"www.gdc-uk.org": "General Dental Council (GDC), UK", "pmc.ncbi": "PubMed Central", "pubmed.ncbi": "PubMed", "www.fda.gov": "U.S. Food and Drug Administration (FDA)"}
NEXT = {SLUGS[0]: ["will-all-on-4-dental-implants-look-natural-in-antalya", "how-long-do-all-on-4-dental-implants-last", "can-i-get-dental-implants-after-having-dentures"],
        SLUGS[1]: ["inlay-onlay-vs-crown", "how-many-times-can-a-crown-be-replaced", "veneers-vs-crowns"],
        SLUGS[2]: ["replace-missing-teeth-antalya-turkey", "how-many-times-can-a-crown-be-replaced", "dental-implant-removal"],
        SLUGS[3]: ["kill-tooth-pain-nerve-in-3-seconds-permanently", "all-on-4-aftercare-after-treatment-in-antalya-turkey", "how-long-after-dental-implants-can-i-eat-normally"],
        SLUGS[4]: ["can-you-have-dental-implants-with-gum-disease", "what-are-the-problems-with-all-on-4-dental-implants", "will-a-sinus-infection-cause-a-toothache"]}
NEXT[SLUGS[5]] = ["inlay-onlay-vs-crown", "veneers-vs-crowns", "how-many-times-can-a-crown-be-replaced"]
NEXT[SLUGS[6]] = ["replace-missing-teeth-antalya-turkey", "what-are-the-problems-with-all-on-4-dental-implants", "how-long-after-dental-implants-can-i-eat-normally"]
MENU = SLUGS[:4]; prot = {x.strip() for x in (ROOT / "seo-content/gsc_protected_pages.txt").read_text("utf-8").splitlines()}
esc = lambda s: html.escape(s, quote=True)
def sub1(rx, rep, t, n=1):
    t, k = re.subn(rx, lambda m: rep(m) if callable(rep) else rep, t, flags=re.S); assert k == n, (rx, k); return t
def rel_of(l, s): return s if l == "en" else f"{l}/{native(l, s)}"
def swap(t, slug):                                                # template address -> page address in every language
    for x in LANGS[1:]: t = t.replace(native(x, TPL), native(x, slug))
    return t.replace(TPL, slug)
def parse(l):
    out = {}
    for b in (ROOT / f"seo-content/treatments/{l}.txt").read_text("utf-8").split("=== ")[1:]:
        ls = [x for x in b.strip().split("\n") if x]; d = {"body": [], "faq": []}; slug = ls[0].strip(); faq = False
        for x in ls[1:]:
            m = re.match(r"(title|desc|h1|menu|alt): (.*)", x)
            if x == "@faq": faq = True
            elif m and not d["body"]: d[m[1]] = m[2]
            elif faq and x.startswith("? "): d["faq"].append([x[2:], ""])
            elif faq: d["faq"][-1][1] = (d["faq"][-1][1] + " " + x).strip()
            else: d["body"].append(x)
        assert len(d["faq"]) >= 5 and all(a for _, a in d["faq"]); out[slug] = d
    assert list(out) == SLUGS, list(out); return out
def inline(s, l):
    def a(m):
        r = rel_of(l, m[2]); assert m[2] in SLUGS or (SITE / f"{r}.html").exists(), r; return f'<a href="{native(l, m[2])}">{m[1]}</a>'
    return re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", re.sub(r"\[([^\]]+)\]\(([^)]+)\)", a, html.escape(s, quote=False)))
def body(lines, l):
    out = []; i = 0; T = "\t" * 9
    while i < len(lines):
        x = lines[i]
        if x.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"): rows.append([inline(c.strip(), l) for c in lines[i].strip("| ").split(" | ")]); i += 1
            assert len({len(r) for r in rows}) == 1, rows
            tr = "".join("<tr>" + "".join(f"<{g}>{c}</{g}>" for c in r) + "</tr>" for g, r in [("th", rows[0])] + [("td", r) for r in rows[1:]])
            out.append(f'{T}<div class="table-responsive"><table class="table table-bordered">{tr}</table></div>'); continue
        if x.startswith("- "):
            li = ""
            while i < len(lines) and lines[i].startswith("- "): li += f"<li>{inline(lines[i][2:], l)}</li>"; i += 1
            out.append(f"{T}<ul>{li}</ul>"); continue
        out.append(f"{T}<h2>{inline(x[3:], l)}</h2>" if x.startswith("## ") else f"{T}<p>{inline(x, l)}</p>"); i += 1
    return "\n".join(out)
def close(t, i):                                                  # index of the </div> closing the <div> that starts at i
    n = 0
    for m in re.finditer(r"<div\b|</div>", t[i:]):
        n += 1 if m[0] != "</div>" else -1
        if n == 0: return i + m.start()
def h1_of(l, s): return re.sub(r"\s+", " ", re.sub("<[^>]+>", " ", re.search(r"<h1[^>]*>(.*?)</h1>", (SITE / f"{rel_of(l, s)}.html").read_text("utf-8"), re.S)[1])).strip()
def item(i, q, a):
    o = i == 0
    return f'''								<div class="accordion-item">
									<h3 class="accordion-header" id="adfaq-h{i}">
										<button class="accordion-button{'' if o else ' collapsed'}" type="button" data-bs-toggle="collapse" data-bs-target="#adfaq-c{i}" aria-expanded="{'true' if o else 'false'}" aria-controls="adfaq-c{i}">{esc(q)}</button>
									</h3>
									<div id="adfaq-c{i}" class="accordion-collapse collapse{' show' if o else ''}" aria-labelledby="adfaq-h{i}" data-bs-parent="#adfaq">
										<div class="accordion-body">{esc(a)}</div>
									</div>
								</div>
'''
C = {l: parse(l) for l in LANGS}

for l in LANGS:                                                   # 1. pages
    home, treat, srch, srcn, nexth, sl = UI[l]; up = "" if l == "en" else "../"
    tpl = (SITE / f"{rel_of(l, TPL)}.html").read_bytes().decode("utf-8").replace("\r\n", "\n")
    for slug in SLUGS:
        d = C[l][slug]; rel = rel_of(l, slug); url = f"{BASE}/{rel}"; img = f"images/treatments/{slug}"; t = swap(tpl, slug)
        t = sub1(r"<title>.*?</title>", f"<title>{esc(d['title'])}</title>", t)
        for rx, v in ((r'(<meta\s+name="description"\s+content=")[^"]*', d["desc"]), (r'(<meta\s+property="og:description"\s+content=")[^"]*', d["desc"]), (r'(<meta\s+name="twitter:description"\s+content=")[^"]*', d["desc"]),
                      (r'(<meta\s+property="og:title"\s+content=")[^"]*', d["title"]), (r'(<meta\s+name="twitter:title"\s+content=")[^"]*', d["title"]), (r'(<meta\s+property="og:image"\s+content=")[^"]*', f"{BASE}/{img}.jpg")):
            t = sub1(rx, lambda m: m[1] + esc(v), t)
        t = re.sub(r'[ \t]*<meta[^>]*name="(?:author|keywords)"[^>]*>\n', "", t)
        cid = {"@id": f"{BASE}/#clinic"}; W, H = 800, 533
        image = {"@type": "ImageObject", "contentUrl": f"{BASE}/{img}.webp", "url": f"{BASE}/{img}.webp", "width": W, "height": H, "caption": d["alt"]}
        hb = BASE + ("/" if l == "en" else f"/{l}")
        LD = [{"@context": "https://schema.org", "@type": "MedicalWebPage", "@id": url + "#webpage", "url": url, "name": d["title"], "description": d["desc"], "inLanguage": sl,
               "isPartOf": {"@type": "WebSite", "@id": f"{BASE}/#website", "name": "Akdeniz Dental Clinic", "url": f"{BASE}/"}, "about": {"@type": "Thing" if slug == SLUGS[6] else "MedicalProcedure", "name": d["h1"]},
               "publisher": {"@type": "Dentist", "@id": f"{BASE}/#clinic", "name": "Akdeniz Dental Clinic", "url": f"{BASE}/"}, "primaryImageOfPage": image, "datePublished": TODAY, "dateModified": TODAY,
               "citation": [{"@type": "CreativeWork", "name": n, "url": u} for n, u in SRC[slug]]},
              {"@context": "https://schema.org", "@type": "FAQPage", "@id": url + "#faq", "inLanguage": sl, "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in d["faq"]]},
              {"@context": "https://schema.org", "@type": "BreadcrumbList", "@id": url + "#breadcrumb", "itemListElement": [{"@type": "ListItem", "position": i, "name": n, "item": u} for i, (n, u) in enumerate([(home, hb), (treat, f"{BASE}/{rel_of(l, 'services')}"), (d["menu"], url)], 1)]}]
        t = re.sub(r"[ \t]*<script type=\"application/ld\+json\"[^>]*>.*?</script>\n?", "", t, flags=re.S); assert "ld+json" not in t
        fit = "<style>@media(max-width:480px){.pbmit-tbar-title{font-size:min(50px,9vw)!important;line-height:1.1!important}}</style>\n"
        t = sub1("</head>", "".join('\t<script type="application/ld+json">' + json.dumps(o, ensure_ascii=False) + "</script>\n" for o in LD) + fit + "</head>", t)
        t = sub1(r'(<h1 class="pbmit-tbar-title">).*?(</h1>)', lambda m: m[1] + esc(d["h1"]) + m[2], t)
        t = sub1(r'(current-item">).*?(</span>)', lambda m: m[1] + d["menu"] + m[2], t)
        t = sub1(r'<a title="[^"]*" href="blog" class="home"><span>[^<]*</span></a>', f'<a title="{treat}" href="services" class="home"><span>{treat}</span></a>', t)
        t = sub1(r'<figure class="ad-cover">.*?</figure>', f'<figure class="ad-cover"><img src="{up}{img}.webp" srcset="{up}{img}-480.webp 480w, {up}{img}.webp 800w" sizes="(max-width: 600px) 480px, 800px" width="{W}" height="{H}" fetchpriority="high" alt="{esc(d["alt"])}" decoding="async"></figure>', t)
        t = t.replace('<li class="post-active">', "<li>"); t = re.sub(r'<p class="ad-review".*?</p>\n', "", t)
        side = "".join(f'<li{" class=\"post-active\"" if s == slug else ""}><a href="{native(l, s)}">{C[l][s]["menu"]}</a></li>' for s in SLUGS)
        t = sub1(r'(<div class="all-post-list">\s*<ul>.*?)(\s*</ul>)', lambda m: m[1] + side + m[2], t)
        li = "".join(f'<li><a href="{u}" target="_blank" rel="noopener"{"" if l == "en" else " lang=\"en\""}>{html.escape(n)}</a> ({next(v for k, v in SITES.items() if u.startswith("https://" + k))})</li>' for n, u in SRC[slug])
        rl = "".join(f'<li><a href="{native(l, s)}">{h1_of(l, s)}</a></li>' for s in NEXT[slug])
        new = (body(d["body"], l) + f'\n\t\t\t\t\t\t\t\t<!-- sources:start -->\n\t\t\t\t\t\t\t\t<div class="ad-sources mt-5" style="font-size:15px;overflow-wrap:break-word"><h2 class="h4">{srch}</h2><ul>{li}</ul><p>{srcn}</p></div>\n\t\t\t\t\t\t\t\t<!-- sources:end -->'
               + f'\n\t\t\t\t\t\t\t\t<!-- related:start -->\n\t\t\t\t\t\t\t\t<div class="ad-related mt-5"><h3 class="pbmit-title h4">{nexth}</h3>\n\t\t\t\t\t\t\t\t<ul>{rl}</ul></div>\n\t\t\t\t\t\t\t\t<!-- related:end -->\n')
        i = t.index('<div class="pbmit-service-contant">'); j = close(t, i); t = t[:i] + '<div class="pbmit-service-contant">\n' + new + "\t\t\t\t\t\t\t\t" + t[j:]
        i = re.search(r'<div class="accordion accordion-style-1" id="adfaq">', t).start(); j = close(t, i)
        t = t[:i] + '<div class="accordion accordion-style-1" id="adfaq">\n' + "".join(item(k, q, a) for k, (q, a) in enumerate(d["faq"])) + "\t\t\t\t\t\t\t" + t[j:]
        (SITE / f"{rel}.html").write_text(t, "utf-8")
    sm = SITE / f"sitemap-{l}.xml"; s = sm.read_text("utf-8")      # 2. sitemap (same alternates as the template's entry)
    entry = re.search(r"  <url>\s*<loc>" + re.escape(f"{BASE}/{rel_of(l, TPL)}") + r"</loc>.*?</url>\n?", s, re.S)[0]
    for slug in SLUGS:
        if f"/{rel_of(l, slug)}</loc>" in s: continue
        e = re.sub(r"\s*<image:image>.*?</image:image>", "", swap(entry, slug), flags=re.S); e = re.sub(r"<lastmod>[^<]*", f"<lastmod>{TODAY}", e)
        e = e.replace("</url>", f"  <image:image><image:loc>{BASE}/images/treatments/{slug}.webp</image:loc></image:image>\n  </url>", 1); s = s.replace("</urlset>", e.rstrip("\n") + "\n</urlset>")
    sm.write_text(s, "utf-8")

n = miss = 0; bad = []                                            # 3. menu on every page: two links before All-on-4, two before Blog (or at the end)
for f in sorted(SITE.rglob("*.html")):
    raw = f.read_bytes().decode("utf-8"); rel = str(f.relative_to(SITE))[:-5]; l = content_lang(rel); nl = "\r\n" if "\r\n" in raw else "\n"
    m = re.search(r'<a href="[^"]*services(?:\.html)?">[^<]*</a>\s*<ul>(.*?)</ul>', raw, re.S)
    if not m: bad.append(rel); continue
    if native(l, SLUGS[0]) in m[1]: continue
    items = list(re.finditer(r"[ \t]*<li>\s*<a href=\"([^\"]*)\">.*?</li>", m[1], re.S)); hr = [x[1].rsplit("/", 1)[-1] for x in items]
    if "all-on-4" not in hr or "e-max" not in hr: bad.append(rel); continue
    a = items[hr.index("all-on-4")]; pre = a[1][:-len("all-on-4")]; ind = re.match(r"[ \t]*", a[0])[0]; e = items[hr.index("e-max")]
    mk = lambda ss: "".join(f'{ind}<li><a href="{pre}{native(l, s)}">{C[l][s]["menu"]}</a></li>{nl}' for s in ss)
    sub = m[1]; tail = nl + mk(MENU[2:]).rstrip("\r\n"); sub = sub[:e.end()] + tail + sub[e.end():]; sub = sub[:a.start()] + mk(MENU[:2]) + sub[a.start():]
    raw = raw[:m.start(1)] + sub + raw[m.end(1):]; f.write_bytes(raw.encode("utf-8")); n += 1
print("menu added", n, "not changed", bad)

k = 0                                                             # 4. links from articles without Google traffic
FROM = {}
for s, v in NEXT.items():
    for a in v: FROM.setdefault(a, [s])
for s in SLUGS[5:]:
    for a in NEXT[s]:
        if s not in FROM.setdefault(a, []): FROM[a].append(s)
for f in sorted(SITE.rglob("*.html")):
    rel = str(f.relative_to(SITE))[:-5]; l = content_lang(rel)
    if rel in prot or rel in HIDDEN or l != folder_lang(rel): continue
    for s in FROM.get(slug_of(rel), []):
        b = f.read_bytes().decode("utf-8"); r = re.search(r"<!-- related:start -->.*?<!-- related:end -->", b, re.S)
        if not r or f'href="{native(l, s)}"' in r[0]: continue
        x, c = re.subn(r"(<ul>(\r?\n))(\s*)(<li>)", lambda m: f'{m[1]}{m[3]}<li><a href="{native(l, s)}">{esc(C[l][s]["h1"])}</a></li>{m[2]}{m[3]}{m[4]}', r[0], count=1)
        if c: f.write_bytes((b[:r.start()] + x + b[r.end():]).encode("utf-8")); k += 1
print("linked from articles", k)
