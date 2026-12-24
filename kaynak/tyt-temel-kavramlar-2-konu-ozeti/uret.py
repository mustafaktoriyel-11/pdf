"""TYT Temel Kavramlar 2 konu özeti (mavi tema, 8 kutu, 4 sayfa). Kullanım: python3 uret.py  ->  konu-ozeti.html"""
import os, sys
from math import gcd, factorial as F, isqrt
from itertools import combinations, permutations
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.dont_write_bytecode = True
from ayt_ozet import *

PID = 'tyt-temel-kavramlar-2-konu-ozeti'
ACIK, KENAR = '#e8edff', '#b9c4f2'


def svg(w, h, g):
    return f'<svg class="graf" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{"".join(g)}</svg>'


def T(x, y, m, renk=LACIVERT, boy=15, hiza='middle', kalin=700):
    return (f'<text x="{x}" y="{y}" text-anchor="{hiza}" font-family="DejaVu Sans" font-size="{boy}" '
            f'font-weight="{kalin}" fill="{renk}">{m}</text>')


def R(x, y, w, h, dolgu=ACIK, cizgi=MAVI, r=6, k=1.6):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{dolgu}" stroke="{cizgi}" stroke-width="{k}"/>'


def L(a, b, c, d, renk=LACIVERT, k=1.5):
    return f'<line x1="{a}" y1="{b}" x2="{c}" y2="{d}" stroke="{renk}" stroke-width="{k}"/>'


def ok(x1, y, x2, renk=TURUNCU):
    return L(x1, y, x2 - 6, y, renk, 2) + f'<path d="M{x2} {y}l-9-5v10z" fill="{renk}"/>'


asal = lambda n: n > 1 and all(n % k for k in range(2, isqrt(n) + 1))
bolen = lambda n: [k for k in range(1, n + 1) if n % k == 0]


def sifir(n):
    s = str(n)
    return len(s) - len(s.rstrip('0'))


# ================= 1. Asal sayılar =================
g = []
def noktalar(x, y, sat, sut):
    for i in range(sat):
        for j in range(sut):
            g.append(f'<circle cx="{x + j * 13}" cy="{y + i * 13}" r="4.8" fill="{MAVI}"/>')
g.append(R(2, 2, 472, 102, '#fff', KENAR))
g.append(T(238, 18, '12: üç farklı dikdörtgen', boy=13))
noktalar(22, 46, 1, 12); g.append(T(94, 81, '1 × 12', boy=12))
noktalar(220, 40, 2, 6); g.append(T(253, 81, '2 × 6', boy=12))
noktalar(375, 33, 3, 4); g.append(T(395, 81, '3 × 4', boy=12))
g.append(T(238, 97, 'Bölenleri: 1, 2, 3, 4, 6, 12 → asal değil', KIRMIZI, 12))
g.append(R(484, 2, 166, 102, '#fff', MAVI))
g.append(T(567, 18, '7: yalnız tek sıra', boy=13))
noktalar(528, 46, 1, 7); g.append(T(567, 81, '1 × 7', boy=12))
g.append(T(567, 97, 'Bölenleri: 1, 7 → asal', YESIL, 12))
G1 = svg(652, 106, g)
assert bolen(12) == [1, 2, 3, 4, 6, 12] and asal(7)
assert sum(a for a in range(10) if asal(50 + a)) == 12
assert [(n - 4) * (n + 6) for n in range(1000) if asal((n - 4) * (n + 6))] == [11]
assert [n for n in range(2, 10) if asal(n)] == [2, 3, 5, 7]
B1 = kutu(1, 'Asal Sayılar', 'Asal sayı, yalnız iki pozitif böleni (1 ve kendisi) olan doğal sayıdır.',
    G1 + formul(f'<span style="font-size:13.5px">n &gt; 1, {kok("n")}’ye kadar hiçbir asala bölünmüyorsa asal. Tek çift asal: 2</span>'),
    ornek(1, 'İki basamaklı 5A sayısı asal ise A’nın alabileceği değerlerin toplamı kaçtır?',
          ['Asal olanlar yalnız 53 ve 59', '3 + 9'], '12'),
    ornek(2, 'n doğal sayı ve (n − 4) · (n + 6) asal ise bu asal sayı kaçtır?',
          ['Küçük çarpan 1 olmalı: n − 4 = 1, n = 5', '1 · 11'], '11'),
    hata('10’dan küçük asal sayılar', '1, 3, 5, 7', '2, 3, 5, 7'))

# ================= 2. Aralarında asal =================
def venn(x0, a, b):
    A, B = bolen(a), bolen(b)
    o = [n for n in A if n in B]
    v = [f'<ellipse cx="{x0 + cx}" cy="71" rx="103" ry="45" fill="{r}" fill-opacity=".09" stroke="{r}" stroke-width="2"/>'
         for cx, r in ((108, MAVI), (208, TURUNCU))]
    v.append(T(x0 + 75, 17, f'Bölenler: {a}', MAVI, 14))
    v.append(T(x0 + 241, 17, f'Bölenler: {b}', TURUNCU, 14))
    for cx, sayilar in ((50, [n for n in A if n not in o]), (158, o), (266, [n for n in B if n not in o])):
        for i, n in enumerate(sayilar):
            v.append(T(x0 + cx, 77 + (i - (len(sayilar) - 1) / 2) * 23, n, boy=16))
    iyi = o == [1]
    v.append(T(x0 + 158, 134, 'Ortak: yalnız 1 → aralarında asal' if iyi else f'Ortak: {", ".join(map(str, o))} → değil',
               YESIL if iyi else KIRMIZI, 13))
    return v
assert [n for n in bolen(14) if n in bolen(15)] == [1] and [n for n in bolen(14) if n in bolen(21)] == [1, 7]
G2 = svg(652, 138, venn(0, 14, 15) + venn(336, 14, 21))
assert len([1 for a, b in combinations((8, 9, 10, 15), 2) if gcd(a, b) == 1]) == 3
assert min(n for n in range(2, 500) if gcd(n, 30) == 1 and not asal(n)) == 49
B2 = kutu(2, 'Aralarında Asal Sayılar', '1’den başka ortak pozitif böleni olmayan sayılar aralarında asaldır.',
    G2,
    ornek(1, '8, 9, 10, 15 sayılarından seçilen kaç farklı ikili aralarında asaldır?',
          ['(8, 9), (8, 15), (9, 10)'], '3'),
    ornek(2, '30 ile aralarında asal olan, 1’den büyük en küçük asal olmayan sayı kaçtır?',
          ['30 = 2 · 3 · 5, çarpanlar en az 7 olmalı.', '7 · 7'], '49'),
    hata('25 ile 36 aralarında asal mı?', 'Hayır, ikisi asal değil', 'Evet, ortak yalnız 1'))

# ================= 3. Faktöriyel =================
g = []
for n in range(6):
    x = 8 + n * 112
    for k in range(1, n + 1):
        g.append(R(x, 160 - k * 30, 68, 27, ACIK, MAVI, 4))
        g.append(T(x + 34, 160 - k * 30 + 19, k, boy=15))
    if not n:
        g.append(f'<rect x="{x}" y="130" width="68" height="27" rx="4" fill="#fff" stroke="{MAVI}" stroke-width="1.4" stroke-dasharray="5 4"/>')
        g.append(T(x + 34, 122, 'çarpan yok', GRI, 11))
    g.append(T(x + 34, 180, f'{n}!', MAVI, 17))
    g.append(T(x + 34, 202, f'= {F(n)}', boy=16))
    if n:
        g.append(ok(x - 40, 175, x - 4)); g.append(T(x - 22, 167, f'×{n}', TURUNCU, 14))
G3 = svg(644, 208, g)
assert min(n for n in range(1, 100) if F(15) % n) == 17
assert len([n for n in range(-50, 50) if n - 3 >= 0 and 7 - n >= 0]) == 5
assert F(3) * F(2) == 12 != F(6)
B3 = kutu(3, 'Faktöriyel', 'n! sayısı 1’den n’ye kadar olan sayma sayılarının çarpımıdır; 0! = 1 kabul edilir.',
    G3 + formul('n! = n · (n − 1)!  (n sayma sayısı)', 'n farklı nesne: n! sıralama'),
    ornek(1, '15! sayısını tam bölmeyen en küçük sayma sayısı kaçtır?',
          ['16 = 2 · 8 çarpımda var.', '15’ten büyük ilk asal aranır.'], '17'),
    ornek(2, '(n − 3)! + (7 − n)! ifadesini tanımlı yapan kaç n tam sayısı vardır?',
          ['n − 3 ≥ 0 ve 7 − n ≥ 0', '3 ≤ n ≤ 7'], '5'),
    hata('3! · 2!', '6!', '6 · 2 = 12'))

# ================= 4. Sondaki sıfırlar =================
g = []
for i, v in enumerate((180, 36, 7, 1)):
    x = 4 + i * 160
    g.append(R(x, 36, 90, 52, '#fff' if i == 0 else ACIK))
    g.append(T(x + 45, 69, v, boy=21))
    if i:
        g.append(ok(x - 62, 62, x - 8)); g.append(T(x - 38, 50, ': 5', TURUNCU, 15))
g.append(T(49, 22, '180!', MAVI, 16))
g.append(T(369, 22, 'bölümler (kalan atılır)', GRI, 13))
g.append(f'<path d="M164 100v8h410v-8" fill="none" stroke="{MAVI}" stroke-width="1.6"/>')
g.append(T(369, 135, '36 + 7 + 1 = 44 sıfır', MAVI, 17))
G4 = svg(580, 144, g)
assert sifir(F(180)) == 44 and 180 // 5 == 36 and 36 // 5 == 7 and 7 // 5 == 1
assert sifir(F(26) // F(20)) == 2 and sifir(F(15) + F(25)) == 3 and 625 == 5 ** 4
B4 = kutu(4, 'Sondaki Sıfırlar', 'Her 10 = 2 · 5 çarpanı bir sıfırdır; n! içinde sıfır sayısını 5 çarpanları belirler.',
    G4 + formul('n’yi 5’e böl, çıkan bölümü yine 5’e böl; bölümleri topla'),
    ornek(1, f'{kesir("26!", "20!")} sayısının sonunda kaç sıfır vardır?',
          ['21 · 22 · 23 · 24 · 25 · 26', 'Yalnız 25 = 5 · 5 içinde 5 var, 2 boldur.'], '2'),
    ornek(2, '15! + 25! toplamının sonunda kaç sıfır vardır?',
          ['15!’de 3 sıfır, 25!’de 6 sıfır var.', 'Toplamda az olan belirler.'], '3'),
    hata('625 kaç tane 5 çarpanı verir?', '1 tane', '625 = 5⁴: 4 tane'))

# ================= 5. Basamak sayısı =================
g = []
for i, r in enumerate('360000'):
    x = 116 + i * 70
    g.append(R(x, 34, 60, 62, ACIK if i < 2 else '#fff4e8', MAVI if i < 2 else TURUNCU))
    g.append(T(x + 30, 75, r, boy=28))
g.append(T(181, 22, 'k = 36', MAVI, 16))
g.append(T(391, 22, '4 tane sıfır (n = 4)', TURUNCU, 16))
g.append(f'<path d="M116 108v9h410v-9" fill="none" stroke="{LACIVERT}" stroke-width="1.6"/>')
g.append(T(321, 143, '36 · 10⁴ → 2 + 4 = 6 basamak', boy=17))
G5 = svg(640, 152, g)
assert len(str(36 * 10 ** 4)) == 6
assert sum(map(int, str(10 ** 9 - 7))) == 75
assert max(n for n in range(6, 100) if len(str(2 ** n * 5 ** 6)) == 8) == 12
assert len(str(10 ** 3)) == 4
B5 = kutu(5, 'Basamak Sayısı', '2 ile 5’i eşleştirip 10ⁿ oluştur, kalan k’nin basamak sayısına n ekle.',
    G5 + formul('2ⁿ · 5ⁿ = 10ⁿ', 'k · 10ⁿ : (k’nin basamak sayısı) + n  (k sayma, n doğal sayı)'),
    ornek(1, '10⁹ − 7 sayısının rakamları toplamı kaçtır?',
          ['999 999 993 (8 tane 9, sonda 3)', '8 · 9 + 3'], '75'),
    ornek(2, 'n ≥ 6 tam sayı ve 2ⁿ · 5⁶ sayısı 8 basamaklı ise n en çok kaçtır?',
          ['2ⁿ⁻⁶ · 10⁶ → 2ⁿ⁻⁶ iki basamaklı', 'En büyüğü 2⁶ = 64'], 'n = 12'),
    hata('10³ kaç basamaklı?', '3 basamaklı', '1000: 4 basamaklı'))

# ================= 6. Rakamlarla en büyük / küçük =================
g = []
for i, r in enumerate('0469'):
    g.append(R(236 + i * 48, 4, 40, 46, '#fff', LACIVERT))
    g.append(T(256 + i * 48, 35, r, boy=22))
g.append(T(220, 34, 'Rakamlar:', boy=15, hiza='end'))
for x0, ad, sayi, renk in ((30, 'En büyük', '9640', MAVI), (390, 'En küçük', '4069', TURUNCU)):
    g.append(T(x0 + 114, 82, ad, renk, 16))
    for i, (r, b) in enumerate(zip(sayi, ('binler', 'yüzler', 'onlar', 'birler'))):
        g.append(R(x0 + i * 58, 94, 52, 58, ACIK, renk))
        g.append(T(x0 + 26 + i * 58, 133, r, boy=26))
        g.append(T(x0 + 26 + i * 58, 172, b, GRI, 12))
G6 = svg(652, 180, g)
_d = [int(''.join(p)) for p in permutations('0469') if p[0] != '0']
assert max(_d) == 9640 and min(_d) == 4069
assert min(n for n in range(100, 1000) if len(set(str(n))) == 3 and sum(map(int, str(n))) == 20) == 389
assert max((10 * a + b) - (10 * b + a) for a in range(1, 10) for b in range(1, 10) if a != b) == 72
assert min(int(''.join(p)) for p in permutations('025') if p[0] != '0') == 205
B6 = kutu(6, 'Rakamlarla En Büyük–En Küçük', 'En büyük için sola büyük, en küçük için sola küçük rakam yaz; başa 0 gelmez.',
    G6,
    ornek(1, 'Rakamları farklı, rakamları toplamı 20 olan en küçük üç basamaklı sayı kaçtır?',
          ['Yüzler 1 veya 2 olamaz; 3 seçilir.', 'Kalan 17 = 8 + 9'], '389'),
    ornek(2, 'AB ve BA rakamları farklı iki basamaklı sayılardır. AB − BA en çok kaçtır?',
          ['AB − BA = 9 · (A − B)', 'A = 9, B = 1 (B ≠ 0)'], '72'),
    hata('0, 2, 5 birer kez: en küçük üç basamaklı sayı', '025', '205'))

# ================= 7. Farklı sayılarla en çok / en az =================
g = []
def cubuk(x0, baslik, v, renk):
    g.append(T(x0 + 128, 18, baslik, renk, 14))
    for i, n in enumerate(v):
        x = x0 + 16 + i * 60
        h = n * 8
        g.append(R(x, 168 - h, 44, h, ACIK, renk, 3))
        g.append(T(x + 22, 161 - h, n, boy=15))
    g.append(L(x0, 168, x0 + 256, 168))
cubuk(20, 'Birini en çok yap', (1, 2, 3, 16), TURUNCU)
cubuk(370, 'En büyüğü en az yap', (4, 5, 6, 7), MAVI)
G7 = svg(646, 172, g)
assert sum((1, 2, 3, 16)) == sum((4, 5, 6, 7)) == 22
assert max(k for k in range(1, 50) if sum(range(1, k + 1)) <= 50) == 9
assert max(min(c) for c in combinations(range(1, 40), 5) if sum(c) == 46) == 7
assert max(a * (12 - a) for a in range(13) if a != 12 - a) == 35
B7 = kutu(7, 'Toplamı Belli Farklı Sayılar', 'Toplam sabitken birini büyütmek için ötekileri küçült, en büyüğü küçültmek için sayıları yaklaştır.',
    G7 + formul('Toplamları 22 olan 4 farklı pozitif tam sayı'),
    ornek(1, 'Toplamı 50 olan farklı pozitif tam sayılar en çok kaç tanedir?',
          ['1 + 2 + … + 9 = 45, kalan 5 sona eklenir.', '1 + … + 10 = 55 &gt; 50'], '9'),
    ornek(2, 'Toplamı 46 olan 5 farklı pozitif tam sayıdan en küçüğü en çok kaçtır?',
          ['k + (k+1) + … + (k+4) ≤ 46', '5k + 10 ≤ 46, örnek: 7, 8, 9, 10, 12'], '7'),
    hata('Toplamı 12 olan farklı iki doğal sayının çarpımı en çok?', '6 · 6 = 36', '5 · 7 = 35'))

# ================= 8. Uç değerler =================
g = []
def dogru(y, ad, a, b, renk):
    X = lambda v: 60 + (v + 6) * 30
    g.append(L(X(-6), y, X(4), y, '#222', 1.2))
    for v in range(-6, 5):
        g.append(L(X(v), y - 4, X(v), y + 4, '#222', 1.2))
        g.append(T(X(v), y + 22, str(v).replace('-', '−'), '#222', 12))
    g.append(L(X(a), y, X(b), y, renk, 5))
    for v in (a, b):
        g.append(f'<circle cx="{X(v)}" cy="{y}" r="6" fill="{renk}"/>')
    g.append(T(22, y + 5, ad, renk, 18))
dogru(14, 'a', -2, 3, MAVI)
dogru(70, 'b', -5, 1, TURUNCU)
G8 = svg(376, 98, g)
P = [a * b for a in (-2, 3) for b in (-5, 1)]
assert sorted(P) == [-15, -2, 3, 10]
tablo = ('<table class="tb"><tr><th>a · b</th><th>b = −5</th><th>b = 1</th></tr>'
         '<tr><th>a = −2</th><td><b>10</b></td><td>−2</td></tr><tr><th>a = 3</th><td><b>−15</b></td><td>3</td></tr></table>')
assert max(x * x - y for x in range(-5, 3) for y in range(-1, 5)) == 26
assert max(a * (19 - a) for a in range(1, 19)) == 90
B8 = kutu(8, 'Aralıkta Uç Değerler', 'Bağımsız a, b kapalı aralıkta ise toplam, fark ve çarpımın en büyük ve en küçük değeri uçlardan çıkar.',
    f'<div style="display:flex;align-items:center;justify-content:space-evenly;align-self:stretch">{G8}{tablo}</div>'
    + formul('−15 ≤ a · b ≤ 10', 'Tam sayılarda toplam sabitse yakın olanların çarpımı büyük'),
    ornek(1, 'x, y tam sayı, −5 ≤ x ≤ 2 ve −1 ≤ y ≤ 4 ise <span style="white-space:nowrap">x² − y</span> en çok kaçtır?',
          ['x² en büyük: (−5)² = 25, y en küçük: −1', '25 − (−1)'], '26'),
    ornek(2, 'a ve b pozitif tam sayı, a + b = 19 ise a · b en çok kaçtır?',
          ['Sayılar en yakın: 9 ve 10', '9 · 10'], '90'),
    hata('−6 ≤ a ≤ 2 ise a² en az?', '2² = 4', '0² = 0'))

yaz(D, PID, 'Temel Kavramlar 2', 'Temel Kavramlar 2 – Konu Özeti',
    ['Asal sayılar', 'Aralarında asal sayılar', 'Faktöriyel', 'Sondaki sıfırlar', 'Basamak sayısı', 'En büyük–en küçük değer'],
    '', 'TEMEL KAVRAMLAR 2', [[B1, B2], [B3, B4], [B5, B6], [B7, B8]], sinav='TYT')
