"""AYT Matematik Fonksiyonlar 1 testi. Kullanım: python3 uret.py && python3 ../bas.py test.html cikti.pdf"""
import os, sys, math, re
from fractions import Fraction as F
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak')); sys.dont_write_bytecode = True
from ayt_test import *

T = Test('ayt-fonksiyonlar-1-yeni-nesil-test', 'Fonksiyonlar 1',
         ['Grafik okuma', 'Artan–azalan', 'Maksimum–minimum', 'Değişim hızı', 'Tanım kümesi',
          'Parçalı fonksiyon', 'Mutlak değer', 'Bileşke ve ters'], sure=50)

E = 1e-9
ADIM = F(1, 12)


def pl(N):
    """Noktalardan geçen kırık çizgi fonksiyonu."""
    def f(x):
        for (a, ya), (b, yb) in zip(N, N[1:]):
            if a - E <= x <= b + E:
                return ya + (yb - ya) * (x - a) / (b - a)
        raise ValueError(x)
    return f


def tara(a, b):
    return [a + ADIM * i for i in range(int((b - a) / ADIM) + 1)]


def kokler(f, a, b, k=0):
    """[a, b]’de f(x) = k kökleri (kırılma noktaları 1/12 adımlarında)."""
    X = tara(a, b)
    r = [float(x) for x in X if abs(f(x) - k) < E]
    r += [float(u + (k - f(u)) * (w - u) / (f(w) - f(u))) for u, w in zip(X, X[1:])
          if (f(u) - k) * (f(w) - k) < 0 and abs(f(u) - k) > E and abs(f(w) - k) > E]
    return sorted(r)


# ---------- etiket yerleştirme: yazı hiçbir çizgiye, noktaya, başka yazıya değmez ----------
def _kutu(x, y, m, boy, hiza):
    w = len(m) * boy * (.62 if boy < 13 else .68)
    x0 = x - (w / 2 if hiza == 'middle' else w if hiza == 'end' else 0)
    return (x0, y - boy * .76, x0 + w, y + (boy * .22 if re.search(r'[()gy]', m) else 1))


def _keser(k, p, q):
    t0, t1 = 0.0, 1.0
    for d, a, lo, hi in ((q[0] - p[0], p[0], k[0] - 1, k[2] + 1), (q[1] - p[1], p[1], k[1] - 1, k[3] + 1)):
        if abs(d) < 1e-9:
            if not lo < a < hi:
                return False
        else:
            u, v = sorted(((lo - a) / d, (hi - a) / d))
            t0, t1 = max(t0, u), min(t1, v)
    return t0 < t1


def _engel(g):
    seg, kut = [], []
    for e in g.g:
        if e.startswith('<line') and '#e4e7f4' not in e:
            a, b, c, d = (float(re.search(f' {n}="([^"]+)"', e)[1]) for n in ('x1', 'y1', 'x2', 'y2'))
            seg.append(((a, b), (c, d)))
        elif e.startswith('<path') and 'l-8' not in e:
            P = [(float(a), float(b)) for a, b in re.findall(r'[ML]([\d.]+) ([\d.]+)', e)]
            seg += list(zip(P, P[1:]))
        elif e.startswith('<circle'):
            x, y = (float(re.search(f' {n}="([^"]+)"', e)[1]) for n in ('cx', 'cy'))
            kut.append((x - 4.5, y - 4.5, x + 4.5, y + 4.5))
        elif e.startswith('<text'):
            x, y, boy = (float(re.search(f' {n}="([^"]+)"', e)[1]) for n in ('x', 'y', 'font-size'))
            kut.append(_kutu(x, y, re.search('>([^<]*)<', e)[1], boy, re.search('text-anchor="([^"]+)"', e)[1]))
    return seg, kut


def _koy(g, adaylar, m, renk, boy, egik=False):
    seg, kut = _engel(g)
    for x, y, hiza in adaylar:
        k = _kutu(x, y, m, boy, hiza)
        if k[0] < 0 or k[1] < 0 or k[2] > g.w or k[3] > g.h:
            continue
        if any(_keser(k, p, q) for p, q in seg) or any(
                k[0] < b[2] and b[0] < k[2] and k[1] < b[3] and b[1] < k[3] for b in kut):
            continue
        g.yazi_px(x, y, m, renk, boy, hiza, egik)
        return
    raise AssertionError(('yazıya yer yok', m, [round(g.X(0)), round(g.Y(0))]))


def bitir(g):
    for tur, v, ad in sorted(g.istek, key=lambda i: i[0]):
        ox, oy = g.X(v if tur == 'x' else 0), g.Y(v if tur == 'y' else 0)
        if tur == 'x':
            A = [(ox, oy + 16, 'middle'), (ox, oy - 8, 'middle'), (ox + 4, oy + 16, 'start'), (ox - 4, oy + 16, 'end'),
                 (ox + 5, oy - 7, 'start'), (ox - 5, oy - 7, 'end'), (ox + 9, oy + 16, 'start'), (ox - 9, oy + 16, 'end')]
        else:
            A = [(ox - 7, oy + 4.5, 'end'), (ox + 7, oy + 4.5, 'start'), (ox - 7, oy - 3, 'end'), (ox + 7, oy - 3, 'start'),
                 (ox - 7, oy + 13, 'end'), (ox + 7, oy + 13, 'start'), (ox - 14, oy + 4.5, 'end'), (ox + 14, oy + 4.5, 'start'),
                 (ox - 22, oy + 4.5, 'end'), (ox + 22, oy + 4.5, 'start')]
        _koy(g, A, ad, '#222', 12)
    for m, renk, boy, egik, A in g.adlar:
        _koy(g, A, m, renk, boy, egik)
    return g.svg()


def tx(g, x, ad=None):
    ox, oy = g.X(x), g.Y(0)
    g.cizgi_px(ox, oy - 3.5, ox, oy + 3.5, '#222', 1.2)
    g.istek.append(('x', x, ad or str(x).replace('-', '−')))


def ty(g, y, ad=None):
    ox, oy = g.X(0), g.Y(y)
    g.cizgi_px(ox - 3.5, oy, ox + 3.5, oy, '#222', 1.2)
    g.istek.append(('y', y, ad or str(y).replace('-', '−')))


def isim(g, x, y, m, renk, hiza='start'):
    """Eğri adı: (x, y) noktasının yakınında boş bir yere."""
    a, b = g.X(x), g.Y(y)
    g.adlar.append((m, renk, 14, True, [(a + 6, b + 4, 'start'), (a, b - 8, 'middle'), (a + 6, b + 12, 'start'),
                                        (a - 6, b - 5, 'end'), (a, b + 18, 'middle'), (a - 8, b + 6, 'end'),
                                        (a + 8, b - 6, 'start')]))


def graf(x0, x1, y0, y1, bx, by=None, xad='x', yad='y', izgara=(1, 1)):
    g = Graf(x0, x1, y0, y1, bx, by, pay=34)
    del g.g[-2:]
    if izgara:
        ek = []
        def c(a, b, c_, d):
            ek.append(f'<line x1="{a}" y1="{b}" x2="{c_}" y2="{d}" stroke="#e4e7f4" stroke-width="1"/>')
        for i in range(math.ceil(x0 / izgara[0]), math.floor(x1 / izgara[0]) + 1):
            c(g.X(i * izgara[0]), g.Y(y0), g.X(i * izgara[0]), g.Y(y1))
        for i in range(math.ceil(y0 / izgara[1]), math.floor(y1 / izgara[1]) + 1):
            c(g.X(x0), g.Y(i * izgara[1]), g.X(x1), g.Y(i * izgara[1]))
        g.g[:0] = ek
    g.istek = []
    ox, oy = g.X(x1), g.Y(0)
    g.adlar = [(xad, '#222', 13, True, [(ox + 12, oy + 17, 'middle') if len(xad) < 3 else (ox + 30, oy - 8, 'end'),
                                        (ox + 30, oy + 30, 'end'), (ox + 30, oy - 14, 'end')]),
               (yad, '#222', 13, True, [(g.X(0) + 9, g.Y(y1) - 6, 'start')])]
    return g


def kirik(g, N, renk=MAVI, uclar=True):
    for p, q in zip(N, N[1:]):
        g.parca(p, q, renk)
    if uclar:
        g.nokta(*N[0], renk); g.nokta(*N[-1], renk)


def sayi(*d):
    return [(str(x).replace('-', '−'), x) for x in d]


# 1
N = [(0, 4), (6, 2), (14, 12), (20, 6), (24, 8)]
g = graf(0, 25, 0, 13, 9.4, 10, 't (saat)', '°C', (2, 2))
kirik(g, N, KIRMIZI)
for x in (6, 14, 20, 24): g.kilavuz(x, pl(N)(x)); tx(g, x)
for y in (2, 4, 6, 8, 12): ty(g, y)
for x, y in N[1:-1]: g.cizgi_px(g.X(0), g.Y(y), g.X(x), g.Y(y), GRI, 1, True)
T.soru('Bir şehirde bir gün boyunca hava sıcaklığının saate göre değişimi aşağıdaki grafikte verilmiştir.',
       sayi(8, 10, 12, 14, 18), dogru=sum(b - a for (a, u), (b, w) in zip(N, N[1:]) if w > u),
       cozum='Artan aralıklar [6, 14] ve [20, 24]: 8 + 4 = 12 saat.', sekil=bitir(g),
       sor='Buna göre sıcaklığın arttığı zaman aralıklarının toplam uzunluğu kaç saattir?')

# 2
X, Y = [0, 3, 4, 8, 10], [2, 11, 16, 28, 29]
ar = [(0, 3), (3, 4), (4, 8), (8, 10), (0, 10)]
oran = lambda a, b: F(Y[X.index(b)] - Y[X.index(a)], b - a)
en = max(ar, key=lambda p: oran(*p))
assert [oran(*p) for p in ar].count(oran(*en)) == 1
T.soru('Bir f fonksiyonunun bazı x değerlerinde aldığı değerler tabloda verilmiştir.',
       [(f'[{a}, {b}]', (a, b)) for a, b in ar], dogru=en,
       cozum='Değişim hızları sırasıyla 3, 5, 3, 1/2 ve 27/10’dur; en büyüğü [3, 4] aralığındadır.',
       sekil=tablo(['x'] + X, ['f(x)'] + Y),
       sor='Buna göre f’nin ortalama değişim hızı aşağıdaki aralıkların hangisinde en büyüktür?')

# 3
d = lambda t: 6 * t * t + 28 * t
assert d(2) == 80 and d(5) == 290
g = graf(0, 5.6, 0, 350, 36, .5, 't (saat)', 'km', None)
g.egri(d, 0, 5.5)
for t in (2, 5):
    g.kilavuz(t, d(t)); g.cizgi_px(g.X(0), g.Y(d(t)), g.X(t), g.Y(d(t)), GRI, 1, True)
    tx(g, t); ty(g, d(t)); g.nokta(t, d(t))
T.soru('Bir aracın aldığı yolun (km) zamana (saat) göre değişimi aşağıdaki grafikte verilmiştir.',
       sayi(58, 70, 75, 105, 210), dogru=F(d(5) - d(2), 3),
       cozum='(290 − 80) / (5 − 2) = 70 km/saat.', sekil=bitir(g),
       sor='Buna göre aracın 2. ve 5. saatler arasındaki ortalama hızı saatte kaç km’dir?')

# 4
N = [(-3, 1), (-1, 4), (2, -2), (5, 3)]
g = graf(-4, 6, -3, 5, 24, 20)
kirik(g, N)
for x, y in N: g.kilavuz(x, y)
for y, x in ((1, -3), (4, -1), (-2, 2), (3, 5)): g.cizgi_px(g.X(0), g.Y(y), g.X(x), g.Y(y), GRI, 1, True)
tx(g, -3); tx(g, -1); tx(g, 2); tx(g, 5)
ty(g, 1); ty(g, 4); ty(g, 3); ty(g, -2)
f = pl(N)
goruntu = [f(x) for x in tara(-3, 5)]
say4 = len(range(-3, 6)) + len(range(math.ceil(min(goruntu)), math.floor(max(goruntu)) + 1))
T.soru('Grafiği verilen f fonksiyonunun tanım ve görüntü kümeleri birer kapalı aralıktır.',
       sayi(9, 11, 14, 15, 16), dogru=say4,
       cozum='Tanım [−3, 5]: 9 tam sayı; görüntü [−2, 4]: 7 tam sayı; toplam 16.', sekil=bitir(g),
       sor='Buna göre f’nin tanım kümesindeki ve görüntü kümesindeki tam sayıların sayılarının toplamı kaçtır?')

# 5
N = [(-5, -1), (-2, 3), (1, -2), (4, 2), (6, 1)]
f = pl(N)
g = graf(-6, 7, -3, 4, 21, 21)
kirik(g, N)
for x, y in N: g.kilavuz(x, y)
for x, y in N: g.cizgi_px(g.X(0), g.Y(y), g.X(x), g.Y(y), GRI, 1, True)
tx(g, -5); tx(g, -2); tx(g, 1); tx(g, 4); tx(g, 6)
ty(g, 3); ty(g, -2); ty(g, -1); ty(g, 2); ty(g, 1)
v = tara(-2, 1)
d1 = all(f(a) > f(b) for a, b in zip(v, v[1:]))
d2 = max(f(x) for x in tara(-5, 6)) == -2
d3 = len(kokler(f, -5, 6)) == 3
kume = {i for i, x in enumerate((d1, d2, d3), 1) if x}
T.soru('[−5, 6] aralığında tanımlı f fonksiyonunun grafiği verilmiştir.',
       [('Yalnız I', kume == {1}), ('Yalnız III', kume == {3}), ('I ve II', kume == {1, 2}),
        ('I ve III', kume == {1, 3}), ('II ve III', kume == {2, 3})], dogru=True,
       cozum='I doğru. En büyük değer 3’tür (II yanlış). Grafik x eksenini 3 noktada keser (III doğru).',
       sekil=bitir(g) + onculler('f, [−2, 1] aralığında azalandır.', 'f’nin en büyük değeri −2’dir.',
                                'f(x) = 0 denkleminin üç farklı kökü vardır.'),
       sor='Buna göre yukarıdaki ifadelerden hangileri doğrudur?')

# 6
tk = [x for x in range(-20, 10) if x - 2 >= 0 and x * x - 16 != 0]
T.soru(f'<p class="mb">f(x) = {kesir(kok("x − 2"), "x² − 16")}</p><p>fonksiyonunun en geniş tanım kümesinde bulunan ve 10’dan küçük olan kaç tam sayı vardır?</p>',
       sayi(5, 6, 7, 8, 9), dogru=len(tk), cozum='x ≥ 2 ve x ≠ 4: 2, 3, 5, 6, 7, 8, 9 olmak üzere 7 tane.')

# 7
tk = [x for x in range(-20, 21) if x + 3 >= 0 and 5 - x > 0]
T.soru(f'<p class="mb">f(x) = {kok("x + 3")} + {kesir(1, kok("5 − x"))}</p><p>fonksiyonunun en geniş tanım kümesinde kaç tam sayı vardır?</p>',
       sayi(5, 6, 7, 8, 9), dogru=len(tk), cozum='x ≥ −3 ve x &lt; 5: −3’ten 4’e kadar 8 tam sayı.')

# 8
sol, sag = (lambda x: x + 3), (lambda x: 3 - x)
f = lambda x: sol(x) if x < 1 else sag(x)
g = graf(-4, 5, -2, 5, 25, 22)
g.parca((-4, sol(-4)), (1, sol(1))); g.parca((1, sag(1)), (5, sag(5)), TURUNCU)
g.kilavuz(1, 4); g.cizgi_px(g.X(0), g.Y(4), g.X(1), g.Y(4), GRI, 1, True)
g.cizgi_px(g.X(0), g.Y(2), g.X(1), g.Y(2), GRI, 1, True)
g.nokta(1, 4, bos=True); g.nokta(1, 2, TURUNCU)
tx(g, -3); tx(g, 1); tx(g, 3)
ty(g, 4); ty(g, 3); ty(g, 2)
T.soru('Gerçel sayılarda tanımlı, iki doğrusal parçadan oluşan f parçalı fonksiyonunun grafiği verilmiştir.',
       sayi(3, 4, 5, 6, 8), dogru=f(1) + f(f(-1)),
       cozum='f(1) = 2 (dolu nokta); f(−1) = 2 ve f(2) = 1. Toplam 3.', sekil=bitir(g),
       sor='Buna göre f(1) + f(f(−1)) kaçtır?')

# 9
f = lambda x: abs(x - 2) - 3
assert f(-1) == 0 and f(5) == 0
g = graf(-3, 7, -4, 3, 23, 20)
g.egri(f, -3, 7, n=200)
tx(g, -1); tx(g, 5)
T.soru('a ve b pozitif gerçel sayılar olmak üzere f(x) = |x − a| − b fonksiyonunun grafiği verilmiştir.',
       sayi(1, 3, 5, 6, 9), dogru=f(8),
       cozum='a, köklerin orta noktasıdır: a = 2. |5 − 2| = b ise b = 3; f(8) = 3.', sekil=bitir(g),
       sor='Buna göre f(8) kaçtır?')

# 10
h = lambda x: abs(x + 2) + abs(x - 5)
m = min(h(x) for x in range(-30, 31))
assert m == 7
T.soru('<p class="mb">f(x) = |x + 2| + |x − 5|</p><p>fonksiyonu en küçük değerini kaç farklı x tam sayısı için alır?</p>',
       sayi(2, 5, 6, 7, 8), dogru=sum(1 for x in range(-30, 31) if h(x) == m),
       cozum='En küçük değer 7’dir ve her x ∈ [−2, 5] için alınır: 8 tam sayı.')

# 11
N = [(-4, 3), (-2, 0), (0, -2), (1, 0), (3, 3), (4, 0), (6, -2)]
f = pl(N)
g = graf(-5, 7, -3, 4, 22, 21)
kirik(g, N)
g.kilavuz(-4, 3); g.kilavuz(6, -2)
g.cizgi_px(g.X(0), g.Y(3), g.X(-4), g.Y(3), GRI, 1, True)
g.cizgi_px(g.X(0), g.Y(-2), g.X(6), g.Y(-2), GRI, 1, True)
tx(g, -4); tx(g, -2); tx(g, 1); tx(g, 4); tx(g, 6)
ty(g, 3); ty(g, -2)
T.soru('[−4, 6] aralığında tanımlı f fonksiyonunun grafiği verilmiştir.',
       sayi(3, 4, 5, 6, 7), dogru=sum(1 for x in range(-4, 7) if f(F(x)) < 0),
       cozum='f &lt; 0: (−2, 1) ve (4, 6]; tam sayılar −1, 0, 5, 6.', sekil=bitir(g),
       sor='Buna göre f(x) &lt; 0 eşitsizliğini sağlayan kaç tam sayı vardır?')

# 12
f = lambda x: x + 1
gg = lambda x: abs(2 * x - 4)
g = graf(-1, 5.4, -1, 6, 30, 22)
g.egri(f, 0, 4.7); g.parca((0, 4), (2, 0), TURUNCU); g.parca((2, 0), (4.7, gg(4.7)), TURUNCU)
for x in (1, 2, 3, 4): tx(g, x)
for y in (1, 2, 3, 4, 5): ty(g, y)
g.nokta(0, 1); g.nokta(0, 4, TURUNCU)
isim(g, 4.7, f(4.7), 'f', MAVI)
isim(g, 4.7, gg(4.7), 'g', TURUNCU)
T.soru('[0, ∞) aralığında f doğrusal fonksiyonu ile g(x) = |ax + b| biçimindeki g fonksiyonunun grafiklerinin bir bölümü verilmiştir.',
       sayi(4, 5, 6, 7, 8), dogru=f(gg(1)) + gg(f(3)),
       cozum='g(1) = 2, f(2) = 3; f(3) = 4, g(4) = 4. Toplam 7.', sekil=bitir(g),
       sor='Buna göre (f ∘ g)(1) + (g ∘ f)(3) toplamı kaçtır?')

# 13
o13 = F(4 * (3 - 1) + 1 * (7 - 3), 7 - 1)
T.soru('<p>Bir f fonksiyonunun [1, 3] aralığındaki ortalama değişim hızı 4, [3, 7] aralığındaki ortalama değişim hızı 1’dir.</p><p>Buna göre f’nin [1, 7] aralığındaki ortalama değişim hızı kaçtır?</p>',
       [(kesir(1, 2), F(1, 2)), ('1', 1), (kesir(3, 2), F(3, 2)), ('2', 2), (kesir(5, 2), F(5, 2))], dogru=o13,
       cozum='f(3) − f(1) = 8, f(7) − f(3) = 4; (8 + 4) / 6 = 2.')

# 14
def paydasiz(m):
    return 16 - 4 * m < 0
T.soru(f'<p class="mb">f(x) = {kesir("x + 3", "x² − 4x + m")}</p><p>fonksiyonunun en geniş tanım kümesi gerçel sayılar kümesi olduğuna göre m’nin alabileceği en küçük tam sayı değeri kaçtır?</p>',
       sayi(3, 4, 5, 6, 8), dogru=min(m for m in range(-50, 51) if paydasiz(m)),
       cozum='Payda sıfır olmamalı: Δ = 16 − 4m &lt; 0, m &gt; 4. En küçük tam sayı 5.')

# 15
N = [(-4, -2), (-2, 3), (1, -1), (4, 4)]
f = pl(N)
g = graf(-5, 5, -3, 5, 25, 20)
kirik(g, N)
for x, y in N:
    g.kilavuz(x, y); g.cizgi_px(g.X(0), g.Y(y), g.X(x), g.Y(y), GRI, 1, True)
tx(g, -4); tx(g, -2); tx(g, 1); tx(g, 4)
ty(g, 3); ty(g, 4); ty(g, -1); ty(g, -2)
T.soru('[−4, 4] aralığında tanımlı f fonksiyonunun grafiği verilmiştir.',
       sayi(1, 2, 3, 4, 5), dogru=sum(1 for k in range(-10, 11) if len(kokler(f, -4, 4, k)) == 3),
       cozum='Üç kök için −1 &lt; k &lt; 3 olmalı: k = 0, 1, 2.', sekil=bitir(g),
       sor='Buna göre f(x) = k denkleminin üç farklı gerçel kökü olmasını sağlayan kaç k tam sayısı vardır?')

# 16
ft = dict(zip(range(1, 6), (3, 5, 1, 2, 4)))
gt = dict(zip(range(1, 6), (2, 4, 5, 1, 3)))
ters = lambda h: {v: k for k, v in h.items()}
T.soru('{1, 2, 3, 4, 5} kümesinden kendisine tanımlı, bire bir ve örten f ile g fonksiyonlarının değerleri tabloda verilmiştir.',
       sayi(4, 5, 6, 7, 8), dogru=ft[ters(gt)[4]] + ters(ft)[1],
       cozum='g(2) = 4 olduğundan f(g⁻¹(4)) = f(2) = 5; f⁻¹(1) = 3. Toplam 8.',
       sekil=tablo(['x', 1, 2, 3, 4, 5], ['f(x)'] + list(ft.values()), ['g(x)'] + list(gt.values())),
       sor='Buna göre (f ∘ g⁻¹)(4) + f⁻¹(1) toplamı kaçtır?')

# 17
f = lambda x: 2 * x - 2
g = graf(-2, 5, -3, 6, 28, 18)
g.egri(f, -.4, 3.8)
g.kilavuz(3, 4); g.cizgi_px(g.X(0), g.Y(4), g.X(3), g.Y(4), GRI, 1, True)
g.nokta(0, -2); g.nokta(3, 4)
tx(g, 3); ty(g, 4); ty(g, -2)
T.soru('Bir doğrusal f fonksiyonunun grafiği aşağıda verilmiştir.',
       sayi(1, 2, 3, 4, 10), dogru=F(6 + 2, 2),
       cozum='f(x) = 2x − 2; 2x − 2 = 6 ise x = 4.', sekil=bitir(g), sor='Buna göre f⁻¹(6) kaçtır?')
assert f(F(6 + 2, 2)) == 6

# 18
x18 = F(11 - 3, 4)
T.soru('<p class="mb">f(2x − 1) = 4x + 3</p><p>eşitliğini sağlayan bire bir ve örten f fonksiyonu için f⁻¹(11) kaçtır?</p>',
       sayi(3, 4, 5, 11, 47), dogru=2 * x18 - 1,
       cozum='4x + 3 = 11 ise x = 2; f(3) = 11, yani f⁻¹(11) = 3.')

# 19
A = [a for a in range(-30, 31) if a - 2 > 0 and a - 7 < 0]
T.soru('<p>f(x) = (a − 2)x + 5 fonksiyonu artan, g(x) = (a − 7)x + 1 fonksiyonu azalandır.</p><p>Buna göre a’nın alabileceği tam sayı değerlerinin toplamı kaçtır?</p>',
       sayi(14, 15, 18, 20, 27), dogru=sum(A), cozum='a − 2 &gt; 0 ve a − 7 &lt; 0: a = 3, 4, 5, 6; toplam 18.')

# 20
N = [(0, 120), (2, 80), (5, 80), (9, 0)]
f = pl(N)
g = graf(0, 10, 0, 135, 22, 1.1, 't (saat)', 'L', None)
kirik(g, N)
for t in (2, 5): g.kilavuz(t, f(t)); tx(g, t)
g.cizgi_px(g.X(0), g.Y(80), g.X(2), g.Y(80), GRI, 1, True)
tx(g, 9); ty(g, 80); ty(g, 120)
h = lambda a, b: F(int(f(b) - f(a)), b - a)
d1, d2, d3 = h(2, 5) == 0, h(0, 2) == -20, -h(5, 9) > -h(0, 2)
kume = {i for i, x in enumerate((d1, d2, d3), 1) if x}
T.soru('Bir depodaki su miktarının (L) zamana (saat) göre değişimi aşağıdaki grafikte verilmiştir.',
       [('I ve II', kume == {1, 2}), ('Yalnız I', kume == {1}), ('Yalnız II', kume == {2}),
        ('II ve III', kume == {2, 3}), ('I, II ve III', kume == {1, 2, 3})], dogru=True,
       cozum='[2, 5]’te miktar sabit. İlk aşamada 40/2 = 20, son aşamada 80/4 = 20 L/saat azalır; III yanlış.',
       sekil=bitir(g) + onculler('[2, 5] aralığında ortalama değişim hızı sıfırdır.',
                                'İlk 2 saatte depodaki su saatte ortalama 20 L azalmıştır.',
                                'Depo, son aşamada ilk aşamaya göre daha hızlı boşalmıştır.'),
       sor='Buna göre yukarıdaki ifadelerden hangileri doğrudur?')

# 21
f = lambda x: abs(x - 3)
g = graf(-1, 7, -1, 4, 30, 28)
g.g.append(f'<polygon points="{g.X(1)},{g.Y(2)} {g.X(3)},{g.Y(0)} {g.X(5)},{g.Y(2)}" fill="#c9d3ff"/>')
g.egri(f, -.6, 6.6, n=360)
g.parca((-.8, 2), (6.6, 2), TURUNCU, 2)
tx(g, 3)
g.adlar.append(('y = 2', TURUNCU, 12, False, [(g.X(7), g.Y(2) + 17, 'end'), (g.X(7), g.Y(2) - 7, 'end')]))
isim(g, 6.6, f(6.6), 'f', MAVI)
al = sum((2 - f((i + .5) / 1000 + 1)) / 1000 for i in range(4000))
T.soru('f(x) = |x − 3| fonksiyonunun grafiği ile y = 2 doğrusu verilmiştir.',
       sayi(2, 4, 6, 8, 9), dogru=round(al, 6), cozum='Kesişimler x = 1 ve x = 5: taban 4, yükseklik 2; alan 4.',
       sekil=bitir(g), sor='Buna göre boyalı bölgenin alanı kaç birimkaredir?')

# 22
N = [(0, 3), (2, -1), (4, 1), (6, 2)]
f = pl(N)
g = graf(-1, 7, -2, 4, 29, 23)
kirik(g, N, uclar=False); g.nokta(0, 3)
for x, y in N[1:]:
    g.kilavuz(x, y); g.cizgi_px(g.X(0), g.Y(y), g.X(x), g.Y(y), GRI, 1, True)
tx(g, 2); tx(g, 4); tx(g, 6)
for y in (-1, 1, 2, 3): ty(g, y)
cift = lambda x: f(abs(x))
T.soru('Gerçel sayılarda tanımlı f çift fonksiyonunun grafiğinin x ≥ 0 için olan bölümü verilmiştir. Grafik x = 6’dan sonra artmaya devam etmektedir.',
       sayi(1, 2, 3, 4, 6), dogru=len(kokler(cift, -6, 6, 1)),
       cozum='x ≥ 0 için kökler 1 ve 4; çift fonksiyon olduğundan ±1, ±4: 4 kök.', sekil=bitir(g),
       sor='Buna göre f(x) = 1 denkleminin kaç farklı gerçel kökü vardır?')

# 23
N = [(0, 0), (1, 2), (3, -2), (4, 0)]
p = lambda x: pl(N)(x % 4)
g = graf(0, 8.6, -3, 3, 27, 22)
kirik(g, N, uclar=False)
for a, b in zip(N, N[1:]):
    g.parca((a[0] + 4, a[1]), (b[0] + 4, b[1]), MAVI, 2, True)
for x, y in ((1, 2), (3, -2)):
    g.kilavuz(x, y); g.cizgi_px(g.X(0), g.Y(y), g.X(x), g.Y(y), GRI, 1, True)
tx(g, 1); tx(g, 3); tx(g, 4); tx(g, 8)
ty(g, 2); ty(g, -2)
T.soru('Gerçel sayılarda tanımlı ve her x için f(x + 4) = f(x) koşulunu sağlayan f fonksiyonunun grafiği verilmiştir.',
       sayi(-2, -1, 0, 2, 4), dogru=p(15) + p(22),
       cozum='f(15) = f(3) = −2, f(22) = f(2) = 0; toplam −2.', sekil=bitir(g),
       sor='Buna göre f(15) + f(22) toplamı kaçtır?')

# 24
kl = [a for a in range(-20, 21) if (a * a - 1 if a <= 1 else 5 - a) == 3]
T.soru(f'<p class="mb">f(x) = {parcali(("x² − 1", "x ≤ 1"), ("5 − x", "x &gt; 1"))}</p><p>olduğuna göre f(a) = 3 eşitliğini sağlayan a değerlerinin toplamı kaçtır?</p>',
       sayi(-2, -1, 0, 2, 4), dogru=sum(kl),
       cozum='a ≤ 1: a² = 4, a = −2. a &gt; 1: 5 − a = 3, a = 2. Toplam 0.')

# 25
def artan25(k):
    v = [2 * x + 1 if x <= 2 else x + k for x in (F(i, 8) for i in range(0, 41))]
    return all(a < b for a, b in zip(v, v[1:]))


T.soru(f'<p class="mb">f(x) = {parcali(("2x + 1", "x ≤ 2"), ("x + k", "x &gt; 2"))}</p><p>fonksiyonu gerçel sayılar kümesinde artan olduğuna göre k’nin alabileceği en küçük değer kaçtır?</p>',
       sayi(-1, 0, 1, 2, 3), dogru=min(k for k in (F(i, 4) for i in range(-40, 41)) if artan25(k)),
       cozum='f(2) = 5’tir. x &gt; 2 için x + k &gt; 5 olmalı; 2 + k ≥ 5, k ≥ 3.')

# 26
T.soru('<p class="mb">f(x) = 12 − 3|x − 4|</p><p>olduğuna göre f(x) &gt; 3 eşitsizliğini sağlayan kaç x tam sayısı vardır?</p>',
       sayi(4, 5, 6, 7, 8), dogru=sum(1 for x in range(-30, 31) if 12 - 3 * abs(x - 4) > 3),
       cozum='|x − 4| &lt; 3, yani 1 &lt; x &lt; 7: 5 tam sayı.')

# 27
N = [(-5, -2), (-3, 0), (-1, 3), (2, 0), (3, -1), (4, 0), (5, 2)]
f = pl(N)
g = graf(-6, 6, -3, 4, 22, 21)
kirik(g, N)
for x, y in ((-5, -2), (-1, 3), (3, -1), (5, 2)):
    g.kilavuz(x, y); g.cizgi_px(g.X(0), g.Y(y), g.X(x), g.Y(y), GRI, 1, True)
tx(g, -5); tx(g, -3); tx(g, -1); tx(g, 2); tx(g, 3); tx(g, 4); tx(g, 5)
ty(g, -2); ty(g, -1); ty(g, 3); ty(g, 2)
T.soru('[−5, 5] aralığında tanımlı f fonksiyonunun grafiği verilmiştir.',
       sayi(3, 5, 6, 7, 8), dogru=sum(1 for x in range(-5, 6) if f(F(x)) >= 0),
       cozum='f(x) ≥ 0: [−3, 2] ve [4, 5]; 6 + 2 = 8 tam sayı.', sekil=bitir(g),
       sor=f'Buna göre g(x) = {kok("f(x)")} fonksiyonunun en geniş tanım kümesinde kaç tam sayı vardır?')

# 28
f = lambda x: x + 1
gg = lambda x: 4 - x / 2
g = graf(-3, 10, -2, 6, 20, 19)
g.egri(f, -2.5, 4.6); g.egri(gg, -2.5, 9.5, TURUNCU)
tx(g, -1); tx(g, 8)
isim(g, 4.6, f(4.6), 'f', MAVI)
isim(g, 9.5, gg(9.5), 'g', TURUNCU)
assert f(-1) == 0 and gg(8) == 0
T.soru('f ve g doğrusal fonksiyonlarının grafikleri verilmiştir.',
       sayi(8, 9, 10, 11, 12), dogru=sum(1 for x in range(-40, 41) if f(x) * gg(x) > 0),
       cozum='İkisi aynı işaretli olmalı: −1 &lt; x &lt; 8; 0’dan 7’ye 8 tam sayı.', sekil=bitir(g),
       sor='Buna göre f(x) · g(x) &gt; 0 eşitsizliğini sağlayan kaç tam sayı vardır?')

# 29
v = [(i / 100) ** 2 for i in range(-200, 301)]
T.soru('f: [−2, 3] → ℝ, f(x) = x² fonksiyonunun görüntü kümesinde kaç tam sayı vardır?',
       sayi(6, 7, 8, 9, 10), dogru=math.floor(max(v)) - math.ceil(min(v)) + 1,
       cozum='En küçük değer f(0) = 0, en büyük f(3) = 9: görüntü [0, 9], 10 tam sayı.')

# 30
f = lambda x: F(3 * x + 4, x - 2)
a30, b30 = 2, 3
assert all(f(x) != b30 for x in range(-50, 51) if x != a30)
assert all(f(F(4 + 2 * y, y - 3)) == y for y in range(-20, 21) if y != 3)
T.soru(f'<p>f: ℝ − {{a}} → ℝ − {{b}} fonksiyonu bire bir ve örtendir.</p><p class="mb">f(x) = {kesir("3x + 4", "x − 2")}</p><p>Buna göre a + b toplamı kaçtır?</p>',
       sayi(5, 6, 7, 8, 9), dogru=a30 + b30,
       cozum='Payda x = 2’de sıfır: a = 2. y = 3 değeri alınamaz: b = 3; a + b = 5.')

# Sayfa düzeni: her sütuna 3 soru sığacak sıra (yaklaşık kolaydan zora).
sira = [1, 2, 29,  3, 6, 7,  4, 8, 30,  5, 10, 14,  9, 11, 13,
        12, 28, 18,  17, 15, 19,  20, 24, 25,  21, 22, 16,  23, 27, 26]
assert sorted(sira) == list(range(1, 31))
T.S = [T.S[i - 1] for i in sira]
T.yaz(D)
