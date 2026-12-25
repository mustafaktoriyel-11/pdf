# Konu paketi brifi (6. Sınıf) – üretici ajan

Depo /home/claude/pdf, dal claude/6-sinif-uretim. Sana verilen KONU için dört şey yaz: konu özeti (sayfada 1 kutu), 20 soruluk test, blog yazısı, kapak.
Soru sorma, makul olanı seç, varsayımını raporla. Commit/push/git checkout YOK. DEVIR.md ve ILERLEME.md'ye yazma. kaynak/ortak/, kaynak/lgs-*, araclar/, liste.json, k/, sitemap ve depo köküne dokunma. Paket kurma. Alt ajan başlatma.

## Önce oku
- kaynak/lgs-akis/DEVIR.md: "Özet standardı", "Test standardı", "Yazı ve kapak" bölümleri bağlayıcıdır (8. sınıf yerine 6. sınıf; aşağıdaki farklarla).
- kaynak/6-sinif-akis/sinirlar.md: kendi konunun resmî sınırları ve KUTU LİSTESİ. Sınır dışı hiçbir şey anlatma, sorma.
- Onaylı örnek (kalite ölçüsü; önce görüntülerine Read ile bak): /home/claude/is/ref/konu-ozeti.png ve /home/claude/is/ref/yeni-nesil-test.png (sayfa sayfa: /home/claude/is/ref/lgs-uslu-ifadeler-*/s-*.png)
- Kodları: kaynak/lgs-uslu-ifadeler-konu-ozeti/uret.py, kaynak/lgs-uslu-ifadeler-yeni-nesil-test/uret.py (yardımcıları kopyala), kaynak/geo-akis/blog-lgs-uslu-ifadeler.py, kaynak/ortak/ayt_ozet.py.

## 6. sınıf farkları
- Okur 11–12 yaşında: sade, açık cümle, "sen". Terim ilk geçtiği yerde şekille ya da örnekle açıklanır. Negatif sayı ve harfli ifade yalnız sinirlar.md'nin o konuda izin verdiği ölçüde.
- Tema aynı turkuaz (tema='lgs', TEMALAR['lgs'], meta tema "lgs"), ama görünen HİÇBİR yerde "LGS" ya da "8. Sınıf" geçmez: ders='6. Sınıf Matematik'. (Logodaki alt yazı kalır.)
- Ondalıkta virgül, çarpma ×, bölme ÷ ; büyük sayılar üçlü bölük, kırılmaz boşluk.
- Test süresi 40 dk (yazıda da). Metin 2–3 satır, 1–3 adımlı sorular, 6–7 senaryolu.
- Sayfa düzeni: testte sorular arasında geniş boşluk, sütun altında yarım sütun boşluk KALMASIN (8. sınıfın en sık kusuru); KIR'ı, şekil boyunu, soru sırasını ayarla. SVG genişliği testte ≤ 322.
- Geometride şekilden ölçerek/bakarak cevap bulunmasın: şematik çiz, "Şekiller ölçekli değildir" notu.
- Özet–test–yazı arasında aynı kurgu (başka sayıyla bile) OLMASIN; yazmadan önce üçünün bağlam listesini ayır.
- Geçici dosyaların /home/claude/is/<k>/ altında olsun (başka üreticiler aynı anda çalışıyor).

## Yaz (<k> = konunun kısa adı, KONU adı sinirlar.md'de)
1. kaynak/6-sinif-<k>-konu-ozeti/uret.py -> konu-ozeti.html. Kutu sayısı = sayfa sayısı = sinirlar.md'deki liste. Her kutuda: tek cümlelik kural, neden öyle olduğunu gösteren BÜYÜK ve konuya özgü model, Örnek 1 | Örnek 2, 3 "Sen dene", "Sık hata".
2. kaynak/6-sinif-<k>-yeni-nesil-test/uret.py -> test.html. ekle() denetimleri aynen; her cevap sorunun verilerinden kodla bağımsız hesaplanır (sabiti sabitle karşılaştıran assert yazma). A=B=C=D=5, üç aynı harf üst üste yok, senaryolu 6–7. Son sayfa anahtar + kısa çözümler.
3. kaynak/geo-akis/blog-6-sinif-<k>.py: AD='6-sinif-<k>'; şekiller gorsel/6-sinif-<k>-N.png, blogger/yazilar/6-sinif-<k>.html, blogger/yeni/6-sinif-<k>.json (labels yalnız ["6. Sınıf"]), kapak çizimi kaynak/gorsel/cizim/6-sinif-<k>.svg. Başlık ≤ 65 karakter, "6. Sınıf" ile başlar. Kapak etiketi "6. Sınıf · Matematik", tema "lgs". Önizleme klasörü ONIZ='/home/claude/is/yazi/6-sinif-<k>/' (oluştur). kaynak/gorsel/konular.json ortaktır: kaydı yalnız fcntl.flock kilidi altında (kilit: /home/claude/is/konular.lock) oku-ekle-yaz.
   Sonra `flock /home/claude/is/gorsel.lock python3 araclar/gorsel.py 6-sinif-<k>` -> gorsel/6-sinif-<k>.jpg.
   Yazı 6. sınıf öğrencisine ve velisine açık; örnekler özet ve testtekinin tekrarı olmaz.

## Denetle (bitirmeden)
- `python3 uret.py` (klasöründe), sonra kökte `sh kaynak/lgs-akis/arac/onizle.sh 6-sinif-<k>-konu-ozeti konu-ozeti` ve `sh kaynak/lgs-akis/arac/onizle.sh 6-sinif-<k>-yeni-nesil-test test`. UYARI kalmasın.
- /tmp/onizle/<ID>/*.png, kapak jpg ve yazı önizleme png'sinin HEPSİNE Read ile bak: çakışma, taşma, kesik yazı, yanıltan ya da cevabı ele veren şekil, büyük boşluk. Düzelt, yeniden bak.

Rapor en çok 8 satır: biten dosyalar, varsayım, bildiğin kusur.

## Ek (6. sınıf)
- Fazladan örnek: /home/claude/is/ref/5-sinif-geometrik-sekiller-*/s-*.png (en yakın ortaokul işi; kodu kaynak/5-sinif-geometrik-sekiller-*/uret.py). Kurguyu değil kaliteyi ve yardımcıları al.
- PDF kimlikleri baştan `6-sinif-<k>-konu-ozeti` ve `6-sinif-<k>-yeni-nesil-test`: karekod (k/<ID>/) ve yazıdaki data-pdf aynı ID.
- Ünite adı (üst yazı, başlık) sinirlar.md'deki KONU adıyla harfi harfine aynı.
- Özetteki "Sık hata", yanındaki örneğin ya da "Sen dene"nin cevabını vermesin.
- Şık değerleri birbirinden farklı ve olası yanlışlardan gelsin; en uzun şık hep doğru olmasın.
