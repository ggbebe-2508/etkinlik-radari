# Kalan işler ve kurallar

Güncel kararlar `KARARLAR.md`, kaynaklar `KAYNAKLAR.md` dosyasındadır.

## PDF kuralları
- Ankara ve İstanbul için ayrı PDF: A4 dikey, en fazla 2 sayfa, seçilebilir Türkçe metin.
- 1. sayfa: Konserler, Tiyatro ve sahne. 2. sayfa: Sinema, Sergi ve sanat, Yıldızlar, araştırma notu.
- Dönem: cumayı izleyen cumartesi–cuma.
- Kartın tamamı etkinlik sayfasına tıklanır.
- "Ücretsiz", "Tükendi", "İptal" ve "Ertelendi" yalnızca kaynak açıkça yazıyorsa kullanılır. Eksikler "Fiyat —", "Saat teyitsiz" diye görünür. `+` başlangıç fiyatı, `*` özel koşul.
- Dosya adı: `Ankara_Etkinlik_Radari_[BASLANGIC]-[BITIS]_[YIL].pdf` (İstanbul için aynı kalıp).
- Onay bekleyen öneri: şehir başına yaklaşık 20 seçilmiş etkinlik ve 4 Yıldız.

## Araştırma ve doğruluk
- Her kayıtta şehir, tür, ad, tarih, saat, mekân, fiyat, satış durumu, bağlantı ve kontrol tarihi tutulur.
- Tarih ve yer organizatör, resmî mekân ya da yetkili bilet sitesinden doğrulanır. Arama özeti kanıt sayılmaz. Haber ve rehber siteleri yalnızca aday bulmak içindir.
- Her kaynağın durumu yazılır: tarandı, sonuç yok, erişim engeli ya da kısmi erişim.
- Kart etkinliğin kendi sayfasına gider. Genel takvime gidiyorsa bu açıkça belirtilir.
- Yıldızlar'da 7 gün sınırı yoktur, ama resmî tarih, şehir ve mekân kesinleşmeden kayıt alınmaz. "Yeni duyuruldu", "satış açıldı", "durum değişti" yalnızca tarihli resmî kanıtla yazılır. Geçmiş kayıt yoksa karşılaştırma yapılamadığı belirtilir.
- PDF'in sonunda araştırma tarihi, erişilemeyen kaynaklar ve fiyatların değişebileceği yazılır.
- Eski haftaların etkinlik, tarih ve fiyatları yeni içerik olarak kullanılmaz.
- Telefonda gerçekten denenmeyen bir şey denenmiş gibi yazılmaz.

## Program yapısı
Kaynak envanteri, veri toplama ve kanıt, veri şeması, yineleme ayıklama, Yıldızlar geçmişi, sabit PDF şablonu ve testler ayrı katmanlardır.

## Kurulum aşamaları
Her aşamanın sonunda kullanıcı onayı alınır.

1. **Tasarım (sürüyor):** Ankara mor 2 sayfanın onayı, İstanbul mavi sürümü.
2. **Bağlantı testi:** Programın her kaynağı kendisinin okuyabildiği sınanır. Ağ izni gerekir.
3. **Veri:** Toplama, doğrulama, yineleme ayıklama ve Yıldızlar geçmişi kodla yapılır. Kaynaklar `KAYNAKLAR.md` bölüm 7 sırasıyla eklenir. Şehir başına rastgele 20 kayıt kaynağıyla karşılaştırılır.
4. **İki haftalık gerçek deneme:** PDF'ler iPhone'da açılıp kontrol edilir.
5. **Zamanlama:** Onayla her cuma 09.00.

## Çalışma ilkeleri
- Yapay zekâ yalnızca kodla yapılamayan araştırma ve yorum için kullanılır.
- Erişim engeli aşılmaz. Okunmayan kaynak taranmış sayılmaz.
- Gerçek deneme ve kabul testleri olmadan "tamamlandı" denmez.
