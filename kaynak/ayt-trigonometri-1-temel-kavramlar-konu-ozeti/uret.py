"""AYT Trigonometri 1 konu özeti (mavi tema, 10 konu, 10 sayfa: yeni düzen). Kullanım: python3 uret.py  ->  konu-ozeti.html"""
import os, sys
from math import sin, cos, tan, pi, sqrt, radians as R
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.dont_write_bytecode = True
from ayt_ozet import *

# ---------- yeni düzen: kutular önce parça olarak tutulur, her biri ayrı sayfa olur ----------
import ayt_ozet as _A
from ozet_yeni import neden, denemeler, sik_hata, yaz_ozet


def hata(durum, yanlis, dogru):
    return (durum, yanlis, dogru)


def kutu(*p):
    return p


def sayfa(parca, ek):
    no, ad, kural, ust, o1, o2, (durum, yanlis, dogru) = parca
    nd, gerekce, sorular = ek
    return _A.kutu(no, ad, kural, ust + neden(nd), o1, o2, denemeler(*sorular) + sik_hata(durum, gerekce, yanlis, dogru))


PID = 'ayt-trigonometri-1-temel-kavramlar-konu-ozeti'
cot = lambda t: cos(t) / sin(t)
esit = lambda a, b: yakin(a, b, 1e-9)
SIYAH = '#222'


# ---------- serbest SVG (açılar derece, saat yönünün tersine) ----------
class Cizim:
    def __init__(self, w, h):
        self.w, self.h, self.g = w, h, []

    def cizgi(self, a, b, c, d, renk=SIYAH, k=1.4, kesik=False):
        ek = ' stroke-dasharray="4 3"' if kesik else ''
        self.g.append(f'<line x1="{a:.2f}" y1="{b:.2f}" x2="{c:.2f}" y2="{d:.2f}" stroke="{renk}" stroke-width="{k}"{ek}/>')

    def yol(self, d, renk=MAVI, k=2.2, dolgu='none'):
        self.g.append(f'<path d="{d}" fill="{dolgu}" stroke="{renk}" stroke-width="{k}" stroke-linejoin="round"/>')

    def daire(self, x, y, r, renk=MAVI, k=1.8, dolgu='none'):
        self.g.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r}" fill="{dolgu}" stroke="{renk}" stroke-width="{k}"/>')

    def yazi(self, x, y, m, renk=LACIVERT, boy=13, hiza='middle'):
        self.g.append(f'<text x="{x:.2f}" y="{y:.2f}" text-anchor="{hiza}" font-family="DejaVu Sans" '
                      f'font-size="{boy}" font-weight="700" fill="{renk}">{m}</text>')

    @staticmethod
    def p(x, y, r, a):
        return x + r * cos(R(a)), y - r * sin(R(a))

    def yay(self, x, y, r, a, b, renk=TURUNCU, k=2):
        p, q = self.p(x, y, r, a), self.p(x, y, r, b)
        self.yol(f'M{p[0]:.2f} {p[1]:.2f}A{r} {r} 0 {int(b - a > 180)} 0 {q[0]:.2f} {q[1]:.2f}', renk, k)

    def ok(self, x, y, r, a, b, renk=TURUNCU):
        """a'dan b'ye dönen oklu yay (b < a ise saat yönünde)."""
        self.yay(x, y, r, min(a, b), max(a, b), renk)
        u = self.p(x, y, r, b)
        yon = 1 if b > a else -1
        tx, ty = -sin(R(b)) * yon, -cos(R(b)) * yon
        self.yol(f'M{u[0] + tx * 4:.2f} {u[1] + ty * 4:.2f}L{u[0] - tx * 5 - ty * 4:.2f} {u[1] - ty * 5 + tx * 4:.2f}'
                 f'L{u[0] - tx * 5 + ty * 4:.2f} {u[1] - ty * 5 - tx * 4:.2f}Z', renk, 1, renk)

    def svg(self, o=1):
        return (f'<svg class="graf" viewBox="0 0 {self.w} {self.h}" width="{self.w * o:g}" height="{self.h * o:g}">'
                + ''.join(self.g) + '</svg>')


# ================= 1. Açı ölçüleri =================
c = Cizim(228, 150)
ox, oy, r = 80, 76, 70
c.daire(ox, oy, r, '#9aa6dd', 1.4)
c.cizgi(ox, oy, *c.p(ox, oy, r, 0), MAVI, 2.2)
c.cizgi(ox, oy, *c.p(ox, oy, r, 180 / pi), MAVI, 2.2)
c.yay(ox, oy, r, 0, 180 / pi, TURUNCU, 4)
c.yay(ox, oy, 20, 0, 180 / pi)
c.daire(ox, oy, 2.6, SIYAH, 1, SIYAH)
c.yazi(ox + 35, oy + 16, 'r', LACIVERT, 17)
c.yazi(ox + 9, oy - 37, 'r', LACIVERT, 17)
c.yazi(ox + 43, oy - 9, '1 rad', TURUNCU, 15)
x, y = c.p(ox, oy, r + 8, 29)
c.yazi(x, y, 'yay = r', TURUNCU, 16, 'start')
G1a = c.svg(.91)
c = Cizim(170, 170)
ox, oy = 85, 85
c.daire(ox, oy, 74, LACIVERT, 2.2)
for i in range(12):
    c.cizgi(*c.p(ox, oy, 74, i * 30), *c.p(ox, oy, 68, i * 30), LACIVERT, 1.6)
for n, a in ((12, 90), (3, 0), (6, 270), (9, 180)):
    x, y = c.p(ox, oy, 56, a)
    c.yazi(x, y + 4.5, str(n))
c.cizgi(ox, oy, *c.p(ox, oy, 34, 150), MAVI, 4.5)
c.cizgi(ox, oy, *c.p(ox, oy, 56, 36), TURUNCU, 2.6)
c.daire(ox, oy, 3.5, SIYAH, 1, SIYAH)
G1b = c.svg(.82)

assert 180 - 180 / 5 - 180 / 3 == 84
assert (210 / 6) * .5 == 17.5
assert yakin(180 / pi, 57.3, .01)
B1 = kutu(1, 'Açı Ölçü Birimleri', 'π radyan = 180°. Yarıçap uzunluğundaki yayı gören merkez açı 1 radyandır.',
    '<div style="display:flex;justify-content:space-evenly;align-items:center;align-self:stretch">'
    '<div class="fs" style="flex-direction:column">'
    + ''.join(f'<div class="formul" style="font-size:15px;padding:3px 12px">{f}</div>'
              for f in (f"radyan = derece · {kesir('π', '180°')}", f"derece = radyan · {kesir('180°', 'π')}"))
    + '</div>' + ''.join(f'<div class="yan" style="align-self:center"><div>{svg}<span>{ad}</span></div></div>'
                         for svg, ad in ((G1a, '1 radyan'), (G1b, 'Akrep: 0,5°/dk<br>Yelkovan: 6°/dk'))) + '</div>',
    ornek(1, 'Bir üçgenin iki iç açısı π/5 ve π/3 radyandır. Üçüncü açı kaç derecedir?',
          ['π/5 = 36°, π/3 = 60°', '180° − 36° − 60°'], '84°'),
    ornek(2, 'Yelkovan 210° dönerken akrep kaç derece döner?',
          ['Süre: 210 : 6 = 35 dk', 'Akrep: 35 · 0,5°'], '17,5°'),
    hata('1 radyan kaç derece?', '1°', '180°/π ≈ 57,3°'))

# ================= 2. Yay ve dilim =================
c = Cizim(300, 170)
ox, oy, r = 70, 150, 150
A, B = c.p(ox, oy, r, 0), c.p(ox, oy, r, 60)
c.yol(f'M{ox} {oy}L{A[0]:.2f} {A[1]:.2f}A{r} {r} 0 0 0 {B[0]:.2f} {B[1]:.2f}Z', MAVI, 2.2, '#e6eaff')
c.yay(ox, oy, r, 0, 60, TURUNCU, 4.5)
c.yay(ox, oy, 28, 0, 60)
c.yazi(ox + 42, oy - 18, 'θ', TURUNCU, 20)
c.yazi(ox + 76, oy + 19, 'r', LACIVERT, 19)
c.yazi(ox + 24, oy - 70, 'r', LACIVERT, 19)
x, y = c.p(ox, oy, r + 13, 30)
c.yazi(x, y, 'ℓ (yay)', TURUNCU, 18, 'start')
c.yazi(ox + 92, oy - 46, 'Alan', MAVI, 17)
c.h = 174
G2 = c.svg(.75)

assert esit(.5 * 9 ** 2 * (6 / 9), 27) and esit(2 * 12 + 12 * R(60), 24 + 4 * pi) and esit(4 * R(90), 2 * pi)
B2 = kutu(2, 'Yay ve Daire Dilimi', 'Yay ve alan formüllerinde θ mutlaka radyan olur.',
    yandan(('ℓ = r · θ', f"Alan = {kesir(1, 2)} · r² · θ = {kesir(1, 2)} · r · ℓ"), G2),
    ornek(1, 'Yarıçapı 9 cm olan bir daire diliminin yayı 6 cm’dir. Dilimin alanı kaç cm²’dir?',
          [f"Alan = {kesir(1, 2)} · r · ℓ = {kesir(1, 2)} · 9 · 6"], '27 cm²'),
    ornek(2, 'Yarıçapı 12 cm, merkez açısı 60° olan daire diliminin çevresi kaç cm’dir?',
          ['θ = π/3, ℓ = 12 · π/3 = 4π', 'Çevre = ℓ + 2r'], '4π + 24 cm'),
    hata('r = 4, θ = 90° için yay', 'ℓ = 4 · 90 = 360', 'ℓ = 4 · π/2 = 2π'))

# ================= 3. Esas ölçü =================
def aci(son, ad, renk):
    c = Cizim(200, 165)
    ox, oy = 100, 84
    c.cizgi(ox - 78, oy, ox + 80, oy, '#888', 1.1); c.cizgi(ox, oy - 78, ox, oy + 78, '#888', 1.1)
    c.cizgi(ox, oy, *c.p(ox, oy, 80, 40), MAVI, 2.8)
    if son == 400:                                   # bir tam tur + 40°: sarmal
        n = 160
        pts = [c.p(ox, oy, 22 + 24 * i / n, 400 * i / n) for i in range(n + 1)]
        c.yol('M' + 'L'.join(f'{x:.2f} {y:.2f}' for x, y in pts), renk, 2)
        u, v = pts[-1], pts[-3]
        d = sqrt((u[0] - v[0]) ** 2 + (u[1] - v[1]) ** 2)
        tx, ty = (u[0] - v[0]) / d, (u[1] - v[1]) / d
        c.yol(f'M{u[0] + tx * 4:.2f} {u[1] + ty * 4:.2f}L{u[0] - tx * 5 - ty * 4:.2f} {u[1] - ty * 5 + tx * 4:.2f}'
              f'L{u[0] - tx * 5 + ty * 4:.2f} {u[1] - ty * 5 - tx * 4:.2f}Z', renk, 1, renk)
    else:
        c.ok(ox, oy, 36, 0, son, renk)
    return c.svg(.82), ad

assert 400 % 360 == 40 and -320 % 360 == 40
assert 130 + 2 * 360 == 850 and 130 + 3 * 360 >= 1000
assert yakin((29 / 6 * 180) % 360, 150, 1e-9) and yakin((-7 / 6 * 180) % 360, 150, 1e-9)
assert -100 % 360 == 260
B3 = kutu(3, 'Esas Ölçü', 'Tam turlar atılınca kalan, [0°, 360°) ya da [0, 2π) aralığındaki açıdır.',
    formul('α = esas ölçü + k · 360°  (k ∈ ℤ)', f"{kesir('aπ', 'b')}: a’yı 2b’ye böl, kalan r ise esas ölçü {kesir('rπ', 'b')}")
    + yanyana(aci(40, 'Esas ölçü: 40°', TURUNCU), aci(400, '400° = 40° + 360°', TURUNCU),
              aci(-320, '−320° = 40° − 360°', TURUNCU)),
    ornek(1, 'Esas ölçüsü 130° olan ve 1000°’den küçük en büyük açı kaç derecedir?',
          ['130° + k · 360° &lt; 1000°', 'En büyük k = 2'], '850°'),
    ornek(2, f"{kesir('29π', '6')} ve −{kesir('7π', '6')} açılarının bitim kenarları aynı mıdır?",
          ['29π/6 − 4π = 5π/6', '−7π/6 + 2π = 5π/6'], 'Evet, aynı'),
    hata('−100°’nin esas ölçüsü', '100°', '−100° + 360° = 260°'))

# ================= 4. Dik üçgende oranlar =================
c = Cizim(270, 175)
C, Bb, Aa = (45, 150), (245, 150), (45, 18)
c.yol(f'M{C[0]} {C[1]}L{Bb[0]} {Bb[1]}L{Aa[0]} {Aa[1]}Z', MAVI, 2.4, '#eef1ff')
c.yol(f'M{C[0]} {C[1] - 12}h12v12', LACIVERT, 1.3)
al = 33.42                                           # atan(132/200)
c.yay(Bb[0], Bb[1], 40, 180 - al, 180)
c.yay(Aa[0], Aa[1], 26, 270, 360 - al, YESIL)
c.yazi(188, 143, 'α', TURUNCU, 15)
c.yazi(55, 60, 'β', YESIL, 14)
c.yazi(125, 40, 'β = 90° − α', YESIL, 13, 'start')
c.yazi(31, 90, 'a', LACIVERT, 15)
c.yazi(145, 168, 'b', LACIVERT, 15)
c.yazi(154, 76, 'c', LACIVERT, 15)
G4 = c.svg(.9)

assert (8 + 15 + 17) * 2 == 80 and 8 ** 2 + 15 ** 2 == 17 ** 2
assert esit(sin(R(20 + 10)), cos(R(3 * 20)))
assert esit(sin(__import__('math').atan(3)), 3 / sqrt(10))
B4 = kutu(4, 'Dik Üçgende Oranlar', 'a: karşı, b: komşu, c: hipotenüs (α dar açısına göre).',
    '<div style="display:flex;justify-content:space-evenly;align-items:center;align-self:stretch">'
    '<div style="display:grid;grid-template-columns:auto auto;gap:8px">'
    + ''.join(f'<div class="formul">{f}</div>' for f in (f"sin α = {kesir('a', 'c')}", f"cos α = {kesir('b', 'c')}",
                                                         f"tan α = {kesir('a', 'b')}", f"cot α = {kesir('b', 'a')}"))
    + f'</div>{G4}</div>' + formul('sin α = cos(90° − α)', 'tan α = cot(90° − α)'),
    ornek(1, f"Bir dik üçgende cot α = {kesir(8, 15)} ve çevre 80 cm’dir. Hipotenüs kaç cm’dir?",
          ['Kenarlar 8k, 15k, 17k', '40k = 80, k = 2'], '34 cm'),
    ornek(2, 'x + 10° ve 3x dar açılar, sin(x + 10°) = cos 3x ise x kaçtır?',
          ['(x + 10°) + 3x = 90°', '4x = 80°'], 'x = 20°'),
    hata('tan α = 3 (α dar) ise sin α', '3', f"{kesir(3, kok('10'))}"))

# ================= 5. Özel açılar =================
k3, k2 = kok('3'), kok('2')
tbl = ('<table class="tb"><tr><th></th><th>0°</th><th>30°</th><th>45°</th><th>60°</th><th>90°</th></tr>'
       + ''.join('<tr><th>' + ad + '</th>' + ''.join(f'<td style="padding:1px 9px;height:37px"><b>{v}</b></td>' for v in s) + '</tr>'
                 for ad, s in (('sin', ['0', kesir(1, 2), kesir(k2, 2), kesir(k3, 2), '1']),
                               ('cos', ['1', kesir(k3, 2), kesir(k2, 2), kesir(1, 2), '0']),
                               ('tan', ['0', kesir(k3, 3), '1', k3, '—']),
                               ('cot', ['—', k3, '1', kesir(k3, 3), '0']))) + '</table>')
c = Cizim(150, 135)
c.yol('M25 110H125L25 10Z', MAVI, 2.2, '#eef1ff'); c.yol('M25 99h11v11', LACIVERT, 1.2)
c.yay(125, 110, 24, 135, 180); c.yay(25, 10, 20, 270, 315)
c.yazi(86, 104, '45°', TURUNCU, 13); c.yazi(39, 49, '45°', TURUNCU, 13)
c.yazi(14, 66, '1'); c.yazi(75, 128, '1'); c.yazi(86, 56, '√2')
T45 = c.svg(.95)
c = Cizim(150, 205)
h = 90 * sqrt(3)
c.yol(f'M25 180H115L25 {180 - h:.2f}Z', MAVI, 2.2, '#eef1ff'); c.yol('M25 169h11v11', LACIVERT, 1.2)
c.yay(115, 180, 20, 120, 180); c.yay(25, 180 - h, 30, 270, 300)
c.yazi(84, 171, '60°', TURUNCU, 13); c.yazi(29, 91, '30°', TURUNCU, 13, 'start')
c.yazi(14, 106, '√3'); c.yazi(70, 198, '1'); c.yazi(84, 100, '2')
T30 = c.svg(.87)

assert esit(10 * 8 * sin(R(30)), 40) and esit(2 * sin(R(60)), sqrt(3)) and esit(tan(R(30)), sqrt(3) / 3)
for d, s in ((30, .5), (45, sqrt(2) / 2), (60, sqrt(3) / 2)): assert esit(sin(R(d)), s)
B5 = kutu(5, 'Özel Açılar', f"sin satırı: {kok('0')}/2, {kok('1')}/2, {kok('2')}/2, {kok('3')}/2, {kok('4')}/2 — cos satırı tersten.",
    f'<div style="display:flex;justify-content:space-between;align-items:center;align-self:stretch">{tbl}{T45}{T30}</div>'
    + formul(f"tan α = {kesir('sin α', 'cos α')}", f"cot α = {kesir('cos α', 'sin α')}", '— : tanımsız'),
    ornek(1, 'Kenarları 8 cm ve 10 cm, aralarındaki açı 30° olan paralelkenarın alanı kaç cm²’dir?',
          ['Yükseklik: 8 · sin 30° = 4', 'Alan = 10 · 4'], '40 cm²'),
    ornek(2, f"x dar açı ve 2 sin x = {k3} ise tan {kesir('x', 2)} kaçtır?",
          [f"sin x = {kesir(k3, 2)}, x = 60°", 'tan 30°'], kesir(k3, 3)),
    hata('sin 30° + sin 60°', 'sin 90° = 1', f"{kesir('1 + ' + k3, 2)}"))

# ================= 6. Birim çember =================
al = 60
g = Graf(-1.4, 1.9, -1.15, 1.2, 82)
ox, oy, P = g.X(0), g.Y(0), (cos(R(al)), sin(R(al)))
g.g.append(f'<circle cx="{ox}" cy="{oy}" r="82" fill="none" stroke="{MAVI}" stroke-width="2.2"/>')
g.parca((0, 0), P, TURUNCU, 2.4)
g.cizgi_px(g.X(P[0]), g.Y(P[1]), g.X(P[0]), oy, YESIL, 2.6)
g.cizgi_px(g.X(P[0]), g.Y(P[1]), ox, g.Y(P[1]), GRI, 1.2, True)
g.cizgi_px(ox, oy + 2, g.X(P[0]), oy + 2, KIRMIZI, 3)
x1, y1 = Cizim.p(ox, oy, 17, al)
g.g.append(f'<path d="M{ox + 17} {oy}A17 17 0 0 0 {x1:.2f} {y1:.2f}" fill="none" stroke="{TURUNCU}" stroke-width="1.8"/>')
g.yazi_px(ox + 25, oy - 7, 'α', TURUNCU, 13)
g.nokta(*P, TURUNCU)
g.yazi_px(g.X(P[0]) + 8, g.Y(P[1]) - 8, 'P(cos α, sin α)', LACIVERT, 12, 'start')
g.yazi_px(ox + 22, oy + 18, 'cos α', KIRMIZI, 11)
g.yazi_px(g.X(P[0]) + 4, oy - 22, 'sin α', YESIL, 11, 'start')
for x, m, dx, h_ in ((1, '1', 9, 'start'), (-1, '−1', -6, 'end')):
    g.yazi_px(g.X(x) + dx, oy + 16, m, SIYAH, 12, h_)
for y, m, dy in ((1, '1', -6), (-1, '−1', 16)):
    g.yazi_px(ox - 7, g.Y(y) + dy, m, SIYAH, 12, 'end')
G6 = g.svg()

a = sqrt(5) / 5
assert esit(a * a + (2 * a) ** 2, 1)
v = [3 - 2 * sin(2 * pi * i / 3600) for i in range(3600)]
assert esit(max(v), 5) and esit(min(v), 1)
B6 = kutu(6, 'Birim Çember', 'Merkezi orijin, yarıçapı 1: P’nin apsisi cos α, ordinatı sin α’dır.',
    yandan(('x² + y² = 1', '−1 ≤ cos α ≤ 1', '−1 ≤ sin α ≤ 1', f"tan α = {kesir('sin α', 'cos α')} (cos α ≠ 0)",
            f"cot α = {kesir('cos α', 'sin α')} (sin α ≠ 0)"), G6),
    ornek(1, 'P(a, 2a) noktası birim çember üzerinde ve I. bölgededir. P’yi veren α için cos α kaçtır?',
          ['a² + 4a² = 1, 5a² = 1', 'a &gt; 0 ve cos α = a'], kesir(kok('5'), 5)),
    ornek(2, 'y = 3 − 2 sin x ifadesinin en büyük ve en küçük değerlerinin toplamı kaçtır?',
          ['sin x = −1 için 5, sin x = 1 için 1', '5 + 1'], '6'),
    hata('P’nin koordinatları', '(sin α, cos α)', '(cos α, sin α)'))

# ================= 7. İşaretler =================
c = Cizim(470, 230)
ox, oy = 235, 115
c.cizgi(15, oy, 455, oy); c.cizgi(ox, 4, ox, 226)
c.yol(f'M460 {oy}l-9-4v8zM{ox} 0l-4 9h8z', SIYAH, 1, SIYAH)
c.yazi(455, oy + 17, 'x'); c.yazi(ox + 13, 11, 'y')
for bx, by, ad, aralik, isaret, hepsi in (
        (345, 30, 'I. bölge', '0° – 90°', (1, 1, 1), 'HEPSİ +'),
        (125, 30, 'II. bölge', '90° – 180°', (1, 0, 0), 'SİN +'),
        (125, 142, 'III. bölge', '180° – 270°', (0, 0, 1), 'TAN, COT +'),
        (345, 142, 'IV. bölge', '270° – 360°', (0, 1, 0), 'COS +')):
    c.yazi(bx, by, f'{ad} ({aralik})', LACIVERT, 13)
    c.yazi(bx, by + 24, hepsi, MAVI, 16)
    for i, (n, s) in enumerate(zip(('sin', 'cos', 'tan, cot'), isaret)):
        c.yazi(bx + (-72, -15, 57)[i], by + 50, f'{n} {"+" if s else "−"}', YESIL if s else KIRMIZI, 13)
G7 = c.svg()
for d, s in ((45, (1, 1, 1)), (135, (1, 0, 0)), (225, (0, 0, 1)), (315, (0, 1, 0))):
    assert tuple(int(f(R(d)) > 0) for f in (sin, cos, tan)) == s

t = pi + __import__('math').atan(5 / 12)
assert esit(tan(t), 5 / 12) and esit(cos(t), -12 / 13)
assert all(esit(abs(sin(R(d)) - cos(R(d))), sin(R(d)) - cos(R(d))) for d in range(91, 180))
B7 = kutu(7, 'Bölgelere Göre İşaretler', 'sin ordinatın, cos apsisin işaretini alır; tan ve cot ikisinin oranıdır.', G7,
    ornek(1, f"x III. bölgede ve tan x = {kesir(5, 12)} ise cos x kaçtır?",
          ['Dik üçgen 5-12-13', 'III. bölgede cos negatif'], f"cos x = −{kesir(12, 13)}"),
    ornek(2, f"{kesir('π', 2)} &lt; x &lt; π ise |sin x − cos x| neye eşittir?",
          ['sin x &gt; 0, cos x &lt; 0', 'İçerisi pozitif'], 'sin x − cos x'),
    hata(f"x III. bölgede, cos²x = {kesir(9, 25)}", f"cos x = {kesir(3, 5)}", f"cos x = −{kesir(3, 5)}"))

# ================= 8. İndirgeme =================
c = Cizim(365, 205)
ox, oy, r = 165, 103, 82
c.cizgi(ox - 100, oy, ox + 102, oy, '#888', 1.1); c.cizgi(ox, oy - 98, ox, oy + 98, '#888', 1.1)
c.daire(ox, oy, r)
pts = [c.p(ox, oy, r, a) for a in (30, 150, 210, 330)]
for (x, y), renk in zip(pts, (TURUNCU, MAVI, MAVI, MAVI)):
    c.cizgi(ox, oy, x, y, renk, 2)
    c.daire(x, y, 4, renk, 1, renk)
c.cizgi(pts[1][0], pts[1][1], pts[0][0], pts[0][1], GRI, 1.2, True)
c.cizgi(pts[2][0], pts[2][1], pts[3][0], pts[3][1], GRI, 1.2, True)
c.cizgi(pts[0][0], pts[0][1], pts[3][0], pts[3][1], GRI, 1.2, True)
c.cizgi(pts[1][0], pts[1][1], pts[2][0], pts[2][1], GRI, 1.2, True)
c.ok(ox, oy, 30, 0, 30)
c.yazi(ox + 44, oy - 7, 'x', TURUNCU, 14)
for (x, y), m, hz, dx, dy in zip(pts, ('x', '180° − x', '180° + x', '360° − x (−x)'),
                                 ('start', 'end', 'end', 'start'), (9, -9, -9, 9), (-3, -3, 12, 12)):
    c.yazi(x + dx, y + dy, m, TURUNCU if m == 'x' else LACIVERT, 13, hz)
G8 = c.svg(.92)

x = R(23)
for f in (sin, tan): assert esit(f(-x), -f(x))
assert esit(cos(-x), cos(x)) and esit(cot(-x), -cot(x))
assert esit(tan(R(200)), tan(R(20))) and esit(cot(R(250)), tan(R(20)))
assert esit(cos(R(50 + 60)) + cos(R(70)), 0) and esit(cos(pi / 2 + x), -sin(x))
B8 = kutu(8, 'İndirgeme Formülleri', 'x’i dar açı say; işareti, asıl fonksiyonun bulunduğu bölgeden al.',
    f'<div style="display:flex;justify-content:space-evenly;align-items:center;align-self:stretch">{G8}'
    '<div class="fs" style="flex-direction:column">'
    '<div class="formul" style="font-size:13px">180° ± x, 360° ± x: ad aynı</div>'
    '<div class="formul" style="font-size:13px;white-space:normal;text-align:center">90° ± x, 270° ± x:<br>sin ↔ cos, tan ↔ cot</div></div></div>'
    + formul('cos(−x) = cos x', 'sin(−x) = −sin x', 'tan(−x) = −tan x', 'cot(−x) = −cot x').replace('class="formul"', 'class="formul" style="font-size:14px;padding:4px 9px"'),
    ornek(1, 'tan 200° = k ise cot 250°’nin k türünden eşiti nedir?',
          ['tan 200° = tan 20° = k', 'cot 250° = cot(270° − 20°) = tan 20°'], 'k'),
    ornek(2, 'Bir ABC üçgeninde cos(A + B) + cos C toplamı kaçtır?',
          ['A + B = 180° − C', 'cos(A + B) = −cos C'], '0'),
    hata('cos(90° + x)', 'sin x', '−sin x'))

# ================= 9. Özdeşlikler =================
c = Cizim(230, 170)
ox, oy, r = 40, 145, 135
P = c.p(ox, oy, r, 50)
c.yay(ox, oy, r, 0, 90, MAVI)
c.cizgi(ox, oy, ox + r + 15, oy); c.cizgi(ox, oy, ox, oy - r - 15)
c.cizgi(ox, oy, *P, TURUNCU, 2.6)
c.cizgi(P[0], P[1], P[0], oy, YESIL, 2.6)
c.cizgi(ox, oy - 2, P[0], oy - 2, KIRMIZI, 3)
c.yol(f'M{P[0] - 10:.2f} {oy - 3}v-10h10', LACIVERT, 1.2)
c.yay(ox, oy, 26, 0, 50)
c.daire(*P, 4, TURUNCU, 1, TURUNCU)
c.yazi(ox + 39, oy - 10, 'x', TURUNCU, 14)
c.yazi(ox + 34, oy - 62, '1', TURUNCU, 15)
c.yazi(ox + 45, oy + 18, 'cos x', KIRMIZI)
c.yazi(P[0] - 6, oy - 40, 'sin x', YESIL, 13, 'end')
G9 = c.svg(.85)

for d in (17, 123, 251):
    t = R(d)
    assert esit(sin(t) ** 2 + cos(t) ** 2, 1) and esit(tan(t) * cot(t), 1)
    assert esit(1 + tan(t) ** 2, 1 / cos(t) ** 2) and esit(1 + cot(t) ** 2, 1 / sin(t) ** 2)
    for s in (1, -1): assert esit((sin(t) + s * cos(t)) ** 2, 1 + 2 * s * sin(t) * cos(t))
t = __import__('math').atan(2 + sqrt(3))
assert esit(tan(t) + cot(t), 4) and esit(sin(t) * cos(t), .25)
assert esit(3 * sin(R(45)) ** 2 + 5 * cos(R(45)) ** 2, 4)
B9 = kutu(9, 'Temel Özdeşlikler', 'Tanımlı oldukları her x için doğrudur; kök alırken işareti bölgeye göre seç.',
    yandan(('sin²x + cos²x = 1', 'tan x · cot x = 1', f"1 + tan²x = {kesir(1, 'cos²x')}",
            f"1 + cot²x = {kesir(1, 'sin²x')}"), G9)
    + formul('(sin x ± cos x)² = 1 ± 2 sin x · cos x'),
    ornek(1, 'tan x + cot x = 4 ise sin x · cos x kaçtır?',
          [f"{kesir('sin x', 'cos x')} + {kesir('cos x', 'sin x')} = {kesir(1, 'sin x · cos x')}"], kesir(1, 4)),
    ornek(2, 'x dar açı ve 3 sin²x + 5 cos²x = 4 ise tan x kaçtır?',
          ['3 + 2 cos²x = 4, cos²x = 1/2', 'x = 45°'], 'tan x = 1'),
    hata('sin²x ne demek?', 'sin(x²)', '(sin x)²'))

# ================= 10. Eğim ve açı =================
def egim(m, b, ad):
    g = Graf(-3, 3.4, -1.4, 3.6, 34, 26)
    g.egri(lambda x: m * x + b, *sorted(((-1.2 - b) / m, (3.4 - b) / m)) if abs(m) > .9 else (-3, 3), MAVI)
    x0 = -b / m
    ox, oy = g.X(x0), g.Y(0)
    ek = __import__('math').degrees(__import__('math').atan2(m * g.by, g.bx)) % 180   # ekrandaki açı
    u = Cizim.p(ox, oy, 24, ek)
    g.g.append(f'<path d="M{ox + 24} {oy}A24 24 0 0 0 {u[0]:.2f} {u[1]:.2f}" fill="none" stroke="{TURUNCU}" stroke-width="2.2"/>')
    t = Cizim.p(ox, oy, 39, ek / 2)
    g.yazi_px(t[0], t[1] + 4, 'α', TURUNCU, 15)
    return g.svg(), ad

G10 = yanyana(egim(1.2, 2, 'm &gt; 0: α dar açı'), egim(-1.2, 1.4, 'm &lt; 0: α geniş açı'))
assert esit((2 + 3 * sqrt(3) - 2) / (4 - 1), tan(R(60)))
assert yakin(5 + tan(R(135)) * (0 - 2), 7)
assert esit(tan(R(150)), -sqrt(3) / 3)
B10 = kutu(10, 'Eğim ve Açı', 'α: doğrunun x ekseninin pozitif yönüyle yaptığı açı, 0° ≤ α &lt; 180°.',
    formul('m = tan α  (α ≠ 90°)', f"m = {kesir('y₂ − y₁', 'x₂ − x₁')}  (x₁ ≠ x₂)") + G10,
    ornek(1, f"A(1, 2) ve B(4, 2 + 3{k3}) noktalarından geçen doğrunun eğim açısı kaç derecedir?",
          [f"m = {kesir('3' + k3, 3)} = {k3}", f"tan α = {k3}"], 'α = 60°'),
    ornek(2, 'Eğim açısı 135° olan ve (2, 5) noktasından geçen doğru y eksenini hangi noktada keser?',
          ['m = tan 135° = −1', 'y − 5 = −(x − 2), x = 0'], '(0, 7)'),
    hata(f"m = −{kesir(k3, 3)} ise α", '−30°', '180° − 30° = 150°'))


# ---------- yeni düzen: Neden?, Sen dene, sık hata gerekçesi ----------
_s, _c, _t = lambda d: sin(R(d)), lambda d: cos(R(d)), lambda d: tan(R(d))
assert 3 * 180 / 4 == 135 and esit(R(150), 5 * pi / 6) and abs((3 * 30 + 20 * .5) - 20 * 6) == 20
assert esit(6 * pi / 3, 2 * pi) and esit(.5 * 16 * pi / 4, 2 * pi) and max(r / 100 * (10 - r / 100) for r in range(1001)) == 25
assert 750 % 360 == 30 and esit(-7 * pi / 3 + 4 * pi, 5 * pi / 3) and 2026 % 360 == 226
assert 3 / 5 == .6 and esit(cos(__import__('math').atan(5 / 12)), 12 / 13) and 12 ** 2 + 16 ** 2 == 20 ** 2
assert esit(_c(60) + _t(45), 1.5) and esit(_s(30) ** 2 + _c(45) ** 2, .75) and esit(.5 * 36 * _s(60), 9 * sqrt(3))
assert esit((4 / 5) / (3 / 5), 4 / 3) and esit(.25 + (sqrt(3) / 2) ** 2, 1)
assert esit(sqrt(1 - .36), 4 / 5) and esit(tan(pi - __import__('math').asin(5 / 13)), -5 / 12)
assert esit(_s(150), .5) and esit(_c(240), -.5) and esit(_s(180 - 23) + _c(90 + 23) + _c(360 - 23), _c(23))
assert esit(1 - .36, .64) and esit((.25 - 1) / 2, -3 / 8) and esit(_t(45), 1) and esit(_t(60), sqrt(3)) and (1 - 4) / 3 == -1

EK = [
 ('Çemberin çevresi 2πr’dir; yani çembere r uzunluğunda 2π tane yay sığar. Bu yüzden 360° = 2π radyandır.',
  'Radyan dereceden büyük bir birimdir; π radyan 180°’dir.',
  [(f"{kesir('3π', 4)} radyan kaç derecedir?", '135°'),
   ('150° kaç radyandır?', kesir('5π', 6)),
   ('Saat 03.20’de akrep ile yelkovan arasındaki küçük açı kaç derecedir?', '20°')]),
 ('Dilim, dairenin θ/2π’lik parçasıdır; yay da alan da tam daireden bu oranla bulunur.',
  'Formülde θ radyan olmalıdır: 90° = π/2.',
  [('Yarıçapı 6 cm, merkez açısı π/3 olan yayın uzunluğu kaç cm’dir?', '2π'),
   ('Yarıçapı 4 cm, merkez açısı π/4 olan dilimin alanı kaç cm²’dir?', '2π'),
   ('Çevresi 20 cm olan daire diliminin alanı en çok kaç cm² olur?', '25')]),
 ('Bir tam tur dönünce bitim kenarı aynı yere gelir; bu yüzden 360°’nin katları atılabilir.',
  'Esas ölçü negatif olamaz; 360° eklenir.',
  [('750°’nin esas ölçüsü kaç derecedir?', '30°'),
   (f"−{kesir('7π', 3)}’ün esas ölçüsü kaçtır?", kesir('5π', 3)),
   ('2026°’nin esas ölçüsü kaç derecedir?', '226°')]),
 ('Aynı açılı bütün dik üçgenler benzerdir; bu yüzden kenar oranları üçgenin büyüklüğüne değil yalnız açıya bağlıdır.',
  'tan α = 3 ise karşı 3, komşu 1, hipotenüs √10 olur.',
  [('Kenarları 3, 4, 5 olan üçgende en küçük açının sinüsü kaçtır?', kesir(3, 5)),
   (f"α dar açı ve tan α = {kesir(5, 12)} ise cos α kaçtır?", kesir(12, 13)),
   (f"α dar açı, sin α = {kesir(3, 5)} ve hipotenüs 20 cm ise dik üçgenin çevresi kaç cm’dir?", '48')]),
 ('45° değerleri karenin köşegeninden, 30° ve 60° değerleri eşkenar üçgenin yüksekliğinden okunur.',
  'Açılar toplanıp sinüs alınmaz; her değer ayrı bulunup toplanır.',
  [('cos 60° + tan 45° kaçtır?', kesir(3, 2)),
   ('sin² 30° + cos² 45° kaçtır?', kesir(3, 4)),
   ('İki kenarı 6 cm, aralarındaki açı 60° olan üçgenin alanı kaç cm²’dir?', '9' + kok(3))]),
 ('Yarıçap 1 olduğundan dik üçgende hipotenüs 1’dir; komşu kenar cos α, karşı kenar sin α olur.',
  'Apsis (x) kosinüs, ordinat (y) sinüstür.',
  [(f"P({kesir(3, 5)}, {kesir(4, 5)}) noktasını veren α için tan α kaçtır?", kesir(4, 3)),
   ('y = 4 cos x − 1 ifadesinin en büyük değeri kaçtır?', '3'),
   (f"P(−{kesir(1, 2)}, k) birim çember üzerinde ve II. bölgede ise k kaçtır?", kesir(kok(3), 2))]),
 ('cos x noktanın apsisi, sin x ordinatıdır; bölgede koordinatın işareti neyse fonksiyonun işareti de odur.',
  'III. bölgede apsis negatiftir; karekökün negatif değeri alınır.',
  [('cos x &lt; 0 ve sin x &gt; 0 ise x hangi bölgededir?', 'II. bölge'),
   (f"x IV. bölgede ve sin x = −{kesir(3, 5)} ise cos x kaçtır?", kesir(4, 5)),
   (f"x II. bölgede ve sin x = {kesir(5, 13)} ise tan x kaçtır?", '−' + kesir(5, 12))]),
 ('Bu açılar birim çemberde x’in yansımalarıdır; koordinatların büyüklükleri aynı kalır, işaretleri ya da yerleri değişir.',
  '90° + x II. bölgededir; kosinüs orada negatiftir.',
  [('sin 150° kaçtır?', kesir(1, 2)),
   ('cos 240° kaçtır?', '−' + kesir(1, 2)),
   ('sin(180° − x) + cos(90° + x) + cos(360° − x) ifadesinin eşiti nedir?', 'cos x')]),
 ('Birim çemberdeki dik üçgende Pisagor bağıntısı sin²x + cos²x = 1 verir; diğerleri bunu bölerek bulunur.',
  'Kare sinüsün değerine uygulanır, açıya değil.',
  [('sin x = 0,6 ise cos²x kaçtır?', '0,64'),
   (f"sin x ≠ 0 ise {kesir('1 − cos²x', 'sin x')} neye eşittir?", 'sin x'),
   (f"sin x + cos x = {kesir(1, 2)} ise sin x · cos x kaçtır?", '−' + kesir(3, 8))]),
 ('Eğim, dikey değişimin yatay değişime oranıdır; dik üçgende bu tam olarak tan α’dır.',
  'Eğim açısı 0° ile 180° arasındadır; negatif yazılmaz.',
  [('Eğim açısı 45° olan doğrunun eğimi kaçtır?', '1'),
   (f"(0, 0) ve (2, 2{kok(3)}) noktalarından geçen doğrunun eğim açısı kaç derecedir?", '60°'),
   ('A(2, k) ve B(5, 1) noktalarından geçen doğrunun eğim açısı 135° ise k kaçtır?', '4')]),
]
assert len(EK) == 10

# ---------- Sen dene şekilleri ----------
def sk_svg(w, h, *ic):
    return f'<svg class="graf" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{"".join(ic)}</svg>'


def sk_l(x1, y1, x2, y2, renk=LACIVERT, k=1.8, kesik=False):
    ek = ' stroke-dasharray="4 3"' if kesik else ''
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{renk}" stroke-width="{k}"{ek}/>'


def sk_t(x, y, m, renk=LACIVERT, boy=12, hiza='middle'):
    return (f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{hiza}" font-family="DejaVu Sans" font-size="{boy}" '
            f'font-weight="700" fill="{renk}">{m}</text>')


def sk_p(d, renk=MAVI, k=2, dolgu='none'):
    return f'<path d="{d}" fill="{dolgu}" stroke="{renk}" stroke-width="{k}" stroke-linejoin="round"/>'


def sk_nokta(x, y, renk=MAVI):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.2" fill="{renk}"/>'


def sk_uc(x, y, r, a):
    import math
    return x + r * math.cos(math.radians(a)), y - r * math.sin(math.radians(a))


def sk_yay(x, y, r, a, b, renk=TURUNCU, k=1.8):
    p, q = sk_uc(x, y, r, a), sk_uc(x, y, r, b)
    return sk_p(f'M{p[0]:.1f} {p[1]:.1f}A{r} {r} 0 {int(b - a > 180)} 0 {q[0]:.1f} {q[1]:.1f}', renk, k)


def sk_koy(i, j, metin, sekil):
    """i. sayfanın j. Sen dene sorusu: metin solda, şekil sağda; cevap değişmez."""
    cevap = EK[i - 1][2][j - 1][1]
    EK[i - 1][2][j - 1] = ('<span style="display:flex;align-items:center;justify-content:space-between;gap:8px">'
                           f'<span style="flex:1">{metin}</span>{sekil}</span>', cevap)

# saat 03.20
ic = [f'<circle cx="55" cy="55" r="50" fill="none" stroke="{LACIVERT}" stroke-width="2"/>']
for k_ in range(12):
    ic.append(sk_l(*sk_uc(55, 55, 50, 30 * k_), *sk_uc(55, 55, 45, 30 * k_), LACIVERT, 1.4))
for n_, a_ in ((12, 90), (3, 0), (6, 270), (9, 180)):
    x_, y_ = sk_uc(55, 55, 37, a_)
    ic.append(sk_t(x_, y_ + 4, n_, LACIVERT, 11))
ic += [sk_l(55, 55, *sk_uc(55, 55, 25, -10), MAVI, 4), sk_l(55, 55, *sk_uc(55, 55, 40, -30), TURUNCU, 2.2), sk_nokta(55, 55, '#222')]
sk_koy(1, 3, 'Saat 03.20’de akrep ile yelkovan arasındaki küçük açı kaç derecedir?', sk_svg(110, 110, *ic))


def dilim(aci, r_ad, aci_ad, yay_ad):
    o = (12, 90)
    p, q = sk_uc(*o, 80, 0), sk_uc(*o, 80, aci)
    return sk_svg(130, 102, sk_p(f'M{o[0]} {o[1]}L{p[0]:.1f} {p[1]:.1f}A80 80 0 0 0 {q[0]:.1f} {q[1]:.1f}Z', MAVI, 2, '#eef1ff'),
                  sk_yay(*o, 18, 0, aci), sk_t(*sk_uc(*o, 32, aci / 2), aci_ad, TURUNCU), sk_t(50, 101, r_ad),
                  sk_t(*sk_uc(*o, 98, aci / 2), yay_ad, TURUNCU, 14))


sk_koy(2, 1, 'Şekildeki daire diliminde yayın uzunluğu kaç cm’dir?', dilim(60, '6 cm', 'π/3', '?'))
sk_koy(2, 2, 'Şekildeki daire diliminin alanı kaç cm²’dir?', dilim(45, '4 cm', 'π/4', ''))

sk_koy(4, 1, 'Şekildeki dik üçgende sin α kaçtır?', sk_svg(150, 102,
       sk_p('M14 86L118 86L118 8Z', MAVI, 2, '#eef1ff'), sk_p('M108 86V76H118', LACIVERT, 1.2),
       sk_yay(14, 86, 24, 0, 36.9), sk_t(46, 80, 'α', TURUNCU, 13), sk_t(66, 99, '4'), sk_t(129, 52, '3'), sk_t(60, 42, '5')))
sk_koy(4, 3, f"Şekildeki dik üçgende sin α = {kesir(3, 5)} ise üçgenin çevresi kaç cm’dir?", sk_svg(150, 96,
       sk_p('M14 86L126 86L126 2Z', MAVI, 2, '#eef1ff'), sk_p('M116 86V76H126', LACIVERT, 1.2),
       sk_yay(14, 86, 24, 0, 36.9), sk_t(46, 80, 'α', TURUNCU, 13), sk_t(56, 40, '20 cm')))

sk_koy(5, 3, 'Şekildeki üçgenin alanı kaç cm²’dir?', sk_svg(120, 100,
       sk_p('M14 84L100 84L57 9.5Z', MAVI, 2, '#eef1ff'), sk_yay(14, 84, 18, 0, 60), sk_t(43, 75, '60°', TURUNCU),
       sk_t(57, 98, '6 cm'), sk_t(20, 44, '6 cm')))


def birim(px, py, p_ad):
    o = (70, 62)
    x_, y_ = o[0] + 46 * px, o[1] - 46 * py
    return sk_svg(196, 118, '<g transform="translate(23 0)">', f'<circle cx="70" cy="62" r="46" fill="none" stroke="{LACIVERT}" stroke-width="1.5"/>',
                  sk_l(14, 62, 130, 62, '#222', 1), sk_l(70, 116, 70, 8, '#222', 1), sk_t(138, 66, 'x', '#222'), sk_t(79, 12, 'y', '#222'),
                  sk_l(*o, x_, y_, TURUNCU, 2), sk_yay(*o, 14, 0, __import__('math').degrees(__import__('math').atan2(py, px))),
                  sk_t(*sk_uc(70, 62, 24, __import__('math').degrees(__import__('math').atan2(py, px)) / 2), 'α', TURUNCU),
                  sk_nokta(x_, y_), sk_t(x_ + (8 if px > 0 else -6), y_ - 6, p_ad, MAVI, 11, 'start' if px > 0 else 'end'),
                  sk_t(122, 75, '1', '#222', 10), '</g>')


sk_koy(6, 1, 'Birim çemberdeki P noktasını veren α için tan α kaçtır?', birim(.6, .8, 'P(3/5, 4/5)'))
sk_koy(6, 3, 'Şekildeki P noktası birim çember üzerindedir. k kaçtır?', birim(-.5, sqrt(3) / 2, 'P(−1/2, k)'))

g = Graf(-1, 3.4, -.8, 4.4, 30, 20, pay=13)
g.parca((-.4, -.4 * sqrt(3)), (2.4, 2.4 * sqrt(3)))
g.nokta(2, 2 * sqrt(3))
g.yazi(2, 2 * sqrt(3), '(2, 2√3)', MAVI, 11, 'end', dx=-7, dy=-2)
sk_koy(10, 2, 'Şekildeki doğru orijinden geçiyor. Eğim açısı kaç derecedir?', g.svg())
g = Graf(-.8, 7.4, -.8, 5.4, 18, 18, pay=13)
g.parca((.6, 5.4), (6.4, -.4))
g.nokta(2, 4); g.nokta(5, 1)
g.yazi(2, 4, 'A(2, k)', MAVI, 11, 'start', dx=6, dy=-2); g.yazi(5, 1, 'B(5, 1)', MAVI, 11, 'start', dx=6, dy=-2)
sk_koy(10, 3, 'Şekildeki AB doğrusunun eğim açısı 135°’dir. k kaçtır?', g.svg())

KONU = 'Trigonometri 1: Temel Kavramlar'
yaz_ozet(D, PID, KONU,
    ['Açı ölçüleri', 'Yay ve dilim', 'Esas ölçü', 'Dik üçgen', 'Özel açılar', 'Birim çember', 'İşaretler',
     'İndirgeme', 'Özdeşlikler', 'Eğim'],
    [sayfa(b, e) for b, e in zip([B1, B2, B3, B4, B5, B6, B7, B8, B9, B10], EK)], sinav='AYT')

# uzun konu adı başlık kutusuna sığsın: eski özetin başlık biçimi korunur
_yol = os.path.join(D, 'konu-ozeti.html')
_h = open(_yol, encoding='utf-8').read()
_eski = f'<br>{KONU} – Konu Özeti</h1>'
assert _eski in _h
open(_yol, 'w', encoding='utf-8').write(_h.replace(_eski, '<br>' + '<span style="font-size:16.5px">Trigonometri 1: Temel Kavramlar – Konu Özeti</span>' + '</h1>'))
