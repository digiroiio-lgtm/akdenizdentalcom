"""Build the page /editorial-policy ("How we prepare and check our content") in five languages from our-history,
add it to the sitemaps and put one footer link after the FAQ link on every page. Safe to run again.
Usage: python3 tools/trust_pages.py        then: python3 tools/build_llms.py site
Only true statements go here: which doctor approved what comes from the clinic (see tools/doctor_review.py)."""
import html, json, pathlib, re
SITE = pathlib.Path(__file__).resolve().parent.parent / "site"; BASE = "https://akdenizdental.com"; DAY = "2026-12-29"
M = '<a href="{p}/mehmet-onur-merey">Dr. Mehmet Onur Merey</a>'; A = '<a href="{p}/mustafa-akca">Dr. Mustafa Akça</a>'; MAIL = '<a href="mailto:info@akdenizdental.com">info@akdenizdental.com</a>'
T = {
"en": dict(loc="en-GB", home="Home", nav="How we prepare our content", h1="How We Prepare and Check Our Content",
  title="How We Prepare and Check Our Content | Akdeniz Dental", upd="Last updated: 29 December 2026",
  desc="Who writes the Akdeniz Dental website, which dentist reads which topic, how we choose sources and prices, and how to report a mistake.",
  s=[("In short", "<p>This website belongs to Akdeniz Dental, a dental clinic in Antalya. We explain treatments, prices and travel so that you can prepare your questions. The texts do not replace an examination by a dentist.</p>"),
     ("Who prepares the texts?", "<p>The clinic’s web team prepares the texts in English, German, Polish, Romanian and Russian. We also use digital writing and translation tools, including artificial intelligence. No reviewer is named on a page until a dentist has read it.</p>"),
     ("Which dentist checks which topic?", f"<ul><li>{M} reads texts about implants, tooth extraction and oral surgery.</li><li>{A} reads texts about veneers, crowns, teeth whitening and gum contouring.</li></ul><p>When a dentist has read and approved a text, their name appears at the top of that page. The clinic keeps the signed approvals. A page without this line has not been marked as medically reviewed.</p><p>Both dentists are owners of the clinic. Their check is therefore not an independent assessment of the clinic.</p>"),
     ("How do we choose sources?", "<p>We prefer systematic reviews, clinical guidelines, peer-reviewed journals and public health bodies. Where a page has a list of sources, you can open each one and read it yourself. We do not use advertising pages as medical sources.</p>"),
     ("How do we show prices?", "<p>Prices come from the clinic’s own price list and are in euros. The price of a single item is not the price of a whole treatment. Your written treatment plan, made after the X-ray and examination, is what counts.</p>"),
     ("Found a mistake?", f"<p>Write to {MAIL} and send us the address of the page. We check the information and correct the page if needed. Medical corrections are shown to the dentist responsible for the topic.</p>"),
     ("What you should know", "<p>This website has a commercial purpose: it presents our clinic and invites you to contact us. Every mouth is different, and results and healing times vary. If you have severe pain, swelling, fever or difficulty breathing or swallowing, please seek local emergency care straight away.</p>")]),
"de": dict(loc="de-DE", home="Startseite", nav="So entstehen unsere Inhalte", h1="So erstellen und prüfen wir unsere Inhalte",
  title="So erstellen und prüfen wir unsere Inhalte | Akdeniz Dental", upd="Zuletzt aktualisiert: 29. Dezember 2026",
  desc="Wer die Texte von Akdeniz Dental schreibt, welcher Zahnarzt welches Thema liest, wie wir Quellen und Preise auswählen und wie Sie Fehler melden.",
  s=[("Kurz gesagt", "<p>Diese Website gehört zu Akdeniz Dental, einer Zahnklinik in Antalya. Wir erklären Behandlungen, Preise und die Reise, damit Sie Ihre Fragen vorbereiten können. Die Texte ersetzen keine zahnärztliche Untersuchung.</p>"),
     ("Wer erstellt die Texte?", "<p>Das Webteam der Klinik erstellt die Texte auf Englisch, Deutsch, Polnisch, Rumänisch und Russisch. Dabei nutzen wir auch digitale Schreib- und Übersetzungshilfen, darunter künstliche Intelligenz. Ein Prüfer wird erst genannt, wenn ein Zahnarzt die Seite gelesen hat.</p>"),
     ("Welcher Zahnarzt prüft welches Thema?", f"<ul><li>{M} liest Texte über Implantate, Zahnentfernung und Oralchirurgie.</li><li>{A} liest Texte über Veneers, Kronen, Zahnaufhellung und Zahnfleischkonturierung.</li></ul><p>Hat ein Zahnarzt einen Text gelesen und freigegeben, steht sein Name oben auf der Seite. Die unterschriebenen Freigaben liegen in der Klinik. Eine Seite ohne diese Zeile ist nicht als medizinisch geprüft gekennzeichnet.</p><p>Beide Zahnärzte sind Inhaber der Klinik. Ihre Prüfung ist daher keine unabhängige Bewertung der Klinik.</p>"),
     ("Wie wählen wir Quellen aus?", "<p>Wir bevorzugen systematische Übersichtsarbeiten, Leitlinien, begutachtete Fachzeitschriften und öffentliche Gesundheitseinrichtungen. Hat eine Seite eine Quellenliste, können Sie jede Quelle selbst öffnen und nachlesen. Werbeseiten verwenden wir nicht als medizinische Quelle.</p>"),
     ("Wie geben wir Preise an?", "<p>Die Preise stammen aus der Preisliste der Klinik und sind in Euro angegeben. Der Preis einer einzelnen Leistung ist nicht der Preis der gesamten Behandlung. Maßgeblich ist Ihr schriftlicher Behandlungsplan nach Röntgenbild und Untersuchung.</p>"),
     ("Fehler gefunden?", f"<p>Schreiben Sie an {MAIL} und nennen Sie uns die Adresse der Seite. Wir prüfen die Angabe und korrigieren die Seite, wenn es nötig ist. Medizinische Korrekturen legen wir dem zuständigen Zahnarzt vor.</p>"),
     ("Gut zu wissen", "<p>Diese Website hat einen kommerziellen Zweck: Sie stellt unsere Klinik vor und lädt zur Kontaktaufnahme ein. Jeder Mund ist anders, Ergebnisse und Heilungszeiten sind verschieden. Bei starken Schmerzen, Schwellung, Fieber oder Problemen beim Atmen oder Schlucken wenden Sie sich bitte sofort an den Notdienst vor Ort.</p>")]),
"pl": dict(loc="pl-PL", home="Strona główna", nav="Jak powstają nasze treści", h1="Jak przygotowujemy i sprawdzamy nasze treści",
  title="Jak przygotowujemy i sprawdzamy treści | Akdeniz Dental", upd="Ostatnia aktualizacja: 29 grudnia 2026",
  desc="Kto pisze teksty na stronie Akdeniz Dental, który dentysta czyta dany temat, jak dobieramy źródła i ceny oraz jak zgłosić błąd.",
  s=[("W skrócie", "<p>Ta strona należy do Akdeniz Dental, kliniki stomatologicznej w Antalyi. Wyjaśniamy leczenie, ceny i organizację wyjazdu, aby łatwiej było przygotować pytania. Teksty nie zastępują badania u dentysty.</p>"),
     ("Kto przygotowuje teksty?", "<p>Teksty po angielsku, niemiecku, polsku, rumuńsku i rosyjsku przygotowuje zespół kliniki odpowiedzialny za stronę. Korzystamy też z cyfrowych narzędzi do pisania i tłumaczenia, w tym ze sztucznej inteligencji. Nazwisko lekarza podajemy dopiero wtedy, gdy przeczytał daną stronę.</p>"),
     ("Który dentysta sprawdza dany temat?", f"<ul><li>{M} czyta teksty o implantach, usuwaniu zębów i chirurgii jamy ustnej.</li><li>{A} czyta teksty o licówkach, koronach, wybielaniu zębów i konturowaniu dziąseł.</li></ul><p>Gdy dentysta przeczyta i zatwierdzi tekst, jego nazwisko pojawia się na górze strony. Podpisane zatwierdzenia przechowuje klinika. Strona bez tej informacji nie jest oznaczona jako zweryfikowana medycznie.</p><p>Obaj dentyści są właścicielami kliniki. Ich weryfikacja nie jest więc niezależną oceną kliniki.</p>"),
     ("Jak dobieramy źródła?", "<p>Wybieramy przede wszystkim przeglądy systematyczne, wytyczne kliniczne, recenzowane czasopisma naukowe i publiczne instytucje zdrowia. Jeśli strona ma listę źródeł, każde z nich można otworzyć i przeczytać samodzielnie. Stron reklamowych nie traktujemy jako źródeł medycznych.</p>"),
     ("Jak podajemy ceny?", "<p>Ceny pochodzą z cennika kliniki i są podane w euro. Cena jednej pozycji nie jest ceną całego leczenia. Wiążący jest pisemny plan leczenia, przygotowany po zdjęciu RTG i badaniu.</p>"),
     ("Widzisz błąd?", f"<p>Napisz na {MAIL} i podaj adres strony. Sprawdzimy informację i w razie potrzeby poprawimy tekst. Poprawki medyczne pokazujemy dentyście odpowiedzialnemu za dany temat.</p>"),
     ("Warto wiedzieć", "<p>Ta strona ma cel komercyjny: przedstawia naszą klinikę i zachęca do kontaktu. Każdy przypadek jest inny, a wyniki i czas gojenia mogą się różnić. Przy silnym bólu, obrzęku, gorączce albo trudnościach z oddychaniem lub połykaniem od razu zgłoś się po pomoc doraźną w swojej okolicy.</p>")]),
"ro": dict(loc="ro-RO", home="Acasă", nav="Cum pregătim conținutul", h1="Cum pregătim și verificăm conținutul",
  title="Cum pregătim și verificăm conținutul | Akdeniz Dental", upd="Ultima actualizare: 29 decembrie 2026",
  desc="Cine scrie textele de pe site-ul Akdeniz Dental, ce medic citește fiecare temă, cum alegem sursele și prețurile și cum semnalați o greșeală.",
  s=[("Pe scurt", "<p>Acest site aparține clinicii stomatologice Akdeniz Dental din Antalya. Explicăm tratamentele, prețurile și călătoria, ca să vă puteți pregăti întrebările. Textele nu înlocuiesc consultația la un medic stomatolog.</p>"),
     ("Cine pregătește textele?", "<p>Echipa clinicii care se ocupă de site pregătește textele în engleză, germană, poloneză, română și rusă. Folosim și instrumente digitale de scriere și traducere, inclusiv inteligență artificială. Numele unui medic apare abia după ce acesta a citit pagina.</p>"),
     ("Ce medic verifică fiecare temă?", f"<ul><li>{M} citește textele despre implanturi, extracții și chirurgie orală.</li><li>{A} citește textele despre fațete, coroane, albirea dinților și conturarea gingiei.</li></ul><p>După ce un medic citește și aprobă un text, numele lui apare în partea de sus a paginii. Aprobările semnate se păstrează la clinică. O pagină fără acest rând nu este marcată ca verificată medical.</p><p>Ambii medici sunt proprietari ai clinicii. Verificarea lor nu este, așadar, o evaluare independentă a clinicii.</p>"),
     ("Cum alegem sursele?", "<p>Preferăm sintezele sistematice, ghidurile clinice, revistele științifice cu evaluare colegială și instituțiile publice de sănătate. Dacă o pagină are o listă de surse, le puteți deschide și citi pe fiecare. Nu folosim pagini publicitare ca surse medicale.</p>"),
     ("Cum afișăm prețurile?", "<p>Prețurile provin din lista clinicii și sunt în euro. Prețul unui singur element nu este prețul întregului tratament. Contează planul de tratament scris, făcut după radiografie și consultație.</p>"),
     ("Ați găsit o greșeală?", f"<p>Scrieți la {MAIL} și trimiteți-ne adresa paginii. Verificăm informația și corectăm pagina dacă este nevoie. Corecturile medicale sunt arătate medicului care răspunde de temă.</p>"),
     ("Bine de știut", "<p>Acest site are scop comercial: prezintă clinica noastră și vă invită să ne contactați. Fiecare caz este diferit, iar rezultatele și timpul de vindecare variază. Dacă aveți dureri puternice, umflături, febră sau dificultăți la respirație ori la înghițire, cereți imediat ajutor medical de urgență în zona dumneavoastră.</p>")]),
"ru": dict(loc="ru-RU", home="Главная", nav="Как мы готовим материалы", h1="Как мы готовим и проверяем материалы",
  title="Как мы готовим и проверяем материалы | Akdeniz Dental", upd="Последнее обновление: 29 декабря 2026 г.",
  desc="Кто пишет тексты сайта Akdeniz Dental, какой врач читает каждую тему, как мы выбираем источники и цены и как сообщить об ошибке.",
  s=[("Коротко", "<p>Этот сайт принадлежит стоматологической клинике Akdeniz Dental в Анталье. Мы рассказываем о лечении, ценах и поездке, чтобы вам было легче подготовить вопросы. Тексты не заменяют осмотр у стоматолога.</p>"),
     ("Кто готовит тексты?", "<p>Тексты на английском, немецком, польском, румынском и русском языках готовит команда клиники, которая ведёт сайт. Мы также используем цифровые инструменты для написания и перевода, включая искусственный интеллект. Имя врача мы указываем только после того, как он прочитал страницу.</p>"),
     ("Какой врач проверяет каждую тему?", f"<ul><li>{M} читает тексты об имплантах, удалении зубов и хирургии полости рта.</li><li>{A} читает тексты о винирах, коронках, отбеливании зубов и контурировании дёсен.</li></ul><p>Когда врач прочитал и одобрил текст, его имя появляется вверху страницы. Подписанные одобрения хранятся в клинике. Страница без такой строки не отмечена как проверенная врачом.</p><p>Оба врача — владельцы клиники. Поэтому их проверка не является независимой оценкой клиники.</p>"),
     ("Как мы выбираем источники?", "<p>Мы отдаём предпочтение систематическим обзорам, клиническим рекомендациям, рецензируемым научным журналам и государственным учреждениям здравоохранения. Если на странице есть список источников, каждый из них можно открыть и прочитать самостоятельно. Рекламные страницы мы не используем как медицинские источники.</p>"),
     ("Как мы указываем цены?", "<p>Цены взяты из прайс-листа клиники и указаны в евро. Цена одной позиции — это не цена всего лечения. Решающим является письменный план лечения, составленный после снимка и осмотра.</p>"),
     ("Нашли ошибку?", f"<p>Напишите на {MAIL} и пришлите адрес страницы. Мы проверим информацию и при необходимости исправим текст. Медицинские исправления мы показываем врачу, который отвечает за тему.</p>"),
     ("Важно знать", "<p>У этого сайта коммерческая цель: он представляет нашу клинику и приглашает вас связаться с нами. Каждый случай индивидуален, результаты и сроки заживления различаются. При сильной боли, отёке, высокой температуре или затруднённом дыхании либо глотании сразу обратитесь за неотложной помощью по месту нахождения.</p>")]),
}
LANGS = ["en", "de", "pl", "ro", "ru"]; esc = lambda s: html.escape(s, quote=True); SLUG = "editorial-policy"; TPL = "our-history"
def one(rx, rep, t, n=1):
    t, k = re.subn(rx, lambda m: rep(m) if callable(rep) else rep, t, flags=re.S); assert k == n, (rx, k); return t
def load(f): return f.read_bytes().decode("utf-8")
for L in LANGS:
    c = T[L]; d = SITE if L == "en" else SITE / L; p = "" if L == "en" else "/" + L; url = f"{BASE}{p}/{SLUG}"; out = d / f"{SLUG}.html"
    t = load(d / f"{TPL}.html").replace("\r\n", "\n"); t = re.sub(r'\n[^\n]*href="[^"]*editorial-policy"[^\n]*', "", t)
    head, body = t.split("</head>", 1)
    head = re.sub(r'[ \t]*<script[^>]*ld\+json[^>]*>.*?</script>\n?', "", head, flags=re.S); head = head.replace("/" + TPL, "/" + SLUG)
    head = one(r"<title>.*?</title>", f"<title>{esc(c['title'])}</title>", head)
    head = one(r'<meta\s+(?:content="DDS\. Mustafa Akca"\s+name="author"|name="author"\s+content="DDS\. Mustafa Akca")\s*/?>', "", head)
    for a in ('name="description"', 'property="og:description"', 'name="twitter:description"'): head = one(rf'(<meta {a}\s+content=")[^"]*', lambda m: m[1] + esc(c["desc"]), head)
    for a in ('property="og:title"', 'name="twitter:title"'): head = one(rf'(<meta {a}\s+content=")[^"]*', lambda m: m[1] + esc(c["title"]), head)
    clinic = {"@type": "Dentist", "@id": f"{BASE}/#clinic", "name": "Akdeniz Dental Clinic", "url": f"{BASE}/"}
    LD = [{"@context": "https://schema.org", "@type": "WebPage", "@id": url + "#webpage", "url": url, "name": c["title"], "description": c["desc"], "inLanguage": c["loc"],
           "isPartOf": {"@type": "WebSite", "@id": f"{BASE}/#website", "name": "Akdeniz Dental Clinic", "url": f"{BASE}/"}, "about": {"@id": f"{BASE}/#clinic"},
           "publisher": {**clinic, "publishingPrinciples": url}, "datePublished": DAY, "dateModified": DAY},
          {"@context": "https://schema.org", "@type": "BreadcrumbList", "@id": url + "#breadcrumb", "itemListElement": [
           {"@type": "ListItem", "position": 1, "name": c["home"], "item": f"{BASE}{p or '/'}"}, {"@type": "ListItem", "position": 2, "name": c["nav"], "item": url}]}]
    head += "".join('\t<script type="application/ld+json">' + json.dumps(o, ensure_ascii=False) + "</script>\n" for o in LD)
    head += "<style>.ad-policy h2{font-size:28px;line-height:1.3;margin:34px 0 12px}.ad-policy h1{font-size:44px;line-height:1.2}.ad-policy a{text-decoration:underline}.ad-policy li{margin-bottom:8px}@media(max-width:480px){.pbmit-tbar-title,.ad-policy h1{font-size:30px!important;line-height:1.2!important;overflow-wrap:break-word}.ad-policy h2{font-size:23px}}</style>\n"
    body = re.sub(rf'href="[^"]*{TPL}"(\s+class="dropdown-item">)', lambda m: m[0].replace(TPL, SLUG), body); assert body.count(SLUG) == 4, (L, body.count(SLUG))
    h1 = ""
    if "pbmit-tbar-title" in body:
        body = one(r'(<h1 class="pbmit-tbar-title">).*?(</h1>)', lambda m: m[1] + c["h1"] + m[2], body); body = one(r'(current-item">).*?(</span>)', lambda m: m[1] + c["nav"] + m[2], body)
        body = one(r'<a title="" href="our-history" class="home">', '<a title="" href="/" class="home">', body)
    else: h1 = f"\t\t\t\t\t<h1>{c['h1']}</h1>\n"
    txt = "".join(f"\t\t\t\t\t<h2>{h}</h2>\n\t\t\t\t\t{b.replace('{p}', p)}\n" for h, b in c["s"])
    sec = f'<section class="section-lgt ad-policy">\n\t\t\t<div class="container">\n\t\t\t\t<div class="row"><div class="col-12 col-lg-10">\n{h1}\t\t\t\t\t<p><small>{c["upd"]}</small></p>\n{txt}\t\t\t\t</div></div>\n\t\t\t</div>\n\t\t</section>'
    body = one(r'<section class="about-section-one.*?</section>\s*<section id="authorization".*?</section>', sec, body)
    body = one(r'\s*<!-- FAQ \(SEO\) -->\s*<section class="section-lgt ad-faq" id="faq">.*?</section>', "", body)
    assert body.count("<h1") == 1, L; out.write_bytes((head + "</head>" + body).encode("utf-8"))
    sm = SITE / f"sitemap-{L}.xml"; s = load(sm)
    if f"<loc>{url}</loc>" not in s:
        me = re.search(rf"  <url>\r?\n    <loc>{BASE}{p}/{TPL}</loc>.*?</url>\r?\n", s, re.S)[0]
        new = re.sub(r"<lastmod>.*?</lastmod>", f"<lastmod>{DAY}</lastmod>", re.sub(r"\s*<image:image>.*?</image:image>", "", me.replace("/" + TPL, "/" + SLUG), flags=re.S))
        sm.write_bytes(s.replace(me, me + new).encode("utf-8"))
n = 0
for f in sorted(SITE.rglob("*.html")):
    t = load(f); i = t.rfind("<footer"); foot = t[i:]
    if i < 0 or SLUG in foot: continue
    m = re.search(r'([ \t]*)<li><a href="((?:/(?:de|pl|ro|ru)/|/)?)faq">[^<]*</a></li>(\r?\n)', foot)
    if not m: print("no footer list", f.relative_to(SITE)); continue
    L = m[2].strip("/") or "en"; add = f'{m[1]}<li><a href="{"" if L == "en" else "/" + L}/{SLUG}">{T[L]["nav"]}</a></li>{m[3]}'
    f.write_bytes((t[:i + m.end()] + add + t[i + m.end():]).encode("utf-8")); n += 1
print("footer links added:", n)
