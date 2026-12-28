K = Konu(11, 'bileske-fonksiyon', 'Bileşke Fonksiyon', ['Art arda uygulama', 'Sıra önemli', 'Kural bulma', 'Tanım kümesi', 'Tersle bileşke', 'Tablo ve grafik', 'Ayrıştırma'], 431, 1111,
         testalt=['Değer', 'Kural', 'Sıra', 'Bilinmeyen fonksiyon', 'Tablo-grafik', 'Problemler'])
k = K.kutu
def zin(a='x', f='g', m='g(x)', g_='f', son='f(g(x))'):
    s = Sek(300, 46)
    s.kutu_(4, 8, 44, 30, a); s.ok_((50, 23), (78, 23)); s.kutu_(80, 8, 40, 30, f, rx=15); s.ok_((122, 23), (146, 23)); s.kutu_(148, 8, 46, 30, m); s.ok_((196, 23), (214, 23)); s.kutu_(216, 8, 30, 30, g_, rx=15); s.ok_((248, 23), (262, 23)); s.kutu_(264, 8, 34, 30, 'y'); return s.svg()
k('Art Arda Uygulama', '(f ∘ g)(x) = f(g(x)): önce g, sonra f uygulanır.',
  zin(), 'g’nin çıktısı f’nin girdisi olur.',
  ('f(x) = 2x, g(x) = x + 3 için (f ∘ g)(1)?', ['g(1) = 4; f(4)'], '8'),
  ('Aynı fonksiyonlarla (g ∘ f)(1)?', ['f(1) = 2; g(2)'], '5'),
  [('f = x − 1, g = x²: f(g(3))?', '8'), ('(f ∘ g)’de önce hangisi?', 'g'), ('f(g(0)), f = x + 1, g = 5x?', '1')],
  ('Soldakini önce uygulamak', 'İçteki önce hesaplanır.', 'önce f', 'önce g'))
k('Sıra Önemlidir', 'Genel olarak f ∘ g ≠ g ∘ f.',
  tab(['', 'f = x + 2, g = x²'], ['(f ∘ g)(x)', 'x² + 2'], ['(g ∘ f)(x)', '(x + 2)²']), 'İşlemlerin sırası değişince sonuç değişir.',
  ('Önce %10 zam sonra 10 TL indirim, 100 TL?', ['110 − 10'], '100 TL'),
  ('Önce 10 TL indirim sonra %10 zam, 100 TL?', ['90 · 1,1'], '99 TL'),
  [('f = 2x, g = x + 1: f(g(x))?', '2x + 2'), ('g(f(x))?', '2x + 1'), ('Her zaman eşit mi?', 'Hayır')],
  ('f ∘ g = f · g sanmak', 'Bileşke çarpma değildir.', 'f(x)·g(x)', 'f(g(x))'))
k('Kuralı Bulma', 'f(g(x)) için f’nin kuralında x gördüğün yere g(x) yaz.',
  formul('f(x) = x² − 1, g(x) = 2x + 1', '(f ∘ g)(x) = 4x² + 4x'), 'f, ne gelirse aynı işlemleri uygular.',
  ('f = 3x − 2, g = x + 4 için (f ∘ g)(x)?', ['3(x + 4) − 2'], '3x + 10'),
  ('f(x + 1) = 2x + 5 ise f(x)?', ['x yerine x − 1'], '2x + 3'),
  [('f = x², g = x − 3: (g ∘ f)(x)?', 'x² − 3'), ('(f ∘ f)(x), f = x + 4?', 'x + 8'), ('(f ∘ f)(x), f = 3x?', '9x')],
  ('Parantez unutmak', 'g(x) tümüyle yerine yazılır.', '3x + 4 − 2', '3(x + 4) − 2'))
k('Bileşkenin Tanım Kümesi', 'x, g’nin tanım kümesinde ve g(x), f’nin tanım kümesinde olmalı.',
  formul('f(x) = √x, g(x) = x − 5', '(f ∘ g)(x) = √(x − 5), x ≥ 5'), 'İki adım da yapılabilir olmalıdır.',
  ('f = 1/x, g = x − 2 için (f ∘ g) tanımsız olduğu x?', ['x − 2 = 0'], '2'),
  ('f = log x, g = 4 − x için tanım kümesi?', ['4 − x > 0'], '(−∞, 4)'),
  [('f = √x, g = x²: tanım?', 'ℝ'), ('g = √x, f = x²: tanım?', 'x ≥ 0'), ('f(g(x)), g(2) tanımsız ise?', 'x = 2 alınmaz')],
  ('Yalnız son kurala bakmak', 'İçteki fonksiyonun koşulu da geçerlidir.', '(√x)² için ℝ', 'x ≥ 0'))
k('Ters ile Bileşke', 'f⁻¹(f(x)) = x ve f(f⁻¹(y)) = y.',
  zin('x', 'f', 'f(x)', 'f⁻¹', 'x'), 'Ters fonksiyon yapılan işlemi geri alır.',
  ('log₂ (2⁷)?', ['geri alma'], '7'),
  ('f = 2x + 1 için f(f⁻¹(9))?', ['özdeşlik'], '9'),
  [('10^(log 6)?', '6'), ('√(x²), x ≥ 0?', 'x'), ('(f ∘ I)(x), I(x) = x?', 'f(x)')],
  ('f(f(x)) = x sanmak', 'Ters ile bileşke özdeşliktir; kendisiyle değil.', 'f ∘ f', 'f⁻¹ ∘ f'))
k('Tablo ve Grafikten', 'İçten dışa: önce g’nin değeri okunur, sonra f’de o girdi bulunur.',
  tab(['x', '1', '2', '3', '4'], ['f(x)', '3', '4', '2', '1'], ['g(x)', '2', '3', '4', '1']), 'Her okuma bir adımdır.',
  ('(f ∘ g)(1) kaçtır?', ['g(1) = 2, f(2)'], '4'),
  ('(g ∘ f)(1) kaçtır?', ['f(1) = 3, g(3)'], '4'),
  [('(f ∘ g)(4)?', '3'), ('(g ∘ g)(2)?', '4'), ('(f ∘ f)(4)?', '3')],
  ('Satırları karıştırmak', 'İçteki fonksiyonun satırından başla.', 'f satırı', 'g satırı'))
k('Ayrıştırma ve Problemler', 'Karmaşık bir kural iki basit fonksiyonun bileşkesi olarak yazılabilir.',
  formul('h(x) = (3x − 1)⁵', 'h = f ∘ g, g = 3x − 1, f = x⁵'), 'Önce yapılan işlem içteki fonksiyondur.',
  ('h(x) = √(x² + 4) için g ve f?', ['içteki x² + 4'], 'g = x² + 4, f = √x'),
  ('r(t) = 2t, A(r) = πr²: A(r(t))?', ['π(2t)²'], '4πt²'),
  [('h = 2^(x + 1) için g?', 'x + 1'), ('h = log(x − 3) için g?', 'x − 3'), ('Ayrıştırma tek mi?', 'Hayır')],
  ('İç ve dışı ters yazmak', 'Sıra önemlidir.', 'g = √x', 'g = x² + 4'))

T = K.T
S(T, 'f(x) = 3x − 1 ve g(x) = x² için (f ∘ g)(4) kaçtır?', 47, '3·16 − 1.', (35, 121, 45, 63))
S(T, 'Aynı fonksiyonlarla (g ∘ f)(4) kaçtır?', 121, '11².', (47, 100, 144, 169))
S(T, 'f(x) = 2x + 3 ise (f ∘ f)(1) kaçtır?', 13, 'f(5).', (5, 7, 11, 25))
T.m('f(x) = 2x − 5 ve g(x) = x + 4 için (f ∘ g)(x) hangisidir?', '2x + 3', ['2x − 1', '2x + 8', '3x − 1', '2x² + 3x − 20'], '2(x + 4) − 5.')
T.m('f(x) = x² ve g(x) = x − 2 için (g ∘ f)(x) hangisidir?', 'x² − 2', ['(x − 2)²', 'x² + 4', 'x³ − 2x²', 'x² − 4'], 'f sonra g.')
S(T, 'f(x + 2) = 4x + 1 ise f(5) kaçtır?', 13, 'x = 3.', (9, 17, 21, 29))
T.m('(f ∘ g)(x) = 6x + 7 ve f(x) = 2x + 1 ise g(x) hangisidir?', '3x + 3', ['3x + 4', '3x + 7/2', '4x + 6', '12x + 15'], '2g + 1 = 6x + 7.')
T.m('(f ∘ g)(x) = 3x + 5 ve g(x) = x + 1 ise f(x) hangisidir?', '3x + 2', ['3x + 8', '3x + 4', '3x + 5', '3x − 2'], 'x yerine x − 1.')
tt = tab(['x', '1', '2', '3', '4', '5'], ['f(x)', '4', '5', '1', '2', '3'], ['g(x)', '3', '1', '5', '2', '4'])
S(T, 'Tabloya göre (f ∘ g)(3) kaçtır?', 3, 'g(3) = 5, f(5).', (1, 2, 4, 5), tt)
S(T, 'Aynı tabloya göre (g ∘ f)(2) kaçtır?', 4, 'f(2) = 5, g(5).', (1, 2, 3, 5), tt)
S(T, 'Aynı tabloda (f ∘ g)(a) = 5 ise a kaçtır?', 4, 'g(a) = 2.', (1, 2, 3, 5), tt)
T.m('f(x) = √x ve g(x) = 2x − 6 için (f ∘ g)(x) fonksiyonunun tanım kümesi hangisidir?', '[3, ∞)', ['[0, ∞)', '(3, ∞)', '[6, ∞)', '(−∞, 3]'], '2x − 6 ≥ 0.')
T.m('f(x) = 1/(x − 4) ve g(x) = x² için (f ∘ g)(x) fonksiyonu hangi x değerlerinde tanımsızdır?', '−2 ve 2', ['Yalnız 2', 'Yalnız 4', '−4 ve 4', 'Yalnız 0'], 'x² = 4.')
S(T, 'f(x) = 5x − 7 için (f⁻¹ ∘ f)(23) kaçtır?', 23, 'Özdeşlik.', (6, 16, 108, 115))
S(T, 'f(x) = 2x + 1 ve g(x) = x − 3 için (f ∘ g)(a) = 9 ise a kaçtır?', 7, '2a − 5 = 9.', (2, 5, 8, 16))
T.m('h(x) = (x³ + 1)² fonksiyonu f ∘ g olarak yazılıyor ve f(x) = x² ise g(x) hangisidir?', 'x³ + 1', ['x³', 'x + 1', 'x⁶ + 1', '(x + 1)³'], 'İçteki ifade.')
T.m('Yarıçapı r(t) = 3t olan dairenin alanını zamana bağlı veren fonksiyon hangisidir?', '9πt²', ['3πt²', '6πt', '9πt', '3πt'], 'π(3t)².')
S(T, 'Bir mağaza önce %20 indirim yapıyor, sonra 30 TL daha düşüyor. 250 TL’lik ürün kaç TL olur?', 170, '200 − 30.', (176, 200, 195, 220))
T.o(('f ve g fonksiyonları için', '(f ∘ g)(x) = f(g(x))’tir.', 'Her zaman f ∘ g = g ∘ f olur.', 'f⁻¹ ∘ f özdeşlik fonksiyonudur (uygun kümede).'), {1, 3}, 'Sıra önemlidir.')
S(T, 'f(x) = x − 1 ve g(x) = 2x için (g ∘ f ∘ g)(3) kaçtır?', 10, 'g=6, f=5, g=10.', (8, 11, 12, 22))
T.acik_uclu('f(x) = x² + 1 ve g(x) = 2x − 3 veriliyor.', [('(f ∘ g)(x) ve (g ∘ f)(x) kurallarını yaz.', 4), ('(f ∘ g)(2) ve (g ∘ f)(2) değerlerini bul.', 3), ('İki bileşkenin eşit olmadığını açıkla.', 3)],
  'a) 4x² − 12x + 10 ve 2x² − 1.<br>b) 2 ve 7.<br>c) x = 2’de değerleri farklıdır; sıra önemlidir.')
T.acik_uclu('Bir kur uygulaması: önce d(x) = x / 40 ile TL dolara, sonra e(y) = 0,9y ile euroya çevriliyor.', [('(e ∘ d)(x) kuralını yaz.', 4), ('800 TL kaç euro eder?', 3), ('45 euro kaç TL’dir?', 3)],
  'a) 0,9x/40 = 0,0225x.<br>b) 18.<br>c) 2000.')
K.bitir('Bileşke, bir fonksiyonun çıktısını diğerine girdi yapmaktır. Sıranın önemi, kural bulma, tanım kümesi, ters ile bileşke ve ayrıştırma.', 'Fonksiyon kavramı, ters fonksiyon.', '(f ∘ g)(x) = f(g(x))', 'bileske fonksiyon')
