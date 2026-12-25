"""AYT Türev 2 testi (30 soru). Kullanım: python3 uret.py -> test.html"""
import os, sys, math
from fractions import Fraction
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak')); sys.dont_write_bytecode = True
from ayt_test import *
import sympy as sp

x, t, a, b, c, m, k = sp.symbols('x t a b c m k', real=True)
T = Test('ayt-turev-2-yeni-nesil-test', 'Türev 2',
         ['Teğet ve normal', 'Eğimi verilen teğet', 'Artan–azalan', 'Yerel ekstremum',
          'f′ grafiği yorumu', 'Teğet eğriler'], sure=50)


def yaz_(v):
    v = sp.Rational(v)
    s = str(abs(v.p)) if v.q == 1 else kesir(abs(v.p), v.q)
    return ('−' if v < 0 else '') + s


def say(metin, dogru, yanlis, harf, cozum, **kw):
    """Sayısal şıklar küçükten büyüğe; harf denetlenir."""
    deg = sorted([sp.Rational(dogru)] + [sp.Rational(y) for y in yanlis])
    assert HARF[deg.index(sp.Rational(dogru))] == harf, (len(T.S) + 1, harf, deg, dogru)
    T.soru(metin, [(yaz_(v), float(v)) for v in deg], float(sp.Rational(dogru)), cozum, **kw)


def d(f):
    return sp.diff(f, x)


def teget(f, p):
    return sp.expand(f.subs(x, p) + d(f).subs(x, p) * (x - p))


def kritik(f):
    return sorted(sp.solve(sp.together(d(f)).as_numer_denom()[0], x))


# 1
y = teget(x**2 - 3*x + 1, 2)
say('y = x² − 3x + 1 eğrisinin x = 2 apsisli noktasındaki teğeti y eksenini hangi ordinatlı noktada keser?',
    y.subs(x, 0), [-5, -1, 1, 3], 'B', 'f(2) = −1, f′(2) = 1 → teğet: y = x − 3.')

# 2
f2 = lambda u: -(u - 4)**2 / 4 - (u - 4) + 2
assert yakin(turev(f2, 4), -1) and f2(4) == 2 and all(f2(i / 10) <= 6 - i / 10 + 1e-9 for i in range(0, 63))
g = Graf(-1, 7.4, -1.8, 7, 27, 21)
g.egri(f2, 0, 6.2)
g.parca((0, 6), (7, -1), TURUNCU, 2)
g.kilavuz(4, 2); g.cizgi_px(g.X(0), g.Y(2), g.X(4), g.Y(2), GRI, 1, True)
g.isaret_x(4); g.cizgi_px(g.X(6), g.Y(0) - 3.5, g.X(6), g.Y(0) + 3.5, '#222', 1.2); g.yazi(6, 0, '6', '#222', 12, dx=8, dy=-7); g.isaret_y(2); g.isaret_y(6); g.nokta(4, 2)
g.yazi(1.6, f2(1.6), 'f', MAVI, 14, egik=True, dy=-9)
g.yazi(2, 4, 'd', TURUNCU, 14, egik=True, dx=9, dy=-6)
say('Şekilde f fonksiyonunun grafiği ile bu grafiğe x&nbsp;=&nbsp;4 apsisli noktada teğet olan d&nbsp;doğrusu verilmiştir.',
    f2(4) + round(turev(f2, 4)), [-2, -1, 0, 3], 'D',
    'd, (0, 6) ve (6, 0) noktalarından geçer: f′(4) = −1. f(4) = 2 → toplam 1.',
    sekil=g.svg(), sor='Buna göre f(4) + f′(4) toplamı kaçtır?')

# 3
s = sp.solve([sp.Eq(d(x**2 + b*x + c).subs(x, 1), 4), sp.Eq(1 + b + c, 4*1 - 1)], [b, c])
say('y = x² + bx + c eğrisinin x = 1 apsisli noktasındaki teğeti y = 4x − 1 doğrusudur.<br>Buna göre b + c toplamı kaçtır?',
    s[b] + s[c], [-2, 0, 3, 4], 'C', 'f′(1) = 2 + b = 4 → b = 2. f(1) = 1 + b + c = 3 → c = 0.')

# 4
r = kritik(x**3 - 3*x - 9*x)
say('y = x³ − 3x eğrisine çizilen teğetlerden eğimi 9 olanların değme noktalarının apsisleri çarpımı kaçtır?',
    r[0]*r[1], [-2, 0, 2, 4], 'A', '3x² − 3 = 9 → x = ±2 → çarpım −4.')

# 5
f = x**3
n = f.subs(x, 1) - (x - 1) / d(f).subs(x, 1)
say('y = x³ eğrisinin x = 1 apsisli noktasındaki normali x eksenini hangi apsisli noktada keser?',
    sp.solve(n, x)[0], [-2, Fraction(2, 3), 2, 3], 'E', 'Teğet eğimi 3, normal eğimi −1/3: y − 1 = −(x − 1)/3 → x = 4.')

# 6
f = x**2 - 4*x + 7
p = sp.solve(d(f) - 2, x)[0]
say('y = x² − 4x + 7 eğrisinin y = 2x + 1 doğrusuna paralel olan teğetinin değme noktası (a, b) dir.<br>Buna göre a + b toplamı kaçtır?',
    p + f.subs(x, p), [3, 4, 5, 9], 'D', '2a − 4 = 2 → a = 3, b = f(3) = 4.')

# 7
F1, DF1 = 2, 3
poly = 2 + 3*(x - 1)            # tablodaki f(1), f′(1) değerlerini sağlayan örnek
y = teget(x**2 * poly, 1)
say('Türevlenebilir bir f fonksiyonu için bazı değerler tabloda verilmiştir.',
    y.subs(x, 0), [-1, 2, 5, 9], 'A', 'g(1) = 2, g′(1) = 2 · f(1) + f′(1) = 7 → y = 7x − 5.',
    sekil=tablo(['x', '1', '2'], ['f(x)', F1, 5], ['f′(x)', DF1, 4]),
    sor='g(x) = x² · f(x) olduğuna göre g grafiğinin x = 1 apsisli noktasındaki teğeti y eksenini hangi ordinatlı noktada keser?')

# 8
r = kritik(x**3 - 3*x**2 - 9*x + 1)
say('f(x) = x³ − 3x² − 9x + 1 fonksiyonunun azalan olduğu en geniş aralığın uzunluğu kaç birimdir?',
    r[1] - r[0], [2, 3, 5, 6], 'C', 'f′(x) = 3(x − 3)(x + 1) ≤ 0 → [−1, 3], uzunluk 4.')

# 9
say('f(x) = 2x³ − 9x² + 12x fonksiyonunun yerel ekstremum noktalarının apsisleri toplamı kaçtır?',
    sum(kritik(2*x**3 - 9*x**2 + 12*x)), [2, 4, 5, 9], 'B', 'f′(x) = 6(x − 1)(x − 2) → x = 1 ve x = 2.')

# 10
f = x**3 - 3*x + 2
mx = [p for p in kritik(f) if d(d(f)).subs(x, p) < 0][0]
say('f(x) = x³ − 3x + 2 fonksiyonunun yerel maksimum değeri kaçtır?',
    f.subs(x, mx), [-1, 0, 1, 2], 'E', 'f′(x) = 3x² − 3 = 0; yerel maksimum x = −1’de: f(−1) = 4.')

# 11
f11 = lambda u: -0.2*(u + 2)*(u - 1)**2*(u - 3)
kac = sum(1 for p in (-2, 1, 3) if f11(p - .01) * f11(p + .01) < 0)
g = Graf(-2.9, 3.7, -5.4, 3.8, 34, 17)
g.egri(f11, -2.4, 3.3)
g.yazi(-2, 0, '−2', '#222', 12, dx=11, dy=16)
g.yazi(1, 0, '1', '#222', 12, dy=17)
g.yazi(3, 0, '3', '#222', 12, dx=-10, dy=16)
for p in (-2, 1, 3): g.nokta(p, 0)
g.yazi(-1, f11(-1), 'y = f′(x)', MAVI, 13, dy=-9, dx=-8)
say('f fonksiyonunun türevi olan f′ fonksiyonunun grafiği aşağıda verilmiştir.',
    kac, [1, 3, 4, 5], 'B',
    'f′ yalnız x = −2 ve x = 3’te işaret değiştirir; x = 1’de değiştirmez.',
    sekil=g.svg(), sor='Buna göre f’nin kaç yerel ekstremum noktası vardır?')

# 12
f12 = lambda u: 0.3*(u + 1)*(u - 2)*(u - 4)
F = sp.integrate(sp.Rational(3, 10)*(x + 1)*(x - 2)*(x - 4), x)
I = all(f12(-1 + 3*i/100) > 0 for i in range(1, 100))
II = f12(3.99) < 0 < f12(4.01)
III = bool(F.subs(x, 2) < F.subs(x, 3))
kume = {i for i, v in enumerate((I, II, III), 1) if v}
g = Graf(-2, 5.1, -3.3, 3.2, 34, 23)
g.egri(f12, -1.5, 4.5)
g.yazi(-1, 0, '−1', '#222', 12, dx=11, dy=16)
g.yazi(2, 0, '2', '#222', 12, dx=-9, dy=16)
g.yazi(4, 0, '4', '#222', 12, dx=9, dy=16)
for p in (-1, 2, 4): g.nokta(p, 0)
g.yazi(1.35, 2.15, 'y = f′(x)', MAVI, 13, 'start')
sec = [('Yalnız I', {1}), ('Yalnız II', {2}), ('I ve III', {1, 3}), ('I ve II', {1, 2}), ('I, II ve III', {1, 2, 3})]
T.soru('f fonksiyonunun türevinin grafiği aşağıda verilmiştir.',
       [(y_, kume == s_) for y_, s_ in sec], True,
       'I doğru (f′ &gt; 0), II doğru (− → +), III yanlış: (2, 4)’te f azalan, f(2) &gt; f(3).',
       sekil=g.svg(),
       sor='Buna göre,' + onculler('f, (−1, 2) aralığında artandır.', 'f’nin x = 4’te yerel minimumu vardır.', 'f(2) &lt; f(3) olur.')
       + 'ifadelerinden hangileri doğrudur?')

# 13
isaret = ['+', '−', '−', '+']
uc = [-1, 2, 4]
mxs = [uc[i] for i in range(3) if isaret[i] == '+' and isaret[i+1] == '−']
mns = [uc[i] for i in range(3) if isaret[i] == '−' and isaret[i+1] == '+']
assert len(mxs) == len(mns) == 1
say('Gerçel sayılarda türevlenebilir bir f fonksiyonunun türevinin işaret tablosu aşağıda verilmiştir.'
    + tablo(['x', '', '−1', '', '2', '', '4', ''], ['f′(x)', '+', '0', '−', '0', '−', '0', '+']),
    mxs[0] + mns[0], [5, 6, 7, 8], 'A',
    'x = −1’de + → − (maks.), x = 4’te − → + (min.); x = 2’de işaret değişmez.',
    sor='Buna göre f’nin yerel maksimum ve yerel minimum noktalarının apsisleri toplamı kaçtır?')

# 14
f = x**2 - 6*x + 10
p = kritik(f)[0]
say('y = x² − 6x + 10 eğrisinin x eksenine paralel olan teğetinin değme noktasının koordinatları toplamı kaçtır?',
    p + f.subs(x, p), [1, 3, 6, 10], 'C', 'y′ = 2x − 6 = 0 → x = 3, y = 1.')

# 15
f = sp.sqrt(2*x + 1)
n = f.subs(x, 4) - (x - 4) / d(f).subs(x, 4)
say(f'y = {kok("2x + 1")} eğrisinin x = 4 apsisli noktasındaki normali y eksenini hangi ordinatlı noktada keser?',
    n.subs(x, 0), [-9, Fraction(5, 3), 9, 13], 'E', 'f(4) = 3, f′(4) = 1/3, normal eğimi −3: y − 3 = −3(x − 4) → y = 15.')

# 16
f = x**3 + a*x**2 + b*x
s = sp.solve([d(f).subs(x, 1), f.subs(x, 1) + 1], [a, b])
assert d(d(f.subs(s))).subs(x, 1) != 0
say('f(x) = x³ + ax² + bx fonksiyonunun x = 1’de yerel ekstremumu vardır ve f(1) = −1’dir.<br>Buna göre a · b çarpımı kaçtır?',
    s[a]*s[b], [-2, -1, 0, 2], 'D', 'f′(1) = 3 + 2a + b = 0 ve 1 + a + b = −1 → a = b = −1.')

# 17
f17 = lambda u: 5 + 2*(u - 2) + .6*(u - 2)**2
assert f17(2) == 5 and yakin(turev(f17, 2), 2) and (5 - 1) / 2 == 2
g = Graf(-1.6, 4.6, -.8, 9, 38, 20)
g.egri(f17, -.5, 3.4)
g.parca((-.4, .2), (3.9, 8.8), TURUNCU, 2)
g.nokta(0, 1); g.nokta(2, 5)
g.yazi(0, 1, '(0, 1)', '#222', 12, 'end', dx=-8, dy=-3)
g.yazi(2, 5, '(2, 5)', '#222', 12, 'start', dx=8, dy=13)
g.yazi(-.5, f17(-.5), 'f', MAVI, 14, egik=True, dy=-9)
say('Şekilde f fonksiyonunun grafiği ve grafiğe (2,&nbsp;5) noktasında çizilen teğet verilmiştir. Teğet (0,&nbsp;1) noktasından da geçmektedir.',
    round(turev(lambda u: f17(u)**2, 2), 4), [4, 5, 10, 12], 'E',
    'f(2) = 5, f′(2) = 2 → g′(2) = 2 · f(2) · f′(2) = 20.',
    sekil=g.svg(), sor='g(x) = [f(x)]² olduğuna göre g′(2) kaçtır?')

# 18
y = teget(4 - x**2, 1)
alan = abs(sp.solve(y, x)[0] * y.subs(x, 0)) / 2
say('y = 4 − x² eğrisinin x = 1 apsisli noktasındaki teğeti ile koordinat eksenleri arasında kalan üçgenin alanı kaç birimkaredir?',
    alan, [Fraction(5, 2), 5, 10, Fraction(25, 2)], 'C', 'Teğet: y = −2x + 5; eksenleri 5/2 ve 5’te keser → alan 25/4.')

# 19
say('f(x) = x³ + ax² + 3x fonksiyonu gerçel sayılarda artan olduğuna göre a kaç farklı tam sayı değeri alabilir?',
    sum(1 for v in range(-50, 51) if (2*v)**2 - 4*3*3 <= 0), [3, 5, 6, 9], 'D',
    'f′(x) = 3x² + 2ax + 3 ≥ 0 → Δ = 4a² − 36 ≤ 0 → −3 ≤ a ≤ 3.')

# 20
s_ = t**3 - 6*t**2 + 9*t
r = sorted(sp.solve(sp.diff(s_, t), t))
assert sp.diff(s_, t).subs(t, 2) < 0
say('Doğrusal bir yolda hareket eden bir aracın t.&nbsp;saniyedeki konumu s(t) = t³ − 6t² + 9t (metre)&nbsp;dir.<br>Araç, hızının negatif olduğu anlarda geri yönde gittiğine göre toplam kaç saniye geri yönde gider?',
    r[1] - r[0], [3, 4, 5, 6], 'A', 'v(t) = 3(t − 1)(t − 3) &lt; 0 → 1 &lt; t &lt; 3.')

# 21
f = x**3/3 - x**2
p = sp.solve(d(d(f)), x)[0]
say(f'y = {kesir("x³", 3)} − x² eğrisine çizilen teğetlerin eğimi en az kaçtır?',
    d(f).subs(x, p), [-2, 0, 1, 2], 'B', 'Eğim y′ = x² − 2x = (x − 1)² − 1.')

# 22
s = sp.solve((-x**2 + 4*x + c - x**2).subs(x, 1), c)[0]
assert d(x**2).subs(x, 1) == d(-x**2 + 4*x + c).subs(x, 1)
say('y = x² ve y = −x² + 4x + c eğrileri x = 1 apsisli noktada birbirine teğettir.<br>Buna göre c kaçtır?',
    s, [-1, 1, 2, 3], 'A', 'x = 1’de eğimler eşit (2); değerler: 1 = −1 + 4 + c → c = −2.')

# 23
f23 = lambda u: .3*(u**3/3 - u**2/2 - 6*u) + 1
assert yakin(turev(f23, -2), 0) and yakin(turev(f23, 3), 0)
g = Graf(-4.6, 5.6, -3.6, 3.9, 23, 21)
g.egri(f23, -4, 5)
g.kilavuz(-2, f23(-2)); g.kilavuz(3, f23(3))
g.isaret_x(-2); g.isaret_x(3, ust=True)
g.nokta(-2, f23(-2)); g.nokta(3, f23(3))
g.yazi(5, f23(5), 'f', MAVI, 14, egik=True, dx=10)
say('Aşağıda f fonksiyonunun grafiği verilmiştir. f’nin yerel ekstremum noktalarının apsisleri −2 ve 3’tür.',
    sum(v for v in range(-4, 6) if turev(f23, v) < -1e-6), [-2, 0, 1, 3], 'D',
    'f azalırken f′ &lt; 0: (−2, 3) aralığı → −1 + 0 + 1 + 2 = 2.',
    sekil=g.svg(), sor='Buna göre f′(x) &lt; 0 eşitsizliğini sağlayan x tam sayılarının toplamı kaçtır?')

# 24
f = x**3 - 12*x + 4
p, q = kritik(f)
say('f(x) = x³ − 12x + 4 fonksiyonunun grafiğinin yerel ekstremum noktalarından geçen doğrunun eğimi kaçtır?',
    (f.subs(x, q) - f.subs(x, p)) / (q - p), [-16, -4, 8, 16], 'B',
    'Ekstremum noktaları (−2, 20) ve (2, −12): eğim (−12 − 20)/4 = −8.')

# 25
r = [v for v in sp.solve(sp.discriminant(x**2 - m*x + 4, x), m) if v > 0]
say('m &gt; 0 olmak üzere y = mx doğrusu y = x² + 4 eğrisine teğettir.<br>Buna göre m kaçtır?',
    r[0], [1, 2, 8, 16], 'C', 'x² − mx + 4 = 0 denkleminde Δ = m² − 16 = 0 → m = 4.')

# 26
f = x**3 - 3*x**2 + k
p, q = kritik(f)
kv = sp.solve(f.subs(x, p) - 5, k)[0]
say('f(x) = x³ − 3x² + k fonksiyonunun yerel maksimum değeri 5 olduğuna göre yerel minimum değeri kaçtır?',
    f.subs({x: q, k: kv}), [2, 3, 5, 9], 'A', 'Yerel maks. f(0) = k = 5; yerel min. f(2) = k − 4 = 1.')

# 27
f = x**3 + 2
p = sp.solve(f - x*d(f), x)[0]
say('y = x³ + 2 eğrisinin orijinden geçen teğetinin eğimi kaçtır?',
    d(f).subs(x, p), [-3, 0, 1, 2], 'E', 'Değme apsisi t: (t³ + 2)/t = 3t² → t = 1, eğim 3.')

# 28
f = (x**2 + 3) / (x - 1)
mn = [p for p in kritik(f) if d(d(f)).subs(x, p) > 0][0]
say(f'f(x) = {kesir("x² + 3", "x − 1")} fonksiyonunun yerel minimum değeri kaçtır?',
    f.subs(x, mn), [-2, -1, 2, 3], 'E', 'f′(x) = (x − 3)(x + 1)/(x − 1)² → yerel min. x = 3’te: f(3) = 6.')

# 29
ornekler = [sp.exp(x), x**3 + x + 40, 3 + sp.atan(x)]   # sınanan noktalarda pozitif ve artan
def hep_artan(yap):
    return all(float(sp.diff(yap(f), x).subs(x, v)) > 0 for f in ornekler for v in (-.5, .3, 1, 2))
assert all(float(f.subs(x, v)) > 0 and float(d(f).subs(x, v)) > 0 for f in ornekler for v in (-2, -.5, .3, 1, 2))
kume = {i for i, fn in enumerate((lambda f: x + f, lambda f: 1/f, lambda f: -f.subs(x, -x)), 1) if hep_artan(fn)}
sec = [('Yalnız I', {1}), ('Yalnız II', {2}), ('I ve III', {1, 3}), ('II ve III', {2, 3}), ('I, II ve III', {1, 2, 3})]
T.soru('f, gerçel sayılarda türevlenebilir, her x için f(x)&nbsp;&gt;&nbsp;0 ve f′(x)&nbsp;&gt;&nbsp;0 olan bir fonksiyondur.'
       + onculler('g(x) = x + f(x)', f'h(x) = {kesir(1, "f(x)")}', 'k(x) = −f(−x)')
       + 'Buna göre yukarıdaki fonksiyonlardan hangileri gerçel sayılarda artandır?',
       [(y_, kume == s_) for y_, s_ in sec], True,
       'g′ = 1 + f′ &gt; 0, h′ = −f′/f² &lt; 0, k′(x) = f′(−x) &gt; 0.')

# 30
pts = sorted(sp.solve(x**2 + 2*x*(0 - x) + 4, x))
assert pts == [-2, 2]
alan = abs(pts[1] - pts[0]) * (4 - (-4)) / 2
g = Graf(-3.4, 3.6, -5, 6.6, 30, 16)
g.egri(lambda u: u*u, -2.5, 2.5)
g.parca((-2.4, 5.6), (.15, -4.6), TURUNCU, 2); g.parca((2.4, 5.6), (-.15, -4.6), TURUNCU, 2)
g.parca((-2, 4), (2, 4), GRI, 1.6, True)
g.nokta(-2, 4); g.nokta(2, 4); g.nokta(0, -4)
g.yazi(-2, 4, 'A', LACIVERT, 13, dx=-12, dy=5); g.yazi(2, 4, 'B', LACIVERT, 13, dx=12, dy=5)
g.yazi(0, -4, 'P(0, −4)', LACIVERT, 12, 'start', dx=12, dy=8)
say('P(0, −4) noktasından y = x² parabolüne çizilen teğetler parabole A ve B noktalarında değmektedir.',
    alan, [8, 24, 32, 64], 'B',
    'Değme apsisi t: y = 2tx − t², −t² = −4 → t = ±2. |AB| = 4, yükseklik 8 → alan 16.',
    sekil=g.svg(), sor='Buna göre PAB üçgeninin alanı kaç birimkaredir?')

T.yaz(D)
