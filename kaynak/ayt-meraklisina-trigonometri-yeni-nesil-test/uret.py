"""AYT Meraklısına Trigonometri – Test (10 soru). Kullanım: python3 uret.py -> test.html"""
import os, sys
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.dont_write_bytecode = True
from ayt_test import *
from math import sin, cos, tan, atan, asin, acos, sqrt, pi, radians, degrees, hypot, atan2

T = Test('ayt-meraklisina-trigonometri-yeni-nesil-test', 'Meraklısına Trigonometri',
         ['Çok adımlı sorular', 'Birim çember', 'Teoremler', 'Formüller', 'Denklemler', 'Modelleme'], sure=30)


def v(*a):
    return ', '.join(a)


def aci(p, q, r):
    """q köşesindeki açı (derece)."""
    a, b = (p[0] - q[0], p[1] - q[1]), (r[0] - q[0], r[1] - q[1])
    return degrees(acos((a[0] * b[0] + a[1] * b[1]) / hypot(*a) / hypot(*b)))


def yay(c, o, r, a1, a2, renk=TURUNCU):
    """o merkezli, a1→a2 (derece, saat yönü tersine) yayı."""
    p = lambda a: (o[0] + r * cos(radians(a)), o[1] - r * sin(radians(a)))
    (x1, y1), (x2, y2) = p(a1), p(a2)
    c.yol(f'M{x1:.2f} {y1:.2f}A{r} {r} 0 0 0 {x2:.2f} {y2:.2f}', renk=renk, k=1.5)


def kutup(o, r, a):
    return o[0] + r * cos(radians(a)), o[1] - r * sin(radians(a))


# 1) Gözlem açıları
d = 40 / (1 / tan(radians(30)) - 1)          # B ile bina arası; h = d
h = d * tan(radians(45))
assert yakin(h / (40 + d), tan(radians(30)))
s = 1.9
c = Cizim(260, 140)
yer = 118
A, B, E = (22, yer), (22 + 40 * s, yer), (22 + (40 + d) * s, yer)
F = (E[0], yer - h * s)
c.dik(F[0], F[1], 22, h * s)
c.cizgi(6, yer, 254, yer, KOYU, 1.4)
c.cizgi(*A, *F, MAVI, 1.5, True)
c.cizgi(*B, *F, TURUNCU, 1.5, True)
yay(c, A, 30, 0, 30, MAVI); yay(c, B, 22, 0, 45)
c.yazi(A[0] + 47, yer - 6, '30°', 11, MAVI)
c.yazi(B[0] + 36, yer - 7, '45°', 11, TURUNCU)
c.yazi(A[0], yer + 17, 'A'); c.yazi(B[0], yer + 17, 'B'); c.yazi((A[0] + B[0]) / 2, yer + 17, '40 m', 12)
c.yazi(F[0] + 33, yer - h * s / 2, 'h', 14, TURUNCU)
T.soru('Düz bir arazide A noktasındaki bir gözlemci bir binanın tepesini 30°’lik açıyla görmektedir. Gözlemci '
       'binaya doğru 40 m yürüyüp B noktasına geldiğinde tepeyi 45°’lik açıyla görmektedir.',
       [('20(√3 − 1)', 20 * (sqrt(3) - 1)), ('40(√3 − 1)', 40 * (sqrt(3) - 1)), ('20√3', 20 * sqrt(3)),
        ('20(√3 + 1)', 20 * (sqrt(3) + 1)), ('40√3', 40 * sqrt(3))],
       dogru=h,
       cozum='45°’den B’nin binaya uzaklığı da h olur. tan 30° = h/(h + 40) → h√3 = h + 40 → h = 40/(√3 − 1) = 20(√3 + 1).',
       sekil=c.svg(), sor='Göz yüksekliği ihmal edildiğine göre binanın yüksekliği kaç metredir?')

# 2) Sinüs kareleri
top_ = sum(sin(radians(k)) ** 2 for k in range(1, 90))
T.soru(f'<p>Aşağıdaki toplamın değeri kaçtır?</p><p class="mb">sin²1° + sin²2° + sin²3° + … + sin²89°</p>',
       [('44', 44), (kesir(89, 2), 89 / 2), ('45', 45), ('89', 89), ('90', 90)],
       dogru=top_,
       cozum='sin²k° + sin²(90 − k)° = 1. Böyle 44 çift vardır, ortada sin²45° = 1/2 kalır: 44 + 1/2 = 89/2.')

# 3) Kirişler dörtgeni
AB, BC, CD, B_ = 8, 5, 5, 60
AC = sqrt(AB ** 2 + BC ** 2 - 2 * AB * BC * cos(radians(B_)))
# |AD| = x: AC² = CD² + x² − 2·CD·x·cos 120°
k = -2 * CD * cos(radians(180 - B_))
AD = (-k + sqrt(k * k - 4 * (CD ** 2 - AC ** 2))) / 2
R = AC / (2 * sin(radians(B_)))
yaylar = [2 * degrees(asin(x / (2 * R))) for x in (AB, BC, CD, AD)]
yaylar[0] = 360 - sum(yaylar[1:])
assert yakin(2 * R * sin(radians(yaylar[0] / 2)), AB)
c = Cizim(220, 172)
O, r = (110, 86), 68
a0 = 270 - yaylar[0] / 2                    # AB altta yatay
acilar = [a0, a0 + yaylar[0], a0 + yaylar[0] + yaylar[1], a0 + sum(yaylar[:3])]
P = [kutup(O, r, a) for a in acilar]
olc = r / R
for i, uz in enumerate((AB, BC, CD, AD)):
    assert yakin(hypot(P[i][0] - P[(i + 1) % 4][0], P[i][1] - P[(i + 1) % 4][1]) / olc, uz)
assert yakin(aci(P[0], P[1], P[2]), 60)
c.daire(*O, r, renk=GRI, k=1.2)
c.cokgen(P)
for ad, a in zip('ABCD', acilar):
    x, y = kutup(O, r + 12, a); c.yazi(x, y + 5, ad, 14)
u = lambda i: atan2(P[1][1] - P[i][1], P[i][0] - P[1][0])
a1, a2 = sorted((degrees(u(0)) % 360, degrees(u(2)) % 360))
yay(c, P[1], 18, a1, a2)
x, y = kutup(P[1], 33, (a1 + a2) / 2); c.yazi(x, y + 4, '60°', 11, TURUNCU)
for i, m in enumerate(('8', '5', '5', '?')):
    mx, my = (P[i][0] + P[(i + 1) % 4][0]) / 2, (P[i][1] + P[(i + 1) % 4][1]) / 2
    nx, ny = O[0] - mx, O[1] - my
    if i == 0:
        c.yazi(mx, my - 7, m, 13)
    else:
        n = hypot(nx, ny); c.yazi(mx + 12 * nx / n, my + 12 * ny / n + 5, m, 13, TURUNCU if m == '?' else LACIVERT)
T.soru('ABCD kirişler dörtgeninde |AB| = 8 cm, |BC| = |CD| = 5 cm ve m(ABC) = 60°’dir.',
       [('3', 3), ('5', 5), ('6', 6), ('7', 7), ('8', 8)],
       dogru=AD,
       cozum='|AC|² = 64 + 25 − 40 = 49. m(ADC) = 120° → 49 = 25 + x² + 5x → (x − 3)(x + 8) = 0 → x = 3.',
       sekil=c.svg(), sor='Buna göre |AD| kaç cm’dir?')

# 4) Kare içinde açı
pA, pE, pF = (0, 0), (2, 1), (1, 2)
cos_t = cos(radians(aci(pE, pA, pF)))
s = 62
c = Cizim(200, 166)
K = lambda x, y: (38 + x * s, 147 - y * s)
kare = [K(0, 0), K(2, 0), K(2, 2), K(0, 2)]
c.cokgen(kare, ACIK)
c.cokgen([K(*pA), K(*pE), K(*pF)])
for x, y, dikey in ((2, .5, False), (2, 1.5, False), (.5, 2, True), (1.5, 2, True)):
    px, py = K(x, y)
    if dikey:
        c.cizgi(px, py - 5, px, py + 5, LACIVERT, 1.4)
    else:
        c.cizgi(px - 5, py, px + 5, py, LACIVERT, 1.4)
yay(c, K(0, 0), 26, degrees(atan(.5)), degrees(atan(2)))
x, y = kutup(K(0, 0), 41, 45); c.yazi(x, y + 4, 'θ', 14, TURUNCU)
for ad, (x, y), dx, dy in (('A', K(0, 0), -13, 13), ('B', K(2, 0), 13, 13), ('C', K(2, 2), 13, -2),
                            ('D', K(0, 2), -13, -2), ('E', K(2, 1), 16, 5), ('F', K(1, 2), 0, -9)):
    c.yazi(x + dx, y + dy, ad, 14)
T.soru('ABCD bir kare, E noktası [BC] kenarının, F noktası [CD] kenarının orta noktasıdır. m(EAF) = θ’dır.',
       [(kesir(1, 2), 1 / 2), (kesir(3, 5), 3 / 5), (kesir(2, 3), 2 / 3), (kesir(3, 4), 3 / 4), (kesir(4, 5), 4 / 5)],
       dogru=cos_t,
       cozum='Kenar 2 alınırsa |AE| = |AF| = √5, |EF| = √2. Kosinüs teoremi: 2 = 5 + 5 − 10 cos θ → cos θ = 4/5.',
       sekil=c.svg(), sor='Buna göre cos θ kaçtır?')

# 5) Açıortay uzunluğu
b1, c1 = 6, 10
# alan(ABC) = alan(ABD) + alan(ADC)
AD = b1 * c1 * sin(radians(120)) / ((b1 + c1) * sin(radians(60)))
s = 17
c = Cizim(300, 122)
pA = (108, 102)
pB, pC = kutup(pA, b1 * s, 150), kutup(pA, c1 * s, 30)
pD = kutup(pA, AD * s, 90)
assert yakin((pD[0] - pB[0]) * (pC[1] - pB[1]), (pD[1] - pB[1]) * (pC[0] - pB[0]), 1e-6), 'D, BC üzerinde'
c.cokgen([pA, pB, pC])
c.cizgi(*pA, *pD, TURUNCU, 2)
yay(c, pA, 18, 30, 90); yay(c, pA, 22, 90, 150)
for a in (60, 120):
    x, y = kutup(pA, 36, a); c.yazi(x, y + 4, '60°', 10.5, TURUNCU)
c.yazi(pA[0], pA[1] + 16, 'A', 14); c.yazi(pB[0] - 11, pB[1] + 3, 'B', 14)
c.yazi(pC[0] + 11, pC[1] + 3, 'C', 14); c.yazi(pD[0], pD[1] - 9, 'D', 14)
x, y = (pA[0] + pB[0]) / 2, (pA[1] + pB[1]) / 2; c.yazi(x - 8, y + 14, '6', 13)
x, y = (pA[0] + pC[0]) / 2, (pA[1] + pC[1]) / 2; c.yazi(x + 10, y + 16, '10', 13)
T.soru('ABC üçgeninde |AB| = 6 cm, |AC| = 10 cm ve m(BAC) = 120°’dir. [AD] açıortay ve D ∈ [BC]’dir.',
       [('3', 3), (kesir(15, 4), 15 / 4), ('4', 4), ('5', 5), (kesir(15, 2), 15 / 2)],
       dogru=AD,
       cozum='Alan(ABC) = Alan(ABD) + Alan(ADC): 60 · sin 120° = (6x + 10x) · sin 60° → x = 15/4.',
       sekil=c.svg(), sor='Buna göre |AD| kaç cm’dir?')

# 6) Kaleyi görme açısı
yakinD, genislik, x0 = 5, 7, 12
tan_t = tan(atan((yakinD + genislik) / x0) - atan(yakinD / x0))
s = 13
c = Cizim(262, 196)
H = (62, 170)
P = (H[0] + x0 * s, H[1])
Y, U = (H[0], H[1] - yakinD * s), (H[0], H[1] - (yakinD + genislik) * s)
c.cizgi(H[0], 4, H[0], 186, KOYU, 1.4)
c.dik(H[0] - 14, U[1], 14, genislik * s)
c.cizgi(*H, *P, GRI, 1.4, True)
c.cizgi(*P, *Y, MAVI, 1.6); c.cizgi(*P, *U, MAVI, 1.6)
c.yol(f'M{H[0]} {H[1]-9}h9v9', k=1.2)
for q in (H, Y, U, P):
    c.daire(*q, 2.8, LACIVERT)
a1, a2 = 180 - degrees(atan(12 / 12)), 180 - degrees(atan(5 / 12))
yay(c, P, 44, a1, a2)
x, y = kutup(P, 60, (a1 + a2) / 2); c.yazi(x, y + 4, 'θ', 14, TURUNCU)
c.yazi(H[0] - 34, (U[1] + Y[1]) / 2 + 4, '7 m', 12)
c.yazi(H[0] - 20, (Y[1] + H[1]) / 2 + 4, '5 m', 12)
c.yazi((H[0] + P[0]) / 2, H[1] + 17, '12 m', 12)
c.yazi(H[0] - 13, H[1] + 5, 'H', 13)
c.yazi(P[0] + 14, P[1] + 5, 'F', 13)
c.yazi(H[0] + 30, U[1] - 2, 'kale', 12)
T.soru('Şekilde F noktasındaki futbolcunun kale çizgisinin uzantısına uzaklığı |FH| = 12 m’dir. Kale genişliği 7 m, '
       'yakın direğin H noktasına uzaklığı 5 m’dir. Futbolcu kaleyi θ açısıyla görmektedir.',
       [(kesir(7, 17), 7 / 17), (kesir(5, 12), 5 / 12), (kesir(1, 2), 1 / 2), (kesir(7, 12), 7 / 12),
        (kesir(12, 17), 12 / 17)],
       dogru=tan_t,
       cozum='Uzak direk için tan α = 12/12 = 1, yakın direk için tan β = 5/12. tan(α − β) = (7/12) / (17/12) = 7/17.',
       sekil=c.svg(), sor='Buna göre tan θ kaçtır?')

# 7) Dönme dolap grafiği
f = lambda t: 30 - 25 * cos(pi * t / 10)
assert yakin(f(0), 5) and yakin(f(10), 55) and yakin(f(20), 5)
N = 200000
sure = sum(f(20 * (i + .5) / N) >= 42.5 for i in range(N)) * 20 / N
sure = round(sure * 3, 2) / 3
g = Graf(0, 21, 0, 64, 10, 2.4, pay=44)
g.parca((0, 42.5), (20, 42.5), TURUNCU, 1.4, True)
g.parca((0, 55), (10, 55), GRI, 1, True)
g.egri(f, 0, 20)
for t in (5, 10, 15, 20):
    g.isaret_x(t)
for y, ad in ((5, '5'), (42.5, '42,5'), (55, '55')):
    g.isaret_y(y, ad)
g.yazi(0, 64, 'h (m)', KOYU, 12, 'start', dx=10, dy=-6)
g.yazi(21, 0, 't (dk)', KOYU, 12, 'start', dx=2, dy=-9)
G = g.svg().replace('>x</text>', '></text>').replace('>y</text>', '></text>')
G = G.replace(f'viewBox="0 0 {g.w:g} {g.h:g}" width="{g.w:g}"', f'viewBox="0 0 {g.w+6:g} {g.h:g}" width="{g.w+6:g}"')
T.soru('Bir dönme dolapta alttaki kabine binen yolcunun yerden yüksekliğinin zamana göre değişimi, '
       'h(t) = a + b · cos(ct) biçimindeki fonksiyonun bir periyotluk grafiğiyle verilmiştir.',
       [('5 dk', 5), ('6 dk', 6), ('6 dk 40 sn', 20 / 3), ('7 dk 30 sn', 15 / 2), ('10 dk', 10)],
       dogru=sure,
       cozum='h = 30 − 25 cos(πt/10). h ≥ 42,5 → cos(πt/10) ≤ −1/2 → 20/3 ≤ t ≤ 40/3; süre 20/3 dk.',
       sekil=G, sor='Buna göre yolcu bu tur boyunca yerden en az 42,5 m yükseklikte toplam ne kadar süre kalır?')

# 8) Kök sayısı
g8 = lambda x: sin(3 * x) - sin(x)
M = 7200            # π/4'ün katları tam ızgara noktası
kok_say = sum(abs(g8(2 * pi * i / M)) < 1e-9 for i in range(M + 1))
T.soru('sin 3x = sin x denkleminin [0, 2π] aralığında kaç farklı kökü vardır?',
       [('3', 3), ('4', 4), ('5', 5), ('6', 6), ('7', 7)],
       dogru=kok_say,
       cozum='sin 3x − sin x = 2 cos 2x · sin x = 0. sin x = 0: 0, π, 2π; cos 2x = 0: π/4, 3π/4, 5π/4, 7π/4. Toplam 7.')

# 9) En büyük değer
f9 = lambda x: sin(x) + cos(x) + sin(x) * cos(x)
enb = max(f9(2 * pi * i / 80000) for i in range(80000))
assert yakin(enb, sqrt(2) + .5, 1e-8)
T.soru('f(x) = sin x + cos x + sin x · cos x fonksiyonunun alabileceği en büyük değer kaçtır?',
       [('√2', sqrt(2)), (kesir(3, 2), 1.5), ('√2 + ' + kesir(1, 2), sqrt(2) + .5), ('2', 2), ('√2 + 1', sqrt(2) + 1)],
       dogru=enb,
       cozum='t = sin x + cos x ∈ [−√2, √2], f = t + (t² − 1)/2. t &gt; −1 için artan; t = √2 için √2 + 1/2.')

# 10) Öncüller
F4 = lambda x: sin(x) ** 4 + cos(x) ** 4
ornekler = [i * .0137 for i in range(1000)]
periyot = lambda p: all(yakin(F4(x + p), F4(x), 1e-9) for x in ornekler)
dogrular = set()
if periyot(pi / 2) and not any(periyot(pi / 2 / n) for n in range(2, 13)):
    dogrular.add(1)
if yakin(min(F4(pi * i / 8000) for i in range(8001)), .5, 1e-9):
    dogrular.add(2)
M = 8000            # π/8'in katları tam ızgara noktası
if sum(abs(F4(pi * i / M) - .75) < 1e-9 for i in range(M + 1)) == 2:
    dogrular.add(3)
T.soru('<p>f(x) = sin⁴x + cos⁴x fonksiyonu ile ilgili</p>'
       + onculler('Esas periyodu ' + kesir('π', 2) + '’dir.', 'En küçük değeri ' + kesir(1, 2) + '’dir.',
                  'f(x) = ' + kesir(3, 4) + ' denkleminin [0, π] aralığında 2 kökü vardır.')
       + '<p>ifadelerinden hangileri doğrudur?</p>',
       [(n, set(k) == dogrular) for n, k in (('Yalnız I', {1}), ('Yalnız II', {2}), ('I ve III', {1, 3}),
                                             ('I ve II', {1, 2}), ('II ve III', {2, 3}))],
       dogru=True,
       cozum='f = 1 − ½ sin²2x = ¾ + ¼ cos 4x: periyot π/2, en küçük ½. f = ¾ → cos 4x = 0, [0, π]’de 4 kök.')

T.yaz(D)
