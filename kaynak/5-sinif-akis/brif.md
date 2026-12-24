# Konu paketi brifi (5. Sınıf) – üretici ajan

Depo /home/claude/pdf, dal claude/5-sinif-uretim. Sana verilen KONU için dört şey yaz: konu özeti (sayfada 1 kutu), 20 soruluk test, blog yazısı, kapak.
Soru sorma, makul olanı seç, varsayımını raporla. Commit/push/git checkout YOK. DEVIR.md ve ILERLEME.md'ye yazma. kaynak/ortak/, kaynak/lgs-*, araclar/, liste.json, k/, sitemap ve depo köküne dokunma. Paket kurma. Alt ajan başlatma.

## Önce oku
- kaynak/lgs-akis/DEVIR.md: "Özet standardı", "Test standardı", "Yazı ve kapak" bölümleri bağlayıcıdır (8. sınıf yerine 5. sınıf; aşağıdaki farklarla).
- kaynak/5-sinif-akis/sinirlar.md: kendi konunun resmî sınırları ve KUTU LİSTESİ. Sınır dışı hiçbir şey anlatma, sorma.
- Onaylı örnek (kalite ölçüsü; önce görüntülerine Read ile bak): /home/claude/is/ref/konu-ozeti.png ve /home/claude/is/ref/yeni-nesil-test.png (sayfa sayfa: /home/claude/is/ref/lgs-uslu-ifadeler-*/s-*.png)
- Kodları: kaynak/lgs-uslu-ifadeler-konu-ozeti/uret.py, kaynak/lgs-uslu-ifadeler-yeni-nesil-test/uret.py (yardımcıları kopyala), kaynak/geo-akis/blog-lgs-uslu-ifadeler.py, kaynak/ortak/ayt_ozet.py.

## 5. sınıf farkları
- Okur 10–11 yaşında: kısa cümle, tanıdık sözcük, somut nesne. Terim ilk geçtiği yerde şekille açıklanır. Negatif sayı, harfli ifade (x, a, n), üslü/köklü formül yok; bilinmeyen için ▢ ya da ? kullan (geometride nokta/doğru/açı adları serbest).
- Tema aynı turkuaz (tema='lgs', TEMALAR['lgs'], meta tema "lgs"), ama görünen HİÇBİR yerde "LGS" ya da "8. Sınıf" geçmez: ders='5. Sınıf Matematik'. (Logodaki alt yazı kalır.)
- Büyük sayılar üçlü bölüklerle ve boşlukla (12 345 678; &nbsp;/&#8239; ile kırılmaz), ondalıkta virgül, çarpma ×, bölme ÷ .
- Test süresi 40 dk. Yazıdaki süre de 40 dakika. Metin 2–3 satır, sorular 1–2 adımlı; en çok 3 soru üç adımlı.
- Sayfa düzeni: sütun altında yarım sütun boşluk kalmasın; KIR'ı ve şekil boyunu ayarla, soru sırası dengele. SVG genişliği testte ≤ 322.
- Şekiller 5. sınıfa uygun, dolu ve çekici olsun (gerçek nesne, ölçekli); metin yığma.

## Yaz (<k> = konunun kısa adı, KONU adı sinirlar.md'de)
1. kaynak/5-sinif-<k>-konu-ozeti/uret.py -> konu-ozeti.html. Kutu sayısı = sayfa sayısı = sinirlar.md'deki liste. Her kutuda: tek cümlelik kural, neden öyle olduğunu gösteren BÜYÜK ve konuya özgü model, Örnek 1 | Örnek 2, 3 "Sen dene", "Sık hata".
2. kaynak/5-sinif-<k>-yeni-nesil-test/uret.py -> test.html. ekle() denetimleri aynen; her cevap sorunun verilerinden kodla bağımsız hesaplanır (sabiti sabitle karşılaştıran assert yazma). A=B=C=D=5, üç aynı harf üst üste yok, senaryolu 6–7. Son sayfa anahtar + kısa çözümler.
3. kaynak/geo-akis/blog-5-sinif-<k>.py: AD='5-sinif-<k>'; şekiller gorsel/5-sinif-<k>-N.png, blogger/yazilar/5-sinif-<k>.html, blogger/yeni/5-sinif-<k>.json (labels yalnız ["5. Sınıf"]), kapak çizimi kaynak/gorsel/cizim/5-sinif-<k>.svg. Başlık ≤ 65 karakter, "5. Sınıf" ile başlar. Kapak etiketi "5. Sınıf · Matematik", tema "lgs". Önizleme klasörü ONIZ='/home/claude/is/yazi/5-sinif-<k>/' (oluştur). kaynak/gorsel/konular.json ortaktır: kaydı yalnız fcntl.flock kilidi altında (kilit: /home/claude/is/konular.lock) oku-ekle-yaz.
   Sonra `flock /home/claude/is/gorsel.lock python3 araclar/gorsel.py 5-sinif-<k>` -> gorsel/5-sinif-<k>.jpg.
   Yazı 5. sınıf öğrencisine ve velisine açık; örnekler özet ve testtekinin tekrarı olmaz.

## Denetle (bitirmeden)
- `python3 uret.py` (klasöründe), sonra kökte `sh kaynak/lgs-akis/arac/onizle.sh 5-sinif-<k>-konu-ozeti konu-ozeti` ve `sh kaynak/lgs-akis/arac/onizle.sh 5-sinif-<k>-yeni-nesil-test test`. UYARI kalmasın.
- /tmp/onizle/<ID>/*.png, kapak jpg ve yazı önizleme png'sinin HEPSİNE Read ile bak: çakışma, taşma, kesik yazı, yanıltan ya da cevabı ele veren şekil, büyük boşluk. Düzelt, yeniden bak.

Rapor en çok 8 satır: biten dosyalar, varsayım, bildiğin kusur.
