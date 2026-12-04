# Anahtar kelime optimizasyonu v2: sprint planı

Kalıp: tedavi + ülke/şehir + fiyat. Veri Semrush'tan, Aralık 2026. Ölçüm aracı: `tools/kw_score_v2.py`.

## 1. Semrush neyi doğruladı?

| Dil | Tedavi + ülke | Tedavi + fiyat | Sonuç |
|---|---|---|---|
| EN (UK) | dental implants turkey 4.400; hollywood smile turkey 720; emax veneers turkey 720; all on 4 turkey 590 | **turkey teeth cost 3.600**; dental implants turkey cost 880; veneers turkey cost 590; emax veneers turkey price 390; hollywood smile turkey price 320 | Kalıp **güçlü**: ülke ve fiyat birlikte aranıyor. |
| DE | zahnimplantate türkei 480; veneers türkei 590; zähne türkei 590; zahnersatz türkei 390; hollywood smile türkei 390 | veneers türkei kosten 320; zähne türkei kosten 320; zahnimplantate türkei kosten 170; hollywood smile türkei preis 140 | Kalıp **güçlü**. Fiyat kelimesi olarak "Kosten" kullanılmalı. |
| PL | implanty turcja 210; implanty w turcji 170; licówki turcja 70 | "cena" sorgularında veri yok | Ülke **orta**, fiyat **zayıf**. Asıl hacim yerel terimlerde (implanty zębów 5.400). |
| RO | implant dentar turcia 140; fatete dentare turcia 110 | **implant dentar pret 3.600; fatete dentare pret 3.600**; coroane zirconiu pret 590; albire dinti pret 590 | Fiyat **çok güçlü** ama ülke adı **olmadan** aranıyor. |
| RU | Türkiye ile kombinasyonlar ≈0–30 | **виниры цена 18.100**; отбеливание зубов цена 3.600; циркониевые коронки цена 1.000; all on 4 цена 260 | Fiyat **çok güçlü**, Türkiye kombinasyonu yok denecek kadar az. |

**Strateji:** aynı kalıp her dilde aynı ağırlıkta kullanılmayacak.
- **EN/DE:** "tedavi + Türkiye + fiyat"
- **RO/RU:** "tedavi + fiyat" öne çıkacak, "Türkiye/Antalya" ikinci planda kalacak.
- **PL:** "tedavi + Turcja"; fiyat hafif kullanılacak.

## 2. Yeni skor (v2, 100 puan)

| Bileşen | Puan | Neye bakılıyor |
|---|---|---|
| Title | 25 | tedavi (10) + ülke/şehir (8) + fiyat kelimesi (7) |
| Meta description | 15 | tedavi + ülke + fiyat/rakam + 110–165 karakter |
| H1 | 20 | tedavi (12) + ülke/şehir (8) |
| H2 | 20 | tedavi geçen H2 + ülke geçen H2 + fiyat H2'si |
| Yoğunluk | 20 | ana terim yoğunluğu %0,8–3 aralığında mı; metinde ülke ve fiyat ifadeleri var mı |

**Mevcut ortalama** (10 ana sayfa): EN 81 · DE 81 · PL 82 · RO 82 · RU 80. Ana sayfalar 87–98 arasında; tedavi sayfaları 70–92 arasında.

## 3. Bulunan açıklar

| Açık | Etkilenen sayfalar |
|---|---|
| Title'da fiyat kelimesi yok | 7 fiyat sayfasının çoğu, 5 dilde (şu an yalnızca EN e-max, DE zirkonyum, RO implant ve RO zirkonyum title'ında var) |
| Description'da fiyat veya rakam yok | EN implant, Hollywood, zirkonyum, beyazlatma; DE implant, e-max; PL implant, e-max; RO e-max; RU'da tüm tedavi sayfaları |
| Fiyat H2'si yok | **EN** implant, Hollywood, e-max, beyazlatma; beyazlatma sayfası 5 dilin hepsinde; DE All-on-4/6 ve Hollywood (fiyat bölümü H2 olarak sayılmıyor, kontrol edilecek) |
| Ülke geçen H2 yok | Diş eti ve veneer–kron karşılaştırma sayfaları, 5 dilde |
| İnce içerik, yoğunluk çok yüksek (%6–10) | DE/PL/RO implant ve e-max (~600–870 kelime); RU'da 6 tedavi sayfası (470–1.200 kelime). EN karşılıkları ~3.000 kelime. |
| Description 165 karakteri aşıyor | Yok, hepsi 143–155 aralığında |

## 4. Sprintler

| Sprint | Kapsam | İş | Beklenen skor | Süre |
|---|---|---|---|---|
| **S1: Meta** | 9 sayfa × 5 dil | Title ve description dile göre yeni formülle yeniden yazılır (aşağıdaki şablonlar). Yalnızca yayındaki fiyatlar kullanılır. | 80–82 → **86–88** | ~1 oturum |
| **S2: H2 iskeleti** | 9 sayfa × 5 dil | Her tedavi sayfasında standart H2 seti: fiyat · öncesi-sonrası · ne kadar dayanır · Antalya'da süreç · neden Türkiye. EN'de eksik fiyat H2'leri ve 5 dilde beyazlatma fiyat bölümü eklenir. Karşılaştırma ve diş eti sayfalarına "Antalya/Türkiye" H2'si eklenir. | → **90–92** | ~1–2 oturum |
| **S3: İçerik derinliği + yoğunluk** | İnce 12 sayfa | EN'deki bölümler çevrilerek sayfalar 1.200–1.800 kelimeye çıkarılır. Yoğunluk %1,5–3'e indirilir: eş anlamlılar, tekil/çoğul ve "tedavi/procedure" varyasyonları kullanılır; tekrarlar azaltılır. | → **94–96** | ~2–3 oturum |
| **S4: Fiyat hub'ı + şema** | Yeni sayfa × 5 dil | "Dental prices in Turkey" fiyat listesi sayfası açılır (EN turkey teeth cost 3.600, DE zähne türkei kosten 320, RO "pret", RU "цена"). Tedavi sayfalarından "[tedavi] price in Turkey" anchor'ıyla iç link verilir. JSON-LD'ye `offers`/`priceRange` eklenir. | Skor dışı: trafik ve zengin sonuç | ~2 oturum |

### S1 title şablonları (dile göre)

| Dil | Şablon | Örnek |
|---|---|---|
| EN | [Tedavi] in Turkey: Price from €X \| Antalya | All-on-4 in Turkey: Price from €3,500 \| Antalya |
| DE | [Tedavi] Türkei: Kosten ab X € \| Antalya | All-on-4 Türkei: Kosten ab 3.500 € \| Antalya |
| PL | [Tedavi] w Turcji – cena od X € \| Antalya | Implanty All-on-4 w Turcji – cena od 3500 € |
| RO | [Tedavi]: preț de la X € \| Antalya, Turcia | All-on-4: preț de la 3.500 € \| Antalya, Turcia |
| RU | [Tedavi]: цена от X € \| Анталья, Турция | All-on-4: цена от 3 500 € \| Анталья, Турция |

Fiyatı olmayan sayfalarda rakam yerine "Price/Kosten/Cena/Preț/Цена" kelimesi kullanılır. Bu sayfalar: implant, beyazlatma, diş eti.

## 5. Senden gerekenler

| Konu | Neden |
|---|---|
| İmplant (tek diş), beyazlatma ve diş eti için "…'dan başlayan" fiyat | Bu sayfalarda yayınlanmış fiyat yok; title ve description'a rakam yazamıyorum. Fiyat gelmezse sadece "fiyat" kelimesiyle ilerlerim. |
| Para birimi | Karar verildi: fiyatlar euro (€). E-max "200 £'dan" fiyatının euro karşılığı hâlâ gerekli. |
| Onay | S1 ile başlayayım mı? S1 düşük riskli; sadece title ve description değişiyor. |
