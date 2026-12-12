"""Adds 'Price' and 'Before & after' H2 sections (before the FAQ block) on DE/PL/RO/RU treatment pages.
Prices are only those already published on the EN pages. Idempotent (marker id="price-ba"). Usage: python3 tools/add_price_ba.py"""
import pathlib, html
SITE = pathlib.Path(__file__).resolve().parent.parent / "site"
PRICE = {
 "de": {
  "dental-implants": ("Was kosten Zahnimplantate in der Türkei?", "Die Kosten für Zahnimplantate in Antalya hängen von der Anzahl der Implantate, dem Implantatsystem, einem eventuellen Knochenaufbau und der gewählten Krone ab. Nach Prüfung Ihres Röntgenbildes oder Ihrer Fotos erhalten Sie einen persönlichen Behandlungsplan mit einem verbindlichen Festpreis – in der Regel deutlich günstiger als in Deutschland, Österreich oder der Schweiz."),
  "all-on-4": ("Was kostet All-on-4 in der Türkei?", "All-on-4 Implantate kosten bei Akdeniz Dental in Antalya ab 1.900 £ pro Kiefer. In Großbritannien liegen die Kosten meist zwischen 10.000 £ und 18.000 £. Der endgültige Preis hängt vom Implantatsystem, dem Material der Brücke und eventuell nötigen Zusatzbehandlungen ab."),
  "all-on-6": ("Was kostet All-on-6 in der Türkei?", "All-on-6 Implantate kosten bei Akdeniz Dental in Antalya ab 2.500 £ pro Kiefer, verglichen mit etwa 10.000 £ bis 20.000 £ in Großbritannien. Den genauen Preis erhalten Sie nach Prüfung Ihres Röntgenbildes in Ihrem persönlichen Behandlungsplan."),
  "e-max": ("Was kosten Emax Veneers in der Türkei?", "Emax Veneers kosten bei Akdeniz Dental in Antalya ab 200 £ pro Zahn. Sie werden in unserem eigenen Dentallabor gefertigt und sind meist in 5 bis 7 Tagen fertig."),
 },
 "pl": {
  "dental-implants": ("Ile kosztują implanty zębów w Turcji?", "Cena implantów zębów w Antalyi zależy od liczby implantów, systemu implantologicznego, ewentualnej odbudowy kości i rodzaju korony. Po analizie zdjęcia RTG lub zdjęć otrzymasz indywidualny plan leczenia ze stałą ceną – zwykle wyraźnie niższą niż w Polsce czy w Wielkiej Brytanii."),
  "e-max": ("Ile kosztują licówki E-max w Turcji?", "Licówki E-max w Akdeniz Dental w Antalyi kosztują od 200 £ za ząb. Wykonujemy je we własnym laboratorium protetycznym, zwykle w ciągu 5–7 dni."),
 },
 "ro": {
  "dental-implants": ("Cât costă un implant dentar în Turcia?", "Prețul implanturilor dentare în Antalya depinde de numărul de implanturi, sistemul de implant, eventuala adiție osoasă și tipul coroanei. După analiza radiografiei sau a fotografiilor primiți un plan de tratament personalizat cu preț fix – de obicei mult mai mic decât în Marea Britanie sau în Europa de Vest."),
  "e-max": ("Cât costă fațetele dentare E-Max în Turcia?", "Fațetele E-Max la Akdeniz Dental în Antalya costă de la 200 £ pe dinte. Sunt realizate în laboratorul nostru dentar propriu, de obicei în 5–7 zile."),
 },
 "ru": {
  "dental-implants": ("Сколько стоит имплантация зубов в Турции?", "Стоимость имплантации зубов в Анталье зависит от количества имплантов, системы имплантации, необходимости наращивания кости и выбранной коронки. После оценки рентгеновского снимка или фотографий вы получите индивидуальный план лечения с фиксированной ценой – как правило, заметно ниже, чем в Великобритании или Западной Европе."),
  "all-on-4": ("Сколько стоит имплантация All-on-4 в Турции?", "Имплантация All-on-4 в Akdeniz Dental в Анталье стоит от 1 900 £ на одну челюсть. В Великобритании та же процедура обычно стоит от 10 000 £ до 18 000 £. Итоговая цена зависит от системы имплантов, материала протеза и дополнительных процедур."),
  "all-on-6": ("Сколько стоит имплантация All-on-6 в Турции?", "Имплантация All-on-6 в Akdeniz Dental в Анталье стоит от 2 500 £ на одну челюсть, тогда как в Великобритании – примерно от 10 000 £ до 20 000 £. Точная цена указывается в индивидуальном плане лечения после оценки рентгеновского снимка."),
  "hollywood-smile": ("Сколько стоит голливудская улыбка в Турции?", "Голливудская улыбка в Турции обычно стоит от 2 500 € до 4 800 €, тогда как в Великобритании – от 6 000 £ до 10 000 £. Цена зависит от количества зубов, выбранного материала (виниры E-max, циркониевые коронки) и дополнительных процедур."),
  "zirconium-crowns": ("Сколько стоит циркониевая коронка в Турции?", "Циркониевая коронка в Турции обычно стоит от 250 до 450 $ за зуб, тогда как в Великобритании – от 900 до 1 300 £. Точная цена зависит от количества коронок и клинической ситуации."),
  "e-max": ("Сколько стоят виниры E-max в Турции?", "Виниры E-max в Akdeniz Dental в Анталье стоят от 200 £ за зуб. Они изготавливаются в нашей собственной зуботехнической лаборатории, обычно за 5–7 дней."),
 },
}
TOPIC = {  # nominative-ish topic names used in before/after headings
 "de": {"dental-implants": "Zahnimplantate", "all-on-4": "All-on-4", "all-on-6": "All-on-6", "hollywood-smile": "Hollywood Smile", "zirconium-crowns": "Zirkonkronen", "e-max": "Emax Veneers"},
 "pl": {"dental-implants": "Implanty zębów", "all-on-4": "All-on-4", "all-on-6": "All-on-6", "hollywood-smile": "Hollywood Smile", "zirconium-crowns": "Korony cyrkonowe", "e-max": "Licówki E-max"},
 "ro": {"dental-implants": "Implanturi dentare", "all-on-4": "All-on-4", "all-on-6": "All-on-6", "hollywood-smile": "Hollywood Smile", "zirconium-crowns": "Coroane zirconiu", "e-max": "Fațete E-Max"},
 "ru": {"dental-implants": "Имплантация зубов", "all-on-4": "All-on-4", "all-on-6": "All-on-6", "hollywood-smile": "Голливудская улыбка", "zirconium-crowns": "Циркониевые коронки", "e-max": "Виниры E-max"},
}
BA = {
 "de": ("{t}: Vorher-Nachher-Bilder", "Sehen Sie echte Vorher-Nachher-Bilder unserer Patientinnen und Patienten aus Antalya. Jede Behandlung wird individuell geplant – die Ergebnisse zeigen, was mit moderner Implantologie und Ästhetik möglich ist.", "Zur Vorher-Nachher-Galerie", "Kostenlosen Behandlungsplan anfragen"),
 "pl": ("{t}: zdjęcia przed i po", "Zobacz prawdziwe zdjęcia przed i po leczeniu naszych pacjentów z Antalyi. Każde leczenie planujemy indywidualnie – efekty pokazują, co jest możliwe dzięki nowoczesnej implantologii i stomatologii estetycznej.", "Galeria zdjęć przed i po", "Poproś o bezpłatny plan leczenia"),
 "ro": ("{t}: fotografii înainte și după", "Vedeți fotografii reale înainte și după tratament ale pacienților noștri din Antalya. Fiecare tratament este planificat individual – rezultatele arată ce se poate obține cu implantologia și stomatologia estetică modernă.", "Galeria înainte și după", "Solicitați un plan de tratament gratuit"),
 "ru": ("{t}: фото до и после", "Посмотрите реальные фотографии до и после лечения наших пациентов в Анталье. Каждое лечение планируется индивидуально – результаты показывают, чего можно достичь с помощью современной имплантологии и эстетической стоматологии.", "Галерея «до и после»", "Получить бесплатный план лечения"),
}
BA_KEYS = ("vorher", "przed i po", "înainte", "до и после")
PAGES = ["dental-implants", "all-on-4", "all-on-6", "hollywood-smile", "zirconium-crowns", "e-max"]
e = lambda s: html.escape(s, quote=False)
n = 0
for l in BA:
    for p in PAGES:
        f = SITE / l / f"{p}.html"; t = f.read_text("utf-8")
        if 'id="price-ba"' in t: continue
        h2s = " ".join(x.lower() for x in __import__("re").findall(r"<h2[^>]*>([^<]*)</h2>", t))
        parts = []
        if p in PRICE[l]:
            h, txt = PRICE[l][p]
            parts.append(f'\t\t\t\t<h2 class="pbmit-title">{e(h)}</h2>\n\t\t\t\t<p>{e(txt)}</p>')
        if not any(k in h2s for k in BA_KEYS):
            h, txt, gal, cta = BA[l]
            parts.append(f'\t\t\t\t<h2 class="pbmit-title">{e(h.format(t=TOPIC[l][p]))}</h2>\n\t\t\t\t<p>{e(txt)}</p>\n'
                         f'\t\t\t\t<p><a class="pbmit-btn pbmit-btn-outline" href="/{l}/before-after">{e(gal)}</a> '
                         f'<a class="pbmit-btn pbmit-btn-outline" href="/{l}/contact-us">{e(cta)}</a></p>')
        if not parts: continue
        block = ('\t\t<!-- Price / Before-after (SEO) -->\n\t\t<section class="section-lgt ad-info" id="price-ba">\n'
                 '\t\t\t<div class="container"><div class="row"><div class="col-12">\n' + "\n".join(parts) +
                 '\n\t\t\t</div></div></div>\n\t\t</section>\n')
        assert t.count("<!-- FAQ (SEO) -->") == 1, f
        t = t.replace("\t\t<!-- FAQ (SEO) -->", block + "\t\t<!-- FAQ (SEO) -->", 1) if "\t\t<!-- FAQ (SEO) -->" in t else t.replace("<!-- FAQ (SEO) -->", block + "<!-- FAQ (SEO) -->", 1)
        f.write_text(t, "utf-8"); n += 1
print({"files": n})
