"""Sprint 1 (January 2027): apply the approved texts and the price box of the English "All-on-4 abroad" page.
Usage: python3 tools/sprint1_apply.py ROOT      (a copy first; `site` only after approval). Safe to run twice.
Then: build_llms.py site, sitemap dates of the 9 pages, and the box topic below goes into seo-content/treatment_cta.json.
"""
import json, pathlib, subprocess, sys
HERE = pathlib.Path(__file__).resolve().parent.parent; sys.path.insert(0, str(HERE / "tools")); root = pathlib.Path(sys.argv[1])
subprocess.run([sys.executable, str(HERE / "tools/text_swap.py"), str(root), str(HERE / "seo-content/sprint1_2027-01.json")], check=True)
sys.dont_write_bytecode = True
import treatment_cta as c
TOPIC = ["EN-ABR", "All-on-4 package price", "All-on-4", [["One jaw", "from €3,500"], ["Both jaws", "€6,000"]], "pack"]
f = root / "all-on-4-dental-implants-abroad.html"
f.write_bytes(c.apply(f.read_bytes().decode("utf-8"), "en", c.box(c.CFG["en"], TOPIC)).encode("utf-8"))
print("price box: all-on-4-dental-implants-abroad")
