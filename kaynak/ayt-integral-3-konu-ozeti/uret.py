"""AYT İntegral 3 konu özeti (mavi tema, 8 konu, konu başına 2 sayfa). Kullanım: python3 uret.py  ->  konu-ozeti.html"""
import os, sys
from math import pi, sqrt
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.dont_write_bytecode = True
from ayt_ozet import *
from ozet_yeni import denemeler, sik_hata


# 2 sayfalık düzen: kutu ve hata parça olarak tutulur
def kutu(*p):
    return p


def hata(durum, yanlis, dogru):
    return (durum, yanlis, dogru)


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
    yandan((f"A = {integ('x₁', 'x₂')} (üst − alt) dx",), G2),
    ornek(1, f"f ve g grafikleri x = 1 ve x = 4’te kesişiyor, arada f üstte. Aradaki alan 7, {integ(1, 4)} g(x) dx = 5 ise {integ(1, 4)} f(x) dx kaçtır?",
          [f"7 = {integ(1, 4)} f(x) dx − 5"], '12'),
    ornek(2, 'y = x² parabolü ile y = 2x + 3 doğrusu arasında kalan alan kaçtır?',
          ['Kesişim: x = −1 ve x = 3', f"{integ(-1, 3)} (2x + 3 − x²) dx"], kesir(32, 3)),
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
    yanyana((Ga, f"y = x² − ax ile x ekseni (a &gt; 0)"),
            (Gk, f"y = kx² ile y = 4 (k &gt; 0)")),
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


# ================= 2 sayfalık düzen =================
def adim(no, metin):
    return (f'<div style="display:flex;gap:8px;align-items:baseline;text-align:left"><b style="background:{MAVI};color:#fff;border-radius:50%;width:19px;height:19px;'
            f'display:inline-block;text-align:center;line-height:19px;font-size:12px;flex:none">{no}</b><span>{metin}</span></div>')


def adimlar(*m):
    return '<div style="display:flex;flex-direction:column;gap:5px">' + ''.join(adim(i, x) for i, x in enumerate(m, 1)) + '</div>'


def kart(baslik, ic, alt=''):
    return ('<div style="display:flex;flex-direction:column;align-items:center;justify-content:space-between;border:1px solid var(--kenar);border-radius:8px;background:#fff;padding:4px 6px;gap:2px;text-align:center">'
            f'<b style="font-size:13px;color:var(--lacivert)">{baslik}</b>{ic}<span style="font-size:12.5px">{alt}</span></div>')


def izgara(n, *k):
    return f'<div style="display:grid;grid-template-columns:repeat({n},auto);gap:8px;justify-content:center;align-self:stretch">' + ''.join(k) + '</div>'


def ayt(baslik, soru, adimlari, sekil=''):
    return ('<div style="border-top:1px solid var(--kenar);padding:5px 12px;display:flex;flex-direction:column;gap:4px">'
            f'<b class="et">AYT tipi örnek: {baslik}</b><div style="display:flex;align-items:center;gap:10px">'
            f'<div style="flex:1;display:flex;flex-direction:column;gap:5px"><div>{soru}</div>{adimlar(*adimlari)}</div>{sekil}</div></div>')


def mantik_sayfa(i, parca, ic, ust=None):
    no, ad, kural, u = parca[:4]
    return (f'<div class="kutu"><div class="bas">{no}. {ad}: Mantığı</div><div class="ic" style="padding:6px 12px;gap:8px;justify-content:space-evenly;align-items:center">'
            f'<div class="kural">{kural}</div>{u if ust is None else ust}{ic}'
            f'<div class="kural" style="font-size:13px;font-weight:400;color:#222"><b style="color:var(--mavi)">Neden?</b> {EK[i][0]}</div></div></div>')


def soru_sayfa(i, parca, ornek_ayt, grafik=''):
    no, ad, kural, ust, o1, o2, (durum, yanlis, dogru) = parca
    _, gerekce, sorular = EK[i]
    cizgi = '' if grafik else ' style="border-top:0"'
    return (f'<div class="kutu"><div class="bas">{no}. {ad}: Sorular</div><div class="ic">{grafik}<div class="iki"{cizgi}>{o1}{o2}</div>'
            f'{ornek_ayt}{denemeler(*sorular)}{sik_hata(durum, gerekce, yanlis, dogru)}</div></div>')


def not_(m):
    return f'<div class="kural" style="font-size:13px">{m}</div>'


def ciz(x0, x1, y0, y1, bx, by, egriler=(), dogrular=(), noktalar=(), x_=(), y_=(), yazilar=(), pay=14):
    g = Graf(x0, x1, y0, y1, bx, by, pay=pay)
    for f, a, b, renk in egriler:
        g.egri(f, a, b, renk, 2.6, n=200)
    for p, q, renk in dogrular:
        g.parca(p, q, renk, 2.2)
    for x in x_:
        g.isaret_x(x)
    for y in y_:
        g.isaret_y(y)
    for x, y, renk in noktalar:
        g.nokta(x, y, renk)
    for x, y, m, renk, hiza, dx, dy in yazilar:
        g.yazi(x, y, m, renk, 13, hiza, dx=dx, dy=dy)
    g.w += 8
    return g.svg()


def sek(x0, x1, bx, yuk, egriler=(), boyalar=(), dogrular=(), noktalar=(), x_=(), y_=(), yazilar=(), ad_x='x', ad_y='y', dikme=()):
    """y aralığı veriden hesaplanan grafik: yuk = piksel yüksekliği."""
    ys = [0]
    for f, a, b, _ in egriler:
        ys += [f(a + (b - a) * i / 200) for i in range(201)]
    ys += [p[1] for d in dogrular for p in d[:2]] + [n[1] for n in noktalar]
    lo, hi = min(ys), max(ys)
    pay_y = (hi - lo) * .1
    lo, hi = lo - pay_y, hi + pay_y
    g = Graf(x0, x1, lo, hi, bx, yuk / (hi - lo), pay=14)
    for f, alt, a, b, renk in boyalar:
        xs = [a + (b - a) * i / 120 for i in range(121)]
        p = [(x, f(x)) for x in xs] + [(x, alt(x)) for x in reversed(xs)]
        g.g.insert(0, '<path d="M' + 'L'.join(f'{g.X(x)} {g.Y(y)}' for x, y in p) + f'Z" fill="{renk}"/>')
    for x in dikme:
        g.cizgi_px(g.X(x), g.Y(lo), g.X(x), g.Y(hi), GRI, 1, True)
    for f, a, b, renk in egriler:
        g.egri(f, a, b, renk, 2.6, n=200)
    for p, q, renk in dogrular:
        g.parca(p, q, renk, 2.4)
    for x in x_:
        g.isaret_x(x)
    for y in y_:
        g.isaret_y(y)
    for x, y, renk in noktalar:
        g.nokta(x, y, renk)
    for x, y, m, renk, hiza, dx, dy in yazilar:
        g.yazi(x, y, m, renk, 13, hiza, dx=dx, dy=dy)
    g.w += 14
    return g.svg().replace('>x</text>', f'>{ad_x}</text>').replace('>y</text>', f' dx="3">{ad_y}</text>')


def tablo_(*satirlar):
    return '<table class="tb" style="font-size:13px">' + ''.join('<tr>' + f'<th>{r[0]}</th>' + ''.join(f'<td style="height:26px">{v}</td>' for v in r[1:]) + '</tr>' for r in satirlar) + '</table>'


def sayi(v, n=2):
    return f'{v:.{n}f}'.rstrip('0').rstrip('.').replace('-', '−').replace('.', ',')


def sifir(x):
    return 0


ACIKM, PEMBEM, SARIM = '#d3daf9', '#fbd0d0', '#ffe2c2'


def sayim(f, a, b, n=4000):
    h = (b - a) / n
    return h / 3 * (f(a) + f(b) + sum((4 if i % 2 else 2) * f(a + i * h) for i in range(1, n)))


def bitir(ad_, altlar, bolum, mantik, ayt_, grafik=None):
    sayfalar = []
    for i in range(8):
        sayfalar += [mantik[i], soru_sayfa(i, KUTULAR[i], ayt_[i], (grafik or {}).get(i, ''))]
    yaz(D, PID, ad_, f'{ad_} – Konu Özeti', altlar, '', bolum, [[s] for s in sayfalar])

def _sq(q, svg):
    return q + '<div style="margin-top:3px">' + svg + '</div>'
N = I
assert yakin(N(lambda x: abs(x*x-4), -2, 2), 32/3) and yakin(N(lambda x: abs(x-1), 0, 3, 6000), 2.5) and yakin(N(lambda x: abs(x*x-2*x), 0, 3, 6000), 8/3)
assert yakin(N(lambda x: x-x*x, 0, 1), 1/6) and yakin(N(lambda x: 2*x-x*x, 0, 2), 4/3) and yakin(N(lambda x: x+2-x*x, -1, 2), 9/2)
assert yakin(N(lambda x: 3*x*x, 0, 3), 27) and yakin(N(lambda x: x, 0, 4), 8) and yakin(N(lambda x: 6*x-x*x, 0, 6), 36)
assert yakin(N(lambda y: y*y, 0, 3), 9) and yakin(N(lambda y: y+1, 0, 2), 4) and yakin(N(lambda y: 4*y-y*y, 0, 4), 32/3)
assert yakin(N(lambda x: (x-1)**2, 0, 1), 1/3) and yakin(N(lambda x: x-1, 0, 4), 4)
assert yakin(N(lambda x: max(0, 4-x*x)**.5 - x, 0, 2, 20000), pi - 2, 1e-4)
assert yakin(N(lambda t: abs(4-t), 0, 6, 6000), 10) and yakin(N(lambda t: 8-2*t, 0, 4), 16) and 50 + 36 == 86 and yakin(N(lambda x: 60-2*x, 0, 30), 900)
_d2 = sek(-.3, 1.5, 70, 80, [(lambda x: x, 0, 1.25, TURUNCU), (lambda x: x*x, 0, 1.2, MAVI)], [(lambda x: x, lambda x: x*x, 0, 1, ACIKM)], x_=(1,))
_d6 = sek(-.3, 4.5, 30, 80, [(lambda x: x-1, 0, 4, MAVI)], [(lambda x: x-1, sifir, 0, 1, PEMBEM), (lambda x: x-1, sifir, 1, 4, ACIKM)], x_=(1, 4), y_=(-1, 3))
EK = [
 ('Eksen altında integral negatif sayı verir; parçaları ayrı alıp pozitif yapmazsak birbirlerini götürürler.',
  'Kökte işaret değişir; iki taraf ayrı hesaplanır.',
  [('y = x² − 4 eğrisi ile x ekseni arasında kalan alan kaçtır?', kesir(32, 3)),
   ('y = x − 1 doğrusu ile x ekseni arasında, [0, 3] aralığında kalan alan kaçtır?', kesir(5, 2)),
   ('y = x² − 2x eğrisi ile x ekseni arasında, [0, 3] aralığında kalan toplam alan kaçtır?', kesir(8, 3))]),
 ('Her şeridin boyu üst − alttır; eğriler eksenin altında olsa da bu fark pozitiftir.',
  'Alan pozitif olmalı: büyükten küçüğü çıkar.',
  [(_sq('y = x doğrusu ile y = x² eğrisi arasındaki alan kaçtır?', _d2), kesir(1, 6)),
   ('y = 2x doğrusu ile y = x² eğrisi arasındaki alan kaçtır?', kesir(4, 3)),
   ('y = x² eğrisi ile y = x + 2 doğrusu arasındaki alan kaçtır?', kesir(9, 2))]),
 ('Sınır ve yükseklik harfe bağlıysa alan da harfin fonksiyonudur; verilen alan bu fonksiyonla denklem kurar.',
  'Soru a &gt; 0 diyorsa negatif kök alınmaz.',
  [('y = 3x², x ekseni ve x = a (a &gt; 0) arasındaki alan 27 ise a kaçtır?', '3'),
   ('y = x, x ekseni ve x = k (k &gt; 0) arasındaki alan 8 ise k kaçtır?', '4'),
   ('y = x² ile y = mx (m &gt; 0) arasındaki alan 36 ise m kaçtır?', '6')]),
 ('Bölgenin sağı ve solu belliyse yatay şeridin boyu sağ − soldur; tek integral yeter.',
  'dy ile çalışırken sınırlar y değerleridir.',
  [('x = y², y ekseni, y = 0 ve y = 3 arasındaki alan kaçtır?', '9'),
   ('x = y + 1, y ekseni, y = 0 ve y = 2 arasındaki alan kaçtır?', '4'),
   ('x = 4y − y² eğrisi ile y ekseni arasındaki alan kaçtır?', kesir(32, 3))]),
 ('Alanlar toplanıp çıkarılabilir; karmaşık bölgeyi bildiğin parçalara ayırmak yeter.',
  'Teğetin eğimi x’li ifade değil, o noktadaki sayıdır: f′(3) = 6.',
  [('y = x² eğrisine x = 2 noktasında çizilen teğetin denklemi nedir?', 'y = 4x − 4'),
   ('y = x, y = 4 − x doğruları ile x ekseni arasındaki alan kaçtır?', '4'),
   ('y = x² eğrisi, x = 1’deki teğeti ve y ekseni arasındaki alan kaçtır?', kesir(1, 3))]),
 ('İntegral işaretli alan olduğundan, şekil tanıdıksa geometri formülü aynı sayıyı verir.',
  'İntegralde eksenin altındaki bölge eksi yazılır.',
  [(f"{integ(-3, 3)} {kok('9 − x²')} dx kaçtır?", kesir('9π', 2)),
   (_sq(f"Grafiği verilen f(x) = x − 1 için {integ(0, 4)} f(x) dx kaçtır?", _d6), '4'),
   (f"{integ(0, 2)} ({kok('4 − x²')} − x) dx kaçtır?", 'π − 2')]),
 ('v · Δt küçük bir yer değiştirmedir; işaretiyle toplarsan net yer değiştirme, mutlak değeriyle toplarsan yol çıkar.',
  'Geri gidilen mesafe de alınan yola eklenir.',
  [('v(t) = 2t (m/sn) ise ilk 3 saniyede kaç metre yol alınır?', '9 m'),
   ('v(t) = 4 − t (m/sn) ise 0 ile 6. saniye arasında alınan yol kaç metredir?', '10 m'),
   ('Aynı yerden aynı anda aynı yöne v₁ = 8 ve v₂ = 2t (m/sn) hızlarıyla çıkan iki koşucu, yeniden buluşana dek en çok kaç m açılır?', '16 m')]),
 ('Hız sabitse miktar hız × süredir; hız değişiyorsa bunu her küçük süre için yapıp toplarız, bu da integraldir.',
  'İntegral yalnız değişimi verir; başlangıç miktarı eklenir.',
  [('Boş depoya su 3t² L/dk hızla doluyor. 3 dakikada kaç litre birikir?', '27 L'),
   ('Boyu 50 cm olan fidan ayda 2t cm hızla uzuyor. 6 ay sonra boyu kaç cm olur?', '86 cm'),
   ('R′(x) = 60 − x ve C′(x) = x (TL). Üretim 0’dan en kârlı düzeye çıkınca kâr kaç TL artar?', '900 TL')]),
]

KUTULAR = [B1, B2, B3, B4, B5, B6, B7, B8]
# 1. kök, böl, mutlak
_f1 = lambda x: x * x - 4 * x + 3
def _a1(mod):
    b = [] if mod == 0 else [(_f1, sifir, 0, 1, ACIKM), (_f1, sifir, 1, 3, PEMBEM), (_f1, sifir, 3, 4, ACIKM)]
    return sek(-.4, 4.6, 31, 130, [(_f1, 0, 4, MAVI)], b if mod == 2 else [], noktalar=[(1, 0, TURUNCU), (3, 0, TURUNCU)], x_=(1, 3),
               dikme=(1, 3) if mod else ())
assert yakin(sayim(_f1, 0, 1), 4 / 3) and yakin(sayim(_f1, 1, 3), -4 / 3) and yakin(sayim(_f1, 3, 4), 4 / 3)
M1 = mantik_sayfa(0, B1, not_('y = x² − 4x + 3, [0, 4]: üç adım.')
    + izgara(3, kart('① Kökleri bul', _a1(0), 'x = 1, 3'), kart('② Böl', _a1(1), '3 aralık'), kart('③ Alanları topla', _a1(2), f'<b>{kesir(4, 3)} · 3 = 4</b>')).replace('gap:8px', 'gap:4px')
    + not_(f'Tek integral {kesir(4, 3)} verir (+ ve − birbirini götürür); alan ise 4’tür.'))
assert yakin(sayim(lambda x: abs(x ** 3 - 4 * x), -2, 2), 8)
A1 = ayt('üç kök', 'y = x³ − 4x eğrisi ile x ekseni arasında kalan toplam alan kaçtır?',
    ('Kökler −2, 0, 2', f"{integ(0, 2)} (4x − x³) dx = 8 − 4 = 4", 'Tek fonksiyon: iki parça eşit, alan <b class="cv">8</b>'))
# 2. şeritler
_us = lambda x: .5 * x + 2.1
_al = lambda x: (x - 2.5) ** 2 + .6
def _a2(n):
    g = Graf(-.4, 5.4, -.4, 5.4, 28, 26, pay=15)
    d = (x2 - x1) / n
    for i in range(n):
        m = x1 + (i + .5) * d
        g.g.insert(0, f'<rect x="{g.X(x1 + i * d)}" y="{g.Y(_us(m))}" width="{d * 28:.2f}" height="{g.Y(_al(m)) - g.Y(_us(m)):.2f}" fill="{ACIKM}" stroke="{MAVI}" stroke-width=".8"/>')
    g.egri(_al, .34, 4.66); g.egri(_us, .2, 5, TURUNCU)
    g.w += 8
    return g.svg()
M2 = mantik_sayfa(1, B2, not_('Aradaki bölgeyi ince şeritlere ayır: her şeridin boyu üst − alt, eni dx.')
    + izgara(3, kart('4 şerit', _a2(4), 'kaba'), kart('10 şerit', _a2(10), 'daha iyi'), kart('çok ince', _a2(40), f'<b>{integ("x₁", "x₂")} (üst − alt) dx</b>')).replace('gap:8px', 'gap:4px'))
assert yakin(sayim(lambda x: (8 - x * x) - x * x, -2, 2), 64 / 3)
_g2 = sek(-3, 3.2, 26, 130, [(lambda x: x * x, -2.7, 2.7, MAVI), (lambda x: 8 - x * x, -2.7, 2.7, TURUNCU)], [(lambda x: 8 - x * x, lambda x: x * x, -2, 2, ACIKM)], x_=(-2, 2))
A2 = ayt('iki parabol', 'y = x² ile y = 8 − x² eğrileri arasında kalan alan kaçtır?',
    ('Kesişim: x² = 8 − x² → x = ±2', f"{integ(-2, 2)} (8 − 2x²) dx", f"<b class=\"cv\">{kesir(64, 3)}</b>"), _g2)
# 3. parametre büyürken
def _a3(a):
    h = lambda x: x * (x - a)
    g = Graf(-.5, 3.8, -2.6, 1.6, 40, 34, pay=15)
    xs = [a * i / 60 for i in range(61)]
    g.g.insert(0, '<path d="M' + 'L'.join(f'{g.X(x)} {g.Y(h(x))}' for x in xs) + f'Z" fill="{ACIKM}"/>')
    g.egri(h, -.3, min(3.5, (a + (a * a + 6) ** .5) / 2))
    g.isaret_x(a, 'a')
    g.w += 8
    return g.svg()
M3 = mantik_sayfa(2, B3, not_('y = x² − ax: a büyüdükçe bölge hem genişler hem derinleşir.')
    + izgara(3, kart('a = 1', _a3(1), f'alan {kesir(1, 6)}'), kart('a = 2', _a3(2), f'alan {kesir(4, 3)}'), kart('a = 3', _a3(3), f'alan {kesir(9, 2)}')).replace('gap:8px', 'gap:4px')
    + not_('Her a için alan: 0’dan a’ya (ax − x²) integrali.'))
assert yakin(sayim(lambda x: 9 - x * x, -3, 3), 36)
A3 = ayt('alandan parametre', 'a &gt; 0 olmak üzere y = x² ile y = a² arasında kalan alan 36 ise a kaçtır?',
    ('Kesişim x = ±a', f"{integ('−a', 'a')} (a² − x²) dx = {kesir('4a³', 3)}", '4a³ = 108 → a = <b class="cv">3</b>'))
# 4. dikey mi yatay mı
def _a4(yatay):
    g = Graf(-.6, 5.2, -2.6, 2.8, 40, 28, pay=15)
    ys = [-2 + 4 * i / 60 for i in range(61)]
    g.g.insert(0, '<path d="M' + 'L'.join(f'{g.X(y * y)} {g.Y(y)}' for y in ys) + f'Z" fill="{ACIKM}"/>')
    g.g.append('<path d="M' + 'L'.join(f'{g.X(y * y)} {g.Y(y)}' for y in [-2.15 + 4.3 * i / 80 for i in range(81)]) + f'" fill="none" stroke="{MAVI}" stroke-width="2.4"/>')
    g.parca((4, -2.4), (4, 2.5), TURUNCU)
    if yatay:
        g.parca((1, 1), (4, 1), KIRMIZI, 6); g.yazi(2.5, 1, 'sağ − sol', KIRMIZI, 12, dy=18)
    else:
        g.parca((2.25, -1.5), (2.25, 1.5), KIRMIZI, 6); g.yazi(2.25, 0, 'üst − alt', KIRMIZI, 12, 'start', dx=6, dy=-6)
    g.isaret_x(4)
    g.w += 8
    return g.svg()
M4 = mantik_sayfa(3, B4, not_('x = y² ile x = 4 arasındaki bölge: iki türlü dilimlenir.')
    + izgara(2, kart('Dikey şerit', _a4(False), 'alt-üst için y = ±√x gerekir'), kart('Yatay şerit', _a4(True), f'<b>boy = 4 − y², doğrudan</b>')))
assert yakin(sayim(lambda y: 4 - y * y, -2, 2), 32 / 3)
A4 = ayt('yatan parabol', 'x = y² eğrisi ile x = 4 doğrusu arasında kalan alan kaçtır?',
    ('Kesişim: y = ±2', f"{integ(-2, 2)} (4 − y²) dy", f"16 − {kesir(16, 3)} = <b class=\"cv\">{kesir(32, 3)}</b>"))
# 5. teğet alanı adımlar
_p5 = lambda x: x * x
_t5 = lambda x: 6 * x - 9
def _a5(mod):
    b = []
    if mod == 1:
        b = [(_p5, sifir, 0, 3, ACIKM)]
    elif mod == 2:
        b = [(_t5, sifir, 1.5, 3, SARIM)]
    elif mod == 3:
        b = [(_p5, sifir, 0, 1.5, ACIKM), (_p5, _t5, 1.5, 3, ACIKM)]
    return sek(-.4, 3.8, 35, 140, [(_p5, 0, 3.3, MAVI), (_t5, 1.3, 3.3, TURUNCU)], b, noktalar=[(3, 9, TURUNCU)], x_=(1.5, 3) if False else (3,),
               yazilar=[(1.5, 0, '3/2', LACIVERT, 'middle', 0, 16)])
M5 = mantik_sayfa(4, B5, not_('y = x², x = 3’teki teğet ve x ekseni: büyükten küçüğü çıkar.')
    + izgara(3, kart('① Eğri altı', _a5(1), '9'), kart('② Üçgen', _a5(2), kesir(27, 4)), kart('③ Fark', _a5(3), f'<b>9 − {kesir(27, 4)} = {kesir(9, 4)}</b>')).replace('gap:8px', 'gap:4px'))
assert yakin(2 * sayim(lambda x: x * x + 1 - 2 * x, 0, 1), 2 / 3)
_g5 = sek(-2.2, 2.4, 34, 130, [(lambda x: x * x + 1, -1.7, 1.7, MAVI), (lambda x: 2 * x, -.5, 1.8, TURUNCU), (lambda x: -2 * x, -1.8, .5, TURUNCU)],
          [(lambda x: x * x + 1, lambda x: 2 * abs(x), -1, 1, ACIKM)], x_=(-1, 1))
A5 = ayt('orijinden iki teğet', 'y = x² + 1 eğrisine orijinden çizilen iki teğet ile eğri arasında kalan alan kaçtır?',
    ('(a, a² + 1)’deki teğet orijinden geçerse a = ±1: y = ±2x', f"Simetri: 2 · {integ(0, 1)} (x − 1)² dx", f"<b class=\"cv\">{kesir(2, 3)}</b>"), _g5)
# 6. tanıdık şekiller
def _a6(f, a, b, x_):
    return sek(-.4, 4.4, 40, 120, [(f, a, b, MAVI)], [(f, sifir, a, b, ACIKM)], x_=x_)
M6 = mantik_sayfa(5, B6, izgara(3, kart('y = 2', _a6(lambda x: 2, 0, 3, (3,)), 'dikdörtgen: 3 · 2 = 6'), kart('y = x', _a6(lambda x: x * .7, 0, 3, (3,)), 'üçgen: taban · yükseklik / 2'),
    kart('y = √(r² − x²)', sek(-2.4, 2.4, 30, 75, [(lambda x: max(0, 4 - x * x) ** .5, -2, 2, MAVI)], [(lambda x: max(0, 4 - x * x) ** .5, sifir, -2, 2, ACIKM)], x_=(-2, 2)), 'yarım daire: πr²/2')).replace('gap:8px', 'gap:4px'))
assert abs(sayim(lambda x: max(0, 8 * x - x * x) ** .5, 0, 4, 20000) - 4 * 3.14159265) < 1e-3
_g6 = sek(-.6, 5, 30, 120, [(lambda x: max(0, 8 * x - x * x) ** .5, 0, 4, MAVI)], [(lambda x: max(0, 8 * x - x * x) ** .5, sifir, 0, 4, ACIKM)], x_=(4,), y_=(4,))
A6 = ayt('gizli çember', f"{integ(0, 4)} {kok('8x − x²')} dx kaçtır?",
    ('8x − x² = 16 − (x − 4)²', 'Merkezi (4, 0), yarıçapı 4 olan çember', 'x = 0’dan 4’e: çeyrek daire = <b class="cv">4π</b>'), _g6)
# 7. v ve s alt alta
_s7 = lambda t: 2.4 * t - .3 * t * t
assert yakin(turev(_s7, 2), v(2))
_u7 = sek(-.6, 7, 60, 120, [(v, 0, 6.4, KIRMIZI)], [(v, sifir, 0, 4, ACIKM), (v, sifir, 4, 6.4, PEMBEM)], x_=(4,), dikme=(4,),
          yazilar=[(1.4, .6, 'ileri +', LACIVERT, 'middle', 0, 0), (5.6, -.45, 'geri −', KIRMIZI, 'middle', 0, 0)], ad_x='t', ad_y='v')
_a7 = sek(-.6, 7, 60, 120, [(_s7, 0, 4, MAVI), (_s7, 4, 6.4, KIRMIZI)], noktalar=[(4, _s7(4), TURUNCU)], x_=(4,), dikme=(4,),
          yazilar=[(4, _s7(4), 'en uzak', TURUNCU, 'middle', 0, -9)], ad_x='t', ad_y='s')
M7 = mantik_sayfa(6, B7, not_('Üstte hız, altta konum: v artıyken s yükselir, v eksiyken geri döner.') + '<div>' + _u7 + _a7 + '</div>',
    ust=formul(f"Yer değiştirme = {integ('a', 'b')} v dt", f"Toplam yol = {integ('a', 'b')} |v| dt").replace('class="formul"', 'class="formul" style="font-size:14px"') + yanyana((G7, 'Geri gidiş yola eklenir'), (G8, f"Aynı yerden, aynı yöne: ara = {integ(0, 'T')} (v₁ − v₂) dt<br>Yetişene dek en çok v₁ = v₂ iken (t₀)")))
_g7 = sek(-.6, 9, 24, 130, dogrular=[((0, 0), (2, 4), MAVI), ((2, 4), (4, 4), MAVI), ((4, 4), (6, 0), MAVI), ((6, 0), (8, -4), MAVI)], x_=(2, 4, 6, 8), y_=(4, -4), ad_x='t', ad_y='v')
assert 4 + 8 + 4 - 4 == 12 and 4 + 8 + 4 + 4 == 20
A7 = ayt('hız grafiğinden', 'Grafik hız–zaman grafiğidir. 8 saniyedeki toplam yol ile yer değiştirmenin toplamı kaç metredir?',
    ('[0, 6]: yamuk alanı 16 (ileri)', '[6, 8]: üçgen alanı 4 (geri)', 'Yol 20, yer değiştirme 12: toplam <b class="cv">32</b>'), _g7)
# 8. giriş çıkış birikimi
_m8 = lambda t: 3.2 * t - .4 * t * t
assert yakin(turev(_m8, 2), 3.2 - .8 * 2)
_a8 = sek(-.6, 7, 46, 110, [(_m8, 0, 6.4, YESIL)], noktalar=[(4, _m8(4), TURUNCU)], x_=(4,), dikme=(4,), yazilar=[(4, _m8(4), 'en dolu an', TURUNCU, 'middle', 0, -9)], ad_x='t', ad_y='depo')
M8 = mantik_sayfa(7, B8, not_('Alttaki eğri depodaki fazlalık: giriş çıkıştan büyükken artar, t₀’dan sonra azalır.') + _a8)
assert max(range(41), key=lambda x: 80 * x - 2 * x * x) == 20 and yakin(sayim(lambda x: 80 - 4 * x, 0, 20), 800)
A8 = ayt('marjinal gelir ve maliyet', 'R′(x) = 100 − 2x ve C′(x) = 20 + 2x (TL). Üretim 0’dan en kârlı düzeye çıkınca kâr kaç TL artar?',
    ('En kârlı düzey: R′ = C′ → x = 20', f"Artış = {integ(0, 20)} (80 − 4x) dx", '80·20 − 2·20² = <b class="cv">800 TL</b>'))

# ================= tahta düzeni: anlatım sayfaları =================
import re as _re


def tahta(baslik, *satirlar):
    ic = ''.join(f'<div style="font-size:17px;font-weight:700;color:#111;white-space:nowrap">{a}</div>'
                 f'<div style="font-size:13px;color:var(--mavi);text-align:left">{b}</div>' for a, b in satirlar)
    return ('<div style="align-self:stretch;background:#fff;border:1px solid var(--kenar);border-radius:10px;padding:12px 14px">'
            f'<div style="font-weight:700;color:var(--lacivert);font-size:14px;margin-bottom:10px;text-align:left">{baslik}</div>'
            f'<div style="display:grid;grid-template-columns:auto auto;gap:13px 20px;align-items:center;justify-content:center">{ic}</div></div>')


def tsayfa(no, parca, neden_, pano, ust):
    return (f'<div class="kutu"><div class="bas">{no}. {parca[1]}: Mantığı</div><div class="ic" style="padding:6px 12px;gap:10px;justify-content:space-evenly;align-items:center">'
            f'<div class="kural">{parca[2]}</div>{ust}{pano}'
            f'<div class="kural" style="font-size:13px;font-weight:400;color:#222"><b style="color:var(--mavi)">Neden?</b> {neden_}</div></div></div>')

_P = [
    tahta('y = x² − 4x + 3, [0, 3]', ('kökler: x = 1 (ve 3)', ''), (f"{integ(0, 1)} f dx = {kesir(4, 3)}", 'eksen üstü'), (f"{integ(1, 3)} f dx = −{kesir(4, 3)}", 'eksen altı'), (f"alan = {kesir(8, 3)}", 'mutlak değerleri topla')),
    tahta('y = x + 2 ile y = x²', ('x² = x + 2: x = −1, x = 2', 'kesişim'), (f"{integ(-1, 2)} (x + 2 − x²) dx", 'üst − alt'), (f"= {kesir(9, 2)}", '')),
    tahta('y = ax − x² ile x ekseni arası 36 (a &gt; 0)', ('kökler 0 ve a', ''), (f"{integ(0, 'a')} (ax − x²) dx = {kesir('a³', 2)} − {kesir('a³', 3)}", ''), (f"{kesir('a³', 6)} = 36", ''), ('a = 6', '')),
    tahta('x = y², y ekseni, 0 ≤ y ≤ 2', ('yatay şerit: boy y²', 'sağ − sol'), (f"{integ(0, 2)} y² dy = {kesir(8, 3)}", '')),
    tahta('y = x², x = 2’deki teğet, x ekseni', ('teğet: y = 4x − 4', ''), (f"eğri altı: {integ(0, 2)} x² dx = {kesir(8, 3)}", ''), ('üçgen: (1 · 4) / 2 = 2', 'çıkar'), (f"alan = {kesir(2, 3)}", '')),
    tahta('Şekil tanıdıksa', (f"{integ(-2, 2)} {kok('4 − x²')} dx = 2π", 'yarım daire'), (f"{integ(0, 3)} (x − 1) dx = −{kesir(1, 2)} + 2 = {kesir(3, 2)}", 'iki üçgen')),
    tahta('v(t) = 2t − 4, 0 ≤ t ≤ 5', ('v = 0: t = 2', 'yön değişir'), (f"{integ(0, 2)} v dt = −4", 'geri'), (f"{integ(2, 5)} v dt = 9", 'ileri'), ('yer değiştirme 5, yol 13', '')),
    tahta('Depoda 20 L; giriş 8 L/dk, çıkış 2t L/dk', ('net hız: 8 − 2t', ''), ('M(t) = 20 + 8t − t²', ''), ('8 − 2t = 0: t = 4', 'en dolu an'), ('M(4) = 36 L', '')),
]
M1, M2, M3, M4, M5, M6, M7, M8 = [tsayfa(i + 1, KUTULAR[i], EK[i][0], _P[i], KUTULAR[i][3]) for i in range(8)]
bitir('İntegral 3', ['Eğri–eksen alanı', 'İki eğri arası', 'Parametreli alan', 'y eksenine göre', 'Teğet ve bileşik bölge', 'Geometrik yorum', 'Yer değiştirme ve yol', 'Birikim'],
      'İNTEGRAL 3', [M1, M2, M3, M4, M5, M6, M7, M8], [A1, A2, A3, A4, A5, A6, A7, A8])
