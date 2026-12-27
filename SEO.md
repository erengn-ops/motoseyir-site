# Motoseyir — SEO Rehberi

Son güncelleme: 20 Ekim 2026 (`seo-2026-10-20` dalı). Alan adı: https://motoseyir-app.com (GitHub Pages, `CNAME`).
Site statik ve **üretilmiş**: 14 dil × 4 sayfa (anasayfa, özellikler, nasıl yapılır, AI CoRider) = 56 sayfa, ayrıca
2 gizlilik sayfası (elle), 2 reklam yönlendirme sayfası (`/indir/`, `/get/`, `noindex`) ve `404.html`. **25 Eki 2026'dan beri rehber merkezi var** (Bölüm 6: 6 dilde 19 sayfa).
Metinler `dil/*.json`, yapı `sablon/*.html`, SEO etiketleri `uret.py` içinde; ayrıntı için `README.md`.

## 1. Anahtar kelime haritası

**Veri kaynağı ve sınırı.** Google Search Console / Keyword Planner verisi yok (mülk yeni doğrulanıyor, bkz. Bölüm 4).
Talep göstergesi olarak Apple Ads **arama terimi raporu** (14 Motoseyir kampanyası, 20 Eyl – 19 Eki 2026; salt okuma) ve
`moto-rota/store/aso-kapsamli-2026-10-04.md` kullanıldı. Bu rakipler App Store aramasının gösterimleridir, Google web arama
hacmi değil; niyet olarak yakın ama birebir değil. Seçimler Search Console "Performans" raporu dolunca doğrulanmalı.
Rakip marka adları başlık/açıklama/H1'de kullanılmadı (reklamda rakip adları en çok gösterimi alıyor, ama sitede yeri yok).

Apple Ads 30 gün — jenerik (markasız) terimler, **gösterim / dokunuş / indirme**:

| Pazar | Terimler |
|---|---|
| TR | motosiklet navigasyon 206/24/11 · motosiklet rota 168/2/0 · motosiklet uygulaması 111/5/1 · moto rota 93/3/1 · motor turu 36/0/0 · kurye uygulaması 25 · rota planlayıcı 22 · motor rota 21/3/4 · kurye rotası 21 · motorcu uygulaması 20 · motor navigasyon 17/8/3 |
| US-CA + GB-IE | moto gps 143 · motorcycle app 87 · motorcycle route planner 27 · motorcycle ride app 13 · motorcycle gps 9 · twisty road 5 · motorcycle navigation 4 |
| DE/AT/CH | motorrad navi 35/6/1 · motorrad navigation 31/4/1 · motorradtouren 22 · motorrad routenplaner 5 · alpenpässe 5/1/1 |
| FR | gps moto 104/11/3 · balade moto 48/6/2 · gps moto gratuit 10/5/1 · itinéraires moto 6 |
| ES | gps moto 20 · app para moteros 11/3/2 · navegador para moto 4 · rutas en moto 3 |
| NL-BE | motor gps 24/2/1 · motor navigatie 4/1/0 |
| IT | moto gps 8 · navigatore moto 3 · percorsi moto 3 |

Türkçe + İngilizce harita (diğer 12 dilin karşılıkları `dil/*.json`'da; tablo altında):

| Sayfa | Birincil kelime | İkincil / uzun kuyruk | Not |
|---|---|---|---|
| `/` (TR) | motosiklet navigasyon | motosiklet rota, motor turu planlama, köy yolu, dağ geçidi, grup sürüşü, CarPlay, interkom, "motosiklet navigasyonu ücretsiz mi" (SSS) | Title "Motosiklet Navigasyon ve Rota Uygulaması" |
| `/en/` | motorcycle gps / motorcycle navigation | motorcycle route planner, motorcycle app, back roads, tour planning, mountain passes, group rides, CarPlay | EN pazarda "gps" gösterimi "navigation"ın ~30 katı → Title'da GPS, açıklamada navigation |
| `/ozellikler.html` | motosiklet navigasyon uygulaması özellikleri | en kısa rota, çok duraklı sıralama (kurye), efsane rotalar, tur günlüğü, interkom | H1 birincil kelimeyi taşıyor |
| `/nasil-yapilir.html` | motosiklet navigasyonu nasıl kullanılır | rota oluşturma, çok duraklı tur, sürüş kaydı, grup sürüşü | H1 marka sesinde bırakıldı (bkz. Bölüm 3) |
| `/corider.html` | AI CoRider | sesli motosiklet asistanı, kaskta sesli yol arkadaşı, yapay zekâ motosiklet | marka + niş |
| Yerel anasayfalar | DE motorrad navi · FR gps moto · IT navigatore moto · ES gps/navegador para moto · NL motor gps/motornavigatie · PL nawigacja motocyklowa · CS/SK navigace/navigácia na motorku · HU motoros navigáció · RO navigație moto · HR moto navigacija · EL πλοήγηση μοτοσυκλέτας | yukarıdaki arama terimleri + ASO notundaki yerel sıralama terimleri | |

Başlık ve açıklama (TR / EN, uzunluk: başlık ≤ 60, açıklama 140–160):

| Sayfa | TR başlık (karakter) | EN başlık (karakter) |
|---|---|---|
| anasayfa | Motosiklet Navigasyon ve Rota Uygulaması — Motoseyir (52) | Motorcycle GPS and Route Planner App — Motoseyir (48) |
| özellikler | Motosiklet Navigasyon Uygulaması Özellikleri — Motoseyir (56) | Motorcycle Navigation App Features — Motoseyir (46) |
| nasıl yapılır | Motosiklet Navigasyonu Nasıl Kullanılır? — Motoseyir (52) | How to Use Motoseyir Motorcycle Navigation, Step by Step (56) |
| AI CoRider | AI CoRider: Motosiklet İçin Sesli Yol Arkadaşı — Motoseyir (58) | AI CoRider — AI Voice Assistant for Motorcycles \| Motoseyir (59) |

Kelime kullanım ilkesi: birincil kelime title, meta description, ilk ekrandaki küçük başlık (hero eyebrow) ve metinde;
ikincil kelimeler description ve SSS'de doğal biçimde. Şişirme yapılmadı. TR anasayfanın görünür metninde "motosiklet
navigasyonu" ifadesi daha önce hiç geçmiyordu (yalnız description'da); eyebrow ve SSS ile eklendi.

## 2. Yapılan değişiklikler

Her şey `uret.py` + şablon + dil dosyaları üzerinden; üretilen 56 sayfa yeniden yazıldı. Tasarım, CSS, JS, görseller, video,
`/indir/` ve `/get/` (ölçüm işareti, `ct` işleme, bağlantılar) **değişmedi**; App Store bağlantıları (`pt`/`ct`) aynen duruyor.

- **Başlık ve açıklamalar (14 dil × 4 sayfa)**: 56 başlık ≤ 60, 56 açıklama 140–160 karakter (öncesinde 48 açıklama 160'ı
  aşıyordu, 241 karaktere kadar; 4 başlık 60'ı aşıyordu). Dil ve pazar terimleri yukarıdaki tabloya göre seçildi. Her dil
  için aynı dildeki sayfaların başlık ve açıklamaları tekil.
- **`og:*` ve `twitter:*`**: artık başlık ve açıklamayla birebir aynı (öncesinde 56 sayfanın 42'sinde og:description meta description'dan farklıydı; twitter:title/
  description/image yoktu); `og:image:width/height/type` eklendi (1200×630). Eski `og_*` dil anahtarları kaldırıldı.
  Tek yerde üretiliyor: `{{seo_head}}`.
- **robots meta**: `index,follow,max-image-preview:large,max-snippet:-1,max-video-preview:-1`.
- **JSON-LD** (`{{json_ld}}`, `uret.py` içinde `json_ld()`): `@graph` ile Organization (logo = uygulama simgesi 512×512, sameAs
  iki Instagram hesabı), WebSite, WebPage (`dateModified`, `primaryImageOfPage`), BreadcrumbList (alt sayfalarda),
  **MobileApplication** (iOS, NavigationApplication, ücretsiz + Pro teklifleri, `downloadUrl` = mevcut `pt`/`ct` bağlantısı,
  ekran görüntüleri) ve FAQPage (yalnız görünür SSS'si olan anasayfa ve AI CoRider). `aggregateRating` / `review` yok.
  Önceden anasayfada yalnız SoftwareApplication, AI CoRider'da WebPage+FAQPage vardı; özellikler ve nasıl yapılır
  sayfalarında hiç yoktu. Gizlilik sayfalarına WebPage+BreadcrumbList eklendi.
- **Anasayfaya görünür SSS** (`#sss`, 6 soru, 14 dilde): Motoseyir nedir, ücretsiz mi, diğer navigasyonlardan farkı, hangi
  ülkelerde çalışır, CarPlay, grupla sürüş. Yanıtların tamamı sitede zaten yazan olgular (fiyat bölümü, `s1_t`, `hero_micro`,
  `k5_p`, Pro listesi). Mevcut `.izgara` stili; yeni CSS yok. FAQPage JSON-LD aynı anahtarlardan üretiliyor, `seo-denetim.py`
  görünür metinle eşitliği doğruluyor.
- **Hero eyebrow** (anasayfa, 14 dil): "Motorcunun navigasyonu" → "Motosiklet navigasyonu" (yerel karşılıkları). H1 dokunulmadı.
- **Özellikler sayfası H1**: "Motoseyir motosiklet navigasyonu: bütün özellikler" (+13 dil). Nasıl yapılır H1'i marka sesinde kaldı.
- **İç bağlantılar**: özellikler ve nasıl yapılır şablonlarındaki göreli `index.html`, `corider.html` vb. bağlantılar, `/de/`
  gibi dillerde `/de/index.html` gibi kanonik sayfanın kopya adresine gidiyordu; kanonik adreslere çevrildi. Anasayfaya
  ("Uygulamada daha neler var" bölümünün altına) özellikler ve nasıl yapılır sayfalarına bağlam içi bağlantı eklendi.
- **Gizlilik sayfaları**: TR sayfada description, canonical, og/twitter ve JSON-LD yoktu; eklendi; başlık "Gizlilik Politikası
  ve Destek — Motoseyir". Dil yönlendirme betiği (Türkçe tarayıcı dili yoksa İngilizce sayfaya atar) arama motoru robotlarını
  artık yönlendirmiyor (aksi hâlde Googlebot Türkçe gizlilik sayfasını Türkçe göremeyebilir); insan ziyaretçi davranışı aynı.
- **`404.html`** (noindex, kökten bağlantılar): GitHub Pages bulunamayan adreslerde varsayılan sayfa yerine bunu gösterir.
- **Simgeler**: `img/apple-touch-icon.png` (180) ve `img/uygulama-simgesi-512.png` (Organization logosu), ikisi de
  `moto-rota/assets/icon.png`'den küçültüldü.
- **Sitemap**: `lastmod` 2026-10-20. 58 adres, hreflang grupları (14 dil + x-default) zaten tamdı. `/indir/`, `/get/`, `404`
  sitemap'te yok. **robots.txt**: `Allow: /` + sitemap; `/indir/` ve `/get/` robots ile engellenmedi (engellenirse `noindex`
  okunamaz); yorum satırı düzeltildi.
- **`seo-denetim.py`** (yeni, yalnız standart kütüphane): yayından önce `python3 uret.py && python3 seo-denetim.py`. Başlık/açıklama
  sınırları, og/twitter eşitliği, canonical, hreflang karşılıklılığı, JSON-LD (ayrışma, FAQPage = görünür SSS, puan/yorum yasağı),
  `<img>` alt/width/height, dahili bağlantı ve `#parça` hedefleri, sitemap tutarlılığı, noindex sayfaların sitemap dışı olması.
  Kasıtlı bozulmuş bir kopyada 8 hata türünün hepsini yakaladı.

Doğrulama (bu dalda): 61 HTML dosyası, 3.691 dahili bağlantı, 58 sitemap adresi, 56+2 JSON-LD bloğu → sorun yok. Yerelde
`python3 -m http.server` ile anasayfa, `/en/`, özellikler, AI CoRider, gizlilik, `/indir/`, `/get/`, `404.html` açıldı;
masaüstü ve 375 px'te SSS ve hero kontrol edildi, konsol hatası yok.

Canlı sitenin (19 Ekim) denetim bulguları, düzeltilenler: 48 açıklama 160'ı aşıyor; 4 başlık 60'ı aşıyor; 42 sayfada og:description
meta description'dan farklı; twitter:title/description/image yok; özellikler ve nasıl yapılır sayfalarında JSON-LD yok;
anasayfada yalnız SoftwareApplication; AI CoRider'da BreadcrumbList/Organization/WebSite yok; TR gizlilik sayfasında
description, canonical, og yok ve JS yönlendirmesi robotu da yönlendiriyor; alt sayfa menü bağlantıları kanonik olmayan
`/xx/index.html`'e gidiyor; 404 sayfası varsayılan GitHub sayfası. Canlıda zaten doğru olanlar: canonical, hreflang (14 dil +
x-default, karşılıklı), `<html lang>`, tek H1, görsel alt/width/height, `/indir/` ve `/get/` noindex, sitemap'te yok, www/http
→ https://motoseyir-app.com yönlendirmeleri.

## 3. Sahibin onaylaması gereken noktalar

- **H1 anasayfa**: "Virajı seven motorcu için." / "For riders who love a corner." marka sesinde bırakıldı. Birincil kelime
  başlıkta, description'da, eyebrow'da ve SSS'de var; H1'de yok. H1'e "motosiklet navigasyonu" eklemek hero'da 3–4 satıra
  uzatır ve kelime kelime animasyonu etkiler; isterseniz birlikte bakarız.
- **Platform**: SSS ve JSON-LD yalnız olguları söylüyor; JSON-LD `operatingSystem: iOS` (önceki gibi). Android sürümü canlıysa
  (`moto-rota` içinde Android simgeleri var) `operatingSystem`, Play bağlantısı ve SSS'ye "Android'de var mı" eklenmeli.
- **Yerel diller**: 14 dilin başlık/açıklama/SSS metinlerinin hepsi bu çalışmada yazıldı; sitedeki mevcut çevirilerin sözlüğünden
  (arayüz terimleri, mod adları) kuruldu, ama ana dili konuşan biri bakmalı; en çok HU, EL, RO, HR, SK, CS, PL için.
- **`nasil-yapilir-1.1.6-taslak.html`**: ana çalışma dizininde (`~/Claude/motoseyir-site`) takipsiz bir taslak duruyor. Depoya
  eklenip yayınlanırsa `noindex`'siz, sitemap dışı, `/nasil-yapilir.html`'in kopyası olarak indekslenebilir. Yayınlanacaksa
  `<meta name="robots" content="noindex">` ekleyin ya da depoya koymayın.
- `uret.py` başındaki "uygulama ABD'de yok" yorumu eski (ABD açık); EN sayfası vitrinsiz App Store adresi kullanıyor, bu doğru
  çalışıyor, yorum güncellenebilir.
- Organization `sameAs`: `@motoseyir.app` ve `@motoseyir.app.en`. Başka resmî hesap (X, YouTube, TikTok) varsa eklenir.

## 4. Search Console ve Bing Webmaster Tools

**Durum (20 Ekim 2026).** Çalışma başlarken motoseyir-app.com sahibin hiçbir Search Console hesabında kayıtlı değildi. Çalışma
sürerken `main`'e `googleaa63f7cc032e9462.html` eklendi (commit `1d682af`, "Search Console doğrulama dosyası": URL öneki mülkü,
HTML dosyası yöntemi) ve canlıda 200 dönüyor. Yani doğrulama dosyası hazır; Search Console'da **Doğrula**'ya basıldı mı kontrol
edin. **Bu dosyayı silmeyin** (silinirse doğrulama düşer). Bu dalda `seo-denetim.py` bu dosyayı HTML saymaz; sitemap'e girmez.

Aşağıdakiler, mülk hâlâ doğrulanmadıysa ya da ek mülk istenirse:

**A. Alan adı mülkü (ek olarak önerilen: http/https/www ve alt alan adlarının hepsini kapsar)**
1. https://search.google.com/search-console → "Mülk ekle" → **Alan adı** → `motoseyir-app.com`.
2. Google bir `TXT` kaydı verir (`google-site-verification=…`). Alan adının DNS yönetiminde (alan adı nerede alındıysa orada)
   kök (`@`) için bu TXT kaydını ekleyin; DNS yayılımı birkaç dakika–saat sürer, sonra **Doğrula**.
   Depoda değişiklik gerekmez (GitHub Pages'in A/CNAME kayıtları aynen kalır).

**B. URL öneki mülkü, HTML etiketi** (dosya yöntemi yerine ya da Bing için)
1. "Mülk ekle" → **URL öneki** → `https://motoseyir-app.com/` → doğrulama yöntemi **HTML etiketi**.
2. Verilen `<meta name="google-site-verification" content="XXXX">` değerini (yalnız `XXXX`) `uret.py` içindeki
   `DOGRULAMA["google-site-verification"]` alanına yazın; `python3 uret.py` etiketi yalnız Türkçe anasayfaya (`/`) koyar.
   Sonra commit + push; site yayına çıkınca (GitHub Pages ~1–2 dk, önbellek 10 dk) **Doğrula**.
3. Bing için aynı yol: `DOGRULAMA["msvalidate.01"]` (Bing "Search Console'dan içe aktar" ile de gelir, etiket gerekmez).

Doğrulama bittikten sonra:
1. Sol menü **Site Haritaları** → `sitemap.xml` → **Gönder** (58 adres, hreflang grupları dahil).
2. **URL Denetimi** → şu adresleri tek tek denetleyip "Dizine eklenmesini iste": `/`, `/en/`, `/corider.html`, `/en/corider.html`,
   `/ozellikler.html`, `/nasil-yapilir.html`, `/de/`, `/fr/`, `/it/`, `/es/` (günlük kota ~10; kalanını ertesi gün).
3. **Bing Webmaster Tools** → Search Console'dan içe aktarın (en kolayı) → Site haritası gönderin.
4. Yapısal veriyi https://search.google.com/test/rich-results ve https://validator.schema.org ile deneyin (anasayfa, `/corider.html`).
   MobileApplication için puan/yorum olmadığından zengin sonuç çıkmaz; bu beklenen ve doğru (sahte puan yok). FAQ zengin sonucu
   Google'da artık çoğu site için gösterilmiyor; SSS'nin değeri uzun kuyruk arama metni ve kullanıcı yanıtı.
5. 2–4 hafta sonra **Performans** raporu: sorgular ("motosiklet navigasyon", "motorcycle gps", "gps moto", "motorrad navi"),
   ülke kırılımı ve konum. Title/description'ları tıklama oranına göre ayarlayın; hacim varsayımları burada doğrulanır.
6. **Sayfa dizine alma** raporunda 56 sayfanın hepsinin (çok dilli kopyalar dahil) indekslendiğine bakın; "Tarandı, şu anda
   dizine eklenmiyor" çıkarsa çeviri sayfaları çok benzer bulunmuş demektir; önce TR/EN/DE/FR odaklanılabilir.

### Sahibinin kendisi yapacakları (site dışı)

1. **Search Console'da mülkü doğrulayın** (`googleaa63f7cc032e9462.html` zaten canlı; **Doğrula**'ya basın), isterseniz ek olarak Alan adı mülkünü (A) ekleyin; **site haritasını gönderin**, bağlantıların dizine alınmasını isteyin.
2. **Bing Webmaster'a** içe aktarın.
3. **Instagram biyografi bağlantıları**: `@motoseyir.app` → `https://motoseyir-app.com/`, `@motoseyir.app.en` → `https://motoseyir-app.com/en/`
   (reklam bağlantıları `/indir/` ve `/get/` ayrı, onlara dokunmayın). Böylece siteye gerçek bir dış bağlantı gelir.
4. **App Store ürün sayfası → web sitesi**: App Store Connect'teki "Pazarlama URL'si" (marketing URL) alanlarına TR için
   `https://motoseyir-app.com/`, İngilizce için `https://motoseyir-app.com/en/` yazılı mı kontrol edin (bu çalışmada ASC'ye bakılmadı).
5. **Gerçek dış bağlantılar**: motosiklet forumları, motor kulüpleri ve yayınlarda uygulamanın tanıtımı (marka adı + site adresi).
   Satın alınmış/sahte bağlantı ve yorum yok.
6. Yayından sonra Search Console'da **Core Web Vitals**'a birkaç hafta sonra bakın (anasayfa büyük videolu; hero afişi
   `preload` + `fetchpriority="high"`, videolar `preload="none"`).

## 5. Sonraki adımlar (öneri)

- Blog / rehber sayfaları: "motosiklet için en kısa rota", "Alp geçitleri rehberi", "Karadeniz motor turu rotası" gibi
  ülkeye ve rotaya özgü içerik, `1.600+ geçit` verisinden üretilen geçit sayfaları (`/gecit/stelvio` gibi) uzun kuyrukta
  asıl kazancı getirir; şu an sitede bu tür içerik yok. Geçit verisi (rakım, kapanma ayları, fotoğraf) hazır.
- TR "kurye" kümesi: App Store verisinde "kurye uygulaması / kurye rotası" arama var; ayrı bir "kurye için navigasyon" sayfası
  (çok duraklı sıralama) hem ASO'daki Kurye ürün sayfasını hem web aramasını besler.
- Search Console verisi gelince küçük pazarlar (PL HU SK HR GR RO) ve dönüşüm sorunu olan Avrupa için hangi dil sayfalarının
  görüntülendiğine bakıp çeviri kalitesini öncelikle oralarda iyileştirin.
- Yeni özellik/sürüm geldiğinde `faq_*` ve ilgili `*_aciklama` metinlerini güncelleyin; `python3 seo-denetim.py` sınırları kontrol eder.

## 6. Rehber merkezi (25 Eki 2026, `seo-icerik-2026-10-25` dalı)

**Neden.** Search Console 19–23 Eki: 38 gösterim, 11'i "motoseyir"; geri kalanı "applicazione itinerari moto", "app itinerari in moto". Marka dışı
aramada görünmemenin asıl sebebi içerik eksikliği: 56 sayfa yalnız ürünü anlatıyor, kullanıcının soru sorduğu konularda ("alp geçitleri motosiklet",
"motor turu nasıl planlanır", "balade moto") hiç sayfa yok. Rehber merkezi bu açığı kapatır; ürün her sayfada "kendi turunu çiz" rolüyle, hazır rotalar
yalnız ikincil cümlede anılır.

**Yapı.** `/rehber/` (TR), `/en/guides/`, `/de/ratgeber/`, `/fr/guides/`, `/it/guide/`, `/es/guias/`: her dilde bir ana sayfa + yazılar. `uret.py`
üretir; kaynak `icerik/*.json` (alanlar ve kurallar `REHBER-EKLE.md`). Her sayfada canonical, og/twitter, JSON-LD (`Organization`, `WebSite`,
`WebPage`+`Article` ya da `CollectionPage`, `BreadcrumbList`, görünür SSS varsa `FAQPage`), kaynak listesi ve tek bir Motoseyir bloğu (App Store
bağlantısı `ct=site-<kod>-rehber`). Aynı konunun dil eşleri hreflang grubu; yerel yazılar tek başına. Sitemap'e 19 adres eklendi (`lastmod` = yazının
`guncelleme` tarihi). Altbilgiye (TR, EN, DE, FR, IT, ES) ve bu dillerin anasayfasına "Rehber" bağlantısı eklendi; diğer 8 dilde sayfa değişmedi.

| Dil | Adres | Hedef sorgu |
|---|---|---|
| tr | `/rehber/turkiye-motosiklet-rotalari/` | türkiye motosiklet rotaları, motor turu rotaları |
| tr, en, de | `/rehber/motor-turu-planlama/`, `/en/guides/motorcycle-route-planner/`, `/de/ratgeber/motorradtour-planen/` | motor turu planlama · motorcycle route planner · motorradtour planen, motorrad routenplaner |
| tr | `/rehber/koy-yolu-motosiklet-rotasi/` | köy yolu motosiklet rotası |
| tr | `/rehber/turkiye-dag-gecitleri-motosiklet/` | türkiye dağ geçitleri motosiklet |
| en, de | `/en/guides/alpine-passes-motorcycle/`, `/de/ratgeber/alpenpaesse-motorrad/` | alpine passes motorcycle · alpenpässe motorrad |
| en, de | `/en/guides/furka-grimsel-susten-loop/`, `/de/ratgeber/drei-paesse-runde-furka-grimsel-susten/` | furka grimsel susten motorcycle · …motorrad |
| fr | `/fr/guides/balade-moto-grands-cols-france/` | balade moto, cols moto france |
| it | `/it/guide/passi-in-moto-stelvio-gavia-dolomiti/` | passi in moto, percorsi moto, stelvio |
| es | `/es/guias/rutas-en-moto-picos-de-europa/` | rutas en moto, picos de europa moto |

**Veri kaynakları.** (1) Uygulamanın kendi verisi (`moto-rota/src/data`): Türkiye hazır rotaları (durak, uzunluk), Avrupa efsane yollarının kaynaklı
olguları, geçit sayıları. (2) Her sayı yazının `kaynaklar` listesindeki sayfadan 25 Eki 2026'da yeniden okundu (işletme, turizm kurulu, belediye,
Vikipedi). Uygulamanın bazı değerleri kaynağa göre farklı çıktı ve YAZIDA KAYNAĞIN değeri kullanıldı: Iseran 2.764 m (Route des Grandes Alpes; tepe
levhası 2.770 m, uygulamanın efsane verisi 2.770), Susten "ilk Alp otomobil yolu" yerine kaynağın ifadesi, Galibier açılış ayları (iki kaynak çelişiyor,
ikisi de yazıldı).

**Doğrulanamayıp yazılmayanlar.** Grimsel yolundaki 30 km/sa galeri sınırı ve Nufenen açılış ayları (kaynak sayfaya erişilemedi); Pontón geçidinin
yüksekliği (kaynak vermiyor); Stelvio'nun Bormio tarafındaki viraj sayısı (Bormio 41, Vikipedi 34 diyor: yazıda "Bormio Turismo'ya göre 41" diye
atfedildi); Türkiye'de Zigana dışındaki yayla yollarının kış durumu.

**Haftalık akış.** `REHBER-KUYRUK.md` (19 konu, hedef sorgu + kaynak) ve `REHBER-EKLE.md` (adım adım); zamanlanmış görev için talimat taslağı
`REHBER-GOREV-TASLAGI.md` (görev KURULMADI; otomatik push kararı kullanıcıda).

**İzleme.** Yayından 2–4 hafta sonra Search Console › Performans: sayfa filtresi `/rehber/`, `/guides/`, `/ratgeber/`, `/guide/`, `/guias/`. Hangi yazı
hangi sorguda gösterim alıyorsa o yazının başlık/açıklamasını tıklama oranına göre ayarla; kuyruktaki sırayı gerçek sorgulara göre yeniden diz.
Yayın sonrası yeni adresler için URL Denetimi › "Dizine eklenmesini iste" (günlük kota ~10; ana sayfalar ve en alakalı 6–8 yazı).

## 7. Web tur üreticisi (25 Eki 2026, `web-tur-uretici` dalı)

Üç sayfa, tek hreflang kümesi (tr, en, de, x-default): `/tur-olusturucu/` (TR), `/en/motorcycle-route-generator/`, `/de/motorrad-rundtour-planen/`.
Metin `arac/tur-uretici.<kod>.json`, şablon `sablon/arac.html`, motor `m/tur/` (bkz. `tur-araci/README.md`). Aranan ifadeler: EN "motorcycle route generator",
"round trip planner/generator", "random motorcycle route generator"; DE "motorrad rundtour planen (kostenlos)"; TR "motosiklet tur oluşturucu".
JSON-LD: Organization + WebSite + WebPage + BreadcrumbList + WebApplication + FAQPage (görünür SSS ile birebir). Başlık ≤ 60, açıklama 140–160.
Bağlantılar: tüm TR/EN/DE sayfaların altbilgisi (rehber_footer), anasayfadaki Tur üret bölümü, rehber yazıları (`{@arac}`, `{@arac}#kesfet`).
`seo-denetim.py` araç sayfalarını tanır (`ARAC_YOLLARI`); `icerik-denetim.py` `arac/*.json`'ı da tarar. App Store `ct`: `site-web-tur` (araçtaki bütün mağaza bağlantıları),
altbilgi/üst düğme `site-<dil>-web-tur`. Play bağlantısı Android yayına girince `uret.py` `PLAY_BAGLANTISI`.
Yapılacak: Search Console'da üç adres için indeks isteği; gizlilik sayfalarına (TR/EN/DE) web aracının veri akışı paragrafı (araç sayfasının "Hangi veri nereye gider" bölümü taslak).

## 8. Geçit sayfaları (27 Eki 2026, `seo-gecit-sayfalari` dalı)

Uygulamanın geçit listesinden programatik sayfalar (`uret.py` › GEÇİT SAYFALARI). Hedef: geçit adıyla yapılan aramalar ("Stilfser Joch
Motorrad", "Independence Pass motorcycle", "Kop Geçidi") ve bölge listeleri ("mountain passes in Colorado", "Alpenpässe Schweiz").

| Dil | Dizin | Liste | Geçit |
|---|---|---|---|
| EN | `/en/passes/` | eyalet (≥3 geçit) ve Alp ülkesi: `/en/passes/colorado/`, `/en/passes/switzerland/` | ABD + Alpler: `/en/passes/<ad>/` |
| DE | `/de/paesse/` | Alp ülkesi: `/de/paesse/schweiz/` | Alpler: `/de/paesse/<ad>/` |
| TR | — | `/gecitler/` | Türkiye: `/gecitler/<ad>/` |

- **Veri:** `gecit/gecitler.json` (uygulamadan, `node gecit/veri.mjs`), ABD eyaleti `gecit/abd-eyalet.json` (`python3 gecit/eyalet.py`, ABD Nüfus
  Bürosu ters kodlayıcısı), fotoğraf `m/gecit/<id>.webp` (`python3 gecit/foto.py`, Commons'tan bir kez indirilir; sayfa üçüncü tarafa istek atmaz,
  atıf fotoğrafın altında). Metin `gecit/metin.<kod>.json`. Uygulamanın geçit listesi değişince üçü sırayla, sonra `uret.py`.
- **Sayfada yalnız veri:** rakım, eyalet/ülke, yol yüzeyi, kapanış ayları (yumuşak dille + "yola çıkmadan bak"), konum, kaynak; bunlardan
  hesaplanan sıra ("Colorado'daki 63 geçidin 2.'si") ve en yakın 6 geçit (≤120 km). Uydurma açılış tarihi / yol adı / puan yok.
- **Tur bağlantısı:** "Plan a loop over …" web tur oluşturucuyu `?bas=<enlem>,<boylam>&ad=<ad>` ile açar (başlangıç geçit; `m/tur/tur.js`).
- **App Store** `ct=seo-gecit`. **hreflang:** Alp geçidi ve Alp ülke listesi EN↔DE; ABD (EN) ve Türkiye (TR) tek dilli.
- **JSON-LD:** WebPage + TouristAttraction (GeoCoordinates, elevation, sameAs Wikipedia/OSM) + BreadcrumbList; listelerde CollectionPage + ItemList.
- Almanca/İngilizce yerleşik adı olan birkaç İtalyan/İsviçre geçidi o adla (`eksonim`: Stilfser Joch, Stelvio Pass, Großer Sankt Bernhard…).
- Rehber yazılarından bağlantı: `{@gecitler}` yer tutucusu (alpler, uc-gecit, turkiye-gecitleri); altbilgide "Mountain passes / Alpenpässe / Dağ geçitleri".
- Yayından sonra: Search Console'a sitemap'i yeniden gönder; birkaç liste sayfası için URL Denetimi → dizine eklenmesini iste. 4–6 hafta sonra
  Performans'ta `/passes/` ve `/paesse/` sorgularına bak; gösterimi olmayan geçit sayfaları ince içerik sayılıyorsa listeyi daralt (ör. yalnız fotoğraflı).

## 9. 4 Aralık 2026 turu (SEO + GEO, bütün diller)

**Dil eşitliği (tur başında).** Ana sayfa, özellikler, nasıl yapılır ve AI CoRider 14 dilde var. Web rota planlayıcı (`/tur-olusturucu/`,
`/en/motorcycle-route-generator/`, `/de/motorrad-rundtour-planen/`) ve uygulamadaki tur üreticinin tanıtımı (`/tur-uret/`, `/en/tour-generator/`,
`/de/tourengenerator/`) yalnız TR/EN/DE. Rehber 6 dilde (TR 7, EN 9, DE 7 adres; FR/IT/ES dizin + 1 yazı). Karşılaştırma TR/EN/DE. Geçitler
EN/DE/TR'deydi. NL, PL, CS, SK, HU, RO, HR, EL'de yalnız dört ürün sayfası var. Hakkında / veri sayfaları TR/EN/DE.

**Yapılanlar.**
- **Geçitler FR/IT/ES:** `/fr/cols/`, `/it/passi/`, `/es/puertos/` — 535 Alp geçidi + 6 ülke listesi + dizin, her dilde. Metin `gecit/metin.{fr,it,es}.json`;
  yerel ad (`eksonim`: Colle del Gran San Bernardo, Passo del Rombo, Paso del Stelvio …), ülke adı/edatı (`ulke_in`), sıra eki (1er/2e, 2°, 2.º).
  Alp geçidi, Alp ülke listesi ve dizin sayfası artık EN/DE/FR/IT/ES beşli hreflang kümesi (x-default EN). Web tur aracı bu dillerde yok:
  "tur" bağlantıları İngilizce araca gider, metin "(en anglais / in inglese / en inglés)" diyor. FR/IT/ES altbilgisine geçit dizini girdi.
- **Yol numarası (bütün geçit sayfaları):** `gecit/yol.py` geçidin OSM düğümünden geçen `highway` yollarının `ref` ve `name` etiketini Overpass'tan
  okur → `gecit/yol.json`; sayfada "Yol / Road / Straße / Route / Strada / Carretera" satırı (ör. Stelvio: SS38 · Strada Statale 38 dello Stelvio).
  İsviçre'de çıplak sayı "Hauptstrasse 19" biçiminde. Veri yoksa satır çıkmaz. 945 geçidin 815'inde (Alp+ABD+TR) veri var. `llms-full.txt` geçit tablosunda da var.
- **Dizine girme eşiği:** Vikipedi maddesi, fotoğraf, kapanış ayı ve toprak yol bilgisinin HİÇBİRİ olmayan geçit sayfası (yalnız koordinat +
  rakım) `noindex,follow` ve sitemap dışı (`gecit_dizinlenir`): 34 Alp + 18 ABD geçidi, her dilde. TR geçitleri il/ilçe taşıdığı için eşik dışı.
  Sayfalar durur, liste ve "yakın geçitler" bağlantıları çalışır. 4–6 hafta sonra Search Console › Sayfalar: "Tarandı, dizine eklenmedi" sayısı
  düşmüyorsa eşiği fotoğraf + Vikipedi'ye sıkılaştır.
- **Sitemap dizini:** `/sitemap.xml` artık sitemap dizini (adres aynı; GSC/Bing'e yeniden gönderme gerekmez ama "yeniden gönder" zararsız).
  Parçalar: `sitemap-sayfalar.xml`, `sitemap-rehber.xml`, `sitemap-gecit-{en,de,tr,fr,it,es}.xml`. Dizindeki lastmod = parçadaki en yeni sayfa.
  `seo-denetim.py` dizini ve parçaları okuyor (lastmod tutarlılığı, 50.000 sınırı).
- **lastmod düzeltmeleri:** gizlilik TR/EN/DE 18 Kas → 24 Kas (o gün metin değişmişti), veri kaynakları 23 Eki → 18 Kas. Geçit sayfaları 4 Ara
  (Yol satırı gerçekten yeni içerik).
- **robots.txt:** arama motorları (Googlebot, Bingbot, DuckDuckBot, YandexBot), yapay zekâ arama robotları ve eğitim robotları (GPTBot, ClaudeBot,
  anthropic-ai, Google-Extended, Applebot-Extended, CCBot, meta-externalagent, Amazonbot, cohere-ai, Bytespider) açıkça `Allow: /`
  (kullanıcı kararı; 8 Kas'taki "eğitim robotu kararı verilmedi" notunun yerine). `llms.txt` / `llms-full.txt` adresleri yorum satırında.
- **llms-full.txt (yeni):** llms.txt + EN/TR ürün sayfalarının, bütün dillerdeki rehber ve karşılaştırma yazılarının tam görünür metni
  (`<main>`'den, Markdown) + her geçit sayfası için bir tablo satırı (ad, bölge, rakım, kapanış, yol, adres). `uret.py` › `llms_full_txt`.
- **llms.txt:** özellik satırı (Back roads/Coast, Tur üret, en uygun sıra, geçit haritası ve kapanış uyarısı, grup + interkom, AI CoRider, CarPlay,
  tur günlüğü + 3B tekrar, sürüşte canlı konum bağlantısı), sitede listelenen son sürüm (anasayfa sürüm notlarından), geçit dizininin beş dili.
- **Şema:** rehber dizinlerinde `ItemList` (yazılar); geçitte `containedInPlace` ülke adı artık o dilde ("IT" yerine "Italia").
  Zaten doğru olanlar: Article (author/publisher = Organization, datePublished/dateModified, inLanguage), FAQPage = görünür SSS,
  MobileApplication `operatingSystem: iOS 16.4+, Android` + iki teklif + App Store/Play indirme adresleri, Organization `sameAs` (iki Instagram, App
  Store, Play). YouTube/TikTok resmî Motoseyir hesabı doğrulanamadığı için eklenmedi.
- **hesap-silme:** Google Play silme adresi `noindex` yapıldı (denetimde 15 hata veriyordu: og/JSON-LD/hreflang yok; aramada yeri yok).

**Bilerek yapılmayanlar.** Web tur aracı ve tanıtımı FR/IT/ES'ye çevrilmedi (aracın 28 KB arayüz metni + JS dil desteği; ayrı iş). NL…EL için
rehber/araç sayfası yok (Search Console'da bu dillerde gösterim yok; önce veri). Karşılaştırma sayfaları 24 Kas'ta yazıldı, yeniden yazılmadı;
TomTom Rider / MyRoute-app satırı kuyrukta (#23). Ana sayfa H1'i marka sesinde (Bölüm 3); "Motoseyir nedir" cevabı SSS'nin ilk sorusu ve
llms.txt'nin ilk paragrafı. Geçit sayfalarının şablon metni (çeşitlendirilmiş çapa/açıklama) değişmedi.

## 10. 8 Aralık 2026: ABD geçit sayfaları (sıra turu)

Search Console (ABD, 8 Kas–5 Ara): geçit sorgularında 8–15. sıra, 1.848 gösterimde 8 tık; niyet "rakım kaç / nerede / … motorcycle route".
Bütün ABD geçitlerinde (EN, 295 sayfa) şablon değişti; kaynak `uret.py` › `gecit_abd_parca`, metin `gecit/metin.en.json` › `abd`:
- İlk cümle doğrudan cevap: "<Pass> is a mountain pass in <County>, <State>, at X ft (Y m) on <yol> between <A> and <B>." Fit önce (ABD), Avrupa geçitlerinin EN sayfaları metre önce kaldı.
- Başlık "<Pass> (<State>): Elevation, Location & Road" (aynı eyalette aynı ad varsa ilçeyle); açıklama ilk cümleyle başlar, rakım arama sonucunda görünür.
- Kısaca tablosu: ilçe, en yakın kasabalar (mil), yol numarası ABD yazımıyla (I-90, US-395, SH-12, SR-20, County Road / Forest Road).
- SSS + FAQPage: rakım (kaynak + USGS 3DEP denetimi), nerede (ilçe, yol, kasabalara mil + yön, koordinat), kışın açık mı (yalnız kapanış verisi ya da Interstate varsa; eyaletin yol durumu sayfasına bağlantı), asfalt mı, motosiklet (yalnız elle yazılan üç sayfa).
- Guanella / Boreas / Loveland: başlık "… Motorcycle Route", kaynaklı motosiklet bölümü (`gecit/abd-ek.json`).

**Veri:** `gecit/abd.py` → `gecit/abd.json` (ham önbellek `gecit/abd-ham.json`, git dışı). İlçe: Nüfus Bürosu ters kodlayıcısı. Rakım: Vikipedi bilgi kutusu ve
OSM değeri, USGS 3DEP (epqs.nationalmap.gov) ile geçit noktasında karşılaştırılır; 120 ft içinde uyuşanlardan 3DEP'e en yakını gösterilir, öteki kaynak ≥ 20 ft
farklıysa SSS'de anılır; hiçbiri uyuşmuyorsa listelenen değer + 3DEP notu (11 geçit, `kontrol`). Kasabalar: USGS GNIS tüzel kasaba (+ 16 km içindeki
sayım yerleşimi), OSRM yol mesafesi, "between" yalnız A→B rotası geçidin 800 m yakınından geçiyorsa. Elle ekler (`abd-ek.json`): eyalet yol durumu sayfaları,
Disautel/Desautel yazımı, Monida (I-15, eyalet sınırı), Sherwin (US-395), Boreas (Forest Road 33). Uygulamanın geçit listesi değişince: `node gecit/veri.mjs`,
`python3 gecit/eyalet.py`, `python3 gecit/abd.py`, `python3 uret.py`.

## 11. 8 Aralık 2026: geçit sayfalarında sürücü kartı + yeni tasarım dili

**Ne:** bütün geçit sayfalarında (EN ABD + Alpler, DE/FR/IT/ES Alpler, TR; 3.139 sayfa) giriş paragrafının hemen altında "sürücü kartı":
küçük harita (sitenin kendi karo ucu + web tur aracının MapLibre'si, kart ekrana yaklaşınca ve sayfa yüklendikten sonra; veri tasarrufu/2G'de
hiç yüklenmez; atıf köşede), uygulamanın gerçek "Dağ geçitleri" ekranı (`m/gecit-kart-{en,tr}.webp`, 240 px), uygulamada olan dört şey
(kapalı geçit uyarısı, rotada yağmur uyarısı + rota/navigasyonun TR/Avrupa/ABD'de ücretsiz olduğu, Tur üret kapalı geçidi atlar, geçilen geçit
işaretlenir; hepsi moto-rota kodundan doğrulandı) ve tek düğme. Dipteki "… in the Motoseyir app" bölümünden aynı paragraf (`uyg_p2`) çıktı;
orada kısa tekrar + iki mağaza düğmesi kaldı. Title, H1, meta, JSON-LD, H2/H3 metinleri, iç bağlantılar değişmedi (betikle 3.139 sayfada eski/yeni karşılaştırıldı).
Kod: `uret.py` › `gecit_kart`, `m/gecit-harita.js`, metin `gecit/metin.<kod>.json` › `gecit.kart`, stil `style.css` › "Geçit sayfaları".

**Kampanya:** kart düğmesi `https://apps.apple.com/app/id6792549131?pt=128439797&ct=seo-gecit-kart&mt=8`; Android'de (`data-play`, `m/z.js`)
Play `referrer=utm_source%3Dseo-gecit-kart`. Dipteki ve liste sayfalarındaki düğmeler `ct=seo-gecit` kaldı.

**Nasıl ölçülür:** App Store Connect › Uygulama Analizi › Kaynaklar › Kampanyalar: `seo-gecit-kart` (kart) ile `seo-gecit` (dip) yan yana;
sayfa görüntüleme → indirme oranı. Play Console › Edinme raporu › UTM kaynağı `seo-gecit-kart`. Site sayacı (`m/z.js`) mağaza tıklamasını
sayfa yoluyla `magaza` olarak yazar (hangi düğme olduğunu ayırmaz; ayrım ASC/Play kampanyasından). Kartın öncesi için karşılaştırma: aynı iki kampanyada 8 Ara öncesi yalnız `seo-gecit` vardı.

**Bilerek konmayanlar:** canlı zirve havası (uygulamanın kaynağı MET Norway; şartları tarayıcıdan doğrudan çağrıyı istemiyor, önbellekli vekilimiz yok),
viraj etiketi (geçit yolunun kıvrımlılığına dair veri yok), derin bağlantı (uygulamada evrensel bağlantı yok; düğme mağazaya gider).

**Tasarım dili:** geçit, liste ve dizin sayfaları karşılaştırma sayfalarının (24 Kas) bileşenlerine taşındı: açık petrol degrade üst bölüm,
16 px kart + petrol gölge, büyük harfli petrol etiket, kart SSS, anasayfanın çizgili satır listesi (yakın geçitler, eyalet/ülke listeleri),
petrol degrade uygulama kutusu. Yeni renk/yarıçap yok.

## 10. Rakip "alternative" sayfaları ve kampanya adları (14 Ara 2026)

**Kalıp.** `icerik/alt-<rakip>.<dil>.json`, `"karsilastirma": true` + `"alternatif": "<rakip id>"` + `"magaza_etiket": "seo-alt-<rakip>"`.
İki sütun (Motoseyir + rakip), beş uygulamalı karşılaştırmanın kriterleri, ağırlıkları ve 0–5 kuralı (`veri/karsilastirma.json`).
Rakip hücreleri `veri/alternatif.json`da, her hücrede kaynak adresi (`k`, derleme zorunlu tutar) ve dosyada tek kontrol tarihi;
sayfada "Facts about X checked on …" satırı bu tarihten. Bölümler: tablo → puanlama → kime hangisi (rakibin iyi olduğu kartlar dahil)
→ fiyat (RAKAM YOK: rakibin kendi sayfası + `{@anasayfa}#fiyat`) → geliştiricinin kendi anlatımı → SSS (gerçek sorular) → kaynaklar.
İlk ekranda tek ana düğme (`r_alt_cta`, `data-play` ile Android'de Play) + fiyat bağlantısı. Rakip logosu/ekranı YOK (baş harf rozeti),
App Store puanı YOK. Motoseyir hücreleri koddan, MAĞAZADAKİ sürümün dalından: çevrimdışı harita VAR (Pro; iPhone 21 Eki 2026 6c473d15 / 1.1.9, Android 23 Eki f508cdf3; tur ya da çerçevelenen bölge indirilir, sinyal gidince navigasyon ona geçer) → 5 puan.
**Uyarı:** `~/Claude/moto-rota` çalışma kopyası eski bir dalda olabilir (14 Ara 2026: `surum-115`, orada bayrak hâlâ `false` → yanlış "henüz yok" yazıldı, aynı gün düzeltildi). Bayrağı/kapıyı çalışma kopyasından okuma: iTunes lookup (id=6792549131) ile mağaza sürümünü bul, `app.json` sürümü ona eşit dalı seç (`git show <dal>:src/services/ozellikBayraklari.ts`), dal değiştirme.
Rakip eski adla aranıyorsa `rakipler[].diger_ad` (RISER → Cardo Ride); `icerik-denetim.py` onu da izinli sayar.
Yeni rakip: önce otomatik tamamlamada "<ad> alternative" var mı bak (yoksa sayfa açma), sonra hücreleri rakibin kendi
sayfalarından doldur, `SIRA-TAKIP.md`ye satır aç.

**Kampanya adları (`ct`, hepsinde `pt=128439797`).** `seo-alt-rever`, `seo-alt-kurviger` (EN+DE), `seo-alt-riser`, `seo-alt-detecht`,
`seo-alt-calimoto` (DE); Play'de `referrer=utm_source=<ct>`. App Store bağlantısı vitrinsiz: `apps.apple.com/app/id6792549131?...`.
TR sayfası açılırsa `seo-alt-<rakip>-tr`. Var olanlar değişmedi: `site-<kod>` (anasayfa, özellikler, nasıl, CoRider, yasal),
`site-<kod>-rehber`, `seo-compare-<kod>`, `seo-gecit` / `seo-gecit-kart`, `site-<kod>-tur-uret`, `site-<kod>-web-tur`,
`site-<kod>-hakkinda`, `canli-izle`.

**Düğme/fiyat denetimi (14 Ara 2026).** Bütün sayfa türlerinde üst çubukta görünür "İndir" düğmesi (`data-play`) ve menüde
`#fiyat` bağlantısı var; `/indir/`, `/get/` (yönlendirme, noindex), 404 ve eski geçit adreslerinin yönlendirme sayfaları hariç.
Tek eksik: karşılaştırma sayfalarının fiyat kartı/kaynak listesindeki Motoseyir App Store bağlantıları `pt`/`ct` taşımıyordu →
`kendi_magaza_etiketle` rehber sayfalarındaki her Motoseyir App Store `href`ine sayfanın `ct`sini ekler (JSON-LD'ye dokunmaz).
Sitede blog/haber sayfa türü yok (blog uygulama içinde).

## 11. TR geçitleri: "nerede / kaç km / yol durumu" soru sorguları (14 Ara 2026)

ABD turunun (38b30ff4) TR karşılığı, şablon düzeyinde bütün TR geçitlerinde (`gecit_tr_sss`, `_gecit_yapi`, `gecit/metin.tr.json`):
ilk cümle il/ilçe + iki yerleşim + yol numarası + rakım; başlık "<Geçit> nerede? Rakım …"; açıklama aynı cevapla (uzunsa önce merkez, sonra yol düşer);
soru başlıklı SSS + FAQPage (nerede, rakım, hangi yol, kaç km, asfalt mı, kışın açık mı / yol durumu).
- Yol numarası OSM'den: `gecit/yol.json`, numarası olmayanlara `gecit/yol-ek.tr.json` (Overpass, 60 m). D-xxx / O-xx olduğu gibi; il yolu NN-NN yalnız NN ilin plaka koduysa
  (`IL_PLAKA`); başka biçim (ör. "300-20") yazılmaz. İki yerleşim OSM yol adından ("A - B yolu"; "Eski …" ve çok adlı kayıtlar alınmaz).
- "Kaç km" yalnız OSRM yol mesafesiyle (gecit/merkez.tr.json); kuş uçuşu hiçbir yerde yol mesafesi diye yazılmaz.
- Rakımın ikinci kaynağı NASA SRTM 30 m (`gecit/srtm.tr.json`); fark ≥ 80 m ise rakım cevabı SRTM değerini ayrıca söyler, sayfa değeri değişmez.
- Yol durumu için canlı veri yok: KGM Kapalı Yollar (yol.kgm.gov.tr/kapaliyollar/) ve Yol Durumu sayfalarına bağlantı.
- Sürücü kartı, harita ve EN/DE/FR… geçit metinleri değişmedi.

## 12. Geçitlerde tıklama deneyi ve çevrimdışı harita cevapları (27 Ara 2026)

36 geçit sayfasının başlığı, açıklaması ve ilk ekranı değişti, 17 benzer sayfa kontrol olarak ellenmedi. Gruplar, eski ve yeni başlıklar, taban
sayılar: SIRA-TAKIP.md. Ölçüm 10 Ocak 2027; o güne kadar geçit şablonuna ve `style.css` dosyasına dokunma. Yalnız deney sayfaları:
`gecit_deney()` / `gecit_profil()` (uret.py). llms.txt'e çevrimdışı harita ve ekran satırları eklendi.
