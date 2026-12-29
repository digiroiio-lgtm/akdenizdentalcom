"""Short landing pages for ads (noindex). The long treatment pages stay for Google search.
Run: python3 tools/ads_landing.py   Rewrites the pages in PAGES. Prices come from the treatment pages."""
import html, pathlib
from urllib.parse import quote
ROOT = pathlib.Path(__file__).resolve().parent.parent / 'site'
E = html.escape
PAGES = [dict(
 file='ru/lp-implant.html', lang='ru', phone='905549874049',
 title='Все зубы на имплантах в Анталии — Akdeniz Dental',
 msg='Здравствуйте, Алиман! Хочу узнать цену имплантации всех зубов. Могу прислать снимок.',
 h1='Все зубы на имплантах — от 3500 € за челюсть',
 lead='Импланты, циркониевый мост, отель и трансфер в Анталии уже в этой цене.',
 cta='Моя цена в WhatsApp', cta_short='Моя цена в WhatsApp',
 under='Пришлите снимок или фото зубов. План лечения с ценой бесплатный.',
 hero=('../images/gallery/before-after6.webp', 'Пациент Akdeniz Dental до и после лечения'), hero_cap='Пациент нашей клиники, до и после',
 price_h='Сколько это стоит', price_cols=('На 4 имплантах', 'На 6 имплантах'), price_sub=('All-on-4', 'All-on-6'),
 price_rows=[('Одна челюсть', '3500 €', '4000 €'), ('Обе челюсти', '6000 €', '6700 €')],
 price_note='Цены «от». Точную сумму вы видите в письменном плане до начала лечения.',
 inc_h='Уже в цене', inc=['Импланты Osstem и местная анестезия', 'Временный мост на время заживления', 'Постоянный циркониевый мост, 12 коронок на челюсть', 'Осмотр, рентген и 3D-снимок', 'Отель с завтраком', 'Трансфер из аэропорта и обратно'],
 exc_h='Оплачивается отдельно', exc='Авиабилеты. Если потребуется: удаление зуба 75–100 €, костная пластика 250 €, синус-лифтинг 300 €. По желанию: седация 400 €.',
 res_h='Результаты наших пациентов', res=[12, 1, 10, 44, 33, 36], res_note='Лечение у каждого пациента было своим. Ваш результат зависит от состояния зубов и кости.',
 step_h='Как всё проходит', steps=[('Напишите в WhatsApp', 'Пришлите панорамный снимок или фото. Мы ответим на русском и составим план с ценой.'), ('Первый визит, 3 ночи', 'Осмотр, 3D-снимок, установка имплантов и временных зубов.'), ('Дома, обычно 3–4 месяца', 'Импланты срастаются с костью. Вы носите временный мост.'), ('Второй визит, 4–5 ночей', 'Примерка и установка постоянного моста.')],
 doc_h='Кто проводит операцию', docs=[('dr-mehmet-onur-merey', 'Dr. Mehmet Onur Merey', 'Челюстно-лицевой хирург'), ('dr-selen', 'Dr. Selen Elif Merey', 'Хирург-стоматолог')],
 rev_h='Отзывы из Google', revs=[('Stephen Frank', 'Очень подробный процесс от начала до конца, новые зубы отличные. Дружелюбные люди, понятный план поездки.'), ('Joanne Hathaway', 'Я очень боюсь стоматологов и с ужасом ждала этой поездки. Сказать, что я приятно удивлена, — ничего не сказать.')],
 rev_note='Отрывки, перевод с английского.', rev_link=('Все отзывы на Google', 'https://www.google.com/maps?cid=17203087416811821981'),
 faq_h='Что спрашивают чаще всего', faq=[('Останусь ли я без зубов?', 'Временный мост входит в пакет. Врач проверяет, можно ли поставить его уже в первый визит: это зависит от устойчивости имплантов.'), ('Мне говорили, что мало кости. Это возможно?', 'Часто да. Одним пациентам подходят импланты под наклоном, другим сначала нужна костная пластика. Врач решает после 3D-снимка.'), ('Какая гарантия?', 'На импланты пожизненная при ежегодном осмотре в Анталье, на циркониевый мост пять лет.'), ('Какие есть риски?', 'Имплант может не срастись с костью, десна может воспалиться. Риск повышают курение, неконтролируемый диабет и пародонтит. Расскажите врачу о болезнях и лекарствах.')],
 end_h='Узнайте цену для своих зубов', end='Одно сообщение и снимок. Без обязательств.',
 cert='Разрешение Минздрава Турции на международный медицинский туризм', clinic='Özel Antalya Akdeniz Ağız ve Diş Sağlığı Polikliniği', addr='Çaybaşı Mah. 1358 Sok. Premier Plaza B Blok Kat:1, Antalya')]

HEAD = """<script>(function(w,d,s,l,i){w[l]=w[l]||[];w[l].push({'gtm.start':new Date().getTime(),event:'gtm.js'});var f=d.getElementsByTagName(s)[0],j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;j.src='https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);})(window,document,'script','dataLayer','GTM-KP2W6K3');</script>"""
CSS = """:root{--b:#1860ae;--n:#130947;--l:#eef4fa;--t:#3b4256;--g:#0b7a3b}*{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;font:17px/1.55 Mulish,system-ui,sans-serif;color:var(--t);background:#fff;padding-bottom:84px}img{max-width:100%;height:auto;display:block}h1,h2,h3{color:var(--n);line-height:1.15;margin:0;text-wrap:balance}h1{font-size:clamp(31px,5vw,52px);font-weight:900;letter-spacing:-.02em}h2{font-size:clamp(25px,3.4vw,36px);font-weight:900;letter-spacing:-.01em;margin-bottom:22px}p{margin:0}.w{max-width:1080px;margin:auto;padding:0 20px}section{padding:52px 0}.top{display:flex;align-items:center;padding-top:14px;padding-bottom:14px}.top img{width:158px;height:auto}
.hero{padding:10px 0 48px}.hero .w{display:grid;gap:24px}.hero p.lead{font-size:19px;margin:14px 0 22px}.hero figure{margin:0}.hero figure img{width:100%;aspect-ratio:1;object-fit:cover;border-radius:18px}.hero figcaption,.note{font-size:14px;color:#5b6274;margin-top:10px}
.cta{display:flex;align-items:center;justify-content:center;gap:10px;background:var(--g);color:#fff;font-weight:800;font-size:18px;text-decoration:none;border-radius:14px;padding:17px 22px;text-align:center}.cta:hover{background:#096632}.cta:focus-visible,summary:focus-visible,a:focus-visible{outline:3px solid var(--b);outline-offset:3px}.cta svg{flex:none}.under{font-size:15px;margin-top:12px}
.price{background:var(--n);color:#d6dcf0}.price h2{color:#fff}.pt{width:100%;border-collapse:collapse;table-layout:fixed}.pt th{font-weight:700;color:#fff;text-align:left;padding:0 0 14px;vertical-align:bottom;font-size:16px}.pt th small{display:block;font-weight:400;color:#aeb9dc;font-size:14px}.pt td{border-top:1px solid #3a3473;padding:18px 0;color:#fff}.pt tr>:first-child{width:31%}.pt td:first-child{padding-right:10px;line-height:1.3}.pt td+td{font-size:clamp(25px,4vw,38px);font-weight:900;font-variant-numeric:tabular-nums}.price .note{color:#aeb9dc}.price .cta{margin-top:24px;max-width:430px}
.inc ul{list-style:none;padding:0;margin:0;display:grid;gap:12px}.inc li{padding-left:34px;position:relative;color:var(--n);font-weight:600}.inc li:before{content:"";position:absolute;left:4px;top:6px;width:16px;height:8px;border-left:3px solid var(--g);border-bottom:3px solid var(--g);transform:rotate(-45deg)}.exc{margin-top:26px;background:var(--l);border-radius:14px;padding:18px 20px}.exc h3{font-size:18px;margin-bottom:6px}
.res{background:var(--l)}.strip{display:flex;gap:14px;overflow-x:auto;scroll-snap-type:x mandatory;padding:0 20px 10px;max-width:1080px;margin:auto}.strip img{flex:0 0 78%;max-width:330px;height:auto;border-radius:14px;scroll-snap-align:center}
ol{list-style:none;margin:0;padding:0;counter-reset:s;display:grid;gap:22px}ol li{counter-increment:s;display:grid;grid-template-columns:44px 1fr;gap:14px}ol li:before{content:counter(s);width:40px;height:40px;border-radius:50%;background:var(--b);color:#fff;font-weight:900;display:grid;place-items:center}ol h3,.doc h3{font-size:19px;margin-bottom:4px}
.docs{display:grid;grid-template-columns:1fr 1fr;gap:16px}.doc img{width:100%;aspect-ratio:4/5;object-fit:cover;object-position:top;border-radius:14px;background:var(--l);margin-bottom:12px}.doc p{font-size:15px}
.revs{display:grid;gap:18px}blockquote{margin:0;border:1px solid #d5e0ec;border-radius:14px;padding:20px}blockquote p{color:var(--n);font-size:18px}blockquote cite{display:block;font-style:normal;font-weight:700;margin-top:10px;font-size:15px}
a{color:var(--b)}.cta{color:#fff}details{border-top:1px solid #d5e0ec}details:last-of-type{border-bottom:1px solid #d5e0ec}summary{cursor:pointer;font-weight:800;color:var(--n);padding:17px 0;font-size:18px}details p{padding:0 0 18px}
.end{background:var(--b);color:#fff;text-align:center}.end h2{color:#fff;margin-bottom:10px}.end .cta{max-width:430px;margin:22px auto 0}footer{padding:36px 0;font-size:14px}footer .w{display:grid;gap:18px}footer img{width:150px;height:auto;border:1px solid #d5e0ec}
.bar{position:fixed;left:0;right:0;bottom:0;background:#fff;box-shadow:0 -6px 24px rgba(19,9,71,.16);padding:10px 14px calc(10px + env(safe-area-inset-bottom));z-index:9}.bar .cta{padding:14px}
@media(min-width:820px){body{padding-bottom:0}.bar{display:none}section{padding:76px 0}.hero .w{grid-template-columns:1.05fr .95fr;align-items:center;gap:56px}.hero .cta{display:inline-flex}.inc ul{grid-template-columns:1fr 1fr}.strip img{flex-basis:300px}ol{grid-template-columns:1fr 1fr;gap:32px 48px}.docs{max-width:640px;gap:28px}.revs{grid-template-columns:1fr 1fr}footer .w{grid-template-columns:auto 1fr;align-items:center}.faq .w{max-width:820px}}"""
ICON = '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 11.5a8.4 8.4 0 0 1-12.3 7.4L3 21l2.1-5.5A8.4 8.4 0 1 1 21 11.5Z"/></svg>'

def build(p):
    wa = f"https://api.whatsapp.com/send/?phone=%2B{p['phone']}&amp;text={quote(p['msg'])}"
    cta = lambda t: f'<a class="cta" href="{wa}" rel="noopener">{ICON}{E(t)}</a>'
    g = '../images/gallery/before-after'
    o = [f'<!DOCTYPE html>\n<html lang="{p["lang"]}">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width,initial-scale=1">\n<meta name="robots" content="noindex, follow">\n<title>{E(p["title"])}</title>\n<meta name="description" content="{E(p["lead"])}">\n<link rel="icon" href="../images/fevicon.png">\n<link rel="preload" as="image" href="{p["hero"][0]}">\n<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Mulish:wght@400;600;700;800;900&amp;display=swap">\n{HEAD}\n<style>{CSS}</style>\n</head>\n<body>']
    a = o.append
    a('<noscript><iframe src="https://www.googletagmanager.com/ns.html?id=GTM-KP2W6K3" height="0" width="0" style="display:none"></iframe></noscript>')
    a('<header class="w top"><img src="../images/logo.png" width="363" height="91" alt="Akdeniz Dental Clinic"></header>\n<main>')
    a(f'<section class="hero"><div class="w"><div><h1>{E(p["h1"])}</h1><p class="lead">{E(p["lead"])}</p>{cta(p["cta"])}<p class="under">{E(p["under"])}</p></div><figure><img src="{p["hero"][0]}" width="700" height="700" alt="{E(p["hero"][1])}"><figcaption>{E(p["hero_cap"])}</figcaption></figure></div></section>')
    c, s = p['price_cols'], p['price_sub']
    a(f'<section class="price"><div class="w"><h2>{E(p["price_h"])}</h2><table class="pt"><thead><tr><th></th>' + ''.join(f'<th scope="col">{E(x)}<small>{y}</small></th>' for x, y in zip(c, s)) + '</tr></thead><tbody>' + ''.join(f'<tr><td>{E(r[0])}</td><td>{r[1]}</td><td>{r[2]}</td></tr>' for r in p['price_rows']) + f'</tbody></table><p class="note">{E(p["price_note"])}</p>{cta(p["cta"])}</div></section>')
    a(f'<section class="inc"><div class="w"><h2>{E(p["inc_h"])}</h2><ul>' + ''.join(f'<li>{E(x)}</li>' for x in p['inc']) + f'</ul><div class="exc"><h3>{E(p["exc_h"])}</h3><p>{E(p["exc"])}</p></div></div></section>')
    a(f'<section class="res"><div class="w"><h2>{E(p["res_h"])}</h2></div><div class="strip" tabindex="0">' + ''.join(f'<img loading="lazy" src="{g}{n}-480.webp" width="480" height="480" alt="{E(p["hero"][1])}">' for n in p['res']) + f'</div><div class="w"><p class="note">{E(p["res_note"])}</p></div></section>')
    a(f'<section><div class="w"><h2>{E(p["step_h"])}</h2><ol>' + ''.join(f'<li><div><h3>{E(x)}</h3><p>{E(y)}</p></div></li>' for x, y in p['steps']) + '</ol></div></section>')
    a(f'<section style="padding-top:0"><div class="w"><h2>{E(p["doc_h"])}</h2><div class="docs">' + ''.join(f'<div class="doc"><img loading="lazy" src="../images/homepage-1/team/{f}-480.webp" width="480" height="600" alt="{E(n)}"><h3>{E(n)}</h3><p>{E(r)}</p></div>' for f, n, r in p['docs']) + '</div></div></section>')
    a(f'<section style="padding-top:0"><div class="w"><h2>{E(p["rev_h"])}</h2><div class="revs">' + ''.join(f'<blockquote><p>{E(t)}</p><cite>{E(n)}</cite></blockquote>' for n, t in p['revs']) + f'</div><p class="note">{E(p["rev_note"])} <a href="{E(p["rev_link"][1])}" target="_blank" rel="noopener">{E(p["rev_link"][0])}</a></p></div></section>')
    a(f'<section class="faq" style="padding-top:0"><div class="w"><h2>{E(p["faq_h"])}</h2>' + ''.join(f'<details><summary>{E(q)}</summary><p>{E(t)}</p></details>' for q, t in p['faq']) + '</div></section>')
    a(f'<section class="end"><div class="w"><h2>{E(p["end_h"])}</h2><p>{E(p["end"])}</p>{cta(p["cta"])}</div></section>\n</main>')
    a(f'<footer><div class="w"><img loading="lazy" src="../images/health-tourism-authorization-2026-small.webp" width="320" height="237" alt="{E(p["cert"])}"><div><b>{E(p["clinic"])}</b><br>{E(p["cert"])}<br>{E(p["addr"])}</div></div></footer>')
    a(f'<div class="bar">{cta(p["cta_short"])}</div>\n</body>\n</html>\n')
    (ROOT / p['file']).write_text('\n'.join(o), 'utf-8')
for p in PAGES: build(p); print(p['file'])
