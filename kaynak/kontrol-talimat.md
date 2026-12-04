# Konu özeti KONTROL talimatı (bağımsız kontrolcü)

Sen yazar değilsin, kontrolcüsün. Depo /home/user/pdf. COMMIT/PUSH YAPMA. Yalnız verilen kaynak/<ID>/konu-ozeti.html'i düzeltebilirsin.
Kurallar: /home/user/pdf/kaynak/ozet-talimat.md (oku).

Her ID için:
1. MATEMATİK: `cd /home/user/pdf && python3 kaynak/bas.py kaynak/<ID>/konu-ozeti.html <K>/<ID>.pdf` ve `pdftotext -layout`. Her örneği ve kural satırındaki her sayısal iddiayı yazarın betiğine BAKMADAN kendin python/sympy ile yeniden çöz. Soru metni ile çözüm tutarlı mı, cevap doğru mu, Türkçe anlam doğru mu. Yanlışı düzelt.
2. ŞEKİLLER: `node /home/user/pdf/kaynak/svgler.js /home/user/pdf/kaynak/<ID>/konu-ozeti.html <K>/<ID>` her SVG'yi 3x PNG yapar (<K>-svgN.png). HER PNG'ye Read ile bak. Ara: yazı bir çizgiye/eğriye/eksene/kesikli çizgiye/dolgu kenarına/başka yazıya değiyor ya da 3 px'ten yakın mı; SVG kenarında kesilen parça; çizilen eğri/nokta yazılan fonksiyon/değerlerle uyumlu mu (koordinatları hesapla). Sorun varsa SVG'de text x/y'yi kaydır veya viewBox'ı büyüt, yeniden üret, tekrar bak.
3. SAYFA: `pdftoppm -r 70 -png` ile her sayfaya bak: kutu numaraları sırayla mı (geri dönüş yok), bölünen kutu, taşma, alt bilgiye değen kutu, "S. n" / "30 soru" / emoji yok mu, QR görünüyor mu.
<K> = <scratchpad>/kontrol2 (oturumun scratchpad yolu)

Rapor (kısa): her ID için "GEÇTİ" ya da "DÜZELTİLDİ: ne" ya da "KALDI: ne". Uzun liste yazma.
