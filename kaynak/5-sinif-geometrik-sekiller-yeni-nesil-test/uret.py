"""5. Sınıf Geometrik Şekiller yeni nesil test (20 soru, 4 şık). Kullanım: python3 uret.py  ->  test.html
Her cevap, şekli de çizen soru verilerinden hesaplanır; dört şıktan yalnız birinin doğru olduğu assert ile denetlenir."""
import os, sys, math
from collections import Counter
from itertools import combinations
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.dont_write_bytecode = True
from ayt_ozet import TEMALAR

PID = '5-sinif-geometrik-sekiller-yeni-nesil-test'
K, KK, DOLGU, ACIK, KOYU = '#007A91', '#00525F', '#d4eef2', '#ecf9fb', '#222'
A, AA, SOLUK = '#a86400', '#ffe6a8', '#5f7378'


# ---------- SVG ----------
def svg(w, h, *g, gen=None):
    """gen: sayfaya sığdırmak için çizimin gösterim genişliği."""
    gen = gen or w
    assert gen <= 322
    return f'<svg viewBox="0 0 {w} {h}" width="{gen}" height="{h * gen / w:.0f}">{"".join(g)}</svg>'


def yazi(x, y, m, boy=15, renk=KK, hiza='middle'):
    return (f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{hiza}" font-family="DejaVu Sans" font-size="{boy}" '
            f'font-weight="700" fill="{renk}">{m}</text>')


def cz(a, b, c, d, renk=KOYU, kal=2.2, kesik=False):
    ek = ' stroke-dasharray="5 4"' if kesik else ''
    return f'<line x1="{a:.1f}" y1="{b:.1f}" x2="{c:.1f}" y2="{d:.1f}" stroke="{renk}" stroke-width="{kal}" stroke-linecap="round"{ek}/>'


def dik(x, y, w, h, dolgu=DOLGU, renk=KK, kal=1.6, rx=0):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{dolgu}" stroke="{renk}" stroke-width="{kal}"/>'


def cok(ps, dolgu=DOLGU, renk=KK, kal=2.2):
    return (f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in ps)}" fill="{dolgu}" stroke="{renk}" '
            f'stroke-width="{kal}" stroke-linejoin="round"/>')


def daire(x, y, r, dolgu=KOYU, renk=None, kal=1.6):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{dolgu}" stroke="{renk or dolgu}" stroke-width="{kal}"/>'


def yon(cx, cy, r, a):
    return cx + r * math.cos(math.radians(a)), cy - r * math.sin(math.radians(a))


def ok(x, y, a, renk=KOYU, b=10):
    p, q = yon(x, y, b, a + 155), yon(x, y, b, a - 155)
    return f'<path d="M{x:.1f} {y:.1f}L{p[0]:.1f} {p[1]:.1f}L{q[0]:.1f} {q[1]:.1f}Z" fill="{renk}"/>'


def dilim(cx, cy, r, a1, a2, dolgu=DOLGU, renk=K):
    p, q = yon(cx, cy, r, a1), yon(cx, cy, r, a2)
    return (f'<path d="M{cx:.1f} {cy:.1f}L{p[0]:.1f} {p[1]:.1f}A{r} {r} 0 {1 if a2 - a1 > 180 else 0} 0 {q[0]:.1f} {q[1]:.1f}Z" '
            f'fill="{dolgu}" stroke="{renk}" stroke-width="1.5"/>')


def aci_yazi(cx, cy, r, a1, a2, m, renk=KK, boy=15):
    x, y = yon(cx, cy, r, (a1 + a2) / 2)
    return yazi(x, y + boy * .36, m, boy, renk)


def dikisaret(x, y, a1, b=13):
    p, r = yon(x, y, b, a1), yon(x, y, b, a1 + 90)
    q = (p[0] + r[0] - x, p[1] + r[1] - y)
    return f'<path d="M{p[0]:.1f} {p[1]:.1f}L{q[0]:.1f} {q[1]:.1f}L{r[0]:.1f} {r[1]:.1f}" fill="none" stroke="{KOYU}" stroke-width="1.6"/>'


def aci(a, b, c):
    """b köşesindeki açının ölçüsü (noktalardan)."""
    u, v = (a[0] - b[0], a[1] - b[1]), (c[0] - b[0], c[1] - b[1])
    return math.degrees(math.acos((u[0] * v[0] + u[1] * v[1]) / math.hypot(*u) / math.hypot(*v)))


def ucgen(x0, y0, w, al, be):
    """tabanı yatay üçgen: sol açı al, sağ açı be. -> A, B, C"""
    t1, t2 = math.tan(math.radians(al)), math.tan(math.radians(be))
    x = w * t2 / (t1 + t2)
    C = (x0 + x, y0 - x * t1)
    a, b = (x0, y0), (x0 + w, y0)
    assert abs(aci(C, a, b) - al) < .01 and abs(aci(a, b, C) - be) < .01
    return a, b, C


def dg(m):
    return f'<span class="dg">{m}</span>'


# ---------- soru kaydı ----------
SORU = []


def ekle(metin, sekil, sor, siklar, dogru, cozum, senaryo=False, sirali=True):
    """siklar: [(yazı, değer)]; dogru: soru verilerinden hesaplanan değer; yalnız bir şık ona eşit olmalı."""
    n = len(SORU) + 1
    assert len(siklar) == 4 and len({s for s, _ in siklar}) == 4, n
    degerler = [d for _, d in siklar]
    uyan = [i for i, d in enumerate(degerler) if d == dogru]
    assert len(uyan) == 1, (n, uyan)
    if sirali:
        assert all(a < b for a, b in zip(degerler, degerler[1:])), (n, 'şıklar sıralı değil')
    SORU.append(dict(metin=metin, sekil=sekil, sor=sor, sik=[s for s, _ in siklar], harf='ABCD'[uyan[0]],
                     cozum=cozum, senaryo=senaryo))


def say(*v):
    return [(str(x), x) for x in v]


def der(*v):
    return [(f'{x}°', x) for x in v]


# ===== 1 ışın gösterimi =====
bas_h, yon_h = 'K', 'L'          # ışın K'den başlar, L'den geçer
xk, xl = 66, 188
s = svg(320, 62, cz(xk, 36, 282, 36, K, 3.4), ok(292, 36, 0, K, 15), daire(xk, 36, 6), daire(xl, 36, 6),
        yazi(xk, 20, bas_h, 17), yazi(xl, 20, yon_h, 17))
ekle('Aşağıda bir ucu olan, öbür yönde sürekli uzayan bir şekil çizilmiştir.', s, 'Bu şeklin gösterimi hangisidir?',
     [('[KL', ('ışın', 'K')), ('[LK', ('ışın', 'L')), ('[KL]', ('parça', 'K')), (dg('KL'), ('doğru', 'K'))],
     ('ışın', bas_h), 'Şekil K’den başlayıp L yönünde uzayan ışındır: [KL', sirali=False)

# ===== 2 saatlerde dik açı =====
saatler = {'K': 2, 'L': 5, 'M': 6, 'N': 9}


def saat(cx, cy, h, ad):
    g = [daire(cx, cy, 36, '#fff', KK, 3)]
    for i in range(12):
        g.append(cz(*yon(cx, cy, 33, i * 30), *yon(cx, cy, 27 if i % 3 == 0 else 30, i * 30), KK, 1.6))
    g.append(cz(cx, cy, *yon(cx, cy, 17, 90 - 30 * h), A, 4.6) + cz(cx, cy, *yon(cx, cy, 28, 90), KOYU, 2.4) + daire(cx, cy, 3.5))
    g.append(yazi(cx, cy + 56, ad + ' saati', 12))
    return ''.join(g)


def saat_acisi(h):
    a = (30 * h) % 360
    return min(a, 360 - a)


s = svg(320, 100, *[saat(40 + i * 80, 40, h, ad) for i, (ad, h) in enumerate(saatler.items())])
ekle('Saatlerde uzun kol yelkovan, kısa kol akreptir. Dört saat farklı zamanları gösteriyor.', s,
     'Hangi saatte akrep ile yelkovan arasındaki açı dik açıdır?',
     [(ad, saat_acisi(h) == 90) for ad, h in saatler.items()], True,
     'N saatinde (9.00) kollar arasında 90°’lik açı vardır.', sirali=False)

# ===== 3 paralel sokak (senaryo) =====
sokak = {'Gül': ((14, 150), 38), 'Nar': ((150, 10), 90), 'Ihlamur': ((14, 34), -14), 'Menekşe': ((76, 181), 12)}
lale = ((14, 108), 12)


def cadde(p, a, L, ad, renk, yx, yy):
    b = yon(*p, L, a)
    return (cz(*p, *b, '#c9dfe3', 13) + cz(*p, *b, renk, 2.4) + yazi(yx, yy, ad + ' Sk.', 12, renk))


s = svg(320, 202, dik(2, 2, 316, 198, '#f7fbf4', '#c4e3e8', 1.4, 10),
        cadde(lale[0], lale[1], 292, 'Lale', A, 276, 36),
        cadde(*sokak['Gül'], 170, 'Gül', KK, 34, 172),
        cadde(sokak['Nar'][0], -90, 182, 'Nar', KK, 179, 18),
        cadde(*sokak['Ihlamur'], 296, 'Ihlamur', KK, 42, 26),
        cadde(*sokak['Menekşe'], 232, 'Menekşe', KK, 276, 165))
paralel = [ad for ad, (_, a) in sokak.items() if (a - lale[1]) % 180 == 0]
ekle('Bir mahallenin krokisinde sokaklar düz çizgilerle gösterilmiştir.', s,
     'Hangi sokak Lale Sokağı’na paraleldir?', [(ad, ad) for ad in ['Menekşe', 'Gül', 'Nar', 'Ihlamur']], paralel[0],
     'Menekşe Sokağı ile Lale Sokağı arasındaki uzaklık hep aynıdır; bu iki sokak kesişmez.', senaryo=True, sirali=False)

# ===== 4 dönme dolap (senaryo) =====
yari = 9
cx, cy, r = 160, 100, 76
g = [cz(cx, cy, cx - 50, 204, KK, 5), cz(cx, cy, cx + 50, 204, KK, 5), cz(70, 204, 250, 204, KK, 3), daire(cx, cy, r, 'none', K, 4)]
for i in range(8):
    p = yon(cx, cy, r, i * 45 + 22.5)
    g.append(cz(cx, cy, *p, '#7fb3bd', 1.6) + dik(p[0] - 9, p[1] - 6, 18, 15, AA, A, 1.8, 4))
g.append(cz(cx, cy, *yon(cx, cy, r, 22.5), A, 3.4) + daire(cx, cy, 6) + yazi(cx + 42, cy - 25, f'{yari} m', 15, A))
s = svg(320, 210, *g, gen=284)
ekle(f'Çember biçimindeki bir dönme dolapta her kabin, merkeze {yari} m uzunluğunda bir kolla bağlıdır.', s,
     'Tam karşılıklı duran iki kabinin bağlantı noktaları arası kaç metredir?', say(9, 18, 27, 36), 2 * yari,
     f'Aradaki uzaklık çaptır: 2 × {yari} = {2 * yari} m', senaryo=True)

# ===== 5 makas (senaryo) =====
ag = 35
cx, cy = 150, 70
g = []
for a in (ag / 2, -ag / 2):
    uc_ = yon(cx, cy, 128, a)
    sap = yon(cx, cy, 92, a + 180)
    g.append(cz(cx, cy, *uc_, '#8aa3a9', 8) + cz(cx, cy, *sap, KK, 8))
    h = yon(cx, cy, 112, a + 180)
    g.append(f'<circle cx="{h[0]:.1f}" cy="{h[1]:.1f}" r="21" fill="none" stroke="{KK}" stroke-width="8"/>')
g.append(daire(cx, cy, 6, AA, A, 2))
g.append(f'<path d="M{yon(cx,cy,52,ag/2)[0]:.1f} {yon(cx,cy,52,ag/2)[1]:.1f}A52 52 0 0 1 {yon(cx,cy,52,-ag/2)[0]:.1f} {yon(cx,cy,52,-ag/2)[1]:.1f}" fill="none" stroke="{A}" stroke-width="2.4"/>')
g.append(yazi(cx + 74, cy + 5, f'{ag}°', 15, A))
g.append(f'<path d="M{yon(cx,cy,46,180-ag/2)[0]:.1f} {yon(cx,cy,46,180-ag/2)[1]:.1f}A46 46 0 0 0 {yon(cx,cy,46,180+ag/2)[0]:.1f} {yon(cx,cy,46,180+ag/2)[1]:.1f}" fill="none" stroke="{A}" stroke-width="2.4"/>')
g.append(yazi(cx - 62, cy + 6, '?', 18, A))
s = svg(300, 140, *g)
ekle(f'Bir makasın kolları düz birer doğru gibidir. Kesen uçlar arasındaki açı {ag}°’dir.', s,
     'Sapların arasında kalan ve “?” ile gösterilen açı kaç derecedir?', der(35, 55, 145, 325), ag,
     f'İki açı ters açıdır, ölçüleri eşittir: {ag}°', senaryo=True)

# ===== 6 dikme (kareli kâğıt) =====
P = (8, 1)
ayak = {'A': 2, 'B': 4, 'C': 6, 'D': 8}
X, Y = lambda i: 20 + i * 28, lambda j: 14 + j * 28
g = [cz(X(i), Y(0), X(i), Y(5), '#c4e3e8', 1) for i in range(11)] + [cz(X(0), Y(j), X(10), Y(j), '#c4e3e8', 1) for j in range(6)]
g.append(cz(6, Y(4), 312, Y(4), K, 3.4) + ok(318, Y(4), 0, K) + ok(2, Y(4), 180, K) + yazi(X(0) + 6, Y(4) - 8, 'd', 16))
for ad, i in ayak.items():
    g.append(cz(X(P[0]), Y(P[1]), X(i), Y(4), KOYU, 2) + daire(X(i), Y(4), 5) + yazi(X(i), Y(4) + 22, ad, 15))
g.append(daire(X(P[0]), Y(P[1]), 6, A) + yazi(X(P[0]), Y(P[1]) - 9, 'P', 16, A))
s = svg(320, 156, *g)
ekle('Kareli kâğıtta d doğrusu yatay çizgi üzerindedir. P noktasından d doğrusuna dört doğru parçası çizilmiştir.', s,
     'Bunlardan hangisi P’den d’ye indirilen dikmedir?', [(f'[P{ad}]', i - P[0] == 0) for ad, i in ayak.items()], True,
     '[PD] dikey kare çizgisi üzerindedir; d ile 90° yapar.', sirali=False)

# ===== 7 yan yana üç düğme =====
r_cm, adet = 3, 3
g = []
for i in range(adet):
    x = 61 + i * 98
    g.append(daire(x, 58, 49, DOLGU, KK, 2.4) + daire(x, 58, 3.5))
g.append(cz(61, 58, 110, 58, A, 3) + yazi(86, 50, f'{r_cm} cm', 13, A))
g.append(cz(12, 132, 306, 132, KOYU, 1.4) + cz(12, 124, 12, 140, KOYU, 1.4) + cz(306, 124, 306, 140, KOYU, 1.4) + yazi(159, 156, '?', 18))
s = svg(320, 162, *g)
ekle('Yarıçapları eşit üç yuvarlak düğme, birbirine değecek biçimde yan yana dizilmiştir.', s,
     'Dizinin bir ucundan öbür ucuna uzaklık kaç santimetredir?', say(9, 12, 18, 36), adet * 2 * r_cm,
     f'Bir düğmenin çapı 2 × {r_cm} = 6 cm; {adet} × 6 = 18 cm')

# ===== 8 doğru parçası sayısı =====
noktalar = {'A': 30, 'B': 100, 'C': 200, 'D': 290}
s = svg(320, 56, cz(6, 32, 314, 32, K, 3), ok(320, 32, 0, K), ok(0, 32, 180, K),
        *[daire(x, 32, 5.5) + yazi(x, 18, ad, 16) for ad, x in noktalar.items()])
ekle('Bir doğru üzerinde A, B, C ve D noktaları işaretlenmiştir.', s,
     'İki ucu da bu noktalardan olan kaç farklı doğru parçası vardır?', say(3, 4, 5, 6), len(list(combinations(noktalar, 2))),
     '[AB], [AC], [AD], [BC], [BD], [CD]: 6 tane')

# ===== 9 marangoz (senaryo) =====
parca = 28
cx, cy = 74, 178
g = [dik(cx, 18, 196, 160, '#f6dfb4', '#8a5a00', 2.4)]
u = yon(cx, cy, 196 / math.cos(math.radians(parca)), parca)
g.append(dilim(cx, cy, 70, 0, parca, AA, A) + dilim(cx, cy, 54, parca, 90, '#fff', K))
g.append(cz(cx, cy, *u, KOYU, 2.4, True) + dikisaret(cx, cy, 0, 15))
g.append(aci_yazi(cx, cy, 98, 0, parca, f'{parca}°', KOYU) + aci_yazi(cx, cy, 78, parca, 90, '?', KOYU, 19))
s = svg(320, 190, *g)
ekle(f'Bir marangoz, tahtanın dik köşesinden bir kesim çizgisi çiziyor. Çizginin bir kenarla yaptığı açı {parca}°’dir.', s,
     'Çizginin öbür kenarla yaptığı açı kaç derecedir?', der(52, 62, 72, 152), 90 - parca,
     f'İki açı tümlerdir: 90 − {parca} = {90 - parca}°', senaryo=True)

# ===== 10 altıgen: köşe + köşegen =====
ps = [(110, 26), (218, 34), (278, 100), (228, 168), (106, 174), (46, 96)]
ad6 = 'ABCDEF'
g = [cok(ps)]
for h, p in zip(ad6, ps):
    dx = -15 if p[0] < 110 else 15 if p[0] > 200 else 0
    dy = -8 if p[1] < 50 else 18 if p[1] > 150 else 5
    g.append(daire(*p, 5) + yazi(p[0] + dx, p[1] + dy, h, 16))
s = svg(320, 196, *g)
n = len(ps)
kosegen_A = [j for j in range(n) if j != 0 and (j - 0) % n not in (1, n - 1)]
ekle('Şekilde ABCDEF çokgeni verilmiştir.', s,
     'Bu çokgenin köşe sayısı ile A köşesinden çizilebilen köşegen sayısının toplamı kaçtır?', say(8, 9, 10, 12), n + len(kosegen_A),
     f'6 köşe; A’dan [AC], [AD], [AE] köşegenleri çizilir: 6 + 3 = 9')

# ===== 11 komşu açılar =====
isin = {'A': 0, 'B': 40, 'C': 100, 'D': 150}
cx, cy = 150, 162
g = []
for ad, a in isin.items():
    p = yon(cx, cy, 126, a)
    g.append(cz(cx, cy, *p, KOYU, 2.4) + ok(*yon(cx, cy, 132, a), a, KOYU, 11))
    q = yon(cx, cy, 146 if a in (0, 150) else 142, a)
    g.append(yazi(q[0], q[1] + (-4 if a in (0, 150) else 3), ad, 16))
g.append(daire(cx, cy, 5.5) + yazi(cx, cy + 21, 'O', 16))
s = svg(312, 188, *g, gen=276)


def komsu(p, q):
    ortak = set(p) & set(q)
    a1, a2 = sorted(isin[h] for h in p)
    b1, b2 = sorted(isin[h] for h in q)
    return len(ortak) == 1 and min(a2, b2) <= max(a1, b1)


cift = [('AB', 'BC'), ('AB', 'CD'), ('AC', 'BD'), ('AC', 'AB')]
ekle('O noktasından başlayan dört ışın aşağıdaki gibi çizilmiştir.', s, 'Hangi iki açı komşu açıdır?',
     [(f'{p[0]}O{p[1]} ile {q[0]}O{q[1]}', komsu(p, q)) for p, q in cift], True,
     'AOB ile BOC: köşeleri ve [OB kolu ortaktır, iç bölgeleri üst üste gelmez.', sirali=False)


# ===== açıölçer çizimi =====
def acioler(cx, cy, r, kollar, iki=True):
    g = [f'<path d="M{cx-r} {cy+10}V{cy}A{r} {r} 0 0 1 {cx+r} {cy}V{cy+10}Z" fill="{ACIK}" stroke="{KK}" stroke-width="1.8"/>']
    for t in range(0, 181, 5):
        g.append(cz(*yon(cx, cy, r, t), *yon(cx, cy, r - (9 if t % 10 == 0 else 5), t), KK, 1))
    yz = []
    for t in range(0, 181, 10):
        d1, d2 = yon(cx, cy, r - 17, t), yon(cx, cy, r - 34, t)
        dy = -2 if t in (0, 180) else 4
        h = '<text stroke="#ecf9fb" stroke-width="3" paint-order="stroke" '
        if iki:
            yz.append(yazi(d1[0], d1[1] + dy, str(180 - t), 9, SOLUK).replace('<text ', h))
            yz.append(yazi(d2[0], d2[1] + dy, str(t), 8, K).replace('<text ', h))
        else:
            yz.append(yazi(d1[0], d1[1] + dy, str(t), 9, K).replace('<text ', h))
    for a, ad in kollar:
        g.append(cz(cx, cy, *yon(cx, cy, r + 10, a), KOYU, 2.6) + ok(*yon(cx, cy, r + 17, a), a, KOYU, 11))
    g += yz
    for a, ad in kollar:
        p = yon(cx, cy, r + (27 if a in (0, 180) else 24), a)
        g.append(yazi(p[0], p[1] + (20 if a in (0, 180) else 4), ad, 15))
    g.append(daire(cx, cy, 5) + yazi(cx, cy + 26, 'O', 15))
    return ''.join(g)


# ===== 12 açıölçer, sol sıfırdan =====
ka, kb = 180, 55
s = svg(322, 196, acioler(166, 166, 132, [(ka, 'K'), (kb, 'L')]))
ekle('KOL açısı açıölçerle ölçülüyor. Açıölçerin merkezi O köşesindedir.', s, 'KOL açısı kaç derecedir?',
     der(55, 65, 125, 135), ka - kb,
     '[OK soldaki 0’dadır; o ölçekte [OL 125’i gösterir.')

# ===== 13 doğru üzerinde üç açı =====
a1, a3 = 40, 65
orta = 180 - a1 - a3
cx, cy = 160, 126
g = [dilim(cx, cy, 52, 0, a1, AA, A), dilim(cx, cy, 44, a1, 180 - a3, DOLGU, K), dilim(cx, cy, 52, 180 - a3, 180, AA, A),
     cz(10, cy, 310, cy, KOYU, 2.6)]
for t in (a1, 180 - a3):
    g.append(cz(cx, cy, *yon(cx, cy, 118, t), KOYU, 2.6))
g.append(daire(cx, cy, 5.5))
g.append(aci_yazi(cx, cy, 76, 0, a1, f'{a1}°') + aci_yazi(cx, cy, 68, a1, 180 - a3, '?', KOYU, 19) + aci_yazi(cx, cy, 76, 180 - a3, 180, f'{a3}°'))
s = svg(320, 138, *g, gen=284)
ekle('Bir doğrunun üzerindeki noktadan iki ışın çizilerek üç açı oluşturulmuştur.', s, '“?” ile gösterilen açı kaç derecedir?',
     der(25, 75, 105, 115), orta, f'Üç açı bir doğru açı eder: 180 − {a1} − {a3} = {orta}°')

# ===== 14 çiçeklik (senaryo) =====
kenar, sira, ks = 3, 2, 5
ps = [yon(150, 98, 84, 90 + i * 360 / ks) for i in range(ks)]
g = [cok(ps, '#e4f3dc', '#8a5a00', 4)]
for p in ps:
    g.append(daire(*p, 6, '#8a5a00'))
for i in range(12):
    p = (150 + (i % 4) * 26 - 39, 78 + (i // 4) * 28)
    g.append(daire(*p, 8, AA, A, 1.6) + daire(*p, 2.6, A))
m = ((ps[0][0] + ps[4][0]) / 2, (ps[0][1] + ps[4][1]) / 2)
g.append(yazi(m[0] + 10, m[1] - 4, f'{kenar} m', 15, KOYU, 'start'))
s = svg(300, 178, *g)
ekle(f'Düzgün beşgen biçimindeki bir çiçekliğin bir kenarı {kenar} m’dir. Çevresine {sira} sıra ip gerilecektir.', s,
     'Bunun için kaç metre ip gerekir?', say(6, 15, 18, 30), sira * ks * kenar,
     f'Kenarlar eşittir: {ks} × {kenar} = {ks * kenar} m; {sira} sıra için {sira * ks * kenar} m', senaryo=True)

# ===== 15 açıölçer, iki kol da sıfırda değil =====
ma, mb = 20, 95
s = svg(320, 196, acioler(160, 164, 130, [(ma, 'M'), (mb, 'N')], iki=False))
ekle('MON açısının kollarından hiçbiri açıölçerin 0 çizgisine denk getirilmemiştir.', s, 'MON açısı kaç derecedir?',
     der(20, 75, 95, 115), mb - ma, f'İki kolun gösterdiği sayıların farkı alınır: {mb} − {ma} = {mb - ma}°')

# ===== 16 ters açının komşuları =====
v = 118
cx, cy = 160, 78
t = 180 - v       # iki doğru: yatay ve t derecelik
g = [dilim(cx, cy, 36, t, 180, DOLGU, K), dilim(cx, cy, 30, 0, t, AA, A), dilim(cx, cy, 30, 180, 180 + t, AA, A),
     cz(24, cy, 296, cy, KOYU, 2.6), cz(*yon(cx, cy, 84, t), *yon(cx, cy, 84, t + 180), KOYU, 2.6), daire(cx, cy, 5)]
g.append(aci_yazi(cx, cy, 56, t, 180, f'{v}°') + aci_yazi(cx, cy, 52, 0, t, '?', KOYU, 18) + aci_yazi(cx, cy, 52, 180, 180 + t, '?', KOYU, 18))
s = svg(320, 156, *g)
ekle(f'İki doğru kesişiyor. Oluşan açılardan biri {v}°’dir.', s, '“?” ile gösterilen iki açının toplamı kaç derecedir?',
     der(62, 118, 124, 236), 2 * (180 - v), f'Her biri 180 − {v} = {180 - v}°; toplamları {2 * (180 - v)}°')

# ===== 17 iki çemberle üçgen =====
ab, ra, rb = 7, 5, 4
br = 24
a, b = (84, 112), (84 + ab * br, 112)
x = (ra ** 2 - rb ** 2 + ab ** 2) / (2 * ab)
C = (a[0] + x * br, a[1] - math.sqrt(ra ** 2 - x ** 2) * br)
g = [daire(*a, ra * br, 'none', K, 1.8).replace('fill="none"', 'fill="none"'), daire(*b, rb * br, 'none', A, 1.8), cok([a, b, C], DOLGU)]
for p, h, dx, dy in ((a, 'A', -12, 5), (b, 'B', 12, 5), (C, 'C', 0, -11)):
    g.append(daire(*p, 5) + yazi(p[0] + dx, p[1] + dy, h, 16).replace('<text ', '<text stroke="#fff" stroke-width="5" paint-order="stroke" '))
# görünüm: iki tam çember
xmin, xmax = a[0] - ra * br, b[0] + rb * br
ymin, ymax = a[1] - ra * br, a[1] + ra * br
s = (f'<svg viewBox="{xmin - 6} {ymin - 6} {xmax - xmin + 12} {ymax - ymin + 12}" width="300" '
     f'height="{300 * (ymax - ymin + 12) / (xmax - xmin + 12):.0f}">{"".join(g)}</svg>')
s = s.replace('font-size="16"', 'font-size="21"').replace('font-size="12.5"', 'font-size="16"')
ekle(f'A merkezli çemberin yarıçapı {ra} cm, B merkezli çemberin yarıçapı {rb} cm’dir. |AB| = {ab} cm’dir.', s,
     'ABC üçgeninin kenar uzunluklarının toplamı kaç santimetredir?', say(9, 11, 12, 16), ab + ra + rb,
     f'|AC| = {ra} cm, |BC| = {rb} cm; {ab} + {ra} + {rb} = {ab + ra + rb} cm')

# ===== 18 çatı (senaryo) =====
taban = 35
a, b, C = ucgen(30, 100, 260, taban, taban)
g = [dik(58, 100, 204, 74, '#fdf3df', '#8a5a00', 2), dik(138, 124, 44, 50, '#d9b77a', '#8a5a00', 1.6),
     dik(76, 118, 38, 28, DOLGU), dik(206, 118, 38, 28, DOLGU), cok([a, b, C], '#f4c9b4', '#8c3b1c', 3)]
g.append(dilim(*a, 44, 0, taban, '#fff', '#8c3b1c') + aci_yazi(*a, 68, 0, taban, f'{taban}°', KOYU, 14))
g.append(aci_yazi(*C, 34, 180 + taban, 360 - taban, '?', KOYU, 19))
for p, q in ((a, C), (b, C)):
    m = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
    u = math.atan2(q[1] - p[1], q[0] - p[0])
    g.append(cz(m[0] - 8 * math.sin(u), m[1] + 8 * math.cos(u), m[0] + 8 * math.sin(u), m[1] - 8 * math.cos(u), KOYU, 2.4))
s = svg(320, 180, *g)
ekle(f'Bir evin çatısı ikizkenar üçgen biçimindedir. İşaretli kenarlar eşittir ve bir taban açısı {taban}°’dir.', s,
     'Çatının tepesindeki açı kaç derecedir?', der(35, 70, 110, 145), 180 - 2 * taban,
     f'Taban açıları eşittir: 180 − {taban} − {taban} = {180 - 2 * taban}°', senaryo=True)

# ===== 19 yarıçap seçimi (eşkenar) =====
ab = 6
yc = [(4, 4), (4, 6), (6, 6), (8, 8)]
s = svg(300, 62, cz(60, 30, 240, 30, K, 3.4), daire(60, 30, 6), daire(240, 30, 6), yazi(44, 36, 'A', 16),
        yazi(256, 36, 'B', 16), yazi(150, 54, f'{ab} cm', 15, KOYU))
ekle(f'{ab} cm’lik [AB] çiziliyor. A ve B merkezli iki çemberin kesiştiği C noktalarından biriyle <b>eşkenar</b> üçgen oluşturulacak.', s,
     'A ve B merkezli çemberlerin yarıçapları sırasıyla kaç cm olmalıdır?',
     [(f'{p} ve {q}', (p, q)) for p, q in yc], next((p, q) for p, q in yc if p == q == ab),
     f'Eşkenar üçgende üç kenar da {ab} cm’dir; iki yarıçap da {ab} cm olmalı.')

# ===== 20 ters açı + üçgen =====
ters, acA = 70, 60
acC = ters
acB = 180 - acA - acC
a, b, C = ucgen(40, 196, 220, acA, acB)
uzat = lambda p, L: (C[0] + (C[0] - p[0]) * L, C[1] + (C[1] - p[1]) * L)
d_, e_ = uzat(a, .42), uzat(b, .42)
tD = math.degrees(math.atan2(C[1] - d_[1], d_[0] - C[0]))
tE = math.degrees(math.atan2(C[1] - e_[1], e_[0] - C[0]))
lo, hi = sorted((tD, tE))
assert abs(hi - lo - ters) < .01
g = [cok([a, b, C], ACIK), dilim(*C, 24, lo, hi, AA, A), cz(*a, *d_), cz(*b, *e_), cz(*a, *b),
     dilim(*a, 34, 0, acA, DOLGU, K), aci_yazi(*a, 56, 0, acA, f'{acA}°', KOYU, 14),
     aci_yazi(*b, 40, 180 - acB, 180, '?', KOYU, 19), aci_yazi(*C, 42, lo, hi, f'{ters}°', A, 14)]
for p, h, dx, dy in ((a, 'A', -13, 8), (b, 'B', 13, 8), (C, 'C', 17, 5), (d_, 'D', 11, 2), (e_, 'E', -11, 2)):
    g.append(yazi(p[0] + dx, p[1] + dy, h, 16))
g.append(daire(*C, 4))
ytop = min(d_[1], e_[1]) - 18
s = f'<svg viewBox="0 {ytop:.0f} 300 {210 - ytop:.0f}" width="300" height="{210 - ytop:.0f}">{"".join(g)}</svg>'
ekle('[AD] ve [BE] doğru parçaları C noktasında kesişiyor. A ile B birleştirilerek ABC üçgeni elde ediliyor.', s,
     'ABC üçgeninde B köşesindeki açı kaç derecedir?', der(50, 60, 70, 130), 180 - acA - ters,
     f'C’deki iç açı ters açıdan {ters}°; 180 − {acA} − {ters} = {acB}°')

# ---------- sıra (kolaydan zora, sütunlar dengeli) ----------
SIRA = (1, 8, 2, 3, 4, 5, 6, 10, 7, 9, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20)
assert sorted(SIRA) == list(range(1, 21))
SORU[:] = [SORU[i - 1] for i in SIRA]

# ---------- denetim ----------
assert len(SORU) == 20
senaryolu = [i for i, z in enumerate(SORU, 1) if z['senaryo']]
assert 6 <= len(senaryolu) <= 7, senaryolu
anahtar = ''.join(z['harf'] for z in SORU)
assert Counter(anahtar) == Counter(A=5, B=5, C=5, D=5), (anahtar, Counter(anahtar))
assert not any(anahtar[i] == anahtar[i + 1] == anahtar[i + 2] for i in range(18)), anahtar


# ---------- sayfa ----------
def soru(n, z):
    k = 2 if max(len(x) for x in z['sik']) > 9 and '<span' not in ''.join(z['sik']) else 4
    return (f'<div class="soru"><span class="no">{n}</span><p>{z["metin"]}</p>{z["sekil"]}<p>{z["sor"]}</p>'
            f'<div class="siklar" style="grid-template-columns:repeat({k},1fr)">'
            + ''.join(f'<div class="sik"><b>{h})</b> {o}</div>' for h, o in zip('ABCD', z['sik'])) + '</div></div>')


KIR = (4, 6, 9, 11, 14, 17, 19)
sorular = ''.join(('<div style="break-after:column"></div>' if i in KIR else '') + soru(i, z) for i, z in enumerate(SORU, 1))
tablo = ('<table class="anahtar">' + ''.join(
    '<tr>' + ''.join(f'<th>{i + j + 1}</th>' for j in range(10)) + '</tr><tr>'
    + ''.join(f'<td>{SORU[i + j]["harf"]}</td>' for j in range(10)) + '</tr>' for i in (0, 10)) + '</table>')
cozumler = ''.join(f'<div class="cozum"><b>{i}.</b> {z["cozum"]}</div>' for i, z in enumerate(SORU, 1))

CSS = TEMALAR['lgs'] + '''
.serit{background:var(--mz1);border-left-color:var(--mavi)}
.sorular{column-rule-color:#c4e3e8;font-size:13.5px;line-height:1.45;height:auto}
.soru{margin:0;padding-bottom:22px}.soru p{margin:0 0 6px}
.soru svg{display:block;margin:6px auto 9px}
.siklar{margin-top:8px;gap:8px 6px;font-size:14.5px}
.sik{white-space:nowrap}
.dg{display:inline-block;position:relative}.dg::before{content:"↔";position:absolute;left:0;right:0;top:-.68em;text-align:center;font-size:.85em;line-height:1}
.anahtar{width:calc(100% - 2px)!important}.anahtar th,.anahtar td{border-color:#8fc6cf}
.cozumler{font-size:12.8px;line-height:19px}.cozum{margin-bottom:9px}
body>.serit,body>.bolum,.baslik-kutusu{margin-right:2px}
'''
H = ('<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8">'
     '<meta name="ust-yazi" content="5. Sınıf Matematik • Geometrik Şekiller"><meta name="tema" content="lgs">'
     f'<meta name="qr" content="https://pdf.mustafaktoriyel.com/k/{PID}/">'
     f'<link rel="stylesheet" href="../sablon.css"><title>Geometrik Şekiller – Yeni Nesil Test</title><style>{CSS}</style></head><body>'
     '<div class="baslik-kutusu"><img class="logo-tam" src="../logo-tam.png" alt="mustafaktoriyel"><div><h1>5. Sınıf Matematik<br>'
     'Geometrik Şekiller – Yeni Nesil Test</h1><div class="alt">Doğru, ışın&nbsp;• Paralel ve dik&nbsp;• Çember, daire&nbsp;• '
     'Açılar&nbsp;• Çokgenler&nbsp;• Üçgen</div></div></div>'
     '<div class="bilgi"><span class="a">Adı Soyadı:</span><span class="b">Sınıf:</span><span class="c">No:</span><span class="d">Süre: 40 dk</span></div>'
     '<div class="serit">Bu test <b>20 sorudan</b> oluşmaktadır. Her sorunun yalnızca bir doğru cevabı vardır. '
     'Önce <b>Geometrik Şekiller Konu Özetini</b> gözden geçirmen önerilir.</div>'
     f'<div class="bolum">GEOMETRİK ŞEKİLLER <span class="t">(Sorular 1–20)</span></div><div class="sorular">{sorular}</div>'
     f'<div style="break-before:page"></div><div class="bolum">CEVAP ANAHTARI</div>{tablo}'
     f'<div class="bolum">KISA ÇÖZÜMLER</div><div class="cozumler">{cozumler}</div></body></html>')
with open(os.path.join(D, 'test.html'), 'w', encoding='utf-8') as f:
    f.write(H)
print(anahtar, 'senaryolu:', senaryolu)
