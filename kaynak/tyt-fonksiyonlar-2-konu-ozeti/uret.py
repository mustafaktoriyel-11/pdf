"""TYT Fonksiyonlar 2 konu özeti (mavi tema, 10 kutu, 5 sayfa). Kullanım: python3 uret.py  ->  konu-ozeti.html"""
import os, sys
from fractions import Fraction as F
from itertools import permutations, product
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.dont_write_bytecode = True
import ayt_ozet
from ayt_ozet import *

PID = 'tyt-fonksiyonlar-2-konu-ozeti'
ayt_ozet.CSS += '''.formul{font-size:15.5px;line-height:21px;padding:4px 12px}
.ust-k{padding:4px 10px;gap:4px}.h p{margin-bottom:3px}'''


def rk(x):
    return f'<span>{x}</span>'


# ---------- ok şemaları ----------
class Sema:
    def __init__(self, w, h):
        self.w, self.h, self.g = w, h, []

    def yazi(self, x, y, m, renk=LACIVERT, boy=15, hiza='middle'):
        self.g.append(f'<text x="{x}" y="{y}" text-anchor="{hiza}" font-family="DejaVu Sans" font-size="{boy}" '
                      f'font-weight="700" fill="{renk}">{m}</text>')

    def oval(self, x, y, rx, ry):
        self.g.append(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#eef1ff" stroke="{MAVI}" stroke-width="1.6"/>')

    def ok(self, x1, y1, x2, y2, renk=LACIVERT, k=1.6):
        dx, dy = x2 - x1, y2 - y1
        u = (dx * dx + dy * dy) ** .5
        ux, uy = dx / u, dy / u
        bx, by = x2 - 9 * ux, y2 - 9 * uy
        self.g.append(f'<line x1="{x1}" y1="{y1}" x2="{bx:.1f}" y2="{by:.1f}" stroke="{renk}" stroke-width="{k}"/>'
                      f'<path d="M{x2} {y2}L{bx-4.5*uy:.1f} {by+4.5*ux:.1f}L{bx+4.5*uy:.1f} {by-4.5*ux:.1f}z" fill="{renk}"/>')

    def yay(self, x1, y1, cx, cy, x2, y2, renk):
        dx, dy = x2 - cx, y2 - cy
        u = (dx * dx + dy * dy) ** .5
        ux, uy = dx / u, dy / u
        bx, by = x2 - 9 * ux, y2 - 9 * uy
        self.g.append(f'<path d="M{x1} {y1}Q{cx} {cy} {bx:.1f} {by:.1f}" fill="none" stroke="{renk}" stroke-width="2.2"/>'
                      f'<path d="M{x2} {y2}L{bx-5*uy:.1f} {by+5*ux:.1f}L{bx+5*uy:.1f} {by-5*ux:.1f}z" fill="{renk}"/>')

    def kare(self, x, y, w, h, m, renk=MAVI, dolgu='#eef1ff', boy=15):
        self.g.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{dolgu}" stroke="{renk}" stroke-width="1.8"/>')
        self.yazi(x + w / 2, y + h / 2 + 5.5, m, LACIVERT, boy)

    def svg(self):
        return f'<svg class="graf" viewBox="0 0 {self.w} {self.h}" width="{self.w}" height="{self.h}">' + ''.join(self.g) + '</svg>'


def esleme(sol, sag, oklar, w=190, h=170, adlar=('A', 'B')):
    s = Sema(w, h)
    xa, xb, orta = 38, w - 38, (h + 22) / 2
    for x, ad in ((xa, adlar[0]), (xb, adlar[1])):
        s.oval(x, orta, 27, (h - 26) / 2)
        s.yazi(x, 15, ad, MAVI)

    def yler(n):
        return [orta + (i - (n - 1) / 2) * 34 for i in range(n)]

    ya, yb = yler(len(sol)), yler(len(sag))
    for m, y in zip(sol, ya):
        s.yazi(xa, y + 5, m)
    for m, y in zip(sag, yb):
        s.yazi(xb, y + 5, m)
    for i, j in oklar:
        s.ok(xa + 13, ya[i], xb - 13, yb[j])
    return s.svg()


# ===== 1. Bileşke =====
s = Sema(600, 144)
for x, ad in ((60, 'A'), (300, 'B'), (540, 'C')):
    s.oval(x, 94, 38, 45); s.yazi(x + 50, 70, ad, MAVI, 16)
for x, m in ((60, 'x'), (300, 'f(x)'), (540, 'g(f(x))')):
    s.yazi(x, 101, m, LACIVERT, 15 if x < 500 else 14)
s.ok(80, 96, 273, 96, MAVI, 2.2); s.ok(330, 96, 505, 96, TURUNCU, 2.2)
s.yazi(178, 85, 'f', MAVI, 17); s.yazi(418, 85, 'g', TURUNCU, 17)
s.yay(60, 46, 300, -22, 540, 46, LACIVERT); s.yazi(300, 34, 'g ∘ f')
assert [x for x in (F(i, 2) for i in range(-40, 41)) if x * x + 3 == (x + 3) ** 2] == [-1]
f2 = lambda x: 5 - 2 * x
assert all(f2(f2(x)) == 4 * x - 5 for x in range(-20, 21))
B1 = kutu(1, 'Bileşke Fonksiyon', 'g ∘ f’de önce f, çıkan sonuca g uygulanır.',
    s.svg() + formul(rk('(g ∘ f)(x) = g(f(x))'), rk('(f ∘ g)(x) = f(g(x))')),
    ornek(1, 'f(x) = x², g(x) = x + 3 ve (g ∘ f)(x) = (f ∘ g)(x) ise x kaçtır?', ['x² + 3 = (x + 3)²', '6x + 9 = 3'], 'x = −1'),
    ornek(2, 'f(x) = 5 − 2x ise (f ∘ f)(x) nedir?', ['f(5 − 2x) = 5 − 2(5 − 2x)'], '4x − 5'),
    hata('f(x) = x + 1, g(x) = x² ise (g ∘ f)(2)', 'f(g(2)) = 5', 'g(f(2)) = 9'))

# ===== 2. Bileşkeden fonksiyon =====
s = Sema(600, 118)
s.yazi(34, 56, 'x', LACIVERT, 18); s.ok(50, 50, 128, 50, MAVI, 2.2); s.kare(130, 27, 84, 46, 'g')
s.ok(214, 50, 366, 50, MAVI, 2.2); s.yazi(290, 40, 'g(x) = t'); s.kare(368, 27, 84, 46, 'f', TURUNCU, '#fff4e8')
s.ok(452, 50, 514, 50, TURUNCU, 2.2); s.yazi(553, 55, 'f(t)', LACIVERT, 17)
s.yay(290, 58, 290, 116, 50, 66, LACIVERT); s.yazi(324, 102, 'x’i t cinsinden yaz', LACIVERT, 14, 'start')
_f = lambda u: (u + 1) ** 2 + 3 * (u + 1)  # f(x − 1) = x² + 3x
assert all(_f(x - 1) == x * x + 3 * x and _f(x + 1) == x * x + 7 * x + 10 for x in range(-20, 21))
assert [x * x + x for x in range(-20, 21) if 2 * x - 3 == 5] == [20]
B2 = kutu(2, 'Bileşkeden Fonksiyon Bulma', 'f(g(x)) verilip f istenirse g(x) = t yaz, x’i t cinsinden bul.',
    s.svg() + formul(rk('g(x) = t &nbsp;⇒&nbsp; x = g<sup>−1</sup>(t) &nbsp;(g birebir ve örten)')),
    ornek(1, 'f(x − 1) = x² + 3x ise f(x + 1) nedir?', ['x yerine x + 2 yaz:', 'f(x + 1) = (x + 2)² + 3(x + 2)'], 'x² + 7x + 10'),
    ornek(2, 'f(2x − 3) = x² + x ise f(5) kaçtır?', ['2x − 3 = 5 ⇒ x = 4', 'f(5) = 4² + 4'], '20'),
    hata('f(x + 1) = 3x ise f(x)', '3x', '3(x − 1) = 3x − 3'))

# ===== 3. Birebir ve örten =====
sem = yanyana(
    (esleme('12', 'abc', [(0, 0), (1, 2)]), 'Birebir, örten değil'),
    (esleme('123', 'ab', [(0, 0), (1, 0), (2, 1)]), 'Örten, birebir değil'),
    (esleme('123', 'abc', [(0, 1), (1, 0), (2, 2)]), 'Birebir ve örten'))
assert sorted({x * x + 1 for x in (-2, -1, 0, 1, 2)}) == [1, 2, 5]
# (a−3)x² + 5x − 1 yalnız a = 3 iken birebir (ikinci derece terimi varsa simetrik iki nokta aynı değeri alır)
def _birebir(a):
    if a == 3:
        return True
    t = F(-5, 2 * (a - 3))
    h = lambda x: (a - 3) * x * x + 5 * x - 1
    return h(t - 1) != h(t + 1)
assert [a for a in range(-20, 21) if _birebir(a)] == [3]
B3 = kutu(3, 'Birebir ve Örten', 'Birebirde farklı elemanlar farklı yere gider; örtende B’de boş eleman kalmaz.',
    sem + formul(rk('Birebir: x₁ ≠ x₂ ⇒ f(x₁) ≠ f(x₂)'), rk('Örten: f(A) = B')),
    ornek(1, 'A = {−2, −1, 0, 1, 2}, f: A → B, f(x) = x² + 1 örten ise B nedir?', ['Görüntüler: 5, 2, 1, 2, 5'], 'B = {1, 2, 5}'),
    ornek(2, 'f: ℝ → ℝ, f(x) = (a − 3)x² + 5x − 1 birebir ise a kaçtır?', ['x²’li terim kalmamalı: a − 3 = 0'], 'a = 3'),
    hata('A = {1, 2}, f(1) = f(2) = 7', 'birebir', 'birebir değil'))


# ===== 4. Yatay doğru ve sayma =====
def yatay(fn, a, b, y, xs):
    G = Graf(-3, 3, -1, 5, 34, 27)
    G.egri(fn, a, b)
    G.cizgi_px(G.X(-3), G.Y(y), G.X(3), G.Y(y), TURUNCU, 2, True)
    for x in xs:
        assert abs(fn(x) - y) < 1e-9
        G.nokta(x, y, TURUNCU)
    return G.svg()


gr = yanyana((yatay(lambda x: x + 2, -3, 3, 3, [1]), 'Tek kesişim: birebir'),
             (yatay(lambda x: x * x, -2.2, 2.2, 3, [-3 ** .5, 3 ** .5]), 'İki kesişim: birebir değil'))
assert [n for n in range(2, 30) if len(list(permutations(range(n), 2))) == 56] == [8]
assert sum(1 for p in permutations('abcd') if p[0] == 'a') == 6
B4 = kutu(4, 'Yatay Doğru ve Sayma', 'Bir yatay doğru grafiği birden çok noktada kesiyorsa fonksiyon birebir değildir.',
    gr + formul(rk('s(A) = m ≤ s(B) = n: &nbsp;birebir sayısı n(n − 1)…(n − m + 1)'))
       + formul(rk('s(A) = s(B) = n: &nbsp;birebir ve örten sayısı n!')),
    ornek(1, 's(A) = 2 iken A’dan B’ye 56 birebir fonksiyon varsa s(B) kaçtır?', ['n(n − 1) = 56 = 8 · 7'], '8'),
    ornek(2, 'A = {1, 2, 3, 4}, B = {a, b, c, d}. f(1) = a olan kaç birebir örten f: A → B vardır?', ['Kalan 3 eleman: 3!'], '6'),
    hata('s(A) = s(B) = 5, birebir ve örten sayısı', '5⁵', '5! = 120'))

# ===== 5. Ters fonksiyon =====
s = Sema(600, 176)
for x, ad in ((150, 'A'), (450, 'B')):
    s.oval(x, 100, 44, 56); s.yazi(x, 30, ad, MAVI, 16)
s.yazi(150, 106, 'a', LACIVERT, 19); s.yazi(450, 106, 'b', LACIVERT, 19)
s.yay(166, 90, 300, 34, 434, 90, MAVI); s.yazi(300, 49, 'f', MAVI, 18)
s.yay(434, 112, 300, 170, 166, 112, TURUNCU); s.yazi(300, 164, 'f⁻¹', TURUNCU, 18)
assert [3 * x for x in range(-50, 51) if x + 4 == 10] == [18]
f = lambda x: 4 * x - 3
assert [a for a in range(-99, 100) if F(a + 3, 4) == f(2)] == [17]
B5 = kutu(5, 'Ters Fonksiyon', 'Birebir ve örten f’nin tersi vardır; f⁻¹, f’nin yaptığını geri alır.',
    s.svg().replace('width="600" height="176"', 'width="550" height="161"') + formul(rk('f(a) = b &nbsp;⇔&nbsp; f<sup>−1</sup>(b) = a'), rk('(f ∘ f<sup>−1</sup>)(x) = x, &nbsp;x ∈ B')),
    ornek(1, 'f, g: ℝ → ℝ, f(x) = x + 4, g(x) = 3x ise <span style="white-space:nowrap">(g ∘ f⁻¹)(10)</span> kaçtır?', ['f⁻¹(10) = 6', 'g(6) = 3 · 6'], '18'),
    ornek(2, 'f(x) = 4x − 3 ve f⁻¹(a) = f(2) ise a kaçtır?', ['f(2) = 5 ⇒ f⁻¹(a) = 5', 'a = f(5)'], '17'),
    hata('f(x) = 2x ise f⁻¹(x)', kesir('1', '2x'), kesir('x', '2')))

# ===== 6. Tersin kuralı =====
s = Sema(600, 150)
s.yazi(30, 46, 'x', LACIVERT, 18); s.ok(46, 40, 138, 40, MAVI, 2.2); s.kare(140, 19, 100, 42, '× 3')
s.ok(240, 40, 358, 40, MAVI, 2.2); s.kare(360, 19, 100, 42, '+ 5'); s.ok(460, 40, 540, 40, MAVI, 2.2)
s.yazi(570, 46, 'y', LACIVERT, 18)
s.ok(552, 112, 462, 112, TURUNCU, 2.2); s.kare(360, 91, 100, 42, '− 5', TURUNCU, '#fff4e8')
s.ok(360, 112, 242, 112, TURUNCU, 2.2); s.kare(140, 91, 100, 42, '÷ 3', TURUNCU, '#fff4e8'); s.ok(140, 112, 48, 112, TURUNCU, 2.2)
s.yazi(570, 118, 'y', LACIVERT, 18); s.yazi(30, 118, 'x', LACIVERT, 18)
s.yazi(300, 81, 'Geri dönüş: ters işlem, ters sıra', LACIVERT, 14)
assert all(4 * F(y + 1, 4) - 1 == y for y in range(-20, 21))  # f⁻¹(f(y)) = y, f(x) = (x+1)/4
def _es(a):
    for x in (F(7), F(9), F(11)):
        y = (a * x + 1) / (x - 4)
        if y == 4 or (a * y + 1) / (y - 4) != x:
            return False
    return True
assert [a for a in range(-30, 31) if a * -4 != 1 and _es(a)] == [4]
tbl = ('<table class="tb"><tr><th>f(x)</th><th>f<sup>−1</sup>(x)</th></tr>'
       f'<tr><td>ax + b (a ≠ 0)</td><td>{kesir("x − b", "a")}</td></tr>'
       f'<tr><td>{kesir("ax + b", "cx + d")} (c ≠ 0, ad ≠ bc, cx ≠ −d)</td><td>{kesir("−dx + b", "cx − a")} (cx ≠ a)</td></tr></table>')
B6 = kutu(6, 'Tersin Kuralını Bulma', 'y = f(x) eşitliğinde x’i yalnız bırak, sonra x ile y’yi değiştir.',
    s.svg().replace('width="600" height="150"', 'width="540" height="135"') + tbl + formul(rk('(f ∘ g)<sup>−1</sup> = g<sup>−1</sup> ∘ f<sup>−1</sup>')),
    ornek(1, 'f: ℝ → ℝ, f⁻¹(x) = 4x − 1 ise f(x) nedir?', ['y = 4x − 1 ⇒ x = ' + kesir('y + 1', '4')], 'f(x) = ' + kesir('x + 1', '4')),
    ornek(2, f'x ≠ 4, f(x) = {kesir("ax + 1", "x − 4")} ve f⁻¹ = f ise a kaçtır?', [f'f⁻¹(x) = {kesir("4x + 1", "x − a")}'], 'a = 4'),
    hata('f(x) = 2x + 6 ise f⁻¹(x)', f'{kesir("x", "2")} − 6', kesir('x − 6', '2')))

# ===== 7. f ve f⁻¹ grafikleri =====
G = Graf(-7, 10, -7, 8, 14)
f = lambda x: x / 3 + 2
G.parca((-6, -6), (7.5, 7.5), GRI, 1.4, True)
G.egri(f, -6, 7.5)
G.egri(lambda x: 3 * x - 6, -1 / 3, 14 / 3, TURUNCU)
for p in ((0, 2), (6, 4)):
    assert f(p[0]) == p[1]
    G.nokta(*p); G.nokta(p[1], p[0], TURUNCU)
G.yazi(0, 2, '(0, 2)', MAVI, 12, 'end', -7, -8)
G.yazi(2, 0, '(2, 0)', TURUNCU, 12, 'start', 8, 16)
G.yazi(6, 4, '(6, 4)', MAVI, 12, 'start', 2, 18)
G.yazi(4, 6, '(4, 6)', TURUNCU, 12, 'end', -8, 0)
G.yazi(-6, 0, 'f', MAVI, 16, dy=-9, egik=True)
G.yazi(0, -5.5, 'f⁻¹', TURUNCU, 15, 'end', -14, 0)
G.yazi(7.5, 7.5, 'y = x', GRI, 12, 'start', 4, 2)
# f(x) = m x − 3, f(5) = 0
m = F(3, 5)
assert m * 5 - 3 == 0 and F(0 + 3) / m + F(-3 + 3) / m == 5
assert [a for a in range(-50, 51) if F(a + 1, 2) == 5] == [9]
B7 = kutu(7, 'f ve f⁻¹ Grafikleri', 'f ile f⁻¹ grafikleri y = x doğrusuna göre simetriktir.',
    yandan([rk('(a, b) ∈ f'), rk('⇔ (b, a) ∈ f<sup>−1</sup>')], G.svg()),
    ornek(1, 'Doğrusal f, x eksenini 5’te, y eksenini −3’te kesiyor. f⁻¹(0) + f⁻¹(−3) = ?', ['f(5) = 0, f(0) = −3', '5 + 0'], '5'),
    ornek(2, 'f(x) = 2x − 1. (a, 5) noktası f⁻¹’in grafiğinde ise a kaçtır?', ['(5, a) ∈ f ⇒ a = f(5)'], '9'),
    hata('(3, 8) ∈ f ise f⁻¹ üzerinde', '(−3, −8)', '(8, 3)'))

# ===== 8. Grafikten okuma =====
P = [(-3, -1), (0, 2), (2, 3), (5, 6)]


def pf(x):
    for (a, b), (c, d) in zip(P, P[1:]):
        if a <= x <= c:
            return b + F(d - b, c - a) * (x - a)
    raise ValueError


def pt(y):
    r = [F(i, 2) for i in range(-6, 11) if pf(F(i, 2)) == y]
    assert len(r) == 1
    return r[0]


G = Graf(-4, 7, -2, 7, 29, 20)
for x, y in P:
    G.kilavuz(x, y)
    G.cizgi_px(G.X(0), G.Y(y), G.X(x), G.Y(y), GRI, 1, True)
for p, q in zip(P, P[1:]):
    G.parca(p, q)
for x, y in P:
    G.nokta(x, y)
for x in (-3, 2, 5):
    G.isaret_x(x, ust=(x == -3))
for y in (-1, 2, 3, 6):
    G.isaret_y(y, sag=(y == -1))
G.yazi(5, 6, 'f', MAVI, 16, dx=14, dy=4, egik=True)
assert [a for a in (F(i, 2) for i in range(-6, 11)) if -3 <= pf(a) <= 5 and pf(pf(a)) == 3] == [0]
assert [a for a in (F(i, 2) for i in range(-6, 11)) if pf(a) + pt(3) == 8] == [5]
assert pt(-1) == -3 and pf(-1) == 1
B8 = kutu(8, 'Grafikten Değer Okuma', 'f(k) için x = k’den yukarı bak; f⁻¹(k) için y = k olan noktanın x’ini oku.',
    G.svg() + formul(rk('f(x) değeri: y ekseninde'), rk('f<sup>−1</sup>(y) değeri: x ekseninde')),
    ornek(1, 'Grafiğe göre (f ∘ f)(a) = 3 ise a kaçtır?', ['f(f(a)) = 3 ⇒ f(a) = 2'], 'a = 0'),
    ornek(2, 'Grafiğe göre f(a) + f⁻¹(3) = 8 ise a kaçtır?', ['f⁻¹(3) = 2 ⇒ f(a) = 6'], 'a = 5'),
    hata('Grafiğe göre f⁻¹(−1)', 'f(−1) = 1', 'f⁻¹(−1) = −3'))


# ===== 9. Tek ve çift =====
def simetri(fn, x, ad1, tek):
    G = Graf(-3, 3, -4 if tek else -1, 4, 30, 17.5)
    G.egri(fn, -x, x)
    a = 1.7
    p, q = (a, fn(a)), (-a, fn(-a))
    G.cizgi_px(G.X(p[0]), G.Y(p[1]), G.X(q[0]), G.Y(q[1]), TURUNCU, 1.6, True)
    G.nokta(*p, TURUNCU); G.nokta(*q, TURUNCU)
    G.isaret_x(a, 'a', ust=False); G.isaret_x(-a, '−a', ust=tek)
    return (G.svg(), ad1)


gr = yanyana(simetri(lambda x: x * x * .7, 2.3, 'Çift: y eksenine göre simetrik', False),
             simetri(lambda x: x ** 3 / 4, 2.45, 'Tek: orijine göre simetrik', True))
h = lambda x, a: x ** 3 + (a - 2) * x * x + 5 * x
assert [a for a in range(-20, 21) if all(h(-x, a) == -h(x, a) for x in range(1, 6))] == [2]
assert [a for a in range(-20, 21) if 2 * a + 1 == 9] == [4]
B9 = kutu(9, 'Tek ve Çift Fonksiyon', 'f(−x) = f(x) ise f çift, f(−x) = −f(x) ise f tektir.',
    gr + formul(rk('Polinomda çift: yalnız çift kuvvet ve sabit'), rk('Tek: yalnız tek kuvvet')),
    ornek(1, 'f(x) = x³ + (a − 2)x² + 5x tek fonksiyon ise a kaçtır?', ['x²’li terim olamaz: a − 2 = 0'], 'a = 2'),
    ornek(2, 'f çift, f(3) = 2a + 1 ve f(−3) = 9 ise a kaçtır?', ['f(3) = f(−3)', '2a + 1 = 9'], 'a = 4'),
    hata('f(x) = x² + x', 'çift', 'ne tek ne çift'))

# ===== 10. Öteleme =====
G = Graf(-4, 8.4, -1, 7, 34, 24)
f = lambda x: x * x
g = lambda x: (x - 3) ** 2 + 2
G.egri(f, -2.5, 2.5)
G.egri(g, 3 - 2.2, 3 + 2.2, TURUNCU)
G.parca((0, 0), (3, 0), LACIVERT, 2, True); G.parca((3, 0), (3, 2), LACIVERT, 2, True)
G.nokta(0, 0); G.nokta(3, 2, TURUNCU)
G.isaret_x(3); G.isaret_y(2)
G.yazi(-2.5, 6.25, 'f(x) = x²', MAVI, 13, 'start', 10, 4)
G.yazi(5.2, 6.84, 'f(x − 3) + 2', TURUNCU, 13, 'start', 8, 10)
G.yazi(1.5, 0, '3 sağa', LACIVERT, 12, dy=17)
G.yazi(3, 1, '2 yukarı', LACIVERT, 12, 'start', 7, 6)
assert [(a, b) for a in range(-20, 21) for b in range(-30, 31)
        if all((x + a) ** 2 + b == x * x + 8 * x + 13 for x in range(-5, 6))] == [(4, -3)]
kok_f = lambda x: (x + 1) * (x - 4)
assert sum(x for x in range(-30, 31) if kok_f(x - 3) == 0) == 9
B10 = kutu(10, 'Grafik Öteleme', 'Parantez içindeki sayı yatayda ters yöne, dışındaki sayı dikeyde aynı yöne kaydırır (a, b &gt; 0).',
    G.svg() + formul(rk('f(x − a): sağa'), rk('f(x + a): sola'), rk('f(x) + b: yukarı'), rk('f(x) − b: aşağı')),
    ornek(1, 'y = x² grafiği nasıl ötelenirse y = x² + 8x + 13 grafiği elde edilir?', ['x² + 8x + 13 = (x + 4)² − 3'], '4 sola, 3 aşağı'),
    ornek(2, 'y = f(x), x eksenini yalnız −1 ve 4’te kesiyor. y = f(x − 3) için bu apsisler toplamı kaçtır?', ['3 sağa: 2 ve 7'], '9'),
    hata('f(x + 5) grafiği', '5 birim sağa', '5 birim sola'))

yaz(D, PID, 'Fonksiyonlar 2', 'Fonksiyonlar 2 – Konu Özeti',
    ['Bileşke fonksiyon', 'Birebir ve örten', 'Ters fonksiyon', 'f ve f⁻¹ grafikleri', 'Tek ve çift fonksiyon', 'Grafik öteleme'],
    '', 'FONKSİYONLAR 2', [[B1, B2], [B3, B4], [B5, B6], [B7, B8], [B9, B10]], sinav='TYT')
