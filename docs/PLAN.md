# Etkinlik Radarı — Mimari ve Aşamalı Kurulum Planı

Durum: **TASLAK — kullanıcı onayı bekliyor. Kodlama başlamadı.**
Tarih: 4 Aralık 2026 · Dayanak: `README.md`, `CLAUDE.md`, `docs/DEVIR.md`, `docs/TASARIM_REFERANSI.md`

Bu plan onaylı kararları değiştirmez. Karar önceliği: güncel kullanıcı talimatı > DEVİR > Kasım görsel referansları > bu plandaki öneriler. Bu plandaki her şey "öneri"dir; çelişkide DEVİR kazanır.

## 1. Bağlayıcı kısıtlar (belgelerden)

| # | Kısıt | Kaynak |
|---|---|---|
| K1 | Her cuma 09.00 Europe/Istanbul; dönem = ertesi cumartesi–cuma; cuma dışı manuel çalıştırmada yaklaşan ilk cmt–cum; özel dönem önceliklidir | DEVİR s.1 |
| K2 | İki ayrı PDF (Ankara, İstanbul): A4 dikey, ≤3 sayfa, vektörel, seçilebilir Türkçe metin, kart bütünü tıklanabilir doğrudan etkinlik URL'si | DEVİR s.1–3 |
| K3 | Sayfa sistemi: 01 Müzik, 02 Sahne, 03 Keşif + Yıldızlar (alt yarı, 4–6 kart, tek başına sayfa değil) | DEVİR s.3 |
| K4 | Tasarım kodu sabit; her hafta yeniden tasarlanmaz. Palet/tipografi/ölçüler `TASARIM_REFERANSI.md` | DEVİR s.3 |
| K5 | Ücretsiz/Tükendi/İptal/Ertelendi yalnızca kaynak açıkça doğruladığında; "Fiyat —", "Saat teyitsiz" görünür etiketleri; `+` ve `*` dipnotlu | DEVİR s.2 |
| K6 | Her kaynak için durum: tarandı / sonuç yok / erişim engeli / kısmi erişim. Erişilmeyen kaynak taranmış sayılmaz | DEVİR s.2 |
| K7 | Yıldızlar: 7 gün sınırı yok, yalnızca resmî kesin tarih/şehir/mekân; "yeni duyuru/satış açıldı/durum değişti" yalnızca tarihli resmî kanıt + önceki kayıt varsa | DEVİR s.4 |
| K8 | Ücretli API yok, ek harcama yok, **GitHub Actions yok**, erişim engeli aşma yok | Kullanıcı + CLAUDE.md |
| K9 | Yayın kapısı geçilmeden çıktı yayınlanmaz; iPhone testi yapılmadıysa iddia edilmez; **gerçek iki şehir pilotu ve kabul testi olmadan "tamamlandı" denmez** | DEVİR s.4, CLAUDE.md |
| K10 | Eski haftaların etkinlik/tarih/fiyatı yeni içerik olamaz | DEVİR s.1 |

## 2. Eksikler ve bloklayıcılar (tasarımı tahmin etmiyoruz)

1. **`references/` yok.** Eksikler: Ankara + İstanbul 3–9 Kasım onaylı PDF'ler, 6 Kasım Ankara üretim promptu DOCX, 5–11 Aralık son iki PDF. Görsel regresyon testi ve şablon sabitleme bunlara bağlı.
2. **İstanbul HEX renkleri tanımsız** (DEVİR: "uydurulmaz"). Yalnızca referans PDF'den örneklenerek çıkarılır; PDF gelene dek İstanbul şablonu tamamlanamaz.
3. **Lato yazı tipi dosyaları** depoda yok. Lato SIL OFL lisanslıdır; `assets/fonts/` altına eklenmeli (indirme veya kullanıcı yüklemesi).
4. **Önceki haftaların Yıldızlar kayıtları yok.** İlk raporda geçmiş karşılaştırması yapılamaz; PDF bunu dürüstçe yazar (K7).
5. **Çalışma ortamı kararı** (bölüm 6) verilmedi.

## 3. Erişilebilirlik değerlendirmesi

### 3.1 Bu oturumda ölçüm sonucu

Bu bulut oturumunun ağ izin listesi boş (yalnızca paket yöneticileri); 20 kaynağa yapılan tüm istekler proxy tarafından 403 ile reddedildi (`no rule or network setting allows this host`). Bu **sitelerin davranışı değil, sandbox kısıtıdır**; bu nedenle **hiçbir kaynağın gerçek erişilebilirliği ölçülmedi**. Ağ ayarı değiştirilmedi.

Sonuç: erişilebilirlik sınıflandırması bu planda **hipotezdir**; gerçek sınıf, Faz 0'daki `probe` komutuyla, işin gerçekten çalışacağı ortamda ölçülüp `config/sources.yml` içine yazılır.

### 3.2 Sınıflar ve beklenen dağılım (hipotez — Faz 0'da doğrulanacak)

| Sınıf | Tanım | Toplama yöntemi | AI gerekir mi | Hipotez (ölçülmedi) |
|---|---|---|---|---|
| **A** | Düz HTML / JSON-LD (`schema.org/Event`) / sitemap / RSS / açık JSON uç noktası | `requests` + ayrıştırıcı, tamamen kod | Hayır | Belediye ve devlet kurumu siteleri, bazı müze/mekân siteleri, bazı bilet dizinleri |
| **B** | Sayfa JS ile oluşuyor ama sayfanın kullandığı JSON uç noktası kamuya açık | Aynı uç noktayı nazikçe çağır (robots/ToS'a uygunsa) | Hayır | Bazı bilet platformları ve büyük mekânlar |
| **C** | Yalnızca tarayıcı render'ıyla okunabilir | Playwright (yerelde kuruluysa) | Hayır, ama kırılgan | Düşük öncelik; yalnızca A/B ile kapsama yetmezse |
| **D** | Bot koruması / giriş / ToS yasağı / robots yasağı | **Otomatik erişilmez.** Durum `erişim_engeli` kaydedilir | Evet: AI/insan araştırması, yalnız izinli yoldan | Büyük bilet platformlarının bir kısmı olabilir |
| **E** | Yalnızca sosyal medya / PDF afiş / görsel | Toplama yok | Evet (yorumlama) | Bağımsız sahneler, bazı kafeler |

Kurallar: robots.txt'e uyulur; tanımlayıcı User-Agent; kaynak başına düşük istek hızı ve önbellek; CAPTCHA/bot korumasını **aşmak yok** (CLAUDE.md). Bir kaynak D çıkarsa DEVİR'in öngördüğü gibi "erişim engeli" olarak PDF araştırma notunda görünür.

**Kritik tasarım sonucu:** Bilet platformları hem D'ye en yakın hem de "yetkili satış platformu" olarak fiyat/satış durumu için en değerli kaynaklar. Bu yüzden hat, "resmî mekân/organizatör sayfası" ile "bilet platformu" kanıtını ayrı alanlarda tutar; kod yalnızca erişebildiği kanıtı doğrulanmış sayar.

## 4. Yapay zekâ gerektiren ve gerektirmeyen işlemler

| İşlem | Yöntem | AI |
|---|---|---|
| Dönem hesabı (K1), tarih/saat normalizasyonu, TSİ | kod | Hayır |
| Kaynak envanteri ve kapsama durumu | `sources.yml` + `probe` | Hayır |
| A/B sınıfı toplama, JSON-LD/sitemap ayrıştırma | kod | Hayır |
| Şema doğrulama, zorunlu alanlar, URL biçimi/şehir/tarih eşleşmesi | kod | Hayır |
| URL canlılık (HTTP 200, 404/ana sayfa/arama sonucu tespiti) | kod | Hayır |
| Tekilleştirme ve seans birleştirme | kod (normalize ad + mekân + tarih anahtarı; belirsizlikler `review` kuyruğuna) | Hayır |
| Fiyat karşılaştırma (aynı seans/kategori/hizmet bedeli) | kod; eşleşmeyen kayıt "karşılaştırılamadı" | Hayır |
| Durum etiketleri (ÜCRETSİZ/TÜKENDİ/İPTAL/ERTELENDİ) | kural: yalnız kanıtlı kaynak alanından | Hayır |
| Kategori eşleme, sıralama, Hafta Sonu 3 Seçim, kota/dengeleme | kural tabanlı puanlama (nitelik, bağımsız, ücretsiz/ekonomik bonusu) | Hayır |
| Yıldızlar geçmişi, diff ("yeni/satış açıldı/durum değişti") | `data/stars.json` snapshot + kod | Hayır |
| PDF üretimi, bağlantı ek açıklamaları, sayfa sayısı, taşma, metin/URI çıkarımı, regresyon | ReportLab + pypdf + pdftotext/pdftoppm | Hayır |
| Kısa başlık (satır sığmıyor) | kod: alias tablosu + akıllı satır kırma; sığmazsa kart `review` kuyruğuna | Yalnız istisna |
| **D/E sınıfı kaynaklardan aday keşfi ve doğrulama** | sınırlı "boşluk özeti" (gap brief) → şemalı JSON | **Evet** |
| **Yıldızlar'ın açık web keşfi** (haber/sanatçı duyuruları) | önce kod: bilet sitesi "yakında/çok satanlar" ve resmî duyuru sayfaları; kalanı için | Kısmen |
| Belirsiz/çelişkili kayıtların yorumu | `review` kuyruğu | Yalnız istisna |

Hedef: AI yalnızca **boşluk özeti** üzerinde çalışır — kodun dolduramadığı kaynaklar ve kategoriler. AI hiçbir zaman PDF'e doğrudan yazmaz; çıktısı aynı JSON şemasından ve aynı doğrulayıcılardan geçmek zorundadır. AI'ın ürettiği her kayıt kanıt URL'si ve kontrol tarihi taşımadan kabul edilmez.

## 5. Mimari (sade)

Tek komutla çalışan, katmanları ayrı bir Python hattı. Veritabanı, sunucu, kuyruk, çerçeve yok; her şey dosya ve JSON.

```
config/sources.yml      kaynak envanteri: id, şehir, tür, sınıf(A–E), toplayıcı, robots notu, öncelik
config/rules.yml        kategori eşleme, puanlama ağırlıkları, kısa başlık alias'ları
config/design.yml       onaylı palet/ölçüler/punto (TASARIM_REFERANSI'ndan; İstanbul HEX'leri referanstan)
radar/
  period.py             dönem hesabı (K1)
  schema.py             Event/Star/ScanLog JSON şeması + doğrulayıcı
  collect/              probe.py, http.py (robots, hız sınırı, önbellek), toplayıcılar (jsonld, sitemap, rss, site-özel)
  normalize.py          tarih/saat/fiyat/durum normalizasyonu, ilçe/mekân eşleme
  dedupe.py             tekilleştirme/seans birleştirme
  stars.py              Yıldızlar geçmişi ve diff
  select.py             seçki, puanlama, Hafta Sonu 3 Seçim
  render/               ReportLab şablonu (sabit), kart/sayfa bileşenleri
  gate.py               yayın kapısı (bölüm 7)
  gapbrief.py           AI için boşluk özeti üret / AI çıktısını içe al
scripts/                ince CLI giriş noktaları (probe, collect, build, gate, run_week)
data/weekly/YYYY-MM-DD/ {ankara,istanbul}.json + scan_log.json + raw/ (önbellek, git dışı)
data/stars.json         kalıcı Yıldızlar geçmişi (yalnızca ekleme; snapshot'lar)
assets/fonts/           Lato (OFL)
references/             onaylı örnek PDF'ler (kullanıcı yükler)
templates/              (render kodunun dışında kalan statik varlıklar: motif SVG'leri)
tests/                  birim + sözleşme + kabul + regresyon
output/                 Ankara_Etkinlik_Radari_*.pdf, Istanbul_Etkinlik_Radari_*.pdf
```

Akış: `period → collect(A/B) → normalize → dedupe → gap brief → [AI/insan, isteğe bağlı] → ingest → validate → stars diff → select → render → gate → output`. Her adımın girdisi/çıktısı diskte JSON; herhangi bir adım tek başına yeniden çalıştırılabilir. Kapı geçilmezse PDF `output/`a yazılmaz; hata `data/weekly/.../gate_report.json`'a loglanır (DEVİR "doğrulanmamış çıktı yayınlama").

Tasarım notu: DEVİR `scripts/` altında normalize/validate/render öneriyor; test edilebilirlik için mantık `radar/` paketinde, `scripts/` ince CLI olarak kalır. Bu yalnızca dosya yerleşimi önerisidir, tasarım kararı değildir.

## 6. Çalışma ortamı seçenekleri (karar gerekli)

GitHub Actions kullanılmayacağı için zamanlama dışarıda kalır. Bu oturumun bulut kutusu geçicidir ve ağ izin listesi boştur; kalıcı zamanlayıcı olamaz.

| Seçenek | Artı | Eksi |
|---|---|---|
| **S1. Kullanıcının kendi bilgisayarı** (cron/launchd/Task Scheduler) | Ek ücret yok; ağ sorunu yok; `probe` gerçek ortamı ölçer; PDF doğrudan yerelde | Cuma 09.00'da makinenin açık olması gerekir; AI adımı (D/E) için yine elle ChatGPT/Claude adımı |
| **S2. Claude'da zamanlanmış görev** (bulut) | Cihazdan bağımsız; AI adımı aynı yerde | Abonelik kotası tüketir (API ücreti değil ama sıfır değil); ağ izin listesine ~20+ host eklenmeli; ayrı onay gerekir |
| **S3. Yarı otomatik** (önerilen başlangıç) | Kod her şeyi hazırlar; kullanıcı yalnızca tek komut çalıştırır (cuma sabahı) ve gerekirse boşluk özetini AI'a yapıştırır | Tam otomasyon değil; ama minimum müdahale ilkesine en yakın güvenli başlangıç |

Öneri: **S3 ile başla**, Faz 5 pilotunda ölçülen D/E oranına göre S1 veya S2'ye geç. Ölçülen A/B kapsaması yüksekse AI adımı neredeyse sıfırlanır ve S1 tam otomatik olur. Hiçbir zamanlayıcı onayınız olmadan kurulmaz (DEVİR s.4).

## 7. Yayın kapısı (gate) — otomatik kontroller

DEVİR s.4 maddelerinin kodlanmış hâli. Hepsi geçmeden çıktı yazılmaz:

1. İki şehir de doğru dönem aralığında; Yıldızlar dışı tüm kartlar dönem içinde.
2. Her kartta tarih, saat (veya "Saat teyitsiz"), mekân/ilçe, fiyat (veya "Fiyat —"), doğrudan etkinlik URL'si, kanıt kaydı; URL şehir/tarihle çelişmiyor; ana sayfa/arama/404/genel takvim URL'si reddedilir.
3. Tekrarsızlık (aynı seans iki kez yok).
4. ÜCRETSİZ/TÜKENDİ/İPTAL/ERTELENDİ → kanıt alanında kaynak ifadesi şart.
5. Yıldızlar: kesin tarih+şehir+mekân+resmî URL; "yeni/satış açıldı/değişti" etiketi → önceki kayıt + tarihli kanıt şart; geçmiş yoksa metin otomatik "karşılaştırma yapılamadı".
6. PDF: açılıyor, A4, ≤3 sayfa, Türkçe karakter seti (İ ı Ş ş Ğ ğ Ç ç Ö ö Ü ü) metin çıkarımında bozulmuyor, URI ek açıklamaları kart sayısıyla eşleşiyor, yazı tipleri gömülü, dosya boyutu eşiği altında.
7. Taşma/çakışma: sayfa sınırı ve kart sınırı geometrisi render sırasında ölçülür; `pdftoppm` ile sayfa görselleri üretilir.
8. Referans regresyonu: sabit sahte veriyle üretilen sayfalar, onaylı Kasım sayfalarına yerleşim ölçüleri (bant yüksekliği, sütun/boşluk, punto) ve piksel/yapı farkı eşiğiyle karşılaştırılır. Görsel insan incelemesi pilotta yapılır.
9. Araştırma notu: tarih, erişim engeli olan kaynaklar, "fiyat/kapasite değişebilir" notu, teyit eksikleri sayfa 3'te mevcut.

Yapılamayanlar: gerçek iPhone testi otomatik yapılamaz; yapılana dek PDF/rapor "iPhone'da test edildi" demez.

## 8. Aşamalı kurulum planı

Her faz sonunda kullanıcı onayı. Faz numaraları bağımlılık sırasıdır.

### Faz 0 — Temel ve ölçüm (ağ gerektirir)
- Depo iskeleti, `pyproject`/`requirements` (reportlab, pypdf, requests, beautifulsoup4, pyyaml, jsonschema, pytest; hepsi ücretsiz), Lato eklenmesi.
- `config/sources.yml`: DEVİR s.2'deki Ankara ve İstanbul kaynakları; hiçbir kurumun programı "var sayılmaz".
- `probe` komutu: her kaynak için robots, HTTP durumu, JSON-LD/sitemap/RSS varlığı, bot koruma işaretleri → sınıf önerisi A–E. **Gerçek çalışma ortamında** çalıştırılır.
- Kullanıcıdan: `references/` yüklemesi, çalışma ortamı kararı (bölüm 6).
- Çıkış ölçütü: her kaynağın ölçülmüş sınıfı; kapsama raporu; AI payı tahmini.

### Faz 1 — Veri çekirdeği (ağsız, tamamen testli)
- `period.py`, `schema.py`, `normalize.py`, `dedupe.py`, `stars.py`, `select.py`, `gate.py` (veri kuralları).
- Birim testleri: dönem hesabı (4 Aralık → 5–11 Aralık örneği, cuma dışı, özel dönem), TSİ/DST, tekilleştirme, durum kanıtı kuralları, Yıldızlar diff (geçmiş yok / yeni / satış açıldı / durum değişti).
- Çıkış ölçütü: sahte veriyle uçtan uca JSON → doğrulanmış JSON.

### Faz 2 — PDF şablonu (referanslara bağlı)
- ReportLab sabit şablon, üç sayfa, her iki şehir kimliği. İstanbul renkleri referans PDF'den örneklenir (uydurma yok).
- Sahte veriyle üretim; akıllı satır kırma; taşma ölçümü; Kasım referanslarına regresyon.
- Çıkış ölçütü: Kasım sayfalarıyla yan yana karşılaştırma; **kullanıcı görsel onayı ile şablon kilitlenir**.

### Faz 3 — Toplayıcılar (A/B)
- Faz 0'da A/B çıkan kaynaklar için önce genel toplayıcılar (JSON-LD, sitemap, RSS), sonra kaynağa özel olanlar; her biri kayıtlı HTML örnekleriyle (fixture) testli, canlı ağ testleri ayrı işaretli.
- Her hafta `scan_log.json`: tarandı / sonuç yok / erişim engeli / kısmi.
- Çıkış ölçütü: A/B kaynaklarının kapsama yüzdesi ve hafta başına kanıtlı aday sayısı raporu.

### Faz 4 — Boşluk özeti ve AI içe aktarma
- `gapbrief`: kodun dolduramadığı kaynaklar/kategoriler/Yıldızlar için kısa, sabit şablonlu görev metni + beklenen JSON şeması.
- `ingest`: AI/insan çıktısını şema + kanıt kuralıyla doğrular; kanıtsız kayıtları reddeder.
- Çıkış ölçütü: yapıştır-ve-doğrula döngüsü; AI payı tek oturumla sınırlı.

### Faz 5 — Gerçek pilot ve kabul
- Gerçek veriyle iki şehir PDF'i (ör. 12–18 Aralık dönemi; ilk gerçek cuma 11 Aralık). Yayın kapısı tüm maddeleri geçmeli.
- Kabul testleri 5–11 Aralık sorunlarından türetilir: genel takvime/ikincil kaynağa bağlı kart yok; fiyat karşılaştırması durumu açık; önceki hafta Yıldızlar yokken dürüst ifade; Yıldızlar sayfa 3'ün alt yarısında, tek başına sayfa değil; Sayfa 1–2 Kasım yerleşimine uygun; ilk üretimde tüm dosyalar tamamlanıyor.
- Kullanıcı iPhone'da açıp doğrular (otomatik yapılamaz).
- Çıkış ölçütü: iki şehir PDF + kapı raporu + kullanıcı onayı. **Bu aşama bitmeden "tamamlandı" denmez.**

### Faz 6 — Zamanlama (yalnızca onayla)
- Seçilen ortama (S1/S2) göre tek komut `run_week` ve zamanlama; Actions yok.

## 9. Riskler

| Risk | Etki | Önlem |
|---|---|---|
| Büyük bilet platformları (Biletix/Passo/Mobilet vb.) otomatik erişime kapalı olabilir | Fiyat/satış kanıtı zorlaşır | Erişilemeyen kaynak "erişim engeli" yazılır; engel aşılmaz; resmî mekân sayfası + insan/AI adımı |
| Site yapısı değişir, toplayıcı kırılır | Kapsama düşer | Fixture testleri, kaynak başına sağlık metriği, `scan_log` uyarısı |
| Referanslar gelmeden şablon | Yanlış tasarım | Faz 2 referans gelene dek başlamaz |
| Tam otomasyon beklentisi vs. D/E kaynakları | Minimum müdahale hedefi sınırlı | Faz 0 ölçümü ve S3 ile dürüst başlangıç |
| Yıldızlar'da yanlış "yeni" iddiası | Güven kaybı | Yalnız snapshot diff + tarihli resmî kanıt |
| Robots/ToS ihlali | Hukuki/itibar | robots'a uyum, düşük hız, önbellek, kaynak başına ToS notu |

## 10. Onay için kararlar

1. **Çalışma ortamı**: S3 ile başlayıp pilot sonrası S1/S2 mi? (öneri) Yoksa doğrudan S1 mi?
2. **`references/` yüklemesi** ve Lato dosyaları — Faz 2 ve İstanbul renkleri buna bağlı.
3. **Faz 0 probunun** gerçek ortamda (kendi bilgisayarınızda) çalıştırılması; bulut oturumunda yapılacaksa yalnızca prob için sınırlı host izni.
4. `radar/` paket yerleşimi (bölüm 5 notu).
