"""Builds the six Dutch pilot pages (site/nl/) from seo-content/drafts/nl-pilot-2027-01/{nl.txt,whatsapp.json}
and site/sitemap-nl.xml. Page frame = the English "how to choose a clinic" page with Dutch menu and footer.
The pages have no counterpart in the other languages, so they carry no hreflang and other pages are not changed.
Usage: python3 tools/nl_pages.py site YYYY-MM-DD (date of publishing/last change)"""
import html, json, pathlib, re, sys
from urllib.parse import quote_plus
ROOT, DATE = pathlib.Path(sys.argv[1]), sys.argv[2]; B = "https://akdenizdental.com"
D = ROOT.parent / "seo-content/drafts/nl-pilot-2027-01"
WA = json.loads((D / "whatsapp.json").read_text("utf-8"))
T = (ROOT / "how-to-choose-a-dental-clinic-in-turkey.html").read_text("utf-8").replace("\r\n", "\n")
SHORT = {"nl": "Home", "nl/tandimplantaten-turkije": "Implantaten", "nl/all-on-4-turkije": "All-on-4 en All-on-6", "nl/zirkonia-kronen-turkije": "Kronen en facings",
         "nl/prijzen-tandarts-turkije": "Prijzen", "nl/tandarts-antalya-vakantie": "Vakantie"}
IMG = {"nl": ("treatments/how-to-choose-a-dental-clinic-in-turkey", 533, "Ingang van de kliniek Akdeniz Dental in Antalya"),
       "nl/tandimplantaten-turkije": ("treatments/parts-of-a-dental-implant", 540, "Onderdelen van een tandimplantaat: implantaat, opbouw en kroon"),
       "nl/all-on-4-turkije": ("treatments/all-on-4-dental-implants-diagram", 530, "Vaste brug op vier implantaten in de onderkaak (All-on-4)"),
       "nl/zirkonia-kronen-turkije": ("treatments/zirconia-crown-packages", 533, "Tandtechnicus werkt aan kronen in het laboratorium van Akdeniz Dental"),
       "nl/prijzen-tandarts-turkije": ("treatments/sedation-dentistry", 533, "Wachtruimte, receptie en behandelkamers van Akdeniz Dental in Antalya"),
       "nl/tandarts-antalya-vakantie": ("blog/antalya", 600, "Konyaaltı-strand en de bergen bij Antalya")}
LINK = {"implantaten": "nl/tandimplantaten-turkije", "all-on-4": "nl/all-on-4-turkije", "kronen": "nl/zirkonia-kronen-turkije", "prijzen": "nl/prijzen-tandarts-turkije", "vakantie": "nl/tandarts-antalya-vakantie"}
SRC = '<p>Bronnen: <a href="https://puc.overheid.nl/nza/doc/PUC_816481_22/1/" target="_blank" rel="noopener">Nederlandse Zorgautoriteit, tariefbeschikking tandheelkundige zorg 2027</a> en <a href="https://zoek.officielebekendmakingen.nl/stcrt-2026-24443.pdf" target="_blank" rel="noopener">Staatscourant 2026, 24443</a>.</p>'
E = lambda s: html.escape(s, quote=False); A = lambda s: html.escape(s, quote=True)
il = lambda s: re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", re.sub(r"\[([^\]]+)\]\(([^)]+)\)", lambda m: f'<a href="/{LINK[m[2]]}">{m[1]}</a>', E(s)))
plain = lambda s: re.sub(r"\*\*|\]\([^)]+\)|\[", "", s)
def wa(slug): return f"https://api.whatsapp.com/send/?phone=%2B{WA['phone']}&amp;text={quote_plus(WA['messages'][slug])}&amp;type=phone_number&amp;app_absent=0"
def one(p, a, b, flags=re.S):
    p, n = re.subn(a, lambda m: b, p, flags=flags); assert n == 1, (a[:60], n); return p
def every(p, a, b): assert a in p, a[:60]; return p.replace(a, b)

def parse():
    for blk in (D / "nl.txt").read_text("utf-8").split("=== ")[1:]:
        ls = [x for x in blk.strip().split("\n") if x]; slug = ls[0].split(" | ")[0]; m, o, faq = {}, [], []; i = 1
        while i < len(ls):
            x = ls[i]; k = re.match(r"(title|desc|h1): (.*)", x)
            if k and not o: m[k[1]] = k[2]
            elif x == "@faq":
                f = ls[i + 1:]; faq = [(q[2:], a) for q, a in zip(f[::2], f[1::2])]; assert all(q.startswith("? ") for q in f[::2]); break
            elif x.startswith("@box "):
                h, *r = x[5:].split(" | ")
                o.append(f'<div class="ro-cta"><p class="ro-cta-t">{E(h)}</p><ul class="ro-cta-p">' + "".join("<li>{}: <b>{}</b></li>".format(*map(E, y.split(" = "))) for y in r) +
                         f'</ul><p class="ro-cta-n">Gratis schriftelijk plan. We antwoorden op WhatsApp in het Engels.</p><p class="ro-cta-b"><a class="ro-cta-wa" href="{wa(slug)}" target="_blank" rel="noopener"><span>Stuur je röntgenfoto via WhatsApp</span></a></p></div>')
            elif x.startswith("## "): o.append(f"<h2>{il(x[3:])}</h2>")
            elif x[0] in "|-":
                g = [];
                while i < len(ls) and ls[i][0] == x[0]: g.append(ls[i]); i += 1
                i -= 1
                if x[0] == "-": o.append("<ul>" + "".join(f"<li>{il(y[2:])}</li>" for y in g) + "</ul>")
                else:
                    R = [[c.strip() for c in y.strip()[1:-1].split("|")] for y in g]
                    o.append('<div class="table-responsive"><table class="table table-bordered">' + "".join("<tr>" + "".join(f"<{t}>{il(c)}</{t}>" for c in r) + "</tr>" for r, t in zip(R, ["th"] + ["td"] * len(R))) + "</table></div>")
            else:
                o.append(f"<p>{il(x)}</p>")
                if "(NZa)" in x: o.append(SRC)
            i += 1
        yield slug, m, "\n".join("\t" * 9 + y for y in o), faq

def ld(slug, m, faq, img, h, alt):
    u = f"{B}/{slug}"; pic = f"{B}/images/{img}.webp"
    clinic = {"@type": "Dentist", "@id": B + "/#clinic", "name": "Akdeniz Dental Clinic", "url": B + "/"}
    L = [{"@context": "https://schema.org", "@type": "MedicalWebPage", "@id": u + "#webpage", "url": u, "name": m["title"], "description": m["desc"], "inLanguage": "nl",
          "isPartOf": {"@type": "WebSite", "@id": B + "/#website", "name": "Akdeniz Dental Clinic", "url": B + "/"}, "about": {"@type": "Thing", "name": m["h1"]}, "publisher": clinic,
          "primaryImageOfPage": {"@type": "ImageObject", "contentUrl": pic, "url": pic, "width": 800, "height": h, "caption": alt}, "datePublished": PUB, "dateModified": DATE},
         {"@context": "https://schema.org", "@type": "FAQPage", "@id": u + "#faq", "inLanguage": "nl", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": plain(a)}} for q, a in faq]}]
    if slug != "nl": L.append({"@context": "https://schema.org", "@type": "BreadcrumbList", "@id": u + "#breadcrumb", "itemListElement": [{"@type": "ListItem", "position": n, "name": a, "item": f"{B}/{s}"} for n, (a, s) in enumerate([("Home", "nl"), (SHORT[slug], slug)], 1)]})
    return "\n".join(f'\t<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in L)

def page(slug, m, body, faq):
    p = T; u = f"{B}/{slug}"; img, h, alt = IMG[slug]
    p = one(p, r'<html class="no-js" lang="en">', '<html class="no-js" lang="nl">')
    p = one(p, r'\t<!-- Hreflang -->\n(?:\t<link rel="alternate"[^\n]*\n)+', "")
    p = re.sub(r'\n?<script type="application/ld\+json">.*?</script>', "", p, flags=re.S)
    p = one(p, r'(?=<style>@media\(max-width:480px\))', '<link rel="stylesheet" href="/css/ro-cta.css">\n' + ld(slug, m, faq, img, h, alt) + "\n")
    et = "How to Choose a Dental Clinic in Turkey: 10 Questions"
    p = every(p, et, A(m["title"])); p = re.sub(r'(content=")Ask these 10 questions before you pay[^"]*', lambda k: k[1] + A(m["desc"]), p)
    p = every(p, 'content="Dental Implants" />', 'content="Dentist" />')
    p = every(p, '<meta name="content-language" content="en">', '<meta name="content-language" content="nl">'); p = every(p, 'content="en_GB"', 'content="nl_NL"')
    p = every(p, "https://akdenizdental.com/images/treatments/how-to-choose-a-dental-clinic-in-turkey.jpg", f"{B}/images/{img}.webp")
    p = every(p, "https://akdenizdental.com/how-to-choose-a-dental-clinic-in-turkey", u)
    # menu
    menu = "".join(f'<li><a href="/{s}">{n}</a></li>\n' for s, n in SHORT.items())
    p = one(p, r'(?<=<ul class="navigation clearfix">).*?(?=</ul>\s*</div>\s*</div>\s*</nav>)', "\n" + menu)
    p = one(p, r'<a href="/">\s*<img class="logo-img"', '<a href="/nl"><img class="logo-img"')
    p = one(p, r'https://api\.whatsapp\.com/send/\?phone=%2B905412483562[^"]*', wa(slug))
    p = one(p, r'<img height="27" src="images/flag-uk\.png"[^>]*>\s*<div class="ps-2">\s*<div class="fs-sm dropdown-toggle">EN</div>\s*</div>', '<img height="27" src="images/flag-nl.png" width="27" alt="Nederlandse vlag"><div class="ps-2"><div class="fs-sm dropdown-toggle">NL</div></div>')
    langs = "".join(f'<a href="{l}" class="dropdown-item" hreflang="{c}"><img height="27" src="images/flag-{f}.png" width="27" alt="{n}"> {k} </a>\n'
                    for l, c, f, k, n in (("/", "en", "uk", "EN", "Engels"), ("/de", "de", "de", "DE", "Duits"), ("/pl", "pl", "pl", "PL", "Pools"), ("/ro", "ro", "ro", "RO", "Roemeens"), ("/ru", "ru", "ru", "RU", "Russisch")))
    p = one(p, r'(?<=<div class="dropdown-menu dropdown-menu-end my-1">).*?(?=</div>)', "\n" + langs)
    p = every(p, 'pbmit-right-side d-none d-xl-block', 'pbmit-right-side d-none d-xl-flex align-items-center')
    p = every(p, "Mon to Sat 9:00am to 7:00pm", "Ma t/m za 9.00–19.00 uur"); p = every(p, "Open navigation menu", "Menu openen")
    p = every(p, "Akdeniz Dental Clinic on ", "Akdeniz Dental op ")
    # title bar, side column, picture, text
    p = one(p, r'(?<=<h1 class="pbmit-tbar-title">).*?(?=</h1>)', E(m["h1"]))
    crumb = "" if slug == "nl" else f'\n<span><a href="/nl" class="home"><span>Home</span></a></span>\n<span class="sep">-</span>\n<span><span class="post-root post post-post current-item">{SHORT[slug]}</span></span>\n'
    p = one(p, r'(?<=<div class="pbmit-breadcrumb-inner">).*?(?=</div>)', crumb)
    side = "".join(f'<li{" class=\"post-active\"" if s == slug else ""}><a href="/{s}">{n}</a></li>' for s, n in SHORT.items())
    p = one(p, r'(?<=<aside class="service-sidebar">).*?(?=</aside>\s*</div>\s*<div class="col-lg-9)', f'''
								<aside class="widget post-list"><div class="all-post-list"><ul>{side}</ul></div></aside>
								<aside class="widget post-list"><div class="textwidget"><div class="single-service-contact"><div class="single-service-contact-inner">
									<h2 class="pbmit-title">Heb je een vraag?</h2>
									<p>Schrijf ons gerust. We antwoorden in het Engels. <a href="{wa(slug)}" target="_blank" rel="noopener" class="pbmit-btn pbmit-btn-white"><span>WhatsApp</span></a></p>
								</div></div></div></aside>
							''')
    p = one(p, r'<figure class="ad-cover">.*?</figure>', f'<figure class="ad-cover"><img src="images/{img}.webp" srcset="images/{img}-480.webp 480w, images/{img}.webp 800w" sizes="(max-width: 600px) 480px, 800px" width="800" height="{h}" fetchpriority="high" alt="{A(alt)}" decoding="async"></figure>')
    p = one(p, r'(?<=<div class="pbmit-service-contant">).*?<!-- related:end -->', "\n" + body + "\n")
    items = "".join(f'''
								<div class="accordion-item"><h3 class="accordion-header" id="adfaq-h{n}"><button class="accordion-button{"" if n == 0 else " collapsed"}" type="button" data-bs-toggle="collapse" data-bs-target="#adfaq-c{n}" aria-expanded="{str(n == 0).lower()}" aria-controls="adfaq-c{n}">{E(q)}</button></h3>
									<div id="adfaq-c{n}" class="accordion-collapse collapse{" show" if n == 0 else ""}" aria-labelledby="adfaq-h{n}" data-bs-parent="#adfaq"><div class="accordion-body">{il(a)}</div></div></div>''' for n, (q, a) in enumerate(faq))
    p = one(p, r'(?<=<div class="accordion accordion-style-1" id="adfaq">).*?(?=\n\t{7}</div>\s*</div></div>\s*</div>\s*</section>)', items)
    p = every(p, "Frequently Asked Questions", "Veelgestelde vragen")
    # footer
    for a, b in {'>About Us<': '>Over ons<', 'Address:<a': 'Adres: <a', 'Email: <a': 'E-mail: <a', 'Phone: <a': 'Telefoon: <a', '>COMPANY<': ">Pagina's<", '>Opening Hours<': '>Openingstijden<',
                 'Mon – Tue': 'Ma – di', 'Wed – Thur': 'Wo – do', 'Fri – Sat': 'Vr – za', '>Sunday<': '>Zondag<', '>Closed<': '>Gesloten<', '9:00am – 7:00pm': '9.00 – 19.00', 'All Rights Reserved.': 'Alle rechten voorbehouden.',
                 '<strong>Health Tourism Authorization</strong>': '<strong>Vergunning gezondheidstoerisme</strong>', 'Certificate no.:': 'Certificaatnummer:', 'alt="Online WhatsApp Chat"': 'alt="WhatsApp-chat"',
                 'International Health Tourism Authorization Certificate of Akdeniz Dental, issued by the Turkish Ministry of Health in 2026': 'Vergunning voor internationaal gezondheidstoerisme van Akdeniz Dental, afgegeven door het Turkse ministerie van Volksgezondheid in 2026',
                 "'Hello Elif! Can I get detailed information about treatments? '": json.dumps(WA["messages"][slug], ensure_ascii=False)}.items(): p = every(p, a, b)
    p = one(p, r'<p>Oral and Dental Health Polyclinic provides.*?</p>', '<p>Akdeniz Dental is een tandartskliniek in Muratpaşa, Antalya, met 12 tandartsen en een eigen tandtechnisch laboratorium.</p>')
    foot = "".join(f'<li><a href="/{s}">{n}</a></li>\n' for s, n in SHORT.items()) + "".join(f'<li><a href="/{s}" hreflang="en">{n} (Engels)</a></li>\n' for s, n in (("our-team", "Ons team"), ("clinic-gallery", "Foto's van de kliniek"), ("contact-us", "Contactformulier"), ("editorial-policy", "Hoe we teksten maken")))
    p = one(p, r'(?<=Pagina\'s</p>).*?(?=</div>)', f'\n<div class="textwidget"><ul>\n{foot}</ul>')
    # assets from the site root: the pages live in /nl and /nl/…
    p = re.sub(r'((?:href|src)=")(?=(?:images|css|js|revolution)/)', r"\1/", p); p = p.replace('src="images/', 'src="/images/')
    p = re.sub(r'(srcset=")images/([^"]*?), images/', r"\1/images/\2, /images/", p)
    p = re.sub(r"€ (?=\d)", "€\u00a0", p)
    return p

old = (ROOT / "nl/index.html"); PUB = DATE
if old.exists(): PUB = re.search(r'"datePublished": "([\d-]+)"', old.read_text("utf-8"))[1]
S = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">']
(ROOT / "nl").mkdir(exist_ok=True)
for slug, m, body, faq in parse():
    f = ROOT / ("nl/index.html" if slug == "nl" else slug + ".html"); f.write_text(page(slug, m, body, faq), "utf-8"); print(f)
    S.append(f"  <url>\n    <loc>{B}/{slug}</loc>\n    <lastmod>{DATE}</lastmod>\n    <image:image><image:loc>{B}/images/{IMG[slug][0]}.webp</image:loc></image:image>\n  </url>")
(ROOT / "sitemap-nl.xml").write_text("\n".join(S + ["</urlset>", ""]), "utf-8")
x = (ROOT / "sitemap.xml").read_text("utf-8")
x = re.sub(r"  <sitemap>\s*<loc>[^<]*sitemap-nl\.xml</loc>.*?</sitemap>\n", "", x, flags=re.S)
(ROOT / "sitemap.xml").write_text(x.replace("</sitemapindex>", f"  <sitemap>\n    <loc>{B}/sitemap-nl.xml</loc>\n    <lastmod>{DATE}</lastmod>\n  </sitemap>\n</sitemapindex>"), "utf-8")
