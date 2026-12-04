"""Fixes from the full background audit (2026-12-04). Idempotent. Usage: python3 tools/fix_audit_round.py
1 prices -> euro (user decision): All-on-4 from 3,500 EUR (3,500-7,000), All-on-6 from 3,000 EUR (3,000-5,000), zirconia 230-430 EUR
4 duplicate HTML ids in accordions (renumber per accordion-item)   5 'You ?' -> 'You?' etc, generic EN sidebar H2 -> p.h2
6 target=_blank without rel -> rel="noopener"   7 root clinic-gallery ../images -> images   9 drop loading=lazy on hero slider img
"""
import re, pathlib, collections
SITE = pathlib.Path(__file__).resolve().parent.parent / "site"
REPL = {
 "all-on-4.html": [("start from £1,900", "start from €3,500"), ("<td>From £1,900</td>", "<td>€3,500 - €7,000</td>"),
                   ('"minPrice": 1900,\n          "priceCurrency": "GBP"', '"minPrice": 3500,\n          "maxPrice": 7000,\n          "priceCurrency": "EUR"')],
 "all-on-6.html": [("from £2,500 per jaw", "from €3,000 per jaw"), ("start from £2,500", "start from €3,000"), ("<td>From £2,500</td>", "<td>€3,000 - €5,000</td>"),
                   ('"minPrice": 2500,\n          "priceCurrency": "GBP"', '"minPrice": 3000,\n          "maxPrice": 5000,\n          "priceCurrency": "EUR"')],
 "zirconium-crowns.html": [("vary between $250-$450", "vary between €230-€430")],
 "de/all-on-4.html": [("ab 1.900 £ pro Kiefer", "ab 3.500 € pro Kiefer (in der Regel 3.500–7.000 €)")],
 "de/all-on-6.html": [("ab 2.500 £ pro Kiefer", "ab 3.000 € pro Kiefer (in der Regel 3.000–5.000 €)")],
 "ru/all-on-4.html": [("стоит от 1 900 £ на одну челюсть", "стоит от 3 500 € на одну челюсть (обычно 3 500–7 000 €)")],
 "ru/all-on-6.html": [("стоит от 2 500 £ на одну челюсть", "стоит от 3 000 € на одну челюсть (обычно 3 000–5 000 €)")],
 "ru/zirconium-crowns.html": [("от 250 до 450 $ за зуб", "от 230 до 430 € за зуб")],
}
st = collections.Counter()
for f in SITE.rglob("*.html"):
    rel = str(f.relative_to(SITE)); t = f.read_text("utf-8"); o = t
    for a, b in REPL.get(rel, []):
        if a in t: t = t.replace(a, b); st["price"] += 1
    # 4 duplicate ids inside accordion items
    parts = re.split(r'(?=<div class="accordion-item")', t)
    seen = set(); counter = collections.Counter()
    for i, seg in enumerate(parts):
        ids = re.findall(r'\sid="((?:heading|collapse)[A-Za-z]+\d*)"', seg)
        for idv in set(ids):
            if idv in seen:
                counter[idv] += 1; new = f"{idv}_{counter[idv]}"
                seg = re.sub(rf'(?<=["#]){re.escape(idv)}(?=")', new, seg); st["dup_id"] += 1
            else: seen.add(idv)
        # button must point at this item's own collapse panel
        m = re.search(r'<div id="([^"]+)" class="accordion-collapse', seg)
        if m and i > 0:
            seg2 = re.sub(r'data-bs-target="#[^"]+"', f'data-bs-target="#{m.group(1)}"', seg, count=1)
            seg2 = re.sub(r'aria-controls="[^"]+"', f'aria-controls="{m.group(1)}"', seg2, count=1)
            if seg2 != seg: st["acc_target"] += 1; seg = seg2
        h = re.search(r'class="accordion-header" id="(collapse[^"]+)"', seg)
        if h:
            new = "hdr-" + h.group(1)
            seg = seg.replace(f'class="accordion-header" id="{h.group(1)}"', f'class="accordion-header" id="{new}"').replace(f'aria-labelledby="{h.group(1)}"', f'aria-labelledby="{new}"'); st["hdr_id"] += 1
        parts[i] = seg
    t = "".join(parts)
    if rel.endswith("how-long-do-emax-veneers-last.html"): t = t.replace('<h2 id="faq">', '<h2 id="faq-emax">')
    # 5 typos / generic H2
    t2 = re.sub(r"(\w) \?(</(?:h[1-6]|p)>)", r"\1?\2", t); st["typo"] += t2 != t; t = t2
    t2 = re.sub(r"<h2>(How Can We Assist You\?)</h2>", r'<p class="h2">\1</p>', t); st["h2_to_p"] += t2 != t; t = t2
    # 6 rel=noopener
    t2 = re.sub(r'<a\b(?=[^>]*target="_blank")(?![^>]*\brel=)', '<a rel="noopener"', t); st["noopener"] += t2.count('<a rel="noopener"') - t.count('<a rel="noopener"'); t = t2
    # 7 root page using ../images
    if "/" not in rel: t2 = re.sub(r'(["(])\.\./(images|css|js|fonts|revolution)/', r"\1\2/", t); st["dotdot"] += t2 != t; t = t2
    # 9 hero slider image must not be lazy
    t2 = re.sub(r'(<img\b[^>]*slider1-01[^>]*?)\s+loading="lazy"', r"\1", t); st["hero_lazy"] += t2 != t; t = t2
    if t != o: f.write_text(t, "utf-8"); st["files"] += 1
print(dict(st))
