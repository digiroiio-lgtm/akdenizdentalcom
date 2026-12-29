"""Run after publishing. Pass previous Git SHA or --initial for migration."""
import json, sys, subprocess, time
from pathlib import Path
from urllib.request import Request, urlopen
from xml.etree import ElementTree as ET

host = 'akdenizdental.com'
root = 'https://' + host + '/'
key = '8bb098f01bba6a0d4276f3ecd624f718'
previous = sys.argv[1]
initial = previous == '--initial' or subprocess.run(
    ['git','cat-file','-e',previous+':site/'+key+'.txt'], stderr=subprocess.DEVNULL
).returncode != 0
changed = set() if initial else set(subprocess.check_output(
    ['git','diff','--name-only',previous,'HEAD','--','site'], text=True).splitlines())
urls = set()
for lang in ('en','pl','ro','de','ru'):
    for item in ET.parse('site/sitemap-'+lang+'.xml').getroot():
        url = item.findtext('{*}loc')
        if not url.startswith(root):
            raise ValueError(url)
        path = url[len(root):].rstrip('/')
        if initial:
            if item.findtext('{*}lastmod','') >= '2026-12-28':
                urls.add(url)
        elif {'site/'+path+'.html','site/'+(path+'/' if path else '')+'index.html'} & changed:
            urls.add(url)
if not urls:
    sys.exit(0)
print('Changed pages:',len(urls))
if '--dry-run' in sys.argv:
    sys.exit(0)

def live(name):
    with urlopen(root+name,timeout=12) as response:
        return response.read().strip() == Path('site',name).read_bytes().strip()

for attempt in range(20):
    try:
        if live(key+'.txt') and all(live(p.name) for p in Path('site').glob('sitemap-*.xml')):
            break
    except OSError:
        pass
    time.sleep(15)
else:
    sys.exit('Production key or sitemaps do not match this release')
payload = dict(host=host,key=key,keyLocation=root+key+'.txt',urlList=sorted(urls))
req = Request('https://api.indexnow.org/indexnow', data=json.dumps(payload).encode(),
              headers={'Content-Type':'application/json; charset=utf-8'})
with urlopen(req,timeout=30) as response:
    print('IndexNow HTTP',response.status)
    if response.status not in (200,202):
        sys.exit(1)
