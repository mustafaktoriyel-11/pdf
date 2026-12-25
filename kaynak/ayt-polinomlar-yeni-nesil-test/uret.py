"""AYT Polinomlar testi (30 soru, 50 dk). Kullanım: python3 uret.py && python3 ../bas.py test.html cikti.pdf"""
import os, sys
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.dont_write_bytecode = True
from ayt_test import *
from sympy import symbols, Poly, rem, div, expand, degree, solve, Rational, interpolate, roots

x, a, b, c = symbols('x a b c')
T = Test('ayt-polinomlar-yeni-nesil-test', 'Polinomlar',
         ['Polinom ve derece', 'Katsayılar toplamı', 'Polinom eşitliği',
          'Bölme ve Horner', 'Kalan teoremi', 'Grafik ve kökler'], sure=50)


def sayi(*ds):
    return [(str(d).replace('-', '−'), d) for d in ds]


def onc_sik(dogru_kume):
    """Öncül şıkları: (yazı, doğru mu)."""
    return [(ad, set(k) == dogru_kume) for ad, k in (
        ('Yalnız I', [1]), ('I ve II', [1, 2]), ('I ve III', [1, 3]), ('II ve III', [2, 3]), ('I, II ve III', [1, 2, 3]))]


def bolme(bolunen, bolen, bolum, kalan):
    """Bölme şeması."""
    s = Cizim(150, 82)
    s.yazi(64, 20, bolunen, 13, KOYU, 'end')
    s.cizgi(74, 4, 74, 76, KOYU)
    s.cizgi(74, 30, 146, 30, KOYU)
    s.yazi(84, 20, bolen, 13, KOYU, 'start')
    s.yazi(84, 50, bolum, 13, MAVI, 'start')
    s.cizgi(18, 56, 66, 56, KOYU, 1.2)
    s.yazi(64, 74, kalan, 13, KIRMIZI, 'end')
    return s.svg()


# 1 — polinom tanımı
ifadeler = ([3, 1, 0], [2, -1], [0])   # üsler: I, II, III
kume = {i for i, us_ in enumerate(ifadeler, 1) if all(isinstance(u, int) and u >= 0 for u in us_)}
T.soru('Aşağıdaki ifadelerden hangileri x değişkenine bağlı bir polinomdur?'
       + onculler(f'x³ − {kok("2")}·x + 1', f'x² + {kesir("3", "x")}', '7'),
       onc_sik(kume), True,
       'II’de x<sup>−1</sup> vardır. I’de katsayının köklü olması sorun değildir; III sabit polinomdur.')

# 2
n_ = [n for n in range(0, 200) if n - 2 >= 0 and n > 0 and 6 % n == 0]
T.soru('n bir doğal sayı olmak üzere<div class="mb">P(x) = x<sup>n − 2</sup> + 3x<sup>6/n</sup> − 5</div>'
       'ifadesi bir polinom belirttiğine göre n’nin alabileceği değerlerin toplamı kaçtır?',
       sayi(6, 8, 9, 11, 12), sum(n_),
       'n − 2 ≥ 0 ve n, 6’yı böler: n ∈ {2, 3, 6} → 11.')

# 3
P = (3 * x - 2)**5 + (x + 1)**3
T.soru('P(x) = (3x − 2)<sup>5</sup> + (x + 1)³ polinomunun katsayılar toplamı kaçtır?',
       sayi(7, 9, 28, 33, 35), P.subs(x, 1),
       'P(1) = 1<sup>5</sup> + 2³ = 9.')

# 4 — kutu açınımı (30×20, ölçek 6 px/cm; çizimde x = 4)
k, sx, sy, W, H, q = 6, 50, 8, 180, 120, 24
s = Cizim(240, 154)
s.dik(sx, sy, W, H, DOLGU)
for kx, ky in ((0, 0), (W - q, 0), (0, H - q), (W - q, H - q)):
    s.g.append(f'<rect x="{sx+kx}" y="{sy+ky}" width="{q}" height="{q}" fill="#fff" stroke="{KIRMIZI}" stroke-width="1.4" stroke-dasharray="4 3"/>')
    s.yazi(sx + kx + q / 2, sy + ky + q / 2 + 5, 'x', 13, KIRMIZI)
for p in ((sx + q, sy + q, sx + W - q, sy + q), (sx + q, sy + H - q, sx + W - q, sy + H - q),
          (sx + q, sy + q, sx + q, sy + H - q), (sx + W - q, sy + q, sx + W - q, sy + H - q)):
    s.cizgi(*p, GRI, 1.2, True)
s.yazi(sx + W / 2, sy + H + 19, '30 cm')
s.yazi(sx - 8, sy + H / 2 + 5, '20 cm', hiza='end')
V = Poly(x * (20 - 2 * x) * (30 - 2 * x), x)
T.soru('20 cm × 30 cm boyutlarındaki dikdörtgen kartonun köşelerinden bir kenarı x cm olan kareler kesilip '
       'kenarlar katlanarak üstü açık bir kutu yapılıyor.',
       sayi(304, 504, 596, 601, 604), V.LC() + V.coeff_monomial(x),
       'V(x) = x(30 − 2x)(20 − 2x) = 4x³ − 100x² + 600x → 4 + 600 = 604.',
       sekil=s.svg(), sor='Kutunun hacmini veren V(x) polinomunun başkatsayısı ile x’li teriminin katsayısının toplamı kaçtır?')

# 5
P, Q = Poly(x**3 + 1, x), Poly(x**2 + x, x)
T.soru('P(x) üçüncü, Q(x) ikinci dereceden birer polinomdur. Buna göre<div class="mb">der[P²(x) · Q(x)] + der[P(x) + Q(x)]</div>toplamı kaçtır?',
       sayi(9, 10, 11, 12, 13), (P * P * Q).degree() + (P + Q).degree(),
       'der(P²·Q) = 2·3 + 2 = 8, der(P + Q) = 3 → 11.')

# 6
dq = [m for m in range(1, 20) if degree(x**3 * (x**2)**m, x) == 11]
assert len(dq) == 1
T.soru('P(x) üçüncü dereceden bir polinom ve P(x) · Q(x²) çarpımı 11. dereceden bir polinom olduğuna göre Q(x) polinomunun derecesi kaçtır?',
       sayi(3, 4, 5, 8, 9), dq[0],
       '3 + 2 · der Q = 11 → der Q = 4.')

# 7
co = Poly((a - 2) * x**3 + (b + 1) * x**2 + 5 * x + c - (3 * x**2 + 5 * x - 4), x).coeffs()
coz = solve(co, [a, b, c], dict=True)[0]
T.soru('<p>Her x gerçel sayısı için</p><div class="mb" style="font-size:12px;white-space:nowrap">(a − 2)x³ + (b + 1)x² + 5x + c = 3x² + 5x − 4</div><p>olduğuna göre a · b − c kaçtır?</p>',
       sayi(-8, 0, 4, 6, 8), coz[a] * coz[b] - coz[c],
       'a = 2, b = 2, c = −4 → 4 − (−4) = 8.')

# 8
P = (a - 3) * x**2 + (b + 2) * x + a + b
coz = solve([a - 3, b + 2], [a, b])
T.soru('P(x) = (a − 3)x² + (b + 2)x + a + b polinomu sabit polinom olduğuna göre P(2026) kaçtır?',
       sayi(1, 2, 3, 5, 2026), P.subs(coz).subs(x, 2026),
       'a = 3 ve b = −2 → P(x) = a + b = 1.')

# 9
coz = solve(Poly(a * (x - 1)**2 + b * (x - 1) + c - (2 * x**2 + x + 3), x).coeffs(), [a, b, c])
T.soru('<p>Her x gerçel sayısı için</p><div class="mb">a(x − 1)² + b(x − 1) + c = 2x² + x + 3</div><p>olduğuna göre a + b + c toplamı kaçtır?</p>',
       sayi(7, 9, 11, 13, 15), sum(coz.values()),
       'x = 2 yazılır: a + b + c = 8 + 2 + 3 = 13.')

# 10
kat = Poly(expand((x**2 + a * x + 2) * (x**2 - 3 * x + 1)), x).coeff_monomial(x**2)
T.soru('(x² + ax + 2) · (x² − 3x + 1) çarpımında x²’li terimin katsayısı 0 olduğuna göre a kaçtır?',
       sayi(-1, 0, 1, 2, 3), solve(kat, a)[0],
       'x² katsayısı: 1 − 3a + 2 = 0 → a = 1.')

# 11 — L biçimli alan (çizimde x = 5: 13 × 9, kare 4; 15 px/birim)
s = Cizim(294, 168)
sx, sy, k = 45, 8, 15
W, H, q = 13 * k, 9 * k, 4 * k
s.cokgen([(sx, sy), (sx + W - q, sy), (sx + W - q, sy + q), (sx + W, sy + q), (sx + W, sy + H), (sx, sy + H)])
s.cizgi(sx + W - q, sy, sx + W, sy, GRI, 1.3, True)
s.cizgi(sx + W, sy, sx + W, sy + q, GRI, 1.3, True)
s.yazi(sx + W / 2, sy + H + 19, '2x + 3')
s.yazi(sx - 7, sy + H / 2 + 5, 'x + 4', hiza='end')
s.yazi(sx + W - q / 2, sy + 18, 'x − 1', 12, GRI)
s.yazi(sx + W + 7, sy + q / 2 + 5, 'x − 1', 12, GRI, 'start')
A = Poly((2 * x + 3) * (x + 4) - (x - 1)**2, x)
T.soru('Kenar uzunlukları (2x + 3) cm ve (x + 4) cm olan dikdörtgenin bir köşesinden, bir kenarı (x − 1) cm olan kare '
       'kesilip atılıyor (x &gt; 1).',
       sayi(11, 13, 15, 17, 23), A.coeff_monomial(x),
       '(2x + 3)(x + 4) − (x − 1)² = x² + 13x + 11.',
       sekil=s.svg(), sor='Kalan bölgenin alanını veren polinomda x’li terimin katsayısı kaçtır?')

# 12 — kalanın derecesi
adaylar = [('0', 0), ('7', 7), ('3x', 3 * x), ('x − 5', x - 5), ('x² − 1', x**2 - 1)]
T.soru('Bir P(x) polinomunun x² + 4 ile bölümünden kalan aşağıdakilerden hangisi <b>olamaz?</b>',
       [(ad, not (r == 0 or degree(r, x) < 2)) for ad, r in adaylar], True,
       'Kalanın derecesi bölenin derecesinden (2) küçük olmalıdır; x² − 1 ikinci derecedendir.')

# 13
P = expand((x**3 - 4 * x + 7).subs(x, x + 2))
assert expand(P.subs(x, x - 2)) == x**3 - 4 * x + 7
T.soru('P(x − 2) = x³ − 4x + 7 olduğuna göre P(x) polinomunun sabit terimi ile katsayılar toplamının toplamı kaçtır?',
       sayi(7, 15, 22, 29, 36), P.subs(x, 0) + P.subs(x, 1),
       'P(0) için x = 2: 7. P(1) için x = 3: 22. Toplam 29.')

# 14
P = Poly((x**2 - x + 2)**3, x)
T.soru('P(x) = (x² − x + 2)³ polinomunun çift dereceli terimlerinin katsayıları toplamı kaçtır? (Sabit terim dâhildir.)',
       sayi(8, 28, 32, 36, 64), sum(co for (m,), co in P.terms() if m % 2 == 0),
       '[P(1) + P(−1)] / 2 = (8 + 64) / 2 = 36.')

# 15
P = expand((x - 1) * (x**2 + 2) + 5)
assert div(P, x - 1, x) == (x**2 + 2, 5)
T.soru('Aşağıda P(x) polinomunun x − 1 ile bölme işlemi verilmiştir.',
       sayi(17, 27, 32, 37, 42), P.subs(x, 3),
       'P(x) = (x − 1)(x² + 2) + 5 → P(3) = 2 · 11 + 5 = 27.',
       sekil=bolme('P(x)', 'x − 1', 'x² + 2', '5'), sor='Buna göre P(3) kaçtır?')

# 16 — Horner tablosu
q_, r_ = div(x**3 + a * x**2 - 5 * x + b, x - 3, x)
kat = Poly(q_, x).all_coeffs()
coz = solve([kat[1] - 1, r_ - 4], [a, b])
assert kat[0] == 1
s = Cizim(250, 92)
xs = (90, 135, 180, 225)
for xx, m in zip(xs, ('1', 'a', '−5', 'b')):
    s.yazi(xx, 18, m, 14, KOYU)
s.yazi(35, 50, '3', 14, TURUNCU)
for xx in xs[1:]:
    s.dik(xx - 8, 37, 16, 16, '#fff', GRI, 1.1, 2)
for xx, m, renk in zip(xs, ('1', '1', 'c', '4'), (MAVI, MAVI, MAVI, KIRMIZI)):
    s.yazi(xx, 82, m, 14, renk)
s.cizgi(60, 2, 60, 90, KOYU)
s.cizgi(15, 62, 246, 62, KOYU)
s.cizgi(203, 66, 203, 90, GRI, 1.2, True)
T.soru('x³ + ax² − 5x + b polinomunun x − 3 ile bölümü Horner yöntemiyle yapılmış ve tablonun bazı bölümleri aşağıda verilmiştir.',
       sayi(8, 10, 12, 14, 16), coz[a] + coz[b],
       'a + 3 = 1 → a = −2; c = −5 + 3 = −2; b + 3c = 4 → b = 10. a + b = 8.',
       sekil=s.svg(), sor='Buna göre a + b toplamı kaçtır?')

# 17 — tablo ve öncüller
Pv, Qv = {1: 4, 2: -1, 3: 0}, {1: 2, 2: 5, 3: -3}
kume = {i for i, d in enumerate((Pv[3] == 0, Pv[1] + Qv[1] == 6, Qv[2] - Pv[2] == 4), 1) if d}
T.soru('P(x) ve Q(x) polinomlarının bazı değerleri tabloda verilmiştir.',
       onc_sik(kume), True,
       'P(3) = 0 → I doğru. P(1) + Q(1) = 6 → II doğru. Q(2) − P(2) = 6 → III yanlış.',
       sekil=tablo(['x', '1', '2', '3'], ['P(x)', '4', '−1', '0'], ['Q(x)', '2', '5', '−3']),
       sor='Buna göre' + onculler('x − 3, P(x)’in bir çarpanıdır.',
                                   'P(x) + Q(x)’in x − 1 ile bölümünden kalan 6’dır.',
                                   'Q(x) − P(x)’in x − 2 ile bölümünden kalan 4’tür.') + 'ifadelerinden hangileri doğrudur?')

# 18
P = x**3 - a * x + 6
av = solve(P.subs(x, -2), a)[0]
T.soru('P(x) = x³ − ax + 6 polinomu x + 2 ile tam bölünebildiğine göre P(1) kaçtır?',
       sayi(1, 2, 4, 5, 6), P.subs(a, av).subs(x, 1),
       'P(−2) = −8 + 2a + 6 = 0 → a = 1 → P(1) = 6.')

# 19
T.soru('P(x) = x<sup>20</sup> + 3x<sup>11</sup> − 2 polinomunun x + 1 ile bölümünden kalan kaçtır?',
       sayi(-4, -2, 0, 2, 6), rem(x**20 + 3 * x**11 - 2, x + 1, x),
       'P(−1) = 1 − 3 − 2 = −4.')

# 20
h, r_ = div(x**3 + 5 * x**2 + 6 * x, expand(x * (x + 2)), x)
assert r_ == 0
T.soru('Dikdörtgenler prizması biçimindeki bir akvaryumun hacmi V(x) = x³ + 5x² + 6x (dm³), taban ayrıtları ise x dm ve (x + 2) dm’dir. '
       'Buna göre akvaryumun yüksekliğini (dm) veren polinom aşağıdakilerden hangisidir?',
       [(f'x + {m}', x + m) for m in (1, 2, 3, 5, 6)], h,
       'x³ + 5x² + 6x = x(x + 2)(x + 3) → yükseklik x + 3.')

# 21
P = x**3 + a * x**2 + b * x - 6
coz = solve(Poly(rem(P, x**2 - x - 2, x), x).coeffs(), [a, b])
T.soru('P(x) = x³ + ax² + bx − 6 polinomu x² − x − 2 ile tam bölünebildiğine göre a · b çarpımı kaçtır?',
       sayi(-10, -7, -3, 7, 10), coz[a] * coz[b],
       'P(2) = 0 ve P(−1) = 0 → 2a + b = −1, a − b = 7 → a = 2, b = −5.')

# 22
degerler = set()
for M, N in ((1, 1), (x, x**2 - 3), (x**2 + 1, 2 * x)):
    P, Q = 5 + (x - 3) * M, 2 + (x + 1) * N
    degerler.add(rem(expand(x * P.subs(x, x + 1) + Q.subs(x, x - 3)), x - 2, x))
assert len(degerler) == 1
T.soru('P(x) polinomunun x − 3 ile bölümünden kalan 5, Q(x) polinomunun x + 1 ile bölümünden kalan 2’dir. '
       'Buna göre x · P(x + 1) + Q(x − 3) polinomunun x − 2 ile bölümünden kalan kaçtır?',
       sayi(5, 7, 9, 10, 12), degerler.pop(),
       'x = 2 yazılır: 2 · P(3) + Q(−1) = 10 + 2 = 12.')

# 23 — teğet + kesen
f = lambda t: (t + 1)**2 * (t - 3)
g = Graf(-2.5, 4, -10.5, 6.5, 34, 10)
g.egri(f, -2.2, 3.3)
g.isaret_x(-1, '', True); g.isaret_x(3, '')
g.nokta(-1, 0); g.nokta(3, 0)
g.yazi(-1, 0, '−1', KOYU, 12, dy=-9)
g.yazi(3, 0, '3', KOYU, 12, dx=10, dy=17)
assert f(-1) == f(3) == 0 and f(-1.01) < 0 and f(-.99) < 0 and f(2.9) < 0 < f(3.1)
T.soru('Başkatsayısı 1 olan üçüncü dereceden P(x) polinomunun grafiği x eksenine x = −1 noktasında teğettir '
       've ekseni x = 3 noktasında kesmektedir.',
       sayi(-8, -6, -4, 4, 8), f(1),
       'P(x) = (x + 1)²(x − 3) → P(1) = 4 · (−2) = −8.',
       sekil=g.svg(), sor='Buna göre P(1) kaçtır?')

# 24
r3 = Poly(x**3 - 3 * x**2 - 4 * x + 2, x).all_roots()
T.soru('x³ − 3x² − 4x + 2 = 0 denkleminin kökleri x<sub>1</sub>, x<sub>2</sub> ve x<sub>3</sub> olduğuna göre '
       'x<sub>1</sub>² + x<sub>2</sub>² + x<sub>3</sub>² toplamı kaçtır?',
       sayi(1, 5, 9, 13, 17), round(sum(float(r.evalf(30))**2 for r in r3), 9),
       'Kökler toplamı 3, ikişerli çarpımlar toplamı −4 → 9 − 2·(−4) = 17.')

# 25
T.soru('P(x) = x<sup>5</sup> + 2x³ + x + 7 polinomunun x² + 1 ile bölümünden kalan kaçtır?',
       sayi(1, 5, 7, 9, 11), rem(x**5 + 2 * x**3 + x + 7, x**2 + 1, x),
       'x² = −1 yazılır: x<sup>5</sup> = x, 2x³ = −2x → x − 2x + x + 7 = 7.')

# 26 — üç kök + y kesişimi
f = lambda t: (t + 2) * (t - 1) * (t - 4)
assert f(0) == 8 and f(-2) == f(1) == f(4) == 0
g = Graf(-3, 5, -10.5, 11.5, 31, 8.5)
g.egri(f, -2.4, 4.4)
for m, dx in ((-2, 11), (1, -9), (4, 10)):
    g.isaret_x(m, ''); g.nokta(m, 0)
    g.yazi(m, 0, str(m).replace('-', '−'), KOYU, 12, dx=dx, dy=17)
g.nokta(0, 8)
g.yazi(0, 8, '8', KOYU, 12, dx=12, dy=2)
T.soru('Üçüncü dereceden P(x) polinomunun grafiği aşağıda verilmiştir.',
       sayi(-12, -8, -6, 6, 8), f(2 * 1),
       'P(x) = k(x + 2)(x − 1)(x − 4), P(0) = 8 → k = 1. İstenen P(2) = −8.',
       sekil=g.svg(), sor='Buna göre P(2x) polinomunun x − 1 ile bölümünden kalan kaçtır?')

# 27 — grafikten kalan
P = x * (x + 1) * (x - 2) / 2 - 2 * x + 1
f = lambda t: t * (t + 1) * (t - 2) / 2 - 2 * t + 1
assert f(-1) == 3 and f(2) == -3
g = Graf(-2.7, 3.6, -4, 4.5, 37, 22)
g.parca((-1, 0), (-1, 3), GRI, 1, True); g.parca((-1, 3), (0, 3), GRI, 1, True)
g.parca((2, 0), (2, -3), GRI, 1, True); g.parca((0, -3), (2, -3), GRI, 1, True)
g.egri(f, -2.2, 3.2)
g.isaret_x(-1, '−1'); g.isaret_x(2, '2', True)
g.isaret_y(3, '3', True); g.isaret_y(-3, '−3')
g.nokta(-1, 3); g.nokta(2, -3)
kalan = rem(P, expand((x + 1) * (x - 2)), x)
assert expand(kalan - interpolate([(-1, 3), (2, -3)], x)) == 0
T.soru('P(x) polinomunun grafiği aşağıda verilmiştir.',
       [('−2x − 1', -2 * x - 1), ('x − 5', x - 5), ('2x − 1', 2 * x - 1), ('−2x + 1', -2 * x + 1), ('2x + 5', 2 * x + 5)],
       kalan,
       'Kalan mx + n: P(−1) = 3, P(2) = −3 → −m + n = 3, 2m + n = −3 → −2x + 1.',
       sekil=g.svg(), sor='Buna göre P(x)’in (x + 1)(x − 2) ile bölümünden kalan aşağıdakilerden hangisidir?')

# 28
r3 = Poly(2 * x**3 - 6 * x**2 + 5 * x - 8, x).all_roots()
assert len(r3) == 3
top = sum(complex(r.evalf(30)) for r in r3)
car = 1
for r in r3:
    car *= complex(r.evalf(30))
T.soru('P(x) = 2x³ − 6x² + 5x − 8 polinomunun köklerinin toplamı ile köklerinin çarpımının toplamı kaçtır?',
       sayi(1, 7, 9, 11, 13), round((top + car).real, 9),
       'Toplam = 6/2 = 3, çarpım = 8/2 = 4 → 7.')

# 29 — grafik öncülleri
P = (x + 2)**2 * (x - 1) * (x - 3) / 4
f = lambda t: (t + 2)**2 * (t - 1) * (t - 3) / 4
g = Graf(-3.7, 3.9, -5, 10, 35, 12)
g.egri(f, -3.2, 3.35)
for m, dx in ((-2, 0), (1, -9), (3, 10)):
    g.isaret_x(m, ''); g.nokta(m, 0)
    g.yazi(m, 0, str(m).replace('-', '−'), KOYU, 12, dx=dx, dy=18)
d1 = rem(P, expand((x - 1) * (x - 3)), x) == 0
d2 = 3 >= sum(roots(Poly(P, x)).values())   # teğetlik çift kat: en az 2 + 1 + 1
d3 = P.subs(x, 2) < 0
assert f(-2.1) > 0 and f(-1.9) > 0
T.soru('P(x) polinomunun grafiği aşağıda verilmiştir.',
       onc_sik({i for i, d in enumerate((d1, d2, d3), 1) if d}), True,
       'Kökler 1 ve 3 → I doğru. −2’de teğet (en az çift kat) → der P ≥ 4, II yanlış. P(2) &lt; 0 → III doğru.',
       sekil=g.svg(),
       sor='Buna göre' + onculler('P(x), x² − 4x + 3 ile tam bölünür.', 'P(x)’in derecesi 3 olabilir.',
                                   'P(x)’in x − 2 ile bölümünden kalan negatiftir.') + 'ifadelerinden hangileri doğrudur?')

# 30
kalanlar = set()
for R in (1, x, x**2 - 5):
    Q = expand((x + 2) * R + 4)
    kalanlar.add(expand(rem(expand((x - 1) * Q + 3), expand((x - 1) * (x + 2)), x)))
assert len(kalanlar) == 1
T.soru('Aşağıda iki bölme işlemi verilmiştir.',
       [('x + 4', x + 4), ('3x + 4', 3 * x + 4), ('4x + 1', 4 * x + 1), ('4x + 3', 4 * x + 3), ('4x − 1', 4 * x - 1)],
       kalanlar.pop(),
       'P = (x − 1)[(x + 2)R + 4] + 3 → kalan 4(x − 1) + 3 = 4x − 1.',
       sekil='<div style="display:flex;gap:0;justify-content:center">' + bolme('P(x)', 'x − 1', 'Q(x)', '3').replace('width="150"', 'width="138"').replace('height="82"', 'height="75"')
             + bolme('Q(x)', 'x + 2', 'R(x)', '4').replace('width="150"', 'width="138"').replace('height="82"', 'height="75"') + '</div>',
       sor='Buna göre P(x)’in (x − 1)(x + 2) ile bölümünden kalan aşağıdakilerden hangisidir?')

assert len(T.S) == 30
T.yaz(D)
