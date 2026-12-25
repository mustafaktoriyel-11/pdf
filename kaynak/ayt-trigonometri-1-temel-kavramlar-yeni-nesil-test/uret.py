"""AYT Trigonometri 1: Temel Kavramlar testi. Kullanım: python3 uret.py && python3 ../bas.py test.html cikti.pdf"""
import os, sys
from math import sin, cos, tan, atan, pi, sqrt, isclose, radians as R, degrees, hypot
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak')); sys.dont_write_bytecode = True
from ayt_test import *

T = Test('ayt-trigonometri-1-temel-kavramlar-yeni-nesil-test', 'Trigonometri 1: Temel Kavramlar',
         ['Açı ve yay ölçüsü', 'Esas ölçü', 'Dik üçgen', 'Birim çember', 'İşaretler', 'İndirgeme',
          'Özdeşlikler', 'Eğim açısı'], sure=50)

cot = lambda t: cos(t) / sin(t)
k2, k3 = kok('2'), kok('3')


def P(x, y, r, a):
    """(x, y) merkezli, r yarıçaplı çemberde a derecelik nokta."""
    return x + r * cos(R(a)), y - r * sin(R(a))


def yay(c, x, y, r, a, b, renk=TURUNCU, k=1.8):
    """a'dan b'ye saat yönünün tersine yay (Cizim veya Graf)."""
    p, q = P(x, y, r, a), P(x, y, r, b)
    c.g.append(f'<path d="M{p[0]:.2f} {p[1]:.2f}A{r} {r} 0 {int(b - a > 180)} 0 {q[0]:.2f} {q[1]:.2f}" '
               f'fill="none" stroke="{renk}" stroke-width="{k}"/>')


def nokta(c, p, renk=LACIVERT):
    c.daire(p[0], p[1], 3, renk, renk, 1)


def birim(rr=78):
    """Ölçekli birim çember."""
    g = Graf(-1.4, 1.4, -1.2, 1.2, rr)
    g.g.append(f'<circle cx="{g.X(0)}" cy="{g.Y(0)}" r="{rr}" fill="none" stroke="{MAVI}" stroke-width="2"/>')
    return g


# ---------- 1: saat ----------
def saat():
    c = Cizim(160, 160)
    o = 80
    c.daire(o, o, 74, 'none', LACIVERT, 2.2)
    for i in range(12):
        c.cizgi(*P(o, o, 74, i * 30), *P(o, o, 69, i * 30), LACIVERT, 1.6)
        x, y = P(o, o, 59, 90 - i * 30)
        c.yazi(x, y + 4, str(i or 12), 11)
    c.cizgi(o, o, *P(o, o, 30, 90 - 4 * 30), MAVI, 4.5)   # akrep
    c.cizgi(o, o, *P(o, o, 45, 90), TURUNCU, 2.6)         # yelkovan
    nokta(c, (o, o))
    return c.svg()


aci = min((4 * 30 - 0) % 360, 360 - 4 * 30)
T.soru('Bir duvar saati 04.00’ı göstermektedir.',
       [('π/2', pi / 2), ('2π/3', 2 * pi / 3), ('5π/6', 5 * pi / 6), ('π', pi), ('4π/3', 4 * pi / 3)],
       dogru=R(aci), sekil=saat(), sor='Buna göre akrep ile yelkovan arasındaki küçük açı kaç radyandır?',
       cozum='Ardışık iki sayı arası 30° → 4 · 30° = 120° = 2π/3.')

# ---------- 2: tablo ----------
acilar = {'K': 5 * 180 / 9, 'L': 105, 'M': 3 * 180 / 5, 'N': 95}
sira = ''.join(sorted(acilar, key=acilar.get, reverse=True))
yazim = lambda s: ' &gt; '.join(s)
T.soru('Tabloda dört açının ölçüsü verilmiştir.',
       [(yazim(s), s) for s in ('MLKN', 'LNMK', 'MKLN', 'LMNK', 'NKLM')],
       dogru=sira, sekil=tablo(['Açı', 'K', 'L', 'M', 'N'], ['Ölçü', '5π/9', '105°', '3π/5', '95°']),
       sor='Buna göre açıların büyükten küçüğe sıralanışı hangisidir?',
       cozum='K = 100°, M = 108° → M &gt; L &gt; K &gt; N.')

# ---------- 3: esas ölçü ----------
es = (-17 * pi / 3) % (2 * pi)
T.soru('Bir çark, saat yönünde (negatif yönde) 17π/3 radyan dönmüştür.<br>Buna göre bu dönme açısının esas ölçüsü kaç radyandır?',
       [('π/3', pi / 3), ('2π/3', 2 * pi / 3), ('π', pi), ('4π/3', 4 * pi / 3), ('5π/3', 5 * pi / 3)],
       dogru=es, cozum='−17π/3 + 3 · 2π = π/3.')


# ---------- 4: bitim kenarı ----------
def bitim():
    g = birim()
    o = (g.X(0), g.Y(0))
    p = (cos(R(240)), sin(R(240)))
    g.parca((0, 0), p, TURUNCU)
    yay(g, *o, 24, 180, 240)
    x, y = P(*o, 45, 207)
    g.yazi_px(x, y + 5, '60°', TURUNCU, 12)
    g.nokta(*p, TURUNCU)
    g.yazi(*p, 'P', LACIVERT, 13, dx=-10, dy=14)
    g.yazi(0, 0, 'O', LACIVERT, 12, dx=10, dy=-6)
    return g.svg()


s4 = [-240, -60, 480, 510, 960]
es4 = [a for a in s4 if a % 360 == 180 + 60]
assert len(es4) == 1
T.soru('Şekildeki birim çemberde [OP, x ekseninin negatif yönüyle 60°’lik açı yapmaktadır.',
       [(f'{a}°'.replace('-', '−'), a) for a in s4], dogru=es4[0], sekil=bitim(),
       sor='Buna göre bitim kenarı [OP olan açılardan biri aşağıdakilerden hangisidir?',
       cozum='P’nin esas ölçüsü 180° + 60° = 240°; 960° − 2 · 360° = 240°.')

# ---------- 5: yay uzunluğu ----------
yol = 12 * R(25 * 6)
T.soru('Bir duvar saatinin yelkovanı 12 cm uzunluğundadır.<br>Buna göre yelkovanın ucu 25 dakikada kaç cm yol alır?',
       [('5π', 5 * pi), ('6π', 6 * pi), ('8π', 8 * pi), ('10π', 10 * pi), ('12π', 12 * pi)],
       dogru=yol, cozum='25 dakikada 150° = 5π/6 döner → ℓ = 12 · 5π/6 = 10π cm.')

# ---------- 6: dik üçgen oranları ----------
x = atan(3 / sqrt(5 ** 2 - 3 ** 2))
T.soru(f'x dar açı ve sin x = {kesir(3, 5)} olduğuna göre cos x + tan x toplamı kaçtır?',
       [(kesir(27, 20), 27 / 20), (kesir(7, 5), 7 / 5), (kesir(31, 20), 31 / 20), (kesir(8, 5), 8 / 5),
        (kesir(7, 4), 7 / 4)],
       dogru=cos(x) + tan(x), cozum='3-4-5 üçgeni: cos x = 4/5, tan x = 3/4 → toplam 31/20.')


# ---------- 7: ABC dik üçgeni ----------
def abc():
    c = Cizim(220, 160)
    C, A, B = (30, 135), (30 + 4 * 40, 135), (30, 135 - 3 * 40)
    c.cokgen([C, A, B])
    c.yol(f'M{C[0]} {C[1] - 11}h11v11', 'none', LACIVERT, 1.2)
    c.yazi(C[0] - 11, C[1] + 8, 'C')
    c.yazi(A[0] + 12, A[1] + 8, 'A')
    c.yazi(B[0] - 11, B[1] + 3, 'B')
    return c.svg()


A_ = atan(.6 / sqrt(1 - .6 ** 2))
T.soru('ABC dik üçgeninde m(C) = 90° ve sin A = 0,6’dır.',
       [(kesir(3, 5), 3 / 5), (kesir(3, 4), 3 / 4), (kesir(4, 5), 4 / 5), (kesir(4, 3), 4 / 3), (kesir(5, 3), 5 / 3)],
       dogru=tan(pi / 2 - A_), sekil=abc(), sor='Buna göre tan B kaçtır?',
       cozum='|BC| = 3k, |AB| = 5k, |AC| = 4k → tan B = |AC| / |BC| = 4/3.')


# ---------- 8: ekran ----------
def ekran():
    c = Cizim(220, 150)
    x0, y0, w, h = 30, 14, 160, 120
    c.dik(x0, y0, w, h, DOLGU, LACIVERT, 4, 3)
    c.cizgi(x0, y0 + h, x0 + w, y0, TURUNCU, 2)
    al = degrees(atan(h / w))
    yay(c, x0, y0 + h, 34, 0, al)
    c.yazi(x0 + 48, y0 + h - 9, 'α')
    c.yazi(x0 + 61, y0 + 50, '50 inç')
    c.yazi(x0 + w + 16, y0 + h / 2 + 5, '?', 15, TURUNCU)
    return c.svg()


al = atan(3 / 4)
T.soru(f'Dikdörtgen biçimindeki bir televizyon ekranının köşegeni 50 inçtir. Köşegen ile uzun kenar arasındaki açı α ve tan α = {kesir(3, 4)}’tür.',
       [(str(v), v) for v in (20, 25, 30, 35, 40)], dogru=50 * sin(al), sekil=ekran(),
       sor='Buna göre ekranın kısa kenarı kaç inçtir?',
       cozum='Kenarlar 3k, 4k, köşegen 5k = 50 → k = 10, kısa kenar 30.')


# ---------- 9: noktalı kâğıt ----------
def noktali():
    b = 28
    c = Cizim(8 * b + 20, 4 * b + 34)
    X = lambda u: 10 + (u + 5) * b
    Y = lambda v: 12 + (4 - v) * b
    for u in range(-5, 4):
        for v in range(0, 5):
            c.daire(X(u), Y(v), 1.6, '#8c93b8', '#8c93b8', .5)
    c.cizgi(X(0), Y(0), X(3), Y(0), LACIVERT, 2)
    c.cizgi(X(0), Y(0), X(-4), Y(3), LACIVERT, 2)
    yay(c, X(0), Y(0), 22, 0, degrees(atan(-3 / 4)) + 180)
    c.yazi(X(.5), Y(1) + 5, 'α', 14, TURUNCU)
    c.yazi(X(0), Y(0) + 17, 'O', 12)
    for u, v in ((3, 0), (-4, 3)):
        nokta(c, (X(u), Y(v)))
    return c.svg()


al = atan(3 / -4) + pi
s, co = 3 / hypot(3, 4), -4 / hypot(3, 4)
assert isclose(sin(al), s) and isclose(cos(al), co)
T.soru('Aşağıdaki noktalı kâğıtta komşu noktaların yatay ve dikey uzaklığı 1 birimdir. α açısının köşesi ve kollarının geçtiği noktalar işaretlenmiştir.',
       [('−' + kesir(7, 5), -7 / 5), ('−' + kesir(1, 5), -1 / 5), (kesir(1, 5), 1 / 5), (kesir(3, 4), 3 / 4),
        (kesir(7, 5), 7 / 5)],
       dogru=sin(al) - cos(al), sekil=noktali(), sor='Buna göre sin α − cos α kaçtır?',
       cozum='Kol 4 sola, 3 yukarı → sin α = 3/5, cos α = −4/5 → fark 7/5.')


# ---------- 10: tanjant ekseni ----------
def teksen():
    r, a = 120, 40
    c = Cizim(200, 170)
    ox, oy = 30, 138
    A = (ox + r, oy)
    Pn = P(ox, oy, r, a)
    Tn = (ox + r, oy - r * tan(R(a)))
    yay(c, ox, oy, r, 0, 90, MAVI, 2)
    c.cizgi(ox - 8, oy, ox + r + 30, oy, KOYU, 1.2)
    c.cizgi(ox, oy + 8, ox, oy - r - 10, KOYU, 1.2)
    c.cizgi(ox + r, oy, ox + r, 8, GRI, 1.4)
    c.cizgi(ox, oy, *Tn, LACIVERT, 1.8)
    c.cizgi(Pn[0], Pn[1], Pn[0], oy, LACIVERT, 1.8)
    yay(c, ox, oy, 24, 0, a)
    c.yazi(ox + 36, oy - 8, 'α', 13, TURUNCU)
    for p in ((ox, oy), A, Pn, Tn, (Pn[0], oy)):
        nokta(c, p)
    c.yazi(ox - 10, oy + 16, 'O')
    c.yazi(Pn[0], oy + 18, 'H')
    c.yazi(A[0] + 9, oy + 18, 'A')
    c.yazi(Pn[0] + 1, Pn[1] - 12, 'P')
    c.yazi(Tn[0] + 12, Tn[1] + 2, 'T')
    return c.svg()


a_ = R(40)
uz = {'OH': cos(a_), 'PH': sin(a_), 'AT': sin(a_) / cos(a_) * 1, 'OT': hypot(1, tan(a_)), 'HA': 1 - cos(a_)}
dogru_uz = [k for k, v in uz.items() if isclose(v, tan(a_))]
assert dogru_uz == ['AT']
T.soru('Şekilde O merkezli birim çemberin bir parçası, çembere A noktasında teğet olan doğru ve [PH] ⟂ [OA] verilmiştir. [OP ışını bu teğet doğrusunu T noktasında kesmektedir.',
       [(f'|{k}|', k) for k in ('OH', 'PH', 'OT', 'HA', 'AT')], dogru=dogru_uz[0], sekil=teksen(),
       sor='Buna göre tan α aşağıdaki uzunluklardan hangisine eşittir?',
       cozum='OAT dik üçgeninde |OA| = 1 → tan α = |AT| / |OA| = |AT|.')

# ---------- 11: işaret ----------
ifade = [('sin x · cos x', lambda t: sin(t) * cos(t)), ('tan x − sin x', lambda t: tan(t) - sin(t)),
         ('cos x · tan x', lambda t: cos(t) * tan(t)), ('cos x · sin²x', lambda t: cos(t) * sin(t) ** 2),
         ('sin x · tan x', lambda t: sin(t) * tan(t))]
T.soru('x açısının bitim kenarı II. bölgededir.<br>Buna göre aşağıdakilerden hangisinin değeri pozitiftir?',
       [(m, all(f(R(d)) > 0 for d in range(91, 180))) for m, f in (ifade[0], ifade[2], ifade[1], ifade[3], ifade[4])], dogru=True,
       cozum='cos x · tan x = sin x &gt; 0; diğerleri negatiftir.')


# ---------- 12: işaret tablosu ----------
def bolge(**isaret):
    f = dict(sin=sin, cos=cos, tan=tan)
    b = [i for i, d in enumerate((45, 135, 225, 315), 1) if all((f[k](R(d)) > 0) == v for k, v in isaret.items())]
    assert len(b) == 1
    return ('I', 'II', 'III', 'IV')[b[0] - 1]


bl = (bolge(sin=True, cos=False), bolge(sin=False, tan=True), bolge(cos=True, tan=False))
T.soru('α, β ve θ açılarının bazı trigonometrik değerlerinin işaretleri tabloda verilmiştir.',
       [(', '.join(s), s) for s in (('II', 'IV', 'III'), ('II', 'III', 'IV'), ('IV', 'III', 'II'),
                                     ('III', 'II', 'IV'), ('II', 'III', 'I'))],
       dogru=bl, sekil=tablo(['Açı', 'α', 'β', 'θ'], ['sin', '+', '−', ''], ['cos', '−', '', '+'],
                             ['tan', '', '+', '−']),
       sor='Buna göre α, β ve θ açılarının bitim kenarları sırasıyla hangi bölgelerdedir?',
       cozum='α: sin +, cos − → II. β: sin −, tan + → III. θ: cos +, tan − → IV.')

# ---------- 13 ----------
T.soru('Bir dişli, saat yönünde 1230° dönmüştür.<br>Buna göre cos(−1230°) değeri kaçtır?',
       [('−' + kesir(k3, 2), -sqrt(3) / 2), ('−' + kesir(1, 2), -.5), (kesir(1, 2), .5), (kesir(k2, 2), sqrt(2) / 2),
        (kesir(k3, 2), sqrt(3) / 2)],
       dogru=cos(R(-1230)), cozum='−1230° + 4 · 360° = 210° → cos 210° = −√3/2.')

# ---------- 14: öncül ----------
onc = {1: isclose(sin(R(160)), sin(R(20))), 2: isclose(cos(R(340)), -cos(R(20))), 3: isclose(tan(R(250)), tan(R(70)))}
dk = {k for k, v in onc.items() if v}
T.soru('Aşağıdaki eşitlikler veriliyor.' + onculler('sin 160° = sin 20°', 'cos 340° = −cos 20°', 'tan 250° = tan 70°')
       + '<p>Buna göre hangileri doğrudur?</p>',
       [(m, s == dk) for m, s in (('Yalnız I', {1}), ('I ve II', {1, 2}), ('I ve III', {1, 3}),
                                  ('II ve III', {2, 3}), ('I, II ve III', {1, 2, 3}))],
       dogru=True, cozum='cos 340° = cos 20° olduğundan II yanlıştır; I ve III doğrudur.')


# ---------- 15: halka dilimi ----------
def halka():
    b, ox, oy = 17, 18, 196
    c = Cizim(250, 220)
    A, B = P(ox, oy, 6 * b, 0), P(ox, oy, 12 * b, 0)
    C, E = P(ox, oy, 12 * b, 60), P(ox, oy, 6 * b, 60)
    c.yol(f'M{A[0]:.2f} {A[1]:.2f}L{B[0]:.2f} {B[1]:.2f}A{12 * b} {12 * b} 0 0 0 {C[0]:.2f} {C[1]:.2f}'
          f'L{E[0]:.2f} {E[1]:.2f}A{6 * b} {6 * b} 0 0 1 {A[0]:.2f} {A[1]:.2f}Z', DOLGU, LACIVERT, 1.8)
    c.cizgi(ox, oy, *A); c.cizgi(ox, oy, *E)
    yay(c, ox, oy, 24, 0, 60)
    c.yazi(ox + 42, oy - 12, '60°', 12, TURUNCU)
    c.yazi((ox + A[0]) / 2, oy + 17, '6'); c.yazi((A[0] + B[0]) / 2, oy + 17, '6')
    for p, m, dx, dy in (((ox, oy), 'O', -9, 14), (A, 'A', 0, 17), (B, 'B', 9, 17), (C, 'C', 9, -5),
                         (E, 'D', -11, -2)):
        c.yazi(p[0] + dx, p[1] + dy, m, 12)
    return c.svg()


alan = .5 * (12 ** 2 - 6 ** 2) * R(60)
T.soru('Şekilde O merkezli, 60°’lik iki daire dilimi iç içe çizilmiştir. |OA| = |AB| = 6 cm’dir.',
       [('6π', 6 * pi), ('12π', 12 * pi), ('18π', 18 * pi), ('24π', 24 * pi), ('36π', 36 * pi)],
       dogru=alan, sekil=halka(), sor='Buna göre boyalı bölgenin alanı kaç cm²’dir?',
       cozum='½ · (12² − 6²) · π/3 = 18π cm².')


# ---------- 16: çarklar ----------
def cark():
    b = 10
    c = Cizim(274, 190)
    y = 95
    x1 = 6 + 4 * b
    x2 = x1 + 13 * b
    c.daire(x1, y, 4 * b, ACIK, LACIVERT, 2); c.daire(x2, y, 9 * b, ACIK, LACIVERT, 2)
    c.cizgi(x1, y, x1 - 4 * b, y, TURUNCU); c.cizgi(x2, y, x2 + 9 * b, y, TURUNCU)
    nokta(c, (x1, y)); nokta(c, (x2, y))
    c.yazi(x1 - 2 * b + 2, y - 8, '4 cm', 10); c.yazi(x2 + 4.5 * b, y - 8, '9 cm', 11)
    c.yazi(x1, y + 20, 'K'); c.yazi(x2, y + 20, 'L')
    return c.svg()


don = 4 * (3 * pi / 2) / 9
T.soru('Birbirine teğet olan K ve L çarklarının yarıçapları 4 cm ve 9 cm’dir. Çarklar kaymadan dönmektedir.',
       [('π/2', pi / 2), ('2π/3', 2 * pi / 3), ('3π/4', 3 * pi / 4), ('3π/2', 3 * pi / 2), ('27π/8', 27 * pi / 8)],
       dogru=don, sekil=cark(), sor='K çarkı 3π/2 radyan döndüğünde L çarkı kaç radyan döner?',
       cozum='Yaylar eşittir: 4 · 3π/2 = 9 · θ → θ = 2π/3.')


# ---------- 17: iki dik üçgen ----------
A0, B0, C0 = (0, 0), (4, 0), (4, 3)
D0 = (4 - 12 * 3 / 5, 3 + 12 * 4 / 5)
assert isclose(hypot(*C0), 5) and isclose(hypot(D0[0] - 4, D0[1] - 3), 12) and abs((D0[0] - 4) * 4 + (D0[1] - 3) * 3) < 1e-9


def iki():
    b = 16
    c = Cizim(170, 236)
    M = lambda p: (78 + p[0] * b, 214 - p[1] * b)
    A, B, C, E = map(M, (A0, B0, C0, D0))
    c.cokgen([A, B, C], ACIK); c.cokgen([A, C, E], DOLGU)
    u, v = (-.8, -.6), (-.6, .8)        # C'den A'ya ve D'ye birim vektörler
    dik = [M((4 + 9 / b * a, 3 + 9 / b * bb)) for a, bb in (u, (u[0] + v[0], u[1] + v[1]), v)]
    c.yol('M' + 'L'.join(f'{x:.2f} {y:.2f}' for x, y in dik), 'none', LACIVERT, 1.2)
    c.yol(f'M{B[0] - 9} {B[1]}v-9h9', 'none', LACIVERT, 1.2)
    al = degrees(atan(3 / 4))
    tum = degrees(atan(D0[1] / D0[0])) + 180
    yay(c, *A, 18, 0, al); yay(c, *A, 14, al, tum, YESIL)
    x, y = P(*A, 34, al / 2); c.yazi(x, y + 4, 'α', 12, TURUNCU)
    x, y = P(*A, 29, (al + tum) / 2); c.yazi(x, y + 4, 'β', 12, YESIL)
    c.yazi((A[0] + B[0]) / 2, A[1] + 17, '4'); c.yazi(B[0] + 11, (B[1] + C[1]) / 2 + 5, '3')
    c.yazi((C[0] + E[0]) / 2 + 16, (C[1] + E[1]) / 2, '12')
    c.yazi(A[0] - 10, A[1] + 14, 'A'); c.yazi(B[0] + 9, B[1] + 14, 'B')
    c.yazi(C[0] + 12, C[1] - 3, 'C'); c.yazi(E[0] - 11, E[1] + 2, 'D')
    return c.svg()


al = atan(3 / 4)
be = atan(12 / hypot(*C0))
T.soru('Şekilde [AB] ⟂ [BC], [AC] ⟂ [CD], |AB| = 4, |BC| = 3 ve |CD| = 12 birimdir.',
       [(kesir(15, 52), 15 / 52), (kesir(36, 65), 36 / 65), (kesir(9, 13), 9 / 13), (kesir(48, 65), 48 / 65),
        (kesir(16, 13), 16 / 13)],
       dogru=tan(al) * sin(be), sekil=iki(), sor='Buna göre tan α · sin β çarpımı kaçtır?',
       cozum='|AC| = 5, |AD| = 13 → tan α · sin β = 3/4 · 12/13 = 9/13.')

# ---------- 18: indirgeme ----------
f18 = lambda t: sin(pi - t) + cos(pi / 2 + t) + cos(2 * pi - t)
s18 = [('cos x', cos), ('−cos x', lambda t: -cos(t)), ('2 sin x + cos x', lambda t: 2 * sin(t) + cos(t)),
       ('2 sin x − cos x', lambda t: 2 * sin(t) - cos(t)), ('sin x', sin)]
ayni = lambda g, h: all(isclose(g(t), h(t), abs_tol=1e-9) for t in (.3, 1.1, 2.5, 4.4))
T.soru(f'sin(π − x) + cos({kesir("π", 2)} + x) + cos(2π − x)<br>ifadesinin en sade hâli aşağıdakilerden hangisidir?',
       [(m, ayni(g, f18)) for m, g in (s18[0], s18[1], s18[4], s18[3], s18[2])], dogru=True,
       cozum='sin x + (−sin x) + cos x = cos x.')

# ---------- 19 ----------
T.soru('<p>Aşağıdaki ifade veriliyor.</p><div class="mb">sin²20° + sin²70° + cos²35° + cos²55°</div><p>Buna göre ifadenin değeri kaçtır?</p>',
       [(str(v), v) for v in (1, 2, 3, 4, 5)],
       dogru=sin(R(20)) ** 2 + sin(R(70)) ** 2 + cos(R(35)) ** 2 + cos(R(55)) ** 2,
       cozum='sin 70° = cos 20°, cos 55° = sin 35° → 1 + 1 = 2.')

# ---------- 20: sıralama ----------
deg = dict(a=sin(R(100)), b=cos(R(100)), c=tan(R(100)))
sr = ''.join(sorted(deg, key=deg.get))
T.soru('a = sin 100°, b = cos 100° ve c = tan 100° sayıları veriliyor.<br>Buna göre a, b ve c’nin doğru sıralanışı aşağıdakilerden hangisidir?',
       [(' &lt; '.join(s), s) for s in ('abc', 'bca', 'bac', 'cab', 'cba')], dogru=sr,
       cozum='a &gt; 0; b &lt; 0, |b| &lt; 1; c = a/b &lt; −1 → c &lt; b &lt; a.')

# ---------- 21 ----------
x = atan(2)
T.soru(f'x dar açısı için tan x = 2’dir.<br>Buna göre {kesir("sin x + cos x", "sin x − cos x")} ifadesinin değeri kaçtır?',
       [(kesir(1, 3), 1 / 3), ('1', 1), ('2', 2), ('3', 3), ('4', 4)],
       dogru=(sin(x) + cos(x)) / (sin(x) - cos(x)),
       cozum='Pay ve payda cos x’e bölünür: (2 + 1)/(2 − 1) = 3.')


# ---------- 22: eğim grafiği ----------
def dogru_d():
    g = Graf(-1.4, 5.6, -1.2, 4.3, 34)
    g.egri(lambda x: 3 - .75 * x, -1, 5.3, MAVI)
    al = degrees(atan(-3 / 4)) + 180
    yay(g, g.X(4), g.Y(0), 17, 0, al)
    g.yazi_px(g.X(4) + 17, g.Y(0) - 23, 'α', TURUNCU, 14)
    g.isaret_x(4, ad='')
    g.yazi_px(g.X(4) - 7, g.Y(0) + 17, '4', KOYU, 12)
    g.isaret_y(3, ad='')
    g.yazi_px(g.X(0) - 9, g.Y(3) + 15, '3', KOYU, 12)
    g.yazi(5.3, 3 - .75 * 5.3, 'd', MAVI, 13, dx=4, dy=-8, egik=True)
    return g.svg()


assert isclose(3 - .75 * 4, 0)
al = atan((0 - 3) / (4 - 0)) + pi
T.soru('Şekildeki d doğrusu x eksenini apsisi 4, y eksenini ordinatı 3 olan noktada kesmektedir. α, d doğrusunun eğim açısıdır.',
       [('−' + kesir(4, 5), -4 / 5), ('−' + kesir(3, 4), -3 / 4), ('−' + kesir(3, 5), -3 / 5), (kesir(3, 5), 3 / 5),
        (kesir(4, 5), 4 / 5)],
       dogru=cos(al), sekil=dogru_d(), sor='Buna göre cos α kaçtır?',
       cozum='tan α = −3/4 ve α geniş açı → cos α = −4/5.')


# ---------- 23: y kesişimi ----------
def dogru_e():
    g = Graf(-1.6, 4.4, -1.3, 4.6, 32)
    m = tan(R(120))
    f = lambda x: m * (x - 2)
    g.egri(f, -.6, 2.7, MAVI)
    yay(g, g.X(2), g.Y(0), 16, 0, 120)
    g.yazi_px(g.X(2) + 26, g.Y(0) - 17, '120°', TURUNCU, 12)
    g.nokta(2, 0); g.nokta(0, f(0))
    g.yazi_px(g.X(2) - 9, g.Y(0) + 17, '2', KOYU, 12)
    g.yazi(0, f(0), 'B', LACIVERT, 13, dx=14, dy=-2)
    g.yazi(2.7, f(2.7), 'd', MAVI, 13, dx=12, dy=0, egik=True)
    return g.svg()


yk = tan(R(120)) * (0 - 2)
T.soru('Şekildeki d doğrusu x eksenini apsisi 2 olan noktada, y eksenini B noktasında kesmektedir. Eğim açısı 120°’dir.',
       [(kesir('2' + k3, 3), 2 * sqrt(3) / 3), (k3, sqrt(3)), ('2', 2), ('2' + k3, 2 * sqrt(3)), ('4', 4)],
       dogru=yk, sekil=dogru_e(), sor='Buna göre B noktasının ordinatı kaçtır?',
       cozum='m = tan 120° = −√3 → y = −√3(x − 2), x = 0 için y = 2√3.')

# ---------- 24 ----------
top = sum(cos(R(d)) for d in range(1, 180))
top = 0 if abs(top) < 1e-9 else top
T.soru('<p>Aşağıdaki toplam veriliyor.</p><div class="mb">cos 1° + cos 2° + … + cos 179°</div><p>Buna göre bu toplamın değeri kaçtır?</p>',
       [(str(v).replace('-', '−'), v) for v in (-1, 0, 1, 90, 179)], dogru=top,
       cozum='cos(180° − x) = −cos x olduğundan terimler eşleşir; cos 90° = 0 → toplam 0.')

# ---------- 25 ----------
carp = 1
for d in (20, 40, 45, 50, 70):
    carp *= tan(R(d))
T.soru('<p>Aşağıdaki çarpım veriliyor.</p><div class="mb" style="font-size:12.5px;white-space:nowrap">tan 20° · tan 40° · tan 45° · tan 50° · tan 70°</div><p>Buna göre bu çarpımın değeri kaçtır?</p>',
       [('0', 0), (kesir(k2, 2), sqrt(2) / 2), ('1', 1), (k3, sqrt(3)), ('2', 2)], dogru=carp,
       cozum='tan 70° = cot 20°, tan 50° = cot 40° ve tan 45° = 1 → çarpım 1.')

# ---------- 26 ----------
say = sum(1 for a in range(-100, 101) if -1 <= (2 * a - 1) / 3 <= 1)
T.soru(f'x bir gerçek sayı ve sin x = {kesir("2a − 1", 3)}’tür.<br>Buna göre a’nın alabileceği kaç farklı tam sayı değeri vardır?',
       [(str(v), v) for v in (2, 3, 4, 5, 6)], dogru=say,
       cozum='−1 ≤ (2a − 1)/3 ≤ 1 → −1 ≤ a ≤ 2 → 4 değer.')

# ---------- 27 ----------
x = atan(3 / 4)
assert isclose(sin(x) + cos(x), 7 / 5)
T.soru(f'x dar açı ve sin x + cos x = {kesir(7, 5)}’tir.<br>Buna göre sin x · cos x çarpımı kaçtır?',
       [(kesir(1, 5), 1 / 5), (kesir(6, 25), 6 / 25), (kesir(7, 25), 7 / 25), (kesir(2, 5), 2 / 5),
        (kesir(12, 25), 12 / 25)],
       dogru=sin(x) * cos(x), cozum='Kare alınır: 1 + 2 sin x cos x = 49/25 → sin x cos x = 12/25.')


# ---------- 28: II. bölge öncül ----------
def ikinci():
    g = birim()
    o = (g.X(0), g.Y(0))
    for a, ad, dx, dy in ((115, 'P', -9, -5), (155, 'Q', -11, -1)):
        p = (cos(R(a)), sin(R(a)))
        g.parca((0, 0), p, TURUNCU, 2)
        g.nokta(*p, TURUNCU)
        g.yazi(*p, ad, LACIVERT, 13, dx=dx, dy=dy)
    yay(g, *o, 16, 0, 115, MAVI); yay(g, *o, 41, 0, 155, YESIL)
    x, y = P(*o, 28, 45); g.yazi_px(x, y + 3, 'α', MAVI, 13)
    x, y = P(*o, 54, 136); g.yazi_px(x, y + 4, 'β', YESIL, 13)
    return g.svg()


test = [(R(a), R(b)) for a in range(91, 180, 7) for b in range(a + 1, 180, 5)]
onc = {1: all(sin(a) < sin(b) for a, b in test), 2: all(cos(a) > cos(b) for a, b in test),
       3: all(tan(a) < tan(b) for a, b in test)}
dk = {k for k, v in onc.items() if v}
T.soru(f'Birim çemberde P ve Q noktaları, {kesir("π", 2)} &lt; α &lt; β &lt; π olan α ve β açılarına karşılık gelmektedir.',
       [(m, s == dk) for m, s in (('Yalnız I', {1}), ('Yalnız II', {2}), ('I ve III', {1, 3}),
                                  ('II ve III', {2, 3}), ('I, II ve III', {1, 2, 3}))],
       dogru=True, sekil=ikinci(),
       sor=onculler('sin α &lt; sin β', 'cos α &gt; cos β', 'tan α &lt; tan β') + 'ifadelerinden hangileri doğrudur?',
       cozum='II. bölgede açı büyüdükçe sin azalır, cos azalır, tan artar → II ve III.')

# ---------- 29 ----------
x = 2 * pi + atan(-7 / 24)
assert 3 * pi / 2 < x < 2 * pi and isclose(tan(x), -7 / 24)
T.soru(f'{kesir("3π", 2)} &lt; x &lt; 2π ve tan x = −{kesir(7, 24)}’tür.<br>Buna göre sin x + cos x toplamı kaçtır?',
       [('−' + kesir(31, 25), -31 / 25), ('−' + kesir(17, 25), -17 / 25), ('−' + kesir(7, 25), -7 / 25),
        (kesir(17, 25), 17 / 25), (kesir(31, 25), 31 / 25)],
       dogru=sin(x) + cos(x), cozum='IV. bölge: sin x = −7/25, cos x = 24/25 → toplam 17/25.')

# ---------- 30 ----------
f30 = lambda t: sin(t) / (1 + cos(t)) + (1 + cos(t)) / sin(t)
s30 = [(kesir(2, 'sin x'), lambda t: 2 / sin(t)), (kesir(2, 'cos x'), lambda t: 2 / cos(t)), ('1', lambda t: 1),
       ('2 sin x', lambda t: 2 * sin(t)), ('2 cot x', lambda t: 2 * cot(t))]
T.soru(f'<p>Aşağıdaki ifade veriliyor.</p><div class="mb">{kesir("sin x", "1 + cos x")} + {kesir("1 + cos x", "sin x")}</div>'
       '<p>Buna göre tanımlı olduğu değerler için bu ifadenin en sade hâli aşağıdakilerden hangisidir?</p>',
       [(m, ayni(g, f30)) for m, g in (s30[2], s30[3], s30[1], s30[4], s30[0])], dogru=True,
       cozum='Pay: sin²x + (1 + cos x)² = 2(1 + cos x) → sonuç 2/sin x.')

T.yaz(D)
