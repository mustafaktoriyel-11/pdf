"""TYT Üslü İfadeler konu özeti (10 kutu, 5 sayfa). Kullanım: python3 uret.py  ->  konu-ozeti.html"""
import os, sys
from fractions import Fraction as Q
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.dont_write_bytecode = True
from ayt_ozet import *

PID = 'tyt-uslu-ifadeler-konu-ozeti'
k = kesir
MZ, TZ = '#c9d3fb', '#ffd9b0'


def s(x):
    """üs, tabanıyla tek span içinde."""
    return f'<span>{x}</span>'


def p(a, b):
    return f'{a}<sup>{b}</sup>'


def ff(*x):
    return formul(*[s(i) for i in x])


# ---------- SVG ----------
def svg(w, h, *g):
    return f'<svg class="graf" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{"".join(g)}</svg>'


def yazi(x, y, m, renk=LACIVERT, boy=14, hiza='middle'):
    return (f'<text x="{x:g}" y="{y:g}" text-anchor="{hiza}" font-family="DejaVu Sans" font-size="{boy}" '
            f'font-weight="700" fill="{renk}">{m}</text>')


def cz(a, b, c, d, renk='#222', kal=1.3, kesik=False):
    ek = ' stroke-dasharray="4 3"' if kesik else ''
    return f'<line x1="{a:g}" y1="{b:g}" x2="{c:g}" y2="{d:g}" stroke="{renk}" stroke-width="{kal}"{ek}/>'


def dik(x, y, w, h, dolgu='#fff', renk=LACIVERT, kal=1.3, rx=0):
    return (f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{rx}" fill="{dolgu}" '
            f'stroke="{renk}" stroke-width="{kal}"/>')


def ok(a, b, c, d, renk=GRI):
    """düz ok (yatay)."""
    yon = 1 if c > a else -1
    return cz(a, b, c - 6 * yon, d, renk, 1.6) + f'<path d="M{c:g} {d:g}l{-8*yon} -4.5v9z" fill="{renk}"/>'


def yay(x1, x2, y, h, renk=TURUNCU):
    return (f'<path d="M{x1:g} {y:g}Q{(x1+x2)/2:g} {y-h:g} {x2:g} {y:g}" fill="none" stroke="{renk}" stroke-width="1.6"/>'
            f'<circle cx="{x2:g}" cy="{y:g}" r="2.6" fill="{renk}"/>')


def im(n):
    return str(n).replace('-', '−')


SUP = str.maketrans('0123456789-n', '⁰¹²³⁴⁵⁶⁷⁸⁹⁻ⁿ')


def us(a, n):
    return f'{a}{str(n).translate(SUP)}'


# ================= 1. Üs ve işaret =================
g = []
y0, br = 54, 2.0           # sıfır çizgisi, birim başına px
for i, n in enumerate(range(1, 6)):
    v = (-2) ** n
    x = 70 + i * 96
    h = abs(v) * br
    g.append(dik(x, y0 - h if v > 0 else y0, 44, h, MZ if v > 0 else TZ, MAVI if v > 0 else TURUNCU))
    g.append(yazi(x + 22, y0 - h - 6 if v > 0 else y0 + h + 16, im(v), MAVI if v > 0 else TURUNCU, 14))
    g.append(yazi(x + 22, y0 + 17 if v > 0 else y0 - 7, f'(−2){str(n).translate(SUP)}', LACIVERT, 13))
g.append(cz(30, y0, 530, y0))
g.append(yazi(22, y0 + 5, '0', '#222', 12))
S1 = svg(550, 136, *g)

a1 = -4 ** 2 + (-4) ** 2 + (-7) ** 0
a2 = (-3) ** 3 - (-2) ** 4
assert a1 == 1 and a2 == -43 and -6 ** 2 == -36 != (-6) ** 2
B1 = kutu(1, 'Üs ve İşaret', 'Negatif taban parantez içindeyse çift üs +, tek üs − sonuç verir.',
    ff(f'{p("a","n")} = a · a · … · a (n ∈ ℤ⁺)', f'{p("a",0)} = 1 (a ≠ 0); {p(0,0)} tanımsız') + S1,
    ornek(1, f'−{p(4,2)} + {p("(−4)",2)} + {p("(−7)",0)} işleminin sonucu kaçtır?',
          ['−16 + 16 + 1'], '1'),
    ornek(2, f'{p("(−3)",3)} − {p("(−2)",4)} işleminin sonucu kaçtır?',
          ['−27 − (+16)'], '−43'),
    hata(f'−{p(6,2)} kaçtır?', '36', '−36'))

# ================= 2. Negatif üs =================
g = []
xs = [10 + i * 82 for i in range(7)]
for x, n in zip(xs, range(3, -4, -1)):
    v = Q(2) ** n
    g.append(dik(x, 24, 56, 56, MZ if n >= 0 else TZ, MAVI if n >= 0 else TURUNCU, 1.4, 6))
    g.append(yazi(x + 28, 17, us(2, n), LACIVERT, 15))
    if v.denominator == 1:
        g.append(yazi(x + 28, 58, str(v), LACIVERT, 17))
    else:
        g.append(yazi(x + 28, 46, '1', LACIVERT, 16) + cz(x + 16, 52, x + 40, 52, LACIVERT, 1.6)
                 + yazi(x + 28, 70, str(v.denominator), LACIVERT, 16))
for x in xs[:-1]:
    g.append(yay(x + 36, x + 102, 87, -22))
    g.append(yazi(x + 69, 115, '÷2', TURUNCU, 13))
S2 = svg(566, 120, *g)

[b1] = [x for x in range(-50, 51) if Q(3) ** -2 * x == 1 + Q(3) ** -1]
b2 = Q(2, 5) ** -2 * Q(4, 5)
assert b1 == 12 and b2 == 5 and Q(4) ** -2 == Q(1, 16)
B2 = kutu(2, 'Negatif Üs', 'Negatif üs tabanı ters çevirir; işareti değiştirmez.',
    ff(f'{p("a","−n")} = {k(1, p("a","n"))} (a ≠ 0)', f'{p("(" + k("a","b") + ")","−n")} = {p("(" + k("b","a") + ")","n")} (a, b ≠ 0)') + S2,
    ornek(1, f'{p(3,"−2")} · x = 1 + {p(3,"−1")} ise x kaçtır?',
          [f'{k("x",9)} = {k(4,3)}'], 'x = 12'),
    ornek(2, f'{p("(" + k(2,5) + ")","−2")} · {k(4,5)} işleminin sonucu kaçtır?',
          [f'{k(25,4)} · {k(4,5)}'], '5'),
    hata(f'{p(4,"−2")} kaçtır?', '−16', k(1, 16)))


# ================= 3. Aynı taban =================
def carpanlar(x, y, n, renk, dolgu, ciz=0):
    g = []
    for i in range(n):
        cx = x + i * 40
        g.append(dik(cx, y, 32, 32, dolgu, renk, 1.4, 6) + yazi(cx + 16, y + 22, '3', LACIVERT, 16))
        if i < ciz:
            g.append(cz(cx + 4, y + 28, cx + 28, y + 4, KIRMIZI, 2.4))
    return ''.join(g)


def alt_ayrac(x1, x2, y, m, renk):
    return (f'<path d="M{x1} {y}v7H{x2}v-7" fill="none" stroke="{renk}" stroke-width="1.5"/>'
            + yazi((x1 + x2) / 2, y + 24, m, renk, 14))


g = [yazi(8, 30, 'Çarp:', LACIVERT, 14, 'start'),
     carpanlar(80, 8, 4, MAVI, MZ), yazi(248, 30, '·', LACIVERT, 20), carpanlar(264, 8, 2, TURUNCU, TZ),
     alt_ayrac(80, 232, 45, '3⁴', MAVI), alt_ayrac(264, 336, 45, '3²', TURUNCU),
     yazi(368, 30, '= 3⁴⁺² = 3⁶', LACIVERT, 16, 'start'),
     yazi(8, 114, 'Böl:', LACIVERT, 14, 'start'),
     carpanlar(80, 86, 5, MAVI, MZ, 2), cz(78, 126, 272, 126, LACIVERT, 2),
     carpanlar(80, 134, 2, TURUNCU, TZ, 2),
     yazi(300, 131, '= 3⁵⁻² = 3³', LACIVERT, 16, 'start')]
S3 = svg(510, 170, *g)

[c1] = [a for a in range(-30, 31) if Q(5) ** a * Q(5) ** 3 / Q(5) ** -2 == Q(5) ** 9]
c2 = {Q(7) ** (x + 4) / Q(7) ** (x + 2) for x in range(-5, 6)}
assert c1 == 4 and c2 == {49}
B3 = kutu(3, 'Aynı Tabanda Çarpma, Bölme', 'Tabanlar aynıysa çarparken üsleri topla, bölerken çıkar.',
    S3 + ff(f'{p("a","m")} · {p("a","n")} = {p("a","m+n")}', f'{p("a","m")} : {p("a","n")} = {p("a","m−n")}',
            'a ≠ 0; m, n tam sayı'),
    ornek(1, f'{p(5,"a")} · {p(5,3)} : {p(5,"−2")} = {p(5,9)} ise a kaçtır?',
          [f'{p(5,"a+3−(−2)")} = {p(5,9)}', 'a + 5 = 9'], 'a = 4'),
    ornek(2, f'x tam sayı ise {k(p(7,"x+4"), p(7,"x+2"))} kaçtır?',
          [f'{p(7,"(x+4)−(x+2)")} = {p(7,2)}'], '49'),
    hata(f'{p(2,3)} · {p(2,4)}', p(2, 12), p(2, 7)))

# ================= 4. Üssün üssü, ortak üs =================
g = [yazi(130, 16, '(2³)² = 2⁶', LACIVERT, 15)]
for j in range(2):
    y = 30 + j * 52
    g.append(dik(56, y, 148, 44, '#fff', GRI, 1.3, 10))
    for i in range(3):
        g.append(dik(66 + i * 46, y + 6, 36, 32, MZ, MAVI, 1.4, 6) + yazi(84 + i * 46, y + 28, '2', LACIVERT, 16))
g.append(yazi(130, 146, '2 grup, her biri 2³', GRI, 13))
g.append(cz(284, 14, 284, 150, '#b9c4f2', 1.3))
g.append(yazi(424, 16, '2³ · 5³ = 10³', LACIVERT, 15))
for i in range(3):
    x = 352 + i * 56
    g.append(dik(x, 30, 40, 96, '#fff', GRI, 1.3, 10))
    g.append(dik(x + 4, 36, 32, 32, MZ, MAVI, 1.4, 6) + yazi(x + 20, 58, '2', LACIVERT, 16))
    g.append(dik(x + 4, 88, 32, 32, TZ, TURUNCU, 1.4, 6) + yazi(x + 20, 110, '5', LACIVERT, 16))
    g.append(yazi(x + 20, 83, '·', LACIVERT, 18))
g.append(yazi(424, 146, '3 tane (2 · 5)', GRI, 13))
S4 = svg(560, 154, *g)

d1 = Q(15 ** 6, 5 ** 6 * 3 ** 4)
d2 = Q(8 ** 4, 4 ** 5)
assert d1 == 9 and d2 == 4 and (5 ** 2) ** 3 == 5 ** 6 != 5 ** 5
B4 = kutu(4, 'Üssün Üssü, Ortak Üs', 'Üssün üssünde üsler çarpılır; üsler aynıysa tabanlar birleşir.',
    S4 + ff(f'{p("(" + p("a","m") + ")","n")} = {p("a","m·n")}', f'{p("a","n")} · {p("b","n")} = {p("(a·b)","n")}',
            f'{k(p("a","n"), p("b","n"))} = {p("(" + k("a","b") + ")","n")}')
    + '<div class="kural" style="font-size:12.5px">a, b ≠ 0; m, n tam sayı</div>',
    ornek(1, f'{k(p(15,6), p(5,6) + " · " + p(3,4))} işleminin sonucu kaçtır?',
          [f'{p(15,6)} = {p(5,6)} · {p(3,6)}', f'{p(3,"6−4")} = {p(3,2)}'], '9'),
    ornek(2, f'{p(8,4)} : {p(4,5)} işleminin sonucu kaçtır?',
          [f'{p(2,12)} : {p(2,10)} = {p(2,2)}'], '4'),
    hata(f'{p("(" + p(5,2) + ")",3)}', p(5, 5), p(5, 6)))

# ================= 5. Toplama, çıkarma =================
g = [yazi(8, 34, 'Aynı terim:', LACIVERT, 14, 'start')]
for i in range(3):
    x = 130 + i * 76
    g.append(dik(x, 10, 56, 38, MZ, MAVI, 1.4, 6) + yazi(x + 28, 35, '3⁴', LACIVERT, 16))
    if i < 2:
        g.append(yazi(x + 66, 35, '+', LACIVERT, 18))
g.append(yazi(356, 35, '= 3 · 3⁴ = 3⁵', LACIVERT, 16, 'start'))
g.append(yazi(8, 100, 'Parantez:', LACIVERT, 14, 'start'))
for i in range(5):
    x = 130 + i * 58 + (20 if i == 4 else 0)
    r, d = (TURUNCU, TZ) if i == 4 else (MAVI, MZ)
    g.append(dik(x, 76, 58, 38, d, r, 1.4) + yazi(x + 29, 101, '2ˣ', LACIVERT, 16))
g.append(yazi(372, 101, '+', LACIVERT, 18))
g.append(alt_ayrac(130, 362, 119, '2ˣ⁺² = 4 · 2ˣ', MAVI) + alt_ayrac(382, 440, 119, '2ˣ', TURUNCU))
g.append(yazi(455, 101, '= 5 · 2ˣ', LACIVERT, 16, 'start'))
S5 = svg(540, 150, *g)
assert all(2 ** (x + 2) + 2 ** x == 5 * 2 ** x for x in range(6))

e1 = Q(2 ** 11 - 2 ** 10 + 2 ** 9, 2 ** 9)
e2 = Q(7 ** 9 + 7 ** 8, 7 ** 8)
assert e1 == 3 and e2 == 8 and 3 ** 2 + 3 ** 2 == 18
B5 = kutu(5, 'Toplama ve Çıkarma', 'Aynı terimleri say; üsler farklıysa küçük üslüyü ortak paranteze al.',
    S5 + ff(f'k · {p("a","n")} ± m · {p("a","n")} = (k ± m) · {p("a","n")}',
            f'{p("a","x+1")} + {p("a","x")} = {p("a","x")} (a + 1)')
    + '<div class="kural" style="font-size:12.5px">a ≠ 0; n, x tam sayı</div>',
    ornek(1, f'x = {p(2,9)} ise {p(2,11)} − {p(2,10)} + {p(2,9)} ifadesinin x türünden eşiti nedir?',
          [f'4x − 2x + x'], '3x'),
    ornek(2, f'{k(p(7,9) + " + " + p(7,8), p(7,8))} işleminin sonucu kaçtır?',
          [f'{k(p(7,8) + " · (7 + 1)", p(7,8))}'], '8'),
    hata(f'{p(3,2)} + {p(3,2)}', p(3, 4), f'2 · {p(3,2)} = 18'))


# ================= 6. Sıralama =================
def sutunlar(x0, taban, bm, br, renk, dolgu, baslik):
    g = [yazi(x0 + 118, 16, baslik, renk, 14)]
    for i, n in enumerate(range(1, 5)):
        v = Q(taban) ** n
        h = float(v) * br * .7
        x = x0 + 14 + i * 56
        ad = str(v) if v.denominator == 1 else f'{v.numerator}/{v.denominator}'
        g.append(dik(x, 120 - h, 36, h, dolgu, renk))
        g.append(yazi(x + 18, 120 - h - 6, ad, renk, 13))
        g.append(yazi(x + 18, 138, us(bm, n), LACIVERT, 13))
    g.append(cz(x0, 120, x0 + 236, 120))
    return ''.join(g)


S6 = svg(540, 144, sutunlar(6, 2, '2', 6.5, MAVI, MZ, 'a &gt; 1: büyür'),
         sutunlar(298, Q(1, 2), '(½)', 200, TURUNCU, TZ, '0 &lt; a &lt; 1: küçülür'))

f1 = [n for n in range(-50, 51) if 9 ** 4 < Q(3) ** n < 27 ** 5]
assert len(f1) == 6
x_, y_, z_ = Q(1, 2) ** 3, Q(1, 2) ** 7, Q(1)
assert y_ < x_ < z_ and Q(3, 10) ** 5 < Q(3, 10) ** 2
B6 = kutu(6, 'Üslü Sayıları Sıralama', 'Tabanları eşitle: taban 1’den büyükse büyük üs, büyük sayıdır.',
    S6 + ff(f'a &gt; 1 ve m &gt; n ise {p("a","m")} &gt; {p("a","n")}',
            f'0 &lt; a &lt; 1 ve m &gt; n ise {p("a","m")} &lt; {p("a","n")}',
            f'a &gt; b &gt; 0 ve n &gt; 0 ise {p("a","n")} &gt; {p("b","n")}'),
    ornek(1, f'{p(9,4)} &lt; {p(3,"n")} &lt; {p(27,5)} koşulunu sağlayan kaç n tam sayısı vardır?',
          [f'{p(3,8)} &lt; {p(3,"n")} &lt; {p(3,15)}', 'n = 9, 10, …, 14'], '6'),
    ornek(2, f'x = {p("(0,5)",3)}, y = {p("(0,5)",7)}, z = {p("(0,5)",0)} sayılarını sırala.',
          ['Taban 1’den küçük: üs büyüdükçe küçülür.'], 'y &lt; x &lt; z'),
    hata(f'{p("(0,3)",5)} ile {p("(0,3)",2)}', f'{p("(0,3)",5)} büyük', f'{p("(0,3)",2)} büyük'))

# ================= 7. Üslü denklem =================
g = [f'<path d="M280 62l-30 74h60z" fill="{MZ}" stroke="{LACIVERT}" stroke-width="1.5"/>',
     cz(110, 62, 450, 62, LACIVERT, 4), cz(200, 137, 360, 137, LACIVERT, 3)]
for cx, m in ((110, 'aᵐ'), (450, 'aⁿ')):
    g.append(cz(cx, 62, cx - 62, 112, GRI, 1.3) + cz(cx, 62, cx + 62, 112, GRI, 1.3))
    g.append(dik(cx - 24, 88, 48, 24, TZ, TURUNCU, 1.5, 5) + yazi(cx, 106, m, LACIVERT, 17))
    g.append(f'<path d="M{cx-62} 112q62 26 124 0z" fill="{MZ}" stroke="{MAVI}" stroke-width="1.5"/>')
g.append(yazi(280, 38, 'taban aynı, iki taraf eşit → m = n', MAVI, 14))
S7 = svg(560, 144, *g)

g1 = [x for x in range(-60, 61) if Q(5) ** (x * x - 9) == 1]
g2 = [(x, y) for x in range(-20, 21) for y in range(-20, 21)
      if Q(2) ** (x + y) == 32 and Q(3) ** (x - y) == 27]
assert g1[0] * g1[1] == -9 and len(g1) == 2 and g2 == [(4, 1)]
assert [x for x in range(-20, 21) if Q(4) ** x == 2 ** 14] == [7]
B7 = kutu(7, 'Üslü Denklemler', 'İki tarafı aynı tabana getir, sonra üsleri eşitle.',
    S7 + ff(f'{p("a","m")} = {p("a","n")} ⇔ m = n', f'{p("a","x")} = 1 ⇔ x = 0')
    + '<div class="kural" style="font-size:12.5px">İki eşdeğerlikte de a &gt; 0 ve a ≠ 1</div>',
    ornek(1, f'{p(5,"x²−9")} = 1 eşitliğini sağlayan x gerçek sayılarının çarpımı kaçtır?',
          [f'x² − 9 = 0 ⇒ x = 3 veya x = −3'], '−9'),
    ornek(2, f'x ve y tam sayı, {p(2,"x+y")} = 32 ve {p(3,"x−y")} = 27 ise x · y kaçtır?',
          ['x + y = 5, x − y = 3', 'x = 4, y = 1'], '4'),
    hata(f'{p(4,"x")} = {p(2,14)}', 'x = 14', '2x = 14, x = 7'))


# ================= 8. Bilimsel gösterim =================
def kaydir(x0, y, hane, bas_, son, baslik, sonuc):
    """hane: rakamlar; virgül bas_ konumundan son konumuna sıçrar."""
    g = [yazi(x0, y - 36, baslik, LACIVERT, 15, 'start')]
    ara = 30
    for i, h in enumerate(hane):
        g.append(dik(x0 + i * ara, y, 26, 32, MZ if h != '0' else '#fff', MAVI, 1.3, 4)
                 + yazi(x0 + i * ara + 13, y + 22, h, LACIVERT, 16))
    yon = 1 if son > bas_ else -1
    for j in range(bas_, son, yon):
        g.append(yay(x0 + j * ara - 2, x0 + (j + yon) * ara - 2, y + 38, -22))
    g.append(yazi(x0 + bas_ * ara - 2, y + 66, 'eski', GRI, 12) + yazi(x0 + son * ara - 2, y + 66, 'yeni', TURUNCU, 12))
    g.append(yazi(x0, y + 90, sonuc, TURUNCU, 15, 'start'))
    return ''.join(g)


S8 = svg(540, 152, kaydir(10, 52, '52000', 5, 1, '52 000', '= 5,2 · 10⁴'),
         kaydir(310, 52, '000047', 1, 5, '0,000 47', '= 4,7 · 10⁻⁴'))
assert Q(52, 10) * 10 ** 4 == 52000 and Q(47, 10) * Q(10) ** -4 == Q('0.00047')

h1 = Q(4 * 10 ** 7) * Q(3, 10 ** 3)
h2 = Q('0.00036') / (9 * Q(10) ** -7)
assert h1 == Q('1.2') * 10 ** 5 and h2 == 4 * 10 ** 2 and 37 * 10 ** 5 == Q('3.7') * 10 ** 6
B8 = kutu(8, 'Bilimsel Gösterim', 'Virgül sola giderse üs artar, sağa giderse üs azalır.',
    ff(f'a · {p(10,"n")} (1 ≤ |a| &lt; 10, n tam sayı)') + S8
    + '<div class="kural" style="font-size:12.5px">' + f'kilo {p(10,3)} • mega {p(10,6)} • giga {p(10,9)} • mili {p(10,"−3")} • mikro {p(10,"−6")} • nano {p(10,"−9")}</div>',
    ornek(1, f'(4 · {p(10,7)}) · (3 · {p(10,"−3")}) sayısını bilimsel gösterimle yaz.',
          [f'12 · {p(10,4)}'], f'1,2 · {p(10,5)}'),
    ornek(2, f'{k("0,000 36", "9 · " + p(10,"−7"))} sayısını bilimsel gösterimle yaz.',
          [f'{k("36 · " + p(10,"−5"), "9 · " + p(10,"−7"))} = 400'], f'4 · {p(10,2)}'),
    hata('3 700 000’i bilimsel yaz', f'37 · {p(10,5)}', f'3,7 · {p(10,6)}'))

# ================= 9. Basamak sayısı =================
g = [yazi(8, 30, '2⁸ · 5⁶', LACIVERT, 17, 'start'), ok(92, 25, 132, 25)]
g.append(yazi(146, 30, '= 2² · (2 · 5)⁶ = 4 · 10⁶', LACIVERT, 17, 'start'))
for i, h in enumerate('4000000'):
    x = 100 + i * 50
    g.append(dik(x, 56, 44, 44, TZ if i == 0 else MZ, TURUNCU if i == 0 else MAVI, 1.5, 6)
             + yazi(x + 22, 85, h, LACIVERT, 19))
g.append(alt_ayrac(100, 144, 107, 'k = 4', TURUNCU) + alt_ayrac(150, 444, 107, '6 sıfır', MAVI))
S9 = svg(540, 136, *g)
assert str(2 ** 8 * 5 ** 6) == '4000000'

n_ = [n for n in range(0, 60) if len(str(2 ** n * 5 ** 8)) == 10]
assert max(n_) == 14
m_ = str(3 * 2 ** 9 * 5 ** 7)
assert len(m_) - len(m_.rstrip('0')) == 7 and sum(map(int, m_)) == 3
assert len(str(10 ** 7)) == 8
B9 = kutu(9, 'Basamak Sayısı', '2 ile 5’leri eşleştirip 10’ları ayır.',
    S9 + ff(f'k · {p(10,"n")}: basamak = k’nin basamağı + n',
            'rakam toplamı = k’ninki')
    + '<div class="kural" style="font-size:12.5px">k pozitif tam sayı, n doğal sayı</div>',
    ornek(1, f'{p(2,"n")} · {p(5,8)} sayısı 10 basamaklıysa n doğal sayısı en çok kaçtır?',
          [f'{p(2,"n−8")} · {p(10,8)}: {p(2,"n−8")} iki basamaklı', f'En büyüğü {p(2,6)} = 64'], 'n = 14'),
    ornek(2, f'3 · {p(2,9)} · {p(5,7)} sayısının sonunda kaç sıfır vardır?',
          [f'3 · {p(2,2)} · {p(10,7)} = 12 · {p(10,7)}'], '7'),
    hata(f'{p(10,7)} kaç basamaklı?', '7', '8'))

# ================= 10. Büyüme ve azalma =================
g = []


def zincir(y, ad, degerler, carpan, renk, dolgu):
    g = [yazi(8, y + 25, ad, renk, 14, 'start')]
    for i, v in enumerate(degerler):
        x = 96 + i * 122
        g.append(dik(x, y, 68, 38, dolgu, renk, 1.5, 8) + yazi(x + 34, y + 25, v, LACIVERT, 15))
        if i < 3:
            g.append(ok(x + 72, y + 19, x + 118, y + 19) + yazi(x + 95, y + 11, carpan, renk, 13))
    return ''.join(g)


g.append(zincir(4, 'Artma', ['N', 'N·k', 'N·k²', 'N·k³'], '· k', MAVI, MZ))
g.append(zincir(56, 'Azalma', ['N', 'N/k', 'N/k²', 'N/k³'], ': k', TURUNCU, TZ))
for i, z in enumerate(('0', 'T', '2T', '3T')):
    g.append(yazi(130 + i * 122, 118, z, GRI, 13))
g.append(yazi(8, 118, 'Süre', GRI, 13, 'start'))
S10 = svg(540, 126, *g)

assert all(sum(2 ** i for i in range(n)) == 2 ** n - 1 for n in range(1, 20))
j1 = [n for n in range(0, 20) if Q(5000, 5 ** n) == 8]
j2 = [t for t in range(0, 20) if 64 * 2 ** t == 4 * 4 ** t]
assert j1 == [4] and j2 == [4] and 12 // 3 == 4
B10 = kutu(10, 'Büyüme ve Azalma', 'Üs, miktarın kaç kez katlandığını ya da bölündüğünü gösterir.',
    S10 + '<style>.b10 .formul{font-size:14px;padding:4px 8px}</style><div class="b10">'
    + ff(f'Artma: N · {p("k","t/T")}', f'Azalma: N · {p("(" + k(1,"k") + ")","t/T")}',
            f'1 + 2 + 4 + … + {p(2,"n−1")} = {p(2,"n")} − 1') + '</div>'
    + '<div class="kural" style="font-size:12.5px">k &gt; 1, t/T doğal sayı, n ≥ 1 tam sayı; T: bir adımın süresi</div>',
    ornek(1, f'Her filtre, sudaki kirin miktarını {k(1,5)}’ine indiriyor. 5000 mg kir kaç filtre sonra 8 mg olur?',
          [f'{k(5000, p(5,"n"))} = 8 ⇒ {p(5,"n")} = 625'], '4 filtre'),
    ornek(2, '64 tane A hücresi her saat 2 katına, 4 tane B hücresi ise her saat 4 katına çıkıyor. Kaç saat sonra sayıları eşit olur?',
          [f'64 · {p(2,"t")} = 4 · {p(4,"t")}', f'{p(2,"t")} = 16'], '4 saat'),
    hata('3 saatte bir 2 katı; 12 saatte', f'{p(2,12)} katı', f'{p(2,4)} katı'))

yaz(D, PID, 'Üslü İfadeler', 'Üslü İfadeler – Konu Özeti',
    ['Üs ve işaret', 'Negatif üs', 'Üs kuralları', 'Toplama ve çıkarma', 'Sıralama', 'Üslü denklemler',
     'Bilimsel gösterim', 'Büyüme modelleri'],
    '', 'ÜSLÜ İFADELER', [[B1, B2], [B3, B4], [B5, B6], [B7, B8], [B9, B10]], sinav='TYT')
