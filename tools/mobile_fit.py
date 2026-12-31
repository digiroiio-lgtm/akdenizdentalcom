"""Stop pages from sliding sideways on phones (max 480px). Adds one <style id="ad-mobile-fit"> block to <head>;
text, title, H1 wording and the desktop view stay the same.
Page list: seo-content/mobile_fit.json (title_vw = page title size as % of screen width, table, img, headings, small = extra rule for 320px phones).
Usage: python3 tools/mobile_fit.py FOLDER [--only page,page]   e.g. a copy first; `site` only after approval.
"""
import json, pathlib, re, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
CFG = json.load(open(ROOT / "seo-content/mobile_fit.json", encoding="utf-8"))

def css(c, old=""):
    r = ""
    if "title_vw" in c:
        r += ".pbmit-tbar-title{font-size:min(50px,%svw)!important;line-height:1.1!important;overflow-wrap:break-word}" % c["title_vw"]
    if c.get("headings"): r += ".page-content h2,.page-content h3,.page-content h4,section h2,section h3,section h4{overflow-wrap:break-word;hyphens:auto}"
    if c.get("table"): r += ".page-content table,section table{display:block;max-width:100%;overflow-x:auto}"
    if c.get("img"): r += ".page-content img,section img{max-width:100%;height:auto}"
    if c.get("small"): r += "@media(max-width:359px){h2,h3,h4,.pbmit-title{font-size:22px!important;overflow-wrap:anywhere}}"
    return r

def main(folder, only):
    n = 0
    for page, c in CFG.items():
        if only and page not in only: continue
        f = pathlib.Path(folder) / f"{page}.html"; s = f.read_bytes().decode()
        m = re.search(r'<style id="ad-mobile-fit">@media\(max-width:480px\)\{(.*?)\}</style>', s, re.S)
        if m:
            body = re.sub(r"\.pbmit-tbar-title\{[^}]*\}", "", m[1]) if "title_vw" in c else m[1]
            new = css(c)
            body = m[1] if new in m[1] else body + new
            s = s[:m.start(1)] + body + s[m.end(1):]
        else:
            i = s.index("</head>"); s = s[:i] + '<style id="ad-mobile-fit">@media(max-width:480px){' + css(c) + "}</style>\n" + s[i:]
        f.write_bytes(s.encode()); n += 1
    print("pages:", n)

if __name__ == "__main__":
    a = sys.argv[1:]
    main(a[0], set(a[a.index("--only") + 1].split(",")) if "--only" in a else None)
