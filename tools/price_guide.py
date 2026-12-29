"""Build a price guide page from its approved draft (seo-content/drafts/*-implant-fiyat-rehberi.html), using an existing
article of the same language as the template. Also adds the page to the language sitemap and links it from related blocks
of articles WITHOUT Google traffic. Never touches protected pages. Then run tools/build_llms.py site, and
tools/doctor_review.py site (a rebuilt page loses its reviewing doctor line).
Usage: python3 tools/price_guide.py ro
"""
import html, json, pathlib, re, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent; SITE = ROOT / "site"; BASE = "https://akdenizdental.com"; TODAY = "2026-12-29"
TPL = "can-i-get-dental-implants-after-having-dentures"; IMG = "images/treatments/dental-implant-crown"
CONF = {"ro": dict(draft="2026-12-ro-implant-fiyat-rehberi.html", faq="Întrebări frecvente", alt="Coroană dentară deasupra unui implant",
        links={"Un implant dentar": "dental-implants", "un implant dentar": "dental-implants", "All-on-4": "all-on-4", "All-on-6": "all-on-6", "zirconiul": "zirconium-crowns",
               "echipa noastră": "our-team", "fotografiile înainte și după": "before-after", "Cereți planul de tratament": "contact-us"},
        hre=["ro", "ro-RO", "ro-MD"], up="../", sitelang="ro-RO", crumb=("Acasă", "Blog", "Prețul unui implant dentar în Turcia"),
        related=["all-on-4-aftercare-after-treatment-in-antalya-turkey", "can-i-get-dental-implants-after-having-dentures", "can-you-have-dental-implants-with-gum-disease",
                 "how-long-do-all-on-4-dental-implants-last", "replace-missing-teeth-antalya-turkey", "what-are-screwless-dental-implants-screw-implant-or-bonding",
                 "what-are-the-problems-with-all-on-4-dental-implants", "will-all-on-4-dental-implants-look-natural-in-antalya"])}
L = sys.argv[1]; C = CONF[L]; prot = {x.strip() for x in (ROOT / "seo-content/gsc_protected_pages.txt").read_text("utf-8").splitlines()}
plain = lambda s: re.sub(r"\s+", " ", html.unescape(re.sub("<[^>]+>", " ", s))).strip()
esc = lambda s: html.escape(s, quote=True)
def sub1(rx, rep, t, n=1):
    t, k = re.subn(rx, lambda m: rep(m) if callable(rep) else rep, t, flags=re.S); assert k == n, (rx, k); return t

d = (ROOT / "seo-content/drafts" / C["draft"]).read_text("utf-8")
cell = lambda n: plain(re.search(rf"<th>{n}</th><td[^>]*>(.*?)</td>", d)[1])
slug, title, desc = cell("Adres").split(".com/")[1].split("/", 1)[1], cell("Başlık"), cell("Açıklama"); rel = f"{L}/{slug}"; url = f"{BASE}/{rel}"
x = d.split("Sayfa metni burada başlıyor</p>")[1].split("</main>")[0]
x = re.sub(r'<(p|div) class="tr">.*?</\1>', "", x, flags=re.S); h1 = plain(re.search(r"<h1>(.*?)</h1>", x)[1]); x = re.sub(r"<h1>.*?</h1>", "", x)
x = re.sub(r'<div class="new"><div class="scroll"><table>(.*?)</table></div></div>', r'<div class="table-responsive"><table class="table table-bordered">\1</table></div>', x, flags=re.S)
x = re.sub(r'<div class="new">(.*?)</div>', r"\1", x, flags=re.S); assert 'class="new"' not in x and 'class="tr"' not in x and 'class="wait"' not in x
x = re.sub(r"<a>(.*?)</a>", lambda m: f'<a href="{C["links"][m[1]]}">{m[1]}</a>', x)
body, faq = x.split(f"<h2>{C['faq']}</h2>"); QA = [(plain(q), plain(a)) for q, a in re.findall(r"<h3>(.*?)</h3>\s*<p>(.*?)</p>", faq, re.S)]; assert len(QA) >= 4
body = re.sub(r"\s*(<(?:h2|p|ul|div class=\"table))", r"\n\t\t\t\t\t\t\t\t\t\1", body.strip())

t = (SITE / L / f"{TPL}.html").read_bytes().decode("utf-8").replace("\r\n", "\n"); old = f"{BASE}/{L}/{TPL}"
t = sub1(r"<title>.*?</title>", f"<title>{esc(title)}</title>", t)
t = sub1(r'(?:\t<link rel="alternate" hreflang="[^"]+" href="[^"]+">\n)+', "".join(f'\t<link rel="alternate" hreflang="{h}" href="{url}">\n' for h in C["hre"] + ["x-default"]), t)
t = sub1(r'(<meta name="description" content=")[^"]*', lambda m: m[1] + esc(desc), t); t = sub1(r'(<meta property="og:description"\s+content=")[^"]*', lambda m: m[1] + esc(desc), t)
t = sub1(r'(<meta name="twitter:description" content=")[^"]*', lambda m: m[1] + esc(desc), t); t = sub1(r'(<meta (?:property="og|name="twitter):title" content=")[^"]*', lambda m: m[1] + esc(title), t, 2)
t = sub1(r'\t<meta content="DDS\. Mustafa Akca" name="author" />\n', "", t)       # no named author: nobody has signed this text yet
t = sub1(r'(<meta property="og:image" content=")[^"]*', lambda m: f"{m[1]}{BASE}/{IMG}.jpg", t); t = t.replace(old, url)
clinic = {"@id": f"{BASE}/#clinic"}; image = {"@type": "ImageObject", "contentUrl": f"{BASE}/{IMG}.webp", "url": f"{BASE}/{IMG}.webp", "width": 800, "height": 540, "caption": C["alt"]}
crumbs = [(C["crumb"][0], f"{BASE}/{L}"), (C["crumb"][1], f"{BASE}/{L}/blog"), (C["crumb"][2], url)]
LD = [{"@context": "https://schema.org", "@type": "MedicalWebPage", "@id": url + "#webpage", "url": url, "name": title, "description": desc, "inLanguage": C["sitelang"],
       "isPartOf": {"@type": "WebSite", "@id": f"{BASE}/#website", "name": "Akdeniz Dental Clinic", "url": f"{BASE}/"}, "about": clinic,
       "publisher": {"@type": "Dentist", "@id": f"{BASE}/#clinic", "name": "Akdeniz Dental Clinic", "url": f"{BASE}/"}, "primaryImageOfPage": image, "datePublished": TODAY, "dateModified": TODAY},
      {"@context": "https://schema.org", "@type": "FAQPage", "@id": url + "#faq", "inLanguage": C["sitelang"], "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in QA]},
      {"@context": "https://schema.org", "@type": "BreadcrumbList", "@id": url + "#breadcrumb", "itemListElement": [{"@type": "ListItem", "position": i, "name": n, "item": u} for i, (n, u) in enumerate(crumbs, 1)]}]
t = re.sub(r"\t*<script type=\"application/ld\+json\"[^>]*>.*?</script>\n", "", t, flags=re.S); assert "ld+json" not in t
fit = "<style>@media(max-width:480px){.pbmit-tbar-title{font-size:min(50px,9vw)!important;line-height:1.1!important}}</style>\n"
t = sub1("</head>", "".join('\t<script type="application/ld+json">' + json.dumps(o, ensure_ascii=False) + "</script>\n" for o in LD) + fit + "</head>", t)
t = sub1(r'(<h1 class="pbmit-tbar-title">).*?(</h1>)', lambda m: m[1] + h1 + m[2], t); t = sub1(r'(current-item">).*?(</span>)', lambda m: m[1] + C["crumb"][2] + m[2], t)
t = sub1(r'<figure class="ad-cover">.*?</figure>', f'<figure class="ad-cover"><img src="{C["up"]}{IMG}.webp" srcset="{C["up"]}{IMG}-480.webp 480w, {C["up"]}{IMG}.webp 800w" sizes="(max-width: 600px) 480px, 800px" width="800" height="540" fetchpriority="high" alt="{esc(C["alt"])}" decoding="async"></figure>', t)
t = t.replace('<li class="post-active">', "<li>"); t = re.sub(r'<p class="ad-review".*?</p>\n', "", t)
t = sub1(r'(<div class="pbmit-service-contant">).*?(\n\s*<!-- related:start -->)', lambda m: m[1] + "\n" + body.lstrip("\n") + "\n" + m[2], t)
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
t = sub1(r'(id="adfaq">\n).*?(\t+</div>\n\s*</div></div>\s*</div>\s*</section>)', lambda m: m[1] + "".join(item(i, q, a) for i, (q, a) in enumerate(QA)) + m[2], t)
for fl, code in (("uk", "en"), ("de", "de"), ("pl", "pl"), ("ro", "ro"), ("ru", "ru")):                        # switcher: other languages have no version yet
    if code != L: t = re.sub(rf'href="[^"]*"(\s+class="dropdown-item"><img[^>]*?flag-{fl}\.png)', rf'href="{"/" if code == "en" else "/" + code}"\1', t, flags=re.S)
assert TPL not in t.replace(f'href="{TPL}"', ""), re.findall(r".{60}" + TPL + ".{30}", t)[:3]
(SITE / f"{rel}.html").write_text(t, "utf-8"); print("page", rel, len(QA), "questions")

sm = SITE / f"sitemap-{L}.xml"; s = sm.read_text("utf-8")
if url + "</loc>" not in s:
    links = "".join(f'    <xhtml:link rel="alternate" hreflang="{h}" href="{url}"/>\n' for h in C["hre"] + ["x-default"])
    s = s.replace("</urlset>", f"  <url>\n    <loc>{url}</loc>\n    <lastmod>{TODAY}</lastmod>\n{links}    <image:image><image:loc>{BASE}/{IMG}.webp</image:loc></image:image>\n  </url>\n</urlset>"); sm.write_text(s, "utf-8")
n = 0
for r in C["related"]:
    f = SITE / L / f"{r}.html"; assert f"{L}/{r}" not in prot, r; b = f.read_bytes().decode("utf-8")
    if f'href="{slug}"' in b: continue
    b, k = re.subn(r'(<!-- related:start -->.*?<ul>(\r?\n))(\s*)(<li>)', lambda m: f'{m[1]}{m[3]}<li><a href="{slug}">{h1}</a></li>{m[2]}{m[3]}{m[4]}', b, count=1, flags=re.S); assert k == 1, r
    f.write_bytes(b.encode("utf-8")); n += 1
print("linked from", n)
