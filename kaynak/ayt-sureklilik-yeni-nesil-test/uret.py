"""AYT Süreklilik testi (30 soru). Kullanım: python3 uret.py -> test.html"""
import os, sys
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.dont_write_bytecode = True
from fractions import Fraction as F
from ayt_test import *

T = Test('ayt-sureklilik-yeni-nesil-test', 'Süreklilik',
         ['Süreklilik tanımı', 'Grafikte süreklilik', 'Süreksizlik türleri', 'Rasyonel fonksiyon',
          'Parçalı fonksiyon', 'Parametre', 'İşlemler'], sure=50)

E = 1e-7


def sol(f, a):
    return f(a - E)


def sag(f, a):
    return f(a + E)


def yk(a, b):
    return abs(a - b) < 1e-4


def yuvarla(x):
    return F(x).limit_denominator(1000)


def surekli(f, a):
    try:
        v, l, r = f(a), sol(f, a), sag(f, a)
    except ZeroDivisionError:
        return False
    return yk(l, v) and yk(r, v)


def limit_var(f, a):
    return yk(sol(f, a), sag(f, a)) and abs(sol(f, a)) < 1e5


def s(v):
    """sayı -> yazı"""
    if isinstance(v, F) and v.denominator != 1:
        return ('−' if v < 0 else '') + kesir(abs(v.numerator), v.denominator)
    return str(int(v)).replace('-', '−')


def sik(*d):
    assert list(d) == sorted(d), d
    return [(s(x), x) for x in d]


def onc_sik(dogru_kume, *kumeler):
    ad = {(1,): 'Yalnız I', (2,): 'Yalnız II', (3,): 'Yalnız III', (1, 2): 'I ve II', (1, 3): 'I ve III',
          (2, 3): 'II ve III', (1, 2, 3): 'I, II ve III'}
    return [(ad[k], set(k) == dogru_kume) for k in kumeler]


class P:
    """Doğru parçalarından oluşan fonksiyon: aralıklar [a,b) / son parça kapalı; ozel: tek nokta değerleri."""

    def __init__(self, parcalar, ozel=None, tanimsiz=()):
        self.p, self.ozel, self.tanimsiz = parcalar, ozel or {}, tanimsiz

    def __call__(self, x):
        if x in self.tanimsiz:
            raise ZeroDivisionError
        if x in self.ozel:
            return self.ozel[x]
        for i, ((a, ya), (b, yb)) in enumerate(self.p):
            if a <= x < b or (x == b and (i == len(self.p) - 1)):
                return ya + (yb - ya) * (x - a) / (b - a)
        raise ValueError(x)

    def ciz(self, g):
        for a, b in self.p:
            g.parca(a, b)


def kes(g, x, y):
    """eksenlere kesik kılavuz"""
    g.cizgi_px(g.X(x), g.Y(0), g.X(x), g.Y(y), GRI, 1, True)
    g.cizgi_px(g.X(0), g.Y(y), g.X(x), g.Y(y), GRI, 1, True)


def ad(g, x, y, m='y = f(x)'):
    g.yazi(x, y, m, MAVI, 12.5, 'start')


# 1 ---------------------------------------------------------------
f = P([((-4, 1), (-2, 3)), ((-2, 0), (1, 2)), ((1, 2), (3, 4)), ((3, 4), (5, 1))], ozel={3: 1})
g = Graf(-4.6, 5.8, -.9, 4.9, 25, 26)
for x, y in ((-4, 1), (-2, 3), (1, 2), (3, 4), (5, 1)):
    g.kilavuz(x, y)
f.ciz(g)
for x in (-4, -2, 1, 3, 5):
    g.isaret_x(x)
for y in (1, 2, 3, 4):
    g.isaret_y(y, sag=y == 1)
g.nokta(-4, 1); g.nokta(-2, 3, bos=True); g.nokta(-2, 0); g.nokta(3, 4, bos=True); g.nokta(3, 1); g.nokta(5, 1)
ad(g, 3.9, 3.5)
ks = [a for a in range(-3, 5) if not surekli(f, a)]
assert ks == [-2, 3]
T.soru('Aşağıda [−4, 5] aralığında tanımlı f fonksiyonunun grafiği verilmiştir.', sik(-2, 1, 2, 3, 5),
       sum(ks), 'x = −2’de sıçrama, x = 3’te limit 4 ≠ f(3) = 1. x = 1 köşe noktasıdır, süreklidir. Toplam 1.',
       sekil=g.svg(), sor='Buna göre f’nin süreksiz olduğu x değerlerinin toplamı kaçtır?')

# 2 ---------------------------------------------------------------
aa = [a for a in range(-30, 31) if 2 * 3 + a == 3 * 3 - 3 + 1]
assert len(aa) == 1
T.soru(f'<p>f(x) = {parcali(("2x + a", "x &lt; 3"), ("x² − x + 1", "x ≥ 3"))}</p><p>fonksiyonu gerçel sayılarda sürekli olduğuna göre a kaçtır?</p>',
       sik(-2, -1, 0, 1, 7), aa[0], '6 + a = 9 − 3 + 1 = 7 → a = 1.')

# 3 ---------------------------------------------------------------
p5 = lambda x: x * x - 7 * x + 10
kok5 = [a for a in range(-30, 31) if p5(a) == 0]
assert kok5 == [2, 5] and all(3 * a + 1 != 0 for a in kok5)
T.soru(f'<p>f(x) = {kesir("3x + 1", "x² − 7x + 10")}</p><p>fonksiyonunun süreksiz olduğu x değerlerinin toplamı kaçtır?</p>',
       sik(-7, F(-1, 3), 5, F(20, 3), 7), sum(kok5), 'Payda (x − 2)(x − 5) = 0 → x = 2, 5 → toplam 7.')

# 4 ---------------------------------------------------------------
f = P([((-3, 0), (1, 2)), ((1, 2), (4, -1))], ozel={1: -1})
g = Graf(-3.8, 4.8, -1.8, 3, 29, 28)
kes(g, 1, 2); kes(g, 1, -1); kes(g, 4, -1)
f.ciz(g)
g.isaret_x(-3); g.isaret_x(1, ' '); g.yazi(1, 0, '1', '#222', 12, 'end', dx=-4, dy=16); g.isaret_x(4, ust=True)
g.isaret_y(2); g.isaret_y(-1)
g.nokta(-3, 0); g.nokta(1, 2, bos=True); g.nokta(1, -1); g.nokta(4, -1)
ad(g, 2.2, 1.7)
assert limit_var(f, 1)
T.soru('Aşağıda f fonksiyonunun grafiği verilmiştir.', sik(-3, -1, 1, 3, 4),
       yuvarla(round(sol(f, 1), 4)) - f(1), 'Limit 2, f(1) = −1 → 2 − (−1) = 3.',
       sekil=g.svg(), sor=f'Buna göre {lim("x→1")} f(x) − f(1) farkı kaçtır?')

# 5 ---------------------------------------------------------------
c4 = [('|x − 2|', lambda x: abs(x - 2)), (kesir(1, 'x − 2'), lambda x: 1 / (x - 2)),
      (kesir('x² − 4', 'x − 2'), lambda x: (x * x - 4) / (x - 2)),
      (parcali(('x', 'x &lt; 2'), ('x + 1', 'x ≥ 2')), lambda x: x if x < 2 else x + 1),
      (kesir('|x − 2|', 'x − 2'), lambda x: abs(x - 2) / (x - 2))]
T.soru('Aşağıdaki fonksiyonlardan hangisi x = 2 noktasında süreklidir?',
       [(f'f(x) = {a}', surekli(h, 2)) for a, h in c4], True,
       '|x − 2| için limit ve f(2) sıfırdır. Diğerleri x = 2’de tanımsız ya da sıçramalıdır.')

# 6 --------------------------------------------------------------
h = lambda x: (x * x - 1) / (x * x - 3 * x + 2)
assert limit_var(h, 1) and not limit_var(h, 2)
T.soru(f'<p>f(x) = {kesir("x² − 1", "x² − 3x + 2")}</p><p>fonksiyonunun kaldırılabilir süreksizliğini gidermek için o noktada f’ye hangi değer verilmelidir?</p>',
       sik(-4, -3, -2, 0, 2), yuvarla(round(sol(h, 1), 4)),
       f'x = 1’de sadeleşir: {lim("x→1")} {kesir("x + 1", "x − 2")} = −2.')

# 7 ---------------------------------------------------------------
UC = [(0, 1, 20), (1, 3, 35), (3, 6, 50), (6, 8, 65)]
u = lambda t: next(v for a, b, v in UC if a < t <= b)
g = Graf(0, 8.6, 0, 76, 29, 2.1, pay=28)
g.g = []
g.cizgi_px(g.X(0), g.Y(0), g.X(8.6) + 6, g.Y(0), '#222', 1.2); g.cizgi_px(g.X(0), g.Y(0), g.X(0), g.Y(76) - 6, '#222', 1.2)
g.g.append(f'<path d="M{g.X(8.6)+11} {g.Y(0)}l-8-3.6v7.2zM{g.X(0)} {g.Y(76)-11}l-3.6 8h7.2z" fill="#222"/>')
g.yazi_px(g.X(8.6) + 6, g.Y(0) + 17, 't', '#222', 13, egik=True)
g.yazi_px(g.X(0) + 9, g.Y(76) - 3, 'Ücret (TL)', '#222', 12, 'start')
for a, b, v in UC:
    g.isaret_y(v)
    for x in (a, b):
        if x:
            g.cizgi_px(g.X(x), g.Y(0), g.X(x), g.Y(v), GRI, 1, True)
    if a:
        g.cizgi_px(g.X(0), g.Y(v), g.X(a), g.Y(v), GRI, 1, True)
for a, b, v in UC:
    g.parca((a, v), (b, v)); g.nokta(a, v, bos=True); g.nokta(b, v)
for x in (1, 3, 6, 8):
    g.isaret_x(x)
g.yazi_px(g.X(0) - 8, g.Y(0) + 14, '0', '#222', 12)
kopuk = [t for t in range(1, 8) if not yk(u(t), u(t + E))]
T.soru('Bir otoparkta t saatlik park için ödenecek ücretin grafiği aşağıdaki gibidir.', sik(1, 2, 3, 4, 5),
       len(kopuk), 'Ücretin sıçradığı anlar t = 1, 3, 6’dır: 3 nokta.',
       sekil=g.svg(), sor='Buna göre ücret fonksiyonu (0, 8) aralığında kaç noktada süreksizdir?')

# 8 --------------------------------------------------------------
h = lambda x: abs(x * x - 4) / (x - 2)
T.soru(f'<p>f(x) = {kesir("|x² − 4|", "x − 2")} (x ≠ 2) fonksiyonunun x = 2 noktasındaki sağdan limitinden soldan limiti çıkarılırsa sonuç kaç olur?</p>',
       sik(-8, 0, 2, 4, 8), round(sag(h, 2) - sol(h, 2)),
       'Sağda f = x + 2 → 4; solda f = −(x + 2) → −4. Fark 8.')

# 9 ---------------------------------------------------------------
f = P([((0, 1), (1, 2)), ((1, 2), (3, 4)), ((3, 1), (4, 3)), ((4, 3), (5, 2)), ((5, 2), (7, 3))], ozel={5: 4}, tanimsiz=(1,))
g = Graf(-.8, 7.9, -.6, 4.9, 30, 27)
for x, y in ((1, 2), (3, 4), (3, 1), (4, 3), (5, 2), (5, 4), (7, 3)):
    kes(g, x, y)
f.ciz(g)
for x in (1, 3, 4, 5, 7):
    g.isaret_x(x)
for y in (1, 2, 3, 4):
    g.isaret_y(y)
g.nokta(0, 1); g.nokta(1, 2, bos=True); g.nokta(3, 4, bos=True); g.nokta(3, 1); g.nokta(5, 2, bos=True); g.nokta(5, 4); g.nokta(7, 3)
ad(g, 5.15, 1.45)
n8 = [a for a in range(1, 7) if limit_var(f, a) and not surekli(f, a)]
assert n8 == [1, 5] and not limit_var(f, 3)
T.soru('Aşağıda [0, 7] aralığında verilen f fonksiyonunun grafiği gösterilmiştir.', sik(0, 1, 2, 3, 4),
       len(n8), 'x = 1 ve x = 5’te limit var, süreklilik yok. x = 3’te limit yok. Cevap 2.',
       sekil=g.svg(), sor='Buna göre (0, 7) aralığında limiti olduğu hâlde f’nin süreksiz olduğu kaç x değeri vardır?')

# 10 ---------------------------------------------------------------
xs = ['2,9', '2,99', '2,999', '3,001', '3,01', '3,1']
h6 = lambda x: 5 if x == 3 else (x * x - 2)
ys = [f'{h6(float(x.replace(",", "."))):.3f}'.replace('.', ',') for x in xs]
l6 = round(sol(h6, 3), 4)
assert yk(sol(h6, 3), 7) and yk(sag(h6, 3), 7) and h6(3) == 5
T.soru('Aşağıdaki tabloda f fonksiyonunun x = 3 yakınındaki değerleri verilmiştir. Ayrıca f(3) = 5’tir.',
       [('Limit 5; f, x = 3’te sürekli', limit_var(h6, 3) and yk(l6, 5) and surekli(h6, 3)),
        ('Limit 7; kaldırılabilir süreksizlik', limit_var(h6, 3) and yk(l6, 7) and not surekli(h6, 3)),
        ('Limit 7; f, x = 3’te sürekli', yk(l6, 7) and surekli(h6, 3)),
        ('Limit yok; sıçrama süreksizliği', not limit_var(h6, 3)),
        ('Limit 5; kaldırılabilir süreksizlik', yk(l6, 5))], True,
       'İki yandan değerler 7’ye yaklaşır, f(3) = 5 ≠ 7: kaldırılabilir süreksizlik.',
       sekil=tablo(['x'] + xs[:3], ['f(x)'] + ys[:3]) + '<div style="height:6px"></div>' + tablo(['x'] + xs[3:], ['f(x)'] + ys[3:]),
       sor='Buna göre aşağıdakilerden hangisi doğrudur?')

# 11 --------------------------------------------------------------
h = lambda x: (x - 3) / (x * x - 9)
o1 = limit_var(h, 3)
o2 = limit_var(h, -3)
h2 = lambda x: 1 / 6 if x == 3 else h(x)
o3 = all(surekli(h2, a) for a in (-3, 0, 3))
dk = {i for i, v in enumerate((o1, o2, o3), 1) if v}
T.soru(f'<p>f(x) = {kesir("x − 3", "x² − 9")} fonksiyonu için</p>'
       + onculler('x = 3’te kaldırılabilir süreksizlik vardır.', 'x = −3’te kaldırılabilir süreksizlik vardır.',
                  f'f(3) = {kesir(1, 6)} tanımlanırsa f gerçel sayıların tümünde sürekli olur.')
       + '<p>ifadelerinden hangileri doğrudur?</p>',
       onc_sik(dk, (1,), (2,), (1, 2), (1, 3), (1, 2, 3)), True,
       'x = 3’te limit 1/6 (kaldırılabilir); x = −3’te sonsuz süreksizlik kalır.')

# 12 --------------------------------------------------------------
gg = [b for b in range(-50, 51) if 3 * b - b == 10]
T.soru(f'f ve g gerçel sayılarda sürekli iki fonksiyondur. f(2) = 3 ve {lim("x→2")} [f(x)·g(x) − g(x)] = 10’dur.',
       sik(5, 7, 8, 13, 15), gg[0], 'Süreklilikten 3·g(2) − g(2) = 10 → g(2) = 5.',
       sor='Buna göre g(2) kaçtır?')

# 13 ---------------------------------------------------------------
g = Graf(-2.8, 4.6, -1.8, 5.6, 27, 25)
kes(g, 2, 3)
g.parca((-2.4, -1.4), (4.2, 5.2))
g.isaret_x(-1, ' '); g.yazi(-1, 0, '−1', '#222', 12, 'end', dx=-2, dy=-7); g.isaret_x(2)
g.isaret_y(1, ' '); g.yazi(0, 1, '1', '#222', 12, 'start', dx=8, dy=11); g.isaret_y(3)
g.nokta(2, 3, bos=True)
ad(g, 3.1, 3.2)
hedef = lambda x: (_ for _ in ()).throw(ZeroDivisionError) if x == 2 else x + 1


def ayni(h):
    for x in (-2, -1, 0, 1, 2, 3, 4):
        try:
            a = hedef(x)
        except ZeroDivisionError:
            a = None
        try:
            b = h(x)
        except ZeroDivisionError:
            b = None
        if (a is None) != (b is None) or (a is not None and not yk(a, b)):
            return False
    return True


c9 = [(kesir('x² + x − 2', 'x − 2'), lambda x: (x * x + x - 2) / (x - 2)),
      (kesir('x² − x − 2', 'x + 2'), lambda x: (x * x - x - 2) / (x + 2)),
      ('x + 1', lambda x: x + 1),
      (kesir('x² − 3x + 2', 'x − 2'), lambda x: (x * x - 3 * x + 2) / (x - 2)),
      (kesir('x² − x − 2', 'x − 2'), lambda x: (x * x - x - 2) / (x - 2))]
T.soru('Aşağıda grafiği verilen f fonksiyonu x = 2’de tanımsızdır.',
       [(f'f(x) = {a}', ayni(h)) for a, h in c9], True,
       '(x² − x − 2)/(x − 2) = (x − 2)(x + 1)/(x − 2): y = x + 1 doğrusu, x = 2’de delik.',
       sekil=g.svg(), sor='Buna göre f(x) aşağıdakilerden hangisi olabilir?')

# 14 --------------------------------------------------------------
f = P([((-3, 2), (0, 2)), ((0, -1), (3, 1))])
g = Graf(-3.8, 3.9, -1.8, 3, 33, 28)
kes(g, -3, 2); kes(g, 3, 1)
f.ciz(g)
g.isaret_x(-3); g.isaret_x(3)
g.isaret_y(2, sag=True); g.isaret_y(1); g.isaret_y(-1)
g.nokta(-3, 2); g.nokta(0, 2, bos=True); g.nokta(0, -1); g.nokta(3, 1)
ad(g, -2.7, 2.45)
l, r = round(sol(f, 0), 4), round(sag(f, 0), 4)
assert l == 2 and r == -1 and f(0) == -1
tur = 'kal' if yk(l, r) else 'sic'
T.soru('Aşağıda f fonksiyonunun grafiği verilmiştir.',
       [('Kaldırılabilir; limit −1', tur == 'kal' and yk(r, -1)),
        ('Sıçrama; sol limit 2, sağ limit −1', tur == 'sic' and yk(l, 2) and yk(r, -1)),
        ('Sıçrama; sol limit −1, sağ limit 2', tur == 'sic' and yk(l, -1) and yk(r, 2)),
        ('Kaldırılabilir; limit 2', tur == 'kal' and yk(l, 2)),
        ('Sonsuz süreksizlik; limit yok', abs(l) > 1e5 or abs(r) > 1e5)], True,
       'Soldan 2, sağdan −1: iki yan limit sonlu ve farklı → sıçrama.',
       sekil=g.svg(), sor='f’nin x = 0 noktasındaki süreksizliği için hangisi doğrudur?')

# 15 --------------------------------------------------------------
cz = [(a, b) for a in range(-30, 31) for b in range(-30, 31) if a + 1 == 2 + b and 6 + b == 3 * b - 4]
assert len(cz) == 1
T.soru(f'<p>f(x) = {parcali(("ax + 1", "x &lt; 1"), ("2x + b", "1 ≤ x ≤ 3"), ("bx − 4", "x &gt; 3"))}</p>'
       '<p>fonksiyonu gerçel sayılarda sürekli olduğuna göre a · b kaçtır?</p>',
       sik(11, 24, 30, 35, 42), cz[0][0] * cz[0][1], 'x = 3: 6 + b = 3b − 4 → b = 5; x = 1: a + 1 = 2 + b → a = 6. a·b = 30.')

# 16 --------------------------------------------------------------
tf, tg = {1: 2, 2: 5, 3: 4}, {1: 3, 2: 1, 3: 2}
T.soru('f ve g gerçel sayılarda sürekli fonksiyonlardır. Bazı değerleri tabloda verilmiştir.',
       sik(6, 7, 8, 10, 12), tf[tg[1]] + tf[1] * tg[1], 'Süreklilikten limit = değer: f(g(1)) + f(1)·g(1) = f(3) + 2·3 = 10.',
       sekil=tablo(['x', 1, 2, 3], ['f(x)', 2, 5, 4], ['g(x)', 3, 1, 2]),
       sor=f'Buna göre {lim("x→1")} [(f ∘ g)(x) + f(x)·g(x)] kaçtır?')

# 17 --------------------------------------------------------------
sgn = lambda x: 1 if x >= 0 else -1
o1 = not surekli(lambda x: sgn(x) + (-sgn(x)), 0)                        # karşı örnek: toplam sabit
o2 = all(not surekli(lambda x, p=p, q=q: p(x) + q(x), 0) for p, q in ((lambda x: x, sgn), (abs, sgn), (lambda x: x * x + 1, sgn)))
o3 = all(surekli(lambda x, p=p: abs(p(x)), 0) for p in (lambda x: x, lambda x: x - 2, lambda x: -x * x))
dk = {i for i, v in enumerate((o1, o2, o3), 1) if v}
T.soru('<p>f ve g gerçel sayılarda tanımlı fonksiyonlardır.</p>'
       + onculler('f ve g, x = a’da süreksiz ise f + g de x = a’da süreksizdir.',
                  'f, x = a’da sürekli ve g süreksiz ise f + g, x = a’da süreksizdir.',
                  'f, x = a’da sürekli ise |f| de x = a’da süreklidir.')
       + '<p>ifadelerinden hangileri her zaman doğrudur?</p>',
       onc_sik(dk, (1,), (2,), (3,), (1, 2), (2, 3)), True,
       'I yanlış: g = −f alınırsa toplam 0 olur. II ve III doğrudur.')

# 18 --------------------------------------------------------------
mm = [m for m in range(1, 30) if 3 * m * m == 12]
assert len(mm) == 1 and yk(round(((2 + E) ** 3 - 8) / E, 4), 12)
T.soru(f'<p>f(x) = {parcali((kesir("x³ − m³", "x − m"), "x ≠ m"), ("12", "x = m"))}</p>'
       '<p>fonksiyonu x = m’de sürekli ve m &gt; 0 olduğuna göre m kaçtır?</p>',
       sik(1, 2, 3, 4, 6), mm[0], 'Limit m² + m·m + m² = 3m² = 12 → m = 2.')

# 19 --------------------------------------------------------------
aa = [a for a in range(-30, 31) if 4 + 2 * a - 10 == 0]
assert yk(((2 + E) ** 2 + aa[0] * (2 + E) - 10) / E, 7)
T.soru(f'<p>f(x) = {parcali((kesir("x² + ax − 10", "x − 2"), "x ≠ 2"), ("7", "x = 2"))}</p>'
       '<p>fonksiyonu x = 2 noktasında sürekli olduğuna göre a kaçtır?</p>',
       sik(3, 4, 5, 7, 10), aa[0], 'Payda 0’a gittiğinden pay da 0: 2a − 6 = 0 → a = 3 (limit 7 ✓).')

# 20 --------------------------------------------------------------
f = P([((-2, 1), (2, 3)), ((2, 1), (4, 2))])
g = Graf(-2.8, 4.9, -.9, 4, 31, 28)
g.kilavuz(-2, 1); g.kilavuz(2, 3); g.kilavuz(4, 2)
g.cizgi_px(g.X(0), g.Y(3), g.X(2), g.Y(3), GRI, 1, True)
g.cizgi_px(g.X(0), g.Y(1), g.X(2), g.Y(1), GRI, 1, True)
f.ciz(g)
g.isaret_x(-2); g.isaret_x(2); g.isaret_x(4)
g.isaret_y(1); g.isaret_y(3)
g.nokta(-2, 1); g.nokta(2, 3, bos=True); g.nokta(2, 1); g.nokta(4, 2)
ad(g, 2.5, 2.75)
av = [a for a in range(-2, 5) if surekli(lambda x: (x - a) * f(x), 2)]
assert len(av) == 1
T.soru('Aşağıda [−2, 4] aralığında verilen f fonksiyonunun grafiği gösterilmiştir.', sik(-2, 0, 1, 2, 3), av[0],
       'x = 2’de (2 − a)·3 = (2 − a)·1 olmalı → a = 2.',
       sekil=g.svg(), sor='g(x) = (x − a) · f(x) fonksiyonu x = 2’de sürekli olduğuna göre a kaçtır?')

# 21 --------------------------------------------------------------
h = lambda x: 1 / (x + 2) if x < 1 else 1 / (x - 3)
n21 = [a for a in range(-10, 11) if not surekli(h, a)]
assert n21 == [-2, 1, 3]
T.soru(f'<p>f(x) = {parcali((kesir(1, "x + 2"), "x &lt; 1"), (kesir(1, "x − 3"), "x ≥ 1"))}</p>'
       '<p>fonksiyonu kaç farklı x değerinde süreksizdir?</p>',
       sik(2, 3, 4, 5, 6), len(n21), 'x = −2, x = 3 tanımsız; x = 1’de sol 1/3, sağ −1/2. Toplam 3.')

# 22 --------------------------------------------------------------
cz = [(a, b) for a in range(-20, 21) for b in range(-20, 21) if -2 * a + b == 3 and 2 * a + b == 3]
assert len(cz) == 1
T.soru(f'<p>f(x) = {parcali(("x² − 1", "|x| ≤ 2"), ("ax + b", "|x| &gt; 2"))}</p>'
       '<p>fonksiyonu gerçel sayılarda sürekli olduğuna göre a + b kaçtır?</p>',
       sik(-3, -1, 0, 1, 3), sum(cz[0]), '2a + b = 3 ve −2a + b = 3 → a = 0, b = 3.')

# 23 --------------------------------------------------------------
h = lambda x: (x - 5) / ((x - 1) ** .5 - 2)
assert yk(sol(h, 5), sag(h, 5))
T.soru(f'<p>f(x) = {parcali((kesir("x − 5", kok("x − 1") + " − 2"), "x &gt; 1, x ≠ 5"), ("k", "x = 5"))}</p>'
       '<p>fonksiyonu x = 5’te sürekli olduğuna göre k kaçtır?</p>',
       sik(F(1, 4), 2, 4, 6, 8), round(sol(h, 5)), f'Eşlenikle k = {lim("x→5")} ({kok("x − 1")} + 2) = 4.')

# 24 --------------------------------------------------------------
cz = [(a, b) for a in range(-30, 31) for b in range(-30, 31) if 1 + a + b == 0 and 2 + a == 5]
a_, b_ = cz[0]
assert len(cz) == 1 and yk(((1 + E) ** 2 + a_ * (1 + E) + b_) / E, 5)
T.soru(f'<p>f(x) = {parcali((kesir("x² + ax + b", "x − 1"), "x ≠ 1"), ("5", "x = 1"))}</p>'
       '<p>fonksiyonu x = 1’de sürekli olduğuna göre a · b kaçtır?</p>',
       sik(-12, -7, -1, 7, 12), a_ * b_, '1 + a + b = 0 ve limit 2 + a = 5 → a = 3, b = −4.')

# 25 --------------------------------------------------------------
ms = [m for m in range(-60, 61) if 4 * m * m - 4 * (m + 6) < 0]
T.soru(f'<p>f(x) = {kesir(1, "x² − 2mx + m + 6")}</p>'
       '<p>fonksiyonu tüm gerçel sayılarda sürekli olduğuna göre m kaç farklı tam sayı değeri alabilir?</p>',
       sik(1, 2, 3, 4, 5), len(ms), 'Δ = 4m² − 4m − 24 &lt; 0 → −2 &lt; m &lt; 3 → −1, 0, 1, 2.')

# 26 --------------------------------------------------------------
f = P([((-3, 0), (-1, 3)), ((-1, 3), (1, 1)), ((1, 1), (4, 4))])
g = Graf(-3.8, 4.9, -.9, 4.9, 29, 28)
kes(g, -1, 3); kes(g, 1, 1); kes(g, 4, 4)
f.ciz(g)
g.isaret_x(-3); g.isaret_x(-1); g.isaret_x(1); g.isaret_x(4)
g.isaret_y(1); g.isaret_y(2, ' '); g.yazi(0, 2, '2', '#222', 12, 'end', dx=-8, dy=10); g.isaret_y(3, sag=True); g.isaret_y(4)
g.nokta(-3, 0); g.nokta(4, 4)
ad(g, .85, 3.35)
kesis = []
for (a, ya), (b, yb) in f.p:
    if min(ya, yb) <= 2 <= max(ya, yb):
        kesis.append(a + (2 - ya) * (b - a) / (yb - ya))
assert len(set(round(x, 6) for x in kesis)) == 3 and all(yk(f(x), 2) for x in kesis)
T.soru('Aşağıda [−3, 4] aralığında sürekli f fonksiyonunun grafiği verilmiştir.', sik(1, 3, 4, 5, 6), len(kesis),
       'f(x) = 2 olan yerlerde payda 0 olur; y = 2 doğrusu grafiği 3 noktada keser.',
       sekil=g.svg(), sor=f'Buna göre h(x) = {kesir(1, "f(x) − 2")} fonksiyonu bu aralıkta kaç noktada süreksizdir?')

# 27 --------------------------------------------------------------
kk = [k for k in range(-100, 101) if 4 * 10 == 6 * 10 - k]
T.soru(f'<p>Bir ilçede x metreküp su kullanan abonenin ödeyeceği ücret (TL) aşağıdaki fonksiyonla hesaplanmaktadır.</p>'
       f'<p>Ü(x) = {parcali(("4x", "0 &lt; x ≤ 10"), ("6x − k", "x &gt; 10"))}</p>'
       '<p>Ü fonksiyonu sürekli olduğuna göre 25 metreküp su kullanan abone kaç TL öder?</p>',
       sik(90, 100, 110, 120, 130), 6 * 25 - kk[0], '40 = 60 − k → k = 20; Ü(25) = 150 − 20 = 130.')

# 28 --------------------------------------------------------------
f = P([((-3, -1), (-1, 1)), ((-1, 3), (1, 2)), ((1, 2), (4, 3.5))], ozel={1: 4})
g = Graf(-3.8, 4.9, -1.8, 4.9, 29, 26)
for x, y in ((-3, -1), (-1, 1), (-1, 3), (1, 2), (1, 4), (4, 3.5)):
    kes(g, x, y)
f.ciz(g)
g.isaret_x(-3, ust=True); g.isaret_x(-1); g.isaret_x(1); g.isaret_x(4)
g.isaret_y(-1, sag=True); g.isaret_y(1, sag=True); g.isaret_y(2); g.isaret_y(3, sag=True); g.isaret_y(4)
g.nokta(-3, -1); g.nokta(-1, 1, bos=True); g.nokta(-1, 3); g.nokta(1, 2, bos=True); g.nokta(1, 4); g.nokta(4, 3.5)
ad(g, 2.0, 1.5)
o1, o2 = limit_var(f, 1), surekli(f, 1)
o3 = (not limit_var(f, -1)) and abs(sol(f, -1)) < 1e5 and abs(sag(f, -1)) < 1e5
dk = {i for i, v in enumerate((o1, o2, o3), 1) if v}
T.soru('Aşağıda f fonksiyonunun grafiği verilmiştir.', onc_sik(dk, (1,), (3,), (1, 2), (1, 3), (2, 3)), True,
       'x = 1’de limit 2, f(1) = 4: limit var, süreksiz. x = −1’de sıçrama var.',
       sekil=g.svg(), sor=onculler('x = 1’de limiti vardır.', 'x = 1’de süreklidir.', 'x = −1’de sıçrama süreksizliği vardır.')
       + 'ifadelerinden hangileri doğrudur?')

# 29 --------------------------------------------------------------
aa = [a for a in range(-30, 31) if 3 * a - 1 == a + 5]
assert len(aa) == 1
sag29 = aa[0] + 5
assert 3 * aa[0] - 1 == sag29 == 8
T.soru(f'<p>f fonksiyonu gerçel sayılarda süreklidir.</p><p>{lim("x→2⁻")} f(x) = 3a − 1 ve f(2) = a + 5</p>'
       '<p>olduğuna göre ' + f'{lim("x→2⁺")} f(x) kaçtır?</p>',
       sik(3, 8, 9, 11, 14), sag29, 'Süreklilikte sol limit = f(2): 3a − 1 = a + 5 → a = 3. Sağ limit = f(2) = 8.')

# 30 --------------------------------------------------------------
av = [a for a in range(-40, 41) if surekli(lambda x: abs(x + a if x <= 1 else 4), 1)]
assert av == [-5, 3]
T.soru(f'<p>f(x) = {parcali(("x + a", "x ≤ 1"), ("4", "x &gt; 1"))}</p>'
       '<p>|f(x)| fonksiyonu gerçel sayılarda sürekli olduğuna göre a’nın alabileceği değerlerin toplamı kaçtır?</p>',
       sik(-8, -5, -2, 3, 8), sum(av), '|1 + a| = 4 → a = 3 veya a = −5 → toplam −2.')

T.yaz(D)
