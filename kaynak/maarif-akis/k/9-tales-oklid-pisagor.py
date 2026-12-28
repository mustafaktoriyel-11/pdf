K = Konu(9, 'tales-oklid-pisagor', 'Tales, Öklid ve Pisagor', ['Tales teoremi', 'Orta taban', 'Pisagor', 'Pisagorun tersi', 'Öklid: yükseklik', 'Öklid: dik kenar', 'Uzaklık problemleri'], 101, 910,
         testalt=['Tales', 'Orta taban', 'Pisagor', 'Öklid', 'Özel üçlüler', 'Problemler'])
k = K.kutu
def tales(a='', b='', c='', d='', w=260):
    s = Sek(w, 160)
    for y, ad in ((28, 'd₁'), (72, 'd₂'), (136, 'd₃')): s.ln((20, y), (w - 30, y), '#8890b5', 1.6); s.yz(w - 14, y + 5, ad, '#5a628f', 12)
    s.ln((100, 12), (45, 152), MAVI, 2.2); s.ln((130, 12), (200, 152), TURUNCU, 2.2)
    for m, x, y, h in ((a, 76, 54, 'end'), (b, 52, 108, 'end'), (c, 160, 54, 'start'), (d, 192, 108, 'start')):
        if m: s.yz(x, y, m, LACIVERT, 13, h)
    return s.svg()
def dik(b=4, c=3, et=('', '', ''), h='', p='', q='', w=270, ad=('A', 'B', 'C'), H_=True):
    """A dik açı; BC tabanda. et=(a, b, c) etiketleri."""
    a = math.hypot(b, c); o = 200 / a; Bx, By = 35, 130
    pb = c * c / a; hh = b * c / a
    B, C, A = (Bx, By), (Bx + a * o, By), (Bx + pb * o, By - hh * o)
    s = Sek(w, 165); s.cok([A, B, C]); s.kose([A, B, C], ad); s.dikaci(A, B, C)
    for P, Q_, o_, m in ((B, C, A, et[0]), (C, A, B, et[1]), (A, B, C, et[2])):
        if m and not (o_ == A and (p or q)): s.kenar(P, Q_, m, o_)
    if H_:
        H = (A[0], By); s.ln(A, H, TURUNCU, 1.8, True); s.dikaci(H, A, C, 8, TURUNCU); s.yz(H[0], By + 17, 'H')
        if h: s.yz(H[0] + 7, (A[1] + By) / 2 + 8, h, TURUNCU, 13, 'start')
        if p: s.yz((B[0] + H[0]) / 2, By + 17, p, LACIVERT, 13)
        if q: s.yz((H[0] + C[0]) / 2, By + 17, q, LACIVERT, 13)
    return s.svg()
k('Tales Teoremi', 'Paralel üç doğru iki keseni orantılı parçalara ayırır: a/b = c/d.',
  tales('a', 'b', 'c', 'd'),
  'Kesenlerden birine paralel çizilince benzer üçgenler oluşur; oranlar buradan gelir.',
  ('a = 3, b = 6, c = 4 ise d kaçtır?', ['3/6 = 4/d'], '8'),
  ('a = 5, b = 10, c + d = 18 ise c kaçtır?', ['c/d = 1/2', '3c = 18'], '6'),
  [('a = 2, b = 3, c = 8 ise d?', '12'), ('a = b ise c ? d', '='), ('a/b = 4/5, c = 12 ise d?', '15')],
  ('a/b = c/(c + d) yazmak', 'İki kesende aynı türden parçalar oranlanmalı.', 'a/b = c/(c+d)', 'a/b = c/d'))
def orta_tab():
    s = Sek(240, 150); A, B, C = (100, 20), (30, 130), (210, 130); D, E = orta_(A, B), orta_(A, C)
    s.cok([A, B, C]); s.ln(D, E, TURUNCU, 2.6); s.kose([A, B, C], ('A', 'B', 'C')); s.es(A, D); s.es(D, B); s.es(A, E, 2); s.es(E, C, 2); s.yz(D[0] - 12, D[1] + 4, 'D'); s.yz(E[0] + 12, E[1] + 4, 'E'); return s.svg()
k('Orta Taban', 'İki kenarın orta noktalarını birleştiren parça üçüncü kenara paraleldir ve onun yarısıdır.',
  orta_tab(), 'ADE ile ABC, 1/2 oranıyla benzerdir (KAK).',
  ('|BC| = 18 ise orta taban |DE| kaçtır?', ['18/2'], '9'),
  ('Orta taban x + 1, üçüncü kenar 3x − 4 ise x?', ['2(x + 1) = 3x − 4'], '6'),
  [('|DE| = 7 ise |BC|?', '14'), ('Üç orta taban üçgeni kaç eş üçgene ayırır?', '4'), ('Çevresi 30 olan üçgenin orta tabanlar üçgeninin çevresi?', '15')],
  ('Her orta noktayı birleştiren tabanın yarısı mı?', 'Karşılık gelen üçüncü kenarın yarısıdır.', 'Tabanın', 'Karşı kenarın'))
k('Pisagor Teoremi', 'Dik üçgende a² = b² + c² (a: hipotenüs).',
  dik(4, 3, ('a', 'b', 'c'), H_=False),
  'Kenarı b + c olan kareye dört eş dik üçgen iki farklı biçimde yerleştirilince boş kalan alanlar eşit olur: a² = b² + c².',
  ('Dik kenarları 6 ve 8 olan üçgenin hipotenüsü?', ['36 + 64 = 100'], '10'),
  ('Hipotenüsü 13, bir dik kenarı 5 olanın diğer dik kenarı?', ['169 − 25 = 144'], '12'),
  [('3, 4, ? üçlüsü', '5'), ('8, 15, ? üçlüsü', '17'), ('Kenarı 5 olan karenin köşegeni?', '5√2')],
  ('Hipotenüs en kısa kenar olabilir mi?', 'Dik açının karşısındaki kenar en uzundur.', 'Olabilir', 'En uzundur'))
k('Pisagor’un Tersi', 'Bir üçgende a² = b² + c² ise a kenarının karşısındaki açı 90°’dir.',
  tab(['kenarlar', 'karşılaştırma', 'üçgen'], ['6, 8, 10', '100 = 100', 'dik'], ['4, 5, 6', '36 < 41', 'dar'], ['3, 5, 7', '49 > 34', 'geniş']),
  'En uzun kenarın karesi büyüdükçe karşısındaki açı 90°’yi geçer.',
  ('Kenarları 7, 24, 25 olan üçgen dik midir?', ['49 + 576 = 625'], 'Dik'),
  ('Kenarları 5, 6, 9 olan üçgenin en büyük açısı nasıldır?', ['81 > 61'], 'Geniş'),
  [('9, 12, 15 dik mi?', 'Evet'), ('2, 3, 4 üçgeni?', 'Geniş açılı'), ('5, 5, 5 üçgeni?', 'Dar açılı')],
  ('En uzun kenarı seçmeden karşılaştırmak', 'Karesi tek başına alınan kenar en uzun olmalı.', 'Rastgele kenar', 'En uzun kenar'))
k('Öklid: Yükseklik Bağıntısı', 'Dik açıdan hipotenüse inen yükseklik için h² = p · k.',
  dik(4, 3, h='h', p='p', q='k'),
  'ABH ile CAH benzerdir: h/p = k/h.',
  ('p = 4, k = 9 ise h kaçtır?', ['h² = 36'], '6'),
  ('h = 8, p = 4 ise k kaçtır?', ['64 = 4k'], '16'),
  [('p = 2, k = 8 ise h?', '4'), ('h = 3, k = 9 ise p?', '1'), ('p = k = 5 ise h?', '5')],
  ('h² = p + k', 'Parçalar toplanmaz, çarpılır.', 'p + k', 'p · k'))
k('Öklid: Dik Kenar Bağıntısı', 'c² = p · a ve b² = k · a (a = p + k).',
  dik(4, 3, ('', 'b', 'c'), p='p', q='k'),
  'ABH ile CBA benzerdir: c/a = p/c. İki bağıntıyı toplayınca Pisagor çıkar.',
  ('p = 4, a = 9 ise c kaçtır?', ['c² = 36'], '6'),
  ('p = 9, k = 16 ise b kaçtır?', ['a = 25', 'b² = 16 · 25'], '20'),
  [('p = 2, a = 8 ise c?', '4'), ('c = 6, p = 3 ise a?', '12'), ('b·c = a·h doğru mu?', 'Evet')],
  ('b² = p · a', 'Her dik kenar kendi yanındaki parçayla eşleşir.', 'uzak parça', 'komşu parça'))
k('Uzaklık Problemleri', 'Yatay ve düşey uzunluklar dik kenardır; aradaki doğrudan uzaklık hipotenüstür.',
  tab(['yol', 'uzunluk'], ['doğuya', '12 m'], ['kuzeye', '5 m'], ['doğrudan', '13 m']),
  'Yönler birbirine dik olduğunda Pisagor uygulanır.',
  ('10 m’lik merdivenin ayağı duvardan 6 m uzakta. Kaç m yüksekliğe ulaşır?', ['100 − 36 = 64'], '8 m'),
  ('40 m × 30 m bahçede köşegenden gitmek kenarlardan gitmeye göre kaç m kısadır?', ['70 − 50'], '20 m'),
  [('Kenarları 9 ve 12 olan ekranın köşegeni?', '15'), ('3 km doğu 4 km güney: uzaklık?', '5 km'), ('Köşegeni 10, bir kenarı 8 olan dikdörtgenin alanı?', '48')],
  ('Uzaklık = yatay + düşey', 'Doğrudan uzaklık hipotenüstür.', '12 + 5', '13'))

T = K.T
S(T, 'd₁ ∥ d₂ ∥ d₃; soldaki kesende parçalar 4 ve 6, sağdaki kesende üstteki parça 10 ise alttaki parça kaçtır?', 15, '4/6 = 10/x.', (8, 12, 16, 18), tales('4', '6', '10', 'x'))
S(T, 'd₁ ∥ d₂ ∥ d₃; kesenlerde sırasıyla 6, x ve 9, 12 uzunluklu parçalar veriliyor. x kaçtır?', 8, '6/x = 9/12.', (7, 9, 10, 16), tales('6', 'x', '9', '12'))
S(T, 'Paralel üç doğrunun kestiği bir kesende parçalar 3 ve 5’tir. Diğer kesende iki parçanın toplamı 24 ise kısa parça kaçtır?', 9, '24 · 3/8.', (8, 12, 15, 16))
S(T, 'Bir üçgende kenarlar 10, 14 ve 16’dır. Kenar orta noktalarını birleştiren üçgenin çevresi kaçtır?', 20, '40/2.', (10, 24, 30, 40))
S(T, 'Dik kenarları 9 ve 12 olan dik üçgenin hipotenüsü kaçtır?', 15, '81 + 144 = 225.', (13, 16, 17, 21))
S(T, 'Hipotenüsü 26, bir dik kenarı 10 olan dik üçgenin alanı kaçtır?', 120, 'Diğer kenar 24.', (130, 60, 240, 100))
S(T, 'Köşegen uzunluğu 8√2 olan karenin alanı kaçtır?', 64, 'Kenar 8.', (32, 128, 16, 96))
T.m('Aşağıdaki kenar uzunluklarından hangisi dik üçgen belirtir?', '8, 15, 17', ['4, 5, 6', '6, 7, 9', '5, 10, 12', '7, 8, 11'], '64 + 225 = 289.')
S(T, 'Şekilde verilen dik üçgende |BH| = 4 ve |HC| = 16 ise |AH| = h kaçtır?', 8, 'h² = 64.', (10, 12, 20, 6), dik(8, 4, h='h', p='4', q='16'))
S(T, '|AH| hipotenüse ait yükseklik, |AH| = 12 ve |BH| = 9 ise |HC| kaçtır?', 16, '144 = 9 · |HC|.', (15, 18, 21, 25))
S(T, '|BH| = 5 ve |HC| = 15 olan dik üçgende (dik açı A) |AB| kaçtır?', 10, 'c² = 5 · 20.', (5, 15, 20, 12))
S(T, 'Dik kenarları 15 ve 20 olan dik üçgende hipotenüse ait yükseklik kaçtır?', 12, '15 · 20 = 25h.', (10, 9, 16, 18))
S(T, 'İkizkenar üçgende eş kenarlar 13, taban 10’dur. Tabana ait yükseklik kaçtır?', 12, '169 − 25.', (8, 10, 11, 13))
S(T, 'Boyu 17 m olan bir tel, direğin tepesinden yerde direğe 8 m uzaktaki noktaya geriliyor. Direğin boyu kaç m’dir?', 15, '289 − 64.', (9, 12, 19, 25))
S(T, 'Bir gemi limandan 24 km doğuya, sonra 7 km kuzeye gidiyor. Limana uzaklığı kaç km’dir?', 25, '576 + 49.', (17, 31, 27, 23))
S(T, 'Boyları 6 m ve 14 m olan iki direk arasındaki uzaklık 15 m’dir. Tepeleri arasındaki uzaklık kaç m’dir?', 17, 'Fark 8, yatay 15.', (15, 20, 23, 25))
T.o(('A açısı dik olan ABC üçgeninde AH yüksekliktir. Buna göre', 'ABH ∼ CAH', '|AH|² = |BH| · |HC|', '|AB|² = |BH| · |HC|'), {1, 2}, '|AB|² = |BH| · |BC| olur.')
S(T, '13 cm’lik merdivenin ayağı duvardan 5 cm uzaktadır (maket). Ayak 7 cm daha uzaklaştırılırsa tepe kaç cm aşağı iner?', 7, '12 − 5 = 7.', (5, 6, 8, 12))
S(T, 'Kenarları 6 ve 8 olan dikdörtgende bir köşeden köşegene inilen dikmenin uzunluğu kaçtır?', F(24, 5), '6 · 8 = 10h.', (4, 5, F(18, 5), F(32, 5)), yaz=ond)
S(T, 'Kenar uzunluğu 10 olan eşkenar üçgenin yüksekliği k√3 ise k kaçtır?', 5, '100 − 25 = 75 = (5√3)².', (3, 10, 6, 4))
T.acik_uclu('A açısı dik ABC üçgeninde AH yüksekliği çiziliyor; |BH| = 2, |HC| = 8.', [('|AH| uzunluğunu bul.', 3), ('|AB| ve |AC| uzunluklarını bul.', 4), ('Pisagor ile sonuçları doğrula.', 3)],
  'a) h² = 16, h = 4.<br>b) |AB|² = 20 → 2√5; |AC|² = 80 → 4√5.<br>c) 20 + 80 = 100 = 10².')
T.acik_uclu('Bir itfaiye merdiveni 25 m’dir ve ayağı binadan 7 m uzaktadır.', [('Merdivenin ulaştığı yüksekliği bul.', 4), ('Ayak binaya 15 m uzaklaştırılırsa yeni yükseklik kaç olur?', 3), ('Tepe kaç metre aşağı inmiştir?', 3)],
  'a) √(625 − 49) = 24 m.<br>b) √(625 − 225) = 20 m.<br>c) 4 m.')
K.bitir('Tales, Öklid ve Pisagor, benzerliğin en çok kullanılan üç sonucudur. Her birinin nereden geldiğini şekil üzerinde gösterip problemlerde nasıl seçileceğini anlatıyorum.', 'Benzer üçgenler, oran-orantı, karekök.', 'h² = p · k', 'tales oklid pisagor')
