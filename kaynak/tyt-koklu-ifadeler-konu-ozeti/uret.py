"""TYT Köklü İfadeler konu özeti (yeni düzen: sayfa başına bir konu). Kullanım: python3 uret.py -> konu-ozeti.html"""
import os, sys, math
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.dont_write_bytecode = True
from ayt_ozet import *

PID = 'tyt-koklu-ifadeler-konu-ozeti'
r = math.sqrt
cb = lambda x: math.copysign(abs(x) ** (1 / 3), x)
es = lambda a, b: abs(a - b) < 1e-9
R = kok


def F(*f):
    return formul(*[f'<span>{x}</span>' for x in f])


# ---------- SVG yardımcıları ----------
def svg(w, h, *g):
    return f'<svg class="graf" viewBox="0 0 {w} {h}" width="{w}" height="{h}">' + ''.join(g) + '</svg>'


def yz(x, y, m, renk=LACIVERT, boy=14, hiza='middle'):
    return (f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{hiza}" font-family="DejaVu Sans" font-size="{boy}" '
            f'font-weight="700" fill="{renk}">{m}</text>')


def dk(x, y, w, h, dolgu='#eef1ff', cz=MAVI, k=1.8, rx=0):
    return (f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{dolgu}" '
            f'stroke="{cz}" stroke-width="{k}"/>')


def cz(a, b, c, d, renk=MAVI, k=1.8, kesik=False):
    ek = ' stroke-dasharray="5 3"' if kesik else ''
    return f'<line x1="{a:.1f}" y1="{b:.1f}" x2="{c:.1f}" y2="{d:.1f}" stroke="{renk}" stroke-width="{k}"{ek}/>'


def yol(d, dolgu='none', renk=MAVI, k=1.8):
    return f'<path d="{d}" fill="{dolgu}" stroke="{renk}" stroke-width="{k}"/>'


def ok(a, y, b):
    return cz(a, y, b - 6, y, GRI, 1.8) + yol(f'M{b} {y}l-8 -4.5v9z', GRI, GRI, 0)



# ===== yeni düzen: sayfa başına bir konu (kaynak/DEVIR-OZET-YENILEME.md) =====
import sys, itertools
from fractions import Fraction as Q
sys.path.insert(0, os.path.join(D, '..', 'ortak')); sys.dont_write_bytecode = True
import ayt_ozet as _AY
import ozet_yeni as YN
RENK = {'#0f5c3a': '#0b1a7a', '#1b8a5a': '#1e3fd8', '#8fd0ae': '#aebcf5', '#edf8f2': '#eef1ff', '#d4efe1': '#dfe5ff',
        '#cdebdc': '#dfe5ff', '#cfd8d3': '#d5d9ea', '#9cc7b3': '#a9b5e8', '#12894f': '#1e3fd8'}
def boya(s):
    for a, b in RENK.items():
        s = s.replace(a, b)
    return s.replace('<b style="color:#1e3fd8">✓', '<b style="color:#12894f">✓')
KUTU = {}
def ornek(no, soru, cozum, cevap):
    return (f'<div class="h"><b class="et">Örnek {no}</b><p>{soru}</p><div class="y">'
            + ''.join(f'<div>{c}</div>' for c in cozum) + f'<div class="cv">{cevap}</div></div></div>')
def hata(durum, yanlis, dogru):
    return (durum, yanlis, dogru)
def _kaydet(no, ad, kural, ust, o1, o2, h):
    KUTU[no] = (ad, kural, ust, o1, o2, h)
    return ''

RENK.clear()
def kutu(no, ad, kural, ust, o1, o2, h):
    return _kaydet(no, ad, kural, ust, o1, o2, h)
# ================= 1. Tanım =================
g = Graf(-4.6, 4.6, -.7, 5.3, 27, 16)
g.egri(lambda x: -x, -4.2, 0); g.egri(lambda x: x, 0, 4.2, TURUNCU)
g.cizgi_px(g.X(-3), g.Y(3), g.X(3), g.Y(3), GRI, 1, True)
for x in (-3, 3):
    g.kilavuz(x, 3); g.isaret_x(x); g.nokta(x, 3, MAVI if x < 0 else TURUNCU)
g.yazi(0, 3, '3', '#222', 12, 'start', dx=7, dy=-5)
g.yazi(-.3, 4.7, 'y = √(x²) = |x|', LACIVERT, 12, 'end')
G1 = g.svg()
assert [x for x in range(-50, 51) if x - 2 >= 0 and 9 - x >= 0] == list(range(2, 10))
assert all(es(r(x * x) - cb(x ** 3), -2 * x) for x in (-1, -4, -9.5))
B1 = kutu(1, 'Kökün Tanımı', f'{R("a")} = b demek b² = a demektir (a ≥ 0, b ≥ 0): karekök negatif çıkmaz.',
    yandan((f"{R('a²')} = |a|", f"{R('a³', 3)} = a", 'Çift derece: kök içi ≥ 0', 'Tek derece: her gerçek sayı'), G1),
    ornek(1, f"{R('x − 2')} + {R('9 − x')} gerçek sayı ise x kaç farklı tam sayı değeri alır?",
          ['x − 2 ≥ 0 ve 9 − x ≥ 0', '2 ≤ x ≤ 9'], '8'),
    ornek(2, f"x &lt; 0 ise {R('x²')} − {R('x³', 3)} ifadesinin eşiti nedir?",
          [f"{R('x²')} = −x, {R('x³', 3)} = x", '−x − x'], '−2x'),
    hata(R('(−7)²'), '−7', '|−7| = 7'))

# ================= 2. Kök dışına çıkarma =================
s = 19  # 1 birim = 19 px, kenar √2
a = r(2) * s
g = []
for i in range(3):
    for j in range(3):
        g.append(dk(40 + i * a, 8 + j * a, a, a, '#eef1ff' if (i + j) % 2 else '#dfe5ff'))
        g.append(yz(40 + i * a + a / 2, 8 + j * a + a / 2 + 5, '2'))
W = 3 * a
g += [cz(40, W + 16, 40 + W, W + 16, TURUNCU, 2), cz(40, W + 11, 40, W + 21, TURUNCU), cz(40 + W, W + 11, 40 + W, W + 21, TURUNCU),
      yz(40 + W / 2, W + 36, '√18 = 3√2', TURUNCU)]
for i in range(1, 3):
    g.append(cz(40 + i * a, W + 12, 40 + i * a, W + 20, TURUNCU))
g.append(yz(40 + W + 14, 8 + a / 2 + 5, 'küçük kare:', GRI, 12, 'start'))
g.append(yz(40 + W + 14, 8 + a / 2 + 23, 'alan 2, kenar √2', GRI, 12, 'start'))
g.append(yz(40 + W + 14, 8 + 2 * a + 5, 'büyük kare:', LACIVERT, 12, 'start'))
g.append(yz(40 + W + 14, 8 + 2 * a + 23, 'alan 9 · 2 = 18', LACIVERT, 12, 'start'))
G2 = svg(340, round(W + 44), *g)
assert es(r(18), 3 * r(2))
assert sum(1 for a in range(1, 100) for b in range(1, 100) if es(a * r(b), r(72))) == 4
assert es(r(200), r(2) ** 3 * r(5) ** 2)
B2 = kutu(2, 'Kök Dışına Çıkarma', 'Tam kare çarpan dışarı çıkar; katsayı (≥ 0) içeri karesiyle girer.',
    F(f"{R('a²·b')} = a{R('b')} &nbsp;(a ≥ 0, b ≥ 0)", f"{R('a³·b', 3)} = a&#8201;{R('b', 3)}") + G2,
    ornek(1, f"{R('72')} = a{R('b')} (a, b pozitif tam sayı) ise kaç farklı (a, b) ikilisi vardır?",
          ['72 = a²·b: a = 1, 2, 3, 6'], '4'),
    ornek(2, f"a = {R('2')}, b = {R('5')} ise {R('200')} sayısı a, b türünden nedir?",
          [f"{R('200')} = 2 · 5 · {R('2')} = a²·b²·a"], 'a³b²'),
    hata(f"3{R('7')}", R('21'), R('63')))

# ================= 3. Toplama – çıkarma =================
u = r(2) * 34
g = []
for i in range(5):
    renk = ('#dfe5ff', MAVI) if i < 2 else ('#fdebd8', TURUNCU)
    g.append(dk(20 + i * u, 26, u, 34, renk[0], renk[1]))
    g.append(yz(20 + i * u + u / 2, 48, '√2'))
g += [yz(20 + u, 17, '√8 = 2√2', MAVI), yz(20 + 3.5 * u, 17, '√18 = 3√2', TURUNCU),
      cz(20, 72, 20 + 5 * u, 72, LACIVERT, 2), cz(20, 66, 20, 78, LACIVERT), cz(20 + 5 * u, 66, 20 + 5 * u, 78, LACIVERT),
      yz(20 + 2.5 * u, 93, '√50 = 5√2')]
G3 = svg(round(40 + 5 * u), 102, *g)
assert es(r(8) + r(18), r(50))
assert [x for x in range(0, 500) if es(r(x) + r(4 * x) + r(9 * x), 12)] == [4]
assert len([n for n in range(1, 100) if es((r(n) + r(12)) / r(3), round((r(n) + r(12)) / r(3)))]) == 5
B3 = kutu(3, 'Toplama ve Çıkarma', 'Yalnız kök derecesi ve kök içi aynı olan terimlerin katsayıları toplanır.',
    F(f"x{R('a')} ± y{R('a')} = (x ± y){R('a')} &nbsp;(a ≥ 0)") + G3,
    ornek(1, f"{R('x')} + {R('4x')} + {R('9x')} = 12 ise x kaçtır?",
          [f"(1 + 2 + 3){R('x')} = 12", f"{R('x')} = 2"], 'x = 4'),
    ornek(2, f"100’den küçük kaç n pozitif tam sayısı için <span style='white-space:nowrap'>{R('n')} + {R('12')} = k{R('3')}</span> (k tam sayı) olur?",
          [f"n = 3m²: 3, 12, 27, 48, 75"], '5'),
    hata(f"{R('36')} + {R('64')}", f"{R('100')} = 10", '6 + 8 = 14'))

# ================= 4. Çarpma – bölme =================
s = 46
h, w1, w2 = r(3) * s, r(12) * s, r(3) * s
x0, y0 = 62, 28
g = [dk(x0, y0, w1, h), dk(x0 + w1, y0, w2, h, '#fdebd8', TURUNCU),
     yz(x0 + w1 / 2, 19, '√12', MAVI), yz(x0 + w1 + w2 / 2, 19, '√3', TURUNCU),
     yz(x0 - 10, y0 + h / 2 + 5, '√3', LACIVERT, 14, 'end'),
     yz(x0 + w1 / 2, y0 + h / 2 + 5, 'alan √36 = 6'), yz(x0 + w1 + w2 / 2, y0 + h / 2 + 5, 'alan 3')]
G4 = svg(round(x0 + w1 + w2 + 30), round(y0 + h + 8), *g)
assert es(r(3) * (r(12) + r(3)), 9)
assert es((r(45) - r(20)) * r(5), 5) and es(r(2 + 7 / 9), 5 / 3)
B4 = kutu(4, 'Çarpma ve Bölme', 'Dereceleri aynı kökler tek kök altında çarpılır ve bölünür.',
    F(f"{R('a')} · {R('b')} = {R('a·b')} &nbsp;(a, b ≥ 0)", f"{kesir(R('a'), R('b'))} = {R('a/b')} &nbsp;(a ≥ 0, b &gt; 0)")
    + G4 + f"<span>{R('3')} · ({R('12')} + {R('3')}) = 6 + 3 = 9</span>",
    ornek(1, f"({R('45')} − {R('20')}) · {R('5')} kaçtır?",
          [f"(3{R('5')} − 2{R('5')}) · {R('5')}", f"{R('5')} · {R('5')}"], '5'),
    ornek(2, f"x = 2 + {kesir(7, 9)} ise {R('x')} kaçtır?",
          [f"x = {kesir(25, 9)}, {R('x')} = {kesir(R('25'), R('9'))}"], kesir(5, 3)),
    hata(f"2{R('3')} · 4{R('3')}", f"8{R('3')}", '8 · 3 = 24'))

# ================= 5. Eşlenik =================
s = 50
A, b = r(7) * s, r(2) * s
x0, y0 = 40, 22
L = yol(f'M{x0} {y0}H{x0+A-b:.1f}V{y0+b:.1f}H{x0+A:.1f}V{y0+A:.1f}H{x0}Z', '#eef1ff')
x1 = x0 + A + 62
g = [L, dk(x0 + A - b, y0, b, b, 'none', GRI, 1.2).replace('fill="none"', 'fill="none" stroke-dasharray="4 3"'),
     yz(x0 + A - b / 2, y0 + b / 2 + 5, '2', GRI), yz(x0 + A / 2, y0 + A + 18, '√7'),
     yz(x0 - 8, y0 + A / 2 + 5, '√7', LACIVERT, 14, 'end'), yz(x0 + A / 2, y0 + A * .7, 'alan 7 − 2 = 5'),
     ok(x0 + A + 14, y0 + A / 2, x1 - 14)]
wd, ht = (r(7) + r(2)) * s, (r(7) - r(2)) * s
yy = y0 + A / 2 - ht / 2
g += [dk(x1 + 8, yy, wd, ht, '#fdebd8', TURUNCU), yz(x1 + 8 + wd / 2, yy + ht / 2 + 5, 'alan 5'),
      yz(x1 + 8 + wd / 2, yy - 9, '√7 + √2', TURUNCU), yz(x1 + 8 + wd / 2, yy + ht + 19, '√7 − √2', TURUNCU)]
G5 = svg(round(x1 + 8 + wd + 6), round(y0 + A + 26), *g)
assert es((r(7) - r(2)) * (r(7) + r(2)), 5)
assert es((r(5) + 2) - 1 / (r(5) + 2), 4)
assert es(1 / (r(3) + 1) + 1 / (r(3) - 1), r(3))
B5 = kutu(5, 'Paydayı Rasyonel Yapma', 'Payı ve paydayı paydanın eşleniğiyle çarp: aradaki işaret değişir, kökler gider.',
    F(f"({R('a')} − {R('b')})({R('a')} + {R('b')}) = a − b &nbsp;(a, b ≥ 0)", f"{kesir('c', R('a'))} = {kesir('c' + R('a'), 'a')} &nbsp;(a &gt; 0)") + G5,
    ornek(1, f"x = {R('5')} + 2 ise x − {kesir(1, 'x')} kaçtır?",
          [f"{kesir(1, 'x')} = {R('5')} − 2", f"({R('5')} + 2) − ({R('5')} − 2)"], '4'),
    ornek(2, f"{kesir(1, R('3') + ' + 1')} + {kesir(1, R('3') + ' − 1')} kaçtır?",
          [f"{kesir(R('3') + ' − 1', 2)} + {kesir(R('3') + ' + 1', 2)}"], R('3')),
    hata(f"{R('7')} + 2 ifadesinin eşleniği", f"−{R('7')} − 2", f"{R('7')} − 2"))

# ================= 6. Tam kare kök =================
s = 52
p, q = r(5) * s, r(2) * s
x0, y0 = 46, 24
g = [dk(x0, y0, p, p), dk(x0 + p, y0, q, p, '#fdebd8', TURUNCU), dk(x0, y0 + p, p, q, '#fdebd8', TURUNCU),
     dk(x0 + p, y0 + p, q, q, '#dfe5ff'),
     yz(x0 + p / 2, y0 + p / 2 + 5, 'a'), yz(x0 + p + q / 2, y0 + p / 2 + 5, '√(ab)'),
     yz(x0 + p / 2, y0 + p + q / 2 + 5, '√(ab)'), yz(x0 + p + q / 2, y0 + p + q / 2 + 5, 'b'),
     yz(x0 + p / 2, 16, '√a'), yz(x0 + p + q / 2, 16, '√b'),
     yz(x0 - 9, y0 + p / 2 + 5, '√a', LACIVERT, 14, 'end'), yz(x0 - 9, y0 + p + q / 2 + 5, '√b', LACIVERT, 14, 'end')]
G6 = svg(round(x0 + p + q + 12), round(y0 + p + q + 6), *g)
assert es(r(6 + 2 * r(5)) - r(6 - 2 * r(5)), 2)
assert es(r(7 + 4 * r(3)) * (2 - r(3)), 1)
B6 = kutu(6, 'İç İçe Tam Kare', f"{R('x ± 2' + R('y'))} için toplamı x, çarpımı y olan iki sayı bul; içteki kökün önü 2 olmalı.",
    yandan((f"{R('a + b + 2' + R('ab'))} = {R('a')} + {R('b')}",
            f"{R('a + b − 2' + R('ab'))} = {R('a')} − {R('b')}", 'a &gt; b &gt; 0'), G6),
    ornek(1, f"{R('6 + 2' + R('5'))} − {R('6 − 2' + R('5'))} kaçtır?",
          [f"({R('5')} + 1) − ({R('5')} − 1)"], '2'),
    ornek(2, f"{R('7 + 4' + R('3'))} · (2 − {R('3')}) kaçtır?",
          [f"{R('7 + 2' + R('12'))} = 2 + {R('3')}", f"(2 + {R('3')})(2 − {R('3')}) = 4 − 3"], '1'),
    hata(R('7 − 2' + R('10')), f"{R('2')} − {R('5')}", f"{R('5')} − {R('2')}"))

# ================= 7. Sıralama =================
def X(v): return 30 + (v - 3) * 150
g = [cz(14, 62, X(7) + 26, 62, '#222', 1.4), yol(f'M{X(7)+32} 62l-8 -4v8z', '#222', '#222', 0)]
for n in range(3, 8):
    g += [cz(X(n), 56, X(n), 68, '#222', 1.4), yz(X(n), 85, str(n), '#222'), yz(X(n), 104, f'√{n*n}', GRI, 13)]
for v, ad, renk in ((r(12), '√12', MAVI), (r(27), '√27', TURUNCU), (r(40), '√40', MAVI)):
    g += [cz(X(v), 34, X(v), 62, renk, 1.4, True), f'<circle cx="{X(v):.1f}" cy="62" r="4.5" fill="{renk}"/>', yz(X(v), 25, ad, renk)]
G7 = svg(668, 112, *g)
assert len([n for n in range(1, 200) if 6 < r(n) < 7]) == 12
assert all(x * x < x < r(x) for x in (i / 1000 for i in range(1, 1000)))
B7 = kutu(7, 'Sıralama ve Yaklaşık Değer', 'Katsayıları kök içine al; aynı derecede kök içi büyük olan büyüktür.',
    F(f"0 ≤ a &lt; b ⇔ {R('a')} &lt; {R('b')}") + G7,
    ornek(1, f"6 &lt; {R('n')} &lt; 7 koşulunu sağlayan kaç n tam sayısı vardır?",
          ['36 &lt; n &lt; 49', 'n = 37, 38, …, 48'], '12'),
    ornek(2, f"0 &lt; x &lt; 1 ise x, x² ve {R('x')} sayılarını küçükten büyüğe sırala.",
          [f"x = {kesir(1, 4)}: x² = {kesir(1, 16)}, {R('x')} = {kesir(1, 2)}"], f"x² &lt; x &lt; {R('x')}"),
    hata(f"2{R('6')} ile 3{R('3')}", f"6 &gt; 3, o hâlde 2{R('6')} büyük", f"{R('24')} &lt; {R('27')}"))

# ================= 8. İç içe kök ve denklem =================
g = [dk(10, 8, 470, 104, '#eef1ff', MAVI, 1.8, 12), dk(150, 24, 316, 72, '#dfe5ff', MAVI, 1.8, 10),
     dk(300, 40, 150, 40, '#fdebd8', TURUNCU, 1.8, 8),
     yz(80, 65, '3) √4 = 2'), yz(225, 65, '2) √16 = 4'), yz(375, 65, '1) √256 = 16', TURUNCU)]
g.append(yz(490 + 10, 65, '√√√256 = 2', LACIVERT, 14, 'start'))
G8 = svg(610, 120, *g)
assert es(r(r(r(256))), 2)
assert [x for x in range(1, 500) if es(r(2 + r(x - 1)), 3)] == [50]
assert [x + y / 2 for x in range(3, 60) for y in range(8, 120) if es(r(x - 3) + r(y - 8), 0)] == [7]
B8 = kutu(8, 'İç İçe Kök ve Denklem', 'İçten dışa sadeleştir; denklemde dıştaki kökten başlayıp kuvvet al.',
    F(f"{R('A')} = k ⇒ A = k² &nbsp;(k ≥ 0)", f"{R('A', 3)} = k ⇒ A = k³") + G8,
    ornek(1, f"{R('2 + ' + R('x − 1'))} = 3 ise x kaçtır?",
          [f"2 + {R('x − 1')} = 9, {R('x − 1')} = 7", 'x − 1 = 49'], 'x = 50'),
    ornek(2, f"x, y gerçek sayı ve {R('x − 3')} + {R('2y − 8')} = 0 ise x + y kaçtır?",
          ['İki kök de ≥ 0, ikisi de 0 olur.', 'x = 3, y = 4'], '7'),
    hata(f"{R('x + 6')} = −2", 'x + 6 = 4, x = −2', 'Çözüm yok'))

# ================= 9. Rasyonel üs =================
# kök çizgisi üsse değmesin
us = lambda m: f'<span style="display:inline-block;padding-top:5px">a<sup>{m}</sup></span>'
g = [dk(14, 24, 96, 46, rx=8), yz(62, 53, '8', boy=18), ok(120, 47, 236), yz(176, 36, '3. kök', GRI, 13),
     dk(246, 24, 96, 46, rx=8), yz(294, 53, '2', boy=18), ok(352, 47, 468), yz(408, 36, '4. kuvvet', GRI, 13),
     dk(478, 24, 96, 46, '#fdebd8', TURUNCU, 1.8, 8), yz(526, 53, '16', boy=18),
     yz(294, 92, '(∛8)⁴ = 16', TURUNCU)]
G9 = svg(590, 100, *g)
assert es(8 ** (4 / 3), 16)
assert es(25 ** .25 * r(5), 5) and es(.008 ** (-1 / 3), 5)
B9 = kutu(9, 'Rasyonel Üs', 'Üssün paydası kökün derecesi, payı kuvvet olur (a &gt; 0; m tam, n ≥ 2 ve k pozitif tam sayı).',
    F(f"a<sup>m/n</sup> = {R(us('m'), 'n')}", f"{R(us('m'), 'n')} = {R(us('m·k'), 'n·k')}") + G9,
    ornek(1, f"{R('25', 4)} · {R('5')} kaçtır?",
          [f"{R('25', 4)} = {R('5²', 4)} = {R('5')}", f"{R('5')} · {R('5')}"], '5'),
    ornek(2, '(0,008)<sup>−1/3</sup> kaçtır?',
          ['0,008 = (0,2)³', '(0,2)<sup>−1</sup>'], '5'),
    hata('9<sup>3/2</sup>', f"9 · {kesir(3, 2)}", f"({R('9')})³ = 27"))

# ================= 10. Geometri =================
s = 84
O = (196, 190)
P = [(1.0, 0.0)]
for n in range(1, 4):
    x, y = P[-1]; d = r(x * x + y * y)
    P.append((x - y / d, y + x / d))
assert all(es(x * x + y * y, i + 1) for i, (x, y) in enumerate(P))
Q = [(O[0] + x * s, O[1] - y * s) for x, y in P]
g = []
for i in range(3):
    g.append(yol(f'M{O[0]} {O[1]}L{Q[i][0]:.1f} {Q[i][1]:.1f}L{Q[i+1][0]:.1f} {Q[i+1][1]:.1f}Z', ('#eef1ff', '#dfe5ff', '#fdebd8')[i]))
for i in range(3):
    (ax, ay), (bx_, by_) = Q[i], Q[i+1]
    u1 = ((O[0] - ax) / math.hypot(O[0] - ax, O[1] - ay), (O[1] - ay) / math.hypot(O[0] - ax, O[1] - ay))
    u2 = ((bx_ - ax) / s, (by_ - ay) / s)
    g.append(yol(f'M{ax+9*u1[0]:.1f} {ay+9*u1[1]:.1f}l{9*u2[0]:.1f} {9*u2[1]:.1f}l{-9*u1[0]:.1f} {-9*u1[1]:.1f}', k=1.2))
g.append(yz((O[0] + Q[0][0]) / 2, O[1] + 18, '1', GRI))
for i in range(3):
    mx, my = (Q[i][0] + Q[i+1][0]) / 2, (Q[i][1] + Q[i+1][1]) / 2
    ax, ay = Q[i+1][0] - Q[i][0], Q[i+1][1] - Q[i][1]
    g.append(yz(mx + ay / s * 13, my - ax / s * 13 + 5, '1', GRI))
for i, ad in enumerate(('√2', '√3', '√4 = 2')):
    x, y = Q[i + 1]
    ux, uy = (x - O[0]), (y - O[1]); L_ = math.hypot(ux, uy)
    lx, ly = x + ux / L_ * 9, y + uy / L_ * 9
    g.append(yz(lx, ly - 2, ad, TURUNCU, 14, 'start' if ux > 20 else ('end' if ux < -20 else 'middle')))
top = min(y for _, y in Q) - 24
sol_ = min(min(x for x, _ in Q) - 60, O[0] - 10)
G10 = (f'<svg class="graf" viewBox="{sol_:.0f} {top:.0f} {Q[0][0]+40-sol_:.0f} {O[1]+24-top:.0f}" '
       f'width="{Q[0][0]+40-sol_:.0f}" height="{O[1]+24-top:.0f}">' + ''.join(g) + '</svg>')
assert [a for a in range(1, 100) if es(r(a * a - (a / 2) ** 2), r(27))] == [6]
a_ = r(72 / 6)
assert es(6 * a_ ** 2, 72) and es(a_ ** 3, 24 * r(3))
B10 = kutu(10, 'Geometride Kökler', 'Pisagor ve alan bağıntılarında uzunluk karekökle bulunur (uzunluk &gt; 0).',
    yandan((f"Hipotenüs = {R('a² + b²')}", f"Kare köşegeni = a{R('2')}", f"Alanı A olan kare: kenar {R('A')}",
            f"Küpün köşegeni = a{R('3')}",
            f"Eşkenar yükseklik = {kesir('a' + R('3'), 2)}"), G10),
    ornek(1, f"Yüksekliği {R('27')} cm olan eşkenar üçgenin çevresi kaç cm’dir?",
          [f"{kesir('a' + R('3'), 2)} = 3{R('3')}, a = 6"], '18'),
    ornek(2, 'Yüzey alanı 72 cm² olan küpün hacmi kaç cm³’tür?',
          [f"6a² = 72, a = 2{R('3')}", f"a³ = (2{R('3')})³"], f"24{R('3')}"),
    hata('Dik kenarlar 5 ve 12', 'hipotenüs 5 + 12 = 17', f"{R('25 + 144')} = 13"))


if 8 not in KUTU:
    d = B8[B8.index('<div class="dort">'):]
    while d.count('</div>') > d.count('<div'):
        d = d[:d.rfind('</div>')]
    KUTU[8] = ('Sık Tuzaklar', 'Bu dört tuzağa sınavda çok düşülür; ✗ yanlış, ✓ doğru.', d, '', '', None)
def sayfa(n, neden, dene, nedeni='', on=''):
    ad, kural, ust, o1, o2, h = KUTU[n]
    alt = YN.denemeler(*dene)
    if h:
        alt += YN.sik_hata(h[0], nedeni, h[1], h[2])
    return _AY.kutu(n, ad, kural, on + boya(ust) + YN.neden(neden), boya(o1), boya(o2), alt)

# ---------- cevap denetimi (Sen dene) ----------

from math import sqrt as k, isclose as es
assert es(k(9)-2, 1) and all(es(abs(x-2)+abs(x-6), 4) for x in (2.5,4,5.5))
assert es(4*k(3), k(48)) and es(5*k(3), k(75)) and es(6*k(5), k(180))
assert es(2*(k(12)+k(27)), 10*k(3)) and es(k(50)-k(18)+k(8), 4*k(2)) and es(k(27)+k(48), k(147))
assert es(k(6)*k(24), 12) and es(k(98)/k(2), 7) and es((k(20)+k(45))/k(5), 5)
assert es(6/k(3), 2*k(3)) and es(4/(k(5)-1), k(5)+1) and es(3+2*k(2)+1/(3+2*k(2)), 6)
assert es(k(3+2*k(2)), k(2)+1) and es(k(8-2*k(15)), k(5)-k(3)) and es(k(9+4*k(5))-k(5), 2)
assert 7 < k(50) < 8 and 4 < 3*k(2) < 2*k(5) and sum(1 for n in range(50) if k(10) < n < k(150)) == 9
assert k(9+7) == 4 and es((2*14-1)**(1/3), 3) and es(k(13+k(7+k(4))), 4)
assert es(16**.75, 8) and es(27**(2/3)+2, 11) and es(2**(2.5/3), 32**(1/6))
assert es(k(7+9), 4) and es((10/k(2))**2, 50) and es(4*k(3), k(48))


EKCSS = """<style>.ust-k svg{display:block;margin:0 auto;max-width:100%}.ust-k .ip{margin:0 8px;text-align:center;font-size:13px;line-height:19px;background:var(--mz1);border-radius:6px;padding:4px 10px}.ust-k .tb{margin:0 auto}.ust-k .tb td,.ust-k .tb th{border-color:var(--kenar);height:23px;padding:1px 14px;font-size:13px}.ust-k .tb td:last-child{font-weight:700;color:var(--lacivert)}.dort{display:grid;grid-template-columns:1fr 1fr;align-self:stretch}.tz{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:4px;text-align:center;padding:8px 10px;font-size:13px}.tz:nth-child(odd){border-right:1px solid var(--kenar)}.tz:nth-child(n+3){border-top:1px solid var(--kenar)}.tz p{margin:0;line-height:18px}.tz .s{font-weight:700}.tz .nd{color:#4a5280;font-size:11.5px}.tz svg{margin:0}.baslik-kutusu h1{font-size:18px;line-height:25px}.baslik-kutusu .alt{font-size:11px;line-height:15px}</style>"""

S = [
sayfa(1, 'Karekök, alanı verilen karenin kenarını sorar; kenar negatif olamaz.',
  [('√(x − 5) gerçek sayı ise x en az kaçtır?', '5'), ('√((−3)²) + ∛(−8) işleminin sonucu kaçtır?', '1'), ('2 &lt; x &lt; 6 ise √((x − 2)²) + √((x − 6)²) kaçtır?', '4')],
  'Karekök içindeki karenin sonucu mutlak değerdir.'),
sayfa(2, '√(a² · b) = √(a²) · √b olur; tam kare çarpan kökten kurtulur.',
  [('Şekildeki karenin bir kenarı kaç cm’dir?<svg width="180" height="74" viewBox="0 0 180 74" style="display:block;margin:3px auto 1px;font-family:inherit"><rect x="55" y="4" width="64" height="64" rx="0" fill="#e9edfb" stroke="#1e3fd8" stroke-width="1.4"/><text x="87" y="41" text-anchor="middle" font-size="13" font-weight="700" fill="#0c1a6b">48 cm²</text><text x="130" y="41" text-anchor="start" font-size="13" font-weight="700" fill="#d96a0b">? cm</text></svg>', '4√3'), ('√75 = a√3 ise a kaçtır?', '5'), ('a, b pozitif tam sayı, √180 = a√b ve b en küçük ise a + b kaçtır?', '11')],
  'Katsayı içeri karesiyle girer: 3² · 7.'),
sayfa(3, '√2’leri eş nesneler gibi say: 3 tane √2 ile 2 tane √2, 5 tane √2 eder.',
  [('Şekildeki dikdörtgenin çevresi kaç cm’dir?<svg width="270" height="78" viewBox="0 0 270 78" style="display:block;margin:3px auto 1px;font-family:inherit"><rect x="75" y="6" width="140" height="48" rx="0" fill="#e9edfb" stroke="#1e3fd8" stroke-width="1.4"/><text x="145" y="72" text-anchor="middle" font-size="13" font-weight="700" fill="#0c1a6b">√27 cm</text><text x="66" y="35" text-anchor="end" font-size="13" font-weight="700" fill="#0c1a6b">√12 cm</text></svg>', '10√3'), ('√50 − √18 + √8 işleminin sonucu kaçtır?', '4√2'), ('√27 + √48 = √x ise x kaçtır?', '147')],
  'Önce kökler ayrı ayrı alınır, sonra toplanır.'),
sayfa(4, '√a · √b çarpımının karesi a · b’dir; çarpım negatif olmadığı için √(a · b)’ye eşittir.',
  [('√6 · √24 işleminin sonucu kaçtır?', '12'), ('√98 : √2 işleminin sonucu kaçtır?', '7'), ('(√20 + √45) : √5 işleminin sonucu kaçtır?', '5')],
  'Katsayılar kendi aralarında, kök içleri kendi aralarında çarpılır.'),
sayfa(5, 'Eşlenikle çarpınca iki kare farkı oluşur; kareler kökü yok eder.',
  [('6/√3 ifadesinin eşiti nedir?', '2√3'), ('4/(√5 − 1) ifadesinin eşiti nedir?', '√5 + 1'), ('x = 3 + 2√2 ise x + 1/x kaçtır?', '6')],
  'Eşlenikte yalnız aradaki işaret değişir.'),
sayfa(6, '(√a + √b)² = a + b + 2√(ab) olur; içteki ifadeyi bu açılıma benzetirsin.',
  [('√(3 + 2√2) ifadesinin eşiti nedir?', '√2 + 1'), ('√(8 − 2√15) ifadesinin eşiti nedir?', '√5 − √3'), ('√(9 + 4√5) − √5 işleminin sonucu kaçtır?', '2')],
  'Karekök negatif olamaz; büyük kök önce yazılır.'),
sayfa(7, 'Negatif olmayan sayılarda büyük sayının karekökü de büyüktür; kareleri karşılaştırmak yeter.',
  [('√50 hangi iki ardışık tam sayı arasındadır?', '7 ile 8'), ('a = 3√2, b = 2√5, c = 4 sayılarını küçükten büyüğe sırala.', 'c &lt; a &lt; b'), ('√10 &lt; n &lt; √150 koşulunu sağlayan kaç n tam sayısı vardır?', '9')],
  'Karşılaştırmadan önce katsayıyı kök içine al.'),
sayfa(8, 'Kare almak en dıştaki kökü kaldırır; böylece her adımda bir kök açılır.',
  [('√(x + 7) = 4 ise x kaçtır?', '9'), ('∛(2x − 1) = 3 ise x kaçtır?', '14'), ('√(13 + √(7 + √4)) işleminin sonucu kaçtır?', '4')],
  'Karekök negatif bir sayıya eşit olamaz.'),
sayfa(9, 'a<sup>1/2</sup> sayısının karesi a olmalıdır; bu yüzden a<sup>1/2</sup>, √a demektir.',
  [('16<sup>3/4</sup> kaçtır?', '8'), ('27<sup>2/3</sup> + 4<sup>1/2</sup> işleminin sonucu kaçtır?', '11'), ('2<sup>x/3</sup> = ⁶√32 ise x kaçtır?', '5/2')],
  'Üssün paydası kök derecesi, payı kuvvettir.'),
sayfa(10, 'Dik üçgende hipotenüsün karesi, dik kenarların kareleri toplamıdır; uzunluk için kök alınır.',
  [('Şekildeki dik üçgende hipotenüs kaç cm’dir?<svg width="220" height="96" viewBox="0 0 220 96" style="display:block;margin:3px auto 1px;font-family:inherit"><path d="M50 76 L170 76 L50 8 Z" fill="#e9edfb" stroke="#1e3fd8" stroke-width="1.6"/><rect x="50" y="66" width="10" height="10" rx="0" fill="none" stroke="#1e3fd8" stroke-width="1.4"/><text x="110" y="93" text-anchor="middle" font-size="13" font-weight="700" fill="#0c1a6b">3 cm</text><text x="44" y="46" text-anchor="end" font-size="13" font-weight="700" fill="#0c1a6b">√7 cm</text><text x="124" y="38" text-anchor="middle" font-size="16" font-weight="700" fill="#d96a0b">?</text></svg>', '4'), ('Köşegeni 10 cm olan karenin alanı kaç cm²’dir?', '50'), ('Hacmi 64 cm³ olan küpün cisim köşegeni kaç cm’dir?', '4√3')],
  'Kenarlar değil, kenarların kareleri toplanır.'),

]
S[0] = EKCSS + S[0]
YN.yaz_ozet(D, PID, 'Köklü İfadeler', ['Tanım', 'Kök dışına çıkarma', 'Toplama ve çıkarma', 'Çarpma ve bölme', 'Eşlenik', 'Tam kare kök', 'Sıralama', 'İç içe kökler', 'Rasyonel üs', 'Geometri uygulamaları'], S)
