# Takvim

Yayındaki sayfa: https://claude.ai/artifact/T42Jh4yrnqoypGU6acghNX (herkese açık)

## Güncelleme
1. Etkinliği aşağıdaki listelerden uygun olanına yaz.
2. `takvim_uret.py` sonundaki `guncelleme` tarihini değiştir.
3. `python3 takvim/takvim_uret.py`, ardından `python3 tests/test_takvim.py` çalıştır. "Temiz" yazmıyorsa yayımlama.
4. `etkinlikler.json` dosyasını aynı yayın adresine yeniden yükle. `index.html` yalnızca görünüm değişirse yüklenir.
5. Değişikliği GitHub'a gönder.

## Listeler
| Dosya | İçerik | Satır biçimi |
|---|---|---|
| `gunluk_ankara.txt`, `gunluk_istanbul.txt` | Gün gün tam listeler (yeni kayıtlar buraya) | `@ay-yıl`, `#gün`, sonra `saat\|ad\|yer\|fiyat\|tür\|bağlantı` |
| `konserler.txt` | İleri tarihli konserler | `A ya da I\|tarihler\|saat\|ad\|salon kodu\|fiyat\|platform\|bağlantı\|işaret` |
| `sahne_ankara.txt`, `sahne_istanbul.txt` | Tiyatro ve sahne | `günler\|saat\|ad\|yer\|fiyat\|bağlantı` |
| `filmler.txt` | Vizyondaki filmler | `bağlantı\|ad\|Ankara fiyatı\|İstanbul fiyatı\|Ankara günleri\|İstanbul günleri` |
| `secme_ankara.txt` | İlk Ankara seçkisi | `şehir\|tarih\|saat\|tür\|ad\|yer\|fiyat\|bağlantı` |

Tür: `k` konser, `s` sahne, `f` sinema, `g` sergi ve sanat. Günlük listede tür boşsa konserdir; bağlantı boşsa konserbilet gün sayfası yazılır.

Çocuk filtresi: adına `(çocuk)` ya da `(animasyon)` yazılan kayıt kendiliğinden girer; yaş sınırı biliniyorsa `(çocuk, 4+)` yazılır. Aileye uygun bale ve festival adları `takvim_uret.py` içindeki `AILE` kuralındadır.

Geçmiş günlerin satırları takvimde görünmez; güncellerken silinir.

Oyunda her tarih tek tek yazılır; aralık yazılmaz. Film günleri Biletinial şehir listesinde `?date=25-12-2026&enddate=25-12-2026` süzgeciyle okunur.

İlk seçkinin kalan kayıtları, sergiler ve yeni filmler `takvim_uret.py` içindeki `ANKARA`, `ISTANBUL`, `SUREN` ve `FILM` listelerindedir.

Yıl şimdilik kodda sabit: aylar Aralık 2026 – Kasım 2027.
