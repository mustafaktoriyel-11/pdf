# Konu paketi brifi (8. Sınıf LGS) – üretici ajan

Depo /home/claude/pdf, dal claude/lgs-8-uretim. Sana verilen KONU için dört şey yaz: konu özeti (8 sayfa), 20 soruluk test, blog yazısı, kapak.
Soru sorma, makul olanı seç, varsayımını raporla. Başka ajanlar aynı anda çalışıyor: geçici dosyalarını yalnız /home/claude/is/<k>/ altında tut. Commit/push/git checkout YOK. DEVIR.md ve ILERLEME.md'ye yazma. kaynak/ortak/, araclar/, liste.json, k/, sitemap ve depo köküne dokunma. Paket kurma.

## Önce oku
- kaynak/lgs-akis/DEVIR.md: "Özet standardı", "Test standardı", "Yazı ve kapak" bölümleri bağlayıcıdır.
- kaynak/lgs-akis/sinirlar.md (kendi konunun resmî program sınırları). Sınır dışı hiçbir şey anlatma, sorma.
- Onaylı örnek (kalite ölçüsü; önce görüntülerine Read ile bak): /home/claude/is/ref/lgs-uslu-ifadeler-konu-ozeti/s-*.png ve /home/claude/is/ref/lgs-uslu-ifadeler-yeni-nesil-test/s-*.png
- Kodları: kaynak/lgs-uslu-ifadeler-konu-ozeti/uret.py, kaynak/lgs-uslu-ifadeler-yeni-nesil-test/uret.py (yardımcıları kopyala), kaynak/geo-akis/blog-lgs-uslu-ifadeler.py, kaynak/ortak/ayt_ozet.py.

## Yaz
<k> = konunun kısa adı (aşağıda sana verilir).
1. kaynak/lgs-<k>-konu-ozeti/uret.py -> konu-ozeti.html (yaz(..., tema='lgs', ders='8. Sınıf Matematik'); çağrı biçimini örnekten al). 8 kutu, sayfada 1 kutu.
2. kaynak/lgs-<k>-yeni-nesil-test/uret.py -> test.html. ekle() denetimleri aynen; her cevap sorunun verilerinden kodla bağımsız hesaplanır (sabiti sabitle karşılaştıran assert yazma).
3. kaynak/geo-akis/blog-lgs-<k>.py (örneğin kopyası gibi): şekiller gorsel/lgs-<k>-N.png, blogger/yazilar/lgs-<k>.html, blogger/yeni/lgs-<k>.json, kapak çizimi kaynak/gorsel/cizim/lgs-<k>.svg. Önizleme klasörü ONIZ='/home/claude/is/yazi/<k>/' (yoksa oluştur). kaynak/gorsel/konular.json ortaktır: kaydı yalnız fcntl.flock kilidi altında (kilit: /home/claude/is/konular.lock) oku-ekle-yaz.
   Sonra `flock /home/claude/is/gorsel.lock python3 araclar/gorsel.py lgs-<k>` -> gorsel/lgs-<k>.jpg.

## Denetle (bitirmeden)
- `python3 uret.py` (klasöründe), sonra kökte `sh kaynak/lgs-akis/arac/onizle.sh lgs-<k>-konu-ozeti konu-ozeti` ve `sh kaynak/lgs-akis/arac/onizle.sh lgs-<k>-yeni-nesil-test test`. UYARI kalmasın, özet 8 sayfa.
- /tmp/onizle/<ID>/*.png, kapak jpg ve yazı önizleme png'sinin HEPSİNE Read ile bak: çakışma, taşma, kesik yazı, yanıltan ya da cevabı ele veren şekil, büyük boşluk, yarısı boş soru sayfası. Düzelt, yeniden bak.

Rapor en çok 8 satır: biten dosyalar, varsayım, bildiğin kusur.
