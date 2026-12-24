# TYT özeti bağımsız denetim + düzeltme

Depo /home/claude/pdf. Yalnız kaynak/<ID>/ klasörüne yaz; commit/push yok, ortak dosyalara ve DEVIR.md'ye dokunma, paket kurma. Önce /home/claude/is/brif.md'yi oku (kurallar orada).

1. ÇÖZÜM: PDF metnini (kaynak/<ID>/cikti.pdf, pdftotext + sayfa görüntüleri) kullanarak uret.py'deki assert/cevaplara BAKMADAN her örneği kendin baştan çöz (hesapları Python'da kaba kuvvetle yap), sonra karşılaştır. Kuralları, koşulları, formülleri ve "Sık hata" ✗/✓ çiftlerini de tek tek sına: ✗ gerçekten yanlış, ✓ gerçekten doğru mu; soru tek cevaplı ve eksiksiz mi; TYT dışı bilgi var mı.
2. TEKRAR: dosya/tyt/ altındaki konunun testinde ve eski özette (/home/claude/is/<ID>/eski.html) aynı kurgu (başka sayılarla bile) örnek var mı? "Sık hata" yanındaki örneğin cevabını veriyor mu?
3. GÖRÜNÜM: `cd /home/claude/pdf && python3 kaynak/<ID>/uret.py && /home/claude/is/onizle.sh <ID>`, tüm PNG'lere bak: yazı çizgiye değiyor mu, şekil ölçekli ve metinle uyumlu mu, kesilen/taşan var mı, büyük boşluk var mı, şekilsiz kutu var mı, ünite adı ve üst yazı "TYT Matematik" mi.
Bulduğun her hatayı uret.py'de DÜZELT, yeniden bas, yeniden bak. UYARI kalmasın.
Rapor en çok 8 satır: düzeltilenler; sonunda tek satır "YAYINLANABİLİR" ya da "YAYINLANMASIN: neden".
