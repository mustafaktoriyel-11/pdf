import os, sys, math
from itertools import product
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak')); sys.dont_write_bytecode = True
from ayt_test import *

T = Test('ayt-ustel-logaritmik-1-yeni-nesil-test', 'Üstel–Logaritmik 1',
         ['Üstel fonksiyon ve grafiği', 'Öteleme ve asimptot', 'Logaritmanın tanımı', 'Tanım kümesi',
          'Logaritma özellikleri', 'Taban değiştirme', 'e ve ln', 'Ters fonksiyon'], sure=50)
E, ln, lg = math.e, math.log, math.log10
lb = lambda a: f'log<sub>{a}</sub>'
def l(a, x): return math.log(x, a)

def sayi(*d):
    out = []
    for x in d:
        if isinstance(x, tuple): out.append(x)
        else: out.append((str(x).replace('-', '−').replace('.', ','), x))
    return out

def nokta(g, x, y, ad_x=None, ad_y=None, renk=MAVI):
    g.parca((x, 0), (x, y), GRI, 1, True); g.parca((0, y), (x, y), GRI, 1, True)
    g.isaret_x(x, ad_x, ust=y < 0); g.isaret_y(y, ad_y, sag=x < 0)
    g.nokta(x, y, renk)

def oncul_sik(dogrular, secenekler):
    ad = lambda k: {1: 'Yalnız ' + k[0] if k else '', 2: ' ve '.join(k), 3: 'I, II ve III'}[len(k)]
    return [(ad(k), set(k) == set(dogrular)) for k in secenekler]

xs = [i / 7 for i in range(-35, 36)]

# 1
g = Graf(-3, 2.5, 0, 10, 36, 16)
g.egri(lambda x: 3 ** x, -3, math.log(10, 3))
nokta(g, 2, 9)
a = math.sqrt(9); assert a ** 2 == 9
T.soru(f'Aşağıda f(x) = a<sup>x</sup> fonksiyonunun grafiği verilmiştir.',
       [('−3', -3), (kesir(1, 9), 1 / 9), (kesir(1, 3), 1 / 3), ('3', 3), ('9', 9)],
       dogru=a ** -1, cozum='a² = 9 ve a &gt; 0 olduğundan a = 3; f(−1) = 1/3.', sekil=g.svg(), sor='Buna göre f(−1) kaçtır?')

# 2
tb = {1: 12, 2: 36, 3: 108}
b = tb[2] / tb[1]; a = tb[1] / b
assert all(a * b ** x == y for x, y in tb.items())
T.soru('f(x) = a · b<sup>x</sup> biçimindeki bir üstel fonksiyonun bazı değerleri tabloda verilmiştir.',
       sayi(4, 6, 8, 9, 12), dogru=a, cozum='x bir artınca değer 3 katına çıkıyor: b = 3, f(0) = 12 : 3 = 4.',
       sekil=tablo(['x', '1', '2', '3'], ['f(x)', '12', '36', '108']), sor='Buna göre f(0) kaçtır?')

# 3
T.soru(f'{lb(2)} 32 + {lb(3)} {kesir(1, 9)} toplamı kaçtır?', sayi(-10, 1, 2, 3, 7),
       dogru=round(l(2, 32) + l(3, 1 / 9), 9), cozum='5 + (−2) = 3.')

# 4
f = lambda x: (1 / 3) ** x
on = [all(f(p) > f(q) for p, q in zip(xs, xs[1:])), f(0) == 1, any(f(x) < 0 for x in xs)]
dg = [r for r, v in zip(('I', 'II', 'III'), on) if v]
T.soru(f'<p>f(x) = ({kesir(1, 3)})<sup>x</sup> fonksiyonu için</p>' + onculler(
       'Azalandır.', 'Grafiği (0, 1) noktasından geçer.', 'Bazı x değerleri için negatif değer alır.') +
       '<p>ifadelerinden hangileri doğrudur?</p>',
       oncul_sik(dg, [['I'], ['II'], ['I', 'II'], ['I', 'III'], ['I', 'II', 'III']]),
       dogru=True, cozum='Taban 0 ile 1 arasında: azalan; f(0) = 1; üstel ifade hep pozitiftir.')

# 5
T.soru(f'{lb(3)} (x − 1) = 2 olduğuna göre x kaçtır?', sayi(6, 7, 8, 9, 10),
       dogru=3 ** 2 + 1, cozum='x − 1 = 3² = 9 → x = 10.')

# 6
a = lg(2)
T.soru('log 2 = a olduğuna göre log 50 ifadesinin a türünden eşiti hangisidir?',
       [(s, yakin(h, lg(50))) for s, h in [('1 + a', 1 + a), ('2 − a', 2 - a), ('2 + a', 2 + a), ('a − 2', a - 2), ('5a', 5 * a)]],
       dogru=True, cozum='log 50 = log (100/2) = 2 − a.')

# 7
T.soru(f'3<sup>{lb(3)} 7</sup> + ln e³ + ln {kesir(1, "e")} toplamı kaçtır?', sayi(9, 10, 11, 12, 13),
       dogru=round(3 ** l(3, 7) + ln(E ** 3) + ln(1 / E), 9), cozum='7 + 3 + (−1) = 9.')

# 8
T.soru(f'{lb(2)} 3 · {lb(3)} 5 · {lb(5)} 8 çarpımı kaçtır?', sayi(2, 3, 4, 5, 8),
       dogru=round(l(2, 3) * l(3, 5) * l(5, 8), 9), cozum=f'Taban değiştirmeyle sadeleşir: {lb(2)} 8 = 3.')

# 9
h = lambda x: 2 ** (x - 1) - 2
g = Graf(-2.5, 3.5, -3, 4, 34, 27)
g.parca((-2.5, -2), (3.5, -2), GRI, 1.3, True); g.egri(h, -2.5, 3.5)
g.yazi(0, -2, '−2', '#222', 12, dx=15, dy=15)
g.isaret_x(2); g.nokta(2, 0); nokta(g, 3, 2)
fl = [('2<sup>x + 1</sup> − 2', lambda x: 2 ** (x + 1) - 2), ('2<sup>x</sup> − 2', lambda x: 2 ** x - 2),
      ('2<sup>x − 2</sup> − 1', lambda x: 2 ** (x - 2) - 1), ('2<sup>x − 1</sup> − 2', h),
      ('2<sup>x − 1</sup> + 2', lambda x: 2 ** (x - 1) + 2)]
uy = lambda q: q(2) == h(2) == 0 and q(3) == 2 and abs(q(-40) + 2) < 1e-6
T.soru('Aşağıda, y = −2 doğrusu yatay asimptotu olan f fonksiyonunun grafiği verilmiştir.',
       [(s, uy(q)) for s, q in fl], dogru=True, cozum='Asimptot y = −2; f(2) = 0 ve f(3) = 2 koşullarını yalnız bu kural sağlar.',
       sekil=g.svg(), sor='Buna göre f(x) aşağıdakilerden hangisi olabilir?')

# 10
p = lambda x, a=2, b=1: a * 2 ** x + b
g = Graf(-3.5, 2.2, 0, 10, 36, 16)
g.parca((-3.5, 1), (2.2, 1), GRI, 1.3, True); g.egri(p, -3.5, math.log(4.5, 2))
nokta(g, 1, 5); g.isaret_y(3); g.nokta(0, 3)
assert p(0) == 3 and p(1) == 5
T.soru('f(x) = a · 2<sup>x</sup> + b fonksiyonunun grafiği aşağıda verilmiştir.', sayi(9, 13, 15, 17, 33),
       dogru=p(3), cozum='a + b = 3, 2a + b = 5 → a = 2, b = 1; f(3) = 17.', sekil=g.svg(), sor='Buna göre f(3) kaçtır?')

# 11
q = lambda x: 2 ** (x + 3) - 4
g = Graf(-4.5, 1.2, -5, 13, 36, 11)
g.parca((-4.5, -4), (1.2, -4), GRI, 1.3, True); g.egri(q, -4.5, 1)
g.yazi(0, -4, '−4', '#222', 12, dx=15, dy=15); g.isaret_y(4); g.nokta(0, 4)
assert q(0) == 4 and abs(q(-50) + 4) < 1e-9
r11 = l(2, 4) - 3
assert abs(q(r11)) < 1e-9
T.soru('f(x) = 2<sup>x + a</sup> + b fonksiyonunun grafiği ve yatay asimptotu aşağıda verilmiştir.', [('−3', -3), ('−2', -2), ('−1', -1), ('−' + kesir(1, 2), -0.5), ('−' + kesir(1, 4), -0.25)],
       dogru=r11, cozum='b = −4; f(0) = 4 → 2<sup>a</sup> = 8, a = 3; 2<sup>x + 3</sup> = 4 → x = −1.', sekil=g.svg(),
       sor='Buna göre grafik x eksenini apsisi kaç olan noktada keser?')

# 12
s = [x for x in range(-50, 50) if 8 - x > 0 and x - 2 > 0 and x - 2 != 1]
T.soru(f'f(x) = {lb("(x − 2)")} (8 − x) fonksiyonunun tanım kümesinde kaç tam sayı vardır?', sayi(3, 4, 5, 6, 7),
       dogru=len(s), cozum='2 &lt; x &lt; 8 ve x ≠ 3 → 4, 5, 6, 7.')

# 13
s = [x for x in range(-100, 100) if not x * x - 4 * x - 5 > 0]
T.soru('f(x) = log (x² − 4x − 5) fonksiyonunun tanım kümesinde <b>olmayan</b> kaç tam sayı vardır?', sayi(3, 4, 5, 6, 7),
       dogru=len(s), cozum='x² − 4x − 5 ≤ 0 → −1 ≤ x ≤ 5: 7 tam sayı.')

# 14
v = round(2 * 0.301 + 0.477, 3); assert abs(v - lg(12)) < 0.002
T.soru('Tabloda bazı sayıların onluk logaritmalarının yaklaşık değerleri verilmiştir.',
       [('1,079', 1.079), ('1,176', 1.176), ('1,255', 1.255), ('1,380', 1.38), ('1,556', 1.556)],
       dogru=v, cozum='log 12 = 2 log 2 + log 3 ≈ 0,602 + 0,477 = 1,079.',
       sekil=tablo(['x', '2', '3', '5'], ['log x', '0,301', '0,477', '0,699']), sor='Buna göre log 12 yaklaşık kaçtır?')

# 15
r = [x / 2 for x in range(-5, 40) if x / 2 > -3 and abs(l(2, x / 2 + 3) - 1) < 1e-9]
assert len(r) == 1
T.soru(f'y = {lb(2)} x fonksiyonunun grafiği 3 birim sola ve 1 birim aşağı ötelendiğinde elde edilen grafik, x eksenini apsisi kaç olan noktada keser?',
       sayi(-2, -1, 1, 2, 5), dogru=r[0], cozum=f'y = {lb(2)} (x + 3) − 1 = 0 → x + 3 = 2 → x = −1.')

# 16
w = lambda x: l(3, x + 1) + 2
g = Graf(-2, 9, -1, 5, 23, 28)
g.parca((-1, -1), (-1, 5), GRI, 1.3, True); g.egri(w, -1 + 3 ** -3, 9, n=240)
g.isaret_x(-1, ad=''); g.yazi(-1, 0, '−1', '#222', 12, 'end', dx=-5, dy=16)
nokta(g, 2, 3)
assert abs(w(2) - 3) < 1e-9
T.soru(f'f(x) = {lb(3)} (x + a) + b fonksiyonunun grafiği ve x = −1 düşey asimptotu aşağıda verilmiştir.', sayi(1, 2, 3, 4, 5),
       dogru=round(w(8), 9), cozum=f'a = 1; f(2) = 1 + b = 3 → b = 2; f(8) = {lb(3)} 9 + 2 = 4.', sekil=g.svg(), sor='Buna göre f(8) kaçtır?')

# 17
a = 0.5; m = lambda x: l(a, x)
g = Graf(-0.5, 6, -3, 3, 36, 28)
g.egri(m, 0.125, 6, n=300)
g.yazi(3.6, m(3.6), f'y = f(x)', MAVI, 13, dy=-12, dx=8)
on = [a > 1, m(0.5) > 0, m(2) > m(3)]
dg = [r for r, v in zip(('I', 'II', 'III'), on) if v]
T.soru(f'f(x) = {lb("a")} x fonksiyonunun grafiği aşağıda verilmiştir.',
       oncul_sik(dg, [['I'], ['II'], ['I', 'II'], ['II', 'III'], ['I', 'II', 'III']]),
       dogru=True, cozum='Fonksiyon azalan: 0 &lt; a &lt; 1. (0, 1) aralığında f pozitif, f(2) &gt; f(3).', sekil=g.svg(),
       sor=onculler('a &gt; 1', f'f({kesir(1, 2)}) &gt; 0', 'f(2) &gt; f(3)') + 'ifadelerinden hangileri doğrudur?')

# 18
a = l(3, 2); hd = l(8, 9)
T.soru(f'{lb(3)} 2 = a olduğuna göre {lb(8)} 9 ifadesinin a türünden eşiti hangisidir?',
       [(s, yakin(x, hd)) for s, x in [(kesir('3a', 2), 3 * a / 2), (kesir('2a', 3), 2 * a / 3), (kesir(3, '2a'), 3 / (2 * a)),
                                       ('6a', 6 * a), (kesir(2, '3a'), 2 / (3 * a))]],
       dogru=True, cozum=f'{lb(8)} 9 = (2 {lb(3)} 3) / (3 {lb(3)} 2) = 2/(3a).')

# 19
a, b = l(5, 2), l(5, 3); hd = l(5, 7.2)
T.soru(f'{lb(5)} 2 = a ve {lb(5)} 3 = b olduğuna göre {lb(5)} 7,2 ifadesinin eşiti hangisidir?',
       [(s, yakin(x, hd)) for s, x in [('2a + 2b − 1', 2 * a + 2 * b - 1), ('3a + 2b − 1', 3 * a + 2 * b - 1),
                                       ('2a + 2b + 1', 2 * a + 2 * b + 1), ('a + 2b', a + 2 * b), ('2a + b − 1', 2 * a + b - 1)]],
       dogru=True, cozum='7,2 = 36/5 = 2² · 3² / 5 → 2a + 2b − 1.')

# 20
d = dict(a=l(2, 7), b=l(3, 30), c=l(5, 20))
sira = ' &lt; '.join(sorted(d, key=d.get))
T.soru(f'a = {lb(2)} 7, b = {lb(3)} 30 ve c = {lb(5)} 20 sayıları için aşağıdaki sıralamalardan hangisi doğrudur?',
       [(s, s == sira) for s in ['a &lt; b &lt; c', 'b &lt; c &lt; a', 'c &lt; b &lt; a', 'a &lt; c &lt; b', 'c &lt; a &lt; b']],
       dogru=True, cozum='1 &lt; c &lt; 2 &lt; a &lt; 3 &lt; b.')

# 21
fg = lambda x: 3 ** (x - 1) + 2
r21 = l(3, 11 - 2) + 1          # g(11) = x ⇔ f(x) = 11
assert abs(fg(r21) - 11) < 1e-9
T.soru('f(x) = 3<sup>x − 1</sup> + 2 fonksiyonunun grafiği ile g fonksiyonunun grafiği y = x doğrusuna göre simetriktir.',
       sayi(1, 2, 3, 4, 5), dogru=round(r21, 9), cozum='g = f<sup>−1</sup>; f(x) = 11 → 3<sup>x − 1</sup> = 9 → x = 3.',
       sor='Buna göre g(11) kaçtır?')

# 22
r = [x for x in range(2, 200) if l(4, x) > 1 and abs(l(2, l(3, l(4, x)))) < 1e-9]
assert len(r) == 1
T.soru(f'{lb(2)} ({lb(3)} ({lb(4)} x)) = 0 olduğuna göre x kaçtır?', sayi(12, 16, 32, 48, 64),
       dogru=r[0], cozum=f'{lb(3)} ({lb(4)} x) = 1 → {lb(4)} x = 3 → x = 64.')

# 23
cift = list(product([0.5, 2, 3, 7, 20], repeat=2))
on = [all(yakin(lg(x * y), lg(x) + lg(y)) for x, y in cift), all(yakin(lg(x + y), lg(x) + lg(y)) for x, y in cift),
      all(yakin(lg(x * x), 2 * lg(x)) for x, y in cift)]
dg = [r for r, v in zip(('I', 'II', 'III'), on) if v]
T.soru('<p>x ve y pozitif gerçek sayılar olmak üzere,</p>' + onculler(
       'log (x · y) = log x + log y', 'log (x + y) = log x + log y', 'log x² = 2 · log x') +
       '<p>eşitliklerinden hangileri <b>her zaman</b> doğrudur?</p>',
       oncul_sik(dg, [['I'], ['III'], ['I', 'II'], ['I', 'III'], ['I', 'II', 'III']]),
       dogru=True, cozum='Toplamın logaritması ayrılamaz (x = y = 1 için II yanlış).')

# 24
g = Graf(-0.8, 9, -1.5, 2.8, 25, 40)
A = E ** 2
g.cokgen = None
g.g.insert(0, f'<polygon points="{g.X(0)},{g.Y(0)} {g.X(A)},{g.Y(0)} {g.X(A)},{g.Y(2)} {g.X(0)},{g.Y(2)}" fill="{DOLGU}" stroke="{LACIVERT}" stroke-width="1.6"/>')
g.egri(ln, math.exp(-1.45), 9, n=300)
g.nokta(A, 2, LACIVERT); g.isaret_y(2)
g.yazi(A, 2, 'A', dy=-11, dx=-4); g.yazi(A, 0, 'B', dy=17); g.yazi(0, 2, 'C', dx=11, dy=-7); g.yazi(0, 0, 'O', dx=-11, dy=16)
g.yazi(5, ln(5), 'y = ln x', MAVI, 13, dy=20, dx=8)
T.soru('Şekilde y = ln x fonksiyonunun grafiği ile köşesi A bu grafik üzerinde olan OBAC dikdörtgeni verilmiştir. C noktasının ordinatı 2’dir.',
       [('2e', 2 * E), ('e²', E ** 2), ('2e²', 2 * E ** 2), ('e³', E ** 3), ('2e³', 2 * E ** 3)],
       dogru=2 * math.exp(2), cozum='ln x = 2 → x = e²; alan = 2 · e².', sekil=g.svg(), sor='Buna göre dikdörtgenin alanı kaç birimkaredir?')

# 25
g = Graf(-1.6, 3.6, 0, 9.3, 44, 19)
for k in (1, 2, 3):
    g.g.append(f'<rect x="{g.X(k-1)}" y="{g.Y(2**k)}" width="44" height="{g.Y(0)-g.Y(2**k)}" fill="{DOLGU}" stroke="{LACIVERT}" stroke-width="1.4"/>')
g.egri(lambda x: 2 ** x, -1.6, math.log(9.3, 2))
for k in (1, 2, 3): g.isaret_x(k)
g.yazi(-0.9, 2 ** -0.9, 'y = 2ˣ', MAVI, 13, dy=-18)
T.soru('Şekildeki dikdörtgenlerin tabanları x ekseni üzerinde ve 1’er birimdir. Her birinin sağ üst köşesi y = 2<sup>x</sup> grafiği üzerindedir.',
       sayi(14, 15, 16, 18, 24), dogru=sum(1 * 2 ** k for k in (1, 2, 3)), cozum='Yükseklikler 2, 4, 8 → alanlar toplamı 14.',
       sekil=g.svg(), sor='Buna göre dikdörtgenlerin alanları toplamı kaç birimkaredir?')

# 26
r = [x for x in range(-20, 30) if abs(3 ** (x - 2) + 1 - 10) < 1e-9]
assert len(r) == 1
T.soru('y = 3<sup>x</sup> fonksiyonunun grafiği 2 birim sağa ve 1 birim yukarı ötelendiğinde elde edilen grafik <span style="white-space:nowrap">(k, 10)</span> noktasından geçiyor.<br>Buna göre k kaçtır?',
       sayi(0, 2, 4, 9, 11), dogru=r[0], cozum='3<sup>k − 2</sup> + 1 = 10 → k − 2 = 2 → k = 4.')

# 27
x = l(2, 5)
T.soru(f'{lb(2)} 5 = x olduğuna göre 4<sup>x</sup> kaçtır?', sayi(5, 10, 20, 25, 32),
       dogru=round(4 ** x, 9), cozum='4<sup>x</sup> = (2<sup>x</sup>)² = 5² = 25.')

# 28
u = lambda x: 2 ** (x + 1) - 8
g = Graf(-3.5, 2.8, -8.8, 6, 34, 13)
g.g.insert(0, f'<polygon points="{g.X(0)},{g.Y(0)} {g.X(2)},{g.Y(0)} {g.X(0)},{g.Y(-6)}" fill="{DOLGU}" stroke="{LACIVERT}" stroke-width="1.4"/>')
g.egri(u, -3.5, l(2, 14) - 1)
g.nokta(2, 0); g.nokta(0, -6)
g.yazi(2, 0, 'A', dy=-9, dx=-7); g.yazi(0, -6, 'B', dx=13, dy=9); g.yazi(0, 0, 'O', dx=-11, dy=-6)
assert u(2) == 0 and u(0) == -6
T.soru('f(x) = 2<sup>x + 1</sup> − 8 fonksiyonunun grafiği eksenleri A ve B noktalarında kesmektedir.',
       sayi(4, 6, 8, 12, 16), dogru=2 * abs(u(0)) / 2, cozum='A(2, 0), B(0, −6) → alan = 2 · 6 / 2 = 6.',
       sekil=g.svg(), sor='Buna göre AOB üçgeninin alanı kaç birimkaredir?')

# 29
s = [n for n in range(1, 100) if 5 - n > 0]   # y = 5 − 2^x = n ⇔ 2^x = 5 − n > 0
T.soru('f(x) = 5 − 2<sup>x</sup> fonksiyonunun görüntü kümesinde kaç tane pozitif tam sayı vardır?', sayi(4, 5, 6, 7, 8),
       dogru=len(s), cozum='2<sup>x</sup> &gt; 0 → f(x) &lt; 5: 1, 2, 3, 4.')

# 30
T.soru(f'{lb(4)} 32 + {lb(9)} 27 toplamı kaçtır?', [('1', 1), ('2', 2), (kesir(5, 2), 2.5), ('3', 3), ('4', 4)],
       dogru=round(l(4, 32) + l(9, 27), 9), cozum='5/2 + 3/2 = 4.')

T.yaz(D)
