"""AYT Trigonometri 2 testi (30 soru). Kullanım: python3 uret.py  ->  test.html"""
import os, sys
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak')); sys.dont_write_bytecode = True
from ayt_test import *
from math import sin, cos, tan, asin, acos, atan, pi, sqrt, hypot, atan2, radians as rad, degrees as deg

T = Test('ayt-trigonometri-2-fonksiyonlar-ve-ucgende-trigonometri-yeni-nesil-test',
         'Trigonometri 2: Fonksiyonlar ve Üçgende Trigonometri',
         ['Periyot', 'Grafikler', 'En büyük–en küçük değer', 'Ters trigonometri',
          'Sinüs ve kosinüs teoremleri', 'Alan'], sure=50)

R2, R3, R6 = sqrt(2), sqrt(3), sqrt(6)


def S(*degerler, f=str):
    """Sayısal şıklar."""
    return [(f(d).replace('-', '−'), d) for d in degerler]


def D_(d):
    return [(f'{x}°', x) for x in d]


def ornekle(f, a, b, n=200000):
    v = [f(a + (b - a) * i / n) for i in range(n + 1)]
    return min(v), max(v)


def esas_periyot(f, adaylar):
    xs = [.13, .71, 1.37, 2.9, 4.4]
    return min(p for p in adaylar if all(abs(f(x + p) - f(x)) < 1e-7 for x in xs))


ADAY = [k * pi / 12 for k in range(1, 145)]


def aci(a, b, c):
    """Kenarları verilen üçgende a karşısındaki açı (derece)."""
    return deg(acos((b * b + c * c - a * a) / (2 * b * c)))


def uzak(p, q):
    return hypot(p[0] - q[0], p[1] - q[1])


# ---------------- üçgen / çokgen çizimi (ölçekli) ----------------
class Sekil:
    """Matematik koordinatlarındaki noktaları eşit ölçekle piksele taşır."""

    def __init__(self, noktalar, gen, pay=28, ek=()):
        xs = [p[0] for p in list(noktalar) + list(ek)]
        ys = [p[1] for p in list(noktalar) + list(ek)]
        self.k = (gen - 2 * pay) / (max(xs) - min(xs))
        self.x0, self.y1, self.pay = min(xs), max(ys), pay
        self.c = Cizim(gen, round((max(ys) - min(ys)) * self.k + 2 * pay))

    def P(self, p):
        return (round(self.pay + (p[0] - self.x0) * self.k, 2), round(self.pay + (self.y1 - p[1]) * self.k, 2))

    def cokgen(self, *p, dolgu=DOLGU):
        self.c.cokgen([self.P(x) for x in p], dolgu)

    def cizgi(self, p, q, kesik=False, renk=LACIVERT, k=1.6):
        self.c.cizgi(*self.P(p), *self.P(q), renk, k, kesik)

    def ad(self, p, m, dx, dy):
        x, y = self.P(p)
        self.c.yazi(x + dx, y + dy + 4.5, m)

    def kenar(self, p, q, m, ic, d=13, renk=LACIVERT):
        """[pq] ortasının dışına (ic noktasından uzağa) yazı."""
        a, b, i = self.P(p), self.P(q), self.P(ic)
        mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
        nx, ny = -(b[1] - a[1]), b[0] - a[0]
        L = hypot(nx, ny)
        nx, ny = nx / L, ny / L
        if (mx - i[0]) * nx + (my - i[1]) * ny < 0:
            nx, ny = -nx, -ny
        hiza = 'start' if nx > .45 else 'end' if nx < -.45 else 'middle'
        dd = d if hiza == 'middle' else 7
        self.c.yazi(mx + nx * dd, my + ny * dd + 4.5, m, 12.5, renk, hiza)

    def yay(self, o, p, q, m, r=18, ry=34, renk=TURUNCU):
        O, A, B = self.P(o), self.P(p), self.P(q)

        def u(X, rr):
            L = uzak(O, X)
            return (O[0] + rr * (X[0] - O[0]) / L, O[1] + rr * (X[1] - O[1]) / L)
        a, b = u(A, r), u(B, r)
        s = 1 if (a[0] - O[0]) * (b[1] - O[1]) - (a[1] - O[1]) * (b[0] - O[0]) > 0 else 0
        self.c.yol(f'M{a[0]:.2f} {a[1]:.2f}A{r} {r} 0 0 {s} {b[0]:.2f} {b[1]:.2f}', renk=renk)
        v = [u(A, 1)[0] + u(B, 1)[0] - 2 * O[0], u(A, 1)[1] + u(B, 1)[1] - 2 * O[1]]
        L = hypot(*v)
        self.c.yazi(O[0] + ry * v[0] / L, O[1] + ry * v[1] / L + 4.5, m, 12, renk)

    def svg(self):
        return self.c.svg()


def kutupsal(r, a, o=(0, 0)):
    return (o[0] + r * cos(rad(a)), o[1] + r * sin(rad(a)))


# 1 — periyot oranı
p = esas_periyot(lambda x: sin(4 * x), ADAY)
q = esas_periyot(lambda x: tan(x / 2), ADAY)
T.soru(f'f(x) = sin 4x fonksiyonunun esas periyodu p, g(x) = tan {kesir("x", 2)} fonksiyonunun esas periyodu r’dir.',
       S(1, 2, 4, 8, 16), dogru=round(q / p, 9),
       cozum=f'p = {kesir("2π", 4)} = {kesir("π", 2)}, r = π : {kesir(1, 2)} = 2π → {kesir("r", "p")} = 4.',
       sor=f'Buna göre {kesir("r", "p")} kaçtır?')

# 2 — cos(arctan)
T.soru('cos(arctan ' + kesir(5, 12) + ') değeri kaçtır?',
       [(kesir(5, 13), 5 / 13), (kesir(5, 12), 5 / 12), (kesir(12, 17), 12 / 17), (kesir(12, 13), 12 / 13),
        (kesir(13, 12), 13 / 12)], dogru=cos(atan(5 / 12)),
       cozum='Dik kenarlar 5 (karşı) ve 12 (komşu) ise hipotenüs 13 → cos = 12/13.')

# 3 — ters trigonometri toplamı
v3 = asin(R3 / 2) + acos(-.5)
T.soru(f'arcsin {kesir("√3", 2)} + arccos(−{kesir(1, 2)}) toplamı kaçtır?',
       [('0', 0.0), (kesir('π', 3), pi / 3), (kesir('π', 2), pi / 2), (kesir('2π', 3), 2 * pi / 3), ('π', pi)],
       dogru=v3, cozum=f'{kesir("π", 3)} + {kesir("2π", 3)} = π (arccos’un görüntü kümesi [0, π]).')

# 4 — alan
A, B, C = kutupsal(8, 0), kutupsal(6, 30), (0, 0)
s = Sekil([A, B, C], 230)
s.cokgen(A, B, C); s.ad(C, 'C', -11, 4); s.ad(A, 'A', 11, 4); s.ad(B, 'B', 2, -11)
s.kenar(C, B, '6 m', A); s.kenar(C, A, '8 m', B)
s.yay(C, A, B, '30°', r=30, ry=50)
al4 = abs(A[0] * B[1] - A[1] * B[0]) / 2
T.soru('Şekildeki üçgen biçimindeki arsada |CB| = 6 m, |CA| = 8 m ve m(C) = 30°’dir.',
       [('12', 12), ('12√3', 12 * R3), ('24', 24), ('24√3', 24 * R3), ('48', 48)],
       dogru=al4, sekil=s.svg(), sor='Buna göre arsanın alanı kaç m²’dir?',
       cozum=f'Alan = {kesir(1, 2)} · 6 · 8 · sin 30° = 12 m².')

# 5 — grafik tanıma
f5 = lambda x: 3 * sin(2 * x)
g = Graf(-.45, 2 * pi + .9, -3.7, 3.9, 40, 21)
g.egri(f5, 0, 2 * pi)
g.isaret_y(3); g.isaret_y(-3)
g.kilavuz(pi / 4, 3)
g.isaret_x(pi / 4, 'π/4')
for x, ad in ((pi, 'π'), (2 * pi, '2π')):
    g.isaret_x(x, '')
    g.yazi(x, 0, ad, '#222', 12, 'start', dx=6, dy=16)
ad5 = [('y = 3 sin x', lambda x: 3 * sin(x)), ('y = 2 sin 3x', lambda x: 2 * sin(3 * x)),
       ('y = 3 cos 2x', lambda x: 3 * cos(2 * x)), ('y = −3 sin 2x', lambda x: -3 * sin(2 * x)),
       ('y = 3 sin 2x', lambda x: 3 * sin(2 * x))]
T.soru('Aşağıda bir fonksiyonun [0, 2π] aralığındaki grafiği verilmiştir.',
       [(a, all(abs(h(i / 7) - f5(i / 7)) < 1e-9 for i in range(44))) for a, h in ad5], dogru=True,
       sekil=g.svg(), sor='Bu grafik aşağıdaki fonksiyonlardan hangisine aittir?',
       cozum='Genlik 3, periyot π (b = 2), orijinden artarak başlıyor → y = 3 sin 2x.')

# 6 — paydada sinüs: görüntü kümesi
lo, hi = ornekle(lambda x: 6 / (2 + sin(x)), 0, 2 * pi)
T.soru(f'x gerçel sayı olmak üzere, f(x) = {kesir(6, "2 + sin x")} fonksiyonunun görüntü kümesinde kaç farklı '
       'tam sayı vardır?',
       S(4, 5, 6, 7, 8), dogru=sum(1 for k in range(-50, 51) if lo - 1e-6 <= k <= hi + 1e-6),
       cozum='1 ≤ 2 + sin x ≤ 3 → 2 ≤ f(x) ≤ 6 → 2, 3, 4, 5, 6 olmak üzere 5 tam sayı.')

# 7 — sinüs teoremi (45°, 60°)
b7 = 4 * R2
c7 = b7 * sin(rad(60)) / sin(rad(45))
a7 = b7 * sin(rad(75)) / sin(rad(45))
B, C = (0, 0), (a7, 0)
A = kutupsal(c7, 45)
assert abs(uzak(A, C) - b7) < 1e-9 and abs(aci(c7, a7, b7) - 60) < 1e-9
s = Sekil([A, B, C], 220)
s.cokgen(A, B, C); s.ad(A, 'A', 0, -11); s.ad(B, 'B', -11, 4); s.ad(C, 'C', 11, 4)
s.kenar(A, C, '4√2', B); s.kenar(A, B, '?', C)
s.yay(B, C, A, '45°', r=20, ry=37); s.yay(C, A, B, '60°', r=18, ry=34)
T.soru('Şekildeki ABC üçgeninde m(B) = 45°, m(C) = 60° ve |AC| = 4√2 cm’dir.',
       [('4', 4), (kesir('8√3', 3), 8 * R3 / 3), ('4√3', 4 * R3), ('8', 8), ('4√6', 4 * R6)], dogru=uzak(A, B),
       sekil=s.svg(), sor='Buna göre |AB| kaç cm’dir?',
       cozum=f'{kesir("|AB|", "sin 60°")} = {kesir("4√2", "sin 45°")} = 8 → |AB| = 4√3.')

# 8 — çevrel çember
O, r8 = (0, 0), 5
B, C, A = kutupsal(r8, 240), kutupsal(r8, 300), kutupsal(r8, 100)
assert abs(uzak(B, C) - 5) < 1e-9 and abs(aci(uzak(B, C), uzak(A, B), uzak(A, C)) - 30) < 1e-9
s = Sekil([A, B, C], 200, pay=22, ek=[(-r8, -r8), (r8, r8)])
s.c.daire(*s.P(O), r8 * s.k, renk=GRI)
s.cokgen(A, B, C); s.ad(A, 'A', -5, -11); s.ad(B, 'B', -10, 7); s.ad(C, 'C', 10, 7)
x, y = s.P(((B[0] + C[0]) / 2, B[1]))
s.c.yazi(x, y - 7, '5', 12.5); s.yay(A, B, C, '30°', r=36, ry=56)
T.soru('Köşeleri şekildeki çember üzerinde olan ABC üçgeninde m(A) = 30° ve |BC| = 5 cm’dir.',
       [('5', 5), ('5√2', 5 * R2), ('5√3', 5 * R3), ('10', 10), ('10√2', 10 * R2)],
       dogru=uzak(B, C) / (2 * sin(rad(30))), sekil=s.svg(), sor='Buna göre çemberin yarıçapı kaç cm’dir?',
       cozum=f'{kesir("|BC|", "sin A")} = 2R → 10 = 2R → R = 5.')

# 9 — periyodik tablo
deger = {0: 2, 1: 5, 2: -1, 3: 4, 4: 0, 5: 3}
f9 = lambda x: deger[x % 6]
T.soru('Gerçel sayılarda tanımlı ve esas periyodu 6 olan f fonksiyonunun bazı değerleri tabloda verilmiştir.',
       S(2, 3, 4, 5, 8), dogru=f9(50) + f9(-7), sekil=tablo(['x'] + list(deger), ['f(x)'] + [str(v).replace('-', '−') for v in deger.values()]),
       sor='Buna göre f(50) + f(−7) toplamı kaçtır?',
       cozum='f(50) = f(2) = −1 (50 = 8·6 + 2), f(−7) = f(5) = 3 → toplam 2.')

# 10 — kosinüs teoremi (120°)
C, A, B = (0, 0), (8, 0), kutupsal(7, 120)
s = Sekil([A, B, C], 230)
s.cokgen(A, B, C); s.ad(C, 'C', -4, 13); s.ad(A, 'A', 11, 4); s.ad(B, 'B', -8, -9)
s.kenar(C, B, '7 km', A); s.kenar(C, A, '8 km', B); s.kenar(A, B, '?', C)
s.yay(C, A, B, '120°', r=15, ry=31)
T.soru('Bir köyden çıkan iki düz yol arasındaki açı 120°’dir. A çiftliği bu yollardan birinde köye 8 km, '
       'B çiftliği diğerinde köye 7 km uzaklıktadır.',
       [('√57', sqrt(57)), ('√85', sqrt(85)), ('√113', sqrt(113)), ('11', 11), ('13', 13)],
       dogru=uzak(A, B), sekil=s.svg(), sor='Buna göre iki çiftlik arasındaki kuş uçuşu uzaklık kaç km’dir?',
       cozum='|AB|² = 49 + 64 − 2·7·8·cos 120° = 169 → 13 km.')

# 11 — en büyük açı
T.soru('Kenar uzunlukları 3 cm, 5 cm ve 7 cm olan üçgenin en büyük iç açısı kaç derecedir?',
       D_([60, 75, 90, 105, 120]), dogru=round(aci(7, 3, 5), 9),
       cozum=f'En uzun kenar 7: cos θ = {kesir("9 + 25 − 49", 30)} = −{kesir(1, 2)} → 120°.')

# 12 — grafikten periyot
h12 = lambda t: 4 + 2 * sin(pi * t / 6)
g = Graf(-.9, 10, -.9, 7.1, 24, 21)
g.egri(h12, 0, 9)
for y in (2, 4, 6):
    g.isaret_y(y)
g.kilavuz(3, 6); g.kilavuz(9, 2); g.parca((0, 6), (3, 6), GRI, 1, True); g.parca((0, 2), (9, 2), GRI, 1, True)
for x in (3, 6, 9):
    g.isaret_x(x)
g.yazi(5.6, 6, 'y = h(x)', MAVI, 12.5, 'start', dy=2)
assert esas_periyot(h12, range(1, 40)) == 12
T.soru('Bir limanda ölçüme başlandıktan x saat sonraki su derinliği, h(x) = a + b sin cx (b, c &gt; 0) '
       'fonksiyonuyla (metre) modellenmiştir. Grafiğin ilk 9 saatlik bölümü aşağıdadır.',
       S(3, 4, 5, 6, 7), dogru=round(h12(19), 9), sekil=g.svg(),
       sor='Buna göre ölçüme başlandıktan 19 saat sonra su derinliği kaç metredir?',
       cozum=f'Periyot 12, h(19) = h(7) = 4 + 2 sin {kesir("7π", 6)} = 3.')

# 13 — periyot eşitliği
pt = esas_periyot(lambda x: tan(2 * x), ADAY)
T.soru('k &gt; 0 olmak üzere, f(x) = 3 cos(kx + 1) ile g(x) = tan 2x fonksiyonlarının esas periyotları eşittir.',
       S(2, 4, 6, 8, 16), dogru=round(2 * pi / pt, 9), sor='Buna göre k kaçtır?',
       cozum=f'{kesir("2π", "k")} = {kesir("π", 2)} → k = 4.')

# 14 — a, b
cozum14 = [(a, b) for a in range(1, 20) for b in range(-20, 20)
           if all(abs(u - v) < 1e-6 for u, v in zip(ornekle(lambda x: a * sin(x) + b, 0, 2 * pi, 3600), (-1, 7)))]
assert cozum14 == [(4, 3)]
T.soru('a &gt; 0 olmak üzere, f(x) = a sin x + b fonksiyonunun en büyük değeri 7, en küçük değeri −1’dir.',
       S(-12, 7, 12, 16, 24), dogru=cozum14[0][0] * cozum14[0][1], sor='Buna göre a · b kaçtır?',
       cozum='a + b = 7, −a + b = −1 → a = 4, b = 3 → a · b = 12.')

# 15 — arccos tanım kümesi
T.soru(f'f(x) = arccos {kesir("x − 1", 3)} fonksiyonunun tanım kümesinde kaç farklı tam sayı vardır?',
       S(3, 4, 6, 7, 9), dogru=sum(1 for x in range(-50, 51) if -1 <= (x - 1) / 3 <= 1),
       cozum=f'−1 ≤ {kesir("x − 1", 3)} ≤ 1 → −2 ≤ x ≤ 4 → 7 tam sayı.')

# 16 — aralıkta görüntü
lo, hi = ornekle(lambda x: 2 * cos(x) + 3, pi / 3, pi)
T.soru(f'f : [{kesir("π", 3)}, π] → ℝ, f(x) = 2 cos x + 3 fonksiyonunun görüntü kümesi aşağıdakilerden hangisidir?',
       [(f'[{a}, {b}]', (a, b)) for a, b in ((1, 4), (1, 5), (3, 4), (2, 4), (4, 5))],
       dogru=(round(lo, 6), round(hi, 6)),
       cozum=f'Bu aralıkta −1 ≤ cos x ≤ {kesir(1, 2)} → 1 ≤ f(x) ≤ 4.')

# 17 — sinüs oranı
T.soru('Bir ABC üçgeninde sin A : sin B : sin C = 3 : 5 : 7’dir ve üçgenin çevresi 45 cm’dir.',
       S(9, 12, 15, 18, 21), dogru=45 * 7 / (3 + 5 + 7), sor='Buna göre en uzun kenar kaç cm’dir?',
       cozum='a : b : c = 3 : 5 : 7 → 15k = 45, k = 3 → 7k = 21.')

# 18 — cos C = 1/5
C, A = (0, 0), (6, 0)
B = (5 * .2, 5 * sqrt(1 - .04))
s = Sekil([A, B, C], 200)
s.cokgen(A, B, C); s.ad(C, 'C', -11, 4); s.ad(A, 'A', 11, 4); s.ad(B, 'B', 0, -11)
s.kenar(C, B, '5', A); s.kenar(C, A, '6', B); s.kenar(A, B, '?', C)
T.soru(f'Şekildeki ABC üçgeninde |BC| = 5 cm, |AC| = 6 cm ve cos C = {kesir(1, 5)}’tir.',
       [('5', 5), ('6', 6), ('7', 7), ('√61', sqrt(61)), ('√73', sqrt(73))], dogru=uzak(A, B), sekil=s.svg(),
       sor='Buna göre |AB| kaç cm’dir?',
       cozum=f'|AB|² = 25 + 36 − 2·5·6·{kesir(1, 5)} = 49 → |AB| = 7.')

# 19 — paralelkenar köşegen
P0, P1, P3 = (0, 0), (8, 0), kutupsal(5, 60)
P2 = (P1[0] + P3[0], P3[1])
s = Sekil([P0, P1, P2, P3], 230)
s.cokgen(P0, P1, P2, P3)
s.kenar(P0, P3, '5 dm', P1); s.kenar(P0, P1, '8 dm', P3); s.yay(P0, P1, P3, '60°', r=14, ry=29)
kisa = min(uzak(P0, P2), uzak(P1, P3))
T.soru('Kenar uzunlukları 5 dm ve 8 dm olan paralelkenar biçimindeki bir panonun bir açısı 60°’dir. '
       'Panonun köşegenlerine birer şerit çekilecektir.',
       [('7', 7), ('8', 8), ('√89', sqrt(89)), ('√129', sqrt(129)), ('12', 12)], dogru=kisa, sekil=s.svg(),
       sor='Buna göre kısa şeridin uzunluğu kaç dm’dir?',
       cozum='Kısa köşegen 60°’nin karşısındadır: d² = 25 + 64 − 2·5·8·cos 60° = 49 → 7.')

# 20 — ters fonksiyon değeri
f20 = lambda x: 2 * sin(x) + 1
assert all(f20(-pi / 2 + pi * i / 200) < f20(-pi / 2 + pi * (i + 1) / 200) for i in range(200))  # bire bir
T.soru(f'f : [−{kesir("π", 2)}, {kesir("π", 2)}] → [−1, 3], f(x) = 2 sin x + 1 fonksiyonu veriliyor.',
       [(kesir('π', 12), pi / 12), (kesir('π', 6), pi / 6), (kesir('π', 4), pi / 4), (kesir('π', 3), pi / 3),
        (kesir('5π', 6), 5 * pi / 6)], dogru=asin((2 - 1) / 2),
       sor=f'Buna göre f<sup>−1</sup>(2) kaçtır?',
       cozum=f'2 sin x + 1 = 2 → sin x = {kesir(1, 2)}; tanım aralığında x = {kesir("π", 6)}.')

# 21 — ters trigonometri öncülleri
dogru21 = {i for i, ok in enumerate((abs(asin(-.5) + pi / 6) < 1e-12, abs(acos(-R2 / 2) - 3 * pi / 4) < 1e-12,
                                     abs(atan(tan(3 * pi / 4)) - 3 * pi / 4) < 1e-12), 1) if ok}
T.soru(onculler(f'arcsin(−{kesir(1, 2)}) = −{kesir("π", 6)}',
                f'arccos(−{kesir("√2", 2)}) = {kesir("3π", 4)}',
                f'arctan(tan {kesir("3π", 4)}) = {kesir("3π", 4)}'),
       [(m, k == dogru21) for m, k in (('Yalnız I', {1}), ('I ve III', {1, 3}), ('II ve III', {2, 3}),
                                       ('I ve II', {1, 2}), ('I, II ve III', {1, 2, 3}))],
       dogru=True, sor='eşitliklerinden hangileri doğrudur?',
       cozum=f'arctan’ın görüntüsü (−π/2, π/2) olduğundan III’ün sonucu −π/4’tür; I ve II doğru.')

# 22 — grafikten a, b, d
f22 = lambda x: -2 * cos(x / 2) + 1
g = Graf(-.9, 4 * pi + .9, -2, 4.2, 20, 23)
g.egri(f22, 0, 4 * pi)
g.isaret_y(3); g.isaret_y(-1)
g.parca((0, 3), (2 * pi, 3), GRI, 1, True); g.kilavuz(2 * pi, 3)
g.parca((0, -1), (4 * pi, -1), GRI, 1, True); g.kilavuz(4 * pi, -1)
g.isaret_x(2 * pi, '2π'); g.isaret_x(4 * pi, '4π', ust=True)
for x in (0, 4 * pi):
    g.nokta(x, -1)
g.nokta(2 * pi, 3)
assert ornekle(f22, 0, 4 * pi) == (-1, 3) and esas_periyot(f22, ADAY) == 48 * pi / 12
T.soru('Şekilde f(x) = a cos bx + d (b &gt; 0) fonksiyonunun bir periyotluk grafiği verilmiştir.',
       S(-4, -1, 1, 2, 4), dogru=(3 - (-1)) / 2 * (-1 if f22(0) < f22(2 * pi) else 1) * (2 * pi / (4 * pi)) * ((3 + (-1)) / 2),
       sekil=g.svg(), sor='Buna göre a · b · d çarpımı kaçtır?',
       cozum=f'En küçükten başlıyor: a = −2, d = 1; T = 4π → b = {kesir(1, 2)}. Çarpım −1.')

# 23 — üç kenardan alan
c23 = (25 + 36 - 49) / 60
al23 = .5 * 5 * 6 * sqrt(1 - c23 ** 2)
assert abs(al23 - sqrt(9 * 4 * 3 * 2)) < 1e-9
T.soru('Kenar uzunlukları 5 cm, 6 cm ve 7 cm olan üçgenin alanı kaç cm²’dir?',
       [('3√6', 3 * R6), ('15', 15), ('6√6', 6 * R6), ('12√6', 12 * R6), ('21', 21)], dogru=al23,
       cozum=f'cos θ = {kesir("25 + 36 − 49", 60)} = {kesir(1, 5)}, sin θ = {kesir("2√6", 5)} → alan = 6√6.')

# 24 — çevrel çemberde geniş açı
r24 = 4
B, C = kutupsal(r24, 210), kutupsal(r24, 330)
# A küçük BC yayında (geniş açı)
A = kutupsal(r24, 255)
a24 = uzak(B, C)
assert abs(a24 - 4 * R3) < 1e-9
m24 = aci(a24, uzak(A, B), uzak(A, C))
s = Sekil([A, B, C], 200, pay=22, ek=[(-r24, -r24), (r24, r24)])
s.c.daire(*s.P((0, 0)), r24 * s.k, renk=GRI)
s.cokgen(A, B, C); s.c.daire(*s.P((0, 0)), 2.6, dolgu=LACIVERT)
s.ad((0, 0), 'O', 0, -11); s.ad(A, 'A', -3, 12); s.ad(B, 'B', -11, 0); s.ad(C, 'C', 11, 0)
s.kenar(B, C, '4√3', A)
T.soru('Şekildeki O merkezli çemberin yarıçapı 4 cm, |BC| = 4√3 cm’dir. ABC üçgeninde A açısı geniş açıdır.',
       D_([100, 105, 110, 120, 150]), dogru=round(m24, 9), sekil=s.svg(), sor='Buna göre m(A) kaç derecedir?',
       cozum=f'4√3 = 2·4·sin A → sin A = {kesir("√3", 2)}; geniş açı 120°.')

# 25 — çubuklar
t25 = [t for t in range(91, 180) if abs(40 * sin(rad(t)) - 20 * R3) < 1e-9]
assert t25 == [120]
T.soru('Uzunlukları 8 cm ve 10 cm olan iki çubuk birer uçlarından menteşeyle birleştirilmiş, diğer uçları '
       'arasına bir lastik gerilmiştir. Çubuklar arasındaki açı geniş açı iken oluşan üçgenin alanı 20√3 cm²’dir.',
       [('2√21', 2 * sqrt(21)), ('2√41', 2 * sqrt(41)), ('16', 16), ('2√61', 2 * sqrt(61)), ('18', 18)],
       dogru=uzak((8, 0), kutupsal(10, t25[0])), sor='Buna göre lastiğin boyu kaç cm’dir?',
       cozum='40 sin θ = 20√3 → θ = 120°; x² = 64 + 100 + 80 = 244 → x = 2√61.')

# 26 — D ∈ [BC]
B, D2, C = (0, 0), (3, 0), (6, 0)
A = kutupsal(5, 60, D2)
assert abs(uzak(A, B) - 7) < 1e-9 and abs(uzak(A, D2) - 5) < 1e-9
s = Sekil([A, B, C], 220)
s.cokgen(A, B, C); s.cizgi(A, D2)
s.ad(A, 'A', 0, -11); s.ad(B, 'B', -11, 4); s.ad(C, 'C', 11, 4); s.ad(D2, 'D', 0, 13)
s.kenar(A, B, '7', D2); s.kenar(B, D2, '3', A); s.kenar(D2, C, '3', A)
x, y = s.P(((A[0] + D2[0]) / 2, (A[1] + D2[1]) / 2))
s.c.yazi(x - 9, y - 2, '5', 12.5, LACIVERT, 'end')
T.soru('Şekildeki ABC üçgeninde D, [BC] üzerindedir. |AB| = 7 cm, |AD| = 5 cm ve |BD| = |DC| = 3 cm’dir.',
       [('4', 4), ('√19', sqrt(19)), ('5', 5), ('√34', sqrt(34)), ('7', 7)], dogru=uzak(A, C), sekil=s.svg(),
       sor='Buna göre |AC| kaç cm’dir?',
       cozum=f'cos(ADB) = {kesir("9 + 25 − 49", 30)} = −{kesir(1, 2)}, cos(ADC) = {kesir(1, 2)} → |AC|² = 25 + 9 − 15 = 19.')

# 27 — y = k doğrusu
x1 = pi / 6
assert abs((pi - x1) - 5 * x1) < 1e-12
k27 = sin(x1)
g = Graf(-.45, 2 * pi + .5, -1.45, 1.6, 42, 46)
g.egri(sin, 0, 2 * pi)
g.parca((0, k27), (2 * pi, k27), TURUNCU, 1.6, True)
g.yazi(3 * pi / 2, k27, 'y = k', TURUNCU, 13, dy=-7)
for x, ad in ((x1, 'x₁'), (pi - x1, 'x₂')):
    g.kilavuz(x, k27); g.nokta(x, k27); g.isaret_x(x, ad)
g.isaret_x(2 * pi, ''); g.yazi(2 * pi, 0, '2π', '#222', 12, 'start', dx=2, dy=16)
g.isaret_y(1); g.isaret_y(-1)
T.soru('Şekilde y = sin x grafiği ile y = k doğrusu verilmiştir. Kesim noktalarının apsisleri x<sub>1</sub> ve '
       'x<sub>2</sub> olup x<sub>2</sub> = 5x<sub>1</sub>’dir.',
       [(kesir(1, 4), .25), (kesir(1, 3), 1 / 3), (kesir(1, 2), .5), (kesir('√2', 2), R2 / 2), (kesir('√3', 2), R3 / 2)],
       dogru=k27, sekil=g.svg(), sor='Buna göre k kaçtır?',
       cozum=f'x<sub>1</sub> + x<sub>2</sub> = π → 6x<sub>1</sub> = π → k = sin {kesir("π", 6)} = {kesir(1, 2)}.')

# 28 — dönme dolap
h28 = lambda t: 12 - 10 * cos(pi * t / 15)
sure28 = sum(.001 for i in range(30000) if h28((i + .5) / 1000) >= 17)
T.soru('Bir dönme dolapta en alttan binen kişinin t dakika sonraki yerden yüksekliği h(t) = 12 − 10 cos '
       + kesir('πt', 15) + ' metredir.',
       S(2, 4, 5, 8, 10), dogru=round(sure28, 6), sor='Buna göre kişi bir tur boyunca kaç dakika yerden en az 17 metre yüksekte olur?',
       cozum=f'cos {kesir("πt", 15)} ≤ −{kesir(1, 2)} → 10 ≤ t ≤ 20 → 10 dakika.')

# 29 — alan öncülleri
alan29 = lambda t: .5 * 6 * 4 * sin(rad(t))
a29 = lambda t: sqrt(36 + 16 - 48 * cos(rad(t)))
dogru29 = {i for i, ok in enumerate((abs(alan29(30) - alan29(150)) < 1e-9, abs(a29(30) - a29(150)) < 1e-9,
                                     all(a29(t) < a29(t + 1) for t in range(1, 179))), 1) if ok}
T.soru('<p>ABC üçgeninde |AC| = 6, |AB| = 4 ve m(A) = θ’dır. θ açısı 0° ile 180° arasında değişmektedir.</p>'
       + onculler('θ = 30° ve θ = 150° için üçgenlerin alanları eşittir.',
                  'θ = 30° ve θ = 150° için |BC| uzunlukları eşittir.',
                  'θ büyüdükçe |BC| uzunluğu artar.'),
       [(m, k == dogru29) for m, k in (('Yalnız I', {1}), ('I ve III', {1, 3}), ('I ve II', {1, 2}),
                                       ('II ve III', {2, 3}), ('I, II ve III', {1, 2, 3}))],
       dogru=True, sor='ifadelerinden hangileri doğrudur?',
       cozum='sin 30° = sin 150° (I doğru), cos 30° ≠ cos 150° (II yanlış); cos θ azaldıkça |BC| artar (III doğru).')

# 30 — ikinci derece
lo, hi = ornekle(lambda x: cos(x) ** 2 - 4 * cos(x) + 1, 0, 2 * pi)
T.soru('f(x) = cos<sup>2</sup>x − 4 cos x + 1 fonksiyonunun en büyük değeri ile en küçük değerinin toplamı kaçtır?',
       S(-3, 2, 3, 4, 6), dogru=round(lo + hi, 6),
       cozum='t = cos x ∈ [−1, 1], t² − 4t + 1 azalan: en büyük 6, en küçük −2 → toplam 4.')

T.yaz(D)
