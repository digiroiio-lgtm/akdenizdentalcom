"""Point the header language switcher to the SAME page in the other language (fallback: that language's homepage)
and align <meta name="content-language"> with the page language. Idempotent.
Usage: python3 tools/lang_switch.py site
"""
import re, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from page_lang import HIDDEN, folder_lang, slug_of, content_lang
ROOT = pathlib.Path(sys.argv[1])
LANGS = ["en", "de", "pl", "ro", "ru"]
FLAG = {"uk": "en", "de": "de", "pl": "pl", "ro": "ro", "ru": "ru"}

def split(rel): return rel.split("/", 1) if rel.split("/")[0] in LANGS[1:] else ("en", rel)
pages = {str(p.relative_to(ROOT))[:-5] for p in ROOT.rglob("*.html")}

# (content language, slug) -> page; honours page_lang overrides (e.g. German content in a /pl/ URL)
serving = {(content_lang(r), slug_of(r)): r for r in pages if r not in HIDDEN}
def href_for(cur_rel, target_lang, slug):
    up = "" if folder_lang(cur_rel) == "en" else "../"
    tgt = serving.get((target_lang, slug))
    if tgt and not tgt.endswith("index"): return up + tgt
    if target_lang == "en": return up or "./"
    return f"/{target_lang}"  # language homepage (absolute, as tools/fix_lang_home.py sets it)

sw = cl = 0
for rel in sorted(pages):
    slug = slug_of(rel); lang = content_lang(rel); f = ROOT / (rel + ".html"); t = f.read_text("utf-8"); o = t
    def fix_menu(m):
        def fix_a(a):
            flag = re.search(r"flag-(uk|de|pl|ro|ru)\.png", a.group(0))
            if not flag: return a.group(0)
            h = href_for(rel, FLAG[flag.group(1)], slug) or "./"
            return re.sub(r'href="[^"]*"', f'href="{h}"', a.group(0), count=1)
        return re.sub(r'<a [^>]*class="dropdown-item"[^>]*>.*?</a>', fix_a, m.group(0), flags=re.S)
    t = re.sub(r'<div class="dropdown-menu[^"]*">.*?</div>', fix_menu, t, flags=re.S)
    if t != o: sw += 1
    t2 = re.sub(r'(<meta name="content-language" content=")[^"]*(")', rf"\g<1>{lang}\2", t)
    if t2 != t: cl += 1
    if t2 != o: f.write_text(t2, "utf-8")
print("switcher updated", sw, "content-language fixed", cl)
