"""8. Sınıf (LGS) Cebirsel İfadeler ve Özdeşlikler konu özeti (8 kutu, 8 sayfa). Kullanım: python3 uret.py  ->  konu-ozeti.html"""
import os, sys
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.dont_write_bytecode = True
from ayt_ozet import *

PID = 'lgs-cebirsel-ifadeler-ve-ozdeslikler-konu-ozeti'
k = kesir
# tema renkleri: ana = turkuaz, ikinci vurgu = amber
K, KK, KA, A, AA, KOYU, SOLUK = '#007A91', '#00525F', '#c9ecf1', '#a86400', '#ffe6a8', '#222', '#5f7378'


def bk(a, b):
    return bk_(kesir(a, b))


def bk_(x):
    return f'<span class="bk">{x}</span>'


def s(x):
    return f'<span>{x}</span>'


def p(a, b):
    return f'{a}<sup>{b}</sup>'


def ff(*x):
    return formul(*[s(i) for i in x])


def kosul(m):
    return f'<div class="kural" style="font-size:13px">{m}</div>'


def ffk(kos, *f):
    """formüller ve koşul tek satırda (dikey yer az olan kutular)."""
    return ff(*f)[:-6] + f'<div class="kural" style="font-size:12.5px;align-self:center">{kos}</div></div>'


SAYAC = [0]


def hata(durum, yanlis, dogru, neden):
    """'Sık hata' şeridi + tek cümlelik neden."""
    SAYAC[0] = 0
    return (f'<div class="hata"><b class="et">Sık hata</b><div class="d">{durum}<br><span style="font-size:12px;color:#6b4a00">{neden}</span></div>'
            f'<div class="s">{YOK} {yanlis}</div><div class="s">{VAR} {dogru}</div>'
            '</div>')


def dene(soru, cevap):
    """Öğrencinin çözeceği soru; cevap ters yazılır."""
    SAYAC[0] += 1
    return (f'<div style="display:flex;align-items:center;gap:10px;padding:3px 12px;border-top:1px solid var(--kenar);font-size:13.5px">'
            f'<b style="color:{K}">Sen dene {SAYAC[0]}</b><span style="flex:1">{soru}</span>'
            f'<span style="display:inline-block;transform:rotate(180deg);font-size:11px;color:{SOLUK}">Cevap: {cevap}</span></div>'
            + f'<div style="flex:1;min-height:56px;display:flex;flex-direction:column;margin:0 12px 10px;border:1px dashed #9fc9d1;border-radius:10px;'
              f'background:#fff radial-gradient(#b4d3d9 1px,transparent 1.2px) 0 0/18px 18px"><span style="align-self:flex-start;background:#fff;padding:2px 8px;border-radius:10px;font-size:12px;color:{SOLUK}">İşlem alanın</span></div>')


def acilim(m):
    return f'<div class="kural" style="font-size:13px">{m}</div>'


# ---------- SVG ----------
def svg(w, h, *g):
    return f'<svg class="graf" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{"".join(g)}</svg>'


def yazi(x, y, m, renk=KK, boy=15, hiza='middle'):
    return (f'<text x="{x:g}" y="{y:g}" text-anchor="{hiza}" font-family="DejaVu Sans" font-size="{boy}" '
            f'font-weight="700" fill="{renk}">{m}</text>')


def us(a, n, boy):
    """taban + üs (SVG tspan; unicode üst simgeden daha okunaklı)."""
    n = str(n).replace('-', '−')
    return f'{a}<tspan dy="{-boy*.42:g}" font-size="{boy*.68:g}">{n}</tspan><tspan dy="{boy*.42:g}">&#8203;</tspan>'


def cz(a, b, c, d, renk=KOYU, kal=1.4, kesik=False):
    ek = ' stroke-dasharray="5 4"' if kesik else ''
    return f'<line x1="{a:g}" y1="{b:g}" x2="{c:g}" y2="{d:g}" stroke="{renk}" stroke-width="{kal}"{ek}/>'


def dik(x, y, w, h, dolgu='#fff', renk=KK, kal=1.4, rx=0):
    return (f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{rx}" fill="{dolgu}" '
            f'stroke="{renk}" stroke-width="{kal}"/>')


def daire(x, y, r, dolgu, renk=KK, kal=1.6):
    return f'<circle cx="{x:g}" cy="{y:g}" r="{r}" fill="{dolgu}" stroke="{renk}" stroke-width="{kal}"/>'


def ayrac(x1, x2, y, renk, boy=8):
    return f'<path d="M{x1:g} {y:g}v{boy}H{x2:g}v{-boy}" fill="none" stroke="{renk}" stroke-width="1.6"/>'


def uc(x, y, yon, renk):
    """ok ucu; yon: 'sag', 'sol', 'asagi'."""
    d = {'sag': 'l-9 -5v10z', 'sol': 'l9 -5v10z', 'asagi': 'l-5 -9h10z'}[yon]
    return f'<path d="M{x:g} {y:g}{d}" fill="{renk}"/>'


import re


def cb(m):
    """'x^2' -> x² (HTML üst simge)."""
    return re.sub(r'\^(\d)', r'<sup>\1</sup>', m)


def sm(x, y, m, renk=KK, boy=17, hiza='middle'):
    """SVG içinde cebirsel yazı; ^2 üst simgedir."""
    m = re.sub(r'\^(\d)', lambda g_: f'<tspan dy="{-boy * .42:g}" font-size="{boy * .7:g}">{g_[1]}</tspan>'
               f'<tspan dy="{boy * .42:g}">&#8203;</tspan>', m)
    return yazi(x, y, m, renk, boy, hiza)


def es(*f, n=40):
    """ifadelerin birbirine eşit olduğunu birçok değer çiftinde denetler."""
    for a in range(-4, 5):
        for b in range(-4, 5):
            assert len({g_(a, b) for g_ in f}) == 1, (a, b)
    return True


def kb(no, ad, kural, model, formuller, kos, o1, o2, denemeler, h):
    return kutu(no, ad, cb(kural), model + ffk(kos, *[cb(f) for f in formuller]), o1, o2, denemeler + h)


def orn(no, soru, cozum, cevap):
    return ornek(no, cb(soru), [cb(c) for c in cozum], cb(cevap))


def dn(*c):
    return ''.join(dene(cb(a), cb(b)) for a, b in c)


def ht(*a):
    return hata(*[cb(x) for x in a])


# ================= 1. Terim, katsayı, benzer terim: ifadenin parçaları =================
def hap(x, y, w, m, dolgu, renk, boy=22):
    return dik(x, y, w, 44, dolgu, renk, 1.8, 10) + sm(x + w / 2, y + 30, m, KK, boy)


g = [sm(10, 26, 'Terimler + ve − işaretleriyle ayrılır:', SOLUK, 13, 'start')]
for x, m, r, d, ad, ks in ((40, '5x^2', K, KA, 'katsayı: 5', ''), (190, '−3x', K, KA, 'katsayı: −3', ''), (340, '+7', A, AA, 'sabit terim: 7', ''), (490, '+2x', K, KA, 'katsayı: 2', '')):
    g.append(hap(x, 40, 112, m, d, r) + sm(x + 56, 103, ad, r, 14))
g.append(f'<path d="M246 114Q396 166 546 114" fill="none" stroke="{K}" stroke-width="2.4"/>' + uc(546, 114, 'sag', K).replace('l-9 -5v10z', 'l-11 -1l5 9z'))
g.append(sm(396, 160, 'benzer terimler: −3x + 2x = −x', K, 14))
g.append(sm(330, 196, '5x^2 − 3x + 7 + 2x  =  5x^2 − x + 7', KK, 20))
S1 = svg(650, 206, *g)
assert es(lambda x, b: 5 * x**2 - 3 * x + 7 + 2 * x, lambda x, b: 5 * x**2 - x + 7)
assert es(lambda a, b: 6 * a + 4 - 2 * a - 9, lambda a, b: 4 * a - 5)
assert es(lambda m, b: 5 * m + 3 + 2 * m - 8, lambda m, b: 7 * m - 5)
assert es(lambda a, b: 2 * a**2 + a - 5 * a**2 + 3 * a, lambda a, b: -3 * a**2 + 4 * a)
B1 = kb(1, 'Terim, Katsayı, Benzer Terim',
        'Benzer terimlerin değişkeni ve üssü aynıdır. Katsayıları toplanır, değişken kısmı aynı kalır.',
        S1, ['ax + bx = (a + b)x'], 'Bir ifade farklı<br>biçimlerde yazılabilir.',
        orn(1, '3x^2 − 5x + 8 ifadesinin terimleri ve katsayıları nelerdir?', ['Terimler: 3x^2, −5x, 8'], 'Katsayılar: 3 ve −5; sabit terim: 8'),
        orn(2, '6a + 4 − 2a − 9 ifadesini en sade biçimde yaz.', ['(6a − 2a) + (4 − 9)'], '4a − 5'),
        dn(('7y − y^2 + 2 ifadesinde y^2 teriminin katsayısı kaçtır?', '−1'), ('5m + 3 + 2m − 8 ifadesini sadeleştir.', '7m − 5'),
           ('2a^2 + a − 5a^2 + 3a ifadesini sadeleştir.', '−3a^2 + 4a')),
        ht('3x + 2x^2 işlemi', '5x^3', '3x + 2x^2', 'Üsler farklı: bunlar benzer terim değildir, toplanmaz.'))

# ================= 2. Tek terimli ile çarpma: iki parçalı dikdörtgen =================
g = [dik(90, 40, 250, 96, KA, KK, 2), dik(340, 40, 190, 96, AA, KK, 2)]
g += [sm(215, 28, 'x', KK, 19), sm(435, 28, '5', KK, 19), sm(70, 95, '2x', KK, 19, 'end'),
      sm(215, 82, '2x · x', KK, 16), sm(215, 114, '2x^2', K, 23), sm(435, 82, '2x · 5', KK, 16), sm(435, 114, '10x', A, 23),
      sm(310, 168, '2x · (x + 5) = 2x^2 + 10x', KK, 20)]
S2 = svg(620, 180, *g)
assert es(lambda x, b: 2 * x * (x + 5), lambda x, b: 2 * x**2 + 10 * x)
assert es(lambda a, b: -2 * a * (a - 6), lambda a, b: -2 * a**2 + 12 * a)
assert es(lambda x, b: x * (4 * x - 9) + 5 * x, lambda x, b: 4 * x**2 - 4 * x)
assert es(lambda x, b: -3 * (x - 4), lambda x, b: -3 * x + 12)
B2 = kb(2, 'Tek Terimli ile Çarpma', 'Parantezin dışındaki terim, içerideki her terimle ayrı ayrı çarpılır.',
        S2, ['a · (b + c) = ab + ac', 'a · (b − c) = ab − ac'], 'Önce işaret, sonra<br>sayı, sonra harf.',
        orn(1, '4x · 3x çarpımı nedir?', ['(4 · 3) · (x · x)'], '12x^2'),
        orn(2, '−2a(a − 6) çarpımı nedir?', ['(−2a) · a + (−2a) · (−6)'], '−2a^2 + 12a'),
        dn(('5x · (−2x) çarpımı nedir?', '−10x^2'), ('3(2y + 7) çarpımı nedir?', '6y + 21'), ('x(4x − 9) + 5x ifadesini sadeleştir.', '4x^2 − 4x')),
        ht('−3(x − 4) çarpımı', '−3x − 12', '−3x + 12', '−3, −4 ile de çarpılır: (−3) · (−4) = +12.'))

# ================= 3. İki iki terimli: cebir karoları =================
X0, Y0, B, b_ = 165, 36, 112, 30
g = [dik(X0, Y0, B, B, KA, KK, 1.8), sm(X0 + B / 2, Y0 + B / 2 + 7, 'x^2', KK, 22)]
for i in range(3):
    xx = X0 + B + i * b_
    g += [dik(xx, Y0, b_, B, '#ecf9fb', KK, 1.6), sm(xx + 15, Y0 + B / 2 + 5, 'x', K, 16), sm(xx + 15, Y0 - 9, '1', KK, 14)]
for j in range(2):
    yy = Y0 + B + j * b_
    g += [dik(X0, yy, B, b_, '#ecf9fb', KK, 1.6), sm(X0 + B / 2, yy + 21, 'x', K, 16), sm(X0 - 12, yy + 20, '1', KK, 14, 'end')]
    for i in range(3):
        g += [dik(X0 + B + i * b_, yy, b_, b_, AA, KK, 1.6), sm(X0 + B + i * b_ + 15, yy + 21, '1', A, 14)]
g += [sm(X0 + B / 2, Y0 - 9, 'x', KK, 18), sm(X0 - 12, Y0 + B / 2 + 6, 'x', KK, 18, 'end'),
      sm(420, 72, '1 tane x^2', KK, 16, 'start'), sm(420, 112, '3 + 2 = 5 tane x', K, 16, 'start'),
      sm(420, 152, '2 · 3 = 6 tane 1', A, 16, 'start'), sm(325, 238, '(x + 3)(x + 2) = x^2 + 5x + 6', KK, 20)]
S3 = svg(650, 248, *g)
assert es(lambda x, b: (x + 3) * (x + 2), lambda x, b: x * x + 5 * x + 6)
assert es(lambda x, b: (x + 4) * (x + 7), lambda x, b: x * x + 11 * x + 28)
assert es(lambda a, b: (2 * a - 1) * (a + 3), lambda a, b: 2 * a * a + 5 * a - 3)
assert es(lambda y, b: (y + 1) * (y + 9), lambda y, b: y * y + 10 * y + 9)
assert es(lambda x, b: (x - 2) * (x + 5), lambda x, b: x * x + 3 * x - 10)
assert es(lambda m, b: (3 * m - 2) * (m - 4), lambda m, b: 3 * m * m - 14 * m + 8)
B3 = kb(3, 'İki Terimlileri Çarpma', 'Birinci parantezdeki her terim, ikinci parantezdeki her terimle çarpılır.',
        S3, ['(a + b)(c + d) = ac + ad + bc + bd'], 'Sonra benzer<br>terimleri topla.',
        orn(1, '(x + 4)(x + 7) çarpımı nedir?', ['x^2 + 7x + 4x + 28'], 'x^2 + 11x + 28'),
        orn(2, '(2a − 1)(a + 3) çarpımı nedir?', ['2a^2 + 6a − a − 3'], '2a^2 + 5a − 3'),
        dn(('(y + 1)(y + 9) çarpımı nedir?', 'y^2 + 10y + 9'), ('(x − 2)(x + 5) çarpımı nedir?', 'x^2 + 3x − 10'),
           ('(3m − 2)(m − 4) çarpımı nedir?', '3m^2 − 14m + 8')),
        ht('(x + 2)(x + 3) çarpımı', 'x^2 + 6', 'x^2 + 5x + 6', 'Ortadaki 3x ve 2x çarpımları unutulmaz.'))

# ================= 4. (a + b)^2: dört parçalı kare =================
a_, b_ = 140, 68
X0, Y0 = 130, 34
g = [dik(X0, Y0, a_, a_, KA, KK, 2), dik(X0 + a_, Y0, b_, a_, '#ecf9fb', KK, 2), dik(X0, Y0 + a_, a_, b_, '#ecf9fb', KK, 2),
     dik(X0 + a_, Y0 + a_, b_, b_, AA, KK, 2),
     sm(X0 + a_ / 2, Y0 - 10, 'a', KK, 19), sm(X0 + a_ + b_ / 2, Y0 - 10, 'b', A, 19),
     sm(X0 - 14, Y0 + a_ / 2 + 6, 'a', KK, 19), sm(X0 - 14, Y0 + a_ + b_ / 2 + 6, 'b', A, 19),
     sm(X0 + a_ / 2, Y0 + a_ / 2 + 8, 'a^2', KK, 26), sm(X0 + a_ + b_ / 2, Y0 + a_ / 2 + 7, 'ab', K, 20),
     sm(X0 + a_ / 2, Y0 + a_ + b_ / 2 + 7, 'ab', K, 20), sm(X0 + a_ + b_ / 2, Y0 + a_ + b_ / 2 + 8, 'b^2', A, 22),
     sm(385, 100, 'Büyük karenin kenarı a + b', KK, 15, 'start'), sm(385, 138, 'Alanı 4 parçanın toplamı:', KK, 15, 'start'),
     sm(385, 178, 'a^2 + ab + ab + b^2', K, 19, 'start')]
S4 = svg(650, 250, *g)
assert es(lambda a, b: (a + b) ** 2, lambda a, b: a * a + 2 * a * b + b * b)
assert es(lambda x, b: (x + 5) ** 2, lambda x, b: x * x + 10 * x + 25) and es(lambda x, b: (2 * x + 1) ** 2, lambda x, b: 4 * x * x + 4 * x + 1)
assert es(lambda y, b: (y + 4) ** 2, lambda y, b: y * y + 8 * y + 16) and es(lambda a, b: (3 * a + 2) ** 2, lambda a, b: 9 * a * a + 12 * a + 4)
assert 31 ** 2 == 961
B4 = kb(4, 'İki Terim Toplamının Karesi', 'Birincinin karesi, iki terimin çarpımının 2 katı ve ikincinin karesi toplanır.',
        S4, ['(a + b)^2 = a^2 + 2ab + b^2'], 'Özdeşlik: her a, b<br>değeri için doğrudur.',
        orn(1, '(x + 5)^2 ifadesini aç.', ['x^2 + 2 · x · 5 + 5^2'], 'x^2 + 10x + 25'),
        orn(2, '(2x + 1)^2 ifadesini aç.', ['(2x)^2 + 2 · 2x · 1 + 1^2'], '4x^2 + 4x + 1'),
        dn(('(y + 4)^2 ifadesini aç.', 'y^2 + 8y + 16'), ('(3a + 2)^2 ifadesini aç.', '9a^2 + 12a + 4'), ('31^2 = (30 + 1)^2 kaçtır?', '961')),
        ht('(x + 3)^2 ifadesi', 'x^2 + 9', 'x^2 + 6x + 9', 'Karede iki tane de 3x’lik dikdörtgen vardır.'))

# ================= 5. (a − b)^2: kareden iki şerit çıkarma =================
a_, b_, c_ = 176, 56, 120


def panel(x0, adim):
    y0 = 36
    g = [dik(x0, y0, a_, a_, '#fff', KK, 2)]
    if adim == 0:
        g += [dik(x0, y0, c_, c_, KA, K, 2), sm(x0 + c_ / 2, y0 + c_ / 2 + 7, '(a − b)^2', KK, 19),
              sm(x0 + c_ / 2, y0 - 10, 'a − b', K, 16), sm(x0 + c_ + b_ / 2, y0 - 10, 'b', A, 17),
              sm(x0 - 12, y0 + c_ / 2 + 6, 'a − b', K, 16, 'end'), sm(x0 - 12, y0 + c_ + b_ / 2 + 6, 'b', A, 17, 'end')]
    elif adim == 1:
        g += [dik(x0 + c_, y0, b_, a_, AA, A, 2), sm(x0 + c_ + b_ / 2, y0 + a_ / 2, 'ab', A, 19), sm(x0 + a_ / 2, y0 - 10, '1. şerit', A, 15)]
    else:
        g += [dik(x0, y0 + c_, a_, b_, AA, A, 2), sm(x0 + c_ / 2, y0 + c_ + b_ / 2 + 6, 'ab', A, 19),
              dik(x0 + c_, y0 + c_, b_, b_, '#f2c66d', A, 2), sm(x0 + c_ + b_ / 2, y0 + c_ + b_ / 2 + 7, 'b^2', KOYU, 18),
              sm(x0 + a_ / 2, y0 - 10, '2. şerit', A, 15)]
    return ''.join(g)


S5 = svg(650, 250, panel(62, 0), panel(264, 1), panel(462, 2),
         sm(352, 232, 'İki şerit de çıkarsa köşedeki b^2 iki kez çıkar: bir kez geri eklenir.', KK, 13))
assert es(lambda a, b: (a - b) ** 2, lambda a, b: a * a - 2 * a * b + b * b)
assert es(lambda x, b: (x - 6) ** 2, lambda x, b: x * x - 12 * x + 36) and es(lambda a, b: (4 * a - 3) ** 2, lambda a, b: 16 * a * a - 24 * a + 9)
assert es(lambda m, b: (m - 2) ** 2, lambda m, b: m * m - 4 * m + 4) and es(lambda x, b: (5 - x) ** 2, lambda x, b: 25 - 10 * x + x * x)
assert 29 ** 2 == 841 and es(lambda x, b: (x - 4) ** 2, lambda x, b: x * x - 8 * x + 16)
B5 = kb(5, 'İki Terim Farkının Karesi', 'Birincinin karesinden iki terimin çarpımının 2 katı çıkar, ikincinin karesi eklenir.',
        S5, ['(a − b)^2 = a^2 − 2ab + b^2'], 'Modelde<br>a &gt; b &gt; 0',
        orn(1, '(x − 6)^2 ifadesini aç.', ['x^2 − 2 · x · 6 + 6^2'], 'x^2 − 12x + 36'),
        orn(2, '(4a − 3)^2 ifadesini aç.', ['(4a)^2 − 2 · 4a · 3 + 3^2'], '16a^2 − 24a + 9'),
        dn(('(m − 2)^2 ifadesini aç.', 'm^2 − 4m + 4'), ('(5 − x)^2 ifadesini aç.', '25 − 10x + x^2'), ('29^2 = (30 − 1)^2 kaçtır?', '841')),
        ht('(x − 4)^2 ifadesi', 'x^2 − 8x − 16', 'x^2 − 8x + 16', '(−4) · (−4) = +16 olduğundan son terim pozitiftir.'))

# ================= 6. a^2 − b^2: köşeyi kes, parçayı taşı =================
a_, b_ = 150, 54
c_ = a_ - b_
x0, y0 = 60, 40
g = []
g.append(dik(x0, y0, a_, c_, KA, KK, 2) + dik(x0, y0 + c_, c_, b_, AA, KK, 2))
g.append(dik(x0 + c_, y0 + c_, b_, b_, 'none', SOLUK, 1.4).replace('/>', ' stroke-dasharray="5 4"/>'))
g += [sm(x0 + a_ / 2, y0 - 10, 'a', KK, 18), sm(x0 - 12, y0 + a_ / 2 + 6, 'a', KK, 18, 'end'),
      sm(x0 + c_ + b_ / 2, y0 + c_ + b_ / 2 + 6, 'b^2', SOLUK, 17), sm(x0 + c_ + b_ / 2, y0 + a_ + 18, 'b', SOLUK, 15),
      sm(x0 + a_ / 2, y0 + c_ / 2 + 7, '1', KK, 20), sm(x0 + c_ / 2, y0 + c_ + b_ / 2 + 7, '2', A, 20)]
g.append(f'<path d="M245 115H293" stroke="{K}" stroke-width="3"/>' + uc(304, 115, 'sag', K))
x1, y1 = 340, 64
g.append(dik(x1, y1, a_, c_, KA, KK, 2) + dik(x1 + a_, y1, b_, c_, AA, KK, 2))
g += [sm(x1 + a_ / 2, y1 + c_ / 2 + 7, '1', KK, 20), sm(x1 + a_ + b_ / 2, y1 + c_ / 2 + 7, '2', A, 20),
      sm(x1 + a_ / 2, y1 - 10, 'a', KK, 18), sm(x1 + a_ + b_ / 2, y1 - 10, 'b', A, 18),
      sm(x1 + a_ + b_ + 12, y1 + c_ / 2 + 6, 'a − b', K, 17, 'start'), sm(x1 + (a_ + b_) / 2, y1 + c_ + 28, 'a + b', K, 17),
      sm(x0 + a_ / 2, 238, 'Alan: a^2 − b^2', KK, 16), sm(x1 + (a_ + b_) / 2, 238, 'Alan: (a + b)(a − b)', KK, 16),
      sm(x1 + 100, 205, '2. parça döndürülüp yana eklendi.', SOLUK, 12)]
S6 = svg(650, 246, *g)
assert es(lambda a, b: a * a - b * b, lambda a, b: (a - b) * (a + b))
assert es(lambda x, b: (x + 3) * (x - 3), lambda x, b: x * x - 9) and es(lambda y, b: (2 * y + 5) * (2 * y - 5), lambda y, b: 4 * y * y - 25)
assert es(lambda a, b: (a - 7) * (a + 7), lambda a, b: a * a - 49) and es(lambda x, b: (4 * x + 1) * (4 * x - 1), lambda x, b: 16 * x * x - 1)
assert es(lambda y, b: (6 - y) * (6 + y), lambda y, b: 36 - y * y)
B6 = kb(6, 'İki Kare Farkı', 'İki terimin toplamı ile farkının çarpımı, karelerinin farkına eşittir.',
        S6, ['a^2 − b^2 = (a − b)(a + b)'], 'Modelde<br>a &gt; b &gt; 0',
        orn(1, '(x + 3)(x − 3) çarpımı nedir?', ['x^2 − 3x + 3x − 9'], 'x^2 − 9'),
        orn(2, '(2y + 5)(2y − 5) çarpımı nedir?', ['(2y)^2 − 5^2'], '4y^2 − 25'),
        dn(('(a − 7)(a + 7) çarpımı nedir?', 'a^2 − 49'), ('(4x + 1)(4x − 1) çarpımı nedir?', '16x^2 − 1'), ('(6 − y)(6 + y) çarpımı nedir?', '36 − y^2')),
        ht('(x − 5)(x + 5) çarpımı', 'x^2 + 25', 'x^2 − 25', '(−5) · (+5) = −25; ortadaki 5x’ler birbirini götürür.'))


# ================= 7. Ortak çarpan: çarpanları açıp işaretle =================
def cipler(x, y, liste):
    g = []
    for i, (m, ortak) in enumerate(liste):
        xx = x + i * 56
        g.append(daire(xx, y, 20, AA if ortak else '#fff', A if ortak else KK, 2.4 if ortak else 1.4) + sm(xx, y + 7, m, KK, 19))
        if i:
            g.append(sm(xx - 28, y + 6, '·', KK, 20))
    return ''.join(g)


g = [sm(60, 42, '6x^2', KK, 22, 'start'), sm(150, 42, '=', KK, 20), cipler(200, 35, [('2', 0), ('3', 1), ('x', 1), ('x', 0)]),
     sm(60, 102, '15x', KK, 22, 'start'), sm(150, 102, '=', KK, 20), cipler(200, 95, [('5', 0), ('3', 1), ('x', 1)]),
     sm(440, 62, 'Sarı olanlar ortak:', A, 15, 'start'), sm(440, 90, '3 · x = 3x', A, 20, 'start'),
     sm(325, 154, '6x^2 + 15x = 3x · 2x + 3x · 5 = 3x(2x + 5)', KK, 19)]
S7 = svg(650, 168, *g)
assert es(lambda x, b: 6 * x**2 + 15 * x, lambda x, b: 3 * x * (2 * x + 5))
assert es(lambda a, b: 8 * a + 12, lambda a, b: 4 * (2 * a + 3)) and es(lambda x, b: 10 * x**2 - 5 * x, lambda x, b: 5 * x * (2 * x - 1))
assert es(lambda y, b: 7 * y + 21, lambda y, b: 7 * (y + 3)) and es(lambda x, b: x**2 - 9 * x, lambda x, b: x * (x - 9))
assert es(lambda m, b: 12 * m**2 + 18 * m, lambda m, b: 6 * m * (2 * m + 3)) and es(lambda x, b: 6 * x + 3, lambda x, b: 3 * (2 * x + 1))
B7 = kb(7, 'Ortak Çarpan Parantezine Alma', 'Çarpanlara ayırmak, ifadeyi çarpım biçiminde yazmaktır. Her terimdeki ortak çarpanı dışarı al.',
        S7, ['ab + ac = a(b + c)'], 'Çarpıp kontrol et:<br>ilk ifade çıkmalı.',
        orn(1, '8a + 12 ifadesini çarpanlarına ayır.', ['4 · 2a + 4 · 3'], '4(2a + 3)'),
        orn(2, '10x^2 − 5x ifadesini çarpanlarına ayır.', ['5x · 2x − 5x · 1'], '5x(2x − 1)'),
        dn(('7y + 21 ifadesini çarpanlarına ayır.', '7(y + 3)'), ('x^2 − 9x ifadesini çarpanlarına ayır.', 'x(x − 9)'),
           ('12m^2 + 18m ifadesini çarpanlarına ayır.', '6m(2m + 3)')),
        ht('6x + 3 ifadesi', '3(2x)', '3(2x + 1)', '3’ü 3’e bölünce 1 kalır; parantezde yazılır.'))


# ================= 8. Özdeşlikle çarpanlara ayırma: kontrol şeması =================
def ok(x1, y1, x2, y2):
    return cz(x1, y1, x2, y2 - 7, K, 2) + uc(x2, y2, 'asagi', K)


def kut_(x, y, w, m, d='#fff', boy=18):
    return dik(x - w / 2, y, w, 36, d, KK, 1.6, 8) + sm(x, y + 25, m, KK, boy)


g = [sm(170, 20, 'Tam kare mi?', K, 16), kut_(170, 32, 190, 'x^2 + 10x + 25', KA),
     ok(100, 68, 70, 108), ok(240, 68, 270, 108), sm(70, 94, '√', SOLUK, 1),
     kut_(70, 110, 76, 'x'), kut_(270, 110, 76, '5'), sm(70, 166, 'karesi x^2', SOLUK, 12), sm(270, 166, 'karesi 25', SOLUK, 12),
     ok(170, 68, 170, 184), kut_(170, 186, 196, '2 · x · 5 = 10x ✓', AA, 16), ok(170, 222, 170, 250), kut_(170, 252, 130, '(x + 5)^2', KA, 20),
     cz(345, 12, 345, 292, '#a9d6de'),
     sm(500, 20, 'İki kare farkı mı?', K, 16), kut_(500, 32, 150, '4x^2 − 9', KA),
     ok(470, 68, 430, 108), ok(530, 68, 570, 108), kut_(430, 110, 76, '2x'), kut_(570, 110, 76, '3'),
     sm(430, 166, 'karesi 4x^2', SOLUK, 12), sm(570, 166, 'karesi 9', SOLUK, 12),
     ok(430, 174, 470, 250), ok(570, 174, 530, 250), sm(500, 196, 'arada − var', A, 14), kut_(500, 252, 200, '(2x − 3)(2x + 3)', KA, 18)]
S8 = svg(650, 294, *[t for t in g if '√' not in t])
assert es(lambda x, b: x * x + 10 * x + 25, lambda x, b: (x + 5) ** 2) and es(lambda x, b: 4 * x * x - 9, lambda x, b: (2 * x - 3) * (2 * x + 3))
assert es(lambda x, b: x * x - 8 * x + 16, lambda x, b: (x - 4) ** 2) and es(lambda x, b: x * x - 81, lambda x, b: (x - 9) * (x + 9))
assert es(lambda a, b: a * a + 14 * a + 49, lambda a, b: (a + 7) ** 2) and es(lambda y, b: 25 * y * y - 1, lambda y, b: (5 * y - 1) * (5 * y + 1))
assert es(lambda x, b: 9 * x * x - 12 * x + 4, lambda x, b: (3 * x - 2) ** 2) and es(lambda x, b: x * x - 16, lambda x, b: (x - 4) * (x + 4))
B8 = kb(8, 'Özdeşliklerle Çarpanlara Ayırma', 'Tam karede baştaki ve sondaki terim birer karedir; ortadaki terim köklerin çarpımının 2 katıdır.',
        S8, ['a^2 ± 2ab + b^2 = (a ± b)^2'], 'Orta terimin işareti<br>parantezin işaretidir.',
        orn(1, 'x^2 − 8x + 16 ifadesini çarpanlarına ayır.', ['2 · x · 4 = 8x; işaret −'], '(x − 4)^2'),
        orn(2, 'x^2 − 81 ifadesini çarpanlarına ayır.', ['x^2 − 9^2'], '(x − 9)(x + 9)'),
        dn(('a^2 + 14a + 49 ifadesini çarpanlarına ayır.', '(a + 7)^2'), ('25y^2 − 1 ifadesini çarpanlarına ayır.', '(5y − 1)(5y + 1)'),
           ('9x^2 − 12x + 4 ifadesini çarpanlarına ayır.', '(3x − 2)^2')),
        ht('x^2 − 16 ifadesi', '(x − 4)^2', '(x − 4)(x + 4)', '(x − 4)^2 açılınca x^2 − 8x + 16 olur.'))

yaz(D, PID, 'Cebirsel İfadeler ve Özdeşlikler', '<span style="font-size:17px;white-space:nowrap">Cebirsel İfadeler ve Özdeşlikler – Konu Özeti</span>',
    ['Terim ve katsayı', 'Çarpma', 'Özdeşlikler', 'Ortak çarpan', 'Çarpanlara ayırma'],
    '', 'CEBİRSEL İFADELER VE ÖZDEŞLİKLER', [[B1], [B2], [B3], [B4], [B5], [B6], [B7], [B8]], sinav='LGS', ders='8. Sınıf Matematik', tema='lgs')
