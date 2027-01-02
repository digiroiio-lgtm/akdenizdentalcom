"""Sprint 4 (January 2027): German implant price guide, corrected health and price claims (published 2 January 2027).
Usage: python3 tools/sprint4_apply.py ROOT [YYYY-MM-DD] [--guarantee [--draft]]     (a copy first; `site` only after approval). Safe to run twice.
--guarantee also builds the guarantee page in five languages and the links to it (seo-content/sprint4_guarantee_2027-01.json); it waits for the clinic and a lawyer.
--draft also builds the guarantee sentences that the clinic has not confirmed ("?? " lines). Never use it on `site`.
"""
import datetime, pathlib, subprocess, sys
HERE = pathlib.Path(__file__).resolve().parent.parent; sys.path.insert(0, str(HERE / "tools")); sys.dont_write_bytecode = True
import guide_page as g
root = pathlib.Path(sys.argv[1]); draft = "--draft" in sys.argv; days = [a for a in sys.argv[2:] if a[:2] == "20"]
assert not (draft and root.resolve() == (HERE / "site").resolve()), "--draft is for copies only"
DAY = days[0] if days else (datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(hours=3)).date().isoformat()
D = HERE / "seo-content/drafts"; KEY = "dental-treatment-guarantee"; files = {l: D / f"guarantee/{l}.txt" for l in g.LANGS}
slug = {l: g.parse(f)["slug"] for l, f in files.items()}; GP = {l: g.rel(l, s) for l, s in slug.items()}; EX = {(l, KEY): s for l, s in slug.items()}
GUIDE = {"en": "dental-implants-turkey-cost", "de": "de/zahnimplantate-tuerkei-kosten", "ro": "ro/pret-implant-dentar-turcia"}
GDC = ("https://www.gdc-uk.org/standards-guidance/information-for-patients-public/going-abroad-for-dental-treatment", "Going abroad for dental treatment", "General Dental Council (GDC), UK")
FDA = ("https://www.fda.gov/medical-devices/dental-devices/dental-implants-what-you-should-know", "Dental Implants: What You Should Know", "U.S. Food and Drug Administration (FDA)")
SMOKE = ("https://pmc.ncbi.nlm.nih.gov/articles/PMC8780868/", "Smoking and Dental Implants: A Systematic Review and Meta-Analysis", "PubMed Central")
GUAR = "--guarantee" in sys.argv
for l in g.LANGS if GUAR else []:
    print("page", g.build(root, files[l], l, GP, DAY, "images/treatments/how-to-choose-a-dental-clinic-in-turkey", (800, 533), [GDC, FDA], ["how-to-choose-a-dental-clinic-in-turkey", "full-mouth-dental-implants", "zirconia-crown-packages"], EX, draft=draft, about="Thing"))
print("page", g.build(root, D / "price-guide-de.txt", "de", GUIDE, DAY, "images/treatments/dental-implant-crown", (800, 540), [FDA, SMOKE], ["full-mouth-dental-implants", "how-long-after-dental-implants-can-i-eat-normally", "can-you-have-dental-implants-with-gum-disease"], EX,
      ["DE-GUIDE", "Ihr genauer Implantat-Preis", "Zahnimplantate", [["Einzelimplantat", "ab 300 €"], ["All-on-4, ein Kiefer", "ab 3.500 €"], ["All-on-6, ein Kiefer", "ab 4.000 €"]], "free"]))
for l in ("en", "ro"):                                            # the English and Romanian guides now also point to the German one
    f = root / f"{GUIDE[l]}.html"; f.write_bytes(g.switcher(g.head_links(f.read_bytes().decode("utf-8"), GUIDE), l, GUIDE).encode("utf-8")); g.sitemap(root, l, GUIDE, DAY, "images/treatments/dental-implant-crown")
subprocess.run([sys.executable, str(HERE / "tools/text_swap.py"), str(root), str(HERE / "seo-content/sprint4_2027-01.json")], check=True)
if GUAR: subprocess.run([sys.executable, str(HERE / "tools/text_swap.py"), str(root), str(HERE / "seo-content/sprint4_guarantee_2027-01.json")], check=True)
