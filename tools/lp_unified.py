"""One landing page pattern for every ad (search and Performance Max). --site writes the live pages in PAGES.
Design = the RO/RU ad pages (colours, type, price block, coordinator); taken over from the UK pages: short form at the
top, patient films, inline send with error message, order reference. New: films open in place, one thank-you page as the
single conversion, click ids and campaign fields sent with the form, two-button phone bar, self-hosted font.
Usage: python3 tools/lp_unified.py OUT_DIR            -> OUT_DIR/<name>.html with embedded pictures (preview)
"""
import base64, html, json, mimetypes, pathlib, re, sys
from urllib.parse import quote
ROOT = pathlib.Path(__file__).resolve().parent.parent; SITE = ROOT / "site"
e = html.escape
WA = '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 11.5a8.4 8.4 0 0 1-12.3 7.4L3 21l2.1-5.5A8.4 8.4 0 1 1 21 11.5Z"/></svg>'

PAGES = [dict(
 file="uk/all-on-6", lang="en-GB", code="UK-AO6", phone="905412483562", person="Elif",
 title="All-on-6 Dental Implants in Turkey: £3,350 per Jaw | Akdeniz Dental",
 desc="All-on-6 dental implants in Antalya, Turkey: £3,350 for one jaw, £5,600 for both. Zirconia bridge, hotel and transfers included. Request a written quote.",
 h1="All-on-6 dental implants in Turkey, £3,350 per jaw",
 lead="Both jaws: £5,600. Six implants per jaw, a fixed zirconia bridge, hotel with breakfast and transfers. Flights are separate.",
 wa_msg="Hello Elif! Please could you send me a quote for All-on-6.",
 form=dict(h="Get your written quote", sub="Elif replies on WhatsApp, in English.", name="First name", tel="WhatsApp number", ph="+44 7…", q="Which teeth?",
   opts=["Both jaws", "Upper jaw", "Lower jaw", "Not sure yet"], btn="Get my free quote",
   note="We use your details only to answer this enquiry. Please do not send medical records here.", alt="WhatsApp Elif",
   err="Please check your name and your number with the country code.", cap="Please tick “I'm not a robot”, then send again.", fail="Your request may not have reached us. Please try again or message Elif on WhatsApp."),
 trust=["5.0 on Google, 1,259 reviews", "Turkish Ministry of Health authorisation for international patients", "Our own dental laboratory"],
 price_h="All-on-6 cost in Turkey", cols=["One jaw", "Both jaws"], rows=[("All-on-6", "6 implants per jaw", "£3,350", "£5,600"), ("All-on-4", "4 implants per jaw, from", "£2,920", "£5,000")],
 price_note="You see the exact price in your written plan before treatment starts.",
 inc_h="Included in the package", inc=["Osstem implants and local anaesthetic", "Temporary bridge", "Fixed bridge with 12 zirconia crowns per jaw", "Consultation, X-ray and 3D scan", "Hotel with breakfast", "Airport transfers"],
 exc_h="Paid separately", exc="Flights. If you need them: extraction €75–100, bone graft €250, sinus lift €300. Elif lists these in your quote.",
 res_h="Before and after", res=[("gallery/before-after6-480.webp", 480, 480), ("gallery/before-after12-480.webp", 480, 480), ("all-on-6-dental-implants-01-480.webp", 480, 480), ("gallery/before-after44-480.webp", 480, 480)],
 res_note="Every patient had a different treatment. Your result depends on your teeth and bone.",
 film_h="Patients talk about their treatment", films=[("oXsjPPgrJMU", "homepage-1/portfolio/patient-video-testimonial-2-480.webp", "All-on-6"), ("XiaNJXJ1EJ0", "homepage-1/portfolio/patient-video-testimonial-3-480.webp", "All-on-4")], film_note="The film loads from YouTube when you press play.",
 step_h="How it works", steps=[("Send your request", "An X-ray helps. A phone photo of your teeth is enough to start."), ("First visit, 3 nights", "Consultation, 3D scan, implants and temporary bridge."), ("At home, usually 3–4 months", "The implants join with the bone."), ("Second visit, 4–5 nights", "Fitting of the final zirconia bridge. 4 nights for one jaw, 5 for both.")],
 doc_h="Who does the surgery", docs=[("dr-mehmet-onur-merey", "Dr Mehmet Onur Merey", "Oral and maxillofacial surgeon"), ("dr-selen", "Dr Selen Elif Merey", "Oral and maxillofacial surgeon")],
 rev_h="What patients say", revs=[("Very detailed process from the start to the finish & the new teeth were excellent.", "Stephen Frank"), ("As someone so frightened of dentist I have been dreading this trip… to say I have been pleasantly surprised is an understatement.", "Joanne Hathaway")], rev_note="Extracts from patient reviews.", rev_link="Google reviews",
 clinic_h="The clinic in Antalya",
 faq_h="Questions before you book", faq=[("Will I be without teeth between visits?", "A temporary bridge is part of the package. The dentist checks whether it can be fitted on the first visit; this depends on how stable the implants are."),
  ("How do I pay?", "In cash without a fee, or by card with a 5% fee. All-on-4 and All-on-6 packages can be paid in two parts, one at each visit."),
  ("What guarantee do I get?", "Lifetime for the implants, with a yearly check-up at the clinic in Antalya, and 5 years for the zirconia bridge."),
  ("Who looks after me back in the UK?", "Elif stays in touch on WhatsApp. UK dental appointments are not included, so ask your own dentist before you travel."),
  ("I was told I have little bone. Is it possible?", "Often, yes. Some patients need a bone graft, which makes treatment longer. The dentist decides after the 3D scan."),
  ("What are the risks?", "An implant may not join with the bone, and the gum may become inflamed. Smoking, uncontrolled diabetes and gum disease raise the risk.")],
 end_h="Find out the price for your teeth", end="One short form. No obligation.",
 cert="International health tourism authorisation, Turkish Ministry of Health", site="Clinic website", home="/",
 bar=("Get my quote", "WhatsApp"))]

A6 = PAGES[0]
PAGES.append(A6 | dict(
 file="uk/full-mouth-dental-implants", code="UK-FM",
 title="Full Mouth Dental Implants in Turkey from £2,920 per Jaw | Akdeniz Dental",
 desc="Full mouth dental implants in Antalya, Turkey: All-on-4 from £2,920 per jaw, All-on-6 £3,350 per jaw or £5,600 for both. Hotel and transfers included.",
 h1="Full mouth dental implants in Turkey, from £2,920 per jaw",
 lead="All-on-4 from £2,920 per jaw. All-on-6: £3,350 per jaw, £5,600 for both. Fixed zirconia bridge, hotel with breakfast and transfers included. Flights are separate.",
 wa_msg="Hello Elif! Please could you send me a quote for full mouth dental implants.",
 price_h="Full mouth dental implants cost in Turkey", rows=[A6["rows"][1], A6["rows"][0]],
 films=A6["films"][::-1],
 faq=[("All-on-4 or All-on-6: which one do I need?", "All-on-4 holds the teeth of one jaw on four implants, All-on-6 on six. The dentist recommends one after the 3D scan, depending on your bone.")] + A6["faq"]))

CSS = """@font-face{font-family:Mulish;font-weight:200 1000;font-display:swap;src:url(%FONT%) format('woff2')}
:root{--b:#1860ae;--n:#130947;--l:#eef4fa;--t:#3b4256;--g:#0b7a3b}*{box-sizing:border-box}html{scroll-behavior:smooth;scroll-padding-top:12px}body{margin:0;font:17px/1.55 Mulish,system-ui,sans-serif;color:var(--t);background:#fff;padding-bottom:84px}img{max-width:100%;height:auto;display:block}h1,h2,h3{color:var(--n);line-height:1.15;margin:0;text-wrap:balance}h1{font-size:clamp(29px,4.4vw,50px);font-weight:900;letter-spacing:-.02em}h2{font-size:clamp(25px,3.4vw,36px);font-weight:900;letter-spacing:-.01em;margin-bottom:22px}p{margin:0}a{color:var(--b)}.w{max-width:1100px;margin:auto;padding:0 20px}section{padding:50px 0}.top{padding-top:12px;padding-bottom:10px}.top img{width:150px}
.hero{padding:6px 0 34px}.hero .w{display:grid;gap:20px}.lead{font-size:18px;margin-top:10px}.co{display:flex;align-items:center;gap:12px;margin-top:16px}.co i{width:54px;height:54px;border-radius:50%;background:var(--b);color:#fff;font:900 22px/54px Mulish;text-align:center;flex:none}.co b{display:block;color:var(--n)}.co span{font-size:15px}
.hero figure{display:none;margin:22px 0 0}.hero figure img{border-radius:18px;width:300px}.card{background:var(--l);border-radius:20px;padding:20px}.card h2{font-size:24px;margin:0 0 4px}.card form{display:grid;gap:12px;margin-top:14px}.card label{display:grid;gap:5px;font-weight:700;color:var(--n);font-size:16px}input,select{font:inherit;width:100%;min-height:52px;padding:12px 14px;border:1px solid #8a97ad;border-radius:12px;background:#fff;color:var(--n)}.btn{display:flex;align-items:center;justify-content:center;gap:10px;min-height:56px;padding:14px 20px;border:0;border-radius:14px;font:800 18px/1.25 Mulish,system-ui,sans-serif;text-decoration:none;text-align:center;cursor:pointer;background:var(--b);color:#fff}.btn:hover{background:#114b8a}.btn.wa,.bar .btn.wa{padding:0;background:#fff;color:var(--g)}.btn.wa>span{flex:1;display:flex;align-items:center;justify-content:center;gap:10px;min-height:inherit;padding:8px 12px;border:2px solid var(--g);border-radius:14px}.btn.wa:hover{background:#e9f6ee}.btn:disabled{opacity:.65}:focus-visible{outline:3px solid var(--b);outline-offset:3px}.note{font-size:14px;color:#5b6274;margin-top:10px}.er{color:#b3261e;font-weight:700}
.trust{background:var(--n);color:#fff;padding:18px 0}.trust ul{list-style:none;margin:0;padding:0;display:grid;gap:8px;font-weight:700;font-size:16px}.trust li:first-child:before{content:"★ ";color:#ffc94d}
.pt{width:100%;border-collapse:collapse;table-layout:fixed;margin-top:4px}.pt th{text-align:left;color:var(--n);font-size:16px;padding:0 0 10px;vertical-align:bottom}.pt td,.pt tbody th{border-top:1px solid #d5e0ec;padding:16px 8px 16px 0;vertical-align:middle}.pt thead td{border:0}.note a{display:inline-block;padding:10px 0}.pt small{display:block;font-weight:400;color:#5b6274;font-size:14px}.pt td{font-size:clamp(23px,4vw,36px);font-weight:900;color:var(--n);font-variant-numeric:tabular-nums}.pt td.ask{font-size:16px;font-weight:700}
.two{display:grid;gap:30px}.inc ul{list-style:none;padding:0;margin:0;display:grid;gap:11px}.inc li{padding-left:34px;position:relative;color:var(--n);font-weight:600}.inc li:before{content:"";position:absolute;left:4px;top:6px;width:16px;height:8px;border-left:3px solid var(--g);border-bottom:3px solid var(--g);transform:rotate(-45deg)}.exc{background:var(--l);border-radius:14px;padding:18px 20px}.exc h3{font-size:18px;margin-bottom:6px}
.res{background:var(--l)}.strip{display:flex;gap:14px;overflow-x:auto;scroll-snap-type:x mandatory;padding:0 20px 10px;max-width:1100px;margin:auto}.strip img{flex:0 0 78%;max-width:330px;border-radius:14px;scroll-snap-align:center}
.films{display:grid;gap:16px}.film{position:relative;border:0;padding:0;border-radius:16px;overflow:hidden;background:var(--n);cursor:pointer;width:100%;aspect-ratio:16/9;font:800 17px Mulish,sans-serif;color:#fff;text-align:left}.film img{width:100%;height:100%;object-fit:cover}.film span{position:absolute;left:12px;bottom:12px;background:var(--n);padding:9px 14px;border-radius:10px}.film iframe{position:absolute;inset:0;width:100%;height:100%;border:0}
ol{list-style:none;margin:0;padding:0;counter-reset:s;display:grid;gap:22px}ol li{counter-increment:s;display:grid;grid-template-columns:44px 1fr;gap:14px}ol li:before{content:counter(s);width:40px;height:40px;border-radius:50%;background:var(--b);color:#fff;font-weight:900;display:grid;place-items:center}ol h3,.doc h3{font-size:19px;margin-bottom:4px}.docs{display:grid;grid-template-columns:1fr 1fr;gap:16px;max-width:640px}.doc img{width:100%;aspect-ratio:4/5;object-fit:cover;object-position:top;border-radius:14px;margin-bottom:12px}.doc p{font-size:15px}
.revs{display:grid;gap:18px}blockquote{margin:0;border:1px solid #d5e0ec;border-radius:14px;padding:20px}blockquote p{color:var(--n);font-size:18px}cite{display:block;font-style:normal;font-weight:700;margin-top:10px;font-size:15px}.clin{display:grid;grid-template-columns:1fr 1fr;gap:12px}.clin img{width:100%;height:190px;object-fit:cover;border-radius:14px}.clin img:first-child{grid-column:1/-1;height:250px}
details{border-top:1px solid #d5e0ec}details:last-of-type{border-bottom:1px solid #d5e0ec}summary{cursor:pointer;font-weight:800;color:var(--n);padding:17px 0;font-size:18px}details p{padding:0 0 18px}.end{background:var(--b);color:#fff;text-align:center}.end h2{color:#fff;margin-bottom:8px}.end .btn{max-width:400px;margin:20px auto 0;background:#fff;color:var(--b)}footer{padding:34px 0;font-size:14px}footer .w{display:grid;gap:18px}footer img{width:150px;border:1px solid #d5e0ec}footer a{display:inline-block;padding:12px 0}
.mid{max-width:400px;margin-top:22px}.bar{position:fixed;left:0;right:0;bottom:0;background:#fff;box-shadow:0 -6px 24px rgba(19,9,71,.16);padding:10px 12px calc(10px + env(safe-area-inset-bottom));z-index:9;display:grid;grid-template-columns:1.3fr 1fr;gap:10px;transition:transform .25s,visibility .25s}.bar .btn{min-height:50px;padding:10px;font-size:17px}.bar.off{transform:translateY(110%);visibility:hidden}
@media(max-width:359px){.bar .btn{font-size:15px;gap:6px}}@media(min-width:820px){body{padding-bottom:0}.bar{display:none}section{padding:72px 0}.hero{padding:16px 0 56px}.hero .w{grid-template-columns:1.1fr .9fr;gap:60px;align-items:center}.lead{font-size:20px}.hero figure{display:block}.card{padding:28px}.trust ul{grid-template-columns:repeat(3,auto);justify-content:space-between}.two{grid-template-columns:1.2fr .8fr;align-items:start;gap:48px}.inc ul{grid-template-columns:1fr 1fr}.films{grid-template-columns:1fr 1fr}.strip img{flex-basis:300px}ol{grid-template-columns:1fr 1fr;gap:32px 48px}.revs{grid-template-columns:1fr 1fr}.clin{grid-template-columns:2fr 1fr 1fr}.clin img,.clin img:first-child{grid-column:auto;height:300px}footer .w{grid-template-columns:auto 1fr;align-items:center}.faq .w{max-width:860px}}@media(prefers-reduced-motion:reduce){*{transition:none!important;scroll-behavior:auto!important}}"""

HEAD_TAGS = """<script>(function(w,d,s,l,i){w[l]=w[l]||[];w[l].push({'gtm.start':new Date().getTime(),event:'gtm.js'});var f=d.getElementsByTagName(s)[0],j=d.createElement(s);j.async=true;j.src='https://www.googletagmanager.com/gtm.js?id='+i;f.parentNode.insertBefore(j,f);})(window,document,'script','dataLayer','GTM-KP2W6K3');</script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments)}(function(){var d=0,E=['pointerdown','keydown','scroll'];function go(){if(d)return;d=1;E.forEach(function(x){removeEventListener(x,go)});gtag('js',new Date());gtag('config','G-5F4T38S98Z');var s=document.createElement('script');s.async=true;s.src='https://www.googletagmanager.com/gtag/js?id=G-5F4T38S98Z';document.head.appendChild(s)}E.forEach(function(x){addEventListener(x,go,{passive:true})});addEventListener('load',function(){setTimeout(go,3000)})})();</script>
<script async src="https://www.terapimedya.com/izle/t.js"></script>"""

JS = """(function(){var C=%CFG%,q=new URLSearchParams(location.search),f=document.getElementById('lp'),er=f.querySelector('.er'),bt=f.querySelector('button'),k,w,busy;
window.dataLayer=window.dataLayer||[];function ev(n,o){dataLayer.push(Object.assign({event:n,lp:C.page},o||{}))}
function say(m){er.textContent=m;er.hidden=false}
function rc(){if(k||C.preview)return;k=1;window.lpRc=function(){w=grecaptcha.render(f.querySelector('.rc'),{sitekey:'6LfJZzopAAAAAKs_AypqZ5xQhb0vSWGIOACMWitR',size:innerWidth<400?'compact':'normal'})};var s=document.createElement('script');s.src='https://www.google.com/recaptcha/api.js?onload=lpRc&render=explicit&hl='+C.lang;document.head.appendChild(s)}
f.addEventListener('focusin',function(){rc();if(!f.dataset.s){f.dataset.s=1;ev('lp_form_start')}});
f.addEventListener('submit',function(x){x.preventDefault();if(busy)return;er.hidden=true;var n=f.elements.namedItem('name').value.trim(),p=f.phone.value.trim(),d=p.replace(/\\D/g,'');
if(!n||d.length<9||d.length>15||!/^[+\\d().\\s-]+$/.test(p))return say(C.err);
if(C.preview)return say(C.pv);var t=w!==undefined&&grecaptcha.getResponse(w);if(!t){rc();return say(C.cap)}
var b={name:n,phone:p,teeth:f.teeth.value,page:C.page,code:C.code,'g-recaptcha-response':t};['utm_source','utm_medium','utm_campaign','utm_term','utm_content','campaignid','group','gclid','gbraid','wbraid'].forEach(function(i){if(q.get(i))b[i]=q.get(i).slice(0,200)});
busy=1;bt.disabled=true;fetch(f.action,{method:'POST',headers:{'Content-Type':'application/json',Accept:'application/json'},body:JSON.stringify(b)}).then(function(r){if(!r.ok)throw 0;location.href=C.thanks+'?lp='+encodeURIComponent(C.code)}).catch(function(){busy=0;bt.disabled=false;if(w!==undefined)grecaptcha.reset(w);say(C.fail)})});
var sx=q.get('utm_medium')==='pmax'?'-MAX':{cost:'-C',package:'-P',packages:'-P',antalya:'-A'}[q.get('group')]||'';document.querySelectorAll('a[data-wa]').forEach(function(a){if(sx)a.href=a.href.replace('%5D',sx+'%5D');a.addEventListener('click',function(){ev('lp_whatsapp_click',{place:a.dataset.wa})})});
document.querySelectorAll('.film').forEach(function(b){b.addEventListener('click',function(){if(b.querySelector('iframe'))return;var i=document.createElement('iframe');i.src='https://www.youtube-nocookie.com/embed/'+b.dataset.v+'?autoplay=1&rel=0';i.allow='autoplay; encrypted-media; picture-in-picture';i.allowFullscreen=true;i.title=b.innerText;b.appendChild(i);ev('lp_film',{film:b.dataset.v})})});
var base=[];document.querySelectorAll('a[data-wa]').forEach(function(a){base.push([a,a.href])});f.teeth.addEventListener('change',function(){base.forEach(function(x){x[0].href=x[1].replace(/%5B(?!.*%5B)/,encodeURIComponent(f.teeth.value+'. ')+'%5B')})});var bar=document.querySelector('.bar');if('IntersectionObserver' in window){var seen=true,typ=false,tg=function(){bar.classList.toggle('off',seen||typ)};new IntersectionObserver(function(z){seen=z[0].isIntersecting;tg()}).observe(bt);f.addEventListener('focusin',function(){typ=true;tg()});new IntersectionObserver(function(z){if(!z[0].isIntersecting){typ=false;tg()}}).observe(f)}})();"""

def embed(s):
    def data(m):
        f = SITE / m[1].lstrip("/"); t = "font/woff2" if f.suffix == ".woff2" else mimetypes.guess_type(f.name)[0] or "image/webp"
        return f"data:{t};base64," + base64.b64encode(f.read_bytes()).decode()
    s = re.sub(r'<link rel="(?:preload|icon)"[^>]*>\n', "", s); s = re.sub(r"(/(?:images|fonts)/[\w./-]+\.(?:webp|png|woff2))", data, s)
    return s

def build(p, preview=True):
    F = p["form"]; wa = lambda place, cls="btn wa", txt=None: f'<a class="{cls}" data-wa="{place}" href="https://api.whatsapp.com/send/?phone=%2B{p["phone"]}&amp;text={quote(p["wa_msg"] + " [" + p["code"] + "]")}" target="_blank" rel="noopener"><span>{WA}{e(txt or F["alt"])}</span></a>'
    img = lambda src, w, h, alt, lazy=True: f'<img {"loading=lazy " if lazy else ""}src="/images/{src}" width="{w}" height="{h}" alt="{e(alt)}">'
    sec = lambda cls, h, body: f'<section{" class=" + cls if cls else ""}><div class="w"><h2>{e(h)}</h2>{body}</div></section>'
    cta = f'<a class="btn mid" href="#quote">{e(F["btn"])}</a>'
    td = lambda v: f'<td class="ask">{e(v)}</td>' if not re.search(r"\d", v) else f"<td>{e(v)}</td>"
    form = (f'<div class="card" id="quote"><h2>{e(F["h"])}</h2><p>{e(F["sub"])}</p><form id="lp" action="https://submit-form.com/RmAzQtoT" method="post" novalidate>'
      f'<label>{e(F["name"])}<input name="name" autocomplete="given-name" maxlength="60" required></label><label>{e(F["tel"])}<input name="phone" type="tel" autocomplete="tel" inputmode="tel" maxlength="24" placeholder="{e(F["ph"])}" required></label>'
      f'<label>{e(F["q"])}<select name="teeth">{"".join(f"<option>{e(o)}</option>" for o in F["opts"])}</select></label><div class="rc"></div><p class="er" role="alert" hidden></p><button class="btn" type="submit">{e(F["btn"])}</button>{wa("hero")}</form><p class="note">{e(F["note"])}</p></div>')
    b = [f'<header class="w top">{img("logo.png", 363, 91, "Akdeniz Dental Clinic", False)}</header><main>',
     f'<section class="hero"><div class="w"><div><h1>{e(p["h1"])}</h1><p class="lead">{e(p["lead"])}</p><div class="co"><i aria-hidden="true">{p["person"][0]}</i><div><b>{e(p["person"])} answers you</b><span>English-speaking patient coordinator</span></div></div><figure>{img("gallery/before-after6-480.webp", 480, 480, "Teeth before and after treatment at Akdeniz Dental")}<figcaption class="note">A patient of our clinic. Every treatment is different.</figcaption></figure></div>{form}</div></section>',
     f'<div class="trust"><div class="w"><ul>{"".join(f"<li>{e(t)}</li>" for t in p["trust"])}</ul></div></div>',
     sec("", p["price_h"], f'<table class="pt"><thead><tr><td></td>{"".join(f"<th scope=col>{e(c)}</th>" for c in p["cols"])}</tr></thead><tbody>{"".join(f"<tr><th scope=row>{e(a)}<small>{e(s)}</small></th>{td(x)}{td(y)}</tr>" for a, s, x, y in p["rows"])}</tbody></table><p class="note">{e(p["price_note"])}</p>{cta}'),
     f'<section class="inc" style="padding-top:0"><div class="w two"><div><h2>{e(p["inc_h"])}</h2><ul>{"".join(f"<li>{e(i)}</li>" for i in p["inc"])}</ul></div><div class="exc"><h3>{e(p["exc_h"])}</h3><p>{e(p["exc"])}</p></div></div></section>',
     f'<section class="res"><div class="w"><h2>{e(p["res_h"])}</h2></div><div class="strip" tabindex="0" role="group" aria-label="{e(p["res_h"])}">{"".join(img(s, w, h, "Teeth before and after treatment at Akdeniz Dental") for s, w, h in p["res"])}</div><div class="w"><p class="note">{e(p["res_note"])}</p></div></section>',
     sec("", p["film_h"], f'<div class="films">{"".join(f"""<button class=film type=button data-v="{v}">{img(s, 480, 262, "")}<span>▶ {e(t)}</span></button>""" for v, s, t in p["films"])}</div><p class="note">{e(p["film_note"])}</p>'),
     sec("res", p["step_h"], f'<ol>{"".join(f"<li><div><h3>{e(a)}</h3><p>{e(t)}</p></div></li>" for a, t in p["steps"])}</ol>{cta}'),
     sec("", p["doc_h"], f'<div class="docs">{"".join(f"""<div class=doc>{img(f"homepage-1/team/{i}-480.webp", 480, 600, n)}<h3>{e(n)}</h3><p>{e(r)}</p></div>""" for i, n, r in p["docs"])}</div>'),
     sec('"" style="padding-top:0"', p["rev_h"], f'<div class="revs">{"".join(f"<blockquote><p>{e(t)}</p><cite>{e(n)}</cite></blockquote>" for t, n in p["revs"])}</div><p class="note">{e(p["rev_note"])} <a href="https://www.google.com/maps?cid=17203087416811821981" target="_blank" rel="noopener">{e(p["rev_link"])}</a></p>'),
     sec('"" style="padding-top:0"', p["clinic_h"], f'<div class="clin">{img("homepage-1/portfolio/clinic-1.webp", 770, 770, "Waiting area")}{img("homepage-1/portfolio/clinic-5-480.webp", 480, 480, "Reception")}{img("homepage-1/portfolio/clinic-3-480.webp", 480, 480, "Entrance")}</div>'),
     sec('"faq" style="padding-top:0"', p["faq_h"], "".join(f"<details><summary>{e(a)}</summary><p>{e(t)}</p></details>" for a, t in p["faq"])),
     f'<section class="end"><div class="w"><h2>{e(p["end_h"])}</h2><p>{e(p["end"])}</p><a class="btn" href="#quote">{e(F["btn"])}</a></div></section></main>',
     f'<footer><div class="w">{img("health-tourism-authorization-2026-small.webp", 320, 237, p["cert"])}<div><b>Özel Antalya Akdeniz Ağız ve Diş Sağlığı Polikliniği</b><br>{e(p["cert"])}<br>Çaybaşı, 1358. Sk. Premier Plaza D:1 B Blok, 07100 Muratpaşa/Antalya<br><a href="{p["home"]}">{e(p["site"])}</a></div></div></footer>',
     f'<div class="bar off"><a class="btn" href="#quote">{e(p["bar"][0])}</a>{wa("bar", txt=p["bar"][1])}</div>']
    cfg = dict(page=p["file"], code=p["code"], lang=p["lang"][:2], thanks="/thank-you", err=F["err"], cap=F["cap"], fail=F["fail"], preview=preview, **({"pv": "Preview: the form is not sent."} if preview else {}))
    css = CSS.replace("%FONT%", "/fonts/google/mulish-normal-latin.woff2")
    s = (f'<!DOCTYPE html>\n<html lang="{p["lang"]}">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width,initial-scale=1">\n<meta name="robots" content="noindex, follow">\n<title>{e(p["title"])}</title>\n<meta name="description" content="{e(p["desc"])}">\n<link rel="icon" href="/images/fevicon.png">\n<link rel="preload" as="font" type="font/woff2" href="/fonts/google/mulish-normal-latin.woff2" crossorigin>\n'
         + ("" if preview else HEAD_TAGS + "\n") + f"<style>{css}</style>\n</head>\n<body>\n" + "\n".join(b) + f'\n<script>{JS.replace("%CFG%", json.dumps(cfg, ensure_ascii=False))}</script>\n</body>\n</html>\n')
    if preview: s = embed(s)
    return s

if __name__ == "__main__":
    if sys.argv[1:] == ["--site"]:
        for p in PAGES: (SITE / (p["file"] + ".html")).write_text(build(p, False), encoding="utf-8"); print(p["file"])
        sys.exit()
    out = pathlib.Path(sys.argv[1])
    if out.resolve() == SITE or SITE in out.resolve().parents: sys.exit("previews do not go into site/; use --site")
    out.mkdir(parents=True, exist_ok=True)
    for p in PAGES:
        n = p["file"].replace("/", "-"); (out / f"{n}.html").write_text(build(p), encoding="utf-8"); print(n, len(build(p, False)))
        if "--plain" in sys.argv: (out / f"{n}.plain.html").write_text(build(p, False), encoding="utf-8")
