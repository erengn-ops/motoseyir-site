#!/usr/bin/env python3
"""Motoseyir tanıtım sitesi — çok dilli sayfa üreticisi.

Çalıştırma (depo kökünden):

    python3 uret.py

Ne yapar: `sablon/` altındaki HTML şablonlarını `dil/<kod>.json` metinleriyle
doldurup 14 dilde sayfa yazar. Türkçe KÖKE (index.html, ozellikler.html,
nasil-yapilir.html) — eski adresler bozulmasın diye. Diğer diller
`/<kod>/index.html` gibi alt yollara. Ayrıca sitemap.xml ve robots.txt
yeniden yazılır.

Rehber sayfaları (25 Eki 2026): `icerik/hub.<kod>.json` + `icerik/<grup>.<kod>.json` + `sablon/rehber.html` → `<dil>/<rehber dizini>/…`
(bkz. aşağıdaki «REHBER / BLOG» bölümü ve REHBER-EKLE.md).

Yalnız Python 3 standart kütüphanesi kullanılıyor; kurulum gerektirmez.

ELLE DÜZENLENMEZ: kökteki ve dil klasörlerindeki sayfalar (rehber dizinleri dahil) bu betiğin
çıktısıdır. Metin değişikliği `dil/<kod>.json`, yapı değişikliği `sablon/`
içine yazılır, sonra betik yeniden koşturulur.

ELLE TUTULANLAR (betik dokunmaz): gizlilik/index.html (TR tam politika),
gizlilik/en/index.html (İngilizce özet), gizlilik/de/index.html (Almanca),
impressum/index.html (Almanca) ve impressum/en/index.html (Legal notice) — sitemap'e yine bu betik yazar, indir/index.html, style.css, img/,
CNAME.
"""

from __future__ import annotations

import json
import statistics
import re
from pathlib import Path

KOK = Path(__file__).resolve().parent
SABLON = KOK / "sablon"
DIL = KOK / "dil"
ALAN = "https://motoseyir-app.com"
UYGULAMA_ID = "6792549131"
SAGLAYICI = "128439797"  # App Store Connect kampanya sağlayıcı kimliği (pt)
# MobileApplication düğümü (18 Kas 2026): `inLanguage` sayfanın dili DEĞİL, uygulama arayüzünün dilleri (pl/el… sayfada
# arayüz İngilizce); `operatingSystem` iOS tarafı Xcode IPHONEOS_DEPLOYMENT_TARGET ile aynı. Android 22 Kas 2026'dan beri
# Google Play'de yayında (PLAY_PAKET).
UYGULAMA_DILLERI = ["tr", "en", "de", "fr", "it"]
UYGULAMA_OS = "iOS 16.4+, Android"
YIL = "2026"
# DÜRÜST TARİHLER (8 Kas 2026): küresel "bugün" sabiti YOK. Her sayfanın dateModified/lastmod değeri O SAYFANIN gerçek içerik
# değişikliğinin tarihidir (git: `git log -1 --format=%cs -- <kaynak>`); yalnız CSS/şablon/JSON-LD düzeltmesi tarihi ilerletmez.
# Rehber/araç/tanıtım sayfalarında tarih kendi içerik dosyasındaki `guncelleme` alanında; aşağıdakiler elle tutulan sayfalar.
# Bir sayfanın METNİ gerçekten değişince ilgili satırı o günün tarihine çek.
STATIK_GUNCELLEME = {
    "index.html": "2026-12-30",         # 29 Ara: gizlilik özetinde WhatsApp uyarısı; 25 Ara: Güvenlik bölümü, 1.3.1–1.5.0 sürüm notları
    "ozellikler.html": "2026-12-30",    # 29 Ara: Güvenlik kümesinde WhatsApp uyarısı (Pro); 25 Ara: SOS, acil kişiler, ani duruş
    "nasil-yapilir.html": "2026-11-22",  # 22 Kas: abo4 — Pro'yla 5 dk CoRider tadımı
    "corider.html": "2026-11-22",        # 22 Kas: Pro'da 5 dk tadım, sonrası paket (1.2.2'den beri)
}
# Tek dilde metin değişince yalnız o dilin tarihi ilerler (5 Ara 2026: DE anasayfa "Motorrad Navi App" SSS'si).
# 25 Ara 2026: bütün dillerin anasayfası değişti, DE satırı (5 Ara) düştü.
STATIK_DIL_GUNCELLEME: dict[tuple[str, str], str] = {}


def statik_tarih(dosya: str, kod: str) -> str:
    return STATIK_DIL_GUNCELLEME.get((kod, dosya), STATIK_GUNCELLEME[dosya])


ELLE_GUNCELLEME = {  # elle tutulan sayfalar (gizlilik, impressum): son içerik commit'i
    "/gizlilik/": "2026-12-30", "/gizlilik/en/": "2026-12-30", "/gizlilik/de/": "2026-12-30",  # 29 Ara: ani duruşta gruba haber; 28 Ara: Android aramasında Google Places (1.5.1)
    "/impressum/": "2026-10-21", "/impressum/en/": "2026-10-21",
    "/veri-kaynaklari/": "2026-11-18",  # 18 Kas: "7 gün deneme" sözü kalktı (git log)  # yalnız TR, hreflang eşi yok (18 Kas: sitemap'e alındı)
}

# Şablon adı -> (çıktı dosya adı, sitemap changefreq, sitemap priority)
SAYFALAR = {
    "index.html": ("index.html", "weekly", "1.0"),
    "ozellikler.html": ("ozellikler.html", "monthly", "0.8"),
    "nasil-yapilir.html": ("nasil-yapilir.html", "monthly", "0.6"),
    # AI CoRider sayfası (19 Eki 2026): koyu, kendi tasarımı — `sablon/corider.html` + `dil/corider.<kod>.json`
    # (anasayfa metinleri de okunur: k4_*, a4_*, c_*); stil `m/corider.css`, hareket `m/corider.js`.
    "corider.html": ("corider.html", "monthly", "0.8"),
}

# DİLLER — sıra hem dil seçicide hem sitemap'te bu sırayla görünür.
#
# vitrin: App Store ülke vitrini. Uygulama ABD'de YOK; İngilizce sayfa bu
# yüzden vitrinsiz adres kullanıyor — Apple onu okuyanın kendi mağazasına
# yönlendiriyor, "bu ülkede yok" duvarına çarpmıyor.
#
# hreflang'de x-default İngilizce: listede olmayan bir dille gelen ziyaretçi
# İngilizce sayfayı görsün.
DILLER = [
    {"kod": "tr", "ad": "Türkçe", "lang": "tr", "og": "tr_TR", "vitrin": "tr"},
    {"kod": "en", "ad": "English", "lang": "en", "og": "en_GB", "vitrin": None},
    {"kod": "de", "ad": "Deutsch", "lang": "de", "og": "de_DE", "vitrin": "de"},
    {"kod": "fr", "ad": "Français", "lang": "fr", "og": "fr_FR", "vitrin": "fr"},
    {"kod": "it", "ad": "Italiano", "lang": "it", "og": "it_IT", "vitrin": "it"},
    {"kod": "es", "ad": "Español", "lang": "es", "og": "es_ES", "vitrin": "es"},
    {"kod": "nl", "ad": "Nederlands", "lang": "nl", "og": "nl_NL", "vitrin": "nl"},
    {"kod": "pl", "ad": "Polski", "lang": "pl", "og": "pl_PL", "vitrin": "pl"},
    {"kod": "cs", "ad": "Čeština", "lang": "cs", "og": "cs_CZ", "vitrin": "cz"},
    {"kod": "sk", "ad": "Slovenčina", "lang": "sk", "og": "sk_SK", "vitrin": "sk"},
    {"kod": "hu", "ad": "Magyar", "lang": "hu", "og": "hu_HU", "vitrin": "hu"},
    {"kod": "ro", "ad": "Română", "lang": "ro", "og": "ro_RO", "vitrin": "ro"},
    {"kod": "hr", "ad": "Hrvatski", "lang": "hr", "og": "hr_HR", "vitrin": "hr"},
    {"kod": "el", "ad": "Ελληνικά", "lang": "el", "og": "el_GR", "vitrin": "gr"},
]

# Hareketli anasayfa (14 Eki 2026): yalnız TR ve EN anasayfası yeni tasarımda —
# `sablon/anasayfa.html` + `dil/anasayfa.<kod>.json`; stil/hareket `m/a.css`, `m/a.js` (+ ortak `m/h.js`).
# 18 Eki 2026: `dil/anasayfa.<kod>.json`u olan her dil yeni tasarıma geçer; olmayan eski şablonla
# (`sablon/index.html`) üretilmeye devam eder.
HAREKETLI_ANASAYFA = tuple(sorted(y.stem.split(".")[1] for y in (Path(__file__).resolve().parent / "dil").glob("anasayfa.*.json")))

# Yeni anasayfanın /m/ altındaki dile bağlı görselleri (ekran-*-<kod>.webp, gezi-<kod>.mp4, tani-<kod>.jpg):
# o dilin dosyası yoksa İngilizcesi kullanılır.
M_DILLI = re.compile(r'(/m/[a-z0-9-]+-)([a-z]{2})(\.(?:webp|jpg|png|mp4))')

# TELEFON DEMO KLİPLERİ (19 Eki 2026): şablonda `<img data-demo="<ad>" …>` işaretli ekran görüntüsü, o dilin klibi VARSA
# (`m/demo-<ad>-<kod>.mp4`) yerinde `<video>` ile değişir; yoksa işaret silinir, durağan görüntü olduğu gibi kalır.
# Klipler uygulamanın arayüz dilini gösterir (Türkçe metin) — başka dilin sayfasına Türkçe klip KONMAZ; o dilin klibi
# çekilince `m/demo-<ad>-<kod>.{mp4,webp}` (+ isteğe bağlı `-hevc.mp4`) dosyalarını koymak yeter, betik değişmez.
# `data-demo-ilk`: sayfanın ilk ekranındaki telefon — kapak (`poster`) doğrudan yazılır, video yükleme bittikten sonra başlar
# (bkz. m/a.js "telefon demoları"). Öteki kapaklar görünmeye yakın yüklenir (`data-poster`). `<noscript>` JS'siz durağan
# görüntüyü korur (a.css `.tel>noscript>img`).
# `type`ta TAM kodek dizisi: Chrome çıplak "hvc1"i reddeder (canPlayType "") ve sessizce H.264'e düşer; Safari ikisini de kabul eder.
# Klipler HEVC Main, seviye 5.0, ana kademe, hvc1 etiketli (ffprobe: profile=Main level=150).
HEVC_KODEK = "hvc1.1.6.L150.B0"
DEMO_IMG = re.compile(r'<img\b[^>]*?\bdata-demo="([a-z0-9-]+)"[^>]*>')
DEMO_ISARET = re.compile(r'\s+data-demo(?:-ilk)?(?:="[^"]*")?')
ALT = re.compile(r'\balt="([^"]*)"')


# Sürüm notları (22 Kas 2026): anasayfanın #yenilikler bölümü `dil/anasayfa.<kod>.json` içindeki "surumler" listesinden
# üretilir — [{"no": "1.3.0", "tarih": "Kasım 2026", "maddeler": [...]}, ...], en yenisi başta. Metinler App Store
# Connect'teki o sürümün "Yenilikler" metninden (her dilin kendi yereli). İlk YENILIK_GORUNUR sürüm açık, kalanı katlanır kutuda.
YENILIK_GORUNUR = 4


def yenilikler_html(v: dict) -> str:
    def surum(s: dict) -> str:
        maddeler = "".join(f"<li>{m}</li>" for m in s["maddeler"])
        return (f'<article class="surum" data-g><header><b>{s["no"]}</b><time>{s["tarih"]}</time></header>\n'
                f'        <ul class="d">{maddeler}</ul></article>')
    liste = v["surumler"]
    ust = "\n      ".join(surum(s) for s in liste[:YENILIK_GORUNUR])
    if len(liste) <= YENILIK_GORUNUR:
        return ust
    alt = "\n        ".join(surum(s) for s in liste[YENILIK_GORUNUR:])
    return f'{ust}\n      <details class="surum-eski"><summary>{v["yeni_onceki"]}</summary>\n        {alt}\n      </details>'


def demolari_yerlestir(html: str, kod: str) -> str:
    def degistir(m: re.Match) -> str:
        etiket, ad = m.group(0), m.group(1)
        durag = DEMO_ISARET.sub("", etiket)  # işaretsiz durağan görüntü
        if not (KOK / f"m/demo-{ad}-{kod}.mp4").exists():
            return durag
        ilk = "data-demo-ilk" in etiket
        kaynak = ""
        if (KOK / f"m/demo-{ad}-{kod}-hevc.mp4").exists():  # HEVC önce; a.js çözemeyen cihazda eler
            kaynak += f'<source data-src="/m/demo-{ad}-{kod}-hevc.mp4" type=\'video/mp4; codecs="{HEVC_KODEK}"\'>'
        kaynak += f'<source data-src="/m/demo-{ad}-{kod}.mp4" type="video/mp4">'
        kapak = ""
        if (KOK / f"m/demo-{ad}-{kod}.webp").exists():
            kapak = f' {"poster" if ilk else "data-poster"}="/m/demo-{ad}-{kod}.webp"'
        alt = ALT.search(etiket)
        etiket_alt = f' aria-label="{alt.group(1)}"' if alt and alt.group(1) else ""
        video = (f'<video data-demo{" data-demo-ilk" if ilk else ""} muted loop playsinline preload="none"{kapak}'
                 f' width="1320" height="2868"{etiket_alt}>{kaynak}</video>')
        return f"{video}<noscript>{durag}</noscript>"

    return DEMO_IMG.sub(degistir, html)


VARSAYILAN = "tr"  # köke yazılan dil
X_DEFAULT = "en"

# /indir/ ve /get/ reklam yönlendirme sayfaları `noindex`; robots.txt ile ENGELLENMEZ (engellenirse
# arama motoru noindex etiketini göremez). Sitemap'te de yoklar.
# 8 Kas 2026 (GEO): yapay zekâ arama/yanıt robotları AÇIKÇA izinli.
# 4 Ara 2026 (SEO+GEO turu, kullanıcı: "robots'a eğitim+arama botları açık izin"): eğitim robotları (GPTBot, ClaudeBot,
# Google-Extended, CCBot, Applebot-Extended …) ve arama motoru robotları da AÇIKÇA izinli. Bu bloklar `*` ile aynı sonucu verir;
# amaç niyeti belgelemek ve genel kural ileride daraltılırsa bu robotların dışarıda kalmaması. Kapatmak için ilgili robota
# ayrı `Disallow: /` bloğu yaz.
AI_ARAMA_ROBOTLARI = ("OAI-SearchBot", "ChatGPT-User", "PerplexityBot", "Perplexity-User", "Claude-SearchBot", "Claude-User", "Applebot")
AI_EGITIM_ROBOTLARI = ("GPTBot", "ClaudeBot", "anthropic-ai", "Google-Extended", "Applebot-Extended", "CCBot", "meta-externalagent",
                       "Amazonbot", "cohere-ai", "Bytespider")
ARAMA_MOTORLARI = ("Googlebot", "Bingbot", "DuckDuckBot", "YandexBot")
ROBOTS = (f"# Motoseyir tanıtım sitesi — {ALAN}/\nUser-agent: *\nAllow: /\n\n"
          "# Arama motorları: izinli\n"
          + "".join(f"User-agent: {r}\nAllow: /\n\n" for r in ARAMA_MOTORLARI)
          + "# Yapay zekâ arama ve yanıt robotları: izinli\n"
          + "".join(f"User-agent: {r}\nAllow: /\n\n" for r in AI_ARAMA_ROBOTLARI)
          + "# Yapay zekâ eğitim robotları: izinli (4 Ara 2026 kararı)\n"
          + "".join(f"User-agent: {r}\nAllow: /\n\n" for r in AI_EGITIM_ROBOTLARI)
          + f"# Yapay zekâ için özet: {ALAN}/llms.txt · tam metin: {ALAN}/llms-full.txt\n"
          + f"Sitemap: {ALAN}/sitemap.xml\n")


def dil_bilgisi(kod: str) -> dict:
    for d in DILLER:
        if d["kod"] == kod:
            return d
    raise KeyError(kod)


def cikti_dizin(kod: str) -> Path:
    """Türkçe köke, diğerleri /<kod>/ altına."""
    return KOK if kod == VARSAYILAN else KOK / kod


def sayfa_yolu(kod: str, dosya: str) -> str:
    """Sayfanın alan adına göre yolu — '/', '/ozellikler.html', '/de/' gibi."""
    on = "" if kod == VARSAYILAN else f"/{kod}"
    return f"{on}/" if dosya == "index.html" else f"{on}/{dosya}"


def magaza_baglantisi(kod: str, etiket: str = "") -> str:
    """App Store kampanya bağlantısı.

    `pt` (sağlayıcı) olmadan `ct` App Store Connect'te hiç görünmüyor — ikisi
    birlikte yazılıyor. `ct` dil başına ayrı, indirmenin hangi dildeki
    sayfadan geldiği ayrışsın diye. `etiket` verilirse `ct=site-<kod>-<etiket>`
    (rehber sayfaları `rehber`: indirme rehberden mi geldi ayrışsın).
    """
    vitrin = dil_bilgisi(kod)["vitrin"]
    yol = f"/{vitrin}/app/id{UYGULAMA_ID}" if vitrin else f"/app/id{UYGULAMA_ID}"
    ct = f"site-{kod}" + (f"-{etiket}" if etiket else "")
    return f"https://apps.apple.com{yol}?pt={SAGLAYICI}&amp;ct={ct}&amp;mt=8"


# GOOGLE PLAY (22 Kas 2026): Android sürümü Play'de yayında. Her App Store düğmesinin yanında aynı ağırlıkta bir Play düğmesi
# durur. Play bağlantısı App Store bağlantısından türetilir: aynı kampanya etiketi (`ct`) Play'de `referrer=utm_source=<ct>`
# olur, `hl` sayfanın dili. Düğme metni dil dosyasındaki `btn_play` (Google'ın resmî rozet ifadesi).
PLAY_PAKET = "com.batuhanengin.motorota"
PLAY_BAGLANTISI = f"https://play.google.com/store/apps/details?id={PLAY_PAKET}"
APPLE_SVG = ('<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M16.4 12.6c0-2.4 2-3.5 2-3.6-1.1-1.6-2.8-1.8-3.4-1.8-1.4-.15-2.8.85-3.5.85s-1.8-.8-3-.8c-1.5 0-3 .9-3.8 2.3-1.6 2.8-.4 7 1.2 9.3.8 1.1 1.700 2.400 2.900 2.300 1.200 0 1.600-.7 3-.7s1.800.7 3 .7 2-1.100 2.800-2.300c.9-1.300 1.200-2.500 1.300-2.600-.1 0-2.500-1-2.500-3.600zM14.200 5.500c.6-.8 1.100-1.800.9-2.900-.9 0-2 .6-2.700 1.400-.6.700-1.100 1.800-1 2.800 1 .1 2.100-.5 2.800-1.300z"/></svg>')
PLAY_SVG = ('<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3.61 1.81 13.79 12 3.61 22.19a1 1 0 0 1-.61-.92V2.73a1 1 0 0 1 .61-.92zm10.89 10.9 2.3 2.3-10.94 6.33 8.64-8.63zm3.2-3.2 2.8 1.62a1 1 0 0 1 0 1.73l-2.8 1.63L15.2 12l2.5-2.49zM5.86 2.66 16.8 8.99l-2.3 2.3-8.64-8.63z"/></svg>')


def play_esi(magaza: str, kod: str | None = None) -> str:
    """App Store bağlantısının Google Play eşi (HTML'e yazılacak biçimde, `&amp;`). `ct` → `referrer=utm_source=<ct>`."""
    m = re.search(r"[?&](?:amp;)?ct=([A-Za-z0-9_-]+)", magaza)
    ek = f"&amp;hl={kod}" if kod else ""
    if m:
        ek += f"&amp;referrer=utm_source%3D{m.group(1)}"
    return PLAY_BAGLANTISI + ek


def magaza_dugmeleri(magaza: str, kod: str | None, metin: dict, sinif: str = "btn", ikon: bool = True) -> str:
    """Yan yana App Store + Google Play düğmeleri (aynı sınıf, aynı ağırlık; 24 Kas 2026: anasayfadaki gibi simgeli)."""
    a, g = (APPLE_SVG, PLAY_SVG) if ikon else ("", "")
    return (f'<a class="{sinif}" href="{magaza}">{a}{metin["btn_store"]}</a>'
            f'<a class="{sinif}" href="{play_esi(magaza, kod)}">{g}{metin["btn_play"]}</a>')


def gizlilik_url(kod: str) -> str:
    """Gizlilik politikası TR; İngilizce ve Almanca (21 Eki 2026) ayrı sayfalarda."""
    return {"en": "/gizlilik/en/", "de": "/gizlilik/de/"}.get(kod, "/gizlilik/")


def impressum_url(kod: str) -> str:
    """Impressum / Legal notice (21 Eki 2026): Almanca asıl metin, İngilizce sayfalar İngilizcesine gider."""
    return "/impressum/en/" if kod == "en" else "/impressum/"


def alternatifler(dosya: str) -> str:
    """hreflang bloğu: 14 dil + x-default. Her sayfada tam liste."""
    satir = []
    for d in DILLER:
        satir.append(
            f'<link rel="alternate" hreflang="{d["lang"]}" '
            f'href="{ALAN}{sayfa_yolu(d["kod"], dosya)}">'
        )
    satir.append(
        f'<link rel="alternate" hreflang="x-default" '
        f'href="{ALAN}{sayfa_yolu(X_DEFAULT, dosya)}">'
    )
    return "\n".join(satir)


def dil_secici(kod: str, dosya: str, metin: dict, yol=None) -> str:
    """Başlıktaki dil listesi.

    <details> ile: bayrak yok (bayrak dili değil ülkeyi anlatır), JavaScript
    yok, dil adları kendi dilinde. Kapalıyken tek satır yer tutuyor.
    `yol`: verilirse hedef adres `yol(dil_kodu)`'ndan gelir (rehber sayfaları).
    """
    yol = yol or (lambda k: sayfa_yolu(k, dosya))
    bu = dil_bilgisi(kod)
    ogeler = []
    for d in DILLER:
        if d["kod"] == kod:
            ogeler.append(f'<li><span aria-current="true">{d["ad"]}</span></li>')
        else:
            ogeler.append(
                f'<li><a href="{yol(d["kod"])}" lang="{d["lang"]}" '
                f'hreflang="{d["lang"]}">{d["ad"]}</a></li>'
            )
    liste = "\n    ".join(ogeler)
    # Dil adı ayrı <span>: dar ekranda yalnız kod kalıyor (bkz. style.css
    # `.dil-ad`). Başlık satırı 375 px'te taşıyordu — ad gizlenince sığıyor.
    return (
        '<details class="dil-sec">\n'
        f'  <summary aria-label="{metin["dil_sec_etiket"]}">'
        f'<span class="dil-kod">{kod.upper()}</span>'
        f'<span class="dil-ad">{bu["ad"]}</span></summary>\n'
        "  <ul>\n    " + liste + "\n  </ul>\n"
        "</details>"
    )


def dil_altbilgi(kod: str, dosya: str, yol=None) -> str:
    """Altbilgideki düz dil listesi — arama motorları ve JS'siz gezinme için."""
    yol = yol or (lambda k: sayfa_yolu(k, dosya))
    ogeler = []
    for d in DILLER:
        if d["kod"] == kod:
            ogeler.append(f'<li><strong lang="{d["lang"]}">{d["ad"]}</strong></li>')
        else:
            ogeler.append(
                f'<li><a href="{yol(d["kod"])}" lang="{d["lang"]}" '
                f'hreflang="{d["lang"]}">{d["ad"]}</a></li>'
            )
    return '<ul class="dil-liste">\n  ' + "\n  ".join(ogeler) + "\n</ul>"


# ---------------------------------------------------------------------------------------------------------------------
# ORTAK KABUK (24 Kas 2026, kullanıcı: "sitede her şeyi ana sayfa kimliğine göre getirmek lazım, bi de Guides'ı ana ekranda
# da görememiştim"). Bütün sayfaların üst menüsü ve alt bilgisi buradan: anasayfadaki logo + menü + dil seçici + İndir düğmesi,
# dar ekranda ☰ (JS'siz <details>). Stil: m/kabuk.css (AI CoRider'da m/corider.css'in koyu kabuğu).
# Şablonda `{{ust_kabuk_<etkin>}}` / `{{alt_kabuk_<etkin>}}` yazılır; doldur() bunları değerlerden (dil kodu, store, dil_secici,
# dil_altbilgi) üretir. <etkin>: ana (anasayfa: bölüm bağlantıları sayfa içi), arac, tanitim, corider, rehber, nasil, ozellikler,
# sayfa (menüde karşılığı olmayan sayfa). Menü sırası: ürün (tur oluşturucu, rota, geçitler, AI CoRider) → karar (fiyat) →
# öğrenme (nasıl çalışır, rehberler). Rehber dizini 6 dilde var; öteki 8 dilde Rehberler bağlantısı İngilizce dizine gider
# (etiket o dilde, hreflang="en").
# ---------------------------------------------------------------------------------------------------------------------
REHBER_ETIKET_YEDEK = {"nl": "Gidsen", "pl": "Poradniki", "cs": "Průvodce", "sk": "Sprievodcovia", "hu": "Útmutatók",
                       "ro": "Ghiduri", "hr": "Vodiči", "el": "Οδηγοί"}
_ana_metin_onbellek: dict = {}


def ana_metin(kod: str) -> dict:
    """dil/<kod>.json + dil/anasayfa.<kod>.json (menü etiketleri ikisine dağılmış)."""
    if kod not in _ana_metin_onbellek:
        m = json.loads((DIL / f"{kod}.json").read_text(encoding="utf-8"))
        a = DIL / f"anasayfa.{kod}.json"
        if a.exists():
            m = {**m, **json.loads(a.read_text(encoding="utf-8"))}
        _ana_metin_onbellek[kod] = m
    return _ana_metin_onbellek[kod]


def rehber_menu_hedef(kod: str) -> tuple:
    """(adres, etiket, ek nitelik) — o dilin rehber dizini, yoksa İngilizce dizin."""
    hub, _ = rehber_veri()
    if kod in hub:
        return rehber_hub_yolu(kod), hub[kod]["ui"]["rehber"], ""
    return rehber_hub_yolu("en"), REHBER_ETIKET_YEDEK.get(kod, hub["en"]["ui"]["rehber"]), ' hreflang="en"'


def menu_ogeleri(kod: str, etkin: str) -> str:
    m = ana_metin(kod)
    ev = "" if etkin == "ana" else sayfa_yolu(kod, "index.html")
    r_href, r_ad, r_ek = rehber_menu_hedef(kod)
    ogeler = []
    if kod in arac_veri():
        ogeler.append(("arac", arac_yol(kod), arac_veri()[kod]["ui"]["ekmek_son"], ""))
    ogeler += [("rota", f"{ev}#rota", m["m_rota"], ""), ("gecit", f"{ev}#gecit", m["m_gecit"], ""),
               ("corider", sayfa_yolu(kod, "corider.html"), "AI CoRider", ""), ("fiyat", f"{ev}#fiyat", m["m_fiyat"], ""),
               ("nasil", sayfa_yolu(kod, "nasil-yapilir.html"), m["nav_nasil"], ""), ("rehber", r_href, r_ad, r_ek)]
    return "".join(f'<li><a href="{h}"{ek}{" aria-current=" + chr(34) + "page" + chr(34) if a == etkin else ""}>{t}</a></li>'
                   for a, h, t, ek in ogeler)


def ust_kabuk(kod: str, etkin: str, store: str, play: str, dil_sec: str) -> str:
    m = ana_metin(kod)
    sinif = "ust" if etkin in ("ana", "tanitim") else "ust acik"  # video bandlı sayfalarda çubuk bandın üstünde saydam başlar (m/a.js)
    logo = "#top" if etkin == "ana" else sayfa_yolu(kod, "index.html")
    ogeler = menu_ogeleri(kod, etkin)
    return (f'<header class="{sinif}" id="ustbar">\n  <div class="ust-ic">\n'
            f'    <a class="logo" href="{logo}" aria-label="Motoseyir"><img src="/img/favicon.png" alt="" width="28" height="28">MOTO<em>SEYİR</em></a>\n'
            f'    <nav class="ust-nav" aria-label="{m["nav_etiket"]}"><ul class="menu">{ogeler}</ul></nav>\n'
            f'    <div class="ust-sag">\n      {dil_sec}\n'
            f'      <a class="btn btn-kucuk" href="{store}" data-play="{play}">{m["btn_indir"]}</a>\n'
            f'      <details class="mmenu"><summary aria-label="{m["nav_etiket"]}"><span class="mmenu-ik"></span></summary>'
            f'<nav class="mmenu-panel" aria-label="{m["nav_etiket"]}"><ul onclick="this.closest(\'details\').open=false">{ogeler}</ul></nav></details>\n'
            f'    </div>\n  </div>\n</header>')


def alt_kabuk(kod: str, etkin: str, store: str, play: str, dil_alt: str) -> str:
    m = ana_metin(kod)
    ev = "" if etkin == "ana" else sayfa_yolu(kod, "index.html")
    logo = "#top" if etkin == "ana" else sayfa_yolu(kod, "index.html")
    r_href, r_ad, r_ek = rehber_menu_hedef(kod)
    insta = m.get("insta_url", "https://www.instagram.com/motoseyir.app/")
    ogeler = (f'<li><a href="{sayfa_yolu(kod, "ozellikler.html")}">{m["footer_tum_ozellikler"]}</a></li>'
              f'<li><a href="{sayfa_yolu(kod, "corider.html")}">AI CoRider</a></li>'
              f'<li><a href="{r_href}"{r_ek}>{r_ad}</a></li>' + arac_footer(kod) +
              f'<li><a href="{sayfa_yolu(kod, "nasil-yapilir.html")}">{m["nav_nasil"]}</a></li>'
              f'<li><a href="{gizlilik_url(kod)}">{m["nav_gizlilik"]}{m.get("gizlilik_tr_notu", "")}</a></li>'
              f'<li><a href="{impressum_url(kod)}">{m["nav_impressum"]}</a></li>'
              f'<li><a href="{ev}#yenilikler">{m["nav_yenilikler"]}</a></li><li><a href="{ev}#iletisim">{m["nav_iletisim"]}</a></li>'
              f'<li><a href="{insta}">Instagram</a></li><li><a href="{store}">App Store</a></li><li><a href="{play}">Google Play</a></li>')
    return (f'<footer class="alt">\n  <div class="alt-ic">\n    <div>\n'
            f'      <p><a class="logo" href="{logo}" aria-label="Motoseyir"><img src="/img/favicon.png" alt="" width="28" height="28">MOTO<em>SEYİR</em></a></p>\n'
            f'      <p style="margin-top:10px">© {YIL} Motoseyir. {m["footer_haklar"]}</p>\n    </div>\n'
            f'    <ul>{ogeler}</ul>\n'
            f'    <div class="dil-altbilgi"><span>{m["footer_diller"]}</span>\n      {dil_alt}\n    </div>\n  </div>\n</footer>')


KABUK = re.compile(r"\{\{(ust|alt)_kabuk_([a-z]+)\}\}")


def kabuk_doldur(sablon: str, degerler: dict) -> str:
    """Şablondaki {{ust_kabuk_<etkin>}} / {{alt_kabuk_<etkin>}} yer tutucularını ortak kabukla değiştir."""
    if not KABUK.search(sablon):
        return sablon
    kod = degerler.get("dil_kodu") or next(d["kod"] for d in DILLER if d["lang"] == degerler["lang"])
    store = str(degerler["store"])
    play = degerler.get("play") or play_esi(store, kod)

    def yap(mt):
        if mt.group(1) == "ust":
            return ust_kabuk(kod, mt.group(2), store, play, degerler["dil_secici"])
        return alt_kabuk(kod, mt.group(2), store, play, degerler["dil_altbilgi"])
    return KABUK.sub(yap, sablon)


# Elle tutulan sayfaların kabuğu (24 Kas 2026): gövdeye dokunulmaz; yalnız <!--kabuk-ust-->…<!--/kabuk-ust--> ve
# <!--kabuk-alt-->…<!--/kabuk-alt--> arası her koşuda yeniden yazılır (işaret yoksa <body> sonrasına / </body> öncesine eklenir).
# Değer: (sayfanın dili, o sayfanın öteki dillerdeki eşleri).
ELLE_KABUK = {
    "gizlilik/index.html": ("tr", {"en": "/gizlilik/en/", "de": "/gizlilik/de/"}),
    "gizlilik/en/index.html": ("en", {"tr": "/gizlilik/", "de": "/gizlilik/de/"}),
    "gizlilik/de/index.html": ("de", {"tr": "/gizlilik/", "en": "/gizlilik/en/"}),
    "impressum/index.html": ("de", {"en": "/impressum/en/"}),
    "impressum/en/index.html": ("en", {"de": "/impressum/"}),
    "veri-kaynaklari/index.html": ("tr", {}),
}


def elle_kabuk_yaz() -> int:
    yazilan = 0
    for yol, (kod, esler) in ELLE_KABUK.items():
        p = KOK / yol
        if not p.exists():
            continue
        t = p.read_text(encoding="utf-8")
        metin = json.loads((DIL / f"{kod}.json").read_text(encoding="utf-8"))
        es = {kod: "/" + yol[: -len("index.html")], **esler}

        def dil_yolu(k, es=es):
            return es.get(k) or sayfa_yolu(k, "index.html")
        store = magaza_baglantisi(kod)
        play = play_esi(store, kod)
        ust = ust_kabuk(kod, "sayfa", store, play, dil_secici(kod, "", metin, dil_yolu))
        alt = alt_kabuk(kod, "sayfa", store, play, dil_altbilgi(kod, "", dil_yolu))
        if "<!--kabuk-ust-->" not in t:
            t = t.replace("<body>", "<body>\n<!--kabuk-ust--><!--/kabuk-ust-->", 1)
        if "<!--kabuk-alt-->" not in t:
            t = t.replace("</body>", "<!--kabuk-alt--><!--/kabuk-alt-->\n</body>", 1)
        t = re.sub(r"<!--kabuk-ust-->.*?<!--/kabuk-ust-->", lambda _: f"<!--kabuk-ust-->\n{ust}\n<!--/kabuk-ust-->", t, count=1, flags=re.S)
        t = re.sub(r"<!--kabuk-alt-->.*?<!--/kabuk-alt-->", lambda _: f"<!--kabuk-alt-->\n{alt}\n<!--/kabuk-alt-->", t, count=1, flags=re.S)
        t = varliklari_surumle(t)
        if t != p.read_text(encoding="utf-8"):
            p.write_text(t, encoding="utf-8")
            yazilan += 1
    return yazilan


GORSEL = re.compile(r'(src=")((?:\.\./)?img/)([a-z0-9][a-z0-9._-]*\.(?:jpg|png))(")')


def gorselleri_yerelle(html: str, kod: str) -> str:
    """Dili olan ekran görüntüsü varsa onu kullan, yoksa ortak TR görseli.

    Yerelleştirilmiş kareler `img/<kod>/<ad>` altında duruyor (uygulama
    deposundaki `store/screenshots/yeni-<dil>` setlerinden). Dosya yoksa
    şablondaki ortak yol olduğu gibi kalıyor — yeni bir dilin kareleri
    eklendiğinde bu betiği değiştirmek gerekmiyor, dosyayı koymak yeterli.
    """
    if kod == VARSAYILAN:
        return html

    def degistir(m: re.Match) -> str:
        on, yol, ad, kapa = m.groups()
        if (KOK / "img" / kod / ad).exists():
            return f"{on}{yol}{kod}/{ad}{kapa}"
        # Kendi karesi olmayan dilde uygulama İngilizce açılıyor (arayüz tr/en/de/fr/it), o yüzden önce İngilizce kare (25 Ara 2026).
        if (KOK / "img" / "en" / ad).exists():
            return f"{on}{yol}en/{ad}{kapa}"
        return m.group(0)

    return GORSEL.sub(degistir, html)


EKSIK = re.compile(r"\{\{([a-z0-9_]+)\}\}")


def doldur(sablon: str, degerler: dict, nerede: str) -> str:
    """{{anahtar}} yer tutucularını değiştir.

    Metinler kaçışlanmıyor: değerler bizim yazdığımız, içinde kasıtlı olarak
    <strong>, <span class="vurgu">, <br> gibi satır içi HTML var (bkz.
    README). Kullanıcıdan gelen veri yok.
    """
    if "store" in degerler and "play" not in degerler:
        degerler = {**degerler, "play": play_esi(str(degerler["store"]), degerler.get("dil_kodu") or degerler.get("lang"))}
    if "{{apple_svg}}" in sablon or "{{play_svg}}" in sablon:
        degerler = {"apple_svg": APPLE_SVG, "play_svg": PLAY_SVG, **degerler}
    cikti = kabuk_doldur(sablon, degerler)
    for anahtar, deger in degerler.items():
        cikti = cikti.replace("{{" + anahtar + "}}", str(deger))
    kalan = sorted(set(EKSIK.findall(cikti)))
    if kalan:
        raise SystemExit(f"HATA {nerede}: karşılığı olmayan anahtar(lar): {', '.join(kalan)}")
    return cikti


def sitemap() -> str:
    """Tüm sayfalar + hreflang grupları.

    Google hreflang'i sitemap'ten de okuyor; her <url> kendi grubunun tamamını
    (kendisi dahil) listeliyor — eksik listeleme sinyali geçersiz kılıyor.
    """
    parca = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        "<!--",
        "  Motoseyir tanıtım sitesi — sitemap. OTOMATİK ÜRETİLDİ: python3 uret.py",
        "  Elle düzenlemeyin; dil listesi ve sayfalar uret.py içinde.",
        "-->",
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"',
        '        xmlns:xhtml="http://www.w3.org/1999/xhtml">',
    ]

    def grup(dosya: str) -> list[str]:
        satir = []
        for d in DILLER:
            satir.append(
                f'    <xhtml:link rel="alternate" hreflang="{d["lang"]}" '
                f'href="{ALAN}{sayfa_yolu(d["kod"], dosya)}"/>'
            )
        satir.append(
            f'    <xhtml:link rel="alternate" hreflang="x-default" '
            f'href="{ALAN}{sayfa_yolu(X_DEFAULT, dosya)}"/>'
        )
        return satir

    for sablon_adi, (dosya, sik, oncelik) in SAYFALAR.items():
        alt = grup(dosya)
        for d in DILLER:
            parca.append("  <url>")
            parca.append(f'    <loc>{ALAN}{sayfa_yolu(d["kod"], dosya)}</loc>')
            parca.append(f"    <lastmod>{statik_tarih(dosya, d['kod'])}</lastmod>")
            parca.append(f"    <changefreq>{sik}</changefreq>")
            parca.append(f"    <priority>{oncelik}</priority>")
            parca.extend(alt)
            parca.append("  </url>")

    parca.extend(rehber_sitemap())
    parca.extend(arac_sitemap())
    parca.extend(tanitim_sitemap())
    parca.extend(gecit_sitemap())
    parca.extend(ozel_sitemap())

    # Elle tutulan sayfalar: gizlilik (TR tam metin + EN + DE) ve Impressum (DE + EN).
    GZ = [("tr", "/gizlilik/"), ("en", "/gizlilik/en/"), ("de", "/gizlilik/de/")]
    IM = [("de", "/impressum/"), ("en", "/impressum/en/")]
    for yol, esler, varsayilan in (
        ("/gizlilik/", GZ, "/gizlilik/en/"),
        ("/gizlilik/en/", GZ, "/gizlilik/en/"),
        ("/gizlilik/de/", GZ, "/gizlilik/en/"),
        ("/impressum/", IM, "/impressum/en/"),
        ("/impressum/en/", IM, "/impressum/en/"),
    ):
        parca.append("  <url>")
        parca.append(f"    <loc>{ALAN}{yol}</loc>")
        parca.append(f"    <lastmod>{ELLE_GUNCELLEME[yol]}</lastmod>")
        parca.append("    <changefreq>yearly</changefreq>")
        parca.append("    <priority>0.3</priority>")
        for lang, hedef in esler:
            parca.append(
                f'    <xhtml:link rel="alternate" hreflang="{lang}" href="{ALAN}{hedef}"/>'
            )
        parca.append(
            f'    <xhtml:link rel="alternate" hreflang="x-default" href="{ALAN}{varsayilan}"/>'
        )
        parca.append("  </url>")
    # Veri kaynakları ve atıflar (elle tutulan, tek dil): hreflang yok.
    parca += ["  <url>", f"    <loc>{ALAN}/veri-kaynaklari/</loc>", f"    <lastmod>{ELLE_GUNCELLEME['/veri-kaynaklari/']}</lastmod>",
              "    <changefreq>yearly</changefreq>", "    <priority>0.3</priority>", "  </url>"]

    parca.append("</urlset>")
    return "\n".join(parca) + "\n"



# SİTEMAP DİZİNİ (4 Ara 2026, SEO turu): tek sitemap.xml 1.600+ adres / 750 KB'a çıkmıştı. Artık /sitemap.xml bir sitemap DİZİNİ;
# adresler tür ve dile göre parçalara bölünür (sitemap-sayfalar, sitemap-rehber, sitemap-gecit-<kod>). Search Console / Bing'e
# gönderilmiş adres aynı kalır (/sitemap.xml). Dizindeki lastmod = parçadaki en yeni sayfa tarihi (sahte "bugün" yok).
SITEMAP_BASLIK = ['<?xml version="1.0" encoding="UTF-8"?>',
                  "<!-- Motoseyir — OTOMATİK ÜRETİLDİ: python3 uret.py. Elle düzenlemeyin. -->",
                  '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"',
                  '        xmlns:xhtml="http://www.w3.org/1999/xhtml">']


def sitemap_parcasi(loc: str) -> str:
    yol = loc[len(ALAN):]
    for kod in GECIT_KAPSAM:
        if yol.startswith(gecit_kok(kod)):
            return f"gecit-{kod}"
    if any(yol.startswith(rehber_hub_yolu(k)) for k in REHBER_DIZIN):
        return "rehber"
    return "sayfalar"


def sitemap_yaz() -> list:
    """sitemap.xml (dizin) + sitemap-<parça>.xml dosyalarını yazar; [(dosya, adres sayısı)] döner."""
    bloklar = re.findall(r"(?s)  <url>\n.*?\n  </url>", sitemap())
    parcalar: dict = {}
    for b in bloklar:
        loc = re.search(r"<loc>([^<]+)</loc>", b).group(1)
        parcalar.setdefault(sitemap_parcasi(loc), []).append(b)
    sira = ["sayfalar", "rehber"] + [f"gecit-{k}" for k in GECIT_KAPSAM]
    for eski in KOK.glob("sitemap-*.xml"):
        if eski.stem[len("sitemap-"):] not in parcalar:
            eski.unlink()
    dizin = ['<?xml version="1.0" encoding="UTF-8"?>',
             "<!-- Motoseyir sitemap dizini — OTOMATİK ÜRETİLDİ: python3 uret.py. Parçalar tür ve dile göre. -->",
             '<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    ozet = []
    for ad in sorted(parcalar, key=lambda a: (sira.index(a) if a in sira else 99, a)):
        b = parcalar[ad]
        (KOK / f"sitemap-{ad}.xml").write_text("\n".join(SITEMAP_BASLIK + b + ["</urlset>"]) + "\n", encoding="utf-8")
        son = max(re.findall(r"<lastmod>([^<]+)</lastmod>", "\n".join(b)))
        dizin += ["  <sitemap>", f"    <loc>{ALAN}/sitemap-{ad}.xml</loc>", f"    <lastmod>{son}</lastmod>", "  </sitemap>"]
        ozet.append((f"sitemap-{ad}.xml", len(b)))
    dizin.append("</sitemapindex>")
    (KOK / "sitemap.xml").write_text("\n".join(dizin) + "\n", encoding="utf-8")
    return ozet


# ÖNBELLEK KIRICI (19 Eki 2026): GitHub Pages /m/*.css|js'i 10 dk önbelleğe veriyor; yayından sonra tarayıcı yeni HTML'i
# eski a.css ile çiziyordu (sahibin ekranında geçit şeridi düz liste, "Bir bakışta" bandı dağınık). Adrese içerik özeti
# eklenir: dosya değişince adres değişir, eski önbellek kullanılmaz.
import hashlib as _hashlib
_VARLIK = re.compile(r'((?:href|src)="/m/(?:[A-Za-z0-9_.-]+/)*[A-Za-z0-9_.-]+\.(?:css|js))(")')
_ozet_onbellek: dict = {}
def varliklari_surumle(html: str) -> str:
    def degistir(m: re.Match) -> str:
        yol = m.group(1).split('"', 1)[1].lstrip("/")
        if yol not in _ozet_onbellek:
            dosya = KOK / yol
            _ozet_onbellek[yol] = _hashlib.md5(dosya.read_bytes()).hexdigest()[:8] if dosya.exists() else ""
        oz = _ozet_onbellek[yol]
        return f'{m.group(1)}?v={oz}{m.group(2)}' if oz else m.group(0)
    return _VARLIK.sub(degistir, html)


# ---------------------------------------------------------------------------------------------------------------------
# SEO ÜRETİMİ (20 Eki 2026): paylaşım/arama meta etiketleri ve JSON-LD tek yerden üretilir; şablonlarda yalnız
# `{{seo_head}}` ve `{{json_ld}}` yer tutucuları var. Başlık/açıklama dil dosyalarından gelir; og: ve twitter: etiketleri
# başlık/açıklamayla BİREBİR aynıdır. Anahtar kelime haritası ve gerekçe: SEO.md.
# ---------------------------------------------------------------------------------------------------------------------
import html as _html

SOSYAL_GORSEL = f"{ALAN}/img/og-kapak.jpg"  # 1200×630
LOGO = f"{ALAN}/img/uygulama-simgesi-512.png"  # 512×512, uygulama simgesi
# Sayfa -> (başlık anahtarı, açıklama anahtarı). Başlık ≤ 60, açıklama 140–160 karakter olmalı (denetim: SEO.md).
SEO_ANAHTAR = {
    "index.html": ("baslik", "aciklama"),
    "ozellikler.html": ("oz_baslik", "oz_aciklama"),
    "nasil-yapilir.html": ("ny_baslik", "ny_aciklama"),
    "corider.html": ("cr_baslik", "cr_aciklama"),
}
# Breadcrumb'ta sayfanın adı: (dil anahtarı veya sabit metin)
SEO_AD = {"ozellikler.html": "nav_ozellikler", "nasil-yapilir.html": "nav_nasil", "corider.html": "AI CoRider"}
SAMEAS = ["https://www.instagram.com/motoseyir.app/", "https://www.instagram.com/motoseyir.app.en/", f"https://apps.apple.com/app/id{UYGULAMA_ID}",
          PLAY_BAGLANTISI]
# Arama motoru sahiplik doğrulaması (HTML etiketi yöntemi). Search Console / Bing "URL öneki" mülkü için sahibi etiketin
# `content` değerini verince buraya yazılır; yalnız Türkçe anasayfaya (https://motoseyir-app.com/) konur. Alan adı (DNS)
# yöntemi kullanılıyorsa boş kalır. Bkz. SEO.md.
DOGRULAMA = {"google-site-verification": "", "msvalidate.01": ""}


def duz(deger) -> str:
    """Dil dosyasındaki satır içi HTML'i düz metne çevir (meta ve JSON-LD için)."""
    s = re.sub(r"<br\s*/?>", " ", str(deger))
    s = re.sub(r"<[^>]+>", "", s)
    s = _html.unescape(s).replace("\xa0", " ")
    return re.sub(r"\s+", " ", s).strip()


def nitelik(deger) -> str:
    return _html.escape(duz(deger), quote=True)


def seo_head(dosya: str, v: dict) -> str:
    """robots + Open Graph + Twitter + dokunmatik simge. Başlık/açıklama sayfanın kendi <title>/description'ıyla aynı."""
    ba, ac = SEO_ANAHTAR[dosya]
    baslik, acik, url = nitelik(v[ba]), nitelik(v[ac]), v["kanonik"]
    satir = [
        '<meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1,max-video-preview:-1">',
        '<meta property="og:type" content="website">',
        '<meta property="og:site_name" content="Motoseyir">',
        f'<meta property="og:locale" content="{v["og_locale"]}">',
        f'<meta property="og:title" content="{baslik}">',
        f'<meta property="og:description" content="{acik}">',
        f'<meta property="og:url" content="{url}">',
        f'<meta property="og:image" content="{SOSYAL_GORSEL}">',
        '<meta property="og:image:type" content="image/jpeg">',
        '<meta property="og:image:width" content="1200">',
        '<meta property="og:image:height" content="630">',
        '<meta name="twitter:card" content="summary_large_image">',
        f'<meta name="twitter:title" content="{baslik}">',
        f'<meta name="twitter:description" content="{acik}">',
        f'<meta name="twitter:image" content="{SOSYAL_GORSEL}">',
        '<link rel="apple-touch-icon" href="/img/apple-touch-icon.png">',
    ]
    if dosya == "index.html" and v["dil_kodu"] == VARSAYILAN:
        satir += [f'<meta name="{ad}" content="{deger}">' for ad, deger in DOGRULAMA.items() if deger]
    return "\n".join(satir)


def m_gorsel(ad: str, kod: str) -> str:
    """/m/ekran-<ad>-<kod>.webp; o dilin dosyası yoksa İngilizcesi (sayfadaki görselle aynı kural)."""
    k = kod if (KOK / f"m/ekran-{ad}-{kod}.webp").exists() else "en"
    return f"{ALAN}/m/ekran-{ad}-{k}.webp"


def sorular(v: dict, soru: str, cevap: str) -> list:
    """Görünür SSS anahtarlarından FAQPage soruları. `soru`/`cevap` biçim dizgisi: "faq_q{}" / "cr_f{}_q" gibi.
    Yalnız sayfada görünen sorular girer (seo-denetim.py görünür metinle eşitliği doğrular)."""
    cikti = []
    for i in range(1, 30):
        if not v.get(soru.format(i)):
            break
        cikti.append({"@type": "Question", "name": duz(v[soru.format(i)]),
                      "acceptedAnswer": {"@type": "Answer", "text": duz(v[cevap.format(i)])}})
    return cikti


def json_ld(dosya: str, v: dict, kod: str) -> str:
    """JSON-LD @graph: Organization + WebSite + WebPage (+ BreadcrumbList alt sayfalarda) + MobileApplication
    (+ FAQPage: yalnız sayfada görünür SSS varsa — anasayfa ve AI CoRider). aggregateRating / review YOK."""
    ba, ac = SEO_ANAHTAR[dosya]
    url, lang = v["kanonik"], v["lang"]
    ana = f"{ALAN}/"
    anasayfa_url = f"{ALAN}{sayfa_yolu(kod, 'index.html')}"
    org = org_dugumu(kod)
    site = {"@type": "WebSite", "@id": f"{ALAN}/#website", "url": ana, "name": "Motoseyir", "inLanguage": lang,
            "publisher": {"@id": f"{ALAN}/#organization"}}
    uyg = {"@type": "MobileApplication", "@id": f"{ALAN}/#uygulama", "name": "Motoseyir", "operatingSystem": UYGULAMA_OS,
           "applicationCategory": "NavigationApplication", "inLanguage": UYGULAMA_DILLERI, "url": anasayfa_url,
           "image": SOSYAL_GORSEL, "description": duz(v["jsonld_aciklama"]),
           "screenshot": [m_gorsel(a, kod) for a in ("nav", "tur", "gecit", "corider")],
           "offers": [
               {"@type": "Offer", "name": duz(v["plan_ucretsiz_ad"]), "price": "0", "priceCurrency": "EUR",
                "description": duz(v["jsonld_ucretsiz"])},
               {"@type": "Offer", "name": "Motoseyir Pro", "category": "subscription", "description": duz(v["jsonld_pro"])},
           ],
           "downloadUrl": [_html.unescape(v["store"]), _html.unescape(play_esi(v["store"], kod))],
           "installUrl": [_html.unescape(v["store"]), _html.unescape(play_esi(v["store"], kod))], "publisher": {"@id": f"{ALAN}/#organization"}}
    sayfa = {"@type": "WebPage", "@id": f"{url}#sayfa", "url": url, "name": duz(v[ba]), "description": duz(v[ac]),
             "inLanguage": lang, "isPartOf": {"@id": f"{ALAN}/#website"}, "about": {"@id": f"{ALAN}/#uygulama"},
             "primaryImageOfPage": {"@type": "ImageObject", "url": SOSYAL_GORSEL, "width": 1200, "height": 630},
             "dateModified": statik_tarih(dosya, kod)}
    graf = [org, site, sayfa]
    if dosya != "index.html":
        ad = SEO_AD[dosya]
        sayfa["breadcrumb"] = {"@id": f"{url}#ekmek"}
        graf.append({"@type": "BreadcrumbList", "@id": f"{url}#ekmek", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": duz(v["nav_anasayfa"]), "item": anasayfa_url},
            {"@type": "ListItem", "position": 2, "name": duz(v.get(ad, ad)), "item": url}]})
    graf.append(uyg)
    soru = []
    if dosya == "corider.html":
        soru = sorular(v, "cr_f{}_q", "cr_f{}_a")
    elif dosya == "index.html" and v.get("faq_q1"):
        soru = sorular(v, "faq_q{}", "faq_a{}")
    if soru:
        graf.append({"@type": "FAQPage", "@id": f"{url}#sss", "inLanguage": lang, "mainEntity": soru})
        sayfa["mainEntity"] = {"@id": f"{url}#sss"}
    govde = json.dumps({"@context": "https://schema.org", "@graph": graf}, ensure_ascii=False, indent=2)
    return '<script type="application/ld+json">\n' + govde.replace("</", "<\\/") + "\n</script>"


# ---------------------------------------------------------------------------------------------------------------------
# REHBER / BLOG (25 Eki 2026): rota, geçit ve tur-planlama yazıları. Uygulamanın kendi verisinden ve resmî kaynaklardan.
#
# Kaynak: `icerik/hub.<kod>.json` (dilin rehber ana sayfası + arayüz metinleri) ve `icerik/<grup>.<kod>.json` (yazı).
# `grup` = konu kimliği; aynı konunun farklı dillerdeki yazıları aynı `grup` adını taşır ve birbirinin hreflang eşi olur
# (yalnız var olan diller; yerel yazılar tek başına durur, hreflang yazılmaz). Çıktı:
#   TR  /rehber/                      /rehber/<slug>/
#   EN  /en/guides/   DE /de/ratgeber/   FR /fr/guides/   IT /it/guide/   ES /es/guias/
# Yeni yazı ekleme: REHBER-EKLE.md. Konu kuyruğu: REHBER-KUYRUK.md.
#
# Metinlerde {@grup} = aynı dildeki o yazının adresi, {@hub} {@anasayfa} {@ozellikler} {@nasil} {@corider} {@store}
# (rehber `ct` etiketli App Store bağlantısı) yer tutucuları kullanılır; karşılığı yoksa derleme durur.
# ---------------------------------------------------------------------------------------------------------------------
# ---------------------------------------------------------------------------------------------------------------------
# WEB TUR ÜRETİCİ SAYFALARI (25 Eki 2026) — uygulamadaki "Tur üret"in tarayıcıdaki karşılığı. Arama niyeti: "motorcycle route
# generator", "motorrad rundtour planen", TR "motosiklet tur oluşturucu". Üç dilde (TR, EN, DE), tek hreflang kümesi.
#   TR /tur-olusturucu/   EN /en/motorcycle-route-generator/   DE /de/motorrad-rundtour-planen/
# Metin: arac/tur-uretici.<kod>.json (arayüz dizgeleri `ui` içinde, sayfaya JSON olarak da gömülür). Şablon: sablon/arac.html.
# Stil/davranış: m/tur/tur.css, m/tur/tur.js; hesap motoru m/tur/motor.js (moto-rota'dan paketlenir: tur-araci/derle.mjs).
# Telefona aktarma: tur kodu (vekil → /tur/paylas), QR + `motoseyir://tur/<KOD>`; bkz. tur-araci/README.md.
# ---------------------------------------------------------------------------------------------------------------------
ARAC_ICERIK = KOK / "arac"
ARAC_ETIKET = "web-tur"  # App Store `ct`: site-web-tur (hangi dil olursa olsun aynı etiket)
ARAC_VEKIL = "https://rota.motoseyir-app.com/w"  # rota sunucusu (Caddy /w vekili, 22 Kas: workers.dev TR'den erişilemiyor) → Cloudflare Worker (server/rota-worker): rota + tur kodu, CORS yalnız bu site
ARAC_KOD_KOKU = "https://rota.motoseyir-app.com"  # QR/bağlantı /k/<KOD> sayfası (sunucu tur kodunu uygulamaya yönlendiriyor)
ARAC_ZORUNLU = ("anasayfa_baglanti", "dizin", "baslik", "aciklama", "h1", "eyebrow", "lead", "yayin", "guncelleme", "ondalik", "ui", "adimlar_h2", "adimlar",
                "bolumler", "sss", "urun", "urun_dugme", "ilgili_baslik", "ilgili", "kaynaklar_baslik", "kaynaklar", "tasarim")
_arac_onbellek: list = []


def arac_veri() -> dict:
    """arac[kod] = dict. Eksik alan ya da diller arası arayüz anahtarı farkı derlemeyi durdurur."""
    if _arac_onbellek:
        return _arac_onbellek[0]
    veri = {}
    for f in sorted(ARAC_ICERIK.glob("tur-uretici.*.json")):
        kod = f.stem.split(".")[1]
        v = json.loads(f.read_text(encoding="utf-8"))
        eksik = [a for a in ARAC_ZORUNLU if a not in v]
        if eksik:
            raise SystemExit(f"HATA: arac/{f.name}: eksik alan(lar): {', '.join(eksik)}")
        veri[kod] = v
    if veri:
        ana = set(next(iter(veri.values()))["ui"])
        for kod, v in veri.items():
            fark = ana ^ set(v["ui"])
            if fark:
                raise SystemExit(f"HATA: arac/tur-uretici.{kod}.json: ui anahtarları diğer dillerden farklı: {sorted(fark)}")
    _arac_onbellek.append(veri)
    return veri


def arac_yol(kod: str) -> str:
    on = "" if kod == VARSAYILAN else f"/{kod}"
    return f"{on}/{arac_veri()[kod]['dizin']}/"


def arac_footer(kod: str) -> str:
    if kod not in arac_veri():
        return gecit_footer(kod)  # 4 Ara 2026: FR/IT/ES'de araç yok ama geçit dizini var
    return (f'<li><a href="{arac_yol(kod)}">{arac_veri()[kod]["ui"]["ekmek_son"]}</a></li>'
            + f'<li><a href="{tanitim_yol(kod)}">{tanitim_veri()[kod]["ad"]}</a></li>' + gecit_footer(kod) + ozel_footer(kod))


def arac_baglanti(kod: str) -> str:
    """Anasayfadaki "Tur üret" bölümünün altındaki bağlantı (TR/EN/DE); öteki dillerde boş."""
    if kod not in arac_veri():
        return ""
    return (f'<p class="arac-baglanti"><a class="btn btn-hayalet btn-kucuk" href="{arac_yol(kod)}">{arac_veri()[kod]["anasayfa_baglanti"]} →</a> '
            f'<a class="btn btn-hayalet btn-kucuk" href="{tanitim_yol(kod)}">{tanitim_veri()[kod]["ad"]} →</a></p>')


def arac_menu(kod: str) -> str:
    """Anasayfa üst menüsünde web tur oluşturucu (26 Eki, kullanıcı: "ana sayfaya tur generator ile ilgili bir şey koymamışsın")."""
    if kod not in arac_veri():
        return ""
    return f'<li><a href="{arac_yol(kod)}">{arac_veri()[kod]["ui"]["ekmek_son"]}</a></li>'


def arac_hero(kod: str) -> str:
    if kod not in arac_veri():
        return ""
    return f'<a class="btn btn-cam" href="{arac_yol(kod)}">{arac_veri()[kod]["anasayfa_hero"]} →</a>'


def arac_bant(kod: str) -> str:
    """Rakam şeridinin altında web aracının görselli bandı (TR/EN/DE; görsel m/web-arac-<kod>.webp)."""
    if kod not in arac_veri():
        return ""
    b = arac_veri()[kod]["anasayfa_bant"]
    return (f'<section class="web-arac" aria-labelledby="web-arac-h"><div class="web-arac-ic">'
            f'<div class="web-arac-metin" data-r><p class="ust-yazi">{b["ust"]}</p><h2 id="web-arac-h">{b["h2"]}</h2><p>{b["p"]}</p>'
            f'<a class="btn" href="{arac_yol(kod)}">{b["btn"]} →</a></div>'
            f'<a class="web-arac-gorsel" href="{arac_yol(kod)}" tabindex="-1" data-r><img src="/m/web-arac-{kod}.webp" alt="{b["alt"]}" '
            f'width="1200" height="769" loading="lazy" decoding="async"></a></div></section>')


def arac_dil_yolu(k: str) -> str:
    return arac_yol(k) if k in arac_veri() else sayfa_yolu(k, "index.html")


def arac_alternatifler() -> str:
    kodlar = [d["kod"] for d in DILLER if d["kod"] in arac_veri()]
    satir = [f'<link rel="alternate" hreflang="{dil_bilgisi(k)["lang"]}" href="{ALAN}{arac_yol(k)}">' for k in kodlar]
    varsayilan = X_DEFAULT if X_DEFAULT in kodlar else kodlar[0]
    satir.append(f'<link rel="alternate" hreflang="x-default" href="{ALAN}{arac_yol(varsayilan)}">')
    return "\n".join(satir)


def arac_sitemap() -> list:
    veri = arac_veri()
    kodlar = [d["kod"] for d in DILLER if d["kod"] in veri]
    if not kodlar:
        return []
    alt = [f'    <xhtml:link rel="alternate" hreflang="{dil_bilgisi(k)["lang"]}" href="{ALAN}{arac_yol(k)}"/>' for k in kodlar]
    varsayilan = X_DEFAULT if X_DEFAULT in kodlar else kodlar[0]
    alt.append(f'    <xhtml:link rel="alternate" hreflang="x-default" href="{ALAN}{arac_yol(varsayilan)}"/>')
    parca = []
    for k in kodlar:
        parca += ["  <url>", f"    <loc>{ALAN}{arac_yol(k)}</loc>", f"    <lastmod>{veri[k]['guncelleme']}</lastmod>",
                  "    <changefreq>monthly</changefreq>", "    <priority>0.9</priority>"] + alt + ["  </url>"]
    return parca


def arac_magaza(kod: str) -> str:
    """App Store bağlantısı, `ct=site-web-tur` (dilden bağımsız); vitrin dilin vitrini."""
    return magaza_baglantisi(kod, "").replace(f"ct=site-{kod}&amp;", f"ct=site-{ARAC_ETIKET}&amp;")


def uygulama_dugumu(kod: str, magaza: str) -> dict:
    """Araç ve tanıtım sayfalarındaki MobileApplication (27 Eki 2026, SEO): anasayfadakiyle aynı @id; indirme ücretsiz, Pro uygulama
    içi abonelik. aggregateRating / review YOK (uydurma puan yazılmaz)."""
    return {"@type": "MobileApplication", "@id": f"{ALAN}/#uygulama", "name": "Motoseyir", "operatingSystem": UYGULAMA_OS,
            "applicationCategory": "NavigationApplication", "inLanguage": UYGULAMA_DILLERI,
            "url": f"{ALAN}{sayfa_yolu(kod, 'index.html')}", "image": SOSYAL_GORSEL,
            "downloadUrl": [_html.unescape(magaza), _html.unescape(play_esi(magaza, kod))],
            "installUrl": [_html.unescape(magaza), _html.unescape(play_esi(magaza, kod))],
            "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"}, "publisher": {"@id": f"{ALAN}/#organization"}}


def arac_json_ld(kod: str, v: dict, hub_ui: dict, metin: dict, baslik: str, aciklama: str, url: str) -> str:
    lang = dil_bilgisi(kod)["lang"]
    ana = f"{ALAN}/"
    org = org_dugumu(kod)
    site = {"@type": "WebSite", "@id": f"{ALAN}/#website", "url": ana, "name": "Motoseyir", "inLanguage": lang,
            "publisher": {"@id": f"{ALAN}/#organization"}}
    sayfa = {"@type": "WebPage", "@id": f"{url}#sayfa", "url": url, "name": baslik, "description": aciklama, "inLanguage": lang,
             "isPartOf": {"@id": f"{ALAN}/#website"}, "primaryImageOfPage": {"@type": "ImageObject", "url": SOSYAL_GORSEL, "width": 1200, "height": 630},
             "dateModified": v["guncelleme"], "breadcrumb": {"@id": f"{url}#ekmek"}, "mainEntity": {"@id": f"{url}#arac"}}
    ekmek = {"@type": "BreadcrumbList", "@id": f"{url}#ekmek", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": duz(metin["nav_anasayfa"]), "item": f"{ALAN}{sayfa_yolu(kod, 'index.html')}"},
        {"@type": "ListItem", "position": 2, "name": duz(v["ui"]["ekmek_son"]), "item": url}]}
    uygulama = {"@type": "WebApplication", "@id": f"{url}#arac", "name": duz(v["h1"]), "url": url, "description": aciklama,
                "applicationCategory": "TravelApplication", "operatingSystem": "Any (web browser)", "browserRequirements": "Requires JavaScript",
                "inLanguage": lang, "isAccessibleForFree": True, "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
                "publisher": {"@id": f"{ALAN}/#organization"}, "datePublished": v["yayin"], "dateModified": v["guncelleme"]}
    sss = {"@type": "FAQPage", "@id": f"{url}#sss", "inLanguage": lang, "mainEntity": [
        {"@type": "Question", "name": duz(s["s"]), "acceptedAnswer": {"@type": "Answer", "text": duz(s["c"])}} for s in v["sss"]]}
    nasil = {"@type": "HowTo", "@id": f"{url}#nasil", "name": duz(v["adimlar_h2"]), "inLanguage": lang,
             "step": [{"@type": "HowToStep", "position": i + 1, "name": duz(b), "text": duz(p)} for i, (b, p) in enumerate(v["adimlar"])]}
    govde = json.dumps({"@context": "https://schema.org", "@graph": [org, site, sayfa, ekmek, uygulama, uygulama_dugumu(kod, arac_magaza(kod)), nasil, sss]},
                       ensure_ascii=False, indent=2)
    return '<script type="application/ld+json">\n' + govde.replace("</", "<\\/") + "\n</script>"


def arac_icerik_govde(kod: str, v: dict) -> str:
    """Aracın altındaki içerik (anasayfa kalıbında bölümler): metin bölümleri, SSS, ilgili rehberler, atıflar.
    "Nasıl çalışır" adımları sticky anlatıda (arac_hikaye); ürün bloğu bitiş çağrısında (arac_varis)."""
    hub, makale = rehber_veri()
    parca = []
    for b in v["bolumler"]:
        parca.append(f'<section class="bolum" id="{b["id"]}"><div class="kap"><div class="tur-yazi" data-r><h2>{b["h2"]}</h2>\n{r_bloklar(b["icerik"], {"tablo_etiket": ""})}</div></div></section>')
    parca.append(f'<section class="bolum" id="sss" aria-labelledby="sss-h"><div class="kap"><h2 id="sss-h">{hub[kod]["ui"]["sss"]}</h2><ul class="izgara tur-sss" data-r>'
                 + "".join(f"<li><h3>{s['s']}</h3><p>{s['c']}</p></li>" for s in v["sss"]) + "</ul></div></section>")
    return "\n".join(parca)


def arac_ayrinti(kod: str, v: dict, kaynak_goster: bool = True) -> str:
    """Bitiş çağrısından sonra: ilgili rehberler ve veri atıfları (anasayfadaki .ayr kalıbı)."""
    hub, makale = rehber_veri()
    ilgili = [g for g in v["ilgili"] if g in makale and kod in makale[g]]
    sol = ""
    if ilgili:
        sol = (f'<div class="rehber-ilgili"><p class="km">{v["tasarim"]["ilgili_etiket"]}</p><h2>{v["ilgili_baslik"]}</h2><ul class="d">'
               + "".join(f'<li><a href="{rehber_yol(kod, g)}">{makale[g][kod]["h1"]}</a></li>' for g in ilgili)
               + f'</ul><a class="ok" href="{rehber_hub_yolu(kod)}">{hub[kod]["ui"]["tum_yazilar"]}</a></div>')
    kaynak = "".join(f'<li><a href="{k["url"]}" rel="noopener">{k["ad"]}</a></li>' for k in v["kaynaklar"])
    sag = f'<div id="kaynaklar" class="rehber-kaynaklar"><h2>{v["kaynaklar_baslik"]}</h2><ul class="d">{kaynak}</ul></div>' if kaynak_goster else ""
    if not sol and not sag:
        return ""

    return f'<section class="ayr"><div class="kap">{sol}{sag}</div></section>'


ARAC_POPULER = {
    "tr": ("karabet", "ovit", "sahara", "kop", "soganli", "zigana", "ilgaz", "sertavul"),
    "en": ("stelvio", "hochtor", "furka", "grimsel", "susten", "gotthard", "timmelsjoch", "galibier", "iseran", "gavia",
           "independence", "beartooth", "tioga", "red-mountain"),
    "de": ("stelvio", "hochtor", "furka", "grimsel", "susten", "gotthard", "timmelsjoch", "nufenen", "galibier", "iseran", "bonette", "gavia", "sella", "pordoi"),
}


def arac_populer(kod: str) -> str:
    """Araç sayfasında bilinen geçitlere sade bağlantı listesi (geçit sayfalarından araca verilen bağlantının karşılığı)."""
    if kod not in GECIT_KAPSAM or kod not in ARAC_POPULER:
        return ""
    v = gecit_veri()[kod]
    kimlik = {g["id"]: g for g in v["gecitler"]}
    sec = []
    for i in ARAC_POPULER[kod]:
        if i not in kimlik:
            raise SystemExit(f"HATA: ARAC_POPULER[{kod}] geçidi yok: {i}")
        sec.append(kimlik[i])
    pm = v["metin"]["populer"]
    e = _html.escape
    liste = "".join(f'<li><a href="{gecit_yol(kod, g)}">{e(g["gad"])}</a></li>' for g in sec)
    return (f'<section class="ayr" id="populer-gecitler"><div class="kap"><div class="rehber-ilgili"><h2>{e(pm["h2"])}</h2>'
            f'<p>{e(pm["p"])}</p><ul class="d">{liste}</ul><a class="ok" href="{gecit_kok(kod)}">{e(pm["tum"])}</a></div></div></section>\n')


def arac_varis(kod: str, v: dict) -> str:
    u = v["urun"]
    govde = "".join(f'<p class="metin">{p}</p>' for p in u["p"])
    if u.get("ikincil"):
        govde += f'<p class="metin kucuk">{u["ikincil"]}</p>'
    return (arac_populer(kod) + f'<section class="varis" data-ton aria-labelledby="urun-h2"><div class="kap" data-r><h2 id="urun-h2">{u["h2"]}</h2>{govde}'
            f'<div class="cta-satir"><a class="btn" href="{arac_magaza(kod)}">{v["urun_dugme"]}</a>'
            f'<a class="btn" href="{play_esi(arac_magaza(kod), kod)}">{v["ui"]["magaza_play"]}</a></div></div></section>\n'
            + arac_ayrinti(kod, v))


def arac_hikaye(kod: str, v: dict, href: str = "#arac-bolum") -> tuple:
    """Sticky anlatı: adım listesi + 3. adımdaki gerçek ekran kaydı (klip yalnız TR'de var; hangi dilde olursa o klip)."""
    t = v["tasarim"]
    ad = "".join(
        f'        <li class="hk-adim{" on" if i == 0 else ""}" data-i="{i}"><p class="km">{t["adim"].format(n=i + 1)}</p><h3>{b}</h3>'
        f'<p class="metin">{p}</p><a class="hk-link" href="{href}">{t["dene"]}</a></li>\n'
        for i, (b, p) in enumerate(v["adimlar"]))
    klip = "tur-uret-tr"
    kaynak = ""
    if (KOK / f"m/demo-{klip}-hevc.mp4").exists():
        kaynak += f'<source data-src="/m/demo-{klip}-hevc.mp4" type=\'video/mp4; codecs="{HEVC_KODEK}"\'>'
    kaynak += f'<source data-src="/m/demo-{klip}.mp4" type="video/mp4">'
    video = (f'<video class="e e2" data-demo data-demo-gec="2" muted loop playsinline preload="none" poster="/m/ekran-tur-{kod}.webp" '
             f'data-poster="/m/demo-{klip}.webp" width="1320" height="2868" aria-hidden="true" tabindex="-1">{kaynak}</video>'
             f'<noscript><img class="e e2" src="/m/ekran-tur-{kod}.webp" alt="" width="540" height="1174"></noscript>')
    return ad.rstrip("\n"), video


# ---------------------------------------------------------------------------------------------------------------------
# TANITIM SAYFASI (27 Eki 2026): telefondaki "Tur üret" özelliğini anlatan sayfa — web uygulamasından AYRI (iki ayrı niyet, iki ayrı sayfa).
#   TR /tur-uret/   EN /en/tour-generator/   DE /de/tourengenerator/        Metin: arac/tur-uret.<kod>.json (+ adımlar ve şerit metni
#   web uygulaması dosyasından: arac/tur-uretici.<kod>.json `adimlar`, `tasarim`). Şablon: sablon/tur-uret.html. App Store ct=site-tur-uret.
# ---------------------------------------------------------------------------------------------------------------------
_tanitim_onbellek: list = []
TANITIM_ZORUNLU = ("dizin", "ad", "baslik", "aciklama", "eyebrow", "h1", "lead", "yayin", "guncelleme", "indir", "web", "bolumler", "sss", "varis")


def tanitim_veri() -> dict:
    if _tanitim_onbellek:
        return _tanitim_onbellek[0]
    veri = {}
    for f in sorted((KOK / "tanitim").glob("tur-uret.*.json")):
        kod = f.stem.split(".")[1]
        v = json.loads(f.read_text(encoding="utf-8"))
        eksik = [a for a in TANITIM_ZORUNLU if a not in v]
        if eksik:
            raise SystemExit(f"HATA: arac/{f.name}: eksik alan(lar): {', '.join(eksik)}")
        veri[kod] = v
    _tanitim_onbellek.append(veri)
    return veri


def tanitim_yol(kod: str) -> str:
    on = "" if kod == VARSAYILAN else f"/{kod}"
    return f"{on}/{tanitim_veri()[kod]['dizin']}/"


def tanitim_dil_yolu(k: str) -> str:
    return tanitim_yol(k) if k in tanitim_veri() else sayfa_yolu(k, "index.html")


def tanitim_alternatifler() -> str:
    kodlar = [d["kod"] for d in DILLER if d["kod"] in tanitim_veri()]
    satir = [f'<link rel="alternate" hreflang="{dil_bilgisi(k)["lang"]}" href="{ALAN}{tanitim_yol(k)}">' for k in kodlar]
    varsayilan = X_DEFAULT if X_DEFAULT in kodlar else kodlar[0]
    satir.append(f'<link rel="alternate" hreflang="x-default" href="{ALAN}{tanitim_yol(varsayilan)}">')
    return "\n".join(satir)


def tanitim_sitemap() -> list:
    veri = tanitim_veri()
    kodlar = [d["kod"] for d in DILLER if d["kod"] in veri]
    if not kodlar:
        return []
    alt = [f'    <xhtml:link rel="alternate" hreflang="{dil_bilgisi(k)["lang"]}" href="{ALAN}{tanitim_yol(k)}"/>' for k in kodlar]
    varsayilan = X_DEFAULT if X_DEFAULT in kodlar else kodlar[0]
    alt.append(f'    <xhtml:link rel="alternate" hreflang="x-default" href="{ALAN}{tanitim_yol(varsayilan)}"/>')
    parca = []
    for k in kodlar:
        parca += ["  <url>", f"    <loc>{ALAN}{tanitim_yol(k)}</loc>", f"    <lastmod>{veri[k]['guncelleme']}</lastmod>",
                  "    <changefreq>monthly</changefreq>", "    <priority>0.8</priority>"] + alt + ["  </url>"]
    return parca


def tanitim_json_ld(kod: str, v: dict, metin: dict, baslik: str, aciklama: str, url: str) -> str:
    lang = dil_bilgisi(kod)["lang"]
    ana = f"{ALAN}/"
    org = org_dugumu(kod)
    site = {"@type": "WebSite", "@id": f"{ALAN}/#website", "url": ana, "name": "Motoseyir", "inLanguage": lang, "publisher": {"@id": f"{ALAN}/#organization"}}
    sayfa = {"@type": "WebPage", "@id": f"{url}#sayfa", "url": url, "name": baslik, "description": aciklama, "inLanguage": lang,
             "isPartOf": {"@id": f"{ALAN}/#website"}, "primaryImageOfPage": {"@type": "ImageObject", "url": SOSYAL_GORSEL, "width": 1200, "height": 630},
             "dateModified": v["guncelleme"], "breadcrumb": {"@id": f"{url}#ekmek"}}
    ekmek = {"@type": "BreadcrumbList", "@id": f"{url}#ekmek", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": duz(metin["nav_anasayfa"]), "item": f"{ALAN}{sayfa_yolu(kod, 'index.html')}"},
        {"@type": "ListItem", "position": 2, "name": duz(v["ad"]), "item": url}]}
    sss = {"@type": "FAQPage", "@id": f"{url}#sss", "inLanguage": lang, "mainEntity": [
        {"@type": "Question", "name": duz(x["s"]), "acceptedAnswer": {"@type": "Answer", "text": duz(x["c"])}} for x in v["sss"]]}
    govde = json.dumps({"@context": "https://schema.org", "@graph": [org, site, sayfa, ekmek, uygulama_dugumu(kod, magaza_baglantisi(kod, "tur-uret")), sss]},
                       ensure_ascii=False, indent=2)
    return '<script type="application/ld+json">\n' + govde.replace("</", "<\\/") + "\n</script>"


def tanitim_yaz() -> int:
    veri = tanitim_veri()
    if not veri:
        return 0
    hub, _ = rehber_veri()
    sablon = (SABLON / "tur-uret.html").read_text(encoding="utf-8")
    yazilan = 0
    for kod, v in veri.items():
        a = arac_veri()[kod]
        d = dil_bilgisi(kod)
        metin = json.loads((DIL / f"{kod}.json").read_text(encoding="utf-8"))
        url = f"{ALAN}{tanitim_yol(kod)}"
        baslik = duz(v["baslik"])
        tam = f"{baslik} — Motoseyir"
        baslik_tam = tam if len(tam) <= 60 else baslik
        aciklama = duz(v["aciklama"])
        hk_ad, hk_video = arac_hikaye(kod, a, arac_yol(kod))
        magaza = magaza_baglantisi(kod, "tur-uret")
        govde = []
        for b in v["bolumler"]:
            ic = r_bloklar(b["icerik"], {"tablo_etiket": ""}).replace("{arac}", arac_yol(kod))
            govde.append(f'<section class="bolum" id="{b["id"]}"><div class="kap"><div class="tur-yazi" data-r><h2>{b["h2"]}</h2>\n{ic}</div></div></section>')
        govde.append(f'<section class="bolum" id="sss" aria-labelledby="sss-h"><div class="kap"><h2 id="sss-h">{hub[kod]["ui"]["sss"]}</h2><ul class="izgara tur-sss" data-r>'
                     + "".join(f"<li><h3>{x['s']}</h3><p>{x['c']}</p></li>" for x in v["sss"]) + "</ul>"
                     + f'<div data-r>{guncel_satir(kod, v)}</div></div></section>')
        vr = v["varis"]
        varis = (f'<section class="varis" data-ton aria-labelledby="urun-h2"><div class="kap" data-r><h2 id="urun-h2">{vr["h2"]}</h2>'
                 + "".join(f'<p class="metin">{p}</p>' for p in vr["p"])
                 + f'<div class="cta-satir"><a class="btn" href="{magaza}">{v["indir"]}</a><a class="btn" href="{play_esi(magaza, kod)}">{metin["btn_play"]}</a>'
                   f'<a class="btn btn-hayalet" href="{arac_yol(kod)}">{v["web"]}</a></div></div></section>')
        degerler = {
            **metin, **{f"u_{x}": y for x, y in a["ui"].items() if isinstance(y, str)}, **{f"t_{x}": y for x, y in a["tasarim"].items() if isinstance(y, str)},
            "lang": d["lang"], "baslik_tam": _html.escape(baslik_tam, quote=False), "aciklama_nitelik": _html.escape(aciklama, quote=True), "kanonik": url,
            "alternatifler": tanitim_alternatifler(), "seo_head": rehber_seo_head(v, baslik_tam, aciklama, url, d["og"], False),
            "json_ld": tanitim_json_ld(kod, v, metin, baslik_tam, aciklama, url),
            "dil_secici": dil_secici(kod, "", metin, tanitim_dil_yolu), "dil_altbilgi": dil_altbilgi(kod, "", tanitim_dil_yolu),
            "store": magaza, "gizlilik_url": gizlilik_url(kod), "impressum_url": impressum_url(kod), "anasayfa_url": sayfa_yolu(kod, "index.html"),
            "corider_url": sayfa_yolu(kod, "corider.html"), "ozellikler_url": sayfa_yolu(kod, "ozellikler.html"), "nasil_url": sayfa_yolu(kod, "nasil-yapilir.html"),
            "hub_url": rehber_hub_yolu(kod), "arac_url": arac_yol(kod), "tanitim_url": tanitim_yol(kod), "ui_rehber": hub[kod]["ui"]["rehber"],
            "uygulama_id": UYGULAMA_ID, "yil": YIL, "dil_kodu": kod,
            "eyebrow": v["eyebrow"], "h1": v["h1"], "adimlar_h2": a["adimlar_h2"], "hk_adimlar": hk_ad, "hk_video": hk_video,
            "t_serit": "\n".join(f'<div class="sayi"><b>{b}</b><span>{y}</span></div>' for b, y in a["tasarim"]["serit"]),
            "p_ad": v["ad"], "p_indir": v["indir"], "p_web": v["web"],
            "arac_icerik": "\n".join(govde), "arac_varis": varis + "\n" + arac_ayrinti(kod, a, False),
        }
        html = doldur(sablon, degerler, f"tanitim/{kod}")
        html = demolari_yerlestir(html, "tr")
        html = M_DILLI.sub(lambda m: m.group(0) if m.group(2) != kod or (KOK / m.group(0).lstrip("/")).exists() else f"{m.group(1)}en{m.group(3)}", html)
        html = varliklari_surumle(html)
        hedef = KOK / tanitim_yol(kod).strip("/") / "index.html"
        hedef.parent.mkdir(parents=True, exist_ok=True)
        hedef.write_text(html, encoding="utf-8")
        yazilan += 1
    return yazilan


def arac_yaz() -> int:
    veri = arac_veri()
    if not veri:
        return 0
    hub, _ = rehber_veri()
    sablon = (SABLON / "arac.html").read_text(encoding="utf-8")
    yazilan = 0
    for kod, v in veri.items():
        if kod not in hub:
            raise SystemExit(f"HATA: {kod} dilinde araç sayfası var ama icerik/hub.{kod}.json yok")
        d = dil_bilgisi(kod)
        metin = json.loads((DIL / f"{kod}.json").read_text(encoding="utf-8"))
        url = f"{ALAN}{arac_yol(kod)}"
        baslik = duz(v["baslik"])
        tam = f"{baslik} — Motoseyir"
        baslik_tam = tam if len(tam) <= 60 else baslik
        aciklama = duz(v["aciklama"])
        hk_ad, hk_video = arac_hikaye(kod, v)
        ayar = {"dil": kod, "ui": v["ui"], "ondalik": v["ondalik"], "kok": ARAC_KOD_KOKU, "vekil": ARAC_VEKIL,
                "magaza": {"ios": arac_magaza(kod).replace("&amp;", "&"), "play": play_esi(arac_magaza(kod), kod).replace("&amp;", "&")}}
        degerler = {
            **metin,
            **{f"u_{a}": b for a, b in v["ui"].items() if isinstance(b, str)},
            "lang": d["lang"], "baslik_tam": _html.escape(baslik_tam, quote=False),
            "aciklama_nitelik": _html.escape(aciklama, quote=True), "kanonik": url,
            "alternatifler": arac_alternatifler(),
            "seo_head": rehber_seo_head(v, baslik_tam, aciklama, url, d["og"], False),
            "json_ld": arac_json_ld(kod, v, hub[kod]["ui"], metin, baslik_tam, aciklama, url),
            "dil_secici": dil_secici(kod, "", metin, arac_dil_yolu),
            "dil_altbilgi": dil_altbilgi(kod, "", arac_dil_yolu),
            "store": magaza_baglantisi(kod, ARAC_ETIKET), "gizlilik_url": gizlilik_url(kod),
            "impressum_url": impressum_url(kod), "anasayfa_url": sayfa_yolu(kod, "index.html"),
            "corider_url": sayfa_yolu(kod, "corider.html"), "ozellikler_url": sayfa_yolu(kod, "ozellikler.html"),
            "nasil_url": sayfa_yolu(kod, "nasil-yapilir.html"), "hub_url": rehber_hub_yolu(kod), "arac_url": arac_yol(kod),
            "tanitim_url": tanitim_yol(kod), "p_ad": tanitim_veri()[kod]["ad"], "ui_rehber": hub[kod]["ui"]["rehber"], "uygulama_id": UYGULAMA_ID, "yil": YIL, "vekil": ARAC_VEKIL,
            "eyebrow": v["eyebrow"], "h1": v["h1"], "lead": v["lead"], "adimlar_h2": v["adimlar_h2"], "guncel_satir": guncel_satir(kod, v),
            "kanca_h2": f'<h2 class="tur-ozet-h2" data-r>{v["kanca"]}</h2>' if v.get("kanca") else "",
            "arac_icerik": arac_icerik_govde(kod, v),
            "arac_varis": arac_varis(kod, v),
            "dil_kodu": kod,
            "hk_adimlar": hk_ad, "hk_video": hk_video,
            "t_serit": "\n".join(f'<div class="sayi"><b>{b}</b><span>{y}</span></div>' for b, y in v["tasarim"]["serit"]),
            **{f"t_{a}": b for a, b in v["tasarim"].items() if isinstance(b, str)},
            "arac_ayar": json.dumps(ayar, ensure_ascii=False).replace("</", "<\\/"),
        }
        html = doldur(sablon, degerler, f"arac/{kod}")
        html = demolari_yerlestir(html, "tr")  # kahraman telefonu: gerçek ekran kaydı (TR klibi tüm dillerde)
        html = M_DILLI.sub(lambda m: m.group(0) if m.group(2) != kod or (KOK / m.group(0).lstrip("/")).exists() else f"{m.group(1)}en{m.group(3)}", html)  # dil görseli yoksa EN
        html = varliklari_surumle(html)
        hedef = KOK / arac_yol(kod).strip("/") / "index.html"
        hedef.parent.mkdir(parents=True, exist_ok=True)
        hedef.write_text(html, encoding="utf-8")
        yazilan += 1
    return yazilan


# ---------------------------------------------------------------------------------------------------------------------
# CANLI İZLEME SAYFASI (25 Eki 2026): /izle/ — uygulamadaki "Sürüşümü paylaş" bağlantısı burada açılır.
# Bağlantı biçimi `https://motoseyir-app.com/izle/#/izle/<belirteç>` (sunucu: server/takip.py, MOTOSEYIR_IZLE_SITE=1; parça
# sunucuya gitmez). Sayfa tek ve dili tarayıcıdan seçer (tr/en/de/fr/it); üst menü/altbilgi metinleri bu betikte mevcut dil
# sözlüklerinden JSON'a konur ve m/izle/izle.js dile göre değiştirir. KİŞİSEL sürüş sayfası: noindex, sitemap'e GİRMEZ.
# Kısa kod (1 Kas 2026): `/izle/` kodsuz açılınca kod kutusu; `#/kod/<KOD>` ve `?kod=<KOD>` canlı görünümü kodla açar.
# Metin: arac/canli-izle.json · şablon: sablon/izle.html · stil/davranış: m/izle/izle.css, m/izle/izle.js.
# Veri: IZLE_API/izle/<belirteç>/durum (CORS yalnız bu site); harita: tur üreticisiyle aynı stil/parçalar.
# ---------------------------------------------------------------------------------------------------------------------
IZLE_ETIKET = "canli-izle"  # App Store `ct`
IZLE_API = "https://rota.motoseyir-app.com"
IZLE_DILLER = ("tr", "en", "de", "fr", "it")  # uygulamanın beş dili
# Kısa izleme kodu kutusu (1 Kas 2026): /izle/ kodsuz açılınca "sürüş kodunu gir"; çözüm <api>/izle/k/<KOD>/durum.
IZLE_KOD_ALANLARI = ("baslik", "ipucu", "dugme", "kisa", "bicim", "bulunamadi", "sinir", "ag", "yok", "yok_alt")
IZLE_MAGAZA = f"https://apps.apple.com/app/apple-store/id{UYGULAMA_ID}?pt={SAGLAYICI}&ct={IZLE_ETIKET}&mt=8"


def izle_dil_secici(metin_tr: dict, v: dict) -> str:
    ogeler = "\n    ".join(
        f'<li><a href="#" data-dil="{k}" lang="{k}" hreflang="{k}"{" aria-current=" + chr(34) + "true" + chr(34) if k == "tr" else ""}>{v[k]["ad"]}</a></li>'
        for k in IZLE_DILLER)
    return ('<details class="dil-sec">\n'
            f'  <summary aria-label="{metin_tr["dil_sec_etiket"]}"><span class="dil-kod">TR</span><span class="dil-ad">{v["tr"]["ad"]}</span></summary>\n'
            f'  <ul>\n    {ogeler}\n  </ul>\n</details>')


def izle_dil_altbilgi(v: dict) -> str:
    ogeler = "\n  ".join(
        f'<li><a href="#" data-dil="{k}" lang="{k}" hreflang="{k}"{" aria-current=" + chr(34) + "true" + chr(34) if k == "tr" else ""}>{v[k]["ad"]}</a></li>'
        for k in IZLE_DILLER)
    return f'<ul class="dil-liste">\n  {ogeler}\n</ul>'


def izle_yaz() -> int:
    dosya = ARAC_ICERIK / "canli-izle.json"
    if not dosya.exists():
        return 0
    v = json.loads(dosya.read_text(encoding="utf-8"))
    v.pop("_not", None)
    zorunlu = ("lang", "yerel", "ad", "baslik", "eyebrow", "aciklama", "harita_etiket", "durum", "etiket", "ortala", "ag_hata", "harita_hata", "alt",
               "iz_not", "js_gerekli", "cta_baslik", "cta_metin", "cta_dugme", "cta_play", "cta_android", "kod")
    durumlar = ("canli", "bekliyor", "bekliyor_alt", "kopuk", "kopuk_alt", "bitti", "bitti_alt", "varis", "kapatildi", "sessiz", "yok", "yok_alt")
    for k in IZLE_DILLER:
        eksik = [a for a in zorunlu if a not in v.get(k, {})] + [f"durum.{a}" for a in durumlar if a not in v.get(k, {}).get("durum", {})]
        eksik += [f"etiket.{a}" for a in ("hedef", "kalan", "varis", "son") if a not in v.get(k, {}).get("etiket", {})]
        eksik += [f"kod.{a}" for a in IZLE_KOD_ALANLARI if a not in v.get(k, {}).get("kod", {})]
        if eksik:
            raise SystemExit(f"HATA: arac/canli-izle.json [{k}]: eksik alan(lar): {', '.join(eksik)}")
    hub, _ = rehber_veri()
    chrome = {}
    for k in IZLE_DILLER:
        m = json.loads((DIL / f"{k}.json").read_text(encoding="utf-8"))
        u = _html.unescape
        chrome[k] = {
            "skip": u(m["skip"]), "nav_etiket": u(m["nav_etiket"]), "dil_sec_etiket": u(m["dil_sec_etiket"]),
            "haklar": u(m["footer_haklar"]), "diller": u(m["footer_diller"]),
            "anasayfa": {"t": u(m["nav_anasayfa"]), "h": sayfa_yolu(k, "index.html")},
            "ozellikler": {"t": u(m["footer_tum_ozellikler"]), "h": sayfa_yolu(k, "ozellikler.html")},
            "rehber": {"t": u(hub[k]["ui"]["rehber"]), "h": rehber_hub_yolu(k)},
            "corider": {"t": "AI CoRider", "h": sayfa_yolu(k, "corider.html")},
            "iletisim": {"t": u(m["nav_iletisim"]), "h": sayfa_yolu(k, "index.html") + "#iletisim"},
            "nasil": {"t": u(m["nav_nasil"]), "h": sayfa_yolu(k, "nasil-yapilir.html")},
            "gizlilik": {"t": u(m["nav_gizlilik"]) + u(m["gizlilik_tr_notu"]), "h": gizlilik_url(k)},
            "impressum": {"t": u(m["nav_impressum"]), "h": impressum_url(k)},
            "indir": {"t": u(m["btn_indir"]), "h": IZLE_MAGAZA},
            # ortak kabuk (24 Kas 2026): anasayfa menüsünün öğeleri
            "logo": {"t": "", "h": sayfa_yolu(k, "index.html")},
            "rota": {"t": u(ana_metin(k)["m_rota"]), "h": sayfa_yolu(k, "index.html") + "#rota"},
            "gecit": {"t": u(ana_metin(k)["m_gecit"]), "h": sayfa_yolu(k, "index.html") + "#gecit"},
            "fiyat": {"t": u(ana_metin(k)["m_fiyat"]), "h": sayfa_yolu(k, "index.html") + "#fiyat"},
            "yenilikler": {"t": u(m["nav_yenilikler"]), "h": sayfa_yolu(k, "index.html") + "#yenilikler"},
            "instagram": {"t": "Instagram", "h": ana_metin(k).get("insta_url", "https://www.instagram.com/motoseyir.app/")},
        }
    tr, metin_tr = v["tr"], json.loads((DIL / "tr.json").read_text(encoding="utf-8"))
    ayar = {"metin": {k: v[k] for k in IZLE_DILLER}, "chrome": chrome, "api": IZLE_API,
            "magaza": {"ios": IZLE_MAGAZA, "play": _html.unescape(play_esi(IZLE_MAGAZA))}}
    degerler = {
        **metin_tr,
        **{a: b for a, b in tr.items() if isinstance(b, str)},
        "aciklama_nitelik": _html.escape(tr["aciklama"], quote=True),
        "og_aciklama": _html.escape(f'{tr["aciklama"].split(".")[0]}. · {v["en"]["aciklama"].split(".")[0]}.', quote=True),
        "k_baslik": tr["kod"]["baslik"], "k_ipucu": tr["kod"]["ipucu"], "k_dugme": tr["kod"]["dugme"],
        "e_hedef": tr["etiket"]["hedef"], "e_kalan": tr["etiket"]["kalan"], "e_varis": tr["etiket"]["varis"], "e_son": tr["etiket"]["son"],
        "alan": ALAN, "vekil": ARAC_VEKIL, "api": IZLE_API, "store": IZLE_MAGAZA.replace("&", "&amp;"),
        "dil_secici": izle_dil_secici(metin_tr, v), "dil_altbilgi": izle_dil_altbilgi(v),
        "ui_rehber": hub["tr"]["ui"]["rehber"], "yil": YIL,
        "m_rota": ana_metin("tr")["m_rota"], "m_gecit": ana_metin("tr")["m_gecit"], "m_fiyat": ana_metin("tr")["m_fiyat"],
        "izle_ayar": json.dumps(ayar, ensure_ascii=False).replace("</", "<\\/"),
    }
    html = doldur((SABLON / "izle.html").read_text(encoding="utf-8"), degerler, "izle")
    html = varliklari_surumle(html)
    hedef = KOK / "izle" / "index.html"
    hedef.parent.mkdir(parents=True, exist_ok=True)
    hedef.write_text(html, encoding="utf-8")
    return 1


ICERIK = KOK / "icerik"
REHBER_DIZIN = {"tr": "rehber", "en": "guides", "de": "ratgeber", "fr": "guides", "it": "guide", "es": "guias"}
REHBER_ETIKET = "rehber"
HUB_ZORUNLU = ("baslik", "aciklama", "h1", "eyebrow", "lead", "guncelleme", "ui", "urun")
MAKALE_ZORUNLU = ("slug", "baslik", "aciklama", "h1", "eyebrow", "lead", "yayin", "guncelleme", "sira", "ozet",
                  "bolumler", "sss", "kaynaklar", "urun")
UI_ZORUNLU = ("rehber", "icindekiler", "yayin", "guncelleme", "kaynaklar", "kaynaklar_not", "sss", "ilgili", "oku",
              "ekmek", "tum_yazilar", "aylar", "anasayfa_baglanti", "tablo_etiket")
JETON = re.compile(r"\{@([a-z0-9-]+)\}")
_rehber_onbellek: list = []


def rehber_veri():
    """(hub, makale): hub[kod] = dict; makale[grup][kod] = dict. Eksik alan ya da hatalı kimlik derlemeyi durdurur."""
    if _rehber_onbellek:
        return _rehber_onbellek[0]
    hub, makale = {}, {}
    for f in sorted(ICERIK.glob("*.json")):
        if f.stem.count(".") != 1:
            raise SystemExit(f"HATA: icerik/{f.name}: ad '<grup>.<kod>.json' olmalı")
        grup, kod = f.stem.split(".")
        if kod not in REHBER_DIZIN:
            raise SystemExit(f"HATA: icerik/{f.name}: '{kod}' için rehber dizini tanımlı değil (REHBER_DIZIN)")
        v = json.loads(f.read_text(encoding="utf-8"))
        if grup == "hub":
            eksik = [a for a in HUB_ZORUNLU if a not in v] + [a for a in UI_ZORUNLU if a not in v.get("ui", {})]
            hub[kod] = v
        else:
            eksik = [a for a in MAKALE_ZORUNLU if a not in v]
            makale.setdefault(grup, {})[kod] = v
        if eksik:
            raise SystemExit(f"HATA: icerik/{f.name}: eksik alan(lar): {', '.join(eksik)}")
    slugs = {}
    for grup, diller in makale.items():
        for kod, v in diller.items():
            if kod not in hub:
                raise SystemExit(f"HATA: {kod} dilinde yazı var ama icerik/hub.{kod}.json yok")
            if slugs.setdefault((kod, v["slug"]), grup) != grup:
                raise SystemExit(f"HATA: {kod} dilinde aynı slug iki yazıda: {v['slug']}")
    _rehber_onbellek.append((hub, makale))
    return hub, makale


def rehber_hub_yolu(kod: str) -> str:
    on = "" if kod == VARSAYILAN else f"/{kod}"
    return f"{on}/{REHBER_DIZIN[kod]}/"


def rehber_yol(kod: str, grup: str) -> str:
    hub, makale = rehber_veri()
    return rehber_hub_yolu(kod) if grup == "hub" else f"{rehber_hub_yolu(kod)}{makale[grup][kod]['slug']}/"


def rehber_esler(grup: str) -> list:
    """Bu konunun var olduğu diller (DILLER sırasıyla)."""
    hub, makale = rehber_veri()
    var = hub if grup == "hub" else makale[grup]
    return [d["kod"] for d in DILLER if d["kod"] in var]


def rehber_dil_yolu(grup: str):
    """Dil seçicideki hedef: eşdeğer sayfa → yoksa o dilin rehber ana sayfası → yoksa o dilin anasayfası."""
    hub, _ = rehber_veri()
    esler = rehber_esler(grup)

    def yol(k: str) -> str:
        if k in esler:
            return rehber_yol(k, grup)
        if k in hub:
            return rehber_hub_yolu(k)
        return sayfa_yolu(k, "index.html")
    return yol


def rehber_alternatifler(grup: str) -> str:
    kodlar = rehber_esler(grup)
    if len(kodlar) < 2:  # tek dilli yazı: hreflang yok (kendine canonical yeter)
        return ""
    satir = [f'<link rel="alternate" hreflang="{dil_bilgisi(k)["lang"]}" href="{ALAN}{rehber_yol(k, grup)}">' for k in kodlar]
    varsayilan = X_DEFAULT if X_DEFAULT in kodlar else kodlar[0]
    satir.append(f'<link rel="alternate" hreflang="x-default" href="{ALAN}{rehber_yol(varsayilan, grup)}">')
    return "\n".join(satir)


def rehber_footer(kod: str) -> str:
    hub, _ = rehber_veri()
    if kod not in hub:
        return ""
    return f'<li><a href="{rehber_hub_yolu(kod)}">{hub[kod]["ui"]["rehber"]}</a></li>' + arac_footer(kod)


def rehber_baglam(kod: str) -> str:
    hub, _ = rehber_veri()
    if kod not in hub:
        return ""
    return f'<p class="cr-daha"><a href="{rehber_hub_yolu(kod)}">{hub[kod]["ui"]["anasayfa_baglanti"]}</a></p>'


def rehber_sitemap() -> list:
    hub, makale = rehber_veri()
    parca = []
    sirali = [("hub", hub, "0.7")] + [(g, makale[g], "0.7") for g in sorted(makale, key=lambda g: min(v["sira"] for v in makale[g].values()))]
    for grup, diller, oncelik in sirali:
        kodlar = rehber_esler(grup)
        alt = []
        if len(kodlar) > 1:
            alt = [f'    <xhtml:link rel="alternate" hreflang="{dil_bilgisi(k)["lang"]}" href="{ALAN}{rehber_yol(k, grup)}"/>' for k in kodlar]
            varsayilan = X_DEFAULT if X_DEFAULT in kodlar else kodlar[0]
            alt.append(f'    <xhtml:link rel="alternate" hreflang="x-default" href="{ALAN}{rehber_yol(varsayilan, grup)}"/>')
        for k in kodlar:
            parca += ["  <url>", f"    <loc>{ALAN}{rehber_yol(k, grup)}</loc>",
                      f"    <lastmod>{diller[k]['guncelleme']}</lastmod>", "    <changefreq>monthly</changefreq>",
                      f"    <priority>{oncelik}</priority>"] + alt + ["  </url>"]
    return parca


def webp_boyut(yol: Path):
    b = yol.read_bytes()[:40]
    if b[12:16] == b"VP8 ":
        return int.from_bytes(b[26:28], "little") & 0x3FFF, int.from_bytes(b[28:30], "little") & 0x3FFF
    if b[12:16] == b"VP8L":
        bits = int.from_bytes(b[21:25], "little")
        return (bits & 0x3FFF) + 1, ((bits >> 14) & 0x3FFF) + 1
    if b[12:16] == b"VP8X":
        return int.from_bytes(b[24:27], "little") + 1, int.from_bytes(b[27:30], "little") + 1
    raise SystemExit(f"HATA: webp boyutu okunamadı: {yol}")


def rehber_magaza(kod: str, v: dict | None = None) -> str:
    """Rehber yazısının App Store bağlantısı: `ct=site-<kod>-rehber`; yazı `magaza_etiket` taşıyorsa `ct=<magaza_etiket>`
    (24 Kas 2026: karşılaştırma sayfaları `seo-compare-<dil>`). `pt` her durumda bağlantıda kalır."""
    etiket = (v or {}).get("magaza_etiket")
    if not etiket:
        return magaza_baglantisi(kod, REHBER_ETIKET)
    if etiket.startswith("seo-alt-"):  # 14 Ara 2026: alternative sayfaları vitrinsiz bağlantı (App Store ülkeyi kendisi seçer)
        return f"https://apps.apple.com/app/id{UYGULAMA_ID}?pt={SAGLAYICI}&amp;ct={etiket}&amp;mt=8"
    return magaza_baglantisi(kod, "").replace(f"ct=site-{kod}&amp;", f"ct={etiket}&amp;")


def rehber_jetonlari_coz(deger, kod: str, nerede: str, magaza: str | None = None):
    """Metin içindeki {@...} yer tutucularını (özyinelemeli) bu dilin adresleriyle değiştirir."""
    _, makale = rehber_veri()
    if isinstance(deger, dict):
        return {a: rehber_jetonlari_coz(b, kod, nerede, magaza) for a, b in deger.items()}
    if isinstance(deger, list):
        return [rehber_jetonlari_coz(b, kod, nerede, magaza) for b in deger]
    if not isinstance(deger, str):
        return deger

    def degistir(m: re.Match) -> str:
        a = m.group(1)
        sabit = {"hub": rehber_hub_yolu(kod), "anasayfa": sayfa_yolu(kod, "index.html"),
                 "ozellikler": sayfa_yolu(kod, "ozellikler.html"), "nasil": sayfa_yolu(kod, "nasil-yapilir.html"),
                 "corider": sayfa_yolu(kod, "corider.html"), "store": magaza or magaza_baglantisi(kod, REHBER_ETIKET)}
        if kod in arac_veri():
            sabit["arac"] = arac_yol(kod)
        if kod in GECIT_KAPSAM:
            sabit["gecitler"] = gecit_kok(kod)
        if a in sabit:
            return sabit[a]
        if a in makale and kod in makale[a]:
            return rehber_yol(kod, a)
        raise SystemExit(f"HATA {nerede}: {{@{a}}} bu dilde ({kod}) bir sayfaya karşılık gelmiyor")
    return JETON.sub(degistir, deger)


def r_liste(ogeler: list, sirali: bool = False) -> str:
    etiket = "ol" if sirali else "ul"
    return f"<{etiket}>" + "".join(f"<li>{o}</li>" for o in ogeler) + f"</{etiket}>"


# Az sütunlu kısa tablo ("dar": true) telefonda yana kaydırmadan sığar. Kural style.css'te DEĞİL, yalnız o yazının <head>'inde:
# geçit sayfaları style.css'in özetini (?v=) taşıyor, ona dokunmak 3000'den çok sayfayı değiştirir.
TABLO_DAR_CSS = ("\n<style>.rehber-tablo-dar table{min-width:0}@media (max-width:40rem){.rehber-tablo-dar table{font-size:.86rem}"
                 ".rehber-tablo-dar th,.rehber-tablo-dar td{padding:.55rem}.rehber-tablo-dar caption{padding:.8rem .55rem .2rem}}</style>")


def r_tablo(t: dict, ui: dict) -> str:
    bas = "".join(f'<th scope="col">{h}</th>' for h in t["baslik"])
    govde = ""
    for satir in t["satirlar"]:
        govde += f'<tr><th scope="row">{satir[0]}</th>' + "".join(f"<td>{h}</td>" for h in satir[1:]) + "</tr>"
    cap = t.get("baslik_metni", "")
    etiket = _html.escape(duz(cap) or ui["tablo_etiket"], quote=True)
    dar = " rehber-tablo-dar" if t.get("dar") else ""
    cikti = (f'<div class="rehber-tablo{dar}" role="region" aria-label="{etiket}" tabindex="0"><table>'
             + (f"<caption>{cap}</caption>" if cap else "") + f"<thead><tr>{bas}</tr></thead><tbody>{govde}</tbody></table></div>")
    if t.get("not"):
        cikti += f'<p class="kucuk">{t["not"]}</p>'
    return cikti


# ---------------------------------------------------------------------------------------------------------------------
# KARŞILAŞTIRMA SAYFALARI (24 Kas 2026; kullanıcı: "gerçekten detaylı bi kıyaslama ve puanlama … fiyat da koyalım").
# Ortak veri `veri/karsilastirma.json` (uygulamalar, kriterler + ağırlık + 0–5 kuralı, hücreler, fiyat, App Store puanı).
# Yazı JSON'unda `{"karsi": "<parca>"}` blokları: puan_kartlari (kahramanda), matris, kurallar, magaza, fiyat. `{"kartlar": [...]}`
# simgeli kart ızgarası (her yazıda kullanılabilir). Toplam = Σ ağırlık × puan / 5; sıralama toplam puana göre (eşitlikte veri sırası).
# KURAL: toplam puan ve App Store puanı JSON-LD'ye YAZILMAZ (öz-puan şeması Google kurallarına aykırı); yalnız düz HTML.
# ---------------------------------------------------------------------------------------------------------------------
KARSI_DOSYA = KOK / "veri" / "karsilastirma.json"
_karsi_onbellek: dict = {}


def karsi_veri() -> dict:
    if not _karsi_onbellek:
        d = json.loads(KARSI_DOSYA.read_text(encoding="utf-8"))
        agirlik = sum(k["agirlik"] for k in d["kriterler"])
        if agirlik != 100:
            raise SystemExit(f"HATA: veri/karsilastirma.json ağırlık toplamı {agirlik} (100 olmalı)")
        for u in d["uygulamalar"]:
            h = d["hucreler"][u["id"]]
            for k in d["kriterler"]:
                c = h[k["id"]]
                if c["p"] not in (0, 1, 3, 5) or c["d"] not in ("v", "k", "x", "b"):
                    raise SystemExit(f"HATA: karsilastirma {u['id']}/{k['id']}: puan {c['p']} / durum {c['d']}")
                if c["d"] == "b" and c["p"]:
                    raise SystemExit(f"HATA: karsilastirma {u['id']}/{k['id']}: 'not stated' hücre 0 puan almalı")
            u["toplam"] = round(sum(k["agirlik"] * h[k["id"]]["p"] / 5 for k in d["kriterler"]))
        d["sirali"] = sorted(d["uygulamalar"], key=lambda u: -u["toplam"])
        _karsi_onbellek.update(d)
    return _karsi_onbellek


# [RAKİP] ALTERNATIVE SAYFALARI (14 Ara 2026; kullanıcı: "Rever, Kurviger, Riser, Detecht" + Kurviger/calimoto Almancası).
# Karşılaştırmanın iki sütunlu biçimi: Motoseyir + tek rakip. Yazı JSON'u `"karsilastirma": true` + `"alternatif": "<rakip id>"`
# taşır; kriter/ağırlık/kural ve Motoseyir hücreleri `veri/karsilastirma.json`dan, rakip hücreleri o günün tarihiyle
# `veri/alternatif.json`dan. Fiyat RAKAMI ve App Store puanı yok (fiyat yerine anasayfanın #fiyat bölümüne bağlantı); rakip
# logosu yok (yerine adın baş harfi). App Store bağlantısı vitrinsiz `ct=seo-alt-<rakip>` (rehber_magaza).
ALT_DOSYA = KOK / "veri" / "alternatif.json"
_alt_onbellek: dict = {}
ALT_UI = {
    "en": {"dugme": "Get Motoseyir", "fiyat": "Motoseyir prices in your country", "kontrol": "Facts about {ad} checked on {tarih}"},
    "de": {"dugme": "Motoseyir laden", "fiyat": "Motoseyir-Preise in deinem Land", "kontrol": "Angaben zu {ad} geprüft am {tarih}"},
}


def alt_veri() -> dict:
    if not _alt_onbellek:
        d = json.loads(ALT_DOSYA.read_text(encoding="utf-8"))
        k = karsi_veri()
        for uid, h in d["hucreler"].items():
            for kr in k["kriterler"]:
                c = h[kr["id"]]
                if c["p"] not in (0, 1, 3, 5) or c["d"] not in ("v", "k", "x", "b"):
                    raise SystemExit(f"HATA: alternatif {uid}/{kr['id']}: puan {c['p']} / durum {c['d']}")
                if c["d"] == "b" and c["p"]:
                    raise SystemExit(f"HATA: alternatif {uid}/{kr['id']}: 'not stated' hücre 0 puan almalı")
                if c["d"] != "b" and not c.get("k", "").startswith("https://"):
                    raise SystemExit(f"HATA: alternatif {uid}/{kr['id']}: kaynak ('k') yok")
        _alt_onbellek.update(d)
    return _alt_onbellek


def alt_uygulamalar(rakip: str) -> list:
    """İki sütun: Motoseyir (karşılaştırma verisinden) + rakip (alternatif verisinden); toplam puana göre sıralı."""
    k, a = karsi_veri(), alt_veri()
    biz = next(u for u in k["uygulamalar"] if u.get("biz"))
    r = {"id": rakip, "_harf": True, **a["uygulamalar"][rakip]}
    for u, h in ((biz, k["hucreler"]["motoseyir"]), (r, a["hucreler"][rakip])):
        u["_h"] = h
        u["_toplam"] = round(sum(kr["agirlik"] * h[kr["id"]]["p"] / 5 for kr in k["kriterler"]))
    return sorted([biz, r], key=lambda u: -u["_toplam"])


KARSI_DURUM_SVG = {
    "v": '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M3.5 8.5l3 3 6-7" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    "k": '<svg viewBox="0 0 16 16" aria-hidden="true"><circle cx="8" cy="8" r="5.5" fill="none" stroke="currentColor" stroke-width="2"/><path d="M8 2.5a5.5 5.5 0 0 1 0 11z" fill="currentColor"/></svg>',
    "x": '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M4.5 4.5l7 7m0-7l-7 7" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/></svg>',
    "b": '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M4 8h8" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/></svg>',
}
KART_SVG = {
    "viraj": '<path d="M5 20c0-6 14-4 14-10S9 5 9 5" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/><circle cx="5" cy="20" r="2" fill="currentColor"/><circle cx="9" cy="5" r="2" fill="currentColor"/>',
    "bayrak": '<path d="M5 21V4m0 0h11l-2 4 2 4H5" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/>',
    "araba": '<rect x="3" y="5" width="18" height="12" rx="2.5" fill="none" stroke="currentColor" stroke-width="2"/><path d="M8 21h8M12 17v4M8 13l3-5 2 3 3-4" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>',
    "grup": '<circle cx="8" cy="8" r="3" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="17" cy="9" r="2.5" fill="none" stroke="currentColor" stroke-width="2"/><path d="M2.5 20c.5-4 3-6 5.5-6s5 2 5.5 6M14 20c.3-3 1.6-4.6 3-4.6s3.2 1.6 3.5 4.6" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>',
    "dunya": '<circle cx="12" cy="12" r="9" fill="none" stroke="currentColor" stroke-width="2"/><path d="M3 12h18M12 3c3 3.5 3 14.5 0 18M12 3c-3 3.5-3 14.5 0 18" fill="none" stroke="currentColor" stroke-width="2"/>',
    "cuzdan": '<rect x="3" y="6" width="18" height="13" rx="2.5" fill="none" stroke="currentColor" stroke-width="2"/><path d="M16 12.5h2M3 9h18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>',
    "ses": '<rect x="9" y="3" width="6" height="11" rx="3" fill="none" stroke="currentColor" stroke-width="2"/><path d="M5.5 11a6.5 6.5 0 0 0 13 0M12 17.5V21" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>',
    "harita": '<path d="M3 6l6-2 6 2 6-2v14l-6 2-6-2-6 2z M9 4v14M15 6v14" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/>',
    "dag": '<path d="M2 20l7-12 4 6 3-4 6 10z" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/>',
}


def r_kartlar(kartlar: list) -> str:
    ogeler = []
    for k in kartlar:
        svg = KART_SVG.get(k.get("ikon", ""), "")
        ik = f'<span class="kart-ikon" aria-hidden="true"><svg viewBox="0 0 24 24">{svg}</svg></span>' if svg else ""
        ogeler.append(f'<li class="kart-kutu">{ik}<h3>{k["h3"]}</h3><p>{k["p"]}</p></li>')
    return '<ul class="kart-izgara">' + "".join(ogeler) + "</ul>"


def _karsi_ikon(u: dict, boyut: int = 40) -> str:
    if u.get("_harf"):
        return f'<span class="karsi-ikon karsi-harf" aria-hidden="true" style="width:{boyut}px;height:{boyut}px">{u["ad"][0].upper()}</span>'
    return f'<img class="karsi-ikon" src="/m/karsi/{u["id"]}.png" alt="" width="{boyut}" height="{boyut}" loading="lazy">'


def _karsi_magaza_puan(u: dict, vitrin: str, t: dict, kod: str) -> str:
    p = u.get("puan", {}).get(vitrin)
    if p is None:
        return f'<span class="karsi-yok">{t["magazada_yok"]}</span>'
    puan, oy = p
    if not oy:
        return f'<span class="karsi-yok">{t["oy_yok"]}</span>'
    ondalik = "," if kod in ("de", "tr") else "."
    bin = "." if kod in ("de", "tr") else ","
    ps = f"{puan:.1f}".replace(".", ondalik)
    os_ = f"{oy:,}".replace(",", bin)
    az = f' <span class="karsi-az">({t["az_oy"]})</span>' if oy < 50 else ""
    return f'<span class="karsi-yildiz" aria-hidden="true">★</span> <strong>{ps}</strong> · {os_} {t["oy_tek"] if oy == 1 else t["oy"]}{az}'


def r_karsi(parca: str, kod: str) -> str:
    d = karsi_veri()
    t = d["metin"][kod]
    vitrin = d["vitrin"][kod]
    if parca == "puan_kartlari":
        ogeler = []
        for i, u in enumerate(d["sirali"]):
            biz = " biz" if u.get("biz") else ""
            rozet = f'<span class="karsi-rozet">{t["biz"]}</span>' if u.get("biz") else ""
            ogeler.append(
                f'<li class="karsi-puan{biz}"><div class="karsi-puan-ust">{_karsi_ikon(u, 44)}<div><p class="karsi-ad">{u["ad"]}</p>{rozet}</div>'
                f'<p class="karsi-sayi"><strong>{u["toplam"]}</strong><span>/100</span></p></div>'
                f'<div class="karsi-cubuk" aria-hidden="true"><span style="width:{u["toplam"]}%"></span></div>'
                f'<p class="karsi-magaza-satir"><span class="karsi-etiket">{t["magaza_puan"]} · {t["vitrin"]}</span>{_karsi_magaza_puan(u, vitrin, t, kod)}</p></li>')
        return (f'<div class="karsi-puanlar"><p class="karsi-puanlar-baslik">{t["toplam"]} <span>({t["uzerinden"]})</span></p>'
                f'<ol class="karsi-puan-liste">' + "".join(ogeler) + "</ol></div>")
    if parca == "matris":
        bas = f'<th scope="col" class="karsi-kriter-bas">{t["kriter"]}</th>' + "".join(
            f'<th scope="col" class="{"biz" if u.get("biz") else ""}">{_karsi_ikon(u, 32)}<span>{u["ad"]}</span></th>' for u in d["sirali"])
        satir = []
        for k in d["kriterler"]:
            hucre = []
            for u in d["sirali"]:
                c = d["hucreler"][u["id"]][k["id"]]
                noktalar = "".join(f'<i class="{"dolu" if j < c["p"] else ""}"></i>' for j in range(5))
                hucre.append(f'<td class="{"biz" if u.get("biz") else ""}"><span class="karsi-durum d-{c["d"]}" title="{t["dur"][c["d"]]}">'
                             f'{KARSI_DURUM_SVG[c["d"]]}<span class="gorunmez">{t["dur"][c["d"]]}: </span></span>{c[kod]}'
                             f'<span class="karsi-nokta" role="img" aria-label="{c["p"]}/5">{noktalar}<b>{c["p"]}/5</b></span></td>')
            satir.append(f'<tr><th scope="row">{k["ad"][kod]}<span class="karsi-agirlik">{t["agirlik"]} {k["agirlik"]}</span></th>{"".join(hucre)}</tr>')
        satir.append(f'<tr class="karsi-toplam"><th scope="row">{t["toplam"]}</th>' + "".join(
            f'<td class="{"biz" if u.get("biz") else ""}"><strong>{u["toplam"]}</strong>/100</td>' for u in d["sirali"]) + "</tr>")
        satir.append(f'<tr class="karsi-ara"><th scope="rowgroup" colspan="{len(d["sirali"]) + 1}">{t["bilgi_baslik"]}</th></tr>')
        for b in d["bilgi"]:
            satir.append(f'<tr><th scope="row">{b["ad"][kod]}</th>' + "".join(
                f'<td class="{"biz" if u.get("biz") else ""}"><span class="karsi-durum d-{b["hucre"][u["id"]]["d"]}">{KARSI_DURUM_SVG[b["hucre"][u["id"]]["d"]]}</span>'
                f'{b["hucre"][u["id"]][kod]}</td>' for u in d["sirali"]) + "</tr>")
        return (f'<p class="karsi-ipucu">{t["mobil_ipucu"]} →</p>'
                f'<div class="rehber-tablo karsi-matris" role="region" aria-label="{t["mtablo_etiket"]}" tabindex="0"><table>'
                f'<thead><tr>{bas}</tr></thead><tbody>{"".join(satir)}</tbody></table></div>')
    if parca == "kurallar":
        satir = "".join(f'<tr><th scope="row">{k["ad"][kod]}</th><td class="karsi-agirlik-hucre">{k["agirlik"]}</td><td>{k["kural"][kod]}</td></tr>'
                        for k in d["kriterler"])
        return (f'<div class="rehber-tablo" role="region" aria-label="{t["kural_etiket"]}" tabindex="0"><table><thead><tr>'
                f'<th scope="col">{t["kriter"]}</th><th scope="col">{t["agirlik"]}</th><th scope="col">{t["kural"]}</th></tr></thead>'
                f'<tbody>{satir}</tbody></table></div>')
    if parca == "magaza":
        vitrinler = [("us", "US"), ("de", "DE"), ("tr", "TR")]
        bas = f'<th scope="col">App</th>' + "".join(f'<th scope="col" class="{"secili" if v == vitrin else ""}">App Store {e}</th>' for v, e in vitrinler)
        satir = "".join(f'<tr><th scope="row">{_karsi_ikon(u, 24)} {u["ad"]}</th>' + "".join(
            f'<td class="{"secili" if v == vitrin else ""}">{_karsi_magaza_puan(u, v, t, kod)}</td>' for v, _ in vitrinler) + "</tr>"
            for u in d["uygulamalar"])
        return (f'<div class="rehber-tablo karsi-magaza" role="region" aria-label="{t["magaza_puan"]}" tabindex="0"><table>'
                f'<thead><tr>{bas}</tr></thead><tbody>{satir}</tbody></table></div>')
    if parca == "fiyat":
        kartlar = []
        for u in d["uygulamalar"]:
            liste = u["fiyat"].get(vitrin)
            if liste:
                govde = "<dl>" + "".join(
                    f'<div><dt>{(x[2] + " · ") if len(x) > 2 else ""}{t["plan"][x[0]]}</dt><dd>{x[1]}</dd></div>' for x in liste) + "</dl>"
            else:
                govde = f'<p class="karsi-yok">{t["magazada_yok"]}</p>'
            not_ = u.get("fiyat_not", {}).get(kod, "")
            magaza = u["magaza"].get(vitrin) or next(iter(u["magaza"].values()))
            kartlar.append(f'<li class="karsi-fiyat{" biz" if u.get("biz") else ""}"><div class="karsi-fiyat-ust">{_karsi_ikon(u, 36)}<h3>{u["ad"]}</h3></div>'
                           f'{govde}' + (f'<p class="kucuk">{not_}</p>' if not_ else "")
                           + f'<p class="karsi-fiyat-link"><a href="{magaza}" rel="noopener">{t["magaza_link"]}</a></p></li>')
        return f'<ul class="karsi-fiyatlar">{"".join(kartlar)}</ul><p class="kucuk">{t["fiyat_kaynak"]}</p>'
    raise SystemExit(f"HATA: bilinmeyen karşılaştırma parçası: {parca}")


def r_alt(parca: str, kod: str, rakip: str) -> str:
    """Alternative sayfasının karşılaştırma parçaları: puan_kartlari, matris, kurallar (iki sütun; puan/fiyat rakamı yok)."""
    d, a = karsi_veri(), alt_veri()
    t = d["metin"][kod]
    ul = alt_uygulamalar(rakip)
    if parca == "kurallar":
        return r_karsi("kurallar", kod)
    if parca == "puan_kartlari":
        ogeler = []
        for u in ul:
            biz = " biz" if u.get("biz") else ""
            rozet = f'<span class="karsi-rozet">{t["biz"]}</span>' if u.get("biz") else ""
            ogeler.append(
                f'<li class="karsi-puan{biz}"><div class="karsi-puan-ust">{_karsi_ikon(u, 44)}<div><p class="karsi-ad">{u["ad"]}</p>{rozet}</div>'
                f'<p class="karsi-sayi"><strong>{u["_toplam"]}</strong><span>/100</span></p></div>'
                f'<div class="karsi-cubuk" aria-hidden="true"><span style="width:{u["_toplam"]}%"></span></div></li>')
        return (f'<div class="karsi-puanlar karsi-iki"><p class="karsi-puanlar-baslik">{t["toplam"]} <span>({t["uzerinden"]})</span></p>'
                f'<ol class="karsi-puan-liste">' + "".join(ogeler) + "</ol></div>")
    if parca == "matris":
        bas = f'<th scope="col" class="karsi-kriter-bas">{t["kriter"]}</th>' + "".join(
            f'<th scope="col" class="{"biz" if u.get("biz") else ""}">{_karsi_ikon(u, 32)}<span>{u["ad"]}</span></th>' for u in ul)
        satir = []
        for k in d["kriterler"]:
            hucre = []
            for u in ul:
                c = u["_h"][k["id"]]
                noktalar = "".join(f'<i class="{"dolu" if j < c["p"] else ""}"></i>' for j in range(5))
                hucre.append(f'<td class="{"biz" if u.get("biz") else ""}"><span class="karsi-durum d-{c["d"]}" title="{t["dur"][c["d"]]}">'
                             f'{KARSI_DURUM_SVG[c["d"]]}<span class="gorunmez">{t["dur"][c["d"]]}: </span></span>{c[kod]}'
                             f'<span class="karsi-nokta" role="img" aria-label="{c["p"]}/5">{noktalar}<b>{c["p"]}/5</b></span></td>')
            satir.append(f'<tr><th scope="row">{k["ad"][kod]}<span class="karsi-agirlik">{t["agirlik"]} {k["agirlik"]}</span></th>{"".join(hucre)}</tr>')
        satir.append(f'<tr class="karsi-toplam"><th scope="row">{t["toplam"]}</th>' + "".join(
            f'<td class="{"biz" if u.get("biz") else ""}"><strong>{u["_toplam"]}</strong>/100</td>' for u in ul) + "</tr>")
        satir.append(f'<tr class="karsi-ara"><th scope="rowgroup" colspan="{len(ul) + 1}">{t["bilgi_baslik"]}</th></tr>')
        for b in a["bilgi"]:
            satir.append(f'<tr><th scope="row">{b["ad"][kod]}</th>' + "".join(
                f'<td class="{"biz" if u.get("biz") else ""}"><span class="karsi-durum d-{b["hucre"][u["id"]]["d"]}">{KARSI_DURUM_SVG[b["hucre"][u["id"]]["d"]]}</span>'
                f'{b["hucre"][u["id"]][kod]}</td>' for u in ul) + "</tr>")
        return (f'<div class="rehber-tablo karsi-matris karsi-iki" role="region" aria-label="{t["mtablo_etiket"]}" tabindex="0"><table>'
                f'<thead><tr>{bas}</tr></thead><tbody>{"".join(satir)}</tbody></table></div>')
    raise SystemExit(f"HATA: alternative sayfasında kullanılamayan parça: {parca} (fiyat rakamı ve App Store puanı yok)")


def r_alt_cta(kod: str, magaza: str, rakip: str, ui: dict) -> str:
    """Alternative sayfasının ilk ekranındaki tek ana düğme (Android'de m/z.js `data-play`e çevirir) + fiyat bağlantısı + kontrol tarihi."""
    a, au = alt_veri(), ALT_UI[kod]
    kontrol = au["kontrol"].format(ad=a["uygulamalar"][rakip]["ad"], tarih=r_tarih(a["tarih"], ui))
    return (f'<p class="karsi-hero-cta"><a class="btn btn-primary" href="{magaza}" data-play="{play_esi(magaza, kod)}">{au["dugme"]}</a>'
            f'<a class="karsi-fiyat-bag" href="{sayfa_yolu(kod, "index.html")}#fiyat">{au["fiyat"]} →</a></p>'
            f'<p class="karsi-kontrol">{kontrol}</p>')


def r_bloklar(bloklar: list, ui: dict) -> str:
    cikti = []
    for b in bloklar:
        (tur, deger), = b.items()
        if tur == "karsi":
            cikti.append(r_alt(deger, ui["_kod"], ui["_alt"]) if ui.get("_alt") else r_karsi(deger, ui["_kod"]))
            continue
        if tur == "kartlar":
            cikti.append(r_kartlar(deger))
            continue
        if tur == "p":
            cikti.append(f"<p>{deger}</p>")
        elif tur == "h3":
            cikti.append(f"<h3>{deger}</h3>")
        elif tur == "liste":
            cikti.append(r_liste(deger))
        elif tur == "adimlar":
            cikti.append(r_liste(deger, True))
        elif tur == "tablo":
            cikti.append(r_tablo(deger, ui))
        elif tur == "not":
            cikti.append(f'<p class="kucuk">{deger}</p>')
        else:
            raise SystemExit(f"HATA: bilinmeyen blok türü: {tur}")
    return "\n".join(cikti)


def r_tarih(iso: str, ui: dict) -> str:
    y, a, g = iso.split("-")
    return f"{int(g)} {ui['aylar'][int(a) - 1]} {y}"


def guncel_satir(kod: str, v: dict) -> str:
    """Araç ve tanıtım sayfalarında görünür "Güncelleme: <tarih>" satırı (rehber yazılarındakiyle aynı etiketler)."""
    hub, _ = rehber_veri()
    ui = hub[kod]["ui"]
    return f'<p class="tur-nasil rehber-meta">{ui["guncelleme"]}: <time datetime="{v["guncelleme"]}">{r_tarih(v["guncelleme"], ui)}</time></p>'


def r_urun(urun: dict, kod: str, metin: dict, magaza: str | None = None) -> str:
    """Motoseyir bloğu: rolü 'kendi turunu çiz'; hazır rotalar yalnız `ikincil` cümlede (konumlandırma kuralı)."""
    govde = f'<h2>{urun["h2"]}</h2>\n' + "".join(f"<p>{p}</p>\n" for p in urun["p"])
    if urun.get("adimlar"):
        govde += r_liste(urun["adimlar"], True) + "\n"
    if urun.get("ikincil"):
        govde += f'<p class="kucuk">{urun["ikincil"]}</p>\n'
    govde += f'<p class="magaza-dugmeleri">{magaza_dugmeleri(magaza or magaza_baglantisi(kod, REHBER_ETIKET), kod, metin, "btn btn-primary")}</p>\n'
    gorsel = ""
    if urun.get("gorsel"):
        ad = urun["gorsel"]
        k = kod if (KOK / f"m/ekran-{ad}-{kod}.webp").exists() else "en"
        yol = KOK / f"m/ekran-{ad}-{k}.webp"
        w, h = webp_boyut(yol)
        gorsel = (f'<img src="/m/ekran-{ad}-{k}.webp" alt="{_html.escape(urun["gorsel_alt"], quote=True)}" '
                  f'width="{w}" height="{h}" loading="lazy">')
    govde = govde.replace("<h2>", '<h2 id="urun-h2">', 1)
    return f'<section class="rehber-urun" aria-labelledby="urun-h2">\n<div>{govde}</div>\n{gorsel}\n</section>'


def r_karsi_cta(urun: dict, kod: str, metin: dict, magaza: str) -> str:
    """Karşılaştırma sayfasının kapanış çağrısı: petrol zeminli bant, App Store + Google Play, uygulamanın gerçek iki ekranı
    (m/ekran-<ad>-<kod>.webp; o dilde yoksa en)."""
    gorseller = []
    for ad, alt in zip(urun.get("gorseller", []), urun.get("gorsel_altlar", [])):
        k = kod if (KOK / f"m/ekran-{ad}-{kod}.webp").exists() else "en"
        w, h = webp_boyut(KOK / f"m/ekran-{ad}-{k}.webp")
        gorseller.append(f'<img src="/m/ekran-{ad}-{k}.webp" alt="{_html.escape(alt, quote=True)}" width="{w}" height="{h}" loading="lazy">')
    govde = (f'<h2 id="urun-h2">{urun["h2"]}</h2>' + "".join(f"<p>{p}</p>" for p in urun["p"])
             + f'<p class="magaza-dugmeleri">{magaza_dugmeleri(magaza, kod, metin, "btn btn-light")}</p>'
             + f'<p class="kucuk">{urun["ikincil"]}</p>')
    return (f'<section class="karsi-cta" aria-labelledby="urun-h2"><div class="karsi-cta-metin">{govde}</div>'
            f'<div class="karsi-cta-ekran">{"".join(gorseller)}</div></section>')


def r_ekmek(kod: str, ui: dict, metin: dict, son: str | None) -> str:
    hub = rehber_hub_yolu(kod)
    ogeler = [f'<a href="{sayfa_yolu(kod, "index.html")}">{metin["nav_anasayfa"]}</a>']
    ogeler.append(f'<a href="{hub}">{ui["rehber"]}</a>' if son else f'<span aria-current="page">{ui["rehber"]}</span>')
    if son:
        ogeler.append(f'<span aria-current="page">{son}</span>')
    return f'<nav class="rehber-ekmek" aria-label="{ui["ekmek"]}">' + " <span aria-hidden=\"true\">›</span> ".join(ogeler) + "</nav>"


def r_makale_govde(kod: str, grup: str, v: dict, ui: dict, metin: dict) -> str:
    hub, makale = rehber_veri()
    bolumler = v["bolumler"]
    for i, b in enumerate(bolumler):
        b.setdefault("id", f"b{i + 1}")
    icindekiler = ""
    if len(bolumler) >= 4:
        icindekiler = (f'<nav class="rehber-icindekiler" aria-label="{ui["icindekiler"]}"><p class="rehber-icindekiler-baslik">{ui["icindekiler"]}</p><ol>'
                       + "".join(f'<li><a href="#{b["id"]}">{b["h2"]}</a></li>' for b in bolumler) + "</ol></nav>")
    karsi = bool(v.get("karsilastirma"))
    alt = v.get("alternatif")
    if karsi:
        ui = {**ui, "_kod": kod, "_alt": alt}
    parca = [f'<section class="section rehber-ust{" karsi-ust" if karsi else ""}"><div class="wrap">', r_ekmek(kod, ui, metin, duz(v["h1"])),
             f'<span class="eyebrow">{v["eyebrow"]}</span>', f"<h1>{v['h1']}</h1>", f'<p class="section-lead">{v["lead"]}</p>',
             r_alt_cta(kod, rehber_magaza(kod, v), alt, ui) if alt else "",
             (f'<p class="karsi-tarafsiz">{v["tarafsizlik"]}</p>' + (r_alt("puan_kartlari", kod, alt) if alt else r_karsi("puan_kartlari", kod))) if karsi else "",
             f'<p class="rehber-meta">{ui["yayin"]}: <time datetime="{v["yayin"]}">{r_tarih(v["yayin"], ui)}</time> · '
             f'{ui["guncelleme"]}: <time datetime="{v["guncelleme"]}">{r_tarih(v["guncelleme"], ui)}</time></p>',
             "</div></section>", f'<section class="section section-2 rehber-govde"><div class="wrap"><div class="rehber-kolon{" karsi-kolon" if karsi else ""}">']
    if icindekiler:
        parca.append(icindekiler)
    for b in bolumler:
        parca.append(f'<section id="{b["id"]}" class="rehber-bolum"><h2>{b["h2"]}</h2>\n{r_bloklar(b["icerik"], ui)}</section>')
    parca.append(r_karsi_cta(v["urun"], kod, metin, rehber_magaza(kod, v)) if karsi else r_urun(v["urun"], kod, metin, rehber_magaza(kod, v)))
    if v["sss"]:
        parca.append(f'<section id="sss" class="rehber-bolum"><h2>{ui["sss"]}</h2><ul class="rehber-sss-liste">'
                     + "".join(f"<li><h3>{s['s']}</h3><p>{s['c']}</p></li>" for s in v["sss"]) + "</ul></section>")
    digerleri = sorted(((makale[g][kod]["sira"], g) for g in makale if kod in makale[g] and g != grup))
    if digerleri:
        parca.append(f'<section class="rehber-bolum rehber-ilgili"><h2>{ui["ilgili"]}</h2><ul>'
                     + "".join(f'<li><a href="{rehber_yol(kod, g)}">{makale[g][kod]["h1"]}</a></li>' for _, g in digerleri)
                     + f'</ul><p><a href="{rehber_hub_yolu(kod)}">{ui["tum_yazilar"]}</a></p>'
                     + (f'<p><a href="{arac_yol(kod)}">{ui["arac_baglanti"]}</a></p>' if kod in arac_veri() and "arac_baglanti" in ui else "")
                     + (f'<p>{ozel_baglanti("veri", kod)}</p>' if kod in OZEL_DILLER else "")
                     + '</section>')
    kaynak_liste = "".join(f'<li><a href="{k["url"]}" rel="noopener">{k["ad"]}</a></li>' for k in v["kaynaklar"])
    parca.append(f'<section id="kaynaklar" class="rehber-bolum rehber-kaynaklar"><h2>{ui["kaynaklar"]}</h2>'
                 f'<p class="kucuk">{v.get("kaynaklar_not") or ui["kaynaklar_not"]}</p><ul>{kaynak_liste}</ul></section>')
    parca.append("</div></div></section>")
    return "\n".join(parca)


# Rehber ana sayfasında en üstte öne çıkan karşılaştırma kartı (24 Kas 2026, kullanıcı: "guides'ta en üste koyalım"). O dilde
# karşılaştırma yazısı yoksa İngilizce yazıya bağlanır; kart metni o dilde (aşağıdaki sözlük), hedefin dili "(English)" diye belirtilir.
HUB_KARSI_YEDEK = {
    "fr": ("Comparatif", "Applications de navigation moto comparées", "Cinq applications notées sur douze critères publiés, avec leurs prix et leurs notes App Store.", "Lire le comparatif (en anglais)"),
    "it": ("Confronto", "App di navigazione per moto a confronto", "Cinque app valutate su dodici criteri pubblicati, con prezzi e voti dell'App Store.", "Leggi il confronto (in inglese)"),
    "es": ("Comparativa", "Apps de navegación para moto comparadas", "Cinco apps puntuadas en doce criterios publicados, con precios y valoraciones del App Store.", "Leer la comparativa (en inglés)"),
}


def r_hub_one_cikan(kod: str) -> str:
    _, makale = rehber_veri()
    grup = next((g for g, m in makale.items() if any(x.get("karsilastirma") and not x.get("alternatif") for x in m.values())), None)
    if not grup:
        return ""
    d = karsi_veri()
    m = makale[grup]
    if kod in m:
        v = m[kod]
        yol, ust, h, ozet, oku, hedef_kod = rehber_yol(kod, grup), v["eyebrow"], v["h1"], v["ozet"], v.get("hub_oku", ""), kod
    elif kod in HUB_KARSI_YEDEK:
        ust, h, ozet, oku = HUB_KARSI_YEDEK[kod]
        yol, hedef_kod = rehber_yol("en", grup), "en"
    else:
        return ""
    ikonlar = "".join(f'<li>{_karsi_ikon(u, 40)}<span>{u["ad"]}</span><b>{u["toplam"]}</b></li>' for u in d["sirali"])
    return (f'<article class="hub-one-cikan"><div class="hub-one-cikan-metin"><span class="eyebrow">{ust}</span>'
            f'<h2><a href="{yol}"{"" if hedef_kod == kod else " hreflang=" + chr(34) + "en" + chr(34)}>{h}</a></h2><p>{ozet}</p>'
            f'<p class="hub-one-cikan-oku"><a class="btn" href="{yol}">{oku}</a></p></div>'
            f'<ol class="hub-one-cikan-ikon" aria-hidden="true">{ikonlar}</ol></article>')


def r_hub_govde(kod: str, v: dict, ui: dict, metin: dict) -> str:
    _, makale = rehber_veri()
    yazilar = sorted((m[kod]["sira"], g) for g, m in makale.items()
                     if kod in m and (not m[kod].get("karsilastirma") or m[kod].get("alternatif")))
    kartlar = "".join(
        f'<li><article class="rehber-kart"><h2><a href="{rehber_yol(kod, g)}">{makale[g][kod]["h1"]}</a></h2>'
        f'<p>{makale[g][kod]["ozet"]}</p><p class="rehber-kart-oku"><a href="{rehber_yol(kod, g)}">{ui["oku"]}</a></p></article></li>'
        for _, g in yazilar)
    return "\n".join([
        '<section class="section rehber-ust"><div class="wrap">', r_ekmek(kod, ui, metin, None),
        f'<span class="eyebrow">{v["eyebrow"]}</span>', f"<h1>{v['h1']}</h1>", f'<p class="section-lead">{v["lead"]}</p>',
        '</div></section>', '<section class="section section-2 rehber-govde"><div class="wrap">',
        r_hub_one_cikan(kod), f'<ul class="rehber-kartlar">{kartlar}</ul>', '<div class="rehber-kolon">',
        (f'<p>{ozel_baglanti("veri", kod)} · {ozel_baglanti("hakkinda", kod)}</p>' if kod in OZEL_DILLER else ""), r_urun(v["urun"], kod, metin), "</div>",
        "</div></section>"])


def rehber_seo_head(v: dict, baslik: str, aciklama: str, url: str, og_locale: str, makale: bool) -> str:
    b, a = _html.escape(baslik, quote=True), nitelik(aciklama)
    satir = ['<meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1,max-video-preview:-1">',
             f'<meta property="og:type" content="{"article" if makale else "website"}">',
             '<meta property="og:site_name" content="Motoseyir">', f'<meta property="og:locale" content="{og_locale}">',
             f'<meta property="og:title" content="{b}">', f'<meta property="og:description" content="{a}">',
             f'<meta property="og:url" content="{url}">', f'<meta property="og:image" content="{SOSYAL_GORSEL}">',
             '<meta property="og:image:type" content="image/jpeg">', '<meta property="og:image:width" content="1200">',
             '<meta property="og:image:height" content="630">']
    if makale:
        satir += [f'<meta property="article:published_time" content="{v["yayin"]}">',
                  f'<meta property="article:modified_time" content="{v["guncelleme"]}">']
    satir += ['<meta name="twitter:card" content="summary_large_image">', f'<meta name="twitter:title" content="{b}">',
              f'<meta name="twitter:description" content="{a}">', f'<meta name="twitter:image" content="{SOSYAL_GORSEL}">',
              '<link rel="apple-touch-icon" href="/img/apple-touch-icon.png">']
    return "\n".join(satir)


def rehber_json_ld(kod: str, grup: str, v: dict, ui: dict, metin: dict, baslik: str, aciklama: str, url: str) -> str:
    """Organization + WebSite + WebPage + BreadcrumbList; yazıda Article (+ görünür SSS varsa FAQPage), ana sayfada CollectionPage."""
    lang = dil_bilgisi(kod)["lang"]
    ana = f"{ALAN}/"
    org = org_dugumu(kod)
    site = {"@type": "WebSite", "@id": f"{ALAN}/#website", "url": ana, "name": "Motoseyir", "inLanguage": lang,
            "publisher": {"@id": f"{ALAN}/#organization"}}
    sayfa = {"@type": "CollectionPage" if grup == "hub" else "WebPage", "@id": f"{url}#sayfa", "url": url, "name": baslik,
             "description": aciklama, "inLanguage": lang, "isPartOf": {"@id": f"{ALAN}/#website"},
             "primaryImageOfPage": {"@type": "ImageObject", "url": SOSYAL_GORSEL, "width": 1200, "height": 630},
             "dateModified": v["guncelleme"], "breadcrumb": {"@id": f"{url}#ekmek"}}
    ogeler = [{"@type": "ListItem", "position": 1, "name": duz(metin["nav_anasayfa"]), "item": f"{ALAN}{sayfa_yolu(kod, 'index.html')}"}]
    if grup == "hub":
        ogeler.append({"@type": "ListItem", "position": 2, "name": duz(ui["rehber"]), "item": url})
    else:
        ogeler.append({"@type": "ListItem", "position": 2, "name": duz(ui["rehber"]), "item": f"{ALAN}{rehber_hub_yolu(kod)}"})
        ogeler.append({"@type": "ListItem", "position": 3, "name": duz(v["h1"]), "item": url})
    graf = [org, site, sayfa, {"@type": "BreadcrumbList", "@id": f"{url}#ekmek", "itemListElement": ogeler}]
    if grup == "hub":
        # 4 Ara 2026: rehber dizininde yazıların listesi ItemList olarak (öne çıkan karşılaştırma kartı + yazı kartları, `sira` düzeninde)
        _, makale = rehber_veri()
        yazilar = sorted(((g, m[kod]) for g, m in makale.items() if kod in m), key=lambda x: x[1]["sira"])
        if yazilar:
            graf.append({"@type": "ItemList", "@id": f"{url}#liste", "numberOfItems": len(yazilar), "itemListElement": [
                {"@type": "ListItem", "position": i + 1, "url": f"{ALAN}{rehber_yol(kod, g)}", "name": duz(y["h1"])} for i, (g, y) in enumerate(yazilar)]})
            sayfa["mainEntity"] = {"@id": f"{url}#liste"}
    if grup != "hub":
        for b in v["bolumler"]:
            ad = next((x["adimlar"] for x in b["icerik"] if "adimlar" in x), None)
            if ad:
                graf.append({"@type": "HowTo", "@id": f"{url}#nasil", "name": duz(b["h2"]), "inLanguage": lang,
                             "step": [{"@type": "HowToStep", "position": i + 1, "text": duz(x)} for i, x in enumerate(ad)]})
                break
        graf.append({"@type": "Article", "@id": f"{url}#makale", "headline": duz(v["h1"]), "description": aciklama,
                     "inLanguage": lang, "datePublished": v["yayin"], "dateModified": v["guncelleme"],
                     "author": {"@id": f"{ALAN}/#organization"}, "publisher": {"@id": f"{ALAN}/#organization"},
                     "mainEntityOfPage": {"@id": f"{url}#sayfa"}, "image": SOSYAL_GORSEL})
        if v.get("karsilastirma"):
            # Karşılaştırma sayfası (24 Kas 2026): Motoseyir'in MobileApplication düğümü + karşılaştırılan uygulamalar ItemList
            # olarak (ad, kendi App Store sayfası, kendi sitesi). Puan/yorum YOK; olgular görünür tablodan ve kaynaklardan.
            graf.append(uygulama_dugumu(kod, rehber_magaza(kod, v)))
            ogeler2 = [{"@type": "ListItem", "position": 1, "item": {"@id": f"{ALAN}/#uygulama"}}]
            for i, r in enumerate(v["rakipler"]):
                ogeler2.append({"@type": "ListItem", "position": i + 2, "item": {
                    "@type": "MobileApplication", "name": r["ad"], "url": r["url"], "sameAs": r["site"],
                    "applicationCategory": "NavigationApplication", "operatingSystem": "iOS, Android"}})
            graf.append({"@type": "ItemList", "@id": f"{url}#karsilastirma", "name": duz(v["h1"]), "itemListElement": ogeler2})
            sayfa["about"] = {"@id": f"{url}#karsilastirma"}
        if v["sss"]:
            graf.append({"@type": "FAQPage", "@id": f"{url}#sss", "inLanguage": lang, "mainEntity": [
                {"@type": "Question", "name": duz(s["s"]), "acceptedAnswer": {"@type": "Answer", "text": duz(s["c"])}} for s in v["sss"]]})
            sayfa["mainEntity"] = {"@id": f"{url}#sss"}
    govde = json.dumps({"@context": "https://schema.org", "@graph": graf}, ensure_ascii=False, indent=2)
    return '<script type="application/ld+json">\n' + govde.replace("</", "<\\/") + "\n</script>"


# DÜĞME/FİYAT DENETİMİ (14 Ara 2026): karşılaştırma sayfalarının kaynak listesi ve fiyat kartları Motoseyir'in App Store sayfasına
# `pt`/`ct` olmadan bağlanıyordu (App Store Connect'te kampanya görünmüyordu). Rehber sayfasında Motoseyir'e giden her App Store
# bağlantısı (yalnız görünür href; JSON-LD'deki kimlik adresleri olduğu gibi kalır) sayfanın kendi kampanya etiketini alır.
_KENDI_MAGAZA = re.compile(r'(?<=href=")https://apps\.apple\.com/(?:[a-z]{2}/)?app/(?:[^/"?]+/)?id' + UYGULAMA_ID + r'(?=")')


def kendi_magaza_etiketle(html: str, magaza: str) -> str:
    m = re.search(r"ct=([A-Za-z0-9_-]+)", magaza)
    if not m:
        return html
    return _KENDI_MAGAZA.sub(lambda x: f"{x.group(0)}?pt={SAGLAYICI}&amp;ct={m.group(1)}&amp;mt=8", html)


def rehber_yaz() -> int:
    """Her hub ve yazıyı `<dizin>/index.html` olarak yazar; yazılan dosya sayısını döndürür."""
    hub, makale = rehber_veri()
    sablon = (SABLON / "rehber.html").read_text(encoding="utf-8")
    yazilan = 0
    sayfalar = [("hub", k, hub[k]) for k in hub] + [(g, k, v) for g, m in makale.items() for k, v in m.items()]
    for grup, kod, v0 in sayfalar:
        d = dil_bilgisi(kod)
        metin = json.loads((DIL / f"{kod}.json").read_text(encoding="utf-8"))
        v = rehber_jetonlari_coz(v0, kod, f"icerik/{grup}.{kod}.json", rehber_magaza(kod, v0))
        ui = rehber_jetonlari_coz(hub[kod]["ui"], kod, f"icerik/hub.{kod}.json")
        yol = rehber_yol(kod, grup)
        url = f"{ALAN}{yol}"
        baslik = duz(v["baslik"])
        tam = f"{baslik} — Motoseyir"
        baslik_tam = tam if len(tam) <= 60 else baslik
        aciklama = duz(v["aciklama"])
        govde = r_hub_govde(kod, v, ui, metin) if grup == "hub" else r_makale_govde(kod, grup, v, ui, metin)
        degerler = {
            **metin,
            "lang": d["lang"], "baslik_tam": _html.escape(baslik_tam, quote=False),
            "aciklama_nitelik": _html.escape(aciklama, quote=True), "kanonik": url,
            "alternatifler": rehber_alternatifler(grup),
            "seo_head": rehber_seo_head(v, baslik_tam, aciklama, url, d["og"], grup != "hub"),
            "json_ld": rehber_json_ld(kod, grup, v, ui, metin, baslik_tam, aciklama, url)
                       + (TABLO_DAR_CSS if "rehber-tablo-dar" in govde else ""),
            "dil_secici": dil_secici(kod, "", metin, rehber_dil_yolu(grup)),
            "dil_altbilgi": dil_altbilgi(kod, "", rehber_dil_yolu(grup)),
            "store": rehber_magaza(kod, v), "gizlilik_url": gizlilik_url(kod),
            "impressum_url": impressum_url(kod), "anasayfa_url": sayfa_yolu(kod, "index.html"),
            "corider_url": sayfa_yolu(kod, "corider.html"), "ozellikler_url": sayfa_yolu(kod, "ozellikler.html"),
            "nasil_url": sayfa_yolu(kod, "nasil-yapilir.html"), "hub_url": rehber_hub_yolu(kod),
            "ui_rehber": ui["rehber"], "uygulama_id": UYGULAMA_ID, "yil": YIL, "rehber_icerik": govde,
            "arac_footer": arac_footer(kod),
        }
        html = doldur(sablon, degerler, f"{kod}/{grup}")
        html = kendi_magaza_etiketle(html, rehber_magaza(kod, v))
        hedef = KOK / yol.strip("/") / "index.html"
        hedef.parent.mkdir(parents=True, exist_ok=True)
        hedef.write_text(html, encoding="utf-8")
        yazilan += 1
    return yazilan


# ---------------------------------------------------------------------------------------------------------------------
# GEÇİT SAYFALARI (27 Eki 2026, SEO; kullanıcı: "hepsini yapalım"). Uygulamanın geçit listesinden programatik sayfalar:
#   EN /en/passes/ (dizin) · /en/passes/<eyalet|ülke>/ (liste) · /en/passes/<geçit>/   — ABD + Alpler
#   DE /de/paesse/ · /de/paesse/<land>/ · /de/paesse/<pass>/                              — Alpler
#   TR /gecitler/ (liste) · /gecitler/<geçit>/                                             — Türkiye
# Veri: gecit/gecitler.json (uygulamadan, gecit/veri.mjs), gecit/abd-eyalet.json (gecit/eyalet.py), fotoğraf m/gecit/<id>.webp
# (gecit/foto.py, Commons'tan; atıf sayfada). Metin gecit/metin.<kod>.json. Sayfada YALNIZ veride olan yazar: rakım, ülke/eyalet,
# yol yüzeyi (`toprak`), kapanış ayları (`kapaliAylar`), konum, kaynak ve bunlardan hesaplanan sıra ve komşu geçitler. Uydurma
# açılış tarihi, yol adı, puan YOK. Şablon rehberinki (sablon/rehber.html). App Store `ct=seo-gecit`. Alp geçidinin EN↔DE
# sayfaları hreflang eşi; ABD (yalnız EN) ve Türkiye (yalnız TR) tek dilli.
# ---------------------------------------------------------------------------------------------------------------------
GECIT_DIZIN = KOK / "gecit"
GECIT_KAPSAM = {"en": ("abd", "alp"), "de": ("alp",), "tr": ("tr",), "fr": ("alp",), "it": ("alp",), "es": ("alp",)}
# 4 Ara 2026 (SEO turu): FR /fr/cols/, IT /it/passi/, ES /es/puertos/ — Alp geçitleri, Fransız/İtalyan/İspanyol motorcunun doğal pazarı.
# Alp geçidinin ve Alp ülke listesinin dil eşleri: aşağıdaki sırayla hreflang kümesi (x-default = en). Web tur aracı yalnız TR/EN/DE'de;
# öteki dillerde "tur" bağlantısı İngilizce araca gider ve metin bunu söyler ("en anglais").
GECIT_ALP_DILLERI = ("en", "de", "fr", "it", "es")
# DİZİNE GİRME EŞİĞİ (4 Ara 2026): yalnız koordinat + rakımdan ibaret geçit sayfası (Vikipedi maddesi yok, fotoğraf yok, kapanış ayı yok,
# toprak yol bilgisi yok) `noindex,follow` ve sitemap dışı; sayfa durur, iç bağlantılar çalışır. TR geçitleri il/ilçe bilgisi taşıdığı
# için eşiğe tabi değil. Eşik dilden bağımsız (aynı geçidin bütün dil eşleri ya hep dizinde ya hep dışında; hreflang tutarlı kalır).
GECIT_ETIKET = "seo-gecit"
GECIT_HUB_EN_AZ = 3  # bu sayıdan az geçidi olan eyaletin liste sayfası yok (dizinde "diğer eyaletler")
GECIT_YAKIN = 6
GECIT_YAKIN_KM = 120
GECIT_GUNCELLEME = "2026-12-04"  # 4 Ara 2026: "Yol" satırı (OSM yol numarası/adı) bütün geçit sayfalarına eklendi; FR/IT/ES eşleri
# TR geçit sayfalarının görünür ilk paragrafı ve "Kısaca" tablosu 8 Kas 2026'da gerçekten değişti (il/ilçe, motosikletle geçilir mi cevabı):
# yalnız TR geçit sayfaları bu tarihi taşır; EN/DE geçit sayfaları ve TR liste sayfası metni değişmediği için 27 Eki'de kalır.
GECIT_GUNCELLEME_TR = "2026-12-14"  # 5 Ara: "Merkeze uzaklık" + SSS; 14 Ara soru sorguları turu: ilk cümle il/ilçe + iki yerleşim + yol no + rakım, "nerede?" başlığı, yol/km/KGM SSS
GECIT_YOL_EK_TR = GECIT_DIZIN / "yol-ek.tr.json"  # 14 Ara 2026: yol.json'da numarası olmayan TR geçitleri (Overpass, 60 m); yalnız TR sayfaları
GECIT_SRTM_TR = GECIT_DIZIN / "srtm.tr.json"  # 14 Ara 2026: ikinci rakım kaynağı (NASA SRTM 30 m, OpenTopoData); fark ≥ GECIT_SRTM_FARK ise SSS'de söylenir
GECIT_SRTM_FARK = 80
# İl plaka kodu: il yolu numarası "28-03" ilk iki hanesiyle ilin kodunu taşır (KGM il yolu numaralaması); kod geçidin iliyle uyuşmazsa numara yazılmaz
IL_PLAKA = {"Adana": "01", "Adıyaman": "02", "Afyonkarahisar": "03", "Ağrı": "04", "Amasya": "05", "Ankara": "06", "Antalya": "07", "Artvin": "08",
            "Aydın": "09", "Balıkesir": "10", "Bilecik": "11", "Bingöl": "12", "Bitlis": "13", "Bolu": "14", "Burdur": "15", "Bursa": "16",
            "Çanakkale": "17", "Çankırı": "18", "Çorum": "19", "Denizli": "20", "Diyarbakır": "21", "Edirne": "22", "Elazığ": "23", "Erzincan": "24",
            "Erzurum": "25", "Eskişehir": "26", "Gaziantep": "27", "Giresun": "28", "Gümüşhane": "29", "Hakkâri": "30", "Hakkari": "30", "Hatay": "31",
            "Isparta": "32", "Mersin": "33", "İstanbul": "34", "İzmir": "35", "Kars": "36", "Kastamonu": "37", "Kayseri": "38", "Kırklareli": "39",
            "Kırşehir": "40", "Kocaeli": "41", "Konya": "42", "Kütahya": "43", "Malatya": "44", "Manisa": "45", "Kahramanmaraş": "46", "Mardin": "47",
            "Muğla": "48", "Muş": "49", "Nevşehir": "50", "Niğde": "51", "Ordu": "52", "Rize": "53", "Sakarya": "54", "Samsun": "55", "Siirt": "56",
            "Sinop": "57", "Sivas": "58", "Tekirdağ": "59", "Tokat": "60", "Trabzon": "61", "Tunceli": "62", "Şanlıurfa": "63", "Uşak": "64", "Van": "65",
            "Yozgat": "66", "Zonguldak": "67", "Aksaray": "68", "Bayburt": "69", "Karaman": "70", "Kırıkkale": "71", "Batman": "72", "Şırnak": "73",
            "Bartın": "74", "Ardahan": "75", "Iğdır": "76", "Yalova": "77", "Karabük": "78", "Kilis": "79", "Osmaniye": "80", "Düzce": "81"}
_gecit_tr_ek_onbellek: dict = {}
GECIT_YER_TR = GECIT_DIZIN / "yer.tr.json"  # {id: {il, ilce, alt:[...]}}; üretici: gecit/yer.py (OpenStreetMap Nominatim + düğüm etiketleri)
GECIT_YOL = GECIT_DIZIN / "yol.json"  # {yollar: {id: {ref:[...], ad:[...]}}}; üretici: gecit/yol.py (Overpass: geçit düğümünden geçen highway)
_gecit_yol_onbellek: dict = {}
GECIT_MERKEZ_TR = GECIT_DIZIN / "merkez.tr.json"  # {id: {ilce|il: {ad, yol_km, kus_km, yon}}}; üretici: gecit/merkez.py (OSM yerleşim + OSRM)
_gecit_merkez_onbellek: dict = {}


def gecit_merkez_bilgisi(g: dict) -> dict:
    if not _gecit_merkez_onbellek:
        _gecit_merkez_onbellek["v"] = json.loads(GECIT_MERKEZ_TR.read_text(encoding="utf-8")) if GECIT_MERKEZ_TR.exists() else {}
    return _gecit_merkez_onbellek["v"].get(g["id"], {})


def _gecit_tr_ek(ad: str) -> dict:
    if ad not in _gecit_tr_ek_onbellek:
        yol = GECIT_YOL_EK_TR if ad == "yol" else GECIT_SRTM_TR
        v = json.loads(yol.read_text(encoding="utf-8")) if yol.exists() else {}
        _gecit_tr_ek_onbellek[ad] = v.get("yollar" if ad == "yol" else "srtm", {})
    return _gecit_tr_ek_onbellek[ad]


_YOL_ARASI = re.compile(r"^(?!Eski )([^;\-–—]+?)\s*[-–—]\s*([^;\-–—]+?)\s+(?:[Kk]ara)?[Yy]olu$")


def gecit_yol_tr(g: dict) -> dict:
    """TR geçidinin yolu (14 Ara 2026): {tur: d|o|il, ref, a, b}. Numara OSM'den (yol.json, yoksa yol-ek.tr.json);
    devlet yolu D-xxx, otoyol O-xx, il yolu NN-NN yalnız NN geçidin ilinin plaka koduysa. İki yerleşim OSM yol adından ("Yağlıdere - Alucra yolu")."""
    y = gecit_yol_bilgisi(g)
    if not y.get("ref"):
        y = _gecit_tr_ek("yol").get(g["id"], y)
    sonuc = {}
    for r in y.get("ref", []):
        r = r.strip()
        md = re.fullmatch(r"([DO])\s*-?\s*(\d{2,3})", r)
        mi = re.fullmatch(r"(\d{2})-(\d{2,3})", r)
        if md:
            sonuc = {"tur": md.group(1).lower(), "ref": f"{md.group(1)}-{md.group(2)}"}
            break
        if mi and not sonuc and IL_PLAKA.get(g.get("il", "")) == mi.group(1):
            sonuc = {"tur": "il", "ref": r}
    for a in y.get("ad", []):
        x = _YOL_ARASI.match(a.strip())
        if x and x.group(1).strip() != x.group(2).strip():
            sonuc.update(a=x.group(1).strip(), b=x.group(2).strip())
            break
    return sonuc


def gecit_yol_cumle_tr(g: dict, gm: dict) -> str:
    """'Yağlıdere ile Alucra arasındaki 28-03 numaralı il yolunun üzerinde' ya da ''."""
    y = gecit_yol_tr(g)
    if not y.get("ref"):
        return ""
    arada = gm["yol_arasinda"].format(a=y["a"], b=y["b"]) + " " if y.get("a") else ""
    return arada + gm["yol_" + y["tur"]].format(ref=y["ref"])


def gecit_tr_sss(g: dict, m: dict, p: dict) -> tuple:
    """TR geçidi (4 Ara 2026 sıra turu; 14 Ara soru sorguları turu): Search Console'daki "<geçit> nerede / rakım / kaç km / yol durumu"
    sorgularına soru başlıklı cevap. (merkez satırı ya da "", [(soru, cevap)], [(soru html, cevap html)]). Veri yoksa soru çıkmaz."""
    gm = m["gecit"]
    e = _html.escape
    mk = gecit_merkez_bilgisi(g)
    parca = []
    for tur in ("ilce", "il"):
        x = mk.get(tur)
        if x and x.get("yol_km"):
            parca.append(gm["merkez_parca"].format(ad=x["ad"], km=_sayi(x["yol_km"], m)))
    merkez = " · ".join(parca)
    ad = p["ad"]
    ilce = g.get("ilce") or ""
    if ilce.endswith(" Merkez"):
        yer = gm["sss_yer_merkez"].format(il=g["il"])
    elif ilce:
        yer = gm["sss_yer_ilce"].format(il=g["il"], ilce=ilce)
    else:
        yer = gm["sss_yer_il"].format(il=g["il"])
    nerede = f"{ad}, {yer}"
    yol_c = gecit_yol_cumle_tr(g, gm)
    if yol_c:
        nerede += " " + gm["sss_yol_tr"].format(yol=yol_c)
    if parca:
        nerede += " " + gm["sss_uzaklik"].format(uzaklik=", ".join(parca))
    rakim = f'{gm["sss_rakim_c"].format(ad=ad, rakim_tam=p["rakim_tam"])} {p["siralama"]}'.strip()
    srtm = _gecit_tr_ek("srtm").get(g["id"])
    if srtm is not None and abs(srtm - g["rakimM"]) >= GECIT_SRTM_FARK:
        rakim += " " + gm["sss_srtm"].format(srtm=_sayi(srtm, m))
    sss = [(gm["sss_nerede"].format(ad=ad), nerede), (gm["sss_rakim"].format(ad=ad), rakim)]
    if yol_c:
        sss.append((gm["sss_hangi_yol"].format(ad=ad), gm["sss_hangi_yol_c"].format(ad=ad, yol=yol_c)))
    if parca:
        sss.append((gm["sss_km"].format(ad=ad), gm["sss_km_c"].format(uzaklik=", ".join(parca))))
    sss.append((gm["sss_yuzey"].format(ad=ad), gm["sss_toprak_c" if g.get("toprak") else "sss_asfalt_c"]))
    sss.append((gm["sss_kis"].format(ad=ad), p["kis"] + " " + gm["sss_kgm"]))
    sss_html = [(e(s), e(c)) for s, c in sss[:-1]] + [(e(sss[-1][0]), e(p["kis"]) + " " + gm["sss_kgm_html"])]
    return merkez, sss, sss_html


def gecit_yol_bilgisi(g: dict) -> dict:
    if not _gecit_yol_onbellek:
        _gecit_yol_onbellek["v"] = json.loads(GECIT_YOL.read_text(encoding="utf-8"))["yollar"] if GECIT_YOL.exists() else {}
    return _gecit_yol_onbellek["v"].get(g["id"], {})


def gecit_dizinlenir(g: dict) -> bool:
    if g["bolge"] == "tr":
        return True
    foto = bool(g.get("foto")) and (KOK / "m" / "gecit" / f'{g["id"]}.webp').exists()
    return "wikipedia.org" in g["kaynak"] or foto or bool(g.get("kapaliAylar")) or bool(g.get("toprak"))


def gecit_yol_metni(g: dict, m: dict) -> str:
    """'SS38 · Strada Statale 38 dello Stelvio' — OSM'deki yol numarası/numaraları + en çok bir yol adı; İsviçre'de çıplak sayı = ana yol."""
    y = gecit_yol_bilgisi(g)
    refler = []
    for r in y.get("ref", []):
        if r.isdigit() and "CH" in g["ulkeler"]:
            r = m["gecit"]["ref_ch"].format(n=r)
        refler.append(r)
    parca = [" / ".join(refler)] if refler else []
    ad = next((a for a in y.get("ad", []) if not any(a == r for r in y.get("ref", []))), None)
    if ad:
        parca.append(ad)
    return " · ".join(parca)


# TIKLAMA DENEYİ (27 Ara 2026): çok gösterim alıp tıklanmayan 53 geçit sayfasından 36'sı değişti, 17'si KONTROL olarak ellenmedi.
# Gruplar ve başlıklar gecit/deney-2026-12-27.json + SIRA-TAKIP.md; ölçüm 10 Oca 2027. O güne kadar geçit ŞABLONUNU değiştirme:
# kontrol sayfaları da değişir, deney bozulur. gecit/profil.json: iki yakadan yol (OSRM), yükseklik (SRTM/NED/EU-DEM), U viraj sayımı,
# CHELSA V2.1 1981–2010 aylık ortalama en düşük sıcaklık ("gece", °C). Kar örtüsü günü denendi, alçak geçitlerde inandırıcı çıkmadı, yazılmadı.
GECIT_DENEY_TARIH = "2026-12-27"
# Satır içi: style.css değişince sürüm damgası bütün sayfaları (kontrol grubunu da) değiştirir. Deney bitince style.css'e taşınabilir.
GECIT_DENEY_STIL = """<style>
.gecit-tur-dugme { margin: 1.2rem 0; }
.gecit-yaka table { min-width: 0; }
@media (max-width: 560px) { .gecit-yaka table { font-size: .84rem; } .gecit-yaka th, .gecit-yaka td { padding: .55rem .4rem; } .gecit-yaka caption { padding: .8rem .4rem .2rem; }
  .gecit-yaka thead th { font-size: .66rem; letter-spacing: 0; text-transform: none; hyphens: auto; } }
.rehber-bolum .gecit-aylar { list-style: none; padding: 0; margin: 0 0 1rem; display: grid; grid-template-columns: repeat(auto-fill, minmax(8.2rem, 1fr)); gap: .5rem; }
.gecit-aylar li { margin: 0; padding: .55rem .8rem; display: flex; justify-content: space-between; gap: .5rem; background: var(--yuzey); border: 1px solid var(--cizgi); border-radius: 12px; font-size: .92rem; }
.gecit-aylar .soguk { background: var(--yuksek); }
.gecit-aylar b { white-space: nowrap; }
</style>"""


def gecit_deney(kod: str, g: dict | None) -> dict | None:
    """Sayfa deneyin değişen grubundaysa {baslik, h1, not...}; değilse None (kontrol grubu ve diğer bütün geçitler)."""
    if "_deney" not in globals():
        ham = json.loads((GECIT_DIZIN / "deney-2026-12-27.json").read_text(encoding="utf-8"))
        globals()["_deney"] = {(k[:2], d["id"]): d for k, d in ham.items() if d["grup"] == "degisen"}
        globals()["_profil"] = json.loads((GECIT_DIZIN / "profil.json").read_text(encoding="utf-8"))
    return globals()["_deney"].get((kod, g["id"])) if g and g.get("id") else None


def _ay_araligi(aylar: list, uygun: list, ayrac: str) -> str:
    """[1,2,3,11,12] → "Kasım ile Mart" (yıl sonunu aşan kesintisiz aralık); kesintiliyse virgülle."""
    if len(uygun) == 12:
        return ayrac.join((aylar[0], aylar[11]))
    bas = [a for a in uygun if (a - 1) % 12 not in uygun]
    son = [a for a in uygun if (a + 1) % 12 not in uygun]
    if len(bas) != 1:
        return ", ".join(aylar[a] for a in uygun)
    return aylar[bas[0]] if bas == son else ayrac.join((aylar[bas[0]], aylar[son[0]]))


def gecit_profil(kod: str, g: dict, m: dict, ui: dict, p: dict, ilk: str) -> dict | None:
    """Deney sayfasının ek parçaları: giriş, iki yaka tablosu, ay tablosu, tünel notu, SSS, başlık/H1/açıklama."""
    d = gecit_deney(kod, g)
    if not d:
        return None
    e = _html.escape
    t = m["profil"]
    x = globals()["_profil"][g["id"]]
    abd = g["bolge"] == "abd"
    ad = g["gad"]
    yan = x["yan"]
    ondalik = (lambda n: f"{n:.1f}") if kod == "en" else (lambda n: f"{n:.1f}".replace(".", ","))

    def uzak(km):
        return _sayi(km / 1.609344 if abd else km, m)

    def fark_metni(y):
        if abs(g["rakimM"] - y["ust"]) > 60:  # rakım kaydı ile yükseklik modeli uyuşmuyor: sayı yazılmaz
            return t["bos"]
        f = g["rakimM"] - y["alt"]
        if abs(f) < 20:
            return t["duz"]
        n = round(f * 3.28084 / 50) * 50 if abd else round(f / 10) * 10
        return ("−" if n < 0 else "") + _sayi(abs(n), m) + (" ft" if abd else " m")

    gece = x["gece"]
    aylar = ui["aylar"]
    ay_ic = [a.lower() for a in aylar] if kod == "tr" else aylar  # cümle içinde Türkçe ay adı küçük harfle
    ayrac = {"tr": " ile ", "en": " to ", "de": " bis "}[kod]
    soguk = [i for i, c in enumerate(gece) if c < 0]
    ilik = [i for i, c in enumerate(gece) if c > 5]
    # giriş
    q = {"ad": ad}
    if yan:
        q.update(a=yan[0]["ad"], b=yan[1]["ad"], km1=uzak(yan[0]["km"]), km2=uzak(yan[1]["km"]))
    lead = [ilk, d.get("not_ozet", "")]
    if yan:
        lead.append(t["lead_yol"].format(**q))
    lead.append(t["lead_toprak"] if g.get("toprak") else t["lead_asfalt"])
    if soguk:
        lead.append(t["lead_gece"].format(aylar=_ay_araligi(ay_ic, soguk, ayrac)))
    lead.append(t["lead_son"])
    html = [GECIT_DENEY_STIL]
    if d.get("not"):
        k_ad, k_url = d["not_kaynak"]
        html.append(f'<section id="tunel" class="rehber-bolum"><h2>{e(d["not_h2"])}</h2><p>{e(d["not"])}</p>'
                    f'<p class="kucuk">{e(m["gecit"]["b_kaynak"])}: <a href="{e(k_url, quote=True)}" rel="noopener">{e(k_ad)}</a></p></section>')
    if yan:
        satir = "".join(
            f'<tr><th scope="row">{e(y["ad"])}</th><td>{uzak(y["km"])} {"mi" if abd else "km"}</td><td>{fark_metni(y)}</td>'
            f'<td>{t["egim"].format(n=ondalik(y["dik5"])) if y["dik5"] else t["bos"]}</td><td>{y["kehre"] or t["yok"]}</td></tr>' for y in yan)
        html.append(f'<section id="yol" class="rehber-bolum"><h2>{e(t["yol_h2"])}</h2><div class="rehber-tablo gecit-yaka"><table><caption>{e(t["yol_caption"].format(ad=ad))}</caption>'
                    f'<thead><tr>{"".join(f"""<th scope="col">{e(b)}</th>""" for b in t["yol_baslik"])}</tr></thead><tbody>{satir}</tbody></table></div>'
                    + (f'<p>{e(t["ara"].format(n=uzak(x["serbest_km"]), **q))}</p>' if x.get("serbest_km") else "")
                    + f'<p class="kucuk">{e(t["yol_not"])}</p></section>')

    def derece(c):
        c = c * 9 / 5 + 32 if abd else c
        n = int(round(c))
        return ("−" if n < 0 else "") + str(abs(n)) + (" °F" if abd else " °C")
    kis = [t["kis_p"].format(aylar=_ay_araligi(ay_ic, soguk, ayrac)) if soguk else t["kis_yok"]]
    if ilik:
        kis.append(t["kis_ilik"].format(aylar=_ay_araligi(ay_ic, ilik, "–")))
    html.append(f'<section id="aylar" class="rehber-bolum"><h2>{e(t["kis_h2"])}</h2><p>{e(" ".join(kis))}</p><ul class="gecit-aylar">'
                + "".join(f'<li{" class=" + chr(34) + "soguk" + chr(34) if c < 0 else ""}><span>{e(aylar[i])}</span> <b>{derece(c)}</b></li>' for i, c in enumerate(gece))
                + f'</ul><p class="kucuk">{e(t["kis_not"])}</p></section>')
    # SSS (görünen ile FAQPage aynı)
    sss = []
    if yan:
        dik = max((y["dik5"] for y in yan if y["dik5"]), default=None)
        kehre = sum(y["kehre"] for y in yan)
        q.update(dik=t["sss_dik"].format(n=ondalik(dik)) if dik else "", kehre=t["sss_kehre"].format(n=kehre) if kehre else t["sss_kehre0"],
                 zemin=t["lead_toprak"] if g.get("toprak") else t["lead_asfalt"], toplam=uzak(yan[0]["km"] + yan[1]["km"]))
        if kehre == 1 and "sss_kehre1" in t:
            q["kehre"] = t["sss_kehre1"]
        sss.append((t["sss_yol"].format(**q), t["sss_yol_c"].format(**q)))
    if "sss_kis" in t:
        sss.append((t["sss_kis"], kis[0] + " " + t["sss_kis_kaynak"]))
    # açıklama: 140–160
    q.update(rakim=gecit_rakim(g, kod, m), il=g.get("il", ""))
    if d.get("aciklama"):
        aciklama = d["aciklama"]
    else:
        govdeler = [t["ac_tunel"]] if (kod == "tr" and d.get("not") and "tünel mi" in d["baslik"]) else list(reversed(t["ac"]))
        aday = [b.format(**q) + k for b in govdeler for k in t["ac_kuyruk"]]
        aciklama = next((a for a in aday if 140 <= len(a) <= 160), None) or min(aday, key=lambda a: abs(len(a) - 150))
    return {"lead": " ".join(x for x in lead if x), "html": html, "sss": sss, "baslik": d["baslik"], "h1": d["h1"], "aciklama": aciklama,
            "dugme": t["tur_dugme"]}


def gecit_tarih(kod: str, tur: str, nesne=None) -> str:
    if tur == "gecit" and gecit_deney(kod, nesne):
        return GECIT_DENEY_TARIH
    # 4 Ara 2026: geçit sayfaları (Yol satırı) ve liste sayfaları (yeni dil eşleri, hreflang) aynı gün değişti
    # 7 Ara 2026: ABD geçit sayfaları (ilk cümle, ilçe, kasaba, SSS) ve ABD eyalet listeleri (doğrulanmış rakım)
    if kod == "en" and nesne is not None and (nesne.get("bolge") == "abd" or str(nesne.get("id", "")).startswith("abd-")):
        return GECIT_GUNCELLEME_ABD
    return GECIT_GUNCELLEME_TR if (kod == "tr" and tur == "gecit") else GECIT_GUNCELLEME
# Kalkan geçit sayfalarının adresi → yeni adres (GitHub Pages'te sunucu yönlendirmesi yok: canonical + anında meta yenileme,
# noindex; Google bunu kalıcı yönlendirme sayar). 28 Eki 2026: etiketi kopyalanmış üç ABD düğümü uygulamadan elendi
# (moto-rota f18cf0c9); sahte Newfound Gap gidince gerçeğinin adı da "-tennessee" ekinden kurtuldu.
GECIT_YONLENDIRME = {
    "/en/passes/newfound-gap-tennessee/": "/en/passes/newfound-gap/",
    "/en/passes/newfound-gap-north-carolina/": "/en/passes/newfound-gap/",
    "/en/passes/granite-pass/": "/en/passes/montana/",
    "/en/passes/siskiyou-gap/": "/en/passes/oregon/",
}
_gecit_onbellek: dict = {}


def _ascii_slug(ad: str) -> str:
    import unicodedata
    s = ad.replace("ß", "ss").replace("ı", "i").replace("’", "").replace("'", "")
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")


def gecit_veri() -> dict:
    """{kod: {"metin", "gecitler": [g...], "hub": {hub_id: {...}}}}; g'ye dile özgü ad/slug/hub eklenir."""
    if _gecit_onbellek:
        return _gecit_onbellek
    hepsi = json.loads((GECIT_DIZIN / "gecitler.json").read_text(encoding="utf-8"))["gecitler"]
    eyalet = json.loads((GECIT_DIZIN / "abd-eyalet.json").read_text(encoding="utf-8"))
    for kod, bolgeler in GECIT_KAPSAM.items():
        m = json.loads((GECIT_DIZIN / f"metin.{kod}.json").read_text(encoding="utf-8"))
        liste = []
        for g0 in hepsi:
            if g0["bolge"] not in bolgeler:
                continue
            g = dict(g0)
            g["gad"] = m["eksonim"].get(g["id"], g["ad"])
            if g["gad"] != g["ad"]:
                g["gad_tam"] = f'{g["gad"]} ({g["ad"]})'
            else:
                g["gad_tam"] = g["ad"]
            if g["bolge"] == "abd":
                e = eyalet[g["id"]]
                g["hublar"] = [("abd-" + _ascii_slug(e["ad"]), e["ad"])]
                g["st"] = e["kod"]
                a = gecit_abd_veri().get(g["id"], {})
                if a.get("ft"):  # 7 Ara 2026: Vikipedi/OSM + USGS 3DEP ile doğrulanmış rakım (gecit/abd.py); sıra ve şema da bunu kullanır
                    g["rakimM"], g["ft"] = a["m"], a["ft"]
            elif g["bolge"] == "alp":
                g["hublar"] = [("alp-" + u, m["ulkeler"][u]) for u in g["ulkeler"] if u in m["ulkeler"]]
            else:
                g["hublar"] = [("tr", m["ulkeler"]["TR"])]
            if kod == "tr" and GECIT_YER_TR.exists():
                y = json.loads(GECIT_YER_TR.read_text(encoding="utf-8")).get(g["id"], {})
                g["il"], g["ilce"], g["alt"] = y.get("il"), y.get("ilce"), y.get("alt", [])
            liste.append(g)
        liste.sort(key=lambda g: (-g["rakimM"], g["ad"]))
        # slug: adın ASCII'si; aynı ad iki kez varsa eyalet/ülke eklenir, yine çakışırsa rakım
        say: dict = {}
        for g in liste:
            say[_ascii_slug(g["gad"])] = say.get(_ascii_slug(g["gad"]), 0) + 1
        alinan = set()
        for g in liste:
            s = _ascii_slug(g["gad"])
            if say[s] > 1:
                s = f'{s}-{_ascii_slug(g["hublar"][0][1])}'
                if s in alinan:
                    s = f'{s}-{g["rakimM"]}'
            if s in alinan:
                raise SystemExit(f"HATA: geçit slug'ı çakıştı: {s}")
            alinan.add(s)
            g["slug"] = s
        hub: dict = {}
        for g in liste:
            for hid, had in g["hublar"]:
                hub.setdefault(hid, {"id": hid, "ad": had, "gecitler": []})["gecitler"].append(g)
        for hid, h in hub.items():
            if hid.startswith("abd-"):
                h["slug"] = hid[4:]
                h["sayfa"] = len(h["gecitler"]) >= GECIT_HUB_EN_AZ
            elif hid.startswith("alp-"):
                h["slug"] = m["ulke_slug"][hid[4:]]
                h["sayfa"] = True
                h["ulke"] = hid[4:]
            else:
                h["slug"] = ""
                h["sayfa"] = True
            if h["slug"] in alinan:
                raise SystemExit(f"HATA: liste sayfası adı bir geçitle çakıştı: {h['slug']}")
        _gecit_onbellek[kod] = {"metin": m, "gecitler": liste, "hub": hub}
    return _gecit_onbellek


def gecit_kok(kod: str) -> str:
    m = gecit_veri()[kod]["metin"]
    return f'{"" if kod == VARSAYILAN else "/" + kod}/{m["dizin"]}/'


def gecit_yol(kod: str, g: dict) -> str:
    return f'{gecit_kok(kod)}{g["slug"]}/'


def gecit_hub_yol(kod: str, h: dict) -> str:
    if not h["slug"]:
        return gecit_kok(kod)
    return f'{gecit_kok(kod)}{h["slug"]}/' if h["sayfa"] else gecit_kok(kod)


def gecit_esleri(g: dict) -> dict:
    """Alp geçidinin bütün dillerdeki nesnesi {kod: g} (GECIT_ALP_DILLERI sırasıyla)."""
    if g["bolge"] != "alp":
        return {}
    es = {}
    for k in GECIT_ALP_DILLERI:
        if k in GECIT_KAPSAM:
            x = next((x for x in gecit_veri()[k]["gecitler"] if x["id"] == g["id"]), None)
            if x:
                es[k] = x
    return es


def _sayi(n, m: dict) -> str:
    s = f"{int(round(n)):,}"
    return s.replace(",", m["sayi_bin"])


def gecit_rakim(g: dict, kod: str, m: dict, tam: bool = False) -> str:
    metre = f'{_sayi(g["rakimM"], m)} m'
    if g["bolge"] == "abd":
        ft = f'{_sayi(g.get("ft") or g["rakimM"] * 3.28084, m)} ft'
        return f"{ft} ({metre})" if tam else ft
    if kod == "en" and tam:
        return f'{metre} ({_sayi(g["rakimM"] * 3.28084, m)} ft)'
    return metre


def _mesafe(a: dict, b: dict) -> float:
    import math
    r = 6371.0
    p1, p2 = math.radians(a["lat"]), math.radians(b["lat"])
    dp, dl = p2 - p1, math.radians(b["lon"] - a["lon"])
    h = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * r * math.asin(math.sqrt(h))


def _yon(a: dict, b: dict, yonler: list) -> str:
    import math
    p1, p2 = math.radians(a["lat"]), math.radians(b["lat"])
    dl = math.radians(b["lon"] - a["lon"])
    x = math.sin(dl) * math.cos(p2)
    y = math.cos(p1) * math.sin(p2) - math.sin(p1) * math.cos(p2) * math.cos(dl)
    aci = (math.degrees(math.atan2(x, y)) + 360) % 360
    return yonler[int((aci + 22.5) // 45) % 8]


def _sira(n: int, kod: str) -> str:
    if kod == "en":
        son = "th" if 10 <= n % 100 <= 20 else {1: "st", 2: "nd", 3: "rd"}.get(n % 10, "th")
        return f"{n}{son}"
    if kod == "fr":
        return "1er" if n == 1 else f"{n}e"
    if kod == "it":
        return f"{n}°"
    if kod == "es":
        return f"{n}.º"
    return f"{n}."


def _kaynak_ad(url: str) -> str:
    if "wikipedia.org" in url:
        return "Wikipedia"
    if "wikidata.org" in url:
        return "Wikidata"
    if "openstreetmap.org" in url:
        return "OpenStreetMap"
    return re.sub(r"^https?://(www\.)?", "", url).split("/")[0]


def _aciklama_sec(bas: str, kuyruklar: list, ust: int = 160) -> str:
    """140–160 karakterlik açıklama: gövde + sığan ilk kuyruk (yoksa iki kuyruk); hiçbiri sığmazsa 160'ı aşmayan en uzunu."""
    adaylar = [bas + k for k in kuyruklar] + [bas + k1 + k2 for i, k1 in enumerate(kuyruklar) for k2 in kuyruklar[i + 1:]]
    for a in adaylar:
        if 140 <= len(a) <= ust:
            return a
    sigan = [a for a in adaylar if len(a) <= ust]
    return max(sigan, key=len) if sigan else adaylar[0]


def _baslik_sec(adaylar: list) -> str:
    for a in adaylar:
        if len(a) <= 60:
            return a
    return adaylar[-1][:60]


def gecit_bolge_adi(kod: str, h: dict, m: dict) -> tuple:
    """(ad, 'in …' biçimi). DE'de ülke artikelli: in der Schweiz."""
    if h.get("ulke") and "ulke_in" in m:  # DE "in der Schweiz", FR "en Suisse", IT "in Svizzera", ES "en Suiza"
        return h["ad"], m["ulke_in"][h["ulke"]]
    return h["ad"], h["ad"]


def gecit_magaza(kod: str) -> str:
    return magaza_baglantisi(kod, "").replace(f"ct=site-{kod}&amp;", f"ct={GECIT_ETIKET}&amp;")


def gecit_arac_yol(kod: str) -> str:
    """Web tur aracı o dilde yoksa İngilizcesi (FR/IT/ES geçit sayfaları; metin "en anglais" diyor)."""
    return arac_yol(kod if kod in arac_veri() else "en")


def gecit_arac_baglanti(kod: str, g: dict) -> str:
    from urllib.parse import quote
    return f'{gecit_arac_yol(kod)}?bas={g["lat"]:.5f},{g["lon"]:.5f}&amp;ad={quote(g["gad"])}'


def _gecit_varyant(liste: list, g: dict, kaydir: int = 0) -> str:
    """Çapa metni çeşitliliği: geçit kimliğinden kararlı seçim (1.500 sayfada aynı çapa tekrarlanmasın)."""
    import zlib
    return liste[(zlib.crc32(g["id"].encode()) + kaydir) % len(liste)]


def gecit_ust_tur(kod: str, g: dict, m: dict, p: dict) -> str:
    """Geçit sayfasının üstünde: aracın derin bağlantısı (başlangıç=geçit) + parametresiz kanonik adres (2. varyant)."""
    gm = m["gecit"]
    e = _html.escape
    return (f'<p class="gecit-tur-ust"><a class="gecit-tur-ok" href="{gecit_arac_baglanti(kod, g)}">{e(_gecit_varyant(gm["tur_ust"], g).format(**p))}</a>'
            f' · <a href="{gecit_arac_yol(kod)}">{e(_gecit_varyant(gm["tur_ust_arac"], g, 1))}</a></p>')


# SÜRÜCÜ KARTI (8 Ara 2026): geçit sayfasının giriş paragrafının hemen altında, motorcuya konuşan kart — küçük harita (sitenin kendi
# karo ucu + MapLibre, görünür olunca tembel; m/gecit-harita.js), uygulamanın gerçek geçit ekranı, uygulamada GERÇEKTEN olan dört şey
# (kapalı geçit uyarısı: moto-rota utils/kisGecitUyarisi; yağmur uyarısı: components/RouteWeatherWarning, kapısız; Tur üret kapalı
# geçidi atlar: utils/gecitliTur; geçilen geçit işaretlenir: utils/rozetler) ve tek ana düğme. Düğme App Store'a `ct=seo-gecit-kart`
# ile gider (alttaki bölüm `seo-gecit` kalır: ikisi ayrı ölçülür); Android'de m/z.js `data-play`'e çevirir. Uygulamada evrensel
# bağlantı yok (app.json'da associatedDomains yok), o yüzden mağaza. Canlı hava YOK: uygulamanın kaynağı MET Norway, şartları
# "tarayıcı ve mobil uygulamalar API'ye doğrudan bağlanmamalı" diyor, kendi önbellekli vekilimiz yok. Viraj satırı YOK: depoda ve
# uygulamada geçit yolunun kıvrımlılığına dair veri yok.
GECIT_KART_ETIKET = "seo-gecit-kart"
GECIT_KART_MAGAZA = f"https://apps.apple.com/app/id{UYGULAMA_ID}?pt={SAGLAYICI}&amp;ct={GECIT_KART_ETIKET}&amp;mt=8"
GECIT_PIN_SVG = ('<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2C7.6 2 4 5.5 4 9.9c0 5.4 6.6 11.3 7.3 11.9a1 1 0 0 0 1.4 0C13.4 21.2 20 15.3 20 9.9 '
                 '20 5.5 16.4 2 12 2z" fill="#0E6E73" stroke="#fff" stroke-width="1.6"/><path d="M7.6 13.2 10.4 8.6l1.6 2.4 1.2-1.7 3.2 3.9z" fill="#fff"/></svg>')


def gecit_kart(kod: str, g: dict, m: dict) -> str:
    km = m["gecit"]["kart"]
    e = _html.escape
    ekran = f"/m/gecit-kart-{'tr' if kod == 'tr' else 'en'}.webp"
    madde = "".join(f"<li>{e(x)}</li>" for x in km["maddeler"])
    return (f'<div class="surucu">'
            f'<p class="surucu-etiket">{e(km["etiket"])}</p>'
            f'<div class="surucu-ic">'
            f'<div class="surucu-harita" role="img" aria-label="{e(km["harita"].format(ad=g["gad"]), quote=True)}" '
            f'data-lat="{g["lat"]:.5f}" data-lon="{g["lon"]:.5f}" data-dil="{kod}"><span class="surucu-pin">{GECIT_PIN_SVG}</span></div>'
            f'<ul class="surucu-liste">{madde}</ul>'
            f'<img class="surucu-ekran" src="{ekran}" alt="{e(km["ekran_alt"], quote=True)}" width="240" height="523" loading="lazy" decoding="async">'
            f'<p class="surucu-cta"><a class="btn" href="{GECIT_KART_MAGAZA}" data-play="{play_esi(GECIT_KART_MAGAZA, kod)}">{e(km["dugme"])}</a></p>'
            f'</div></div>')


def gecit_footer(kod: str) -> str:
    if kod not in GECIT_KAPSAM:
        return ""
    return f'<li><a href="{gecit_kok(kod)}">{gecit_veri()[kod]["metin"]["ad"]}</a></li>'


def _gecit_yapi(kod: str, g: dict, m: dict, ui: dict) -> dict:
    """Bir geçidin dile göre metin parçaları."""
    v = gecit_veri()[kod]
    h = v["hub"][g["hublar"][0][0]]
    bolge, bolge_in = gecit_bolge_adi(kod, h, m)
    sira_list = h["gecitler"]
    n = len(sira_list)
    sira = sira_list.index(g) + 1
    gm = m["gecit"]
    ad = g["gad"]
    p = {"ad": ad, "bolge": bolge, "bolge_in": bolge_in, "rakim": gecit_rakim(g, kod, m), "rakim_tam": gecit_rakim(g, kod, m, True)}
    if n > 1:
        p["siralama"] = gm["siralama_ilk" if sira == 1 else "siralama"].format(
            ad=ad, sira=sira if kod == "de" else _sira(sira, kod), n=n, bolge=bolge, bolge_in=bolge_in)
    else:
        p["siralama"] = gm["siralama_tek"].format(ad=ad, bolge=bolge, bolge_in=bolge_in)
    kis = ""
    if g.get("kapaliAylar"):
        a1, a2 = g["kapaliAylar"]
        p["kis_kisa"] = gm["kis_kisa"].format(ay1=m["ay_kisa"][a1 - 1], ay2=m["ay_kisa"][a2 - 1])
        kis = gm["kis_var"].format(ay1=ui["aylar"][a1 - 1], ay2=ui["aylar"][a2 - 1])
    else:
        p["kis_kisa"] = ""
        kis = gm["kis_yok"]
    p["yuzey_kisa"] = gm["yuzey_kisa_toprak"] if g.get("toprak") else ""
    p["kis"] = kis
    # TR (8 Kas 2026): "nerede, rakımı kaç, motosikletle geçilir mi" sorgularının cevabı ilk paragrafta; il/ilçe gecit/yer.tr.json'dan
    if g.get("il") and "lead_il" in gm:
        p["il"] = g["il"]
        p["yer_cumle"] = gm["yer_ilce" if g.get("ilce") else "yer_il"].format(il=g["il"], ilce=g.get("ilce") or "")
        yuzey_c = gm["gecilir_toprak" if g.get("toprak") else "gecilir_asfalt"]
        if g.get("kapaliAylar"):
            a1, a2 = g["kapaliAylar"]
            kapanis_c = gm["gecilir_kapali"].format(ay1=ui["aylar"][a1 - 1], ay2=ui["aylar"][a2 - 1])
        else:
            kapanis_c = gm["gecilir_acik"]
        p["gecilir"] = yuzey_c + kapanis_c
        p["yuzey_kisa_il"] = gm["yuzey_il_toprak"] if g.get("toprak") else gm["yuzey_il_asfalt"]
        # 14 Ara 2026 (TR soru sorguları): ilk cümle ve açıklama "nerede?" sorusunu yer + yol + rakımla cevaplar
        if kod == "tr" and "yer_yol_ilce" in gm:
            ilce = g.get("ilce") or ""
            tur = "merkez" if ilce.endswith(" Merkez") else ("ilce" if ilce else "il")
            yol_c = gecit_yol_cumle_tr(g, gm)
            p["yer_yol"] = gm["yer_yol_" + tur].format(il=g["il"], ilce=ilce) + (f" {yol_c}," if yol_c else "")
            p["yer_kisa"] = gm["yer_kisa_" + tur].format(il=g["il"], ilce=ilce)
            y = gecit_yol_tr(g)
            p["yol_kisa"] = gm["yol_kisa_" + y["tur"]].format(ref=y["ref"]) if y.get("ref") else ""
            mk = gecit_merkez_bilgisi(g)
            x = next((mk[t] for t in ("ilce", "il") if mk.get(t, {}).get("yol_km")), None)
            p["merkez_kisa"] = gm["merkez_kisa"].format(ad=x["ad"], km=_sayi(x["yol_km"], m)) if x else ""
    return p


# Geçit kimliği → o geçide ayrılmış rehber yazısının grubu (5 Ara 2026, SIRA-TAKIP: "stilfser joch motorrad" tek hedef = rehber yazısı).
# Yazı o dilde varsa geçit sayfası başlık/H1'de `baslik_rehber`/`h1_rehber` kullanır ve lead altında yazıya öbekli bağlantı verir.
GECIT_REHBER = {"stelvio": "stelvio"}


def gecit_rehber_baglantisi(kod: str, g: dict, gm: dict) -> str:
    grup = GECIT_REHBER.get(g["id"])
    if not grup or "rehber_bag" not in gm:
        return ""
    _, makale = rehber_veri()
    if kod not in makale.get(grup, {}):
        return ""
    y = makale[grup][kod]
    return f'<p class="gecit-tur-ust">{gm["rehber_bag"]} <a href="{rehber_yol(kod, grup)}">{_html.escape(duz(y["h1"]))}</a></p>'


# ---------------------------------------------------------------------------------------------------------------------
# ABD geçitleri (7 Ara 2026 sıra turu). Search Console (8 Kas–5 Ara, ABD): "<pass>", "<pass> elevation", "where is <pass>",
# "<pass> motorcycle route"; sayfalar 8–15. sırada, tık yok. Üstteki Vikipedi/peakbagger sayfaları ilk cümlede rakım + karayolu +
# ilçe veriyor; bizde ilçe, kasaba, karayolunun düzgün adı ve soru başlıkları yoktu. Bütün ABD geçitlerine (EN) şablon düzeyinde:
# ilk cümle doğrudan cevap (fit önce, metre parantezde), ilçe ve en yakın iki kasaba (mil), "Elevation/Where/Winter/Paved" SSS
# (+ FAQPage), başlık "<Pass> (<State>): Elevation, Location & Road". Veri: gecit/abd.json (gecit/abd.py), elle doğrulanan ekler
# gecit/abd-ek.json (yazım varyantı, motosiklet paragrafı + kaynak, eyalet yol durumu sayfası). Verisi olmayan cümle/soru çıkmaz.
# ---------------------------------------------------------------------------------------------------------------------
GECIT_GUNCELLEME_ABD = "2026-12-08"
GECIT_ABD = GECIT_DIZIN / "abd.json"
GECIT_ABD_EK = GECIT_DIZIN / "abd-ek.json"
_gecit_abd_onbellek: dict = {}
ABD_EYALET_ONEK = {"CO": "SH", "ID": "SH", "WA": "SR", "CA": "SR", "UT": "SR", "AZ": "SR", "NV": "SR"}
ABD_EYALET_AD = {"AZ": "Arizona", "CA": "California", "CO": "Colorado", "GA": "Georgia", "ID": "Idaho", "KY": "Kentucky", "ME": "Maine",
                 "MT": "Montana", "NC": "North Carolina", "NE": "Nebraska", "NH": "New Hampshire", "NM": "New Mexico", "NV": "Nevada",
                 "NY": "New York", "OR": "Oregon", "SD": "South Dakota", "TN": "Tennessee", "TX": "Texas", "UT": "Utah", "VA": "Virginia",
                 "VT": "Vermont", "WA": "Washington", "WY": "Wyoming", "OK": "Oklahoma", "KS": "Kansas", "ND": "North Dakota",
                 "MN": "Minnesota", "WV": "West Virginia", "PA": "Pennsylvania", "MA": "Massachusetts", "SC": "South Carolina", "AL": "Alabama",
                 "AR": "Arkansas", "MO": "Missouri", "OH": "Ohio", "MD": "Maryland", "NJ": "New Jersey", "CT": "Connecticut"}
ABD_KASABA_MIL = 50  # daha uzak kasaba "en yakın kasaba" diye yazılmaz (Sherman Pass → Porterville 83 mi gibi)
ABD_KASABA_SAPMA_M = 500  # geçit noktası yola bundan uzaksa (OSRM oturtma) kasaba mesafesi yazılmaz


def gecit_abd_veri() -> dict:
    if not _gecit_abd_onbellek:
        _gecit_abd_onbellek["v"] = json.loads(GECIT_ABD.read_text(encoding="utf-8")) if GECIT_ABD.exists() else {}
        _gecit_abd_onbellek["ek"] = json.loads(GECIT_ABD_EK.read_text(encoding="utf-8")) if GECIT_ABD_EK.exists() else {"dot": {}, "gecit": {}}
    return _gecit_abd_onbellek["v"]


def gecit_abd_ek() -> dict:
    gecit_abd_veri()
    return _gecit_abd_onbellek["ek"]


def abd_ref(ref: str, st: str) -> str:
    """OSM ref → ABD yazımı: 'I 90' → I-90, 'US 395' → US-395, 'CO 12' → SH-12, 'CR 381' → County Road 381, 'FR 33' → Forest Road 33."""
    x = re.fullmatch(r"(I|US|[A-Z]{2}|SR|SH|CR|FR|NFR|FH)\s*-?\s*([0-9A-Z]+)", ref.strip())
    if not x:
        return ref
    on, n = x.groups()
    if on in ("I", "US"):
        return f"{on}-{n}"
    if on == "CR":
        return f"County Road {n}"
    if on in ("FR", "NFR"):
        return f"Forest Road {n}"
    if on == "FH":
        return f"Forest Highway {n}"
    if on in ("SR", "SH"):
        return f"{on}-{n}"
    if on == st or on in ABD_EYALET_AD:
        return f"{ABD_EYALET_ONEK.get(on, on)}-{n}"
    return ref


def abd_wiki_ref(metin: str, st: str) -> list:
    """Vikipedi bilgi kutusu 'traversed' alanından numara (OSM'de yol yoksa): Interstate 15 → I-15, U.S. Route 395 → US-395."""
    cikti = []
    for x in re.finditer(r"(Interstate|I-|U\.?S\.?\s*(?:Route|Highway)|US|State (?:Route|Highway)|SR|SH)\s*-?\s*(\d+)", metin):
        on, n = x.groups()
        if on.startswith("Interstate") or on == "I-":
            r = f"I-{n}"
        elif on.startswith("U"):
            r = f"US-{n}"
        else:
            r = f"{ABD_EYALET_ONEK.get(st, 'SR')}-{n}"
        if r not in cikti:
            cikti.append(r)
    return cikti[:2]


def abd_yol(g: dict) -> tuple:
    """(cümle içi yol, ['I-90', 'US-191']) — OSM ref'leri; yoksa Vikipedi 'traversed'. Yalnız CR/FR varsa yolun adıyla birlikte."""
    st = g["st"]
    y = gecit_yol_bilgisi(g)
    refler = [abd_ref(r, st) for r in y.get("ref", [])]
    if not refler:
        refler = abd_wiki_ref(gecit_abd_veri().get(g["id"], {}).get("wiki_traversed", ""), st)
    refler = list(dict.fromkeys(refler))[:2]
    ad = next((a for a in y.get("ad", []) if re.search(r"(Road|Highway|Byway|Drive|Trail)$", a) and not re.match(r"(State |US |U\.S\. )?(Highway|Route) \d", a)), None)
    if refler and all(r.startswith(("County Road", "Forest Road", "Forest Highway")) for r in refler) and ad:
        return f"{ad} ({' / '.join(refler)})", refler
    if refler:
        return " and ".join(refler), refler
    return (ad or ""), refler


def _mil(n: int, am: dict) -> str:
    if n < 1:
        return am["mil_alti"]
    return am["mil_bir"] if n == 1 else am["mil"].format(n=n)


def abd_kasaba_adi(k: dict, st: str) -> str:
    return k["ad"] if (k.get("st") == st or not k.get("st")) else f'{k["ad"]}, {ABD_EYALET_AD.get(k["st"], k["st"])}'


def gecit_abd_parca(g: dict, m: dict, ui: dict, p: dict) -> dict | None:
    """ABD geçidi (EN): ilk cümle, mesafe cümlesi, başlık, H1, açıklama, satırlar, SSS. Doğrulanmış rakımı yoksa None (eski şablon)."""
    a = gecit_abd_veri().get(g["id"])
    if not a or not a.get("ft") or "abd" not in m:
        return None
    am, e = m["abd"], _html.escape
    ek = gecit_abd_ek()
    gek = ek["gecit"].get(g["id"], {})
    st = g["st"]
    eyalet = ABD_EYALET_AD.get(st, p["bolge"])
    ad = g["gad"]
    ft, mt = _sayi(a["ft"], m), _sayi(a["m"], m)
    yol_c, refler = abd_yol(g)
    if gek.get("yol"):  # elle doğrulanmış yol (OSM düğümü yola bağlı değil ya da numara karışık): ["cümle", ["I-15"]]
        yol_c, refler = gek["yol"][0], gek["yol"][1]
    ilce = a.get("ilce")
    yer = gek.get("yer") or (am["yer"].format(ilce=ilce, eyalet=eyalet) if ilce else f"in {eyalet}")
    kasaba = [k for k in a.get("kasaba", []) if k.get("st") in ABD_EYALET_AD and k["mi"] <= ABD_KASABA_MIL] \
        if (a.get("yol_sapma_m") or 0) <= ABD_KASABA_SAPMA_M else []
    arada = a.get("arada") and len(kasaba) == 2
    kad = [abd_kasaba_adi(k, st) for k in kasaba]
    varyant = am["varyant"].format(v=gek["varyant"]) if gek.get("varyant") else ""
    yol_p = am["yol"].format(yol=yol_c) if yol_c else ""

    def ilk_cumle(yol_var=True, arada_var=True):
        return am["ilk"].format(ad=ad, varyant=varyant, yer=yer, ft=ft, m=mt, yol=yol_p if yol_var else "",
                                arada=am["arada"].format(a=kad[0], b=kad[1]) if (arada and arada_var) else "")
    ilk = ilk_cumle()
    mesafe = ""
    if len(kasaba) == 2:
        mesafe = am["mesafe_arada" if arada else "mesafe_iki"].format(a=kad[0], b=kad[1], mi1=_mil(kasaba[0]["mi"], am), mi2=_mil(kasaba[1]["mi"], am))
    elif len(kasaba) == 1:
        mesafe = am["mesafe_bir"].format(a=kad[0], mi1=_mil(kasaba[0]["mi"], am))
    lead = " ".join(x for x in (ilk, mesafe, p["siralama"], am["lead_son"]) if x)
    q = {"ad": ad, "eyalet": eyalet, "st": st, "ilce": ilce or eyalet}
    ayni = sum(1 for x in gecit_veri()["en"]["gecitler"] if x["bolge"] == "abd" and x["gad"] == ad and x.get("st") == st)
    baslik = _baslik_sec(gek.get("baslik") or [b.format(**q) for b in (am["baslik_ilce"] if ayni > 1 else am["baslik"])])
    h1 = gek.get("h1") or am["h1"].format(**q)
    baslar = [ilk_cumle(), ilk_cumle(arada_var=False), ilk_cumle(False, False),
              am["ilk_kisa"].format(ad=ad, eyalet=eyalet, ft=ft, m=mt)]
    aday = [_aciklama_sec(b, am["aciklama_kuyruk"]) for b in baslar]
    aciklama = next((x for x in aday if 140 <= len(x) <= 160), None) or max((x for x in aday if len(x) <= 160), key=len, default=aday[-1])
    # Kısaca satırları
    satirlar = [(am["b_ilce"], e(gek.get("yer_satir") or (f"{ilce}, {eyalet}" if ilce else eyalet)))]
    if kasaba:
        satirlar.append((am["b_kasaba"], e(" · ".join(am["kasaba_satir"].format(a=kad[i], mi=_mil(k["mi"], am)) for i, k in enumerate(kasaba)))))
    # SSS (görünür metin ile FAQPage aynı; bağlantı yalnız görünürde, metni aynı)
    sss = []
    fark = abs(a["ft"] - a["dem_ft"]) if a.get("dem_ft") is not None else None
    kaynak = ""
    if a.get("kontrol") and fark is not None:
        kaynak = am["c_rakim_kontrol"].format(kaynak=am["kaynak_ad"][a["rakim_kaynak"]], dem=_sayi(a["dem_ft"], m))
    elif fark is not None:
        kaynak = am["c_rakim_wiki" if a["rakim_kaynak"] == "wikipedia" else "c_rakim_osm"].format(fark=max(1, round(fark)))
        if a.get("diger"):
            kaynak += " " + am["c_rakim_diger"].format(kaynak=am["kaynak_ad"][a["diger"]["kaynak"]], ft=_sayi(a["diger"]["ft"], m))
    sss.append((am["s_rakim"].format(ad=ad), " ".join(x for x in (am["c_rakim"].format(ad=ad, ft=ft, m=mt, siralama=p["siralama"]).strip(), kaynak) if x), None))
    yon_uzun = am["yon_uzun"]
    nerede = am["c_nerede"].format(ad=ad, yer=yer, yol=("," + yol_p) if yol_p else "")
    if kasaba:
        ogeler = [am["c_nerede_oge"].format(mi=_mil(k["mi"], am), yon=yon_uzun[int((((k["yon"] + 180) % 360) + 22.5) // 45) % 8], a=kad[i])
                  for i, k in enumerate(kasaba)]
        nerede += am["c_nerede_kasaba"].format(liste=" and ".join(ogeler))
    nerede += am["c_nerede_konum"].format(lat=f'{g["lat"]:.4f}', lon=f'{g["lon"]:.4f}')
    sss.append((am["s_nerede"].format(ad=ad), nerede, None))
    dot = gek.get("dot") or ek["dot"].get(st)
    if dot:
        bag = f'<a href="{e(dot[1], quote=True)}" rel="noopener">{e(dot[0])}</a>'
        kis = None
        if g.get("kapaliAylar"):
            a1, a2 = g["kapaliAylar"]
            kis = am["c_kis_kapali"].format(ad=ad, ay1=ui["aylar"][a1 - 1], ay2=ui["aylar"][a2 - 1], dot="{dot}")
        elif refler and refler[0].startswith("I-"):
            kis = am["c_kis_interstate"].format(yol=refler[0], dot="{dot}")
        if kis:
            sss.append((am["s_kis"].format(ad=ad), kis.replace("{dot}", dot[0]), e(kis).replace("{dot}", bag)))
    kap = am["c_toprak" if g.get("toprak") else "c_asfalt"].format(ad=ad, yol=(refler[0] if refler else yol_c) or am["yol_yok"])
    if gek.get("kaplama_ek"):
        kap += " " + gek["kaplama_ek"]
    sss.append((am["s_kaplama"].format(ad=ad), kap, None))
    if gek.get("moto_c"):
        sss.append((am["s_moto"].format(ad=ad), gek["moto_c"], None))
    surus = ""
    if gek.get("surus"):
        kay = " · ".join(f'<a href="{e(u, quote=True)}" rel="noopener">{e(t)}</a>' for t, u in gek.get("kaynak", []))
        surus = (f'<section id="motosiklet" class="rehber-bolum"><h2>{e(am["surus_h2"].format(ad=ad))}</h2>'
                 + "".join(f"<p>{e(x)}</p>" for x in gek["surus"])
                 + (f'<p class="kucuk">{am["kaynak_h"]} {kay}</p>' if kay else "") + "</section>")
    return {"lead": lead, "baslik": baslik, "h1": h1, "aciklama": aciklama, "satirlar": satirlar, "sss": sss, "surus": surus,
            "eyebrow": am["eyebrow"].format(yer_kisa=f"{ilce}, {eyalet}" if ilce else eyalet), "yol": yol_c}


def gecit_govde(kod: str, g: dict, m: dict, ui: dict, metin: dict) -> tuple:
    """(gövde html, başlık, açıklama, h1)."""
    v = gecit_veri()[kod]
    gm = m["gecit"]
    p = _gecit_yapi(kod, g, m, ui)
    h0 = v["hub"][g["hublar"][0][0]]
    ad = g["gad"]
    il_var = "gecilir" in p
    baslik = _baslik_sec([b.format(**p) for b in gm["baslik_il" if il_var else "baslik"]])
    rehber_bag = gecit_rehber_baglantisi(kod, g, gm)
    if rehber_bag and "baslik_rehber" in gm:  # 5 Ara 2026: ayrıntılı rehberi olan geçitte "<geçit> mit dem Motorrad" öbeği rehberde kalır
        baslik = _baslik_sec([b.format(**p) for b in gm["baslik_rehber"]])
    if il_var and "yer_kisa" in p:  # 14 Ara 2026: uzunsa önce merkez, sonra yol numarası düşer; yer ve rakım hep kalır
        for q in (p, {**p, "merkez_kisa": ""}, {**p, "merkez_kisa": "", "yol_kisa": ""},
                  {**p, "merkez_kisa": "", "yol_kisa": "", "yer_kisa": p["il"] + " ilinde"}):
            aciklama = _aciklama_sec(gm["aciklama_bas_il"].format(**q), gm["aciklama_kuyruk_il"], 160)
            if len(aciklama) <= 160:
                break
    elif il_var:
        aciklama = _aciklama_sec(gm["aciklama_bas_il"].format(**p), gm["aciklama_kuyruk_il"], 155)
    else:
        aciklama = _aciklama_sec(gm["aciklama_bas"].format(**p), gm["aciklama_kuyruk"])
    h1 = (gm["h1_rehber"] if rehber_bag and "h1_rehber" in gm else gm["h1"]).format(**p)
    ab = gecit_abd_parca(g, m, ui, p) if (kod == "en" and g["bolge"] == "abd") else None
    if ab:
        baslik, aciklama, h1 = ab["baslik"], ab["aciklama"], ab["h1"]
    lead = ab["lead"] if ab else gm["lead_il" if il_var else "lead"].format(**p)
    dn = gecit_profil(kod, g, m, ui, p, re.split(r" Motosikletle geçilir mi| By road | The nearest town| Nach Höhe| It is the ", lead)[0])
    if dn:  # 27 Ara 2026 tıklama deneyi: yalnız gecit/deney-2026-12-27.json'daki değişen sayfalar
        baslik, aciklama, h1, lead = dn["baslik"], dn["aciklama"], dn["h1"], dn["lead"]
    e = _html.escape
    # sayfa yolu
    ek = [f'<a href="{sayfa_yolu(kod, "index.html")}">{metin["nav_anasayfa"]}</a>']
    if kod != "tr":
        ek.append(f'<a href="{gecit_kok(kod)}">{m["ad"]}</a>')
    if h0["sayfa"] and h0["slug"]:
        ek.append(f'<a href="{gecit_hub_yol(kod, h0)}">{e(p["bolge"])}</a>')
    elif kod == "tr":
        ek.append(f'<a href="{gecit_kok(kod)}">{m["ad"]}</a>')
    ek.append(f'<span aria-current="page">{e(ad)}</span>')
    ekmek = f'<nav class="rehber-ekmek" aria-label="{ui["ekmek"]}">' + ' <span aria-hidden="true">›</span> '.join(ek) + "</nav>"
    parca = ['<section class="section rehber-ust gecit-ust"><div class="wrap">', ekmek,
             f'<span class="eyebrow">{e(ab["eyebrow"] if ab else gm["eyebrow"].format(**p))}</span>', f"<h1>{e(h1)}</h1>",
             f'<p class="section-lead">{e(lead).replace("  ", " ")}</p>',
             *([f'<p class="gecit-tur-dugme"><a class="btn btn-primary" href="{gecit_arac_baglanti(kod, g)}">{e(dn["dugme"])}</a></p>'] if dn else []),
             gecit_kart(kod, g, m), gecit_ust_tur(kod, g, m, p), *([rehber_bag] if rehber_bag else []), "</div></section>",
             '<section class="section section-2 rehber-govde"><div class="wrap"><div class="rehber-kolon">']
    # fotoğraf
    foto = KOK / "m" / "gecit" / f'{g["id"]}.webp'
    if g.get("foto") and foto.exists():
        f0 = g["foto"][0]
        w, hh = webp_boyut(foto)
        commons = "https://commons.wikimedia.org/wiki/File:" + _html.escape(f0["ad"].replace(" ", "_"), quote=True)
        yazar = re.sub(r"\s+", " ", f0["yazar"]).strip()
        # uygulamanın listesinde yazar 60 harfte kesik ya da "No machine-readable author" olabilir: o zaman adı dosya sayfasında
        if not yazar or len(yazar) >= 60 or yazar.lower().startswith("no machine-readable"):
            atif = gm["foto_atif_genel"].format(lisans=e(f0["lisans"]))
        else:
            atif = gm["foto_atif"].format(yazar=e(yazar), lisans=e(f0["lisans"]))
        parca.append(f'<figure class="gecit-foto"><img src="/m/gecit/{g["id"]}.webp" alt="{e(gm["foto_alt"].format(**p), quote=True)}" '
                     f'width="{w}" height="{hh}" fetchpriority="high"><figcaption><a href="{commons}" rel="noopener">{atif}</a></figcaption></figure>')
    if dn:
        parca += dn["html"]
    # kısaca
    yer = ", ".join(e(x[1]) for x in g["hublar"]) if g["bolge"] != "abd" else e(f'{p["bolge"]}, {m["ulkeler"]["US"]}')
    yuzey = m["toprak"] if g.get("toprak") else m["asfalt"]
    osm = f'https://www.openstreetmap.org/node/{g["osm"]}'
    kaynaklar = [f'<a href="{e(g["kaynak"], quote=True)}" rel="noopener">{_kaynak_ad(g["kaynak"])}</a>']
    if "openstreetmap.org" not in g["kaynak"]:
        kaynaklar.append(f'<a href="{osm}" rel="noopener">OpenStreetMap</a>')
    satirlar = [(gm["b_rakim"], e(p["rakim_tam"])), (gm["b_yer"], yer)]
    if ab:
        satirlar = [(gm["b_rakim"], e(p["rakim_tam"]))] + ab["satirlar"]
    if il_var:
        satirlar.append((gm["b_il"], e(f'{g["il"]} / {g["ilce"]}' if g.get("ilce") else g["il"])))
    if g.get("alt"):
        satirlar.append((gm["b_alt"], e(", ".join(g["alt"]))))
    sss = []
    sss_html = None
    if kod == "tr" and il_var and "sss_nerede" in gm:
        merkez, sss, sss_html = gecit_tr_sss(g, m, p)
        if merkez:
            satirlar.append((gm["b_merkez"], e(merkez)))
    if ab:
        sss = [(s, c) for s, c, _ in ab["sss"]]
        sss_html = [(e(s), h or e(c)) for s, c, h in ab["sss"]]
    if dn and dn["sss"]:
        sss_html = (sss_html or [(e(s), e(c)) for s, c in sss]) + [(e(s), e(c)) for s, c in dn["sss"]]
        sss = sss + dn["sss"]
    p["sss"] = sss
    yol_m = ab["yol"] if (ab and ab["yol"]) else gecit_yol_metni(g, m)
    if not yol_m and kod == "tr" and il_var:  # 14 Ara 2026: yol.json'da numarası olmayan TR geçidi → yol-ek.tr.json
        yk = gecit_yol_tr(g)
        yol_m = " · ".join(x for x in (yk.get("ref"), _gecit_tr_ek("yol").get(g["id"], {}).get("ad", [""])[0] if yk.get("a") else "") if x)
    if yol_m:
        satirlar.append((gm["b_yol"], e(yol_m)))
    satirlar += [(gm["b_yuzey"], yuzey), (gm["b_kis"], e(p["kis"])),
                (gm["b_konum"], f'<a href="{osm}" rel="noopener">{g["lat"]:.4f}, {g["lon"]:.4f}</a>'),
                (gm["b_kaynak"], " · ".join(kaynaklar))]
    parca.append(f'<section id="kisaca" class="rehber-bolum"><h2>{gm["bilgi_h2"]}</h2><dl class="gecit-bilgi">'
                 + "".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in satirlar)
                 + f'</dl><p class="kucuk">{m["abd"]["not"] if ab else gm["rakim_not"]}{(" " + gm["il_not"]) if il_var else ""}'
                 + (f' {gm["merkez_not"]}' if sss and gecit_merkez_bilgisi(g) else "") + '</p></section>')
    if sss:
        parca.append(f'<section id="sss" class="rehber-bolum"><h2>{e((m["abd"]["sss_h2"] if ab else gm.get("sss_h2") or m["profil"]["sss_h2"]).format(**p))}</h2>'
                     + '<ul class="gecit-sss">' + "".join(f"<li><h3>{s}</h3><p>{c}</p></li>" for s, c in (sss_html or [(e(s), e(c)) for s, c in sss])) + "</ul></section>")
    if ab and ab["surus"]:
        parca.append(ab["surus"])
    # tur
    parca.append(f'<section id="tur" class="rehber-bolum gecit-tur"><h2>{e(gm["tur_h2"].format(**p))}</h2><p>{e(gm["tur_p"].format(**p))}</p>'
                 f'<p><a class="btn btn-primary" href="{gecit_arac_baglanti(kod, g)}">{e(gm["tur_dugme"].format(**p))}</a></p></section>')
    # yakındaki geçitler
    yakin = sorted(((_mesafe(g, x), x) for x in v["gecitler"] if x is not g), key=lambda t: t[0])
    yakin = [(d, x) for d, x in yakin if d <= GECIT_YAKIN_KM][:GECIT_YAKIN]
    if yakin:
        mil = g["bolge"] == "abd"
        ogeler = []
        for d, x in yakin:
            mesafe = f'{_sayi(d / 1.609344, m)} mi' if mil else f'{_sayi(d, m)} km'
            if d < 1:
                mesafe = "< 1 mi" if mil else "< 1 km"
            satir = gm["yakin_satir"].format(mesafe=mesafe, yon=_yon(g, x, m["yonler"]), rakim=gecit_rakim(x, kod, m))
            ogeler.append(f'<li><a href="{gecit_yol(kod, x)}">{e(x["gad"])}</a> <span class="gecit-yakin-bilgi">{e(satir)}</span></li>')
        parca.append(f'<section id="yakin" class="rehber-bolum"><h2>{e(gm["yakin_h2"].format(**p))}</h2><ul class="gecit-yakin">'
                     + "".join(ogeler) + "</ul></section>")
    # uygulama
    # 8 Ara 2026: kapalı geçit / Tur üret / işaretleme paragrafı (uyg_p2) sürücü kartına taşındı; burada yalnız kısa tekrar + mağaza (ct=seo-gecit)
    parca.append(f'<section class="rehber-urun gecit-uyg" aria-labelledby="urun-h2"><div><h2 id="urun-h2">{e(gm["uyg_h2"].format(**p))}</h2>'
                 f'<p>{e(gm["uyg_p1"].format(**p))}</p>'
                 f'<p class="magaza-dugmeleri">{magaza_dugmeleri(gecit_magaza(kod), kod, metin, "btn btn-light")}</p></div></section>')
    # alt bağlantılar + veri notu
    alt = []
    if h0["sayfa"] and h0["slug"]:
        alt.append(f'<a href="{gecit_hub_yol(kod, h0)}">{e(gm["hub_baglanti"].format(bolge=p["bolge"], bolge_in=p["bolge_in"]))}</a>')
    alt.append(f'<a href="{gecit_kok(kod)}">{gm["index_baglanti"]}</a>')
    parca.append(f'<section class="rehber-bolum"><p><a href="{gecit_arac_baglanti(kod, g)}">{e(gm["tur_alt"].format(**p))}</a></p>'
                 f'<p>{" · ".join(dict.fromkeys(alt))}</p><p class="kucuk">{gm["veri_not"]}</p></section>')
    parca.append("</div></div></section>")
    parca.append('<script defer src="/m/gecit-harita.js"></script>')  # sürücü kartının haritası (görünür olunca)
    return "\n".join(parca), baslik, aciklama, h1, p


def gecit_tablo(kod: str, gecitler: list, m: dict, ui: dict) -> str:
    t = m["tablo"]
    e = _html.escape
    kis_var = any(g.get("kapaliAylar") for g in gecitler)
    bas = f'<th scope="col">{t["gecit"]}</th><th scope="col">{t["rakim"]}</th><th scope="col">{t["yuzey"]}</th>'
    if kis_var:
        bas += f'<th scope="col">{t["kis"]}</th>'
    satir = []
    for g in gecitler:
        s = (f'<tr><th scope="row"><a href="{gecit_yol(kod, g)}">{e(g["gad"])}</a></th><td>{e(gecit_rakim(g, kod, m))}</td>'
             f'<td>{m["toprak_kisa"] if g.get("toprak") else m["asfalt"]}</td>')
        if kis_var:
            if g.get("kapaliAylar"):
                a1, a2 = g["kapaliAylar"]
                s += f'<td>{m["ay_kisa"][a1 - 1]}–{m["ay_kisa"][a2 - 1]}</td>'
            else:
                s += f'<td>{m["bilinmiyor"]}</td>'
        satir.append(s + "</tr>")
    return (f'<div class="rehber-tablo gecit-tablo" role="region" aria-label="{e(ui["tablo_etiket"], quote=True)}" tabindex="0"><table>'
            f"<thead><tr>{bas}</tr></thead><tbody>{''.join(satir)}</tbody></table></div>")


def gecit_hub_govde(kod: str, h: dict, m: dict, ui: dict, metin: dict) -> tuple:
    e = _html.escape
    gecitler = h["gecitler"]
    bolge, bolge_in = gecit_bolge_adi(kod, h, m)
    anahtar = "hub_abd" if h["id"].startswith("abd-") else ("hub_alp" if h["id"].startswith("alp-") else "hub_tr")
    hm = m[anahtar]
    ilk = gecitler[0]
    p = {"n": len(gecitler), "bolge": bolge, "bolge_in": bolge_in, "ilk": ilk["gad"], "rakim": gecit_rakim(ilk, kod, m)}
    t = sum(1 for g in gecitler if g.get("toprak"))
    k = sum(1 for g in gecitler if g.get("kapaliAylar"))
    toprak_cumle = m["toprak_cumle"].format(t=t) if t else m["toprak_yok"]
    kis_cumle = m["kis_cumle"].format(k=k) if (k and m["kis_cumle"]) else ""
    lead = m["hub_lead"].format(**p, toprak_cumle=toprak_cumle, kis_cumle=kis_cumle)
    baslik = _baslik_sec([hm["baslik"].format(**p)])
    adaylar = [a.format(**p) for a in hm["aciklama"]]
    aciklama = next((a for a in adaylar if 140 <= len(a) <= 160), min(adaylar, key=lambda a: abs(len(a) - 150)))
    h1 = hm["h1"].format(**p)
    ek = [f'<a href="{sayfa_yolu(kod, "index.html")}">{metin["nav_anasayfa"]}</a>']
    if h["slug"]:
        ek.append(f'<a href="{gecit_kok(kod)}">{m["ad"]}</a>')
    ek.append(f'<span aria-current="page">{e(bolge)}</span>' if h["slug"] else f'<span aria-current="page">{m["ad"]}</span>')
    ekmek = f'<nav class="rehber-ekmek" aria-label="{ui["ekmek"]}">' + ' <span aria-hidden="true">›</span> '.join(ek) + "</nav>"
    govde = "\n".join([
        '<section class="section rehber-ust gecit-ust"><div class="wrap">', ekmek, f'<span class="eyebrow">{e(hm["eyebrow"])}</span>',
        f"<h1>{e(h1)}</h1>", f'<p class="section-lead">{e(lead)}</p>',
        f'<p class="gecit-tur-ust"><a class="gecit-tur-ok" href="{gecit_arac_yol(kod)}">{e(m["gecit"]["tur_hub"])}</a></p>', "</div></section>",
        '<section class="section section-2 rehber-govde"><div class="wrap"><div class="rehber-kolon">',
        gecit_tablo(kod, gecitler, m, ui),
        f'<section class="rehber-urun gecit-uyg" aria-labelledby="urun-h2"><div><h2 id="urun-h2">Motoseyir</h2>'
        f'<p>{e(m["gecit"]["uyg_p2"])}</p><p class="magaza-dugmeleri">{magaza_dugmeleri(gecit_magaza(kod), kod, metin, "btn btn-light")}</p></div></section>',
        (f'<p><a href="{gecit_kok(kod)}">{m["gecit"]["index_baglanti"]}</a></p>' if h["slug"] else (f'<p>{ozel_baglanti("veri", kod)}</p>' if kod in OZEL_DILLER else "")),
        f'<p class="kucuk">{m["gecit"]["veri_not"]}</p>',
        "</div></div></section>"])
    return govde, baslik, aciklama, h1


def gecit_index_govde(kod: str, m: dict, ui: dict, metin: dict) -> tuple:
    """EN/DE dizin sayfası: bölgelere göre liste sayfaları + en yüksek on geçit."""
    e = _html.escape
    v = gecit_veri()[kod]
    im = m["index"]
    n_abd = sum(1 for g in v["gecitler"] if g["bolge"] == "abd")
    n_alp = sum(1 for g in v["gecitler"] if g["bolge"] == "alp")
    p = {"n_abd": n_abd, "n_alp": n_alp}
    parca = ['<section class="section rehber-ust gecit-ust"><div class="wrap">',
             f'<nav class="rehber-ekmek" aria-label="{ui["ekmek"]}"><a href="{sayfa_yolu(kod, "index.html")}">{metin["nav_anasayfa"]}</a>'
             f' <span aria-hidden="true">›</span> <span aria-current="page">{m["ad"]}</span></nav>',
             f'<span class="eyebrow">{e(im["eyebrow"])}</span>', f'<h1>{e(im["h1"])}</h1>', f'<p class="section-lead">{e(im["lead"])}</p>',
             f'<p class="gecit-tur-ust"><a class="gecit-tur-ok" href="{gecit_arac_yol(kod)}">{e(m["gecit"]["tur_hub"])}</a></p>', "</div></section>", '<section class="section section-2 rehber-govde"><div class="wrap"><div class="rehber-kolon">']
    for bolge, h2a, pa in (("abd", "abd_h2", "abd_p"), ("alp", "alp_h2", "alp_p")):
        if bolge not in GECIT_KAPSAM[kod]:
            continue
        hublar = sorted((h for h in v["hub"].values() if h["id"].startswith(bolge + "-")), key=lambda h: (-len(h["gecitler"]), h["ad"]))
        sayfali = [h for h in hublar if h["sayfa"]]
        n = sum(1 for g in v["gecitler"] if g["bolge"] == bolge)
        ogeler = "".join(
            f'<li><a href="{gecit_hub_yol(kod, h)}">{e(h["ad"])}</a> <span class="gecit-yakin-bilgi">'
            f'{e(im["hub_satir"].format(n=len(h["gecitler"]), ad=h["gecitler"][0]["gad"], rakim=gecit_rakim(h["gecitler"][0], kod, m)))}</span></li>'
            for h in sayfali)
        parca.append(f'<section class="rehber-bolum"><h2>{im[h2a]}</h2><p>{e(im[pa].format(n=n, s=len(hublar)))}</p><ul class="gecit-yakin">{ogeler}</ul>')
        tek = [h for h in hublar if not h["sayfa"]]
        if tek:
            parca.append(f'<h3>{im["diger"]}</h3><ul class="gecit-yakin">' + "".join(
                f'<li>{e(h["ad"])}: ' + ", ".join(f'<a href="{gecit_yol(kod, g)}">{e(g["gad"])}</a>' for g in h["gecitler"]) + "</li>" for h in tek) + "</ul>")
        en_yuksek = [g for g in v["gecitler"] if g["bolge"] == bolge][:10]
        parca.append(f'<h3>{im["en_yuksek_h2"]}</h3>' + gecit_tablo(kod, en_yuksek, m, ui) + "</section>")
    parca.append(f'<section class="rehber-urun gecit-uyg" aria-labelledby="urun-h2"><div><h2 id="urun-h2">Motoseyir</h2>'
                 f'<p>{e(m["gecit"]["uyg_p2"])}</p><p class="magaza-dugmeleri">{magaza_dugmeleri(gecit_magaza(kod), kod, metin, "btn btn-light")}</p></div></section>')
    if kod in OZEL_DILLER:
        parca.append(f'<p>{ozel_baglanti("veri", kod)}</p>')
    parca.append(f'<p class="kucuk">{m["gecit"]["veri_not"]}</p>')
    parca.append("</div></div></section>")
    baslik = im["baslik"]
    return "\n".join(parca), baslik, im["aciklama"].format(**p), im["h1"]


def gecit_json_ld(kod: str, tur: str, url: str, baslik: str, aciklama: str, ekmek: list, g: dict = None, liste: list = None,
                  sss: list = None, nesne_liste: dict = None) -> str:
    """Organization + WebSite + WebPage/CollectionPage + BreadcrumbList; geçitte TouristAttraction (GeoCoordinates), listede ItemList."""
    lang = dil_bilgisi(kod)["lang"]
    ana = f"{ALAN}/"
    org = org_dugumu(kod)
    site = {"@type": "WebSite", "@id": f"{ALAN}/#website", "url": ana, "name": "Motoseyir", "inLanguage": lang,
            "publisher": {"@id": f"{ALAN}/#organization"}}
    sayfa = {"@type": "WebPage" if tur == "gecit" else "CollectionPage", "@id": f"{url}#sayfa", "url": url, "name": baslik,
             "description": aciklama, "inLanguage": lang, "isPartOf": {"@id": f"{ALAN}/#website"},
             "dateModified": gecit_tarih(kod, tur, g or nesne_liste), "breadcrumb": {"@id": f"{url}#ekmek"}}
    graf = [org, site, sayfa, {"@type": "BreadcrumbList", "@id": f"{url}#ekmek", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": ad, "item": f"{ALAN}{yol}"} for i, (ad, yol) in enumerate(ekmek)]}]
    if g:
        yer = {"@type": "TouristAttraction", "@id": f"{url}#yer", "name": g["gad"], "url": url,
               "geo": {"@type": "GeoCoordinates", "latitude": round(g["lat"], 6), "longitude": round(g["lon"], 6), "elevation": g["rakimM"]},
               "sameAs": [g["kaynak"], f'https://www.openstreetmap.org/node/{g["osm"]}'] if "openstreetmap.org" not in g["kaynak"] else [g["kaynak"]],
               "containedInPlace": {"@type": "Country", "name": gecit_veri()[kod]["metin"]["ulkeler"].get(g["ulkeler"][0], g["ulkeler"][0])}}
        diger = ([g["ad"]] if g["gad"] != g["ad"] else []) + [a for a in g.get("alt", []) if a != g["gad"]]
        if diger:
            yer["alternateName"] = diger[0] if len(diger) == 1 else diger
        if g.get("il"):
            yer["containedInPlace"] = {"@type": "AdministrativeArea", "name": g["il"], "containedInPlace": yer["containedInPlace"]}
        if (KOK / "m" / "gecit" / f'{g["id"]}.webp').exists():
            yer["image"] = f'{ALAN}/m/gecit/{g["id"]}.webp'
            sayfa["primaryImageOfPage"] = {"@type": "ImageObject", "url": yer["image"]}
        sayfa["about"] = {"@id": f"{url}#yer"}
        graf.append(yer)
    if liste:
        graf.append({"@type": "ItemList", "@id": f"{url}#liste", "numberOfItems": len(liste), "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "url": f"{ALAN}{gecit_yol(kod, x)}", "name": x["gad"]} for i, x in enumerate(liste)]})
        sayfa["mainEntity"] = {"@id": f"{url}#liste"}
    if sss:  # sayfada görünen soru başlıklı bölümün aynısı
        graf.append({"@type": "FAQPage", "@id": f"{url}#sss", "inLanguage": lang, "mainEntity": [
            {"@type": "Question", "name": s, "acceptedAnswer": {"@type": "Answer", "text": c}} for s, c in sss]})
    govde = json.dumps({"@context": "https://schema.org", "@graph": graf}, ensure_ascii=False, indent=1)
    return '<script type="application/ld+json">\n' + govde.replace("</", "<\\/") + "\n</script>"


def gecit_sayfalari() -> list:
    """[(kod, yol, tur, nesne)] — üretim ve sitemap aynı listeden."""
    cikti = []
    for kod in GECIT_KAPSAM:
        v = gecit_veri()[kod]
        if kod != "tr":
            cikti.append((kod, gecit_kok(kod), "index", None))
        for h in v["hub"].values():
            if h["sayfa"]:
                cikti.append((kod, gecit_hub_yol(kod, h), "hub", h))
        for g in v["gecitler"]:
            cikti.append((kod, gecit_yol(kod, g), "gecit", g))
    return cikti


def gecit_alternatifler(kod: str, tur: str, nesne) -> list:
    """[(hreflang, yol)] — alp geçidi, alp ülke listesi ve dizin sayfası GECIT_ALP_DILLERI arasında; ABD ve TR tek dilli."""
    if tur == "gecit" and nesne["bolge"] == "alp":
        es = gecit_esleri(nesne)
        if len(es) > 1:
            return [(k, gecit_yol(k, x)) for k, x in es.items()]
    if tur == "hub" and nesne["id"].startswith("alp-"):
        yollar = []
        for k in GECIT_ALP_DILLERI:
            h = gecit_veri()[k]["hub"].get(nesne["id"]) if k in GECIT_KAPSAM else None
            if h:
                yollar.append((k, gecit_hub_yol(k, h)))
        if len(yollar) > 1:
            return yollar
    if tur == "index" and kod in GECIT_ALP_DILLERI:
        return [(k, gecit_kok(k)) for k in GECIT_ALP_DILLERI if k in GECIT_KAPSAM]
    return []


def gecit_sitemap() -> list:
    parca = []
    for kod, yol, tur, nesne in gecit_sayfalari():
        if tur == "gecit" and not gecit_dizinlenir(nesne):
            continue
        alt = gecit_alternatifler(kod, tur, nesne)
        satir = ["  <url>", f"    <loc>{ALAN}{yol}</loc>", f"    <lastmod>{gecit_tarih(kod, tur, nesne)}</lastmod>",
                 "    <changefreq>monthly</changefreq>", f'    <priority>{"0.6" if tur != "gecit" else "0.5"}</priority>']
        if alt:
            satir += [f'    <xhtml:link rel="alternate" hreflang="{k}" href="{ALAN}{y}"/>' for k, y in alt]
            satir.append(f'    <xhtml:link rel="alternate" hreflang="x-default" href="{ALAN}{dict(alt)["en"]}"/>')
        parca += satir + ["  </url>"]
    return parca


def gecit_yaz() -> int:
    hub_r, _ = rehber_veri()
    sablon = (SABLON / "rehber.html").read_text(encoding="utf-8")
    yazilan = 0
    for kod, yol, tur, nesne in gecit_sayfalari():
        v = gecit_veri()[kod]
        m = v["metin"]
        d = dil_bilgisi(kod)
        metin = json.loads((DIL / f"{kod}.json").read_text(encoding="utf-8"))
        ui = hub_r[kod]["ui"]
        url = f"{ALAN}{yol}"
        ekmek = [(duz(metin["nav_anasayfa"]), sayfa_yolu(kod, "index.html"))]
        if tur == "gecit":
            govde, baslik, aciklama, h1, p = gecit_govde(kod, nesne, m, ui, metin)
            if kod != "tr":
                ekmek.append((m["ad"], gecit_kok(kod)))
            h0 = v["hub"][nesne["hublar"][0][0]]
            if h0["sayfa"] and h0["slug"]:
                ekmek.append((p["bolge"], gecit_hub_yol(kod, h0)))
            elif kod == "tr":
                ekmek.append((m["ad"], gecit_kok(kod)))
            ekmek.append((nesne["gad"], yol))
            ld = gecit_json_ld(kod, tur, url, baslik, aciklama, ekmek, g=nesne, sss=p.get("sss"))
        elif tur == "hub":
            govde, baslik, aciklama, h1 = gecit_hub_govde(kod, nesne, m, ui, metin)
            if nesne["slug"]:
                ekmek.append((m["ad"], gecit_kok(kod)))
                ekmek.append((gecit_bolge_adi(kod, nesne, m)[0], yol))
            else:
                ekmek.append((m["ad"], yol))
            ld = gecit_json_ld(kod, tur, url, baslik, aciklama, ekmek, liste=nesne["gecitler"], nesne_liste=nesne)
        else:
            govde, baslik, aciklama, h1 = gecit_index_govde(kod, m, ui, metin)
            ekmek.append((m["ad"], yol))
            ld = gecit_json_ld(kod, tur, url, baslik, aciklama, ekmek)
        tam = f"{baslik} — Motoseyir"
        baslik_tam = tam if len(tam) <= 60 else baslik
        alt = gecit_alternatifler(kod, tur, nesne)
        alternatif = ""
        if alt:
            alternatif = "\n".join([f'<link rel="alternate" hreflang="{k}" href="{ALAN}{y}">' for k, y in alt]
                                   + [f'<link rel="alternate" hreflang="x-default" href="{ALAN}{dict(alt)["en"]}">'])
        es = dict(alt)

        def dil_yolu(k, es=es):
            if k in es:
                return es[k]
            if k in GECIT_KAPSAM:
                return gecit_kok(k)
            return sayfa_yolu(k, "index.html")
        seo = rehber_seo_head({}, baslik_tam, aciklama, url, d["og"], False)
        if tur == "gecit" and not gecit_dizinlenir(nesne):  # dizine girme eşiği (GECIT_KAPSAM üstündeki not)
            seo = re.sub(r'<meta name="robots" content="[^"]*">', '<meta name="robots" content="noindex,follow">', seo)
        foto = KOK / "m" / "gecit" / f'{nesne["id"]}.webp' if tur == "gecit" else None
        if foto and foto.exists():  # paylaşım görseli geçidin fotoğrafı (boyutuyla)
            w, h = webp_boyut(foto)
            seo = (seo.replace(SOSYAL_GORSEL, f'{ALAN}/m/gecit/{nesne["id"]}.webp')
                   .replace('content="image/jpeg"', 'content="image/webp"')
                   .replace('og:image:width" content="1200"', f'og:image:width" content="{w}"')
                   .replace('og:image:height" content="630"', f'og:image:height" content="{h}"'))
        degerler = {
            **metin,
            "lang": d["lang"], "baslik_tam": _html.escape(baslik_tam, quote=False),
            "aciklama_nitelik": _html.escape(aciklama, quote=True), "kanonik": url,
            "alternatifler": alternatif, "seo_head": seo, "json_ld": ld,
            "dil_secici": dil_secici(kod, "", metin, dil_yolu), "dil_altbilgi": dil_altbilgi(kod, "", dil_yolu),
            "store": gecit_magaza(kod), "gizlilik_url": gizlilik_url(kod),
            "impressum_url": impressum_url(kod), "anasayfa_url": sayfa_yolu(kod, "index.html"),
            "corider_url": sayfa_yolu(kod, "corider.html"), "ozellikler_url": sayfa_yolu(kod, "ozellikler.html"),
            "nasil_url": sayfa_yolu(kod, "nasil-yapilir.html"), "hub_url": rehber_hub_yolu(kod),
            "ui_rehber": ui["rehber"], "uygulama_id": UYGULAMA_ID, "yil": YIL, "rehber_icerik": govde,
            "arac_footer": arac_footer(kod),
        }
        html = varliklari_surumle(doldur(sablon, degerler, f"{kod}{yol}"))
        # 8 Ara 2026: geçit sayfasının yeni işaretlemesi (sürücü kartı) yeni style.css ister; GitHub Pages 10 dk önbellek veriyor →
        # yalnız geçit sayfalarında style.css adresine içerik özeti (öteki sayfalar değişmesin diye genel kurala eklenmedi)
        html = html.replace('href="/style.css"', f'href="/style.css?v={_hashlib.md5((KOK / "style.css").read_bytes()).hexdigest()[:8]}"')
        hedef = KOK / yol.strip("/") / "index.html"
        hedef.parent.mkdir(parents=True, exist_ok=True)
        hedef.write_text(html, encoding="utf-8")
        yazilan += 1
    for eski, yeni in GECIT_YONLENDIRME.items():
        if any(y == eski for _, y, _, _ in gecit_sayfalari()):
            raise SystemExit(f"HATA: yönlendirilen adreste yine sayfa var: {eski}")
        hedef = KOK / eski.strip("/") / "index.html"
        hedef.parent.mkdir(parents=True, exist_ok=True)
        u = f"{ALAN}{yeni}"
        hedef.write_text(f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>Moved</title>
<meta name="robots" content="noindex"><link rel="canonical" href="{u}">
<meta http-equiv="refresh" content="0; url={yeni}"></head>
<body><p><a href="{yeni}">{u}</a></p></body></html>
''', encoding="utf-8")
    return yazilan


# ---------------------------------------------------------------------------------------------------------------------
# VERİ VE HAKKINDA SAYFALARI (8 Kas 2026, SEO+GEO ikinci tur). Metin: sayfalar/veri.<kod>.json, sayfalar/hakkinda.<kod>.json (TR/EN/DE).
#   "Dağ geçitleri sayılarla": gecit/gecitler.json'dan hesaplanan TOPLU tablolar (ham koordinat yayımlanmaz; ODbL türev verisi, atıf
#   sayfada) + Dataset JSON-LD + alıntı satırı + toplu CSV. "Hakkında": kim yayımlıyor (impressum'daki bilgi), veri kaynağı, düzeltme.
#   Sayı yazılmaz, hesaplanır; uydurma kişi/yorum/puan YOK. Organization düğümü hakkında sayfasına `subjectOf` ile bağlanır.
# ---------------------------------------------------------------------------------------------------------------------
OZEL_DIZIN = KOK / "sayfalar"
OZEL_DILLER = ("tr", "en", "de")
OZEL_YAYIN = "2026-11-08"
OZEL_GUNCELLEME = "2026-11-08"  # sayfalar 8 Kas 2026'da yazıldı; metin değişince bu satırı çek
OZEL_YOL = {"veri": {"tr": "/gecitler/sayilarla/", "en": "/en/passes/in-numbers/", "de": "/de/paesse/in-zahlen/"},
            "hakkinda": {"tr": "/hakkinda/", "en": "/en/about/", "de": "/de/ueber-uns/"}}
OZEL_CSV = "/veri/passes-by-country.csv"
OZEL_KAYNAKLAR = "/veri-kaynaklari/"
ODBL = "https://opendatacommons.org/licenses/odbl/1-0/"
BOLGE_AD = {
    "en": {"alp": "Alps", "avrupa": "Rest of Europe", "abd": "United States", "tr": "Türkiye", "pirene": "Pyrenees", "karpat": "Carpathians",
           "ortaasya": "Central Asia", "balkan": "Balkans", "kafkasya": "Caucasus", "iskandinav": "Scandinavia"},
    "tr": {"alp": "Alpler", "avrupa": "Avrupa'nın geri kalanı", "abd": "ABD", "tr": "Türkiye", "pirene": "Pireneler", "karpat": "Karpatlar",
           "ortaasya": "Orta Asya", "balkan": "Balkanlar", "kafkasya": "Kafkasya", "iskandinav": "İskandinavya"},
    "de": {"alp": "Alpen", "avrupa": "Übriges Europa", "abd": "USA", "tr": "Türkei", "pirene": "Pyrenäen", "karpat": "Karpaten",
           "ortaasya": "Zentralasien", "balkan": "Balkan", "kafkasya": "Kaukasus", "iskandinav": "Skandinavien"}}
ULKE_AD = {
    "en": {"FR": "France", "US": "United States", "IT": "Italy", "AT": "Austria", "ES": "Spain", "TR": "Türkiye", "CH": "Switzerland", "DE": "Germany",
           "KG": "Kyrgyzstan", "PL": "Poland", "SK": "Slovakia", "BG": "Bulgaria", "CZ": "Czechia", "TJ": "Tajikistan", "GE": "Georgia",
           "GB": "United Kingdom", "MK": "North Macedonia", "SI": "Slovenia", "AM": "Armenia", "RO": "Romania", "AL": "Albania", "GR": "Greece",
           "HR": "Croatia", "BE": "Belgium", "KZ": "Kazakhstan", "NO": "Norway", "AD": "Andorra", "IS": "Iceland", "BA": "Bosnia and Herzegovina",
           "AZ": "Azerbaijan", "XK": "Kosovo", "RS": "Serbia", "PT": "Portugal", "IE": "Ireland", "CN": "China", "UZ": "Uzbekistan"},
    "tr": {"FR": "Fransa", "US": "ABD", "IT": "İtalya", "AT": "Avusturya", "ES": "İspanya", "TR": "Türkiye", "CH": "İsviçre", "DE": "Almanya",
           "KG": "Kırgızistan", "PL": "Polonya", "SK": "Slovakya", "BG": "Bulgaristan", "CZ": "Çekya", "TJ": "Tacikistan", "GE": "Gürcistan",
           "GB": "Birleşik Krallık", "MK": "Kuzey Makedonya", "SI": "Slovenya", "AM": "Ermenistan", "RO": "Romanya", "AL": "Arnavutluk", "GR": "Yunanistan",
           "HR": "Hırvatistan", "BE": "Belçika", "KZ": "Kazakistan", "NO": "Norveç", "AD": "Andorra", "IS": "İzlanda", "BA": "Bosna-Hersek",
           "AZ": "Azerbaycan", "XK": "Kosova", "RS": "Sırbistan", "PT": "Portekiz", "IE": "İrlanda", "CN": "Çin", "UZ": "Özbekistan"},
    "de": {"FR": "Frankreich", "US": "USA", "IT": "Italien", "AT": "Österreich", "ES": "Spanien", "TR": "Türkei", "CH": "Schweiz", "DE": "Deutschland",
           "KG": "Kirgisistan", "PL": "Polen", "SK": "Slowakei", "BG": "Bulgarien", "CZ": "Tschechien", "TJ": "Tadschikistan", "GE": "Georgien",
           "GB": "Vereinigtes Königreich", "MK": "Nordmazedonien", "SI": "Slowenien", "AM": "Armenien", "RO": "Rumänien", "AL": "Albanien", "GR": "Griechenland",
           "HR": "Kroatien", "BE": "Belgien", "KZ": "Kasachstan", "NO": "Norwegen", "AD": "Andorra", "IS": "Island", "BA": "Bosnien und Herzegowina",
           "AZ": "Aserbaidschan", "XK": "Kosovo", "RS": "Serbien", "PT": "Portugal", "IE": "Irland", "CN": "China", "UZ": "Usbekistan"}}
_ozel_onbellek: dict = {}


def ozel_yol(tur: str, kod: str) -> str:
    return OZEL_YOL[tur][kod]


def ozel_metin(tur: str, kod: str) -> dict:
    if (tur, kod) not in _ozel_onbellek:
        _ozel_onbellek[(tur, kod)] = json.loads((OZEL_DIZIN / f"{tur}.{kod}.json").read_text(encoding="utf-8"))
    return _ozel_onbellek[(tur, kod)]


def ozel_baglanti(tur: str, kod: str) -> str:
    """Sayfaya düz bağlantı (dil yoksa boş)."""
    if kod not in OZEL_DILLER:
        return ""
    return f'<a href="{ozel_yol(tur, kod)}">{ozel_metin(tur, kod)["ekmek"]}</a>'


def ozel_footer(kod: str) -> str:
    if kod not in OZEL_DILLER:
        return ""
    return "".join(f"<li>{ozel_baglanti(t, kod)}</li>" for t in ("veri", "hakkinda"))


def org_dugumu(kod: str) -> dict:
    """Tek Organization düğümü (her sayfa türünde aynı); yayımcı bilgisi impressum'daki gerçek bilgiden. Hakkında sayfası olan dillerde ona bağlanır."""
    org = {"@type": "Organization", "@id": f"{ALAN}/#organization", "name": "Motoseyir", "url": f"{ALAN}/",
           "logo": {"@type": "ImageObject", "url": LOGO, "width": 512, "height": 512}, "sameAs": SAMEAS,
           "founder": {"@type": "Person", "name": "Batuhan Eren Engin"},
           "address": {"@type": "PostalAddress", "addressLocality": "İstanbul", "addressCountry": "TR"}}
    if kod in OZEL_DILLER:
        org["subjectOf"] = {"@type": "AboutPage", "@id": f"{ALAN}{ozel_yol('hakkinda', kod)}#sayfa", "url": f"{ALAN}{ozel_yol('hakkinda', kod)}"}
    return org


def ozel_istatistik() -> dict:
    """gecit/gecitler.json'dan toplu sayılar (dilden bağımsız)."""
    if "ist" in _ozel_onbellek:
        return _ozel_onbellek["ist"]
    ham = json.loads((GECIT_DIZIN / "gecitler.json").read_text(encoding="utf-8"))["gecitler"]
    med = lambda l: statistics.median(l)
    ulke: dict = {}
    bolge: dict = {}
    for g in ham:
        for u in g["ulkeler"]:
            ulke.setdefault(u, []).append(g)
        bolge.setdefault(g["bolge"], []).append(g)
    ist = {"ham": ham, "n": len(ham), "ulke": ulke, "bolge": bolge,
           "yuksek": max(ham, key=lambda g: (g["rakimM"], g["ad"])), "alcak": min(ham, key=lambda g: (g["rakimM"], g["ad"])),
           "med": med([g["rakimM"] for g in ham]), "ust2000": sum(1 for g in ham if g["rakimM"] > 2000),
           "sinir": sum(1 for g in ham if len(g["ulkeler"]) > 1), "toprak": sum(1 for g in ham if g.get("toprak")),
           "kapali": [g for g in ham if g.get("kapaliAylar")], "sayfa_med": med}
    _ozel_onbellek["ist"] = ist
    return ist


def ozel_csv() -> str:
    ist = ozel_istatistik()
    satir = ["country_code,country,passes,highest_m,median_m"]
    for u, l in sorted(ist["ulke"].items(), key=lambda x: (-len(x[1]), x[0])):
        satir.append(f'{u},"{ULKE_AD["en"][u]}",{len(l)},{max(g["rakimM"] for g in l)},{int(round(statistics.median([g["rakimM"] for g in l])))}')
    return "\n".join(satir) + "\n"


def ozel_veri_govde(kod: str, t: dict, ui: dict, metin: dict) -> tuple:
    e = _html.escape
    ist = ozel_istatistik()
    m = gecit_veri()[kod]["metin"]
    ulk, bol = ULKE_AD[kod], BOLGE_AD[kod]
    S = lambda n: _sayi(n, m)
    ond = lambda x: f"{x:.1f}".replace(".", m["ondalik"])
    tarih = r_tarih(GECIT_GUNCELLEME, ui)
    url = f"{ALAN}{ozel_yol('veri', kod)}"
    n = ist["n"]
    hi, lo = ist["yuksek"], ist["alcak"]
    p = {"n": S(n), "c": len(ist["ulke"]), "tarih": tarih, "url": url,
         "hi_ad": hi["ad"], "hi_m": S(hi["rakimM"]), "hi_ulke": ulk[hi["ulkeler"][0]],
         "lo_ad": lo["ad"], "lo_m": S(lo["rakimM"]), "lo_ulke": ulk[lo["ulkeler"][0]], "med": S(ist["med"]),
         "n_abd": len(ist["bolge"]["abd"]), "n_alp": len(ist["bolge"]["alp"]), "n_tr": len(ist["bolge"]["tr"]), "kapali": len(ist["kapali"])}
    pct = lambda x: t["pct"].format(p=ond(100 * x / n))
    kisa = t["kisa"]
    satirlar = [
        [kisa["n"], p["n"]], [kisa["c"], p["c"]],
        [kisa["hi"], f'{e(hi["ad"])}, {e(p["hi_ulke"])}: {p["hi_m"]} m'], [kisa["lo"], f'{e(lo["ad"])}, {e(p["lo_ulke"])}: {p["lo_m"]} m'],
        [kisa["med"], f'{p["med"]} m'], [kisa["ust"], f'{S(ist["ust2000"])} ({pct(ist["ust2000"])})'],
        [kisa["sinir"], S(ist["sinir"])], [kisa["toprak"], S(ist["toprak"])], [kisa["kapali"], S(len(ist["kapali"]))]]
    parca = ['<section class="section rehber-ust"><div class="wrap">',
             f'<nav class="rehber-ekmek" aria-label="{ui["ekmek"]}"><a href="{sayfa_yolu(kod, "index.html")}">{metin["nav_anasayfa"]}</a>'
             f' <span aria-hidden="true">›</span> <a href="{gecit_kok(kod)}">{m["ad"]}</a> <span aria-hidden="true">›</span> '
             f'<span aria-current="page">{t["ekmek"]}</span></nav>',
             f'<span class="eyebrow">{t["eyebrow"]}</span>', f'<h1>{t["h1"]}</h1>', f'<p class="section-lead">{e(t["lead"].format(**p))}</p>',
             f'<p class="rehber-meta">{ui["yayin"]}: <time datetime="{OZEL_YAYIN}">{r_tarih(OZEL_YAYIN, ui)}</time> · '
             f'{ui["guncelleme"]}: <time datetime="{OZEL_GUNCELLEME}">{r_tarih(OZEL_GUNCELLEME, ui)}</time></p>',
             "</div></section>", '<section class="section section-2 rehber-govde"><div class="wrap"><div class="rehber-kolon">']
    parca.append(f'<section id="sayilar" class="rehber-bolum"><h2>{t["kisa_h2"]}</h2>' + r_tablo({"baslik": t["kisa_baslik"], "satirlar": satirlar}, ui) + "</section>")
    # bölge
    br = []
    for b, l in sorted(ist["bolge"].items(), key=lambda x: (-len(x[1]), x[0])):
        h = max(l, key=lambda g: g["rakimM"])
        br.append([bol[b], S(len(l)), f'{e(h["ad"])} ({S(h["rakimM"])} m)', f'{S(statistics.median([g["rakimM"] for g in l]))} m',
                   S(sum(1 for g in l if g.get("toprak"))), S(sum(1 for g in l if g.get("kapaliAylar")))])
    parca.append(f'<section id="bolge" class="rehber-bolum"><h2>{t["bolge_h2"]}</h2><p>{e(t["bolge_p"])}</p>'
                 + r_tablo({"baslik": t["bolge_baslik"], "satirlar": br}, ui) + "</section>")
    # ülke
    ur = []
    for u, l in sorted(ist["ulke"].items(), key=lambda x: (-len(x[1]), ulk[x[0]])):
        h = max(l, key=lambda g: g["rakimM"])
        ur.append([ulk[u], S(len(l)), f'{e(h["ad"])} ({S(h["rakimM"])} m)', f'{S(statistics.median([g["rakimM"] for g in l]))} m'])
    parca.append(f'<section id="ulke" class="rehber-bolum"><h2>{t["ulke_h2"]}</h2><p>{e(t["ulke_p"].format(**p))}</p>'
                 + r_tablo({"baslik": t["ulke_baslik"], "satirlar": ur}, ui) + "</section>")
    # 500 m bantları (üst bant 3.000 m ve üstü)
    bantlar = []
    for a in range(0, 3500, 500):
        son = a == 3000
        sayi = sum(1 for g in ist["ham"] if (g["rakimM"] >= a if son else a <= g["rakimM"] < a + 500))
        ad = t["bant_ust"].format(a=S(a)) if son else t["bant_alt"].format(a=S(a), b=S(a + 499))
        bantlar.append([ad, S(sayi), pct(sayi)])
    parca.append(f'<section id="rakim" class="rehber-bolum"><h2>{t["bant_h2"]}</h2>' + r_tablo({"baslik": t["bant_baslik"], "satirlar": bantlar}, ui) + "</section>")
    # kapanış ayları
    grup: dict = {}
    for g in ist["kapali"]:
        grup[tuple(g["kapaliAylar"])] = grup.get(tuple(g["kapaliAylar"]), 0) + 1
    ilk = sorted(grup.items(), key=lambda x: (-x[1], x[0]))[:5]
    kr = [[t["kis_aralik"].format(a=m["ay_kisa"][a - 1], b=m["ay_kisa"][b - 1]), S(c)] for (a, b), c in ilk]
    diger = len(ist["kapali"]) - sum(c for _, c in ilk)
    if diger:
        kr.append([t["kis_diger"], S(diger)])
    parca.append(f'<section id="kis" class="rehber-bolum"><h2>{t["kis_h2"]}</h2><p>{e(t["kis_p"].format(**p))}</p>'
                 + r_tablo({"baslik": t["kis_baslik"], "satirlar": kr, "not": t["kis_not"]}, ui) + "</section>")
    # en yüksek on (veri kapsamındaki)
    on = sorted(ist["ham"], key=lambda g: (-g["rakimM"], g["ad"]))[:10]
    parca.append(f'<section id="en-yuksek" class="rehber-bolum"><h2>{t["en_h2"]}</h2>' + r_tablo({"baslik": t["en_baslik"], "satirlar": [
        [str(i + 1), e(g["ad"]), e(", ".join(ulk[u] for u in g["ulkeler"])), f'{S(g["rakimM"])} m'] for i, g in enumerate(on)]}, ui) + "</section>")
    # kendi sayfası olan en yüksek on (bu dilin kapsamında)
    sayfali = gecit_veri()[kod]["gecitler"][:10]
    parca.append(f'<section id="sayfali" class="rehber-bolum"><h2>{t["sayfa_h2"]}</h2><p>{e(t["sayfa_p"])}</p>' + r_tablo({"baslik": t["sayfa_baslik"], "satirlar": [
        [str(i + 1), f'<a href="{gecit_yol(kod, g)}">{e(g["gad"])}</a>', e(", ".join(ulk[u] for u in g["ulkeler"])), f'{S(g["rakimM"])} m']
        for i, g in enumerate(sayfali)]}, ui) + "</section>")
    # yöntem + atıf
    parca.append(f'<section id="yontem" class="rehber-bolum"><h2>{t["metot_h2"]}</h2>' + "".join(f"<p>{e(x)}</p>" for x in t["metot"]) + "</section>")
    kisa_atif = t["cite_kisa"].format(**p)
    parca.append(f'<section id="atif" class="rehber-bolum"><h2>{t["cite_h2"]}</h2><p>{e(t["cite_p"].format(**p))}<em>{e(kisa_atif)}</em></p>'
                 f'<p>{e(t["cite_csv"])}<a href="{OZEL_CSV}">{t["cite_csv_ad"]}</a></p><p class="kucuk">{e(t["cite_atif"])} '
                 f'<a href="{OZEL_KAYNAKLAR}">{e(metin["nav_veri_kaynaklari"]) if "nav_veri_kaynaklari" in metin else "OpenStreetMap"}</a></p></section>')
    sss = [{"s": x["s"], "c": x["c"].format(**p)} for x in t["sss"]]
    parca.append(f'<section id="sss" class="rehber-bolum"><h2>{t["sss_h2"]}</h2><ul class="rehber-sss-liste">'
                 + "".join(f"<li><h3>{e(s['s'])}</h3><p>{e(s['c'])}</p></li>" for s in sss) + "</ul></section>")
    ilg = {"{@gecitler}": gecit_kok(kod), "{@hub}": rehber_hub_yolu(kod), "{@arac}": arac_yol(kod), "{@hakkinda}": ozel_yol("hakkinda", kod)}
    parca.append(f'<section class="rehber-bolum rehber-ilgili"><h2>{t["ilgili_h2"]}</h2><ul>'
                 + "".join(f'<li><a href="{ilg[a]}">{e(b)}</a></li>' for a, b in t["ilgili_baglantilar"]) + "</ul></section>")
    parca.append("</div></div></section>")
    ek = {"p": p, "sss": sss, "atif": kisa_atif, "tarih": GECIT_GUNCELLEME}
    return "\n".join(parca), t["baslik"].format(**p), t["aciklama"].format(**p), t["h1"], ek


def ozel_hakkinda_govde(kod: str, t: dict, ui: dict, metin: dict) -> tuple:
    e = _html.escape
    adr = {"impressum": impressum_url(kod), "kaynaklar": OZEL_KAYNAKLAR, "veri": ozel_yol("veri", kod)}
    parca = ['<section class="section rehber-ust"><div class="wrap">',
             f'<nav class="rehber-ekmek" aria-label="{ui["ekmek"]}"><a href="{sayfa_yolu(kod, "index.html")}">{metin["nav_anasayfa"]}</a>'
             f' <span aria-hidden="true">›</span> <span aria-current="page">{t["ekmek"]}</span></nav>',
             f'<span class="eyebrow">{t["eyebrow"]}</span>', f'<h1>{t["h1"]}</h1>', f'<p class="section-lead">{e(t["lead"])}</p>',
             f'<p class="rehber-meta">{ui["guncelleme"]}: <time datetime="{OZEL_GUNCELLEME}">{r_tarih(OZEL_GUNCELLEME, ui)}</time></p>',
             "</div></section>", '<section class="section section-2 rehber-govde"><div class="wrap"><div class="rehber-kolon">']
    for b in t["bolumler"]:
        parca.append(f'<section class="rehber-bolum"><h2>{b["h2"]}</h2>' + "".join(f"<p>{x.format(**adr)}</p>" for x in b["p"]) + "</section>")
    ilg = {"gecitler": gecit_kok(kod), "veri": ozel_yol("veri", kod), "hub": rehber_hub_yolu(kod), "arac": arac_yol(kod)}
    parca.append(f'<section class="rehber-bolum rehber-ilgili"><h2>{t["ilgili_h2"]}</h2><ul>'
                 + "".join(f'<li><a href="{ilg[a]}">{e(b)}</a></li>' for a, b in t["ilgili"]) + "</ul></section>")
    parca.append("</div></div></section>")
    return "\n".join(parca), t["baslik"], t["aciklama"], t["h1"], {}


def ozel_json_ld(tur: str, kod: str, url: str, baslik: str, aciklama: str, t: dict, ekmek: list, ek: dict) -> str:
    lang = dil_bilgisi(kod)["lang"]
    ana = f"{ALAN}/"
    site = {"@type": "WebSite", "@id": f"{ALAN}/#website", "url": ana, "name": "Motoseyir", "inLanguage": lang, "publisher": {"@id": f"{ALAN}/#organization"}}
    sayfa = {"@type": "AboutPage" if tur == "hakkinda" else "WebPage", "@id": f"{url}#sayfa", "url": url, "name": baslik, "description": aciklama,
             "inLanguage": lang, "isPartOf": {"@id": f"{ALAN}/#website"}, "dateModified": OZEL_GUNCELLEME, "datePublished": OZEL_YAYIN,
             "primaryImageOfPage": {"@type": "ImageObject", "url": SOSYAL_GORSEL, "width": 1200, "height": 630},
             "breadcrumb": {"@id": f"{url}#ekmek"}}
    graf = [org_dugumu(kod), site, sayfa, {"@type": "BreadcrumbList", "@id": f"{url}#ekmek", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": ad, "item": f"{ALAN}{yol}"} for i, (ad, yol) in enumerate(ekmek)]}]
    if tur == "hakkinda":
        sayfa["about"] = {"@id": f"{ALAN}/#organization"}
    else:
        sayfa["mainEntity"] = {"@id": f"{url}#veri"}
        graf.append({"@type": "Dataset", "@id": f"{url}#veri", "name": duz(t["h1"]), "description": aciklama, "url": url, "inLanguage": lang,
                     "datePublished": OZEL_YAYIN, "dateModified": OZEL_GUNCELLEME, "isAccessibleForFree": True, "license": ODBL,
                     "creator": {"@id": f"{ALAN}/#organization"}, "publisher": {"@id": f"{ALAN}/#organization"},
                     "isBasedOn": ["https://www.openstreetmap.org/copyright"], "citation": duz(ek["atif"]),
                     "creditText": duz(t["cite_atif"]),
                     "variableMeasured": [duz(x) for x in t["ulke_baslik"][1:]],
                     "distribution": [{"@type": "DataDownload", "encodingFormat": "text/csv", "contentUrl": f"{ALAN}{OZEL_CSV}",
                                       "name": t["cite_csv_ad"]}]})
        graf.append({"@type": "FAQPage", "@id": f"{url}#sss", "inLanguage": lang, "mainEntity": [
            {"@type": "Question", "name": duz(s["s"]), "acceptedAnswer": {"@type": "Answer", "text": duz(s["c"])}} for s in ek["sss"]]})
    govde = json.dumps({"@context": "https://schema.org", "@graph": graf}, ensure_ascii=False, indent=1)
    return '<script type="application/ld+json">\n' + govde.replace("</", "<\\/") + "\n</script>"


def ozel_alt(tur: str) -> list:
    return [(dil_bilgisi(k)["lang"], ozel_yol(tur, k)) for k in OZEL_DILLER]


def ozel_sitemap() -> list:
    parca = []
    for tur in ("veri", "hakkinda"):
        alt = [f'    <xhtml:link rel="alternate" hreflang="{l}" href="{ALAN}{y}"/>' for l, y in ozel_alt(tur)]
        alt.append(f'    <xhtml:link rel="alternate" hreflang="x-default" href="{ALAN}{ozel_yol(tur, "en")}"/>')
        for k in OZEL_DILLER:
            parca += ["  <url>", f"    <loc>{ALAN}{ozel_yol(tur, k)}</loc>", f"    <lastmod>{OZEL_GUNCELLEME}</lastmod>",
                      "    <changefreq>monthly</changefreq>", "    <priority>0.7</priority>"] + alt + ["  </url>"]
    return parca


def ozel_yaz() -> int:
    hub_r, _ = rehber_veri()
    sablon = (SABLON / "rehber.html").read_text(encoding="utf-8")
    csv = KOK / OZEL_CSV.strip("/")
    csv.parent.mkdir(parents=True, exist_ok=True)
    csv.write_text(ozel_csv(), encoding="utf-8")
    yazilan = 0
    for tur in ("veri", "hakkinda"):
        for kod in OZEL_DILLER:
            t = ozel_metin(tur, kod)
            d = dil_bilgisi(kod)
            metin = json.loads((DIL / f"{kod}.json").read_text(encoding="utf-8"))
            ui = hub_r[kod]["ui"]
            yol = ozel_yol(tur, kod)
            url = f"{ALAN}{yol}"
            if tur == "veri":
                govde, baslik, aciklama, h1, ek = ozel_veri_govde(kod, t, ui, metin)
                m = gecit_veri()[kod]["metin"]
                ekmek = [(duz(metin["nav_anasayfa"]), sayfa_yolu(kod, "index.html")), (m["ad"], gecit_kok(kod)), (duz(t["ekmek"]), yol)]
            else:
                govde, baslik, aciklama, h1, ek = ozel_hakkinda_govde(kod, t, ui, metin)
                ekmek = [(duz(metin["nav_anasayfa"]), sayfa_yolu(kod, "index.html")), (duz(t["ekmek"]), yol)]
            baslik, aciklama = duz(baslik), duz(aciklama)
            tam = f"{baslik} — Motoseyir"
            baslik_tam = tam if len(tam) <= 60 else baslik
            alt = ozel_alt(tur)
            alternatif = "\n".join([f'<link rel="alternate" hreflang="{l}" href="{ALAN}{y}">' for l, y in alt]
                                   + [f'<link rel="alternate" hreflang="x-default" href="{ALAN}{ozel_yol(tur, "en")}">'])
            es = {k: ozel_yol(tur, k) for k in OZEL_DILLER}

            def dil_yolu(k, es=es):
                return es.get(k) or sayfa_yolu(k, "index.html")
            degerler = {
                **metin,
                "lang": d["lang"], "baslik_tam": _html.escape(baslik_tam, quote=False),
                "aciklama_nitelik": _html.escape(aciklama, quote=True), "kanonik": url,
                "alternatifler": alternatif, "seo_head": rehber_seo_head({}, baslik_tam, aciklama, url, d["og"], False),
                "json_ld": ozel_json_ld(tur, kod, url, baslik_tam, aciklama, t, ekmek, ek),
                "dil_secici": dil_secici(kod, "", metin, dil_yolu), "dil_altbilgi": dil_altbilgi(kod, "", dil_yolu),
                # hakkında: ct=site-<dil>-hakkinda (18 Kas; önce seo-gecit'ti); veri sayfası geçit verisini anlattığı için seo-gecit kalır
                "store": magaza_baglantisi(kod, "hakkinda") if tur == "hakkinda" else gecit_magaza(kod), "gizlilik_url": gizlilik_url(kod),
                "impressum_url": impressum_url(kod), "anasayfa_url": sayfa_yolu(kod, "index.html"),
                "corider_url": sayfa_yolu(kod, "corider.html"), "ozellikler_url": sayfa_yolu(kod, "ozellikler.html"),
                "nasil_url": sayfa_yolu(kod, "nasil-yapilir.html"), "hub_url": rehber_hub_yolu(kod),
                "ui_rehber": ui["rehber"], "uygulama_id": UYGULAMA_ID, "yil": YIL, "rehber_icerik": govde,
                "arac_footer": arac_footer(kod),
            }
            html = varliklari_surumle(doldur(sablon, degerler, f"{kod}{yol}"))
            hedef = KOK / yol.strip("/") / "index.html"
            hedef.parent.mkdir(parents=True, exist_ok=True)
            hedef.write_text(html, encoding="utf-8")
            yazilan += 1
    return yazilan


# ---------------------------------------------------------------------------------------------------------------------
# /llms.txt (8 Kas 2026, GEO): yapay zekâ yanıt motorları için kısa, düz metin site özeti (llmstxt.org biçimi). Her koşuda
# sitenin kendi metinlerinden üretilir (elle düzenlenmez): olgular `dil/en.json` SSS'sinden, sayfa açıklamaları meta
# açıklamalardan, rehber listesi `icerik/`ten. Yeni yazı/araç eklenince kendiliğinden girer.
# ---------------------------------------------------------------------------------------------------------------------
def llms_txt() -> str:
    en = {**json.loads((DIL / "en.json").read_text(encoding="utf-8")), **json.loads((DIL / "anasayfa.en.json").read_text(encoding="utf-8")),
          **json.loads((DIL / "corider.en.json").read_text(encoding="utf-8"))}
    hub, makale = rehber_veri()
    arac = arac_veri()
    tan = tanitim_veri()
    k = lambda x: duz(x).replace("\n", " ")
    sat = ["# Motoseyir", "",
           f"> {k(en['faq_a1'])} It is available for iPhone on the App Store and for Android on Google Play.", "",
           "Motoseyir is made for motorcyclists, not for cars: it calculates by distance instead of minutes, so it can pick back roads and "
           "shorter alternatives that a car-oriented sat nav skips. The site is available in 14 languages; the English pages are listed below.", "",
           "## Key facts", ""]
    for i in range(2, 7):
        sat.append(f"- **{k(en[f'faq_q{i}'])}** {k(en[f'faq_a{i}'])}")
    # 18 Kas 2026: fiyat ASC API'den (ABD vitrini, Pro); hiçbir abonelikte ücretsiz deneme (FREE_TRIAL) yok.
    # 22 Kas 2026: Android Google Play'de yayında. CarPlay yalnız iPhone'da.
    sat += [f"- Platform: iPhone (iOS 16.4 or later; App Store id {UYGULAMA_ID}) and Android (Google Play, package {PLAY_PAKET}). "
            f"Apple CarPlay support is on iPhone. {ALAN}/en/ has both download links.",
            "- Price: the app and its routing are free to download and use; Pro is an auto-renewing in-app subscription. In the US Pro costs "
            "$8.99 a month, $22.99 for 3 months or $39.99 a year; prices differ by country and are shown in the app before purchase. "
            "There is no free trial.",
            f"- Data: routes and maps are based on OpenStreetMap; sources and credits at {ALAN}/veri-kaynaklari/.",
            # 27 Ara 2026 (GEO): moto-rota CEVRIMDISI_HARITA_ACIK = true, 1.1.9'dan beri; 1.5.0'da doğrulandı.
            "- Offline maps: yes, with Pro, on iPhone and Android. You download the map of a tour or of an area you frame on the map (not a whole "
            "country) before the ride; when the signal is gone for a while, navigation switches to the downloaded map on its own.",
            "- Screens: the phone on the handlebar, or an Apple CarPlay screen (iPhone, Pro). Android Auto is not supported. A CarPlay screen shows "
            "the phone's app, so offline use depends on the map downloaded to the phone.",
            # 4 Ara 2026 (GEO): özellik listesi sitedeki EN metinlerden (ozellikler/anasayfa); sürüm anasayfanın sürüm notlarından.
            "- What it does: routes by distance, with Back roads and Coast modes; Generate a tour draws round trips from your start, "
            "direction, length and curviness; Best order sorts multi-stop and courier routes; a mountain pass map (1,600+ passes, warns about "
            "passes that may be closed this month); group rides with live positions and a group intercom; AI CoRider, a voice assistant you talk "
            "to through your helmet (Pro); Apple CarPlay (iPhone, Pro); a tour journal with 3D replay and a live-location link you can share while riding. "
            "Safety, free: a press-and-hold SOS screen with your address, coordinates and blood type, a prefilled text to your emergency contacts, "
            "and an \"Are you OK?\" question after a sudden stop during navigation. The app does not call emergency services by itself.",
            f"- Latest version listed on the site: {json.loads((DIL / 'anasayfa.en.json').read_text(encoding='utf-8'))['surumler'][0]['no']} "
            f"({duz(json.loads((DIL / 'anasayfa.en.json').read_text(encoding='utf-8'))['surumler'][0]['tarih'])}); release notes at {ALAN}/en/#yenilikler.", ""]
    sat += ["## Main pages", ""]
    sat.append(f"- [Home]({ALAN}/en/): {k(en['aciklama'])}")
    sat.append(f"- [Features]({ALAN}/en/ozellikler.html): {k(en['oz_aciklama'])}")
    sat.append(f"- [How to use Motoseyir]({ALAN}/en/nasil-yapilir.html): {k(en['ny_aciklama'])}")
    sat.append(f"- [AI CoRider]({ALAN}/en/corider.html): {k(en['cr_aciklama'])}")
    if "en" in arac:
        sat.append(f"- [Motorcycle route generator (web)]({ALAN}{arac_yol('en')}): {k(arac['en']['aciklama'])}")
    if "en" in tan:
        sat.append(f"- [Tour generator in the app]({ALAN}{tanitim_yol('en')}): {k(tan['en']['aciklama'])}")
    sat.append(f"- [Mountain passes]({ALAN}/en/passes/): one page per pass in the US and the Alps with elevation, road number, location, surface and usual closing months, from the app's own pass data. "
               "Same Alpine pass pages in German, French, Italian and Spanish: " + ", ".join(f"{ALAN}{gecit_kok(k)}" for k in GECIT_ALP_DILLERI if k != "en" and k in GECIT_KAPSAM)
               + f"; Turkish passes: {ALAN}{gecit_kok('tr')}")
    sat.append(f"- [Mountain passes in numbers]({ALAN}{ozel_yol('veri', 'en')}): original aggregate data from the Motoseyir pass database ({ozel_istatistik()['n']} passes, {len(ozel_istatistik()['ulke'])} countries): tables by region, country, elevation and winter closure, with a citation line and a CSV.")
    sat.append(f"- [About Motoseyir]({ALAN}{ozel_yol('hakkinda', 'en')}): who publishes the app and site, where the data comes from, how guides are written and corrected.")
    sat += ["", "## Guides (English)", "", f"- [All guides]({ALAN}{rehber_hub_yolu('en')}): {k(hub['en']['aciklama'])}"]
    for grup, m in sorted(makale.items(), key=lambda x: x[1].get("en", {}).get("sira", 99)):
        if "en" in m:
            sat.append(f"- [{k(m['en']['h1'])}]({ALAN}{rehber_yol('en', grup)}): {k(m['en']['aciklama'])} Updated {m['en']['guncelleme']}.")
    karsi = [(kk, grup, m[kk]) for grup, m in makale.items() for kk in m if m[kk].get("karsilastirma")]
    if karsi:
        # 24 Kas 2026 (GEO): karşılaştırma sayfaları — yalnız üreticilerin kendi App Store sayfası ve sitesindeki olgular.
        sat += ["", "## App comparisons", ""]
        for kk, grup, y in sorted(karsi, key=lambda x: (x[0] != "en", x[0])):
            sat.append(f"- [{k(y['h1'])}]({ALAN}{rehber_yol(kk, grup)}) ({dil_bilgisi(kk)['ad']}): {k(y['aciklama'])} Updated {y['guncelleme']}.")
    sat += ["", "## Guides in other languages", ""]
    for kk in hub:
        if kk != "en":
            sat.append(f"- {dil_bilgisi(kk)['ad']}: {ALAN}{rehber_hub_yolu(kk)}")
    sat += ["", "## Language entry points", ""]
    for d in DILLER:
        sat.append(f"- {d['ad']}: {ALAN}{sayfa_yolu(d['kod'], 'index.html')}")
    sat += ["", "## Other", "",
            f"- Instagram: https://www.instagram.com/motoseyir.app.en/ (English), https://www.instagram.com/motoseyir.app/ (Turkish)",
            f"- Sitemap: {ALAN}/sitemap.xml",
            f"- Privacy and support: {ALAN}/gizlilik/en/", ""]
    return "\n".join(sat)



# ---------------------------------------------------------------------------------------------------------------------
# LLMS-FULL.TXT (4 Ara 2026, GEO): llms.txt'nin işaret ettiği sayfaların TAM METNİ tek dosyada (yapay zekâ yanıt motorları için).
# Kaynak, üretilmiş HTML'in <main> bölümü (görünür metin; menü/altbilgi/betik yok) → sade Markdown. Rehber yazıları bütün
# dillerde (her biri kendi dilinde özgün), ürün sayfaları İngilizce + Türkçe, geçitler tek tabloda (sayfa başına bir satır).
# Yeni içerik: llms.txt'ye giren her şey burada da kendiliğinden çıkar; elle düzenleme yok.
# ---------------------------------------------------------------------------------------------------------------------
from html.parser import HTMLParser as _HTMLParser


class _MetinCikar(_HTMLParser):
    ATLA = {"script", "style", "svg", "noscript", "video", "picture", "button", "form", "select", "template", "nav", "dialog"}
    BLOK = {"p", "li", "h1", "h2", "h3", "h4", "tr", "dt", "dd", "figcaption", "blockquote", "summary", "section", "div", "table"}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.ana = 0
        self.atla = 0
        self.satirlar: list = []
        self.tampon: list = []
        self.onek = ""
        self.hucre: list = []
        self.tablo = 0
        self.atla_tag = ""

    def _bosalt(self):
        t = re.sub(r"\s+", " ", "".join(self.tampon)).strip()
        if t:
            self.satirlar.append(self.onek + t)
        self.tampon, self.onek = [], ""

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "main":
            self.ana += 1
        if not self.ana:
            return
        if self.atla:  # atlanan öğenin içindeyiz: yalnız aynı adlı iç içe öğeyi say
            if tag == self.atla_tag:
                self.atla += 1
            return
        if tag in self.ATLA or "hidden" in a or a.get("aria-hidden") == "true":
            if tag not in ("br", "img", "input", "source", "meta", "link", "wbr", "hr"):
                self.atla, self.atla_tag = 1, tag
            return
        if tag == "table":
            self._bosalt()
            self.tablo += 1
        if tag in ("td", "th") and self.tablo:
            self.tampon = []
            return
        if tag == "tr":
            self.hucre = []
            return
        if tag in self.BLOK:
            self._bosalt()
            self.onek = {"h1": "# ", "h2": "## ", "h3": "### ", "h4": "#### ", "li": "- ", "dt": "**", "blockquote": "> "}.get(tag, "")
        if tag == "br":
            self.tampon.append(" ")

    def handle_endtag(self, tag):
        if not self.ana:
            return
        if self.atla:
            if tag == self.atla_tag:
                self.atla -= 1
            return
        if tag in ("td", "th") and self.tablo:
            self.hucre.append(re.sub(r"\s+", " ", "".join(self.tampon)).strip().replace("|", "/"))
            self.tampon = []
            return
        if tag == "tr" and self.tablo:
            if self.hucre:
                self.satirlar.append("| " + " | ".join(self.hucre) + " |")
            self.hucre = []
            return
        if tag == "table":
            self.tablo -= 1
            return
        if tag == "dt":
            t = re.sub(r"\s+", " ", "".join(self.tampon)).strip()
            if t:
                self.satirlar.append(f"**{t}**")
            self.tampon, self.onek = [], ""
            return
        if tag in self.BLOK:
            self._bosalt()
        if tag == "main":
            self.ana -= 1

    def handle_data(self, data):
        if self.ana and not self.atla:
            self.tampon.append(data)


def sayfa_metni(yol: str) -> str:
    """Üretilmiş sayfanın <main> metni, sade Markdown (aynı satır art arda tekrarlanmaz)."""
    dosya = KOK / (yol.strip("/") + "/index.html" if yol.endswith("/") else yol.lstrip("/"))
    if yol == "/":
        dosya = KOK / "index.html"
    c = _MetinCikar()
    c.feed(dosya.read_text(encoding="utf-8"))
    c._bosalt()
    cikti, onceki = [], None
    for sat in c.satirlar:
        if sat == onceki:
            continue
        if sat.startswith("| ") and cikti and cikti[-1].startswith("| "):  # tablo satırları bitişik; başlıktan sonra ayraç
            if "\n" not in cikti[-1]:
                cikti[-1] += "\n|" + "---|" * cikti[-1].count(" | ") + "---|"
            cikti[-1] += "\n" + sat
        else:
            cikti.append(sat)
        onceki = sat
    return "\n\n".join(cikti)


def llms_full_txt() -> str:
    hub, makale = rehber_veri()
    sat = [llms_txt().rstrip(), "", "---", "",
           "# Full text", "",
           "Below is the visible text of the main Motoseyir pages, every guide in every language, and one table row per mountain pass page. "
           f"Generated from the published HTML; each section starts with its canonical URL. Short index: {ALAN}/llms.txt", ""]

    def bolum(baslik: str, yol: str):
        sat.extend(["", "=" * 80, f"## {baslik}", f"URL: {ALAN}{yol}", "", sayfa_metni(yol), ""])

    ana = [("Home (English)", "/en/"), ("Features (English)", "/en/ozellikler.html"), ("How to use Motoseyir (English)", "/en/nasil-yapilir.html"),
           ("AI CoRider (English)", "/en/corider.html")]
    if "en" in arac_veri():
        ana.append(("Motorcycle route planner on the web (English)", arac_yol("en")))
    if "en" in tanitim_veri():
        ana.append(("Tour generator in the app (English)", tanitim_yol("en")))
    ana += [("About Motoseyir (English)", ozel_yol("hakkinda", "en")), ("Mountain passes in numbers (English)", ozel_yol("veri", "en")),
            ("Ana sayfa (Türkçe)", "/"), ("Özellikler (Türkçe)", "/ozellikler.html")]
    for b, y in ana:
        bolum(b, y)
    for kod in hub:
        for grup, m in sorted(makale.items(), key=lambda x: x[1].get(kod, {}).get("sira", 99)):
            if kod in m:
                bolum(f"{duz(m[kod]['h1'])} ({dil_bilgisi(kod)['ad']})", rehber_yol(kod, grup))
    # geçitler: tek tablo
    sat += ["", "=" * 80, "## Mountain pass pages (one row per page)", "",
            "Elevation in metres from the pass's OpenStreetMap entry or source page; 'closed' = months the road is usually closed to motor "
            "vehicles, where known; road = OpenStreetMap road number on the summit. Data: Motoseyir pass list (© OpenStreetMap contributors, ODbL).", "",
            "| Pass | Region | Elevation (m) | Usually closed | Road | URL |", "|---|---|---|---|---|---|"]
    gorulen = set()
    for kod in ("en", "tr"):
        if kod not in GECIT_KAPSAM:
            continue
        m = gecit_veri()[kod]["metin"]
        for g in gecit_veri()[kod]["gecitler"]:
            if g["id"] in gorulen:
                continue
            gorulen.add(g["id"])
            bolge = ", ".join(x[1] for x in g["hublar"])
            kapali = f'{m["ay_kisa"][g["kapaliAylar"][0] - 1]}–{m["ay_kisa"][g["kapaliAylar"][1] - 1]}' if g.get("kapaliAylar") else ""
            yol = ", ".join(gecit_yol_bilgisi(g).get("ref", []))
            sat.append(f'| {g["gad_tam"]} | {bolge} | {g["rakimM"]} | {kapali} | {yol} | {ALAN}{gecit_yol(kod, g)} |')
    return "\n".join(sat) + "\n"


def main() -> None:
    sablonlar = {}
    for ad in SAYFALAR:
        yol = SABLON / ad
        if not yol.exists():
            raise SystemExit(f"HATA: şablon yok: {yol}")
        sablonlar[ad] = yol.read_text(encoding="utf-8")

    hareketli = (SABLON / "anasayfa.html").read_text(encoding="utf-8")

    yazilan = 0
    for d in DILLER:
        kod = d["kod"]
        json_yolu = DIL / f"{kod}.json"
        if not json_yolu.exists():
            raise SystemExit(f"HATA: metin dosyası yok: {json_yolu}")
        metin = json.loads(json_yolu.read_text(encoding="utf-8"))

        dizin = cikti_dizin(kod)
        dizin.mkdir(parents=True, exist_ok=True)

        for sablon_adi, (dosya, _, _) in SAYFALAR.items():
            ortak = {
                "kok": "" if kod == VARSAYILAN else "../",
                "lang": d["lang"],
                "og_locale": d["og"],
                "dil_kodu": kod,
                "kanonik": f"{ALAN}{sayfa_yolu(kod, dosya)}",
                "alternatifler": alternatifler(dosya),
                "dil_secici": dil_secici(kod, dosya, metin),
                "dil_altbilgi": dil_altbilgi(kod, dosya),
                "store": magaza_baglantisi(kod),
                "gizlilik_url": gizlilik_url(kod),
                "impressum_url": impressum_url(kod),
                "anasayfa_url": sayfa_yolu(kod, "index.html"),
                "corider_url": sayfa_yolu(kod, "corider.html"),
                "ozellikler_url": sayfa_yolu(kod, "ozellikler.html"),
                "nasil_url": sayfa_yolu(kod, "nasil-yapilir.html"),
                "uygulama_id": UYGULAMA_ID,
                "yil": YIL,
                "rehber_footer": rehber_footer(kod),
                "rehber_baglam": rehber_baglam(kod),
                "arac_baglanti": arac_baglanti(kod),
                "arac_menu": arac_menu(kod), "arac_hero": arac_hero(kod), "arac_bant": arac_bant(kod),
            }
            sablon_metni = sablonlar[sablon_adi]
            if dosya == "index.html" and kod in HAREKETLI_ANASAYFA:
                sablon_metni = hareketli
                metin_d = {**metin, **json.loads((DIL / f"anasayfa.{kod}.json").read_text(encoding="utf-8"))}
            elif dosya == "corider.html":
                metin_d = {**metin,
                           **json.loads((DIL / f"anasayfa.{kod}.json").read_text(encoding="utf-8")),
                           **json.loads((DIL / f"corider.{kod}.json").read_text(encoding="utf-8"))}
            else:
                metin_d = metin
            degerler = {**metin_d, **ortak}
            if sablon_metni is hareketli:
                degerler["yenilikler_liste"] = yenilikler_html(degerler)
                # 5 Ara 2026 (DE sıra turu): faq_q7… isteğe bağlı ek sorular; yalnız o dilde varsa görünür, FAQPage sorular() ile aynı anahtarlardan
                degerler["faq_ek"] = "".join(f'<li><h3>{degerler[f"faq_q{i}"]}</h3><p>{degerler[f"faq_a{i}"]}</p></li>'
                                             for i in range(7, 30) if degerler.get(f"faq_q{i}"))
            degerler["seo_head"] = seo_head(dosya, degerler)
            degerler["json_ld"] = json_ld(dosya, degerler, kod)
            html = doldur(sablon_metni, degerler, f"{kod}/{dosya}")
            html = varliklari_surumle(html)
            html = gorselleri_yerelle(html, kod)
            if sablon_metni is hareketli:
                html = demolari_yerlestir(html, kod)
            if sablon_metni is hareketli or dosya == "corider.html":
                html = M_DILLI.sub(lambda m: m.group(0) if m.group(2) != kod or (KOK / m.group(0).lstrip("/")).exists()
                                   else f"{m.group(1)}en{m.group(3)}", html)
            (dizin / dosya).write_text(html, encoding="utf-8")
            yazilan += 1

    rehber_yazilan = rehber_yaz()
    yazilan += rehber_yazilan
    arac_yazilan = arac_yaz() + tanitim_yaz()
    yazilan += arac_yazilan
    yazilan += izle_yaz()
    gecit_yazilan = gecit_yaz()
    yazilan += gecit_yazilan
    yazilan += ozel_yaz()
    elle_kabuk_yaz()  # gizlilik / impressum / veri kaynakları: yalnız üst menü ve alt bilgi

    sm = sitemap_yaz()
    (KOK / "robots.txt").write_text(ROBOTS, encoding="utf-8")
    (KOK / "llms.txt").write_text(llms_txt(), encoding="utf-8")
    (KOK / "llms-full.txt").write_text(llms_full_txt(), encoding="utf-8")

    diller = ", ".join(d["kod"] for d in DILLER)
    print(f"{yazilan} sayfa yazıldı — {len(DILLER)} dil ({diller}); bunların {rehber_yazilan}'i rehber, {arac_yazilan}'i araç sayfası, {gecit_yazilan}'i geçit sayfası")
    print("sitemap.xml (dizin: " + ", ".join(f"{a} {n}" for a, n in sm) + "), robots.txt, llms.txt ve llms-full.txt yenilendi")


if __name__ == "__main__":
    main()
