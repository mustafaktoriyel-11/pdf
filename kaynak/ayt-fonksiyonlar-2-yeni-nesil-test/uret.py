"""AYT Fonksiyonlar 2 testi. Kullanım: python3 uret.py -> test.html"""
import os, sys, math
from fractions import Fraction as F
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak')); sys.dont_write_bytecode = True
from ayt_test import *



def Kucuk(x0, x1, y0, y1, bx, by=None):
    """Sayfaya sığması için biraz küçültülmüş ölçekli Graf."""
    return Graf(x0, x1, y0, y1, round(bx * .85, 2), round((by or bx) * .85, 2))


PID = 'ayt-fonksiyonlar-2-yeni-nesil-test'
T = Test(PID, 'Fonksiyonlar 2', ['Öteleme ve yansıma', 'Genişleme ve daralma', '|f(x)| ve f(|x|)',
         'Parabol', 'Maksimum–minimum', 'Parabol ve doğru', 'Bileşke ve ters'], sure=50)


def yz(v):
    if isinstance(v, F):
        s = str(abs(v.numerator)) if v.denominator == 1 else kesir(abs(v.numerator), v.denominator)
    else:
        s = str(abs(v))
    return ('−' if v < 0 else '') + s


def sec(*v):
    assert list(v) == sorted(v)
    return [(yz(x), x) for x in v]


def dogrusal(P):
    def f(x):
        for (a, b), (c, d) in zip(P, P[1:]):
            if a <= x <= c:
                return b + F(d - b, c - a) * (x - a)
        raise ValueError(x)
    return f


def kokler(f, k, a, b):
    """[a,b] içinde f(x)=k kökleri (1/60 adımla; parçalı doğrusal ve tam kökler için)."""
    ks, onceki = [], None
    for i in range(int((b - a) * 60) + 1):
        x = F(a) + F(i, 60)
        v = f(x) - k
        if v == 0:
            ks.append(x)
        elif onceki is not None and onceki[1] * v < 0:
            ks.append((onceki[0] + x) / 2)
        onceki = (x, v)
    return ks


def cizgiler(g, P, renk=MAVI, kesik=False, uc=True):
    for p, q in zip(P, P[1:]):
        g.parca(p, q, renk, 2.4, kesik)
    if uc:
        g.nokta(*P[0], renk=renk); g.nokta(*P[-1], renk=renk)


def kil(g, x, y):
    """Noktadan iki eksene kesikli kılavuz."""
    g.cizgi_px(g.X(x), g.Y(0), g.X(x), g.Y(y), GRI, 1, True)
    g.cizgi_px(g.X(0), g.Y(y), g.X(x), g.Y(y), GRI, 1, True)


def xad(g, x, yon=0, ust=False, ad=None):
    """x ekseni işareti; yon: −1 yazı solda, 1 sağda, 0 ortada."""
    ox, oy = g.X(x), g.Y(0)
    g.cizgi_px(ox, oy - 3.5, ox, oy + 3.5, '#222', 1.2)
    g.yazi_px(ox + 4 * yon, oy - 7 if ust else oy + 15, ad or yz(x), '#222', 12,
              {-1: 'end', 0: 'middle', 1: 'start'}[yon])


def yad(g, y, sag=False, dy=0, ad=None):
    ox, oy = g.X(0), g.Y(y)
    g.cizgi_px(ox - 3.5, oy, ox + 3.5, oy, '#222', 1.2)
    g.yazi_px(ox + 7 if sag else ox - 7, oy + 4.5 + dy, ad or yz(y), '#222', 12, 'start' if sag else 'end')


# 1 ------------------------------------------------------------------
P1 = [(-2, 0), (0, 2), (2, -2), (4, 1), (5, 0)]
f1 = dogrusal(P1)
g = Kucuk(-3, 6, -3, 3, 27)
for x, y in [(2, -2), (4, 1)]:
    kil(g, x, y)
cizgiler(g, P1)
xad(g, -2); xad(g, 2, ust=True); xad(g, 4); xad(g, 5)
yad(g, 2); yad(g, 1); yad(g, -2)
T.soru('Aşağıda f fonksiyonunun grafiği verilmiştir. g(x) = f(x − 2) + 1 olarak tanımlanıyor.',
       sec(1, 2, 3, 4, 5), dogru=(f1(3 - 2) + 1) + (f1(6 - 2) + 1),
       cozum='g(3) = f(1) + 1 = 1 ve g(6) = f(4) + 1 = 2; toplam 3.',
       sekil=g.svg(), sor='Buna göre g(3) + g(6) toplamı kaçtır?')

# 2 ------------------------------------------------------------------
A = (2, 3)
B = (A[0] - 1, -A[1])
T.soru('A(2, 3) noktası y = f(x) grafiğinin üzerindedir. y = −f(x + 1) grafiğinde A noktasına karşılık gelen '
       'nokta (a, b) olduğuna göre a + b kaçtır?',
       sec(-4, -2, 0, 2, 4), dogru=sum(B),
       cozum='x + 1 = 2 ⇒ x = 1 ve y = −3; a + b = −2.')

# 3 ------------------------------------------------------------------
P3 = [(-4, 1), (-1, 3), (2, -1), (6, 2)]
g = Kucuk(-5, 7, -2, 4, 22)
for x, y in (P3[0], P3[-1]):
    g.cizgi_px(g.X(x), g.Y(0), g.X(x), g.Y(y), GRI, 1, True)
cizgiler(g, P3, '#6a2fd0')
xad(g, -4); xad(g, 6)
n3 = sum(1 for x in range(-20, 21) if P3[0][0] <= 2 * x <= P3[-1][0])
T.soru('Tanım kümesi [−4, 6] olan f fonksiyonunun grafiği aşağıda verilmiştir. h(x) = f(2x) olarak tanımlanıyor.',
       sec(2, 3, 5, 6, 11), dogru=n3,
       cozum='−4 ≤ 2x ≤ 6 ⇒ −2 ≤ x ≤ 3; 6 tam sayı.',
       sekil=g.svg(), sor='Buna göre h fonksiyonunun tanım kümesinde kaç tam sayı vardır?')

# 4 ------------------------------------------------------------------
P4 = [(-3, 0), (-2, 2), (0, 0)]
Q4 = [(x + 3, y - 2) for x, y in P4]
g = Kucuk(-4, 4, -3, 3, 29)
kil(g, -2, 2); g.cizgi_px(g.X(1), g.Y(0), g.X(1), g.Y(0), GRI, 1)
g.cizgi_px(g.X(0), g.Y(-2), g.X(3), g.Y(-2), GRI, 1, True)
cizgiler(g, P4, GRI)
cizgiler(g, Q4, MAVI)
xad(g, -3); xad(g, -2); xad(g, 1, ust=True); xad(g, 3, ust=True)
yad(g, 2, sag=True); yad(g, -2)
g.yazi(-2, 2, 'f', GRI, 14, dy=-10, egik=True)
g.yazi(3, -2, 'g', MAVI, 14, 'start', dx=8, dy=12, egik=True)
f4 = dogrusal(P4)
g4 = dogrusal(Q4)
donus = [(3, -2), (3, 2), (-3, 2), (-3, -2), (2, -3)]  # f(x − a) + b
uy = [all(f4(x - a) + b == g4(x) if -3 <= x - a <= 0 else False for x in (F(i, 2) for i in range(0, 7)))
      for a, b in donus]
T.soru('Aşağıda f ve g fonksiyonlarının grafikleri verilmiştir. g’nin grafiği, f’nin grafiği ötelenerek elde edilmiştir.',
       [(s, u) for s, u in zip(['f(x − 3) − 2', 'f(x − 3) + 2', 'f(x + 3) + 2', 'f(x + 3) − 2', 'f(x − 2) − 3'], uy)],
       dogru=True, cozum='(−2, 2) noktası (1, 0)’a gider: 3 birim sağa, 2 birim aşağı.',
       sekil=g.svg(), sor='Buna göre g(x) aşağıdakilerden hangisidir?')

# 5 ------------------------------------------------------------------
r = (1 + 5) // 2
a5 = F(5 - (-3), (1 - r) ** 2)
f5 = lambda x: a5 * (x - r) ** 2 - 3
assert f5(1) == f5(5) == 5
T.soru('En küçük değeri −3 olan ikinci dereceden f fonksiyonunun bazı değerleri tabloda verilmiştir.',
       sec(9, 11, 13, 15, 21), dogru=int(f5(0)),
       cozum='Simetri ekseni x = 3; f(x) = a(x − 3)² − 3, f(1) = 5 ⇒ a = 2, f(0) = 15.',
       sekil=tablo(['x', '1', '5'], ['f(x)', '5', '5']), sor='Buna göre f(0) kaçtır?')

# 6 ------------------------------------------------------------------
y6 = lambda x: -((x - 3) ** 2 - 2)
T.soru('y = x² parabolü önce 3 birim sağa, sonra 2 birim aşağı ötelenmiş, ardından x eksenine göre yansıtılmıştır. '
       'Elde edilen parabol y eksenini hangi ordinatlı noktada keser?',
       sec(-11, -7, -5, 7, 11), dogru=y6(0),
       cozum='y = −[(x − 3)² − 2]; x = 0 için y = −7.')

# 7 ------------------------------------------------------------------
a, b, c = -0.5, -2, 2
f7 = lambda x: a * x * x + b * x + c
g = Kucuk(-5.6, 2.2, -2.4, 4.8, 25)
g.egri(f7, -5.3, 1.25)
isa = lambda v: '+' if v > 0 else '−'
uclu = [('−', '−', '+'), ('−', '+', '+'), ('−', '−', '−'), ('+', '−', '+'), ('+', '+', '+')]
T.soru('Aşağıda f(x) = ax² + bx + c fonksiyonunun grafiği verilmiştir.',
       [(f'({", ".join(u)})', u) for u in uclu], dogru=(isa(a), isa(b), isa(c)),
       cozum='Kollar aşağı: a &lt; 0. Tepe apsisi −b/2a &lt; 0: b &lt; 0. f(0) = c &gt; 0.',
       sekil=g.svg(), sor='Buna göre a, b, c sayılarının işaretleri sırasıyla hangisidir?')

# 8 ------------------------------------------------------------------
a8 = F(3 - (-1), (0 - 2) ** 2)
f8 = lambda x: a8 * (x - 2) ** 2 - 1
assert f8(0) == 3
g = Kucuk(-1.5, 5, -2, 6, 30, 23)
g.egri(f8, -.55, 4.55)
kil(g, 2, -1)
g.nokta(0, 3); g.nokta(2, -1)
g.yazi(0, 3, '(0, 3)', dx=10, dy=-2, hiza='start')
g.yazi(2, -1, 'T(2, −1)', dy=19)
T.soru('Tepe noktası T(2, −1) olan ve y eksenini (0, 3) noktasında kesen parabol, f fonksiyonunun grafiğidir.',
       sec(2, 3, 4, 5, 8), dogru=int(f8(5)),
       cozum='f(x) = a(x − 2)² − 1, f(0) = 3 ⇒ a = 1; f(5) = 8.',
       sekil=g.svg(), sor='Buna göre f(5) kaçtır?')

# 9 ------------------------------------------------------------------
adim = [F(i, 10) for i in range(51)]
m9 = 5 - min(x * x - 4 * x for x in adim)
T.soru('f : [0, 5] → ℝ, f(x) = x² − 4x + m fonksiyonunun en küçük değeri 5’tir. Buna göre f’nin en büyük değeri kaçtır?',
       sec(5, 9, 10, 13, 14), dogru=int(max(x * x - 4 * x + m9 for x in adim)),
       cozum='f(2) = m − 4 = 5 ⇒ m = 9; en büyük değer f(5) = 14.')

# 10 -----------------------------------------------------------------
a10 = F(8, 4 * (4 - 8))
y10 = lambda x: a10 * x * (x - 8)
assert y10(4) == 8 and y10(8) == 0
g = Kucuk(-1, 9.6, -1.4, 10, 24, 18)
g.egri(y10, 0, 8)
kil(g, 4, 8)
g.cizgi_px(g.X(2), g.Y(0), g.X(2), g.Y(y10(2)), KIRMIZI, 1.8, True)
xad(g, 2); xad(g, 4); xad(g, 8, 1); yad(g, 8)
g.yazi(2, 3, '?', KIRMIZI, 15, 'start', dx=6)
T.soru('Bir köprünün parabol biçimindeki kemerinin ayakları arasındaki uzaklık 8 m, en yüksek noktasının yerden '
       'yüksekliği 8 m’dir. Kemer aşağıda dik koordinat düzleminde gösterilmiştir.',
       sec(6, 7, 8, 10, 12), dogru=int(y10(2)),
       cozum='y = ax(x − 8), y(4) = 8 ⇒ a = −1/2; y(2) = 6.',
       sekil=g.svg(), sor='Buna göre sol ayaktan yatayda 2 m uzakta kemerin yüksekliği kaç metredir?')

# 11 -----------------------------------------------------------------
P11 = [(-4, -3), (-1, 3), (2, -1), (5, 4)]
f11 = dogrusal(P11)
g = Kucuk(-5, 6, -4, 5, 24, 22)
for x, y in P11:
    kil(g, x, y)
cizgiler(g, P11, YESIL)
xad(g, -4, ust=True); xad(g, -1, -1, ust=True); xad(g, 2, ust=True); xad(g, 5)
yad(g, 3, sag=True); yad(g, 4); yad(g, -1); yad(g, -3, sag=True)
T.soru('Aşağıda f fonksiyonunun grafiği verilmiştir.',
       sec(2, 3, 4, 5, 6), dogru=len(kokler(lambda x: abs(f11(x)), 2, -4, 5)),
       cozum='f(x) = 2 üç, f(x) = −2 bir kök verir; toplam 4.',
       sekil=g.svg(), sor='Buna göre |f(x)| = 2 denkleminin kaç farklı gerçel kökü vardır?')

# 12 -----------------------------------------------------------------
g1 = [y for y in range(-20, 21) if 2 * y - 3 == 6 * 1 + 1][0]
T.soru('f(x) = 2x − 3 ve (f ∘ g)(x) = 6x + 1 olduğuna göre g(1) kaçtır?',
       sec(2, 5, 7, 11, 13), dogru=g1,
       cozum='2g(x) − 3 = 6x + 1 ⇒ g(x) = 3x + 2; g(1) = 5.')

# 13 -----------------------------------------------------------------
P12 = [(-3, 2), (0, -2), (2, 3), (5, -1), (6, 0)]
f12 = dogrusal(P12)
g = Kucuk(-4, 7, -3, 4, 24)
for x, y in P12[:4]:
    kil(g, x, y)
cizgiler(g, P12)
xad(g, -3); xad(g, 2); xad(g, 5, ust=True); xad(g, 6, 1)
yad(g, 3); yad(g, 2, sag=True); yad(g, -2)
g.yazi_px(g.X(0) - 21, g.Y(-1) + 4.5, '−1', '#222', 12, 'end')
g.cizgi_px(g.X(0) - 3.5, g.Y(-1), g.X(0) + 3.5, g.Y(-1), '#222', 1.2)
T.soru('Aşağıda f fonksiyonunun grafiği verilmiştir. g(x) = f(|x|) fonksiyonu tanımlanıyor.',
       sec(1, 2, 3, 4, 6), dogru=len(kokler(lambda x: f12(abs(x)), 1, -6, 6)),
       cozum='x ≥ 0 için f(x) = 1’in 2 kökü var, f(0) ≠ 1; simetriyle toplam 4 kök.',
       sekil=g.svg(), sor='Buna göre g(x) = 1 denkleminin kaç farklı gerçel kökü vardır?')

# 14 -----------------------------------------------------------------
kx = [x for x in range(-20, 21) if x * x == x + 6]
g = Kucuk(-4, 4.6, -1.5, 10.6, 25, 17)
g.egri(lambda x: x * x, -3.2, 3.2, GRI)
g.parca((-3.8, 2.2), (4, 10), KIRMIZI, 2.2)
for x, ad, h in zip(kx, 'AB', ('end', 'start')):
    g.nokta(x, x * x)
    g.yazi(x, x * x, ad, MAVI, 13, h, dx=-9 if h == 'end' else 9, dy=-4 if ad == 'A' else 14)
g.yazi(-3.2, 10.24, 'y = x²', GRI, 12, 'start', dx=9, dy=4)
g.yazi(4, 10, 'd', KIRMIZI, 13, 'start', dx=6, dy=6, egik=True)
T.soru('Aşağıdaki şekilde y = x² parabolü ile y = x + 6 denklemli d doğrusu A ve B noktalarında kesişmektedir.',
       sec(5, 9, 10, 11, 13), dogru=sum(x * x for x in kx),
       cozum='x² = x + 6 ⇒ x = −2, 3; ordinatlar 4 + 9 = 13.',
       sekil=g.svg(), sor='Buna göre A ve B noktalarının ordinatları toplamı kaçtır?')

# 15 -----------------------------------------------------------------
b14 = 5 * (1 + 5)
h14 = lambda t: -5 * t * t + b14 * t + 1
assert h14(1) == h14(5)
T.soru('Yerden 1 m yükseklikten atılan bir topun t saniye sonraki yüksekliği h(t) = −5t² + bt + 1 (metre) '
       'fonksiyonuyla veriliyor. Top, 1. ve 5. saniyelerde aynı yüksekliktedir. Buna göre topun çıkabileceği '
       'en büyük yükseklik kaç metredir?',
       sec(26, 31, 45, 46, 91), dogru=max(h14(F(i, 10)) for i in range(61)),
       cozum='Tepe t = 3: b/10 = 3 ⇒ b = 30; h(3) = 46.')

# 16 -----------------------------------------------------------------
c = Cizim(270, 135)
c.yazi(135, 14, 'duvar', 12, GRI)
c.dik(25, 22, 220, 9, GRI, GRI)
c.dik(65, 31, 140, 70, ACIK, MAVI, 2)
c.yazi(52, 70, 'x'); c.yazi(218, 70, 'x')
T.soru('Bir çiftçi, bir kenarı duvar olan dikdörtgen biçimli bir bahçenin diğer üç kenarını 40 m tel ile çevirecektir.',
       sec(100, 200, 225, 300, 400), dogru=max(x * (40 - 2 * x) for x in range(21)),
       cozum='Alan x(40 − 2x); x = 10 için 200.',
       sekil=c.svg(), sor='Buna göre bahçenin alanı en fazla kaç m² olabilir?')

# 17 -----------------------------------------------------------------
tf = {1: 3, 2: 5, 3: 1, 4: 2, 5: 4}
tg = {1: 2, 2: 4, 3: 5, 4: 1, 5: 3}
ters = lambda t: {v: k for k, v in t.items()}
T.soru('{1, 2, 3, 4, 5} kümesinde tanımlı, bire bir ve örten f ve g fonksiyonlarının değerleri tabloda verilmiştir.',
       sec(6, 7, 8, 9, 10), dogru=ters(tf)[tg[2]] + ters(tg)[tf[1]],
       cozum='g(2) = 4, f⁻¹(4) = 5; f(1) = 3, g⁻¹(3) = 5; toplam 10.',
       sekil=tablo(['x', 1, 2, 3, 4, 5], ['f(x)', *tf.values()], ['g(x)', *tg.values()]),
       sor='Buna göre f<sup>−1</sup>(g(2)) + g<sup>−1</sup>(f(1)) toplamı kaçtır?')

# 18 -----------------------------------------------------------------
P17 = [(-3, 3), (0, -1), (3, 3)]
f17 = dogrusal(P17)
g = Kucuk(-4, 4, -2, 4, 28)
kil(g, -3, 3); kil(g, 3, 3)
cizgiler(g, P17, TURUNCU)
xad(g, -3); xad(g, 3); yad(g, 3, sag=True, dy=-7); yad(g, -1)
g.yazi(3, 3, 'g', TURUNCU, 14, 'start', dx=9, dy=-3, egik=True)
T.soru('f(x) = x − 1 olmak üzere g fonksiyonunun grafiği aşağıda verilmiştir.',
       sec(2, 3, 4, 5, 6), dogru=len(kokler(lambda x: f17(x) - 1, 0, -3, 3)),
       cozum='f(g(x)) = g(x) − 1 = 0 ⇒ g(x) = 1; y = 1 doğrusu grafiği 2 noktada keser.',
       sekil=g.svg(), sor='Buna göre (f ∘ g)(x) = 0 denkleminin kaç farklı gerçel kökü vardır?')

# 19 -----------------------------------------------------------------
f19 = lambda x: (x - 2) * (x - 8)
m19 = [x for x in range(1, 40) if f19(x) == f19(0)][0]
g = Kucuk(-4, 14.5, -10.5, 19, 16, 7)
g.egri(f19, 0, 10)
g.cizgi_px(g.X(0), g.Y(16), g.X(10), g.Y(16), GRI, 1, True)
g.nokta(0, 16); g.nokta(10, 16); g.nokta(2, 0); g.nokta(8, 0)
g.yazi(0, 16, 'A(0, 16)', MAVI, 12, 'end', dx=-8, dy=4)
g.yazi(10, 16, 'B(m, 16)', MAVI, 12, 'start', dx=9, dy=4)
g.yazi(2, 0, '2', '#222', 12, 'end', dx=-5, dy=16)
g.yazi(8, 0, '8', '#222', 12, 'start', dx=5, dy=16)
T.soru('Aşağıda x eksenini apsisleri 2 ve 8 olan noktalarda kesen bir parabol verilmiştir. Parabol üzerindeki '
       'A(0, 16) noktasının parabolün simetri eksenine göre simetriği B(m, 16) noktasıdır.',
       sec(2, 5, 6, 8, 10), dogru=m19,
       cozum='Simetri ekseni x = 5; m = 2 · 5 − 0 = 10.',
       sekil=g.svg(), sor='Buna göre m kaçtır?')

# 20 -----------------------------------------------------------------
# x² − 2x + k = 2x − 1 → x² − 4x + (k + 1) = 0; kesişmeme: Δ < 0
k20 = [k for k in range(-20, 21) if (-4) ** 2 - 4 * (k + 1) < 0]
T.soru('y = x² − 2x + k parabolü y = 2x − 1 doğrusunu kesmediğine göre k’nin alabileceği en küçük tam sayı değeri kaçtır?',
       sec(2, 3, 4, 5, 7), dogru=min(k20),
       cozum='x² − 4x + k + 1 = 0, Δ = 16 − 4(k + 1) &lt; 0 ⇒ k &gt; 3; en küçük tam sayı 4.')

# 21 -----------------------------------------------------------------
P21 = [(-2, -3), (0, 1), (2, 3), (5, 4)]
f21 = dogrusal(P21)
g = Kucuk(-3, 6, -4, 5, 25, 22)
for x, y in [P21[0], P21[2], P21[3]]:
    kil(g, x, y)
cizgiler(g, P21)
g.nokta(0, 1); g.nokta(2, 3)
xad(g, -2, ust=True); xad(g, 2); xad(g, 5)
yad(g, 1, sag=True, dy=5); yad(g, 3); yad(g, 4); yad(g, -3, sag=True)
ters21 = kokler(f21, 3, -2, 5)
assert len(ters21) == 1
T.soru('Aşağıda bire bir f fonksiyonunun grafiği verilmiştir. Grafik doğru parçalarından oluşmaktadır.',
       sec(1, 2, 3, 4, 5), dogru=ters21[0] + f21(f21(0)),
       cozum='f<sup>−1</sup>(3) = 2 ve f(f(0)) = f(1) = 2; toplam 4.',
       sekil=g.svg(), sor='Buna göre f<sup>−1</sup>(3) + f(f(0)) toplamı kaçtır?')

# 22 -----------------------------------------------------------------
dg = [-F(i, 100) ** 2 + 4 * F(i, 100) + 1 for i in range(301)]
T.soru('f : [0, 3] → ℝ, f(x) = −x² + 4x + 1 fonksiyonunun görüntü kümesinde kaç tam sayı vardır?',
       sec(3, 4, 5, 6, 9), dogru=sum(1 for n in range(-20, 21) if min(dg) <= n <= max(dg)),
       cozum='f(0) = 1, f(2) = 5, f(3) = 4; görüntü [1, 5]: 5 tam sayı.')

# 23 -----------------------------------------------------------------
f23 = lambda x: 4 - (x - 1) ** 2
tepe = max((F(i, 10) for i in range(-50, 81)), key=lambda x: 3 * f23(x - 2) - 1)
T.soru('En büyük değerini yalnız x = 1’de alan ve bu değeri 4 olan bir f fonksiyonu veriliyor. '
       'g(x) = 3f(x − 2) − 1 fonksiyonunun grafiğinin en yüksek noktası (a, b) olduğuna göre a + b kaçtır?',
       sec(14, 15, 16, 18, 20), dogru=tepe + 3 * f23(tepe - 2) - 1,
       cozum='Tepe (1 + 2, 3 · 4 − 1) = (3, 11); a + b = 14.')

# 24 -----------------------------------------------------------------
f24 = lambda x: abs(x * x - 4)
g = Kucuk(-3.6, 3.6, -1, 6.4, 33, 24)
g.egri(f24, -3.2, 3.2, '#6a2fd0', n=400)
g.yazi(-2, 0, '−2', '#222', 12, dy=17); g.yazi(2, 0, '2', '#222', 12, dy=17)
yad(g, 4, dy=-9)
def adet(k):
    s = set()
    for t in (4 + k, 4 - k):
        if t > 0: s |= {math.sqrt(t), -math.sqrt(t)}
        elif t == 0: s.add(0)
    return len(s)
T.soru('Aşağıda y = |x² − 4| fonksiyonunun grafiği verilmiştir.',
       sec(2, 3, 4, 5, 6), dogru=sum(1 for k in range(-20, 50) if k >= 0 and adet(k) == 4),
       cozum='Dört farklı kök için 0 &lt; k &lt; 4; k = 1, 2, 3.',
       sekil=g.svg(), sor='Buna göre |x² − 4| = k denkleminin dört farklı gerçel kökü olmasını sağlayan kaç k tam sayısı vardır?')

# 25 -----------------------------------------------------------------
m25 = F(7 - 3, 3 - 1)
n25 = 3 - m25
g = Kucuk(-1.6, 4.4, -1, 8.6, 34, 20)
kil(g, 1, 3); kil(g, 3, 7)
g.egri(lambda x: float(m25 * x + n25), -.9, 3.6)
g.nokta(1, 3); g.nokta(3, 7)
xad(g, 1); xad(g, 3); yad(g, 3); yad(g, 7)
T.soru('Aşağıda doğrusal bir f fonksiyonunun grafiği verilmiştir.',
       sec(-3, -2, -1, F(-1, 2), F(1, 2)), dogru=(0 - n25) / m25,
       cozum='f(x) = 2x + 1 ve f<sup>−1</sup>(0) = −1/2.',
       sekil=g.svg(), sor='Buna göre f<sup>−1</sup> fonksiyonunun grafiği y eksenini hangi ordinatlı noktada keser?')

# 26 -----------------------------------------------------------------
T.soru('Bilet fiyatı 20 TL iken bir sinema salonuna 300 seyirci gelmektedir. Bilet fiyatındaki her 1 TL’lik artış '
       'seyirci sayısını 10 azaltmaktadır. Buna göre elde edilebilecek en büyük bilet geliri kaç TL’dir?',
       sec(6000, 6250, 6300, 6500, 7500), dogru=max((20 + x) * (300 - 10 * x) for x in range(31)),
       cozum='(20 + x)(300 − 10x) en büyük değerini x = 5’te alır: 25 · 250 = 6250.')

# 27 -----------------------------------------------------------------
ms = [m for m in range(-40, 41) if (2 - m) ** 2 - 4 * (5 - 1) == 0]
T.soru('y = mx + 1 doğrusu y = x² + 2x + 5 parabolüne teğet olduğuna göre m’nin alabileceği değerlerin toplamı kaçtır?',
       sec(-12, -2, 4, 6, 8), dogru=sum(ms),
       cozum='x² + (2 − m)x + 4 = 0, (2 − m)² = 16 ⇒ m = 6 veya −2; toplam 4.')

# 28 -----------------------------------------------------------------
f27 = lambda x: x * x - 4 * x - 5
g = Kucuk(-3, 7.2, -10, 7.6, 24, 12)
g.egri(f27, -2, 6)
kil(g, 2, -9)
g.nokta(-1, 0); g.nokta(5, 0); g.nokta(0, -5); g.nokta(2, -9)
g.yazi(-1, 0, '−1', '#222', 12, 'end', dx=-5, dy=16); g.yazi(5, 0, '5', '#222', 12, 'start', dx=5, dy=16)
xad(g, 2, ust=True)
yad(g, -5); yad(g, -9)
xs = range(-30, 31)
def say(fun, k):
    """fun(x) = k kök sayısı (x² − 4x − 5 ailesi için kesin)."""
    s = set()
    for t in (9 + k, 9 - k):
        if t >= 0:
            s |= {round(2 + math.sqrt(t), 9), round(2 - math.sqrt(t), 9)}
    return len([x for x in s if abs(fun(x) - k) < 1e-6])
I = say(lambda x: abs(f27(x)), 9) == 3
II = min(f27(abs(F(i, 10))) for i in range(-80, 81)) == -9
ks = [x for x in xs if f27(abs(x)) == -5]
III = len(ks) == 2
dk = {n for n, v in (('I', I), ('II', II), ('III', III)) if v}
T.soru('Aşağıda f(x) = x² − 4x − 5 fonksiyonunun grafiği verilmiştir.',
       [('Yalnız I', dk == {'I'}), ('Yalnız II', dk == {'II'}), ('I ve III', dk == {'I', 'III'}),
        ('II ve III', dk == {'II', 'III'}), ('I ve II', dk == {'I', 'II'})], dogru=True,
       cozum='I doğru (3 kök), II doğru; f(|x|) = −5’in kökleri −4, 0, 4 olduğundan III yanlış.',
       sekil=g.svg(),
       sor='Buna göre,' + onculler('|f(x)| = 9 denkleminin 3 farklı gerçel kökü vardır.',
                                   'f(|x|) fonksiyonunun en küçük değeri −9’dur.',
                                   'f(|x|) = −5 denkleminin 2 farklı gerçel kökü vardır.') + 'ifadelerinden hangileri doğrudur?')

# 29 -----------------------------------------------------------------
ad29 = [F(i, 10) for i in range(10, 61)]
vals = [-x * x + 6 * x for x in ad29]
k29 = F(17 - max(vals) - min(vals), 2)
T.soru('f : [1, 6] → ℝ, f(x) = −x² + 6x + k fonksiyonunun en büyük değeri ile en küçük değerinin toplamı 17’dir. '
       'Buna göre k kaçtır?',
       sec(F(3, 2), 3, 4, 6, 8), dogru=k29,
       cozum='En büyük f(3) = 9 + k, en küçük f(6) = k; 9 + 2k = 17 ⇒ k = 4.')

# 30 -----------------------------------------------------------------
a30 = F(-2 - 7, (5 - 2) ** 2)
f30 = lambda x: a30 * (x - 2) ** 2 + 7
assert f30(5) == -2 and all(f30(2 + t) == f30(2 - t) for t in range(10))
T.soru('İkinci dereceden f fonksiyonu her x gerçel sayısı için f(2 + x) = f(2 − x) eşitliğini sağlıyor. '
       'f’nin en büyük değeri 7 ve f(5) = −2 olduğuna göre f(0) kaçtır?',
       sec(-2, 3, 5, 7, 11), dogru=int(f30(0)),
       cozum='f(x) = a(x − 2)² + 7, f(5) = −2 ⇒ a = −1; f(0) = 3.')

T.yaz(D)
