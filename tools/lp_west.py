"""Dutch, Portuguese and Spanish ad pages in the shared pattern (lp_local.build), plus their thank-you pages.
python3 tools/lp_west.py plain OUT_DIR   real pages, outside site/, for tests
python3 tools/lp_west.py site            writes site/{nl,pt,es}/lp-*.html and thank-you.html
Prices, visits, payment and guarantee: the same facts as the RO/RU ad pages and the live nl/pt/es pages.
Elif answers Dutch patients in English; Thuani answers in Portuguese and Spanish. No coordinator photo yet: initial shown."""
import html, pathlib, re, sys
from urllib.parse import quote
import lp_unified as U, lp_local as L
e = html.escape; N = "&nbsp;"
def T(**k): return dict(photo="PHOTO", **k)
L.T.update(
 nl=T(phone="905412483562", person="Elif", h="Vraag je prijs aan", sub="Elif antwoordt op WhatsApp, in het Engels.", name="Voornaam", tel="WhatsApp-nummer", ph="+31 6…", btn="Stuur mij de prijs", unsure="Weet ik nog niet",
  alt="WhatsApp naar Elif", err="Controleer je naam en je nummer met landcode.", cap="Vink ‘Ik ben geen robot’ aan en verstuur opnieuw.", fail="Je aanvraag is misschien niet aangekomen. Probeer het opnieuw of stuur Elif een bericht op WhatsApp.",
  note="We gebruiken je gegevens alleen om je te antwoorden. Stuur hier geen medische documenten.", trust=["5,0 op Google, 1.259 reviews", "Vergunning voor medisch toerisme van het Turkse ministerie van Volksgezondheid", "Eigen tandtechnisch laboratorium"],
  film_h="Patiënten vertellen over hun behandeling", film_note="De video laadt vanaf YouTube als je erop klikt. De patiënten spreken Engels.", bar="Mijn prijs", pv="Voorbeeld: het formulier wordt niet verzonden.",
  ty=("Bedankt, je aanvraag is verstuurd", "Elif antwoordt je op WhatsApp, in het Engels. Heb je een röntgenfoto of een foto van je tanden? Stuur die alvast mee.", "Terug naar de website")),
 pt=T(phone="905016920749", person="Thuani", h="Peça o seu preço", sub="Thuani responde no WhatsApp, em português.", name="Nome", tel="Número de WhatsApp", ph="+351 9…", btn="Quero saber o preço", unsure="Ainda não sei",
  alt="Escrever à Thuani", err="Verifique o nome e o número, com o indicativo do país.", cap="Assinale «Não sou um robô» e envie outra vez.", fail="O pedido pode não ter chegado. Tente outra vez ou escreva à Thuani no WhatsApp.",
  note="Usamos os seus dados apenas para lhe responder. Não envie documentos clínicos por aqui.", trust=["5,0 no Google, 1.259 avaliações", "Autorização de turismo médico do Ministério da Saúde da Turquia", "Laboratório dentário próprio"],
  film_h="Pacientes falam do tratamento", film_note="O vídeo carrega do YouTube quando carregar nele. Os pacientes falam em inglês.", bar="O meu preço", pv="Pré-visualização: o formulário não é enviado.",
  ty=("Obrigado, o seu pedido foi enviado", "Thuani responde-lhe no WhatsApp, em português. Tem uma radiografia ou uma fotografia dos dentes? Pode enviá-la já.", "Voltar ao site")),
 es=T(phone="905016920749", person="Thuani", h="Pide tu precio", sub="Thuani te responde por WhatsApp, en español.", name="Nombre", tel="Número de WhatsApp", ph="+34 6…", btn="Quiero saber el precio", unsure="Todavía no lo sé",
  alt="Escribir a Thuani", err="Revisa tu nombre y tu número, con el prefijo del país.", cap="Marca «No soy un robot» y envíalo otra vez.", fail="Puede que tu solicitud no haya llegado. Inténtalo otra vez o escribe a Thuani por WhatsApp.",
  note="Usamos tus datos solo para responderte. No envíes aquí documentos médicos.", trust=["5,0 en Google, 1.259 reseñas", "Autorización de turismo médico del Ministerio de Sanidad de Turquía", "Laboratorio dental propio"],
  film_h="Los pacientes cuentan su tratamiento", film_note="El vídeo se carga desde YouTube al pulsarlo. Los pacientes hablan en inglés.", bar="Mi precio", pv="Vista previa: el formulario no se envía.",
  ty=("Gracias, tu solicitud se ha enviado", "Thuani te responde por WhatsApp, en español. ¿Tienes una radiografía o una foto de tus dientes? Puedes enviarla ya.", "Volver a la web")))

img = lambda src, w, h, alt: f'<img loading="lazy" src="/images/{src}" width="{w}" height="{h}" alt="{e(alt)}">'
sec = lambda h, body, cls="", top=True: f'<section{f""" class="{cls}" """.rstrip() if cls else ""}{"" if top else " style=" + chr(34) + "padding-top:0" + chr(34)}><div class="w"><h2>{h}</h2>{body}</div></section>'
def arch(h, cap, one, both, a4, a6, note, cta=True):
    return sec(h, f'<table class="pt"><thead><tr><th scope="col">{cap}</th><th scope="col">All-on-4<small>{a4}</small></th><th scope="col">All-on-6<small>{a6}</small></th></tr></thead><tbody><tr><td>{one[0]}</td><td>{one[1]}</td><td>{one[2]}</td></tr><tr><td>{both[0]}</td><td>{both[1]}</td><td>{both[2]}</td></tr></tbody></table><p class="note">{note}</p>' + ("{CTA}" if cta else ""))
def crowns(h, rows, note, top=True): return sec(h, f'<ul class="pl">{"".join(f"<li><span>{a}<small>{s}</small></span><b>{p}</b></li>" for a, s, p in rows)}</ul><p class="note">{note}</p>{{CTA}}', top=top)
def inc(h, items, eh, et): return sec(h, f'<ul>{"".join(f"<li>{i}</li>" for i in items)}</ul><div class="exc"><h3>{eh}</h3><p>{et}</p></div>', "inc", False)
def strip(h, pics, alt, note): return f'<section class="res"><div class="w"><h2>{h}</h2></div><div class="strip" tabindex="0" role="group" aria-label="{h}">{"".join(img(p, 480, 480, alt) for p in pics)}</div><div class="w"><p class="note">{note}</p>{{CTA}}</div></section>'
def steps(h, st): return sec(h, f'<ol>{"".join(f"<li><div><h3>{a}</h3><p>{t}</p></div></li>" for a, t in st)}</ol>')
def clinic(h, alts, note): return sec(h, f'<div class="clin">{img("homepage-1/portfolio/clinic-1.webp", 770, 770, alts[0])}{img("homepage-1/portfolio/clinic-5-480.webp", 480, 480, alts[1])}{img("homepage-1/portfolio/clinic-3-480.webp", 480, 480, alts[2])}</div><p class="note">{note}</p>', top=False)
def docs(h, ds): return sec(h, f'<div class="docs">{"".join(f"""<div class="doc">{img(f"homepage-1/team/{i}-480.webp", 480, 600, n)}<h3>{n}</h3><p>{r}</p></div>""" for i, n, r in ds)}</div>', top=False)
def revs(h, rs, note, link): return sec(h, f'<div class="revs">{"".join(f"<blockquote><p>{t}</p><cite>{n}</cite></blockquote>" for t, n in rs)}</div><p class="note">{note} <a href="https://www.google.com/maps?cid=17203087416811821981" target="_blank" rel="noopener">{link}</a></p>', top=False)
def faq(h, qs, first_open=False): return sec(h, "".join(f"<details{' open' if first_open and not i else ''}><summary>{q}</summary><p>{a}</p></details>" for i, (q, a) in enumerate(qs)), "faq")
def lab(h, t, alt): return f'<section style="padding-top:0"><div class="w lab">{img("akdeniz-dental-lab/lab-10.webp", *LAB, alt)}<div><h2>{h}</h2><p>{t}</p></div></div></section>'
end = lambda h, t: f'<section class="end"><div class="w"><h2>{h}</h2><p>{t}</p>{{CTA}}</div></section>'
from PIL import Image
LAB = Image.open(U.SITE / "images/akdeniz-dental-lab/lab-10.webp").size
A6 = ["all-on-6-dental-implants-01-480.webp"] + [f"gallery/before-after{n}-480.webp" for n in (6, 12, 10, 44, 33)]
KR = [f"gallery/before-after{n}-480.webp" for n in (22, 43, 27, 42, 5, 18)]
MER, SEL, AKC, BOZ = "dr-mehmet-onur-merey", "dr-selen", "dr-mustafa-akca", "dr-ali-burak-bozkurt"
def foot(cert, home, site, alt=""): return f'<div class="w">{img("health-tourism-authorization-2026-small.webp", 320, 237, alt or cert)}<div><b>Özel Antalya Akdeniz Ağız ve Diş Sağlığı Polikliniği</b><br>{cert}<br>Çaybaşı, 1358. Sk. Premier Plaza D:1 B Blok, 07100 Muratpaşa/Antalya<br><a class="site" href="{home}">{site}</a></div></div>'
def page(file, code, title, desc, h1, lead, co, role, under, fig, msg, q, opts, ft, secs):
    l = file[:2]
    return dict(file=file, code=code, title=title, desc=desc, h1=h1, lead=lead, co=co, role=role, under=under, fig=fig, q=q, opts=opts, foot=ft, secs=secs,
      wa=f'https://api.whatsapp.com/send/?phone=%2B{L.T[l]["phone"]}&amp;text={quote(msg + " [" + code + "]", safe="")}')
FIG6 = lambda alt, cap: f'<img class=crop src="/images/all-on-6-dental-implants-01.webp" width="1080" height="1080" alt="{alt}"><figcaption>{cap}</figcaption>'
FIGK = lambda alt, cap: f'<img src="/images/gallery/before-after10.webp" width="700" height="700" alt="{alt}"><figcaption>{cap}</figcaption>'

# ---------- Nederlands
E = lambda n: f"€{N}{n}"
nl_foot = foot("Vergunning voor internationaal medisch toerisme, Turks ministerie van Volksgezondheid", "/nl", "Website van de kliniek")
nl_co = ("Elif beantwoordt je vragen", "Coördinator van de kliniek, <nobr>spreekt Engels</nobr>")
nl_under = "Geen röntgenfoto? Een foto van je tanden met je telefoon is genoeg om te beginnen. Je krijgt gratis een schriftelijk plan met de prijs."
nl_clinic = clinic("De kliniek en het laboratorium in Antalya", ("Wachtruimte van Akdeniz Dental", "Receptie van de kliniek", "Ingang van de kliniek"), "Wachtruimte, receptie en ingang. De kronen maken we in ons eigen laboratorium.")
nl_rev = ("Fragmenten uit reviews van patiënten, door ons vertaald.", "Reviews op Google")
nl_pay_card = "Contant zonder toeslag, of met een kaart met 5% toeslag."
P = [page("nl/lp-implantaten", "NL-IMP", "Implantaten Turkije: prijzen van All-on-4 en All-on-6 — Akdeniz Dental",
  f"Tandimplantaten in Turkije: All-on-4 vanaf {E('3.500')} per kaak, All-on-6 {E('4.000')}. Hotel en transfer inbegrepen. Schriftelijk plan met prijs, gratis.",
  f"Implantaten in Turkije: vaste tanden vanaf {E('3.500')} per kaak", f"All-on-4 kost {E('3.500')} per kaak, All-on-6 {E('4.000')}. Hotel met ontbijt en transfer zijn inbegrepen, de vlucht betaal je zelf. Mis je één tand? Een implantaat met kroon kost vanaf {E('450')}, zonder hotel.",
  *nl_co, nl_under, FIG6("Nieuwe All-on-6 tanden bij Akdeniz Dental", "All-on-6 in onze kliniek, na de behandeling."),
  "Hallo Elif! Ik wil graag een prijs voor implantaten. Ik kan een röntgenfoto sturen.", "Welke tanden wil je laten doen?", ["Bovenkaak", "Onderkaak", "Beide kaken", "Eén of enkele tanden"], nl_foot, [
  arch("Nieuw gebit in Turkije: kosten", "Pakket", ("Eén kaak", E("3.500"), E("4.000")), ("Beide kaken", E("6.000"), E("6.700")), "4 implantaten per kaak", "6 implantaten per kaak", "Met hotel en transfer. Het exacte bedrag staat in je schriftelijke plan, voordat de behandeling begint."),
  inc("Inbegrepen in het pakket", ["Osstem-implantaten en plaatselijke verdoving", "Tijdelijke brug", "Vaste brug met 12 zirkonia kronen per kaak", "Onderzoek, röntgenfoto en 3D-scan", "Hotel met ontbijt", "Transfer van en naar de luchthaven"], "Apart te betalen", f"De vluchten. Alleen als het nodig is: tand trekken {E('75–100')}, botopbouw {E('250')}, sinuslift {E('300')}."),
  sec("All-on-4 of All-on-6?", "<p>Bij All-on-4 rust het vaste gebit van één kaak op 4 implantaten, bij All-on-6 op 6. De tandarts adviseert na de 3D-scan wat bij jouw bot past.</p>", top=False),
  strip("Resultaten van onze patiënten", A6, "Tanden voor en na behandeling bij Akdeniz Dental", "Elke patiënt kreeg een andere behandeling. Jouw resultaat hangt af van je tanden en je bot."),
  steps("Zo verloopt de behandeling", [("Stuur je aanvraag", "Vertel wat je stoort en stuur een foto of röntgenfoto. Elif antwoordt in het Engels."), ("Eerste bezoek, 3 nachten", "Onderzoek, 3D-scan, plaatsen van de implantaten en de tijdelijke brug."), ("Thuis, meestal 3 tot 4 maanden", "De implantaten groeien vast in het bot."), ("Tweede bezoek, 4 of 5 nachten", "Passen en vastzetten van de zirkonia brug. 4 nachten voor één kaak, 5 voor beide.")]),
  nl_clinic, docs("Wie doet de operatie?", [(MER, "Dr. Mehmet Onur Merey", "Mond-, kaak- en aangezichtschirurg"), (SEL, "Dr. Selen Elif Merey", "Orale chirurgie")]),
  revs("Wat patiënten zeggen", [("Een zeer grondig proces van begin tot eind, en de nieuwe tanden zijn uitstekend.", "Stephen Frank"), ("Ik ben zo bang voor de tandarts dat ik tegen deze reis opzag. Zeggen dat ik aangenaam verrast ben, is zwak uitgedrukt.", "Joanne Hathaway")], *nl_rev),
  faq("Veelgestelde vragen", [("Zit ik tussen de bezoeken zonder tanden?", "Meestal niet. De tijdelijke brug is inbegrepen en wordt bij het eerste bezoek geplaatst. De tandarts bevestigt dat na de 3D-scan."),
   ("Kan ik in twee delen betalen?", f"Ja, bij All-on-4 en All-on-6. Voor één kaak betaal je bij het eerste bezoek {E('2.000')} (All-on-4) of {E('2.500')} (All-on-6) en de rest bij het tweede. Voor beide kaken 60% bij het eerste bezoek. Met een kaart komt er 5% bij."),
   ("Welke garantie krijg ik?", "Levenslang op de implantaten, met één controle per jaar in de kliniek in Antalya, en 5 jaar op de zirkonia brug."),
   ("Ik heb weinig bot. Kan het dan?", "Vaak wel. Soms is botopbouw nodig, dan duurt de behandeling langer. De tandarts beslist na de 3D-scan."),
   ("Kan ik in het Nederlands schrijven?", "Schrijven mag in het Nederlands. Elif antwoordt in het Engels."),
   ("Welke risico’s zijn er?", "Een implantaat kan niet vastgroeien en het tandvlees kan ontsteken. Roken, slecht ingestelde diabetes en tandvleesziekte vergroten het risico.")]),
  end("Weet wat jouw tanden kosten", "Eén kort formulier. Je zit nergens aan vast.")]),
 page("nl/lp-kronen", "NL-KRO", "Tanden Turkije: prijzen van zirkonia kronen — Akdeniz Dental",
  f"Nieuwe tanden in Turkije: zirkonia kroon {E('150')} per tand. 20 kronen met 5 nachten hotel en transfer {E('3.350')}. Schriftelijk plan met prijs, gratis.",
  f"Nieuwe tanden in Turkije: 20 zirkonia kronen {E('3.350')}", f"Met 5 nachten hotel en transfer, meestal in één bezoek. Eén kroon kost {E('150')}. De kliniek is in Antalya. De vlucht betaal je zelf.",
  *nl_co, "Geen röntgenfoto? Een foto van je tanden met je telefoon is genoeg om te beginnen. Je krijgt gratis een plan met het aantal kronen en de prijs.", FIGK("Patiënt van Akdeniz Dental voor en na de behandeling", "Een patiënt van onze kliniek. Elke behandeling is anders."),
  "Hallo Elif! Ik wil graag een prijs voor zirkonia kronen. Ik kan een foto en een röntgenfoto sturen.", "Hoeveel kronen wil je?", ["1–4 kronen", "Boven of onder", "Boven en onder"], nl_foot, [
  crowns("Tanden in Turkije: prijzen", [("24 kronen", "12 boven en 12 onder", E("3.600")), ("20 kronen", "10 boven en 10 onder", E("3.350")), ("16 kronen", "De tanden die je ziet als je lacht", E("2.800")), ("Eén kroon", "Zonder hotel en transfer", E("150"))], "Het exacte bedrag staat in je schriftelijke plan, voordat de behandeling begint."),
  inc("Inbegrepen in het pakket", ["Zirkonia kronen op je eigen tanden", "Onderzoek, röntgenfoto en behandelplan", "5 nachten hotel met ontbijt", "Transfer van en naar de luchthaven"], "Apart te betalen", f"De vluchten. Alleen als het nodig is: wortelkanaalbehandeling {E('250')} (tand met één wortel), tand trekken {E('75–100')}, nachtbitje {E('100')}. Mis je tanden? Dan is een apart plan met implantaten nodig."),
  lab("Je kronen komen uit ons eigen laboratorium", "De tandarts controleert kleur, pasvorm en beet voordat de kronen definitief vastzitten.", "Tandtechnisch laboratorium van Akdeniz Dental"),
  strip("Resultaten van onze patiënten", KR, "Tanden voor en na behandeling bij Akdeniz Dental", "Elke patiënt kreeg een andere behandeling. Jouw resultaat hangt af van je tanden."),
  steps("Zo verloopt de behandeling", [("Stuur je aanvraag", "Stuur een foto en een röntgenfoto. Elif antwoordt in het Engels en laat berekenen hoeveel kronen je nodig hebt."), ("Onderzoek in Antalya", "De tandarts kijkt naar je tanden, tandvlees en beet. Je kiest samen aantal, kleur en vorm."), ("Voorbereiding en tijdelijke tanden", "De tanden worden onder verdoving geslepen en gescand. Je zit niet zonder tanden."), ("Passen en plaatsen", "De tandarts controleert kleur, pasvorm en beet en zet de kronen vast. In totaal ongeveer 5 nachten.")]),
  nl_clinic, docs("Onze tandartsen", [(AKC, "Dr. Mustafa Akça", "Herstel van tanden en zirkonia werk"), (BOZ, "Dr. Ali Burak Bozkurt", "Esthetische tandheelkunde")]),
  revs("Wat patiënten zeggen", [("Ik heb 28 zirkonia kronen laten plaatsen. Een groot pluspunt: de behandeling gecombineerd met vakantie aan zee.", "Senator"), ("Uitstekende kliniek, aandachtige artsen, goede service.", "İrina Ceylan")], *nl_rev),
  faq("Veelgestelde vragen", [("Kroon of facing?", f"Een kroon bedekt de hele tand, een facing vooral de voorkant. Onze kliniek werkt vooral met zirkonia kronen. Een E-max facing kost vanaf {E('225')}. De tandarts legt per tand uit wat past."),
   ("Hoeveel kronen heb ik nodig?", "Zoveel als je probleem oplost, en niet meer. Een gezonde tand hoeft geen kroon om een pakket vol te maken."),
   ("Worden mijn tanden geslepen?", "Ja, voor een kroon wordt de tand geslepen en dat is niet terug te draaien. Is de tand grotendeels gezond, vraag dan naar een vulling of facing."),
   ("Hoe betaal ik?", nl_pay_card + " De kliniek biedt geen lening of betaling in termijnen."), ("Welke garantie krijg ik?", "Vijf jaar op de zirkonia kronen."),
   ("Welke risico’s zijn er?", "Tanden kunnen dagen of weken gevoelig zijn. Soms is later een wortelkanaalbehandeling nodig. Een kroon kan afbrokkelen.")]),
  end("Weet wat jouw tanden kosten", "Eén kort formulier. Je zit nergens aan vast.")])]

# ---------- Português (Portugal)
C = lambda n: f"{n}{N}€"
P.append(page("pt/lp-dentes", "PT-DEN", "Dentes na Turquia: preços de implantes e coroas — Akdeniz Dental",
  f"Dentes na Turquia: All-on-4 desde {C('3.500')} por maxilar, 20 coroas de zircónia {C('3.350')}. Hotel e transfer incluídos. Plano escrito gratuito, em português.",
  f"Dentes na Turquia: dentes fixos desde {C('3.500')} por maxilar", f"All-on-4 por {C('3.500')} e All-on-6 por {C('4.000')}, por maxilar. 20 coroas de zircónia por {C('3.350')}. Hotel e transfer incluídos, voo à parte. Clínica em Antalya, atendimento em português.",
  "Thuani responde-lhe", "Coordenação da clínica, <nobr>em português</nobr>", "Não tem radiografia? Uma fotografia dos dentes tirada com o telemóvel chega para começar. O plano escrito com o preço é gratuito.",
  FIG6("Dentes novos All-on-6 na Akdeniz Dental", "All-on-6 na nossa clínica, depois do tratamento."), "Olá Thuani! Gostaria de saber o preço para os meus dentes. Posso enviar uma radiografia.",
  "O que procura?", ["Maxilar completo sobre implantes", "Coroas de zircónia", "Um ou poucos implantes"], foot("Autorização de turismo médico internacional do Ministério da Saúde da Turquia", "/pt", "Site da clínica"), [
  arch("Dentes fixos sobre implantes: preço", "Pacote", ("Um maxilar", C("3.500"), C("4.000")), ("Dois maxilares", C("6.000"), C("6.700")), "4 implantes por maxilar", "6 implantes por maxilar", f"Com hotel e transfer. Um implante com coroa custa desde {C('450')}, sem hotel. O valor exato vem no plano escrito, antes de começar o tratamento."),
  crowns("Coroas de zircónia: preço", [("24 coroas", "12 em cima e 12 em baixo", C("3.600")), ("20 coroas", "10 em cima e 10 em baixo", C("3.350")), ("16 coroas", "Os dentes que se veem ao sorrir", C("2.800")), ("Uma coroa", "Sem hotel e transfer", C("150"))], "Os pacotes de coroas incluem 5 noites de hotel e transfer.", top=False),
  inc("Incluído nos pacotes", ["Consulta, radiografia e plano escrito", "Implantes Osstem e ponte provisória, no All-on-4 e All-on-6", "Ponte fixa com 12 coroas de zircónia por maxilar, no All-on-4 e All-on-6", "Anestesia local", "Hotel com pequeno-almoço", "Transfer do aeroporto, ida e volta"], "Pago à parte", f"Os voos. Só se for preciso: extração {C('75–100')}, enxerto ósseo {C('250')}, elevação do seio maxilar {C('300')}, desvitalização {C('250')} (dente com uma raiz)."),
  sec("Implantes ou coroas?", "<p>Se faltam muitos dentes ou se já não se podem salvar, a opção costuma ser dentes fixos sobre 4 ou 6 implantes. Se os seus dentes têm raízes saudáveis, podem bastar coroas. O médico dentista decide consigo depois do exame.</p>", top=False),
  strip("Resultados dos nossos pacientes", A6, "Dentes antes e depois do tratamento na Akdeniz Dental", "Cada paciente teve um tratamento diferente. O seu resultado depende dos dentes e do osso."),
  steps("Como decorre o tratamento", [("Envie o pedido", "Diga o que o incomoda e envie uma fotografia ou radiografia. Respondemos em português."), ("Implantes: 1.ª viagem, 3 noites", "Consulta, exame 3D, colocação dos implantes e ponte provisória."), ("Implantes: 2.ª viagem, 4 ou 5 noites", "Normalmente 3 a 4 meses depois. Prova e fixação da ponte de zircónia."), ("Coroas: uma viagem, cerca de 5 noites", "Preparação dos dentes, dentes provisórios, prova e fixação das coroas.")]),
  clinic("A clínica e o laboratório em Antalya", ("Sala de espera da Akdeniz Dental", "Receção da clínica", "Entrada da clínica"), "Sala de espera, receção e entrada. As coroas são feitas no nosso laboratório."),
  docs("Quem faz o tratamento", [(MER, "Dr. Mehmet Onur Merey", "Cirurgia oral e maxilofacial"), (AKC, "Dr. Mustafa Akça", "Reabilitação oral e zircónia")]),
  revs("O que dizem os pacientes", [("Um processo muito detalhado do início ao fim, e os dentes novos ficaram excelentes.", "Stephen Frank"), ("Coloquei 28 coroas de zircónia. Uma grande vantagem foi juntar o tratamento às férias na praia.", "Senator")], "Excertos de avaliações de pacientes, traduzidos por nós.", "Avaliações no Google"),
  faq("Perguntas frequentes", [("Fico sem dentes entre as viagens?", "Normalmente, não. A ponte provisória está incluída e é colocada na primeira viagem. O médico dentista confirma depois do exame 3D."),
   ("Posso pagar em duas partes?", f"Sim, no All-on-4 e All-on-6. Para um maxilar, paga na primeira viagem {C('2.000')} (All-on-4) ou {C('2.500')} (All-on-6) e o resto na segunda. Para os dois maxilares, 60% na primeira. Com cartão, acresce 5%."),
   ("Que garantia tenho?", "Vitalícia para os implantes, com um controlo por ano na clínica em Antalya, e 5 anos para as coroas e pontes de zircónia."),
   ("Os dentes são desgastados para as coroas?", "Sim, e isso não tem volta atrás. Se o dente estiver quase todo saudável, pergunte por uma restauração ou faceta. Não coloque mais coroas do que precisa."),
   ("Disseram-me que tenho pouco osso. É possível?", "Muitas vezes, sim. Por vezes é preciso um enxerto ósseo, que prolonga o tratamento. Decide-se depois do exame 3D."),
   ("Que riscos existem?", "Um implante pode não se unir ao osso e a gengiva pode inflamar. Com coroas, os dentes podem ficar sensíveis e, por vezes, é preciso desvitalizar. Fumar e diabetes não controlada aumentam o risco.")]),
  end("Saiba o preço para os seus dentes", "Um formulário curto. Sem compromisso.")]))

# ---------- Español (España)
P.append(page("es/lp-dientes", "ES-DIE", "Dientes en Turquía: precios de implantes y coronas — Akdeniz Dental",
  f"Dientes en Turquía: All-on-4 desde {C('3.500')} por maxilar, 20 coronas de zirconio {C('3.350')}. Hotel y traslados incluidos. Plan por escrito gratis, en español.",
  f"Dientes en Turquía: dientes fijos desde {C('3.500')} por maxilar", f"All-on-4 por {C('3.500')} y All-on-6 por {C('4.000')}, por maxilar. 20 coronas de zirconio por {C('3.350')}. Hotel y traslados incluidos, vuelo aparte. Clínica en Antalya, atención en español.",
  "Thuani te responde", "Coordinación de la clínica, <nobr>en español</nobr>", "¿No tienes radiografía? Una foto de tus dientes hecha con el móvil basta para empezar. El plan por escrito con el precio es gratis.",
  FIG6("Dientes nuevos All-on-6 en Akdeniz Dental", "All-on-6 en nuestra clínica, después del tratamiento."), "¡Hola Thuani! Me gustaría saber el precio para mis dientes. Puedo enviar una radiografía.",
  "¿Qué necesitas?", ["Maxilar completo sobre implantes", "Coronas de zirconio", "Uno o pocos implantes"], foot("Autorización de turismo médico internacional del Ministerio de Sanidad de Turquía", "/es", "Web de la clínica", "Certificado oficial de la clínica"), [
  arch("Dientes fijos sobre implantes: precio", "Paquete", ("Un maxilar", C("3.500"), C("4.000")), ("Dos maxilares", C("6.000"), C("6.700")), "4 implantes por maxilar", "6 implantes por maxilar", f"Con hotel y traslados. Un implante con corona cuesta desde {C('450')}, sin hotel. El importe exacto va en el plan por escrito, antes de empezar el tratamiento."),
  crowns("Coronas de zirconio: precio", [("24 coronas", "12 arriba y 12 abajo", C("3.600")), ("20 coronas", "10 arriba y 10 abajo", C("3.350")), ("16 coronas", "Los dientes que se ven al sonreír", C("2.800")), ("Una corona", "Sin hotel ni traslados", C("150"))], "Los paquetes de coronas incluyen 5 noches de hotel y traslados.", top=False),
  inc("Incluido en los paquetes", ["Revisión, radiografía y plan por escrito", "Implantes Osstem y puente provisional, en All-on-4 y All-on-6", "Puente fijo con 12 coronas de zirconio por maxilar, en All-on-4 y All-on-6", "Anestesia local", "Hotel con desayuno", "Traslados desde y hasta el aeropuerto"], "Se paga aparte", f"Los vuelos. Solo si hace falta: extracción {C('75–100')}, injerto de hueso {C('250')}, elevación de seno {C('300')}, endodoncia {C('250')} (diente con una raíz)."),
  sec("¿Implantes o coronas?", "<p>Si faltan muchos dientes o ya no se pueden salvar, lo habitual son dientes fijos sobre 4 o 6 implantes. Si tus dientes tienen raíces sanas, pueden bastar las coronas. El dentista lo decide contigo después de la revisión.</p>", top=False),
  strip("Resultados de nuestros pacientes", A6, "Dientes antes y después del tratamiento en Akdeniz Dental", "Cada paciente tuvo un tratamiento distinto. Tu resultado depende de tus dientes y de tu hueso."),
  steps("Cómo es el tratamiento", [("Envía tu solicitud", "Cuéntanos qué te molesta y envía una foto o una radiografía. Te respondemos en español."), ("Implantes: primer viaje, 3 noches", "Revisión, escáner 3D, colocación de los implantes y puente provisional."), ("Implantes: segundo viaje, 4 o 5 noches", "Normalmente 3 o 4 meses después. Prueba y fijación del puente de zirconio."), ("Coronas: un viaje, unas 5 noches", "Preparación de los dientes, dientes provisionales, prueba y fijación de las coronas.")]),
  clinic("La clínica y el laboratorio en Antalya", ("Sala de espera de Akdeniz Dental", "Recepción de la clínica", "Entrada de la clínica"), "Sala de espera, recepción y entrada. Las coronas se hacen en nuestro laboratorio."),
  docs("Quién hace el tratamiento", [(MER, "Dr. Mehmet Onur Merey", "Cirugía oral y maxilofacial"), (AKC, "Dr. Mustafa Akça", "Rehabilitación oral y zirconio")]),
  revs("Lo que dicen los pacientes", [("Un proceso muy detallado de principio a fin, y los dientes nuevos quedaron excelentes.", "Stephen Frank"), ("Me puse 28 coronas de zirconio. Una gran ventaja fue combinar el tratamiento con vacaciones en el mar.", "Senator")], "Extractos de reseñas de pacientes, traducidos por nosotros.", "Reseñas en Google"),
  faq("Preguntas frecuentes", [("¿Me quedo sin dientes entre los viajes?", "Normalmente, no. El puente provisional está incluido y se coloca en el primer viaje. El dentista lo confirma después del escáner 3D."),
   ("¿Puedo pagar en dos partes?", f"Sí, en All-on-4 y All-on-6. Para un maxilar pagas en el primer viaje {C('2.000')} (All-on-4) o {C('2.500')} (All-on-6) y el resto en el segundo. Para los dos maxilares, el 60{N}% en el primero. Con tarjeta se añade un 5{N}%."),
   ("¿Qué garantía tengo?", "De por vida en los implantes, con una revisión al año en la clínica de Antalya, y 5 años en las coronas y los puentes de zirconio."),
   ("¿Se tallan los dientes para las coronas?", "Sí, y no tiene vuelta atrás. Si el diente está casi todo sano, pregunta por un empaste o una carilla. No te pongas más coronas de las que necesitas."),
   ("Me han dicho que tengo poco hueso. ¿Es posible?", "Muchas veces, sí. A veces hace falta un injerto de hueso, que alarga el tratamiento. Se decide después del escáner 3D."),
   ("¿Qué riesgos hay?", "Un implante puede no unirse al hueso y la encía puede inflamarse. Con las coronas, los dientes pueden quedar sensibles y a veces hace falta una endodoncia. Fumar y la diabetes no controlada aumentan el riesgo.")], True),
  end("Descubre el precio para tus dientes", "Un formulario corto. Sin compromiso.")]))

def build(d, preview=False):
    l = d["file"][:2]; s = L.build(d, preview); who = L.T[l]["person"]
    old = '<img src="/images/PHOTO" width="54" height="54" alt="">'; assert s.count(old) == 1
    return s.replace(old, f'<i aria-hidden="true">{who[0]}</i>')

def thanks(l):
    t = L.T[l]; h, p, back = t["ty"]; css = "@font-face{font-family:Mulish;font-weight:200 1000;font-display:swap;src:url(/fonts/google/mulish-normal-latin.woff2) format('woff2')}\n" + U.CSS.split("\n", 1)[1]
    msg = {"nl": "Hallo Elif! Ik heb net het formulier ingevuld. Hier is mijn foto of röntgenfoto.", "pt": "Olá Thuani! Acabei de preencher o formulário. Envio a minha fotografia ou radiografia.", "es": "¡Hola Thuani! Acabo de rellenar el formulario. Te envío mi foto o radiografía."}[l]
    return (f'<!DOCTYPE html>\n<html lang="{l}">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width,initial-scale=1">\n<meta name="robots" content="noindex, follow">\n<title>{h} | Akdeniz Dental</title>\n<link rel="icon" href="/images/fevicon.png">\n{U.HEAD_TAGS}\n<style>{css}\nbody{{padding-bottom:0}}.ty{{max-width:560px;margin:auto;padding:40px 20px 70px}}.ty .btn{{margin:26px 0 14px}}</style>\n</head>\n<body>\n<header class="w top"><img src="/images/logo.png" width="363" height="91" alt="Akdeniz Dental Clinic"></header>\n<main class="ty"><h1>{h}</h1><p class="lead">{p}</p>'
      f'<a class="btn wa" href="https://api.whatsapp.com/send/?phone=%2B{t["phone"]}&amp;text={quote(msg, safe="")}" target="_blank" rel="noopener"><span>{U.WA}{e(t["alt"])}</span></a><p class="note"><a href="/{l}">{back}</a></p></main>\n</body>\n</html>\n')

if __name__ == "__main__":
    c = sys.argv[1]; out = U.SITE if c == "site" else pathlib.Path(sys.argv[2])
    if c != "site" and U.SITE.resolve() in [out.resolve(), *out.resolve().parents]: sys.exit("tests do not go into site/")
    for d in P:
        p = out / (d["file"] + ".html"); p.parent.mkdir(parents=True, exist_ok=True); p.write_text(build(d), encoding="utf-8"); print(d["file"], p.stat().st_size, len(re.sub("&nbsp;", " ", d["title"])))
    for l in ("nl", "pt", "es"): (out / l / "thank-you.html").write_text(thanks(l), encoding="utf-8")
