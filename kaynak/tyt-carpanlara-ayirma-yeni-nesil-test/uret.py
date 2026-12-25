"""TYT Çarpanlara Ayırma testi (30 soru). Kullanım: python3 uret.py  ->  test.html"""
import os, sys, math
from fractions import Fraction as Q
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.dont_write_bytecode = True
from ayt_test import *
import sympy as sp

x, y, a, b = sp.symbols('x y a b')
T = Test('tyt-carpanlara-ayirma-yeni-nesil-test', 'Çarpanlara Ayırma',
         ['Ortak çarpan', 'Gruplama', 'Özdeşlikler', 'Üç terimliler', 'Sadeleştirme', 'Alan modelleri'],
         sure=50, sinav='TYT')


def tr(n):
    return str(n).replace('-', '−')


def S(*v):
    """Sayısal şıklar: küçükten büyüğe."""
    out = []
    for i in sorted(v):
        i = Q(i)
        yazi = str(abs(i.numerator)) if i.denominator == 1 else kesir(abs(i.numerator), i.denominator)
        out.append((('−' if i < 0 else '') + yazi, float(i)))
    return out


def E(dogru_ifade, *sik):
    """Cebirsel şıklar: (yazı, ifade) -> (yazı, ifade doğru ifadeye eşit mi)."""
    return [(m, sp.cancel(i - dogru_ifade) == 0) for m, i in sik]


def carpan(P, c):
    """c, P polinomunun çarpanı mı?"""
    return sp.fraction(sp.cancel(P / c))[1].free_symbols == set()


def oncul_sik(kume, *secenek):
    ad = lambda s: 'Yalnız ' + s[0] if len(s) == 1 else ', '.join(s[:-1]) + ' ve ' + s[-1]
    return [(ad(s), set(s) == set(kume)) for s in secenek]


# ================= Ortak çarpan (1–5) =================
P = 12*a**2*b - 18*a*b**2
ic = sp.cancel(P / (6*a*b))
T.soru('12a²b − 18ab² ifadesi ortak çarpan parantezine alınarak<div class="mb">6ab · (&nbsp;▢&nbsp;)</div>'
       'biçiminde yazılıyor.<br>Buna göre ▢ yerine aşağıdakilerden hangisi gelmelidir?',
       E(ic, ('2a − 3b', 2*a - 3*b), ('3a − 2b', 3*a - 2*b), ('2a − 3', 2*a - 3), ('2a + 3b', 2*a + 3*b),
         ('2ab − 3b', 2*a*b - 3*b)), dogru=True,
       cozum='12a²b = 6ab · 2a ve 18ab² = 6ab · 3b olduğundan parantez içi 2a − 3b’dir.')

adim = [x*(x - 7) - 2*(7 - x) + (x - 7),
        x*(x - 7) + 2*(x - 7) + (x - 7),
        (x - 7)*(x + 2),
        x**2 + 2*x - 7*x - 14,
        x**2 - 5*x - 14]
ilk = next(i for i in range(1, 5) if sp.expand(adim[i] - adim[i - 1]) != 0)
ROMA = ['I', 'II', 'III', 'IV']
T.soru('Bir öğrenci x(x − 7) − 2(7 − x) + (x − 7) ifadesini aşağıdaki adımlarla düzenlemiştir.',
       [(f'{r}. adım', i + 1 == ilk) for i, r in enumerate(ROMA)] + [('Hata yok', False)], dogru=True,
       sekil=tablo(['I', 'x(x − 7) + 2(x − 7) + (x − 7)'], ['II', '(x − 7)(x + 2)'],
                   ['III', 'x² + 2x − 7x − 14'], ['IV', 'x² − 5x − 14']),
       sor='Buna göre öğrenci ilk hatayı hangi adımda yapmıştır?',
       cozum='Üçüncü terimden 1 kalır: (x − 7)(x + 2 + 1) = (x − 7)(x + 3). Hata II. adımdadır.')

carpim, fark = 8, 40
T.soru(f'a · b = {carpim} ve a²b − ab² = {fark} olduğuna göre a − b farkı kaçtır?',
       S(2, 3, 4, 5, 8), dogru=float(Q(fark, carpim)),
       cozum=f'ab(a − b) = {fark} → {carpim} · (a − b) = {fark} → a − b = 5.')

deger = 2**12 - 2**10
T.soru('2¹² − 2¹⁰ işleminin sonucu aşağıdakilerden hangisine eşittir?',
       [(m, v == deger) for m, v in (('2²', 4), ('2¹¹', 2**11), ('3 · 2¹⁰', 3*2**10), ('5 · 2¹⁰', 5*2**10),
                                     ('3 · 2¹²', 3*2**12))], dogru=True,
       cozum='2¹⁰ ortak çarpandır: 2¹⁰(2² − 1) = 3 · 2¹⁰.')

P = x*(x - 3) + 2*(3 - x)
dk = {r for r, c in zip(ROMA, (x - 3, x - 2, x + 2)) if carpan(P, c)}
T.soru('x(x − 3) + 2(3 − x) ifadesi için' + onculler('x − 3', 'x − 2', 'x + 2')
       + 'ifadelerinden hangileri bu ifadenin bir çarpanıdır?',
       oncul_sik(dk, ['I'], ['I', 'II'], ['II'], ['I', 'III'], ['I', 'II', 'III']), dogru=True,
       cozum='x(x − 3) − 2(x − 3) = (x − 3)(x − 2). Çarpanlar I ve II’dir.')

# ================= Gruplama (6–10) =================
TOPLAM, EN, BOY = 35, 3, 2
coz = {p + q for p in range(1, 40) for q in range(1, 40) if p*q + EN*q + BOY*p + EN*BOY == TOPLAM}
assert len(coz) == 1
T.soru('Aşağıdaki çarpım tablosunda her kutuya, bulunduğu satır ve sütunun başındaki ifadelerin çarpımı yazılmıştır.',
       S(2, 5, 6, 7, 12), dogru=float(coz.pop()),
       sekil=tablo(['×', '<b>a</b>', f'<b>{EN}</b>'], ['b', 'ab', f'{EN}b'], [str(BOY), f'{BOY}a', str(EN*BOY)]),
       sor=f'a ve b pozitif tam sayılar ve dört kutudaki ifadelerin toplamı {TOPLAM} olduğuna göre a + b kaçtır?',
       cozum='ab + 3b + 2a + 6 = (a + 3)(b + 2) = 35 = 7 · 5 → a + b + 5 = 12 → a + b = 7.')

P = x**3 + 3*x**2 - 4*x - 12
T.soru('Aşağıdakilerden hangisi x³ + 3x² − 4x − 12 ifadesinin bir çarpanı <b>değildir</b>?',
       [(m, not carpan(P, c)) for m, c in (('x − 2', x - 2), ('x + 2', x + 2), ('x + 3', x + 3),
                                          ('x² − 4', x**2 - 4), ('x − 3', x - 3))], dogru=True,
       cozum='x²(x + 3) − 4(x + 3) = (x + 3)(x − 2)(x + 2). x − 3 çarpan değildir.')

tab, deg = 8, 48
T.soru(f'a + b = {tab} ve ax − ay + bx − by = {deg} olduğuna göre x − y farkı kaçtır?',
       S(6, 8, 40, 48, 56), dogru=float(Q(deg, tab)),
       cozum='a(x − y) + b(x − y) = (a + b)(x − y) → 8(x − y) = 48 → x − y = 6.')

sec = [('x² + xy + 3x − 3y', x**2 + x*y + 3*x - 3*y), ('x² − xy + 3x + 3y', x**2 - x*y + 3*x + 3*y),
       ('x² − xy − 3x − 3y', x**2 - x*y - 3*x - 3*y), ('x² − xy + 3x − 3y', x**2 - x*y + 3*x - 3*y),
       ('x² + xy − 3x − 3y', x**2 + x*y - 3*x - 3*y)]
T.soru('Aşağıdaki ifadelerden hangisinin çarpanlarından biri x − y’dir?',
       [(m, carpan(p, x - y)) for m, p in sec], dogru=True,
       cozum='x² − xy + 3x − 3y = x(x − y) + 3(x − y) = (x − y)(x + 3).')

P = a**2 - 6*a + 9 - b**2
T.soru('Aşağıdakilerden hangisi a² − 6a + 9 − b² ifadesinin bir çarpanıdır?',
       [(m, carpan(P, c)) for m, c in (('a − b + 3', a - b + 3), ('a + b + 3', a + b + 3), ('a + b − 3', a + b - 3),
                                       ('a − b − 9', a - b - 9), ('a + b − 9', a + b - 9))], dogru=True,
       cozum='İlk üç terim (a − 3)² olur: (a − 3)² − b² = (a − 3 − b)(a − 3 + b).')

# ================= Özdeşlikler (11–16) =================
n = 2023*2025 + 1
assert math.isqrt(n)**2 == n
T.soru(f'{kok("2023 · 2025 + 1")} işleminin sonucu kaçtır?', S(2023, 2024, 2025, 4048, 4049),
       dogru=float(math.isqrt(n)), cozum='(2024 − 1)(2024 + 1) + 1 = 2024² → sonuç 2024.')

T.soru('2⁸ − 1 sayısının en büyük asal böleni kaçtır?', S(3, 5, 7, 15, 17),
       dogru=float(max(sp.primefactors(2**8 - 1))),
       cozum='2⁸ − 1 = (2⁴ − 1)(2⁴ + 1) = 15 · 17 = 3 · 5 · 17.')

A1, A2 = 64, 16
s1, s2 = math.isqrt(A1), math.isqrt(A2)
k = 17
g = Cizim(260, s1*k + 34)
g.dik(10, 6, s1*k, s1*k); g.yazi(10 + s1*k/2, 6 + s1*k/2 + 5, str(A1), 15)
g.yazi(10 + s1*k/2, s1*k + 25, 'x + y')
X2 = 10 + s1*k + 30
g.dik(X2, 6 + (s1 - s2)*k, s2*k, s2*k, '#fde6cc'); g.yazi(X2 + s2*k/2, 6 + (s1 - s2/2)*k + 5, str(A2), 15)
g.yazi(X2 + s2*k/2, s1*k + 25, 'x − y')
T.soru(f'Kenar uzunlukları x + y ve x − y birim olan iki karenin alanları sırasıyla {A1} ve {A2} birimkaredir.',
       S(12, 20, 24, 40, 48), dogru=float(Q(s1 + s2, 2)*Q(s1 - s2, 2)), sekil=g.svg(),
       sor='Buna göre x · y çarpımı kaçtır?',
       cozum='(x + y)² − (x − y)² = 4xy → 64 − 16 = 48 = 4xy → xy = 12.')

top = 5
kokx = (top + sp.sqrt(top**2 - 4)) / 2
T.soru(f'x + {kesir(1, "x")} = {top} olduğuna göre x² + {kesir(1, "x²")} ifadesinin değeri kaçtır?',
       S(3, 5, 10, 21, 23), dogru=float(sp.radsimp(kokx**2 + 1/kokx**2).evalf(30)),
       cozum=f'(x + {kesir(1, "x")})² = x² + 2 + {kesir(1, "x²")} → 25 − 2 = 23.')

oz = [sp.expand((a - b)**2 - (b - a)**2) == 0, sp.expand((a + b)**2 - a**2 - b**2) == 0,
      sp.expand(a**2 - b**2 - (b - a)*(-a - b)) == 0]
dk = {r for r, v in zip(ROMA, oz) if v}
T.soru('a ve b gerçek sayıları için' + onculler('(a − b)² = (b − a)²', '(a + b)² = a² + b²',
                                              'a² − b² = (b − a)(−a − b)')
       + 'eşitliklerinden hangileri <b>her zaman</b> doğrudur?',
       oncul_sik(dk, ['I'], ['III'], ['I', 'II'], ['I', 'III'], ['I', 'II', 'III']), dogru=True,
       cozum='I ve III açılınca özdeş olur. II’de 2ab terimi eksiktir.')

na, nb = 5, 9
orta, uz = (na + nb)//2, nb - na
k, X = 30, lambda v: 20 + (v - 3)*30
g = Cizim(300, 92)
g.cizgi(8, 50, 286, 50, '#222', 1.4)
g.yol('M292 50l-9-4v8z', '#222', '#222', 1)
for v, m in ((na, 'a'), (orta, str(orta)), (nb, 'b')):
    g.daire(X(v), 50, 4.5, TURUNCU if m in 'ab' else LACIVERT, TURUNCU if m in 'ab' else LACIVERT)
    g.yazi(X(v), 76, m, 14)
g.cizgi(X(na), 28, X(nb), 28, TURUNCU, 1.6)
g.cizgi(X(na), 22, X(na), 34, TURUNCU, 1.6); g.cizgi(X(nb), 22, X(nb), 34, TURUNCU, 1.6)
g.yazi(X(orta), 18, f'{uz} birim', 12, TURUNCU)
T.soru(f'Sayı doğrusunda a ve b sayıları arasındaki uzaklık {uz} birimdir. Bu iki sayının tam ortasındaki sayı '
       f'{orta}’dir.', S(14, 16, 28, 32, 56), dogru=float(nb**2 - na**2), sekil=g.svg(),
       sor='Buna göre b² − a² farkı kaçtır?',
       cozum='b − a = 4 ve a + b = 2 · 7 = 14 → b² − a² = (b − a)(b + a) = 56.')

# ================= Üç terimliler (17–21) =================
carp = 24
bler = {m + carp//m for m in range(1, carp + 1) if carp % m == 0}
T.soru(f'm ve n pozitif tam sayılar olmak üzere<div class="mb">x² + bx + {carp} = (x + m)(x + n)</div>'
       'eşitliği veriliyor.<br>Buna göre b kaç farklı değer alabilir?', S(4, 6, 8, 12, 16), dogru=float(len(bler)),
       cozum='m · n = 24: (1, 24), (2, 12), (3, 8), (4, 6) → b = 25, 14, 11, 10; 4 değer.')

P1, P2 = x**2 + x - 20, x**2 - 7*x + 12
T.soru('x² + x − 20 ve x² − 7x + 12 ifadelerinin ortak çarpanı aşağıdakilerden hangisidir?',
       [(m, carpan(P1, c) and carpan(P2, c)) for m, c in (('x − 3', x - 3), ('x + 4', x + 4), ('x − 4', x - 4),
                                                          ('x − 5', x - 5), ('x + 5', x + 5))], dogru=True,
       cozum='(x + 5)(x − 4) ve (x − 3)(x − 4) → ortak çarpan x − 4.')

cz = [(p, q) for p in range(-20, 21) for q in range(-20, 21)
      if sp.expand((2*x + p)*(3*x + q) - (6*x**2 - x - 2)) == 0]
assert len(cz) == 1
T.soru('a ve b tam sayılar olmak üzere<div class="mb">6x² − x − 2 = (2x + a)(3x + b)</div>'
       'olduğuna göre a + b toplamı kaçtır?', S(-5, -4, -3, -1, 1), dogru=float(sum(cz[0])),
       cozum='6x² − x − 2 = (2x + 1)(3x − 2) → a + b = 1 + (−2) = −1.')

ks = [kk for kk in range(1, 200) if sp.factor_list(9*x**2 + kk*x + 16)[1][0][1] == 2]
assert len(ks) == 1
T.soru('k pozitif bir sayı olmak üzere 9x² + kx + 16 ifadesi bir tam kare olduğuna göre k kaçtır?',
       S(5, 7, 12, 14, 24), dogru=float(ks[0]), cozum='(3x + 4)² = 9x² + 24x + 16 → k = 24.')

sm = [(p, q) for p in range(1, 30) for q in range(1, 30)
      if sp.expand((3*x + p)*(x + q) - (3*x**2 + 11*x + 10)) == 0]
assert len(sm) == 1
g = Cizim(270, 128)
for (xx, yy, m, r) in ((30, 14, '3x', DOLGU), (170, 14, '▲', '#fde6cc'), (30, 80, 'x', DOLGU), (170, 80, '■', '#fde6cc')):
    g.dik(xx, yy, 70, 34, r, rx=6); g.yazi(xx + 35, yy + 23, m, 16)
g.cizgi(108, 31, 162, 97, TURUNCU, 2); g.cizgi(108, 97, 162, 31, TURUNCU, 2)
T.soru('3x² + 11x + 10 ifadesi aşağıdaki çapraz çarpım şemasıyla (3x + ▲)(x + ■) biçiminde çarpanlarına '
       'ayrılmıştır.', S(3, 6, 7, 10, 11), dogru=float(sum(sm[0])), sekil=g.svg(),
       sor='▲ ve ■ pozitif tam sayılar olduğuna göre ▲ + ■ kaçtır?',
       cozum='▲ · ■ = 10 ve 3■ + ▲ = 11 → ▲ = 5, ■ = 2 → toplam 7.')

# ================= Sadeleştirme (22–25) =================
F = sp.cancel((x**2 - 9) / (x**2 + 6*x + 9))
T.soru(f'x ≠ −3 olmak üzere<div class="mb">{kesir("x² − 9", "x² + 6x + 9")}</div>'
       'ifadesinin en sade biçimi aşağıdakilerden hangisidir?',
       E(F, ('−1', sp.Integer(-1)), (kesir('x − 3', 'x + 3'), (x - 3)/(x + 3)),
         (kesir('x + 3', 'x − 3'), (x + 3)/(x - 3)), ('1', sp.Integer(1)), ('x − 3', x - 3)),
       dogru=True, cozum=f'{kesir("(x − 3)(x + 3)", "(x + 3)²")} = {kesir("x − 3", "x + 3")}.')

sec = [(kesir('x² + 4', 'x + 2') + ' = x + 2', (x**2 + 4)/(x + 2), x + 2),
       (kesir('2x + 6', '2') + ' = x + 6', (2*x + 6)/2, x + 6),
       (kesir('x + 5', 'x + 3') + ' = ' + kesir(5, 3), (x + 5)/(x + 3), sp.Rational(5, 3)),
       (kesir('x² − 4', 'x − 2') + ' = x + 2', (x**2 - 4)/(x - 2), x + 2),
       (kesir('x² + x', 'x') + ' = x²', (x**2 + x)/x, x**2)]
T.soru('Paydaları sıfırdan farklı olmak üzere, aşağıdaki sadeleştirmelerden hangisi doğrudur?',
       [(m, sp.cancel(sol - sag) == 0) for m, sol, sag in (sec[3], sec[0], sec[1], sec[2], sec[4])], dogru=True,
       cozum='x² − 4 = (x − 2)(x + 2) olduğundan x − 2 sadeleşir. Diğerlerinde terim sadeleştirilmiştir.')

As = [k_ for k_ in range(-30, 31) if carpan(x**2 + k_*x - 12, x - 4)]
assert len(As) == 1
T.soru(f'x ≠ 4 olmak üzere, n bir tam sayı ve<div class="mb">{kesir("x² + ax − 12", "x − 4")} = x + n</div>'
       'eşitliği her x için sağlanmaktadır.<br>Buna göre a kaçtır?', S(-7, -4, -3, -1, 1), dogru=float(As[0]),
       cozum='Pay (x − 4)(x + 3) olmalıdır: x² − x − 12 → a = −1.')

val = Q(75**2 - 25**2, 75**2 - 2*75*25 + 25**2)
T.soru(f'Aşağıdaki işlemin sonucu kaçtır?<div class="mb">{kesir("75² − 25²", "75² − 2 · 75 · 25 + 25²")}</div>',
       S(Q(1, 2), 1, 2, 50, 100), dogru=float(val),
       cozum=f'{kesir("(75 − 25)(75 + 25)", "(75 − 25)²")} = {kesir(100, 50)} = 2.')

# ================= Alan modelleri (26–30) =================
# 26: karolar  (x = 3 birim ölçeğinde)
sayi_x, sayi_1 = 7, 12
olc = [(p, q) for p in range(1, 13) for q in range(p, 13) if p*q == sayi_1 and p + q == sayi_x]
assert len(olc) == 1
u, L = 17, 58
g = Cizim(270, 108)
g.dik(12, 10, L, L); g.yazi(12 + L/2, 10 + L/2 + 5, 'x²')
g.dik(112, 10, u, L, ACIK); g.yazi(112 + u + 9, 10 + L/2 + 5, 'x'); g.yazi(112 + u/2, L + 26, '1')
g.dik(204, 10 + L - u, u, u, '#fde6cc'); g.yazi(204 + u + 10, 10 + L - 4, '1'); g.yazi(204 + u/2, L + 26, '1')
for xx, m in ((12 + L/2, '1 tane'), (112 + u/2, f'{sayi_x} tane'), (204 + u/2, f'{sayi_1} tane')):
    g.yazi(xx, 104, m, 12, TURUNCU)
p_, q_ = olc[0]
cevre = sp.expand(2*((x + p_) + (x + q_)))
T.soru('Aşağıda üç çeşit karo ve her birinin sayısı verilmiştir. Bu karoların tamamı, aralarında boşluk kalmadan '
       've üst üste gelmeden birleştirilerek bir dikdörtgen oluşturuluyor.', E(cevre,
       ('2x + 7', 2*x + 7), ('4x + 14', 4*x + 14), ('4x + 7', 4*x + 7), ('4x + 12', 4*x + 12), ('4x + 26', 4*x + 26)),
       dogru=True, sekil=g.svg(), sor='Buna göre oluşan dikdörtgenin çevresi kaç birimdir?',
       cozum='x² + 7x + 12 = (x + 3)(x + 4) → çevre = 2(2x + 7) = 4x + 14.')

# 27: L bölge
B_, K_ = 64, 36
k = 3
s, t_ = B_*k, K_*k
g = Cizim(270, s + 34)
X0 = 26
g.cokgen([(X0, 8), (X0 + s - t_, 8), (X0 + s - t_, 8 + t_), (X0 + s, 8 + t_), (X0 + s, 8 + s), (X0, 8 + s)])
g.dik(X0 + s - t_, 8, t_, t_, '#fff', TURUNCU)
g.yazi(X0 + s - t_/2, 8 + t_/2 + 5, f'{K_} m', 13, TURUNCU)
g.yazi(X0 + s/2, s + 27, f'{B_} m')
g.yazi(X0 + s + 6, 8 + t_ + (s - t_)/2 + 5, f'{B_ - K_} m', 13, LACIVERT, 'start')
T.soru(f'Kenar uzunluğu {B_} m olan kare biçimindeki bir arsanın bir köşesinden, kenar uzunluğu {K_} m olan kare '
       'biçimindeki bir bölüm ayrılmıştır.', S(784, 1296, 2800, 4096, 5392), dogru=float(B_**2 - K_**2),
       sekil=g.svg(), sor='Buna göre arsanın kalan (boyalı) bölümünün alanı kaç m²’dir?',
       cozum='64² − 36² = (64 − 36)(64 + 36) = 28 · 100 = 2800.')

# 28: kes ve birleştir (a : b = 5 : 2)
s, t_ = 105, 42
g = Cizim(260, s + 34)
X0 = 40
g.cokgen([(X0, 8), (X0 + s - t_, 8), (X0 + s - t_, 8 + t_), (X0 + s, 8 + t_), (X0 + s, 8 + s), (X0, 8 + s)])
g.dik(X0 + s - t_, 8, t_, t_, '#fff', GRI)
g.cizgi(X0, 8 + t_, X0 + s - t_, 8 + t_, TURUNCU, 1.8, True)
g.yazi(X0 + (s - t_)/2, 8 + t_/2 + 5, 'I'); g.yazi(X0 + s/2, 8 + t_ + (s - t_)/2 + 5, 'II')
g.yazi(X0 - 14, 8 + s/2 + 5, 'a'); g.yazi(X0 + s/2, s + 27, 'a')
g.yazi(X0 + s - t_/2, 8 + t_/2 + 5, 'b', 13)
# I parçası (a−b) × b, II parçası a × (a−b): uzun kenarlar (a−b) ortak olacak şekilde uç uca eklenir
cev = sp.expand(2*((a + b) + (a - b)))
T.soru('Kenarı a olan kare kâğıttan kenarı b olan bir kare kesiliyor. Kalan parça kesik çizgiden I ve II '
       'dikdörtgenlerine ayrılıyor.', E(cev,
       ('2a', 2*a), ('4a', 4*a), ('4b', 4*b), ('4a − 4b', 4*a - 4*b), ('4a + 2b', 4*a + 2*b)), dogru=True,
       sekil=g.svg(), sor='I ve II, (a − b) uzunluğundaki kenarlarından birleştirilip bir dikdörtgen yapılırsa çevresi kaç olur?',
       cozum='Oluşan dikdörtgenin kenarları a − b ve a + b’dir: çevre 2(2a) = 4a.')

# 29: yol
w = 2
ic_, k = 10, 9          # ic_ yalnız çizim ölçeği
s = (ic_ + 2*w)*k
g = Cizim(270, s + 16)
X0 = 66
g.dik(X0, 8, s, s, '#fde6cc')
g.dik(X0 + w*k, 8 + w*k, ic_*k, ic_*k, DOLGU)
g.yazi(X0 + s/2, 8 + s/2, 'bahçe', 14)
g.yazi(X0 + s/2, 8 + w*k/2 + 5, 'yol', 12)
g.yazi(X0 - 8, 8 + w*k/2 + 5, f'{w} m', 12, LACIVERT, 'end')
g.yazi(X0 + s/2, 8 + w*k + ic_*k - 16, 'x m', 13)
T.soru(f'Kenar uzunluğu x metre olan kare biçimindeki bir bahçenin çevresine {w} m genişliğinde bir yol yapılmıştır.',
       E(sp.expand((x + 2*w)**2 - x**2), ('16', sp.Integer(16)), ('8x', 8*x), ('4x + 16', 4*x + 16), ('8x + 8', 8*x + 8),
         ('8x + 16', 8*x + 16)), dogru=True, sekil=g.svg(),
       sor='Buna göre yolun alanını metrekare cinsinden veren ifade aşağıdakilerden hangisidir?',
       cozum='Dış karenin kenarı x + 4’tür: (x + 4)² − x² = 8x + 16.')

# 30: kenarı bulunan dikdörtgen (çizim x = 3: 7 × 6 birim)
alan_i = 2*x**2 + 7*x + 3
diger = sp.cancel(alan_i / (x + 3))
cev = sp.expand(2*(diger + x + 3))
xc, k = 3, 15
en, boy = int(diger.subs(x, xc))*k, (xc + 3)*k
g = Cizim(270, boy + 34)
X0 = 66
g.dik(X0, 8, en, boy)
g.yazi(X0 + en/2, 8 + boy/2 + 5, '2x² + 7x + 3', 13)
g.yazi(X0 - 8, 8 + boy/2 + 5, 'x + 3', 13, LACIVERT, 'end')
g.yazi(X0 + en/2, boy + 27, '?', 14, TURUNCU)
T.soru('Alanı ve bir kenarı verilen dikdörtgen aşağıdadır.', E(cev,
       ('6x + 8', 6*x + 8), ('3x + 4', 3*x + 4), ('4x + 8', 4*x + 8), ('6x + 14', 6*x + 14), ('8x + 6', 8*x + 6)),
       dogru=True, sekil=g.svg(), sor='Buna göre dikdörtgenin çevresi kaç birimdir?',
       cozum='2x² + 7x + 3 = (x + 3)(2x + 1) → çevre = 2(3x + 4) = 6x + 8.')

T.yaz(D)
