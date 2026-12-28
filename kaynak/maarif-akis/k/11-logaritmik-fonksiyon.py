K = Konu(11, 'logaritmik-fonksiyon', 'Logaritmik Fonksiyonlar', ['Üstelin tersi', 'Grafik', 'Artan-azalan', 'Tanım kümesi', 'Dönüşümler', 'Ters fonksiyon', 'Logaritmik ölçek'], 411, 1109,
         testalt=['Değer', 'Tanım kümesi', 'Grafik', 'Dönüşüm', 'Ters fonksiyon', 'Sıralama ve problem'])
k = K.kutu
def lg(b): return lambda x: math.log(x, b) if x > 0.02 else None
def g(fs, x0=-2, x1=9, y0=-3, y1=4, b=17, n=()): return grf(fs, x0, x1, y0, y1, b, n, xi=4, yi=2)
k('Üstel Fonksiyonun Tersi', 'f(x) = aˣ fonksiyonunun tersi f⁻¹(x) = logₐ x. Tanım kümesi (0, ∞), görüntü kümesi ℝ.',
  g([(lambda x: 2.0 ** x, TURUNCU), lg(2), (lambda x: x, '#8890b5')], -4, 5, -4, 5, 17), 'Üstel fonksiyon birebir ve örtendir ((0, ∞)’a); tersi vardır ve grafikler y = x’e göre simetriktir.',
  ('f(x) = log₂ x için f(16)?', ['2⁴'], '4'),
  ('(3, 8), y = 2ˣ üzerindeyse log grafiğindeki nokta?', ['yer değiştir'], '(8, 3)'),
  [('log₅ x’in tanım kümesi?', '(0, ∞)'), ('Görüntü kümesi?', 'ℝ'), ('3ˣ’in tersi?', 'log₃ x')],
  ('Tanım kümesini ℝ almak', 'Negatif sayıların logaritması yoktur.', 'ℝ', '(0, ∞)'))
k('Grafik Özellikleri', 'Grafik (1, 0) ve (a, 1) noktalarından geçer; x = 0 düşey asimptottur.',
  g([lg(2), (lg(3), TURUNCU)], n=[(1, 0)]), 'logₐ 1 = 0 ve logₐ a = 1’dir.',
  ('log₇ x grafiği x eksenini nerede keser?', ['logₐ 1 = 0'], '(1, 0)'),
  ('y eksenini keser mi?', ['x = 0 tanımsız'], 'Kesmez'),
  [('(9, 2) log₃ x üzerinde mi?', 'Evet'), ('0 < x < 1 iken log₂ x?', 'Negatif'), ('x > 1 iken log₂ x?', 'Pozitif')],
  ('Grafiğin orijinden geçtiğini sanmak', 'x = 0’da tanımsızdır.', '(0, 0)', '(1, 0)'))
k('Artan ve Azalan', 'a > 1 ise artan, 0 < a < 1 ise azalan. Buna göre eşitsizlik yönü korunur ya da değişir.',
  g([lg(2), (lg(.5), TURUNCU)]), 'Tersini aldığımız üstel fonksiyonla aynı yönlülüktedir.',
  ('log₂ 5 ile log₂ 7 hangisi büyük?', ['taban > 1'], 'log₂ 7'),
  ('log<sub>0,5</sub> 5 ile log<sub>0,5</sub> 7?', ['taban < 1'], 'log<sub>0,5</sub> 5 büyük'),
  [('log₃ 10 ile 2?', 'Büyük'), ('log₂ 3 ile log₃ 2?', 'log₂ 3 > log₃ 2'), ('logₐ x birebir mi?', 'Evet')],
  ('Tabanı 1’den küçükte sırayı koruma', 'Yön değişir.', 'log<sub>0,5</sub> 7 > log<sub>0,5</sub> 5', 'tersi'))
k('Tanım Kümesi', 'logₐ (g(x)) için g(x) > 0 çözülür.',
  tab(['fonksiyon', 'koşul', 'küme'], ['log(x + 3)', 'x + 3 > 0', '(−3, ∞)'], ['ln(4 − 2x)', 'x < 2', '(−∞, 2)'], ['log(x² − 4)', 'x² > 4', 'x < −2 ya da x > 2']),
  'Logaritmanın içi pozitif olmalıdır.',
  ('log₂ (x − 5) tanım kümesi?', ['x − 5 > 0'], '(5, ∞)'),
  ('log (x² − 9) tanım kümesi?', ['x² > 9'], '(−∞, −3) ∪ (3, ∞)'),
  [('ln(−x)?', 'x < 0'), ('log(x² + 1)?', 'ℝ'), ('log(2x)?', 'x > 0')],
  ('İçi ≥ 0 yazmak', '0 alınmaz.', '[5, ∞)', '(5, ∞)'))
k('Dönüşümler', 'y = logₐ (x − r) + k: r sağa, k yukarı; asimptot x = r. y = −logₐ x yansımadır.',
  g([lg(2), (lambda x: math.log(x - 2, 2) + 1 if x > 2.02 else None, TURUNCU)]), 'Öteleme asimptotu da taşır.',
  ('y = log₃ (x + 4) asimptotu?', ['x + 4 = 0'], 'x = −4'),
  ('y = log₂ (x − 1) + 5, x = 9’da?', ['log₂ 8 + 5'], '8'),
  [('log₂ x − 3 asimptotu?', 'x = 0'), ('log (x − 6) x-kesişimi?', 'x = 7'), ('y = log(−x) hangi yansıma?', 'y eksenine göre')],
  ('x + 4 için asimptot x = 4', 'İfadeyi sıfır yapan değer alınır.', 'x = 4', 'x = −4'))
k('Ters Fonksiyon Bulma', 'y = logₐ (x − r) + k ⇒ x = a^(y − k) + r.',
  formul('y = log₂ (x − 1) + 3', 'f⁻¹(x) = 2^(x − 3) + 1'), 'Adımlar ters sırada geri alınır.',
  ('f(x) = log₅ x + 2 tersi?', ['y − 2 = log₅ x'], '5^(x − 2)'),
  ('f(x) = 3^(x + 1) tersi?', ['x + 1 = log₃ y'], 'log₃ x − 1'),
  [('ln x’in tersi?', 'eˣ'), ('10ˣ’in tersi?', 'log x'), ('log₂ x + 1 tersi?', '2^(x − 1)')],
  ('Yalnız tabanı değiştirmek', 'Sabitleri de geri al.', '5ˣ + 2', '5^(x − 2)'))
k('Logaritmik Ölçek', 'Çok büyük aralıklar logaritmayla sıkıştırılır: ses (desibel), pH, büyüklük ölçekleri.',
  formul('L = 10 · log (I / I₀)', 'I 10 katına çıkınca L, 10 dB artar'), 'Toplama ölçeğinde her adım çarpım ölçeğinde katlanmaya karşılık gelir.',
  ('I/I₀ = 10⁶ ise L?', ['10 · 6'], '60 dB'),
  ('pH = −log [H⁺], [H⁺] = 10⁻³ ise pH?', ['−(−3)'], '3'),
  [('10 kat şiddet kaç dB?', '10'), ('100 kat?', '20'), ('pH 3, pH 5’ten kaç kat daha asidik?', '100')],
  ('Desibeli doğrusal saymak', '20 dB, 10 dB’nin 10 katı şiddettir.', '2 kat', '10 kat'))

T = K.T
S(T, 'f(x) = log₃ x için f(81) + f(1) kaçtır?', 4, '4 + 0.', (3, 5, 27, 82))
S(T, 'f(x) = log₂ (x + 3) − 1 için f(13) kaçtır?', 3, 'log₂ 16 − 1.', (4, 5, 7, 15))
T.m('f(x) = log (6 − 3x) fonksiyonunun tanım kümesi hangisidir?', '(−∞, 2)', ['(2, ∞)', '(−∞, 2]', '(−∞, 6)', '(0, 2)'], '6 − 3x &gt; 0.')
T.m('f(x) = log₂ (x² − 16) fonksiyonunun tanım kümesi hangisidir?', '(−∞, −4) ∪ (4, ∞)', ['(−4, 4)', '(4, ∞)', '(16, ∞)', '(−∞, −4] ∪ [4, ∞)'], 'x² &gt; 16.')
lgr = g([lg(2)], b=15, n=[(1, 0), (2, 1), (4, 2), (8, 3)])
T.m('Grafiği verilen fonksiyon hangisidir?', 'y = log₂ x', ['y = 2ˣ', 'y = log₃ x', 'y = log₂ (x − 1)', 'y = log<sub>1/2</sub> x'], '(2, 1), (4, 2), (8, 3).', sekil=lgr)
T.m('Aynı grafiğin düşey asimptotu hangisidir?', 'x = 0', ['x = 1', 'y = 0', 'x = −1', 'y = 1'], 'y ekseni.', sekil=lgr)
T.m('y = log₃ x grafiği 4 birim sağa ve 2 birim aşağı ötelenirse hangi kural elde edilir?', 'y = log₃ (x − 4) − 2', ['y = log₃ (x + 4) − 2', 'y = log₃ (x − 2) − 4', 'y = log₃ (x − 4) + 2', 'y = log₃ x − 8'], 'r = 4, k = −2.')
T.m('f(x) = log₅ (x − 2) fonksiyonunun tersi hangisidir?', 'f⁻¹(x) = 5ˣ + 2', ['f⁻¹(x) = 5ˣ − 2', 'f⁻¹(x) = 5^(x + 2)', 'f⁻¹(x) = 5^(x − 2)', 'f⁻¹(x) = x⁵ + 2'], 'x − 2 = 5ʸ.')
T.m('f(x) = 2^(x + 3) fonksiyonunun tersi hangisidir?', 'log₂ x − 3', ['log₂ (x − 3)', 'log₂ x + 3', 'log₂ (x + 3)', 'log₃ x − 2'], 'x + 3 = log₂ y.')
S(T, 'f(x) = log₂ x + 4 ise f⁻¹(7) kaçtır?', 8, 'log₂ x = 3.', (6, 9, 11, 16))
T.m('a = log₂ 7, b = log₃ 7 ve c = log₅ 7 sayılarının doğru sıralaması hangisidir?', 'c &lt; b &lt; a', ['a &lt; b &lt; c', 'b &lt; a &lt; c', 'a &lt; c &lt; b', 'c &lt; a &lt; b'], 'Taban büyüdükçe küçülür (x &gt; 1).')
T.m('x = log₃ 20 sayısı hangi aralıktadır?', '(2, 3)', ['(1, 2)', '(3, 4)', '(6, 7)', '(0, 1)'], '9 &lt; 20 &lt; 27.')
T.m('Aşağıdakilerden hangisi azalan bir fonksiyondur?', 'y = log<sub>1/3</sub> x', ['y = log₃ x', 'y = ln x', 'y = log x', 'y = log₂ (x − 1)'], 'Taban 1’den küçük.')
T.m('log<sub>0,5</sub> (x) &gt; log<sub>0,5</sub> (4) eşitsizliğinin çözüm kümesi hangisidir?', '(0, 4)', ['(4, ∞)', '(−∞, 4)', '(0, 2)', '[0, 4)'], 'Yön değişir, x &gt; 0.')
S(T, 'Ses düzeyi L = 10·log(I/I₀). I = 10⁸·I₀ ise L kaç desibeldir?', 80, '10 · 8.', (8, 18, 70, 800))
S(T, 'Ses şiddeti 1000 katına çıkarsa desibel düzeyi kaç artar?', 30, '10·3.', (3, 13, 100, 1000))
S(T, 'f(x) = log (x − 3) grafiğinin x eksenini kestiği noktanın apsisi kaçtır?', 4, 'x − 3 = 1.', (1, 3, 10, 13))
T.o(('f(x) = logₐ x (a &gt; 0, a ≠ 1) için', 'Grafik (1, 0)’dan geçer.', 'Görüntü kümesi (0, ∞)’dur.', 'y = aˣ ile y = x’e göre simetriktir.'), {1, 3}, 'Görüntü ℝ.')
S(T, 'f(x) = logₐ x ve f(9) = 2 ise f(27) kaçtır?', 3, 'a = 3.', (2, 4, 6, 18))
S(T, 'f(x) = 3ˣ ise f⁻¹(1/9) kaçtır?', -2, 'log₃ (1/9).', (-3, -1, 2, 9))
T.acik_uclu('f(x) = log₂ (x + 2) − 3 fonksiyonu veriliyor.', [('Tanım kümesini ve asimptotunu yaz.', 3), ('Eksenleri kestiği noktaları bul.', 4), ('Ters fonksiyonunu yaz.', 3)],
  'a) (−2, ∞); x = −2.<br>b) (6, 0) ve (0, −2).<br>c) f⁻¹(x) = 2^(x + 3) − 2.')
T.acik_uclu('Bir çözeltide pH = −log [H⁺] formülü kullanılıyor.', [('[H⁺] = 10⁻⁴ için pH kaçtır?', 3), ('pH = 6 olan çözeltide [H⁺] nedir?', 3), ('İlki ikincisinden kaç kat daha yoğun [H⁺] içerir?', 4)],
  'a) 4.<br>b) 10⁻⁶.<br>c) 100 kat.')
K.bitir('Logaritmik fonksiyon üstel fonksiyonun tersidir. Grafiği, artan-azalanlığı, tanım kümesi, dönüşümleri, tersi ve logaritmik ölçek örnekleri.', 'Logaritma, üstel fonksiyon, ters fonksiyon.', 'f(x) = logₐ x', 'logaritmik fonksiyon ozeti')
