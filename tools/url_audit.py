"""URL localisation audit (read-only for site/). Writes seo-content/url-audit-2027-01/{url_denetimi,yonlendirme_haritasi}.csv
Usage: python3 tools/url_audit.py DIR_WITH_GSC_EXPORTS   (folders g28, g3m, g12, g16 with "Sayfa sayısı.csv")"""
import csv, json, re, html, sys, pathlib, collections, posixpath, subprocess
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from page_lang import slug_of, folder_lang, content_lang
ROOT = pathlib.Path(__file__).resolve().parent.parent; SITE = ROOT/"site"; OUT = ROOT/"seo-content/url-audit-2027-01"; G = pathlib.Path(sys.argv[1])
L = ["de", "pl", "ro", "ru"]
# key: slugs de/pl/ro/ru | target search phrase de/pl/ro/ru | commercial intent
P = {
"dental-implants": (["zahnimplantate","implanty-zebow","implant-dentar","implantatsiya-zubov"], ["zahnimplantate türkei","implanty zębów w turcji","implant dentar turcia","имплантация зубов в турции"], "yüksek"),
"zirconium-crowns": (["zirkonkronen","korony-cyrkonowe","coroane-zirconiu","tsirkonievye-koronki"], ["zirkonkrone türkei","korony cyrkonowe turcja","coroane zirconiu turcia","циркониевые коронки анталия"], "yüksek"),
"all-on-4-dental-implants-abroad": (["all-on-4-im-ausland","all-on-4-za-granica","all-on-4-in-strainatate","all-on-4-za-rubezhom"], ["all-on-4 im ausland","all-on-4 za granicą","all-on-4 în străinătate","all-on-4 за границей"], "yüksek"),
"what-are-screwless-dental-implants-screw-implant-or-bonding": (["schraubenlose-zahnimplantate","schraubenlose-zahnimplantate","implanturi-dentare-fara-surub","implanty-bez-vinta"], ["schraubenlose zahnimplantate","schraubenlose zahnimplantate","implanturi dentare fără șurub","зубные импланты без винтов"], "orta"),
"how-long-after-dental-implants-can-i-eat-normally": (["essen-nach-zahnimplantat","jedzenie-po-implantach-zebow","cand-poti-manca-dupa-implant-dentar","kogda-mozhno-est-posle-implantatsii"], ["essen nach zahnimplantat","kiedy można jeść po wszczepieniu implantu","ce poti manca dupa implant dentar","когда можно есть после имплантации"], "düşük"),
"dental-implant-removal": (["zahnimplantat-entfernen","usuwanie-implantow-zebowych","indepartare-implant-dentar","udalenie-zubnogo-implanta"], ["zahnimplantat entfernen","usuwanie implantów zębowych","îndepărtare implant dentar","удаление зубного импланта"], "orta"),
"b1-tooth-shade": (["zahnfarbe-b1","kolor-zebow-b1","culoare-dinti-b1","tsvet-zubov-b1"], ["zahnfarbe b1","kolor zębów b1","culoare dinti b1","цвет зубов b1"], "düşük"),
"before-after": (["vorher-nachher","przed-i-po","inainte-si-dupa","do-i-posle"], ["zahnbehandlung vorher nachher","zęby przed i po","dinți înainte și după","зубы до и после"], "orta"),
"contact-us": (["kontakt","kontakt","contact","kontakty"], ["marka + kontakt"]*4, "yüksek"),
"our-team": (["unser-team","nasz-zespol","echipa-noastra","nasha-komanda"], ["marka + zahnärzte","marka + dentyści","marka + medici","marka + врачи"], "orta"),
"our-history": (["ueber-uns","o-nas","despre-noi","o-nas"], ["marka"]*4, "düşük"),
"clinic-gallery": (["klinik-galerie","galeria-kliniki","galerie-clinica","galereya-kliniki"], ["marka + galerie","marka + galeria","marka + galerie","marka + фото"], "düşük"),
"services": (["zahnbehandlungen","leczenie","tratamente","lechenie"], ["zahnbehandlung türkei","leczenie zębów w turcji","tratament dentar turcia","лечение зубов в турции"], "yüksek")}
INTL = {"all-on-4","all-on-6","e-max","hollywood-smile","faq","blog","akdeniz-dental-lab"}
HIGH = {"all-on-4","all-on-6","e-max","hollywood-smile","full-mouth-dental-implants","full-mouth-rehabilitation","zirconia-crown-packages","dental-bridges","bone-graft-sinus-lift","pret-implant-dentar-turcia","index","dental-finance-turkey"}
KEEP_CLICKS, KEEP_IMPR, LOW = 50, 5000, 5   # 12 months: clicks or impressions >= keep -> protected; clicks <= LOW -> group 1
SCREW = "what-are-screwless-dental-implants-screw-implant-or-bonding"
perf = {}
for d in ("g28","g3m","g12","g16"):
    a = perf[d] = collections.defaultdict(lambda: [0,0,0.0])
    for r in list(csv.reader(open(G/d/"Sayfa sayısı.csv", encoding="utf-8-sig")))[1:]:
        u = re.sub(r"^https?://[^/]+/","",r[0]).split("#")[0].split("?")[0].strip("/").removesuffix(".html") or "index"
        x = a[u]; x[0] += int(r[1]); x[1] += int(r[2]); x[2] += int(r[2])*float(r[4])
redir = json.load(open(ROOT/"vercel.json"))["redirects"]; prev = collections.defaultdict(list)
for r in redir: prev[r["destination"].strip("/")].append(r["source"].strip("/"))
OLD = {x[5:-5] for x in subprocess.run(["git","ls-tree","-r","--name-only","58b48b2","site"],capture_output=True,text=True,cwd=ROOT).stdout.split("\n") if x.endswith(".html")}  # pages of the old live site
def ancestors(rel):                                   # every old address that ends on this page, also over several hops
    seen, todo = set(), [rel, rel.removesuffix("/index")]
    while todo:
        for a in prev.get(todo.pop(), []):
            if a not in seen: seen.add(a); todo.append(a)
    return seen
def status(rel, a16):
    if a16: return "Trafik var" if a16[0] else "Sıfır tıklama: Google'da göründü, tıklanmadı"
    if rel in OLD or ancestors(rel) & OLD: return "Kayıt yok: sayfa eski sitede vardı, Search Console'da hiç satırı yok"
    return "Veri olamaz: sayfa eski sitede yoktu"
T = lambda s: " ".join(html.unescape(re.sub(r"<[^>]+>"," ",s)).split())
g1 = lambda rx,s: T((re.search(rx,s,re.S) or [0,""])[1])
def score(rel):
    names = {rel, *ancestors(rel)}
    if rel in ("index",*[f"{l}/index" for l in L]): names |= {rel.removesuffix("/index")}
    o = []
    for d in ("g28","g12","g16"):
        c = [perf[d][n] for n in names if n in perf[d]]
        o.append([sum(x[0] for x in c), sum(x[1] for x in c), sum(x[2] for x in c)] if c else None)
    return o
inl = collections.Counter(); pages = {str(f.relative_to(SITE))[:-5]: f.read_text("utf-8") for f in sorted(SITE.rglob("*.html"))}
for rel, s in pages.items():
    here = posixpath.dirname(rel); seen = set()
    for h in re.findall(r'<a\b[^>]*href="([^"#?:]+)', s.replace("https://akdenizdental.com/","/").replace("https://akdenizdental.com\"","/\"")):
        p = (h[1:] if h[0]=="/" else posixpath.normpath(posixpath.join(here,h))).strip("/").removesuffix(".html"); p = p if p not in ("",".",*L) else (p.strip(".")+"/index").strip("/")
        if p in pages and p != rel: seen.add(p)
    inl.update(seen)
rows = []; mp = []
fold = lambda s: s.lower().translate(str.maketrans("ąćęłńóśźżăâîșțşţäöüß","acelnoszzaaistst"+"aous"))
for rel, s in pages.items():
    lang = folder_lang(rel); key = slug_of(rel); url = "https://akdenizdental.com/"+("" if rel=="index" else rel.removesuffix("/index")); url = url.rstrip("/") if lang!="en" else url
    title = g1(r"<title>(.*?)</title>",s); h1 = g1(r"<h1[^>]*>(.*?)</h1>",s); h2 = g1(r"<h2[^>]*>(.*?)</h2>",s)
    noi = bool(re.search(r'name="robots" content="noindex',s)); a28,a12,a16 = score(rel); c12 = a12[0] if a12 else 0; i12 = a12[1] if a12 else 0; st = status(rel,a16)
    new = ""; act = "Değişmesin"; risk = "-"; when = "-"; seo=geo=aeo = "-"; kw = re.split(r"\s[|–—]\s|:\s|\?",h1 or title)[0]; src = "sayfa başlığı"
    com = "yüksek" if key in HIGH else "yok" if noi or key in ("thank-you","privacy-policy","cookie-policy","editorial-policy") else "orta" if re.search(r"implant|all-on|veneer|crown|inlay|whitening|gum-cont|sedation|choose",key) else "düşük"
    if lang == "en": why = "İngilizce sayfa; adres dili doğru"
    elif noi and key != SCREW: why = "Reklam veya teşekkür sayfası; Google'a kapalı kalır, reklam ve form bu adresi kullanır"
    elif key == "index": why = "Ana sayfa"
    elif key in P:
        i = L.index(lang); slugs,kws,com = P[key]; tl = "de" if content_lang(rel)=="de" else lang; new = f"/{tl}/{slugs[i]}"; kw = kws[i]; src = "Search Console araması veya sayfa dili"
        if key == SCREW and lang in ("pl","de"):
            act,risk,when = "Değişmesin","yüksek","ayrı iş"; why = "Lehçe adreste Almanca içerik; Almanca aramalardan trafik alıyor. Almanca kopyayla (Google'a kapalı) tek seferde taşınmalı"
        elif c12 >= KEEP_CLICKS or i12 >= KEEP_IMPR: act,risk,when = "Değişmesin","yüksek","-"; why = f"Korunan sayfa: yılda {c12} tıklama, {i12} gösterim; adres kazancı küçük, kayıp riski gerçek"
        elif key == "all-on-4-dental-implants-abroad":
            act,risk,when = "Değişmesin","orta","ayrı iş"; why = "All-on-4 sayfasıyla aynı aramayı hedefliyor; önce \"birleşsin mi, ayrı mı kalsın\" kararı gerekir, yoksa adres iki kez değişir"
        elif c12 <= LOW: act,risk,when = "Değişsin","düşük","1. grup"; why = "Adres İngilizce, sayfa yerel dilde; " + (f"yılda yalnız {c12} tıklama, {i12} gösterim" if a16 else "geçmiş verisi yok, trafiği sıfır sayılmaz: değişmeden önce güncel veriyle kontrol edilmeli")
        else: act,risk,when = "Değişsin","orta","2. grup"; why = f"Adres İngilizce; yılda {c12} tıklama var, 1. grubun sonucu görülmeden değişmesin"
        if act == "Değişsin":
            seo = "küçük artı: adres arama ifadesiyle uyumlu"; geo = "küçük artı: yapay zekâ cevabında gösterilen adres kullanıcı dilinde"; aeo = "etkisiz: cevap sayfadaki metinden gelir"
        else: seo = "risk kazançtan büyük"; geo = "değişince kazanılmış alıntılar yönlendirmeye kalır"; aeo = "etkisiz"
    elif key in INTL: why = "Uluslararası tedavi adı, marka veya her dilde kullanılan kelime"
    elif rel in {b for b in prev if "/" in b and any(p.startswith(lang+"/") and slug_of(rel)==p.split("/",1)[-1] for p in prev[b])}: why = "Adres 29 Aralık'ta yerel dile çevrildi; ikinci kez değişmesin"
    elif re.fullmatch(r"(ali|ayse|duygu|funda|mehmet|mustafa|omer|ozer|selen)-.+",key): why = "Hekim adı"
    else: why = "Adres zaten yerel dilde"
    w = [x for x in re.findall(r"\w+",fold(kw)) if len(x)>3 and x!="marka"]; al = lambda t: "evet" if w and all(x[:5] in fold(t) for x in w) else "kısmen" if any(x[:5] in fold(t) for x in w) else "hayır"
    if src=="sayfa başlığı" or not w: at=ah=a2="-"
    else: at,ah,a2 = al(title),al(h1),al(h2)
    f = lambda a: ([a[0],a[1],str(round(a[2]/a[1],1)).replace(".",",")] if a and a[1] else ["veri yok"]*3)
    rows.append([lang.upper(),url,"https://akdenizdental.com"+new if new and act=="Değişsin" else "",act,when,kw,src,st,*f(a12),*f(a28),*f(a16)[:2],com,risk,why,seo,geo,aeo,
        f"/{rel} -> {new}" if act=="Değişsin" else "","https://akdenizdental.com"+new if new and act!="Değişsin" else "",title,h1,h2,at,ah,a2,inl[rel],"evet" if noi else "hayır"," , ".join("/"+x for x in sorted(ancestors(rel)) if not x.endswith("index"))])
    if act=="Değişsin": mp.append([when,"/"+rel,new,"301/308 (kalıcı)",lang.upper(),risk])
H = ["Dil","Mevcut URL","Önerilen URL","Karar","Grup","Hedef anahtar kelime","Anahtar kelime kaynağı","Veri durumu","Tıklama (12 ay)","Gösterim (12 ay)","Ort. sıra (12 ay)","Tıklama (28 gün)","Gösterim (28 gün)","Ort. sıra (28 gün)","Tıklama (16 ay)","Gösterim (16 ay)","Ticari niyet","Risk","Gerekçe","SEO etkisi","GEO etkisi","AEO etkisi","301 yönlendirmesi","Değiştirilirse kullanılacak URL","Title","H1","İlk H2","Kelime title'da","Kelime H1'de","Kelime ilk H2'de","Bağlantı veren iç sayfa","Google'a kapalı (noindex)","Performansı birleştirilen eski adresler"]
order = {"1. grup":0,"2. grup":1,"ayrı iş":2,"-":3}; cm={"yüksek":0,"orta":1,"düşük":2,"yok":3}
rows.sort(key=lambda r:(order[r[4]],0 if r[17]=="yüksek" else 1,cm[r[16]],r[0],r[1])); mp.sort(key=lambda r:[r[0]])
for n,h,rr in (("url_denetimi",H,rows),("yonlendirme_haritasi",["Grup","Eski adres","Yeni adres","Tür","Dil","Risk"],mp)):
    with open(OUT/f"{n}.csv","w",encoding="utf-8-sig",newline="") as fo: w=csv.writer(fo,delimiter=";"); w.writerow(h); w.writerows(rr)
print(len(rows),collections.Counter((r[3],r[4]) for r in rows)); print(collections.Counter(r[7] for r in rows))
for r in rows:
    if r[4]!="-" or r[17]=="yüksek": print(r[4],r[1][25:],"->",(r[2] or r[23])[25:],r[8],r[9],r[16],r[7][:12])
