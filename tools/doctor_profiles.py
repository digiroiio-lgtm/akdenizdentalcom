"""Doctor pages: add a fact block (area of work, education, role), links to related pages, Person JSON-LD, and replace
unprovable claims / unconfirmed specialist titles with plain sentences. Runs one language at a time, idempotent.
Refuses pages in seo-content/gsc_protected_pages.txt; only exception: pl/ayse-boharali, where just the wrong academic
title "Dr n. med." is corrected. Never changes URL, title or H1 elsewhere; de/ro/ru also get the on-page SEO step (seo()).
Usage: python3 tools/doctor_profiles.py --lang pl|de|ro|ru
"""
import re, sys, json, html, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent; SITE = ROOT / "site"; BASE = "https://akdenizdental.com/"
PROTECTED = {l.strip() for l in (ROOT / "seo-content/gsc_protected_pages.txt").read_text().splitlines() if l.strip() and l[0] != "#"}
# education: (kind, university, years); unknown years stay empty until the clinic confirms them
MED, AKD, OMU, SDU = "Medipol University", "Akdeniz University", "Ondokuz Mayıs University", "Süleyman Demirel University"
DOC = {
 "mustafa-akca": ("plan_full", "founder", [("dent", MED, "2012–2018")], ["zir", "hs", "emax"]),
 "omer-isen": ("ortho", "owner", [("dent", OMU, "2012–2017"), ("s_ortho", OMU, "2018–2023")], ["hs"]),
 "ali-burak-bozkurt": ("diag", "owner", [("dent", MED, "2012–2018")], ["hs", "zir"]),
 "mehmet-onur-merey": ("surg", "owner", [("dent", "Marmara University", "2010–2016"), ("s_surg", AKD, "2018–2023")], ["imp", "a4", "a6"]),
 "selen-elif-merey": ("surg", "", [("dent", "Hacettepe University", "2011–2016"), ("s_surg", AKD, "2018–2023")], ["imp", "a4", "a6"]),
 "mehmet-buyuktarakci": ("perio", "", [("dent", MED, ""), ("m_perio", AKD, "")], ["gumimp", "imp"]),
 "duygu-kolay-toklu": ("endo", "", [("dent", "Marmara University", "2011–2017"), ("m_endo", AKD, "2019–2024")], ["nerve"]),
 "funda-ozen": ("prost", "", [("dent", "Atatürk University", ""), ("m_prost", "Gaziantep University", "2016")], ["emax", "hs", "zir"]),
 "ayse-kuskacmaz": ("prost", "", [("dent", SDU, "2015–2020")], ["zir", "emax", "hs"]),
 "ozer-ilhan": ("prost", "", [("dent", "Adnan Menderes University", "2016–2022")], ["zir", "emax"]),
 "ali-burak-kacmaz": ("prost", "", [("dent", SDU, "")], ["zir", "hs"]),
 "ayse-boharali": ("prost", "", [("dent", OMU, "2017–2022")], ["zir", "emax"]),
}
SLUG = {"imp": "dental-implants", "a4": "all-on-4", "a6": "all-on-6", "zir": "zirconium-crowns", "emax": "e-max", "hs": "hollywood-smile",
        "gumimp": "can-you-have-dental-implants-with-gum-disease", "nerve": "kill-tooth-pain-nerve-in-3-seconds-permanently"}
T = {
 "pl": dict(area="Obszar pracy", edu="Wykształcenie", role="Rola w klinice", rel="Powiązane strony", job="Lekarz dentysta", founder="Założyciel i właściciel kliniki", owner="Właściciel kliniki",
  note="Obszar pracy opisuje leczenie, którym lekarz zajmuje się na co dzień. Nie oznacza tytułu specjalisty.",
  plan_full="Planowanie leczenia, kompleksowa odbudowa uzębienia, uzupełnienia cyrkonowe i projektowanie uśmiechu", ortho="Ortodoncja", diag="Diagnostyka i planowanie leczenia",
  surg="Chirurgia jamy ustnej i szczękowo-twarzowa", perio="Periodontologia i implantologia", endo="Endodoncja (leczenie kanałowe)", prost="Protetyka i stomatologia estetyczna",
  dent="Stomatologia", s_ortho="Kształcenie w ortodoncji", s_surg="Kształcenie w chirurgii jamy ustnej i szczękowo-twarzowej", m_perio="Studia magisterskie z periodontologii i implantologii",
  m_endo="Studia magisterskie z endodoncji", m_prost="Studia magisterskie z protetyki",
  L=dict(imp="implanty zębów w Turcji", a4="All-on-4", a6="All-on-6", zir="korony cyrkonowe", emax="licówki E-max", hs="metamorfoza uśmiechu", gumimp="implanty przy chorobach dziąseł", nerve="ból nerwu zęba")),
 "de": dict(area="Arbeitsschwerpunkt", edu="Ausbildung", role="Rolle in der Klinik", rel="Passende Seiten", job="Zahnarzt", jobf="Zahnärztin", founder="Gründer und Inhaber der Klinik", owner="Klinikinhaber",
  note="Der Arbeitsschwerpunkt beschreibt die Behandlungen im Klinikalltag. Er ist keine Fachzahnarztbezeichnung.",
  plan_full="Behandlungsplanung, Komplettsanierungen, Zirkonrestaurationen und Smile Design", ortho="Kieferorthopädie", diag="Diagnostik und Behandlungsplanung",
  surg="Oral-, Mund-, Kiefer- und Gesichtschirurgie", perio="Parodontologie und Implantologie", endo="Endodontie (Wurzelkanalbehandlung)", prost="Prothetik und ästhetische Zahnheilkunde",
  dent="Zahnmedizin", s_ortho="Weiterbildung in Kieferorthopädie", s_surg="Weiterbildung in Mund-, Kiefer- und Gesichtschirurgie", m_perio="Master in Parodontologie und Implantologie",
  m_endo="Master in Endodontie", m_prost="Master in Prothetik",
  L=dict(imp="Zahnimplantate in der Türkei", a4="All-on-4", a6="All-on-6", zir="Zirkonkronen", emax="E-max-Veneers", hs="Hollywood Smile", gumimp="Zahnimplantate bei Parodontitis", nerve="Schmerzen am Zahnnerv")),
 "ro": dict(area="Domeniu de activitate", edu="Studii", role="Rol în clinică", rel="Pagini utile", job="Medic stomatolog", founder="Fondator și proprietar al clinicii", owner="Proprietar al clinicii",
  note="Domeniul de activitate descrie tratamentele de care medicul se ocupă zi de zi. Nu reprezintă un titlu de specialist.",
  plan_full="Planificarea tratamentului, reabilitare orală completă, restaurări din zirconiu și designul zâmbetului", ortho="Ortodonție", diag="Diagnostic și planificarea tratamentului",
  surg="Chirurgie orală și maxilo-facială", perio="Parodontologie și implantologie", endo="Endodonție (tratament de canal)", prost="Protetică și estetică dentară",
  dent="Medicină dentară", s_ortho="Pregătire în ortodonție", s_surg="Pregătire în chirurgie orală și maxilo-facială", m_perio="Masterat în parodontologie și implantologie",
  m_endo="Masterat în endodonție", m_prost="Masterat în protetică dentară",
  L=dict(imp="implanturi dentare în Turcia", a4="All-on-4", a6="All-on-6", zir="coroane de zirconiu", emax="fațete E-max", hs="zâmbet Hollywoodian", gumimp="implant dentar cu boală gingivală", nerve="durerea nervului dentar")),
 "ru": dict(area="Направление работы", edu="Образование", role="Роль в клинике", rel="Полезные страницы", job="Стоматолог", founder="Основатель и владелец клиники", owner="Владелец клиники",
  note="Направление работы описывает лечение, которым врач занимается ежедневно. Это не звание специалиста.",
  plan_full="Планирование лечения, полное восстановление зубов, циркониевые реставрации и дизайн улыбки", ortho="Ортодонтия", diag="Диагностика и планирование лечения",
  surg="Хирургия полости рта и челюстно-лицевая хирургия", perio="Пародонтология и имплантация", endo="Эндодонтия (лечение корневых каналов)", prost="Ортопедическая и эстетическая стоматология",
  dent="Стоматология", s_ortho="Подготовка по ортодонтии", s_surg="Подготовка по челюстно-лицевой хирургии", m_perio="Магистратура по пародонтологии и имплантологии",
  m_endo="Магистратура по эндодонтии", m_prost="Магистратура по ортопедической стоматологии",
  L=dict(imp="зубные импланты в Турции", a4="All-on-4", a6="All-on-6", zir="циркониевые коронки", emax="виниры E-max", hs="голливудская улыбка", gumimp="импланты при заболеваниях дёсен", nerve="боль в нерве зуба")),
}
FEMALE = {"selen-elif-merey", "duygu-kolay-toklu", "funda-ozen", "ayse-kuskacmaz", "ayse-boharali"}
# (old, new) sentences; "…" in old = anything up to the next words inside the same paragraph
A, M, S, B, KA, BO, KU, DU, FU, BU, IS, IL = "mustafa-akca mehmet-onur-merey selen-elif-merey ali-burak-bozkurt ali-burak-kacmaz ayse-boharali ayse-kuskacmaz duygu-kolay-toklu funda-ozen mehmet-buyuktarakci omer-isen ozer-ilhan".split()
FIX = {
 "pl": {
  A: [("Jego wyczucie estetyki…na światowym poziomie.", "W pracy zwraca uwagę na estetykę i dokładność.")],
  S: [("dr n. med. Selen", "lek. dent. Selen"), ("Jej precyzyjne podejście w połączeniu…wyniki zabiegów.", "Celem jej pracy są bezpieczne i przewidywalne zabiegi.")],
  B: [("Specjalista estetyki", "Stomatolog estetyczny"), ("Znany z wyjątkowego talentu…wyników klinicznych.", "Dba o to, by każde leczenie rozpoczynało się od dokładnej diagnozy i przemyślanego planu."),
      ("Dba o to, by każda terapia…wyników klinicznych.", "Dba o to, by każde leczenie rozpoczynało się od dokładnej diagnozy i przemyślanego planu.")],
  BO: [("Dr n. med. Ayşe", "Dr. Ayşe")],
  KU: [("i w krótkim czasie wyróżniła się jako wschodząca gwiazda w dziedzinie protetyki stomatologicznej", "i zajmuje się protetyką stomatologiczną"),
       ("Jej praca odzwierciedla…oraz funkcjonalności.", "W swojej pracy łączy dokładność z wyczuciem estetyki.")],
  BU: [("<p>Chirurg stomatolog / periodontolog</p>", "<p>Lekarz dentysta | Periodontologia i implantologia</p>"), ("specjalizuje się w leczeniu chorób dziąseł, chirurgii implantologicznej i zaawansowanej opiece periodontologicznej", "zajmuje się leczeniem chorób dziąseł, chirurgią implantologiczną i zaawansowaną opieką periodontologiczną"),
       ("Specjalizuje się w leczeniu chorób dziąseł, chirurgii implantologicznej i zaawansowanej opiece periodontologicznej", "Zajmuje się leczeniem chorób dziąseł, chirurgią implantologiczną i zaawansowaną opieką periodontologiczną"),
       ("to jedna ze specjalizacji dr.", "to jeden z obszarów pracy dr.")],
  IL: [("Jego podejście zorientowane na pacjenta i najwyższy…oczekiwania.", "W leczeniu kieruje się potrzebami pacjenta i dba o szczegóły techniczne.")]},
 "de": {
  A: [("Sein feines ästhetisches Gespür…Weltklasseniveau.", "Bei seiner Arbeit achtet er auf Ästhetik und Genauigkeit.")],
  M: [("Er ist Experte für anspruchsvolle chirurgische Eingriffe, darunter", "Seine Schwerpunkte sind chirurgische Eingriffe wie"), ("Seine chirurgische Präzision, seine…Gesichtschirurgie.", "Er legt Wert auf präzises Arbeiten und eine patientenorientierte Betreuung.")],
  S: [("Ihr durchdachter Ansatz…Ergebnisse.", "Ihr Ziel sind sichere und vorhersehbare Eingriffe.")],
  B: [("Spezialist für Ästhetik |", "Ästhetischer Zahnarzt |"), ("ist Spezialist für Ästhetik bei", "ist ästhetischer Zahnarzt bei"), ("Bekannt für seinen außergewöhnlichen…klinische Ergebnisse.", "Er sorgt dafür, dass jede Behandlung mit einer genauen Diagnose und einem durchdachten Plan beginnt."),
      ("Er sorgt dafür, dass jede Behandlung mit höchster…vorhersehbare Ergebnisse.", "Er sorgt dafür, dass jede Behandlung mit einer genauen Diagnose und einem durchdachten Plan beginnt.")],
  BO: [("die optisch makellos und funktionell überlegen sind…Vertrauen ihrer Patienten.", "bei denen Aussehen und Funktion gleichermaßen zählen.")],
  KU: [("und machte sich schnell als aufstrebender Star der zahnärztlichen Prothetik einen Namen", "und arbeitet in der zahnärztlichen Prothetik"), ("Ihre Arbeit spiegelt…Niveau suchen.", "In ihrer Arbeit verbindet sie Genauigkeit mit ästhetischem Feingefühl.")],
  DU: [("<p>Endodontologin (Fachzahnärztin)</p>", "<p>Zahnärztin | Endodontie</p>"), ("Endodontologin (Fachzahnärztin) bei", "Endodontologin bei"), ("Fachzahnärztin für Endodontie bei", "Zahnärztin mit Schwerpunkt Endodontie bei"),
       ("Sie genießt hohes Ansehen…endodontischen Fällen.", "Sie führt Wurzelkanalbehandlungen unter dem Mikroskop durch und behandelt komplexe endodontische Fälle."),
       ("Bekannt dafür, Zähne zu retten…erfolgreiche Behandlungen.", "Ihr Ziel ist es, den eigenen Zahn möglichst zu erhalten."),
       ("; bekannt ist sie dafür, Zähne zu retten, die anderswo als nicht behandelbar galten.", "."),
       ("durch und verbindet modernste Technologie…nicht behandelbar galten.", "durch, mit dem Ziel, den eigenen Zahn möglichst zu erhalten.")],
  FU: [("<p>Ästhetische Zahnärztin / Prothetikerin</p>", "<p>Zahnärztin | Prothetik und ästhetische Zahnheilkunde</p>")],
  BU: [("kennen: Oralchirurg und Parodontologe bei", "kennen: Zahnarzt mit Schwerpunkt Parodontologie bei"), (", Türkei: Zahnfleisch und Implantate. Jetzt anfragen.", ", Türkei. Jetzt Beratung anfragen."), ("ist Oralchirurg und Parodontologe bei", "ist Zahnarzt mit Schwerpunkt Parodontologie und Implantologie bei"), ("<p>Oralchirurg / Parodontologe</p>", "<p>Zahnarzt | Parodontologie und Implantologie</p>"),
       ("ist auf die Behandlung von Zahnfleischerkrankungen, Implantatchirurgie und fortgeschrittene Parodontaltherapie spezialisiert", "behandelt Zahnfleischerkrankungen und führt Implantatchirurgie und fortgeschrittene Parodontaltherapie durch"),
       ("Erfolg von Implantaten zu sichern", "Erfolg von Implantaten zu unterstützen")],
  IS: [("kennen: Fachzahnarzt für Kieferorthopädie und", "kennen: Kieferorthopäde und"), ("ist er der Visionär hinter der fortschrittlichen kieferorthopädischen Planung und dem langfristig angelegten Smile Design", "verantwortet er die kieferorthopädische Planung und das langfristig angelegte Smile Design"),
       ("Er steht hinter der fortschrittlichen…in der Gesichtsästhetik.", "Er arbeitet mit modernen kieferorthopädischen Systemen und plant Behandlungen mit Blick auf langfristiges Smile Design und Gesichtsästhetik."), ("Bekannt für seine Meisterschaft…stabile Ergebnisse.", "Er arbeitet mit modernen kieferorthopädischen Systemen und achtet auf die Gesichtsästhetik.")],
  IL: [("durch äußerst langlebige", "durch langlebige"), ("Seine patientenorientierte Philosophie…übertreffen.", "Er arbeitet patientenorientiert und achtet auf technische Details.")]},
 "ro": {
  A: [("Viziunea sa estetică rafinată…clasă mondială.", "În activitatea sa acordă atenție esteticii și preciziei.")],
  M: [("Este expert în proceduri chirurgicale avansate, inclusiv", "Efectuează proceduri chirurgicale avansate, inclusiv"), ("Turcia, expert în implanturi.", "Turcia: implanturi dentare."), ("Precizia chirurgicală, deciziile…maxilo-facială.", "Pune accent pe precizia chirurgicală și pe grija centrată pe pacient.")],
  S: [("Turcia, expertă în implantologie.", "Turcia: implantologie."), ("Abordarea sa rafinată…superioare.", "Scopul său este ca intervențiile să fie sigure și previzibile.")],
  B: [("Specialist în estetică dentară |", "Medic stomatolog estetician |"), ("este specialist în estetică dentară și", "este medic stomatolog estetician și"), ("activitatea de specialist în estetică dentară", "activitatea de medic stomatolog estetician"),
      ("Cunoscut pentru intuiția…de succes.", "Se asigură că fiecare tratament începe cu un diagnostic precis și cu o planificare atentă.")],
  BO: [("impecabile din punct de vedere vizual…încrederea pacienților.", "la care contează atât aspectul, cât și funcția.")],
  KU: [("și s-a remarcat rapid ca o stea în ascensiune în protetica dentară", "și lucrează în domeniul proteticii dentare"), ("Munca sa reflectă…înalt nivel.", "În munca sa îmbină precizia cu sensibilitatea estetică.")],
  DU: [("<p>Medic endodont (specialist)</p>", "<p>Medic stomatolog | Endodonție</p>"), ("medic endodont (specialist) la", "medic endodont la"), ("medic endodont specialist la", "medic endodont la"), ("Turcia, expert în tratamente de canal", "Turcia, pentru tratamente de canal"),
       ("Este foarte respectată pentru abilitățile…complexe.", "Efectuează tratamente de canal sub microscop și tratează cazuri endodontice complexe."),
       ("Este foarte respectată pentru tratamentele de canal…remarcabilă.", "Efectuează tratamente de canal sub microscop și tratează cazuri endodontice complexe."),
       ("Cunoscută pentru salvarea…ridicate de succes.", "Scopul său este păstrarea dintelui natural ori de câte ori este posibil."), (", inclusiv dinți considerați netratabili în alte clinici", "")],
  FU: [("<p>Medic stomatolog estetician / Medic protetician</p>", "<p>Medic stomatolog | Protetică și estetică dentară</p>")],
  BU: [("Büyüktarakçı, chirurg oral și parodontolog la", "Büyüktarakçı, medic stomatolog în parodontologie la"), ("este chirurg oral și medic parodontolog la", "este medic stomatolog cu activitate în parodontologie și implantologie la"), ("<p>Chirurg oral / Medic parodontolog</p>", "<p>Medic stomatolog | Parodontologie și implantologie</p>"),
       ("este specializat în tratamentul bolilor gingivale, chirurgia implantară și îngrijirea", "se ocupă de tratamentul bolilor gingivale, de chirurgia implantară și de îngrijirea"),
       ("Este specializat în tratamentul bolilor gingivale, chirurgia implantară și îngrijirea", "Se ocupă de tratamentul bolilor gingivale, de chirurgia implantară și de îngrijirea")],
  IS: [("medic ortodont specialist și", "medic ortodont și"), ("este vizionarul din spatele planificării ortodontice avansate și al designului zâmbetului pe termen lung", "răspunde de planificarea ortodontică și de designul zâmbetului pe termen lung"), ("Renumit pentru măiestria…stabile.", "Lucrează cu sisteme ortodontice moderne și acordă atenție esteticii faciale.")],
  IL: [("extrem de durabile și superioare din punct de vedere estetic", "durabile și estetice"), ("Filosofia sa centrată pe pacient și excelența…așteptările.", "Lucrează centrat pe pacient și acordă atenție detaliilor tehnice.")]},
 "ru": {
  A: [("он признан экспертом в полной реабилитации полости рта, циркониевых реставрациях и комплексном преображении улыбки", "он занимается полной реабилитацией полости рта, циркониевыми реставрациями и комплексным преображением улыбки"), ("Он признан экспертом в полной реабилитации полости рта, циркониевых реставрациях и комплексном преображении улыбки, а также в работе со сложными эстетическими случаями.", "Он занимается полной реабилитацией полости рта, циркониевыми реставрациями и комплексным преображением улыбки, а также сложными эстетическими случаями."), ("Тонкое эстетическое видение…мирового уровня.", "В работе он уделяет внимание эстетике и точности.")],
  M: [("Он эксперт в сложных хирургических вмешательствах, включая хирургическую имплантацию, костную пластику и сложное удаление зубов.", "Он проводит сложные хирургические вмешательства, включая имплантацию, костную пластику и сложное удаление зубов."), ("Хирургическая точность, уверенность…хирургии.", "В работе он делает упор на хирургическую точность и заботу о пациенте.")],
  S: [("Тонкий подход в сочетании…результаты.", "Её цель — безопасные и предсказуемые операции.")],
  B: [("Специалист по эстетической стоматологии |", "Стоматолог-эстетист |"), ("— специалист по эстетической стоматологии и", "— стоматолог-эстетист и"), ("работы специалистом по эстетической стоматологии", "работы стоматологом-эстетистом"),
      ("Известный исключительной диагностической…клинических результатов.", "Он следит за тем, чтобы каждое лечение начиналось с точной диагностики и продуманного плана.")],
  BO: [(", безупречные внешне и превосходные…доверие пациентов.", ", в которых важны и внешний вид, и функция.")],
  KU: [("и быстро проявила себя как восходящая звезда ортопедической стоматологии", "и работает в области ортопедической стоматологии"), ("В её работе идеально сочетаются…высоком уровне.", "В работе она сочетает точность и эстетическое чутьё.")],
  DU: [("<p>Эндодонтист (специалист)</p>", "<p>Стоматолог | Эндодонтия</p>"), ("эндодонтист (специалист) в", "эндодонтист в"),
       ("Её высоко ценят за исключительное…случаях.", "Она лечит корневые каналы под микроскопом и ведёт сложные эндодонтические случаи."),
       ("Её высоко ценят за лечение…интуицией.", "Она лечит корневые каналы под микроскопом и ведёт сложные эндодонтические случаи."),
       ("Известная тем, что сохраняет…лечение.", "Её цель — по возможности сохранить собственный зуб пациента."), (", в том числе за зубы, которые в других клиниках считали безнадёжными", "")],
  FU: [("<p>Стоматолог-эстетист / Ортопед-стоматолог</p>", "<p>Стоматолог | Ортопедическая и эстетическая стоматология</p>")],
  BU: [("— хирург-стоматолог и пародонтолог клиники", "— стоматолог (пародонтология) клиники"), ("— хирург-стоматолог и пародонтолог в", "— стоматолог, работающий в области пародонтологии и имплантации, в"), ("<p>Хирург-стоматолог / Пародонтолог</p>", "<p>Стоматолог | Пародонтология и имплантация</p>"),
       ("специализируется на лечении заболеваний дёсен, хирургической имплантации и углублённой пародонтологической помощи", "занимается лечением заболеваний дёсен, хирургической имплантацией и углублённой пародонтологической помощью")],
  IS: [("он является идейным вдохновителем передового ортодонтического планирования и долгосрочного дизайна улыбки", "он отвечает за ортодонтическое планирование и долгосрочный дизайн улыбки"), ("Dr. Ömer İsen является идейным вдохновителем передового ортодонтического планирования и долгосрочного дизайна улыбки", "Dr. Ömer İsen отвечает за ортодонтическое планирование и долгосрочный дизайн улыбки"), ("Признанный мастер…стабильных результатов.", "Он работает с современными ортодонтическими системами и уделяет внимание эстетике лица.")],
  IL: [("исключительно прочные и эстетически совершенные", "прочные и эстетичные"), ("Ориентированность на пациента и техническое…ожидания.", "Он ориентируется на потребности пациента и внимателен к техническим деталям.")]},
}
# On-page SEO for de/ro/ru (pages new since the relaunch, no search history): image alt/title, H2 with the area of work,
# heading order, breadcrumb and links between doctors. H1, title and URL stay.
SEO = {
 "de": dict(alt="{n}, {j} bei Akdeniz Dental in Antalya", h2="{n} in Antalya: {a}", old=" – Fachgebiete bei Akdeniz Dental, Antalya", team="Unser Team", home="Startseite", all="Weitere Ärzte", split="Bekannt für ihr außergewöhnliches",
  a=dict(plan_full="Zirkonkronen und Smile Design", ortho="Kieferorthopädie und Smile Design", surg="Kieferchirurgie und Implantate", endo="Wurzelkanalbehandlung")),
 "ro": dict(alt="{n}, {j} la Akdeniz Dental în Antalya", h2="{n} în Antalya: {a}", old=" – domenii de expertiză la Akdeniz Dental, Antalya", team="Echipa noastră", home="Acasă", all="Alți medici", split="Renumită pentru ochiul",
  a=dict(plan_full="coroane de zirconiu și designul zâmbetului", ortho="ortodonție și designul zâmbetului", surg="chirurgie orală și implanturi dentare", endo="tratament de canal")),
 "ru": dict(alt="{n}, {j} клиники Akdeniz Dental в Анталье", h2="{n} в Анталье: {a}", old=" — направления работы в Akdeniz Dental, Анталья", team="Наша команда", home="Главная", all="Другие врачи", split="Известная исключительным",
  a=dict(plan_full="циркониевые коронки и дизайн улыбки", ortho="ортодонтия и дизайн улыбки", surg="челюстно-лицевая хирургия и импланты", endo="лечение корневых каналов")),
}
NAME = {s: re.search(r'<div class="col-md-3">.*?<(?:h3|p class="h3"[^>]*)>(.*?)</', (SITE / f"de/{s}.html").read_text("utf-8"), re.S).group(1).strip() for s in DOC}
def seo(txt, lang, slug):
    c, t, n = SEO[lang], T[lang], NAME[slug]; job = t.get("jobf", t["job"]) if slug in FEMALE else t["job"]; key = DOC[slug][0]
    alt = c["alt"].format(n=n, j=job if lang == "de" else job[0].lower() + job[1:])
    area = c["a"].get(key) or (t[key] if lang == "de" else t[key][0].lower() + t[key][1:]); h2 = c["h2"].format(n=n, a=area)
    i = txt.index('<div class="col-md-3">'); j = txt.index('<div class="col-md-9 card">'); side = txt[i:j]
    side = re.sub(r'\balt="[^"]*"', f'alt="{alt}"', side, count=1); side = re.sub(r'\btitle="[^"]*"', f'title="{n}"', side, count=1)
    side = re.sub(r"<h3>(.*?)</h3>", r'<p class="h3" style="font-size:26px;font-weight:700;line-height:36px;color:#130947">\1</p>', side); txt = txt[:i] + side + txt[j:]
    txt = txt.replace(f'<h2 class="ad-h2">{n}{c["old"]}</h2>', f'<h2 class="ad-h2">{h2}</h2>')
    if f">{h2}</h2>" not in txt:  # page without a second section: split the paragraph
        assert txt.count("<p>") and re.search(r"\. " + c["split"], txt), (lang, slug)
        txt = re.sub(r"\. " + c["split"], f'.</p>\n\t\t\t\t\t\t<h2 class="ad-h2">{h2}</h2>\n\t\t\t\t\t\t<p>{c["split"]}', txt, count=1)
    if "og:image:alt" not in txt: txt = re.sub(r'([ \t]*<meta property="og:image" content="[^"]*" ?/?>\n)', lambda m: m[1] + f'\t<meta property="og:image:alt" content="{alt}" />\n', txt, count=1)
    assert "og:image:alt" in txt, slug
    url = BASE + lang; item = lambda k, name, u: {"@type": "ListItem", "position": k, "name": name, "item": u}
    crumb = {"@type": "BreadcrumbList", "itemListElement": [item(1, c["home"], url), item(2, c["team"], url + "/our-team"), item(3, n, f"{url}/{slug}")]}
    def rep(m):
        d = json.loads(m[2])
        if d.get("@type") != "ProfilePage": return m[0]
        d["breadcrumb"] = crumb; d["dateModified"] = "2026-12-28"
        return m[1] + "\n" + json.dumps(d, ensure_ascii=False, indent=1) + "\n\t" + m[3]
    txt = re.sub(r'(<script type="application/ld\+json">)(.*?)(</script>)', rep, txt, flags=re.S)
    others = ", ".join(f'<a href="/{lang}/{s}">{NAME[s]}</a>' for s in DOC if s != slug)
    return txt.replace("\n\t\t\t<!-- doctor:end -->", f'\n\t\t\t<p>{c["all"]}: {others}. <a href="/{lang}/our-team">{c["team"]}</a></p>\n\t\t\t<!-- doctor:end -->')
def pattern(old):
    part = lambda s: r"\s+".join(re.escape(w) for w in re.split(r"\s+", s))
    return re.compile(r'[^<"]*?'.join(part(x) for x in old.split("…")))
BLOCK = re.compile(r"\n[ \t]*<!-- doctor:start -->.*?<!-- doctor:end -->", re.S)
def block(lang, slug):
    t = T[lang]; area, role, edu, links = DOC[slug]; rows = [(t["area"], t[area])]
    if role: rows.append((t["role"], t[role]))
    rows.append((t["edu"], "<br>".join(f"{t[k]}: {u}" + (f", {y}" if y else "") for k, u, y in edu)))
    for k in links: assert (SITE / lang / f"{SLUG[k]}.html").exists(), SLUG[k]
    a = ", ".join(f'<a href="/{lang}/{SLUG[k]}">{t["L"][k]}</a>' for k in links)
    tr = "".join(f'<tr><th scope="row" style="width:32%">{h}</th><td>{v}</td></tr>' for h, v in rows)
    i = "\n\t\t\t"
    return f'{i}<!-- doctor:start -->{i}<table class="table table-bordered mt-3"><tbody>{tr}</tbody></table>{i}<p>{t["rel"]}: {a}.</p>{i}<p><small>{t["note"]}</small></p>{i}<!-- doctor:end -->'
def person(lang, slug):
    en = (SITE / f"{slug}.html").read_text("utf-8"); t = T[lang]
    p = next(x for s in re.findall(r'<script type="application/ld\+json"[^>]*>(.*?)</script>', en, re.S) for x in json.loads(s).get("@graph", []) if x.get("@type") == "Person")
    area, _, edu, _ = DOC[slug]; unis = list(dict.fromkeys(u for _, u, _ in edu))
    return {"@type": "Person", "@id": p["@id"], "name": p["name"], "url": p["url"], "image": p["image"]["url"] if isinstance(p["image"], dict) else p["image"],
            "jobTitle": t.get("jobf", t["job"]) if slug in FEMALE else t["job"], "knowsAbout": t[area], "worksFor": {"@id": BASE + "#clinic"},
            "alumniOf": [{"@type": "CollegeOrUniversity", "name": u} for u in unis]}
def add_person(txt, lang, slug):
    done = []
    def rep(m):
        d = json.loads(m.group(2))
        if done: return m.group(0)
        pid = BASE + slug + "#person"
        if d.get("@type") == "ProfilePage":  # de/ro/ru: single object
            done.append(1); d["mainEntity"] = person(lang, slug)
            return m.group(1) + "\n" + json.dumps(d, ensure_ascii=False, indent=1) + "\n\t" + m.group(3)
        if not any(x.get("@type") == "MedicalWebPage" for x in d.get("@graph", [])): return m.group(0)
        done.append(1)
        d["@graph"] = [x for x in d["@graph"] if x.get("@id") != pid] + [person(lang, slug)]
        next(x for x in d["@graph"] if x.get("@type") == "MedicalWebPage")["mainEntity"] = {"@id": pid}
        return m.group(1) + "\n" + json.dumps(d, ensure_ascii=False, indent=1) + "\n\t" + m.group(3)
    out = re.sub(r'(<script type="application/ld\+json">)(.*?)(</script>)', rep, txt, flags=re.S); assert done, slug
    return out
def main():
    lang = sys.argv[sys.argv.index("--lang") + 1]; assert lang in T; n = 0
    for slug in DOC:
        rel = f"{lang}/{slug}"; title_only = rel == "pl/ayse-boharali"
        if rel in PROTECTED and not title_only: print("korunan, atlandı:", rel); continue
        f = SITE / f"{rel}.html"; src = txt = f.read_bytes().decode("utf-8")
        for old, new in FIX[lang].get(slug, []):
            txt, c = pattern(old).subn(lambda m: new, txt)
            if not c and new and new.strip("., ") not in re.sub(r"\s+", " ", txt): print("  BULUNAMADI", rel, "|", old[:70])
        if not title_only:
            txt = BLOCK.sub("", txt); i = txt.index('<div class="card-body">'); end = txt.index("</div>", i); last = txt.rindex("</p>", i, end) + 4
            txt = add_person(txt[:last] + block(lang, slug) + txt[last:], lang, slug)
            if lang in SEO: txt = seo(txt, lang, slug)
        if txt != src: f.write_bytes(txt.encode("utf-8")); n += 1
    print(lang, "değişen sayfa:", n)
if __name__ == "__main__": main()
