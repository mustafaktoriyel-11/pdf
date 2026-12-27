# mustafaktoriyel PDF şablonu (A4, Chromium)
- `sablon.css`: ortak stil. Yazı tipi DejaVu Sans (gövde) / DejaVu Serif (matematik), örnek PDF'lerdeki gömülü tiplerle aynı.
- `konu-ozeti.html`, `test.html`: örnek sayfalar (konu özeti s.1; test s.1 + cevap anahtarı). Kopyalayıp içeriği değiştirin.
- Sınıflar: `.baslik-kutusu` (+`.kisa`), `.serit`, `.bolum` (+`.t` turuncu), `.kolonlar > .kolon > .kutu` (`.bas` başlık + `.s` soru no, `.ic` gövde),
  `.formul`, `.ipucu`, `.uyari`, `.tablo`; test: `.bilgi`, sayfa içinde `.sorular > .soru` (`.no`, `.yn` YENİ NESİL, `.siklar > .sik`), `.matblok`; anahtar: `.anahtar`, `.cozumler > .cozum`.
- Matematik (ağsız): `<sup>`, `.frac><span>pay</span><span>payda</span>`, `.rad><span>kök içi</span>` (üstü çizgili √), kök/üs için Unicode (√, ², ⁴) da kullanılabilir. Grafik için satır içi SVG.
- Sayfa sonu: `<div class="sayfa-sonu"></div>`; `.kutu` ve `.soru` sayfa ortasında bölünmez, `.sorular` iki sütunu sayfa boyunca doldurur (column-fill:auto).
- **Geometri = turuncu tema (Mustafa, kesin):** TYT/AYT Geometri özet ve testlerinde `<head>`e `<meta name="tema" content="turuncu">` koy ve `sablon.css`ten hemen sonra `<link rel="stylesheet" href="../geometri.css">` bağla (başlık kutusu, bölüm çubuğu, kutu başlıkları, formül, örnek, tablo ve üst yazı turuncu olur). Sayfa içi `<style>`a mavi sabit renk (`#f4f6ff`, `#eef1ff`, `#b7c3f5`) yazma; `var(--mavi)`, `var(--mz1)` kullan. Şekillerdeki renkler serbest.
- **QR (Mustafa, kesin):** yeni her özet, test ve denemenin `<head>`inde `<meta name="qr" content="https://pdf.mustafaktoriyel.com/k/<o PDF'in id>/">` olur; `bas.py` alt bilgiye QR + "Sınıfta çoğaltıp dağıtabilirsiniz" koyar. Denemede kapağın sağ üstüne büyük QR de konur (kaynak/denemeler/qr_ekle.py). **QR'sız PDF olmaz (Mustafa, 27.12.2026):** kaynağı olmayan eski PDF'lere de QR eklendi (kaynak/eski_qr.py); siteye konmayan ders notlarında QR https://www.mustafaktoriyel.com adresine gider. Tarama: kaynak/qr_tara.py.
- Üst bilgi sağ yazısı: `<meta name="ust-yazi" content="9. Sınıf Matematik • ...">`. Alt bilgi "Sayfa n / N" otomatik.
- Basım: `python3 kaynak/bas.py kaynak/test.html cikti.pdf` (A4, arka plan açık, kenar boşlukları 12,2 mm yan / 21,9 mm üst / 14 mm alt).
- Not: Python `playwright` bu ortamda kurulu değil; `bas.py`, Node Playwright kullanan `bas.js`'i çağırır (NODE_PATH=/opt/node-tools/node_modules varsayılan).
- Başlık/alt bilgi logosu `logo.svg`'dir (base64 olarak şablona gömülür); logo/üst bilgi biçimi `bas.js` içindedir.
- Kutu başlıklarında renkler: lacivert #0b1a7a, mavi #1e3fd8, turuncu #ff8a1f (ölçülen değerler; `:root` değişkenleri).
