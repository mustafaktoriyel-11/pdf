> GÜNCELLEME (23 Aralık 2026): Özet ve test düzeni değişti, artık ŞEKİL AĞIRLIKLI. Önce DEVIR.md oku; bu dosyayla çelişen yerde DEVIR.md geçerli.

# Yeni TYT geometri konusu: özet + yeni nesil test (genel brif)

Depo /home/user/pdf. COMMIT/PUSH YAPMA. dosya/, liste.json, kapak/, k/, blogger/ ve başka konuların klasörlerine DOKUNMA. Betiklerini yalnız kendi klasörüne koy: /tmp/claude-0/s/238859694648/scratchpad/geo/<KONU-SLUG>/ (başka ajanlar aynı anda çalışıyor).
Konuya özel bilgiler (id'ler, başlık, alt başlıklar, kapsam) konu brifinde: /tmp/claude-0/s/238859694648/scratchpad/geo/<KONU-SLUG>/brif.md — önce onu oku.

## Ortak kurallar (Mustafa, kesin)
- Geometri = TURUNCU tema: `<meta name="tema" content="turuncu">`, `<link rel="stylesheet" href="../sablon.css"><link rel="stylesheet" href="../geometri.css">`. Sayfa içi stile mavi sabit renk yazma.
- `<meta name="ust-yazi" content="TYT Geometri • <Konu>">`, QR: `<meta name="qr" content="https://pdf.mustafaktoriyel.com/k/<O PDF'İN KENDİ ID'Sİ>/">`.
- Şekillerde hiçbir yazı/sayı/etiket çizgiye, yaya, eksene, kesikli çizgiye, dolguya ya da başka yazıya değmez/binmez (en az ~4 px boşluk); şekil SVG kenarında kesilmez; açı yayı ve etiketi doğru açının içinde; çizim yazılan dereceye/uzunluğa UYGUN (koordinatları python'la hesapla, göz kararı çizme). Bir şekilde "ölçekli değildir" demek yerine ölçekli çiz.
- Kutular / sorular numara sırasıyla okunur, geri dönüş yok.
- Emoji yok (gerekirse SVG simge). Sade Türkçe, "sen" dili.
- Konunun önceki konularla (Doğruda Açılar, Üçgende Açılar, Dik Üçgen ve Pisagor) çakışan kısımlarını yeniden anlatma; gerekiyorsa tek cümleyle hatırlat.
- Matematik doğruluğu kritik: her örnek/soru python ile bağımsız hesaplanır.

## Yazar-1: konu özeti → kaynak/<OZET-ID>/konu-ozeti.html
- Talimat: /home/user/pdf/kaynak/ozet-talimat.md ("Girdi/eski PDF" kısmı hariç: bu konu YENİ, eski PDF yok; kapsamı konu brifinden al). Onaylı örnek (yapıyı birebir izle): /home/user/pdf/kaynak/tyt-dik-ucgen-ve-pisagor-konu-ozeti/konu-ozeti.html.
- 8–10 kutu, kutu: Kural → Neden? → çözümlü örnek(ler) kolaydan zora → Sık hata/İpucu. 3–4 sayfa.
- Başlık kutusu: `<h1>TYT Geometri<br><Konu> – Konu Özeti</h1>`, `.alt` = konu brifindeki bölüm listesi (• ile).
- Bas: `cd /home/user/pdf && python3 kaynak/bas.py kaynak/<OZET-ID>/konu-ozeti.html <klasörün>/ozet.pdf`.

## Yazar-2: yeni nesil test → kaynak/<TEST-ID>/test.html + kaynak/<TEST-ID>/dogrula.py
- Onaylı örnek (yapıyı birebir izle): /home/user/pdf/kaynak/tyt-dik-ucgen-ve-pisagor-yeni-nesil-test/test.html ve dogrula.py; şablon belgeleri kaynak/README.md.
- Başlık `<h1>TYT Geometri<br><Konu> – Yeni Nesil Test</h1>`, aynı `.alt` listesi, bilgi satırı Süre: 50 dk, şerit metni örnekteki gibi (konu adıyla), bölüm çubuğu "<KONU BÜYÜK HARF> (Sorular 1–30)".
- 30 soru, hepsi YENİ NESİL (gerçek hayat bağlamı: harita, kat planı, çatı, rampa, park, bayrak, makas, saat, bina, kaldırım, tabela…) + şekil (SVG); kolaydan zora; 5 şık A–E, tek doğru; şıkların yeri dengeli dağılsın (her harf 4–8 kez).
- Son sayfa: Cevap Anahtarı tablosu + Kısa Çözümler (örnekteki gibi).
- dogrula.py: her soruyu koordinatlı kurulum ya da formülle python'da çözer, doğru şıkkın tek olduğunu (diğer şıkların farklı) ve anahtarla uyumu denetler; "30/30" basar.
- Özetteki örneklerin birebir aynısı soru olmasın.
- Bas: `python3 kaynak/bas.py kaynak/<TEST-ID>/test.html <klasörün>/test.pdf`; 6 sayfa civarı; sayfalara bak.

## Kontrolcü (bağımsız)
- Talimat: /home/user/pdf/kaynak/kontrol-talimat.md (<K> = /tmp/claude-0/s/238859694648/scratchpad/geo/<KONU-SLUG>/kontrol). Özet ve TEST için uygula. Testte ayrıca: her soruyu dogrula.py'ye bakmadan kendin çöz; tek doğru şık; anahtar = senin çözümün = dogrula.py; şekiller verilen değerlere uygun. `node /home/user/pdf/kaynak/svgler.js <html> <K>/<ad>` her SVG'yi 3x PNG yapar; HER PNG'ye Read ile bak.
- Yalnız kaynak/<OZET-ID>/ ve kaynak/<TEST-ID>/ dosyalarını düzeltebilirsin. Düzelttiysen dogrula.py'yi yeniden çalıştır, yeniden bas, yeniden bak.
- Rapor kısa: GEÇTİ / DÜZELTİLDİ: ne / KALDI: ne; son anahtar; sayfa sayıları.
