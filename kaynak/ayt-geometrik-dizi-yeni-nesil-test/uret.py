"""AYT Geometrik Dizi testi (30 soru). Kullanım: python3 uret.py -> test.html"""
import math, os, sys
from fractions import Fraction as F
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak')); sys.dont_write_bytecode = True
from ayt_test import *

T = Test('ayt-geometrik-dizi-yeni-nesil-test', 'Geometrik Dizi',
         ['Ortak çarpan', 'Genel terim', 'Orta terim', 'Büyüme ve azalma', 'Sıçrayan top',
          'İlk n terim toplamı', 'Geometrik desenler'], sure=50)


def yz(x):
    """Sayı yazımı (kesir ve eksi işaretiyle)."""
    x = F(x)
    s = str(abs(x.numerator)) if x.denominator == 1 else kesir(abs(x.numerator), x.denominator)
    return ('−' if x < 0 else '') + s


def S(*d):
    return [(yz(x), F(x)) for x in d]


def dizi(a1, r, n):
    return [F(a1) * F(r) ** i for i in range(n)]


def geo(s):
    return all(x != 0 for x in s) and len({F(s[i + 1]) / F(s[i]) for i in range(len(s) - 1)}) == 1


def tek(liste):
    assert len(liste) == 1, liste
    return liste[0]


ROMA = ('I', 'II', 'III')


def onc_sik(dogrular, secenekler):
    return [(ad, set(k) == set(dogrular)) for ad, k in secenekler]


def grafik(g, xad, yad):
    g.g = [e for e in g.g if not e.endswith('>y</text>')]
    g.yazi_px(g.X(0) + 9, g.Y(g.y1) - 3, yad, '#222', 12, 'start', True)
    return g.svg().replace('>x</text>', f'>{xad}</text>')


def nokta_oku(g, noktalar, ust_x=()):
    """Noktaları eksenlere kesik çizgiyle bağlar ve eksen değerlerini yazar."""
    for x, y in noktalar:
        if x:
            g.kilavuz(x, y)
            g.parca((0, y), (x, y), GRI, 1, True)
            g.isaret_x(x, ust=x in ust_x)
        g.isaret_y(y)
    for x, y in noktalar:
        g.nokta(x, y)


# 1
a = dizi(3, 2, 8)
T.soru('Bir videonun günlük izlenme sayıları (bin) bir geometrik dizi oluşturmaktadır.',
       S(96, 192, 384, 768, 1536), dogru=a[7],
       sekil=tablo(['Gün', 1, 2, 3, 4], ['İzlenme (bin)', 3, 6, 12, 24]),
       sor='Buna göre 8. gündeki izlenme sayısı kaç bindir?',
       cozum='r = 2 → a₈ = 3 · 2⁷ = 384.')

# 2
dg = [ad for ad, f in zip(ROMA, (lambda n: 4 * 3 ** (n - 1), lambda n: n * 2 ** n, lambda n: 5 ** (2 * n)))
      if geo([f(n) for n in range(1, 7)])]
T.soru('Genel terimleri aşağıda verilen dizilerden hangileri geometrik dizidir?'
       + onculler('a<sub>n</sub> = 4 · 3<sup>n−1</sup>', 'b<sub>n</sub> = n · 2<sup>n</sup>', 'c<sub>n</sub> = 5<sup>2n</sup>'),
       onc_sik(dg, [('Yalnız I', ['I']), ('Yalnız III', ['III']), ('I ve II', ['I', 'II']),
                    ('I ve III', ['I', 'III']), ('I, II ve III', ROMA)]), dogru=True,
       cozum='Ardışık terim oranı I’de 3, III’te 25 ile sabittir; II’de 2(n + 1)/n sabit değildir.')

# 3
a1, r = tek([(F(6, r), F(r)) for r in (-3, -2, 2, 3, 9, 27) if F(6, r) * F(r) ** 4 == 162])
T.soru('Bir geometrik dizide a₂ = 6 ve a₅ = 162’dir.<br>Buna göre dizinin ilk terimi ile ortak çarpanının toplamı kaçtır?',
       S(3, 5, 6, 9, 11), dogru=a1 + r,
       cozum='r³ = 162 : 6 = 27 → r = 3, a₁ = 2 → toplam 5.')

# 4
a6 = tek([x for x in range(1, 145) if x * x == 144])
T.soru('Pozitif terimli bir (aₙ) geometrik dizisinde <span style="white-space:nowrap">a₃ · a₉ = 144</span>’tür.<br>Buna göre a₆ kaçtır?',
       S(12, 24, 36, 72, 144), dogru=F(a6),
       cozum='a₆² = a₃ · a₉ = 144 → a₆ = 12.')

# 5
f = lambda n: 5 * F(3) ** (n - 2)
T.soru('Genel terimi a<sub>n</sub> = 5 · 3<sup>n−2</sup> olan geometrik dizinin ilk terimi ile ortak çarpanının çarpımı kaçtır?',
       S(F(5, 3), 3, 5, 15, 45), dogru=f(1) * f(2) / f(1),
       cozum='a₁ = 5 · 3<sup>−1</sup> = 5/3 ve r = 3 → çarpım 5.')

# 6 — sıçrayan top (ölçekli: 1 cm = 1,2 px)
h = dizi(81, F(2, 3), 5)
c = Cizim(290, 134)
Z, olc, x = 122, 1.2, 58
c.cizgi(8, Z, 284, Z, '#222', 1.4)
c.cizgi(x, Z - float(h[0]) * olc, x, Z, TURUNCU, 2)
c.daire(x, Z - float(h[0]) * olc, 6, '#fff')
c.yazi(x - 9, Z - float(h[0]) * olc / 2 + 4, '81 cm', 12, hiza='end')
for i, w in enumerate((72, 60, 50, 42), 1):
    y = float(h[i]) * olc
    c.yol(f'M{x} {Z}Q{x + w / 2} {Z - 2 * y:.1f} {x + w} {Z}', renk=MAVI)
    if i == 4:
        c.yazi(x + w / 2, round(Z - y - 8, 1), '?', 14, KIRMIZI)
    x += w
T.soru('81 cm yükseklikten bırakılan bir top, yere her çarpışında bir önceki yüksekliğin ' + kesir(2, 3) + '’ü kadar yükselmektedir.',
       S(16, 24, 27, 36, 54), dogru=h[4], sekil=c.svg(),
       sor='Buna göre top 4. sıçrayışında kaç cm yükselir?',
       cozum='81 · (2/3)⁴ = 16.')

# 7
r = tek([r for r in range(-9, 10) if r and F(-6) * r ** 3 == 48])
a = dizi(F(-6, r), r, 6)
T.soru('Bir geometrik dizide a₂ = −6 ve a₅ = 48’dir.<br>Buna göre a₁ + a₆ toplamı kaçtır?',
       S(-93, -90, 93, 99, 102), dogru=a[0] + a[5],
       cozum='r³ = −8 → r = −2, a₁ = 3, a₆ = −96 → toplam −93.')

# 8 — grafik
pts = [(1, 16), (2, 8), (3, 4)]
assert geo([y for _, y in pts])
g = Graf(0, 3.5, 0, 18, 56, 7.5, pay=24)
nokta_oku(g, pts)
T.soru('Bir (aₙ) geometrik dizisinin ilk üç terimi aşağıdaki grafikte verilmiştir.',
       S(F(1, 8), F(1, 4), F(1, 2), 1, 2), dogru=dizi(16, F(8, 16), 7)[6], sekil=grafik(g, 'n', 'aₙ'),
       sor='Buna göre a₇ kaçtır?',
       cozum='r = 1/2 → a₇ = 16 · (1/2)⁶ = 1/4.')

# 9
a = dizi(-32, F(1, 2), 8)
dg = [ad for ad, d in zip(ROMA, (all(a[i] < a[i + 1] for i in range(7)), all(t < 0 for t in a), a[1] * a[3] < 0)) if d]
T.soru('İlk terimi negatif ve ortak çarpanı r olan bir (aₙ) geometrik dizisinde 0 &lt; r &lt; 1’dir. Buna göre'
       + onculler('Dizi artandır.', 'Dizinin bütün terimleri negatiftir.', 'a₂ · a₄ &lt; 0’dır.')
       + '<p>ifadelerinden hangileri doğrudur?</p>',
       onc_sik(dg, [('Yalnız I', ['I']), ('Yalnız II', ['II']), ('I ve II', ['I', 'II']),
                    ('II ve III', ['II', 'III']), ('I, II ve III', ROMA)]), dogru=True,
       cozum='Terimler negatif kalır ve sıfıra yaklaşarak büyür; iki negatifin çarpımı pozitiftir.')

# 10
x = tek([x for x in range(-50, 51) if (x + 1) ** 2 == (x - 1) * (2 * x + 5) and min(x - 1, x + 1, 2 * x + 5) > 0])
T.soru('x − 1, x + 1 ve 2x + 5 sayıları, pozitif terimli bir geometrik dizinin ardışık üç terimidir.<br>Buna göre dizinin ortak çarpanı kaçtır?',
       S(F(1, 3), F(1, 2), 2, 3, 4), dogru=F(x + 1, x - 1),
       cozum='(x + 1)² = (x − 1)(2x + 5) → x = 2 (x = −3 olmaz) → 1, 3, 9 → r = 3.')

# 11
T.soru('Bir satranç tahtasının 1. karesine 1, 2. karesine 2, 3. karesine 4 pirinç tanesi konuyor ve her kareye bir öncekinin 2 katı kadar pirinç konmaya devam ediliyor.<br>Buna göre ilk 10 karede toplam kaç pirinç tanesi vardır?',
       S(1023, 1024, 2047, 2048, 4095), dogru=F(sum(2 ** i for i in range(10))),
       cozum='1 + 2 + … + 2⁹ = 2¹⁰ − 1 = 1023.')

# 12 — grafik
ilac = lambda t: 400 * F(1, 2) ** (t // 6)
pts = [(0, 400), (6, 200), (12, 100)]
assert all(ilac(t) == m for t, m in pts)
g = Graf(0, 26, 0, 440, 8.6, .32, pay=40)
nokta_oku(g, pts)
g.isaret_x(18); g.isaret_x(24)
T.soru('Vücuda alınan bir ilacın t saat sonra kanda kalan miktarı (mg) ölçülmüştür. Miktar, eşit zaman aralıklarında aynı oranda azalmaktadır.',
       S(F(25, 2), 25, 50, 75, 100), dogru=ilac(24), sekil=grafik(g, 't', 'mg'),
       sor='Buna göre 24. saatte kanda kaç mg ilaç kalır?',
       cozum='Her 6 saatte yarıya iner; 24 saatte 4 kez: 400 : 16 = 25.')

# 13
boy = dizi(16, F(3, 2), 5)
assert boy[:3] == [16, 24, 36]
T.soru('Bir bitkinin boyu her hafta, bir önceki haftaki boyunun %50’si kadar uzamaktadır.',
       S(48, 54, 72, 81, 96), dogru=boy[4],
       sekil=tablo(['Hafta', 0, 1, 2], ['Boy (cm)', 16, 24, 36]),
       sor='Buna göre 4. haftanın sonunda bitkinin boyu kaç cm olur?',
       cozum='r = 3/2 → 16 · (3/2)⁴ = 81.')


# 14 — iç içe kareler
def orta(p):
    return [((p[i][0] + p[(i + 1) % len(p)][0]) / 2, (p[i][1] + p[(i + 1) % len(p)][1]) / 2) for i in range(len(p))]


def alan(p):
    return abs(sum(p[i][0] * p[i - 1][1] - p[i - 1][0] * p[i][1] for i in range(len(p)))) / 2


p = [(0, 0), (16, 0), (16, 16), (0, 16)]
kareler = [p]
for _ in range(5):
    kareler.append(orta(kareler[-1]))
c = Cizim(190, 166)
for i, k in enumerate(kareler[:3]):
    c.cokgen([(25 + x * 8.75, 3 + y * 8.75) for x, y in k], dolgu=(ACIK, DOLGU, '#c3ceff')[i])
c.yazi(95, 161, '16 cm', 12)
T.soru('Kenarı 16 cm olan bir karenin kenarlarının orta noktaları birleştirilerek yeni bir kare çiziliyor ve aynı işlem her yeni karede tekrarlanıyor.',
       S(8, 16, 32, 64, 128), dogru=F(round(alan(kareler[5]))), sekil=c.svg(),
       sor='En dıştaki kare 1. kare olduğuna göre 6. karenin alanı kaç cm²’dir?',
       cozum='Alan her adımda yarıya iner: 256 · (1/2)⁵ = 8.')

# 15
a1, r = tek([(F(12, 1 + r), r) for r in range(1, 20) if F(12, 1 + r) * (r ** 2 + r ** 3) == 108])
a = dizi(a1, r, 4)
T.soru('Ortak çarpanı pozitif olan bir (aₙ) geometrik dizisinde<div class="mb">a₁ + a₂ = 12 &nbsp;ve&nbsp; a₃ + a₄ = 108</div><p>olduğuna göre a₂ + a₃ toplamı kaçtır?</p>',
       S(27, 30, 36, 48, 90), dogru=a[1] + a[2],
       cozum='r²(a₁ + a₂) = a₃ + a₄ → r = 3, a₁ = 3 → 9 + 27 = 36.')

# 16 — işaret değiştiren dizi
pts = [(1, 1), (2, -2), (3, 4), (4, -8)]
g = Graf(0, 4.5, -9.5, 6, 46, 11, pay=24)
nokta_oku(g, pts, ust_x=(2, 4))
ilk = tuple(y for _, y in pts)
adaylar = [('(−2)<sup>n</sup>', lambda n: (-2) ** n), ('(−2)<sup>n−1</sup>', lambda n: (-2) ** (n - 1)),
           ('−2<sup>n−1</sup>', lambda n: -2 ** (n - 1)), ('(−1)<sup>n</sup> · 2<sup>n−1</sup>', lambda n: (-1) ** n * 2 ** (n - 1)),
           ('4 − 3n', lambda n: 4 - 3 * n)]
T.soru('Bir (aₙ) geometrik dizisinin ilk dört terimi aşağıdaki grafikte verilmiştir.',
       [(ad, tuple(f(n) for n in range(1, 5)) == ilk) for ad, f in adaylar], dogru=True,
       sekil=grafik(g, 'n', 'aₙ'), sor='Buna göre dizinin genel terimi aşağıdakilerden hangisidir?',
       cozum='a₁ = 1 ve r = −2 → aₙ = (−2)<sup>n−1</sup>.')

# 17
d = tek([d for d in range(1, 60) if (5 + 3) ** 2 == (5 - d + 1) * (5 + d + 9)])
s = [5 - d + 1, 8, 5 + d + 9]
assert geo(s)
T.soru('Toplamları 15 olan a, b, c sayıları, ortak farkı pozitif olan bir aritmetik dizinin ardışık terimleridir. a + 1, b + 3, c + 9 sayıları ise bir geometrik dizinin ardışık terimleridir.<br>Buna göre bu geometrik dizinin ortak çarpanı kaçtır?',
       S(F(1, 2), F(3, 2), 2, 3, 4), dogru=F(s[1], s[0]),
       cozum='b = 5; 8² = (6 − d)(14 + d) → d = 2 → 4, 8, 16 → r = 2.')


# 18 — Koch
def koch(p):
    q = []
    for i in range(len(p)):
        (ax, ay), (bx, by) = p[i], p[(i + 1) % len(p)]
        ux, uy = (bx - ax) / 3, (by - ay) / 3
        cs, sn = .5, math.sqrt(3) / 2
        q += [(ax, ay), (ax + ux, ay + uy), (ax + ux + ux * cs - uy * sn, ay + uy + ux * sn + uy * cs),
              (ax + 2 * ux, ay + 2 * uy)]
    return q


kon = lambda p: abs(sum(p[i - 1][0] * p[i][1] - p[i][0] * p[i - 1][1] for i in range(len(p)))) / 2
ucgen = [(0, 0), (1, 0), (.5, -math.sqrt(3) / 2)]   # ekranda y aşağı: tepe yukarıda
sekiller = [ucgen]
for _ in range(4):
    sekiller.append(koch(sekiller[-1]))
assert kon(sekiller[1]) > kon(ucgen)   # çıkıntılar dışa doğru
c = Cizim(300, 124)
for i, p in enumerate(sekiller[:3]):
    ox, w = 8 + i * 100, 84
    c.cokgen([(round(ox + x * w, 2), round(75 + y * w, 2)) for x, y in p], k=1.3)
    c.yazi(ox + w / 2, 119, f'{i + 1}. adım', 11)
T.soru('Bir eşkenar üçgenin her kenarı üç eş parçaya ayrılıp ortadaki parçanın üzerine dışa doğru eşkenar üçgen çiziliyor ve ortadaki parça siliniyor. İşlem her adımda yeni şeklin bütün kenarlarına uygulanıyor.',
       S(192, 240, 384, 768, 3072), dogru=F(len(sekiller[4])), sekil=c.svg(),
       sor='Buna göre 5. adımdaki şeklin kaç kenarı vardır?',
       cozum='Kenar sayısı her adımda 4 katına çıkar: 3 · 4⁴ = 768.')


# 19 — Sierpinski
def sier(p, n):
    if n == 0:
        return [p]
    m = orta(p)
    return (sier([p[0], m[0], m[2]], n - 1) + sier([m[0], p[1], m[1]], n - 1) + sier([m[2], m[1], p[2]], n - 1))


c = Cizim(300, 100)
for i in range(3):
    ox, w = 8 + i * 100, 84
    for u in sier([(ox, 76), (ox + w, 76), (ox + w / 2, 76 - w * math.sqrt(3) / 2)], i):
        c.cokgen([(round(x, 2), round(y, 2)) for x, y in u], dolgu='#8fa2ee', k=1.1)
    c.yazi(ox + w / 2, 96, f'{i + 1}. adım', 11)
T.soru('Boyalı bir eşkenar üçgenin kenar orta noktaları birleştirilip ortadaki üçgenin boyası siliniyor. Sonraki her adımda, kalan boyalı üçgenlerin her birine aynı işlem uygulanıyor.',
       S(18, 36, 81, 162, 243), dogru=F(len(sier([(0, 0), (1, 0), (0, 1)], 5))), sekil=c.svg(),
       sor='Buna göre 6. adımda kaç boyalı üçgen vardır?',
       cozum='1, 3, 9, … → a₆ = 3⁵ = 243.')

# 20
n = tek([n for n in range(1, 20) if sum(5 * 2 ** i for i in range(n)) == 315])
T.soru('Ali kumbarasına ilk ay 5 TL, sonraki her ay bir önceki ayda attığının 2 katı kadar para atıyor.<br>Buna göre Ali’nin kumbarasındaki toplam para kaçıncı ayın sonunda 315 TL olur?',
       S(5, 6, 7, 8, 63), dogru=F(n),
       cozum='5(2<sup>n</sup> − 1) = 315 → 2<sup>n</sup> = 64 → n = 6.')

# 21
h = dizi(64, F(1, 2), 4)
T.soru('64 m yükseklikten bırakılan bir top, yere her çarpışında bir önceki yüksekliğin yarısı kadar yükselmektedir.<br>Buna göre top yere 4. kez çarptığı ana kadar toplam kaç metre yol alır?',
       S(120, 144, 168, 176, 240), dogru=h[0] + 2 * sum(h[1:]),
       cozum='64 + 2(32 + 16 + 8) = 176.')

# 22
carp = math.prod(2 ** n for n in range(1, 11))
T.soru('İlk terimi 2 ve ortak çarpanı 2 olan bir (aₙ) geometrik dizisi veriliyor.<br>Buna göre log₂(a₁ · a₂ · … · a₁₀) değeri kaçtır?',
       S(10, 45, 46, 50, 55), dogru=F(carp.bit_length() - 1),
       cozum='Çarpım 2<sup>1+2+…+10</sup> = 2⁵⁵ → 55.')

# 23 — tablo
r = tek([r for r in (F(3, 2), F(-3, 2), F(9, 4)) if 12 * r ** 2 == 27 and r > 0])
T.soru('Pozitif terimli bir (aₙ) geometrik dizisinin bazı terimleri aşağıdaki tabloda verilmiştir.',
       S(32, F(69, 2), 36, 39, F(81, 2)), dogru=27 * r,
       sekil=tablo(['n', 1, 2, 3, 4, 5], ['aₙ', '', 12, '', 27, '?']),
       sor='Buna göre a₅ kaçtır?',
       cozum='r² = 27/12 = 9/4 → r = 3/2 → a₅ = 27 · 3/2 = 81/2.')

# 24
Sn = lambda n: 2 * 3 ** n - 2
assert geo([Sn(n) - Sn(n - 1) for n in range(1, 8)])
T.soru('Bir geometrik dizinin ilk n teriminin toplamı<div class="mb">S<sub>n</sub> = 2 · 3<sup>n</sup> − 2</div><p>olduğuna göre dizinin 4. terimi kaçtır?</p>',
       S(36, 52, 54, 108, 160), dogru=F(Sn(4) - Sn(3)),
       cozum='a₄ = S₄ − S₃ = 160 − 52 = 108.')

# 26
kok3 = [(a, r) for a in range(1, 27) for r in [F(k, 6) for k in range(7, 61)]
        if a * a * r * a * r * r == 216 and a * (1 + r + r * r) == 26]
a1, r = tek(kok3)
T.soru('Artan ve pozitif terimli bir geometrik dizinin ilk üç teriminin çarpımı 216, toplamı 26’dır.<br>Buna göre dizinin 5. terimi kaçtır?',
       S(2, 18, 54, 81, 162), dogru=a1 * r ** 4,
       cozum='a₂³ = 216 → a₂ = 6; 6/r + 6r = 20 → r = 3, a₅ = 162.')

# 27 — grafik
deger = dizi(640, F(3, 4), 12)
pts = [(0, 640), (1, 480), (2, 360)]
assert all(deger[t] == v for t, v in pts)
g = Graf(0, 3.6, 0, 700, 52, .21, pay=40)
nokta_oku(g, pts)
T.soru('Bir otomobilin değeri (bin TL) her yıl aynı oranda azalmaktadır. Grafikte satın alındığı andaki ve ilk iki yılın sonundaki değerleri verilmiştir.',
       S(1, 2, 3, 4, 5), dogru=F(min(t for t, v in enumerate(deger) if v < 200)), sekil=grafik(g, 'yıl', 'bin TL'),
       sor='Buna göre otomobilin değeri ilk kez kaçıncı yılın sonunda 200 bin TL’nin altına düşer?',
       cozum='Her yıl 3/4 katı: 640, 480, 360, 270, 202,5, ≈151,9 → 5. yıl.')

# 25
gun = min(n for n in range(1, 40) if 2 ** (n - 1) > 100 * n)
T.soru('A işindeki günlük kazançlar (TL) bir aritmetik, B işindeki günlük kazançlar (TL) bir geometrik dizi oluşturmaktadır. İlk üç günün kazançları tabloda verilmiştir.',
       S(10, 11, 12, 13, 14), dogru=F(gun),
       sekil=tablo(['Gün', 1, 2, 3, '…'], ['A işi', 100, 200, 300, '…'], ['B işi', 1, 2, 4, '…']),
       sor='Buna göre B işinin günlük kazancı ilk kez kaçıncı gün A işininkinden fazla olur?',
       cozum='100n &lt; 2<sup>n−1</sup>: n = 11’de 1100 &gt; 1024, n = 12’de 1200 &lt; 2048 → 12.')

# 28
n = min(n for n in range(40) if F(1, 10) * 2 ** n > 50)
T.soru('Kalınlığı 0,1 mm olan bir kâğıt art arda ikiye katlanıyor ve her katlamada toplam kalınlık iki katına çıkıyor.<br>Buna göre kalınlığın 5 cm’yi geçmesi için kâğıt en az kaç kez katlanmalıdır?',
       S(5, 6, 7, 8, 9), dogru=F(n),
       cozum='0,1 · 2<sup>n</sup> &gt; 50 → 2<sup>n</sup> &gt; 500 → n = 9.')

# 29
dg = []
for ad, f in zip(ROMA, (lambda a, i: a[i] * a[i + 1], lambda a, i: a[i] + a[i + 1], lambda a, i: a[i] + 2)):
    if all(geo([f(a, i) for i in range(6)]) for a in (dizi(1, 2, 8), dizi(5, F(1, 3), 8), dizi(2, 7, 8))):
        dg.append(ad)
T.soru('(aₙ) pozitif terimli ve ortak çarpanı 1’den farklı bir geometrik dizidir. Genel terimleri'
       + onculler('a<sub>n</sub> · a<sub>n+1</sub>', 'a<sub>n</sub> + a<sub>n+1</sub>', 'a<sub>n</sub> + 2')
       + '<p>olan dizilerden hangileri <b>her zaman</b> geometrik dizidir?</p>',
       onc_sik(dg, [('Yalnız I', ['I']), ('I ve II', ['I', 'II']), ('I ve III', ['I', 'III']),
                    ('II ve III', ['II', 'III']), ('I, II ve III', ROMA)]), dogru=True,
       cozum='I’in oranı r², II’nin oranı r’dir; III’te sabit eklemek oranı bozar.')

# 30 — log grafiği
pts = [(1, 5), (2, 3), (3, 1)]
u = [F(2) ** y for _, y in pts]
assert geo(u)
g = Graf(0, 3.6, 0, 6, 50, 20, pay=26)
nokta_oku(g, pts)
T.soru('Pozitif terimli bir (aₙ) geometrik dizisi için <span style="white-space:nowrap">(n, log₂aₙ)</span> noktalarının ilk üçü aşağıda verilmiştir.',
       S(F(1, 2), 1, 2, 4, 8), dogru=u[2] * u[2] / u[1], sekil=grafik(g, 'n', 'log₂aₙ'),
       sor='Buna göre a₄ kaçtır?',
       cozum='a₁ = 32, a₂ = 8, a₃ = 2 → r = 1/4 → a₄ = 1/2.')

T.yaz(D)
