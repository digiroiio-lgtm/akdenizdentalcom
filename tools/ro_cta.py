"""Adds WhatsApp / contact CTAs, price lines and internal links to the Romanian pages.

Idempotent: earlier blocks (between ro-cta markers) are removed before new ones are added.
Buttons link to api.whatsapp.com because the GTM conversion trigger looks for that text.
Usage: python3 tools/ro_cta.py
"""
import re
from html import escape
from pathlib import Path
from urllib.parse import quote_plus

RO = Path(__file__).resolve().parent.parent / 'site' / 'ro'
CSS = '<link rel="stylesheet" href="../css/ro-cta.css">'
PRICE = ('/ro/pret-implant-dentar-turcia', 'Vedeți toate prețurile')
CONTACT = ('/ro/contact-us', 'Completați formularul')
FREE = 'Consultația, radiografia panoramică și tomografia 3D sunt gratuite la clinică.'
PACK = 'Pachetul include hotel cu mic dejun și transfer de la și la aeroport. Zborul nu este inclus.'

# slug: (title, WhatsApp subject, [(label, price)], note, second button)
PAGES = {
    'dental-implants': ('Prețul unui implant dentar la Akdeniz Dental', 'un implant dentar',
        [('Implant Osstem', 'de la 300 €'), ('Coroană pe implant', '150 €')], FREE, PRICE),
    'pret-implant-dentar-turcia': ('Aflați prețul exact pentru cazul dumneavoastră', 'prețul unui implant dentar',
        [('Implant', 'de la 300 €'), ('All-on-4, pe arcadă', 'de la 3.500 €'), ('All-on-6, pe arcadă', 'de la 4.000 €')], FREE, CONTACT),
    'all-on-4': ('Prețul All-on-4 la Akdeniz Dental', 'All-on-4',
        [('O arcadă', 'de la 3.500 €'), ('Ambele arcade', '6.000 €')], PACK, PRICE),
    'all-on-6': ('Prețul All-on-6 la Akdeniz Dental', 'All-on-6',
        [('O arcadă', 'de la 4.000 €'), ('Ambele arcade', '6.700 €')], PACK, PRICE),
    'full-mouth-dental-implants': ('Cereți un plan pentru toată dantura', 'implanturi pentru toată dantura',
        [('O arcadă', 'de la 3.500 €'), ('Ambele arcade', 'de la 6.000 €')], PACK, CONTACT),
    'full-mouth-rehabilitation': ('Cereți un plan de reabilitare orală', 'reabilitare orală completă',
        [('20 de coroane din zirconiu', '3.350 €')], FREE, CONTACT),
    'zirconium-crowns': ('Prețul coroanelor de zirconiu', 'coroane de zirconiu',
        [('Coroană de zirconiu, pe dinte', 'de la 150 €')], FREE, CONTACT),
    'e-max': ('Prețul fațetelor E-Max', 'fațete E-Max',
        [('Fațetă E-Max, pe dinte', 'de la 225 €')], FREE, CONTACT),
    'hollywood-smile': ('Cât ar costa un zâmbet nou?', 'un zâmbet hollywoodian',
        [('Coroană de zirconiu', 'de la 150 €'), ('Fațetă E-Max', 'de la 225 €')], FREE, CONTACT),
    'dental-bridges': ('Cereți prețul pentru o punte dentară', 'o punte dentară',
        [('Coroană de zirconiu', '150 €')], FREE, CONTACT),
    'bone-graft-sinus-lift': ('Aflați dacă aveți nevoie de adiție osoasă', 'adiție osoasă sau sinus lift',
        [('Adiție osoasă', '250 €'), ('Sinus lift', '300 €')], FREE, PRICE),
    'sedation-dentistry': ('Întrebați despre sedare', 'tratament cu sedare', [('Sedare', '400 €')], FREE, CONTACT),
}


def wa(subject=None):
    text = 'Bună, Sorina! ' + (f'Aș dori informații și un preț pentru {subject}.' if subject
                              else 'Aș dori un plan de tratament și un preț.')
    return ('https://api.whatsapp.com/send/?phone=%2B905412483530&text=' + quote_plus(text)
            + '&type=phone_number&app_absent=0').replace('&', '&amp;')


def buttons(subject, second):
    return (f'<p class="ro-cta-b"><a class="ro-cta-wa" href="{wa(subject)}" target="_blank" rel="noopener">'
            f'Trimiteți radiografia pe WhatsApp</a><a class="ro-cta-l" href="{second[0]}">{second[1]}</a></p>')


def box(title, subject, prices, note, second):
    items = ''.join(f'<li>{escape(l)}: <b>{p}</b></li>' for l, p in prices)
    items = f'<ul class="ro-cta-p">{items}</ul>' if items else ''
    return (f'<!-- ro-cta:start --><div class="ro-cta"><p class="ro-cta-t">{escape(title)}</p>{items}'
            f'<p class="ro-cta-n">{escape(note)}</p>{buttons(subject, second)}</div><!-- ro-cta:end -->')


def home():
    cards = [('Implant dentar', 'de la 300 €', PRICE[0]), ('Coroană de zirconiu', 'de la 150 €', '/ro/zirconium-crowns'),
             ('Fațetă E-Max', 'de la 225 €', '/ro/e-max'), ('All-on-4, pe arcadă', 'de la 3.500 €', '/ro/all-on-4'),
             ('All-on-6, pe arcadă', 'de la 4.000 €', '/ro/all-on-6')]
    links = ''.join(f'<a href="{u}"><span>{n}</span><strong>{p}</strong></a>' for n, p, u in cards)
    return ('<!-- ro-cta:start --><section class="section-lgt"><div class="container"><div class="ro-cta">'
            '<p class="ro-cta-t">Prețuri orientative la clinica din Antalya</p>'
            f'<div class="ro-prices">{links}</div><p class="ro-cta-n">{FREE} Prețul exact îl primiți în scris, după ce medicul '
            f'vede radiografia.</p>{buttons(None, PRICE)}</div></div></section><!-- ro-cta:end -->\n')


def once(text, old, new, where):
    assert text.count(old) >= 1, f'{where}: insertion point not found'
    return text.replace(old, new, 1)


changed = []
for path in sorted(RO.glob('*.html')):
    raw = path.read_bytes().decode('utf8')
    t = re.sub(r'<!-- ro-cta:start -->.*?<!-- ro-cta:end -->\n?', '', raw, flags=re.S).replace(CSS + '\n', '')
    slug = path.stem
    faq = '<section class="section-lgt ad-faq" id="faq">'
    if slug in PAGES:
        b = box(*PAGES[slug])
        body = t.index('pbmit-service-contant')
        cut = t.index('</p>', body) + 4
        t = t[:cut] + b + '\n' + t[cut:]
        end = '<!-- ro-cta:start --><div class="container">' + b.replace('<!-- ro-cta:start -->', '').replace('<!-- ro-cta:end -->', '') + '</div><!-- ro-cta:end -->\n'
        t = once(t, faq, end + faq, slug)
    elif slug == 'index':
        steps = '<section class="section-lg overflow-hidden">'
        t = once(t, steps, home() + steps, slug)
    elif re.search(r'pbmit-breadcrumb-inner.{0,900}?href="(/ro/)?blog"', t, re.S) and faq in t:
        b = box('Aveți o întrebare despre dinții dumneavoastră?', None, [], FREE, PRICE)
        t = once(t, faq, b.replace('<div class="ro-cta">', '<div class="container"><div class="ro-cta">').replace('</div><!-- ro-cta:end -->', '</div></div><!-- ro-cta:end -->') + '\n' + faq, slug)
    else:
        continue
    t = once(t, '</head>', CSS + '\n</head>', slug)
    if slug == 'dental-implants':
        t = t.replace('>Implanturi dentale Turcia, Implanturi de dinți Turcia</h1>', '>Implanturi dentare în Turcia</h1>')
        if PRICE[0] not in t[:t.index('pbmit-service-contant')]:
            t = t.replace('<li><a href="/ro/all-on-4"> All on 4 </a></li>',
                          f'<li><a href="{PRICE[0]}"> Prețuri implant dentar </a></li>\n\t\t\t\t\t\t\t\t\t\t<li><a href="/ro/all-on-4"> All on 4 </a></li>', 1)
    if t != raw:
        path.write_bytes(t.encode('utf8'))
        changed.append(slug)
print(len(changed), changed)
