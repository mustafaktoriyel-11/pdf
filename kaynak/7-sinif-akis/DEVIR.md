# Devir notu – 7. Sınıf Matematik: 9 konu, tek oturumda

Yazıldı: 25 Aralık 2026, Mustafa'nın isteğiyle. Bu dosyayı **main** dalından oku (deponun varsayılan dalı eskidir).
Başlama sözü: "kaynak/7-sinif-akis/DEVIR.md'yi oku ve başla".

## İş
8. sınıfta yapılanın aynısı: her konu için özet + 20 soruluk test + blog yazısı + kapak; hepsi tek oturumda.
- Ona soru sorma; kapsam, brif, düzeltme kararlarını sen ver, varsayımları sondaki rapora yaz.
- Yayın onayı da isteme: Mustafa 8. sınıfta "Onay isteme" dedi ve "aynı şekilde" istedi. Yalnız bağımsız denetimden
  geçeni yayımla; geçmeyeni adıyla söyle.
- Ara mesajlar kısa. Kusurları sondaki raporda kendin söyle.

## Konular (blogger/sayfalar/7-sinif-matematik.html sırasıyla; <k> kısa adı)
1 sayilar-1 (tam ve rasyonel sayılar, işlemler) · 2 geometrik-nicelikler-1 (cisimlerin görünümü; dikdörtgenler
prizmasının açınımı, alanı, hacmi) · 3 istatistik (kategorik/sürekli veri, çizgi grafiği, ortalama, açıklık) ·
4 donusum (yansıma, simetri, orta dikme, açıortay) · 5 geometrik-sekiller (üçgende kenarortay, açıortay, yükseklik) ·
6 oran-oranti (oran, doğru orantı) · 7 olasilik (teorik olasılık) · 8 cebirsel-dusunme (cebirsel ifade, denklem,
eşitsizlik, algoritma) · 9 geometrik-nicelikler-2 (daire ve daire dilimi; yamuk ve eşkenar dörtgende alan)
Sınırları brifi yazmadan önce tymm.meb.gov.tr 7. sınıf matematik tema sayfalarından (2026–2027) doğrula;
hafızadan ve sayfadaki tek satırlık açıklamadan yazma. kaynak/7-sinif-akis/sinirlar.md'ye yaz (kutu listeleriyle).

## Hazır kalıp (kopyala, 7. sınıfa uyarla)
- kaynak/5-sinif-akis/brif.md, denetim.md, sinirlar.md (en güncel ortaokul kalıbı; 5. sınıfa özgü farkları çıkar).
- kaynak/lgs-akis/DEVIR.md: "Özet standardı", "Test standardı", "Yazı ve kapak" bağlayıcıdır.
- Örnek çıktı: kaynak/lgs-uslu-ifadeler-*; araçlar: kaynak/lgs-akis/arac/ (onizle.sh, kontrol.js).
- 7. sınıf: görünen hiçbir yerde "LGS"/"8. Sınıf" yok; ders='7. Sınıf Matematik', labels yalnız ["7. Sınıf"],
  turkuaz tema aynı ('lgs'). Test süresi 40 dk.
- Klasör ve PDF adı baştan `7-sinif-<k>-konu-ozeti` / `7-sinif-<k>-yeni-nesil-test` olsun: karekod (k/<ID>/),
  yazıdaki data-pdf ve köke konacak dosya adı aynı ID. ekle.py ID'yi dosya adından alır (8. sınıfta bu sonradan düzeltildi).

## Çalışma düzeni (8. sınıfta ölçülen)
- Dal `claude/7-sinif-uretim` (main'den). Ajanlar commit/push yapmaz; her denetlenen konuda sen commit + push,
  kaynak/7-sinif-akis/ILERLEME.md'ye bir satır. Kesilirse önce ILERLEME.md'yi oku.
- Üretim ve denetim Sonnet alt ajanlarında; ana oturum brif, son bakış, küçük düzeltme. Opus yalnız çözülemeyen
  çizim/matematik sorununda (Mustafa'ya da böyle söylendi).
- Hız: 9 üreticiyi birlikte başlat, biten konuya hemen denetçi aç (4–8 ajan aynı anda sorunsuz; 2 çekirdek).
  Ölçüm: üretim 5–8 dk ve ~175 bin token, denetim 2–4 dk ve ~115 bin token; konu başına ~300 bin.
- Brife koy: geçici dosyalar /home/claude/is/<k>/ altında; konular.json yalnız flock ile; kapak
  `flock /home/claude/is/gorsel.lock python3 araclar/gorsel.py 7-sinif-<k>`.
- Denetçi 20 soruyu anahtarı görmeden çözer; özet–test–yazı kurgu tekrarını da arar (8. sınıfta her konuda tekrar çıktı).
  Geometride şekilden ölçerek cevap bulunmasın (şematik çiz, "Şekiller ölçekli değildir" notu).
  Testte sorular arasında geniş boşluk kalmasın (8. sınıfın en sık kusuru).

## 6. sınıf oturumuyla aynı anda çalışılıyor
Mustafa 6. sınıfı (kaynak/6-sinif-akis) ayrı bir oturumda yürütüyor olabilir. Yalnız 7. sınıf dosyalarına dokun.
Ortak olanlar: araclar/ekle.py, araclar/sayfalar.py, js/katalog.js, kaynak/gorsel/konular.json, liste.json, k/,
sitemap.xml, blogger/is.json, blogger/ekler/sayfa.json; main, cc2gkv ve baslik dalları; Blogger kotası.
- Her ortak dala push'tan hemen önce `git fetch origin +refs/heads/<dal>:refs/remotes/origin/<dal>` yap ve birleştir;
  öteki sınıfın satırlarını (SIRA, GRUP, konular.json kaydı) silme, ikisini de tut. Force yok.
- liste.json, k/ ve sitemap çakışırsa: main'deki liste.json'ı al, kendi kayıtlarını yeniden ekle, `python3 araclar/sayfalar.py`.
- is.json ve sayfa.json'ı push etmeden önce o dalda süren iş akışı olmadığını kontrol et.
- Kota 429 öteki oturumun gönderiminden de gelebilir: bekle, yalnız yayımlanmamış olanı yeniden gönder.

## Yayın
Önce `git fetch origin main`: başka oturumlar aynı depoya yayın yapıyor olabilir; force yok, birleştir.
1. Kod: araclar/ekle.py SIRA'ya '7. Sınıf' (ünite adları PDF üst yazısıyla birebir); sayfalar.py GRUP ve
   js/katalog.js GRUP'a '7. Sınıf'. gom.js, goruntule.js ve ortaokul ayrımı 5–8 için hazır.
2. PDF'leri `<ID>.pdf` adıyla köke koy → `python3 araclar/ekle.py`; liste.json'da sayfa, soru, sure_dk, ilgili kontrol.
   `git add` yaparken `__pycache__` alma. main + `claude/site-devir-14-cc2gkv` + `claude/baslik-guncelleme-1223`e push;
   "pages build and deployment" success bekle (gh api .../actions/runs).
3. Yazılar: blogger/is.json = {"kuru": false, "isler": [{"komut": "ekle", "dosya": "blogger/yeni/7-sinif-<k>.json"}, ...]}
   → YALNIZ cc2gkv'ye push; önce süren iş var mı bak. **Blogger 429 kota verir:** 8. sınıfta 5 yazıdan sonra durdu,
   ~7–9 dk bekleyince 5, ardından 1 yazı daha geçti. En çok 5'erli gönder; günlükte "Yayınlandı" olanı yeniden gönderme.
4. liste.json'da iki kayda `yazi` = URL yolu → `python3 araclar/sayfalar.py` → push.
5. blogger/sayfalar/7-sinif-matematik.html'de "Yakında" yerine "Konuya git →" (8. sınıf sayfasındaki düğme örnek);
   blogger/ekler/sayfa.json (`eski_sha` = değişiklikten önceki dosyanın strip edilmiş sha256'sı) →
   `claude/baslik-guncelleme-1223`e push → günlükte "TAMAM".
6. Kontrol: sayfa ve yazı açılıyor mu, `pdf.mustafaktoriyel.com/?s=7. Sınıf` listesi, lise ana sayfasında görünmüyor mu.

## Teslim
Kısa rapor: biten/kalan, varsayımlar, kusurlar, bakmadıkların.
