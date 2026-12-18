"""İki tasarımın ortak çizim yardımcıları."""
import os
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

W, H = A4
F = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "fonts")
for ad, dosya in dict(Mar="Marcellus_400Regular", AS="RadarSans_400Regular", ASM="RadarSans_500Medium",
                      ASB="RadarSans_700Bold", J="Jost_400Regular", JM="Jost_500Medium", JS="Jost_600SemiBold").items():
    pdfmetrics.registerFont(TTFont(ad, f"{F}/{dosya}.ttf"))
YEDEK = {"J": "AS", "JM": "ASM", "JS": "ASB", "Mar": "AS"}  # ₺ simgesi olmayan yazı tipleri için
_c = {}


def renk(h):
    return _c.setdefault(h, HexColor(h))


LIRA = 1.22  # ₺ simgesi rakamlardan küçük çizilmiş; görünür boya getirilir


def _parca(s, font, b):
    """Metni (parça, yazı tipi, punto) dizisine böl; ₺ her zaman Radar Sans ile yazılır."""
    out = []
    for i, p in enumerate(s.split("₺")):
        if i:
            out.append(("₺", YEDEK.get(font, font), b * LIRA))
        if p:
            out.append((p, font, b))
    return out


SIFIR = 0.80  # Marcellus'un O harfine benzeyen sıfırı daraltılır


def _olc(p, f, b):
    g = pdfmetrics.stringWidth(p, f, b)
    return g - (1 - SIFIR) * p.count("0") * pdfmetrics.stringWidth("0", f, b) if f == "Mar" else g


def en(s, font, b):
    return sum(_olc(p, f, pb) for p, f, pb in _parca(s, font, b))


def yaz(c, x, y, s, font, b, col, hiza="sol"):
    g = en(s, font, b)
    x = x - g if hiza == "sag" else x - g / 2 if hiza == "orta" else x
    c.setFillColor(renk(col))
    for p, f, pb in _parca(s, font, b):
        o = c.beginText(x, y)
        o.setFont(f, pb)
        for j, q in enumerate(p.split("0") if f == "Mar" else [p]):
            if j:
                o.setHorizScale(100 * SIFIR)
                o.textOut("0")
                o.setHorizScale(100)
            if q:
                o.textOut(q)
        c.drawText(o)
        x += _olc(p, f, pb)
    return g


def satirla(s, font, b, gen):
    out, cur = [], ""
    for k in s.split():
        d = (cur + " " + k).strip()
        if cur and en(d, font, b) > gen:
            out.append(cur)
            cur = k
        else:
            cur = d
    return out + [cur]


def sigdir(s, font, b, gen, enaz):
    """Tek satıra sığana dek en fazla `enaz` puntoya kadar küçült; sığmazsa hata ver."""
    while en(s, font, b) > gen:
        b -= 0.1
        if b < enaz:
            raise ValueError(f"Sığmıyor: {s}")
    return b


def paragraf(c, x, y, s, font, b, col, gen, ara):
    for ln in satirla(s, font, b, gen):
        yaz(c, x, y, ln, font, b, col)
        y -= ara
    return y


def bag(c, url, x0, y0, x1, y1):
    c.linkURL(url, (x0, y0, x1, y1), relative=0, thickness=0)
