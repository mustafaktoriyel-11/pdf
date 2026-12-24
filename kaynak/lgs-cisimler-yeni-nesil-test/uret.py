"""8. Sınıf (LGS) Geometrik Cisimler yeni nesil test (20 soru, 4 şık). Kullanım: python3 uret.py  ->  test.html
Her cevap sorunun verilerinden (köşe/yüz listesi, küp katlama benzetimi, ölçüler) yeniden hesaplanır."""
import os, sys
from collections import Counter
from fractions import Fraction as Q
from math import sqrt, pi, cos, sin
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.path.insert(0, os.path.join(D, '..', 'lgs-cisimler-konu-ozeti'))
sys.dont_write_bytecode = True
from ayt_ozet import TEMALAR
from sekil import *

PID = 'lgs-geometrik-cisimler-yeni-nesil-test'
P3 = 3  # sorularda π = 3

SORU = []


def ekle(metin, sekil, sor, siklar, dogru, cozum, senaryo=False, sirali=True, kos=None):
    """siklar: [(yazı, değer)]; dogru: soru verilerinden hesaplanan değer; yalnız bir şık ona eşit olmalı."""
    n = len(SORU) + 1
    assert len(siklar) == 4 and len({s for s, _ in siklar}) == 4, n
    degerler = [d for _, d in siklar]
    uyan = [i for i, d in enumerate(degerler) if d == dogru and (kos is None or kos(siklar[i][0]))]
    assert len(uyan) == 1, (n, uyan)
    if sirali:
        assert all(a <= b for a, b in zip(degerler, degerler[1:])), (n, 'şıklar sıralı değil')
    SORU.append(dict(metin=metin, sekil=sekil, sor=sor, sik=[s for s, _ in siklar], harf='ABCD'[uyan[0]],
                     cozum=cozum, senaryo=senaryo))


def say(*sayilar, ek=''):
    return [(f'{x}{ek}', x) for x in sayilar]


def ayritlar(VF):
    return {tuple(sorted((f[i], f[(i + 1) % len(f)]))) for f in VF[1] for i in range(len(f))}


# ===== 1 yalnız tabanı verilen prizma =====
taban7 = cokgen(7, 62, 0, pi / 2)
s = S()
s.cok([(x, y) for x, y, _ in taban7], TABAN)
ekle('Bir dik prizmanın tabanlarından biri aşağıda verilmiştir.', s.svg(), 'Bu prizmanın kaç ayrıtı vardır?',
     say(9, 14, 21, 28), len(ayritlar(prizma_v(taban7, 1))), 'Yedigen prizmada 3 · 7 = 21 ayrıt vardır.')

# ===== 2 dört cisim =====
s = S()
silindir(s, 40, 0, 30, 70)
cokyuzlu(s, piramit_v(4, 36, 76), 115, -6, 1, 24, 22)
koni(s, 195, 0, 31, 76)
cokyuzlu(s, prizma_v(cokgen(3, 36, 0), 70), 272, -8, 1, 14, 22)
for x, n in ((40, 1), (115, 2), (195, 3), (272, 4)):
    s.yazi(x, 32, str(n), 15, A)
cisim = {1: (2, False), 2: (1, True), 3: (1, True), 4: (2, False)}  # (taban sayısı, tepesi var mı)
ekle('Aşağıda dört geometrik cisim verilmiştir.', s.svg(), 'Hangilerinin yalnız bir tabanı ve bir tepe noktası vardır?',
     [(m, set(k)) for m, k in (('1 ve 3', (1, 3)), ('1 ve 4', (1, 4)), ('2 ve 4', (2, 4)), ('2 ve 3', (2, 3)))],
     {i for i, (t, tp) in cisim.items() if t == 1 and tp}, 'Piramit (2) ve koni (3) tek tabanlı ve tepelidir.', sirali=False)

# ===== 3 açınımdan cisim =====
s = S()
B, U = piramit_acinim(s, 0, 0, 5, 56, 74)
ekle('Aşağıda bir cismin açınımı verilmiştir.', s.svg(), 'Bu açınım hangi cisme aittir?',
     [('Beşgen prizma', 'bz'), ('Beşgen piramit', ('piramit', 5)), ('Dik koni', 'koni'), ('Altıgen piramit', 'a6')],
     ('piramit', len(U)), 'Beşgen taban ve 5 üçgen: beşgen piramit.', sirali=False)

# ===== 4 silindir açınımının toplam boyu =====
r4, h4 = 4, 10
s = S()
sc4 = 4.4
w = silindir_acinim(s, 0, 0, r4 * sc4, h4 * sc4)
s.olcu((-12, -2 * r4 * sc4), (-12, h4 * sc4 + 2 * r4 * sc4))
s.yazi(-20, h4 * sc4 / 2 + 5, '26 cm', 15, KK, 'end')
s.olcu((w + 12, 0), (w + 12, h4 * sc4))
s.yazi(w + 20, h4 * sc4 / 2 + 5, '10 cm', 15, KK, 'start')
toplam, yuk = 26, 10
ekle('Şekilde bir dik silindirin açınımı ve bazı uzunluklar verilmiştir.', s.svg(), 'Silindirin taban yarıçapı kaç santimetredir?',
     say(2, 4, 8, 16), Q(toplam - yuk, 4), '26 − 10 = 16 cm iki çapa eşittir: 4r = 16, r = 4 cm.')
assert 4 * r4 + h4 == toplam

# ===== 5 boncuk ve yıldız (senaryo) =====
s = S()
for i in range(3):
    s.daire((10 + i * 28, 20), 10, TABAN, A)
    s.daire((10 + i * 28, 20), 2.5, '#fff', A)
    x = 185 + i * 28
    s.cok([(x + (12 if k % 2 == 0 else 5) * cos(pi * k / 5 - pi / 2), 20 + (12 if k % 2 == 0 else 5) * sin(pi * k / 5 - pi / 2)) for k in range(10)], ON)
s.yazi(96, 26, '…', 20)
s.yazi(271, 26, '…', 20)
s.yazi(66, 52, 'boncuk: köşelere', 14)
s.yazi(241, 52, 'yıldız: yüzlere', 14)
n5 = [n for n in range(3, 40) if len(prizma_v(cokgen(n, 1, 0), 1)[0]) + len(prizma_v(cokgen(n, 1, 0), 1)[1]) == 20]
assert n5 == [6]
ekle('Ece, dik prizma biçimindeki bir kutunun her köşesine bir boncuk, her yüzüne bir yıldız çıkartması yapıştırıyor. Toplam <b>20 süs</b> kullanıyor.',
     s.svg(), 'Bu prizmanın kaç ayrıtı vardır?', say(12, 15, 18, 21), len(ayritlar(prizma_v(cokgen(n5[0], 1, 0), 1))),
     'Köşe 2n, yüz n + 2: 3n + 2 = 20, n = 6. Ayrıt sayısı 3 · 6 = 18.', senaryo=True)

# ===== 6 küp açınımı: katlama benzetimi =====
def kup_olur(kareler):
    def don(o, d):
        n, r, u = o
        eks = lambda v: tuple(-t for t in v)
        return {(1, 0): (r, eks(n), u), (-1, 0): (eks(r), n, u), (0, -1): (u, r, eks(n)), (0, 1): (eks(u), r, n)}[d]
    k = set(kareler)
    yon = {kareler[0]: ((0, 0, 1), (1, 0, 0), (0, 1, 0))}
    kuyruk = [kareler[0]]
    while kuyruk:
        x, y = kuyruk.pop()
        for d in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            q = (x + d[0], y + d[1])
            if q in k and q not in yon:
                yon[q] = don(yon[(x, y)], d)
                kuyruk.append(q)
    return len(k) == 6 and len(yon) == 6 and len({o[0] for o in yon.values()}) == 6


AC = {'K': [(1, 0), (0, 1), (1, 1), (2, 1), (3, 1), (1, 2)],
      'L': [(0, 0), (1, 0), (1, 1), (2, 1), (2, 2), (3, 2)],
      'M': [(0, 0), (0, 1), (1, 1), (2, 1), (3, 1), (3, 0)],
      'N': [(0, 0), (1, 0), (2, 0), (2, 1), (3, 1), (4, 1)]}
s = S()
h = 24
for (ad, kr), (ox, oy) in zip(AC.items(), ((0, 0), (170, 0), (0, 112), (170, 112))):
    for x, y in kr:
        dikd(s, ox + x * h, oy + y * h, h, h)
    s.yazi(ox + 12, oy + 92, ad, 16, A)
olmaz = [a for a, k in AC.items() if not kup_olur(k)]
assert olmaz == ['M']
ekle('Eş karelerden oluşan dört şekil aşağıda verilmiştir.', s.svg(), 'Hangisi katlandığında küp <u>oluşturmaz</u>?',
     [(a, a) for a in AC], olmaz[0], 'M’de iki uçtaki kareler aynı tarafa katlanıp üst üste gelir.', sirali=False)

# ===== 7 boya rulosu (senaryo) =====
s = S()
s.yol('M40 40H190A11 30 0 0 1 190 100H40Z', [(40, 40), (202, 100)], ON)
s.g.append(f'<ellipse cx="40" cy="70" rx="11" ry="30" fill="{UST}" stroke="{KK}" stroke-width="1.8"/>')
s.nk((29, 40))
s.cz((40, 70), (40, 40), A, 2)
s.yazi(22, 58, '3 cm', 14, A, 'end')
s.olcu((40, 118), (190, 118))
s.yazi(115, 138, '20 cm', 15)
ekle('Usta, yarıçapı 3 cm ve uzunluğu 20 cm olan silindir biçimindeki boya rulosunu duvarda <b>bir tam tur</b> döndürüyor. (π = 3)',
     s.svg(), 'Kaç santimetrekarelik bölge boyanır?', say(180, 360, 420, 540), 2 * P3 * 3 * 20,
     'Boyanan bölge yanal yüz kadardır: 2 · 3 · 3 · 20 = 360 cm².', senaryo=True)

# ===== 8 hacimden yükseklik =====
s = S()
silindir(s, 0, 0, 50, 78)
s.cz((0, -78), (50, -78), A, 2)
s.daire((0, -78), 3, A, A)
s.yazi(25, -63, '5 cm', 13, A)
s.olcu((66, -78), (66, 0))
s.yazi(76, -34, '?', 20, KK, 'start')
ekle('Şekildeki dik silindirin hacmi 600 cm³ ve taban yarıçapı 5 cm’dir. (π = 3)', s.svg(),
     'Silindirin yüksekliği kaç santimetredir?', say(8, 12, 20, 24), Q(600, P3 * 5 ** 2),
     '3 · 5² · h = 600, 75h = 600, h = 8 cm.')

# ===== 9 dilimin çevresinden ana doğru =====
s = S()
r9, a9 = 3, 16
P, Qq = koni_acinim(s, 0, 0, 6 * r9, 6 * a9)
s.yazi(P[0] / 2 - 9, P[1] / 2, '?', 18, KK, 'end')
cy = 6 * a9 + 6 * r9
s.cz((0, cy), (6 * r9, cy), A, 2)
s.daire((0, cy), 2.5, A, A)
s.yazi(6 * r9 + 8, cy + 5, 'r = 3 cm', 14, A, 'start')
ekle('Açınımı verilen dik koninin daire diliminin <b>çevresi</b> (iki yarıçap ve yay) 50 cm’dir. (π = 3)', s.svg(),
     'Koninin ana doğrusu kaç santimetredir?', say(8, 12, 14, 16), Q(50 - 2 * P3 * r9, 2),
     'Yay, taban çevresi kadardır: 2 · 3 · 3 = 18 cm. 2a + 18 = 50, a = 16 cm.')
assert 2 * a9 + 2 * P3 * r9 == 50

# ===== 10 ayrıt sayısından yüz sayısı =====
n10 = [n for n in range(3, 40) if len(ayritlar(piramit_v(n, 1, 1))) == 16]
assert n10 == [8]
ekle('Bir dik piramidin toplam 16 ayrıtı vardır.', '', 'Bu piramidin kaç yüzü vardır?',
     say(9, 10, 16, 17), len(piramit_v(n10[0], 1, 1)[1]), '2n = 16, n = 8. Yüz sayısı 8 + 1 = 9.')

# ===== 11 çubuk model (senaryo) =====
s = S()
for i in range(12):
    s.cz((10 + i * 12, 96), (26 + i * 12, 32), '#a86400', 4)
s.yol('M205 92C185 70 205 46 228 52C252 36 278 62 264 80C272 100 228 104 205 92Z', [(188, 44), (272, 100)], TABAN, A)
s.yazi(84, 120, '12 eş çubuk', 14)
s.yazi(230, 120, 'oyun hamuru', 14)
n11 = [n for n in range(3, 20) if len(ayritlar(piramit_v(n, 1, 1))) == 12]
ekle('Deniz, 12 çubuğun tamamını ayrıt olarak kullanıp köşeleri oyun hamurundan toplarla birleştirerek bir <b>piramit iskeleti</b> yapacaktır.',
     s.svg(), 'Kaç hamur topu gerekir?', say(6, 7, 8, 12), len(piramit_v(n11[0], 1, 1)[0]),
     '2n = 12, taban altıgendir; 6 + 1 = 7 köşe.', senaryo=True)

# ===== 12 yanlış ifade =====
ifade = [('Silindirin iki tabanı eş dairelerdir.', True), ('Koninin bir tepe noktası vardır.', True),
         ('Silindirin yanal yüzünün açınımı dikdörtgendir.', True), ('Koninin yanal yüzünün açınımı üçgendir.', False)]
ekle('Dik dairesel silindir ve dik koni ile ilgili aşağıdaki ifadeler veriliyor.', '', 'Bu ifadelerden hangisi <u>yanlıştır</u>?',
     [(m, d) for m, d in ifade], False, 'Koninin yanal yüzü açılınca daire dilimi olur.', sirali=False)

# ===== 13 konserve etiketi (senaryo) =====
s = S()
silindir(s, 0, 0, 40, 80, .3, '#fff', '#dfe7e9')
s.yol('M-40 -66A40 12 0 0 0 40 -66V-12A40 12 0 0 1 -40 -12Z', [(-40, -66), (40, 0)], TABAN)
s.yazi(0, -30, 'ETİKET', 13, A)
dikd(s, 80, -68, 140, 54, TABAN)
s.yazi(150, -36, '360 cm²', 15, A)
s.olcu((232, -68), (232, -14))
s.yazi(240, -36, '10 cm', 14, KK, 'start')
ekle('Silindir biçimindeki bir konservenin yan yüzünü tam olarak, üst üste binmeden saran etiket açıldığında alanı 360 cm², yüksekliği 10 cm olan bir dikdörtgen oluyor. (π = 3)',
     s.svg(), 'Konservenin taban yarıçapı kaç santimetredir?', say(6, 12, 18, 36), Q(360, 10) / (2 * P3),
     'Taban çevresi 360 : 10 = 36 cm; 2 · 3 · r = 36, r = 6 cm.', senaryo=True)


# ===== 14 kaptan kaba aktarma (senaryo) =====
def kap(s, x, r, h, su, ad, rm, hm):
    k = 7
    silindir(s, x, 0, r * k, h * k, .28, '#fff', '#fff')
    if su:
        silindir(s, x, 0, r * k, su * k, .28, '#9fd3de', '#c4e6ed')
    s.cz((x, -h * k), (x + r * k, -h * k), A, 2)
    s.daire((x, -h * k), 2.5, A, A)
    s.yazi(x, -h * k - r * k * .28 - 8, f'r = {rm} cm', 14, A)
    s.yazi(x, r * k * .28 + 20, ad, 14)


s = S()
kap(s, 0, 2, 9, 9, 'K (dolu)', 2, 9)
kap(s, 100, 3, 9, 0, 'L (boş)', 3, 9)
s.olcu((-26, -63), (-26, 0))
s.yazi(-33, -27, '9 cm', 14, KK, 'end')
ekle('Ağzına kadar su dolu K silindir kabındaki suyun tamamı, boş L silindir kabına dökülüyor. (π = 3)', s.svg(),
     'L kabında suyun yüksekliği kaç santimetre olur?', say(4, 6, 9, 12), Q(P3 * 2 ** 2 * 9, P3 * 3 ** 2),
     'Su: 3 · 2² · 9 = 108 cm³. 3 · 3² · h = 108, h = 4 cm.', senaryo=True)

# ===== 15 üst üste iki silindir =====
k = 13
s = S()
silindir(s, 0, 0, 4 * k, 3 * k, .28)
silindir(s, 0, -3 * k, 2 * k, 5 * k, .28)
s.olcu((66, -3 * k), (66, 0))
s.yazi(74, -14, '3 cm', 14, KK, 'start')
s.olcu((66, -8 * k), (66, -3 * k))
s.yazi(74, -66, '5 cm', 14, KK, 'start')
s.cz((0, -8 * k), (2 * k, -8 * k), A, 2)
s.yazi(0, -8 * k - 14, 'r = 2 cm', 13, A)
s.cz((0, 0), (4 * k, 0), A, 2, True)
s.yazi(0, 34, 'alttaki: r = 4 cm', 13, A)
ekle('Şekildeki cisim, iki dik silindirin üst üste yapıştırılmasıyla oluşturulmuştur. (π = 3)', s.svg(),
     'Cismin hacmi kaç santimetreküptür?', say(144, 180, 204, 288), P3 * 4 ** 2 * 3 + P3 * 2 ** 2 * 5,
     '3 · 4² · 3 + 3 · 2² · 5 = 144 + 60 = 204 cm³.')

# ===== 16 üstü açık kalemlik (senaryo) =====
s = S()
silindir(s, 0, 0, 36, 90, .3, ON, '#8fc6d1')
for x0, x1, y1, renk in ((-16, -30, -132, '#a86400'), (0, 4, -140, '#00525F'), (16, 32, -128, '#d02a2a')):
    s.cz((x0, -88), (x1, y1), renk, 6)
s.olcu((52, -90), (52, 0))
s.yazi(60, -40, '10 cm', 19, KK, 'start')
s.cz((0, 0), (36, 0), A, 2, True)
s.yazi(0, 34, 'r = 4 cm', 18, A)
ekle('Aslı, üstü açık silindir biçimindeki kalemliğin <b>dış yüzeyini ve dış tabanını</b> kâğıtla kaplayacaktır. (π = 3)',
     s.svg(kat=.72), 'En az kaç santimetrekare kâğıt gerekir?', say(240, 288, 336, 480), P3 * 4 ** 2 + 2 * P3 * 4 * 10,
     'Bir taban 3 · 4² = 48, yanal yüz 2 · 3 · 4 · 10 = 240; toplam 288 cm².', senaryo=True)

# ===== 17 bloktan en büyük silindir =====
s = S()
P = cokyuzlu(s, kutu_v(100, 100, 120), 0, 0, 1, 26, 22)
on = min(range(4), key=lambda i: -P[i][1])
sag = sorted(range(4), key=lambda i: -P[i][1])[1]
sol = sorted(range(4), key=lambda i: P[i][0])[0]
for i, j, dx, an in ((on, sag, 10, 'start'), (on, sol, -10, 'end')):
    s.yazi((P[i][0] + P[j][0]) / 2 + dx, (P[i][1] + P[j][1]) / 2 + 23, '10 cm', 18, KK, an)
i = max(range(4), key=lambda i: P[i][0])
s.yazi(P[i][0] + 9, (P[i][1] + P[i + 4][1]) / 2, '12 cm', 18, KK, 'start')
ekle('Kare dik prizma biçimindeki tahta blok yontularak, yüksekliği 12 cm olan <b>en büyük hacimli</b> dik silindir elde edilecektir. (π = 3)',
     s.svg(kat=.72), 'Silindirin hacmi kaç santimetreküp olur?', say(300, 360, 600, 900), P3 * Q(10, 2) ** 2 * 12,
     'Çap 10 cm, r = 5 cm: 3 · 5² · 12 = 900 cm³.')

# ===== 18 kâğıdı iki türlü bükme =====
s = S()
dikd(s, 0, 0, 144, 96)
s.olcu((0, 112), (144, 112))
s.yazi(72, 134, '18 cm', 18)
s.olcu((158, 0), (158, 96))
s.yazi(166, 53, '12 cm', 18, KK, 'start')
hc = lambda cevre, yk: P3 * Q(cevre, 2 * P3) ** 2 * yk
ekle('Dikdörtgen biçimindeki kâğıdın karşılıklı kenarları, üst üste bindirilmeden birleştirilip iki farklı silindirin yanal yüzü yapılıyor: birinde yükseklik 12 cm, diğerinde 18 cm oluyor. (π = 3)',
     s.svg(kat=.74), 'Bu iki silindirin hacimleri arasındaki fark kaç santimetreküptür?', say(54, 72, 96, 108),
     abs(hc(18, 12) - hc(12, 18)), 'h = 12: r = 3, V = 324. h = 18: r = 2, V = 216. Fark 108 cm³.')

# ===== 19 yeni mum (senaryo) =====
def mum(s, x, r, h, ad, a, b):
    silindir(s, x, 0, r, h, .3, TABAN, '#fff3d6')
    s.cz((x, -h), (x, -h - 12), KOYU, 2)
    s.yazi(x, r * .3 + 20, ad, 14)
    s.yazi(x, r * .3 + 39, a, 13, A)
    s.yazi(x, r * .3 + 56, b, 13, A)


s = S()
mum(s, 0, 22, 80, '1. mum', 'yarıçap: r', 'yükseklik: h')
mum(s, 140, 44, 40, '2. mum', 'yarıçap: 2r', 'yükseklik: h/2')
ekle('Bir atölyede silindir biçimindeki 1. mumun yarıçapı iki katına çıkarılıp yüksekliği yarıya indirilerek 2. mum tasarlanıyor.',
     s.svg(), '2. mum için gereken balmumu, 1. mum için gerekenin kaç katıdır?',
     [('1/2', Q(1, 2)), ('1', Q(1)), ('2', Q(2)), ('4', Q(4))], Q(2) ** 2 * Q(1, 2),
     'V = π(2r)² · h/2 = 2πr²h; 2 katıdır.', senaryo=True)

# ===== 20 piramit açınımının çevresi =====
s = S()
a, yan = 60, 70
ym = sqrt(yan ** 2 - (a / 2) ** 2)
B, U = piramit_acinim(s, 0, 0, 4, a, ym)
u = max(U, key=lambda t: t[0])
ust = min(B, key=lambda t: (-round(t[0], 3), t[1]))
s.yazi((u[0] + ust[0]) / 2 + 2, (u[1] + ust[1]) / 2 - 8, '7 cm', 15, KK, 'start')
s.yazi(0, 5, 'kare', 14, A)
cevre = sum(sqrt((U[i][0] - B[j][0]) ** 2 + (U[i][1] - B[j][1]) ** 2) for i in range(4) for j in (i, (i + 1) % 4)) / 10
assert abs(cevre - round(cevre)) < 1e-6
ekle('Yanal ayrıtlarının her biri 7 cm olan kare dik piramidin açınımı aşağıda verilmiştir.', s.svg(),
     'Açınımın dış çevresi kaç santimetredir?', say(56, 63, 70, 84), round(cevre),
     'Dış çevrede, uzunluğu 7 cm olan 8 kenar vardır: 8 · 7 = 56 cm.')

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
    k = {12: 1, 3: 2}.get(n, 4)
    return (f'<div class="soru"><span class="no">{n}</span><p>{z["metin"]}</p>{z["sekil"]}<p>{z["sor"]}</p>'
            f'<div class="siklar" style="grid-template-columns:repeat({k},1fr)">'
            + ''.join(f'<div class="sik"><b>{h})</b> {o}</div>' for h, o in zip('ABCD', z['sik'])) + '</div>'
            '<div class="alan"></div></div>')


SAYFA = [([1, 2], [3, 4]), ([5, 6], [7, 8, 9]), ([10, 11, 12], [13, 14, 15]), ([16, 17, 18], [19, 20])]
assert [n for s_ in SAYFA for c in s_ for n in c] == list(range(1, 21))
bas = ('<div class="baslik-kutusu"><img class="logo-tam" src="../logo-tam.png" alt="mustafaktoriyel"><div><h1>8. Sınıf Matematik<br>'
       'Geometrik Cisimler – Yeni Nesil Test</h1><div class="alt">Dik prizma&nbsp;• Dik silindir&nbsp;• Dik piramit&nbsp;• '
       'Dik koni&nbsp;• Açınımlar</div></div></div>'
       '<div class="bilgi"><span class="a">Adı Soyadı:</span><span class="b">Sınıf:</span><span class="c">No:</span><span class="d">Süre: 30 dk</span></div>'
       '<div class="serit">Bu test <b>20 sorudan</b> oluşmaktadır. Her sorunun yalnızca bir doğru cevabı vardır. '
       'Önce <b>Geometrik Cisimler Konu Özetini</b> gözden geçirmen önerilir.</div>'
       '<div class="bolum">GEOMETRİK CİSİMLER <span class="t">(Sorular 1–20)</span></div>')
sayfalar = ''.join(
    f'<div class="sayfa">{bas if i == 0 else ""}<div class="sorular">'
    + ''.join('<div class="sutun">' + ''.join(soru(n) for n in c) + '</div>' for c in s_) + '</div></div>'
    for i, s_ in enumerate(SAYFA))
tablo = ('<table class="anahtar">' + ''.join(
    '<tr>' + ''.join(f'<th>{i + j + 1}</th>' for j in range(10)) + '</tr><tr>'
    + ''.join(f'<td>{SORU[i + j]["harf"]}</td>' for j in range(10)) + '</tr>' for i in (0, 10)) + '</table>')
cozumler = ''.join(f'<div class="cozum"><b>{i}.</b> {z["cozum"]}</div>' for i, z in enumerate(SORU, 1))

CSS = TEMALAR['lgs'] + '''
.serit{background:var(--mz1);border-left-color:var(--mavi)}
.sayfa{height:966px;display:flex;flex-direction:column;overflow:hidden;break-after:page}
.baslik-kutusu,.bilgi,.serit,.bolum{flex:none}
.sorular{column-count:auto;flex:1;min-height:0;display:flex;font-size:13.5px;line-height:1.45;height:auto}
.sutun{flex:1 1 0;min-width:0;display:flex;flex-direction:column;gap:12px}
.sutun+.sutun{border-left:1px solid #c4e3e8;margin-left:17px;padding-left:17px}
.soru{margin:0;flex:1 1 auto;display:flex;flex-direction:column}.soru p{margin:0 0 6px}
.soru .no{align-self:flex-start}
.soru svg{display:block;margin:4px auto 8px;flex:none;max-width:100%}
.siklar{margin-top:5px;gap:6px;font-size:14.5px}
.alan{flex:1;margin-top:8px;min-height:0;background:radial-gradient(#c3dde2 1px,transparent 1.2px) 0 0/18px 18px}
sup{font-size:.74em}
.anahtar{width:calc(100% - 2px)!important}.anahtar th,.anahtar td{border-color:#8fc6cf}
.cozumler{font-size:12.8px;line-height:19px}.cozum{margin-bottom:9px}
body>.bolum{margin-right:2px}
'''
H = ('<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8">'
     '<meta name="ust-yazi" content="8. Sınıf Matematik • Geometrik Cisimler"><meta name="tema" content="lgs">'
     f'<meta name="qr" content="https://pdf.mustafaktoriyel.com/k/{PID}/">'
     f'<link rel="stylesheet" href="../sablon.css"><title>Geometrik Cisimler – Yeni Nesil Test</title><style>{CSS}</style></head><body>'
     f'{sayfalar}<div class="bolum">CEVAP ANAHTARI</div>{tablo}'
     f'<div class="bolum">KISA ÇÖZÜMLER</div><div class="cozumler">{cozumler}</div></body></html>')
with open(os.path.join(D, 'test.html'), 'w', encoding='utf-8') as f:
    f.write(H)
print(anahtar, 'senaryolu:', senaryolu)
