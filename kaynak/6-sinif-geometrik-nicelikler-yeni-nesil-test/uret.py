"""6. Sınıf Alan ve Çemberin Uzunluğu yeni nesil test (20 soru, 4 şık). Kullanım: python3 uret.py  ->  test.html
Her cevap sorunun verilerinden hesaplanır; dört şıktan yalnız birinin doğru olduğu assert ile denetlenir."""
import os, sys, math
from collections import Counter
from fractions import Fraction as Q
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.dont_write_bytecode = True
from ayt_ozet import TEMALAR

PID = '6-sinif-geometrik-nicelikler-yeni-nesil-test'
K, KK, DOLGU, ACIK, KOYU = '#007A91', '#00525F', '#d4eef2', '#ecf9fb', '#222'
A, AA, SOLUK = '#a86400', '#ffe6a8', '#5f7378'
BOS = '\u00a0'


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


def dikim(x, y, sx=1, sy=-1, b=11):
    return f'<path d="M{x + sx * b:.1f} {y}v{sy * b}h{-sx * b}" fill="none" stroke="{KOYU}" stroke-width="1.6"/>'


def olcu(a, b, c, d):
    """uçları çentikli ölçü çizgisi (yatay ya da dikey)."""
    dx, dy = (0, 5) if b == d else (5, 0)
    return cz(a, b, c, d, KK, 1.4) + cz(a - dx, b - dy, a + dx, b + dy, KK, 1.4) + cz(c - dx, d - dy, c + dx, d + dy, KK, 1.4)


def yay(cx, cy, r, a1, a2, renk=A, kal=5):
    p, q = yon(cx, cy, r, a1), yon(cx, cy, r, a2)
    return (f'<path d="M{p[0]:.1f} {p[1]:.1f}A{r} {r} 0 {1 if a2 - a1 > 180 else 0} 0 {q[0]:.1f} {q[1]:.1f}" fill="none" '
            f'stroke="{renk}" stroke-width="{kal}" stroke-linecap="round"/>')


def cember(cx, cy, r, dolgu='none', renk=KK, kal=2.4):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{dolgu}" stroke="{renk}" stroke-width="{kal}"/>'


def izgara(x0, y0, sut, sat, u):
    return (''.join(cz(x0 + i * u, y0, x0 + i * u, y0 + sat * u, '#b9d5da', 1) for i in range(sut + 1))
            + ''.join(cz(x0, y0 + j * u, x0 + sut * u, y0 + j * u, '#b9d5da', 1) for j in range(sat + 1)))


def alan(ps):
    """köşeleri verilen çokgenin alanı (ayakkabı bağı)."""
    return Q(abs(sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(ps, ps[1:] + ps[:1]))), 2)


def sayi(*d, birim=''):
    return [(f'{x:,}'.replace(',', BOS) + birim, x) for x in d]


# ===== 1 birim dönüşümü =====
s1 = svg(300, 90, dik(30, 8, 100, 70, ACIK, KK, 2, 8), yazi(80, 50, '5 m²', 24),
         cz(142, 43, 172, 43, A, 3), ok(180, 43, 0, A, 11), dik(190, 8, 100, 70, '#fff', A, 2, 8), yazi(240, 50, '? cm²', 22, A), gen=260)
ekle('Soldaki kartta yazan alan, sağdaki karta cm² cinsinden yazılacaktır.', s1, 'Sağdaki karta hangi sayı yazılmalıdır?',
     sayi(500, 50000, 500000, 5000000), 5 * 100 * 100, f'1 m² = 10{BOS}000 cm²; 5 × 10{BOS}000 = 50{BOS}000')

# ===== 2 yükseklik seçme (kareli) =====
u = 30
def P(i, j):
    return 11 + i * u, 8 + j * u

B_, C_, T = (1, 5), (8, 5), (6, 1)
ayaklar = {'K': (2, 5), 'L': (4, 5), 'M': (6, 5), 'N': (8, 5)}
g = [izgara(11, 8, 10, 5, u), cok([P(*B_), P(*C_), P(*T)], 'none', KK, 2.8)]
for h, f in ayaklar.items():
    if h != 'N':
        g.append(cz(*P(*T), *P(*f), A, 2.4))
    g.append(daire(*P(*f), 3.5) + yazi(P(*f)[0] + (13 if h == 'N' else 0), P(*f)[1] + 18, h, 14))
g.append(cz(*P(*T), *P(8, 5), A, 2.4))
g.append(yazi(P(*T)[0], P(*T)[1] - 6, 'A', 15) + yazi(P(*B_)[0] - 12, P(*B_)[1] + 4, 'B', 15) + yazi(P(*C_)[0] + 4, P(*C_)[1] - 12, 'C', 15, KK, 'start'))
s2 = svg(322, 184, *g, gen=262)
dikler = {h: (f[0] - T[0]) * (C_[0] - B_[0]) + (f[1] - T[1]) * (C_[1] - B_[1]) == 0 for h, f in ayaklar.items()}
ekle('Kareli kâğıtta ABC üçgeni çizilmiş, A köşesinden [BC] kenarına dört doğru parçası indirilmiştir. N noktası C ile aynı noktadır.', s2,
     '[BC] tabanına ait yükseklik hangisidir?', [(f'[A{h}]', v) for h, v in dikler.items()], True,
     '[AM] kare çizgisi boyunca iner ve [BC]’ye diktir.', sirali=False)

# ===== 3 kareli paralelkenar =====
u = 32
ps = [(1, 5), (7, 5), (10, 1), (4, 1)]
s3 = svg(322, 196, izgara(7, 4, 11, 6, 28), cok([(7 + 28 * i, 4 + 28 * j) for i, j in ps], 'rgba(0,122,145,.18)', KK, 3), gen=250)
ekle('Her küçük karenin alanı 1 birim karedir.', s3, 'Boyalı paralelkenarın alanı kaç birim karedir?',
     sayi(24, 30, 36, 48), alan(ps), 'Taban 6, yükseklik 4 birim: 6 × 4 = 24')

# ===== 4 gereksiz kenar uzunluğu =====
s4 = svg(336, 170, cok([(30, 128), (240, 128), (300, 30), (90, 30)]),
         cz(90, 30, 90, 128, A, 2.4, True), dikim(90, 128), yazi(98, 84, '8 cm', 15, A, 'start'),
         yazi(160, 152, '14 cm', 15), yazi(276, 92, '10 cm', 15, KK, 'start'), gen=270)
taban, yan, h = 14, 10, 8
assert h < yan
ekle('Bir paralelkenarın iki kenarı ile bir yüksekliği şekilde verilmiştir.', s4, 'Paralelkenarın alanı kaç santimetrekaredir?',
     sayi(48, 80, 100, 112), taban * h, '8 cm, 14 cm’lik tabana aittir: 14 × 8 = 112 cm²')

# ===== 5 dışarıdaki yükseklik =====
g = [cok([(30, 140), (140, 140), (250, 24)]), cz(140, 140, 250, 140, KK, 1.6, True), cz(250, 24, 250, 140, A, 2.4, True), dikim(250, 140, -1),
     yazi(85, 163, '8 cm', 15), yazi(258, 88, '9 cm', 15, A, 'start'), yazi(182, 114, '12 cm', 15, KK, 'start')]
s5 = svg(322, 172, *g)
ekle('Şekildeki boyalı üçgenin 8 cm’lik kenarına ait yüksekliği üçgenin dışında kalmaktadır.', s5,
     'Boyalı üçgenin alanı kaç santimetrekaredir?', sayi(29, 36, 48, 72), Q(8 * 9, 2), '(8 × 9) ÷ 2 = 36 cm²')

# ===== 6 flamalar (senaryo) =====
g = [cz(10, 14, 310, 14, '#8a5a2b', 3)]
for i, r in enumerate((DOLGU, AA, DOLGU, AA)):
    x = 24 + i * 72
    g.append(cok([(x, 14), (x + 56, 14), (x + 28, 98)], r))
g += [cz(52, 14, 52, 98, KK, 1.6, True), dikim(52, 14, 1, 1, 8), yazi(52, 118, '30 cm', 14), 
      yazi(196, 134, 'her flamanın tabanı 20 cm', 14)]
s6 = svg(322, 142, *g)
ekle('Sınıf panosunu süslemek için 10 eş üçgen flama kesilecektir; dördü şekildedir. Bir flamanın tabanı 20 cm, yüksekliği 30 cm’dir.', s6,
     'Flamaların toplam alanı kaç desimetrekaredir?', sayi(3, 6, 30, 60), Q(20 * 30, 2) * 10 / 100,
     f'Bir flama 300 cm²; 10 tanesi 3000 cm² = 30 dm²', senaryo=True)

# ===== 7 iki taban, iki yükseklik =====
g = [cok([(40, 140), (250, 140), (298, 44), (88, 44)]), cz(88, 44, 88, 140, A, 2.4, True), dikim(88, 140), yazi(96, 100, '8 cm', 15, A, 'start'),
     yazi(145, 162, '15 cm', 15)]
# (250,140)-(298,44) kenarına karşı köşeden dikme
ax, ay, bx, by, px, py = 250, 140, 298, 44, 88, 44
t = ((px - ax) * (bx - ax) + (py - ay) * (by - ay)) / ((bx - ax) ** 2 + (by - ay) ** 2)
fx, fy = ax + t * (bx - ax), ay + t * (by - ay)
u1 = ((bx - fx) / math.hypot(bx - fx, by - fy), (by - fy) / math.hypot(bx - fx, by - fy))
u2 = ((px - fx) / math.hypot(px - fx, py - fy), (py - fy) / math.hypot(px - fx, py - fy))
g += [cz(px, py, fx, fy, K, 2.4, True),
      f'<path d="M{fx + 10 * u1[0]:.1f} {fy + 10 * u1[1]:.1f}l{10 * u2[0]:.1f} {10 * u2[1]:.1f}l{-10 * u1[0]:.1f} {-10 * u1[1]:.1f}" fill="none" stroke="{KOYU}" stroke-width="1.6"/>',
      yazi(178, 70, '?', 20, K), yazi(282, 108, '10 cm', 15, KK, 'start')]
s7 = svg(340, 170, *g, gen=310)
ekle('Paralelkenarın 15 cm’lik kenarına ait yükseklik 8 cm’dir. Öteki kenarı 10 cm’dir.', s7,
     '10 cm’lik kenara ait yükseklik kaç santimetredir?', sayi(8, 9, 10, 12), Q(15 * 8, 10), 'Alan 15 × 8 = 120 cm²; 120 ÷ 10 = 12 cm')

# ===== 8 paralel doğrular arasında üçgenler =====
tabanlar = {'K': (20, 34), 'L': (122, 176), 'M': (224, 310)}
g = [cz(4, 24, 318, 24, SOLUK, 1.6), cz(4, 130, 318, 130, SOLUK, 1.6)]
alanlar = {}
for (ad, (x, tepe)), r in zip(tabanlar.items(), (DOLGU, AA, DOLGU)):
    g.append(cok([(x, 130), (x + 70, 130), (tepe, 24)], r) + yazi((2 * x + 70 + tepe) / 3, 104, ad, 17) + yazi(x + 35, 150, '6 cm', 13))
    alanlar[ad] = alan([(x, 130), (x + 70, 130), (tepe, 24)])
s8 = svg(322, 158, *g)
esit = len(set(alanlar.values())) == 1
ekle('Birbirine paralel iki doğru arasına, tabanları 6 cm olan K, L ve M üçgenleri çizilmiştir.', s8,
     'Bu üçgenlerin alanları için hangisi doğrudur?',
     [('Üçünün alanı eşittir.', esit), ('En büyüğü K’dir.', not esit), ('En büyüğü L’dir.', None), ('En büyüğü M’dir.', None)], True,
     'Tabanlar eşit, yükseklikler de iki paralel arası uzaklığa eşit.', sirali=False)

# ===== 9 göl (senaryo) =====
s9 = svg(300, 122, '<path d="M60 58C58 22 112 14 150 30C196 8 262 30 246 66C268 100 206 120 168 100C128 120 62 100 60 58Z" fill="#bfe3f2" stroke="#007A91" stroke-width="2.4"/>',
         yazi(152, 58, 'göl', 16), yazi(152, 82, '0,4 km²', 18))
ekle('Bir tanıtım tabelasında, bir gölün yüzey alanının 0,4 km² olduğu yazmaktadır.', s9, 'Bu alan kaç metrekaredir?',
     sayi(4000, 40000, 400000, 4000000), Q('0.4') * 1000 * 1000, f'0,4 × 1{BOS}000{BOS}000 = 400{BOS}000 m²', senaryo=True)

# ===== 10 birim kartları =====
kart = {'K': ('3 m²', Q(3)), 'L': ('40 000 cm²', Q(40000, 10000)), 'M': ('250 dm²', Q(250, 100)), 'N': ('2 000 000 mm²', Q(2000000, 1000000))}
g = []
for i, (ad, (m, _)) in enumerate(kart.items()):
    x, y = 8 + (i % 2) * 156, 6 + (i // 2) * 74
    g.append(dik(x, y, 148, 64, '#fff', KK, 1.8, 9) + yazi(x + 74, y + 23, ad, 15, A) + yazi(x + 74, y + 49, m.replace(' 000', BOS + '000'), 16))
s10 = svg(322, 150, *g, gen=300)
buyuk = max(v for _, v in kart.values())
ekle('K, L, M ve N kartlarının her birinde bir alan ölçüsü yazılıdır.', s10, 'En büyük alan hangi karttadır?',
     [(ad, v) for ad, (_, v) in kart.items()], buyuk, 'm² olarak K: 3, L: 4, M: 2,5, N: 2. En büyüğü L.', sirali=False)

# ===== 11 ok tabelası =====
u = 14
ok_ = [(0, 2), (12, 2), (12, 0), (18, 5), (12, 10), (12, 8), (0, 8)]
dikd = [(0, 2), (12, 2), (12, 8), (0, 8)]
ucg = [(12, 0), (18, 5), (12, 10)]
def Q11(p):
    return 56 + p[0] * u, 12 + p[1] * u

g = [cok([Q11(p) for p in ok_]), cz(*Q11((12, 2)), *Q11((12, 8)), KK, 1.6, True),
     cz(*Q11((12, 5)), *Q11((18, 5)), A, 2, True), dikim(Q11((12, 5))[0], Q11((12, 5))[1], 1, -1, 9),
     yazi(Q11((6, 8))[0], Q11((6, 8))[1] + 22, '12 cm', 17), yazi(Q11((0, 5))[0] - 5, Q11((0, 5))[1] + 5, '6 cm', 17, KK, 'end'),
     yazi(Q11((15, 5))[0] - 2, Q11((15, 5))[1] - 6, '6 cm', 16, A)]
# 10 cm ölçüsü (ucun dik kenarı)
g += [olcu(322, 12, 322, 152), yazi(328, 87, '10 cm', 16, KK, 'start')]
s11 = svg(390, 180, *g, gen=300)
ekle('Ok biçimindeki tabela, bir dikdörtgen ile bir üçgenden oluşmaktadır. Üçgenin 10 cm’lik kenarına ait yüksekliği 6 cm’dir.', s11,
     'Tabelanın alanı kaç santimetrekaredir?', sayi(72, 84, 90, 102), alan(ok_), 'Dikdörtgen 12 × 6 = 72; üçgen (10 × 6) ÷ 2 = 30; toplam 102 cm²')
assert alan(ok_) == alan(dikd) + alan(ucg)

# ===== 12 paralelkenardan üçgen çıkarma =====
pk = [(20, 140), (240, 140), (300, 20), (80, 20)]
s12 = svg(322, 170, cok(pk, AA, A), cok([(96, 140), (228, 140), (182, 20)], '#fff', KK), cz(80, 20, 80, 140, SOLUK, 2, True), dikim(80, 140, -1),
          yazi(88, 58, '8 cm', 14, KK, 'start'),
          yazi(162, 162, '6 cm', 15), yazi(190, 14, '10 cm', 15), yazi(170, 110, 'kesilen', 13), gen=290)
ekle('10 cm’lik tabanına ait yüksekliği 8 cm olan paralelkenar kartondan, tabanı 6 cm olan üçgen kesilip çıkarılıyor. Üçgenin tepesi karşı kenardadır.', s12,
     'Kalan boyalı kısmın alanı kaç santimetrekaredir?', sayi(24, 56, 68, 80), 10 * 8 - Q(6 * 8, 2), '80 − (6 × 8) ÷ 2 = 80 − 24 = 56 cm²')

# ===== 13 uçurtma (senaryo) =====
g = [cok([(160, 8), (256, 60), (160, 60)], DOLGU), cok([(160, 8), (64, 60), (160, 60)], DOLGU),
     cok([(64, 60), (160, 60), (160, 180)], AA, A), cok([(256, 60), (160, 60), (160, 180)], AA, A),
     cz(64, 60, 256, 60, KK, 2.4), cz(160, 8, 160, 180, KK, 1.8, True), dikim(160, 60),
     yazi(112, 76, '40 cm', 14), yazi(167, 46, '15 cm', 13, KK, 'start'), yazi(168, 110, '35 cm', 13, A, 'start'),
     '<path d="M160 180q22 8 6 18t10 16" fill="none" stroke="#c0392b" stroke-width="2"/>']
s13 = svg(322, 216, *g)
ekle('Arda’nın uçurtması, ortak tabanı 40 cm olan iki üçgenden oluşuyor. Bu tabana ait yükseklikler 15 cm ve 35 cm’dir.', s13,
     'Uçurtmayı kaplamak için en az kaç cm² kâğıt gerekir?', sayi(300, 700, 1000, 2000), Q(40 * 15, 2) + Q(40 * 35, 2),
     '(40 × 15) ÷ 2 + (40 × 35) ÷ 2 = 300 + 700 = 1000 cm²', senaryo=True)

# ===== 14 hatalı ölçüm =====
olcum = {'Kaan': ('6', '18,8'), 'Lale': ('8', '25,1'), 'Mert': ('4', '12,6'), 'Nil': ('5', '20,4')}
g = []
for i, (ad, (d, c)) in enumerate(olcum.items()):
    x, y = 8 + (i % 2) * 156, 6 + (i // 2) * 92
    g.append(dik(x, y, 148, 82, '#fff', KK, 1.8, 9) + yazi(x + 74, y + 24, ad, 15, A) + yazi(x + 74, y + 48, f'çap: {d} cm', 14)
             + yazi(x + 74, y + 70, f'çevre: {c} cm', 14))
s14 = svg(322, 188, *g)
hatali = {ad: abs(Q(c.replace(',', '.')) / Q(d) - Q('3.14')) > Q('0.1') for ad, (d, c) in olcum.items()}
ekle('Dört öğrenci, farklı kapakların çapını ve çevresini ölçüp kartlara yazıyor. Kartlardan yalnız birinde büyük bir ölçme hatası vardır.', s14,
     'Hatalı ölçüm kimin kartındadır?', [(ad, v) for ad, v in hatali.items()], True,
     'Çevre ÷ çap yaklaşık 3,14 olmalı; Nil’de 20,4 ÷ 5 = 4,08 çıkıyor.', sirali=False)

# ===== 15 çap verilmiş =====
s15 = svg(240, 150, cember(120, 75, 68, ACIK), cz(52, 75, 188, 75, A, 2.6), daire(120, 75, 3.5), yazi(120, 66, '35 cm', 16, A))
ekle('Şekildeki çemberin çapı 35 cm’dir. (π\u00a0=\u00a022/7)', s15, 'Bu çemberin uzunluğu kaç santimetredir?',
     sayi(110, 220, 440, 770), Q(22, 7) * 35, '22/7 × 35 = 110 cm')

# ===== 16 el arabası (senaryo) =====
g = [cz(6, 136, 316, 136, SOLUK, 2), cok([(86, 40), (230, 40), (204, 92), (112, 92)], AA, A),
     cz(86, 40, 40, 30, KK, 5), cz(120, 92, 104, 134, KK, 5), cz(200, 92, 236, 108, KK, 5),
     cember(236, 108, 28, '#fff', KOYU, 6), daire(236, 108, 5), cz(274, 80, 274, 136, A, 1.6), cz(268, 80, 280, 80, A, 1.6), cz(268, 136, 280, 136, A, 1.6),
     yazi(280, 112, '40 cm', 12, A, 'start')]
s16 = svg(322, 144, *g)
ekle('Bir el arabasının tekerleğinin çapı 40 cm’dir. Araba itilirken tekerlek kaymadan tam 50 tur dönüyor. (π\u00a0=\u00a03)', s16,
     'Araba kaç metre yol almıştır?', sayi(60, 120, 600, 1200), Q(3 * 40 * 50, 100), 'Bir tur 3 × 40 = 120 cm; 50 tur 6000 cm = 60 m', senaryo=True)

# ===== 17 merkez açıdan yay payı =====
cx, cy, r = 150, 102, 78
p, q = yon(cx, cy, r, 18), yon(cx, cy, r, 90)
s17 = svg(300, 188, cember(cx, cy, r, ACIK), cz(cx, cy, *p), cz(cx, cy, *q), yay(cx, cy, r, 18, 90), daire(cx, cy, 4),
          yazi(*yon(cx, cy, 32, 54), '72°', 15), yazi(q[0], q[1] - 8, 'A', 16), yazi(p[0] + 14, p[1], 'B', 16), yazi(cx - 6, cy + 20, 'O', 15))
ekle('O merkezli çemberde AOB merkez açısı 72°’dir.', s17, 'Turuncu AB yayının uzunluğu, çemberin uzunluğunun kaçta kaçıdır?',
     [('1/8', Q(1, 8)), ('1/6', Q(1, 6)), ('1/5', Q(1, 5)), ('1/4', Q(1, 4))], Q(72, 360), '72 ÷ 360 = 1/5')

# ===== 18 dilim çevresi =====
cx, cy, r = 80, 130, 115
s18 = svg(280, 156, f'<path d="M{cx} {cy}H{cx + r}A{r} {r} 0 0 0 {cx} {cy - r}Z" fill="{DOLGU}" stroke="{KK}" stroke-width="3"/>',
          dikim(cx, cy), yazi(cx + r / 2, cy + 20, '8 cm', 15), yazi(cx - 8, cy - r / 2, '8 cm', 15, KK, 'end'))
ekle('Yarıçapı 8 cm olan bir daireden, merkez açısı 90° olan şekildeki parça kesilmiştir. (π\u00a0=\u00a03)', s18,
     'Bu parçanın çevresi kaç santimetredir?', sayi(12, 28, 40, 64), 2 * 3 * 8 * Q(90, 360) + 2 * 8, 'Yay 48 ÷ 4 = 12 cm; 12 + 8 + 8 = 28 cm')

# ===== 19 silecek (senaryo) =====
cx, cy, r = 161, 128, 110
p, q = yon(cx, cy, r, 15), yon(cx, cy, r, 165)
s19 = svg(322, 150, dik(20, 4, 282, 140, ACIK, KK, 2, 22), yay(cx, cy, r, 15, 165), cz(cx, cy, *p, KK, 2, True), cz(cx, cy, *q, KOYU, 5),
          daire(cx, cy, 7), yay(cx, cy, 30, 15, 165, KK, 1.6), yazi(cx, cy - 40, '150°', 15), yazi(92, 100, '40 cm', 14))
ekle('Bir arabanın sileceği 40 cm uzunluğundadır. Silecek, sabit ucu etrafında 150° dönüyor. (π\u00a0=\u00a03)', s19,
     'Sileceğin serbest ucu bir gidişte kaç santimetre yol alır?', sayi(40, 50, 80, 100), 2 * 3 * 40 * Q(150, 360),
     'Bütün çember 240 cm; 150 ÷ 360 = 5/12; 240’ın 5/12’si 100 cm', senaryo=True)

# ===== 20 koşu pisti (senaryo) =====
x1, x2, y1, y2 = 84, 236, 14, 104
s20 = svg(322, 138, f'<path d="M{x1} {y1}H{x2}A45 45 0 0 1 {x2} {y2}H{x1}A45 45 0 0 1 {x1} {y1}Z" fill="{AA}" stroke="{A}" stroke-width="4"/>',
          cz(x1, y1, x1, y2, KK, 1.6, True), cz(x2, y1, x2, y2, KK, 1.6, True), dikim(x1, y2, 1, -1, 9), dikim(x2, y2, -1, -1, 9),
          yazi((x1 + x2) / 2, y2 + 24, '60 m', 15), yazi(x1 + 7, 64, '30 m', 14, KK, 'start'), yazi(x2 - 7, 64, '30 m', 14, KK, 'end'))
ekle('Bir koşu pisti, iki düz parça ile çapı 30 m olan iki yarım çemberden oluşuyor. (π\u00a0=\u00a03)', s20,
     'Pistin çevresinde bir tam tur koşan sporcu kaç metre yol alır?', sayi(210, 300, 330, 390), 2 * 60 + 2 * (3 * 30 * Q(1, 2)),
     'İki yarım çember bir çember eder: 3 × 30 = 90; 90 + 60 + 60 = 210 m', senaryo=True)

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


# sayfa sayfa iki sütun; sütundaki sorular boyu paylaşır. "is" sütunlarında boş kalan yer işlem alanı olur.
SUTUN = [[(1, 2), (3, 4)], [(5, 6, 7), (8, 9)], [(10, 11, 12), (13, 14)], [(15, 16, 17), (18, 19, 20)]]
ISLEM = {(0, 0), (0, 1), (1, 1), (2, 1)}
assert [n for sf in SUTUN for st in sf for n in st] == list(range(1, 21))
sorular = ''.join(
    f'<div class="sorular s{i}">' + ''.join(
        f'<div class="sutun{" is" if (i, j) in ISLEM else ""}">' + ''.join(soru(n, SORU[n - 1]) for n in st) + '</div>'
        for j, st in enumerate(sf)) + '</div>'
    for i, sf in enumerate(SUTUN))
tablo = ('<table class="anahtar">' + ''.join(
    '<tr>' + ''.join(f'<th>{i + j + 1}</th>' for j in range(10)) + '</tr><tr>'
    + ''.join(f'<td>{SORU[i + j]["harf"]}</td>' for j in range(10)) + '</tr>' for i in (0, 10)) + '</table>')
cozumler = ''.join(f'<div class="cozum"><b>{i}.</b> {z["cozum"]}</div>' for i, z in enumerate(SORU, 1))

CSS = TEMALAR['lgs'] + '''
.serit{background:var(--mz1);border-left-color:var(--mavi)}
.sorular{column-count:auto;display:grid;grid-template-columns:1fr 1fr;column-gap:34px;font-size:13.5px;line-height:1.45;height:972px;break-before:page}
.sorular.s0{height:720px;break-before:auto}
.sutun{display:flex;flex-direction:column;min-width:0}.sutun+.sutun{border-left:1px solid #c4e3e8;padding-left:17px;margin-left:-17px}
.soru{margin:0;flex:1 0 auto;padding-bottom:8px}
.is .soru{display:flex;flex-direction:column;padding-bottom:14px}.is .soru svg{flex:none;margin-left:auto;margin-right:auto}.is .no{align-self:flex-start}
.is .soru::after{content:"İşlem alanın";flex:1;min-height:40px;margin-top:10px;border:1px dashed #9fc9d1;border-radius:10px;padding:3px 9px;font-size:12px;color:#5f7378;background:radial-gradient(#b4d3d9 1px,transparent 1.2px) 0 0/18px 18px}.soru p{margin:0 0 6px}
.soru svg{display:block;margin:6px auto 9px}
.siklar{margin-top:8px;gap:8px 6px;font-size:14.5px}
.sik{white-space:nowrap}
.dg{display:inline-block;position:relative}.dg::before{content:"↔";position:absolute;left:0;right:0;top:-.68em;text-align:center;font-size:.85em;line-height:1}
.baslik-kutusu h1{font-size:19px;line-height:25px}
.anahtar{width:calc(100% - 2px)!important}.anahtar th,.anahtar td{border-color:#8fc6cf}
.cozumler{font-size:12.8px;line-height:19px}.cozum{margin-bottom:9px}
body>.serit,body>.bolum,.baslik-kutusu{margin-right:2px}
'''
H = ('<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8">'
     '<meta name="ust-yazi" content="6. Sınıf Matematik • Alan ve Çemberin Uzunluğu"><meta name="tema" content="lgs">'
     f'<meta name="qr" content="https://pdf.mustafaktoriyel.com/k/{PID}/">'
     f'<link rel="stylesheet" href="../sablon.css"><title>Alan ve Çemberin Uzunluğu – Yeni Nesil Test</title><style>{CSS}</style></head><body>'
     '<div class="baslik-kutusu"><img class="logo-tam" src="../logo-tam.png" alt="mustafaktoriyel"><div><h1>6. Sınıf Matematik<br>'
     'Alan ve Çemberin Uzunluğu<br>Yeni Nesil Test</h1><div class="alt">Alan birimleri&nbsp;• Yükseklik&nbsp;• '
     'Paralelkenar ve üçgen&nbsp;• Çember&nbsp;• Yay</div></div></div>'
     '<div class="bilgi"><span class="a">Adı Soyadı:</span><span class="b">Sınıf:</span><span class="c">No:</span><span class="d">Süre: 40 dk</span></div>'
     '<div class="serit">Bu test <b>20 sorudan</b> oluşmaktadır. Her sorunun yalnızca bir doğru cevabı vardır. '
     'Önce <b>Alan ve Çemberin Uzunluğu Konu Özetini</b> gözden geçirmen önerilir. <b>Şekiller ölçekli değildir.</b></div>'
     f'<div class="bolum">ALAN VE ÇEMBERİN UZUNLUĞU <span class="t">(Sorular 1–20)</span></div>{sorular}'
     f'<div style="break-before:page"></div><div class="bolum">CEVAP ANAHTARI</div>{tablo}'
     f'<div class="bolum">KISA ÇÖZÜMLER</div><div class="cozumler">{cozumler}</div></body></html>')
with open(os.path.join(D, 'test.html'), 'w', encoding='utf-8') as f:
    f.write(H)
print(anahtar, 'senaryolu:', senaryolu)
