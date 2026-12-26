"""TYT Geometri konu özeti: Katı Cisimler (yeni düzen, sayfa başına bir konu)."""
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

es(sqrt(4+9+36), 7); es(4**3, 64); es(36/6, 6); es(2*(6+12+18), 72)
es(12*5, 60); es((5+12+13)*4, 120); es(2*9+12*7, 102)
es(4*7, 28); es(2*3*4, 24); es(25*6, 150)
es(36*5/3, 60); es(sqrt(16+9), 5); es(100*sqrt(169-25)/3, 400)
es(9*4/3, 12); es(5*13, 65); es(216/360*10, 6); es(36*8/3, 96)
es(4*27/3, 36); es(sqrt(144/4), 6); es(100-36, 64)
es(16*(3/2)**3, 54); es(100/50, 2); es(5*8, 40); es(6*8, 48)
es(144*8/3, 384); es(9*15, 135); es(3*16, 48)

def elips(f, cx, cy, rx, ry, ad, ust=False, kesik_arka=True):
    n = 36
    for i in range(n+1):
        f.p(f'_{ad}{i}', cx+rx*cos(R(i*10)), cy+ry*sin(R(i*10)))
    for i in range(n):
        arka = i < n/2
        if arka and kesik_arka and not ust and i % 2:
            continue
        f.l(f'_{ad}{i}', f'_{ad}{i+1}')
    return f
def yz(f, x, y, m):
    n = f'_m{len(f.pt)}'
    return f.p(n, x, y).y(n, m)
def kutu3(a, b, c, am='', bm='', cm='', d=False, h=104):
    f = F(h=h); ox, oy = b*.55, b*.4
    for n, p in zip('abcd', ((0, 0), (a, 0), (a, c), (0, c))):
        f.p('_'+n, p).p('_'+n+'2', p[0]+ox, p[1]+oy)
    f.c('_a', '_b', '_c', '_d').l('_b', '_b2', '_c2', '_d2', '_d').l('_c', '_c2').l('_a', '_a2', '_b2', kesik=True).l('_a2', '_d2', kesik=True)
    if d:
        f.l('_a', '_c2', renk=VURGU, kesik=True)
    for u, v, m in (('_a', '_b', am), ('_b', '_b2', bm), ('_b2', '_c2', cm)):
        if m: f.s(u, v, m)
    return f
def ucprizma(h=104):
    f = F(h=h)
    for n, p in (('a', (0, 0)), ('b', (6, 0)), ('c', (2, 2.6))):
        f.p('_'+n, p).p('_'+n+'2', p[0], p[1]+6)
    return f.c('_a', '_b', '_c').c('_a2', '_b2', '_c2').l('_a', '_a2').l('_b', '_b2').l('_c', '_c2', kesik=True)
def silindir(r, hh, rm='', hm='', h=108):
    f = F(h=h)
    elips(f, 0, hh, r, r*.3, 'u', ust=True); elips(f, 0, 0, r, r*.3, 'a')
    f.p('_1', -r, 0).p('_2', -r, hh).p('_3', r, 0).p('_4', r, hh).l('_1', '_2').l('_3', '_4')
    f.p('_o', 0, hh).l('_o', '_4', renk=VURGU)
    if rm: f.s('_o', '_4', rm)
    if hm: f.s('_3', '_4', hm)
    return f
def acinim(w, hh):
    f = F(h=92).p('_a', 0, 0).p('_b', 14, 0).p('_c', 14, 6).p('_d', 0, 6).c('_a', '_b', '_c', '_d')
    return f.s('_a', '_b', w).s('_b', '_c', hh)
def koni(r, hh, rm='', hm='', lm='', su=False, h=108):
    f = F(h=h)
    elips(f, 0, 0, r, r*.3, 'a')
    f.p('_T', 0, hh).p('_1', -r, 0).p('_2', r, 0).p('_o', 0, 0).l('_1', '_T', '_2')
    if rm or hm: f.l('_o', '_2', kesik=True).l('_o', '_T', kesik=True).d('_o', '_T', '_2')
    if rm: f.s('_o', '_2', rm, t=.55)
    if hm: f.s('_o', '_T', hm, taraf=1)
    if lm: f.s('_T', '_2', lm)
    return f
def kap(su='6 L'):
    f = F(h=108)
    elips(f, 0, 10, 5, 1.3, 'u', ust=True); elips(f, 0, 5, 2.5, .65, 'm', ust=True)
    f.p('_T', 0, 0).p('_1', -5, 10).p('_2', 5, 10).l('_1', '_T', '_2')
    return yz(yz(f, 7, 2.5, 'h/2'), -6.5, 2.5, su)
def piramit(am='', hm='', yan='', h=108):
    f = F(h=h)
    for n, p in zip('abcd', ((0, 0), (8, 0), (11, 3), (3, 3))):
        f.p('_'+n, p)
    f.p('_T', 5.5, 9).p('_O', 5.5, 1.5).p('_M', 4, 0)
    f.l('_a', '_b', '_c').l('_a', '_d', '_c', kesik=True).l('_a', '_T', '_b').l('_c', '_T').l('_d', '_T', kesik=True)
    if hm: f.l('_T', '_O', kesik=True, renk=VURGU).s('_O', '_T', hm, taraf=1, t=.4)
    if yan: f.l('_T', '_M', renk=VURGU).s('_M', '_T', yan, t=.3)
    if am: f.s('_a', '_b', am, t=.7)
    return f
def kure(rm='', d=None, yarim=False, h=108):
    f = F(h=h).p('O', 0, 0, yon=270)
    if yarim:
        for i in range(19):
            f.p(f'_y{i}', pol((0, 0), 180+10*i, 5))
        f.l(*[f'_y{i}' for i in range(19)])
        elips(f, 0, 0, 5, 1.3, 'e', ust=True)
    else:
        f.o('O', 5)
        elips(f, 0, 0, 5, 1.3, 'e')
    if d:
        r = sqrt(25-d*d)
        elips(f, 0, d, r, r*.22, 'k', ust=True)
        f.p('_c', 0, d).p('_p', r, d).l('O', '_c', kesik=True).l('_c', '_p').l('O', '_p', renk=VURGU)
    else:
        f.p('_r', 5, 0).l('O', '_r', renk=VURGU)
        if rm: f.s('O', '_r', rm)
    return f
def kaptas():
    f = kutu3(7, 5, 9)
    f.p('_s1', 0, 4).p('_s2', 7, 4).p('_s3', 9.75, 6).l('_s1', '_s2', '_s3', renk=VURGU)
    return yz(f, -5, 2, '100 cm³')

SEKIL = {
 '1.1': kutu3(6, 3, 2, '6', '3', '2', d=True), '1.2': kutu3(5, 5, 5, '4', '4', '4'), '1.3': kutu3(5, 3, 4, '3', '2', 'x'),
 '2.1': ucprizma().s('_b', '_b2', '5').y('_a', 'taban alanı 12', 30, 16),
 '2.2': ucprizma().s('_a', '_b', '12').s('_b', '_c', '13').s('_b', '_b2', '4').s('_a', '_c', '5'),
 '2.3': kutu3(3, 3, 7, '3', '3', '7'),
 '3.1': silindir(3, 7, '2', '7'), '3.2': silindir(3, 4, '3', '4'), '3.3': acinim('10π', '6'),
 '4.1': piramit('6', '5'), '4.2': piramit('6', '4', 'x'), '4.3': piramit('10', '', '13'),
 '5.1': koni(3, 4, '3', '4'), '5.2': koni(5, 12, '5', '', '13'),
 '5.3': F(h=104).p('O', 0, 0, yon=90).p('_a', pol((0, 0), 162, 8)).p('_b', pol((0, 0), 18, 8)).l('_a', 'O', '_b').l(*['_a']+[f'_{i}' for i in range(1, 22)]+['_b']) if False else None,
 '6.1': kure('3'), '6.2': kure('R'), '6.3': kure(d=3),
 '7.1': kaptas(), '7.2': None, '7.3': kap(),
 '8.1': piramit('12', '', '10'), '8.2': koni(9, 12, '9', '12'), '8.3': kure('4', yarim=True),
}
def acik(aci, lm, am):
    f = F(h=96).p('O', 0, 0, yon=90)
    a0 = 270-aci/2
    ad = [f'_{i}' for i in range(25)]
    for i, n in enumerate(ad):
        f.p(n, pol((0, 0), a0+aci*i/24, 8))
    f.gizle = True
    return yz(f.l('O', *ad, 'O').s('O', ad[-1], lm), 0, -3.5, am)
SEKIL['5.3'] = acik(216, '10', '216°')
def ikikup():
    f = F(h=92)
    for on_, x0, a in (('s', 0, 3), ('t', 9, 6)):
        for n, p in zip('abcd', ((0, 0), (a, 0), (a, a), (0, a))):
            f.p(f'_{on_}{n}', x0+p[0], p[1]).p(f'_{on_}{n}2', x0+p[0]+a*.45, p[1]+a*.3)
        f.c(*[f'_{on_}{n}' for n in 'abcd']).l(f'_{on_}b', f'_{on_}b2', f'_{on_}c2', f'_{on_}d2', f'_{on_}d').l(f'_{on_}c', f'_{on_}c2')
    return yz(yz(f, 1.5, -1.3, 'V = 5'), 12, -1.3, 'V = ?')
SEKIL['7.2'] = ikikup()

def nt(no, j, m, h=150):
    return E(no, j, m, h)

B = [
 sayfa(1, 'Küp ve Dikdörtgenler Prizması', 'Üç ayrıt her şeyi verir: hacim, alan ve cisim köşegeni.',
  '<div style="display:flex;gap:30px;justify-content:center">' + R_(1, 0, 125, 200) + R_(1, 1, 125, 200) + '</div>' + ff('V = a · b · c', 'A = 2(ab + ac + bc)', 'd = √(a² + b² + c²)') + '<div style="font-size:13px">Küpte: <b>V = a³, A = 6a², d = a√3</b></div>',
  'Önce tabanın köşegeni, sonra yükseklikle bir kez daha Pisagor uygulanır.',
  (E(1, 2, 'Cisim köşegeni x = ?'), ['x² = 3² + 4² + 12²'], '13'),
  (E(1, 3, 'Küpün alanı kaç?'), ['a√3 = 5√3, a = 5', 'A = 6 · 5²'], '150'),
  [('Ayrıtları 2, 3, 6 olan prizmanın cisim köşegeni?', '7'),
   ('Bir ayrıtı 4 olan küpün hacmi?', '64'),
   ('Ayrıtlar 2, 3, x ve hacim 36. Toplam alan?', '72')],
  ('Cisim köşegeni a√2 mi?', 'a√2 yüz köşegenidir.', 'a√2', 'a√3')),
 sayfa(2, 'Dik Prizma', 'Tabanı yükseklikle çarp. h, iki taban arasındaki uzaklıktır.',
  iki(2) + ff('V = taban alanı · h', 'yanal alan = taban çevresi · h', 'toplam = yanal + 2 · taban'),
  'Prizma aynı tabanın h kadar üst üste dizilmesidir; yan yüzler açılınca bir dikdörtgen olur.',
  (E(2, 2, 'Yanal alan kaç?'), ['(3 + 4 + 5) · 10'], '120'),
  (E(2, 3, 'Düzgün altıgen prizma, V = ?'), ['6 · (2²√3 / 4) · 5'], '30√3'),
  [('Taban alanı 12, yüksekliği 5 olan prizmanın hacmi?', '60'),
   ('Tabanı 5-12-13 üçgeni, yüksekliği 4 olan prizmanın yanal alanı?', '120'),
   ('Taban ayrıtı 3, yüksekliği 7 olan kare prizmanın toplam alanı?', '102')],
  ('h hangi uzunluk?', 'Üçgen tabanın yüksekliği değil.', 'tabanın yüksekliği', 'iki taban arası')),
 sayfa(3, 'Silindir', 'Yan yüz açılınca dikdörtgen olur; bir kenarı taban çevresidir.',
  iki(3) + ff('V = πr²h', 'yanal = 2πrh', 'toplam = 2πr² + 2πrh'),
  'Dikdörtgen tabanın çevresine sarılır; bu yüzden kenarı 2πr olur.',
  (E(3, 2, 'Hacim kaç?'), ['V = π · 3² · 5'], '45π'),
  (E(3, 3, 'Yanal yüz açınımı, V = ?'), ['2πr = 8π, r = 4, h = 5', 'V = π · 4² · 5'], '80π'),
  [('r = 2, h = 7 olan silindirin hacmi?', '28π'),
   ('r = 3, h = 4 olan silindirin yanal alanı?', '24π'),
   ('Yanal yüzü 10π × 6 dikdörtgen, yükseklik 6. Hacim?', '150π')],
  ('Açınımdaki uzun kenar ne?', 'Taban çevresi.', 'çap (2r)', 'çevre (2πr)')),
 sayfa(4, 'Piramit', 'Kare dik piramitte h içeride, yanal yükseklik h′ yan yüzdedir.',
  R_(4) + ff(f"V = {k('taban alanı · h', 3)}", f"h′² = h² + ({k('a', 2)})²", f"yanal = {k('4 · a · h′', 2)}") + '<div style="font-size:12px">Bu formüller kare dik piramit içindir.</div>',
  'Tepe, taban merkezinin üstündedir; merkezden kenara uzaklık a / 2 olunca dik üçgen oluşur.',
  (E(4, 1, 'Kare piramit, V = ?'), ['V = 6² · 4 / 3'], '48'),
  (E(4, 2, 'h′ = x ve yanal alan?'), ['x² = 12² + 5², x = 13', '4 · 10 · 13 / 2'], '260'),
  [('Taban ayrıtı 6, yüksekliği 5 olan kare piramidin hacmi?', '60'),
   ('Taban ayrıtı 6, yüksekliği 4 ise h′ = x kaç?', '5'),
   ('Taban ayrıtı 10, h′ = 13 olan kare piramidin hacmi?', '400')],
  ('Piramidin hacmi prizma gibi mi?', 'Aynı taban ve yükseklikli prizmanın üçte biridir.', 'a²h', 'a²h / 3')),
 sayfa(5, 'Koni', 'Ana doğru l, dik üçgenden bulunur. Açınımda dilimin yayı taban çevresidir.',
  iki(5) + ff(f"V = {k('πr²h', 3)}", 'l² = r² + h²', 'yanal = πrl', f"{k('α', '360°')} = {k('r', 'l')}"),
  'Dilimin yayı 2πl · α / 360°, tabanın çevresi 2πr’dir; ikisi aynı uzunluktur.',
  (E(5, 2, 'Yanal alan kaç?'), ['x² = 6² + 8², x = 10', 'π · 6 · 10'], '60π'),
  (E(5, 3, 'Koni açınımı, r = ?'), ['120° / 360° = r / 12'], '4'),
  [('r = 3, h = 4 olan koninin hacmi?', '12π'),
   ('r = 5, ana doğrusu 13 olan koninin yanal alanı?', '65π'),
   ('Açınımda merkez açı 216°, l = 10. Koninin hacmi?', '96π')],
  ('Çap 10 ise r kaç?', 'Formüllere yarıçap yazılır.', 'r = 10', 'r = 5')),
 sayfa(6, 'Küre', 'Tek ölçü yeter: yarıçap R. Merkezden d uzaklıktaki kesit, r yarıçaplı dairedir.',
  '<div style="display:flex;gap:14px;justify-content:center">' + R_(6, 0, 115, 180) + R_(6, 1, 115, 180) + R_(6, 2, 115, 180) + '</div>'
  + ff(f"V = {k('4πR³', 3)}", 'Alan = 4πR²', 'yarım küre toplam = 3πR²', 'r² = R² − d²'),
  'Merkez, kesit merkezi ve kesit çemberindeki bir nokta dik üçgen oluşturur.',
  (E(6, 3, 'Kürenin hacmi?'), ['V = 4π · 6³ / 3'], '288π'),
  (E(6, 4, 'Kesit alanı kaç?'), ['r² = 17² − 15² = 64'], '64π'),
  [('R = 3 olan kürenin hacmi?', '36π'),
   ('Yüzey alanı 144π olan kürenin yarıçapı?', '6'),
   ('R = 10, merkeze uzaklığı 6 olan kesitin alanı?', '64π')],
  ('Kesit yarıçapı R mi?', 'Yalnız merkezden geçen kesitte öyledir.', 'r = R', 'r² = R² − d²')),
 sayfa(7, 'Sıvı ve Benzer Cisimler', 'Hacim kaybolmaz, yer değiştirir. Benzer cisimlerde uzunluk k kat ise alan k², hacim k³ kattır.',
  '<div style="display:flex;gap:30px;justify-content:center">' + R_(7, 0, 110, 140) + R_(7, 1, 110, 140) + R_(7, 2, 110, 170) + '</div>'
  + ff(f"Δh = {k('batan hacim', 'taban alanı')}", 'alan oranı k²', 'hacim oranı k³') + '<div style="font-size:12px">Bu formül, su taşmıyor ve cisim tamamen batıyorsa geçerlidir.</div>',
  'Batan cisim kendi hacmi kadar suyu yukarı iter; su, taban alanına yayılır.',
  (E(7, 3, 'Küp batınca su kaç yükselir?'), ['Δh = 6³ / (8 · 9)'], '3'),
  (E(7, 4, 'Benzer koniler, x = ?'), ['x = 16 · (3 / 2)³'], '54'),
  [('Taban alanı 50 cm² olan kapta 100 cm³’lük cisim batıyor. Su kaç cm yükselir?', '2'),
   ('Benzer iki cisimde k = 2, küçüğün hacmi 5. Büyüğünki?', '40'),
   ('Ters koni kapta h/2 yüksekliğinde 6 L su var. Kap kaç L alır?', '48')],
  ('Yarı yükseklikte su, kabın yarısı mı?', 'Hacim k³ ile değişir.', '1/2', '1/8')),
 sayfa(8, 'Sık Tuzaklar', 'Dik yüksekliği, yarıçapı ve yarım cismin kapalı yüzünü kontrol et.',
  tablo(['Soru', 'Yanlış', 'Doğru'], ['Kare piramit (a = 16, h′ = 10)', '16² · 10 / 3', '16² · 6 / 3 = 512'], ['Koni yanal (r = 8, h = 15)', 'π · 8 · 15', 'π · 8 · 17'],
        ['Yarım küre toplam (R = 5)', '2π · 5²', '50π + 25π'], ['Küre: r → 2r, hacim V → x', '2V', '8V']),
  'h içeride, ana doğru ve h′ yüzeydedir; kesilen yüzey toplam alana katılır.',
  (E(8, 0, 'Kare piramidin hacmi?', 120), ['16² · 6 / 3'], '512'),
  (E(8, 1, 'Koninin yanal alanı?', 130), ['π · 8 · 17'], '136π'),
  [('Kare piramitte a = 12, h′ = 10. Hacim?', '384'),
   ('r = 9, h = 12 olan koninin yanal alanı?', '135π'),
   ('R = 4 olan yarım kürenin toplam alanı?', '48π')],
  ('Yarıçap 2 katına çıkarsa hacim?', 'Hacim k³ ile büyür.', '2V', '8V')),
]

SEK = [[SEKIL.get(f'{i}.{j}') for j in (1, 2, 3)] for i in range(1, len(B)+1)]
for f_ in SEK[0]:
    if f_: f_.H = min(f_.H, 74)
for s_ in SEK:
    for f_ in s_:
        if f_: f_.ad = [a_ for a_ in f_.ad if not (a_[0] == 'O' and f_.__dict__.get('gizle'))]
B = ekle(B, SEK)
yaz_ozet(D, 'tyt-kati-cisimler-konu-ozeti', 'Katı Cisimler',
         ['Küp', 'Prizma', 'Silindir', 'Piramit', 'Koni', 'Küre', 'Sık tuzaklar'], B, geometri=True)
