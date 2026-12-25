"""TYT Basit Eşitsizlikler testi (30 soru). Kullanım: python3 uret.py  ->  test.html"""
import os, sys, math
from fractions import Fraction as F
from itertools import product
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.dont_write_bytecode = True
from ayt_test import *

T = Test('tyt-basit-esitsizlikler-yeni-nesil-test', 'Basit Eşitsizlikler',
         ['Aralıklar', 'Eşitsizlik özellikleri', 'Birinci derece eşitsizlikler', 'Aralıklarla işlemler',
          'Gerçek yaşam problemleri'], sure=50, sinav='TYT')


def m(v):
    return str(v).replace('-', '−')


def S(*v):
    """Sayısal şıklar: küçükten büyüğe."""
    return [(m(i), i) for i in sorted(v)]


IZ = [F(i, 20) for i in range(-600, 601)]          # −30 … 30, adım 1/20
Z = range(-100, 101)


def icinde(x, I):
    a, b, aa, ba = I                                # (sol, sağ, sol açık mı, sağ açık mı)
    return (a is None or (x > a if aa else x >= a)) and (b is None or (x < b if ba else x <= b))


def yaz_aralik(I):
    a, b, aa, ba = I
    return (('(' if aa else '[') + ('−∞' if a is None else m(a)) + ', ' + ('∞' if b is None else m(b))
            + (')' if ba else ']'))


def tamlar(I):
    return [n for n in Z if icinde(n, I)]


def ic_aralik(a, b, n=60):
    """(a, b) açık aralığından, uçlara çok yakın değerler dâhil örnekler."""
    e = F(1, 10 ** 6)
    return [a + e, b - e] + [a + F(b - a) * i / n for i in range(1, n)]


def eksen(c, X, y, x0, x1, isaretler):
    s, t = X(x0), X(x1)
    c.cizgi(s - 10, y, t + 10, y, '#222', 1.3)
    c.yol(f'M{t+16} {y}l-8-4v8zM{s-16} {y}l8-4v8z', '#222', 'none', 0)
    for v, ad in isaretler:
        c.cizgi(X(v), y - 4, X(v), y + 4, '#222', 1.3)
        c.yazi(X(v), y + 20, ad, 12, '#222')


def dilim(c, X, y, I, x0, x1, renk=MAVI):
    a, b, aa, ba = I
    p = X(a) if a is not None else X(x0) - 8
    q = X(b) if b is not None else X(x1) + 8
    c.cizgi(p, y, q, y, renk, 4.5)
    for v, acik in ((a, aa), (b, ba)):
        if v is not None:
            c.daire(X(v), y, 5, '#fff' if acik else renk, renk, 2.2)


def dogrular(satir, x0, x1, ad_en=28, w=300, adim=40, tikler=None):
    """satir: [(ad, aralık, renk)] — aynı ölçekte alt alta sayı doğruları."""
    birim = (w - ad_en - 36) / (x1 - x0)
    X = lambda v: round(ad_en + 18 + (v - x0) * birim, 2)
    c = Cizim(w, 14 + (len(satir) - 1) * adim + 28)
    for i, (ad, I, renk) in enumerate(satir):
        y = 14 + i * adim
        if ad:
            c.yazi(8, y + 5, ad, 13, LACIVERT, 'start')
        eksen(c, X, y, x0, x1, [(v, m(v)) for v in (tikler or range(x0, x1 + 1))])
        dilim(c, X, y, I, x0, x1, renk)
    return c.svg()


def noktali(noktalar, x0=-4, x1=4, w=290):
    """Sayı doğrusunda adlandırılmış noktalar: [(konum, ad)]."""
    birim = (w - 44) / (x1 - x0)
    X = lambda v: round(22 + float(v - x0) * birim, 2)
    c = Cizim(w, 46)
    eksen(c, X, 18, x0, x1, noktalar)
    for v, _ in noktalar:
        c.daire(X(v), 18, 3.6, MAVI, MAVI)
    return c.svg()


def kume_adi(d):
    ad = [r for r in ('I', 'II', 'III') if r in d]
    if len(ad) == 1:
        return 'Yalnız ' + ad[0]
    return ' ve '.join(ad) if len(ad) == 2 else 'I, II ve III'


def oncul_sik(dogru_kume, *secenek):
    return [(kume_adi(s), set(s) == dogru_kume) for s in secenek]


# ================= Aralıklar =================
# 1
I1 = (-3, 4, True, False)
ad = [(-3, 4, True, False), (-3, 4, False, False), (-3, 4, False, True), (-3, 4, True, True), (None, 4, True, False)]
T.soru('Aşağıdaki sayı doğrusunda x gerçek sayısının alabileceği değerler gösterilmiştir.',
       [(yaz_aralik(a), all(icinde(u, a) == icinde(u, I1) for u in IZ)) for a in ad], True,
       cozum=f'{m(I1[0])} dâhil değil (boş nokta), {I1[1]} dâhil (dolu nokta) → {yaz_aralik(I1)}.',
       sekil=dogrular([('', I1, MAVI)], -5, 6, ad_en=0), sor='Bu aralığın gösterimi aşağıdakilerden hangisidir?')

# 2
I2 = (-4, 3, False, True)
n2 = len(tamlar(I2))
T.soru('Sayı doğrusunda A aralığı gösterilmiştir.', S(7, 8, 9, 10, 11), n2,
       cozum=f'Tam sayılar {m(tamlar(I2)[0])}, …, {tamlar(I2)[-1]} → {n2} tane.',
       sekil=dogrular([('A', I2, MAVI)], -5, 5), sor='A aralığında kaç tam sayı vardır?')

# 3
A, B = (-3, 4, False, True), (-1, 6, True, False)
ort = [n for n in Z if icinde(n, A) and icinde(n, B)]
T.soru('A ve B aralıkları aynı ölçekli sayı doğrularında gösterilmiştir.', S(3, 4, 5, 6, 10), sum(ort),
       cozum=f'A ∩ B = (−1, 4) → tam sayılar 0, 1, 2, 3 → toplam {sum(ort)}.',
       sekil=dogrular([('A', A, MAVI), ('B', B, TURUNCU)], -4, 7),
       sor='Buna göre A ∩ B kümesindeki tam sayıların toplamı kaçtır?')

# 4
onc = [('x ≥ 3', '[3, ∞)', lambda u: u >= 3, (3, None, False, True)),
       ('−1 &lt; x ≤ 2', '(−1, 2]', lambda u: -1 < u <= 2, (-1, 2, True, False)),
       ('x &lt; 5', '(−∞, 5]', lambda u: u < 5, (None, 5, True, False))]
dk = {r for r, (_, g, f, I) in zip(('I', 'II', 'III'), onc) if all(f(u) == icinde(u, I) for u in IZ) and yaz_aralik(I) == g}
T.soru('x gerçek sayısı için aşağıda eşitsizlikler ve aralık gösterimleri eşleştirilmiştir.'
       + onculler(*[f'{e} &nbsp;→&nbsp; {g}' for e, g, _, _ in onc]),
       oncul_sik(dk, {'I'}, {'I', 'II'}, {'I', 'III'}, {'II', 'III'}, {'I', 'II', 'III'}), True,
       sor='Bu eşleştirmelerden hangileri doğrudur?',
       cozum='I ve II doğrudur. x &lt; 5 ifadesinde 5 dâhil olmadığından gösterim (−∞, 5) olmalıdır.')

# 5
ar = [(1, 4, False, False), (0, 5, True, True), (2, 6, False, True), (-2, 2, False, False), (-1, 3, True, False)]
say = [len(tamlar(a)) for a in ar]
T.soru('Aşağıdaki aralıklardan hangisinde bulunan tam sayıların sayısı diğer dördünden farklıdır?',
       [(yaz_aralik(a), say.count(s) == 1) for a, s in zip(ar, say)], True,
       cozum='[−2, 2] aralığında 5 tam sayı, diğerlerinin her birinde 4 tam sayı vardır.')

# 6
(a6,) = [a for a in Z if (2 * a + 1) - (a - 2) == 9]
en6 = max(tamlar((a6 - 2, 2 * a6 + 1, True, False)))
T.soru('Bir aralığın uzunluğu, uç noktalarının farkıdır.<br>(a − 2, 2a + 1] aralığının uzunluğu 9 birimdir.<br>'
       'Buna göre bu aralıktaki en büyük tam sayı kaçtır?', S(5, 6, 9, 12, 13), en6,
       cozum=f'(2a + 1) − (a − 2) = 9 → a = {a6}. Aralık ({a6-2}, {2*a6+1}] → en büyük {en6}.')

# ================= Eşitsizlik özellikleri =================
ciftler = [(a, b) for a in IZ[::10] for b in IZ[::10] if a < b]
# 7
ifd = [('−2a &lt; −2b', lambda a, b: -2 * a < -2 * b), ('a² &lt; b²', lambda a, b: a * a < b * b),
       ('3 − a &gt; 3 − b', lambda a, b: 3 - a > 3 - b),
       (f'{kesir(1, "a")} &gt; {kesir(1, "b")}', lambda a, b: a != 0 and b != 0 and F(1) / a > F(1) / b),
       ('a · b &lt; b²', lambda a, b: a * b < b * b)]
T.soru('a ve b gerçek sayıları için a &lt; b olduğu biliniyor.<br>Buna göre aşağıdakilerden hangisi her zaman doğrudur?',
       [(y, all(f(a, b) for a, b in ciftler)) for y, f in ifd], True,
       cozum='−1 ile çarpınca yön değişir: −a &gt; −b; iki tarafa 3 eklenir: 3 − a &gt; 3 − b.')

# 8
adim = [('4 − 2(x − 3) ≥ 16', lambda x: 4 - 2 * (x - 3) >= 16), ('4 − 2x + 6 ≥ 16', lambda x: 4 - 2 * x + 6 >= 16),
        ('−2x + 10 ≥ 16', lambda x: -2 * x + 10 >= 16), ('−2x ≥ 6', lambda x: -2 * x >= 6), ('x ≥ −3', lambda x: x >= -3)]
kumeler = [[f(u) for u in IZ] for _, f in adim]
ilk = next(i for i in range(1, 5) if kumeler[i] != kumeler[i - 1]) + 1
T.soru('Bir öğrenci bir eşitsizliği aşağıdaki adımlarla çözmüştür.',
       [('1. adım', ilk == 1), ('2. adım', ilk == 2), ('3. adım', ilk == 3), ('4. adım', ilk == 4), ('5. adım', ilk == 5)], True,
       sekil=tablo(*[[f'{i}. adım', s] for i, (s, _) in enumerate(adim, 1)]),
       sor='Bu çözümde ilk hata kaçıncı adımda yapılmıştır?',
       cozum='−2x ≥ 6 eşitsizliğinde −2’ye bölünce yön değişmelidir: x ≤ −3. Hata 5. adımdadır.')

# 9
poz = [F(i, 4) for i in range(1, 41)]
xy = [(-p, q) for p in poz for q in poz]
ifd = [('x + y &gt; 0', lambda x, y: x + y > 0), ('x · y &lt; 0', lambda x, y: x * y < 0),
       ('x − y &gt; 0', lambda x, y: x - y > 0), ('x² &lt; y²', lambda x, y: x * x < y * y),
       (f'{kesir("x", "y")} &gt; 0', lambda x, y: x / y > 0)]
T.soru('x ve y gerçek sayılarının sayı doğrusundaki yerleri aşağıda gösterilmiştir. Noktaların 0’a uzaklıkları '
       'hakkında bilgi verilmemektedir.', [(a, all(f(x, y) for x, y in xy)) for a, f in ifd], True,
       sekil=noktali([(-2, 'x'), (0, '0'), (2.5, 'y')]), sor='Buna göre aşağıdakilerden hangisi kesinlikle doğrudur?',
       cozum='x &lt; 0 &lt; y olduğundan çarpım negatiftir. Diğerleri sayıların büyüklüğüne göre değişir veya yanlıştır.')

# 10
ab = [(a, b) for a in [-p for p in poz] for b in [-p for p in poz] if a < b]
ifd = [('a² &gt; b²', lambda a, b: a * a > b * b), (f'{kesir(1, "a")} &gt; {kesir(1, "b")}', lambda a, b: 1 / a > 1 / b),
       ('a · b &gt; 0', lambda a, b: a * b > 0), ('a + b &lt; 0', lambda a, b: a + b < 0),
       ('a − b &gt; 0', lambda a, b: a - b > 0)]
T.soru('a ve b gerçek sayıları sayı doğrusunda aşağıdaki gibi sıralanmıştır.',
       [(y, not all(f(a, b) for a, b in ab)) for y, f in ifd], True,
       sekil=noktali([(-3, 'a'), (-1.5, 'b'), (0, '0')]), sor='Buna göre aşağıdakilerden hangisi yanlıştır?',
       cozum='a &lt; b olduğundan a − b &lt; 0’dır. Diğerleri a &lt; b &lt; 0 için her zaman doğrudur.')

# 11
import itertools
us3 = {'a': lambda a: a, 'a²': lambda a: a * a, 'a³': lambda a: a ** 3}
ornekler = ic_aralik(F(-1), F(0))
sira = [('a', 'a²', 'a³'), ('a', 'a³', 'a²'), ('a²', 'a³', 'a'), ('a³', 'a', 'a²'), ('a³', 'a²', 'a')]
T.soru('Sayı doğrusunda a gerçek sayısı −1 ile 0 arasında bir noktadır.',
       [(' &lt; '.join(s), all(us3[s[0]](a) < us3[s[1]](a) < us3[s[2]](a) for a in ornekler)) for s in sira], True,
       sekil=noktali([(-1, '−1'), (-0.45, 'a'), (0, '0'), (1, '1')], -1.5, 1.5),
       sor='Buna göre a, a² ve a³ sayılarının küçükten büyüğe sıralanışı hangisidir?',
       cozum='a = −0,5 için a² = 0,25 ve a³ = −0,125 → a &lt; a³ &lt; a².')

# 12
dgr = [F(i, 2) for i in range(-10, 11)]
abc = [(a, b, c) for a in dgr for b in dgr for c in dgr if a > b and c < 0]
onc = [(f'{kesir("a", "c")} &gt; {kesir("b", "c")}', lambda a, b, c: a / c > b / c),
       ('a − c &gt; b − c', lambda a, b, c: a - c > b - c), ('a · c &lt; b · c', lambda a, b, c: a * c < b * c)]
dk = {r for r, (_, f) in zip(('I', 'II', 'III'), onc) if all(f(*t) for t in abc)}
T.soru('a &gt; b ve c &lt; 0 olduğuna göre,' + onculler(*[y for y, _ in onc]),
       oncul_sik(dk, {'I'}, {'II'}, {'I', 'III'}, {'II', 'III'}, {'I', 'II', 'III'}), True,
       sor='ifadelerinden hangileri her zaman doğrudur?',
       cozum='c &lt; 0 ile bölme ve çarpma yönü değiştirir: I yanlış, III doğru. Çıkarma yönü korur: II doğru.')

# ================= Birinci derece =================
# 13
coz = lambda x: 5 - 2 * x <= 11
harfler = ['K', 'L', 'M', 'N', 'P']
cizgiler = [(None, -3, True, False), (-3, None, True, True), (-3, None, False, True), (None, 3, True, False), (3, None, False, True)]
T.soru('5 − 2x ≤ 11 eşitsizliğinin çözüm kümesi aşağıdaki sayı doğrularından birinde gösterilmiştir.',
       [(h, all(coz(u) == icinde(u, I) for u in IZ)) for h, I in zip(harfler, cizgiler)], True,
       sekil=dogrular([(h, I, MAVI) for h, I in zip(harfler, cizgiler)], -5, 5, adim=36, tikler=(-3, 0, 3)),
       sor='Çözüm kümesini gösteren sayı doğrusu hangisidir?',
       cozum='−2x ≤ 6 → x ≥ −3; −3 dâhildir: M.')

# 14
e14 = min(n for n in Z if F(n - 3, 2) > F(n + 1, 3))
T.soru(f'x bir tam sayı olmak üzere<div class="mb">{kesir("x − 3", 2)} &gt; {kesir("x + 1", 3)}</div>eşitsizliğini sağlayan en küçük x değeri kaçtır?',
       S(6, 8, 10, 11, 12), e14, cozum='3(x − 3) &gt; 2(x + 1) → x &gt; 11 → en küçük 12.')

# 15
c15 = [n for n in Z if n + 2 < 3 * n - 4 < n + 10]
T.soru('x + 2 &lt; 3x − 4 &lt; x + 10 eşitsizliğini sağlayan x tam sayılarının toplamı kaçtır?',
       S(9, 12, 15, 18, 22), sum(c15), cozum='x + 2 &lt; 3x − 4 → x &gt; 3; 3x − 4 &lt; x + 10 → x &lt; 7. 4 + 5 + 6 = 15.')

# 16
f16, g16 = (lambda x: x + 1), (lambda x: 7 - x)
g = Graf(-2.6, 8.2, -1.4, 8.4, 23, 18)
g.egri(f16, -2, 6.6)
g.egri(g16, -.6, 8, TURUNCU)
assert f16(3) == g16(3) == 4 and f16(-1) == 0 and g16(7) == 0
g.kilavuz(3, 4); g.nokta(3, 4, LACIVERT); g.isaret_x(3); g.isaret_y(4)
g.nokta(-1, 0); g.isaret_x(-1); g.nokta(7, 0, TURUNCU); g.isaret_x(7)
g.yazi(6, f16(6), 'f', MAVI, 14, 'end', dx=-9, egik=True)
g.yazi(.3, g16(.3), 'g', TURUNCU, 14, 'start', dx=8, dy=-3, egik=True)
c16 = [n for n in Z if 0 <= f16(n) < g16(n)]
T.soru('Şekilde doğrusal f ve g fonksiyonlarının grafikleri verilmiştir.', S(3, 4, 5, 8, 9), len(c16),
       sekil=g.svg(), sor='Buna göre 0 ≤ f(x) &lt; g(x) koşulunu sağlayan kaç x tam sayısı vardır?',
       cozum='f(x) ≥ 0 için x ≥ −1; f grafiği g’nin altında: x &lt; 3. Sayılar −1, 0, 1, 2 → 4 tane.')

# 17
(a17,) = [a for a in [F(i, 2) for i in range(-20, 21)] if all((a * u + 6 > 0) == (u < 3) for u in IZ)]
T.soru('a sıfırdan farklı bir gerçek sayıdır. ax + 6 &gt; 0 eşitsizliğinin çözüm kümesi aşağıda gösterilmiştir.',
       [('−3', -3), ('−2', -2), ('−' + kesir(1, 2), F(-1, 2)), ('2', 2), ('3', 3)], a17,
       sekil=dogrular([('', (None, 3, True, True), MAVI)], -2, 5, ad_en=0), sor='Buna göre a kaçtır?',
       cozum=f'Çözüm x &lt; 3 olduğundan a &lt; 0 ve x &lt; −{kesir(6, "a")} = 3 → a = −2.')

# 18
c18 = [n for n in Z if -4 <= 2 * n + 1 < 9]
T.soru('−4 ≤ 2x + 1 &lt; 9 eşitsizliğini sağlayan kaç x tam sayısı vardır?', S(3, 4, 5, 6, 7), len(c18),
       cozum='−5 ≤ 2x &lt; 8 → −2,5 ≤ x &lt; 4 → −2, −1, 0, 1, 2, 3: 6 tane.')

# ================= Aralıklarla işlemler =================
# 19
X19, Y19 = (-3, 5, True, True), (1, 4, True, True)
v = [x - y for x in ic_aralik(F(X19[0]), F(X19[1])) for y in ic_aralik(F(Y19[0]), F(Y19[1]))]
n19 = [n for n in Z if min(v) <= n <= max(v)]
T.soru('x ve y gerçek sayılarının alabileceği değerler sayı doğrularında gösterilmiştir.', S(7, 8, 9, 10, 11), len(n19),
       sekil=dogrular([('x', X19, MAVI), ('y', Y19, TURUNCU)], -4, 6),
       sor='Buna göre x − y farkı kaç farklı tam sayı değeri alabilir?',
       cozum='−4 &lt; −y &lt; −1 ile toplanır: −7 &lt; x − y &lt; 4 → −6, …, 3: 10 değer.')

# 20
v = [1 / x for x in ic_aralik(F(2), F(5))]
ad = [(F(1, 5), F(1, 2)), (F(-1, 2), F(-1, 5)), (F(2), F(5)), (F(1, 5), F(2)), (F(1, 2), F(5))]
kk = lambda q: ('−' if q < 0 else '') + (str(abs(q.numerator)) if q.denominator == 1 else kesir(abs(q.numerator), q.denominator))
T.soru(f'2 &lt; x &lt; 5 olduğuna göre {kesir(1, "x")} ifadesinin alabileceği değerlerin aralığı aşağıdakilerden hangisidir?',
       [(f'({kk(p)}, {kk(q)})', all(p < u < q for u in v) and min(v) - p < F(1, 1000) and q - max(v) < F(1, 1000)) for p, q in ad], True,
       cozum=f'Uçlar pozitif olduğundan ters alınınca yön değişir: {kesir(1, 5)} &lt; {kesir(1, "x")} &lt; {kesir(1, 2)}.')

# 21
v = [x * y for x in ic_aralik(F(-2), F(3)) for y in ic_aralik(F(1), F(4))]
n21 = [n for n in Z if min(v) <= n <= max(v)]
T.soru('x ve y gerçek sayılarının bulunduğu aralıklar tabloda verilmiştir.', S(10, 12, 14, 17, 19), len(n21),
       sekil=tablo(['Sayı', 'x', 'y'], ['Aralık', '(−2, 3)', '(1, 4)']),
       sor='Buna göre x · y çarpımı kaç farklı tam sayı değeri alabilir?',
       cozum='−2 · 4 = −8 ve 3 · 4 = 12 → −8 &lt; x · y &lt; 12 → 19 tam sayı.')

# 22
I22 = (-1, 2, False, False)
v = [2 * x * x + 1 for x in IZ if icinde(x, I22)]
T.soru('x gerçek sayısı sayı doğrusunda gösterilen aralıktadır.', S(8, 9, 10, 11, 12), min(v) + max(v),
       sekil=dogrular([('x', I22, MAVI)], -3, 4),
       sor='Buna göre 2x² + 1 ifadesinin alabileceği en büyük ve en küçük değerlerin toplamı kaçtır?',
       cozum='0 aralıkta olduğundan 0 ≤ x² ≤ 4 → 1 ≤ 2x² + 1 ≤ 9 → toplam 10.')

# 23
v = [x - 2 * y for x in Z if 3 < x < 7 for y in Z if 2 < y < 5]
T.soru('x ve y tam sayılar olmak üzere 3 &lt; x &lt; 7 ve 2 &lt; y &lt; 5’tir.<br>'
       'Buna göre x − 2y ifadesinin alabileceği en büyük değer kaçtır?', S(-4, -1, 0, 1, 2), max(v),
       cozum='x en büyük 6, y en küçük 3 seçilir: 6 − 6 = 0.')

# 24
ab = [(a, b) for a in ic_aralik(F(-4), F(-1), 30) for b in ic_aralik(F(2), F(6), 40)]
onc = [('−2 &lt; a + b &lt; 5', lambda a, b: a + b, -2, 5), ('−8 &lt; a · b &lt; −6', lambda a, b: a * b, -8, -6),
       ('1 &lt; a² &lt; 16', lambda a, b: a * a, 1, 16)]
dk = set()
for r, (_, f, p, q) in zip(('I', 'II', 'III'), onc):
    v = [f(a, b) for a, b in ab]
    if p < min(v) and max(v) < q:
        dk.add(r)
T.soru('a ve b gerçek sayıları için −4 &lt; a &lt; −1 ve 2 &lt; b &lt; 6’dır. Buna göre,' + onculler(*[o[0] for o in onc]),
       oncul_sik(dk, {'I'}, {'III'}, {'I', 'II'}, {'I', 'III'}, {'I', 'II', 'III'}), True,
       sor='ifadelerinden hangileri her zaman doğrudur?',
       cozum='I ve III doğru. a · b için −24 &lt; a · b &lt; −2 olduğundan II her zaman doğru değildir.')

# ================= Gerçek yaşam =================
# 25
fa, fb = (lambda d: 50 + F(d, 2)), (lambda d: d)
c = Cizim(300, 222)
X = lambda d: 44 + d * 1.1
Y = lambda t: 190 - t * .85
c.cizgi(44, 190, 282, 190, '#222', 1.2); c.cizgi(44, 190, 44, 14, '#222', 1.2)
c.yazi(8, 12, 'TL', 12, '#222', 'start'); c.yazi(296, 217, 'dakika', 12, '#222', 'end')
c.cizgi(X(0), Y(fa(0)), X(200), Y(float(fa(200))), MAVI, 2.4)
c.cizgi(X(0), Y(fb(0)), X(200), Y(fb(200)), TURUNCU, 2.4)
assert fa(100) == fb(100) == 100
c.cizgi(X(100), 190, X(100), Y(100), '#888', 1, True); c.cizgi(44, Y(100), X(100), Y(100), '#888', 1, True)
c.daire(X(100), Y(100), 3.6, LACIVERT)
for t in (50, 100):
    c.cizgi(40, Y(t), 48, Y(t), '#222', 1.2); c.yazi(37, Y(t) + 4, str(t), 12, '#222', 'end')
c.cizgi(X(100), 187, X(100), 193, '#222', 1.2); c.yazi(X(100), 207, '100', 12, '#222')
c.yazi(X(200) + 8, Y(float(fa(200))) + 5, 'A', 14, MAVI, 'start')
c.yazi(X(200) + 8, Y(fb(200)) + 5, 'B', 14, TURUNCU, 'start')
e25 = min(d for d in range(0, 1000) if fa(d) < fb(d))
T.soru('Bir telefon şirketinin A ve B tarifelerinde aylık ücretin konuşma süresine göre değişimi doğrusaldır.',
       S(51, 99, 100, 101, 151), e25, sekil=c.svg(),
       sor='Buna göre A tarifesinin B tarifesinden daha ucuz olması için ayda en az kaç tam dakika konuşulmalıdır?',
       cozum='Doğrular 100. dakikada kesişir (100 TL); bu anda ücretler eşittir. Sonrasında A alttadır → en az 101.')

# 26
k26 = max(k for k in range(0, 100) if 80 + 25 * k <= 600)
T.soru('Taşıma sınırı 600 kg olan bir yük asansörüne 80 kg’lık bir görevli ve her biri 25 kg olan koliler binecektir.<br>'
       'Buna göre asansör, görevliyle birlikte bir seferde en fazla kaç koli taşıyabilir?', S(20, 21, 22, 23, 24), k26,
       cozum='80 + 25n ≤ 600 → n ≤ 20,8 → en fazla 20.')

# 27
p27 = min(p for p in range(0, 101) if F(62 + 75 + p, 3) >= 70)
T.soru('Bir dersten geçmek için 100 üzerinden yapılan üç sınavın ortalaması en az 70 olmalıdır. Selin’in notları tabloda verilmiştir.',
       S(73, 75, 78, 80, 83), p27, sekil=tablo(['Sınav', '1.', '2.', '3.'], ['Not', '62', '75', '?']),
       sor='Selin’in dersten geçmesi için üçüncü sınavdan en az kaç alması gerekir?',
       cozum='62 + 75 + n ≥ 210 → n ≥ 73.')

# 28
t28 = [t for t in range(0, 100) if 125 <= 35 + 15 * t <= 200]
T.soru('İçinde 35 litre su bulunan 200 litrelik bir depoya dakikada 15 litre su akmaktadır. '
       'Su miktarı tablodaki gibi artmaktadır.', S(5, 6, 7, 11, 12), len(t28),
       sekil=tablo(['Süre (dk)', '0', '1', '2', 't'], ['Su (L)', '35', '50', '65', '35 + 15t']),
       sor='Depodaki su en az 125 litre olup depo taşmayacak şekilde, t kaç farklı tam sayı değeri alabilir?',
       cozum='125 ≤ 35 + 15t ≤ 200 → 6 ≤ t ≤ 11 → 6 değer.')

# 29
alan = max(x * (x + 4) for x in range(1, 100) if 2 * (x + x + 4) <= 40)
T.soru('Kenar uzunlukları metre cinsinden tam sayı olan dikdörtgen biçiminde bir bahçe yapılacaktır. '
       'Uzun kenar kısa kenardan 4 m fazladır ve çevreye en fazla 40 m çit çekilecektir.<br>'
       'Buna göre bahçenin alanı en fazla kaç m² olabilir?',
       S(60, 77, 96, 117, 140), alan,
       cozum='2(2x + 4) ≤ 40 → x ≤ 8 → en büyük alan 8 · 12 = 96.')

# 30
K, L = (lambda n: 400 + 30 * n), (lambda n: 50 * n)
n30 = [n for n in range(1, 500) if K(n) < L(n) and K(n) <= 1600]
T.soru('Bir okul, gezi için K ve L firmalarından fiyat almıştır.', S(20, 21, 39, 40, 41), len(n30),
       sekil=tablo(['Firma', 'Sabit ücret', 'Kişi başı'], ['K', '400 TL', '30 TL'], ['L', 'yok', '50 TL']),
       sor='K firmasının L’den daha ucuz olduğu ve K’ye ödenecek tutarın 1600 TL’yi aşmadığı kaç farklı kişi sayısı vardır?',
       cozum='400 + 30n &lt; 50n → n &gt; 20; 400 + 30n ≤ 1600 → n ≤ 40 → 21, …, 40: 20 değer.')

print(T.anahtar())
T.yaz(D)
