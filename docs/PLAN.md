# Etkinlik Radarı — Mimari ve Aşamalı Kurulum Planı (v4)

Durum: **Plan onaylandı (18 Aralık 2026). Aşama 1 sürüyor: 2 sayfalık sade Ankara tasarımı kullanıcı onayını bekliyor.**
Kararların güncel listesi: `docs/KARARLAR.md`
Tarih: 18 Aralık 2026 · Önceki sürüm: 4 Aralık 2026 (bu dalın geçmişinde)
Dayanak: `README.md`, `CLAUDE.md`, `docs/DEVIR.md`, `docs/TASARIM_REFERANSI.md`

Öncelik sırası: güncel kullanıcı talimatı > DEVİR > 3–9 Kasım görsel referansları > bu plandaki öneriler. Çelişkide DEVİR kazanır.

**v4 — sadeleştirme kararı (kullanıcı, 18 Aralık 2026)**
- Kullanıcı mor tasarımı seçti; İstanbul aynı tasarımın mavisi olacak. 3 sayfalık sürümü sıkışık ve karışık buldu.
- Her PDF en fazla **2 sayfa**.
- Kullanıcı kararı: konser, tiyatro ve sinema her zaman bulunur; sergi ve diğer sanat etkinlikleri de eklenir. s.1: Konserler, Tiyatro ve sahne. s.2: Sinema, Sergi ve sanat, Yıldızlar, araştırma notu.
- Vizyondaki filmler "Vizyonda" diye yazılır; festival ve özel gösterimler tarih ve saatle önce gelir.
- Öneri (onay bekliyor): şehir başına yaklaşık 20 seçilmiş etkinlik ve 4 Yıldız; tek sütun; hafta sonunun üç seçimi listede altın noktayla işaretlenir; "Kısa liste" ve "Bu hafta 0 ₺" kutuları kalkar, ücretsiz etkinlikler listede "Ücretsiz" yazısıyla görünür.
- Seçme kuralı Aşama 3'te yazılı ve koda bağlı olacak.

**Takvim sayfası (kullanıcı onayladı, 18 Aralık 2026; **tasarım sabit, değiştirilmez**)**
- PDF'lerin yanında tek bir artifact: `takvim/`, https://claude.ai/artifact/T42Jh4yrnqoypGU6acghNX (slug `d2f9a405-cbfb-4cd5-b3e3-3eeebd70c128`, yalnızca sahibine açık).
- PDF ve takvim aynı veriden beslenir. Güncellemede yalnızca `etkinlikler.json` değişir; sayfanın kodu ve adresi aynı kalır.
- **Takvim seçki değildir, kapsam tam olmalıdır.** Liste sayfaları sonuna kadar okunur (Biletinial aşağı indikçe yeni kayıt yükler; ilk ekran listenin küçük bir kısmıdır). Erken satıştaki sonraki ayların etkinlikleri de girer.
- Kapsam kontrolü: kaynakta görünen kayıt sayısı ile alınan kayıt sayısı karşılaştırılır; fark varsa güncelleme "eksik" sayılır. Kullanıcının 18 Aralık'ta gönderdiği tiyatro ekran görüntüsündeki 11 oyun kabul testidir.
- Öneri: her cuma PDF'lerle birlikte güncellenir, ayın son haftasında sonraki ay açılır. Zamanlama Aşama 5'te kurulur.

**v3 — tasarım kararı (kullanıcı, 18 Aralık 2026)**
- Kullanıcı yeni tasarım yapılmasına izin verdi; ölçüt zarif görünüm. Kasım görünümüne birebir bağlılık kalktı.
- Bu karar yalnızca görünümü değiştirir (renk, yazı tipi, kart biçimi, kapak). İki ayrı PDF, A4, en fazla 3 sayfa, bölümler, Yıldızlar, tıklanabilir kartlar ve doğruluk kuralları aynen geçerlidir.
- Referans dosyaları artık zorunlu değil.

**v2'de değişenler**
- Kaynaklar ilk kez ölçüldü (bölüm 3). v1'deki "büyük bilet platformları kapalı olabilir" varsayımı desteklenmedi.
- Mimari küçüldü; 7 faz 5 aşamaya indi.
- Bir şehir hata verirse diğer şehrin PDF'i artık engellenmiyor.
- v1'de eksik kalan bağlayıcı kurallar eklendi: 35–55 etkinlik hedefi, dosya adı, teslim biçimi, "Stok teyitsiz" etiketi, sabit kutular.

## 1. Bağlayıcı kurallar

| # | Kural | Kaynak |
|---|---|---|
| K1 | Her cuma 09.00 (Europe/Istanbul). Dönem: ertesi cumartesi–cuma. Başka gün çalışırsa yaklaşan ilk cumartesi–cuma. Özel istenen dönem önceliklidir | DEVİR s.1 |
| K2 | Ankara ve İstanbul için iki ayrı PDF: A4 dikey, en fazla 2 sayfa, vektörel, seçilebilir Türkçe metin, küçük dosya | Kullanıcı (18 Aralık), DEVİR s.1, 3 |
| K3 | Kartın tamamı doğru etkinlik sayfasına tıklanır. Doğrudan sayfa yoksa kartta açıkça yazılır veya kart çıkarılır | DEVİR s.2 |
| K4 | s.1 Konserler, Tiyatro ve sahne; s.2 Sinema, Sergi ve sanat, altta Yıldızlar (4 kayıt) | v4 kararı |
| K5 | Hafta sonunun üç seçimi altın noktayla işaretlenir; s.2 sonunda araştırma notu | v4 önerisi |
| K6 | Yeni ve zarif bir tasarım yapılır. Kullanıcı onaylayınca sabitlenir, her hafta yeniden tasarlanmaz | Kullanıcı (18 Aralık), DEVİR s.3 |
| K7 | Şehir başına yaklaşık 20 seçilmiş, tekrarsız etkinlik. Zorunlu kota değildir (eski hedef 35–55) | v4 önerisi |
| K8 | ÜCRETSİZ / TÜKENDİ / İPTAL / ERTELENDİ yalnızca kaynak açıkça yazıyorsa. Eksikler görünür: "Fiyat —", "Saat teyitsiz", "Stok teyitsiz". `+` başlangıç fiyatı, `*` özel koşul | DEVİR s.2 |
| K9 | Her kaynağın durumu kaydedilir: tarandı / sonuç yok / erişim engeli / kısmi erişim | DEVİR s.2 |
| K10 | Yıldızlar'da 7 gün sınırı yoktur; resmî kesin tarih, şehir ve mekân şarttır. Değişim notları yalnızca tarihli resmî kanıtla yazılır | DEVİR s.4 |
| K11 | Ücretli API, ek harcama ve GitHub Actions yok. Erişim engeli aşılmaz | Kullanıcı, CLAUDE.md |
| K12 | Yayın kapısından geçmeyen PDF verilmez. Yapılmayan iPhone testi yapılmış gösterilmez | DEVİR s.4 |
| K13 | Son teslim yalnızca "Ankara PDF" ve "İstanbul PDF" bağlantılarıdır. Üretilemeyen çıktı kısaca belirtilir | DEVİR s.1 |
| K14 | Eski etkinlik, tarih ve fiyatlar yeni içerik olamaz | DEVİR s.1 |

Dosya adı: `Ankara_Etkinlik_Radari_[BASLANGIC]-[BITIS]_[YIL].pdf`; İstanbul için aynı kalıp. Yıl değişen haftada başlangıç yılı kullanılır, PDF içinde tarih açık yazılır (öneri).

## 2. Eksikler ve tasarım yönü

Kurulumu durduran eksik dosya yok. Kasım PDF'leri ve 6 Kasım Word dosyası gelirse yalnızca esin kaynağı olur. Eski Yıldızlar kayıtları bulunmadığı için ilk raporda "karşılaştırma yapılamadı" yazılır.

**Yeni tasarımın çözeceği sorunlar** (12–18 Aralık Ankara PDF'inin ilk iki sayfasının ekran görüntüsünden)
- 1. sayfada yalnızca 10 etkinlik var ve sayfanın yaklaşık üçte biri boş. Yeni şablon, etkinlik sayısına göre sayfayı dengeli doldurur.
- Saat, mekân ve fiyat çok küçük. Yazılar telefonda okunacak boyuta çıkar.
- Bütün kartlar aynı ağırlıkta. Haftanın öne çıkanları daha büyük gösterilir.
- Her kartta tekrar eden "Kaynak" yazısı kalkar; kartın tamamı bağlantıdır.

İki şehir aynı yerleşimi, farklı renk kimliğini kullanır.

**Yazı tipi:** Ücretsiz, Türkçe harfleri tam ve PDF'e gömülebilen bir yazı tipi kullanılır. Hazır seçenek Lato: Lato 2.015 paket deposunda var. Heavy, Bold, Regular ve Light kesimlerinde Türkçe harfler ve ₺ simgesi eksiksiz. Lisansı açık (OFL), ücretsiz.

## 3. Kaynak erişilebilirliği — 18 Aralık 2026 ölçümü

**Tam liste:** Genişletilmiş kaynak envanteri `docs/KAYNAKLAR.md` dosyasındadır. Aşağıdaki tablolar ilk ölçümün özetidir; farklılıkta envanter geçerlidir.

**Nasıl ölçüldü:** Bulut tarayıcısı ve web okuma aracıyla, az sayıda sayfa açılarak. Giriş yapılmadı, hiçbir engel aşılmadı. Bu oturumun komut satırı bu sitelere kapalı olduğu için **sistemin kendi kodu henüz hiçbir siteye bağlanmadı**. Aşama 2 bunu gerçek çalışma yerinde doğrular.

### 3.1 Bilet platformları

| Kaynak | robots.txt | Görülen | Sonuç |
|---|---|---|---|
| **Biletix** | Etkinlik sayfaları serbest | Güncel site haritası var; bağlantıda tür, ad, tarih ve şehir yazıyor. Örnek sayfada tarih, saat, mekân, başlangıç fiyatı ve satış durumu tarayıcısız okundu | **Kullanılmayacak**: koşulları yazılı izin olmadan otomatik erişimi yasaklıyor (bkz. KARARLAR.md) |
| **Bubilet** | Etkinlik sayfaları serbest; `/_next/` ve `/arama` yasak | Site haritasında şehir var. Örnek sayfada tarih, saat, mekân, fiyat ve stok bilgisi tarayıcısız okundu | **Kullanılmayacak**: koşulları yazılı izin olmadan otomatik erişimi yasaklıyor (bkz. KARARLAR.md) |
| **Biletinial** | Serbest (giriş ve `/kino/` hariç) | Ankara tiyatro listesinde ad, mekân, tarih ve başlangıç fiyatı görünüyor (tarayıcıyla). Etkinlik site haritası tek denemede hata verdi | Kodla toplanması bekleniyor, **ana kaynak** |
| **Passo** | Etkinlik sayfaları serbest | Güncel site haritasında ad, bağlantı ve güncelleme zamanı var. Etkinlik sayfası açılmadı | Kodla toplanması bekleniyor, **Yıldızlar için güçlü** |
| **Mobilet** | Serbest (filtreli adresler hariç) | Site haritasında şehir ve tarih yok; açılan örnek 2024 tarihliydi | Düşük öncelik |
| **Eventbrite** | Genel sayfalar serbest; `/directory/` yasak | Yalnızca robots.txt okundu | Ölçülecek |

### 3.2 Kurumlar

| Kaynak | Görülen | Sonuç |
|---|---|---|
| **Zorlu PSM** | Serbest. Etkinlik sayfasında tarih, kapı ve başlangıç saati, sahne, fiyat, "ÜCRETSİZ" etiketi ve Passo bağlantısı var | Kodla toplanması bekleniyor |
| **kultur.istanbul (İBB Kültür AŞ)** | Serbest. Etkinlik takvimi ve haftalık derleme yazıları var | Kodla toplanması bekleniyor |
| **Devlet Tiyatroları** | Site açılıyor ama ana sayfada program yok; `/api/` yasak | Program sayfası ölçülecek. Biletinial'deki kayıtlar yedek |
| **Devlet Opera ve Balesi** | Site açılıyor, robots.txt yok | Program sayfası ölçülecek |
| **İKSV** | Serbest, ama ana site haritasındaki kayıtlar 2018 tarihli | Başka giriş sayfası gerekli |
| **CSO Ada Ankara** | Resmî adres bulundu: csoadaankara.gov.tr. Ad, tarih, saat ve salon listede görünüyor | Kodla toplanması bekleniyor |

**Diğer kurumlar:** Belediyeler, müzeler, sahneler ve henüz adresi bulunmayanlar `docs/KAYNAKLAR.md` içinde. Açılmayan veya okunmayan kaynak taranmış sayılmaz.

### 3.3 Ölçümün tasarıma etkisi

1. **Önce site haritası, sonra etkinlik sayfası.** Haftalık tarama arama yapmadan başlar; yapay zekâ gerekmez.
2. **Bağlantıdaki tarihe tek başına güvenilmez.** Biletix haritasında 18 Aralık'ta hâlâ 17 Kasım tarihli bağlantı vardı. Geçmiş tarihli bağlantı çok seanslı olabilir; sayfası açılıp seanslara bakılır.
3. **Liste sayfası kanıt değildir.** Biletinial listesinde "Birden fazla mekanda" ve "18 – 25 Aralık arası" gibi kayıtlar var. Seans bilgisi etkinlik sayfasından alınır.
4. **Mekân sözlüğü gerekir.** Aynı salon "Nazım Hikmet KSM Genco Erkal Salonu" ve "Nazım Hikmet KM Genco Erkal Sahnesi" diye geçiyor. Sözlük yazımları birleştirir, ilçeyi de ekler.
5. **Kaynağın kategorisi aynen alınmaz.** Biletinial "Tiyatro" listesinde stand-up ve bale de var.
6. **Kampanyalı fiyat `*` alır.** "2 Biletin 1'i Bedava" ve "%50 İndirim" gibi koşullar dipnotta açıklanır.
7. **Kapı saati ile başlangıç saati ayrılır.** Kartta başlangıç saati yazılır.

## 4. Hangi iş kodla, hangisi yapay zekâyla?

| İş | Yöntem |
|---|---|
| Dönem hesabı, kaynak tarama, kaynak durum kaydı | Kod |
| Tarih, saat, fiyat, mekân ve ilçe düzenleme | Kod + mekân sözlüğü |
| Doğrulama, tekilleştirme, fiyat karşılaştırma | Kod |
| Kategori, sıralama, hafta sonu seçkisi, 0 ₺ kutusu | Kod + yazılı kurallar |
| Yıldızlar takibi ve geçen haftayla karşılaştırma | Kod + kayıtlı geçmiş |
| PDF üretimi ve yayın kontrolü | Kod |
| Yalnızca sosyal medyada veya afişte duyurulan etkinlikler | **Yapay zekâ**, isteğe bağlı |
| Yıldızlar için resmî duyuru tarihini bulma | **Yapay zekâ**, yalnızca kod bulamazsa |
| Yapısı değişen bir sitenin toplayıcısını onarma | **Yapay zekâ**, gerektiğinde |

Normal haftada hedef: araştırma için yapay zekâ kullanmamak. Yapay zekâdan gelen kayıt da aynı doğrulamadan geçer; kanıt bağlantısı yoksa reddedilir. Yapay zekâ PDF'e doğrudan yazmaz.

## 5. Mimari

Tek komutla çalışan bir Python programı. Veritabanı, sunucu ve web arayüzü yok; veriler JSON dosyalarında durur.

```
config/
  sources.yml      kaynaklar: şehir, giriş adresi, yöntem, izin notu
  venues.yml       mekân sözlüğü: yazımlar, ilçe, şehir
  rules.yml        kategori, seçki ve Yıldızlar kuralları
  design.yml       onaylanan renk, ölçü ve punto
radar/
  collect/         ortak indirici + kaynak başına küçük okuyucu
  data.py          dönem, veri şeması, düzenleme, tekilleştirme
  stars.py         Yıldızlar geçmişi ve karşılaştırma
  select.py        kategori ve seçki
  render.py        sabit ReportLab şablonu
  gate.py          yayın kapısı
run_week.py        tek komut
data/weekly/YYYY-MM-DD/   ankara.json, istanbul.json, scan_log.json, gate_report.json
data/stars.json    kalıcı geçmiş
assets/fonts/      Lato
tests/
output/
```

Akış: **tara → düzenle ve doğrula → tekilleştir → Yıldızlar'ı karşılaştır → seç → PDF üret → kontrol et → teslim et**

- **İndirici:** robots.txt'e uyar, yavaş istek atar, aynı sayfayı aynı gün yeniden indirmez. Engel veya CAPTCHA görürse durur ve "erişim engeli" yazar.
- **Kanıt:** Her kayıtta kaynak bağlantısı, kontrol zamanı ve sayfadaki ifade saklanır.
- **Tekilleştirme:** Aynı şehir + mekân + gün + saat + benzer ad. Emin olunamayan çiftler birleştirilmez, rapora yazılır.
- **Fiyat:** Aynı seans ve aynı bilet türü karşılaştırılır. Hizmet bedeli bilinmiyorsa "karşılaştırılamadı" kaydı düşülür.
- **Bozulma uyarısı:** Bir kaynaktan gelen kayıt sayısı önceki haftalara göre sert düşerse kaynak "kısmi erişim" olur.

### Yıldızlar

- Platformlardaki ileri tarihli etkinlikler her hafta taranır ve `data/stars.json` dosyasına eklenir.
- Aday seçimi yazılı kurallarla yapılır: büyük salonlar ve düzenlenebilir bir isim listesi. Listede adı olması konseri olduğu anlamına gelmez.
- **"Satış açıldı" / "durum değişti":** Aynı resmî sayfanın iki farklı haftadaki tarihli kaydı kanıt sayılır (öneri).
- **"Bu hafta yeni duyuruldu":** Tarihli resmî duyuru şarttır. Sistemin kaydı ilk kez görmesi tek başına yetmez.
- Geçmiş bu nedenle Aşama 3'te, ilk deneme raporundan önce birikmeye başlar.

## 6. Nerede çalışacak?

| Seçenek | Artısı | Eksisi |
|---|---|---|
| **A. Claude'da zamanlanmış görev (önerilen)** | Bilgisayarın açık olması gerekmez; PDF'ler sohbete gelir, telefondan açılır; kullanıcı her hafta bir şey yapmaz | Abonelik kullanım hakkından az miktar harcar; kaynak sitelere ağ izni verilmesi gerekir (ücretli planda ayarlardan) |
| **B. Kendi bilgisayarı** | Yapay zekâ kullanımı sıfır; ağ ayarı gerekmez | Cuma 09.00'da açık ve internete bağlı olmalı; PDF'i telefona ayrıca göndermek gerekir |

Öneri: **A**. Görevdeki yapay zekâ yalnızca `run_week.py` komutunu çalıştırır ve iki PDF'i gönderir. Aşama 2'de siteler buluttan engel çıkarırsa **B**'ye geçilir. Program iki yerde de aynıdır.

Geçmişin kaybolmaması için haftalık veri depoya kaydedilir. Zamanlama, kullanıcı onayı olmadan kurulmaz.

## 7. Yayın kapısı

Her şehir ayrı denetlenir. Geçen şehir teslim edilir, geçmeyen için neden kısaca yazılır.

1. Yıldızlar dışındaki bütün kartlar doğru dönemde ve doğru şehirde.
2. Her kartta tarih, saat, mekân/ilçe, fiyat ve bağlantı var; eksik bilgi görünür etiketle yazılı.
3. Bağlantılar açılıyor; ana sayfa, arama sonucu veya hata sayfasına gitmiyor. Genel takvim yalnızca açık notla kabul.
4. Aynı seans iki kez yok.
5. Ücretsiz, tükendi, iptal ve ertelendi etiketlerinin kanıtı var.
6. Yıldızlar'da tarih, şehir, mekân ve resmî bağlantı kesin; değişim notlarının kanıtı var.
7. PDF açılıyor, A4, en fazla 2 sayfa, yazı tipleri gömülü, Türkçe harfler doğru, tıklanabilir alan sayısı kart sayısına eşit.
8. Hiçbir yazı karttan veya sayfadan taşmıyor; yerleşim kullanıcının onayladığı yeni şablonla uyuşuyor; sayfada büyük boşluk kalmıyor.
9. Son sayfada araştırma tarihi, erişilemeyen kaynaklar ve fiyat uyarısı var.

## 8. Kurulum aşamaları

Her aşamanın sonunda kullanıcı onayı alınır.

**Aşama 1 — Yeni tasarım.** Ankara için iki farklı zarif tasarım, örnek içerikle 3'er sayfa PDF olarak hazırlanır. Kullanıcı birini seçer; İstanbul aynı tasarımın kendi renkleriyle üretilir.
*Biter:* Kullanıcı iki şehrin tasarımını onayladığında. Tasarım o gün sabitlenir.

**Aşama 2 — Bağlantı testi.** Küçük bir test programı, seçilen çalışma yerinden bütün kaynakları dener. Tasarımı beklemez.
*Biter:* Her kaynağın durumu ölçülmüş, çalışma yeri kesinleşmiş olduğunda.

**Aşama 3 — Veri.** Kaynaklar `docs/KAYNAKLAR.md` bölüm 7'deki sırayla eklenir; ilk sürüm 11 kaynakla çalışır. Doğrulama, tekilleştirme ve Yıldızlar geçmişi.
*Biter:* İki şehrin gerçek haftalık listesi çıktığında ve şehir başına rastgele 20 kayıt kaynağıyla birebir uyuştuğunda.

**Aşama 4 — İki haftalık gerçek deneme.** İlk hafta kapsam ve görünüm, ikinci hafta Yıldızlar karşılaştırması sınanır. 5–11 Aralık sorunları kabul testidir: genel takvime giden kart, eksik fiyat karşılaştırması, yıldızlarla dolan 3. sayfa, onaylı tasarımdan sapma, yarım kalan üretim. Kullanıcı PDF'leri iPhone'da açar.
*Biter:* İki hafta da kapıdan geçtiğinde ve kullanıcı onayladığında. Boş kalan alanlar için yapay zekâ adımı gerekip gerekmediğine burada, gerçek sayılarla karar verilir.

**Aşama 5 — Zamanlama.** Onayla birlikte her cuma 09.00.
*Biter:* İlk otomatik teslim sorunsuz geldiğinde. Bundan önce "tamamlandı" denmez.

## 9. Riskler

| Risk | Önlem |
|---|---|
| Platformlar otomatik programı engelleyebilir; ölçüm programla değil tarayıcıyla yapıldı | Bu yüzden Aşama 2, veri toplama kodundan önce yapılır. Engel aşılmaz, kaynak "erişim engeli" olur |
| robots.txt izni, kullanım koşullarının izni demek değildir. Koşulların tam metni okunmadı; Biletix ticari kullanımı kısıtladığını belirtiyor | Aşama 2'de her platformun koşulları okunur; otomatik erişimi yasaklayan çıkarılır. PDF kişisel kullanım içindir; herkese açık dağıtım ayrıca değerlendirilir |
| Site tasarımı değişir, okuyucu bozulur | Kayıtlı örnek sayfalarla test ve kayıt sayısı düşüş uyarısı |
| Küçük mekânlar ve ücretsiz etkinlikler platformlarda az görünür | Belediye ve müze kaynakları; kalan boşluk Aşama 4'te ölçülür |
| Yıl geçişinde tarih hatası (26 Aralık 2026 – 1 Ocak 2027) | Özel test |

## 10. Kullanıcıdan beklenenler

1. Başlama onayı.
2. Aşama 1'de iki tasarımdan birini seçmek.
3. Aşama 2'de kaynak sitelere ağ izni vermek (seçenek A için). Kullanıcı başka bir şey söylemezse A ile ilerlenir.
