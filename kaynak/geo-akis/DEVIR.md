# Devir notu – sıradaki konu: Çokgenler (TYT Geometri)

Yazıldı: 23 Aralık 2026. **Yalnız bu dosyayı oku** (main dalından; deponun varsayılan dalı eskidir). `yayin-talimat.md`, `brif-genel.md` ve eski brifler OKUNMAZ; gereken her şey burada.

## Durum
- Üçgende Benzerlik ve Açı–Kenar Bağıntıları yayında, YKS düğmeleri bağlı. Açık iş yok.
- `main`e başka oturumlar da iş gönderiyor (yazılı özetleri `kaynak/yazili-akis/`, soru bankası): onların dosyalarına dokunma.
- Açı–Kenar: /2026/12/acikenar-bagintilari-konu-ozeti-30-yeni.html, post id 5922440023770099632.
- Kalan sıra: **Çokgenler** → Dörtgenler → Çember ve Daire → Katı Cisimler.
- Şablon (en güncel ve onaylı): `kaynak/tyt-aci-kenar-bagintilari-konu-ozeti/uret.py`, `…-yeni-nesil-test/uret.py` (+`olc.js`), `kaynak/geo-akis/blog-aci-kenar.py`. Çizim kütüphanesi: `sekil.py`.

## Mustafa'nın kararları (değiştirme)
- Özet **şekil odaklı, kelime sayısı az**; Açı–Kenar özetindeki yoğunluk aşılmaz. "Neden?" paragrafı ve düz yazı çözüm yok. Başlık 2–5 sözcük, kutuda tek kısa cümle, çözüm 1–2 satır işlem.
- 8 kutu, 4 sayfa. Kutu: üstte büyük şekil + formül + tek cümle; altta Örnek 1 | Örnek 2 | Sık hata (✗/✓ iki küçük şekil). Son kutu "Sık Tuzaklar" (2×2).
- Eşit açılar aynı sayıda yayla da gösterilir. Turuncu tema, logo ve başlık kutusu aynı.
- Test 30 soru: nesnenin kendisi çizilir, metin en çok 2–3 satır, ölçüler şekilde, ipucu veren renk yok, kolaydan zora, özetteki sayı/sahne tekrar edilmez.
- Emoji yok, "sen" dili, "YENİ NESİL" etiketi yok.
- "Düzeltelim / değiştirelim" derse önce ne istediğini anla. Söylemeden alternatif üretme. Kusurları o sormadan söyle.
- Onaysız yayın yok. Bu nota yalnız o isteyince yazılır.

## Akış (3 onay)
1. Kısa brif (ana oturum) → özet → göster → ONAY
2. Test → tek bağımsız kontrol → düzeltme → göster → ONAY
3. Blog + kapak → göster ("onaylarsan yayınlanır" diye sor) → ONAY
4. Yayın + YKS düğmesi → kontrol → kısa rapor

## Kota kuralları
- **Her konu yeni bir oturumda**, ana model Sonnet. Opus yalnız çözülemeyen çizim/matematik sorununda.
- Ana oturum betik yazmaz; brif, onay, son bakış ve küçük düzeltme yapar.
- Her iş **yeni** ajana verilir; eski ajan sürdürülmez (birikmiş bağlamı her adımda yeniden taşır). Ajanlar sırayla çalışır.
- Ajana uzun talimat yazma: "DEVIR.md + brif + şablon dosyasını oku, şunu üret" yeter. Rapor en çok 10 satır.
- Sayfaları ikişer birleştir (`convert a.png b.png +append`, 80–110 dpi). Ana oturum her sayfaya bir kez bakar; düzeltmede yalnız değişen yeri kırpar.
- Siteyi tarayıcıda açma; `WebFetch` ile tek soru sor.

| İş | Kim | Sınır | Açı–Kenar'da harcanan (ajan token) |
|---|---|---|---|
| Brif (en çok 25 satır) | Ana oturum | – | – |
| Özet (8 kutu) | 1 Sonnet ajan | 2 basım turu | ≈150 bin |
| Test (30 soru + çözüm) | 1 Sonnet ajan | 3 basım turu | ≈215 bin |
| Özet + test kontrolü birlikte, yalnız rapor | 1 Sonnet ajan | tek tur | ≈90 bin |
| Blog + 10 şekil + kapak | 1 Sonnet ajan, `blog-aci-kenar.py` uyarlanır | 1 tur | – |
| Yayın | 1 Haiku ajan, aşağıdaki adımlar aynen | hata görürse durur | ≈120 bin |

Kontrol ajanı atlanmaz: Açı–Kenar'da metniyle çelişen bir şekli o buldu.

## Ajanlara aynen verilecek hata listesi
- Şekil metinle çelişmez (dar açı geniş görünmez). Bilinmeyen uzunluk cevabı ele vermez ama verilen koşulu da bozmaz.
- Gerekli köşe harfleri ve ölçüler eksiksiz. Verilen veriden sonuç gerçekten çıkmalı.
- "En çok / en az / kaç değer" sorusunda "x tam sayı" yazılır.
- Sıkı olmayan sınırdan "en büyük/en küçük" sorusu üretilmez.
- Kenar/bölge renkleri kuralla ve yanındaki açıklamayla uyuşur; uymuyorsa nötr renk.
- Birbirine ya da özetin şekline çok benzeyen soru olmaz.
- Yazı çizgiye, dolguya, yazıya değmez, SVG kenarında kesilmez (alt köşe harflerine pay).
- Testte `KIRLAR=()` ile başla (sütunlar kendi aksın). Son soru sayfasında 2 soru kalmasın.
- Her cevap ve uzunluk `assert` ile denetlenir. Trigonometri ve TYT dışı bilgi yok.
- Ajan commit/push yapmaz, DEVIR.md'ye yazmaz, paket kurmaz.

## Araçlar
- Basım: `python3 kaynak/bas.py kaynak/<ID>/konu-ozeti.html cikti.pdf` (testte `test.html`).
- ID'ler: `tyt-cokgenler-konu-ozeti`, `tyt-cokgenler-yeni-nesil-test`.
- `ornek-benzerlik/` betikleri ÇALIŞTIRILMAZ (Benzerlik kaynaklarını yeniden yazar).

## Yayın adımları (Haiku'ya aynen)
Başlangıç main'in ucu. Push: `main` ve `claude/site-devir-14-cc2gkv`. Her push'tan önce `git fetch origin main`; main ilerlediyse birleştir (çakışma varsa dur). Force push yok. `__pycache__` commit'e girmez. Commit sonuna kendi oturumunun imza satırları.
1. İki PDF'i `<ID>.pdf` adıyla köke koy → `python3 araclar/ekle.py` → id'ler yukarıdakilerle aynı olmalı. `liste.json`da `bolumler`, başlık kutusundaki listenin tamamı olmalı.
2. Kapak: `kaynak/gorsel/konular.json` + `kaynak/gorsel/cizim/<ad>.svg` → `python3 araclar/gorsel.py <ad>`. Blog şekilleri `gorsel/<ad>-*.png`. Yazı json'u `blogger/yeni/<ad>.json` ("ı/İ" varsa `adres_basligi`).
   - **Başlık:** "<Konu> Konu Özeti & 30 Yeni Nesil Soru" kalıbı KULLANILMAZ. Alt başlıkları içeren, o yazıya özgü, en çok 65 karakter (örn. "Kenarortay ve Ağırlık Merkezi: Konu Anlatımı ve 30 Soru"). Yayındaki başlıklar değiştirilmez.
   - **Bağlantı:** yazının sonunda `<!-- mf-ilgili -->` bölümü ("Önce bunları bil" / "Sıradaki konu"; örnek `blogger/yazilar/tyt-kenarortay.html`).
3. Commit, iki yere push, "pages build and deployment" success olana kadar bekle.
4. `blogger/is.json` = `{"kuru": false, "isler": [{"komut": "ekle", "dosya": "blogger/yeni/<ad>.json"}]}` → YALNIZ dala push → günlükte "Yayınlandı: id=… URL". İKİNCİ KEZ çalıştırma (çift yazı olur).
5. `liste.json`da iki kayda `yazi` = URL yolu → `python3 araclar/sayfalar.py` → is.json kuru `karsilastir` → iki yere push → günlükte "AYNI".
6. YKS düğmesi: `blogger/sayfalar/yks-yeni.json`a YALNIZ yeni konu, is.json komutu `sayfa_baglanti`; önce `"kuru": true` ("1 düğme"), sonra `false`, sonra yine `true`. Aynı kaydı `yks-baglantilar.json`a ekle.
   - Anahtar, /p/yks.html'deki düğme metniyle **birebir** aynı olmalı ("Çokgenler"). Çizgili adlar boşluklu uzun çizgiyle yazılır: "Açı – Kenar Bağıntıları".
   - İş, yalnız `blogger/is.json` değişen bir push ile başlar. Sayfanın sonundaki `mf-sira` bölümü korunur.
7. Önceki konunun (Açı–Kenar) yazısına yeni konu bağlantısı ekle: `blogger/yazilar/tyt-aci-kenar-bagintilari.html` → is.json `guncelle` (önce kuru; alanlar `araclar/blogger.py` içindeki `is_listesi`nde).
8. `WebFetch` ile: yazı açılıyor mu, YKS düğmesi yazıya gidiyor mu. PDF görünümünü Mustafa'dan telefonda bakmasını iste.
