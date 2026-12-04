"""Semrush-driven H1/H2 keyword fixes (see seo-content/semrush_heading_scores.md). Idempotent.
H1: exact text replace. H2: content-section <h3 class="pbmit-title"> -> keyword-rich <h2 class="pbmit-title">,
or text replace of an existing h2. Usage: python3 tools/fix_headings.py"""
import re, pathlib
SITE = pathlib.Path(__file__).resolve().parent.parent / "site"
H1 = {
 "e-max": "Emax Veneers in Antalya, Turkey: Emax Laminate Veneers",
 "zirconium-crowns": "Zirconia Crowns in Antalya, Turkey: Zirconium Crowns",
 "de/zirconium-crowns": "Zirkonkrone in Antalya, Türkei: Zirkonkronen",
 "de/gum-contouring": "Zahnfleischkorrektur in Antalya: Ablauf, Heilung und Risiken",
 "pl/gum-contouring": "Plastyka dziąseł w Antalyi: przebieg, rekonwalescencja i ryzyko",
 "pl/hollywood-smile": "Hollywood Smile w Antalyi – hollywoodzki uśmiech w Turcji",
 "ro/dental-implants": "Implant dentar în Antalya, Turcia: implanturi dentare și preț",
 "ro/hollywood-smile": "Hollywood Smile în Antalya, Turcia – zâmbet hollywoodian",
 "ro/zirconium-crowns": "Coroane zirconiu în Antalya, Turcia: preț și procedură",
 "ro/teeth-whitening-turkey-antalya": "Albire dinți în Antalya, Turcia",
 "ro/gum-contouring": "Gingivoplastie în Antalya: procedură, recuperare și riscuri",
 "ru/dental-implants": "Имплантация зубов в Анталье, Турция: зубные импланты",
 "ru/gum-contouring": "Гингивопластика в Анталье: пластика десны, восстановление, риски",
}
# (page, index of content h3.pbmit-title, new h2 text)
H3_TO_H2 = {
 "de/dental-implants": ["Zahnimplantate in der Türkei: moderne Lösung bei Zahnverlust", "Warum sind Zahnimplantate besser als andere Zahnersatzlösungen?"],
 "de/all-on-4": ["Was sind All-on-4 Implantate?", "All-on-4 Behandlung: Ablauf, Untersuchung und Planung"],
 "pl/dental-implants": ["Implanty zębów w Turcji: nowoczesne rozwiązanie utraty zębów", "Dlaczego implanty zębowe są lepsze od innych rozwiązań?"],
 "pl/e-max": ["Licówki E-max i licówki porcelanowe: klucz do pewnego uśmiechu", "Zalety licówek E-max"],
 "ro/dental-implants": ["Implanturi dentare în Turcia: soluția modernă pentru dinții lipsă", "De ce sunt implanturile dentare mai bune decât alte soluții?"],
 "ru/dental-implants": ["Имплантация зубов: современное решение при потере зубов", "Почему зубные импланты лучше других способов протезирования?"],
 "ru/all-on-6": ["Имплантация All-on-6: восстановление всего зубного ряда", "Чем All-on-6 отличается от All-on-4?", "Кому подходит имплантация All-on-6?"],
 "ru/zirconium-crowns": ["Циркониевые коронки: прочность и эстетика"],
 "ru/e-max": ["Виниры E-max и керамические виниры: ключ к уверенной улыбке", "Преимущества виниров E-max"],
}
H2_REPLACE = {
 "de/e-max": {"Welche Vorteile haben E-Max-Veneers und Laminat-Veneers?": "Welche Vorteile haben Emax Veneers und Laminat-Veneers?"},
 "ro/e-max": {"Fațete E-Max și fațete laminate: cheia unui zâmbet încrezător": "Fațete dentare E-Max și fațete laminate: cheia unui zâmbet încrezător"},
}
n = 0
for rel in sorted(set(H1) | set(H3_TO_H2) | set(H2_REPLACE)):
    f = SITE / f"{rel}.html"; t = f.read_text("utf-8"); o = t
    if rel in H1:
        old = re.search(r'<h1 class="pbmit-tbar-title">(.*?)</h1>', t).group(1)
        if old != H1[rel]:
            t = t.replace(f'<h1 class="pbmit-tbar-title">{old}</h1>', f'<h1 class="pbmit-tbar-title">{H1[rel]}</h1>', 1)
            t = re.sub(r'(property="og:title"\s+content=")' + re.escape(old) + '"', r'\g<1>' + H1[rel] + '"', t)
    if rel in H3_TO_H2:
        it = iter(H3_TO_H2[rel])
        def sub(m):
            try: return f'<h2 class="pbmit-title">{next(it)}</h2>'
            except StopIteration: return m.group(0)
        t = re.sub(r'<h3 class="pbmit-title">.*?</h3>', sub, t, flags=re.S)
    for a, b in H2_REPLACE.get(rel, {}).items():
        t = t.replace(f">{a}</h2>", f">{b}</h2>")
    if t != o: f.write_text(t, "utf-8"); n += 1
print({"files": n})
