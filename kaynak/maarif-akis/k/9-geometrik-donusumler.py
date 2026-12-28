K = Konu(9, 'geometrik-donusumler', 'Geometrik Dönüşümler', ['Öteleme', 'x eksenine yansıma', 'y eksenine yansıma', 'Doğruya yansıma', 'Dönme', 'Bileşke', 'Korunan özellikler'], 81, 908,
         testalt=['Öteleme', 'Eksene yansıma', 'Doğruya yansıma', 'Dönme', 'Bileşke', 'Korunan özellikler'])
k = K.kutu
def duz(sekiller, x0=-6, x1=6, y0=-4, y1=5, b=17, dog=()):
    g = G(x0, x1, y0, y1, b=b)
    for a, c in dog: g.parca(a, c, '#8890b5', 1.6, True)
    for P, renk, dolgu, ad in sekiller:
        g.g.append('<polygon points="' + ' '.join(f'{g.X(x)},{g.Y(y)}' for x, y in P) + f'" fill="{dolgu}" fill-opacity=".75" stroke="{renk}" stroke-width="2"/>')
        if ad: g.yazi(sum(p[0] for p in P) / len(P), sum(p[1] for p in P) / len(P), ad, LACIVERT, 12.5, dy=4)
    g.ex(x1 - 1, 'ga'); g.ey(y1 - 1, 'sa'); return g.svg()
def S_(P, renk=MAVI, ad='', dolgu=DOLGU): return (P, renk, dolgu, ad)
def T_(P, ad=''): return (P, TURUNCU, '#ffe6c7', ad)
U = [(1, 1), (4, 1), (1, 3)]
def nok(p): return f'({ond(p[0])}, {ond(p[1])})'
k('Öteleme', 'Her noktayı aynı yönde, aynı uzaklıkta kaydırır: (x, y) → (x + a, y + b).',
  duz([S_(U, ad='A'), T_([(x - 5, y - 4) for x, y in U], 'A′')]) + liste_('5 sola, 4 aşağı'),
  'Bütün noktalar birlikte kaydığı için şeklin biçimi ve duruşu değişmez.',
  ('A(2, −1) noktası 3 sağa, 4 yukarı ötelenirse nereye gelir?', ['(2 + 3, −1 + 4)'], '(5, 3)'),
  ('B(0, 5) noktası (−2, 1)’e hangi öteleme ile gider?', ['x: −2, y: −4'], '2 sola, 4 aşağı'),
  [('(1, 1) 2 sola ötelenirse?', '(−1, 1)'), ('(−3, 0) 5 yukarı ötelenirse?', '(−3, 5)'), ('Ötelemede alan değişir mi?', 'Hayır')],
  ('Sola öteleme y’yi mi değiştirir?', 'Yatay hareket yalnız x’i değiştirir.', '(x, y − a)', '(x − a, y)'))
k('Eksenlere Yansıma', 'x eksenine yansıma: (x, y) → (x, −y). y eksenine yansıma: (x, y) → (−x, y).',
  duz([S_(U, ad='A'), T_([(x, -y) for x, y in U], 'x'), (([(-x, y) for x, y in U]), '#2e8b57', '#d8f0e2', 'y')]),
  'Yansıma doğrusu ayna gibidir: nokta ile görüntüsü doğruya dik ve eşit uzaklıktadır.',
  ('P(3, −5) noktasının x eksenine göre yansıması nedir?', ['y işaret değiştirir'], '(3, 5)'),
  ('P(3, −5) noktasının y eksenine göre yansıması nedir?', ['x işaret değiştirir'], '(−3, −5)'),
  [('(−2, 4) x eksenine yansıması?', '(−2, −4)'), ('(6, 1) y eksenine yansıması?', '(−6, 1)'), ('x ekseni üzerindeki nokta x’e yansıyınca?', 'Değişmez')],
  ('x eksenine yansıma x’i mi değiştirir?', 'Eksenin adı, sabit kalan koordinattır.', '(−x, y)', '(x, −y)'))
k('y = x Doğrusuna ve Orijine Yansıma', 'y = x doğrusuna yansıma: (x, y) → (y, x). Orijine göre yansıma: (x, y) → (−x, −y).',
  duz([S_([(2, -1), (5, -1), (2, -3)], ad='A'), T_([(-1, 2), (-1, 5), (-3, 2)], 'A′')], -5, 6, -4, 6, 16, dog=[((-4, -4), (5.5, 5.5))]),
  'y = x doğrusunda x ile y’nin rolleri yer değiştirir.',
  ('K(4, −2) noktasının y = x doğrusuna göre yansıması nedir?', ['koordinatlar yer değiştirir'], '(−2, 4)'),
  ('K(4, −2) noktasının orijine göre yansıması nedir?', ['ikisi de işaret değiştirir'], '(−4, 2)'),
  [('(0, 7) y = x’e yansıması?', '(7, 0)'), ('(3, 3) y = x’e yansıması?', '(3, 3)'), ('(−1, −6) orijine yansıması?', '(1, 6)')],
  ('y = x yansımasında işaret değişir mi?', 'Yalnız koordinatlar yer değiştirir.', '(−y, −x)', '(y, x)'))
k('Orijin Etrafında Dönme', 'Saat yönünün tersine 90°: (x, y) → (−y, x). 180°: (x, y) → (−x, −y). 270°: (x, y) → (y, −x).',
  duz([S_(U, ad='A'), T_([(-y, x) for x, y in U], '90°')], -5, 5, -2, 5),
  'Dönmede her noktanın merkeze uzaklığı korunur, yalnız yönü döner.',
  ('M(3, 1) noktası orijin etrafında saat yönünün tersine 90° döndürülürse?', ['(−y, x)'], '(−1, 3)'),
  ('M(3, 1) saat yönünde 90° döndürülürse?', ['270° ters yön: (y, −x)'], '(1, −3)'),
  [('(2, 5) 180° döndürülürse?', '(−2, −5)'), ('(4, 0) ters yönde 90°?', '(0, 4)'), ('360° dönme noktayı değiştirir mi?', 'Hayır')],
  ('90° ile 270° aynı mı?', 'Dönüş yönü sonucu değiştirir.', 'Aynı', 'Farklı'))
k('Dönüşümlerin Bileşkesi', 'Dönüşümler sırayla uygulanır; sıra değişirse sonuç değişebilir.',
  tab(['A(1, 2)', '1. adım', '2. adım'], ['önce 3 sağa, sonra y’ye yansıt', '(4, 2)', '(−4, 2)'], ['önce y’ye yansıt, sonra 3 sağa', '(−1, 2)', '(2, 2)']),
  'İkinci dönüşüm, birincinin bıraktığı yeni konuma uygulanır.',
  ('P(2, 3) x eksenine yansıtılıp 4 sola ötelenirse?', ['(2, −3) → (−2, −3)'], '(−2, −3)'),
  ('P(2, 3) önce x, sonra y eksenine yansıtılırsa?', ['(2, −3) → (−2, −3)'], 'Orijine yansıma'),
  [('(1, 1) 2 yukarı, sonra 180°?', '(−1, −3)'), ('(5, 0) y = x, sonra x’e yansıma?', '(0, −5)'), ('İki kez aynı eksene yansıma?', 'Başlangıca döner')],
  ('Sıra hiç önemli değil mi?', 'Öteleme ve yansımada sıra çoğu zaman sonucu değiştirir.', 'Önemsiz', 'Önemli olabilir'))
k('Korunan Özellikler', 'Öteleme, yansıma ve dönme uzunluğu, açıyı ve alanı korur; görüntü ilk şekle eştir. Yansıma yönü (saat sırasını) tersine çevirir.',
  tab(['dönüşüm', 'uzunluk', 'açı', 'yön'], ['öteleme', '✓', '✓', '✓'], ['dönme', '✓', '✓', '✓'], ['yansıma', '✓', '✓', '✗']),
  'Bu dönüşümler noktalar arasındaki uzaklıkları değiştirmez.',
  ('Alanı 12 br² olan üçgen 90° döndürülürse görüntüsünün alanı kaçtır?', ['alan korunur'], '12 br²'),
  ('Bir kenarı 7 cm olan karenin yansımasının çevresi kaçtır?', ['4 · 7'], '28 cm'),
  [('Ötelemede açı değişir mi?', 'Hayır'), ('Yansımada uzunluk korunur mu?', 'Evet'), ('Dönmede şekil büyür mü?', 'Hayır')],
  ('Yansıyan şekil her zaman ötelemeyle elde edilir mi?', 'Yansıma yönü tersine çevirir.', 'Evet', 'Hayır'))

T = K.T
def nk_(metin, d, yanlis, coz): T.m(metin, d, yanlis, coz)
nk_('A(−3, 4) noktası 5 birim sağa ve 6 birim aşağı ötelenirse hangi noktaya gelir?', '(2, −2)', ['(−8, 10)', '(2, 10)', '(−8, −2)', '(3, −1)'], '(−3 + 5, 4 − 6).')
nk_('B(5, −2) noktası hangi noktadan 3 sola, 4 yukarı öteleme ile elde edilmiştir?', '(8, −6)', ['(2, 2)', '(8, 2)', '(2, −6)', '(9, −5)'], 'Ters öteleme uygulanır.')
nk_('C(−7, −1) noktasının x eksenine göre yansıması hangisidir?', '(−7, 1)', ['(7, −1)', '(7, 1)', '(−1, −7)', '(1, 7)'], 'y işaret değiştirir.')
nk_('D(4, 9) noktasının y eksenine göre yansıması hangisidir?', '(−4, 9)', ['(4, −9)', '(−4, −9)', '(9, 4)', '(−9, −4)'], 'x işaret değiştirir.')
nk_('E(6, −5) noktasının y = x doğrusuna göre yansıması hangisidir?', '(−5, 6)', ['(5, −6)', '(−6, 5)', '(−6, −5)', '(6, 5)'], 'Koordinatlar yer değiştirir.')
nk_('F(2, −8) noktası orijin etrafında 180° döndürülürse hangi nokta elde edilir?', '(−2, 8)', ['(8, 2)', '(−8, −2)', '(−2, −8)', '(2, 8)'], '(−x, −y).')
nk_('G(5, 2) noktası orijin etrafında saat yönünün tersine 90° döndürülürse hangi nokta elde edilir?', '(−2, 5)', ['(2, −5)', '(−5, −2)', '(2, 5)', '(−5, 2)'], '(−y, x).')
nk_('H(1, 3) noktası x eksenine yansıtılıp ardından 2 sola ötelenirse hangi nokta elde edilir?', '(−1, −3)', ['(3, −3)', '(−3, 3)', '(1, −5)', '(−1, 3)'], '(1, −3) → (−1, −3).')
nk_('K(−2, 6) noktası y eksenine, sonra x eksenine yansıtılırsa hangi nokta elde edilir?', '(2, −6)', ['(−2, −6)', '(2, 6)', '(6, −2)', '(−6, 2)'], '(2, 6) → (2, −6).')
S(T, 'L(a, 3) noktasının y eksenine göre yansıması (7, b) ise a + b kaçtır?', -4, 'a = −7, b = 3.', (10, 4, -10, 7), yaz=ond)
S(T, 'M(2a, 5) noktası 3 birim sağa ötelenince (11, c) oluyorsa a + c kaçtır?', 9, '2a + 3 = 11, a = 4, c = 5.', (8, 10, 13, 7))
nk_('Şekilde A üçgeninin görüntüsü B üçgenidir. Uygulanan dönüşüm hangisi olabilir?', 'y eksenine yansıma', ['x eksenine yansıma', '5 birim sola öteleme', 'orijine göre yansıma', 'y = x doğrusuna yansıma'], 'x koordinatları işaret değiştirmiştir.') if False else None
T.m('Şekilde A üçgeninin görüntüsü B üçgenidir. Uygulanan dönüşüm aşağıdakilerden hangisi olabilir?', 'y eksenine yansıma', ['x eksenine yansıma', '5 birim sola öteleme', 'Orijine göre yansıma', '180° dönme'], 'x koordinatları işaret değiştirmiştir.', sekil=duz([S_(U, ad='A'), T_([(-x, y) for x, y in U], 'B')], -5, 5, -2, 4, 15))
T.m('Aşağıdaki dönüşümlerden hangisi bir şeklin köşelerinin dönüş yönünü tersine çevirir?', 'Yansıma', ['Öteleme', '90° dönme', '180° dönme', 'İki ardışık öteleme'], 'Yalnız yansıma yönü çevirir.')
S(T, 'Köşeleri (0, 0), (6, 0), (0, 4) olan üçgen 5 birim ötelenip y eksenine yansıtılıyor. Son şeklin alanı kaç br²’dir?', 12, 'Alan korunur.', (10, 17, 24, 60))
S(T, 'N(3, 4) noktası orijin etrafında 270° döndürülüyor. Görüntünün orijine uzaklığı kaç birimdir?', 5, 'Uzaklık korunur: √25.', (3, 4, 7, 25))
S(T, 'P(−1, 2) noktası ile x eksenine göre yansıması arasındaki uzaklık kaç birimdir?', 4, '2 · |y|.', (2, 1, 3, 6))
T.o(('Bir ABC üçgeni ötelenerek A′B′C′ üçgeni elde ediliyor. Buna göre', '|AB| = |A′B′| olur.', 'İki üçgen eştir.', 'AA′ = BB′ olur.'), {1, 2, 3}, 'Bütün noktalar aynı miktarda kayar.')
S(T, 'Q(k, 2) noktasının y = x doğrusuna göre yansıması kendisine eşitse k kaçtır?', 2, 'k = 2.', (0, -2, 4, 1), yaz=ond)
nk_('Ekranda bir simge (1, 1) noktasındadır. “3 sağa git, orijin etrafında 180° dön” komutlarından sonra nerede olur?', '(−4, −1)', ['(4, 1)', '(−2, −1)', '(2, −1)', '(−4, 1)'], '(4, 1) → (−4, −1).')
nk_('R(x, y) noktasını (y, −x) noktasına götüren dönüşüm hangisidir?', 'Saat yönünde 90° dönme', ['Saat yönünün tersine 90° dönme', '180° dönme', 'y = x doğrusuna yansıma', 'x eksenine yansıma'], '270° ters yön = 90° saat yönü.')
T.acik_uclu('Köşeleri A(1, 1), B(4, 1), C(4, 3) olan üçgen veriliyor.', [('x eksenine yansımasının köşelerini yaz.', 3), ('Yansımayı 5 birim sola ötele; köşeleri yaz.', 3), ('Son üçgenin alanını bul ve ilk üçgenle karşılaştır.', 4)],
  'a) (1, −1), (4, −1), (4, −3).<br>b) (−4, −1), (−1, −1), (−1, −3).<br>c) 3 br²; eşittir, dönüşümler alanı korur.')
T.acik_uclu('P(3, 1) noktası veriliyor.', [('Orijin etrafında ters yönde 90° döndür.', 3), ('Sonucu y eksenine yansıt.', 3), ('P’yi aynı sonuca tek dönüşümle götüren kuralı yaz.', 4)],
  'a) (−1, 3).<br>b) (1, 3).<br>c) y = x doğrusuna yansıma: (x, y) → (y, x).')
K.bitir('Öteleme, yansıma ve dönme bir şekli taşır ama ölçülerini bozmaz. Koordinat düzleminde her dönüşümün kuralını, sırasının önemini ve neyin korunduğunu anlatıyorum.', 'Koordinat sisteminde nokta gösterme, açı ve doğru bilgisi.', '(x, y) → (−y, x)', 'geometrik donusumler')
