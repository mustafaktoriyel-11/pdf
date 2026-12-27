"""AYT Trigonometri 3 konu özeti (mavi tema, 10 konu, 10 sayfa: yeni düzen). Kullanım: python3 uret.py  ->  konu-ozeti.html"""
import os, sys
from math import sin, cos, tan, atan, pi, sqrt, radians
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


PID = 'ayt-trigonometri-3-formuller-ve-denklemler-konu-ozeti'
R2, R3, R6 = sqrt(2), sqrt(3), sqrt(6)
es = lambda a, b: abs(a - b) < 1e-9
S = lambda d: sin(radians(d))
C = lambda d: cos(radians(d))
Tn = lambda d: tan(radians(d))


def kokler(f, a, b, n=3600000, sag_dahil=False):
    """[a, b) aralığında f = 0 kökleri (ızgara + işaret değişimi; kutuplar elenir)."""
    bul = []
    h = (b - a) / n
    onceki = None
    for i in range(n + (1 if sag_dahil else 0)):
        x = a + i * h
        y = f(x)
        if abs(y) < 1e-9 or (onceki is not None and onceki * y < 0 and abs(y) < .1):
            if not bul or x - bul[-1] > 1e-3:
                bul.append(x)
        onceki = y
    return bul


def kume(bulunan, beklenen):
    return len(bulunan) == len(beklenen) and all(abs(p - q) < 1e-4 for p, q in zip(bulunan, beklenen))


def tablo(*satirlar, y=27, pad=12):
    st = f' style="height:{y}px;padding:0 {pad}px"'
    return '<table class="tb" style="font-size:13.5px">' + ''.join(
        '<tr>' + f'<th{st}>{s[0]}</th>' + ''.join(f'<td{st}>{h}</td>' for h in s[1:]) + '</tr>' for s in satirlar).replace('class="frac"', 'class="frac" style="font-size:.96em"') + '</table>'


def kf(*f):
    """Küçük punto formül satırı."""
    return formul(*f).replace('class="formul"', 'class="formul" style="font-size:15px;line-height:21px;padding:3px 10px"')


def olcek(s, k):
    import re
    return re.sub(r'width="([\d.]+)" height="([\d.]+)"',
                  lambda m: f'width="{float(m[1]) * k:g}" height="{float(m[2]) * k:g}"', s, count=1)


def sira(*p):
    return ('<div style="display:flex;justify-content:center;align-items:center;gap:22px;align-self:stretch">'
            + ''.join(p) + '</div>')


def cember(g):
    g.g.insert(0, f'<circle cx="{g.X(0)}" cy="{g.Y(0)}" r="{g.bx}" fill="none" stroke="{LACIVERT}" stroke-width="1.4"/>')


def yay(g, ox, oy, r, a, b, renk=TURUNCU, k=1.8):
    """Merkez (ox, oy) pikselde, a°'den b°'ye saat yönünün tersine yay."""
    p = lambda t: (round(ox + r * C(t), 2), round(oy - r * S(t), 2))
    (x1, y1), (x2, y2) = p(a), p(b)
    g.append(f'<path d="M{x1} {y1}A{r} {r} 0 {int(b - a > 180)} 0 {x2} {y2}" fill="none" stroke="{renk}" stroke-width="{k}"/>')


def metin(x, y, m, renk=LACIVERT, boy=13, hiza='middle'):
    return (f'<text x="{x}" y="{y}" text-anchor="{hiza}" font-family="DejaVu Sans" font-size="{boy}" '
            f'font-weight="700" fill="{renk}">{m}</text>')


def svg(w, h, g):
    return f'<svg class="graf" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{"".join(g)}</svg>'


def cizgi(a, b, c, d, renk=LACIVERT, k=1.6, kesik=False):
    ek = ' stroke-dasharray="4 3"' if kesik else ''
    return f'<line x1="{a}" y1="{b}" x2="{c}" y2="{d}" stroke="{renk}" stroke-width="{k}"{ek}/>'


# ================= 1. Toplam ve fark =================
for t, s_, c_, tn in ((15, (R6 - R2) / 4, (R6 + R2) / 4, 2 - R3), (75, (R6 + R2) / 4, (R6 - R2) / 4, 2 + R3)):
    assert es(S(t), s_) and es(C(t), c_) and es(Tn(t), tn)
for x in (.3, 1.7, 4):
    assert es(sin(x + pi / 6) + sin(x - pi / 6), R3 * sin(x))
for a in (10, 20, 33):
    assert es((1 + Tn(a)) * (1 + Tn(45 - a)), 2)
assert es(S(90), 1) and es(S(45) + S(45), R2)
B1 = kutu(1, 'Toplam ve Fark Formülleri', 'Sinüste işaret aynı kalır; kosinüste ve tan paydasında ters döner (payda ≠ 0).',
    kf('sin(a ± b) = sin a · cos b ± cos a · sin b', 'cos(a ± b) = cos a · cos b ∓ sin a · sin b')
    + sira(kf(f"tan(a ± b) = {kesir('tan a ± tan b', '1 ∓ tan a · tan b')}"),
    tablo(('', '<b>sin</b>', '<b>cos</b>', '<b>tan</b>'),
            ('15°', kesir(kok(6) + ' − ' + kok(2), 4), kesir(kok(6) + ' + ' + kok(2), 4), '2 − ' + kok(3)),
            ('75°', kesir(kok(6) + ' + ' + kok(2), 4), kesir(kok(6) + ' − ' + kok(2), 4), '2 + ' + kok(3)), y=30)),
    ornek(1, 'sin(x + 30°) + sin(x − 30°) ifadesini sadeleştir.',
          ['cos x · sin 30° terimleri birbirini götürür.', '2 · sin x · cos 30°'], kok(3) + ' · sin x'),
    ornek(2, 'a ve b dar açı, a + b = 45° ise (1 + tan a)(1 + tan b) kaçtır?',
          ['tan a + tan b = 1 − tan a · tan b', 'Aç: 1 + tan a + tan b + tan a · tan b'], '2'),
    hata('sin(45° + 45°)', 'sin 45° + sin 45° = ' + kok(2), 'sin 90° = 1'))

# ================= 2. Tersine kullanma =================
for x, y in ((.3, 1.2), (2, .7)):
    assert es(cos(x + y) * cos(y) + sin(x + y) * sin(y), cos(x))
assert es((C(15) + S(15)) / (C(15) - S(15)), R3)
B2 = kutu(2, 'Formülü Tersine Kullanma', 'İki çarpımın toplamını ya da farkını görünce tek terime indir.',
    tablo(('Gördüğün', '<b>Yazacağın</b>', '<b>Gördüğün</b>', '<b>Yazacağın</b>'),
          ('sin a · cos b ± cos a · sin b', '<b>sin(a ± b)</b>', kesir('tan a ± tan b', '1 ∓ tan a · tan b'), '<b>tan(a ± b)</b>'),
          ('cos a · cos b ∓ sin a · sin b', '<b>cos(a ± b)</b>', kesir('1 + tan x', '1 − tan x'), '<b>tan(45° + x)</b>'),
          ('2 · sin x · cos x', '<b>sin 2x</b>', kesir('1 − tan x', '1 + tan x'), '<b>tan(45° − x)</b>'), y=32, pad=8),
    ornek(1, 'cos(x + y) · cos y + sin(x + y) · sin y ifadesini sadeleştir.',
          ['cos((x + y) − y)'], 'cos x'),
    ornek(2, f"{kesir('cos 15° + sin 15°', 'cos 15° − sin 15°')} kaçtır?",
          ['Pay ve paydayı cos 15°’ye böl:', f"{kesir('1 + tan 15°', '1 − tan 15°')} = tan 60°"], kok(3)),
    hata('cos a · cos b − sin a · sin b', 'cos(a − b)', 'cos(a + b)'))

# ================= 3. İki kat açı =================
for x in (.2, 1.1, 2.5):
    assert es(sin(2 * x), 2 * sin(x) * cos(x)) and es(cos(2 * x), 1 - 2 * sin(x) ** 2)
    assert es((sin(x) - cos(x)) ** 2, 1 - sin(2 * x))
    assert es(sin(x) * cos(x) * cos(2 * x), sin(4 * x) / 4)
    assert es((1 - cos(2 * x)) / sin(2 * x), tan(x))
assert es((1 / 8) * 4, 1 / 2)
B3 = kutu(3, 'İki Kat Açı', 'a = b = x yaz; cos 2x’in uygun biçimini seç (payda ≠ 0).',
    formul('sin 2x = 2 · sin x · cos x', f"tan 2x = {kesir('2 tan x', '1 − tan²x')}")
    + formul('cos 2x = cos²x − sin²x')
    + formul('cos 2x = 2cos²x − 1', 'cos 2x = 1 − 2sin²x')
    + formul('(sin x + cos x)² = 1 + sin 2x', '(sin x − cos x)² = 1 − sin 2x'),
    ornek(1, f"sin x · cos x · cos 2x = {kesir(1, 8)} ise sin 4x kaçtır?",
          [f"sin x · cos x = {kesir('sin 2x', 2)}", f"{kesir('sin 2x · cos 2x', 2)} = {kesir('sin 4x', 4)} = {kesir(1, 8)}"], kesir(1, 2)),
    ornek(2, f"sin 2x ≠ 0 ise {kesir('1 − cos 2x', 'sin 2x')} neye eşittir?",
          ['cos 2x = 1 − 2sin²x yaz:', kesir('2sin²x', '2 sin x · cos x')], 'tan x'),
    hata('sin 6x’i aç.', '6 · sin x · cos x', '2 · sin 3x · cos 3x'))

# ================= 4. Yarım açı =================
for x in (.4, 2, 4.5):
    assert es(cos(x / 2) ** 2, (1 + cos(x)) / 2) and es(sin(x / 2) ** 2, (1 - cos(x)) / 2)
    assert es(sin(x) / (1 + cos(x)), tan(x / 2))
assert es(S(22.5) ** 2, (2 - R2) / 4)
assert es(C(120), -.5) and es(sqrt((1 + C(240)) / 2), .5)
g = Graf(-2.3, 2.3, -1.45, 1.45, 62)
cember(g)
g.g = [s.replace('>x</text>', '></text>').replace('>y</text>', '></text>') for s in g.g]
for x, y, m, renk in ((1.6, .75, 'sin +  cos +', YESIL), (-1.6, .75, 'sin +  cos −', MAVI),
                      (-1.6, -.85, 'sin −  cos −', KIRMIZI), (1.6, -.85, 'sin −  cos +', TURUNCU)):
    g.yazi(x, y, m, renk, 13)
for x, y, m in ((.42, .36, 'I'), (-.42, .36, 'II'), (-.42, -.46, 'III'), (.42, -.46, 'IV')):
    g.yazi(x, y, m, GRI, 14)
G4 = g.svg()
B4 = kutu(4, 'Yarım Açı', f"Kök alırken işareti {kesir('x', 2)} açısının bulunduğu bölgeye göre seç.",
    formul(f"cos²{kesir('x', 2)} = {kesir('1 + cos x', 2)}", f"sin²{kesir('x', 2)} = {kesir('1 − cos x', 2)}")
    + yanyana((olcek(G4, .88), f"{kesir('x', 2)} açısının bölgesine göre işaretler")),
    ornek(1, 'sin² 22,5° kaçtır?',
          [f"{kesir('1 − cos 45°', 2)}"], kesir('2 − ' + kok(2), 4)),
    ornek(2, f"cos x ≠ −1 ise {kesir('sin x', '1 + cos x')} neye eşittir?",
          [kesir('2 · sin(x/2) · cos(x/2)', '2 · cos²(x/2)')], f"tan {kesir('x', 2)}"),
    hata('x = 240° ise cos(x/2) (x/2 = 120°, II. bölge)', f"Kök hep artı: +{kesir(1, 2)}", f"−{kesir(1, 2)}"))

# ================= 5. Dönüşüm formülleri =================
for a, b in ((.3, 1.4), (2.2, .5)):
    u, v = (a + b) / 2, (a - b) / 2
    assert es(sin(a) + sin(b), 2 * sin(u) * cos(v)) and es(sin(a) - sin(b), 2 * cos(u) * sin(v))
    assert es(cos(a) + cos(b), 2 * cos(u) * cos(v)) and es(cos(a) - cos(b), -2 * sin(u) * sin(v))
assert kume(kokler(lambda x: C(3 * x) + C(x), 0, 180, 1800000, True), [45, 90, 135])
for x in (.1, .23, 1):
    assert es((cos(3 * x) - cos(7 * x)) / (sin(7 * x) - sin(3 * x)), tan(5 * x))
assert es(C(80) - C(20), -2 * S(50) * S(30))
yt, yf = kesir('a + b', 2), kesir('a − b', 2)
B5 = kutu(5, 'Dönüşüm Formülleri <span style="margin-left:auto;font-size:11.5px;line-height:18px;background:#7A1230;border-radius:9px;padding:0 9px;align-self:center">Meraklısına: 12. sınıf programında yok</span>', 'Toplam ve farkı çarpıma çevir: açıların yarı toplamını ve yarı farkını kullan.',
    kf(f"sin a + sin b = 2 · sin {yt} · cos {yf}", f"sin a − sin b = 2 · cos {yt} · sin {yf}")
    + kf(f"cos a + cos b = 2 · cos {yt} · cos {yf}", f"cos a − cos b = −2 · sin {yt} · sin {yf}"),
    ornek(1, 'cos 3x + cos x = 0 denkleminin [0, π] aralığında kaç kökü vardır?',
          ['2 · cos 2x · cos x = 0', f"x = {kesir('π', 4)}, {kesir('π', 2)}, {kesir('3π', 4)}"], '3'),
    ornek(2, f"{kesir('cos 3x − cos 7x', 'sin 7x − sin 3x')} ifadesini sadeleştir (payda ≠ 0).",
          [kesir('2 · sin 5x · sin 2x', '2 · cos 5x · sin 2x')], 'tan 5x'),
    hata('cos 80° − cos 20°', '2 · sin 50° · sin 30°', '−2 · sin 50° · sin 30°'))

# ================= 6. a sin x + b cos x =================
# dik üçgen: a yatay, b düşey
tri = []
A0, A1, A2 = (20, 140), (180, 140), (180, 20)
tri.append(f'<path d="M{A0[0]} {A0[1]}L{A1[0]} {A1[1]}L{A2[0]} {A2[1]}Z" fill="none" stroke="{MAVI}" stroke-width="2.4"/>')
tri.append(f'<path d="M168 140v-12h12" fill="none" stroke="{LACIVERT}" stroke-width="1.3"/>')
yay(tri, 20, 140, 38, 0, 36.87)
tri += [metin(72, 133, 'φ', TURUNCU, 18), metin(100, 161, 'a', LACIVERT, 18), metin(196, 86, 'b', LACIVERT, 18),
        metin(86, 70, 'R', MAVI, 18)]
G6a = svg(210, 166, tri)
# y = a sin x + b cos x + c
a6, b6, c6 = 1.6, 1.2, 1
f6 = lambda x: a6 * sin(x) + b6 * cos(x) + c6
assert es(sqrt(a6 ** 2 + b6 ** 2), 2)
g = Graf(-.3, 6.5, -1.6, 3.6, 34, 30)
g.egri(f6, 0, 2 * pi)
for y, ad in ((3, 'c + R'), (1, 'c'), (-1, 'c − R')):
    g.parca((0, y), (6.5, y), TURUNCU if y != 1 else GRI, 1.2, True)
    g.yazi(6.5, y, ad, TURUNCU if y != 1 else GRI, 16, 'start', dx=16, dy=-3 if y != 1 else 4)
g.w += 46
G6b = g.svg()
assert sum(1 for k in range(-20, 21) if abs(k) <= sqrt(5 ** 2 + 12 ** 2)) == 27
h6 = lambda x: sin(x) - R3 * cos(x)
assert es(h6(5 * pi / 6), 2) and all(h6(i * pi / 600) <= 2 + 1e-9 for i in range(1200))
assert min(sin(i / 1000) + cos(i / 1000) + 3 for i in range(6284)) - (3 - R2) < 1e-5
B6 = kutu(6, 'a sin x + b cos x', 'İfadeyi tek sinüse indir; c eklenirse aralık c kadar kayar.',
    kf(f"a sin x + b cos x = R sin(x + φ),  R = {kok('a² + b²')}")
    + kf(f"cos φ = {kesir('a', 'R')},  sin φ = {kesir('b', 'R')}", 'c − R ≤ a sin x + b cos x + c ≤ c + R')
    + yanyana((olcek(G6a, .72), 'a, b &gt; 0 için<br>sin x ± cos x: R = ' + kok(2)), (olcek(G6b, .76), 'y = a sin x + b cos x + c')),
    ornek(1, '5 sin x + 12 cos x = k denkleminin çözümü olmasını sağlayan kaç k tam sayısı vardır?',
          ['R = 13, −13 ≤ k ≤ 13'], '27'),
    ornek(2, f"f(x) = sin x − {kok(3)} cos x, [0, 2π) aralığında en büyük değerini hangi x’te alır?",
          [f"f(x) = 2 sin(x − {kesir('π', 3)})", f"x − {kesir('π', 3)} = {kesir('π', 2)}"], f"x = {kesir('5π', 6)}"),
    hata('sin x + cos x + 3’ün en küçüğü', '−' + kok(2), '3 − ' + kok(2)))

# ================= 7. Görüş açısı =================
O, Cx, Ay, By = (40, 180), 280, 115, 25
s = []
s += [cizgi(O[0], O[1], Cx, O[1]), cizgi(Cx, O[1], Cx, By, TURUNCU, 3),
      cizgi(O[0], O[1], Cx, Ay, MAVI, 2), cizgi(O[0], O[1], Cx, By, MAVI, 2),
      f'<path d="M{Cx-12} 180v-12h12" fill="none" stroke="{LACIVERT}" stroke-width="1.3"/>']
aa = 57.2958 * atan((180 - Ay) / (Cx - O[0])); bb = 57.2958 * atan((180 - By) / (Cx - O[0]))
yay(s, O[0], O[1], 50, 0, aa, GRI)
yay(s, O[0], O[1], 112, 0, bb, GRI)
yay(s, O[0], O[1], 150, aa, bb, TURUNCU, 2.4)
s += [metin(104, 176, 'a', LACIVERT, 14), metin(160, 170, 'b', LACIVERT, 14), metin(207, 101, 'θ', TURUNCU, 16),
      metin(26, 185, 'O'), metin(Cx + 14, 185, 'C'), metin(Cx + 12, Ay + 5, 'A', LACIVERT, 13, 'start'),
      metin(Cx + 12, By + 5, 'B', LACIVERT, 13, 'start'), metin(Cx + 40, 155, 'h₁', TURUNCU), metin(Cx + 72, 108, 'h₂', TURUNCU),
      cizgi(Cx + 26, Ay, Cx + 26, 180, TURUNCU, 1.3), cizgi(Cx + 58, By, Cx + 58, 180, TURUNCU, 1.3),
      cizgi(O[0], 196, Cx, 196, GRI, 1.3), cizgi(O[0], 191, O[0], 201, GRI, 1.3), cizgi(Cx, 191, Cx, 201, GRI, 1.3),
      metin(160, 212, 'd', LACIVERT, 14)]
for y in (By, Ay, 180):
    for x2 in ((Cx + 62,) if y == By else (Cx + 30,) if y == Ay else ()):
        s.append(cizgi(Cx + 36 if y == By else Cx + 24, y, x2, y, TURUNCU, 1.3))
s += [f'<circle cx="{x}" cy="{y}" r="3.6" fill="{MAVI}"/>' for x, y in (O, (Cx, Ay), (Cx, By))]
G7 = svg(362, 218, s)
d7 = 4
assert es(tan(atan(8 / d7) - atan(2 / d7)), 3 / 4)
assert [d / 100 for d in range(1, 5000) if abs(tan(atan(800 / d) - atan(200 / d)) - .75) < 1e-9] == [4.0]
assert es(tan(atan(2 / 4) + atan(6 / 4)), 8)
assert es(tan(atan(.5) - atan(.25)), 2 / 9)
B7 = kutu(7, 'Görüş Açısı', 'Tanjantları “yükseklik / uzaklık” olarak bul, fark formülüne yaz.',
    kf(f"tan a = {kesir('h₁', 'd')},  tan b = {kesir('h₂', 'd')}",
           f"θ = b − a,  tan θ = {kesir('tan b − tan a', '1 + tan a · tan b')}") + olcek(G7, .8),
    ornek(1, f"h₁ = 2 m, h₂ = 8 m ve tan θ = {kesir(3, 4)} ise d kaç metredir?",
          [f"{kesir('6/d', '1 + 16/d²')} = {kesir(3, 4)}", '(d − 4)² = 0'], 'd = 4 m'),
    ornek(2, 'Göz hizası yerden 2 m olan Ece, 4 m uzaktaki 8 m’lik direğin tamamını θ açısıyla görüyor. tan θ kaçtır?',
          [f"Aşağı: tan α = {kesir(2, 4)}, yukarı: tan β = {kesir(6, 4)}", 'θ = α + β, toplam formülü'], 'tan θ = 8'),
    hata('tan a = 1/4, tan b = 1/2 ise tan(b − a)', f"{kesir(1, 2)} − {kesir(1, 4)} = {kesir(1, 4)}", kesir(2, 9)))

# ================= 8. Eğik atış =================
s = [cizgi(60, 170, 400, 170, '#222', 1.3)]
L, x0 = 300, 80
for t, renk in ((30, MAVI), (60, KIRMIZI)):       # aynı menzil: θ ve 90° − θ
    tepe = L * Tn(t) / 4
    s.append(f'<path d="M{x0} 170Q{x0+L/2} {170-2*tepe:.2f} {x0+L} 170" fill="none" stroke="{renk}" stroke-width="2.4"/>')
assert es(S(60), S(120))
yay(s, x0, 170, 36, 0, 30, MAVI)
yay(s, x0, 170, 62, 0, 60, KIRMIZI)
s += [metin(132, 164, 'θ', MAVI, 17), metin(87, 100, '90° − θ', KIRMIZI, 17, 'end'),
      metin(230, 108, 'v, θ', MAVI, 17), metin(230, 26, 'v, 90° − θ', KIRMIZI, 17),
      cizgi(x0, 186, x0 + L, 186, GRI, 1.3), cizgi(x0, 181, x0, 191, GRI, 1.3), cizgi(x0 + L, 181, x0 + L, 191, GRI, 1.3),
      metin(230, 204, 'R', LACIVERT, 18),
      f'<circle cx="{x0}" cy="170" r="3.6" fill="#222"/><circle cx="{x0+L}" cy="170" r="3.6" fill="#222"/>']
G8 = svg(420, 210, s)
assert kume(kokler(lambda t: 10 ** 2 * S(2 * t) / 10 - 5, 1, 90, 89000), [15, 75])
assert es((2 * 7) ** 2 * S(70) / 10, 4 * 7 ** 2 * S(70) / 10)
assert es(S(150), .5)
B8 = kutu(8, 'Eğik Atışta Menzil', 'Aynı hızla θ ve 90° − θ atışları aynı yere düşer; en büyük menzil θ = 45°’dedir.',
    kf(f"R = {kesir('v² · sin 2θ', 'g')}", f"<span>R<sub>en büyük</sub></span> = {kesir('v²', 'g')}") + olcek(G8, .72)
    + '<div style="font-size:12.5px;color:#7a81a8;font-weight:700">v: ilk hız, θ: atış açısı, g: yerçekimi ivmesi (düz zemin, hava direnci yok)</div>',
    ornek(1, 'v = 10 m/s ile atılan top 5 m uzağa düşüyor (g = 10 m/s²). θ dar açısı kaç derece olabilir?',
          [f"10 · sin 2θ = 5, sin 2θ = {kesir(1, 2)}", '2θ = 30° veya 150°'], '15° veya 75°'),
    ornek(2, 'Açı aynı kalıp ilk hız 2 katına çıkarsa menzil kaç katına çıkar?',
          ['R, v² ile orantılıdır: (2v)² = 4v²'], '4 katı'),
    hata('θ = 75° için formüldeki sinüs', 'sin 75°', f"sin 150° = {kesir(1, 2)}"))


# ================= 9. Temel denklemler =================
def birim(tur):
    g = Graf(-1.75, 1.75, -1.4, 1.4, 58)
    cember(g)
    a = 35
    P = (C(a), S(a))
    Q = (-P[0], P[1]) if tur == 'sin' else (P[0], -P[1])
    g.parca(P, Q, TURUNCU, 1.6, True)
    for p in (P, Q):
        g.parca((0, 0), p, MAVI, 1.8); g.nokta(*p)
    g.yazi(*P, 'a', MAVI, 17, 'start', dx=7, dy=-6)
    if tur == 'sin':
        g.yazi(*Q, 'π − a', MAVI, 17, 'end', dx=-7, dy=-6)
    else:
        g.yazi(*Q, '−a', MAVI, 17, 'start', dx=7, dy=16)
    return g.svg()


for x in (.4, 2.0):
    assert es(sin(pi - x), sin(x)) and es(cos(-x), cos(x)) and es(tan(x + pi), tan(x))
assert kume(kokler(lambda x: Tn(2 * x - 30) - 1, 0, 180, 1800000), [37.5, 127.5])
assert kume(kokler(lambda x: S(x + 20) - S(50), 0, 360), [30, 110])
B9 = kutu(9, 'Temel Trigonometrik Denklemler', 'Önce bir turdaki açıları bul, sonra periyodu ekle (k tam sayı).',
    tablo(('sin x = sin a', 'x = a + 2kπ  veya  x = π − a + 2kπ'), ('cos x = cos a', 'x = ±a + 2kπ'),
          ('tan x = tan a', 'x = a + kπ'), ('sin x = 0', 'x = kπ'), y=23)
    + yanyana((olcek(birim('sin'), .8), 'Aynı sinüs: aynı yükseklik'), (olcek(birim('cos'), .8), 'Aynı kosinüs: aynı apsis')),
    ornek(1, 'sin(x + 20°) = sin 50° denkleminin [0°, 360°) aralığındaki kökleri nelerdir?',
          ['x + 20° = 50° veya x + 20° = 130°'], '30° ve 110°'),
    ornek(2, 'tan(2x − 30°) = 1 denkleminin [0°, 180°) aralığındaki kökleri nelerdir?',
          ['2x − 30° = 45° + k · 180°', 'x = 37,5° + k · 90°'], '37,5° ve 127,5°'),
    hata(f"cos x = {kesir(1, 2)}", f"x = {kesir('π', 3)} + 2kπ", f"x = ±{kesir('π', 3)} + 2kπ"))

# ================= 10. Denklemi dönüştürme =================
assert kume(kokler(lambda x: Tn(x) * S(x) - S(x), 0, 360), [0, 45, 180, 225])
assert kume(kokler(lambda x: 2 * S(x) ** 2 + 3 * C(x), 0, 360), [120, 240])
B10 = kutu(10, 'Denklemi Dönüştürme', 'Tek fonksiyona indir ya da sıfıra eşitleyip çarpanlarına ayır.',
    tablo(('Gördüğün', '<b>Yapacağın</b>'),
          ('İkinci derece', 'cos x = t de, çarpanlara ayır'),
          ('sin 2x', '2 sin x cos x yaz, ortak paranteze al'),
          ('sin²x ile cos x', 'sin²x = 1 − cos²x yaz'),
          ('sin x = cos x', 'cos x’e böl: tan x = 1 (cos x ≠ 0)'),
          ('cos 2x = m', '2x için aralığı 2 katla, kökleri 2’ye böl'), y=24),
    ornek(1, 'tan x · sin x = sin x denkleminin [0, 2π) aralığında kaç kökü vardır?',
          ['sin x · (tan x − 1) = 0', f"x = 0, π, {kesir('π', 4)}, {kesir('5π', 4)}"], '4'),
    ornek(2, '2sin²x + 3cos x = 0 denkleminin [0, 2π) aralığındaki kökleri nelerdir?',
          ['2cos²x − 3cos x − 2 = 0', f"cos x = −{kesir(1, 2)} (cos x = 2 olamaz)"], f"{kesir('2π', 3)} ve {kesir('4π', 3)}"),
    hata('cos²x = cos x', 'Sadeleştir: cos x = 1', 'cos x = 0 veya cos x = 1'))


# ---------- yeni düzen: Neden?, Sen dene, sık hata gerekçesi ----------
import math as _m
_as, _ac = _m.asin, _m.acos
assert es(S(105), (R6 + R2) / 4) and es(sin(_as(.6) + _as(5 / 13)), 56 / 65) and es(atan(2) + atan(3), 3 * pi / 4)
assert es(S(40) * C(20) + C(40) * S(20), R3 / 2) and es((Tn(20) + Tn(25)) / (1 - Tn(20) * Tn(25)), 1) and es((1 - Tn(15)) / (1 + Tn(15)), R3 / 3)
assert es(sin(2 * _as(.6)), 24 / 25) and es(cos(2 * _ac(1 / 3)), -7 / 9)
_x = _ac(1 / 3 / R2) + pi / 4
assert es(sin(_x) + cos(_x), 1 / 3) and es(sin(2 * _x), -8 / 9)
assert es(C(15) ** 2, (2 + R3) / 4) and es(cos(_ac(7 / 25) / 2), 4 / 5) and es(sin((2 * pi - _ac(-7 / 25)) / 2), 4 / 5)
assert es(S(75) + S(15), R6 / 2) and es((sin(5 * .3) + sin(.3)) / (cos(5 * .3) + cos(.3)), tan(3 * .3))
assert [d for d in range(181) if abs(S(3 * d) + S(d)) < 1e-9] == [0, 90, 180]
_v = [3 * sin(i / 1000) + 4 * cos(i / 1000) for i in range(6284)]
assert abs(max(_v) - 5) < 1e-5
_v = [R3 * sin(i / 1000) + cos(i / 1000) for i in range(6284)]
assert abs(min(_v) + 2) < 1e-5 and (3 - 10, 3 + 10) == (-7, 13)
assert es(atan(1), pi / 4) and es(tan(atan(1) - atan(1 / 3)), .5) and es(tan(atan(.5) - atan(1 / 3)), 1 / 7)
assert es(20 ** 2 * S(90) / 10, 40) and es(S(40), S(140)) and es(90 * S(30), 45)
assert [d for d in range(360) if es(S(d), .5)] == [30, 150] and [d for d in range(360) if es(C(d), -R2 / 2)] == [135, 225]
assert len([d for d in range(360) if es(S(2 * d), R3 / 2)]) == 4
assert len([d for d in range(360) if abs(2 * C(d) ** 2 - C(d)) < 1e-9]) == 4
assert [d for d in range(360) if abs(2 * S(d) ** 2 - S(d) - 1) < 1e-9] == [90, 210, 330]
assert [d for d in range(360) if es(S(d), C(d))] == [45, 225]

EK = [
 ('Açılar toplanınca sinüsleri doğrudan toplanmaz; (a + b)’nin koordinatları iki açının sin ve cos çarpımlarından oluşur.',
  'sin(a + b), sin a + sin b’ye eşit değildir.',
  [('sin 105° kaçtır?', kesir(kok(6) + ' + ' + kok(2), 4)),
   (f"a, b dar açı, sin a = {kesir(3, 5)}, sin b = {kesir(5, 13)} ise sin(a + b) kaçtır?", kesir(56, 65)),
   ('a, b dar açı, tan a = 2, tan b = 3 ise a + b kaç derecedir?', '135°')]),
 ('Formül iki yönde de aynı eşitliktir; uzun ifadeyi tek açıya indirince değer hemen bulunur.',
  'Kosinüste çarpımlar arasındaki eksi, açıların toplandığını gösterir.',
  [('sin 40° · cos 20° + cos 40° · sin 20° kaçtır?', kesir(kok(3), 2)),
   (f"{kesir('tan 20° + tan 25°', '1 − tan 20° · tan 25°')} kaçtır?", '1'),
   (f"{kesir('1 − tan 15°', '1 + tan 15°')} kaçtır?", kesir(kok(3), 3))]),
 ('Toplam formülünde b yerine a yazınca iki kat formülleri çıkar; sin²x + cos²x = 1 ile cos 2x’in öteki biçimleri bulunur.',
  '6x, 3x’in iki katıdır; formül 3x ile yazılır.',
  [(f"x dar açı ve sin x = {kesir(3, 5)} ise sin 2x kaçtır?", kesir(24, 25)),
   (f"cos x = {kesir(1, 3)} ise cos 2x kaçtır?", '−' + kesir(7, 9)),
   (f"sin x + cos x = {kesir(1, 3)} ise sin 2x kaçtır?", '−' + kesir(8, 9))]),
 ('cos x = 2cos²(x/2) − 1 = 1 − 2sin²(x/2) eşitliklerinde yarım açının karesi yalnız bırakılır.',
  'İşareti x/2’nin bölgesi belirler; II. bölgede kosinüs negatiftir.',
  [('cos² 15° kaçtır?', kesir('2 + ' + kok(3), 4)),
   (f"x dar açı ve cos x = {kesir(7, 25)} ise cos {kesir('x', 2)} kaçtır?", kesir(4, 5)),
   (f"π &lt; x &lt; {kesir('3π', 2)} ve cos x = −{kesir(7, 25)} ise sin {kesir('x', 2)} kaçtır?", kesir(4, 5))]),
 ('sin(u + v) ile sin(u − v) açılımları toplanınca bir terim gider, çarpım kalır; u yarı toplam, v yarı farktır.',
  'cos a − cos b formülünün başında eksi vardır.',
  [('sin 75° + sin 15° kaçtır?', kesir(kok(6), 2)),
   (f"{kesir('sin 5x + sin x', 'cos 5x + cos x')} ifadesini sadeleştir (payda ≠ 0).", 'tan 3x'),
   ('sin 3x + sin x = 0 denkleminin [0, π] aralığında kaç kökü vardır?', '3')]),
 ('a ve b’yi R’ye bölünce bir açının cos ve sin değerleri olurlar; ifade toplam formülüyle tek sinüse döner.',
  'En küçük değer c − R’dir; burada R = √2.',
  [('3 sin x + 4 cos x ifadesinin en büyük değeri kaçtır?', '5'),
   (f"{kok(3)} sin x + cos x ifadesinin en küçük değeri kaçtır?", '−2'),
   ('f(x) = 8 sin x − 6 cos x + 3 fonksiyonunun görüntü kümesi nedir?', '[−7, 13]')]),
 ('θ iki görüş doğrusu arasındaki açıdır; iki büyük açının farkı olduğu için fark formülü kullanılır.',
  'Farkın tanjantı, tanjantların farkı değildir.',
  [('5 m yüksekliğindeki direğin tepesi, dibinden 5 m uzaktan yerden kaç derecelik açıyla görülür?', '45°'),
   (f"tan a = {kesir(1, 3)}, tan b = 1 ve θ = b − a ise tan θ kaçtır?", kesir(1, 2)),
   ('A noktası göz hizasından 2 m, B noktası 3 m yukarıda. 6 m uzaktan AB’yi gören θ açısının tanjantı kaçtır?', kesir(1, 7))]),
 ('sin 2(90° − θ) = sin(180° − 2θ) = sin 2θ olduğundan bu iki açının menzili aynıdır.',
  'Formülde sin θ değil sin 2θ vardır.',
  [('v = 20 m/s, θ = 45°, g = 10 m/s² ise menzil kaç metredir?', '40'),
   ('Aynı hızla 20°’lik atışla aynı yere düşen öteki atış açısı kaç derecedir?', '70°'),
   ('En büyük menzil 90 m ise aynı hızla 15°’lik atışın menzili kaç metredir?', '45')]),
 ('Birim çemberde aynı sinüsü a ile π − a, aynı kosinüsü a ile −a verir; her tam turda bunlar tekrarlanır.',
  'Kosinüste −a da çözümdür; ± unutulmaz.',
  [(f"sin x = {kesir(1, 2)} denkleminin [0°, 360°) aralığındaki kökleri nelerdir?", '30° ve 150°'),
   (f"cos x = −{kesir(kok(2), 2)} denkleminin [0, 2π) aralığındaki kökleri nelerdir?", f"{kesir('3π', 4)} ve {kesir('5π', 4)}"),
   (f"sin 2x = {kesir(kok(3), 2)} denkleminin [0°, 360°) aralığında kaç kökü vardır?", '4')]),
 ('İfade tek fonksiyona inince ya da çarpanlarına ayrılınca her parça ayrı bir temel denklem olur.',
  'cos x ile sadeleştirirsen cos x = 0 köklerini kaybedersin.',
  [('2cos²x − cos x = 0 denkleminin [0, 2π) aralığında kaç kökü vardır?', '4'),
   ('2sin²x − sin x − 1 = 0 denkleminin [0°, 360°) aralığındaki kökleri nelerdir?', '90°, 210°, 330°'),
   ('sin x = cos x denkleminin [0, 2π) aralığındaki köklerinin toplamı kaçtır?', kesir('3π', 2))]),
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

sk_koy(7, 1, 'Şekildeki direğin tepesi O noktasından yerden kaç derecelik açıyla görülür?', sk_svg(140, 100,
       sk_l(14, 82, 110, 82, '#222', 1.2), sk_l(90, 82, 90, 14, TURUNCU, 3), sk_l(22, 82, 90, 14, MAVI, 1.8),
       sk_yay(22, 82, 20, 0, 45), sk_t(49, 76, '?', TURUNCU, 14), sk_t(16, 92, 'O'), sk_t(56, 96, '5 m'), sk_t(108, 52, '5 m')))
# göz hizası: A 2 m, B 3 m yukarıda, 6 m uzaktan (ölçek 17 px = 1 m)
sk_koy(7, 3, 'Şekilde C göz hizasındadır. AB’yi gören θ açısının tanjantı kaçtır?', sk_svg(156, 96,
       sk_l(14, 78, 116, 78, '#222', 1.2, True), sk_l(116, 78, 116, 27, '#222', 1.4), sk_l(14, 78, 116, 44, MAVI), sk_l(14, 78, 116, 27, MAVI),
       sk_yay(14, 78, 40, 18.4, 26.6), sk_t(62, 55, 'θ', TURUNCU, 13), sk_nokta(116, 44), sk_nokta(116, 27),
       sk_t(125, 47, 'A', MAVI, 11), sk_t(125, 28, 'B', MAVI, 11), sk_t(125, 82, 'C', '#222', 11), sk_t(65, 92, '6 m'),
       sk_t(137, 65, '2 m', TURUNCU, 11), sk_t(142, 38, '1 m', TURUNCU, 11)))

KONU = 'Trigonometri 3: Formüller ve Denklemler'
yaz_ozet(D, PID, KONU,
    ['Toplam–fark', 'Tersine kullanma', 'İki kat', 'Yarım açı', 'Dönüşüm',
     'a&nbsp;sin&nbsp;x&nbsp;+&nbsp;b&nbsp;cos&nbsp;x', 'Görüş açısı', 'Eğik atış', 'Denklemler',
     'Dönüştürme'],
    [sayfa(b, e) for b, e in zip([B1, B2, B3, B4, B5, B6, B7, B8, B9, B10], EK)], sinav='AYT')

# uzun konu adı başlık kutusuna sığsın: eski özetin başlık biçimi korunur
_yol = os.path.join(D, 'konu-ozeti.html')
_h = open(_yol, encoding='utf-8').read()
_eski = f'<br>{KONU} – Konu Özeti</h1>'
assert _eski in _h
open(_yol, 'w', encoding='utf-8').write(_h.replace(_eski, '<br>' + '<span style="display:block;font-size:.68em;line-height:22px">Trigonometri 3: Formüller ve Denklemler – Konu Özeti</span>' + '</h1>'))
