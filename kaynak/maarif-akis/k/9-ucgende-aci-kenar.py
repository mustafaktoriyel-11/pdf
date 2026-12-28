K = Konu(9, 'ucgende-aci-kenar', 'Üçgende Açı ve Kenar', ['İç açılar', 'Dış açı', 'İkizkenar ve eşkenar', 'Büyük açı, uzun kenar', 'Üçgen eşitsizliği', 'Açı sıralama', 'Kenar aralığı'], 71, 907,
         testalt=['İç açılar', 'Dış açı', 'İkizkenar üçgen', 'Açı–kenar sırası', 'Üçgen eşitsizliği', 'Problemler'])
k = K.kutu
def ucg(a_b, a_c, kose=('A', 'B', 'C'), acilar=('', '', ''), kenarlar=('', '', ''), dis='', w=240, taban=None, h=170):
    """B ve C açıları (derece) verilir; kenarlar=(BC, CA, AB)."""
    b, c = math.radians(a_b), math.radians(a_c)
    a = math.sin(b + c); ab = math.sin(c) / a  # BC = 1
    Ax, Ay = ab * math.cos(b), ab * math.sin(b)
    ek = .45 if dis else 0
    olc = min((w - 70) / max(1 + ek, Ax, 1), (h - 60) / Ay)
    ox = (w - olc * (1 + ek)) / 2
    B = (ox, h - 28); C = (ox + olc, h - 28); A = (ox + Ax * olc, h - 28 - Ay * olc)
    s = Sek(w, h); s.cok([A, B, C]); s.kose([A, B, C], kose)
    for v, p, q, m in ((A, B, C, acilar[0]), (B, A, C, acilar[1]), (C, A, B, acilar[2])):
        if m: s.aci(v, p, q, m, 17, mr=31)
    for p, q, o, m in ((B, C, A, kenarlar[0]), (C, A, B, kenarlar[1]), (A, B, C, kenarlar[2])):
        if m: s.kenar(p, q, m, o)
    if dis:
        D = (C[0] + olc * .45, C[1]); s.ln(C, D); s.aci(C, D, A, dis, 14, MAVI, mr=30); s.yz(D[0] + 4, D[1] + 17, 'D')
    return s.svg()
k('İç Açılar Toplamı', 'Üçgenin iç açılarının ölçüleri toplamı 180°’dir.',
  ucg(55, 45, acilar=('80°', '55°', '45°')),
  'A’dan BC’ye paralel çizilince B ve C açıları A’nın iki yanına iç ters açı olarak taşınır; üçü bir doğru açı eder.',
  ('İki açısı 48° ve 67° olan üçgenin üçüncü açısı kaç derecedir?', ['180 − 48 − 67'], '65°'),
  ('Açıları 2, 3 ve 4 ile orantılı üçgenin en büyük açısı kaçtır?', ['9k = 180, k = 20'], '80°'),
  [('Açılar x, x, x ise x?', '60°'), ('Dik üçgende bir dar açı 35° ise diğeri?', '55°'), ('Açılar x, 2x, 3x ise en küçük?', '30°')],
  ('Üçgende iki geniş açı olabilir mi?', 'İki geniş açının toplamı 180°’yi aşar.', 'Olabilir', 'Olamaz'))
k('Dış Açı', 'Bir dış açının ölçüsü, kendisine komşu olmayan iki iç açının toplamıdır. Dış açılar toplamı 360°’dir.',
  ucg(50, 60, acilar=('70°', '50°', ''), dis='120°'),
  'Dış açı ile komşu iç açı 180° eder; diğer iki iç açı da 180°’yi aynı miktara tamamlar.',
  ('Komşu olmayan iki iç açı 45° ve 75° ise dış açı kaçtır?', ['45 + 75'], '120°'),
  ('Dış açısı 130°, komşu olmayan bir iç açısı 60° ise öteki kaç derecedir?', ['130 − 60'], '70°'),
  [('İç açı 110° ise komşu dış açı?', '70°'), ('Eşkenar üçgenin bir dış açısı?', '120°'), ('İki dış açı 150° ve 100° ise üçüncüsü?', '110°')],
  ('Dış açı bütün iç açıların toplamı mı?', 'Komşu iç açı toplama katılmaz.', '180°', 'Komşu olmayan ikisinin toplamı'))
k('İkizkenar ve Eşkenar Üçgen', 'Eş kenarların karşısındaki açılar eştir. Eşkenar üçgenin her açısı 60°’dir.',
  ucg(70, 70, acilar=('40°', '70°', '70°')),
  'İkizkenar üçgen tepe açıortayından katlanınca iki parça üst üste gelir.',
  ('Tepe açısı 36° olan ikizkenar üçgenin taban açısı kaçtır?', ['(180 − 36)/2'], '72°'),
  ('Taban açısı 50° olan ikizkenar üçgenin tepe açısı kaçtır?', ['180 − 100'], '80°'),
  [('Bir açısı 60° olan ikizkenar üçgen ne üçgenidir?', 'Eşkenar'), ('Tepe 90° ise taban açısı?', '45°'), ('Taban açısı 90° olabilir mi?', 'Hayır')],
  ('Bir açısı 40° olan ikizkenar üçgenin öteki açıları yalnız 70°, 70° mi?', '40° taban açısı da olabilir: 40°, 100°.', 'Yalnız biri', 'İki durum var'))
k('Açı–Kenar İlişkisi', 'Büyük açının karşısında uzun kenar bulunur: m(A) > m(B) ise a > b.',
  ucg(40, 60, acilar=('80°', '40°', '60°'), kenarlar=('a', 'b', 'c')) + liste_('a > c > b'),
  'Açıyı büyütmek karşısındaki iki kol arasını açar; o aralığı kapatan kenar uzar.',
  ('m(A)=50°, m(B)=60° ise kenarları sırala.', ['m(C) = 70°'], 'c > b > a'),
  ('a = 5, b = 8, c = 6 ise en büyük açı hangisidir?', ['en uzun kenar b'], 'B açısı'),
  [('Dik üçgende en uzun kenar?', 'Hipotenüs'), ('a > b ise m(A) ? m(B)', '>'), ('Geniş açının karşısındaki kenar en uzun mu?', 'Evet')],
  ('En uzun kenar en küçük açının karşısında mı?', 'Karşılıklı olanlar aynı sırayı izler.', 'Evet', 'En büyük açının karşısında'))
def yol_():
    s = Sek(260, 120); A, B, C = (40, 95), (220, 95), (100, 30)
    s.cok([A, B, C]); s.kose([A, B, C], ('B', 'C', 'A')); s.kenar(A, B, 'a', C); s.kenar(A, C, 'c', B); s.kenar(B, C, 'b', A); return s.svg()
k('Üçgen Eşitsizliği', 'Her kenar, diğer ikisinin farkından büyük, toplamından küçüktür: |b − c| < a < b + c.',
  yol_(), 'İki nokta arasındaki en kısa yol doğru parçasıdır; üçüncü köşeden dolaşmak daha uzundur.',
  ('Kenarları 3, 4, 8 olan üçgen çizilebilir mi?', ['3 + 4 < 8'], 'Çizilemez'),
  ('İki kenarı 5 ve 9 olan üçgende üçüncü kenar kaç farklı tam sayı olabilir?', ['4 < x < 14'], '9'),
  [('2, 2, 3 ile üçgen olur mu?', 'Evet'), ('Kenarlar 7, 10, x ise en büyük tam x?', '16'), ('Aynı üçgende en küçük tam x?', '4')],
  ('a = b + c olabilir mi?', 'Eşitlikte köşeler aynı doğru üzerinde kalır.', 'Olabilir', 'Olamaz'))

T = K.T
def S3(metin, d, coz, aday, sek='', yaz=None): S(T, metin, d, coz, aday, sek, yaz=yaz or (lambda v: ond(v) + '°'))
S3('Bir üçgenin iki iç açısı 37° ve 85°’dir. Üçüncü iç açı kaç derecedir?', 58, '180 − 122.', (48, 68, 95, 122))
S3('Açıları 3, 4 ve 5 sayılarıyla orantılı üçgenin en küçük açısı kaç derecedir?', 45, '12k = 180, k = 15.', (30, 60, 75, 36))
S3('Şekilde verilenlere göre ACD dış açısı kaç derecedir?', 115, '65 + 50.', (65, 105, 125, 130), ucg(50, 65, acilar=('65°', '50°', ''), dis='x'))
S3('ABC ikizkenar üçgeninde |AB| = |AC| ve m(A) = 44° ise m(B) kaçtır?', 68, '(180 − 44)/2.', (44, 56, 88, 136))
S3('İkizkenar bir üçgende taban açılarından biri 58° ise tepe açısı kaç derecedir?', 64, '180 − 116.', (58, 61, 116, 122))
S3('Bir dış açısı 140° olan ikizkenar üçgende tepe açısı bu dış açıya komşudur. Taban açısı kaç derecedir?', 70, 'Dış açı iki taban açısının toplamıdır.', (40, 50, 80, 140))
S3('ABC üçgeninde m(A) = 2x + 10, m(B) = x + 20, m(C) = 3x derece ise x kaçtır?', 25, '6x + 30 = 180.', (20, 30, 35, 50), yaz=ond)
T.m('ABC üçgeninde m(A) = 72°, m(B) = 48° ise kenarlar için doğru sıralama hangisidir?', 'a &gt; c &gt; b', ['a &gt; b &gt; c', 'b &gt; c &gt; a', 'c &gt; a &gt; b', 'c &gt; b &gt; a'], 'm(C) = 60°.')
T.m('Kenar uzunlukları a = 9, b = 7, c = 11 olan ABC üçgeninde açıların sıralaması hangisidir?', 'C &gt; A &gt; B', ['A &gt; B &gt; C', 'B &gt; A &gt; C', 'C &gt; B &gt; A', 'A &gt; C &gt; B'], 'c &gt; a &gt; b.')
T.m('Aşağıdakilerden hangisi bir üçgenin kenar uzunlukları <b>olamaz</b>?', '4, 6, 11', ['3, 4, 5', '5, 5, 9', '6, 8, 13', '7, 7, 7'], '4 + 6 &lt; 11.')
S(T, 'İki kenarı 6 cm ve 11 cm olan üçgenin üçüncü kenarı kaç farklı tam sayı değeri alabilir?', 11, '5 &lt; x &lt; 17.', (9, 10, 12, 16))
S(T, 'İki kenarı 8 cm ve 13 cm olan üçgenin çevresi en az kaç cm olabilir (kenarlar tam sayı)?', 27, 'En küçük üçüncü kenar 6.', (26, 28, 29, 41))
S(T, 'Kenarları 4, 9 ve x olan ikizkenar üçgenin çevresi kaçtır?', 22, 'x = 4 olamaz (4 + 4 &lt; 9); x = 9.', (17, 13, 18, 26))
S3('ABC üçgeninde m(A) = 90° ve m(B) = 2 · m(C) ise m(C) kaçtır?', 30, '3C = 90.', (45, 60, 15, 36))
S3('Bir üçgenin dış açıları 2, 3 ve 4 ile orantılıdır. En büyük iç açı kaç derecedir?', 100, '9k = 360: dış açılar 80, 120, 160; iç açılar 100, 60, 20.', (80, 90, 120, 160))
def esk():
    s = Sek(250, 165); B, C = (25, 140), (175, 140); A = (100, 140 - 75 * 3**.5); D = (225, 140)
    s.cok([A, B, C]); s.kose([A, B, C], ('A', 'B', 'C')); s.ln(C, D); s.ln(A, D); s.yz(D[0] + 10, D[1] + 5, 'D'); s.es(A, B); s.es(B, C); s.es(C, A);
    return s.svg()
S3('ABC eşkenar üçgen; B, C, D doğrusal ve |AC| = |CD|’dir. m(ADC) kaç derecedir?', 30, 'ACD = 120°, ikizkenar: (180 − 120)/2.', (20, 40, 45, 60), esk())
T.o(('Bir ABC üçgeninde m(A) &gt; 90° ise', 'En uzun kenar a’dır.', 'B ve C açıları dardır.', 'a &gt; b + c olur.'), {1, 2}, 'Üçgen eşitsizliği bozulmaz: a &lt; b + c.')
T.m('A, B, C köyleri arasında A–B 12 km, B–C 5 km’dir. Üç köy bir üçgen oluşturuyorsa A–C uzaklığı aşağıdakilerden hangisi olabilir?', '9 km', ['6 km', '7 km', '17 km', '19 km'], '7 &lt; x &lt; 17.')
S(T, 'Kenar uzunlukları tam sayı ve çevresi 12 olan kaç farklı üçgen vardır?', sum(1 for a in range(1, 12) for b in range(a, 12) for c in range(b, 12) if a + b + c == 12 and a + b > c), '(2,5,5), (3,4,5), (4,4,4).', (2, 4, 5, 6))
S(T, 'x bir tam sayıdır. Kenarları x, x + 2 ve 10 olan üçgen için x en az kaç olmalıdır?', 5, 'x + x + 2 &gt; 10, x &gt; 4.', (3, 4, 6, 8))
T.acik_uclu('ABC üçgeninde |AB| = |AC|’dir ve B köşesindeki dış açı 112°’dir.', [('İç B açısını bul.', 3), ('A açısını bul.', 3), ('Kenarları uzunluklarına göre sırala ve gerekçele.', 4)],
  'a) 180 − 112 = 68°.<br>b) 180 − 136 = 44°.<br>c) |AB| = |AC| &gt; |BC|; 68° &gt; 44°.')
T.acik_uclu('Elinde 5 cm ve 12 cm’lik iki çubuk olan bir öğrenci, tam sayı uzunlukta üçüncü bir çubukla üçgen kurmak istiyor.', [('Üçüncü çubuk hangi aralıkta olmalıdır?', 3), ('Kaç farklı uzunluk seçebilir?', 3), ('Çevre en çok kaç cm olur? İkizkenar üçgen kurulabilir mi?', 4)],
  'a) 7 &lt; x &lt; 17.<br>b) 9.<br>c) 33 cm; x = 12 ile ikizkenar olur.')
K.bitir('Üçgende açılar ve kenarlar birbirine bağlıdır: büyük açının karşısında uzun kenar durur ve her üç uzunluk üçgen oluşturmaz. İç ve dış açılardan üçgen eşitsizliğine kadar şekillerle anlatıyorum.', 'Doğruda açılar, paralel doğrular ve eşitsizlikler.', '|b − c| < a < b + c', 'ucgende aci ve kenar')
