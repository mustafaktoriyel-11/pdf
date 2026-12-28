K = Konu(9, 'gercek-sayi-araliklari', 'Gerçek Sayı Aralıkları', ['Aralık gösterimi', 'Açık ve kapalı uç', 'Sonsuz aralık', 'Kesişim', 'Birleşim', 'Fark', 'Tümleme'], 31, 902)
k = K.kutu
def sd(*ar, a=-4, b=8, w=300):
    """ar: (sol, sağ, sol kapalı, sağ kapalı, etiket); None = sonsuz"""
    c = Sek(w, 30 + 26 * len(ar)); X = lambda v: 44 + (v - a) / (b - a) * (w - 58)
    y = 14 + 26 * len(ar)
    c.ok_((34, y), (w - 2, y), '#222', 1.2)
    for v in range(a + 1, b):
        c.ln((X(v), y - 3), (X(v), y + 3), '#222', 1); c.yz(X(v), y + 15, str(v).replace('-', '−'), '#222', 10.5)
    for i, (s, t, ks, kt, m) in enumerate(ar):
        yy = 14 + 26 * i
        c.yz(16, yy + 5, m, LACIVERT, 13)
        x1 = X(s) if s is not None else 34; x2 = X(t) if t is not None else w - 6
        c.ln((x1, yy), (x2, yy), TURUNCU if i % 2 else MAVI, 5)
        for x, v, kap in ((x1, s, ks), (x2, t, kt)):
            if v is not None: c.daire(x, yy, 4.6, LACIVERT if kap else '#fff', LACIVERT, 1.8)
    return c.svg()
k('Kapalı ve Açık Aralık', '[a, b] uçlar dahil, (a, b) uçlar hariç tüm gerçek sayılardır.',
  sd((-2, 3, True, True, 'A'), (1, 6, False, False, 'B')) + liste_('A = [−2, 3] &nbsp; B = (1, 6)'),
  'Dolu nokta ucun dahil, boş nokta ucun dışarıda olduğunu gösterir; aradaki bütün sayılar (kesirliler de) aralıktadır.',
  ('[−1, 4] aralığında kaç tam sayı vardır?', ['−1, 0, 1, 2, 3, 4'], '6'),
  ('(−1, 4) aralığında kaç tam sayı vardır?', ['0, 1, 2, 3'], '4'),
  [('[2, 7) aralığında kaç tam sayı vardır?', '5'), ('(−3, 0] aralığındaki tam sayıların toplamı kaçtır?', '−3'), ('√10 sayısı (3, 4) aralığında mıdır?', 'Evet')],
  ('(1, 6) aralığında 1 var mı?', 'Yuvarlak parantez ucu dışarıda bırakır.', 'Var', 'Yok'))
k('Yarı Açık ve Sonsuz Aralıklar', '[a, ∞) a’dan büyük ya da eşit sayılardır; ∞ bir sayı olmadığı için yanında hep yuvarlak parantez olur.',
  sd((2, None, True, False, 'C'), (None, 0, False, False, 'D')) + liste_('C = [2, ∞) &nbsp; D = (−∞, 0)'),
  'Sayı doğrusu iki yöne de bitmez; “sonsuza kadar” demek için ∞ yazarız.',
  ('“x, −3’ten büyük” koşulunu aralıkla yaz.', ['x > −3'], '(−3, ∞)'),
  ('“x en çok 5” koşulunu aralıkla yaz.', ['x ≤ 5'], '(−∞, 5]'),
  [('x ≥ 0 koşulunu aralıkla yaz.', '[0, ∞)'), ('(−∞, 4) içindeki en büyük tam sayı kaçtır?', '3'), ('(−2, 1] aralığını eşitsizlikle yaz.', '−2 < x ≤ 1')],
  ('[3, ∞] yazımı', 'Sonsuz aralığa dahil edilemez.', '[3, ∞]', '[3, ∞)'))
k('Kesişim', 'A ∩ B: hem A’da hem B’de olan sayılar.',
  sd((-2, 3, True, True, 'A'), (1, 6, False, False, 'B')) + liste_('A ∩ B = (1, 3]'),
  'İki boyalı parçanın üst üste geldiği yer kesişimdir; her ucun dahil olup olmadığı ayrı ayrı sorulur.',
  ('[0, 5) ∩ [3, 9] kümesi nedir?', ['ortak: 3’ten 5’e'], '[3, 5)'),
  ('(−∞, 2] ∩ (−1, ∞) kümesi nedir?', ['ortak: −1 ile 2 arası'], '(−1, 2]'),
  [('[1, 8] ∩ (4, 10) nedir?', '(4, 8]'), ('(−5, 0) ∩ [0, 3] nedir?', 'Boş küme'), ('[2, 6] ∩ [6, 9] nedir?', '{6}')],
  ('[1, 4] ∩ (4, 7) = {4} mü?', '4, ikinci aralıkta yoktur.', '{4}', 'Boş küme'))
k('Birleşim', 'A ∪ B: A’da ya da B’de (ikisinde de olabilir) olan sayılar.',
  sd((-3, 1, False, True, 'A'), (0, 5, True, False, 'B')) + liste_('A ∪ B = (−3, 5)'),
  'Boyalı parçaların tamamı alınır; parçalar değiyorsa tek aralık olur, değmiyorsa iki aralık yazılır.',
  ('[1, 3] ∪ [2, 7) kümesi nedir?', ['parçalar örtüşüyor'], '[1, 7)'),
  ('(−2, 0) ∪ (0, 2) kümesinde 0 var mıdır?', ['iki aralıkta da 0 yok'], 'Yoktur'),
  [('(−∞, 3) ∪ (1, ∞) nedir?', 'ℝ'), ('[0, 2] ∪ [2, 5] nedir?', '[0, 5]'), ('[1, 2] ∪ [4, 6] kümesindeki tam sayı sayısı kaçtır?', '5')],
  ('[1, 2] ∪ [4, 6] = [1, 6] mı?', 'Aradaki sayılar iki aralıkta da yoktur.', 'Evet', 'Hayır: iki ayrı aralık'))
k('Fark', 'A \\ B: A’da olup B’de olmayan sayılar.',
  sd((-1, 6, True, True, 'A'), (2, 4, False, False, 'B')) + liste_('A \\ B = [−1, 2] ∪ [4, 6]'),
  'A’dan B’nin boyadığı parçayı sileriz; silinen parçanın ucu açıksa o uç A’da kalır.',
  ('[0, 10] \\ (3, 10] kümesi nedir?', ['3 silinmez'], '[0, 3]'),
  ('(1, 8) \\ [5, 9] kümesi nedir?', ['5 silinir'], '(1, 5)'),
  [('[2, 9] \\ [2, 5] nedir?', '(5, 9]'), ('ℝ \\ {0} kümesi nedir?', '(−∞, 0) ∪ (0, ∞)'), ('[1, 3] \\ [0, 4] nedir?', 'Boş küme')],
  ('A \\ B ile B \\ A aynı mı?', 'Fark işleminde sıra önemlidir.', 'Aynıdır', 'Genellikle farklıdır'))
k('Tümleme', 'A′ = ℝ \\ A: A’da olmayan bütün gerçek sayılar.',
  sd((None, -1, False, False, 'A′'), (-1, 4, True, False, 'A'), (4, None, True, False, 'A′')) + liste_('A = [−1, 4) ise A′ = (−∞, −1) ∪ [4, ∞)'),
  'A ile tümleyeni ortak eleman içermez ve birlikte bütün sayı doğrusunu doldurur.',
  ('(−∞, 3] aralığının tümleyeni nedir?', ['3 A’da, A′’de değil'], '(3, ∞)'),
  ('A = (−2, 2) ise A′ nedir?', ['uçlar A’da yok'], '(−∞, −2] ∪ [2, ∞)'),
  [('[5, ∞) tümleyeni nedir?', '(−∞, 5)'), ('A ∪ A′ nedir?', 'ℝ'), ('A ∩ A′ nedir?', 'Boş küme')],
  ('[1, 2] tümleyeni (−∞, 1] ∪ [2, ∞) mu?', 'A’da olan uçlar tümleyende olamaz.', 'Evet', '(−∞, 1) ∪ (2, ∞)'))

T = K.T
def say(a, b, ka, kb): return sum(1 for x in range(-50, 51) if (a < x or (ka and x == a)) and (x < b or (kb and x == b)))
S(T, '[−3, 5) aralığında kaç tam sayı vardır?', say(-3, 5, 1, 0), '−3’ten 4’e kadar 8 sayı.', (6, 7, 9, 10))
S(T, '(−6, 2] aralığındaki tam sayıların toplamı kaçtır?', sum(range(-5, 3)), '−5 + … + 2 = −12.', (-18, -14, -9, 12))
T.m('“x, −2’den küçük değil ve 7’den küçük” koşulunu sağlayan küme aşağıdakilerden hangisidir?', '[−2, 7)', ['(−2, 7)', '(−2, 7]', '[−2, 7]', '(−∞, 7)'], '−2 ≤ x < 7.')
T.m('[−4, 3] ∩ (0, 8) kümesi aşağıdakilerden hangisidir?', '(0, 3]', ['[0, 3]', '[−4, 8)', '(0, 3)', '[−4, 0]'], '0 ikinci aralıkta yok, 3 ikisinde de var.')
T.m('(−1, 4] ∪ [2, 9) kümesi aşağıdakilerden hangisidir?', '(−1, 9)', ['[2, 4]', '(−1, 9]', '[−1, 9)', '(4, 9)'], 'Aralıklar örtüşüyor.')
T.m('[−5, 6] \\ [1, 6] kümesi aşağıdakilerden hangisidir?', '[−5, 1)', ['[−5, 1]', '(−5, 1)', '(−5, 1]', '[1, 6]'], '1 silinir.')
T.m('A = (−∞, −3) ∪ [2, ∞) ise A′ aşağıdakilerden hangisidir?', '[−3, 2)', ['(−3, 2)', '(−3, 2]', '[−3, 2]', 'Boş küme'], '−3 A’da yok, 2 A’da var.')
S(T, 'A = [−2, 7) ve B = (3, 10] ise A ∩ B kümesinde kaç tam sayı vardır?', say(3, 7, 0, 0), '(3, 7): 4, 5, 6.', (2, 4, 5, 7))
S(T, 'A = [1, 6] ve B = (4, 12) ise A ∪ B kümesinde kaç tam sayı vardır?', say(1, 12, 1, 0), '[1, 12): 11 sayı.', (8, 9, 10, 12))
S(T, 'A = (−4, 9] ve B = [0, 5] ise A \\ B kümesinde kaç tam sayı vardır?', say(-4, 9, 0, 1) - say(0, 5, 1, 1), 'A’da 13, B’de 6 tam sayı: 7.', (5, 6, 8, 13))
T.m('Aşağıda verilen A ve B aralıkları için A ∩ B hangisidir?', '[1, 4)', ['(1, 4]', '(−2, 6)', '[1, 4]', '(1, 4)'], 'Sayı doğrusunda ortak parça.', sekil=sd((-2, 4, False, False, 'A'), (1, 6, True, True, 'B')))
T.m('Sayı doğrusunda boyalı parça aşağıdakilerden hangisidir?', '(−∞, 3]', ['(−∞, 3)', '[3, ∞)', '(3, ∞)', '[−∞, 3]'], '3 dolu nokta.', sekil=sd((None, 3, False, True, 'K')))
S(T, '√20 sayısından büyük, √90 sayısından küçük kaç tam sayı vardır?', 5, '4 < √20 < 5 ve 9 < √90 < 10: 5, 6, 7, 8, 9.', (3, 4, 6, 7))
S(T, '(a, 11) aralığında 6 tane tam sayı olduğuna göre a tam sayısı kaçtır?', 4, 'Sayılar 5, …, 10; a = 4.', (3, 5, 6, 17))
assert say(4, 11, 0, 0) == 6
T.m('Bir lunaparkta bir oyuncağa boyu en az 120 cm, 190 cm’den kısa olanlar biniyor. Binebilenlerin boy aralığı hangisidir?', '[120, 190)', ['(120, 190)', '(120, 190]', '[120, 190]', '[120, ∞)'], '120 dahil, 190 hariç.')
T.m('Bir serada sıcaklık 18 °C ile 24 °C arasında (uçlar dahil), diğerinde 21 °C ile 30 °C arasında (uçlar dahil) tutulabiliyor. İki seraya da uygun sıcaklık aralığı hangisidir?', '[21, 24]', ['(21, 24)', '[18, 30]', '[18, 21]', '[24, 30]'], 'Kesişim alınır.')
T.o(('A = [2, 5] ve B = (5, 8) veriliyor. Buna göre', 'A ∩ B boş kümedir.', 'A ∪ B = [2, 8) olur.', '5 ∈ A \\ B olur.'), {1, 2, 3}, '5 yalnız A’da; birleşim kesintisizdir.')
T.m('A = (−3, 5] için A′ kümesinde <b>olmayan</b> sayı aşağıdakilerden hangisidir?', '0', ['−3', '−4', '6', '11/2'], '0 sayısı A’dadır.')
S(T, '[−n, n] aralığında 17 tam sayı olduğuna göre n doğal sayısı kaçtır?', 8, '2n + 1 = 17.', (7, 9, 16, 17))
S(T, '(−2, 3) ∪ [3, 7] birleşiminin içerdiği en küçük ve en büyük tam sayının toplamı kaçtır?', -1 + 7, 'Birleşim (−2, 7].', (4, 5, 8, 9))
T.acik_uclu('A = [−4, 2) ve B = (−1, 5] aralıkları veriliyor.', [('A ∩ B kümesini yaz.', 3), ('A ∪ B kümesini yaz.', 3), ('B \\ A kümesinde kaç tam sayı vardır?', 4)],
  'a) (−1, 2).<br>b) [−4, 5].<br>c) B \\ A = [2, 5]: 4 tam sayı.')
T.acik_uclu('Bir müzede indirimli bilet 6 yaşından büyük, en çok 18 yaşındakilere; ücretsiz giriş 6 yaş ve altına uygulanıyor. Yaş 0’dan küçük olamaz.',
  [('İndirimli bilet yaş aralığını yaz.', 3), ('Ücretsiz giriş yaş aralığını yaz.', 3), ('Tam bilet ödeyenlerin yaş aralığını yaz.', 4)],
  'a) (6, 18].<br>b) [0, 6].<br>c) (18, ∞).')
K.bitir('Aralıklar, iki sayı arasındaki bütün gerçek sayıları tek bir gösterimle anlatır. Sayı doğrusu üzerinde dolu ve boş noktaları, kesişimi, birleşimi, farkı ve tümleyeni örneklerle anlatıyorum.', 'Sayı doğrusu, gerçek sayılar ve basit eşitsizlikler.', '[a, b) ∩ (c, d]', 'gercek sayi araliklari')
