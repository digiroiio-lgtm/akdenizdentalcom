"""One HTML file to read the pages of a new-language pilot (Turkish and the new language) and basic checks.
Usage: python3 tools/pilot_preview.py <draft dir> <lang> <out.html> "<intro html>" """
import html, pathlib, re, sys
d, L, out, intro = pathlib.Path(sys.argv[1]), sys.argv[2], pathlib.Path(sys.argv[3]), sys.argv[4]
il = lambda s: re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<span class="lk">\1</span>', html.escape(s, quote=False)))
WA = {"tr": "Röntgeninizi WhatsApp'tan gönderin", "nl": "Stuur je röntgenfoto via WhatsApp", "pt": "Envie a sua radiografia pelo WhatsApp", "es": "Envía tu radiografía por WhatsApp"}
NAME = {"nl": "Felemenkçe", "pt": "Portekizce", "es": "İspanyolca"}[L]; FAQ = {"tr": "Sık sorulan sorular", "nl": "Veelgestelde vragen", "pt": "Perguntas frequentes", "es": "Preguntas frecuentes"}
def parse(l):
    P = []
    for b in (d / f"{l}.txt").read_text("utf-8").split("=== ")[1:]:
        ls = [x for x in b.strip().split("\n") if x]; slug, code = ls[0].split(" | "); m = {}; o = []; i = 1; faq = 0
        while i < len(ls):
            x = ls[i]; k = re.match(r"(title|desc|h1): (.*)", x)
            if k and not o: m[k[1]] = k[2]
            elif x == "@faq": o.append("<h3>" + FAQ[l] + "</h3>")
            elif x.startswith("@box "):
                h, *r = x[5:].split(" | "); o.append(f'<div class="box"><b>{h}</b>' + "".join("<div><span>{}</span><strong>{}</strong></div>".format(*y.split(" = ")) for y in r) + f'<em>{WA[l]}</em><small>{code}</small></div>')
            elif x.startswith("? "): faq += 1; o.append(f"<p><b>{il(x[2:])}</b></p>")
            elif x.startswith("## "): o.append(f"<h3>{il(x[3:])}</h3>")
            elif x[0] in "|-":
                c = x[0]; g = []
                while i < len(ls) and ls[i].startswith(c): g.append(ls[i]); i += 1
                i -= 1
                if c == "-": o.append("<ul>" + "".join(f"<li>{il(y[2:])}</li>" for y in g) + "</ul>")
                else:
                    R = [[q.strip() for q in y.strip()[1:-1].split("|")] for y in g]; assert len({len(r) for r in R}) == 1, R
                    o.append('<div class="t"><table>' + "".join("<tr>" + "".join(f"<{'td' if n else 'th'}>{il(q)}</{'td' if n else 'th'}>" for q in r) + "</tr>" for n, r in enumerate(R)) + "</table></div>")
            else: o.append(f"<p>{il(x)}</p>")
            i += 1
        assert faq >= 4 and len(m) == 3; P.append((slug, code, m, "".join(o), b))
    return P
A, B = parse("tr"), parse(L); assert [x[:2] for x in A] == [x[:2] for x in B]
num = lambda b: sorted(re.findall(r"\d[\d.,–]*\d|\d", re.sub(r"title:.*|desc:.*|h1:.*", "", b)))
S = []
for n, (a, b) in enumerate(zip(A, B), 1):
    e = lambda t: set(re.findall(r"€ ?([\d.,–]+\d)", t)) | set(re.findall(r"([\d.,–]+\d) ?€", t))
    print(b[0], "title", len(b[2]["title"]), "desc", len(b[2]["desc"]), "words", len(re.sub("<[^>]+>", " ", b[3]).split()), "price diff", e(a[4]) ^ e(b[4]))
    g = lambda p: f'<div class="g"><i>akdenizdental.com/{p[0]}</i><b>{html.escape(p[2]["title"])}</b><span>{html.escape(p[2]["desc"])}</span></div><h2>{html.escape(p[2]["h1"])}</h2>{p[3]}'
    S.append(f'<details{" open" if n == 1 else ""}><summary>{n}. {html.escape(a[2]["h1"])}</summary>{g(a)}<details class="in"><summary>Yayınlanacak {NAME} metin</summary><div lang="{L}">{g(b)}</div></details></details>')
css = "body{font:16px/1.6 system-ui,sans-serif;max-width:820px;margin:auto;padding:20px;color:#222;background:#fff}h1,h2,h3{color:#14305c;line-height:1.3}summary{font-weight:700;font-size:18px;cursor:pointer;padding:14px 0;color:#14305c}details{border-top:1px solid #ccd}.in{background:#f5f8fc;padding:0 14px;margin:20px 0}.t{overflow-x:auto}table{border-collapse:collapse;width:100%}td,th{border:1px solid #ccd;padding:8px;text-align:left}th{background:#eef3fa}.lk{color:#1a56b0;text-decoration:underline}.g{border:1px solid #dde;border-radius:8px;padding:12px;margin:12px 0}.g *{display:block}.g i{font-style:normal;font-size:13px;color:#555;overflow-wrap:anywhere}.g b{color:#1a0dab;font-size:18px}.box{border:2px solid #14305c;border-radius:12px;padding:16px;margin:18px 0}.box>b{display:block;font-size:18px;margin-bottom:6px}.box div{display:flex;justify-content:space-between;gap:12px;border-bottom:1px solid #dde;padding:6px 0}.box strong{white-space:nowrap}.box em{display:block;background:#0f6b3f;color:#fff;font-style:normal;font-weight:700;text-align:center;border-radius:8px;padding:12px;margin-top:14px}.box small{display:block;text-align:center;color:#555;margin-top:6px}"
out.write_text(f'<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>{NAME} pilot: 6 sayfa taslağı</title><style>{css}</style></head><body><h1>{NAME} pilot: 6 sayfa taslağı</h1>{intro}{"".join(S)}</body></html>', "utf-8")
