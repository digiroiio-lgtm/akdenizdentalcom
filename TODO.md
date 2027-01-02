# Yapılacaklar (TODO)

Durum etiketleri: ⏸️ Beklemede · ⏳ Devam ediyor · ✅ Tamam

---

## ⭐ ÖNCELİK TABLOSU (01.01.2027, kullanıcı onayladı). Aşağıdaki eski bölümler ayrıntı içindir.
Etki 5 en yüksek (değerlendirme). 7–17 yayınları AYRI ONAY ister.

| Sıra | İş | Kim | Etki | En erken |
|---|---|---|---|---|
| 1 | Google Ads hatalı son URL `uk/all-on-6https…` (30.12–01.01 arası 14 kez 404) | Kullanıcı | 5 | Şimdi |
| 2 | GTM-KP2W6K3 (sürüm 13): WhatsApp etiketlerinden "All Elements" çıkar, "Just Links" kalsın | Kullanıcı | 5 | Şimdi |
| 3 | Olumsuz Trustpilot yorumlarını göndermek, cevap taslağı | Kullanıcı, sonra Claude | 5 | Şimdi |
| 4 | Gizlilik metni ve çerez izni: avukata göndermek | Kullanıcı, avukat | 5 | Şimdi |
| 5 | Form e-postasında Rusça "нарколог" spam'i var mı? Varsa ASN "Servers Tech Fzco" (NL) engeli önerilir | Kullanıcı | 3 | Şimdi |
| 6 | GA4: bağlantı hesabına Görüntüleyici izni | Kullanıcı | 3 | Şimdi |
| ~~7~~ | BİTTİ (01.01.2027, kullanıcı onayı): 21 sayfada 31 cümleden kaynaksız başarı yüzdeleri kaldırıldı. Kayıt `seo-content/success_rates_2027-01.json`, araç `tools/text_swap.py`, grup `change_groups.json`. Kaynaklı yüzdeler (E-max, veneer, köprü, sinüs lifting) bilerek duruyor. "%70 tasarruf" iddiaları 13 ile birlikte | – | – | – |
| ~~8~~ | BİTTİ (01.01.2027, kullanıcı onayı, 4 Ocak beklenmedi): All-on-6 ve klinik seçme rehberine 63 metin içi bağlantı (49 sayfa), eski adlı 89 kutu bağlantısı (81 sayfa). Kayıt `internal_links_2027-01.json`, `internal_link_names_2027-01.json`. Koordinatörler 39 yeni cümleyi okumadı; düzeltme gelirse aynı araçla. Sayfa H1'i değişince kutu adlarını da güncelle | – | – | – |
| 9 | İmplant fiyat rehberi: EN, sonra DE (taslak hazır; PL .com'da yok) | Claude | 4 | 4 Ocak sonrası |
| 10 | Çok tıklanan yaklaşık 10 sayfada ilk paragraf doğrudan cevap | Claude | 4 | 4 Ocak sonrası |
| 11 | EN B1 ve E-max yeni metni | Claude | 4 | 14 Ocak sonrası |
| 12 | EN ilk 20 sayfaya hekim satırı, önce hekim okur | Hekim, sonra Claude | 4 | Okununca |
| 13 | PL/DE/RO/RU sayfalarda İngiltere fiyat karşılaştırması, yaklaşık 35 sayfa | Claude | 3 | Ocak ortası |
| 14 | pl/all-on-4 ile pl/all-on-4-dental-implants-abroad ayrıştırma (birleştirme YOK) | Claude | 3 | Ocak sonu |
| 15 | Adres grubu 2, 12 sayfa | Claude | 2 | 25 Ocak |
| 16 | Almanca vidasız yazıyı /de adresine taşıma | Claude | 3 | 25 Ocak – 8 Şubat |
| 17 | dateModified (153 sayfa), sayfa yolu (84), RU "Анталии" (26), 14 eski adres, tek CSS, RU alt bilgi boşluğu | Claude | 2 | Şubat |

**Sprint planı (01.01.2027, Search Console raporuna göre):** 1) 4–10 Ocak Romence implant ve EN All-on-4/6; 2) 11–17 Ocak EN zirkonyum, EN/PL Hollywood Smile, kron yenileme yazısı; 3) 18–24 Ocak tam çene/tam ağız, EN fiyat rehberi, Google İşletme Profili; 4) 25–31 Ocak Trustpilot, garanti sayfası, DE rehber, ölçüm.
**Sprint 1 BİTTİ (01.01.2027, kullanıcı onayı):** 31 satır, 9 sayfa (`seo-content/sprint1_2027-01.json`), EN "abroad" sayfasına fiyat kutusu (EN-ABR, Elif). Sorina ve Elif henüz okumadı; düzeltme gelirse `text_swap.py` ile. Kullanıcı ayrıca 20 adres için dizin isteği gönderecek. 31.12–01.01'de değişen H1'lere 14 Ocak'a kadar dokunma. DE/PL/RO/RU "abroad" sayfalarında fiyat kutusu yok (PL yapay zekâ atıflı, dikkat).

**Sprint 2 BİTTİ (01.01.2027, kullanıcı onayı; Dr. Akça zirkonyum metnini okudu):** 40 satır, 10 sayfa (`seo-content/sprint2_2027-01.json`, `tools/sprint2_apply.py`), kron yenileme yazısında kutu EN-REN (Elif). Hekim satırı eklenmedi: ayrı onay ister. Yanıt bekleyen sorular (Dr. Akça): kron ömrü 5–10 mu 10–15 yıl mı (zirkonyum sayfası 5–10, Hollywood Smile ve kron yazısı 10–15 diyor), eski kronu sökme ücreti var mı. Lehçe metni Joanna okumadı.
Zirkonyum EN düşüşü: 1–15 Aralık 447, 16–30 Aralık 25 gösterim; taşınmadan 12 gün önce, Google Aralık çekirdek güncellemesinin (2–18 Aralık) son günlerinde. Neden kesin değil. `g1.py` içindeki sorgu dosyası 18 Aralık'tan sonra kesik; sorgu için bölünmüş dosyaları kullan.

**Sprint 3 BİTTİ (02.01.2027, kullanıcı onayı; Dr. Merey EN rehberi okudu):** 67 satır, 45 sayfa (`seo-content/sprint3_2027-01.json`) ve yeni `/dental-implants-turkey-cost` (`seo-content/drafts/price-guide-en.txt`, `tools/sprint3_apply.py`, kutu EN-GUIDE, Merey satırı). RO rehberle hreflang eşi. İzle: EN dental-implants, all-on-4, all-on-6 ile aynı aramalarda çakışma. Koordinatörler yeni cümleleri okumadı. Açık: tek implant üstü kron garantisi (RO rehber ömür boyu diyor, EN süre yazmıyor).
**Lehçe zirkonyum (`pl/zirconium-crowns`), küçük temizlik, onay bekliyor:** metnin sonunda eski siteden kalmış alt bilgi yazısı var ("FAQ", "Godziny pracy" çalışma saatleri, telif satırı). Ziyaretçi görüyor; kaldırılması öneriliyor.

**Romence All-on-6 düşüşü (incelendi 02.01.2027, sayfaya dokunulmuyor):** asıl kayıp 15–17 Aralık'ta (163 → 112 gösterim/gün, sıra 9,1 → 13,4), taşınmadan önce, öteki RO sayfalarla birlikte (270 → 110); Google Aralık güncellemesi dönemi. 30–31 Aralık: 92/gün, 17,1; çoğu "implant dentar turcia" (17 → 6) ve yılbaşı. Googlebot son kez 31 Aralık 00–06 UTC'de okudu (2 Ocak 06:00 UTC'ye kadarki kayıt): fiyatlı başlık ve sprint metinleri henüz görülmemişti. Olası neden, kesin değil: eski sitedeki genel başlık yerine "Implanturi All-on-6…" gelmesi. 14 Ocak kuralı (hatırlatmada): RO implant sayfaları toplamı < 110/gün ve implant aramaları sırası > 16 ise başlık önerisi "Implanturi dentare All-on-6 în Turcia: de la 4.000 €", onayla.

Romence bulgu: "dinti/dantura + turcia" aramaları 14.11–29.12 arası 2.002 gösterim, 4 tıklama, çoğu ro/all-on-6 (7–12. sıra). Yeni hedef sayfa ro/implanturi-dentare-dantura-completa.
Google İşletme Profili metinleri: `drafts/2027-01-google-isletme-profili.html` (kullanıcı girer). Sprint 4'e aday: DE/PL/RO/RU zirkonyum sayfalarındaki yanlış sağlık cümleleri ("%70 tasarruf", "dezavantajı yok"), İngilizcesi Sprint 2'de düzeldi.

**Sprint 4 BİTTİ, garanti sayfası hariç (02.01.2027, kullanıcı onayı):** 86 satır, 34 sayfa (`seo-content/sprint4_2027-01.json`) ve yeni `/de/zahnimplantate-tuerkei-kosten` (`seo-content/drafts/price-guide-de.txt`, kutu DE-GUIDE, Dilek; EN ve RO rehberle hreflang üçlüsü; hekim satırı YOK, Dr. Merey yalnız İngilizcesini okudu). Koordinatörler okumadı.
**BEKLİYOR: garanti sayfası, 5 dil** (`seo-content/drafts/guarantee/*.txt`, 9 satır "?? " ile işaretli): klinik teyidi + avukat + E-max garantisi. Sonra "?? " işaretleri silinir, `python3 tools/sprint4_apply.py site TARİH --guarantee` (bağlantılar `seo-content/sprint4_guarantee_2027-01.json`, 21 satır), adresler `url_slugs_native.json`, llms özetleri.
Kullanıcı cevapları (02.01.2027): implant üstü kron garantisi 5 yıl; garanti işleminde tedavi ücretsiz, uçak/otel/transfer hastadan; kron ömrü 10–15 yıl; eski kronu sökmek fiyata dahil.
Trustpilot: 7 olumsuz yorum için cevaplar hazır, kullanıcıya gönderildi; hasta bilgisi içerdiği için depoda YOK. İkisi avukat görmeden yayınlanmaz. İngiltere All-on-4 fiyatı için güvenilir kaynak bulunamadı. Sonra bakılacak: "sigara kan dolaşımını %70'e kadar azaltır" cümlesi (how-long-do-all-on-4…, 5 dil) kaynaksız.

Klinikten: garanti kapsam dışı hâller ve E-max garantisi, Hollywood Smile ve RU lamine paket fiyatı, zigoma/titanyum bar, hasta fotoğraf ve yorum izinleri, diploma bilgileri.
Hatırlatmalar: 4 Ocak trafik, 14 ve 28 Ocak B1, 1 Şubat 35 metin.
Form botu (01.01.2027): 24 saatte yaklaşık 45 deneme, 23 adres; formu teşekkür sayfasına GET ile gönderiyor. /thank-you istek sayısı gerçek form sayısı DEĞİLDİR.

---

## ✅ Canlıya alma: DNS Vercel'e aktarıldı (28.12.2026)
**Kurulum (Squarespace → akdenizdental.com → DNS):**
- Ad sunucuları Cloudflare'den (eski yöneticinin hesabı) Squarespace'e alındı: nsb1–nsb4.squarespacedns.com.
- A @ = **216.150.1.1** (Vercel). Eski değer, geri dönüş için: 87.106.107.230.
- CNAME www = cname.vercel-dns.com. Vercel, www'yi ana adrese 308 ile yönlendiriyor.
- MX: Google × 5 (aspmx…), SPF `include:_spf.google.com`, DKIM × 2. **E-posta kayıtlarına dokunulmadı.**
- Vercel yayın sürümü: dpl_AGwxEqs8sKuK8Lfht4xtmFkezfcs (commit 5365fa3). Squarespace "Web Sitesi" kısmı kullanılmıyor.

**Canlı alan adı kontrolü (28.12.2026, sadece Vercel'den gelen cevaplar sayıldı):**
- SSL geçerli, HSTS açık; http ve www tek adımda ana adrese yönleniyor (http://www iki adım).
- GSC'deki 218 adres: tık alanlarda sorun yok. Açılmayan 10 adres eski sitede de açılmıyordu, hepsi 0 tık.
- Site haritası dizini ve 5 dil haritası açılıyor; 286 adres 200 dönüyor, canonical doğru, noindex yok.
- robots.txt repoyla aynı. Olmayan sayfa gerçek 404 döndürüyor.
- Title, H1 ve H2 eski siteyle aynı; farklılıklar bilinçli.
- DNS yayılması sürüyordu: kontrol sırasında isteklerin yaklaşık 1/3'ü hâlâ eski sunucuya gidiyordu.

**Search Console:** `sitemap.xml` 28.12.2026'da gönderildi, "Site haritası dizini başarıyla işlendi".

### Kalan işler
- [x] 28.12.2026: Google'da henüz görünmeyen 66 blog yazısının H1'i arama ifadesine göre sadeleştirildi (`tools/h1_search_phrases.py`). Title ve H2 değişmedi. Arama hacmi henüz Semrush ile doğrulanmadı.
- [x] 28.12.2026: Google'da henüz görünmeyen 102 blog yazısına (PL/DE/RO/RU) "ilgili yazılar" bloğu eklendi (`tools/related_links.py`). Korunan sayfalara dokunulmadı (`seo-content/gsc_protected_pages.txt`, 140 sayfa). llms.txt 5 dilde yeniden üretildi (`tools/build_llms.py`).
- [ ] Search Console: 5 dil haritasını ayrıca göndermek (`sitemap-en.xml` … `sitemap-ru.xml`; isteğe bağlı, dil bazında takip için).
- [ ] Search Console: ilk 20 sayfa için URL denetimi → "Dizine eklenmesini iste" (günde ~10). Ek: /pl/what-are-screwless-… ve /can-enamel-regrow.
- [x] 1 gün sonra: DNS yayılması bitti mi, tekrar canlı kontrol (scratchpad'deki live_check betiği / tools/preview_check.py mantığı). → BİTTİ: site 28.12.2026'dan beri Vercel'de, canlı karşılaştırmalar temiz.
- [ ] Form gönderimi ve reCAPTCHA canlı alan adında test (5 dilde teşekkür sayfası). Test101 kaydının e-postaya gelip gelmediği cevabı bekleniyor (30.12.2026: kullanıcı henüz bakmadı).
- [ ] JivoChat, WhatsApp, GA4/GTM, Meta Pixel, Yandex Metrika canlıda çalışıyor mu.
- [ ] E-posta: Google Workspace yönetim panelinden DKIM anahtarı kontrol edilecek; Squarespace'teki 2 DKIM kaydından fazlası silinecek. DMARC isteğe bağlı eklenebilir.
- [ ] **04.01.2027** (zamanlanmış hatırlatma): GSC son 7 gün ve 28 gün sayfa verisi → geçiş öncesiyle sayfa sayfa karşılaştırma.
- [ ] Karşılaştırma aracı hazır: `tools/traffic_compare.py ÖNCE ŞİMDİ ÇIKTI.html`, gruplar `seo-content/change_groups.json`. DİKKAT: 12-13 Kasım 2026'da 1.401 tıklama var (normal gün 44); 31 Ekim-2 Kasım'da da 919. Bu yüzden başlangıç olarak "14 Kasım - 27 Aralık 2026" özel tarih raporu istenir. Sebep bilinmiyor (reklam/bot olabilir; doğrulanmadı).
- [ ] Eski Plesk sunucusu 1–2 hafta yedek olarak açık kalsın, sonra kapatılsın (eski yöneticiyle).

### Geri dönüş
Squarespace DNS'te A @ kaydını 87.106.107.230 yapmak (eski Plesk sunucusu). E-posta kayıtları zaten aynı.

---

## ⏸️ PR'ı main'e birleştirme
**Durum:** Beklemede — production şu an `claude/peaceful-curie-uwnz7e` dalından yayında. Canlıya alma kararıyla birlikte değerlendirilecek.
PR: https://github.com/digiroiio-lgtm/akdenizdentalcom/pull/1

## ⏸️ Search Console erişimi (otomatik)
**Durum:** Bağlı GSC aracının hesabı mülke erişemiyor. Kullanıcı Search Console'u kendisi kullanıyor ve verileri CSV olarak gönderiyor; site haritası 28.12.2026'da kullanıcı tarafından gönderildi. İstenirse servis hesabına mülkte okuma yetkisi verilerek veriler otomatik çekilebilir.

## ✅ Adım 2: trafik koruma düzeltmeleri + dile göre site haritaları (28.12.2026)
- `sitemap.xml` artık dizin. Alt haritalar: `sitemap-en.xml` (58), `sitemap-pl.xml` (57), `sitemap-de.xml` (56), `sitemap-ro.xml` (57), `sitemap-ru.xml` (57).
- `/pl/what-are-screwless-…`: canlıdaki Almanca içerik, H1 ve H2'ler aynı adreste geri kondu. Sayfa dili "de", hreflang kümesinde Almanca sürüm olarak tanımlı.
  - `/de/` kopyası geçici olarak noindex.
  - Lehçe çeviri `seo-content/drafts/pl-screwless.html` dosyasında saklanıyor.
  - Ayarlar `tools/page_lang.py` içinde.
- `/pl/our-history`: eski H2 "KLINIKA AKDENIZ DENTAL" geri kondu.
- Canlıyla karşılaştırma: tık alan 85 EN/PL sayfasının 81'i birebir aynı. Kalan 4 fark bilinçli: b1 "Tooh" yazım düzeltmesi, pl/all-on-4 Rusça H2, pl/blog "BLOGS", dental-finance alt bilgi başlıkları.
- Sayfa durum listesi: `seo-content/gsc_page_status.csv`. EN 58 sayfanın 58'i KORU. PL 27 KORU, 30 SERBEST. H1/H2 geliştirmesi sadece SERBEST sayfalarda yapılacak.

## ✅ Adım 3: test sitesinde Google'daki adreslerin otomatik kontrolü (28.12.2026)
- `tools/preview_check.py`, rapor `seo-content/preview_check_report.md`.
- 218 farklı adres kontrol edildi: tık alan adreslerde sorun yok. Site haritasındaki 285 adresin hepsi 200 dönüyor ve canonical doğru.
- 13 adres 404 veriyor, hepsi 0 tık. Bunlardan 3'ü canlıda hâlâ açılıyor:
  - `/can-enamel-regrow`: canlıya 29.11'de, bizim kopyadan sonra eklenmiş yeni blog yazısı. 28 günde 1.351 gösterim, ortalama sıra 6,5.
  - `images/blog/what-is-e-max-veneer.jpg`, `images/after-img-01.jpg`
- ✅ 28.12.2026: `/can-enamel-regrow` (canlıdaki içerik, başlıklar ve schema birebir, menü/alt bilgi yeni şablondan), blog listesindeki kartı ve 2 görsel eklendi.
- Açık soru (acil değil): eski yazım hatalı adresler (/what-is-b1-tooth-shade vb.) doğru sayfalara yönlendirilsin mi?

## ⏸️ Screwless sayfasını Almanca adrese taşıma (canlıya geçişten 4–6 hafta sonra)
**Durum:** Canlıya geçiş oturunca yapılacak (kullanıcı kararı, 28.12.2026).
- `/pl/what-are-screwless-…` → `/de/what-are-screwless-…` kalıcı (301) yönlendirme.
- `/de/` sayfasındaki noindex kaldırılır. `tools/page_lang.py` içindeki istisna silinir.
- Lehçe çeviri yeni bir Lehçe adresle yayınlanır.
- Taşımadan sonra Search Console'da 4 hafta izlenir.

## ⏸️ Diğer dillerde benzer içerik karışıklıkları (düşük trafik, sonra bakılacak)
- `de/how-long-after-dental-implants-can-i-eat-normally` (25 tık): canlıda B1 diş rengi başlıkları var.
- `de/our-history` ve `ro/our-history`: pl/our-history'deki gibi eski H2 başlığı H1'e dönüşmüş.

## Doktor sayfaları (28.12.2026)
- [x] 1. tur yayında: 42 sayfa (pl 6, de 12, ro 12, ru 12) + `pl/ayse-boharali` unvan düzeltmesi. Araç: `tools/doctor_profiles.py --lang …`
- [ ] 2. tur: Google'da görünen 17 sayfaya (12 İngilizce + 5 Lehçe) ve `pl/ayse-boharali` sayfasına bilgi tablosu. 4 Ocak karşılaştırması temizse ve onayla; önce az görünen 4 İngilizce sayfa
- [ ] Klinikten: Duygu Kolay Toklu, Funda Özen, Mehmet Büyüktarakçı diplomalarındaki tam ibare; eksik mezuniyet yılları (Özen, Büyüktarakçı, Kaçmaz)
- [ ] Klinikten: diller, oda üyeliği, doktorun kendi cümlesi (mesaj metni `seo-content/drafts/2026-12-doktor-sayfalari-taslagi.html` içinde)
- [ ] Mustafa Akça 5 sayfayı gerçekten kontrol etti mi, hangi tarihte? Etmediyse `reviewedBy` kaldırılacak
- [ ] 4 Trustpilot yorumu (5 doktor) açılıp doğrulanırsa doktor sayfalarına link

## Sprint 1: hız, breadcrumb, doktor onayı (28.12.2026)
- [x] Başlık arka planı webp (308 KB → 29 KB), ana sayfa slider'ının yeri baştan ayrılıyor (kayma 0,267 → 0)
- [x] 225 sayfaya breadcrumb verisi: `tools/breadcrumbs.py` (yeni sayfa eklenince tekrar çalıştırılır)
- [x] 5 İngilizce sayfada kontrol eden doktor: Mehmet Onur Merey (kullanıcı onayladı)
- Telefonlar: +90 507 ve +90 541 ikisi de aktif, Romence +44 kalıyor (kullanıcı kararı). Dokunulmaz.
- Not: `rebuild_links.py` site haritası tarihlerini git tarihinden alır; bir sonraki çalıştırmada Sprint 1'deki görünmez değişiklikler yüzünden tüm tarihler 28.12 olur. Yalnızca değişen sayfaların tarihini bırak.
- [x] Görünen breadcrumb metni düzeltildi (kullanıcı onayladı, 28.12): de/services, de/zirconium-crowns, de|pl|ro/all-on-4-dental-implants-abroad, pl|ro/how-long-after-dental-implants-can-i-eat-normally
- [x] JivoChat (iki kod) ve terapimedya.com izleme kodu: bilinen partnerler, kullanıcı kararıyla KALIYOR. Kaldırma, değiştirme.
- [x] terapimedya.com izleme kodu 5 reklam sayfasına da eklendi (`tools/ads_landing.py`, kullanıcı istedi, 30.12.2026).

## akdenizdental.pl bağlantısı (28.12.2026)

- pl/contact-us → akdenizdental.pl/kontakt ve pl/our-history → akdenizdental.pl/o-nas (birer cümle, kullanıcı onaylı).
- [ ] 4 Ocak kontrolünde bu iki sayfaya ve marka/"opinie"/"cennik" aramalarına ayrıca bak.
- [ ] 4–6 hafta sonra: pl/faq → akdenizdental.pl/dane/cennik-kliniki linki değerlendirilecek (onayla).
- Tedavi, fiyat ve yorum sayfalarından .pl'ye link verme: iki site aynı aramalarda çıkıyor.
- Lehçe fiyat rehberi .com'da yayınlanmamalı, beklemede: .pl'de aynı konu var (/koszt, /dane/cennik-kliniki).
- .pl'deki 30.09.2026 fiyat listesi RO/EN/DE rehberlerini doldurabilir: önce kullanıcı onayı.

## Fiyat düzeltme (29.12.2026, yayınlandı)

- [x] 24 sayfa, 77 metin .pl fiyat listesiyle aynı (kullanıcı onayladı; fiyatlar bütün ülkeler için geçerli). Geri alma verisi: `seo-content/drafts/2026-12-fiyat-duzeltme.json` (old/new/count).
- [ ] 4 Ocak kontrolünde bu 24 sayfaya ayrı bak: fiyat değişikliği trafik karşılaştırmasını etkileyebilir.
- [x] Kullanıcı onayladı (29.12.2026): All-on-6 fiyatına geçici protez dahil. DE/PL/RO cümleleri olduğu gibi kalıyor.

## WhatsApp danışman hatları (29.12.2026)

- Her dilin WhatsApp düğmeleri kendi danışmanına gider, hazır mesaj isimle başlar (292 sayfa): EN Elif 905412483562, PL Joanna 905077054049 (31.12.2026 kullanıcı kararı: .com Lehçe sayfalarda WhatsApp ve telefon doğrudan Joanna; akdenizdental.pl 905353998999 kalır), RU Aliman 905549874049, RO Sorina 905412483530, DE Dilek 905074524049. Kaynak: kullanıcının kart görüntüleri; Joanna'nın numarası akdenizdental.pl'den, kullanıcı onayladı.
- Normal telefon (tel:) linkleri ve görünen numaralar değişmedi.
- [x] Farklı hatta giden 4 düğme sorusu bununla kapandı.
- [x] Yayınlandı (29.12.2026, 9a145af), numaraları kullanıcı doğruladı. 292 sayfa canlıda kontrol edildi.
- [ ] Her danışmana kendi dilindeki sayfadan bir deneme mesajı (kullanıcı).

## Site sağlık testi ve puanı (29.12.2026)

- [x] Araç: `python3 tools/smoke_score.py site --live --drafts` (yalnızca okur; rapor `seo-content/smoke/report.html`, geçmiş `history.json`). İlk ölçüm 92,3/100, sonuç KALDI (1 kritik hata).
- [x] pl/what-are-screwless-… (Almanca metin) WhatsApp düğmesi Joanna'dan Dilek'e çevrildi (kullanıcı onayladı, 29.12.2026). Sayfanın TAMAMI Almanca (lang="de"): Almanca menü, alt bölüm ve 507 785 40 49 numarası DOĞRU, Lehçeye çevirme.
- [x] Doktor onayı, trafik almayan 86 sayfa (DE/PL/RO/RU): görünür satır + `reviewedBy`. Araç: `tools/doctor_review.py`. İmplant ve cerrahi Mehmet Onur Merey, estetik/zirkonyum/E-max/planlama Mustafa Akça. İmzalı onaylar klinikte kâğıt olarak saklanıyor (kullanıcı beyanı, 29.12.2026).
- [ ] Doktor onayı, trafik alan 68 sayfa (4 konunun İngilizceleri dahil): 4 Ocak karşılaştırmasından sonra, onayla.
- [x] 4 konunun doktoru belli oldu (kullanıcı, 29.12.2026): gum-contouring Akça; kill-tooth-pain, pain-in-cheekbone, sinus-infection Merey. Trafik almayan 16 sayfaya eklendi.
- [ ] İmza tarihleri gelirse `lastReviewed` eklenir (tarih uydurulmaz).
- [x] Telefonda yana taşma: trafik almayan 32 sayfa düzeltildi (29.12.2026, kullanıcı onayladı). Yalnızca 480 px altı stil: `<style id="ad-mobile-fit">`. 360 ve 390 px'te taşma 0.
- [x] Telefonda yana taşma: 37 sayfa düzeltildi (31.12.2026, kullanıcı onayı; `tools/mobile_fit.py site`, liste `seo-content/mobile_fit.json`). 320/360/390/430 px'te taşma 0, bilgisayar görünümü aynı. pl/usuwanie-implantow-zebowych yeni kısa H1 ile kendiliğinden düzeldi.
- [ ] Düşük öncelik: 56 sayfa yalnız 320 px'lik çok eski telefonlarda 1-40 px taşıyor (daha çok hekim sayfaları ve RU/DE yazıları).
- [ ] Dış tıbbi kaynak: 131 yazı, trafik almayanlardan başlanır.
- [ ] Trafik alan sayfalardaki küçük eksikler 4 Ocak karşılaştırmasından sonra, onayla.
- [x] `tools/phone_name_fixes.py` artık danışman hatlarına dokunmuyor.

## Sprint 2 (28.12.2026 başladı)
- [x] Trafik almayan 28 yazıya (7 konu × 4 dil) cümle içi tedavi linki; 24'üne kısa bir cümle eklendi
- [x] Yanlış dile veya kendine giden metin içi linkler düzeltildi (DE/PL/RO/RU), RU bir bozuk kaynak linki
- [x] EN how-long-after-dental-implants-can-i-eat-normally: bozuk kaynak linki düzeltildi (kullanıcı onayladı)
- [x] Romence fiyat rehberi yayına alındı (29.12.2026, kullanıcı istedi): ro/pret-implant-dentar-turcia. Araç: `tools/price_guide.py`. 8 trafik almayan RO yazısından link veriyor, site haritası ve llms.txt'de var.
- [ ] RO rehberi: Search Console'da dizine ekleme isteği (kullanıcı). 4 Ocak'tan sonra, onayla: ro/blog kartı, ro/dental-implants, ro/all-on-4, ro/all-on-6 sayfalarından link. ro/dental-implants ile birlikte izlenecek.
- [x] RO rehberini Dr. Mehmet Onur Merey okuyup imzaladı (kullanıcı, 29.12.2026), onay satırı eklendi. İmza tarihi gelirse `lastReviewed` eklenir.
- [ ] EN rehberi 2–3 hafta sonra (önce EN all-on-6 kalış süresi düzeltmesi onayı), ardından DE. PL .com'da yayınlanmaz.
- [x] İngilizce all-on-6 sayfasındaki kalış süresi 3 + 4/5 gece olarak düzeltildi (29.12.2026).
  - PL taslağı hazır (fiyatlar boş): `seo-content/drafts/2026-12-pl-implant-fiyat-rehberi.html`. "Cena" aramalarında veri yok, en son yayınlanmalı; pl/dental-implants, pl/all-on-4, pl/all-on-6 ile aynı aramalara yakın, yayından sonra izlenmeli.
  - DE taslağı hazır: `seo-content/drafts/2026-12-de-implant-fiyat-rehberi.html`. de/dental-implants, de/all-on-4, de/all-on-6 ile aynı aramalara yakın, yayından sonra izlenmeli.
  - EN taslağı hazır: `seo-content/drafts/2026-12-en-implant-fiyat-rehberi.html`. Para birimi euro; dental-implants, all-on-4, all-on-6 ile aynı aramalara yakın, yayından sonra izlenmeli.
  - RO taslağı hazır: `seo-content/drafts/2026-12-ro-implant-fiyat-rehberi.html`. Yeni sayfa ro/dental-implants ile aynı aramayı hedefliyor ("implant dentar turcia preturi"); yayından sonra ikisi birlikte izlenmeli.

## Lehçe tedavi sayfaları (2026-12-29, Google Ads verisine göre)
- [x] 1. adım: pl/dental-implants ve pl/e-max (başlık, açıklama, H1, H2, fiyat ve ziyaret metni). Kullanıcı onayladı. 3–4 hafta sonra Search Console'da bak (önce: 12 tıklama sıra 17; 21 tıklama sıra 18, 16 ay).
- [x] 2. adım, 4 Ocak'tan sonra ve onayla. H1: all-on-4 "All-on-4 w Antalyi w Turcji: cała szczęka na 4 implantach" (şimdiki H1 all-on-4-dental-implants-abroad ile aynı); all-on-6 "All-on-6 w Antalyi w Turcji: cała szczęka na 6 implantach"; zirconium-crowns "Korony cyrkonowe w Antalyi w Turcji: cena i przebieg leczenia"; hollywood-smile "Hollywood Smile w Turcji: metamorfoza uśmiechu w Antalyi". İngiltere karşılaştırmaları ve "Скачать" kelimesi de. → all-on-4, all-on-6, zirconium-crowns H1'leri 31.12.2026–01.01.2027'de onaylı listedeki metinlerle yayınlandı. Kalan: hollywood-smile H1 (fiyat onayıyla), İngiltere karşılaştırmaları (öncelik tablosu 13).
- [x] 2. adımın taslağı hazır: `seo-content/drafts/2026-12-pl-4-sayfa-taslagi.html`. Yayın sırası: hollywood-smile, zirconium-crowns, 2–3 hafta sonra all-on-4, all-on-6.
- [ ] Doktor: kron ve licówki kaç yıl dayanır? (zirconium-crowns 5–10 yıl, hollywood-smile 10–15 ve 5–10 yıl diyor)
- .pl sitesi "w Turcji – cena 2026" aramalarını hedefler, .com/pl başlıkları "Antalya" ile ayrışır.
- [ ] Kullanıcı: reklamda Osstem 450 € (sitelerde 300 €); akdenizdental.pl/implanty "3 noce i 5 nocy" (onaylı bilgi 3 + 4 gece); Joanna Lehçe metinleri okusun.

## İngilizce implant reklam sayfası (2026-12-29, taslak)
- [x] Taslak: `seo-content/drafts/2026-12-en-implant-reklam-sayfasi.html`, Türkçesi `...-turkce.html`. Önerilen adres `/dental-implants-offer`, noindex, site haritası ve menü dışında, robots.txt ile engellenmez.
- [ ] Yayından önce: gizlilik politikası sayfası (sitede hiç yok), form deneme gönderimi, form (`/thank-you`) ve WhatsApp dönüşümünün reklam hesabında sayılması.
- [ ] Kullanıcı: reklamda Osstem 450 € → 300 €; All-on-4 ve All-on-6 reklamlarını kendi sayfalarına yönlendirmek; yayın onayı.

## Romence ana sayfa, yapay zekâ görünürlüğü (2026-12-29, taslak)
- [x] Taslak: `seo-content/drafts/2026-12-ro-ana-sayfa-aeo-taslagi.html` (4 yeni bölüm, mevcut metinler aynı). Article etiketi eklenmez; "Dentist" klinik etiketi zaten var.
- [ ] Dr. Merey okuyup onaylasın, isterse kendi sözünü versin. Kullanıcı üç araştırma linkini açıp rakamları doğrulasın.
- [ ] 4 Ocak'tan sonra ve onayla yayın: `site/ro/index.html` (bölümler, `dateModified`, `reviewedBy`), sitemap-ro lastmod, llms.txt. Sonra context.dev aracını kullanıcı çalıştırır (önce 60/100).

## Ortak raporu (2026-12-29)
- [x] `seo-content/reports/2026-12-ortaklar-seo-raporu.pdf` ve `.html`: yapı 94, yapay zekâ hazırlığı 92, E-E-A-T 56, 18 aya kadar tahmin.
- [ ] Nisan 2027: 3. ay raporu, tahmin ile gerçek sonucu karşılaştır (beklenen 1.500/ay).
- [ ] Semrush/OpenSEO kredisi gelince rakip ve yapay zekâ görünürlüğü ölçümünü ekle. Sayfa hızını PageSpeed ile ölç.
- [ ] Küçük teknik: `site/css/base.css` olmayan `slider-typography.css` dosyasını istiyor (404).

## Yasal sayfalar (2026-12-29, taslak)
- [x] `seo-content/drafts/2026-12-gizlilik-politikasi-taslagi.html` (EN + Türkçe özet) ve `2026-12-yasal-sayfalar-raporu.html`.
- [x] Güncel yetki belgesi (no 2026007015610080000435199, 24.02.2026) 5 our-history sayfasında (#authorization) ve 293 alt bölümde. ST-3227 eski belgeydi, kullanılmıyor.
- [ ] Avukata: gizlilik metninde "Akdeniz Dental Consultancy UK Ltd" (finansman sayfası alt bölümünde yazıyor) rolü, İngiltere temsilcisi olabilir mi?
- [ ] Kullanıcı: belgedeki karekodu okutup turkiye.gov.tr doğrulamasını görsün.
- [ ] Avukat onayı + sarı yerler (unvan, MERSIS, süreler, temsilci). Politika, çerez kutusu ve form onayı AYNI GÜN yayınlanır.
- [ ] Onayla: Yandex webvisor kapat. Formspark sağlık verisine izin vermiyor, form hizmeti kararı.
- [ ] Klinik: hasta fotoğrafı/yorum onayları (Ek-1), öncesi-sonrası tarihleri. Reklam yöneticisi: Türkiye hedef dışı mı?
- [ ] Sonra: künye, garanti, iptal-iade, tıbbi uyarı, şikâyet sayfaları. JivoChat ve Terapi Medya kalır.

## ✅ Güven ve uzmanlık (E-E-A-T) güçlendirme (29.12.2026, yayınlandı)
Kendi ölçütümüz (Google puanı değil): 59 → **75**. Site sağlık puanı 94,0 → 95,5.
- [x] Dr. Merey yayınları (5 dil), doktor eğitim etiketleri (8 İngilizce sayfa), PL doktor sözleri (2), resmî kayıt linkleri (Hakkımızda, 5 dil).
- [x] Yeni sayfa `/editorial-policy` (5 dil) ve alt bölüm linki: `tools/trust_pages.py`. Yapay zekâ kullanımı açıkça yazıldı.
- [x] 94 yazıya "Kaynaklar" (14 → 108 / 146): `tools/add_sources.py`, liste `seo-content/sources.json`. Başlık ve özetler aramayla kontrol edildi, makalelerin tamamı okunmadı.
- [ ] Doktorlar yeni "Kaynaklar" bölümlerine baksın (onaydan sonra eklendi).
- [ ] Hekim soruları (7 cümle): `seo-content/drafts/2027-01-hekim-sorulari.html`. Bisfosfonat ve %6 sınırı daha önce düzeltilmiş. Cevaptan sonra ayrı onayla düzeltilir.
- [ ] Teyit: makaledeki "Merey S. E." Dr. Selen Elif Merey mi; Dr. Merey uzmanlık belgesi ve tarihi; EN "leading authority" ifadesi.
- [ ] Kullanıcı: AVESİS (uzmanlık bitişi 2023, fotoğraf), doktorunubil.com, antalyadishekimleri.com, yereldoktorlar.com, LinkedIn.
- [ ] akdenizdental.pl belge numarası yanlış (`lib/credentials.ts`): doğrusu 2026007015610080000435199.
- [ ] 4 Ocak'tan sonra, onayla: trafik alan 38 yazıya kaynak.

## Yeni tedavi sayfaları (29.12.2026)
- [x] 5 konu x 5 dil = 25 sayfa: full-mouth-dental-implants, full-mouth-rehabilitation, dental-bridges, sedation-dentistry, bone-graft-sinus-lift. Metin: `seo-content/treatments/<dil>.txt`, kurucu: `tools/treatment_pages.py`
- [x] Tedavi menüsüne 4 link eklendi (kemik ekleme sayfası menüde yok, yazıların içinden link alıyor)
- [ ] Doktor okuması: Dr. Merey (implant, sedasyon, kemik), Dr. Akça (rehabilitasyon, köprü). Onay satırı ancak ondan sonra
- [x] Sedasyon 400 € karşılığında uygulanıyor (klinik teyidi 29.12.2026)
- [x] Klinik teyidi (29.12.2026): köprü = kron başına 150 €, kron paketleri 2.800/3.350/3.600 €
- [ ] Search Console'da yeni adresler için dizine ekleme isteği
- Dental Crowns / Dental Veneers / Smile Makeover sayfası açılmadı: zirconium-crowns, e-max ve hollywood-smile ile çakışır
- [x] Kron paketleri (16/20/24) sayfası yayınlandı (29.12.2026), menüde yok. Taslak:, `seo-content/drafts/crown-packages/`, adres zirconia-crown-packages. Dr. Akça okuması bekliyor (diş dağılımı, 5 gece)

## H1 / H2 iyileştirmesi (2026-12-29, taslak)
- [x] Skor: `python3 tools/heading_score.py`, rakip başlıkları `seo-content/competitor_headings_2026-12.json`. Taslak: `seo-content/drafts/2027-01-h1-h2-taslagi.html`, metinler `seo-content/drafts/h2-bolumleri/`.
- [ ] Doktor okusun (Dr. Merey: implant, All-on-4/6; Dr. Akça: zirkonyum, E-max).
- [ ] 4 Ocak'tan sonra ve onayla: 1) 9 sayfaya H2 bölümleri; 2) de/index H1, 3 hafta sonra pl, ro, ru; 3) H2'den 3 hafta sonra DE/RU title'lar.
- [x] de/all-on-6: ilk ziyaret 3 gece, ikinci 4 veya 5 gece olarak düzeltildi (29.12.2026, kullanıcı onayı).
- [x] EN, RO ve PL all-on-6 sayfalarındaki gece sayıları da düzeltildi (29.12.2026, kullanıcı onayı).

## Yapay zekâ görünürlüğü (GEO) planı (29.12.2026)

- [x] "Klinik nasıl seçilir" sayfası taslağı, 5 dil + Türkçe: `seo-content/drafts/choose-clinic/`, okuma sayfası `seo-content/drafts/2027-01-klinik-secimi-taslagi.html`. Yayında değil.
- [x] Titanyum bar bölümü taslağı: `seo-content/drafts/titanium-bar/`. Fiyat bekliyor.
- [x] İngilizce fiyat rehberi taslağına İngiltere karşılaştırması (Whito, 4 Aralık 2026, 103 klinik; GDC soru listesi).
- [x] Ölçüm listesi: `seo-content/ai_prompts_baseline.md`.
- [ ] Titanyum bar fiyatı, tek ve iki çene (kullanıcı).
- [x] Dr. Merey riskler ve eve dönüş bölümünü okudu, onayladı (kullanıcı bildirdi, 29.12.2026). Onay satırı DE, PL, RO, RU sayfalarına eklendi (kullanıcı istedi, 29.12.2026).
- [ ] Dr. Merey: titanyum bar bölümü (kullanıcı).
- [x] Klinik seçimi sayfası 5 dilde yayın: `/how-to-choose-a-dental-clinic-in-turkey` (kullanıcı onayı, 29.12.2026). Lehçe sayfayı 4 Ocak kontrolünde akdenizdental.pl `/jak-wybrac-klinike` ile karşılaştır.
- [ ] Search Console: 5 yeni adres için dizin isteği (kullanıcı).
- [ ] NightWatch: hangi benzer taksit soruları çıkarılacak ya da paket büyüyecek mi (kullanıcı).

## Adresleri kendi diline çevirme (29.12.2026, kullanıcı istedi)

- [x] 265 yabancı dil adresi listelendi: `seo-content/drafts/2026-12-adres-listesi.html`, eşleme `seo-content/url_slugs_native.json`.

- Trafik alan 71 adres değişmez. Bundan sonra yeni sayfa adresi baştan kendi dilinde açılır.
- [x] 128 adres (32 yeni sayfa + 96 çeviri yazı) kendi diline çevrildi, eski adresler 301 ile yönleniyor (kullanıcı onayı, 29.12.2026). Araç: `tools/native_slugs.py`, eşleme `tools/page_lang.py` (slug_of = ortak İngilizce anahtar, native = gerçek adres).
- [x] 1. GRUP YAYINLANDI (31.12.2026, kullanıcı onayı): 21 adres kendi diline çevrildi (RO 9, RU 9, DE 2, PL 1), eski adresler 301/308 ile yönleniyor (202 yönlendirme). Liste: `url_slugs_native.json` "old_group1". Eski site haritası ve Search Console verisi eski adresle birlikte okunmalı. 2. grup (12 adres): 3-4 hafta sonra, ayrı onayla.
- [x] 5 H1 düzeltildi (31.12.2026, kullanıcı onayı): ru/hollywood-smile → "Голливудская улыбка в Турции, Анталья"; ru/lechenie → "Лечение зубов в Турции, Анталья"; pl/services → "Leczenie zębów w Antalyi w Turcji"; ro/tratamente → "Tratamente dentare în Antalya, Turcia"; pl/usuwanie-implantow-zebowych → "Czy implant zęba można usunąć? Usuwanie implantów zębowych". ru/lechenie: 6 bozuk cümle yeniden yazıldı. [ ] Aliman okusun.
- [ ] İngilizce adresli 52 sayfa, YENİ denetim (30.12.2026): `seo-content/url-audit-2027-01/` (rapor.html, url_denetimi.csv, yonlendirme_haritasi.csv), araç `tools/url_audit.py`. 21 (1. grup), 12 (2. grup, 3-4 hafta sonra), 14 korunur, 5 ayrı karar. Her grup için ayrı onay şart. 4 Ocak verisi gelince aracı yeni veriyle tekrar çalıştır.
- Kural: korunan sayfa = yılda en az 50 tıklama veya 5.000 gösterim. "Kayıt yok" sıfır sayılmaz.
- GEÇERSİZ: `drafts/2027-01-eski-sayfa-adresleri.html` ve `url_slugs_native_old_pages.json` (de ve ro b1-tooth-shade yanlışlıkla "kayıt yok" yazıyordu).
- [x] Takım sayfası H1: dört dilde "en iyi" ifadesi ve RU yazım hatası düzeltildi (kullanıcı onayı, 29.12.2026).
- [x] Blog ana sayfası H1 (EN, DE, PL, RO) ve ana sayfa/hakkımızda doktor resmi yazıları (5 dil): "en iyi" kaldırıldı (kullanıcı onayı, 29.12.2026).
- [x] Eksik dişler yazısı (5 dil): başlık, H1, resim yazısı, kart ve iç linklerde "en iyi" yerine "seçenekler" (kullanıcı onayı, 29.12.2026). İngilizce sayfanın 16 ayda 7 tıklaması var, 4 Ocak kontrolünde bakılacak.
- [x] Eksik dişler yazısı: metin, Google açıklaması, kapak yazısı ve paylaşım resimlerinde "en iyi" kaldırıldı (29.12.2026, 5 dil).
- [x] Alt bölümdeki "superior technology" (EN) ve "najwyższej technologii" (PL) "modern teknoloji" oldu (kullanıcı onayı, 29.12.2026).
- [x] All-on-6: "en yeni teknoloji / en iyi tedavi" cümlesi EN, DE, PL, RO düzeltildi (kullanıcı onayı, 29.12.2026).

## Yayın kuralı (29.12.2026)
- Aynı dalda birden fazla oturum çalışıyor. Her yayından HEMEN önce `git pull --ff-only` yapılır, uzak dalın son SHA değeri okunur ve yalnızca o yayınlanır. Yarım kalmış bir işe dönünce de aynısı yapılır. Daha eski bir SHA yayınlanırsa diğer oturumun değişiklikleri canlıdan silinir (29.12.2026 15:55 UTC, 5 reklam sayfası yaklaşık 4 dakika kapalı kaldı).
- [x] Romence fiyat ve WhatsApp kutuları (`tools/ro_cta.py`): 38 sayfada yayında (kullanıcı onayı, 29.12.2026). Kaldırmak için ro-cta işaretleri arasını silmek yeter. 4 Ocak kontrolünde 7 trafikli sayfaya bakılacak. PR 2 artık gereksiz.
- [x] EN/DE/PL/RU 24 tedavi sayfasına fiyat ve WhatsApp kutusu (31.12.2026, kullanıcı onayı; `tools/treatment_cta.py site`, metinler `seo-content/treatment_cta.json`). Her mesajda sayfa kodu var (ör. DE-A4). Üst resmin telefonda uzaması bu 24 sayfada ve Romence 6 sayfada düzeltildi. Kaldırmak için `cta:start`–`cta:end` işaretleri arası silinir.
- [ ] Hollywood Smile sayfalarının metnindeki 2.500–4.800 € aralığını klinik doğrulayacak; kutuya yazılmadı.
- [x] Resmi telefonda uzayan diğer 9 sayfa da düzeltildi (31.12.2026, kullanıcı onayı): PL/RO/DE b1-tooth-shade, implant çıkarma, all-on-4-dental-implants-abroad. Aynı araç: `tools/treatment_cta.py site`.

## Reklam sayfaları: güven eklemeleri (29.12.2026, yayın: kullanıcı onayı 29.12.2026)
- [x] 5 lp sayfasına: koordinatör (RU Aliman, RO Sorina), klinik fotoğrafları, Google puanı (5,0 / 1259, 29.12.2026), kendi dilinde Google yorum alıntıları; RU sayfalara ödeme bilgisi.
- [x] Sorina'nın yeni net fotoğrafı eklendi (kullanıcı gönderdi, 30.12.2026); arkadaki yarım kalan tabela yazısı düz duvar yapıldı, yüze dokunulmadı.
- [x] RU lamine ve RO klinik reklam sayfalarında hero görseli ana sayfadaki gülüş görseli oldu, öncesi/sonrası hemen altına indi (kullanıcı onayladı, 30.12.2026). Görseldeki kişi hasta diye yazılmaz. Mesaj sayısına göre değerlendirilecek.
- [ ] Aliman'ın orijinal fotoğrafı ve iki koordinatörün fotoğraf kullanım onayları.
- [ ] Google puanı elle yazıldı: ayda bir güncelle.
- [x] Lead maddeleri (29.12.2026): "telefon fotoğrafı yeter", fiyat altında 3 hazır cevap düğmesi, RO İmplant başlığı 450 € (kaplamalı), hazır mesajda sayfa kodu (RU-IMP, RU-KOR, RU-VIN, RO-IMP, RO-CLI), sonuçların altında ek düğme.
- [ ] Bekleyen bilgi: RU Lamine otelli paket fiyatı ve garanti; koordinatör cevap saatleri. "Beni arayın" formu gizlilik metninden sonra.
- [ ] RO İmplant reklam metninde 300 € geçiyorsa "fără coroană" olduğu belli olsun veya 450 € yapılsın.
- [x] 30.12.2026: 36 İngilizce sayfada iki kez yazılmış hreflang etiketleri temizlendi (`tools/dedupe_hreflang.py`, 40 etiket, Screaming Frog uyarısı). 4 Ocak sonrası: `pl/our-history` sayfasına H1.
- [x] 30.12.2026: `vercel.json` içine X-Content-Type-Options, Referrer-Policy ve iki PDF için canonical başlığı eklendi (kullanıcı onayı). CSP ve X-Frame-Options bilerek eklenmedi (JivoChat, reklam ölçümü, Yandex kayıtları).
- [x] 30.12.2026 Hız 1. adım (`tools/speed_step1.py`, 333 sayfa, kullanıcı onayı): yazı tipleri `site/fonts/google/` altından, eski iki jQuery 1.11.1 ve Cloudflare sayacı kaldırıldı, ana sayfalarda doğru görsel önde, Elfsight kutusu yaklaşınca yükleniyor. Yerel ölçüm (yavaş 4G): ilk görüntü 3,0 → 1,4 sn, ana yazı 7,4 → 7,2 sn. `base.css` veya `slider-typography.css` değişirse `?v=` numarası artırılır. Yeni sayfa eklenince araç tekrar çalıştırılır.
- [x] Hız 2. adım: ana sayfa üst görselini slayt programı (rs6) olmadan kur, önce yan yana önizleme, sonra ayrı onay. Ana yazının geç gelmesinin asıl nedeni bu. ÖNİZLEME HAZIR (30.12, `seo-content/drafts/2026-12-ana-gorsel-onizleme.jpg`): `python3 tools/hero_static.py site` ile uygulanır; kopyada 2 dil x 10 ekran, 5 dil x 2 ekran denendi, fark 1 pikselin altında, yavaş telefonda 7,1 → 2,2 sn. 30.12.2026 yayınlandı (kullanıcı onayı). Ayrı konu: EN/PL/DE telefonda yazı fotoğrafın üstünde zor okunuyor, RO/RU'daki beyaz geçiş eklenebilir.
- [x] 30.12.2026 Hız 3. adım (`tools/near_view.py`, kullanıcı onayı): Elfsight 261, reCAPTCHA 257 sayfadan kaldırıldı (o sayfalarda kutuları yoktu); kalan 11 sayfada `js/near-view.js` ziyaretçi yaklaşınca yüklüyor. PageSpeed mobil: 59 → 76 (2. adım sonrası). `js/near-view.js` değişirse 7 günlük önbelleği hesaba kat.
- [x] 30.12.2026 `llms.txt` (kullanıcı onayı): temel bilgiler, 5 öncelikli tedavi, 8 hasta sorusu, tedavi/klinik sayfalarına beş dilde özet, 5 hekimin uzmanlığı, güncelleme tarihi. Metinler `seo-content/llms_summaries.json`, araç `tools/build_llms.py`: bir rakam bağlantılı sayfada yoksa dosyayı yazmaz. **Fiyat değişince JSON'u ve `updated` tarihini de güncelle, aracı çalıştır.** `llms-full.txt` bilerek yapılmadı.
- [ ] 4 Ocak'tan sonra, onayla: All-on-4 / All-on-6 karşılaştırması (önce taslak; ayrı sayfa mı bölüm mü veriye göre).
- [x] 30.12.2026 PageSpeed mobil 86 (önceki test 96), plan onaylı: 5 ana sayfada yorum kartlarındaki iç içe bağlantılar ayrıldı, 20 önce-sonra fotoğrafına 640 px boy ve gerçek `sizes`, bayrak/WhatsApp/logo dosyaları aynı adreste küçültüldü, 4 dilde sosyal medya bağlantılarına ad.
- [x] 30.12.2026 14:55 PageSpeed mobil (EN ana sayfa): hız 90, erişilebilirlik 93, SEO 100. Gerçek ziyaretçi CLS 0,28 (28 günlük, çoğu eski site); 25 Ocak'ta tekrar bak.
- [ ] ÖNEMLİ JivoChat (30.12, JivoChat sunucusundan kontrol): beş dil kodu da silinmiş (`isDeleted:true`: EN rFQ5P23ADe, DE ou4qmgALgh, PL 4qTTIlcVKj, RO dNpOc9pQiG, RU DZXXbPCdBf; 332 sayfa). Ortak `4rX5NV9hTP` (333 sayfa) her denemede 504 zaman aşımı. Sohbet kutusu büyük olasılıkla hiçbir sayfada çıkmıyor. Tarayıcı testi (canlı 6 sayfa, telefon görünümü): kutu hiçbirinde yok. Deney: silinmiş kod önce çalışınca ikinci kod hiç başlamıyor (`jivo_magic_var`); yani ortak kod düzelse bile dil kodları kaldırılmalı. Kullanıcı panelden/destekten çalışan kodu gönderecek; onaysız dokunma. **Karar (kullanıcı, 30.12.2026): şimdilik kalsın; kullanıcı istemeden yeniden sorma.**
- [x] GA4 `G-5F4T38S98Z` hem sayfada hem GTM-KP2W6K3 üzerinden yükleniyor: çift sayım olabilir. Kullanıcı GTM etiket listesini gönderecek. → BİTTİ: eski etiket 31.12.2026'da 358 sayfadan kaldırıldı, kalan G-NK1EXH5999.
- [ ] 25 Ocak 2027: gerçek ziyaretçi verisi (28 gün) tamamen yeni siteye geçer; kayma 0,28 düşmüş mü bak (eski slider kayması 0,267 idi). Yüksekse önce yorum kutusuna bak.
- [ ] 4 Ocak'tan sonra, önizleme ve onayla: 12 CSS dosyasını azaltma, yazı rengi kontrastı, slider noktalarının dokunma alanı.

## Ana sayfa AEO metinleri: YAYINDA (30.12.2026, kullanıcı "hemen yayınla" dedi)
- [x] Taslak: `seo-content/drafts/2027-01-ana-sayfa-aeo-taslagi.html`; metinler `seo-content/drafts/home-aeo/texts.py`; araç `tools/home_aeo.py <site> <yayın günü>`.
- [x] 30.12.2026 beş ana sayfada yayınlandı. 4 Ocak karşılaştırmasında 5 ana sayfaya ayrı bak: metin, H1 (4 dil) ve ara başlıklar bu tarihte değişti. Trafik düşerse geri dönüş: bu commit'i geri al.
- [ ] Dr. Merey ve Dr. Akça'dan birer gerçek cümle (hekim adına metin yazılmaz).
- Bilerek yapılmayan: 2.000 kelime, 75–300 kelimelik bölümler (kullanıcı ana sayfada uzun metin istemiyor; derin içerik Bilgi Merkezi'ne).

## Bilgi Merkezi (Knowledge Hub): plan onaylı, taslaklar okunuyor
- [x] 30.12.2026: 68 konu, 327 sayfa, 1.662 soru sınıflandırıldı (`seo-content/hub/topics.json`), plan: `seo-content/drafts/2027-01-bilgi-merkezi-plani.html`. Öneri: 1.725 değil 46 yeni sayfa (5 merkez + 41 rehber), eski adresler değişmez.
- [x] 30.12.2026: kullanıcı planı onayladı ("Taslaklara başla"). Taslaklar: `seo-content/drafts/2027-01-bilgi-merkezi-taslaklari.html` (merkez sayfası, All-on-4/6, "Turkey teeth", koordinatör mesajı). Kaynak metinler `seo-content/drafts/hub/`; merkez önizlemesi `tools/guide_hub.py <klasör> en|tr` (site/ içine yazmaz).
- [ ] Kullanıcı: taslak düzeltmeleri; Dr. Merey (All-on-4/6) ve Dr. Akça ("Turkey teeth") okuması; koordinatör soruları; Search Console'da "all on 4 vs all on 6" sorgusunun hangi sayfaya geldiği (ayrı sayfa mı bölüm mü).
- [ ] Yayın 4 Ocak karşılaştırmasından sonra, grup grup onayla. Yayından önce: iki rehberin 4 dile çevirisi, kapak görselleri, planlanan satırların merkezden çıkarılması.
- [ ] Çelişki: `all-on-6` (EN) köprü için "12–14 teeth" diyor, onaylı bilgi çene başına 12 kron. Trafik alan sayfa, onayla düzeltilecek.

## llms.txt ve bilgi tutarlılığı (30.12.2026, taslak, YAYINLANMADI)
- [x] Tarama ve taslak: `seo-content/drafts/2027-01-bilgi-tutarliligi.html`, `seo-content/drafts/llms-2027-01/` (yeni `llms_summaries.json` + `llms.txt`)
- [x] İyileşme süresi (kullanıcı, 30.12): implant genelde 3–4 ay (genç ~3, ileri yaş ~4), önce büyük kemik eklemesi varsa ~6 ay
- [x] YAYINLANDI (30.12.2026): `tools/healing_time.py` (36 sayfa, 16 trafik) + `llms-2027-01` taslağı; tablo `seo-content/drafts/2027-01-iyilesme-suresi.html`
- [ ] Dr. Onur Merey: "ilk 6 ay yumuşak gıda" (how-long-do-all-on-4…, 5 dil), All-on-6 diş sayısı
- [ ] Klinik: garanti kapsamı ve istisnaları; tek implant üstü kron ömür boyu mu 5 yıl mı (`ro/pret-implant-dentar-turcia` farklı); Hollywood Smile fiyatı
- [ ] Cevaplardan sonra, ayrı onayla: taslağı `seo-content/llms_summaries.json` üzerine al, `tools/build_llms.py site`; trafik sayfalarındaki süre cümleleri
- [ ] İngiltere All-on-4 fiyatı iki sayfada farklı (`all-on-4`, `all-on-4-dental-implants-abroad`), kaynak yok
- [ ] 4 Ocak trafik karşılaştırması: süre düzeltilen 36 sayfa ayrı tablo (commit `c16e995`, geri alma: revert). IndexNow 30.12'de yeniden çalıştırıldı, başarılı.

## Sıralama çalışması: 5 arama (30.12.2026)
- [x] YAYINLANDI (`4a410b5`): EN ana sayfa (ifade geri geldi, H2 "Our dental clinic in Antalya"), PL ana sayfa ("Zęby w Turcji, Antalya" bölümü), ro/pret-implant-dentar-turcia (title, H1), ro/dental-implants (H1, açıklama, %95 iddiası çıktı).
- [ ] Başlangıç (28 gün, 9.12.2026): zęby w turcji antalya 16,96; implant dentar turcia preturi 7,94; dental clinic in antalya 20,88; implant dentar turcia 8,86; antalya dental 26,42. 4 Ocak ilk bakış, asıl karşılaştırma Ocak sonu.
- [ ] Kullanıcının tablosunun "..." sonrası satırları bekleniyor.

## Eski yazılardan başvuru sayfası (30.12.2026)
- [x] YAYINLANDI (30.12.2026, commit `0d83889`, geri alma: revert + yeni dağıtım): inlay-onlay-vs-crown ve veneers-vs-crowns tam düzen; b1-tooth-shade ve emax-veneers-pros-and-cons yalnız kutular. Hekim satırı YOK.
- [x] YAYINLANDI (30.12.2026, `25cfbde`, yalnız kutu; metin, başlık, tarih aynı): vidasız implant EN-SCR, B1 PL-B1 / RO-B1 / DE-B1. Kayıt `boxes.json`
- [x] Vidasız implant ve çekim sonrası ağız kokusu: yeni tam metin + Dr. Merey hekim satırı yayına alındı (30.12.2026; kullanıcı "Dr. Merey bugün okudu" diye onayladı). Metin `pages2.json`
- [x] Kaplama/kron ve inley/onley/kron: Dr. Merey hekim satırı eklendi (30.12.2026; kullanıcı: "İkisini Dr. Merey okudu")
- [x] Kırık NHS 111 Wales kaynağı 4 ağız kokusu yazısından (PL, RO, DE, RU) ve `sources.json` içinden çıktı (30.12.2026)
- [x] B1 yeşil düğme testi: mesaj Elif'e ulaşıyor (kullanıcı, 30.12.2026)
- [x] B1 PL YAYINLANDI (31.12.2026, kullanıcı onayı, 4 Ocak beklenmedi), Dr. Akça satırıyla. Başlık, açıklama, H1 ve adres aynı. Karşılaştırma tabanı (Search Console): 1–16 Ara günde 3,5 tık / 254 gösterim / sıra 2,7; 17–27 Ara 1,0 / 119 / 3,0. 14 ve 28 Ocak'ta bak; 17–27 Aralık'a göre iki hafta %20'den fazla düşerse kullanıcıya sor, bu commit'i geri al.
- [x] B1 RO/DE YAYINLANDI (01.01.2027, kullanıcı onayı, PL sonucu beklenmedi), Dr. Akça satırıyla. Başlık, açıklama, H1 ve adres aynı. Karşılaştırma tabanı (Search Console), 17–27 Aralık günlük: RO 0,8 tık / 47 gösterim / sıra 8,8; DE 0,6 / 58 / 10,7. 1–16 Aralık: RO 1,8 / 100 / 6,1; DE 1,0 / 108 / 8,2. 14 ve 28 Ocak'ta PL ile birlikte bak; az veri, gösterim ve sıra esas. Kötüyse kullanıcıya sor, bu commit'i geri al.
- [x] Yanlış dilde kalan yazılar düzeltildi (30.12.2026): 8 PL sayfa (indirme düğmesi, 4'ünde menü adları), 10 DE sayfa ("Не Gerne"). Başlık, metin, tarih aynı.
- [x] İkinci dil taraması, beş dil (30.12.2026): düğmeler, menü ("Fly Ticket", "E max Veneers", "Home"), hekim sayfası "Klinik", FAQ "Dentiq", resim açıklamaları, bayrak adları. PL B1'deki 6 İngilizce paragraf bilerek kaldı: 4 Ocak sonrası yeni metinle silinir. Vidasız implantın PL adresindeki Almanca metin ayrı iş.
- [ ] Tam metin bekleyenler (ayrı onayla, 14 Ocak B1 sonucundan sonra): İngilizce B1 ve E-max. İngilizce B1 karşılaştırma sayfası, önce değişmesin.
- [x] 4 İngilizce sayfa: inlay-onlay-vs-crown, b1-tooth-shade, emax-veneers-pros-and-cons, veneers-vs-crowns. Metin `seo-content/drafts/lead-2027-01/pages.json`, araç `tools/lead_page.py KLASÖR TARİH --only ...`, okuma dosyası `taslak-ve-hekim-okumasi.html`
- [ ] Dr. Akça okusun; onaydan sonra yalnız o sayfa için `--reviewed`. Klinik: inley/onley yapılıyor mu, fiyatı? (tabloda şimdilik "Ask us")
- [ ] B1 ve E-max'ta hekim satırı yeni metinle, metni okuyan hekimin adıyla gelir.
- [ ] 4 Ocak karşılaştırması: 4 sayfa ayrı tablo; EN-INL, EN-VVC, EN-B1, EN-EMX kodlu mesaj sayısı. Tıklama 2 hafta %20'den fazla düşerse kullanıcıya bildir.
- [x] Yayında: gerçek tarih, `python3 tools/build_llms.py site`, WhatsApp test mesajı. Sonra: vidasız implant, ağız kokusu, B1'in PL/RO/DE sayfaları → BİTTİ: vidasız, ağız kokusu ve B1 PL/RO/DE yayında.

## Reklam sayfaları tek kalıp (30.12.2026, taslak, yayınlanmadı)
- [x] 8 reklam sayfası ölçüldü ve puanlandı: `seo-content/drafts/lp-2027-01/rapor.html`. Tek kalıp aracı `tools/lp_unified.py` (yalnız önizleme yazar), örnek `seo-content/drafts/lp-2027-01/uk-all-on-6.html`.
- [ ] GTM-KP2W6K3: WhatsApp dönüşümü (xO4ZCMmclMIYEOihx9Ao) hem gtm.click hem gtm.linkClick ile çalışıyor, tek dokunuş 2 dönüşüm gönderiyor. "Tüm Öğeler" tetikleyicisi çıkarılacak (reklam yöneticisi).
- [x] 30.12.2026: iki UK sayfası yeni kalıpla yazıldı, sayım açık (`python3 tools/lp_unified.py --site`, kullanıcı onayı, £ fiyatlar onaylı). GTM çift sayımı düzelene kadar WhatsApp burada da 2 kez bildirilir.
- [ ] Klinik: All-on-4 iki çene £ fiyatı (sayfada "Ask Elif"), video ve fotoğraf izinleri, Elif fotoğrafı.
- [ ] Onayla: RO/RU 6 sayfada form yukarı, RU lamine sayfasına form.
- [x] 30.12.2026: Kullanıcı onayladı ("önerilerin tamamını uygula"): 6 RO/RU + 2 UK sayfası ortak kalıpla yayında (`tools/lp_unified.py --site`, `tools/lp_local.py site`). Alt çubuk ilk ekranda; WhatsApp dönüşümü bu 8 sayfada bir kez sayılır (tıklama hedefi iç span, GTM "All Elements" adresi görmez); G-5F4T38S98Z ilk dokunuşta ya da 3 sn sonra yüklenir; terapimedya 8 sayfada.
- [ ] GTM'de "All Elements" tetikleyicisi yine kaldırılmalı (sitenin diğer sayfaları). DİKKAT: "Just Links" kalmalı, yoksa bu 8 sayfada hiç sayılmaz.
- [ ] (All-on-4 iki çene £5,000, kullanıcı 30.12.2026, eklendi) Klinikten: RU lamine otelli paket + garanti, Elif fotoğrafı. 13 Ocak: form + WhatsApp toplamını öncekiyle karşılaştır.

## Romence ana sayfaya Romence yorumlar (31.12.2026)
- [x] `site/ro/index.html` yorum bölümünün başına 4 Romence Google yorum alıntısı (reklam sayfalarındakiyle aynı metin ve isimler); İngilizce yorumlar arkasında duruyor. Kullanıcı isteği. Geri alma: bu commit'i revert + yeni dağıtım. 4 Ocak karşılaştırmasında ro ana sayfada bu tarihi not et.

## Fiyatlı başlıklar (title) — 31.12.2026, YAYINLANDI (kullanıcı: "4 Ocak'ı beklemeyelim")
4 Ocak karşılaştırmasında bu 7 sayfaya AYRI bak. Yalnız `<title>`, `og:title`, `twitter:title`; H1, H2, metin, tarih aynı. Sonra `python3 tools/build_llms.py site`.
- [x] ro/all-on-6 → `Implanturi All-on-6 în Antalya, Turcia: de la 4.000 €`
- [x] pl/all-on-6 → `Implanty All-on-6 w Antalyi w Turcji – cena od 4000 €`
- [x] pl/all-on-4 → `Implanty All-on-4 w Antalyi w Turcji – cena od 3500 €`
- [x] pl/zirconium-crowns → `Korony cyrkonowe w Antalyi w Turcji – cena od 150 €`
- [x] de/all-on-6 → `All-on-6 Zahnimplantate in Antalya, Türkei: ab 4.000 €`
- [x] de/all-on-4 → `All-on-4 Zahnimplantate in Antalya, Türkei: ab 3.500 €`
- [x] de/zirconium-crowns → `Zirkonkrone in Antalya, Türkei: Kosten ab 150 €`
- Önce (3 ay, 9 Aralık'a kadar): 27.488 gösterim, 299 tıklama, %1,09. 3–4 hafta sonra bak; tıklama 2 hafta %20'den fazla düşerse onayla geri al.
- [ ] 2. grup, ilk grubun sonucundan sonra: pain-in-cheekbone-and-teeth → `Pain in Cheekbone and Teeth: Causes, When to See a Dentist`; bad-breath-after-tooth-extraction → `Bad Breath After Tooth Extraction: Causes, How Long It Lasts`; de/b1-tooth-shade (B1 çalışmasıyla) → `B1 Zahnfarbe: Unterschied zu A1 und A2 auf der VITA-Skala`
- [x] zirconium-crowns → `Zirconium Crown Antalya, Turkey: Cost from €150 | Dental Clinic` (31.12.2026, kullanıcı onayı). Eski: `Zirconium Crown Antalya, Save-up-to %70 Dental Clinic Turkey` (188 tıklama / 3 ay). 4 Ocak'ta ayrı bak.
- veneers-vs-crowns ve inlay-onlay-vs-crown başlıklarına dokunma: içerik 30.12'de yenilendi, gösterimin %35–51'i yapay zekâ cevabı.

## Lehçe ana sayfaya Lehçe yorumlar (31.12.2026)
- [x] `site/pl/index.html` yorum bölümünün başına 4 Lehçe Google yorum alıntısı (Janusz Czyz, Monika Zadrozna, Rafał Kłaptocz, Weronika Pallach; Google profilinden birebir). İngilizce yorumlar arkasında duruyor. Kullanıcı onayı. Geri alma: bu commit'i revert + yeni dağıtım. 4 Ocak karşılaştırmasında pl ana sayfada bu tarihi not et.

## Yeni dil pilotu (31.12.2026)
- Karar: önce Felemenkçe (6 sayfa), sonuç iyi çıkarsa Fransızca (6 sayfa). Ülkeye özel sigorta/vergi rehberleri iptal.
- [x] Felemenkçe 6 sayfanın taslağı: `seo-content/drafts/2027-01-felemenkce-pilot.html` (yayında değil)
- [x] Kullanıcı 31.12.2026'da metinlerin okunduğunu yazdı ve yayınlanmasını istedi; 6 sayfa `tools/pilot_pages.py` ile üretildi. NZa 2027 puan değeri (7,729160536) resmî Staatscourant belgesiyle doğrulandı; yalnız J057 (450,71) ikincil kaynaktan
- [x] 5 ana sayfanın dil menüsüne NL satırı eklendi (31.12.2026)
- [ ] Ayrı onay: hekim satırı (hangi hekim okudu?)
- [ ] Yayından 90 gün sonra: tıklama ve NL- kodlu WhatsApp mesajları; büyüt / durdur kararı
- [x] Felemenkçe WhatsApp mesajlarına Elif İngilizce yanıt verecek (+90 541 248 35 62); hazır mesajlar `nl-pilot-2027-01/whatsapp.json`
- [x] Portekizce (Portekiz) 6 sayfanın taslağı: `seo-content/drafts/2027-01-portekizce-pilot.html` (yayında değil)
- [x] Portekizce 6 sayfa ve menülere PT 31.12.2026'da yayın onayı aldı ("Okundu yayınla"); temsilci Thuani +90 501 692 07 49, Portekizce ve İspanyolca; fiyatlar ConsultaDentária.pt sayfasından doğrulandı
- [ ] Portekizce: 90 gün sonra tıklama ve PT- kodlu mesajlar.
- [x] İspanyolca (İspanya) 6 sayfanın taslağı: `seo-content/drafts/2027-01-ispanyolca-pilot.html` (yayında değil); temsilci Thuani; fiyatlar 31.12.2026'da dentometro.es sayfasından doğrulandı
- [x] İspanyolca 6 sayfa ve menülere ES 31.12.2026'da yayın onayı aldı ("Okundu yayınla")
- [ ] İspanyolca: 90 gün sonra tıklama ve ES- kodlu mesajlar
- [x] 5 ana sayfada telefon menüsünün üstüne binen üst görsel yazısı düzeltildi; PT ve ES WhatsApp mesajlarına "ne göndermem gerekiyor?" sorusu eklendi (31.12.2026, onaylı)
- [x] Telefonda dil düğmesi 56 sayfada görünür yapıldı (31.12.2026, onaylı); araç: `tools/phone_lang_button.py`

## SEO, GEO ve AEO denetimi (31.12.2026)
- [x] Rapor: `seo-content/drafts/2027-01-seo-geo-denetim.html` (359 sayfa; sitede değişiklik yok)
- [x] A grubu yayınlandı (31.12.2026, kullanıcı onayı): llms.txt (354 bağlantı); site haritasında 105 tarih (`tools/sitemap_lastmod.py`); PL çalışma günü 65, "Kontakt" 65, RU "воскресенье" 66, RO "Vineri –" 67, tek adres biçimi 274 sayfa; `site/404.html` (`tools/page_404.py`, 8 dil, WhatsApp kodu "XX-404"); 96 px simge, `favicon.ico`, `apple-touch-icon.png`; 6 sayfada SSS verisi; can-enamel-regrow için 3 iç link
- [x] B grubuna eklendi: ru/faq ve de/faq'te "İngilizce konuşan hastalar" sorusu (metin hatası; ru/faq'te cevap Rusça konuşanları anlatıyor), RU alt bilgide gün aralarındaki boşluk → SSS soruları 31.12.2026'da düzeldi. Kalan: RU alt bilgide gün aralarındaki boşluk (öncelik 17).
- [ ] B grubu, 4 Ocak sonrası ve AYRI ONAYLA: tedavi sayfalarına doğrudan cevap girişi; yüzdeli başarı iddiaları (18 sayfa); hekim satırı (33 trafik sayfasının 4'ünde var); 19 sayfada uzun H2; pl/all-on-4 ile pl/all-on-4-dental-implants-abroad (%83 aynı)
- [ ] Kullanıcı: Google Ads'te hatalı son URL `/uk/all-on-6https://akdenizdental.com/ro/lp-implant` (30.12 akşamından beri AdsBot 12 kez 404 aldı); Trustpilot, Google ve Facebook'ta aynı ad ve adres; WhatClinic ve Bookimed koşulları
- llms-full.txt: şimdilik açılmayacak (öneri); kanıtlanmış etkisi yok

## İkinci derin denetim (31.12.2026)
- [x] `seo-content/drafts/2027-01-denetim-2/`: `rapor.html`, `denetim-2.xlsx` (18 sayfa), `bulgular.csv`, `sayfa_envanteri.csv`, `is_listesi.csv`, `soru_firsatlari.csv`. Sitede değişiklik yok. Puan 67/100.
- YANLIŞ ÇIKTI, YAPMA: pl/all-on-4 ile pl/all-on-4-dental-implants-abroad birleştirme. İkincisi Google yapay zekâ özetlerinde en çok atıf alan Lehçe sayfa; yalnız metin ayrıştırılacak.
- KORU: /dental-finance-turkey (İngiltere taksit sorularında yapay zekâ atıfı alıyor).
- [x] YAYINLANDI (31.12.2026, kullanıcı onayı): A2-03 gizli hekim kaydı 5 sayfadan silindi (şemada 111 = görünen 111); A2-21 Meta pikseli eşitlendi; A2-19 ru/faq ve de/faq sorusu düzeltildi
- [x] YAYINLANDI (31.12.2026, kullanıcı onayı): pl/faq sorusu ve cevabı Lehçe konuşan hastaya göre; ro/faq cevabı düzeltildi
- [ ] KULLANICI (GA4 seçimi ve Search Console erişimi bitti): Google Ads adresi (A2-02); Trustpilot'taki olumsuz yorumlara cevap (A2-05)
- [x] YAYINLANDI (31.12.2026, kullanıcı onayı, 4 Ocak beklenmedi): kaydırıcı dosyaları (rs6, rbtools, rslider 261 sayfa; rs6.css 332 sayfa) kaldırıldı, title-bg.webp önden çağrısı 253 sayfaya eklendi. 332 sayfa telefon ve masaüstünde öğe öğe karşılaştırıldı, fark 0. Geri alma: bu commit'i revert et.
- NOT: ana sayfa önce-sonra fotoğrafları zaten geç yükleniyor (loading="lazy", 480/640 px); denetimdeki A2-23 kök nedeni yanlıştı, küçültmek netliği düşürür, yapılmadı.
- [x] YAYINLANDI (31.12.2026, kullanıcı onayı): eski GA4 kodu G-5F4T38S98Z 358 sayfadan ve iki reklam sayfası aracından kaldırıldı. Aktif hesap G-NK1EXH5999 (GTM-KP2W6K3 içinden). Ziyaret, WhatsApp, telefon, form ve Google Ads kayıtları 7 sayfada önce/sonra test edildi, aynı. Taksit tıklaması (finance_apply_click) artık G-NK1EXH5999'a gidiyor.
- [x] Search Console bağlantısı açık: site_url `https://akdenizdental.com/` (sc-domain DEĞİL).
- [ ] KULLANICI: GA4'te aynı bağlantı hesabına Görüntüleyici izni (mülk listesinde akdenizdental.com yok)
- [ ] Hız, kalan: tek CSS dosyası (ayrı test)
- [ ] 4 Ocak sonrası: All-on-6 iç bağlantı; `sitemap_lastmod.py` dateModified'ı da yazsın (155 sayfa)

## Search Console ilk okuma (31.12.2026, veri 29 Aralık'a kadar)
- Günlük ortalama tık / gösterim / sıra: 1–16 Ara 43,4 / 7.780 / 9,1; 17–27 Ara 21,2 / 4.769 / 12,6; 28–29 Ara (yeni site) 26,5 / 4.618 / 11,7. Geçen yıl aynı dönem: 68,1 / 8.422, sonra 42,2 / 7.378.
- Düşüş 17 Aralık'ta, siteye geçişten 11 gün önce başladı. Google Aralık çekirdek güncellemesi 2–18 Aralık (yalnız arama sonucundan, kaynak sayfa açılamadı). En çok kaybeden: inlay-onlay-vs-crown, b1-tooth-shade, pl/b1-tooth-shade, veneers-vs-crowns, hydrogen-peroxide.
- 4 Ocak karşılaştırmasında temel dönem 17–27 Aralık alınmalı; 1–16 Aralık ile kıyaslamak yanlış alarm verir.
- YAPAY TIKLAMA: 31 Eki, 1, 2, 12, 13 Kas 2026'da masaüstünden yaklaşık 2.076 fazla tık (sıra 17–28, tıklama oranı %60–100; Türkiye, Almanya, Polonya). 3 aylık dışa aktarımın %33'ü. Ticari kümelerin eski tık sayıları (All-on-4 410, implant Antalya 351 vb.) şişkin; temiz dönem 14 Kas – 16 Ara: All-on-4 2, All-on-6 2, implant Antalya 28.
- DÜZELTME: denetimdeki "zigoma" aramaları implant değil, elmacık kemiği ağrısı (pain-in-cheekbone-and-teeth). Zigoma implantı için arama talebi kanıtı yok.
- "implant dentar turcia" aramalarında Google ro/all-on-6 sayfasını gösteriyor (2.080 gösterim, sıra 9). Romence implant başlıkları planlanırken dikkate al.

## Fiyat kutuları, 25 tedavi sayfası (31.12.2026)
- [x] YAYINLANDI (kullanıcı onayı): EN, DE, PL, RU altışar sayfa ve ro/pachete-coroane-zirconiu. Metinler `seo-content/treatment_cta.json`, araç `tools/treatment_cta.py`. Yalnız kutu; metin, başlık, H1, H2 ve tarih aynı. Kutudaki her fiyat aynı sayfada da yazıyor.
- WhatsApp kodları: FULL (tam çene implant), REHAB (rehabilitasyon), SED (sedasyon), BRI (köprü), BONE (kemik/sinüs), PAK (kron paketi); önünde dil: EN-, DE-, PL-, RU-, RO-PAK.
- /dental-finance-turkey BİLEREK dışarıda: fiyatı yok, teklif formu var, yapay zekâ atıfı alıyor. Denetimdeki "26" sayısı bu sayfayı yanlışlıkla tedavi sayfası saymıştı.

## 35 başlık ve H1 metni (kullanıcı onayladı, 31.12.2026)
- [x] Metinler `seo-content/titles_2027-01.json`, araç `tools/apply_titles.py`. Kopyada denendi: 24 + 4 sayfa, 84 ekran denemesinde sorun 0.
- [x] Dil okuması: koordinatörler (Joanna, Dilek, Sorina, Aliman) okudu, düzeltme yok (kullanıcı bildirdi, 31.12.2026). Bekletilecek satır yok.
- [x] 31 metin (`jan4`, 24 sayfa) YAYINLANDI 31.12.2026: kullanıcı 4 Ocak'ı beklememeyi istedi. 4 Ocak karşılaştırmasında bu 24 sayfayı ayrı göster (grup `change_groups.json` içinde). Geri alma: "31 approved titles" commit'i.
- [x] Kalan 4 H1 (`jan29`: de/all-on-4, pl/all-on-4, pl/all-on-6, pl/zirconium-crowns) YAYINLANDI 31.12.2026, kullanıcı 29 Ocak'ı beklememeyi istedi. Google başlıkları da aynı gün değişti: etkileri ayrı ölçülemez, birlikte bak.
- Durdurma: 28 Aralık sonrası günlük tıklama 17–27 Aralık ortalamasının (21,2) %20'den fazla altındaysa; koordinatör düzeltme isterse o satır bekler; hedef sayfa değiştiyse araç zaten yazmaz.
- Listede yok, ileride: how-many-times-can-a-crown-be-replaced Google başlığında boşluk eksik ("replaced?| Akdeniz").
