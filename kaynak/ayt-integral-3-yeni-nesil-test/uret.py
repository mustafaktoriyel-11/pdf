"""AYT İntegral 3 testi (30 soru, 50 dk). Kullanım: python3 uret.py  ->  test.html"""
import os, sys
from fractions import Fraction as Q
from math import pi, sqrt, sin
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.dont_write_bytecode = True
from ayt_test import *

BOYA, PEMBE = '#d3daf9', '#fbd0d0'

T = Test('ayt-integral-3-yeni-nesil-test', 'İntegral 3',
         ['Eğri–eksen alanı', 'İki eğri arası', 'y eksenine göre alan', 'Geometrik yorum',
          'Yer değiştirme ve yol', 'Birikim', 'Parametreli alan'], sure=50)


def I(f, a, b, n=4000):
    """sayısal belirli integral (orta nokta; uçtaki köklü/kırıklı fonksiyonlara dayanıklı)."""
    h = (b - a) / n
    return h * sum(f(a + (i + .5) * h) for i in range(n))


def S(f, noktalar):
    """∫f: kırılma/kök noktalarından bölerek."""
    return sum(I(f, a, b) for a, b in zip(noktalar, noktalar[1:]))


def R(x, p=12):
    """sayısal sonucu kesre yuvarla (yakınlık denetimiyle)."""
    q = Q(x).limit_denominator(p)
    assert abs(float(q) - x) < 1e-4, (x, q)
    return q


def sik(*d):
    """artan sıralı sayısal şıklar."""
    assert list(d) == sorted(d), d
    out = []
    for x in d:
        x = Q(x)
        s = str(abs(x.numerator)) if x.denominator == 1 else kesir(abs(x.numerator), x.denominator)
        out.append((('−' if x < 0 else '') + s, x))
    return out


def pl(pts):
    """parçalı doğrusal fonksiyon."""
    def f(x):
        for (a, fa), (b, fb) in zip(pts, pts[1:]):
            if a <= x <= b:
                return fa + (fb - fa) * (x - a) / (b - a)
        raise ValueError(x)
    return f


def boya(g, ust, alt_, a, b, renk=BOYA, n=160):
    xs = [a + (b - a) * i / n for i in range(n + 1)]
    p = [(x, ust(x)) for x in xs] + [(x, alt_(x)) for x in reversed(xs)]
    g.g.insert(0, '<path d="M' + 'L'.join(f'{g.X(x)} {g.Y(y)}' for x, y in p) + f'Z" fill="{renk}"/>')


def adlar(g, x='x', y='y'):
    return g.svg().replace('>x</text>', f'>{x}</text>').replace('>y</text>', f'>{y}</text>')


def yol_(g, pts, renk=MAVI):
    for p, q in zip(pts, pts[1:]):
        g.parca(p, q, renk)


sifir = lambda x: 0
ALAN = 'Buna göre taralı bölgenin alanı kaç birimkaredir?'

# 1
f = lambda x: -x * x + 6 * x
g = Graf(-1, 7, -1.5, 10, 24, 10.5)
boya(g, f, sifir, 0, 6); g.egri(f, -.2, 6.2)
g.yazi(6, 0, '6', '#222', 12, 'start', dx=5, dy=-6)
s1 = R(I(f, 0, 6))
T.soru('Şekilde y = −x² + 6x eğrisi ile x ekseni arasında kalan bölge taralıdır.', sik(18, 27, 36, 54, 72), s1,
       f"{integral(0, 6, '(6x − x²) dx')} = 108 − 72 = 36.", sekil=g.svg(), sor=ALAN)

# 2
P = [(0, 0), (1.5, 2), (2.5, 2), (4, 0), (5, -1.5), (6, -1.5), (7, 0), (8, 1), (9, 1), (10, 0)]
f = pl(P)
g = Graf(-.6, 10.5, -2.2, 3, 25, 22)
boya(g, f, sifir, 0, 4); boya(g, f, sifir, 4, 7, PEMBE); boya(g, f, sifir, 7, 10)
yol_(g, P)
g.yazi(4, 0, '4', '#222', 12, 'start', dx=5, dy=-6); g.yazi(7, 0, '7', '#222', 12, 'end', dx=-4, dy=-6); g.isaret_x(10)
g.yazi(2, .7, '5', LACIVERT, 14); g.yazi(5.5, -.9, '3', KIRMIZI, 14); g.yazi(8.5, .28, '2', LACIVERT, 12)
assert all(yakin(abs(S(f, [x for x, _ in P if a <= x <= b])), v) for a, b, v in ((0, 4, 5), (4, 7, 3), (7, 10, 2)))
s2 = R(S(f, [x for x, _ in P]))
T.soru('f fonksiyonunun grafiği ile x ekseni arasında kalan bölgelerin alanları (birimkare) şekilde verilmiştir.',
       sik(2, 4, 6, 8, 10), s2, '5 − 3 + 2 = 4 (x ekseninin altındaki alan eksi sayılır).', sekil=g.svg(),
       sor=f"Buna göre {integral(0, 10, 'f(x) dx')} kaçtır?")

# 3
f = lambda x: x * x - 1
s3 = R(S(lambda x: abs(f(x)), [0, 1, 2]))
T.soru('y = x² − 1 eğrisi, x = 0 ve x = 2 doğruları ile x ekseni arasında kalan bölgelerin alanları toplamı kaç birimkaredir?',
       sik(Q(2, 3), 1, Q(4, 3), Q(5, 3), 2), s3,
       f"{integral(0, 1, '(1 − x²) dx')} + {integral(1, 2, '(x² − 1) dx')} = {kesir(2, 3)} + {kesir(4, 3)} = 2.")

# 4
g = Graf(-.8, 5.4, -.6, 3, 34, 32)
boya(g, lambda x: 2, sqrt, 0, 4, n=400); g.egri(sqrt, 0, 5, n=400)
g.parca((0, 2), (5.2, 2), TURUNCU); g.kilavuz(4, 2); g.isaret_x(4); g.isaret_y(2)
g.yazi(2.2, 2, 'y = 2', TURUNCU, 12, dy=-9)
g.yazi(4.2, sqrt(4.2), 'y = √x', MAVI, 12, 'start', dx=12, dy=24)
s4 = R(I(lambda y: y * y, 0, 2))
assert yakin(I(lambda x: 2 - sqrt(x), 0, 4, 100000), float(s4))
T.soru('Şekilde y = √x eğrisi, y = 2 doğrusu ve y ekseni arasında kalan bölge taralıdır.',
       sik(Q(8, 3), 4, Q(16, 3), 8, Q(32, 3)), s4,
       f"x = y² → {integral(0, 2, 'y² dy')} = {kesir(8, 3)}.", sekil=g.svg(), sor=ALAN)

# 5
s5 = R(I(lambda x: 2 * x + 3 - x * x, -1, 3))
T.soru('y = x² eğrisi ile y = 2x + 3 doğrusu arasında kalan bölgenin alanı kaç birimkaredir?',
       sik(Q(16, 3), 9, 10, Q(32, 3), Q(34, 3)), s5,
       f"x = −1 ve x = 3: {integral(-1, 3, '(2x + 3 − x²) dx')} = {kesir(32, 3)}.".replace('<span>-1</span>', '<span>−1</span>'))

# 6
v = lambda t: t * t - 4 * t + 3
s6 = R(S(lambda t: abs(v(t)), [0, 1, 3]))
T.soru('Doğrusal yolda hareket eden bir parçacığın t saniyedeki hızı v(t) = t² − 4t + 3 (m/s) fonksiyonu ile veriliyor. '
       'Parçacığın 0 ≤ t ≤ 3 aralığında aldığı toplam yol kaç metredir?',
       sik(0, Q(4, 3), 2, Q(8, 3), 4), s6,
       f"v = (t − 1)(t − 3). İki aralıkta yollar {kesir(4, 3)} ve {kesir(4, 3)}; toplam {kesir(8, 3)}.")

# 7
s7 = R(10 + I(lambda t: 2 * t - 6, 0, 5))
T.soru('Sayı doğrusu üzerinde hareket eden bir cismin hızı v(t) = 2t − 6 (m/s) olup cisim t = 0 anında 10 m konumundadır. '
       'Buna göre t = 5 anında cismin konumu kaç metredir?', sik(-5, 5, 13, 15, 23), s7,
       f"10 + {integral(0, 5, '(2t − 6) dt')} = 10 + (25 − 30) = 5.")

# 8
g = Graf(-.6, 2.6, -1.6, 1.8, 52, 34)
pts = [-1.4 + 2.8 * i / 160 for i in range(161)]
ys = [-1 + i / 80 for i in range(161)]
g.g.insert(0, '<path d="M' + 'L'.join(f'{g.X(y*y)} {g.Y(y)}' for y in ys) + f'Z" fill="{BOYA}"/>')
g.g.append('<path d="M' + 'L'.join(f'{g.X(y*y)} {g.Y(y)}' for y in pts) + f'" fill="none" stroke="{MAVI}" stroke-width="2.4"/>')
g.parca((1, -1.55), (1, 1.6), TURUNCU)
g.yazi(1, 0, '1', '#222', 12, 'start', dx=6, dy=16)
g.yazi(1, 1.6, 'x = 1', TURUNCU, 12, 'end', dx=-7, dy=2)
g.yazi(1.96, 1.4, 'x = y²', MAVI, 12, 'start', dx=4, dy=18)
s8 = R(I(lambda y: 1 - y * y, -1, 1))
T.soru('Şekilde x = y² eğrisi ile x = 1 doğrusu arasında kalan bölge taralıdır.', sik(Q(2, 3), 1, Q(4, 3), 2, Q(8, 3)), s8,
       f"{integral('−1', 1, '(1 − y²) dy')} = 2 − {kesir(2, 3)} = {kesir(4, 3)}.", sekil=g.svg(), sor=ALAN)

# 9
L = [(2, 0), (3, -1), (4, 0)]
f = lambda x: sqrt(max(0, 4 - x * x)) if x <= 2 else pl(L)(x)
g = Graf(-.6, 4.6, -1.5, 2.6, 33, 33)
boya(g, f, sifir, 0, 2, n=400); boya(g, f, sifir, 2, 4, PEMBE)
g.egri(f, 0, 2, n=400); yol_(g, L)
g.yazi(2, 0, '2', '#222', 12, 'end', dx=-4, dy=15); g.isaret_x(3, ust=True); g.isaret_x(4, ust=True); g.isaret_y(2); g.isaret_y(-1)
g.kilavuz(3, -1); g.cizgi_px(g.X(0), g.Y(-1), g.X(3), g.Y(-1), GRI, 1, True)
s9 = I(f, 0, 2, 200000) + I(f, 2, 4)
assert yakin(s9, pi - 1)
T.soru('Şekildeki f fonksiyonunun grafiği [0, 2] aralığında merkezi orijin olan bir çeyrek çember, [2, 4] aralığında ise iki doğru parçasıdır.',
       [(kesir('π', 2) + ' − 1', pi / 2 - 1), ('π − 2', pi - 2), ('π − 1', pi - 1), ('π', pi), ('π + 1', pi + 1)], pi - 1,
       'Çeyrek daire π, eksenin altındaki üçgen 1: integral π − 1.', sekil=g.svg(),
       sor=f"Buna göre {integral(0, 4, 'f(x) dx')} kaçtır?")

# 10
f = lambda x: pi * sin(pi * x / 2) if x <= 2 else -(7 * pi / 8) * sin(pi * (x - 2) / 4)
g = Graf(-.6, 6.6, -3.3, 3.6, 34, 17)
boya(g, f, sifir, 0, 2); boya(g, f, sifir, 2, 6, PEMBE); g.egri(f, 0, 6, n=300)
g.yazi(2, 0, '2', '#222', 12, 'start', dx=4, dy=-6)
g.yazi(6, 0, '6', '#222', 12, dy=-7)
g.yazi(1, 1.1, '4', LACIVERT, 14); g.yazi(4, -1.4, '7', KIRMIZI, 14)
g.yazi(1.5, 2.6, 'y = f(x)', MAVI, 12, 'start', dx=6)
a1, a2 = I(f, 0, 2), -I(f, 2, 6)
assert yakin(a1, 4) and yakin(a2, 7)
dogru = {n for n, ok in (('I', yakin(I(f, 0, 6), a1 + a2)), ('II', yakin(I(f, 0, 6), -3)),
                         ('III', yakin(-I(f, 2, 6), 7))) if ok}
T.soru('<p>Şekilde f fonksiyonunun grafiği ile x ekseni arasında kalan bölgelerin alanları (birimkare) verilmiştir.</p>', 
       [('Yalnız I', dogru == {'I'}), ('Yalnız II', dogru == {'II'}), ('I ve II', dogru == {'I', 'II'}),
        ('II ve III', dogru == {'II', 'III'}), ('I, II ve III', dogru == {'I', 'II', 'III'})], True,
       'Toplam alan 11, integral 4 − 7 = −3. Sınırlar yer değiştirince işaret değişir: −(−7) = 7.',
       sekil=g.svg() + onculler(f"Taralı bölgelerin alanları toplamı {integral(0, 6, 'f(x) dx')} integraline eşittir.",
                                f"{integral(0, 6, 'f(x) dx')} = −3",
                                f"{integral(6, 2, 'f(x) dx')} = 7"),
       sor='ifadelerinden hangileri doğrudur?')

# 11
s11 = R(I(lambda x: 8 - 2 * x * x, -2, 2))
T.soru('y = x² ve y = 8 − x² eğrileri arasında kalan bölgenin alanı kaç birimkaredir?',
       sik(Q(32, 3), 16, Q(56, 3), 20, Q(64, 3)), s11,
       f"x = ±2: {integral('−2', 2, '(8 − 2x²) dx')} = {kesir(64, 3)}.")

# 12
P = [(0, 4), (2, 8), (4, 8), (6, 0), (8, -4)]
v = pl(P)
yer, yol = S(v, [0, 2, 4, 6, 8]), S(lambda t: abs(v(t)), [0, 2, 4, 6, 8])
s12 = R(yol); assert yakin(yer, 32)
T.soru('Doğrusal yolda hareket eden bir aracın bazı anlardaki hızları tabloda verilmiştir. Hız, ardışık iki an arasında doğrusal olarak değişmektedir.',
       sik(24, 28, 32, 36, 40), s12, 'Grafik altındaki alanlar: 12 + 16 + 8 + 4 = 40 (negatif hız da yola eklenir).',
       sekil=tablo(['t (s)', '0', '2', '4', '6', '8'], ['v (m/s)', '4', '8', '8', '0', '−4']),
       sor='Buna göre aracın 0 ≤ t ≤ 8 aralığında aldığı toplam yol kaç metredir?')

# 13
f, t = (lambda x: x * x), (lambda x: 2 * x - 1)
assert yakin(turev(f, 1), 2) and t(1) == f(1)
g = Graf(-1, 2.2, -1.5, 3.4, 56, 38)
boya(g, f, t, 0, 1); g.egri(f, -.9, 1.8); g.egri(t, -.25, 2.1, TURUNCU); g.nokta(1, 1)
g.yazi(1, 1, '(1, 1)', LACIVERT, 12, 'start', dx=10, dy=8)
g.yazi(1.8, f(1.8), 'y = x²', MAVI, 12, 'end', dx=-9, dy=4)
s13 = R(I(lambda x: f(x) - t(x), 0, 1))
T.soru('Şekilde y = x² eğrisi, bu eğrinin (1, 1) noktasındaki teğeti ve y ekseni arasında kalan bölge taralıdır.',
       sik(Q(1, 3), Q(1, 2), Q(2, 3), 1, Q(4, 3)), s13,
       f"Teğet y = 2x − 1: {integral(0, 1, '(x − 1)² dx')} = {kesir(1, 3)}.", sekil=g.svg(), sor=ALAN)

# 14
P = [(0, 6), (3, 0), (5, -4), (7, -4)]
v = pl(P)
g = Graf(-.8, 7.6, -4.8, 7, 30, 10)
yol_(g, P)
g.isaret_x(3)
g.isaret_x(5, ust=True); g.isaret_x(7, ust=True); g.isaret_y(6); g.isaret_y(-4)
g.kilavuz(5, -4); g.kilavuz(7, -4); g.cizgi_px(g.X(0), g.Y(-4), g.X(5), g.Y(-4), GRI, 1, True)
g.nokta(0, 6); g.nokta(7, -4)
s14 = R(abs(S(v, [0, 3, 5, 7])))
T.soru('Sayı doğrusunda başlangıç noktasından harekete geçen bir robotun hız (m/s) – zaman (s) grafiği şekildeki gibidir.',
       sik(3, 5, 9, 13, 21), s14, 'Yer değiştirme 9 − 4 − 8 = −3; uzaklık 3 m.', sekil=adlar(g, 't', 'v'),
       sor='Buna göre t = 7 anında robot başlangıç noktasından kaç metre uzaktadır?')

# 15
f = lambda x: x ** 3 - 4 * x
s15 = R(S(lambda x: abs(f(x)), [-2, 0, 2]))
T.soru('y = x³ − 4x eğrisi ile x ekseni arasında kalan bölgelerin alanları toplamı kaç birimkaredir?',
       sik(0, 4, 8, 12, 16), s15, 'Kökler −2, 0, 2. İki bölgenin her biri 4 birimkare: toplam 8.')

# 16
g = Graf(-.8, 7.4, -1.4, 13.5, 30, 8)
g.parca((0, 0), (6.4, 12.8), MAVI); g.parca((0, 6), (6.8, 6), TURUNCU)
g.kilavuz(3, 6); g.isaret_x(3); g.isaret_y(6)
g.yazi(6.4, 12.8, 'A', MAVI, 13, 'start', dx=9, dy=6); g.yazi(6.8, 6, 'B', TURUNCU, 13, dy=-9)
s16 = R(max(I(lambda t: 6 - 2 * t, 0, T_ / 100) for T_ in range(1, 601)))
T.soru('Aynı noktadan aynı anda aynı yöne hareket eden A ve B araçlarının hız (m/s) – zaman (s) grafikleri şekildeki gibidir.',
       sik(6, 9, 12, 18, 27), s16, f"Ara en çok hızlar eşitken (t = 3): {integral(0, 3, '(6 − 2t) dt')} = 9.",
       sekil=adlar(g, 't', 'v'), sor='A, B’ye yetişene kadar iki araç arasındaki uzaklık en fazla kaç metre olur?')

# 17
f = lambda x: x ** 3
g = Graf(-.7, 3.1, -.9, 9.6, 56, 12.5)
boya(g, lambda x: 8, f, 0, 2); boya(g, f, sifir, 0, 2, PEMBE)
g.egri(f, 0, 2.08)
g.parca((0, 8), (2, 8), LACIVERT, 1.6); g.parca((2, 0), (2, 8), LACIVERT, 1.6); g.isaret_x(2); g.isaret_y(8)
g.yazi(.65, 4.6, 'A', LACIVERT, 15); g.yazi(1.65, 1.2, 'B', KIRMIZI, 15)
g.yazi(2, 5, 'y = x³', MAVI, 12, 'start', dx=8)
s17 = R(I(lambda x: 8 - f(x), 0, 2) / I(f, 0, 2))
T.soru('Şekilde y = x³ eğrisi, kenarları eksenler üzerinde ve x = 2, y = 8 doğruları üzerinde olan dikdörtgeni A ve B bölgelerine ayırmıştır.',
       sik(Q(1, 4), Q(1, 3), 2, 3, 4), s17, 'B = 4, A = 16 − 4 = 12; A / B = 3.', sekil=g.svg(),
       sor='Buna göre A bölgesinin alanının B bölgesinin alanına oranı kaçtır?')

# 18
s18 = R(I(lambda x: 4 - x * x - 3 * x, -4, 1))
T.soru('y = 4 − x² eğrisi ile y = 3x doğrusu arasında kalan bölgenin alanı kaç birimkaredir?',
       sik(Q(25, 6), Q(125, 6), Q(45, 2), 25, Q(125, 3)), s18,
       f"x = −4 ve x = 1: {integral('−4', 1, '(4 − x² − 3x) dx')} = {kesir(125, 6)}.")

# 19
d = lambda x: x - 2
g = Graf(-.6, 5.6, -1.6, 3, 34, 26)
boya(g, sqrt, lambda x: max(0, x - 2), 0, 4, n=500); g.egri(sqrt, 0, 5.2, n=500); g.egri(d, .6, 4.8, TURUNCU)
g.isaret_x(2); g.kilavuz(4, 2); g.isaret_x(4); g.nokta(4, 2)
g.yazi(1.2, sqrt(1.2), 'y = √x', MAVI, 12, dy=-10)
g.yazi(1, -1, 'y = x − 2', TURUNCU, 12, 'start', dx=10, dy=6)
s19 = R(I(lambda y: y + 2 - y * y, 0, 2))
assert yakin(I(sqrt, 0, 4, 100000) - I(d, 2, 4), float(s19))
T.soru('Şekilde y = √x eğrisi, y = x − 2 doğrusu ve x ekseni arasında kalan bölge taralıdır.',
       sik(2, Q(8, 3), Q(10, 3), 4, Q(16, 3)), s19,
       f"{integral(0, 4, '√x dx')} − (üçgen alanı 2) = {kesir(16, 3)} − 2 = {kesir(10, 3)}.", sekil=g.svg(), sor=ALAN)

# 20
f, h = (lambda x: x ** 3), (lambda x: x * x)
g = Graf(-.5, 2.9, -.8, 8.8, 62, 13.5)
boya(g, h, f, 0, 1); boya(g, f, h, 1, 2); g.egri(h, 0, 2.2, TURUNCU); g.egri(f, 0, 2.04)
g.kilavuz(2, 8); g.isaret_x(1); g.isaret_x(2)
g.yazi(2.04, f(2.04), 'y = x³', MAVI, 12, 'end', dx=-9, dy=6)
g.yazi(2.2, h(2.2), 'y = x²', TURUNCU, 12, 'start', dx=5, dy=5)
s20 = R(S(lambda x: abs(f(x) - h(x)), [0, 1, 2]))
T.soru('Şekilde y = x² ve y = x³ eğrileri ile x = 2 doğrusu arasında kalan bölgeler taralıdır.',
       sik(Q(1, 12), Q(1, 2), Q(4, 3), Q(17, 12), Q(3, 2)), s20,
       f"Üstteki eğri x = 1’de değişir: {kesir(1, 12)} + {kesir(17, 12)} = {kesir(3, 2)}.", sekil=g.svg(),
       sor='Buna göre taralı bölgelerin alanları toplamı kaç birimkaredir?')

# 21
s23 = R(max(30 + I(lambda t: 20 - 4 * t, 0, k / 10) for k in range(1, 101)))
T.soru('İçinde 30 araç bulunan bir otoparka saatte 20 araçlık sabit hızla araç girmekte, başlangıçtan t saat sonra ise araçlar 4t araç/saat hızla çıkmaktadır. '
       'Buna göre otoparktaki araç sayısı en fazla kaç olur?', sik(50, 60, 70, 80, 130), s23,
       f"20 = 4t → t = 5: 30 + {integral(0, 5, '(20 − 4t) dt')} = 80.")

# 22
P = [(0, 0), (2, 4), (4, 4), (6, 0), (8, -4)]
v = pl(P)
g = Graf(-.8, 8.6, -4.8, 5.2, 28, 11.5)
yol_(g, P)
for x in (2, 4):
    g.kilavuz(x, 4); g.isaret_x(x)
g.isaret_x(6); g.isaret_x(8, ust=True); g.kilavuz(8, -4)
g.cizgi_px(g.X(0), g.Y(4), g.X(2), g.Y(4), GRI, 1, True); g.cizgi_px(g.X(0), g.Y(-4), g.X(8), g.Y(-4), GRI, 1, True)
g.isaret_y(4); g.isaret_y(-4)
kon = [I(v, 0, k / 10) if k else 0 for k in range(81)]
dogru = {n for n, ok in (('I', max(range(81), key=lambda k: abs(kon[k])) == 60),
                         ('II', yakin(S(lambda t: abs(v(t)), [0, 2, 4, 6, 8]), 20, 1e-3)),
                         ('III', yakin(S(v, [0, 2, 4, 6, 8]), 0, 1e-3))) if ok}
T.soru('<p>Sayı doğrusunda hareket eden bir cismin hız (m/s) – zaman (s) grafiği şekildedir.</p>',
       [('Yalnız I', dogru == {'I'}), ('Yalnız II', dogru == {'II'}), ('I ve II', dogru == {'I', 'II'}),
        ('I ve III', dogru == {'I', 'III'}), ('I, II ve III', dogru == {'I', 'II', 'III'})], True,
       'Konum t = 6’ya kadar artar (16 m), sonra 4 m geri gelir: yol 20 m, t = 8’de konum 12 m.',
       sekil=adlar(g, 't', 'v') + onculler('t = 6 anında başlangıç noktasına en uzaktır.',
                                           '0 ≤ t ≤ 8 aralığında aldığı yol 20 m’dir.',
                                           't = 8 anında başlangıç noktasına dönmüştür.'),
       sor='Buna göre 0 ≤ t ≤ 8 için yukarıdaki ifadelerden hangileri doğrudur?')

# 23
r, c = (lambda x: 100 - 2 * x), (lambda x: 40)
s22 = R(I(lambda x: r(x) - c(x), 0, 30))
T.soru('Bir firmada x. ürünün marjinal geliri R′(x) = 100 − 2x, marjinal maliyeti C′(x) = 40 (bin TL) fonksiyonlarıyla veriliyor. '
       'Firma, marjinal gelir marjinal maliyete eşit olana kadar üretim yapıyor. Sabit maliyet yoktur.',
       sik(600, 900, 1200, 1800, 2400), s22, f"x = 30: {integral(0, 30, '(60 − 2x) dx')} = 900.",
       sor='Buna göre bu üretimden elde edilen toplam kâr kaç bin TL’dir?')

# 24
c_, d = (lambda x: sqrt(max(0, 4 - x * x))), (lambda x: 2 - x)
g = Graf(-.6, 3.8, -.6, 2.7, 44)
boya(g, c_, d, 0, 2, n=400); g.egri(c_, 0, 2, n=400); g.parca((0, 2), (2, 0), TURUNCU)
g.isaret_x(2); g.isaret_y(2)
g.yazi(sqrt(2), sqrt(2), 'y = √(4 − x²)', MAVI, 12, 'start', dx=6, dy=-5)
g.yazi(.12, .24, 'y = 2 − x', TURUNCU, 12, 'start')
s24 = I(lambda x: c_(x) - d(x), 0, 2, 200000)
assert yakin(s24, pi - 2)
T.soru('Şekilde y = √(4 − x²) çeyrek çemberi ile y = 2 − x doğrusu arasında kalan bölge taralıdır.',
       [('π − 2', pi - 2), ('π − 1', pi - 1), ('π', pi), ('2π − 2', 2 * pi - 2), ('π + 2', pi + 2)], pi - 2,
       'Çeyrek daire π, üçgen 2: alan π − 2.', sekil=g.svg(), sor=ALAN)

# 25
k_ = lambda y: 3 * y - y * y
g = Graf(-.7, 3.2, -.6, 3.6, 46, 31)
ys = [3 * i / 100 for i in range(101)]
g.g.insert(0, '<path d="M' + 'L'.join(f'{g.X(k_(y))} {g.Y(y)}' for y in ys) + f'Z" fill="{BOYA}"/>')
g.g.append('<path d="M' + 'L'.join(f'{g.X(k_(y))} {g.Y(y)}' for y in [-.15 + 3.3 * i / 120 for i in range(121)])
           + f'" fill="none" stroke="{MAVI}" stroke-width="2.4"/>')
g.yazi(0, 3, '3', '#222', 12, 'end', dx=-7, dy=14)
g.yazi(2.25, 2.4, 'x = 3y − y²', MAVI, 12, dy=-4)
s25 = R(I(k_, 0, 3))
T.soru('Şekilde x = 3y − y² eğrisi ile y ekseni arasında kalan bölge taralıdır.', sik(Q(9, 2), 9, Q(27, 2), 18, 27), s25,
       f"{integral(0, 3, '(3y − y²) dy')} = {kesir(27, 2)} − 9 = {kesir(9, 2)}.", sekil=g.svg(), sor=ALAN)

# 26
gg = lambda x: 1.5 + .2 * x
hh = lambda x: 5 * pi / 6 * sin(pi * x / 3) if x <= 3 else -pi / 2 * sin(pi * (x - 3) / 2)
ff = lambda x: gg(x) + hh(x)
g = Graf(-.6, 6, -.6, 5, 40, 22)
boya(g, ff, gg, 0, 3); boya(g, gg, ff, 3, 5, PEMBE)
g.egri(gg, 0, 5, TURUNCU); g.egri(ff, 0, 5, n=300)
g.kilavuz(3, gg(3)); g.kilavuz(5, gg(5)); g.isaret_x(3); g.isaret_x(5); g.nokta(3, gg(3)); g.nokta(5, gg(5))
g.yazi(1.4, 2.9, '5', LACIVERT, 14); g.yazi(4, 1.5, '2', KIRMIZI, 13)
g.yazi(2.3, ff(2.3), 'y = f(x)', MAVI, 12, 'start', dx=5, dy=-4)
g.yazi(5, gg(5), 'y = g(x)', TURUNCU, 12, dy=-12)
a1, a2 = I(lambda x: ff(x) - gg(x), 0, 3), I(lambda x: gg(x) - ff(x), 3, 5)
assert yakin(a1, 5) and yakin(a2, 2) and yakin(I(gg, 0, 5), 10)
s26 = R(S(ff, [0, 3, 5]))
T.soru('Şekilde f ve g grafikleri arasında kalan bölgelerin alanları (birimkare) verilmiştir ve '
       f"{integral(0, 5, 'g(x) dx')} = 10’dur.", sik(3, 7, 10, 13, 17), s26, '10 + 5 − 2 = 13.', sekil=g.svg(),
       sor=f"Buna göre {integral(0, 5, 'f(x) dx')} kaçtır?")

# 27
P = [(0, 0), (1.5, 4), (3, 0), (4, -2), (5, 0)]
fp = pl(P)
g = Graf(-.6, 5.8, -2.6, 4.8, 40, 17)
boya(g, fp, sifir, 0, 3); boya(g, fp, sifir, 3, 5, PEMBE); yol_(g, P)
g.yazi(3, 0, '3', '#222', 12, 'end', dx=-4, dy=15); g.isaret_x(5, ust=True)
g.yazi(1.5, 1.2, '6', LACIVERT, 14); g.yazi(4, -.95, '2', KIRMIZI, 13)
g.yazi(2.1, 3.2, 'y = f′(x)', MAVI, 12, 'start', dx=4)
assert yakin(S(fp, [0, 1.5, 3]), 6) and yakin(S(fp, [3, 4, 5]), -2)
s27 = R(max(1 + S(fp, [0] + [x for x in (1.5, 3, 4) if x < k / 20] + [k / 20]) for k in range(1, 101)))
T.soru('f′ fonksiyonunun grafiği ile x ekseni arasında kalan bölgelerin alanları (birimkare) şekilde verilmiştir ve f(0) = 1’dir.',
       sik(2, 4, 5, 6, 7), s27, 'f, x = 3’e kadar artar, sonra azalır: f(3) = 1 + 6 = 7.', sekil=g.svg(),
       sor='Buna göre f fonksiyonunun [0, 5] aralığındaki en büyük değeri kaçtır?')

# 28
adaylar = [k for k in range(1, 30) if yakin(I(lambda x: k - x * x, -sqrt(k), sqrt(k)), 36, 1e-4)]
assert len(adaylar) == 1
g = Graf(-4, 4.4, -2, 11, 26, 10)
f = lambda x: 9 - x * x
boya(g, f, sifir, -3, 3); g.egri(f, -3.25, 3.25)
g.yazi(0, 9, 'k', '#222', 12, 'end', dx=-8, dy=-4)
g.yazi(2.2, f(2.2), 'y = k − x²', MAVI, 12, 'start', dx=8)
T.soru('k pozitif bir gerçek sayıdır. Şekildeki y = k − x² eğrisi ile x ekseni arasında kalan taralı bölgenin alanı 36 birimkaredir.',
       sik(6, 9, 12, 18, 27), Q(adaylar[0]), f"Alan = {kesir('4k' + kok('k'), 3)} = 36 → k{kok('k')} = 27 → k = 9.",
       sekil=g.svg(), sor='Buna göre k kaçtır?')

# 29
f, d = (lambda x: 6 * x - x * x), (lambda x: 2 * x)
toplam = R(I(f, 0, 6))
B_ = toplam - R(I(lambda x: f(x) - d(x), 0, 4))
assert toplam == 36 and B_ == Q(76, 3)
adaylar = [m for m in (Q(k, 6) for k in range(1, 36)) if yakin(I(lambda x: f(x) - m * x, 0, 6 - float(m)), float(toplam - B_), 1e-4)]
assert adaylar == [2]
g = Graf(-.8, 7.8, -1, 10.4, 30, 12)
boya(g, f, d, 0, 4); boya(g, lambda x: min(d(x), f(x)), sifir, 0, 6, PEMBE, n=300)
g.egri(f, -.15, 6.15); g.egri(d, 0, 4.8, TURUNCU); g.yazi(6, 0, '6', '#222', 12, 'start', dx=5, dy=-6)
g.yazi(1.9, 5.6, 'A', LACIVERT, 14); g.yazi(3.7, 2.6, 'B', KIRMIZI, 14)
g.yazi(4.8, d(4.8), 'y = mx', TURUNCU, 12, 'start', dx=5)
g.yazi(5.25, f(5.25), 'y = 6x − x²', MAVI, 12, 'start', dx=8)
T.soru('Şekilde y = 6x − x² eğrisi ile x ekseni arasında kalan bölge, y = mx doğrusuyla A ve B bölgelerine ayrılmıştır. '
       f"B bölgesinin alanı {kesir(76, 3)} birimkaredir.",
       sik(2, Q(5, 2), 3, Q(7, 2), 4), adaylar[0],
       f"Tüm alan 36, A = 36 − {kesir(76, 3)} = {kesir(32, 3)} = {kesir('(6 − m)³', 6)} → 6 − m = 4 → m = 2.",
       sekil=g.svg(), sor='Buna göre m kaçtır?')

# 30
xs, F = [0, 2, 5, 7], [0, 6, -3, 1]
s30 = sum(abs(b - a) for a, b in zip(F, F[1:]))
T.soru(f"f sürekli bir fonksiyon ve F(x) = {integral(0, 'x', 'f(t) dt')} olmak üzere F’nin bazı değerleri tabloda verilmiştir. "
       'f fonksiyonu (0, 2), (2, 5) ve (5, 7) aralıklarının her birinde işaret değiştirmemektedir.',
       sik(1, 10, 13, 15, 19), Q(s30), 'Aralık integralleri 6, −9, 4. Alan = 6 + 9 + 4 = 19.',
       sekil=tablo(['x', '0', '2', '5', '7'], ['F(x)', '0', '6', '−3', '1']),
       sor='Buna göre y = f(x) eğrisi ile x ekseni arasında [0, 7] aralığında kalan bölgelerin alanları toplamı kaç birimkaredir?')

T.yaz(D)
