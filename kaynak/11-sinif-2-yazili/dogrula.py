#!/usr/bin/env python3
"""11. Sınıf 1. Dönem 2. Yazılıya Hazırlık Testi - bağımsız doğrulama.
test.html'deki şıkları ve cevap anahtarını okur; her sorunun doğru şıkkını Python ile (geometride koordinatlarla,
istatistikte şekildeki/tablodaki veri noktalarından) hesaplar, anahtarla karşılaştırır, diğer dört şıkkın YANLIŞ olduğunu denetler.
Kullanım: python3 dogrula.py   (sonuç: 30/30)"""
import re, os, math
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
html = open(os.path.join(HERE, 'test.html'), encoding='utf-8').read()

# ---------- ayrıştırma ----------
BLK = {int(n): b for n, b in re.findall(r'<div class="soru" id="q(\d+)">(.*?)<!--/q\1-->', html, re.S)}
assert sorted(BLK) == list(range(1, 31))

def clean(s):
    s = re.sub(r'<span class="frac"><span>(.*?)</span><span>(.*?)</span></span>', r'(\1)/(\2)', s)
    s = re.sub(r'<[^>]+>', '', s)
    return s.replace('&lt;', '<').replace('&gt;', '>').strip()

OPTS = {}
for n, b in BLK.items():
    o = re.findall(r'<div class="sik"><b>[A-E]\)</b> (.*?)</div>', b, re.S)
    assert len(o) == 5, n
    OPTS[n] = [clean(t) for t in o]
ak = html[html.index('<table class="anahtar">'):html.index('<div class="cozumler">')]
rows = re.findall(r'<tr>(.*?)</tr>', ak, re.S)
KEY = {}
for h, v in zip(rows[0::2], rows[1::2]):
    for a, k in zip(re.findall(r'<th>(\d+)</th>', h), re.findall(r'<td>([A-E])</td>', v)):
        KEY[int(a)] = k
assert len(KEY) == 30

def val(s):
    """'−3/4', '(2π)/(3)', '1', '5/4' -> float"""
    s = s.replace('−', '-').replace('π', '*pi').replace(',', '.')
    s = re.sub(r'(\d)\*pi', r'\1*pi', s)
    s = re.sub(r'(^|\()\*pi', r'\g<1>1*pi', s)
    return eval(s, {'pi': math.pi})

def points(gid):
    pts = re.findall(r'data-g="%s" data-x="([\d.\-]+)" data-y="([\d.\-]+)"' % gid, html)
    return [(float(a), float(b)) for a, b in pts]

def pearson(p):
    xs = [a for a, b in p]; ys = [b for a, b in p]; n = len(p)
    mx, my = sum(xs) / n, sum(ys) / n
    return sum((x - mx) * (y - my) for x, y in p) / math.sqrt(sum((x - mx) ** 2 for x in xs) * sum((y - my) ** 2 for y in ys))

CHECK = {}
def chk(n):
    def d(f): CHECK[n] = f; return f
    return d
def eq(o, v): return [abs(val(s) - v) < 1e-9 for s in o]

def ncross(n): return n * (n - 3) // 2
def dist(a, b): return math.hypot(a[0] - b[0], a[1] - b[1])
def shoelace(P): return abs(sum(P[i][0] * P[(i + 1) % len(P)][1] - P[(i + 1) % len(P)][0] * P[i][1] for i in range(len(P)))) / 2
def ang(p, a, b):
    u = (a[0] - p[0], a[1] - p[1]); v = (b[0] - p[0], b[1] - p[1])
    return math.degrees(math.acos((u[0] * v[0] + u[1] * v[1]) / (math.hypot(*u) * math.hypot(*v))))

@chk(1)
def _(o): return eq(o, [n for n in range(3, 40) if (n - 2) * 180 == 1440][0])
@chk(2)
def _(o): return eq(o, (8 - 2) * 180 / 8)
@chk(3)
def _(o):
    n = 360 // 40; return eq(o, ncross(n))
@chk(4)
def _(o): return eq(o, [n for n in range(3, 60) if ncross(n) == 54][0])
@chk(5)
def _(o):
    # Kavramsal: kare = 4 dik açı + karşılıklı kenarlar paralel -> dikdörtgen. Diğerlerinin karşıt örneği var:
    # dikdörtgen 2x1 kare değil; paralelkenar 60-120 dikdörtgen değil; eşkenar dörtgen 60-120 kare değil; yamuk (tek paralel çift) paralelkenar değil.
    assert 'kare' in o[4] and 'dikdörtgen' in o[4]
    return [False, False, False, False, True]
@chk(6)
def _(o):
    x = (180 - 45) / 3; A = 2 * x + 30; B = x + 15; assert A + B == 180
    return eq(o, A)
@chk(7)
def _(o):
    # ikizkenar yamuk koordinat: taban açısı 65 -> üst taban açıları 115
    t = math.radians(65); h = math.sin(t); A = (0, 0); B = (10, 0); D = (math.cos(t), h); C = (10 - math.cos(t), h)
    assert abs(dist(A, D) - dist(B, C)) < 1e-9
    assert abs(ang(A, B, D) - 65) < 1e-9
    return eq(o, round(ang(D, A, C)))
@chk(8)
def _(o):
    b = math.sqrt(13 ** 2 - 5 ** 2); return eq(o, round(5 * b, 9))
@chk(9)
def _(o):
    s = math.hypot(5, 12); return eq(o, 4 * s)
@chk(10)
def _(o):
    # Beşgenin açıları şekildeki etiketlerden: 100, 110, 120 ve 2x, x; toplamı 540. Koordinatla da kurulabilir (build'de kapandığı denetlendi).
    for a in ('100°', '110°', '120°', '2x'): assert a in BLK[10]
    x = (540 - 330) / 3; return eq(o, x)
@chk(11)
def _(o):
    A = (0, 0); B = (15, 0); D = (0, 12); C = (10, 12)
    assert abs(dist(B, C) - 13) < 1e-9 and abs(dist(D, C) - 10) < 1e-9 and abs(dist(A, B) - 15) < 1e-9
    assert abs(ang(A, B, D) - 90) < 1e-9 and C[1] == D[1] and A[1] == B[1]  # [AB] // [DC], AD ⟂ AB
    return eq(o, shoelace([A, B, C, D]))
@chk(12)
def _(o):
    P5 = [(math.cos(math.radians(90 + 72 * k)), math.sin(math.radians(90 + 72 * k))) for k in range(5)]
    A, B, C, D, E = P5
    # düzgün: tüm kenarlar eşit, iç açılar 108
    assert all(abs(dist(P5[i], P5[(i + 1) % 5]) - dist(A, B)) < 1e-9 for i in range(5))
    assert abs(ang(B, A, C) - 108) < 1e-9
    x1, y1 = A; x2, y2 = C; x3, y3 = B; x4, y4 = D
    den = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
    t = ((x1 - x3) * (y3 - y4) - (y1 - y3) * (x3 - x4)) / den
    P = (x1 + t * (x2 - x1), y1 + t * (y2 - y1))
    return eq(o, round(ang(P, B, C)))
@chk(13)
def _(o):
    O = (0, 0); u = (math.cos(math.radians(30)), math.sin(math.radians(30)))
    A = (-20, 0); C = (30, 0); B = (14 * u[0], 14 * u[1]); D = (-22 * u[0], -22 * u[1])
    assert abs(dist(A, C) - 50) < 1e-9 and abs(dist(B, D) - 36) < 1e-9 and abs(ang(O, B, C) - 30) < 1e-9
    assert abs(shoelace([A, B, C, D]) - 0.5 * 50 * 36 * math.sin(math.radians(30))) < 1e-9
    return eq(o, shoelace([A, B, C, D]))
@chk(14)
def _(o):
    ic = lambda n: (n - 2) * 180 / n
    return eq(o, [n for n in range(3, 40) if abs(2 * ic(8) + ic(n) - 360) < 1e-9][0])
@chk(15)
def _(o):
    n = 10; pairs = n * (n - 1) // 2; return eq(o, pairs - n)  # tüm çiftler - komşu çiftler
@chk(16)
def _(o):
    # I doğru (kare: 4 dik açı + 4 eşit kenar). II yanlış: deltoit. III doğru (tanım). IV yanlış: ikizkenar yamuk.
    # IV karşıt örneği: koordinatlar
    A = (0, 0); B = (6, 0); C = (5, 2); D = (1, 2)
    d1 = dist(A, C); d2 = dist(B, D); assert abs(d1 - d2) < 1e-9 and abs(dist(A, D) - dist(B, C)) < 1e-9
    assert ang(A, B, D) != 90  # dikdörtgen değil
    # II karşıt örneği: deltoit köşegenleri dik, kenarlar eşit değil
    A = (-9, 0); B = (0, 12); C = (16, 0); D = (0, -12)
    assert (C[0] - A[0]) * (D[0] - B[0]) + (C[1] - A[1]) * (D[1] - B[1]) == 0 and abs(dist(A, B) - dist(B, C)) > 1
    exp = ['Yalnız I', 'I ve III', 'I ve IV', 'II ve III', 'I, III ve IV']
    assert o == exp
    return [s == 'I ve III' for s in o]
@chk(17)
def _(o):
    A = (0, 0); B = (40, 0); C = (32, 6); D = (8, 6)
    assert abs(dist(A, D) - 10) < 1e-9 and abs(dist(B, C) - 10) < 1e-9 and abs(dist(D, C) - 24) < 1e-9 and abs(dist(A, B) - 40) < 1e-9
    return eq(o, shoelace([A, B, C, D]))
@chk(18)
def _(o):
    A = (-9, 0); B = (0, 12); C = (16, 0); D = (0, -12)
    assert abs(dist(A, B) - 15) < 1e-9 and abs(dist(C, B) - 20) < 1e-9 and abs(dist(B, D) - 24) < 1e-9 and abs(dist(A, D) - 15) < 1e-9
    return eq(o, shoelace([A, B, C, D]))
@chk(19)
def _(o):
    # Kavramsal: serpilme diyagramı iki NİCEL değişken ister. A: su (L) ve fatura (TL) nicel-nicel; diğerleri nitel içerir.
    nicel = [True, False, False, False, False]
    assert 'su tüketimi' in o[0] and 'cinsiyeti' in o[1] and 'göz rengi' in o[2] and 'şehir' in o[3] and 'renk' in o[4]
    return nicel
@chk(20)
def _(o):
    # Şekildeki noktalardan r hesapla; −0,9'a en yakın olan diyagram
    rs = {k: pearson(points('20' + k)) for k in ('I', 'II', 'III', 'IV')}
    assert all(len(points('20' + k)) == 12 for k in rs)
    best = min(rs, key=lambda k: abs(rs[k] + 0.9))
    assert rs['IV'] < -0.9 and rs['IV'] > -0.97 and rs['III'] > -0.6 and rs['I'] > 0.9 and abs(rs['II']) < 0.15, rs
    assert o[:4] == ['I', 'II', 'III', 'IV'] and o[4] == 'Hiçbiri'
    return [k == best for k in ('I', 'II', 'III', 'IV')] + [False]
@chk(21)
def _(o):
    tbl = re.search(r'<table class="tablo"[^>]*>(.*?)</table>', BLK[21], re.S).group(1)
    xs = [int(v) for v in re.findall(r'<th>(\d+)</th>', tbl)]
    ys = [int(v) for v in re.findall(r'<td>(\d+)</td>', tbl)]
    r = pearson(list(zip(xs, ys))); assert r < -0.99, r
    # r'ye en yakın seçenek (geçerli: |r - seçenek| <= 0.05 ve yön doğru), diğerleri uzak
    return [abs(val(s) - r) <= 0.05 for s in o]
@chk(22)
def _(o):
    # Kavramsal: korelasyon != nedensellik; ortak etken (sıcak hava). E doğru.
    exp = ['yol açtığı', "%86", 'hesap hatası', 'kesinlikle', 'üçüncü bir etken']
    assert all(e in s for e, s in zip(exp, o))
    return [False, False, False, False, True]
@chk(23)
def _(o):
    p = points('23'); r = pearson(p)
    assert len(p) == 9 and abs(r) < 1e-12, r
    # y, x'in karesel (ters U) fonksiyonu: doğrusal ilişki yok ama güçlü eğrisel ilişki var
    assert all(abs(y - (30 - (x - 5) ** 2)) < 1e-9 for x, y in p)
    exp = ['eğrisel', 'hiçbir ilişki', 'negatif', 'pozitif', 'hata']
    assert all(e in s for e, s in zip(exp, o))
    return [True, False, False, False, False]
@chk(24)
def _(o):
    p = points('24'); r = pearson(p); assert len(p) == 12 and r > 0.9
    m = re.search(r'r = (0,\d\d)', BLK[24]); assert abs(val(m.group(1)) - r) < 0.006, (m.group(1), r)
    I, II, III = True, False, True   # I: eğilim doğru (r>0); II: kesinlik iddiası yanlış; III: nedensellik kanıtlamaz doğru
    sets = {'Yalnız I': (I and not II and not III), 'Yalnız II': False, 'I ve II': I and II, 'II ve III': II and III, 'I ve III': I and III and not II}
    assert list(sets) == o
    return [sets[s] for s in o]
@chk(25)
def _(o):
    d = math.radians
    v = math.sin(d(150)) * math.cos(d(300)) + math.tan(d(225)); return eq(o, v)
@chk(26)
def _(o):
    x, y = -0.5, math.sqrt(3) / 2; assert abs(x * x + y * y - 1) < 1e-12
    th = math.atan2(y, x) % (2 * math.pi)
    assert 0 <= th < 2 * math.pi
    return eq(o, th)
@chk(27)
def _(o):
    s = 3 / 5; c = -math.sqrt(1 - s * s); assert math.pi / 2 < math.atan2(s, c) < math.pi
    return eq(o, s / c)
@chk(28)
def _(o):
    # f(x)=a sin(bx)+c: max 2, min -4, periyot pi
    mx, mn, T = 2, -4, math.pi
    a = (mx - mn) / 2; c = (mx + mn) / 2; b = 2 * math.pi / T
    f = lambda x: a * math.sin(b * x) + c
    xs = [i * math.pi / 2000 for i in range(2001)]
    assert abs(max(map(f, xs)) - 2) < 1e-6 and abs(min(map(f, xs)) + 4) < 1e-6 and abs(f(0) - f(math.pi)) < 1e-9
    return eq(o, a + b + c)
@chk(29)
def _(o):
    d = lambda t: 3 * math.sin(math.pi * t / 6) + 7
    ts = [i / 100 for i in range(0, 4801)]
    mn = min(d(t) for t in ts)
    tops = [t for t in ts[1:-1] if d(t) >= d(t - .01) and d(t) > d(t + .01) and d(t) > 9.99]
    T = tops[1] - tops[0]
    assert abs(mn - 4) < 1e-4 and abs(T - 12) < 0.02, (mn, T)
    exp = [(4, 12), (4, 6), (7, 12), (10, 12), (10, 6)]
    got = [tuple(int(v) for v in re.findall(r'(\d+)', s)) for s in o]
    assert got == exp, got
    return [abs(a - mn) < 1e-3 and abs(b - T) < 0.05 for a, b in exp]
@chk(30)
def _(o):
    h = lambda t: 11 + 10 * math.sin(math.pi * t / 15)
    ts = [i / 100 for i in range(0, 18001)]
    mx = max(h(t) for t in ts)
    pk = [t for t in ts[1:-1] if h(t) >= h(t - .01) and h(t) > h(t + .01) and h(t) > 20.99]
    T = pk[1] - pk[0]; tur = round(180 / T)
    assert abs(T - 30) < 0.02 and tur == 6 and abs(mx - 21) < 1e-3
    exp = [(3, 11), (3, 21), (6, 10), (12, 21), (6, 21)]
    got = [tuple(int(v) for v in re.findall(r'(\d+)', s)) for s in o]
    assert got == exp, got
    return [a == tur and abs(b - mx) < 1e-3 for a, b in exp]

ok = 0
for n in range(1, 31):
    truth = CHECK[n](OPTS[n])
    assert len(truth) == 5, n
    assert sum(1 for t in truth if t) == 1, 'Soru %d: tam bir doğru şık olmalı, hesap: %s' % (n, truth)
    hesap = 'ABCDE'[truth.index(True)]
    assert hesap == KEY[n], 'Soru %d: anahtar %s, hesap %s' % (n, KEY[n], hesap)
    ok += 1
anahtar = ''.join(KEY[n] for n in range(1, 31))
assert all(4 <= anahtar.count(c) <= 8 for c in 'ABCDE'), 'dağılım'
assert not re.search(r'(.)\1\1', anahtar), 'ardışık 3 aynı harf'
assert html.count('class="yn">YENİ NESİL') >= 9
print('Anahtar:', anahtar, {c: anahtar.count(c) for c in 'ABCDE'})
print('%d/30' % ok)
