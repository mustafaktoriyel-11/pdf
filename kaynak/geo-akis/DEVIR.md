# Devir notu – sıradaki konu: Katı Cisimler (TYT Geometri)

Yazıldı: 24 Aralık 2026. **Yalnız bu dosyayı oku** (main dalından; deponun varsayılan dalı eskidir). `yayin-talimat.md`, `brif-genel.md` ve eski brifler OKUNMAZ; gereken her şey burada.

## Durum
- Çember ve Daire yayında: /2026/12/cember-ve-daire-kiris-cevre-aci-teget.html, post id 6325645081099400687. YKS düğmesi bağlandı, Dörtgenler yazısındaki "Sıradaki konu" bağlandı.
- Açık uç: Mustafa'dan telefonda PDF görünümüne ve YKS "Çember ve Daire" düğmesine bakması istendi, henüz yanıtlamadı.
- `main`e başka oturumlar da iş gönderiyor (`kaynak/yazili-akis/`, soru bankası): onların dosyalarına dokunma.
- Kalan son konu: **Katı Cisimler** (prizma, küp, silindir, piramit, koni, küre; kapsamı 8 kutuya sığdır). YKS düğme metni: "Katı Cisimler" (sayfadaki metinle birebir doğrula).
- Şablon (en güncel, onaylı): `kaynak/tyt-cember-ve-daire-konu-ozeti/uret.py`, `…-yeni-nesil-test/uret.py` (+`olc.js`), `kaynak/geo-akis/blog-cember-ve-daire.py`, brif örneği `brif-cember-ve-daire.md`. Çizim kütüphanesi: `sekil.py` (2 boyutlu; cisimlerde gizli ayrıtlar kesikli çizilir).

## Mustafa'nın kararları (değiştirme)
- Özet **şekil odaklı, kelime sayısı az**; Çokgenler özetindeki yoğunluk aşılmaz. "Neden?" paragrafı ve düz yazı çözüm yok. Başlık 2–5 sözcük, kutuda tek kısa cümle, çözüm 1–2 satır işlem.
- 8 kutu, 4 sayfa. Kutu: üstte büyük şekil + formül + tek cümle; altta Örnek 1 | Örnek 2 | Sık hata (✗/✓ iki küçük şekil). Son kutu "Sık Tuzaklar" (2×2).
- Eşit açılar aynı sayıda yayla da gösterilir. Turuncu tema, logo ve başlık kutusu aynı.
- Test 30 soru: nesnenin kendisi çizilir, metin en çok 2–3 satır, ölçüler şekilde, ipucu veren renk yok, kolaydan zora, özetteki sayı/sahne tekrar edilmez.
- Testte **senaryolu yeni nesil sorular araya serpiştirilir** (yaklaşık üçte bir; Çokgenler'de 11).
- Emoji yok, "sen" dili, "YENİ NESİL" etiketi yok.
- "Düzeltelim / değiştirelim" derse önce ne istediğini anla. Söylemeden alternatif üretme. Kusurları o sormadan söyle.
- Onaysız yayın yok. Yayın onayını sorarken işi adıyla say ("yazı Blogger'da yayınlanacak, YKS düğmesi ve önceki yazının bağlantısı güncellenecek; onaylıyor musun?").
- Bu nota yalnız o isteyince yazılır.

## Akış (3 onay)
1. Kısa brif (ana oturum) → özet → göster → ONAY
2. Test → tek bağımsız kontrol → düzeltme → göster → ONAY
3. Blog + kapak → göster ("onaylarsan yayınlanır" diye sor) → ONAY
4. Yayın + YKS düğmesi → kontrol → kısa rapor

## Kota kuralları
- **Her konu yeni bir oturumda**, ana model Sonnet. Opus yalnız çözülemeyen çizim/matematik sorununda.
- Ana oturum betik yazmaz; brif, onay, son bakış ve küçük düzeltme yapar.
- Her iş **yeni** ajana verilir; ajanlar sırayla çalışır.
- Ajana uzun talimat yazma: "DEVIR.md + brif + şablon dosyasını oku, şunu üret" yeter. Rapor en çok 10 satır.
- Sayfaları ikişer birleştir (`convert a.png b.png +append`, 80–110 dpi). Ana oturum her sayfaya bir kez bakar; düzeltmede yalnız değişen yeri kırpar.
- Siteyi tarayıcıda açma; `WebFetch` ile tek soru sor (adresin sonuna `?m=0` eklemek eski önbellek kopyasını aşar).

| İş | Kim | Sınır | Çember'de harcanan (ajan token) |
|---|---|---|---|
| Brif (en çok 25 satır) | Ana oturum | – | – |
| Özet (8 kutu) | 1 Sonnet ajan | 2 basım turu | ≈140 bin (küçük düzeltmeler ana oturumda) |
| Test (30 soru + çözüm) | 1 Sonnet ajan | 3 basım turu | ≈150 bin |
| Özet + test kontrolü, yalnız rapor | 1 Sonnet ajan | tek tur | ≈75 bin |
| Kontrol düzeltmeleri | 1 Sonnet ajan | 2 tur | ≈135 bin |
| Blog + 10 şekil + kapak | 1 Sonnet ajan, `blog-cember-ve-daire.py` uyarlanır | 1 tur | ≈120 bin |
| Yayın | Adım 1–3: 1 Haiku ajan. Adım 4–8: ana oturum | hata görürse durur | ≈85 bin (adım 1–3) |

Kontrol ajanı atlanmaz: Çember'de BD/FC gibi okunan ölçüler, tanımsız bir "bu çizgi" ve özete çok benzeyen 6 soru buldu.

Yayın onayı işi adıyla sayılarak alınınca adım 1–8 hiç reddedilmeden geçti. Reddedilirse başka yol deneme, Mustafa'ya söyle. Push için depo yazma erişimiyle eklenir (`add_repo`, `access: push`) ve ayrıca klonlanır.

## Ajanlara aynen verilecek hata listesi
- Şekil metinle çelişmez (dar açı geniş görünmez). Bilinmeyen uzunluk cevabı ele vermez ama verilen koşulu da bozmaz.
- Şekilden sayarak ya da gözle cevap bulunamaz (tüm kenarları/parçaları çizme).
- Gerekli köşe harfleri ve ölçüler eksiksiz; "düzgün" gibi koşullar metinde yazılır. Verilen veriden sonuç gerçekten çıkmalı.
- "En çok / en az / kaç değer" sorusunda "x tam sayı" yazılır.
- Sıkı olmayan sınırdan "en büyük/en küçük" sorusu üretilmez.
- Kenar/bölge renkleri kuralla ve yanındaki açıklamayla uyuşur; uymuyorsa nötr renk.
- Birbirine ya da özetin şekline/kurgusuna çok benzeyen soru olmaz.
- Açıortayın iki yarısı ayrı eş yaylarla gösterilir; iki açı etiketi üst üste binmez.
- Uzunluk etiketi hangi parçaya ait belli olur (gerekirse ölçü çizgisi). Genel şekilde nokta, köşegen üstünde (özel durum) görünmez.
- Formülde geçen harfler şekilde de vardır.
- Başlık kutusundaki alt başlık listesinde ayraç satır başına düşmez (`&nbsp;•`).
- Eşlik çentikleri yalnız eşit kenarların üstünde; boşta çentik yok.
- Yazı çizgiye, dolguya, yazıya değmez, SVG kenarında kesilmez (alt köşe harflerine pay).
- Testte `KIRLAR=()` ile başla (sütunlar kendi aksın). Son soru sayfasında 2 soru kalmasın.
- Her cevap ve uzunluk `assert` ile denetlenir. Trigonometri ve TYT dışı bilgi yok.
- Özetteki örneklerin kurgusu testte tekrar edilmez (aynı şekil + başka sayı da tekrar sayılır). Test ajanına bunu ayrıca söyle.
- Kenarın tamamını gösteren uzunluk mutlaka ölçü çizgisiyle verilir (parça uzunluğu sanılmasın).
- Genel şekilde kesişim noktası merkezde görünmez.
- Testte küçük yazılı şekil `BOYLAR` sözlüğünden büyütülür (soru no: en çok yükseklik).
- Ajan commit/push yapmaz (Haiku yayın ajanı hariç), DEVIR.md'ye yazmaz, paket kurmaz.

## Araçlar
- Basım: `python3 kaynak/bas.py kaynak/<ID>/konu-ozeti.html cikti.pdf` (testte `test.html`).
- ID'ler: `tyt-kati-cisimler-konu-ozeti`, `tyt-kati-cisimler-yeni-nesil-test` (`ekle.py`nin ürettiği id farklı çıkarsa onu kullan ve Mustafa'ya söyle).
- `ornek-benzerlik/` betikleri ÇALIŞTIRILMAZ (Benzerlik kaynaklarını yeniden yazar).

## Yayın adımları (aynen)
Başlangıç main'in ucu. Push: `main` ve `claude/site-devir-14-cc2gkv`. Her push'tan önce `git fetch origin main`; main ilerlediyse birleştir (çakışma varsa dur). Force push yok. `__pycache__` ve `s12.png/s34.png` commit'e girmez. Commit sonuna kendi oturumunun imza satırları (varsa).
1. İki PDF'i `<ID>.pdf` adıyla köke koy → `python3 araclar/ekle.py` → id'ler yukarıdakilerle aynı olmalı. `liste.json`da `bolumler`, başlık kutusundaki listenin tamamı olmalı.
2. Kapak: `kaynak/gorsel/konular.json` + `kaynak/gorsel/cizim/<ad>.svg` → `python3 araclar/gorsel.py <ad>`. Blog şekilleri `gorsel/<ad>-*.png`. Yazı json'u `blogger/yeni/<ad>.json` ("ı/İ" varsa `adres_basligi`).
   - **Başlık:** "<Konu> Konu Özeti & 30 Yeni Nesil Soru" kalıbı KULLANILMAZ. Alt başlıkları içeren, o yazıya özgü, en çok 65 karakter. Yayındaki başlıklar değiştirilmez.
   - **Bağlantı:** yazının sonunda `<!-- mf-ilgili -->` bölümü ("Önce bunları bil" / "Sıradaki konu").
3. Commit, iki yere push, "pages build and deployment" success olana kadar bekle.
4. `blogger/is.json` = `{"kuru": false, "isler": [{"komut": "ekle", "dosya": "blogger/yeni/<ad>.json"}]}` → YALNIZ dala push → günlükte "Yayınlandı: id=… URL". İKİNCİ KEZ çalıştırma (çift yazı olur).
5. `liste.json`da iki kayda `yazi` = URL yolu → `python3 araclar/sayfalar.py` → is.json `{"kuru": true, "isler": [{"komut": "karsilastir", "post": "<id>", "dosya": "blogger/yazilar/<ad>.html"}]}` (dosya HTML'dir, json değil) → iki yere push → günlükte "AYNI".
6. YKS düğmesi: `blogger/sayfalar/yks-yeni.json`a YALNIZ yeni konu, is.json komutu `{"komut": "sayfa_baglanti", "dosya": "blogger/sayfalar/yks-yeni.json"}`; önce `"kuru": true` ("1 düğme"), sonra `false`. **Sonrasında tekrar kuru çalıştırma** (bağlanan düğme artık bulunamaz, hata verir). Aynı kaydı `yks-baglantilar.json`a ekle.
   - Anahtar, /p/yks.html'deki düğme metniyle birebir aynı. İş, yalnız `blogger/is.json` değişen bir push ile başlar.
7. Çember yazısında (`blogger/yazilar/tyt-cember-ve-daire.html`, post 6325645081099400687) "Sıradaki konu: Katı Cisimler" metnini bağlantı yap: önce is.json `karsilastir` ("AYNI" olmalı), sonra dosyayı düzelt, sonra `{"komut": "guncelle", "post": "…", "dosya": "…"}` önce kuru, sonra canlı. Katı Cisimler son konu: kendi yazısında "Sıradaki konu" satırı olmaz.
8. `WebFetch` ile: yazı açılıyor mu, YKS düğmesi yazıya gidiyor mu. PDF görünümünü Mustafa'dan telefonda bakmasını iste. `WebFetch` eski saklı kopya döndürebilir; o zaman Blogger iş günlüğüne güven ve Mustafa'ya söyle.
