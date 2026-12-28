K = Konu(10, 'karekok-rasyonel-fonksiyon', 'Karekök ve Rasyonel Fonksiyonlar', ['√x fonksiyonu', 'Tanım kümesi', 'Karekök ötelemesi', '1/x fonksiyonu', 'Asimptotlar', 'Rasyonel ötelemeler', 'Modelleme'], 241, 1010,
         testalt=['Tanım kümesi', 'Değer bulma', 'Görüntü kümesi', 'Grafik', 'Asimptot', 'Denklem ve problem'])
k = K.kutu
def rk(x): return math.sqrt(x) if x >= 0 else None
def ters(x): return 1 / x if abs(x) > .15 else None
k('Karekök Fonksiyonu', 'f(x) = √x: tanım ve görüntü kümesi [0, ∞); artandır.',
  yanyana_(grf([rk], -1, 9, -1, 4, 17, [(0, 0), (1, 1), (4, 2), (9, 3)], xi=4, yi=2), tab(['x', '0', '1', '4', '9'], ['√x', '0', '1', '2', '3'])),
  'Negatif sayının gerçek karekökü yoktur; √ işareti negatif olmayan kökü verir.',
  ('f(x) = √x için f(49)?', ['7 · 7'], '7'),
  ('√x = 5 ise x?', ['iki tarafın karesi'], '25'),
  [('√0?', '0'), ('√x = −2 çözümü var mı?', 'Yok'), ('√16 + √9?', '7')],
  ('√25 = ±5', '√ yalnız negatif olmayan kökü gösterir.', '±5', '5'))
k('Tanım Kümesi', 'Kök içi negatif olamaz; kesirde payda sıfır olamaz.',
  tab(['kural', 'koşul', 'tanım kümesi'], ['√(x − 3)', 'x − 3 ≥ 0', '[3, ∞)'], ['1/(x + 2)', 'x ≠ −2', 'ℝ − {−2}']),
  'Fonksiyon yalnız işlemin yapılabildiği x’lerde tanımlıdır.',
  ('f(x) = √(2x − 8) tanım kümesi?', ['2x − 8 ≥ 0'], '[4, ∞)'),
  ('f(x) = 3/(x − 5) tanım kümesi?', ['x − 5 ≠ 0'], 'ℝ − {5}'),
  [('√(6 − x) için x?', 'x ≤ 6'), ('5/x için x?', 'x ≠ 0'), ('1/(x² + 1) tanım?', 'ℝ')],
  ('Kök içine > 0 yazmak', 'Kök içi sıfır olabilir.', 'x > 3', 'x ≥ 3'))
k('Karekök Grafiğinin Ötelenmesi', 'f(x) = √(x − r) + k: başlangıç noktası (r, k).',
  grf([rk, (lambda x: math.sqrt(x - 2) + 1 if x >= 2 else None, TURUNCU)], -1, 8, -1, 5, 17, [(0, 0), (2, 1)], xi=5, yi=3),
  'Girdi r kadar büyüyünce aynı değer elde edilir; k bütün çıktıları kaydırır.',
  ('√(x + 4) − 3 başlangıç noktası?', ['r = −4, k = −3'], '(−4, −3)'),
  ('√(x − 1) + 2 görüntü kümesi?', ['kök ≥ 0'], '[2, ∞)'),
  [('−√x görüntü?', '(−∞, 0]'), ('√x + 5, x = 4?', '7'), ('√(x − 9) sıfırı?', '9')],
  ('Görüntü kümesini hep [0, ∞) sanmak', 'Dikey öteleme görüntüyü kaydırır.', '[0, ∞)', '[2, ∞)'))
k('f(x) = 1/x', 'Tanım ve görüntü kümesi ℝ − {0}; grafik iki koldan oluşur ve orijine göre simetriktir.',
  grf([ters], -5, 5, -5, 5, 15, [(1, 1), (-1, -1)], xi=3, yi=3),
  'x büyüdükçe 1/x sıfıra yaklaşır ama sıfır olmaz; x sıfıra yaklaştıkça değer büyür.',
  ('f(x) = 1/x için f(1/4)?', ['1 ÷ 1/4'], '4'),
  ('1/x = 0 olan x var mı?', ['pay 1'], 'Yoktur'),
  [('f(−2)?', '−1/2'), ('x > 0 iken artan mı?', 'Azalan'), ('1/x = 10 ise x?', '1/10')],
  ('1/x bütün ℝ’de azalandır', 'Azalanlık her kol için ayrı söylenir.', 'ℝ’de', 'her aralıkta ayrı'))
k('Asimptotlar', 'Grafiğin yaklaşıp değmediği doğrular. f(x) = a/(x − r) + k için x = r ve y = k.',
  formul('f(x) = 2/(x − 3) + 1', 'x = 3 &nbsp;ve&nbsp; y = 1'),
  'x = r’de payda sıfır olur; x çok büyükken a/(x − r) sıfıra yaklaşır.',
  ('f(x) = 5/(x + 2) − 4 asimptotları?', ['payda ve sabit terim'], 'x = −2, y = −4'),
  ('f(x) = 1/x + 3 görüntü kümesi?', ['1/x ≠ 0'], 'ℝ − {3}'),
  [('1/(x − 7) düşey asimptot?', 'x = 7'), ('4/x yatay asimptot?', 'y = 0'), ('6/(x − 1) için f(4)?', '2')],
  ('x + 2 için asimptot x = 2', 'Payda x = −2’de sıfırdır.', 'x = 2', 'x = −2'))
def r2(x): return 1 / (x - 2) + 1 if abs(x - 2) > .15 else None
k('Rasyonel Grafiğin Ötelenmesi', '1/x grafiği r sağa, k yukarı ötelenirse 1/(x − r) + k elde edilir.',
  grf([r2], -3, 7, -4, 6, 15, [(3, 2), (1, 0)], xi=5, yi=4),
  'Asimptotlar da grafikle birlikte ötelenir.',
  ('1/x, 3 sola 2 aşağı ötelenirse kural?', ['r = −3, k = −2'], '1/(x + 3) − 2'),
  ('f(x) = 1/(x − 2) + 1 için f(0)?', ['−1/2 + 1'], '1/2'),
  [('1/(x − 4) hangi yöne?', 'Sağa'), ('1/x − 5 asimptotu?', 'y = −5'), ('−1/x kolları hangi bölgelerde?', 'II ve IV')],
  ('Ötelemede asimptotları yerinde bırakmak', 'Asimptotlar grafikle taşınır.', 'x = 0', 'x = r'))
k('Modelleme', 'Sabit bir toplam paylaşılıyorsa ters orantı: y = a/x. Alanla kenar ilişkisi karekökle: k = √A.',
  tab(['kişi x', '2', '4', '5'], ['pay 600/x', '300', '150', '120']),
  'Çarpım sabit kalır; biri artarken diğeri azalır.',
  ('600 TL’lik hediye x kişiye bölünüyor. Kişi başı 75 TL ise x?', ['600/x = 75'], '8'),
  ('Alanı A olan karenin kenarı 9 ise A?', ['√A = 9'], '81'),
  [('120 km yol, hız v: süre?', '120/v'), ('x = 10 ise 600/x?', '60'), ('√(2A), A = 50?', '10')],
  ('Ters orantıyı doğrusal sanmak', 'Kişi 2 katsa pay yarıya iner.', 'doğrusal azalır', 'a/x biçiminde'))

T = K.T
T.m('f(x) = √(x − 6) fonksiyonunun en geniş tanım kümesi hangisidir?', '[6, ∞)', ['(6, ∞)', '(−∞, 6]', '[0, ∞)', 'ℝ − {6}'], 'x − 6 ≥ 0.')
T.m('f(x) = √(10 − 2x) fonksiyonunun tanım kümesi hangisidir?', '(−∞, 5]', ['[5, ∞)', '(−∞, 5)', '[0, 5]', '[−5, ∞)'], '10 − 2x ≥ 0.')
T.m('f(x) = (x + 1)/(x − 4) fonksiyonunun tanımsız olduğu x değeri hangisidir?', '4', ['−4', '−1', '1', '0'], 'Payda sıfır.')
S(T, 'f(x) = √(3x + 1) için f(8) kaçtır?', 5, '√25.', (3, 4, 9, 25))
S(T, '√(x − 2) = 4 ise x kaçtır?', 18, 'x − 2 = 16.', (6, 10, 14, 16))
S(T, 'f(x) = 12/(x − 1) için f(a) = 3 ise a kaçtır?', 5, '12 = 3a − 3.', (3, 4, 9, 13))
T.m('f(x) = √x − 3 fonksiyonunun görüntü kümesi hangisidir?', '[−3, ∞)', ['[0, ∞)', '[3, ∞)', '(−∞, −3]', 'ℝ'], 'Kök ≥ 0.')
kg = grf([lambda x: math.sqrt(x + 1) - 1 if x >= -1 else None], -3, 8, -3, 4, 13, [(-1, -1), (0, 0), (3, 1), (8, 2)], xi=4, yi=2)
T.m('Grafiği verilen fonksiyonun kuralı hangisidir?', 'y = √(x + 1) − 1', ['y = √(x − 1) − 1', 'y = √(x + 1) + 1', 'y = √x − 1', 'y = √(x − 1) + 1'], 'Başlangıç (−1, −1).', sekil=kg)
S(T, 'Aynı grafiğe göre f(15) kaçtır?', 3, '4 − 1.', (2, 4, 5, 14), kg)
T.m('f(x) = 3/(x + 5) − 2 fonksiyonunun asimptotları hangisidir?', 'x = −5 ve y = −2', ['x = 5 ve y = −2', 'x = −2 ve y = −5', 'x = −5 ve y = 2', 'x = 0 ve y = 0'], 'Payda ve sabit.')
T.m('f(x) = 1/(x − 3) + 4 fonksiyonunun görüntü kümesi hangisidir?', 'ℝ − {4}', ['ℝ − {3}', 'ℝ', '[4, ∞)', 'ℝ − {−4}'], 'Kesir sıfır olmaz.')
T.m('y = 1/x grafiği 2 birim sağa, 5 birim yukarı ötelenirse hangi kural elde edilir?', 'y = 1/(x − 2) + 5', ['y = 1/(x + 2) + 5', 'y = 1/(x − 5) + 2', 'y = 1/(x − 2) − 5', 'y = 5/(x − 2)'], 'r = 2, k = 5.')
S(T, 'f(x) = (2x + 6)/x için f(3) kaçtır?', 4, '12/3.', (2, 3, 8, 12))
S(T, '8/(x + 2) = 2 denklemini sağlayan x kaçtır?', 2, '8 = 2x + 4.', (1, 4, 6, 14))
T.m('Aşağıdakilerden hangisi tanım kümesinde artandır?', 'y = √x', ['y = 1/x', 'y = −√x', 'y = 5 − x', 'y = x²'], '√x artan.')
S(T, 'Bir işi x işçi 48/x günde bitiriyor. 6 günde bitmesi için kaç işçi gerekir?', 8, '48/x = 6.', (6, 12, 42, 288))
S(T, 'h metre yükseklikten bırakılan cismin düşme süresi t = √(h/5) saniyedir. 80 m’den bırakılan cisim kaç saniyede düşer?', 4, '√16.', (8, 9, 16, 20))
T.o(('f(x) = √(x − 1) + 2 için', 'Tanım kümesi [1, ∞)’dur.', 'En küçük değeri 2’dir.', 'x eksenini keser.'), {1, 2}, 'Değerler 2’den küçük olmaz.')
S(T, 'f(x) = a/x fonksiyonunun grafiği (3, 4) noktasından geçiyor. f(6) kaçtır?', 2, 'a = 12.', (1, 6, 8, 12))
S(T, 'f(x) = √(x − 2) + √(8 − x) fonksiyonunun tanım kümesinde kaç tam sayı vardır?', 7, '[2, 8].', (5, 6, 8, 10))
T.acik_uclu('f(x) = 6/(x − 2) + 1 fonksiyonu veriliyor.', [('Tanım ve görüntü kümesini yaz.', 4), ('Eksenleri kestiği noktaları bul.', 4), ('f(x) = 4 denklemini çöz.', 2)],
  'a) ℝ − {2}; ℝ − {1}.<br>b) f(0) = −2; 6/(x − 2) = −1 → x = −4.<br>c) x = 4.')
T.acik_uclu('Alanı A m² olan kare bir bahçenin çevresi Ç(A) = 4√A metredir.', [('A = 144 için çevreyi bul.', 3), ('Çevre 60 m ise alanı bul.', 4), ('Alan 4 katına çıkarsa çevre kaç katına çıkar?', 3)],
  'a) 48 m.<br>b) √A = 15 → 225 m².<br>c) 2 katına.')
K.bitir('Karekök ve rasyonel fonksiyonlarda ilk iş tanım kümesidir. Grafiklerini, ötelemelerini, asimptotlarını, görüntü kümelerini ve günlük hayat modellerini anlatıyorum.', 'Fonksiyon kavramı, köklü sayılar, kesirli ifadeler.', 'f(x) = √x &nbsp; g(x) = 1/x', 'karekok ve rasyonel fonksiyonlar')
