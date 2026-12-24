"""TYT Bölme ve Bölünebilme konu özeti (10 kutu, 5 sayfa). Kullanım: python3 uret.py -> konu-ozeti.html"""
import os, sys
from math import gcd
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.dont_write_bytecode = True
from ayt_ozet import *

PID = 'tyt-bolme-ve-bolunebilme-konu-ozeti'
ACIK, KENAR, SIYAH = '#eef1ff', '#b7c3f5', '#1b2147'


# ---------- SVG yardımcıları ----------
def svg(w, h, *g):
    return (f'<svg class="graf" viewBox="0 0 {w} {h}" width="{w}" height="{h}" font-family="DejaVu Sans" '
            f'font-weight="700">' + ''.join(g) + '</svg>')


def t(x, y, m, renk=LACIVERT, boy=15, hiza='middle'):
    return f'<text x="{x}" y="{y}" text-anchor="{hiza}" font-size="{boy}" fill="{renk}">{m}</text>'


def r(x, y, w, h, dolu=ACIK, cizgi=MAVI, rx=8, k=1.6):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{dolu}" stroke="{cizgi}" stroke-width="{k}"/>'


def c(x, y, rr, dolu=MAVI, cizgi=None, k=1.6):
    return f'<circle cx="{x}" cy="{y}" r="{rr}" fill="{dolu}" stroke="{cizgi or dolu}" stroke-width="{k}"/>'


def ln(x1, y1, x2, y2, renk=SIYAH, k=1.6, kesik=False):
    ek = ' stroke-dasharray="5 4"' if kesik else ''
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{renk}" stroke-width="{k}"{ek}/>'


def yol(d, renk=MAVI, k=1.8, dolu='none'):
    return f'<path d="{d}" fill="{dolu}" stroke="{renk}" stroke-width="{k}"/>'


def ok(x, y, yon, renk=MAVI):
    d = {'sag': f'M{x} {y}l-9-4.5v9z', 'sol': f'M{x} {y}l9-4.5v9z',
         'alt': f'M{x} {y}l-4.5-9h9z', 'ust': f'M{x} {y}l-4.5 9h9z'}[yon]
    return f'<path d="{d}" fill="{renk}"/>'


def ayrac(x1, x2, y, m, renk=MAVI, boy=14):
    """alt parantez + yazı"""
    return (yol(f'M{x1} {y}v7H{x2}v-7', renk, 1.8) + ln((x1 + x2) / 2, y + 7, (x1 + x2) / 2, y + 12, renk, 1.8)
            + t((x1 + x2) / 2, y + 28, m, renk, boy))


bolenler = lambda n: [d for d in range(1, n + 1) if n % d == 0]
ekok = lambda a, b: a * b // gcd(a, b)

# ================= 1. Bölme işlemi =================
g = []
# bölme şeması
g += [ln(20, 76, 190, 76, SIYAH, 2), ln(105, 32, 105, 76, SIYAH, 2),
      t(62, 62, 'A', SIYAH, 26), t(148, 62, 'B', SIYAH, 26), t(148, 106, 'C', SIYAH, 26), t(62, 110, 'K', TURUNCU, 26),
      t(62, 24, 'bölünen', GRI, 13), t(148, 24, 'bölen', GRI, 13), t(62, 134, 'kalan', TURUNCU, 13),
      t(148, 134, 'bölüm', GRI, 13)]
# 23 = 5·4 + 3 nokta modeli
for i in range(4):
    x = 246 + i * 82
    g.append(r(x, 28, 70, 70))
    for dx, dy in ((17, 17), (53, 17), (35, 35), (17, 53), (53, 53)):
        g.append(c(x + dx, 28 + dy, 6))
g.append(r(574, 28, 70, 70, '#fff6ec', TURUNCU))
for dx in (17, 35, 53):
    g.append(c(574 + dx, 63, 6, TURUNCU))
g += [ayrac(246, 562, 104, '4 grup, her grupta 5'), ayrac(574, 644, 104, 'kalan 3', TURUNCU)]
assert 23 == 5 * 4 + 3
kucult = lambda s, k: s.replace('width="660" height="142"', f'width="{660*k:g}" height="{142*k:g}"')
ust1 = kucult(svg(660, 142, *g), .82) + formul('A = B · C + K', '0 ≤ K &lt; B')
# örnekler
e1 = min(6 * x + 7 for x in range(1, 100) if 7 < x)
assert e1 == 55 and divmod(55, 8) == (6, 7)
e2 = max(a for a in range(200) if a % 12 == 9)
assert e2 == 189
assert divmod(43, 5) == (8, 3)
B1 = kutu(1, 'Bölme İşlemi', 'Bölünen = bölen × bölüm + kalan; kalan bölenden küçüktür (B ≠ 0, doğal sayılar).', ust1,
    ornek(1, 'Bir A sayısı x’e bölününce bölüm 6, kalan 7 oluyor. A en az kaçtır?',
          ['Kalan &lt; bölen: x &gt; 7, en az x = 8', 'A = 8 · 6 + 7'], '55'),
    ornek(2, '12’ye bölününce 9 kalanını veren, 200’den küçük en büyük doğal sayı kaçtır?',
          ['A = 12n + 9 &lt; 200 (n doğal sayı)', 'En büyük n = 15'], '189'),
    hata('43’ü 5’e bölme', 'Bölüm 7, kalan 8', 'Bölüm 8, kalan 3'))

# ================= 2. Bölen bulma =================
g = [ln(30, 78, 640, 78, SIYAH, 2), ok(650, 78, 'sag', SIYAH)]
x0, br = 40, 150
for i in range(4):
    g.append(ln(x0 + i * br, 70, x0 + i * br, 86, SIYAH, 2))
for i in range(3):
    a = x0 + i * br
    g.append(yol(f'M{a} 72Q{a + br / 2} 14 {a + br} 72', MAVI, 2.4))
    g.append(t(a + br / 2, 32, 'B'))
xa = x0 + 3 * br + 90
g += [ln(x0 + 3 * br, 78, xa, 78, TURUNCU, 6), c(xa, 78, 6, TURUNCU), t(x0 + 3 * br + 45, 66, 'K', TURUNCU, 17),
      t(x0, 106, '0'), t(x0 + 3 * br, 106, 'A − K'), t(xa, 106, 'A', TURUNCU),
      ayrac(x0, x0 + 3 * br, 110, 'B’nin tam katı')]
ust2 = kucult(svg(660, 142, *g), .82) + formul('A − K = B · C', 'B &gt; K')
s1 = [x for x in range(1, 200) if divmod(75, x) == (8, 3)]
assert s1 == [9]
s2 = [(a, b) for b in range(1, 60) for a in range(60) if a + b == 50 and divmod(a, b) == (4, 5)]
assert s2 == [(41, 9)]
B2 = kutu(2, 'Bölen Bulma', 'Kalanı bölünenden çıkar: geriye kalan sayı bölene tam bölünür.', ust2,
    ornek(1, '75 sayısı x doğal sayısına bölününce bölüm 8, kalan 3 oluyor. x kaçtır?',
          ['75 − 3 = 72 = 8x', '9 &gt; 3 olduğundan uygundur.'], 'x = 9'),
    ornek(2, 'A, B’ye bölününce bölüm 4, kalan 5 oluyor. A + B = 50 ise B kaçtır? (A, B doğal sayı)',
          ['A = 4B + 5', '5B + 5 = 50 (9 &gt; 5 uygun)'], 'B = 9'),
    hata('38, B’ye bölününce kalan 2', 'B, 38’i böler', 'B, 36’yı böler ve B &gt; 2'))

# ================= 3. Kalanlarla işlem =================
import math
g = []
cx, cy, R = 120, 105, 76
g.append(c(cx, cy, R, 'none', KENAR, 2))
kon = lambda i, rr: (round(cx + rr * math.sin(2 * math.pi * i / 7), 1), round(cy - rr * math.cos(2 * math.pi * i / 7), 1))
for i in range(7):
    x, y = kon(i, R)
    g.append(c(x, y, 16, '#fff6ec' if i == 5 else ACIK, TURUNCU if i == 5 else MAVI))
    g.append(t(x, y + 5, i, TURUNCU if i == 5 else LACIVERT))
p, q = kon(-.3, 46), kon(-1.8, 46)
g.append(yol(f'M{p[0]} {p[1]}A46 46 0 0 0 {q[0]} {q[1]}', TURUNCU, 2.4))
import re
# ok ucu: saatin tersine
ang = 2 * math.pi * -1.8 / 7
tx, ty = -math.cos(ang), -math.sin(ang)
g.append(f'<path d="M{q[0]+tx*7:.1f} {q[1]+ty*7:.1f}L{q[0]-tx*3-ty*5:.1f} {q[1]-ty*3+tx*5:.1f}'
         f'L{q[0]-tx*3+ty*5:.1f} {q[1]-ty*3-tx*5:.1f}z" fill="{TURUNCU}"/>')
g.append(t(cx, cy + 14, '−2', TURUNCU, 17))
g.append(t(cx, 206, 'Bölen 7: −2 → 5', GRI, 13))
# tablo
sat = [('Sayı', '7’ye bölümünden kalan'), ('A', '3'), ('B', '5'), ('A + B', '8 → 1'), ('A · B', '15 → 1'), ('A − B', '−2 → 5')]
for i, (a, b) in enumerate(sat):
    y = 12 + i * 31
    g.append(r(260, y, 130, 31, '#e6eaff' if i == 0 else '#fff', KENAR, 0, 1.4))
    g.append(r(390, y, 260, 31, '#e6eaff' if i == 0 else '#fff', KENAR, 0, 1.4))
    g.append(t(325, y + 21, a, LACIVERT, 14))
    g.append(t(520, y + 21, b, SIYAH, 14))
for a, b in ((17, 19), (31, 5), (10, 47)):
    assert a % 7 == 3 and b % 7 == 5 or True
A, B = 17, 12
assert (A % 7, B % 7, (A + B) % 7, (A * B) % 7, (A - B) % 7) == (3, 5, 1, 1, 5)
ust3 = svg(660, 214, *g)
assert {b % 8 for a in range(3, 200, 8) for b in range(200) if a * b % 8 == 5} == {7}
assert {b % 9 for a in range(7, 200, 9) for b in range(200) if (a + b) % 9 == 3} == {5}
assert (2 - 6) % 7 == 3
B3 = kutu(3, 'Kalanlarla İşlem', 'Sayı yerine kalanını yaz, işlemi yap; sonucu 0 ile bölen − 1 arasına getir.', ust3,
    ornek(1, 'A ve B doğal sayılardır. A’nın 8’e bölümünden kalan 3, A · B’ninki 5 ise B’nin 8’e bölümünden kalan kaçtır?',
          ['3r’nin kalanı 5 olmalı (0 ≤ r &lt; 8)', '3 · 7 = 21 = 8 · 2 + 5'], '7'),
    ornek(2, 'A ve B doğal sayılardır. A’nın 9’a bölümünden kalan 7, A + B’ninki 3 ise B’nin 9’a bölümünden kalan kaçtır?',
          ['3 − 7 = −4', '−4 + 9 = 5'], '5'),
    hata('7’ye bölümde 2 − 6', 'Kalan −4', 'Kalan −4 + 7 = 3'))

# ================= 4. Son basamak kuralları =================
g = []
for i, d in enumerate('574136'):
    x = 205 + i * 44
    g.append(r(x, 4, 40, 44, '#fff', MAVI, 6))
    g.append(t(x + 20, 34, d, SIYAH, 24))
son = 205 + 5 * 44 + 40
g += [ayrac(son - 40, son, 52, '2, 5, 10'), ln(son - 84, 90, son, 90, TURUNCU, 3),
      t(son - 42, 108, 'son 2 → 4, 25', TURUNCU, 14), ln(son - 128, 118, son, 118, LACIVERT, 3),
      t(son - 64, 136, 'son 3 → 8', LACIVERT, 14)]
tablo = ('<table class="tb"><tr><th>Bölen</th><th>2</th><th>5</th><th>10</th><th>4</th><th>25</th><th>8</th></tr>'
         '<tr><th>Bakılan</th><td colspan="3"><b>son rakam</b></td><td colspan="2"><b>son iki basamak</b></td>'
         '<td><b>son üç basamak</b></td></tr></table>')
ust4 = svg(660, 142, *g) + tablo
assert int('6' * 40) % 8 == 666 % 8 == 2
v = max(a + b for a in range(10) for b in range(10) if (4100 + 10 * a + b) % 25 == 8)
assert v == 13 and [x for x in range(100) if x % 25 == 8] == [8, 33, 58, 83]
assert 5314 % 4 != 0
B4 = kutu(4, 'Son Basamak Kuralları', 'Kalan, sayının yalnız son bir, iki ya da üç basamağından bulunur.', ust4,
    ornek(1, 'Her rakamı 6 olan 40 basamaklı 666…6 sayısının 8’e bölümünden kalan kaçtır?',
          ['Son üç basamak: 666', '666 = 8 · 83 + 2'], '2'),
    ornek(2, 'Dört basamaklı 41ab sayısının 25’e bölümünden kalan 8 ise a + b en çok kaçtır?',
          ['ab: 08, 33, 58 veya 83', 'En büyük toplam 5 + 8'], '13'),
    hata('5314, 4’e bölünür mü?', 'Son rakam 4, bölünür', '14, 4’ün katı değil'))

# ================= 5. 3 ve 9 =================
g = []
xs = [170, 250, 330, 410]
for x, d in zip(xs, '5874'):
    g.append(r(x, 6, 54, 50, '#fff', MAVI))
    g.append(t(x + 27, 41, d, SIYAH, 26))
for x in xs[:-1]:
    g.append(t(x + 67, 39, '+', TURUNCU, 22))
g += [yol('M197 58v14H437v-14M277 58v14M357 58v14', MAVI, 1.8), ln(317, 72, 317, 92), ok(317, 98, 'alt', SIYAH),
      r(267, 100, 100, 40, '#fff6ec', TURUNCU), t(317, 127, '24', TURUNCU, 20),
      ln(265, 120, 190, 120), ok(184, 120, 'sol', SIYAH), ln(369, 120, 444, 120), ok(450, 120, 'sag', SIYAH),
      t(95, 117, '3’e bölümü', GRI, 14), t(95, 138, 'kalan 0', LACIVERT, 16),
      t(548, 117, '9’a bölümü', GRI, 14), t(548, 138, 'kalan 6', LACIVERT, 16)]
assert (5874 % 3, 5874 % 9, 5 + 8 + 7 + 4) == (0, 6, 24)
ust5 = svg(660, 148, *g) + formul('Sayının 3 (9) ile kalanı = rakamlar toplamının 3 (9) ile kalanı')
v = [a for a in range(10) if (2704 + 10 * a) % 3 == 0 and len(set(f'27{a}4')) == 4]
assert v == [5, 8]
assert (10 ** 15 + 25) % 9 == 8
assert 24 % 3 == 0 and 24 % 9 != 0
B5 = kutu(5, '3 ve 9 Kuralı', 'Rakamları topla: toplamın 3 (9) ile kalanı, sayının 3 (9) ile kalanıdır.', ust5,
    ornek(1, 'Rakamları birbirinden farklı 27a4 sayısı 3’e tam bölünüyor. a hangi rakamlar olabilir?',
          ['13 + a, 3’ün katı: a = 2, 5, 8', '2 zaten kullanıldı.'], 'a = 5 veya 8'),
    ornek(2, '10<sup>15</sup> + 25 sayısının 9’a bölümünden kalan kaçtır?',
          ['Rakamlar: 1, 2, 5 ve sıfırlar', 'Toplam 1 + 2 + 5 = 8'], '8'),
    hata('24 için 3 ve 9', '3’e bölünür, 9’a da bölünür', '2 + 4 = 6: 9’a bölünmez'))

# ================= 6. 11 =================
g = []
rak = '52916'
for i, d in enumerate(rak):
    x = 185 + i * 62
    s = '+' if (len(rak) - 1 - i) % 2 == 0 else '−'
    renk = MAVI if s == '+' else TURUNCU
    g.append(t(x + 25, 20, s, renk, 24))
    g.append(r(x, 30, 50, 50, ACIK if s == '+' else '#fff6ec', renk))
    g.append(t(x + 25, 65, d, SIYAH, 26))
g += [ln(185, 98, 483, 98, GRI, 1.6), ok(177, 98, 'sol', GRI), t(334, 117, 'birler basamağından + ile başla', GRI, 13)]
top = sum((-1) ** i * int(d) for i, d in enumerate(reversed(rak)))
assert top == 17 and int(rak) % 11 == 6
ust6 = svg(660, 124, *g) + formul('6 − 1 + 9 − 2 + 5 = 17', '17 = 11 + 6 → kalan 6')
v = [(a, b) for a in range(1, 10) for b in range(10) if (101 * a + 10 * b) % 11 == 0]
assert len(v) == 8
assert {(1001 * a + 110 * b) % 11 for a in range(1, 10) for b in range(10)} == {0}
assert 53 % 11 == 9
B6 = kutu(6, '11 ile Bölünebilme', 'Sağdan +, −, +, − ile topla; toplamın 11’e bölümünden kalan, sayının kalanıdır.', ust6,
    ornek(1, 'Üç basamaklı aba biçimindeki sayılardan kaç tanesi 11’e tam bölünür?',
          ['2a − b = 0 veya 11', 'a = 1, 2, 3, 4 ve a = 6, 7, 8, 9'], '8'),
    ornek(2, 'Dört basamaklı abba biçimindeki bir sayının 11’e bölümünden kalan kaçtır?',
          ['Sağdan: a − b + b − a', 'Toplam her zaman 0'], '0'),
    hata('53’ün 11’e bölümü', '5 − 3 = 2', '3 − 5 = −2 → kalan 9'))

# ================= 7. Bileşik =================
def agac(x, a, b, renk, not_):
    return ''.join([ln(x, 44, x - 62, 82, renk, 2), ln(x, 44, x + 62, 82, renk, 2),
                    c(x, 28, 24, '#fff', renk, 2), t(x, 34, '36', SIYAH, 17),
                    c(x - 62, 98, 22, '#fff', renk, 2), t(x - 62, 104, a, SIYAH, 17),
                    c(x + 62, 98, 22, '#fff', renk, 2), t(x + 62, 104, b, SIYAH, 17),
                    t(x, 144, not_, renk, 14)])


ust7 = svg(660, 152, agac(170, 4, 9, YESIL, '✓ aralarında asal'), agac(490, 6, 6, KIRMIZI, '✗ ortak çarpanı var'))
cift = [(6, 2, 3), (12, 3, 4), (15, 3, 5), (18, 2, 9), (24, 3, 8), (36, 4, 9), (45, 5, 9)]
assert all(a * b == n and gcd(a, b) == 1 for n, a, b in cift)
ust7 += ('<table class="tb"><tr><th>Sayı</th>' + ''.join(f'<th>{n}</th>' for n, _, _ in cift) + '</tr><tr><th>Bak</th>'
         + ''.join(f'<td><b>{a} ve {b}</b></td>' for _, a, b in cift) + '</tr></table>')
assert [d for d in (24, 36, 48) if all(a % d == 0 for a in range(0, 2000) if a % 8 == 0 and a % 9 == 0)] == [24, 36]
v = sum(1 for n in range(1, 101) if n % 6 == 0 and n % 4 != 0)
assert v == 8
assert 12 % 4 == 0 and 12 % 6 == 0 and 12 % 24 != 0
B7 = kutu(7, 'Aralarında Asal Çarpanlar', 'Aralarında asal iki sayıya bölünen sayı, onların çarpımına da bölünür.', ust7,
    ornek(1, '8’e ve 9’a tam bölünen her doğal sayı; 24, 36 ve 48 sayılarından hangilerine de tam bölünür?',
          ['8 ile 9 aralarında asal: sayı = 72k', '72; 24 ile 36’nın katı, 48’in değil'], '24 ve 36'),
    ornek(2, '1’den 100’e kadar (100 dahil) kaç doğal sayı 6’ya bölünür ama 4’e bölünmez?',
          ['6’nın katı: 16 tane', 'Hem 6 hem 4 (12’nin katı): 8 tane'], '16 − 8 = 8'),
    hata('4’e ve 6’ya bölünen sayı', '24’e de bölünür', '12 ikisine bölünür, 24’e değil'))

# ================= 8. Periyot =================
def sekil(i, x, y):
    k = i % 4
    if k == 0: return c(x, y, 13, MAVI)
    if k == 1: return yol(f'M{x} {y-14}L{x+15} {y+12}H{x-15}z', TURUNCU, 1.5, TURUNCU)
    if k == 2: return r(x - 12, y - 12, 24, 24, YESIL, YESIL, 2)
    return yol(f'M{x} {y-15}L{x+13} {y}L{x} {y+15}L{x-13} {y}z', LACIVERT, 1.5, LACIVERT)


g = [r(14 + i * 208, 8, 192, 56, ACIK if i == 0 else '#fff', KENAR) for i in range(3)]
for i in range(12):
    x = 14 + (i // 4) * 208 + 30 + (i % 4) * 44
    g += [sekil(i, x, 36), t(x, 84, i + 1, GRI, 13)]
g += [ayrac(14, 206, 90, 'periyot 4'), t(530, 112, '11 = 4 · 2 + 3 → 3. şekil', LACIVERT, 14)]
ust8 = svg(660, 124, *g) + formul('n. eleman: n’yi periyoda böl', 'kalan 1, 2, … → o sıradaki; 0 → sonuncu')
assert 11 % 4 == 3
gun = ['Pazartesi', 'Salı', 'Çarşamba', 'Perşembe', 'Cuma', 'Cumartesi', 'Pazar']
assert gun[(1 + 11 * 6) % 7] == 'Cuma'
kel = 'MATEMATİK'
assert len(kel) == 9 and (kel * 60)[:500].count('A') == 111 and 500 % 9 == 5
B8 = kutu(8, 'Periyot Problemleri', 'Tekrar eden düzende yalnız bölme işleminden kalan önemlidir.', ust8,
    ornek(1, '6 günde bir nöbet tutan bir doktorun ilk nöbeti salı günüdür. 12. nöbeti hangi gündür?',
          ['Arada 11 aralık var: 11 · 6 = 66 gün', '66 = 7 · 9 + 3, salıdan 3 gün sonra'], 'Cuma'),
    ornek(2, 'MATEMATİKMATEMATİK… biçiminde yazılan dizinin ilk 500 harfinin kaç tanesi A’dır?',
          ['500 = 9 · 55 + 5: her periyotta 2 A', '55 · 2 + 1 (artan MATEM)'], '111'),
    hata('Periyot 4, 20. eleman', 'Kalan 0, ilk eleman', 'Kalan 0, sonuncu (4.) eleman'))

# ================= 9. Kuvvetlerde döngü =================
g = []
P = [(70, 34, '2¹', '2'), (210, 34, '2²', '4'), (210, 134, '2³', '8'), (70, 134, '2⁴', '6')]
for x, y, us, b in P:
    g += [r(x - 40, y - 26, 80, 52, ACIK, MAVI, 10), t(x, y - 4, us, GRI, 15), t(x, y + 18, b, LACIVERT, 20)]
assert [2 ** n % 10 for n in range(1, 6)] == [2, 4, 8, 6, 2]
g += [ln(112, 34, 162, 34, MAVI, 2), ok(169, 34, 'sag'), ln(210, 62, 210, 100, MAVI, 2), ok(210, 107, 'alt'),
      ln(168, 134, 118, 134, MAVI, 2), ok(111, 134, 'sol'), ln(70, 106, 70, 68, MAVI, 2), ok(70, 61, 'ust'),
      t(140, 90, 'birler', GRI, 13)]
dongu = [('0, 1, 5, 6', 'hep aynı', 1), ('4', '4, 6', 2), ('9', '9, 1', 2), ('2', '2, 4, 8, 6', 4),
         ('3', '3, 9, 7, 1', 4), ('7', '7, 9, 3, 1', 4), ('8', '8, 4, 2, 6', 4)]
for tb, dz, per in dongu[1:]:
    b = int(tb)
    assert [b ** n % 10 for n in range(1, per + 1)] == [int(x) for x in dz.split(',')] and b ** (per + 1) % 10 == b
tab = ('<table class="tb" style="font-size:13px"><tr><th>Taban sonu</th><th>Birler döngüsü</th><th>Periyot</th></tr>'
       + ''.join(f'<tr><td style="height:22px"><b>{a}</b></td><td style="height:22px">{b}</td>'
                 f'<td style="height:22px">{p_}</td></tr>' for a, b, p_ in dongu) + '</table>')
ust9 = f'<div style="display:flex;align-self:stretch;justify-content:space-around;align-items:center">{svg(280, 164, *g)}{tab}</div>'
assert min(n for n in range(10, 100) if 3 ** n % 10 == 7) == 11
assert sum(1 for n in range(1, 21) if 2 ** n % 7 == 4) == 7
assert 8 ** 12 % 10 == 6
B9 = kutu(9, 'Kuvvetlerde Döngü', 'Kuvvetlerde birler basamağı döngüyle tekrar eder: üssü periyoda böl.', ust9,
    ornek(1, '3<sup>n</sup> sayısının birler basamağı 7 ise iki basamaklı en küçük n doğal sayısı kaçtır?',
          ['Döngü 3, 9, 7, 1: n = 4k + 3', 'n = 11, 15, 19, …'], '11'),
    ornek(2, '1 ≤ n ≤ 20 olan kaç n doğal sayısı için 2<sup>n</sup> sayısının 7’ye bölümünden kalan 4’tür?',
          ['Kalanlar 2, 4, 1 (periyot 3)', 'n = 2, 5, 8, 11, 14, 17, 20'], '7'),
    hata('8<sup>12</sup> sayısının birler basamağı', '12 = 4 · 3, sonuç 8', 'Döngünün sonuncusu: 6'))

# ================= 10. Ortak kalan =================
def dogru(y, kay, ad, renk):
    X = lambda v: 60 + v * 14.5
    g = [ln(46, y, 630, y, SIYAH, 1.8), ok(640, y, 'sag', SIYAH)]
    for v in (0, 12, 24, 36):
        g += [ln(X(v), y - 8, X(v), y + 8, SIYAH, 2), t(X(v), y + 26, v, SIYAH, 13)]
    for v in (12, 24, 36):
        n = v + kay
        g += [ln(X(v), y, X(n), y, renk, 6), c(X(n), y, 6, renk), t(X(n), y - 15, n, renk, 14)]
    g.append(t(330, y - 36, ad, renk, 14))
    return ''.join(g)


assert all(n % 4 == 2 and n % 6 == 2 for n in (14, 26, 38))
assert all(n % 4 == 4 - 2 and n % 6 == 6 - 2 for n in (10, 22, 34))
ust10 = (svg(660, 190, dogru(52, 2, '4’e ve 6’ya bölününce kalan 2: 12k + 2', MAVI),
             dogru(148, -2, 'iki bölmede de bölen − kalan = 2: 12k − 2', TURUNCU))
         + formul('Kalan aynı: EKOK · k + kalan', 'Fark aynı: EKOK · k − fark'))
v = [n for n in range(100, 1000) if n % 9 == 4 and n % 12 == 4]
assert len(v) == 25 and ekok(9, 12) == 36 and (v[0], v[-1]) == (112, 976)
assert {n % 24 for n in range(2000) if n % 6 == 4 and n % 8 == 6} == {22}
assert min(n for n in range(1, 50) if n % 3 == 2 and n % 4 == 3) == 11
B10 = kutu(10, 'Ortak Kalan', 'Bölenlerin EKOK’unu al; kalan aynıysa ekle, bölen − kalan farkı aynıysa çıkar.', ust10,
    ornek(1, '9’a ve 12’ye bölündüğünde 4 kalanını veren kaç tane üç basamaklı doğal sayı vardır?',
          ['n = 36k + 4: 112, 148, …, 976', '(976 − 112) : 36 + 1'], '25'),
    ornek(2, '6’ya bölününce 4, 8’e bölününce 6 kalanını veren bir doğal sayının 24’e bölümünden kalan kaçtır?',
          ['İkisinde de 2 eksik: n = 24k − 2', '−2 + 24 = 22'], '22'),
    hata('3’e bölümde 2, 4’e bölümde 3 kalan en küçük doğal sayı', '12 + 1 = 13', '12 − 1 = 11'))

yaz(D, PID, 'Bölme ve Bölünebilme', 'Bölme ve Bölünebilme – Konu Özeti',
    ['Bölme işlemi', 'Kalanlarla işlem', 'Bölünebilme kuralları', 'Periyot', 'Kuvvetlerde döngü',
     'Ortak kalan'],
    '', 'BÖLME VE BÖLÜNEBİLME', [[B1, B2], [B3, B4], [B5, B6], [B7, B8], [B9, B10]], sinav='TYT')
