K = Konu(11, 'ustel-fonksiyon', 'Üstel Fonksiyonlar', ['Üstel fonksiyon', 'Artan-azalan', 'Grafik özellikleri', 'Öteleme', 'Büyüme', 'Azalma', 'Üstel denklem'], 391, 1107,
         testalt=['Değer', 'Grafik', 'Artan-azalan', 'Dönüşüm', 'Büyüme-azalma', 'Denklem-eşitsizlik'])
k = K.kutu
def g(fs, x0=-4, x1=4, y0=-1, y1=8, b=15, n=()): return grf(fs, x0, x1, y0, y1, b, n, xi=2, yi=4)
f2 = lambda x: 2.0 ** x; fy = lambda x: .5 ** x
k('Üstel Fonksiyon', 'a > 0 ve a ≠ 1 için f(x) = aˣ. Tanım kümesi ℝ, görüntü kümesi (0, ∞).',
  yanyana_(g([f2], n=[(0, 1), (1, 2), (2, 4)]), tab(['x', '−2', '0', '3'], ['2ˣ', '1/4', '1', '8'])),
  'Pozitif bir sayının her kuvveti pozitiftir.',
  ('f(x) = 3ˣ için f(4)?', ['3⁴'], '81'),
  ('f(x) = 5ˣ için f(−2)?', ['1/5²'], '1/25'),
  [('2⁰?', '1'), ('aˣ sıfır olur mu?', 'Hayır'), ('(−2)ˣ üstel fonksiyon mu?', 'Hayır')],
  ('2⁻³ = −8 almak', 'Negatif üs tersini aldırır.', '−8', '1/8'))
k('Artan ve Azalan', 'a > 1 ise artan, 0 < a < 1 ise azalan; iki durumda da birebirdir.',
  g([f2, (fy, TURUNCU)]), 'a > 1 iken her adımda büyüyen bir çarpanla, küçükken küçülen bir çarpanla ilerlenir.',
  ('f(x) = (1/3)ˣ artan mı?', ['taban 1’den küçük'], 'Azalan'),
  ('1,5³ mü 1,5² mi büyük?', ['taban > 1'], '1,5³'),
  [('(0,4)² ile (0,4)⁵: büyük?', '(0,4)²'), ('y = 2ˣ ile y = (1/2)ˣ simetrik mi?', 'y eksenine göre'), ('Birebir mi?', 'Evet')],
  ('Taban küçükken de sıralamayı aynı tutmak', 'Azalanda eşitsizlik yön değiştirir.', '0,5³ > 0,5²', '0,5³ < 0,5²'))
k('Grafik Özellikleri', 'Grafik (0, 1) noktasından geçer; y = 0 doğrusu yatay asimptottur.',
  g([f2, (lambda x: 3.0 ** x, TURUNCU)], n=[(0, 1)]), 'a⁰ = 1; x → −∞ iken aˣ sıfıra yaklaşır.',
  ('y = 7ˣ y eksenini nerede keser?', ['x = 0'], '(0, 1)'),
  ('x = 2’de 3ˣ ve 2ˣ’ten hangisi büyük?', ['9 > 4'], '3ˣ'),
  [('x ekseni kesilir mi?', 'Hayır'), ('f(1) her zaman?', 'a'), ('x < 0 iken 3ˣ mi 2ˣ mi büyük?', '2ˣ')],
  ('x ekseninde sıfır aramak', 'aˣ hiçbir x için sıfır değildir.', 'aˣ = 0', 'çözüm yok'))
k('Öteleme ve Yansıma', 'y = a^(x − r) + k: r sağa, k yukarı; asimptot y = k. y = −aˣ x eksenine göre yansımadır.',
  g([f2, (lambda x: 2.0 ** (x - 1) + 2, TURUNCU)]), 'Fonksiyon dönüşümleri her fonksiyonda aynı çalışır.',
  ('y = 3ˣ − 4 görüntü kümesi?', ['3ˣ > 0'], '(−4, ∞)'),
  ('y = 2^(x − 3) + 1, x = 3’te?', ['2⁰ + 1'], '2'),
  [('y = 5ˣ + 2 asimptotu?', 'y = 2'), ('y = −2ˣ görüntü?', '(−∞, 0)'), ('y = 2^(x + 4) hangi yöne?', 'Sola')],
  ('Asimptotu hep y = 0 sanmak', 'Dikey öteleme asimptotu da taşır.', 'y = 0', 'y = k'))
k('Üstel Büyüme', 'Her eşit sürede aynı katla büyüyen nicelik: N(t) = N₀ · bᵗ (b > 1).',
  tab(['saat t', '0', '1', '2', '3'], ['bakteri 50·2ᵗ', '50', '100', '200', '400']), 'Artış miktarı eldekiyle orantılıdır.',
  ('50 · 2ᵗ modelinde 5. saat?', ['50 · 32'], '1600'),
  ('1000 TL yılda %10 büyürse 2 yıl sonra?', ['1000 · 1,1²'], '1210'),
  [('%25 artışın çarpanı?', '1,25'), ('100·3ᵗ, t = 2?', '900'), ('Başlangıç değeri hangisi?', 'N₀')],
  ('%10 artışı her yıl sabit 100 TL saymak', 'Faiz yeni tutar üzerinden hesaplanır.', '1200', '1210'))
k('Üstel Azalma ve Yarı Ömür', 'N(t) = N₀ · (1/2)^(t/T); T yarılanma süresi.',
  g([lambda x: 8 * .5 ** (x / 2) if x >= 0 else None], -1, 7, -1, 9, 14), 'Her T sürede kalan miktar yarıya iner.',
  ('80 g madde, yarı ömür 5 yıl; 15 yıl sonra?', ['3 yarılanma'], '10 g'),
  ('Değeri yılda %20 düşen 500 bin TL’lik araç 2 yıl sonra?', ['500 · 0,8²'], '320 bin TL'),
  [('%30 azalışın çarpanı?', '0,7'), ('64 g, 2 yarılanma?', '16 g'), ('Miktar sıfırlanır mı?', 'Modelde hayır')],
  ('İki yarılanmada tamamı biter', 'Her seferinde kalanın yarısı gider.', '0', 'dörtte biri kalır'))
k('Üstel Denklem ve Eşitsizlik', 'aˣ = aʸ ⇔ x = y. a > 1 ise aˣ > aʸ ⇔ x > y; 0 < a < 1 ise yön değişir.',
  formul('4ˣ = 8 → 2^(2x) = 2³ → x = 3/2'), 'Üstel fonksiyon birebirdir.',
  ('3^(x + 1) = 81?', ['x + 1 = 4'], '3'),
  ('(1/2)ˣ > 1/8 çözümü?', ['yön değişir'], 'x < 3'),
  [('5ˣ = 1?', '0'), ('9ˣ = 27?', '3/2'), ('2ˣ > 32?', 'x > 5')],
  ('Tabanları eşitlemeden üsleri eşitlemek', 'Önce aynı tabana yazılır.', '4ˣ = 8 → x = 8', '2^(2x) = 2³'))

T = K.T
S(T, 'f(x) = 3ˣ için f(2) + f(0) kaçtır?', 10, '9 + 1.', (6, 7, 9, 12))
S(T, 'f(x) = 2^(x + 1) − 3 için f(3) kaçtır?', 13, '16 − 3.', (5, 7, 11, 15))
T.m('f(x) = (1/4)ˣ için f(−2) kaçtır?', '16', ['1/16', '−8', '8', '1/8'], '4².')
T.m('Aşağıdaki fonksiyonlardan hangisi azalandır?', 'y = (2/3)ˣ', ['y = 3ˣ', 'y = (5/2)ˣ', 'y = 2^(x − 4)', 'y = 1,1ˣ'], 'Taban 0 ile 1 arasında.')
T.m('f(x) = (a − 2)ˣ fonksiyonunun artan üstel fonksiyon olması için a hangi aralıkta olmalıdır?', '(3, ∞)', ['(2, 3)', '(2, ∞)', '(1, ∞)', '(−∞, 3)'], 'a − 2 &gt; 1.')
gr1 = g([lambda x: 2.0 ** x - 1], b=13, n=[(0, 0), (1, 1), (2, 3)])
T.m('Grafiği verilen fonksiyonun kuralı hangisidir?', 'y = 2ˣ − 1', ['y = 2ˣ', 'y = 2^(x − 1)', 'y = 3ˣ − 1', 'y = 2ˣ + 1'], '(0, 0), (1, 1), (2, 3).', sekil=gr1)
T.m('Aynı fonksiyonun görüntü kümesi hangisidir?', '(−1, ∞)', ['(0, ∞)', '[−1, ∞)', 'ℝ', '(1, ∞)'], 'Asimptot y = −1.', sekil=gr1)
T.m('y = 5ˣ grafiği 2 birim sola ve 3 birim yukarı ötelenirse hangi kural elde edilir?', 'y = 5^(x + 2) + 3', ['y = 5^(x − 2) + 3', 'y = 5^(x + 3) + 2', 'y = 5^(x + 2) − 3', 'y = 5ˣ + 5'], 'r = −2, k = 3.')
S(T, 'Başlangıçta 200 olan bir kültür her saatte 3 katına çıkıyor. 3 saat sonra sayı kaç olur?', 5400, '200 · 27.', (1800, 2400, 4800, 16200))
S(T, '4000 TL, yıllık %20 bileşik artışla 2 yıl sonra kaç TL olur?', 5760, '4000 · 1,44.', (4800, 5600, 6000, 6400))
S(T, 'Yarılanma süresi 6 saat olan 96 mg ilacın 24 saat sonra kaç mg’ı kalır?', 6, '96/16.', (4, 12, 24, 48))
S(T, 'Değeri her yıl yarıya inen bir cihaz kaç yıl sonra ilk değerinin 1/32’sine iner?', 5, '2⁵ = 32.', (4, 6, 16, 32))
S(T, '2^(3x − 1) = 32 denkleminde x kaçtır?', 2, '3x − 1 = 5.', (1, 3, 4, 6))
S(T, '9^(x − 1) = 27 denkleminde x kaçtır?', F(5, 2), '2x − 2 = 3.', (F(3, 2), 2, 3, 4), yaz=lambda v: ond(v), adim=F(1, 2))
S(T, '(1/5)ˣ = 125 denkleminde x kaçtır?', -3, '5^(−x) = 5³.', (3, -2, F(1, 3), 25))
T.m('3^(2x) &lt; 81 eşitsizliğinin çözüm kümesi hangisidir?', '(−∞, 2)', ['(2, ∞)', '(−∞, 4)', '(−∞, 2]', '(0, 2)'], '2x &lt; 4.')
T.m('(1/3)^(x − 1) ≥ 9 eşitsizliğinin çözüm kümesi hangisidir?', '(−∞, −1]', ['[−1, ∞)', '(−∞, 3]', '[3, ∞)', '(−∞, 1]'], 'x − 1 ≤ −2.')
T.o(('f(x) = aˣ (a &gt; 0, a ≠ 1) için', 'Grafik (0, 1) noktasından geçer.', 'Görüntü kümesi ℝ’dir.', 'Birebirdir.'), {1, 3}, 'Görüntü (0, ∞).')
S(T, 'f(x) = aˣ ve f(2) = 16 ise f(3) kaçtır? (a &gt; 0)', 64, 'a = 4.', (24, 32, 48, 256))
S(T, '4ˣ − 3 · 2ˣ − 4 = 0 denkleminde x kaçtır?', 2, '2ˣ = 4 (−1 olamaz).', (-1, 1, 3, 4))
T.acik_uclu('f(x) = 2^(x − 1) − 4 fonksiyonu veriliyor.', [('Asimptotunu ve görüntü kümesini yaz.', 3), ('x ve y eksenlerini kestiği noktaları bul.', 4), ('f(x) &gt; 4 eşitsizliğini çöz.', 3)],
  'a) y = −4; (−4, ∞).<br>b) (3, 0) ve (0; −3,5).<br>c) 2^(x−1) &gt; 8 → x &gt; 4.')
T.acik_uclu('Bir göldeki yosun her hafta 2 katına çıkıyor. Başlangıçta 5 m² alan kaplıyor.', [('t hafta sonraki alanı veren kuralı yaz.', 3), ('6. haftada alan kaç m²’dir?', 3), ('Alan 1280 m²’ye kaçıncı haftada ulaşır?', 4)],
  'a) A(t) = 5 · 2ᵗ.<br>b) 320.<br>c) 2ᵗ = 256 → 8. hafta.')
K.bitir('Üstel fonksiyonun tanımı, grafiği ve dönüşümleri; büyüme, azalma ve yarı ömür modelleri; üstel denklem ve eşitsizlikler.', 'Üslü gösterim, fonksiyon kavramı, grafik dönüşümleri.', 'f(x) = aˣ (a &gt; 0, a ≠ 1)', 'ustel fonksiyonlar')
