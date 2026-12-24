"""AYT Aritmetik Dizi konu özeti (mavi tema, 8 kutu, 4 sayfa). Kullanım: python3 uret.py  ->  konu-ozeti.html"""
import os, sys
from fractions import Fraction as Fr
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.dont_write_bytecode = True
from ayt_ozet import *

PID = 'ayt-aritmetik-dizi-konu-ozeti'
N = range(1, 2001)


def f(*x):
    """formul() flex olduğu için her formül tek <span> içinde."""
    return formul(*(f'<span>{i}</span>' for i in x))


def sp(*x):
    return tuple(f'<span>{i}</span>' for i in x)


def us(x):
    """alt simgeli pay, kesir çizgisine değmesin."""
    return f'<span style="display:inline-block;padding-bottom:4px">{x}</span>'


def s(i):
    return f'<sub>{i}</sub>'


def A(i):
    return 'a' + s(i)


def svg(w, h, ic):
    return f'<svg class="graf" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{ic}</svg>'


def yz(x, y, m, renk=LACIVERT, boy=13, hiza='middle'):
    return (f'<text x="{x}" y="{y}" text-anchor="{hiza}" font-family="DejaVu Sans" font-size="{boy}" '
            f'font-weight="700" fill="{renk}">{m}</text>')


def cz(a, b, c, d, renk='#222', k=1.3, kesik=False):
    ek = ' stroke-dasharray="4 3"' if kesik else ''
    return f'<line x1="{a}" y1="{b}" x2="{c}" y2="{d}" stroke="{renk}" stroke-width="{k}"{ek}/>'


def eksen_adi(g):
    g.g = [t.replace('>x</text>', '>n</text>') for t in g.g]
    etiket = f'<text x="{g.X(0) + 11}"'
    g.g = [t.replace(etiket, f'<text x="{g.X(0) + 19}"').replace('>y</text>', '>aₙ</text>') if t.endswith('>y</text>') else t
           for t in g.g]
    return g.svg()


# ================= 1. Dizi kavramı =================
a1 = lambda n: Fr(6, n)
g = Graf(0, 7, 0, 7, 40, 13, pay=20)
for n in (1, 2, 3, 4, 5, 6):
    g.kilavuz(n, float(a1(n))); g.isaret_x(n); g.nokta(n, float(a1(n)))
g.isaret_y(6); g.isaret_y(3)
g.yazi(3.4, 5, 'aₙ = 6/n', MAVI, 13, 'start')
assert [a1(n) for n in (1, 2, 3, 6)] == [6, 3, 2, 1]
assert (73 + 2) % 5 == 0 and (73 + 2) // 5 == 15 and (80 + 2) % 5 != 0
assert sum(1 for n in N if (n + 18) % n == 0) == 6
assert [n for n in N if n * n - 16 == 0] == [4]
B1 = kutu(1, 'Dizi Kavramı', 'Dizi, tanım kümesi pozitif tam sayılar olan fonksiyondur.',
    yandan(sp(f'f: Z<sup>+</sup> → R', f'f(n) = {A("n")}', f'n: sıra, {A("n")}: terim'), eksen_adi(g)),
    ornek(1, f'{A("n")} = 5n − 2 dizisinde 73 ve 80 birer terim midir?',
          ['5n − 2 = 73 ise n = 15', f'5n − 2 = 80 ise n = {kesir(82, 5)}, tam sayı değil.'], '73: 15. terim, 80: terim değil'),
    ornek(2, f'{A("n")} = {kesir("n + 18", "n")} dizisinin kaç terimi tam sayıdır?',
          [f'{A("n")} = 1 + {kesir(18, "n")}', 'n = 1, 2, 3, 6, 9, 18'], '6 terim'),
    hata(f'{A("n")} = n² − 16 dizisinde kaçıncı terim 0?', '±4. terim', 'yalnız 4. terim'))

# ================= 2. Sabit ve eşit diziler =================
g = Graf(0, 6, 0, 4, 34, 15, pay=20)
for n in range(1, 6):
    g.kilavuz(n, 2.5); g.isaret_x(n); g.nokta(n, 2.5)
g.isaret_y(2.5, 'c')
Gs = eksen_adi(g)
assert all((5 - 5) * n + 2 * 5 == 10 for n in N)
assert all(Fr(n * n - 4, n + 2) == n - 2 for n in N)
s3 = lambda n: (n - 1) * (n - 2) + 3
assert s3(1) == s3(2) == 3 and s3(3) == 5
B2 = kutu(2, 'Sabit ve Eşit Diziler', f'Sabit dizide bütün terimler eşittir. Eşit dizilerde her n ∈ Z<sup>+</sup> için {A("n")} = {"b" + s("n")} olur.',
    yandan(sp(f'Sabit: {A("n")} = c',
            f'{kesir("an + b", "cn + d")} sabit ⇔ ad = bc',
            '<small>(her n ∈ Z<sup>+</sup> için cn + d ≠ 0)</small>'), Gs),
    ornek(1, f'{A("n")} = (p − 5)n + 2p sabit dizi ise {A(30)} kaçtır?',
          ['n’li terim yok olmalı: p − 5 = 0', f'p = 5, {A("n")} = 10'], f'{A(30)} = 10'),
    ornek(2, f'{A("n")} = {kesir("n² − 4", "n + 2")} ile {"b" + s("n")} = n + k eşit diziler ise k kaçtır?',
          [f'{A("n")} = {kesir("(n − 2)(n + 2)", "n + 2")} = n − 2', 'n − 2 = n + k'], 'k = −2'),
    hata(f'{A("n")} = (n − 1)(n − 2) + 3', f'{A(1)} = {A(2)}, o hâlde sabit', f'{A(3)} = 5, sabit değil'))

# ================= 3. İndirgemeli diziler =================
t = [2]
for _ in range(4): t.append(3 * t[-1] - 2)
assert t == [2, 4, 10, 28, 82]
ic = '<defs><marker id="ok" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0 0L8 4L0 8z" fill="#d96a05"/></marker></defs>'
for i, v in enumerate(t):
    x = 10 + i * 112
    ic += f'<rect x="{x}" y="34" width="56" height="42" rx="10" fill="#eef1ff" stroke="{MAVI}" stroke-width="1.8"/>'
    ic += yz(x + 28, 61, v, LACIVERT, 18) + yz(x + 28, 98, 'a' + '₁₂₃₄₅'[i], MAVI, 15)
    if i < 4:
        ic += f'<line x1="{x+62}" y1="55" x2="{x+106}" y2="55" stroke="{TURUNCU}" stroke-width="2" marker-end="url(#ok)"/>'
        ic += yz(x + 84, 22, '×3 − 2', TURUNCU, 13)
G3 = svg(524, 106, ic)
r = [48]
for _ in range(3): r.append(Fr(r[-1], 2) + 4)
assert r[3] == 13 and r[1:3] == [28, 18]
p = [Fr(3)]
for _ in range(60): p.append(1 / (1 - p[-1]))
assert p[1] == Fr(-1, 2) and p[2] == Fr(2, 3) and p[3] == 3 and p[49] == Fr(-1, 2) and 50 == 3 * 16 + 2
assert 1 * 5 + 1 == 6
B3 = kutu(3, 'İndirgemeli Diziler', 'Terim, önceki terim veya terimlerden bulunur: ilk terimden başla, kuralı sırayla uygula.',
    f(f'{A(1)} = 2,&nbsp; {A("n+1")} = 3{A("n")} − 2') + G3,
    ornek(1, f'{A(1)} = 48 ve {A("n+1")} = {kesir(us(A("n")), 2)} + 4 ise {A(4)} kaçtır?',
          [f'{A(2)} = 28, {A(3)} = 18', f'{A(4)} = 9 + 4'], f'{A(4)} = 13'),
    ornek(2, f'{A(1)} = 3 ve {A("n+1")} = {kesir(1, "1 − " + A("n"))} ise {A(50)} kaçtır?',
          [f'3, −{kesir(1, 2)}, {kesir(2, 3)}, 3, … (3’te bir tekrar)', f'50 = 3 · 16 + 2, {A(50)} = {A(2)}'], f'−{kesir(1, 2)}'),
    hata(f'{A(1)} = 5, {A("n+1")} = n · {A("n")} + 1', f'{A(2)} = 2 · 5 + 1 = 11', f'n = 1: {A(2)} = 6'))

# ================= 4. Aritmetik dizi =================
g = Graf(0, 6.3, 0, 7, 40, 23, pay=24)
h = lambda n: 1.5 + 1.2 * (n - 1)
g.parca((1, h(1)), (5, h(5)), GRI, 1.4, True)
for n in range(1, 6):
    g.isaret_x(n); g.nokta(n, h(n))
for n in (3, 4):
    g.parca((n, h(n)), (n + 1, h(n)), TURUNCU, 2); g.parca((n + 1, h(n)), (n + 1, h(n + 1)), TURUNCU, 2)
    g.nokta(n, h(n)); g.nokta(n + 1, h(n + 1))
    g.yazi(n + 1, (h(n) + h(n + 1)) / 2, 'd', TURUNCU, 14, 'start', dx=8, dy=7)
G4 = eksen_adi(g)
# a7 = 3·a2, a4 = 18
(sol,) = [(x, d) for x in range(-60, 61) for d in range(-60, 61) if x + 6 * d == 3 * (x + d) and x + 3 * d == 18]
assert sol == (6, 4)
assert max(k for k in range(-50, 50) if 6 - 2 * k > 0) == 2
assert 5 + 9 * 2 == 23
B4 = kutu(4, 'Aritmetik Dizi', 'Ardışık terimlerin farkı hep aynıdır (d). Noktalar, eğimi d olan bir doğru üzerindedir.',
    yandan(sp(f'd = {A("n+1")} − {A("n")}', f'{A("n")} = {A(1)} + (n − 1)d', f'{A("n")} = {A("k")} + (n − k)d',
            f'd = {kesir(us(A("m") + " − " + A("k")), "m − k")} <small>(m ≠ k)</small>'), G4)
    + '<div class="kural">d &gt; 0 artan &nbsp;•&nbsp; d &lt; 0 azalan &nbsp;•&nbsp; d = 0 sabit</div>',
    ornek(1, f'Aritmetik dizide {A(7)} = 3 · {A(2)} ve {A(4)} = 18 ise d kaçtır?',
          [f'{A(1)} + 6d = 3({A(1)} + d), {A(1)} = {kesir("3d", 2)}', f'{A(4)} = {A(1)} + 3d = {kesir("9d", 2)} = 18'], 'd = 4'),
    ornek(2, f'{A("n")} = (6 − 2k)n + 5 dizisi artan ise k’nin en büyük tam sayı değeri kaçtır?',
          ['n’nin katsayısı d’dir: 6 − 2k &gt; 0', 'k &lt; 3'], 'k = 2'),
    hata(f'{A(1)} = 5, d = 2 ise {A(10)}', '5 + 10 · 2 = 25', '5 + 9 · 2 = 23'))

# ================= 5. Orta terim =================
ic = cz(20, 66, 520, 66, '#222', 1.5)
for x, ad in ((60, 'aₙ₋ₖ'), (270, 'aₙ'), (480, 'aₙ₊ₖ')):
    ic += f'<circle cx="{x}" cy="66" r="6" fill="{TURUNCU if x == 270 else MAVI}"/>' + yz(x, 92, ad, LACIVERT, 16)
for a, b in ((60, 270), (270, 480)):
    ic += f'<path d="M{a+6} 56Q{(a+b)/2} 14 {b-6} 56" fill="none" stroke="{TURUNCU}" stroke-width="2"/>' + yz((a + b) / 2, 22, '+ k·d', TURUNCU, 14)
G5 = svg(540, 100, ic)
assert 4 + 16 == 9 + 11
u = [(a - d, a, a + d) for a in range(-30, 31) for d in range(1, 30) if 3 * a == 24 and (a-d)**2 + a*a + (a+d)**2 == 210]
assert u == [(5, 8, 11)]
assert 2 + 8 == 5 + 5
B5 = kutu(5, 'Orta Terim', 'Bir terim, kendisine eşit uzaklıktaki iki terimin ortalamasıdır.',
    G5 + f(f'{A("n")} = {kesir(us(A("n−k") + " + " + A("n+k")), 2)} <small>(n &gt; k)</small>', 'a, b, c ardışık: 2b = a + c')
    + f(f'm + n = p + r ise {A("m")} + {A("n")} = {A("p")} + {A("r")}')
    + '<div class="kural">Üç terim: a − d, a, a + d<br>Dört terim: a, a + d, a + 2d, a + 3d</div>',
    ornek(1, f'Aritmetik dizide {A(4)} + {A(16)} = 46 ise {A(9)} + {A(11)} kaçtır?',
          ['4 + 16 = 9 + 11', f'{A(9)} + {A(11)} = {A(4)} + {A(16)}'], '46'),
    ornek(2, 'Artan aritmetik dizinin ardışık üç teriminin toplamı 24, karelerinin toplamı 210’dur. En küçüğü kaçtır?',
          ['3a = 24, a = 8', '3 · 64 + 2d² = 210, d = 3'], '8 − 3 = 5'),
    hata(f'{A(2)} + {A(8)} neye eşit?', f'{A(10)}', f'2 · {A(5)}'))

# ================= 6. Araya terim =================
ic = cz(30, 56, 510, 56, '#222', 1.6)
xs = [30, 126, 222, 318, 414, 510]
for i, x in enumerate(xs):
    u_ = i in (0, 5)
    ic += f'<circle cx="{x}" cy="56" r="{7 if u_ else 5.5}" fill="{MAVI if u_ else TURUNCU}"/>'
for i in range(5):
    ic += (f'<path d="M{xs[i]+6} 47Q{xs[i]+48} 16 {xs[i+1]-6} 47" fill="none" stroke="{GRI}" stroke-width="1.6"/>'
           + yz(xs[i] + 48, 22, 'd', TURUNCU, 15))
ic += yz(30, 84, 'a', LACIVERT, 16) + yz(510, 84, 'b', LACIVERT, 16) + cz(126, 72, 414, 72, TURUNCU, 1.6)
ic += cz(126, 66, 126, 78, TURUNCU, 1.6) + cz(414, 66, 414, 78, TURUNCU, 1.6) + yz(270, 96, 'k = 4 terim, k + 1 = 5 aralık', TURUNCU, 14)
G6 = svg(540, 104, ic)
assert (51 - 3) // 4 - 1 == 11 and Fr(51 - 3, 11 + 1) == 4
assert len([x for x in range(10, 100) if x % 5 == 3]) == 18
assert len(range(10, 41, 3)) == 11
B6 = kutu(6, 'Araya Terim Yerleştirme', 'a ile b arasına, aritmetik dizi olacak şekilde k terim yerleştirirsen k + 1 eşit aralık oluşur.',
    G6 + f(f'd = {kesir("b − a", "k + 1")}', f'Terim sayısı = {kesir("son − ilk", "d")} + 1 <small>(d ≠ 0)</small>'),
    ornek(1, '3 ile 51 arasına terimler yerleştirilince ortak farkı 4 olan aritmetik dizi oluşuyor. Kaç terim yerleştirilmiştir?',
          [f'4 = {kesir("51 − 3", "k + 1")}', 'k + 1 = 12'], '11 terim'),
    ornek(2, '5 ile bölümünden 3 kalanını veren kaç tane iki basamaklı doğal sayı vardır?',
          ['13, 18, …, 98 (d = 5)', f'{kesir("98 − 13", 5)} + 1 = 17 + 1'], '18'),
    hata('10, 13, …, 40 kaç terim?', f'{kesir("40 − 10", 3)} = 10', '10 + 1 = 11'))

# ================= 7. İlk n terim toplamı =================
ic = ''
for i in range(6):
    x, v = 30 + i * 46, 2 + i
    y = 10 + (9 - v) * 12
    ic += f'<rect x="{x}" y="10" width="34" height="{(9-v)*12}" fill="#ffe3c4" stroke="{TURUNCU}" stroke-width="1.2"/>'
    ic += f'<rect x="{x}" y="{y}" width="34" height="{v*12}" fill="#c3cdf7" stroke="{MAVI}" stroke-width="1.2"/>'
    ic += yz(x + 17, 134, ('a₁' if i == 0 else 'aₙ' if i == 5 else '…'), LACIVERT, 14)
ic += cz(312, 10, 312, 118) + cz(306, 10, 318, 10) + cz(306, 118, 318, 118) + yz(326, 69, 'a₁ + aₙ', LACIVERT, 14, 'start')
ic += cz(30, 143, 294, 143) + cz(30, 138, 30, 148) + cz(294, 138, 294, 148) + yz(162, 163, 'n sütun', LACIVERT, 14)
ic += yz(86, 188, 'mavi: terimler', MAVI, 13) + yz(250, 188, 'turuncu: ters sıra', TURUNCU, 13)
G7 = svg(400, 194, ic)
S = lambda a, d, n: sum(a + i * d for i in range(n))
assert S(14 - 5 * 3, 3, 11) == 154 and S(14 - 5 * -2, -2, 11) == 154
assert sum(4 * n - 1 for n in range(5, 13)) == 264 and len(range(5, 13)) == 8
assert sum(range(6, 31, 4)) == 126 and len(range(6, 31, 4)) == 7
assert all(sum(range(1, n + 1)) == n * (n + 1) // 2 and sum(range(1, 2 * n, 2)) == n * n for n in range(1, 40))
B7 = kutu(7, 'İlk n Terim Toplamı', 'İlk ile son terimin ortalamasını terim sayısıyla çarp.',
    yandan(sp(f'{"S" + s("n")} = {kesir(us("n(" + A(1) + " + " + A("n") + ")"), 2)}',
            f'{"S" + s("n")} = {kesir(us("n[2" + A(1) + " + (n − 1)d]"), 2)}',
            f'n tek: {"S" + s("n")} = n · ortanca terim',
            f'1 + 2 + … + n = {kesir("n(n + 1)", 2)}<br>1 + 3 + … + (2n − 1) = n²'), G7),
    ornek(1, f'11 terimli bir aritmetik dizide {A(6)} = 14 ise terimlerin toplamı kaçtır?',
          [f'{A(6)} ortanca terimdir.', f'{"S" + s(11)} = 11 · 14'], '154'),
    ornek(2, f'{A("n")} = 4n − 1 ise {A(5)} + {A(6)} + … + {A(12)} kaçtır?',
          [f'{A(5)} = 19, {A(12)} = 47, 12 − 5 + 1 = 8 terim', f'8 · {kesir("19 + 47", 2)} = 8 · 33'], '264'),
    hata('6 + 10 + … + 30', f'6 terim: 6 · 18 = 108', '7 terim: 7 · 18 = 126'))

# ================= 8. Sn'den genel terim =================
ic = ''
taban = 78
for i, v in enumerate((5, 3, 1, -1, -3, -5)):
    x = 24 + i * 62
    y = taban - v * 11 if v > 0 else taban
    ren, dol = (YESIL, '#cfe9d8') if v > 0 else (KIRMIZI, '#f9d0d0')
    ic += f'<rect x="{x}" y="{y}" width="34" height="{abs(v)*11}" fill="{dol}" stroke="{ren}" stroke-width="1.3"/>'
    ic += yz(x + 17, y - 7 if v > 0 else y + abs(v) * 11 + 16, str(v).replace('-', '−'), ren, 14)
ic += cz(10, taban, 392, taban, '#222', 1.3) + cz(203, 8, 203, 146, GRI, 1.2, True)
ic += yz(300, 30, 'toplam azalır', KIRMIZI, 14)
ic += yz(130, 130, 'toplam artar', YESIL, 14)
G8 = svg(400, 152, ic)
Sk = lambda n: 3 * n * n - 2 * n
assert Sk(1) == 1 and all((Sk(n) - Sk(n - 1)) == 1 + 6 * (n - 1) for n in range(2, 50))
T8 = [S(22, -4, n) for n in range(1, 60)]
assert max(T8) == 72 and T8.index(72) + 1 == 6
assert (1 ** 2 + 2) == 3
B8 = kutu(8, 'Sₙ’den Genel Terim', f'{A("n")}’yi bulmak için n terimin toplamından (n − 1) terimin toplamını çıkar.',
    f(f'{A(1)} = {"S" + s(1)}', f'{A("n")} = {"S" + s("n")} − {"S" + s("n−1")} <small>(n ≥ 2)</small>')
    + f(f'Aritmetik dizi ⇔ {"S" + s("n")} = An² + Bn, d = 2A')
    + yandan(sp(f'a₁ &gt; 0, d &lt; 0 ise<br>en büyük {"S" + s("n")}:<br>pozitif terimlerin<br>toplamı'), G8),
    ornek(1, f'{"S" + s("n")} = 3n² + (k − 4)n + k − 2 bir aritmetik dizinin ilk n terim toplamı ise k ve d kaçtır?',
          ['Sabit terim 0: k − 2 = 0', 'd = 2 · 3'], 'k = 2, d = 6'),
    ornek(2, f'{A(1)} = 22, d = −4 olan aritmetik dizide {"S" + s("n")} en çok kaç olur?',
          [f'{A("n")} = 26 − 4n &gt; 0, n ≤ 6', f'{"S" + s(6)} = 3 · (22 + 2)'], '72'),
    hata(f'{"S" + s("n")} = n² + 2 ise {A(1)}', f'{A("n")} = 2n − 1’den 1', f'{A(1)} = {"S" + s(1)} = 3'))

yaz(D, PID, 'Aritmetik Dizi', 'Aritmetik Dizi – Konu Özeti',
    ['Dizi kavramı', 'Sabit ve eşit diziler', 'İndirgemeli diziler', 'Aritmetik dizi', 'Orta terim',
     'Araya terim yerleştirme', 'İlk n terim toplamı', 'Sₙ’den genel terim'],
    '',
    'ARİTMETİK DİZİ', [[B1, B2], [B3, B4], [B5, B6], [B7, B8]])
