"""7. Sınıf Daire ve Dörtgen Alanları yeni nesil test (20 soru, 4 şık). Kullanım: python3 uret.py  ->  test.html
Her cevap sorunun verilerinden kesirli aritmetikle hesaplanır; dört şıktan yalnız birinin doğru olduğu denetlenir."""
import os, sys
from collections import Counter
from fractions import Fraction as Q
from math import cos, sin, radians
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.dont_write_bytecode = True
from ayt_ozet import TEMALAR

PID = '7-sinif-geometrik-nicelikler-2-yeni-nesil-test'
K, KK, DOLGU, ACIK, KOYU, A, AA = '#007A91', '#00525F', '#d4eef2', '#ecf9fb', '#222', '#a86400', '#ffe6a8'
P3, P314 = Q(3), Q('3.14')


# ---------- SVG ----------
def svg(w, h, *g):
    assert w <= 322
    return f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}">{"".join(g)}</svg>'


def yazi(x, y, m, boy=15, renk=KK, hiza='middle'):
    return (f'<text x="{x:g}" y="{y:g}" text-anchor="{hiza}" font-family="DejaVu Sans" font-size="{boy}" '
            f'font-weight="700" fill="{renk}">{m}</text>')


def cz(a, b, c, d, renk=KK, kal=1.6, kesik=False):
    ek = ' stroke-dasharray="5 4"' if kesik else ''
    return f'<line x1="{a:.1f}" y1="{b:.1f}" x2="{c:.1f}" y2="{d:.1f}" stroke="{renk}" stroke-width="{kal}"{ek}/>'


def dik(x, y, w, h, dolgu=DOLGU, renk=KK, kal=1.6, rx=0):
    return (f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{rx}" fill="{dolgu}" '
            f'stroke="{renk}" stroke-width="{kal}"/>')


def cok(ps, dolgu=DOLGU, renk=KK, kal=1.8):
    return (f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in ps)}" fill="{dolgu}" stroke="{renk}" '
            f'stroke-width="{kal}" stroke-linejoin="round"/>')


def daire(x, y, r, dolgu=DOLGU, renk=KK, kal=1.8):
    return f'<circle cx="{x:g}" cy="{y:g}" r="{r:g}" fill="{dolgu}" stroke="{renk}" stroke-width="{kal}"/>'


def nok(cx, cy, r, a):
    return cx + r * cos(radians(a)), cy - r * sin(radians(a))


def dilim(cx, cy, r, a1, a2, dolgu=DOLGU, renk=KK, kal=1.8):
    (x1, y1), (x2, y2) = nok(cx, cy, r, a1), nok(cx, cy, r, a2)
    return (f'<path d="M{cx:.1f} {cy:.1f}L{x1:.1f} {y1:.1f}A{r} {r} 0 {int(a2 - a1 > 180)} 0 {x2:.1f} {y2:.1f}Z" '
            f'fill="{dolgu}" stroke="{renk}" stroke-width="{kal}" stroke-linejoin="round"/>')


def aci(cx, cy, a1, a2, m, r=20, ur=36):
    (x1, y1), (x2, y2) = nok(cx, cy, r, a1), nok(cx, cy, r, a2)
    lx, ly = nok(cx, cy, ur, (a1 + a2) / 2)
    return (f'<path d="M{x1:.1f} {y1:.1f}A{r} {r} 0 {int(a2 - a1 > 180)} 0 {x2:.1f} {y2:.1f}" fill="none" stroke="{A}" stroke-width="2"/>'
            + yazi(round(lx, 1), round(ly + 5, 1), m, 14, A))


def dika(x, y, dx=10, dy=-10):
    return f'<path d="M{x+dx:g} {y:g}v{dy}h{-dx}" fill="none" stroke="{KOYU}" stroke-width="1.3"/>'


def olcu(x1, y1, x2, y2):
    g = cz(x1, y1, x2, y2, KOYU, 1.1)
    for x, y in ((x1, y1), (x2, y2)):
        g += cz(x, y - 5, x, y + 5, KOYU, 1.1) if y1 == y2 else cz(x - 5, y, x + 5, y, KOYU, 1.1)
    return g


def sayi(x):
    """Fraction -> Türkçe ondalık yazımı."""
    if x.denominator == 1:
        return str(x.numerator)
    t = f'{float(x):.4f}'.rstrip('0')
    assert Q(t) == x
    return t.replace('.', ',')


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


def ss(*v, ek=''):
    return [(sayi(Q(str(x))) + ek, Q(str(x))) for x in v]


def pisi(*v):
    return [(f'{x}π', Q(x)) for x in v]


# ===== 1 kareli kâğıtta paralelkenar =====
b_, h_, kay, br = 7, 4, 2, 26
kose = [(1, 5), (1 + b_, 5), (1 + b_ + kay, 5 - h_), (1 + kay, 5 - h_)]
g = [cz(8 + i * br, 8, 8 + i * br, 8 + 6 * br, '#b9d9df', 1) for i in range(12)]
g += [cz(8, 8 + j * br, 8 + 11 * br, 8 + j * br, '#b9d9df', 1) for j in range(7)]
g.append(cok([(8 + x * br, 8 + y * br) for x, y in kose], 'rgba(0,122,145,.22)', KK, 2.4))
alan1 = Q(abs(sum(kose[i][0] * kose[i - 1][1] - kose[i - 1][0] * kose[i][1] for i in range(4))), 2)
ekle('Kareli kâğıttaki her küçük karenin alanı 1 cm²’dir.', svg(304, 172, *g), 'Boyalı paralelkenarın alanı kaç santimetrekaredir?',
     ss(14, 24, 28, 36), alan1, f'Taban {b_} birim, yükseklik {h_} birim: {b_} · {h_} = {b_*h_} cm²')

# ===== 2 dik yamuk =====
a, c, h, egik = 12, 6, 8, 10
assert (a - c) ** 2 + h ** 2 == egik ** 2
g = [cok([(58, 130), (266, 130), (170, 34), (58, 34)]), dika(58, 130), dika(58, 34, 10, 10),
     yazi(162, 152, f'{a} cm'), yazi(114, 24, f'{c} cm'), yazi(50, 87, f'{h} cm', 15, KK, 'end'),
     yazi(230, 80, f'{egik} cm', 15, KK, 'start')]
ekle('Şekilde bir dik yamuk ve dört kenarının uzunlukları verilmiştir.', svg(286, 160, *g), 'Yamuğun alanı kaç santimetrekaredir?',
     ss(72, 90, 96, 144), Q((a + c) * h, 2), f'Yükseklik tabanlara dik olan {h} cm’dir: ({a} + {c}) · {h} : 2 = {(a+c)*h//2} cm²')

# ===== 3 köşegen parçaları =====
y1, y2 = 5, 9
cx, cy, p, q = 155, 74, 126, 66
g = [cok([(cx - p, cy), (cx, cy - q), (cx + p, cy), (cx, cy + q)]), cz(cx - p, cy, cx + p, cy, KK, 1.3, True),
     cz(cx, cy - q, cx, cy + q, KK, 1.3, True), dika(cx, cy), daire(cx, cy, 3.5, KK),
     yazi(cx + 52, cy + 19, f'{y2} cm'), yazi(cx - 8, cy - 25, f'{y1} cm', 15, KK, 'end'), yazi(cx - 12, cy + 18, 'O', 14)]
ekle('Eşkenar dörtgenin köşegenleri O noktasında birbirini ortalar. Şekilde köşegenlerin yarılarından ikisi verilmiştir.',
     svg(310, 148, *g), 'Eşkenar dörtgenin alanı kaç santimetrekaredir?',
     ss(45, 90, 180, 360), Q((2 * y1) * (2 * y2), 2), f'Köşegenler {2*y1} cm ve {2*y2} cm: {2*y1} · {2*y2} : 2 = {2*y1*y2} cm²')

# ===== 4 çember uzunluğundan alan =====
ip = 36
g = [daire(150, 76, 68, DOLGU, A, 5), daire(150, 76, 3.5, KK), cz(150, 76, 218, 76), yazi(184, 68, 'r'),
     yazi(150, 168, f'kenarının uzunluğu {ip} cm', 14, A)]
r4 = Q(ip) / (2 * P3)
ekle(f'Daire biçimindeki bir kartonun kenarı bir iple tam bir tur sarılıyor. İpin uzunluğu {ip} cm’dir.', svg(300, 176, *g),
     'Kartonun bir yüzünün alanı kaç santimetrekaredir? (π = 3 alınız.)',
     ss(36, 72, 108, 432), P3 * r4 ** 2, f'2 · 3 · r = {ip} → r = {r4}; 3 · {r4} · {r4} = {P3*r4**2} cm²')

# ===== 5 eş dilimlerde merkez açı =====
es, boyali = 9, 4
g = [dilim(150, 82, 74, i * 360 / es, (i + 1) * 360 / es, K if i < boyali else '#fff') for i in range(es)]
g.append(daire(150, 82, 3.5, KOYU))
aci5 = Q(360, es) * boyali
ekle(f'Daire {es} eş dilime ayrılmış, yan yana {boyali} dilim boyanmıştır.', svg(300, 164, *g),
     'Boyalı bölgenin merkez açısı kaç derecedir?', ss(40, 90, 120, 160, ek='°'), aci5,
     f'360° : {es} = 40°; {boyali} · 40° = {aci5}°')

# ===== 6 bisiklet tekerleği (senaryo) =====
cap, tur = 70, 50
g = []
for x in (78, 222):
    g.append(daire(x, 80, 48, 'none', KK, 5) + daire(x, 80, 4, KK))
    g += [cz(x, 80, *nok(x, 80, 46, t), '#7fb3bd', 1.2) for t in range(0, 360, 45)]
g.append(cz(78, 80, 128, 40, K, 4) + cz(128, 40, 200, 40, K, 4) + cz(200, 40, 222, 80, K, 4) + cz(128, 40, 150, 80, K, 4)
         + cz(150, 80, 200, 40, K, 4) + cz(78, 80, 150, 80, K, 4) + cz(128, 40, 122, 24, K, 4) + cz(112, 24, 134, 24, KOYU, 5)
         + cz(200, 40, 196, 18, K, 4) + cz(196, 18, 212, 18, KOYU, 5))
g += [olcu(30, 140, 126, 140), yazi(78, 160, f'çap {cap} cm', 14)]
yol = P3 * cap * tur / 100
ekle(f'Deniz’in bisikletinin tekerleklerinin çapı {cap} cm’dir. Deniz düz yolda giderken tekerlek {tur} tam tur dönüyor.',
     svg(300, 168, *g), 'Deniz kaç metre yol almıştır? (π = 3 alınız.)', ss(35, 105, 210, 1050), yol,
     f'1 turda 3 · {cap} = {3*cap} cm; {tur} turda {3*cap*tur} cm = {sayi(yol)} m', senaryo=True)

# ===== 7 yarıçap üç katı =====
r1, kat = 2, 3
g = [daire(52, 98, 26), cz(52, 98, 78, 98), yazi(65, 91, 'r', 15), daire(52, 98, 3, KK),
     daire(206, 82, 26 * kat), cz(206, 82, 284, 82), yazi(245, 74, f'{kat}r', 15), daire(206, 82, 3, KK)]
ekle(f'Büyük dairenin yarıçapı, küçük dairenin yarıçapının {kat} katıdır.', svg(300, 164, *g),
     'Büyük dairenin alanı, küçük dairenin alanının kaç katıdır? (π = 3 alınız.)', ss(3, 6, 9, 27),
     (P3 * (kat * r1) ** 2) / (P3 * r1 ** 2), f'π(3r)² = 9πr²: 9 katıdır.')

# ===== 8 dilim biçimli çiçek tarhı: çevre (senaryo) =====
men, ac = 5, 144
ciz8 = 118          # şematik: çizilen açı yazılan açı değil
sx, sy = 150, 112
g = [dilim(sx, sy, 92, 90 - ciz8 / 2, 90 + ciz8 / 2, '#cdebf6', A, 4), aci(sx, sy, 90 - ciz8 / 2, 90 + ciz8 / 2, f'{ac}°', 22, 40)]
mx, my = nok(sx, sy, 92, 90 - ciz8 / 2)
g += [yazi((sx + mx) / 2 + 8, (sy + my) / 2 + 18, f'{men} m', 15, KK, 'start')]
cit = 2 * P3 * men * Q(ac, 360) + 2 * men
ekle(f'Bahçedeki daire dilimi biçimli çiçek tarhının yarıçapı {men} m, merkez açısı {ac}°’dir. Tarhın çevresinin tamamına çit çekilecektir.',
     svg(300, 122, *g), 'Kaç metre çit gerekir? (π = 3 alınız.)', ss(12, 22, 30, 40), cit,
     f'Yay 2 · 3 · 5 · 144/360 = 12 m; iki yarıçap 10 m; 12 + 10 = {sayi(cit)} m', senaryo=True)

# ===== 9 kemerli pencere (senaryo) =====
en, boy = 8, 11
u = 9
x0, yt = 114, 46
w_, hh = en * u, boy * u
g = [f'<path d="M{x0} {yt+hh}V{yt}A{w_/2} {w_/2} 0 0 1 {x0+w_} {yt}V{yt+hh}Z" fill="{DOLGU}" stroke="{KK}" stroke-width="4"/>',
     cz(x0, yt, x0 + w_, yt, KK, 1.4, True), olcu(x0, yt + hh + 14, x0 + w_, yt + hh + 14),
     yazi(x0 + w_ / 2, yt + hh + 35, f'{en} dm'), olcu(x0 - 16, yt, x0 - 16, yt + hh), yazi(x0 - 26, yt + hh / 2 + 5, f'{boy} dm', 15, KK, 'end')]
cev = P3 * en / 2 + 2 * boy + en
ekle('Bir pencere, dikdörtgen ile üstündeki yarım daireden oluşuyor. Pencerenin yalnız dış kenarına çıta çakılacaktır.',
     svg(300, yt + hh + 42, *g), 'Kaç desimetre çıta gerekir? (π = 3 alınız.)', ss(42, 50, 54, 112), cev,
     f'Yarım çember 3 · 4 = 12; 12 + 11 + 11 + 8 = {cev} dm', senaryo=True)

# ===== 10 yaydan yarıçap =====
al, yy = 45, 6
ciz10 = 68          # şematik çizim
g = [daire(150, 62, 56, '#fff', KK, 1.6), dilim(150, 62, 56, 0, ciz10, '#fff', KK, 1.6), aci(150, 62, 0, ciz10, f'{al}°', 16, 33),
     daire(150, 62, 3.5, KK), f'<path d="M206 62A56 56 0 0 0 {nok(150,62,56,ciz10)[0]:.1f} {nok(150,62,56,ciz10)[1]:.1f}" fill="none" stroke="{A}" stroke-width="5"/>',
     yazi(212, 34, f'{yy} cm', 15, A, 'start'), yazi(180, 80, 'r = ?')]
r10 = Q(yy) / (2 * P3 * Q(al, 360))
ekle(f'Şekildeki çemberde {al}°’lik merkez açının gördüğü yayın uzunluğu {yy} cm’dir.', svg(300, 122, *g),
     'Çemberin yarıçapı kaç santimetredir? (π = 3 alınız.)', ss(8, 12, 16, 48), r10,
     f'45° turun 1/8’i: çember 8 · 6 = 48 cm; 2 · 3 · r = 48 → r = {r10}')

# ===== 11 karo boyama (senaryo) =====
e, f, boya = 24, 15, 1440
g = [cok([(52, 40), (118, 10), (184, 40), (118, 70)], DOLGU), cz(52, 40, 184, 40, KK, 1.2, True), cz(118, 10, 118, 70, KK, 1.2, True),
     olcu(52, 84, 184, 84), yazi(118, 103, f'{e} cm', 14), olcu(38, 10, 38, 70), yazi(30, 45, f'{f}', 14, KK, 'end'),
     yazi(30, 60, 'cm', 14, KK, 'end'), yazi(188, 24, '1 karo', 13, KK, 'start'),
     f'<path d="M250 34h56l-7 56h-42z" fill="{AA}" stroke="{KK}" stroke-width="1.8"/>', f'<path d="M252 34q26 -36 52 0" fill="none" stroke="{KK}" stroke-width="2"/>',
     yazi(278, 68, 'boya', 13)]
adet = Q(boya) / Q(e * f, 2)
ekle(f'Eşkenar dörtgen biçimindeki eş karoların köşegenleri {e} cm ve {f} cm’dir. Bir kutu boya 1440 cm² yüzey boyuyor.',
     svg(316, 108, *g), 'Bir kutu boyayla kaç karonun birer yüzü boyanabilir?', ss(2, 4, 6, 8), adet,
     f'Bir karo {e} · {f} : 2 = {e*f//2} cm²; 1440 : {e*f//2} = {adet}', senaryo=True)

# ===== 12 iki yoldan alan =====
e, f, kenar = 12, 16, 10
assert (e / 2) ** 2 + (f / 2) ** 2 == kenar ** 2
s_ = 10
# şematik: kenarlar eş, çizilen yükseklik/kenar oranı gerçek değil (0,74)
V = [(20, 102), (120, 102), (187.3, 28), (87.3, 28)]
g = [cok(V),
     cz(V[3][0], V[3][1], V[3][0], 102, KK, 1.6), dika(V[3][0], 102), yazi(V[3][0] + 9, 70, 'h = ?', 14, KK, 'start'),
     yazi(70, 124, f'{kenar} cm')]
h12 = Q(e * f, 2) / kenar
ekle(f'Bir kenarı {kenar} cm olan eşkenar dörtgenin köşegenleri {e} cm ve {f} cm’dir.', svg(208, 132, *g),
     'Bu eşkenar dörtgenin yüksekliği (h) kaç santimetredir?', ss('4.8', '9.6', 12, '19.2'), h12,
     f'Alan {e} · {f} : 2 = {e*f//2}; {kenar} · h = {e*f//2} → h = {sayi(h12)} cm')

# ===== 13 alanı eşit kare ve yamuk =====
kk_, c13, h13 = 8, 6, 8
g = [dik(10, 26, 88, 88), yazi(54, 135, f'{kk_} cm'),
     cok([(140, 114), (290, 114), (248, 26), (182, 26)]), cz(182, 26, 182, 114, KK, 1.4, True), dika(182, 114),
     yazi(191, 76, f'{h13} cm', 15, KK, 'start'), yazi(215, 18, f'{c13} cm'), yazi(215, 135, 'a = ?')]
a13 = Q(2 * kk_ ** 2, h13) - c13
ekle('Şekildeki karenin alanı ile yamuğun alanı birbirine eşittir.', svg(320, 142, *g),
     'Yamuğun alt tabanı (a) kaç santimetredir?', ss(10, 12, 16, 26), a13,
     f'Kare 64 cm²; (a + 6) · 8 : 2 = 64 → a + 6 = 16 → a = {a13}')

# ===== 14 cam silecek: yaydan alana (senaryo) =====
r14, yay14 = 40, 100
g = [f'<path d="M16 8H304L318 150H2Z" fill="{ACIK}" stroke="{KK}" stroke-width="2"/>',
     dilim(160, 138, 108, 30, 150, '#cdebf6', K, 1.6),
     '<path d="M{:.1f} {:.1f}A108 108 0 0 0 {:.1f} {:.1f}" fill="none" stroke="{}" stroke-width="5"/>'.format(*nok(160, 138, 108, 30), *nok(160, 138, 108, 150), A),
     cz(160, 138, *nok(160, 138, 108, 62), KOYU, 5), daire(160, 138, 7, KK), yazi(96, 34, f'{yay14} cm', 15, A, 'end')]
lx, ly = nok(160, 138, 62, 62)
g.append(yazi(lx - 10, ly + 2, f'{r14} cm', 15, KK, 'end'))
al14 = P3 * r14 ** 2 * (Q(yay14) / (2 * P3 * r14))
ekle(f'Bir aracın {r14} cm’lik sileceğinin tamamında lastik vardır. Silecek bir yandan öbür yana giderken ucu {yay14} cm’lik bir yay çiziyor.',
     svg(320, 156, *g).replace('width="320" height="156"', 'width="322" height="180"'), 'Sileceğin temizlediği bölge kaç santimetrekaredir? (π = 3 alınız.)', ss(100, 1000, 1600, 2000), al14,
     f'Çember 2 · 3 · 40 = 240 cm; 100/240 = 5/12; 3 · 40 · 40 = 4800; 4800 · 5 : 12 = {al14} cm²', senaryo=True)

# ===== 15 en büyük dilim =====
dil = {'K': (6, 90), 'L': (4, 180), 'M': (12, 30), 'N': (3, 360)}
g = []
for i, (ad, (r, t)) in enumerate(dil.items()):
    cx, cy = 80 + (i % 2) * 160, 70 + (i // 2) * 126
    pr = {'K': 56, 'L': 44, 'M': 66, 'N': 34}[ad]
    if t == 360:
        g.append(daire(cx, cy, pr) + cz(cx, cy, cx + pr, cy) + daire(cx, cy, 3, KK))
    elif t == 180:
        g.append(dilim(cx, cy + 16, pr, 0, 180) + aci(cx, cy + 16, 0, 180, '180°', 12, 27))
    elif t == 90:
        g.append(dilim(cx - 28, cy + 28, pr, 0, 90) + dika(cx - 28, cy + 28, 11, -11) + yazi(cx - 8, cy + 8, '90°', 14, A))
    else:
        g.append(dilim(cx - 36, cy + 20, pr, 0, 30) + yazi(cx + 4, cy + 14, '30°', 13, A))
    g.append(yazi(cx, cy + 50, f'{ad}: r = {r} cm', 14))
alan = {k: Q(r * r * t, 360) for k, (r, t) in dil.items()}
buyuk = max(alan, key=alan.get)
assert list(alan.values()).count(alan[buyuk]) == 1
ekle('Üçü daire dilimi, biri daire olan dört şekil verilmiştir.', svg(320, 256, *g),
     'Alanı en büyük olan şekil hangisidir? (π = 3 alınız.)', [(k, k) for k in dil], buyuk,
     'K = 27, L = 24, M = 36, N = 27 (cm²): en büyüğü M’dir.', sirali=False)

# ===== 16 çatı boyama (senaryo) =====
a16, c16, h16, lt = 10, 6, 4, 8
g = [dik(56, 112, 208, 46, '#fff', KK, 1.8), dik(142, 126, 36, 32, ACIK),
     cok([(30, 112), (290, 112), (238, 22), (82, 22)], AA), cz(82, 22, 82, 112, KK, 1.4, True), dika(82, 112),
     yazi(91, 72, f'{h16} m', 15, KK, 'start'), yazi(160, 16, f'{c16} m'), yazi(205, 104, f'{a16} m')]
kutu_ = Q((a16 + c16) * h16, 2) * 2 / lt
ekle(f'Bir çatının yamuk biçimli eş iki yüzü boyanacaktır; şekilde bunlardan biri görülüyor. 1 litre boya {lt} m² yüzey boyuyor.',
     svg(320, 164, *g), 'İki yüz için kaç litre boya gerekir?', ss(2, 4, 6, 8), kutu_,
     f'Bir yüz (10 + 6) · 4 : 2 = 32 m²; iki yüz 64 m²; 64 : 8 = {kutu_} L', senaryo=True)

# ===== 17 yamuk: paralelkenar + üçgen =====
a17, c17, pk = 14, 6, 48
P = [(20, 130), (300, 130), (196, 26), (96, 26)]      # şematik
E = (P[0][0] + P[2][0] - P[3][0], 130)                # sol yan kenara paralel
g = [cok([P[0], E, P[2], P[3]], '#fff'), cok([E, P[1], P[2]], DOLGU), yazi(160, 153, f'{a17} cm'), yazi(146, 18, f'{c17} cm'),
     yazi(108, 86, f'{pk} cm²', 15), yazi(204, 98, '?', 22)]
h17 = Q(pk, c17)
al17 = (a17 - c17) * h17 / 2
ekle('Yamuk, sol yan kenarına paralel bir doğru parçasıyla bir paralelkenar ve bir üçgene ayrılmıştır. Paralelkenarın alanı 48 cm²’dir.',
     svg(320, 160, *g), 'Boyalı üçgenin alanı kaç santimetrekaredir?', ss(16, 24, 32, 64), al17,
     f'h = 48 : 6 = {h17} cm; üçgenin tabanı 14 − 6 = 8 cm; 8 · {h17} : 2 = {al17} cm²')

# ===== 18 iki dilim arasında orantı =====
kA, kAlan, lAlan = 50, 15, 42
g = [daire(150, 82, 72, '#fff', KK, 1.6), dilim(150, 82, 72, 10, 80), dilim(150, 82, 72, 150, 260, AA),
     aci(150, 82, 10, 80, f'{kA}°', 17, 34), aci(150, 82, 150, 260, '?', 17, 32), daire(150, 82, 3.5, KK),
     yazi(*nok(150, 82, 54, 48), 'K'), yazi(*nok(150, 82, 54, 208), 'L')]
a18 = Q(lAlan, kAlan) * kA
ekle(f'Bir dairede merkez açısı {kA}° olan K diliminin alanı {kAlan} cm², L diliminin alanı {lAlan} cm²’dir.', svg(300, 164, *g),
     'L diliminin merkez açısı kaç derecedir?', ss(105, 120, 130, 140, ek='°'), a18,
     f'Alan açıyla orantılı: 15 cm² → 50°; 3 cm² → 10°; 42 cm² → {a18}°')

# ===== 19 koşu parkuru (senaryo) =====
duz, cp, tur19 = 70, 40, 3
g = [f'<path d="M84 22H224A52 52 0 0 1 224 126H84A52 52 0 0 1 84 22Z" fill="{DOLGU}" stroke="{A}" stroke-width="6"/>',
     cz(84, 22, 84, 126, KK, 1.3, True), cz(224, 22, 224, 126, KK, 1.3, True), olcu(84, 144, 224, 144),
     yazi(154, 165, f'{duz} m'), olcu(100, 22, 100, 126), yazi(109, 80, f'{cp} m', 15, KK, 'start')]
yol19 = tur19 * (2 * duz + P3 * cp)
ekle(f'Koşu parkuru iki düz yol ile iki yarım çemberden oluşuyor. Ece parkurun çevresinde {tur19} tur koşuyor.',
     svg(300, 172, *g).replace('width="300" height="172"', 'width="322" height="185"'), 'Ece toplam kaç metre koşar? (π = 3 alınız.)', ss(260, 780, 1140, 1620), yol19,
     f'1 tur: 70 + 70 + 3 · 40 = 260 m; 3 tur: {yol19} m', senaryo=True)

# ===== 20 dört çeyrek daire =====
kare = 20
r20 = kare // 2
x0, y0, L = 50, 8, 200
R = L / 2
g = [dik(x0, y0, L, L, K, KK, 2)]
for (cx, cy, a1) in ((x0, y0, 270), (x0 + L, y0, 180), (x0 + L, y0 + L, 90), (x0, y0 + L, 0)):
    g.append(dilim(cx, cy, R, a1, a1 + 90, '#fff', KK, 1.6))
g += [olcu(x0, y0 + L + 14, x0 + L, y0 + L + 14), yazi(x0 + L / 2, y0 + L + 35, f'{kare} cm')]
al20 = kare ** 2 - 4 * P314 * r20 ** 2 / 4
ekle('Karenin her köşesi merkez olacak biçimde, yarıçapı karenin kenarının yarısı olan dört çeyrek daire çizilmiştir.',
     svg(300, 250, *g), 'Boyalı bölgenin alanı kaç santimetrekaredir? (π = 3,14 alınız.)', ss(86, 214, 314, 372), al20,
     f'Dört çeyrek daire 1 daire eder: 3,14 · 10 · 10 = 314; 400 − 314 = {al20} cm²')

# ---------- denetim ----------
assert len(SORU) == 20
senaryolu = [i for i, z in enumerate(SORU, 1) if z['senaryo']]
assert 6 <= len(senaryolu) <= 7, senaryolu
anahtar = ''.join(z['harf'] for z in SORU)


# ---------- sayfa ----------
def soru(n, z):
    k = 2 if n in () else 4
    return (f'<div class="soru"><span class="no">{n}</span><p>{z["metin"]}</p>{z["sekil"]}<p>{z["sor"]}</p>'
            f'<div class="siklar" style="grid-template-columns:repeat({k},1fr)">'
            + ''.join(f'<div class="sik"><b>{h})</b> {o}</div>' for h, o in zip('ABCD', z['sik'])) + '</div></div>')


KIR = (3, 5, 8, 11, 14, 16, 19)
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
.anahtar{width:calc(100% - 2px)!important}.anahtar th,.anahtar td{border-color:#8fc6cf}
.cozumler{font-size:12.8px;line-height:19px}.cozum{margin-bottom:9px}
body>.serit,body>.bolum,.baslik-kutusu{margin-right:2px}
'''
H = ('<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8">'
     '<meta name="ust-yazi" content="7. Sınıf Matematik • Daire ve Dörtgen Alanları"><meta name="tema" content="lgs">'
     f'<meta name="qr" content="https://pdf.mustafaktoriyel.com/k/{PID}/">'
     f'<link rel="stylesheet" href="../sablon.css"><title>Daire ve Dörtgen Alanları – Yeni Nesil Test</title><style>{CSS}</style></head><body>'
     '<div class="baslik-kutusu"><img class="logo-tam" src="../logo-tam.png" alt="mustafaktoriyel"><div><h1>7. Sınıf Matematik<br>'
     'Daire ve Dörtgenler – Yeni Nesil Test</h1><div class="alt">Daire alanı&nbsp;• Yay uzunluğu&nbsp;• Daire dilimi&nbsp;• '
     'Yamuk&nbsp;• Eşkenar dörtgen</div></div></div>'
     '<div class="bilgi"><span class="a">Adı Soyadı:</span><span class="b">Sınıf:</span><span class="c">No:</span><span class="d">Süre: 40 dk</span></div>'
     '<div class="serit">Bu test <b>20 sorudan</b> oluşmaktadır. Her sorunun yalnızca bir doğru cevabı vardır. '
     '<b>Şekiller ölçekli değildir.</b> Önce <b>konu özetini</b> gözden geçirmen önerilir.</div>'
     f'<div class="bolum">DAİRE VE DÖRTGEN ALANLARI <span class="t">(Sorular 1–20)</span></div><div class="sorular">{sorular}</div>'
     f'<div style="break-before:page"></div><div class="bolum">CEVAP ANAHTARI</div>{tablo}'
     f'<div class="bolum">KISA ÇÖZÜMLER</div><div class="cozumler">{cozumler}</div></body></html>')
with open(os.path.join(D, 'test.html'), 'w', encoding='utf-8') as f:
    f.write(H)
print(anahtar, 'senaryolu:', senaryolu, Counter(anahtar))
assert Counter(anahtar) == Counter(A=5, B=5, C=5, D=5), Counter(anahtar)
assert not any(anahtar[i] == anahtar[i + 1] == anahtar[i + 2] for i in range(18)), anahtar
