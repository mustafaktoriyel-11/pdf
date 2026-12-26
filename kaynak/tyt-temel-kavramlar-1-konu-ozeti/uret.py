"""TYT Temel Kavramlar 1 konu özeti (yeni düzen: sayfa başına bir konu). Kullanım: python3 uret.py -> konu-ozeti.html"""
import os, sys, math, itertools
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.dont_write_bytecode = True
from ayt_ozet import *

PID = 'tyt-temel-kavramlar-1-konu-ozeti'
ACIK, ACIK2 = '#eef1fd', '#dbe2fb'


# ---------- küçük SVG yardımcıları ----------
def svg(w, h, *g):
    return f'<svg class="graf" viewBox="0 0 {w} {h}" width="{w}" height="{h}">' + ''.join(g) + '</svg>'


def yz(x, y, m, renk=LACIVERT, boy=15, hiza='middle', kalin=700):
    return (f'<text x="{x}" y="{y}" text-anchor="{hiza}" font-family="DejaVu Sans" font-size="{boy}" '
            f'font-weight="{kalin}" fill="{renk}">{m}</text>')


def cz(x1, y1, x2, y2, renk=LACIVERT, k=1.6, kesik=False):
    ek = ' stroke-dasharray="4 3"' if kesik else ''
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{renk}" stroke-width="{k}"{ek}/>'


def dk(x, y, w, h, dolgu=ACIK, renk=MAVI, r=8, k=1.6):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{dolgu}" stroke="{renk}" stroke-width="{k}"/>'


def nk(x, y, renk=MAVI, bos=False, r=5):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{"#fff" if bos else renk}" stroke="{renk}" stroke-width="2"/>'


def dogru(w, y):
    return (cz(8, y, w - 14, y, '#222', 1.4) + f'<path d="M{w-6} {y}l-9-4v8z" fill="#222"/>')


def tik(x, y):
    return cz(x, y - 5, x, y + 5, '#222', 1.3)


def say(n):
    return str(n).replace('-', '−')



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

def kutu(no, ad, kural, ust, o1, o2, h):
    return _kaydet(no, ad, kural, ust, o1, o2, h)
# ================= 1. Rakam ve sayı =================
g = []
for i, (ad, rk, kat) in enumerate((('yüzler', '5', '100'), ('onlar', '0', '10'), ('birler', '7', '1'))):
    x = 2 + i * 70
    g += [yz(x + 30, 13, ad, GRI, 12), dk(x, 19, 60, 36), yz(x + 30, 45, rk, LACIVERT, 23),
          yz(x + 30, 72, f'{rk} · {kat}', MAVI, 13)]
assert 5 * 100 + 0 * 10 + 7 == 507
g += [yz(214, 45, '= 507', TURUNCU, 18, 'start'),
      dk(292, 4, 176, 70, '#fff4ea', TURUNCU, 8, 1.2), yz(380, 24, 'Sayfa numarasında', TURUNCU, 12),
      yz(380, 45, '1–9: 9 rakam', LACIVERT, 13), yz(380, 65, '10–99: 180 rakam', LACIVERT, 13)]
S1 = svg(470, 76, *g)
assert all((10 * b + a) - (10 * a + b) == 9 * (b - a) for a in range(10) for b in range(10))
assert sum(len(str(n)) for n in range(10, 100)) == 180
v1 = [n for n in range(10, 100) if n * 10 - n == 414]
assert v1 == [46]
v2 = [n for n in range(10, 100) if n == 4 * sum(map(int, str(n)))]
assert v2 == [12, 24, 36, 48]
B1 = kutu(1, 'Rakam ve Sayı', 'Rakamlar 0’dan 9’a kadardır; çok basamaklı doğal sayı 0 ile başlamaz.',
    '<style>.kk .formul{font-size:15px;line-height:20px;padding:3px 14px}</style>' + S1
    + '<div class="kk">' + formul('ABC = 100A + 10B + C', 'BA − AB = 9 · (B − A)') + '</div>',
    ornek(1, 'İki basamaklı AB sayısının sağına 0 yazılınca sayı 414 artıyor. AB kaçtır?',
          ['10 · AB − AB = 414', '9 · AB = 414'], '46'),
    ornek(2, 'Kaç iki basamaklı AB sayısı, rakamları toplamının 4 katıdır?',
          ['10A + B = 4A + 4B, B = 2A', '12, 24, 36, 48'], '4'),
    hata('“A5” iki basamaklı bir sayı', 'A = 0 olabilir', 'A ≠ 0'))

# ================= 2. Sayı kümeleri =================
g = [dk(2, 2, 456, 134, '#fff', LACIVERT, 12),
     dk(10, 25, 308, 105, '#f5f7fe', MAVI, 10), dk(18, 48, 232, 77, ACIK, MAVI, 8),
     dk(26, 71, 130, 49, ACIK2, MAVI, 7), dk(328, 25, 122, 105, '#fff4ea', TURUNCU, 10),
     yz(12, 18, 'R: reel (gerçek) sayılar', LACIVERT, 12, 'start'),
     yz(18, 41, 'Q: rasyonel', MAVI, 12, 'start'), yz(26, 64, 'Z: tam sayılar', MAVI, 12, 'start'),
     yz(91, 91, 'N: doğal', MAVI, 12), yz(91, 112, '0, 1, 2, …', LACIVERT, 14),
     yz(203, 101, '−1, −2, …', LACIVERT, 14), yz(284, 84, '2/3', LACIVERT, 14), yz(284, 112, '−0,5', LACIVERT, 14),
     yz(389, 45, 'I: irrasyonel', TURUNCU, 12), yz(389, 72, '√2', LACIVERT, 16), yz(389, 96, 'π', LACIVERT, 16),
     yz(389, 120, '√7', LACIVERT, 16)]
S2 = svg(460, 138, *g)
k1 = [x for x in range(-200, 201) if x != -1 and 10 % (x + 1) == 0]
assert len(k1) == 8
k2 = [n for n in range(1, 21) if math.isqrt(n) ** 2 != n]
assert len(k2) == 16
B2 = kutu(2, 'Sayı Kümeleri', f"{kesir('a', 'b')} biçiminde (a, b tam sayı, b ≠ 0) yazılabilen sayı rasyonel, yazılamayan reel sayı irrasyonel.",
    S2 + '<div class="kk">' + formul('N ⊂ Z ⊂ Q ⊂ R', 'R = Q ∪ I', 'Z⁺ = {1, 2, 3, …}') + '</div>',
    ornek(1, f"x bir tam sayı ve {kesir(10, 'x + 1')} de tam sayı ise x kaç farklı değer alır?",
          ['x + 1 ∈ {∓1, ∓2, ∓5, ∓10}'], '8'),
    ornek(2, 'n = 1, 2, …, 20 için √n sayılarının kaçı irrasyoneldir?',
          ['Rasyonel olanlar: n = 1, 4, 9, 16', '20 − 4'], '16'),
    hata('π sayısı', f"π = {kesir(22, 7)}, rasyonel", f"π irrasyonel, {kesir(22, 7)} yaklaşık"))

# ================= 3. İşlem önceliği =================
g = []
for i, (ad, alt) in enumerate((('( )', 'parantez'), ('aⁿ', 'üs'), ('·  :', 'soldan sağa'), ('+  −', 'soldan sağa'))):
    x, y = 6 + i * 116, 6 + i * 20
    g += [dk(x, y, 96, 56, ACIK), yz(x + 48, y + 26, ad, LACIVERT, 19), yz(x + 48, y + 46, alt, MAVI, 12),
          yz(x + 14, y + 17, str(i + 1), TURUNCU, 13)]
    if i < 3:
        g.append(f'<path d="M{x+100} {y+32}h8v12" fill="none" stroke="{GRI}" stroke-width="1.8"/>'
                 f'<path d="M{x+108} {y+49}l-4-7h8z" fill="{GRI}"/>')
S3 = svg(456, 124, *g)
assert -2 ** 4 == -16 and (-2) ** 4 == 16 and 30 / 5 * 2 == 12
c1 = [x for x in range(-100, 101) if x != -2 and 48 / (x + 2) * 3 == 24]
assert c1 == [4]
# 4 + 5 · 6 + 2: tek parantez çiftinin bütün yerleri
t = ['4', '+', '5', '*', '6', '+', '2']
deg = [eval(''.join(t[:i] + ['('] + t[i:j + 1] + [')'] + t[j + 1:])) for i in (0, 2, 4, 6) for j in (0, 2, 4, 6) if i < j]
assert max(deg) == 56
B3 = kutu(3, 'İşlem Önceliği', 'Sıra: parantez, üs, çarpma–bölme, toplama–çıkarma.',
    S3 + formul('<span>−2<sup>4</sup> = −16</span>', '<span>(−2)<sup>4</sup> = 16</span>'),
    ornek(1, '48 : (□ + 2) · 3 = 24 ise □ yerine hangi sayı yazılmalıdır?',
          ['48 : (□ + 2) = 8', '□ + 2 = 6'], '4'),
    ornek(2, '4 + 5 · 6 + 2 ifadesine bir çift parantez eklenirse sonuç en çok kaç olur?',
          ['(4 + 5) · 6 + 2 = 54 + 2'], '56'),
    hata('30 : 5 · 2', '30 : 10 = 3', '6 · 2 = 12'))

# ================= 4. Tek ve çift =================
def tablo(isl, hucre):
    g = []
    basl = [isl, 'T', 'Ç']
    for r in range(3):
        for c in range(3):
            m = basl[c] if r == 0 else (basl[r] if c == 0 else hucre[r - 1][c - 1])
            bas = r == 0 or c == 0
            g += [dk(2 + c * 54, 2 + r * 38, 54, 38, ACIK2 if bas else '#fff', '#8d9be8', 0, 1.2),
                  yz(29 + c * 54, 27 + r * 38, m, MAVI if bas else LACIVERT, 17)]
    return svg(166, 118, *g)


ad_ = lambda n: 'T' if n % 2 else 'Ç'
h_top = [[ad_(a + b) for b in (1, 2)] for a in (1, 2)]
h_carp = [[ad_(a * b) for b in (1, 2)] for a in (1, 2)]
S4 = yanyana((tablo('+ −', h_top), 'Toplama ve çıkarma'), (tablo('·', h_carp), 'Çarpma'))
d1 = {a % 2 for a in range(-60, 61) for b in range(-200, 201) if 7 * a + 6 == 4 * b}
assert d1 == {0}
assert {(x * x + 5 * x + 8) % 2 for x in range(-50, 51)} == {0}
B4 = kutu(4, 'Tek ve Çift Sayılar', 'Tam sayılarda çarpım tekse her çarpan tektir; çarpanlardan biri çiftse çarpım çifttir.',
    S4 + formul('Çift: 2k', 'Tek: 2k + 1', '<span>k tam sayı; 0 çifttir</span>'),
    ornek(1, 'a ve b tam sayı, 7a + 6 = 4b ise a tek mi, çift mi?',
          ['4b − 6 çift, o hâlde 7a çift.'], 'a çift'),
    ornek(2, 'x tam sayı ise x² + 5x + 8 ifadesi tek mi, çift mi?',
          ['x(x + 5): biri tek, biri çift', 'Çift + 8'], 'Daima çift'),
    hata('a, b tam sayı, a · b çift', 'İkisi de çift', 'En az biri çift'))

# ================= 5. Pozitif ve negatif =================
W = 440
g = [dogru(W, 56)]
for x, ad, renk in ((90, 'a', MAVI), (220, '0', '#222'), (350, '−a', TURUNCU)):
    g += [nk(x, 56, renk), yz(x, 82, ad, renk, 17)]
g += [f'<path d="M90 46Q220 -18 350 46" fill="none" stroke="{TURUNCU}" stroke-width="2"/>'
      f'<path d="M350 46l-11-2 5-8z" fill="{TURUNCU}"/>',
      yz(220, 42, '(−1) ile çarp', TURUNCU, 13),
      yz(90, 104, 'a &lt; 0', MAVI, 14), yz(350, 104, '−a &gt; 0', TURUNCU, 14)]
S5 = svg(W, 110, *g)
iy = [(a, b) for a in (-3, -1, 1, 3) for b in (-2, -1, 1, 2) if a * a * b < 0 and a * b > 0]
assert iy and all(a < 0 and b < 0 for a, b in iy)
for x, y in itertools.combinations([-7, -4.5, -2, -.5], 2):
    assert x * y > 0 and x - y < 0 and x + y < 0
B5 = kutu(5, 'Pozitif ve Negatif Sayılar', 'Çarpma ve bölmede negatif çarpan sayısı çiftse sonuç pozitif, tekse negatiftir (sıfır yokken).',
    S5 + formul('(+) · (+) = (+)', '(−) · (−) = (+)', '(+) · (−) = (−)')
    + formul('<span>a &lt; b ise b − a &gt; 0</span>', '<span>a ≠ 0 ise a² &gt; 0</span>'),
    ornek(1, 'a² · b &lt; 0 ve a · b &gt; 0 ise a ile b’nin işaretleri nedir?',
          ['a² &gt; 0 olduğundan b &lt; 0', 'a · b &gt; 0: aynı işaretli'], 'a &lt; 0, b &lt; 0'),
    ornek(2, 'x &lt; y &lt; 0 ise x · y, x − y ve x + y’nin işaretleri sırasıyla nedir?',
          ['(−)·(−) = +; x &lt; y ise x − y &lt; 0', 'İki negatifin toplamı negatiftir.'], '+, −, −'),
    hata('−a’nın işareti', 'Her zaman negatif', 'a &lt; 0 ise pozitif'))

# ================= 6. Ardışık sayılar =================
g = [dogru(460, 62)]
for i, ad in enumerate(('n − 4', 'n − 2', 'n', 'n + 2', 'n + 4')):
    x = 46 + i * 90
    g += [nk(x, 62, TURUNCU if ad == 'n' else MAVI, r=6), yz(x, 90, ad, TURUNCU if ad == 'n' else LACIVERT, 15)]
    if i < 4:
        g += [f'<path d="M{x+6} 52Q{x+45} 24 {x+84} 52" fill="none" stroke="{MAVI}" stroke-width="1.8"/>',
              yz(x + 45, 28, '+2', MAVI, 14)]
g.append(yz(226, 112, 'ortanca', TURUNCU, 13))
S6 = svg(460, 118, *g)
assert all(sum(range(n - 4, n + 5, 2)) == 5 * n for n in range(-9, 10))
assert {(c - a) * (c - b) for a, b, c in ((2 * k, 2 * k + 2, 2 * k + 4) for k in range(-9, 9))} == {8}
e2 = [x for x in range(-99, 100, 2) if (x + 2) ** 2 - x * x == 48]
assert e2 == [11]
B6 = kutu(6, 'Ardışık Sayılar', 'Ardışık tam sayılar 1’er, ardışık tek ya da ardışık çift sayılar 2’şer artar.',
    S6 + formul('<span>Tam: n, n + 1, n + 2</span>', '<span>Tek / çift: n, n + 2, n + 4</span>')
    + formul('<span>Terim sayısı tekse: ortanca = toplam : terim sayısı</span>'),
    ornek(1, 'a &lt; b &lt; c ardışık çift sayılar ise (c − a) · (c − b) kaçtır?',
          ['c − a = 4, c − b = 2'], '8'),
    ornek(2, 'x &lt; y ardışık tek sayılar ve y² − x² = 48 ise x kaçtır?',
          ['(x + 2)² − x² = 48', '4x + 4 = 48'], '11'),
    hata('Ardışık üç tek sayı (n tek)', 'n, n + 1, n + 3', 'n, n + 2, n + 4'))

# ================= 7. Ardışık toplam =================
g = []
n, a = 4, 24
for r in range(n):
    for c in range(n + 1):
        ilk = c <= r
        g.append(dk(10 + c * a, 6 + r * a, a, a, ACIK2 if ilk else '#ffe6cc', '#fff', 0, 2))
g += [dk(10, 6, 5 * a, 4 * a, 'none', LACIVERT, 0, 1.6),
      yz(10 + 2.5 * a, 122, 'n + 1', LACIVERT, 14), yz(10 + 5 * a + 8, 59, 'n', LACIVERT, 14, 'start')]
s1 = svg(152, 128, *g)
g = []
for r in range(4):
    for c in range(4):
        kat = max(r, c)
        g.append(dk(4 + c * 26, 6 + (3 - r) * 26, 26, 26, ['#dbe2fb', '#ffe6cc', '#b9c6f6', '#ffd09c'][kat], '#fff', 0, 2))
g += [dk(4, 6, 104, 104, 'none', LACIVERT, 0, 1.6), yz(56, 128, 'n', LACIVERT, 14), yz(116, 63, 'n', LACIVERT, 14, 'start')]
s2 = svg(130, 134, *g)
S7 = yanyana((s1, '1 + 2 + 3 + 4 = (4 · 5) : 2'), (s2, '1 + 3 + 5 + 7 = 4²'))
for n in range(1, 40):
    assert 2 * sum(range(1, n + 1)) == n * (n + 1) and sum(range(1, 2 * n, 2)) == n * n
    assert sum(range(2, 2 * n + 1, 2)) == n * (n + 1)
assert sum(range(2, 31, 2)) - sum(range(1, 30, 2)) == 15
assert sum(range(3, 27)) - sum(range(1, 25)) == 48
B7 = kutu(7, 'Ardışık Sayıların Toplamı', 'Eşit aralıklı sayılarda toplam, terim sayısı ile ilk–son ortalamasının çarpımıdır.',
    '<style>.k7 .formul{padding:2px 14px;margin-top:3px;margin-bottom:3px}.k7 .yan>div{padding:0 14px}.k7 .yan{justify-content:center;gap:30px}</style><div class="k7">' + S7 + '</div><div class="k7">' + formul(f"1 + 2 + … + n = {kesir('n(n + 1)', 2)}", '<span>2 + 4 + … + 2n = n(n + 1)</span>',
                '<span>1 + 3 + … + (2n − 1) = n²</span>', '<span>n pozitif tam sayı</span>')
    + formul(f"<span>Terim sayısı = {kesir('son − ilk', 'artış')} + 1</span>") + '</div>',
    ornek(1, '(2 + 4 + … + 30) − (1 + 3 + … + 29) işleminin sonucu kaçtır?',
          ['15 çift var; her farkı 1', '(2 − 1) + (4 − 3) + …'], '15'),
    ornek(2, '1 + 2 + … + 24 = A ise 3 + 4 + … + 26 toplamı A türünden nedir?',
          ['24 terimin her biri 2 artmış.', 'A + 24 · 2'], 'A + 48'),
    hata('4, 5, …, 12 kaç sayı?', '12 − 4 = 8', '12 − 4 + 1 = 9'))

# ================= 8. Sayı doğrusu, en büyük / en küçük =================
X = lambda v: 40 + (v + 4) * 46
g = [dogru(470, 62)]
for v in range(-4, 6):
    g += [tik(X(v), 62), yz(X(v), 86, say(v), '#222', 13)]
g += [cz(X(-3), 62, X(2), 62, MAVI, 5), nk(X(-3), 62, MAVI, True, 6), nk(X(2), 62, MAVI, False, 6),
      cz(X(-3), 34, X(2), 34, TURUNCU, 2), cz(X(-3), 27, X(-3), 41, TURUNCU, 2), cz(X(2), 27, X(2), 41, TURUNCU, 2),
      yz((X(-3) + X(2)) / 2, 24, '2 − (−3) = 5 birim', TURUNCU, 14),
      yz(X(-3), 110, 'dâhil değil', MAVI, 12), yz(X(2), 110, 'dâhil', MAVI, 12),
      yz((X(-3) + X(2)) / 2, 110, '−3 &lt; x ≤ 2', LACIVERT, 14)]
S8 = svg(470, 114, *g)
kareler = [x * x for x in range(-50, 51) if -5 <= x <= 3]
assert (min(kareler), max(kareler)) == (0, 25)
assert min(x for x in range(-50, 51) if -3 < x <= 2) == -2 and 8 * 8 > 7 * 9 > 6 * 10
t36 = [x + 36 // x for x in range(1, 37) if 36 % x == 0]
assert (min(t36), max(t36)) == (12, 37)
B8 = kutu(8, 'En Büyük, En Küçük', 'Pozitif sayılar birbirine yaklaştıkça, toplam sabitse çarpım büyür, çarpım sabitse toplam küçülür.',
    '<style>.k8 .formul{padding:2px 14px}</style>' + S8 + '<div class="k8">' + formul('<span>Uzaklık = büyük − küçük</span>', '<span>8·8 &gt; 7·9 &gt; 6·10</span>') + '</div>',
    ornek(1, 'x tam sayı ve −5 ≤ x ≤ 3 ise x² ifadesinin en küçük ve en büyük değeri nedir?',
          ['En küçük: 0² = 0', 'En büyük: (−5)² = 25'], '0 ve 25'),
    ornek(2, 'x, y pozitif tam sayı ve x · y = 36 ise x + y’nin en küçük ve en büyük değeri nedir?',
          ['En yakın: 6 + 6', 'En uzak: 1 + 36'], '12 ve 37'),
    hata('−3 &lt; x ≤ 2, en küçük tam sayı x', 'x = −3', 'x = −2'))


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
assert 98 + 100 == 198
assert {a + b for a in range(1,10) for b in range(10) if (10*a+b)+(10*b+a) == 132} == {12}
assert sum(1 for a in range(1,10) for b in range(1,10) if 10*b+a - (10*a+b) == 27) == 6
assert sum(1 for x in range(-99,100) if x and 12 % x == 0) == 12 and sum(1 for n in range(1,500) if (n+12) % n == 0) == 6
assert 12-3*2+8/4 == 8 and (-3)**2-3**2+(-1)**3 == -1 and 2+3*(10-2**2)/9 == 4
assert (3*5*7+4*9) % 2 == 1 and {(n*n+n) % 2 for n in range(-9,10,2)} == {0}
assert {(a+b) % 2 for a in range(9) for b in range(9) for c in range(0,9,2) if (a*b+c) % 2} == {0}
assert (-2)*(-3)*(-1) == -6 and sum((23,24,25)) == 72 and sum((16,18,20)) == 54
assert sum((25,27,29,31,33)) == 145 and 25*33 == 825
assert sum(range(1,21)) == 210 and sum(range(1,30,2)) == 225 and sum(range(10,71,3)) == 840
assert max(a*(14-a) for a in range(1,14)) == 49 and max(x*x for x in range(-3,6)) == 25
assert min(a*b*c for a,b,c in itertools.combinations(range(1,20),3) if a+b+c == 20) == 34

EKCSS = """<style>.ust-k svg{display:block;margin:0 auto;max-width:100%}.ust-k .ip{margin:0 8px;text-align:center;font-size:13px;line-height:19px;background:var(--mz1);border-radius:6px;padding:4px 10px}.ust-k .tb{margin:0 auto}.ust-k .tb td,.ust-k .tb th{border-color:var(--kenar);height:23px;padding:1px 14px;font-size:13px}.ust-k .tb td:last-child{font-weight:700;color:var(--lacivert)}.dort{display:grid;grid-template-columns:1fr 1fr;align-self:stretch}.tz{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:4px;text-align:center;padding:8px 10px;font-size:13px}.tz:nth-child(odd){border-right:1px solid var(--kenar)}.tz:nth-child(n+3){border-top:1px solid var(--kenar)}.tz p{margin:0;line-height:18px}.tz .s{font-weight:700}.tz .nd{color:#4a5280;font-size:11.5px}.tz svg{margin:0}</style>"""

S = [
sayfa(1, 'Bir rakamın değeri durduğu yere göre belirlenir; sola her kayışta 10 katına çıkar. Bu yüzden AB sayısı 10A + B’dir.',
  [('Rakamları farklı en büyük iki basamaklı doğal sayı ile en küçük üç basamaklı doğal sayının toplamı kaçtır?','198'),
   ('İki basamaklı AB ve BA sayılarının toplamı 132 ise A + B kaçtır?','12'),
   ('Rakamları sıfırdan farklı AB sayısı, rakamları yer değiştirince 27 artıyor. Bu koşula uyan kaç AB sayısı vardır?','6')],
  'A = 0 olursa sayı iki basamaklı olmaz.'),
sayfa(2, 'Her tam sayı paydası 1 olan bir kesir gibi yazılır (3 = 3/1). Bu yüzden bütün tam sayılar aynı zamanda rasyoneldir.',
  [('−3, 0, 2/5, √9, √5 sayılarından kaçı tam sayıdır?','3'),
   ('x bir tam sayı ve 12/x de tam sayı ise x kaç farklı değer alır?','12'),
   ('(n + 12)/n ifadesini tam sayı yapan kaç pozitif n tam sayısı vardır?','6')],
  '22/7 yalnız yaklaşık değerdir; π’nin ondalık açılımı devretmeden sürer.'),
sayfa(3, 'Aynı ifadeden herkes aynı sonucu bulsun diye bu sıra ortak kabul edilir.',
  [('12 − 3 · 2 + 8 : 4 işleminin sonucu kaçtır?','8'),
   ('(−3)² − 3² + (−1)³ işleminin sonucu kaçtır?','−1'),
   ('2 + 3 · (10 − 2²) : 9 işleminin sonucu kaçtır?','4')],
  'Çarpma ile bölme eşit önceliklidir; soldan sağa yapılır.'),
sayfa(4, 'Çift sayı 2’nin katıdır. Çarpanlardan biri 2 içeriyorsa çarpım da 2 içerir.',
  [('3 · 5 · 7 + 4 · 9 sayısı tek mi, çift mi?','Tek'),
   ('n tek tam sayı ise n² + n tek mi, çift mi?','Çift'),
   ('a, b, c tam sayı; a · b + c tek ve c çift ise a + b tek mi, çift mi?','Çift')],
  'Çarpımın çift olması için bir çift çarpan yeter.'),
sayfa(5, '(−1) ile çarpmak sayıyı sıfırın öbür tarafına taşır. İki kez taşırsan başladığın tarafa dönersin.',
  [('(−2) · (−3) · (−1) işleminin sonucu kaçtır?','−6'),
   ('Sayı doğrusuna göre a · b, b − a ve a − b’nin işaretleri sırasıyla nedir?<svg width="280" height="44" viewBox="0 0 280 44" style="display:block;margin:3px auto 1px;font-family:inherit"><line x1="10" y1="18" x2="270" y2="18" stroke="#0c1a6b" stroke-width="1.4"/><line x1="60" y1="13" x2="60" y2="23" stroke="#0c1a6b" stroke-width="1.4"/><line x1="140" y1="11" x2="140" y2="25" stroke="#0c1a6b" stroke-width="1.4"/><line x1="220" y1="13" x2="220" y2="23" stroke="#0c1a6b" stroke-width="1.4"/><text x="60" y="38" text-anchor="middle" font-size="15" font-weight="700" fill="#1e3fd8">a</text><text x="140" y="38" text-anchor="middle" font-size="13" font-weight="700" fill="#0c1a6b">0</text><text x="220" y="38" text-anchor="middle" font-size="15" font-weight="700" fill="#d96a0b">b</text><circle cx="60" cy="18" r="5" fill="#1e3fd8"/><circle cx="220" cy="18" r="5" fill="#d96a0b"/></svg>','−, +, −'),
   ('a³ · b² &gt; 0 ve a · c &lt; 0 ise a ile c’nin işaretleri sırasıyla nedir?','+, −')],
  'İşaret a’nın kendisine bağlıdır; a negatifse −a pozitiftir.'),
sayfa(6, 'Ardışık tek (ya da çift) sayılar arasında bir sayı atlanır; bu yüzden aralarındaki fark 2’dir.',
  [('Ardışık üç tam sayının toplamı 72 ise en büyüğü kaçtır?','25'),
   ('Ardışık üç çift sayının toplamı 54 ise en küçüğü kaçtır?','16'),
   ('Ardışık beş tek sayının toplamı 145 ise en küçüğü ile en büyüğünün çarpımı kaçtır?','825')],
  'n tek ise n + 1 çift olur; sonraki tek sayı n + 2’dir.'),
sayfa(7, 'Baştan ve sondan birer terim eşlersen her çiftin toplamı aynı çıkar: 1 + n, 2 + (n − 1), …',
  [('Nokta düzeni aynı kuralla 20. sıraya kadar sürerse toplam kaç nokta olur?<svg width="190" height="100" viewBox="0 0 190 100" style="display:block;margin:3px auto 1px;font-family:inherit"><circle cx="20" cy="10" r="6" fill="#1e3fd8"/><circle cx="20" cy="26" r="6" fill="#1e3fd8"/><circle cx="36" cy="26" r="6" fill="#1e3fd8"/><circle cx="20" cy="42" r="6" fill="#1e3fd8"/><circle cx="36" cy="42" r="6" fill="#1e3fd8"/><circle cx="52" cy="42" r="6" fill="#1e3fd8"/><circle cx="20" cy="58" r="6" fill="#1e3fd8"/><circle cx="36" cy="58" r="6" fill="#1e3fd8"/><circle cx="52" cy="58" r="6" fill="#1e3fd8"/><circle cx="68" cy="58" r="6" fill="#1e3fd8"/><circle cx="20" cy="74" r="6" fill="#1e3fd8"/><circle cx="36" cy="74" r="6" fill="#1e3fd8"/><circle cx="52" cy="74" r="6" fill="#1e3fd8"/><circle cx="68" cy="74" r="6" fill="#1e3fd8"/><circle cx="84" cy="74" r="6" fill="#1e3fd8"/><text x="110" y="26" text-anchor="start" font-size="10" font-weight="700" fill="#0c1a6b">1. sıra</text><text x="110" y="42" text-anchor="start" font-size="10" font-weight="700" fill="#0c1a6b">2. sıra</text><text x="110" y="58" text-anchor="start" font-size="10" font-weight="700" fill="#0c1a6b">3. sıra</text><text x="110" y="74" text-anchor="start" font-size="10" font-weight="700" fill="#0c1a6b">4. sıra</text><text x="34" y="96" text-anchor="middle" font-size="15" font-weight="700" fill="#0c1a6b">⋮</text></svg>','210'),
   ('1 + 3 + 5 + … + 29 toplamı kaçtır?','225'),
   ('10 + 13 + 16 + … + 70 toplamı kaçtır?','840')],
  'İlk ve son sayı da sayılır; bu yüzden farka 1 eklenir.'),
sayfa(8, 'Toplam 16 sabitken 8 · 8 = 64, 7 · 9 = 63, 6 · 10 = 60 olur: sayılar uzaklaştıkça çarpım küçülür.',
  [('Kenarları tam sayı olan şekildeki dikdörtgenin alanı en çok kaç cm²’dir?<svg width="240" height="72" viewBox="0 0 240 72" style="display:block;margin:3px auto 1px;font-family:inherit"><rect x="60" y="4" width="120" height="50" rx="0" fill="#e9edfb" stroke="#1e3fd8" stroke-width="1.4"/><text x="120" y="34" text-anchor="middle" font-size="13" font-weight="700" fill="#0c1a6b">alan = ?</text><text x="120" y="69" text-anchor="middle" font-size="12" font-weight="700" fill="#1e3fd8">çevre = 28 cm</text></svg>','49'),
   ('x tam sayı ve −4 &lt; x &lt; 6 ise x² en çok kaçtır?','25'),
   ('a, b, c birbirinden farklı pozitif tam sayılar ve a + b + c = 20 ise a · b · c en az kaçtır?','34')],
  '“&lt;” işareti −3’ü aralığa almaz.'),
]
S[0] = EKCSS + S[0]
YN.yaz_ozet(D, PID, 'Temel Kavramlar 1', ['Rakam ve sayı', 'Sayı kümeleri', 'İşlem önceliği', 'Tek ve çift sayılar', 'Pozitif ve negatif sayılar', 'Ardışık sayılar ve toplamları', 'En büyük ve en küçük'], S)
