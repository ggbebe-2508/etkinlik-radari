"""Takvimin verisini üretir: listeleri birleştirir, yinelenenleri ayıklar, etkinlikler.json yazar.

Kullanım: python3 takvim/takvim_uret.py  (--ayrinti: birleştirilen kayıtları gösterir)
Listelerin biçimi için takvim/README.md dosyasına bakın.
"""
import json, os, re, sys

BN = "https://biletinial.com/tr-tr/"
CK = "https://kultursanat.cankaya.bel.tr/kultur-sanat/"
CM = "https://www.cermodern.org/"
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
19|20.30|s|Soyka: Benim Hikayem|Tatbikat Sahnesi|₺900+|{BN}tiyatro/soyka-benim-hikayem
"""
ISTANBUL = f"""
18|20.30|s|Fındıkkıran: Imperial Russian Ballet|Lütfi Kırdar||{OG}the-imperial-russian-ballet-company-the-nutcracker-findikkiran-balesi
18|20.30|s|Sevgili Arsız Ölüm: Dirmit|Moda Sahnesi||https://onedio.com/haber/14-20-aralik-istanbul-tiyatro-rehberi-bu-hafta-izleyebileceginiz-10-oyun-1402304
18|21.00|k|Ebru Gündeş|Volkswagen Arena|₺990+|{KB}ebru-gundes-beraber-soyluyoruz-volkswagen-arena-2026-12-18-biletix
18|21.00|k|Jakuzi|Blind İstanbul||{OG}jakuzi
18|19.00|g|Bir Yerin Resmi: atölye|Pera Müzesi||https://peramuzesi.org.tr/pera-ogrenme/atolye/bir-yerin-resmi/8296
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
24|21.30|k|Şebnem Ferah|Volkswagen Arena|₺3.300+|{KB}sebnem-ferah-volkswagen-arena-2026-12-24-biletix
24|20.00|s|Fındıkkıran: State Ballet of Georgia|Zorlu PSM|₺995+|https://biletsirasi.com/mekan/zorlu-psm-turkcell-sahnesi
25|21.00|k|Mabel Matiz|Ülker Spor ve Etkinlik Salonu|₺1.750+|{KB}mabel-matiz-ulker-spor-ve-etkinlik-salonu-2026-12-25-biletix
25|21.00|k|Kıraç|Jolly Joker Atakent|₺2.850+|{KB}kirac-jolly-joker-atakent-tema-2026-12-25-biletix
25|20.30|s|Kapıyı Açma|Trump Sahne||{OG}kapiyi-acma-tiyatro-oyunu
25|20.30|s|Bir Kadının Kavgaları ve Dönüşümleri|Moda Sahnesi||https://onedio.com/haber/aralik-2026-istanbul-tiyatro-rehberi-bu-ay-izleyebileceginiz-15-oyun-1399402
26|21.00|k|Fazıl Say: Yıl Sonu Konseri|Volkswagen Arena|₺1.650+|{KB}fazil-say-geleneksel-yil-sonu-konseri-volkswagen-arena-2026-12-26-biletix
26|21.00|k|Pinhani|IF Beşiktaş|₺1.500+|{KB}pinhani-konseri-if-performance-hall-besiktas-2026-12-26-bubilet-bubilet-id-276202
26|20.30|s|12 Numaralı Adam|Kadıköy Eğitim Sahnesi||{OG}12-numarali-adam
27|15.30|k|Türk Müziği: Yeni Yıl Konseri|Pera Müzesi||https://peramuzesi.org.tr/etkinlik/turk-muzigi-konserleri-yeni-yil-konseri/7756
27|20.30|k|Can Kazaz|Bova Sahne|₺900+|{KB}can-kazaz-konseri-bova-sahne-2026-12-27-bubilet
27|13.00|s|Küçük Prens Çocuk Operası|Süreyya Operası||{OG}kucuk-prens-muzikali-cocuk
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
SUREN = [  # süren sergiler: (şehir, ad, yer, ilk gün, son gün (boş: kalıcı), fiyat, bağlantı, yıldız mı)
    ("ankara", "Kuzey Masalı Kış Festivali", "Congresium", "", "2026-12-27", "₺650+", "https://konserbilet.com/takvim/aralik-2026/ankara", 1),
    ("ankara", "Ankara Kış Festivali (buz pisti)", "Bilkent Center", "2026-12-18", "2026-12-27", "₺750+", "https://fitifititunali.com/ankara-yilbasi-etkinlikleri/", 0),
    ("ankara", "Wonderluma Yılbaşı Köyü", "Cepa AVM", "", "2027-01-03", "₺400+", "https://konserbilet.com/takvim/aralik-2026/ankara", 1),
    ("ankara", "Inside Out", "CerModern", "", "2026-12-20", "", "https://www.cermodern.org/sinasi-bozatli-inside-out", 0),
    ("ankara", "CerModern Yılbaşı Pazarı", "CerModern", "2026-12-24", "2026-12-29", "", CM + "cermodern-yilbasi-pazari", 0),
    ("ankara", "Okan Koparan: Bir Kıyı Gezintisi", "Fikret Otyam SM", "", "2026-12-25", "Ücretsiz", CK + "okan-koparan-bir-kiyi-gezintisi", 0),
    ("ankara", "Gönül Bağı", "Galeri Nev", "", "2026-12-26", "", "https://galerinev.art/tr/gonul-bagi", 0),
    ("ankara", "Boyalı Yüzlü Rahipler, Çocuk Keşişler", "Zülfü Livaneli KM", "", "2026-12-30", "Ücretsiz", "https://kultursanat.cankaya.bel.tr/kultur-sanat/boyali-yuzlu-rahipler-cocuk-kesisler", 0),
    ("ankara", "Botanica: Anadolu’nun Bitkileri", "Erimtan Müzesi", "", "2027-01-10", "", "https://erimtanmuseum.org/tr/sureli-sergiler", 1),
    ("ankara", "BRHD 56. Yıl Büyük Sergisi", "Çağdaş Sanatlar Merkezi", "2026-12-19", "2027-01-10", "Ücretsiz", CK + "brhd-56-yil-buyuk-sergisi", 0),
    ("ankara", "Sonsuzun Küçük Halleri", "Anna Laudel", "", "2027-01-23", "", "https://annalaudel.gallery/exhibitions/tugce-dirilittle-pieces-of-infinity-november-27-2026-january-23-2027ankara/", 0),
    ("ankara", "Bir Şehir Kurmak: Ankara 1923–1933", "Çağdaş Sanatlar Merkezi", "", "2027-02-28", "", "https://kultursanat.cankaya.bel.tr/kultur-sanat/bi-r-sehi-r-kurmak-ankara-1923-1933", 0),
    ("ankara", "Petrikor", "Müze Evliyagil", "", "2027-07-11", "", "https://www.muzeevliyagil.com/", 0),
    ("ankara", "Başyapıtlar", "Ankara Resim ve Heykel Müzesi", "", "", "", "https://arhm.ktb.gov.tr/Exhibitions/Detail/4014/-basyapitlar-sergisi", 1),
    ("istanbul", "Galataport Yılbaşı Pazarı", "Saat Kulesi Meydanı", "2026-11-30", "2027-01-03", "Ücretsiz", "https://www.oggusto.com/yilbasi/istanbul-yilbasi-pazarlari", 0),
    ("istanbul", "Zorlu Yılbaşı Festivali", "Zorlu Center Meydan", "", "2026-12-31", "", "https://www.oggusto.com/yilbasi/istanbul-yilbasi-pazarlari", 0),
    ("istanbul", "Tersane İstanbul Winter Town", "Tersane İstanbul, Haliç", "", "2027-01-10", "", "https://www.oggusto.com/yilbasi/istanbul-yilbasi-pazarlari", 0),
    ("istanbul", "Fişekhane Winter Fair", "Fişekhane", "", "2026-12-31", "", "https://www.oggusto.com/yilbasi/istanbul-yilbasi-pazarlari", 0),
    ("istanbul", "Kanyon Yılbaşı Hediye Pazarı", "Kanyon", "", "2026-12-28", "", "https://www.oggusto.com/yilbasi/istanbul-yilbasi-pazarlari", 0),
    ("istanbul", "Vadistanbul Winter Wonder", "Vadistanbul", "", "2027-01-03", "", "https://www.oggusto.com/yilbasi/istanbul-yilbasi-pazarlari", 0),
    ("istanbul", "Forum İstanbul Yılbaşı Köyü", "Forum İstanbul", "", "2026-12-31", "Ücretsiz", "https://www.oggusto.com/yilbasi/istanbul-yilbasi-pazarlari", 0),
    ("istanbul", "Winter Village (pazartesi kapalı)", "Gate Event Park, Eyüpsultan", "", "2026-12-30", "Ücretsiz", "https://www.oggusto.com/yilbasi/istanbul-yilbasi-pazarlari", 0),
    ("istanbul", "Yoko Ono: İçses ve İçyapı", "Sakıp Sabancı Müzesi", "", "2026-12-27", "", "https://www.sakipsabancimuzesi.org/sergiler-ve-etkinlikler/sergi/78", 1),
    ("istanbul", "Akıl Karı Değil", "Elgiz Müzesi", "", "2027-01-16", "", "https://www.elgizmuseum.org/sergiler", 0),
    ("istanbul", "Frank Bowling: Yaratım ve Yıkım", "Pera Müzesi", "", "2027-01-31", "", "https://www.peramuzesi.org.tr/sergi/frank-bowling-yaratim-ve-yikim/1323", 1),
    ("istanbul", "Denizaşırı: Özer Kabaş ve Zamanları", "Salt Beyoğlu", "", "2027-03-14", "", "https://saltonline.org/tr/sergi-denizasiri-ozer-kabas-ve-zamanlari-3085", 0),
    ("istanbul", "Cumhuriyetin Kamera Arkası", "Pera Müzesi", "", "2027-03-28", "", "https://www.peramuzesi.org.tr/", 0),
    ("istanbul", "Sonra yok. Sonrası şimdi.", "Arter", "", "2027-03-28", "", "https://www.arter.org.tr/sergi/sonra-yok-sonrasi-simdi/19531", 0),
    ("istanbul", "Ara Güler: Master of Leica", "Ara Güler Müzesi", "", "2027-04-18", "", "https://www.aragulermuzesi.com/tr/sergiler/master-of-leica", 1),
    ("istanbul", "Jawshing Arthur Liou: Kora", "Arter", "", "2027-05-15", "", "https://www.arter.org.tr/sergi/jawshing-arthur-liou-kora/22525", 0),
    ("istanbul", "Manuel Çıtak: Kendine Ait Bir Ada", "İstanbul Modern", "", "2027-05-23", "", IM + "manuel-citak-kendine-ait-bir-ada", 0),
    ("istanbul", "Akıp Giden Şehir", "İstanbul Modern", "", "2027-06-27", "", IM + "akip-giden-sehir", 1),
    ("istanbul", "1914 Kuşağı: Tanıdığımız Ressamlar", "İş Bankası Resim Heykel Müzesi", "", "2027-07-12", "", "https://issanat.com.tr/resim-heykel-muzesi/", 0),
    ("istanbul", "Aynı Mavinin Altında", "İstanbul Modern", "", "2027-12-31", "", IM + "ayni-mavinin-altinda", 0),
]
FILM = [  # yeni gelecek filmler, iki şehir: (tarih, ad, yıldız mı). Kaynak: paribucineverse.com/gelecek-filmler, boxofficeturkiye.com
    ("2026-12-25", "Rafadan Tayfa: Gordion", 1), ("2026-12-25", "Tebbet: Çarpılma", 0), ("2026-12-25", "Görünmezler: Cin Çarpması", 0), ("2027-01-01", "Kazım: Yarım Kalan", 1), ("2027-01-01", "Werwulf", 0), ("2027-01-01", "Cerrahpaşalılar", 0),
    ("2027-01-08", "Pervaneler", 1), ("2027-01-08", "Behemoth!", 0), ("2027-01-15", "Arıcı: Ölüm Kovanı 2", 1), ("2027-01-15", "Kral Şakir: 1001 Gece", 1), ("2027-01-15", "Angry Birds Filmi 3", 1),
    ("2027-01-22", "Jumanji: Büyük Kaçış", 1), ("2027-02-05", "Buz Devri: Kaynama Noktası", 1), ("2027-02-12", "Operadaki Hayalet", 0), ("2027-02-26", "Dabbe 7: El-Nazar", 0),
]
SALON = {k: v.split("=") for k, v in (x.split(":", 1) for x in """jja:Jolly Joker=jolly-joker-ankara;con:Congresium=congresium-ankara;csa:CSO Ada=cso-ada-ankara-ana-salon
csz:CSO Ada=cso-ada-ankara-ziraat-bankasi-ana-salon;meb:MEB Şura Salonu=meb-sura-salonu;nhk:Nazım Hikmet KM=yenimahalle-nazim-hikmet-km-genco-erkal-sahnesi
hol:Holly Stone=holly-stone-performance-hall-ankara;sol:SoldOut=soldout-performance-hall-ankara;sox:SoldOut=soldout-ankara;muj:Kulüp Müjgan=kulup-mujgan;ted:TED Ata Sahne=x
akm:Ankara Kongre Merkezi=x;mgs:Musa Göçmen Konser Salonu=x;kok:Korkut Ata KM=etimesgut-belediyesi-korkut-ata-kultur-ve-kongre-merkezi;iff:IF Performance Hall=if-performance-hall-ankaratunus
ift:IF Tepe Prime=if-performance-hall-tepe-prime;cag:Çağdaş Sanatlar Merkezi=x;ank:Ankara=x;mil:Milyon=x;cer:CerModern=x;vwa:Volkswagen Arena=volkswagen-arena
jat:Jolly Joker Atakent=jolly-joker-atakent-tema;bsh:Bostancı Showland=bostanci-showland;zpl:Zorlu PSM Platinum=zorlu-psm-turkcell-platinum-sahnesi;bgm:Bostancı Gösteri Merkezi=bostanci-gosteri-merkezi
jka:Jolly Joker Kartal=jolly-joker-kartal-istmarina;tto:AKM Opera Salonu=turk-telekom-opera-salonu;tta:AKM Opera Salonu=akm-turk-telekom-opera-salonu;jja2:JJ Arena=jj-arena-atasehir
jjr:JJ Arena=jj-arena-atasehir;ckm:Caddebostan KM=caddebostan-culture-center;ckb:Caddebostan KM=caddebostan-kultur-merkezi-buyuk-salon;ztk:Zorlu PSM=zorlu-psm-turkcell-sahnesi;zor:Zorlu PSM=x
zst:Zorlu PSM %100 Studio=x;tbg:Turkcell Basketbol Gelişim Merkezi=turkcell-basketball-development-center;jva:Jolly Joker Vadistanbul=jolly-joker-vadistanbul;jki:Jolly Joker Kıyı=jolly-joker-kiyi-istanbul
ulk:Ülker Spor ve Etkinlik Salonu=ulker-spor-ve-etkinlik-salonu;bkm:Bahçeşehir KM=bahcesehir-kultur-merkezi;crr:CRR=cemal-resit-rey-konser-salonu;iss:İş Sanat=is-sanat-is-kuleleri-salonu
ikm:İstanbul Kongre Merkezi=x;par:Paribu Art=paribu-art-ana-sahne;lkk:Lütfi Kırdar=istanbul-lutfi-kirdar-asim-kocabiyik-anadolu-oditoryumu;bab:Babylon=babylon;bli:Blind İstanbul=x
ata:Ataköy Marina=x;kcp:KüçükÇiftlik Park=x;par2:Bonus Parkorman=x;ist:İstanbul=x;ifb:IF Beşiktaş=x""".replace("\n", ";").split(";"))}
PLAT = dict(b="biletix", u="bubilet", i="biletinial", p="passo")
# Yıldızlar kuralı (sahne): Biletinial'da 900 ve üzeri izleyici yorumu olan oyunlar ile büyük uluslararası yapımlar
IZLENEN = """Cimri;Amadeus;Özgür Turhan;Afife;Bir Baba Hamlet;Doğu Ekspresinde;7 Kocalı;Çok Güzel Hareketler;Alevli Günler;Miray Akovalıgil;Doğu Demirkol;Ahududu;Süt Kardeşler
Morkomedyen;Şebbaz;Mahşer-i;Şirreti;Seyfi Bey;Shirley Valentine;İçimizdeki Şeytan;Aşk Listesi;Ruh Öküzüm;Etekler ve;The Illusionist;Plastik Aşklar;Don Kişot;Haybeden
Herkes Kocama;İlker Ayrık;Anadolu Ateşi;Fındıkkıran:;The Nutcracker;Kuğu Gölü;Wicked;Slava;Kanlı Nigar;Dorian Gray""".replace("\n", ";").split(";")
# Yıldızlar kuralı (konser): şehrin en büyük salonları ve açık hava sahneleri
BUYUK = re.compile(r"^(Congresium|Volkswagen Arena|Ülker Spor|KüçükÇiftlik|Bonus Parkorman|Ataköy Marina|Ora Arena|JJ Arena|Zorlu PSM$)")
BURADA = os.path.dirname(os.path.abspath(__file__))
AYE = ["Ocak’a", "Şubat’a", "Mart’a", "Nisan’a", "Mayıs’a", "Haziran’a", "Temmuz’a", "Ağustos’a", "Eylül’e", "Ekim’e", "Kasım’a", "Aralık’a"]
kadar = lambda t: f"{int(t[8:])} {AYE[int(t[5:7]) - 1]} kadar" + (" (2027)" if t == "2027-12-31" else "")
lira = lambda f: f if not f or not f.isdigit() else f"₺{int(f):,}+".replace(",", ".")
yil = lambda g: ("2026-" if g.startswith("12") else "2027-") + g


def slug(s):
    s = s.replace("&", " and ").replace("’", "").replace("'", "").translate(str.maketrans("ıİşŞğĞçÇöÖüÜâîïéû", "iissggccoouuaiieu")).lower()
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")


def satirlar(dosya):
    with open(os.path.join(BURADA, dosya), encoding="utf-8") as f:
        return [ln.rstrip("\n").split("|") for ln in f if ln.strip() and not ln.startswith("#")]


# Çocuk kuralı: 1) adında "çocuk" ya da "animasyon" geçenler, 2) çocuklara yönelik bilinen yapımlar (konserde yalnız bunlar),
# 3) ailece gidilen bale, kar gösterisi ve yılbaşı festivalleri. Yetişkin sergileri, bar partileri ve yetişkin konserleri girmez.
COCUK = re.compile(r"(\(|^)çocuk|çocuk atölye|\bÇocuk (Oda )?(Opera|Şarkı|Koro|Orkestra|Konser)|Çocuk (ve|için)|Çocuklar için|animasyon|KidConcerts|BabyConcerts|Bremen Mızıkacıları|Küçük Kurbağa"
                   r"|^Dalí’den ilham|ağacı boyama|Rafadan|Kral Şakir|Angry Birds|Buz Devri|HKÇKM")
AILE = re.compile(r"Fındıkkıran|Nutcracker|Kuğu Gölü|Slava’s Snow|Yılbaşı Köyü|Zorlu Yılbaşı Festivali|Kış Festivali|Galataport|Winter (Town|Village|Wonder|Playland)|Fişekhane Winter Fair")
out, suren = [], []


DOLGU = set("ve ile the a an of konseri konser canli akustik senfoni ozel feat ft live cocuk symphonity istanbul ankara and & yeni yil yilbasi gecesi gunu vizyona giriyor".split())
kok = lambda s: {w for w in slug(re.sub(r"\(.*?\)", "", s)).split("-") if w and w not in DOLGU}
GENEL = {"pop", "dj", "party", "partisi", "parti", "candle", "melodic", "christmas", "90lar", "2000ler", "new", "night"}


def ayni_yer(a, b):
    a, b = slug(a).replace("anakara", ""), slug(b)
    if {a, b} == {"dorock-xl", "dorock-xl-kadikoy"}:  # iki ayrı şube
        return False
    return a.startswith(b) or b.startswith(a)


def ayni(e, saat, ad, yer):
    """Aynı gün ve şehirdeki iki kayıt aynı etkinlik mi: adlar örtüşür ve salon uyuşur."""
    A, B = kok(e["ad"]), kok(ad)
    belirsiz = belirsiz_yer(e["yer"]) or belirsiz_yer(yer) or yer == "İstanbul"
    salon = ayni_yer(e["yer"], yer)
    if e["saat"] and saat and abs(int(e["saat"][:2]) - int(saat[:2])) > 1:
        return False
    if not A or not B:
        return slug(e["ad"]) == slug(ad) and salon
    if A == B and not A & GENEL:  # aynı saatte aynı sanatçı iki salonda olamaz: salon adı farklı yazılmış
        return salon or belirsiz or e["saat"] == saat
    if A <= B or B <= A:
        return salon or belirsiz
    return salon and len(A & B) >= 2 and not A & B & GENEL and (e["saat"] == saat or not e["saat"])


belirsiz_yer = lambda y: "Birden fazla" in y or "bağlantıda" in y
AYNO = {a: f"{i + 1:02d}" for i, a in enumerate("ocak subat mart nisan mayis haziran temmuz agustos eylul ekim kasim aralik".split())}
gunde, birlesen = {}, []


def ekle(sehir, tarih, saat, tur, ad, yer, fiyat, url, yildiz=False, her=0):
    if "bubilet.com.tr" in url:  # Bubilet iç sayfa bağlantısı için yazılı izin istiyor
        url = f"https://konserbilet.com/takvim/{list(AYNO)[int(tarih[5:7]) - 1]}-{tarih[:4]}/{sehir}#gun-{int(tarih[8:])}" if tur == "k" else BN + "tiyatro/" + ("ankara" if sehir == "ankara" else "istanbul-avrupa")
    for e in gunde.setdefault((sehir, tarih), []):
        if ayni(e, saat, ad, yer):  # ilk gelen kalır, eksik saat ve fiyat tamamlanır
            if not e["saat"] and saat:
                e["saat"] = saat
            if not e["fiyat"] and fiyat:
                e["fiyat"] = fiyat
            if belirsiz_yer(e["yer"]) and not belirsiz_yer(yer):
                e["yer"] = yer
            if slug(e["ad"]) != slug(ad):
                birlesen.append(f"{tarih} {e['ad']} @{e['yer']} {e['saat']} <= {ad} @{yer} {saat}")
            return
    y = yildiz or ad == "Baba" or (tur == "s" and ad.startswith(tuple(IZLENEN))) or (tur == "k" and bool(BUYUK.match(yer)) and not kok(ad) & GENEL)
    kayit = dict(sehir=sehir, tarih=tarih, saat=saat or "", tur=tur, ad=ad, yer=yer, fiyat=fiyat or "", url=url, **({"yildiz": 1} if y else {}), **({"her": 1} if her else {}))
    gunde[(sehir, tarih)].append(kayit)
    out.append(kayit)


for sehir, metin in (("ankara", ANKARA), ("istanbul", ISTANBUL)):
    for ln in metin.strip().splitlines():
        g, saat, tur, ad, yer, fiyat, url = ln.split("|")
        ekle(sehir, f"2026-12-{g}", saat, tur, ad, yer, fiyat, url)
for r in satirlar("secme_ankara.txt"):
    ekle(*r)
for r in satirlar("konserler.txt"):
    s, gunler, saat, ad, kod, fiyat, plat, u, *ek = r + [""]
    sehir, (yer, ys), isaret = {"A": "ankara", "I": "istanbul"}[s], SALON[kod], ek[0]
    for t in gunler.split():
        ay = {"01": "ocak", "02": "subat", "03": "mart", "04": "nisan", "12": "aralik"}.get(t[5:7], "")
        url = u if u.startswith("http") else f"https://konserbilet.com/takvim/{ay}-{t[:4]}/{sehir}" if u == "@" or ys == "x" else f"{KB}{u or slug(ad)}-{ys}-{t}-{PLAT[plat]}"
        ekle(sehir, t, saat, "s" if "s" in isaret else "k", ad, yer, lira(fiyat), url, "*" in isaret)
TB = BN + "tiyatro/"
for sehir, dosya in (("ankara", "sahne_ankara.txt"), ("istanbul", "sahne_istanbul.txt")):
    for gunler, saat, ad, yer, fiyat, u in satirlar(dosya):
        url = TB + (u or ("ankara" if sehir == "ankara" else "istanbul-avrupa"))
        for g in gunler.split():
            ekle(sehir, yil(g), saat, "s", ad, yer, lira(fiyat), url)
for sehir in ("ankara", "istanbul"):  # gün gün tam listeler
    with open(os.path.join(BURADA, f"gunluk_{sehir}.txt"), encoding="utf-8") as f:
        for ln in f.read().splitlines():
            if ln.startswith("@"):
                sayfa = ln[1:]; a, y_ = sayfa.split("-"); ay = f"{y_}-{AYNO[a]}"
            elif re.fullmatch(r"#\d+", ln):
                gun = int(ln[1:])
            elif ln and not ln.startswith("#"):
                saat, ad, yer, fiyat, tur, url = (ln.split("|") + [""] * 3)[:6]
                ekle(sehir, f"{ay}-{gun:02d}", saat, tur or "k", ad, yer, "Ücretsiz" if fiyat == "0" else lira(fiyat), url or f"https://konserbilet.com/takvim/{sayfa}/{sehir}#gun-{gun}")
for u, ad, ank, ist, ga, gi in satirlar("filmler.txt"):  # gösterildiği her güne yazılır
    for sehir, f, gunler in (("ankara", ank, ga), ("istanbul", ist, gi)):
        for g in gunler.split():
            ekle(sehir, yil(g), "", "f", ad, "Seanslar bağlantıda", lira(f), BN + "sinema/" + u, ad.startswith(("Dune", "Avengers", "2 Aile", "Rafadan")), her=1)
for t, ad, y in FILM:
    for sehir in ("ankara", "istanbul"):
        ekle(sehir, t, "", "f", ad + " vizyona giriyor", "Sinemalarda", "", "https://boxofficeturkiye.com/takvim" if ad.startswith(("Tebbet", "Görünmezler")) else "https://www.paribucineverse.com/gelecek-filmler" if t < "2027-02" else "https://boxofficeturkiye.com/takvim/2027/subat", bool(y))
for sehir, ad, yer, bas, bit, fiyat, url, y in SUREN:  # sayfa bunları açık oldukları her günün listesine ekler
    suren.append(dict(sehir=sehir, tarih="", tur="g", ad=ad, yer=yer, son=kadar(bit) if bit else "Kalıcı sergi", fiyat=fiyat, url=url,
                      bas=bas or "2026-12-01", bit=bit or "2027-12-31", **({"yildiz": 1} if y else {}), **({"kapali": 1} if "pazartesi kapalı" in ad else {})))
out.sort(key=lambda x: (x["tarih"], x["sehir"], x["saat"] or "99"))
aylar = [f"2026-12"] + [f"2027-{a:02d}" for a in range(1, 12)]
meta = dict(guncelleme="2026-12-23", aylar=aylar)
for e in out + suren:
    if COCUK.search(e["ad"]) or (e["tur"] != "k" and AILE.search(e["ad"])):
        e["cocuk"] = 1
sat = lambda L: ",\n".join(json.dumps(x, ensure_ascii=False) for x in L)
with open(os.path.join(BURADA, "etkinlikler.json"), "w", encoding="utf-8") as f:
    f.write("[\n" + sat([meta] + out + suren) + "\n]\n")
from collections import Counter
for s in ("ankara", "istanbul"):
    print(s, "toplam", sum(x['sehir'] == s for x in out), "gün kaydı", dict(Counter(x["tarih"][:7] for x in out if x["sehir"] == s)), "| yıldız", sum("yildiz" in x for x in out + suren if x["sehir"] == s), "| süren", Counter(x["tur"] for x in suren if x["sehir"] == s))
assert all(x["url"].startswith("https://") for x in out + suren)
if "--ayrinti" in sys.argv:
    print("\n".join(birlesen))
