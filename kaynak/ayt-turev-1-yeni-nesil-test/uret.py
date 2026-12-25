"""AYT Türev 1 testi (30 soru). Kullanım: python3 uret.py  ->  test.html"""
import os, sys
from fractions import Fraction as Q
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.dont_write_bytecode = True
from ayt_test import *
import sympy as sp

x, t, a, b = sp.symbols('x t a b')
T = Test('ayt-turev-1-yeni-nesil-test', 'Türev 1',
         ['Türevin tanımı', 'Anlık değişim hızı', 'Türev kuralları', 'Çarpım ve bölüm', 'Zincir kuralı',
          'Grafikte türev', 'Türevlenebilirlik'], sure=50)


def yaz_sayi(v):
    v = sp.nsimplify(v)
    p, q = v.as_numer_denom()
    s = str(abs(p)) if q == 1 else kesir(abs(p), q)
    return ('−' if v < 0 else '') + s


def S(*v):
    """Sayısal şıklar: küçükten büyüğe."""
    return [(yaz_sayi(i), float(i)) for i in sorted(v)]


def d(f, at, var=x):
    return sp.diff(f, var).subs(var, at)


def f_(v):
    return float(sp.N(v))



# 1
s = t**3 - 2*t**2 + 5*t
T.soru('Doğrusal bir yolda hareket eden bir aracın t saniyede aldığı yol s(t) = t³ − 2t² + 5t metredir.<br>'
       'Buna göre aracın t = 2 anındaki anlık hızı kaç m/sn’dir?',
       S(8, 9, 10, 13, 25), dogru=f_(d(s, 2, t)), cozum='v(t) = s′(t) = 3t² − 4t + 5 → v(2) = 9.')

# 2
f = x**2 + 3*x
h = sp.Symbol('h')
T.soru(f'f(x) = x² + 3x olduğuna göre<div class="mb">{lim("h→0")} {kesir("f(2 + h) − f(2)", "h")}</div>limitinin değeri kaçtır?',
       S(0, 3, 4, 7, 10), dogru=f_(sp.limit((f.subs(x, 2 + h) - f.subs(x, 2)) / h, h, 0)),
       cozum='Bu limit f′(2)’dir: f′(x) = 2x + 3 → f′(2) = 7.')

# 3
fc = lambda u: (u - 1)**2 / 2 + 2*(u - 1) + 3
assert fc(1) == 3 and yakin(turev(fc, 1), 2) and (7 - 3) / (3 - 1) == 2
g = Graf(-.9, 3.9, -.8, 9.6, 46, 16)
g.egri(fc, -.5, 3)
g.parca((0, 1), (3.5, 8), TURUNCU, 2)
for p in ((1, 3), (3, 7)):
    g.nokta(*p, TURUNCU)
    g.yazi(*p, f'({p[0]}, {p[1]})', LACIVERT, 12, 'start', dx=8, dy=13)
g.yazi(2.55, fc(2.55), 'f', MAVI, 14, 'end', dx=-8, dy=-2, egik=True)
T.soru('Şekilde f fonksiyonunun grafiği ile grafiğin x = 1 apsisli noktasındaki teğeti verilmiştir. '
       'Teğet (1, 3) ve (3, 7) noktalarından geçmektedir.', S(2, 3, 5, 7, 10),
       dogru=f_(Q(7 - 3, 3 - 1) + 3), sekil=g.svg(), sor='Buna göre f′(1) + f(1) toplamı kaçtır?',
       cozum='f′(1) teğetin eğimidir: (7 − 3)/(3 − 1) = 2; f(1) = 3 → 5.')

# 4
T.soru(f'Bir fidanın x. haftadaki boyu f(x) = x{kok("x")} santimetredir.<br>'
       'Buna göre 4. haftada fidanın boyunun anlık değişim hızı haftada kaç santimetredir?',
       S(3, 4, 6, 8, 12), dogru=f_(d(x*sp.sqrt(x), 4)),
       cozum=f'f(x) = x<sup>3/2</sup> → f′(x) = {kesir(3, 2)}{kok("x")} → f′(4) = 3.')

# 5
(ka,) = sp.solve(d(x**3 + a*x**2 + 3, -1) - 7, a)
T.soru('f(x) = x³ + ax² + 3 fonksiyonu için f′(−1) = 7 olduğuna göre a kaçtır?',
       S(-5, -2, 1, 2, 5), dogru=f_(ka), cozum='f′(x) = 3x² + 2ax → 3 − 2a = 7 → a = −2.')

# 6
f = (x**2 + 1) * (2*x - 3)
T.soru('f(x) = (x² + 1) · (2x − 3) olduğuna göre f′(2) kaçtır?',
       S(4, 8, 9, 10, 14), dogru=f_(d(f, 2)), cozum='f′ = 2x(2x − 3) + (x² + 1) · 2 → 4 + 10 = 14.')

# 7
f = (2*x + 1) / (x - 1)
T.soru(f'f(x) = {kesir("2x + 1", "x − 1")} olduğuna göre f′(2) kaçtır?',
       S(-3, -1, 1, 2, 3), dogru=f_(d(f, 2)),
       cozum=f'f′(x) = {kesir("2(x − 1) − (2x + 1)", "(x − 1)²")} = {kesir("−3", "(x − 1)²")} → f′(2) = −3.')

# 8
F = sp.Function('F')
assert sp.limit((5*(1 + 2*h) - 5) / h, h, 0) == 10  # f′(1)=5 olan doğrusal örnek
T.soru(f'Türevlenebilir bir f fonksiyonu için<div class="mb">{lim("h→0")} {kesir("f(1 + 2h) − f(1)", "h")} = 10</div>'
       'olduğuna göre f′(1) kaçtır?', S(Q(5, 2), 5, 8, 10, 20), dogru=f_(Q(10, 2)),
       cozum='Limit 2 · f′(1)’e eşittir: 2 · f′(1) = 10 → f′(1) = 5.')

# 9
T.soru(f'Aşağıdaki limitin değeri kaçtır?<div class="mb">{lim("x→2")} {kesir("x⁵ − 32", "x − 2")}</div>',
       S(0, 16, 32, 80, 160), dogru=f_(sp.limit((x**5 - 32) / (x - 2), x, 2)),
       cozum='Bu limit, g(x) = x⁵ için g′(2)’dir: 5 · 2⁴ = 80.')

# 10
f = (x**2 - 3)**4
T.soru('f(x) = (x² − 3)⁴ olduğuna göre f′(2) kaçtır?',
       S(1, 4, 8, 12, 16), dogru=f_(d(f, 2)), cozum='f′(x) = 4(x² − 3)³ · 2x → 4 · 1 · 4 = 16.')

# 11
f = sp.sqrt(x**2 + 9)
T.soru(f'f(x) = {kok("x² + 9")} olduğuna göre f′(4) kaçtır?',
       S(Q(1, 10), Q(2, 5), Q(4, 5), Q(8, 5), 4), dogru=f_(d(f, 4)),
       cozum=f'f′(x) = {kesir("x", kok("x² + 9"))} → f′(4) = {kesir(4, 5)}.')

# 12
y = x**2 - 5*x + 7
(p,) = sp.solve(sp.diff(y, x) - sp.tan(sp.pi/4), x)
T.soru('y = x² − 5x + 7 eğrisinin P(m, n) noktasındaki teğeti, x ekseninin pozitif yönüyle 45°’lik açı yapmaktadır.<br>'
       'Buna göre m + n toplamı kaçtır?', S(0, 1, 2, 3, 4), dogru=f_(p + y.subs(x, p)),
       cozum='Eğim tan45° = 1: 2m − 5 = 1 → m = 3, n = 1 → m + n = 4.')

# 13
s = lambda u: 2*u*u
(tt,) = sp.solve(sp.diff(2*t**2, t) - Q(s(3) - s(1), 2), t)
g = Graf(-.5, 3.8, -2, 20.5, 52, 7.6)
g.egri(s, 0, 3.15)
g.parca((1, 2), (3, 18), TURUNCU, 2)
for u in (1, 3):
    g.kilavuz(u, s(u)); g.isaret_x(u); g.nokta(u, s(u), TURUNCU)
    g.cizgi_px(g.X(0), g.Y(s(u)), g.X(u), g.Y(s(u)), GRI, 1, True)
    g.isaret_y(s(u))
sv = g.svg().replace('>x</text>', '>t</text>').replace('>y</text>', '>s</text>')
T.soru('Doğrusal hareket eden bir aracın yol–zaman grafiği s(t) = 2t² parabolünün bir parçasıdır '
       '(s metre, t saniye).', S(2, Q(5, 2), 3, 4, 8), dogru=f_(tt), sekil=sv,
       sor='Buna göre aracın anlık hızı hangi t anında şekildeki kirişin eğimine eşit olur?',
       cozum='Kirişin eğimi (18 − 2)/(3 − 1) = 8; s′(t) = 4t = 8 → t = 2.')

# 14
f = a*x**3 + b*x
coz = sp.solve([d(f, 1) - 5, d(f, 2) - 14], [a, b])
T.soru('f(x) = ax³ + bx fonksiyonunda f′(1) = 5 ve f′(2) = 14 olduğuna göre f(2) kaçtır?',
       S(8, 12, 14, 16, 18), dogru=f_(f.subs(coz).subs(x, 2)),
       cozum='3a + b = 5 ve 12a + b = 14 → a = 1, b = 2 → f(2) = 12.')

# 15
P = [(-3, -1), (0, 5), (3, 2), (5, 6)]
eg = [Q(P[i+1][1] - P[i][1], P[i+1][0] - P[i][0]) for i in range(3)]
g = Graf(-3.8, 5.6, -1.8, 6.8, 29, 22)
for u, w in zip(P, P[1:]):
    g.parca(u, w)
for u in P:
    g.nokta(*u)
g.kilavuz(-3, -1); g.kilavuz(3, 2); g.kilavuz(5, 6)
g.cizgi_px(g.X(-3), g.Y(-1), g.X(0), g.Y(-1), GRI, 1, True)
g.cizgi_px(g.X(0), g.Y(2), g.X(3), g.Y(2), GRI, 1, True)
g.cizgi_px(g.X(0), g.Y(6), g.X(5), g.Y(6), GRI, 1, True)
g.isaret_x(-3, ust=True); g.isaret_x(3); g.isaret_x(5)
g.isaret_y(-1, sag=True); g.isaret_y(2); g.isaret_y(6)
g.yazi(0, 5, '5', '#222', 12, 'start', dx=7, dy=-4)
T.soru('Aşağıda [−3, 5] aralığında tanımlı, parçaları doğrusal olan f fonksiyonunun grafiği verilmiştir.',
       S(1, 2, 3, 4, 5), dogru=f_(sum(eg)), sekil=g.svg(), sor='Buna göre f′(−1) + f′(2) + f′(4) toplamı kaçtır?',
       cozum='Parçaların eğimleri sırasıyla 2, −1 ve 2’dir; toplam 3.')

# 16
fw = lambda u: (u**3 - 12*u) / 8 + 2.6
na = dict(a=-3, b=.5, c=2)
tv = {k: round(turev(fw, v), 6) for k, v in na.items()}
sira = ''.join(sorted(tv, key=tv.get))
g = Graf(-4.1, 4.2, -.9, 5.3, 33, 28)
g.egri(fw, -3.6, 3.6)
for k, v in na.items():
    g.kilavuz(v, fw(v)); g.isaret_x(v, k); g.nokta(v, fw(v))


def sr(s_):
    return (' &lt; '.join(f'f′({k})' for k in s_), s_ == sira)


T.soru('Aşağıda f fonksiyonunun grafiği verilmiştir. Grafiğin x = c apsisli noktasındaki teğeti x eksenine paraleldir.',
       [sr('bca'), sr('abc'), sr('bac'), sr('cba'), sr('cab')], dogru=True, sekil=g.svg(),
       sor='Buna göre f′(a), f′(b) ve f′(c) değerlerinin doğru sıralanışı aşağıdakilerden hangisidir?',
       cozum='x = a’da grafik yükselir (f′ &gt; 0), x = b’de alçalır (f′ &lt; 0), f′(c) = 0.')

# 17
coz = sp.solve([a + b - 1, a - d(x**2, 1)], [a, b])
T.soru(f'<p>f(x) = {parcali(("x²", "x ≤ 1"), ("ax + b", "x &gt; 1"))}</p>'
       '<p>fonksiyonu x = 1 noktasında türevli olduğuna göre a − b farkı kaçtır?</p>',
       S(-1, 0, 1, 2, 3), dogru=f_(coz[a] - coz[b]),
       cozum='Süreklilik: a + b = 1; türev eşitliği: a = 2. b = −1 → a − b = 3.')

# 18
fl, gl = 2*x + 1, 4 - x
assert fl.subs(x, 0) == 1 and fl.subs(x, 3) == 7 and gl.subs(x, 0) == 4 and gl.subs(x, 4) == 0
g = Graf(-.9, 5.2, -1, 8.6, 40, 21)
g.parca((-.5, 0), (3.4, 7.8), MAVI)
g.parca((-.6, 4.6), (4.7, -.7), TURUNCU)
for p in ((0, 1), (3, 7), (0, 4), (4, 0)):
    g.nokta(*p, LACIVERT)
g.kilavuz(3, 7); g.isaret_x(3)
g.yazi(3, 7, '(3, 7)', LACIVERT, 12, 'start', dx=9, dy=10)
g.yazi(0, 4, '4', '#222', 12, 'end', dx=-6, dy=14)
g.yazi(0, 1, '1', '#222', 12, 'end', dx=-7, dy=-5)
g.yazi(4, 0, '4', '#222', 12, 'start', dx=1, dy=-8)
g.yazi(3.4, 7.8, 'f', MAVI, 14, 'start', dx=8, dy=2, egik=True)
g.yazi(4.7, -.7, 'g', TURUNCU, 14, 'start', dx=8, dy=2, egik=True)
T.soru('Aşağıda doğrusal f ve g fonksiyonlarının grafikleri verilmiştir.',
       S(-3, -2, 3, 6, 9), dogru=f_(d(fl*gl, 1)), sekil=g.svg(), sor='Buna göre (f · g)′(1) kaçtır?',
       cozum='f = 2x + 1, g = −x + 4 → f′(1)g(1) + f(1)g′(1) = 2 · 3 + 3 · (−1) = 3.')

# 19
parca = [(-4, -2, lambda u: u + 5), (-2, 0, lambda u: -2*u - 1), (0, 2, lambda u: -1 + 2*u - u*u/2),
         (2, 3, lambda u: 1), (3, 4.4, lambda u: u - 5)]
sorunlu = []
for (l, r, p1), (_, _, p2) in zip(parca, parca[1:]):
    if not (yakin(p1(r), p2(r)) and yakin(turev(p1, r), turev(p2, r))):
        sorunlu.append(r)
assert sorunlu == [-2, 0, 3]
g = Graf(-4.6, 4.8, -2.7, 3.8, 29, 26)
for l, r, p1 in parca:
    g.egri(p1, l, r)
g.kilavuz(-2, 3); g.kilavuz(2, 1); g.kilavuz(3, -2)
g.isaret_x(-4); g.isaret_x(-2); g.isaret_x(2); g.isaret_x(3, ust=True); g.isaret_x(4, ust=True)
g.nokta(-2, 3); g.nokta(0, -1); g.nokta(3, 1); g.nokta(3, -2, bos=True)
T.soru('Aşağıda (−4; 4,4) aralığında tanımlı f fonksiyonunun grafiği verilmiştir. '
       'Grafiğin [0, 2] aralığındaki parçası tepe noktasının apsisi 2 olan bir parabol, [2, 3] aralığındaki parçası '
       'x eksenine paralel bir doğru parçasıdır.', S(1, 2, 3, 4, 5), dogru=float(len(sorunlu)), sekil=g.svg(),
       sor='Buna göre f’nin türevli olmadığı kaç nokta vardır?',
       cozum='x = −2 ve x = 0 kırılma, x = 3 süreksizlik noktasıdır. x = 2’de iki yandan eğim 0’dır; toplam 3.')

# 20
I = True    # türevlenebilirlik sürekliliği gerektirir (teorem)
assert yakin(abs(0.0), 0) and not yakin((abs(1e-6)) / 1e-6, (abs(-1e-6)) / -1e-6)
II = False  # karşı örnek |x|
III = True  # teğetin eğimi f′(a)'dır
dk = {n for n, v in enumerate((I, II, III), 1) if v}
T.soru('Gerçek sayılarda tanımlı bir f fonksiyonu ve bir a gerçek sayısı için'
       + onculler('f, x = a’da türevli ise x = a’da süreklidir.', 'f, x = a’da sürekli ise x = a’da türevlidir.',
                  'f′(a) = 0 ise grafiğin x = a apsisli noktasındaki teğetinin eğimi 0’dır.')
       + 'ifadelerinden hangileri <b>her zaman</b> doğrudur?',
       [('Yalnız I', dk == {1}), ('Yalnız II', dk == {2}), ('I ve II', dk == {1, 2}), ('I ve III', dk == {1, 3}),
        ('I, II ve III', dk == {1, 2, 3})], dogru=True,
       cozum='II yanlıştır: f(x) = |x| 0’da süreklidir ama türevli değildir. I ve III doğrudur.')

# 21
def turevli0(fn):
    e = 1e-6
    return abs((fn(e) - fn(0)) / e - (fn(0) - fn(-e)) / e) < 1e-3


ad = [('x · |x|', lambda u: u*abs(u)), ('|x|³', lambda u: abs(u)**3), ('x² + |x²|', lambda u: u*u + abs(u*u)),
      ('(x − 1) · |x − 1|', lambda u: (u - 1)*abs(u - 1)), ('|x| + x', lambda u: abs(u) + u)]
T.soru('Aşağıdaki fonksiyonlardan hangisi x = 0 noktasında türevli <b>değildir</b>?',
       [(f'f(x) = {n}', not turevli0(fn)) for n, fn in ad], dogru=True,
       cozum='|x| + x fonksiyonunda soldan türev 0, sağdan türev 2’dir.')

# 22
V = {1: (3, 2, 7, 6), 3: (4, -1, 5, 4)}
T.soru('Türevlenebilir f ve g fonksiyonlarına ait bazı değerler tabloda verilmiştir.',
       S(8, 10, 12, 20, 24), dogru=float(V[V[1][0]][3] * V[1][1]),
       sekil=tablo(['x', '1', '3'], ['f(x)', '3', '4'], ['f′(x)', '2', '−1'], ['g(x)', '7', '5'], ['g′(x)', '6', '4']),
       sor='Buna göre (g ∘ f)′(1) kaçtır?', cozum='g′(f(1)) · f′(1) = g′(3) · 2 = 4 · 2 = 8.')

# 23
f = x**2 - 4*x + 1
assert f.subs(x, 0) == 1 and sp.diff(f, x) == 2*x - 4
g = Graf(-1.2, 3.9, -4.8, 2.8, 42, 22)
g.parca((-.3, -4.6), (3.3, 2.6))
g.isaret_x(2); g.isaret_y(-4); g.nokta(2, 0); g.nokta(0, -4)
g.yazi(3, 2, 'y = f′(x)', MAVI, 12, 'end', dx=-10, dy=0)
T.soru('İkinci dereceden bir f fonksiyonu için f(0) = 1’dir. f′ türev fonksiyonunun grafiği aşağıda verilmiştir.',
       S(-3, -2, 1, 2, 4), dogru=f_(f.subs(x, 3)), sekil=g.svg(), sor='Buna göre f(3) kaçtır?',
       cozum='f′(x) = 2x − 4 → f(x) = x² − 4x + c; f(0) = 1 → c = 1 → f(3) = −2.')

# 24
fo = (x - 4)*3 + x*0      # f′(4) = 3 olan örnek
T.soru('f türevlenebilir bir fonksiyon, f′(4) = 3 ve g(x) = f(x²) olduğuna göre g′(2) kaçtır?',
       S(3, 6, 8, 9, 12), dogru=f_(d(fo.subs(x, x**2), 2)),
       cozum='g′(x) = f′(x²) · 2x → g′(2) = f′(4) · 4 = 12.')

# 25
fv, fp, gv, gp = 3, 4, 2, 1
T.soru(f'Türevlenebilir f ve g fonksiyonları için h(x) = {kesir("f(x)", "g(x)")} olarak tanımlanıyor.',
       S(Q(-5, 4), Q(5, 4), Q(5, 2), Q(11, 4), 4), dogru=f_(Q(fp*gv - fv*gp, gv*gv)),
       sekil=tablo(['x', '2'], ['f(x)', fv], ['f′(x)', fp], ['g(x)', gv], ['g′(x)', gp]),
       sor='Buna göre h′(2) kaçtır?',
       cozum=f'h′ = {kesir("f′g − fg′", "g²")} = {kesir("4 · 2 − 3 · 1", "4")} = {kesir(5, 4)}.')

# 26
f = x / (x**2 + 1)
T.soru(f'f(x) = {kesir("x", "x² + 1")} olduğuna göre f′(0) + f′(1) toplamı kaçtır?',
       S(0, Q(1, 2), 1, Q(3, 2), 2), dogru=f_(d(f, 0) + d(f, 1)),
       cozum=f'f′(x) = {kesir("1 − x²", "(x² + 1)²")} → f′(0) = 1, f′(1) = 0.')

# 27
fk = lambda u: 3*u - 2 + (u - 2)**2 / 2
assert fk(2) == 4 and yakin(turev(fk, 2), 3)
g = Graf(-.7, 4.6, -3, 10, 46, 14)
g.egri(fk, 0, 3.4)
g.parca((0, -2), (3.6, 8.8), TURUNCU, 2)
g.kilavuz(2, 4); g.isaret_x(2); g.nokta(2, 4)
g.yazi(2.2, 2.2, 'y = 3x − 2', TURUNCU, 12, 'start', dx=6)
g.yazi(2.9, fk(2.9), 'y = f(x)', MAVI, 12, 'end', dx=-12)
T.soru('Aşağıda f fonksiyonunun grafiği ile x = 2 apsisli noktasındaki teğeti olan y = 3x − 2 doğrusu verilmiştir.',
       S(6, 7, 8, 10, 12), dogru=f_(fk(2) + 2*3), sekil=g.svg(),
       sor='g(x) = x · f(x) olduğuna göre g′(2) kaçtır?',
       cozum='f(2) = 4, f′(2) = 3; g′ = f + x · f′ → 4 + 2 · 3 = 10.')

# 28
fo = 2 - 3*(x - 1)        # f(1)=2, f′(1)=−3 olan örnek
T.soru('f türevlenebilir bir fonksiyon, f(1) = 2 ve f′(1) = −3’tür.<br>'
       'g(x) = x² · [f(x)]² olduğuna göre g′(1) kaçtır?', S(-24, -12, -8, -4, 4),
       dogru=f_(d(x**2 * fo**2, 1)), cozum='g′ = 2x·f² + x²·2f·f′ → 8 − 12 = −4.')

# 29
f = x * sp.Abs(x - 3)
T.soru('f(x) = x · |x − 3| olduğuna göre f′(1) + f′(4) toplamı kaçtır?', S(-4, 1, 4, 5, 6),
       dogru=f_(turev(lambda u: u*abs(u - 3), 1).__round__(5) + turev(lambda u: u*abs(u - 3), 4).__round__(5)),
       cozum='x &lt; 3: f = 3x − x², f′(1) = 1; x &gt; 3: f = x² − 3x, f′(4) = 5. Toplam 6.')

# 30
kokler = sp.solve(d(x**3 - 6*x, a) - 6, a)
T.soru('f(x) = x³ − 6x fonksiyonunun grafiğine x = a apsisli noktasından çizilen teğet, y = 6x + 1 doğrusuna '
       'paraleldir.<br>Buna göre a’nın alabileceği değerlerin çarpımı kaçtır?', S(-4, -2, 0, 2, 4),
       dogru=f_(sp.prod(kokler)), cozum='f′(a) = 3a² − 6 = 6 → a = ±2 → çarpım −4.')

T.yaz(D)
