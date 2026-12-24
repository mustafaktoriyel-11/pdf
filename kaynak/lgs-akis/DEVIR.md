# Devir notu – 8. Sınıf LGS: kalan 11 konu, tek oturumda

Yazıldı: 25 Aralık 2026, Mustafa'nın isteğiyle. **Yalnız bu dosyayı oku** (main dalından; deponun varsayılan dalı eskidir).
Başlama sözü: "kaynak/lgs-akis/DEVIR.md'yi oku ve başla".

## İş
Mustafa'nın sözü: özet çok güzel oldu, bu kalite korunacak; 20 soruluk testte de aynısı. 8. sınıf LGS konularının
hepsi tek oturumda yazılacak. **Ona hiçbir şey sorulmadan hepsi bitirilecek.**
- Kapsam kararı, brif, düzeltme: sen ver, sorma. Aldığın varsayımları sondaki rapora yaz.
- Her konu paketi: konu özeti + 20 soruluk test + blog yazısı + kapak.
- **Yayın yok.** "Sormadan bitir" sözü hazırlık içindir. Hepsi bitince dosyaları gönder, yayın için TEK onay iste.
- Ara onay, ara soru, taslak seçenekleri yok. Kusurları sondaki raporda kendin söyle.

## Konular (sırayla)
1 Çarpanlar ve Katlar · (2 Üslü İfadeler: YAYINDA, dokunma) · 3 Kareköklü İfadeler · 4 Veri Analizi · 5 Olasılık ·
6 Cebirsel İfadeler ve Özdeşlikler · 7 Doğrusal Denklemler · 8 Eşitsizlikler · 9 Üçgenler · 10 Eşlik ve Benzerlik ·
11 Dönüşüm Geometrisi · 12 Geometrik Cisimler.
Her konunun sınırlarını brifi yazmadan önce resmî MEB 8. sınıf programından (2026–2027) doğrula; hafızadan yazma.
Resmî kaynağa erişemezsen kullandığın kaynağı rapora yaz.

## Kaybolmaması için
- Çalışma dalı `claude/lgs-8-uretim` (main'den aç; depo `add_repo`, `access: push`). **main'e hiçbir şey gönderme.**
- Her konu bitince commit + bu dala push; `kaynak/lgs-akis/ILERLEME.md`ye tek satır yaz (konu, ne bitti, bilinen kusur).
- Oturum kesilir ya da özetlenirse önce ILERLEME.md'yi oku, kaldığın yerden sürdür.
- Kota yetmeyecekse konuyu yarım bırakma: bitenleri teslim et, kalanları adıyla söyle.
- PDF'ler depo köküne konmaz, `liste.json`/`k/`/sitemap değişmez (bunlar yayın işidir).

## Örnek alınacak onaylı iş
- Özet: `kaynak/lgs-uslu-ifadeler-konu-ozeti/uret.py` (yardımcılar: `hata`, `dene`, SVG çizimleri). Brif: `brif-uslu-ifadeler.md`
  (renk satırı eski; turkuaz geçerli).
- Test: `kaynak/lgs-uslu-ifadeler-yeni-nesil-test/uret.py` (`ekle(...)` her soruyu assert ile denetler).
- Yazı + kapak: `kaynak/geo-akis/blog-lgs-uslu-ifadeler.py`, `kaynak/gorsel/cizim/lgs-uslu-ifadeler.svg`, `.k.lgs` renk sınıfı.
- Önce bu üçünün PDF'ine/çıktısına bak; kalite ölçüsü odur.

## Özet standardı
- 8 kutu, **sayfada 1 kutu (8 sayfa)**. Turkuaz `#00525F` / `#007A91`, "Sık hata" şeridi amber. Logo ve başlık düzeni aynı.
- Kutu sırası: kısa kural (koşuluyla: "n pozitif tam sayı" gibi) → **neden öyle olduğunu gösteren büyük şekil/model** →
  Örnek 1 | Örnek 2 → 3 "Sen dene" (noktalı "İşlem alanın", cevap ters yazılı) → "Sık hata" (✗ / ✓ + bir cümle neden).
- Her kutunun modeli farklı ve konuya özgü (pilotta: eşleştirme, birim kare, üs doğrusu, kareli model, basamak tablosu, merdiven, cetvel).
- 8. sınıf dili, sade, "sen"; emoji yok. TYT/AYT'deki örnek, sayı ve şekil kurgusu tekrarlanmaz.
- Sığmayan içerik için yazı ve şekil küçültülmez; yer açılır. 5–6 punto yazı kabul edilmez.

## Test standardı
- 20 soru, 4 şık, **Süre 30 dk**, 6–7 senaryolu soru aralara serpili. Anahtar A=B=C=D=5, aynı harf üst üste üç kez yok.
- Nesnenin kendisi çizilir, metin 2–3 satır, ölçü şekilde. Kolaydan zora. Sayısal şıklar sıralı, tek doğru.
- **Özetteki kurgu testte tekrarlanmaz** (aynı şekil + başka sayı da tekrardır). Aynı kuralı soran sorular birbirinden farklı kurguda.
- Şekil yanıltmaz ve cevabı ele vermez (ölçü hangi parçaya ait belli; "hepsi aynı seviyede" gibi yanlış ipucu yok).
- Özetin anlatmadığı ve program dışı yöntem istenmez.
- Sayfalar dengeli; yarısı boş soru sayfası kalmaz (`KIR`). Son sayfa cevap anahtarı + kısa çözümler.

## Yazı ve kapak
- Başlık en çok 65 karakter, konuya özgü; "Konu Özeti & N Soru" kalıbı yok. Kapakta "8. Sınıf · LGS".
- `labels`: yalnız `["8. Sınıf","LGS"]` (konu adı etiketi lise sayfalarıyla karışır).
- Örnekler özet ve testtekilerin tekrarı olmaz. PDF bağlantıları `lgs-<konu>-konu-ozeti` / `lgs-<konu>-yeni-nesil-test`.
- "Önce bunları bil" düz metin; var olmayan yazıya bağlantı yok.

## Denetim (atlanmaz)
- Her özet ve test **ikinci bir ajana cevaplar gösterilmeden baştan çözdürülür**; ayrıca özet–test kurgu benzerliği aratılır.
- Düzeltmede değişen her soru yeniden bağımsız çözdürülür.
- Sayfaların PNG'sine bir kez bak: taşma, çakışma, kesik yazı, boş sayfa.
- Komutlar: `python3 uret.py` (klasöründe) → `sh kaynak/lgs-akis/arac/onizle.sh <ID> [konu-ozeti|test]` (kökte).
- Paket kurulamayabilir; kurulu olanla çalış.

## İş bölümü ve kota
- Mustafa'nın isteği: işleri Sonnet ve Haiku alt ajanlarına dağıt. Ana oturum brif, son bakış, küçük düzeltme yapar.
  Opus yalnız çözülemeyen çizim/matematik sorununda. Ajana "bu notu + brifi + şablonu oku" de; rapor en çok 10 satır.
- Ajanlar commit/push yapmaz, DEVIR.md'ye yazmaz. Ortak dosyaları (`konular.json`, `ortak/`) aynı anda iki ajan değiştirmez.
- Tahmin (ölçülmedi): konu başına ~600 bin ajan token'ı, 11 konu ~6,5–7 milyon.

## Teslim
Konu konu özet PDF, test PDF, kapak ve yazı önizlemesi (çoksa tek zip). Kısa rapor: biten/kalan, varsayımlar, kusurlar.
Sonra tek soru: hepsi yayımlansın mı (PDF'ler siteye, yazılar Blogger'a, 8. sınıf sayfasına bağlantılar)?

## Yayın adımları (yalnız onaydan sonra)
1. PDF'leri `<ID>.pdf` adıyla (`lgs-` ile başlamalı) köke koy → `python3 araclar/ekle.py`. `liste.json`da `bolumler`, `soru`, `sure_dk` kontrol et.
2. Commit, güncel main'in üstüne; `main`, `claude/site-devir-14-cc2gkv`, `claude/baslik-guncelleme-1223` dallarına push; "pages build and deployment" success bekle. Force yok.
3. Her yazı: `blogger/is.json` = `{"kuru": false, "isler": [{"komut": "ekle", "dosya": "blogger/yeni/<ad>.json"}]}` → YALNIZ `claude/site-devir-14-cc2gkv`ye push → günlükten id ve URL. İkinci kez çalıştırma. Önce süren iş var mı bak.
4. `liste.json`da iki kayda `yazi` = URL yolu → `python3 araclar/sayfalar.py` → push. is.json `karsilastir` (kuru) → "AYNI".
5. 8. sınıf sayfası: `blogger/sayfalar/8-sinif-matematik.html`de "Yakında" yerine "Konuya git →" (Üslü satırı örnek);
   `blogger/ekler/sayfa.json` (`eski_sha` = değişiklikten önceki dosyanın strip edilmiş sha256'sı) → `claude/baslik-guncelleme-1223`e push → "TAMAM". Bir push'ta bir sayfa.
6. Kontrol: yazı açılıyor mu, LGS listesi `pdf.mustafaktoriyel.com/?s=LGS`, lise ana sayfasında LGS görünmüyor mu.

## Lise–ortaokul ayrımı (kuruldu, bozma)
`gom.js` (tema `mf-oo` sınıfı), `js/katalog.js` (`?s=LGS`), `ekle.py` (`lgs-` dosyaları), `sayfalar.py`. LGS kaydında `sinif` alanı kullanılmaz.
