"""Takvim örneği için veri: 18–31 Aralık 2026 ve erken duyurular.

18.12.2026'da liste sayfalarından alındı; tek tek doğrulanmadı. Gerçek sistemde etkinlikler.json'u haftalık program yazar.
Satır: gün | saat | tür | ad | yer | fiyat | bağlantı      (tür: k konser, s sahne, f sinema, g sergi ve sanat)
"""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "design"))
import ornek_veri as V

KB = "https://konserbilet.com/etkinlikler/"
OG = "https://www.oggusto.com/etkinlik-rehberi/"
BP = "https://www.beyazperde.com/filmler/"
ANKARA = f"""
18|21.00|k|Cem Adrian|Jolly Joker|₺2.280+|{KB}cem-adrian-jolly-joker-ankara-2026-12-18-biletix
18|21.00|k|Gökhan Tepe|Congresium|₺502+|{KB}gokhan-tepe-congresium-ankara-2026-12-18-biletix
19|21.00|k|Berkay|Jolly Joker|₺1.710+|{KB}berkay-jolly-joker-ankara-2026-12-19-biletix
19|21.00|k|Gaye Su Akyol|Holly Stone|₺1.350+|{KB}gaye-su-akyol-konseri-holly-stone-performance-hall-ankara-2026-12-19-bubilet
19|22.00|k|Ceylan Ertem|SoldOut|₺799+|{KB}ceylan-ertem-soldout-ankara-2026-12-19-biletix
20|20.00|k|Dolu Kadehi Ters Tut|Jolly Joker|₺1.710+|{KB}dolu-kadehi-ters-tut-jolly-joker-ankara-2026-12-20-biletix
20|21.00|k|Son Uçurtma: 10. Yıl|IF Tepe Prime|₺275+|{KB}son-ucurtma-10-yil-konseri-if-performance-hall-tepe-prime-2026-12-20-biletix
23|21.45|k|Emre Nalbantoğlu|IF Performance Hall|₺599+|{KB}emre-nalbantoglu-if-performance-hall-2026-12-23-biletix
24|20.30|k|Gökhan Türkmen|Nazım Hikmet KM|₺3.000+|{KB}gokhan-turkmen-yenimahalle-nazim-hikmet-km-genco-erkal-sahnesi-2026-12-24-bubilet-bubilet-id-245690
24|21.00|k|Mert Demir|Congresium|₺900+|{KB}mert-demir-congresium-ankara-2026-12-24-biletix
25|20.00|k|Büyük Ev Ablukada Akustik|MEB Şura Salonu|₺1.750+|{KB}buyuk-ev-ablukada-akustik-meb-sura-salonu-2026-12-25-bubilet
25|21.00|k|Ezginin Günlüğü|Kulüp Müjgan|₺548+|{KB}ezginin-gunlugu-kulup-mujgan-ankara-2026-12-25-biletinial
26|20.30|k|Musa Göçmen Senfoni: Yeni Yıl|Musa Göçmen Konser Salonu|₺1.100+|{KB}musa-gocmen-senfoni-orkestrasi-yeni-yil-konseri-musa-gocmen-senfoni-orkestrasi-konser-salonu-2026-12-26-passo
26|21.00|k|Yüzyüzeyken Konuşuruz|Jolly Joker|₺998+|{KB}yuzyuzeyken-konusuruz-jolly-joker-ankara-2026-12-26-biletix
26|21.00|k|Marsis|Holly Stone|₺600+|{KB}marsis-konseri-holly-stone-performance-hall-ankara-2026-12-26-bubilet
27|20.00|k|Atatürk’ün İzinde|CSO Ada||{KB}ataturkun-izinde-cso-ada-ankara-bankkart-mavi-salon-2026-12-27-biletinial
28|20.00|k|Hans Zimmer’in Müziği: Lords of the Sound|MEB Şura Salonu|₺1.580+|{KB}zimmerin-muzigi-lords-of-the-sound-meb-sura-salonu-2026-12-28-bubilet
29|20.00|k|Yeni Yıl Konseri|CSO Ada||{KB}yeni-yil-konseri-cso-ada-ankara-bankkart-mavi-salon-2026-12-29-biletinial
31|21.00|k|Redd: Yılbaşı Özel|Jolly Joker|₺1.425+|{KB}redd-yilbasi-ozel-jolly-joker-ankara-2026-12-31-biletix
19|20.30|s|Soyka: Benim Hikayem|Tatbikat Sahnesi|₺900+|{V.BN}tiyatro/soyka-benim-hikayem
18||f|Dune, Avengers ve Her Defa vizyona giriyor|Ankara sinemaları||https://www.fragman.net/bu-hafta-vizyona-giren-filmler-18-aralik-2026.html
20|10.00|f|Japon Filmleri Festivali, son gün|Kült Kavaklıdere|Ücretsiz|{V.BN}mekan/kavaklidere-sinemasi-klt
25||f|Rafadan Tayfa: Gordion vizyona giriyor|Ankara sinemaları||https://boxofficeturkiye.com/haber/aralik-2026-vizyon-filmleri-ayin-one-cikan-14-filmi--8322
20||g|Inside Out, son gün|CerModern||https://www.cermodern.org/sinasi-bozatli-inside-out
25||g|Okan Koparan sergisi, son gün|Fikret Otyam SM|Ücretsiz|{V.CK}okan-koparan-bir-kiyi-gezintisi
26||g|Gönül Bağı, son gün|Galeri Nev||https://galerinev.art/tr/gonul-bagi
"""
ISTANBUL = f"""
18|20.30|s|Fındıkkıran: Imperial Russian Ballet|Lütfi Kırdar||{OG}the-imperial-russian-ballet-company-the-nutcracker-findikkiran-balesi
18|20.30|s|Sevgili Arsız Ölüm: Dirmit|Moda Sahnesi||https://onedio.com/haber/14-20-aralik-istanbul-tiyatro-rehberi-bu-hafta-izleyebileceginiz-10-oyun-1402304
18|21.00|k|Ebru Gündeş|Volkswagen Arena|₺990+|{KB}ebru-gundes-beraber-soyluyoruz-volkswagen-arena-2026-12-18-biletix
18|21.00|k|Jakuzi|Blind İstanbul||{OG}jakuzi
18|19.00|g|Bir Yerin Resmi: atölye|Pera Müzesi||https://peramuzesi.org.tr/pera-ogrenme/atolye/bir-yerin-resmi/8296
18||f|Dune, Avengers ve Her Defa vizyona giriyor|İstanbul sinemaları||https://www.fragman.net/bu-hafta-vizyona-giren-filmler-18-aralik-2026.html
19|20.30|k|Resa Saffa Park|Zorlu PSM %100 Studio|₺1.165+|https://organizone.com.tr/mekan/zorlu-psm-100-studio-istanbul-avrupa
19|21.00|k|Yıldız Tilbe|Jolly Joker Vadistanbul|₺2.280+|{KB}yildiz-tilbe-jolly-joker-vadistanbul-2026-12-19-biletix
19|22.00|k|Cem Adrian|IF Beşiktaş|₺1.100+|{KB}cem-adrian-konseri-if-performance-hall-besiktas-2026-12-19-bubilet
19|16.00 ve 20.30|s|Sevgili Arsız Ölüm: Dirmit|Moda Sahnesi||https://onedio.com/haber/14-20-aralik-istanbul-tiyatro-rehberi-bu-hafta-izleyebileceginiz-10-oyun-1402304
19|20.30|s|Meçhul Paşa|Kadıköy Eğitim Sahnesi||https://onedio.com/haber/14-20-aralik-istanbul-tiyatro-rehberi-bu-hafta-izleyebileceginiz-10-oyun-1402304
19|13.30|g|Dalí’den ilham alan atölyeler|İBB Dijital Deneyim Merkezi||{OG}cocuklar-ve-yetiskinler-icin-daliden-ilham-alan-atolyeler
20|17.00|k|Bergüzar Korel|Palladium Ataşehir|Ücretsiz|{KB}berguzar-korel-konseri-palladium-atasehir-kure-dis-alani-2026-12-20-ucretsiz
20|21.00|k|Duman|Volkswagen Arena|₺1.300+|{KB}duman-volkswagen-arena-2026-12-20-bubilet
20|21.00|k|Evgeny Grinko|Maximum Uniq Hall|₺1.393+|{KB}evgeny-grinko-maximum-uniq-hall-2026-12-20-biletix
20|18.00|s|Cimri|Fişekhane||https://onedio.com/haber/14-20-aralik-istanbul-tiyatro-rehberi-bu-hafta-izleyebileceginiz-10-oyun-1402304
20|19.30|s|Amadeus: Veda|Zorlu PSM|₺1.995+|https://biletsirasi.com/mekan/zorlu-psm-turkcell-sahnesi
20||f|Dekalog gösterimi|Atlas Sineması||https://jollin.com.tr/othoncinema/
21|19.30|s|Paris! The Show|Zorlu PSM|₺950+|{KB}paris-the-show-turkcell-sahnesi-2026-12-21-biletinial
21|20.30|s|Nezihe Meriç: Yaşamak Denince|İş Sanat||{OG}nezihe-meric-hikaye-dinletisi-yasamak-denince-is-sanat
21|20.30|k|Nurettin Rençber|MOİ Sahne|₺1.150+|{KB}nurettin-rencber-mall-of-istanbul-moi-sahne-2026-12-21-biletix
22|20.00|k|Pelin Halkacı Akın ve İris Şentürker|CRR|₺66+|{KB}pelin-halkaci-akin-and-iris-senturker-crr-concert-hall-2026-12-22-biletix
22|20.00|s|Kanlı Nigar Müzikali|Bostancı Gösteri Merkezi||{OG}kanli-nigar-muzikali-tiyatro
22|20.30|s|Bir Aile Provası|Zorlu PSM Platinum||{OG}bir-aile-provasi
23|21.00|k|Simge Akustik|Anadolu Auditorium|₺1.644+|{KB}simge-sagin-konseri-asim-kocabiyik-anadolu-auditorium-2026-12-23-bubilet
23|20.00|k|BaBa ZuLa|Forsa PSM||{KB}baba-zula-forsa-performans-sanatlari-merkezi-2026-12-23-biletinial
23|20.30|s|Aksak Deliryum|Alan Kadıköy||{OG}aksak-deliryum
23|20.30|s|Sanatçısı Belirsiz İvi Buradaydı|Arter||{OG}sanatcisi-belirsizivi-buradaydi
24|21.30|k|Şebnem Ferah|Volkswagen Arena|₺1.550+|{KB}sebnem-ferah-volkswagen-arena-2026-12-24-biletix
24|20.00|s|Fındıkkıran: State Ballet of Georgia|Zorlu PSM|₺995+|https://biletsirasi.com/mekan/zorlu-psm-turkcell-sahnesi
25|21.00|k|Mabel Matiz|Ülker Spor ve Etkinlik Salonu|₺1.750+|{KB}mabel-matiz-ulker-spor-ve-etkinlik-salonu-2026-12-25-biletix
25|21.00|k|Kıraç|Jolly Joker Atakent|₺2.850+|{KB}kirac-jolly-joker-atakent-tema-2026-12-25-biletix
25|20.30|s|Kapıyı Açma|Trump Sahne||{OG}kapiyi-acma-tiyatro-oyunu
25|20.30|s|Bir Kadının Kavgaları ve Dönüşümleri|Moda Sahnesi||https://onedio.com/haber/aralik-2026-istanbul-tiyatro-rehberi-bu-ay-izleyebileceginiz-15-oyun-1399402
25||f|Rafadan Tayfa: Gordion vizyona giriyor|İstanbul sinemaları||https://boxofficeturkiye.com/haber/aralik-2026-vizyon-filmleri-ayin-one-cikan-14-filmi--8322
26|21.00|k|Fazıl Say: Yıl Sonu Konseri|Volkswagen Arena|₺1.100+|{KB}fazil-say-geleneksel-yil-sonu-konseri-volkswagen-arena-2026-12-26-biletix
26|21.00|k|Pinhani|IF Beşiktaş|₺2.000+|{KB}pinhani-konseri-if-performance-hall-besiktas-2026-12-26-bubilet-bubilet-id-276202
26|20.30|s|12 Numaralı Adam|Kadıköy Eğitim Sahnesi||{OG}12-numarali-adam
27|15.30|k|Türk Müziği: Yeni Yıl Konseri|Pera Müzesi||https://peramuzesi.org.tr/etkinlik/turk-muzigi-konserleri-yeni-yil-konseri/7756
27|20.30|k|Can Kazaz|Bova Sahne|₺900+|{KB}can-kazaz-konseri-bova-sahne-2026-12-27-bubilet
27|13.00|s|Küçük Prens Çocuk Operası|Süreyya Operası||{OG}kucuk-prens-muzikali-cocuk
27||g|Yoko Ono: İçses ve İçyapı, son gün|Sakıp Sabancı Müzesi||https://www.sakipsabancimuzesi.org/sergiler-ve-etkinlikler/sergi/78
28|20.30|k|Parlayan Yıldızlar|İş Sanat|Ücretsiz|{OG}parlayan-yildizlar
28|20.30|s|Dorian Gray’in Portresi|Zorlu PSM Platinum||{OG}dorian-grayin-portresi
29|20.30|s|Dorian Gray’in Portresi|Zorlu PSM Platinum||{OG}dorian-grayin-portresi
29|20.00|k|Şeb-i Arûs: Mevlevi Ayini|AKM Opera Salonu||{KB}seb-i-arusmuhayyer-sunbule-mevlevi-ayin-i-serifi-turk-telekom-opera-salonu-2026-12-29-biletinial
30|21.00|k|Kenan Doğulu: Symphonity|Zorlu PSM|₺3.500+|{KB}kenan-dogulu-symphonity-zorlu-psm-turkcell-sahnesi-2026-12-30-biletix
30|20.30|k|Nancy Ajram|Ora Arena|₺1.452+|{KB}nancy-ajram-live-in-istanbul-ora-arena-2026-12-30-biletix
30|20.00|k|TRT Hafif Müzik ve Caz Orkestrası|AKM||{KB}trt-istanbul-radyosu-hafif-muzik-ve-caz-orkestrasi-konseri-akm-tiyatro-salonu-2026-12-30-biletinial
31|19.00|k|Zeynep Bastık ile Yılbaşı|The Grand Tarabya|₺33.000+|{KB}zeynep-bastik-ile-yilbasi-gecesi-gala-yemegi-the-grand-tarabya-2026-12-31-biletix
"""
IM = "https://www.istanbulmodern.org/sergi/"
SUREN = [  # ay boyunca: (şehir, tür, ad, yer, son, fiyat, bağlantı)
    ("ankara", "g", "Botanica: Anadolu’nun Bitkileri", "Erimtan Müzesi", "10 Ocak’a kadar", "", "https://erimtanmuseum.org/tr/sureli-sergiler"),
    ("ankara", "g", "BRHD 56. Yıl Büyük Sergisi", "Çağdaş Sanatlar Merkezi", "10 Ocak’a kadar", "Ücretsiz", V.CK + "brhd-56-yil-buyuk-sergisi"),
    ("ankara", "g", "Sonsuzun Küçük Halleri", "Anna Laudel", "23 Ocak’a kadar", "", "https://annalaudel.gallery/exhibitions/tugce-dirilittle-pieces-of-infinity-november-27-2026-january-23-2027ankara/"),
    ("ankara", "g", "Bir Şehir Kurmak: Ankara 1923–1933", "Çağdaş Sanatlar Merkezi", "28 Şubat’a kadar", "", V.SERGI[3]["url"]),
    ("ankara", "g", "Petrikor", "Müze Evliyagil", "11 Temmuz’a kadar", "", "https://www.muzeevliyagil.com/"),
    ("istanbul", "g", "Frank Bowling: Yaratım ve Yıkım", "Pera Müzesi", "31 Ocak’a kadar", "", "https://www.peramuzesi.org.tr/sergi/frank-bowling-yaratim-ve-yikim/1323"),
    ("istanbul", "g", "Denizaşırı: Özer Kabaş ve Zamanları", "Salt Beyoğlu", "14 Mart’a kadar", "", "https://saltonline.org/tr/sergi-denizasiri-ozer-kabas-ve-zamanlari-3085"),
    ("istanbul", "g", "Ara Güler: Master of Leica", "Ara Güler Müzesi", "18 Nisan’a kadar", "", "https://www.aragulermuzesi.com/tr/sergiler/master-of-leica"),
    ("istanbul", "g", "Jawshing Arthur Liou: Kora", "Arter", "15 Mayıs’a kadar", "", "https://www.arter.org.tr/sergi/jawshing-arthur-liou-kora/22525"),
    ("istanbul", "g", "Akıp Giden Şehir", "İstanbul Modern", "27 Haziran’a kadar", "", IM + "akip-giden-sehir"),
]
for s in ("ankara", "istanbul"):
    SUREN += [(s, "f", "Dune: Çöl Gezegeni Bölüm Üç", "Bilim kurgu", "Vizyonda", "", BP + "film-324508/"),
              (s, "f", "Avengers: Doomsday", "Aksiyon", "Vizyonda", "", BP + "film-269068/"),
              (s, "f", "Her Defa", "Dram", "Vizyonda", "", "https://televizyongazetesi.com/18-aralik-2026-cuma-sinema-vizyonu-filmleri/266353")]

out = []
def ekle(sehir, tarih, saat, tur, ad, yer, fiyat, url):
    out.append(dict(sehir=sehir, tarih=tarih, saat=saat or "", tur=tur, ad=ad, yer=yer, fiyat=fiyat or "", url=url))

for sehir, metin in (("ankara", ANKARA), ("istanbul", ISTANBUL)):
    for ln in metin.strip().splitlines():
        g, saat, tur, ad, yer, fiyat, url = ln.split("|")
        ekle(sehir, f"2026-12-{g}", saat, tur, ad, yer, fiyat, url)
# PDF örneğindeki Ankara kayıtları (yukarıda olanlar atlanır)
var = {(x["tarih"], x["ad"]) for x in out}
for tur, liste in (("k", V.POP[2:3] + V.TURK + V.KLASIK), ("s", V.TIYATRO + V.BALE + V.KOMEDI + V.COCUK), ("f", V.SINEMA[:2]), ("g", V.ATOLYE + V.SERGI[:1])):
    for k in liste:
        t = f"2026-12-{k['gun']}"
        if (t, k["ad"]) not in var:
            ekle("ankara", t, (k["saat"] or "").replace("İlk film ", ""), tur, k["ad"], k["yer"].split(",")[0], k["fiyat"], k["url"])
TB = V.BN + "tiyatro/"
for ln in open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "sahne_ankara.txt"), encoding="utf-8"):
    if ln.startswith("#") or not ln.strip():
        continue
    gunler, saat, ad, yer, fiyat, u = ln.rstrip("\n").split("|")
    gunler, _, kadar = gunler.partition(">")
    f = fiyat if not fiyat or fiyat == "Ücretsiz" else f"₺{int(fiyat):,}+".replace(",", ".")
    for g in ([gunler] if kadar else gunler.split()):
        ekle("ankara", ("2026-" if g.startswith("12") else "2027-") + g, saat, "s", ad, yer + (f", {kadar} kadar çeşitli günler" if kadar else ""), f, TB + (u or "ankara"))
AY = {"Ocak": "2027-01", "Şubat": "2027-02", "Mart": "2027-03"}
for y in V.YILDIZ:
    p = y["tarih"].split(", "); g, ay = p[0].split(" ")
    ekle("ankara", f"{AY[ay]}-{int(g.split('–')[0]):02d}", p[1] if len(p) > 1 else "", "s" if "Wicked" in y["ad"] else "k",
         y["ad"] + (" (20 Mart’a kadar)" if "–" in g else ""), y["yer"], y["fiyat"], y["url"])
out.sort(key=lambda x: (x["tarih"], x["sehir"], x["saat"] or "99"))
suren = [dict(zip(("sehir", "tur", "ad", "yer", "son", "fiyat", "url"), x), tarih="") for x in SUREN]
meta = dict(guncelleme="2026-12-18", aylar=["2026-12", "2027-01", "2027-02", "2027-03", "2027-04"])
sat = lambda L: ",\n".join(json.dumps(x, ensure_ascii=False) for x in L)
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "etkinlikler.json"), "w", encoding="utf-8") as f:
    f.write("[\n" + sat([meta] + out + suren) + "\n]\n")
from collections import Counter
print(Counter((x["sehir"], x["tarih"][:7]) for x in out), Counter((x["sehir"], x["tur"]) for x in out))
bos = [(s, g) for s in ("ankara", "istanbul") for g in range(18, 32) if not any(x["sehir"] == s and x["tarih"] == f"2026-12-{g}" for x in out)]
print("boş günler:", bos, "| tekrar:", [k for k, n in Counter((x["sehir"], x["tarih"], x["ad"]) for x in out).items() if n > 1])
