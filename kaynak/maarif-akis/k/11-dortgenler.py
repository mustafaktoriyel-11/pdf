K = Konu(11, 'dortgenler', 'Dörtgenler', ['İç ve dış açılar', 'Köşegenler', 'Açıortaylar', 'Dik köşegenler', 'Orta noktalar', 'Alan', 'Çevre ve eşitsizlik'], 341, 1102,
         testalt=['Açılar', 'Açıortay', 'Köşegen', 'Orta nokta', 'Alan', 'Kenar ilişkileri'])
k = K.kutu
P0 = [(60, 20), (20, 110), (190, 125), (165, 35)]
def dg(P=P0, ac=('', '', '', ''), ks=('', '', '', ''), kos=False, orta=False, w=240, h=150, adlar=('A', 'B', 'C', 'D')):
    s = Sek(w, h); s.cok(P); s.kose(P, adlar); g = (sum(p[0] for p in P) / 4, sum(p[1] for p in P) / 4)
    for i in range(4):
        if ac[i]: s.aci(P[i], P[i - 1], P[(i + 1) % 4], ac[i], 13)
        if ks[i]: s.kenar(P[i], P[(i + 1) % 4], ks[i], g)
    if kos: s.ln(P[0], P[2], TURUNCU, 1.6); s.ln(P[1], P[3], TURUNCU, 1.6)
    if orta:
        M = [orta_(P[i], P[(i + 1) % 4]) for i in range(4)]; s.cok(M, 'none', TURUNCU)
        for p in M: s.nk(p)
    return s.svg()
k('Dörtgende Açılar', 'İç açıların toplamı 360°, dış açıların toplamı 360°’dir.',
  dg(ac=('α', 'β', 'γ', 'δ')), 'Bir köşegen dörtgeni iki üçgene ayırır: 2 · 180°.',
  ('Üç açısı 80°, 95°, 110° olan dörtgenin dördüncü açısı?', ['360 − 285'], '75°'),
  ('Açıları x, 2x, 3x, 4x ise en büyük açı?', ['10x = 360'], '144°'),
  [('Dört açısı eşitse her biri?', '90°'), ('Dış açılar toplamı?', '360°'), ('Üç açı 90° ise dördüncü?', '90°')],
  ('Dörtgende 180° kullanmak', '180° üçgen içindir.', '180', '360'))
k('Köşegenler', 'Dışbükey dörtgenin 2 köşegeni vardır ve dörtgenin içinde kesişir.',
  dg(kos=True), 'Komşu olmayan köşeler iki çifttir.',
  ('Köşegen AC, dörtgeni kaç üçgene ayırır?', ['ABC ve ACD'], '2'),
  ('İki köşegen birlikte kaç küçük üçgen oluşturur?', ['kesişim noktası çevresinde'], '4'),
  [('A köşesinin karşısı?', 'C'), ('Kare köşegenleri eşit mi?', 'Evet'), ('Üçgenin köşegeni var mı?', 'Yok')],
  ('Kenarı köşegen saymak', 'Köşegen komşu olmayan köşeleri birleştirir.', 'AB', 'AC'))
k('Açıortayların Açısı', 'Komşu iki açıortayın yaptığı açı, öteki iki açının toplamının yarısıdır; karşılıklı açıortaylar için farkın yarısı kullanılır.',
  formul('A ve B açıortayları E’de kesişirse', 'm(AEB) = (C + D)/2'),
  'ABE üçgeninde açı = 180 − (A + B)/2 ve A + B = 360 − (C + D).',
  ('C = 80°, D = 120° ise m(AEB)?', ['200/2'], '100°'),
  ('m(AEB) = 75° ise C + D?', ['2 · 75'], '150°'),
  [('C = D = 90° ise?', '90°'), ('C + D = 180° ise?', '90°'), ('AEB = 110° ise A + B?', '140°')],
  ('A ve B’yi kullanıp ikiye bölmek', 'Açıortayı çizilmeyen köşeler toplanır.', '(A + B)/2', '(C + D)/2'))
def dik():
    s = Sek(220, 164); A, B, C, D = (100, 24), (22, 80), (100, 144), (190, 80)
    s.cok([A, B, C, D]); s.ln(A, C, TURUNCU, 1.6); s.ln(B, D, TURUNCU, 1.6); s.dikaci((100, 80), D, C, 9, TURUNCU); s.kose([A, B, C, D], ('A', 'B', 'C', 'D')); return s.svg()
k('Köşegenleri Dik Dörtgen', 'AC ⊥ BD ise |AB|² + |CD|² = |AD|² + |BC|² ve alan = |AC| · |BD| / 2.',
  dik(), 'Dört dik üçgende Pisagor yazılınca iki toplam aynı dört kareden oluşur.',
  ('AB = 5, BC = 6, CD = 7 ise AD²?', ['25 + 49 − 36'], '38'),
  ('Dik köşegenler 8 ve 11 ise alan?', ['8 · 11 / 2'], '44'),
  [('Köşegenler 6, 6 ve dik: alan?', '18'), ('Deltoidde köşegenler?', 'Dik'), ('2² + 9² = 6² + x²: x?', '7')],
  ('Komşu kenar karelerini toplamak', 'Karşılıklı kenarlar toplanır.', 'AB² + BC²', 'AB² + CD²'))
k('Orta Noktalar', 'Kenar orta noktaları birleşince paralelkenar oluşur; çevresi köşegenler toplamı, alanı dörtgenin yarısıdır.',
  dg(orta=True, kos=True), 'Her kenarı bir üçgenin orta tabanıdır: köşegene paralel ve yarısı.',
  ('Köşegenleri 10 ve 14 olan dörtgenin orta dörtgeninin çevresi?', ['10 + 14'], '24'),
  ('Alanı 60 olan dörtgenin orta dörtgeninin alanı?', ['60/2'], '30'),
  [('Köşegenler dikse orta dörtgen?', 'Dikdörtgen'), ('Köşegenler eşitse?', 'Eşkenar dörtgen'), ('Hem eşit hem dikse?', 'Kare')],
  ('Orta dörtgeni hep kare sanmak', 'Genel dörtgende yalnız paralelkenardır.', 'kare', 'paralelkenar'))
k('Alan', 'Köşegenleri e, f ve aralarındaki açı α olan dışbükey dörtgende Alan = (e · f · sin α)/2.',
  formul('e = 8, f = 10, α = 30°', 'Alan = 20'), 'Dört küçük üçgenin sinüslü alanları toplanır.',
  ('e = 12, f = 7, α = 90° ise alan?', ['12 · 7/2'], '42'),
  ('e = 6, f = 8, α = 150° ise alan?', ['sin 150° = 1/2'], '12'),
  [('En büyük alan hangi α?', '90°'), ('Köşegen bir dörtgeni bölünce alanlar?', 'Toplanır'), ('e = f = 4, α = 90°?', '8')],
  ('1/2’yi unutmak', 'Formülde yarım vardır.', 'e·f·sin α', 'e·f·sin α / 2'))
k('Kenar İlişkileri', 'Her kenar öteki üçünün toplamından küçüktür; köşegen, komşu kenarlarla üçgen eşitsizliğine uyar.',
  dg(kos=False, ks=('a', 'b', 'c', 'd')), 'İki nokta arasında en kısa yol doğru parçasıdır.',
  ('Üç kenarı 2, 3, 4 olan dörtgende dördüncü tam sayı kenar en çok?', ['x < 9'], '8'),
  ('AB = 3, BC = 4 ise AC tam sayı en çok?', ['1 < AC < 7'], '6'),
  [('1, 2, 3, 10 ile dörtgen?', 'Olmaz'), ('Dört kenar 5 olabilir mi?', 'Evet'), ('Köşegen toplamı çevreden küçük mü?', 'Evet')],
  ('Eşit olunca da dörtgen saymak', 'Eşitlikte şekil düzleşir.', 'x ≤ 9', 'x < 9'))

T = K.T
def ac(v): return f'{v}°'
def A_(metin, d, yan, coz, sekil=''): T.m(metin, ac(d), [ac(y) for y in yan], coz, sekil=sekil)
A_('ABCD dörtgeninde A = 70°, B = 105° ve C = 85° ise D açısı kaç derecedir?', 100, [90, 95, 110, 120], '360 − 260.')
A_('Dörtgenin açıları 2, 3, 3 ve 4 sayılarıyla orantılıdır. En küçük açı kaç derecedir?', 60, [30, 45, 72, 90], '12k = 360.')
A_('Dörtgenin üç dış açısı 70°, 95° ve 100° ise dördüncü dış açı kaç derecedir?', 95, [85, 75, 105, 115], '360 − 265.')
A_('ABCD dörtgeninde A ve B açıortayları E’de kesişiyor. C = 90°, D = 110° ise AEB açısı kaç derecedir?', 100, [80, 90, 110, 160], '200/2.')
A_('A ve B açılarının iç açıortayları arasındaki açı 70°, C = 2x ve D = x + 20° ise x kaç derecedir?', 40, [30, 50, 60, 70], '3x + 20 = 140.')
S(T, 'Köşegenleri dik olan ABCD’de AB = 4, BC = 7 ve CD = 8 ise |AD|² kaçtır?', 31, '16 + 64 − 49.', (49, 80, 97, 113), dik())
S(T, 'Köşegenleri dik ve uzunlukları 12 ile 9 olan dörtgenin alanı kaçtır?', 54, '12 · 9/2.', (27, 42, 96, 108))
S(T, 'Köşegenleri 10 ve 16, köşegenler arasındaki açı 30° olan dörtgenin alanı kaçtır?', 40, '10·16·½·½.', (60, 80, 120, 160))
S(T, 'Köşegenleri 9 ve 13 olan dörtgenin kenar orta noktalarının oluşturduğu dörtgenin çevresi kaçtır?', 22, '9 + 13.', (11, 26, 44, 58))
S(T, 'Alanı 84 olan dışbükey dörtgenin kenar orta noktaları birleştiriliyor. Oluşan şeklin alanı kaçtır?', 42, '84/2.', (21, 28, 56, 63))
T.m('Köşegenleri birbirine dik olan bir dörtgenin orta noktaları birleştirilirse hangi şekil <b>kesinlikle</b> oluşur?', 'Dikdörtgen', ['Kare', 'Eşkenar dörtgen', 'Deltoid', 'Yamuk olmayan beşgen'], 'Kenarlar dik köşegenlere paralel.')
S(T, 'Kenar uzunlukları 4, 5, 6 ve x olan bir dörtgende x tam sayısı en çok kaçtır?', 14, 'x &lt; 15.', (11, 12, 15, 16))
S(T, 'AB = 5, BC = 8 olan ABCD dörtgeninde AC köşegeni tam sayı olarak kaç farklı değer alabilir? (yalnız ABC üçgenine göre)', 9, '3 &lt; AC &lt; 13.', (7, 8, 10, 13))
A_('Bir dörtgende A + B = 150° ise C ve D açılarının açıortayları arasındaki açı kaç derecedir?', 75, [105, 95, 85, 150], '(A + B)/2.')
S(T, 'Dörtgende bir köşegen alanları 18 ve 27 olan iki üçgen oluşturuyor. Dörtgenin alanı kaçtır?', 45, 'Toplam.', (9, 36, 54, 90))
T.m('Bir dörtgende köşegenler kesişim noktasında dört üçgen oluşturur. Karşılıklı üçgenlerin alanları 6 ve 24, diğer iki karşılıklı üçgenden biri 9 ise öteki kaçtır?', '16', ['12', '15', '21', '36'], 'Karşılıklı alan çarpımları eşit: 144/9.')
T.o(('Dışbükey dörtgen için', 'İç açılar toplamı 360°’dir.', 'Köşegenleri dörtgenin içindedir.', 'Bütün kenarları eşitse karedir.'), {1, 2}, 'Eşkenar dörtgen de olur.')
S(T, 'Çevresi 40 olan dışbükey bir dörtgenin bir köşegeninin uzunluğu tam sayı olarak en çok kaçtır?', 19, 'Köşegen, yarı çevreden küçüktür.', (18, 20, 21, 39))
S(T, 'A = 90°, C = 90°, AB = 6, AD = 8 ve BC = 5 ise |CD|² kaçtır?', 75, 'BD = 10; 100 − 25.', (64, 100, 39, 125))
A_('ABCD dörtgeninde A = C = 100° ve B = D ise B kaç derecedir?', 80, [70, 90, 100, 160], '(360 − 200)/2.')
T.acik_uclu('ABCD dörtgeninde A = 3x, B = 2x + 10°, C = 2x − 10° ve D = 3x’tir.', [('x’i bul.', 3), ('Açıların ölçülerini yaz.', 3), ('A ve B açıortaylarının oluşturduğu açıyı bul.', 4)],
  'a) 10x = 360 → x = 36°.<br>b) 108°, 82°, 62°, 108°.<br>c) (C + D)/2 = 85°.')
T.acik_uclu('Köşegenleri dik ve uzunlukları 16 ile 30 olan bir ABCD dörtgeni veriliyor.', [('Alanı bul.', 3), ('Kenar orta noktalarının oluşturduğu şeklin adını ve çevresini yaz.', 4), ('Bu şeklin alanını bul.', 3)],
  'a) 240.<br>b) Dikdörtgen; kenarları 8 ve 15, çevre 46.<br>c) 120.')
K.bitir('Dörtgenlerde açı, köşegen, açıortay, dik köşegen, orta nokta ve alan bağıntıları. Nedenleriyle birlikte, örneklerle anlatıyorum.', 'Üçgende açı, Pisagor, üçgen eşitsizliği.', 'iç açılar toplamı = 360°', 'dortgenler')
