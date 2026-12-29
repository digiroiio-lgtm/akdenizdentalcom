"""Show the floating WhatsApp icon when the page is ready, not after every third-party script.
JivoChat stays untouched. Safe to run again: a fixed page is left as it is."""
import pathlib, re
PAT = re.compile(r'window\.onload = function \(\) \{(\s*var whatsapp_se_btn_phone.*?)\n([ \t]*)\}(\s*</script>)', re.S)
n = 0
for p in pathlib.Path(__file__).resolve().parent.parent.joinpath('site').rglob('*.html'):
    raw = p.read_bytes().decode('utf-8', 'surrogateescape')
    new, k = PAT.subn(lambda m: f"document.addEventListener('DOMContentLoaded', function () {{{m[1]}\n{m[2]}}});{m[3]}", raw)
    if k:
        p.write_bytes(new.encode('utf-8', 'surrogateescape')); n += 1
print(n, 'pages changed')
