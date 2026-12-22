# Devir notu – sıradaki konu: Açı–Kenar Bağıntıları (TYT Geometri)

Yazıldı: 23 Aralık 2026. Önce yalnız bu dosyayı ve `brif-aci-kenar-bagintilari.md`yi oku. Eski talimatlar (brif-genel, ozet-talimat, yayin-talimat) buradakiyle çelişirse BU dosya geçerli.

## Şu an ne durumda
- **Üçgende Benzerlik yayında** (23 Aralık 2026). Yazı: /2026/12/ucgende-benzerlik-konu-ozeti-30-yeni.html, post id 7110893062418456968. PDF id'leri: tyt-ucgende-benzerlik-konu-ozeti (4 sayfa), tyt-ucgende-benzerlik-yeni-nesil-test (7 sayfa).
- /p/yks.html'deki "Benzerlik" düğmesi yazıya bağlandı (23 Aralık 2026). Yeni yazıda da aynısı yapılır: `blogger/sayfalar/yks-yeni.json`a YALNIZ yeni konuyu yaz, is.json komutu `sayfa_baglanti`; önce `"kuru": true` ("1 düğme bağlanacak" görülmeli), sonra `false`.
- Kalan TYT geometri sırası: Açı–Kenar Bağıntıları → Çokgenler → Dörtgenler → Çember ve Daire → Katı Cisimler.

## Mustafa'nın kararları (değiştirme)
- Geometri şekil ağırlıklı, yazı az. "Neden?" paragrafı ve düz yazı çözüm YOK. Her örneğin kendi şekli var, çözüm 1–2 satır işlem.
- Özet kutusu: üstte büyük şekil + formül + tek kısa cümle; altta Örnek 1 | Örnek 2 | Sık hata (✗ ve ✓ iki küçük şekil). 8 kutu, 4 sayfa. Son kutu "Sık Tuzaklar" (2×2).
- Renk + yay: eşit açılar aynı sayıda yayla da işaretlenir (fotokopide de okunsun). Turuncu tema, logo ve başlık kutusu aynı.
- Test: 30 soru, nesnenin KENDİSİ çizilir (düz üçgene "arsa" deme). Metin en çok 2–3 satır, ölçüler şekilde. İpucu verecek eşleştirme renkleri testte kullanılmaz. Kolaydan zora; özetteki sayı ve sahneler tekrar edilmez.
- Şekiller ölçekli. Yazı çizgiye, dolguya, başka yazıya değmez; SVG kenarında kesilmez.
- Emoji yok, "sen" dili. Soruların üstünde "YENİ NESİL" etiketi yok.
- "Düzeltelim / değiştirelim" derse önce ne istediğini anla; söylenmeden alternatif üretme. Sorunları o sormadan söyle.
- Her aşama ona gösterilir, onaysız hiçbir şey yayınlanmaz.

## Aşamalar (her ONAY'da dur)
1. Özetin tamamı → göster → ONAY (düzen artık belli, ayrıca örnek sayfa gerekmez)
2. Test + tek bağımsız kontrol → göster → ONAY
3. Blog yazısı + kapak → göster → ONAY
4. Yayın → kontrol → kısa rapor

## Görev dağılımı (kota için)
Ana oturum **Sonnet** ile açılsın; Opus yalnız çözülemeyen bir çizim ya da matematik sorununda.

| İş | Kim | Sınır |
|---|---|---|
| Kapsam, onay sorma, sayfalara son bakış | Ana oturum (Sonnet) | Her sayfaya en çok 2 kez bak |
| Özet betiği (8 kutu) | 1 Sonnet ajan | En çok 3 basım turu |
| Test betiği (30 soru + çözüm) | 1 Sonnet ajan | En çok 3 basım turu |
| Bağımsız kontrol: özet + test BİRLİKTE, tek seferde | 1 yeni Sonnet ajan | Tek tur; düzeltmeyi ana oturum yapar |
| Blog metni + 10 şekil + kapak | Testi yazan Sonnet ajan sürdürür | 1 tur |
| ekle.py, commit, push, iş listesi, bekleme, QR ve adres denetimi | 1 Haiku ajan | HATA görürse durur, yeniden denemez |

Aynı anda ajan çalıştırma; sırayla git. Benzerlik'te iki ayrı kontrol ajanı yaklaşık 108 bin ve 104 bin token harcadı; bu yüzden kontrol artık tek seferde.

**Kotayı en çok yiyenler, kaçın:**
- Çizimi sıfırdan yazmak → `sekil.py` hazır.
- Her düzeltmede bütün sayfalara yeniden bakmak → yalnız değişen yeri `pdftoppm -r 150 -x -y -W -H` ile kırp.
- Sayfaları tek tek açmak → `convert a.png b.png +append` ile ikişer birleştir, 110–120 dpi yeter.
- Tarayıcıda site açmak (YKS ve PDF sayfalarının metni çok uzun) → `WebFetch` ile tek soru sor; tarayıcıyı yalnız son görsel denetimde bir kez kullan.
- Eski konuların HTML'ini baştan sona okumak → gerek yok; örnek gerekiyorsa `ornek-benzerlik/` içinde ilgili kutuyu `grep` ile bul.

## Araçlar
- `sekil.py`: çizim kütüphanesi, `ozet_sayfa(...)` ve `test_sayfa(...)`. Kullanım en üstteki açıklamada.
- `ornek-benzerlik/1…5`: Benzerlik'i üreten betikler (zincir hâlinde birbirini çağırır). Çalıştırırsan Benzerlik kaynaklarını YENİDEN YAZAR; yalnız okumak için.
- Basım: `python3 kaynak/bas.py kaynak/<ID>/konu-ozeti.html cikti.pdf` (testte test.html).
- Sütunlar: testte 1. sayfa 4 soru, tam sayfa 5–6 soru. Son sayfa 2 soruyla kalmasın diye `test_sayfa(kir=(...))` ile böl.
- Şekil doğruluğu: betiğe `assert` koy (uzunlukları `math.dist` ile denetle).

## Yayın adımları (Haiku'ya aynen ver)
Dal: main'in ucundan başla. Push edilecek yerler: `main` ve `claude/site-devir-14-cc2gkv` (Blogger işini yalnız bu dala push başlatır). Force push yok; `git merge-base --is-ancestor origin/main HEAD` sağlanmıyorsa dur.
1. İki PDF'i `<ID>.pdf` adıyla köke koy → `python3 araclar/ekle.py` → çıkan id'ler brifteki id'lerle aynı olmalı. `git checkout -- araclar/__pycache__`.
2. Kapak: `kaynak/gorsel/konular.json` + `kaynak/gorsel/cizim/<ad>.svg` → `python3 araclar/gorsel.py <ad>`. Blog şekilleri: `gorsel/<ad>-1.png … -ornek-3.png`.
3. Commit, iki yere push, "pages build and deployment" success olana kadar bekle.
4. `blogger/is.json` = `{"kuru": false, "isler": [{"komut": "ekle", "dosya": "blogger/yeni/<ad>.json"}]}` → YALNIZ dala push → günlükte "Yayınlandı: id=… URL". Bu işi İKİNCİ KEZ çalıştırma (çift yazı olur).
5. `liste.json`da iki kayda `yazi` = URL yolu → `python3 araclar/sayfalar.py` → is.json'u kuru `karsilastir` yap → iki yere push → günlükte "AYNI".
6. YKS düğmesini yazıya bağla (yukarıdaki `sayfa_baglanti` adımı); tam listeyi `yks-baglantilar.json`a da ekle. Etiket yine de /p/yks.html'deki düğmenin aradığı etiketle BİREBİR aynı olsun; yoksa düğme gri kalır.
