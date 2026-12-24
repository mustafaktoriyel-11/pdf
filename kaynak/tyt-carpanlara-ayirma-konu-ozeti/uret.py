"""TYT Çarpanlara Ayırma konu özeti (mavi tema, 10 kutu, 5 sayfa). Kullanım: python3 uret.py -> konu-ozeti.html"""
import os, sys, re, itertools
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.dont_write_bytecode = True
from ayt_ozet import *

PID = 'tyt-carpanlara-ayirma-konu-ozeti'
NOKTA = [-7.3, -4, -1.7, .4, 1.3, 2.6, 5.1, 8, 11.5]
ACIK, ORTA, TUR_A = '#e8ecfd', '#cbd4fa', '#fde6cc'


def esit(f, g, n=1):
    """İki ifade örnek noktalarda eşit mi?"""
    for p in itertools.product(NOKTA, repeat=n):
        try:
            assert abs(f(*p) - g(*p)) < 1e-6 * (1 + abs(f(*p))), p
        except ZeroDivisionError:
            pass
    return True


# ---------- SVG yardımcıları ----------
def svg(w, h, *g):
    return f'<svg class="graf" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{"".join(g)}</svg>'


def olcek(s, k):
    """SVG'yi viewBox'ı koruyarak küçültür."""
    w, h = map(float, re.search(r'viewBox="0 0 (\S+) (\S+)"', s).groups())
    return re.sub(r'width="[^"]*" height="[^"]*">', f'width="{w*k:g}" height="{h*k:g}">', s, count=1)


def alan(x, y, w, h, dolgu=ACIK, cizgi=LACIVERT, kesik=False):
    ek = ' stroke-dasharray="5 3"' if kesik else ''
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{dolgu}" stroke="{cizgi}" stroke-width="1.6"{ek}/>'


def yz(x, y, m, renk=LACIVERT, boy=15, hiza='middle'):
    return (f'<text x="{x}" y="{y}" text-anchor="{hiza}" font-family="DejaVu Sans" font-size="{boy}" '
            f'font-weight="700" fill="{renk}">{m}</text>')


def ok(x1, x2, y, m):
    return (f'<path d="M{x1} {y}H{x2}M{x2-7} {y-4}L{x2} {y}L{x2-7} {y+4}" fill="none" stroke="{TURUNCU}" stroke-width="2"/>'
            + yz((x1 + x2) / 2, y - 9, m, TURUNCU, 12))


# ================= 1. Ortak çarpan =================
a, b, c = 80, 150, 90
G = svg(420, a + 46,
        alan(80, 24, b, a), alan(80 + b, 24, c, a, TUR_A),
        yz(80 + b / 2, 16, 'b'), yz(80 + b + c / 2, 16, 'c'), yz(66, 24 + a / 2 + 5, 'a'),
        yz(80 + b / 2, 24 + a / 2 + 5, 'ab'), yz(80 + b + c / 2, 24 + a / 2 + 5, 'ac'),
        yz(80 + (b + c) / 2, a + 43, 'genişlik b + c', TURUNCU, 13))
esit(lambda a, b, c: a * b + a * c, lambda a, b, c: a * (b + c), 3)
# örnek 1: xy = 5, x + y = 7
kokler = [(7 + s * 29 ** .5) / 2 for s in (1, -1)]
assert all(yakin(x * x * (7 - x) + x * (7 - x) ** 2, 35) for x in kokler)
esit(lambda a: (a - 4) ** 2 + 3 * (4 - a), lambda a: (a - 4) * (a - 7))
esit(lambda x, a: x * (a - 2) - (2 - a), lambda x, a: (a - 2) * (x + 1), 2)
B1 = kutu(1, 'Ortak Çarpan Parantezi', 'Her terimde bulunan çarpanı parantezin dışına al.',
    G + formul('a·b + a·c = a·(b + c)', 'b − a = −(a − b)'),
    ornek(1, 'x · y = 5 ve x + y = 7 ise x²y + xy² kaçtır?', ['xy · (x + y) = 5 · 7'], '35'),
    ornek(2, '(a − 4)² + 3(4 − a) ifadesini çarpanlarına ayır.',
          ['(a − 4)² − 3(a − 4)'], '(a − 4)(a − 7)'),
    hata('x(a − 2) − (2 − a)', '(a − 2)(x − 1)', '(a − 2)(x + 1)'))

# ================= 2. Gruplandırma =================
x, y, a, b = 150, 90, 56, 38
G = svg(400, a + b + 34,
        alan(80, 26, x, a), alan(80 + x, 26, y, a, ORTA), alan(80, 26 + a, x, b, TUR_A), alan(80 + x, 26 + a, y, b, '#f9d3a8'),
        yz(80 + x / 2, 17, 'x'), yz(80 + x + y / 2, 17, 'y'), yz(66, 26 + a / 2 + 5, 'a'), yz(66, 26 + a + b / 2 + 5, 'b'),
        yz(80 + x / 2, 26 + a / 2 + 5, 'ax'), yz(80 + x + y / 2, 26 + a / 2 + 5, 'ay'),
        yz(80 + x / 2, 26 + a + b / 2 + 5, 'bx'), yz(80 + x + y / 2, 26 + a + b / 2 + 5, 'by'))
esit(lambda x, y, a: a * x + a * y + 3 * x + 3 * y, lambda x, y, a: (a + 3) * (x + y), 3)
esit(lambda a, b: a * a - a * b + 5 * a - 5 * b, lambda a, b: (a - b) * (a + 5), 2)
x_, y_ = 4.5, 2.5
assert x_ - y_ == 2 and x_ + y_ == 7 and x_ ** 2 - y_ ** 2 + 3 * x_ - 3 * y_ == 20
esit(lambda a, b: a * b - 5 * a - b + 5, lambda a, b: (a - 1) * (b - 5), 2)
B2 = kutu(2, 'Gruplandırma', 'Terimleri grupla, her gruptan ortak çarpan al, aynı çıkan parantezi dışarı al.',
    G + formul('ax + ay + bx + by = (a + b)(x + y)'),
    ornek(1, 'a² − ab + 5a − 5b ifadesini çarpanlarına ayır.', ['a(a − b) + 5(a − b)'], '(a − b)(a + 5)'),
    ornek(2, 'x − y = 2 ve x + y = 7 ise x² − y² + 3x − 3y kaçtır?',
          ['(x − y)(x + y) + 3(x − y)', '(x − y)(x + y + 3) = 2 · 10'], '20'),
    hata('ab − 5a − b + 5', '(a − 1)(b + 5)', '(a − 1)(b − 5)'))

# ================= 3. İki kare farkı =================
a, b = 130, 50
L = (f'<path d="M20 28H{20+a-b}V{28+b}H{20+a}V{28+a}H20Z" fill="{ACIK}" stroke="{LACIVERT}" stroke-width="1.6"/>'
     f'<line x1="20" y1="{28+b}" x2="{20+a-b}" y2="{28+b}" stroke="{LACIVERT}" stroke-width="1.4" stroke-dasharray="4 3"/>')
X = 300
G = svg(490, a + 56,
        L, alan(20 + a - b, 28, b, b, '#fff', TURUNCU, True), yz(20 + a - b / 2, 28 + b / 2 + 5, 'b²', TURUNCU),
        yz(20 + a / 2, a + 48, 'a'), yz(20 + (a - b) / 2, 18, 'a − b'),
        yz(20 + (a - b) / 2, 28 + b / 2 + 5, 'I'), yz(20 + a / 2, 28 + b + (a - b) / 2 + 5, 'II'),
        ok(172, 226, 100, 'kes, taşı'),
        alan(X, 28 + b, a, a - b), alan(X + a, 28 + b, b, a - b, TUR_A),
        yz(X + a / 2, 28 + b + (a - b) / 2 + 5, 'II'), yz(X + a + b / 2, 28 + b + (a - b) / 2 + 5, 'I'),
        yz(X + (a + b) / 2, a + 48, 'a + b'), yz(X - 8, 28 + b + (a - b) / 2 + 5, 'a − b', hiza='end'))
esit(lambda a, b: a * a - b * b, lambda a, b: (a - b) * (a + b), 2)
esit(lambda x: (2 * x + 1) ** 2 - (x - 3) ** 2, lambda x: (x + 4) * (3 * x - 2))
esit(lambda x: 12 * x * x - 27, lambda x: 3 * (2 * x - 3) * (2 * x + 3))
esit(lambda x: 49 - x * x, lambda x: (7 - x) * (7 + x))
B3 = kutu(3, 'İki Kare Farkı', 'İki karenin farkı, farkları ile toplamlarının çarpımıdır.',
    G + formul('a² − b² = (a − b)(a + b)'),
    ornek(1, '(2x + 1)² − (x − 3)² ifadesini çarpanlarına ayır.', ['(2x + 1 − x + 3)(2x + 1 + x − 3)'], '(x + 4)(3x − 2)'),
    ornek(2, '12x² − 27 ifadesini çarpanlarına ayır.', ['3(4x² − 9)'], '3(2x − 3)(2x + 3)'),
    hata('49 − x²', '(x − 7)(x + 7)', '(7 − x)(7 + x)'))

# ================= 4. Tam kare =================
a, b = 124, 62
G = svg(330, a + b + 30,
        alan(70, 24, a, a), alan(70 + a, 24, b, a, ORTA), alan(70, 24 + a, a, b, ORTA), alan(70 + a, 24 + a, b, b, TUR_A),
        yz(70 + a / 2, 16, 'a'), yz(70 + a + b / 2, 16, 'b'), yz(56, 24 + a / 2 + 5, 'a'), yz(56, 24 + a + b / 2 + 5, 'b'),
        yz(70 + a / 2, 24 + a / 2 + 5, 'a²'), yz(70 + a + b / 2, 24 + a / 2 + 5, 'ab'),
        yz(70 + a / 2, 24 + a + b / 2 + 5, 'ab'), yz(70 + a + b / 2, 24 + a + b / 2 + 5, 'b²'))
esit(lambda a, b: (a + b) ** 2, lambda a, b: a * a + 2 * a * b + b * b, 2)
esit(lambda a, b: (a - b) ** 2, lambda a, b: a * a - 2 * a * b + b * b, 2)
assert 103 ** 2 - 6 * 103 + 9 == 10000
for bb in (1, 2.5, -4):
    aa = (5 * bb - 3) / 2
    assert yakin(4 * aa * aa - 20 * aa * bb + 25 * bb * bb, 9)
esit(lambda x: (2 * x - 1) ** 2, lambda x: 4 * x * x - 4 * x + 1)
B4 = kutu(4, 'Tam Kare Açılımı', 'Terimlerin karelerine, çarpımlarının iki katını işaretiyle ekle.',
    G + formul('(a + b)² = a² + 2ab + b²', '(a − b)² = a² − 2ab + b²'),
    ornek(1, 'x = 103 için x² − 6x + 9 kaçtır?', ['(x − 3)² = 100²'], '10000'),
    ornek(2, '2a − 5b = −3 ise 4a² − 20ab + 25b² kaçtır?', ['(2a − 5b)² = (−3)²'], '9'),
    hata('(2x − 1)²', '4x² − 1', '4x² − 4x + 1'))

# ================= 5. Türetilmiş bağıntılar =================
a, b = 124, 52
s = a + b
G = svg(s + 120, s + 30,
        alan(60, 6, a, b), alan(60 + a, 6, b, a, ORTA), alan(60 + b, 6 + a, a, b), alan(60, 6 + b, b, a, ORTA),
        alan(60 + b, 6 + b, a - b, a - b, TUR_A),
        yz(60 + a / 2, 6 + b / 2 + 5, 'ab'), yz(60 + a + b / 2, 6 + a / 2 + 5, 'ab'),
        yz(60 + b + a / 2, 6 + a + b / 2 + 5, 'ab'), yz(60 + b / 2, 6 + b + a / 2 + 5, 'ab'),
        yz(60 + s / 2, 6 + s / 2 + 5, '(a−b)²', LACIVERT, 13),
        yz(60 + a / 2, s + 25, 'a'), yz(60 + a + b / 2, s + 25, 'b'),
        yz(46, 6 + b / 2 + 5, 'b'), yz(46, 6 + b + a / 2 + 5, 'a'))
esit(lambda a, b: (a + b) ** 2, lambda a, b: (a - b) ** 2 + 4 * a * b, 2)
esit(lambda a, b: a * a + b * b, lambda a, b: (a + b) ** 2 - 2 * a * b, 2)
esit(lambda a, b: a * a + b * b, lambda a, b: (a - b) ** 2 + 2 * a * b, 2)
esit(lambda x: (x + 1 / x) ** 2 - 2, lambda x: x * x + 1 / x ** 2)
esit(lambda x: (x - 1 / x) ** 2 + 2, lambda x: x * x + 1 / x ** 2)
assert all(
    yakin(((5 + s * 37 ** .5) / 2) ** 2 + ((-5 + s * 37 ** .5) / 2) ** 2, 31) for s in (1, -1))
assert 5 + 3 == 8 and 5 ** 2 + 3 ** 2 == 34 and 5 * 3 == 15
xx = 2 + 3 ** .5
assert yakin(xx ** 2 + 1 / xx ** 2, 14) and yakin(xx + 1 / xx, 4)
B5 = kutu(5, 'Türetilmiş Bağıntılar', 'Toplam, fark ve çarpımdan istenen ifadeye tam kare ile geç.',
    yandan(('(a + b)² = (a − b)² + 4ab', 'a² + b² = (a + b)² − 2ab', 'a² + b² = (a − b)² + 2ab',
            f"<span>x² + {kesir(1, 'x²')} = (x + {kesir(1, 'x')})² − 2</span>",
            f"<span>x² + {kesir(1, 'x²')} = (x − {kesir(1, 'x')})² + 2</span>",
            'Kesirli eşitliklerde x ≠ 0'), G),
    ornek(1, 'x² + y² = 34 ve x + y = 8 ise x · y kaçtır?', ['34 = 64 − 2xy'], 'x · y = 15'),
    ornek(2, f"x &gt; 0 ve x² + {kesir(1, 'x²')} = 14 ise x + {kesir(1, 'x')} kaçtır?",
          [f"(x + {kesir(1, 'x')})² = 14 + 2 = 16"], '4'),
    hata('a − b = 5, ab = 3', 'a² + b² = 25 − 6 = 19', 'a² + b² = 25 + 6 = 31'))

# ================= 6. Küpler =================
def P(x, y, z):
    return f'{150 + (x - y) * .866:.1f} {172 - z + (x + y) * .5:.1f}'.replace(' ', ',')


def yuz(noktalar, dolgu, cizgi=LACIVERT):
    return (f'<polygon points="{" ".join(P(*p) for p in noktalar)}" fill="{dolgu}" stroke="{cizgi}" '
            f'stroke-width="1.5" stroke-linejoin="round"/>')


A, Bk = 96, 44
k = A - Bk
G = svg(330, 276,
        # üst, sağ (x = A) ve sol (y = A) yüzler; (A, A, A) köşesinden b küpü çıkarılmış
        yuz([(0, 0, A), (A, 0, A), (A, k, A), (k, k, A), (k, A, A), (0, A, A)], ACIK),
        yuz([(A, 0, 0), (A, A, 0), (A, A, k), (A, k, k), (A, k, A), (A, 0, A)], ORTA),
        yuz([(0, A, 0), (A, A, 0), (A, A, k), (k, A, k), (k, A, A), (0, A, A)], '#aebcf5'),
        yuz([(k, k, k), (A, k, k), (A, A, k), (k, A, k)], TUR_A, TURUNCU),
        yuz([(k, k, k), (k, A, k), (k, A, A), (k, k, A)], '#f9d3a8', TURUNCU),
        yuz([(k, k, k), (A, k, k), (A, k, A), (k, k, A)], '#f3bd85', TURUNCU),
        yz(98, 263, 'a'), yz(202, 263, 'a'), yz(52, 177, 'a'),
        yz(266, 68, 'b³ kesildi', TURUNCU, 13),
        f'<line x1="240" y1="74" x2="161" y2="129" stroke="{TURUNCU}" stroke-width="1.4"/>')
esit(lambda a, b: a ** 3 - b ** 3, lambda a, b: (a - b) * (a * a + a * b + b * b), 2)
esit(lambda a, b: a ** 3 + b ** 3, lambda a, b: (a + b) * (a * a - a * b + b * b), 2)
esit(lambda a, b: (a + b) ** 3, lambda a, b: a ** 3 + 3 * a * a * b + 3 * a * b * b + b ** 3, 2)
esit(lambda a, b: (a - b) ** 3, lambda a, b: a ** 3 - 3 * a * a * b + 3 * a * b * b - b ** 3, 2)
esit(lambda x: 54 * x ** 3 + 16, lambda x: 2 * (3 * x + 2) * (9 * x * x - 6 * x + 4))
assert 9 ** 3 + 3 * 9 ** 2 + 3 * 9 + 1 == 1000
esit(lambda a: a ** 3 - 27, lambda a: (a - 3) * (a * a + 3 * a + 9))
B6 = kutu(6, 'Küp Özdeşlikleri', 'Küp farkı ve toplamında ilk parantez, küpler arasındaki işareti alır.',
    yandan(('a³ − b³ = (a − b)(a² + ab + b²)', 'a³ + b³ = (a + b)(a² − ab + b²)',
            '(a + b)³ = a³ + 3a²b + 3ab² + b³', '(a − b)³ = a³ − 3a²b + 3ab² − b³'), olcek(G, .9)),
    ornek(1, '54x³ + 16 ifadesini çarpanlarına ayır.', ['2(27x³ + 8) = 2((3x)³ + 2³)'], '2(3x + 2)(9x² − 6x + 4)'),
    ornek(2, 'x = 9 için x³ + 3x² + 3x + 1 kaçtır?', ['(x + 1)³ = 10³'], '1000'),
    hata('a³ − 27', '(a − 3)³', '(a − 3)(a² + 3a + 9)'))

# ================= 7. x² + bx + c =================
x, m, n = 130, 46, 82
G = svg(360, x + n + 34,
        alan(80, 26, x, x), alan(80 + x, 26, m, x, ORTA), alan(80, 26 + x, x, n, ORTA), alan(80 + x, 26 + x, m, n, TUR_A),
        yz(80 + x / 2, 17, 'x'), yz(80 + x + m / 2, 17, 'm'), yz(66, 26 + x / 2 + 5, 'x'), yz(66, 26 + x + n / 2 + 5, 'n'),
        yz(80 + x / 2, 26 + x / 2 + 5, 'x²'), yz(80 + x + m / 2, 26 + x / 2 + 5, 'mx'),
        yz(80 + x / 2, 26 + x + n / 2 + 5, 'nx'), yz(80 + x + m / 2, 26 + x + n / 2 + 5, 'mn'))
esit(lambda x, m, n: x * x + (m + n) * x + m * n, lambda x, m, n: (x + m) * (x + n), 3)
esit(lambda x, y: x * x + 3 * x * y - 10 * y * y, lambda x, y: (x + 5 * y) * (x - 2 * y), 2)
esit(lambda x: 4 ** x - 6 * 2 ** x + 8, lambda x: (2 ** x - 2) * (2 ** x - 4))
esit(lambda x: x * x - x - 12, lambda x: (x - 4) * (x + 3))
B7 = kutu(7, 'x² + bx + c Biçimi', 'Çarpımı c, toplamı b olan m ve n sayılarını bul.',
    G + formul('x² + (m + n)x + mn = (x + m)(x + n)'),
    ornek(1, 'x² + 3xy − 10y² ifadesini çarpanlarına ayır.', ['Çarpım −10, toplam 3: 5 ve −2'], '(x + 5y)(x − 2y)'),
    ornek(2, '4ˣ − 6 · 2ˣ + 8 ifadesini çarpanlarına ayır.', ['2ˣ = t: t² − 6t + 8'], '(2ˣ − 2)(2ˣ − 4)'),
    hata('x² − x − 12', '(x + 4)(x − 3)', '(x − 4)(x + 3)'))

# ================= 8. ax² + bx + c =================
def hap(x, y, m, dolgu):
    return (f'<rect x="{x-44}" y="{y-19}" width="88" height="38" rx="8" fill="{dolgu}" stroke="{LACIVERT}" stroke-width="1.6"/>'
            + yz(x, y + 6, m, LACIVERT, 17))


G = svg(440, 172,
        yz(90, 18, '4x²', MAVI), yz(250, 18, '+3', MAVI),
        f'<path d="M136 58L204 124M136 124L204 58" stroke="{TURUNCU}" stroke-width="2.2" fill="none"/>',
        hap(90, 56, '2x', ACIK), hap(250, 56, '+1', TUR_A), hap(90, 126, '2x', ACIK), hap(250, 126, '+3', TUR_A),
        yz(312, 62, '→ (2x + 1)', hiza='start'), yz(312, 132, '→ (2x + 3)', hiza='start'),
        yz(170, 165, 'çaprazlar: 2x·3 + 2x·1 = 8x', TURUNCU, 13))
esit(lambda x: 4 * x * x + 8 * x + 3, lambda x: (2 * x + 1) * (2 * x + 3))
assert [k for k in range(-50, 51) if 3 * 2 ** 2 + k * 2 - 10 == 0] == [-1]
esit(lambda x: 3 * x * x - x - 10, lambda x: (x - 2) * (3 * x + 5))
esit(lambda a, b: 6 * a * a + 7 * a * b - 3 * b * b, lambda a, b: (3 * a - b) * (2 * a + 3 * b), 2)
esit(lambda x: (2 * x + 2) * (x + 1), lambda x: 2 * x * x + 4 * x + 2)
esit(lambda x: (2 * x + 1) * (x + 2), lambda x: 2 * x * x + 5 * x + 2)
B8 = kutu(8, 'ax² + bx + c Biçimi', 'Baş terimi ve sabiti ayır; çapraz çarpımların toplamı ortadaki terim olmalı.',
    G + formul('4x² + 8x + 3 = (2x + 1)(2x + 3)'),
    ornek(1, '3x² + kx − 10 ifadesinin bir çarpanı x − 2 ise k kaçtır?',
          ['3x² + kx − 10 = (x − 2)(3x + 5)'], 'k = −1'),
    ornek(2, '6a² + 7ab − 3b² ifadesini çarpanlarına ayır.', ['3a · 3b + 2a · (−b) = 7ab'], '(3a − b)(2a + 3b)'),
    hata('2x² + 5x + 2', '(2x + 2)(x + 1)', '(2x + 1)(x + 2)'))

# ================= 9. Sadeleştirme =================
def dogru():
    X = lambda v: 60 + (v + 3) * 46
    g = [f'<line x1="30" y1="36" x2="420" y2="36" stroke="{MAVI}" stroke-width="3"/>',
         f'<path d="M426 36l-10-5v10z" fill="{MAVI}"/>']
    for v in range(-3, 5):
        g.append(f'<line x1="{X(v)}" y1="31" x2="{X(v)}" y2="41" stroke="#222" stroke-width="1.3"/>')
        g.append(yz(X(v), 60, str(v).replace('-', '−'), '#222', 13))
    for v in (-1, 2):
        g.append(f'<circle cx="{X(v)}" cy="36" r="6.5" fill="#fff" stroke="{TURUNCU}" stroke-width="2.6"/>')
        g.append(yz(X(v), 18, 'tanımsız', TURUNCU, 12))
    return svg(450, 66, *g)


esit(lambda x: (x - 2) * (x + 3) / ((x - 2) * (x + 1)), lambda x: (x + 3) / (x + 1))
assert [v for v in range(-3, 5) if (v - 2) * (v + 1) == 0] == [-1, 2]
assert [v for v in range(-100, 101) if v != 3 and (v * v + 2 * v - 15) / (v - 3) == 12] == [7]
esit(lambda a: (a * a - 4 * a + 4) / (2 - a), lambda a: 2 - a)
esit(lambda x: (2 * x + 6) / (2 * x), lambda x: (x + 3) / x)
ust = formul(f"<span>{kesir('(x − 2)(x + 3)', '(x − 2)(x + 1)')} = {kesir('x + 3', 'x + 1')}</span>")
B9 = kutu(9, 'Kesirleri Sadeleştirme', 'Önce pay ve paydayı çarpanlarına ayır, sonra ortak çarpanı sadeleştir.',
    ust + dogru() + '<div class="kural">İlk paydayı 0 yapan değerler sadeleşse de alınamaz: x ≠ 2, x ≠ −1</div>',
    ornek(1, f"x ≠ 3 ve {kesir('x² + 2x − 15', 'x − 3')} = 12 ise x kaçtır?",
          [f"{kesir('(x + 5)(x − 3)', 'x − 3')} = x + 5 = 12"], 'x = 7'),
    ornek(2, f"a ≠ 2 ise {kesir('a² − 4a + 4', '2 − a')} ifadesi neye eşittir?",
          [kesir('(2 − a)²', '2 − a')], '2 − a'),
    hata(f"{kesir('2x + 6', '2x')} (x ≠ 0)", '6', kesir('x + 3', 'x')))

# ================= 10. Tam kareye tamamlama =================
x, k = 140, 56
G = svg(420, x + k + 34,
        alan(80, 26, x, x), alan(80 + x, 26, k, x, ORTA), alan(80, 26 + x, x, k, ORTA),
        alan(80 + x, 26 + x, k, k, '#fff', TURUNCU, True),
        yz(80 + x / 2, 17, 'x'), yz(80 + x + k / 2, 17, 'k'), yz(66, 26 + x / 2 + 5, 'x'), yz(66, 26 + x + k / 2 + 5, 'k'),
        yz(80 + x / 2, 26 + x / 2 + 5, 'x²'), yz(80 + x + k / 2, 26 + x / 2 + 5, 'kx'),
        yz(80 + x / 2, 26 + x + k / 2 + 5, 'kx'), yz(80 + x + k / 2, 26 + x + k / 2 + 5, 'k²', TURUNCU),
        yz(80 + x + k + 14, 26 + x + k / 2 + 5, '← eksik köşe', TURUNCU, 13, 'start'))
esit(lambda x, k: x * x + 2 * k * x, lambda x, k: (x + k) ** 2 - k * k, 2)
izgara = [i / 2 for i in range(-30, 31)]
assert max(v * (14 - v) for v in izgara if 0 < v < 14) == 49
esit(lambda x: x * (14 - x), lambda x: 49 - (x - 7) ** 2)
assert [m for m in range(-100, 101) if min(v * v - 12 * v + m for v in izgara) == 5] == [41]
esit(lambda x: x * x + 8 * x, lambda x: (x + 4) ** 2 - 16)
B10 = kutu(10, 'Tam Kareye Tamamlama', 'x²’nin katsayısı 1 ise x’in katsayısının yarısının karesini ekleyip çıkar.',
    G + formul('x² + 2kx + c = (x + k)² + c − k²') + formul('x gerçek sayıysa en küçük değer: c − k²'),
    ornek(1, 'Çevresi 28 cm olan bir dikdörtgenin alanı en çok kaç cm²’dir?',
          ['x(14 − x) = 49 − (x − 7)²'], '49'),
    ornek(2, 'x gerçek sayı; x² − 12x + m’nin en küçük değeri 5 ise m kaçtır?',
          ['(x − 6)² + m − 36, m − 36 = 5'], 'm = 41'),
    hata('x² + 8x', '(x + 4)²', '(x + 4)² − 16'))

yaz(D, PID, 'Çarpanlara Ayırma', 'Çarpanlara Ayırma – Konu Özeti',
    ['Ortak çarpan', 'Gruplandırma', 'Özdeşlikler', 'Üç terimliler', 'Sadeleştirme', 'Tam kareye tamamlama'],
    '', 'ÇARPANLARA AYIRMA', [[B1, B2], [B3, B4], [B5, B6], [B7, B8], [B9, B10]], sinav='TYT')
