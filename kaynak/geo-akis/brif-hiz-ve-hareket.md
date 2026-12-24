# Brif: TYT Hız ve Hareket Problemleri

- ID: `tyt-hiz-ve-hareket-problemleri-konu-ozeti` (test: `…-yeni-nesil-test`)
- Görünüm örneği: `kaynak/tyt-sayi-kesir-problemleri-konu-ozeti/` (uret.py + cikti.pdf). Aynı yeşil tema, logo, başlık kutusu, kutu düzeni. O klasöre dokunma.
- Metin ağırlıklı; şema/tablo yalnız anlamaya yarıyorsa (ör. yol çizgisi üstünde iki hareketli, pist). Süs şekli yok.
- A4, 4 sayfa, 8 kutu (sayfada 2). Kutu: 1–2 kısa cümle + formül/tablo/şema; Örnek 1 | Örnek 2 (çözüm yalnız işlem satırları); altta "Sık hata" (✗/✓).
- "sen" dili, emoji yok, "Neden?" paragrafı ve düz yazı çözüm yok. TYT dışı bilgi yok.

Kutular:
1. Yol, hız, zaman; birim çevirme (km/sa ↔ m/sn, dakika → saat)
2. Karşılaşma ve zıt yönde uzaklaşma
3. Aynı yönde yetişme ve arayı açma
4. Aynı yol, farklı hız: ters orantı, erken/geç varma
5. Ortalama hız (eşit süre / eşit yol ayrımı)
6. Dairesel pist (aynı ve zıt yön)
7. Tren, köprü, tünel ve akıntı
8. Sık Tuzaklar (2×2)

Başlık altı listesi (bolumler): Yol–hız–zaman, Karşılaşma, Yetişme, Ters orantı, Ortalama hız, Dairesel pist, Tren ve akıntı.
Her sayısal sonuç uret.py içinde `assert` ile denetlenir; sonuçlar gerçekçi hızlarla, temiz sayı çıkar.

## Test (`tyt-hiz-ve-hareket-problemleri-yeni-nesil-test`)
- Dosyalar: `test.html` + `uret.py` + `cikti.pdf`; iskelet: `kaynak/tyt-cember-ve-daire-yeni-nesil-test/uret.py`, ama tema yeşil (özetle aynı).
- 30 soru + çözümler; kolaydan zora; yaklaşık üçte biri senaryolu yeni nesil, araya serpiştirilmiş ("YENİ NESİL" etiketi yok).
- Metin ağırlıklı; şema/tablo yalnız anlamaya yarıyorsa ve cevabı ele vermiyorsa. Sayısal şıklar sıralı, doğru şık A–E'ye dengeli dağılır.
- Özetteki örneklerin kurgusu ve sayıları tekrar edilmez. Özetin anlatmadığı yöntem istenmez.
- Her cevap `assert` ile denetlenir.
