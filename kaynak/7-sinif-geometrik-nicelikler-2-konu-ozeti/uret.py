"""7. Sınıf Daire ve Dörtgen Alanları konu özeti (9 kutu, 9 sayfa). Kullanım: python3 uret.py  ->  konu-ozeti.html"""
import os, sys
from fractions import Fraction as Q
from math import cos, sin, radians, pi
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.dont_write_bytecode = True
from ayt_ozet import *

PID = '7-sinif-geometrik-nicelikler-2-konu-ozeti'
K, KK, KA, A, AA, KOYU, SOLUK = '#007A91', '#00525F', '#c9ecf1', '#a86400', '#ffe6a8', '#222', '#5f7378'
P3, P314 = Q(3), Q('3.14')


def s(x):
    return f'<span>{x}</span>'


def ff(*x):
    return formul(*[s(i) for i in x])


SAYAC = [0]


def hata(durum, yanlis, dogru, neden):
    SAYAC[0] = 0
    return (f'<div class="hata"><b class="et">Sık hata</b><div class="d">{durum}<br><span style="font-size:12px;color:#6b4a00">{neden}</span></div>'
            f'<div class="s">{YOK} {yanlis}</div><div class="s">{VAR} {dogru}</div></div>')


def dene(soru, cevap):
    SAYAC[0] += 1
    return (f'<div style="display:flex;align-items:center;gap:10px;padding:3px 12px;border-top:1px solid var(--kenar);font-size:13.5px">'
            f'<b style="color:{K}">Sen dene {SAYAC[0]}</b><span style="flex:1">{soru}</span>'
            f'<span style="display:inline-block;transform:rotate(180deg);font-size:11px;color:{SOLUK}">Cevap: {cevap}</span></div>'
            f'<div style="flex:1;min-height:52px;display:flex;flex-direction:column;margin:0 12px 8px;border:1px dashed #9fc9d1;border-radius:10px;'
            f'background:#fff radial-gradient(#b4d3d9 1px,transparent 1.2px) 0 0/18px 18px"><span style="align-self:flex-start;background:#fff;padding:2px 8px;border-radius:10px;font-size:12px;color:{SOLUK}">İşlem alanın</span></div>')


def not_(m):
    return f'<div class="kural" style="font-size:12.5px">{m}</div>'


# ---------- SVG ----------
def svg(w, h, *g):
    return f'<svg class="graf" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{"".join(g)}</svg>'


def yazi(x, y, m, renk=KK, boy=14, hiza='middle'):
    return (f'<text x="{x:g}" y="{y:g}" text-anchor="{hiza}" font-family="DejaVu Sans" font-size="{boy}" '
            f'font-weight="700" fill="{renk}">{m}</text>')


def cz(a, b, c, d, renk=KK, kal=1.6, kesik=False):
    ek = ' stroke-dasharray="5 4"' if kesik else ''
    return f'<line x1="{a:.1f}" y1="{b:.1f}" x2="{c:.1f}" y2="{d:.1f}" stroke="{renk}" stroke-width="{kal}"{ek}/>'


def cok(ps, dolgu=KA, renk=KK, kal=1.6, kesik=False):
    ek = ' stroke-dasharray="5 4"' if kesik else ''
    return (f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in ps)}" fill="{dolgu}" stroke="{renk}" '
            f'stroke-width="{kal}" stroke-linejoin="round"{ek}/>')


def daire(x, y, r, dolgu=KA, renk=KK, kal=1.6):
    return f'<circle cx="{x:g}" cy="{y:g}" r="{r:g}" fill="{dolgu}" stroke="{renk}" stroke-width="{kal}"/>'


def nok(cx, cy, r, a):
    return cx + r * cos(radians(a)), cy - r * sin(radians(a))


def dilim(cx, cy, r, a1, a2, dolgu=KA, renk=KK, kal=1.4):
    (x1, y1), (x2, y2) = nok(cx, cy, r, a1), nok(cx, cy, r, a2)
    return (f'<path d="M{cx:.1f} {cy:.1f}L{x1:.1f} {y1:.1f}A{r} {r} 0 {int(a2 - a1 > 180)} 0 {x2:.1f} {y2:.1f}Z" '
            f'fill="{dolgu}" stroke="{renk}" stroke-width="{kal}" stroke-linejoin="round"/>')


def yay(cx, cy, r, a1, a2, renk=A, kal=4):
    (x1, y1), (x2, y2) = nok(cx, cy, r, a1), nok(cx, cy, r, a2)
    return (f'<path d="M{x1:.1f} {y1:.1f}A{r} {r} 0 {int(a2 - a1 > 180)} 0 {x2:.1f} {y2:.1f}" fill="none" '
            f'stroke="{renk}" stroke-width="{kal}"/>')


def dika(x, y, dx=10, dy=-10):
    return f'<path d="M{x+dx:g} {y:g}v{dy}h{-dx}" fill="none" stroke="{KOYU}" stroke-width="1.2"/>'


def ok(x, y):
    return f'<path d="M{x} {y}h30" stroke="{A}" stroke-width="3"/><path d="M{x+40} {y}l-12 -7v14z" fill="{A}"/>'


# ================= 1. Hatırlatma =================
g = []
# çember açılınca
g.append(daire(70, 68, 38, '#fff', K, 3) + cz(32, 68, 108, 68) + yazi(70, 62, 'çap = 2r', KK, 12.5))
g.append(ok(124, 68))
x0, cap = 180, 76
g.append(cz(x0, 68, x0 + pi * cap, 68, K, 4))
for i in range(4):
    g.append(cz(x0 + i * cap, 60, x0 + i * cap, 76))
for i in range(3):
    g.append(yazi(x0 + (i + .5) * cap, 90, 'çap', SOLUK, 12.5))
g.append(cz(x0 + pi * cap, 60, x0 + pi * cap, 76, A, 2) + yazi(x0 + pi * cap + 10, 90, '+ biraz', A, 12.5))
g.append(yazi(x0 + pi * cap / 2, 40, 'çember uzunluğu = π · çap = 2πr', KK, 15))
g.append(cz(10, 122, 650, 122, '#a9d6de'))
# dikdörtgen
g.append(cok([(20, 150), (170, 150), (170, 240), (20, 240)]))
for i in range(1, 5):
    g.append(cz(20 + i * 30, 150, 20 + i * 30, 240, '#85b4bd', .8))
for j in range(1, 3):
    g.append(cz(20, 150 + j * 30, 170, 150 + j * 30, '#85b4bd', .8))
g.append(yazi(95, 258, 'a') + yazi(184, 200, 'b') + yazi(95, 282, 'A = a · b', K, 16))
# paralelkenar
g.append(cok([(245, 240), (285, 150), (285, 240)], AA))
g.append(cok([(285, 150), (395, 150), (355, 240), (285, 240)]))
g.append(cok([(355, 240), (395, 150), (395, 240)], 'none', A, 1.5, True))
g.append(cz(285, 150, 285, 240, KK, 1.4, True) + dika(285, 240))
g.append(yazi(300, 258, 'a') + yazi(296, 200, 'h', KK, 14, 'start') + yazi(320, 282, 'A = a · h', K, 16))
# üçgen
g.append(cok([(465, 240), (505, 150), (575, 240)]))
g.append(cok([(505, 150), (615, 150), (575, 240)], '#fff', KK, 1.5, True))
g.append(cz(505, 150, 505, 240, KK, 1.4, True) + dika(505, 240))
g.append(yazi(520, 258, 'a') + yazi(515, 205, 'h', KK, 14, 'start') + yazi(540, 282, 'A = a · h : 2', K, 16))
S1 = svg(660, 290, *g).replace('width="660" height="290"', 'width="590" height="259"')

assert 2 * P3 * 7 == 42 and P314 * 10 == Q('31.4') and 9 * 4 == 36 and Q(10 * 7, 2) == 35 and 2 * 5 == 10 and Q(48, 8) == 6 and Q(2 * 24, 6) == 8
B1 = kutu(1, 'Hatırlayalım: Çevre ve Alan', 'Uzunluk birimle (cm), alan birimkareyle (cm²) ölçülür. π, çember uzunluğunun çapa bölümü; r yarıçap, h yüksekliktir.',
    S1,
    ornek(1, 'Yarıçapı 7 cm olan yuvarlak aynanın kenarına şerit yapıştırılacak. Kaç cm şerit gerekir? (π = 3 alınız.)', ['2 · 3 · 7'], '42 cm'),
    ornek(2, 'Bir kenarı 9 cm, bu kenara ait yüksekliği 4 cm olan paralelkenarın alanı kaç cm²’dir?', ['9 · 4'], '36 cm²'),
    dene('Çapı 10 cm olan çemberin uzunluğu kaç cm’dir? (π = 3,14 alınız.)', '31,4 cm')
    + dene('Bir kenarı 10 cm, bu kenara ait yüksekliği 7 cm olan üçgenin alanı kaç cm²’dir?', '35 cm²')
    + dene('Alanı 48 cm², bir kenarı 8 cm olan dikdörtgenin öteki kenarı kaç cm’dir?', '6 cm')
    + hata('Tabanı 6 cm, yüksekliği 5 cm olan üçgenin alanı', '30 cm²', '15 cm²', 'Üçgen, tabanı ve yüksekliği aynı olan paralelkenarın yarısıdır.')).replace('min-height:52px', 'min-height:30px')


# ================= 2. Daireyi dilimle =================
def disk(cx, cy, r, n):
    a = 360 / n
    return ''.join(dilim(cx, cy, r, i * a, (i + 1) * a, KA if i < n / 2 else AA) for i in range(n))


def dizi(x0, y0, r, n):
    """n dilimi bir aşağı bir yukarı dizer; yay genişliği 2πr/n."""
    a = 360 / n
    c = 2 * r * sin(radians(a / 2))
    g = []
    for i in range(n // 2):
        x = x0 + i * c
        g.append(dilim(x + c / 2, y0, r, 90 - a / 2, 90 + a / 2, KA))
        g.append(dilim(x + c, y0 - r * cos(radians(a / 2)), r, 270 - a / 2, 270 + a / 2, AA))
    return ''.join(g), c * n / 2


g = []
for k_, (n, y) in enumerate(((8, 90), (24, 236))):
    g.append(disk(80, y - 18, 62, n))
    g.append(yazi(80, y + 62, f'{n} dilim', SOLUK, 13))
    g.append(ok(165, y - 18))
    d_, w = dizi(235, y + 15, 80, n)
    g.append(d_)
g.append(cz(235, 344 - 68, 235 + pi * 80, 344 - 68, A, 2))
for x in (235, 235 + pi * 80):
    g.append(cz(x, 270, x, 282, A, 2))
g.append(yazi(235 + pi * 40, 296, 'yaklaşık yarım çember uzunluğu: πr', A, 14))
g.append(cz(540, 171, 540, 251, KOYU, 1.3) + cz(534, 171, 546, 171, KOYU) + cz(534, 251, 546, 251, KOYU) + yazi(556, 216, 'r', KOYU, 17))
g.append(yazi(380, 135, 'dilim sayısı arttıkça kenarlar düzleşir', KK, 13.5))
S2 = svg(620, 304, *g)

assert P314 * 5 == Q('15.7') and Q(18) / P3 == 6 and P3 * 10 == 30 and P314 * 2 == Q('6.28') and Q(27) / P3 == 9
B2 = kutu(2, 'Daireden Dikdörtgene', 'Daireyi eş dilimlere ayırıp dizersen alanı değişmez; şekil, kenarları πr ve r olan dikdörtgene benzer.',
    S2 + not_('Turkuaz dilimler çemberin bir yarısı, sarı dilimler öteki yarısıdır. Her uzun kenarda bir yarım çember bulunur.'),
    ornek(1, 'Yarıçapı 5 cm olan daire dilimlenip diziliyor. Uzun kenar yaklaşık kaç cm olur? (π = 3,14 alınız.)', ['πr = 3,14 · 5'], '15,7 cm'),
    ornek(2, 'Dizilen şeklin uzun kenarı yaklaşık 18 cm ise dairenin yarıçapı kaç cm’dir? (π = 3 alınız.)', ['3 · r = 18'], '6 cm'),
    dene('Yarıçapı 10 cm olan daireden elde edilen şeklin uzun kenarı yaklaşık kaç cm’dir? (π = 3 alınız.)', '30 cm')
    + dene('Yarıçapı 2 cm ise dizilen şeklin kısa ve uzun kenarı yaklaşık kaçar cm’dir? (π = 3,14 alınız.)', '2 cm ve 6,28 cm')
    + dene('Uzun kenar yaklaşık 27 cm ise dairenin çapı kaç cm’dir? (π = 3 alınız.)', '18 cm')
    + hata('Dizilen şeklin uzun kenarı', '2πr', 'πr', 'Çemberin yarısı alt kenarda, yarısı üst kenardadır.'))


# ================= 3. Dairenin alanı =================
g = []
cx, cy, r = 140, 130, 100
for i, (dx, dy) in enumerate(((0, -r), (-r, -r), (-r, 0), (0, 0))):
    g.append(cok([(cx + dx, cy + dy), (cx + dx + r, cy + dy), (cx + dx + r, cy + dy + r), (cx + dx, cy + dy + r)], '#fff' if i % 2 else '#fff4d6', A, 1.5, True))
    g.append(yazi(cx + dx + (16 if dx < 0 else r - 16), cy + dy + (22 if dy < 0 else r - 10), 'r²', A, 14))
g.append(daire(cx, cy, r, 'rgba(0,122,145,.22)', KK, 2.4))
g.append(cz(cx, cy, cx + r, cy, KK, 2.4) + daire(cx, cy, 3.5, KK) + yazi(cx + r / 2, cy - 8, 'r', KK, 17))
g.append(yazi(450, 55, 'Alan = uzun kenar × kısa kenar', KK, 15))
g.append(yazi(450, 95, 'A = πr · r', K, 22))
g.append(yazi(450, 135, 'A = πr²', K, 28))
g.append(yazi(450, 180, '4 kare daireden büyüktür:', SOLUK, 13.5))
g.append(yazi(450, 201, 'dairenin alanı 4r²’den az,', SOLUK, 13.5))
g.append(yazi(450, 222, 'yaklaşık 3 tane r² kadardır.', A, 14))
S3 = svg(620, 244, *g)

assert P3 * 7 ** 2 == 147 and P314 * (Q(20) / 2) ** 2 == 314 and 4 ** 2 == 16 and P3 * 6 ** 2 == 108 == P3 * (Q(12) / 2) ** 2 and P3 * 5 ** 2 == 75
B3 = kutu(3, 'Dairenin Alanı', 'Dairenin alanı, π ile yarıçapın karesinin çarpımıdır. r² = r · r demektir.',
    S3 + ff('A = πr²'),
    ornek(1, 'Yarıçapı 7 cm olan dairenin alanı kaç cm²’dir? (π = 3 alınız.)', ['3 · 7 · 7'], '147 cm²'),
    ornek(2, 'Çapı 20 cm olan dairenin alanı kaç cm²’dir? (π = 3,14 alınız.)', ['r = 20 : 2 = 10', '3,14 · 10 · 10'], '314 cm²'),
    dene('Yarıçapı 4 cm olan dairenin alanı kaç cm²’dir? (π’li yaz.)', '16π cm²')
    + dene('Çapı 12 cm olan dairenin alanı kaç cm²’dir? (π = 3 alınız.)', '108 cm²')
    + dene('Alanı 75 cm² olan dairenin yarıçapı kaç cm’dir? (π = 3 alınız.)', '5 cm')
    + hata('r = 6 cm olan dairenin alanı (π = 3)', '2 · 3 · 6 = 36', '3 · 6 · 6 = 108', '2πr çemberin uzunluğunu verir, alanı değil.'))


# ================= 4. Yay uzunluğu =================
g = []
for i, (a, ad, pay) in enumerate(((90, 'çeyrek', '1/4'), (180, 'yarım', '1/2'), (60, 'altıda bir', '1/6'))):
    cx, cy = 105 + i * 215, 90
    g.append(daire(cx, cy, 66, '#fff', KK, 1.6))
    g.append(cz(cx, cy, *nok(cx, cy, 66, 0)) + cz(cx, cy, *nok(cx, cy, 66, a)))
    g.append(yay(cx, cy, 66, 0, a, A, 6) + yay(cx, cy, 18, 0, a, K, 2) + daire(cx, cy, 3, KK))
    lx, ly = nok(cx, cy, 34, a / 2 if a < 180 else 90)
    g.append(yazi(lx, ly + 4, f'{a}°', K, 14))
    ek = {'1/4': '’ü', '1/2': '’si', '1/6': '’sı'}[pay]
    g.append(yazi(cx, 180, f'yay: çemberin {pay}{ek}', KK, 13.5))
    assert Q(a, 360) == Q(pay)
# çift sayı doğrusu
for y in (222, 262):
    g.append(cz(130, y, 570, y, KOYU, 1.6))
for t, ust, alt in ((0, '0°', '0'), (.25, '90°', '2πr : 4'), (.5, '180°', 'πr'), (1, '360°', '2πr')):
    x = 130 + 440 * t
    g.append(cz(x, 215, x, 269, K, 1.2, True) + yazi(x, 209, ust, K, 13.5) + yazi(x, 287, alt, A, 13.5))
g.append(yazi(10, 227, 'merkez açı', K, 13.5, 'start') + yazi(10, 267, 'yay uzunluğu', A, 13.5, 'start'))
S4 = svg(650, 294, *g)

assert 2 * P3 * 10 * Q(90, 360) == 15 and 2 * 9 * Q(60, 360) == 3 and 2 * P3 * 12 * Q(30, 360) == 6 and 2 * P314 * 5 * Q(180, 360) == Q('15.7') and 9 / Q(90, 360) == 36
B4 = kutu(4, 'Merkez Açı ve Yay Uzunluğu', 'Tepesi dairenin merkezinde olan açıya merkez açı, gördüğü çember parçasına yay denir. Yay, açıyla doğru orantılıdır.',
    S4 + ff(f'yay uzunluğu = 2πr · {kesir("α", 360)}') + not_('α: merkez açının ölçüsü'),
    ornek(1, '10 cm’lik yelkovanın ucu 15 dakikada kaç cm yol alır? (π = 3 alınız.)', ['15 dakika = çeyrek tur, 90°', '2 · 3 · 10 : 4'], '15 cm'),
    ornek(2, 'Yarıçapı 9 cm olan çemberde 60°’lik merkez açının gördüğü yay kaç cm’dir? (π’li yaz.)', [f'2 · π · 9 · {kesir(60, 360)}'], '3π cm'),
    dene('r = 12 cm, merkez açı 30° ise yay kaç cm’dir? (π = 3 alınız.)', '6 cm')
    + dene('r = 5 cm, merkez açı 180° ise yay kaç cm’dir? (π = 3,14 alınız.)', '15,7 cm')
    + dene('90°’lik yayın uzunluğu 9 cm ise çemberin tamamı kaç cm’dir?', '36 cm')
    + hata('Daire diliminin çevresi', 'yalnız yay', 'yay + 2r', 'Dilimin çevresinde iki yarıçap da vardır.'))


# ================= 5. Daire dilimi alanı =================
g = []
cx, cy = 130, 120
for i in range(6):
    g.append(dilim(cx, cy, 100, i * 60, (i + 1) * 60, AA if i == 0 else KA))
g.append(yay(cx, cy, 24, 0, 60, A, 2.5))
lx, ly = nok(cx, cy, 45, 30)
g.append(yazi(lx + 2, ly + 5, '60°', A, 14))
g.append(yazi(cx, 244, '360° : 60° = 6 eş dilim', KK, 14))
g.append(yazi(350, 40, 'merkez açı', SOLUK, 13) + yazi(470, 40, 'dairenin kaçı', SOLUK, 13) + yazi(580, 40, 'alanı', SOLUK, 13))
for j, (a, p_, al) in enumerate((('360°', 'tamamı', 'πr²'), ('180°', '1/2', 'πr² : 2'), ('90°', '1/4', 'πr² : 4'), ('60°', '1/6', 'πr² : 6'))):
    y = 76 + j * 44
    g.append(f'<rect x="300" y="{y-24}" width="330" height="36" rx="7" fill="{AA if j == 3 else "#ecf9fb"}" stroke="#a9d6de"/>')
    g.append(yazi(350, y, a, K, 15) + yazi(470, y, p_, KK, 15) + yazi(580, y, al, A, 15))
S5 = svg(640, 254, *g)

assert P3 * 12 ** 2 / 8 == 54 and P3 * 9 ** 2 * Q(40, 360) == 27 and P3 * 10 ** 2 / 4 == 75 and 3 ** 2 * Q(40, 360) == 1 and Q(27) / (P3 * 36) == Q(90, 360)
B5 = kutu(5, 'Daire Diliminin Alanı', 'İki yarıçap ve aradaki yayla sınırlı bölge daire dilimidir. Alanı, merkez açısıyla doğru orantılıdır.',
    S5 + ff(f'dilimin alanı = πr² · {kesir("α", 360)}'),
    ornek(1, 'Yarıçapı 12 cm olan pizza 8 eş dilime ayrılıyor. Bir dilimin alanı kaç cm²’dir? (π = 3 alınız.)', ['3 · 12 · 12 = 432', '432 : 8'], '54 cm²'),
    ornek(2, 'r = 9 cm, merkez açısı 40° olan dilimin alanı kaç cm²’dir? (π = 3 alınız.)', [f'3 · 81 · {kesir(40, 360)} = 243 : 9'], '27 cm²'),
    dene('r = 10 cm, merkez açı 90° ise dilimin alanı kaç cm²’dir? (π = 3 alınız.)', '75 cm²')
    + dene('r = 3 cm, merkez açı 40° ise dilimin alanı kaç cm²’dir? (π’li yaz.)', 'π cm²')
    + dene('r = 6 cm olan dairede alanı 27 cm² olan dilimin merkez açısı kaç derecedir? (π = 3 alınız.)', '90°')
    + hata('90°’lik dilim dairenin kaçıdır?', '1/2', '1/4', 'Tam açı 180° değil, 360°’dir.'))


# ================= 6. Yamuk =================
g = []
# tamamlama
a_, c_, h_ = 180, 90, 90
x, y = 30, 140
g.append(yazi(225, 22, '1. yol: tamamla (iki eş yamuk)', K, 14.5))
g.append(cok([(x, y), (x + a_, y), (x + 50 + c_, y - h_), (x + 50, y - h_)]))
g.append(cok([(x + a_, y), (x + a_ + c_, y), (x + 50 + c_ + a_, y - h_), (x + 50 + c_, y - h_)], AA))
g.append(cz(x + 50, y - h_, x + 50, y, KK, 1.4, True) + dika(x + 50, y) + yazi(x + 62, y - 40, 'h', KK, 16))
g.append(yazi(x + a_ / 2, y + 20, 'a', KK, 16) + yazi(x + a_ + c_ / 2, y + 20, 'c', A, 16))
g.append(yazi(x + 50 + c_ / 2, y - h_ - 8, 'c', KK, 16) + yazi(x + 50 + c_ + a_ / 2, y - h_ - 8, 'a', A, 16))
g.append(yazi(500, 80, 'paralelkenarın tabanı a + c', KK, 14) + yazi(500, 106, 'yamuk onun yarısı', A, 14))
g.append(cz(10, 180, 650, 180, '#a9d6de'))
# parçalama
x, y = 60, 320
g.append(yazi(225, 204, '2. yol: parçala (iki üçgen)', K, 14.5))
g.append(cok([(x, y), (x + a_, y), (x + 50 + c_, y - h_)]))
g.append(cok([(x, y), (x + 50 + c_, y - h_), (x + 50, y - h_)], AA))
g.append(cz(x + 50, y - h_, x + 50, y, KK, 1.4, True) + dika(x + 50, y) + yazi(x + 40, y - 30, 'h', KK, 16))
g.append(yazi(x + a_ / 2, y + 20, 'a', KK, 16) + yazi(x + 50 + c_ / 2, y - h_ - 8, 'c', KK, 16))
g.append(yazi(480, 255, 'turkuaz üçgen: a · h : 2', K, 14.5) + yazi(480, 281, 'sarı üçgen: c · h : 2', A, 14.5) + yazi(480, 307, 'topla: (a + c) · h : 2', KK, 14.5))
S6 = svg(660, 346, *g)

assert Q((10 + 6) * 5, 2) == 40 and Q(54 * 2, 6) - 11 == 7 and Q((7 + 3) * 4, 2) == 20 and Q((12 + 8) * 7, 2) == 70 and Q(2 * 45, 9 + 6) == 6 and Q((9 + 5) * 4, 2) == 28
B6 = kutu(6, 'Yamuğun Alanı', 'Karşılıklı iki kenarı paralel olan dörtgen yamuktur. Paralel kenarlar tabanlar, aralarındaki dik uzaklık yüksekliktir.',
    S6 + ff(f'A = {kesir("(a + c) · h", 2)}'),
    ornek(1, 'Tabanları 10 cm ve 6 cm, yüksekliği 5 cm olan yamuğun alanı kaç cm²’dir?', ['(10 + 6) · 5 : 2'], '40 cm²'),
    ornek(2, 'Alanı 54 cm², yüksekliği 6 cm, bir tabanı 11 cm olan yamuğun öteki tabanı kaç cm’dir?', ['11 + c = 54 · 2 : 6 = 18'], '7 cm'),
    dene('Tabanları 7 cm ve 3 cm, yüksekliği 4 cm olan yamuğun alanı kaç cm²’dir?', '20 cm²')
    + dene('Tabanları 12 m ve 8 m, yüksekliği 7 m olan yamuk biçimli bahçe kaç m²’dir?', '70 m²')
    + dene('Alanı 45 cm², tabanları 9 cm ve 6 cm olan yamuğun yüksekliği kaç cm’dir?', '6 cm')
    + hata('Tabanları 9 ve 5 cm, yüksekliği 4 cm, yan kenarı 5 cm olan yamuk', '35 cm²', '28 cm²', 'Eğik yan kenar yükseklik değildir; h tabanlara diktir.'))


# ================= 7. Eşkenar dörtgen: taban × yükseklik =================
# kenar 5 birim, yatay kayma 3, yükseklik 4 (gerçek eşkenar dörtgen)
def kareli(x0, y0, sut, sat, b):
    return ''.join(cz(x0 + i * b, y0, x0 + i * b, y0 + sat * b, '#cfe6ea', 1) for i in range(sut + 1)) + \
        ''.join(cz(x0, y0 + j * b, x0 + sut * b, y0 + j * b, '#cfe6ea', 1) for j in range(sat + 1))


assert 3 ** 2 + 4 ** 2 == 5 ** 2
b = 28
g = [kareli(20, 20, 8, 4, b)]
y = 20 + 4 * b
g.append(cok([(20, y), (20 + 3 * b, 20), (20 + 3 * b, y)], AA))
g.append(cok([(20 + 3 * b, 20), (20 + 8 * b, 20), (20 + 5 * b, y), (20 + 3 * b, y)]))
g.append(dika(20 + 3 * b, y))
g.append(yazi(20 + 2.5 * b, y + 22, 'a', KK, 16) + yazi(20 + 3 * b + 12, 20 + 2 * b, 'h', KK, 16))
g.append(ok(264, 76))
x2 = 340
g.append(kareli(x2, 20, 8, 4, b))
g.append(cok([(x2 + 3 * b, 20), (x2 + 8 * b, 20), (x2 + 8 * b, y), (x2 + 3 * b, y)]))
g.append(cok([(x2 + 5 * b, y), (x2 + 8 * b, 20), (x2 + 8 * b, y)], AA))
g.append(yazi(x2 + 5.5 * b, y + 22, 'a', KK, 16) + yazi(x2 + 8 * b + 14, 20 + 2 * b, 'h', KK, 16))
g.append(yazi(132, y + 50, 'eşkenar dörtgen (4 kenarı eşit)', KK, 13.5) + yazi(x2 + 5.5 * b, y + 50, 'dikdörtgen (aynı alan)', KK, 13.5))
S7 = svg(600, 192, *g)

assert 8 * 6 == 48 and Q(40, 4) * 7 == 70 and 9 * 5 == 45 and Q(63, 9) == 7 and Q(24, 4) * 4 == 24
B7 = kutu(7, 'Eşkenar Dörtgen: Taban × Yükseklik', 'Eşkenar dörtgen bir paralelkenardır. Kenardaki üçgeni öbür yana taşırsan dikdörtgen olur.',
    S7 + ff('A = a · h') + not_('a: bir kenar, h: o kenara ait yükseklik'),
    ornek(1, 'Bir kenarı 8 cm, yüksekliği 6 cm olan eşkenar dörtgenin alanı kaç cm²’dir?', ['8 · 6'], '48 cm²'),
    ornek(2, 'Çevresi 40 cm, yüksekliği 7 cm olan eşkenar dörtgen karonun alanı kaç cm²’dir?', ['a = 40 : 4 = 10', '10 · 7'], '70 cm²'),
    dene('Kenarı 9 cm, yüksekliği 5 cm olan eşkenar dörtgenin alanı kaç cm²’dir?', '45 cm²')
    + dene('Alanı 63 cm², kenarı 9 cm olan eşkenar dörtgenin yüksekliği kaç cm’dir?', '7 cm')
    + dene('Çevresi 24 cm, yüksekliği 4 cm olan eşkenar dörtgenin alanı kaç cm²’dir?', '24 cm²')
    + hata('Kenarı 10 cm, yüksekliği 8 cm olan eşkenar dörtgen', '10 · 10 = 100', '10 · 8 = 80', 'Kare değilse kenarı kendisiyle çarpamazsın.'))


# ================= 8. Eşkenar dörtgen: köşegenler =================
def esk(cx, cy, p, q, dolgu=KA):
    return cok([(cx - p, cy), (cx, cy - q), (cx + p, cy), (cx, cy + q)], dolgu, KK, 2)


cx, cy, p_, q_ = 170, 120, 140, 90
g = [cok([(cx - p_, cy - q_), (cx + p_, cy - q_), (cx + p_, cy + q_), (cx - p_, cy + q_)], '#fff4d6', A, 2)]
g.append(esk(cx, cy, p_, q_))
g.append(cz(cx - p_, cy, cx + p_, cy) + cz(cx, cy - q_, cx, cy + q_) + dika(cx, cy))
for i, (sx, sy) in enumerate(((-1, -1), (1, -1), (-1, 1), (1, 1)), 1):
    g.append(yazi(cx + sx * p_ * .28, cy + sy * q_ * .3 + 5, str(i), KK, 15))
    g.append(yazi(cx + sx * p_ * .74, cy + sy * q_ * .72 + 5, str(i), A, 15))
g.append(yazi(cx, cy + q_ + 24, 'köşegen e', KK, 15))
g.append(f'<text x="{cx+p_+20}" y="{cy}" transform="rotate(90 {cx+p_+20} {cy})" text-anchor="middle" font-family="DejaVu Sans" font-size="15" font-weight="700" fill="{KK}">köşegen f</text>')
g.append(yazi(485, 68, 'Dikdörtgen: e · f', A, 16) + yazi(485, 100, 'İçeride 4 üçgen (1, 2, 3, 4)', KK, 14))
g.append(yazi(485, 124, 'dışarıda eşleri 4 üçgen.', KK, 14) + yazi(485, 164, 'Eşkenar dörtgen,', K, 16) + yazi(485, 188, 'dikdörtgenin yarısıdır.', K, 16))
S8 = svg(620, 244, *g)

assert Q(12 * 9, 2) == 54 and Q(2 * 40, 10) == 8 and Q(14 * 6, 2) == 42 and Q(2 * 30, 5) == 12 and Q(8 * (2 * 8), 2) == 64 and Q(8 * 6, 2) == 24
B8 = kutu(8, 'Eşkenar Dörtgen: Köşegenler', 'Karşılıklı köşeleri birleştiren doğru parçası köşegendir. Eşkenar dörtgende köşegenler birbirini dik ortalar.',
    S8 + ff(f'A = {kesir("e · f", 2)}') + not_('e ve f: köşegen uzunlukları'),
    ornek(1, 'Köşegenleri 12 cm ve 9 cm olan eşkenar dörtgenin alanı kaç cm²’dir?', ['12 · 9 : 2'], '54 cm²'),
    ornek(2, 'Alanı 40 cm², bir köşegeni 10 cm olan eşkenar dörtgenin öteki köşegeni kaç cm’dir?', ['10 · f = 80'], '8 cm'),
    dene('Köşegenleri 14 cm ve 6 cm olan eşkenar dörtgenin alanı kaç cm²’dir?', '42 cm²')
    + dene('Alanı 30 m², bir köşegeni 5 m ise öteki köşegeni kaç m’dir?', '12 m')
    + dene('Bir köşegeni 8 cm, öteki bunun 2 katı olan eşkenar dörtgenin alanı kaç cm²’dir?', '64 cm²')
    + hata('Köşegenleri 8 cm ve 6 cm olan eşkenar dörtgen', '48 cm²', '24 cm²', '8 · 6 dikdörtgenin alanıdır; yarısını almalısın.'))


# ================= 9. Günlük hayat =================
g = []
g.append(yazi(105, 22, 'Havuz', K, 16) + daire(105, 120, 78, '#bfe6f2', KK, 2) + daire(105, 120, 88, 'none', A, 4))
g.append(cz(105, 120, 183, 120) + daire(105, 120, 3, KK) + yazi(144, 112, 'r') + yazi(105, 232, 'taban: alan, kenar: uzunluk', KK, 12.5))
g.append(yazi(325, 22, 'Uçurtma', K, 16))
g.append(cok([(325, 40), (385, 115), (325, 190), (265, 115)], AA, KK, 2) + cz(265, 115, 385, 115) + cz(325, 40, 325, 190) + dika(325, 115))
g.append(cz(325, 190, 345, 212, A, 2) + yazi(325, 232, 'çıtalar: köşegenler', KK, 12.5))
g.append(yazi(540, 22, 'Döner kapı (üstten)', K, 16) + daire(540, 120, 80, '#ecf9fb', KK, 2))
g.append(dilim(540, 120, 80, 0, 90, KA))
for a in (0, 90, 180, 270):
    g.append(cz(540, 120, *nok(540, 120, 80, a), KK, 4))
g.append(yazi(540, 232, '4 kanat: 4 eş daire dilimi', KK, 12.5))
S9 = svg(650, 242, *g)

assert P3 * 8 == 24 and P3 * 4 ** 2 == 48 and P3 * 2 ** 2 / 4 == 3 and Q(60 * 40, 2) == 1200 and P314 * 5 ** 2 == Q('78.5') and 2 * P3 * Q('1.5') / 4 == Q('2.25')
B9 = kutu(9, 'Günlük Hayat Problemleri', 'Önce şekli tanı, sonra ne istendiğine bak: çit, şerit, yol → uzunluk; boyama, kaplama, zemin → alan.',
    S9 + not_('Birimleri kontrol et: uzunluk m ya da cm; alan m² ya da cm².'),
    ornek(1, 'Çapı 8 m olan havuzun tabanı kaç m²’dir? (π = 3 alınız.)', ['r = 4 m', '3 · 4 · 4'], '48 m²'),
    ornek(2, 'Yarıçapı 2 m olan 4 eş kanatlı döner kapıda iki kanat arasındaki zemin kaç m²’dir? (π = 3 alınız.)', ['3 · 2 · 2 = 12', '12 : 4'], '3 m²'),
    dene('Eşkenar dörtgen biçimli uçurtmanın çıtaları 60 cm ve 40 cm. Kaç cm² kâğıt kaplar?', '1200 cm²')
    + dene('Yarıçapı 5 m olan dairesel havuzun üstünü örten branda kaç m²’dir? (π = 3,14 alınız.)', '78,5 m²')
    + dene('Kanadı 1,5 m olan 4 kanatlı kapı çeyrek tur dönünce kanadın ucu kaç m yol alır? (π = 3 alınız.)', '2,25 m')
    + hata('Çapı 6 m olan havuzun tabanı (π = 3)', '3 · 6 · 6 = 108', '3 · 3 · 3 = 27', 'Formülde çap değil, yarıçap kullanılır.'))

yaz(D, PID, 'Daire ve Dörtgen Alanları', 'Daire ve Dörtgenler – Konu Özeti',
    ['Daire alanı', 'Yay uzunluğu', 'Daire dilimi', 'Yamuk', 'Eşkenar dörtgen'],
    '', 'DAİRE VE DÖRTGEN ALANLARI', [[B1], [B2], [B3], [B4], [B5], [B6], [B7], [B8], [B9]], sinav='', ders='7. Sınıf Matematik', tema='lgs')
