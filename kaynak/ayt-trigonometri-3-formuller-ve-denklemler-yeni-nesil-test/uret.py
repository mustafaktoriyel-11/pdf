"""AYT Trigonometri 3 testi (30 soru). Kullanım: python3 uret.py -> test.html"""
import os, sys
from math import sin, cos, tan, atan, atan2, acos, asin, pi, sqrt, radians, degrees, hypot
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.dont_write_bytecode = True
from ayt_test import *

R2, R3, R6, R7 = sqrt(2), sqrt(3), sqrt(6), sqrt(7)
S = lambda d: sin(radians(d))
C = lambda d: cos(radians(d))
Tn = lambda d: tan(radians(d))
es = lambda a, b: abs(a - b) < 1e-9


def kokler(f, a, b, sag=False, n=200000):
    """[a, b) (sag=True ise [a, b]) aralığındaki f = 0 kökleri."""
    h, bul = (b - a) / n, []
    ekle = lambda x: bul.append(x) if not bul or x - bul[-1] > 1e-3 else None
    for i in range(n + 1):
        x = a + i * h
        if i == n and not sag:
            break
        y = f(x)
        if abs(y) < 1e-9:
            ekle(x)
        elif i < n:
            z = f(x + h)
            if y * z < 0 and abs(y) < .1 and abs(z) > 1e-9:
                lo, hi = x, x + h
                for _ in range(60):
                    m = (lo + hi) / 2
                    lo, hi = (lo, m) if f(lo) * f(m) <= 0 else (m, hi)
                ekle(lo)
    return bul


def top(k):
    return round(sum(k), 6)


def P(x):
    return round(x, 6)


def k_(a, b):
    return kesir(a, b)


def yay(C_, ox, oy, r, a, b, renk=TURUNCU):
    """ox, oy merkezli, a°→b° (saat yönü tersine) yay (piksel)."""
    p = lambda t: (round(ox + r * cos(radians(t)), 2), round(oy - r * sin(radians(t)), 2))
    (x1, y1), (x2, y2) = p(a), p(b)
    C_.append(f'<path d="M{x1} {y1}A{r} {r} 0 0 0 {x2} {y2}" fill="none" stroke="{renk}" stroke-width="1.6"/>')


def kutup(ox, oy, r, t):
    return ox + r * cos(radians(t)), oy - r * sin(radians(t))


T = Test('ayt-trigonometri-3-formuller-ve-denklemler-yeni-nesil-test', 'Trigonometri 3: Formüller ve Denklemler',
         ['Toplam–fark formülleri', 'İki kat ve yarım açı', 'Sadeleştirme', 'a sin x + b cos x',
          'Trigonometrik denklemler', 'Grafik yorumlama'], sure=50)

# 1
T.soru('sin 75° değeri kaçtır?',
       [(k_(f'{kok(6)} − {kok(2)}', 4), (R6 - R2) / 4), (k_(kok(2), 2), R2 / 2), (k_(f'{kok(6)} + {kok(2)}', 4), (R6 + R2) / 4),
        (k_(f'{kok(2)} + 1', 2), (R2 + 1) / 2), (k_(f'{kok(6)} + {kok(2)}', 2), (R6 + R2) / 2)],
       dogru=S(75), cozum=f"sin(45° + 30°) = sin 45° cos 30° + cos 45° sin 30° = {k_(kok(6) + ' + ' + kok(2), 4)}.")
# 2
T.soru('sin 20° · cos 10° + cos 20° · sin 10° ifadesinin değeri kaçtır?',
       [(k_(1, 4), .25), (k_(1, 2), .5), (k_(kok(2), 2), R2 / 2), (k_(kok(3), 2), R3 / 2), ('1', 1)],
       dogru=S(20) * C(10) + C(20) * S(10), cozum=f"sin(20° + 10°) = sin 30° = {k_(1, 2)}.")
# 3
T.soru('cos² 15° − sin² 15° ifadesinin değeri kaçtır?',
       [('0', 0), (k_(1, 4), .25), (k_(1, 2), .5), (k_(kok(2), 2), R2 / 2), (k_(kok(3), 2), R3 / 2)],
       dogru=C(15) ** 2 - S(15) ** 2, cozum=f"cos² x − sin² x = cos 2x; cos 30° = {k_(kok(3), 2)}.")
# 4
x = atan2(3, 4)
T.soru(f"x dar açı ve sin x = {k_(3, 5)} olduğuna göre sin 2x kaçtır?",
       [(k_(7, 25), 7 / 25), (k_(12, 25), 12 / 25), (k_(4, 5), .8), (k_(24, 25), 24 / 25), (k_(6, 5), 1.2)],
       dogru=sin(2 * x), cozum=f"cos x = {k_(4, 5)} ve sin 2x = 2 · {k_(3, 5)} · {k_(4, 5)} = {k_(24, 25)}.")
# 5
T.soru(f"sin x = {k_(1, 3)} olduğuna göre cos 2x kaçtır?",
       [('−' + k_(7, 9), -7 / 9), (k_(1, 3), 1 / 3), (k_(2, 3), 2 / 3), (k_(7, 9), 7 / 9), (k_(8, 9), 8 / 9)],
       dogru=cos(2 * atan2(1, sqrt(8))), cozum=f"cos 2x = 1 − 2 sin² x = 1 − {k_(2, 9)} = {k_(7, 9)}.")
# 6
T.soru('tan 15° değeri kaçtır?',
       [(k_(f'{kok(6)} − {kok(2)}', 4), (R6 - R2) / 4), ('2 − ' + kok(3), 2 - R3), (k_(kok(3), 3), R3 / 3),
        (kok(3) + ' − 1', R3 - 1), ('2 + ' + kok(3), 2 + R3)],
       dogru=Tn(15), cozum=f"tan(45° − 30°) = {k_('1 − tan 30°', '1 + tan 30°')} = 2 − {kok(3)}.")
# 7
T.soru('sin 75° + sin 15° toplamının değeri kaçtır?',
       [(k_(kok(2), 2), R2 / 2), ('1', 1), (k_(kok(6), 2), R6 / 2), (kok(3), R3), ('2', 2)],
       dogru=S(75) + S(15), cozum=f"{k_(kok(6) + ' + ' + kok(2), 4)} + {k_(kok(6) + ' − ' + kok(2), 4)} = {k_('2' + kok(6), 4)} = {k_(kok(6), 2)}.")
# 8
KLM = dict(K=S(15) * C(15), L=C(22.5) ** 2 - S(22.5) ** 2, M=2 * C(15) ** 2 - 1)
sira = ' &lt; '.join(sorted(KLM, key=KLM.get))
T.soru('Aşağıdaki tabloda K, L ve M sayıları verilmiştir.',
       [(a, a == sira) for a in ('K &lt; L &lt; M', 'K &lt; M &lt; L', 'L &lt; K &lt; M', 'L &lt; M &lt; K', 'M &lt; L &lt; K')],
       dogru=True, cozum=f"K = {k_(1, 4)}, L = cos 45° = {k_(kok(2), 2)}, M = cos 30° = {k_(kok(3), 2)}.",
       sekil=tablo(['K', 'sin 15° · cos 15°'], ['L', 'cos² 22,5° − sin² 22,5°'], ['M', '2 cos² 15° − 1']),
       sor='Buna göre K, L ve M’nin küçükten büyüğe sıralanışı hangisidir?')
# 9
x = acos(1 / 8)
T.soru(f"x dar açı ve cos x = {k_(1, 8)} olduğuna göre cos {k_('x', 2)} kaçtır?",
       [(k_(1, 16), 1 / 16), (k_(1, 4), .25), (k_(9, 16), 9 / 16), (k_(kok(7), 4), R7 / 4), (k_(3, 4), .75)],
       dogru=cos(x / 2), cozum=f"cos² {k_('x', 2)} = {k_('1 + cos x', 2)} = {k_(9, 16)}; {k_('x', 2)} dar açıdır.")

# 10: birim kare ızgarası
u, ox, oy = 70, 14, 84
c = Cizim(3 * u + 28, u + 30)
for i in range(3):
    c.dik(ox + i * u, oy - u, u, u, dolgu='none', renk='#9aa3c7', k=1.1)
c.cizgi(ox, oy, ox + 2 * u, oy - u, MAVI, 2)
c.cizgi(ox + 3 * u, oy, ox, oy - u, TURUNCU, 2)
a_, b_ = degrees(atan(1 / 2)), degrees(atan(1 / 3))
yay(c.g, ox, oy, 30, 0, a_, MAVI)
yay(c.g, ox + 3 * u, oy, 40, 180 - b_, 180, TURUNCU)
px, py = kutup(ox, oy, 46, a_ / 2); c.yazi(px, py + 4, 'a', 12, MAVI)
px, py = kutup(ox + 3 * u, oy, 55, 180 - b_ / 2); c.yazi(px, py + 4, 'b', 12, TURUNCU)
T.soru('Şekilde üç eş kare yan yana çizilmiş, iki köşegen doğru parçası ile a ve b açıları işaretlenmiştir.',
       [(f'{d}°', d) for d in (30, 45, 60, 75, 90)], dogru=round(a_ + b_, 9),
       cozum=f"tan a = {k_(1, 2)}, tan b = {k_(1, 3)} → tan(a + b) = 1.", sekil=c.svg(),
       sor='Buna göre a + b kaç derecedir?')

# 11: doğru grafiği
g = Graf(-1.3, 2.4, -1.4, 3, 40)
f = lambda t: 2 * t
g.egri(f, -.6, 1.35)
g.kilavuz(1, 2); g.cizgi_px(g.X(0), g.Y(2), g.X(1), g.Y(2), GRI, 1, True)
g.nokta(1, 2)
g.isaret_x(1); g.isaret_y(2)
yay(g.g, g.X(0), g.Y(0), 13, 0, degrees(atan(2)))
g.yazi(0, 0, 'α', TURUNCU, 13, dx=22, dy=-7)
g.yazi(1.4, 2.7, 'd', MAVI, 14, dx=10)
T.soru('Şekildeki d doğrusu orijinden ve (1, 2) noktasından geçmektedir. Doğrunun x ekseniyle pozitif yönde yaptığı açı α’dır.',
       [('−' + k_(4, 3), -4 / 3), ('−' + k_(3, 4), -.75), (k_(3, 4), .75), (k_(4, 5), .8), (k_(4, 3), 4 / 3)],
       dogru=tan(2 * atan2(f(1), 1)), cozum=f"tan α = 2 → tan 2α = {k_('2 · 2', '1 − 4')} = −{k_(4, 3)}.",
       sekil=g.svg(), sor='Buna göre tan 2α kaçtır?')
# 12
x = pi / 4 + asin(1 / (3 * R2))
assert es(sin(x) - cos(x), 1 / 3)
T.soru(f"sin x − cos x = {k_(1, 3)} olduğuna göre sin 2x kaçtır?",
       [('−' + k_(8, 9), -8 / 9), (k_(1, 9), 1 / 9), (k_(1, 3), 1 / 3), (k_(2, 3), 2 / 3), (k_(8, 9), 8 / 9)],
       dogru=sin(2 * x), cozum=f"Kare alınır: 1 − sin 2x = {k_(1, 9)} → sin 2x = {k_(8, 9)}.")
# 13
f = lambda t: (sin(3 * t) * cos(t) - cos(3 * t) * sin(t)) / (cos(t) ** 2 - sin(t) ** 2)
adaylar = [('sin 2x', lambda t: sin(2 * t)), ('cot 2x', lambda t: 1 / tan(2 * t)), ('tan 2x', lambda t: tan(2 * t)),
           ('tan 3x', lambda t: tan(3 * t)), ('tan 4x', lambda t: tan(4 * t))]
T.soru(f"Tanımlı olduğu değerler için {k_('sin 3x · cos x − cos 3x · sin x', 'cos² x − sin² x')} ifadesinin en sade biçimi hangisidir?",
       [(a, all(es(f(t), h(t)) for t in (.13, .37, .71, 1.03))) for a, h in adaylar], dogru=True,
       cozum=f"Pay sin(3x − x) = sin 2x, payda cos 2x: {k_('sin 2x', 'cos 2x')} = tan 2x.")
# 14
xs = [(.31, 1.7), (2.2, .45), (-1.1, 4.0)]
dogrular = {i for i, h in enumerate((lambda a, b: es(sin(a + b), sin(a) + sin(b)),
                                     lambda a, b: es(cos(2 * a), 2 * cos(a) ** 2 - 1),
                                     lambda a, b: es(sin(4 * a), 2 * sin(2 * a) * cos(2 * a))), 1)
            if all(h(a, b) for a, b in xs)}
T.soru('a, b ve x gerçek sayılar olmak üzere aşağıdaki eşitlikler veriliyor.' +
       onculler('sin(a + b) = sin a + sin b', 'cos 2x = 2 cos² x − 1', 'sin 4x = 2 · sin 2x · cos 2x'),
       [(a, s == dogrular) for a, s in (('Yalnız I', {1}), ('Yalnız II', {2}), ('I ve II', {1, 2}),
                                        ('II ve III', {2, 3}), ('I, II ve III', {1, 2, 3}))],
       dogru=True, cozum='I yanlıştır (a = b = 90° için sağlanmaz); II ve III iki kat açı formülüdür.',
       sor='Bu eşitliklerden hangileri her zaman doğrudur?')

# 15: ortak köşeli iki dik üçgen
A, B, Cc, Dd = (0, 0), (4, 0), (4, 3), (4 - 12 * .6, 3 + 12 * .8)
assert es(hypot(*Cc), 5) and es(hypot(*Dd), 13) and es(hypot(Dd[0] - 4, Dd[1] - 3), 12)
s, W, H = 16.5, 190, 250
M = lambda p: (70 + p[0] * s, H - 22 - p[1] * s)
c = Cizim(W, H)
c.cokgen([M(A), M(B), M(Cc), M(Dd)])
c.cizgi(*M(A), *M(Cc))


def dikis(c, v, p, q, r=9):
    """v köşesinde dik açı işareti."""
    a, b = [((z[0] - v[0]) / hypot(z[0] - v[0], z[1] - v[1]), (z[1] - v[1]) / hypot(z[0] - v[0], z[1] - v[1])) for z in (p, q)]
    pts = [(v[0] + a[0] * r, v[1] + a[1] * r), (v[0] + (a[0] + b[0]) * r, v[1] + (a[1] + b[1]) * r), (v[0] + b[0] * r, v[1] + b[1] * r)]
    c.yol('M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in pts), k=1.2)


dikis(c, M(B), M(A), M(Cc)); dikis(c, M(Cc), M(A), M(Dd))
for p, m, dx, dy in ((A, 'A', -9, 13), (B, 'B', 9, 13), (Cc, 'C', 12, 2), (Dd, 'D', -8, -6)):
    c.yazi(M(p)[0] + dx, M(p)[1] + dy, m)
c.yazi((M(A)[0] + M(B)[0]) / 2, M(A)[1] + 16, '4', 13, TURUNCU)
c.yazi(M(B)[0] + 11, (M(B)[1] + M(Cc)[1]) / 2 + 5, '3', 13, TURUNCU)
c.yazi((M(Cc)[0] + M(Dd)[0]) / 2 + 15, (M(Cc)[1] + M(Dd)[1]) / 2 - 3, '12', 13, TURUNCU)
ang = acos((B[0] * Dd[0]) / (4 * 13))
T.soru('Şekilde ABC ve ACD dik üçgenlerdir. m(ABC) = m(ACD) = 90°, |AB| = 4, |BC| = 3 ve |CD| = 12 birimdir.',
       [('−' + k_(33, 65), -33 / 65), ('−' + k_(16, 65), -16 / 65), (k_(16, 65), 16 / 65), (k_(33, 65), 33 / 65), (k_(63, 65), 63 / 65)],
       dogru=cos(ang), cozum=f"|AC| = 5, |AD| = 13; cos(a + b) = {k_(4, 5)} · {k_(5, 13)} − {k_(3, 5)} · {k_(12, 13)} = −{k_(16, 65)}.",
       sekil=c.svg(), sor='m(BAD) = α olduğuna göre cos α kaçtır?')
# 16
x = 2 * pi - acos(-7 / 25)
assert pi < x < 3 * pi / 2
T.soru(f"π &lt; x &lt; {k_('3π', 2)} ve cos x = −{k_(7, 25)} olduğuna göre cos {k_('x', 2)} kaçtır?",
       [('−' + k_(3, 5), -.6), ('−' + k_(7, 25), -7 / 25), (k_(3, 5), .6), (k_(4, 5), .8), (k_(24, 25), 24 / 25)],
       dogru=cos(x / 2), cozum=f"cos² {k_('x', 2)} = {k_(9, 25)}; {k_('x', 2)} II. bölgede olduğundan kosinüs negatiftir.")

# 17: bina ve anten
s, ox, oy = 8.6, 14, 184
c = Cizim(250, 208)
bx_ = ox + 20 * s
c.cizgi(ox - 6, oy, bx_ + 40, oy)
c.dik(bx_, oy - 10 * s, 26, 10 * s)
c.cizgi(bx_, oy - 10 * s, bx_, oy - 20 * s, KIRMIZI, 2.4)
c.cizgi(ox, oy, bx_, oy - 10 * s, MAVI, 1.4, True)
c.cizgi(ox, oy, bx_, oy - 20 * s, MAVI, 1.4, True)
t1, t2 = degrees(atan(10 / 20)), degrees(atan(20 / 20))
yay(c.g, ox, oy, 48, t1, t2)
px, py = kutup(ox, oy, 66, (t1 + t2) / 2); c.yazi(px, py + 4, 'θ', 13, TURUNCU)
c.yazi((ox + bx_) / 2, oy + 17, '20 m', 12)
c.yazi(bx_ + 32, oy - 5 * s + 4, '10 m', 12, hiza='start')
c.yazi(bx_ + 32, oy - 15 * s + 4, '10 m', 12, hiza='start')
c.yazi(bx_ - 8, oy - 20 * s + 1, 'anten', 11, KIRMIZI, 'end')
T.soru('Yerdeki bir noktadan 20 m uzaktaki 10 m yüksekliğindeki binanın çatısında 10 m uzunluğunda dik bir anten vardır.',
       [(k_(1, 3), 1 / 3), (k_(1, 2), .5), (k_(2, 3), 2 / 3), (k_(3, 4), .75), ('1', 1)],
       dogru=tan(atan(20 / 20) - atan(10 / 20)),
       cozum=f"tan θ = {k_('1 − 1/2', '1 + 1 · 1/2')} = {k_(1, 3)}.", sekil=c.svg(),
       sor='Antenin bu noktadan görüldüğü açı θ olduğuna göre tan θ kaçtır?')

# 18: kare, iki kenarın orta noktası
s, ox, oy = 40, 22, 188
c = Cizim(204, 208)
c.dik(ox, oy - 4 * s, 4 * s, 4 * s)
E = (ox + 4 * s, oy - 2 * s)
F = (ox + 2 * s, oy - 4 * s)
c.cizgi(ox, oy, *E)
c.cizgi(ox, oy, *F)
for yy in (oy - s, oy - 3 * s):
    c.cizgi(E[0] - 5, yy, E[0] + 5, yy, TURUNCU, 1.8)
for xx in (ox + s, ox + 3 * s):
    c.cizgi(xx, F[1] - 5, xx, F[1] + 5, TURUNCU, 1.8)
t1, t2 = degrees(atan(.5)), degrees(atan(2))
yay(c.g, ox, oy, 56, t1, t2)
px, py = kutup(ox, oy, 76, (t1 + t2) / 2); c.yazi(px, py + 4, 'θ', 13, TURUNCU)
for x_, y_, m in ((ox - 10, oy + 13, 'A'), (ox + 4 * s + 10, oy + 13, 'B'), (ox + 4 * s + 10, oy - 4 * s - 3, 'C'),
                  (ox - 10, oy - 4 * s - 3, 'D'), (E[0] + 15, E[1] + 5, 'E'), (F[0], F[1] - 10, 'F')):
    c.yazi(x_, y_, m)
T.soru('ABCD karesinde E noktası [BC] kenarının, F noktası [CD] kenarının orta noktasıdır ve m(EAF) = θ’dır.',
       [(k_(3, 5), .6), (k_(3, 4), .75), (k_(4, 5), .8), ('1', 1), (k_(4, 3), 4 / 3)],
       dogru=tan(atan2(4, 2) - atan2(2, 4)),
       cozum=f"m(BAE) = m(DAF) = α ve tan α = {k_(1, 2)}; θ = 90° − 2α, tan θ = cot 2α = {k_('1 − 1/4', '2 · 1/2')} = {k_(3, 4)}.",
       sekil=c.svg(), sor='Buna göre tan θ kaçtır?')

# 19: a sin x + b cos x grafiği
a0, b0 = 4, 3
f = lambda t: a0 * sin(t) + b0 * cos(t)
g = Graf(-.6, 6.6, -5.6, 6, 32, 15)
g.cizgi_px(g.X(0), g.Y(5), g.X(6.5), g.Y(5), GRI, 1, True)
g.egri(f, 0, 2 * pi)
g.nokta(0, 3)
g.isaret_y(5); g.isaret_y(-5)
g.cizgi_px(g.X(0) - 3.5, g.Y(3), g.X(0), g.Y(3), '#222', 1.2)
g.yazi(0, 3, '3', '#222', 12, 'end', dx=-12, dy=4.5)
g.isaret_x(pi, 'π'); g.isaret_x(2 * pi, '2π')
assert es(max(f(i / 100000) for i in range(628319)).__round__(6), 5)
T.soru('Grafik, a ve b pozitif gerçek sayılar olmak üzere f(x) = a sin x + b cos x fonksiyonunun [0, 2π] aralığındaki grafiğidir. '
       'Fonksiyonun en büyük değeri 5, en küçük değeri −5’tir.',
       [(str(d), d) for d in (3, 5, 6, 7, 8)], dogru=round(f(pi / 2) + f(0)),
       cozum=f"b = f(0) = 3; {kok('a² + 9')} = 5 → a = 4; a + b = 7.", sekil=g.svg(), sor='Buna göre a + b kaçtır?')
# 20
f = lambda t: sin(t) + R3 * cos(t)
T.soru(f"f(x) = sin x + {kok(3)} cos x fonksiyonunun grafiği, y = 2 sin x grafiği x ekseni boyunca nasıl ötelenerek elde edilir?",
       [(m, all(es(f(t), 2 * sin(t + k)) for t in (0, .4, 1.3, 2.9))) for m, k in
        ((f"Sola {k_('π', 3)} birim", pi / 3), (f"Sağa {k_('π', 3)} birim", -pi / 3), (f"Sola {k_('π', 6)} birim", pi / 6),
         (f"Sağa {k_('π', 6)} birim", -pi / 6), (f"Sola {k_('π', 2)} birim", pi / 2))],
       dogru=True, cozum=f"f(x) = 2 sin(x + {k_('π', 3)}): grafik {k_('π', 3)} birim sola ötelenir.")
# 21
dg = [6 * sin(i / 100000) + 8 * cos(i / 100000) + 3 for i in range(628320)]
T.soru('f(x) = 6 sin x + 8 cos x + 3 fonksiyonunun en büyük değeri ile en küçük değerinin çarpımı kaçtır?',
       [('−91', -91), ('−49', -49), ('91', 91), ('100', 100), ('169', 169)],
       dogru=round(max(dg) * min(dg), 4), cozum=f"R = {kok('36 + 64')} = 10; değerler 13 ve −7, çarpım −91.")

# 22: 2 sin x = 1
g = Graf(-.6, 7.1, -2.4, 2.8, 32, 28)
g.egri(lambda t: 2 * sin(t), 0, 2 * pi)
g.parca((0, 1), (2 * pi, 1), TURUNCU, 1.8)
g.isaret_y(2); g.isaret_y(-2)
for xx, m, kay in ((pi, 'π', -.3), (2 * pi, '2π', .2)):
    g.cizgi_px(g.X(xx), g.Y(0) - 3.5, g.X(xx), g.Y(0) + 3.5, '#222', 1.2)
    g.yazi(xx + kay, 0, m, '#222', 12, dy=16)
g.yazi(3.8, 1, 'y = 1', TURUNCU, 12, dy=-8)
g.yazi(4.5, 2.2, 'y = 2 sin x', MAVI, 12)
kk = kokler(lambda t: 2 * sin(t) - 1, 0, 2 * pi)
assert len(kk) == 2
T.soru('Aşağıda y = 2 sin x eğrisi ile y = 1 doğrusu [0, 2π] aralığında çizilmiştir.',
       [(k_('π', 6), pi / 6), (k_('π', 3), pi / 3), (k_('π', 2), pi / 2), (k_('5π', 6), 5 * pi / 6), ('π', pi)],
       dogru=sum(kk), cozum=f"Kökler {k_('π', 6)} ve {k_('5π', 6)}; toplam π.", sekil=g.svg(),
       sor='Buna göre 2 sin x = 1 denkleminin bu aralıktaki köklerinin toplamı kaçtır?')
# 23
kk = kokler(lambda t: sin(t) - R3 * cos(t), 0, 2 * pi)
assert len(kk) == 2
T.soru(f"tan x = {kok(3)} denkleminin [0, 2π) aralığındaki köklerinin toplamı kaçtır?",
       [('π', pi), (k_('4π', 3), 4 * pi / 3), (k_('5π', 3), 5 * pi / 3), ('2π', 2 * pi), (k_('7π', 3), 7 * pi / 3)],
       dogru=sum(kk), cozum=f"x = {k_('π', 3)} ve {k_('4π', 3)}; toplam {k_('5π', 3)}.")

# 24: birim çember
R, ox, oy = 72, 100, 92
c = Cizim(200, 184)
c.cizgi(ox - R - 16, oy, ox + R + 16, oy, '#222', 1.1); c.cizgi(ox, oy - R - 14, ox, oy + R + 14, '#222', 1.1)
c.daire(ox, oy, R)
Pp, Q = kutup(ox, oy, R, 40), kutup(ox, oy, R, 140)
c.cizgi(ox - R - 10, Pp[1], ox + R + 10, Pp[1], TURUNCU, 1.4, True)
for p in (Pp, Q):
    c.cizgi(ox, oy, *p, MAVI, 1.6)
    c.daire(*p, 3.6, dolgu=MAVI, renk=MAVI)
yay(c.g, ox, oy, 22, 0, 40, MAVI)
px, py = kutup(ox, oy, 43, 17); c.yazi(px, py + 4, '40°', 12)
c.yazi(Pp[0] + 9, Pp[1] - 8, 'P'); c.yazi(Q[0] - 9, Q[1] - 8, 'Q')
kk = [degrees(t) for t in kokler(lambda t: sin(t) - S(40), 0, 4 * pi)]
assert len(kk) == 4
T.soru('Birim çemberde P noktası 40°’lik açıya karşılık gelmektedir. P’den geçen yatay doğru çemberi Q noktasında da kesmektedir.',
       [(f'{d}°', d) for d in (360, 540, 720, 1080, 1440)], dogru=round(sum(kk), 6),
       cozum='Kökler 40°, 140°, 400°, 500°; toplam 1080°.', sekil=c.svg(),
       sor='Buna göre sin x = sin 40° denkleminin [0°, 720°) aralığındaki köklerinin toplamı kaç derecedir?')

# 25: sin x = cos x
g = Graf(-.6, 7.1, -1.4, 1.75, 32, 46)
g.egri(sin, 0, 2 * pi)
g.egri(cos, 0, 2 * pi, TURUNCU)
g.isaret_y(1); g.isaret_y(-1)
for xx, m, kay in ((pi, 'π', -.3), (2 * pi, '2π', .2)):
    g.cizgi_px(g.X(xx), g.Y(0) - 3.5, g.X(xx), g.Y(0) + 3.5, '#222', 1.2)
    g.yazi(xx + kay, 0, m, '#222', 12, dy=16)
g.yazi(1.9, 1.3, 'y = sin x', MAVI, 12)
g.yazi(5.5, 1.3, 'y = cos x', TURUNCU, 12)
kk = kokler(lambda t: sin(t) - cos(t), 0, 2 * pi)
assert len(kk) == 2
T.soru('Aşağıda y = sin x ve y = cos x fonksiyonlarının [0, 2π] aralığındaki grafikleri verilmiştir.',
       [(k_('π', 2), pi / 2), ('π', pi), (k_('3π', 2), 3 * pi / 2), ('2π', 2 * pi), (k_('5π', 2), 5 * pi / 2)],
       dogru=sum(kk), cozum=f"tan x = 1 → x = {k_('π', 4)}, {k_('5π', 4)}; toplam {k_('3π', 2)}.", sekil=g.svg(),
       sor='Buna göre kesişim noktalarının apsisleri toplamı kaçtır?')
# 26
kk = kokler(lambda t: sin(2 * t) - cos(t), 0, pi, sag=True)
T.soru('sin 2x = cos x denkleminin [0, π] aralığında kaç kökü vardır?',
       [(str(d), d) for d in (2, 3, 4, 5, 6)], dogru=len(kk),
       cozum=f"cos x (2 sin x − 1) = 0 → x = {k_('π', 6)}, {k_('π', 2)}, {k_('5π', 6)}.")
# 27
kk = kokler(lambda t: 2 * cos(t) ** 2 - 3 * cos(t) + 1, 0, 2 * pi - 1e-3)  # 2π aralıkta değil (çift katlı kök)
assert es(kk[0], 0) and len(kk) == 3
T.soru('2 cos² x − 3 cos x + 1 = 0 denkleminin [0, 2π) aralığında kaç kökü vardır?',
       [(str(d), d) for d in (0, 1, 2, 3, 4)], dogru=len(kk),
       cozum=f"(2 cos x − 1)(cos x − 1) = 0 → x = 0, {k_('π', 3)}, {k_('5π', 3)}.")
# 28
say = [len(kokler(lambda t, k=k: sin(t) - k, 0, 2 * pi)) for k in (1, .5, 0)]
assert say == [1, 2, 2]
dogrular = {i for i, (v, n) in enumerate(zip(say, (1, 2, 3)), 1) if v == n}
T.soru('sin x = k denkleminin [0, 2π) aralığındaki kök sayısı ile ilgili aşağıdakiler veriliyor.' +
       onculler('k = 1 ise 1 kök vardır.', f"k = {k_(1, 2)} ise 2 kök vardır.", 'k = 0 ise 3 kök vardır.'),
       [(a, s == dogrular) for a, s in (('I ve II', {1, 2}), ('Yalnız I', {1}), ('I ve III', {1, 3}),
                                        ('II ve III', {2, 3}), ('I, II ve III', {1, 2, 3}))],
       dogru=True, cozum='k = 0 için kökler 0 ve π’dir (2π aralığa dâhil değildir).', sor='Bu ifadelerden hangileri doğrudur?')
# 29
kk = kokler(lambda t: sin(3 * t) - sin(t), 0, pi, sag=True)
T.soru('sin 3x = sin x denkleminin [0, π] aralığında kaç kökü vardır?',
       [(str(d), d) for d in (2, 3, 4, 5, 6)], dogru=len(kk),
       cozum=f"2 cos 2x · sin x = 0 → x = 0, {k_('π', 4)}, {k_('3π', 4)}, π.")
# 30
kk = kokler(lambda t: R3 * sin(t) + cos(t) - 1, 0, 2 * pi - 1e-6)
assert len(kk) == 2
T.soru(f"{kok(3)} sin x + cos x = 1 denkleminin [0, 2π) aralığındaki köklerinin toplamı kaçtır?",
       [(k_('π', 6), pi / 6), (k_('π', 3), pi / 3), (k_('π', 2), pi / 2), (k_('7π', 12), 7 * pi / 12), (k_('2π', 3), 2 * pi / 3)],
       dogru=sum(kk),
       cozum=f"2 sin(x + {k_('π', 6)}) = 1 → x = 0, {k_('2π', 3)}.")

# başlıkta "– Test" tek başına alt satıra düşmesin (yalnız bu testin h1'i)
_html = T.html
T.html = lambda: _html().replace(' Denklemler – Test</h1>', ' <span style="white-space:nowrap">Denklemler – Test</span></h1>')
T.yaz(D)
