# Soru bankası yayını: kalan lise + 5-8. sınıf (devir notu)
Mustafa 25 Aralık 2026'da sohbette söyledi: "Bana bir şey sormadan tek seferde halletsin her şeyi, bütün soruları taşıyana kadar durmasın."

Hazırlık BİTTİ. MF Odak'taki 5-8. sınıf soruları (3.251) 71 sayfaya bölündü; 3.247'si sayfalarda, 4'ü program dışı diye çıkarıldı. Her sayfa üretildi, telefonda çözdürüldü (`dene.py` 71/71 TAMAM). Bekleyen 13 lise yazısı da hazır.
**Yeni oturumun işi yalnız yayımlamak.** Soru çözme, sayfa hazırlama, tasarım değiştirme, alt ajan açma yok.

## Kurulum
1. `mustafaktoriyel-11/pdf` deposunu yazma izniyle bağla, TAM klonla (`--depth` yok).
2. `git checkout -B yayin origin/main`. odak deposu gerekmez.
3. `cd kaynak/soru-bankasi && python3 sur.py --durum`

## Döngü
`python3 sur.py` komutunu **10 dakika (600000 ms) zaman sınırıyla, ön planda** çalıştır, bitince yeniden çalıştır. Her çalışma en çok 4 yazı açar; arayı kendi bekler, main'i ve dalı kendi birleştirir ve gönderir, sınıf sayfasına kartları kendi ekler.
- `TAMAM`: yeniden çalıştır.
- `SINIR` / `BEKLE`: Blogger sınırı. Hata değil; yeniden çalıştır, komut bekler. Oturum açık kalamıyorsa send_later ile 60 dk sonrasına kendine mesaj kur ("sur.py'ye devam") ve turu bitir. Mesaj gelince döngüye dön.
- `DUR`: aşağıdaki tabloya bak, düzelt, yeniden çalıştır.
- `BİTTİ`: "Bitiş"e geç.
Yaklaşık 20 tur, sınır çıkmazsa 3-4 saat. Turlar arasında yazma; 5 turda bir tek satır ilerleme yeter.

## DUR olursa
| Belirti | Yapılacak |
|---|---|
| merge çakışması | `git status`; başka oturumun dosyasıysa onun sürümünü al (`git checkout --theirs`), soru bankası dosyasıysa bizimkini; commit; yeniden çalıştır |
| `canlı içerik beklenen değil` (sınıf sayfası) | Canlı sayfa depodan farklı. Üzerine yazma. Canlı içeriği `blogger/is.json` ile `sayfa_goster` işiyle al, depodaki dosyayı ona eşitle, main'e gönder, yeniden çalıştır |
| `ÖLÜ BAĞLANTI` | Yazının bağlandığı adres yayında değil; konu dosyasındaki ANLATIM'ı doğru adrese çevir ya da `None` yap |
| `FARK` | Yazı açıldı ama adresi beklenenden farklı. Adresi konu dosyasındaki ADRES ile karşılaştır, ADRES'i gerçek adrese uydur |
| push reddi | Başka oturum araya girmiş; komutu yeniden çalıştır, kendi birleştirir |
Zorla gönderme (`--force`) yok, yazı silme yok, canlı sayfayı elle yazma yok. Aynı hata 3 kez sürerse o sayfayı `ortaokul.py`'deki P'nin sonuna taşı, diğerleriyle devam et, sonunda söyle.

## Kontrol
İlk turdan ve her sınıf bittikten sonra bir yazıyı ve sınıf sayfasını tarayıcıyla aç: ortaokul yeşili, dört şık, şıkka dokununca sonuç, kartlar yerinde.

## Bitiş
`sur.py` BİTTİ deyince `ORTAOKUL-ADRESLER.md` oluşur. Commit, main'e gönder. DEVIR.md'deki "Bekleyen 13 yazı" ve parti 19-23'ü "yayında" yap. Mustafa'ya kısa rapor: kaç yazı açıldı, atlanan varsa hangisi, dört sınıf sayfasının adresi.

## Dosyalar
- `ortaokul.py`: sayfa planı, hatırlatmalar, 6. sınıf düzeltmeleri. Yeniden kurmak gerekirse odak'ı `/tmp/odak`'a klonla, `python3 ortaokul.py` (yayındakilere dokunmaz).
- 6. sınıf programı EBOB/EKOK kavramına girmediği için ifadeler "ortak bölenlerin en büyüğü / ilk ortak kat" oldu. Modüle dokunulmadı.
