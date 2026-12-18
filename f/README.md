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
- Oyuncu yaşı, genel gücü, potansiyeli, kondisyonu, morali, sözleşmesi ve kariyer istatistikleri
- Oyuncu özellikleri: şut, hız, dayanıklılık, pas, dribling, fizik ve defans; pozisyona göre farklı ağırlıkla genel puana ve maç performansına yansır
- İlk 11 kadro ekranında yedeklerin üstünde; oyuncu profili, kaptan/penaltıcı/serbest vuruş/korner görevleri
- Dizilişe göre pozisyon sıralı kadro; kaleci, bekler, stoperler, orta saha ve hücum oyuncuları ayrı gruplarda gösterilir
- Kadro ekranından ilk 11/yedek seçimi ve seçili dizilişin rollerini gözeten otomatik en iyi 11
- 13 diziliş: 4-4-2, 4-3-3, 4-2-3-1, 3-5-2, 3-4-3, 4-1-4-1, 4-5-1, 4-3-2-1, 4-2-2-2, 4-1-2-1-2, 5-3-2, 5-4-1 ve 3-4-2-1
- Temkinli/dengeli/hücum zihniyeti; düşük/normal/yüksek pres; tempo; kısa/dengeli/direkt pas
- Dar/dengeli/geniş hücum, derin/normal/önde savunma çizgisi, alan/adam markajı ve topa sahip olma/dengeli/kontra geçişi
- Taktik uyumu, kondisyon, moral ve oyuncu mevkileri maç gücü ile gol beklentisini etkiler
- Oyuncu seçerek pas-dribling, fizik, şut, defans veya taktik çalışması; tesis seviyesi gelişimi etkiler
- Maç yükü, dayanıklılığa bağlı kondisyon kaybı, fizik ve sağlık ekibine bağlı sakatlık riski/iyileşme
- Kartlar, beş sarı kart cezası, kırmızı kart cezası ve cezalı oyuncu yerine otomatik yedek
- Maç raporu: şut, isabetli şut, xG, topa sahip olma, pas isabeti, korner, faul ve maçın oyuncusu
- Son 100 maçın geçmişi ve lig genelinde gol, asist, clean sheet ve maçın oyuncusu listeleri
- Oyuncu sözleşme teklifleri, imza bonusu, sezon sonunda sözleşmesi biten oyuncular ve serbest oyuncular
- Bilet fiyatı, stadyum kapasitesi, seyirci talebi, maç günü geliri, sponsor, maaş gideri ve yönetim hedefleri
- Rakip scout raporu ve sonraki maça tek seferlik taktik hazırlık avantajı
- Antrenman, altyapı, sağlık ve scouting tesislerini beş seviyeye kadar yükseltme
- Ücretli altyapı denemesi, 25 kişilik kadro sınırı, transfer pazarı ve oyuncu satışı
- Kulüp bütçesi, maç gelirleri, bonservisler ve haftalık maaş giderleri
- Otomatik JSON kayıt ve kaldığın yerden devam

Türkiye lig ve kulüp tanımları `data/world.json`, 11 yeni ülkenin kulüp şablonları ve başlangıç katsayıları `data/countries.json` içindedir. Her kariyerin oyuncu/kadro durumu `career_save.json` içinde saklanır.