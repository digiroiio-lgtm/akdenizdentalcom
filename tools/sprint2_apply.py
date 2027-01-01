"""Sprint 2 (January 2027): apply the approved texts, the sources block of zirconium-crowns and the price box of the crown replacement article.
Usage: python3 tools/sprint2_apply.py ROOT      (a copy first; `site` only after approval). Safe to run twice.
"""
import json, pathlib, subprocess, sys
HERE = pathlib.Path(__file__).resolve().parent.parent; sys.path.insert(0, str(HERE / "tools")); root = pathlib.Path(sys.argv[1]); sys.dont_write_bytecode = True
import treatment_cta as c
f = root / "how-many-times-can-a-crown-be-replaced.html"; MARK = "<!-- box:EN-REN -->"
box = MARK + c.box(c.CFG["en"], ["EN-REN", "New crown price", "a new crown", [["Zirconium crown, per tooth", "from €150"], ["16 crowns, with hotel and transfers", "€2,800"]], "free"])
rd = lambda p: p.read_bytes().decode("utf-8")
t = rd(f).replace(box, MARK); f.write_bytes(t.encode("utf-8"))
subprocess.run([sys.executable, str(HERE / "tools/text_swap.py"), str(root), str(HERE / "seo-content/sprint2_2027-01.json")], check=True)
t = rd(f).replace(MARK, box, 1)
if "css/ro-cta.css" not in t: t = t.replace("</head>", '<link rel="stylesheet" href="css/ro-cta.css">\n</head>', 1)
f.write_bytes(t.encode("utf-8"))
z = root / "zirconium-crowns.html"; t = rd(z)
if "<!-- sources:start -->" not in t:
    s = json.loads((HERE / "seo-content/sources.json").read_text("utf-8"))["sources"]
    li = "".join(f'<li><a href="{s[k]["url"]}" target="_blank" rel="noopener">{s[k]["title"]}</a> (PubMed)</li>' for k in ("cr1", "in1"))
    b = ('<!-- sources:start -->\n<div class="ad-sources mt-5" style="font-size:15px;overflow-wrap:break-word"><h2 class="h4">Sources and further reading</h2><ul>' + li +
         '</ul><p>These sources give general information and do not replace an examination.</p></div>\n<!-- sources:end -->\n')
    a = '<h3 class="pbmit-title">What makes zirconium crowns different'; i = t.index(a); j = t.index("</p>", i) + 4
    z.write_bytes((t[:j] + "\n" + b + t[j:]).encode("utf-8"))
print("price box and sources: ok")
