# TYT konu özeti yenileme – ajan brifi

Depo: /home/claude/pdf (main). Sana verilen <ID> için YALNIZ kaynak/<ID>/ klasörüne yaz. Commit/push yapma, DEVIR.md'ye yazma, paket kurma, ortak dosyaları değiştirme. Soru sorma; makul olanı seç.

## Oku
1. kaynak/ortak/ayt_ozet.py (ortak şablon, mavi tema) ve örnek kaynak/ayt-turev-1-konu-ozeti/uret.py.
2. Eski özet: kaynak/<ID>/konu-ozeti.html (kurallar buradan korunur, metin kısalır, ÖRNEKLER YENİ).
3. Konunun testi: dosya/tyt/<ID içinde konu-ozeti yerine yeni-nesil-test>.pdf -> `pdftotext -layout`; şekilli sorular için sayfaları `pdftoppm -r 60 -png` ile /home/claude/is/<ID>/ altında görüntüye çevirip bak. Testteki soruları tekrar etme: aynı kurgu başka sayılarla da tekrar sayılır. Eski özetin örneklerini de tekrarlama.

## Yaz: kaynak/<ID>/uret.py (çıktı konu-ozeti.html'in üstüne yazılır; eskisini ÖNCE oku, /home/claude/is/<ID>/eski.html olarak yedekle)
Son satır: yaz(D, PID, '<ÜNİTE adı birebir>', '<ÜNİTE> – Konu Özeti', [alt başlıklar], '', '<ÜNİTE BÜYÜK HARF (İ'ye dikkat)>', [[B1,B2],[B3,B4],...], sinav='TYT')
Alt başlıklar: 5–8 kısa madde, konunun bölümleri ("Konu Özeti", "Sık tuzaklar" gibi şeyler yazma).

## Düzen (onaylı pilot: Mutlak Değer)
- Sayfada 2 kutu. Her kutu: tek cümlelik kural, BÜYÜK şekil + formül, yan yana 2 örnek, altta "Sık hata" ✗/✓.
- Genelde 8 kutu / 4 sayfa; konu gerektiriyorsa 10 / 5. Başlık 2–5 sözcük. Sade: az kelime, "Neden?" paragrafı ve düz yazı yok. "sen" dili, emoji yok.
- Her kutuda gerçek bir şekil/şema olsun (sayı doğrusu, tablo, Venn, ağaç, grafik, kap, yol çizgisi...), sırf formül kutucuğu yığma. Şekilleri SVG ile çiz (Graf sınıfı ya da kendi SVG yardımcıların, uret.py içinde). Ek CSS gerekiyorsa kutunun içine <style> koyabilirsin ama şablonun görünümünü bozma.
- Mavi tema. Turuncu yalnız şekilde ikinci vurgu rengi.

## İçerik
- TYT müfredatı dışına çıkma. Koşulları tam yaz (a>0, payda ≠ 0, x tam sayı...).
- Örnek çözümü 1–2 satır işlem. HER cevabı kodda assert ile bağımsız hesaplayarak doğrula (kaba kuvvet / sayma; sabiti sabitle karşılaştıran boş assert yazma).
- "Sık hata" yanındaki örneklerin cevabını vermesin.
- "En büyük/en küçük/kaç değer" sorusunda sayı kümesini yaz; sıkı olmayan sınırdan en büyük/en küçük sorma.
- formul() içinde üs (<sup>) veya kesirle karışık metni TEK <span> içine al (flex parçalamasın).

## Şekil kalitesi
- Ölçekli ve metinle çelişmez; yazı çizgiye, dolguya, başka yazıya değmez, SVG kenarında kesilmez; sayfa/kutu taşmaz (kutular overflow:hidden, taşan içerik sessizce kesilir). Şekilden sayarak örnek cevabı hazır görünmesin.
- Kutularda büyük boşluk bırakma (şekli büyüt).

## Denetim (bitirmeden)
`cd /home/claude/pdf && python3 kaynak/<ID>/uret.py && /home/claude/is/onizle.sh <ID>`
Betik PDF'i kaynak/<ID>/cikti.pdf'e basar, taşma/çakışma denetler, sayfaları /home/claude/is/<ID>/s-*.png yapar. UYARI satırı kalmasın; sayfa sayısı = beklenen. PNG'lerin HEPSİNE Read ile bak ve düzelt.
