K = Konu(11, 'ozel-dortgenler', 'Özel Dörtgenler', ['Yamuk', 'Paralelkenar', 'Eşkenar dörtgen', 'Dikdörtgen', 'Kare', 'Deltoid', 'Aile ilişkileri'], 351, 1103,
         testalt=['Yamuk', 'Paralelkenar', 'Eşkenar dörtgen', 'Dikdörtgen-kare', 'Deltoid', 'İlişkiler'])
k = K.kutu
def sk(P, ks=(), kos=False, h=145, w=240, ek=None):
    s = Sek(w, h); s.cok(P); s.kose(P, 'ABCD'); g = (sum(p[0] for p in P) / 4, sum(p[1] for p in P) / 4)
    for i, m in enumerate(ks):
        if m: s.kenar(P[i], P[(i + 1) % 4], m, g)
    if kos: s.ln(P[0], P[2], TURUNCU, 1.5); s.ln(P[1], P[3], TURUNCU, 1.5)
    if ek: ek(s)
    return s.svg()
YM = [(70, 25), (25, 105), (215, 105), (160, 25)]
PK = [(75, 25), (30, 105), (170, 105), (215, 25)]
EK = [(120, 24), (40, 74), (120, 124), (200, 74)]
DK = [(45, 28), (45, 108), (195, 108), (195, 28)]
KR = [(70, 25), (70, 115), (160, 115), (160, 25)]
DT = [(120, 24), (55, 68), (120, 146), (185, 68)]
def orta_taban(s): s.ln((47.5, 65), (187.5, 65), TURUNCU, 2); s.yz(117, 58, 'orta taban', TURUNCU, 12)
k('Yamuk', 'En az bir çift kenarı paralel dörtgen. Orta taban = (a + c)/2, alan = (a + c) · h / 2.',
  sk(YM, ek=orta_taban), 'Köşegen yamuğu yükseklikleri aynı iki üçgene ayırır.',
  ('Tabanları 8 ve 14 olan yamuğun orta tabanı?', ['22/2'], '11'),
  ('Tabanları 5 ve 9, yüksekliği 6 olanın alanı?', ['14 · 6/2'], '42'),
  [('Bir yan kenara komşu açılar toplamı?', '180°'), ('İkizkenar yamukta köşegenler?', 'Eşit'), ('Orta taban 10, h = 4: alan?', '40')],
  ('Yan kenarı yükseklik saymak', 'Yükseklik tabanlara diktir.', 'yan kenar', 'dik uzaklık'))
k('Paralelkenar', 'Karşılıklı kenarlar paralel ve eşit; karşılıklı açılar eşit; köşegenler birbirini ortalar.',
  sk(PK, kos=True), 'Bir köşegenin ayırdığı iki üçgen eştir.',
  ('A = 110° ise B?', ['180 − 110'], '70°'),
  ('Kenarları 7 ve 12 olan paralelkenarın çevresi?', ['2 · 19'], '38'),
  [('Taban 10, yükseklik 6: alan?', '60'), ('Köşegenler eşit olmak zorunda mı?', 'Hayır'), ('A = C mi?', 'Evet')],
  ('Köşegenleri hep dik sanmak', 'Yalnız eşkenar dörtgende diktir.', 'dik', 'ortalar'))
k('Eşkenar Dörtgen', 'Dört kenarı eşit paralelkenar. Köşegenler dik, birbirini ortalar ve açıortaydır; alan = e · f / 2.',
  sk(EK, kos=True), 'Her köşe köşegenin iki ucuna eşit uzaklıktadır.',
  ('Köşegenleri 6 ve 8 olanın kenarı?', ['3² + 4² = 25'], '5'),
  ('Köşegenleri 10 ve 24 olanın alanı?', ['10 · 24/2'], '120'),
  [('Kenarı 9 olanın çevresi?', '36'), ('Köşegenler arası açı?', '90°'), ('Kare bir eşkenar dörtgen mi?', 'Evet')],
  ('Köşegen yarısını almadan Pisagor', 'Yarım köşegenler dik kenardır.', '6² + 8²', '3² + 4²'))
k('Dikdörtgen', 'Açıları 90° olan paralelkenar. Köşegenler eşittir ve birbirini ortalar.',
  sk(DK, kos=True), 'ABC ve DCB dik üçgenleri eştir; hipotenüsler eşit olur.',
  ('Kenarları 5 ve 12 olan dikdörtgenin köşegeni?', ['25 + 144'], '13'),
  ('Köşegeni 10, bir kenarı 6 ise alan?', ['öteki kenar 8'], '48'),
  [('Köşegenlerin kesişimi köşelere?', 'Eşit uzaklıkta'), ('Alan?', 'a · b'), ('Köşegenler dikse?', 'Kare')],
  ('Köşegeni a + b sanmak', 'Pisagor kullanılır.', '17', '13'))
k('Kare', 'Hem dikdörtgen hem eşkenar dörtgen. Köşegen = a√2, alan = a² = e²/2.',
  sk(KR, kos=True), 'İki ailenin bütün özellikleri birlikte geçerlidir.',
  ('Kenarı 7 olan karenin köşegeni?', ['a√2'], '7√2'),
  ('Köşegeni 10 olan karenin alanı?', ['100/2'], '50'),
  [('Köşegenle kenar açısı?', '45°'), ('Alanı 81 ise çevre?', '36'), ('Köşegen 4√2 ise kenar?', '4')],
  ('Alanı e² almak', 'Alan köşegen karesinin yarısıdır.', 'e²', 'e²/2'))
k('Deltoid', 'Tabanları ortak iki ikizkenar üçgen: AB = AD, CB = CD. Simetri köşegeni ötekini dik ortalar.',
  sk(DT, kos=True, h=168), 'AC doğrusuna göre katlanınca B ile D çakışır.',
  ('Köşegenleri 7 ve 12 olan deltoidin alanı?', ['7 · 12/2'], '42'),
  ('AB = 5, BC = 9 ise çevre?', ['2 · 14'], '28'),
  [('B ve D açıları?', 'Eşit'), ('Simetri ekseni sayısı (genel)?', '1'), ('Eşkenar dörtgen deltoid mi?', 'Evet')],
  ('İki köşegen de birbirini ortalar', 'Yalnız simetri ekseni ötekini ortalar.', 'ikisi de', 'biri'))
k('Aile İlişkileri', 'Kare ⊂ dikdörtgen ⊂ paralelkenar ⊂ yamuk; kare ⊂ eşkenar dörtgen ⊂ paralelkenar ve deltoid.',
  tab(['köşegen', 'paralelkenar', 'dikdörtgen', 'eşkenar d.', 'kare'], ['ortalar', '✓', '✓', '✓', '✓'], ['eşit', '–', '✓', '–', '✓'], ['dik', '–', '–', '✓', '✓']),
  'Alt aile üst ailenin bütün özelliklerini taşır, fazlasını ekler.',
  ('Her kare dikdörtgen midir?', ['dört açı 90°'], 'Evet'),
  ('Her eşkenar dörtgen kare midir?', ['açılar 90° olmayabilir'], 'Hayır'),
  [('Köşegenleri dik ve eşit, ortalayan?', 'Kare'), ('Köşegenleri ortalayan dörtgen?', 'Paralelkenar'), ('Açıları 90° eşkenar dörtgen?', 'Kare')],
  ('Ters yönü doğru saymak', 'Her dikdörtgen kare değildir.', 'dikdörtgen ⇒ kare', 'kare ⇒ dikdörtgen'))

T = K.T
S(T, 'Tabanları 7 ve 15 olan yamuğun orta tabanı kaçtır?', 11, '22/2.', (8, 10, 13, 22), sk(YM, ('', '15', '', '7')))
S(T, 'Alanı 96, yüksekliği 8 ve bir tabanı 9 olan yamuğun öteki tabanı kaçtır?', 15, '(9 + x)·4 = 96.', (12, 14, 18, 24))
T.m('ABCD yamuğunda AD ∥ BC, A = 115° ise B kaç derecedir?', '65°', ['55°', '75°', '115°', '125°'], 'Toplam 180°.')
S(T, 'Paralelkenarda komşu iki açı (3x)° ve (x + 20)°’dir. x kaçtır?', 40, '4x + 20 = 180.', (25, 30, 50, 60))
S(T, 'Paralelkenarın köşegenlerinden birinin yarısı 7 cm ise bu köşegen kaç cm’dir?', 14, 'Ortalar.', (7, 10, 21, 28))
S(T, 'Alanı 72 olan paralelkenarın tabanı 12’dir. Bu tabana ait yükseklik kaçtır?', 6, '72/12.', (3, 8, 12, 24))
S(T, 'Köşegen uzunlukları 16 ve 30 olan eşkenar dörtgenin bir kenarı kaçtır?', 17, '8² + 15².', (15, 23, 34, 46), sk(EK, kos=True))
S(T, 'Aynı eşkenar dörtgenin alanı kaçtır?', 240, '16·30/2.', (120, 200, 360, 480), sk(EK, kos=True))
T.m('Bir açısı 60° ve kenarı 8 olan eşkenar dörtgenin kısa köşegeni kaçtır?', '8', ['4', '8√3', '4√3', '16'], 'Eşkenar üçgen oluşur.')
S(T, 'Köşegeni 25, bir kenarı 7 olan dikdörtgenin çevresi kaçtır?', 62, 'Öteki kenar 24.', (31, 32, 64, 168))
T.m('ABCD dikdörtgeninde köşegenler O’da kesişiyor ve AOB açısı 70° ise OAB açısı kaç derecedir?', '55°', ['35°', '45°', '70°', '110°'], 'İkizkenar üçgen.')
S(T, 'Köşegeni 6√2 olan karenin alanı kaçtır?', 36, 'e²/2 = 72/2.', (18, 24, 48, 72))
S(T, 'Çevresi 52 olan karenin alanı kaçtır?', 169, 'a = 13.', (52, 121, 144, 196))
S(T, 'Deltoidde AB = AD = 10, BD = 16 ve CB = CD = 17’dir. AC köşegeni kaçtır?', 21, '6 + 15.', (15, 18, 24, 27), sk(DT, kos=True, h=168))
S(T, 'Aynı deltoidin alanı kaçtır?', 168, '16·21/2.', (84, 136, 170, 336), sk(DT, kos=True, h=168))
T.m('Aşağıdakilerden hangisinde köşegenler <b>her zaman</b> birbirine diktir?', 'Eşkenar dörtgen', ['Paralelkenar', 'Dikdörtgen', 'İkizkenar yamuk', 'Dik yamuk'], 'Kenarlar eşit.')
T.m('Köşegenleri eşit ve birbirini ortalayan dörtgen aşağıdakilerden hangisi olmak zorundadır?', 'Dikdörtgen', ['Kare', 'Eşkenar dörtgen', 'Deltoid', 'Dik yamuk olmayan yamuk'], 'Diklik verilmemiş.')
T.o(('Özel dörtgenler için', 'Her kare bir eşkenar dörtgendir.', 'Her paralelkenar bir dikdörtgendir.', 'Her eşkenar dörtgen bir deltoiddir.'), {1, 3}, 'Paralelkenarın açısı 90° olmayabilir.')
S(T, 'İkizkenar yamukta tabanlar 6 ve 16, yan kenar 13’tür. Yükseklik kaçtır?', 12, '13² − 5².', (8, 10, 11, 13))
S(T, 'Paralelkenarın alanı 80 ise köşegenlerin ayırdığı dört üçgenden birinin alanı kaçtır?', 20, '80/4.', (10, 16, 40, 60))
T.acik_uclu('ABCD eşkenar dörtgeninde çevre 52 ve AC = 10’dur.', [('Bir kenarı bul.', 2), ('BD köşegenini bul.', 4), ('Alanı ve bir kenara ait yüksekliği bul.', 4)],
  'a) 13.<br>b) 5² + x² = 13² → x = 12; BD = 24.<br>c) 120; h = 120/13.')
T.acik_uclu('Tabanları 10 ve 22, yan kenarları 10’ar olan bir ikizkenar yamuk veriliyor.', [('Yüksekliği bul.', 4), ('Alanı bul.', 3), ('Orta tabanı ve çevresini yaz.', 3)],
  'a) 10² − 6² → 8.<br>b) 128.<br>c) 16 ve 52.')
K.bitir('Yamuk, paralelkenar, eşkenar dörtgen, dikdörtgen, kare ve deltoid: özellikleri, alanları ve birbiriyle ilişkileri.', 'Dörtgenlerde açı, Pisagor, alan.', 'kare ⊂ dikdörtgen ⊂ paralelkenar', 'ozel dortgenler')
