# H1/H2 skorları: Semrush arama hacmine göre (Aralık 2026)

## Yöntem
- Kapsam: 10 ana sayfa × 5 dil.
- Veri: Semrush, aylık arama hacmi. Veritabanları: EN için uk, diğerleri için de, pl, ro, ru.
- H1 puanı (%60): H1'deki terimin hacmi ÷ o konudaki en çok aranan terimin hacmi.
- H2 puanı (%40): yüksek hacimli eklerin (fiyat, öncesi-sonrası, ne kadar dayanır, vs) ve anahtar terimin H2'lerde bulunması. Bu puan tahmindir.

## Puanlar

| Dil | H1 önce | H1 sonra | H2 önce | H2 sonra | Toplam önce | Toplam sonra |
|---|---|---|---|---|---|---|
| EN | 86 | 98 | 75 | 75 | 82 | 89 |
| DE | 81 | 94 | 45 | 55 | 67 | 78 |
| RU | 83 | 97 | 40 | 55 | 66 | 80 |
| PL | 75 | 91 | 45 | 55 | 63 | 77 |
| RO | 60 | 86 | 45 | 50 | 54 | 72 |

## H1 değişiklikleri

| Sayfa | Eski terim (hacim) | Yeni terim (hacim) |
|---|---|---|
| RU implant | Зубные имплантаты (10) | Имплантация зубов (8.100) + зубные импланты (1.900) |
| RU diş eti | Контурная пластика десны (0) | Гингивопластика (880) + пластика десны (720) |
| RO diş eti | Conturarea gingiilor (0) | Gingivoplastie (140) |
| RO Hollywood | Zâmbet hollywoodian (0) | Hollywood Smile (390) |
| RO implant | Implanturi dentare (1.900) | Implant dentar (9.900) + preț (590) |
| RO zirkonyum | Coroane de zirconiu (140) | Coroane zirconiu (1.600) + preț |
| RO beyazlatma | Albirea dinților (1.000) | Albire dinți (1.900) |
| PL diş eti | Konturowanie dziąseł (10) | Plastyka dziąseł (480) |
| PL Hollywood | Hollywoodzki uśmiech (390) | Hollywood Smile (2.400) + eski terim |
| DE diş eti | Zahnfleischkonturierung (10) | Zahnfleischkorrektur (210) |
| DE zirkonyum | Zirkonkronen (210) | Zirkonkrone (1.000) + Zirkonkronen |
| EN E-max | Emax Laminate Veneers (320) | Emax Veneers (3.600) + eski terim |
| EN zirkonyum | Zirconium Crowns (1.600) | Zirconia Crowns (3.600) + eski terim |

## H2 değişiklikleri
Zayıf sayfalarda içerik ara başlıkları H3'ten H2'ye çevrildi ve anahtar kelime içerecek şekilde yeniden yazıldı. Sayfalar:
- DE: implant, All-on-4
- PL: implant, E-max
- RO: implant
- RU: implant, All-on-6, zirkonyum, E-max

Ayrıca DE ve RO E-max sayfalarında H2 metni düzeltildi.

## Sonraki öneriler (uygulanmadı)
- `<title>` etiketlerine aynı terim değişikliğini uygulamak (örnek: RU implant başlığında hâlâ "Зубные имплантаты" var). Etkisi H1'den daha büyük.
- DE/PL/RO/RU sayfalarına EN'deki gibi yeni bölümler eklemek: "fiyat", "öncesi-sonrası", "ne kadar dayanır". Bunun için yeni metin gerekiyor. H2 hedefi 70+.

Kredi: yaklaşık 3.900 kullanıldı, 14.800 kaldı.

## Title güncellemesi
H1'i değişen 12 sayfanın `<title>`'ı aynı terimlerle güncellendi. Değişiklik og:title, twitter:title ve JSON-LD name alanlarına da uygulandı. EN E-max'ın title'ı zaten "Emax Veneers" olduğu için dokunulmadı.

## Fiyat ve öncesi-sonrası bölümleri
`tools/add_price_ba.py` ile 23 sayfaya (DE/PL/RO/RU × 6 tedavi sayfası) bölüm eklendi. Bölümler SSS'den hemen önce yer alıyor.
- Fiyat H2: yalnızca eksik olan 14 sayfaya eklendi.
- Rakamlar: yalnızca EN sayfalarında zaten yayında olan fiyatlar kullanıldı.
  - All-on-4: 3.500–7.000 € (euro'ya güncellendi).
  - All-on-6: 3.000–5.000 € (euro'ya güncellendi).
  - E-max: 200 £'dan başlıyor.
  - Hollywood: 2.500–4.800 €.
  - Zirkonyum: 230–430 €.
- İmplant sayfaları: rakam verilmedi, kişiye özel plan anlatılıyor.
- Öncesi-sonrası H2: 23 sayfaya eklendi. RO Hollywood sayfasında bu bölüm zaten vardı. Bölümde dil galerisine ve iletişim sayfasına giden butonlar var.
