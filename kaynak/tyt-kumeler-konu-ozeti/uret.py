"""TYT Kümeler konu özeti (mavi tema, 10 kutu, 5 sayfa). Kullanım: python3 uret.py  ->  konu-ozeti.html"""
import os, sys, math
from itertools import combinations, product
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.dont_write_bytecode = True
from ayt_ozet import *

PID = 'tyt-kumeler-konu-ozeti'
ACIK, BOYA = '#f4f6ff', '#b9c6fa'
BK = '<sup>′</sup>'


def alt_kumeler(A):
    A = list(A)
    return [set(c) for r in range(len(A) + 1) for c in combinations(A, r)]


def svg(w, h, *g):
    return (f'<svg class="graf" viewBox="0 0 {w} {h}" width="{w}" height="{h}" xmlns="http://www.w3.org/2000/svg">'
            + ''.join(g) + '</svg>')


def yz(x, y, m, renk=LACIVERT, boy=13, hiza='middle'):
    return (f'<text x="{x}" y="{y}" text-anchor="{hiza}" font-family="DejaVu Sans" font-size="{boy}" '
            f'font-weight="700" fill="{renk}">{m}</text>')


def daire(x, y, r, dolgu='none', renk=MAVI, k=1.8):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{dolgu}" stroke="{renk}" stroke-width="{k}"/>'


def kare(x, y, w, h, dolgu='#fff', renk=MAVI, k=1.4, rx=7):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{dolgu}" stroke="{renk}" stroke-width="{k}"/>'


def cizgi(a, b, c, d, renk=MAVI, k=1.4):
    return f'<line x1="{a}" y1="{b}" x2="{c}" y2="{d}" stroke="{renk}" stroke-width="{k}"/>'


# ================= 1. Küme ve eleman =================
def nk(x, y, m):
    return f'<circle cx="{x-13}" cy="{y-5}" r="3.5" fill="{TURUNCU}"/>' + yz(x, y, m, '#111', 16)


F1 = svg(230, 120,
         yz(14, 24, 'A', MAVI, 17),
         f'<ellipse cx="122" cy="60" rx="102" ry="56" fill="{ACIK}" stroke="{MAVI}" stroke-width="2"/>',
         nk(84, 48, '2'), nk(164, 48, '4'), nk(84, 86, '6'), nk(164, 86, '8'))
B1 = kutu(1, 'Küme ve Eleman', 'Kümede aynı eleman bir kez yazılır, elemanların sırası önemli değildir.',
    '<div class="yandan">' + formul('A = {2, 4, 6, 8}', 'A = {x | x çift, 0 &lt; x &lt; 10}',
                                   '4 ∈ A, 5 ∉ A, s(A) = 4') + F1
    + formul('Eşit: elemanlar aynı', 'Denk: s(A) = s(B)', '∅ = { }, s(∅) = 0') + '</div>',
    ornek(1, 'A = {x | x² &lt; 10, x ∈ ℤ} ise s(A) kaçtır?',
          ['A = {−3, −2, −1, 0, 1, 2, 3}'], 's(A) = 7'),
    ornek(2, 'A = {2, 5, a + 3} ve B = {5, 9, b} eşit kümeler ise a + b kaçtır?',
          ['a + 3 = 9 ve b = 2', 'a + b = 6 + 2'], '8'),
    hata('s({∅}) kaçtır?', '0', '1'))
assert len([x for x in range(-99, 99) if x * x < 10]) == 7
assert {a + b for a, b in product(range(-50, 51), repeat=2) if {2, 5, a + 3} == {5, 9, b}} == {8}
assert len({frozenset()}) == 1

# ================= 2. Alt küme sayısı =================
def kt(x, y, m, w=74):
    return kare(x - w / 2, y - 12, w, 24, '#fff') + yz(x, y + 4.5, m, LACIVERT, 12.5)


X3 = [100, 220, 340]
g = [cizgi(220, 122, x, 86, '#8b9ae0') for x in X3]
g += [cizgi(220, 14, x, 50, '#8b9ae0') for x in X3]
for a, b in ((0, 0), (0, 1), (1, 0), (1, 2), (2, 1), (2, 2)):
    g.append(cizgi(X3[a], 86, X3[b], 50, '#8b9ae0'))
g += [kt(220, 122, '∅'), kt(220, 14, '{a, b, c}', 90)]
g += [kt(x, 86, m) for x, m in zip(X3, ['{a}', '{b}', '{c}'])]
g += [kt(x, 50, m) for x, m in zip(X3, ['{a, b}', '{a, c}', '{b, c}'])]
for y, m in ((18.5, '1 tane'), (54.5, '3 tane'), (90.5, '3 tane'), (126.5, '1 tane')):
    g.append(yz(462, y, m, TURUNCU, 13))
F2 = svg(500, 136, *g)
assert [sum(len(s) == r for s in alt_kumeler('abc')) for r in range(4)] == [1, 3, 3, 1]
B2 = kutu(2, 'Alt Küme Sayısı', 'A’nın her elemanı B’deyse A ⊂ B olur; ∅ her kümenin alt kümesidir.',
    F2 + formul('<span>Alt küme: 2<sup>n</sup></span>', '<span>Öz alt küme: 2<sup>n</sup> − 1</span>', 'r elemanlı: C(n, r)'),
    ornek(1, 'Eleman sayısı 2 artınca alt küme sayısı 96 artan küme kaç elemanlıdır?',
          ['<span>2<sup>n+2</sup> − 2<sup>n</sup> = 96</span>', '<span>3 · 2<sup>n</sup> = 96, 2<sup>n</sup> = 32</span>'], 'n = 5'),
    ornek(2, '7 elemanlı bir kümenin en çok 2 elemanlı kaç alt kümesi vardır?',
          ['C(7, 0) + C(7, 1) + C(7, 2)', '1 + 7 + 21'], '29'),
    hata('{a, b} kümesinin alt küme sayısı', '3', '4 (∅ da sayılır)'))
assert [n for n in range(13) if len(alt_kumeler(range(n + 2))) - len(alt_kumeler(range(n))) == 96] == [5]
assert sum(len(s) <= 2 for s in alt_kumeler(range(7))) == 29

# ================= 3. Koşullu alt küme =================
g = []
gruplar = [(0, 2, 'k eleman', 'mutlaka var', '1 yol', '#e8f6ee', YESIL),
           (2, 1, 'm eleman', 'kesin yok', '1 yol', '#fdecec', KIRMIZI),
           (3, 4, 'kalan n − k − m', 'var ya da yok', '2 yol', ACIK, MAVI)]
x = 20
for _, adet, ust1, ust2, yol, dolgu, renk in gruplar:
    w = adet * 66
    g += [yz(x + w / 2 - 3, 18, ust1, renk, 13.5), yz(x + w / 2 - 3, 37, ust2, renk, 13.5),
          cizgi(x, 48, x + w - 6, 48, renk, 2.5)]
    for i in range(adet):
        g += [kare(x + i * 66, 60, 60, 60, dolgu, renk, 2), yz(x + i * 66 + 30, 97, yol, renk, 16)]
    x += w + 24
F3 = svg(x - 8, 130, *g)
B3 = kutu(3, 'Koşullu Alt Küme', 'Durumu belli olan elemanları ayır, yalnız serbest kalanları say.',
    F3 + formul('<span>k var, m yok: 2<sup>n−k−m</sup></span>',
                '<span>k elemandan en az biri var: 2<sup>n</sup> − 2<sup>n−k</sup></span>'),
    ornek(1, '{a, b, c, d, e, f} kümesinin 3 elemanlı alt kümelerinin kaçında a ile b birlikte bulunmaz?',
          ['Tümü − (a ve b’nin ikisi de olanlar)', 'C(6, 3) − C(4, 1) = 20 − 4'], '16'),
    ornek(2, '{1, 2, 3, …, 8} kümesinin kaç alt kümesinde en küçük eleman 3’tür?',
          ['3 var; 1 ve 2 yok; 4–8 serbest', '<span>2<sup>5</sup></span>'], '32'),
    hata('n elemanlı kümede, a’yı içeren alt küme sayısı', '<span>2<sup>n</sup></span>', '<span>2<sup>n−1</sup></span>'))
assert sum(len(s) == 3 and not {'a', 'b'} <= s for s in alt_kumeler('abcdef')) == 16
assert sum(bool(s) and min(s) == 3 for s in alt_kumeler(range(1, 9))) == 32
for n, k, m in ((7, 2, 1), (6, 3, 2)):
    S = alt_kumeler(range(n))
    assert sum(set(range(k)) <= s and not s & set(range(k, k + m)) for s in S) == 2 ** (n - k - m)
    assert sum(bool(s & set(range(k))) for s in S) == 2 ** n - 2 ** (n - k)

# ================= 4-5. Venn boyama =================
def venn(tur, cid, w=164, h=112, e=False):
    """İki kümeli boyalı Venn; tur: bolge(a, b) -> boyalı mı."""
    r = 36 if not e else 35
    cx1, cx2, cy = w / 2 - 22, w / 2 + 22, h / 2 + (8 if not e else 9)
    A = f'M{cx1-r} {cy}a{r} {r} 0 1 0 {2*r} 0a{r} {r} 0 1 0 {-2*r} 0z'
    B = f'M{cx2-r} {cy}a{r} {r} 0 1 0 {2*r} 0a{r} {r} 0 1 0 {-2*r} 0z'
    tam = f'<rect x="2" y="2" width="{w-4}" height="{h-4}" rx="8"'
    g = [f'<defs><clipPath id="{cid}a"><path d="{A}"/></clipPath><clipPath id="{cid}b"><path d="{B}"/></clipPath></defs>']
    renk = lambda a, b: BOYA if tur(a, b) else '#fff'
    g.append(f'{tam} fill="{renk(False, False)}" stroke="{MAVI if e else "none"}" stroke-width="1.4"/>')
    g.append(f'<path d="{A}" fill="{renk(True, False)}"/><path d="{B}" fill="{renk(False, True)}"/>')
    g.append(f'<g clip-path="url(#{cid}a)"><path d="{B}" fill="{renk(True, True)}"/></g>')
    g.append(f'<path d="{A}" fill="none" stroke="{MAVI}" stroke-width="1.8"/><path d="{B}" fill="none" stroke="{MAVI}" stroke-width="1.8"/>')
    ay = cy - r - 6
    g += [yz(cx1 - 24, ay, 'A', MAVI, 14), yz(cx2 + 24, ay, 'B', MAVI, 14)]
    if e:
        g.append(yz(15, 19, 'E', LACIVERT, 14))
    return svg(w, h, *g)


V = yanyana((venn(lambda a, b: a or b, 'v1'), 'A ∪ B (veya)'), (venn(lambda a, b: a and b, 'v2'), 'A ∩ B (ve)'),
            (venn(lambda a, b: a and not b, 'v3'), 'A \\ B (yalnız A)'),
            (venn(lambda a, b: a != b, 'v4'), '(A \\ B) ∪ (B \\ A)'))
B4 = kutu(4, 'Küme İşlemleri', 'Birleşim en az birinde, kesişim ikisinde birden, fark ise yalnız ilk kümede olanlardır.',
    V + formul('A ∪ ∅ = A', 'A ∩ ∅ = ∅', 'A ⊂ B ise A ∩ B = A, A ∪ B = B'),
    ornek(1, 'A ∩ B = {2, 5}, A \\ B = {1, 3} ve A ∪ B = {1, 2, 3, 5, 8, 9} ise B kümesi nedir?',
          ['A ∪ B’den A \\ B’yi çıkar.'], 'B = {2, 5, 8, 9}'),
    ornek(2, 'A ⊂ B, s(A) = 4 ve s(B) = 9 ise s(A ∪ B) + s(B \\ A) kaçtır?',
          ['s(A ∪ B) = 9, s(B \\ A) = 9 − 4 = 5'], '14'),
    hata('A \\ B ile B \\ A', 'Her zaman eşittir', 'A ≠ B ise farklıdır'))
U = {1, 2, 3, 5, 8, 9}
cz = [b for b in alt_kumeler(U) for a in [({2, 5} | {1, 3})] if a & b == {2, 5} and a - b == {1, 3} and a | b == U]
assert cz == [{2, 5, 8, 9}]
a_, b_ = set(range(4)), set(range(9))
assert len(a_ | b_) + len(b_ - a_) == 14

# ================= 5. Tümleme =================
V = yanyana((venn(lambda a, b: not (a or b), 't1', 210, 116, True), '<span>(A ∪ B)′ = A′ ∩ B′</span>'),
            (venn(lambda a, b: not (a and b), 't2', 210, 116, True), '<span>(A ∩ B)′ = A′ ∪ B′</span>'))
B5 = kutu(5, 'Tümleme ve De Morgan', 'A′, evrensel küme E’de olup A’da olmayan elemanlardır.',
    V + formul('s(A′) = s(E) − s(A)', 'A \\ B = A ∩ B′', '(A′)′ = A') + formul('A ∪ A′ = E', 'A ∩ A′ = ∅'),
    ornek(1, '(A′ ∪ B)′ ifadesinin en sade biçimi nedir?',
          ['De Morgan: (A′)′ ∩ B′ = A ∩ B′'], 'A \\ B'),
    ornek(2, 's(E) = 24, s(A′) = 15, s(B′) = 10, s(A′ ∩ B′) = 6 ise s(A ∩ B) kaçtır?',
          ['s(A) = 9, s(B) = 14, birleşim 24 − 6', '9 + 14 − 18'], '5'),
    hata('(A ∩ B)′ nedir?', 'A′ ∩ B′', 'A′ ∪ B′'))
E = set(range(4))
assert all(E - ((E - a) | b) == a - b for a in alt_kumeler(E) for b in alt_kumeler(E))
# 24 elemanlı evrende bölge sayıları (yalnız A, ortak, yalnız B, dışarı) taranır
cz = {o for x, o, z in product(range(25), repeat=3) for t in [24 - x - o - z]
      if t >= 0 and 24 - x - o == 15 and 24 - o - z == 10 and t == 6}
assert cz == {5}

# ================= 6. İki küme =================
g = [kare(4, 4, 392, 192, '#fff', MAVI, 1.6, 10), yz(22, 27, 'E', LACIVERT, 16),
     daire(160, 108, 74), daire(240, 108, 74),
     yz(100, 33, 'A', MAVI, 16), yz(300, 33, 'B', MAVI, 16),
     yz(123, 114, 'x', LACIVERT, 19), yz(200, 114, 'y', TURUNCU, 19), yz(277, 114, 'z', LACIVERT, 19),
     yz(362, 176, 't', GRI, 19)]
F6 = svg(400, 200, *g).replace('width="400" height="200"', 'width="324" height="162"')
B6 = kutu(6, 'İki Kümede Sayma', 'Toplarken iki kez sayılan ortak bölgeyi bir kez çıkar.',
    F6 + formul('s(A ∪ B) = s(A) + s(B) − s(A ∩ B)') + formul('s(A) = x + y', 'Yalnız A: x', 'Hiçbiri: t'),
    ornek(1, 's(A \\ B) = 9, s(B) = 11, s(B′) = 13 ise s(E) ve s((A ∪ B)′) kaçtır?',
          ['s(E) = 11 + 13 = 24', 't = s(B′) − s(A \\ B) = 13 − 9'], '24 ve 4'),
    ornek(2, 's(E) = 17, s(A) = 12, s(B) = 9 ise s(A ∩ B) en az kaçtır?',
          ['s(A ∪ B) ≤ 17', '12 + 9 − s(A ∩ B) ≤ 17'], '4'),
    hata('Yalnız A’nın eleman sayısı', 's(A)', 's(A) − s(A ∩ B)'))
cz = {(x + y + z + t, t) for x, y, z, t in product(range(25), repeat=4) if x == 9 and y + z == 11 and x + t == 13}
assert cz == {(24, 4)}
assert min(y for y in range(10) if 17 - (12 - y) - y - (9 - y) >= 0) == 4

# ================= 7. Üç küme =================
g = [kare(4, 4, 392, 240, '#fff', MAVI, 1.6, 10), yz(22, 27, 'E', LACIVERT, 16),
     daire(165, 98, 70), daire(235, 98, 70), daire(200, 158, 70),
     yz(84, 56, 'A', MAVI, 16), yz(316, 56, 'B', MAVI, 16), yz(286, 210, 'C', MAVI, 16)]
for x, y, m, r in ((128, 85, 'a', LACIVERT), (272, 85, 'b', LACIVERT), (200, 201, 'c', LACIVERT),
                   (200, 73, 'd', TURUNCU), (156, 142, 'e', TURUNCU), (244, 142, 'f', TURUNCU),
                   (200, 126, 'g', KIRMIZI), (362, 228, 'h', GRI)):
    g.append(yz(x, y, m, r, 18))
F7 = svg(400, 248, *g).replace('width="400" height="248"', 'width="300" height="186"')
B7 = kutu(7, 'Üç Kümede Sayma', 'Venn şemasını en içteki üçlü kesişimden başlayarak doldur.',
    '<div class="yandan">' + formul('Yalnız bir: a + b + c', 'Yalnız iki: d + e + f', 'En az iki: d + e + f + g',
                                   'Hiçbiri: h') + F7 + '</div>'
    + formul('<span style="font-size:14.5px">s(A∪B∪C) = s(A) + s(B) + s(C) − s(A∩B) − s(A∩C) − s(B∩C) + s(A∩B∩C)</span>'),
    ornek(1, 's(A) + s(B) + s(C) = 45; yalnız iki kümede 7, üç kümede de 4 eleman var. s(A ∪ B ∪ C) kaçtır?',
          ['İkililer 2, üçlüler 3 kez sayılır.', '45 − 7 − 2 · 4'], '30'),
    ornek(2, 's(A) = 12, s(A ∩ B) = 4, s(A ∩ C) = 6 ve yalnız A’da 5 eleman varsa s(A ∩ B ∩ C) kaçtır?',
          ['d + e + g = 12 − 5 = 7', '(d + g) + (e + g) = 10, g = 10 − 7'], '3'),
    hata('s(A ∩ B) hangi bölgedir?', 'd', 'd + g'))
# yalnız bir = s; toplam = s + 2·7 + 3·4
assert [s + 7 + 4 for s in range(46) if s + 2 * 7 + 3 * 4 == 45] == [30]
# A içindeki bölgeler: yalnız A = 5, d, e, g
assert {g for d, e, g in product(range(13), repeat=3) if 5 + d + e + g == 12 and d + g == 4 and e + g == 6} == {3}

# ================= 8. Aralıklar =================
X = lambda v: 40 + (v + 4) * 52
g = [cizgi(14, 130, 610, 130, '#222', 1.4), '<path d="M616 130l-9-4v8z" fill="#222"/>']
for v in range(-4, 7):
    g += [cizgi(X(v), 125, X(v), 135, '#222'), yz(X(v), 152, str(v).replace('-', '−'), '#222', 13)]
for a, b, y, renk, ad, ucA, ucB in ((-3, 2, 92, MAVI, 'M = [−3, 2)', True, False),
                                    (-1, 5, 48, TURUNCU, 'N = (−1, 5]', False, True)):
    g.append(cizgi(X(a), y, X(b), y, renk, 4))
    for v, dolu in ((a, ucA), (b, ucB)):
        g.append(daire(X(v), y, 5.5, renk if dolu else '#fff', renk, 2.2))
    g.append(yz((X(a) + X(b)) / 2, y - 12, ad, renk, 14))
g += [f'<rect x="{X(-1)}" y="124" width="{X(2)-X(-1)}" height="5" fill="{YESIL}"/>',
      yz(X(.5), 174, 'M ∩ N = (−1, 2)', YESIL, 14)]
F8 = svg(630, 182, *g).replace('width="630" height="182"', 'width="520" height="150"')
B8 = kutu(8, 'Aralıklarda Küme İşlemi', 'Dolu uç dâhil, boş uç hariçtir; sayma formüllerinde a &lt; b tam sayıdır.',
    F8 + formul('[a, b]: b − a + 1 tam sayı', '[a, b) veya (a, b]: b − a', '(a, b): b − a − 1'),
    ornek(1, 'A = [−4, 3] ve B = (0, 6) ise A \\ B kümesinde kaç tam sayı vardır?',
          ['A \\ B = [−4, 0]', '0 − (−4) + 1'], '5'),
    ornek(2, 'A = (−∞, 2) ve B = [−5, ∞) ise A ∩ B’deki tam sayıların toplamı kaçtır?',
          ['A ∩ B = [−5, 2)', '−5 − 4 − 3 − 2 − 1 + 0 + 1'], '−14'),
    hata('(2, 6) aralığındaki tam sayı adedi', '6 − 2 = 4', '6 − 2 − 1 = 3'))
R = range(-100, 100)
assert len([n for n in R if -4 <= n <= 3 and not 0 < n < 6]) == 5
assert sum(n for n in R if n < 2 and n >= -5) == -14

# ================= 9. Katlar =================
X = lambda v: 26 + (v - 1) * 25
g = [cizgi(14, 80, 626, 80, '#222', 1.4)]
for v in range(1, 25):
    g.append(cizgi(X(v), 76, X(v), 84, '#222'))
for v in range(4, 25, 4):
    r = YESIL if v % 6 == 0 else MAVI
    g += [cizgi(X(v), 76, X(v), 50, r, 1.6), daire(X(v), 36, 14, '#fff', r, 2), yz(X(v), 41, v, r, 13)]
for v in range(6, 25, 6):
    r = YESIL if v % 4 == 0 else TURUNCU
    g += [cizgi(X(v), 84, X(v), 110, r, 1.6), daire(X(v), 124, 14, '#fff', r, 2), yz(X(v), 129, v, r, 13)]
g += [yz(14, 13, '4’ün katları', MAVI, 14, 'start'), yz(14, 158, '6’nın katları', TURUNCU, 14, 'start'),
      yz(626, 158, 'Yeşil: ortak (12’nin katı)', YESIL, 14, 'end')]
F9 = svg(640, 166, *g).replace('width="640" height="166"', 'width="540" height="140"')
B9 = kutu(9, 'Katlarla Küme Kurma', 'Pozitif k ve m’nin ortak katları EKOK’un katlarıdır; ⌊ ⌋ aşağı yuvarlar.',
    F9 + formul(f"<span>1’den n’ye k’nın katlarının sayısı: ⌊{kesir('n', 'k')}⌋</span>", 'k ve m’nin ortak katı: EKOK(k, m)’nin katı'),
    ornek(1, '1’den 100’e kadar 6’nın katı olup 9’un katı olmayan kaç sayı vardır?',
          [f"6’nın katı 16; EKOK = 18’in katı 5", '16 − 5'], '11'),
    ornek(2, '7’nin katı olan iki basamaklı doğal sayıların kümesi kaç elemanlıdır?',
          ['1–99 arasında 14, 1–9 arasında 1 tane', '14 − 1'], '13'),
    hata('4’ün ve 6’nın ortak katları', '24’ün katları', '12’nin katları'))
assert len([n for n in range(1, 101) if n % 6 == 0 and n % 9]) == 11
assert len([n for n in range(10, 100) if n % 7 == 0]) == 13

# ================= 10. Kartezyen çarpım =================
g = Graf(-.5, 3.9, -.5, 2.9, 70, 58)
for x in (1, 2, 3):
    g.isaret_x(x)
    for y in (1, 2):
        g.kilavuz(x, y); g.nokta(x, y, TURUNCU)
for y in (1, 2):
    g.isaret_y(y)
    g.cizgi_px(g.X(0), g.Y(y), g.X(3), g.Y(y), GRI, 1, True)
g.yazi(3, 2, '(3, 2)', TURUNCU, 13, dx=10, dy=-9)
g.yazi(1, 1, '(1, 1)', TURUNCU, 13, 'start', dx=7, dy=-9)
F10 = g.svg()
B10 = kutu(10, 'Kartezyen Çarpım', 'A × B, birinci bileşeni A’dan, ikinci bileşeni B’den alınan sıralı ikililerin kümesidir.',
    '<div class="yandan">' + formul('A = {1, 2, 3}, B = {1, 2}', 's(A × B) = s(A) · s(B)',
                                   '<span>A × B’nin alt küme sayısı: 2<sup>s(A) · s(B)</sup></span>') + F10 + '</div>',
    ornek(1, 's(A × B) = 18 ve s(A) = s(B) + 3 ise s(A) kaçtır?',
          ['b · (b + 3) = 18, b = 3'], 's(A) = 6'),
    ornek(2, 'A = {1, 2, 3}, B = {2, 3, 4, 5} ise (A × B) ∩ (B × A) kaç elemanlıdır?',
          ['İki bileşen de A ∩ B = {2, 3}’ten gelir.', '2 · 2'], '4'),
    hata('Sıralı ikilide sıra', '(2, 5) = (5, 2)', '(2, 5) ≠ (5, 2)'))
assert {b + 3 for b in range(19) if (b + 3) * b == 18} == {6}
A_, B_ = [1, 2, 3], [2, 3, 4, 5]
assert len(set(product(A_, B_)) & set(product(B_, A_))) == 4

yaz(D, PID, 'Kümeler', 'Kümeler – Konu Özeti',
    ['Küme ve eleman', 'Alt küme sayısı', 'Küme işlemleri', 'Tümleme', 'Eleman sayısı', 'Aralıklar ve katlar',
     'Kartezyen çarpım'],
    '', 'KÜMELER', [[B1, B2], [B3, B4], [B5, B6], [B7, B8], [B9, B10]], sinav='TYT')
