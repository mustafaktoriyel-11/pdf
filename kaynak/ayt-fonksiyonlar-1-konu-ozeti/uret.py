"""AYT Fonksiyonlar 1 konu özeti (mavi tema, 8 kutu, 4 sayfa). Kullanım: python3 uret.py  ->  konu-ozeti.html"""
import os, sys, math
from fractions import Fraction
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.dont_write_bytecode = True
from ayt_ozet import *

PID = 'ayt-fonksiyonlar-1-konu-ozeti'
tara = lambda a, b, n=1000: [a + (b - a) * i / (n * 1.0) for i in range(n + 1)]


def yumusak(noktalar):
    """Verilen ardışık noktalardan geçen, her parçada tek yönlü eğri."""
    def f(x):
        for (a, ya), (b, yb) in zip(noktalar, noktalar[1:]):
            if a - 1e-9 <= x <= b + 1e-9:
                return ya + (yb - ya) * (1 - math.cos(math.pi * (x - a) / (b - a))) / 2
    return f


# ================= 1. Tanım ve görüntü =================
N = [(-3, 1), (-1, 4), (2, -2), (5, 2)]
f = yumusak(N)
assert min(map(f, tara(-3, 5))) == -2 and max(map(f, tara(-3, 5))) == 4
g = Graf(-4, 8, -3.7, 4.7, 33, 12.5)
g.egri(f, -3, 5)
for x, y in ((-3, 1), (5, 2)):
    g.cizgi_px(g.X(x), g.Y(y), g.X(x), g.Y(-3), GRI, 1, True)
for x, y in ((-1, 4), (2, -2)):
    g.cizgi_px(g.X(x), g.Y(y), g.X(6), g.Y(y), GRI, 1, True)
g.nokta(-3, 1); g.nokta(5, 2, bos=True); g.nokta(-1, 4); g.nokta(2, -2)
g.parca((-3, -3), (5, -3), MAVI, 4); g.nokta(-3, -3); g.nokta(5, -3, bos=True)
g.parca((6, -2), (6, 4), TURUNCU, 4); g.nokta(6, -2, TURUNCU); g.nokta(6, 4, TURUNCU)
g.yazi(-3, -3, '−3', '#222', 12, dy=18); g.yazi(5, -3, '5', '#222', 12, dy=18)
g.yazi(.9, -3, 'tanım', MAVI, 13, dy=18)
g.yazi(6, 4, '4', '#222', 12, 'start', dx=10, dy=4); g.yazi(6, -2, '−2', '#222', 12, 'start', dx=10, dy=4)
g.yazi(6, 1, 'görüntü', TURUNCU, 13, 'start', dx=8, dy=-6)
G1 = g.svg()

l = lambda x: 3 - 2 * x                      # [−1, 4) üzerinde
assert l(-1) == 5 and l(4) == -5
q = lambda x: -x * x + 6 * x - 4
v = [q(x) for x in tara(0, 5)]
assert yakin(min(v), -4) and yakin(max(v), 5) and -4 + 5 == 1
B1 = kutu(1, 'Tanım ve Görüntü Kümesi',
    'x’e izdüşüm tanım, y’ye izdüşüm görüntü. Dolu nokta dâhil, boş hariç.', G1,
    ornek(1, 'f: [−1, 4) → ℝ, f(x) = 3 − 2x fonksiyonunun görüntü kümesi nedir?',
          ['f(−1) = 5 (dâhil), f(4) = −5 (hariç)', 'Azalan: uçlar yer değiştirir.'], '(−5, 5]'),
    ornek(2, 'f: [0, 5] → [m, n], f(x) = −x² + 6x − 4 örten ise m + n kaçtır?',
          ['Uçlar: f(0) = −4, f(5) = 1', 'Tepe: f(3) = 5, yani m = −4, n = 5'], '1'),
    hata('Parabolde görüntü kümesi', 'Yalnız uçlara bakmak', 'Uçlar + aralıktaki tepe'))

# ================= 2. Artan – azalan =================
N = [(-4, 0), (-2, 3), (1, -2), (4, 2)]
f = yumusak(N)
g = Graf(-5, 5.4, -3.2, 4.2, 33, 14)
g.egri(f, -4, -2, YESIL, 3); g.egri(f, -2, 1, KIRMIZI, 3); g.egri(f, 1, 4, YESIL, 3)
g.kilavuz(-2, 3); g.kilavuz(1, -2)
for p in N: g.nokta(*p)
g.isaret_x(-2); g.isaret_x(1, ust=True)
g.yazi(-2, 3, 'maksimum', LACIVERT, 12, dy=-10)
g.yazi(1, -2, 'minimum', LACIVERT, 12, dx=10, dy=19)
g.yazi(-3.2, 1.8, 'artan', YESIL, 13, 'end', dx=-3)
g.yazi(0, 1.6, 'azalan', KIRMIZI, 13, 'start', dx=12)
g.yazi(3, -.9, 'artan', YESIL, 13, 'start', dx=6)
G2 = g.svg()

assert max(x for x in range(-50, 51) if 2 * x - 1 < x + 4) == 4
k = 3; assert 6 - 2 * k == 0 and (6 - 2 * k) * 10 + k == 3
B2 = kutu(2, 'Artan – Azalan, Maksimum – Minimum',
    'x₁ &lt; x₂ iken f(x₁) &lt; f(x₂): artan; f(x₁) &gt; f(x₂): azalan. Maks ve min y değeridir.<br>f(x) = ax + b: a &gt; 0 artan, a &lt; 0 azalan, a = 0 sabit.',
    G2,
    ornek(1, 'f, ℝ’de azalandır. f(2x − 1) &gt; f(x + 4) sağlayan en büyük x tam sayısı kaçtır?',
          ['Azalan: yön değişir, 2x − 1 &lt; x + 4', 'x &lt; 5'], '4'),
    ornek(2, 'f(x) = (6 − 2k)x + k sabit fonksiyon ise f(10) kaçtır?',
          ['Sabit: 6 − 2k = 0, k = 3', 'f(x) = 3'], '3'),
    hata('En yüksek noktası (−2, 3) olan grafik', 'Maksimum değer −2', 'Maksimum değer 3'))

# ================= 3. Ortalama değişim hızı =================
p = lambda x: x * x / 5 + 1
a, b = 1, 5
g = Graf(-1.6, 6.6, -1, 7.2, 34, 24)
g.egri(p, 0, 5.4)
g.parca((a, p(a)), (b, p(b)), TURUNCU, 2.2)
for x, ad, yad in ((a, 'a', 'f(a)'), (b, 'b', 'f(b)')):
    g.kilavuz(x, p(x)); g.cizgi_px(g.X(0), g.Y(p(x)), g.X(x), g.Y(p(x)), GRI, 1, True)
    g.isaret_x(x, ad); g.isaret_y(p(x), yad); g.nokta(x, p(x))
g.yazi(a, p(a), 'A', LACIVERT, 13, dx=-3, dy=-10); g.yazi(b, p(b), 'B', LACIVERT, 13, dx=-10, dy=-7)
g.yazi(3.2, 2.2, 'eğim', TURUNCU, 13, 'start', dx=4)
G3 = g.svg()

assert (7 ** 2 - 2 ** 2) / (7 - 2) == 9
assert (18 - 10) / (3 - 1) == 4 and (26 - 18) / (7 - 3) == 2
assert (15 - 3) / (5 - 1) == 3
B3 = kutu(3, 'Ortalama Değişim Hızı', 'y’deki değişimin x’teki değişime oranı: AB doğrusunun eğimi.',
    yandan((f"{kesir('f(b) − f(a)', 'b − a')}", 'A(a, f(a))', 'B(b, f(b))'), G3),
    ornek(1, 'f(x) = x² fonksiyonunun [2, k] aralığındaki ortalama değişim hızı 9 ise k kaçtır? (k &gt; 2)',
          [kesir('k² − 4', 'k − 2') + ' = k + 2', 'k + 2 = 9'], '7'),
    ornek(2, 'Bir fidanın boyu 1., 3. ve 7. haftada 10, 18, 26 cm’dir. [1, 3]’teki ortalama büyüme hızı, [3, 7]’dekinin kaç katıdır?',
          [f"{kesir('18 − 10', '3 − 1')} = 4, &nbsp; {kesir('26 − 18', '7 − 3')} = 2"], '2'),
    hata('f(1) = 3, f(5) = 15, [1, 5] aralığı', '15 − 3 = 12', f"{kesir(12, 4)} = 3"))

# ================= 4. f(x) = k ve işaret =================
N = [(-3, -2), (-1, 3), (1, -1), (3, 2.6)]
f = yumusak(N)
k = 1.4
assert sum((f(u) - k) * (f(w) - k) < 0 for u, w in zip(tara(-3, 3, 601), tara(-3, 3, 601)[1:])) == 3
g = Graf(-3.6, 4.9, -3, 4, 30, 23)
g.egri(f, -3, 3)
g.parca((-3.4, k), (3.6, k), TURUNCU, 1.8, True)
for u, w in ((-3, -1), (-1, 1), (1, 3)):
    lo, hi = u, w
    for _ in range(60):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if (f(m) - k) * (f(lo) - k) > 0 else (lo, m)
    g.nokta(lo, k, TURUNCU)
g.yazi(3.6, k, 'y = k', TURUNCU, 12, 'start', dx=2, dy=4)
G4 = g.svg()
fp = lambda x: .5 * x * x - 2
gl = lambda x: .5 * x + 1
assert yakin(fp(-2), gl(-2)) and yakin(fp(3), gl(3))
g = Graf(-3.8, 4.4, -3, 4, 30, 23)
g.egri(fp, -3.3, 3.4)
g.parca((-3.4, gl(-3.4)), (4, gl(4)), TURUNCU, 2.4)
for x in (-2, 3): g.kilavuz(x, gl(x)); g.nokta(x, gl(x), LACIVERT)
g.isaret_x(-2, 'c'); g.isaret_x(3, 'd')
g.yazi(-3.3, fp(-3.3), 'f', MAVI, 14, 'end', dx=-7, dy=4, egik=True)
g.yazi(4, gl(4), 'g', TURUNCU, 14, 'start', dx=6, dy=4, egik=True)
G5 = g.svg()

assert [x for x in range(-20, 21) if x * x < x + 6] == [-1, 0, 1, 2]
assert 2 * 3 + 1 == 7
B4 = kutu(4, 'f(x) = k ve İşaret İnceleme',
    'f(x) &gt; 0: grafik x ekseninin üstünde; f(x) &lt; 0: altında. f(x) &gt; g(x): f, g’nin üstünde.<br>Çift fonksiyonda pozitif kökleri 2’yle çarp; x = 0 kökse bir kez say.',
    yanyana((G4, 'f(x) = k: kök sayısı = kesişim sayısı'), (G5, 'c &lt; x &lt; d iken f(x) &lt; g(x)')),
    ornek(1, 'y = x² grafiği y = x + 6 doğrusunun altında kalırken x kaç tam sayı değeri alır?',
          ['x² − x − 6 &lt; 0', '−2 &lt; x &lt; 3: −1, 0, 1, 2'], '4'),
    ornek(2, 'f çift fonksiyon, f(0) = 0 ve f(x) = 0’ın tam 3 pozitif kökü var. Toplam kaç reel kökü vardır?',
          ['Negatif kökler de 3 tane.', '3 + 3 + 1 (x = 0)'], '7'),
    hata('f(x) &gt; 0 ne demek?', 'Grafik yükseliyor', 'Grafik x ekseninin üstünde'))

# ================= 5. En geniş tanım kümesi =================
tablo = ('<table class="tb"><tr><th>İfade</th>'
         f"<td>{kesir('A', 'B')}</td><td>{kok('A', '2n')}</td><td>{kesir('A', kok('B', '2n'))}</td><td>{kok('A', '2n+1')}</td></tr>"
         '<tr><th>Koşul</th><td><b>B ≠ 0</b></td><td><b>A ≥ 0</b></td><td><b>B &gt; 0</b></td><td><b>kökten koşul gelmez</b></td></tr></table>')
assert [x for x in (0, 5) if x * x - 5 * x == 0] == [0, 5]
dk = [x for x in range(-30, 31) if x - (-1) >= 0 and 6 - x >= 0]
assert (dk[0], dk[-1]) == (-1, 6) and dk[0] * dk[-1] == -6
B5 = kutu(5, 'En Geniş Tanım Kümesi', 'Tanımsız yapan x’leri at; birden fazla koşul varsa kesişimini al.',
    tablo + formul('<span>ax² + bx + c (a ≠ 0) hiç sıfır olmaz ⇔ Δ &lt; 0</span>')
    + formul(f"<span>f(x) = {kesir('ax + b', 'cx + d')} (c ≠ 0, ad ≠ bc)</span>",
             f"<span>Tanım: ℝ − {{−{kesir('d', 'c')}}} &nbsp; Görüntü: ℝ − {{{kesir('a', 'c')}}}</span>"),
    ornek(1, f"f(x) = {kesir(kok('x − 2', 3), 'x² − 5x')} fonksiyonunun en geniş tanım kümesi nedir?",
          ['Küp kök koşul getirmez.', 'x² − 5x ≠ 0, x ≠ 0 ve x ≠ 5'], 'ℝ − {0, 5}'),
    ornek(2, f"f(x) = {kok('x − a')} + {kok('b − x')} fonksiyonunun en geniş tanım kümesi [−1, 6] ise a · b kaçtır?",
          ['x ≥ a ve x ≤ b, yani [a, b]', 'a = −1, b = 6'], '−6'),
    hata(f"{kesir(1, kok('x + 2'))} tanım kümesi", 'x ≥ −2', 'x &gt; −2'))

# ================= 6. Parçalı fonksiyon =================
p1 = lambda x: .5 * x + 2
p2 = lambda x: .5 * (x - 2) ** 2 + 1
g = Graf(-3.8, 6.2, -.8, 6, 36, 22)
g.egri(p1, -3, 2); g.egri(p2, 2, 5, TURUNCU)
g.kilavuz(2, p1(2)); g.isaret_x(2, 'c')
g.nokta(2, p1(2), bos=True); g.nokta(2, p2(2), TURUNCU)
g.yazi(-1.6, p1(-1.6), 'y = g(x)', MAVI, 13, 'end', dy=-12)
g.yazi(4.3, p2(4.3), 'y = h(x)', TURUNCU, 13, 'end', dx=-10)
G6 = g.svg()

pa = lambda x, k=8: x + k if x < 2 else 3 * x - 1
assert pa(0) == pa(3) == 8
pb = lambda x: -x if x < 0 else 2 * x - 1
assert [x for x in range(-30, 31) if pb(x) <= 5] == list(range(-5, 4))
B6 = kutu(6, 'Parçalı Fonksiyon',
    'Önce x’in aralığını bul, yalnız o kuralı kullan.<br>Bileşkede içten dışa git; f(a) = k için her parçayı ayrı çöz, aralığı denetle.',
    yandan((f"<span>f(x) = {parcali(('g(x)', 'x &lt; c'), ('h(x)', 'x ≥ c'))}</span>", 'f(c) = h(c)'), G6),
    ornek(1, f"f(x) = {parcali(('x + k', 'x &lt; 2'), ('3x − 1', 'x ≥ 2'))} ve f(0) = f(3) ise k kaçtır?",
          ['0 &lt; 2: f(0) = k', '3 ≥ 2: f(3) = 8'], 'k = 8'),
    ornek(2, f"f(x) = {parcali(('−x', 'x &lt; 0'), ('2x − 1', 'x ≥ 0'))} için f(x) ≤ 5 olan kaç x tam sayısı vardır?",
          ['x &lt; 0: −5 ≤ x &lt; 0', 'x ≥ 0: 0 ≤ x ≤ 3'], '9'),
    hata(f"{parcali(('2x', 'x &lt; 3'), ('x + 1', 'x ≥ 3'))} ise f(3)", '2 · 3 = 6', '3 + 1 = 4'))

# ================= 7. Mutlak değer =================
g = Graf(-1.6, 6.4, -2.8, 3.6, 29, 22)
a, b = 2.5, -1.8
g.egri(lambda x: a - x + b, -.8, a); g.egri(lambda x: x - a + b, a, 5.8)
g.kilavuz(a, b); g.isaret_x(a, 'a', ust=True)
g.cizgi_px(g.X(0), g.Y(b), g.X(a), g.Y(b), GRI, 1, True); g.isaret_y(b, 'b'); g.nokta(a, b)
g.yazi(a, b, '(a, b)', LACIVERT, 13, dy=19)
Ga = g.svg()
h = lambda x: abs(x + 1) + abs(x - 3)
g = Graf(-3.2, 5.6, -.8, 7.6, 29, 17)
g.egri(h, -2.5, 4.5, n=140)
for x, ad in ((-1, 'a'), (3, 'b')):
    g.kilavuz(x, h(x)); g.isaret_x(x, ad); g.nokta(x, h(x))
g.yazi(1, 4, '|a − b|', TURUNCU, 13, dx=5, dy=-9)
Gb = g.svg()

assert abs(0 - 3) - 2 == 1
kok7 = [x / 2 for x in range(-100, 101) if abs(x / 2 - 2) + abs(x / 2 - 7) == 9]
assert kok7 == [0, 9] and sum(kok7) == 9
B7 = kutu(7, 'Mutlak Değerli Fonksiyonlar', '|x − a|, x’in a’ya uzaklığıdır: grafik V biçiminde kırılır.',
    yanyana((Ga, 'y = |x − a| + b'), (Gb, 'y = |x − a| + |x − b|, en az |a − b|'))
    + formul('<span>k ≥ 0: |A| = k ⇔ A = ±k</span>', '<span>|A| ≤ k ⇔ −k ≤ A ≤ k</span>'),
    ornek(1, 'y = |x − a| + b grafiğinin kırılma noktası (3, −2) ise grafik y eksenini hangi noktada keser?',
          ['y = |x − 3| − 2', 'x = 0: y = 3 − 2 = 1'], '(0, 1)'),
    ornek(2, '|x − 2| + |x − 7| = 9 denkleminin köklerinin toplamı kaçtır?',
          ['2 ile 7 arasında toplam 5’tir.', 'İki yana (9 − 5) : 2 = 2 çık: 0 ve 9'], '9'),
    hata('|x − 1| = −3', 'x = −2 veya x = 4', 'Çözüm yok'))

# ================= 8. Bileşke, ters, periyot =================
t1 = lambda x: 2 * x - 2
ti = lambda x: x / 2 + 1
assert t1(3) == 4 and ti(4) == 3
g = Graf(-1.4, 6.2, -1.4, 6.2, 21)
g.egri(t1, .4, 4); g.egri(ti, -1, 5.6, TURUNCU)
g.parca((-1, -1), (5.6, 5.6), GRI, 1.3, True)
g.nokta(3, 4); g.nokta(4, 3, TURUNCU)
g.yazi(3, 4, '(a, b)', MAVI, 12, 'end', dx=-8, dy=-2); g.yazi(4, 3, '(b, a)', TURUNCU, 12, 'start', dx=2, dy=17)
g.yazi(5.6, 5.6, 'y = x', GRI, 12, 'middle', dx=8, dy=-6)
g.yazi(4, 6, 'f', MAVI, 14, 'end', dx=-8, dy=4, egik=True)
g.yazi(5.6, ti(5.6), 'f⁻¹', TURUNCU, 14, 'start', dx=4, dy=8, egik=True)
Gc = g.svg()
TK = [(0, 0), (1, 2.4), (3, 1), (4, 0)]
def zz(x):
    x %= 4
    for (a, ya), (b, yb) in zip(TK, TK[1:]):
        if a <= x <= b: return ya + (yb - ya) * (x - a) / (b - a)
assert all(yakin(zz(x + 4), zz(x)) for x in tara(0, 4, 40))
g = Graf(-.8, 9, -2, 3.4, 27, 24)
for s0 in (0, 4):
    for (a, ya), (b, yb) in zip(TK, TK[1:]): g.parca((a + s0, ya), (b + s0, yb))
g.isaret_x(4, 'T'); g.isaret_x(8, '2T')
g.parca((0, -1.3), (4, -1.3), TURUNCU, 1.8)
for x, d in ((0, 1), (4, -1)):
    g.g.append(f'<path d="M{g.X(x)} {g.Y(-1.3)}l{8*d} -4v8z" fill="{TURUNCU}"/>')
g.yazi(2, -1.3, 'periyot T', TURUNCU, 12, dy=16)
Gp = g.svg()

fb = lambda x: 2 * x + 3
assert [y for y in range(-50, 51) if fb(y) == 6 * 2 - 1] == [4]
F = {3: 7, 7: 1}; ters = {w: u for u, w in F.items()}
assert ters[ters[1]] == 3
assert 19 % 5 == 4 and 19 // 5 == 3
B8 = kutu(8, 'Bileşke, Ters ve Periyot',
    '(f ∘ g)(a) = f(g(a)): önce içteki; f ∘ g ile g ∘ f genelde farklıdır.<br>f bire bir ve örtense f(a) = b ⇔ f⁻¹(b) = a (f⁻¹, 1/f değildir).<br>Periyot T &gt; 0: f(x + T) = f(x); x’i T’ye böl, kalana bak.',
    yanyana((Gc, 'f ile f⁻¹, y = x’e göre simetrik'), (Gp, 'Aynı desen her T birimde tekrar eder')),
    ornek(1, 'f(x) = 2x + 3 ve (f ∘ g)(x) = 6x − 1 ise g(2) kaçtır?',
          ['f(g(2)) = 11', '2 · g(2) + 3 = 11'], '4'),
    ornek(2, 'f: ℝ → ℝ bire bir örten, f(3) = 7 ve f(7) = 1’dir. f⁻¹(f⁻¹(1)) kaçtır?',
          ['f(7) = 1, yani f⁻¹(1) = 7', 'f(3) = 7, yani f⁻¹(7) = 3'], '3'),
    hata('Periyot T = 5 ise f(19)', 'f(3) (bölüm)', 'f(4) (kalan)'))

yaz(D, PID, 'Fonksiyonlar 1', 'Fonksiyonlar 1 – Konu Özeti',
    ['Tanım ve görüntü', 'Artan–azalan', 'Değişim hızı', 'İşaret inceleme', 'Tanım kümesi',
     'Parçalı fonksiyon', 'Mutlak değer', 'Bileşke ve ters'],
    '',
    'FONKSİYONLAR 1', [[B1, B2], [B3, B4], [B5, B6], [B7, B8]])
