"""TYT Kombinasyon konu özeti (mavi tema, 10 kutu, 5 sayfa). Kullanım: python3 uret.py  ->  konu-ozeti.html"""
import os, sys
from itertools import combinations, permutations, product
from math import comb, perm, factorial
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.dont_write_bytecode = True
from ayt_ozet import *
import ayt_ozet

PID = 'tyt-kombinasyon-konu-ozeti'
ayt_ozet.CSS += '''.formul{font-size:15.5px;line-height:21px;padding:2px 12px}
.ust-k{padding:3px 10px;gap:3px}.h p{margin-bottom:3px}'''

ACIK, PEMBE = '#e6eafc', '#fdeede'


# ---------- SVG yardımcıları ----------
def svg(w, h, g):
    return f'<svg class="graf" viewBox="0 0 {w} {h}" width="{w}" height="{h}">' + ''.join(g) + '</svg>'


def yz(x, y, m, renk=LACIVERT, boy=13, hiza='middle'):
    return (f'<text x="{x}" y="{y}" text-anchor="{hiza}" font-family="DejaVu Sans" font-size="{boy}" '
            f'font-weight="700" fill="{renk}">{m}</text>')


def cz(a, b, c, d, renk='#222', k=1.4, kesik=False):
    ek = ' stroke-dasharray="4 3"' if kesik else ''
    return f'<line x1="{a}" y1="{b}" x2="{c}" y2="{d}" stroke="{renk}" stroke-width="{k}"{ek}/>'


def dk(x, y, w, h, dolgu=ACIK, renk=MAVI, k=1.5, r=6):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{dolgu}" stroke="{renk}" stroke-width="{k}"/>'


def dr(x, y, r, dolgu=MAVI, renk=MAVI, k=1.8):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{dolgu}" stroke="{renk}" stroke-width="{k}"/>'


def rk(x):
    return f'<span>{x}</span>'


# ===== 1. Seçme =====
g = []
H = 'ABCD'
for i, h in enumerate(H):
    g.append(yz(50 + i * 48, 13, h, '#222', 14))
    g.append(yz(10, 34 + i * 25, h, '#222', 14))
    for j, k in enumerate(H):
        x, y = 28 + j * 48, 19 + i * 25
        if j > i:
            g.append(dk(x, y, 44, 22)); g.append(yz(x + 22, y + 16, h + k))
        elif j < i:
            g.append(dk(x, y, 44, 22, '#f2f2f4', '#c4c6d4', 1)); g.append(yz(x + 22, y + 16, h + k, GRI))
        else:
            g.append(cz(x + 13, y + 11, x + 31, y + 11, '#c4c6d4', 1.4))
assert len(list(combinations(H, 2))) == 6 == comb(4, 2) and perm(4, 2) == 12
G1 = svg(220, 120, g)
tek = sum(1 for p in combinations(range(1, 10), 2) if sum(p) % 2)
assert tek == 20 == 5 * 4
assert len(list(combinations(range(7), 3))) == 35 and len(list(permutations(range(7), 3))) == 210
assert len(list(combinations(range(6), 2))) == 15
B1 = kutu(1, 'Seçme: Kombinasyon', 'Sıra önemli değilse kombinasyon, sıra ya da görev farkı varsa permütasyon kullan.',
    yandan((rk(f"C(n, r) = {kesir('n!', 'r!·(n−r)!')} (0 ≤ r ≤ n)"), 'Mavi: C(4, 2) = 6 seçim', 'Sıralı olsa: P(4, 2) = 12'), G1),
    ornek(1, '1’den 9’a kadar numaralı 9 karttan aynı anda 2 kart çekiliyor. Toplam tek olan kaç çekiliş vardır?',
          ['Biri tek (5), biri çift (4) olmalı.', 'C(5, 1) · C(4, 1) = 5 · 4'], '20'),
    ornek(2, '7 farklı kitaptan 3’ü çantaya kaç türlü konur? 3’ü rafa yan yana kaç türlü dizilir?',
          ['Çanta: C(7, 3) = 35', 'Raf: P(7, 3) = 7 · 6 · 5'], '35 ve 210'),
    hata('6 kişiden 2 nöbetçi', '6 · 5 = 30', rk(f"{kesir('6 · 5', '2 · 1')} = 15")))

# ===== 2. Özellikler =====
g = []
for i in range(7):
    g.append(dr(40 + i * 40, 15, 13, MAVI if i < 2 else '#fff', MAVI if i < 2 else TURUNCU, 2.4))
def ayrac(a, b, y, renk):
    return f'<path d="M{a} {y}v6H{b}v-6" fill="none" stroke="{renk}" stroke-width="1.8"/>'
g += [ayrac(27, 93, 32, MAVI), ayrac(107, 293, 32, TURUNCU), yz(60, 55, '2’sini al', MAVI, 13),
      yz(200, 55, '5’ini bırak', TURUNCU, 13), yz(336, 21, 'C(7, 2) = C(7, 5)', LACIVERT, 15, 'start')]
assert comb(7, 2) == comb(7, 5)
G2 = svg(490, 60, g)
assert comb(9, 7) == 36
assert [n for n in range(3, 100) if comb(n, 3) == 2 * comb(n, 2)] == [8]
assert all(comb(n, r) + comb(n, r + 1) == comb(n + 1, r + 1) for n in range(12) for r in range(n))
assert [x for x in range(11) if comb(10, x) == comb(10, 4)] == [4, 6]
B2 = kutu(2, 'C(n, r) Özellikleri', 'r tanesini seçmek, kalan n − r tanesini dışarıda bırakmaktır (0 ≤ r ≤ n).',
    G2 + '<style>.oz .formul{font-size:13.5px;line-height:18px;padding:1px 9px}.oz{display:flex;flex-direction:column;gap:4px}</style><div class="oz">'
    + formul('C(n, r) = C(n, n − r)', 'C(n, 0) = C(n, n) = 1', 'C(n, 1) = n')
    + formul('C(n, a) = C(n, b) ⇒ a = b veya a + b = n', 'C(n, r) + C(n, r+1) = C(n+1, r+1) (r &lt; n)') + '</div>',
    ornek(1, 'Bir sınavda 9 sorudan 7’si cevaplanacaktır. Sorular kaç farklı biçimde seçilir?',
          ['C(9, 7) = C(9, 2)', rk(f"{kesir('9 · 8', '2')}")], '36'),
    ornek(2, 'C(n, 3) = 2 · C(n, 2) ise n kaçtır? (n ≥ 3)',
          [rk(f"{kesir('n(n−1)(n−2)', '6')} = n(n − 1)"), 'n − 2 = 6'], '8'),
    hata('C(10, x) = C(10, 4)', 'yalnız x = 4', 'x = 4 veya x = 6'))

# ===== 3. Dâhil / hariç =====
def kisi(x, y, renk, dolgu):
    return (dr(x, y, 9, dolgu, renk, 2)
            + f'<path d="M{x-14} {y+32}v-6a14 12 0 0 1 28 0v6z" fill="{dolgu}" stroke="{renk}" stroke-width="2"/>')
def satir(y, ad, ilk, not_):
    g = [yz(8, y + 17, ad, LACIVERT, 14, 'start')]
    g.append(kisi(102, y, ilk[0], ilk[1]))
    g.append(yz(102, y + 48, ilk[2], ilk[0], 12))
    g.append(dk(150, y - 14, 208, 52, 'none', GRI, 1.2, 10))
    g += [kisi(174 + i * 40, y, MAVI, ACIK) for i in range(5)]
    g.append(yz(372, y + 17, not_, '#222', 13, 'start'))
    return g
g = (satir(24, 'Dâhil', (YESIL, '#d9f2e5', 'kesin var'), '5 kişiden r − 1 seç')
     + satir(96, 'Hariç', (KIRMIZI, '#fde2e2', 'kesin yok'), '5 kişiden r seç'))
G3 = svg(520, 150, g)
a3 = [s for s in combinations(range(1, 9), 4) if min(s) == 3]
assert len(a3) == 10 == comb(5, 3)
a4 = [s for s in combinations(range(8), 3) if (0 in s) == (1 in s)]
assert len(a4) == 26 == comb(6, 1) + comb(6, 3)
assert len([s for s in combinations(range(7), 3) if 0 in s]) == comb(6, 2) == 15 and comb(7, 2) == 21
B3 = kutu(3, 'Dâhil ve Hariç', 'Kesin seçileni yerine koy, kesin seçilmeyeni listeden sil, kalanlardan seç.',
    formul('1 kişi dâhil: C(n−1, r−1) (r ≥ 1)', '1 kişi hariç: C(n−1, r) (r &lt; n)') + G3,
    ornek(1, '{1, 2, …, 8} kümesinin 4 elemanlı alt kümelerinin kaçında en küçük eleman 3’tür?',
          ['3 alınır, 1 ve 2 atılır.', '4, 5, 6, 7, 8 içinden C(5, 3)'], '10'),
    ornek(2, '8 kişiden 3’ü geziye gidecek. Ece ile Can ya birlikte gidecek ya da ikisi de kalacak. Kaç seçim olur?',
          ['İkisi gider: C(6, 1) = 6', 'İkisi kalır: C(6, 3) = 20'], '26'),
    hata('7 kişiden 3 kişi, Ali kesin var', 'C(7, 2) = 21', 'C(6, 2) = 15'))

# ===== 4. En az / en çok =====
say = [sum(1 for s in combinations(range(7), 3) if sum(i < 4 for i in s) == k) for k in range(4)]
assert say == [1, 12, 18, 4] and sum(say) == 35
g = [cz(40, 150, 420, 150)]
for k, v in enumerate(say):
    x = 70 + k * 90
    h = v * 6
    g.append(dk(x, 150 - h, 50, h, PEMBE if k == 0 else ACIK, TURUNCU if k == 0 else MAVI, 1.6, 0))
    g.append(yz(x + 25, 144 - h, v, TURUNCU if k == 0 else MAVI, 14))
    g.append(yz(x + 25, 168, f'{k} kız', '#222', 13))
g += [f'<path d="M160 180v8H390v-8" fill="none" stroke="{MAVI}" stroke-width="1.8"/>',
      yz(275, 206, 'en az 1 kız = 35 − 1 = 34', MAVI, 14),
      yz(432, 50, '4 kız, 3 erkekten', '#222', 13, 'start'), yz(432, 70, '3 kişilik ekip', '#222', 13, 'start'),
      yz(432, 96, 'toplam C(7, 3) = 35', LACIVERT, 13, 'start')]
G4 = svg(600, 214, g)
kit = [s for s in combinations(range(9), 3) if sum(i >= 5 for i in s) <= 1]
assert len(kit) == 50 == comb(5, 3) + comb(4, 1) * comb(5, 2)
top = [s for s in combinations(range(10), 3) if len({i < 6 for i in s}) == 2]
assert len(top) == 96 == comb(10, 3) - comb(6, 3) - comb(4, 3)
B4 = kutu(4, 'En Az, En Çok', '“En az 1” için tüm seçimlerden hiç olmayanları çıkar; “en çok” için durumları topla.',
    G4,
    ornek(1, '5 farklı roman ve 4 farklı şiir kitabından 3 kitap alınacak. En çok 1’i şiir olacaksa kaç seçim vardır?',
          ['0 şiir: C(5, 3) = 10', '1 şiir: 4 · C(5, 2) = 40'], '50'),
    ornek(2, '6 kırmızı ve 4 beyaz farklı bilyeden 3’ü alınıyor. İki renkten de bilye bulunan kaç seçim vardır?',
          ['Tümü − hep kırmızı − hep beyaz', '120 − 20 − 4'], '96'),
    hata('“En az 2 kız” isteniyor', 'tümü − (0 kız)', 'tümü − (0 kız) − (1 kız)'))

# ===== 5. Gruplara ayırma =====
def takim(x, y, harfler):
    return [dk(x, y, 76, 32), yz(x + 38, y + 21, harfler)]
g = [yz(8, 16, 'A, B, C, D → ikişerli iki grup', '#222', 13, 'start')]
ayr = [('A B', 'C D'), ('A C', 'B D'), ('A D', 'B C')]
for i, (p, q) in enumerate(ayr):
    x = 14 + i * 196
    g += takim(x, 30, p) + takim(x + 82, 30, q)
    g += takim(x, 94, q) + takim(x + 82, 94, p)
    g.append(cz(x + 79, 68, x + 79, 88, GRI, 1.4, True))
g += [yz(300, 148, 'İsimsiz grup: alt ve üst aynı ayırma → 3', MAVI, 13),
      yz(300, 170, 'İsimli grup (1. ve 2. masa): 6 farklı durum', TURUNCU, 13)]
assert len({frozenset([s, tuple(sorted(set(range(4)) - set(s)))]) for s in combinations(range(4), 2)}) == 3
G5 = svg(600, 178, g)
tek5 = [s for s in combinations(range(8), 5) if (0 in s) == (1 in s)]
assert len(tek5) == 26 == comb(6, 3) + comb(6, 5)
ay = set()
for p in permutations(range(7)):
    ay.add(frozenset([frozenset(p[:3]), frozenset(p[3:5]), frozenset(p[5:])]))
assert len(ay) == 105 == comb(7, 3) * comb(4, 2) // 2
B5 = kutu(5, 'Gruplara Ayırma', 'Grupları sırayla seçip çarp; isimsiz ve eşit büyüklükte k grup varsa k!’e böl.',
    formul(rk(f"n = a + b + c, gruplar isimli: C(n, a) · C(n−a, b) · C(c, c)")) + G5,
    ornek(1, '8 kişi, 5 ve 3 kişilik iki tekneye binecek. Ali ile Veli aynı teknede olacaksa kaç yerleşim vardır?',
          ['5’likte: C(6, 3) = 20', '3’lükte: C(6, 1) = 6'], '26'),
    ornek(2, '7 farklı oyuncak; 3, 2 ve 2’lik isimsiz paketlere kaç farklı biçimde ayrılır?',
          [rk('C(7, 3) · C(4, 2) · C(2, 2) = 210'), 'İki tane 2’lik paket: 210 : 2!'], '105'),
    hata('6 kişi: isimsiz 4 + 2', 'C(6, 4) : 2! = 7,5', 'C(6, 4) = 15'))

# ===== 6. Özdeş nesneler =====
g = [yz(300, 16, '6 özdeş top, 3 farklı kutu: toplar + 2 ayraç', '#222', 13)]
def dizi(y, m, ad):
    g = []
    for i, c in enumerate(m):
        x = 100 + i * 40
        g.append(dr(x, y, 12) if c == 'o' else dk(x - 4, y - 18, 8, 36, TURUNCU, TURUNCU, 1, 2))
    g.append(yz(445, y + 5, ad, LACIVERT, 14, 'start'))
    return g
for y, m in ((50, 'oo|ooo|o'), (100, '|oooo|oo')):
    n = [len(p) for p in m.split('|')]
    assert sum(n) == 6 and len(n) == 3
    g += dizi(y, m, f'{n[0]} + {n[1]} + {n[2]}')
g.append(yz(300, 144, '8 yerden 2’sine ayraç: C(8, 2) = 28', MAVI, 14))
assert sum(1 for a in product(range(7), repeat=3) if sum(a) == 6) == comb(8, 2) == 28
G6 = svg(600, 154, g)
assert sum(1 for e in product(range(5), repeat=3) for a in product(range(3), repeat=3) if sum(e) == 4 and sum(a) == 2) == 15 * 6 == 90
assert sum(1 for x, y, z in product(range(11), repeat=3) if x + y + z == 10 and x >= 2 and y >= 1) == comb(9, 2) == 36
assert sum(1 for a in range(5) for b in range(5) if a + b == 4) == 5
B6 = kutu(6, 'Özdeş Nesne Dağıtımı', 'n özdeş nesne r farklı kutuya dağıtılırken yalnız kutulardaki adetler sayılır.',
    formul('Boş kutu olabilir: C(n+r−1, r−1)', 'Her kutuda en az 1: C(n−1, r−1) (n ≥ r)') + G6,
    ornek(1, '4 özdeş elma ve 2 özdeş armut 3 çocuğa kaç türlü dağıtılır? (Meyve almayan olabilir.)',
          ['Elma: C(6, 2) = 15, armut: C(4, 2) = 6', '15 · 6'], '90'),
    ornek(2, 'x, y, z doğal sayı, x ≥ 2, y ≥ 1 ve x + y + z = 10 ise kaç farklı (x, y, z) üçlüsü vardır?',
          ['a = x − 2, b = y − 1 ⇒ a + b + z = 7', 'C(9, 2)'], '36'),
    hata('4 özdeş top, 2 farklı kutu (boş olabilir)', rk('2<sup>4</sup> = 16'), 'C(5, 1) = 5'))


# ===== 7. Doğru ve üçgen =====
g = [cz(20, 160, 400, 160, TURUNCU, 2.4)]
alt = [(60, 160), (130, 160), (200, 160), (270, 160), (340, 160)]
ust = [(90, 40), (210, 18), (330, 66)]
g.append(f'<polygon points="{ust[1][0]},{ust[1][1]} 130,160 270,160" fill="{ACIK}" stroke="{MAVI}" stroke-width="2"/>')
g += [dr(x, y, 6, TURUNCU, TURUNCU) for x, y in alt] + [dr(x, y, 6) for x, y in ust]
g += [yz(420, 48, '8 nokta,', '#222', 13, 'start'), yz(420, 70, 'yalnız 5’i doğrusal', '#222', 13, 'start'),
      yz(420, 100, 'doğru: 28 − 10 + 1 = 19', LACIVERT, 13, 'start'),
      yz(420, 130, 'üçgen: 56 − 10 = 46', MAVI, 13, 'start'),
      yz(200, 188, 'aynı doğrudaki 3 nokta üçgen vermez', TURUNCU, 13)]
def alan2(p, q, r):
    return (q[0] - p[0]) * (r[1] - p[1]) - (r[0] - p[0]) * (q[1] - p[1])
def ucgen(P):
    return sum(1 for t in combinations(P, 3) if alan2(*t))
def dogrular(P):
    return len({frozenset(r for r in P if alan2(p, q, r) == 0) for p, q in combinations(P, 2)})
assert ucgen(alt + ust) == 46 and dogrular(alt + ust) == 19
G7 = f'<svg class="graf" viewBox="0 0 600 196" width="515" height="168.2">' + ''.join(g) + '</svg>'
genel = [(i, i * i) for i in range(8)]
assert ucgen(genel) == comb(8, 3) and sum(1 for t in combinations(genel, 3) if genel[0] in t) == 21
# üçgen (0,0),(12,0),(0,12): kenarlarda köşeler hariç 2, 3, 4 nokta
kenar = [(3, 0), (7, 0)] + [(0, 2), (0, 5), (0, 9)] + [(11, 1), (8, 4), (5, 7), (2, 10)]
assert ucgen(kenar) == 79 == comb(9, 3) - comb(3, 3) - comb(4, 3)
B7 = kutu(7, 'Doğru ve Üçgen Sayısı', 'Doğru için 2, üçgen için doğrusal olmayan 3 nokta seç.',
    formul('Yalnız k’si doğrusal, doğru: C(n,2) − C(k,2) + 1', 'üçgen: C(n,3) − C(k,3)') + G7,
    ornek(1, 'Hiçbir üçü doğrusal olmayan 8 noktanın biri A’dır. Köşesi A olan kaç üçgen çizilir?',
          ['A hazır, 7 noktadan 2 köşe seç.', 'C(7, 2)'], '21'),
    ornek(2, 'Bir üçgenin kenarlarında, köşeler dışında 2, 3 ve 4 nokta var. Bu 9 noktayla kaç üçgen çizilir?',
          ['C(9, 3) − C(3, 3) − C(4, 3)', '84 − 1 − 4'], '79'),
    hata('6 nokta, yalnız 3’ü doğrusal: doğru sayısı', '15 − 3 = 12', '15 − 3 + 1 = 13'))

# ===== 8. Köşegen ve kesişim =====
import math
g = []
P = [(130 + 82 * math.cos(math.radians(a)), 92 + 82 * math.sin(math.radians(a))) for a in range(-90, 270, 60)]
for i, j in combinations(range(6), 2):
    kn = (j - i) in (1, 5)
    g.append(cz(*[round(v, 1) for v in P[i] + P[j]], MAVI if kn else TURUNCU, 2.6 if kn else 1.4, not kn))
g += [dr(round(x, 1), round(y, 1), 5) for x, y in P]
g += [yz(250, 72, '15 ikili = 6 kenar + 9 köşegen', LACIVERT, 14, 'start'),
      cz(252, 98, 282, 98, MAVI, 2.6), yz(290, 103, 'kenar', MAVI, 13, 'start'),
      cz(252, 122, 282, 122, TURUNCU, 1.6, True), yz(290, 127, 'köşegen', TURUNCU, 13, 'start')]
assert comb(6, 2) - 6 == 9
G8 = f'<svg class="graf" viewBox="0 0 580 186" width="550" height="176.4">' + ''.join(g) + '</svg>'
# 7 doğru, 3'ü birbirine paralel, diğerleri genel konumda (y = m x + c)
L = [(0, 0), (0, 1), (0, 5), (1, 0), (2, 3), (3, 11), (5, 37)]
from fractions import Fraction
kes = {(Fraction(c2 - c1, m1 - m2), m1 * Fraction(c2 - c1, m1 - m2) + c1)
       for (m1, c1), (m2, c2) in combinations(L, 2) if m1 != m2}
assert len(kes) == 18 == comb(7, 2) - comb(3, 2)
assert sum(1 for a, b in combinations(range(14), 2) if a // 2 != b // 2) == 84 == comb(14, 2) - 7
B8 = kutu(8, 'Köşegen ve Kesişim', 'Her ikili bir doğru parçası, bir tokalaşma ya da en çok bir kesişim verir.',
    formul(rk(f"Köşegen: C(n, 2) − n = {kesir('n(n − 3)', '2')}&nbsp;(n ≥ 3)"), 'Birer maç / tokalaşma: C(n, 2)') + G8,
    ornek(1, 'Düzlemde 7 farklı doğrudan yalnız 3’ü birbirine paraleldir. Bunlar en çok kaç noktada kesişir?',
          ['Paralel ikililer kesişmez.', 'C(7, 2) − C(3, 2) = 21 − 3'], '18'),
    ornek(2, '7 evli çiftin katıldığı yemekte herkes, eşi dışındaki herkesle birer kez tokalaşıyor. Kaç tokalaşma olur?',
          ['Tüm ikililer − eş ikilileri', 'C(14, 2) − 7 = 91 − 7'], '84'),
    hata('Beşgenin köşegen sayısı', 'C(5, 2) = 10', '10 − 5 = 5'))


# ===== 9. Dikdörtgen ve yol =====
def izgara(x0, y0, sut, sat, b):
    g = [cz(x0 + i * b, y0, x0 + i * b, y0 + sat * b, '#8b93bd', 1.2) for i in range(sut + 1)]
    g += [cz(x0, y0 + j * b, x0 + sut * b, y0 + j * b, '#8b93bd', 1.2) for j in range(sat + 1)]
    return g
g = [dk(50, 50, 90, 60, ACIK, 'none', 0, 0)] + izgara(20, 20, 5, 4, 30)
g += [cz(x, 20, x, 140, MAVI, 3) for x in (50, 140)] + [cz(20, y, 170, y, TURUNCU, 3) for y in (50, 110)]
g += [yz(95, 166, '2 düşey × 2 yatay çizgi', LACIVERT, 13)]
# yol ızgarası: 5 sağ, 3 yukarı
b, x0, y0 = 46, 270, 16
g += izgara(x0, y0, 5, 3, b)
nk = lambda i, j: (x0 + i * b, y0 + (3 - j) * b)
for (i, j), ad, dx, dy in (((0, 0), 'A', -14, 6), ((5, 3), 'B', 14, 6)):
    x, y = nk(i, j)
    g += [dr(x, y, 5.5), yz(x + dx, y + dy, ad, LACIVERT, 14)]
g.append(yz(385, 178, 'en kısa yol: yalnız sağa ve yukarı', '#222', 13))
G9 = svg(540, 186, g)
dik = [(a, c) for a in combinations(range(6), 2) for c in combinations(range(4), 2)]
assert len(dik) == 90 and sum(1 for a, c in dik if a[1] - a[0] == c[1] - c[0]) == 26
assert sum(1 for yuk in combinations(range(8), 3) if all(b - a > 1 for a, b in zip(yuk, yuk[1:]))) == 20 == comb(6, 3)
assert comb(5, 2) == 10
B9 = kutu(9, 'Dikdörtgen ve Kareli Yol', 'Dikdörtgende kenar çizgilerini, yolda “yukarı” adımların sırasını seç.',
    formul('Dikdörtgen: C(yatay, 2) · C(düşey, 2)', 's sağ, y yukarı: C(s+y, y) yol') + G9,
    ornek(1, '5 sütun, 3 satırlık birim kareli dikdörtgende kare olmayan kaç dikdörtgen vardır?',
          ['Tümü: C(6, 2) · C(4, 2) = 90', 'Kareler: 15 + 8 + 3 = 26'], '64'),
    ornek(2, 'Şekildeki A’dan B’ye en kısa yolların kaçında art arda iki yukarı adım yoktur?',
          ['5 sağ adımın arası ve uçları: 6 yer', '3 yukarı adıma yer seç: C(6, 3)'], '20'),
    hata('3 sağ, 2 yukarı: yol sayısı', '3 · 2 = 6', 'C(5, 2) = 10'))

# ===== 10. Pascal ve binom =====
g = []
for n in range(6):
    y = 8 + n * 34
    g.append(yz(62, y + 19, f'n = {n}', GRI, 12, 'start'))
    for r in range(n + 1):
        x = 300 - n * 27 + r * 54
        vurgu = (n, r) in ((4, 1), (4, 2))
        top_ = (n, r) == (5, 2)
        g.append(dk(x - 22, y, 44, 27, PEMBE if vurgu else ('#c9d2fb' if top_ else ACIK),
                    TURUNCU if vurgu else MAVI, 2 if vurgu or top_ else 1.1))
        g.append(yz(x, y + 19, comb(n, r), LACIVERT, 14))
g += [yz(478, 120, 'C(4,1) + C(4,2)', TURUNCU, 13, 'start'), yz(478, 142, '= C(5,2)', MAVI, 13, 'start'),
      yz(478, 36, 'satır toplamı', '#222', 13, 'start'), yz(478, 56, '2ⁿ', '#222', 14, 'start')]
assert all(sum(comb(n, r) for r in range(n + 1)) == 2 ** n for n in range(10))
G10 = svg(610, 208, g)
# (x² + 1/x)^6 sabit terim
assert sum(1 for s in product((2, -1), repeat=6) if sum(s) == 0) == 15
# (a − b)^7, baştan 4. terim
kats = {}
for s in product((0, 1), repeat=7):
    kats[sum(s)] = kats.get(sum(s), 0) + (-1) ** sum(s)
assert kats[3] == -35
assert (2 * 1 - 1) ** 3 == 1
B10 = kutu(10, 'Pascal Üçgeni ve Binom', 'Pascal’da her sayı üstündeki ikisinin toplamıdır; satırlar binom katsayılarıdır.',
    formul(rk('(x+y)<sup>n</sup> açılımı: n+1 terim (n doğal sayı)'), rk('(r+1). terim: C(n, r) · x<sup>n−r</sup> · y<sup>r</sup> (0≤r≤n)')) + G10,
    ornek(1, f"{rk('(x² + ' + kesir(1, 'x') + ')<sup>6</sup>')} açılımında (x ≠ 0) sabit terim kaçtır?",
          [rk('x üssü: 2(6 − r) − r = 0 ⇒ r = 4'), 'C(6, 4)'], '15'),
    ornek(2, '(a − b)<sup>7</sup> açılımında a’nın azalan kuvvetlerine göre baştan 4. terim nedir?',
          [rk('r = 3: C(7, 3) · a<sup>4</sup> · (−b)<sup>3</sup>')], rk('−35a<sup>4</sup>b<sup>3</sup>')),
    hata('(2x − 1)³ katsayılar toplamı', rk('2<sup>3</sup> = 8'), rk('x = 1: 1<sup>3</sup> = 1')))

yaz(D, PID, 'Kombinasyon', 'Kombinasyon – Konu Özeti',
    ['Kombinasyon', 'C(n, r) özellikleri', 'Koşullu seçim', 'Gruplama ve dağıtım', 'Geometrik sayma',
     'Pascal üçgeni ve binom'],
    '', 'KOMBİNASYON', [[B1, B2], [B3, B4], [B5, B6], [B7, B8], [B9, B10]], sinav='TYT')
