"""Price + WhatsApp box on the EN/DE/PL/RU treatment pages (RO has its own: ro_cta.py). Texts: seo-content/treatment_cta.json.
Two boxes per page: after the first paragraph and before the FAQ (or at the end of the page content). Title, H1, H2, text unchanged.
The button text sits in a <span>: GTM's "All Elements" trigger then sees no address, so one tap = one conversion.
Safe to run again. Usage: python3 tools/treatment_cta.py FOLDER   (a copy first; `site` only after approval)
"""
import json, pathlib, re, sys
from html import escape
from urllib.parse import quote_plus
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from page_lang import native
ROOT = pathlib.Path(__file__).resolve().parent.parent
CFG = json.loads((ROOT / "seo-content/treatment_cta.json").read_text("utf-8"))
A, Z = "<!-- cta:start -->", "<!-- cta:end -->"
IMG = A + "<style>.pbmit-service-single>img{height:auto}</style>" + Z + "\n"  # the top picture was stretched (3.5x on phones)
RO = ["dental-implants", "all-on-4", "all-on-6", "zirconium-crowns", "e-max", "hollywood-smile"]  # box exists, picture fix only
MORE = [f"{l}/{p}" for l in ("pl", "ro", "de") for p in ("b1-tooth-shade", "dental-implant-removal", "all-on-4-dental-implants-abroad")]  # picture fix only
FAQ = '<section class="section-lgt ad-faq" id="faq">'

def box(L, p):
    code, title, subject, prices, note = p
    msg = quote_plus(f"{L['hi']} {subject}. ({code})")
    li = "".join(f"<li>{escape(a)}: <b>{b}</b></li>" for a, b in prices)
    return (f'<div class="ro-cta"><p class="ro-cta-t">{escape(title)}</p><ul class="ro-cta-p">{li}</ul><p class="ro-cta-n">{escape(L[note])}</p>'
            f'<p class="ro-cta-b"><a class="ro-cta-wa" href="https://api.whatsapp.com/send/?phone=%2B{L["phone"]}&amp;text={msg}&amp;type=phone_number&amp;app_absent=0" '
            f'target="_blank" rel="noopener"><span>{L["button"]}</span></a><a class="ro-cta-l" href="{L["form"][0]}">{L["form"][1]}</a></p></div>')

def apply(t, lang, b):
    css = f'<link rel="stylesheet" href="{"" if lang == "en" else "../"}css/ro-cta.css">\n'
    t = re.sub(re.escape(A) + ".*?" + re.escape(Z) + "\n?", "", t, flags=re.S).replace(css, "")
    i = t.find("pbmit-service-contant")
    if i < 0: i = t.index('class="service-details"')
    m = next(m for m in re.compile(r"<p\b[^>]*>(.*?)</p>", re.S).finditer(t, i) if len(re.sub(r"<[^>]+>|\s+", " ", m[1]).strip()) > 40)
    t = t[:m.end()] + A + b + Z + "\n" + t[m.end():]
    end = f'{A}<div class="container">{b}</div>{Z}\n'
    if FAQ in t: t = t.replace(FAQ, end + FAQ, 1)
    else:
        j = t.rindex("</section>", 0, t.index("<footer")) + 10; t = t[:j] + end + t[j:]
    return t.replace("</head>", css + IMG + "</head>", 1)

if __name__ == "__main__":
    n = 0
    for lang, L in CFG.items():
        for slug, p in L["pages"].items():
            f = pathlib.Path(sys.argv[1]) / ((slug if lang == "en" else f"{lang}/{native(lang, slug)}") + ".html")
            f.write_bytes(apply(f.read_bytes().decode("utf-8"), lang, box(L, p)).encode("utf-8")); n += 1
    for x in [f"ro/{s}" for s in RO] + MORE:
        lang, slug = x.split("/"); f = pathlib.Path(sys.argv[1]) / f"{lang}/{native(lang, slug)}.html"
        t = f.read_bytes().decode("utf-8").replace(IMG, ""); f.write_bytes(t.replace("</head>", IMG + "</head>", 1).encode("utf-8")); n += 1
    print("pages:", n)
