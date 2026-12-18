"""Tasarım örneği için içerik: Ankara, 19–25 Aralık 2026.

18.12.2026'da liste sayfalarından alındı; yayın için tek tek doğrulanmadı.
Gerçek üretimde bu dosya kullanılmaz.
"""
BN = "https://biletinial.com/tr-tr/"
BB = "https://www.bubilet.com.tr/ankara/etkinlik/"
CS = "https://csoadaankara.gov.tr/tr/event/detail/"
CK = "https://kultursanat.cankaya.bel.tr/kultur-sanat/"
CM = "https://www.cermodern.org/"
CSO, JJ, KON = "CSO Ada, Altındağ", "Jolly Joker, Çankaya", "Congresium, Çankaya"


def e(gun, ad, saat, yer, fiyat, url, bitis=None):
    return dict(gun=gun, ad=ad, saat=saat, yer=yer, fiyat=fiyat, url=url, bitis=bitis)


POP = [
    e(19, "Berkay", None, JJ, "₺3.000+*", BN + "muzik/berkay-jj"),
    e(20, "Dolu Kadehi Ters Tut", None, JJ, "₺3.000+*", BN + "muzik/dolu-kadehi-ters-tut-jj"),
    e(23, "Buray", "20.30", KON, "₺1.500+*", BB + "buray"),
    e(23, "Emre Nalbantoğlu", None, "IF Performance, Çankaya", "₺599+", BN + "muzik/emre-nalbantoglu-if"),
    e(24, "Mert Demir", "20.30", KON, "₺960+*", BB + "mert-demir-"),
]
TURK = [
    e(21, "Semâ Mukabelesi", "20.00", CSO, None, CS + "16067/16082/vuslatin-753.-yilinda-sem-muk-belesi"),
    e(22, "“İkrar”: Şah Hatayi Konseri", "20.00", CSO, None, CS + "16127/16142/-ikrar-sah-hatayi-ozel-konseri"),
    e(23, "Musikimizin Şaheserleri", "20.00", CSO, None, CS + "16087/16102/musikimizin-saheserleri"),
    e(25, "Erol Parlak: Aşk Özünden", "20.00", CSO, None, CS + "16058/16073/ask-ozunden-erol-parlak-ozel-konseri"),
]
KLASIK = [
    e(19, "Bateri Çocuk Orkestrası: 90’lar", "19.30", CSO, None, CS + "15980/15995/serdar-ceylan-bateri-cocuk-orkestrasi-yeni-yil-90-lar-konseri"),
    e(19, "Erdem Özkan: Sinatra ile Bir Gece", "20.00", CSO, None, CS + "15986/16001/erdem-ozkan-sinatra-ile-bir-gece"),
    e(20, "Boğaz’dan Broadway’e: Senfonik Yılbaşı", "20.00", CSO, None, CS + "16020/16035/bogaz-dan-broadway-e-senfonik-bir-yilbasi"),
    e(20, "Flütlerin Büyüsü", "20.00", CSO, None, CS + "16109/16124/flutlerin-buyusu"),
    e(22, "3 Basses ve Ayça Varlıer: Yeni Yıl", "20.00", CSO, None, CS + "16012/16027/3-basses-ayca-varlier-yeni-yil-konseri"),
    e(23, "CSO Sanatçıları: Haydn, Şostakoviç", "20.00", CSO, None, CS + "16082/16097/cso-sanatcilariyla-bankkart-mavi-salon-konserleri-trio-ism-haydn-sostakovic-jalbert"),
    e(24, "CSO Yeni Yıl Özel Konseri", "20.00", CSO, None, CS + "16115/16130/cumhurbaskanligi-senfoni-orkestrasi-denizbank-konserleri-yeni-yil-ozel-konseri"),
    e(24, "Devlet Çoksesli Korosu", "20.00", CSO, None, CS + "16125/16140/devlet-coksesli-korosu-orkestra-akademik-baskent-denizbank-konserleri-dona-nobis-pacem"),
    e(25, "Kadın Aşkı ve Hayat (Ankara DOB)", "20.00", CSO, None, CS + "16092/16107/kadin-aski-ve-hayat-ankara-dob"),
]
TIYATRO = [
    e(19, "Jan Dark’ın Öteki Ölümü", None, "AST Bilkent Sahne, Çankaya", "₺1.400+*", BN + "tiyatro/jean-darcin-oteki-olumu"),
    e(20, "Ballı Süt", None, "Atatürk Sanat Merkezi, Çankaya", "₺1.250+*", BN + "tiyatro/balli-sut"),
    e(20, "Uykusuz Bir Rüya, Salim", None, "Atatürk Sanat Merkezi, Çankaya", "₺1.000+", BN + "tiyatro/uykusuz-bir-ruya-salim"),
    e(21, "Fareler ve İnsanlar", "20.00", "Ve Sahne Panora, Çankaya", "₺364+*", BB + "fareler-ve-insanlar"),
    e(21, "Sarıkamış Destanı", "20.00", CSO, None, CS + "16051/16066/sarikamis-destani"),
    e(22, "Ölü Ozanlar Derneği", None, "Ve Sahne Panora, Çankaya", "₺500+", BN + "tiyatro/olu-ozanlar-dernegi-bsmkt"),
    e(23, "Hepyek", "20.00", CSO, None, CS + "16041/16056/hepyek"),
    e(24, "Gişe (Ankara DT)", "20.00", CSO, None, CS + "16037/16052/gise-ankara-dt"),
    e(25, "Afife", None, KON, "₺1.900+", BN + "tiyatro/afife-tiyatro-oyunu"),
]
BALE = [
    e(20, "The Nutcracker (Fındıkkıran)", "14.30 ve 19.30", KON, "₺1.424+*", BN + "tiyatro/the-nutcracker-findikkiran"),
]
KOMEDI = [
    e(20, "Yunus Yılmaz: Olay Yeri İnceleme", "20.00", "Nazım Hikmet KM, Yenimahalle", "₺815+", BB + "olay-yeri-inceleme"),
    e(22, "Okan Çabalar", None, "Çankaya Sahne, Çankaya", "₺1.000+", BN + "tiyatro/okan-cabalar"),
    e(23, "Doğu Demirkol", "20.30", "Nazım Hikmet KM, Yenimahalle", "₺1.500+", BB + "dogu-demirkol"),
]
COCUK = [
    e(19, "Bremen Mızıkacıları", "14.00", CSO, None, CS + "16030/16045/bremen-mizikacilari-sarkilar-ulkesinde"),
    e(19, "Küçük Kurbağa", "17.00", CSO, None, CS + "16096/16111/kucuk-kurbaga"),
    e(20, "Fındıkkıran Müzikali", "13.00", CSO, None, CS + "16054/16069/findikkiran-muzikali"),
]
ATOLYE = [
    e(19, "Seramik Bezemelerini Keşfedelim", "15.00", CSO, None, CS + "16075/16090/anadolu-uygarliklarina-zamanda-yolculuk-seramik-ve-keramik-bezemelerini-kesfedelim"),
    e(19, "Sabahattin Ali Okumaları", None, "CerModern, Çankaya", None, CM + "esikler-turkcenin-yazarlari-sabahattin-ali-okumalari"),
    e(20, "CerEdebiyat Kitap Kulübü", None, "CerModern, Çankaya", None, CM + "ceredebiyat-kitap-kulubu"),
    e(24, "CerModern Yılbaşı Pazarı", None, "CerModern, Çankaya", None, CM + "cermodern-yilbasi-pazari", "29 Aralık’a kadar"),
]
SERGI = [
    e(19, "BRHD 56. Yıl Büyük Sergisi", "18.00", "Çağdaş SM, Çankaya", "Ücretsiz", CK + "brhd-56-yil-buyuk-sergisi", "10 Ocak’a kadar"),
    e(None, "Okan Koparan: Bir Kıyı Gezintisi", None, "Fikret Otyam SM, Çankaya", "Ücretsiz", CK + "okan-koparan-bir-kiyi-gezintisi", "25 Aralık’a kadar"),
    e(None, "Boyalı Yüzlü Rahipler, Çocuk Keşişler", None, "Zülfü Livaneli KM, Çankaya", "Ücretsiz", CK + "boyali-yuzlu-rahipler-cocuk-kesisler", "30 Aralık’a kadar"),
    e(None, "Bir Şehir Kurmak: Ankara 1923–1933", None, "Çağdaş SM, Çankaya", None, CK + "bi-r-sehi-r-kurmak-ankara-1923-1933", "28 Şubat’a kadar"),
]


def y(tarih, ad, yer, fiyat, url):
    return dict(tarih=tarih, ad=ad, yer=yer, fiyat=fiyat, url=url)


YILDIZ = [
    y("8 Ocak, 21.00", "Duman", "Congresium", "₺1.700+", BB + "duman-ankara"),
    y("10 Ocak, 21.00", "Aida Garifullina ve Murat Karahan", "Congresium", "₺1.497,50+*", BB + "aida-garifullina-murat-karahan-yeni-yil-konseri"),
    y("30 Ocak, 21.00", "Kenan Doğulu: Symphonity", "Congresium", "₺2.000+", BB + "kenan-dogulu-symphonity"),
    y("5 Şubat, 20.30", "Selda Bağcan Senfonik", "Congresium", "₺1.750+", BB + "selda-bagcan"),
    y("6 Şubat", "Ajda Pekkan", "Congresium", "₺1.400+", BN + "muzik/ajda-pekkan-konseri"),
    y("12–20 Mart", "Wicked the Musical", "Congresium", "₺1.900+", BB + "wicked-the-musical"),
]
HAFTA = [(19, "Cmt"), (20, "Paz"), (21, "Pzt"), (22, "Sal"), (23, "Çar"), (24, "Per"), (25, "Cum")]
GUN = dict(HAFTA)
DONEM = "19–25 Aralık 2026"
HEPSI = POP + TURK + KLASIK + TIYATRO + BALE + KOMEDI + COCUK + ATOLYE + SERGI
# Hafta sonu önerileri: (kayıt, kısa gerekçe)
SECIM = [(KLASIK[1], "Sinatra şarkıları, caz gecesi"), (BALE[0], "Aynı gün iki seans"), (KLASIK[2], "Müzikaller, senfoni orkestrasıyla")]
KISA = [(TIYATRO[0], "Küçük sahnede tiyatro"), (KOMEDI[0], "Haftanın ilk stand-up’ı"), (COCUK[2], "Çocuklarla pazar öğlesi")]
NOT = ("Araştırma: 18.12.2026. + başlangıç fiyatı, * indirim ya da kampanya koşulu var. “Fiyat —” ve “Saat teyitsiz”: bilgi "
       "listede görülmedi. Fiyat ve yer durumu değişebilir; almadan önce etkinlik sayfasına bakın. CerModern’e sınırlı erişildi.")
ORNEK = "Tasarım örneği: bilgiler tek tek doğrulanmadı"

# Sinema: 18.12.2026'da arama sonuçları ve liste sayfalarından. gun=None ve seans=True: vizyondaki film.
BP = "https://www.beyazperde.com/filmler/"
BF = "Büyülü Fener Kızılay, Çankaya"
SINEMA = [
    e(19, "Japon Filmleri Festivali", "İlk film 10.00", "Kült Kavaklıdere, Çankaya", "Ücretsiz", BN + "mekan/kavaklidere-sinemasi-klt", "20 Aralık’a kadar"),
    e(19, "Toz Bezi: film ve söyleşi", "17.00", "Anatolia Kültür Merkezi, Çankaya", None, "https://jollin.com.tr/etkinlik/toz-bezi-film-gosterimi-ve-soylesi-bp5nnm/"),
    dict(e(None, "Dune: Çöl Gezegeni Bölüm Üç", None, BF, "₺360+", BP + "film-324508/"), seans=True),
    dict(e(None, "Avengers: Doomsday", None, BF, None, BP + "film-269068/"), seans=True),
    dict(e(None, "Her Defa", None, BF, "₺360+", BN + "Mekan/buyulu-fener-kizilay-sinemasi"), seans=True),
]
# İki sayfalık sürüm için seçki: (kayıt, tür)
S_KONSER = [(POP[0], "Pop"), (KLASIK[1], "Caz"), (KLASIK[2], "Senfonik"), (TURK[1], "Türk müziği"), (POP[2], "Pop"), (KLASIK[6], "Klasik")]
S_SAHNE = [(BALE[0], "Bale"), (TIYATRO[3], "Tiyatro"), (TIYATRO[5], "Tiyatro"), (KOMEDI[2], "Stand-up"), (TIYATRO[7], "Tiyatro")]
S_SINEMA = list(zip(SINEMA, ["Festival", "Özel gösterim", "Bilim kurgu", "Aksiyon", "Dram"]))
S_SERGI = [(ATOLYE[0], "Atölye"), (SERGI[0], "Sergi"), (ATOLYE[3], "Pazar"), (SERGI[1], "Sergi"), (SERGI[3], "Sergi")]
S_ONERI = [KLASIK[1], BALE[0], SINEMA[0]]  # hafta sonunun üç seçimi; listede altın noktayla işaretlenir
S_YILDIZ = [YILDIZ[0], YILDIZ[2], YILDIZ[3], YILDIZ[5]]
S_NOT = ("+ başlangıç fiyatı, * koşullu fiyat. Fiyat, yer ve film seansları değişebilir. Araştırma: 18.12.2026; CerModern’e sınırlı "
         "erişildi. Geçen haftanın kaydı olmadığı için Yıldızlar’da yeni duyuru karşılaştırması yapılamadı.")
