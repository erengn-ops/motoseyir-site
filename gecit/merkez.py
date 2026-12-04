#!/usr/bin/env python3
"""Türkiye geçitlerinin ilçe ve il merkezine uzaklığı → gecit/merkez.tr.json.

4 Ara 2026 sıra turu: Search Console'da "<geçit> nerede" ve "<geçit> kaç km" sorguları geçit sayfalarına gösterim
getiriyor ama sayfa yalnız il/ilçe adını söylüyordu. Bu betik her TR geçidi için ilçe merkezine ve il merkezine
karayolu mesafesini (OSRM, OpenStreetMap yol ağı) ve kuş uçuşu yönünü yazar. Uydurma yok: merkez OSM'de bulunamazsa
ya da OSRM rota vermezse kayıt boş kalır, sayfada cümle çıkmaz.

Merkez noktası: OSM'de place=city|town düğümü, adı il/ilçe adıyla aynı olan (birden fazlaysa geçide en yakını).
"X Merkez" ilçesinde merkez X'in kendisi.

    python3 gecit/merkez.py       # bir kez koşulur, sonuç depoda
"""
import json
import math
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

KOK = Path(__file__).resolve().parent
CIKTI = KOK / "merkez.tr.json"
UA = {"User-Agent": "motoseyir-site gecit/merkez.py"}
OSRM = "https://router.project-osrm.org/route/v1/driving/{}?overview=false"


def yerlesimler() -> list:
    q = ('[out:json][timeout:180];area["ISO3166-1"="TR"][admin_level=2]->.t;'
         'node(area.t)[place~"^(city|town)$"];out qt;')
    uclar = ("https://overpass-api.de/api/interpreter", "https://maps.mail.ru/osm/tools/overpass/api/interpreter",
             "https://overpass.private.coffee/api/interpreter")
    for deneme in range(9):
        try:
            r = urllib.request.urlopen(urllib.request.Request(uclar[deneme % 3], data=urllib.parse.urlencode({"data": q}).encode(),
                                                              headers=UA), timeout=240)
            return [e for e in json.load(r)["elements"] if e.get("tags", {}).get("name")]
        except Exception as hata:  # 429/502/504
            print("  yeniden:", uclar[deneme % 3].split("/")[2], hata, file=sys.stderr)
            time.sleep(10 * (deneme + 1))
    raise SystemExit("Overpass yanıt vermedi")


def kus(a, b) -> float:
    r = 6371.0
    p1, p2 = math.radians(a[0]), math.radians(b[0])
    dp, dl = p2 - p1, math.radians(b[1] - a[1])
    h = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * r * math.asin(math.sqrt(h))


def yon(a, b) -> int:
    """a'dan b'ye pusula açısı (derece)."""
    p1, p2 = math.radians(a[0]), math.radians(b[0])
    dl = math.radians(b[1] - a[1])
    x = math.sin(dl) * math.cos(p2)
    y = math.cos(p1) * math.sin(p2) - math.sin(p1) * math.cos(p2) * math.cos(dl)
    return round((math.degrees(math.atan2(x, y)) + 360) % 360)


def yol_km(a, b):
    url = OSRM.format(f"{a[1]},{a[0]};{b[1]},{b[0]}")
    for deneme in range(4):
        try:
            d = json.load(urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60))
            if d.get("code") == "Ok" and d["routes"]:
                return round(d["routes"][0]["distance"] / 1000)
            return None
        except Exception as hata:
            print("  yeniden:", hata, file=sys.stderr)
            time.sleep(5 * (deneme + 1))
    return None


def main():
    gecitler = [g for g in json.loads((KOK / "gecitler.json").read_text(encoding="utf-8"))["gecitler"] if g["bolge"] == "tr"]
    yer = json.loads((KOK / "yer.tr.json").read_text(encoding="utf-8"))
    eski = json.loads(CIKTI.read_text(encoding="utf-8")) if CIKTI.exists() else {}
    ys = yerlesimler()

    def bul(ad, nokta):
        aday = [e for e in ys if e["tags"]["name"] == ad]
        if not aday:
            return None
        e = min(aday, key=lambda e: kus(nokta, (e["lat"], e["lon"])))
        return e["tags"]["name"], (e["lat"], e["lon"])

    sonuc = {}
    for g in gecitler:
        y = yer.get(g["id"], {})
        if not y.get("il"):
            continue
        n = (g["lat"], g["lon"])
        kayit = {}
        ilce = (y.get("ilce") or "").removesuffix(" Merkez")
        for tur, ad in (("ilce", ilce), ("il", y["il"])):
            if not ad:
                continue
            m = bul(ad, n)
            if not m or kus(n, m[1]) > 250:
                continue
            onceki = eski.get(g["id"], {}).get(tur, {})
            km = onceki.get("yol_km") if onceki.get("ad") == m[0] else None
            if km is None:
                km = yol_km(m[1], n)
                time.sleep(1.1)
            kayit[tur] = {"ad": m[0], "yol_km": km, "kus_km": round(kus(m[1], n)), "yon": yon(m[1], n)}
        if kayit.get("ilce") and kayit.get("il") and kayit["ilce"]["ad"] == kayit["il"]["ad"]:
            del kayit["ilce"]  # ilçe il merkeziyse tek cümle yeter
        if kayit:
            sonuc[g["id"]] = kayit
        print(g["id"], kayit, file=sys.stderr)
    CIKTI.write_text(json.dumps(sonuc, ensure_ascii=False, indent=1, sort_keys=True) + "\n", encoding="utf-8")
    print(f"{len(sonuc)}/{len(gecitler)} geçit → {CIKTI.name}")


if __name__ == "__main__":
    main()
