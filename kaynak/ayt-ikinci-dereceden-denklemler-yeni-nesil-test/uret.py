"""AYT İkinci Dereceden Denklemler testi (30 soru). python3 uret.py -> test.html"""
import os, sys
from math import sqrt, isqrt
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.dont_write_bytecode = True
from ayt_test import *


def kokler(a, b, c):
    """ax² + bx + c = 0 denkleminin farklı reel kökleri (küçükten büyüğe)."""
    d = b * b - 4 * a * c
    if d < -1e-9:
        return []
    r = sqrt(max(d, 0))
    return sorted({(-b - r) / (2 * a), (-b + r) / (2 * a)})


def tam(x):
    assert abs(x - round(x)) < 1e-7, x
    return round(x)


def tek(liste):
    s = set(liste)
    assert len(s) == 1, s
    return s.pop()


def tamkume(a, b, c):
    return tuple(tam(r) for r in kokler(a, b, c))


def kume(*e):
    return ('{' + ', '.join(str(x).replace('-', '−') for x in e) + '}', tuple(e))


def S(*d):
    """Sayısal şıklar."""
    return [(str(x).replace('-', '−'), x) for x in d]


def denklem(b, c):
    def t(k, ek):
        if k == 0:
            return ''
        m = '' if abs(k) == 1 and ek else abs(k)
        return f' {"+" if k > 0 else "−"} {m}{ek}'
    return (f'x²{t(b, "x")}{t(c, "")} = 0', (b, c))


T = Test('ayt-ikinci-dereceden-denklemler-yeni-nesil-test', 'İkinci Dereceden Denklemler',
         ['Çarpanlara ayırma', 'Diskriminant', 'Kök bulma formülü', 'Kökler ve katsayılar',
          'Kökleri verilen denklem', 'Dönüşen denklemler', 'Problemler'], sure=50)

# 1
c = tuple(x for x in range(-50, 51) if x * (x - 3) == 2 * (x + 7))
T.soru('x(x − 3) = 2(x + 7) denkleminin çözüm kümesi aşağıdakilerden hangisidir?',
       [kume(-7, 2), kume(-2, 7), kume(2, 7), kume(0, 3), kume(-7, 0)], c,
       'x² − 5x − 14 = 0 → (x − 7)(x + 2) = 0.')

# 2
gercek = {x for x in range(-20, 21) if (x - 2) ** 2 == 3 * (x - 2)}
assert gercek == {2, 5}
T.soru('<p>Bir öğrenci (x − 2)² = 3(x − 2) denklemini aşağıdaki adımlarla çözüyor.</p>'
       + onculler('Her iki taraf x − 2 ile bölünür: x − 2 = 3', 'Buradan x = 5 bulunur.', 'Çözüm kümesi {5} olur.'),
       [('Çözüm tümüyle doğrudur.', gercek == {5}),
        ('x = 5 bir kök değildir.', 5 not in gercek),
        ('Denklemin kökü yalnız x = 2 dir.', gercek == {2}),
        ('I. adımda x = 2 kökü kaybedilmiştir.', 2 in gercek and 5 in gercek),
        ('Denklemin kökleri −1 ve 5 tir.', gercek == {-1, 5})], True,
       'x − 2 = 0 olabileceği için bölme yapılamaz: (x − 2)(x − 5) = 0 → Ç.K. = {2, 5}.')

# 3
f = lambda x: x * x - x - 12
xs = [-1, 0, 1, 2]
T.soru('<p>Baş katsayısı 1 olan ikinci dereceden bir f(x) polinomunun bazı değerleri aşağıdaki tabloda verilmiştir.</p>',
       S(-3, 1, 4, 6, 12), max(tamkume(1, -1, -12)),
       'f(0) = −12, f(1) = −12 → f(x) = x² − x − 12 = (x − 4)(x + 3).',
       sekil=tablo(['x'] + [str(x).replace('-', '−') for x in xs], ['f(x)'] + [str(f(x)).replace('-', '−') for x in xs]),
       sor='Buna göre f(x) = 0 denkleminin büyük kökü kaçtır?')
# tablodan tek polinom çıkar
assert [(b, c) for b in range(-20, 21) for c in range(-40, 41) if all(x * x + b * x + c == f(x) for x in xs)] == [(-1, -12)]

# 4
kisa = [x for x in range(1, 100) if x * (x + 4) == 96]
assert kisa == [8]
T.soru('Dikdörtgen biçimli bir sebze bahçesinin uzun kenarı, kısa kenarından 4 m fazladır ve bahçenin alanı 96 m² dir.',
       S(40, 44, 48, 52, 96), 2 * (2 * kisa[0] + 4),
       'x(x + 4) = 96 → x = 8; kenarlar 8 ve 12, çevre 40.',
       sor='Buna göre bahçenin çevresine bir sıra tel çekmek için kaç metre tel gerekir?')

# 5
f = lambda x: x * x - 2 * x - 3
g = Graf(-2.6, 4.6, -4.6, 5.6, 27, 17)
g.egri(f, -1.9, 3.9)
for r, dx in ((-1, -13), (3, 12)):
    assert f(r) == 0
    g.nokta(r, 0)
    g.yazi(r, 0, str(r).replace('-', '−'), '#222', 12.5, dx=dx, dy=16)
b5, c5 = -(-1 + 3), -1 * 3
assert all(f(x) == x * x + b5 * x + c5 for x in range(-5, 6))
T.soru('Şekilde y = x² + bx + c parabolü verilmiştir.',
       S(-6, -5, -1, 5, 6), b5 * c5, 'Kökler −1 ve 3: x² − 2x − 3 → b = −2, c = −3.',
       sekil=g.svg(), sor='Buna göre b · c çarpımı kaçtır?')

# 6
buyuk = max(kokler(1, 4, -3))
r7 = kok(7)
T.soru('x² + 4x − 3 = 0 denkleminin büyük kökü aşağıdakilerden hangisidir?',
       [(f'−4 + {r7}', -4 + sqrt(7)), (f'−2 + {kok(3)}', -2 + sqrt(3)), (f'−2 + {r7}', -2 + sqrt(7)),
        (f'−2 + 2{r7}', -2 + 2 * sqrt(7)), (f'2 + {r7}', 2 + sqrt(7))], buyuk,
       f'Δ = 16 + 12 = 28 → x = (−4 ± 2{r7}) / 2 = −2 ± {r7}.')

# 7
p, q = 2 + sqrt(3), 2 - sqrt(3)
T.soru(f'Kökleri 2 − {kok(3)} ve 2 + {kok(3)} olan, baş katsayısı 1 olan ikinci dereceden denklem hangisidir?',
       [denklem(4, 1), denklem(-4, 1), denklem(-4, -1), denklem(-4, 7), denklem(-2, 1)],
       (-tam(p + q), tam(p * q)), 'Toplam 4, çarpım 4 − 3 = 1 → x² − 4x + 1 = 0.')

# 8
enk = min(k for k in range(-100, 101) if not kokler(1, 4, k))
T.soru('k bir tam sayı olmak üzere x² + 4x + k = 0 denkleminin reel kökü yoktur.<br>Buna göre k nin alabileceği en küçük değer kaçtır?',
       S(2, 3, 4, 5, 6), enk, 'Δ = 16 − 4k &lt; 0 → k &gt; 4.')

# 9
ks = [k for k in range(-100, 101) if len(kokler(1, k - 2, k + 1)) == 1]
assert ks == [0, 8]
T.soru('x² + (k − 2)x + k + 1 = 0 denkleminin çakışık iki reel kökü olduğuna göre k nin alabileceği değerlerin toplamı kaçtır?',
       S(-8, 0, 4, 6, 8), sum(ks), 'Δ = (k − 2)² − 4(k + 1) = k² − 8k = 0 → k = 0 veya 8.')

# 10
a, b, c = -.5, 1.5, 2
f = lambda x: a * x * x + b * x + c
g = Graf(-2.4, 5.4, -2.6, 4.2, 26, 22)
g.egri(f, -1.8, 4.8)
r1, r2 = sorted(kokler(a, b, c))
for r in (r1, r2):
    g.nokta(r, 0)
dogru_o = {i for i, v in enumerate((b * b - 4 * a * c > 0, r1 * r2 < 0, r1 + r2 < 0), 1) if v}
T.soru('Şekilde y = ax² + bx + c parabolü verilmiştir. ax² + bx + c = 0 denkleminin kökleri x₁ ve x₂ dir.',
       [(m, set(s) == dogru_o) for m, s in (('I ve II', {1, 2}), ('Yalnız I', {1}), ('Yalnız II', {2}),
                                            ('I ve III', {1, 3}), ('I, II ve III', {1, 2, 3}))], True,
       'İki farklı kök var (Δ &gt; 0), kökler ters işaretli; pozitif kök daha uzakta olduğundan toplam pozitiftir.',
       sekil=g.svg(), sor='Buna göre' + onculler('Δ &gt; 0', 'x₁ · x₂ &lt; 0', 'x₁ + x₂ &lt; 0') +
       'ifadelerinden hangileri doğrudur?')

# 11
x1, x2 = kokler(2, -6, 1)
T.soru('2x² − 6x + 1 = 0 denkleminin kökleri x₁ ve x₂ olduğuna göre<div class="mb">'
       + kesir(1, 'x₁') + ' + ' + kesir(1, 'x₂') + '</div>toplamı kaçtır?',
       [(kesir(1, 6), 1 / 6), ('3', 3), ('6', 6), ('9', 9), ('12', 12)], tam(1 / x1 + 1 / x2),
       '(x₁ + x₂) / (x₁x₂) = 3 / (1/2) = 6.')

# 12
x1, x2 = kokler(2, -3, -1)
T.soru('2x² − 3x − 1 = 0 denkleminin kökleri x₁ ve x₂ olduğuna göre x₁²x₂ + x₁x₂² ifadesinin değeri kaçtır?',
       [('−' + kesir(3, 2), -1.5), ('−' + kesir(3, 4), -.75), ('−' + kesir(1, 2), -.5),
        (kesir(3, 4), .75), (kesir(3, 2), 1.5)], x1 * x1 * x2 + x1 * x2 * x2,
       'x₁x₂(x₁ + x₂) = (−1/2)(3/2) = −3/4.')

# 13
ms = [m for m in range(-100, 101) if len(k := kokler(1, m - 3, -4)) == 2 and yakin(k[0], -k[1])]
T.soru('x² + (m − 3)x − 4 = 0 denkleminin kökleri birbirinin toplama işlemine göre tersi olduğuna göre m kaçtır?',
       S(-3, -1, 0, 1, 3), tek(ms), 'Kökler toplamı 0: −(m − 3) = 0 → m = 3.')

# 14
ms = [m for m in range(-200, 201) if len(k := kokler(1, -12, m)) == 2 and yakin(k[1], 2 * k[0])]
T.soru('x² − 12x + m = 0 denkleminin köklerinden biri diğerinin 2 katı olduğuna göre m kaçtır?',
       S(32, 35, 36, 48, 72), tek(ms), 'Kökler t ve 2t: 3t = 12 → t = 4, m = 4 · 8 = 32.')

# 15
kareler = [m * m for m in range(-50, 51) if len(k := kokler(1, -m, 6)) == 2 and yakin(k[0] ** 2 + k[1] ** 2, 13)]
T.soru('x² − mx + 6 = 0 denkleminin kökleri x₁ ve x₂ dir.<br>x₁² + x₂² = 13 olduğuna göre m² kaçtır?',
       S(1, 13, 19, 25, 37), tek(kareler), 'm² − 2 · 6 = 13 → m² = 25.')

# 16
ortak = [r for r in kokler(1, 1, -6) if r > 0]
assert len(ortak) == 1
a16 = tam(-(ortak[0] ** 2 - 3 * ortak[0]))
T.soru('x² − 3x + a = 0 ve x² + x − 6 = 0 denklemlerinin ortak bir pozitif kökü olduğuna göre a kaçtır?',
       S(-18, 2, 3, 6, 10), a16, 'İkinci denklemin pozitif kökü 2: 4 − 6 + a = 0 → a = 2.')

# 17
x = [x for x in range(1, 100) if x * x + (x + 7) ** 2 == 17 ** 2]
assert x == [8]
T.soru('Dik üçgen biçimli bir parkın dik kenarlarından biri diğerinden 7 m uzundur ve parkın hipotenüsü 17 m dir.',
       S(20, 30, 40, 56, 60), x[0] * (x[0] + 7) // 2,
       'x² + (x + 7)² = 289 → x² + 7x − 120 = 0 → x = 8; alan 8 · 15 / 2 = 60.',
       sor='Buna göre parkın alanı kaç m² dir?')

# 18
y = [r + 1 for r in kokler(1, -4, 1)]
T.soru('x² − 4x + 1 = 0 denkleminin köklerinin her birinin 1 fazlasını kök kabul eden, baş katsayısı 1 olan denklem hangisidir?',
       [denklem(-6, 2), denklem(-4, 6), denklem(-6, 6), denklem(6, 6), denklem(-5, 6)],
       (-tam(sum(y)), tam(y[0] * y[1])), 'Yeni toplam 4 + 2 = 6, yeni çarpım 1 + 4 + 1 = 6.')

# 19
kk = [x for x in range(-50, 51) if (x - 2) ** 2 - 5 * (x - 2) + 6 == 0]
T.soru('(x − 2)² − 5(x − 2) + 6 = 0 denkleminin kökleri toplamı kaçtır?',
       S(1, 5, 6, 9, 13), sum(kk), 't = x − 2: t = 2, 3 → x = 4, 5.')

# 20
kk = [x for x in range(-50, 51) if x ** 4 - 13 * x * x + 36 == 0]
assert len(kk) == 4
T.soru('x⁴ − 13x² + 36 = 0 denkleminin pozitif reel köklerinin toplamı kaçtır?',
       S(5, 6, 9, 13, 36), sum(x for x in kk if x > 0), 'x² = t: t = 4 veya 9 → pozitif kökler 2 ve 3.')

# 21
kk = [x for x in range(-50, 51) if x * x - 5 * abs(x) + 4 == 0]
assert len(kk) == 4
T.soru('x² − 5|x| + 4 = 0 denklemini sağlayan reel sayıların çarpımı kaçtır?',
       S(-16, -4, 0, 4, 16), kk[0] * kk[1] * kk[2] * kk[3], '|x| = t: t = 1, 4 → x = ±1, ±4.')

# 22
kk = [x for x in range(-50, 51) if (x * x + x) ** 2 - 8 * (x * x + x) + 12 == 0]
assert len(kk) == 4
T.soru('(x² + x)² − 8(x² + x) + 12 = 0 denkleminin reel köklerinin toplamı kaçtır?',
       S(-2, -1, 0, 4, 8), sum(kk), 't = x² + x: t = 2 veya 6 → kökler −3, −2, 1, 2.')

# 23
ali, berk = (1, 7), (-3, -5)
top, carp = sum(ali), berk[0] * berk[1]
assert top != sum(berk) and carp != ali[0] * ali[1]
T.soru('<p>Ali ve Berk, tahtadaki x² + bx + c = 0 denklemini defterlerine yazarken birer katsayıyı yanlış yazmış '
       've aşağıdaki kökleri bulmuşlardır.</p>',
       [kume(-5, -3), kume(-7, -1), kume(1, 15), kume(3, 5), kume(1, 7)], tamkume(1, -top, carp),
       'Ali’de toplam doğru: 8. Berk’te çarpım doğru: 15. x² − 8x + 15 = 0.',
       sekil=tablo(['Öğrenci', 'Ali', 'Berk'], ['Yanlış yazdığı', 'yalnız c', 'yalnız b'],
                   ['Bulduğu kökler', '1 ve 7', '−5 ve −3']),
       sor='Buna göre tahtadaki denklemin çözüm kümesi nedir?')

# 24
f = lambda x: x * x - 6 * x + 5
g = Graf(-1.6, 7.6, -4.8, 7.4, 25, 15)
g.egri(f, -.3, 6.3)
for r, dx in ((1, -10), (5, 11)):
    assert f(r) == 0
    g.nokta(r, 0)
    g.yazi(r, 0, str(r), '#222', 12.5, dx=dx, dy=16)
assert f(0) == 5
g.nokta(0, 5)
g.isaret_y(5)
T.soru('Şekilde ikinci dereceden bir f fonksiyonunun grafiği verilmiştir.',
       [kume(-2, 8), kume(0, 6), kume(-7, 1), kume(1, 5), kume(-1, 7)],
       tuple(x for x in range(-30, 31) if f(x) == 12),
       'f(x) = (x − 1)(x − 5); x² − 6x − 7 = 0 → x = −1, 7.', sekil=g.svg(),
       sor='Buna göre f(x) = 12 denkleminin çözüm kümesi nedir?')

# 25
h = lambda t: -5 * t * t + 30 * t
g = Graf(0, 6.4, 0, 49, 30, 3.1, 30)
g.egri(h, 0, 6)
g.parca((0, 40), (6, 40), TURUNCU, 1.4, True)
an = [t for t in range(0, 7) if h(t) == 40]
assert an == [2, 4]
for t in an:
    g.nokta(t, 40, TURUNCU)
g.isaret_y(40)
g.yazi_px(g.X(0) + 9, g.Y(49) - 5, 'h (m)', '#222', 13, 'start', True)
g.yazi_px(g.X(6.4) + 6, g.Y(0) + 17, 't (s)', '#222', 13, 'end', True)
sv = g.svg().replace('>x</text>', '></text>').replace('>y</text>', '></text>')
T.soru('Yerden yukarı doğru atılan bir topun t saniye sonraki yüksekliği h(t) = −5t² + 30t (metre) fonksiyonuyla '
       'verilmektedir. Top, 40 m yükseklikten biri çıkarken biri inerken olmak üzere iki kez geçmektedir.',
       S(1, 2, 3, 4, 6), an[1] - an[0], '−5t² + 30t = 40 → t² − 6t + 8 = 0 → t = 2, 4.', sekil=sv,
       sor='Buna göre bu iki geçiş arasında kaç saniye vardır?')

# 26
n = [n for n in range(1, 500) if yakin(1200 / n - 1200 / (n + 2), 50, 1e-9)]
T.soru('Bir arkadaş grubu, gezi için 1200 TL ye bir minibüs kiralamış ve ücreti eşit paylaşmıştır. '
       'Gruba 2 kişi daha katılsaydı kişi başına 50 TL daha az ödenecekti.<br>Buna göre grupta kaç kişi vardır?',
       S(4, 6, 8, 10, 12), tek(n), '1200/n − 1200/(n + 2) = 50 → n² + 2n − 48 = 0 → n = 6.')

# 27
v = [v for v in range(1, 500) if yakin(240 / v - 240 / (v + 20), 1, 1e-9)]
T.soru('Bir sürücü 240 km lik yolu sabit hızla gitmiştir. Hızı saatte 20 km daha fazla olsaydı yolu 1 saat daha kısa '
       'sürede tamamlayacaktı.<br>Buna göre sürücünün hızı saatte kaç km dir?',
       S(40, 50, 60, 80, 100), tek(v), '240/v − 240/(v + 20) = 1 → v² + 20v − 4800 = 0 → v = 60.')

# 28
w = [w for w in range(1, 100) if (30 + 2 * w) * (20 + 2 * w) == 1200]
assert w == [5]
T.soru('20 cm × 30 cm boyutlarındaki bir fotoğrafın çevresine her yerinde eşit genişlikte bir çerçeve yapılıyor. '
       'Çerçeveli fotoğrafın toplam alanı 1200 cm² oluyor.', S(2, 3, 4, 5, 10), w[0],
       'Genişlik x: (30 + 2x)(20 + 2x) = 1200 → x² + 25x − 150 = 0 → x = 5.',
       sor='Buna göre çerçevenin genişliği kaç cm dir?')

# 29
a = [a for a in range(7, 100) if 3 * (a - 6) ** 2 == 300]
assert a == [16]
T.soru('Kare biçimli bir kartonun dört köşesinden, bir kenarı 3 cm olan birer kare kesilip kenarlar yukarı katlanarak '
       'üstü açık, hacmi 300 cm³ olan bir kutu yapılıyor.', S(10, 13, 16, 19, 22), a[0],
       'Kartonun kenarı a: 3(a − 6)² = 300 → a − 6 = 10 → a = 16.', sor='Buna göre kartonun bir kenarı kaç cm dir?')

# 30
t = [t for t in range(1, 200) if yakin(1 / t + 1 / (t + 5), 1 / 6, 1e-12)]
T.soru('İki musluk birlikte açıldığında boş bir havuzu 6 saatte doldurmaktadır. Birinci musluk havuzu tek başına, '
       'ikinci musluktan 5 saat daha kısa sürede doldurur.<br>Buna göre ikinci musluk havuzu tek başına kaç saatte doldurur?',
       S(5, 10, 12, 15, 30), tek(t) + 5, '1/x + 1/(x + 5) = 1/6 → x² − 7x − 30 = 0 → x = 10; ikinci musluk 15 saat.')

assert len(T.S) == 30
T.yaz(D)
