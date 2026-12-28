# Yapılacaklar (TODO)

Durum etiketleri: ⏸️ Beklemede · ⏳ Devam ediyor · ✅ Tamam

---

## ⏳ Canlıya alma: DNS kayıtlarının Cloudflare'de Vercel'e aktarılması
**28.12.2026:**
- Vercel yayın sürümü güncellendi: dpl_AGwxEqs8sKuK8Lfht4xtmFkezfcs, commit 5365fa3.
- Yayın sürümünde Google'daki 218 adres test edildi. Açılmayan 10 adres canlı sitede de açılmıyor.
- Not: DNS Squarespace'te değil, Cloudflare'de (ad sunucuları denver/vera.ns.cloudflare.com).
- Sıradaki adım: kullanıcı Cloudflare DNS kayıtlarının ekran görüntüsünü gönderecek.
**Durum:** Beklemede (kullanıcı kararıyla ertelendi — henüz canlıya alınmayacak)
**Eklenme:** 2026-11-27

Vercel tarafı hazır, sadece DNS değişikliği bekliyor. Bu adım yapılana kadar akdenizdental.com eski sunucuda (Plesk + Cloudflare) çalışmaya devam eder.

### Hazır olanlar
- Vercel projesi: `akdenizdentalcom` (team: tortilla), production deploy READY
- Domainler projeye eklendi ve doğrulandı: `akdenizdental.com` (ana) ve `www.akdenizdental.com` (→ ana domaine 308 yönlendirme)
- DNS değişmediği sürece bunların canlı siteye etkisi yok

### Yapılacak adımlar (Cloudflare → akdenizdental.com → DNS → Records)
1. Değişiklikten önce mevcut DNS kayıtlarının ekran görüntüsünü al (geri dönüş için).
2. `@` (akdenizdental.com) **A** kaydı → `76.76.21.21` (fazla A kayıtları silinir, tek kayıt). Proxy: **DNS only** (gri bulut).
3. `www` → **CNAME** `cname.vercel-dns.com`. Proxy: **DNS only**.
4. **MX / TXT / mail kayıtlarına dokunulmaz** (info@akdenizdental.com e-postaları).
5. Kaydet; 5–30 dk içinde yayılır.

### Geçiş sonrası kontrol listesi
- [ ] SSL sertifikası aktif (https)
- [ ] Eski URL'ler: `/dental-implants.html` → `/dental-implants`, `/ru/index` 200, eski görsel adresleri → `images/treatments/...` (301)
- [ ] Form gönderimi → 5 dilde teşekkür sayfası
- [ ] reCAPTCHA canlı domainde hatasız görünüyor ("Invalid domain for site key" yok) ve form gönderimi kabul ediliyor. Site anahtarı akdenizdental.com için tanımlı; test adresi (vercel.app) listede olmadığı için testte hata vermesi normal. Gerekirse Google reCAPTCHA admin → Domains listesine domain eklenir.
- [ ] JivoChat, WhatsApp butonu, GA4/GTM, Meta Pixel, Yandex Metrika çalışıyor
- [ ] 5 dilde örnek sayfalar masaüstü + mobil (Playwright)
- [ ] `python3 tools/site_report.py site`, `tools/hreflang_audit.py`, `tools/image_audit.py` temiz
- [ ] Search Console: sitemap.xml gönderimi + kritik sayfaların indekslenmesi (mülke erişim gerekli)
- [ ] Eski sunucu 1–2 hafta yedek olarak açık kalır, sonra kapatılır

### Geri dönüş
Cloudflare'de eski A kayıtlarını (ekran görüntüsündeki) geri koymak yeterli.

---

## ⏸️ PR'ı main'e birleştirme
**Durum:** Beklemede — production şu an `claude/peaceful-curie-uwnz7e` dalından yayında. Canlıya alma kararıyla birlikte değerlendirilecek.
PR: https://github.com/digiroiio-lgtm/akdenizdentalcom/pull/1

## ⏸️ Search Console erişimi
**Durum:** Beklemede — bağlı hesabın akdenizdental.com mülküne erişimi yok. Erişim verilince sitemap gönderimi, indeksleme ve 7 günlük hata raporu.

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
