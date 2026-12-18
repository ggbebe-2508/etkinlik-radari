"""Etkinlik Radarı şablonu: 2 sayfa, tek sütun, az ve seçilmiş etkinlik.

Kapaktaki koltuk planında yanan her koltuk, rehberdeki bir etkinliktir.
Kullanım: python3 design/sablon.py cikti.pdf
"""
import math, random, sys
from reportlab.pdfgen import canvas
from ortak import *
import ornek_veri as V

# Şehir renkleri: ana, ana'nın açığı (sönük koltuk), vurgu, koyu vurgu, soluk zemin, kapak alt yazısı
TEMA = {
    "Ankara": dict(ana="#3A2142", sonuk="#5A3D62", vurgu="#C9A25B", kvurgu="#8A6420", soluk="#F1EAEF", alt="#D9CBDD"),
    "İstanbul": dict(ana="#17305A", sonuk="#36507D", vurgu="#C9A25B", kvurgu="#8A6420", soluk="#E8EDF4", alt="#C8D4E6"),
}
BEYAZ, METIN, GRI, CIZGI = "#FFFFFF", "#2A2230", "#6A6070", "#DDD5DB"
M = 50
G = W - 2 * M
TARIH = 66  # gün sütununun genişliği


def koltuklar(c, cx, cy, r0, r1, adim, yanan, sonuk, isik, sol, nokta=3.4, aralik=12):
    yer, r = [], r0
    while r <= r1:
        n = int(math.radians(152) * r / aralik)
        for i in range(n + 1):
            a = 14 + 152 * i / n
            if min(abs(a - 62), abs(a - 118)) * math.radians(1) * r < 8:
                continue  # koridorlar
            x, y = cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a))
            if sol < x < W - 12 and y < H - 8:  # şehir adına değmesin
                yer.append((x, y))
        r += adim
    sec = set(random.Random(7).sample(range(len(yer)), yanan))
    for i, (x, y) in enumerate(yer):
        c.setFillColor(renk(isik if i in sec else sonuk))
        c.circle(x, y, nokta * (1.2 if i in sec else 1), stroke=0, fill=1)


def liste(c, T, ust, ad, kayitlar, sat):
    """Bölüm başlığı ve satırları; bittiği yüksekliği döndürür."""
    yaz(c, M, ust - 18, ad, "Mar", 23, T["ana"])
    c.setStrokeColor(renk(T["vurgu"])); c.setLineWidth(1.1)
    c.line(M, ust - 30, W - M, ust - 30)
    y, onceki = ust - 30, "yok"
    for i, (k, tur) in enumerate(kayitlar):
        yeni = k["gun"] != onceki
        if i:
            c.setStrokeColor(renk(CIZGI)); c.setLineWidth(0.6)
            c.line(M if yeni else M + TARIH, y, W - M, y)
        o = y - sat / 2
        if yeni and k["gun"]:
            yaz(c, M, o - 7.5, str(k["gun"]), "Mar", 24, T["ana"])
            yaz(c, M + 34, o - 7.5, V.GUN[k["gun"]], "AS", 11, GRI)
        elif yeni:
            yaz(c, M, o - 4, "Sürüyor", "AS", 11, GRI)
        onceki = k["gun"]
        f = k["fiyat"] or "Fiyat —"
        yaz(c, W - M, o + 3, f, "ASB" if k["fiyat"] else "AS", 13.5 if k["fiyat"] else 12,
            GRI if not k["fiyat"] else T["kvurgu"] if f == "Ücretsiz" else T["ana"], "sag")
        yaz(c, W - M, o - 12, tur, "AS", 11, GRI, "sag")
        gen = G - TARIH - 92
        yaz(c, M + TARIH, o + 3, k["ad"], "ASB", sigdir(k["ad"], "ASB", 15.5, gen, 13), METIN)
        z = [k["saat"]] if k["saat"] else []
        z += [k["bitis"]] if k["bitis"] else []
        d = ", ".join((z or ["Saat teyitsiz"]) + [k["yer"]])
        yaz(c, M + TARIH, o - 12, d, "AS", sigdir(d, "AS", 12, gen, 10.5), GRI)
        bag(c, k["url"], M, y - sat, W - M, y)
        y -= sat
    return y


def secki(c, T, ust, h, kayitlar):
    c.setFillColor(renk(T["soluk"])); c.rect(0, ust - h, W, h, stroke=0, fill=1)
    yaz(c, M, ust - 34, "Hafta sonunun üç seçimi", "Mar", 23, T["ana"])
    ar = 26
    g = (G - 2 * ar) / 3
    for i, (k, _) in enumerate(kayitlar):
        x, y = M + i * (g + ar), ust - 61
        yaz(c, x, y, f'{k["gun"]} {V.GUN[k["gun"]]}, {k["saat"] or "saat teyitsiz"}', "ASM", 12, T["kvurgu"])
        y -= 18
        for ln in satirla(k["ad"], "ASB", 15, g):
            yaz(c, x, y, ln, "ASB", 15, METIN); y -= 16.5
        d = k["yer"].split(",")[0] + (", " + k["fiyat"] if k["fiyat"] else ", fiyat —")
        yaz(c, x, y - 1, d, "AS", sigdir(d, "AS", 12, g, 10.5), GRI)
        bag(c, k["url"], x - 6, ust - h + 6, x + g + 6, ust - 44)


def yildizlar(c, T, ust, h, kayitlar):
    c.setFillColor(renk(T["ana"])); c.rect(0, ust - h, W, h, stroke=0, fill=1)
    g = yaz(c, M, ust - 38, "Yıldızlar", "Mar", 27, T["vurgu"])
    yaz(c, M + g + 14, ust - 38, "Büyük isimler, erken bilet", "AS", 13, T["alt"])
    ar = 34
    g = (G - ar) / 2
    sh = (h - 56 - 10) / math.ceil(len(kayitlar) / 2)
    for i, k in enumerate(kayitlar):
        x, y = M + (i % 2) * (g + ar), ust - 56 - (i // 2) * sh
        yaz(c, x, y - 21, k["ad"], "Mar", sigdir(k["ad"], "Mar", 18, g, 14), BEYAZ)
        yaz(c, x, y - 38, f'{k["tarih"]}, {k["yer"]}', "AS", 12, T["alt"])
        yaz(c, x + g, y - 38, k["fiyat"], "ASB", 13, T["vurgu"], "sag")
        bag(c, k["url"], x, y - sh + 4, x + g, y - 2)


def alt_bilgi(c, sehir, s):
    yaz(c, M, 22, f"{sehir} Etkinlik Radarı, {V.DONEM}", "AS", 9.5, GRI)
    yaz(c, W / 2 + 40, 22, V.ORNEK, "AS", 9.5, GRI, "orta")
    yaz(c, W - M, 22, f"{s} / 2", "ASM", 9.5, GRI, "sag")


K = 212  # kapak yüksekliği


def kapak(c, sehir, yanan, alt):
    T = TEMA[sehir]
    c.setFillColor(renk(T["ana"])); c.rect(0, H - K, W, K, stroke=0, fill=1)
    koltuklar(c, W - 172, H - K + 2, 48, 202, 17, yanan, T["sonuk"], T["vurgu"], M + en(sehir, "Mar", 58) + 14)
    yaz(c, M - 2, H - 108, sehir, "Mar", 58, BEYAZ)
    yaz(c, M, H - 140, V.DONEM, "Mar", 18, T["vurgu"])
    yaz(c, M, H - 163, alt, "AS", 13.5, T["alt"])


def ciz(yol, sehir="Ankara"):
    T = TEMA[sehir]
    top = len(V.SECIM) + len(V.S_MUZIK) + len(V.S_SAHNE) + len(V.S_KESIF)
    c = canvas.Canvas(yol, pagesize=A4)
    c.setTitle(f"{sehir} Etkinlik Radarı, {V.DONEM}"); c.setAuthor("Etkinlik Radarı")
    # 1 — kapak, üç seçim, müzik
    kapak(c, sehir, top, f"Haftadan seçilen {top} etkinlik")
    S = 142
    secki(c, T, H - K, S, V.SECIM)
    ust = H - K - S - 26
    liste(c, T, ust, "Müzik", V.S_MUZIK, min(50, (ust - 30 - 48) / len(V.S_MUZIK)))
    alt_bilgi(c, sehir, 1); c.showPage()
    # 2 — sahne, keşif, Yıldızlar
    YH, YALT, ust, ara = 186, 78, H - 44, 28
    n = len(V.S_SAHNE) + len(V.S_KESIF)
    sat = min(50, (ust - YALT - YH - 18 - ara - 60) / n)
    y = liste(c, T, ust, "Sahne", V.S_SAHNE, sat)
    liste(c, T, y - ara, "Keşif", V.S_KESIF, sat)
    yildizlar(c, T, YALT + YH, YH, V.S_YILDIZ)
    paragraf(c, M, YALT - 18, V.S_NOT, "AS", 10, GRI, G, 12.5)
    alt_bilgi(c, sehir, 2); c.showPage()
    c.save()
    print(f"satır yüksekliği s.2: {sat:.1f}, etkinlik: {top}")


if __name__ == "__main__":
    ciz(sys.argv[1])
