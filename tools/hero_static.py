#!/usr/bin/env python3
"""Page speed, step 2: the home page hero without Revolution Slider.

    python3 tools/hero_static.py site

The hero is one still picture with text. This writes it as plain HTML and CSS
at the same positions, so rs6.css, rbtools and rs6 (about 580 KB) are not loaded.
Text, links, classes and the picture stay the same; the opening animation goes.
Phones get the same picture cut to the part that is visible there.
Safe to rerun. Only the five home pages change.
"""
import re
import sys

from PIL import Image

SITE = sys.argv[1] if len(sys.argv) > 1 else 'site'

CSS = (
    '<style>#rev_slider_1_1_wrapper{position:relative;overflow:hidden;width:100%;'
    'aspect-ratio:480/360;max-height:550px}'
    '#rev_slider_1_1_wrapper .hero-img{position:absolute;inset:0;width:100%;height:100%;'
    'max-width:none;object-fit:cover;object-position:left center}'
    '#rev_slider_1_1_wrapper .slider-unified-content-layer{position:absolute;z-index:7;'
    'left:3.75%;top:8.334%}'
    '#rev_slider_1_1_wrapper .slider-content-flow{width:min-content!important}'
    '#rev_slider_1_1_wrapper .slider-title-italic{letter-spacing:normal}'
    '#rev_slider_1_1_wrapper .slider-btn-primary{-webkit-font-smoothing:antialiased}'
    '@media(min-width:480px){#rev_slider_1_1_wrapper{aspect-ratio:778/420}'
    '#rev_slider_1_1_wrapper .slider-unified-content-layer{left:3.856%;top:15.476%}}'
    '@media(min-width:768px){#rev_slider_1_1_wrapper{aspect-ratio:1230/550}'
    '#rev_slider_1_1_wrapper .slider-unified-content-layer{left:3.252%;top:18.182%}}'
    '@media(min-width:1240px){#rev_slider_1_1_wrapper .slider-unified-content-layer'
    '{left:calc(50% - 570px);top:110px}}</style>'
)


def phone_picture():
    src = Image.open(f'{SITE}/revolution/images/slider1-01.jpg').convert('RGB')
    width = round(src.height * 480 / 360) + 8
    part = src.crop((0, 0, width, src.height))
    part.thumbnail((1000, 1000), Image.LANCZOS)
    part.save(f'{SITE}/revolution/images/slider1-01-mobile.webp', quality=80, method=6)


def convert(rel):
    path = f'{SITE}/{rel}'
    with open(path, encoding='utf8', newline='') as fh:
        text = fh.read()
    if '<rs-module-wrap' not in text:
        return False
    up = '' if rel == 'index.html' else '../'
    start = text.index('<!-- START Slider 01')
    end_mark = '<!-- END REVOLUTION SLIDER -->'
    end = text.index(end_mark)
    block = text[start:end]
    flow = re.search(r'<div class="slider-content-flow">.*?</div>(?=\s*</rs-layer>)', block, re.S)[0]
    img = re.search(r'<img\b[^>]*>', block, re.S)[0]
    alt = re.search(r'alt="[^"]*"', img)[0]
    title = re.search(r'title="[^"]*"', img)[0]
    fade = re.search(r'<style id="hero-readable">.*?</style>', block, re.S)
    fade = fade[0].replace('rs-slide::before', '#rev_slider_1_1_wrapper::before') if fade else ''
    new = f'''<!-- START hero -->
				{CSS}{fade}
				<div id="rev_slider_1_1_wrapper">
					<picture>
						<source media="(max-width: 479px)" srcset="{up}revolution/images/slider1-01-mobile.webp" width="1000" height="744">
						<img class="hero-img" width="1900" height="850" src="{up}revolution/images/slider1-01.webp" {alt} {title} fetchpriority="high">
					</picture>
					<div class="slider-unified-content-layer">
					{flow}
					</div>
				</div>
				<!-- END hero -->'''
    text = text[:start] + new + text[end + len(end_mark):]
    for tag in (r'<link rel="stylesheet" type="text/css" href="[^"]*revolution/rs6\.css">',
                r'<link rel="preload" as="image" href="[^"]*slider1-01\.webp"[^>]*>',
                r'<script src="[^"]*revolution/(?:rslider|rbtools\.min|rs6\.min)\.js"></script>'):
        text, n = re.subn(r'(?m)^[ \t]*' + tag + r'[ \t]*\r?\n', '', text)
        assert n, (rel, tag)
    assert 'rs-module' not in text and 'rs6' not in text, rel
    with open(path, 'w', encoding='utf8', newline='') as fh:
        fh.write(text)
    return True


if __name__ == '__main__':
    phone_picture()
    for lang in ('', 'pl/', 'de/', 'ro/', 'ru/'):
        print(f'{lang}index.html', 'changed' if convert(f'{lang}index.html') else 'already done')
