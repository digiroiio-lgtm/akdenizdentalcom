"""Moves the language button out of the WhatsApp button's wrapper (hidden on phones), so phones show it too.
Same structure as the other pages. Safe to run again. Usage: python3 tools/phone_lang_button.py site"""
import pathlib, re, sys
n = 0
for f in sorted(pathlib.Path(sys.argv[1]).rglob("*.html")):
    t = f.read_bytes().decode("utf-8")
    m = re.search(r'<div class="pbmit-right-side d-none d-xl-(?:block|flex)[^"]*">', t)
    if not m: continue
    d, tags = 0, []
    for k in re.finditer(r"<!--.*?-->|<div\b[^>]*>|</div>", t[m.start():], re.S):
        if k[0].startswith("<!--"): continue
        if k[0] == "</div>":
            d -= 1
            if not d: end = m.start() + k.start(); break
        else:
            d += 1
            if d == 2 and "pbmit-right-side px-3" in k[0]: tags.append(m.start() + k.start())
    if not tags: continue
    assert len(tags) == 1, f
    a = tags[0]  # close the wrapper before the language block, drop its old closing tag
    assert t[a:end].count("<div") == t[a:end].count("</div>"), f
    f.write_bytes((t[:a] + "</div>\n" + t[a:end].rstrip() + t[end + 6:]).encode("utf-8")); n += 1
print("fixed", n)
