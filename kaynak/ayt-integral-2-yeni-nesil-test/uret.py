"""AYT Matematik İntegral 2 testi (30 soru). Kullanım: python3 uret.py  ->  test.html"""
import os, sys, math
from fractions import Fraction
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.dont_write_bytecode = True
from ayt_test import *


def simpson(f, a, b, n=2000):
    h = (b - a) / n
    return (f(a) + f(b) + sum((4 if i % 2 else 2) * f(a + i * h) for i in range(1, n))) * h / 3


def S(f, *p):
    """Kırılma noktalarından bölerek integral; sonuç paydası küçük kesre yuvarlanır."""
    e = 1e-12
    v = sum(simpson(f, a + e, b - e) for a, b in zip(p, p[1:]))
    q = Fraction(v).limit_denominator(100)
    assert abs(float(q) - v) < 1e-7, v
    return float(q)


def pl(P):
    def f(x):
        for (a, ya), (b, yb) in zip(P, P[1:]):
            if a <= x <= b:
                return ya + (yb - ya) * (x - a) / (b - a)
        raise ValueError(x)
    return f


def boya(g, f, a, b, renk=DOLGU, n=80):
    p = [(a + (b - a) * i / n, f(a + (b - a) * i / n)) for i in range(n + 1)]
    d = f'M{g.X(a)} {g.Y(0)}L' + 'L'.join(f'{g.X(x)} {g.Y(y)}' for x, y in p) + f'L{g.X(b)} {g.Y(0)}Z'
    g.g.insert(0, f'<path d="{d}" fill="{renk}"/>')


def svg(g, x='x', y='y'):
    return g.svg().replace('>x</text>', f'>{x}</text>').replace('>y</text>', f'>{y}</text>')


def sayi(v):
    """Değerden şık yazısı."""
    q = Fraction(v).limit_denominator(100)
    s = str(abs(q.numerator)) if q.denominator == 1 else kesir(abs(q.numerator), q.denominator)
    return ('−' if q < 0 else '') + s


def sec(*v):
    return [(sayi(x), float(x)) for x in v]


F = Fraction
I = integral
T = Test('ayt-integral-2-yeni-nesil-test', 'İntegral 2',
         ['Riemann toplamı', 'Temel teorem', 'Özellikler', 'İşaretli alan', 'Mutlak değer',
          'Simetri', 'İntegralin türevi'], sure=50)

# 1 — Riemann, sağ uç
f = lambda x: x * x
g = Graf(-.5, 4.6, -1.8, 17, 40, 7)
for i in range(4):
    g.g.append(f'<rect x="{g.X(i)}" y="{g.Y(f(i+1))}" width="{g.X(i+1)-g.X(i)}" height="{g.Y(0)-g.Y(f(i+1))}" '
               f'fill="{DOLGU}" stroke="{MAVI}" stroke-width="1.1"/>')
g.egri(f, 0, 4, TURUNCU)
for x in (1, 2, 3, 4):
    g.isaret_x(x)
T.soru(f'y = x² eğrisi ile x ekseni arasında kalan [0, 4] aralığındaki alan, eşit genişlikte 4 dikdörtgenle tahmin ediliyor. '
       'Her dikdörtgenin yüksekliği, tabanının <b>sağ uç</b> noktasındaki fonksiyon değeridir.',
       sec(14, 20, F(64, 3), 30, 36), dogru=float(sum(f(i) for i in range(1, 5))),
       cozum='Taban 1: f(1) + f(2) + f(3) + f(4) = 1 + 4 + 9 + 16 = 30.', sekil=svg(g),
       sor='Buna göre tahmini alan kaç birimkaredir?')

# 2 — alt/üst toplam sıralaması
f = lambda x: 6 / x
g = Graf(-.6, 5.8, -1.2, 6.8, 36, 15)
boya(g, f, 1, 5); g.egri(f, .95, 5.4)
for x, ad in ((1, 'a'), (5, 'b')):
    g.kilavuz(x, f(x)); g.isaret_x(x, ad)
g.yazi(2.1, 4.1, 'y = f(x)', MAVI, 13, 'start')
n = 4
sol = sum(f(1 + i) for i in range(n)); sag = sum(f(2 + i) for i in range(n)); alan = simpson(f, 1, 5)
assert sag < alan < sol
deg = {'L': sol, 'R': sag, 'A': alan}
def sira(s):
    return deg[s[0]] < deg[s[1]] < deg[s[2]]
def ad(s):
    return ' &lt; '.join({'L': 'L', 'R': 'R', 'A': 'A'}[c] for c in s)
T.soru('Grafikte [a, b] aralığında pozitif ve azalan bir f fonksiyonu verilmiştir. Bu aralık n eşit parçaya bölünüyor; '
       'sol uç noktalarıyla bulunan Riemann toplamı L, sağ uç noktalarıyla bulunan R, taralı alan ise A’dır.',
       [(ad(s), sira(s)) for s in ('LAR', 'LRA', 'ALR', 'RAL', 'ARL')], dogru=True,
       cozum='Azalan fonksiyonda sol uç dikdörtgenleri eğrinin üstüne taşar, sağ uçtakiler altında kalır: R &lt; A &lt; L.',
       sekil=svg(g), sor='Buna göre aşağıdaki sıralamalardan hangisi doğrudur?')

# 3 — tablo, temel teorem
Fv = {1: 4, 3: -1, 5: 6}
v = (Fv[5] - Fv[1]) + (Fv[3] - Fv[1])
T.soru('f sürekli bir fonksiyon ve F′(x) = f(x)’tir. F fonksiyonunun bazı değerleri tabloda verilmiştir.',
       sec(-3, -2, 2, 3, 7), dogru=float(v), cozum='[F(5) − F(1)] + [F(3) − F(1)] = 2 + (−5) = −3.',
       sekil=tablo(['x', '1', '3', '5'], ['F(x)', '4', '−1', '6']),
       sor=f'Buna göre {I(1, 5, "f(x) dx")} + {I(1, 3, "f(x) dx")} toplamı kaçtır?')

# 4 — sınır bulma
a = [k for k in range(1, 30) if S(lambda x: 2 * x + 1, 0, k) == 12]
assert a == [3]
T.soru(f'a &gt; 0 olmak üzere {I(0, "a", "(2x + 1) dx")} = 12 olduğuna göre a kaçtır?',
       sec(3, 4, 6, 11, 12), dogru=float(a[0]), cozum='a² + a = 12 → (a + 4)(a − 3) = 0 → a = 3.')

# 5 — özellikler
f = pl([(1, 2.5), (3, 2.5), (3, -2 / 3), (6, -2 / 3)])
i1, i2 = 5, -2
v = 2 * (i1 + i2) + S(lambda x: 1, 1, 6)
T.soru(f'f sürekli bir fonksiyon, {I(1, 3, "f(x) dx")} = 5 ve {I(3, 6, "f(x) dx")} = −2 olduğuna göre {I(1, 6, "(2f(x) + 1) dx")} kaçtır?',
       sec(8, 11, 13, 14, 19), dogru=float(v), cozum='∫₁⁶ f = 5 + (−2) = 3 → 2 · 3 + (6 − 1) = 11.')

# 6 — özellik öncülleri
p, q = lambda x: x + 1, lambda x: x * x
o1 = math.isclose(simpson(p, 1, 3), -simpson(p, 3, 1))
o2 = math.isclose(simpson(lambda x: p(x) * q(x), 1, 3), simpson(p, 1, 3) * simpson(q, 1, 3))
o3 = simpson(p, 2, 2) == 0
dk = {i for i, t in zip((1, 2, 3), (o1, o2, o3)) if t}
T.soru('f ve g gerçek sayılarda sürekli fonksiyonlar, a ve b gerçek sayılardır.' +
       onculler(f'{I("a", "b", "f(x) dx")} = −{I("b", "a", "f(x) dx")}',
                f'{I("a", "b", "f(x) · g(x) dx")} = {I("a", "b", "f(x) dx")} · {I("a", "b", "g(x) dx")}',
                f'{I("a", "a", "f(x) dx")} = 0'),
       [(y, dk == k) for y, k in (('Yalnız I', {1}), ('Yalnız III', {3}), ('I ve II', {1, 2}),
                                   ('I ve III', {1, 3}), ('II ve III', {2, 3}))], dogru=True,
       cozum='Sınırlar yer değişince işaret değişir, sınırlar eşitse sonuç 0’dır; çarpımın integrali integrallerin çarpımı değildir.',
       sor='eşitliklerinden hangileri her zaman doğrudur?')

# 7 — hız–zaman
P = [(0, 0), (2, 4), (4, 4), (6, 0)]
f = pl(P)
g = Graf(-.6, 6.8, -1, 5.2, 34, 21)
boya(g, f, 0, 6)
for u, w in zip(P, P[1:]):
    g.parca(u, w)
for x in (2, 4):
    g.kilavuz(x, 4)
g.cizgi_px(g.X(0), g.Y(4), g.X(2), g.Y(4), GRI, 1, True)
for x in (2, 4, 6):
    g.isaret_x(x)
g.isaret_y(4)
T.soru('Bir asansörün hız–zaman grafiği aşağıda verilmiştir (v: m/s, t: s).',
       sec(12, 14, 16, 20, 24), dogru=S(f, 0, 2, 4, 6), cozum='Yamuk alanı: (6 + 2) · 4 / 2 = 16.', sekil=svg(g, 't', 'v'),
       sor='Buna göre asansör 6 saniyede kaç metre yol alır?')

# 8 — |x − 1|
f = lambda x: abs(x - 1)
g = Graf(-1.4, 5, -1, 4.2, 38, 24)
g.egri(f, -.8, 1); g.egri(f, 1, 4.6)
g.isaret_x(1); g.isaret_x(4); g.kilavuz(4, 3)
g.yazi(2.8, 2.9, 'y = |x − 1|', MAVI, 13, 'end')
T.soru('Aşağıda y = |x − 1| fonksiyonunun grafiği verilmiştir.',
       sec(2, 3, 4, F(9, 2), 5), dogru=S(f, 0, 1, 4), cozum='İki üçgen: 1/2 + 9/2 = 5.', sekil=svg(g),
       sor=f'Buna göre {I(0, 4, "|x − 1| dx")} kaçtır?')

# 9 — yarım daire
f = lambda x: math.sqrt(max(0, 4 - x * x))
g = Graf(-2.8, 2.9, -.8, 2.6, 36)
boya(g, f, -2, 2, n=200); g.egri(f, -2, 2, n=240)
g.isaret_x(-2); g.isaret_x(2)
kat = simpson(lambda t: 4 * math.cos(t) ** 2, -math.pi / 2, math.pi / 2) / math.pi
kat = round(kat, 9)
T.soru(f'y = {kok("4 − x²")} eğrisi ile x ekseni arasında kalan bölge aşağıda verilmiştir.',
       [('π', math.pi), ('2π', 2 * math.pi), ('2π + 4', 2 * math.pi + 4), ('4π', 4 * math.pi), ('8π', 8 * math.pi)],
       dogru=kat * math.pi, cozum='Bölge yarıçapı 2 olan yarım dairedir: π · 2² / 2 = 2π.', sekil=svg(g),
       sor=f'Buna göre {I('−2', 2, kok("4 − x²") + " dx")} kaçtır?')

# 10 — tek/çift
f = lambda x: x ** 3 + 6 * x * x - x
T.soru(f'{I('−2', 2, "(x³ + 6x² − x) dx")} integralinin değeri kaçtır?',
       sec(0, 8, 16, 24, 32), dogru=S(f, -2, 2), cozum='x³ ve x tek fonksiyon (integralleri 0); 2 · ∫₀² 6x² dx = 32.')

# 11 — çift fonksiyon grafiği
f = lambda x: 2 - x * x / 6          # [0,3] alanı
k = 7 / S(f, 0, 3)
h = lambda x: k * f(x)
assert math.isclose(simpson(h, 0, 3), 7)
g = Graf(-3.8, 3.8, -.9, 3.8, 33, 27)
boya(g, h, 0, 3); g.egri(h, -3.3, 3.3)
for x in (-3, 3):
    g.kilavuz(x, h(x)); g.isaret_x(x)
g.yazi(1.3, .8, '7', LACIVERT, 14); g.yazi(-1.6, 3.2, 'y = f(x)', MAVI, 13, 'end')
T.soru('f çift fonksiyonunun grafiğinde, taralı bölgenin alanı 7 birimkaredir.',
       sec(0, 7, 14, 16, 23), dogru=S(lambda x: h(x) + x, -3, 3), cozum='f çift: 2 · 7 = 14; x tek: 0. Toplam 14.',
       sekil=svg(g), sor=f'Buna göre {I('−3', 3, "(f(x) + x) dx")} kaçtır?')

# 12 — net alan ve toplam alan
h = lambda x: 21 / 32 * x * (4 - x) if x <= 4 else -8 / 9 * (x - 4) * (7 - x)
net, top = S(h, 0, 4, 7), S(lambda x: abs(h(x)), 0, 4, 7)
assert (net, top) == (3, 11)
g = Graf(-.6, 7.8, -2.6, 3.4, 33, 23)
boya(g, h, 0, 4); boya(g, h, 4, 7, '#fbd5d5'); g.egri(h, 0, 7, n=280)
g.isaret_x(4, '', ust=True); g.yazi(4, 0, 'c', '#222', 12, dx=8, dy=-7); g.isaret_x(7, 'd', ust=True)
g.yazi(2, .9, 'A', LACIVERT, 14); g.yazi(5.5, -1.05, 'B', KIRMIZI, 14)
g.yazi(3, 2.6, 'y = f(x)', MAVI, 13, 'start')
T.soru(f'Grafikteki A ve B bölgeleri için {I(0, "d", "f(x) dx")} = 3 ve {I(0, "d", "|f(x)| dx")} = 11 olarak veriliyor.',
       sec(4, 7, 8, 11, 14), dogru=S(h, 0, 4), cozum='A − B = 3 ve A + B = 11 → A = 7.', sekil=svg(g),
       sor=f'Buna göre {I(0, "c", "f(x) dx")} kaçtır?')

# 13 — su seviyesi
P = [(0, 0), (3, 4), (6, 0), (7, -2), (8, 0)]
f = pl(P)
g = Graf(-.6, 8.8, -3, 5, 28, 21)
boya(g, f, 0, 6); boya(g, f, 6, 8, '#fbd5d5')
for u, w in zip(P, P[1:]):
    g.parca(u, w)
g.kilavuz(3, 4); g.cizgi_px(g.X(0), g.Y(4), g.X(3), g.Y(4), GRI, 1, True)
g.cizgi_px(g.X(0), g.Y(-2), g.X(7), g.Y(-2), GRI, 1, True); g.kilavuz(7, -2)
g.isaret_x(3); g.isaret_x(6, ust=True); g.isaret_x(7, ust=True); g.isaret_x(8, ust=True); g.isaret_y(4); g.isaret_y(-2)
T.soru('Bir göletteki su seviyesinin değişim hızı f(t) (cm/saat) aşağıdaki grafikte verilmiştir.',
       sec(6, 8, 10, 12, 14), dogru=S(f, 0, 3, 6, 7, 8), cozum='Üstteki alan 12, alttaki alan 2: net değişim 12 − 2 = 10.',
       sekil=svg(g, 't', 'f'), sor='Buna göre 8 saatin sonunda su seviyesindeki net değişim kaç cm’dir?')

# 14 — parçalı
f = lambda x: x * x if x <= 1 else 2 * x - 1
T.soru(f'f(x) = {parcali(("x²", "x ≤ 1"), ("2x − 1", "x &gt; 1"))} olduğuna göre {I(0, 3, "f(x) dx")} kaçtır?',
       sec(F(19, 3), F(20, 3), 7, F(22, 3), 9), dogru=S(f, 0, 1, 3), cozum='∫₀¹ x² dx + ∫₁³ (2x − 1) dx = 1/3 + 6 = 19/3.')

# 15 — kesirli ifade
f = lambda x: (x - 2) / math.sqrt(x)
T.soru(f'{I(1, 4, kesir("x − 2", kok("x")) + " dx")} integralinin değeri kaçtır?',
       sec(F(-4, 3), F(-2, 3), 0, F(1, 3), F(2, 3)), dogru=S(f, 1, 4),
       cozum='İfade √x − 2/√x; [(2/3)x√x − 4√x]₁⁴ = (−8/3) − (−10/3) = 2/3.')

# 16 — değişken değiştirme
f = lambda x: x / math.sqrt(x * x + 9)
T.soru(f'{I(0, 4, kesir("x", kok("x² + 9")) + " dx")} integralinin değeri kaçtır?',
       sec(1, 2, 3, 4, 5), dogru=S(f, 0, 4), cozum='u = x² + 9 → ∫ du / (2√u) = √u; √25 − √9 = 2.')

# 17 — tablo, f′
h = lambda x: x * x - 2 * x + 3          # f(1)=2, f(4)=11
assert (h(1), h(4)) == (2, 11)
T.soru('Türevi sürekli olan bir f fonksiyonunun bazı değerleri tabloda verilmiştir.',
       sec(9, 12, 15, 18, 24), dogru=S(lambda x: turev(h, x) + 2 * x, 1, 4),
       cozum='[f(x) + x²]₁⁴ = (11 − 2) + (16 − 1) = 24.', sekil=tablo(['x', '1', '4'], ['f(x)', '2', '11']),
       sor=f'Buna göre {I(1, 4, "(f′(x) + 2x) dx")} kaçtır?')

# 18 — f′ grafiği
P = [(0, 2), (2, 2), (4, -2)]
f = pl(P)
g = Graf(-.8, 5.2, -3, 3.4, 40, 23)
for u, w in zip(P, P[1:]):
    g.parca(u, w)
g.nokta(0, 2); g.nokta(4, -2)
g.kilavuz(2, 2); g.kilavuz(4, -2); g.cizgi_px(g.X(0), g.Y(-2), g.X(4), g.Y(-2), GRI, 1, True)
g.isaret_x(2); g.isaret_x(4, ust=True); g.isaret_y(2); g.isaret_y(-2)
T.soru('f fonksiyonunun türevi olan f′ fonksiyonunun [0, 4] aralığındaki grafiği aşağıda verilmiştir.',
       sec(3, 5, 7, 9, 11), dogru=3 + S(f, 0, 2, 3, 4), cozum='f(4) = f(0) + ∫₀⁴ f′ = 3 + (4 + 1 − 1) = 7.',
       sekil=svg(g, 'x', 'f′'), sor='f(0) = 3 olduğuna göre f(4) kaçtır?')

# 19 — ortalama değer
T.soru('Doğrusal yolda hareket eden bir aracın t. saniyedeki hızı v(t) = 3t² (m/s) ile veriliyor. '
       'Buna göre aracın [0, 3] zaman aralığındaki ortalama hızı kaç m/s’dir?',
       sec(6, 9, 18, 27, 81), dogru=S(lambda t: 3 * t * t, 0, 3) / 3, cozum='Ortalama = (1/3) ∫₀³ 3t² dt = 27/3 = 9.')

# 20 — alınan yol
vt = lambda t: t * t - 2 * t
T.soru('Doğrusal yolda hareket eden bir parçacığın hızı v(t) = t² − 2t (m/s) ile veriliyor. '
       'Buna göre parçacık [0, 3] zaman aralığında toplam kaç metre <b>yol alır</b>?',
       sec(0, F(4, 3), F(8, 3), 3, 4), dogru=S(lambda t: abs(vt(t)), 0, 2, 3),
       cozum='t = 2’de yön değişir: |∫₀² v| + ∫₂³ v = 4/3 + 4/3 = 8/3.')

# 21 — giren/çıkan su
gir, cik = lambda t: 4 * t, lambda t: 5
g = Graf(-.6, 5.9, -3, 23, 36, 5.6)
g.egri(gir, 0, 5); g.egri(cik, 0, 5, TURUNCU)
g.kilavuz(5, 20); g.cizgi_px(g.X(0), g.Y(20), g.X(5), g.Y(20), GRI, 1, True)
g.isaret_x(5); g.isaret_y(5); g.isaret_y(20)
g.yazi(2.7, 16, 'giren', MAVI, 12, 'end'); g.yazi(3.3, 7.2, 'çıkan', TURUNCU, 12)
T.soru('Bir depoya su giriş hızı ve depodan su çıkış hızı (L/dk) aşağıdaki doğrusal grafiklerle verilmiştir. '
       'Depoda başlangıçta yeterli miktarda su vardır.',
       sec(25, 30, 50, 75, 100), dogru=S(lambda t: gir(t) - cik(t), 0, 5),
       cozum='∫₀⁵ (4t − 5) dt = 50 − 25 = 25.', sekil=svg(g, 't', 'v'),
       sor='Buna göre ilk 5 dakikada depodaki su miktarı kaç litre artar?')

# 22 — F = ∫ f, grafik yorumu
h = lambda t: .28 * (t - 2) * (t - 5) if t >= 0 else 0
g = Graf(-.6, 6.9, -1.5, 3.4, 36, 27)
g.egri(h, 0, 6.3)
g.isaret_x(2); g.isaret_x(5); g.isaret_x(6, ust=False)
g.yazi(.9, 2.5, 'y = f(x)', MAVI, 13, 'start')
Fx = lambda x: simpson(h, 0, x, 400)
o1 = all(Fx(2 + .1 * (i + 1)) < Fx(2 + .1 * i) for i in range(30))
o2 = Fx(2) > Fx(1.9) and Fx(2) > Fx(2.1)
o3 = Fx(5) > Fx(4.9) and Fx(5) > Fx(5.1)
dk = {i for i, t in zip((1, 2, 3), (o1, o2, o3)) if t}
T.soru(f'Aşağıda f fonksiyonunun grafiği verilmiştir. F(x) = {I(0, "x", "f(t) dt")} olarak tanımlanıyor (x ≥ 0).',
       [(y, dk == k) for y, k in (('I ve II', {1, 2}), ('I ve III', {1, 3}), ('II ve III', {2, 3}),
                                   ('I, II ve III', {1, 2, 3}), ('Yalnız III', {3}))], dogru=True,
       cozum='F′ = f: (2, 5)’te f &lt; 0, F azalan; x = 2’de + → − (yerel maks.), x = 5’te − → + (yerel min.).',
       sekil=svg(g),
       sor=onculler('F, (2, 5) aralığında azalandır.', 'F’nin x = 2’de yerel maksimumu vardır.',
                    'F’nin x = 5’te yerel maksimumu vardır.') + 'ifadelerinden hangileri doğrudur?')

# 23 — üst sınır x²
Fx = lambda x: simpson(lambda t: t + 1, 0, x * x)
T.soru(f'F(x) = {I(0, "x²", "(t + 1) dt")} olduğuna göre F′(2) kaçtır?',
       sec(5, 10, 16, 20, 40), dogru=float(round(turev(Fx, 2, 1e-4), 4)), cozum='F′(x) = (x² + 1) · 2x → 5 · 4 = 20.')

# 24 — yerel minimum
h = lambda t: t * t - 2 * t - 8
kokler = [x for x in range(-10, 11) if h(x) == 0 and h(x - .1) < 0 < h(x + .1)]
assert kokler == [4]
T.soru(f'f(x) = {I(0, "x", "(t² − 2t − 8) dt")} fonksiyonunun yerel minimum noktasının apsisi kaçtır?',
       sec(-4, -2, 0, 2, 4), dogru=float(kokler[0]), cozum='f′(x) = (x − 4)(x + 2); x = 4’te işaret − → +.')

# 25 — |x² − 4|
f = lambda x: abs(x * x - 4)
g = Graf(-.8, 4, -1.1, 6.2, 44, 19)
boya(g, f, 0, 3, n=150); g.egri(f, 0, 2); g.egri(f, 2, 3.15)
g.kilavuz(3, 5); g.isaret_x(2); g.isaret_x(3); g.isaret_y(4)
g.yazi(1.7, 4.4, 'y = |x² − 4|', MAVI, 13)
T.soru(f'Aşağıda y = |x² − 4| fonksiyonunun grafiği verilmiştir.',
       sec(F(7, 3), 3, F(16, 3), F(23, 3), 9), dogru=S(f, 0, 2, 3), cozum='∫₀² (4 − x²) + ∫₂³ (x² − 4) = 16/3 + 7/3 = 23/3.',
       sekil=svg(g), sor=f'Buna göre {I(0, 3, "|x² − 4| dx")} kaçtır?')

# 26 — yatay genişletme
h = lambda x: 9 * x * x                   # ∫₀¹ = 3
assert S(h, 0, 1) == 3
T.soru(f'f sürekli bir fonksiyon ve {I(0, 1, "f(x) dx")} = 3 olduğuna göre {I(0, 2, "f(" + kesir("x", 2) + ") dx")} kaçtır?',
       sec(F(3, 2), 2, 3, F(9, 2), 6), dogru=S(lambda x: h(x / 2), 0, 2), cozum='u = x/2, dx = 2 du → 2 ∫₀¹ f(u) du = 6.')

# 27 — integral sabit
k = -1
h = lambda x: 3 * x * x + 2 * k
assert S(h, 0, 1) == k
T.soru(f'f sürekli bir fonksiyon ve her x için f(x) = 3x² + 2 · {I(0, 1, "f(t) dt")} olduğuna göre f(1) kaçtır?',
       sec(-1, 1, 2, 3, 5), dogru=float(h(1)), cozum='∫₀¹ f = k: k = 1 + 2k → k = −1; f(1) = 3 − 2 = 1.')

# 28 — g'nin en büyük değeri
f = lambda t: 8 - 4 * t
g = Graf(-.6, 5, -10, 10.5, 46, 7)
g.egri(f, 0, 4); g.nokta(0, 8); g.nokta(4, -8)
g.kilavuz(4, -8); g.cizgi_px(g.X(0), g.Y(-8), g.X(4), g.Y(-8), GRI, 1, True)
g.isaret_x(2); g.isaret_x(4, ust=True); g.isaret_y(8); g.isaret_y(-8)
T.soru(f'Aşağıda [0, 4] aralığında doğrusal olan f fonksiyonunun grafiği verilmiştir. g(x) = {I(0, "x", "f(t) dt")} olarak tanımlanıyor.',
       sec(8, 10, 12, 16, 32), dogru=round(max(simpson(f, 0, i / 100, 100) for i in range(1, 401)), 9),
       cozum='g′ = f, x = 2’de + → −; g(2) = 2 · 8 / 2 = 8.', sekil=svg(g, 't'),
       sor='Buna göre g’nin [0, 4] aralığındaki en büyük değeri kaçtır?')

# 29 — integral eşitliğinden fonksiyon
a = 3 - 1                                # x = 1: 0 = 1 + a − 3
h = lambda x: 2 * x + a
assert all(math.isclose(simpson(h, 1, x), x * x + a * x - 3, abs_tol=1e-9) for x in (-1, 1, 2, 5))
T.soru(f'f sürekli bir fonksiyon, a bir gerçek sayı ve her x için {I(1, "x", "f(t) dt")} = x² + ax − 3 olduğuna göre f(3) kaçtır?',
       sec(4, 6, 8, 10, 12), dogru=float(h(3)), cozum='x = 1: 0 = a − 2 → a = 2. Türev: f(x) = 2x + 2, f(3) = 8.')

# 30 — net alan sıfır
P = [(0, 2), (2, 2), (4, -2), (7.4, -2)]
f = pl(P)
g = Graf(-.6, 8, -3, 3.2, 33, 23)
for u, w in zip(P, P[1:]):
    g.parca(u, w)
g.kilavuz(2, 2); g.kilavuz(4, -2); g.cizgi_px(g.X(0), g.Y(-2), g.X(4), g.Y(-2), GRI, 1, True)
g.isaret_x(2); g.isaret_x(4, ust=True); g.isaret_y(2); g.isaret_y(-2)
g.yazi(5.7, -1.45, 'y = f(x)', MAVI, 13)
kl = [i / 2 for i in range(1, 15) if abs(simpson(f, 0, i / 2, 4000)) < 1e-5]
assert kl == [6]
T.soru('Aşağıda f fonksiyonunun grafiği verilmiştir; x ≥ 4 için f(x) = −2’dir.',
       sec(3, 4, 5, 6, 7), dogru=float(kl[0]), cozum='∫₀⁴ f = 4 + 1 − 1 = 4; 4 − 2(k − 4) = 0 → k = 6.',
       sekil=svg(g), sor=f'k &gt; 0 ve {I(0, "k", "f(x) dx")} = 0 olduğuna göre k kaçtır?')

# Sayfa dizilişi: ilk sayfaya altı soru sığsın diye kısa sorular araya alınır.
sira_no = [1, 4, 5, 2, 3, 10] + [6, 7, 8, 9] + list(range(11, 31))
assert sorted(sira_no) == list(range(1, 31))
T.S = [T.S[i - 1] for i in sira_no]
T.yaz(D)
