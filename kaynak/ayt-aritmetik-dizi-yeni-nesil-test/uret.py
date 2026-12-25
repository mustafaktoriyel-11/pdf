"""AYT Aritmetik Dizi testi (30 soru). Kullanım: python3 uret.py -> test.html"""
import math, os, sys
from fractions import Fraction as Fr
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak')); sys.dont_write_bytecode = True
from ayt_test import *

T = Test('ayt-aritmetik-dizi-yeni-nesil-test', 'Aritmetik Dizi',
         ['Dizi kavramı', 'Sabit ve eşit diziler', 'İndirgemeli diziler', 'Aritmetik dizi', 'Orta terim',
          'Araya terim', 'İlk n terim toplamı'], sure=50)

A = lambda i: alt('a', i)
Sn = lambda i: alt('S', i)
AN = '(' + A('n') + ')'
N = range(1, 400)


def say(*v):
    return [(str(x).replace('-', '−'), x) for x in v]


def S(a1, d, n):
    return sum(a1 + i * d for i in range(n))


def oncul_sik(dogru_kume, *secenek):
    ad = {(1,): 'Yalnız I', (2,): 'Yalnız II', (3,): 'Yalnız III', (1, 2): 'I ve II', (1, 3): 'I ve III',
          (2, 3): 'II ve III', (1, 2, 3): 'I, II ve III'}
    return [(ad[s], set(s) == dogru_kume) for s in secenek]


def eksen(g, y_adi):
    """x, y eksen adlarını n ve dizi adıyla değiştirir."""
    etiket = f'<text x="{g.X(0) + 11}"'
    g.g = [t.replace('>x</text>', '>n</text>') for t in g.g]
    g.g = [t.replace(etiket, f'<text x="{g.X(0) + 18}"').replace('>y</text>', f'>{y_adi}</text>')
           if t.endswith('>y</text>') else t for t in g.g]
    return g.svg()


def yatay(g, x, y):
    g.cizgi_px(g.X(0), g.Y(y), g.X(x), g.Y(y), GRI, 1, True)


# ---------- dizi kavramı ----------
def tanimli(f):
    try:
        for n in N:
            f(n)
        return True
    except (ValueError, ZeroDivisionError):
        return False


adaylar = [(kesir(1, '2n − 5'), lambda n: 1 / (2 * n - 5)), (kok('n − 3'), lambda n: math.sqrt(n - 3)),
           ('(−1)<sup>n</sup>', lambda n: (-1) ** n), ('log(n + 1)', lambda n: math.log10(n + 1)),
           (kesir('n − 3', 'n + 3'), lambda n: (n - 3) / (n + 3))]
T.soru(f'Aşağıdakilerden hangisi bir {AN} dizisinin genel terimi <b>olamaz</b>?',
       [(y, not tanimli(f)) for y, f in adaylar], True,
       'n = 1 ve n = 2 için kök içi negatiftir; her n ∈ Z<sup>+</sup> için tanımlı değildir.')

# k tam sayısı dizi belirtir ⇔ paydayı sıfırlayan n yok
k_max = max(k for k in range(-20, 21) if all(n - k != 0 for n in N))
T.soru(f'{A("n")} = {kesir("2n + 3", "n − k")} ifadesi bir dizinin genel terimi olduğuna göre k’nin alabileceği en büyük tam sayı değeri kaçtır?',
       say(-2, -1, 0, 1, 2), k_max,
       'n − k ≠ 0 olmalı; k pozitif tam sayı olamaz, en büyük k = 0.')

adet = sum(1 for n in N if Fr(3 * n - 1, n + 2) < 2)
T.soru(f'{A("n")} = {kesir("3n − 1", "n + 2")} dizisinin kaç terimi 2’den küçüktür?',
       say(1, 2, 3, 4, 5), adet,
       '3n − 1 &lt; 2n + 4 → n &lt; 5, yani 4 terim.')

# ---------- sabit ve eşit diziler ----------
(a,) = [a for a in range(-50, 51) if len({Fr(a * n + 6, 2 * n + 3) for n in N}) == 1]
T.soru(f'{A("n")} = {kesir("pn + 6", "2n + 3")} dizisi sabit dizi olduğuna göre p + {A(7)} toplamı kaçtır?',
       say(4, 5, 6, 7, 8), a + Fr(a * 7 + 6, 17),
       f'{kesir("p", 2)} = {kesir(6, 3)} → p = 4, her terim 2; toplam 6.')

(xy,) = [x + y for x in range(-20, 21) for y in range(-20, 21) if all(3 * n + x == y * n - 2 for n in N)]
T.soru(f'{A("n")} = 3n + x ve {alt("b", "n")} = yn − 2 dizileri eşit diziler olduğuna göre x + y toplamı kaçtır?',
       say(-5, -3, -1, 0, 1), xy,
       'y = 3, x = −2 → x + y = 1.')

# ---------- indirgemeli diziler ----------
t = [2]
for n in range(1, 5):
    t.append(t[-1] + 2 * n)
T.soru(f'{AN} dizisinde {A(1)} = 2 ve her n ∈ Z<sup>+</sup> için {A("n+1")} = {A("n")} + 2n’dir. Buna göre {A(5)} kaçtır?',
       say(14, 16, 20, 22, 32), t[4],
       f'{A(2)} = 4, {A(3)} = 8, {A(4)} = 14, {A(5)} = 22.')

t = [2, 5]
while len(t) < 50:
    t.append(t[-1] - t[-2])
T.soru(f'{AN} dizisinde {A(1)} = 2, {A(2)} = 5 ve her n ∈ Z<sup>+</sup> için {A("n+2")} = {A("n+1")} − {A("n")} olduğuna göre {A(50)} kaçtır?',
       say(-5, -3, -2, 3, 5), t[49],
       f'Terimler 2, 5, 3, −2, −5, −3 diye 6’da bir tekrarlar; 50 = 6 · 8 + 2 → {A(50)} = {A(2)} = 5.')


# ---------- aritmetik dizi ----------
def aritmetik(f):
    return len({f(n + 1) - f(n) for n in range(1, 30)}) == 1


dk = {i for i, f in enumerate((lambda n: 4 - 3 * n, lambda n: n * n - (n - 1) ** 2, lambda n: 2 ** n), 1) if aritmetik(f)}
T.soru('Genel terimi aşağıda verilen dizilerden hangileri aritmetik dizidir?'
       + onculler(f'{A("n")} = 4 − 3n', f'{alt("b", "n")} = n<sup>2</sup> − (n − 1)<sup>2</sup>', f'{alt("c", "n")} = 2<sup>n</sup>'),
       oncul_sik(dk, (1,), (2,), (1, 2), (1, 3), (1, 2, 3)), True,
       'I’de d = −3; II’de b<sub>n</sub> = 2n − 1, d = 2; III’te farklar sabit değil.')

f = lambda n: 7 + (n - 2) * Fr(16 - 7, 5 - 2)
assert f(2) == 7 and f(5) == 16
g = Graf(0, 6, 0, 18, 32, 10, pay=24)
for x, y in ((2, 7), (5, 16)):
    assert f(x) == y
    g.kilavuz(x, y); yatay(g, x, y); g.nokta(x, y); g.isaret_y(y)
for x in (1, 2, 3, 4, 5):
    g.isaret_x(x)
T.soru(f'Aşağıda, bir {AN} aritmetik dizisinin iki terimi (n, {A("n")}) noktaları olarak gösterilmiştir.',
       say(28, 31, 33, 34, 37), f(10),
       f'd = {kesir("16 − 7", "5 − 2")} = 3, {A(10)} = 7 + 8 · 3 = 31.',
       sekil=eksen(g, 'aₙ'), sor=f'Buna göre {A(10)} kaçtır?')

h = lambda n: 10 - 2 * n
g = Graf(0, 5.6, 0, 9, 34, 18, pay=24)
for n in range(1, 5):
    g.kilavuz(n, h(n)); yatay(g, n, h(n)); g.nokta(n, h(n)); g.isaret_x(n); g.isaret_y(h(n))
dk = set()
if all(h(n + 1) - h(n) == -2 for n in range(1, 50)): dk.add(1)
if all(h(n) == 10 - 2 * n for n in range(1, 5)): dk.add(2)
if sum(1 for n in N if h(n) > 0) == 5: dk.add(3)
T.soru(f'Aşağıda bir {AN} aritmetik dizisinin ilk dört terimi gösterilmiştir.',
       oncul_sik(dk, (1,), (2,), (3,), (1, 2), (1, 2, 3)), True,
       f'd = −2, {A("n")} = 10 − 2n; {A(5)} = 0 olduğundan pozitif terim sayısı 4’tür.',
       sekil=eksen(g, 'aₙ'),
       sor='Buna göre aşağıdakilerden hangileri doğrudur?'
           + onculler('Ortak fark −2’dir.', f'{A("n")} = 10 − 2n’dir.', 'Pozitif terim sayısı 5’tir.'))


def kibrit(n):
    kenar = set()
    for i in range(n):
        kenar |= {((i, 0), (i + 1, 0)), ((i, 1), (i + 1, 1)), ((i, 0), (i, 1)), ((i + 1, 0), (i + 1, 1))}
    return kenar


c = Cizim(300, 62)
x0 = 8
for n in (1, 2, 3):
    b = 34
    for (p, q) in sorted(kibrit(n)):
        px, py, qx, qy = x0 + p[0] * b, 6 + p[1] * 30, x0 + q[0] * b, 6 + q[1] * 30
        ux, uy = (qx - px) / math.hypot(qx - px, qy - py), (qy - py) / math.hypot(qx - px, qy - py)
        c.cizgi(px + 3 * ux, py + 3 * uy, qx - 3 * ux, qy - 3 * uy, TURUNCU, 3)
    c.yazi(x0 + n * b / 2, 56, f'{n}. şekil', 11)
    x0 += n * b + 36
T.soru('Kibrit çöpleriyle yan yana kareler oluşturularak aşağıdaki şekil örüntüsü yapılıyor.',
       say(60, 61, 64, 80, 81), len(kibrit(20)),
       f'4, 7, 10, … → {A("n")} = 3n + 1, {A(20)} = 61.',
       sekil=c.svg(), sor='Buna göre 20. şekilde kaç kibrit çöpü kullanılır?')

secenek = (73, 74, 76, 77, 79)
terimler = {11 + (n - 3) * 4 for n in N}   # a3 = 11, d = 4
(t12,) = [v for v in secenek if v in terimler]
T.soru(f'{A(3)} = 11 ve ortak farkı 4 olan bir {AN} aritmetik dizisinin terimlerinden biri aşağıdakilerden hangisidir?',
       say(*secenek), t12,
       f'{A("n")} = 4n − 1; 79 = 4 · 20 − 1 olduğundan 79, {A(20)} terimidir.')

(c13,) = [(a1, d) for a1 in range(-40, 41) for d in range(-40, 41) if a1 + 2 * d == 7 and 2 * a1 + 12 * d == 30]
T.soru(f'Bir {AN} aritmetik dizisinde {A(3)} = 7 ve {A(5)} + {A(9)} = 30 olduğuna göre {A(1)} kaçtır?',
       say(3, 5, 7, 9, 11), c13[0],
       f'{A(7)} = 15, 4d = 15 − 7 → d = 2, {A(1)} = 7 − 2d = 3.')

an = lambda n: 2 + 5 * (n - 1)
bn = lambda n: 80 - 3 * (n - 1)
T.soru(f'Aşağıdaki tabloda {AN} ve ({alt("b", "n")}) aritmetik dizilerinin ilk dört terimi verilmiştir.',
       say(9, 10, 11, 12, 13), next(n for n in N if an(n) > bn(n)),
       '5n − 3 &gt; 83 − 3n → 8n &gt; 86, en küçük n = 11.',
       sekil=tablo(['n', 1, 2, 3, 4], [A('n')] + [an(n) for n in range(1, 5)], [alt('b', 'n')] + [bn(n) for n in range(1, 5)]),
       sor=f'Buna göre {A("n")} &gt; {alt("b", "n")} eşitsizliğini sağlayan en küçük n değeri kaçtır?')

# ---------- orta terim ----------
(x,) = [x for x in range(-50, 51) if (2 * x + 1) - (x - 2) == (4 * x - 3) - (2 * x + 1)]
T.soru('x − 2, 2x + 1 ve 4x − 3 sayıları, bu sırayla bir aritmetik dizinin ardışık üç terimi olduğuna göre x kaçtır?',
       say(3, 4, 5, 6, 7), x,
       '2(2x + 1) = (x − 2) + (4x − 3) → x = 7.')

vals = {(14 - 6 * d) * 2 + 12 * d for d in range(-9, 10)}   # a2 + a12, a7 = 14
assert all(sum((14 - 6 * d) + (i - 1) * d for i in (5, 7, 9)) == 42 for d in range(-9, 10))
(v16,) = vals
T.soru(f'Bir {AN} aritmetik dizisinde {A(5)} + {A(7)} + {A(9)} = 42 olduğuna göre {A(2)} + {A(12)} toplamı kaçtır?',
       say(14, 21, 28, 35, 42), v16,
       f'3{A(7)} = 42 → {A(7)} = 14; {A(2)} + {A(12)} = 2{A(7)} = 28.')

((k1, k2, k3),) = [(a - d, a, a + d) for a in range(1, 40) for d in range(1, a) if 3 * a == 36 and (a - d) ** 2 + a * a == (a + d) ** 2]
c = Cizim(230, 148)
px = 12
c.cokgen([(70, 12), (70, 12 + k1 * px), (70 + k2 * px, 12 + k1 * px)])
c.yol(f'M70 {12 + k1 * px - 11}h11v11')
c.yazi(58, 12 + k1 * px / 2 + 4, 'a − d', hiza='end')
c.yazi(70 + k2 * px / 2, 12 + k1 * px + 19, 'a')
c.yazi(70 + k2 * px / 2 + 14, 12 + k1 * px / 2 - 6, 'a + d', hiza='start')
T.soru('Kenar uzunlukları (cm) bir aritmetik dizinin ardışık üç terimi olan aşağıdaki dik üçgenin çevresi 36 cm’dir.',
       say(54, 60, 72, 90, 108), Fr(k1 * k2, 2),
       'a = 12; (12 − d)² + 12² = (12 + d)² → d = 3; alan = 9 · 12 : 2 = 54.',
       sekil=c.svg(), sor='Buna göre üçgenin alanı kaç cm²’dir?')

# ---------- araya terim ----------
d = Fr(43 - 7, 9)
c = Cizim(300, 66)
c.cizgi(16, 30, 286, 30)
for i in range(10):
    x = 16 + 30 * i
    c.daire(x, 30, 5 if i in (0, 9) else 4, LACIVERT if i in (0, 9) else (TURUNCU if i == 5 else '#fff'))
    if 0 < i < 9:
        c.yazi(x, 52, f'{i}.', 11, TURUNCU if i == 5 else GRI)
c.yazi(16, 17, '7'); c.yazi(286, 17, '43'); c.yazi(166, 17, '?', 14, TURUNCU)
T.soru('7 ile 43 sayıları arasına, aritmetik dizi oluşturacak biçimde 8 terim yerleştiriliyor.',
       say(19, 23, 25, 27, 31), 7 + 5 * d,
       'd = 36 : 9 = 4; yerleştirilen 5. terim = 7 + 5 · 4 = 27.',
       sekil=c.svg(), sor='Buna göre yerleştirilen 5. terim kaçtır?')

(k,) = [k for k in range(3, 100) if 5 + 3 * Fr(65 - 5, k + 1) == 17]
T.soru('5 ile 65 arasına k tane terim yerleştirilerek bir aritmetik dizi oluşturuluyor. Yerleştirilen 3. terim 17 olduğuna göre k kaçtır?',
       say(14, 15, 16, 17, 18), k,
       '5 + 3d = 17 → d = 4; 60 : 4 = 15 aralık → k = 14.')

# ---------- ilk n terim toplamı ----------
km = [3 + 2 * i for i in range(10)]
c = Cizim(290, 122)
c.cizgi(8, 100, 284, 100, KOYU, 1.3)
for i, gun in enumerate((1, 2, 3, 4)):
    x = 18 + 48 * i
    yuk = km[i] * 8
    c.dik(x, 100 - yuk, 30, yuk)
    c.yazi(x + 15, 100 - yuk - 6, f'{km[i]} km', 11)
    c.yazi(x + 15, 117, f'{gun}. gün', 10.5, KOYU)
c.yazi(235, 90, '…', 16)
T.soru('Bir koşucunun antrenmanda koştuğu yol her gün bir önceki güne göre aynı miktarda artmaktadır. İlk dört günün verileri aşağıdadır.',
       say(100, 120, 140, 150, 210), sum(km),
       f'd = 2, {A(10)} = 21; {Sn(10)} = 10 · (3 + 21) : 2 = 120.',
       sekil=c.svg(), sor='Buna göre koşucu ilk 10 günde toplam kaç km koşar?')

T.soru('1’den 100’e kadar olan doğal sayılardan 3 ile tam bölünenlerin toplamı kaçtır?',
       say(1518, 1584, 1617, 1650, 1683), sum(n for n in range(1, 101) if n % 3 == 0),
       '3 + 6 + … + 99: 33 terim, 33 · (3 + 99) : 2 = 1683.')


def L(n):
    return {(0, j) for j in range(n)} | {(i, 0) for i in range(n)}


c = Cizim(240, 90)
x0, b = 12, 20
for n in (1, 2, 3):
    for i, j in sorted(L(n)):
        c.dik(x0 + i * b, 48 - j * b + 4, b, b)
    c.yazi(x0 + n * b / 2, 88, f'{n}. şekil', 11)
    x0 += n * b + 46
T.soru('Birim karelerle L biçiminde aşağıdaki şekil örüntüsü oluşturuluyor.',
       say(225, 240, 256, 400, 435), sum(len(L(n)) for n in range(1, 16)),
       'Kare sayıları 1, 3, 5, …; ilk 15 tek sayının toplamı 15² = 225.',
       sekil=c.svg(), sor='Buna göre ilk 15 şekilde toplam kaç birim kare kullanılır?')

(d,) = [d for d in range(1, 90) if S(60, d, 4) == 360]
T.soru('Bir dörtgenin iç açılarının ölçüleri, küçükten büyüğe sıralandığında bir aritmetik dizi oluşturmaktadır. En küçük açı 60° olduğuna göre en büyük açı kaç derecedir?',
       say(90, 100, 110, 120, 140), 60 + 3 * d,
       '60 + (60 + d) + (60 + 2d) + (60 + 3d) = 360 → d = 20; en büyük açı 120°.')

(d,) = [d for a2 in range(-200, 201) for d in range(-30, 31) if S(Fr(a2, 2), d, 10) == 100 and S(Fr(a2, 2), d, 20) == 500]
T.soru('Bir aritmetik dizinin ilk 10 teriminin toplamı 100, ilk 20 teriminin toplamı 500’dür. Buna göre bu dizinin ortak farkı kaçtır?',
       say(2, 3, 4, 5, 6), d,
       '2a<sub>1</sub> + 9d = 20 ve 2a<sub>1</sub> + 19d = 50 → d = 3.')

(n25,) = [n for n in range(1, 60) if S(4, 6, n) == 310]
T.soru('Ayşe kumbarasına 1. hafta 4 TL atıyor ve her hafta bir önceki haftadan 6 TL fazla atıyor. Kumbarada kaçıncı haftanın sonunda toplam 310 TL birikir?',
       say(10, 11, 12, 13, 14), n25,
       f'{Sn("n")} = n(3n + 1) = 310 → n = 10.')

# ---------- Sₙ'den genel terim ----------
s = lambda n: n * n + 3 * n
T.soru(f'Bir aritmetik dizinin ilk n teriminin toplamı {Sn("n")} = n<sup>2</sup> + 3n’dir. Buna göre dizinin 10. terimi kaçtır?',
       say(4, 18, 20, 22, 130), s(10) - s(9),
       f'{A(10)} = {Sn(10)} − {Sn(9)} = 130 − 108 = 22.')

s = lambda n: 8 * n - n * n
g = Graf(0, 6, 0, 18, 32, 13, pay=24)
for n in range(1, 6):
    g.kilavuz(n, s(n)); yatay(g, n, s(n)); g.nokta(n, s(n)); g.isaret_x(n)
for y in sorted({s(n) for n in range(1, 6)}):
    g.isaret_y(y)
ak = lambda n: s(n) - (s(n - 1) if n > 1 else 0)
assert all(ak(n + 1) - ak(n) == -2 for n in range(1, 20))
dk = {i for i, v in enumerate((ak(1) == 7, ak(4) == 16, ak(5) < 0), 1) if v}
T.soru(f'Aşağıda bir aritmetik dizinin ilk n teriminin toplamı olan {Sn("n")} değerleri, n = 1, 2, 3, 4, 5 için gösterilmiştir.',
       oncul_sik(dk, (1,), (3,), (1, 3), (2, 3), (1, 2, 3)), True,
       f'{A(1)} = {Sn(1)} = 7; {A(4)} = 16 − 15 = 1; {A(5)} = 15 − 16 = −1.',
       sekil=eksen(g, 'Sₙ'),
       sor='Buna göre aşağıdakilerden hangileri doğrudur?'
           + onculler(f'{A(1)} = 7’dir.', f'{A(4)} = 16’dır.', f'{A(5)} negatiftir.'))

((a1, d),) = [(a1, d) for a1 in range(-80, 81) for d in range(-20, 21) if S(a1, d, 9) == 63 and a1 + 7 * d == 13]
T.soru(f'Bir aritmetik dizide ilk 9 terimin toplamı 63 ve {A(8)} = 13’tür. Buna göre {A(20)} kaçtır?',
       say(37, 39, 41, 43, 45), a1 + 19 * d,
       f'{Sn(9)} = 9{A(5)} → {A(5)} = 7; 3d = 6 → d = 2; {A(20)} = 7 + 15 · 2 = 37.')

enb = max(S(17, -3, n) for n in N)
T.soru(f'Aşağıdaki tabloda bir {AN} aritmetik dizisinin ilk dört terimi verilmiştir.',
       say(56, 57, 60, 63, 68), enb,
       f'{A("n")} = 20 − 3n &gt; 0 → n ≤ 6; {Sn(6)} = 6 · (17 + 2) : 2 = 57.',
       sekil=tablo(['n', 1, 2, 3, 4], [A('n'), 17, 14, 11, 8]),
       sor=f'Buna göre dizinin ilk n teriminin toplamı {Sn("n")} en çok kaç olur?')

A_, B_ = set(range(3, 101, 4)), set(range(2, 101, 5))
c = Cizim(300, 80)
X = lambda t: 30 + t * 6.4
for y, ad, kume, renk in ((14, 'A', A_, MAVI), (40, 'B', B_, TURUNCU)):
    c.yazi(12, y + 4.5, ad, 13, renk)
    c.cizgi(X(0), y, X(40), y, '#b9c4f2', 1.2)
    for t_ in sorted(kume):
        if t_ <= 40:
            c.daire(X(t_), y, 3.6, renk, renk)
c.cizgi(X(0), 58, X(40), 58, KOYU, 1.2)
for t_ in (0, 10, 20, 30, 40):
    c.cizgi(X(t_), 54, X(t_), 62, KOYU, 1.2); c.yazi(X(t_), 76, t_, 11, KOYU)
T.soru('A otobüsü bir durağa 3. dakikadan başlayarak 4 dakikada bir, B otobüsü 2. dakikadan başlayarak 5 dakikada bir geliyor. İlk 40 dakikadaki gelişler aşağıdadır.',
       say(1, 2, 3, 4, 5), len(A_ & B_),
       'Ortak anlar 7, 27, 47, 67, 87 (ortak fark 20): 5 kez.',
       sekil=c.svg(), sor='Buna göre ilk 100 dakikada iki otobüs durağa kaç kez aynı anda gelir?')

T.yaz(D)
