"""6. Sınıf Geometrik Şekiller yeni nesil test (20 soru, 4 şık). Kullanım: python3 uret.py  ->  test.html
Her cevap, sorunun verilerinden hesaplanır; dört şıktan yalnız birinin doğru olduğu assert ile denetlenir.
Şekiller bilerek ölçekli değildir (çizim açıları soru verilerinden farklıdır)."""
import os, sys, math
from collections import Counter
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.dont_write_bytecode = True
from ayt_ozet import TEMALAR

PID = '6-sinif-geometrik-sekiller-yeni-nesil-test'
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


def aci_yonu(p, q):
    return math.degrees(math.atan2(p[1] - q[1], q[0] - p[0])) % 360


def isaret(p, u, v, m=None, r=28, mr=None, sari=True, boy=14, yr=KOYU):
    """p köşesinde u ve v yönleri arasındaki (180°'den küçük) açı yayı ve yazısı."""
    if (v - u) % 360 > 180:
        u, v = v, u
    v = u + (v - u) % 360
    g = dilim(*p, r, u, v, AA if sari else DOLGU, A if sari else K)
    if m is not None:
        g += aci_yazi(*p, mr or r + 17, u, v, m, KOYU if m != '?' else A, 18 if m == '?' else boy)
    return g


def ic(a, b, c, m=None, **kw):
    """b köşesinde ba ile bc arasındaki açı."""
    return isaret(b, aci_yonu(b, a), aci_yonu(b, c), m, **kw)


def ad(p, h, dx=0, dy=0, boy=16):
    return yazi(p[0] + dx, p[1] + dy, h, boy)


def uz(p, q, L):
    """q'dan p→q doğrultusunda L kadar öteye."""
    return yon(q[0], q[1], L, aci_yonu(p, q))


def kes(y, p, t):
    """p'den geçen t açılı doğrunun y yatayını kestiği nokta."""
    return p[0] + (p[1] - y) / math.tan(math.radians(t)), y


def paralel_isareti(x, y, a=0):
    p = (x, y)
    s = yon(*p, 9, a + 150)
    t = yon(*p, 9, a - 150)
    return f'<path d="M{s[0]:.1f} {s[1]:.1f}L{x:.1f} {y:.1f}L{t[0]:.1f} {t[1]:.1f}" fill="none" stroke="{KK}" stroke-width="2.4"/>'


# ===== 1 üç paralel doğru =====
v1 = 63
t = 72
P = (206, 36)
Q, R = kes(96, P, t), kes(156, P, t)
g = []
for y, h, n in ((36, 'd<tspan font-size="11" dy="3">1</tspan>', 0), (96, 'd<tspan font-size="11" dy="3">2</tspan>', 1), (156, 'd<tspan font-size="11" dy="3">3</tspan>', 2)):
    g.append(yazi(18, y - 7, h, 15))
g.append(isaret(P, 0, t, f'{v1}°', r=24, mr=42) + isaret(R, 0, t, '?', r=24, mr=40, sari=False))
for y in (36, 96, 156):
    g.append(cz(10, y, 310, y, K, 2.6))
g.append(cz(*yon(*P, 24, t), *yon(*R, 24, t + 180)))
s = svg(320, 184, *g, gen=290)
ekle('d<sub>1</sub>, d<sub>2</sub> ve d<sub>3</sub> doğruları birbirine paraleldir. Bir kesen üçünü de kesiyor.', s,
     '“?” ile gösterilen açı kaç derecedir?', der(27, 63, 117, 126), v1, f'İki açı yöndeştir: {v1}°')

# ===== 2 dış ters çifti =====
rot, t = 78, 68


def dondur(p, c=(160, 110)):
    a = math.radians(rot)
    x, y = p[0] - c[0], c[1] - p[1]
    return c[0] + x * math.cos(a) - y * math.sin(a), c[1] - x * math.sin(a) - y * math.cos(a)


ct = 1 / math.tan(math.radians(t))
P0, Q0 = (160 + 40 * ct, 70), (160 - 40 * ct, 150)
P, Q = dondur(P0), dondur(Q0)
g = [cz(*dondur((55, 70)), *dondur((265, 70)), K, 2.6), cz(*dondur((55, 150)), *dondur((265, 150)), K, 2.6),
     cz(*dondur(yon(*P0, 62, t)), *dondur(yon(*Q0, 62, t + 180))), daire(*P, 4), daire(*Q, 4)]
harf = dict(zip(range(1, 9), 'abcdefgh'))


def konum(i):
    """(üst/alt, iç/dış, kesenin yanı)"""
    cift = 0 if i <= 4 else 1
    q = (i - 1) % 4               # 0 üst-sol, 1 üst-sağ, 2 alt-sol, 3 alt-sağ
    disarida = (q < 2) if cift == 0 else (q >= 2)
    return cift, disarida, q % 2


for i in range(1, 9):
    p = P if i <= 4 else Q
    a1, a2 = [(t, 180), (0, t), (180, 180 + t), (180 + t, 360)][(i - 1) % 4]
    g.append(aci_yazi(*p, 25, a1 + rot, a2 + rot, harf[i], A, 16))
s = svg(320, 220, *g, gen=270)


def dis_ters(u, v):
    i, j = [k for h in (u, v) for k, x in harf.items() if x == h]
    a, b = konum(i), konum(j)
    return a[0] != b[0] and a[1] and b[1] and a[2] != b[2]


ciftler = ['cf', 'ae', 'ag', 'bg']
ekle('Birbirine paralel iki doğru bir kesenle kesiliyor. Oluşan açılar harflerle adlandırılmıştır.', s,
     'Aşağıdaki çiftlerden hangisi <b>dış ters</b> açılardır?', [(f'{u} ile {v}', dis_ters(u, v)) for u, v in ciftler], True,
     'b ile g paralellerin dışında, kesenin farklı yanlarında ve farklı kesişimlerdedir.', sirali=False)

# ===== 3 ütü masası (senaryo) =====
a = 52
ust, alt = 40, 160
X = (160, 100)
t = 62
p1, p2 = kes(alt, X, t), kes(ust, X, t)
q1, q2 = kes(alt, X, 180 - t), kes(ust, X, 180 - t)
g = [f'<path d="M20 {ust-4}Q36 {ust-22} 80 {ust-20}H290Q300 {ust-12} 290 {ust-4}Z" fill="{AA}" stroke="{A}" stroke-width="1.6"/>',
     cz(10, alt + 3, 310, alt + 3, SOLUK, 3), isaret(p1, 0, t, f'{a}°', r=24, mr=42),
     isaret(p2, 180, 180 + t, '?', r=24, mr=40, sari=False),
     cz(20, ust, 292, ust, KK, 4), cz(*p1, *p2, KK, 4), cz(*q1, *q2, '#8aa3a9', 4), daire(*X, 5),
     ad((270, alt - 8), 'zemin', boy=13), ad((262, ust + 18), 'tabla', boy=13)]
s = svg(320, 170, *g, gen=300)
ekle(f'Bir ütü masasının tablası zemine paraleldir. Ayaklardan birinin zeminle yaptığı açı {a}°’dir.', s,
     'Aynı ayağın tablayla yaptığı “?” açısı kaç derecedir?', der(38, 52, 128, 142), a,
     f'Ayak, paralel tabla ve zemin için kesendir. İç ters açılar eşittir: {a}°', senaryo=True)

# ===== 4 merdiven korkuluğu (senaryo) =====
a = 58
e = 36
B = lambda x: 126 - (x - 90) * math.tan(math.radians(e))     # korkuluk
P, Q = (90, B(90)), (226, B(226))
g = []
for i in range(5):
    x, y = 36 + i * 52, 186 - i * 33
    g.append(dik(x, y, 52, 190 - y, '#e7eef0', '#9fb6bb', 1.4))
g += [isaret(P, 90, e, f'{a}°', r=24, mr=42), isaret(Q, 270, e, '?', r=22, mr=38, sari=False),
      cz(*yon(*P, 52, e + 180), *yon(*Q, 30, e), '#8a5a00', 6)]
for p in (P, Q):
    g.append(cz(p[0], p[1] - (34 if p is P else 24), p[0], 153 if p is P else 87, KK, 3.6) + daire(*p, 4.5))
g.append(ad(P, '1. dikme', -40, -22, 13) + ad(Q, '2. dikme', -44, -12, 13))
s = svg(320, 192, *g, gen=306)
ekle(f'Merdiven korkuluğunun dik çubukları birbirine paraleldir. Düz tırabzan, 1. dikmeyle üst sağda {a}°’lik açı yapıyor.', s,
     'Tırabzanın 2. dikmeyle alt sağda yaptığı “?” açısı kaç derecedir?', der(32, 58, 122, 148), 180 - a,
     f'2. dikmede üst sağ açı {a}° (yöndeş); yanındaki açı 180 − {a} = {180 - a}°', senaryo=True)

# ===== 5 üç açının toplamı =====
a = 112
t = 58
P = (188, 44)
Q = kes(132, P, t)
g = [isaret(P, t, 180, f'{a}°', r=24, mr=43), isaret(P, 180 + t, 360, '?', r=24, mr=40, sari=False),
     isaret(Q, t, 180, '?', r=24, mr=40, sari=False), isaret(Q, 0, t, '?', r=30, mr=45, sari=False),
     cz(14, 44, 306, 44, K, 2.6), cz(14, 132, 306, 132, K, 2.6), cz(*yon(*P, 40, t), *yon(*Q, 40, t + 180)),
     yazi(300, 36, 'm', 15, K), yazi(300, 124, 'n', 15, K)]
s = svg(320, 172, *g, gen=300)
tum = a + a + (180 - a)
ekle(f'm ve n doğruları paraleldir. Kesenle oluşan açılardan biri {a}°’dir.', s,
     '“?” ile gösterilen üç açının toplamı kaç derecedir?', der(204, 248, 272, 292), tum,
     f'Açılar {a}°, {a}° ve 180 − {a} = {180 - a}°; toplam {tum}°')

# ===== 6 çapraz kurdeleler (senaryo) =====
dik_mi6 = False
egim = 1 / math.tan(math.radians(62))
sol, en = 100, 46                                  # eğik kurdelenin alt uçtaki sol kenarı ve yatay eni
kx = lambda x0, y: x0 + (148 - y) * egim
g = [dik(10, 46, 300, 66, AA, A, 1.6),
     cok([(kx(sol, 148), 148), (kx(sol + en, 148), 148), (kx(sol + en, 8), 8), (kx(sol, 8), 8)], '#b9e2e8', K, 1.6),
     cok([(kx(sol, 112), 112), (kx(sol + en, 112), 112), (kx(sol + en, 46), 46), (kx(sol, 46), 46)], '#fff', KK, 2.6),
     yazi(kx(sol + en / 2, 79), 85, '?', 18, A)]
s = svg(320, 154, *g, gen=290)
tur = 'Dikdörtgen' if dik_mi6 else 'Paralelkenar'
ekle('Defne enleri farklı iki düz kurdeleyi birbirine dik olmayacak biçimde üst üste koyuyor. Her kurdelenin iki kenarı birbirine paraleldir.', s,
     'Kurdelelerin üst üste geldiği “?” bölgesi kesinlikle hangi dörtgendir?',
     [(x, x) for x in ['Kare', 'Dikdörtgen', 'Eşkenar dörtgen', 'Paralelkenar']], tur,
     'Dörtgenin karşılıklı kenarları paraleldir; kenarlar dik olmadığı için paralelkenardır.', senaryo=True, sirali=False)

# ===== 7 yanlış ifade =====
# her tür: (paralel kenar çifti sayısı, dört açı dik mi, dört kenar eşit mi) olabilecek örnekler
ORNEK = {'kare': [(2, True, True)], 'dikdörtgen': [(2, True, True), (2, True, False)],
         'eşkenar dörtgen': [(2, True, True), (2, False, True)],
         'paralelkenar': [(2, True, True), (2, True, False), (2, False, True), (2, False, False)]}


def kesin(x, y):
    """x adıyla verilen her şekil y midir?"""
    return all(o in ORNEK[y] for o in ORNEK[x])


ifade = [('K dikdörtgendir.', 'kare', 'dikdörtgen'), ('L paralelkenardır.', 'dikdörtgen', 'paralelkenar'),
         ('M karedir.', 'eşkenar dörtgen', 'kare'), ('K eşkenar dörtgendir.', 'kare', 'eşkenar dörtgen')]


def mini(x, ps, h):
    return cok([(x + a, b) for a, b in ps]) + yazi(x + 36, 92, h, 14)


s = svg(320, 100, mini(6, [(12, 66), (60, 66), (60, 18), (12, 18)], 'K'), mini(84, [(2, 66), (72, 66), (72, 24), (2, 24)], 'L'),
        mini(162, [(2, 44), (36, 62), (70, 44), (36, 26)], 'M'), mini(240, [(0, 66), (52, 66), (72, 22), (20, 22)], 'N'))
ekle('K kare, L dikdörtgen, M eşkenar dörtgen ve N paralelkenar biçimindedir.', s,
     'Aşağıdakilerden hangisi <b>kesin olarak söylenemez</b>?', [(m, kesin(x, y)) for m, x, y in ifade], False,
     'Eşkenar dörtgenin açıları 90° olmak zorunda değildir; M kare olmayabilir.', sirali=False)

# ===== 8 paralelkenar, iki karşı açı =====
top = 128
g = []
ps = [(40, 130), (216, 130), (282, 34), (106, 34)]
g.append(cok(ps, ACIK))
g.append(ic(ps[1], ps[0], ps[3], r=22) + ic(ps[3], ps[2], ps[1], r=22) + ic(ps[0], ps[1], ps[2], '?', r=20, mr=36, sari=False))
for p, h, dx, dy in zip(ps, 'ABCD', (-12, 12, 12, -12), (12, 12, -2, -2)):
    g.append(ad(p, h, dx, dy))
s = svg(320, 150, *g, gen=290)
ekle(f'ABCD paralelkenarında A ve C açılarının ölçüleri toplamı {top}°’dir.', s,
     'B açısı kaç derecedir?', der(52, 64, 116, 232), 180 - top // 2,
     f'A = C = {top} ÷ 2 = {top // 2}°; B = 180 − {top // 2} = {180 - top // 2}°')

# ===== 9 paralelkenarda köşegenler =====
k1, k2 = 14, 10
ps = [(36, 140), (220, 140), (284, 30), (100, 30)]
o = ((ps[0][0] + ps[2][0]) / 2, (ps[0][1] + ps[2][1]) / 2)
g = [cok(ps, ACIK), cz(*ps[0], *ps[2], A, 2.6), cz(*ps[1], *ps[3], K, 2.6), daire(*o, 4.5), ad(o, 'O', 0, 23)]
for p, h, dx, dy in zip(ps, 'KLMN', (-12, 12, 12, -12), (12, 12, -2, -2)):
    g.append(ad(p, h, dx, dy))
s = svg(320, 160, *g, gen=290)
ekle(f'KLMN paralelkenarında köşegenler O noktasında kesişiyor. |KM| = {k1} cm, |LN| = {k2} cm’dir.', s,
     '|KO| + |OL| toplamı kaç santimetredir?', say(10, 12, 17, 24), k1 // 2 + k2 // 2,
     f'Köşegenler birbirini ortalar: {k1 // 2} + {k2 // 2} = {k1 // 2 + k2 // 2} cm')

# ===== 10 abajur (senaryo) =====
dis = 104
a_, b_, c_, d_ = (72, 150), (262, 150), (212, 50), (122, 50)
g = [f'<path d="M{a_[0]} {a_[1]}L{b_[0]} {b_[1]}L{c_[0]} {c_[1]}L{d_[0]} {d_[1]}Z" fill="#fdf0cf" stroke="#8a5a00" stroke-width="3"/>',
     isaret(a_, aci_yonu(a_, d_), 180, f'{dis}°', r=22, mr=40), ic(a_, d_, c_, '?', r=20, mr=36, sari=False),
     cz(14, 150, a_[0], 150, KOYU, 2, True), cz(167, 150, 167, 182, '#8a5a00', 5), cz(130, 184, 204, 184, '#8a5a00', 6),
     ad(a_, 'A', 0, 20), ad(b_, 'B', 14, 8), ad(c_, 'C', 12, -4), ad(d_, 'D', -10, -6)]
s = svg(320, 190, *g, gen=290)
ekle(f'Bir abajurun yandan görünümü [AB] // [DC] olan yamuktur. [AB]’nin uzantısıyla [AD] arasındaki açı {dis}°’dir.', s,
     'Abajurun D köşesindeki “?” açısı kaç derecedir?', der(76, 104, 114, 256), dis,
     f'[AD] paralel kenarların kesenidir; iç ters açılar eşittir: {dis}°', senaryo=True)

# ===== 11 duvara dayalı merdiven (senaryo) =====
dis = 112
ayak, tepe, koseP = (112, 160), (246, 24), (246, 160)
g = [dik(246, 6, 30, 154, '#eadfd2', '#8a6d52', 1.6), cz(16, 160, 300, 160, KOYU, 3),
     isaret(ayak, aci_yonu(ayak, tepe), 180, f'{dis}°', r=22, mr=42),
     ic(ayak, tepe, koseP, '?', r=38, mr=55, sari=False), dikisaret(*koseP, 90, 13),
     cz(*ayak, *tepe, '#8a5a00', 6)]
for i in range(1, 7):
    p = (ayak[0] + (tepe[0] - ayak[0]) * i / 7, ayak[1] + (tepe[1] - ayak[1]) * i / 7)
    g.append(cz(*yon(*p, 8, 135), *yon(*p, 8, -45), '#8a5a00', 3))
g.append(ad((288, 90), 'duvar', boy=13).replace('<text ', '<text transform="rotate(90 288 90)" ') + ad((52, 178), 'zemin', boy=13))
s = svg(320, 184, *g, gen=272)
ekle(f'Bir merdiven dik bir duvara dayanmıştır. Merdivenin ayağında zeminle oluşan geniş açı {dis}°’dir.', s,
     'Merdiven ile duvar arasındaki “?” açısı kaç derecedir?', der(22, 68, 112, 158), dis - 90,
     f'Dış açı, komşu olmayan iki iç açının toplamıdır: {dis} − 90 = {dis - 90}°', senaryo=True)

# ===== 12 iki dış açıdan iç açı =====
x1, x2 = 130, 105
a_, b_, c_ = (62, 130), (248, 130), (132, 34)
g = [cok([a_, b_, c_], ACIK)]
g.append(isaret(a_, aci_yonu(a_, c_), 180, f'{x1}°', r=20, mr=39) + cz(*a_, *uz(b_, a_, 46)))
u = aci_yonu(a_, b_)
g.append(isaret(b_, u, aci_yonu(b_, c_), f'{x2}°', r=20, mr=40) + cz(*b_, *uz(a_, b_, 54)))
g.append(ic(a_, c_, b_, '?', r=22, mr=38, sari=False))
g += [ad(a_, 'A', 6, 20), ad(b_, 'B', -4, 20), ad(c_, 'C', 14, -4)]
s = svg(320, 188, *g, gen=280)
c_ic = 180 - (360 - x1 - x2)
ekle(f'ABC üçgeninde A köşesindeki bir dış açı {x1}°, B köşesindeki bir dış açı {x2}°’dir.', s,
     'C köşesindeki <b>iç</b> açı kaç derecedir?', der(55, 75, 125, 235), c_ic,
     f'C’deki dış açı 360 − {x1} − {x2} = {360 - x1 - x2}°; iç açı 180 − {360 - x1 - x2} = {c_ic}°')

# ===== 13 Ece'nin çubukları (senaryo) =====
boy1 = boy2 = 60
dik_mi = False
o = (160, 88)
g = []
for u, renk in ((24, '#8a5a00'), (156, '#b98a2e')):
    p, q = yon(*o, 112, u), yon(*o, 112, u + 180)
    g.append(cz(*p, *q, renk, 9) + daire(*p, 5) + daire(*q, 5))
    for k in (0, 180):
        m = yon(*o, 56, u + k)
        g.append(cz(*yon(*m, 10, u + 90), *yon(*m, 10, u - 90), KOYU, 2.4))
g.append(daire(*o, 6, AA, A, 2))
s = svg(320, 176, *g, gen=218)


def dortgen(esit, dikmi):
    return {(True, True): 'Kare', (True, False): 'Dikdörtgen', (False, True): 'Eşkenar dörtgen', (False, False): 'Dik açısız paralelkenar'}[esit, dikmi]


ekle(f'Ece {boy1} cm’lik iki eş çıtayı tam orta noktalarından çiviliyor. Çıtalar birbirine dik <b>değildir</b>. Sonra dört uca sırayla ip geriyor.', s,
     'İpin oluşturduğu dörtgen aşağıdakilerden hangisidir?',
     [(x, x) for x in ['Kare', 'Eşkenar dörtgen', 'Dik açısız paralelkenar', 'Dikdörtgen']], dortgen(boy1 == boy2, dik_mi),
     'Köşegenler birbirini ortalıyor ve eşit, ama dik değil: dikdörtgen.', senaryo=True, sirali=False)

# ===== 14 eşkenar dörtgende açı =====
v = 34
ps = [(20, 80), (160, 148), (300, 80), (160, 12)]       # A, B, C, D
o = (160, 80)
g = [cok(ps, ACIK), ic(o, ps[0], ps[1], f'{v}°', r=38, mr=56), ic(o, ps[1], ps[0], '?', r=18, mr=31, sari=False),
     cz(*ps[0], *ps[2], KK, 1.8), cz(*ps[1], *ps[3], KK, 1.8)]
for p, h, dx, dy in zip(ps, 'ABCD', (-10, 0, 10, 0), (5, 18, 5, -5)):
    g.append(ad(p, h, dx, dy))
g.append(ad(o, 'O', 12, -9))
s = f'<svg viewBox="0 -6 320 178" width="300" height="{178 * 300 / 320:.0f}">{"".join(g)}</svg>'
ekle(f'ABCD eşkenar dörtgeninde köşegenler O noktasında kesişiyor. OAB açısı {v}°’dir.', s,
     'OBA açısı kaç derecedir?', der(34, 44, 56, 146), 180 - 90 - v,
     f'Köşegenler dik kesişir, O’daki açı 90°: 180 − 90 − {v} = {90 - v}°')

# ===== 15 üçgenin içine parça =====
b_, c_, a_ = (30, 160), (292, 160), (120, 26)
d_ = (110, 160)
bb, bad = 50, 35
g = [cok([a_, b_, c_], ACIK), ic(a_, b_, c_, f'{bb}°', r=24, mr=42), ic(b_, a_, d_, f'{bad}°', r=36, mr=62),
     ic(a_, d_, c_, '?', r=18, mr=32, sari=False), cz(*a_, *d_, KK, 2.4), daire(*d_, 4),
     ad(a_, 'A', 0, -9), ad(b_, 'B', -12, 8), ad(c_, 'C', 12, 8), ad(d_, 'D', 0, 19)]
s = svg(320, 184, *g, gen=300)
ekle(f'ABC üçgeninde D noktası [BC] kenarı üzerindedir. B açısı {bb}°, BAD açısı {bad}°’dir.', s,
     'ADC açısı kaç derecedir?', der(50, 75, 85, 95), bb + bad,
     f'ADC, ABD üçgeninin dış açısıdır: {bb} + {bad} = {bb + bad}°')

# ===== 16 kenara paralel parça =====
va, vb = 58, 47
a_, b_, c_ = ucgen(30, 164, 262, 62, 52)
a_, b_, c_ = c_, a_, b_                                  # A üstte, B solda, C sağda
d_ = (a_[0] + (b_[0] - a_[0]) * .56, a_[1] + (b_[1] - a_[1]) * .56)
e_ = (a_[0] + (c_[0] - a_[0]) * .56, a_[1] + (c_[1] - a_[1]) * .56)
g = [cok([a_, b_, c_], ACIK), ic(b_, a_, c_, f'{va}°', r=18, mr=34), ic(a_, b_, c_, f'{vb}°', r=26, mr=45),
     ic(a_, e_, d_, '?', r=18, mr=31, sari=False), cz(*d_, *e_, KK, 2.6),
     ad(a_, 'A', 0, -9), ad(b_, 'B', -12, 8), ad(c_, 'C', 12, 8), ad(d_, 'D', -13, 2), ad(e_, 'E', 13, 2)]
s = f'<svg viewBox="0 {a_[1]-28:.0f} 320 {186-(a_[1]-28):.0f}" width="270" height="{(186-(a_[1]-28))*270/320:.0f}">{"".join(g)}</svg>'
ekle(f'ABC üçgeninde [DE] // [BC]’dir. A açısı {va}°, B açısı {vb}°’dir.', s, 'AED açısı kaç derecedir?',
     der(75, 105, 122, 133), 180 - va - vb,
     f'C = 180 − {va} − {vb} = {180 - va - vb}°; AED ile C yöndeştir.')

# ===== 17 aynı yandaki iki iç açı =====
kat, t = 3, 72
P = (190, 40)
Q = kes(140, P, t)
g = [isaret(P, 180 + t, 360, None, r=26, sari=True), isaret(Q, 0, t, '?', r=26, mr=42, sari=False),
     aci_yazi(*P, 58, 180 + t, 360, f'{kat} katı', KOYU, 14),
     cz(12, 40, 308, 40, K, 2.6), cz(12, 140, 308, 140, K, 2.6), cz(*yon(*P, 34, t), *yon(*Q, 34, t + 180)),
     yazi(292, 32, 'd<tspan font-size="11" dy="3">1</tspan>', 15, K), yazi(292, 132, 'd<tspan font-size="11" dy="3">2</tspan>', 15, K)]
s = svg(320, 178, *g, gen=300)
kucuk = 180 // (kat + 1)
ekle(f'd<sub>1</sub> // d<sub>2</sub>’dir. Kesenin aynı yanında, paralellerin arasında iki açı oluşuyor. Biri, “?” açısının {kat} katıdır.', s,
     '“?” açısı kaç derecedir?', der(36, 45, 60, 135), kucuk,
     f'İki açının toplamı 180°’dir: 180 ÷ {kat + 1} = {kucuk}°')

# ===== 18 paralelkenar ve köşegen =====
dac, cab = 35, 28
ps = [(34, 146), (224, 146), (286, 30), (96, 30)]
a_, b_, c_, d_ = ps
g = [cok(ps, ACIK), ic(b_, a_, c_, f'{cab}°', r=52, mr=71), ic(c_, a_, d_, f'{dac}°', r=30, mr=47, sari=False),
     ic(a_, b_, c_, '?', r=22, mr=38, sari=False), cz(*a_, *c_, KK, 2.4)]
for p, h, dx, dy in zip(ps, 'ABCD', (-12, 12, 12, -12), (12, 12, -2, -2)):
    g.append(ad(p, h, dx, dy))
s = svg(320, 164, *g, gen=300)
ekle(f'ABCD paralelkenarında [AC] köşegeni çizilmiştir. DAC açısı {dac}°, CAB açısı {cab}°’dir.', s, 'B açısı kaç derecedir?',
     der(28, 35, 63, 117), 180 - (dac + cab),
     f'A = {dac} + {cab} = {dac + cab}°; B = 180 − {dac + cab} = {180 - dac - cab}°')

# ===== 19 yamuk ve köşegen =====
vd, cab = 106, 31
ps = [(24, 140), (296, 140), (222, 32), (84, 32)]
a_, b_, c_, d_ = ps
g = [cok(ps, ACIK), ic(b_, a_, c_, f'{cab}°', r=48, mr=68), ic(a_, d_, c_, f'{vd}°', r=18, mr=35),
     ic(d_, a_, c_, '?', r=28, mr=44, sari=False), cz(*a_, *c_, KK, 2.4)]
for p, h, dx, dy in zip(ps, 'ABCD', (-11, 11, 11, -11), (12, 12, -2, -2)):
    g.append(ad(p, h, dx, dy))
s = svg(320, 158, *g, gen=304)
ekle(f'[AB] // [DC] olan ABCD yamuğunda D açısı {vd}°, CAB açısı {cab}°’dir.', s, 'DAC açısı kaç derecedir?',
     der(43, 74, 106, 137), 180 - vd - cab,
     f'A = 180 − {vd} = {180 - vd}°; DAC = {180 - vd} − {cab} = {180 - vd - cab}°')

# ===== 20 yamuğun yan kenarları uzatılıyor =====
vd, vc = 112, 128
a_, b_, e_ = (40, 170), (285, 170), (150, 14)
d_ = (a_[0] + (e_[0] - a_[0]) * .52, a_[1] + (e_[1] - a_[1]) * .52)
c_ = (b_[0] + (e_[0] - b_[0]) * .52, b_[1] + (e_[1] - b_[1]) * .52)
g = [cok([a_, b_, c_, d_], ACIK), cz(*d_, *e_, KOYU, 2, True), cz(*c_, *e_, KOYU, 2, True),
     ic(a_, d_, c_, f'{vd}°', r=18, mr=36), ic(d_, c_, b_, f'{vc}°', r=18, mr=36),
     ic(d_, e_, c_, '?', r=18, mr=33, sari=False), daire(*e_, 4),
     ad(a_, 'A', -12, 9), ad(b_, 'B', 12, 9), ad(c_, 'C', 14, 0), ad(d_, 'D', -14, 0), ad(e_, 'E', 0, -10)]
s = f'<svg viewBox="0 -14 320 202" width="300" height="{202 * 300 / 320:.0f}">{"".join(g)}</svg>'
aa, ab = 180 - vd, 180 - vc
ekle(f'[AB] // [DC] olan ABCD yamuğunun [AD] ve [BC] kenarları uzatılınca E noktasında kesişiyor. D açısı {vd}°, C açısı {vc}°’dir.', s,
     'AEB açısı kaç derecedir?', der(60, 68, 112, 120), 180 - aa - ab,
     f'A = 180 − {vd} = {aa}°, B = 180 − {vc} = {ab}°; E = 180 − {aa} − {ab} = {180 - aa - ab}°')

# ---------- sıra (kolaydan zora, sütunlar dengeli) ----------
SIRA = tuple(range(1, 21))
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


# sayfa sayfa iki sütun; sütundaki sorular boyu paylaşır. "is" sütunlarında boş kalan yer işlem alanı olur.
SUTUN = [[(1, 2), (3, 4)], [(5, 6, 7), (8, 9, 10)], [(11, 12, 13), (14, 15, 16)], [(17, 18), (19, 20)]]
ISLEM = {(3, 0), (3, 1)}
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
.anahtar{width:calc(100% - 2px)!important}.anahtar th,.anahtar td{border-color:#8fc6cf}
.cozumler{font-size:12.8px;line-height:19px}.cozum{margin-bottom:9px}
body>.serit,body>.bolum,.baslik-kutusu{margin-right:2px}
'''
H = ('<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8">'
     '<meta name="ust-yazi" content="6. Sınıf Matematik • Geometrik Şekiller"><meta name="tema" content="lgs">'
     f'<meta name="qr" content="https://pdf.mustafaktoriyel.com/k/{PID}/">'
     f'<link rel="stylesheet" href="../sablon.css"><title>Geometrik Şekiller – Yeni Nesil Test</title><style>{CSS}</style></head><body>'
     '<div class="baslik-kutusu"><img class="logo-tam" src="../logo-tam.png" alt="mustafaktoriyel"><div><h1>6. Sınıf Matematik<br>'
     'Geometrik Şekiller – Yeni Nesil Test</h1><div class="alt">Paralel doğrular ve kesen&nbsp;• Yöndeş ve ters açılar&nbsp;• Üçgende açılar&nbsp;• '
     'Dörtgenler&nbsp;• Köşegenler</div></div></div>'
     '<div class="bilgi"><span class="a">Adı Soyadı:</span><span class="b">Sınıf:</span><span class="c">No:</span><span class="d">Süre: 40 dk</span></div>'
     '<div class="serit">Bu test <b>20 sorudan</b> oluşmaktadır. Her sorunun yalnızca bir doğru cevabı vardır. '
     'Önce <b>Geometrik Şekiller Konu Özetini</b> gözden geçirmen önerilir. <b>Şekiller ölçekli değildir;</b> ölçerek değil, kuralla bul.</div>'
     f'<div class="bolum">GEOMETRİK ŞEKİLLER <span class="t">(Sorular 1–20)</span></div>{sorular}'
     f'<div style="break-before:page"></div><div class="bolum">CEVAP ANAHTARI</div>{tablo}'
     f'<div class="bolum">KISA ÇÖZÜMLER</div><div class="cozumler">{cozumler}</div></body></html>')
with open(os.path.join(D, 'test.html'), 'w', encoding='utf-8') as f:
    f.write(H)
print(anahtar, 'senaryolu:', senaryolu)
