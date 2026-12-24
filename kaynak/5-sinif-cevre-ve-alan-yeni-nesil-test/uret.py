"""5. Sınıf Dikdörtgenin Çevresi ve Alanı yeni nesil test (20 soru, 4 şık). Kullanım: python3 uret.py  ->  test.html
Her cevap sorunun verilerinden kodla (kenar/kare sayarak) yeniden hesaplanır; yalnız bir şık doğrudur."""
import os, sys
from collections import Counter
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.dont_write_bytecode = True
from ayt_ozet import TEMALAR

PID = '5-sinif-cevre-ve-alan-yeni-nesil-test'
K, KK, DOLGU, ACIK, KOYU = '#007A91', '#00525F', '#d4eef2', '#ecf9fb', '#222'
AMB, SARI, CIM, KOY_CIM = '#a86400', '#ffe6a8', '#d5efd0', '#3f8f46'


# ---------- SVG ----------
def svg(w, h, *g):
    assert w <= 322
    return f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}">{"".join(g)}</svg>'


def yazi(x, y, m, boy=15, renk=KK, hiza='middle'):
    return (f'<text x="{x:g}" y="{y:g}" text-anchor="{hiza}" font-family="DejaVu Sans" font-size="{boy}" '
            f'font-weight="700" fill="{renk}">{m}</text>')


def us(a, n, boy):
    n = str(n).replace('-', '−')
    return f'{a}<tspan dy="{-boy * .42:g}" font-size="{boy * .72:g}">{n}</tspan><tspan dy="{boy * .42:g}">&#8203;</tspan>'


def cz(a, b, c, d, renk=KK, kal=1.6, kesik=False):
    ek = ' stroke-dasharray="5 4"' if kesik else ''
    return f'<line x1="{a:g}" y1="{b:g}" x2="{c:g}" y2="{d:g}" stroke="{renk}" stroke-width="{kal}"{ek}/>'


def dik(x, y, w, h, dolgu=DOLGU, renk=KK, kal=1.6, rx=0):
    return (f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{rx}" fill="{dolgu}" '
            f'stroke="{renk}" stroke-width="{kal}"/>')


def cok(ps, dolgu=DOLGU, renk=KK, kal=1.6):
    return (f'<polygon points="{" ".join(f"{x:g},{y:g}" for x, y in ps)}" fill="{dolgu}" stroke="{renk}" '
            f'stroke-width="{kal}" stroke-linejoin="round"/>')


def daire(x, y, r, dolgu=DOLGU, renk=KK, kal=1.6):
    return f'<circle cx="{x:g}" cy="{y:g}" r="{r:g}" fill="{dolgu}" stroke="{renk}" stroke-width="{kal}"/>'


def olcu(x1, y1, x2, y2):
    """ölçü çizgisi (uçlarda kısa dik çentik)."""
    g = cz(x1, y1, x2, y2, KOYU, 1.1)
    for x, y in ((x1, y1), (x2, y2)):
        g += cz(x, y - 5, x, y + 5, KOYU, 1.1) if y1 == y2 else cz(x - 5, y, x + 5, y, KOYU, 1.1)
    return g


# ---------- soru kaydı ----------
SORU = []


def ekle(metin, sekil, sor, siklar, dogru, cozum, senaryo=False, sirali=True, kos=None):
    """siklar: [(yazı, değer)]; dogru: soru verilerinden hesaplanan değer; yalnız bir şık ona eşit olmalı.
    kos: değer eşitliğine ek koşul (bilimsel gösterim gibi)."""
    n = len(SORU) + 1
    assert len(siklar) == 4 and len({s for s, _ in siklar}) == 4, n
    degerler = [d for _, d in siklar]
    uyan = [i for i, d in enumerate(degerler) if d == dogru and (kos is None or kos(siklar[i][0]))]
    assert len(uyan) == 1, (n, uyan)
    if sirali:
        assert all(a <= b for a, b in zip(degerler, degerler[1:])), (n, 'şıklar sıralı değil')
    SORU.append(dict(metin=metin, sekil=sekil, sor=sor, sik=[s for s, _ in siklar], harf='ABCD'[uyan[0]],
                     cozum=cozum, senaryo=senaryo))




# ---------- şekil yardımcıları ve sayarak hesap ----------
def kareler(sut, sat):
    return {(i, j) for i in range(sut) for j in range(sat)}


def cevre_say(h):
    """kare kümesinin dış kenarlarını tek tek sayar."""
    return sum((i + a, j + b) not in h for i, j in h for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)))


def Cv(a, b):
    return cevre_say(kareler(a, b))


def Al(a, b):
    return len(kareler(a, b))


def izgara(x, y, sut, sat, h, dolgu=DOLGU, renk='#6fa9b3', kal=1):
    return ''.join(dik(x + i * h, y + j * h, h, h, dolgu, renk, kal) for i in range(sut) for j in range(sat))


def sayi(*d, birim=''):
    return [(f'{x}{birim}', x) for x in d]


# ===== 1 kareli kâğıtta çevre =====
u = 30
s1 = svg(280, 162, izgara(20, 6, 8, 5, u, '#fff', '#b9d5da'), dik(50, 36, 5 * u, 3 * u, 'none', K, 4.5))
ekle('Her küçük karenin bir kenarı 1 birimdir.', s1, 'Kalın çizgili dikdörtgenin çevresi kaç birimdir?',
     sayi(8, 12, 15, 16), cevre_say(kareler(5, 3)), '5 + 3 + 5 + 3 = 16 birim')

# ===== 2 boya damlası =====
u = 36
leke = ('<path d="M104 52C118 34 140 52 160 44C182 36 190 58 208 62C232 70 214 92 222 106C228 128 196 118 180 122'
        'C160 134 150 112 130 118C104 124 112 102 98 94C80 82 98 70 104 52Z" fill="#7a5bb5"/>')
s2 = svg(280, 156, izgara(32, 6, 6, 4, u), dik(32, 6, 6 * u, 4 * u, 'none', KK, 2.6), leke,
         daire(236, 40, 6, '#7a5bb5', '#7a5bb5'), daire(80, 112, 4, '#7a5bb5', '#7a5bb5'))
ekle('Birim karelere ayrılmış bir dikdörtgenin üstüne boya damlamıştır.', s2, 'Bu dikdörtgenin alanı kaç birim karedir?',
     sayi(24, 26, 28, 35), Al(6, 4), 'Bir sırada 6 kare, 4 sıra: 6 × 4 = 24')


# ===== 3 aynı ip (senaryo) =====
def ip(x, y, w, h):
    return dik(x, y, w, h, 'none', '#c0392b', 4.5, 3)


s3 = svg(322, 150, ip(61, 24, 133, 57), olcu(47, 24, 47, 81), yazi(39, 57, '3 cm', 14, KK, 'end'),
         olcu(61, 96, 194, 96), yazi(127, 118, '7 cm', 15),
         '<path d="M200 52h12" stroke="#a86400" stroke-width="3"/><path d="M220 52l-10 -6v12z" fill="#a86400"/>',
         ip(222, 5, 95, 95), yazi(269, 58, 'kare', 14), olcu(222, 114, 317, 114), yazi(269, 136, '? cm', 16))
ekle('Elif, bir iple 7 cm’ye 3 cm’lik dikdörtgen yapıyor. Sonra aynı ipin tamamıyla bir kare yapıyor.', s3,
     'Karenin bir kenarı kaç santimetredir?', sayi(4, 5, 10, 20), next(k for k in range(1, 30) if Cv(k, k) == Cv(7, 3)),
     'İpin boyu 7 + 3 + 7 + 3 = 20 cm; 20 ÷ 4 = 5 cm', senaryo=True)

# ===== 4 çevresi farklı olan =====
olculer = {'K': (6, 4), 'L': (5, 4), 'M': (8, 2), 'N': (7, 3)}
u = 14
g = []
for (ad, (a, b)), (x, y) in zip(olculer.items(), ((14, 8), (176, 8), (14, 112), (176, 112))):
    g.append(dik(x, y, a * u, b * u, DOLGU, KK, 2) + yazi(x + a * u / 2, y + b * u / 2 + 6, ad, 17)
             + yazi(x + a * u / 2, y + b * u + 19, f'{a} cm × {b} cm', 13))
s4 = svg(310, 192, *g)
cv = {ad: Cv(*m) for ad, m in olculer.items()}
sayim = Counter(cv.values())
ekle('K, L, M ve N dikdörtgenlerinden üçünün çevresi birbirine eşittir.', s4, 'Çevresi farklı olan hangisidir?',
     [(ad, sayim[c] == 1) for ad, c in cv.items()], True, 'K, M, N: 20 cm; L: 5 + 4 + 5 + 4 = 18 cm', sirali=False)

# ===== 5 kare kâğıt: çevreden alana =====
s5 = svg(250, 146, dik(62, 6, 126, 126, SARI, AMB, 4),
         yazi(125, 64, 'çevresi', 15), yazi(125, 88, '32 cm', 18))
ekle('Şekildeki kare kâğıdın çevresi 32 cm’dir.', s5, 'Bu kâğıdın alanı kaç santimetrekaredir?',
     sayi(16, 32, 48, 64), next(Al(k, k) for k in range(1, 30) if Cv(k, k) == 32), '32 ÷ 4 = 8 cm; 8 × 8 = 64 cm²')

# ===== 6 cetvel =====
u, x0 = 26, 16
g = [dik(x0 + 2 * u, 8, 7 * u, 4 * u, DOLGU, KK, 2.4), dik(6, 130, 11 * u + 20, 40, SARI, AMB, 1.8, 4)]
for i in range(12):
    g.append(cz(x0 + i * u, 130, x0 + i * u, 143, KOYU, 1.4) + yazi(x0 + i * u, 161, str(i), 13, KOYU))
for i in (2, 9):
    g.append(cz(x0 + i * u, 112, x0 + i * u, 130, KOYU, 1.1, True))
g.append(olcu(x0 + 2 * u - 14, 8, x0 + 2 * u - 14, 8 + 4 * u) + yazi(x0 + 2 * u - 24, 8 + 2 * u + 5, '4 cm', 15, KK, 'end'))
s6 = svg(320, 174, *g)
ekle('Bir dikdörtgen, santimetre cetvelinin üstüne şekildeki gibi yerleştirilmiştir.', s6, 'Dikdörtgenin alanı kaç santimetrekaredir?',
     sayi(22, 28, 36, 44), Al(9 - 2, 4), 'Alt kenar 9 − 2 = 7 cm; 7 × 4 = 28 cm²')

# ===== 7 üç kare karo yan yana =====
g = []
for i in range(3):
    x = 22 + i * 92
    g.append(dik(x, 8, 76, 76, DOLGU, KK, 2.4, 2) + daire(x + 38, 46, 16, '#fff', K, 2) + daire(x + 38, 46, 5, K, K))
g.append(olcu(22, 100, 98, 100) + yazi(60, 122, '4 cm', 15) + yazi(206, 122, 'eş kare karolar', 13))
s7 = svg(312, 130, *g)
ekle('Üç eş kare karo, kenar kenara tek sıra birleştirilecektir.', s7, 'Oluşan dikdörtgenin çevresi kaç santimetredir?',
     sayi(24, 32, 40, 48), cevre_say(kareler(3 * 4, 4)), 'Yeni şekil 12 cm × 4 cm: 12 + 4 + 12 + 4 = 32 cm')

# ===== 8 olamayacak kenar çifti =====
ciftler = [(1, 10), (4, 7), (8, 4), (5, 6)]
g = []
for i, (a, b) in enumerate(ciftler):
    x, y = 14 + (i % 2) * 150, 6 + (i // 2) * 94
    g.append(dik(x, y, 134, 80, '#fff', KK, 1.8, 9) + yazi(x + 67, y + 46, f'{a} cm, {b} cm', 15))
s8 = svg(312, 186, *g)
ekle('Çevresi 22 cm olan bir dikdörtgenin yan yana iki kenarı ölçülüp kartlara yazılacaktır.', s8,
     'Aşağıdakilerden hangisi bu kartlardan biri <u>olamaz</u>?',
     [(f'{a} cm, {b} cm', Cv(a, b) != 22) for a, b in ciftler], True,
     'İki kenarın toplamı 22 ÷ 2 = 11 olmalı; 8 + 4 = 12 olur.', sirali=False)

# ===== 9 fayans duvarı (senaryo) =====
u = 45
dolu = {(i, j) for i in range(7) for j in (2, 3, 4)} | {(0, 0), (0, 1)}
g = [dik(3, 4, 7 * u, 5 * u, '#f4f1ea', AMB, 2.4)]
g += [dik(3 + i * u, 4 + j * u, u, u, DOLGU if (i + j) % 2 else '#a8dbe3', KK, 1.2) for i, j in sorted(dolu)]
g.append(yazi(3 + 4 * u, 4 + u + 6, 'boş yer', 16, AMB))
s9 = svg(321, 233, *g)
assert len(dolu) == 23
ekle('Ali Usta, dikdörtgen bir duvarı eş kare fayanslarla kaplıyor. Duvarın bir kısmı henüz boştur.', s9,
     'Duvarın tamamlanması için kaç fayans daha gerekir?', sayi(12, 23, 35, 47), len(kareler(7, 5) - dolu),
     'Tamamı 7 × 5 = 35; döşenen 23; 35 − 23 = 12', senaryo=True)

# ===== 10 köşesi kesilen karton =====
u = 26
x, y = 50, 26
s10 = svg(316, 214, cok([(x, y), (x + 5 * u, y), (x + 5 * u, y + 2 * u), (x + 8 * u, y + 2 * u), (x + 8 * u, y + 6 * u), (x, y + 6 * u)]),
          '<path d="M180 26H258V78" fill="none" stroke="#c0392b" stroke-width="2" stroke-dasharray="6 4"/>',
          yazi(x + 4 * u, y + 6 * u + 24, '8 cm', 15), yazi(x - 6, y + 3 * u + 5, '6 cm', 14, KK, 'end'),
          yazi(219, 18, '3 cm', 14, AMB), yazi(266, 57, '2 cm', 14, AMB, 'start'))
ekle('8 cm × 6 cm’lik dikdörtgen kartonun köşesinden 3 cm × 2 cm’lik bir dikdörtgen kesilip atılıyor.', s10,
     'Kalan kartonun alanı kaç santimetrekaredir?', sayi(28, 42, 48, 54),
     len(kareler(8, 6) - {(i, j) for i in range(5, 8) for j in range(2)}), '8 × 6 = 48; 3 × 2 = 6; 48 − 6 = 42 cm²')


# ===== 11 parkta koşu (senaryo) =====
def agac(x, y):
    return dik(x - 3, y, 6, 14, '#8a5a2b', '#8a5a2b', 1) + daire(x, y - 4, 13, '#8fcf86', KOY_CIM, 1.4)


s11 = svg(300, 176, dik(30, 8, 216, 144, CIM, AMB, 9, 6), agac(70, 44), agac(204, 44), agac(70, 112), agac(204, 112),
          '<ellipse cx="138" cy="80" rx="36" ry="22" fill="#cfeaf7" stroke="#007A91" stroke-width="1.6"/>',
          daire(70, 152, 9, '#c0392b', '#fff', 2),
          yazi(138, 173, '12 m', 15), yazi(254, 86, '8 m', 15, KK, 'start'))
ekle('Deniz, dikdörtgen biçimindeki parkın kenarından koşuyor. Toplam 160 metre koşuyor.', s11,
     'Deniz parkın çevresinde kaç tam tur atmıştır?', sayi(1, 2, 3, 4), next(k for k in range(1, 20) if k * Cv(12, 8) == 160),
     'Bir tur 12 + 8 + 12 + 8 = 40 m; 160 ÷ 40 = 4 tur', senaryo=True)

# ===== 12 aynı alan, daha küçük çevre =====
s12 = svg(312, 90, dik(60, 8, 192, 48, DOLGU, KK, 2.4), yazi(156, 39, 'K', 17), yazi(156, 82, '12 cm × 3 cm', 15))
adaylar = [(2, 18), (4, 8), (5, 7), (6, 6)]
ekle('K dikdörtgeni ile alanı aynı, çevresi ise K’nınkinden küçük bir dikdörtgen çizilecektir.', s12,
     'Kenarları aşağıdakilerden hangisi olmalıdır?',
     [(f'{a} cm ve {b} cm', Al(a, b) == Al(12, 3) and Cv(a, b) < Cv(12, 3)) for a, b in adaylar], True,
     'K: alan 36, çevre 30. 6 × 6 = 36 ve çevresi 24’tür.', sirali=False)

# ===== 13 olamayacak alan =====
s13 = svg(250, 100, dik(40, 10, 170, 80, 'none', '#c0392b', 4.5, 3), yazi(125, 46, 'çevre: 18 cm', 16),
          yazi(125, 72, 'alan: ?', 16, AMB))
alanlar = {Al(a, b) for a in range(1, 18) for b in range(1, 18) if Cv(a, b) == 18}
ekle('Kenarları santimetre olarak doğal sayı olan bir dikdörtgenin çevresi 18 cm’dir.', s13,
     'Bu dikdörtgenin alanı aşağıdakilerden hangisi <u>olamaz</u>?',
     [(f'{a} cm²', a not in alanlar) for a in (8, 14, 16, 18)], True,
     '1×8 = 8, 2×7 = 14, 3×6 = 18, 4×5 = 20; 16 yoktur.', sirali=False)

# ===== 14 kare kesilip dikdörtgen yapılıyor =====
s14 = svg(316, 124, dik(12, 8, 84, 84, SARI, AMB, 2.4), olcu(12, 104, 96, 104), yazi(54, 122, '6 cm', 14),
          '<path d="M110 50h24" stroke="#a86400" stroke-width="3"/><path d="M142 50l-11 -6v12z" fill="#a86400"/>',
          dik(156, 22, 126, 56, SARI, AMB, 2.4), olcu(156, 104, 282, 104), yazi(219, 122, '9 cm', 14),
          yazi(298, 56, '?', 19))
ekle('Kare biçimindeki bir karton parçalara kesiliyor. Parçaların tamamı boşluksuz ve üst üste konmadan birleştirilip dikdörtgen yapılıyor.', s14,
     'Dikdörtgenin öteki kenarı kaç santimetredir?', sayi(2, 3, 4, 9), next(k for k in range(1, 40) if Al(9, k) == Al(6, 6)),
     'Alan değişmez: 6 × 6 = 36; 36 ÷ 9 = 4 cm')

# ===== 15 şerit (senaryo) =====
g = [dik(70, 8, 180, 120, '#f6c453', AMB, 2.4, 8), dik(70, 8, 22, 120, '#c0392b', '#8c2a1f', 1.6, 4)]
g += [daire(81, 20 + i * 16, 4.5, '#fff', '#555', 1.6) for i in range(7)]
g += [dik(120, 40, 100, 34, '#fff', AMB, 1.6, 5), yazi(170, 62, 'DEFTER', 14, AMB),
      yazi(160, 152, '9 cm', 15), yazi(258, 74, '6 cm', 15, KK, 'start')]
s15 = svg(316, 160, *g)
ekle('Zeynep, 40 cm’lik şeridi küçük defterinin dikdörtgen kapağının çevresine bir tur yapıştırıyor.', s15,
     'Kaç santimetre şerit artar?', sayi(10, 14, 25, 30), 40 - Cv(9, 6), '40 − (9 + 6 + 9 + 6) = 40 − 30 = 10 cm', senaryo=True)

# ===== 16 bahçeye eşit aralıklı direk (senaryo) =====
def direk(x, y):
    return daire(x, y, 7, '#8a5a2b', '#5f3d1c', 1.6)


x, y, u = 10, 12, 27
g = [dik(x, y, 10 * u, 6 * u, CIM, '#8a5a2b', 3), agac(x + 70, y + 50), agac(x + 200, y + 70),
     direk(x, y + 6 * u), direk(x + 2 * u, y + 6 * u),
     olcu(x, y + 6 * u - 18, x + 2 * u, y + 6 * u - 18), yazi(x + u, y + 6 * u - 28, '2 m', 14),
     yazi(x + 5 * u, y + 6 * u + 28, '10 m', 15), yazi(x + 10 * u + 6, y + 3 * u + 5, '6 m', 15, KK, 'start')]
s16 = svg(322, 208, *g)
# 2 m'lik adımlarla 5 × 3 aralık: çevredeki noktaları say
direkler = {(i, j) for i in range(10 // 2 + 1) for j in range(6 // 2 + 1) if i in (0, 10 // 2) or j in (0, 6 // 2)}
ekle('Dikdörtgen bahçenin kenarlarına 2 m arayla direk dikilecektir. Her köşede de bir direk olacaktır.', s16,
     'Toplam kaç direk gerekir?', sayi(16, 20, 32, 60), len(direkler),
     'Çevre 32 m; 32 ÷ 2 = 16 direk', senaryo=True)

# ===== 17 odadaki halı (senaryo) =====
u = 28
g = [dik(26, 8, 9 * u, 7 * u, '#f3dfbf', '#8a5a2b', 4)]
g += [cz(26, 8 + j * u, 26 + 9 * u, 8 + j * u, '#e2c596', 1) for j in range(1, 7)]
g += [dik(26 + 1.5 * u, 8 + u, 6 * u, 5 * u, '#b9436a', '#7d2444', 2, 3),
      dik(26 + 1.5 * u + 10, 8 + u + 10, 6 * u - 20, 5 * u - 20, 'none', '#ffd9a0', 3),
      yazi(26 + 4.5 * u, 8 + 3.5 * u - 6, 'halı', 15, '#fff'), yazi(26 + 4.5 * u, 8 + 3.5 * u + 18, '6 m × 5 m', 15, '#fff'),
      yazi(26 + 4.5 * u, 8 + 7 * u + 22, '9 m', 15), yazi(26 + 9 * u + 5, 8 + 3.5 * u, '7 m', 15, KK, 'start')]
s17 = svg(322, 232, *g)
hali = {(i + 1, j + 1) for i, j in kareler(6, 5)}
ekle('Dikdörtgen biçimindeki bir salonun ortasına dikdörtgen bir halı serilmiştir.', s17,
     'Salonda halının örtmediği yer kaç metrekaredir?', sayi(8, 30, 33, 63), len(kareler(9, 7) - hali),
     '9 × 7 = 63; 6 × 5 = 30; 63 − 30 = 33 m²', senaryo=True)

# ===== 18 uzun kenar iki katı =====
s18 = svg(280, 114, dik(60, 8, 160, 80, DOLGU, KK, 2.4), yazi(140, 54, 'çevre: 30 cm', 16),
          yazi(140, 108, 'uzun kenar', 13), yazi(228, 45, 'kısa', 13, KK, 'start'), yazi(228, 63, 'kenar', 13, KK, 'start'))
kisa = next(k for k in range(1, 30) if Cv(2 * k, k) == 30)
ekle('Bir dikdörtgenin uzun kenarı, kısa kenarının 2 katıdır. Çevresi 30 cm’dir.', s18,
     'Bu dikdörtgenin alanı kaç santimetrekaredir?', sayi(15, 30, 36, 50), Al(2 * kisa, kisa),
     'Uzun + kısa = 15; kısa 5, uzun 10; 10 × 5 = 50 cm²')

# ===== 19 ikiye kesilen karton =====
s19 = svg(290, 158, dik(60, 8, 160, 120, SARI, AMB, 2.4),
          cz(140, 0, 140, 136, '#c0392b', 2.6, True), yazi(140, 154, '8 cm', 15), yazi(228, 73, '6 cm', 15, KK, 'start'),
          yazi(100, 73, 'eş parça', 13), yazi(180, 73, 'eş parça', 13))
fark = 2 * Cv(8 // 2, 6) - Cv(8, 6)
ekle('Dikdörtgen karton, kesik çizgiden kesilerek iki eş parçaya ayrılıyor.', s19,
     'İki parçanın çevreleri toplamı, ilk kartonun çevresinden kaç santimetre fazladır?', sayi(0, 6, 12, 14), fark,
     'Parçalar 4 × 6: 20 + 20 = 40 cm; ilk çevre 28 cm; 40 − 28 = 12 cm')

# ===== 20 bahçe teli (senaryo) =====
g = [dik(80, 10, 132, 110, CIM, 'none', 0)]
for px in range(80, 213, 22):
    g += [daire(px, 10, 4.5, '#8a5a2b', '#8a5a2b', 1), daire(px, 120, 4.5, '#8a5a2b', '#8a5a2b', 1)]
g += [dik(80, 10, 132, 110, 'none', '#8a5a2b', 3), agac(102, 34), agac(190, 96),
      yazi(146, 70, 'alan: 30 m²', 16), yazi(146, 144, '? m', 15), yazi(70, 70, '5 m', 15, KK, 'end')]
s20 = svg(280, 150, *g)
oteki = next(k for k in range(1, 40) if Al(5, k) == 30)
ekle('Alanı 30 m² olan dikdörtgen bahçenin bir kenarı 5 m’dir. Bahçenin çevresine bir sıra tel çekilecektir. Telin 1 metresi 10 liradır.', s20,
     'Tel için kaç lira ödenir?', sayi(220, 250, 300, 600), Cv(5, oteki) * 10,
     'Öteki kenar 30 ÷ 5 = 6 m; çevre 22 m; 22 × 10 = 220 lira', senaryo=True)

# ---------- denetim ----------
assert len(SORU) == 20
senaryolu = [i for i, z in enumerate(SORU, 1) if z['senaryo']]
assert 6 <= len(senaryolu) <= 7, senaryolu
anahtar = ''.join(z['harf'] for z in SORU)
assert Counter(anahtar) == Counter(A=5, B=5, C=5, D=5), Counter(anahtar)
assert not any(anahtar[i] == anahtar[i + 1] == anahtar[i + 2] for i in range(18)), anahtar


# ---------- sayfa ----------
def soru(n, z):
    k = 2 if n in (8, 12) else 4
    genis = ' genis' if n in (8, 16) else ''
    return (f'<div class="soru{genis}"><span class="no">{n}</span><p>{z["metin"]}</p>{z["sekil"]}<p>{z["sor"]}</p>'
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
.soru{margin:0;padding-bottom:22px}.soru:nth-child(-n+17){padding-bottom:30px}.soru p{margin:0 0 6px}
.soru svg{display:block;margin:6px auto 9px}
.soru.genis{padding-bottom:80px}
.siklar{margin-top:8px;gap:8px 6px;font-size:14.5px}
.sik{white-space:nowrap}
.us{white-space:nowrap}
sup{font-size:.74em}
.ifade{text-align:center;font-size:19px;font-weight:700;color:var(--lacivert);background:var(--mz1);border:1px solid var(--kenar);border-radius:9px;padding:13px 6px;margin:6px 0 9px}
.anahtar{width:calc(100% - 2px)!important}.anahtar th,.anahtar td{border-color:#8fc6cf}
.cozumler{font-size:12.8px;line-height:19px}.cozum{margin-bottom:9px}
body>.serit,body>.bolum,.baslik-kutusu{margin-right:2px}
'''
H = ('<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8">'
     '<meta name="ust-yazi" content="5. Sınıf Matematik • Çevre ve Alan"><meta name="tema" content="lgs">'
     f'<meta name="qr" content="https://pdf.mustafaktoriyel.com/k/{PID}/">'
     f'<link rel="stylesheet" href="../sablon.css"><title>Çevre ve Alan – Yeni Nesil Test</title><style>{CSS}</style></head><body>'
     '<div class="baslik-kutusu"><img class="logo-tam" src="../logo-tam.png" alt="mustafaktoriyel"><div><h1>5. Sınıf Matematik<br>'
     'Çevre ve Alan – Yeni Nesil Test</h1><div class="alt">Çevre&nbsp;• Birim kare&nbsp;• Alan&nbsp;• '
     'Kes–birleştir&nbsp;• Problemler</div></div></div>'
     '<div class="bilgi"><span class="a">Adı Soyadı:</span><span class="b">Sınıf:</span><span class="c">No:</span><span class="d">Süre: 40 dk</span></div>'
     '<div class="serit">Bu test <b>20 sorudan</b> oluşmaktadır. Her sorunun yalnızca bir doğru cevabı vardır. '
     'Önce <b>Çevre ve Alan Konu Özetini</b> gözden geçirmen önerilir.</div>'
     f'<div class="bolum">ÇEVRE VE ALAN <span class="t">(Sorular 1–20)</span></div><div class="sorular">{sorular}</div>'
     f'<div style="break-before:page"></div><div class="bolum">CEVAP ANAHTARI</div>{tablo}'
     f'<div class="bolum">KISA ÇÖZÜMLER</div><div class="cozumler">{cozumler}</div></body></html>')
with open(os.path.join(D, 'test.html'), 'w', encoding='utf-8') as f:
    f.write(H)
print(anahtar, 'senaryolu:', senaryolu)
