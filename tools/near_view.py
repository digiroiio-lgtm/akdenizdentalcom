#!/usr/bin/env python3
"""Page speed, step 3: reviews (Elfsight) and form check (reCAPTCHA) only where used.

    python3 tools/near_view.py site

Pages without a reviews box or a protected form lose the unused scripts.
Pages with one get js/near-view.js, which loads them when the visitor comes near.
Safe to rerun.
"""
import glob
import os
import re
import sys

SITE = sys.argv[1] if len(sys.argv) > 1 else 'site'
RECAPTCHA = r'<script src="https://www\.google\.com/recaptcha/api\.js" async defer></script>'
ELFSIGHT = (r'<script src="https://static\.elfsight\.com/platform/platform\.js" '
            r'data-use-service-core defer></script>')

counts = {'removed only': 0, 'loads when near': 0}
for path in glob.glob(f'{SITE}/**/*.html', recursive=True):
    with open(path, encoding='utf8', newline='') as fh:
        old = text = fh.read()
    live = re.sub(r'<!--.*?-->', '', text, flags=re.S)
    needed = 'class="g-recaptcha' in live or 'class="elfsight-app-' in live
    if needed and 'js/near-view.js' not in text:
        up = '../' * os.path.relpath(path, SITE).count('/')
        text = re.sub(f'{RECAPTCHA}|{ELFSIGHT}',
                      f'<script src="{up}js/near-view.js" defer></script>', text, count=1)
    for tag in (RECAPTCHA, ELFSIGHT):
        text = re.sub(r'(?m)^[ \t]*' + tag + r'[ \t]*\r?\n', '', text)
        text = re.sub(tag, '', text)
    text = text.replace(' data-elfsight-app-lazy', '')
    assert not needed or 'js/near-view.js' in text, path
    if text != old:
        with open(path, 'w', encoding='utf8', newline='') as fh:
            fh.write(text)
        counts['loads when near' if needed else 'removed only'] += 1
print(counts)
