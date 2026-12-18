# Kaynak Envanteri

Son kontrol: 18 Aralık 2026 · Bu belge `docs/PLAN.md` bölüm 3'ün ayrıntılı hâlidir. Kodlama aşamasında `config/sources.yml` bu listeden üretilir.

**Nasıl kontrol edildi:** Her sitenin otomatik ziyaret kuralı (robots.txt) ve bazılarının etkinlik sayfası bulut tarayıcısıyla açıldı. Sistemin kendi kodu henüz hiçbir siteye bağlanmadı; bu, Aşama 2'nin işidir. robots.txt izni, kullanım koşullarının izni demek değildir; koşullar da Aşama 2'de okunur.

## Durumlar

| Durum | Anlamı |
|---|---|
| **Hazır** | Güncel etkinlik bilgisi sayfada görüldü |
| **Açık** | Site açılıyor ve genel bir yasak görülmedi; güncel etkinlik sayfası henüz okunmadı |
| **Sorunlu** | Bot kontrolü çıktı, site yanıt vermedi veya adres doğrulanamadı |
| **Kullanılmayacak** | Site otomatik ziyareti engelliyor veya yasaklıyor |

## Kullanım kuralları

1. **Kanıt sırası:** resmî mekân veya kurum → yetkili bilet sitesi. Haber siteleri ve rehberler yalnızca aday bulmak içindir, karta kaynak olamaz.
2. Bot kontrolü çıkan site zorlanmaz; haftalık kayda "erişim engeli" yazılır.
3. Yasaklı bölümlere girilmez (tablolarda belirtildi).
4. "Yalnız kod" notu olan siteler yapay zekâ botlarını yasaklıyor. Bu sitelerin içeriği yapay zekâ adımına verilmez.
5. Çevrimiçi etkinlikler (ör. Zoom seminerleri) şehir etkinliği sayılmaz.

## 1. İki şehir için ortak kaynaklar

| Kaynak | Adres | İçerik | Durum | Not |
|---|---|---|---|---|
| Biletix | biletix.com | Konser, sahne, aile | **Kullanılmayacak** | Koşulları yazılı izin olmadan robotla taramayı yasaklıyor (18.12.2026). Etkinlikleri konserbilet.com üzerinden görülür |
| Bubilet | bubilet.com.tr | Konser, tiyatro, stand-up | **Kullanılmayacak** | Koşulları yazılı izin olmadan robotla taramayı ve iç sayfa bağlantısını yasaklıyor (18.12.2026) |
| konserbilet | konserbilet.com | Konser, parti, çocuk; gün gün şehir takvimi | **İzin alınacak** | robots.txt ve llms.txt takvim sayfalarının okunmasına açık, koşulları otomatik toplama için önceden izin istiyor. Elle okundu; haftalık otomasyondan önce info@konserbilet.com adresinden izin alınır |
| Biletinial | biletinial.com | Tiyatro, devlet sahneleri, CSO Ada | **Hazır** | Şehir ve tür listesi var |
| bugece.co | bugece.co | Parti, elektronik müzik | **Hazır** | Herkese açık resmî veri servisi var: ad, saat, mekân, fiyat |
| Passo | passo.com.tr | Konser, festival, Zorlu PSM | **Açık** | Güncel site haritası; Yıldızlar için güçlü |
| Biletino | biletino.com | Atölye, söyleşi, küçük etkinlik | **Açık** | `/search` yasak |
| Eventbrite | eventbrite.com | Atölye, buluşma | **Açık** | `/directory/` yasak |
| Mobilet | mobilet.com | Karışık | **Açık** | Açılan örnek 2024 tarihliydi; düşük öncelik |
| GoTürkiye | goturkiye.com/events | Büyük konser ve festivaller | **Açık** | Resmî tanıtım sitesi; Yıldızlar için. `/api/` yasak |
| Devlet Tiyatroları | devtiyatro.gov.tr | Tiyatro | **Açık** | Program sayfası bulunacak; `/api/` yasak |
| Devlet Opera ve Balesi | operabale.gov.tr | Opera, bale | **Açık** | Program sayfası bulunacak |
| Kültür Yolu Festivali | kulturyolufestivali.com | Festival | **Açık** | Mevsimlik; 2026 festivalleri bitti |
| Goethe-Institut | goethe.de | Film, sergi, söyleşi | **Açık** | Ankara ve İstanbul sayfaları ayrı alınacak |
| Rahmi M. Koç Müzesi | rmk-museum.org.tr | Müze, atölye | **Açık** | Ankara ve İstanbul |
| Jolly Joker | jollyjoker.com.tr | Konser | **Açık** | Site haritası güncel; `/api/` yasak |
| IF Performance Hall | ifperformance.com | Konser | **Açık** | Site haritası var |
| tiyatrolar.com.tr | tiyatrolar.com.tr | Tiyatro rehberi | **Açık** | Yalnız aday bulma; yalnız kod |
| Institut français | ifturquie.org | Film, konser, söyleşi | **Sorunlu** | Bot kontrolü |

## 2. Ankara

| Kaynak | Adres | İçerik | Durum | Not |
|---|---|---|---|---|
| CSO Ada Ankara | csoadaankara.gov.tr | Klasik, caz, çocuk, atölye | **Hazır** | Adres `www` olmadan açılıyor. Tarih, saat ve salon listede. Burada sahnelenen Ankara DT ve DOB yapımları da var |
| Çankaya Belediyesi | kultursanat.cankaya.bel.tr | Sergi, söyleşi, ücretsiz etkinlik | **Hazır** | Ayrı bilet sitesi: bilet.cankaya.bel.tr (ölçülmedi) |
| Ankara Büyükşehir Belediyesi | ankara.bel.tr | Konser, ücretsiz etkinlik | **Açık** | Etkinlik sayfası bulunacak |
| Yenimahalle Belediyesi | yenimahalle.bel.tr | Tiyatro, konser | **Açık** | Etkinlik sayfası bulunacak |
| Keçiören Belediyesi | kecioren.bel.tr | Kültür merkezi | **Açık** | Etkinlik sayfası bulunacak |
| Mamak Belediyesi | mamak.bel.tr | Kültür merkezi | **Açık** | Etkinlik sayfası bulunacak |
| Erimtan Müzesi | erimtanmuseum.org | Sergi, konser | **Açık** | Etkinlik sayfası bulunacak |
| ODTÜ Kültür ve Kongre Merkezi | kkm.metu.edu.tr | Konser, tiyatro | **Açık** | Site, istekler arasında 10 saniye bekleme istiyor |
| Tatbikat Sahnesi | tatbikatsahnesi.com | Bağımsız tiyatro | **Açık** | Site haritası var |
| Ankara Müzik Festivali | ankarafestival.com | Klasik müzik | **Açık** | Mevsimlik; yalnız kod |
| CerModern | cermodern.org | Sergi, tiyatro, atölye | **Sorunlu** | Haftalık program çok iyi; ancak girişte bot kontrolü var, program geçemeyebilir |
| Ankara Sanat Tiyatrosu | ast.com.tr | Tiyatro | **Sorunlu** | Site açılıyor; tiyatroya ait olduğu doğrulanacak |
| ATO Congresium | congresium.com | Büyük gösteri | **Sorunlu** | Adresin resmî olduğu doğrulanacak |
| Bilkent Senfoni | bso.bilkent.edu.tr | Klasik müzik | **Sorunlu** | Sunucu hata verdi |
| Lavarla | lavarla.com | Şehir rehberi | **Sorunlu** | Bot kontrolü; yalnız aday bulma |

## 3. İstanbul

| Kaynak | Adres | İçerik | Durum | Not |
|---|---|---|---|---|
| Zorlu PSM | zorlupsm.com | Konser, tiyatro, ücretsiz etkinlik | **Hazır** | Kapı ve başlangıç saati, fiyat, "Ücretsiz" etiketi |
| Akbank Sanat | akbanksanat.com | Atölye, söyleşi, sergi | **Hazır** | Haftalık takvim; çevrimiçi etkinlikler ayıklanacak |
| İBB Kültür AŞ | kultur.istanbul | Ücretsiz ve belediye etkinlikleri | **Açık** | Etkinlik takvimi ve haftalık derleme var |
| İBB Şehir Tiyatroları | sehirtiyatrolari.ibb.istanbul | Tiyatro | **Açık** | Site haritasında tarih yok; program sayfası alınacak |
| Cemal Reşit Rey (CRR) | crrkonsersalonu.ibb.istanbul | Klasik, dünya müziği | **Açık** | Program sayfası bulunacak |
| Atatürk Kültür Merkezi | akmistanbul.gov.tr | Opera, konser, sergi | **Açık** | Etkinlik haritasının görülen kısmı 2021–2022 tarihli; program sayfası alınacak |
| İKSV | iksv.org | Festival, konser | **Açık** | Ana harita eski; festival siteleri ayrı |
| İstanbul Modern | istanbulmodern.org | Sergi, film | **Açık** | Site haritası var |
| Pera Müzesi | peramuzesi.org.tr | Sergi, film | **Açık** | Yalnız kod |
| Sakıp Sabancı Müzesi | sakipsabancimuzesi.org | Sergi, konser | **Açık** | Site haritası var |
| SALT | saltonline.org | Sergi, söyleşi | **Açık** | `/api/` yasak |
| Meşher | mesher.org | Sergi | **Açık** | Etkinlik sayfası var |
| Yapı Kredi Kültür Sanat | sanat.ykykultur.com.tr | Sergi, söyleşi | **Açık** | Etkinlik sayfası bulunacak |
| Borusan Sanat | borusansanat.com | Klasik müzik | **Açık** | Site haritası var |
| İş Sanat | issanat.com.tr | Konser, çocuk | **Açık** | Site haritası var |
| ENKA Sanat | enkasanat.org | Konser, tiyatro | **Açık** | Site haritası var |
| Babylon | babylon.com.tr | Konser | **Açık** | Site haritası var |
| DasDas | dasdas.com.tr | Tiyatro | **Açık** | Site haritası var |
| BKM | bkmonline.net | Tiyatro, stand-up | **Açık** | Yıldızlar için de yararlı |
| Beykoz Kundura | beykozkundura.com | Film, sahne | **Açık** | Site haritası var |
| Beşiktaş Belediyesi | besiktas.bel.tr | Ücretsiz etkinlik | **Açık** | Site haritası var |
| Üsküdar Belediyesi | uskudar.bel.tr | Ücretsiz etkinlik | **Açık** | Etkinlik takvimi için ayrı site haritası var |
| Kadıköy Belediyesi | kadikoy.bel.tr | Kültür merkezleri | **Açık** | Etkinlik sayfası bulunacak |
| Bakırköy Belediyesi | bakirkoy.bel.tr | Tiyatro, konser | **Açık** | Belediye tiyatrosu ayrı sitede |
| Ataşehir Belediyesi | atasehir.bel.tr | Ücretsiz etkinlik | **Açık** | Aylık kültür programı haber olarak yayımlanıyor |
| Moda Sahnesi | modasahnesi.com | Bağımsız tiyatro | **Sorunlu** | Bot kontrolü |
| Nardis Jazz Club | nardisjazz.com | Caz | **Sorunlu** | Bot kontrolü |
| KüçükÇiftlik Park | kucukciftlikpark.com | Büyük konser | **Sorunlu** | Bot kontrolü |
| Arter | arter.org.tr | Sergi, performans | **Sorunlu** | Sunucu hata verdi |
| Müze Gazhane | muzegazhane.istanbul | Ücretsiz etkinlik, sergi | **Sorunlu** | Yanıt vermedi |
| Volkswagen Arena | volkswagenarena.com | Büyük konser | **Sorunlu** | Yanıt vermedi; konserleri Passo'da görünüyor |
| Salon İKSV | saloniksv.com | Konser | **Sorunlu** | Adres doğrulanacak |
| Şişli Belediyesi | sisli.bel.tr | Kültür merkezi | **Sorunlu** | Yanıt vermedi |

## 4. Kullanılmayacak

| Kaynak | Adres | Neden | Durum |
|---|---|---|---|
| etkinlik.io | etkinlik.io | Otomatik ziyareti engelledi | **Kullanılmayacak** |
| Etimesgut Belediyesi | etimesgut.bel.tr | robots.txt, Google dışındaki otomatik ziyareti yasaklıyor | **Kullanılmayacak** |
| Kültür Portalı | kulturportali.gov.tr | Yapay zekâ araçlarını adıyla yasaklıyor; sistem Claude üzerinden çalışacağı için kullanılmaz | **Kullanılmayacak** |

Etimesgut'taki oyunlar Biletinial'de de satılıyor; bilet satışı olan etkinlikler oradan yakalanır.

## 5. Adresi aranacaklar

- **Ankara:** Holly Stone, 6:45, Milyon Performance Hall, Devlet Resim ve Heykel Müzesi, Hacettepe ve Ankara Üniversitesi, galeriler, bağımsız sahneler.
- **İstanbul:** Beyoğlu Belediyesi, Süreyya Operası, Maximum Uniq, Bonus Parkorman, Fişekhane, Dorock XL, Blind, üniversiteler, galeriler.
- **Yıldızlar için organizatörler:** Epifoni, Pozitif, Charmenko. Denenen adresler açılmadı. Konserleri bilet sitelerinden yakalanır.

## 6. Yalnızca aday bulmak için haber rehberleri

Yeni Ankara, 24 Saat Gazetesi (Ankara Sanat Bülteni), Haber Gazetesi (İstanbul günlük listeleri), Gazete Oksijen, Diken. Arama sonuçlarında görüldüler; robots.txt kuralları henüz kontrol edilmedi.

## Sinema kaynakları (18 Aralık 2026'da eklendi)

Bu siteler arama sonuçlarıyla bulundu; erişim ve robots.txt kontrolü Aşama 2'de yapılacak.

| Kaynak | Ne için | Not |
|---|---|---|
| boxofficeturkiye.com | Haftanın yeni filmleri (iki şehir) | Vizyon takvimi |
| beyazperde.com | Film sayfası, sinema seansları | Büyülü Fener Kızılay için yalnızca o günün seansları okundu |
| biletinial.com (sinema ve mekân sayfaları) | Seans, fiyat, festival gösterimi | 18 Aralık'ta web okuma aracıyla açılmadı, arama sonucunda göründü |
| Paribu Cineverse (paribucineverse.com) | İki şehir: en büyük zincirin seansları | Biletinial'ın seans listesinde görünmedi; bu yüzden ayrı okunmalı. Adres Aşama 2'de doğrulanacak |
| Cinema Pink (cinemapinkbymaximum.com.tr) | Ankara 365 ve Forum AVM seansları | Arama sonucunda seans listesi göründü |
| World CineZone (worldcinezone.com.tr) | Ankara Gordion, IMAX seansları | Gün gün seans listesi arama sonucunda göründü |
| sinemalar.com | İki şehir: bütün salonların seansları | Tamamlayıcı ve karşılaştırma için |
| Büyülü Fener, Kült Kavaklıdere | Ankara: film, festival, özel gösterim | Biletinial mekân sayfaları üzerinden |
| klemensart.com, jollin.com.tr | Özel gösterim keşfi | Yalnızca keşif; kayıt asıl kaynaktan doğrulanır |
| Atlas 1948, Kadıköy Sineması, İstanbul Modern, Pera Müzesi | İstanbul: film, festival, özel gösterim | İlk ikisi yeni |

**Biletinial sinema sayfaları (bulut tarayıcısıyla ölçüldü, 18 Aralık):** `/tr-tr/sinema/ankara` 20 film, `/tr-tr/sinema/istanbul-avrupa` 35 film gösterdi. Film sayfasında şehir seçilince gün gün salon ve seans saatleri çıkıyor. İstanbul Anadolu listesi ayrıdır, henüz okunmadı.

**Genel keşif (etkinlik ve bilet karşılaştırma siteleri):** konserbilet.com (şehir ve ay takvimi okundu), biletsirasi.com, konserebilet.com, organizone.com.tr, oggusto.com, onedio.com haftalık rehberleri. Yalnızca keşif ve eksik kontrolü içindir; kayıt asıl bilet ya da mekân sayfasından doğrulanır.

İlk sürüme boxofficeturkiye.com, Biletinial sinema sayfaları ve Paribu Cineverse eklenir.

## 7. Ekleme sırası

Her site için ayrı küçük bir okuyucu yazılır. Hepsini birden eklemek sistemi kırılgan yapar, bu yüzden sırayla gidilir.

1. **İlk sürüm:** konserbilet (izin alınırsa), Biletinial, Passo, bugece.co, GoTürkiye, CSO Ada, Çankaya, Zorlu PSM, Akbank Sanat, kultur.istanbul.
2. **İkinci grup:** Devlet Tiyatroları, Devlet Opera ve Balesi, ABB, Yenimahalle, Şehir Tiyatroları, CRR, AKM, Üsküdar, Beşiktaş, Jolly Joker, IF, müzeler.
3. **Üçüncü grup:** Kalan "Açık" kaynaklar.
4. **Sorunlu** kaynaklar Aşama 2'de bir kez daha denenir. Açılmayan kaynak PDF'in araştırma notunda belirtilir.

Bir kaynak dört hafta boyunca başka yerde olmayan etkinlik getirmezse taramadan çıkarılması önerilir.
