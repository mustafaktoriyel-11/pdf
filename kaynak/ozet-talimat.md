# §13 konu özeti yenileme talimatı (onaylı pilot: AYT Türev 1)

Depo: /home/user/pdf (dal claude/site-devir-14-geometri). COMMIT/PUSH YAPMA. dosya/, liste.json, kapak/ ve başkasının klasörüne dokunma.

## Örnek (Mustafa onayladı, birebir bu tarzda yaz)
- Kaynak: /home/user/pdf/kaynak/ayt-turev-1-konu-ozeti/konu-ozeti.html  ← <head>, <style> (.ornek dahil), .kolonlar düzeni, kutu iç yapısı, SVG biçimi buradan kopyalanır.
- Şablon belgeleri: /home/user/pdf/kaynak/README.md, /home/user/pdf/kaynak/sablon.css

## Girdi
Eski PDF: /home/user/pdf/dosya/<ayt|tyt>/<ID>.pdf. Metin: `pdftotext -layout`. Şekiller: `pdftoppm -r 80 -png` ile sayfa görüntüsüne Read ile bak.
Eski özetteki kutu konuları, sıra numaraları, kuralları, formülleri ve şekilleri KORUNUR (hiçbir konu düşmez); anlatım genişletilir. Eski kutudaki örnekler kullanılabilir ama test sorularının birebir çözümü olmasın.

## Çıktı
/home/user/pdf/kaynak/<ID>/konu-ozeti.html
- **Geometri = turuncu tema (Mustafa, kesin):** TYT/AYT Geometri özet ve testlerinde `<head>`e `<meta name="tema" content="turuncu">` koy ve `sablon.css`ten hemen sonra `<link rel="stylesheet" href="../geometri.css">` bağla (başlık kutusu, bölüm çubuğu, kutu başlıkları, formül, örnek, tablo ve üst yazı turuncu olur). Sayfa içi `<style>`a mavi sabit renk (`#f4f6ff`, `#eef1ff`, `#b7c3f5`) yazma; `var(--mavi)`, `var(--mz1)` kullan. Şekillerdeki renkler serbest.
- `<meta name="ust-yazi" content="<AYT|TYT> Matematik • <Ünite>">` (eski PDF'in sağ üst yazısıyla aynı), `<meta name="qr" content="https://pdf.mustafaktoriyel.com/k/<ID>/">`
- Başlık kutusu ve alt satır eski PDF'teki gibi. Bölüm şeridi eski gibi.
- Şerit: "<Konu>'yu ilk kez çalışıyorsan kutuları sırayla oku. Her kutuda önce <b>kural</b>, sonra <b>neden öyle olduğu</b>, ardından <b>çözümlü bir örnek</b> ve en sonda <b>sık yapılan hata</b> var." (Türkçe ek uyumuna dikkat: "Türev 2 konularını ilk kez…" gibi doğal bir kalıp kullan.)
- Kutu başlıklarında "S. …" soru numarası YOK; "… testindeki 30 soru…" cümlesi YOK.

## Her kutunun iç düzeni
1. Kural (`.formul` ya da kısa cümle, "Kural:" kalın)
2. `<b>Neden?</b>` bir-iki cümle: kuralın sezgisi (ezber değil, mantık)
3. `.ornek` blok(lar): soru + adım adım çözüm, kolaydan zora 1–3 örnek; cevap kalın
4. `.uyari` "Sık hata:" ya da `.ipucu` "İpucu:"
Sade Türkçe, "sen" dili, kısa cümleler. Konuyu ilk kez gören biri anlamalı. Uzunluk serbest.

## Biçim kuralları
- Emoji YOK; gerekirse küçük satır içi SVG simge.
- Matematik: üs <sup>, kesir .frac, kök .rad ya da √, türev ′ (U+2032), ∫ işareti; "x^(3/2)" gibi düz yazım yok.
- Şekiller satır içi SVG, eski PDF'tekilere benzer; koordinatlar doğru olsun (çizilen eğri yazılan fonksiyonla uyumlu).
- Kutu sayfa ortasında bölünmez; sütunları dengele, sayfa altlarında büyük boşluk bırakma; son sayfa kısa kalabilir.

## MATEMATİK DOĞRULUĞU (kritik)
Her örneği yazdıktan sonra python3 (gerekirse sympy: `python3 -c "import sympy"` dene) ile cevabı bağımsız hesapla. Raporda her örneği "soru → cevap → doğrulandı" diye listele.

## Basım ve kontrol
`cd /home/user/pdf && python3 kaynak/bas.py kaynak/<ID>/konu-ozeti.html <scratchpad>/<ID>/yeni.pdf`
`pdftoppm -r 80 -png .../<ID>/yeni.pdf .../<ID>/yeni` → her sayfaya Read ile bak (taşma, bölünen kutu, üst üste binme, bozuk kesir/kök, boşluk). QR alt bilgide görünmeli. pdftotext ile "S. " / "30 soru" / emoji olmadığını kontrol et. En çok ~5 tur düzelt.

## Rapor (kısa)
Sayfa sayısı; kutu listesi; örnek–cevap–doğrulama listesi; kalan sorunlar; PNG yolları.

## ŞEKİLLERDE ÇAKIŞMA YASAK (Mustafa, kesin kural)
- Hiçbir yazı (etiket, koordinat, eksen sayısı, nokta adı, formül) bir doğruya, eğriye, eksene, ızgara dışındaki başka çizgiye ya da başka bir yazıya değmeyecek, üstüne binmeyecek.
- Etiketleri çizgiden en az ~4 px uzağa, boş tarafa koy; gerekirse kısa bir kılavuz çizgiyle bağla ya da şekli büyüt. Eksen sayılarını eksenin dışına yaz.
- Kontrol: şekilli her sayfayı `pdftoppm -r 200` ile bas ve her şekle yakından (gerekirse `-x -y -W -H` ile kırparak) Read ile bak. Çakışma kalırsa bitmiş sayma. Raporda "şekil çakışma kontrolü: her şekil tek tek kontrol edildi" diye belirt.

## KUTU SIRASI (kesin)
Okuma sırası numara sırasıyla aynı olmalı: her sayfada satır satır (sol, sağ) → 1|2, 3|4, 5|6 … ya da sütun sütun (sol sütun yukarıdan aşağı, sonra sağ sütun) — ama sayfa içinde numaralar art arda olmalı ve bir sayfadaki en büyük numara bir sonraki sayfadaki en küçükten küçük olmalı. 5'ten sonra 4, 3'ten sonra 2 gibi geri dönüş YASAK. Bunun için sayfa altında boşluk kalabilir.
Gölgeli alanların (dolgu) içine ya da kenar çizgisine de yazı değmesin.
- Kesikli kılavuz çizgiler ve gri (eski/karşılaştırma) eğriler de çizgidir: yazı bunlara da değmez. Şeklin hiçbir parçası SVG kenarında kesilmez (viewBox yeterli olsun).
- Ajan "çakışma yok" dese de Opus kontrolünde çakışma çıkıyor: kırpımlara gerçekten büyütüp bak, her etiketin dört yanını kontrol et.
- Betiklerini YALNIZ kendi klasörüne koy: <scratchpad>/<ID>/ (ortak gen/ klasörü YASAK; başka ajanlar aynı anda çalışıyor).
