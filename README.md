# Ankara & İstanbul Etkinlik Radarı

Her cuma 09.00'da (İstanbul saati) iki şehir için ayrı, en fazla 2 sayfalık, tıklanabilir PDF ve aynı veriden beslenen bir [etkinlik takvimi](https://claude.ai/artifact/T42Jh4yrnqoypGU6acghNX).

## Durum (22 Aralık 2026)
- Takvim yayında, iki şehrin kayıtları içinde. Güncelleme şimdilik elle yapılıyor.
- Ankara PDF tasarım örneği hazır (`design/`). İstanbul'un mavi sürümü ve gerçek verili PDF henüz yok.
- Otomatik haftalık tarama ve testler henüz yok.

## Dosyalar
| Yol | İçerik |
|---|---|
| [docs/KARARLAR.md](docs/KARARLAR.md) | Güncel kararlar. Başka belgeyle çelişirse bu geçerlidir |
| [docs/PLAN.md](docs/PLAN.md) | Kalan işler ve kurallar |
| [docs/KAYNAKLAR.md](docs/KAYNAKLAR.md) | Taranacak siteler ve izin durumları |
| [docs/DEVIR.md](docs/DEVIR.md) | İlk devir belgesi (araştırma ve doğruluk kuralları) |
| `takvim/` | Takvim sayfası (`index.html`), etkinlik listeleri (`*.txt`), veri üretici |
| `design/`, `assets/fonts/` | PDF şablonu, örnek PDF ve yazı tipleri |

Takvim verisini yeniden üretmek için: `python3 takvim/ornek_takvim.py`

Ücretli API, ek harcama ve GitHub Actions kullanılmaz.
