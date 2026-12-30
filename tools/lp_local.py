"""Romanian and Russian ad pages in the shared pattern of lp_unified.py. DRAFT until approved.
python3 tools/lp_local.py extract         live pages -> seo-content/lp_ro_ru.json (texts taken over word for word; once only)
python3 tools/lp_local.py preview OUT_DIR previews with embedded pictures (form does not send)
python3 tools/lp_local.py plain OUT_DIR   real pages, outside site/, for tests
python3 tools/lp_local.py site            writes the six pages (only after approval)"""
import html, json, pathlib, re, sys
from urllib.parse import quote
import lp_unified as U
R = U.ROOT; J = R / "seo-content/lp_ro_ru.json"; e = html.escape
FILES = ["ro/lp-all-on", "ro/lp-implant", "ro/lp-clinica", "ru/lp-implant", "ru/lp-koronki", "ru/lp-viniry"]
FILMS = [("oXsjPPgrJMU", "2", "All-on-6"), ("XiaNJXJ1EJ0", "3", "All-on-4")]
T = dict(
 ro=dict(phone="905412483530", photo="coordinators/sorina-reception-144.webp", h="Aflați prețul dumneavoastră", sub="Sorina vă răspunde pe WhatsApp, în română.", name="Nume", tel="Număr de WhatsApp", ph="+40 7…", btn="Vreau prețul meu", unsure="Nu știu încă",
  alt="Scrieți-i Sorinei", err="Verificați numele și numărul, cu prefixul țării.", cap="Bifați „Nu sunt robot”, apoi trimiteți din nou.", fail="Este posibil ca mesajul să nu fi ajuns. Încercați din nou sau scrieți-i Sorinei pe WhatsApp.",
  note="Folosim datele doar ca să vă răspundem. Nu trimiteți aici documente medicale.", trust=["5,0 pe Google, 1.259 de recenzii", "Autorizație de turism medical de la Ministerul Sănătății din Turcia", "Laborator dentar propriu"],
  film_h="Pacienții povestesc despre tratament", film_note="Filmul se încarcă de pe YouTube când apăsați pe el.", bar="Prețul meu", pv="Previzualizare: formularul nu se trimite."),
 ru=dict(phone="905549874049", photo="coordinators/aliman-144.webp", h="Узнайте свою цену", sub="Алиман ответит вам в WhatsApp на русском.", name="Имя", tel="Номер WhatsApp", ph="+7 …", btn="Узнать мою цену", unsure="Пока не знаю",
  alt="Написать Алиман", err="Проверьте имя и номер с кодом страны.", cap="Отметьте «Я не робот» и отправьте ещё раз.", fail="Возможно, заявка не дошла. Попробуйте ещё раз или напишите Алиман в WhatsApp.",
  note="Данные нужны только для ответа вам. Не отправляйте здесь медицинские документы.", trust=["5,0 на Google, 1259 отзывов", "Разрешение Минздрава Турции на медицинский туризм", "Собственная зуботехническая лаборатория"],
  film_h="Пациенты рассказывают о лечении", film_note="Видео загрузится с YouTube после нажатия.", bar="Узнать цену", pv="Предпросмотр: форма не отправляется."))

def extract():
    out = {}
    for f in FILES:
        s = (R / "site" / (f + ".html")).read_text(encoding="utf-8")
        if 'id="lp_form"' not in s and "viniry" not in f: sys.exit(f + ": already in the new pattern")
        one = lambda rx, t=s: re.search(rx, t, re.S)[1]
        secs = re.findall(r"<section[^>]*>.*?</section>", s, re.S); hero = secs[0]
        d = dict(file=f, title=one(r"<title>(.*?)</title>"), desc=one(r'name="description" content="(.*?)"'), h1=one(r"<h1>(.*?)</h1>"), lead=one(r'<p class="lead">(.*?)</p>'),
          co=one(r"<b>(.*?)</b><span>.*?</span></div></div>", hero), role=one(r"<b>[^<]*</b><span>(.*?)</span></div></div>", hero), under=one(r'<p class="under">(.*?)</p>'),
          fig=one(r"<figure[^>]*>(.*?)</figure>", hero), wa=one(r'<a class="cta" href="(.*?)"'), foot=one(r"<footer>(.*?)</footer>"), secs=[])
        d["code"] = one(r"%20%5B([A-Z-]+)%5D", d["wa"])
        for x in secs[1:]:
            if "lp_form" in x: continue
            if "<h2" not in x: d["extra"] = one(r'src="([^"]*)"', x); continue
            m = re.search(r'<div class="q"><h3>(.*?)</h3><div>(.*?)</div>.*?</div>(?=</div></section>)', x, re.S)
            if m: d["q"] = m[1]; d["opts"] = re.findall(r">([^<]+)</a>", m[2]); x = x.replace(m[0], "")
            x = re.sub(r'<a class="cta".*?</a>', "{CTA}", x, flags=re.S); d["secs"].append(x)
        assert "q" in d and d["secs"][-1].startswith('<section class="end"'), f
        out[f] = d
    J.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8"); print(len(out), "pages")

CSS = """.hero .co img{width:54px;height:54px;border-radius:50%;object-fit:cover}nobr{white-space:nowrap}.hero figure img{width:100%;max-width:430px}.hero figure img.crop{aspect-ratio:2.05;object-fit:cover;object-position:bottom}.pt{color:var(--n)}.pt th{font-weight:700}.pt tr>:first-child{width:31%}.pt tbody td:first-child{font-size:17px;font-weight:700;line-height:1.3}.pl{list-style:none;margin:0;padding:0}.pl li{display:flex;justify-content:space-between;align-items:center;gap:14px;border-top:1px solid #d5e0ec;padding:14px 0;color:var(--n);font-weight:700}.pl small{display:block;font-weight:400;color:#5b6274;font-size:14.5px}.pl b{font-size:clamp(22px,3.4vw,34px);font-weight:900;white-space:nowrap;font-variant-numeric:tabular-nums}.pl b i{font-style:normal;font-size:.6em;font-weight:700}.lab{display:grid;gap:20px}.lab img{border-radius:18px;width:100%}.inc .exc{margin-top:26px}.end .ph{width:120px;height:120px;border-radius:50%;border:4px solid #fff;object-fit:cover;margin:0 auto 18px}footer .site{color:inherit}@media(min-width:820px){.lab{grid-template-columns:1.1fr .9fr;align-items:center;gap:48px}}"""

def build(d, preview):
    f = d["file"]; l = f[:2]; t = T[l]; code = d["code"]
    abs_ = lambda x: x.replace("../images/", "/images/")
    wa = lambda place, txt: f'<a class="btn wa" data-wa="{place}" href="{d["wa"]}" target="_blank" rel="noopener">{U.WA}{e(txt)}</a>'
    opts = [t["unsure"]] + [o for o in d["opts"] if o != t["unsure"]]  # nobody sends a wrong answer by not choosing
    form = (f'<div class="card" id="quote"><h2>{e(t["h"])}</h2><p>{e(t["sub"])}</p><form id="lp" action="https://submit-form.com/RmAzQtoT" method="post" novalidate>'
      f'<label>{e(t["name"])}<input name="name" autocomplete="given-name" maxlength="60" required></label><label>{e(t["tel"])}<input name="phone" type="tel" autocomplete="tel" inputmode="tel" maxlength="24" placeholder="{t["ph"]}" required></label>'
      f'<label>{d["q"]}<select name="teeth">{"".join(f"<option>{o}</option>" for o in opts)}</select></label><div class="rc"></div><p class="er" role="alert" hidden></p><button class="btn" type="submit">{e(t["btn"])}</button>{wa("hero", t["alt"])}</form><p class="note">{d["under"]}</p><p class="note">{e(t["note"])}</p></div>')
    fig = re.sub(r"<img ", '<img loading="lazy" ', d["fig"].replace("<figcaption>", '<figcaption class="note">'))
    cta = lambda cls: f'<a class="btn{cls}" href="#quote">{e(t["btn"])}</a>'
    body = []
    for x in d["secs"]:
        end = x.startswith('<section class="end"'); x = x.replace("{CTA}", cta("" if end else " mid")).replace('<section class="price"', "<section")
        if 'class="strip"' in x and "extra" in d and "before-after22" in d["extra"]:
            i = d["extra"].replace(".webp", "-480.webp"); alt = re.search(r'class="strip".*?alt="([^"]*)"', x, re.S)[1]
            x = re.sub(r'(<div class="strip"[^>]*>)', rf'\1<img loading="lazy" src="{i}" width="480" height="480" alt="{alt}">', x)
        body.append(x)
        if 'class="strip"' in x and "All-on" in d["title"] + d["secs"][0] and "clinica" not in f:
            fl = "".join(f'<button class="film" type="button" data-v="{v}"><img loading="lazy" src="/images/homepage-1/portfolio/patient-video-testimonial-{n}-480.webp" width="480" height="262" alt=""><span>▶ {n2}</span></button>' for v, n, n2 in FILMS)
            body.append(f'<section><div class="w"><h2>{e(t["film_h"])}</h2><div class="films">{fl}</div><p class="note">{e(t["film_note"])}</p></div></section>')
    b = (f'<header class="w top"><img src="/images/logo.png" width="363" height="91" alt="Akdeniz Dental Clinic"></header><main>\n<section class="hero"><div class="w"><div><h1>{d["h1"]}</h1><p class="lead">{d["lead"]}</p>'
      f'<div class="co"><img src="/images/{t["photo"]}" width="54" height="54" alt=""><div><b>{d["co"]}</b><span>{d["role"]}</span></div></div><figure>{fig}</figure></div>{form}</div></section>\n'
      f'<div class="trust"><div class="w"><ul>{"".join(f"<li>{e(x)}</li>" for x in t["trust"])}</ul></div></div>\n' + "\n".join(body) + f'\n</main>\n<footer>{d["foot"]}</footer>\n<div class="bar off"><a class="btn" href="#quote">{e(t["bar"])}</a>{wa("bar", "WhatsApp")}</div>')
    js = U.JS.replace("say('Preview: the form is not sent.')", "say(C.pv)")
    js = js.replace("var bar=document", "var base=[];document.querySelectorAll('a[data-wa]').forEach(function(a){base.push([a,a.href])});f.teeth.addEventListener('change',function(){base.forEach(function(x){x[0].href=x[1].replace(/%5B(?!.*%5B)/,encodeURIComponent(f.teeth.value+'. ')+'%5B')})});var bar=document")
    old = "new IntersectionObserver(function(z){bar.classList.toggle('off',z[0].isIntersecting)}).observe(f)"
    assert old in js  # bar on the first screen too; away while the send button is visible or the form is being filled in
    js = js.replace(old, "new IntersectionObserver(function(z){seen=z[0].isIntersecting;tg()}).observe(bt);var seen=true,typ=false;function tg(){bar.classList.toggle('off',seen||typ)}f.addEventListener('focusin',function(){typ=true;tg()});new IntersectionObserver(function(z){if(!z[0].isIntersecting){typ=false;tg()}}).observe(f)")
    cfg = dict(page=f, code=code, lang=l, thanks=f"/{l}/thank-you", err=t["err"], cap=t["cap"], fail=t["fail"], preview=preview, **({"pv": t["pv"]} if preview else {}))
    face = lambda n, r: "@font-face{font-family:Mulish;font-weight:200 1000;font-display:swap;src:url(/fonts/google/mulish-normal-%s.woff2) format('woff2');unicode-range:%s}\n" % (n, r)
    latin = "U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD"
    two = ("cyrillic", "U+0301,U+0400-045F,U+0490-0491,U+04B0-04B1,U+2116") if l == "ru" else ("latin-ext", "U+0100-02BA,U+1E00-1E9F,U+20A0-20AB,U+20AD-20C0")
    css = face("latin", latin) + face(*two) + ("" if l != "ru" else face("latin-ext", "U+0100-02BA")) + U.CSS.split("\n", 1)[1] + CSS
    tags = U.HEAD_TAGS + """\n<script async src="https://www.googletagmanager.com/gtag/js?id=G-5F4T38S98Z"></script>\n<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}gtag('js',new Date());gtag('config','G-5F4T38S98Z');</script>\n<script async src="https://www.terapimedya.com/izle/t.js"></script>\n"""
    pre = "".join(f'<link rel="preload" as="font" type="font/woff2" href="/fonts/google/mulish-normal-{n}.woff2" crossorigin>\n' for n in ("latin", two[0]))
    s = abs_(f'<!DOCTYPE html>\n<html lang="{l}">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width,initial-scale=1">\n<meta name="robots" content="noindex, follow">\n<title>{d["title"]}</title>\n<meta name="description" content="{d["desc"]}">\n<link rel="icon" href="/images/fevicon.png">\n{pre}{"" if preview else tags}<style>{css}</style>\n</head>\n<body>\n{b}\n<script>{js.replace("%CFG%", json.dumps(cfg, ensure_ascii=False))}</script>\n</body>\n</html>\n')
    if preview: s = U.embed(s)
    return s

if __name__ == "__main__":
    c = sys.argv[1]
    if c == "extract": extract(); sys.exit()
    D = json.loads(J.read_text(encoding="utf-8")); out = R / "site" if c == "site" else pathlib.Path(sys.argv[2])
    if c != "site" and (R / "site").resolve() in [out.resolve(), *out.resolve().parents]: sys.exit("previews do not go into site/")
    for f, d in D.items():
        p = out / (f + ".html" if c != "preview" else f.replace("/", "-") + ".html"); p.parent.mkdir(parents=True, exist_ok=True); p.write_text(build(d, c == "preview"), encoding="utf-8"); print(p.name, p.stat().st_size)
