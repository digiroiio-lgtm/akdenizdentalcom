"""One rule for healing times on all pages: implant usually 3-4 months, bone graft first about 6 months.
Usage: python3 tools/healing_time.py site   (each edit must match the stated number of times, else nothing is written)"""
import re, sys, pathlib
ROOT = pathlib.Path(sys.argv[1]); D = r"[-–]"; W = r"(?:\s|&nbsp;)+"
E = {}
def e(page, *rules): E.setdefault(page, []).extend(rules)
# English
e("index", (rf"3{D}6 months", "3–4 months", 1))
e("all-on-6", (rf"3{D}6 months", "3–4 months", 6))
e("how-to-choose-a-dental-clinic-in-turkey", (rf"3{D}6 months", "3–4 months", 2))
e("all-on-4-aftercare-after-treatment-in-antalya-turkey", (rf"4{D}6 months", "3–4 months", 5))
e("all-on-4", (r"about 3 months", "about 3–4 months", 3), (r"approximately 3 months", "approximately 3–4 months", 2),
  (r"At the end of 3 months,", "At the end of this period,", 1))
e("can-you-have-dental-implants-with-gum-disease", (r"(about|approximately) three months", r"\1 three to four months", 3))
e("dental-implants",
  (rf"varies{W}between{W}3{D}6{W}months{W}depending{W}on{W}the{W}patient's{W}bone{W}structure{W}and{W}health{W}status\.",
   "usually takes 3–4 months, depending on the patient's age, bone structure and health status.", 1),
  (rf"This{W}duration{W}is{W}a{W}maximum{W}of{W}6{W}to{W}7{W}months\.",
   "It usually takes 3–4 months. If a bone graft is needed first, add about 6 months.", 1))
# German
e("de/index", (rf"3{D}6 Monate", "3–4 Monate", 1))
e("de/all-on-6", (r"3 bis 6 Monate", "3 bis 4 Monate", 4), (rf"3{D}6 Monaten", "3–4 Monaten", 1))
e("de/zahnklinik-tuerkei-auswaehlen", (rf"3{D}6 Monaten", "3–4 Monaten", 2))
e("de/all-on-4-nachsorge", (rf"4{D}6 Monate", "3–4 Monate", 6))
e("de/all-on-4", (r"etwa drei Monate", "etwa drei bis vier Monate", 5), (r"dieser dreimonatigen Integrationsphase", "dieser Integrationsphase", 1))
e("de/zahnimplantate-bei-parodontitis", (r"etwa drei Monaten", "etwa drei bis vier Monaten", 3))
# Polish
e("pl/index", (rf"trwa zwykle 3{D}6 miesięcy", "trwa zwykle 3–4 miesiące", 1))
e("pl/all-on-6", (rf"[Pp]o{W}3{D}6 miesiącach", "Po 3–4 miesiącach", 2), (rf"przez{W}3{D}6 miesięcy", "przez 3–4 miesiące", 1),
  (rf"potrzebują{W}3{D}6 miesięcy", "potrzebują 3–4 miesięcy", 1), (r"od 3 do 6 miesięcy", "od 3 do 4 miesięcy", None))
e("pl/dental-implants", (rf"przez 3{D}6 miesięcy", "przez 3–4 miesiące", 1))
e("pl/pytania-do-kliniki-dentystycznej-w-turcji", (rf"około 3{D}6 miesięcy", "około 3–4 miesięcy", 2))
e("pl/all-on-4-pielegnacja-po-zabiegu", (rf"4{D}6 miesiącach", "3–4 miesiącach", 3), (rf"Pierwsze{W}4{D}6 miesięcy", "Pierwsze 3–4 miesiące", 2),
  (rf"pierwszych 4{D}6 miesięcy", "pierwszych 3–4 miesięcy", 1))
e("pl/implanty-przy-paradontozie", (r"około trzech miesięcy", "około 3–4 miesięcy", 3))
# Romanian
e("ro/index", (rf"3{D}6 luni", "3–4 luni", 1))
e("ro/all-on-6", (rf"3{D}6 luni", "3–4 luni", 5))
e("ro/cum-alegi-clinica-dentara-turcia", (rf"3{D}6 luni", "3–4 luni", 2))
e("ro/all-on-4-ingrijire-dupa-tratament", (rf"4{D}6 luni", "3–4 luni", 6))
e("ro/all-on-4", (r"aproximativ (?:trei|3) luni", "aproximativ 3–4 luni", 5), (rf"După 3 luni,{W}timp{W}în{W}care", "La sfârșitul acestei perioade, în care", 1))
e("ro/implanturi-dentare-si-parodontoza", (rf"aproximativ{W}trei luni", "aproximativ 3–4 luni", 3))
e("ro/lp-implant", (rf"Acasă, de obicei 3{D}6 luni", "Acasă, de obicei 3–4 luni", 1), (r" La All-on-4 și All-on-6, de regulă 3–4 luni\.", "", 1))
e("ro/pret-implant-dentar-turcia", (r"de obicei între 3 și 6 luni", "de obicei între 3 și 4 luni", None),
  (rf"De obicei 3{D}6 luni; la pachetele All-on-4 și All-on-6, de regulă 3–4 luni", "De obicei 3–4 luni", 1))
# Russian
e("ru/index", (rf"занимает 3{D}6 месяцев", "занимает 3–4 месяца", 1))
e("ru/kak-vybrat-stomatologiyu-v-turtsii", (rf"около 3{D}6 месяцев", "около 3–4 месяцев", 2))
e("ru/all-on-4-uhod-posle-lecheniya", (rf"через{W}4{D}6 месяцев", "через 3–4 месяца", 3), (rf"([Пп]ервые){W}4{D}6 месяцев", r"\1 3–4 месяца", 3))
e("ru/implanty-pri-parodontite", (rf"около трёх{W}месяцев", "около 3–4 месяцев", 3))
# Age sentence + source on the bone graft pages (section "How long does healing take?")
SRC = "https://pmc.ncbi.nlm.nih.gov/articles/PMC12423580/"
T = "Implant Survival in Patient Populations With a Mean Age of 65-75 Years Compared to Older Cohorts: A Systematic Review and Meta-Analysis"
AGE = {
"bone-graft-sinus-lift": ("At our clinic, an implant often heals in about 3 months in younger patients and in about 4 months in older patients. The condition of the bone matters too. Older age alone does not rule out implants: a", "research review", "found them reliable even in people over 75."),
"de/knochenaufbau-sinuslift": ("In unserer Klinik heilt ein Implantat bei jüngeren Patienten oft in etwa 3 Monaten ein, bei älteren in etwa 4 Monaten. Auch der Zustand des Knochens spielt eine Rolle. Ein höheres Alter allein schließt Implantate nicht aus: Eine", "Übersichtsarbeit", "beschreibt sie auch bei Menschen über 75 als zuverlässig."),
"pl/odbudowa-kosci-sinus-lift": ("W naszej klinice implant goi się u młodszych pacjentów często około 3 miesięcy, a u starszych około 4 miesięcy. Ważny jest też stan kości. Sam starszy wiek nie wyklucza implantów:", "przegląd badań", "ocenia je jako niezawodne także u osób po 75. roku życia."),
"ro/aditie-osoasa-sinus-lift": ("La clinica noastră, un implant se vindecă adesea în aproximativ 3 luni la pacienții mai tineri și în aproximativ 4 luni la cei mai în vârstă. Contează și starea osului. Vârsta înaintată, singură, nu exclude implanturile: o", "analiză a studiilor", "le consideră fiabile și la persoanele de peste 75 de ani."),
"ru/kostnaya-plastika-sinus-lifting": ("В нашей клинике имплант у более молодых пациентов часто приживается примерно за 3 месяца, у пожилых — примерно за 4. Важно и состояние кости. Сам по себе пожилой возраст не исключает имплантацию:", "обзор исследований", "называет импланты надёжными и у людей старше 75 лет."),
}
for p, (a, b, c) in AGE.items():
    la = "" if "/" not in p else ' lang="en"'
    e(p, (r"(3–4 (?:months|Monate|miesiące|luni|месяца)[^<]*</td></tr></table></div>)",
          r"\1" + f'<p>{a} <a href="{SRC}" target="_blank" rel="noopener">{b}</a> {c}</p>', 1),
         (r'(<div class="ad-sources[^>]*><h2[^>]*>[^<]*</h2><ul>)', r"\1" + f'<li><a href="{SRC}" target="_blank" rel="noopener"{la}>{T}</a> (PubMed Central)</li>', 1))
out, bad = {}, []
for p, rules in E.items():
    f = ROOT / f"{p}.html"
    if not f.exists() and p.endswith("/index"): f = ROOT / f"{p[:-6]}.html"
    s = f.read_text("utf-8")
    for pat, new, n in rules:
        s, k = re.subn(pat, new, s)
        if k == 0 or (n and k != n): bad.append((p, pat, k, n))
    out[f] = s
if bad: sys.exit("Nothing written:\n" + "\n".join(map(str, bad)))
for f, s in out.items(): f.write_text(s, "utf-8")
print(len(out), "pages updated")
