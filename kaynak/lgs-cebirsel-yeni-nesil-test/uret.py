"""8. Sınıf (LGS) Cebirsel İfadeler ve Özdeşlikler yeni nesil test (20 soru, 4 şık). Kullanım: python3 uret.py  ->  test.html
Her cevap sorunun verilerinden kodla yeniden hesaplanır (cebirsel ifadeler birçok x değerinde karşılaştırılır);
dört şıktan yalnız birinin doğru olduğu assert ile denetlenir."""
import os, re, sys
from collections import Counter
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.dont_write_bytecode = True
from ayt_ozet import TEMALAR

PID = 'lgs-cebirsel-ifadeler-ve-ozdeslikler-yeni-nesil-test'
K, KK, DOLGU, ACIK, KOYU = '#007A91', '#00525F', '#d4eef2', '#ecf9fb', '#222'


def cb(m):
    return re.sub(r'\^(\d)', r'<sup>\1</sup>', m)


def nb(m):
    """satır ortasından bölünmeyen ifade."""
    return f'<span class="us">{cb(m)}</span>'


def deg(f):
    """ifadenin birçok x (ve y) değerindeki sonucu: iki ifade eşit mi diye karşılaştırmak için."""
    return tuple(f(x, y) for x in range(-5, 6) for y in (-3, 2, 5))


# ---------- SVG ----------
def svg(w, h, *g):
    assert w <= 322
    return f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}">{"".join(g)}</svg>'


def yazi(x, y, m, boy=16, renk=KK, hiza='middle'):
    m = re.sub(r'\^(\d)', lambda g_: f'<tspan dy="{-boy * .42:g}" font-size="{boy * .72:g}">{g_[1]}</tspan>'
               f'<tspan dy="{boy * .42:g}">&#8203;</tspan>', m)
    return (f'<text x="{x:g}" y="{y:g}" text-anchor="{hiza}" font-family="DejaVu Sans" font-size="{boy}" '
            f'font-weight="700" fill="{renk}">{m}</text>')


def cz(a, b, c, d, renk=KK, kal=1.6, kesik=False):
    ek = ' stroke-dasharray="5 4"' if kesik else ''
    return f'<line x1="{a:g}" y1="{b:g}" x2="{c:g}" y2="{d:g}" stroke="{renk}" stroke-width="{kal}"{ek}/>'


def dik(x, y, w, h, dolgu=DOLGU, renk=KK, kal=1.6, rx=0):
    return (f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{rx}" fill="{dolgu}" '
            f'stroke="{renk}" stroke-width="{kal}"/>')


def cok(ps, dolgu=DOLGU, renk=KK, kal=1.6):
    return (f'<polygon points="{" ".join(f"{x:g},{y:g}" for x, y in ps)}" fill="{dolgu}" stroke="{renk}" '
            f'stroke-width="{kal}" stroke-linejoin="round"/>')


def olcu(x1, y1, x2, y2):
    g = cz(x1, y1, x2, y2, KOYU, 1.1)
    for x, y in ((x1, y1), (x2, y2)):
        g += cz(x, y - 5, x, y + 5, KOYU, 1.1) if y1 == y2 else cz(x - 5, y, x + 5, y, KOYU, 1.1)
    return g


def ifade(m):
    return f'<div class="ifade">{cb(m)}</div>'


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
    SORU.append(dict(metin=cb(metin), sekil=sekil, sor=cb(sor), sik=[cb(s) for s, _ in siklar], harf='ABCD'[uyan[0]],
                     cozum=cb(cozum), senaryo=senaryo))


def ifadeler(*s):
    """[(yazı, fonksiyon)] -> [(yazı, değer dizisi)]"""
    return [(a, deg(f)) for a, f in s]


# ===== 1 özellikleri verilen ifade =====
kimlik = {2: -2, 1: 7, 0: -4}   # derece: katsayı
s1 = svg(290, 104, dik(8, 6, 274, 92, ACIK, KK, 1.8, 10), yazi(145, 30, 'x^2’li terimin katsayısı: −2', 14),
         yazi(145, 57, 'x’li terimin katsayısı: 7', 14), yazi(145, 84, 'sabit terim: −4', 14))
ekle('Üç terimli bir cebirsel ifadenin özellikleri aşağıdaki kartta yazıyor.', s1, 'Bu ifade hangisidir?',
     ifadeler(('7x^2 − 2x − 4', lambda x, y: 7 * x * x - 2 * x - 4), ('−2x^2 + 7x + 4', lambda x, y: -2 * x * x + 7 * x + 4),
              ('−2x^2 + 7x − 4', lambda x, y: -2 * x * x + 7 * x - 4), ('2x^2 + 7x − 4', lambda x, y: 2 * x * x + 7 * x - 4)),
     deg(lambda x, y: sum(k * x**d for d, k in kimlik.items())),
     'Katsayılar işaretiyle birlikte yazılır: −2x^2 + 7x − 4.', sirali=False)

# ===== 2 üçgenin çevresi =====
s2 = svg(300, 156, cok([(40, 124), (260, 124), (110, 30)], ACIK, KK, 2),
         yazi(150, 147, 'x + 5'), yazi(66, 72, '2x + 1', hiza='end'), yazi(196, 66, '3x − 2', hiza='start'))
ekle('Kenar uzunlukları santimetre cinsinden verilen bir üçgen şekildeki gibidir.', s2,
     'Üçgenin çevresi kaç santimetredir?',
     ifadeler(('10x', lambda x, y: 10 * x), ('6x − 4', lambda x, y: 6 * x - 4), ('6x + 8', lambda x, y: 6 * x + 8),
              ('6x + 4', lambda x, y: 6 * x + 4)),
     deg(lambda x, y: (2 * x + 1) + (3 * x - 2) + (x + 5)), '(2x + 3x + x) + (1 − 2 + 5) = 6x + 4', sirali=False)

# ===== 3 çarpımı verilen kart çifti =====
s3 = svg(180, 66, dik(20, 6, 140, 54, ACIK, KK, 2, 10), yazi(90, 41, '−12a^2', 22))
ekle('İki karttaki ifadeler çarpılınca aşağıdaki ifade elde ediliyor.', s3, 'Bu kartlar hangileri olabilir?',
     ifadeler(('6a ve −2', lambda a, y: 6 * a * -2), ('−4a ve −3a', lambda a, y: (-4 * a) * (-3 * a)),
              ('12a ve −a^2', lambda a, y: 12 * a * -(a * a)), ('3a ve −4a', lambda a, y: (3 * a) * (-4 * a))),
     deg(lambda a, y: -12 * a * a), '3a · (−4a) = (3 · (−4)) · (a · a) = −12a^2', sirali=False)


# ===== 4 toplama piramidi =====
def tugla(x, y, m):
    return dik(x, y, 100, 36, '#fff', KK, 1.8, 6) + yazi(x + 50, y + 24, m, 15)


s4 = svg(314, 122, tugla(107, 4, '?'), tugla(56, 42, ''), tugla(158, 42, ''),
         tugla(5, 80, '2x + 1'), tugla(107, 80, 'x − 3'), tugla(209, 80, '4x'))
alt_ = [lambda x, y: 2 * x + 1, lambda x, y: x - 3, lambda x, y: 4 * x]
ekle('Aşağıdaki piramitte her kutuya, hemen altındaki iki kutuda yazan ifadelerin toplamı yazılacaktır.', s4,
     '“?” yerine hangisi yazılmalıdır?',
     ifadeler(('7x − 2', lambda x, y: 7 * x - 2), ('8x − 5', lambda x, y: 8 * x - 5), ('8x − 2', lambda x, y: 8 * x - 2),
              ('8x + 4', lambda x, y: 8 * x + 4)),
     deg(lambda x, y: (alt_[0](x, y) + alt_[1](x, y)) + (alt_[1](x, y) + alt_[2](x, y))),
     'Orta sıra 3x − 2 ve 5x − 3; toplamları 8x − 5.', sirali=False)

# ===== 5 defter (senaryo) =====
g = [dik(30 + i * 7, 16 - i * 4 + 8, 90, 110, '#fff' if i < 2 else DOLGU, KK, 1.8, 6) for i in range(3)]
g += [yazi(89, 80, 'DEFTER', 14), yazi(89, 148, '4x tane', 16),
      cok([(170, 66), (192, 42), (300, 42), (300, 90), (192, 90)], ACIK, KK, 1.8), '<circle cx="190" cy="66" r="4" fill="#fff" stroke="#00525F" stroke-width="1.6"/>',
      yazi(248, 72, '2x + 3 TL', 16), yazi(236, 114, '(1 defterin fiyatı)', 12)]
s5 = svg(312, 154, *g)
ekle('Bir okul kooperatifinden, tanesi aynı fiyata olan defterlerden alınıyor.', s5, 'Defterler için toplam kaç TL ödenir?',
     ifadeler(('6x + 3', lambda x, y: 6 * x + 3), ('8x + 3', lambda x, y: 8 * x + 3), ('8x^2 + 3', lambda x, y: 8 * x * x + 3),
              ('8x^2 + 12x', lambda x, y: 8 * x * x + 12 * x)), deg(lambda x, y: 4 * x * (2 * x + 3)),
     '4x(2x + 3) = 8x^2 + 12x', senaryo=True, sirali=False)

# ===== 6 hatalı satırı bulma =====
satir = [lambda x: 3 * x * x + 3 * x * -5 + 2 * x + 2 * -5,   # 1. satır
         lambda x: 3 * x * x - 15 * x + 2 * x + 10,           # 2. satır
         lambda x: 3 * x * x - 13 * x + 10]                   # 3. satır
asil = lambda x: (3 * x + 2) * (x - 5)
ilk_hata = next(i for i, f in enumerate(satir, 1) if any(f(x) != asil(x) for x in range(-5, 6)))
s6 = svg(312, 112, dik(6, 4, 300, 104, ACIK, KK, 1.8, 10),
         yazi(18, 31, '1.  3x·x + 3x·(−5) + 2·x + 2·(−5)', 13, KK, 'start'),
         yazi(18, 62, '2.  3x^2 − 15x + 2x + 10', 13, KK, 'start'),
         yazi(18, 93, '3.  3x^2 − 13x + 10', 13, KK, 'start'))
ekle('Ece, (3x + 2)(x − 5) çarpımını üç satırda yapıyor.', s6, 'Ece ilk hatayı nerede yapmıştır?',
     [('1. satır', 1), ('2. satır', 2), ('3. satır', 3), ('Hata yok', 4)], ilk_hata,
     '2 · (−5) = −10 olmalıydı; 2. satırda +10 yazılmış.')

# ===== 7 yelken (senaryo) =====
g = [cok([(92, 8), (92, 130), (262, 130)], ACIK, KK, 2), cz(92, 4, 92, 156, KOYU, 3),
     cok([(40, 146), (280, 146), (250, 172), (70, 172)], DOLGU, KK, 2),
     olcu(78, 8, 78, 130), yazi(68, 76, '3x m', 16, KK, 'end'), yazi(166, 122, '(4x + 6) m', 15),
     dik(92, 118, 12, 12, 'none', KOYU, 1.1)]
s7 = svg(300, 178, *g)
ekle('Bir teknenin dik üçgen biçimindeki yelkeninin dik kenar uzunlukları şekilde verilmiştir.', s7,
     'Yelkenin bir yüzünün alanı kaç metrekaredir?',
     ifadeler(('6x^2 + 9x', lambda x, y: 6 * x * x + 9 * x), ('6x^2 + 6', lambda x, y: 6 * x * x + 6),
              ('12x^2 + 18x', lambda x, y: 12 * x * x + 18 * x), ('7x + 6', lambda x, y: 7 * x + 6)),
     deg(lambda x, y: (3 * x) * (4 * x + 6) // 2), 'Alan = 3x · (4x + 6) : 2 = 3x · (2x + 3) = 6x^2 + 9x', senaryo=True, sirali=False)

# ===== 8 tam kare ile değer hesabı =====
s8 = svg(290, 62, dik(10, 8, 100, 46, '#fff', KK, 1.8, 9), yazi(60, 37, 'x = 92', 16),
         dik(122, 8, 158, 46, ACIK, KK, 1.8, 9), yazi(201, 37, 'x^2 + 16x + 64', 15))
deger8 = 92**2 + 16 * 92 + 64
ekle('Aşağıda bir x değeri ve bir cebirsel ifade verilmiştir.', s8, 'İfadenin bu x değeri için sonucu kaçtır?',
     [('8528', 8528), ('9936', 9936), ('10 000', 10000), ('10 064', 10064)], deger8,
     'x^2 + 16x + 64 = (x + 8)^2; (92 + 8)^2 = 100^2 = 10 000')

# ===== 9 farkın karesinde eksik terim =====
ekle('Aşağıdaki eşitlik her x değeri için doğrudur.', ifade('(3x − 4)^2 = 9x^2 + ▢ + 16'), '▢ yerine hangisi yazılmalıdır?',
     ifadeler(('−24x', lambda x, y: -24 * x), ('−12x', lambda x, y: -12 * x), ('12x', lambda x, y: 12 * x), ('24x', lambda x, y: 24 * x)),
     deg(lambda x, y: (3 * x - 4) ** 2 - 9 * x * x - 16), 'Orta terim: 2 · 3x · (−4) = −24x', sirali=False)

# ===== 10 çerçeve (senaryo) =====
s10 = svg(318, 222, dik(70, 8, 168, 168, DOLGU, KK, 2), dik(112, 50, 84, 84, '#fff', KK, 2), yazi(154, 98, 'resim', 14, '#5f7378'),
          olcu(70, 196, 238, 196), yazi(154, 213, '(x + 4) cm', 15),
          olcu(250, 50, 250, 134), yazi(258, 97, 'x − 4', 14, KK, 'start'))
ekle('Kare biçimindeki bir çerçevenin ortasına kare biçiminde bir resim yerleştirilmiştir. (x &gt; 4)', s10,
     'Resmin dışında kalan boyalı bölgenin alanı kaç santimetrekaredir?',
     ifadeler(('8x', lambda x, y: 8 * x), ('16x', lambda x, y: 16 * x), ('32', lambda x, y: 32),
              ('2x^2 + 32', lambda x, y: 2 * x * x + 32)),
     deg(lambda x, y: (x + 4) ** 2 - (x - 4) ** 2), '(x + 4)^2 − (x − 4)^2 = 16x', senaryo=True, sirali=False)

# ===== 11 sinema (senaryo) =====
g = [cz(60, 18, 252, 18, KK, 6), yazi(156, 12, 'PERDE', 12)]
for i in range(4):
    for j in range(8):
        if j == 6:
            g.append(yazi(71 + j * 24, 44 + i * 22 + (14 if i == 3 else 0), '⋯', 14))
            continue
        g.append(dik(62 + j * 24, 32 + i * 22 + (14 if i == 3 else 0), 18, 15, DOLGU, KK, 1.2, 5))
g += [yazi(156, 110, '⋮', 18), yazi(156, 154, '38 sıra, her sırada 42 koltuk', 13)]
s11 = svg(312, 162, *g)
ekle('Bir salondaki koltuk sayısı, iki kare farkı özdeşliğiyle zihinden hesaplanmak isteniyor.', s11,
     'Aşağıdakilerden hangisi koltuk sayısını verir?',
     [(a, v == 38 * 42) for a, v in (('40^2 − 4^2', 40**2 - 4**2), ('40^2 − 2^2', 40**2 - 2**2),
                                     ('40^2 + 2^2', 40**2 + 2**2), ('42^2 − 38^2', 42**2 - 38**2))], True,
     '38 · 42 = (40 − 2)(40 + 2) = 40^2 − 2^2', senaryo=True, sirali=False)

# ===== 12 ortak çarpan: çarpan olmayan =====
ifd = lambda x, y: 12 * x * x * y - 18 * x * y * y
assert deg(ifd) == deg(lambda x, y: 6 * x * y * (2 * x - 3 * y))
# tam çarpanlar: 6, x, y, (2x − 3y)
ekle('Aşağıdaki ifade çarpanlarına ayrılacaktır.', ifade('12x^2y − 18xy^2'), 'Hangisi bu ifadenin çarpanlarından biri <u>değildir</u>?',
     [('6', False), ('xy', False), ('2x − 3y', False), ('3x − 2y', True)], True,
     '12x^2y − 18xy^2 = 6xy(2x − 3y)', sirali=False)

# ===== 13 a − b ve a² − b² =====
fark, kf = 4, 56
top = [t for t in range(1, 100) for b in range(1, 100) if (b + fark) ** 2 - b * b == kf and t == 2 * b + fark]
assert len(top) == 1
s13 = svg(300, 62, dik(10, 8, 130, 46, '#fff', KK, 1.8, 9), yazi(75, 37, 'a − b = 4', 16),
          dik(160, 8, 130, 46, '#fff', KK, 1.8, 9), yazi(225, 37, 'a^2 − b^2 = 56', 15))
ekle('a ve b sayıları için aşağıdaki iki eşitlik verilmiştir.', s13, 'a + b kaçtır?',
     [('10', 10), ('14', 14), ('52', 52), ('60', 60)], top[0], '(a − b)(a + b) = 56 olduğundan 4 · (a + b) = 56, a + b = 14')

# ===== 14 kenarlara kurulan kareler =====
kenar = [(a, b) for a in range(1, 9) for b in range(1, 9) if 2 * (a + b) == 18 and a * b == 14 and a > b]
assert kenar == [(7, 2)]
# çizim bilerek ölçeksiz: kenar uzunlukları şekilden okunmasın
ox, oy, w_, h_ = 70, 26, 76, 46
g = [dik(ox, oy, w_, h_, '#fff'), dik(ox, oy + h_, w_, w_, DOLGU), dik(ox + w_, oy, h_, h_, DOLGU),
     yazi(ox + w_ / 2, oy + h_ / 2 + 5, 'dikdörtgen', 10.5, '#5f7378'), yazi(ox + w_ / 2, oy - 8, 'a', 17), yazi(ox - 12, oy + h_ / 2 + 5, 'b', 17),
     yazi(ox + w_ / 2, oy + h_ + w_ / 2 + 5, 'kare', 13), yazi(ox + w_ + h_ / 2, oy + h_ / 2 + 5, 'kare', 13)]
s14 = svg(240, 152, *g)
ekle('Çevresi 18 cm, alanı 14 cm^2 olan dikdörtgenin a ve b kenarlarına birer kare çizilmiştir.', s14,
     'İki karenin alanları toplamı kaç santimetrekaredir?',
     [('53', 53), ('67', 67), ('81', 81), ('109', 109)], sum(k * k for k in kenar[0]),
     'a + b = 9; a^2 + b^2 = (a + b)^2 − 2ab = 81 − 28 = 53')

# ===== 15 kare bahçe çiti (senaryo) =====
g = [dik(66, 14, 150, 150, ACIK, KK, 2)]
for i in range(11):
    for x, y in ((66 + i * 15, 14), (66 + i * 15, 164), (66, 14 + i * 15), (216, 14 + i * 15)):
        g.append(dik(x - 3, y - 6, 6, 12, '#fff', KK, 1.3, 2))
g += [yazi(141, 84, 'Alanı (m^2)', 14), yazi(141, 114, '4x^2 + 20x + 25', 15)]
s15 = svg(282, 176, *g)
ekle('Kare biçimindeki bir bahçenin çevresine bir sıra tel çekilecektir. (x &gt; 0)', s15, 'Kaç metre tel gerekir?',
     ifadeler(('2x + 5', lambda x, y: 2 * x + 5), ('4x + 10', lambda x, y: 4 * x + 10), ('8x + 20', lambda x, y: 8 * x + 20),
              ('16x + 100', lambda x, y: 16 * x + 100)),
     deg(lambda x, y: 4 * (2 * x + 5)), '4x^2 + 20x + 25 = (2x + 5)^2; çevre 4 · (2x + 5) = 8x + 20', senaryo=True, sirali=False)
assert deg(lambda x, y: (2 * x + 5) ** 2) == deg(lambda x, y: 4 * x * x + 20 * x + 25)

# ===== 16 dikdörtgenin diğer kenarı =====
s16 = svg(320, 136, dik(20, 10, 236, 88, ACIK, KK, 2), yazi(138, 60, 'Alan: x^2 − 36', 16),
          olcu(20, 112, 256, 112), yazi(138, 129, '?', 17), olcu(270, 10, 270, 98), yazi(277, 59, 'x−6', 13, KK, 'start'))
assert deg(lambda x, y: (x - 6) * (x + 6)) == deg(lambda x, y: x * x - 36)
ekle('Şekildeki dikdörtgenin alanı santimetrekare, kısa kenarı santimetre cinsinden verilmiştir. (x &gt; 6)', s16,
     'Dikdörtgenin çevresi kaç santimetredir?',
     ifadeler(('2x', lambda x, y: 2 * x), ('4x − 24', lambda x, y: 4 * x - 24), ('4x + 12', lambda x, y: 4 * x + 12),
              ('4x', lambda x, y: 4 * x)),
     deg(lambda x, y: 2 * ((x + 6) + (x - 6))), 'x^2 − 36 = (x − 6)(x + 6); çevre 2 · (x + 6 + x − 6) = 4x', sirali=False)

# ===== 17 tam kare için sabit terim =====
tk = [c for c in range(1, 500) if any(all(x * x - 14 * x + c == (x + k) ** 2 for x in range(-3, 4)) for k in range(-30, 31))]
assert len(tk) == 1
ekle('Aşağıdaki ifadenin bir tam kare ifade olması isteniyor.', ifade('x^2 − 14x + ▢'), '▢ yerine hangi sayı yazılmalıdır?',
     [('7', 7), ('14', 14), ('49', 49), ('196', 196)], tk[0], '14x = 2 · x · 7 olduğundan ▢ = 7^2 = 49')

# ===== 18 bahçe değişimi (senaryo) =====
g = [dik(24, 30, 92, 92, DOLGU, KK, 2), yazi(70, 20, 'Eski', 14), yazi(70, 141, 'x', 16), 
     '<path d="M130 76h30" stroke="#007A91" stroke-width="3"/><path d="M172 76l-13 -6v12z" fill="#007A91"/>',
     dik(188, 42, 124, 70, ACIK, KK, 2), yazi(250, 34, 'Yeni', 14), yazi(250, 133, 'x + 3', 15), yazi(250, 82, 'x − 3', 15)]
g.insert(3, yazi(10, 81, 'x', 16))
s18 = svg(318, 154, *g)
ekle('Kenarı x metre olan kare bir oyun alanının bir kenarı 3 m uzatılıyor, diğer kenarı 3 m kısaltılıyor. (x &gt; 3)', s18,
     'Oyun alanının alanı nasıl değişir?',
     [('9 m^2 azalır.', -9), ('6 m^2 azalır.', -6), ('Değişmez.', 0), ('9 m^2 artar.', 9)],
     next(iter({(x + 3) * (x - 3) - x * x for x in range(4, 40)})),
     '(x + 3)(x − 3) = x^2 − 9; alan 9 m^2 azalır.', senaryo=True)

# ===== 19 a + b =====
cozum19 = [(a, b) for a in range(-50, 51) for b in range(-200, 201)
           if all((x + a) ** 2 == x * x + 12 * x + b for x in (-2, 0, 1, 3))]
assert cozum19 == [(6, 36)]
ekle('a ve b birer sayı olmak üzere aşağıdaki eşitlik her x değeri için doğrudur.', ifade('(x + a)^2 = x^2 + 12x + b'),
     'a + b kaçtır?', [('18', 18), ('30', 30), ('42', 42), ('150', 150)], sum(cozum19[0]),
     '2a = 12 ise a = 6 ve b = a^2 = 36; a + b = 42')


# ===== 20 üç eş pano (senaryo) =====
def pano(x):
    return dik(x, 10, 84, 84, DOLGU, KK, 2) + yazi(x + 42, 58, '?', 20)


s20 = svg(312, 132, pano(12), pano(114), pano(216), yazi(156, 122, 'Toplam alan: 3x^2 + 18x + 27', 14))
assert deg(lambda x, y: 3 * (x + 3) ** 2) == deg(lambda x, y: 3 * x * x + 18 * x + 27)
ekle('Üç eş kare panonun birer yüzü boyanacaktır. Boyanacak toplam alan, desimetrekare cinsinden şekilde verilmiştir. (x &gt; 0)', s20,
     'Bir panonun bir kenarı kaç desimetredir?',
     ifadeler(('x + 3', lambda x, y: x + 3), ('x + 9', lambda x, y: x + 9), ('3x + 3', lambda x, y: 3 * x + 3),
              ('3x + 9', lambda x, y: 3 * x + 9)), deg(lambda x, y: x + 3),
     '3x^2 + 18x + 27 = 3(x^2 + 6x + 9) = 3(x + 3)^2; bir pano (x + 3)^2', senaryo=True, sirali=False)

# ---------- denetim ----------
assert len(SORU) == 20
senaryolu = [i for i, z in enumerate(SORU, 1) if z['senaryo']]
assert 6 <= len(senaryolu) <= 7, senaryolu
anahtar = ''.join(z['harf'] for z in SORU)
print(anahtar, Counter(anahtar), 'senaryolu:', senaryolu)
assert Counter(anahtar) == Counter(A=5, B=5, C=5, D=5), Counter(anahtar)
assert not any(anahtar[i] == anahtar[i + 1] == anahtar[i + 2] for i in range(18)), anahtar


# ---------- sayfa ----------
UZUN = set()              # şıklar tek sütun
IKILI = {1, 3, 5, 6, 7, 10, 11, 12, 15, 16, 18}  # şıklar iki sütun


KUCUK = {15: .82, 16: .84, 18: .88, 20: .84}  # sütuna sığması için biraz küçültülen şekiller


def olcek(n, sekil):
    o = KUCUK.get(n, 1)
    return re.sub(r'width="(\d+)" height="(\d+)">', lambda m: f'width="{int(m[1]) * o:g}" height="{int(m[2]) * o:g}">', sekil, count=1)


def soru(n, z):
    k = 1 if n in UZUN else 2 if n in IKILI else 4
    return (f'<div class="soru"><span class="no">{n}</span><p>{z["metin"]}</p>{olcek(n, z["sekil"])}<p>{z["sor"]}</p>'
            f'<div class="siklar" style="grid-template-columns:repeat({k},1fr)">'
            + ''.join(f'<div class="sik"><b>{h})</b> {o}</div>' for h, o in zip('ABCD', z['sik'])) + '</div><div class="alan"><span>İşlem alanın</span></div></div>')


# her sayfa: (sol sütun, sağ sütun) soru numaraları
SAYFA = [((1, 2), (3, 4)), ((5, 6), (7, 8, 9)), ((10, 11), (12, 13, 14)), ((15, 16, 17), (18, 19, 20))]
assert [i for s in SAYFA for c in s for i in c] == list(range(1, 21))


def sayfa(i, sutunlar):
    return (f'<div class="sayfa">{BAS if i == 0 else ""}<div class="iki-s">'
            + ''.join('<div class="sutun">' + ''.join(soru(n, SORU[n - 1]) for n in c) + '</div>' for c in sutunlar)
            + '</div></div>')


tablo = ('<table class="anahtar">' + ''.join(
    '<tr>' + ''.join(f'<th>{i + j + 1}</th>' for j in range(10)) + '</tr><tr>'
    + ''.join(f'<td>{SORU[i + j]["harf"]}</td>' for j in range(10)) + '</tr>' for i in (0, 10)) + '</table>')
cozumler = ''.join(f'<div class="cozum"><b>{i}.</b> {z["cozum"]}</div>' for i, z in enumerate(SORU, 1))

CSS = TEMALAR['lgs'] + '''
.serit{background:var(--mz1);border-left-color:var(--mavi)}
.sayfa{height:966px;display:flex;flex-direction:column}
.sayfa+.sayfa{break-before:page}
.iki-s{flex:1;min-height:0;display:grid;grid-template-columns:1fr 1fr;font-size:13.5px;line-height:1.45}
.sutun{display:flex;flex-direction:column;gap:14px;min-width:0;padding-bottom:4px}
.sutun+.sutun{border-left:1px solid #c4e3e8;padding-left:17px}.sutun:first-child{padding-right:17px}
.soru{margin:0;flex:1 0 auto;display:flex;flex-direction:column}.soru .no{align-self:flex-start}.ifade{margin-right:2px!important}
.alan{flex:1;min-height:30px;margin-top:8px;border:1px dashed #9fc9d1;border-radius:10px;background:#fff radial-gradient(#b4d3d9 1px,transparent 1.2px) 0 0/18px 18px}
.alan span{display:inline-block;background:#fff;padding:1px 8px;border-radius:10px;font-size:11.5px;color:#5f7378}.soru p{margin:0 0 6px}
.soru svg{display:block;flex:none;margin:6px auto 9px;max-width:100%}
.siklar{margin-top:8px;gap:8px 6px;font-size:14.5px}
.sik{white-space:nowrap}
.us{white-space:nowrap}
sup{font-size:.74em}
.ifade{text-align:center;font-size:19px;font-weight:700;color:var(--lacivert);background:var(--mz1);border:1px solid var(--kenar);border-radius:9px;padding:13px 6px;margin:6px 0 9px}
.anahtar{width:calc(100% - 2px)!important}.anahtar th,.anahtar td{border-color:#8fc6cf}
.cozumler{font-size:12.8px;line-height:19px}.cozum{margin-bottom:9px}
body>.serit,body>.bolum,.baslik-kutusu,.sayfa>.serit,.sayfa>.bolum{margin-right:2px}
'''
BAS = ('<div class="baslik-kutusu"><img class="logo-tam" src="../logo-tam.png" alt="mustafaktoriyel"><div><h1>8. Sınıf Matematik<br>'
       '<span style="font-size:16.5px;white-space:nowrap">Cebirsel İfadeler ve Özdeşlikler – Yeni Nesil Test</span></h1>'
       '<div class="alt">Terim ve katsayı&nbsp;• Çarpma&nbsp;• Özdeşlikler&nbsp;• Çarpanlara ayırma</div></div></div>'
       '<div class="bilgi"><span class="a">Adı Soyadı:</span><span class="b">Sınıf:</span><span class="c">No:</span><span class="d">Süre: 30 dk</span></div>'
       '<div class="serit">Bu test <b>20 sorudan</b> oluşmaktadır. Her sorunun yalnızca bir doğru cevabı vardır. '
       'Önce <b>Cebirsel İfadeler ve Özdeşlikler Konu Özetini</b> gözden geçirmen önerilir.</div>'
       '<div class="bolum">CEBİRSEL İFADELER VE ÖZDEŞLİKLER <span class="t">(Sorular 1–20)</span></div>')
H = ('<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8">'
     '<meta name="ust-yazi" content="8. Sınıf Matematik • Cebirsel İfadeler ve Özdeşlikler"><meta name="tema" content="lgs">'
     f'<meta name="qr" content="https://pdf.mustafaktoriyel.com/k/{PID}/">'
     f'<link rel="stylesheet" href="../sablon.css"><title>Cebirsel İfadeler ve Özdeşlikler – Yeni Nesil Test</title><style>{CSS}</style></head><body>'
     + ''.join(sayfa(i, s) for i, s in enumerate(SAYFA))
     + f'<div style="break-before:page"></div><div class="bolum">CEVAP ANAHTARI</div>{tablo}'
     f'<div class="bolum">KISA ÇÖZÜMLER</div><div class="cozumler">{cozumler}</div></body></html>')
with open(os.path.join(D, 'test.html'), 'w', encoding='utf-8') as f:
    f.write(H)
