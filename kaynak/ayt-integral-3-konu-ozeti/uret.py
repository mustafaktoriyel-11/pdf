"""AYT İntegral 3 konu özeti (mavi tema, 8 kutu, 4 sayfa). Kullanım: python3 uret.py  ->  konu-ozeti.html"""
import os, sys
from math import pi, sqrt
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.dont_write_bytecode = True
from ayt_ozet import *

PID = 'ayt-integral-3-konu-ozeti'
PEMBE, ACIK = '#fbd0d0', '#d3daf9'


def I(f, a, b, n=2000):
    """sayısal belirli integral (Simpson)."""
    h = (b - a) / n
    return h / 3 * (f(a) + f(b) + sum((4 if i % 2 else 2) * f(a + i * h) for i in range(1, n)))


def integ(a, b):
    return ('<span style="display:inline-flex;align-items:center;vertical-align:middle">'
            '<span style="font-family:\'DejaVu Serif\';font-weight:400;font-size:1.65em;line-height:1">∫</span>'
            '<span style="display:inline-flex;flex-direction:column;justify-content:space-between;font-size:.62em;'
            f'line-height:1.15;height:2.9em;text-align:left"><span>{b}</span><span>{a}</span></span></span>')


def boya(g, f, alt, a, b, renk, n=80):
    """f ile alt arasını boyar (eksenlerin altında kalır)."""
    xs = [a + (b - a) * i / n for i in range(n + 1)]
    p = [(x, f(x)) for x in xs] + [(x, alt(x)) for x in reversed(xs)]
    g.g.insert(0, '<path d="M' + 'L'.join(f'{g.X(x)} {g.Y(y)}' for x, y in p) + f'Z" fill="{renk}"/>')


def boya_y(g, sol, sag, c, d, renk, n=80):
    ys = [c + (d - c) * i / n for i in range(n + 1)]
    p = [(sag(y), y) for y in ys] + [(sol(y), y) for y in reversed(ys)]
    g.g.insert(0, '<path d="M' + 'L'.join(f'{g.X(x)} {g.Y(y)}' for x, y in p) + f'Z" fill="{renk}"/>')


def adlar(svg, x='x', y='y'):
    return svg.replace('>x</text>', f'>{x}</text>').replace('>y</text>', f'>{y}</text>')


sifir = lambda x: 0

# ================= 1. Eğri ile x ekseni =================
f = lambda x: .3 * (x - 1) * (x - 3.5) * (x - 6)
g = Graf(-.6, 7, -2.4, 3.1, 40, 18)
boya(g, f, sifir, 1, 3.5, ACIK); boya(g, f, sifir, 3.5, 6, PEMBE)
g.egri(f, .55, 6.4)
for x, ad, ust in ((1, 'a', False), (3.5, 'c', False), (6, 'b', False)):
    g.nokta(x, 0)
g.yazi(1, 0, 'a', '#222', 13, 'end', dx=-6, dy=-8)
g.yazi(3.5, 0, 'c', '#222', 13, 'start', dx=6, dy=-8)
g.yazi(6, 0, 'b', '#222', 13, 'end', dx=-8, dy=-8)
g.yazi(2.1, .75, 'A₁', LACIVERT, 14)
g.yazi(4.9, -.85, 'A₂', KIRMIZI, 14)
g.yazi(2.5, 2.7, 'y = f(x)', MAVI, 13, 'start')
G1 = g.svg()

assert 4 + 3 * 2 == 10 and (10 - 4) / 2 == 3
assert yakin(I(lambda x: x * x - 3, 0, 3), 0) and 0 < sqrt(3) < 3
B1 = kutu(1, 'Eğri ile x Ekseni Arası', 'Kökleri bul, her aralığı ayrı hesapla; eksenin altındaki sonucu pozitife çevir.',
    yandan((f"Alan = {integ('a', 'b')} |f(x)| dx", f"{integ('a', 'b')} f(x) dx = A₁ − A₂", 'Alan = A₁ + A₂'), G1),
    ornek(1, f"{integ(0, 5)} f(x) dx = 4 ve grafik ile x ekseni arasında [0,&nbsp;5] aralığında kalan toplam alan 10 ise eksenin altındaki alan kaçtır?",
          ['Üst + alt = 10, üst − alt = 4', '2 · alt = 6'], '3'),
    ornek(2, 'y = x² − a eğrisinin [0, 3] aralığında x ekseninin altında ve üstünde kalan alanları eşit ise a kaçtır?',
          [f"Eşit alanlar götürür: {integ(0, 3)} (x² − a) dx = 0", '9 − 3a = 0'], 'a = 3'),
    hata('Kökü geçen aralık', 'Tek integral = alan', 'Kökten böl, mutlak al'))

# ================= 2. İki eğri arası =================
p = lambda x: (x - 2.5) ** 2 + .6

d = lambda x: .5 * x + 2.1
r = sorted(((5.5 - s * sqrt(5.5 ** 2 - 4 * 4.75)) / 2 for s in (1, -1)))
x1, x2 = r
assert yakin(p(x1), d(x1)) and yakin(p(x2), d(x2)) and yakin(I(lambda x: d(x) - p(x), x1, x2), (x2 - x1) ** 3 / 6)
g = Graf(-.6, 6, -.6, 5.9, 40, 18)
boya(g, d, p, x1, x2, ACIK)
g.egri(p, .25, 4.75); g.egri(d, .1, 5.3, TURUNCU)
for x, ad in ((x1, 'x₁'), (x2, 'x₂')):
    g.kilavuz(x, p(x)); g.isaret_x(round(x, 3), ad); g.nokta(x, p(x))
g.yazi(5.3, d(5.3), 'üst', TURUNCU, 13, 'start', dx=4, dy=8)
g.yazi(4.75, p(4.75), 'alt', MAVI, 13, 'start', dx=6, dy=0)
g.yazi(2.5, 2.1, 'A', LACIVERT, 15)
G2 = g.svg()

assert 12 - 5 == 7
assert yakin(I(lambda x: 2 * (x - 1) * (4 - x), 1, 4), 9) and 2 * 3 ** 3 / 6 == 9
B2 = kutu(2, 'İki Eğri Arası Alan', 'Kesişimleri bul, üstten altı çıkar; üstteki değişirse oradan böl.',
    yandan((f"A = {integ('x₁', 'x₂')} (üst − alt) dx", f"<span style=\"display:flex;flex-direction:column;align-items:center;font-size:14px\"><span>Parabol–doğru (a: x² katsayısı)</span><span>A = {kesir('|a| · (x₂ − x₁)³', 6)}</span></span>"), G2),
    ornek(1, f"f ve g grafikleri x = 1 ve x = 4’te kesişiyor, arada f üstte. Aradaki alan 7, {integ(1, 4)} g(x) dx = 5 ise {integ(1, 4)} f(x) dx kaçtır?",
          [f"7 = {integ(1, 4)} f(x) dx − 5"], '12'),
    ornek(2, 'x²’li teriminin katsayısı −2 olan bir parabol, bir doğruyu x = 1 ve x = 4’te kesiyor. Arada kalan alan kaçtır?',
          [f"A = {kesir('|−2| · (4 − 1)³', 6)}"], '9'),
    hata('Üstteki eğri hangisi?', 'Alt − üst: alan negatif', 'Üst − alt: alan pozitif'))

# ================= 3. Parametreli alan =================
for a in (1.7, 3):
    assert yakin(I(lambda x: a * x - x * x, 0, a), a ** 3 / 6)
for k in (.5, 3):
    assert yakin(I(lambda x: 4 - k * x * x, -2 / sqrt(k), 2 / sqrt(k)), 32 / (3 * sqrt(k)))
a = 3.2
h_ = lambda x: x * (x - a)
g = Graf(-.8, 4.2, -3.1, 2.4, 40, 26)
boya(g, sifir, h_, 0, a, ACIK); g.egri(h_, -.6, 3.8)
g.nokta(0, 0); g.nokta(a, 0); g.yazi(a, 0, 'a', '#222', 13, 'start', dx=6, dy=16)
g.yazi(1.1, -1.05, f'A', LACIVERT, 15)
Ga = g.svg()
k_ = lambda x: 1.1 * x * x
e = 2 / sqrt(1.1)
g = Graf(-2.8, 3.6, -.7, 5.4, 36, 22)
boya(g, lambda x: 4, k_, -e, e, ACIK); g.egri(k_, -2.1, 2.1)
g.parca((-2.6, 4), (3.5, 4), TURUNCU, 2)
g.nokta(-e, 4); g.nokta(e, 4)
g.yazi(0, 4, '4', '#222', 12, 'end', dx=-7, dy=-7)
g.yazi(3.55, 4, 'y = 4', TURUNCU, 12, 'end', dy=-8)
g.yazi(-.65, 2.7, 'A', LACIVERT, 15)
Gk = g.svg()

assert yakin(I(lambda x: x * x + 4, 0, 3), 21)
L, R = I(lambda x: 3 * x * x, 0, 1), I(lambda x: 3 * x * x, 1, 2)
assert yakin(R, 7 * L)
B3 = kutu(3, 'Parametreli Alan Soruları', 'Sınırları harfe bağlı bul, alanı yaz, verilen sayıya eşitle.',
    yanyana((Ga, f"y = x² − ax ile x ekseni (a &gt; 0):&nbsp; A = {kesir('a³', 6)}"),
            (Gk, f"y = kx² ile y = 4 (k &gt; 0):&nbsp; A = {kesir('32', '3' + kok('k'))}")),
    ornek(1, 'k &gt; 0 olmak üzere y = x² + k, x = 0, x = 3 ve x ekseni arasındaki alan 21 ise k kaçtır?',
          [f"{integ(0, 3)} (x² + k) dx = 9 + 3k", '9 + 3k = 21'], 'k = 4'),
    ornek(2, f"0 &lt; a &lt; 2 olmak üzere x = a doğrusu, y = 3x², x = 2 ve x ekseni arasındaki bölgeyi ikiye ayırıyor. Sağ parça solun 7 katı ise a kaçtır?",
          ['Tüm alan 8, sol parça a³', '8 = a³ + 7a³'], 'a = 1'),
    hata('a &gt; 0 şartı, a² = 4', 'a = ±2', 'a = 2'))

# ================= 4. y eksenine göre =================
sq = lambda y: y * y
dg = lambda y: y + 2
g = Graf(-.9, 5.6, -1.8, 2.8, 50, 36)
boya_y(g, sq, dg, -1, 2, ACIK)
pts = [-1.5 + 3.8 * i / 100 for i in range(101)]
g.g.append('<path d="M' + 'L'.join(f'{g.X(y*y)} {g.Y(y)}' for y in pts) + f'" fill="none" stroke="{MAVI}" stroke-width="2.4"/>')
g.parca((.4, -1.6), (4.5, 2.5), TURUNCU)
for y, ad in ((-1, 'c'), (2, 'd')):
    g.cizgi_px(g.X(0), g.Y(y), g.X(y * y), g.Y(y), GRI, 1, True); g.nokta(y * y, y)
    g.isaret_y(y, ad)
g.parca((.64, .8), (2.8, .8), LACIVERT, 5)
g.yazi(1.55, .8, 'sağ − sol', LACIVERT, 12, dy=19)
g.yazi(4.5, 2.5, 'sağ', TURUNCU, 13, 'start', dx=6, dy=4)
g.yazi(2.9, -1.55, 'sol: x = g(y)', MAVI, 12, 'start', dy=0)
Gy = g.svg()

assert yakin(I(lambda y: y * y + 1, 0, 3), 12)
assert yakin(I(lambda x: 8 - x ** 3, 0, 2), 12)
B4 = kutu(4, 'y Eksenine Göre Alan', 'Yatay şerit kullan: x’i y cinsinden yaz, sınırları y ekseninden oku.',
    yandan((f"A = {integ('c', 'd')} (sağ − sol) dy",), Gy),
    ornek(1, 'x = y² + 1 eğrisi, y ekseni, y = 0 ve y = 3 doğruları arasındaki alan kaçtır?',
          [f"{integ(0, 3)} (y² + 1) dy = 9 + 3"], '12'),
    ornek(2, 'y = x³ eğrisi, y = 8 doğrusu ve y ekseni arasındaki alan kaçtır?',
          [f"x = {kok('y', 3)}, {integ(0, 8)} y<sup>1/3</sup> dy", f"= {kesir(3, 4)} · 8<sup>4/3</sup>"], '12'),
    hata(f"y = x³, y ekseni, 0 ≤ y ≤ 8", f"{integ(0, 2)} {kok('y', 3)} dy", f"{integ(0, 8)} {kok('y', 3)} dy"))

# ================= 5. Teğet ve parçalı bölgeler =================
q = lambda x: x * x / 3
x0 = 3.6
t = lambda x: q(x0) + 2 * x0 / 3 * (x - x0)
assert yakin(turev(q, x0), 2 * x0 / 3)
g = Graf(-.6, 5, -.8, 6, 40, 21)
boya(g, q, sifir, 0, x0 / 2, ACIK); boya(g, q, t, x0 / 2, x0, ACIK)
g.egri(q, 0, 4.15); g.egri(t, x0 / 2 - .15, 4.3, TURUNCU)
g.kilavuz(x0, q(x0)); g.isaret_x(x0, 'x₀'); g.nokta(x0, q(x0))
g.yazi(2.2, q(2.2), 'f', MAVI, 14, 'end', dx=-6, dy=-6, egik=True)
g.yazi(3.9, t(3.9), 'teğet', TURUNCU, 12, 'start', dx=10, dy=8)
Gt = g.svg()

assert yakin(I(lambda x: x * x, 0, 3) - (3 - 1.5) * 9 / 2, 9 / 4)
assert yakin(turev(lambda x: x * x, 3), 6) and 6 * 1.5 - 9 == 0
assert yakin(I(lambda x: 2 * x - x / 2, 0, 2) + I(lambda x: 6 - x - x / 2, 2, 4), 6)
assert 2 * 2 == 6 - 2 and 4 / 2 == 6 - 4
B5 = kutu(5, 'Teğet ve Bileşik Bölgeler', 'Üst ya da alt çizgi değişirse bölgeyi oradan parçala veya büyükten küçüğü çıkar.',
    yandan(('Teğet:<br>y − f(x₀) = f′(x₀) · (x − x₀)', 'Alan = büyük − çıkan'), Gt),
    ornek(1, 'y = x² parabolü, x = 3 noktasındaki teğeti ve x ekseni arasındaki alan kaçtır?',
          [f"Teğet: y = 6x − 9, ekseni {kesir(3, 2)}’de keser.", f"9 − {kesir(27, 4)} (eğri altı − üçgen)"], kesir(9, 4)),
    ornek(2, f"y = 2x, y = {kesir('x', 2)} ve y = 6 − x doğruları arasındaki alan kaçtır?",
          [f"Üst çizgi x = 2’de değişir.", f"{integ(0, 2)} {kesir('3x', 2)} dx + {integ(2, 4)} (6 − {kesir('3x', 2)}) dx = 3 + 3"], '6'),
    hata('y = x², x₀ = 3 teğeti', 'y − 9 = 2x(x − 3)', 'y − 9 = 6(x − 3)'))

# ================= 6. Geometrik yorum =================
g = Graf(-3.3, 3.5, -.8, 3.6, 31)
yc = lambda x: sqrt(max(0, 9 - x * x))
boya(g, yc, sifir, -3, 3, ACIK, 300); g.egri(yc, -3, 3, n=400)
g.isaret_x(-3, '−r'); g.isaret_x(3, 'r')
g.yazi(1.2, 1.1, 'πr²/2', LACIVERT, 14)
Gc = g.svg()
ff = lambda x: 2 - x if x >= 1 else x + 0
P = [(0, 0), (1, 2), (3, 2), (4, 0), (5, -2), (6, 0)]
g = Graf(-.6, 6.7, -2.5, 2.9, 32, 24)
for (u, v), renk in ((((0, 4), ACIK), ((4, 6), PEMBE))):
    seg = [z for z in P if u <= z[0] <= v]
    g.g.insert(0, '<path d="M' + 'L'.join(f'{g.X(a_)} {g.Y(b_)}' for a_, b_ in seg) + f'Z" fill="{renk}"/>')
for u, v in zip(P, P[1:]):
    g.parca(u, v)
g.yazi(2, .8, '+ yamuk', LACIVERT, 12)
g.yazi(5, -.8, '−', KIRMIZI, 17)
g.yazi(5, -2, 'üçgen', KIRMIZI, 12, dy=17)
Gs = g.svg()

assert yakin(I(lambda x: 3 + sqrt(max(0, 4 - x * x)), -2, 2, 200000), 12 + 2 * pi, 1e-3)
assert yakin(I(lambda x: abs(x - 2), 0, 2) + I(lambda x: abs(x - 2), 2, 5), 13 / 2)
B6 = kutu(6, 'Geometrik Yorum', 'Grafik tanıdık bir şekilse alan formülü kullan: üstü +, altı − yaz.',
    formul(f"{integ('−r', 'r')} {kok('r² − x²')} dx = {kesir('πr²', 2)} &nbsp;(r &gt; 0)")
    + yanyana((Gc, 'Üst yarım çember'), (Gs, 'İntegral: üst − alt &nbsp;|&nbsp; Alan: üst + alt')),
    ornek(1, f"{integ(-2, 2)} (3 + {kok('4 − x²')}) dx kaçtır?",
          ['Dikdörtgen: 4 · 3 = 12', 'Üstünde r = 2 yarım daire: 2π'], '12 + 2π'),
    ornek(2, f"{integ(0, 5)} |x − 2| dx kaçtır?",
          [f"İki üçgen: {kesir('2 · 2', 2)} + {kesir('3 · 3', 2)}"], kesir(13, 2)),
    hata('Üstte 5 br², altta 2 br²', 'İntegral = 7', 'İntegral = 3, alan = 7'))

# ================= 7. Yer değiştirme ve yol =================
v = lambda t: 2.4 - .6 * t
g = Graf(-.6, 7, -2.2, 3, 34, 26)
boya(g, v, sifir, 0, 4, ACIK); boya(g, v, sifir, 4, 6.4, PEMBE)
g.egri(v, 0, 6.4)
g.nokta(4, 0); g.yazi(4, 0, 'v = 0', '#222', 12, 'end', dx=-3, dy=17)
g.yazi(1.1, .6, 'ileri +', LACIVERT, 12)
g.yazi(5.2, 0, 'geri −', KIRMIZI, 12, dy=-10)
G7 = adlar(g.svg(), 't', 'v')
v1 = lambda t: 2.4
v2 = lambda t: .6 * t
g = Graf(-.6, 6.4, -.6, 4.4, 34, 26)
boya(g, v1, v2, 0, 4, ACIK)
g.parca((0, 2.4), (5.6, 2.4), TURUNCU); g.egri(v2, 0, 5.8)
g.kilavuz(4, 2.4); g.isaret_x(4, 't₀'); g.nokta(4, 2.4)
g.yazi(5.5, 2.4, 'v₁', TURUNCU, 14, dy=18)
g.yazi(5.8, v2(5.8), 'v₂', MAVI, 14, 'start', dx=6, dy=2)
G8 = adlar(g.svg(), 't', 'v')

assert yakin(I(lambda t: 8 - 2 * t, 0, 8), 0) and yakin(I(lambda t: abs(8 - 2 * t), 0, 8), 32)
assert yakin(I(lambda t: 6, 0, 4) + I(lambda t: 2 * t, 0, 4), 40)
B7 = kutu(7, 'Yer Değiştirme ve Yol', 'Hızın integrali yer değiştirmedir; yol için v = 0 anlarından böl.',
    formul(f"Yer değiştirme = {integ('a', 'b')} v dt", f"Toplam yol = {integ('a', 'b')} |v| dt")
    + yanyana((G7, 'Geri gidiş yola eklenir'), (G8, f"Aynı yerden, aynı yöne: ara = {integ(0, 'T')} (v₁ − v₂) dt<br>Yetişene dek en çok v₁ = v₂ iken (t₀)")),
    ornek(1, 'v(t) = 8 − 2t (m/sn) hızıyla yola çıkan cisim, başlangıç noktasına döndüğünde toplam kaç m yol almıştır?',
          ['8t − t² = 0, t = 8', 'v = 0 anı t = 4: 16 m gidiş, 16 m dönüş'], '32 m'),
    ornek(2, 'Aralarında 40 m olan iki robot aynı anda birbirine doğru v₁ = 6 ve v₂ = 2t (m/sn) hızlarıyla yürüyor. Kaç saniye sonra karşılaşırlar?',
          ['Yolların toplamı: 6t + t² = 40, t &gt; 0'], '4 sn'),
    hata('8 m ileri, 3 m geri', 'Alınan yol 5 m', 'Yol 11 m, yer değiştirme 5 m'))

# ================= 8. Birikim ve ekonomi =================
gir = lambda t: 3.2
cik = lambda t: .8 * t
g = Graf(-1.1, 7, -.8, 5.9, 40, 22)
boya(g, gir, cik, 0, 4, ACIK); boya(g, cik, gir, 4, 6, PEMBE)
g.parca((0, 3.2), (6.4, 3.2), TURUNCU); g.egri(cik, 0, 6)
g.kilavuz(4, 3.2); g.isaret_x(4, 't₀'); g.nokta(4, 3.2)
g.yazi(6.4, 3.2, 'giriş', TURUNCU, 12, 'start', dx=5, dy=5)
g.yazi(6, cik(6), 'çıkış', MAVI, 12, 'start', dx=6, dy=2)
g.yazi(1.1, 2.3, 'artar', LACIVERT, 12)
g.yazi(5, 3.2, 'azalır', KIRMIZI, 12, dy=17)
G9 = adlar(g.svg(), 't', 'hız').replace('>hız</text>', ' dx="9">hız</text>')

assert yakin(I(lambda t: 4 * t, 0, 6), 72)
assert yakin(300 + I(lambda x: 2 * x + 10, 0, 20), 900)
B8 = kutu(8, 'Birikim ve Ekonomi', 'Değişim hızının integrali değişimi verir; başlangıç miktarını ekle.',
    yandan((f"Son = ilk + {integ('a', 'b')} (giriş − çıkış) dt", f"Kâr değişimi = {integ('a', 'b')} (R′ − C′) dx",
            '<span style="font-size:13px">En büyük kâr: R′ = C′<br>(önce R′ &gt; C′, sonra R′ &lt; C′)</span>'), G9),
    ornek(1, '72 litre su dolu bir depo 4t L/dk hızla boşaltılıyor. Depo kaç dakikada boşalır?',
          [f"{integ(0, 'T')} 4t dt = 2T²", '2T² = 72'], '6 dk'),
    ornek(2, 'Marjinal maliyet C′(x) = 2x + 10 TL, sabit maliyet 300 TL ise 20 ürünün toplam maliyeti kaç TL’dir?',
          [f"300 + {integ(0, 20)} (2x + 10) dx", '= 300 + 600'], '900 TL'),
    hata('İlk 10 L, net artış 16 L', 'Son miktar 16 L', 'Son miktar 26 L'))

yaz(D, PID, 'İntegral 3', 'İntegral 3 – Konu Özeti',
    ['Eğri–eksen alanı', 'İki eğri arası', 'Parametreli alan', 'y eksenine göre', 'Teğet ve bileşik bölge',
     'Geometrik yorum', 'Yer değiştirme ve yol', 'Birikim'],
    '', 'İNTEGRAL 3', [[B1, B2], [B3, B4], [B5, B6], [B7, B8]])
