"""One HTML file to read a treatment page draft in every language. Usage: python3 tools/draft_preview.py <draft dir> <out.html> "<intro html>" ["<heading>"] """
import html, pathlib, re, sys
d, out, intro = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2]), sys.argv[3]
head = sys.argv[4] if len(sys.argv) > 4 else "16 / 20 / 24 kron paketleri: taslak"
N = {"tr": "Türkçe (sizin için)", "en": "İngilizce", "de": "Almanca", "pl": "Lehçe", "ro": "Romence", "ru": "Rusça"}
il = lambda s: re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<span class="lk">\1</span>', html.escape(s, quote=False)))
def page(l):
    o = []; m = {}; ls = (d / f"{l}.txt").read_text("utf-8").strip().split("\n"); slug = ls[0][4:]; i = 1; faq = False
    while i < len(ls):
        x = ls[i]; k = re.match(r"(title|desc|h1|menu|alt): (.*)", x)
        if k and not o: m[k[1]] = k[2]
        elif x == "@faq": faq = True; o.append("<h3>" + ("Sık sorulan sorular" if l == "tr" else "FAQ") + "</h3>")
        elif x.startswith("? "): o.append(f"<p><b>{il(x[2:])}</b></p>")
        elif x.startswith("## "): o.append(f"<h3>{il(x[3:])}</h3>")
        elif x[0] in "|-":
            c = x[0]; g = []
            while i < len(ls) and ls[i].startswith(c): g.append(ls[i]); i += 1
            i -= 1
            o.append("<ul>" + "".join(f"<li>{il(y[2:])}</li>" for y in g) + "</ul>" if c == "-" else '<div class="t"><table>' + "".join("<tr>" + "".join(f"<{'th' if n == 0 else 'td'}>{il(q)}</{'th' if n == 0 else 'td'}>" for q in y.strip("| ").split(" | ")) + "</tr>" for n, y in enumerate(g)) + "</table></div>")
        else: o.append(f"<p>{il(x)}</p>")
        i += 1
    url = "" if l == "tr" else f"akdenizdental.com/{'' if l == 'en' else l + '/'}{slug}"
    return f'<details{" open" if l == "tr" else ""}><summary>{N[l]}</summary><div class="g"><i>{url}</i><b>{html.escape(m["title"])}</b><span>{html.escape(m["desc"])}</span></div><h2>{html.escape(m["h1"])}</h2>' + "".join(o) + "</details>"
out.write_text('<!DOCTYPE html><html lang="tr"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>' + html.escape(head) + '</title><style>body{font:16px/1.6 system-ui,sans-serif;max-width:820px;margin:auto;padding:20px;color:#222}h1,h2,h3{color:#14305c;line-height:1.3}summary{font-weight:700;font-size:18px;cursor:pointer;padding:12px 0}details{border-top:1px solid #ccd}.t{overflow-x:auto}table{border-collapse:collapse;width:100%}td,th{border:1px solid #ccd;padding:6px 9px;text-align:left}.lk{color:#1759b0;text-decoration:underline}.g{background:#f3f6fb;padding:12px;display:grid;gap:4px}.g b{color:#1a0dab}.g i{font-size:13px}</style><h1>' + html.escape(head) + '</h1>' + intro + "".join(page(l) for l in N if (d / f"{l}.txt").exists()) + "</html>", "utf-8")
