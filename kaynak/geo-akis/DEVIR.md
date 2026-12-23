# Devir notu – geometri konuları (TYT ve AYT), paralel sohbetler

Yazıldı: 24 Aralık 2026, 02:30. **Yalnız bu dosyayı oku** (main dalından; deponun varsayılan dalı eskidir). `yayin-talimat.md`, `brif-genel.md` ve eski brifler OKUNMAZ; gereken her şey burada.

## Başlangıç
- Konuyu Mustafa ilk mesajda söyler. **Yalnız o konuyu** yap. Konu yazmıyorsa sor.
- **Briften önce kapsamı sor** (8 kutuluk öneri listesiyle).
- Başlamadan `git log origin/main` ve `liste.json`a bak: konu yayındaysa ya da başkası gönderdiyse Mustafa'ya söyle.

## Aynı anda birkaç sohbet çalışır
- Yalnız kendi konunun dosyalarını değiştir. Ortak dosyalar: `liste.json`, `sitemap.xml`, `k/`, `kaynak/gorsel/konular.json`, `blogger/is.json`, `blogger/sayfalar/yks-*.json`.
- Dosyaları yayın onayına kadar commit'siz tut. Onaydan sonra güncel main'in üstüne al; `ekle.py`, `sayfalar.py` ondan SONRA çalışır.
- `konular.json` çakışırsa iki tarafın kayıtlarını da tut. Üretilen dosyalar (`liste.json`, `k/`, sitemap) çakışırsa güncel main'den yeniden üret. Başka çakışmada dur, sor.
- `blogger/is.json` yazmadan önce `git fetch` yap ve "Blogger iş listesi"nde süren iş olmadığına bak (`gh run list --workflow blogger-is.yml`). Push reddedilirse force yok: fetch, birleştir, yeniden bak.
- Başka sohbetin yazısına bağlantı eklemek için Mustafa'ya sor.

## Durum
- Yayında (24 Aralık): TYT geometri konuları (Katı Cisimler dahil), AYT Analitik Geometri, AYT Dönüşüm Geometrisi (/2026/12/donusum-geometrisi-oteleme-simetri.html, post id 4146611626820294214, YKS düğmesi bağlı).
- YKS AYT Geometri'de henüz bağlanmamış görünen düğmeler: Çemberin Analitiği, Üçgenler, Dörtgenler, Çember ve Daire, Katı Cisimler (düğme metnini /p/yks.html'den birebir doğrula; başka sohbet almış olabilir).
- Açık uç: Mustafa Dönüşüm yazısında PDF'lerin telefonda görünümüne bakacak. Analitik Geometri yazısından Dönüşüm'e bağlantı yok (istenirse eklenir).

## Şablon (en güncel, onaylı)
- AYT: `kaynak/ayt-donusum-geometrisi-konu-ozeti/uret.py`, `…-yeni-nesil-test/uret.py` (+`olc.js`), `kaynak/geo-akis/blog-ayt-donusum-geometrisi.py`, brif `brif-ayt-donusum-geometrisi.md`.
- TYT: `kaynak/tyt-cember-ve-daire-*`, `blog-cember-ve-daire.py`. Çizim kütüphanesi: `sekil.py`.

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
1. Kapsam sorusu → kısa brif (ana oturum) → özet → göster → ONAY
2. Test → tek bağımsız kontrol → düzeltme → göster → ONAY
3. Blog + kapak → göster ("onaylarsan yayınlanır" diye sor) → ONAY
4. Yayın + YKS düğmesi → kontrol → kısa rapor

## Kota kuralları
- **Her konu yeni bir sohbette**, ana model Sonnet. Opus yalnız çözülemeyen çizim/matematik sorununda.
- Ana oturum betik yazmaz; brif, onay, son bakış ve küçük düzeltme yapar.
- Her iş **yeni** ajana verilir; bir sohbetin içinde ajanlar sırayla çalışır.
- Ajana uzun talimat yazma: "DEVIR.md + brif + şablon dosyasını oku, şunu üret" yeter. Rapor en çok 10 satır.
- Sayfaları ikişer birleştir (`convert a.png b.png +append`, 80–110 dpi). Ana oturum her sayfaya bir kez bakar; düzeltmede yalnız değişen yeri kırpar.
- Siteyi tarayıcıda açma; `WebFetch` ile tek soru sor (adrese `?m=0` eklemek eski kopyayı aşar).

| İş | Kim | Sınır | Dönüşüm'de harcanan (ajan token) |
|---|---|---|---|
| Brif (en çok 25 satır) | Ana oturum | – | – |
| Özet (8 kutu) | 1 Sonnet ajan | 2 basım turu | ≈125 bin + çizim düzeltmesi ≈120 bin |
| Test (30 soru + çözüm) | 1 Sonnet ajan | 3 basım turu | ≈165 bin |
| Özet + test kontrolü, yalnız rapor | 1 Sonnet ajan | tek tur | ≈130 bin |
| Kontrol düzeltmeleri | 1 Sonnet ajan | 2 tur | ≈130 bin |
| Blog + 10 şekil + kapak | 1 Sonnet ajan | 1 tur | ≈120 bin |
| Yayın | Adım 1–3: 1 Haiku ajan. Adım 4–8: ana oturum | hata görürse durur | – |

Kontrol ajanı atlanmaz. Düzeltmede yeniden yazılan soruları ana oturum kendisi çözüp doğrular.
Özet ajanına baştan söyle: şekiller büyük ve ferah olsun, hiçbir yazı eksene/çizgiye değmesin (ikinci tur bundan çıktı).

Onay iste derken işi adıyla say. Reddedilirse başka yol deneme, Mustafa'ya söyle. Push için depo yazma erişimiyle eklenir (`add_repo`, `access: push`) ve klonlanır.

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
- Her cevap ve uzunluk `assert` ile denetlenir. TYT konusunda trigonometri ve TYT dışı bilgi yok; AYT konusunda AYT müfredatı geçerli.
- Özetteki örneklerin kurgusu testte tekrar edilmez (aynı şekil + başka sayı da tekrar sayılır). Test ajanına bunu ayrıca söyle.
- Kenarın tamamını gösteren uzunluk mutlaka ölçü çizgisiyle verilir (parça uzunluğu sanılmasın).
- Genel şekilde kesişim noktası merkezde görünmez.
- Testte küçük yazılı şekil `BOYLAR` sözlüğünden büyütülür (soru no: en çok yükseklik).
- Ajan commit/push yapmaz (Haiku yayın ajanı hariç), DEVIR.md'ye yazmaz, paket kurmaz.
- En kısa yol, en büyük fark gibi kurallar koşuluyla yazılır ("A ve B aynı taraftaysa").
- Test, özetin anlatmadığı bir yöntem istemez.
- Sayısal şıklar sıralı yazılır.


## Araçlar
- Basım: `python3 kaynak/bas.py kaynak/<ID>/konu-ozeti.html cikti.pdf` (testte `test.html`).
- ID'ler: `<tyt|ayt>-<konu>-konu-ozeti`, `<tyt|ayt>-<konu>-yeni-nesil-test` (`ekle.py`nin ürettiği id farklı çıkarsa onu kullan ve söyle).
- `ornek-benzerlik/` betikleri ÇALIŞTIRILMAZ.

## Yayın adımları (aynen)
Push: `main` ve `claude/site-devir-14-cc2gkv`. Her push'tan önce `git fetch origin main`; main ilerlediyse birleştir (yukarıdaki çakışma kuralları). Force push yok. `__pycache__` ve ara PNG'ler commit'e girmez. Commit sonuna kendi oturumunun imza satırları (varsa).
1. İki PDF'i `<ID>.pdf` adıyla köke koy → `python3 araclar/ekle.py`. `liste.json`da iki kaydın `bolumler` listesi başlık kutusundakinin tamamı olmalı (testte satır kayınca son madde düşebiliyor; elle ekle, `python3 araclar/sayfalar.py` çalıştır). `k/` altındaki çok sayıda sayfanın değişmesi normal.
2. Kapak: `kaynak/gorsel/konular.json` + `kaynak/gorsel/cizim/<ad>.svg` → `python3 araclar/gorsel.py <ad>`. Blog şekilleri `gorsel/<ad>-*.png`. Yazı json'u `blogger/yeni/<ad>.json` ("ı/İ" varsa `adres_basligi`).
   - **Başlık:** "<Konu> Konu Özeti & 30 Yeni Nesil Soru" kalıbı KULLANILMAZ. O yazıya özgü, en çok 65 karakter. Yayındaki başlıklar değiştirilmez.
   - **Bağlantı:** yazının sonunda `<!-- mf-ilgili -->` bölümü ("Önce bunları bil"; "Sıradaki konu" yalnız sıradaki konu belliyse).
3. Commit, iki yere push, "pages build and deployment" success olana kadar bekle.
4. `blogger/is.json` = `{"kuru": false, "isler": [{"komut": "ekle", "dosya": "blogger/yeni/<ad>.json"}]}` → YALNIZ dala push → günlükte "Yayınlandı: id=… URL". İKİNCİ KEZ çalıştırma (çift yazı olur).
5. `liste.json`da iki kayda `yazi` = URL yolu → `python3 araclar/sayfalar.py` → is.json `{"kuru": true, "isler": [{"komut": "karsilastir", "post": "<id>", "dosya": "blogger/yazilar/<ad>.html"}]}` → iki yere push → günlükte "AYNI".
6. YKS düğmesi: `blogger/sayfalar/yks-yeni.json`da `konular` YALNIZ yeni konu olsun; is.json `{"komut": "sayfa_baglanti", "dosya": "blogger/sayfalar/yks-yeni.json"}`; önce `"kuru": true` ("1 düğme"), sonra `false`. Sonrasında tekrar kuru çalıştırma (hata verir). Aynı kaydı `yks-baglantilar.json`a ekle. Anahtar düğme metniyle birebir aynı (aynı adlı TYT/AYT düğmesi varsa kuru çıktıda doğru bölümü kontrol et, emin değilsen dur).
7. Önceki yazıda "Sıradaki konu: <bu konu>" düz metni varsa bağlantı yap: önce `karsilastir` ("AYNI"), sonra dosyayı düzelt, sonra `guncelle` önce kuru, sonra canlı.
8. `WebFetch` ile: yazı açılıyor mu, YKS düğmesi yazıya gidiyor mu. PDF görünümünü `WebFetch` göremez; Mustafa'dan telefonda bakmasını iste.
