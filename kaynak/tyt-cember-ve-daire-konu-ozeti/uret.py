"""TYT Geometri konu özeti: Çember ve Daire (yeni düzen, sayfa başına bir konu)."""
import os, sys
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(D, '..', 'tyt-dogruda-acilar-konu-ozeti')); sys.dont_write_bytecode = True
from cizim import *
from ciz import *
S = sekiller(D)
renk = lambda s: s.replace('#1e3fd8', '#1f40d9')
R_ = lambda no, j=0, h=165, w=560: renk(S(no, j, h, w))
E = lambda no, j, m='', h=150: renk(S(no, j, h, 300)) + f'<div>{m}</div>'
iki = lambda no: f'<div style="display:flex;gap:14px;justify-content:center;align-items:center">{R_(no, 0, 140, 260)}{R_(no, 1, 140, 260)}</div>'

from math import acos

es(2*sqrt(25-9), 8); es(sqrt(169-144), 5); es(sqrt(100-36)-sqrt(100-64), 2)
es(100/2, 50); es(90-35, 55); es(2*(2*30-5), 3*30+20)
es((50+70)/2, 60); es((100-30)/2, 35); es(180-75, 105)
es(2*5+1, 5+6); es(7+10-9, 8); es(24/12, 2)
es(4*6/3, 8); es(3*8/4, 6); es(64/4-4, 12)
es(2*6, 12); es(2*9*120/360, 6); es(10*3*60, 1800)
es(36*60/360, 6); es(25-9, 16); es(16/4, 4); es(4*4/2, 8)
es(70/2, 35); es(4*9/3, 12); es(2*9*40/360, 2)

def cm(r=5, h=104):
    return F(h=h).p('O', 0, 0, yon=90).o('O', r).p('_o', 0, 0)
def on(f, **acilar):
    for n, t in acilar.items():
        f.p(n, pol((0, 0), t, 5))
    return f
def kirisler(h1, h2=None):
    f = cm(h=112); t = degrees(__import__('math').asin(h1/5))
    on(f, A=180-t if h1 else 180, B=t).l('A', 'B').p('H', 0, h1, yon=90).l('O', 'H', kesik=True).d('H', 'O', 'B')
    return f
def teget(u=12, v=None):
    """P dışında, O merkezli çembere iki teğet."""
    f = cm(h=100); t = degrees(acos(5/11))
    return on(f, A=180-t, B=180+t).p('P', -11, 0).l('A', 'P', 'B').l('A', 'O', 'B', kesik=True).d('A', 'O', 'P').d('B', 'O', 'P')
def kesenler():
    f = cm(h=104).p('P', -12, 0)
    on(f, B=35, D=325)
    def ikinci(Q):
        px, py = -12, 0; dx, dy = Q[0]-px, Q[1]-py
        a = dx*dx+dy*dy; b = 2*(px*dx+py*dy); c = px*px+py*py-25
        t = (-b-sqrt(b*b-4*a*c))/(2*a)
        return (px+t*dx, py+t*dy)
    f.p('A', ikinci(f.pt['B']), yon=110).p('C', ikinci(f.pt['D']), yon=250)
    return f.l('P', 'A', 'B').l('P', 'C', 'D')
def tk():
    f = cm(h=104).p('P', -10, -5).p('T', 0, -5)
    A = (-10+20*.4, -5+10*.4)   # doğru P→(10, 5)
    px, py = -10, -5; dx, dy = 9, 7.2; a = dx*dx+dy*dy; b = 2*(px*dx+py*dy); c = px*px+py*py-25; d = sqrt(b*b-4*a*c)
    f.p('A', px+(-b-d)/(2*a)*dx, py+(-b-d)/(2*a)*dy, yon=110).p('B', px+(-b+d)/(2*a)*dx, py+(-b+d)/(2*a)*dy)
    return f.l('P', 'A', 'B').l('P', 'T')
def yazi(f, x, y, m):
    n = f'_m{len(f.pt)}'
    return f.p(n, x, y).y(n, m)
def tur(m):
    f = F(h=80).p('_a', 0, 0).p('_b', 30, 0).l('_a', '_b').p('_c', 4, 3).p('_d', 26, 3).o('_c', 3).o('_d', 3).l('_c', '_d', kesik=True)
    return yazi(f, 15, 1.4, m)
def dilim(t, m, rm, h=96):
    f = F(h=h).p('O', 0, 0, yon=270).p('A', pol((0, 0), 90-t/2, 6)).p('B', pol((0, 0), 90+t/2, 6))
    pts = ['A'] + [f'_{i}' for i in range(1, 16)] + ['B']
    for i in range(1, 16):
        f.p(f'_{i}', pol((0, 0), 90-t/2+t*i/16, 6))
    return f.l('O', *pts, 'O').a('O', 'A', 'B', m, r=12).s('O', 'A', rm)

def s18():
    f = on(cm(), A=215, B=325, C=90).l('C', 'A').l('C', 'B').a('C', 'A', 'B', 'x')
    return yazi(f, 0, -6.3, '70°')
def kd():
    return on(cm(), A=140, B=215, C=340, D=50).l('A', 'B', 'C', 'D', 'A')

SEKIL = {
 '1.1': kirisler(3).s('A', 'O', '5').s('O', 'H', '3'),
 '1.2': kirisler(2).s('O', 'B', '13').s('A', 'B', '24', t=.3),
 '1.3': on(cm(h=116), A=217, B=323, C=233, D=307).l('A', 'B').l('C', 'D').p('_H', 0, -4).l('O', '_H', kesik=True).s('A', 'B', '16').s('C', 'D', '12'),
 '2.1': on(cm(), A=220, B=320, C=90).l('O', 'A').l('O', 'B').l('C', 'A', renk=VURGU).l('C', 'B', renk=VURGU).a('O', 'A', 'B', '100°').a('C', 'A', 'B', '?'),
 '2.2': on(cm(), A=180, B=0, C=70).l('A', 'B').l('A', 'C', 'B').a('A', 'B', 'C', '35°', r=16).a('B', 'C', 'A', '?'),
 '2.3': on(cm(), A=215, B=325, C=90).l('O', 'A').l('O', 'B').l('C', 'A', renk=VURGU).l('C', 'B', renk=VURGU).a('O', 'A', 'B', '3x+20°').a('C', 'A', 'B', '2x−5°', r=18),
 '3.1': yazi(yazi(on(cm(), A=150, B=30, C=210, D=330).l('A', 'D').l('C', 'B').p('_P', 0, 0).a('_P', 'D', 'B', 'x', r=10), 0, 6.4, '50°'), 0, -6.4, '70°'),
 '3.2': yazi(yazi(on(cm(), A=50, B=310, C=15, D=345).p('P', -11, 0).l('P', 'A').l('P', 'B').a('P', 'B', 'A', 'x', r=20), 6.8, 0, '100°'), -3.2, 0, '30°'),
 '3.3': kd().a('A', 'D', 'B', '75°').a('C', 'B', 'D', '?'),
 '4.1': teget().s('P', 'A', '2x+1').s('P', 'B', 'x+6'),
 '4.2': F(h=104).p('O', 0, 0, gizli=True).o('O', 4).p('A', -5.2, 4).p('B', 4.6, 4).p('C', kesis((4.6, 4), 2*degrees(atan2(4, 4.6))+180, (0, -4), 0)).p('D', kesis((-5.2, 4), 180+2*degrees(atan2(4, -5.2)), (0, -4), 0)).c('A', 'B', 'C', 'D').s('A', 'B', '7').s('B', 'C', '9').s('C', 'D', '10').s('D', 'A', 'x'),
 '4.3': F(h=104).p('A', 0, 0).p('B', 8, 0).p('C', 0, 6).c('A', 'B', 'C').d('A', 'B', 'C').p('O', 2, 2, yon=45).o('O', 2).p('_T', 2, 0).l('O', '_T', renk=VURGU).s('A', 'B', '8', t=.7).s('A', 'C', '6', t=.7).s('B', 'C', '10').s('O', '_T', 'r'),
 '5.1': on(cm(), A=160, B=340, C=230, D=50).l('A', 'B').l('C', 'D').p('P', kesis(pol((0, 0), 160, 5), -10, pol((0, 0), 230, 5), 50), yon=100).s('A', 'P', '4').s('P', 'B', '6').s('C', 'P', '3').s('P', 'D', 'x'),
 '5.2': kesenler().s('P', 'A', '3').s('A', 'B', '5').s('P', 'C', '4').s('C', 'D', 'x'),
 '5.3': tk().s('P', 'T', '8').s('P', 'A', '4').s('A', 'B', 'x'),
 '6.1': on(cm(), A=20).l('O', 'A', renk=VURGU).s('O', 'A', '6'),
 '6.2': dilim(120, '120°', '9'),
 '6.3': tur('10 tur = ? (çap 60 cm)'),
 '7.1': dilim(60, '60°', '6'),
 '7.2': cm().o('O', 3).p('A', 5, 0).p('B', pol((0, 0), 135, 3)).l('O', 'A', renk=VURGU).l('O', 'B').s('O', 'B', '3').y('A', '5', -12, -8),
 '7.3': on(cm(), A=0, B=90).l('O', 'A').l('O', 'B').l('A', 'B', renk=VURGU).d('O', 'A', 'B').s('O', 'A', '4'),
 '8.1': s18(),
 '8.2': kesenler().s('P', 'A', '4').s('A', 'B', '5').s('P', 'C', '3').y('P', '|PD| = x', 40, 34),
 '8.3': dilim(40, '40°', '9'),
}

for n_ in ('3.1', '3.2', '3.3', '5.1', '5.2', '5.3', '8.1', '8.2'):
    SEKIL[n_].gizle = True

def satir(ad, j, f):
    return f'<div style="display:flex;align-items:center;gap:8px">{R_(3, j, 100, 170)}<div style="font-size:12.5px;text-align:left"><b>{ad}</b><br>{f}</div></div>'
def satir5(no, ad, j, f):
    return f'<div style="text-align:center;font-size:12px">{R_(no, j, 120, 190)}<div><b>{ad}</b><br>{f}</div></div>'
izgara = lambda xs: '<div style="display:flex;gap:6px 14px;justify-content:center;flex-wrap:wrap">' + ''.join(xs) + '</div>'

B = [
 sayfa(1, 'Kiriş ve Merkez', 'Merkezden kirişe inen dikme kirişi ortalar. Eşit kirişler merkeze eşit uzaklıktadır; en uzun kiriş çaptır.',
  R_(1) + ff('r² = d² + k²', '|AH| = |HB|'),
  'OAB ikizkenar üçgendir (iki kenarı yarıçap); tepeden inen dikme tabanı ortalar.',
  (E(1, 1, 'x kaç birim?'), ['10² = 6² + (x / 2)²'], '16'),
  (E(1, 2, '[AB] ∥ [CD], x = ?'), ['13² − 5² = 12², 13² − 12² = 5²', '12 + 5'], '17'),
  [('Yarıçap 5, kirişin merkeze uzaklığı 3 ise kirişin uzunluğu?', '8'),
   ('Yarıçap 13, kiriş 24 ise merkeze uzaklık?', '5'),
   ('Yarıçap 10; merkezin aynı yanında paralel 16 ve 12 kirişleri. Aralarındaki uzaklık?', '2')],
  ('Dik üçgende kirişin ne kadarı kullanılır?', 'Dikme kirişi ikiye böler.', 'tamamı', 'yarısı')),
 sayfa(2, 'Merkez ve Çevre Açı', 'Merkez açı gördüğü yaya eşittir; çevre açı o yayın yarısıdır.',
  iki(2) + ff('merkez açı = yay', f"çevre açı = {k('yay', 2)}") + '<div style="font-size:12px">Aynı yayı gören çevre açılar eşit, <b>çapı gören çevre açı 90°</b>.</div>',
  'Merkezi köşeye birleştirince ikizkenar üçgenler oluşur; dış açı taban açısının iki katıdır.',
  (E(2, 2, 'x kaç derece?'), ['x = 130° / 2'], '65°'),
  (E(2, 3, '[AB] çap, x = ?'), ['ACB = 90°, ABC = 52°', 'aynı yayı görür'], '52°'),
  [('Aynı yayı gören merkez açı 100° ise çevre açı?', '50°'),
   ('[AB] çap, C çember üstünde, A açısı 35° ise B açısı?', '55°'),
   ('Aynı yayı gören merkez açı 3x + 20°, çevre açı 2x − 5°. x = ?', '30°')],
  ('Merkez açı yayın yarısı mı?', 'Yarıya inen çevre açıdır.', 'merkez = yay / 2', 'çevre = yay / 2')),
 sayfa(3, 'Diğer Açılar', 'Aranan açıyı önce gördüğü yaylara bağla.',
  izgara([satir('Teğet – kiriş açı', 0, 'α = yay / 2'), satir('İç açı', 1, 'α = (x + y) / 2'), satir('Dış açı', 2, 'α = (x − y) / 2'), satir('Kirişler dörtgeni', 3, 'α + β = 180°')]),
  'İç ve dış açı, bir üçgenin iki çevre açısının toplamı ya da farkıdır.',
  (E(3, 4, 'x kaç derece?'), ['x = (110° − 40°) / 2'], '35°'),
  (E(3, 5, 'x kaç derece?'), ['(2x + 10°) + (x + 20°) = 180°'], '50°'),
  [('Kesişen iki kirişin gördüğü yaylar 50° ve 70°. Aradaki açı?', '60°'),
   ('Dıştaki noktadan iki kesen; yaylar 100° ve 30°. Açı?', '35°'),
   ('Kirişler dörtgeninde A açısı 75° ise C açısı?', '105°')],
  ('Köşesi merkezde olan dörtgende de toplam 180° mi?', 'Dört köşe de çember üstünde olmalı.', 'köşe merkezde', 'köşeler çemberde')),
 sayfa(4, 'Teğet', 'Yarıçap, teğete değme noktasında diktir. Bir noktadan çizilen iki teğet parçası eşittir.',
  iki(4) + ff('|PA| = |PB|', 'a + c = b + d', 'Alan = u · r') + '<div style="font-size:12px">Alan bağıntısında <b>u yarı çevredir</b>.</div>',
  'Her köşeden çıkan iki teğet parçası eşit olduğundan karşılıklı kenar toplamları eşitlenir.',
  (E(4, 2, '[PA teğet, x = ?'), ['x² + 5² = 13²'], '12'),
  (E(4, 3, 'x kaç birim?'), ['9 + 11 = 12 + x'], '8'),
  [('P’den teğetler: |PA| = 2x + 1, |PB| = x + 6. x = ?', '5'),
   ('Teğetler dörtgeninde sırayla kenarlar 7, 9, 10, x. x = ?', '8'),
   ('Kenarları 6, 8, 10 olan üçgenin iç teğet yarıçapı?', '2')],
  ('Teğetler dörtgeninde hangi kenarlar toplanır?', 'Karşılıklı olanlar.', 'a + b = c + d', 'a + c = b + d')),
 sayfa(5, 'Çemberde Uzunluk', 'Her uzunluğu P noktasından başlat.',
  izgara([satir5(5, 'İki kiriş', 0, '|PA| · |PB| = |PC| · |PD|'), satir5(5, 'İki kesen', 1, '|PA| · |PB| = |PC| · |PD|'), satir5(5, 'Teğet ve kesen', 2, '|PT|² = |PA| · |PB|')]),
  'Oluşan üçgenler benzerdir (aynı yayı gören açılar); orantıdan çarpım eşitliği çıkar.',
  (E(5, 3, 'x kaç birim?'), ['3 · 8 = 4 · x'], '6'),
  (E(5, 4, '[PT teğet, x = ?'), ['x² = 4 · (4 + 5)'], '6'),
  [('P’de kesişen kirişler: |PA| = 4, |PB| = 6, |PC| = 3. |PD| = ?', '8'),
   ('İki kesen: |PA| = 3, |AB| = 5, |PC| = 4. |CD| = ?', '2'),
   ('[PT teğet, |PT| = 8, |PA| = 4. Kesende |AB| = ?', '12')],
  ('Parçalar toplanır mı?', 'Çarpılır.', '|PA| + |PB|', '|PA| · |PB|')),
 sayfa(6, 'Çevre ve Yay', 'Tekerlek bir turda çevresi kadar yol alır. Yay, çemberin α / 360° kadarıdır.',
  iki(6) + ff('Çevre = 2πr', f"l = 2πr · {k('α', '360°')}"),
  '360°’lik tam yay çevredir; α derecelik yay onun aynı oranda parçasıdır.',
  (E(6, 2, '|AB yayı| = x = ?'), ['x = 2π · 9 · 80 / 360'], '4π'),
  (E(6, 3, 'r = 30 cm, π = 3, x = ?'), ['x = 5 · 2 · 3 · 30'], '900 cm'),
  [('Yarıçapı 6 olan çemberin çevresi?', '12π'),
   ('Yarıçap 9, merkez açı 120° ise yay uzunluğu?', '6π'),
   ('Çapı 60 cm tekerlek 10 turda kaç cm gider? (π = 3)', '1800')],
  ('Tur sayısı nasıl bulunur?', 'Yol, çevreye bölünür.', 'yol / r', 'yol / 2πr')),
 sayfa(7, 'Daire ve Alan', 'Dairenin alanı πr²’dir. Dilim, halka ve parça bundan bulunur.',
  izgara([satir5(7, 'Daire dilimi', 0, 'πr² · α / 360° = l · r / 2'), satir5(7, 'Halka', 1, 'π (R² − r²)'), satir5(7, 'Daire parçası', 2, 'dilim − üçgen AOB')]),
  'Dilim dairenin açısı oranındaki parçasıdır; halka büyük daireden küçüğü çıkarmaktır.',
  (E(7, 3, 'Boyalı halkanın alanı?'), ['π (7² − 5²)'], '24π'),
  (E(7, 4, 'Boyalı parçanın alanı?'), ['π · 6² / 4 − 6 · 6 / 2'], '9π − 18'),
  [('Yarıçap 6, merkez açı 60° olan dilimin alanı?', '6π'),
   ('Yarıçapları 5 ve 3 olan halkanın alanı?', '16π'),
   ('Yarıçap 4, merkez açı 90°. Daire parçasının alanı?', '4π − 8')],
  ('Halkanın alanı π (R − r)² mi?', 'Alanlar çıkarılır, yarıçaplar değil.', 'π (R − r)²', 'π (R² − r²)')),
 sayfa(8, 'Sık Tuzaklar', 'Açının köşesine, parçanın başladığı noktaya ve çap–yarıçap ayrımına bak.',
  tablo(['Soru', 'Yanlış', 'Doğru'], ['Yay 80°, çevre açı x', 'x = 80°', '80° / 2 = 40°'], ['|PA| = 3, |AB| = 5, |PC| = 4, |PD| = x', '3 · 5 = 4 · x', '3 · 8 = 4 · x, x = 6'],
        ['Dilimin çevresi (r = 6, 60°)', '2π', '2π + 6 + 6'], ['Dairenin alanı (çap 10)', 'π · 10²', 'π · 5²']),
  'Her kuralın ölçüsü bellidir: çevre açı yayın yarısı, kuvvette parçalar P’den, alanda yarıçap.',
  (E(8, 0, 'x kaç derece?'), ['x = 80° / 2'], '40°'),
  (E(8, 2, 'Dilimin çevresi?'), ['2π + 6 + 6'], '2π + 12'),
  [('70°’lik yayı gören çevre açı kaç derecedir?', '35°'),
   ('İki kesen: |PA| = 4, |AB| = 5, |PC| = 3. |PD| = ?', '12'),
   ('Yarıçap 9, merkez açı 40° olan dilimin çevresi?', '2π + 18')],
  ('Alanda çap mı yarıçap mı?', 'Formüllere yarıçap yazılır.', 'π · çap²', 'π · r²')),
]

SEK = [[SEKIL.get(f'{i}.{j}') for j in (1, 2, 3)] for i in range(1, len(B)+1)]
for f_ in SEK[0]:
    if f_: f_.H = min(f_.H, 74)
for s_ in SEK:
    for f_ in s_:
        if f_: f_.ad = [a_ for a_ in f_.ad if not (a_[0] == 'O' and f_.__dict__.get('gizle'))]
B = ekle(B, SEK)
yaz_ozet(D, 'tyt-cember-ve-daire-konu-ozeti', 'Çember ve Daire',
         ['Kiriş', 'Merkez ve çevre açı', 'Teğet', 'Çemberde uzunluk', 'Çevre ve yay', 'Daire alanı', 'Sık tuzaklar'], B, geometri=True)
