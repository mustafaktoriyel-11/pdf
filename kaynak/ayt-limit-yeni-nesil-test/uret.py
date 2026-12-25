"""AYT Limit testi (30 soru). Kullanım: python3 uret.py -> test.html"""
import os, sys
from fractions import Fraction as F
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak')); sys.dont_write_bytecode = True
from ayt_test import *

T = Test('ayt-limit-yeni-nesil-test', 'Limit',
         ['Limit kavramı', 'Soldan ve sağdan limit', 'Limit özellikleri', 'Parçalı fonksiyon',
          '0/0 belirsizliği', 'Eşlenik', 'Bileşkede limit'], sure=50)

E = 1e-7


def sol(f, a):
    return F(f(a - E)).limit_denominator(500)


def sag(f, a):
    return F(f(a + E)).limit_denominator(500)


def L(f, a):
    """iki yanlı limit; yoksa None."""
    s, g = sol(f, a), sag(f, a)
    return s if s == g else None


def say(*d):
    """sayısal şıklar."""
    def yaz(x):
        x = F(x)
        s = str(abs(x.numerator))
        if x.denominator != 1:
            s = kesir(s, x.denominator)
        return ('−' if x < 0 else '') + s
    return [(yaz(x), F(x)) for x in d]


def lm(a):
    return lim(f'x→{a}')


# ---------- grafik ----------
class Par:
    """Doğru parçalarından fonksiyon: parcalar = [(p, q, p_acik, q_acik)], noktalar = ayrık dolu noktalar."""

    def __init__(self, parcalar, noktalar=()):
        self.P, self.N = parcalar, list(noktalar)

    def __call__(self, x):
        for a, b in self.N:
            if x == a:
                return b
        for (a, b), (c, d), pa, qa in self.P:
            if a < x < c or (x == a and not pa) or (x == c and not qa):
                return b + (d - b) * (x - a) / (c - a)
        raise ValueError(x)


def graf(f, x0, x1, y0, y1, bx, by, xt, yt, renk=MAVI, ad=None, kx='x', izgara=True):
    """xt / yt: etiketlenecek değerler; (değer, dx, dy) ile etiket kaydırılır."""
    g = Graf(x0, x1, y0, y1, bx, by)
    izg = []
    if izgara:
        for x in range(x0, x1 + 1):
            izg.append(f'<line x1="{g.X(x)}" y1="{g.Y(y0)}" x2="{g.X(x)}" y2="{g.Y(y1)}" stroke="#dde2f3" stroke-width="1"/>')
        for y in range(y0, y1 + 1):
            izg.append(f'<line x1="{g.X(x0)}" y1="{g.Y(y)}" x2="{g.X(x1)}" y2="{g.Y(y)}" stroke="#dde2f3" stroke-width="1"/>')
    g.g[:0] = izg

    def etiket(px, py, m, hiza):
        g.g.append(f'<text x="{px}" y="{py}" text-anchor="{hiza}" font-family="DejaVu Sans" font-size="11.5" '
                   f'font-weight="700" fill="#222" stroke="#fff" stroke-width="3" paint-order="stroke">'
                   f'{str(m).replace("-", "−")}</text>')

    for t in xt:
        v, dx, dy = t if isinstance(t, tuple) else (t, 0, 16)
        g.cizgi_px(g.X(v), g.Y(0) - 3, g.X(v), g.Y(0) + 3, '#222', 1.2)
        etiket(g.X(v) + dx, g.Y(0) + dy, v, 'middle')
    for t in yt:
        v, dx, dy = t if isinstance(t, tuple) else (t, -7, 4)
        g.cizgi_px(g.X(0) - 3, g.Y(v), g.X(0) + 3, g.Y(v), '#222', 1.2)
        etiket(g.X(0) + dx, g.Y(v) + dy, v, 'end' if dx < 0 else 'start')
    for p, q, pa, qa in f.P:
        g.parca(p, q, renk)
    for p, q, pa, qa in f.P:
        for n, acik in ((p, pa), (q, qa)):
            if acik:
                g.nokta(*n, renk, bos=True)
    for p, q, pa, qa in f.P:
        for n, acik in ((p, pa), (q, qa)):
            if not acik:
                g.nokta(*n, renk)
    for n in f.N:
        g.nokta(*n, renk)
    if ad:
        g.yazi(*ad[:2], ad[2], renk, 14, egik=True)
    return g.svg()


# 1 — tablo
s1 = tablo(['x', '0,9', '0,99', '0,999', '1,001', '1,01', '1,1'],
           ['f(x)', '3,2', '3,02', '3,002', '−1,998', '−1,98', '−1,8'])
f1 = lambda x: 3 - 2 * (x - 1) if x < 1 else -2 + 2 * (x - 1)
assert all(yakin(f1(x), y) for x, y in zip((.9, .99, .999, 1.001, 1.01, 1.1), (3.2, 3.02, 3.002, -1.998, -1.98, -1.8)))
T.soru('Aşağıdaki tabloda f fonksiyonunun x = 1 yakınındaki bazı değerleri verilmiştir.',
       say(-5, -1, 1, 5, 6), dogru=sol(f1, 1) - sag(f1, 1),
       sekil=s1.replace('class="vt"', 'class="vt" style="font-size:11px"').replace('<td>', '<td style="padding:3px 4px">'),
       sor=f"Tablodaki eğilim sürdüğüne göre {lm('1⁻')} f(x) − {lm('1⁺')} f(x) farkı kaçtır?",
       cozum='Soldan değerler 3’e, sağdan değerler −2’ye yaklaşır: 3 − (−2) = 5.')

# 2
f2 = Par([((-3, 1), (2, 4), False, True), ((2, 1), (5, 3), False, False)])
T.soru('Aşağıda f fonksiyonunun grafiği verilmiştir.', say(2, 3, 5, 6, 8),
       dogru=sol(f2, 2) + sag(f2, 2),
       sekil=graf(f2, -4, 6, 0, 5, 24, 27, [-3, 2, 5], [1, 3, 4]),
       sor=f"Buna göre {lm('2⁻')} f(x) + {lm('2⁺')} f(x) toplamı kaçtır?",
       cozum='Soldan limit 4, sağdan limit 1; toplam 5.')

# 3
f3 = Par([((-1, 0), (1, 3), False, True), ((1, 3), (4, 2), True, False)], [(1, 5)])
T.soru('Aşağıda f fonksiyonunun grafiği verilmiştir.', say(3, 5, 6, 8, 10),
       dogru=L(f3, 1) + f3(1),
       sekil=graf(f3, -2, 5, 0, 6, 30, 24, [-1, 1, 4], [2, 3, 5]),
       sor=f"Buna göre {lm(1)} f(x) + f(1) toplamı kaçtır?",
       cozum='Limit 3 (boş nokta), f(1) = 5 (dolu nokta); toplam 8.')

# 4
T.soru(f"{lm('a')} f(x) = 3 ve {lm('a')} g(x) = −2 olduğuna göre<div class='mb'>{lm('a')} "
       f"{kesir('2f(x) − g(x)', 'f(x) · g(x) + 7')}</div>limitinin değeri kaçtır?",
       say(-8, 2, 4, 6, 8), dogru=F(2 * 3 - (-2), 3 * (-2) + 7),
       cozum='(6 + 2) / (−6 + 7) = 8.')

# 5
f5 = lambda x: (x * x - 5 * x + 6) / (x * x - 4)
T.soru(f"<p><span>{lm(2)} {kesir('x² − 5x + 6', 'x² − 4')}</span></p><p>limitinin değeri kaçtır?</p>",
       say(F(-1, 2), F(-1, 4), 0, F(1, 4), F(1, 2)), dogru=L(f5, 2),
       cozum='(x − 2)(x − 3) / [(x − 2)(x + 2)] → −1/4.')

# 6
f6 = Par([((-4, 2), (-1, 0), False, True), ((-1, 3), (1, 1), False, True), ((1, 1), (3, 2), True, False),
          ((3, -1), (5, 1), True, False)], [(1, 4)])
yok6 = [a for a in range(-3, 5) if L(f6, a) is None]
assert yok6 == [-1, 3]
T.soru('Grafiği verilen f fonksiyonunda (−4, 5) aralığındaki hangi a tam sayıları için '
       f"{lm('a')} f(x) limiti <b>yoktur</b>?",
       say(-1, 2, 3, 4, 6), dogru=F(sum(yok6)),
       sekil=graf(f6, -5, 6, -2, 5, 23, 22, [-4, (-1, -11, 16), 1, (3, 0, -7), 5], [1, -1]),
       sor='Bu a değerlerinin toplamı kaçtır?',
       cozum='x = −1’de (0 ve 3), x = 3’te (2 ve −1) tek yönlü limitler farklı: −1 + 3 = 2.')

# 7
a7 = [a for a in range(-20, 21) if sol(lambda x: 2 * x + a if x < 1 else x * x + 3, 1)
      == sag(lambda x: 2 * x + a if x < 1 else x * x + 3, 1)]
assert len(a7) == 1
T.soru(f"<p>f(x) = {parcali(('2x + a', 'x &lt; 1'), ('x² + 3', 'x ≥ 1'))}</p>"
       f"<p>fonksiyonunun x = 1 noktasında limiti olduğuna göre a kaçtır?</p>",
       say(-2, -1, 0, 1, 2), dogru=F(a7[0]),
       cozum='Sol limit 2 + a, sağ limit 4; a = 2.')

# 8
f8 = lambda x: (x ** .5 - 2) / (x - 4)
T.soru(f"<p><span>{lm(4)} {kesir(kok('x') + ' − 2', 'x − 4')}</span></p><p>limitinin değeri kaçtır?</p>",
       say(F(1, 4), F(1, 2), 1, 2, 4), dogru=L(f8, 4),
       cozum='x − 4 = (√x − 2)(√x + 2) → 1/(√x + 2) → 1/4.')

# 9
f9 = Par([((0, 20), (1, 20), True, False), ((1, 35), (3, 35), True, False), ((3, 50), (6, 50), True, False),
          ((6, 65), (8, 65), True, False)])
g = Graf(0, 9, 0, 80, 26, 1.8, pay=26)
g.g = [s.replace('>x</text>', '>t</text>').replace('>y</text>', '>TL</text>') for s in g.g]
for t in (1, 3, 6, 8):
    g.isaret_x(t); g.cizgi_px(g.X(t), g.Y(0) - 4, g.X(t), g.Y(f9(t)), '#c3c9e4', 1, True)
for p, q, *_ in f9.P:
    g.cizgi_px(g.X(0), g.Y(p[1]), g.X(p[0]), g.Y(p[1]), '#c3c9e4', 1, True)
    g.isaret_y(p[1]); g.parca(p, q)
    g.nokta(*p, bos=True); g.nokta(*q)
T.soru('Bir otoparkta t saatlik park için ödenecek ücretin (TL) grafiği aşağıda verilmiştir.',
       say(35, 50, 70, 85, 100), dogru=sol(f9, 3) + sag(f9, 3), sekil=g.svg(),
       sor=f"Ücret f(t) olduğuna göre {lim('t→3⁻')} f(t) + {lim('t→3⁺')} f(t) toplamı kaçtır?",
       cozum='Soldan 35, sağdan 50; toplam 85.')

# 10
f10 = lambda x: (x ** 3 - 8) / (x * x - 4)
T.soru(f"<p><span>{lm(2)} {kesir('x³ − 8', 'x² − 4')}</span></p><p>limitinin değeri kaçtır?</p>",
       say(F(3, 2), 2, 3, 4, 12), dogru=L(f10, 2),
       cozum='(x − 2)(x² + 2x + 4) / [(x − 2)(x + 2)] → 12/4 = 3.')

# 11
f11 = lambda x: (x * x - 9) / abs(x - 3)
T.soru(f"<p><span>{lm('3⁻')} {kesir('x² − 9', '|x − 3|')}</span></p><p>limitinin değeri kaçtır?</p>",
       say(-6, -3, 0, 3, 6), dogru=sol(f11, 3),
       cozum='x &lt; 3 iken |x − 3| = 3 − x; ifade −(x + 3) → −6.')

# 12
f12 = Par([((-2, 0), (1, 2), False, True), ((1, 4), (3, 3), False, False)])
h12 = Par([((-2, 2), (1, 3), False, True), ((1, 1), (3, 0), False, False)])
s12 = yanyana((graf(f12, -3, 4, 0, 5, 18, 22, [-2, 1, 3], [2, 4], ad=(2.6, 4.2, 'f')), ''),
              (graf(h12, -3, 4, 0, 5, 18, 22, [-2, 1, 3], [1, 3], renk=TURUNCU, ad=(2.6, 1.6, 'g')), ''))
T.soru('Aşağıda f ve g fonksiyonlarının grafikleri verilmiştir.', say(1, 2, 3, 4, 5),
       dogru=L(lambda x: f12(x) + h12(x), 1),
       sekil=s12.replace('class="yan"', 'style="display:flex;justify-content:center;gap:2px"').replace('<span></span>', ''),
       sor=f"Buna göre {lm(1)} (f + g)(x) kaçtır?",
       cozum='Soldan 2 + 3 = 5, sağdan 4 + 1 = 5; limit 5.')

# 13
f13 = Par([((-3, 0), (-1, 2), False, True), ((-1, 2), (2, 3), True, False), ((2, 1), (4, 1), True, False)], [(-1, -1)])
onc = (L(f13, -1) == 2, L(f13, 2) is not None, L(f13, 3) == f13(3))
dogru13 = {i + 1 for i, v in enumerate(onc) if v}
T.soru('Aşağıda f fonksiyonunun grafiği verilmiştir.',
       [(y, set(s) == dogru13) for y, s in (('Yalnız I', {1}), ('Yalnız II', {2}), ('I ve II', {1, 2}),
                                            ('I ve III', {1, 3}), ('II ve III', {2, 3}))], dogru=True,
       sekil=graf(f13, -4, 5, -2, 4, 24, 19, [(-1, -11, -7), 2, 4], [1, (2, 8, 6)]),
       sor='Buna göre' + onculler(f"{lm('−1')} f(x) = 2", f"{lm(2)} f(x) limiti vardır.", f"{lm(3)} f(x) = f(3)")
           + 'ifadelerinden hangileri doğrudur?',
       cozum='I doğru (boş nokta 2). II yanlış (soldan 3, sağdan 1). III doğru (1 = 1).')

# 14
f14 = Par([((-4, 1), (-2, 3), False, True), ((-2, 3), (0, 1), True, True), ((0, 1), (2, -1), True, False),
           ((2, -1), (4, 1), False, False)], [(-2, 0), (0, -1)])
A14 = [a for a in range(-3, 4) if L(f14, a) is not None and L(f14, a) != f14(a)]
assert A14 == [-2, 0]
T.soru(f"Grafiği verilen f fonksiyonunda, (−4, 4) aralığındaki bazı a sayıları için {lm('a')} f(x) limiti vardır "
       'fakat bu limit f(a) değerine eşit değildir.', say(-4, -2, 0, 2, 4), dogru=F(sum(A14)),
       sekil=graf(f14, -5, 5, -2, 4, 24, 20, [-4, (-2, 0, 17), (2, 0, -7), 4], [(3, 8, 4), (-1, -8, 4)]),
       sor='Bu a sayılarının toplamı kaçtır?',
       cozum='x = −2 (limit 3, f = 0) ve x = 0 (limit 1, f = −1); toplam −2.')

# 15
f15 = Par([((-2, 1), (2, 3), False, True), ((2, -1), (5, 2), False, False)])
T.soru('Aşağıda f fonksiyonunun grafiği verilmiştir.', say(-1, 0, 1, 2, 3),
       dogru=sag(lambda x: f15(3 - x), 1),
       sekil=graf(f15, -3, 6, -2, 4, 26, 22, [-2, (2, -9, 16), 5], [1, 3, -1]),
       sor=f"Buna göre {lm('1⁺')} f(3 − x) kaçtır?",
       cozum='x → 1⁺ iken 3 − x → 2⁻; f’nin 2’deki soldan limiti 3.')

# 16
C16 = [a for a in range(-20, 21) if abs(4 + 2 * a - 10) == 0]
assert len(C16) == 1
b16 = L(lambda x: (x * x + C16[0] * x - 10) / (x - 2), 2)
T.soru(f"<p>a ve b gerçel sayılar olmak üzere,</p><div class='mb'>{lm(2)} {kesir('x² + ax − 10', 'x − 2')} = b</div>"
       '<p>olduğuna göre a + b toplamı kaçtır?</p>', say(3, 5, 7, 10, 12), dogru=C16[0] + b16,
       cozum='Pay x = 2’de 0 olmalı: a = 3. İfade x + 5 → b = 7; a + b = 10.')

# 17 — eşlenik + parametre
C17 = [(a, b) for a in range(-2, 30) for b in range(1, 10)
       if b * b == 3 + a and yakin(float(sol(lambda x: ((x + a) ** .5 - b) / (x - 3), 3)), .25)]
assert C17 == [(1, 2)]
T.soru(f"<p>a ve b gerçel sayılar olmak üzere,</p><div class='mb'>{lm(3)} {kesir(kok('x + a') + ' − b', 'x − 3')} = "
       f"{kesir('1', 4)}</div><p>olduğuna göre a + b toplamı kaçtır?</p>", say(1, 2, 3, 4, 5), dogru=F(sum(C17[0])),
       cozum='Pay 0’a gitmeli: b = √(3 + a). Eşlenikle limit 1/(2b) = 1/4 → b = 2, a = 1.')

# 18
secenek = [(f"{lm(2)} {kesir('|x − 2|', 'x − 2')}", lambda x: abs(x - 2) / (x - 2)),
           (f"{lm(2)} |x − 2|", lambda x: abs(x - 2)),
           (f"{lm(2)} {kesir('(x − 2)²', 'x − 2')}", lambda x: (x - 2) ** 2 / (x - 2)),
           (f"{lm(2)} {kesir('x² − 4', 'x − 2')}", lambda x: (x * x - 4) / (x - 2)),
           (f"{lm(2)} {kesir('x − 2', 'x² − 4')}", lambda x: (x - 2) / (x * x - 4))]
T.soru('Aşağıdaki limitlerden hangisi <b>yoktur</b>?', [(y, L(f, 2) is None) for y, f in secenek], dogru=True,
       cozum='|x − 2| / (x − 2) soldan −1, sağdan 1’dir; diğerlerinin limiti vardır.')

# 19
f19 = lambda x: x * x if x < 1 else (3 if x == 1 else 2 * x - 1)
T.soru(f"<p>f(x) = {parcali(('x²', 'x &lt; 1'), ('3', 'x = 1'), ('2x − 1', 'x &gt; 1'))}</p>"
       f"<p>olduğuna göre {lm(1)} f(x) + f(1) toplamı kaçtır?</p>", say(2, 4, 5, 6, 7), dogru=L(f19, 1) + f19(1),
       cozum='İki yandan limit 1, f(1) = 3; toplam 4.')

# 20
v20 = {L(lambda x: x * f(x) / (x * x - 9), 3) for f in (lambda x: 4 * (x - 3), lambda x: (x - 3) * (x + 1))}
assert v20 == {F(2)}
T.soru(f"<p>f fonksiyonu için {lm(3)} {kesir('f(x)', 'x − 3')} = 4’tür.</p><p>Buna göre "
       f"{lm(3)} {kesir('x · f(x)', 'x² − 9')} limitinin değeri kaçtır?</p>",
       say(F(2, 3), 1, 2, 4, 12), dogru=v20.pop(),
       cozum='[f(x)/(x − 3)] · [x/(x + 3)] → 4 · 3/6 = 2.')

# 21
f21 = Par([((-1, 0), (1, 3), False, False), ((1, -1), (3, 2), True, False)])
T.soru('Aşağıda f fonksiyonunun grafiği verilmiştir.', say(-1, 0, 1, 2, 3),
       dogru=L(lambda x: f21(x * x + 1), 0),
       sekil=graf(f21, -2, 4, -2, 4, 32, 24, [-1, (1, -8, 16), 3], [2, 3, -1]),
       sor=f"Buna göre {lm(0)} f(x² + 1) kaçtır?",
       cozum='x → 0 iken x² + 1 → 1⁺ (iki yandan da); f’nin sağdan limiti −1.')

# 22
f22 = Par([((-1, 0), (1, 2), False, True), ((1, 5), (3, 4), False, False)])
T.soru('Aşağıda f fonksiyonunun grafiği verilmiştir.', say(0, 2, 3, 5, 7),
       dogru=L(lambda x: (x * x - 1) * f22(x), 1),
       sekil=graf(f22, -2, 4, 0, 6, 32, 23, [-1, 1, 3], [2, 4, 5]),
       sor=f"Buna göre {lm(1)} [(x² − 1) · f(x)] kaçtır?",
       cozum='x² − 1 → 0 ve f sınırlı: çarpım iki yandan da 0’a gider.')

# 23
f23 = Par([((-0.25, -4.5), (3.25, 2.5), False, False)])
assert f23(2) == 0 and f23(0) == -4
s23 = graf(f23, -1, 4, -5, 3, 38, 20, [2], [-4], izgara=False)
s23 = s23.replace('r="3.8"', 'r="0"')
T.soru('Aşağıda, grafiği bir doğru olan f fonksiyonu verilmiştir.', say(0, 2, 4, 6, 8),
       dogru=L(lambda x: (x * x - 4) / f23(x), 2), sekil=s23,
       sor=f"Buna göre {lm(2)} {kesir('x² − 4', 'f(x)')} kaçtır?",
       cozum='f(x) = 2x − 4; (x − 2)(x + 2) / [2(x − 2)] → 2.')

# 24
f24 = lambda x: -1 if x < 0 else 1
var = (L(f24, 0) is not None, L(lambda x: f24(x) ** 2, 0) is not None, L(lambda x: x * f24(x), 0) is not None)
dogru24 = {i + 1 for i, v in enumerate(var) if v}
T.soru(f"<p>f(x) = {parcali(('−1', 'x &lt; 0'), ('1', 'x ≥ 0'))}</p><p>olduğuna göre</p>"
       + onculler(f"{lm(0)} f(x)", f"{lm(0)} [f(x)]²", f"{lm(0)} [x · f(x)]")
       + '<p>limitlerinden hangileri vardır?</p>',
       [(y, set(s) == dogru24) for y, s in (('Yalnız I', {1}), ('Yalnız II', {2}), ('Yalnız III', {3}),
                                            ('I ve II', {1, 2}), ('II ve III', {2, 3}))], dogru=True,
       cozum='f: soldan −1, sağdan 1 (yok). [f(x)]² = 1 ve x · f(x) → 0 (var).')

# 25
f25 = lambda x: (x - 3) / ((x + 1) ** .5 - 2)
T.soru(f"<p><span>{lm(3)} {kesir('x − 3', kok('x + 1') + ' − 2')}</span></p><p>limitinin değeri kaçtır?</p>",
       say(F(1, 4), 1, 2, 4, 6), dogru=L(f25, 3),
       cozum='Eşlenik: (x − 3)(√(x + 1) + 2) / (x − 3) → 4.')

# 26
a26 = [a for a in range(1, 30) if L(lambda x: (x ** 3 - a ** 3) / (x - a), a) == 12]
assert len(a26) == 1
T.soru(f"<p>a pozitif bir gerçel sayı olmak üzere,</p><div class='mb'>{lm('a')} {kesir('x³ − a³', 'x − a')} = 12</div>"
       '<p>olduğuna göre a kaçtır?</p>', say(1, 2, 3, 4, 6), dogru=F(a26[0]),
       cozum='x² + ax + a² → 3a² = 12 → a = 2.')

# 27 — kesen doğru
g = Graf(-1, 3, -1, 7, 55, 23)
g.egri(lambda x: x * x, -.9, 2.6)
g.cizgi_px(g.X(.4), g.Y(3 * .4 - 2), g.X(2.7), g.Y(3 * 2.7 - 2), TURUNCU, 1.8)
for x, ad_x, ad_y in ((1, 't', 't²'), (2, '2', '4')):
    g.kilavuz(x, x * x); g.cizgi_px(g.X(0), g.Y(x * x), g.X(x), g.Y(x * x), GRI, 1, True)
    g.isaret_x(x, ad_x); g.isaret_y(x * x, ad_y)
    g.nokta(x, x * x)
g.yazi(1, 1, 'P', LACIVERT, 13, dx=10, dy=13)
g.yazi(2, 4, 'A', LACIVERT, 13, dx=14, dy=8)
g.yazi(2.6, 6.76, 'y = x²', MAVI, 12, 'end', dx=-20, dy=4)
T.soru('Şekilde y = x² parabolü üzerindeki A(2, 4) noktası ile apsisi t (t ≠ 2) olan değişken P noktasından geçen '
       'doğru çizilmiştir.', say(0, 1, 2, 3, 4), dogru=L(lambda t: (t * t - 4) / (t - 2), 2), sekil=g.svg(),
       sor=f"m(t), AP doğrusunun eğimi olduğuna göre {lim('t→2')} m(t) kaçtır?",
       cozum='m(t) = (t² − 4)/(t − 2) = t + 2 → 4.')

# 28
def f28(a):
    return lambda x: (x * x + x - 6) / (x - 2) if x < 2 else a * x + 1


a28 = [a for a in range(-20, 21) if L(f28(a), 2) is not None]
assert len(a28) == 1
T.soru(f"<p>f(x) = {parcali((kesir('x² + x − 6', 'x − 2'), 'x &lt; 2'), ('ax + 1', 'x ≥ 2'))}</p>"
       f"<p>fonksiyonunun x = 2 noktasında limiti olduğuna göre a kaçtır?</p>",
       say(-1, 1, 2, 3, 4), dogru=F(a28[0]),
       cozum='Sol limit x + 3 → 5, sağ limit 2a + 1; a = 2.')

# 29
f29 = Par([((-4, 0), (-2, 4), False, False), ((-2, 4), (0, 0), False, False), ((0, 0), (2, 2), False, True),
           ((2, 2), (4, 0), True, False), ((4, 2), (5, 3), True, False)], [(2, 4)])
kok29 = [F(k, 4) for k in range(-15, 20) if L(f29, k / 4) == 2]
assert kok29 == [-3, -1, 2]          # parçalar doğrusal; tüm çözümler çeyrek adımlarda
T.soru('Aşağıda f fonksiyonunun grafiği verilmiştir.', say(1, 2, 3, 4, 5), dogru=F(len(kok29)),
       sekil=graf(f29, -5, 6, 0, 5, 23, 24, [-4, -2, 2, 4], [2, 4]),
       sor=f"Buna göre (−4, 5) aralığında {lm('a')} f(x) = 2 eşitliğini sağlayan kaç farklı a gerçel sayısı vardır?",
       cozum='a = −3, −1 ve 2 (f(2) = 4 olsa da limit 2). x = 4’te limit yok: 3 tane.')

# 30
f30 = lambda x: ((x + 3) ** .5 - 2) / (x * x - 1)
T.soru(f"<p><span>{lm(1)} {kesir(kok('x + 3') + ' − 2', 'x² − 1')}</span></p><p>limitinin değeri kaçtır?</p>",
       say(F(1, 8), F(1, 4), F(1, 2), 1, 2), dogru=L(f30, 1),
       cozum='Eşlenikle 1/[(x + 1)(√(x + 3) + 2)] → 1/8.')

T.yaz(D)
