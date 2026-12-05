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
| sherwin summit | bilgi | `/en/passes/sherwin-summit/` | 10,5 (79) | ölçülmedi | — | 2026-12-19 |
| bozeman pass | bilgi | `/en/passes/bozeman-pass/` | 14,2 (62) | ölçülmedi | — | 2026-12-19 |
| stilfser joch motorrad (schwierigkeitsgrad / anfänger) | bilgi | `/de/ratgeber/stilfser-joch-motorrad/` (5 Ara yayında) | gösterim yok | 5 Ara Bing: motorradonline Tourentipp (~450 kelime, Saison/Anfänger yok), YouTube, Kurvenkönig, motorradhotels-suedtirol, biketrailspfannenstiel "für Anfänger" (~850 kelime; 48 Kehren, früh fahren, Wohnmobile) | yazı: iki rampa tablosu (Kehren, Länge, Höhenunterschied, Steigung max 15/12 %), "Wie schwer…? / für Anfänger? / welche Seite leichter?" başlıkları, Radtag, Sperrungen, Umbrail-Runde, SSS 5. `/de/paesse/stilfser-joch/` (ve EN eşi) başlık/H1'i "Lage, Höhe und Pässe in der Nähe" oldu + yazıya öbekli bağlantı; alpenpaesse yazısından bağlantı | 2026-12-19 |
| motorradtouren alpen | bilgi | `/de/ratgeber/motorradtouren-alpen/` (5 Ara yayında) | gösterim yok | 5 Ara Bing: outdooractive (10 tur, km/Dauer/Hm, ~400 kelime editoryal), tourenfahrer (48 tur listesi, ücretli GPS), motorradalpen (6 tur + Maut/Vignette + Lärm-Fahrverbote), alpen-marathon, kurveneldorado | yazı: 6 tur tablosu (Land, Länge, Pässe, Start), ülke başına bölüm, Saison, Maut/Vignette/Fahrverbote, kendi turunu planlama adımları, SSS 5; üsttekilerde olmayan: her sayının resmî kaynağı, sezon penceresi, Tirol 95 dB. Eksik kalan: üsttekiler GPX/harita gömülü tur veriyor, bizde yok | 2026-12-19 |
| motosiklet rotaları istanbul | bilgi | henüz yok (REHBER-KUYRUK 3) | gösterim yok | ölçülmedi | kuyrukta (otomatik tamamlamada "motosiklet rotaları istanbul / izmir / ankara") | 2026-12-19 |
| best motorcycle roads in colorado | bilgi | henüz yok (REHBER-KUYRUK 4) | gösterim yok | ölçülmedi | kuyrukta | 2026-12-19 |
| picos de europa en moto | bilgi | `/es/guias/rutas-en-moto-picos-de-europa/` | 47,8 (25) | ölçülmedi | — | 2026-12-19 |

**5 Ara 2026 DE turu (rakip okuması):** Google canlı sonuç yine okunamadı: curl'de JS duvarı, tarayıcıda `google.com/sorry` (HTTP 429, CAPTCHA) — çözülmedi. Üsttekiler **Bing (de-DE, cc=DE)** sonuç sayfasından alındı ve ilk 3–5 sayfa WebFetch ile açılıp okundu; Google sırası bundan farklı olabilir. Search Console'a bu turda bakılmadı (sütundaki 4 Ara değerleri aynı kaldı); 19 Ara'da aynı 28 günlük pencereyle yeniden ölç.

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
