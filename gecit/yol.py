#!/usr/bin/env python3
"""Geçit noktasından geçen yolun numarası ve adı (OpenStreetMap, Overpass API) → gecit/yol.json.

4 Ara 2026 SEO turu: geçit sayfalarına "Yol" satırı (ör. Stelvio → SS38, Strada Statale 38 dello Stelvio). Veri geçidin kendi
OSM düğümünü içeren `highway` yollarından okunur; yaya/bisiklet yolu (path, footway, track, service…) sayılmaz. Uydurma yok:
OSM'de yol numarası ya da adı yoksa geçidin kaydı boş kalır, sayfada satır çıkmaz.

    python3 gecit/yol.py          # gecitler.json'daki alp + abd + tr geçitleri; bir kez koşulur, sonuç depoda
"""
import json
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

KOK = Path(__file__).resolve().parent
BOLGELER = ("alp", "abd", "tr")
SINIF = {"motorway", "trunk", "primary", "secondary", "tertiary", "unclassified", "residential",
         "motorway_link", "trunk_link", "primary_link", "secondary_link", "tertiary_link"}
UCLAR = ("https://overpass-api.de/api/interpreter", "https://maps.mail.ru/osm/tools/overpass/api/interpreter",
         "https://overpass.private.coffee/api/interpreter")
ARA = KOK / ".yol-ara.json"  # yarıda kalırsa kaldığı yerden sürer; bitince silinir
PARCA = 60


def sorgu(idler: list) -> dict:
    q = f"[out:json][timeout:120];node(id:{','.join(map(str, idler))});way(bn)[highway];out body;"
    for deneme in range(9):
        uc = UCLAR[deneme % len(UCLAR)]
        try:
            r = urllib.request.urlopen(urllib.request.Request(uc, data=urllib.parse.urlencode({"data": q}).encode(),
                                                              headers={"User-Agent": "motoseyir-site gecit/yol.py"}), timeout=180)
            return json.load(r)
        except Exception as hata:  # 429/502/504: bekle, yeniden dene
            print("  yeniden:", uc.split("/")[2], hata, file=sys.stderr)
            time.sleep(10 * (deneme + 1))
    raise SystemExit("Overpass yanıt vermedi")


def main() -> None:
    gecitler = [g for g in json.loads((KOK / "gecitler.json").read_text(encoding="utf-8"))["gecitler"] if g["bolge"] in BOLGELER]
    osm_id = {g["osm"]: g["id"] for g in gecitler}
    sonuc: dict = {g["id"]: {"ref": [], "ad": []} for g in gecitler}
    bitti: list = []
    if ARA.exists():
        ara = json.loads(ARA.read_text(encoding="utf-8"))
        sonuc.update(ara["sonuc"])
        bitti = ara["bitti"]
    idler = list(osm_id)
    for i in range(0, len(idler), PARCA):
        if i in bitti:
            continue
        parca = idler[i:i + PARCA]
        j = sorgu(parca)
        kume = set(parca)
        for w in j.get("elements", []):
            t = w.get("tags", {})
            if t.get("highway") not in SINIF:
                continue
            for n in w.get("nodes", []):
                if n in kume:
                    s = sonuc[osm_id[n]]
                    for r in (t.get("ref") or "").split(";"):
                        r = r.strip()
                        if r and r not in s["ref"]:
                            s["ref"].append(r)
                    ad = (t.get("name") or "").strip()
                    if ad and ad not in s["ad"]:
                        s["ad"].append(ad)
        bitti.append(i)
        ARA.write_text(json.dumps({"sonuc": sonuc, "bitti": bitti}), encoding="utf-8")
        print(f"{min(i + PARCA, len(idler))}/{len(idler)}", file=sys.stderr)
        time.sleep(3)
    cikti = {k: {a: b[:3] for a, b in v.items() if b} for k, v in sonuc.items() if v["ref"] or v["ad"]}
    (KOK / "yol.json").write_text(json.dumps({"kaynak": "OpenStreetMap (Overpass API), " + time.strftime("%Y-%m-%d"),
                                              "yollar": cikti}, ensure_ascii=False, indent=1, sort_keys=True) + "\n", encoding="utf-8")
    ARA.unlink(missing_ok=True)
    print(f"{len(cikti)} / {len(gecitler)} geçitte yol numarası ya da adı var")


if __name__ == "__main__":
    main()
