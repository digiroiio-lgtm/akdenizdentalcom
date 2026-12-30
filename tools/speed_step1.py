#!/usr/bin/env python3
"""Page speed, step 1: fonts from our own site, unused scripts out.

    python3 tools/speed_step1.py site

- Mulish, Roboto, Bodoni Moda and Playfair Display are served from fonts/google/
  (the same woff2 files Google sends) instead of chained @import requests.
- The two old jQuery 1.11.1 copies and the dead Cloudflare beacon are removed.
- The five home pages preload the hero image and load the reviews box lazily.

Safe to rerun. Pages that load their own fonts (ro/lp-*, ru/lp-*) are skipped.
"""
import glob
import os
import re
import sys
import urllib.request

SITE = sys.argv[1] if len(sys.argv) > 1 else 'site'
VERSION = '20261230'
UA = ('Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 '
      '(KHTML, like Gecko) Chrome/140.0 Safari/537.36')
SKIP_SUBSETS = {'vietnamese', 'greek', 'greek-ext'}
HOMES = ['index.html'] + [f'{lang}/index.html' for lang in ('pl', 'de', 'ro', 'ru')]


def read(path):
    with open(path, encoding='utf8', newline='') as fh:
        return fh.read()


def write(path, text):
    with open(path, 'w', encoding='utf8', newline='') as fh:
        fh.write(text)


def get(url):
    req = urllib.request.Request(url, headers={'User-Agent': UA})
    return urllib.request.urlopen(req, timeout=30).read()


def save_font(url, name):
    path = f'{SITE}/fonts/google/{name}.woff2'
    os.makedirs(os.path.dirname(path), exist_ok=True)
    if not os.path.exists(path):
        data = get(url)
        assert data[:4] == b'wOF2', url
        with open(path, 'wb') as fh:
            fh.write(data)
    return f'../fonts/google/{name}.woff2'


def local_faces(css_url):
    """Google's @font-face rules, one per file: the files are variable fonts."""
    faces = {}
    blocks = re.findall(r'/\* (\S+) \*/\s*@font-face \{(.*?)\}', get(css_url).decode(), re.S)
    for subset, body in blocks:
        if subset in SKIP_SUBSETS:
            continue
        prop = dict(re.findall(r'([\w-]+): ([^;]+);', body))
        url = re.search(r'url\(([^)]+)\)', prop['src'])[1]
        faces.setdefault(url, (subset, prop, []))[2].extend(map(int, prop['font-weight'].split()))
    out = []
    for url, (subset, prop, weights) in faces.items():
        family = prop['font-family'].strip("'")
        name = f"{family.lower().replace(' ', '-')}-{prop['font-style']}-{subset}"
        out.append(
            f"@font-face{{font-family:'{family}';font-style:{prop['font-style']};"
            f"font-weight:{min(weights)} {max(weights)};font-display:swap;"
            f"src:url({save_font(url, name)}) format('woff2');"
            f"unicode-range:{prop['unicode-range'].replace(', ', ',')}}}")
    assert out, css_url
    return '\n'.join(out)


def fix_css(path):
    text = read(path)
    text = re.sub(r"@import url\('(https://fonts\.googleapis\.com/[^'\"]+)[^']*'\);",
                  lambda m: local_faces(m[1]), text)
    text = re.sub(r"@import url\('slider-typography\.css'\);\r?\n", '', text)
    # the two Cyrillic files the slider names directly
    for style in ('normal', 'italic'):
        text = re.sub(r"(font-style: %s;[^}]*?url\(')(https://fonts\.gstatic\.com/[^']+)" % style,
                      lambda m: m[1] + save_font(m[2], f'bodoni-moda-cyrillic-{style}'), text)
    assert 'fonts.g' not in text, path
    write(path, text)


def drop(text, pattern):
    """Remove a tag, with its line when nothing else is on it."""
    text = re.sub(r'(?m)^[ \t]*(?:%s)[ \t]*\r?\n' % pattern, '', text)
    return re.sub(pattern, '', text)


def fix_page(path):
    rel = os.path.relpath(path, SITE)
    old = text = read(path)
    text = drop(text, r'<script src="(?:https:)?//ajax\.googleapis\.com/ajax/libs/jquery/1\.11\.1/'
                      r'jquery(?:\.min)?\.js"></script>')
    text = drop(text, r'<script[^>]*static\.cloudflareinsights\.com[^>]*></script>')
    text = re.sub(r'css/base\.css(\?v=\d+)?"', f'css/base.css?v={VERSION}"', text)
    if rel in HOMES:
        up = '' if rel == 'index.html' else '../'
        text = drop(text, r'<!-- Bodoni Moda Google Fonts [^>]*-->')
        text = drop(text, r'<link rel="preconnect" href="https://fonts\.g[^>]*>')
        text = drop(text, r'<link rel="stylesheet"\s+href="https://fonts\.googleapis\.com[^>]*>')
        text = re.sub(r'css/slider-typography\.css(\?v=\d+)?"',
                      f'css/slider-typography.css?v={VERSION}"', text)
        base = re.search(r'([ \t]*)<link[^>]*css/base\.css[^>]*>', text)
        if 'slider-typography.css' not in text:
            text = (text[:base.start()] + f'{base[1]}<link rel="stylesheet" '
                    f'href="{up}css/slider-typography.css?v={VERSION}">\n' + text[base.start():])
        hero = (f'<link rel="preload" as="image" href="{up}revolution/images/slider1-01.webp" '
                'fetchpriority="high">')
        text = re.sub(r'<link rel="preload" as="image" href="images/gallery/before-after1\.webp"[^>]*>',
                      hero, text)
        if hero not in text:
            first = re.search(r'([ \t]*)<link[^>]*rel="stylesheet"', text)
            text = text[:first.start()] + first[1] + hero + '\n' + text[first.start():]
        text = re.sub(r'(<div class="elfsight-app-[\w-]+")>', r'\1 data-elfsight-app-lazy>', text)
    if text != old:
        write(path, text)
    return text != old


if __name__ == '__main__':
    fix_css(f'{SITE}/css/base.css')
    fix_css(f'{SITE}/css/slider-typography.css')
    pages = glob.glob(f'{SITE}/**/*.html', recursive=True)
    print('changed pages:', sum(fix_page(p) for p in pages), 'of', len(pages))
