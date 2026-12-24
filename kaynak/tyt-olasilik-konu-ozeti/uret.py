"""TYT Olasılık konu özeti (mavi tema, 10 kutu, 5 sayfa). Kullanım: python3 uret.py  ->  konu-ozeti.html"""
import os, sys, math
from fractions import Fraction as F
from itertools import product, permutations, combinations
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.dont_write_bytecode = True
from ayt_ozet import *

PID = 'tyt-olasilik-konu-ozeti'
import ayt_ozet
ayt_ozet.CSS += '''.formul{font-size:16px;line-height:22px;padding:3px 13px}
.ust-k{padding:2px 10px;gap:2px}.h{padding:2px 12px 4px}.h p{margin:0 0 3px}.formul{padding:2px 13px}.hata{min-height:34px;padding:1px 12px}'''
W = 640
ACIK, TA = '#dfe5ff', '#ffe2c2'


def rk(x):
    return f'<span>{x}</span>'


def T(x, y, m, renk=LACIVERT, boy=15, hiza='middle'):
    return (f'<text x="{x}" y="{y}" text-anchor="{hiza}" font-family="DejaVu Sans" font-size="{boy}" '
            f'font-weight="700" fill="{renk}">{m}</text>')


def L(a, b, c, d, renk=MAVI, k=2):
    return f'<line x1="{a}" y1="{b}" x2="{c}" y2="{d}" stroke="{renk}" stroke-width="{k}"/>'


def R(x, y, w, h, dolgu='#fff', renk=MAVI, k=1.6, r=0):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{dolgu}" stroke="{renk}" stroke-width="{k}"/>'


def C(x, y, r, dolgu='#fff', renk=MAVI, k=2):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{dolgu}" stroke="{renk}" stroke-width="{k}"/>'


def S(h, *g, w=W, goster=None):
    return f'<svg class="graf" viewBox="0 0 {w} {h}" width="{w}" height="{goster or h}">' + ''.join(g) + '</svg>'


def olas(uzay, kosul):
    u = list(uzay)
    return F(sum(1 for s in u if kosul(s)), len(u))


Z = range(1, 7)
IKIZAR = list(product(Z, Z))

# ===== 1. Örnek uzay =====
g = [R(20, 4, 440, 80, '#fff', LACIVERT, 1.8, 12), T(42, 30, 'E', LACIVERT, 19),
     f'<ellipse cx="371" cy="44" rx="78" ry="34" fill="{ACIK}" stroke="{MAVI}" stroke-width="2"/>', T(371, 24, 'A', MAVI, 15)]
for i, n in enumerate(Z):
    x = 82 + 54 * i if n < 5 else 344 + 54 * (n - 5)
    g += [C(x, 47, 17, '#fff', LACIVERT), T(x, 53, n, LACIVERT, 16)]
g += [T(480, 30, 'zar atışı', '#222', 13, 'start'), T(480, 49, 's(E) = 6', LACIVERT, 14, 'start'), T(480, 68, 'A = {5, 6}', MAVI, 14, 'start')]
assert olas(Z, lambda n: n > 4) == F(2, 6)
harf = 'MATEMATİK'
assert olas(harf, lambda h: h in 'AEİ') == F(4, 9)
assert olas(range(10, 100), lambda n: str(n)[0] == str(n)[1]) == F(1, 10)
assert olas(product('YT', repeat=2), lambda s: set(s) == {'Y', 'T'}) == F(1, 2)
B1 = kutu(1, 'Örnek Uzay ve Olay', 'Tüm sonuçların kümesi örnek uzay E, istenen sonuçların kümesi olay A’dır.',
    S(88, *g, goster=82) + formul(rk(f"P(A) = {kesir('s(A)', 's(E)')}"), rk('0 ≤ P(A) ≤ 1'), rk('Koşul: eş olasılık')),
    ornek(1, 'MATEMATİK sözcüğünün harfleri ayrı kartlara yazılıyor. Rastgele çekilen kartta sesli harf olma olasılığı kaçtır?',
          ['Sesliler: A, E, A, İ → 4 kart', 'Tüm kartlar: 9'], kesir(4, 9)),
    ornek(2, 'Rastgele seçilen iki basamaklı bir doğal sayının rakamlarının aynı olma olasılığı?',
          ['11, 22, …, 99 → 9 sayı', 's(E) = 99 − 10 + 1 = 90'], kesir(1, 10)),
    hata('2 para: bir yazı, bir tura', kesir(1, 3), kesir(2, 4) + ' (YT, TY)'))

# ===== 2. Tümleyen =====
g = [R(150, 2, 340, 70, TA, LACIVERT, 1.8, 10), C(280, 37, 30, ACIK), T(280, 44, 'A', MAVI, 19),
     T(420, 44, 'A′', TURUNCU, 19), T(170, 23, 'E', LACIVERT, 17),
     L(90, 97, 550, 97, '#222', 1.6)]
for x, ust, alt in ((90, '0', 'imkânsız'), (320, '1/2', ''), (550, '1', 'kesin')):
    g += [L(x, 91, x, 103, '#222', 1.8), T(x, 87, ust, LACIVERT, 14)]
    if alt:
        g.append(T(x, 119, alt, MAVI, 13))
assert olas(permutations(range(3)), lambda p: any(p[i] == i for i in range(3))) == F(2, 3)
assert F(1, 4) + 3 * F(1, 4) == 1
B2 = kutu(2, 'Tümleyen Olay', 'A′, “A gerçekleşmez” olayıdır; A ile A′ birlikte E’yi doldurur.',
    S(123, *g, goster=112) + formul(rk('P(A′) = 1 − P(A)'), 'P(E) = 1', 'P(∅) = 0'),
    ornek(1, 'Olmama olasılığı, olma olasılığının 3 katıysa olma olasılığı?',
          ['P(A) + 3 · P(A) = 1', '4 · P(A) = 1'], kesir(1, 4)),
    ornek(2, '3 mektup, 3 adresli zarfa birer tane rastgele konuyor. En az biri doğru zarfta olma olasılığı?',
          ['Hiç doğru yok: 6’da 2 diziliş', '1 − ' + kesir(2, 6)], kesir(2, 3)),
    hata('“En az bir” olayının tümleyeni', '“En çok bir”', '“Hiç”'))

# ===== 3. İki aşamalı =====
g = [T(350, 14, '2. zar →', MAVI, 13), T(140, 110, '1. zar ↓', TURUNCU, 13)]
x0, y0, w, h = 224, 40, 42, 22
for j in Z:
    g.append(T(x0 + (j - 1) * w + w / 2, 34, j, MAVI, 14))
    g.append(T(x0 - 14, y0 + (j - 1) * h + 16, j, TURUNCU, 14))
for a, b in IKIZAR:
    x, y = x0 + (b - 1) * w, y0 + (a - 1) * h
    g += [R(x, y, w, h, ACIK if a == b else '#fff', '#9fb0ee', 1), T(x + w / 2, y + 16, f'{a},{b}', LACIVERT if a == b else '#4a5280', 12)]
g += [R(496, 90, 18, 14, ACIK, '#9fb0ee', 1), T(522, 102, 'aynı: 6 durum', LACIVERT, 12, 'start')]
assert olas(IKIZAR, lambda s: s[0] > s[1]) == F(5, 12)
assert olas(product('YT', Z), lambda s: s[0] == 'Y' and s[1] > 4) == F(1, 6)
assert olas(IKIZAR, lambda s: sum(s) == 3) == F(2, 36)
B3 = kutu(3, 'İki Aşamalı Deneyler', 'İki aşamalı deneyde s(E), aşamaların sonuç sayıları çarpılarak bulunur.',
    S(174, *g) + formul(rk('İki zar: 6 · 6 = 36'), rk('n madeni para: 2<sup>n</sup>')),
    ornek(1, 'Hilesiz iki zar atılıyor. Birinci zarın ikinciden büyük gelme olasılığı kaçtır?',
          ['(36 − 6) : 2 = 15 durum', kesir(15, 36)], kesir(5, 12)),
    ornek(2, 'Hilesiz bir para ve zar atılıyor. Paranın yazı, zarın 4’ten büyük gelme olasılığı kaçtır?',
          ['s(E) = 2 · 6 = 12', '(Y, 5), (Y, 6) → 2 durum'], kesir(1, 6)),
    hata('İki zarda toplam 3', kesir(1, 36), kesir(2, 36) + ' : (1,2), (2,1)'))

# ===== 4. Birleşim =====
g = [R(100, 4, 440, 170, '#fff', LACIVERT, 1.8, 12), T(124, 30, 'E', LACIVERT, 19),
     f'<circle cx="268" cy="90" r="74" fill="{ACIK}" stroke="{MAVI}" stroke-width="2.4"/>',
     f'<circle cx="372" cy="90" r="74" fill="{TA}" fill-opacity=".6" stroke="{TURUNCU}" stroke-width="2.4"/>',
     T(230, 96, 'A', MAVI, 22), T(410, 96, 'B', TURUNCU, 22), T(320, 96, 'A∩B', LACIVERT, 15)]
assert F(14 + 11 - 5, 25) == F(4, 5)
assert F(1, 4) + F(1, 3) == F(7, 12)
assert F(5, 10) + F(4, 10) - F(2, 10) == F(7, 10)
B4 = kutu(4, '“Veya” Olasılığı', '“A veya B” için olasılıkları topla, iki kez sayılan ortak kısmı bir kez çıkar.',
    S(178, *g) + formul(rk('P(A ∪ B) = P(A) + P(B) − P(A ∩ B)'))
    + formul(rk('Ayrık olaylar (A ∩ B = ∅): P(A ∪ B) = P(A) + P(B)')),
    ornek(1, '25 kişiden 14’ü gitar, 11’i keman, 5’i ikisini de çalıyor. Seçilen kişinin en az birini çalma olasılığı kaçtır?',
          ['14 + 11 − 5 = 20 kişi', kesir(20, 25)], kesir(4, 5)),
    ornek(2, f"A ve B ayrık olaylardır. P(A) = {kesir(1, 4)} ve P(A ∪ B) = {kesir(7, 12)} ise P(B) kaçtır?",
          [f"P(B) = {kesir(7, 12)} − {kesir(1, 4)}"], kesir(1, 3)),
    hata('P(A)=0,5; P(B)=0,4; P(A∩B)=0,2 ise P(A∪B)', '0,9', '0,7'))

# ===== 5. Bağımsız =====
x0, y0, w, h = 250, 26, 250, 129
g = [R(x0, y0, w, h, '#fff', LACIVERT, 1.8), R(x0, y0, w * 3 / 5, h, ACIK), R(x0, y0, w, h / 3, TA, TURUNCU),
     R(x0, y0, w * 3 / 5, h / 3, '#c9a9dd', LACIVERT), T(x0 + w * .3, y0 + 31, 'A ∩ B', LACIVERT, 16),
     L(x0, 14, x0 + w * .6, 14), L(x0, 9, x0, 19), L(x0 + w * .6, 9, x0 + w * .6, 19),
     T(x0 + w * .6 + 8, 19, 'P(A) = 3/5', MAVI, 14, 'start'),
     L(x0 - 12, y0, x0 - 12, y0 + h / 3, TURUNCU), L(x0 - 17, y0, x0 - 7, y0, TURUNCU), L(x0 - 17, y0 + h / 3, x0 - 7, y0 + h / 3, TURUNCU),
     T(x0 - 22, y0 + 31, 'P(B) = 1/3', TURUNCU, 14, 'end'),
     T(x0 + w * .3, y0 + 93, 'yalnız A', MAVI, 13),
     T(x0, y0 + h + 20, 'mor alan: 3/5 · 1/3 = 1/5', LACIVERT, 14, 'start')]
assert F(1, 4) * F(2, 5) == F(1, 10)
assert olas(product('SSMMM', 'SSSSMM'), lambda s: s[0] == s[1]) == F(7, 15)
assert olas(product('YT', repeat=4), lambda s: s[:3] == ('T',) * 3 and s[3] == 'T') / olas(product('YT', repeat=4), lambda s: s[:3] == ('T',) * 3) == F(1, 2)
B5 = kutu(5, 'Bağımsız Olaylar', 'Biri ötekinin olasılığını değiştirmiyorsa olaylar bağımsızdır: “ve” için çarp.',
    S(181, *g) + formul(rk('A, B bağımsız ⇔ P(A ∩ B) = P(A) · P(B)')),
    ornek(1, f"A ve B bağımsız olaylardır. P(A) = {kesir(1, 4)}, P(A ∩ B) = {kesir(1, 10)} ise P(B) kaçtır?",
          [f"{kesir(1, 4)} · P(B) = {kesir(1, 10)}"], kesir(2, 5)),
    ornek(2, 'I. torbada 2 sarı 3 mor, II. torbada 4 sarı 2 mor top var. Her torbadan birer top çekiliyor. Aynı renk olma olasılığı?',
          [f"SS: {kesir(2, 5)} · {kesir(4, 6)}, MM: {kesir(3, 5)} · {kesir(2, 6)}", f"{kesir(8, 30)} + {kesir(6, 30)}"], kesir(7, 15)),
    hata('Hilesiz para 3 kez tura geldi; 4. atışta tura', kesir(1, 16), kesir(1, 2)))

# ===== 6. Ağaç =====
g = [C(96, 104, 5, MAVI)]
for a, b, c, d in ((96, 104, 232, 54), (96, 104, 232, 154), (264, 54, 420, 26), (264, 54, 420, 82), (264, 154, 420, 126), (264, 154, 420, 182)):
    g.append(L(a, b, c, d))
for x, y, m in ((248, 54, 'S'), (248, 154, 'M'), (436, 26, 'S'), (436, 82, 'M'), (436, 126, 'S'), (436, 182, 'M')):
    g += [C(x, y, 15, TA if m == 'S' else ACIK), T(x, y + 6, m, LACIVERT, 16)]
for x, y, m in ((150, 62, '4/6'), (150, 156, '2/6'), (326, 30, '3/5'), (326, 90, '2/5'), (326, 130, '4/5'), (326, 190, '1/5')):
    g.append(T(x, y, m, TURUNCU, 14))
for y, m in ((31, 'SS: 4/6 · 3/5'), (87, 'SM: 4/6 · 2/5'), (131, 'MS: 2/6 · 4/5'), (187, 'MM: 2/6 · 1/5')):
    g.append(T(470, y, m, LACIVERT, 14, 'start'))
g += [T(10, 24, 'Torbada', '#222', 13, 'start'), T(10, 43, '4 sarı (S)', '#222', 13, 'start'), T(10, 62, '2 mor (M)', '#222', 13, 'start')]
assert F(4, 6) * F(3, 5) + F(4, 6) * F(2, 5) + F(2, 6) * F(4, 5) + F(2, 6) * F(1, 5) == 1
assert olas(permutations(range(7)), lambda p: p[2] == 0) == F(1, 7)
assert olas(permutations('MMMMYYYYY', 2), lambda s: s[1] == 'M') == F(4, 9)
B6 = kutu(6, 'Geri Atmadan Çekme', 'Dal boyunca olasılıkları çarp, istenen farklı yolları topla.',
    S(200, *g, goster=180) + formul(rk('Geri atılmazsa sonraki dalda toplam sayı 1 azalır.')),
    ornek(1, '7 anahtardan yalnız biri kapıyı açıyor. Rastgele denenen yanlış anahtar ayrılıyor. Kapının 3. denemede açılma olasılığı kaçtır?',
          [f"{kesir(6, 7)} · {kesir(5, 6)} · {kesir(1, 5)}"], kesir(1, 7)),
    ornek(2, '4 mor, 5 yeşil toptan geri atmadan 2 top çekiliyor. İkinci topun mor olma olasılığı kaçtır?',
          [f"{kesir(4, 9)} · {kesir(3, 8)} + {kesir(5, 9)} · {kesir(4, 8)}", f"{kesir(12, 72)} + {kesir(20, 72)}"], kesir(4, 9)),
    hata('İlk top S iken ikincinin S olması (üstteki torba)', kesir(4, 6), kesir(3, 5)))

# ===== 7. Sayma =====
g = [T(150, 16, 'Seçim: C(4, 2) = 6', MAVI, 15)]
P4 = {'K': (80, 52), 'L': (220, 52), 'M': (220, 148), 'N': (80, 148)}
for p, q in combinations('KLMN', 2):
    g.append(L(*P4[p], *P4[q], TURUNCU if 'K' in (p, q) else MAVI, 3 if 'K' in (p, q) else 1.6))
for ad, (x, y) in P4.items():
    g += [C(x, y, 17), T(x, y + 6, ad, LACIVERT, 16)]
g += [T(150, 184, 'turuncu: K’nin olduğu 3 ikili', TURUNCU, 13), L(318, 10, 318, 186, '#b9c4f2', 1.4),
      T(480, 16, 'Sıralama: 3! = 6', MAVI, 15)]
for i, s in enumerate(permutations('KLM')):
    x, y = 368 + 120 * (i % 2), 40 + 40 * (i // 2)
    k = s[0] == 'K'
    g += [R(x, y, 104, 30, TA if k else '#fff', TURUNCU if k else MAVI, 1.6, 6), T(x + 52, y + 21, ' '.join(s), LACIVERT, 15)]
g.append(T(480, 184, 'turuncu: K başta olan 2 dizi', TURUNCU, 13))
assert olas(permutations(['An', 'Ba', 1, 2, 3]), lambda p: {p[0], p[-1]} == {'An', 'Ba'}) == F(1, 10)
assert olas(combinations(['m'] * 5 + ['t'] * 3, 2), lambda s: s[0] == s[1]) == F(13, 28)
assert olas(combinations('ABC', 2), lambda s: 'A' in s) == F(2, 3)
B7 = kutu(7, 'Sayma ile Olasılık', 'Sıra önemsizse seçim, önemliyse sıralama say: pay ve paydada aynısını.',
    S(194, *g, goster=182) + formul(rk(f"C(n, r) = {kesir('n!', 'r! · (n − r)!')} (0 ≤ r ≤ n)"), rk('n farklı nesne: n! diziliş')),
    ornek(1, 'Anne, baba ve 3 çocuk yan yana rastgele diziliyor. Anne ile babanın iki uçta olma olasılığı kaçtır?',
          ['Uygun: 2! · 3! = 12', 'Tüm: 5! = 120'], kesir(1, 10)),
    ornek(2, '5 roman, 3 şiir kitabından rastgele 2 kitap seçiliyor. İkisinin aynı türden olma olasılığı kaçtır?',
          ['C(5, 2) + C(3, 2) = 10 + 3 = 13', 'C(8, 2) = 28'], kesir(13, 28)),
    hata('A, B, C’den 2 kişi seçilirken A’nın seçilmesi', kesir(2, 6), kesir(2, 3)))

# ===== 8. Koşullu =====
g = [R(100, 4, 440, 168, '#fff', GRI, 1.4, 12), T(124, 30, 'E', GRI, 19),
     f'<circle cx="262" cy="88" r="70" fill="none" stroke="{GRI}" stroke-width="2"/>',
     f'<circle cx="368" cy="88" r="74" fill="{ACIK}" stroke="{MAVI}" stroke-width="3"/>',
     f'<path d="M312.28 39.3A70 70 0 0 1 312.28 136.7A74 74 0 0 1 312.28 39.3Z" fill="{TA}" stroke="{TURUNCU}" stroke-width="2"/>',
     T(224, 94, 'A', GRI, 22), T(404, 94, 'B', MAVI, 22), T(313, 94, 'A∩B', LACIVERT, 14),
     T(547, 84, 'yeni örnek', MAVI, 12, 'start'), T(547, 100, 'uzay: B', MAVI, 12, 'start')]
# A∩B merceğinin kesişim noktaları hesapla doğrulanır
xk = (106 ** 2 + 70 ** 2 - 74 ** 2) / (2 * 106)
assert abs(262 + xk - 312.28) < .01 and abs(88 - (70 ** 2 - xk ** 2) ** .5 - 39.3) < .01
assert olas([n for n in Z if n > 2], lambda n: n % 2) == F(1, 2)
bes = [s for s in IKIZAR if 5 in s]
assert len(bes) == 11 and olas(bes, lambda s: sum(s) > 8) == F(5, 11)
B8 = kutu(8, 'Koşullu Olasılık', '“B olduğu bilindiğine göre” denirse artık yalnız B’nin sonuçlarına bak.',
    S(176, *g, goster=158) + formul(rk(f"P(A | B) = {kesir('s(A ∩ B)', 's(B)')} (B ≠ ∅)")),
    ornek(1, 'Atılan hilesiz bir zarın 2’den büyük geldiği biliniyor. Tek sayı olma olasılığı kaçtır?',
          ['B = {3, 4, 5, 6}', 'A ∩ B = {3, 5}'], kesir(1, 2)),
    ornek(2, 'Hilesiz iki zardan en az birinin 5 geldiği biliniyor. Toplamın 8’den büyük olma olasılığı kaçtır?',
          ['En az bir 5: 11 durum', '(4,5), (5,4), (5,5), (5,6), (6,5)'], kesir(5, 11)),
    hata('s(E)=30, s(B)=12, s(A∩B)=3: P(A|B)', kesir(3, 30), kesir(3, 12)))

# ===== 9. Uzunluk =====
X = lambda t: 50 + t * 45
g = [L(X(0), 62, X(12), 62, '#222', 1.6), L(X(2), 62, X(5), 62, TURUNCU, 9)]
for t in range(13):
    g += [L(X(t), 55, X(t), 69, '#222', 1.4), T(X(t), 92, t, '#222', 13)]
g += [L(X(2), 40, X(5), 40, TURUNCU), L(X(2), 34, X(2), 46, TURUNCU), L(X(5), 34, X(5), 46, TURUNCU),
      T(X(3.5), 24, 'istenen: 3 birim', TURUNCU, 15),
      L(X(0), 112, X(12), 112), L(X(0), 105, X(0), 119), L(X(12), 105, X(12), 119), T(X(6), 138, 'tümü: 12 birim  →  P = 3/12', MAVI, 15)]
assert F(sum(1 for i in range(10000) if min((i + .5) / 1000, 10 - (i + .5) / 1000) >= 3), 10000) == F(2, 5)
assert F(sum(1 for i in range(12000) if (i + .5) / 1000 > 2 * (12 - (i + .5) / 1000)), 12000) == F(1, 3)
B9 = kutu(9, 'Geometrik Olasılık: Uzunluk', 'Sonuçlar bir doğru parçası ya da süre üzerindeyse uzunlukları oranla.',
    S(146, *g) + formul(rk(f"P = {kesir('istenen uzunluk', 'toplam uzunluk')}")),
    ornek(1, '10 metrelik ip rastgele bir noktasından kesiliyor. İki parçanın da en az 3 m olma olasılığı kaçtır?',
          ['Kesim yeri 3. ile 7. metre arası', kesir(4, 10)], kesir(2, 5)),
    ornek(2, '|AB| = 12 cm olan [AB] üzerinde rastgele bir P noktası seçiliyor. |PA| > 2|PB| olma olasılığı kaçtır?',
          ['|PA| > 2(12 − |PA|) → |PA| > 8', kesir(4, 12)], kesir(1, 3)),
    hata('[0, 5]’ten seçilen gerçek x için x ≤ 2', kesir(3, 6) + ' (tam sayı saymak)', kesir(2, 5)))

# ===== 10. Alan =====
g = []
for i, j in product(range(6), range(4)):
    g.append(R(100 + 38 * i, 8 + 38 * j, 38, 38, ACIK if (j == 3 and i < 5) or (i == 0 and j > 0) else '#fff', MAVI, 1.4))
assert len({(i, j) for i, j in product(range(6), range(4)) if (j == 3 and i < 5) or (i == 0 and j > 0)}) == 7
g.append(T(214, 186, 'boyalı 7 kare / 24 kare', LACIVERT, 14))
cx, cy, r = 470, 84, 76
sx, sy = round(cx + r * math.sin(math.radians(120)), 2), round(cy - r * math.cos(math.radians(120)), 2)
g += [C(cx, cy, r), f'<path d="M{cx} {cy}L{cx} {cy-r}A{r} {r} 0 0 1 {sx} {sy}Z" fill="{TA}" stroke="{TURUNCU}" stroke-width="2"/>',
      T(cx + 34, cy - 14, '120°', TURUNCU, 14), T(cx, 186, 'boyalı 120° / 360°', LACIVERT, 14)]
assert abs(math.pi * 3 ** 2 / 6 ** 2 - math.pi / 4) < 1e-12
n = 500
assert F(sum(1 for i in range(n) for j in range(n)
             if min((i + .5) * 5 / n, (j + .5) * 5 / n, 5 - (i + .5) * 5 / n, 5 - (j + .5) * 5 / n) >= 1), n * n) == F(9, 25)
B10 = kutu(10, 'Geometrik Olasılık: Alan', 'Rastgele nokta bir bölgeye düşüyorsa alanları (daire diliminde açıları) oranla.',
    S(194, *g) + formul(rk(f"P = {kesir('istenen alan', 'toplam alan')}")),
    ornek(1, 'Kenarı 6 cm olan karenin içine, kenarlarına teğet daire çiziliyor. Karede rastgele seçilen noktanın dairede olma olasılığı kaçtır?',
          ['r = 3 → daire alanı 9π', kesir('9π', 36)], kesir('π', 4)),
    ornek(2, 'Kenarı 5 birim olan karede rastgele bir nokta seçiliyor. Her kenara uzaklığının en az 1 birim olma olasılığı?',
          ['Uygun bölge: kenarı 3 olan kare', kesir('3 · 3', '5 · 5')], kesir(9, 25)),
    hata('r = 4 dairede rastgele noktanın, içteki r = 2 dairede olması', kesir(2, 4), kesir('4π', '16π') + ' = ' + kesir(1, 4)))

yaz(D, PID, 'Olasılık', 'Olasılık – Konu Özeti',
    ['Örnek uzay', 'Tümleyen', '“Veya” ve “ve”', 'Ağaç şeması',
     'Sayma', 'Koşullu olasılık', 'Geometrik olasılık'],
    '', 'OLASILIK', [[B1, B2], [B3, B4], [B5, B6], [B7, B8], [B9, B10]], sinav='TYT')
