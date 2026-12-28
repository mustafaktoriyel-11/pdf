K = Konu(10, 'sinus-kosinus', 'Sinüs ve Kosinüs Teoremleri', ['Kosinüs teoremi', 'Açı bulma', 'Sinüs teoremi', 'Çevrel çember', 'Alan', 'Geniş açı', 'Hangisi ne zaman?'], 211, 1007,
         testalt=['Kosinüs teoremi', 'Açı bulma', 'Sinüs teoremi', 'Geniş açılar', 'Alan', 'Problemler'])
k = K.kutu
def uc(A=(70, 24), B=(25, 115), C=(215, 115), a='a', b='b', c='c', ac='', bc='', cc='', adlar=('A', 'B', 'C'), w=250):
    s = Sek(w, 138); s.cok([A, B, C]); s.kose([A, B, C], adlar); ic = ((A[0] + B[0] + C[0]) / 3, (A[1] + B[1] + C[1]) / 3)
    for p, q, m in ((B, C, a), (A, C, b), (A, B, c)):
        if m: s.kenar(p, q, m, ic)
    if ac: s.aci(A, B, C, ac, 14)
    if bc: s.aci(B, A, C, bc, 16)
    if cc: s.aci(C, A, B, cc, 18)
    return s.svg()
k('Kosinüs Teoremi', 'a² = b² + c² − 2bc · cos A. Her kenar için aynı kalıp yazılır.',
  uc(ac='A'), 'B’den AC’ye yükseklik inip iki dik üçgende Pisagor yazılınca bu eşitlik çıkar; A = 90° iken Pisagor’a döner.',
  ('b = 5, c = 8, A = 60° ise a?', ['a² = 25 + 64 − 40 = 49'], '7'),
  ('b = 6, c = 8, A = 90° ise a?', ['cos 90° = 0'], '10'),
  [('cos 60°?', '1/2'), ('b = 3, c = 3, A = 60°: a?', '3'), ('A = 90° ise a²?', 'b² + c²')],
  ('2bc · cos A terimini kenarın karşı açısı olmayanla yazmak', 'cos A’nın karşısındaki kenar a’dır.', 'a² … cos B', 'a² … cos A'))
k('Geniş Açıda Kosinüs', '90° < x < 180° için cos x = −cos(180° − x); sin x = sin(180° − x).',
  tab(['açı', '120°', '135°', '150°'], ['cos', '−1/2', '−√2/2', '−√3/2'], ['sin', '√3/2', '√2/2', '1/2']),
  'Bütünler açının dik bileşeni aynı kalır, yatay bileşeni yön değiştirir.',
  ('b = 3, c = 5, A = 120° ise a?', ['9 + 25 + 15 = 49'], '7'),
  ('sin 150° kaçtır?', ['sin 30°'], '1/2'),
  [('cos 120°?', '−1/2'), ('sin 120°?', '√3/2'), ('A geniş ise a² ile b² + c²?', 'a² büyük')],
  ('cos 120° = 1/2 almak', 'Geniş açının kosinüsü negatiftir.', '34 − 15', '34 + 15'))
k('Kenarlardan Açı Bulma', 'cos A = (b² + c² − a²) / 2bc.',
  formul('a = 7, b = 5, c = 8', 'cos A = (25 + 64 − 49)/80 = 1/2 → A = 60°'),
  'Aynı eşitlikte bu kez bilinmeyen kosinüstür.',
  ('a = 13, b = 8, c = 7 ise A kaç derecedir?', ['cos A = (64 + 49 − 169)/112 = −1/2'], '120°'),
  ('a = 5, b = 3, c = 4 ise cos A?', ['9 + 16 − 25 = 0'], '0'),
  [('cos A = 0 ise A?', '90°'), ('cos A < 0 ise A?', 'Geniş'), ('Eşkenarda cos A?', '1/2')],
  ('Paydaya a yazmak', 'Paydada açıyı oluşturan iki kenar bulunur.', '2ab', '2bc'))
k('Sinüs Teoremi', 'a / sin A = b / sin B = c / sin C.',
  uc(ac='A', bc='B', cc='C'), 'Aynı yükseklik iki farklı açıyla yazılır: c · sin B = b · sin C.',
  ('A = 30°, B = 45°, a = 6 ise b?', ['6 / (1/2) = b / (√2/2)'], '6√2'),
  ('A = 60°, C = 45°, c = 4 ise a?', ['4·√2 = a·2/√3'], '2√6'),
  [('Büyük açının karşısındaki kenar?', 'En uzun'), ('A = B ise?', 'a = b'), ('sin 90°?', '1')],
  ('Kenarları açılarla doğru orantılı sanmak', 'Orantı sinüslerledir: 30° ve 60° için 1 : √3.', '1 : 2', '1 : √3'))
def cevrel():
    s = Sek(220, 190); O = (110, 96); R = 74
    s.daire(O[0], O[1], R, 'none', '#8890b5', 1.4)
    P = [(O[0] + R * math.cos(t), O[1] + R * math.sin(t)) for t in map(math.radians, (-100, 150, 30))]
    s.cok(P, 'none'); s.kose(P, 'ABC'); s.nk(O, 'O'); s.ln(O, P[2], TURUNCU, 1.6, True); s.yz(132, 106, 'R', TURUNCU); return s.svg()
k('Çevrel Çember', 'a / sin A = 2R; R üçgenin çevrel çemberinin yarıçapıdır.',
  cevrel(), 'Aynı yayı gören çevre açılar eşittir; açılardan biri çapı gören dik üçgene taşınabilir.',
  ('a = 10, A = 30° ise R?', ['10 / (1/2) = 2R'], '10'),
  ('R = 6, B = 60° ise b?', ['12 · √3/2'], '6√3'),
  [('R = 5, A = 90°: a?', '10'), ('a = R ise sin A?', '1/2'), ('R = 4, A = 45°: a?', '4√2')],
  ('a / sin A = R', 'Oran çapa eşittir.', 'R', '2R'))
k('Sinüslü Alan', 'Alan = (1/2) · b · c · sin A.',
  uc(a='', ac='A'), 'AB üzerindeki yükseklik b · sin A’dır.',
  ('b = 8, c = 5, A = 30° ise alan?', ['½ · 40 · ½'], '10'),
  ('İki kenarı 6 ve 4, aralarındaki açı 120° olan üçgenin alanı?', ['½ · 24 · √3/2'], '6√3'),
  [('b = c = 4, A = 90°: alan?', '8'), ('En büyük alan hangi açıda?', '90°'), ('b = 10, c = 6, A = 150°?', '15')],
  ('Açı iki kenarın arasında değilken kullanmak', 'sin, verilen iki kenarın arasındaki açıya aittir.', 'başka açı', 'aradaki açı'))
k('Hangi Teorem?', 'İki kenar ve aradaki açı ya da üç kenar: kosinüs. Karşılıklı bir kenar-açı çifti: sinüs.',
  tab(['verilen', 'teorem'], ['b, c, A', 'kosinüs'], ['a, b, c', 'kosinüs'], ['A, B, a', 'sinüs'], ['a, A, b', 'sinüs']),
  'Her teorem tek bilinmeyen kalacak biçimde seçilir.',
  ('Üç kenar biliniyor, en büyük açı isteniyor. Hangisi?', ['açı yok, kenarlar var'], 'Kosinüs'),
  ('İki açı ve bir kenar biliniyor. Hangisi?', ['üçüncü açı 180°’den'], 'Sinüs'),
  [('A, B verilirse C?', '180° − A − B'), ('R isteniyorsa?', 'Sinüs'), ('İki kenar, aradaki açı?', 'Kosinüs')],
  ('Her soruda dik üçgen oranı kullanmak', 'Dik açı yoksa önce yükseklik ya da teorem gerekir.', 'sin = karşı/hipotenüs', 'teoremi kullan'))

T = K.T
def v(a, b, c, **kw): return uc(a=a, b=b, c=c, **kw)
S(T, 'ABC’de b = 3, c = 8 ve A = 60° ise a kaçtır?', 7, '9 + 64 − 24 = 49.', (5, 6, 8, 9), v('a', '3', '8', ac='60°'))
S(T, 'ABC’de b = 7, c = 8 ve A = 120° ise a kaçtır?', 13, '49 + 64 + 56 = 169.', (11, 12, 14, 15))
T.m('b = 4, c = 4√2 ve A = 45° ise a kaçtır?', '4', ['4√2', '2√2', '8', '2√5'], '16 + 32 − 32 = 16.')
T.m('Kenarları 5, 7, 8 olan üçgende 7’lik kenarın karşısındaki açı kaç derecedir?', '60°', ['30°', '45°', '90°', '120°'], 'cos = 40/80.', sekil=v('7', '5', '8'))
T.m('Kenarları 3, 5, 7 olan üçgenin en büyük açısı kaç derecedir?', '120°', ['90°', '100°', '135°', '150°'], 'cos = −15/30.')
T.m('Kenarları 4, 5, 6 olan üçgende en küçük açının kosinüsü kaçtır?', kesir(3, 4), [kesir(1, 8), kesir(9, 16), kesir(4, 5), kesir(2, 3)], '(25 + 36 − 16)/60.')
T.m('A = 30°, B = 45° ve a = 5 ise b kaçtır?', '5√2', ['5√3', '10', kesir('5√2', 2), '5√6'], 'b = 5 · (√2/2)/(1/2).')
T.m('A = 60°, B = 45° ve a = 3√3 ise b kaçtır?', '3√2', ['3', '6', '2√3', '3√6'], 'a/sin A = 6; b = 6 · √2/2.')
S(T, 'ABC’de C = 30° ve c = 9 ise çevrel çemberin yarıçapı kaçtır?', 9, '2R = 9/(1/2) = 18.', (3, 6, 12, 18))
T.m('Çevrel çember yarıçapı 4 olan üçgende A = 120° ise a kaçtır?', '4√3', ['4', '8', '2√3', '4√2'], '8 · √3/2.')
S(T, 'b = 12, c = 7 ve A = 30° olan üçgenin alanı kaçtır?', 21, '½ · 84 · ½.', (24, 36, 42, 84), v('', '12', '7', ac='30°'))
T.m('İki kenarı 8 ve 5, aralarındaki açı 120° olan üçgenin alanı kaçtır?', '10√3', ['20', '20√3', '10', '10√2'], '½ · 40 · √3/2.')
T.m('Alanı 15 olan üçgende b = 10, c = 6 ve A dar açıdır. A kaç derecedir?', '30°', ['15°', '45°', '60°', '75°'], 'sin A = 1/2.')
S(T, 'Bir paralelkenarın komşu kenarları 6 ve 10, aralarındaki açı 60°’dir. Kısa köşegen uzunluğunun karesi kaçtır?', 76, '36 + 100 − 60.', (66, 96, 136, 196))
T.m('İki gemi aynı limandan aralarında 60° açı olan yönlere gidiyor. Biri 30 km, öteki 50 km yol aldığında aralarındaki uzaklık kaç km olur?', '10√19', ['20', '70', '40', '10√34'], '900 + 2500 − 1500 = 1900.')
T.m('a² = b² + c² + bc ise A açısı kaç derecedir?', '120°', ['30°', '60°', '90°', '150°'], 'cos A = −1/2.')
T.m('ABC’de sin A : sin B : sin C = 2 : 3 : 4 ve çevre 36 ise en uzun kenar kaçtır?', '16', ['8', '12', '18', '20'], 'Kenarlar 8, 12, 16.')
T.o(('Bir ABC üçgeni için', 'a² > b² + c² ise A geniş açıdır.', 'sin A = sin(B + C) olur.', 'a/sin A = R olur.'), {1, 2}, '2R’ye eşittir.')
S(T, 'b = 2x, c = 3x, A = 60° ve a = √63 ise x kaçtır?', 3, '7x² = 63.', (2, 4, 6, 9))
T.m('Bir üçgenin kenarları 6, 6 ve 6√3’tür. Tepe açısı kaç derecedir?', '120°', ['30°', '60°', '90°', '150°'], 'cos = −1/2.')
T.acik_uclu('ABC üçgeninde AB = 5, AC = 8 ve m(BAC) = 60°’dir.', [('BC uzunluğunu bul.', 4), ('Üçgenin alanını bul.', 3), ('Çevrel çember yarıçapını bul.', 3)],
  'a) 25 + 64 − 40 = 49 → 7.<br>b) ½ · 40 · √3/2 = 10√3.<br>c) 2R = 7/(√3/2) → R = 7√3/3.', v('', '8', '5', ac='60°'))
T.acik_uclu('Bir gözlemci A ve B noktalarından nehrin karşısındaki C ağacına bakıyor: AB = 60 m, m(A) = 75°, m(B) = 45°.', [('C açısını bul.', 2), ('AC uzaklığını bul.', 5), ('Hangi teoremi kullandığını ve nedenini yaz.', 3)],
  'a) 60°.<br>b) 60/sin 60° = AC/sin 45° → AC = 20√6 m.<br>c) Sinüs: karşılıklı bir kenar–açı çifti biliniyor.')
K.bitir('Dik olmayan üçgenlerde de kenar ve açı hesabı yapılabilir. Kosinüs ve sinüs teoremlerini, çevrel çember bağıntısını, sinüslü alanı ve hangisinin ne zaman kullanılacağını anlatıyorum.', 'Dik üçgende trigonometri, Pisagor, alan.', 'a² = b² + c² − 2bc·cos A', 'sinus ve kosinus teoremi')
