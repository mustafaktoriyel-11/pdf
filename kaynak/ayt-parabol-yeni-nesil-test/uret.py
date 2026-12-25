"""AYT Parabol testi. Kullanım: python3 uret.py && python3 ../bas.py test.html cikti.pdf"""
import os, re, sys
from fractions import Fraction as Fr
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak')); sys.dont_write_bytecode = True
from ayt_test import *

T = Test('ayt-parabol-yeni-nesil-test', 'Parabol',
         ['Grafik yorumu', 'Tepe noktası', 'Denklem yazma', 'Diskriminant ve kökler', 'Parabol–doğru',
          'Öteleme', 'En büyük–en küçük', 'Modelleme'], sure=50)



def kucult(svg, k=.84):
    """Şekli oranını bozmadan küçültür (viewBox aynı kalır)."""
    return re.sub(r'width="([\d.]+)" height="([\d.]+)">',
                  lambda m: f'width="{float(m[1]) * k:g}" height="{float(m[2]) * k:g}">', svg, count=1)


_soru = T.soru
T.soru = lambda *a, **kw: _soru(*a, **{**kw, 'sekil': kucult(kw['sekil'])} if kw.get('sekil') else kw)

izgara = [i / 100 for i in range(-1500, 1501)]
tam = range(-200, 201)


def sec(dogru, *degerler, yaz=str):
    """Sayısal şıklar küçükten büyüğe."""
    assert dogru in degerler
    return [(yaz(d).replace('-', '−'), d) for d in sorted(degerler)]


def v(x):
    """Tam sayıya yakınsa tam sayı."""
    return round(x) if abs(x - round(x)) < 1e-6 else x


def tepe(f):
    """İkinci dereceden f'nin (a, b, c) katsayıları ve tepe noktası."""
    c = f(0); a = (f(1) + f(-1)) / 2 - c; b = (f(1) - f(-1)) / 2
    r = -b / (2 * a)
    return a, b, c, r, f(r)


def bicim(x):
    return str(int(x) if x == int(x) else x).replace('.', ',')


def nk(p):
    return f'({bicim(p[0])}, {bicim(p[1])})'.replace('-', '−')


def nsik(*p):
    return [(nk(q), q) for q in p]


def harf_ad(g, x, y, ad, dx, dy, renk=LACIVERT):
    g.yazi(x, y, ad, renk, 13, 'middle', dx=dx, dy=dy)


# 1
f = lambda x: x * x - 6 * x + 5
_, _, _, r, k = tepe(f)
T.soru('f(x) = x² − 6x + 5 parabolünün tepe noktası aşağıdakilerden hangisidir?',
       nsik((-3, -4), (-3, 4), (3, -4), (3, 4), (6, 5)), dogru=(v(r), v(k)),
       cozum='r = −b/2a = 3, k = f(3) = −4.')

# 2
f = lambda x: x * x - 2 * x - 3
g = Graf(-2.6, 4.6, -4.8, 5.2, 30, 17)
g.egri(f, -1.9, 3.85)
for x, dx in ((-1, -11), (3, 11)):
    g.nokta(x, 0); g.yazi(x, 0, str(x).replace('-', '−'), '#222', 12, dx=dx, dy=16)
g.nokta(0, -3); g.yazi(0, -3, '−3', '#222', 12, 'end', dx=-8, dy=11)
sec2 = [('x² + 2x − 3', lambda x: x * x + 2 * x - 3), ('x² − 2x − 3', lambda x: x * x - 2 * x - 3),
        ('−x² + 2x + 3', lambda x: -x * x + 2 * x + 3), ('x² − 4x + 3', lambda x: x * x - 4 * x + 3),
        ('2x² − 4x − 6', lambda x: 2 * x * x - 4 * x - 6)]
T.soru('Şekilde ikinci dereceden f fonksiyonunun grafiği verilmiştir.',
       [(a, all(h(x) == f(x) for x in (-1, 0, 3))) for a, h in sec2], dogru=True, sekil=g.svg(),
       sor='Buna göre f(x) aşağıdakilerden hangisidir?',
       cozum='f(x) = a(x + 1)(x − 3), f(0) = −3a = −3 → a = 1; f(x) = x² − 2x − 3.')

# 3
f = lambda x: -.5 * (x - 1.5) ** 2 + 3
a, b, c, _, _ = tepe(f)
g = Graf(-1.8, 4.8, -2, 4, 32, 25)
g.egri(f, -1.4, 4.4)
isaret = (a > 0, b > 0, c > 0)
yazi_i = lambda s: ', '.join(f'{h} {"&gt;" if p else "&lt;"} 0' for h, p in zip('abc', s))
T.soru('Şekilde y = ax² + bx + c parabolü verilmiştir.',
       [(yazi_i(s), s == isaret) for s in ((True, True, True), (False, False, True), (False, True, False),
                                           (False, True, True), (False, False, False))],
       dogru=True, sekil=g.svg(), sor='Buna göre a, b ve c’nin işaretleri hangisidir?',
       cozum='Kollar aşağı: a &lt; 0. y eksenini pozitifte keser: c &gt; 0. Tepe sağda: −b/2a &gt; 0 → b &gt; 0.')

# 4
g = Graf(-1.4, 4.8, -1, 6, 32, 21)
g.egri(lambda x: (x - 2) ** 2, -.4, 4.4)
m = [m for m in tam if 16 - 4 * m == 0]
assert m == [4] and all((x - 2) ** 2 == x * x - 4 * x + 4 for x in range(5))
T.soru('Şekildeki y = x² − 4x + m parabolü x eksenine teğettir.',
       sec(4, 4, 8, 12, 16, 20), dogru=m[0], sekil=g.svg(), sor='Buna göre m kaçtır?',
       cozum='Teğet ise Δ = 16 − 4m = 0 → m = 4.')

# 5
f = lambda x: .5 * (x + 2) * (x - 4)
g = Graf(-3.4, 5.4, -5, 4.2, 26, 17)
g.egri(f, -3, 5)
for x, dx in ((-2, -11), (4, 11)):
    g.nokta(x, 0); g.yazi(x, 0, str(x).replace('-', '−'), '#222', 12, dx=dx, dy=16)
n = sum(1 for x in tam if f(x) < 0)
T.soru('Şekilde ikinci dereceden f fonksiyonunun grafiği verilmiştir.',
       sec(n, 4, 5, 6, 7, 8), dogru=n, sekil=g.svg(),
       sor='Buna göre f(x) &lt; 0 eşitsizliğini sağlayan kaç x tam sayısı vardır?',
       cozum='Grafik (−2, 4) aralığında x ekseninin altındadır: −1, 0, 1, 2, 3.')

# 6
f = lambda x: x * x - 6 * x + 5
assert [f(x) for x in (1, 2, 4, 7)] == [0, -3, -3, 12]
T.soru('İkinci dereceden bir f fonksiyonunun bazı değerleri tabloda verilmiştir.',
       sec(f(-1), -3, 0, 5, 8, 12), dogru=f(-1),
       sekil=tablo(['x', '1', '2', '4', '7'], ['f(x)', '0', '−3', '−3', '12']),
       sor='Buna göre f(−1) kaçtır?',
       cozum='f(2) = f(4) olduğundan simetri ekseni x = 3; f(−1) = f(7) = 12.')

# 7
f = lambda x: x * x - 2 * x - 8
kokler = [x for x in tam if f(x) == 0]
alan = Fr((kokler[1] - kokler[0]) * abs(f(0)), 2)
g = Graf(-3.4, 5.4, -10, 4.5, 26, 11)
g.g.append(f'<polygon points="{g.X(-2)},{g.Y(0)} {g.X(4)},{g.Y(0)} {g.X(0)},{g.Y(-8)}" fill="{DOLGU}" stroke="{TURUNCU}" stroke-width="1.6"/>')
g.egri(f, -2.6, 4.6)
for x, y, ad, dx, dy in ((-2, 0, 'A', -10, 17), (4, 0, 'B', 10, 17), (0, -8, 'C', -11, 15)):
    g.nokta(x, y, TURUNCU); harf_ad(g, x, y, ad, dx, dy)
T.soru('y = x² − 2x − 8 parabolü x eksenini A ve B, y eksenini C noktasında kesmektedir.',
       sec(int(alan), 12, 16, 24, 32, 48), dogru=int(alan), sekil=g.svg(),
       sor='Buna göre ABC üçgeninin alanı kaç birimkaredir?',
       cozum='Kökler −2 ve 4, C(0, −8): alan = ½ · 6 · 8 = 24.')

# 8
uy = [k for k in tam if 36 - 4 * k >= 0 and yakin((36 - 4 * k) ** .5, 4)]
assert len(uy) == 1
T.soru('y = x² − 6x + k parabolünün x eksenini kestiği iki nokta arasındaki uzaklık 4 birimdir.<br>Buna göre k kaçtır?',
       sec(uy[0], -7, 4, 5, 8, 13), dogru=uy[0],
       cozum='Kökler 3’e göre simetrik ve farkları 4: 1 ve 5 → k = 1 · 5 = 5.')

# 9
uy = [(b, c) for b in range(-20, 21) for c in range(-20, 21) if -b / 2 == -1 and 1 - b + c == -4]
assert len(uy) == 1
T.soru('y = x² + bx + c parabolünün tepe noktası T(−1, −4) noktasıdır.<br>Buna göre b + c toplamı kaçtır?',
       sec(sum(uy[0]), -5, -1, 1, 3, 5), dogru=sum(uy[0]),
       cozum='−b/2 = −1 → b = 2; f(−1) = c − 1 = −4 → c = −3. b + c = −1.')

# 10
uy = [k for k in tam if 4 + 4 * k == 0]
T.soru('y = 2x + k doğrusu y = x² parabolüne teğettir.<br>Buna göre k kaçtır?',
       sec(uy[0], -4, -2, -1, 1, 4), dogru=uy[0],
       cozum='x² − 2x − k = 0, Δ = 4 + 4k = 0 → k = −1.')

# 11
f = lambda x: -.5 * (x + 1) * (x - 5)
a, _, c, r, _ = tepe(f)
o2 = (f(1) == f(3), f(-2) < f(7), a * c < 0)
dogru_kume = {i for i, p in enumerate(o2, 1) if p}
g = Graf(-2.8, 6.8, -3.9, 5.4, 25, 17)
g.egri(f, -2, 6)
g.cizgi_px(g.X(2), g.Y(0), g.X(2), g.Y(f(2)), GRI, 1, True)
for x, dx in ((-1, -11), (5, 11)):
    g.nokta(x, 0); g.yazi(x, 0, str(x).replace('-', '−'), '#222', 12, dx=dx, dy=-7)
g.isaret_x(2)
T.soru('<p>Şekilde tepe noktasının apsisi 2 olan f(x) = ax² + bx + c parabolü verilmiştir.</p>',
       [('Yalnız I', dogru_kume == {1}), ('Yalnız III', dogru_kume == {3}), ('I ve II', dogru_kume == {1, 2}),
        ('I ve III', dogru_kume == {1, 3}), ('I, II ve III', dogru_kume == {1, 2, 3})],
       dogru=True, sekil=g.svg() + onculler('f(1) = f(3)', 'f(−2) &lt; f(7)', 'a · c &lt; 0'),
       sor='Buna göre ifadelerden hangileri doğrudur?',
       cozum='1 ile 3 eksene eşit uzak (I ✓). 7 eksene daha uzak, f(7) &lt; f(−2) (II ✗). a &lt; 0, c &gt; 0 (III ✓).')

# 12
h = lambda t: -5 * t * t + 20 * t + 1
mx = max(h(i / 100) for i in range(0, 401))
T.soru('Yukarı doğru atılan bir topun t saniye sonra yerden yüksekliği metre cinsinden h(t) = −5t² + 20t + 1 fonksiyonuyla veriliyor.<br>Buna göre top en çok kaç metre yükselir?',
       sec(v(mx), 16, 20, 21, 25, 41), dogru=v(mx),
       cozum='t = −b/2a = 2 → h(2) = −20 + 40 + 1 = 21.')

# 13
x1, x2 = [x for x in tam if x * x == x + 6]
ab2 = (x2 - x1) ** 2 + (x2 * x2 - x1 * x1) ** 2
g = Graf(-4, 4.4, -1, 11.6, 27, 14)
g.egri(lambda x: x * x, -3.3, 3.3)
g.parca((-3.6, 2.4), (4, 10), TURUNCU, 2)
g.nokta(x1, x1 * x1, TURUNCU); g.nokta(x2, x2 * x2, TURUNCU)
harf_ad(g, x1, x1 * x1, 'A', -4, 19); harf_ad(g, x2, x2 * x2, 'B', 13, 14)
s13 = [('5', 25), ('5√2', 50), ('5√3', 75), ('10', 100), ('25', 625)]
T.soru('y = x² parabolü ile y = x + 6 doğrusu şekildeki gibi A ve B noktalarında kesişmektedir.',
       s13, dogru=ab2, sekil=g.svg(), sor='Buna göre |AB| kaç birimdir?',
       cozum='x² − x − 6 = 0 → A(−2, 4), B(3, 9); |AB| = √(25 + 25) = 5√2.')

# 14
f = lambda x: x * x - 4 * x + 1
_, _, _, r, k = tepe(f)
yeni = lambda x: f(x + 3) + 5
_, _, _, r2, k2 = tepe(yeni)
T.soru('y = x² − 4x + 1 parabolü 3 birim sola ve 5 birim yukarı öteleniyor.<br>Buna göre yeni parabolün tepe noktası aşağıdakilerden hangisidir?',
       nsik((-1, -8), (-1, 2), (1, 2), (5, -8), (5, 2)), dogru=(v(r2), v(k2)),
       cozum='Eski tepe (2, −3); yeni tepe (2 − 3, −3 + 5) = (−1, 2).')

# 15 köprü
px = 5.5
kemer = lambda x: 10 - x * x / 40
assert kemer(20) == kemer(-20) == 0 and kemer(0) == 10
c = Cizim(260, 108)
X = lambda x: 130 + x * px
Y = lambda y: 76 - y * px
c.yol(f'M{X(-20)} {Y(0)}Q{X(0)} {Y(20)} {X(20)} {Y(0)}', renk=MAVI, k=2.4)
c.cizgi(10, Y(0), 250, Y(0))
c.cizgi(X(0), Y(0), X(0), Y(10), GRI, 1.2, True)
c.cizgi(X(10), Y(0), X(10), Y(kemer(10)), TURUNCU, 2)
c.yazi(X(0) - 6, Y(4), '10 m', 12, hiza='end')
c.yazi(X(10) - 7, Y(2.5), '?', 14, TURUNCU, 'end')
for x in (-20, 20):
    c.cizgi(X(x), 84, X(x), 96, GRI, 1)
c.cizgi(X(-20), 90, X(-4.5), 90, GRI, 1); c.cizgi(X(4.5), 90, X(20), 90, GRI, 1)
c.yazi(X(0), 94.5, '40 m', 12)
T.soru('Parabol biçimindeki bir köprü kemerinin ayakları arasındaki uzaklık 40 m, en yüksek noktasının zeminden yüksekliği 10 m’dir.',
       sec(kemer(10), 2.5, 5, 6, 7.5, 8, yaz=bicim),
       dogru=kemer(10), sekil=c.svg(),
       sor='Buna göre kemerin, orta noktadan yatayda 10 m uzaklıktaki yüksekliği kaç metredir?',
       cozum='y = 10 − x²/40 → x = 10 için y = 10 − 2,5 = 7,5.')

# 16
uy = [m for m in range(1, 50) if yakin(tepe(lambda x: x * x - 2 * m * x + m + 6)[4], 0)]
assert len(uy) == 1
T.soru('m &gt; 0 olmak üzere f(x) = x² − 2mx + m + 6 fonksiyonunun en küçük değeri 0’dır.<br>Buna göre m kaçtır?',
       sec(uy[0], 2, 3, 6, 9, 12), dogru=uy[0],
       cozum='f(m) = −m² + m + 6 = 0 → (m − 3)(m + 2) = 0 → m = 3.')

# 17
f = lambda x: x * x
q = lambda x: 8 - x * x
g = Graf(-4, 4, -1.6, 10.4, 29, 17)
P = [(0, 0), (2, 4), (0, 8), (-2, 4)]
assert all(f(x) == q(x) == y for x, y in (P[1], P[3])) and q(0) == 8
g.g.append(f'<polygon points="{" ".join(f"{g.X(x)},{g.Y(y)}" for x, y in P)}" fill="{DOLGU}" stroke="{LACIVERT}" stroke-width="1.4"/>')
g.egri(f, -3.1, 3.1); g.egri(q, -3, 3, TURUNCU)
for (x, y), ad, dx, dy in zip(P, 'OBTA', (-11, 13, -10, -13), (16, 5, -7, 5)):
    g.nokta(x, y, LACIVERT); harf_ad(g, x, y, ad, dx, dy)
g.yazi(3.1, f(3.1), 'f', MAVI, 13, 'start', dx=6, dy=6)
g.yazi(3, q(3), 'g', TURUNCU, 13, 'start', dx=7, dy=2)
alan = abs(sum(P[i][0] * P[(i + 1) % 4][1] - P[(i + 1) % 4][0] * P[i][1] for i in range(4))) // 2
T.soru('Şekilde f(x) = x² ve g(x) = 8 − x² parabolleri A ve B noktalarında kesişmektedir. T noktası g’nin tepe noktası, O orijindir.',
       sec(alan, 4, 8, 10, 12, 16), dogru=alan, sekil=g.svg(),
       sor='Buna göre OBTA dörtgeninin alanı kaç birimkaredir?',
       cozum='x² = 8 − x² → A(−2, 4), B(2, 4); T(0, 8). Alan = 8 · 4 / 2 = 16.')

# 18
f = lambda x: (x - 2) ** 2 - 1
g = Graf(-1.4, 5.4, -2.4, 6.4, 32, 19)
g.egri(f, -.6, 4.6)
g.kilavuz(2, -1); g.cizgi_px(g.X(0), g.Y(-1), g.X(2), g.Y(-1), GRI, 1, True)
g.isaret_x(2, '', False); g.yazi(2, 0, '2', '#222', 12, dy=-7)
g.isaret_y(-1); g.nokta(0, 3); g.yazi(0, 3, '3', '#222', 12, 'end', dx=-8, dy=9)
g.nokta(2, -1, TURUNCU); g.yazi(2, -1, 'T', TURUNCU, 13, dy=18)
T.soru('Şekilde tepe noktası T olan y = f(x) parabolü verilmiştir.',
       sec(f(5), 8, 11, 12, 15, 24), dogru=f(5), sekil=g.svg(), sor='Buna göre f(5) kaçtır?',
       cozum='f(x) = a(x − 2)² − 1, f(0) = 3 → a = 1; f(5) = 9 − 1 = 8.')

# 19 duvar kenarı
en = max(x * (60 - 2 * x) for x in range(0, 31))
c = Cizim(220, 112)
c.dik(20, 6, 180, 10, '#c5c9da', GRI, 1)
c.dik(50, 16, 120, 60, '#eaf7f0', '#eaf7f0', 0)
c.yol('M50 16V76H170V16', renk=YESIL, k=2.4)
c.yazi(110, 50, 'bahçe', 12, GRI)
c.yazi(38, 50, 'x'); c.yazi(182, 50, 'x')
c.yazi(110, 96, '60 − 2x')
T.soru('Bir çiftçi, bir kenarı duvar olan dikdörtgen biçimindeki bahçenin diğer üç kenarına toplam 60 m tel çekecektir.',
       sec(en, 450, 600, 675, 900, 1800), dogru=en, sekil=c.svg(),
       sor='Buna göre bahçenin alanı en çok kaç m² olabilir?',
       cozum='A(x) = x(60 − 2x), x = 15 → A = 15 · 30 = 450.')

# 20
uy = [m for m in tam if m * m - 36 < 0]
assert all((min(x * x + m * x + 9 for x in izgara) > 0) == (m in uy) for m in range(-12, 13))
T.soru('Her x gerçek sayısı için x² + mx + 9 &gt; 0 olmaktadır.<br>Buna göre m kaç farklı tam sayı değeri alabilir?',
       sec(len(uy), 5, 6, 9, 10, 11), dogru=len(uy),
       cozum='Δ = m² − 36 &lt; 0 → −6 &lt; m &lt; 6: 11 tam sayı.')

# 21
uy = [k for k in tam if 36 - 4 * (k + 5) > 0]
T.soru('y = x² − 4x + k parabolü ile y = 2x − 5 doğrusu iki farklı noktada kesişmektedir.<br>Buna göre k’nin alabileceği en büyük tam sayı değeri kaçtır?',
       sec(max(uy), -2, -1, 0, 2, 3), dogru=max(uy),
       cozum='x² − 6x + k + 5 = 0, Δ = 16 − 4k &gt; 0 → k &lt; 4.')

# 22 tünel
tn = lambda x: 9 - x * x
g = Graf(-4.2, 4.2, -1.4, 10.4, 19, 17)
g.egri(tn, -3, 3)
g.parca((-2, 0), (2, 0), TURUNCU, 4)
for x in (-2, 2):
    g.isaret_x(x)
g.isaret_y(9, '9'); g.yazi(3, 0, '3', '#222', 12, dx=9, dy=16); g.yazi(-3, 0, '−3', '#222', 12, dx=-11, dy=16)
yuk = min(tn(x / 100) for x in range(-200, 201))
T.soru('Kesiti y = 9 − x² parabolüyle modellenen bir tünelden (birimler metre), dikdörtgen kesitli bir kamyon tünelin tam ortasından geçecektir. Kamyonun genişliği 4 m’dir.',
       sec(v(yuk), 2, 3, 4, 5, 7), dogru=v(yuk), sekil=g.svg(),
       sor='Tünele değmemesi için kamyonun yüksekliği kaç metreden az olmalıdır?',
       cozum='Üst köşelerin apsisleri ±2: y = 9 − 4 = 5. Değmemesi için yükseklik 5 m’den az olmalı.')

# 23 golf
yol = lambda x: 4 - (x - 1) ** 2
assert yol(3) == 0
g = Graf(-1.2, 4.2, -1, 5.2, 40, 27)
g.g.append(f'<rect x="{g.X(-.6)}" y="{g.Y(yol(0))}" width="{g.X(0)-g.X(-.6)}" height="{g.Y(0)-g.Y(yol(0))}" fill="#cfeedd" stroke="{YESIL}" stroke-width="1.4"/>')
g.egri(yol, 0, 3)
g.kilavuz(1, 4); g.cizgi_px(g.X(0), g.Y(4), g.X(1), g.Y(4), GRI, 1, True)
g.nokta(0, yol(0), TURUNCU); g.nokta(1, 4, TURUNCU)
g.isaret_x(1); g.isaret_x(3); g.isaret_y(4, '4', False)
g.yazi(-.6, 1.5, '?', TURUNCU, 15, 'end', dx=-7, dy=5)
T.soru('Bir platformdan vurulan golf topu parabol çiziyor. Top, vuruş noktasından yatayda 1 m ileride yerden 4 m ile en yüksek noktasına ulaşıyor ve vuruş noktasından yatayda 3 m ileride yere düşüyor.',
       [('1', 1), ('1,5', 1.5), ('2', 2), ('2,5', 2.5), ('3', 3)],
       dogru=yol(0), sekil=g.svg(), sor='Buna göre top yerden kaç metre yükseklikten vurulmuştur?',
       cozum='y = a(x − 1)² + 4, y(3) = 4a + 4 = 0 → a = −1; y(0) = 3.')

# 24
kok_say = lambda m: len({x for x in (1 - (1 - m) ** .5, 1 + (1 - m) ** .5)}) if m <= 1 else 0
o = (all(kok_say(m) == 2 for m in (-8, 0, .5)), kok_say(1) == 1,
     all(max(x * x - 2 * x + m for x in izgara) < 0 for m in (2, 5)))
kume = {i for i, p in enumerate(o, 1) if p}
T.soru('<p>f(x) = x² − 2x + m fonksiyonu için aşağıdaki ifadeler veriliyor.</p>' + onculler(
    'm &lt; 1 ise grafik x eksenini iki farklı noktada keser.', 'm = 1 ise grafik x eksenine teğettir.',
    'm &gt; 1 ise her x için f(x) &lt; 0 olur.') + '<p>Buna göre ifadelerden hangileri doğrudur?</p>',
       [('Yalnız I', kume == {1}), ('Yalnız II', kume == {2}), ('I ve II', kume == {1, 2}),
        ('I ve III', kume == {1, 3}), ('I, II ve III', kume == {1, 2, 3})], dogru=True,
       cozum='Δ = 4 − 4m. I ve II doğru. m &gt; 1 ise Δ &lt; 0 ve a &gt; 0: hep f(x) &gt; 0 (III yanlış).')

# 25 öteleme grafiği
f = lambda x: (x + 2) ** 2 - 1
q = lambda x: (x - 1) ** 2 + 1
_, _, _, r1, k1 = tepe(f)
_, _, _, r2, k2 = tepe(q)
rk = v(r2 - r1) + v(k2 - k1)
assert all(q(x) == f(x - 3) + 2 for x in range(-5, 6))
g = Graf(-4.8, 4.2, -2.2, 5.6, 28, 20)
g.egri(f, -4.4, .4); g.egri(q, -1.1, 3.1, TURUNCU)
for (x, y), renk in (((-2, -1), MAVI), ((1, 1), TURUNCU)):
    g.kilavuz(x, y); g.cizgi_px(g.X(0), g.Y(y), g.X(x), g.Y(y), GRI, 1, True); g.nokta(x, y, renk)
g.isaret_x(-2, '−2', True); g.isaret_x(1)
g.isaret_y(1, '1'); g.isaret_y(-1, '−1', True)
g.yazi(-4.4, f(-4.4), 'f', MAVI, 13, 'end', dx=-6, dy=4)
g.yazi(3.1, q(3.1), 'g', TURUNCU, 13, 'start', dx=6, dy=4)
T.soru('Şekilde f parabolünün r birim sağa ve k birim yukarı ötelenmesiyle g parabolü elde edilmiştir. İşaretli noktalar tepe noktalarıdır.',
       sec(rk, -1, 1, 3, 5, 6), dogru=rk, sekil=g.svg(), sor='Buna göre r + k toplamı kaçtır?',
       cozum='Tepe (−2, −1) → (1, 1): r = 3, k = 2, r + k = 5.')

# 26 roket
h = lambda t: -5 * t * t + 40 * t
sure = sum(1 for i in range(8000) if h((i + .5) / 1000) >= 60) / 1000
g = Graf(-1.6, 9.4, -8, 92, 22, 1.7)
g.egri(h, 0, 8)
g.cizgi_px(g.X(0), g.Y(60), g.X(8.6), g.Y(60), KIRMIZI, 1.4, True)
g.isaret_y(60, '60')
T.soru('Bir model roketin atıldıktan t saniye sonraki yüksekliği h(t) = −5t² + 40t metredir. Roketteki kamera yalnız yükseklik en az 60 m iken kayıt yapmaktadır.',
       sec(v(sure), 4, 5, 6, 8, 12), dogru=v(sure),
       sekil=g.svg().replace('>x</text>', '>t</text>').replace('>y</text>', '>h</text>'),
       sor='Buna göre kamera toplam kaç saniye kayıt yapar?',
       cozum='−5t² + 40t ≥ 60 → t² − 8t + 12 ≤ 0 → 2 ≤ t ≤ 6: 4 saniye.')

# 27 gelir
gelir = lambda x: (20 - x) * (60 + 5 * x)
mx = max(gelir(x / 10) for x in range(0, 201))
T.soru('Bir kırtasiye, tanesi 20 TL olan defterden günde 60 adet satmaktadır. Fiyatta yapılan her 1 TL’lik indirim, günlük satışı 5 adet artırmaktadır.<br>Buna göre bu defterden elde edilen günlük gelir en çok kaç TL olur?',
       sec(v(mx), 1200, 1225, 1250, 1260, 1280), dogru=v(mx),
       cozum='G(x) = (20 − x)(60 + 5x), kökler 20 ve −12, tepe x = 4: 16 · 80 = 1280.')

# 28
f = lambda x: x * x - 2 * x - 3
d = lambda x: x + 1
assert f(-1) == d(-1) == 0 and f(4) == d(4) == 5
top = sum(x for x in tam if f(x) < d(x))
g = Graf(-2.8, 5.6, -5, 7, 27, 16)
g.egri(f, -1.9, 4.3); g.parca((-2.2, -1.2), (5, 6), TURUNCU, 2)
g.kilavuz(4, 5); g.cizgi_px(g.X(0), g.Y(5), g.X(4), g.Y(5), GRI, 1, True)
g.nokta(-1, 0, LACIVERT); g.nokta(4, 5, LACIVERT)
g.yazi(-1, 0, '−1', '#222', 12, dx=-6, dy=20); g.isaret_x(4); g.isaret_y(5)
g.yazi(5, 6, 'g', TURUNCU, 13, 'start', dx=6, dy=6)
g.yazi(-1.9, f(-1.9), 'f', MAVI, 13, 'end', dx=-6, dy=4)
T.soru('Şekilde y = f(x) parabolü ile y = g(x) doğrusu verilmiştir.',
       sec(top, 6, 9, 10, 12, 14), dogru=top, sekil=g.svg(),
       sor='Buna göre f(x) &lt; g(x) eşitsizliğini sağlayan x tam sayılarının toplamı kaçtır?',
       cozum='Parabol −1 &lt; x &lt; 4 için doğrunun altındadır: 0 + 1 + 2 + 3 = 6.')

# 29 iç içe kare
a, t = 8, 2.5
assert yakin(min(x * x + (a - x) ** 2 for x in izgara if 0 <= x <= a), 32)
s = 17
c = Cizim(200, 184)
o, L = 32, a * s
u = t * s
c.dik(o, 20, L, L, 'none')
E, F_, G, H = (o + u, 20 + L), (o + L, 20 + L - u), (o + L - u, 20), (o, 20 + u)
c.cokgen([E, F_, G, H])
for (x, y), ad, dx, dy in (((o, 20 + L), 'A', -10, 12), ((o + L, 20 + L), 'B', 10, 12), ((o + L, 20), 'C', 10, -3),
                          ((o, 20), 'D', -10, -3), (E, 'E', 0, 16), (F_, 'F', 11, 5), (G, 'G', 0, -6), (H, 'H', -11, 5)):
    c.yazi(x + dx, y + dy, ad, 12)
c.yazi(o + u / 2, 20 + L + 16, 'x', 12, TURUNCU)
c.yazi(o + L + 11, 20 + L - u / 2 + 4, 'x', 12, TURUNCU)
T.soru('Kenar uzunluğu 8 birim olan ABCD karesinin kenarları üzerinde |AE| = |BF| = |CG| = |DH| = x olacak biçimde E, F, G, H noktaları alınıyor.',
       sec(32, 16, 24, 28, 32, 40), dogru=32, sekil=c.svg(),
       sor='Buna göre EFGH dörtgeninin alanı en az kaç birimkaredir?',
       cozum='Alan = x² + (8 − x)² = 2x² − 16x + 64; x = 4 için 32.')

# 30
dogrular = [('y = 2x − 3', lambda x: 2 * x - 3), ('y = x − 3', lambda x: x - 3), ('y = 2x + 3', lambda x: 2 * x + 3),
            ('y = −2x − 3', lambda x: -2 * x - 3), ('y = x + 2', lambda x: x + 2)]
tepeler = [tepe(lambda x: x * x - 2 * m * x + m * m + 2 * m - 3)[3:] for m in range(-5, 6)]
T.soru('m bir gerçek sayı olmak üzere y = x² − 2mx + m² + 2m − 3 parabolleri veriliyor.<br>Buna göre bu parabollerin tepe noktaları aşağıdaki doğrulardan hangisinin üzerindedir?',
       [(ad, all(yakin(h(x), y) for x, y in tepeler)) for ad, h in dogrular], dogru=True,
       cozum='y = (x − m)² + 2m − 3 → tepe (m, 2m − 3), yani y = 2x − 3.')

T.yaz(D)
