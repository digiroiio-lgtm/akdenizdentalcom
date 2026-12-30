#!/usr/bin/env python3
"""Home pages: short factual texts, clean headings, guide cards, real update date (5 languages).

    python3 tools/home_aeo.py <site dir> YYYY-MM-DD

DRAFT, waiting for approval: run it on a copy of site/ for the preview, never on
site/ itself before the owner has approved the texts. The date must be the day the
texts really go live. Texts: seo-content/drafts/home-aeo/texts.py
"""
import html
import json
import pathlib
import re
import runpy
import sys

site, date = pathlib.Path(sys.argv[1]), sys.argv[2]
root = pathlib.Path(__file__).resolve().parent.parent
T = runpy.run_path(root / 'seo-content/drafts/home-aeo/texts.py')['T']
Y, M, D = map(int, date.split('-'))
MONTH = {
    'en': 'January February March April May June July August September October November December',
    'de': 'Januar Februar März April Mai Juni Juli August September Oktober November Dezember',
    'pl': 'stycznia lutego marca kwietnia maja czerwca lipca sierpnia września października listopada grudnia',
    'ro': 'ianuarie februarie martie aprilie mai iunie iulie august septembrie octombrie noiembrie decembrie',
    'ru': 'января февраля марта апреля мая июня июля августа сентября октября ноября декабря'}
CSS = '''<style>
.home-step{margin:10px 0 0;font-size:16px;line-height:1.5;text-align:center}
.home-name{margin:0;font:800 20px/26px Mulish,sans-serif;color:#130947}
.home-rev{font:700 20px/24px Mulish,sans-serif;color:#130947}
.home-upd{margin:18px 0 0;font-size:14px}
.about-section-one .list-group-item{display:flex;align-items:baseline}
.about-section-one p.h3{color:#130947}
#guides{padding-bottom:60px}
.home-guides{display:grid;grid-template-columns:repeat(4,1fr);gap:20px}
.home-guides a{display:block;height:100%;padding:22px;border:1px solid #d9e2ee;border-radius:12px;background:#fff;color:inherit}
.home-guides a:hover,.home-guides a:focus-visible{border-color:#1759b0}
.home-guides h3{font-size:19px;line-height:1.3;margin:0 0 8px}
.home-guides p{margin:0;font-size:16px;line-height:1.5}
@media(max-width:1199px){.home-guides{grid-template-columns:repeat(2,1fr)}}
@media(max-width:575px){.home-guides{grid-template-columns:1fr;gap:12px}.home-guides a{padding:16px 18px}}
</style>
'''


def esc(s):
    s = re.sub(r'(\d) €', '\\1\u00a0€', s)
    # absolute addresses: the live home pages are /de, /pl ... without a final slash
    return re.sub(r'\[([^\]]+)\]\(([^)]+)\)', rf'<a href="{base}\2">\1</a>', html.escape(s, quote=False))


def swap(items, pattern, s, n):
    """Replace group 2 of every match, in order; the count must be exact."""
    it = iter(items)
    s, k = re.subn(pattern, lambda m: m[1] + next(it) + m[3], s, flags=re.S)
    assert k == n, (pattern, k, n)
    return s


def part(s, start, end, f, frm=0):
    a = s.index(start, frm)
    b = s.index(end, a) + len(end)
    return s[:a] + f(s[a:b]) + s[b:]


for l in ('en', 'de', 'pl', 'ro', 'ru'):
    t = T[l]
    base = '/' if l == 'en' else f'/{l}/'
    p = site / ('index.html' if l == 'en' else f'{l}/index.html')
    s = p.read_bytes().decode()
    assert 'home-guides' not in s, 'already applied'
    # hide comments: some hold old copies of the same markup
    keep = []
    s = re.sub(r'<!--.*?-->', lambda m: keep.append(m[0]) or f'<!--@{len(keep) - 1}@-->', s, flags=re.S)
    s = swap([t['h1']], r'(<h1 class="pbmit-subtitle">)(.*?)(</h1>)', s, 1)
    s = re.sub(r'<h4 class="pbmit-subtitle">(.*?)</h4>', r'<p class="h4 pbmit-subtitle">\1</p>', s, flags=re.S)

    s = s.replace('</head>', CSS + '</head>', 1)

    # 1. steps
    i = s.index('simple-process-box')
    a = s.rindex('<div class="pbmit-heading-subheading', 0, i)
    head = swap([esc(t['steps_intro'])], r'(<p>)(.*?)(</p>)', s[a:i], 1)
    s = s[:a] + head + s[i:]

    def steps(b):
        it = iter(t['steps'])
        b, k = re.subn(r'<h2 class="vc_custom_heading">(.*?)</h2>(\s*</div>)',
                       lambda m: f'<h3 class="vc_custom_heading home-name">{m[1].strip()}</h3>{m[2]}\n<p class="home-step">{esc(next(it))}</p>', b, flags=re.S)
        assert k == 4, k
        return b
    s = part(s, 'simple-process-box', '</section>', steps)

    # 2. reviewer names are not section headings
    i = s.index('class="about-section-one"')
    b, k = re.subn(r'<h3 class="pbmit-service-title">(.*?)</h3>', r'<p class="pbmit-service-title home-rev">\1</p>', s[:i], flags=re.S)
    assert k == 8, k
    s = b + s[i:]

    # 3. about
    def about(b):
        b = swap([esc(t['about'])], r'(<div class="pbmit-heading-content">\s*<p>)(.*?)(</p>)', b, 1)
        b = swap([f' <span>{esc(x)}</span>' for x in t['facts']], r'(<i class="fa fa-check"></i>)(.*?)(\s*</li>)', b, 6)
        if 'facts_title' in t:
            b, k = re.subn(r'<h3>.*?</h3>', f'<p class="h3">{t["facts_title"]}</p>', b, flags=re.S)
            assert k == 1
        m = MONTH[l].split()[M - 1]
        d = {'de': f'{D}. {m} {Y}', 'pl': f'{D} {m} {Y} r.', 'ru': f'{D} {m} {Y} года'}.get(l, f'{D} {m} {Y}')
        upd = t['updated'].format(d=f'<time datetime="{date}">{d}</time>')
        j = b.rindex('</ul>')
        j = b.index('</div>', b.index('</div>', j) + 6) + 6
        return b[:j] + f'\n<p class="home-upd">{upd} · {esc(t["policy"])}</p>' + b[j:]
    s = part(s, 'class="about-section-one"', '</section>', about)

    # 4. treatment cards
    def cards(b):
        b = swap([esc(t['serv_intro'])], r'(<div class="pbmit-heading-content">\s*<p>)(.*?)(</p>)', b, 1)
        return swap([esc(x) for x in t['cards']], r'(<div class="pbmit-service-content">\s*<p>)(.*?)(</p>)', b, 6)
    s = part(s, 'class="section-lgt service-section-one"', '</section>', cards, s.index('class="about-section-one"'))

    # 5. guide cards above the questions
    cells = ''.join(f'<a href="{base}{u}"><h3>{esc(h)}</h3><p>{esc(x)}</p></a>' for u, h, x in t['guides'])
    for u, *_ in t['guides']:
        assert (p.parent / f'{u}.html').exists(), u
    sec = (f'<section class="section-lgt" id="guides"><div class="container"><div class="pbmit-heading-subheading text-center">'
           f'<h2 class="pbmit-title">{t["g_title"]}</h2><div class="pbmit-heading-content"><p>{t["g_intro"]}</p></div></div>'
           f'<div class="home-guides">{cells}</div></div></section>\n\t\t')
    i = s.index('<section class="section-lgt ad-faq"')
    s = s[:i] + sec + s[i:]

    # 6. answers: visible text and FAQ data stay identical
    s = swap([esc(x) for x in t['faq']], r'(<div class="accordion-body">)(.*?)(</div>)', s, 5)
    n = [0, 0]

    def ld(m):
        d = json.loads(m[2])
        if d.get('@type') == 'FAQPage':
            for q, a in zip(d['mainEntity'], t['faq'], strict=True):
                q['acceptedAnswer']['text'] = re.sub(r'(\d) €', '\\1\u00a0€', a)
            n[0] += 1
        else:
            for x in [d] + d.get('@graph', []):
                if x.get('@type') == 'WebPage' and 'isPartOf' in x:
                    x['dateModified'] = date
                    n[1] += 1
                    break
            else:
                return m[0]
        return m[1] + '\n' + json.dumps(d, ensure_ascii=False, indent=1) + '\n' + m[3]
    s = re.sub(r'(<script type="application/ld\+json">)(.*?)(</script>)', ld, s, flags=re.S)
    assert n == [1, 1], (l, n)
    s = re.sub(r'<!--@(\d+)@-->', lambda m: keep[int(m[1])], s)
    p.write_bytes(s.encode())
    print('ok', p)
