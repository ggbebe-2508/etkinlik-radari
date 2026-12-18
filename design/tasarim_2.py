"""Tasarım 2 — Kemerler. Kapaktaki yedi kemer haftanın yedi günüdür; yükseklik o günün etkinlik sayısıdır."""
import sys
from collections import Counter
from reportlab.pdfgen import canvas
from ortak import *
import ornek_veri as V

PETROL, PETROL2, PETROL3 = "#0F4350", "#1D5A68", "#4F8792"
ERIK, YOSUN, HARDAL, BALKABAGI = "#74304E", "#3F6149", "#F0B648", "#FBEFD3"
ZEMIN, BEYAZ, METIN, GRI = "#EDF2F3", "#FFFFFF", "#1B2B30", "#586A70"
M, ARA = 34, 16
KG = (W - 2 * M - ARA) / 2


def kemer(c, x, y, g, h, dolgu=None, cizgi=None, kal=1):
    """Düz tabanlı, yarım daire tepeli kemer."""
    r = g / 2
    p = c.beginPath()
    p.moveTo(x, y); p.lineTo(x, y + h - r)
    p.arcTo(x, y + h - g, x + g, y + h, startAng=180, extent=-180)
    p.lineTo(x + g, y); p.close()
    if dolgu:
        c.setFillColor(renk(dolgu))
    if cizgi:
        c.setStrokeColor(renk(cizgi)); c.setLineWidth(kal)
    c.drawPath(p, stroke=1 if cizgi else 0, fill=1 if dolgu else 0)


def gun_tasi(c, x, y, h, ust, alt, col, ycol=BEYAZ):
    kemer(c, x, y, 34, h, col)
    yaz(c, x + 17, y + 17 - (0 if len(ust) < 3 else 1), ust, "JS", 15.5 if len(ust) < 3 else 10.5, ycol, "orta")
    yaz(c, x + 17, y + 6, alt, "JM", 9, ycol, "orta")


def adlar_(k, b=12.4):
    gen = KG - 50 - en(k["fiyat"] or "Fiyat —", "JS" if k["fiyat"] else "J", 11.3) - 18
    if en(k["ad"], "JM", 11.4) <= gen:
        return [k["ad"]], sigdir(k["ad"], "JM", b, gen, 11.3)
    return satirla(k["ad"], "JM", b, gen), b


def ayrinti(k):
    z = [k["saat"]] if k["saat"] else []
    if k["bitis"]:
        z.append(k["bitis"])
    return ", ".join((z or ["Saat teyitsiz"]) + [k["yer"]])


def sutun(c, x, ust, alt, gruplar, col):
    BAS, GARA, SAT, BOS = 22, 8, 38.5, 4
    n = sum(len(g[1]) for g in gruplar)
    uz = sum(13 * (len(adlar_(k)[0]) - 1) for g in gruplar for k in g[1])
    bos = ust - alt - (len(gruplar) * BAS + (len(gruplar) - 1) * GARA + n * SAT + (n - len(gruplar)) * BOS + uz)
    if bos < 0:
        raise ValueError(f"Sütun taşıyor: {bos:.0f}")
    ek = bos / (n + 0.6 * (len(gruplar) - 1))
    yy = ust
    for gi, (ad, kay) in enumerate(gruplar):
        if gi:
            yy -= GARA + 0.6 * ek
        yaz(c, x, yy - 14, ad, "JS", 15, col)
        yy -= BAS
        for i, k in enumerate(kay):
            if i:
                yy -= BOS
            ad_, b = adlar_(k)
            h = SAT + ek + 13 * (len(ad_) - 1)
            c.setFillColor(renk(BEYAZ)); c.rect(x, yy - h, KG, h, stroke=0, fill=1)
            if k["gun"]:
                gun_tasi(c, x + 5, yy - h, min(h - 3, 39), str(k["gun"]), V.GUN[k["gun"]], col)
            else:
                gun_tasi(c, x + 5, yy - h, min(h - 3, 39), "Açık", "sergi", col)
            by = yy - (h - 13 * (len(ad_) - 1)) / 2 + 3
            for j, ln in enumerate(ad_):
                yaz(c, x + 48, by - 13 * j, ln, "JM", b, METIN)
            d = ayrinti(k)
            yaz(c, x + 48, by - 14 - 13 * (len(ad_) - 1), d, "J", sigdir(d, "J", 10.4, KG - 56, 8.9), GRI)
            f = k["fiyat"] or "Fiyat —"
            yaz(c, x + KG - 8, by, f, "JS" if k["fiyat"] else "J", 11.3, col if k["fiyat"] else GRI, "sag")
            bag(c, k["url"], x, yy - h, x + KG, yy)
            yy -= h


def zemin(c):
    c.setFillColor(renk(ZEMIN)); c.rect(0, 0, W, H, stroke=0, fill=1)


def alt_bilgi(c, s):
    yaz(c, M, 18, f"Ankara Etkinlik Radarı, {V.DONEM}", "J", 9, GRI)
    yaz(c, W / 2 + 40, 18, V.ORNEK, "J", 9, GRI, "orta")
    yaz(c, W - M, 18, f"{s} / 3", "JM", 9, GRI, "sag")


def ust_bant(c, s, alt, col, acik):
    c.setFillColor(renk(col)); c.rect(0, H - 92, W, 92, stroke=0, fill=1)
    say = Counter(k["gun"] for k in V.HEPSI if k["gun"])
    for i, (gun, _) in enumerate(V.HAFTA):  # kapaktaki kemerlerin küçük tekrarı
        kemer(c, W - M - 7 * 22 + 4 + i * 22, H - 92, 18, 24 + 50 * say[gun] / max(say.values()), acik)
    yaz(c, M, H - 52, s, "JS", 31, BEYAZ)
    yaz(c, M + 1, H - 73, alt, "J", 12.5, "#E9EEF0")


def secki(c, y0, h, ad, liste, col, acik):
    c.setFillColor(renk(col)); c.rect(M, y0, W - 2 * M, h, stroke=0, fill=1)
    yaz(c, M + 14, y0 + h - 22, ad, "JS", 15, BEYAZ)
    g = (W - 2 * M - 28 - 2 * 16) / 3
    for i, (k, neden) in enumerate(liste):
        x = M + 14 + i * (g + 16); yy = y0 + h - 42
        yaz(c, x, yy, f'{V.GUN[k["gun"]]} {k["gun"]}, {k["saat"] or "saat teyitsiz"}', "JM", 10, HARDAL)
        yy -= 15
        for ln in satirla(k["ad"], "JM", 12.6, g):
            yaz(c, x, yy, ln, "JM", 12.6, BEYAZ); yy -= 14
        yaz(c, x, yy, neden, "J", sigdir(neden, "J", 10.2, g, 8.8), "#E3EAEC")
        bag(c, k["url"], x - 4, y0 + 4, x + g + 4, y0 + h - 30)


def ciz(yol):
    c = canvas.Canvas(yol, pagesize=A4)
    c.setTitle(f"Ankara Etkinlik Radarı, {V.DONEM} (Tasarım 2)"); c.setAuthor("Etkinlik Radarı")
    # 1 — Müzik
    zemin(c)
    K = 202
    c.setFillColor(renk(PETROL)); c.rect(0, H - K, W, K, stroke=0, fill=1)
    say = Counter(k["gun"] for k in V.HEPSI if k["gun"])
    enb = max(say.values())
    g, bosl = 39, 5
    x0 = W - M - 7 * g - 6 * bosl
    for i, (gun, ad) in enumerate(V.HAFTA):
        h = 60 + 116 * say[gun] / enb
        x = x0 + i * (g + bosl)
        hs = i < 2
        kemer(c, x, H - K, g, h, HARDAL if hs else PETROL2)
        for j in (4.5, 9):
            kemer(c, x + j, H - K, g - 2 * j, h - j, None, "#D89A28" if hs else PETROL3, 0.7)
        col = PETROL if hs else BEYAZ
        yaz(c, x + g / 2, H - K + 24, str(say[gun]), "JS", 17, col, "orta")
        yaz(c, x + g / 2, H - K + 10, ad, "JM", 9.5, col, "orta")
    yaz(c, M, H - 62, "Bu hafta", "J", 25, BEYAZ)
    yaz(c, M - 2, H - 108, "Ankara", "JS", 50, BEYAZ)
    yaz(c, M, H - 138, V.DONEM, "JM", 16, HARDAL)
    yaz(c, M, H - K + 24, "Kemerler, her gün başlayan", "J", 11, "#C9DADE")
    yaz(c, M, H - K + 10, "etkinlik sayısını gösterir", "J", 11, "#C9DADE")
    ALT = 137
    sutun(c, M, H - K - 12, ALT, [("Pop, rock, alternatif", V.POP), ("Türk müziği", V.TURK)], PETROL)
    sutun(c, M + KG + ARA, H - K - 12, ALT, [("Klasik, caz ve dünya", V.KLASIK)], PETROL)
    secki(c, 34, 94, "Hafta sonunun üç seçimi", V.SECIM, PETROL, PETROL2)
    alt_bilgi(c, 1); c.showPage()
    # 2 — Sahne
    zemin(c)
    ust_bant(c, "Perde, ritim, kahkaha", "Tiyatro, dans, komedi ve çocuk oyunları", ERIK, "#8C4867")
    sutun(c, M, H - 106, ALT, [("Tiyatro", V.TIYATRO)], ERIK)
    sutun(c, M + KG + ARA, H - 106, ALT, [("Opera, bale, dans", V.BALE), ("Stand-up", V.KOMEDI), ("Çocuk ve aile", V.COCUK)], ERIK)
    secki(c, 34, 94, "Kısa liste", V.KISA, ERIK, None)
    alt_bilgi(c, 2); c.showPage()
    # 3 — Keşif ve Yıldızlar
    zemin(c)
    ust_bant(c, "Keşfet, üret, gez", "Atölyeler, söyleşiler ve sergiler", YOSUN, "#587A62")
    sutun(c, M, H - 106, 478, [("Atölye, söyleşi, pazar", V.ATOLYE)], YOSUN)
    sutun(c, M + KG + ARA, H - 106, 478, [("Sergiler", V.SERGI)], YOSUN)
    Y0, YH = 172, 292
    c.setFillColor(renk(HARDAL)); c.rect(0, Y0, W, YH, stroke=0, fill=1)
    yaz(c, M, Y0 + YH - 36, "Yıldızlar", "JS", 27, PETROL)
    yaz(c, M + 128, Y0 + YH - 36, "Büyük isimler ve erken bilet alarmı", "JM", 12.5, PETROL)
    sh = 66
    for i, k in enumerate(V.YILDIZ):
        x = M + (i % 2) * (KG + ARA)
        yy = Y0 + YH - 52 - (i // 2) * (sh + 6)
        c.setFillColor(renk(BALKABAGI)); c.rect(x, yy - sh, KG, sh, stroke=0, fill=1)
        gun, ay = k["tarih"].split(",")[0].split(" ")
        kemer(c, x + 7, yy - sh, 44, sh - 7, PETROL)
        yaz(c, x + 29, yy - sh + 24, gun, "JS", 19 if len(gun) < 3 else 13.5, BEYAZ, "orta")
        yaz(c, x + 29, yy - sh + 10, ay, "JM", 10, BEYAZ, "orta")
        ad = satirla(k["ad"], "JS", 14, KG - 66)
        ty = yy - 21
        for ln in ad:
            yaz(c, x + 60, ty, ln, "JS", 14, METIN); ty -= 15
        saat = k["tarih"].split(", ")[1] + ", " if ", " in k["tarih"] else ""
        d = f'{saat}{k["yer"]}, satışta'
        yaz(c, x + 60, yy - sh + 10, d, "J", sigdir(d, "J", 10.4, KG - 76 - en(k["fiyat"], "JS", 11.3), 9), "#4E5344")
        yaz(c, x + KG - 8, yy - sh + 10, k["fiyat"], "JS", 11.3, PETROL, "sag")
        bag(c, k["url"], x, yy - sh, x + KG, yy)
    yaz(c, M, Y0 + 12, "Geçen haftanın kaydı olmadığı için yeni duyuru karşılaştırması yapılamadı.", "J", 10, PETROL)
    yaz(c, M, 148, "Bu hafta 0 ₺", "JS", 15, YOSUN)
    yy = 130
    for k in (k for k in V.HEPSI if k["fiyat"] == "Ücretsiz"):
        yaz(c, M, yy, k["ad"], "JM", sigdir(k["ad"], "JM", 11, KG, 9.5), METIN)
        yaz(c, M, yy - 12.5, f'{k["bitis"]}, {k["yer"].split(",")[0]}', "J", 10, GRI)
        bag(c, k["url"], M, yy - 16, M + KG, yy + 11); yy -= 30
    yaz(c, M + KG + ARA, 148, "Araştırma notu", "JS", 15, YOSUN)
    paragraf(c, M + KG + ARA, 130, V.NOT, "J", 9.8, GRI, KG, 12.4)
    alt_bilgi(c, 3); c.showPage()
    c.save()


ciz(sys.argv[1])
