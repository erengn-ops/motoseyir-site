# Sıra takibi — hedef sorgular

Her sorgunun TEK hedef sayfası var; başka sayfa aynı öbeği başlığında/H1'inde taşımaz (kanibalizasyon). Yeni rehber yazısı
bu tablodaki bir sorguyu hedefler (`REHBER-GOREVI.md`). İki haftada bir aynı yöntemle yeniden ölç, sütunları güncelle.

**Ölçüm yöntemi (4–5 Ara 2026):**
- "4 Ara sırası" = Search Console › Performans › son 28 gün (5 Kas – 2 Ara) › sorgu satırının **ortalama konumu** (gösterim).
  Canlı tek bir arama değil; aynı sorguda sayfa günden güne birkaç sıra oynar.
- "Üstteki 3" = Google canlı sonuç sayfası OKUNAMADI: ilk sorguda Google "olağandışı trafik" (HTTP 429) sayfası verdi,
  çözülmedi, Google'a başka sorgu atılmadı. Üsttekiler WebSearch aracından (Google değil, ABD ağırlıklı dizin) ve
  Search Console'dan alındı; bir sonraki ölçümde Google'dan elle bak.
- Search Console 4 Ara: 1.580 sayfa dizinde, 105 sayfa dizinde değil (66'sı kanonik eşi, 33 "keşfedildi", 4 "tarandı", 2 404).
  Dizine girme sorun değil; sorun sıra ve tıklama oranı (28 günde 10.100 gösterim, 93 tıklama, ort. konum 11).

## Tablo

| Sorgu | Niyet | Hedef sayfa | 4 Ara sırası (gösterim) | Üstteki 3 | Yapılan | Sonraki kontrol |
|---|---|---|---|---|---|---|
| kurtbeli geçidi | bilgi | `/gecitler/kurtbeli-gecidi/` | 8,1 (365) | Vikipedi (Kurtbeli), komoot geçit listesi, dangerousroads | 5 Ara: merkeze karayolu mesafesi + "nerede / rakımı kaç / asfalt mı / kışın açık mı" soru başlıkları (FAQPage) | 2026-12-19 |
| kurtbeli geçidi nerede | bilgi | `/gecitler/kurtbeli-gecidi/` | 9,4 (163) | aynı | "Kurtbeli Geçidi nerede?" H3 + ilçe/il merkezinden km | 2026-12-19 |
| dokuzdolambaç geçidi | bilgi | `/gecitler/dokuzdolambac-gecidi/` | 7,1 (167) | ölçülmedi | aynı şablon (bütün TR geçitleri) | 2026-12-19 |
| kızıldağ geçidi | bilgi | `/gecitler/kizildag-gecidi/` | 9,1 (130) | ölçülmedi | aynı şablon | 2026-12-19 |
| tendürek geçidi rakım | bilgi | `/gecitler/tendurek-gecidi/` | 8,5 (92) | Habertürk / CNN Türk kar-tipi haberleri, dangerousroads (2.602 m) | aynı şablon; haberlerdeki "2 bin 644" ile OSM değeri ayrı, sayfada yalnız kaynağı belli değer | 2026-12-19 |
| tendürek geçidi | bilgi + yol durumu | `/gecitler/tendurek-gecidi/` | 11,1 (74) | haber siteleri (kapandı/açıldı) | aynı şablon; kış sorusu KGM'ye yönlendirir | 2026-12-19 |
| sertavul geçidi | bilgi | `/gecitler/sertavul-gecidi/` | 10,3 (41, 2 tık) | ölçülmedi | aynı şablon | 2026-12-19 |
| göğübeli geçidi | bilgi | `/gecitler/gogubeli-gecidi/` | 4,7 (66) | ölçülmedi | aynı şablon | 2026-12-19 |
| türkiye motosiklet rotaları | bilgi | `/rehber/turkiye-motosiklet-rotalari/` | 9,2 (6) | Jolly Tur blog, Wikiloc motosiklet rotaları, Ride Türkiye (332 rota) | — (sayfa 25 Eki'den; gösterim az, bekle) | 2026-12-19 |
| motosiklet navigasyon uygulaması | uygulama | `/` (anasayfa) | 17,7 (3) | App Store (RideScope), Kymco blog (GPS), Garmin/TomTom kılavuzları | hedef anasayfa olarak sabitlendi; karşılaştırma rehberi "karşılaştırma / calimoto alternatifi"ni hedefler | 2026-12-19 |
| calimoto alternatifi | uygulama (karşılaştırma) | `/rehber/motosiklet-navigasyon-uygulamalari-karsilastirma/` | gösterim yok | (EN) alternativeto, appshunter, worldsapps | — | 2026-12-19 |
| motorrad routenplaner | uygulama/araç | `/de/motorrad-rundtour-planen/` | 37,4 (67); `/de/` de aynı sorguya çıkıyor | 5 Ara Bing (DE): Kurviger /de/plan, RideLink routeplanner, calimoto /de/motorrad-routenplaner, Kurvenkönig Tourenplaner, MotoCurves, NBNL, ADAC Maps | 5 Ara: üstteki araç sayfalarının çoğu içeriksiz (30–200 kelime; güç alan adından); tek içerikli rakip NBNL: H1'de "Rundstrecken / Wetter", SSS'de GPX içe/dışa, Wetter+Sperrungen, Handy. Yapılan: ilk cümle "In diesem Motorrad Routenplaner…", "Browser vs App" işlev tablosu (Rundtour, A→B, Kurven, Maut, Wetter, GPX, Offline, Konto), 3 yeni SSS (GPX, Wetter/Sperrungen, Handy); iç bağlantı: DE altbilgi/menü/ekmek "Tourengenerator" → "Motorrad Routenplaner" (~1.650 bağlantı), geçit sayfalarındaki "Motorradtour planen" bağlantı yazısı (190) araca "Motorrad Routenplaner …" oldu; `/de/` başlık/açıklama/eyebrow/SSS-1'den "Routenplaner" çıktı (anasayfada yalnız araca giden bağlantı yazılarında kalıyor) | 2026-12-19 |
| motorrad routenplaner kostenlos | araç | `/de/motorrad-rundtour-planen/` | 31,4 (16) | 5 Ara Bing: RideLink (başlıkta birebir "Motorrad Routenplaner kostenlos"), MotoCurves, Kurviger, NBNL, calimoto | meta açıklama artık "Motorrad Routenplaner kostenlos im Browser…" ile başlıyor (başlık zaten birebir); SSS-1 "Ist dieser Motorrad Routenplaner kostenlos?"; yukarıdaki tablo/SSS | 2026-12-19 |
| motorrad navi app | uygulama | `/de/` | 51,3 (9) | 5 Ara Bing: getmotobit "5 Apps im Vergleich", kurveeins "Motorrad Navi App Test: 9 besten" (~2.000+ kelime, 11 kriter tablosu, SSS: offline, kosten, Navi-App vs Gerät, offroad), alpenmotorrad "Test 2026", kurvo blog | 5 Ara: SERP niyeti KARŞILAŞTIRMA/TEST listesi; anasayfa ürün sayfası. Görev tanımı gereği hedef `/de/` kaldı: açıklama "Motorrad Navi App, …" ile başlıyor, eyebrow "Die Motorrad Navi App", SSS başlığı + SSS-1 "Motorrad Navi App für iPhone und Android", 4 yeni SSS (Navi-App statt Navi-Gerät + Apple titreşim uyarısı, offline (Pro), Sprachansagen im Helm, Route am Computer → Routenplaner). NOT: `/de/ratgeber/motorrad-navi-app-vergleich/` başlığı "Motorrad Navi App Vergleich" SERP biçimine daha uygun; 19 Ara'da hangisi gösterim alıyor bak, karşılaştırma öne çıkıyorsa hedefi oraya çevir | 2026-12-19 |
| motorradtour planen | bilgi | `/de/ratgeber/motorradtour-planen/` | 33,2 (9) | 5 Ara Bing: Kurviger /de/plan, calimoto routenplaner, Kurvenkönig, RideLink, ADAC Motorradtouren, motorradonline Tourenplaner (Bing'de niyet araç ağırlıklı); "… tipps" sorgusunda motorradtest how-to (~3.200 kelime, 6 adım: allein/Gruppe, Reisezeit, Autoreisezug, Strecke, Unterkunft, Packliste), motobit 8 Tipps | 5 Ara: başlık "Motorradtour planen: Tipps und Schritte bis zur Route"; yeni bölümler: Reisezeit/Region (Pass-Saison kaynaklı), Pausen, Maut/Vignette/Fahrverbote tablosu (AT 2026 fiyatları + 18 gün kuralı, CH 2027 vignette, Tirol 95 dB), Mehrtägige Tour/Unterkunft, GPX/Navi'ye aktarma, paket maddesi; 2 SSS (PC'de planlama → Routenplaner, Vignette). Geçit sayfalarında bu öbekle ARACA giden 190 bağlantı kaldırıldı (kanibalizasyon) | 2026-12-19 |
| motorcycle route planner | araç | `/en/motorcycle-route-generator/` | 38 (12) | calimoto, Kurviger, Motobit (App Store) | — | 2026-12-19 |
| motorcycle route planner free | araç | `/en/motorcycle-route-generator/` | 25,9 (12) | calimoto, Kurviger (OSM wiki), Nav-on-Bike | 5 Ara: aynı "harita uygulaması" sorusu (EN) | 2026-12-19 |
| random motorcycle route generator | araç | `/en/motorcycle-route-generator/` | 6,1 (12) | ölçülmedi | — (ilk sayfada; tut) | 2026-12-19 |
| stilfser joch motorrad (schwierigkeitsgrad / anfänger) | bilgi | `/de/ratgeber/stilfser-joch-motorrad/` (5 Ara yayında) | gösterim yok | 5 Ara Bing: motorradonline Tourentipp (~450 kelime, Saison/Anfänger yok), YouTube, Kurvenkönig, motorradhotels-suedtirol, biketrailspfannenstiel "für Anfänger" (~850 kelime; 48 Kehren, früh fahren, Wohnmobile) | yazı: iki rampa tablosu (Kehren, Länge, Höhenunterschied, Steigung max 15/12 %), "Wie schwer…? / für Anfänger? / welche Seite leichter?" başlıkları, Radtag, Sperrungen, Umbrail-Runde, SSS 5. `/de/paesse/stilfser-joch/` (ve EN eşi) başlık/H1'i "Lage, Höhe und Pässe in der Nähe" oldu + yazıya öbekli bağlantı; alpenpaesse yazısından bağlantı | 2026-12-19 |
| motorradtouren alpen | bilgi | `/de/ratgeber/motorradtouren-alpen/` (5 Ara yayında) | gösterim yok | 5 Ara Bing: outdooractive (10 tur, km/Dauer/Hm, ~400 kelime editoryal), tourenfahrer (48 tur listesi, ücretli GPS), motorradalpen (6 tur + Maut/Vignette + Lärm-Fahrverbote), alpen-marathon, kurveneldorado | yazı: 6 tur tablosu (Land, Länge, Pässe, Start), ülke başına bölüm, Saison, Maut/Vignette/Fahrverbote, kendi turunu planlama adımları, SSS 5; üsttekilerde olmayan: her sayının resmî kaynağı, sezon penceresi, Tirol 95 dB. Eksik kalan: üsttekiler GPX/harita gömülü tur veriyor, bizde yok | 2026-12-19 |
| motosiklet rotaları istanbul | bilgi | `/rehber/istanbul-motosiklet-rotalari/` (9 Ara yayında) | gösterim yok | ölçülmedi | 9 Ara: yazı yayında — üç günübirlik rota tablosu (rota uzunluğu + İstanbul'a uzaklık), Şile–Ağva / Sapanca–Kartepe / Abant–Yedigöller bölümleri, Yedigöller kış güzergâhı, DKMP 2026 motosiklet giriş ücreti tablosu, SSS 4; `turkiye-rotalari` yazısına ve köy yolu yazısına bağlantı | 2026-12-23 |
| best motorcycle roads in colorado | bilgi | `/en/guides/best-motorcycle-roads-colorado/` | gösterim yok | ölçülmedi | 2026-12-16: rehber yayında (Trail Ridge Road, Independence Pass, Million Dollar Highway, Mount Blue Sky; NPS + CDOT + Vikipedi; geçit sayfalarına ve `/en/passes/colorado/`'ya iç bağlantı) | 2026-12-30 |
| dolomites motorcycle | bilgi | `/en/guides/dolomites-motorcycle/` | gösterim yok | ölçülmedi | 2026-12-23: rehber yayında (8 geçit tablosu, Sellaronda + 3 tur, 2027 Bike Day kapanışları, Grödner Joch trafik planı, SSS 5; geçit sayfalarına iç bağlantı) | 2027-01-06 |
| dolomiten motorrad | bilgi | `/de/ratgeber/dolomiten-motorrad/` | gösterim yok | ölçülmedi | 2026-12-23: rehber yayında (8 geçit tablosu, Sellaronda + 3 tur, 2027 Bike Day kapanışları, Grödner Joch trafik planı, SSS 5; geçit sayfalarına iç bağlantı) | 2027-01-06 |
| dolomiti in moto | bilgi | `/it/guide/dolomiti-in-moto/` | gösterim yok | ölçülmedi | 2026-12-23: rehber yayında (8 geçit tablosu, Sellaronda + 3 tur, 2027 Bike Day kapanışları, Grödner Joch trafik planı, SSS 5; geçit sayfalarına iç bağlantı) | 2027-01-06 |
| comment choisir un gps moto / quel gps moto choisir | bilgi | `/fr/guides/comment-choisir-gps-moto/` | gösterim yok | ölçülmedi | 2026-12-30: rehber yayında (8 ölçüt, Fransa'daki kulaklık/ekran kuralları tablosu, Apple titreşim uyarısı, ücretsiz/Pro tablosu, SSS 4). Çıplak "gps moto" sorgusunun hedefi `/fr/` anasayfası; yazı oraya bağlantı veriyor | 2027-01-13 |
| picos de europa en moto | bilgi | `/es/guias/rutas-en-moto-picos-de-europa/` | 47,8 (25) | ölçülmedi | — | 2026-12-19 |

## ABD geçitleri (8 Ara 2026 turu)

Konum = Search Console, ABD süzgeci, 8 Kas–5 Ara 2026 ortalama konumu (gösterim). "Üstteki 3" = WebSearch aracı (motoru belirsiz, ABD dizini); Google'a bakılmadı (önceki turda 429). Bütün ABD geçitlerine (295) uygulanan şablon: ilk cümle "<Pass> is a mountain pass in <County>, <State>, at X ft (Y m) on <yol> between <A> and <B>.", ilçe (Nüfus Bürosu), en yakın iki kasaba + yol mili (USGS GNIS yerleşim + OSRM; "between" yalnız A→B rotası geçitten geçiyorsa), SSS + FAQPage (rakım / nerede / kışın açık mı [kapanış verisi ya da Interstate varsa, eyalet yol durumu sayfasına bağlantı] / asfalt mı / motosiklet [elle]), başlık "<Pass> (<State>): Elevation, Location & Road", rakım Vikipedi/OSM + USGS 3DEP denetimli (gecit/abd.py).

| Sorgu | Sayfa | 5 Ara konumu (gösterim) | Üstteki 3 | Yapılan | Sonraki kontrol |
|---|---|---|---|---|---|
| sherwin summit | `/en/passes/sherwin-summit/` | 10,4 (81) | Vikipedi (6.427 ft, GNIS), Wikiwand/aynalar, Mountain Project (kaya tırmanışı); sorgunun ilk sayfası çoğunlukla alakasız (Sherwin-Williams) | 8 Ara: ABD şablonu (aşağıdaki not); US-395 elle (Vikipedi), rakım çelişkisi sayfada açık: GNIS/Vikipedi 6.427 ft, 3DEP haritadaki yol noktasında 6.992 ft | 2026-12-21 |
| disautel pass | `/en/passes/disautel-pass/` | 10,1 (71) | Vikipedi (taslak: 3.252 ft, SR 155, Okanogan County), Vikipedi Disautel (CDP), passbagger | 8 Ara: ABD şablonu (aşağıdaki not); ilk cümlede "(sometimes written Desautel Pass)" | 2026-12-21 |
| desautel pass | `/en/passes/disautel-pass/` | 9,8 (28) | WebSearch aynı Disautel sayfalarını veriyor; "Desautel" yazımı hiçbir kaynakta yok | 8 Ara: ABD şablonu (aşağıdaki not); varyant ilk cümlede bir kez | 2026-12-21 |
| monida pass | `/en/passes/monida-pass/` | 10,8 (61) | Vikipedi (6.870 ft, I-15, Beaverhead/Clark), Vikipedi Monida MT, alakasız | 8 Ara: ABD şablonu (aşağıdaki not); I-15 ve "Idaho–Montana state line" elle (Vikipedi) | 2026-12-21 |
| monida pass elevation | `/en/passes/monida-pass/` | 9,3 (18) | aynı | aynı; "What is the elevation of Monida Pass?" SSS | 2026-12-21 |
| where is monida pass | `/en/passes/monida-pass/` | 9,3 (7) | aynı | "Where is Monida Pass?" SSS: ilçe, yol, kasabaya mil + yön, koordinat | 2026-12-21 |
| soldier summit elevation | `/en/passes/soldier-summit/` | 9,4 (43) | topographic-map.com (alan ort. 7.621 ft), Vikipedi Soldier Mountains (alakasız), passbagger (7.477 ft) | 8 Ara: ABD şablonu (aşağıdaki not) | 2026-12-21 |
| soldier summit utah elevation | `/en/passes/soldier-summit/` | 8,0 (12) | aynı | 8 Ara: ABD şablonu (aşağıdaki not) | 2026-12-21 |
| bozeman pass | `/en/passes/bozeman-pass/` | 15,8 (42) | Vikipedi (5.702 ft, I-90, Bozeman 13 mi / Livingston 15 mi), Wikiwand, NPS | 8 Ara: ABD şablonu (aşağıdaki not); Vikipedi 5.702 ft sayfada "Wikipedia lists" olarak; gösterilen 5.719 ft (OSM) 3DEP'e daha yakın (5.716) | 2026-12-21 |
| bozeman pass elevation | `/en/passes/bozeman-pass/` | 10,4 (39) | Vikipedi, PeakVisor (5.719 / 5.702 ft), bozemannet (5.819 ft) | aynı | 2026-12-21 |
| tacoma pass | `/en/passes/tacoma-pass/` | 8,0 (19) | ölçülmedi | 8 Ara: ABD şablonu (aşağıdaki not) | 2026-12-21 |
| washington pass | `/en/passes/washington-pass/` | 24,4 (17) | ölçülmedi | 8 Ara: ABD şablonu (aşağıdaki not) (kış kapanışı + WSDOT bağlantısı) | 2026-12-21 |
| cuchara pass colorado / cucharas pass | `/en/passes/cucharas-pass/` | 27,2 (15) / 10,5 (12) | Vikipedi (9.995 ft, SH-12), mountain-forecast (3.030 m = 9.941 ft), Cuchara anlam ayrımı | 8 Ara: ABD şablonu (aşağıdaki not); gösterilen 9.941 ft (OSM, 3DEP 9.931); Vikipedi 9.995 ft sayfada anılıyor | 2026-12-21 |
| scott mountain summit | `/en/passes/scott-mountain-summit/` | 7,0 (9) | ölçülmedi | 8 Ara: ABD şablonu (aşağıdaki not) | 2026-12-21 |
| devils gate pass | `/en/passes/devils-gate-pass/` | 6,7 (6) | ölçülmedi | 8 Ara: ABD şablonu (aşağıdaki not) | 2026-12-21 |
| snoqualmie pass elevation (how high / what is the elevation) | `/en/passes/snoqualmie-pass/` | 9–11 | Vikipedi (3.015 ft), Vikipedi CDP, AARoads/WA SoS (3.022 ft) | 8 Ara: ABD şablonu (aşağıdaki not); I-90 kış cevabı + WSDOT bağlantısı | 2026-12-21 |
| sherman pass elevation | `/en/passes/sherman-pass-california/` | 9,0 (27) | ölçülmedi | 8 Ara: ABD şablonu (aşağıdaki not) | 2026-12-21 |
| guanella pass motorcycle route | `/en/passes/guanella-pass/` | 37,2 | motorcycleroads.com, trails.colorado.gov, motorcyclecolorado.com | 8 Ara: başlık/H1 "Guanella Pass Motorcycle Route" + motosiklet bölümü (kaplama, kapanış kapıları, yakıt; Vikipedi + Clear Creek County) | 2026-12-21 |
| boreas pass motorcycle route | `/en/passes/boreas-pass/` | 40 | fs.usda.gov auto tour, trails.colorado.gov, komoot | 8 Ara: aynı; kaplama doğrulandı: GRAVEL (Vikipedi "gravel road", Colorado Trail Explorer "Unpaved") | 2026-12-21 |
| loveland pass motorcycle route | `/en/passes/loveland-pass/` | 6 | ölçülmedi | 8 Ara: aynı (US-6, %6,7, Eisenhower Tüneli, hazmat, kış; Vikipedi + COtrip) | 2026-12-21 |

**5 Ara 2026 DE turu (rakip okuması):** Google canlı sonuç yine okunamadı: curl'de JS duvarı, tarayıcıda `google.com/sorry` (HTTP 429, CAPTCHA) — çözülmedi. Üsttekiler **Bing (de-DE, cc=DE)** sonuç sayfasından alındı ve ilk 3–5 sayfa WebFetch ile açılıp okundu; Google sırası bundan farklı olabilir. Search Console'a bu turda bakılmadı (sütundaki 4 Ara değerleri aynı kaldı); 19 Ara'da aynı 28 günlük pencereyle yeniden ölç.

## TR geçitleri: soru sorguları (14 Ara 2026 turu)

Konum = Search Console, son 28 gün (14 Ara 2026'da koordinatörün aktardığı değerler: konum (gösterim), tık). Üstteki 3'e bu turda bakılmadı.
Bütün TR geçitlerine (115) uygulanan şablon: ilk cümle "<Geçit>, <il> ili <ilçe> ilçesinde, <A> ile <B> arasındaki <yol no> … üzerinde, <rakım> rakımda bir dağ geçidi."
(yol no OSM: gecit/yol.json + eksikler için gecit/yol-ek.tr.json; il yolu numarası yalnız ilk iki hane ilin plaka koduysa; A/B OSM yol adından);
başlık "<Geçit> nerede? Rakım X m, <il> · Konum ve yol"; açıklama aynı cevapla; SSS + FAQPage: nerede / rakım (SRTM farkı ≥ 80 m ise ikinci değer) /
hangi yol üzerinde / kaç km (ilçe ve il merkezinden OSRM yol mesafesi) / asfalt mı / kışın açık mı, yol durumu (KGM Kapalı Yollar + Yol Durumu bağlantısı).

| Sorgu | Sayfa | 14 Ara konumu (gösterim) | Yapılan | Sonraki kontrol |
|---|---|---|---|---|
| kurtbeli geçidi nerede | `/gecitler/kurtbeli-gecidi/` | 8,4 (426), 0 tık | 14 Ara: TR soru şablonu | 2026-12-28 |
| tendürek geçidi nerede | `/gecitler/tendurek-gecidi/` | 8,8 (42), 0 tık | 14 Ara: TR soru şablonu | 2026-12-28 |
| kızıldağ geçidi nerede | `/gecitler/kizildag-gecidi/` | 10,1 (40), 0 tık | 14 Ara: TR soru şablonu | 2026-12-28 |
| sertavul geçidi kaç km | `/gecitler/sertavul-gecidi/` | 8,6 (26), 0 tık | 14 Ara: TR soru şablonu | 2026-12-28 |
| kireçli geçidi nerede | `/gecitler/kirecli-gecidi/` | 9,0 (26), 0 tık | 14 Ara: TR soru şablonu | 2026-12-28 |
| suolmaz geçidi nerede | `/gecitler/suolmaz-gecidi/` | 9,1 (26), 0 tık | 14 Ara: TR soru şablonu | 2026-12-28 |
| ziyaret geçidi nerede | `/gecitler/ziyaret-gecidi/` | 8,2 (25), 0 tık | 14 Ara: TR soru şablonu | 2026-12-28 |
| sipikör geçidi nerede | `/gecitler/spikor-gecidi/` | 8,9 (21), 0 tık | 14 Ara: TR soru şablonu | 2026-12-28 |
| akyarma (geçidi) | `/gecitler/akyarma-gecidi/` | — (17) | 14 Ara: TR soru şablonu | 2026-12-28 |
| tersun (geçidi) | `/gecitler/tersun-dagi-gecidi/` | — (16) | 14 Ara: TR soru şablonu | 2026-12-28 |
| göğübeli (geçidi) | `/gecitler/gogubeli-gecidi/` | — (12) | 14 Ara: TR soru şablonu | 2026-12-28 |
| dokuzdolambaç (geçidi) | `/gecitler/dokuzdolambac-gecidi/` | — (12) | 14 Ara: TR soru şablonu | 2026-12-28 |
| kop (geçidi) | `/gecitler/kop-gecidi/` | — (12) | 14 Ara: TR soru şablonu | 2026-12-28 |
| kop geçidi kaç km | `/gecitler/kop-gecidi/` | — (8) | 14 Ara: TR soru şablonu | 2026-12-28 |
| bartın ahmet usta geçidi kaç km | `/gecitler/ahmetusta-gecidi/` | — (8) | 14 Ara: TR soru şablonu | 2026-12-28 |
| zigana dağı rakımı | `/gecitler/zigana-gecidi/` | — (5) | 14 Ara: TR soru şablonu | 2026-12-28 |
| tendürek yol durumu | `/gecitler/tendurek-gecidi/` | — (3) | 14 Ara: TR soru şablonu | 2026-12-28 |

## Rakip "alternative" sayfaları (14 Ara 2026 turu)

Sayfalar yeni; Search Console değeri yok. "Üstteki 3" = WebSearch aracı (Google değil, ABD ağırlıklı dizin); Google canlı sonucu
okunmadı. Google otomatik tamamlama (suggestqueries, hl/gl) sorgunun gerçekten arandığını göstermek için okundu.

| Sorgu | Niyet | Hedef sayfa | 14 Ara sırası | Üstteki 3 | Yapılan | Sonraki kontrol |
|---|---|---|---|---|---|---|
| rever alternative | uygulama | `/en/guides/rever-alternative/` | yeni sayfa | g2, capterra.co.za, capterra.com (hepsi aynı adlı B2B yazılım; motosiklet niyeti yok) | başlık/H1'de "REVER" + "motorcycle GPS", sayfa motosiklet uygulaması olduğunu ilk cümlede söylüyor | 2026-12-28 |
| kurviger alternative | uygulama | `/en/guides/kurviger-alternative/` | yeni sayfa | semrush rakip aracı, alternativeto (Kurviger), alternativeto (Kurvo) | kriter tablosu, ücretsiz/ücretli ayrımı, kaynaklı hücreler; otomatik tamamlamada "kurviger alternative kostenlos" | 2026-12-28 |
| kurviger alternative / alternative zu kurviger (DE) | uygulama | `/de/ratgeber/kurviger-alternative/` | yeni sayfa | alternativeto, semrush, alternativeto/about (ilk 3'te Almanca liste yok) | Almanca tablo + SSS; EN sayfayla hreflang eşi | 2026-12-28 |
| riser app alternative | uygulama | `/en/guides/riser-alternative/` | yeni sayfa | producthunt Easy Riser (alakasız) ×2, worldsapps (sv) | RISER artık Cardo Ride: başlıkta iki ad, SSS'de "RISER'a ne oldu" | 2026-12-28 |
| detecht alternative | uygulama | `/en/guides/detecht-alternative/` | yeni sayfa | capterra/gartner/g2 (alakasız "Dteckt/DeTCT") | kaza algılama ayrı bölümde, puana katılmadı (yalnız Detecht'te var) | 2026-12-28 |
| calimoto alternative / alternative zu calimoto (DE) | uygulama | `/de/ratgeber/calimoto-alternative/` | yeni sayfa | alternativeto (sayfa 1–2), bennetts calimoto incelemesi; "kostenlos": netzwelt chooser, pcwelt, iphone-ticker | iki sütunlu karşılaştırma, calimoto puanda önde (83/78) açıkça yazılı; `/de/ratgeber/motorrad-navi-app-vergleich/` beş uygulamalı kalır | 2026-12-28 |
| calimoto alternatifi / benzeri / ücretli mi (TR) | uygulama | — (sayfa açılmadı) | — | Google TR otomatik tamamlama BOŞ | aranmıyor: TR sayfası açılmadı | 2026-12-28 |
| motoatlas alternatif / benzeri / ücretli mi (TR) | uygulama | — | — | otomatik tamamlama boş; yalnız "motoatlas app" | aranmıyor: TR sayfası açılmadı | 2026-12-28 |
| clump, virajapp, touride, motosocial, motorota, motoraj, motoway, roamo (+ alternatif / benzeri / ücretli mi) | uygulama | — | — | otomatik tamamlama boş | TR App Store "motosiklet navigasyon / motor rota" ilk 10'unda çıkan yerli uygulamalar; hiçbirinin bu kalıpta araması yok | 2026-12-28 |
| kurviger / rever / riser / detecht + alternatif (TR) | uygulama | — | — | otomatik tamamlama boş | TR sayfası açılmadı | 2026-12-28 |

## Tıklama deneyi: geçit başlıkları (27 Ara 2026)

Sorun: geçit sayfaları çok gösteriliyor, az tıklanıyor. Varsayım: eski başlık ("... nerede? Rakım 2.160 m, konum ve yol") cevabı sonuç sayfasında verip tıklama nedeni bırakmıyor. Bu kanıtlanmadı; deney onu ölçüyor.

- Değişen 36 sayfa: 30 tık / 10.743 gösterim, gösterim ağırlıklı konum 8,5
- Kontrol 17 sayfa (ellenmedi, bayt bayt aynı): 4 tık / 3.573 gösterim, konum 8,8
- Taban dönem: Search Console, 28 Kas–25 Ara 2026. Atama: dil içinde gösterime göre üçlüler, her üçlüden rastgele biri kontrol (tohum 20261227); her dilin en çok gösterilen sayfası bilerek değişen grupta.
- **Sonraki ölçüm: 10 Ocak 2027.** Yeni başlığın dizine girdiği günden sonrasını karşılaştır; iki grubun tık oranı değişimini ve konumunu yan yana koy. Tık sayısı küçük (30 ve 4): iki haftada kesin sonuç beklenmez, gerekirse 24 Ocak'ta bir daha bak.
- **O güne kadar geçit şablonunu ve `style.css` dosyasını değiştirme:** ikisi de kontrol sayfalarını değiştirir. Deneyin stili bu yüzden satır içi (`GECIT_DENEY_STIL`).
- Sayfaya eklenen veri `gecit/profil.json` içinde: OSRM mesafesi, SRTM/NED/EU-DEM yüksekliği, yol çizgisinden U viraj sayımı, CHELSA V2.1 1981–2010 aylık en düşük sıcaklık ortalaması. Başlık ve gruplar `gecit/deney-2026-12-27.json`. Anlık yol durumu verimiz yok, sayfada da yazıyor.
- Kar örtüsü günü de hesaplandı ama yazılmadı: model alçak geçitlerde inandırıcı olmayan yüksek değer verdi.

| Sayfa | Grup | Tık | Gösterim | Konum | Eski başlık | Yeni başlık |
|---|---|---:|---:|---:|---|---|
| en/monida-pass | değişen | 6 | 1606 | 9,2 | Monida Pass (Idaho): Elevation, Location & Road | Monida Pass on I-15: Winter, Grades and Elevation |
| en/disautel-pass | değişen | 2 | 607 | 8,4 | Disautel Pass (Washington): Elevation, Location & Road | Disautel Pass (SR-155): Elevation, Grades and Winter |
| en/soldier-summit | değişen | 0 | 358 | 9,2 | Soldier Summit (Utah): Elevation, Location & Road | Soldier Summit, Utah (US-6): Elevation, Grades and Winter |
| en/blue-mountain-summit | değişen | 0 | 164 | 7,9 | Blue Mountain Summit (Oregon): Elevation, Location & Road | Blue Mountain Summit, Oregon: Elevation, Grades and Winter |
| en/devils-gate-pass | değişen | 1 | 93 | 6,9 | Devil's Gate Pass (California): Elevation, Location & Road | Devil's Gate Pass (US-395): Elevation, Grades and Winter |
| tr/kurtbeli-gecidi | değişen | 0 | 1455 | 8,1 | Kurtbeli Geçidi nerede? Rakım 2.160 m, konum ve yol | Kurtbeli Geçidi nerede? Yağlıdere–Alucra yolu, viraj ve kış |
| tr/sertavul-gecidi | değişen | 0 | 855 | 9,2 | Sertavul Geçidi nerede? Rakım 1.650 m, Mersin · Konum ve yol | Sertavul Geçidi: Karaman–Mut yolu kaç km, rakım ve kış |
| tr/kizildag-gecidi | değişen | 0 | 538 | 8,7 | Kızıldağ Geçidi nerede? Rakım 2.190 m, Sivas · Konum ve yol | Kızıldağ Geçidi nerede? İmranlı–Refahiye yolu ve kış ayları |
| tr/spikor-gecidi | değişen | 7 | 410 | 7,6 | Spikör Geçidi nerede? Rakım 2.390 m, konum ve yol | Spikör (Sipikör) Geçidi nerede? Erzincan yolu ve kış ayları |
| tr/tendurek-gecidi | değişen | 1 | 363 | 7,3 | Tendürek Geçidi nerede? Rakım 2.644 m, Van · Konum ve yol | Tendürek Geçidi: Doğubayazıt–Çaldıran yolu ve kış ayları |
| tr/dumbelek-bogazi | değişen | 2 | 293 | 7,5 | Dümbelek Boğazı nerede? Rakım 1.981 m, Mersin · Konum ve yol | Dümbelek Boğazı: Mersin yolu kaç km, virajlar, toprak yol |
| tr/yagdonduran-gecidi | değişen | 0 | 284 | 9,0 | Yağdonduran Geçidi nerede? Rakım 1.750 m, konum ve yol | Yağdonduran Geçidi: tünel mi, eski yol mu? Rakım ve kış |
| tr/camlibel-gecidi | değişen | 0 | 261 | 8,9 | Çamlıbel Geçidi nerede? Rakım 1.650 m, Sivas · Konum ve yol | Çamlıbel Geçidi: Tokat–Sivas yolu, tünel çalışması ve kış |
| tr/cankurtaran-gecidi | değişen | 0 | 242 | 8,3 | Cankurtaran Geçidi nerede? Rakım 690 m, konum ve yol | Cankurtaran Geçidi: tünel mi, eski yol mu? Hopa–Borçka |
| tr/gogubeli-gecidi | değişen | 1 | 239 | 6,8 | Göğübeli Geçidi nerede? Rakım 1.850 m, konum ve yol | Göğübeli Geçidi: Elmalı–Seydikemer yolu, virajlar ve kış |
| tr/tersun-dagi-gecidi | değişen | 0 | 234 | 8,1 | Tersun Dağı Geçidi nerede? Rakım 2.000 m, konum ve yol | Tersun Dağı Geçidi: Torul–Şiran yolu, eğim ve kış ayları |
| tr/karabel-gecidi | değişen | 0 | 230 | 8,0 | Karabel Geçidi nerede? Rakım 465 m, İzmir · Konum ve yol | Karabel Geçidi: Kemalpaşa–Torbalı yolu kaç km, rakım |
| tr/gezbeli | değişen | 0 | 168 | 7,3 | Gezbeli nerede? Rakım 1.990 m, Adana · Konum ve yol | Gezbeli Geçidi: Develi–Tufanbeyli yolu kaç km, kışı nasıl? |
| tr/akyarma-gecidi | değişen | 1 | 155 | 6,0 | Akyarma Geçidi nerede? Rakım 1.469 m, Ankara · Konum ve yol | Akyarma Geçidi: Kızılcahamam–Gerede yolu ve kış ayları |
| tr/cubukbeli-gecidi | değişen | 0 | 143 | 10,8 | Çubukbeli Geçidi nerede? Rakım 1.166 m, konum ve yol | Çubukbeli Geçidi: Çubuk–Şabanözü yolu kaç km, kışı nasıl? |
| tr/hop-gecidi | değişen | 1 | 124 | 5,6 | Hop Geçidi nerede? Rakım 1.075 m, Mardin · Konum ve yol | Hop Geçidi: Mardin–Ömerli yolu kaç km, rakım ve kış |
| tr/tahir-gecidi | değişen | 1 | 123 | 7,3 | Tahir Geçidi nerede? Rakım 2.475 m, Ağrı · Konum ve yol | Tahir Geçidi: Eleşkirt yolu, toprak zemin ve kış ayları |
| tr/belenbasi-beli | değişen | 0 | 119 | 6,9 | Belenbaşı Beli nerede? Rakım 1.460 m, Konya · Konum ve yol | Belenbaşı Beli: Konya–Derbent yolu kaç km, rakım ve kış |
| tr/tekir-gecidi | değişen | 0 | 107 | 6,7 | Tekir Geçidi nerede? Rakım 2.215 m, Kayseri · Konum ve yol | Tekir Geçidi (Erciyes): Hacılar–Develi yolu, eğim ve kış |
| tr/kuruca-gecidi | değişen | 0 | 102 | 4,9 | Kuruca Geçidi nerede? Rakım 1.780 m, Bingöl · Konum ve yol | Kuruca Geçidi: Bingöl–Karakoçan yolu kaç km, eğim ve kış |
| tr/kubbe-gecidi | değişen | 0 | 102 | 7,9 | Kubbe Geçidi nerede? Rakım 1.930 m, Malatya · Konum ve yol | Kubbe Geçidi: Malatya yolu kaç km, eğim ve kış ayları |
| tr/haruna-gecidi | değişen | 1 | 95 | 6,3 | Haruna Geçidi nerede? Rakım 2.110 m, Hakkâri · Konum ve yol | Haruna Geçidi: Yüksekova–Şemdinli yolu, eğim ve kış ayları |
| tr/egribel-gecidi | değişen | 1 | 95 | 8,2 | Eğribel Geçidi nerede? Rakım 2.200 m, Giresun · Konum ve yol | Eğribel Geçidi: tünel mi, eski yol mu? Rakım, eğim ve kış |
| tr/kazikbeli-gecidi | değişen | 1 | 89 | 6,6 | Kazıkbeli Geçidi nerede? Rakım 1.250 m, konum ve yol | Kazıkbeli Geçidi: Denizli–Acıpayam yolu, rakım ve kış |
| tr/ipek-gecidi | değişen | 0 | 88 | 7,0 | İpek Geçidi nerede? Rakım 2.025 m, Ağrı · Konum ve yol | İpek Geçidi: Diyadin–Doğubayazıt yolu kaç km ve kış ayları |
| de/pyhrnpass | değişen | 1 | 251 | 10,8 | Pyhrnpass (954 m) mit dem Motorrad – Österreich | Pyhrnpass mit dem Motorrad: Kehren, Steigung, Tunnelmaut |
| de/potschenpass | değişen | 1 | 250 | 10,7 | Pötschenpass (993 m) mit dem Motorrad – Österreich | Pötschenpass mit dem Motorrad: Kehren, Steigung, Winter |
| de/schwagalp-passhohe | değişen | 2 | 188 | 10,1 | Schwägalp Passhöhe (1.300 m) mit dem Motorrad – Schweiz | Schwägalp Passhöhe mit dem Motorrad: Kehren und Steigung |
| de/nassfeldpass-passo-di-pramollo | değişen | 0 | 112 | 11,9 | Nassfeldpass / Passo di Pramollo (1.530 m) mit dem Motorrad | Nassfeldpass mit dem Motorrad: Kehren, Steigung, Winter |
| de/obdacher-sattel | değişen | 0 | 104 | 9,8 | Obdacher Sattel (955 m) mit dem Motorrad – Österreich | Obdacher Sattel mit dem Motorrad: Strecke, Steigung, Winter |
| de/radlpass-radeljski-prelaz | değişen | 0 | 96 | 11,5 | Radlpass / Radeljski prelaz (661 m) mit dem Motorrad | Radlpass mit dem Motorrad: Kehren, Steigung, Winter |
| en/snoqualmie-pass | kontrol | 0 | 344 | 10,3 | Snoqualmie Pass (Washington): Elevation, Location & Road | (aynı) |
| en/bozeman-pass | kontrol | 0 | 217 | 10,5 | Bozeman Pass (Montana): Elevation, Location & Road | (aynı) |
| en/sherburne-pass | kontrol | 0 | 89 | 8,1 | Sherburne Pass (Vermont): Elevation, Location & Road | (aynı) |
| tr/ahmetusta-gecidi | kontrol | 0 | 445 | 7,5 | Ahmetusta Geçidi nerede? Rakım 1.030 m, konum ve yol | (aynı) |
| tr/dokuzdolambac-gecidi | kontrol | 0 | 406 | 6,8 | Dokuzdolambaç Geçidi nerede? Rakım 1.910 m, konum ve yol | (aynı) |
| tr/cubuk-beli-gecidi | kontrol | 2 | 322 | 8,2 | Çubuk Beli Geçidi nerede? Rakım 925 m, konum ve yol | (aynı) |
| tr/kop-gecidi | kontrol | 0 | 272 | 9,3 | Kop Geçidi nerede? Rakım 2.409 m, Erzurum · Konum ve yol | (aynı) |
| tr/cam-sahara-gecidi | kontrol | 1 | 237 | 8,1 | Çam (Sahara) Geçidi nerede? Rakım 2.470 m, konum ve yol | (aynı) |
| tr/zigana-gecidi | kontrol | 0 | 182 | 11,1 | Zigana Geçidi nerede? Rakım 2.032 m, konum ve yol | (aynı) |
| tr/belen-gecidi | kontrol | 0 | 151 | 9,4 | Belen Geçidi nerede? Rakım 660 m, Hatay · Konum ve yol | (aynı) |
| tr/suolmaz-gecidi | kontrol | 1 | 142 | 6,9 | Suolmaz Geçidi nerede? Rakım 1.690 m, Mersin · Konum ve yol | (aynı) |
| tr/ziyaret-gecidi | kontrol | 0 | 104 | 6,4 | Ziyaret Geçidi nerede? Rakım 1.925 m, Sivas · Konum ve yol | (aynı) |
| tr/ilgaz-dagi-gecidi | kontrol | 0 | 103 | 8,9 | Ilgaz Dağı Geçidi nerede? Rakım 1.862 m, konum ve yol | (aynı) |
| tr/karabet-gecidi | kontrol | 0 | 91 | 7,5 | Karabet Geçidi nerede? Rakım 2.994 m, Van · Konum ve yol | (aynı) |
| tr/ecevit-gecidi | kontrol | 0 | 89 | 9,2 | Ecevit Geçidi nerede? Rakım 1.196 m, konum ve yol | (aynı) |
| de/prabichl | kontrol | 0 | 214 | 10,0 | Präbichl (1.226 m) mit dem Motorrad – Österreich | (aynı) |
| de/fernpass | kontrol | 0 | 165 | 11,5 | Fernpass (1.216 m) mit dem Motorrad – Österreich | (aynı) |

Aynı gün: üç tur aracı sayfasına (TR/EN/DE) "geçitten tur" tablosu ve çevrimdışı kullanım cevabı, `/en/guides/rever-alternative/` sayfasına motosiklet ekranları bölümü eklendi. Taban (tık/gösterim/konum): DE araç 8/401/29,2 · EN araç 3/228/15,6 · TR araç 4/112/6,4 · rever 92 gösterim, konum 9,3.

## SOS ve WhatsApp bildirimi (25 Ara 2026)

Google sırası ölçülmedi: sayfalar yeni ve WhatsApp bildirimi açılana kadar yayında değil. "Üstteki 3" sütunu genel web araması sonucu,
Google sırası değil. Yayından iki hafta sonra Search Console'dan doldur.

| Sorgu | Niyet | Hedef sayfa | 25 Ara sırası | Üstteki 3 (web araması) | Yapılan | Sonraki kontrol |
|---|---|---|---|---|---|---|
| motosiklet acil durum uygulaması / motosiklet sos | uygulama | `/rehber/sos-whatsapp-bildirimi/` | sayfa yok | App Store marka uygulamaları (Triumph SOS, REALRIDER SOS), log.com.tr (2016) | yazı + özellikler sayfasında Güvenlik kümesi | yayından 14 gün sonra |
| iphone kaza algılama motosiklet | bilgi | `/rehber/sos-whatsapp-bildirimi/#telefonun` | sayfa yok | ölçülmedi | Apple'ın kendi açıklamasıyla soru başlığı | yayından 14 gün sonra |
| motorcycle sos app | uygulama | `/en/guides/sos-whatsapp-alerts/` | sayfa yok | Triumph SOS, REALRIDER (App Store), RevZilla | EN yazı | yayından 14 gün sonra |
| does iphone crash detection work on motorcycles | bilgi | `/en/guides/sos-whatsapp-alerts/#iphone-crash-detection` | sayfa yok | ölçülmedi | soru başlığı + kaynak | yayından 14 gün sonra |

## Kazanılabilir / zor / şimdilik imkânsız

- **Kazanılabilir:** TR geçit adları ("<geçit>", "<geçit> nerede", "<geçit> rakım"). Sıramız 7–11; üstte Vikipedi, haber
  ve yabancı liste siteleri var, geçidin kendisine ayrılmış Türkçe sayfa az. Tıklama oranı ~%0: başlık/ilk paragraf cevabı
  zaten veriyor, kullanıcı tıklamadan doyuyor olabilir — iki hafta sonra tık değişmediyse başlığa "yol durumu / kaç km" dene.
  "random motorcycle route generator" zaten ilk sayfada.
- **Zor:** DE/EN "Routenplaner / route planner", "navi app". İlk sayfa App Store sayfaları, ADAC, calimoto, Kurviger ve büyük
  dergiler; içerik eksiği değil, alan adı otoritesi ve dış bağlantı eksiği. Site dışı liste (aşağıda) olmadan kıpırdamaz.
- **Şimdilik imkânsız:** "tendürek geçidi" gibi yol durumu niyetli sorgularda kar/kapanış dönemlerinde haber siteleri ve KGM;
  anlık yol durumu verimiz yok, uydurmayacağız.

## Site dışı (kullanıcı yapar)

1. alternativeto.net'te Motoseyir kaydı açıp "calimoto alternative" listesine ekle (EN "calimoto alternative" ilk sonuç bu site).
2. motor-talk.de "Die beste Motorrad Navi App" ve gs-forum.eu Stelvio konularında, kendi hesabınla ve kim olduğunu söyleyerek
   gerçek bir cevap; bağlantı tur oluşturucuya.
3. netzwelt "10 besten Touren-Apps", schieb.de "Motorrad-Touren digital planen", bennetts/bikesales liste yazılarının
   yazarlarına uygulamayı tanıtan e-posta (listeye girmek DE/EN araç sorgularında en kısa yol).
4. Ride Türkiye (turkiyetheateam) rota arşivi ve Kymco Türkiye blogu ("Türkiye'nin en güzel rotaları"): geçit sayfalarını
   kaynak olarak önerme.
5. Wikiloc'a gerçek sürülmüş geçit rotaları (Kurtbeli, Tendürek, Dokuzdolambaç) yükle, profilde site bağlantısı.
6. Product Hunt'ta tur oluşturucu (web aracı) lansmanı — tek seferlik, EN dış bağlantı.
