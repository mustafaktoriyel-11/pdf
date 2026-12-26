"""TYT Geometri: Doğruda Açılar testi (30 soru)."""
import os, sys
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak')); sys.dont_write_bytecode = True
from tyt_yardim import *

T = Geometri('tyt-dogruda-acilar-yeni-nesil-test', 'Doğruda Açılar',
        ['Komşu, tümler ve bütünler açılar', 'Ters açılar', 'Açıortay', 'Paralel iki doğru', 'Kırık çizgiler'], 20)
def bul(f, a=1, b=180):
    s = [x for x in range(a, b) if f(x)]
    assert len(s) == 1, s
    return s[0]
der = lambda v: f'{yaz_sayi(v)}°'
def soru(m, d, c, sekil='', sor='x kaç derecedir?', adim=5, aday=()):
    T.n(m, d, c, sekil, sor, adim=adim, yaz=der, aday=aday)

soru('Bir açının tümleri 35°’dir.', 55, '90 − 35 = 55°.', sor='Bu açı kaç derecedir?', aday=[145])
soru('Bütünleri, kendisinin 3 katından 20° fazla olan açı kaç derecedir?', bul(lambda x: 180 - x == 3 * x + 20), '180 − x = 3x + 20 → x = 40°.', sor='')
soru('Tümler iki açının farkı 18°’dir.', 54, '(90 + 18)/2 = 54°.', sor='Büyük açı kaç derecedir?', adim=9, aday=[36])
x = bul(lambda x: (2*x + 10) + (3*x - 5) == 180)
soru('Aşağıda bir doğru üzerindeki komşu iki açı verilmiştir.', x, f'5x + 5 = 180 → x = {x}°.', isinlar([0, 3*x - 5, 180], [(0, 1, '3x − 5°'), (1, 2, '2x + 10°', 34)]), adim=5)
x = bul(lambda x: 40 + x + 75 == 180)
soru('Şekilde O noktasından çıkan ışınlar bir doğrunun aynı tarafındadır.', x, f'x = 180 − 115 = {x}°.', isinlar([0, 40, 115, 180], [(0, 1, '40°'), (1, 2, 'x', 30), (2, 3, '75°')]))
x = bul(lambda x: 3*x + 4*x + 5*x == 360)
soru('Bir noktanın çevresindeki üç açı şekildeki gibidir.', 5*x, f'12x = 360 → x = {x}; en büyük açı {5*x}°.',
     isinlar([0, 90, 210], [(0, 1, '3x'), (1, 2, '4x'), (2, 0, '5x')], 260, 160, (130, 80), 72), 'En büyük açı kaç derecedir?', adim=10)
x = bul(lambda x: 4*x - 20 == 2*x + 30)
a = 4*x - 20
soru('Şekilde iki doğru bir noktada kesişmektedir.', x, f'Ters açılar eşit: 4x − 20 = 2x + 30 → x = {x}°.',
     isinlar([0, a, 180, 180 + a], [(0, 1, '4x − 20°'), (2, 3, '2x + 30°')], 260, 150, (130, 75), 75))
soru('Şekilde iki doğru kesişmektedir.', 180 - 56, '180 − 56 = 124°.', isinlar([0, 56, 180, 236], [(0, 1, '56°'), (1, 2, 'x', 28)], 260, 140, (130, 70), 70), aday=[56, 34])
soru('AOB açısı 128°’dir. [OC bu açının açıortayı, [OD ise BOC açısının açıortayıdır.', 32, '128/4 = 32°.', sor='BOD açısı kaç derecedir?', adim=4, aday=[64, 96])
soru('Bütünler iki komşu açının açıortayları arasındaki açı kaç derecedir?', 90, '180/2 = 90°.', isinlar([0, 35, 70, 125, 180], [(0, 1, 'a'), (1, 2, 'a'), (2, 3, 'b', 30), (3, 4, 'b', 30)]) , sor='', adim=10, aday=[60, 120])
soru('Saat tam 04.00’te akrep ile yelkovan arasındaki küçük açı kaç derecedir?', 120, '4 · 30° = 120°.', sor='', adim=15, aday=[90, 150])
# paralel doğrular: tek kesen
def kesen(a, ust_yazi, alt_yazi, ust_yon, alt_yon):
    ust, alt = 30, 120
    xa = 160; xb = xa - (alt - ust) / math.tan(math.radians(a))
    A, B = (xa, ust), (xb, alt)
    c = Cizim(270, 152)
    for y, ad in ((ust, 'd₁'), (alt, 'd₂')):
        c.cizgi(8, y, 258, y); c.yazi(262, y - 6, ad, 12)
    U, L = uc(A, a, 26), uc(B, 180 + a, 26)
    c.cizgi(*U, *L, MAVI, 2)
    yay(c, A, *ust_yon(a), ust_yazi, 17); yay(c, B, *alt_yon(a), alt_yazi, 17)
    return c.svg()
alt_sag = lambda a: (0, a); ust_sag = lambda a: (0, a); ust_alt_sol = lambda a: (180, 180 + a); ust_alt_sag = lambda a: (180 + a, 360)
soru('Şekilde d₁ // d₂’dir.', 65, 'Yöndeş açılar eşittir: 65°.', kesen(65, 'x', '65°', ust_sag, alt_sag), aday=[115, 25])
soru('Şekilde d₁ // d₂’dir.', 72, 'İç ters açılar eşittir: 72°.', kesen(72, 'x', '72°', ust_alt_sol, alt_sag), aday=[108, 18])
x = bul(lambda x: x + 110 == 180)
soru('Şekilde d₁ // d₂’dir.', x, 'Karşı durumlu açılar bütünlerdir: 70°.', kesen(110, 'x', '110°', ust_alt_sag, alt_sag), aday=[110])
x = bul(lambda x: (3*x + 10) == (5*x - 30))
soru('Şekilde d₁ // d₂’dir.', x, f'İç ters açılar: 3x + 10 = 5x − 30 → x = {x}°.', kesen(3*x + 10, '3x + 10°', '5x − 30°', ust_alt_sol, alt_sag))
x = bul(lambda x: (2*x + 30) + (x + 30) == 180)
soru('Şekilde d₁ // d₂’dir.', x, f'3x + 60 = 180 → x = {x}°.', kesen(x + 30, '2x + 30°', 'x + 30°', ust_alt_sag, alt_sag))
# kırık çizgiler
def zz(a, b, y1, y2, ym, cevap, coz, adim=5, aday=()):
    soru('Şekilde d₁ // d₂’dir.', cevap, coz, zigzag(a, b, y1, y2, ym), adim=adim, aday=aday)
zz(35, 45, '35°', '45°', 'x', 80, '35 + 45 = 80°.', aday=[100])
zz(40, 55, '40°', 'x', '95°', 55, 'x = 95 − 40 = 55°.', aday=[85])
zz(52, 38, 'x', '38°', '90°', 52, 'x = 90 − 38 = 52°.')
x = bul(lambda x: x + (x + 20) == 100)
zz(x, x + 20, 'x', 'x + 20°', '100°', x, f'2x + 20 = 100 → x = {x}°.')
x = bul(lambda x: 2*x + 3*x == 110)
zz(2*x, 3*x, '2x', '3x', '110°', x, f'5x = 110 → x = {x}°.', adim=2)
def kirik2(yonler, uzun, yazilar):
    """d₁'den d₂'ye iki kırılmalı yol. yonler: üç parçanın yönü (derece)."""
    p = [(130, 24)]
    dy = [math.sin(math.radians(t)) for t in yonler]
    boy = [u * 106 / sum(-a * b for a, b in zip(dy, uzun)) for u in uzun]
    for t, l in zip(yonler, boy):
        p.append(uc(p[-1], t, l))
    ya = []
    for i, yazi in enumerate(yazilar):
        if i == 0: a, b = 180, yon(p[0], p[1])
        elif i == 3: a, b = 0, yon(p[3], p[2])
        else: a, b = yon(p[i], p[i-1]), yon(p[i], p[i+1])
        if (b - a) % 360 > 180: a, b = b, a
        ya.append((i, (a, b), yazi))
    return paralel(p, ya, 270, 154, 24, 130)
def yardimci(a1, a2, a3):
    """yönler: 180+a1, 360−a2, 180+a3 → açılar a1, a1+a2, a2+a3, a3."""
    return [180 + a1, 360 - a2, 180 + a3]
for (a1, a2, a3), bilinmeyen in (((35, 40, 50), 3), ((45, 30, 40), 2), ((30, 50, 35), 1)):
    v = [a1, a1 + a2, a2 + a3, a3]
    y = [f'{t}°' for t in v]; d = v[bilinmeyen]; y[bilinmeyen] = 'x'
    soru('Şekilde d₁ // d₂’dir.', d, 'Sola bakan açıların toplamı sağa bakanlara eşittir: '
         f'{v[0]}° + {v[2]}° = {v[1]}° + {v[3]}° → x = {d}°.', kirik2(yardimci(a1, a2, a3), [1, 1.2, 1], y), adim=5)
    assert v[0] + v[2] == v[1] + v[3]
def kalem(a, b, yz):
    """d₁ ve d₂'den sağdaki noktaya: üç açı toplamı 360."""
    K = (170, 24 + 106 * math.tan(math.radians(180 - a)) / (math.tan(math.radians(180 - a)) + math.tan(math.radians(180 - b))))
    P = (K[0] - (K[1] - 24) / math.tan(math.radians(180 - a)), 24)
    R = (K[0] - (130 - K[1]) / math.tan(math.radians(180 - b)), 130)
    return paralel([P, K, R], [(0, (180, yon(P, K)), yz[0]), (1, (yon(K, P), yon(K, R)), yz[1]), (2, (yon(R, K), 180), yz[2])], 270, 154, 24, 130)
def kalem_soru(a, b, bil):
    v = [a, 360 - a - b, b]
    y = [f'{t}°' for t in v]; d = v[bil]; y[bil] = 'x'
    soru('Şekilde d₁ // d₂’dir.', d, f'Üç açının toplamı 360°: x = {d}°.', kalem(a, b, y), adim=5)
kalem_soru(130, 140, 1)
kalem_soru(125, 135, 2)
soru('d₁ // d₂ olmak üzere iki paralel doğruyu bir kesen kesiyor. Aynı tarafta kalan iki iç açının açıortayları arasındaki açı kaç derecedir?', 90,
     'İç açılar toplamı 180°, yarıları toplamı 90° → kalan 90°.', sor='', adim=15, aday=[60, 180])
x = bul(lambda x: x + 2*x + 3*x == 180)
soru('Bir doğru üzerindeki komşu üç açının ölçüleri sırasıyla 1, 2 ve 3 ile orantılıdır.', x, f'6k = 180 → {x}°.', isinlar([0, 30, 90, 180], [(0, 1, 'k'), (1, 2, '2k', 30), (2, 3, '3k')]), 'En küçük açı kaç derecedir?')
soru('Şekilde bir doğrunun aynı tarafındaki üç açıdan ortadaki dik açıdır.', 180 - 90 - 38, '180 − 90 − 38 = 52°.', isinlar([0, 38, 128, 180], [(0, 1, '38°', 30), (1, 2, '', 22), (2, 3, 'x', 28)]), aday=[38])
soru('Şekilde bir doğru üzerindeki iki komşu açıdan x, diğerinden 40° fazladır.', 110, '(180 + 40)/2 = 110°.',
     isinlar([0, 70, 180], [(0, 1, ''), (1, 2, 'x', 30)]), 'x kaç derecedir?', aday=[70, 140])
T.yaz(D)
