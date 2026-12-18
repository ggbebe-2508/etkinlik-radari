"""Tasarım 1 — Konser programı. Kapaktaki koltuk planında yanan her koltuk haftanın bir etkinliğidir."""
import math, random, sys
from reportlab.pdfgen import canvas
from ortak import *
import ornek_veri as V

MOR, MOR2, PIRINC, TAS, ACIK, METIN, GRI, CIZGI = ("#3A2142", "#5A3D62", "#C9A25B", "#E9DEE4", "#FFFFFF", "#2A2230", "#6A6070", "#D8CED6")
KOYU_PIRINC = "#8A6420"
M, ARA = 40, 28
KG = (W - 2 * M - ARA) / 2


def koltuklar(c, cx, cy, r0, r1, adim, yanan, bos, isik, a0=14, a1=166, nokta=3.1, aralik=10.5):
    yer = []
    r = r0
    while r <= r1:
        n = int(math.radians(a1 - a0) * r / aralik)
        for i in range(n + 1):
            a = a0 + (a1 - a0) * i / n
            if abs(a - 62) * math.radians(1) * r < 7 or abs(a - 118) * math.radians(1) * r < 7:
                continue  # koridorlar
            yer.append((cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a))))
        r += adim
    gorunen = [p for p in yer if 12 < p[0] < W - 12]
    sec = set(random.Random(19).sample(range(len(gorunen)), yanan))
    for i, (x, y) in enumerate(gorunen):
        c.setFillColor(renk(isik if i in sec else bos))
        c.circle(x, y, nokta * (1.18 if i in sec else 1), stroke=0, fill=1)


def ad_satirlari(k):
    """Başlık tek satıra sığmazsa ikiye bölünür; hiçbir başlık kısaltılmaz."""
    gen = KG - 40 - en(k["fiyat"] or "Fiyat —", "ASB" if k["fiyat"] else "AS", 11.8) - 7
    if en(k["ad"], "ASB", 11.8) <= gen:
        return [k["ad"]], sigdir(k["ad"], "ASB", 13, gen, 11.7)
    return satirla(k["ad"], "ASB", 13, gen), 13


def baslik(c, x, y, s, gen, col=MOR):
    yaz(c, x, y, s, "Mar", 17, col)
    c.setStrokeColor(renk(PIRINC)); c.setLineWidth(1)
    c.line(x, y - 8, x + gen, y - 8)


def fiyat_yaz(c, x, y, k, b=11.8):
    f = k["fiyat"] or "Fiyat —"
    yaz(c, x, y, f, "ASB" if k["fiyat"] else "AS", b, (KOYU_PIRINC if f == "Ücretsiz" else MOR) if k["fiyat"] else GRI, "sag")
    return en(f, "ASB", b)


def alt_satir(k):
    ilk = k["saat"] or (None if k["gun"] is None or k["bitis"] else "Saat teyitsiz")
    return ", ".join(p for p in (k["bitis"] if not (k["saat"] and k["bitis"]) else f'{k["saat"]}, {k["bitis"]}', ilk if not k["bitis"] else None) if p), k["yer"]


def sutun(c, x, ust, alt, gruplar, esnek_enfazla=14):
    """Grupları sütuna yerleştir; kalan boşluğu satırlara eşit dağıt."""
    BAS, GARA, SAT = 27, 15, 32.5
    n = sum(len(g[1]) for g in gruplar)
    gerek = len(gruplar) * BAS + (len(gruplar) - 1) * GARA + n * SAT + sum(13 * (len(ad_satirlari(k)[0]) - 1) for g in gruplar for k in g[1])
    bos = ust - alt - gerek
    if bos < 0:
        raise ValueError(f"Sütun taşıyor: {bos:.0f}")
    ek = min(esnek_enfazla, bos / (n + 0.8 * (len(gruplar) - 1) + 0.001))
    yy = ust
    for gi, (ad, kay) in enumerate(gruplar):
        if gi:
            yy -= GARA + 0.8 * ek
        baslik(c, x, yy - 13, ad, KG)
        yy -= BAS
        onceki = "yok"
        for i, k in enumerate(kay):
            adlar, b = ad_satirlari(k)
            h = SAT + ek + 13 * (len(adlar) - 1)
            if i:
                c.setStrokeColor(renk(CIZGI)); c.setLineWidth(0.5)
                c.line(x + (40 if k["gun"] == onceki else 0), yy, x + KG, yy)
            orta = yy - (SAT + ek) / 2
            if k["gun"] != onceki:
                if k["gun"]:
                    yaz(c, x, orta - 2, str(k["gun"]), "Mar", 21, MOR)
                    yaz(c, x + 0.5, orta - 13, V.GUN[k["gun"]], "ASM", 9.5, GRI)
                else:
                    yaz(c, x, orta + 2.5, "Sürüyor", "ASM", 9.5, GRI)
            onceki = k["gun"]
            fiyat_yaz(c, x + KG, orta + 2.5, k)
            for j, ln in enumerate(adlar):
                yaz(c, x + 40, orta + 2.5 - 13 * j, ln, "ASB", b, METIN)
            z, yer = alt_satir(k)
            d = f"{z}, {yer}" if z else yer
            yaz(c, x + 40, orta - 11 - 13 * (len(adlar) - 1), d, "AS", sigdir(d, "AS", 11, KG - 40, 9.4), GRI)
            bag(c, k["url"], x, yy - h, x + KG, yy)
            yy -= h
    return yy


def alt_bilgi(c, s):
    yaz(c, M, 22, f"Ankara Etkinlik Radarı, {V.DONEM}", "AS", 9, GRI)
    yaz(c, W / 2 + 40, 22, V.ORNEK, "AS", 9, GRI, "orta")
    yaz(c, W - M, 22, f"{s} / 3", "ASM", 9, GRI, "sag")


def secki(c, y0, h, ad, liste):
    c.setFillColor(renk(TAS)); c.rect(0, y0, W, h, stroke=0, fill=1)
    yaz(c, M, y0 + h - 25, ad, "Mar", 17, MOR)
    g = (W - 2 * M - 2 * 20) / 3
    for i, (k, neden) in enumerate(liste):
        x = M + i * (g + 20)
        yy = y0 + h - 47
        yaz(c, x, yy, f'{V.GUN[k["gun"]]} {k["gun"]}, {k["saat"] or "saat teyitsiz"}', "ASM", 10, KOYU_PIRINC)
        yy -= 15
        for ln in satirla(k["ad"], "ASB", 13, g):
            yaz(c, x, yy, ln, "ASB", 13, METIN); yy -= 14.5
        yaz(c, x, yy, neden, "AS", sigdir(neden, "AS", 10.3, g, 9), GRI)
        bag(c, k["url"], x - 4, y0 + 6, x + g + 4, y0 + h - 34)


def ust_baslik(c, s, alt):
    c.saveState()
    p = c.beginPath(); p.rect(0, H - 104, W, 104); c.clipPath(p, stroke=0, fill=0)
    koltuklar(c, W - 120, H - 118, 34, 118, 14, 9, TAS, PIRINC, nokta=2.7, aralik=10)
    c.restoreState()
    yaz(c, M, H - 62, s, "Mar", 33, MOR)
    yaz(c, M + 1, H - 83, alt, "AS", 12, GRI)


def ciz(yol):
    c = canvas.Canvas(yol, pagesize=A4)
    c.setTitle(f"Ankara Etkinlik Radarı, {V.DONEM} (Tasarım 1)"); c.setAuthor("Etkinlik Radarı")
    # 1 — Müzik
    K = 232
    c.setFillColor(renk(MOR)); c.rect(0, H - K, W, K, stroke=0, fill=1)
    c.saveState(); p = c.beginPath(); p.rect(0, H - K, W, K); c.clipPath(p, stroke=0, fill=0)
    koltuklar(c, W - 168, H - K - 6, 46, 226, 15, len(V.HEPSI), MOR2, PIRINC)
    c.restoreState()
    c.setFillColor(renk(MOR))
    yaz(c, M, H - 92, "Bu hafta", "Mar", 47, ACIK)
    yaz(c, M, H - 142, "Ankara", "Mar", 47, ACIK)
    yaz(c, M + 1, H - 176, V.DONEM, "Mar", 17, PIRINC)
    yaz(c, M + 1, H - 203, f"Yanan her koltuk bir etkinlik: bu hafta {len(V.HEPSI)}", "AS", 12, "#D9CBDD")
    ALT = 152
    sutun(c, M, H - K - 22, ALT, [("Pop, rock, alternatif", V.POP), ("Türk müziği", V.TURK)])
    sutun(c, M + KG + ARA, H - K - 22, ALT, [("Klasik, caz ve dünya", V.KLASIK)], 99)
    secki(c, 42, 98, "Hafta sonunun üç seçimi", V.SECIM)
    alt_bilgi(c, 1); c.showPage()
    # 2 — Sahne
    ust_baslik(c, "Perde, ritim, kahkaha", "Tiyatro, dans, komedi ve çocuk oyunları")
    sutun(c, M, H - 122, ALT + 6, [("Tiyatro", V.TIYATRO)], 99)
    sutun(c, M + KG + ARA, H - 122, ALT + 6, [("Opera, bale, dans", V.BALE), ("Stand-up", V.KOMEDI), ("Çocuk ve aile", V.COCUK)], 99)
    secki(c, 42, 98, "Kısa liste", V.KISA)
    alt_bilgi(c, 2); c.showPage()
    # 3 — Keşif ve Yıldızlar
    ust_baslik(c, "Keşfet, üret, gez", "Atölyeler, söyleşiler ve sergiler")
    sutun(c, M, H - 122, 520, [("Atölye, söyleşi, pazar", V.ATOLYE)], 99)
    sutun(c, M + KG + ARA, H - 122, 520, [("Sergiler", V.SERGI)], 99)
    Y0, YH = 178, 318
    c.setFillColor(renk(MOR)); c.rect(0, Y0, W, YH, stroke=0, fill=1)
    yaz(c, M, Y0 + YH - 42, "Yıldızlar", "Mar", 30, PIRINC)
    yaz(c, M + 132, Y0 + YH - 42, "Büyük isimler ve erken bilet alarmı", "AS", 12.5, "#E6DBE8")
    sh = 74
    for i, k in enumerate(V.YILDIZ):
        x = M + (i % 2) * (KG + ARA)
        yy = Y0 + YH - 62 - (i // 2) * sh
        c.setStrokeColor(renk(PIRINC)); c.setLineWidth(0.8); c.line(x, yy, x + KG, yy)
        yaz(c, x, yy - 19, k["tarih"], "ASM", 11, PIRINC)
        yaz(c, x + KG, yy - 19, k["fiyat"], "ASB", 11.5, ACIK, "sag")
        yaz(c, x, yy - 38, k["ad"], "Mar", sigdir(k["ad"], "Mar", 16.5, KG, 13), ACIK)
        yaz(c, x, yy - 53, f'{k["yer"]}, satışta', "AS", 10.5, "#D9CBDD")
        bag(c, k["url"], x, yy - sh, x + KG, yy)
    yaz(c, M, Y0 + 13, "Geçen haftanın kaydı olmadığı için yeni duyuru karşılaştırması yapılamadı.", "AS", 10, "#D9CBDD")
    # 0 ₺ ve not
    ucretsiz = [k for k in V.HEPSI if k["fiyat"] == "Ücretsiz"]
    yaz(c, M, 152, "Bu hafta 0 ₺", "Mar", 17, MOR)
    yy = 134
    for k in ucretsiz:
        yaz(c, M, yy, k["ad"], "ASB", sigdir(k["ad"], "ASB", 11, KG, 9.5), METIN)
        yaz(c, M, yy - 12, f'{k["bitis"]}, {k["yer"].split(",")[0]}', "AS", 10, GRI)
        bag(c, k["url"], M, yy - 16, M + KG, yy + 11); yy -= 29
    yaz(c, M + KG + ARA, 152, "Araştırma notu", "Mar", 17, MOR)
    paragraf(c, M + KG + ARA, 134, V.NOT, "AS", 10, GRI, KG, 12.6)
    alt_bilgi(c, 3); c.showPage()
    c.save()


ciz(sys.argv[1])
