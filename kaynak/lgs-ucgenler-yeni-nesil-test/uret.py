"""8. Sınıf (LGS) Üçgenler yeni nesil test (20 soru, 4 şık). Kullanım: python3 uret.py  ->  test.html
Her cevap sorunun verilerinden kodla yeniden hesaplanır; dört şıktan yalnız birinin doğru olduğu assert ile denetlenir."""
import os, sys
from collections import Counter
from math import sqrt, isqrt, dist, sin, cos, radians
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.path.insert(0, os.path.join(D, '..', 'lgs-ucgenler-konu-ozeti'))
sys.dont_write_bytecode = True
from ayt_ozet import TEMALAR
from cizim import *

PID = 'lgs-ucgenler-yeni-nesil-test'

# ---------- soru kaydı ----------
SORU = []


def ekle(metin, sekil, sor, siklar, dogru, cozum, senaryo=False, sirali=True, kos=None, sutun=None):
    """siklar: [(yazı, değer)]; dogru: soru verilerinden hesaplanan değer; yalnız bir şık ona eşit olmalı."""
    n = len(SORU) + 1
    assert len(siklar) == 4 and len({s for s, _ in siklar}) == 4, n
    degerler = [d for _, d in siklar]
    uyan = [i for i, d in enumerate(degerler) if d == dogru and (kos is None or kos(siklar[i][0]))]
    assert len(uyan) == 1, (n, uyan)
    if sirali:
        assert all(a <= b for a, b in zip(degerler, degerler[1:])), (n, 'şıklar sıralı değil')
    SORU.append(dict(metin=metin, sekil=sekil, sor=sor, sik=[s for s, _ in siklar], harf='ABCD'[uyan[0]],
                     cozum=cozum, senaryo=senaryo, sutun=sutun or (4 if max(len(s) for s, _ in siklar) < 9 else 1)))


def sayi(*x, birimi=''):
    return [(f'{v}{birimi}', v) for v in x]


def tam_kok(x):
    r = isqrt(x)
    assert r * r == x
    return r


def olur(a, b, c):
    return a + b > c and a + c > b and b + c > a


def dikmi(a, b, c):
    a, b, c = sorted((a, b, c))
    return a * a + b * b == c * c


# ===== 1 üç doğru parçası: hangisi ne =====
gA, gB, gC = (3.4, 4), (0, 0), (10, 0)
gK, gL, gM = izdusum(gA, gB, gC), aciortay_ayagi(gA, gB, gC), orta(gB, gC)
a, b, c, k, l, m = sigdir([gA, gB, gC, gK, gL, gM], 20, 24, 290, 122)
o = agirlik([a, b, c])
s1 = svg(330, 172, cok([a, b, c]), cz(a, k, KK, 1.8), cz(a, l, KK, 1.8), cz(a, m, KK, 1.8), dik_isaret(k, a, b, 9),
         yay(a, b, l, 30), yay(a, l, c, 36), cizgicik(b, m, 2), cizgicik(m, c, 2),
         kose(a, o, 'A'), kose(b, o, 'B', 12), kose(c, o, 'C', 12),
         *[yazi(p[0], p[1] + 19, ad, 15, KOYU) for p, ad in ((k, 'K'), (l, 'L'), (m, 'M'))])
assert abs(aci(gA, gB, gL) - aci(gA, gL, gC)) < 1e-9 and abs(uzak(gB, gM) - uzak(gM, gC)) < 1e-9 and abs(aci(gK, gA, gC) - 90) < 1e-9
tur = {('K'): 'yükseklik' if abs(aci(gK, gA, gC) - 90) < 1e-9 else '', 'L': 'açıortay', 'M': 'kenarortay'}


def uclu(x, y, z):
    return (f'[AK] {x}, [AL] {y}, [AM] {z}', (x, y, z))


ekle('Şekildeki işaretler, ABC üçgeninde A köşesinden çizilen üç doğru parçasıyla ilgili bilgi vermektedir.', s1,
     'Aşağıdaki eşleştirmelerden hangisi doğrudur?',
     [uclu('açıortay', 'yükseklik', 'kenarortay'), uclu('yükseklik', 'kenarortay', 'açıortay'),
      uclu('kenarortay', 'açıortay', 'yükseklik'), uclu('yükseklik', 'açıortay', 'kenarortay')],
     (tur['K'], tur['L'], tur['M']), 'Dik açı: [AK] yükseklik; eş açılar: [AL] açıortay; eş parçalar: [AM] kenarortay.', sirali=False)

# ===== 2 kenarortay ve çevre =====
AB, AC, BD = 9, 7, 4
gB, gC, gA = kenarlardan(2 * BD, AC, AB)
gD = orta(gB, gC)
b, c, a, d = sigdir([gB, gC, gA, gD], 40, 24, 250, 118)
o = agirlik([a, b, c])
s2 = svg(330, 170, cok([a, b, c]), cz(a, d, A, 2.6), cizgicik(b, d), cizgicik(d, c),
         kose(a, o, 'A'), kose(b, o, 'B'), kose(c, o, 'C'), yazi(d[0], d[1] + 19, 'D', 15, KOYU),
         kenar(a, b, c, f'{AB} cm'), kenar(a, c, b, f'{AC} cm'), kenar(b, d, a, f'{BD} cm', 15))
assert olur(AB, AC, 2 * BD)
ekle('ABC üçgeninde [AD], [BC] kenarına ait kenarortaydır.', s2, 'ABC üçgeninin çevresi kaç santimetredir?',
     sayi(20, 22, 24, 28), AB + AC + 2 * BD, f'|BC| = 2 · 4 = 8; çevre 9 + 7 + 8 = 24 cm')

# ===== 3 açıortay ve açı =====
B_, yarim = 48, 36
gA, gB, gC = acilardan(10, 80, 60)  # şematik: ölçmek cevabı vermez
gN = aciortay_ayagi(gA, gB, gC)
a, b, c, n = sigdir([gA, gB, gC, gN], 40, 24, 250, 212)
o = agirlik([a, b, c])
s3 = svg(330, 264, cok([a, b, c]), cz(a, n, A, 2.6), yay(a, b, n, 34, f'{yarim}°', KK, 13, 16), yay(a, n, c, 27),
         yay(b, a, c, 26, f'{B_}°', KK, 13, 17), yay(n, a, c, 18, '?', A, 17, 13),
         kose(a, o, 'A'), kose(b, o, 'B'), kose(c, o, 'C'), yazi(n[0] + 14, n[1] + 6, 'N', 15, KOYU))
anc = B_ + yarim  # ABN üçgeninin dış açısı
ekle('ABC üçgeninde [AN] açıortaydır.', s3, 'ANC açısının ölçüsü kaç derecedir?',
     sayi(84, 90, 96, 108, birimi='°'), anc,
     'ABN üçgeninde m(ANB) = 180° − 48° − 36° = 96°; m(ANC) = 180° − 96° = 84°')


# ===== 4 çubuklar (senaryo) =====
def cubuk(y, boy, ad, renk):
    return (f'<rect x="14" y="{y}" width="{boy * 13}" height="13" rx="6.5" fill="{renk}"/>'
            + yazi(14 + boy * 13 + 9, y + 12, ad, 14, KK, 'start'))


s4 = svg(330, 100, cubuk(12, 7, '7 cm', K), cubuk(68, 12, '12 cm', A))
boylar = (6, 10, 17, 19)
kurulmaz = [x for x in boylar if not olur(7, 12, x)]
assert kurulmaz == [19]
ekle('Deniz, maket çatısı için elindeki iki çubuğa üçüncü bir çubuk ekleyip uçlarından birleştirerek üçgen yapacaktır.', s4,
     'Üçüncü çubuğun boyu aşağıdakilerden hangisi <u>olamaz</u>?', sayi(*boylar, birimi=' cm'), kurulmaz[0],
     '12 − 7 &lt; x &lt; 12 + 7, yani 5 &lt; x &lt; 19. 19 cm olamaz.', senaryo=True)

# ===== 5 iki çevreden açıortay boyu =====
CEV_ABC, CEV_ABD = 36, 30
# şematik çizim (ölçekli değil)
b, c, a = sigdir([(-8, 0), (8, 0), (0, 9)], 75, 24, 180, 130)
d = orta(b, c)
o = agirlik([a, b, c])
s5 = svg(330, 182, cok([a, b, c]), cz(a, d, A, 2.6), yay(a, b, d, 24), yay(a, d, c, 30), cizgicik(a, b), cizgicik(a, c),
         kose(a, o, 'A'), kose(b, o, 'B'), kose(c, o, 'C'), yazi(d[0], d[1] + 19, 'D', 15, KOYU))
ad_ = CEV_ABD - CEV_ABC // 2
assert any(2 * (kn + yarim_) == CEV_ABC and kn + yarim_ + ad_ == CEV_ABD and kn * kn == yarim_ * yarim_ + ad_ * ad_
           for kn in range(1, 30) for yarim_ in range(1, 30))
ekle(f'ABC üçgeninde |AB| = |AC| ve [AD] açıortaydır. ABC üçgeninin çevresi {CEV_ABC} cm, ABD üçgeninin çevresi {CEV_ABD} cm’dir.', s5,
     '|AD| kaç santimetredir?', sayi(9, 12, 15, 18), ad_,
     '[AD] kenarortaydır da: |AB| + |BD| = 36 : 2 = 18; |AD| = 30 − 18 = 12 cm')

# ===== 6 kartlar: kaçı üçgen =====
UCLU = [(4, 5, 9), (6, 6, 11), (3, 7, 9), (5, 8, 14), (10, 10, 10)]
g = []
for i, t in enumerate(UCLU):
    x, y = (8 + i * 108, 8) if i < 3 else (62 + (i - 3) * 108, 62)
    g.append(f'<rect x="{x}" y="{y}" width="98" height="44" rx="9" fill="#fff" stroke="{KK}" stroke-width="1.8"/>'
             + yazi(x + 49, y + 28, f'{t[0]}, {t[1]}, {t[2]}', 16))
ekle('Her kartta üç doğru parçasının santimetre cinsinden uzunlukları yazılıdır.', svg(330, 114, *g),
     'Kaç karttaki doğru parçalarıyla üçgen çizilebilir?', sayi(2, 3, 4, 5), sum(olur(*t) for t in UCLU),
     '(6, 6, 11), (3, 7, 9), (10, 10, 10) olur; 4 + 5 = 9 ve 5 + 8 &lt; 14 olmaz.')

# ===== 7 kenar sırasından açı =====
mA = 70
a, b, c = sigdir([(0, 0), (10, 0), (5, 8.66)], 45, 28, 240, 120)  # şematik
o = agirlik([a, b, c])
s7 = svg(330, 172, cok([a, b, c]), yay(a, b, c, 26, f'{mA}°', KK, 14, 17), yay(b, a, c, 26, '?', A, 16, 17),
         kose(a, o, 'A'), kose(b, o, 'B'), kose(c, o, 'C'))
SEC = (45, 50, 65, 75)
uygun = [x for x in SEC if mA > x > 180 - mA - x]  # |BC| > |AC| > |AB|  <=>  A > B > C
assert len(uygun) == 1
ekle(f'ABC üçgeninde |BC| &gt; |AC| &gt; |AB| ve m(A) = {mA}°’dir.', s7, 'm(B) aşağıdakilerden hangisi olabilir?',
     sayi(*SEC, birimi='°'), uygun[0], 'm(A) &gt; m(B) &gt; m(C) ve m(B) + m(C) = 110° olduğundan 55° &lt; m(B) &lt; 70°: 65°')

# ===== 8 hangi bilgi yetmez =====
ekle('Ece, defterine çizdiği bir ABC üçgeninin bazı ölçülerini telefonda arkadaşına söyleyecektir. Arkadaşının aynı büyüklükte bir üçgen çizmesini istemektedir.', '',
     'Aşağıdaki bilgilerden hangisi bunun için <u>yeterli değildir</u>?',
     [('Üç kenarın uzunluğu', 3), ('İki kenar ve aralarındaki açı', 2), ('Üç açının ölçüsü', 0), ('Bir kenar ve iki ucundaki açılar', 1)],
     0, 'Yalnız açılar verilirse büyüklük belli olmaz; en az bir kenar gerekir.', sirali=False, sutun=1)

# ===== 9 iki açıyla çizilemeyen =====
a_, b_ = (40, 290), None
g = [cz((45, 62), (285, 62), KK, 3), nokta((45, 62)), nokta((285, 62)), yazi(45, 84, 'A', 15, KOYU), yazi(285, 84, 'B', 15, KOYU),
     yazi(165, 84, '6 cm', 15), cz((45, 62), (95, 18), A, 2, True), cz((285, 62), (235, 18), A, 2, True),
     yay((45, 62), (285, 62), (95, 18), 22, '?', A, 16), yay((285, 62), (45, 62), (235, 18), 22, '?', A, 16)]
CIFT = [(40, 60), (90, 45), (110, 50), (95, 85)]
kotu = [t for t in CIFT if sum(t) >= 180]
assert len(kotu) == 1
ekle('|AB| = 6 cm çizilmiş, sonra A ve B köşelerinden birer ışın çizilerek ABC üçgeni oluşturulmak istenmiştir.', svg(330, 90, *g),
     'm(A) ve m(B) aşağıdakilerden hangisi gibi seçilirse üçgen <u>oluşmaz</u>?',
     [(f'{x}° ve {y}°', (x, y)) for x, y in CIFT], kotu[0], '95° + 85° = 180°; ışınlar paralel olur, kesişmez.', sirali=False, sutun=2)


# ===== 10 hangi köşe dik (senaryo) =====
def dondur(p, t):
    t = radians(t)
    return (p[0] * cos(t) - p[1] * sin(t), p[0] * sin(t) + p[1] * cos(t))


def cerceve(x, y, ad, p, q, r, t):
    """p, q: köşeden çıkan kenarlar; r: uçların arası. Çizim ölçekli değildir."""
    gV, gP, gX = kenarlardan(q, sqrt(p * p + q * q), p)  # şematik: dört köşe de aynı görünür, açı ölçülemez
    gV, gP, gX = (dondur(n, t) for n in (gV, gP, gX))
    v, pq, px = sigdir([gV, gP, gX], x + 30, y + 24, 105, 80)
    o = agirlik([v, pq, px])
    return (cok([v, pq, px], ACIK) + kenar(v, px, pq, str(p)) + kenar(v, pq, px, str(q)) + kenar(px, pq, v, str(r), renk=A)
            + yazi(x + 14, y + 17, ad, 17, K))


CER = {'K': (30, 40, 49), 'L': (24, 32, 41), 'M': (16, 30, 35), 'N': (20, 48, 52)}
g = [cerceve((i % 2) * 165, (i // 2) * 124, ad, *v, (25, -35, 40, -20)[i]) for i, (ad, v) in enumerate(CER.items())]
dikler = [ad for ad, v in CER.items() if dikmi(*v)]
assert dikler == ['N'] and all(olur(*v) for v in CER.values())
ekle('Bir marangoz dört çerçevenin birer köşesinde, köşeden çıkan iki kenarı ve bu kenarların uçları arasını cm olarak ölçmüştür.',
     svg(330, 248, *g), 'Hangi çerçevede ölçülen köşe <u>dik açıdır</u>?', [(x, x) for x in CER], dikler[0],
     'Yalnız N’de 20² + 48² = 2704 = 52²', senaryo=True, sirali=False)

# ===== 11 parkta kestirme (senaryo) =====
e, f = 80, 150
gP = [(0, f), (0, 0), (e, 0)]
gP = [(0, 0), (f, 0), (f, 105)]  # şematik
p, q, r = sigdir(gP, 40, 16, 220, 94)
s11 = svg(330, 144, f'<rect x="{p[0]}" y="{r[1]}" width="{q[0] - p[0]}" height="{p[1] - r[1]}" fill="#e3f3e3" stroke="#7fa98a" stroke-width="1.5"/>',
          cz(p, q, KK, 4), cz(q, r, KK, 4), cz(p, r, A, 3, True), dik_isaret(q, p, r),
          nokta(p, KOYU, 5), nokta(r, KOYU, 5), yazi(p[0] - 12, p[1] + 5, 'A', 16, KOYU), yazi(r[0] + 13, r[1] + 5, 'C', 16, KOYU),
          yazi(q[0] + 13, q[1] + 6, 'B', 16, KOYU), yazi((p[0] + q[0]) / 2, p[1] + 22, f'{f} m', 15),
          yazi(q[0] + 8, (q[1] + r[1]) / 2 + 5, f'{e} m', 15, KK, 'start'))
ekle('Umut, A kapısından C kapısına parkın kenarındaki A–B–C yolundan gitmek yerine kesikli çizgiyle gösterilen düz patikayı kullanmıştır.', s11,
     'Umut’un yolu kaç metre kısalmıştır?', sayi(40, 60, 80, 170), e + f - tam_kok(e * e + f * f),
     '|AC|² = 150² + 80² = 170². Kısalma: 230 − 170 = 60 m', senaryo=True)


# ===== 12-13 koordinat =====
def duzlem(W, H, O, noktalar):
    """Şematik eksenler (kareli değil). noktalar: (piksel x, piksel y, ad, dx, dy)."""
    g = [cz((20, O[1]), (W - 22, O[1]), KOYU, 1.4), cz((O[0], 18), (O[0], H - 8), KOYU, 1.4),
         yazi(W - 13, O[1] + 4, 'x', 13, KOYU), yazi(O[0], 12, 'y', 13, KOYU), yazi(O[0] - 9, O[1] + 15, 'O', 13, KOYU)]
    for px, py, ad, dx, dy in noktalar:
        g += [nokta((px, py), A, 5), yazi(px + dx, py + dy, ad, 13.5, KK)]
    return svg(W, H, *g)


ev, okul = (-3, -2), (9, 3)
s12 = duzlem(300, 140, (120, 78), [(65, 111, 'Ev(−3, −2)', 0, 21), (235, 30, 'Okul(9, 3)', 0, -10)])
yol = abs(okul[0] - ev[0]) + abs(okul[1] - ev[1])
duz = tam_kok((okul[0] - ev[0]) ** 2 + (okul[1] - ev[1]) ** 2)
ekle('Koordinat düzleminde 1 birim 100 metredir. Ela evden okula eksenlere paralel sokaklardan en kısa yolla yürüyor; bir dron ise düz uçuyor.', s12,
     'Dronun yolu, Ela’nın yolundan kaç metre kısadır?', sayi(200, 400, 1300, 1700), (yol - duz) * 100,
     'Yatay 12, dikey 5: Ela 17 birim; dron 13 birim. Fark 4 birim = 400 m', senaryo=True)

NOK = {'K': (-7, 2), 'L': (6, 4), 'M': (1, -7), 'N': (-5, -5)}
# dört nokta O’ya eşit uzaklıkta, gerçek doğrultusunda çizilir (ölçmek cevabı vermez)
yer = {ad: (150 + 76 * x / sqrt(x * x + y * y), 100 - 76 * y / sqrt(x * x + y * y)) for ad, (x, y) in NOK.items()}
s13 = duzlem(300, 202, (150, 100), [(*yer['K'], 'K(−7, 2)', -8, -11), (*yer['L'], 'L(6, 4)', 14, -10),
                                     (*yer['M'], 'M(1, −7)', 40, 5), (*yer['N'], 'N(−5, −5)', -24, 21)])
kare = {ad: x * x + y * y for ad, (x, y) in NOK.items()}
uzakta = max(kare, key=kare.get)
assert list(kare.values()).count(kare[uzakta]) == 1
ekle('Koordinat düzleminde dört nokta işaretlenmiştir.', s13, 'O noktasına (orijine) en uzak nokta hangisidir?',
     [(x, x) for x in NOK], uzakta, 'Uzaklıkların kareleri: K 53, L 52, M 50, N 50. En uzak K.', sirali=False)

# ===== 14 ikizkenar ve eşitsizlik =====
x1, x2 = 5, 11
cev = [2 * e_ + d_ for e_, d_ in ((x1, x2), (x2, x1)) if olur(e_, e_, d_)]
assert len(cev) == 1
g = [cz((20, 30), (20 + x1 * 14, 30), K, 8), yazi(30 + x1 * 14, 35, f'{x1} cm', 15, KK, 'start'),
     cz((20, 62), (20 + x2 * 14, 62), A, 8), yazi(30 + x2 * 14, 67, f'{x2} cm', 15, KK, 'start')]
ekle('Bir ikizkenar üçgenin farklı iki kenarının uzunlukları aşağıda verilmiştir.', svg(330, 80, *g),
     'Bu üçgenin çevresi kaç santimetredir?', sayi(16, 21, 27, 33), cev[0],
     'Üçüncü kenar 5 olursa 5 + 5 &lt; 11: olmaz. Kenarlar 11, 11, 5: çevre 27 cm')

# ===== 15 ortak köşegen =====
AB, AD, CB, CD, BDc = 5, 8, 4, 6, 7
gB, gD, gA = kenarlardan(BDc, AD, AB)
_, _, gC = kenarlardan(BDc, CD, CB)
gC = (gC[0], -gC[1])
b, d, a, c = sigdir([gB, gD, gA, gC], 40, 24, 250, 142)
s15 = svg(330, 191, cok([a, b, c, d]), cz(b, d, A, 2.4, True),
          yazi(a[0], a[1] - 8, 'A', 15, KOYU), yazi(b[0] - 14, b[1] + 5, 'B', 15, KOYU), yazi(c[0], c[1] + 19, 'C', 15, KOYU),
          yazi(d[0] + 14, d[1] + 5, 'D', 15, KOYU),
          kenar(a, b, d, f'{AB} cm'), kenar(a, d, b, f'{AD} cm'), kenar(b, c, d, f'{CB} cm'), kenar(c, d, b, f'{CD} cm'),
          yazi((b[0] + d[0]) / 2, (b[1] + d[1]) / 2 - 8, 'x', 17, A))
adet = sum(olur(AB, AD, x) and olur(CB, CD, x) for x in range(1, 30))
ekle('Şekildeki ABCD dörtgeninde [BD] köşegeninin uzunluğu x cm’dir ve x bir tam sayıdır.', s15,
     'x kaç farklı değer alabilir?', sayi(6, 7, 9, 11), adet,
     '3 &lt; x &lt; 13 ve 2 &lt; x &lt; 10 birlikte: 3 &lt; x &lt; 10 → 6 değer')

# ===== 16 iki üçgende en uzun kenar =====
A1 = dict(A=61, B=59, D=60)   # ABD
A2 = dict(B=63, C=58, D=59)   # BCD
assert sum(A1.values()) == 180 == sum(A2.values())
gB, gD, gA = acilardan(10, A1['B'], A1['D'])
_, _, gC = acilardan(10, A2['B'], A2['D'])
gC = (gC[0], -gC[1])
# çizim şematik: beş doğru parçası da eşit görünür; uzunluk karşılaştırması gerçek açılardan (gA..gD)
b, d, a, c = sigdir([(0, 0), (0, 10), (-8.66, 5), (8.66, 5)], 24, 24, 282, 205)
s16 = svg(330, 236, cok([a, b, c, d]), cz(b, d, KK, 2),
          yay(a, b, d, 22, f"{A1['A']}°", KK, 13, 15), yay(b, a, d, 30, f"{A1['B']}°", KK, 13, 16),
          yay(d, a, b, 30, f"{A1['D']}°", KK, 13, 16), yay(c, b, d, 22, f"{A2['C']}°", A, 13, 15),
          yay(b, d, c, 36, f"{A2['B']}°", A, 13, 16), yay(d, b, c, 36, f"{A2['D']}°", A, 13, 16),
          yazi(a[0] - 12, a[1] + 5, 'A', 15, KOYU), yazi(b[0], b[1] + 19, 'B', 15, KOYU), yazi(c[0] + 12, c[1] + 5, 'C', 15, KOYU),
          yazi(d[0], d[1] - 8, 'D', 15, KOYU))
kb = {'[AB]': uzak(gA, gB), '[BC]': uzak(gB, gC), '[BD]': uzak(gB, gD), '[CD]': uzak(gC, gD)}
ekle('Şekildeki ABD ve BCD üçgenlerinin açı ölçüleri verilmiştir.', s16,
     'Aşağıdaki doğru parçalarından hangisi en uzundur?', [(x, x) for x in kb], max(kb, key=kb.get),
     'BCD’de |CD| &gt; |BC| &gt; |BD| (63° &gt; 59° &gt; 58°). ABD’de en uzun [BD]. En uzun [CD].', sirali=False)

# ===== 17 direk ve iki halat (senaryo) =====
h_, u1, u2 = 12, 5, 9
top, ay, l1, r1 = (150, 70), (150, 250), (40, 250), (290, 250)  # şematik
s17 = svg(330, 312, cz((10, ay[1]), (320, ay[1]), '#8aa3a9', 3), cz(ay, top, KOYU, 5), cz(top, l1, A, 2.4), cz(top, r1, A, 2.4),
          dik_isaret(ay, top, r1), yazi(ay[0] + 7, (ay[1] + top[1]) / 2 + 30, f'{h_} m', 15, KK, 'start'),
          yazi((l1[0] + ay[0]) / 2, ay[1] + 22, f'{u1} m', 15), yazi((r1[0] + ay[0]) / 2, ay[1] + 22, f'{u2} m', 15))
ekle(f'{h_} m yüksekliğindeki dik bir direğin tepesinden, direğin iki yanında yerdeki noktalara birer gergin halat bağlanmıştır.', s17,
     'İki halatın toplam uzunluğu kaç metredir?', sayi(26, 28, 30, 34),
     tam_kok(h_ ** 2 + u1 ** 2) + tam_kok(h_ ** 2 + u2 ** 2), 'Halatlar: √(144 + 25) = 13 ve √(144 + 81) = 15; toplam 28 m', senaryo=True)

# ===== 18 flama (senaryo) =====
yan, ust = 17, 16
p, q, r = sigdir([(0, 8), (0, -8), (18, 0)], 68, 28, 220, 210)  # şematik
s18 = svg(330, 266, cz((p[0] - 8, 8), (p[0] - 8, 262), KOYU, 6), cok([p, q, r], '#ffe6a8', A),
          kenar(p, q, r, f'{ust} cm', 20), kenar(p, r, q, f'{yan} cm', 16), kenar(q, r, p, f'{yan} cm', 16))
yuk = tam_kok(yan ** 2 - (ust // 2) ** 2)
ekle('Okul şenliği için kenar uzunlukları şekildeki gibi olan ikizkenar üçgen biçiminde flama kesilecektir.', s18,
     'Bir flama için kaç santimetrekare kumaş kullanılır?', sayi(120, 136, 170, 240), ust * yuk // 2,
     'Tabana inen yükseklik kenarortaydır: √(17² − 8²) = 15. Alan 16 · 15 : 2 = 120', senaryo=True)

# ===== 19 art arda iki dik üçgen =====
AB, BC, CD = 9, 12, 20
gB, gA, gC = (0, 0), (0, 9), (10, 0)  # şematik
u = birim(gA, gC)
gD = (gC[0] - u[1] * 13, gC[1] + u[0] * 13)
b, a, c, d = sigdir([(-n[1], n[0]) for n in (gB, gA, gC, gD)], 55, 24, 220, 256)
s19 = svg(330, 314, cok([a, b, c, d]), cz(a, c, KK, 1.8, True), dik_isaret(b, a, c), dik_isaret(c, a, d),
          yazi(a[0] - 10, a[1] + 18, 'A', 15, KOYU), yazi(b[0] + 11, b[1] + 17, 'B', 15, KOYU), yazi(c[0] + 14, c[1] + 2, 'C', 15, KOYU),
          yazi(d[0] - 2, d[1] - 8, 'D', 15, KOYU),
          kenar(a, b, c, f'{AB} cm'), kenar(b, c, a, f'{BC} cm'), kenar(c, d, a, f'{CD} cm'))
AC_ = tam_kok(AB ** 2 + BC ** 2)
AD_ = tam_kok(AC_ ** 2 + CD ** 2)
assert abs(aci(gC, gA, gD) - 90) < 1e-9
ekle('Şekilde ABC ve ACD dik üçgenleri birleştirilerek ABCD dörtgeni oluşturulmuştur.', s19,
     'ABCD dörtgeninin çevresi kaç santimetredir?', sayi(56, 60, 66, 81), AB + BC + CD + AD_,
     '|AC| = 15, |AD| = 25; çevre 9 + 12 + 20 + 25 = 66 cm')

# ===== 20 iki direk arası kablo (senaryo) =====
h1, h2, ara, fiyat = 5, 14, 12, 40
a0, a1, b0, b1 = sigdir([(0, 0), (0, h1), (17, 0), (17, h2)], 40, 16, 230, 250)  # şematik
s20 = svg(330, 302, cz((10, a0[1]), (320, a0[1]), '#8aa3a9', 3), cz(a0, a1, KOYU, 5), cz(b0, b1, KOYU, 5), cz(a1, b1, A, 2.6),
          yazi(a0[0] - 9, (a0[1] + a1[1]) / 2 + 5, f'{h1} m', 15, KK, 'end'), yazi(b0[0] + 9, (b0[1] + b1[1]) / 2 + 5, f'{h2} m', 15, KK, 'start'),
          yazi((a0[0] + b0[0]) / 2, a0[1] + 22, f'{ara} m', 15))
kablo = tam_kok(ara ** 2 + (h2 - h1) ** 2)
ekle(f'Boyları {h1} m ve {h2} m olan dik iki direk arasındaki uzaklık {ara} m’dir. Direklerin tepeleri arasına gergin bir kablo çekilecektir. Kablonun 1 metresi {fiyat} TL’dir.', s20,
     'Bu iş için kaç TL’lik kablo gerekir?', sayi(600, 760, 840, 1040), kablo * fiyat,
     'Yatay 12 m, dikey 14 − 5 = 9 m; kablo 15 m: 15 · 40 = 600 TL', senaryo=True)

# ---------- denetim ----------
assert len(SORU) == 20
senaryolu = [i for i, z in enumerate(SORU, 1) if z['senaryo']]
assert 6 <= len(senaryolu) <= 7, senaryolu
anahtar = ''.join(z['harf'] for z in SORU)
assert Counter(anahtar) == Counter(A=5, B=5, C=5, D=5), (anahtar, Counter(anahtar))
assert not any(anahtar[i] == anahtar[i + 1] == anahtar[i + 2] for i in range(18)), anahtar


# ---------- sayfa ----------
def soru(n):
    z = SORU[n - 1]
    return (f'<div class="soru"><span class="no">{n}</span><p>{z["metin"]}</p>{z["sekil"]}<p>{z["sor"]}</p>'
            f'<div class="siklar" style="grid-template-columns:repeat({z["sutun"]},1fr)">'
            + ''.join(f'<div class="sik"><b>{h})</b> {o}</div>' for h, o in zip('ABCD', z['sik'])) + '</div></div>')


# her sayfa: (sol sütun, sağ sütun)
SAYFALAR = [((1, 2), (3, 4)), ((5, 6, 7), (8, 9, 10)), ((11, 12, 13), (14, 15, 16)), ((17, 18), (19, 20))]
assert [n for s in SAYFALAR for k in s for n in k] == list(range(1, 21))

bas = ('<div class="baslik-kutusu"><img class="logo-tam" src="../logo-tam.png" alt="mustafaktoriyel"><div><h1>8. Sınıf Matematik<br>'
       'Üçgenler – Yeni Nesil Test</h1><div class="alt">Yardımcı elemanlar&nbsp;• Üçgen eşitsizliği&nbsp;• Kenar–açı&nbsp;• '
       'Üçgen çizimi&nbsp;• Pisagor&nbsp;• Koordinatta uzaklık</div></div></div>'
       '<div class="bilgi"><span class="a">Adı Soyadı:</span><span class="b">Sınıf:</span><span class="c">No:</span><span class="d">Süre: 30 dk</span></div>'
       '<div class="serit">Bu test <b>20 sorudan</b> oluşmaktadır. Her sorunun yalnızca bir doğru cevabı vardır. Şekiller ölçekli değildir. '
       'Önce <b>Üçgenler Konu Özetini</b> gözden geçirmen önerilir.</div>'
       '<div class="bolum">ÜÇGENLER <span class="t">(Sorular 1–20)</span></div>')
govde = ''.join(f'<div class="syf">{bas if i == 0 else ""}<div class="iki">'
                + ''.join('<div class="kol">' + ''.join(soru(n) for n in kol) + '</div>' for kol in s)
                + '</div></div>' for i, s in enumerate(SAYFALAR))
tablo = ('<table class="anahtar">' + ''.join(
    '<tr>' + ''.join(f'<th>{i + j + 1}</th>' for j in range(10)) + '</tr><tr>'
    + ''.join(f'<td>{SORU[i + j]["harf"]}</td>' for j in range(10)) + '</tr>' for i in (0, 10)) + '</table>')
cozumler = ''.join(f'<div class="cozum"><b>{i}.</b> {z["cozum"]}</div>' for i, z in enumerate(SORU, 1))

CSS = TEMALAR['lgs'] + '''
.serit{background:var(--mz1);border-left-color:var(--mavi)}
.syf{height:968px;display:flex;flex-direction:column;break-after:page}
.syf>*{flex:none}
.syf>.iki{flex:1;display:grid;grid-template-columns:1fr 1fr;min-height:0;font-size:13.5px;line-height:1.45}
.kol{display:flex;flex-direction:column;gap:14px;justify-content:space-between;min-height:0;padding-bottom:6px}
.kol:first-child{padding-right:14px;border-right:1px solid #c4e3e8}.kol:last-child{padding-left:14px}
.soru{margin:0}.soru p{margin:0 0 6px}
.soru svg{display:block;margin:6px auto 8px;max-width:100%;height:auto}
.siklar{margin-top:8px;gap:7px 6px;font-size:14px}
.sik{white-space:nowrap}
.anahtar{width:calc(100% - 2px)!important}.anahtar th,.anahtar td{border-color:#8fc6cf}
.cozumler{font-size:12.8px;line-height:19px}.cozum{margin-bottom:9px}
body>.serit,body>.bolum,.baslik-kutusu{margin-right:2px}
'''
H = ('<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8">'
     '<meta name="ust-yazi" content="8. Sınıf Matematik • Üçgenler"><meta name="tema" content="lgs">'
     f'<meta name="qr" content="https://pdf.mustafaktoriyel.com/k/{PID}/">'
     f'<link rel="stylesheet" href="../sablon.css"><title>Üçgenler – Yeni Nesil Test</title><style>{CSS}</style></head><body>'
     f'{govde}<div class="bolum">CEVAP ANAHTARI</div>{tablo}'
     f'<div class="bolum">KISA ÇÖZÜMLER</div><div class="cozumler">{cozumler}</div></body></html>')
with open(os.path.join(D, 'test.html'), 'w', encoding='utf-8') as f:
    f.write(H)
print(anahtar, 'senaryolu:', senaryolu)
