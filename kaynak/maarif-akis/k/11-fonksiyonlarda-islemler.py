K = Konu(11, 'fonksiyonlarda-islemler', 'Fonksiyonlarda Dört İşlem', ['Toplama-çıkarma', 'Çarpma', 'Bölme', 'Tanım kümesi', 'Tablodan işlem', 'Grafikten işlem', 'Modelleme'], 441, 1112,
         testalt=['Değer', 'Toplam-fark', 'Çarpım-bölüm', 'Tanım kümesi', 'Tablo-grafik', 'Problemler'])
k = K.kutu
def g(fs, x0=-3, x1=5, y0=-3, y1=7, b=15, n=()): return grf(fs, x0, x1, y0, y1, b, n, xi=2, yi=4)
k('Toplama ve Çıkarma', '(f ± g)(x) = f(x) ± g(x). Ortak tanım kümesinde yapılır.',
  formul('f = x² , g = 3x − 1', '(f + g)(x) = x² + 3x − 1'), 'Aynı girdinin iki çıktısı toplanır.',
  ('f = 2x + 5, g = x − 3 için f + g?', ['terimleri topla'], '3x + 2'),
  ('Aynı fonksiyonlarla f − g?', ['2x + 5 − x + 3'], 'x + 8'),
  [('f(2) = 7, g(2) = 3: (f − g)(2)?', '4'), ('(2f)(x), f = x + 1?', '2x + 2'), ('(f + g)(0), f = x², g = 5?', '5')],
  ('Çıkarmada işareti dağıtmamak', 'Parantezin tamamı çıkarılır.', '2x + 5 − x − 3', 'x + 8'))
k('Çarpma', '(f · g)(x) = f(x) · g(x).',
  formul('f = x + 2, g = x − 2', '(f · g)(x) = x² − 4'), 'Her girdide çıktılar çarpılır; bileşke ile karıştırılmamalıdır.',
  ('f = x, g = x + 6 için (f·g)(2)?', ['2 · 8'], '16'),
  ('f = x + 3 için f²(x)?', ['(x + 3)²'], 'x² + 6x + 9'),
  [('(f·g)(1), f(1) = 4, g(1) = −2?', '−8'), ('Sıfırları (f·g) için?', 'f veya g sıfır'), ('f · g = g · f mi?', 'Evet')],
  ('f·g yerine f(g(x)) hesaplamak', 'Çarpım değeri çarpar.', 'f(g(x))', 'f(x)·g(x)'))
k('Bölme', '(f / g)(x) = f(x) / g(x), g(x) ≠ 0.',
  formul('(x² − 9) / (x − 3)', 'x + 3,  x ≠ 3'), 'Sadeleştirme koşulu ortadan kaldırmaz.',
  ('f = x + 4, g = x − 1 için (f/g)(3)?', ['7/2'], '7/2'),
  ('g(x) = x² − 4 ise f/g’de hangi x alınmaz?', ['x² = 4'], '±2'),
  [('(f/g)(2), f(2) = 12, g(2) = 4?', '3'), ('g(5) = 0 ise (f/g)(5)?', 'Tanımsız'), ('f/f, f(x) ≠ 0?', '1')],
  ('Sadeleştirince koşulu unutmak', 'x = 3 yine alınmaz.', 'ℝ', 'ℝ − {3}'))
k('Tanım Kümesi', 'f ∓ g ve f·g için tanım kümelerinin kesişimi; f/g için ayrıca g(x) = 0 çıkarılır.',
  tab(['fonksiyon', 'tanım'], ['√(x − 1)', 'x ≥ 1'], ['√(5 − x)', 'x ≤ 5'], ['toplam', '[1, 5]']), 'İki fonksiyonun da değeri bulunabilmelidir.',
  ('f = √x, g = 1/(x − 4) için f + g?', ['x ≥ 0 ve x ≠ 4'], '[0, ∞) − {4}'),
  ('f = log x, g = x − 2 için f/g?', ['x > 0, x ≠ 2'], '(0, ∞) − {2}'),
  [('f = 1/x, g = 1/(x − 1): ortak?', 'ℝ − {0, 1}'), ('f = √x, g = √(−x): toplam?', 'yalnız 0'), ('Kesişim boşsa toplam?', 'Tanımsız')],
  ('Birleşim almak', 'İkisi de tanımlı olmalı.', '∪', '∩'))
k('Tablodan İşlem', 'Aynı x sütunundaki iki değer alınır.',
  tab(['x', '1', '2', '3', '4'], ['f(x)', '4', '6', '0', '9'], ['g(x)', '2', '−3', '5', '3']), 'Girdiler aynı kalır, yalnız çıktılar işleme girer.',
  ('(f + g)(2)?', ['6 + (−3)'], '3'),
  ('(f/g)(4)?', ['9/3'], '3'),
  [('(f·g)(3)?', '0'), ('(f − g)(1)?', '2'), ('(g/f)(3) var mı?', 'Yok')],
  ('Farklı sütunları işleme sokmak', 'Aynı x kullanılır.', 'f(1) + g(2)', 'f(2) + g(2)'))
k('Grafikten İşlem', '(f + g) grafiğinin noktası, aynı x’te iki yüksekliğin toplamıdır.',
  g([lambda x: x, (lambda x: 2, TURUNCU), (lambda x: x + 2, '#2e7d32')]), 'Sabit bir g eklemek f’yi dikey öteler.',
  ('f = x, g = 2 için (f + g)(1)?', ['1 + 2'], '3'),
  ('f(x) = g(x) olan yerde (f − g)(x)?', ['farkları sıfır'], '0'),
  [('(f + g) grafiği g sabitken?', 'Ötelenir'), ('f > 0 ve g < 0 ise f·g?', 'Negatif'), ('(f − f)(x)?', '0')],
  ('Grafikte x’leri toplamak', 'y değerleri toplanır.', 'x toplamı', 'y toplamı'))
k('Modelleme', 'Gelir, maliyet, kâr: K(x) = G(x) − M(x); birim maliyet: M(x)/x.',
  formul('G = 50x, M = 30x + 400', 'K = 20x − 400'), 'Günlük hayattaki nicelikler fonksiyon olarak birleştirilir.',
  ('Yukarıdaki modelde x = 100 için kâr?', ['20 · 100 − 400'], '1600'),
  ('Kâr kaç adetten sonra pozitiftir?', ['20x > 400'], 'x > 20'),
  [('M(x)/x, x = 100?', '34'), ('K(20)?', '0'), ('G(0)?', '0')],
  ('Geliri kâr saymak', 'Maliyet çıkarılır.', 'K = G', 'K = G − M'))

T = K.T
S(T, 'f(x) = 2x + 1 ve g(x) = x² için (f + g)(3) kaçtır?', 16, '7 + 9.', (13, 15, 49, 63))
S(T, 'Aynı fonksiyonlarla (g − f)(5) kaçtır?', 14, '25 − 11.', (11, 16, 25, 36))
S(T, 'f(x) = x + 3 ve g(x) = 2x − 1 için (f · g)(2) kaçtır?', 15, '5 · 3.', (8, 9, 13, 21))
T.m('f(x) = x − 5 ve g(x) = x + 5 için (f · g)(x) hangisidir?', 'x² − 25', ['x² + 25', '2x', 'x² − 10x + 25', 'x'], 'İki kare farkı.')
T.m('f(x) = 4x − 3 ve g(x) = x + 2 için (2f − g)(x) hangisidir?', '7x − 8', ['7x − 4', '3x − 5', '9x − 4', '7x + 8'], '8x − 6 − x − 2.')
S(T, 'f(x) = x² − 1 ve g(x) = x − 1 için (f / g)(7) kaçtır?', 8, 'x + 1.', (6, 7, 9, 48))
T.m('f(x) = x² − 4x ve g(x) = x için (f/g)(x) fonksiyonunun en geniş tanım kümesi hangisidir?', 'ℝ − {0}', ['ℝ', 'ℝ − {4}', 'ℝ − {0, 4}', '(0, ∞)'], 'g(x) ≠ 0.')
T.m('f(x) = √(x + 2) ve g(x) = √(6 − x) için (f + g)(x) fonksiyonunun tanım kümesi hangisidir?', '[−2, 6]', ['[2, 6]', '(−2, 6)', '[−6, 2]', 'ℝ'], 'Kesişim.')
T.m('f(x) = √x ve g(x) = x − 9 için (f/g)(x) fonksiyonunun tanım kümesi hangisidir?', '[0, ∞) − {9}', ['(9, ∞)', '[0, ∞)', 'ℝ − {9}', '[9, ∞)'], 'x ≥ 0, x ≠ 9.')
tt = tab(['x', '1', '2', '3', '4'], ['f(x)', '5', '−2', '8', '6'], ['g(x)', '1', '4', '−4', '0'])
S(T, 'Tabloya göre (f · g)(2) kaçtır?', -8, '−2 · 4.', (-6, 2, 6, 8), tt)
S(T, 'Aynı tabloya göre (f / g)(3) kaçtır?', -2, '8 / (−4).', (-4, 2, 4, 12), tt)
T.m('Aynı tabloya göre aşağıdakilerden hangisi <b>tanımsızdır</b>?', '(f / g)(4)', ['(g / f)(4)', '(f · g)(4)', '(f + g)(4)', '(f − g)(4)'], 'g(4) = 0.', sekil=tt)
gr1 = g([lambda x: x + 1, (lambda x: -x + 3, TURUNCU)])
S(T, 'Grafikte f(x) = x + 1 (mavi) ve g(x) = 3 − x (turuncu) verilmiştir. (f + g)(2) kaçtır?', 4, 'Toplam sabit: 4.', (2, 3, 5, 6), gr1)
S(T, 'Aynı fonksiyonlarda (f · g)(x) en büyük hangi x’te olur?', 1, '−(x − 1)² + 4.', (0, 2, 3, 4), gr1)
S(T, 'f(x) = 3x ve g(x) = x + 4 için (f − g)(a) = 10 ise a kaçtır?', 7, '2a − 4 = 10.', (3, 5, 6, 14))
T.m('(f + g)(x) = 5x + 1 ve f(x) = 2x − 3 ise g(x) hangisidir?', '3x + 4', ['3x − 2', '7x − 2', '3x + 2', '7x + 4'], 'Çıkar.')
S(T, 'G(x) = 80x ve M(x) = 50x + 900 ise kâr sıfır olan x kaçtır?', 30, '30x = 900.', (18, 11, 45, 90))
S(T, 'M(x) = 20x + 600 için x = 100 iken birim maliyet M(x)/x kaç TL’dir?', 26, '2600/100.', (20, 27, 32, 620))
T.o(('f ve g fonksiyonları için', '(f + g)(x) = (g + f)(x)’tir.', '(f/g) her gerçek sayıda tanımlıdır.', '(f · g)(a) = 0 ise f(a) = 0 ya da g(a) = 0’dır.'), {1, 3}, 'g(x) = 0 olan yerde tanımsız.')
S(T, 'f(x) = x² + x ve g(x) = x için (f/g)(x) + g(x) ifadesinin x = 4’teki değeri kaçtır?', 9, '(4 + 1) + 4.', (8, 20, 24, 25))
T.acik_uclu('f(x) = x² − 9 ve g(x) = x − 3 veriliyor.', [('(f + g)(x) kuralını yazıp (f + g)(2) değerini bul.', 3), ('(f / g)(x) kuralını ve tanım kümesini yaz.', 4), ('(f · g)(x) = 0 denklemini çöz.', 3)],
  'a) x² + x − 12; −6.<br>b) x + 3; ℝ − {3}.<br>c) −3 ve 3.')
T.acik_uclu('Bir atölyede x adet üretimin maliyeti M(x) = 40x + 1200, geliri G(x) = 100x TL’dir.', [('Kâr fonksiyonunu yaz.', 3), ('Zarar edilmemesi için en az kaç adet satılmalıdır?', 3), ('50 adette kâr ve birim maliyet nedir?', 4)],
  'a) K(x) = 60x − 1200.<br>b) 20.<br>c) 1800 TL; 64 TL.')
K.bitir('İki fonksiyon toplanabilir, çıkarılabilir, çarpılabilir ve bölünebilir. Tanım kümesine dikkat ederek tablo, grafik ve kâr modelleriyle anlatıyorum.', 'Fonksiyon kavramı, tanım kümesi, cebirsel ifadeler.', '(f + g)(x) = f(x) + g(x)', 'fonksiyonlarda islemler')
