"""Preview of the dental guide hub page in the real site design. Writes ONLY to the given folder, never to site/.
Content: seo-content/drafts/hub/hub.txt ("+ " lines = planned guides). Usage: python3 tools/guide_hub.py <out dir> <en|tr>"""
import html, pathlib, re, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent; SITE = ROOT / "site"
out, L = pathlib.Path(sys.argv[1]).resolve(), sys.argv[2]; assert SITE not in out.parents and out != SITE and L in ("en", "tr")
src = (ROOT / "seo-content/drafts/hub/hub.txt").read_text("utf-8"); e = lambda s: html.escape(s, quote=True)
T = dict(re.findall(r"^(\w+): (.*)$", re.search(rf"@{L}\n(.*?)(?=\n@)", src, re.S)[1], re.M)); c = 0 if L == "en" else 1
pil = [x.split(" | ") for x in re.search(r"@pillars\n(.*?)\n@topics", src, re.S)[1].split("\n")]; cards = "".join(
    f'<a class="gh-card" href="{p[0]}"><b>{e(p[1 + 2 * c])}</b><span>{e(p[2 + 2 * c])}</span></a>' for p in pil)
nav = secs = ""
for n, b in enumerate(src.split("@topics\n")[1].strip().split("# ")[1:]):
    ls = [x.split(" | ") for x in b.strip().split("\n")]; h = e(ls[0][c]); nav += f'<a href="#g{n}">{h}</a>'
    li = "".join(f'<li class="plan">{e(x[1 + c])} <i>({e(T["planned"])})</i></li>' if x[0] == "+" else f'<li><a href="{x[0]}">{e(x[1 + c])}</a></li>' for x in ls[1:])
    secs += f'<div class="gh-sec" id="g{n}"><h3>{h}</h3><ul>{li}</ul></div>'
CSS = """<style>.gh h2{margin:44px 0 18px;font-size:32px;line-height:1.25}.gh .lead{font-size:20px;line-height:1.6;color:#28303f;max-width:760px}.gh-nav{display:flex;flex-wrap:wrap;gap:10px;margin:26px 0 0}.gh-nav a{border:1px solid #c9d7e6;border-radius:24px;padding:9px 16px;font-size:15px;color:#130947}
.gh-cards{display:grid;grid-template-columns:repeat(3,1fr);gap:18px}.gh-card{background:#f1f6fb;border-radius:14px;padding:22px 24px;display:block}.gh-card b{display:block;font-size:20px;color:#130947}.gh-card span{display:block;margin-top:6px;color:#4d596a;font-size:16px;line-height:1.5}.gh-card:hover b,.gh-nav a:hover,.gh-sec a:hover{color:#1860ae}
.gh-secs{columns:2;column-gap:48px}.gh-sec{break-inside:avoid;padding-bottom:30px;scroll-margin-top:110px}.gh-sec h3{font-size:22px;margin:0 0 10px}.gh-sec ul{list-style:none;margin:0;padding:0}.gh-sec li{border-bottom:1px solid #e3eaf2;padding:11px 0;line-height:1.45;font-size:17px}.gh-sec li a{color:#1860ae}.gh-sec .plan{color:#6b7686}
.gh-cta{background:#130947;border-radius:16px;padding:34px 36px;margin-top:22px}.gh-cta h2{color:#fff;margin:0 0 8px;font-size:27px}.gh-cta p{color:#e2e6f3;max-width:640px}.gh-cta a{display:inline-block;background:#fff;color:#130947;border-radius:28px;padding:12px 26px;font-weight:600}
@media(max-width:991px){.gh-cards{grid-template-columns:1fr 1fr}.gh-secs{columns:1}}@media(max-width:560px){.gh-cards{grid-template-columns:1fr;gap:12px}.gh h2{font-size:26px}.gh .lead{font-size:18px}.gh-cta{padding:26px 22px}.pbmit-tbar-title{font-size:min(50px,9vw)!important;line-height:1.15!important}}</style>"""
body = f"""<section><div class="container gh"><p class="lead">{e(T['intro'])}</p><nav class="gh-nav" aria-label="{e(T['topics'])}">{nav}</nav>
<h2>{e(T['start'])}</h2><div class="gh-cards">{cards}</div><h2>{e(T['topics'])}</h2><div class="gh-secs">{secs}</div>
<div class="gh-cta"><h2>{e(T['cta'])}</h2><p>{e(T['ctatext'])}</p><a href="contact-us">{e(T['button'])}</a></div><p style="margin:22px 0 60px"><a href="editorial-policy">{e(T['reviewed'])}</a></p></div></section>\n"""
t = (SITE / "how-to-choose-a-dental-clinic-in-turkey.html").read_text("utf-8")
def sub1(rx, rep, t):
    t, k = re.subn(rx, lambda m: rep, t, flags=re.S); assert k == 1, (rx, k); return t
t = re.sub(r'\s*<script type="application/ld\+json".*?</script>|\s*<link[^>]*(?:hreflang|canonical)[^>]*>', "", t, flags=re.S)
t = sub1(r"<title>.*?</title>", f"<title>{e(T['title'])}</title><meta name=\"robots\" content=\"noindex\">", t); t = sub1("</head>", CSS + "</head>", t)
t = sub1(r'<h1 class="pbmit-tbar-title">.*?</h1>', f'<h1 class="pbmit-tbar-title">{e(T["h1"])}</h1>', t); t = sub1(r'current-item">.*?</span>', f'current-item">{e(T["name"])}</span>', t)
t = sub1(r'<span>\s*<a title="[^"]*" href="services" class="home"><span>[^<]*</span></a>\s*</span>\s*<span class="sep">[^<]*</span>', "", t) if re.search(r'<span>\s*<a title="[^"]*" href="services" class="home">', t) else t
i, j = t.index("<section>"), t.index('<footer class="footer'); k = t[i:j]; close = k.index("</section>") + 10; mid = k[close:k.index("<!-- FAQ (SEO) -->")]
t = t[:i] + body + mid + t[j:]; (out / f"dental-guides-{L}.html").write_text(t, "utf-8"); print("ok", L, secs.count("<a "), secs.count("plan"))
