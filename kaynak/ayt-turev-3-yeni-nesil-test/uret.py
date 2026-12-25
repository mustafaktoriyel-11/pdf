"""AYT Türev 3 testi. Kullanım: python3 uret.py && python3 ../bas.py test.html cikti.pdf"""
import os, re, sys
from math import sqrt, hypot
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak')); sys.dont_write_bytecode = True
from ayt_test import *

T = Test('ayt-turev-3-yeni-nesil-test', 'Türev 3',
         ['En büyük–en küçük', 'Optimizasyon', 'İkinci türev', 'Çukurluk', 'Büküm noktası', 'f–f′–f″',
          'Hareket'], sure=50)


# ---------- yardımcılar ----------
def kucult(svg, k=.82):
    """Şekli oranını bozmadan küçültür (viewBox aynı kalır)."""
    return re.sub(r'width="([\d.]+)" height="([\d.]+)">',
                  lambda z: f'width="{float(z[1]) * k:g}" height="{float(z[2]) * k:g}">', svg)


_soru = T.soru


def _kucuk_soru(metin, siklar, **kw):
    if kw.get('sekil'):
        kw['sekil'] = kucult(kw['sekil'])
    _soru(kucult(metin), siklar, **kw)


T.soru = _kucuk_soru


def d1(f, x, h=1e-5):
    return (f(x + h) - f(x - h)) / (2 * h)


def d2(f, x, h=1e-4):
    return (f(x + h) - 2 * f(x) + f(x - h)) / h ** 2


def aralik(a, b, n=20000):
    return [a + (b - a) * i / n for i in range(n + 1)]


def enk(f, a, b):
    """[a, b] üzerinde f'yi en küçük yapan nokta (tarama + daraltma)."""
    x = min(aralik(a, b, 2000), key=f); h = (b - a) / 2000
    for _ in range(4):
        x = min(aralik(max(a, x - h), min(b, x + h), 200), key=f); h /= 100
    return x


def enb(f, a, b):
    return enk(lambda x: -f(x), a, b)


def tam(x):
    return round(x) if abs(x - round(x)) < 1e-4 else x


def m(x):
    return str(x).replace('-', '−')


def sec(*degerler, yaz=m):
    """Sayısal şıklar küçükten büyüğe."""
    assert list(degerler) == sorted(degerler)
    return [(yaz(d), d) for d in degerler]


def kokler(f, a, b, n=997):
    """(a, b) içinde f'nin işaret değiştirdiği noktalar."""
    X = aralik(a, b, n)
    return [tam(enk(lambda t: abs(f(t)), p, q)) for p, q in zip(X, X[1:]) if f(p) * f(q) < 0]


ONC = ['Yalnız I', 'Yalnız II', 'I ve II', 'I ve III', 'I, II ve III']
KUME = [{1}, {2}, {1, 2}, {1, 3}, {1, 2, 3}]


def onc_sik(dogrular):
    return [(a, k == dogrular) for a, k in zip(ONC, KUME)]


# 1 — kapalı aralıkta grafik
dugum = [(-3, 1, 1.5), (-1, 3, 0), (2, -2, 0), (4, 4, 4)]


def f1(x):
    for (a, ya, ma), (b, yb, mb) in zip(dugum, dugum[1:]):
        if a <= x <= b:
            h = b - a; t = (x - a) / h
            return ((2*t**3 - 3*t*t + 1)*ya + (t**3 - 2*t*t + t)*h*ma + (-2*t**3 + 3*t*t)*yb + (t**3 - t*t)*h*mb)


g = Graf(-4, 4.9, -2.7, 4.7, 30, 24)
g.egri(f1, -3, 4, n=350)
for x, y, _ in dugum:
    g.kilavuz(x, y); g.nokta(x, y)
for x, ust in ((-3, False), (-1, False), (2, True), (4, False)):
    g.isaret_x(x, ust=ust)
g.cizgi_px(g.X(-3), g.Y(1), g.X(0), g.Y(1), GRI, 1, True); g.yazi(0, 1, '1', '#222', 12, 'end', dx=-7, dy=-4)
g.cizgi_px(g.X(-1), g.Y(3), g.X(0), g.Y(3), GRI, 1, True); g.isaret_y(3, sag=True)
g.cizgi_px(g.X(0), g.Y(4), g.X(4), g.Y(4), GRI, 1, True); g.isaret_y(4)
g.cizgi_px(g.X(0), g.Y(-2), g.X(2), g.Y(-2), GRI, 1, True); g.isaret_y(-2)
d = tam(f1(enb(f1, -3, 4))) + tam(f1(enk(f1, -3, 4)))
T.soru('Şekilde [−3, 4] aralığında tanımlı f fonksiyonunun grafiği verilmiştir.',
       sec(1, 2, 4, 5, 7), dogru=d, sekil=g.svg(),
       sor='Buna göre f’nin bu aralıktaki en büyük değeri ile en küçük değerinin toplamı kaçtır?',
       cozum='En büyük değer uç noktada f(4) = 4, en küçük değer f(2) = −2; toplam 2.')

# 2 — çukurluk
f2 = lambda x: x**3 - 3*x*x
r = kokler(lambda x: d2(f2, x), -9.5, 10)
assert r == [1] and d2(f2, 0) < 0 < d2(f2, 2)
T.soru('f(x) = x³ − 3x² fonksiyonunun grafiği aşağıdaki aralıkların hangisinde aşağı doğru çukurdur (konkavdır)?',
       [('(−∞, 0)', (None, 0)), ('(−∞, 1)', (None, 1)), ('(0, 2)', (0, 2)), ('(1, ∞)', (1, None)), ('(2, ∞)', (2, None))],
       dogru=(None, r[0]), cozum='f″(x) = 6x − 6 &lt; 0 → x &lt; 1.')

# 3 — hareket
s = lambda t: t**3 - 9*t*t + 20*t
t0 = kokler(lambda t: d2(s, t), 0.1, 9)[0]
T.soru('Doğrusal yolda hareket eden bir parçacığın t. saniyedeki konumu s(t) = t³ − 9t² + 20t (metre) ile veriliyor.',
       sec(-7, 0, 7, 9, 20), dogru=tam(d1(s, t0)), sor='İvmenin sıfır olduğu anda parçacığın hızı kaç m/s’dir?',
       cozum='a(t) = 6t − 18 = 0 → t = 3; v(3) = 27 − 54 + 20 = −7.')

# 4 — grafikte işaretler
f4 = lambda x: x**3 - 3*x
P = {'K': -1.5, 'L': -1, 'M': 0, 'N': .55, 'P': 1.5}
g = Graf(-2.6, 2.7, -2.7, 2.9, 44, 28)
g.egri(f4, -2.05, 2.05)
kay = {'K': (-11, -2), 'L': (0, -10), 'M': (10, -6), 'N': (-10, 12), 'P': (12, 9)}
for ad, x in P.items():
    g.nokta(x, f4(x)); g.yazi(x, f4(x), ad, dx=kay[ad][0], dy=kay[ad][1])
uyan = [ad for ad, x in P.items() if d1(f4, x) > 1e-3 and d2(f4, x) < -1e-3]
assert uyan == ['K']
T.soru('Şekilde f(x) = x³ − 3x fonksiyonunun grafiği üzerinde K, L, M, N ve P noktaları işaretlenmiştir.',
       [(a, a == uyan[0]) for a in 'KLMNP'], dogru=True, sekil=g.svg(),
       sor='Bu noktaların hangisinde f′(x) &gt; 0 ve f″(x) &lt; 0 olur?',
       cozum='Fonksiyon artan (f′ &gt; 0) ve eğri aşağı doğru çukur (f″ &lt; 0) olmalı: K.')

# 5 — f″ grafiği
f5 = lambda x: .35 * x * (x + 2) * (x - 2)**2
g = Graf(-3, 3.6, -3.8, 6.9, 40, 16)
g.egri(f5, -2.4, 3)
for x, dx in ((-2, -12), (0, 11), (2, 0)):
    g.nokta(x, 0); g.yazi(x, 0, m(x), '#222', 12, dx=dx, dy=16)
g.yazi(3, f5(3), 'f″', dx=13, dy=5)
buk = [x for x in (-2, 0, 2) if f5(x - .01) * f5(x + .01) < 0]
assert buk == [-2, 0]
T.soru('Şekilde bir f fonksiyonunun ikinci türevi olan f″ fonksiyonunun grafiği verilmiştir. Grafik x eksenine x = 2 noktasında teğettir.',
       sec(-4, -3, -2, 0, 2), dogru=sum(buk), sekil=g.svg(),
       sor='Buna göre f’nin büküm noktalarının apsisleri toplamı kaçtır?',
       cozum='f″ yalnız x = −2 ve x = 0’da işaret değiştirir; x = 2’de değiştirmez. Toplam −2.')

# 6 — büküm noktasından katsayı
cz = [(a, b) for a in range(-12, 13) for b in range(-12, 13)
      if abs(d2(lambda x: x**3 + a*x*x + b*x + 1, 1)) < 1e-3 and 1 + a + b + 1 == -2]
assert len(cz) == 1
T.soru('f(x) = x³ + ax² + bx + 1 fonksiyonunun grafiğinin büküm noktası (1, −2) olduğuna göre a + b toplamı kaçtır?',
       sec(-6, -4, -3, -2, 2), dogru=sum(cz[0]),
       cozum='f″(1) = 6 + 2a = 0 → a = −3; f(1) = a + b + 2 = −2 → a + b = −4.')

# 7 — kapalı aralık
f7 = lambda x: 2*x**3 - 3*x*x - 12*x + 5
d = tam(f7(enb(f7, -2, 3))) + tam(f7(enk(f7, -2, 3)))
T.soru('f(x) = 2x³ − 3x² − 12x + 5 fonksiyonunun [−2, 3] aralığındaki en büyük ve en küçük değerlerinin toplamı kaçtır?',
       sec(-14, -11, -7, -3, 12), dogru=d,
       cozum='f(−2) = 1, f(−1) = 12, f(2) = −15, f(3) = −4 → 12 + (−15) = −3.')

# 8 — f′ parabol
fp = lambda x: .6 * (x + 1) * (x - 3)
g = Graf(-2.4, 4.6, -3, 4, 36, 21)
g.egri(fp, -1.9, 3.9, TURUNCU)
for x, dx in ((-1, -12), (3, 11)):
    g.nokta(x, 0, TURUNCU); g.yazi(x, 0, m(x), '#222', 12, dx=dx, dy=16)
g.yazi(3.9, fp(3.9), 'f′', TURUNCU, dx=13, dy=6)
r = tam(enk(fp, -1, 3))
T.soru('Bir f fonksiyonunun türevi olan f′ fonksiyonunun grafiği, x eksenini −1 ve 3 apsisli noktalarda kesen aşağıdaki paraboldür.',
       sec(-1, 0, 1, 2, 3), dogru=r, sekil=g.svg(), sor='Buna göre f’nin büküm noktasının apsisi kaçtır?',
       cozum='Büküm, f′ fonksiyonunun ekstremum yaptığı noktadadır: parabolün tepe apsisi (−1 + 3)/2 = 1.')

# 9 — tablo + öncül
# I, II: ikinci türev testi; III: f″ = 0 büküm için yetmez (karşı örnek (x − 3)⁴).
karsi = lambda x: (x - 3)**4
assert abs(d1(karsi, 3)) < 1e-6 and abs(d2(karsi, 3)) < 1e-6 and d2(karsi, 2.9) > 0 < d2(karsi, 3.1)
veri = {-1: (0, -3), 2: (0, 5), 3: (0, 0)}
dk = {k for k, ok_ in ((1, veri[-1][0] == 0 and veri[-1][1] < 0), (2, veri[2][0] == 0 and veri[2][1] > 0)) if ok_}
T.soru('<p>İkinci türevi sürekli bir f fonksiyonu için bazı değerler tabloda verilmiştir.</p>'
       + tablo(['x', '−1', '2', '3'], ['f′(x)', '0', '0', '0'], ['f″(x)', '−3', '5', '0'])
       + '<p style="margin-top:6px">Buna göre aşağıdakilerden hangileri kesinlikle doğrudur?</p>'
       + onculler('x = −1’de f’nin yerel maksimumu vardır.', 'x = 2’de f’nin yerel minimumu vardır.',
                  'x = 3’te f’nin büküm noktası vardır.'),
       onc_sik(dk), dogru=True,
       cozum='f′ = 0 iken f″ &lt; 0 yerel maks, f″ &gt; 0 yerel min. f″(3) = 0 büküm için yetmez; işaret değişimi bilinmiyor.')

# 10 — bölmeli tarla
A = lambda x: x * (120 - 3*x)
c = Cizim(260, 150)
c.dik(10, 6, 240, 28, '#cfe6fb', '#cfe6fb'); c.yazi(130, 25, 'nehir', 12)
c.dik(46, 34, 168, 80, '#e9f7ee', 'none')
for x in (46, 130, 214):
    c.cizgi(x, 34, x, 114, YESIL, 2.6)
c.cizgi(46, 114, 214, 114, YESIL, 2.6)
for x in (33, 117, 227):
    c.yazi(x, 79, 'x')
c.yazi(130, 135, 'y')
T.soru('Nehir kıyısında dikdörtgen biçimli bir tarlanın nehre bakmayan üç kenarına tel çekilecek, ayrıca tarla nehre dik bir telle iki bölüme ayrılacaktır. Toplam 120 m tel kullanılacaktır.',
       sec(600, 900, 1000, 1200, 1800), dogru=tam(A(enb(A, 0, 40))), sekil=c.svg(),
       sor='Buna göre tarlanın alanı en fazla kaç m² olabilir?',
       cozum='3x + y = 120 → A = x(120 − 3x); A′ = 0 → x = 20, A = 20 · 60 = 1200.')

# 11
f11 = lambda x: x*x + 2*(12 - x)
T.soru('Toplamı 12 olan iki pozitif gerçel sayıdan birinin karesi ile diğerinin 2 katının toplamı en az kaçtır?',
       sec(11, 12, 20, 22, 23), dogru=tam(f11(enk(f11, 0, 12))),
       cozum='x² + 2(12 − x); türev 2x − 2 = 0 → x = 1, değer 1 + 22 = 23.')

# 12 — en büyük hız
s12 = lambda t: -t**3 + 6*t*t
v12 = lambda t: d1(s12, t)
T.soru('Bir asansörün t. saniyedeki konumu 0 ≤ t ≤ 4 için s(t) = −t³ + 6t² (metre) ile veriliyor. Buna göre asansörün ulaştığı en büyük hız kaç m/s’dir?',
       sec(9, 12, 16, 24, 32), dogru=tam(v12(enb(v12, 0, 4))),
       cozum='v(t) = −3t² + 12t; v′ = 0 → t = 2, v(2) = 12.')

# 13 — en dik nokta
y13 = lambda x: -x**3 + 3*x*x
g = Graf(-.6, 3.6, -.6, 4.8, 58, 28)
g.egri(y13, 0, 3)
g.isaret_x(3)
e13 = lambda x: d1(y13, x)
T.soru('Bir yolun yandan görünüşü, 0 ≤ x ≤ 3 için y = −x³ + 3x² eğrisiyle modellenmiştir.',
       sec(0, 1, 1.5, 2, 3, yaz=lambda v_: '3/2' if v_ == 1.5 else str(v_)), dogru=tam(e13(enb(e13, 0, 3))), sekil=g.svg(),
       sor='Buna göre yolun en dik yükseldiği noktada eğrinin eğimi kaçtır?',
       cozum='Eğim y′ = −3x² + 6x; en büyük değeri x = 1’de 3’tür.')

# 14 — f, f′, f″
F = lambda x: 1.5 * (x**3 / 3 - x)
F1 = lambda x: 1.5 * (x*x - 1)
F2 = lambda x: 3 * x
assert all(abs(d1(F, x) - F1(x)) < 1e-4 and abs(d1(F1, x) - F2(x)) < 1e-4 for x in (-2, -1, 0, .5, 2))
g = Graf(-3, 3, -5.4, 5.4, 46, 17)
g.egri(F2, -1.6, 1.6, KIRMIZI); g.egri(F, -2.3, 2.3, MAVI); g.egri(F1, -2, 2, YESIL)
g.yazi(-1.6, F2(-1.6), '1', KIRMIZI, dx=-10, dy=6)
g.yazi(2.3, F(2.3), '2', MAVI, dx=12, dy=4)
g.yazi(-2, F1(-2), '3', YESIL, dx=-10, dy=2)
no = {'f': 2, 'f′': 3, 'f″': 1}
d = (no['f'], no['f′'], no['f″'])
T.soru('Şekilde f, f′ ve f″ fonksiyonlarının grafikleri 1, 2 ve 3 numaralarıyla karışık olarak verilmiştir.',
       [(f'{a}, {b}, {c_}', (a, b, c_)) for a, b, c_ in ((1, 2, 3), (2, 1, 3), (2, 3, 1), (3, 1, 2), (3, 2, 1))],
       dogru=d, sekil=g.svg(), sor='Buna göre f, f′ ve f″ sırasıyla hangi numaralı grafiklerdir?',
       cozum='2’nin ekstremum noktalarında 3 sıfır olur; 3’ün tepe noktasında 1 sıfır olur: f = 2, f′ = 3, f″ = 1.')

# 15 — parametreli kapalı aralık
f15 = lambda x, k: x**3 - 12*x + k
ks = [k for k in range(-40, 41) if tam(f15(enk(lambda x: f15(x, k), 0, 3), k)) == -9]
assert ks == [7]
g15 = lambda x: f15(x, ks[0])
T.soru('f(x) = x³ − 12x + k fonksiyonunun [0, 3] aralığındaki en küçük değeri −9’dur. Buna göre f’nin bu aralıktaki en büyük değeri kaçtır?',
       sec(-2, 0, 2, 7, 16), dogru=tam(g15(enb(g15, 0, 3))),
       cozum='Kritik nokta x = 2: f(2) = k − 16 = −9 → k = 7. f(0) = 7, f(3) = −2; en büyük 7.')

# 16 — kutu
V = lambda x: x * (16 - 2*x) * (10 - 2*x)
W, H, k = 16 * 12, 10 * 12, 1.5 * 12
c = Cizim(260, 158)
ox, oy = 14, 8
c.dik(ox, oy, W, H, DOLGU)
for px in (ox, ox + W - k):
    for py in (oy, oy + H - k):
        c.g.append(f'<rect x="{px}" y="{py}" width="{k}" height="{k}" fill="#fff" stroke="{KIRMIZI}" stroke-width="1.4" stroke-dasharray="4 3"/>')
c.yazi(ox - 8, oy + 14, 'x'); c.yazi(ox + 9, oy + H + 17, 'x')
c.yazi(ox + W / 2, oy + H + 19, '16 cm'); c.yazi(ox + W + 6, oy + H / 2 + 4, '10 cm', hiza='start')
T.soru('Boyutları 16 cm ve 10 cm olan dikdörtgen bir kartonun köşelerinden kenar uzunluğu x cm olan eş kareler kesilip kalan parça katlanarak üstü açık bir kutu yapılıyor.',
       sec(96, 108, 128, 136, 144), dogru=tam(V(enb(V, 0, 5))), sekil=c.svg(),
       sor='Buna göre kutunun hacmi en fazla kaç cm³ olabilir?',
       cozum='V = x(16 − 2x)(10 − 2x); V′ = 4(3x² − 26x + 40) = 0 → x = 2, V = 144.')

# 17 — açık kutu
S = lambda x: x*x + 4 * x * (32 / (x*x))
T.soru('Kare tabanlı, üstü açık bir kutunun hacmi 32 cm³’tür. Buna göre kutunun yapımında kullanılan yüzeyin alanı en az kaç cm²’dir?',
       sec(32, 40, 48, 56, 64), dogru=tam(S(enk(S, .5, 20))),
       cozum='S = x² + 128/x; S′ = 0 → x = 4, S = 16 + 32 = 48.')

# 18 — ortalama maliyet
C = lambda x: x**3 - 12*x*x + 60*x
ort = lambda x: C(x) / x
T.soru('x birim ürünün toplam maliyeti C(x) = x³ − 12x² + 60x (bin TL) olan bir atölyede birim maliyet C(x)/x ile hesaplanıyor. Buna göre birim maliyet en az kaç bin TL olur?',
       sec(12, 24, 36, 48, 60), dogru=tam(ort(enk(ort, .1, 20))),
       cozum='C(x)/x = x² − 12x + 60; en küçük değeri x = 6’da 24’tür.')

# 19 — f′ grafiği + öncül
h = lambda x: .5 * (x + 1) * (x - 2)**2
g = Graf(-2.4, 4, -3.4, 4.6, 42, 20)
g.egri(h, -1.5, 3.4, TURUNCU)
for x, dx, dy in ((-1, -13, -7), (2, 0, 16)):
    g.nokta(x, 0, TURUNCU); g.yazi(x, 0, m(x), '#222', 12, dx=dx, dy=dy)
g.nokta(0, h(0), TURUNCU)
g.yazi(3.4, h(3.4), 'f′', TURUNCU, dx=13, dy=5)
o1 = h(-1.01) < 0 < h(-.99)
o2 = h(1.99) * h(2.01) < 0
o3 = kokler(lambda x: d1(h, x), -.73, 3.3) == [0, 2]
dk = {i for i, v_ in enumerate((o1, o2, o3), 1) if v_}
assert dk == {1, 3}
T.soru('<p>Şekilde f fonksiyonunun türevi olan f′ fonksiyonunun grafiği verilmiştir. f′ grafiği x = 0’da yerel maksimum yapmakta, x eksenine x = 2’de teğet olmaktadır.</p>'
       + f'<div class="sekil">{g.svg()}</div><p>Buna göre aşağıdakilerden hangileri doğrudur?</p>'
       + onculler('f’nin x = −1’de yerel minimumu vardır.', 'f’nin x = 2’de yerel ekstremumu vardır.',
                  'f’nin büküm noktalarının apsisleri 0 ve 2’dir.'),
       onc_sik(dk), dogru=True,
       cozum='f′, x = −1’de − → + geçer; x = 2’de işaret değiştirmez. f′ 0 ve 2’de ekstremum yapar: büküm.')

# 20 — toplam yol
s20 = lambda t: t**3 - 9*t*t + 24*t
X = aralik(0, 5, 5000)
yol = tam(sum(abs(s20(b) - s20(a)) for a, b in zip(X, X[1:])))
T.soru('Doğrusal yolda hareket eden bir aracın t. saniyedeki konumu s(t) = t³ − 9t² + 24t (metre) ile veriliyor. Buna göre araç ilk 5 saniyede toplam kaç metre yol alır?',
       sec(12, 16, 20, 24, 28), dogru=yol,
       cozum='v = 3(t − 2)(t − 4). s(0) = 0, s(2) = 20, s(4) = 16, s(5) = 20 → 20 + 4 + 4 = 28.')

# 21 — kâr
K = lambda x: -2*x**3 + 30*x*x - 96*x
T.soru('x yüz adet ürün satan bir şirketin kârı 1 ≤ x ≤ 9 için P(x) = −2x³ + 30x² − 96x (bin TL) ile veriliyor. Buna göre şirketin bu aralıkta elde edebileceği en büyük kâr kaç bin TL’dir?',
       sec(64, 96, 108, 128, 136), dogru=tam(K(enb(K, 1, 9))),
       cozum='P′ = −6(x − 2)(x − 8). P(1) = −68, P(8) = 128, P(9) = 108 → 128.')

# 22 — parabol altında kapı
y22 = lambda x: 12 - x*x
g = Graf(-4.3, 4.3, -1.2, 13.2, 30, 11)
kx = 1.3
g.g.append(f'<rect x="{g.X(-kx)}" y="{g.Y(y22(kx))}" width="{g.X(kx) - g.X(-kx):g}" height="{g.Y(0) - g.Y(y22(kx)):g}" fill="{DOLGU}" stroke="{MAVI}" stroke-width="2"/>')
g.cizgi_px(g.X(0), g.Y(0), g.X(0), g.Y(13.2) - 8, '#222', 1.2)
g.egri(y22, -sqrt(12), sqrt(12), LACIVERT)
g.yazi(2.2, 10, 'y = 12 − x²', LACIVERT, 12, 'start', dx=4)
a22 = lambda x: 2 * x * y22(x)
T.soru('Kesiti y = 12 − x² parabolü ile x ekseni arasında kalan bir tünele, alt kenarı x ekseninde, üst köşeleri parabol üzerinde olan dikdörtgen bir kapı yapılacaktır.',
       sec(32, 36, 40, 48, 64), dogru=tam(a22(enb(a22, 0, sqrt(12)))), sekil=g.svg(),
       sor='Buna göre kapının alanı en fazla kaç birimkare olabilir?',
       cozum='A = 2x(12 − x²); A′ = 24 − 6x² = 0 → x = 2, A = 4 · 8 = 32.')

# 23 — dik üçgende bina
c = Cizim(250, 170)
b, x0, y0 = 22, 48, 144   # birim = 22 px
c.cokgen([(x0, y0), (x0 + 8*b, y0), (x0, y0 - 6*b)], ACIK)
px = 3; py = 6 - .75 * px
c.dik(x0, y0 - py*b, px*b, py*b)
c.yazi(x0 - 14, y0 - 3*b + 4, '6 m', hiza='end'); c.yazi(x0 + 4*b, y0 + 19, '8 m')
a23 = lambda x: x * (6 - .75 * x)
T.soru('Dik kenarları 6 m ve 8 m olan dik üçgen biçimli bir arsaya, iki kenarı dik kenarlar üzerinde ve bir köşesi hipotenüs üzerinde olan dikdörtgen tabanlı bir bina yapılacaktır.',
       sec(12, 15, 16, 18, 24), dogru=tam(a23(enb(a23, 0, 8))), sekil=c.svg(),
       sor='Buna göre binanın taban alanı en fazla kaç m² olabilir?',
       cozum='Kenarlar x ve 6 − 3x/4; A′ = 6 − 3x/2 = 0 → x = 4, A = 4 · 3 = 12.')

# 24 — otel
kazanc = lambda n: (400 + 20*n) * (100 - 2*n)
en = max(range(0, 51), key=kazanc)
T.soru('100 odalı bir otelde oda fiyatı 400 TL iken bütün odalar doludur. Fiyattaki her 20 TL’lik artış 2 odanın boş kalmasına neden oluyor. Buna göre otelin gelirinin en fazla olması için oda fiyatı kaç TL olmalıdır?',
       sec(600, 700, 800, 900, 1000), dogru=400 + 20*en,
       cozum='G = (400 + 20n)(100 − 2n); G′ = 1200 − 80n = 0 → n = 15, fiyat 700 TL.')

# 25 — hız–zaman grafiği
pts = [(0, 2), (2, 4), (5, -2), (7, -2)]


def vt(t):
    for (a, ya), (b_, yb) in zip(pts, pts[1:]):
        if a <= t <= b_:
            return ya + (yb - ya) * (t - a) / (b_ - a)


g = Graf(-.8, 7.8, -2.8, 4.8, 30, 20)
for p, q in zip(pts, pts[1:]):
    g.parca(p, q)
g.g = [z.replace('>x</text>', '>t</text>').replace('>y</text>', '>v</text>') for z in g.g]
for p in pts:
    g.nokta(*p)
g.kilavuz(2, 4); g.kilavuz(5, -2); g.kilavuz(7, -2)
g.cizgi_px(g.X(0), g.Y(4), g.X(2), g.Y(4), GRI, 1, True)
g.cizgi_px(g.X(0), g.Y(-2), g.X(5), g.Y(-2), GRI, 1, True)
g.isaret_y(2); g.isaret_y(4); g.isaret_y(-2)
g.isaret_x(2); g.isaret_x(4, ''); g.yazi(4, 0, '4', '#222', 12, dx=-9, dy=16); g.isaret_x(5, ust=True); g.isaret_x(7, ust=True)
ic = aralik(2.01, 4.99, 300)
o1 = vt(3.99) * vt(4.01) < 0
o2 = all(d1(vt, t) < 0 for t in ic)
o3 = all(d1(lambda u: abs(vt(u)), t) < 0 for t in ic)
dk = {i for i, v_ in enumerate((o1, o2, o3), 1) if v_}
assert dk == {1, 2}
T.soru('<p>Doğrusal yolda hareket eden bir cismin hız–zaman grafiği verilmiştir.</p>'
       + f'<div class="sekil">{g.svg()}</div><p>Buna göre aşağıdakilerden hangileri doğrudur?</p>'
       + onculler('t = 4 anında cisim yön değiştirir.', '(2, 5) aralığında ivme negatiftir.',
                  '(2, 5) aralığı boyunca cisim yavaşlamaktadır.'),
       onc_sik(dk), dogru=True,
       cozum='v, t = 4’te işaret değiştirir; (2, 5)’te eğim negatiftir. 4’ten sonra |v| arttığı için III yanlış.')

# 26 — yarım daire
c = Cizim(260, 152)
R, b, cx, cy = 6, 19, 130, 126
c.yol(f'M{cx - R*b} {cy}A{R*b} {R*b} 0 0 1 {cx + R*b} {cy}Z', ACIK)
px = 5; py = sqrt(R*R - px*px)
c.dik(cx - px*b, cy - py*b, 2*px*b, py*b)
c.yazi(cx, cy + 20, '12 cm')
a27 = lambda x: 2 * x * sqrt(36 - x*x)
T.soru('Çapı 12 cm olan yarım daire biçimindeki bir levhadan, bir kenarı çap üzerinde ve diğer iki köşesi yay üzerinde olan bir dikdörtgen kesilecektir.',
       sec(12, 18, 24, 27, 36), dogru=tam(a27(enb(a27, 0, 6))), sekil=c.svg(),
       sor='Buna göre dikdörtgenin alanı en fazla kaç cm² olabilir?',
       cozum='Yarı taban x: A = 2x · √(36 − x²). A² = 4(36x² − x⁴) → x² = 18, A = 36.')

# 27 — en yakın nokta
uz = lambda x: hypot(x - 4, sqrt(x))
T.soru('y = √x eğrisi üzerinde A(4, 0) noktasına en yakın olan nokta bulunacaktır.',
       [('3/2', 1.5), ('2', 2), ('5/2', 2.5), ('3', 3), ('7/2', 3.5)], dogru=round(enk(uz, 0, 10), 4),
       sor='Buna göre bu noktanın apsisi kaçtır?',
       cozum='d² = (x − 4)² + x; türev 2x − 7 = 0 → x = 7/2.')

# 28 — düşey uzaklık
par = lambda x: 4*x - x*x
g = Graf(-.8, 6, -.8, 4.8, 42, 28)
g.egri(par, 0, 4)
g.egri(lambda x: x, 0, 4.2, LACIVERT)
xk = 2.2
g.parca((xk, xk), (xk, par(xk)), TURUNCU, 2.4); g.nokta(xk, xk, TURUNCU); g.nokta(xk, par(xk), TURUNCU)
g.yazi(xk, par(xk), 'A', dy=-10); g.yazi(xk, xk, 'B', dx=9, dy=15)
g.yazi(4.2, 4.2, 'y = x', LACIVERT, 12, 'end', dx=-12, dy=-2)
g.yazi(3.5, par(3.5), 'y = 4x − x²', MAVI, 12, 'start', dx=8, dy=2)
fark = lambda x: par(x) - x
T.soru('Şekildeki A noktası parabol, B noktası doğru üzerindedir. [AB], y eksenine paraleldir ve kesişim noktalarının arasındadır.',
       sec(1, 1.5, 2, 2.25, 3, yaz=lambda v_: {1: '1', 1.5: '3/2', 2: '2', 2.25: '9/4', 3: '3'}[v_]),
       dogru=tam(fark(enb(fark, 0, 3))), sekil=g.svg(), sor='Buna göre |AB| uzunluğu en fazla kaç birimdir?',
       cozum='|AB| = 3x − x²; türev 3 − 2x = 0 → x = 3/2, |AB| = 9/4.')

# 29 — iki araç
c = Cizim(262, 164)
c.cizgi(50, 24, 50, 134, '#c4c9d8', 12); c.cizgi(30, 134, 240, 134, '#c4c9d8', 12)
c.daire(50, 34, 5, TURUNCU, TURUNCU); c.daire(50, 134, 5, MAVI, MAVI)
for px, py, yon in ((50, 76, 'asagi'), (118, 134, 'sag')):
    if yon == 'asagi':
        c.cizgi(px, 44, px, py - 8, TURUNCU, 2.4); c.yol(f'M{px} {py}l-6 -10h12z', TURUNCU, TURUNCU, 1)
    else:
        c.cizgi(62, py, px - 8, py, MAVI, 2.4); c.yol(f'M{px} {py}l-10 -6v12z', MAVI, MAVI, 1)
c.yazi(66, 38, 'B: 4 m/s', 12, TURUNCU, 'start'); c.yazi(126, 118, 'A: 3 m/s', 12, MAVI, 'start')
c.cizgi(20, 34, 20, 134, '#222', 1.1); c.cizgi(15, 34, 25, 34, '#222', 1.1); c.cizgi(15, 134, 25, 134, '#222', 1.1)
c.yazi(14, 158, '10 m', 12, '#222', 'start'); c.yazi(66, 158, 'kavşak', 12, '#222', 'start')
u29 = lambda t: hypot(3*t, 10 - 4*t)
T.soru('A aracı bir kavşaktan doğuya doğru 3 m/s hızla hareket ettiği anda, kavşağın 10 m kuzeyindeki B aracı kavşağa doğru (güneye) 4 m/s hızla harekete başlıyor. Araçlar sabit hızla yol alıyor.',
       sec(6, 7, 8, 9, 10), dogru=tam(u29(enk(u29, 0, 5))), sekil=c.svg(),
       sor='Buna göre araçlar arasındaki uzaklık en az kaç metre olur?',
       cozum='d² = (3t)² + (10 − 4t)²; türev 50t − 80 = 0 → t = 8/5, d = 6.')

# 30 — f′ grafiğinden g(x) = f(x) − 2x
p30 = [(-1, 0), (1, 4), (4, -2), (7, 4)]


def f30(x):
    for (a, ya), (b_, yb) in zip(p30, p30[1:]):
        if a <= x <= b_:
            return ya + (yb - ya) * (x - a) / (b_ - a)


g = Graf(-1.8, 7.8, -2.6, 4.6, 28, 18)
izgara = [f'<line x1="{g.X(x)}" y1="{g.Y(-2)}" x2="{g.X(x)}" y2="{g.Y(4)}" stroke="#dde1f0" stroke-width="1"/>' for x in range(-1, 8)]
izgara += [f'<line x1="{g.X(-1)}" y1="{g.Y(y)}" x2="{g.X(7)}" y2="{g.Y(y)}" stroke="#dde1f0" stroke-width="1"/>' for y in range(-2, 5)]
g.g = izgara + g.g
for p, q in zip(p30, p30[1:]):
    g.parca(p, q, TURUNCU)
g.nokta(-1, 0, TURUNCU, bos=True); g.nokta(7, 4, TURUNCU, bos=True)
g.nokta(1, 4, TURUNCU); g.nokta(4, -2, TURUNCU)
for y in (-2, 2, 4):
    g.isaret_y(y)
g.isaret_x(-1, ''); g.yazi(-1, 0, '−1', '#222', 12, dx=-10, dy=16); g.isaret_x(1); g.isaret_x(2); g.isaret_x(4, ust=True); g.isaret_x(6); g.isaret_x(7)
for x, dx in ((3, -9), (5, 9)):
    g.isaret_x(x, ''); g.yazi(x, 0, str(x), '#222', 12, dx=dx, dy=16)
g.yazi(7, 4, 'f′', TURUNCU, dx=14, dy=5)
g30 = lambda x: f30(x) - 2
minler = [x for x in kokler(g30, -1, 7) if g30(x - .01) < 0 < g30(x + .01)]
assert minler == [0, 6]
T.soru('Şekilde f fonksiyonunun türevinin (−1, 7) aralığında, doğru parçalarından oluşan grafiği verilmiştir.',
       sec(2, 3, 5, 6, 8), dogru=sum(minler),
       # beyaz hale: ızgara çizgileri yazıların içinden geçmesin
       sekil=g.svg().replace('<text ', '<text paint-order="stroke" stroke="#fff" stroke-width="4" '),
       sor='Buna göre g(x) = f(x) − 2x fonksiyonunun bu aralıktaki yerel minimum noktalarının apsisleri toplamı kaçtır?',
       cozum='g′ = f′ − 2; f′ = 2 değeri x = 0, 2 ve 6’da alınır. g′, 0 ve 6’da − → + geçer; toplam 6.')

T.yaz(D)
