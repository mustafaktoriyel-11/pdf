"""AYT İntegral 1 testi (30 soru). Kullanım: python3 uret.py -> test.html"""
import math, os, sys
from fractions import Fraction
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak')); sys.dont_write_bytecode = True
from ayt_test import *

T = Test('ayt-integral-1-yeni-nesil-test', 'İntegral 1',
         ['Ters türev', 'Temel integral kuralları', 'Türev–integral ilişkisi', 'Başlangıç koşulu',
          'Değişken değiştirme', 'Grafik yorumlama', 'Hareket problemleri', 'Değişim hızı'], sure=50)


def simpson(f, a, b, n=2000):
    h = (b - a) / n
    return h / 3 * (f(a) + f(b) + sum((4 if i % 2 else 2) * f(a + i * h) for i in range(1, n)))


def son(f, a, Fa, b):
    """F′ = f ve F(a) = Fa iken F(b) (sayısal integralle), sade sayıya yuvarlanır."""
    d = Fa + simpson(f, a, b)
    s = Fraction(d).limit_denominator(1000)
    assert abs(float(s) - d) < 1e-5, d
    return float(s)


def ters(F, f, xs=(.4, 1.1, 2.3, 3.7)):
    return all(abs(turev(F, x) - f(x)) < 1e-4 * (1 + abs(f(x))) for x in xs)


def yaz_sayi(v):
    s = Fraction(v).limit_denominator(1000)
    m = str(abs(s.numerator)) if s.denominator == 1 else kesir(abs(s.numerator), s.denominator)
    return ('−' if s < 0 else '') + m


def sayi(dogru, yanlis, harf):
    """Şıklar küçükten büyüğe; doğru şıkkın beklenen harfte olduğu denetlenir."""
    l = sorted([float(dogru)] + [float(Fraction(y)) for y in yanlis])
    assert len(set(l)) == 5 and HARF[l.index(float(dogru))] == harf, (dogru, l, harf)
    return [(yaz_sayi(v), v) for v in l]


def onc_siklar(secenekler, dogru_kume):
    ad = {'Yalnız I': {1}, 'Yalnız II': {2}, 'Yalnız III': {3}, 'I ve II': {1, 2}, 'I ve III': {1, 3},
          'II ve III': {2, 3}, 'I, II ve III': {1, 2, 3}}
    return [(s, ad[s] == dogru_kume) for s in secenekler]


def graf_ad(svg, x='x', y='y'):
    return svg.replace('>x</text>', f'>{x}</text>').replace('>y</text>', f'>{y}</text>')


# 1
f = lambda x: 6 * x * x - 4 * x + 3
ad = [('12x − 4 + c', lambda x: 12 * x - 4),
      ('2x³ − 2x² + 3x + c', lambda x: 2 * x**3 - 2 * x**2 + 3 * x),
      ('6x³ − 4x² + 3x + c', lambda x: 6 * x**3 - 4 * x**2 + 3 * x),
      ('2x³ − 4x² + 3x + c', lambda x: 2 * x**3 - 4 * x**2 + 3 * x),
      ('3x³ − 2x² + 3x + c', lambda x: 3 * x**3 - 2 * x**2 + 3 * x)]
T.soru(f'{integral(ic="(6x² − 4x + 3) dx")} integrali aşağıdakilerden hangisine eşittir?',
       [(s, ters(F, f)) for s, F in ad], dogru=True,
       cozum='Her terimde üs 1 artırılır, yeni üsse bölünür: 2x³ − 2x² + 3x + c.')
# 2
d = son(lambda x: 4 * x**3 - 6 * x + 2, 0, 1, 1)
T.soru(f'F(x) = {integral(ic="(4x³ − 6x + 2) dx")} ve F(0) = 1 olduğuna göre F(1) kaçtır?',
       sayi(d, [-3, -1, 0, 3], 'D'), dogru=d, cozum='F(x) = x⁴ − 3x² + 2x + 1 → F(1) = 1.')
# 3
d = turev(lambda x: x**3 + 2 * x**2, -1); d = round(d, 5)
T.soru(f'{integral(ic="f(x) dx")} = x³ + 2x² + c olduğuna göre f(−1) kaçtır?',
       sayi(d, [1, 3, 5, 7], 'A'), dogru=d, cozum='İki tarafın türevi: f(x) = 3x² + 4x → f(−1) = −1.')
# 4
g0 = lambda x: x**3 + 2 * x
d = round(turev(lambda x: simpson(g0, 0, x), 2), 4)
c = Cizim(300, 62)
c.yazi(22, 36, 'f(x)', 13)
c.cizgi(42, 31, 66, 31); c.yol('M72 31l-8 -4v8z', dolgu=LACIVERT)
c.dik(76, 12, 74, 38, rx=8); c.yazi(113, 36, '∫ … dx', 13)
c.cizgi(154, 31, 178, 31); c.yol('M184 31l-8 -4v8z', dolgu=LACIVERT)
c.dik(188, 12, 58, 38, rx=8); c.yazi(217, 36, 'd/dx', 13)
c.cizgi(250, 31, 270, 31); c.yol('M276 31l-8 -4v8z', dolgu=LACIVERT)
c.yazi(289, 36, '?', 15, TURUNCU)
T.soru('f(x) = x³ + 2x fonksiyonu aşağıdaki şemada önce integral, sonra türev işleminden geçiriliyor.',
       sayi(d, [6, 10, 14, 16], 'C'), dogru=d, sekil=c.svg(),
       sor='Şemanın çıkışında elde edilen fonksiyonun x = 2 için değeri kaçtır?',
       cozum=f'{kesir("d", "dx")} {integral(ic="f(x) dx")} = f(x) → f(2) = 8 + 4 = 12.')
# 5
F1, F3, G1 = 4, 10, 7
d = F3 + (G1 - F1)
T.soru('F ve G, gerçek sayılarda tanımlı aynı f fonksiyonunun ters türevleridir. Bu fonksiyonların bazı değerleri tabloda verilmiştir.',
       sayi(d, [7, 9, 10, 11], 'E'), dogru=d, sekil=tablo(['x', '1', '3'], ['F(x)', F1, F3], ['G(x)', G1, '?']),
       sor='Buna göre G(3) kaçtır?', cozum='G − F sabittir: 7 − 4 = 3 → G(3) = 10 + 3 = 13.')
# 6
h = lambda x: (x**3 + 8) / (x + 2)
d = son(h, 0, 2, 3)
T.soru(f'x ≠ −2 olmak üzere, F(x) = {integral(ic=kesir("x³ + 8", "x + 2") + " dx")} ve F(0) = 2 olduğuna göre F(3) kaçtır?',
       sayi(d, [18, 23, 26, 32], 'A'), dogru=d,
       cozum=f'İfade x² − 2x + 4 olur: F(x) = {kesir("x³", 3)} − x² + 4x + 2 → F(3) = 14.')
# 7
r = lambda x: 3 * math.sqrt(x) + 1 / math.sqrt(x)
d = son(r, 1, 5, 4)
T.soru(f'x &gt; 0 için F′(x) = 3{kok("x")} + {kesir(1, kok("x"))} ve F(1) = 5 olduğuna göre F(4) kaçtır?',
       sayi(d, [11, 16, 17, 20], 'E'), dogru=d,
       cozum=f'F(x) = 2x{kok("x")} + 2{kok("x")} + c; F(1) = 5 → c = 1 → F(4) = 16 + 4 + 1 = 21.')
# 8
d = son(lambda x: 2 * x - 3, 2, 1, 0)
T.soru('y = f(x) eğrisinin her (x, y) noktasındaki teğetinin eğimi 2x − 3’tür. Eğri (2, 1) noktasından geçmektedir.',
       sayi(d, [-1, 1, 5, 7], 'C'), dogru=d, sor='Buna göre eğri y eksenini ordinatı kaç olan noktada keser?',
       cozum='f(x) = x² − 3x + c; f(2) = 1 → c = 3 → f(0) = 3.')
# 9
v = lambda t: 3 * t + 2
assert v(0) == 2 and v(2) == 8
d = son(v, 0, 5, 4)
g = Graf(-.6, 4.4, -1.6, 14.6, 40, 11)
g.egri(v, 0, 4)
g.kilavuz(2, 8); g.cizgi_px(g.X(0), g.Y(8), g.X(2), g.Y(8), GRI, 1, True)
g.nokta(2, 8); g.nokta(0, 2)
g.isaret_x(2); g.isaret_y(2); g.isaret_y(8)
T.soru('Doğrusal yol alan bir hareketlinin hız (m/s) – zaman (s) grafiği bir doğru parçasıdır. Hareketlinin t = 0 anındaki konumu s(0) = 5 metredir.',
       sayi(d, [32, 42, 45, 61], 'B'), dogru=d, sekil=graf_ad(g.svg(), 't', 'v'),
       sor='Buna göre t = 4 anındaki konumu kaç metredir?',
       cozum=f'v(t) = 3t + 2 → s(t) = {kesir("3t²", 2)} + 2t + 5 → s(4) = 37.')
# 10
fp = lambda x: 2 * x - 2
assert fp(0) == -2 and fp(2) == 2
d = son(fp, 0, 3, 4)
g = Graf(-1.4, 3.6, -3.4, 3.8, 40, 24)
g.egri(fp, -.6, 2.7)
g.kilavuz(2, 2); g.cizgi_px(g.X(0), g.Y(2), g.X(2), g.Y(2), GRI, 1, True)
g.nokta(2, 2); g.nokta(0, -2)
g.isaret_x(2); g.isaret_y(2); g.isaret_y(-2)
g.yazi(2.7, fp(2.7), 'y = f′(x)', MAVI, 13, 'start', dx=8, dy=4)
g.w += 36
T.soru('f fonksiyonunun türevinin grafiği aşağıdaki doğrudur ve f(0) = 3’tür.',
       sayi(d, [5, 8, 9, 13], 'D'), dogru=d, sekil=g.svg(), sor='Buna göre f(4) kaçtır?',
       cozum='f′(x) = 2x − 2 → f(x) = x² − 2x + 3 → f(4) = 11.')
# 11
a = (4 - 1) - 1
d = son(lambda x: 2 * x + a, 0, 1, 2)
assert son(lambda x: 2 * x + a, 0, 1, 1) == 4
T.soru(f'a bir sabit, f(x) = {integral(ic="(2x + a) dx")}, f(0) = 1 ve f(1) = 4 olduğuna göre f(2) kaçtır?',
       sayi(d, [6, 8, 11, 12], 'C'), dogru=d, cozum='f(x) = x² + ax + 1; f(1) = 4 → a = 2 → f(2) = 9.')
# 12
d = son(lambda x: (3 * x - 1)**4, 1 / 3, 0, 1)
T.soru(f'F(x) = {integral(ic="(3x − 1)⁴ dx")} ve F({kesir(1, 3)}) = 0 olduğuna göre F(1) kaçtır?',
       sayi(d, [Fraction(16, 5), Fraction(32, 5), 16, Fraction(96, 5)], 'A'), dogru=d,
       cozum=f'F(x) = {kesir("(3x − 1)⁵", 15)} → F(1) = {kesir(32, 15)}.')
# 13
d = son(lambda x: 2 * x * (x * x + 1)**3, 0, .25, 1)
T.soru(f'F(x) = {integral(ic="2x(x² + 1)³ dx")} ve F(0) = {kesir(1, 4)} olduğuna göre F(1) kaçtır?',
       sayi(d, [1, 2, Fraction(15, 4), Fraction(17, 4)], 'D'), dogru=d,
       cozum=f'u = x² + 1: F(x) = {kesir("(x² + 1)⁴", 4)} + c, c = 0 → F(1) = 4.')
# 14
d = son(lambda x: x / math.sqrt(x * x + 9), 0, 3, 4)
T.soru(f'F(x) = {integral(ic=kesir("x", kok("x² + 9")) + " dx")} ve F(0) = 3 olduğuna göre F(4) kaçtır?',
       sayi(d, [2, 3, Fraction(7, 2), 4], 'E'), dogru=d,
       cozum=f'u = x² + 9: F(x) = {kok("x² + 9")} + c, c = 0 → F(4) = 5.')
# 15  (örnek çiftle sınama: f = 2x, F = x², G = x² + 1)
f = lambda x: 2 * x
F = lambda x: x * x
G = lambda x: x * x + 1
dk = set()
if len({round(F(x) - G(x), 9) for x in (0, 1, 2, 5)}) == 1: dk.add(1)
if ters(lambda x: F(x) + G(x), lambda x: 2 * f(x)): dk.add(2)
if ters(lambda x: F(x) * G(x), lambda x: f(x)**2): dk.add(3)
assert dk == {1, 2}
T.soru('F ve G fonksiyonları, gerçek sayılarda tanımlı bir f fonksiyonunun ters türevleridir.'
       + onculler('F − G sabit fonksiyondur.', 'F + G, 2f fonksiyonunun bir ters türevidir.',
                  'F · G, f² fonksiyonunun bir ters türevidir.'),
       onc_siklar(['Yalnız I', 'I ve II', 'I ve III', 'II ve III', 'I, II ve III'], dk), dogru=True,
       sor='ifadelerinden hangileri <b>her zaman</b> doğrudur?',
       cozum='F′ = G′ = f olduğundan I ve II doğrudur. III yanlıştır: (F·G)′ = f·(F + G).')
# 16
d = 3 - 1 + 11
T.soru('Her x gerçek sayısı için f′(x) = g′(x), f(0) = 3, g(0) = 1 ve g(2) = 11 olduğuna göre f(2) kaçtır?',
       sayi(d, [9, 11, 12, 15], 'D'), dogru=d, cozum='f − g sabittir: f(0) − g(0) = 2 → f(2) = 11 + 2 = 13.')
# 17
fp = lambda x: (x + 1) * (x - 3)
fx = lambda x: x**3 / 3 - x * x - 3 * x
assert ters(fx, fp)
dk = set()
if all(fp(-1 + 4 * i / 100) < 0 for i in range(1, 100)): dk.add(1)
if fp(-1.01) > 0 > fp(-.99): dk.add(2)
if fx(0) < fx(2): dk.add(3)
g = Graf(-2.6, 4.4, -4.8, 5.8, 34, 19)
g.egri(fp, -2, 4)
for x, dx in ((-1, -11), (3, 11)):
    g.cizgi_px(g.X(x), g.Y(0) - 3.5, g.X(x), g.Y(0) + 3.5, '#222', 1.2)
    g.yazi(x, 0, str(x).replace('-', '−'), '#222', 12, dx=dx, dy=16)
g.yazi(4, fp(4), 'y = f′(x)', MAVI, 13, 'start', dx=8, dy=4)
g.w += 48
T.soru('Aşağıda, gerçek sayılarda tanımlı bir f fonksiyonunun türevinin grafiği verilmiştir.',
       onc_siklar(['I ve II', 'Yalnız I', 'Yalnız III', 'II ve III', 'I, II ve III'], dk), dogru=True,
       sekil=g.svg(),
       sor='Buna göre' + onculler('f, (−1, 3) aralığında azalandır.', 'f’nin x = −1’de yerel maksimumu vardır.',
                                  'f(0) &lt; f(2)’dir.') + 'ifadelerinden hangileri doğrudur?',
       cozum='(−1, 3)’te f′ &lt; 0: I doğru, III yanlış. x = −1’de f′ artıdan eksiye geçer: II doğru.')
# 18
xs, ys = [0, 1, 2, 3], [1, 3, 5, 7]
fp = lambda x: 2 * x + 1
assert [fp(x) for x in xs] == ys
d = son(fp, 0, 4, 3)
T.soru('f′ doğrusal bir fonksiyondur ve bazı değerleri aşağıdaki tabloda verilmiştir.',
       sayi(d, [7, 12, 19, 20], 'C'), dogru=d, sekil=tablo(['x'] + xs, ['f′(x)'] + ys),
       sor='f(0) = 4 olduğuna göre f(3) kaçtır?', cozum='f′(x) = 2x + 1 → f(x) = x² + x + 4 → f(3) = 16.')
# 19
fp = lambda x: 3 * x * x - 6 * x
ym = son(fp, 2, 4, 0)
d = ym
g = Graf(-1.6, 3.4, -4, 8.2, 44, 17)
g.egri(fp, -.8, 2.8)
g.cizgi_px(g.X(2), g.Y(0) - 3.5, g.X(2), g.Y(0) + 3.5, '#222', 1.2)
g.yazi(2, 0, '2', '#222', 12, dx=10, dy=16)
assert fp(0) == fp(2) == 0 and fp(1) == -3
g.cizgi_px(g.X(1), g.Y(0), g.X(1), g.Y(-3), GRI, 1, True); g.cizgi_px(g.X(0), g.Y(-3), g.X(1), g.Y(-3), GRI, 1, True)
g.nokta(1, -3); g.isaret_x(1, ust=True); g.isaret_y(-3)
g.yazi(0, 0, 'O', '#222', 12, dx=-11, dy=15)
g.yazi(2.8, fp(2.8), 'y = f′(x)', MAVI, 13, 'start', dx=8, dy=4)
g.w += 38
T.soru('f üçüncü dereceden bir polinom fonksiyondur. f′ fonksiyonunun grafiği, tepe noktası (1, −3) olan aşağıdaki paraboldür.',
       sayi(d, [4, 10, 12, 16], 'B'), dogru=d, sekil=g.svg(),
       sor='f’nin yerel minimum değeri 4 olduğuna göre yerel maksimum değeri kaçtır?',
       cozum='f′ = 3x(x − 2), f = x³ − 3x² + c; min x = 2’de: c − 4 = 4 → c = 8; maks f(0) = 8.')
# 20
d = 1 + simpson(lambda x: 2, 0, 2) + simpson(lambda x: -1, 2, 5); d = round(d, 6)
g = Graf(-.8, 5.8, -2, 3.2, 38, 28)
g.parca((0, 2), (2, 2)); g.parca((2, -1), (5, -1))
g.cizgi_px(g.X(2), g.Y(-1), g.X(2), g.Y(2), GRI, 1, True)
g.kilavuz(5, -1)
g.nokta(2, 2, bos=True); g.nokta(2, -1, bos=True)
g.yazi(2, 0, '2', '#222', 12, dx=9, dy=-7); g.isaret_x(5, ust=True)
g.isaret_y(2); g.isaret_y(-1)
g.yazi(3.6, 2, 'y = f′(x)', MAVI, 13)
T.soru('[0, 5] aralığında sürekli olan f fonksiyonunun türevinin grafiği aşağıda verilmiştir.',
       sayi(d, [0, 1, 4, 5], 'C'), dogru=d, sekil=g.svg(), sor='f(0) = 1 olduğuna göre f(5) kaçtır?',
       cozum='f(x) = 2x + 1 → f(2) = 5; sonra f(x) = −x + 7 → f(5) = 2.')
# 21
fx = lambda x: 2 * x + 1
assert ters(lambda x: x * fx(x) - x * x, fx)
d = fx(4)
T.soru(f'f türevlenebilir bir fonksiyondur. {integral(ic="f(x) dx")} = <span style="white-space:nowrap">x · f(x) − x² + c</span> ve f(1) = 3 olduğuna göre f(4) kaçtır?',
       sayi(d, [3, 5, 6, 8], 'E'), dogru=d,
       cozum='Türev: f(x) = f(x) + x·f′(x) − 2x → f′(x) = 2; f(x) = 2x + 1 → f(4) = 9.')
# 22
fx = lambda x: x**3 + x
d = son(lambda x: turev(fx, 3 * x), 0, 0, 1)
T.soru(f'f(x) = x³ + x olmak üzere F(x) = {integral(ic="f′(3x) dx")} ve F(0) = 0’dır. Buna göre F(1) kaçtır?',
       sayi(d, [2, 4, 28, 30], 'C'), dogru=d,
       cozum=f'F(x) = {kesir("f(3x)", 3)} + c, f(0) = 0 → c = 0 → F(1) = {kesir(30, 3)} = 10.')
# 23
w = lambda t: 6 - 2 * t
d = max(son(w, 0, 10, i / 10) for i in range(51))
g = Graf(-.7, 5.8, -5, 7.4, 38, 16)
g.egri(w, 0, 5)
g.kilavuz(5, -4); g.cizgi_px(g.X(0), g.Y(-4), g.X(5), g.Y(-4), GRI, 1, True)
g.nokta(0, 6); g.nokta(5, -4)
g.cizgi_px(g.X(3), g.Y(0) - 3.5, g.X(3), g.Y(0) + 3.5, '#222', 1.2)
g.yazi(3, 0, '3', '#222', 12, dx=-9, dy=16); g.isaret_x(5, ust=True)
g.isaret_y(6); g.isaret_y(-4)
T.soru('Başlangıçta 10 litre su bulunan bir depodaki su miktarı V(t) litredir. V′(t) değişim hızının (L/dk) 5 dakikalık grafiği aşağıdaki doğru parçasıdır.',
       sayi(d, [9, 22, 25, 28], 'B'), dogru=d, sekil=graf_ad(g.svg(), 't', 'V′'),
       sor='Buna göre depodaki su miktarı en çok kaç litre olur?',
       cozum='V′ = 6 − 2t → V = 10 + 6t − t²; en büyük değer t = 3’te 19.')
# 24
vt = lambda t: 2 + simpson(lambda u: 6 * u, 0, t, 20)
d = son(vt, 0, 0, 3)
T.soru('Doğrusal yol alan bir model roketin ivmesi a(t) = 6t (m/s²), t = 0 anındaki hızı 2 m/s ve konumu 0’dır. Roketin t = 3 anındaki konumu kaç metredir?',
       sayi(d, [24, 27, 29, 30], 'E'), dogru=d, cozum='v(t) = 3t² + 2, s(t) = t³ + 2t → s(3) = 33.')
# 25  (t = u² dönüşümüyle tekillik yok; aralık 1'den başlar)
d = son(lambda t: 6 / math.sqrt(t), 1, 20, 9)
T.soru(f't ≥ 1 için bir fidanın boyu h(t) cm’dir (t: ay). Fidan h′(t) = {kesir(6, kok("t"))} cm/ay hızla uzamaktadır. h(1) = 20 olduğuna göre h(9) kaçtır?',
       sayi(d, [24, 32, 36, 56], 'D'), dogru=d, cozum=f'h(t) = 12{kok("t")} + c; c = 8 → h(9) = 44.')
# 26
va, vb = (lambda t: 3 * t * t), (lambda t: 8 * t)
kok_ = [t / 300 for t in range(1, 3000) if abs(simpson(va, 0, t / 300, 20) - simpson(vb, 0, t / 300, 20)) < 1e-7]
assert len(kok_) == 1
d = round(kok_[0], 6)
g = Graf(-.5, 4.5, -4, 52, 42, 3.5)
g.egri(va, 0, 4); g.egri(vb, 0, 4, TURUNCU)
g.yazi(4, 48, 'A: 3t²', MAVI, 13, 'start', dx=8, dy=4)
g.yazi(4, 32, 'B: 8t', TURUNCU, 13, 'start', dx=8, dy=4)
g.w += 40
T.soru('A ve B hareketlileri t = 0 anında aynı noktadan aynı yöne doğru harekete başlıyor. Hız (m/s) – zaman (s) grafikleri aşağıda verilmiştir.',
       sayi(d, [2, Fraction(8, 3), 3, Fraction(16, 3)], 'D'), dogru=d, sekil=graf_ad(g.svg(), 't', 'v'),
       sor='Hareketliler, t &gt; 0 için kaçıncı saniyenin sonunda yeniden yan yana gelir?',
       cozum='Konumlar: t³ = 4t² → t = 4. (t = 8/3’te yalnız hızlar eşittir.)')
# 27
Fx = lambda x: (x - 1)**2 - 2
assert Fx(1) == -2 and Fx(3) == 2
d = round(turev(Fx, 4), 5)
g = Graf(-2, 4.4, -3, 5.2, 40, 24)
g.egri(Fx, -1.4, 3.5)
g.cizgi_px(g.X(1), g.Y(0), g.X(1), g.Y(-2), GRI, 1, True); g.cizgi_px(g.X(0), g.Y(-2), g.X(1), g.Y(-2), GRI, 1, True)
g.cizgi_px(g.X(3), g.Y(0), g.X(3), g.Y(2), GRI, 1, True); g.cizgi_px(g.X(0), g.Y(2), g.X(3), g.Y(2), GRI, 1, True)
g.nokta(1, -2); g.nokta(3, 2)
g.isaret_x(1, ust=True); g.isaret_x(3); g.isaret_y(2); g.isaret_y(-2)
g.yazi(3.5, Fx(3.5), 'y = F(x)', MAVI, 13, 'start', dx=8, dy=4)
g.w += 40
T.soru('F fonksiyonu, f fonksiyonunun bir ters türevidir. y = F(x) eğrisi, tepe noktası (1, −2) olan aşağıdaki paraboldür.',
       sayi(d, [3, 7, 9, 12], 'B'), dogru=d, sekil=g.svg(), sor='Buna göre f(4) kaçtır?',
       cozum='F(x) = a(x − 1)² − 2, F(3) = 2 → a = 1. f(x) = F′(x) = 2x − 2 → f(4) = 6.')
# 28
v = lambda t: t * t - 4 * t + 3
dk = set()
if all(v(r - .01) * v(r + .01) < 0 for r in (1, 3)): dk.add(1)
if abs(turev(v, 2)) < 1e-6: dk.add(2)
if simpson(v, 1, 3) > 0: dk.add(3)
g = Graf(-.8, 4.6, -1.8, 4, 46, 30)
g.egri(v, 0, 4.2)
g.kilavuz(2, -1); g.cizgi_px(g.X(0), g.Y(-1), g.X(2), g.Y(-1), GRI, 1, True)
for x, dx in ((1, -9), (3, 10)):
    g.cizgi_px(g.X(x), g.Y(0) - 3.5, g.X(x), g.Y(0) + 3.5, '#222', 1.2)
    g.yazi(x, 0, str(x), '#222', 12, dx=dx, dy=15)
g.isaret_x(2, ust=True); g.isaret_y(3); g.isaret_y(-1)
T.soru('Bir doğru üzerinde hareket eden cismin v(t) hız – zaman grafiği aşağıdaki parabol parçasıdır.',
       onc_siklar(['I ve II', 'Yalnız I', 'I ve III', 'II ve III', 'I, II ve III'], dk), dogru=True,
       sekil=graf_ad(g.svg(), 't', 'v'),
       sor='Buna göre' + onculler('Cisim t = 1 ve t = 3 anlarında yön değiştirir.', 't = 2 anında ivme sıfırdır.',
                                  't = 3 anındaki konum, t = 1 anındaki konumdan büyüktür.')
       + 'ifadelerinden hangileri doğrudur?',
       cozum='v işaret değiştirir (I), tepede v′ = 0 (II). (1, 3)’te v &lt; 0, konum azalır: III yanlış.')
# 29
f = lambda x: 3 * x * x
assert ters(lambda x: x**3, f)
h = lambda x: x * f(x * x)
ad = [(f'{kesir("x³", 3)} + c', lambda x: x**3 / 3), ('x⁶ + c', lambda x: x**6),
      (f'{kesir("x⁴", 2)} + c', lambda x: x**4 / 2), (f'{kesir("x⁵", 5)} + c', lambda x: x**5 / 5),
      (f'{kesir("x⁶", 2)} + c', lambda x: x**6 / 2)]
T.soru(f'{integral(ic="f(x) dx")} = x³ + c olduğuna göre {integral(ic="x · f(x²) dx")} aşağıdakilerden hangisidir?',
       [(s, ters(F, h, (.4, 1.1, 1.7))) for s, F in ad], dogru=True,
       cozum=f'u = x², du = 2x dx: {kesir(1, 2)} {integral(ic="f(u) du")} = {kesir("x⁶", 2)} + c.')
# 30
f2 = lambda x: 6 * x - 2
f1 = lambda x: 3 + simpson(f2, 1, x, 20)
d = son(f1, 1, 3 * 1 + 1, 2)
T.soru('f″(x) = 6x − 2 olan f fonksiyonunun grafiğine x = 1 apsisli noktasında çizilen teğetin denklemi y = 3x + 1’dir. Buna göre f(2) kaçtır?',
       sayi(d, [11, 12, 14, 16], 'A'), dogru=d,
       cozum='f′(1) = 3, f(1) = 4 → f′ = 3x² − 2x + 2, f = x³ − x² + 2x + 2 → f(2) = 10.')

T.yaz(D)
