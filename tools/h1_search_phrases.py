"""Replace formulaic H1s ("… Porady z Antalyi", "… Rat aus Antalya") with natural search phrasing on blog posts that
get no Google traffic yet. Refuses to touch pages in seo-content/gsc_protected_pages.txt. Idempotent.
After running: related_links.py + build_llms.py (both reuse the H1 as link text).
Usage: python3 tools/h1_search_phrases.py [--dry]
"""
import re, sys, html, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
PROTECTED = {l.strip() for l in (ROOT / "seo-content/gsc_protected_pages.txt").read_text().splitlines() if l.strip() and l[0] != "#"}
BREATH, GUM, VAPE = "bad-breath-after-tooth-extraction", "can-you-have-dental-implants-with-gum-disease", "does-vaping-stain-teeth"
ALLON, EMAX, WHITE = "how-long-do-all-on-4-dental-implants-last", "how-long-do-emax-veneers-last", "how-long-does-teeth-whitening-last"
CROWN, COFFEE, PEROX = "how-many-times-can-a-crown-be-replaced", "how-to-stop-coffee-staining-teeth", "hydrogen-peroxide-for-teeth-whitening"
INLAY, NERVE, CHEEK = "inlay-onlay-vs-crown", "kill-tooth-pain-nerve-in-3-seconds-permanently", "pain-in-cheekbone-and-teeth"
VENEER, PROBLEM = "veneers-vs-crowns", "what-are-the-problems-with-all-on-4-dental-implants"
YELLOW, SINUS = "why-are-my-teeth-yellow-when-i-brush-them-everyday", "will-a-sinus-infection-cause-a-toothache"
H1 = {
 "pl": {BREATH: "Nieprzyjemny zapach z ust po wyrwaniu zęba: przyczyny i co robić", GUM: "Implanty zębowe przy chorobach dziąseł: czy to możliwe?",
  VAPE: "Czy e-papierosy przebarwiają zęby?", ALLON: "Jak długo wytrzymują implanty All-on-4?", EMAX: "Ile lat wytrzymują licówki E-max?",
  WHITE: "Jak długo utrzymuje się efekt wybielania zębów?", CROWN: "Ile razy można wymienić koronę na zębie?", COFFEE: "Przebarwienia zębów od kawy: jak im zapobiec?",
  PEROX: "Wybielanie zębów nadtlenkiem wodoru: czy jest bezpieczne?", INLAY: "Inlay, onlay czy korona: co wybrać?",
  NERVE: "Ból nerwu zęba: czy da się go uśmierzyć w 3 sekundy?", CHEEK: "Ból kości policzkowej i zębów: przyczyny", VENEER: "Licówki czy korony: jaka jest różnica?",
  PROBLEM: "Implanty All-on-4: możliwe problemy i powikłania", YELLOW: "Dlaczego mam żółte zęby mimo codziennego mycia?", SINUS: "Ból zębów od zatok: czy zapalenie zatok może go powodować?"},
 "de": {BREATH: "Mundgeruch nach dem Zahnziehen: Ursachen und was hilft", GUM: "Zahnimplantate bei Parodontitis: Ist das möglich?",
  VAPE: "Verfärbt Vapen die Zähne?", ALLON: "Wie lange halten All-on-4-Implantate?", EMAX: "Wie lange halten E-max-Veneers?", WHITE: "Wie lange hält ein Zahnbleaching?",
  CROWN: "Wie oft kann man eine Zahnkrone erneuern?", COFFEE: "Zahnverfärbungen durch Kaffee vermeiden", PEROX: "Zähne bleichen mit Wasserstoffperoxid: Wirkung und Risiken",
  INLAY: "Inlay, Onlay oder Krone: Was ist die richtige Wahl?", NERVE: "Zahnnerv in 3 Sekunden abtöten: Geht das wirklich?", CHEEK: "Schmerzen in Wangenknochen und Zähnen: Ursachen",
  VENEER: "Veneers oder Kronen: Was ist der Unterschied?", PROBLEM: "All-on-4-Implantate: Probleme und Risiken", YELLOW: "Gelbe Zähne trotz täglichem Zähneputzen: Woran liegt das?",
  SINUS: "Zahnschmerzen durch Nebenhöhlenentzündung: Ist das möglich?"},
 "ro": {BREATH: "Miros urât din gură după extracția unui dinte: cauze și soluții", GUM: "Implant dentar cu parodontoză sau boală gingivală: este posibil?",
  VAPE: "Vapatul pătează dinții?", ALLON: "Cât timp rezistă implanturile dentare All-on-4?", EMAX: "Cât timp rezistă fațetele E-max?", WHITE: "Cât timp ține albirea dinților?",
  CROWN: "De câte ori se poate înlocui o coroană dentară?", COFFEE: "Pete de cafea pe dinți: cum le preveniți?", PEROX: "Albirea dinților cu apă oxigenată (peroxid de hidrogen): este sigură?",
  INLAY: "Inlay, onlay sau coroană dentară: ce să alegeți?", NERVE: "Durere de nerv dentar: poate fi oprită în 3 secunde?", CHEEK: "Durere în pomete și dinți: cauze",
  VENEER: "Fațete dentare sau coroane: care este diferența?", PROBLEM: "Implanturi All-on-4: probleme și riscuri posibile", YELLOW: "De ce am dinții galbeni, deși mă spăl zilnic pe dinți?",
  SINUS: "Durere de dinți de la sinuzită: este posibilă?"},
 "ru": {"b1-tooth-shade": "Цвет зубов B1 по шкале VITA: как выбрать оттенок", "how-long-after-dental-implants-can-i-eat-normally": "Когда можно есть после имплантации зубов?",
  BREATH: "Неприятный запах изо рта после удаления зуба: причины и что делать", GUM: "Можно ли ставить импланты при пародонтите и болезнях дёсен?",
  VAPE: "Желтеют ли зубы от вейпа?", ALLON: "Сколько служат импланты All-on-4?", EMAX: "Сколько служат виниры E-max?", WHITE: "Сколько держится отбеливание зубов?",
  CROWN: "Сколько раз можно менять коронку на зубе?", COFFEE: "Пятна от кофе на зубах: как их избежать?", PEROX: "Отбеливание зубов перекисью водорода: безопасно ли это?",
  INLAY: "Вкладка, накладка или коронка: что выбрать?", NERVE: "Боль зубного нерва: можно ли снять её за 3 секунды?", CHEEK: "Боль в скуле и зубах: причины",
  VENEER: "Виниры или коронки: в чём разница?", PROBLEM: "Импланты All-on-4: возможные проблемы и осложнения", YELLOW: "Почему зубы жёлтые, если чистить их каждый день?",
  SINUS: "Может ли синусит (гайморит) вызвать зубную боль?"},
}
norm = lambda s: re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", s))).strip()
n = 0
for lang, d in H1.items():
    for slug, new in d.items():
        rel = f"{lang}/{slug}"
        if rel in PROTECTED: print("KORUNUYOR, atlandı:", rel); continue
        f = ROOT / "site" / f"{rel}.html"; t = f.read_text("utf-8")
        m = re.search(r"(<h1\b[^>]*>)(.*?)(</h1>)", t, re.S)
        if norm(m.group(2)) == new: continue
        if new in [norm(x) for x in re.findall(r"<h2\b[^>]*>(.*?)</h2>", t, re.S)]: print("UYARI, aynı metin H2'de var:", rel)
        n += 1
        if "--dry" not in sys.argv: f.write_text(t[:m.start(2)] + html.escape(new, quote=False) + t[m.end(2):], "utf-8")
print("H1 değişen:", n)
