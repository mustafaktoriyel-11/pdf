# Pilot: 9. Sınıf 1. Dönem 2. Yazılı – Konu Özeti (şekil ağırlıklı yeni biçim)

Amaç: Eski özet yazıya boğulmuş (≈250 kelime/sayfa). Yeni özet geometri özetlerindeki biçimde olacak: şekil + kural + tek kısa cümle. Hedef: sayfa başına EN ÇOK ~110 kelime.

## Dosyalar
- Depo: /home/claude/chk-pdf. YALNIZ şu klasöre yaz: kaynak/9-sinif-2-yazili-yeni/ (uret.py + konu-ozeti.html). Başka dosyaya dokunma. git commit/push YAPMA. dosya/ ve liste.json'a dokunma.
- Biçim örneği: kaynak/tyt-aci-kenar-bagintilari-konu-ozeti/uret.py ve konu-ozeti.html (CSS'i buradan al). Çizim kütüphanesi: kaynak/geo-akis/sekil.py (değiştirme; graf ve sayı doğrusu yardımcılarını kendi uret.py'ne yaz).
- Tema MAVİ: geometri.css bağlama, `<meta name="tema">` koyma. Turuncu sabit renkleri (#b85a1c vb.) kullanma; var(--mavi), var(--lacivert), var(--kenar).
- meta: ust-yazi "9. Sınıf Matematik • Konu Özeti"; qr "https://pdf.mustafaktoriyel.com/k/9-sinif-matematik-1-donem-2-yazili/".
- Başlık kutusu: "9. Sınıf Matematik<br>1. Dönem 2. Yazılı – Konu Özeti"; alt satır: "Aralıklar • Sayı kümeleri • Mutlak değer • Doğrusal fonksiyon • Görüntü kümesi • Dönüşümler • V grafiği • Problemler • Üçgen".
- Şerit: "<b>Önce şekle bak, sonra kuralı oku.</b> Örnekleri çözümü kapatıp kendin dene."
- Basım: python3 kaynak/bas.py kaynak/9-sinif-2-yazili-yeni/konu-ozeti.html /home/claude/pilot/ozet.pdf

## Her kutu
Üst: büyük şekil (sol) + kural/formül (sağ, büyük) + TEK kısa cümle. Alt: Örnek 1 | Örnek 2 | Sık hata (✗ ve ✓, küçük şekil ya da işlem). Her örneğin kendi şekli/grafiği/sayı doğrusu var; çözüm 1–2 satır İŞLEM, düz yazı yok. "Neden?" paragrafı yok. Sayfada 2 kutu, 5 sayfa, 10 kutu; numaralar yukarıdan aşağı sıralı. Kutu bölünmez, sayfalar dengeli dolar.
Renk dili (bütün özette aynı): x ile ilgili = mavi #1e3fd8, y / f(x) ile ilgili = yeşil #12894f, bilinmeyen/cevap = turuncu #e8640c, yanlış = kırmızı #d02a2a. Renk tek başına anlam taşımasın (fotokopi): kesikli çizgi, dolu/boş nokta, ok da kullan.

## İçerik (sayılar kesin; ek sayı uydurma)
1. **Aralıklar** — Şekil: sayı doğrusunda [−1, 4): solda dolu, sağda boş nokta. Kural: "● dâhil [ ]   ○ hariç ( )". Örnek 1: A=[−1,4), B=(2,9], A∩B? iki renkli üst üste çubuk → (2, 4). Örnek 2: aynı A, B, A∪B? → [−1, 9]. Sık hata: ✗ 4 ∈ [−1,4)  ✓ 4 hariç, boş nokta.
2. **Sayı Kümeleri** — Şekil: iç içe ℕ ⊂ ℤ ⊂ ℚ ⊂ ℝ, her halkada bir örnek (5, −3, 1/2, √2). Kural: "ℕ ⊂ ℤ ⊂ ℚ ⊂ ℝ"; cümle: ℚ ve ℝ'de iki sayının arasında hep başka sayı vardır. Örnek 1: −2,7 < x < 3,1 kaç tam sayı? noktalı sayı doğrusu → −2 … 3 → 6. Örnek 2: 0,3 ile 0,4 arasında? büyütülmüş sayı doğrusu → 0,35. Sık hata: ✗ 7 ile 8 arasında tam sayı var  ✓ ℤ'de yok, ℚ'da 7,5 var.
3. **Mutlak Değer = Uzaklık** — Şekil: merkez a, iki yana r oklu sayı doğrusu. Kural: "|x − a| ≤ r → a − r ≤ x ≤ a + r"; cümle: a'ya uzaklık en çok r. Örnek 1: |x − 2| ≤ 6 → [−4, 8]. Örnek 2: kantar/terazi çizimi, ekranda 12 kg, sapma en çok 0,5 → |x − 12| ≤ 0,5 → [11,5; 12,5]. Sık hata: |x − 2| ≤ 4 için ✗ −4 ≤ x ≤ 4  ✓ −2 ≤ x ≤ 6.
4. **Doğrusal Fonksiyon** — Şekil: f(x)=2x+1 grafiği, (0,1) işaretli, eğim üçgeni (1 sağa, 2 yukarı). Kural: "f(x) = ax + b", "a = Δy / Δx", cümle: b, y eksenini kestiği yer. Örnek 1: f(1)=5, f(4)=14 noktaları → a = 9/3 = 3, b = 2 → f(x)=3x+2. Örnek 2: f(x) = −2x + 6 grafiği, sıfırı? → x = 3. Sık hata: f(x) = −x + 3 ✗ artan ✓ a < 0: azalan (küçük grafik).
5. **Tanım ve Görüntü Kümesi** — Şekil: parça doğrusal grafik (−3,−3)→(−1,3)→(1,3)→(3,−3)→(5,−1); x izdüşümü mavi çubuk [−3,5], y izdüşümü yeşil çubuk [−3,3]. Kural: "x'e in: tanım   y'ye git: görüntü". Örnek 1: f:[1,6]→ℝ, f(x)=−x+5 grafiği → f(1)=4, f(6)=−1 → [−1, 4]. Örnek 2: üstteki grafikte f(x) > 0 nerede? sıfırlar −2 ve 2 → (−2, 2). Sık hata: ✗ artan = pozitif ✓ artan: yükselir, pozitif: eksenin üstünde (iki küçük grafik).
6. **Öteleme ve Yansıma** — Şekil: y=x (gri kesikli) ile üç kopya ya da 3 küçük grafik: f(x)+2 yukarı, f(x−2) sağa, −f(x) yansıma, oklu. Kural: "f(x) + k ↑   f(x − r) →   −f(x) yansır". Örnek 1: g(x) = 2·f(x+1) − 4, f(x)=x → 2(x+1) − 4 = 2x − 2 (grafik; (0,−2), (1,0)). Örnek 2: g(x) = −f(x−2) − 3, f(x)=x → −(x−2) − 3 = −x − 1 (grafik; (0,−1), (−1,0)). Sık hata: ✗ f(x − 2) sola ✓ f(x − 2) sağa.
7. **Mutlak Değer Fonksiyonu** — Şekil: yan yana V: |x − 1| − 3, tepe (1,−3), sıfırlar −2 ve 4; ters V: −|x + 2| + 3, tepe (−2,3), sıfırlar −5 ve 1. Kural: "V: tepe en küçük   ters V: tepe en büyük". Örnek 1: f(x)=|3x − 9| → tepe (3,0), f(1)=6, f(5)=6. Örnek 2: 2|x − 5| + 1 = 9 → |x − 5| = 4 → x = 1 ya da 9 (sayı doğrusu). Sık hata: |x − 5| = 4 ✗ yalnız x = 9 ✓ x = 9 ve x = 1.
8. **Doğrusal Problemler** — Şekil: iki tarife grafiği A: 50 + 8x, B: 20 + 11x, kesişim (10, 130), solda B ucuz, sağda A ucuz bölgeleri. Kural: "Kesişimi bul, sonra hangisi altta bak". Örnek 1: aynı tarifeler, A ne zaman ucuz? 50 + 8x < 20 + 11x → x > 10 → en az 11. Örnek 2: gider 5000, birim maliyet 80, fiyat 130, kâr? 130x > 5000 + 80x → x > 100 → en az 101 ürün (küçük grafik ya da kutu simgesi). Sık hata: x > 100 için ✗ en az 100 ✓ en az 101 (100'de kâr 0).
9. **Üçgende Kenarlar** — Şekil: kenarları b, c sabit, a değişen üçgen. Kural: "|b − c| < a < b + c"; cümle: büyük açının karşısında büyük kenar. Örnek 1: kenarlar 4, 11, x tam sayı → 7 < x < 15 → 8 … 14 → 7 değer. Örnek 2: A=80°, B=40° üçgeni → C=60°, |AC| < |AB| < |BC| (karşısındaki açının rengi/yayı). Sık hata: 3, 4, 7 ✗ üçgen olur ✓ 3 + 4 = 7, düz çizgi olur.
10. **Üçgende Açılar** — Şekil: A üstte, BC uzatılmış, D dış açı; iki iç açı ve dış açı renkli. Kural: "dış açı = uzak iki iç açının toplamı". Örnek 1: iç açılar 35° ve 70° → dış açı 105°. Örnek 2: ikizkenar, tepe 100° → taban (180 − 100)/2 = 40°. Sık hata: ✗ dış açı = yanındaki iç açı ✓ yanındaki ile toplamı 180°.

## Kurallar
- Hiçbir yazı çizgiye, eğriye, eksene, dolguya, başka yazıya değmez; SVG kenarında kesilmez. Etiket çizgiden ≥4 px uzak.
- Şekiller ölçekli: grafikler fonksiyonla hesaplanır, üçgen açı/kenarları gerçek. uret.py içinde bu içeriğin bütün cevapları için assert koy.
- Emoji yok. Eksi işareti "−" (U+2212). Ondalık virgülle. Sade Türkçe, "sen" dili. "ℝ/ℤ" karakterleri fontta çıkıyor mu PDF'te bak.
- Yazı boyu en az 10,5px; kural en az 15px.

## Süreç (kota)
En çok 4 basım turu. Kontrol: pdftoppm -r 110 ile sayfaları bas, Read ile bak; düzeltmede yalnız değişen yeri kırp (-x -y -W -H).
Rapor (en çok 12 satır): sayfa sayısı, sayfa başı kelime, assert sonucu, kalan sorun. Sorun varsa gizleme.
