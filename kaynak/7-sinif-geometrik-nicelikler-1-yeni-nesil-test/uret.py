"""7. Sınıf Cisimlerin Görünümü; Dikdörtgenler Prizmasının Alanı ve Hacmi yeni nesil test (20 soru, 4 şık).
Kullanım: python3 uret.py  ->  test.html
Her cevap sorunun verilerinden kodla hesaplanır; dört şıktan yalnız birinin doğru olduğu assert ile denetlenir."""
import os, sys
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations_with_replacement
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.path.insert(0, os.path.join(D, '..', '7-sinif-geometrik-nicelikler-1-konu-ozeti'))
sys.dont_write_bytecode = True
from ayt_ozet import TEMALAR
from ciz import *

PID = '7-sinif-geometrik-nicelikler-1-yeni-nesil-test'


def ssvg(w, h, *g):
    assert w <= 322, w
    return svg(w, h, *g, sinif='sk')


def bos(n):
    return f'{n:,}'.replace(',', '\u00a0')


def nd(x):
    """ondalık virgüllü yazım."""
    x = Q(x)
    if x.denominator == 1:
        return bos(x.numerator)
    return format(float(x), 'g').replace('.', ',')


def yapi_s(H, s=26, etiket=True):
    w, h, ic = yapi(H, s, etiket)
    return ssvg(w, h, ic)


def olcu_prizma(a, b, c, ea, eb, ec, ekstra=''):
    """şematik prizma; a, b, c piksel, e* etiket."""
    w, h, ic = prizma(a, b, c)
    x = 60
    g = [grup(x, 4, ic), yazi(x + a / 2, h + 22, ea, 14, KOYU),
         yazi(x + a + b * .35 + 10, c + 4 + b * .55 - b * .2 + 14, eb, 14, KOYU, 'start'),
         yazi(x - 8, 4 + b * .55 + c / 2 + 5, ec, 14, KOYU, 'end')]
    return ssvg(x + a + b * .7 + 56, h + 28, *g, ekstra)


# ---------- soru kaydı ----------
SORU = []


def ekle(metin, sekil, sor, siklar, dogru, cozum, senaryo=False, sirali=True, kos=None, kolon=None):
    """siklar: [(yazı, değer)]; dogru: soru verilerinden hesaplanan değer; yalnız bir şık ona eşit olmalı."""
    n = len(SORU) + 1
    assert len(siklar) == 4 and len({s for s, _ in siklar}) == 4, n
    degerler = [d for _, d in siklar]
    assert all(degerler[i] != degerler[j] or isinstance(degerler[i], bool) for i in range(4) for j in range(i)), (n, 'eş şık')
    uyan = [i for i, d in enumerate(degerler) if d == dogru and (kos is None or kos(siklar[i][0]))]
    assert len(uyan) == 1, (n, uyan)
    if sirali:
        assert all(a <= b for a, b in zip(degerler, degerler[1:])), (n, 'şıklar sıralı değil')
    SORU.append(dict(metin=metin, sekil=sekil, sor=sor, sik=[s for s, _ in siklar], harf='ABCD'[uyan[0]],
                     cozum=cozum, senaryo=senaryo, kolon=kolon))


def gsik(v, s=15, yuk=3):
    return (gor_svg(v, s, yuk), tuple(v))


# ===== 1 önden görünüm =====
H = [[2, 1, 3], [2, 1, 0], [1, 0, 0]]
ekle('Eş birim küplerle aşağıdaki yapı kurulmuştur.', yapi_s(H), 'Yapının <u>önden</u> görünümü hangisidir?',
     [gsik([1, 2, 3]), gsik([2, 1, 3]), gsik([3, 1, 2]), gsik([2, 2, 3])], tuple(onden(H)),
     'Soldan sağa sütunların en yüksekleri: 2, 1, 3.', sirali=False, kolon=4)

# ===== 2 sağdan görünüm =====
H = [[3, 3, 1], [2, 1, 1], [2, 0, 0]]
ekle('Aşağıdaki yapıya ok yönünde, sağ tarafından bakılıyor.', yapi_s(H), 'Hangi görünüm elde edilir?',
     [gsik([3, 2, 2]), gsik([3, 3, 1]), gsik([2, 2, 3]), gsik([1, 2, 3])], tuple(sagdan(H)),
     'Sağdan bakınca solda ön sıra kalır: önden arkaya en yüksekler 2, 2, 3.', sirali=False, kolon=4)

# ===== 3 küp açınımı =====
aglar = [[(1, 0), (0, 1), (1, 1), (2, 1), (3, 1), (2, 2)],
         [(0, 0), (1, 0), (1, 1), (2, 1), (2, 2), (3, 2)],
         [(0, 0), (1, 0), (2, 0), (3, 0), (1, 1), (2, 1)],
         [(0, 0), (0, 1), (1, 1), (2, 1), (3, 1), (3, 2)]]


def ag_sik(h):
    w, hh, ic = acinim(h, 24)
    return (svg(w, hh, ic), kup_olur(h))


ekle('Altı eş kareyle dört farklı şekil çiziliyor.', '', 'Hangisi katlanarak bir küp <u>oluşturmaz</u>?',
     [ag_sik(aglar[i]) for i in (2, 0, 1, 3)], False, 'A’da iki kare şeridin aynı yanında; katlanınca üst üste gelir, bir yüz açık kalır.',
     sirali=False, kolon=2)

# ===== 4 hediye kutusu (senaryo) =====
a, b, c = 8, 5, 4
ekle('Ece, şekildeki hediye kutusunun bütün yüzlerini kâğıtla boşluksuz ve üst üste getirmeden kaplıyor.',
     olcu_prizma(150, 70, 76, f'{a} cm', f'{b} cm', f'{c} cm'), 'Ece kaç cm² kâğıt kullanır?',
     [(f'{v}', v) for v in (92, 160, 184, 368)], 2 * (a * b + a * c + b * c),
     '2 × (8×5 + 8×4 + 5×4) = 2 × 92 = 184', senaryo=True)

# ===== 5 görünümlerden yapı =====
hedef = ([3, 2, 1], [1, 2, 3], [[1, 1, 1], [1, 1, 0], [1, 0, 0]])


def uclu():
    g = []
    for x, ad, (w, h, ic) in ((10, 'Önden', sutunlar(hedef[0], 18, 3)), (116, 'Sağdan', sutunlar(hedef[1], 18, 3)),
                              (222, 'Üstten', plan(hedef[2], 18, bos=True))):
        g.append(yazi(x + w / 2, 14, ad, 13) + grup(x, 22, ic))
    g.append(yazi(222 + 28, 90, '↑ ön', 11, A))
    return ssvg(300, 96, *g)


adaylar = [[[3, 2, 2], [2, 2, 0], [1, 0, 0]], [[3, 2, 1], [2, 2, 0], [1, 0, 0]],
           [[3, 2, 1], [3, 2, 0], [1, 0, 0]], [[3, 2, 1], [2, 2, 1], [1, 0, 0]]]


def yapi_sik(H):
    w, h, ic = yapi(H, 28)
    return (svg(w, h, ic), (onden(H), sagdan(H), ustten(H)) == hedef)


ekle('Bir küp yapısının üç görünümü verilmiştir. Yapıda arkada saklı küp yoktur.', uclu(), 'Bu yapı hangisidir?',
     [yapi_sik(adaylar[i]) for i in (0, 2, 3, 1)], True, 'Yalnız D’nin önden, sağdan ve üstten görünümlerinin üçü de tutar.', sirali=False, kolon=2)

# ===== 6 kat planında bilinmeyen =====
M = [[2, '?', 1], [1, 2, 1]]
on = [2, 4, 1]
bilinmeyen = [v for v in range(1, 10) if onden([[v if h == '?' else h for h in r] for r in M]) == on]
assert len(bilinmeyen) == 1
toplam = sum(bilinmeyen[0] if h == '?' else h for r in M for h in r)
w, h, ic = plan(M, 42, sayi=True)
vw, vh, vi = sutunlar(on, 30)
s6 = ssvg(300, 154, yazi(20 + w / 2, 14, 'Kat planı', 13), grup(20, 36, ic), yazi(20 + w / 2, 142, '↑ ön', 12, A),
          yazi(190 + vw / 2, 14, 'Önden görünüm', 13), grup(190, 24, vi))
ekle('Kat planındaki sayılar, o karenin üstündeki küp sayısını gösterir. Yapının önden görünümü yandaki gibidir.', s6,
     'Yapıda toplam kaç birim küp vardır?', [(str(v), v) for v in (9, 10, 11, 12)], toplam,
     'Orta sütunun en yükseği 4 olduğundan ? = 4. Toplam 2+4+1+1+2+1 = 11.')

# ===== 7 şeker kutusu (senaryo) =====
a, b, c, k = 10, 8, 6, 2
w, h, ic = prizma(150, 90, 80, yuz=('#fff', ACIK, DOLGU))
kw, kh, ki = prizma(30, 30, 30)
s7 = ssvg(320, 156, grup(44, 4, ic), yazi(119, 150, f'{a} cm', 13, KOYU), yazi(216, 132, f'{b} cm', 13, KOYU, 'start'),
          yazi(38, 114, f'{c} cm', 13, KOYU, 'end'), yazi(119, 110, 'KUTU', 15), grup(264, 46, ki), yazi(280, 108, f'ayrıtı {k} cm', 12, KOYU))
ekle(f'İç ayrıtları {a} cm, {b} cm ve {c} cm (yükseklik) olan kutu, küp şekerlerle boşluk kalmadan doldurulacaktır.', s7,
     'Kutu kaç küp şeker alır?', [(str(v), v) for v in (30, 60, 120, 240)], (a // k) * (b // k) * (c // k),
     'Kenarlara 5, 4 ve 3 şeker sığar: 5 × 4 × 3 = 60.', senaryo=True)
assert a % k == b % k == c % k == 0

# ===== 8 yükseklik =====
V, t = 210, 35
w, h, ic = prizma(130, 80, 100)
s8 = ssvg(280, h + 6, grup(60, 3, ic),
          cok([(61, h + 2), (117, h - 42), (247, h - 42), (191, h + 2)], 'rgba(255,200,60,.45)', A, 1.2),
          yazi(125, 80, f'V = {V} cm³', 14), yazi(52, 100, '? cm', 14, KOYU, 'end'),
          yazi(154, h - 15, f'taban: {t} cm²', 13, KOYU))
ekle(f'Taban alanı {t} cm² olan dikdörtgenler prizmasının hacmi {V} cm³’tür.', s8, 'Prizmanın yüksekliği kaç santimetredir?',
     [(str(v), v) for v in (6, 7, 8, 9)], Q(V, t), '210 ÷ 35 = 6')

# ===== 9 birim eşitlikleri =====
es = [('3,5 m³ = 3500 dm³', Q('3.5') * 1000 == 3500), ('600 cm³ = 0,6 dm³', Q(600, 1000) == Q('0.6')),
      ('2 cm³ = 200 mm³', 2 * 1000 == 200), ('0,04 m³ = 40 000 cm³', Q('0.04') * 1000 ** 2 == 40000)]
ekle('Aşağıda dört eşitlik yazılmıştır.', '', 'Hangisi <u>yanlıştır</u>?', [es[i] for i in (0, 1, 3, 2)], False,
     '1 cm³ = 1000 mm³ olduğundan 2 cm³ = 2000 mm³ eder.', sirali=False, kolon=1)


# ===== 10 limonata (senaryo) =====
def bardak(x, y):
    return f'<path d="M{x} {y}h30l-4 44h-22z" fill="#fff" stroke="{KK}" stroke-width="1.8"/>'


litre, bardak_cl = Q('1.5'), 25
g = ['<path d="M24 34h60v100q0 8 -8 8h-44q-8 0 -8 -8z" fill="#c9ecf1" stroke="#00525F" stroke-width="2"/>',
     dik(40, 14, 28, 20, ACIK), yazi(54, 95, '1,5 L', 16), ok(98, 90, 128, 90)]
g += [bardak(140 + i * 42, 66) for i in range(3)] + [yazi(266, 94, '…', 18), yazi(196, 132, f'her biri {bardak_cl} cL', 13, KOYU)]
ekle(f'Sürahide 1,5 L limonata vardır. Limonata {bardak_cl} cL’lik bardaklara, her bardak tam dolacak biçimde paylaştırılıyor.',
     ssvg(290, 148, *g), 'Kaç bardak dolar?', [(str(v), v) for v in (4, 6, 15, 60)], litre * 100 / bardak_cl,
     '1,5 L = 150 cL; 150 ÷ 25 = 6', senaryo=True)

# ===== 11 açınımdan hacim =====
a, b, c, u = 6, 2, 4, 21
g = []
x, y = 44, 4
for px, py, pw, ph in ((x + b * u, y, a, b), (x + b * u, y + b * u, a, c), (x + b * u, y + (b + c) * u, a, b),
                       (x + b * u, y + (2 * b + c) * u, a, c), (x, y + b * u, b, c), (x + (a + b) * u, y + b * u, b, c)):
    g.append(dik(px, py, pw * u, ph * u))
alt = y + (2 * b + 2 * c) * u
g.append(yazi(x + b * u + a * u / 2, alt + 18, f'{a} cm', 14, KOYU))
g.append(yazi(x + b * u - 6, y + b * u / 2 + 5, f'{b} cm', 14, KOYU, 'end'))
g.append(yazi(x + (a + 2 * b) * u + 6, y + b * u + c * u / 2 + 5, f'{c} cm', 14, KOYU, 'start'))
ekle('Aşağıda bir dikdörtgenler prizmasının açınımı verilmiştir.', ssvg(x + (a + 2 * b) * u + 46, alt + 24, *g),
     'Bu açınım katlanınca oluşan prizmanın hacmi kaç cm³’tür?', [(str(v), v) for v in (24, 48, 88, 96)], a * b * c,
     'Ayrıtlar 6, 2 ve 4 cm’dir: 6 × 2 × 4 = 48.')

# ===== 12 hacmi farklı kutu =====
kutular = {'K': (5, 5, 3), 'L': (9, 4, 2), 'M': (6, 6, 2), 'N': (8, 3, 3)}
hac = {k: x * y * z for k, (x, y, z) in kutular.items()}
farkli = [k for k in hac if list(hac.values()).count(hac[k]) == 1]
assert len(farkli) == 1
g = []
for i, (k, (p, q, r)) in enumerate(kutular.items()):
    x0, y0 = 8 + (i % 2) * 156, 4 + (i // 2) * 92
    w, h, ic = prizma(p * 9, q * 7, r * 12)
    g.append(grup(x0 + (140 - w) / 2, y0 + 66 - h, ic) + yazi(x0 + 70, y0 + 84, f'{k}: {p} × {q} × {r}', 13))
ekle('Dört kutunun ayrıt uzunlukları santimetre olarak altlarında yazılıdır.', ssvg(316, 188, *g),
     'Hangi kutunun hacmi diğer üçünden farklıdır?', [(k, k) for k in kutular], farkli[0],
     'L, M, N: 72 cm³; K: 5 × 5 × 3 = 75 cm³.', sirali=False)

# ===== 13 akvaryum (senaryo) =====
a, b, c, bosluk = 50, 30, 40, 10
w, h, ic = prizma(160, 70, 100, yuz=('#fff', ACIK, ACIK))
g = [grup(68, 4, ic), dik(69, 4 + 39.5 + 25, 160, 74, DOLGU), yazi(149, 116, 'su', 15),
     yazi(148, h + 22, f'{a} cm', 14, KOYU), yazi(266, 134, f'{b} cm', 14, KOYU, 'start'),
     yazi(60, 112, f'{c} cm', 14, KOYU, 'end'),
     cz(52, 43, 68, 43, A, 1.4) + cz(52, 68, 68, 68, A, 1.4) + cz(58, 43, 58, 68, A, 1.4)
     + yazi(50, 60, f'{bosluk} cm', 13, A, 'end')]
ekle(f'Dikdörtgenler prizması biçimindeki akvaryuma, üstten {bosluk} cm boşluk kalacak kadar su konuyor.',
     ssvg(316, h + 30, *g), 'Akvaryumda kaç litre su vardır?', [(str(v), v) for v in (45, 60, 150, 450)],
     Q(a * b * (c - bosluk), 1000), 'Su yüksekliği 30 cm: 50 × 30 × 30 = 45 000 cm³ = 45 L', senaryo=True)

# ===== 14 küpe tamamlama =====
H = [[3, 2, 2], [3, 1, 1], [2, 1, 0]]
ekle('Aşağıdaki yapıya yeni birim küpler eklenerek her ayrıtı 3 birim olan büyük bir küp yapılacaktır. Yapıda arkada saklı küp yoktur.',
     yapi_s(H, 30, False), 'En az kaç birim küp daha gerekir?', [(str(v), v) for v in (10, 11, 12, 15)],
     3 ** 3 - kup_sayisi(H), '27 küp gerekir; yapıda 15 küp var: 27 − 15 = 12.')

# ===== 15 küp: hacimden yüzey alanı =====
V = 125
kenar = [k for k in range(1, 30) if k ** 3 == V][0]
w, h, ic = prizma(90, 60, 90)
ekle(f'Hacmi {V} cm³ olan bir küp veriliyor.', ssvg(150, h + 4, grup(8, 2, ic), yazi(54, 90, f'{V} cm³', 15)),
     'Bu küpün yüzey alanı kaç cm²’dir?', [(str(v), v) for v in (25, 75, 100, 150)], 6 * kenar ** 2,
     '5 × 5 × 5 = 125 olduğundan ayrıt 5 cm; 6 × 25 = 150')

# ===== 16 havuz (senaryo) =====
a, b, c = 6, 4, 2
w, h, ic = prizma(170, 90, 56, yuz=('#fff', '#fff', ACIK))
s16 = ssvg(316, h + 28, grup(48, 3, ic), cz(112, 4, 112, 60, KK, 1, True), cz(112, 60, 282, 60, KK, 1, True),
           cz(49, 109, 112, 60, KK, 1, True), yazi(133, h + 22, f'{a} m', 14, KOYU), yazi(256, 100, f'{b} m', 14, KOYU, 'start'),
           yazi(40, 86, f'{c} m', 14, KOYU, 'end'), yazi(164, 34, 'üstü açık', 13, A))
ekle('Dikdörtgenler prizması biçimindeki boş bir havuzun tabanı ve yan duvarlarının içi fayansla kaplanacaktır.', s16,
     'Kaç m² fayans gerekir?', [(str(v), v) for v in (64, 88, 112, 128)], a * b + 2 * (a * c + b * c),
     'Taban 24, yan yüzler 2×(12 + 8) = 40; toplam 64 m²', senaryo=True)

# ===== 17 miktarları karşılaştırma =====
mik = [('0,4 m³', Q('0.4') * 1000), ('405 L', Q(405)), ('420 000 cm³', Q(420000, 1000)), ('450 dm³', Q(450))]
g = []
for i, ((m, _), ad) in enumerate(zip(mik, 'KLMN')):
    x = 6 + i * 78
    g.append(f'<path d="M{x} 20h70l-6 66q-1 6 -7 6h-44q-6 0 -7 -6z" fill="{DOLGU}" stroke="{KK}" stroke-width="1.8"/>'
             + yazi(x + 35, 14, ad, 14) + yazi(x + 35, 48, m.rsplit(' ', 1)[0], 13) + yazi(x + 35, 68, m.rsplit(' ', 1)[1], 13))
en = max(range(4), key=lambda i: mik[i][1])
ekle('K, L, M ve N kaplarındaki su miktarları üzerlerinde yazılıdır.', ssvg(316, 96, *g), 'En çok su hangi kaptadır?',
     [(h, h) for h in 'KLMN'], 'KLMN'[en], 'Litre olarak K = 400, L = 405, M = 420, N = 450; en çok N.', sirali=False)

# ===== 18 oyun hamuru (senaryo) =====
a, b, c, p, q = 6, 4, 3, 9, 2
w1, h1, i1 = prizma(72, 50, 40)
w2, h2, i2 = prizma(100, 28, 76)
s18 = ssvg(316, 144, grup(4, 108 - h1, i1), yazi(62, 124, f'{a} cm × {b} cm taban', 11.5), yazi(62, 140, f'yükseklik {c} cm', 11.5),
           ok(132, 80, 164, 80), grup(182, 108 - h2, i2), yazi(232, 124, f'{p} cm × {q} cm taban', 11.5),
           yazi(232, 140, 'yükseklik ?', 11.5, A))
ekle(f'Arda, {a} cm × {b} cm tabanlı ve {c} cm yüksekliğindeki oyun hamurunun tamamıyla tabanı {p} cm × {q} cm olan bir prizma yapıyor.',
     s18, 'Yeni prizmanın yüksekliği kaç santimetredir?', [(str(v), v) for v in (1, 2, 3, 4)], Q(a * b * c, p * q),
     'Hamurun hacmi değişmez: 72 ÷ 18 = 4', senaryo=True)

# ===== 19 kesilen prizma =====
a, b, c = 10, 6, 4
w, h, ic = prizma(200, 60, 66)
x0, dy, dx = 46, 33, 42
g = [grup(x0, 4, ic), cz(x0 + 101, 4 + 34, x0 + 101, 4 + 100, A, 2.2, True), cz(x0 + 101, 4 + 34, x0 + 101 + dx, 4 + 1, A, 2.2, True),
     cz(x0 + 101 + dx, 4 + 1, x0 + 101 + dx, 4 + 67, A, 1.4, True), yazi(x0 + 101, h + 22, f'{a} cm', 14, KOYU),
     yazi(x0 + 200 + 30, 100, f'{b} cm', 14, KOYU, 'start'), yazi(x0 - 6, 72, f'{c} cm', 14, KOYU, 'end')]
onceki = 2 * (a * b + a * c + b * c)
a1 = 3
sonraki = sum(2 * (p * b + p * c + b * c) for p in (a1, a - a1))
ekle(f'Şekildeki prizma, {b} cm ve {c} cm’lik ayrıtlı yüzüne paralel tek bir kesikle iki prizmaya ayrılıyor.',
     ssvg(316, h + 28, *g), 'İki parçanın yüzey alanları toplamı, ilk prizmanınkinden kaç cm² fazladır?',
     [(str(v), v) for v in (0, 24, 48, 120)], sonraki - onceki, 'Kesikte 6 × 4’lük iki yeni yüz oluşur: 2 × 24 = 48')

# ===== 20 depo dolma süresi (senaryo) =====
a, b, c, debi = 60, 50, 40, 8
w, h, ic = prizma(140, 70, 90, yuz=('#fff', ACIK, ACIK))
s20 = ssvg(316, h + 30, grup(60, 6, ic), yazi(130, h + 24, f'{a} cm', 14, KOYU), yazi(238, 124, f'{b} cm', 14, KOYU, 'start'),
           yazi(52, 96, f'{c} cm', 14, KOYU, 'end'), yazi(130, 96, 'boş depo', 13),
           f'<path d="M248 20h44v14h-30v14h-14z" fill="{DOLGU}" stroke="{KK}" stroke-width="1.8"/>',
           cz(255, 52, 255, 70, '#3a9fb0', 4, True), yazi(285, 62, f'{debi} L / dk', 12, A))
ekle(f'Boş depoya, dakikada {debi} L su akıtan bir musluk açılıyor.', s20, 'Depo kaç dakikada tamamen dolar?',
     [(str(v), v) for v in (12, 15, 24, 150)], Q(a * b * c, 1000 * debi), '60 × 50 × 40 = 120 000 cm³ = 120 L; 120 ÷ 8 = 15 dk',
     senaryo=True)

# ---------- denetim ----------
assert len(SORU) == 20
senaryolu = [i for i, z in enumerate(SORU, 1) if z['senaryo']]
assert 6 <= len(senaryolu) <= 7, senaryolu
anahtar = ''.join(z['harf'] for z in SORU)
print(anahtar, Counter(anahtar))
assert Counter(anahtar) == Counter(A=5, B=5, C=5, D=5), Counter(anahtar)
assert not any(anahtar[i] == anahtar[i + 1] == anahtar[i + 2] for i in range(18)), anahtar


# ---------- sayfa ----------
def soru(n, z):
    k = z['kolon'] or 4
    return (f'<div class="soru"><span class="no">{n}</span><p>{z["metin"]}</p>{z["sekil"]}<p>{z["sor"]}</p>'
            f'<div class="siklar" style="grid-template-columns:repeat({k},1fr)">'
            + ''.join(f'<div class="sik"><b>{h})</b> {o}</div>' for h, o in zip('ABCD', z['sik'])) + '</div></div>')


KIR = ()
sorular = ''.join(('<div style="break-after:column"></div>' if i in KIR else '') + soru(i, z) for i, z in enumerate(SORU, 1))
tablo = ('<table class="anahtar">' + ''.join(
    '<tr>' + ''.join(f'<th>{i + j + 1}</th>' for j in range(10)) + '</tr><tr>'
    + ''.join(f'<td>{SORU[i + j]["harf"]}</td>' for j in range(10)) + '</tr>' for i in (0, 10)) + '</table>')
cozumler = ''.join(f'<div class="cozum"><b>{i}.</b> {z["cozum"]}</div>' for i, z in enumerate(SORU, 1))

CSS = TEMALAR['lgs'] + '''
.serit{background:var(--mz1);border-left-color:var(--mavi)}
.sorular{column-rule-color:#c4e3e8;font-size:13.5px;line-height:1.45;height:auto}
.soru{margin:0;padding-bottom:30px}.soru p{margin:0 0 6px}
.soru svg.sk{display:block;margin:6px auto 9px}
.siklar{margin-top:8px;gap:8px 6px;font-size:14.5px}
.sik{white-space:nowrap}
.sik svg{display:inline-block;vertical-align:top;margin-left:2px}
.anahtar{width:calc(100% - 2px)!important}.anahtar th,.anahtar td{border-color:#8fc6cf}
.cozumler{font-size:12.8px;line-height:19px}.cozum{margin-bottom:9px}
body>.serit,body>.bolum,.baslik-kutusu{margin-right:2px}
'''
H = ('<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8">'
     '<meta name="ust-yazi" content="7. Sınıf Matematik • Cisimler, Alan ve Hacim"><meta name="tema" content="lgs">'
     f'<meta name="qr" content="https://pdf.mustafaktoriyel.com/k/{PID}/">'
     f'<link rel="stylesheet" href="../sablon.css"><title>Cisimler, Alan ve Hacim – Yeni Nesil Test</title><style>{CSS}</style></head><body>'
     '<div class="baslik-kutusu"><img class="logo-tam" src="../logo-tam.png" alt="mustafaktoriyel"><div><h1>7. Sınıf Matematik<br>'
     'Alan ve Hacim – Yeni Nesil Test</h1><div class="alt">Görünümler&nbsp;• Açınım&nbsp;• Yüzey alanı&nbsp;• '
     'Hacim&nbsp;• Birimler&nbsp;• Problemler</div></div></div>'
     '<div class="bilgi"><span class="a">Adı Soyadı:</span><span class="b">Sınıf:</span><span class="c">No:</span><span class="d">Süre: 40 dk</span></div>'
     '<div class="serit">Bu test <b>20 sorudan</b> oluşmaktadır. Her sorunun yalnızca bir doğru cevabı vardır. '
     '<b>Şekiller ölçekli değildir.</b></div>'
     f'<div class="bolum">CİSİMLER, ALAN VE HACİM <span class="t">(Sorular 1–20)</span></div><div class="sorular">{sorular}</div>'
     f'<div style="break-before:page"></div><div class="bolum">CEVAP ANAHTARI</div>{tablo}'
     f'<div class="bolum">KISA ÇÖZÜMLER</div><div class="cozumler">{cozumler}</div></body></html>')
with open(os.path.join(D, 'test.html'), 'w', encoding='utf-8') as f:
    f.write(H)
print(anahtar, 'senaryolu:', senaryolu)
