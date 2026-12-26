"""TYT Geometri konu özeti: Üçgende Açılar (yeni düzen, sayfa başına bir konu)."""
import os, sys
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(D, '..', 'tyt-dogruda-acilar-konu-ozeti')); sys.dont_write_bytecode = True
from cizim import *
S = sekiller(D)

# cevap denetimi
es(180-48-67, 65); es(180/9*4, 80); es(180-55-83, 42); es((30+10)+60+(90-10), 180); es(80+40+60, 180)
es(40+75, 115); es(360-110-130, 120); es(52+61, 113); es(130-50, 80); es(80+120+160, 360); es(180-80, 100)
es((180-40)/2, 70); es((180-100)/2, 40); es(180-2*35, 110); es(3*18, 54); es(36+72+72, 180)
es(90+80/2, 130); es(90+70/2, 125); es(50/2, 25); es(90-50/2, 65); es(abs(70-40)/2, 15)
es(90-37, 53); es(2*25-10, 25+15); es(90-40, 50); es(30+2*30, 90); es(90/2-(90-70), 25)
es(40+35+25, 100); es(40+30+2*30, 130); es(50+20+30, 100); es(180-40-30-50-35, 25); es(30+45+45, 120)
es(35+45, 30+50); es(2*30+30, (30+20)+40); es(60+40, 55+45); es((30+15)+2*30, 70+(30+5))

B = [
 sayfa(1, 'İç Açılar Toplamı', 'Bir üçgenin üç iç açısının toplamı her zaman 180°’dir.',
  S(1, h=155) + ff('A + B + C = 180°') + '<div>Paralel doğru görürsen iç ters ve yöndeş açılarla açıları üçgenin içine taşı.</div>',
  'Üst köşeden tabana paralel çiz: iç ters açılar b ve c’yi tepeye taşır; b, a, c bir doğru açı oluşturur.',
  ('İki açısı 48° ve 67° olan üçgenin üçüncü açısı kaçtır?', ['180° − (48° + 67°)'], '65°'),
  ('Açıları 2, 3 ve 4 ile orantılı üçgenin en büyük açısı kaçtır?', ['2k + 3k + 4k = 180°, k = 20°', 'En büyük 4k'], '80°'),
  [('İki açısı 55° ve 83° olan üçgenin üçüncü açısı kaçtır?', '42°'),
   ('Açıları x + 10°, 2x ve 3x − 10° olan üçgenin en büyük açısı kaçtır?', '80°'),
   ('ABC’de A açısı B’nin 2 katı, C açısı B’den 20° fazladır. A kaç derecedir?', '80°')],
  ('Açıları 1, 2, 3 ile orantılı üçgenin en büyük açısı?', 'Üçgende toplam 180°’dir, 360° değil.', '180°', '90°')),
 sayfa(2, 'Dış Açılar', 'Bir kenar uzatılınca oluşan açıya dış açı denir. Dış açı, komşu olmayan iki iç açının toplamına eşittir.',
  S(2, h=140) + ff('dış açı = a + b', 'dış açılar toplamı = 360°'),
  'Dış açı ile komşu iç açı bir doğru açıdır. Üç köşede toplam 540°’dir; iç açılar 180° olunca dışa 360° kalır.',
  ('İki iç açı 40° ve 75° ise bunlara komşu olmayan dış açı kaçtır?', ['40° + 75°'], '115°'),
  ('İki dış açısı 110° ve 130° olan üçgenin üçüncü dış açısı kaçtır?', ['360° − (110° + 130°)'], '120°'),
  [('İki iç açısı 52° ve 61° olan üçgende üçüncü köşedeki dış açı kaçtır?', '113°'),
   ('A’daki dış açı 130°, B açısı 50° ise C açısı kaçtır?', '80°'),
   ('Dış açıları 2, 3, 4 ile orantılı üçgenin en büyük iç açısı kaçtır?', '100°')],
  ('A iç açısı 70° ise A’daki dış açı?', 'Komşu iç ve dış açı bütünlerdir.', '70°', '110°')),
 sayfa(3, 'İkizkenar ve Eşkenar Üçgen', 'Eş kenarların karşısındaki açılar eşittir. Eşkenar üçgenin her açısı 60°’dir.',
  yan((S(3, 0, h=115, w=300), 'İkizkenar ve eşkenar'), (S(3, 1, h=105, w=300), 'AB = BC = CD = DE')) + ff('2α + β = 180°', 'zincir: α, 2α, 3α'),
  'İkizkenarı tepeden katlarsan yarılar üst üste gelir. Eşit çubuk zincirinde her adım yeni ikizkenar üretir; dış açı kuralı açıyı büyütür.',
  ('Tepe açısı 40° olan ikizkenar üçgenin taban açıları kaçtır?', ['2α + 40° = 180°'], '70° ve 70°'),
  ('İkizkenar üçgenin bir açısı 100° ise diğer açıları kaçtır?', ['100° yalnız tepe açısı olabilir', '(180° − 100°) : 2'], '40° ve 40°'),
  [('Taban açısı 35° olan ikizkenar üçgenin tepe açısı kaçtır?', '110°'),
   ('AB = BC = CD = DE zincirinde A açısı 18° ise DCE açısı kaçtır?', '54°'),
   ('|AB| = |AC|, D ∈ AC ve |AD| = |BD| = |BC| ise A açısı kaçtır?', '36°')],
  ('İkizkenar üçgenin bir açısı 50° ise diğerleri?', '50° tepe de olabilir, taban da.', 'yalnız 65°, 65°', '65°, 65° ya da 50°, 80°')),
 sayfa(4, 'Açıortaylar Arasındaki Açılar', 'B ve C köşelerinden çizilen açıortaylar kesişince aradaki açı yalnız A açısına bağlıdır.',
  S(4, h=150) + tablo(('Hangi açıortaylar?', 'Aradaki açı'), ('iç – iç', '90° + A/2'), ('iç – dış', 'A/2'), ('dış – dış', '90° − A/2'),
     ('A’dan açıortay – yükseklik', '|B − C|/2')),
  'İç – içte yarıların toplamı B/2 + C/2 = 90° − A/2’dir; küçük üçgende kalan açı 90° + A/2 olur.',
  ('A = 80° ise B ve C’nin iç açıortayları arasındaki açı kaçtır?', ['90° + 40°'], '130°'),
  ('İç açıortaylar arasındaki açı 125° ise A kaçtır?', ['90° + A/2 = 125°'], '70°'),
  [('A = 50° ise B’nin iç, C’nin dış açıortayı arasındaki açı kaçtır?', '25°'),
   ('A = 50° ise B ve C’nin dış açıortayları arasındaki açı kaçtır?', '65°'),
   ('B = 70°, C = 40° ise A’dan inen açıortay ile yükseklik arasındaki açı kaçtır?', '15°')],
  ('A = 60° ise dış açıortaylar arasındaki açı?', 'İç – içte sonuç 90°’den büyük, dış – dışta küçüktür.', '120°', '60°')),
 sayfa(5, 'Dik Üçgen ve Yükseklik', 'Dik üçgende dar açıların toplamı 90°’dir. Dik açıdan inen yükseklik açıları çapraz taşır.',
  S(5, h=145) + ff('B + C = 90°', 'BAH = C', 'HAC = B') + '<div>Şekilde aynı renkli açılar eşittir.</div>',
  'ABH’de B + BAH = 90°, ABC’de B + C = 90°; öyleyse BAH = C.',
  ('A = 90°, B = 37° ise C kaçtır?', ['90° − 37°'], '53°'),
  ('AH yükseklik, BAH = 2x − 10°, C = x + 15° ise B kaçtır? (A = 90°)', ['2x − 10 = x + 15, x = 25', 'B = 90° − 40°'], '50°'),
  [('A = 90°, AH ⊥ BC, C = 28° ise BAH kaçtır?', '28°'),
   ('Dik üçgende bir dar açı diğerinin 2 katı ise büyük dar açı kaçtır?', '60°'),
   ('A = 90°, B = 70°, AH yükseklik, AD açıortay (H, D ∈ BC) ise HAD açısı kaçtır?', '25°')],
  ('AH yükseklikse BAH hangi açıya eşittir?', 'Eşitlik çaprazdır.', 'BAH = B', 'BAH = C')),
 sayfa(6, 'Ok Ucu (İçbükey Dörtgen) ve Yıldız', 'Ok ucunda içe çöken D köşesinin dışa bakan açısı, diğer üç açının toplamıdır. Beş köşeli yıldızın uç açıları toplamı 180°’dir (düzgün yıldızda her uç 36°).',
  S(6, h=165) + ff('BDC = a + b + c', 'a + b + c + d + e = 180°') + '<div>D’deki iç bölge açısı 360° − (a + b + c) olur.</div>',
  'A’dan D’ye doğru çizersen iki dış açı kuralı toplanır. Yıldızda dış açı kuralı uçları tek bir üçgende toplar.',
  ('Ok ucunda a = 40°, b = 35°, c = 25° ise BDC kaçtır?', ['40° + 35° + 25°'], '100°'),
  ('Ok ucunda a = 40°, b = x + 0°, c = 2x ve BDC = 130° ise x kaçtır?', ['40° + 3x = 130°'], 'x = 30°'),
  [('Ok ucunda a = 50°, b = 20°, c = 30° ise BDC kaçtır?', '100°'),
   ('Yıldızın dört uç açısı 40°, 30°, 50°, 35° ise beşincisi kaçtır?', '25°'),
   ('Ok ucunda a = 30°, BDC = 120° ve b = c ise b kaçtır?', '45°')],
  ('Beş köşeli yıldızın uç açıları toplamı?', 'Dış açılarla karıştırma.', '360°', '180°')),
 sayfa(7, 'Kelebek Kuralı', 'İki doğru kesişip kelebek biçiminde iki üçgen oluşturursa, bir kanattaki iki açının toplamı öbür kanattakine eşittir.',
  S(7, h=165) + ff('a + b = c + d') + '<div>Karşılıklı kenarlar paralelse iç ters açılardan a = d ve b = c olur.</div>',
  'Kesişimdeki ters açılar eşittir. İki üçgende de kalan iki açının toplamı 180° − (o açı) eder.',
  ('a = 35°, b = 45°, c = 30° ise d kaçtır?', ['80° = 30° + d'], '50°'),
  ('a = 2x, b = 30°, c = x + 20°, d = 40° ise x kaçtır?', ['2x + 30° = x + 60°'], 'x = 30°'),
  [('a = 60°, b = 40°, c = 55° ise d kaçtır?', '45°'),
   ('AB ∥ CD, a = 50°, b = 40° ise c kaçtır?', '40°'),
   ('a = x + 15°, b = 2x, c = 70°, d = x + 5° ise x kaçtır?', '30°')],
  ('Kelebekte hangi toplamlar eşittir?', 'Aynı üçgenin iki açısı aynı tarafa yazılır.', 'a + c = b + d', 'a + b = c + d')),
 sayfa(8, 'Kenar–Açı İlişkisi', 'Üçgende büyük kenarın karşısında büyük açı, küçük kenarın karşısında küçük açı bulunur.',
  S(8, h=165) + ff('A < B < C  ⇔  a < b < c'),
  'Pergelin kolları açıldıkça uçları arasındaki uzaklık büyür; açı büyüdükçe karşısındaki kenar uzar.',
  ('A = 50°, B = 60°, C = 70° ise en uzun ve en kısa kenar hangisidir?', ['En büyük C, en küçük A'], 'en uzun AB, en kısa BC'),
  ('B = 40°, C = 75° ise kenarları küçükten büyüğe sırala.', ['A = 65°, B &lt; A &lt; C'], '|AC| &lt; |BC| &lt; |AB|'),
  [('|AB| = 7, |BC| = 9, |AC| = 5 ise en büyük açı hangisidir?', 'A'),
   ('|AB| &lt; |BC| &lt; |AC| ise açıları büyükten küçüğe sırala.', 'B &gt; A &gt; C'),
   ('|AB| = |AC| ve A = 70° ise üçgenin en uzun kenarı hangisidir?', 'BC')],
  ('En uzun kenar AB ise en büyük açı hangisi?', 'Kenarın karşısındaki açıya bak, komşusuna değil.', 'A', 'C')),
]
B[5] = B[5].replace('b = x + 0°', 'b = x')
# ---------- Sen dene şekilleri ----------
from ciz import *
def uu(B, C, a='', b='', c='', **k):
    f = ucgen(B, C, **k)
    for v, p, q, m in (('A', 'B', 'C', a), ('B', 'A', 'C', b), ('C', 'A', 'B', c)):
        if m:
            f.a(v, p, q, m)
    return f
def dis1():
    f = ucgen(52, 67).p('D', 15, 0).l('C', 'D')
    return f.a('A', 'B', 'C', '61°').a('B', 'A', 'C', '52°').a('C', 'A', 'D', '?')
def dis2():
    f = ucgen(50, 80, h=108)
    A = f.pt['A']; f.p('D', ara((0, 0), A, 1.45)).l('A', 'D')
    return f.a('A', 'D', 'C', '130°').a('B', 'A', 'C', '50°').a('C', 'A', 'B', '?')
def dis3():
    f = ucgen(60, 20, h=100)   # iç açılar 100, 60, 20
    A = f.pt['A']
    f.p('_x', ara((0, 0), A, 1.4)).p('_y', -4, 0).p('_z', ara(A, (10, 0), 1.3))
    f.l('A', '_x').l('B', '_y').l('C', '_z')
    return f.a('A', '_x', 'C', '2k', r=9).a('B', '_y', 'A', '3k', r=9).a('C', '_z', 'B', '4k', r=9)
def zincir():
    al = 18
    f = F(h=80).p('A', 0, 0).p('B', 1, 0)
    C = pol((0, 0), al, 2*cos(R(al))); D = (1+2*cos(R(2*al)), 0); E = pol(D, 3*al, 1)
    f.p('C', C, yon=110).p('D', D).p('E', E)
    f.l('A', 'D').l('A', 'E').l('B', 'C').l('C', 'D').l('D', 'E')
    for u, v in (('A', 'B'), ('B', 'C'), ('C', 'D'), ('D', 'E')):
        f.e(u, v)
    return f.a('A', 'B', 'C', '', r=12).y('A', 'A = 18°', -8, -22).a('C', 'D', 'E', '?', r=9)
def a36():
    f = uc(kose(6.18, 10, 10), C=(6.18, 0), h=100)
    f.p('D', kesis((0, 0), 36, (6.18, 0), 108), yon=0).l('B', 'D')
    return f.e('A', 'D').e('B', 'D').e('B', 'C').a('A', 'B', 'C', '?', r=18)
def icdis():
    A = kesis((0, 0), 60, (10, 0), 110)
    E = kesis((0, 0), 30, (10, 0), 55)
    f = uc(A, h=100).p('_d', 17, 0).p('E', E).l('C', '_d').l('B', 'E', 'C')
    return f.a('A', 'B', 'C', '50°').a('E', 'B', 'C', '', r=16).y('E', '?', -24, 2)
def disdis():
    A = kesis((0, 0), 60, (10, 0), 110)
    E = kesis((0, 0), 300, (10, 0), 235)
    f = uc(A, h=112).p('E', E).p('_x', pol((0, 0), 240, 6)).p('_y', pol((10, 0), 290, 6))
    f.l('B', '_x').l('C', '_y').l('B', 'E', 'C')
    return f.a('A', 'B', 'C', '50°').a('E', 'B', 'C', '?', r=12)
def yuk_ac():
    A = kesis((0, 0), 70, (10, 0), 140)
    f = uc(A, h=108).p('H', A[0], 0).p('D', kesis(A, 180+70+35, (0, 0), 0))
    f.l('A', 'H').l('A', 'D', renk=VURGU).d('H', 'A', 'C')
    return f.a('B', 'A', 'C', '70°').a('C', 'A', 'B', '40°').a('A', 'H', 'D', '', r=20).y('A', '?', 12, 36)
def dik_h(B, mb='', mc='', mh='', **k):
    f = ucgen(B, 90-B, **k)
    A = f.pt['A']
    f.p('H', A[0], 0).l('A', 'H').d('A', 'B', 'C').d('H', 'A', 'C')
    if mb: f.a('B', 'A', 'C', mb)
    if mc: f.a('C', 'A', 'B', mc)
    if mh: f.a('A', 'B', 'H', mh, r=15)
    return f
def had():
    f = dik_h(70, mb='70°', h=108)
    A = f.pt['A']
    f.p('D', kesis(A, 180+70+45, (0, 0), 0)).l('A', 'D', renk=VURGU)
    return f.a('A', 'H', 'D', '', r=22).y('A', '?', 14, 36)
def dik2():
    f = ucgen(60, 30).d('A', 'B', 'C')
    return f.a('C', 'A', 'B', 'x', r=18).a('B', 'A', 'C', '2x')
def ok(a, b, c, ma, mb, mc, md):
    A = (0, 0); Bp = pol(A, 270-a/2, 10); Cp = pol(A, 270+a/2, 10)
    D = kesis(Bp, 90-a/2-b, Cp, 90+a/2+c)
    f = F(h=110).p('A', A).p('B', Bp).p('C', Cp).p('D', D, yon=90, gizli=True)
    f.l('A', 'B', 'D', 'C', 'A')
    return f.a('A', 'B', 'C', ma, r=16).a('B', 'A', 'D', mb).a('C', 'A', 'D', mc).a('D', 'B', 'C', md, r=10)
def yildiz():
    f = F(h=112)
    for i in range(5):
        f.p(f'_{i}', pol((0, 0), 90+72*i, 10))
    f.l('_0', '_2', '_4', '_1', '_3', '_0')
    for i, m in enumerate(('?', '40°', '30°', '50°', '35°')):
        dis_ = 90+72*i
        f.p(f'_m{i}', pol((0, 0), dis_, 13)).y(f'_m{i}', m, 0, 0)
    return f
def kelebek(a, b, c, d, ma, mb, mc, md):
    w = 180-a-b
    OA = 5; OB = OA*sin(R(a))/sin(R(b)); OC = 5; OD = OC*sin(R(c))/sin(R(d))
    f = F(h=96).p('_O', 0, 0).p('A', pol((0, 0), 180-w/2, OA)).p('B', pol((0, 0), 180+w/2, OB))
    f.p('C', pol((0, 0), w/2, OC)).p('D', pol((0, 0), -w/2, OD))
    f.l('A', 'B', 'C', 'D', 'A')
    return f.a('A', 'B', 'D', ma).a('B', 'A', 'C', mb).a('C', 'B', 'D', mc).a('D', 'A', 'C', md)
def k795():
    f = uc(kose(9, 5, 7), C=(9, 0))
    return f.s('A', 'B', '7').s('B', 'C', '9').s('A', 'C', '5')

SEK = [
 [uu(55, 42).a('A', 'B', 'C', '').a('B', 'A', 'C', '').a('C', 'A', 'B', '').y('A', '83°', 24, 0).y('B', '55°', -26, 0).y('C', '?', 18, 0), uu(40, 60).a('A', 'B', 'C', '').a('B', 'A', 'C', '').a('C', 'A', 'B', '').y('A', '3x−10°', 36, 0).y('B', 'x+10°', -34, 0).y('C', '2x', 24, 0), uu(40, 60, '?', 'y', 'y+20°')],
 [dis1(), dis2(), dis3()],
 [uu(35, 35, '?', '35°', '35°').e('A', 'B').e('A', 'C'), zincir(), a36()],
 [icdis(), disdis(), yuk_ac()],
 [dik_h(62, mc='28°', mh='?'), dik2(), had()],
 [ok(50, 20, 30, '50°', '', '', '?').y('B', '20°', -26, -8).y('C', '30°', 26, -8), yildiz(), ok(30, 45, 45, '30°', 'b', 'c', '120°')],
 [kelebek(60, 40, 55, 45, '60°', '40°', '55°', '?'), kelebek(50, 40, 40, 50, '50°', '40°', '?', ''), kelebek(45, 60, 70, 35, '', '', '', '').y('A', 'x+15°', -36, 8).y('B', '2x', -24, -4).y('C', '70°', 30, 8).y('D', 'x+5°', 34, -4)],
 [k795(), uc(kose(6, 8, 5), C=(6, 0)), uu(55, 55, '70°').e('A', 'B').e('A', 'C')],
]
# Şekil yalnız metinden anlaşılmayan sorularda
TUT = '3.2 3.3 4.1 5.3 6.1 6.3 7.1 7.2 7.3'.split()
SEK = [[f if f'{i}.{j}' in TUT else None for j, f in enumerate(u, 1)] for i, u in enumerate(SEK, 1)]
B = ekle(B, SEK)
yaz_ozet(D, 'tyt-ucgende-acilar-konu-ozeti', 'Üçgende Açılar',
    ['İç açılar', 'Dış açılar', 'İkizkenar ve eşkenar', 'Açıortaylar', 'Dik üçgen', 'Ok ucu ve yıldız', 'Kelebek', 'Kenar–açı'], B, geometri=True)
