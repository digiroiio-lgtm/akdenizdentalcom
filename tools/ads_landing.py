"""Short landing pages for ads (noindex). The long treatment pages stay for Google search.
Run: python3 tools/ads_landing.py   Rewrites the pages in PAGES. Prices come from the treatment pages."""
import html, pathlib
from urllib.parse import quote
ROOT = pathlib.Path(__file__).resolve().parent.parent / 'site'
E = lambda s: html.escape(s).replace(' €', '&nbsp;€')  # keep the price and € together
RU = dict(lang='ru', phone='905549874049', cta='Моя цена в WhatsApp', cta_short='Моя цена в WhatsApp',
 inc_h='Уже в цене', exc_h='Оплачивается отдельно', step_h='Как всё проходит', price_h='Сколько это стоит',
 res_h='Результаты наших пациентов', hero_alt='Пациент Akdeniz Dental до и после лечения', hero_cap='Пациент нашей клиники. Лечение у каждого было своим.',
 price_note='Точную сумму вы видите в письменном плане до начала лечения.',
 rev_h='Что говорят пациенты', rev_note='Отрывки, перевод с английского.', rev_link=('Отзывы на Google', 'https://www.google.com/maps?cid=17203087416811821981'),
 faq_h='Что спрашивают чаще всего', end_h='Узнайте цену для своих зубов', end='Одно сообщение и снимок. Без обязательств.',
 cert='Разрешение Минздрава Турции на международный медицинский туризм', clinic='Özel Antalya Akdeniz Ağız ve Diş Sağlığı Polikliniği', addr='Çaybaşı, 1358. Sk. Premier Plaza D:1 B Blok, 07100 Muratpaşa/Antalya')
RO = dict(lang='ro', phone='905412483530', cta='Prețul meu pe WhatsApp', cta_short='Prețul meu pe WhatsApp',
 inc_h='Inclus în preț', exc_h='Se plătește separat', step_h='Cum decurge tratamentul', price_h='Cât costă',
 res_h='Rezultatele pacienților noștri', hero_alt='Pacient Akdeniz Dental înainte și după tratament', hero_cap='Pacient al clinicii noastre. Fiecare tratament a fost diferit.',
 price_note='Suma exactă o vedeți în planul scris, înainte de începerea tratamentului.', res_note='Fiecare pacient a avut un tratament diferit. Rezultatul dumneavoastră depinde de starea dinților și a osului.',
 rev_h='Ce spun pacienții', rev_note='Fragmente, traduse din engleză.', rev_link=('Recenzii pe Google', 'https://www.google.com/maps?cid=17203087416811821981'),
 faq_h='Întrebări frecvente', end_h='Aflați prețul pentru dinții dumneavoastră', end='Un mesaj și o radiografie. Fără obligații.',
 cert='Autorizație de turism medical internațional de la Ministerul Sănătății din Turcia', clinic='Özel Antalya Akdeniz Ağız ve Diş Sağlığı Polikliniği', addr='Çaybaşı, 1358. Sk. Premier Plaza D:1 B Blok, 07100 Muratpaşa/Antalya')
G = '../images/gallery/before-after'
gal = lambda *n: [(f'{G}{i}-480.webp', 480, 480) for i in n]
EMAX = [(f'../images/emax-veneers-before-after-{i}-600.webp', 1080, h) for i, h in ((1, 814), (2, 800), (3, 808))]
A6 = [('../images/all-on-6-dental-implants-01-480.webp', 480, 480)]
LAB = '../images/akdeniz-dental-lab/lab-'

PAGES = [
 RU | dict(file='ru/lp-implant.html', title='Имплантация зубов в Турции: All-on-4 и All-on-6 — Akdeniz Dental',
 msg='Здравствуйте, Алиман! Хочу узнать цену имплантации всех зубов. Могу прислать снимок.',
 h1='Имплантация всех зубов в Турции — от 3500\u00a0€ за челюсть', lead='Импланты, циркониевый мост, отель и трансфер уже в этой цене. Клиника в Анталии.', price_h='Импланты в Турции: цены', inc_h='Под ключ: что уже в цене',
 under='Пришлите снимок или фото зубов. План лечения с ценой бесплатный.', hero=('../images/all-on-6-dental-implants-01.webp', 1080, 1080), hero_alt='Новые зубы All-on-6 в Akdeniz Dental', hero_crop=1, hero_cap='All-on-6 в нашей клинике, после лечения. Фото «до» ниже.',
 price_cols=[('На 4 имплантах', 'All-on-4'), ('На 6 имплантах', 'All-on-6')], price_rows=[('Одна челюсть', '3500 €', '4000 €'), ('Обе челюсти', '6000 €', '6700 €')],
 price_note='Цены «от». Точную сумму вы видите в письменном плане до начала лечения.',
 inc=['Импланты Osstem и местная анестезия', 'Временный мост на время заживления', 'Постоянный циркониевый мост, 12 коронок на челюсть', 'Осмотр, рентген и 3D-снимок', 'Отель с завтраком', 'Трансфер из аэропорта и обратно'],
 exc='Авиабилеты. Если потребуется: удаление зуба 75–100 €, костная пластика 250 €, синус-лифтинг 300 €. По желанию: седация 400 €.',
 res=A6 + gal(6, 12, 1, 44, 33), res_note='Лечение у каждого пациента было своим. Ваш результат зависит от состояния зубов и кости.',
 steps=[('Напишите в WhatsApp', 'Пришлите панорамный снимок или фото. Мы ответим на русском и составим план с ценой.'), ('Первый визит, 3 ночи', 'Осмотр, 3D-снимок, установка имплантов и временных зубов.'), ('Дома, обычно 3–4 месяца', 'Импланты срастаются с костью. Вы носите временный мост.'), ('Второй визит, 4–5 ночей', 'Примерка и установка постоянного моста.')],
 doc_h='Кто проводит операцию', docs=[('dr-mehmet-onur-merey', 'Dr. Mehmet Onur Merey', 'Челюстно-лицевой хирург'), ('dr-selen', 'Dr. Selen Elif Merey', 'Хирург-стоматолог')],
 revs=[('Stephen Frank', 'Очень подробный процесс от начала до конца, новые зубы отличные. Дружелюбные люди, понятный план поездки.'), ('Joanne Hathaway', 'Я очень боюсь стоматологов и с ужасом ждала этой поездки. Сказать, что я приятно удивлена, — ничего не сказать.')],
 faq=[('Останусь ли я без зубов?', 'Временный мост входит в пакет. Врач проверяет, можно ли поставить его уже в первый визит: это зависит от устойчивости имплантов.'), ('Мне говорили, что мало кости. Это возможно?', 'Часто да. Одним пациентам подходят импланты под наклоном, другим сначала нужна костная пластика. Врач решает после 3D-снимка.'), ('Какая гарантия?', 'На импланты пожизненная при ежегодном осмотре в Анталье, на циркониевый мост пять лет.'), ('Какие есть риски?', 'Имплант может не срастись с костью, десна может воспалиться. Риск повышают курение, неконтролируемый диабет и пародонтит. Расскажите врачу о болезнях и лекарствах.')]),

 RU | dict(file='ru/lp-koronki.html', title='Зубы в Турции: цены на циркониевые коронки — Akdeniz Dental',
 msg='Здравствуйте, Алиман! Хочу узнать цену коронок для моих зубов. Могу прислать фото и снимок.',
 h1='Новые зубы в Турции за один визит — 20\u00a0коронок 3350\u00a0€', lead='Циркониевые коронки, 5 ночей в отеле и трансфер в одной цене. Одна коронка — 150 €. Стоматология в Анталии.', price_h='Зубы в Турции: цены',
 under='Пришлите фото зубов и снимок. План с числом коронок и ценой бесплатный.', hero=(G + '10.webp', 700, 700),
 price_list=[('24 коронки', '12 сверху и 12 снизу', '3600 €'), ('20 коронок', '10 сверху и 10 снизу', '3350 €'), ('16 коронок', 'Зубы, которые видны в улыбке', '2800 €'), ('Одна коронка', 'Без отеля и трансфера', '150 €')],
 inc_h='Что входит в пакет', inc=['Циркониевые коронки на своих зубах', 'Осмотр, рентген и план лечения', '5 ночей в отеле с завтраком', 'Трансфер из аэропорта и обратно'],
 exc='Перелёт. Если потребуется: лечение канала 250 € (зуб с одним корнем), удаление зуба 75–100 €, ночная капа 100 €. Если зубов не хватает, нужен отдельный план с имплантами.',
 photo=(LAB + '10.webp', LAB + '10-480.webp', 'Зубной техник в лаборатории Akdeniz Dental', 'Коронки делают в нашей собственной лаборатории', 'Врач проверяет цвет, посадку и прикус до окончательной установки.'),
 res=gal(22, 43, 27, 42, 5, 18), res_note='Лечение у каждого пациента было своим. Ваш результат зависит от состояния зубов.',
 steps=[('Напишите в WhatsApp', 'Пришлите фото и снимок. Мы ответим на русском и посчитаем, сколько коронок вам нужно.'), ('Осмотр в Анталии', 'Врач проверяет зубы, дёсны и прикус. Вы согласуете число, цвет и форму коронок.'), ('Подготовка и временные зубы', 'Зубы обтачивают под местной анестезией и сканируют. Вы не остаётесь без зубов.'), ('Примерка и установка', 'Врач проверяет цвет, посадку и прикус, затем закрепляет коронки. Всего около 5 ночей.')],
 doc_h='Наши врачи', docs=[('dr-mustafa-akca', 'Dr. Mustafa Akça', 'Восстановление зубов и работы из циркония'), ('dr-ali-burak-bozkurt', 'Dr. Ali Burak Bozkurt', 'Стоматолог-эстетист')],
 revs=[('MargaretAllis', 'Не могу быть довольнее тем, как мне сделали зубы. От начала до конца всё было очень профессионально.'), ('steve evs', 'Сервис и лечение на пять звёзд с самого начала. Вам всё подробно объясняют.')],
 faq=[('Сколько коронок мне нужно?', 'Столько, сколько решает вашу проблему, и не больше. Здоровый зуб не стоит закрывать коронкой ради полного пакета. Врач объяснит причину для каждого зуба.'), ('Правда ли, что зубы обтачивают?', 'Да, под коронку зуб обтачивают, и это необратимо. Если зуб в основном здоров, спросите о пломбе, накладке или винире.'), ('Какая гарантия?', 'Пять лет на циркониевые коронки.'), ('Какие есть риски?', 'Зубы могут быть чувствительными несколько дней или недель. Иногда зубу позже требуется лечение канала. Коронка может сколоться.')]),

 RU | dict(file='ru/lp-viniry.html', title='Виниры в Турции: цены на E-max — Akdeniz Dental',
 msg='Здравствуйте, Алиман! Хочу узнать цену виниров E-max. Могу прислать фото улыбки.',
 h1='Виниры E-max в Турции — от 225 € за зуб', price_h='Виниры в Турции: цены', lead='Голливудская улыбка из тонкой керамики: закрывает сколы, пятна и неровности. Обычно готово за 5–7 дней.',
 under='Пришлите фото улыбки. План лечения с ценой бесплатный.', hero=('../images/emax-veneers-before-after-2.webp', 1080, 800), hero_alt='Пациентка до и после установки виниров E-max', hero_cap='Пациентка нашей клиники, виниры E-max',
 price_list=[('10 виниров', '10 × 225 €', '2250 €'), ('8 виниров', '8 × 225 €', '1800 €'), ('6 виниров', '6 × 225 €', '1350 €'), ('Один винир', 'E-max', '225 €')],
 price_note='Цены «от», за сами виниры. Отель, трансфер и перелёт сюда не включены, их посчитаем в вашем плане.',
 inc_h='Почему E-max', inc=['Толщина всего 0,3–0,5 мм', 'Свой зуб остаётся под виниром', 'Без обточки или с минимальной', 'Керамика устойчива к окрашиванию'],
 exc_h='Когда виниры не подходят', exc='Если зуб сильно разрушен или с большой пломбой, врач может предложить циркониевую коронку, 150 € за зуб. Кариес и болезни дёсен лечат до виниров.',
 photo=(LAB + '11.webp', LAB + '11-480.webp', 'Изготовление керамики в лаборатории Akdeniz Dental', 'Виниры делают в нашей собственной лаборатории', 'Форму и оттенок согласуют с вами.'),
 res=EMAX, res_h='Виниры E-max: до и после', res_note='Реальные пациентки клиники. Ваш результат зависит от состояния зубов.',
 steps=[('Напишите в WhatsApp', 'Пришлите фото улыбки. Мы ответим на русском и подскажем, подходят ли вам виниры.'), ('Осмотр в Анталии', 'Врач проверяет зубы и дёсны. Вы выбираете форму и оттенок.'), ('Изготовление', 'Керамику делают в нашей лаборатории, обычно за 5–7 дней.'), ('Примерка и установка', 'Врач проверяет форму, цвет и посадку, затем приклеивает виниры.')],
 doc_h='Наши врачи', docs=[('dr-mustafa-akca', 'Dr. Mustafa Akça', 'Стоматолог-эстетист'), ('dr-ali-burak-bozkurt', 'Dr. Ali Burak Bozkurt', 'Стоматолог-эстетист')],
 revs=[('MargaretAllis', 'Не могу быть довольнее тем, как мне сделали зубы. От начала до конца всё было очень профессионально.'), ('steve evs', 'Сервис и лечение на пять звёзд с самого начала. Вам всё подробно объясняют.')],
 faq=[('Нужно ли обтачивать зубы?', 'Зависит от ваших зубов. Иногда виниры ставят без обточки, иногда нужна минимальная. Врач скажет это до начала лечения.'), ('Виниры или коронки?', 'Винир закрывает только переднюю поверхность, коронка — весь зуб. Для в основном здоровых зубов обычно рассматривают виниры, для разрушенных — коронки.'), ('Какие есть риски?', 'Винир может сколоться или отклеиться, зубы могут быть чувствительными. Если зуб обточили, это необратимо.')],
 end_h='Узнайте цену своей улыбки', end='Одно сообщение и фото. Без обязательств.'),

 RO | dict(file='ro/lp-clinica.html', title='Clinică dentară în Antalya, Turcia — Akdeniz Dental',
 msg='Bună, Sorina! Aș dori un plan de tratament și un preț. Pot trimite o radiografie sau poze.', price_h='Dinți în Turcia: prețuri',
 h1='Clinică dentară în Turcia, la Antalya, cu prețuri clare', lead='Implant de la 300 €, coroană de zirconiu 150 €. Trimiteți o radiografie și primiți planul gratuit.',
 under='Scrieți-ne în română. Planul cu prețul este gratuit.', hero=(G + '22.webp', 700, 700),
 price_list=[('Implant dentar', 'Osstem, fără coroană', 'de la 300 €'), ('Coroană de zirconiu', 'Pe dinte', '150 €'), ('Fațetă E-max', 'Pe dinte', 'de la 225 €'), ('20 de coroane', 'Cu 5 nopți de hotel și transfer', '3.350 €'), ('Dantură completă pe All-on-4', 'O arcadă, cu hotel și transfer', 'de la 3.500 €'), ('Dantură completă pe All-on-6', 'O arcadă, cu hotel și transfer', 'de la 4.000 €')],
 inc_h='De ce la noi', inc=['Consultație, radiografie și plan gratuite', 'Laborator dentar propriu, în Antalya', 'Garanție 5 ani la coroanele de zirconiu', 'Implanturi cu garanție pe viață, la control anual', 'Hotel și transfer incluse în pachete', 'Autorizație de turism medical'],
 exc='Zborurile. Pentru tratamentele individuale, hotelul și transferul nu sunt incluse. La nevoie: extracție 75–100 €, adiție osoasă 250 €.',
 photo=('../images/homepage-1/portfolio/clinic-1b.jpg', '../images/gallery/clinic-1-480.webp', 'Sala de așteptare Akdeniz Dental din Antalya', 'Clinica și laboratorul sunt în Antalya', 'Coroanele și fațetele se fac în laboratorul nostru, iar proba se face cât sunteți aici.'),
 res=gal(43, 1, 18, 33, 10, 5),
 steps=[('Scrieți pe WhatsApp', 'Trimiteți radiografia sau câteva poze și spuneți ce vă deranjează.'), ('Primiți planul și prețul', 'Vedeți ce tratament vi se potrivește, cât costă și câte vizite sunt necesare.'), ('Veniți în Antalya', 'La pachete, vă luăm de la aeroport și hotelul este inclus.'), ('Tratament și control', 'Coroanele durează de obicei 5 nopți. Implanturile au nevoie de două vizite.')],
 doc_h='Medicii noștri', docs=[('dr-mustafa-akca', 'Dr. Mustafa Akça', 'Stomatolog estetician'), ('dr-mehmet-onur-merey', 'Dr. Mehmet Onur Merey', 'Chirurg oro-maxilo-facial')],
 revs=[('MargaretAllis', 'Nu aș putea fi mai mulțumită de cum mi-au făcut dinții. De la început până la sfârșit, totul a fost foarte profesionist.'), ('steve evs', 'Servicii și tratament de cinci stele de la început. Vi se explică totul în detaliu.')],
 faq=[('Câte zile trebuie să stau?', 'Pentru coroane, de obicei 5 nopți, o singură vizită. Pentru implanturi, două vizite: 3 nopți, apoi 4–5 nopți după câteva luni de vindecare.'), ('Se poate schimba prețul după ce ajung?', 'Da, dacă la consultație apare ceva ce nu se vedea pe radiografie. Medicul vă explică modificarea și costul înainte de a începe.'), ('Cum plătesc?', 'În numerar, fără comision, sau cu cardul, cu un comision de 5%. Clinica nu oferă credit în rate.'), ('Ce riscuri există?', 'Orice tratament are riscuri. Dinții pot fi sensibili după șlefuire, iar un implant poate să nu se unească cu osul. Spuneți medicului ce boli aveți și ce medicamente luați.')]),

 RO | dict(file='ro/lp-implant.html', title='Implant dentar în Antalya, Turcia — Akdeniz Dental',
 msg='Bună, Sorina! Aș dori să aflu prețul pentru implanturi. Pot trimite o radiografie.',
 h1='Implant dentar în Turcia de la 300 €', price_h='Implant dentar în Turcia: preț', lead='La clinica din Antalya: implant Osstem cu coroană de zirconiu: 450 €. Toți dinții pe implanturi, de la 3.500 € pe arcadă, cu hotel și transfer.',
 under='Trimiteți o radiografie. Planul cu prețul este gratuit.', hero=('../images/all-on-6-dental-implants-01.webp', 1080, 1080), hero_alt='Dantură nouă All-on-6 la Akdeniz Dental', hero_crop=1, hero_cap='All-on-6 în clinica noastră, după tratament. Fotografia „înainte” este mai jos.',
 price_list=[('Un implant Osstem', 'Fără coroană', 'de la 300 €'), ('Implant cu coroană', 'Osstem și coroană de zirconiu', 'de la 450 €'), ('Implant Straumann', 'Fără coroană', '900 €'), ('O arcadă completă', 'All-on-4 sau All-on-6', '3.500 / 4.000 €'), ('Ambele arcade', 'All-on-4 sau All-on-6', '6.000 / 6.700 €')],
 inc_h='Inclus în pachetul All-on-4 și All-on-6', inc=['Implanturi Osstem și anestezie locală', 'Lucrare provizorie', 'Punte cu 12 coroane de zirconiu pe arcadă', 'Consultație, radiografie și tomografie 3D', 'Hotel cu mic dejun', 'Transfer de la și la aeroport'],
 exc='Zborurile. La un singur implant, hotelul și transferul se plătesc separat, iar consultația, radiografia și anestezia sunt incluse. La nevoie: extracție 75–100 €, adiție osoasă 250 €.',
 res=A6 + gal(6, 12, 10, 44, 33),
 steps=[('Scrieți pe WhatsApp', 'Trimiteți radiografia panoramică și spuneți ce vă deranjează.'), ('Prima vizită, 3 nopți', 'Consultație, radiografie și inserarea implantului.'), ('Acasă, de obicei 3–6 luni', 'Implantul se unește cu osul. La All-on-4 și All-on-6, de regulă 3–4 luni.'), ('A doua vizită, 4–5 nopți', 'Proba și fixarea lucrării finale.')],
 doc_h='Cine face operația', docs=[('dr-mehmet-onur-merey', 'Dr. Mehmet Onur Merey', 'Chirurg oro-maxilo-facial'), ('dr-selen', 'Dr. Selen Elif Merey', 'Chirurg oral')],
 revs=[('Stephen Frank', 'Un proces foarte detaliat de la început până la sfârșit, iar dinții noi sunt excelenți. Oameni prietenoși și un program clar.'), ('Joanne Hathaway', 'Îmi este foarte frică de dentist și mă temeam de această călătorie. Să spun că am fost plăcut surprinsă e prea puțin.')],
 faq=[('Pot plăti în două părți?', 'Da, la pachetele All-on-4 și All-on-6. Pentru o arcadă achitați la prima vizită 2.000 € (All-on-4) sau 2.500 € (All-on-6), iar restul la a doua. Pentru ambele arcade, 60% la prima vizită. La plata cu cardul se adaugă 5%.'), ('Ce garanție primesc?', 'Pe viață pentru implanturi, cu un control anual la clinica din Antalya, și 5 ani pentru puntea de zirconiu.'), ('Mi s-a spus că am os puțin. Se poate?', 'De multe ori, da. Uneori este nevoie de o adiție osoasă, care prelungește tratamentul. Medicul decide după tomografia 3D.'), ('Ce riscuri există?', 'Implantul poate să nu se unească cu osul, iar gingia se poate inflama. Fumatul, diabetul necontrolat și boala gingivală cresc riscul.')]),
]

HEAD = """<script>(function(w,d,s,l,i){w[l]=w[l]||[];w[l].push({'gtm.start':new Date().getTime(),event:'gtm.js'});var f=d.getElementsByTagName(s)[0],j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;j.src='https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);})(window,document,'script','dataLayer','GTM-KP2W6K3');</script>
<script async src="https://www.googletagmanager.com/gtag/js?id=G-5F4T38S98Z"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}gtag('js',new Date());gtag('config','G-5F4T38S98Z');</script>
<script async src="https://www.terapimedya.com/izle/t.js"></script>"""
CSS = """:root{--b:#1860ae;--n:#130947;--l:#eef4fa;--t:#3b4256;--g:#0b7a3b}*{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;font:17px/1.55 Mulish,system-ui,sans-serif;color:var(--t);background:#fff;padding-bottom:84px}img{max-width:100%;height:auto;display:block}h1,h2,h3{color:var(--n);line-height:1.15;margin:0;text-wrap:balance}h1{font-size:clamp(31px,5vw,52px);font-weight:900;letter-spacing:-.02em}h2{font-size:clamp(25px,3.4vw,36px);font-weight:900;letter-spacing:-.01em;margin-bottom:22px}p{margin:0}.w{max-width:1080px;margin:auto;padding:0 20px}section{padding:52px 0}.top{display:flex;align-items:center;padding-top:14px;padding-bottom:14px}.top img{width:158px;height:auto}
.hero{padding:10px 0 48px}.hero .w{display:grid;gap:24px}.hero p.lead{font-size:19px;margin:14px 0 22px}.hero figure{margin:0}.hero figure img{width:100%;border-radius:18px}.hero figure img.crop{aspect-ratio:2.05;object-fit:cover;object-position:bottom}.hero figcaption,.note{font-size:14px;color:#5b6274;margin-top:10px}
.cta{display:flex;align-items:center;justify-content:center;gap:10px;background:var(--g);color:#fff;font-weight:800;font-size:18px;text-decoration:none;border-radius:14px;padding:17px 22px;text-align:center}.cta:hover{background:#096632}.cta:focus-visible,summary:focus-visible,a:focus-visible{outline:3px solid var(--b);outline-offset:3px}.cta svg{flex:none}.under{font-size:15px;margin-top:12px}
.price{background:var(--n);color:#d6dcf0}.price h2{color:#fff}.pt{width:100%;border-collapse:collapse;table-layout:fixed}.pt th{font-weight:700;color:#fff;text-align:left;padding:0 0 14px;vertical-align:bottom;font-size:16px}.pt th small{display:block;font-weight:400;color:#aeb9dc;font-size:14px}.pt td{border-top:1px solid #3a3473;padding:18px 0;color:#fff}.pt tr>:first-child{width:31%}.pt td:first-child{padding-right:10px;line-height:1.3}.pt td+td{font-size:clamp(25px,4vw,38px);font-weight:900;font-variant-numeric:tabular-nums}.price .note{color:#aeb9dc}.price .cta{margin-top:24px;max-width:430px}
.pl{margin:0;padding:0;list-style:none}.pl li{display:flex;justify-content:space-between;align-items:center;gap:14px;border-top:1px solid #3a3473;padding:15px 0;color:#fff;font-weight:700}.pl small{display:block;font-weight:400;color:#aeb9dc;font-size:14.5px}.pl b{font-size:clamp(22px,3.4vw,34px);font-weight:900;white-space:nowrap;font-variant-numeric:tabular-nums}.pl b i{font-style:normal;font-size:.6em;font-weight:700}.lab{display:grid;gap:20px}.lab img{border-radius:18px;width:100%}.lab h2{margin-bottom:10px}.inc ul{list-style:none;padding:0;margin:0;display:grid;gap:12px}.inc li{padding-left:34px;position:relative;color:var(--n);font-weight:600}.inc li:before{content:"";position:absolute;left:4px;top:6px;width:16px;height:8px;border-left:3px solid var(--g);border-bottom:3px solid var(--g);transform:rotate(-45deg)}.exc{margin-top:26px;background:var(--l);border-radius:14px;padding:18px 20px}.exc h3{font-size:18px;margin-bottom:6px}
.res{background:var(--l)}.strip{display:flex;gap:14px;overflow-x:auto;scroll-snap-type:x mandatory;padding:0 20px 10px;max-width:1080px;margin:auto}.strip img{flex:0 0 78%;max-width:330px;height:auto;border-radius:14px;scroll-snap-align:center}
ol{list-style:none;margin:0;padding:0;counter-reset:s;display:grid;gap:22px}ol li{counter-increment:s;display:grid;grid-template-columns:44px 1fr;gap:14px}ol li:before{content:counter(s);width:40px;height:40px;border-radius:50%;background:var(--b);color:#fff;font-weight:900;display:grid;place-items:center}ol h3,.doc h3{font-size:19px;margin-bottom:4px}
.docs{display:grid;grid-template-columns:1fr 1fr;gap:16px}.doc img{width:100%;aspect-ratio:4/5;object-fit:cover;object-position:top;border-radius:14px;background:var(--l);margin-bottom:12px}.doc p{font-size:15px}
.revs{display:grid;gap:18px}blockquote{margin:0;border:1px solid #d5e0ec;border-radius:14px;padding:20px}blockquote p{color:var(--n);font-size:18px}blockquote cite{display:block;font-style:normal;font-weight:700;margin-top:10px;font-size:15px}
a{color:var(--b)}.cta{color:#fff}details{border-top:1px solid #d5e0ec}details:last-of-type{border-bottom:1px solid #d5e0ec}summary{cursor:pointer;font-weight:800;color:var(--n);padding:17px 0;font-size:18px}details p{padding:0 0 18px}
.end{background:var(--b);color:#fff;text-align:center}.end h2{color:#fff;margin-bottom:10px}.end .cta{max-width:430px;margin:22px auto 0}footer{padding:36px 0;font-size:14px}footer .w{display:grid;gap:18px}footer img{width:150px;height:auto;border:1px solid #d5e0ec}
.bar{position:fixed;left:0;right:0;bottom:0;background:#fff;box-shadow:0 -6px 24px rgba(19,9,71,.16);padding:10px 14px calc(10px + env(safe-area-inset-bottom));z-index:9}.bar .cta{padding:14px}
@media(min-width:820px){.lab{grid-template-columns:1.1fr .9fr;align-items:center;gap:48px}body{padding-bottom:0}.bar{display:none}section{padding:76px 0}.hero .w{grid-template-columns:1.05fr .95fr;align-items:center;gap:56px}.hero .cta{display:inline-flex}.inc ul{grid-template-columns:1fr 1fr}.strip img{flex-basis:300px}ol{grid-template-columns:1fr 1fr;gap:32px 48px}.docs{max-width:640px;gap:28px}.revs{grid-template-columns:1fr 1fr}footer .w{grid-template-columns:auto 1fr;align-items:center}.faq .w{max-width:820px}}"""
ICON = '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 11.5a8.4 8.4 0 0 1-12.3 7.4L3 21l2.1-5.5A8.4 8.4 0 1 1 21 11.5Z"/></svg>'

def build(p):
    wa = f"https://api.whatsapp.com/send/?phone=%2B{p['phone']}&amp;text={quote(p['msg'])}"
    cta = lambda t: f'<a class="cta" href="{wa}" rel="noopener">{ICON}{E(t)}</a>'
    o = [f'<!DOCTYPE html>\n<html lang="{p["lang"]}">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width,initial-scale=1">\n<meta name="robots" content="noindex, follow">\n<title>{E(p["title"])}</title>\n<meta name="description" content="{E(p["lead"])}">\n<link rel="icon" href="../images/fevicon.png">\n<link rel="preload" as="image" href="{p["hero"][0]}">\n<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Mulish:wght@400;600;700;800;900&amp;display=swap">\n{HEAD}\n<style>{CSS}</style>\n</head>\n<body>']
    a = o.append
    a('<noscript><iframe src="https://www.googletagmanager.com/ns.html?id=GTM-KP2W6K3" height="0" width="0" style="display:none"></iframe></noscript>')
    a('<header class="w top"><img src="../images/logo.png" width="363" height="91" alt="Akdeniz Dental Clinic"></header>\n<main>')
    a(f'<section class="hero"><div class="w"><div><h1>{E(p["h1"])}</h1><p class="lead">{E(p["lead"])}</p>{cta(p["cta"])}<p class="under">{E(p["under"])}</p></div><figure><img{" class=crop" if p.get("hero_crop") else ""} src="{p["hero"][0]}" width="{p["hero"][1]}" height="{p["hero"][2]}" alt="{E(p["hero_alt"])}"><figcaption>{E(p["hero_cap"])}</figcaption></figure></div></section>')
    if 'price_list' in p:
        fmt = lambda v: E(v).replace('de la ', '<i>de la</i> ').replace(' €', '&nbsp;€')
        table = '<ul class="pl">' + ''.join(f'<li><span>{E(n)}<small>{E(s)}</small></span><b>{fmt(v)}</b></li>' for n, s, v in p['price_list']) + '</ul>'
    else:
        table = '<table class="pt"><thead><tr><th></th>' + ''.join(f'<th scope="col">{E(x)}<small>{y}</small></th>' for x, y in p['price_cols']) + '</tr></thead><tbody>' + ''.join(f'<tr><td>{E(q[0])}</td><td>{q[1]}</td><td>{q[2]}</td></tr>' for q in p['price_rows']) + '</tbody></table>'
    a(f'<section class="price"><div class="w"><h2>{E(p["price_h"])}</h2>{table}<p class="note">{E(p["price_note"])}</p>{cta(p["cta"])}</div></section>')
    a(f'<section class="inc"><div class="w"><h2>{E(p["inc_h"])}</h2><ul>' + ''.join(f'<li>{E(x)}</li>' for x in p['inc']) + f'</ul><div class="exc"><h3>{E(p["exc_h"])}</h3><p>{E(p["exc"])}</p></div></div></section>')
    if 'photo' in p:
        big, small, alt, h, txt = p['photo']
        a(f'<section style="padding-top:0"><div class="w lab"><img loading="lazy" src="{big}" width="1000" height="667" alt="{E(alt)}"><div><h2>{E(h)}</h2><p>{E(txt)}</p></div></div></section>')
    a(f'<section class="res"><div class="w"><h2>{E(p["res_h"])}</h2></div><div class="strip" tabindex="0">' + ''.join(f'<img loading="lazy" src="{s}" width="{iw}" height="{ih}" alt="{E(p["hero_alt"])}">' for s, iw, ih in p['res']) + f'</div><div class="w"><p class="note">{E(p["res_note"])}</p></div></section>')
    a(f'<section><div class="w"><h2>{E(p["step_h"])}</h2><ol>' + ''.join(f'<li><div><h3>{E(x)}</h3><p>{E(y)}</p></div></li>' for x, y in p['steps']) + '</ol></div></section>')
    a(f'<section style="padding-top:0"><div class="w"><h2>{E(p["doc_h"])}</h2><div class="docs">' + ''.join(f'<div class="doc"><img loading="lazy" src="../images/homepage-1/team/{f}-480.webp" width="480" height="600" alt="{E(n)}"><h3>{E(n)}</h3><p>{E(r)}</p></div>' for f, n, r in p['docs']) + '</div></div></section>')
    a(f'<section style="padding-top:0"><div class="w"><h2>{E(p["rev_h"])}</h2><div class="revs">' + ''.join(f'<blockquote><p>{E(t)}</p><cite>{E(n)}</cite></blockquote>' for n, t in p['revs']) + f'</div><p class="note">{E(p["rev_note"])} <a href="{E(p["rev_link"][1])}" target="_blank" rel="noopener">{E(p["rev_link"][0])}</a></p></div></section>')
    a(f'<section class="faq" style="padding-top:0"><div class="w"><h2>{E(p["faq_h"])}</h2>' + ''.join(f'<details><summary>{E(q)}</summary><p>{E(t)}</p></details>' for q, t in p['faq']) + '</div></section>')
    a(f'<section class="end"><div class="w"><h2>{E(p["end_h"])}</h2><p>{E(p["end"])}</p>{cta(p["cta"])}</div></section>\n</main>')
    a(f'<footer><div class="w"><img loading="lazy" src="../images/health-tourism-authorization-2026-small.webp" width="320" height="237" alt="{E(p["cert"])}"><div><b>{E(p["clinic"])}</b><br>{E(p["cert"])}<br>{E(p["addr"])}</div></div></footer>')
    a(f'<div class="bar">{cta(p["cta_short"])}</div>\n</body>\n</html>\n')
    (ROOT / p['file']).write_text('\n'.join(o), 'utf-8')
if __name__ == '__main__':
    for p in PAGES: build(p); print(p['file'])
