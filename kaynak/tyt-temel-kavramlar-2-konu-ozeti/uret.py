"""TYT Temel Kavramlar 2 konu özeti (yeni düzen: sayfa başına bir konu). Kullanım: python3 uret.py -> konu-ozeti.html"""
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



# ===== yeni düzen: sayfa başına bir konu (kaynak/DEVIR-OZET-YENILEME.md) =====
import sys, itertools
from fractions import Fraction as Q
sys.path.insert(0, os.path.join(D, '..', 'ortak')); sys.dont_write_bytecode = True
import ayt_ozet as A
import ozet_yeni as YN
RENK = {'#0f5c3a': '#0b1a7a', '#1b8a5a': '#1e3fd8', '#8fd0ae': '#aebcf5', '#edf8f2': '#eef1ff', '#d4efe1': '#dfe5ff',
        '#cdebdc': '#dfe5ff', '#cfd8d3': '#d5d9ea', '#9cc7b3': '#a9b5e8', '#12894f': '#1e3fd8'}
def boya(s):
    for a, b in RENK.items():
        s = s.replace(a, b)
    return s.replace('<b style="color:#1e3fd8">✓', '<b style="color:#12894f">✓')
KUTU = {}
def ornek(no, soru, cozum, cevap):
    return (f'<div class="h"><b class="et">Örnek {no}</b><p>{soru}</p><div class="y">'
            + ''.join(f'<div>{c}</div>' for c in cozum) + f'<div class="cv">{cevap}</div></div></div>')
def hata(durum, yanlis, dogru):
    return (durum, yanlis, dogru)
def _kaydet(no, ad, kural, ust, o1, o2, h):
    KUTU[no] = (ad, kural, ust, o1, o2, h)
    return ''

RENK.clear()
def kutu(no, ad, kural, ust, o1, o2, h):
    return _kaydet(no, ad, kural, ust, o1, o2, h)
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


if 8 not in KUTU:
    d = B8[B8.index('<div class="dort">'):]
    while d.count('</div>') > d.count('<div'):
        d = d[:d.rfind('</div>')]
    KUTU[8] = ('Sık Tuzaklar', 'Bu dört tuzağa sınavda çok düşülür; ✗ yanlış, ✓ doğru.', d, '', '', None)
def sayfa(n, neden, dene, nedeni='', on=''):
    ad, kural, ust, o1, o2, h = KUTU[n]
    alt = YN.denemeler(*dene)
    if h:
        alt += YN.sik_hata(h[0], nedeni, h[1], h[2])
    return A.kutu(n, ad, kural, on + boya(ust) + YN.neden(neden), boya(o1), boya(o2), alt)

# ---------- cevap denetimi (Sen dene) ----------

asal = lambda n: n > 1 and all(n % d for d in range(2, int(n**.5)+1))
from math import gcd as g, factorial as fk
assert sum(map(asal, range(11, 30))) == 6 and {a*(19-a) for a in range(2,18) if asal(a) and asal(19-a)} == {34}
assert [p for p in range(2,200) if asal(p) and asal(p+10) and asal(p+20)] == [3]
assert sum(g(n,10) == 1 for n in range(1,11)) == 4 and sum(1 for x in range(1,61) if 60 % x == 0 and g(x,60//x) == 1) == 8
assert fk(5)//fk(3) == 20 and [n for n in range(1,30) if fk(n+1)//fk(n-1) == 56] == [7] and sum(map(fk, range(1,31))) % 10 == 3
sif = lambda n: len(str(n)) - len(str(n).rstrip('0'))
assert sif(fk(30)) == 7 and sif(fk(100)) == 24 and sum(sif(fk(n)) == 6 for n in range(100)) == 5
assert len(str(7*10**5)) == 6 and len(str(2**8*5**6)) == 7 and sum(map(int, str(4**5*5**8))) == 4
assert min(n for n in range(1000,10000) if len(set(str(n))) == 4) == 1023 and 7530 + 3057 == 10587
assert max(n for n in range(100,1000) if len(set(str(n))) == 3 and sum(map(int,str(n))) == 15) == 960
D4 = [c for c in itertools.combinations(range(1,23),4) if sum(c) == 22]
assert max(c[3] for c in D4) == 16 and min(c[3] for c in D4) == 7 and sum(range(1,11)) == 55 and sum(range(1,12)) > 60
assert max(a-b for a in range(-3,5) for b in range(1,6)) == 3 and max(x*x for x in range(-6,3)) == 36
assert max(a*b for a in range(-4,4) for b in range(-5,3)) == 20

EKCSS = """<style>.ust-k svg{display:block;margin:0 auto;max-width:100%}.ust-k .ip{margin:0 8px;text-align:center;font-size:13px;line-height:19px;background:var(--mz1);border-radius:6px;padding:4px 10px}.ust-k .tb{margin:0 auto}.ust-k .tb td,.ust-k .tb th{border-color:var(--kenar);height:23px;padding:1px 14px;font-size:13px}.ust-k .tb td:last-child{font-weight:700;color:var(--lacivert)}.dort{display:grid;grid-template-columns:1fr 1fr;align-self:stretch}.tz{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:4px;text-align:center;padding:8px 10px;font-size:13px}.tz:nth-child(odd){border-right:1px solid var(--kenar)}.tz:nth-child(n+3){border-top:1px solid var(--kenar)}.tz p{margin:0;line-height:18px}.tz .s{font-weight:700}.tz .nd{color:#4a5280;font-size:11.5px}.tz svg{margin:0}.baslik-kutusu h1{font-size:18px;line-height:25px}.baslik-kutusu .alt{font-size:11px;line-height:15px}</style>"""

S = [
sayfa(1, '1 sayısının tek böleni vardır; asal sayının ise tam iki böleni olmalıdır. Bu yüzden 1 asal değildir.',
  [('10 ile 30 arasında kaç asal sayı vardır?', '6'), ('a ve b asal sayılar, a + b = 19 ise a · b kaçtır?', '34'), ('Kenar uzunlukları asal sayı olan şekildeki dikdörtgenin çevresi 24 cm ise alanı kaç cm²’dir?<svg width="290" height="92" viewBox="0 0 290 92" style="display:block;margin:3px auto 1px;font-family:inherit"><rect x="60" y="4" width="170" height="66" rx="0" fill="#e9edfb" stroke="#1e3fd8" stroke-width="1.4"/><text x="145.0" y="87" text-anchor="middle" font-size="13" font-weight="700" fill="#0c1a6b">a cm</text><text x="52" y="42.0" text-anchor="end" font-size="13" font-weight="700" fill="#0c1a6b">b cm</text></svg>', '35')],
  '1 asal değildir; en küçük asal sayı 2’dir.'),
sayfa(2, 'Aralarında asallık sayıların kendisine değil, ortak bölenlerine bakar; iki sayı da asal olmak zorunda değildir.',
  [('1’den 10’a kadar olan sayma sayılarından kaçı 10 ile aralarında asaldır?', '4'), ('a ile b aralarında asal ve a/b = 24/36 ise a + b kaçtır?', '5'), ('x ile y aralarında asal pozitif tam sayılar ve x · y = 60 ise kaç farklı (x, y) sıralı ikilisi vardır?', '8')],
  'Ortak bölenleri yalnız 1 ise aralarında asaldır.'),
sayfa(3, 'n nesnede ilk yere n, ikinciye n − 1 seçenek kalır. Bu seçimler çarpılınca n! çıkar.',
  [('5!/3! işleminin sonucu kaçtır?', '20'), ('(n + 1)!/(n − 1)! = 56 ise n kaçtır?', '7'), ('1! + 2! + 3! + … + 30! toplamının birler basamağı kaçtır?', '3')],
  'Önce faktöriyeller ayrı ayrı hesaplanır, sonra çarpılır.'),
sayfa(4, 'Sondaki her sıfır bir 10 = 2 · 5 ister. Faktöriyelde 2’ler boldur; sayıyı 5’ler belirler.',
  [('30! sayısının sonunda kaç sıfır vardır?', '7'), ('100! sayısının sonunda kaç sıfır vardır?', '24'), ('n! sayısının sonunda 6 sıfır olmasını sağlayan kaç n doğal sayısı vardır?', '5')],
  '625 = 5 · 5 · 5 · 5 olduğu için dört tane 5 verir.'),
sayfa(5, '10ⁿ sayısı 1’in yanına n sıfır yazmaktır. k ile çarpınca k’nin yanına n sıfır gelir.',
  [('7 · 10⁵ sayısı kaç basamaklıdır?', '6'), ('2⁸ · 5⁶ sayısı kaç basamaklıdır?', '7'), ('4⁵ · 5⁸ sayısının rakamları toplamı kaçtır?', '4')],
  '10ⁿ sayısında 1 rakamı ve n tane sıfır vardır: n + 1 basamak.'),
sayfa(6, 'Soldaki basamağın değeri en büyüktür; bu yüzden seçime soldan başlanır.',
  [('Rakamları farklı en küçük dört basamaklı doğal sayı kaçtır?', '1023'), ('Karttaki rakamlar birer kez kullanılarak yazılan en büyük ve en küçük dört basamaklı sayıların toplamı kaçtır?<svg width="184" height="46" viewBox="0 0 184 46" style="display:block;margin:3px auto 1px;font-family:inherit"><rect x="4" y="3" width="36" height="40" rx="5" fill="#e9edfb" stroke="#1e3fd8" stroke-width="1.4"/><text x="22" y="30" text-anchor="middle" font-size="19" font-weight="700" fill="#0c1a6b">3</text><rect x="50" y="3" width="36" height="40" rx="5" fill="#e9edfb" stroke="#1e3fd8" stroke-width="1.4"/><text x="68" y="30" text-anchor="middle" font-size="19" font-weight="700" fill="#0c1a6b">0</text><rect x="96" y="3" width="36" height="40" rx="5" fill="#e9edfb" stroke="#1e3fd8" stroke-width="1.4"/><text x="114" y="30" text-anchor="middle" font-size="19" font-weight="700" fill="#0c1a6b">7</text><rect x="142" y="3" width="36" height="40" rx="5" fill="#e9edfb" stroke="#1e3fd8" stroke-width="1.4"/><text x="160" y="30" text-anchor="middle" font-size="19" font-weight="700" fill="#0c1a6b">5</text></svg>', '10587'), ('Rakamları farklı ve rakamları toplamı 15 olan en büyük üç basamaklı sayı kaçtır?', '960')],
  'Üç basamaklı sayıda yüzler basamağı 0 olamaz.'),
sayfa(7, 'Toplam sabit olduğundan bir sayıya eklediğin her birim, başka bir sayıdan eksilir.',
  [('Toplamları 22 olan 4 farklı pozitif tam sayının en büyüğü en çok kaçtır?', '16'), ('Toplamları 22 olan 4 farklı pozitif tam sayının en büyüğü en az kaçtır?', '7'), ('Toplamı 60 olan birbirinden farklı pozitif tam sayılar en çok kaç tanedir?', '10')],
  '“Farklı” dendiği için iki sayı 6 ve 6 olamaz.'),
sayfa(8, 'Bir sayı büyüdükçe toplam da büyür; bu yüzden en büyük ve en küçük değerler aralığın uçlarında aranır. Kare için 0’ı ayrıca kontrol et.',
  [('−3 ≤ a ≤ 4 ve 1 ≤ b ≤ 5 ise a − b en çok kaçtır?', '3'), ('x tam sayı ve −7 < x < 3 ise x² en çok kaçtır?', '36'), ('a ve b tam sayıları sayı doğrularında boyalı aralıklardadır. a · b en çok kaçtır?<svg width="360" height="76" viewBox="0 0 360 76" style="display:block;margin:3px auto 1px;font-family:inherit"><text x="14" y="20" text-anchor="middle" font-size="13" font-weight="700" fill="#1e3fd8">a</text><line x1="40" y1="16" x2="340" y2="16" stroke="#0c1a6b" stroke-width="1.4"/><line x1="40" y1="12" x2="40" y2="20" stroke="#0c1a6b" stroke-width="1.4"/><text x="40" y="33" text-anchor="middle" font-size="10" font-weight="700" fill="#0c1a6b">−6</text><line x1="70" y1="12" x2="70" y2="20" stroke="#0c1a6b" stroke-width="1.4"/><text x="70" y="33" text-anchor="middle" font-size="10" font-weight="700" fill="#0c1a6b">−5</text><line x1="100" y1="12" x2="100" y2="20" stroke="#0c1a6b" stroke-width="1.4"/><text x="100" y="33" text-anchor="middle" font-size="10" font-weight="700" fill="#0c1a6b">−4</text><line x1="130" y1="12" x2="130" y2="20" stroke="#0c1a6b" stroke-width="1.4"/><text x="130" y="33" text-anchor="middle" font-size="10" font-weight="700" fill="#0c1a6b">−3</text><line x1="160" y1="12" x2="160" y2="20" stroke="#0c1a6b" stroke-width="1.4"/><text x="160" y="33" text-anchor="middle" font-size="10" font-weight="700" fill="#0c1a6b">−2</text><line x1="190" y1="12" x2="190" y2="20" stroke="#0c1a6b" stroke-width="1.4"/><text x="190" y="33" text-anchor="middle" font-size="10" font-weight="700" fill="#0c1a6b">−1</text><line x1="220" y1="12" x2="220" y2="20" stroke="#0c1a6b" stroke-width="1.4"/><text x="220" y="33" text-anchor="middle" font-size="10" font-weight="700" fill="#0c1a6b">0</text><line x1="250" y1="12" x2="250" y2="20" stroke="#0c1a6b" stroke-width="1.4"/><text x="250" y="33" text-anchor="middle" font-size="10" font-weight="700" fill="#0c1a6b">1</text><line x1="280" y1="12" x2="280" y2="20" stroke="#0c1a6b" stroke-width="1.4"/><text x="280" y="33" text-anchor="middle" font-size="10" font-weight="700" fill="#0c1a6b">2</text><line x1="310" y1="12" x2="310" y2="20" stroke="#0c1a6b" stroke-width="1.4"/><text x="310" y="33" text-anchor="middle" font-size="10" font-weight="700" fill="#0c1a6b">3</text><line x1="340" y1="12" x2="340" y2="20" stroke="#0c1a6b" stroke-width="1.4"/><text x="340" y="33" text-anchor="middle" font-size="10" font-weight="700" fill="#0c1a6b">4</text><line x1="100" y1="16" x2="310" y2="16" stroke="#1e3fd8" stroke-width="4"/><circle cx="100" cy="16" r="5" fill="#1e3fd8"/><circle cx="310" cy="16" r="5" fill="#1e3fd8"/><text x="14" y="56" text-anchor="middle" font-size="13" font-weight="700" fill="#1e3fd8">b</text><line x1="40" y1="52" x2="340" y2="52" stroke="#0c1a6b" stroke-width="1.4"/><line x1="40" y1="48" x2="40" y2="56" stroke="#0c1a6b" stroke-width="1.4"/><text x="40" y="69" text-anchor="middle" font-size="10" font-weight="700" fill="#0c1a6b">−6</text><line x1="70" y1="48" x2="70" y2="56" stroke="#0c1a6b" stroke-width="1.4"/><text x="70" y="69" text-anchor="middle" font-size="10" font-weight="700" fill="#0c1a6b">−5</text><line x1="100" y1="48" x2="100" y2="56" stroke="#0c1a6b" stroke-width="1.4"/><text x="100" y="69" text-anchor="middle" font-size="10" font-weight="700" fill="#0c1a6b">−4</text><line x1="130" y1="48" x2="130" y2="56" stroke="#0c1a6b" stroke-width="1.4"/><text x="130" y="69" text-anchor="middle" font-size="10" font-weight="700" fill="#0c1a6b">−3</text><line x1="160" y1="48" x2="160" y2="56" stroke="#0c1a6b" stroke-width="1.4"/><text x="160" y="69" text-anchor="middle" font-size="10" font-weight="700" fill="#0c1a6b">−2</text><line x1="190" y1="48" x2="190" y2="56" stroke="#0c1a6b" stroke-width="1.4"/><text x="190" y="69" text-anchor="middle" font-size="10" font-weight="700" fill="#0c1a6b">−1</text><line x1="220" y1="48" x2="220" y2="56" stroke="#0c1a6b" stroke-width="1.4"/><text x="220" y="69" text-anchor="middle" font-size="10" font-weight="700" fill="#0c1a6b">0</text><line x1="250" y1="48" x2="250" y2="56" stroke="#0c1a6b" stroke-width="1.4"/><text x="250" y="69" text-anchor="middle" font-size="10" font-weight="700" fill="#0c1a6b">1</text><line x1="280" y1="48" x2="280" y2="56" stroke="#0c1a6b" stroke-width="1.4"/><text x="280" y="69" text-anchor="middle" font-size="10" font-weight="700" fill="#0c1a6b">2</text><line x1="310" y1="48" x2="310" y2="56" stroke="#0c1a6b" stroke-width="1.4"/><text x="310" y="69" text-anchor="middle" font-size="10" font-weight="700" fill="#0c1a6b">3</text><line x1="340" y1="48" x2="340" y2="56" stroke="#0c1a6b" stroke-width="1.4"/><text x="340" y="69" text-anchor="middle" font-size="10" font-weight="700" fill="#0c1a6b">4</text><line x1="70" y1="52" x2="280" y2="52" stroke="#1e3fd8" stroke-width="4"/><circle cx="70" cy="52" r="5" fill="#1e3fd8"/><circle cx="280" cy="52" r="5" fill="#1e3fd8"/></svg>', '20')],
  'Aralıkta 0 varsa karenin en küçük değeri 0’dır.'),

]
S[0] = EKCSS + S[0]
YN.yaz_ozet(D, PID, 'Temel Kavramlar 2', ['Asal sayılar', 'Aralarında asal', 'Faktöriyel', 'Sondaki sıfırlar', 'Basamak sayısı', 'Rakamlarla en büyük–en küçük', 'Toplamı belli sayılar', 'Uç değerler'], S)
