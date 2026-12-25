# Soru bankası devir notu

Mustafa'nın MF Odak "Matematiğin İzinde" sorularını konu konu mustafaktoriyel.com'a koyuyoruz. Her konu bir Blogger yazısı.
Örnek (yayında, tasarımı onaylı): https://www.mustafaktoriyel.com/2026/12/9-sinif-mutlak-deger-sorulari.html

## Mustafa'nın kararları
- **24 Aralık: Soruları baştan ÇÖZME, yeniden denetleme.** Hepsi modüle girerken çözülüp denetlendi. Bu iş kopyalamadır, az kota harcamalı.
- Tasarım onaylandı: ekranda tek soru, 10'arlık testler, numara şeridi, sonuç, "yanlışlarımı tekrar çöz", listeleme. **Tasarımı yeniden açma.**
- Tarihi gelmemiş (`ilk`) sorular da konur; oyunu bozacağı itirazı yersiz.
- PDF değil, web yazısı. Modüle (odak deposu) dokunulmaz, sorular yalnızca kopyalanır.
- **24 Aralık 15:16: Partiler yayından önce ona GÖSTERİLMEZ, onay beklenmez.** Deneme (`yayin.py` `--yayinla`’sız) hatasızsa doğrudan yayınla, sonunda adresleri ve çıkarılan/düzeltilen soruları kısaca yaz. Deneme hata verirse yayınlama, ona söyle.
- Oturumu **Sonnet** ile aç; Opus gerekmez.
- Kısa ve düz konuş, kendi kafana göre kapsam değiştirme.

## Kurulum
- `pdf` deposu (yazma izniyle) ve `odak` deposu (yalnız okuma). Bağlı değilse add_repo ile iste.
- `pdf`'de **`claude/baslik-guncelleme-1223`** dalında çalış: Blogger'a yazan iş yalnız bu dala gönderince çalışır. Önce `git fetch origin main && git merge FETCH_HEAD`. Zorla gönderme yok.
- `git clone --depth 1 https://github.com/mustafaktoriyel-11/odak /tmp/odak`
- Kabuk siteye erişemez (403), canlı kontrol WebFetch ile (`?x=1` ekleyerek).

## Bir partinin adımları (`kaynak/soru-bankasi/` içinde)
Betikler kota harcamaz. Soru listelerini (`/tmp/dene/*.txt`) ana modele okutma.
1. Her konu için `python3 cek.py 10.3.1 10-asal-carpanlar` → soruları kopyalar, testlere bölünmüş `konular/<ad>.py` taslağını açar. 70'ten kalabalık konu: `... 1/2` ve `... 2/2`, iki ayrı adla.
2. `python3 tara.py <ad1> <ad2> <ad3>` → yalnız riskli soruları listeler, yalnız bunlara bak:
   - ARALIK: "hangi aralıkta" kökünde başka bir şık doğru aralığın içinde kalıyorsa iki doğru vardır; `DUZELT` ile kökü "en geniş aralık ... hangisidir?" yap.
   - ALGORİTMA: 9.5.1 ve 10.5.2 dışındaki konularda `TESTLER`'den çıkar, `CIKAR`'a sebebiyle yaz.
   - KOPYA?: sayılar dışında aynı kök; gerçekten aynıysa birini çıkar.
3. **Tek bir Haiku ajanı** üç taslağın boş alanlarını doldurur. Ona örnek olarak yalnız `konular/9-sayi-kumeleri.py`'nin baş kısmını ver; soru çözdürme.
   - `TARIH` o günkü yıl/ay. `BASLIK` "<n>. Sınıf <Konu> Soruları ve Çözümleri". `ADRES` Türkçe harfsiz, en çok 39 harf. `KART` soru ve test sayıları gerçek sayıyla tutmalı (soru çıkarıldıysa düzelt).
   - `ANLATIM`: adresler `kaynak/sinif-sayfalari/uret.py` içindeki `K`; uygun yazı yoksa `None`.
   - `YAZILI`: konu 2. yazılı kapsamındaysa örnekteki cümle, bağlantıdaki sınıf numarası değişir (`P(n)`); değilse boş.
   - `HATIRLATMA`: 3-5 kısa kural, `$...$` ile. Bunları ana model okur; yeni yazılan tek metin budur.
4. `python3 uret.py <ad>` ve `python3 dene.py <ad>` → `TAMAM` demeli. 320 genişlikte tek tük taşma önemsiz.
5. Ana model konu başına bir görüntüye bakar: en çok şekilli test (`/tmp/dene/<ad>-test<k>.png`). Çizgiye binen, okunmayan yazı varsa `SEKIL` ile düzelt; küçük kusuru bırak.
6. `python3 yayin.py <ad1> <ad2> <ad3>` (deneme, siteye yazmaz). `SONUÇ: success` ise aynı komut `--yayinla` ile; her satır `TAMAM` ya da `ATLANDI` olmalı.
7. Bir yazıya WebFetch ile bak, açılıyor mu.
8. Aşağıdaki tabloda partiyi işaretle, commit + iki dala gönder. Yeni adresleri Mustafa'ya kod bloğunda ver (Search Console).

## Blogger yazı açma sınırı
24 Aralık'ta 6. yazıda 429 (`rateLimitExceeded`) geldi; aynı gün başka oturum da yazı açıyordu. 25 Aralık’ta görüldü: sınır art arda 5’ten çok yazıda çıkıyor; 7-8 dk arayla 4’erli gruplar sorunsuz (`sur.py` böyle yapar). 429 gelirse zorlama: açılanlar kalır, ertesi gün aynı `yayin.py ... --yayinla` komutu açılmış olanları `ATLANDI` diye geçer. O arada sınıf sayfasında ölü kart kalmasın diye açılamayanın `blogger/yazilar/` HTML'ini sil, komutu yalnız açılanlarla çalıştır.

### Bekleyen 13 yazı (25 Aralık 2026)
Konu dosyaları doldurulmuş ve `dene.py` ile denetlenmiş durumda; yeniden hazırlama, yalnız yayınla (HTML'i `yayin.py` üretir):
`python3 yayin.py 11-korelasyon-yorumlari 11-logaritmik-fonksiyonlar 11-ustel-logaritmik-problemler 11-bileske-fonksiyon-1 11-bileske-fonksiyon-2 11-fonksiyonlarda-dort-islem-1 11-fonksiyonlarda-dort-islem-2 12-cemberin-analitigi 12-turevin-uygulamalari-1 12-turevin-uygulamalari-2 12-belirsiz-integral 12-belirli-integral-1 12-belirli-integral-2` (önce böyle, sonra `--yayinla`).

## Modülde de düzeltilecekler (odak deposu, bu işten ayrı)
- 9-0127, 9-0111, 9-0074, 9-0585: "hangi aralıkta" kökünde birden çok doğru şık var; yeni kökler konu dosyalarındaki `DUZELT`'te.

## Dikkat
- "Hangi aralıkta" sorularında alt aralık olan şık da doğru sayılır; kökü "en geniş aralık" yap.
- Yan yana şıklar (`kisa`) sığmazsa konu dosyasına `UZUN={'<id>'}` yaz.
- `latex.py` tanımadığı komutta hata verir; komutu tabloya ekle, elle HTML yazma.
- `ADRES` Türkçe harfsiz ve en çok 39 harf (Blogger ı'yı siler, uzunu keser).
- `9-mutlak-deger` için `uret.py`'yi `--cikti`'siz çalıştırma: yayındaki sürüm eski üreticiyle çıktı, kaynak dosyası canlıyla aynı kalmalı.
- 9. sınıf matematik ortak yazılısı 6 Ocak 2027 (MEB takvimi). Kapsam: 9.1.2'den 9.3.1'e kadar. Kılavuz çıkarsa kapsamı ondan doğrula.
- Yazının içindeki bağlantılar yayında olmayan bir adrese giderse yayın durur.
- `yks-sira`, geometri yazıları ve `is.json` başka oturumların işi, dokunma.

## Partiler
Soru sayıları 23 Aralık 2026'ya ait, modül büyüdükçe artar.

| Parti | Konular (no, ad, soru) | Durum |
|---|---|---|
| 0 | 9.2.2 mutlak değer 40 | yayında, 23 Aralık |
| 1 | 9.2.1 dogrusal-fonksiyon 48 · 9.2.3 denklem-esitsizlik-problemleri 44 · 9.3.1 ucgende-aci-kenar 41 | yayında, 24 Aralık |
| 2 | 9.1.2 araliklar 40 · 9.1.3 sayi-kumeleri 33 · 9.1.4 islem-ozellikleri 41 | yayında, 24 Aralık |
| 3 | 10.3.1 asal-carpanlar 38 · 10.3.2 ebob-ekok 38 · 10.3.3 bolumden-kalanlar 36 | yayında, 24 Aralık |
| 4 | 10.1.3 ucgenin-alani 38 · 10.1.4 sinus-kosinus-teoremi 37 · 10.4.1 fonksiyonlar 40 | yayında, 24 Aralık |
| 5 | 11.2.2 ozel-dortgenler 40 · 11.2.3 icbukey-disbukey 37 · 11.2.4 disbukey-cokgenler 62 | yayında, 24 Aralık |
| 6 | 11.2.1 dortgenler 71 (iki sayfa) · 11.2.5 cokgen-problemleri 41 · 11.3.1 trigonometrik-fonksiyonlar 62 | yayında, 24 Aralık |
| 7 | 12.1.2 logaritma 47 · 12.1.3 ustel-logaritmik-denklemler 47 · 12.2.1 diziler 49 | yayında, 24 Aralık |
| 8 | 12.3.1 toplam-fark-formulleri 62 · 12.3.2 trigonometrik-denklemler 58 · 12.1.1 ustel-fonksiyon 38 | yayında, 24 Aralık |
| 9 | 9.1.1 uslu-koklu 45 · 9.4.1 geometrik-donusumler 30 · 9.4.2 eslik-benzerlik 44 | yayında, 24 Aralık |
| 10 | 9.4.3 benzer-ucgenler 30 · 9.4.4 tales-oklid-pisagor 53 · 9.4.5 benzerlik-problemleri 42 | yayında, 24 Aralık |
| 11 | 10.1.1 trigonometrik-oranlar 39 · 10.1.2 yardimci-elemanlar 42 · 10.4.2 karesel-fonksiyonlar 44 | yayında, 24 Aralık |
| 12 | 10.4.3 karekok-fonksiyonlar 43 · 10.4.4 rasyonel-fonksiyonlar 43 · 10.4.5 ters-fonksiyonlar 62 | yayında, 24 Aralık |
| 13 | 11.3.2 trigonometrik-denklemler 43 · 11.4.1 ustel-fonksiyonlar 38 · 11.4.2 logaritma 26 | yayında, 25 Aralık |
| 14 | 12.4.1 donusumler 37 · 12.5.1 limit-sureklilik 51 · 12.5.2 turev 104 (iki sayfa) | yayında, 25 Aralık |
| 15 | 9.5.1 algoritma 70 · 9.5.2 mantik 41 · 9.7.1 + 9.7.2 olasilik 18+30 | yayında, 25 Aralık |
| 16 | 9.6.1 veri-dagilimi 100 (iki sayfa) · 9.6.2 veri-yorumlari 14 (9.6.1'e ekle) | yayında, 25 Aralık |
| 17 | 10.2.1 + 10.2.2 kategorik-veri 34+20 · 10.4.6 fonksiyon-problemleri 49 · 10.5.1 sayma 59 | yayında, 25 Aralık |
| 18 | 10.5.2 algoritma 38 · 10.6.1 noktalar-arasi-uzaklik 52 · 10.6.2 dogru-denklemi 34 · 10.7.1 kosullu-olasilik 30 | yayında, 25 Aralık |
| 19 | 11.1.1 serpme-diyagrami 53 · 11.1.2 korelasyon-yorumlari 40 · 11.4.3 logaritmik-fonksiyonlar 56 | serpme yayında; korelasyon + logaritmik **hazır, yayın bekliyor** (429) |
| 20 | 11.4.4 ustel-logaritmik-problemler 61 · 11.5.1 bileske-fonksiyon 79 (iki sayfa) | **hazır, yayın bekliyor** |
| 21 | 11.5.2 fonksiyonlarda-dort-islem 73 (iki sayfa) · 12.7.1 cemberin-analitigi 32 | **hazır, yayın bekliyor** |
| 22 | 12.5.3 turevin-uygulamalari 92 (iki sayfa) · 12.6.1 belirsiz-integral 62 | **hazır, yayın bekliyor** |
| 23 | 12.6.2 belirli-integral 110 (iki sayfa) | **hazır, yayın bekliyor** |

Dosya adı `<sınıf>-<ad>` olur: `9-dogrusal-fonksiyon`. Birleşik konularda her numara için ayrı `cek.py` çalıştır, soruları tek dosyada topla.

**5-8. sınıf ve bekleyen 13 lise yazısı: `DEVIR-ORTAOKUL.md`.** Mezun soruları 9-12’den seçme olduğu için taşınmaz.
