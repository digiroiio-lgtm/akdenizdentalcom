"""Add the reviewing doctor to guides and treatment pages: one visible line + schema.org reviewedBy.
The clinic keeps the doctors' signed approvals on paper (clinic statement, 29.12.2026).
Usage: python3 tools/doctor_review.py site [--check]
Pages with Google traffic (seo-content/gsc_protected_pages.txt) are always skipped. Safe to run again.
Which doctor read which topic comes from the clinic: do not add a topic without asking."""
import json, pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from page_lang import HIDDEN, content_lang, slug_of
ROOT = pathlib.Path(sys.argv[1]); CHECK = "--check" in sys.argv; BASE = "https://akdenizdental.com"
PROT = {l.strip() for l in (pathlib.Path(__file__).resolve().parent.parent / "seo-content/gsc_protected_pages.txt").read_text("utf-8").splitlines() if l.strip() and l[0] != "#"}
FIELD = {
 "mehmet-onur-merey": """all-on-4 all-on-6 dental-implants all-on-4-aftercare-after-treatment-in-antalya-turkey all-on-4-dental-implants-abroad
  bad-breath-after-tooth-extraction can-i-get-dental-implants-after-having-dentures can-you-have-dental-implants-with-gum-disease dental-implant-removal
  how-long-after-dental-implants-can-i-eat-normally how-long-do-all-on-4-dental-implants-last replace-missing-teeth-antalya-turkey
  what-are-screwless-dental-implants-screw-implant-or-bonding what-are-the-problems-with-all-on-4-dental-implants will-all-on-4-dental-implants-look-natural-in-antalya
  kill-tooth-pain-nerve-in-3-seconds-permanently pain-in-cheekbone-and-teeth will-a-sinus-infection-cause-a-toothache
  pret-implant-dentar-turcia how-to-choose-a-dental-clinic-in-turkey""",
 "mustafa-akca": """e-max hollywood-smile zirconium-crowns b1-tooth-shade does-vaping-stain-teeth emax-veneers-pros-and-cons how-long-do-emax-veneers-last
  how-long-do-veneers-last-antalya-turkey how-long-does-teeth-whitening-last how-many-times-can-a-crown-be-replaced how-to-stop-coffee-staining-teeth
  hydrogen-peroxide-for-teeth-whitening inlay-onlay-vs-crown teeth-whitening-turkey-antalya veneers-vs-crowns why-are-my-teeth-yellow-when-i-brush-them-everyday gum-contouring"""}
DOCTOR = {s: d for d, v in FIELD.items() for s in v.split()}
NAME = {"mehmet-onur-merey": "Dr. Mehmet Onur Merey", "mustafa-akca": "Dr. Mustafa Akça"}
PERSON = {"mehmet-onur-merey": ("Dr Mehmet Onur Merey", "Oral & Maxillofacial Surgeon"), "mustafa-akca": ("Dr Mustafa Akça", "Aesthetic Dentist")}
# lead-in + job title, worded as on the doctor's own page in that language
TEXT = {"de": ("Medizinisch geprüft von", {"mehmet-onur-merey": "Oralchirurg", "mustafa-akca": "Ästhetischer Zahnarzt"}),
        "pl": ("Weryfikacja medyczna:", {"mehmet-onur-merey": "chirurg szczękowy", "mustafa-akca": "stomatolog estetyczny"}),
        "ro": ("Verificat medical de", {"mehmet-onur-merey": "chirurg oral", "mustafa-akca": "medic stomatolog estetician"}),
        "ru": ("Медицинская проверка:", {"mehmet-onur-merey": "хирург-стоматолог", "mustafa-akca": "стоматолог-эстетист"})}
ANCHOR = '<div class="service-details">'
LD = re.compile(r'(<script[^>]*ld\+json[^>]*>)(.*?)(</script>)', re.S)
done = skipped = 0
for f in sorted(ROOT.rglob("*.html")):
    rel = str(f.relative_to(ROOT))[:-5]; doc = DOCTOR.get(slug_of(rel)); lang = content_lang(rel)
    if not doc or rel in HIDDEN or lang not in TEXT: continue
    t = f.read_text("utf-8")
    if rel in PROT or 'class="ad-review"' in t: skipped += 1; continue
    assert t.count(ANCHOR) == 1, rel
    lead, job = TEXT[lang]
    line = f'<p class="ad-review" style="font-size:15px;margin:12px 0 16px">{lead} <a href="/{lang}/{doc}" style="text-decoration:underline">{NAME[doc]}</a>, {job[doc]}</p>'
    t = t.replace(ANCHOR, ANCHOR + "\n" + line, 1)
    hits = [m for m in LD.finditer(t) if json.loads(m[2]).get("@type") == "MedicalWebPage"]
    assert len(hits) == 1, (rel, len(hits))
    m = hits[0]; old = json.loads(m[2]); assert "reviewedBy" not in old, rel
    n, j = PERSON[doc]
    person = {"@type": "Person", "@id": f"{BASE}/{doc}#person", "name": n, "url": f"{BASE}/{lang}/{doc}", "jobTitle": j, "worksFor": {"@id": f"{BASE}/#clinic"}}
    body = m[2].rstrip(); assert body.endswith("}")
    new = body[:-1].rstrip() + ', "reviewedBy": ' + json.dumps(person, ensure_ascii=False) + " }" + m[2][len(body):]
    assert json.loads(new) == {**old, "reviewedBy": person}, rel
    t = t[:m.start(2)] + new + t[m.end(2):]
    if not CHECK: f.write_text(t, "utf-8")
    done += 1
print("added", done, "skipped (traffic or already done)", skipped)
