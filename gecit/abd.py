#!/usr/bin/env python3
"""ABD geçitlerinin doğrulanmış yer bilgisi → gecit/abd.json (7 Ara 2026, ABD sıra turu).

Search Console'da ABD geçit sorguları "<pass> elevation", "where is <pass>" niyetinde ve sayfalarımız 8–15. sırada.
Sayfanın ilk cümlesinin doğrudan cevap verebilmesi için her ABD geçidine şunlar toplanır (hepsi herkese açık, anahtarsız):

  ilçe        ABD Nüfus Bürosu ters kodlayıcısı (Counties katmanı), geçidin OSM noktasında
  rakım       iki kaynak: (1) geçidin Vikipedi maddesinin bilgi kutusu (ft; Vikipedi bu değeri çoğunlukla USGS GNIS'ten alır),
              (2) USGS 3DEP sayısal yükseklik modeli, geçidin OSM noktasında (epqs.nationalmap.gov).
              Sayfada gösterilen: Vikipedi ft değeri, 3DEP ile en çok ESIK_FT farkla uyuşuyorsa; Vikipedi yoksa OSM değeri, 3DEP ile
              uyuşuyorsa. Uyuşmayan geçit `kontrol` işaretli kalır ve sayfa uygulamanın değerini (eskisi gibi) yalnız gösterir;
              uydurma/ara değer yok.
  kasabalar   USGS GNIS: tüzel kasabalar + nüfus sayım yerleşimleri (60 km içinde), karayolu mesafesi OSRM (OpenStreetMap yol ağı).
              "between A and B" ancak OSRM'nin A→B rotası geçit noktasının 800 m yakınından geçiyorsa yazılır.

Her aşama önbellekli (gecit/abd-ham.json); yeniden koşunca yalnız eksikleri sorar.
    python3 gecit/abd.py
"""
import json
import math
import re
import sys
import time
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

KOK = Path(__file__).resolve().parent
HAM = KOK / "abd-ham.json"
CIKTI = KOK / "abd.json"
UA = {"User-Agent": "motoseyir-site gecit/abd.py"}
ESIK_FT = 120
CENSUS = ("https://geocoding.geo.census.gov/geocoder/geographies/coordinates?x={lon}&y={lat}"
          "&benchmark=Public_AR_Current&vintage=Current_Current&layers={katman}&format=json")
EPQS = "https://epqs.nationalmap.gov/v1/json?x={lon}&y={lat}&units=Feet&wkid=4326"
OSRM = "https://router.project-osrm.org"
OVERPASS = ("https://overpass-api.de/api/interpreter", "https://maps.mail.ru/osm/tools/overpass/api/interpreter",
            "https://overpass.private.coffee/api/interpreter")


def al(url, data=None, zaman=60, deneme=5):
    for i in range(deneme):
        try:
            istek = urllib.request.Request(url, data=data, headers=UA)
            with urllib.request.urlopen(istek, timeout=zaman) as r:
                return json.load(r)
        except Exception as hata:
            print("  yeniden:", url[:80], hata, file=sys.stderr)
            time.sleep(3 * (i + 1))
    return None


def kus(a, b):
    r = 6371.0
    p1, p2 = math.radians(a[0]), math.radians(b[0])
    dp, dl = p2 - p1, math.radians(b[1] - a[1])
    h = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * r * math.asin(math.sqrt(h))


def yon(a, b):
    p1, p2 = math.radians(a[0]), math.radians(b[0])
    dl = math.radians(b[1] - a[1])
    x = math.sin(dl) * math.cos(p2)
    y = math.cos(p1) * math.sin(p2) - math.sin(p1) * math.cos(p2) * math.cos(dl)
    return (math.degrees(math.atan2(x, y)) + 360) % 360


# ---------------------------------------------------------------- Vikipedi bilgi kutusu
def _sayi(s):
    return float(s.replace(",", ""))


def wiki_rakim(metin):
    """Bilgi kutusundan (ft, m). elevation_ft / elevation_m / elevation = {{convert|6427|ft|m}} / 6,427 ft."""
    alan = {}
    for m in re.finditer(r"^\s*\|\s*(elevation(?:_ft|_m)?|elev(?:ation)?_?ft|elevation_ref)\s*=\s*(.*)$", metin, re.M | re.I):
        alan.setdefault(m.group(1).lower(), m.group(2))
    ft = mt = None
    if alan.get("elevation_ft"):
        x = re.search(r"[\d,]+(?:\.\d+)?", alan["elevation_ft"])
        ft = _sayi(x.group()) if x else None
    if alan.get("elevation_m"):
        x = re.search(r"[\d,]+(?:\.\d+)?", alan["elevation_m"])
        mt = _sayi(x.group()) if x else None
    e = alan.get("elevation", "")
    if e and ft is None and mt is None:
        x = re.search(r"\{\{\s*(?:convert|cvt)\s*\|\s*([\d,.]+)\s*\|\s*(ft|m|feet|metres|meters)\b", e, re.I)
        if x:
            v, b = _sayi(x.group(1)), x.group(2).lower()
            ft, mt = (v, None) if b in ("ft", "feet") else (None, v)
        else:
            x = re.search(r"([\d,]+)\s*(?:&nbsp;|\s)*(ft|feet|m)\b", e)
            if x:
                v = _sayi(x.group(1))
                ft, mt = (v, None) if x.group(2) in ("ft", "feet") else (None, v)
    return ft, mt


def wiki_alan(metin, ad):
    m = re.search(r"^\s*\|\s*" + ad + r"\s*=\s*(.*)$", metin, re.M)
    if not m:
        return ""
    s = re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]", r"\1", m.group(1))
    s = re.sub(r"<ref[^>]*/>|<ref[^>]*>.*?</ref>|\{\{[^}]*\}\}|<br\s*/?>", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def wiki_topla(gecitler, ham):
    w = ham.setdefault("wiki", {})
    basliklar = {}
    for g in gecitler:
        if "en.wikipedia.org/wiki/" in g["kaynak"] and g["id"] not in w:
            basliklar[urllib.parse.unquote(g["kaynak"].split("/wiki/", 1)[1]).replace("_", " ")] = g["id"]
    adlar = list(basliklar)
    for i in range(0, len(adlar), 40):
        parca = adlar[i:i + 40]
        q = urllib.parse.urlencode({"action": "query", "prop": "revisions", "rvprop": "content", "rvslots": "main", "format": "json",
                                    "formatversion": 2, "redirects": 1, "titles": "|".join(parca)})
        d = al("https://en.wikipedia.org/w/api.php?" + q)
        if not d:
            continue
        yonlen = {r["to"]: r["from"] for r in d["query"].get("redirects", [])}
        norm = {n["to"]: n["from"] for n in d["query"].get("normalized", [])}
        for s in d["query"]["pages"]:
            t = s["title"]
            kaynak_t = yonlen.get(t, t)
            kaynak_t = norm.get(kaynak_t, kaynak_t)
            gid = basliklar.get(kaynak_t)
            if not gid or "revisions" not in s:
                continue
            metin = s["revisions"][0]["slots"]["main"]["content"]
            ft, mt = wiki_rakim(metin)
            w[gid] = {"baslik": t, "ft": ft, "m": mt, "location": wiki_alan(metin, "location"),
                      "traversed": wiki_alan(metin, "traversed"), "range": wiki_alan(metin, "range")}
        time.sleep(1)


# ---------------------------------------------------------------- ilçe, 3DEP
def ilce_sor(g):
    d = al(CENSUS.format(lat=g["lat"], lon=g["lon"], katman="Counties"), zaman=40)
    try:
        c = d["result"]["geographies"]["Counties"]
        return g["id"], ({"ad": c[0]["NAME"], "eyalet_fips": c[0]["STATE"]} if c else None)
    except Exception:
        return g["id"], None


def epqs_sor(g):
    d = al(EPQS.format(lat=g["lat"], lon=g["lon"]), zaman=40)
    try:
        v = float(d["value"])
        return g["id"], (round(v) if v > -1000 else None)
    except Exception:
        return g["id"], None


def eyalet_sor(n):
    d = al(CENSUS.format(lat=n[0], lon=n[1], katman="States"), zaman=40)
    try:
        s = d["result"]["geographies"]["States"]
        return n, (s[0]["STUSAB"] if s else None)
    except Exception:
        return n, None


# ---------------------------------------------------------------- kasabalar
GNIS = "https://carto.nationalmap.gov/arcgis/rest/services/geonames/MapServer/{katman}/query"
ON_EK = re.compile(r"^(City and County of|Consolidated City of|City of|Town of|Village of|Borough of|Township of|Municipality of)\s+")


def gnis_yer(g):
    """USGS GNIS (The National Map Gazetteer): 60 km içindeki tüzel kasabalar (katman 1) ve nüfus sayım yerleşimleri (katman 2)."""
    cikti = []
    for katman in (1, 2):
        q = urllib.parse.urlencode({"where": "1=1", "geometry": f'{g["lon"]},{g["lat"]}', "geometryType": "esriGeometryPoint",
                                    "inSR": 4326, "distance": 60000, "units": "esriSRUnit_Meter",
                                    "outFields": "gaz_name,state_alpha", "outSR": 4326, "f": "json"})
        d = al(GNIS.format(katman=katman) + "?" + q, zaman=90)
        if d is None or "features" not in d:
            return g["id"], None
        for f in d["features"]:
            pts = f["geometry"]["points"]
            ad = re.sub(r" (Census Designated Place|CDP)$", "", ON_EK.sub("", f["attributes"]["gaz_name"])).strip()
            lat = sum(p[1] for p in pts) / len(pts)
            lon = sum(p[0] for p in pts) / len(pts)
            cikti.append((ad, lat, lon, f["attributes"]["state_alpha"], katman))
    n = (g["lat"], g["lon"])
    tekil = {}
    for e in cikti:
        tekil.setdefault((e[0], e[3]), e)
    # tüzel kasaba (katman 1) öncelikli; sayım yerleşimi (CDP) yalnız geçide 16 km içindeyse (Snoqualmie Pass, Cuchara gibi)
    secilen = [e for e in tekil.values() if (e[4] == 1 or kus(n, (e[1], e[2])) <= 16) and e[0].lower() != g["ad"].lower()]
    return g["id"], sorted(secilen, key=lambda e: kus(n, (e[1], e[2])))[:25]


def yerlesimler(gecitler, ham):
    y = ham.setdefault("yer", {})
    eksik = [g for g in gecitler if y.get(g["id"]) is None]
    with ThreadPoolExecutor(6) as h:
        for gid, v in h.map(gnis_yer, eksik):
            y[gid] = v
    HAM.write_text(json.dumps(ham, ensure_ascii=False))
    print("yer:", sum(1 for v in y.values() if v is not None), file=sys.stderr)


def tablo(g, adaylar):
    """Geçitten (OSRM'nin yola oturttuğu nokta) her adaya karayolu metresi."""
    noktalar = [(g["lat"], g["lon"])] + [(a[1], a[2]) for a in adaylar]
    yol = ";".join(f"{lo:.5f},{la:.5f}" for la, lo in noktalar)
    d = al(f"{OSRM}/table/v1/driving/{yol}?sources=0&annotations=distance", zaman=60)
    if not d or d.get("code") != "Ok":
        return None, None
    return d["distances"][0][1:], d["sources"][0]["distance"]


def rota(a, b):
    d = al(f"{OSRM}/route/v1/driving/{a[1]:.5f},{a[0]:.5f};{b[1]:.5f},{b[0]:.5f}?overview=full&geometries=geojson", zaman=60)
    if not d or d.get("code") != "Ok":
        return None
    r = d["routes"][0]
    return r["distance"], [(c[1], c[0]) for c in r["geometry"]["coordinates"]]


def noktaya_en_yakin(n, cizgi):
    # çizgi noktaları yoğun (overview=full); ara noktalar için kenar izdüşümü
    en = 1e9
    for p, q in zip(cizgi, cizgi[1:]):
        if abs(p[0] - n[0]) > 0.2 or abs(p[1] - n[1]) > 0.3:
            continue
        kx = math.cos(math.radians(n[0])) * 111.32
        ax, ay = (p[1] - n[1]) * kx, (p[0] - n[0]) * 110.57
        bx, by = (q[1] - n[1]) * kx, (q[0] - n[0]) * 110.57
        dx, dy = bx - ax, by - ay
        t = 0 if dx == dy == 0 else max(0, min(1, -(ax * dx + ay * dy) / (dx * dx + dy * dy)))
        en = min(en, math.hypot(ax + t * dx, ay + t * dy))
    return en


def kasabalar(g, adaylar):
    """[{ad, lat, lon, km}] en yakın (yol) kasaba + karşı yöndeki ikinci; "arada" = A→B rotası geçitten geçiyor mu."""
    if not adaylar:
        return {"kasaba": [], "arada": False, "yol_sapma_m": None}
    adaylar = adaylar[:15]
    mesafe, sapma = tablo(g, adaylar)
    time.sleep(1.1)
    if mesafe is None:
        return None
    n = (g["lat"], g["lon"])
    liste = sorted([(m, a) for m, a in zip(mesafe, adaylar) if m and m < 150000], key=lambda t: t[0])
    if not liste:
        return {"kasaba": [], "arada": False, "yol_sapma_m": round(sapma)}
    m1, a = liste[0]
    k1 = {"ad": a[0], "st": a[3], "lat": a[1], "lon": a[2], "km": round(m1 / 1000, 1), "yon": round(yon(n, (a[1], a[2])))}
    sonuc = {"kasaba": [k1], "arada": False, "yol_sapma_m": round(sapma)}
    karsi = [(m, b) for m, b in liste[1:] if abs(((yon(n, (b[1], b[2])) - yon(n, (a[1], a[2]))) + 180) % 360 - 180) >= 100
             and b[0] != a[0]]
    for m2, b in karsi[:3]:
        r = rota((a[1], a[2]), (b[1], b[2]))
        time.sleep(1.1)
        if not r:
            continue
        uzunluk, cizgi = r
        yakin = noktaya_en_yakin(n, cizgi)
        if yakin <= 0.8 and uzunluk <= 1.2 * (m1 + m2):
            sonuc["kasaba"].append({"ad": b[0], "st": b[3], "lat": b[1], "lon": b[2], "km": round(m2 / 1000, 1), "yon": round(yon(n, (b[1], b[2])))})
            sonuc["arada"] = True
            break
    if not sonuc["arada"] and karsi and karsi[0][0] <= 65000:
        m2, b = karsi[0]
        sonuc["kasaba"].append({"ad": b[0], "st": b[3], "lat": b[1], "lon": b[2], "km": round(m2 / 1000, 1), "yon": round(yon(n, (b[1], b[2])))})
    return sonuc


def main():
    gecitler = [g for g in json.loads((KOK / "gecitler.json").read_text(encoding="utf-8"))["gecitler"] if g["bolge"] == "abd"]
    ham = json.loads(HAM.read_text(encoding="utf-8")) if HAM.exists() else {}

    def kaydet():
        HAM.write_text(json.dumps(ham, ensure_ascii=False))

    wiki_topla(gecitler, ham)
    kaydet()
    print("wiki:", len(ham["wiki"]), file=sys.stderr)
    for ad, fonk in (("ilce", ilce_sor), ("epqs", epqs_sor)):
        d = ham.setdefault(ad, {})
        eksik = [g for g in gecitler if d.get(g["id"]) is None]
        with ThreadPoolExecutor(6) as h:
            for gid, v in h.map(fonk, eksik):
                d[gid] = v
        kaydet()
        print(ad, sum(1 for v in d.values() if v), file=sys.stderr)
    yerlesimler(gecitler, ham)
    ks = ham.setdefault("kasaba", {})
    for i, g in enumerate(gecitler):
        if ks.get(g["id"]) is not None:
            continue
        ks[g["id"]] = kasabalar(g, ham["yer"].get(g["id"], []))
        if i % 10 == 0:
            kaydet()
            print(f"  kasaba {i}/{len(gecitler)}", file=sys.stderr)
    kaydet()
    cikti = {}
    for g in gecitler:
        gid = g["id"]
        w = ham["wiki"].get(gid) or {}
        dem = ham["epqs"].get(gid)
        osm_ft = g["rakimM"] * 3.28084
        wft = w.get("ft") or (w["m"] * 3.28084 if w.get("m") else None)
        kayit = {"osm_m": g["rakimM"], "dem_ft": dem}
        if wft:
            kayit["wiki_ft"] = round(wft)
        aday = {"wikipedia": wft, "osm": osm_ft} if wft else {"osm": osm_ft}
        uyan = {k: v for k, v in aday.items() if dem is not None and abs(v - dem) <= ESIK_FT}
        if uyan:  # 3DEP ile uyuşan kaynaklardan 3DEP'e en yakını
            kaynak = min(uyan, key=lambda k: abs(uyan[k] - dem))
        else:  # hiçbiri uyuşmuyor: listelenen değer (Vikipedi, yoksa OSM) + "kontrol" (sayfada 3DEP notu)
            kaynak = "wikipedia" if wft else "osm"
            kayit["kontrol"] = True
        if kaynak == "wikipedia":
            kayit["ft"] = round(w["ft"]) if w.get("ft") else round(wft)
            kayit["m"] = round(w["m"]) if w.get("m") else round(kayit["ft"] * 0.3048)
        else:
            kayit["ft"], kayit["m"] = round(osm_ft), g["rakimM"]
        kayit["rakim_kaynak"] = kaynak
        diger = [k for k in aday if k != kaynak and abs(aday[k] - kayit["ft"]) >= 20]
        if diger:
            kayit["diger"] = {"kaynak": diger[0], "ft": round(aday[diger[0]])}
        c = ham["ilce"].get(gid)
        if c:
            kayit["ilce"] = c["ad"]
        k = ks.get(gid)
        if k:
            kayit["kasaba"] = [{"ad": x["ad"], "st": x["st"], "mi": round(x["km"] / 1.609344),
                                "yon": x["yon"]} for x in k["kasaba"]]
            kayit["arada"] = k["arada"]
            kayit["yol_sapma_m"] = k["yol_sapma_m"]
        if w:
            kayit["wiki_traversed"] = w.get("traversed", "")
            kayit["wiki_location"] = w.get("location", "")
        cikti[gid] = kayit
    CIKTI.write_text(json.dumps(cikti, ensure_ascii=False, indent=1, sort_keys=True) + "\n", encoding="utf-8")
    print(f"{len(cikti)} geçit; rakım: {sum(1 for v in cikti.values() if 'ft' in v)}; 3DEP ile uyuşmayan (kontrol): "
          f"{sum(1 for v in cikti.values() if v.get('kontrol'))}; arada: {sum(1 for v in cikti.values() if v.get('arada'))}")


if __name__ == "__main__":
    main()
