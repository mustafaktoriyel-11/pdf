"""TYT Geometri konu özeti: Dik Üçgen ve Pisagor (yeni düzen, sayfa başına bir konu)."""
import os, sys
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(D, '..', 'tyt-dogruda-acilar-konu-ozeti')); sys.dont_write_bytecode = True
from cizim import *
S = sekiller(D)

# cevap denetimi
es(sqrt(5**2+12**2), 13); es(sqrt(29**2-20**2), 21); es(sqrt(8**2+15**2), 17); es(sqrt(10**2-6**2), 8); es(3**2+4**2, 5**2)
es(sqrt(9**2+12**2), 15); es(sqrt(26**2-10**2), 24); es(sqrt(39**2-15**2), 36); es(sqrt(14**2+48**2), 50); es(60/12*5, 25)
es(12/sqrt(2), 6*sqrt(2)); es(10*sqrt(2)/sqrt(2), 10); es((8/sqrt(2))**2, 32); es(8/sqrt(2), 4*sqrt(2))
es(10*sqrt(3)/2, 5*sqrt(3)); es(14/2, 7); es(9/sqrt(3)*2, 6*sqrt(3)); es(16/4, 4)
es(sqrt(26**2-10**2), 24); es(35+35, 70); es(18/2, 9); es(6*sqrt(10**2-6**2)/2, 24)
es(sqrt(2*8), 4); es(sqrt(12**2-(12**2/18)**2), 4*sqrt(5)); es(sqrt(4*9), 6); es(sqrt(9*25), 15); es(sqrt(15**2-(15**2/25)**2), 12)
es(12*16/20, 9.6); es((17**2-13**2)/4, 30); es(6*8/10, 4.8); es(5*12/13, 60/13); es(9*12/15, 7.2); es(9*12/2, 54)
es(sqrt(12**2+5**2), 13); es((5-2)**2+16, 25); es((-1-2)**2+16, 25); es(sqrt(6**2+8**2), 10); es(sqrt(3**2+4**2), 5); es(3+4+5, 12)
es(sqrt(25**2-7**2), 24); es(sqrt(25**2-20**2)-7, 8); es(sqrt(12**2+5**2), 13); es(sqrt(12**2+(3+2)**2), 13); es(sqrt(120**2+50**2), 130)
es(9**2+40**2, 41**2); assert 6**2+7**2 > 9**2 and 8**2+15**2 == 17**2 and 4**2+5**2 < 8**2
assert [x for x in range(13, 17) if x > 12 and x*x > 5*5+12*12] == [14, 15, 16]

B = [
 sayfa(1, 'Pisagor Bağıntısı', 'Dik üçgende dik kenarların karelerinin toplamı hipotenüsün karesine eşittir. Hipotenüs, dik açının karşısındaki en uzun kenardır.',
  S(1, h=155) + ff('a² = b² + c²'),
  'Her kenara kare çizersen karenin alanı kenarın karesidir: 9 + 16 = 25, küçük iki kare büyüğe eşittir.',
  ('Dik kenarları 5 ve 12 olan dik üçgenin hipotenüsü kaçtır?', ['a² = 25 + 144 = 169'], '13'),
  ('Hipotenüsü 29, bir dik kenarı 20 ise diğer dik kenar kaçtır?', ['b² = 841 − 400 = 441'], '21'),
  [('Dik kenarları 8 ve 15 ise hipotenüs kaçtır?', '17'), ('Hipotenüsü 10, bir dik kenarı 6 ise diğeri kaçtır?', '8'),
   ('Kenarları x, x + 1, x + 2 olan üçgen dik ise x kaçtır?', '3')],
  ('Dik kenarları 6 ve 8 ise hipotenüs?', 'Kareleri topla, sonra kök al; kenarları doğrudan toplama.', '14', '10')),
 sayfa(2, 'Pisagor Üçlüleri', 'Kenarları tam sayı olan dik üçgenlerin kenarları Pisagor üçlüsüdür. Üçlüyü bir sayıyla çarparsan yine dik üçgen olur.',
  tablo(('Temel üçlü', '×2', '×3', '×4'), ('3 - 4 - 5', '6 - 8 - 10', '9 - 12 - 15', '12 - 16 - 20'), ('5 - 12 - 13', '10 - 24 - 26', '15 - 36 - 39', '20 - 48 - 52'),
        ('8 - 15 - 17', '16 - 30 - 34', '24 - 45 - 51', '32 - 60 - 68'), ('7 - 24 - 25', '14 - 48 - 50', '21 - 72 - 75', '28 - 96 - 100'))
  + '<div>Önce sayılarda bir üçlünün katını ara; varsa kök almadan sonucu yazarsın.</div>',
  '3² + 4² = 5² eşitliğinin iki yanını k² ile çarparsan (3k)² + (4k)² = (5k)² olur.',
  ('Dik kenarları 9 ve 12 olan üçgenin hipotenüsü kaçtır?', ['3-4-5’in 3 katı'], '15'),
  ('Hipotenüsü 26, bir dik kenarı 10 ise diğeri kaçtır?', ['5-12-13’ün 2 katı'], '24'),
  [('Hipotenüsü 39, bir dik kenarı 15 ise diğeri kaçtır?', '36'), ('Dik kenarları 14 ve 48 ise hipotenüs kaçtır?', '50'),
   ('Kenarları 3, 4, 5 ile orantılı dik üçgenin çevresi 60 ise hipotenüs kaçtır?', '25')],
  ('Dik kenarları 6 ve 8 olan üçgende hipotenüs?', 'Üçlünün çarpanını unutma: 3-4-5’in 2 katı.', '5', '10')),
 sayfa(3, '45° - 45° - 90° Üçgeni', 'Bu üçgen ikizkenar dik üçgendir: dik kenarlar k ise hipotenüs k√2’dir.',
  S(3, h=145) + ff('k : k : k√2') + '<div>Dik kenardan hipotenüse √2 ile çarp, geri dönerken √2’ye böl.</div>',
  'a² = k² + k² = 2k² olduğundan a = k√2. Kare, köşegeniyle iki 45-45-90 üçgene ayrılır.',
  ('Dik kenarı 7 olan 45-45-90 üçgeninin hipotenüsü kaçtır?', ['k√2'], '7√2'),
  ('Hipotenüsü 12 olan 45-45-90 üçgeninin dik kenarı kaçtır?', [f"k = {k(12, '√2')} = {k('12√2', 2)}"], '6√2'),
  [('Dik kenarı 4 olan ikizkenar dik üçgenin hipotenüsü kaçtır?', '4√2'), ('Hipotenüsü 10√2 olan ikizkenar dik üçgenin dik kenarı kaçtır?', '10'),
   ('Köşegeni 8 olan karenin alanı kaçtır?', '32')],
  ('Hipotenüs 8 ise dik kenar?', 'Hipotenüsten dik kenara giderken √2’ye bölünür.', '8√2', '4√2')),
 sayfa(4, '30° - 60° - 90° Üçgeni', '30°’nin karşısı k ise 60°’nin karşısı k√3, hipotenüs 2k’dır.',
  S(4, h=140) + ff('k : k√3 : 2k') + '<div>15° - 75° - 90° üçgeninde hipotenüse ait yükseklik, hipotenüsün dörtte biridir: h = a/4.</div>',
  'Kenarı 2k olan eşkenar üçgeni yüksekliğiyle ikiye böl: taban k, kenar 2k, yükseklik k√3 olur.',
  ('30°’nin karşısı 5 ise hipotenüs ve uzun dik kenar kaçtır?', ['k = 5'], '10 ve 5√3'),
  ('Kenarı 10 olan eşkenar üçgenin yüksekliği kaçtır?', ['2k = 10, k = 5'], '5√3'),
  [('Hipotenüsü 14 olan 30-60-90 üçgeninde 30°’nin karşısı kaçtır?', '7'), ('60°’nin karşısı 9 ise hipotenüs kaçtır?', '6√3'),
   ('Açıları 15°, 75°, 90° olan üçgenin hipotenüsü 16 ise ona ait yükseklik kaçtır?', '4')],
  ('Hipotenüs 8 ise 60°’nin karşısı?', 'Önce k bulunur: k = 4, sonra √3 ile çarpılır.', '4', '4√3')),
 sayfa(5, 'Dar Açılar ve Hipotenüs Kenarortayı', 'Dar açıların toplamı 90°’dir. D hipotenüsün orta noktasıysa |AD| = |BD| = |DC| olur.',
  S(5, h=145) + ff('α + β = 90°', f"|AD| = {k('a', 2)}"),
  'Hipotenüsü çap alan çember A’dan geçer; D merkez olduğundan DA = DB = DC yarıçaptır.',
  ('A = 90°, D orta nokta, |AD| = 13, |AB| = 10 ise |AC| kaçtır?', ['|BC| = 26, |AC|² = 676 − 100'], '24'),
  ('A = 90°, D hipotenüsün orta noktası, C = 35° ise ADB açısı kaçtır?', ['|DA| = |DC|, DAC = 35°', 'Dış açı: 35° + 35°'], '70°'),
  [('Hipotenüsü 18 olan dik üçgende hipotenüse ait kenarortay kaçtır?', '9'), ('A = 90°, D orta nokta, B = 62° ise BAD açısı kaçtır?', '62°'),
   ('Hipotenüs kenarortayı 5, bir dik kenarı 6 olan dik üçgenin alanı kaçtır?', '24')],
  ('Kenarortay hangi kenara inerse yarısına eşittir?', 'Bu özellik yalnız hipotenüse inen kenarortay içindir.', 'her kenara', 'hipotenüse')),
 sayfa(6, 'Öklid Bağıntıları', 'Dik açıdan hipotenüse dikme inince: dik kenarın karesi = hipotenüs × kendi izdüşümü; yüksekliğin karesi = izdüşümlerin çarpımı.',
  S(6, h=160) + ff('c² = p · a', 'b² = k · a', 'h² = p · k') + '<div>p = |BH|, k = |HC|, a = p + k.</div>',
  'ABH ile CBA benzerliğinden c² = p·a, ABH ile CAH benzerliğinden h² = p·k çıkar.',
  ('|BC| = 8, |BH| = 2 ise |AB| kaçtır?', ['|AB|² = 2 · 8 = 16'], '4'),
  ('|AB| = 12, |BC| = 18 ise |AH| kaçtır?', ['144 = p · 18, p = 8, k = 10', 'h² = 80'], '4√5'),
  [('p = 4, k = 9 ise yükseklik kaçtır?', '6'), ('k = 9, a = 25 ise b kaçtır?', '15'), ('|AB| = 15, |BC| = 25 ise |AH| kaçtır?', '12')],
  ('p = 2, k = 8 ise h?', 'h² toplam değil, çarpımdır.', '5', '4')),
 sayfa(7, 'Alan ve Yükseklik', 'Alan hem dik kenarlardan hem hipotenüs ile yükseklikten bulunur; bu yüzden a · h = b · c’dir.',
  S(7, h=120) + ff(f"Alan = {k('b·c', 2)} = {k('a·h', 2)}", 'a · h = b · c'),
  'Dik kenarın biri tabansa diğeri yüksekliktir; hipotenüs tabansa yükseklik h’dir. Aynı üçgen, aynı alan.',
  ('Dik kenarları 12 ve 16 ise hipotenüse ait yükseklik kaçtır?', ['a = 20; 20 · h = 192'], '9,6'),
  ('Hipotenüsü 13, dik kenarlarının toplamı 17 ise alan kaçtır?', ['289 = 169 + 2bc, bc = 60'], '30'),
  [('Dik kenarları 6 ve 8 ise hipotenüse ait yükseklik kaçtır?', '4,8'), ('Dik kenarları 5 ve 12 ise hipotenüse ait yükseklik kaçtır?', k(60, 13)),
   ('Alanı 54, bir dik kenarı 9 olan dik üçgende hipotenüse ait yükseklik kaçtır?', '7,2')],
  ('Dik kenarlar 3 ve 4 ise alan?', 'Taban ve yükseklik birbirine dik olmalı: hipotenüs ile dik kenarı çarpma.', '10', '6')),
 sayfa(8, 'Koordinat Düzleminde Uzaklık', 'İki nokta arası uzaklık, yatay ve düşey farkların kareleri toplamının kareköküdür.',
  S(8, h=150) + ff('|AB| = √((x₂ − x₁)² + (y₂ − y₁)²)'),
  'Eksenlere paralel çizgiler bir dik üçgen oluşturur; aradığın uzaklık hipotenüstür.',
  ('A(1, 2) ve B(13, 7) arasındaki uzaklık kaçtır?', ['√(12² + 5²)'], '13'),
  ('A(2, 3), B(x, 7) arası uzaklık 5 ise x kaçtır?', ['(x − 2)² + 16 = 25', 'x − 2 = ±3'], 'x = 5 ya da −1'),
  [('(0, 0) ile (6, 8) arasındaki uzaklık kaçtır?', '10'), ('(−2, 1) ile (1, 5) arasındaki uzaklık kaçtır?', '5'),
   ('A(1, 1), B(4, 1), C(4, 5) üçgeninin çevresi kaçtır?', '12')],
  ('√(3² + 4²) kaçtır?', 'Kök tüm toplamı kapsar; terim terim alınmaz.', '7', '5')),
 sayfa(9, 'Günlük Hayat Problemleri', 'Önce dik açıyı bul (duvar ve zemin, dikdörtgen köşesi, yön), şekli çiz, hipotenüsü belirle.',
  S(9, h=145) + ff('(merdiven)² = (uzaklık)² + (yükseklik)²'),
  'Duvar ile zemin dik olduğundan merdiven hipotenüstür; dikdörtgenin köşegeni de öyledir.',
  ('25 m’lik merdivenin alt ucu duvardan 7 m uzakta. Duvarda kaç m yükselir?', ['√(625 − 49) = √576'], '24 m'),
  ('Aynı merdivenin üst ucu 4 m kayarsa alt ucu kaç m daha uzaklaşır?', ['Yükseklik 20, uzaklık 15', '15 − 7'], '8 m'),
  [('6 m’ye 8 m’lik dikdörtgen bahçenin köşegeni kaç m’dir?', '10'), ('12 m’lik direğin tepesinden dibine 5 m uzaktaki noktaya tel kaç m olur?', '13'),
   ('Bir araç 3 km kuzeye, 12 km doğuya, sonra 2 km kuzeye gidiyor. Başlangıca uzaklığı kaç km’dir?', '13')],
  ('Dik kenarlar 1,2 m ve 50 cm ise hipotenüs?', 'Önce birimleri aynı yap.', '√(1,2² + 50²)', '130 cm')),
 sayfa(10, 'Pisagor’un Tersi: Açı Türü', 'En uzun kenar a olsun: a² = b² + c² ise dik, küçükse dar açılı, büyükse geniş açılı üçgendir.',
  S(10, h=135) + ff('a² < b² + c²: dar', 'a² = b² + c²: dik', 'a² > b² + c²: geniş'),
  'b ve c sabitken aradaki açı büyüdükçe a uzar; tam 90°’de a² = b² + c² olur.',
  ('Kenarları 9, 40, 41 olan üçgen dik midir?', ['81 + 1600 = 1681 = 41²'], 'Dik'),
  ('Kenarları 6, 7, 9 olan üçgenin açı türü nedir?', ['36 + 49 = 85 &gt; 81'], 'Dar açılı'),
  [('Kenarları 8, 15, 17 olan üçgenin açı türü nedir?', 'dik'), ('Kenarları 4, 5, 8 olan üçgenin açı türü nedir?', 'geniş açılı'),
   ('Kenarları 5, 12, x olan üçgende x’in karşısı geniş açıdır. x kaç tam sayı değeri alır?', '3')],
  ('4, 5, 8 üçgeninde hangi kenarın karesi tek başına yazılır?', 'Karşılaştırma hep en uzun kenarla yapılır.', '5', '8')),
]
# ---------- Sen dene şekilleri ----------
from ciz import *
def kare():
    f = F().p('_a', 0, 0).p('_b', 10, 0).p('_c', 10, 10).p('_d', 0, 10).c('_a', '_b', '_c', '_d').l('_a', '_c', renk=VURGU)
    return f.s('_a', '_c', '8', taraf=-1)
def u3060(sa='', sb='', sh=''):
    f = dikucgen(5.77, 10, ab=sa, ac=sb, bc=sh)
    return f.a('C', 'A', 'B', '30°', r=20).a('B', 'A', 'C', '60°', r=11)
def u15():
    f = uc(pol((10, 0), 150, 10*cos(R(15))*1), h=80)
    A = kesis((0, 0), 75, (10, 0), 165)
    f = uc(A, h=80).p('H', A[0], 0).l('A', 'H', renk=VURGU).d('H', 'A', 'C').d('A', 'B', 'C')
    return f.a('C', 'A', 'B', '15°', r=26).s('B', 'C', '16').y('H', '?', 9, -7)
def kenaro(B, ab='', m='', ac='', bad='', uz='', **k):
    f = ucgen(B, 90-B, h=86).p('D', 5, 0).l('A', 'D', renk=VURGU).d('A', 'B', 'C').e('B', 'D').e('D', 'C')
    if ab: f.s('A', 'B', ab)
    if m: f.s('A', 'D', m, t=.6)
    if bad: f.a('B', 'A', 'C', '62°').a('A', 'B', 'D', '?', r=16)
    if uz: f.y('D', uz, 0, 18)
    return f
def oklid(p, k, mp='', mk='', mh='', mab='', mac=''):
    h = sqrt(p*k)
    f = F(h=92).p('A', p, h).p('B', 0, 0).p('C', p+k, 0).p('H', p, 0).c('A', 'B', 'C').l('A', 'H', kesik=True).d('A', 'B', 'C').d('H', 'A', 'C')
    if mp: f.s('B', 'H', mp, taraf=1)
    if mk: f.s('H', 'C', mk, taraf=1)
    if mh: f.y('A', mh, 9, 36)
    if mab: f.s('A', 'B', mab)
    if mac: f.s('A', 'C', mac)
    return f
def yukh(p, q, ab, ac, bc=''):
    f = dikucgen(p, q, ab=ab, ac=ac, bc=bc)
    H = ayak((0, 0), (0, p), (q, 0))
    return f.p('H', H).l('A', 'H', renk=VURGU).y('H', '?', -12, 9)
def eksen(noktalar, etiket, kapali=False):
    f = F(h=92)
    xs = [p[0] for p in noktalar]+[0]; ys = [p[1] for p in noktalar]+[0]
    f.p('_x0', min(xs)-1, 0).p('_x1', max(xs)+2, 0).p('_y0', 0, min(ys)-1).p('_y1', 0, max(ys)+1)
    f.l('_x0', '_x1', renk=SOLUK).l('_y0', '_y1', renk=SOLUK).y('_x1', 'x', 8, 0, CIZGI).y('_y1', 'y', 0, -7, CIZGI)
    ad = [f'_{i}' for i in range(len(noktalar))]
    for a, p, (m, dx, dy) in zip(ad, noktalar, etiket):
        f.p(a, p).y(a, m, dx, dy)
    return f.c(*ad) if kapali else f.l(*ad, renk=VURGU)
def dikdort():
    f = F().p('_a', 0, 0).p('_b', 8, 0).p('_c', 8, 6).p('_d', 0, 6).c('_a', '_b', '_c', '_d').l('_a', '_c', kesik=True, renk=VURGU)
    return f.s('_a', '_b', '8 m').s('_b', '_c', '6 m').s('_a', '_c', '?', taraf=1)
def direk():
    f = F(h=92).p('_a', 0, 0).p('_t', 0, 12).p('_z', 5, 0).p('_l', -3, 0).p('_r', 8, 0).l('_l', '_r').l('_a', '_t').l('_t', '_z', renk=VURGU).d('_a', '_t', '_z')
    return f.s('_a', '_t', '12 m', taraf=1).s('_a', '_z', '5 m', taraf=1).s('_t', '_z', '?', taraf=-1)
def yol():
    f = F(h=92).p('_a', 0, 0).p('_b', 0, 3).p('_c', 12, 3).p('_d', 12, 5).l('_a', '_b', '_c', '_d').l('_a', '_d', kesik=True, renk=VURGU)
    return f.s('_a', '_b', '3').s('_b', '_c', '12', taraf=1).s('_c', '_d', '2').y('_d', '? (km)', -92, -2)
def kn(a, b, c, ma, mb, mc):
    f = uc(kose(a, b, c), C=(a, 0))
    return f.s('B', 'C', ma).s('A', 'C', mb).s('A', 'B', mc)

SEK = [
 [dikucgen(8, 15, '8', '15', '?'), dikucgen(6, 8, '6', '?', '10'), dikucgen(3, 4, 'x', 'x+1', 'x+2')],
 [dikucgen(15, 36, '15', '?', '39'), dikucgen(14, 48, '14', '48', '?'), dikucgen(3, 4, '3k', '4k', '?')],
 [dikucgen(4, 4, '4', '4', '?'), dikucgen(10, 10, '?', '?', '10√2'), kare()],
 [u3060(sa='?', sh='14'), u3060(sb='9', sh='?'), u15()],
 [kenaro(40, m='?', uz='|BC| = 18'), kenaro(62, bad=True), kenaro(37, ab='6', m='5')],
 [oklid(4, 9, '4', '9', '?'), oklid(16, 9, mk='9', mac='?').y('B', 'a = 25', 60, 30), oklid(9, 16, mh='?', mab='15').y('B', '|BC| = 25', 60, 22)],
 [yukh(6, 8, '6', '8'), yukh(5, 12, '5', '12'), yukh(9, 12, '9', '', '').y('B', 'alan 54', 80, 2)],
 [eksen([(0, 0), (6, 8)], [('O', -9, 8), ('(6, 8)', 24, 0)]), eksen([(-2, 1), (1, 5)], [('(−2, 1)', -26, -6), ('(1, 5)', 24, 0)]),
  eksen([(1, 1), (4, 1), (4, 5)], [('A', -8, -4), ('B', 9, -4), ('C', 9, -3)], kapali=True)],
 [dikdort(), direk(), yol()],
 [kn(17, 15, 8, '17', '15', '8'), kn(8, 5, 4, '8', '5', '4'), kn(15, 12, 5, 'x', '12', '5')],
]
# Şekil yalnız metinden anlaşılmayan sorularda
TUT = '6.1 6.2'.split()
SEK = [[f if f'{i}.{j}' in TUT else None for j, f in enumerate(u, 1)] for i, u in enumerate(SEK, 1)]
B = ekle(B, SEK)
yaz_ozet(D, 'tyt-dik-ucgen-ve-pisagor-konu-ozeti', 'Dik Üçgen ve Pisagor',
    ['Pisagor', 'Üçlüler', '45-45-90', '30-60-90', 'Kenarortay', 'Öklid', 'Alan ve yükseklik', 'Uzaklık', 'Günlük hayat', 'Açı türü'], B, geometri=True)
