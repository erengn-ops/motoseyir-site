# Rehber / blog konu kuyruğu

Haftada bir yazı. Yeni yazı nasıl eklenir: `REHBER-EKLE.md`. Kural: kuyruktaki İLK uygun konu alınır; yazı yayına girince
satır "Sırada"dan "Yayında"ya taşınır (tarih + adres). Her konunun en az bir **resmî / işletme / turizm kurulu** kaynağı olmalı;
doğrulanamayan sayı yazıya girmez, konu o zaman kuyrukta bekletilir.

Hedef sorgular `SEO.md` Bölüm 1'deki anahtar kelime haritasından (Apple Ads arama terimleri; Search Console verisi gelince
buradaki "Hedef sorgu" sütunu GERÇEK sorgularla güncellenir — önce Performans raporuna bak, kuyruğu ona göre sırala).

## Yayında

| Tarih | Dil | Adres | Hedef sorgu | Veri kaynağı |
|---|---|---|---|---|
| 2026-10-25 | tr | `/rehber/` | motosiklet rehberi, motor rotaları | — (merkez) |
| 2026-10-25 | tr | `/rehber/turkiye-motosiklet-rotalari/` | türkiye motosiklet rotaları, motor turu rotaları | uygulamanın `presetTours` verisi (durak, uzunluk), Vikipedi (Zigana) |
| 2026-10-25 | tr | `/rehber/motor-turu-planlama/` | motor turu planlama, motor turu nasıl planlanır | uygulamanın kendi özellikleri (`dil/tr.json`: tur üret, en uygun sıra, grup) |
| 2026-11-24 | tr | `/rehber/motosiklet-navigasyon-uygulamalari-karsilastirma/` | motosiklet navigasyon uygulamaları karşılaştırma, calimoto alternatifi ("motosiklet navigasyon uygulaması"nın hedefi anasayfa, SIRA-TAKIP) | rakiplerin kendi App Store sayfası + sitesi, iTunes Lookup (puan), App Store IAP listesi (fiyat); ortak veri `veri/karsilastirma.json` |
| 2026-10-25 | tr | `/rehber/koy-yolu-motosiklet-rotasi/` | köy yolu motosiklet rotası, köy yollarıyla motor turu | uygulamanın köy yolları modu, `veri-kaynaklari` (OpenStreetMap) |
| 2026-10-25 | tr | `/rehber/turkiye-dag-gecitleri-motosiklet/` | türkiye dağ geçitleri motosiklet, zigana kop ovit geçidi | Vikipedi (Zigana, Kop, Sertavul, Gülek, D 975, Ovit Tüneli) + uygulamanın geçit verisi |
| 2026-10-25 | en | `/en/guides/`, `/en/guides/motorcycle-route-planner/` | motorcycle route planner, how to plan a motorcycle trip | uygulamanın özellikleri |
| 2026-10-25 | en | `/en/guides/alpine-passes-motorcycle/` | alpine passes motorcycle, stelvio iseran galibier | Route des Grandes Alpes, Bormio Turismo, IDM Südtirol, Valloire, Grossglockner AG, Timmelsjoch, Switzerland Tourism |
| 2026-10-25 | en | `/en/guides/furka-grimsel-susten-loop/` | furka grimsel susten motorcycle | Luzern Tourismus, Switzerland Tourism, Wikipedia |
| 2026-10-25 | de | `/de/ratgeber/`, `/de/ratgeber/motorradtour-planen/` | motorradtour planen, motorrad routenplaner | uygulamanın özellikleri |
| 2026-10-25 | de | `/de/ratgeber/alpenpaesse-motorrad/` | alpenpässe motorrad, alpenpässe mit dem motorrad | EN ile aynı kaynaklar |
| 2026-10-25 | de | `/de/ratgeber/drei-paesse-runde-furka-grimsel-susten/` | furka grimsel susten motorrad | EN ile aynı kaynaklar |
| 2026-10-25 | fr | `/fr/guides/`, `/fr/guides/balade-moto-grands-cols-france/` | balade moto, cols moto france | RDGA, Valloire, Val d'Isère Tourisme, Côte d'Azur France, Tourmalet Pic du Midi |
| 2026-10-25 | it | `/it/guide/`, `/it/guide/passi-in-moto-stelvio-gavia-dolomiti/` | passi in moto, percorsi moto, stelvio | Bormio Turismo, IDM Südtirol, Alta Badia, Arabba Fodom |
| 2026-10-25 | es | `/es/guias/`, `/es/guias/rutas-en-moto-picos-de-europa/` | rutas en moto, picos de europa moto | Wikipedia (es), Ayto. Posada de Valdeón, Turismo Asturias |
| 2026-10-28 | de | `/de/ratgeber/motorrad-navi-worauf-achten/` | motorrad navi, motorrad navigation | Motoseyir özellikler ve nasıl yapılır sayfaları (DE) |
| 2026-11-04 | en | `/en/guides/stelvio-pass-motorcycle/` | stelvio pass motorcycle | Bormio Turismo, IDM Südtirol, Wikipedia (de: Stilfser Joch yazısı hâlâ sırada) |
| 2026-11-11 | tr | `/rehber/alp-gecitleri-motosiklet/` | alp geçitleri motosiklet, alpler motor turu | Route des Grandes Alpes, Val d’Isère Turizm, Bormio Turismo, IDM Südtirol, Valloire, Grossglockner AG, Timmelsjoch, İsviçre Turizm, Goms, Alta Badia, Arabba Fodom, Vikipedi (11 Kas'ta yeniden açılıp doğrulandı; Großglockner sonbahar tarifesi ve 27 Eki saatleri sayfada artık yok → yazılmadı) |
| 2026-11-18 | en+de | `/en/guides/grossglockner-motorcycle/`, `/de/ratgeber/grossglockner-motorrad/` | grossglockner motorcycle toll, großglockner motorrad maut | Grossglockner Hochalpenstraßen AG (fiyat/saat 2026, motosiklet sayfası, tarihçe), Wikipedia (Fuscher Törl, Kaiser-Franz-Josefs-Höhe rakımı) — 2027 fiyatları gelince güncelle; sayfada artık olmayan sonbahar tarifesi yazılmadı |
| 2026-11-25 | en | `/en/guides/tail-of-the-dragon-beartooth-blue-ridge/` | tail of the dragon motorcycle, beartooth highway motorcycle, blue ridge parkway motorcycle | NPS Blue Ridge Parkway (auto touring, driving safety, motorcycle safety), Montana DOT (Beartooth), Custer Gallatin National Forest, Wikipedia (Deals Gap, Beartooth Highway, Blue Ridge Parkway) — 318 viraj yerel iddia olarak yazıldı; Beartooth 10,947 ft (Wikipedia tablosu 10,974 ft, ikisi de not edildi); Dragon için resmî (NCDOT/TDOT) sayfa bulunamadı, mevsim yazılmadı |
| 2026-12-02 | tr | `/rehber/karadeniz-motosiklet-rotasi/` | karadeniz motosiklet rotası, ayder zigana motor | Vikipedi (Ayder, Çamlıhemşin, Zigana Geçidi, Zigana Tüneli tr+en, Ovit Tunnel, Kop Geçidi), KGM kapalı yollar (yol.kgm.gov.tr/kapaliyollar), e-Devlet Trafiğe Kapalı Yol Sorgulama, Motoseyir hazır rotaları (49,0 / 138,8 km) — Zigana Tüneli uzunluk/açılış tr 14.476 m 3 May / en 14.481 m 4 May 2023, ikisi de yazıldı; Ayder kaplıca 50/55 °C ikisi de yazıldı; Ovit eski yolu ve Ayder üstü yayla yolları için kapanış/yol durumu kaynağı yok → yazılmadı; app'teki Hemşin 24,1 km örneği doğrulanamadı → yazılmadı |
| 2026-12-05 | de | `/de/ratgeber/stilfser-joch-motorrad/` (hreflang eşi `/en/guides/stelvio-pass-motorcycle/`, grup `stelvio`) | stilfser joch motorrad, … schwierigkeitsgrad / anfänger / gesperrt | Bormio Turismo (2.758 m, 41 Kehren, gebührenfrei, Saison, 3,30 m, Ketten-Widerspruch; Dez 2026 Banner "gesperrt bis Frühjahr 2027"), IDM Südtirol (25 km, 48 Kehren, 1.838 m, Abfahrt über Umbrail), de.wikipedia Stilfser Joch (2.757 m, Steigung 7,2/15 % und 7/12 %, 27,5/21,7 km, 34 Kehren + 6 Tunnel, Radtag, Umbrail 2.503 m), Verkehrsmeldezentrale Bozen — 5 Ara'da yeniden açıldı; resmî zorluk derecesi yok → yazılmadı, yalnız sayılar + sürüş tavsiyesi |
| 2026-12-05 | de | `/de/ratgeber/motorradtouren-alpen/` | motorradtouren alpen, motorradtouren (DACH 2.400/ay) | Luzern Tourismus (120,16 km), Schweiz Tourismus (Furka), IDM Südtirol, Bormio Turismo, Alta Badia (50,7 km, 1.674 m), Arabba Fodom, Grossglockner AG (48 km, 36 Kurven, Biker-Points; Wintersperre bis Anfang Mai 2027), Timmelsjoch (11,9/22,7 km, 7–20 Uhr), Provence-Alpes-Côte d’Azur Tourisme (RDGA ~720 km Thonon–Nizza), RDGA Iseran, oesterreich.gv.at (Vignette 2026), ch.ch (Vignette 2027), Land Tirol (95 dB) — 5 Ara'da açıldı; RDGA geçit sayısı (16/17) resmî sayfada yok → yazılmadı; Glockner 2027 tarifesi yok → fiyat yazılmadı, Großglockner yazısına bağlandı |
| 2026-12-09 | tr | `/rehber/istanbul-motosiklet-rotalari/` | motosiklet rotaları istanbul, istanbul motor rotaları, şile ağva motor | Vikipedi (Ağva, Şile, Riva, Polonezköy, Sapanca Gölü, Maşukiye, Kartepe, Kartepe Kayak Merkezi, Abant Gölü, Yedigöller tr+en), Tarım ve Orman Bakanlığı DKMP 2026 Korunan Alanlar Ücret Tarifesi (Ek-1 alan listesi, Ek-2 şahıs, Ek-3 araç: Bolu/İstanbul I. kategori motosiklet 150 TL, şahıs 75 TL; Ek-21 yolcu kapasitesi kuralı), KGM kapalı yollar, Motoseyir hazır rotaları (85,6 / 36,4 / 118,7 km) — Abant rakımı 1.350/1.328 m ve Yedigöller alanı 2.019/1.623 ha ikisi de yazıldı; Abant 2022'de millî park (Vikipedi) ama 2026 tarife listesinde "Abant Gölü Tabiat Parkı" adıyla, ikisi de yazıldı; 2026 "randevulu giriş" ve Abant HGS yalnız blog/haber kaynaklı → yazılmadı; Kartepe Kayak Merkezi baz rakımı, Maşukiye şelale yükseklikleri, Polonezköy park ilan yılı kaynakta yok → yazılmadı; Kuzuyayla Tabiat Parkı'nın rotaya konumu doğrulanamadı → ücret yazılmadı |
| 2026-12-16 | en | `/en/guides/best-motorcycle-roads-colorado/` (grup `best-roads-colorado`) | best motorcycle roads in colorado, best motorcycle rides colorado, trail ridge road / independence pass / million dollar highway motorcycle | NPS Rocky Mountain (Trail Ridge Road, timed entry 2026, ücretler), CDOT (Independence Pass kış kapanışı, Kas 2026), Vikipedi (Trail Ridge Road, Independence Pass, US 550, Mount Blue Sky). Dışarıda: Mount Blue Sky uzunluğu (Vikipedi 49 mi / 28 mi çelişkili), 2026 Blue Sky açılışı (yalnız haber kaynağı), Independence Pass 2026 açılış tarihi (CDOT bülteni açılmadı) |
| 2026-12-23 | en+de+it | `/en/guides/dolomites-motorcycle/`, `/de/ratgeber/dolomiten-motorrad/`, `/it/guide/dolomiti-in-moto/` (grup `dolomiten`) | dolomites motorcycle, dolomiten motorrad, dolomiti in moto | Alta Badia (Sellaronda 50,7 km, 1.674 m; Bike Day 5 Haz + 11 Eyl 2027, 9–16), IDM Südtirol (geçit sayfaları), Arabba Fodom (kış donanımı, kapanış), Südtirol eyaleti (12 Ağu 2026 Grödner Joch dijital test; 19 Haz 2026 motor sporu etkinlikleri), ORF Südtirol, Vikipedi it+de (Gardena, Sella, Campolongo, Giau, Falzarego, Valparola, Fedaia) — çelişen rakımlar (Sella, Falzarego, Valparola) ve Fedaia eğimi (15/16/18 %) ikisi/üçü de yazıldı. Dışarıda: Trentino 60 km/s sınırı (eyalet bülteninde Dolomit geçitleri yok), Giau/Valparola/Fedaia turlarının km'si, Pordoi viraj sayısı, ücret bilgisi (resmî kaynak yok). Grödner Joch 2027 kuralı açıklanınca güncelle |
| 2026-12-30 | tr | `/rehber/sos-whatsapp-bildirimi/` | motosiklet acil durum uygulaması, motosiklet sos, motosiklet kaza whatsapp konum, iphone kaza algılama motosiklet | uygulamanın kodu (`AcilDurum.tsx`, `guvenliVaris.ts`, `server/guvenlik*.py`, `docs/whatsapp-sablonlari.md`), Burdur İl Ambulans Servisi, 112 Genel Müdürlüğü, Apple, Google. WhatsApp bildirimi 29 Ara 2026'da herkese açıldı (1.5.2+), yazı 30 Ara'da yayınlandı |
| 2026-12-30 | en | `/en/guides/sos-whatsapp-alerts/` | motorcycle sos app, does iphone crash detection work on motorcycles, motorcycle emergency contact alert | aynı kod + NHS, Apple, Google |
| 2026-12-30 | fr | `/fr/guides/comment-choisir-gps-moto/` (grup `fr-gps-moto`) | comment choisir un gps moto, quel gps moto choisir ("gps moto"nun hedefi `/fr/` anasayfası) | Sécurité routière dépliant (Kas 2023: 135 € / 1.500 € / 3 puan, ekran ve kulaklık kuralı, kaska entegre cihaz serbest), service-public.gouv.fr F34168 (eldiven zorunlu, 16 Haz 2026), Apple 102175 (titreşim), Motoseyir FR özellikler + nasıl yapılır. Dışarıda: Code de la route R412-6-1 metni (Legifrance 403) ve Sécurité routière'in motosiklet kiti sayfası (içerik açılmadı; "sesle kumanda" koşulu yazılmadı), adanmış cihaz fiyatı/pil/su geçirmezlik sayıları (resmî kaynak yok) |

hreflang grupları (`icerik/<grup>.<kod>.json` dosya adındaki grup): `hub` (6 dil), `tur-planlama` (tr, en, de), `alpler` (tr, en, de), `uc-gecit` (en, de), `grossglockner` (en, de), `stelvio` (en, de), `dolomiten` (en, de, it); `de-motorrad-navi`, `motorradtouren-alpen`, `us-legendary-roads`, `karadeniz`, `istanbul-gunubirlik` ve `fr-gps-moto` tek dillidir;
`turkiye-rotalari`, `koy-yolu`, `turkiye-gecitleri`, `fr-cols`, `it-passi`, `es-rutas` tek dillidir (hreflang yok).

## Sırada (öncelik sırasıyla)

Veri kaynağı sütunundaki "app" = `~/Claude/moto-rota/src/data/` (bkz. `REHBER-EKLE.md` › Veri kaynakları).

| # | Dil | Grup / çalışma adı | Hedef sorgu | Veri / kaynak | Not |
|---|---|---|---|---|---|
| 7 | tr | `ege-akdeniz` — Ege ve Akdeniz sahil motor turu | likya D400 motor, datça motor rotası | app: Likya, Datça, Assos, Olympos; D400 için Karayolları sayfası | |
| 8 | en+de+fr | `rumaenien` — Transfăgărășan and Transalpina | transfagarasan motorcycle, transalpina motorrad | app `avrupaEfsaneYollari` (Argeș İl Meclisi, Sibiu Turism, Gorj İl Meclisi, Novaci) | Kaynak sayfaları yeniden aç, kapanış/saat bilgisini doğrula |
| 9 | en | `best-roads-california` — Best motorcycle roads in California | california motorcycle roads, pacific coast highway motorcycle | Caltrans (yol durumu, SR 1 kapanışları), NPS, Visit California | Highway 1 kapanışları sık değişir: tarih yazma, Caltrans'a bağlantı ver |
| 10 | en+de+tr | `navi-vergleich` genişletme — TomTom Rider/MyRoute-app satırı | tomtom rider alternative, myroute-app | yalnız üreticinin kendi sayfası + App Store/Play sayfası | Rutin dokunmaz; elle, `veri/karsilastirma.json`'a kural gereği ölçütü açık |
| 11 | en | `norwegen` — Trollstigen and the Atlantic Road | trollstigen motorcycle | app: Nasjonale turistveger, Fjord Norway | |
| 12 | it | `it-navigatore-moto` — Navigatore moto | navigatore moto, percorsi moto | özellikler sayfası | |
| 13 | es | `es-gps-moto` — GPS para moto | gps moto, navegador para moto | özellikler sayfası; ES arayüz dili yok → düğme adları İngilizce | |
| 14 | tr | `motosiklet-yakit-hesabi` — rota yakıt hesabı | motosiklet yakıt hesabı | uygulama özellikleri | Ürün-özellik yazısı; SSS ağırlıklı |
| 15 | es | `es-pirineos` — Pirineos en moto | pirineos moto | app: Pireneler listesi (94 geçit) + resmî kaynak | |
| 16 | fr | `col-turini-route-des-grandes-alpes` ya da `tourmalet` ayrı yazı | col de turini moto, col du tourmalet moto | Côte d'Azur France, Tourmalet Pic du Midi (şu an `fr-cols` içinde kısa) | Ayrı sayfa yalnız yeterli olgu varsa |
| 17 | tr | `grupla-motor-turu` — grupla motor turu | grup motor turu, motor grubu navigasyon | özellikler sayfası (grup, interkom) | |
| 18 | nl, pl, cs … | `tur-planlama` çevirisi | motor gps, nawigacja motocyklowa | EN yazının uyarlaması + yerel Search Console sorgusu | Önce Search Console'da o dilin gösterimi var mı bak |

Sıra 27 Eki'de dillere DÖNÜŞÜMLÜ dizildi (kullanıcı: "dönüşümlü yap"): DE/EN aramaları ölçülmüş olarak daha büyük (DE "Motorrad Navi App" 1.300/ay, "Motorrad Routenplaner" 2.400/ay), TR araya serpiştirildi; geçit/Alp yazıları `/en/passes/`, `/de/paesse/`, `/gecitler/` sayfalarına iç bağlantı versin.
5 Ara 2026 sıra turunda `SIRA-TAKIP.md` hedef sorgu tablosuna göre yeniden dizildi: önce ölçülmüş hacmi olup hiçbir sayfanın hedeflemediği sorgular (Stilfser Joch DE, Motorradtouren, İstanbul motosiklet rotaları, Colorado).
Sıradaki konu seçilirken: (0) tablodaki sıra, (1) Search Console'da gösterimi olan dil/sorgu, (2) elde doğrulanmış kaynak, (3) aynı haftada aynı dilde iki yazı yok.

## Kurallar özeti (ayrıntı: `REHBER-EKLE.md`)

- Ürünün rolü: "kendi turunu çiz"; hazır rotalar yalnız `urun.ikincil` cümlesinde.
- Rakip uygulama adı başlık / açıklama / h1 / gövdede yok (`icerik-denetim.py` kontrol eder).
- Uydurma sayı, uydurma kullanıcı yorumu, sahte puan yok.
- Türkçe: yüklem sonda, devrik cümle ve slogan kalıbı yok, aynı kalıp tekrarlanmaz.
