K = Konu(9, 'mutlak-deger', 'Mutlak Değer Fonksiyonu', ['f(x) = |x|', 'Parçalı gösterim', 'Öteleme', 'Tepe noktası', 'Kollar ve eğim', 'Sıfırlar', 'Modelleme'], 51, 905)
k = K.kutu
def gr(fs, x0=-5, x1=5, y0=-2, y1=6, b=17, noktalar=()):
    g = G(x0, x1, y0, y1, b=b)
    for f, renk in fs:
        xs = [x0 + i * .25 for i in range(int((x1 - x0) * 4) + 1)]
        for a, c in zip(xs, xs[1:]):
            if y0 <= f(a) <= y1 and y0 <= f(c) <= y1: g.cizgi(g.X(a), g.Y(f(a)), g.X(c), g.Y(f(c)), renk, 2.4)
    for p in noktalar: g.daire(g.X(p[0]), g.Y(p[1]), 3.6, LACIVERT, LACIVERT, 1)
    g.ex(x1 - 1, 'ga'); g.ey(y1 - 1, 'sa')
    return g.svg()
A = lambda x: abs(x)
k('f(x) = |x| Fonksiyonu', '|x|, x sayısının 0’a uzaklığıdır: x ≥ 0 ise x, x < 0 ise −x.',
  yanyana_(gr([(A, MAVI)], -4, 4, -1, 5), tab(['x', '−3', '0', '3'], ['|x|', '3', '0', '3'])),
  'Uzaklık negatif olamaz; bu yüzden grafik x ekseninin altına inmez ve V biçimini alır.',
  ('f(x) = |x| için f(−7) + f(2) kaçtır?', ['7 + 2'], '9'),
  ('|x| = 5 eşitliğini sağlayan x değerleri nelerdir?', ['0’a uzaklığı 5 olanlar'], '−5 ve 5'),
  [('|−12| − |4| kaçtır?', '8'), ('|x| = 0 ise x kaçtır?', '0'), ('|x| = −3 denkleminin çözümü var mı?', 'Yoktur')],
  ('|−x| = −x mi?', 'x pozitif de negatif de olabilir; sonuç her zaman negatif olmayandır.', '−x', '|x|'))
k('Parçalı Gösterim', '|x − a|: x ≥ a ise x − a, x < a ise a − x.',
  formul('|x − 3| = x − 3 &nbsp;(x ≥ 3)', '|x − 3| = 3 − x &nbsp;(x < 3)'),
  'Mutlak değerin içi işaret değiştirdiği noktada kural da değişir; bu noktaya kritik nokta denir.',
  ('x < 2 iken |x − 2| + x ifadesi neye eşittir?', ['2 − x + x'], '2'),
  ('−1 < x < 4 iken |x + 1| + |x − 4| neye eşittir?', ['x + 1 + 4 − x'], '5'),
  [('x > 5 iken |5 − x| nedir?', 'x − 5'), ('a < 0 iken |a| + a kaçtır?', '0'), ('|π − 4| nedir?', '4 − π')],
  ('|x − 6| = x − 6 her x için mi?', 'Bu yalnız x ≥ 6 iken doğrudur.', 'Her x', 'x ≥ 6'))
k('Öteleme ve Tepe Noktası', 'f(x) = |x − r| + k grafiği, |x| grafiğinin r birim yatay, k birim dikey ötelenmişidir; tepe noktası (r, k).',
  gr([(A, '#aab4d8'), (lambda x: abs(x - 2) + 1, TURUNCU)], -4, 6, -1, 6, noktalar=[(2, 1)]) + liste_('turuncu: y = |x − 2| + 1'),
  'İçteki ifade x = r iken 0 olur; V’nin ucu oraya taşınır.',
  ('y = |x + 3| − 2 grafiğinin tepe noktası nedir?', ['x + 3 = 0, x = −3'], '(−3, −2)'),
  ('|x| grafiği 4 sağa, 1 aşağı ötelenirse hangi fonksiyon olur?', ['r = 4, k = −1'], '|x − 4| − 1'),
  [('y = |x − 5| tepe noktası?', '(5, 0)'), ('y = |x| + 4 tepe noktası?', '(0, 4)'), ('y = |x + 1| + 3 en küçük değeri?', '3')],
  ('y = |x + 3| sağa mı kaydı?', 'İçerideki +3 grafiği sola kaydırır.', '3 sağa', '3 sola'))
k('Katsayı: a · |x − r| + k', 'a > 0 ise kollar yukarı, a < 0 ise aşağı açılır; |a| büyüdükçe V daralır. Kolların eğimleri −a ve a’dır.',
  gr([(lambda x: 2 * abs(x), MAVI), (lambda x: -abs(x) + 4, TURUNCU)], -4, 4, -2, 6) + liste_('mavi: 2|x| &nbsp; turuncu: −|x| + 4'),
  'Her değeri a ile çarpmak grafiği dikey olarak uzatır; negatif a x eksenine göre ters çevirir.',
  ('f(x) = −3|x − 1| + 6 için en büyük değer kaçtır?', ['a < 0: tepe en üstte'], '6'),
  ('f(x) = 2|x − 1| için f(4) kaçtır?', ['2 · 3'], '6'),
  [('y = −|x| + 2 en büyük değeri?', '2'), ('y = |x|/2 grafiği |x|’ten geniş mi?', 'Evet'), ('y = 3|x| sağ kolunun eğimi?', '3')],
  ('−|x| + 5 en küçük değeri 5 mi?', 'Kollar aşağı açılır; 5 en büyük değerdir.', 'En küçük 5', 'En büyük 5'))
k('Sıfırlar, Tanım ve Görüntü', 'f(x) = 0 yapan x değerleri grafiğin x eksenini kestiği yerlerdir. Tanım kümesi ℝ’dir.',
  gr([(lambda x: abs(x - 1) - 3, MAVI)], -4, 6, -4, 4, noktalar=[(-2, 0), (4, 0)]) + liste_('y = |x − 1| − 3'),
  '|x − 1| = 3 demek, x’in 1’e uzaklığının 3 olması demektir: iki çözüm vardır.',
  ('f(x) = |x − 1| − 3 fonksiyonunun sıfırları nelerdir?', ['x − 1 = 3 veya −3'], '4 ve −2'),
  ('Aynı fonksiyonun görüntü kümesi nedir?', ['en küçük değer −3'], '[−3, ∞)'),
  [('|x| − 2 sıfırları?', '−2 ve 2'), ('|x + 4| sıfırı?', '−4'), ('|x| + 1 sıfırı var mı?', 'Yoktur')],
  ('Her mutlak değer fonksiyonunun iki sıfırı mı var?', 'Tepe ekseninin üstündeyse hiç, üzerindeyse bir sıfır vardır.', 'Evet', '0, 1 ya da 2'))
k('Mutlak Değerle Modelleme', 'Bir değere uzaklık ya da sapma |x − hedef| ile yazılır.',
  tab(['dolum (g)', '495', '500', '508'], ['sapma |x − 500|', '5', '0', '8']),
  'Eksik de fazla da aynı büyüklükte hata sayılır.',
  ('Yolun 12. km’sindeki bir araçta x. km’de olan yolcuya uzaklık nasıl yazılır?', ['iki yönde de pozitif'], '|x − 12|'),
  ('Hedef 24 °C, sapma en çok 2 °C olmalı. Uygun aralık nedir?', ['|t − 24| ≤ 2'], '[22, 26]'),
  [('Hedef 1000 mL, dolum 988 mL: sapma?', '12'), ('|x − 30| = 4 ise x değerleri?', '26 ve 34'), ('5’e uzaklığı 0 olan sayı?', '5')],
  ('“10’a uzaklık 3” yalnız 13 mü?', 'Uzaklık iki yönde ölçülür.', '13', '7 ve 13'))

T = K.T
S(T, 'f(x) = |2x − 7| + 1 için f(1) + f(5) toplamı kaçtır?', abs(2 - 7) + 1 + abs(10 - 7) + 1, '6 + 4.', (8, 9, 12, -2))
S(T, '|x − 4| = 9 eşitliğini sağlayan x değerlerinin toplamı kaçtır?', 8, '13 ve −5.', (13, 18, 4, 0))
T.m('x &lt; −2 olmak üzere |x + 2| ifadesi aşağıdakilerden hangisine eşittir?', '−x − 2', ['x + 2', 'x − 2', '2 − x', 'x'], 'İçi negatif olduğundan işaret değişir.')
S(T, '2 &lt; x &lt; 6 iken |x − 2| + |x − 6| ifadesi kaça eşittir?', 4, '(x − 2) + (6 − x).', (2, 6, 8, 12))
T.m('y = |x − 4| + 2 fonksiyonunun grafiğinin tepe noktası hangisidir?', '(4, 2)', ['(−4, 2)', '(2, 4)', '(4, −2)', '(−4, −2)'], 'x − 4 = 0.')
T.m('f(x) = |x| grafiği 3 birim sola ve 5 birim aşağı ötelenirse hangi fonksiyon elde edilir?', '|x + 3| − 5', ['|x − 3| − 5', '|x + 3| + 5', '|x − 5| + 3', '|x + 5| − 3'], 'Sola: içeride +3.')
S(T, 'f(x) = −2|x + 1| + 8 fonksiyonunun en büyük değeri kaçtır?', 8, 'Kollar aşağı.', (-1, -8, 6, 10))
T.m('f(x) = |x + 2| − 1 fonksiyonunun görüntü kümesi hangisidir?', '[−1, ∞)', ['(−1, ∞)', '[−2, ∞)', '(−∞, −1]', '[1, ∞)'], 'En küçük değer −1.')
S(T, 'f(x) = |x − 3| − 5 fonksiyonunun sıfırlarının çarpımı kaçtır?', -16, '8 ve −2.', (16, -15, 6, -8), yaz=ond)
T.m('Grafiği verilen fonksiyon aşağıdakilerden hangisidir?', '|x − 1| − 2', ['|x + 1| − 2', '|x − 2| + 1', '|x − 1| + 2', '−|x − 1| − 2'], 'Tepe (1, −2), kollar yukarı.', sekil=gr([(lambda x: abs(x - 1) - 2, MAVI)], -3, 5, -3, 3, 15, noktalar=[(1, -2)]))
S(T, 'f(x) = |x − 1| − 2 grafiği ile x ekseni arasında kalan üçgensel bölgenin alanı kaç birimkaredir?', 4, 'Taban 4, yükseklik 2.', (2, 6, 8, 3))
S(T, 'f(x) = |x − 6| + k fonksiyonunda f(2) = 7 ise k kaçtır?', 3, '4 + k = 7.', (-1, 1, 5, 11))
S(T, 'y = |x − a| + b grafiğinin tepe noktası (−3, 4) ise a · b kaçtır?', -12, 'a = −3, b = 4.', (12, 1, -7, 7), yaz=ond)
S(T, 'y = 3|x| + 2 ile y = 14 doğrusunun kesim noktaları arasındaki uzaklık kaç birimdir?', 8, '|x| = 4.', (4, 6, 12, 16))
T.o(('f(x) = −|x − 2| + 3 için', 'Tepe noktası (2, 3)’tür.', 'En küçük değeri 3’tür.', 'x = 5 bir sıfırıdır.'), {1, 3}, 'Kollar aşağıdır; f(5) = 0.')
T.m('Bir fabrikada uzunluğu 80 mm olması gereken parçalarda sapma en çok 0,5 mm kabul ediliyor. Kabul edilen uzunlukları hangi ifade anlatır?', '|x − 80| ≤ 0,5', ['|x − 0,5| ≤ 80', '|x + 80| ≤ 0,5', '|x − 80| ≥ 0,5', 'x − 80 ≤ 0,5'], 'Uzaklık en çok 0,5.')
S(T, 'Bir otobüs durağı yolun 7. km’sindedir. Durağa uzaklığı 3 km olan noktaların km değerleri toplamı kaçtır?', 14, '4 + 10.', (6, 10, 7, 20))
S(T, '|x − 2| &lt; 4 eşitsizliğini sağlayan kaç tam sayı vardır?', 7, '−2 &lt; x &lt; 6.', (6, 8, 9, 3))
S(T, 'f(x) = |x − 2| + |x + 4| ifadesinin alabileceği en küçük değer kaçtır?', min(abs(x - 2) + abs(x + 4) for x in range(-20, 20)), 'İki noktanın arası: 6.', (2, 4, 8, 0))
T.m('Aşağıdaki fonksiyonlardan hangisinin x ekseniyle ortak noktası <b>yoktur</b>?', '|x − 1| + 2', ['|x| − 3', '|x + 2|', '−|x| + 1', '2|x| − 8'], 'Hep en az 2’dir.')
T.acik_uclu('f(x) = 2|x − 3| − 4 fonksiyonu veriliyor.', [('Tepe noktasını ve en küçük değeri yaz.', 3), ('Sıfırlarını bul.', 4), ('f(x) ≤ 2 koşulunu sağlayan x aralığını yaz.', 3)],
  'a) (3, −4); en küçük değer −4.<br>b) |x − 3| = 2: 1 ve 5.<br>c) |x − 3| ≤ 3: [0, 6].')
T.acik_uclu('Bir kargo aracı düz bir yolun 40. km’sindeki depodan 60 km/saat hızla 0. km’den gelip depodan geçerek ilerliyor. Aracın t. saatte depoya uzaklığı d(t) = |60t − 40| km’dir.',
  [('t = 0 ve t = 1 için uzaklığı bul.', 3), ('Araç depoya kaç dakikada ulaşır?', 3), ('Depoya uzaklığı 20 km olduğu anları dakika olarak bul.', 4)],
  'a) 40 km, 20 km.<br>b) 60t = 40, t = 2/3 saat = 40 dk.<br>c) 60t − 40 = ±20: 20 dk ve 60 dk.')
K.bitir('Mutlak değer, bir sayının sıfıra ya da bir hedefe uzaklığını ölçer. Grafiğinin V biçimini, parçalı yazımını, ötelenmesini ve sıfırlarını adım adım anlatıyorum.', 'Doğrusal fonksiyonlar, koordinat sistemi, aralıklar.', 'f(x) = a · |x − r| + k', 'mutlak deger fonksiyonu')
