"""8. Sınıf (LGS) Eşlik ve Benzerlik yeni nesil test (20 soru, 4 şık). Kullanım: python3 uret.py  ->  test.html
Her cevap sorunun verilerinden (kesirli aritmetik / koordinat) yeniden hesaplanır; yalnız bir şıkkın doğru olduğu denetlenir."""
import os, sys
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations
from math import dist
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.path.insert(0, os.path.join(D, '..', 'lgs-eslik-konu-ozeti'))
sys.dont_write_bytecode = True
from ayt_ozet import TEMALAR, kesir
from sekil import *

PID = 'lgs-eslik-ve-benzerlik-yeni-nesil-test'
ES, BZ = '≅', '∼'


def sv(w, h, *g):
    assert w <= 322
    return f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}">{"".join(g)}</svg>'


def esit_aci(p, q):
    """iki şeklin karşılıklı açıları gerçekten eşit mi (çizim denetimi)."""
    return all(abs(aci(p, i) - aci(q, i)) < 1e-6 for i in range(len(p)))


def parmak_izi(p):
    """ızgara şekli için bütün köşe çiftlerinin uzaklık kareleri (eşlik denetimi)."""
    return sorted((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2 for a, b in combinations(p, 2))


SORU = {}


def alt_alta(a, b, x, w, y1, h1, y2, h2):
    """iki şekli alt alta, TEK ölçekle yerleştirir (boyut oranı doğru kalır)."""
    en = lambda s, i: max(q[i] for q in s) - min(q[i] for q in s)
    m = min(w / max(en(a, 0), en(b, 0)), h1 / en(a, 1), h2 / en(b, 1))
    return yerlestir([a], x, y1, w, h1, olcek=m)[0], yerlestir([b], x, y2, w, h2, olcek=m)[0]


def ekle(ad, metin, sekil, sor, siklar, dogru, cozum, senaryo=False, sirali=True, k=4):
    assert len(siklar) == 4 and len({s for s, _ in siklar}) == 4, ad
    degerler = [d for _, d in siklar]
    uyan = [i for i, d in enumerate(degerler) if d == dogru]
    assert len(uyan) == 1, (ad, uyan)
    if sirali:
        assert all(a < b for a, b in zip(degerler, degerler[1:])), (ad, 'şıklar sıralı değil')
    SORU[ad] = dict(metin=metin, sekil=sekil, sor=sor, sik=[s for s, _ in siklar], harf='ABCD'[uyan[0]],
                    cozum=cozum, senaryo=senaryo, k=k)


def sayilar(*n, ek=''):
    return [(f'{x}{ek}', x) for x in n]


# ===== noktalı kâğıtta eş olanı bulma =====
B = 25
asil = [(0, 0), (3, 0), (3, 1), (1, 3), (0, 3)]
adaylar = {'K': [(0, 0), (4, 0), (4, 1), (2, 3), (0, 3)], 'L': [(3, 0), (3, 3), (2, 3), (0, 1), (0, 0)],
           'M': [(0, 0), (3, 0), (3, 2), (2, 3), (0, 3)], 'N': [(0, 0), (3, 0), (3, 1), (1, 2), (0, 2)]}
g = [noktali(11, 8, 12, 14, B)]
for ad, p, ox, oy in [('Verilen', asil, 6, 1), ('K', adaylar['K'], 1, 6), ('L', adaylar['L'], 8, 5),
                      ('M', adaylar['M'], 1, 10), ('N', adaylar['N'], 7, 10)]:
    poly, q = izgara_cokgen(11 + ox * B, 8 + oy * B, B, p, AMBERZ if ad == 'Verilen' else DOLGU)
    g.append(poly)
    xm = (min(a for a, _ in q) + max(a for a, _ in q)) / 2
    ya = max(b for _, b in q)
    if ad == 'Verilen':
        g.append(yazi(min(a for a, _ in q) - 8, (8 + oy * B + ya) / 2 + 5, 'Verilen', 14, AMBER, 'end'))
    else:
        g.append(yazi(xm, ya + 16, ad, 14))
assert parmak_izi(adaylar['L']) == parmak_izi(asil)
dogru_ = [a for a, p in adaylar.items() if parmak_izi(p) == parmak_izi(asil)]
assert dogru_ == ['L']
ekle('izgara', 'Noktalı kâğıda bir beşgen ve K, L, M, N şekilleri çizilmiştir.', sv(322, 366, *g),
     'Hangisi verilen beşgene eştir?', [(a, a) for a in 'KLMN'], dogru_[0],
     'L, verilen beşgenin döndürülmüş hâlidir; kenarları ve açıları aynıdır.', sirali=False)

# ===== her zaman benzer =====
ekle('herzaman', 'Ölçüleri verilmeyen şekil çiftlerini düşün.', '', 'Aşağıdakilerden hangisindeki iki şekil <u>her zaman</u> benzerdir?',
     [('İki dikdörtgen', 0), ('İki eşkenar dörtgen', 1), ('İki kare', 2), ('İki ikizkenar üçgen', 3)], 2,
     'Her karede açılar 90° ve kenar oranları aynıdır.', sirali=False, k=2)

# ===== doğrusal tabanda iki eş üçgen =====
from math import sin, cos, radians
mA_, mB_, mC_ = 70, 65, 45
a_, b_, c_ = (sin(radians(t)) for t in (mA_, mB_, mC_))
ham = {'B': (0, 0), 'C': (a_, 0), 'D': (a_ + c_, 0), 'A': (c_ * cos(radians(mB_)), c_ * sin(radians(mB_))),
       'E': (a_ + b_ * cos(radians(mA_)), b_ * sin(radians(mA_)))}
assert abs(dist(ham['D'], ham['E']) - a_) < 1e-9 and abs(dist(ham['A'], ham['C']) - b_) < 1e-9
pt = {k: (24 + x * 165, 168 - y * 165) for k, (x, y) in ham.items()}
p1, p2 = [pt[k] for k in 'ABC'], [pt[k] for k in 'CDE']
g = [cokgen(p1), cokgen(p2, AMBERZ), koseler(p1, 'ABC'), koseler(p2, ['', 'D', 'E']),
     aci_yay(p1, 0, f'{mA_}°', 14, uzak=31), aci_yay(p1, 2, f'{mC_}°', 17, uzak=34),
     aci_yay([pt['A'], pt['C'], pt['E']], 1, '?', 13, 14, uzak=26)]
ekle('es_aci', f'B, C ve D noktaları doğrusaldır ve ABC {ES} CDE’dir.', sv(320, 190, *g), 'ACE açısının ölçüsü kaç derecedir?',
     sayilar(65, 70, 115, 135, ek='°'), 180 - mC_ - mA_, 'm(DCE) = m(A) = 70°; m(ACE) = 180° − 45° − 70° = 65°')

# ===== eş üçgende bilinmeyen =====
ABC = ucgen(8, 11, 6)
DEF = dondur(ABC, 155)
p1, p2 = yerlestir([ABC, DEF], 34, 22, 252, 112, 54)
g = [cokgen(p1), cokgen(p2), koseler(p1, 'ABC'), koseler(p2, 'DEF'),
     kenar(p1, 0, '8'), kenar(p1, 1, '11'), kenar(p1, 2, '6'), kenar(p2, 1, '2x − 3')]
ekle('es_x', f'ABC {ES} DEF’dir. Uzunluklar santimetre cinsindendir.', sv(320, 158, *g), 'Buna göre x kaçtır?',
     [('7', Q(7)), ('8', Q(8)), ('11', Q(11)), ('14', Q(14))],
     Q(11 + 3, 2), '|EF| = |BC| olduğundan 2x − 3 = 11, x = 7')

# ===== yazılıştan eşleştirme =====
ABC = ucgen(5, 6, 4)
p1, p2 = yerlestir([ABC, buyut(dondur(ABC, -35), 1.5)], 22, 22, 276, 122, 44)
g = [cokgen(p1), cokgen(p2), koseler(p1, 'ABC'), koseler(p2, 'PRS')]
ekle('yazilis', f'Şekilde ABC {BZ} PRS’dir.', sv(320, 166, *g), 'Aşağıdakilerden hangisi <u>yanlıştır</u>?',
     [('m(A) = m(P)', True), ('m(C) = m(S)', True), ('|AB| / |PR| = |BC| / |RS|', True), ('|AC| / |PS| = |AB| / |RS|', False)],
     False, '|AB| kenarının karşılığı |PR|’dir, |RS| değildir.', sirali=False, k=1)


# ===== flamalar (senaryo) =====
B = 24
kf, bf = [(0, 0), (2, 0), (0, 2)], [(0, 0), (5, 0), (0, 5)]
g = [noktali(19, 14, 11, 6, B)]
for p, ox, c in ((kf, 1, AMBERZ), (bf, 5, DOLGU)):
    poly, q = izgara_cokgen(19 + ox * B, 14, B, p, c)
    g += [cz((q[0][0], 8), (q[0][0], 14 + 6 * B), KOYU, 3), poly]
ekle('flama', 'Bir okul için benzer üçgen biçiminde iki flama, noktalı kâğıda şekildeki gibi çizilmiştir.',
     sv(322, 166, *g), 'Küçük flamanın büyük flamaya benzerlik oranı kaçtır?',
     [(kesir(2, 7), Q(2, 7)), (kesir(2, 5), Q(2, 5)), (kesir(3, 5), Q(3, 5)), (kesir(5, 2), Q(5, 2))], Q(kf[1][0], bf[1][0]),
     'Karşılıklı kenarlar 2 ve 5 birimdir: 2/5', senaryo=True)

# ===== dörtgende açı =====
acilar = [70, 85, 95, 110]
S = cokgen_aci(acilar, 4, 4.5)
p1, p2 = yerlestir([S, buyut(S, 1.4)], 24, 22, 272, 112, 46)
g = [cokgen(p1), cokgen(p2), koseler(p1, 'ABCD'), koseler(p2, 'EFGH'),
     aci_yay(p1, 0, '70°', 11, 12, uzak=26), aci_yay(p1, 1, '85°', 11, 12, uzak=26), aci_yay(p1, 2, '95°', 11, 12, uzak=26),
     aci_yay(p2, 3, '?', 13, 14, uzak=26)]
ekle('dortgen_aci', f'ABCD {BZ} EFGH’dir.', sv(320, 158, *g), 'H açısının ölçüsü kaç derecedir?',
     sayilar(70, 85, 95, 110, ek='°'), 360 - 70 - 85 - 95, 'H ↔ D; m(D) = 360° − (70° + 85° + 95°) = 110°')

# ===== iki parkeden dikdörtgen (senaryo) =====
sol = [(0, 0), (9, 0), (5, 3), (0, 3)]
sag = [(14 - x, 3 - y) for x, y in sol]
assert parmak_izi(sol) == parmak_izi(sag) and dist((9, 0), (5, 3)) == 5
M = 18
T = lambda p: [(48 + x * M, 80 - y * M) for x, y in p]
g = [cokgen(T(sol), DOLGU), cokgen(T(sag), AMBERZ), yazi(48 + 4.5 * M, 100, '9 cm', 14), yazi(48 + 2.5 * M, 16, '5 cm', 14),
     yazi(42, 56, '3 cm', 14, KK, 'end')]
cevre = 2 * ((9 + 5) + 3)
ekle('parke', 'Yamuk biçimindeki iki eş parke, şekildeki gibi birleştirilerek bir dikdörtgen yapılmıştır.', sv(322, 108, *g),
     'Dikdörtgenin çevresi kaç santimetredir?', sayilar(28, 34, 44, 48), cevre,
     'Sağ parkenin üst kenarı 9 cm’dir. Kenarlar 14 ve 3 cm: çevre 34 cm', senaryo=True)

# ===== iki kenar toplamı =====
ABC = ucgen(6, 10, 8)
DEF = buyut(ABC, 1.5)
p1, p2 = yerlestir([ABC, DEF], 34, 20, 252, 108, 56)
g = [cokgen(p1), cokgen(p2), koseler(p1, 'ABC'), koseler(p2, 'DEF'),
     kenar(p1, 0, '6'), kenar(p1, 1, '10'), kenar(p1, 2, '8'), kenar(p2, 0, '9')]
ef, fd = Q(10) * Q(9, 6), Q(8) * Q(9, 6)
ekle('toplam', f'ABC {BZ} DEF’dir. Uzunluklar santimetre cinsindendir.', sv(320, 152, *g), '|EF| + |FD| kaç santimetredir?',
     sayilar(19, 21, 24, 27), ef + fd, 'Oran 9/6 = 3/2; |EF| = 15, |FD| = 12; toplam 27 cm')


# ===== fotoğraf (senaryo) =====
def foto(x, y, w, h):
    return (cokgen([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], '#fff') +
            cokgen([(x + 5, y + h - 5), (x + w * .4, y + h * .4), (x + w * .6, y + h * .68), (x + w * .75, y + h * .55),
                    (x + w - 5, y + h - 5)], DOLGU, K, 1.2) + daire((x + w * .75, y + h * .24), w * .08, AMBERZ, AMBER))


M = 5
g = [foto(58, 56, 10 * M, 15 * M), foto(170, 16, 18 * M, 27 * M),
     yazi(83, 148, '10 cm', 13), yazi(52, 96, '15 cm', 13, KK, 'end'), yazi(215, 168, '18 cm', 13), yazi(264, 88, '?', 17, KK, 'start')]
ekle('foto', 'Eni 10 cm, boyu 15 cm olan bir fotoğraf, benzerliği bozulmadan büyütülüyor. Yeni fotoğrafın eni 18 cm oluyor.',
     sv(300, 174, *g), 'Yeni fotoğrafın boyu kaç santimetredir?', sayilar(23, 25, 27, 30), Q(15) * Q(18, 10),
     'Oran 18/10 = 9/5; 15 · 9/5 = 27 cm', senaryo=True)

# ===== benzer dikdörtgenin öteki kenarı =====
g = [cokgen([(100, 12), (220, 12), (220, 92), (100, 92)]), yazi(160, 110, '6 cm', 14), yazi(92, 57, '4 cm', 14, KK, 'end')]
olabilir = {Q(12) * Q(4, 6), Q(12) * Q(6, 4)}
uyan = [x for x in (10, 14, 16, 18) if x in olabilir]
ekle('oteki', 'Şekildeki dikdörtgene benzer olan başka bir dikdörtgenin bir kenarı 12 cm’dir.', sv(300, 118, *g),
     'Bu dikdörtgenin diğer kenarı kaç santimetre olabilir?', sayilar(10, 14, 16, 18), uyan[0],
     '12 cm, 4 cm’nin karşılığıysa diğer kenar 6 · 3 = 18 cm olur.')

# ===== ifadeler =====
ifade = ('<div class="liste"><div><b>I.</b> Eş iki üçgen aynı zamanda benzerdir.</div>'
         '<div><b>II.</b> Benzer iki üçgen aynı zamanda eştir.</div>'
         '<div><b>III.</b> Benzerlik oranı 1 olan iki çokgen eştir.</div></div>')
dogrular = (True, False, True)
ekle('ifade', 'Aşağıda eşlik ve benzerlikle ilgili üç ifade verilmiştir.', ifade, 'Hangileri <u>her zaman</u> doğrudur?',
     [(t, v) for t, v in (('Yalnız I', (True, False, False)), ('I ve II', (True, True, False)), ('I ve III', (True, False, True)),
                          ('II ve III', (False, True, True)))], dogrular, 'II yanlıştır: benzer üçgenlerin boyutları farklı olabilir.', sirali=False)

# ===== oran verilmiş, iki bilinmeyen =====
ABC = ucgen(12, 15, 9)
DEF = buyut(ABC, 4 / 3)
p1, p2 = yerlestir([ABC, DEF], 34, 20, 252, 108, 56)
g = [cokgen(p1), cokgen(p2), koseler(p1, 'ABC'), koseler(p2, 'DEF'),
     kenar(p1, 0, 'x'), kenar(p1, 1, '15'), kenar(p2, 0, '16'), kenar(p2, 1, 'y')]
x_, y_ = Q(16) * Q(3, 4), Q(15) / Q(3, 4)
ekle('xy', f'ABC {BZ} DEF’dir ve ABC’nin DEF’ye benzerlik oranı {kesir(3, 4)}’tür.', sv(320, 152, *g), 'x + y kaçtır?',
     sayilar(32, 36, 39, 48), x_ + y_, 'x / 16 = 3/4 → x = 12; 15 / y = 3/4 → y = 20; x + y = 32')

# ===== raf destekleri (senaryo) =====
L = ucgen(12, 10, 8)
p1, p2 = yerlestir([L, buyut(L, 1.5)], 30, 14, 262, 118, 46)
g = [cokgen(p1, AMBERZ), cokgen(p2), koseler(p1, 'ABC', 13, 11), koseler(p2, 'DEF', 13, 11),
     kenar(p1, 0, 'x', 14, 8), kenar(p1, 1, '10', 13, 7), kenar(p2, 0, 'x + 6', 14, 8), kenar(p2, 1, '15', 13, 7)]
uyan_ = [x for x in (8, 9, 12, 18) if Q(x, x + 6) == Q(10, 15)]
ekle('destek', f'Bir atölyede ABC {BZ} DEF olacak biçimde iki raf desteği yapılmıştır. Uzunluklar santimetre cinsindendir.',
     sv(320, 154, *g), 'Buna göre x kaçtır?', sayilar(8, 9, 12, 18), uyan_[0],
     'x / (x + 6) = 10/15 = 2/3 → 3x = 2x + 12 → x = 12', senaryo=True)

# ===== noktalı kâğıtta dördüncü köşe =====
B = 21
kucuk = [(0, 2), (3, 2), (2, 0), (1, 0)]
A1, B1, C1, D1 = [(2 * x, 2 * y) for x, y in kucuk]
aday = {'K': (1, 0), 'L': (2, 0), 'M': (3, 0), 'N': (2, 1)}
g = [noktali(16, 26, 14, 4, B)]
poly, q = izgara_cokgen(16, 26 + 2 * B, B, kucuk, AMBERZ)
g += [poly, koseler(q, 'ABCD', 14, 12)]
Px = lambda p: (16 + (7 + p[0]) * B, 26 + p[1] * B)
g += [cz(Px(A1), Px(B1), KK, 2.4), cz(Px(B1), Px(C1), KK, 2.4)]
for ad, p in (('A′', A1), ('B′', B1), ('C′', C1)):
    x, y = Px(p)
    g += [daire((x, y), 4), yazi(x + (-12 if ad == 'A′' else 12), y + (16 if ad != 'C′' else -5), ad, 14, KOYU)]
for ad, p in aday.items():
    x, y = Px(p)
    g += [daire((x, y), 4.5, AMBER, AMBER), yazi(x, y + (19 if ad == 'N' else -8), ad, 14, AMBER)]
dd = [a for a, p in aday.items() if p == D1]
assert dd == ['L']
ekle('kose', 'ABCD dörtgeninin 2 katı büyüklüğünde, benzer A′B′C′D′ dörtgeni çizilecektir. Üç köşe işaretlenmiştir.', sv(322, 138, *g),
     'D′ köşesi hangi nokta olmalıdır?', [(a, a) for a in 'KLMN'], dd[0],
     'A’dan D’ye 1 sağ, 2 yukarı gidilir; A′’den 2 sağ, 4 yukarı gidilir: L.', sirali=False)

# ===== değişmeyen =====
P = [(0, 0), (4, 0), (5, 2.6), (2.4, 4.4), (-.6, 2.4)]
p1, p2 = yerlestir([P, buyut(P, 1.7)], 22, 20, 276, 106, 46)
g = [cokgen(p1), cokgen(p2), koseler(p1, 'ABCDE', 13, 11), koseler(p2, ['A′', 'B′', 'C′', 'D′', 'E′'], 13, 13)]
ekle('degismez', 'ABCDE beşgeni 3 katı büyütülerek benzer A′B′C′D′E′ beşgeni elde ediliyor. (Şekil temsilîdir.)', sv(320, 150, *g),
     'Aşağıdakilerden hangisinin ölçüsü <u>değişmez</u>?',
     [('A açısı', 1), ('AB kenarı', 3), ('Beşgenin çevresi', 3), ('AC köşegeni', 3)], 1,
     'Büyütmede uzunluklar 3 katına çıkar, açılar aynı kalır.', sirali=False, k=2)

# ===== üç poster (senaryo) =====
g = []
for x, w, ad, c in ((10, 62, 'K', AMBERZ), (90, 93, 'L', DOLGU), (195, 124, 'M', ACIK)):
    g += [cokgen([(x, 188 - w * 1.4), (x + w, 188 - w * 1.4), (x + w, 188), (x, 188)], c), yazi(x + w / 2, 188 - w * .7 + 7, ad, 20)]
g += [yazi(41, 207, '8 dm', 14), yazi(257, 207, '?', 18)]
ekle('poster', f'K, L ve M posterleri birbirine benzer dikdörtgenlerdir. K’nin L’ye benzerlik oranı {kesir(2, 3)}, L’nin M’ye benzerlik oranı {kesir(3, 4)}’tür. K posterinin eni 8 dm’dir.',
     sv(322, 214, *g), 'M posterinin eni kaç desimetredir?', sayilar(10, 12, 14, 16), Q(8) / Q(2, 3) / Q(3, 4),
     'L’nin eni 8 : 2/3 = 12 dm; M’nin eni 12 : 3/4 = 16 dm', senaryo=True)

# ===== kâğıdı köşegenden kesme (senaryo) =====
from math import tan, radians
w_, h_ = 172, 172 * tan(radians(58))
A, Bk, C, Dk = (70, 20 + h_), (70 + w_, 20 + h_), (70 + w_, 20), (70, 20)
g = [cokgen([A, Bk, C], DOLGU), cokgen([A, C, Dk], AMBERZ), koseler([A, Bk, C, Dk], 'ABCD'),
     aci_yay([A, Bk, C], 0, '58°', 22, uzak=40), aci_yay([A, C, Dk], 0, '?', 40, uzak=58)]
ekle('kesme', f'Dikdörtgen biçimindeki bir kâğıt AC köşegeni boyunca kesilince eş iki üçgen parça elde ediliyor (ABC {ES} CDA).',
     sv(322, round(h_ + 44), *g), 'DAC açısının ölçüsü kaç derecedir?', sayilar(32, 45, 58, 64, ek='°'), 90 - 58,
     'm(DCA) = m(BAC) = 58°; ADC üçgeninde m(DAC) = 180° − 90° − 58° = 32°', senaryo=True)

# ===== benzer ama eş değil =====
B = 22
asil = [(0, 0), (3, 2), (0, 2)]
ad_ = {'L': [(0, 0), (2, 0), (0, 3)], 'M': [(0, 0), (4, 6), (0, 6)], 'N': [(0, 0), (5, 4), (0, 4)], 'P': [(0, 0), (4, 3), (0, 3)]}
g = [noktali(29, 8, 12, 17, B)]
for ad, p, ox, oy in [('K', asil, 2, 1), ('L', ad_['L'], 8, 1), ('M', ad_['M'], 1, 5), ('N', ad_['N'], 7, 6), ('P', ad_['P'], 4, 13)]:
    poly, q = izgara_cokgen(29 + ox * B, 8 + oy * B, B, p, AMBERZ if ad == 'K' else DOLGU)
    g += [poly, yazi(q[0][0] + 9 if ad != 'K' else q[0][0] - 10, max(b for _, b in q) - 7 if ad != 'K' else max(b for _, b in q), ad, 14, KOYU)]


def dik_kenarlar(p):
    u = sorted((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2 for a, b in combinations(p, 2))
    return u


ref = dik_kenarlar(asil)
bz = [a for a, p in ad_.items() if len({Q(x, y) for x, y in zip(dik_kenarlar(p), ref)}) == 1 and dik_kenarlar(p) != ref]
assert bz == ['M'] and dik_kenarlar(ad_['L']) == ref
ekle('benzer', 'Noktalı kâğıda beş dik üçgen çizilmiştir.', sv(322, 392, *g), 'Hangisi K’ye benzerdir ama eş <u>değildir</u>?',
     [(a, a) for a in ('L', 'M', 'N', 'P')], bz[0], 'K’nin dik kenarları 3 ve 2, M’ninkiler 6 ve 4 birimdir; L ise K’ye eştir.', sirali=False)

# ===== açıda denklem =====
x_ = Q(20 + 40, 2)
mA, mB = x_ + 20, 60
ABC = cokgen_aci([50, 60, 70], 5)
assert mA == 50
p1, p2 = alt_alta(ABC, buyut(dondur(ABC, 20), 1.35), 40, 240, 20, 108, 156, 146)
g = [cokgen(p1), cokgen(p2), koseler(p1, 'ABC'), koseler(p2, 'DEF'),
     aci_yay(p1, 1, '60°', 13, 12, uzak=29), aci_yay(p1, 2, '?', 13, 14, uzak=27)]
ekle('denklem', f'ABC {BZ} DEF’dir. m(A) = x + 20°, m(D) = 3x − 40° ve m(B) = 60°’dir.', sv(322, 322, *g),
     'C açısının ölçüsü kaç derecedir?', sayilar(50, 60, 70, 80, ek='°'), 180 - mA - mB,
     'x + 20 = 3x − 40 → x = 30; m(A) = 50°; m(C) = 180° − 50° − 60° = 70°')

# ---------- sıra, sayfa düzeni ve denetim ----------
# her iç liste bir sütun
DUZEN = [['izgara', 'herzaman'], ['es_aci', 'yazilis'],
         ['flama', 'ifade', 'es_x'], ['dortgen_aci', 'oteki', 'parke'],
         ['foto', 'degismez', 'toplam'], ['kose', 'xy', 'destek'],
         ['benzer', 'poster'], ['kesme', 'denklem']]
SIRA = [a for s in DUZEN for a in s]
assert len(SIRA) == 20 == len(set(SIRA)) == len(SORU)
L_ = [SORU[a] for a in SIRA]
senaryolu = [i for i, z in enumerate(L_, 1) if z['senaryo']]
assert 6 <= len(senaryolu) <= 7, senaryolu
anahtar = ''.join(z['harf'] for z in L_)
print(anahtar, Counter(anahtar), 'senaryolu:', senaryolu)
assert Counter(anahtar) == Counter(A=5, B=5, C=5, D=5), Counter(anahtar)
assert not any(anahtar[i] == anahtar[i + 1] == anahtar[i + 2] for i in range(18)), anahtar


def soru(n, z):
    return (f'<div class="soru"><span class="no">{n}</span><p>{z["metin"]}</p>{z["sekil"]}<p>{z["sor"]}</p>'
            f'<div class="siklar" style="grid-template-columns:repeat({z["k"]},1fr)">'
            + ''.join(f'<div class="sik"><b>{h})</b> {o}</div>' for h, o in zip('ABCD', z['sik'])) + '</div></div>')


BASLIK = ('<div class="baslik-kutusu"><img class="logo-tam" src="../logo-tam.png" alt="mustafaktoriyel"><div><h1>8. Sınıf Matematik<br>'
          'Eşlik ve Benzerlik – Yeni Nesil Test</h1><div class="alt">Eş şekiller&nbsp;• Benzer şekiller&nbsp;• Karşılıklı elemanlar&nbsp;• '
          'Benzerlik oranı&nbsp;• Benzer çokgen çizme</div></div></div>'
          '<div class="bilgi"><span class="a">Adı Soyadı:</span><span class="b">Sınıf:</span><span class="c">No:</span><span class="d">Süre: 30 dk</span></div>'
          '<div class="serit">Bu test <b>20 sorudan</b> oluşmaktadır. Her sorunun yalnızca bir doğru cevabı vardır. '
          'Önce <b>Eşlik ve Benzerlik Konu Özetini</b> gözden geçirmen önerilir.</div>'
          '<div class="bolum">EŞLİK VE BENZERLİK <span class="t">(Sorular 1–20)</span></div>')
sayfalar, n = '', 0
for s in range(0, len(DUZEN), 2):
    sutunlar = ''
    for col in DUZEN[s:s + 2]:
        ic = ''
        for a in col:
            n += 1
            ic += soru(n, SORU[a])
        sutunlar += f'<div class="sutun">{ic}</div>'
    sayfalar += f'<div class="sayfa">{BASLIK if s == 0 else ""}<div class="sorular">{sutunlar}</div></div>'
tablo = ('<table class="anahtar">' + ''.join(
    '<tr>' + ''.join(f'<th>{i + j + 1}</th>' for j in range(10)) + '</tr><tr>'
    + ''.join(f'<td>{L_[i + j]["harf"]}</td>' for j in range(10)) + '</tr>' for i in (0, 10)) + '</table>')
cozumler = ''.join(f'<div class="cozum"><b>{i}.</b> {z["cozum"]}</div>' for i, z in enumerate(L_, 1))

CSS = TEMALAR['lgs'] + '''
.serit{background:var(--mz1);border-left-color:var(--mavi)}
.sayfa{height:966px;display:flex;flex-direction:column;break-after:page}
.sayfa>*{flex:none}
.sayfa>.sorular{flex:1;min-height:0;display:flex;column-count:auto;height:auto;font-size:13.5px;line-height:1.45}
.sutun{flex:1 1 0;min-width:0;display:flex;flex-direction:column;justify-content:space-between;padding-bottom:6px}
.sutun+.sutun{border-left:1px solid #c4e3e8;padding-left:17px;margin-left:17px}
.soru{margin:0}.soru p{margin:0 0 5px}
.soru svg{display:block;margin:4px auto 6px;max-width:100%}
.siklar{margin-top:5px;gap:6px 6px;font-size:14.5px}
.sik{white-space:nowrap}
sup{font-size:.74em}
.liste{background:var(--mz1);border:1px solid var(--kenar);border-radius:9px;padding:9px 10px;margin:5px 0 8px;line-height:1.6}
.anahtar{width:calc(100% - 2px)!important}.anahtar th,.anahtar td{border-color:#8fc6cf}
.cozumler{font-size:12.8px;line-height:19px}.cozum{margin-bottom:9px}
body>.bolum,.baslik-kutusu,.sayfa>.bolum,.sayfa>.serit{margin-right:2px}
'''
H = ('<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8">'
     '<meta name="ust-yazi" content="8. Sınıf Matematik • Eşlik ve Benzerlik"><meta name="tema" content="lgs">'
     f'<meta name="qr" content="https://pdf.mustafaktoriyel.com/k/{PID}/">'
     f'<link rel="stylesheet" href="../sablon.css"><title>Eşlik ve Benzerlik – Yeni Nesil Test</title><style>{CSS}</style></head><body>'
     f'{sayfalar}<div class="bolum">CEVAP ANAHTARI</div>{tablo}'
     f'<div class="bolum">KISA ÇÖZÜMLER</div><div class="cozumler">{cozumler}</div></body></html>')
with open(os.path.join(D, 'test.html'), 'w', encoding='utf-8') as f:
    f.write(H)
