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
| motorrad routenplaner | uygulama/araç | `/de/motorrad-rundtour-planen/` | 37,4 (67); `/de/` de aynı sorguya çıkıyor | ADAC Maps, calimoto (App Store), Kurviger | `/de/` başlığında öbek yok, anasayfadan araca giden bağlantılar zaten "Motorrad Routenplaner" yazısıyla; tek hedef araç sayfası | 2026-12-19 |
| motorrad routenplaner kostenlos | araç | `/de/motorrad-rundtour-planen/` | 31,4 (16) | easyROUTES X, calimoto (App Store), netzwelt "10 besten Touren-Apps" | 5 Ara: "normal bir harita uygulamasıyla planlanır mı?" sorusu (otomatik tamamlamadaki "google maps" alt niyeti; rakip adı kuralı gereği ad yazılmadı) | 2026-12-19 |
| motorrad navi app | uygulama | `/de/` | 51,3 (9) | ölçülmedi | — | 2026-12-19 |
| motorradtour planen | bilgi | `/de/ratgeber/motorradtour-planen/` | 33,2 (9) | schieb.de, motorradonline Tourenplaner-Vergleich | — | 2026-12-19 |
| motorcycle route planner | araç | `/en/motorcycle-route-generator/` | 38 (12) | calimoto, Kurviger, Motobit (App Store) | — | 2026-12-19 |
| motorcycle route planner free | araç | `/en/motorcycle-route-generator/` | 25,9 (12) | calimoto, Kurviger (OSM wiki), Nav-on-Bike | 5 Ara: aynı "harita uygulaması" sorusu (EN) | 2026-12-19 |
| random motorcycle route generator | araç | `/en/motorcycle-route-generator/` | 6,1 (12) | ölçülmedi | — (ilk sayfada; tut) | 2026-12-19 |
| sherwin summit | bilgi | `/en/passes/sherwin-summit/` | 10,5 (79) | ölçülmedi | — | 2026-12-19 |
| bozeman pass | bilgi | `/en/passes/bozeman-pass/` | 14,2 (62) | ölçülmedi | — | 2026-12-19 |
| stilfser joch motorrad (schwierigkeitsgrad / anfänger) | bilgi | `/de/ratgeber/alpenpaesse-motorrad/` (Stelvio'nun DE yazısı yok) | gösterim yok | motorradundreisen, ADAC Südtirol-Pässe, motorradonline | kuyruğa: DE Stilfser Joch yazısı (REHBER-KUYRUK 1. sıra) | 2026-12-19 |
| motorradtouren alpen | bilgi | henüz yok (REHBER-KUYRUK 2) | gösterim yok | ölçülmedi | kuyrukta | 2026-12-19 |
| motosiklet rotaları istanbul | bilgi | henüz yok (REHBER-KUYRUK 3) | gösterim yok | ölçülmedi | kuyrukta (otomatik tamamlamada "motosiklet rotaları istanbul / izmir / ankara") | 2026-12-19 |
| best motorcycle roads in colorado | bilgi | henüz yok (REHBER-KUYRUK 4) | gösterim yok | ölçülmedi | kuyrukta | 2026-12-19 |
| picos de europa en moto | bilgi | `/es/guias/rutas-en-moto-picos-de-europa/` | 47,8 (25) | ölçülmedi | — | 2026-12-19 |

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
