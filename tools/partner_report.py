import csv,re,json,collections
S='/tmp/claude-0/s/738479121554/scratchpad/';R='/home/user/akdenizdentalcom/'
rd=lambda f:list(csv.reader(open(S+f,encoding='utf-8-sig')))
f=lambda n:f'{round(n):,}'.replace(',','.')
G=rd('g16/Grafik.csv')[1:];P=[r for r in rd('P16.csv') if r[0].startswith('http')];U=rd('g16/Ülkeler.csv')[1:]
tot=sum(int(r[1]) for r in G);imp=sum(int(r[2]) for r in G)
mon=collections.Counter()
for r in G: mon[r[0][:7]]+=int(r[1])
full=[m for m in sorted(mon) if m not in('2025-08','2026-12')]
last=[int(r[1]) for r in G if r[0]>='2026-11-14'];lastm=sum(last)/len(last)*30.4
lang=collections.Counter();topic=collections.Counter()
T={'all-on-4','all-on-6','dental-implants','zirconium-crowns','hollywood-smile','e-max','screwless-dental-implants'}
for r in P:
    s=re.sub(r'https?://(www\.)?akdenizdental\.com/?','',r[0]).split('?')[0];m=re.match('(pl|de|ro|ru)(/|$)',s);lang[m[1] if m else 'en']+=int(r[1])
    s=re.sub(r'\.html$','',re.sub(r'^(pl|de|ro|ru)(/|$)','',s)).strip('/')
    topic['B1 diş rengi yazısı' if 'b1-tooth' in s else 'Ana sayfa' if s in('','index') else 'Tedavi sayfaları' if s in T else 'Diğer yazı ve sayfalar']+=int(r[1])
pt=sum(lang.values());assert pt==sum(topic.values())
q=rd('g16/Sorgular.csv')[1:];o=[r for r in q if re.search('turk|turc|türk|antalya|турц|анталь|cena|cost|kosten|pret|цена',r[0],re.I) and not re.search('akdeniz',r[0],re.I)]
o2=[r for r in o if 10<float(r[4])<=20]
sc=json.load(open(R+'seo-content/smoke/history.json'))[-1];mob=int(rd('g16/Cihazlar.csv')[1][1])/tot*100
print(tot,imp,lang,topic,lastm,len(o),len(o2),mob,[(m,mon[m]) for m in full])
B,O,A,INK,MUT,GR='#257de0','#f47230','#00b894','#191919','#666666','#e4e8ed'
AY=dict(zip('01 02 03 04 05 06 07 08 09 10 11 12'.split(),'Oca Şub Mar Nis May Haz Tem Ağu Eyl Eki Kas Ara'.split()))
def bars(items,w=640,lab=170):
    mx=max(v for _,v in items);h=len(items)*34+4;x=f'<svg viewBox="0 0 {w} {h}" role="img">'
    for i,(k,v) in enumerate(items):
        y=i*34+4;L=max(3,(w-lab-120)*v/mx)
        x+=f'<text x="{lab-10}" y="{y+17}" text-anchor="end" fill="{INK}">{k}</text><path d="M{lab},{y+4}h{L-4 if L>4 else 0}q4,0 4,4v10q0,4 -4,4h-{L-4 if L>4 else 0}z" fill="{B}"><title>{k}: {f(v)}</title></path><text x="{lab+L+8}" y="{y+17}" fill="{INK}"><tspan font-weight="600">{f(v)}</tspan> <tspan fill="{MUT}">%{v/sum(z for _,z in items)*100:.0f}</tspan></text>'
    return x+'</svg>'
def hist():
    w,h,l,b=700,230,46,34;mx=3500;st=(w-l-10)/len(full);x=f'<svg viewBox="0 0 {w} {h}" role="img">'
    Y=lambda v:h-b-(h-b-22)*v/mx
    for g in(0,1000,2000,3000):x+=f'<line x1="{l}" x2="{w}" y1="{Y(g)}" y2="{Y(g)}" stroke="{GR}"/><text x="{l-8}" y="{Y(g)+4}" text-anchor="end" class="s">{f(g)}</text>'
    for i,m in enumerate(full):
        X=l+8+i*st;v=mon[m];hh=Y(0)-Y(v);bw=st-12
        x+=f'<path d="M{X},{Y(0)}v-{hh-4}q0,-4 4,-4h{bw-8}q4,0 4,4v{hh-4}z" fill="{B}"><title>{AY[m[5:]]} {m[:4]}: {f(v)}</title></path><text x="{X+bw/2}" y="{h-18}" text-anchor="middle" class="s">{AY[m[5:]]}</text>'
        if m in('2026-02','2026-09','2026-11'):x+=f'<text x="{X+bw/2}" y="{Y(v)-6}" text-anchor="middle" font-weight="600" fill="{INK}">{f(v)}</text>'
        if i==0 or m[5:]=='01':x+=f'<text x="{X+bw/2}" y="{h-3}" text-anchor="middle" class="s">{m[:4]}</text>'
    return x+'</svg>'
M=[0,3,6,9,12,18];F={'Temkinli':([1500,1300,1350,1400,1450,1500],O),'Beklenen':([1500,1500,1700,1950,2200,2700],B),'Güçlü':([1500,1700,2200,2800,3400,4500],A)}
def fc():
    w,h,l,r,b=700,270,46,130,30;X=lambda m:l+10+(w-l-r-10)*m/18;Y=lambda v:h-b-(h-b-14)*v/5000;x=f'<svg viewBox="0 0 {w} {h}" role="img">'
    for g in range(0,5001,1000):x+=f'<line x1="{l}" x2="{w-r+6}" y1="{Y(g)}" y2="{Y(g)}" stroke="{GR}"/><text x="{l-8}" y="{Y(g)+4}" text-anchor="end" class="s">{f(g)}</text>'
    for m in M:x+=f'<text x="{X(m)}" y="{h-8}" text-anchor="middle" class="s">{"Bugün" if m==0 else f"{m}. ay"}</text>'
    for k,(v,c) in F.items():
        x+=f'<polyline points="{" ".join(f"{X(m)},{Y(y)}" for m,y in zip(M,v))}" fill="none" stroke="{c}" stroke-width="2" stroke-linejoin="round"/>'
        for m,y in list(zip(M,v))[1:]:x+=f'<circle cx="{X(m)}" cy="{Y(y)}" r="4.5" fill="{c}" stroke="#fff" stroke-width="2"><title>{k}, {m}. ay: {f(y)}</title></circle>'
        x+=f'<text x="{X(18)+12}" y="{Y(v[-1])+4}" fill="{INK}"><tspan font-weight="600">{k}</tspan> {f(v[-1])}</text>'
    x+=f'<circle cx="{X(0)}" cy="{Y(1500)}" r="4.5" fill="{INK}" stroke="#fff" stroke-width="2"/>'
    return x+'</svg>'
def tb(head,rows,cls=''):
    return f'<div class="tw"><table class="{cls}"><thead><tr>'+''.join(f'<th>{c}</th>' for c in head)+'</tr></thead><tbody>'+''.join('<tr>'+''.join(f'<td>{c}</td>' for c in r)+'</tr>' for r in rows)+'</tbody></table></div>'
OK='<span class="st ok">✓ Güçlü</span>';MID='<span class="st mid">! Orta</span>';BAD='<span class="st bad">✕ Zayıf</span>';NA='<span class="st na">– Ölçülmedi</span>'
E=[('Doktor kimlikleri','12 doktorun profil sayfası var. 60 doktor sayfasının 54\'ünde Google\'ın okuduğu kimlik bilgisi tam.',15,14),
('Doktor onayı','Onay gereken 176 sayfanın 108\'i doktor onaylı.',20,12),
('Tıbbi kaynaklar','146 yazının yalnızca 14\'ü dış kaynağa link veriyor.',20,2),
('Fiyat ve garanti açıklığı','Paket içeriği, süreler ve garanti yazılı. Fiyat bütün tedavi sayfalarında yok.',15,12),
('Klinik kimliği ve iletişim','Adres, telefon ve her dil için ayrı WhatsApp danışmanı var.',10,10),
('Hasta yorumları','287 sayfanın 129\'unda Trustpilot linki var. Yorumlar sitede toplu gösterilmiyor.',10,6),
('Gizlilik ve yasal sayfalar','Gizlilik politikası sayfası yok.',10,0)]
et=sum(e[3] for e in E);assert sum(e[2] for e in E)==100
L=sc['langs'];D={'seo':[98,100,100,100,100],'link':[90,97,95,98,98],'crumb':[95,95,94,95,95],'robots':[100]*5,'ai':[81,95,90,96,97],'faq':[95,99,99,99,99],'guide':[82,81,81,81,82]}
N={'seo':'Başlık, açıklama, H1, dil eşleşmesi','link':'Sayfalar arası linkler','crumb':'Sayfa yolu','robots':'Arama botlarına erişim','ai':'Yapay zekâ hazırlığı','faq':'Soru-cevap bölümleri','guide':'Yazıların kalitesi'}
def cell(v):return f'<b>{str(v).replace(".",",")}</b>'
card=lambda n,t,s,k='':f'<div class="card"><div class="k">{t}</div><div class="n">{n}</div><div class="d">{s}</div></div>'
H=f'''<!doctype html><html lang="tr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>Akdeniz Dental: SEO ve yapay zekâ görünürlüğü raporu</title><style>
*{{box-sizing:border-box}}body{{margin:0;background:#eef2f6;color:{INK};font:15px/1.55 Inter,system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}}
main{{max-width:860px;margin:0 auto}}section{{background:#fff;padding:34px 38px;margin:14px 0}}
h1{{font-size:31px;line-height:1.18;margin:0 0 8px;letter-spacing:-.01em;color:#0e3d7e;text-wrap:balance}}h2{{font-size:22px;line-height:1.25;margin:0 0 10px;color:#0e3d7e;text-wrap:balance}}h3{{font-size:16px;margin:22px 0 6px}}
p{{margin:0 0 10px}}.m{{color:{MUT}}}.cards{{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;margin:16px 0}}.card{{border:1px solid #d9e1ea;border-radius:8px;padding:12px 14px}}.k{{font-size:13px;color:{MUT};line-height:1.35;min-height:35px}}.n{{font-size:29px;font-weight:650;line-height:1.2;white-space:nowrap}}.n small{{font-size:14px;font-weight:500;color:{MUT}}}.d{{font-size:12.5px;color:{MUT};line-height:1.4;margin-top:3px}}
table{{border-collapse:collapse;width:100%;font-size:14px;line-height:1.42}}th{{text-align:left;font-size:12.5px;color:{MUT};font-weight:600;border-bottom:1.5px solid #c3ced9;padding:6px 8px}}td{{border-bottom:1px solid #e4e8ed;padding:7px 8px;vertical-align:top}}.tw{{overflow-x:auto;margin:8px 0 14px}}.num td:not(:first-child),.num th:not(:first-child){{text-align:right;font-variant-numeric:tabular-nums;white-space:nowrap}}
.st{{white-space:nowrap;font-weight:600;font-size:13px}}.ok::first-letter{{color:#0aac23}}.eeat td:last-child{{white-space:nowrap}}.note{{background:#f1f6fc;padding:12px 16px;border-radius:8px;margin:14px 0}}.warn{{background:#fdf4e3}}.note p:last-child,.note ul:last-child{{margin-bottom:0}}ul,ol{{margin:6px 0 12px;padding-left:20px}}li{{margin:3px 0}}
svg{{width:100%;height:auto;display:block;margin:8px 0;font:13px Inter,system-ui,sans-serif}}svg .s{{fill:{MUT};font-size:12px}}.sc{{overflow-x:auto}}.sc svg{{min-width:520px}}
@media(max-width:640px){{section{{padding:24px 16px;margin:8px 0}}h1{{font-size:25px}}h2{{font-size:20px}}.cards{{grid-template-columns:1fr 1fr}}.tw table{{min-width:0}}.wide{{min-width:540px!important}}.n{{font-size:25px}}.sc::before,.tw:has(.wide)::before{{content:"Tamamı için yana kaydırın →";position:sticky;left:0;display:block;width:max-content;font-size:12px;color:#666}}}}
@page{{size:A4;margin:13mm 14mm}}@media print{{body{{background:#fff;font-size:10.2pt;-webkit-print-color-adjust:exact;print-color-adjust:exact}}main{{max-width:none}}section{{padding:0;margin:0;break-before:page}}section:first-child{{break-before:auto}}table{{font-size:9.4pt}}tr,.note,.card,svg{{break-inside:avoid}}h2,h3{{break-after:avoid}}}}
</style></head><body><main>
<section><p class="m">Klinik ortakları için · 29 Aralık 2026 · akdenizdental.com</p><h1>Yeni sitenin yapısı sağlam. Şimdi sırada güven ve tedavi sayfaları var</h1>
<p>Yeni site 28 Aralık 2026'da 5 dilde açıldı. Bunu bir inşaat gibi düşünürsek kaba yapı bitti ve sağlam. İnce işler, yani tıbbi kaynaklar, kalan doktor onayları ve tedavi sayfalarının Google'da yükselmesi devam ediyor.</p>
<div class="cards">{card(f'{sc["total"]:.0f}<small> / 100</small>','Site yapısı (SEO)','287 sayfa, kritik hata yok')}{card(f'{sc["sections"]["ai"]:.0f}<small> / 100</small>','Yapay zekâya hazırlık (GEO)','Hazırlık puanı, görünürlük değil')}{card(f'{et}<small> / 100</small>','Güven ve uzmanlık (E-E-A-T)','En çok gelişecek alan')}{card('1.500','Aylık Google tıklaması (yaklaşık)','Ağustos–Ekim ortalaması')}</div>
<h3>Ortakların bilmesi gereken dört şey</h3><ol>
<li><b>Arama ve yapay zekâ botları siteye girebiliyor.</b> Açılıştan sonraki ilk 24 saatte Google 75, ChatGPT'nin botu 144, Perplexity 239 sayfayı okudu.</li>
<li><b>Trafik tek konuya bağlı.</b> Tıklamaların %{topic['B1 diş rengi yazısı']/pt*100:.0f}'ü B1 diş rengi yazısından geliyor. Para kazandıran tedavi sayfalarının payı %{topic['Tedavi sayfaları']/pt*100:.0f}.</li>
<li><b>Sayfaların yarısı Google'da henüz görünmedi.</b> 287 sayfanın 140'ı son 16 ayda aramalarda çıktı, 147'si çıkmadı. Büyüme alanı burası.</li>
<li><b>12 ay sonraki beklentimiz ayda yaklaşık 2.200 tıklama.</b> Bu bir tahmindir ve yol haritasının uygulanmasına bağlıdır.</li></ol>
<h3>Şimdi yapılacak üç iş</h3>{tb(['İş','Neden','Kim'],[['Kalan 68 sayfanın doktor onayı ve yazılara tıbbi kaynak','Güven puanını en çok bu yükseltir','Doktorlar ve web ekibi'],['Tedavi sayfalarını güçlendirmek','Hasta getiren aramalar bu sayfalarda','Web ekibi, dil danışmanları'],['Gizlilik politikası sayfası','Bugün sitede yok, form ve reklam için de gerekli','Klinik yönetimi, hukuk danışmanı']])}</section>

<section><h2>1. Bina planı: 5 dil, 287 sayfa</h2><p>Her dil aynı planla kuruldu: ana sayfa, tedaviler, doktorlar, rehber yazılar ve iletişim. Aşağıdaki sayılar Google'a bildirdiğimiz sayfalardır.</p>
{tb(['Dil','Sayfa','Google aramalarında görünen','16 ayda tıklama','Yapı puanı'],[[n,p,f'{s} / {p}',f(lang[k]),str(L[k]).replace('.',',')] for n,k,p,s in(('İngilizce','en',59,59),('Romence','ro',58,19),('Lehçe','pl',57,27),('Rusça','ru',57,15),('Almanca','de',56,20))]+[['<b>Toplam</b>','<b>287</b>','<b>140 / 287</b>',f'<b>{f(pt)}</b>',f'<b>{sc["total"]:.0f}</b>']],'num wide')}
<p class="m">Tıklamalar sayfa bazında toplanmıştır, eski site dönemine aittir (10 Ağustos 2025 – 9 Aralık 2026).</p>
<h2 style="margin-top:26px">2. Taşıyıcı yapı: başlıklar ve teknik düzen</h2><p>Google bir sayfayı önce başlığından, açıklamasından ve ara başlıklarından anlar. Durum şöyle:</p>
{tb(['Parça','Ne işe yarar?','Sonuç','Durum'],[
['Google başlığı','Aramada görünen mavi yazı','276 / 287 uygun uzunlukta, tekrar yok',OK],
['Açıklama (description)','Başlığın altındaki kısa metin','287 / 287 dolu, uzunluğu uygun, tekrar yok',OK],
['Ana başlık (H1)','Sayfanın konusu','286 / 287 sayfada tek H1 var',OK],
['Ara başlıklar (H2)','Sayfanın bölümleri','Sayfa başına ortalama 6',OK],
['Dil eşleşmesi','Polonyalıya Lehçe sayfayı göstermek','287 / 287 sayfada kurulu',OK],
['Site haritası','Google\'a sayfa listesi','5 dil için 5 ayrı harita',OK],
['Eski adresler','Eski linklerin yeni sayfaya gitmesi','53 yönlendirme kurulu',OK],
['Sayfa içi linkler','Sayfaların birbirini desteklemesi','62 sayfa 3\'ten az link alıyor',MID],
['Görsel açıklamaları','Google\'ın resmi anlaması','Görsellerin %82\'sinde var',MID],
['Sayfa hızı','Telefonda çabuk açılma','Google\'ın ölçüm aracı bugün yanıt vermedi',NA]],'wide')}</section>

<section><h2>3. Puan kartı: alan ve dil bazında</h2><p>Puanlar her sayfayı 39 ayrı kurala göre denetleyen kendi testimizden geliyor. Google'ın verdiği resmi bir puan yoktur.</p>
{tb(['Alan','EN','DE','PL','RO','RU','Toplam'],[[N[k]]+D[k]+[cell(f'{sc["sections"][k]:.0f}')] for k in N]+[['<b>Genel</b>']+[cell(L[k]) for k in('en','de','pl','ro','ru')]+[cell(f'{sc["total"]:.0f}')]],'num wide')}
<div class="note"><p><b>İngilizce neden en düşük?</b> Trafiğin yarısı İngilizce sayfalardan geliyor. Bu yüzden onlara bilerek dokunmadık. Düzeltmeler 4 Ocak'taki ilk trafik kontrolünden sonra, onayınızla yapılacak.</p></div>
</section>

<section><h2>4. Google ve yapay zekâ siteyi okuyabiliyor mu?</h2><p>Evet. Aşağıdaki sayılar sunucumuzun kendi kaydıdır, tahmin değildir. Açılıştan sonraki yaklaşık ilk 24 saatte her botun okuduğu farklı sayfa sayısı:</p>
<div class="sc">{bars([('Perplexity',239),('Claude',152),('Bing',149),('ChatGPT (GPTBot)',144),('Google',75)]).replace('</tspan> <tspan fill="#666666">%31','</tspan> <tspan fill="#666666">').replace('%20<','<').replace('%19<','<').replace('%10<','<')}</div>
<p>Ayrıca birileri ChatGPT'ye soru sorarken ChatGPT sitemizi <b>15 kez</b> açtı (7 farklı sayfa). Bu, yapay zekâ cevaplarında kullanılmaya başladığımızın ilk küçük işareti. Alıntılandığımızı ise kanıtlamaz.</p>
<h3>Yapay zekâ için yapılan hazırlıklar</h3>{tb(['Hazırlık','Sonuç','Durum'],[['ChatGPT, Claude, Perplexity ve Google yapay zekâsına izin','Tamamı açık',OK],['llms.txt: yapay zekâya sitenin özeti','282 sayfa listede',OK],['Soru-cevap bölümü (SSS)','282 / 287 sayfada',OK],['Klinik ve doktor bilgisinin makine tarafından okunması','272 / 287 sayfada',OK],['Kaynak gösteren tıbbi içerik','14 / 146 yazıda',BAD],['ChatGPT gibi araçlarda gerçekten önerilme','Ölçüm aracının kredisi bitmiş',NA]],'wide')}
<p class="m">Bağımsız bir dış araç (context.dev) Romence ana sayfaya 60 / 100 verdi. Aradaki fark, o aracın kaynak, istatistik ve uzman sözüne daha çok puan vermesinden geliyor. O sayfa için iyileştirme taslağı hazır.</p></section>

<section><h2>5. Güven ve uzmanlık (E-E-A-T): {et} / 100</h2><p>Google sağlık konularında içeriği kimin yazdığına, doktorun onaylayıp onaylamadığına ve kaynaklara özellikle bakar. İnşaat diliyle bu, binanın ruhsatı ve tapusudur. Google bunun için puan yayımlamaz. Bu puan bizim ölçütümüzdür:</p>
{tb(['Ölçüt','Bugünkü durum','Puan'],[[a,b,f'<b>{d}</b> / {c}'] for a,b,c,d in E]+[['<b>Toplam</b>','',f'<b>{et}</b> / 100']],'eeat')}
<div class="note"><p><b>En hızlı kazanç:</b> 132 yazıya tıbbi kaynak eklemek, 68 sayfanın onayını tamamlamak ve gizlilik sayfasını açmak bu puanı 90'a yaklaştırabilir.</p></div>
<p>Bu puana başka sitelerin bize verdiği linkler <b>dahil değil</b>, çünkü ölçemedik. Google için önemli bir güven işaretidir.</p>
<h2 style="margin-top:26px">6. Rakiplerin önüne geçmek için ne yaptık?</h2>
{tb(['Yaptığımız','Bize ne kazandırır?'],[
['5 dilde aynı yapı ve ülke eşleşmesi','Her ülkede hasta kendi dilindeki sayfaya gelir'],
['Doktor onayı ve 12 doktor profili','Tedaviyi kimin yaptığını açıkça gösterir'],
['Açık fiyat, paket içeriği ve garanti','Hastanın ve yapay zekânın aradığı net cevap'],
['Romence fiyat rehberi (yayında)','"Türkiye\'de implant fiyatı" aramaları için özel sayfa'],
['Her dile ayrı WhatsApp danışmanı','Ziyaretçi doğru kişiye tek dokunuşla ulaşır'],
['Hazır bekleyen taslaklar','4 Lehçe tedavi sayfası, Romence ana sayfa, İngilizce reklam sayfası']])}
<div class="note warn"><p><b>Rakip karşılaştırması bu raporda yok.</b> Kullandığımız iki aracın (Semrush, OpenSEO) kredisi bitmiş. Tahmini sayı yazmak yerine boş bıraktık. Bu yüzden "rakiplerin önündeyiz" diyemeyiz.</p></div></section>

<section><h2>7. Bugünkü trafik: nereden geliyor?</h2><p>Son 16 ayda Google'dan <b>{f(tot)} tıklama</b> aldık ve sonuçlarda {imp/1e6:.1f} milyon kez göründük. Tıklamaların %{mob:.0f}'ü telefondan. Aylık tıklama:</p>'''.replace('3.9 milyon','3,9 milyon')
H+=f'''<div class="sc">{hist()}</div><p class="m">Yalnızca tam aylar. Kasım 2026'daki yükseliş 30 Ekim – 13 Kasım arasında yaşanan ve nedeni bilinmeyen bir sıçramadır. Tahminde kullanılmadı.</p>
<div class="note warn"><p><b>Yeni siteden önce düşüş vardı.</b> Eylül 2026, bir önceki eylülden %{(1-mon['2026-09']/mon['2025-09'])*100:.0f} daha düşük. 14 Kasım sonrası tempo ayda yaklaşık {f(round(lastm,-2))} tıklama. İlk hedef bu düşüşü durdurmak.</p></div>
<h3>Konulara göre</h3><div class="sc">{bars(topic.most_common())}</div><h3>Ülkelere göre ilk altı</h3>
{tb(['Ülke','Tıklama','Ortalama sıra'],[[r[0].replace('Amerika Birleşik Devletleri','ABD'),f(int(r[1])),r[4].replace('.',',')] for r in U[:6]],'num')}</section>

<section><h2>8. Trafik tahmini: 3 aydan 18 aya</h2><p>Başlangıç noktası ayda yaklaşık 1.500 tıklama. Üç senaryo, yapılacak işe göre ayrılıyor.</p><div class="sc">{fc()}</div>
{tb(['Ayda Google tıklaması','Bugün','3 ay','6 ay','9 ay','12 ay','18 ay'],[[f'<b>{k}</b>']+[f(x) for x in v] for k,(v,_) in F.items()],'num wide')}
{tb(['Senaryo','Ne varsayıyor?'],[['Temkinli','Yeni iş yapılmaz. Site değişikliği sonrası küçük bir düşüş olur, sonra toparlanır.'],['Beklenen','Yol haritası uygulanır: doktor onayları, kaynaklar, tedavi sayfaları ve fiyat rehberleri. 12. ayda eski en iyi ayımıza (Şubat 2026, 2.347) yaklaşırız.'],['Güçlü','Bunlara ek olarak her ay düzenli yeni içerik çıkar ve güvenilir sitelerden link alınır.']])}
<h3>Büyüme neden mümkün?</h3><p>İçinde fiyat, Türkiye veya Antalya geçen {len(o)} aramada {f(sum(int(r[2]) for r in o))} kez göründük ama yalnızca {f(sum(int(r[1]) for r in o))} tıklama aldık. Bunların {len(o2)} tanesinde Google'ın ikinci sayfasındayız. İlk sayfaya çıkmak hasta getiren ziyaretleri artırır.</p>
<div class="note warn"><p><b>Bu bir tahmindir, garanti değildir.</b> Google'ın kural değişiklikleri ve rakipler sonucu değiştirir. Yeni sitenin etkisi henüz ölçülmedi. Tıklama sayısı hasta sayısı değildir ve reklam trafiği bu tabloya dahil değildir. Tahmini her 3 ayda bir gerçek rakamla yenileyeceğiz.</p></div></section>

<section><h2>9. Yol haritası</h2>
{tb(['Ne zaman?','İş','Kim?'],[
['4 Ocak 2027','Eski ve yeni site trafiğinin ilk karşılaştırması','Web ekibi'],
['Ocak','Gizlilik politikası sayfası','Klinik yönetimi, hukuk danışmanı'],
['Ocak','Kalan 68 sayfanın doktor onayı','Dr. Merey, Dr. Akça'],
['Ocak – Şubat','Hazır taslakların yayını: 4 Lehçe sayfa, Romence ana sayfa','Joanna (dil kontrolü), web ekibi'],
['Ocak – Mart','Yazılara tıbbi kaynak eklenmesi, çok okunanlardan başlayarak','Web ekibi, doktor kontrolü'],
['Şubat – Mart','İngilizce ve Almanca fiyat rehberi','Web ekibi'],
['Şubat','Rakip ve yapay zekâ görünürlüğü ölçümü','Araç kredisi yüklendikten sonra web ekibi'],
['Nisan','3. ay raporu: tahmin ile gerçek sonucun karşılaştırması','Web ekibi'],
['Nisan sonrası','Güvenilir sağlık ve turizm sitelerinden link, düzenli yeni içerik','Klinik yönetimi, web ekibi']],'wide')}
<h3>Ortaklardan beklenen kararlar</h3><ol><li>Gizlilik politikası metnini kim hazırlayacak?</li><li>Doktor onayları için ocak ayında zaman ayrılacak mı?</li><li>Hedef "Beklenen" senaryo mu, "Güçlü" senaryo mu? Güçlü senaryo düzenli içerik ve link bütçesi ister.</li></ol>
<h2 style="margin-top:26px">Rakamların kaynağı</h2><ul><li><b>Trafik:</b> Google Search Console, 10 Ağustos 2025 – 9 Aralık 2026. Tamamı eski site dönemidir.</li><li><b>Yapı puanları:</b> 287 sayfanın kendi testimizle taranması, 29 Aralık 2026.</li><li><b>Bot ziyaretleri:</b> Sunucu (Vercel) kayıtları, 28 Aralık öğlen – 29 Aralık öğlen.</li><li><b>E-E-A-T puanı:</b> 5. bölümdeki kendi ölçütümüz. Doktor onayı, kaynak ve kimlik satırları sayıma, diğerleri değerlendirmeye dayanır.</li><li><b>Toplamlar:</b> Google günlük ve sayfa bazlı toplamları farklı saydığı için {f(tot)} ve {f(pt)} arasında küçük bir fark vardır.</li></ul></section></main></body></html>'''
open(R+'seo-content/reports/2026-12-ortaklar-seo-raporu.html','w',encoding='utf-8').write(H)
