K = Konu(10, 'fonksiyon-kavrami', 'Fonksiyon Kavramı ve Nitel Özellikler', ['Fonksiyon şartı', 'Tanım ve görüntü', 'Dikey doğru', 'Artan-azalan', 'Maksimum-minimum', 'İşaret ve sıfır', 'Birebir ve örten'], 221, 1008,
         testalt=['Fonksiyon şartı', 'Görüntü', 'Grafik', 'Artan-azalan', 'En büyük-en küçük', 'Birebir-örten'])
k = K.kutu
def ok(es, A=('1', '2', '3'), B=('a', 'b', 'c')):
    s = Sek(200, 34 * max(len(A), len(B)) + 34); h = s.h
    s.yz(45, 15, 'A'); s.yz(155, 15, 'B')
    ay = {a: 40 + 34 * i for i, a in enumerate(A)}; by = {b: 40 + 34 * i for i, b in enumerate(B)}
    for a, y in ay.items(): s.yz(45, y + 5, a)
    for b, y in by.items(): s.yz(155, y + 5, b)
    for a, b in es: s.ok_((60, ay[a]), (140, by[b]), MAVI)
    return s.svg()
k('Fonksiyon Şartı', 'f: A → B, A’nın her elemanını B’nin yalnız bir elemanına eşler.',
  ok([('1', 'a'), ('2', 'a'), ('3', 'c')]), 'Aynı girdi iki farklı çıktı verseydi sonucun ne olacağı belli olmazdı.',
  ('1→a, 2→a, 3→c bir fonksiyon mudur?', ['her elemandan tek ok'], 'Evet'),
  ('1→a, 1→b, 2→c, 3→c fonksiyon mudur?', ['1’den iki ok'], 'Hayır'),
  [('A’da boş eleman kalabilir mi?', 'Hayır'), ('B’de boş eleman kalabilir mi?', 'Evet'), ('İki girdi aynı çıktıya gidebilir mi?', 'Evet')],
  ('B’de açıkta eleman varsa fonksiyon değil', 'Koşul yalnız tanım kümesi içindir.', 'değil', 'fonksiyon olabilir'))
k('Tanım, Değer ve Görüntü Kümesi', 'A tanım, B değer kümesi; alınan çıktıların kümesi f(A) görüntü kümesidir.',
  formul('f(x) = x² − 1, A = {−1, 0, 2}', 'f(A) = {0, −1, 3}'), 'Görüntü, değer kümesinin gerçekten ulaşılan parçasıdır.',
  ('f(x) = 3x − 2 için f(4) kaçtır?', ['12 − 2'], '10'),
  ('A = {−2, 2}, f(x) = x² ise f(A)?', ['ikisi de 4'], '{4}'),
  [('f(x) = 5 için f(100)?', '5'), ('f(x) = x + 1, f(x) = 7 ise x?', '6'), ('Görüntü, değer kümesinden büyük olabilir mi?', 'Hayır')],
  ('f(x + 1) = f(x) + 1 sanmak', 'x yerine x + 1 yazılır.', 'x² + 1', '(x + 1)²'))
k('Dikey Doğru Testi', 'Her dikey doğru grafiği en çok bir noktada kesiyorsa grafik bir fonksiyona aittir.',
  yanyana_(grf([lambda x: x * x - 2], -3, 3, -3, 4, 18), grf([lambda x: math.sqrt(x + 2), lambda x: -math.sqrt(x + 2)], -3, 3, -3, 3, 18)),
  'Dikey doğru tek bir x değerini temsil eder; iki kesişim iki çıktı demektir.',
  ('Soldaki parabol fonksiyon grafiği midir?', ['her x’te tek y'], 'Evet'),
  ('Sağdaki yatık parabol fonksiyon mudur?', ['x = 2 için iki y'], 'Hayır'),
  [('Yatay doğru fonksiyon mu?', 'Evet'), ('Dikey doğru fonksiyon mu?', 'Hayır'), ('Çember fonksiyon grafiği mi?', 'Hayır')],
  ('Yatay doğru testiyle fonksiyon aramak', 'Fonksiyonluk dikey doğruyla denetlenir.', 'yatay', 'dikey'))
P = lambda x: x + 4 if x < -1 else (-x + 2 if x < 2 else x - 2)
k('Artan, Azalan, Sabit', 'x büyürken f(x) de büyüyorsa artan, küçülüyorsa azalan, değişmiyorsa sabittir.',
  grf([P], -5, 5, -2, 4, 17, [(-1, 3), (2, 0)]), 'Grafiği soldan sağa okuruz; yükselen parça artan, alçalan parça azalandır.',
  ('Grafikte fonksiyon hangi aralıkta azalandır?', ['tepe x = −1, dip x = 2'], '(−1, 2)'),
  ('f(x) = −3x + 1 artan mı?', ['eğim negatif'], 'Azalan'),
  [('f(x) = 4 nasıldır?', 'Sabit'), ('x > 2’de grafik?', 'Artan'), ('x < −1’de grafik?', 'Artan')],
  ('Aralığı y değerleriyle yazmak', 'Artma-azalma aralıkları x ekseninde söylenir.', 'y aralığı', 'x aralığı'))
k('En Büyük ve En Küçük Değer', 'Verilen aralıkta grafiğin en yüksek noktasının y’si maksimum, en alçağınınki minimumdur.',
  grf([lambda x: -(x - 1) ** 2 + 4 if -1 <= x <= 4 else None], -2, 5, -6, 5, 14, [(1, 4), (-1, 0), (4, -5)], xi=4, yi=4),
  'Tepe ve aralığın uçları birlikte karşılaştırılır.',
  ('Grafikte [−1, 4] aralığında en büyük değer?', ['tepe (1, 4)'], '4'),
  ('Aynı aralıkta en küçük değer?', ['x = 4 ucu'], '−5'),
  [('Maksimum hangi x’te?', '1'), ('Artan fonksiyonun [a, b]’de minimumu?', 'f(a)'), ('f(x) = 2x, [1, 3] maks?', '6')],
  ('Maksimum diye x değerini söylemek', 'Değer y’dir; x yalnız yerini gösterir.', 'maks = 1', 'maks = 4'))
k('Sıfır ve İşaret', 'f(x) = 0 olan x’ler sıfırlardır; grafik eksenin üstündeyse f pozitif, altındaysa negatiftir.',
  grf([lambda x: (x + 1) * (x - 3) / 2], -3, 5, -3, 4, 17, [(-1, 0), (3, 0)]), 'f’nin işareti y’nin işaretidir.',
  ('Grafikte sıfırlar nelerdir?', ['eksen kesişimleri'], '−1 ve 3'),
  ('Hangi aralıkta f negatiftir?', ['eksenin altı'], '(−1, 3)'),
  [('f(0)’ın işareti?', 'Negatif'), ('x = 4’te işaret?', 'Pozitif'), ('f(x) = 2x − 8’in sıfırı?', '4')],
  ('Sıfır ile y-kesişimini karıştırmak', 'Sıfır f(x) = 0 olan x; y-kesişimi f(0).', 'f(0)', 'f(x) = 0'))
k('Birebir ve Örten', 'Farklı girdiler farklı çıktı veriyorsa birebir; görüntü değer kümesine eşitse örtendir.',
  yanyana_(ok([('1', 'a'), ('2', 'b'), ('3', 'c')]), ok([('1', 'a'), ('2', 'a'), ('3', 'b')], B=('a', 'b'))),
  'Birebirlik için yatay doğru grafiği en çok bir kez kesmelidir.',
  ('Soldaki eşleme birebir ve örten mi?', ['oklar ayrı, B dolu'], 'İkisi de'),
  ('Sağdaki eşleme için ne denir?', ['a’ya iki ok, B dolu'], 'Örten, birebir değil'),
  [('f: ℝ→ℝ, f(x) = x² birebir mi?', 'Hayır'), ('f(x) = 2x + 1 birebir mi?', 'Evet'), ('f: ℝ→ℝ, f(x) = x² örten mi?', 'Hayır')],
  ('Kuralı bakıp kümeyi unutmak', 'Aynı kural farklı kümelerde farklı özellik taşır.', 'x² birebir değil', '[0, ∞)’da birebir'))

T = K.T
def pk(c): return '{' + ', '.join(c) + '}'
T.m('A = {1, 2, 3}, B = {4, 5}. Aşağıdakilerden hangisi A’dan B’ye fonksiyondur?', '{(1,4), (2,4), (3,5)}', ['{(1,4), (2,5)}', '{(1,4), (1,5), (2,4), (3,5)}', '{(4,1), (5,2), (4,3)}', '{(1,4), (2,4), (3,6)}'], 'Her girdi bir kez, çıktı B’de.')
S(T, 'f(x) = 2x² − 3x + 1 için f(−2) kaçtır?', 15, '8 + 6 + 1.', (3, 7, 11, 19))
S(T, 'f(x) = 4x − 7 ve f(a) = 13 ise a kaçtır?', 5, '4a = 20.', (2, 3, 4, 45))
S(T, 'f(2x − 1) = 3x + 4 ise f(5) kaçtır?', 13, 'x = 3.', (10, 16, 19, 22))
T.m('A = {−1, 0, 1, 2} ve f(x) = x² + 1 ise görüntü kümesi hangisidir?', '{1, 2, 5}', ['{0, 1, 4}', '{2, 1, 2, 5, 0}', '{−1, 1, 3}', '{1, 2, 3, 5}'], '2, 1, 2, 5.')
T.m('Aşağıdakilerden hangisi y’yi x’in fonksiyonu yapmaz?', 'y² = x', ['y = x²', 'y = |x|', 'y = 3', 'y = 2x − 5'], 'x = 4 için y = ±2.')
gp = grf([P], -5, 5, -2, 4, 13, [(-1, 3), (2, 0)])
T.m('Grafiği verilen f hangi aralıkta azalandır?', '(−1, 2)', ['(−5, −1)', '(2, 5)', '(0, 3)', '(−2, 4)'], 'Soldan sağa alçalan kısım.', sekil=gp)
S(T, 'Aynı grafikte f(0) kaçtır?', 2, '−0 + 2.', (0, 1, 3, 4), gp)
S(T, 'Aynı grafikte f(x) = 1 eşitliğini sağlayan kaç x değeri vardır?', 3, 'x = −3, 1, 3.', (0, 1, 2, 4), gp)
q = grf([lambda x: (x - 1) ** 2 - 4 if -2 <= x <= 4 else None], -3, 5, -5, 6, 11, [(1, -4), (-2, 5), (4, 5)], xi=3, yi=5)
S(T, 'Grafiği [−2, 4] aralığında verilen f’nin en büyük değeri ile en küçük değerinin toplamı kaçtır?', 1, '5 + (−4).', (-4, 3, 5, 9), q)
T.m('Aynı grafikte f(x) &lt; 0 olan aralık hangisidir?', '(−1, 3)', ['(−2, 1)', '(1, 4)', '(−4, 0)', '(−2, 4)'], 'Eksenin altı.', sekil=q)
T.m('Aşağıdaki fonksiyonlardan hangisi ℝ’de azalandır?', 'f(x) = 5 − 2x', ['f(x) = x²', 'f(x) = |x|', 'f(x) = 3x − 9', 'f(x) = 4'], 'Eğim negatif.')
S(T, 'f(x) = −2x + 9 fonksiyonunun [−1, 4] aralığında alabileceği en büyük değer kaçtır?', 11, 'f(−1).', (1, 7, 9, 17))
S(T, 'f(x) = x² − 6x + 5 fonksiyonunun sıfırlarının kareleri toplamı kaçtır?', 26, 'Sıfırlar 1 ve 5.', (6, 24, 25, 36))
S(T, 'f: A → B birebir ve örten, A’da 7 eleman varsa B’de kaç eleman vardır?', 7, 'Bire bir eşleşme.', (1, 6, 8, 14))
S(T, 'A = {1, 2}, B = {a, b, c} ise A’dan B’ye kaç fonksiyon yazılabilir?', 9, '3 · 3.', (5, 6, 8, 12))
T.m('Aşağıdakilerden hangisi f: ℝ → ℝ için hem birebir hem örtendir?', 'f(x) = x³', ['f(x) = x²', 'f(x) = |x|', 'f(x) = 2', 'f(x) = x² + x'], 'Sürekli artan ve her değeri alır.')
S(T, 'f doğrusal, f(1) = 5 ve f(3) = 11 ise f(6) kaçtır?', 20, 'f(x) = 3x + 2.', (17, 22, 23, 33))
T.o(('Bir fonksiyon için', 'Tanım kümesindeki her elemanın görüntüsü vardır.', 'Görüntü kümesi değer kümesinin alt kümesidir.', 'Farklı elemanların görüntüleri farklı olmak zorundadır.'), {1, 2}, 'Sabit fonksiyon örneği.')
S(T, 'f(x) = (a − 3)x + 2a fonksiyonu sabit fonksiyon ise f(10) kaçtır?', 6, 'a = 3.', (3, 9, 16, 36))
T.acik_uclu('f: [−3, 4] → ℝ, f(x) = 2x + 1 veriliyor.', [('f’nin artan mı azalan mı olduğunu gerekçesiyle yaz.', 3), ('Görüntü kümesini bul.', 4), ('f(x) = 0 olan x’i ve f’nin negatif olduğu aralığı yaz.', 3)],
  'a) Eğim 2 > 0: artan.<br>b) [−5, 9].<br>c) x = −1/2; [−3, −1/2).')
T.acik_uclu('Bir otopark ilk 1 saat için 40 TL, sonraki her tam saat için 15 TL alıyor. t saat tam sayıdır (1 ≤ t ≤ 8).', [('Ücreti veren f(t) kuralını yaz.', 4), ('f(5) değerini bul.', 2), ('Görüntü kümesinin en büyük ve en küçük elemanını yaz; f birebir midir?', 4)],
  'a) f(t) = 40 + 15(t − 1).<br>b) 100 TL.<br>c) 40 ve 145; farklı süreler farklı ücret verdiği için birebirdir.')
K.bitir('Fonksiyon, her girdiye tek çıktı veren kuraldır. Grafikten fonksiyon tanımayı, artan-azalanlığı, en büyük ve en küçük değeri, sıfır ve işaret incelemesini, birebir ve örtenliği anlatıyorum.', 'Küme, sıralı ikili, koordinat düzlemi.', 'f : A → B', 'fonksiyon kavrami')
