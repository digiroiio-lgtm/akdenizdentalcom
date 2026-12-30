"""Remove a repeated hreflang <link> (same language, same address) from pages. Safe to re-run."""
import glob, re, sys

files = tags = 0
for f in sorted(glob.glob('site/**/*.html', recursive=True)):
    t = open(f, encoding='utf8', newline='').read()
    # hide comments (same length) so commented-out tags are ignored
    live = re.sub(r'<!--.*?-->', lambda m: ' ' * len(m[0]), t, flags=re.S)
    seen, cut = {}, []
    for m in re.finditer(r'[ \t]*<link\b[^>]*\bhreflang="([^"]+)"[^>]*>[ \t]*(\r?\n)?', live):
        lang = m[1]
        href = re.search(r'href="(https?:[^"]+)"', m[0])[1]
        if lang not in seen:
            seen[lang] = href
        elif seen[lang] == href:
            cut.append(m.span())
        else:
            sys.exit(f'{f}: {lang} points to two addresses: {seen[lang]} / {href}')
    if cut:
        for a, b in reversed(cut):
            t = t[:a] + t[b:]
        open(f, 'w', encoding='utf8', newline='').write(t)
        files += 1
        tags += len(cut)
print(files, 'pages,', tags, 'repeated tags removed')
