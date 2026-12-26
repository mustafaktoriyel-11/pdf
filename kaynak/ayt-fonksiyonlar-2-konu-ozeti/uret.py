"""AYT Fonksiyonlar 2 konu özeti (mavi tema, 8 konu, 8 sayfa: yeni düzen). Kullanım: python3 uret.py  ->  konu-ozeti.html"""
import os, sys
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


PID = 'ayt-fonksiyonlar-2-konu-ozeti'
S = lambda t: f'<span>{t}</span>'
YSL = '#12894f'
def sira(*f):
    """Tek satırda küçük formül kutuları."""
    return ('<div class="fs" style="gap:8px">' + ''.join(
        f'<div class="formul" style="font-size:14px;line-height:19px;padding:2px 10px">{x}</div>' for x in f) + '</div>')


N = [i / 100 for i in range(-3000, 3001)]


def ok(g, p, q, renk=TURUNCU):
    """p'den q'ya ok (birim koordinat)."""
    ax, ay, bx, by = g.X(p[0]), g.Y(p[1]), g.X(q[0]), g.Y(q[1])
    u = ((bx - ax) ** 2 + (by - ay) ** 2) ** .5
    cx, cy = (bx - ax) / u, (by - ay) / u
    ux, uy = bx - 5 * cx, by - 5 * cy
    g.cizgi_px(ax + 5 * cx, ay + 5 * cy, ux - 6 * cx, uy - 6 * cy, renk, 2)
    g.g.append(f'<path d="M{ux} {uy}L{ux-9*cx-4*cy} {uy-9*cy+4*cx}L{ux-9*cx+4*cy} {uy-9*cy-4*cx}z" fill="{renk}"/>')


def kesikli(g, f, a, b):
    d = 'L'.join(f'{g.X(a+(b-a)*i/90)} {g.Y(f(a+(b-a)*i/90))}' for i in range(91))
    g.g.append(f'<path d="M{d}" fill="none" stroke="{GRI}" stroke-width="2" stroke-dasharray="6 4"/>')


# ================= 1. Öteleme =================
g = Graf(-3.4, 9, -.8, 6.8, 34, 16)
kesikli(g, lambda x: x * x, -2.4, 2.25)
g.egri(lambda x: (x - 4) ** 2 + 2, 2, 6)
g.kilavuz(4, 2); g.cizgi_px(g.X(0), g.Y(2), g.X(4), g.Y(2), GRI, 1, True)
g.isaret_x(4, 'a'); g.isaret_y(2, 'b')
# ok iki eğrinin de dışında kalır: hiçbirini kesmez
assert all(x * x < 5 + .5 * x < (x - 4) ** 2 + 2 for x in (-2 + 4 * i / 200 for i in range(1, 200)))
ok(g, (-2, 4), (2, 6))
g.nokta(-2, 4, GRI); g.nokta(2, 6)
g.yazi(-2, 4, '(x, y)', GRI, 12, 'end', dx=-10, dy=9)
g.yazi(2, 6, '(x + a, y + b)', MAVI, 12, 'start', dx=10, dy=4)
g.yazi(-2.4, 5.76, 'y = f(x)', GRI, 12, 'start', dx=9, dy=-3)
g.yazi(6, 6, 'y = f(x − a) + b', MAVI, 12, 'start', dx=8, dy=4)
G1 = g.svg()

t1 = lambda x: abs(x + 3) + 2
assert min(N, key=t1) == -3 and t1(-3) == 2
assert all(yakin((x - 2) ** 2 + 4 * (x - 2) + 4, x * x) for x in (-3, 0, 1, 7))
B1 = kutu(1, 'Öteleme', 'a, b &gt; 0: içerideki sayı ters yöne, dışarıdaki sayı aynı yöne kaydırır.',
    sira(S('f(x − a): a sağa'), S('f(x + a): a sola'), S('f(x) + b: b yukarı'), S('f(x) − b: b aşağı')) + G1,
    ornek(1, 'y = |x| grafiği ötelenince köşesi (−3, 2) oldu. Yeni fonksiyon nedir?',
          ['3 birim sola, 2 birim yukarı'], 'g(x) = |x + 3| + 2'),
    ornek(2, 'f(x) = x² + 4x grafiği nasıl ötelenirse y = x² elde edilir?',
          ['f(x) = (x + 2)² − 4'], '2 sağa, 4 yukarı'),
    hata('y = (x + 5)², y = x² grafiğinin…', '5 birim sağa ötelenmişi', '5 birim sola ötelenmişi'))

# ================= 2. Yansıma =================
r2 = lambda x: .25 * x * x + .5
g = Graf(-5.4, 5.4, -3.2, 3.2, 39, 17)
g.egri(r2, .6, 3); g.egri(lambda x: -r2(x), .6, 3, KIRMIZI)
g.egri(lambda x: r2(-x), -3, -.6, YSL); g.egri(lambda x: -r2(-x), -3, -.6, TURUNCU)
for sx, sy, renk, ad in ((1, 1, MAVI, '(x, y)'), (1, -1, KIRMIZI, '(x, −y)'), (-1, 1, YSL, '(−x, y)'),
                         (-1, -1, TURUNCU, '(−x, −y)')):
    g.nokta(2 * sx, 1.5 * sy, renk)
    g.yazi(2 * sx, 1.5 * sy, ad, renk, 12, 'start' if sx > 0 else 'end', dx=9 * sx, dy=12 if sy > 0 else -4)
for sx, sy, renk, ad in ((1, 1, MAVI, 'y = f(x)'), (1, -1, KIRMIZI, 'y = −f(x)'), (-1, 1, YSL, 'y = f(−x)'),
                         (-1, -1, TURUNCU, 'y = −f(−x)')):
    g.yazi(3 * sx, 2.75 * sy, ad, renk, 13, 'start' if sx > 0 else 'end', dx=9 * sx, dy=4)
G2 = g.svg()

h2 = lambda x: x * x + 3 * x - 4
assert yakin(h2(-4), 0) and yakin(h2(-(-1)), 0)
h3 = lambda x: x ** 3 - 2 * x + 5
assert all(-h3(-x) == x ** 3 - 2 * x - 5 for x in range(-4, 5))
B2 = kutu(2, 'Yansıma', 'Eksi dışarıdaysa y, içeride ise x işaret değiştirir.',
    sira(S('−f(x): x eksenine göre'), S('f(−x): y eksenine göre'), S('−f(−x): orijine göre')) + G2,
    ornek(1, 'f(x) = x² + 3x − 4 grafiğinin y eksenine göre simetriği x eksenini hangi apsislerde keser?',
          ['f(−x) = (x − 4)(x + 1)'], 'x = −1 ve x = 4'),
    ornek(2, 'f(x) = x³ − 2x + 5 için g(x) = −f(−x) kuralını yaz.',
          ['f(−x) = −x³ + 2x + 5'], 'g(x) = x³ − 2x − 5'),
    hata('(2, 7) f üzerinde. y = f(−x) üzerinde?', '(2, −7)', '(−2, 7)'))

# ================= 3. Genişleme ve daralma =================
p3 = lambda x: x * (4 - x) / 2
def kucuk3(egri_, b):
    g = Graf(-.6, 4.9, -.6, 4.6, 40, 24)
    kesikli(g, p3, 0, 4); g.egri(egri_, 0, b, '#6a2fd0')
    for x in (2, 4): g.isaret_x(x)
    for y in (2, 4): g.isaret_y(y)
    g.yazi(2.6, p3(2.6), 'f', GRI, 13, dy=19, egik=True)
    return g
g = kucuk3(lambda x: 2 * p3(x), 4); G3a = g.svg()
g = kucuk3(lambda x: p3(2 * x), 2); g.isaret_x(1); G3b = g.svg()

assert 3 * -1 == -3 and 3 * 4 == 12
s3 = lambda x: (2 * x) ** 2 - 8 * (2 * x)
assert min(N, key=s3) == 2
B3 = kutu(3, 'Genişleme ve Daralma', 'k &gt; 0: k · f(x) yükseklikleri k ile çarpar, f(kx) apsisleri k’ye böler.',
    sira(S('k · f(x): (x, y) → (x, ky)'), S(f"f(kx): (x, y) → ({kesir('x', 'k')}, y)"),
           S(f"f tanımı [a, b] ise f(kx): [{kesir('a', 'k')}, {kesir('b', 'k')}]"))
    + yanyana((G3a, 'y = 2f(x): k &gt; 1 dikey uzar<br>(0 &lt; k &lt; 1 dikey sıkışır)'),
              (G3b, 'y = f(2x): k &gt; 1 yatay daralır<br>(0 &lt; k &lt; 1 yatay genişler)')),
    ornek(1, 'f’nin görüntü kümesi [−1, 4] ise g(x) = 3f(x) fonksiyonunun görüntü kümesi nedir?',
          ['3 · (−1) = −3, 3 · 4 = 12'], '[−3, 12]'),
    ornek(2, 'f(x) = x² − 8x ise y = f(2x) parabolünün simetri ekseni nedir?',
          ['f’nin ekseni x = 4, apsisler yarıya iner'], 'x = 2'),
    hata('(8, 5) f üzerinde. y = f(2x) üzerinde?', '(16, 5)', '(4, 5)'))

# ================= 4. Mutlak değer =================
q4 = lambda x: x * x - 2 * x - 3
def kucuk4():
    g = Graf(-3.9, 4.3, -4.6, 5.6, 33, 13)
    for x in (-3, -1, 1, 3): g.cizgi_px(g.X(x), g.Y(0) - 3.5, g.X(x), g.Y(0) + 3.5, '#222', 1.2)
    return g
g = kucuk4(); kesikli(g, q4, -1, 3); g.egri(lambda x: abs(q4(x)), -2, 4, TURUNCU)
g.yazi(-1, 0, '−1', '#222', 12, 'end', dx=-6, dy=16); g.yazi(3, 0, '3', '#222', 12, 'start', dx=6, dy=16)
G4a = g.svg()
g = kucuk4(); kesikli(g, q4, -1.9, 0); g.egri(lambda x: q4(abs(x)), -3.9, 3.9, TURUNCU)
g.yazi(-3, 0, '−3', '#222', 12, 'end', dx=-6, dy=16); g.yazi(3, 0, '3', '#222', 12, 'start', dx=6, dy=16)
G4b = g.svg()

a1 = lambda x: abs(x) - 3
assert a1(3) == a1(-3) == 0 and a1(0) == -3 and yakin(sum(-a1(-3 + (i + .5) * .001) * .001 for i in range(6000)), 9)
a2 = lambda x: abs(x) ** 2 - 6 * abs(x)
assert min(map(a2, N)) == -9 and [x for x in N if yakin(a2(x), -9, 1e-9)] == [-3, 3]
B4 = kutu(4, '|f(x)| ve f(|x|)', '|f(x)|: alttaki kısım yukarı katlanır. f(|x|): sol taraf silinir, sağ taraf aynalanır.',
    sira(S('|f(x)| = k (k &gt; 0) ⇔ f(x) = k veya f(x) = −k'), S('f(|x|) çift fonksiyondur'))
    + yanyana((G4a, 'y = |f(x)|'), (G4b, 'y = f(|x|)')),
    ornek(1, 'f(x) = x − 3 ise y = f(|x|) grafiği ile x ekseni arasındaki kapalı bölgenin alanı kaçtır?',
          ['Köşe (0, −3), kökler ±3: 6 · 3 : 2'], '9'),
    ornek(2, 'f(x) = x² − 6x ise f(|x|) en küçük değerini hangi x’lerde alır?',
          ['x ≥ 0: tepe (3, −9), sol taraf ayna'], 'x = −3 ve x = 3'),
    hata('|f(x)| = 5', 'yalnız f(x) = 5', 'f(x) = 5 veya f(x) = −5'))

# ================= 5. İkinci dereceden fonksiyon =================
q5 = lambda x: .5 * (x + 1) * (x - 4)
g = Graf(-2.6, 5.6, -3.9, 4.4, 33, 18)
g.egri(q5, -2.1, 5.1)
g.cizgi_px(g.X(1.5), g.Y(4.3), g.X(1.5), g.Y(q5(1.5)), GRI, 1.2, True)
g.cizgi_px(g.X(0), g.Y(-2), g.X(-.5), g.Y(-2), GRI, 1, True)
for x in (-1, 4): g.nokta(x, 0)
g.nokta(0, -2, KIRMIZI); g.nokta(1.5, q5(1.5), KIRMIZI)
g.yazi(-1, 0, 'x₁', '#222', 13, 'end', dx=-5, dy=17); g.yazi(4, 0, 'x₂', '#222', 13, 'start', dx=5, dy=17)
g.yazi(-.5, -2, '(0, c)', KIRMIZI, 12, 'end', dx=-4, dy=4)
g.yazi(1.5, q5(1.5), 'T(r, k)', KIRMIZI, 13, dy=20)
g.yazi(1.5, 3.7, 'x = r', GRI, 12, 'start', dx=7)
G5 = g.svg()

rk = [x for x in range(-20, 21) if x * x - 7 * x + 10 == 0]
assert sum(rk) == 7 and rk[1] - rk[0] == 3 and rk[0] * rk[1] == 10
q52 = lambda x: x * x - 8 * x + 16
assert q52(4) == 0 and min(N, key=q52) == 4
q53 = lambda x: x * x - 8 * x + 1
assert min(N, key=q53) == 4 and q53(4) == -15
B5 = kutu(5, 'İkinci Dereceden Fonksiyon', 'f(x) = ax² + bx + c (a ≠ 0): a &gt; 0 ise en küçük, a &lt; 0 ise en büyük değer k’dir.',
    yandan((S(f"r = −{kesir('b', '2a')} , k = f(r)"), S(f"r = {kesir('x₁ + x₂', 2)} (kökler varsa)"),
            S(f"x₁ + x₂ = −{kesir('b', 'a')} , x₁ · x₂ = {kesir('c', 'a')}")), G5)
    + sira(S('Tepe biliniyorsa: a(x − r)² + k'), S('Kökler biliniyorsa: a(x − x₁)(x − x₂)'))
    + '<div>a’yı grafikteki başka bir noktayla bul.</div>',
    ornek(1, 'y = x² − 7x + c parabolünün x eksenini kestiği iki nokta arası 3 birimdir. c kaçtır?',
          ['x₁ + x₂ = 7, x₂ − x₁ = 3', 'Kökler 2 ve 5, c = 2 · 5'], '10'),
    ornek(2, 'y = x² − 2(m − 1)x + 16 parabolü pozitif x eksenine teğet ise m kaçtır?',
          ['Δ = 4(m − 1)² − 64 = 0', 'r = m − 1 &gt; 0, m − 1 = 4'], 'm = 5'),
    hata('f(x) = x² − 8x + 1’in en küçük değeri', '−b/2a = 4', 'f(4) = −15'))

# ================= 6. Maksimum–minimum =================
q6 = lambda x: -.5 * (x - 3) ** 2 + 4
def kucuk6(a, b, eb, ek):
    g = Graf(-.7, 7.3, -1, 5.3, 36, 21)
    g.egri(q6, 1, 5.6, GRI, 1.4); g.egri(q6, a, b, MAVI, 3.4)
    for x, ad in ((a, 'm'), (b, 'n')):
        g.kilavuz(x, q6(x)); g.isaret_x(x, ad); g.nokta(x, q6(x))
    g.nokta(eb, q6(eb), KIRMIZI); g.nokta(ek, q6(ek), TURUNCU)
    return g
g = kucuk6(1.6, 5.2, 3, 5.2); g.kilavuz(3, 4); g.isaret_x(3, 'r')
g.yazi(3, 4, 'en büyük', KIRMIZI, 12, dy=-11); g.yazi(5.2, q6(5.2), 'en küçük', TURUNCU, 12, 'start', dx=9, dy=0)
G6a = g.svg()
g = kucuk6(4, 5.4, 4, 5.4); g.kilavuz(3, 4); g.isaret_x(3, 'r')
g.yazi(4, q6(4), 'en büyük', KIRMIZI, 12, 'start', dx=8, dy=-6); g.yazi(5.4, q6(5.4), 'en küçük', TURUNCU, 12, 'start', dx=9, dy=2)
G6b = g.svg()

alan = [x * (8 - 2 * x) for x in N if 0 < x < 4]
assert max(alan) == 8
s6 = lambda t: t * t - 10 * t + 40
assert min(s6(t) for t in N if 0 <= t <= 4) == 16
assert min((x - 5) ** 2 for x in N if 0 <= x <= 3) == 4
B6 = kutu(6, 'Maksimum – Minimum Problemleri', 'İstenen büyüklüğü tek bilinmeyenle yaz, sonra tepe noktasına bak.',
    sira(S('x ∈ [m, n]: f(m), f(n) ve (r aralıktaysa) f(r) karşılaştırılır'))
    + yanyana((G6a, 'Tepe aralığın içinde'), (G6b, 'Tepe aralığın dışında: uçlara bak'))
    + '<div>Çevresi sabit dikdörtgenlerde alan en çok <b>karede</b> olur.</div>',
    ornek(1, 'Bir köşesi orijinde, karşı köşesi y = 8 − 2x üzerinde (I. bölge), kenarları eksenlerde olan dikdörtgenin alanı en çok kaçtır?',
          ['A(x) = x(8 − 2x), 0 &lt; x &lt; 4', 'r = 2, A(2) = 2 · 4'], '8'),
    ornek(2, 'Bir seranın sıcaklığı S(t) = t² − 10t + 40 (°C), 0 ≤ t ≤ 4 (t saat). En düşük sıcaklık kaçtır?',
          ['r = 5 aralığın dışında', 'S azalan: S(4) = 16'], '16 °C'),
    hata('(x − 5)², 0 ≤ x ≤ 3: en küçük', '0 (tepe değeri)', 'f(3) = 4'))

# ================= 7. Parabol ve doğru =================
def kucuk7(c):
    g = Graf(-2.6, 3, -3.6, 5, 33, 17)
    g.egri(lambda x: x * x, -2.2, 2.2)
    g.parca((-1.6 if c > 0 else -.9, (-1.6 if c > 0 else -.9) + c), (2.6, 2.6 + c), TURUNCU, 2.2)
    return g
g = kucuk7(2); g.nokta(-1, 1, KIRMIZI); g.nokta(2, 4, KIRMIZI); G7a = g.svg()
g = kucuk7(-.25); g.nokta(.5, .25, KIRMIZI); G7b = g.svg()
g = kucuk7(-2.2); G7c = g.svg()

ms = [m for m in range(-50, 50) if (m + 1) ** 2 - 16 < 0]
assert len(ms) == 7 and ms == list(range(-4, 3))
assert all(all(abs(x * x - x - 2 - (m * x - 6)) > 1e-9 for x in N) for m in ms)
assert 5 * 5 - 3 * 5 == 5 + 5 and (-1) ** 2 + 3 == -1 + 5
B7 = kutu(7, 'Parabol ve Doğru', 'Eşitle: ax² + bx + c = 0. Kökler ortak noktaların apsisi; y için doğruya koy.',
    yanyana((G7a, 'Δ &gt; 0: iki noktada keser'), (G7b, 'Δ = 0: teğet'), (G7c, 'Δ &lt; 0: kesişmez')),
    ornek(1, 'y = x² − x − 2 parabolü ile y = mx − 6 doğrusu kesişmiyorsa m kaç farklı tam sayı olabilir?',
          ['x² − (m + 1)x + 4 = 0, Δ &lt; 0', '(m + 1)² &lt; 16, −5 &lt; m &lt; 3'], '7'),
    ornek(2, 'y = x² − 3x ile y = x + n iki noktada kesişiyor; birinin apsisi 5. Diğerinin apsisi kaçtır?',
          ['x² − 4x − n = 0', 'Kökler toplamı 4: 5 + x₂ = 4'], '−1'),
    hata('y = x² + 1 ile y = 2x', 'x² + 1’in Δ &lt; 0: kesişmez', 'x² − 2x + 1 = 0: teğet'))

# ================= 8. Bileşke ve ters =================
f8 = lambda x: x * x / 2
g = Graf(-1, 6.6, -.7, 4.8, 46, 25)
g.parca((-.6, -.6), (4.5, 4.5), GRI, 1.4, True)
g.egri(f8, 0, 3); g.egri(lambda x: (2 * x) ** .5, 0, 4.5, TURUNCU)
a, b = 2.8, f8(2.8)
g.parca((a, b), (b, a), GRI, 1, True)
g.nokta(a, b); g.nokta(b, a, TURUNCU)
g.yazi(a, b, '(a, b)', MAVI, 12, 'end', dx=-9, dy=0)
g.yazi(b, a, '(b, a)', TURUNCU, 12, 'start', dx=2, dy=19)
g.yazi(3, 4.5, 'y = f(x)', MAVI, 12, 'end', dx=-8, dy=2)
g.yazi(4.5, 3, 'y = f⁻¹(x)', TURUNCU, 12, 'start', dx=8, dy=4)
g.yazi(4.5, 4.5, 'y = x', GRI, 12, 'start', dx=8, dy=2)
G8 = g.svg()

fz = lambda x: (x + 3) * (x - 5)
kokler = [x for x in range(-20, 21) if fz(x * x - 4) == 0]
assert kokler == [-3, -1, 1, 3] and (-3) * (-1) * 1 * 3 == 9
B8 = kutu(8, 'Grafikte Bileşke ve Ters', 'Ters fonksiyonun grafiği, y = x doğrusuna göre simetriktir (f bire bir ve örten).',
    sira(S('f⁻¹(b) = a ⇔ f(a) = b'), S('(f ∘ g)(x) = f(g(x)) (sıra önemli)')) + G8
    + '<div>(f ∘ g)(x) = 0 için: g(x) = f’nin kökü (grafikte y = kök doğrusu).<br>'
      'f⁻¹, y eksenini (0, f⁻¹(0)) noktasında keser; tanım ve görüntü kümeleri yer değiştirir.</div>',
    ornek(1, 'f bire bir ve örten; grafiği (−1, 4) ve (4, 7) noktalarından geçiyor. f⁻¹(f⁻¹(7)) kaçtır?',
          ['f(4) = 7, f⁻¹(7) = 4', 'f(−1) = 4, f⁻¹(4) = −1'], '−1'),
    ornek(2, 'f’nin kökleri yalnız −3 ve 5, g(x) = x² − 4 ise <span style="white-space:nowrap">(f ∘ g)(x) = 0</span> köklerinin çarpımı kaçtır?',
          ['x² − 4 = −3: x = ±1', 'x² − 4 = 5: x = ±3'], '9'),
    hata('f(x) = x + 4 ise f⁻¹(x)', '1 : (x + 4)', 'x − 4'))


# ---------- yeni düzen: Neden?, Sen dene, sık hata gerekçesi ----------
tam = range(-200, 201)
g1 = lambda x: (x + 3) ** 2 - 2 * (x + 3) + 1
assert g1(1) == 9 and all(g1(x) == x * x + 4 * x + 4 for x in tam)
assert -(-5) == 5 and 2 * 3 == 6 - 0 and 2 * -3 + 6 == 0 + 0 and 2 * -(3) + 6 == 0
f2 = lambda x: x * x - 6 * x + 8
assert max(tam, key=lambda x: -f2(-x)) == -3 and -f2(3) == 1
assert 2 * 4 == 8 and (-6 / 3, 9 / 3) == (-2, 3) and 12 / 2 == 6
assert sum(x for x in tam if abs(x - 7) == 2) == 14 and [x for x in tam if 2 * abs(x) - 8 == 0] == [-4, 4]
assert len({s * v ** .5 for v in (7, 1) for s in (1, -1)}) == 4 and all(abs(x - 4) == 3 for x in (7, 1))
assert min(x * x - 6 * x + 11 for x in tam) == 2 and 2 * (0 - 2) ** 2 - 3 == 5
assert [c for c in tam if max(-x * x + 4 * x + c for x in tam) == 9] == [5]
assert max(x * (10 - x) for x in tam) == 25 and max(x * x - 4 * x + 1 for x in range(0, 6)) == 6
assert max(x * (40 - 2 * x) for x in range(0, 21)) == 200
assert [x for x in tam if x * x == 3 * x + 4] == [-1, 4]
assert [k for k in tam if 16 - 4 * k == 0] == [4] and [m for m in range(1, 50) if (m + 1) ** 2 == 16] == [3]
assert 2 * 0 - 8 == -8 and 2 * 4 - 8 == 0 and sum(x for x in tam if (x + 1) in (2, 6)) == 6

EK = [
 ('f(x − a)’da eski yüksekliği elde etmek için x’in a kadar büyük olması gerekir; bu yüzden grafik sağa kayar.',
  'x + 5 = 0 için x = −5 olur: tepe sola gider.',
  [('y = x² grafiği 4 birim sağa ötelenirse yeni kural ne olur?', 'y = (x − 4)²'),
   ('y = |x| grafiği 2 birim sağa, 5 birim aşağı ötelenirse yeni kural ne olur?', 'y = |x − 2| − 5'),
   ('f(x) = x² − 2x grafiği 3 birim sola, 1 birim yukarı ötelenip g elde ediliyor. g(1) kaçtır?', '9')]),
 ('−f(x) her y’nin, f(−x) ise her x’in işaretini değiştirir; noktalar karşı tarafa aynalanır.',
  'f(−x)’te değişen apsistir: x = −2 için f(2) = 7 olur.',
  [('(3, −5) noktası f üzerindedir. y = −f(x) grafiğinde hangi nokta bulunur?', '(3, 5)'),
   ('f(x) = 2x + 6 ise y = f(−x) grafiği x eksenini hangi apsiste keser?', '3'),
   ('f(x) = x² − 6x + 8 ve g(x) = −f(−x) ise g’nin tepe noktası nedir?', '(−3, 1)')]),
 ('y = f(kx) grafiği, f’nin x’te aldığı değeri x/k’de alır; k · f(x) ise yalnız yüksekliği değiştirir.',
  'f(2x) = f(8) olması için x = 4 gerekir.',
  [('(3, 4) noktası f üzerindedir. y = 2f(x) grafiğinde hangi nokta bulunur?', '(3, 8)'),
   ('f’nin tanım kümesi [−6, 9] ise f(3x)’in tanım kümesi nedir?', '[−2, 3]'),
   ('f(x) = 0 denkleminin köklerinin toplamı 12 ise f(2x) = 0 denkleminin köklerinin toplamı kaçtır?', '6')]),
 ('|f(x)| negatif y’leri pozitif yapar. f(|x|)’te x ile −x aynı sayıya dönüştüğü için iki taraf aynı görünür.',
  'Mutlak değeri 5 olan iki sayı vardır: 5 ve −5.',
  [('f(x) = x − 7 ise |f(x)| = 2 denkleminin köklerinin toplamı kaçtır?', '14'),
   ('f(x) = 2x − 8 ise f(|x|) = 0 denkleminin kökleri nelerdir?', '−4 ve 4'),
   ('|x² − 4| = 3 denkleminin kaç farklı reel kökü vardır?', '4')]),
 ('a(x − r)² + k yazımında kare en az 0’dır; a pozitifse en küçük, negatifse en büyük değer x = r’de oluşur.',
  '−b/2a en küçük değer değil, onu veren x’tir.',
  [('f(x) = x² − 6x + 11 fonksiyonunun en küçük değeri kaçtır?', '2'),
   ('Tepesi (2, −3) olan parabol (0, 5) noktasından geçiyorsa a kaçtır?', '2'),
   ('f(x) = −x² + 4x + c fonksiyonunun en büyük değeri 9 ise c kaçtır?', '5')]),
 ('Parabol tepenin iki yanında tek yönde gider; aralıktaki en büyük ve en küçük değer ya tepede ya uçlarda çıkar.',
  'x = 5 aralıkta değildir; ona en yakın uç x = 3’tür.',
  [('Toplamları 10 olan iki sayının çarpımı en çok kaçtır?', '25'),
   ('f(x) = x² − 4x + 1 fonksiyonunun [0, 5] aralığındaki en büyük değeri kaçtır?', '6'),
   ('Bir kenarı duvar olan dikdörtgen bahçenin üç kenarına 40 m tel çekiliyor. Alan en çok kaç m² olur?', '200')]),
 ('Kesişim noktasında iki grafiğin y’si aynıdır; eşitlikten çıkan denklemin kök sayısı ortak nokta sayısıdır.',
  'Δ’ya bakmadan önce bütün terimler bir tarafta toplanır.',
  [('y = x² ile y = 3x + 4 grafiklerinin kesişim apsisleri nelerdir?', '−1 ve 4'),
   ('y = x² + k parabolü y = 4x doğrusuna teğet ise k kaçtır?', '4'),
   ('y = mx − 1 doğrusu y = x² − x + 3 parabolüne teğet ve m &gt; 0 ise m kaçtır?', '3')]),
 ('f(a) = b ise f⁻¹(b) = a’dır. Her noktanın koordinatları yer değiştirir; bu da y = x’e göre yansımadır.',
  'Ters fonksiyon çarpmaya göre ters değildir; 4 eklemenin tersi 4 çıkarmaktır.',
  [('f bire bir ve örten, grafiği (2, 5) noktasından geçiyor. f⁻¹(5) kaçtır?', '2'),
   ('f(x) = 2x − 8 ise y = f⁻¹(x) grafiği y eksenini hangi noktada keser?', '(0, 4)'),
   ('f’nin kökleri yalnız 2 ve 6, g(x) = x + 1 ise (f ∘ g)(x) = 0 köklerinin toplamı kaçtır?', '6')]),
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


def sk_g(f, a, b, x0, x1, y0, y1, bx, by, renk=MAVI):
    g = Graf(x0, x1, y0, y1, bx, by, pay=12)
    g.egri(f, a, b, renk)
    return g


def sk_isx(g, *p):
    """x ekseni üzerindeki sayılar: (x, dx) — eğriyle çakışmasın diye yana kaydırılır."""
    for x, dx in p:
        g.nokta(x, 0)
        g.yazi(x, 0, str(x).replace('-', '−'), '#222', 11, dx=dx, dy=14)

g = sk_g(lambda x: abs(x - 2) - 5, -4, 8, -4.6, 9, -6, 2, 10, 9)
g.nokta(2, -5); g.kilavuz(2, -5); g.isaret_x(2, ust=True); g.isaret_y(-5)
sk_koy(1, 2, 'Şekildeki grafik y = |x|’in ötelenmişidir. Kuralı nedir?', g.svg())
f_ = lambda x: abs(x * x - 4)
g = sk_g(f_, -3.1, 3.1, -3.8, 4.2, -1, 6.5, 22, 13)
g.parca((-3.5, 3), (3.5, 3), TURUNCU, 2); g.yazi(3.5, 3, 'y = 3', TURUNCU, 11, 'start', dx=-4, dy=-5)
sk_isx(g, (-2, -9), (2, 9))
assert sum(1 for i in range(-3500, 3500) if (f_(i / 1000) - 3) * (f_((i + 1) / 1000) - 3) < 0 or f_(i / 1000) == 3) == 4
sk_koy(4, 3, 'Şekilde y = |x² − 4| grafiği ve y = 3 doğrusu veriliyor. |x² − 4| = 3 kaç farklı köke sahiptir?', g.svg())
f_ = lambda x: 2 * (x - 2) ** 2 - 3
assert f_(0) == 5
g = sk_g(f_, -.2, 4.2, -1, 5, -4.4, 7, 27, 11)
g.nokta(2, -3); g.nokta(0, 5); g.kilavuz(2, -3); g.isaret_x(2, ust=True); g.isaret_y(-3); g.isaret_y(5)
sk_koy(5, 2, 'Şekildeki parabolün tepesi (2, −3)’tür ve (0, 5)’ten geçer. y = a(x − 2)² − 3 ise a kaçtır?', g.svg())
assert max(x * (40 - 2 * x) for x in range(41)) == 200
sk_koy(6, 3, 'Duvar kenarına, üç kenarı 40 m telle çevrilen dikdörtgen bahçe yapılıyor. Alan en çok kaç m² olur?', sk_svg(130, 92,
       '<rect x="10" y="8" width="110" height="10" fill="#c9cfe8"/>', sk_t(65, 17, 'duvar', LACIVERT, 10),
       '<rect x="30" y="18" width="70" height="55" fill="#eef1ff"/>', sk_p('M30 18V73H100V18', TURUNCU, 2.4),
       sk_t(21, 50, 'x', TURUNCU), sk_t(109, 50, 'x', TURUNCU), sk_t(65, 87, '40 − 2x', TURUNCU, 11)))
g = sk_g(lambda x: x * x, -2.4, 4.3, -3, 5.6, -1.5, 19, 20, 5.5)
g.parca((-1.5, -.5), (4.6, 17.8), TURUNCU, 2)
g.nokta(-1, 1, '#222'); g.nokta(4, 16, '#222')
g.yazi(-1, 1, 'A', LACIVERT, 12, dx=-3, dy=-8); g.yazi(4, 16, 'B', LACIVERT, 12, dx=-10, dy=-2)
g.yazi(-2.4, 8, 'y = x²', MAVI, 11, 'middle', dx=2, dy=-2); g.yazi(2.6, 8, 'y = 3x + 4', TURUNCU, 11, 'start', dx=8, dy=8)
sk_koy(7, 1, 'Şekildeki A ve B kesişim noktalarının apsisleri nelerdir?', g.svg())
g = sk_g(lambda x: x + 3 + .15 * (x - 2) ** 2 * (1 if x > 2 else 0), -2.5, 3.4, -3.6, 4.4, -.8, 7, 18, 12)
g.nokta(2, 5); g.kilavuz(2, 5); g.isaret_x(2); g.isaret_y(5)
g.yazi(3.4, 6.7, 'f', MAVI, 13, 'start', dx=4)
sk_koy(8, 1, 'Şekilde bire bir ve örten f’nin grafiği veriliyor. f⁻¹(5) kaçtır?', g.svg())

yaz_ozet(D, PID, 'Fonksiyonlar 2',
    ['Öteleme', 'Yansıma', 'Genişleme ve daralma', '|f(x)| ve f(|x|)', 'İkinci dereceden fonksiyon',
     'Maksimum–minimum', 'Parabol ve doğru', 'Bileşke ve ters'],
    [sayfa(b, e) for b, e in zip([B1, B2, B3, B4, B5, B6, B7, B8], EK)], sinav='AYT')
