K = Konu(10, 'analitik-nokta', 'Noktalar Arası Uzaklık ve Bölme', ['Koordinat düzlemi', 'İki nokta arası', 'Orta nokta', 'Oranla bölme', 'Ağırlık merkezi', 'Simetri', 'Geometri problemleri'], 291, 1015,
         testalt=['Uzaklık', 'Orta nokta', 'Oranla bölme', 'Ağırlık merkezi', 'Simetri', 'Problemler'])
k = K.kutu
def nk(P, ad, x0=-5, x1=5, y0=-4, y1=5, b=17, seg=()):
    g = G(x0, x1, y0, y1, b=b)
    for p, q in seg: g.cizgi(g.X(p[0]), g.Y(p[1]), g.X(q[0]), g.Y(q[1]), MAVI, 2.2)
    for p, a in zip(P, ad):
        g.daire(g.X(p[0]), g.Y(p[1]), 3.6, LACIVERT, LACIVERT, 1); g.yazi_px(g.X(p[0]) + 7, g.Y(p[1]) - 6, a, LACIVERT, 12.5, 'start')
    g.ex(x1 - 1, 'ga'); g.ey(y1 - 1, 'sa'); return g.svg()
k('Koordinat Düzlemi', 'Her nokta (x, y) ikilisiyle gösterilir: x yatay, y dikey konumdur.',
  nk([(3, 2), (-2, 3), (-3, -2), (2, -3)], 'ABCD'), 'İki dik sayı doğrusu her noktaya tek bir adres verir.',
  ('(−4, 5) noktası hangi bölgededir?', ['x < 0, y > 0'], 'II.'),
  ('P(a − 2, 3) y ekseni üzerindeyse a?', ['a − 2 = 0'], '2'),
  [('(0, −7) nerede?', 'y ekseni'), ('(5, −1) bölgesi?', 'IV.'), ('(3, 4)’ün x eksenine uzaklığı?', '4')],
  ('(2, 5) ile (5, 2) aynı', 'Sıra önemlidir.', 'aynı', 'farklı'))
k('İki Nokta Arası Uzaklık', '|AB| = √((x₂ − x₁)² + (y₂ − y₁)²).',
  nk([(-2, -1), (2, 2)], 'AB', seg=[((-2, -1), (2, 2)), ((-2, -1), (2, -1)), ((2, -1), (2, 2))]),
  'Farklar bir dik üçgenin dik kenarlarıdır; Pisagor bağıntısı uzaklığı verir.',
  ('A(−2, −1), B(2, 2) arası?', ['√(16 + 9)'], '5'),
  ('(1, 7) ile (1, −2) arası?', ['yalnız y farkı'], '9'),
  [('(0, 0) ile (6, 8)?', '10'), ('(2, 3) ile (7, 15)?', '13'), ('(−1, 4) ile (3, 4)?', '4')],
  ('Farkları toplamak', 'Kareler toplamının karekökü alınır.', '4 + 3', '√(16 + 9)'))
k('Orta Nokta', 'M = ((x₁ + x₂)/2, (y₁ + y₂)/2).',
  formul('A(1, 3), B(7, −5)', 'M(4, −1)'), 'Orta nokta iki koordinatın da ortalamasıdır.',
  ('A(−4, 2), B(6, 10) orta noktası?', ['(2/2, 12/2)'], '(1, 6)'),
  ('M(3, 1) orta nokta, A(1, 5) ise B?', ['B = 2M − A'], '(5, −3)'),
  [('(0, 0) ve (8, 4) ortası?', '(4, 2)'), ('(−3, 3) ve (3, −3)?', '(0, 0)'), ('(5, 5) ve (5, 9)?', '(5, 7)')],
  ('Orta noktada farkı ikiye bölmek', 'Koordinatlar toplanır.', '(x₂ − x₁)/2', '(x₁ + x₂)/2'))
k('Doğru Parçasını Oranla Bölme', '|AP| : |PB| = m : n ise P = A + m/(m + n) · (B − A).',
  nk([(-4, -2), (-1, 0), (5, 4)], 'APB', -5, 6, -3, 5, 17, seg=[((-4, -2), (5, 4))]),
  'x ve y farkları aynı oranda bölünür.',
  ('A(−4, −2), B(5, 4), AP : PB = 1 : 2 ise P?', ['farklar 9 ve 6; üçte biri'], '(−1, 0)'),
  ('A(0, 0), B(10, 15), AP : PB = 3 : 2?', ['5’te 3’ü'], '(6, 9)'),
  [('AP : PB = 1 : 1 ise P?', 'Orta nokta'), ('A(2), B(14), 1 : 3 (sayı doğrusu)?', '5'), ('AB’nin 3 : 4 oranında AP kaçta kaçı?', '3/7')],
  ('m : n için m/n ile çarpmak', 'Parça oranı m/(m + n)’dir.', '1/2', '1/3'))
k('Ağırlık Merkezi', 'G = köşelerin koordinat ortalaması.',
  formul('A(0, 0), B(6, 0), C(3, 9)', 'G(3, 3)'), 'Ağırlık merkezi kenarortayı köşeden 2 : 1 oranında böler.',
  ('(1, 2), (4, −1), (7, 8) üçgeninin ağırlık merkezi?', ['(12/3, 9/3)'], '(4, 3)'),
  ('G(2, 2), A(0, 0), B(3, 4) ise C?', ['3G − A − B'], '(3, 2)'),
  [('(0,0), (3,0), (0,6) için G?', '(1, 2)'), ('G, kenarortayın kaçta kaçında (köşeden)?', '2/3'), ('Köşe sayısına ne bölünür?', '3')],
  ('İkiye bölmek', 'Üç köşe olduğundan 3’e bölünür.', '/2', '/3'))
k('Simetri', 'x eksenine göre (x, −y); y eksenine göre (−x, y); orijine göre (−x, −y); y = x’e göre (y, x).',
  nk([(2, 3), (-2, 3), (2, -3), (-2, -3)], ['P', 'Q', 'R', 'S']), 'Simetri uzaklığı koruyup yönü değiştirir.',
  ('(5, −2)’nin y eksenine göre simetriği?', ['x işareti değişir'], '(−5, −2)'),
  ('(3, 7)’nin y = x’e göre simetriği?', ['yer değiştirir'], '(7, 3)'),
  [('(4, 1) orijine göre?', '(−4, −1)'), ('(−6, 2) x eksenine göre?', '(−6, −2)'), ('(a, a)’nın y = x simetriği?', 'Kendisi')],
  ('x eksenine göre x işaretini değiştirmek', 'x eksenine göre y değişir.', '(−x, y)', '(x, −y)'))
k('Geometri Problemleri', 'Uzunlukları uzaklık formülüyle bulup üçgenin türü, çevre ve alan incelenir.',
  tab(['kontrol', 'koşul'], ['ikizkenar', 'iki uzunluk eşit'], ['dik', 'a² + b² = c²'], ['eşkenar', 'üçü eşit']),
  'Koordinatlar geometriyi hesaba dönüştürür.',
  ('(0,0), (4,0), (0,3) çevresi?', ['4 + 3 + 5'], '12'),
  ('(1,1), (5,1), (5,4) alanı?', ['4 · 3 / 2'], '6'),
  [('Eksenlere paralel kenar uzunluğu?', 'Koordinat farkı'), ('(0,0),(2,0),(1,1) türü?', 'İkizkenar dik'), ('Merkez (1,2), nokta (4,6): yarıçap?', '5')],
  ('Uzunluk yerine kareleri toplamak', 'Çevre için karekök alınır.', '16 + 9 + 25', '4 + 3 + 5'))

T = K.T
def pt(a, b): return f'({a}, {b})'.replace('-', '−')
T.m('P(−3, 8) noktası hangi bölgededir?', 'II. bölge', ['I. bölge', 'III. bölge', 'IV. bölge', 'x ekseni'], 'x &lt; 0, y &gt; 0.')
S(T, 'A(−1, 2) ve B(5, 10) noktaları arasındaki uzaklık kaç birimdir?', 10, '√(36 + 64).', (8, 12, 14, 100))
T.m('(2, −3) ile (6, 1) noktaları arasındaki uzaklık kaçtır?', '4√2', ['8', '4', '2√2', '16'], '√32.')
S(T, 'A(a, 1) ile B(2, 4) arası 5 birimdir ve a &gt; 2. a kaçtır?', 6, '(a − 2)² = 16.', (4, 5, 7, 8))
T.m('A(3, −4) ile B(−7, 2) noktalarını birleştiren parçanın orta noktası hangisidir?', '(−2, −1)', ['(−5, 3)', '(5, −3)', '(−4, −2)', '(2, 1)'], 'Ortalamalar.')
T.m('M(4, −2) orta nokta ve A(1, 3) ise B noktası hangisidir?', '(7, −7)', ['(5, 1)', '(3, −5)', '(−2, 8)', '(8, −4)'], '2M − A.')
T.m('A(−2, 1), B(10, 7). AP : PB = 1 : 2 olan P noktası hangisidir?', '(2, 3)', ['(4, 4)', '(6, 5)', '(3, 2)', '(0, 2)'], 'Farkların üçte biri.')
T.m('A(1, 1), B(11, 16). AP : PB = 3 : 2 olan P noktası hangisidir?', '(7, 10)', ['(5, 7)', '(9, 13)', '(4, 6)', '(6, 9)'], 'Farkların 3/5’i.')
T.m('Köşeleri (2, 1), (8, 3) ve (5, 11) olan üçgenin ağırlık merkezi hangisidir?', '(5, 5)', ['(5, 6)', '(15, 15)', '(4, 5)', '(6, 4)'], 'Ortalamalar.')
T.m('(−4, 9) noktasının orijine göre simetriği hangisidir?', '(4, −9)', ['(4, 9)', '(−4, −9)', '(9, −4)', '(−9, 4)'], 'İki işaret değişir.')
T.m('(6, −1) noktasının y = x doğrusuna göre simetriği hangisidir?', '(−1, 6)', ['(1, −6)', '(−6, 1)', '(6, 1)', '(−6, −1)'], 'Yer değişir.')
S(T, '(3, 4) noktasının orijine uzaklığı kaç birimdir?', 5, '√25.', (3, 4, 7, 25))
S(T, 'Köşeleri (1, 2), (7, 2) ve (7, 10) olan üçgenin çevresi kaçtır?', 24, '6 + 8 + 10.', (14, 20, 28, 48))
S(T, 'Köşeleri (−2, −1), (4, −1) ve (1, 5) olan üçgenin alanı kaç birimkaredir?', 18, '6 · 6 / 2.', (12, 24, 30, 36))
T.m('A(0, 0), B(4, 0), C(2, 2√3) üçgeni için hangisi doğrudur?', 'Eşkenardır.', ['Dik üçgendir.', 'Yalnız ikizkenardır.', 'Çeşitkenardır.', 'Geniş açılıdır.'], 'Üç kenar 4.')
ng = nk([(-3, 1), (3, 3)], 'KL', seg=[((-3, 1), (3, 3))])
T.m('Grafikteki KL parçasının orta noktası hangisidir?', '(0, 2)', ['(0, 4)', '(3, 1)', '(−3, 2)', '(2, 0)'], 'Ortalamalar.', sekil=ng)
S(T, 'Grafikteki |KL|² değeri kaçtır?', 40, '36 + 4.', (8, 32, 36, 64), ng)
S(T, 'Merkezi (2, −1) olan çember (6, 2) noktasından geçiyor. Yarıçap kaçtır?', 5, '√(16 + 9).', (3, 4, 7, 25))
T.o(('A(1, 1), B(5, 1), C(1, 4) için', 'A açısı diktir.', '|BC| = 5’tir.', 'Alan 12 birimkaredir.'), {1, 2}, 'Alan 6’dır.')
S(T, 'x ekseni üzerindeki P noktası A(1, 2) ve B(7, 4) noktalarına eşit uzaklıktadır. P’nin apsisi kaçtır?', 5, '(x−1)² + 4 = (x−7)² + 16.', (3, 4, 6, 8))
T.acik_uclu('A(−2, 3), B(4, −5) noktaları veriliyor.', [('|AB| uzunluğunu bul.', 4), ('AB’nin orta noktasını bul.', 3), ('A’nın orta noktaya göre simetriğini yaz.', 3)],
  'a) √(36 + 64) = 10.<br>b) (1, −1).<br>c) B(4, −5).')
T.acik_uclu('Köşeleri A(1, 1), B(7, 1), C(4, 7) olan ABC üçgeni veriliyor.', [('Kenar uzunluklarını bul ve üçgenin türünü söyle.', 4), ('Ağırlık merkezini bul.', 3), ('Alanını hesapla.', 3)],
  'a) 6, √45, √45: ikizkenar.<br>b) (4, 3).<br>c) 6 · 6/2 = 18.')
K.bitir('Koordinat düzleminde iki nokta arasındaki uzaklık Pisagor’dan gelir. Orta nokta, oranla bölme, ağırlık merkezi, simetri ve üçgen problemlerini anlatıyorum.', 'Koordinat düzlemi, Pisagor, oran.', '|AB| = √(Δx² + Δy²)', 'iki nokta arasi uzaklik')
