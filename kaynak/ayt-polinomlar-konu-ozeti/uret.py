"""AYT Polinomlar konu özeti (mavi tema, 8 kutu, 4 sayfa). Kullanım: python3 uret.py  ->  konu-ozeti.html"""
import os, sys
from fractions import Fraction
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.dont_write_bytecode = True
from ayt_ozet import *

PID = 'ayt-polinomlar-konu-ozeti'


# ---------- küçük polinom araçları (katsayılar büyük dereceden küçüğe) ----------
def carp(*ps):
    r = [1]
    for p in ps:
        n = [0] * (len(r) + len(p) - 1)
        for i, a in enumerate(r):
            for j, b in enumerate(p):
                n[i + j] += a * b
        r = n
    return r


def topla(p, q, s=1):
    n = max(len(p), len(q))
    r = [a + s * b for a, b in zip([0] * (n - len(p)) + p, [0] * (n - len(q)) + q)]
    while len(r) > 1 and r[0] == 0:
        r.pop(0)
    return r


def deger(p, x):
    r = 0
    for c in p:
        r = r * x + c
    return r


def bol(p, b):
    p = [Fraction(c) for c in p]
    q = []
    for i in range(len(p) - len(b) + 1):
        k = p[i] / b[0]
        q.append(k)
        for j, c in enumerate(b):
            p[i + j] -= k * c
    return q, p[len(q):]


def yz(x, y, m, renk=LACIVERT, boy=13, hiza='middle', serif=False):
    aile = 'DejaVu Serif' if serif else 'DejaVu Sans'
    return (f'<text x="{x}" y="{y}" text-anchor="{hiza}" font-family="{aile}" font-size="{boy}" '
            f'font-weight="700" fill="{renk}">{m}</text>')


def ciz(d, renk, k=1.5, kesik=False):
    ek = ' stroke-dasharray="4 3"' if kesik else ''
    return f'<path d="{d}" fill="none" stroke="{renk}" stroke-width="{k}"{ek}/>'


def kare(x, y, w, h, dolgu, kenar):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{dolgu}" stroke="{kenar}"/>'


def svg(w, h, ic):
    return f'<svg class="graf" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{ic}</svg>'


def tablo(basliklar, *satirlar, pad=14, boy=14, h=32):
    st = f' style="padding:1px {pad}px;height:{h}px;font-size:{boy}px"'
    th = ''.join(f'<th{st.replace(f";height:{h}px", ";height:26px")}>{b}</th>' for b in basliklar)
    tr = ''.join('<tr>' + ''.join(f'<td{st}>{c}</td>' for c in s) + '</tr>' for s in satirlar)
    return f'<table class="tb"><tr>{th}</tr>{tr}</table>'


def ikili(a, b):
    return f'<div style="display:flex;align-items:center;justify-content:space-evenly;align-self:stretch;gap:8px">{a}{b}</div>'


def olcek(s, w):
    """SVG'yi en-boy oranını koruyarak w genişliğe getirir."""
    import re
    vw, vh = map(float, re.search(r'viewBox="\S+ \S+ (\S+) (\S+?)"', s).groups())
    return re.sub(r' width="[^"]+" height="[^"]+"', f' width="{w}" height="{w * vh / vw:.1f}"', s, count=1)


def not_(m):
    return f'<div style="font-size:13px;font-weight:700;color:{LACIVERT};text-align:center">{m}</div>'


# ================= 1. Polinom ve derece =================
ic = ''
for x, m in ((130, '5x³'), (226, '− 2x²'), (326, '+ 7x'), (420, '− 4')):
    ic += yz(x, 56, m, LACIVERT, 27, serif=True)
ic += (yz(142, 15, 'derece: 3', MAVI, 13) + ciz('M143 21V31', MAVI)
       + ciz('M120 66V82', KIRMIZI) + yz(120, 97, 'başkatsayı: 5', KIRMIZI)
       + ciz('M236 66V82', TURUNCU) + yz(236, 97, 'terim', TURUNCU)
       + ciz('M420 66V82', YESIL) + yz(420, 97, 'sabit terim: −4', YESIL))
S1 = svg(418, 103, ic.replace('x="420"', 'x="358"').replace('M420 ', 'M358 ').replace('x="130"', 'x="68"').replace('x="226"', 'x="164"').replace('x="326"', 'x="264"').replace('x="142"', 'x="80"').replace('M143 ', 'M81 ').replace('x="120"', 'x="58"').replace('M120 ', 'M58 ').replace('x="236"', 'x="174"').replace('M236 ', 'M174 '))
T1 = tablo(['der P = m, der Q = n', 'derece'],
           ['P(x) · Q(x)', '<b>m + n</b>'], ['P(x) ± Q(x), &nbsp;m &gt; n', '<b>m</b>'],
           ['P(x<sup>k</sup>)', '<b>k · m</b>'], ['[P(x)]<sup>k</sup>', '<b>k · m</b>'], pad=9, boy=13, h=24)
# Örnek 1: (k − 2)x⁵ + 3x² − x 2. dereceden
assert [k for k in range(-20, 21) if len(topla([k - 2, 0, 0, 3, -1, 0], [0])) - 1 == 2] == [2]
# Örnek 2: der P = 5, der Q = 2 → der[P(x) − Q(x³)]
P_, Q_ = [1, 0, 0, 0, 0, 1], [1, 1, 1]
Qx3 = [1, 0, 0, 1, 0, 0, 1]
assert deger(Qx3, 2) == deger(Q_, 8) and len(topla(P_, Qx3, -1)) - 1 == 6
B1 = kutu(1, 'Polinom ve Derece', 'x’in bütün üsleri doğal sayı, katsayılar gerçel sayı ise ifade polinomdur.',
    ikili('<div style="display:flex;flex-direction:column;align-items:center;gap:4px">' + formul('P(x) = aₙxⁿ + … + a₁x + a₀ &nbsp;(aₙ ≠ 0)') + olcek(S1, 390) + '</div>', T1)
    + not_(f'{YOK} Polinom değil: x<sup>−1</sup>, {kok("x")}, x<sup>1/2</sup> &nbsp;•&nbsp; Sabit polinom (≠ 0): derece 0 &nbsp;•&nbsp; Sıfır polinomu: derecesiz')
    .replace('font-size:13px', 'font-size:12px'),
    ornek(1, 'P(x) = (k − 2)x⁵ + 3x² − x polinomu 2. dereceden ise k kaçtır?',
          ['x⁵’li terim yok olmalı: k − 2 = 0'], 'k = 2'),
    ornek(2, 'der P = 5 ve der Q = 2 ise der[P(x) − Q(x³)] kaçtır?',
          ['der Q(x³) = 3 · 2 = 6', 'Büyük derece kalır: 6 &gt; 5'], '6'),
    hata('der P = der Q = 4, der(P + Q)', '4 + 4 = 8', 'en çok 4'))

# ================= 2. Katsayılar toplamı =================
ic = ''
for i, (m, c) in enumerate((('a₃x³', TURUNCU), ('a₂x²', MAVI), ('a₁x', TURUNCU), ('a₀', MAVI))):
    x = 130 + 92 * i
    ic += kare(x, 34, 74, 36, '#fdf1e4' if c == TURUNCU else '#eaeefd', c) + yz(x + 37, 58, m, c, 17, serif=True)
    if i < 3:
        ic += yz(x + 83, 58, '+', LACIVERT, 17)
ic += (ciz('M167 34V22H351V34', TURUNCU) + yz(259, 15, 'tek dereceli', TURUNCU)
       + ciz('M259 70V82H443V70', MAVI) + yz(351, 98, 'çift dereceli (a₀ dahil)', MAVI))
S2 = svg(376, 104, ic)
S2 = S2.replace('viewBox="0 0 376 104"', 'viewBox="122 0 366 104"').replace('width="376"', 'width="366"')
T2 = tablo(['istenen', 'hesap'],
           ['Katsayılar toplamı', '<b>P(1)</b>'],
           ['Sabit terim', '<b>P(0)</b>'],
           ['Çift dereceli kats. toplamı', f'<b>{kesir("P(1) + P(−1)", "2")}</b>'],
           ['Tek dereceli kats. toplamı', f'<b>{kesir("P(1) − P(−1)", "2")}</b>'], pad=9, boy=13, h=27)
# Örnek 1
k = [k for k in range(-50, 50) if deger(carp([1, 2, -1], [1, 2, -1], [1, 2, -1], [1, k]), 1) == 24]
assert k == [2] and deger(carp([1, 2, -1], [1, 2, -1], [1, 2, -1], [1, 2]), 0) == -2
# Örnek 2: çift = 5, tek = −2
ornP = [0, -2 - 0, 5, 0]; assert deger([-2, 5], -1) == 7 and 5 - (-2) == 7
B2 = kutu(2, 'Katsayılar Toplamı', 'x yerine 1, 0 ya da −1 yaz; polinomu açman gerekmez.',
    ikili('<div style="display:flex;flex-direction:column;align-items:center;gap:4px">' + olcek(S2, 340)
          + not_('P(ax + b) verilirse parantezin içini<br>istenen sayıya (1, 0, −1) eşitle.') + '</div>', T2),
    ornek(1, 'P(x) = (x² + 2x − 1)³ · (x + k) polinomunun katsayılar toplamı 24’tür. Sabit terim kaçtır?',
          ['P(1) = 8(1 + k) = 24, k = 2', 'P(0) = (−1)³ · 2'], '−2'),
    ornek(2, 'Çift dereceli terimlerin katsayıları toplamı 5, tek derecelilerinki −2 ise P(−1) kaçtır?',
          ['P(−1) = çift − tek', 'P(−1) = 5 − (−2)'], '7'),
    hata('P(x − 2) verilmiş, P’nin katsayılar toplamı', 'x = 1 yaz', 'x − 2 = 1, x = 3 yaz'))

# ================= 3. Eşitlik =================
ic = ''
ust_, alt_ = ('ax³', 'bx²', 'cx', 'd'), ('ex³', 'fx²', 'gx', 'h')
for i in range(4):
    x = 120 + 100 * i
    ic += (yz(x, 24, ust_[i], LACIVERT, 21, serif=True) + yz(x, 108, alt_[i], TURUNCU, 21, serif=True)
           + ciz(f'M{x} 36V84', YESIL, 1.6, True) + yz(x + 8, 65, f'{"abcd"[i]} = {"efgh"[i]}', YESIL, 13, 'start'))
    if i < 3:
        ic += yz(x + 50, 24, '+', LACIVERT, 18) + yz(x + 50, 108, '+', TURUNCU, 18)
ic += yz(44, 24, 'P(x) =', LACIVERT, 17, serif=True) + yz(44, 108, 'Q(x) =', TURUNCU, 17, serif=True)
S3 = olcek(svg(500, 118, ic), 440)
T3 = tablo(['her x için', 'sonuç'],
           ['P(x) = Q(x)', 'aynı dereceli katsayılar eşit'],
           ['P(x) sabit polinom', 'x’li terimlerin katsayıları 0'],
           ['P(x) sıfır polinomu', 'bütün katsayılar 0'], pad=20, boy=13, h=26)
# Örnek 1
s = [(a, b) for a in range(-30, 31) for b in range(-30, 31) if carp([1, a], [1, -3]) == [1, b, -12]]
assert s == [(4, 1)]
# Örnek 2
s = [(a, b) for a in range(-99, 100) for b in range(-30, 31) if carp([1, b], [1, b]) == [1, -10, a]]
assert s == [(25, -5)]
assert carp([1, 6], [1, 0]) == [1, 6, 0]
B3 = kutu(3, 'Polinom Eşitliği', 'İki polinom her x için eşitse aynı dereceli terimlerin katsayıları eşittir.',
    S3 + T3 + not_('Eşitlik her x için doğruysa x yerine işine yarayan değeri de yazabilirsin.'),
    ornek(1, 'Her x için (x + a)(x − 3) = x² + bx − 12 ise b kaçtır?',
          ['Sabit terim: −3a = −12, a = 4', 'x’li terim: b = a − 3'], 'b = 1'),
    ornek(2, 'Her x için x² − 10x + a = (x + b)² ise a kaçtır?',
          ['x’li terim: 2b = −10, b = −5', 'Sabit terim: a = b²'], 'a = 25'),
    hata('Her x için x(x − a) = x² + 6x', 'a = 6', '−a = 6, a = −6'))

# ================= 4. Çarpma =================
ic = ''
for j, m in enumerate(('x²', '+x', '+4')):
    ic += yz(95 + 80 * j, 17, m, TURUNCU, 15, serif=True)
for i, (m, sat) in enumerate((('2x', ('2x³', '2x²', '8x')), ('−3', ('−3x²', '−3x', '−12')))):
    ic += yz(30, 49 + 40 * i, m, TURUNCU, 15, serif=True)
    for j, h_ in enumerate(sat):
        ic += kare(58 + 80 * j, 26 + 40 * i, 74, 36, '#eaeefd', '#b7c3f5') + yz(95 + 80 * j, 49 + 40 * i, h_, LACIVERT, 14, serif=True)
S4 = svg(300, 108, ic)
assert carp([2, -3], [1, 1, 4]) == [2, -1, 5, -12]
T4 = tablo(['özdeşlik', 'açılımı'],
           ['(a ± b)²', 'a² ± 2ab + b²'],
           ['(a − b)(a + b)', 'a² − b²'],
           ['(a ± b)³', 'a³ ± 3a²b + 3ab² ± b³'], pad=9, boy=13, h=28)
assert topla(carp([1, 2], [1, 2], [1, 2]), carp([1, -2], [1, -2], [1, -2]), -1) == [12, 0, 16]
assert carp([3, 5], [-3, 5]) == [-9, 0, 25]
assert carp([1, -7], [1, -7]) == [1, -14, 49]
B4 = kutu(4, 'Polinomlarda Çarpma', 'Her terimi her terimle çarp, sonra aynı dereceli terimleri topla.',
    ikili(olcek(S4, 270), T4) + formul('(2x − 3)(x² + x + 4) = 2x³ − x² + 5x − 12'),
    ornek(1, '(x + 2)³ − (x − 2)³ işleminin sonucu nedir?',
          ['x³ + 6x² + 12x + 8 − (x³ − 6x² + 12x − 8)'], '12x² + 16'),
    ornek(2, 'P(x) = 3x + 5 ise P(x) · P(−x) nedir?',
          ['P(−x) = 5 − 3x', '(5 + 3x)(5 − 3x)'], '25 − 9x²'),
    hata('(x − 7)²', 'x² − 49', 'x² − 14x + 49'))

# ================= 5. Bölme ve Horner =================
ic = ''
xs = (170, 250, 330, 430)
for x, a in zip(xs, ('3', '−5', '−4', '7')):
    ic += yz(x, 22, a, LACIVERT, 18, serif=True)
for x, a in zip(xs[1:], ('6', '2', '−4')):
    ic += yz(x, 62, a, MAVI, 18, serif=True)
for x, a, c in zip(xs, ('3', '1', '−2', '3'), (LACIVERT, LACIVERT, LACIVERT, KIRMIZI)):
    ic += yz(x, 100, a, c, 18, serif=True)
ic += (ciz('M135 5V74H465', '#222') + yz(112, 62, '2', TURUNCU, 19, serif=True) + yz(112, 40, 'a', TURUNCU, 13, serif=True)
       + ciz('M380 80V108', GRI, 1.2, True) + yz(250, 126, 'bölüm: 3x² + x − 2', MAVI) + yz(430, 126, 'kalan: 3', KIRMIZI)
       + ciz('M170 32V78', YESIL, 1.6) + '<path d="M170 82l-4-8h8z" fill="#12894f"/>' + yz(161, 60, 'indir', YESIL, 12, 'end')
       + yz(485, 36, '① indir', LACIVERT, 12, 'start') + yz(485, 58, '② a ile çarp', LACIVERT, 12, 'start')
       + yz(485, 80, '③ topla', LACIVERT, 12, 'start'))
ic = ic.replace(yz(161, 60, 'indir', YESIL, 12, 'end'), '')
S5 = svg(580, 132, ic)
assert bol([3, -5, -4, 7], [1, -2]) == ([3, 1, -2], [3])
assert bol([1, 0, -5, 1, 2], [1, 2]) == ([1, -2, -1, 3], [-4])
assert bol([6, 1, 2, 4], [3, -1]) == ([2, 1, 1], [5])
B5 = kutu(5, 'Bölme ve Horner', 'Kalanın derecesi bölenin derecesinden küçüktür; x − a ile bölmeyi Horner’le yap.',
    formul('P(x) = B(x) · Q(x) + K(x), &nbsp;der K &lt; der B') + S5
    + not_('K = 0 ise tam bölünür: B(x), P(x)’in çarpanıdır. (B ≠ 0)<br>'
           f'ax − b (a ≠ 0) ile bölmede: x − {kesir("b", "a")} ile böl, <u>bölümü</u> a’ya böl; kalan aynı.'),
    ornek(1, 'x⁴ − 5x² + x + 2 polinomunun x + 2 ile bölümünden bölümü ve kalanı bul.',
          ['a = −2; katsayılar 1, 0, −5, 1, 2', 'alt satır: 1, −2, −1, 3 | −4'], 'x³ − 2x² − x + 3, kalan −4'),
    ornek(2, '6x³ + x² + 2x + 4 polinomunu 3x − 1 ile böl.',
          [f'a = {kesir(1, 3)}; alt satır: 6, 3, 3 | 5', 'Bölüm 6x² + 3x + 3, 3’e böl.'], '2x² + x + 1, kalan 5'),
    hata('x³ − 4x + 1’in Horner katsayıları', '1, −4, 1', '1, 0, −4, 1'))

# ================= 6. Kalan teoremi =================
T6 = tablo(['bölen', 'ne yaparsın?', 'kalan'],
           ['x − a', 'x = a yaz', '<b>P(a)</b>'],
           ['x + a', 'x = −a yaz', '<b>P(−a)</b>'],
           ['ax + b &nbsp;(a ≠ 0)', f'x = −{kesir("b", "a")} yaz', f'<b>P(−{kesir("b", "a")})</b>'],
           ['(x − a)(x − b), a ≠ b', 'x = a ve x = b yaz', '<b>mx + n</b>'],
           ['x² + c', 'x² yerine −c yaz', '<b>mx + n</b>'], pad=22, h=36)
# Örnek 1: P(5) = 4, Q(x) = x·P(2x+1), x − 2
for P in ([1, -1], [2, 0, -3]):
    P = topla(P, [deger(P, 5) - 4], -1)
    assert 2 * deger(P, 2 * 2 + 1) == 8
# Örnek 2
for B in ([1], [3, -2], [1, 0, 7]):
    P = topla(carp([1, 0, -4], B), [5, -3])
    assert bol(P, [1, 2])[1] == [-13]
B6 = kutu(6, 'Kalan Teoremi', 'Böleni sıfır yapan değeri yaz: bölme yapmadan kalanı bulursun.',
    T6 + formul('P(a) = 0 &nbsp;⇔&nbsp; x − a, P(x)’in çarpanıdır'),
    ornek(1, 'P(x)’in x − 5 ile bölümünden kalan 4’tür. x · P(2x + 1)’in x − 2 ile bölümünden kalan kaçtır?',
          ['x = 2 yaz: 2 · P(5)', '2 · 4'], '8'),
    ornek(2, 'P(x)’in x² − 4 ile bölümünden kalan 5x − 3’tür. x + 2 ile bölümünden kalan kaçtır?',
          ['P(x) = (x² − 4) · Q(x) + 5x − 3', 'P(−2) = 0 + 5 · (−2) − 3'], '−13'),
    hata('x + 4 ile bölümden kalan', 'P(4)', 'P(−4)'))


# ================= 7. Grafik ve kökler =================
def grafik(f, x0, x1, y0, y1, bx, by, a, b):
    g = Graf(x0, x1, y0, y1, bx, by)
    g.egri(f, a, b)
    return g


f1 = lambda x: (x + 2) * (x - 1.5) ** 2 / 3
g = grafik(f1, -3.3, 3.8, -2.6, 4.6, 36, 20, -2.4, 3.1)
g.isaret_x(-2, ''); g.isaret_x(1.5, ''); g.nokta(-2, 0); g.nokta(1.5, 0)
g.yazi(-2, 0, 'x₁', LACIVERT, 14, dx=-13, dy=-9); g.yazi(1.5, 0, 'x₂', LACIVERT, 14, dy=19)
Ga = g.svg()
f2 = lambda x: (x + 3) * (x + 1) ** 2 * (x - 2) / 4
g = grafik(f2, -3.9, 3.2, -4.4, 2.8, 36, 20, -3.3, 2.2)
for x, dx, dy in ((-3, -13, 19), (-1, 0, -10), (2, 12, 19)):
    g.isaret_x(x, ''); g.nokta(x, 0)
    g.yazi(x, 0, str(x).replace('-', '−'), '#222', 13, dx=dx, dy=dy)
Gb = g.svg()
assert f2(-3) == f2(-1) == f2(2) == 0 and f2(-3.1) * f2(-2.9) < 0 and f2(1.9) * f2(2.1) < 0 and f2(-1.1) * f2(-.9) > 0
p3 = [1, -6, 9, 0]
assert p3 == carp([1, 0], [1, -3], [1, -3])
B7 = kutu(7, 'Grafik ve Kökler', 'Tek katlı kökte grafik x eksenini keser, çift katlı kökte eksene teğet olur.',
    formul('P(x) = k(x − x₁)(x − x₂)²')
    + yanyana((Ga, 'x₁: keser • x₂: teğet'), (Gb, 'Grafik I: y = P(x)'))
    + not_('Her kök bir çarpan verir. k, grafiğin bilinen bir noktasından (çoğunlukla P(0)) bulunur.'),
    ornek(1, 'Grafik I’deki P(x) polinomunun derecesi en az kaçtır?',
          ['Keser: −3 ve 2 (birer çarpan)', 'Teğet: −1 (en az iki çarpan)'], '1 + 2 + 1 = 4'),
    ornek(2, 'P(x) = x³ − 6x² + 9x grafiği x eksenine hangi noktada teğettir?',
          ['P(x) = x(x − 3)²', 'Çift katlı kök: 3'], '(3, 0)'),
    hata('x = 4’te eksene teğet', '(x − 4) çarpanı', '(x − 4)² çarpanı'))

# ================= 8. Kökler ve katsayılar =================
T8 = tablo(['', 'ax² + bx + c = 0', 'ax³ + bx² + cx + d = 0'],
           ['x₁ + x₂ (+ x₃)', f'<b>−{kesir("b", "a")}</b>', f'<b>−{kesir("b", "a")}</b>'],
           ['ikişerli çarpımlar toplamı', '—', f'<b>{kesir("c", "a")}</b>'],
           ['köklerin çarpımı', f'<b>{kesir("c", "a")}</b>', f'<b>−{kesir("d", "a")}</b>'], pad=22, h=32)
ara = formul(f'x₁² + x₂² + x₃² = (x₁ + x₂ + x₃)² − 2(x₁x₂ + x₁x₃ + x₂x₃)').replace('class="formul"', 'class="formul" style="font-size:14px"')
ters = formul(f'<span>{kesir(1, "x₁")} + {kesir(1, "x₂")} + {kesir(1, "x₃")} = {kesir("x₁x₂ + x₁x₃ + x₂x₃", "x₁x₂x₃")} = −{kesir("c", "d")} &nbsp;(d ≠ 0)</span>').replace('class="formul"', 'class="formul" style="font-size:15px"')
assert carp([1, 1], [1, -2], [1, -4]) == [1, -5, 2, 8] and 2 + 4 == 6
ks = [k for k in range(-60, 61) if any(carp([1, -n], [1, -n - 1], [1, -n - 2]) == [1, -6, k, -6] for n in range(-20, 20))]
assert ks == [11]
assert carp([1, 2], [1, 5]) == [1, 7, 10]
B8 = kutu(8, 'Kökler ve Katsayılar', 'Kökleri bulmadan toplamlarını ve çarpımlarını katsayılardan oku (a ≠ 0).',
    T8 + ara + ters,
    ornek(1, 'x³ − 5x² + 2x + 8 = 0 denkleminin iki kökünün toplamı 6’dır. Üçüncü kök kaçtır?',
          ['x₁ + x₂ + x₃ = 5', '6 + x₃ = 5'], '−1'),
    ornek(2, 'x³ − 6x² + kx − 6 = 0 denkleminin kökleri ardışık tam sayılardır. k kaçtır?',
          ['(n − 1) + n + (n + 1) = 6, n = 2', 'Kökler 1, 2, 3: k = 2 + 3 + 6'], 'k = 11'),
    hata('x² + 7x + 10 = 0, x₁ + x₂', '7', '−7'))

adlar = ['Polinom ve derece', 'Katsayılar toplamı', 'Polinom eşitliği', 'Çarpma', 'Bölme ve Horner',
         'Kalan teoremi', 'Grafik ve kökler', 'Kökler ve katsayılar']
yaz(D, PID, 'Polinomlar', 'Polinomlar – Konu Özeti', adlar, '', 'POLİNOMLAR',
    [[B1, B2], [B3, B4], [B5, B6], [B7, B8]])
