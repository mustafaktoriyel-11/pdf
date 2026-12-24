"""TYT EBOB – EKOK konu özeti (mavi tema, 10 kutu, 5 sayfa). Kullanım: python3 uret.py  ->  konu-ozeti.html"""
import os, sys
from math import gcd, lcm, isqrt
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.dont_write_bytecode = True
from ayt_ozet import *

PID = 'tyt-ebob-ekok-konu-ozeti'
ACIK, ACIKT = '#e6ebff', '#fdeedc'


# ---------- SVG yardımcıları ----------
def svg(w, h, *g):
    return f'<svg class="graf" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{"".join(g)}</svg>'


def yz(x, y, m, renk=LACIVERT, boy=14, hiza='middle'):
    return (f'<text x="{x:g}" y="{y:g}" text-anchor="{hiza}" font-family="DejaVu Sans" font-size="{boy}" '
            f'font-weight="700" fill="{renk}">{m}</text>')


def cz(a, b, c, d, renk='#222', k=1.3, kesik=False):
    ek = ' stroke-dasharray="4 3"' if kesik else ''
    return f'<line x1="{a:g}" y1="{b:g}" x2="{c:g}" y2="{d:g}" stroke="{renk}" stroke-width="{k}"{ek}/>'


def dk(x, y, w, h, dolgu=ACIK, renk=MAVI, k=1.5):
    return f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" fill="{dolgu}" stroke="{renk}" stroke-width="{k}"/>'


def cm(x, y, r=4.5, dolgu=MAVI, renk=MAVI):
    return f'<circle cx="{x:g}" cy="{y:g}" r="{r}" fill="{dolgu}" stroke="{renk}" stroke-width="1.6"/>'


def olcu(x1, x2, y, m):
    return cz(x1, y, x2, y, GRI, 1.1) + cz(x1, y - 4, x1, y + 4, GRI) + cz(x2, y - 4, x2, y + 4, GRI) + yz((x1 + x2) / 2, y - 6, m, boy=13)


def asallar(n):
    p, r = 2, []
    while n > 1:
        if n % p == 0:
            r.append(p); n //= p
        else:
            p += 1
    return r


def bolenler(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def asal(n):
    return n > 1 and len(bolenler(n)) == 2


# ================= 1. Asal çarpanlar =================
assert asallar(84) == [2, 2, 3, 7]
g = [cz(a, b, c, d, GRI) for a, b, c, d in
     ((118, 27, 76, 41), (134, 27, 176, 41), (168, 65, 134, 79), (188, 65, 222, 79), (214, 103, 180, 117), (234, 103, 268, 117))]
for x, y, m in ((126, 21, 84), (182, 59, 42), (228, 97, 21)):
    g.append(yz(x, y, m, boy=16))
for x, y, m in ((66, 59, 2), (124, 97, 2), (170, 135, 3), (278, 135, 7)):
    g.append(cm(x, y - 6, 15, ACIKT, TURUNCU) + yz(x, y, m, boy=16))
G1 = svg(300, 146, *g)

assert asallar(504) == [2] * 3 + [3] * 2 + [7] and sum(asallar(504).count(p) for p in (2, 3, 7)) == 6
n1 = next(n for n in range(1, 1000) if isqrt(150 * n) ** 2 == 150 * n)
assert n1 == 6
assert [p for p in bolenler(30) if asal(p)] == [2, 3, 5]
B1 = kutu(1, 'Asal Çarpanlara Ayırma', '1’den büyük her tam sayı, asal sayıların çarpımı olarak tek biçimde yazılır.',
    yandan(('<span>84 = 2<sup>2</sup> · 3 · 7</span>',), G1),
    ornek(1, 'a, b, c tam sayı ve 504 = 2<sup>a</sup> · 3<sup>b</sup> · 7<sup>c</sup> ise a + b + c kaçtır?',
          ['504 = 8 · 9 · 7 = 2<sup>3</sup> · 3<sup>2</sup> · 7', 'a + b + c = 3 + 2 + 1'], '6'),
    ornek(2, '150 · n bir tam kare ise pozitif n tam sayısı en az kaçtır?',
          ['150 = 2 · 3 · 5<sup>2</sup>', 'Tam karede bütün üsler çift olur.'], 'n = 2 · 3 = 6'),
    hata('30’un asal çarpanları', '1, 2, 3, 5', '2, 3, 5 (1 asal değil)'))

# ================= 2. EBOB =================
sat, a, b = [], 72, 120
for p in asallar(lcm(72, 120)):
    ortak = a % p == 0 and b % p == 0
    sat.append((a, b, p, ortak))
    a, b = a // p if a % p == 0 else a, b // p if b % p == 0 else b
sat.append((a, b, None, False))
assert (a, b) == (1, 1) and eval('*'.join(str(p) for *_, p, o in sat if o)) == gcd(72, 120) == 24
g = [cz(168, 6, 168, 18 * len(sat) + 2)]
for i, (a, b, p, o) in enumerate(sat):
    y = 17 + 18 * i
    g.append(yz(100, y, a, boy=15, hiza='end') + yz(152, y, b, boy=15, hiza='end'))
    if p:
        if o:
            g.append(cm(192, y - 5, 10, ACIKT, TURUNCU))
        g.append(yz(192, y, p, boy=15))
g.append(yz(214, 40, 'turuncu: ikisini de böler', TURUNCU, 12, 'start'))
G2 = svg(380, 132, *g)

assert gcd(2**4 * 3**2 * 5, 2**2 * 3**3 * 7) == 36
assert len(bolenler(18)) == 6 and all(len(set(bolenler(18 * x)) & set(bolenler(18 * y))) == 6 for x, y in ((1, 2), (3, 5), (4, 7)))
assert gcd(8, 15) == 1
B2 = kutu(2, 'En Büyük Ortak Bölen', 'EBOB, ortak asal çarpanların en küçük üslülerinin çarpımıdır.',
    yandan(('<span>EBOB(72, 120) = 2<sup>3</sup> · 3 = 24</span>',), G2),
    ornek(1, 'A = 2<sup>4</sup> · 3<sup>2</sup> · 5 ve B = 2<sup>2</sup> · 3<sup>3</sup> · 7 ise EBOB(A, B) kaçtır?',
          ['Ortak asallar: 2 ve 3', '2<sup>2</sup> · 3<sup>2</sup>'], '36'),
    ornek(2, 'a, b pozitif tam sayı ve EBOB(a, b) = 18 ise a ile b’nin kaç pozitif ortak böleni vardır?',
          ['Ortak bölenler, 18’in bölenleridir.', '1, 2, 3, 6, 9, 18'], '6'),
    hata('EBOB(8, 15)', 'Ortak asal yok, 0', 'Ortak bölen 1, EBOB = 1'))

# ================= 3. EKOK =================
assert asallar(60) == [2, 2, 3, 5] and asallar(126) == [2, 3, 3, 7] and gcd(60, 126) == 6 and lcm(60, 126) == 1260 == 2 * 5 * 2 * 3 * 3 * 7
g = [f'<circle cx="165" cy="98" r="78" fill="{MAVI}" fill-opacity=".09" stroke="{MAVI}" stroke-width="2"/>',
     f'<circle cx="265" cy="98" r="78" fill="{TURUNCU}" fill-opacity=".09" stroke="{TURUNCU}" stroke-width="2"/>',
     yz(125, 104, '2 · 5', boy=17), yz(215, 104, '2 · 3', boy=17), yz(305, 104, '3 · 7', boy=17),
     yz(82, 40, '60', MAVI, 17, 'end'), yz(348, 40, '126', TURUNCU, 17, 'start')]
G3 = svg(430, 180, *g)

assert lcm(2**3 * 3, 2 * 3**2 * 5) == 360
xs = [x for x in range(1, 1000) if lcm(x, 12) == 36]
assert xs == [9, 18, 36] and sum(xs) == 63
assert lcm(4, 6) == 12
B3 = kutu(3, 'En Küçük Ortak Kat', 'EKOK, bütün asal çarpanların en büyük üslülerinin çarpımıdır.',
    G3 + formul('EBOB = 2 · 3 = 6', 'EKOK = (2 · 5) · (2 · 3) · (3 · 7) = 1260'),
    ornek(1, 'A = 2<sup>3</sup> · 3 ve B = 2 · 3<sup>2</sup> · 5 ise EKOK(A, B) kaçtır?',
          ['En büyük üsler: 2<sup>3</sup>, 3<sup>2</sup>, 5', '8 · 9 · 5'], '360'),
    ornek(2, 'EKOK(x, 12) = 36 olan x pozitif tam sayılarının toplamı kaçtır?',
          ['36’yı böler ve 9’un katıdır:', 'x = 9, 18, 36'], '63'),
    hata('EKOK(4, 6)', '4 · 6 = 24', '2<sup>2</sup> · 3 = 12'))

# ================= 4. Bağıntı =================
d, x, y = 5, 3, 4
assert gcd(x, y) == 1 and gcd(15, 20) == d and lcm(15, 20) == d * x * y == 60
g = []
for adet, yy, ad, renk, dolgu in ((x, 26, 'a = 15', MAVI, ACIK), (y, 70, 'b = 20', TURUNCU, ACIKT), (x * y, 114, 'EKOK = 60', LACIVERT, '#fff')):
    g.append(yz(96, yy + 19, ad, renk, 14, 'end'))
    for i in range(adet):
        g.append(dk(106 + i * d * 7.5, yy, d * 7.5, 28, dolgu, renk))
        g.append(yz(106 + (i + .5) * d * 7.5, yy + 19, 5, renk, 13))
g.append(yz(106, 16, 'parça boyu = EBOB = 5', LACIVERT, 13, 'start'))
G4 = svg(570, 148, *g)

dler = [d for d in range(1, 100) for a in [d] for b in [10 * d] if a * b == 360 and lcm(a, b) == 10 * gcd(a, b)]
assert dler == [6]
ab = [(a, b) for a in range(1, 400) for b in range(1, 400) if 9 * a == 4 * b and lcm(a, b) == 180]
assert ab == [(20, 45)] and 20 + 45 == 65
assert 2 * 4 * 6 == 48 and gcd(2, 4, 6) * lcm(2, 4, 6) == 24
B4 = kutu(4, 'EBOB – EKOK Bağıntısı', 'a, b pozitif tam sayı ve EBOB = d ise a = d·x, b = d·y; x ile y aralarında asaldır.',
    G4 + formul('a · b = EBOB · EKOK', 'EKOK = d · x · y'),
    ornek(1, 'a, b pozitif tam sayı, a · b = 360 ve EKOK(a, b) = 10 · EBOB(a, b) ise EBOB(a, b) kaçtır?',
          ['360 = d · 10d', 'd<sup>2</sup> = 36'], 'd = 6'),
    ornek(2, f"a, b pozitif tam sayı, {kesir('a', 'b')} = {kesir(4, 9)} ve EKOK(a, b) = 180 ise a + b kaçtır?",
          ['a = 4d, b = 9d; EKOK = 36d = 180', 'd = 5, a = 20, b = 45'], 'a + b = 65'),
    hata('2, 4 ve 6 (üç sayı)', '48 = EBOB · EKOK', '48 ≠ 2 · 12'))

# ================= 5. EBOB ile parçalama =================
s, en, boy = 8, 40, 24
assert gcd(en, boy) == s and (en // s) * (boy // s) == 15
u = 4.5
g = [dk(80 + i * s * u, 30 + j * s * u, s * u, s * u) for i in range(5) for j in range(3)]
g.append(olcu(80, 80 + en * u, 21, '40 cm'))
g.append(yz(70, 30 + boy * u / 2 + 5, '24 cm', hiza='end'))
g.append(yz(80 + s * u / 2, 30 + s * u / 2 + 5, '8×8', boy=13))
G5 = svg(340, 142, *g)

boylar = [b for b in range(81, 100) if gcd(42, b) == 14]
assert boylar == [98]
cev = [2 * (a + b) for a in range(5, 200) for b in range(a, 200) if gcd(a, b) == 5 and (a // 5) * (b // 5) == 12]
assert min(cev) == 70
assert gcd(30, 42) == 6 and (30 // 6) * (42 // 6) == 35
B5 = kutu(5, 'EBOB ile Parçalama', 'Bütün, artmadan en büyük eş parçalara ayrılıyorsa parçanın boyutu EBOB’dur.',
    G5 + formul('kare kenarı d = EBOB(a, b)', f"kare sayısı = {kesir('a', 'd')} · {kesir('b', 'd')}"),
    ornek(1, 'Eni 42 cm olan kartonun boyu 80–100 cm arasında tam sayıdır. En büyük eş karelerin kenarı 14 cm ise boy kaçtır?',
          ['Boy 14’ün katı: 84 veya 98', 'EBOB(42, 84) = 42, EBOB(42, 98) = 14'], '98 cm'),
    ornek(2, 'Bir dikdörtgen, en büyük eş karelere ayrılınca kenarı 5 cm olan 12 kare oluşuyor. Çevresi en az kaç cm’dir?',
          ['5m, 5n: m·n = 12, aralarında asal', '(3, 4) en kısa: 2 · (15 + 20)'], '70 cm'),
    hata('30 × 42 cm’de en az eş kare', 'EBOB = 6 kare', '5 · 7 = 35 kare'))

# ================= 6. Eşit aralıklı dikim =================
g = []
for i in range(5):
    g.append(cm(30 + 60 * i, 62, 8, YESIL, YESIL))
g.insert(0, cz(30, 62, 270, 62, '#555', 2))
for i in range(4):
    g.append(olcu(30 + 60 * i, 90 + 60 * i, 40, 'd'))
g.append(yz(150, 92, 'Açık yol: 4 aralık, 5 ağaç', boy=13))
# kapalı: 3d x 2d dikdörtgen
g.append(dk(350, 12, 165, 110, '#fff', '#555', 2))
pts = [(350 + 55 * i, y) for i in range(4) for y in (12, 122)] + [(350, 67), (515, 67)]
assert len(pts) == 2 * (3 + 2)
g += [cm(px, py, 8, YESIL, YESIL) for px, py in pts]
g.append(yz(432, 147, 'Kapalı: 10 aralık, 10 ağaç', boy=13))
G6 = svg(550, 152, *g)

tel = [d for d in range(1, 46) if 30 % d == 0 and 45 % d == 0]
assert max(tel) == 15 and (30 + 45 + 30) // 15 + 1 == 8
say = {(2 * (40 + 64)) // d for d in range(2, 65) if 40 % d == 0 and 64 % d == 0}
assert len(say) == 3
assert len(range(0, 21, 5)) == 5
B6 = kutu(6, 'Eşit Aralıklı Dikim', 'Uçlarda ve köşelerde ağaç varsa aralık d her kenarı tam böler; en az ağaç için d = EBOB.',
    G6 + formul(f"iki uç dolu: {kesir('L', 'd')} + 1", f"iki uç boş: {kesir('L', 'd')} − 1", f"kapalı: {kesir('çevre', 'd')}"),
    ornek(1, '30 m × 45 m bahçenin 45 m’lik bir kenarı duvar. Diğer üç kenara, köşeler dahil, eşit aralıkla en az kaç direk dikilir?',
          ['d = 15; yol: 30 + 45 + 30 = 105 m', '105 : 15 + 1'], '8'),
    ornek(2, '40 m × 64 m arsanın köşelerine ve çevresine eşit aralıkla ağaç dikilecek. Aralık 1 m’den büyük tam sayıysa kaç farklı ağaç sayısı olur?',
          ['d, EBOB(40, 64) = 8’i böler.', 'd = 2, 4, 8'], '3'),
    hata('20 m yol, iki uç dolu, d = 5 m', '20 : 5 = 4 direk', '4 + 1 = 5 direk'))

# ================= 7. EKOK ile oluşturma =================
k = lcm(6, 8)
assert k == 24
u = 7
g = [dk(90 + i * 8 * u, 28 + j * 6 * u, 8 * u, 6 * u) for i in range(k // 8) for j in range(k // 6)]
g.append(olcu(90, 90 + k * u, 19, '24 cm'))
g.append(yz(80, 28 + k * u / 2 + 5, '24 cm', hiza='end'))
g.append(yz(90 + 4 * u, 28 + 3 * u + 5, '8×6', boy=14))
G7 = svg(348, 200, *g)

h = next(h for h in range(1, 1000) if h % 15 == 0 and h % 25 == 0)
assert h == 75 and h // 15 + h // 25 == 8
assert [b for b in range(10, 20) if (lcm(9, b) // 9) * (lcm(9, b) // b) == 12] == [12]
assert lcm(4, 6) == 12 and (12 // 4) * (12 // 6) == 6
B7 = kutu(7, 'EKOK ile Oluşturma', 'Eş parçalar aynı yönde dizilip en küçük kare ya da küp kuruluyorsa kenar EKOK’tur.',
    G7 + formul('kare kenarı k = EKOK(a, b)', f"parça sayısı = {kesir('k', 'a')} · {kesir('k', 'b')}"),
    ornek(1, 'Bir kuleye 15 cm, diğerine 25 cm yüksekliğinde kutular üst üste diziliyor. Boylar ilk kez eşitlendiğinde toplam kaç kutu kullanılmıştır?',
          ['EKOK(15, 25) = 75 cm', '75 : 15 + 75 : 25 = 5 + 3'], '8'),
    ornek(2, 'Kısa kenarı 9 cm olan 12 eş kart, aynı yönde dizilince en küçük kare oluşuyor. Uzun kenar 20 cm’den kısa tam sayıysa kaç cm’dir?',
          ['k : 9 = 4 ve k : b = 3 (aralarında asal)', 'k = 36, b = 36 : 3'], '12 cm'),
    hata('4 × 6 kartlarla en küçük kare', 'EKOK = 12 kart', '3 · 2 = 6 kart'))

# ================= 8. Periyodik olaylar =================
X = lambda t: 112 + 17 * t
g = []
for t in range(0, 25, 2):
    g.append(cz(X(t), 92, X(t), 99) + yz(X(t), 116, t, '#222', 12))
g.append(cz(X(0), 92, X(24), 92))
for p, yy, renk in ((4, 34, MAVI), (6, 66, TURUNCU)):
    g.append(cz(X(0), yy, X(24), yy, renk, 1.2) + yz(96, yy + 5, f'{p} dk’da bir', renk, 12, 'end'))
    g += [cm(X(t), yy, 6, renk, renk) for t in range(0, 25, p)]
for t in (0, 12, 24):
    g.append(f'<rect x="{X(t)-11}" y="20" width="22" height="60" rx="10" fill="none" stroke="{LACIVERT}" stroke-width="1.6" stroke-dasharray="4 3"/>')
g.append(yz(X(12), 13, 'birlikte', boy=12) + yz(X(24), 13, 'birlikte', boy=12))
assert [t for t in range(25) if t % 4 == 0 and t % 6 == 0] == [0, 12, 24]
G8 = svg(550, 122, *g)

A = lambda t: t % 4 < 3
Bb = lambda t: t % 6 < 4
assert sum(A(t) and Bb(t) for t in range(12)) == 6
assert sum(t % 9 == 0 or t % 12 == 0 for t in range(1, 101)) == 17
B8 = kutu(8, 'Periyodik Olaylar', 'Birlikte başlayan olaylar, periyotların EKOK’u kadar sonra yeniden birlikte başlar.',
    G8 + formul('buluşma aralığı = EKOK(a, b) &nbsp;(aynı birimle)'),
    ornek(1, 'A lambası 3 sn yanıp 1 sn, B lambası 4 sn yanıp 2 sn sönük kalıyor. Aynı anda yakıldıktan sonraki 12 sn’de kaç sn ikisi de yanar?',
          ['A: 0–3, 4–7, 8–11; B: 0–4, 6–10', 'Ortak: 3 + 1 + 2 sn'], '6 sn'),
    ornek(2, 'Ece 9, Can 12 günde bir yüzüyor. Bugün ikisi de yüzdü. Sonraki 100 günün kaçında en az biri yüzer?',
          ['9’un katı 11, 12’ninki 8 gün', 'Ortak (36’nın katı) 2: 11 + 8 − 2'], '17'),
    hata('3 sn yanıp 2 sn sönen lamba', 'Periyot EKOK(3, 2) = 6', 'Periyot 3 + 2 = 5 sn'))

# ================= 9. Kalanlı EBOB =================
assert 27 % 8 == 3 and 43 % 8 == 3 and gcd(27 - 3, 43 - 3) == 8
u = 9.5
g = []
for n, yy in ((27, 16), (43, 60)):
    g.append(yz(62, yy + 20, n, boy=15, hiza='end'))
    q = (n - 3) // 8
    for i in range(q):
        g.append(dk(72 + i * 8 * u, yy, 8 * u, 30) + yz(72 + (i + .5) * 8 * u, yy + 20, 8))
    g.append(dk(72 + q * 8 * u, yy, 3 * u, 30, ACIKT, TURUNCU) + yz(72 + q * 8 * u + 1.5 * u, yy + 20, 3))
G9 = svg(500, 98, *g)

en_b = max(d for d in range(6, 90) if 53 % d == 5 and 89 % d == 5)
assert en_b == 12
assert [d for d in range(1, 131) if 100 % d == 4 and 130 % d == 2] == [8, 16, 32]
assert 29 % 6 == 5 and 35 % 6 == 5 and 29 % 3 != 5
B9 = kutu(9, 'Kalanlı EBOB', 'a ve b’yi bölünce r, s kalanını veren sayı, a − r ile b − s’yi tam böler.',
    G9 + formul('bölen: EBOB(a − r, b − s)’nin böleni', 'bölen &gt; kalan'),
    ornek(1, '53 ve 89 sayılarını böldüğünde 5 kalanını veren en büyük doğal sayı kaçtır?',
          ['53 − 5 = 48, 89 − 5 = 84', 'EBOB(48, 84) = 12 &gt; 5'], '12'),
    ornek(2, '100’ü bölünce 4, 130’u bölünce 2 kalanını veren kaç doğal sayı vardır?',
          ['EBOB(96, 128) = 32', '4’ten büyük bölenleri: 8, 16, 32'], '3'),
    hata('29 ve 35’te kalan 5 ise bölen', '3 olabilir', 'Bölen &gt; 5 olmalı: 6'))

# ================= 10. Kalanlı EKOK =================
X = lambda t: 50 + 13 * t
g = [cz(X(0), 58, X(37), 58)]
for t in (0, 12, 24, 36):
    g.append(cz(X(t), 51, X(t), 65, '#222', 2) + yz(X(t), 82, t, '#222', 13))
for t, renk, ad in ((17, MAVI, 'n = 12 + 5'), (31, TURUNCU, 'n = 36 − 5')):
    g.append(cm(X(t), 58, 6, renk, renk) + yz(X(t), 82, t, renk, 13) + yz(X(t), 18, ad, renk, 13))
g.append(olcu(X(12), X(17), 44, '+5') + olcu(X(31), X(36), 44, '−5'))
G10 = svg(560, 90, *g)

assert 17 % 12 == 5 and 31 % 4 == 4 - 1 and 31 % 6 == 1 and (36 - 31) == 5
kl = {n % 36 for n in range(1, 2000) if n % 9 == 5 and n % 12 == 8}
assert kl == {32}
assert next(n for n in range(1, 1000) if n % 5 == 1 and n % 8 == 1 and n % 3 == 0) == 81
assert next(n for n in range(10, 100) if n % 6 == 2 and n % 8 == 2) == 26
B10 = kutu(10, 'Kalanlı EKOK', 'Kalanlar ya da (bölen − kalan) farkları eşitse sayı EKOK’un katlarına göre yazılır.',
    G10 + formul('kalan hep r: n = EKOK · t + r', 'fark hep f: n = EKOK · t − f', 't tam sayı, r &lt; bölen'),
    ornek(1, 'Bir doğal sayının 9’a bölümünden kalan 5, 12’ye bölümünden kalan 8’dir. 36’ya bölümünden kalan kaçtır?',
          ['Fark hep 4: n = 36t − 4', '36t − 4 = 36(t − 1) + 32'], '32'),
    ornek(2, '5’e ve 8’e bölününce 1 kalanını veren, 3’e tam bölünen en küçük pozitif tam sayı kaçtır?',
          ['n = 40t + 1: 1, 41, 81, …', '3’e bölünen ilk terim'], '81'),
    hata('6 ve 8’de kalan 2; en küçük iki basamaklı sayı', '6 · 8 + 2 = 50', 'EKOK: 24 + 2 = 26'))

yaz(D, PID, 'EBOB – EKOK', 'EBOB – EKOK – Konu Özeti',
    ['Asal çarpanlar', 'EBOB ve EKOK', 'EBOB · EKOK bağıntısı', 'Parçalama ve dikim', 'Oluşturma problemleri', 'Periyodik olaylar',
     'Kalanlı bölme'],
    '', 'EBOB – EKOK', [[B1, B2], [B3, B4], [B5, B6], [B7, B8], [B9, B10]], sinav='TYT')
