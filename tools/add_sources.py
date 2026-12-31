"""Add a "Sources and further reading" list (+ schema.org citation) to articles from seo-content/sources.json.
Pages with Google traffic (seo-content/gsc_protected_pages.txt) and pages that already cite medical sources are skipped.
Safe to run again: an existing block is replaced. Usage: python3 tools/add_sources.py site [--check]"""
import html, json, pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from page_lang import HIDDEN, content_lang, slug_of
HERE = pathlib.Path(__file__).resolve().parent.parent; ROOT = pathlib.Path(sys.argv[1]); CHECK = "--check" in sys.argv
PROT = {l.strip() for l in (HERE / "seo-content/gsc_protected_pages.txt").read_text("utf-8").splitlines() if l.strip() and l[0] != "#"}
D = json.loads((HERE / "seo-content/sources.json").read_text("utf-8")); DAY = D["checked"]
TEXT = {"de": ("Quellen und weiterführende Literatur", "Die Quellen sind auf Englisch. Sie informieren allgemein über das Thema und ersetzen keine Untersuchung."),
        "pl": ("Źródła i dalsza lektura", "Źródła są w języku angielskim. Zawierają ogólne informacje na ten temat i nie zastępują badania."),
        "ro": ("Surse și lecturi suplimentare", "Sursele sunt în limba engleză. Oferă informații generale despre temă și nu înlocuiesc consultația."),
        "ru": ("Источники и дополнительная литература", "Источники на английском языке. Они дают общую информацию по теме и не заменяют осмотр.")}
SITES = {"pmc.ncbi": "PubMed Central", "pubmed.ncbi": "PubMed", "www.ncbi": "StatPearls, NCBI Bookshelf", "www.fda.gov": "U.S. Food and Drug Administration (FDA)", "www.uclh": "University College London Hospitals, NHS", "111.wales": "NHS 111 Wales"}
MED = re.compile(r'href="https?://[^"]*(?:ncbi\.nlm|fda\.gov|nhs\.uk|mdpi\.com|ada\.org)'); LD = re.compile(r'(<script[^>]*ld\+json[^>]*>)(.*?)(</script>)', re.S); END = "<!-- related:start -->"
site = lambda u: next(n for k, n in SITES.items() if u.startswith("https://" + k)); done = []; skip = []
for f in sorted(ROOT.rglob("*.html")):
    rel = str(f.relative_to(ROOT))[:-5]; keys = D["topics"].get(slug_of(rel)); lang = content_lang(rel)
    if not keys or rel in HIDDEN or lang not in TEXT: continue
    if rel in PROT: skip.append(rel); continue
    raw = f.read_bytes().decode("utf-8"); t = raw.replace("\r\n", "\n"); t = re.sub(r"[ \t]*<!-- sources:start -->.*?<!-- sources:end -->\n", "", t, flags=re.S)
    if MED.search(t): skip.append(rel); continue
    assert t.count(END) == 1, rel
    head, note = TEXT[lang]; src = [D["sources"][k] for k in keys]
    li = "".join(f'\t\t\t\t\t\t\t\t\t\t<li><a href="{s["url"]}" target="_blank" rel="noopener" lang="en">{html.escape(s["title"])}</a> ({site(s["url"])})</li>\n' for s in src)
    block = f'\t\t\t\t\t\t\t\t<!-- sources:start -->\n\t\t\t\t\t\t\t\t<div class="ad-sources mt-5" style="font-size:15px;overflow-wrap:break-word">\n\t\t\t\t\t\t\t\t\t<h2 class="h4">{head}</h2>\n\t\t\t\t\t\t\t\t\t<ul>\n{li}\t\t\t\t\t\t\t\t\t</ul>\n\t\t\t\t\t\t\t\t\t<p>{note}</p>\n\t\t\t\t\t\t\t\t</div>\n\t\t\t\t\t\t\t\t<!-- sources:end -->\n'
    i = t.rindex("\n", 0, t.index(END)) + 1; t = t[:i] + block + t[i:]
    hits = [m for m in LD.finditer(t) if json.loads(m[2]).get("@type") == "MedicalWebPage"]; assert len(hits) == 1, rel
    m = hits[0]; o = json.loads(m[2]); o["citation"] = [{"@type": "CreativeWork", "name": s["title"], "url": s["url"]} for s in src]; o["dateModified"] = max(DAY, o.get("dateModified", DAY))
    t = t[:m.start(2)] + json.dumps(o, ensure_ascii=False) + t[m.end(2):]
    if not CHECK: f.write_bytes((t.replace("\n", "\r\n") if "\r\n" in raw else t).encode("utf-8"))
    done.append(rel)
for sm in ROOT.glob("sitemap-*.xml"):
    s = sm.read_bytes().decode("utf-8")
    for rel in done: s = re.sub(rf"(<loc>https://akdenizdental\.com/{re.escape(rel)}</loc>\s*<lastmod>)[^<]*", rf"\g<1>{DAY}", s)
    if not CHECK: sm.write_bytes(s.encode("utf-8"))
print("added", len(done), "skipped", len(skip)); print("skipped:", [r for r in skip if r not in PROT])
