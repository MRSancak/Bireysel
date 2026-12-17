# Anadolu Futbol Dünyası

Python 3.9+ ile çalışan, JSON verili ve terminalden oynanan futbol menajerliği oyunu. Harici paket gerekmez.

## Başlatma

Proje klasöründe terminal açıp çalıştır:

```powershell
python manager.py
```

İlk açılışta 12 ülkeden birini ve ülkenin birinci lig kulübünü seç. Kariyer `career_save.json` dosyasına kaydedilir. Önceki sürümün kayıtları açılırken otomatik taşınır.

## Oyun sistemleri

- 12 ülke, ülke başına 6 lig kademesi ve 8 kulüp; toplam 576 kulüp
- Çift devreli sezon, haftalık maç simülasyonu, yerel puan tabloları ve ülke içi yükselme/düşme
- Beş sezonluk ülke katsayısı sıralaması: ilk 4 ülkeye ikişer, kalan ülkelere birer Şampiyonlar Ligi kontenjanı
- 16 takımlı Şampiyonlar Ligi: dört grup, çeyrek final, yarı final ve final
- Avrupa maçı sonuçları ülke katsayısına eklenir ve sonraki sezonların katılım sırasını etkiler
- Oyuncu yaşı, genel gücü, potansiyeli, kondisyonu, morali, değeri, maaşı ve kariyer istatistikleri
- Teknik, fizik ve taktik antrenmanı; oyuncu potansiyeline göre gelişim
- Ücretli altyapı denemesi, 25 kişilik kadro sınırı, transfer pazarı ve oyuncu satışı
- Kulüp bütçesi, maç gelirleri, bonservisler ve haftalık maaş giderleri
- Otomatik JSON kayıt ve kaldığın yerden devam

Türkiye lig ve kulüp tanımları `data/world.json`, 11 yeni ülkenin kulüp şablonları ve başlangıç katsayıları `data/countries.json` içindedir. Her kariyerin oyuncu/kadro durumu `career_save.json` içinde saklanır.