"""AYT Trigonometri 2 konu özeti (mavi tema, 8 konu, 8 sayfa: yeni düzen). Kullanım: python3 uret.py  ->  konu-ozeti.html"""
import os, sys
from math import sin, cos, tan, asin, acos, atan, pi, sqrt, radians as rad, degrees as deg
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.dont_write_bytecode = True
from ayt_ozet import *

# ---------- yeni düzen: kutular önce parça olarak tutulur, her biri ayrı sayfa olur ----------
import ayt_ozet as _A
from ozet_yeni import neden, denemeler, sik_hata, yaz_ozet


def hata(durum, yanlis, dogru):
    return (durum, yanlis, dogru)


def kutu(*p):
    return p


def sayfa(parca, ek):
    no, ad, kural, ust, o1, o2, (durum, yanlis, dogru) = parca
    nd, gerekce, sorular = ek
    return _A.kutu(no, ad, kural, ust + neden(nd), o1, o2, denemeler(*sorular) + sik_hata(durum, gerekce, yanlis, dogru))


PID = 'ayt-trigonometri-2-fonksiyonlar-ve-ucgende-trigonometri-konu-ozeti'
K = lambda x: kok(x)


def aralik(f, a, b, n=200000):
    """[a, b] üzerinde sayısal en küçük, en büyük."""
    v = [f(a + (b - a) * i / n) for i in range(n + 1)]
    return min(v), max(v)


def periyot_mu(f, T):
    """T periyot mu ve daha küçük T/k (k=2..6) değil mi?"""
    xs = [.13, .71, 1.37, 2.9]
    ayni = lambda t: all(yakin(f(x + t), f(x), 1e-6) for x in xs)
    return ayni(T) and not any(ayni(T / k) for k in range(2, 7))


def yz(x, y, m, renk=LACIVERT, boy=13, hiza='middle', egik=False):
    aile = 'DejaVu Serif' if egik else 'DejaVu Sans'
    ek = ' font-style="italic"' if egik else ''
    return (f'<text x="{x:g}" y="{y:g}" text-anchor="{hiza}" font-family="{aile}" font-size="{boy}" '
            f'font-weight="700" fill="{renk}"{ek}>{m}</text>')


def ln(a, b, c, d, renk='#222', k=1.2, kesik=False):
    ek = ' stroke-dasharray="4 3"' if kesik else ''
    return f'<line x1="{a:.2f}" y1="{b:.2f}" x2="{c:.2f}" y2="{d:.2f}" stroke="{renk}" stroke-width="{k}"{ek}/>'


def svg(w, h, g):
    return f'<svg class="graf" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{"".join(g)}</svg>'


# ================= 1. Periyot =================
g = Graf(-.5, 2 * pi + .25, -2.75, 1.75, 42, 22)
g.egri(sin, 0, 2 * pi)
g.egri(lambda x: sin(2 * x), 0, 2 * pi, TURUNCU, 2)
g.isaret_y(1); g.isaret_y(-1)
g.yazi(pi / 2, 1, 'sin x', MAVI, 12, 'start', dx=16, dy=-5)
g.yazi(5 * pi / 4, 1, 'sin 2x', TURUNCU, 12, dy=-6)
for y, b, r, ad in ((-1.45, pi, TURUNCU, 'sin 2x: T = π'), (-2.45, 2 * pi, MAVI, 'sin x: T = 2π')):
    g.parca((0, y), (b, y), r, 1.6)
    for x in (0, b):
        g.cizgi_px(g.X(x), g.Y(y) - 4, g.X(x), g.Y(y) + 4, r, 1.6)
    g.yazi(b, y, ad, r, 12, 'start' if b < 4 else 'end', dx=8 if b < 4 else 0, dy=4 if b < 4 else -5)
G1 = g.svg()
t1 = ('<table class="tb"><tr><th>Fonksiyon (a ≠ 0, b ≠ 0)</th><th>Esas periyot</th></tr>'
      f"<tr><td>a sin(bx + c) + d<br>a cos(bx + c) + d</td><td><b>T = {kesir('2π', '|b|')}</b></td></tr>"
      f"<tr><td>a tan(bx + c) + d<br>a cot(bx + c) + d</td><td><b>T = {kesir('π', '|b|')}</b></td></tr></table>")
assert periyot_mu(lambda x: 4 * sin(10 * x + 1), pi / 5)
cot = lambda u: cos(u) / sin(u)
assert periyot_mu(lambda x: cot(2 * x / 3 - 1), 3 * pi / 2) and periyot_mu(lambda x: sin(3 * pi * x), 2 / 3)
assert yakin(3 * pi / 2 * 2 / 3, pi) and periyot_mu(lambda x: cos(-2 * x), pi)
B1 = kutu(1, 'Periyot', 'Periyodu yalnız x’in katsayısı b belirler; a, c, d değiştirmez.',
    f'<div class="yandan">{t1}{G1}</div>',
    ornek(1, 'k &gt; 0, f(x) = 4 sin(kx + 1) ve esas periyot π/5 ise k kaçtır?',
          [f"{kesir('2π', 'k')} = {kesir('π', '5')}"], 'k = 10'),
    ornek(2, f"g(x) = cot({kesir('2x', '3')} − 1) ile h(x) = sin 3πx için esas periyotların çarpımı kaçtır?",
          [f"g: π : {kesir(2, 3)} = {kesir('3π', 2)}", f"h: 2π : 3π = {kesir(2, 3)}"], 'π'),
    hata('y = cos(−2x)’in esas periyodu', '2π : (−2) = −π', '2π : |−2| = π'))

# ================= 2. En büyük - en küçük =================
g = Graf(-.45, 9.9, -.45, 4.2, 27, 24)
fa = lambda x: 1.4 * sin(x) + 2.2
g.egri(fa, 0, 2.5 * pi)
for y, ad, r in ((3.6, 'd + |a|', KIRMIZI), (2.2, 'd', GRI), (.8, 'd − |a|', YESIL)):
    g.parca((0, y), (8.3, y), r, 1.3, True)
    g.yazi(8.45, y, ad, r, 12, 'start', dy=4)
G2 = g.svg()
lo, hi = aralik(lambda x: 7 - 4 * sin(5 * x), 0, 2 * pi)
assert yakin(lo, 3) and yakin(hi, 11) and len(range(3, 12)) == 9
lo, hi = aralik(lambda x: 6 * sin(x) + 1, pi / 6, pi)
assert yakin(lo, 1) and yakin(hi, 7) and lo + hi - 8 < 1e-4
lo, hi = aralik(lambda x: -5 * cos(x) + 2, 0, 2 * pi)
assert yakin(hi, 7)
B2 = kutu(2, 'En Büyük – En Küçük Değer', 'x ∈ ℝ, b ≠ 0: sin, cos sınırlıdır; tan, cot’ta (a ≠ 0) görüntü ℝ.',
    yandan(('en büyük = d + |a|', 'en küçük = d − |a|', 'görüntü: [d − |a|, d + |a|]'), G2),
    ornek(1, 'f(x) = 7 − 4 sin 5x fonksiyonunun görüntü kümesinde kaç tam sayı vardır?',
          ['[7 − 4, 7 + 4] = [3, 11]'], '9'),
    ornek(2, 'x ∈ [π/6, π] için f(x) = 6 sin x + 1’in en büyük ve en küçük değer toplamı kaçtır?',
          ['Bu aralıkta 0 ≤ sin x ≤ 1', 'en küçük 1, en büyük 7'], '8'),
    hata('−5 cos x + 2’nin en büyüğü', '2 + (−5) = −3', '2 + |−5| = 7'))

# ================= 3. Temel grafikler =================
def dalga(f, ad):
    g = Graf(-.4, 2 * pi + .3, -1.35, 1.45, 28, 34, pay=14)
    g.egri(f, 0, 2 * pi)
    g.isaret_y(1); g.isaret_y(-1)
    for x, e in ((pi / 2, ''), (pi, ''), (3 * pi / 2, ''), (2 * pi, '')):
        g.isaret_x(x, e)
    return g


g = dalga(sin, 'sin')
g.yazi(pi, 0, 'π', '#222', 12, dx=-9, dy=16); g.yazi(2 * pi, 0, '2π', '#222', 12, dx=-3, dy=-9)
g.yazi(pi / 2, 0, 'π/2', '#222', 11, dy=16); g.yazi(3 * pi / 2, 0, '3π/2', '#222', 11, dy=-9)
Gs = g.svg()
g = dalga(cos, 'cos')
g.yazi(pi, 0, 'π', '#222', 12, dy=-9); g.yazi(2 * pi, 0, '2π', '#222', 12, dy=-9)
g.yazi(pi / 2, 0, 'π/2', '#222', 11, 'start', dx=1, dy=-9); g.yazi(3 * pi / 2, 0, '3π/2', '#222', 11, 'start', dx=2, dy=16)
Gc = g.svg()
g = Graf(-2.9, 5.5, -3.2, 3.2, 23, 15, pay=14)
u = atan(3.1)
g.egri(tan, -u, u); g.egri(tan, pi - u, pi + u)
for x, e in ((-pi / 2, '−π/2'), (pi / 2, 'π/2'), (3 * pi / 2, '3π/2')):
    g.parca((x, -3.2), (x, 3.2), GRI, 1.2, True)
g.yazi(-pi / 2, 0, '−π/2', '#222', 11, 'end', dx=-3, dy=-6)
g.yazi(pi / 2, 0, 'π/2', '#222', 11, 'start', dx=3, dy=-6)
g.yazi(3 * pi / 2, 0, '3π/2', '#222', 11, 'start', dx=3, dy=-6)
g.isaret_x(pi, ''); g.yazi(pi, 0, 'π', '#222', 12, 'start', dx=2, dy=15)
Gt = g.svg()


def kesisim(f, a, b, n=200000):
    xs = [a + (b - a) * i / n for i in range(n + 1)]
    return [(p + q) / 2 for p, q in zip(xs, xs[1:]) if f(p) * f(q) < 0]


kk = kesisim(lambda x: sin(x) - cos(x), 0, 2 * pi)
assert len(kk) == 2 and yakin(sin(kk[0]) * sin(kk[1]), -.5)
# sin x = tan x: kökler 0, π, 2π (uçlar dahil); (g = sin x·(cos x − 1) sıfırları, cos x ≠ 0)
n = 3600
assert [i * 360 // n for i in range(n + 1)
        if abs(cos(2 * pi * i / n)) > 1e-9 and abs(sin(2 * pi * i / n) - tan(2 * pi * i / n)) < 1e-9] == [0, 180, 360]
B3 = kutu(3, 'Temel Grafikler', 'Denklemin kökleri, iki grafiğin kesiştiği noktaların x değerleridir.',
    yanyana((Gs, 'y = sin x, T = 2π'), (Gc, 'y = cos x, T = 2π'), (Gt, 'y = tan x, T = π')),
    ornek(1, '[0, 2π] aralığında y = sin x ile y = tan x grafikleri kaç noktada kesişir?',
          ['sin x (cos x − 1) = 0, cos x ≠ 0', 'x = 0, π, 2π'], '3'),
    ornek(2, '[0, 2π] aralığında y = sin x ile y = cos x grafiklerinin kesiştiği noktaların ordinatları çarpımı kaçtır?',
          ['tan x = 1: x = π/4 veya 5π/4', f"y = {kesir(K(2), 2)} veya y = −{kesir(K(2), 2)}"], f"−{kesir(1, 2)}"),
    hata('y = tan x’in en büyük değeri', '1', 'Yoktur; görüntü kümesi ℝ'))

# ================= 4. Grafik okuma =================
f4 = lambda x: 3 * cos(x / 2) - 1
g = Graf(-.8, 4 * pi + .6, -4.6, 3.2, 21, 19)
g.egri(f4, 0, 4 * pi)
g.isaret_y(2); g.isaret_y(-4)
g.isaret_x(2 * pi, ''); g.isaret_x(4 * pi, '')
g.yazi(2 * pi, 0, '2π', '#222', 12, dy=-9); g.yazi(4 * pi, 0, '4π', '#222', 12, dy=18)
g.parca((0, -4), (2 * pi, -4), GRI, 1, True); g.kilavuz(2 * pi, -4)
g.kilavuz(4 * pi, 2); g.parca((0, 2), (4 * pi, 2), GRI, 1, True)
g.nokta(0, 2); g.nokta(2 * pi, -4); g.nokta(4 * pi, 2)
g.yazi(9.2, -2.9, 'y = f(x)', MAVI, 13, 'start')
G4 = g.svg()
assert periyot_mu(f4, 4 * pi) and aralik(f4, 0, 4 * pi) == (-4, 2) and yakin(f4(0), 2)
assert yakin(f4(2 * pi / 3), .5)
assert (2 - (-4)) / 2 == 3 and (2 + (-4)) / 2 == -1 and yakin(2 * pi / (4 * pi), .5)
f42 = lambda x: 3 * cos(pi / 3 * (x - 1)) + 2
assert yakin(f42(1), 5) and yakin(f42(4), -1) and periyot_mu(f42, 6) and 3 + 2 + 6 == 11
B4 = kutu(4, 'Grafik Okuma', 'M en büyük, m en küçük değer. b &gt; 0 iken orta çizgiden artarak başlıyorsa sin, tepeden başlıyorsa cos; ters yöndeyse a &lt; 0.',
    yandan((f"|a| = {kesir('M − m', 2)}", f"d = {kesir('M + m', 2)}", f"|b| = {kesir('2π', 'T')}"), G4),
    ornek(1, f"Şekildeki f(x) = a cos bx + d (b &gt; 0) grafiğine göre f({kesir('2π', 3)}) kaçtır?",
          [f"a = 3, d = −1, b = {kesir('2π', '4π')} = {kesir(1, 2)}", f"3 · cos {kesir('π', 3)} − 1"], kesir(1, 2)),
    ornek(2, 'y = a cos(bx + c) + d grafiğinin bir tepesi (1, 5), sonraki ilk çukuru (4, −1) ise |a| + d + T kaçtır?',
          ['|a| = 3, d = 2', 'T = 2 · (4 − 1) = 6'], '11'),
    hata('Çukur x = 2’de, sonraki tepe x = 7’de', 'T = 5', 'T = 10 (çukur–tepe T/2)'))


# ================= 5. Ters trigonometri =================
def cember(tur):
    r, cx, cy = 31, 80, 49
    g = [f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#b9c4f2" stroke-width="1.4"/>',
         ln(cx - r - 12, cy, cx + r + 12, cy), ln(cx, cy - r - 10, cx, cy + r + 10)]
    if tur == 'cos':
        g.append(f'<path d="M{cx+r} {cy}A{r} {r} 0 0 0 {cx-r} {cy}" fill="none" stroke="{MAVI}" stroke-width="4"/>')
        uc = [(cx + r, cy), (cx - r, cy)]
        g += [yz(cx + r + 6, cy + 17, '0', '#222', 12), yz(cx - r - 6, cy + 17, 'π', '#222', 12)]
    else:
        g.append(f'<path d="M{cx} {cy+r}A{r} {r} 0 0 0 {cx} {cy-r}" fill="none" stroke="{MAVI}" stroke-width="4"/>')
        uc = [(cx, cy - r), (cx, cy + r)]
        g += [yz(cx - 8, cy - r - 6, 'π/2', '#222', 12, 'end'), yz(cx - 8, cy + r + 15, '−π/2', '#222', 12, 'end')]
    for x, y in uc:
        g.append(f'<circle cx="{x}" cy="{y}" r="4" fill="{"#fff" if tur == "tan" else MAVI}" stroke="{MAVI}" stroke-width="1.8"/>')
    return svg(160, 98, g).replace('width="160" height="98"', 'width="140" height="86"')


t5 = ('<table class="tb"><tr><th></th><th>arcsin x</th><th>arccos x</th><th>arctan x</th></tr>'
      '<tr><th>Tanım</th><td>[−1, 1]</td><td>[−1, 1]</td><td>ℝ</td></tr>'
      '<tr><th>Görüntü</th><td><b>[−π/2, π/2]</b></td><td><b>[0, π]</b></td><td><b>(−π/2, π/2)</b></td></tr></table>')
assert yakin(asin(.5), pi / 6) and yakin(acos(.5), pi / 3) and yakin(atan(1), pi / 4) and yakin(atan(sqrt(3)), pi / 3)
h5 = [acos(i / 1000) - 2 * asin(i / 1000) for i in range(-1000, 1001)]
assert all(a > b for a, b in zip(h5, h5[1:])) and yakin(acos(.5), 2 * asin(.5))   # tek kök x = 1/2
assert -1 <= 2 * 1 - 3 and 2 * 2 - 3 <= 1 and abs(2 * .99 - 3) > 1 and abs(2 * 2.01 - 3) > 1
assert yakin(asin(sin(5 * pi / 6)), pi / 6)
assert all(yakin(asin(x) + acos(x), pi / 2) for x in (-1, -.4, 0, .7, 1))
B5 = kutu(5, 'Ters Trigonometri', 'sin, cos, tan değeri x olan açıyı görüntü kümesinden seç.',
    t5 + yanyana((cember('sin'), 'arcsin'), (cember('cos'), 'arccos'), (cember('tan'), 'arctan (uçlar yok)'))
    + formul(f"arcsin x + arccos x = {kesir('π', 2)}, x ∈ [−1, 1]")
    + '<div class="kural" style="font-size:13px;font-weight:400">arcsin ½ = π/6 · arccos ½ = π/3 · arctan 1 = π/4 · arctan √3 = π/3</div>',
    ornek(1, 'arccos x = 2 · arcsin x ise x kaçtır?',
          [f"{kesir('π', 2)} − arcsin x = 2 · arcsin x", f"arcsin x = {kesir('π', 6)}"], f"x = {kesir(1, 2)}"),
    ornek(2, 'f(x) = arcsin(2x − 3) fonksiyonunun tanım kümesi nedir?',
          ['−1 ≤ 2x − 3 ≤ 1', '2 ≤ 2x ≤ 4'], '[1, 2]'),
    hata('arcsin(sin 5π/6)', '5π/6', 'π/6'))

# ================= 6. Sinüs teoremi =================
def nokt(cx, cy, r, a):
    return cx + r * cos(rad(a)), cy - r * sin(rad(a))


cx, cy, r = 120, 76, 58
A, B, C = nokt(cx, cy, r, 105), nokt(cx, cy, r, 215), nokt(cx, cy, r, 325)
g = [f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{GRI}" stroke-width="1.4"/>',
     '<path d="M%.2f %.2fL%.2f %.2fL%.2f %.2fZ" fill="#eef1ff" stroke="%s" stroke-width="2"/>' % (*A, *B, *C, MAVI),
     ln(cx, cy, *C, TURUNCU, 2), f'<circle cx="{cx}" cy="{cy}" r="3.2" fill="{TURUNCU}"/>',
     yz(*nokt(cx, cy, r + 11, 105), 'A'), yz(B[0] - 9, B[1] + 9, 'B'), yz(C[0] + 9, C[1] + 9, 'C'),
     yz(120, B[1] + 16, 'a', egik=True), yz((A[0] + C[0]) / 2 + 8, (A[1] + C[1]) / 2, 'b', egik=True, hiza='start'),
     yz((A[0] + B[0]) / 2 - 8, (A[1] + B[1]) / 2, 'c', egik=True, hiza='end'),
     yz(cx + 16, cy + 27, 'R', TURUNCU, egik=True)]
G6 = svg(240, 152, g)
assert [B_ for B_ in range(1, 150) if yakin(sin(rad(B_)) / (5 * sqrt(2)), sin(rad(30)) / 5, 1e-9)] == [45, 135]
s6 = [6 / 10, 8 / 10, 10 / 10]                       # 6-8-10 üçgeni, R = 5
assert yakin(sum(s6), 12 / 5) and yakin(2 * 5 * sum(s6), 24)
B6 = kutu(6, 'Sinüs Teoremi', 'Bir kenarı karşısındaki açıyla biliyorsan ya da çevrel çember (R) varsa kullan.',
    yandan((f"{kesir('a', 'sin A')} = {kesir('b', 'sin B')} = {kesir('c', 'sin C')} = 2R",
            'sin A : sin B : sin C = a : b : c'), G6),
    ornek(1, f"ABC üçgeninde m(A) = 30°, a = 5 ve b = 5{K(2)} ise m(B) kaç derece olabilir?",
          [f"{kesir(5, 'sin 30°')} = {kesir('5' + K(2), 'sin B')}", f"sin B = {kesir(K(2), 2)}"], '45° veya 135°'),
    ornek(2, f"Çevrel çemberinin yarıçapı 5 olan üçgende sin A + sin B + sin C = {kesir(12, 5)} ise çevre kaçtır?",
          ['a + b + c = 2R(sin A + sin B + sin C)', f"10 · {kesir(12, 5)}"], '24'),
    hata('sin A : sin B = 2 : 3 ise', 'm(A) : m(B) = 2 : 3', 'a : b = 2 : 3'))

# ================= 7. Kosinüs teoremi =================
A, B, C = (100, 18), (24, 138), (236, 138)
g = ['<path d="M%g %gL%g %gL%g %gZ" fill="#eef1ff" stroke="%s" stroke-width="2"/>' % (*A, *B, *C, MAVI)]


def yay(O, P, Q, r, renk=TURUNCU):
    def u(X):
        dx, dy = X[0] - O[0], X[1] - O[1]
        n = sqrt(dx * dx + dy * dy)
        return O[0] + r * dx / n, O[1] + r * dy / n
    p, q = u(P), u(Q)
    s = 1 if (p[0] - O[0]) * (q[1] - O[1]) - (p[1] - O[1]) * (q[0] - O[0]) > 0 else 0
    return f'<path d="M{p[0]:.2f} {p[1]:.2f}A{r} {r} 0 0 {s} {q[0]:.2f} {q[1]:.2f}" fill="none" stroke="{renk}" stroke-width="2"/>'


g += [yay(A, B, C, 22), yz(100, 12, 'A'), yz(14, 143, 'B'), yz(246, 143, 'C'),
      yz(130, 156, 'a', egik=True), yz(177, 72, 'b', egik=True, hiza='start'), yz(52, 74, 'c', egik=True, hiza='end')]
G7 = svg(258, 162, g)
assert yakin((25 + 36 - 16) / 60, .75)
# a² = b² + c² + bc  ->  A = 120°
assert yakin(sqrt(9 + 25 - 30 * cos(rad(120))), 7) and 49 == 9 + 25 + 15
assert [c for c in range(1, 30) if 9 + c * c - 2 * 3 * c * cos(rad(60)) - 13 < 1e-9 and abs(9 + c * c - 3 * c - 13) < 1e-9] == [4]
B7 = kutu(7, 'Kosinüs Teoremi', 'İki kenar ve aradaki açıdan üçüncü kenarı, üç kenardan açıyı bulursun.',
    yandan(('a² = b² + c² − 2bc · cos A', f"cos A = {kesir('b² + c² − a²', '2bc')}"), G7)
    + '<div class="kural" style="font-size:13px;font-weight:400">A = 90° ise a² = b² + c². En büyük açı en uzun kenarın karşısındadır.<br>Paralelkenarda kısa köşegen dar açının karşısındadır.</div>',
    ornek(1, 'ABC üçgeninin kenarları arasında a² = b² + c² + bc bağıntısı varsa m(A) kaç derecedir?',
          ['−2bc · cos A = bc', f"cos A = −{kesir(1, 2)}"], '120°'),
    ornek(2, f"ABC üçgeninde a = {K(13)}, b = 3 ve m(A) = 60° ise c kaçtır?",
          ['13 = 9 + c² − 3c', '(c − 4)(c + 1) = 0, c &gt; 0'], 'c = 4'),
    hata('b, c ve m(A) = 150°', f"a² = b² + c² − {K(3)}bc", f"a² = b² + c² + {K(3)}bc"))

# ================= 8. Alan =================
A, B, C = (20, 130), (90, 30), (220, 130)
g = ['<path d="M%g %gL%g %gL%g %gZ" fill="#eef1ff" stroke="%s" stroke-width="2"/>' % (*A, *B, *C, MAVI),
     ln(90, 30, 90, 130, GRI, 1.3, True), '<path d="M90 120H100V130" fill="none" stroke="#222" stroke-width="1.1"/>',
     yay(A, C, B, 24), yz(90, 22, 'B'), yz(10, 135, 'A'), yz(230, 135, 'C'), yz(122, 148, 'b', egik=True),
     yz(46, 76, 'c', egik=True, hiza='end'), yz(98, 100, 'h', hiza='start', egik=True)]
Ga = svg(240, 154, g)
g = ['<path d="M20 130L75 40H245L190 130Z" fill="#eef1ff" stroke="%s" stroke-width="2"/>' % MAVI,
     ln(75, 40, 190, 130, GRI, 1.3, True), yay((20, 130), (190, 130), (75, 40), 24),
     yz(105, 148, 'a', egik=True), yz(40, 80, 'b', egik=True, hiza='end'), yz(52, 119, 'θ', TURUNCU, egik=True)]
Gp = svg(256, 154, g)
assert yakin(.5 * 3 * sqrt(2) * 4 * sin(rad(135)), 6)
assert yakin(.5 * 8 * 5 * sqrt(1 - (3 / 5) ** 2), 16)
B8 = kutu(8, 'Trigonometrik Alan', 'sin θ = sin(180° − θ); kenarlar sabitken alan θ = 90° iken en büyüktür.',
    formul(f"Alan(ABC) = {kesir(1, 2)} · b · c · sin A", 'Paralelkenar: a · b · sin θ')
    + yanyana((Ga, 'Yükseklik: h = c · sin A'), (Gp, 'Köşegen: iki eş üçgen')),
    ornek(1, 'm(A) = 135°, |AB| = 4 olan ABC üçgeninin alanı 6 ise |AC| kaçtır?',
          [f"6 = {kesir(1, 2)} · |AC| · 4 · {kesir(K(2), 2)}"], f"3{K(2)}"),
    ornek(2, f"ABC üçgeninde b = 8, c = 5 ve cos A = {kesir(3, 5)} ise alan kaçtır?",
          [f"sin A = {kesir(4, 5)}", f"{kesir(1, 2)} · 8 · 5 · {kesir(4, 5)}"], '16'),
    hata(f"sin θ = {kesir(1, 2)} (üçgen açısı)", 'θ = 30°', 'θ = 30° veya 150°'))

U = 'Trigonometri 2: Fonksiyonlar ve Üçgende Trigonometri'


# ---------- yeni düzen: Neden?, Sen dene, sık hata gerekçesi ----------
assert periyot_mu(lambda x: sin(4 * x), pi / 2) and periyot_mu(lambda x: tan(x / 3), 3 * pi) and periyot_mu(lambda x: cos(pi * x / 4 + 1), 8)
assert yakin(aralik(lambda x: 3 * sin(x) + 2, 0, 2 * pi)[1], 5) and yakin(aralik(lambda x: 1 - 6 * cos(2 * x), 0, 2 * pi)[0], -5)
assert (4 + 3, -4 + 3) == (7, -1) and 4 * 3 == 12
assert sum(1 for i in range(0, 361) if abs(sin(rad(i))) < 1e-9) == 3 and sum(1 for i in range(0, 361) if abs(cos(rad(i)) - 1) < 1e-9) == 2
assert yakin(asin(.5) + (pi - asin(.5)), pi)
assert (5 - 1) / 2 == 2 and (7 + -3) / 2 == 2 and 3 + 2 + 1 == 6 and periyot_mu(lambda x: 3 * sin(2 * x) + 1, pi)
assert yakin(acos(0), pi / 2) and yakin(atan(-1), -pi / 4) and yakin(cos(asin(3 / 5)), 4 / 5)
assert yakin(4 / (2 * sin(rad(30))), 4) and yakin(6 * sqrt(2) / sin(rad(45)) * sin(rad(30)), 6) and yakin(12 * sin(rad(120)), 6 * sqrt(3))
assert yakin(sqrt(9 + 64 - 48 * cos(rad(60))), 7) and yakin((9 + 25 - 49) / 30, -.5) and yakin(sqrt(16 + 36 - 48 / 4), 2 * sqrt(10))
assert yakin(.5 * 6 * 4 * sin(rad(30)), 6) and yakin(5 * 8 * sin(rad(150)), 20) and .5 * 5 * 12 == 30

EK = [
 ('sin(bx) bir turunu bx değeri 2π arttığında tamamlar; bu da x’in 2π/|b| artması demektir.',
  'Periyot bir uzunluktur, negatif olamaz; b’nin mutlak değeri alınır.',
  [('f(x) = sin 4x fonksiyonunun esas periyodu kaçtır?', kesir('π', 2)),
   (f"f(x) = tan {kesir('x', 3)} fonksiyonunun esas periyodu kaçtır?", '3π'),
   (f"f(x) = cos({kesir('πx', 4)} + 1) fonksiyonunun esas periyodu kaçtır?", '8')]),
 ('sin ve cos −1 ile 1 arasında kalır; a ile çarpmak aralığı genişletir, d eklemek aralığı kaydırır.',
  'a’nın işareti aralığı değiştirmez; mutlak değeri alınır.',
  [('f(x) = 3 sin x + 2 fonksiyonunun en büyük değeri kaçtır?', '5'),
   ('f(x) = 1 − 6 cos 2x fonksiyonunun en küçük değeri kaçtır?', '−5'),
   ('f(x) = a sin x + b (a &gt; 0) fonksiyonunun en büyük değeri 7, en küçük değeri −1 ise a · b kaçtır?', '12')]),
 ('Grafikteki her nokta (x, f(x)) biçimindedir; iki grafiğin ortak noktasında iki ifade eşit olur.',
  'x, π/2’ye yaklaştıkça tan x sınırsız büyür.',
  [('[0, 2π] aralığında y = sin x grafiği x eksenini kaç noktada keser?', '3'),
   ('[0, 2π] aralığında y = cos x grafiği ile y = 1 doğrusu kaç noktada kesişir?', '2'),
   (f"[0, 2π] aralığında y = sin x ile y = {kesir(1, 2)} grafiklerinin kesim apsisleri toplamı kaçtır?", 'π')]),
 ('Orta çizgi en büyük ile en küçük değerin tam ortasıdır; |a| bu çizgiden tepeye olan uzaklıktır.',
  'Çukurdan sonraki tepeye kadar yarım periyot vardır.',
  [('y = a sin x + d grafiğinde en büyük değer 5, en küçük değer 1 ise |a| kaçtır?', '2'),
   ('y = a cos x + d grafiğinde en büyük değer 7, en küçük değer −3 ise d kaçtır?', '2'),
   ('f(x) = a sin bx + d (a, b &gt; 0): en büyük 4, en küçük −2, periyot π ise a + b + d kaçtır?', '6')]),
 ('sin, cos ve tan aynı değeri birçok açıda alır; tersinin tek sonuç vermesi için açı belli bir aralıktan seçilir.',
  'arcsin yalnız [−π/2, π/2] aralığından açı verir.',
  [('arccos 0 kaçtır?', kesir('π', 2)),
   ('arctan(−1) kaçtır?', '−' + kesir('π', 4)),
   (f"cos(arcsin {kesir(3, 5)}) kaçtır?", kesir(4, 5))]),
 ('Aynı yayı gören çevre açılar eşittir; A açısını bir kenarı çap olan dik üçgene taşıyınca a = 2R · sin A çıkar.',
  'Sinüslerin oranı açıların değil kenarların oranını verir.',
  [('m(A) = 30° ve a = 4 olan ABC üçgeninde çevrel çemberin yarıçapı kaçtır?', '4'),
   (f"m(A) = 45°, m(B) = 30° ve a = 6{kok(2)} ise b kaçtır?", '6'),
   ('Çevrel çemberinin yarıçapı 6 ve m(C) = 120° olan üçgende c kaçtır?', '6' + kok(3))]),
 ('Yükseklik indirip iki dik üçgende Pisagor yazınca formül çıkar; −2bc · cos A, açının 90° olmamasını düzeltir.',
  'cos 150° negatiftir; eksiyle çarpılınca artı olur.',
  [('b = 3, c = 8 ve m(A) = 60° ise a kaçtır?', '7'),
   ('Kenarları 3, 5, 7 olan üçgenin en büyük açısı kaç derecedir?', '120°'),
   (f"b = 4, c = 6 ve cos A = {kesir(1, 4)} ise a kaçtır?", '2' + kok(10))]),
 ('Üçgenin alanı taban · yükseklik : 2’dir; yükseklik de c · sin A’ya eşittir.',
  'Üçgende hem 30°’nin hem 150°’nin sinüsü 1/2’dir.',
  [('b = 6, c = 4 ve m(A) = 30° ise alan kaçtır?', '6'),
   ('Kenarları 5 ve 8, bir açısı 150° olan paralelkenarın alanı kaçtır?', '20'),
   ('İki kenarı 5 ve 12 olan bir üçgenin alanı en çok kaç olur?', '30')]),
]
assert len(EK) == 8

# ---------- Sen dene şekilleri ----------
def sk_svg(w, h, *ic):
    return f'<svg class="graf" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{"".join(ic)}</svg>'


def sk_l(x1, y1, x2, y2, renk=LACIVERT, k=1.8, kesik=False):
    ek = ' stroke-dasharray="4 3"' if kesik else ''
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{renk}" stroke-width="{k}"{ek}/>'


def sk_t(x, y, m, renk=LACIVERT, boy=12, hiza='middle'):
    return (f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{hiza}" font-family="DejaVu Sans" font-size="{boy}" '
            f'font-weight="700" fill="{renk}">{m}</text>')


def sk_p(d, renk=MAVI, k=2, dolgu='none'):
    return f'<path d="{d}" fill="{dolgu}" stroke="{renk}" stroke-width="{k}" stroke-linejoin="round"/>'


def sk_nokta(x, y, renk=MAVI):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.2" fill="{renk}"/>'


def sk_uc(x, y, r, a):
    import math
    return x + r * math.cos(math.radians(a)), y - r * math.sin(math.radians(a))


def sk_yay(x, y, r, a, b, renk=TURUNCU, k=1.8):
    p, q = sk_uc(x, y, r, a), sk_uc(x, y, r, b)
    return sk_p(f'M{p[0]:.1f} {p[1]:.1f}A{r} {r} 0 {int(b - a > 180)} 0 {q[0]:.1f} {q[1]:.1f}', renk, k)


def sk_koy(i, j, metin, sekil):
    """i. sayfanın j. Sen dene sorusu: metin solda, şekil sağda; cevap değişmez."""
    cevap = EK[i - 1][2][j - 1][1]
    EK[i - 1][2][j - 1] = ('<span style="display:flex;align-items:center;justify-content:space-between;gap:8px">'
                           f'<span style="flex:1">{metin}</span>{sekil}</span>', cevap)

def dalga(f, lo, hi, by, ys, xs, b=2 * pi + .3):
    g = Graf(-.3, b, lo - .6, hi + .8, 26, by, pay=13)
    g.egri(f, 0, 2 * pi)
    for y_ in ys:
        g.parca((0, y_), (2 * pi, y_), '#9aa6dd', 1, True); g.isaret_y(y_)
    for x_, ad_ in xs:
        g.isaret_x(x_, ad_)
    return g


assert yakin(aralik(lambda x: 4 * sin(x) + 3, 0, 2 * pi)[1], 7) and yakin(aralik(lambda x: 4 * sin(x) + 3, 0, 2 * pi)[0], -1)
sk_koy(2, 3, 'Şekilde f(x) = a sin x + b (a &gt; 0) grafiği veriliyor. a · b kaçtır?',
       dalga(lambda x: 4 * sin(x) + 3, -1, 7, 11, (7, -1), ((2 * pi, '2π'),)).svg())
g = dalga(sin, -1, 1, 30, (), ((pi, 'π'), (2 * pi, '2π')))
g.parca((0, .5), (2 * pi, .5), TURUNCU, 2)
g.nokta(pi / 6, .5, TURUNCU); g.nokta(5 * pi / 6, .5, TURUNCU)
g.yazi(2 * pi, .5, 'y = 1/2', TURUNCU, 11, 'end', dy=-6)
sk_koy(3, 3, 'Şekildeki y = sin x grafiği ile doğrunun [0, 2π] aralığındaki kesim apsisleri toplamı kaçtır?', g.svg())
sk_koy(4, 1, 'Şekilde y = a sin x + d grafiği veriliyor. |a| kaçtır?',
       dalga(lambda x: 2 * sin(x) + 3, 0, 5, 14, (5, 1), ((2 * pi, '2π'),)).svg())
sk_koy(4, 3, 'Şekilde f(x) = a sin bx + d (a, b &gt; 0) grafiği veriliyor. a + b + d kaçtır?',
       dalga(lambda x: 3 * sin(2 * x) + 1, -2, 4, 14, (4, -2), ((pi, 'π'), (2 * pi, '2π'))).svg())

c_ = (62, 58)
A_, B_, C_ = sk_uc(*c_, 48, 100), sk_uc(*c_, 48, 240), sk_uc(*c_, 48, 300)
sk_koy(6, 1, 'Şekilde m(A) = 30° ve |BC| = 4 ise çevrel çemberin yarıçapı R kaçtır?', sk_svg(124, 116,
       f'<circle cx="62" cy="58" r="48" fill="none" stroke="#9aa6dd" stroke-width="1.5"/>',
       sk_p(f'M{A_[0]:.1f} {A_[1]:.1f}L{B_[0]:.1f} {B_[1]:.1f}L{C_[0]:.1f} {C_[1]:.1f}Z'),
       sk_t(A_[0], A_[1] - 2, 'A'), sk_t(B_[0] - 9, B_[1] + 8, 'B'), sk_t(C_[0] + 9, C_[1] + 8, 'C'),
       sk_t(58, 37, '30°', TURUNCU, 11), sk_t(62, 114, '4')))
sk_koy(7, 1, 'Şekildeki ABC üçgeninde a kaçtır?', sk_svg(176, 94,
       sk_p('M18 76L162 76L45 29.2Z', MAVI, 2, '#eef1ff'), sk_yay(18, 76, 16, 0, 60), sk_t(44, 69, '60°', TURUNCU),
       sk_t(9, 82, 'A'), sk_t(171, 82, 'B'), sk_t(45, 22, 'C'), sk_t(90, 90, 'c = 8'), sk_t(18, 48, 'b = 3'), sk_t(110, 46, 'a = ?')))
sk_koy(8, 2, 'Şekildeki paralelkenarın alanı kaçtır?', sk_svg(176, 84,
       sk_p('M62 66L158 66L106 36L10 36Z', MAVI, 2, '#eef1ff'),
       sk_yay(62, 66, 16, 0, 150), sk_t(66, 45, '150°', TURUNCU, 11), sk_t(110, 80, '8'), sk_t(26, 62, '5')))

KONU = U
yaz_ozet(D, PID, KONU,
    ['Periyot', 'En büyük–en küçük değer', 'Grafikler', 'Ters trigonometri', 'Sinüs ve kosinüs teoremleri', 'Alan'],
    [sayfa(b, e) for b, e in zip([B1, B2, B3, B4, B5, B6, B7, B8], EK)], sinav='AYT')

# uzun konu adı başlık kutusuna sığsın: eski özetin başlık biçimi korunur
_yol = os.path.join(D, 'konu-ozeti.html')
_h = open(_yol, encoding='utf-8').read()
_eski = f'<br>{KONU} – Konu Özeti</h1>'
assert _eski in _h
open(_yol, 'w', encoding='utf-8').write(_h.replace(_eski, '<br>' + f'<span style="display:block;font-size:16.5px;line-height:21px">{U} – Konu Özeti</span>' + '</h1>'))
