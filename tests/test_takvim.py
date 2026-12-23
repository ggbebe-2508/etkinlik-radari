"""Yayından önce takvim verisini denetler. Kullanım: python3 tests/test_takvim.py"""
import json, os, subprocess, sys
from collections import Counter
from datetime import date

KOK = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
JSON = os.path.join(KOK, "takvim", "etkinlikler.json")
YASAK = ("biletix.com", "bubilet.com.tr", "bulbi.co", "oazis.app")


def tarih_mi(t):
    try:
        return date.fromisoformat(t).isoformat() == t
    except ValueError:
        return False


def denetle(veri):
    """Veri hatalarının listesini döndürür; boşsa veri temizdir."""
    meta, kayitlar = veri[0], veri[1:]
    hata = [] if tarih_mi(meta["guncelleme"]) else ["guncelleme tarihi bozuk"]
    for e in kayitlar:
        ad = f"{e['sehir']} {e['tarih'] or 'süren'} {e['ad']}"
        if e["sehir"] not in ("ankara", "istanbul") or e["tur"] not in "ksfg" or not e["ad"] or not e["yer"]:
            hata.append(f"{ad}: şehir, tür, ad ya da yer hatalı")
        if e["tarih"] and (not tarih_mi(e["tarih"]) or e["tarih"][:7] not in meta["aylar"]):
            hata.append(f"{ad}: tarih hatalı")
        if not e["tarih"] and not (tarih_mi(e["bas"]) and tarih_mi(e["bit"]) and e["bas"] <= e["bit"]):
            hata.append(f"{ad}: dönem hatalı")
        if not e["url"].startswith("https://"):
            hata.append(f"{ad}: bağlantı eksik")
        if any(y in e["url"].split("/")[2] for y in YASAK if e["url"].count("/") > 1):
            hata.append(f"{ad}: kullanılmayan siteye bağlantı")
    for e in kayitlar:  # çocuk süzgeci: çocuk yapımı dışarıda, yetişkin sergisi içeride kalmasın
        if ("(çocuk" in e["ad"] or "animasyon" in e["ad"] or "Rafadan" in e["ad"]) and not e.get("cocuk"):
            hata.append(f"{e['ad']}: çocuk süzgecinde yok")
    for k, n in Counter((e["sehir"], e["tarih"], e.get("saat", ""), e["ad"], e["yer"]) for e in kayitlar).items():
        if n > 1:
            hata.append(f"yinelenen kayıt: {k}")
    for s in ("ankara", "istanbul"):
        if not any(e["sehir"] == s for e in kayitlar):
            hata.append(f"{s}: kayıt yok")
    return hata


if __name__ == "__main__":
    onceki = open(JSON, encoding="utf-8").read()
    subprocess.run([sys.executable, os.path.join(KOK, "takvim", "takvim_uret.py")], check=True, stdout=subprocess.DEVNULL)
    yeni = open(JSON, encoding="utf-8").read()
    hata = denetle(json.loads(yeni))
    if yeni != onceki:
        hata.append("etkinlikler.json eskiydi, şimdi yenilendi; testi yeniden çalıştırın")
    print("\n".join(hata) or f"Temiz: {len(json.loads(yeni)) - 1} kayıt")
    sys.exit(bool(hata))
