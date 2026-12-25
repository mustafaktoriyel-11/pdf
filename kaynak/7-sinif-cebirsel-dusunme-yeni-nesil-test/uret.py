"""7. Sınıf Cebirsel İfadeler, Denklem, Eşitsizlik, Algoritma yeni nesil test (20 soru, 4 şık). python3 uret.py -> test.html
Her cevap sorunun verilerinden bağımsız hesaplanır (kesirli aritmetik, tarama, adım adım çalıştırma);
dört şıktan yalnız birinin doğru olduğu assert ile denetlenir."""
import os, sys
from collections import Counter
from fractions import Fraction as Q
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.dont_write_bytecode = True
from ayt_ozet import TEMALAR, kesir

PID = '7-sinif-cebirsel-dusunme-yeni-nesil-test'
K, KK, DOLGU, ACIK, KOYU = '#007A91', '#00525F', '#d4eef2', '#ecf9fb', '#222'
AMBER = '#ffe6a8'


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


NOKTA = [Q(i) for i in (-7, -2, 0, 1, 3, 11)]


def ifade(m):
    return f'<div class="ifade">{m}</div>'


def ayni(f):
    """ifadenin birkaç noktadaki değer dizisi (denklik ölçütü)."""
    return tuple(f(x) for x in NOKTA)


def tek(cozumler):
    assert len(cozumler) == 1, cozumler
    return cozumler[0]


def kume(f):
    """eşitsizliğin çeyrek adımlı taramadaki çözüm kümesi."""
    return frozenset(Q(i, 4) for i in range(-200, 201) if f(Q(i, 4)))


# ===== 1 katsayılar =====
terimler = [(6, 'm'), (-2, 'n'), (5, '')]
carpim = 1
for kat, _ in terimler:
    carpim *= kat
ekle('Aşağıdaki cebirsel ifade veriliyor.', ifade('6m − 2n + 5'),
     'm’nin katsayısı, n’nin katsayısı ve sabit terimin çarpımı kaçtır?',
     [('−70', -70), ('−60', -60), ('9', 9), ('60', 60)], carpim, '6 · (−2) · 5 = −60')

# ===== 2 benzer terim kartları =====
kartlar = [('3x', 'x', '3y', 'y'), ('5a', 'a', '−2a', 'a'), ('4', '', '−9', ''), ('7k', 'k', '7', ''), ('−m', 'm', '6m', 'm')]
g = []
for i, (a, _, b, __) in enumerate(kartlar):
    x, y = (6 + i * 104, 4) if i < 3 else (58 + (i - 3) * 104, 66)
    g.append(dik(x, y, 96, 52, '#fff', KK, 1.8, 9) + yazi(x + 48, y + 33, f'{a} ; {b}', 17))
ekle('Her kartta iki terim yazılıdır.', svg(316, 122, *g), 'Kaç kartta yazan iki terim benzer terimdir?',
     [('1', 1), ('2', 2), ('3', 3), ('4', 4)], sum(1 for _, a, __, b in kartlar if a == b),
     '5a ; −2a, 4 ; −9 ve −m ; 6m benzerdir: 3 kart.')

# ===== 3 üçgenin çevresi =====
kenar = [lambda x: 2 * x + 1, lambda x: 3 * x - 2, lambda x: x + 5]
s3 = svg(320, 168, cok([(70, 136), (250, 136), (120, 24)], ACIK, KK, 2),
         yazi(160, 158, '3x − 2', 16), yazi(86, 78, '2x + 1', 16, KK, 'end'), yazi(196, 72, 'x + 5', 16, KK, 'start'))
ekle('Kenar uzunlukları santimetre cinsinden verilen bir üçgen şekildeki gibidir.', s3,
     'Üçgenin çevresi kaç santimetredir?',
     [('6x + 4', ayni(lambda x: 6 * x + 4)), ('6x + 8', ayni(lambda x: 6 * x + 8)),
      ('5x + 4', ayni(lambda x: 5 * x + 4)), ('6x − 4', ayni(lambda x: 6 * x - 4))],
     ayni(lambda x: sum(f(x) for f in kenar)), '(2x + 3x + x) + (1 − 2 + 5) = 6x + 4', sirali=False)

# ===== 4 kesirle çarpma ve çıkarma =====
ekle('Aşağıdaki işlem veriliyor.', ifade(kesir(1, 2) + ' (8x + 6) − (x − 5)'), 'İşlemin sonucu hangisidir?',
     [(s, ayni(f)) for s, f in (('3x − 2', lambda x: 3 * x - 2), ('5x + 8', lambda x: 5 * x + 8),
                                ('7x + 11', lambda x: 7 * x + 11), ('3x + 8', lambda x: 3 * x + 8))],
     ayni(lambda x: Q(1, 2) * (8 * x + 6) - (x - 5)), '4x + 3 − x + 5 = 3x + 8', sirali=False)

# ===== 5 fidanlık (senaryo) =====
g = []
for i in range(4):
    y = 6 + i * 32
    g.append(dik(8, y, 200, 26, ACIK, KK, 1.4, 6))
    for j in range(5):
        px = 26 + j * 22
        g.append(cz(px, y + 21, px, y + 11, '#7a5a20', 2) + daire(px, y + 9, 6, '#8fd0a8', '#12894f', 1.2))
    g.append(yazi(150, y + 18, '…', 15) + yazi(214, y + 18, '2x − 3 fidan', 12, KK, 'start'))
ekle('Bir fidanlığa her birinde 2x − 3 fidan olan 4 sıra dikiliyor. Fidanlardan 5 tanesi kuruyor.',
     svg(322, 134, *g).replace('width="322" height="134"', 'width="274" height="114"'),
     'Kurumayan fidan sayısını veren ifade hangisidir?',
     [(s, ayni(f)) for s, f in (('8x − 8', lambda x: 8 * x - 8), ('8x − 17', lambda x: 8 * x - 17),
                                ('8x − 12', lambda x: 8 * x - 12), ('6x − 17', lambda x: 6 * x - 17))],
     ayni(lambda x: sum(2 * x - 3 for _ in range(4)) - 5), '4(2x − 3) − 5 = 8x − 12 − 5 = 8x − 17',
     senaryo=True, sirali=False)

# ===== 6 denk olmayan =====
hedef = ayni(lambda x: 6 * x - 12)
ekle('6x − 12 ifadesi farklı biçimlerde yazılmak isteniyor.', '', 'Aşağıdakilerden hangisi bu ifadeye denk <u>değildir</u>?',
     [(s, ayni(f) != hedef) for s, f in (('6(x − 2)', lambda x: 6 * (x - 2)), ('3(2x − 4)', lambda x: 3 * (2 * x - 4)),
                                         ('−3(2x − 4)', lambda x: -3 * (2 * x - 4)), ('−2(6 − 3x)', lambda x: -2 * (6 - 3 * x)))],
     True, '−3(2x − 4) = −6x + 12 olur; diğerleri 6x − 12’ye eşittir.', sirali=False)

# ===== 7 verilen köke uyan denklem =====
denk7 = [('5x − 7 = 28', lambda x: 5 * x - 7 == 28), ('3x + 4 = 28', lambda x: 3 * x + 4 == 28),
         ('2x − 1 = 15', lambda x: 2 * x - 1 == 15), ('4x + 5 = 30', lambda x: 4 * x + 5 == 30)]
ekle('Bir denklemin çözümü x = 7’dir.', '', 'Bu denklem aşağıdakilerden hangisi olabilir?',
     [(s, f(7)) for s, f in denk7], True, '5 · 7 − 7 = 28 olur; diğerlerinde x = 7 eşitliği sağlamaz.', sirali=False)


# ===== 8 sayı makinesi =====
def kutucuk(x, ic, dolgu=ACIK):
    return dik(x, 16, 66, 52, dolgu, KK, 1.8, 9) + yazi(x + 33, 49, ic, 19)


def okc(x):
    return cz(x, 42, x + 16, 42, KK, 2) + f'<path d="M{x + 22} 42l-9 -5v10z" fill="{KK}"/>'


s8 = svg(318, 84, kutucuk(2, 'x', '#fff'), okc(70), kutucuk(94, '× 3', DOLGU), okc(162), kutucuk(186, '+ 8', DOLGU),
         okc(254), yazi(298, 49, '35', 21))
ekle('Bir sayı makinesine x sayısı atılınca 35 çıkıyor.', s8, 'x kaçtır?',
     [('7', 7), ('9', 9), ('11', 11), ('27', 27)], tek([x for x in range(-200, 201) if x * 3 + 8 == 35]),
     '3x + 8 = 35, 3x = 27, x = 9')

# ===== 9 eşit çevreler =====
s9 = svg(320, 150, dik(24, 24, 96, 96, ACIK, KK, 2), yazi(72, 143, 'x + 3', 16),
         cok([(170, 120), (306, 120), (238, 2)], DOLGU, KK, 2), yazi(238, 143, '2x − 2', 16))
ekle('Şekildeki karenin ve eşkenar üçgenin çevreleri eşittir. Birer kenar uzunlukları santimetre cinsinden altlarında yazılıdır.',
     s9 + '<div class="not2">Şekiller ölçekli değildir.</div>', 'x kaçtır?',
     [('5', 5), ('7', 7), ('8', 8), ('9', 9)], tek([x for x in range(2, 101) if 4 * (x + 3) == 3 * (2 * x - 2)]),
     '4(x + 3) = 3(2x − 2), 4x + 12 = 6x − 6, x = 9')


# ===== 10 sinema (senaryo) =====
def bilet(x):
    return dik(x, 14, 62, 44, AMBER, '#a86400', 1.6, 6) + yazi(x + 31, 34, 'BİLET', 12) + yazi(x + 31, 51, '? TL', 13)


s10 = svg(322, 112, bilet(4), bilet(72), bilet(140),
          cok([(230, 26), (282, 26), (274, 72), (238, 72)], '#fff', KK, 1.8), daire(243, 22, 9, AMBER, '#a86400'),
          daire(257, 18, 10, AMBER, '#a86400'), daire(270, 22, 9, AMBER, '#a86400'), yazi(256, 55, 'mısır', 12),
          yazi(256, 92, '45 TL', 15), yazi(105, 98, 'Toplam ödenen: 405 TL', 14))
ekle('Üç arkadaş aynı fiyattan birer sinema bileti ve ortaklaşa bir kova mısır alıyor.', s10, 'Bir bilet kaç liradır?',
     [('90', 90), ('105', 105), ('120', 120), ('135', 135)], tek([b for b in range(1, 1000) if 3 * b + 45 == 405]),
     '3b + 45 = 405, 3b = 360, b = 120', senaryo=True)


# ===== 11 kumbara (senaryo) =====
def kumbara(x, ad, var, hafta):
    return (dik(x, 22, 138, 92, ACIK, KK, 2, 24) + dik(x + 48, 16, 42, 7, KK, KK, 1, 3)
            + yazi(x + 69, 46, ad, 15) + yazi(x + 69, 72, f'Şimdi: {var} TL', 13) + yazi(x + 69, 96, f'Haftada: {hafta} TL', 12.5))


ece, can = (240, 30), (90, 55)
ekle('Ece ve Can her hafta kumbaralarına şekilde yazan miktarda para atıyor.',
     svg(316, 120, kumbara(8, 'Ece', *ece), kumbara(168, 'Can', *can)), 'Kaç hafta sonra kumbaralardaki paralar eşit olur?',
     [('3', 3), ('4', 4), ('5', 5), ('6', 6)],
     tek([h for h in range(0, 200) if ece[0] + h * ece[1] == can[0] + h * can[1]]),
     '240 + 30h = 90 + 55h, 150 = 25h, h = 6', senaryo=True)

# ===== 12 sayı doğrusu =====
X = lambda v: 40 + (v + 1) * 40
g = [cz(14, 34, 306, 34, KOYU, 1.6)]
for v in range(-1, 6):
    g.append(cz(X(v), 28, X(v), 40, KOYU, 1.4) + yazi(X(v), 62, str(v).replace('-', '−'), 13, KOYU))
g.append(cz(X(3), 34, 20, 34, K, 6) + f'<path d="M8 34l13 -8v16z" fill="{K}"/>' + daire(X(3), 34, 8, '#fff', K, 3))
ekle('Sayı doğrusunda bir eşitsizliğin çözümü gösterilmiştir.', svg(312, 70, *g),
     'Çözümü bu olan eşitsizlik hangisidir?',
     [('x − 1 &lt; 2', kume(lambda x: x - 1 < 2)), ('x + 4 ≤ 7', kume(lambda x: x + 4 <= 7)),
      ('x + 2 &gt; 5', kume(lambda x: x + 2 > 5)), ('3x ≥ 9', kume(lambda x: 3 * x >= 9))],
     kume(lambda x: x < 3), 'Sayı doğrusu x &lt; 3’ü gösterir; x − 1 &lt; 2 eşitsizliğinin çözümü de x &lt; 3’tür.', sirali=False)

# ===== 13 köprü (senaryo) =====
g = [dik(6, 98, 310, 12, DOLGU, KK, 1.6), cz(40, 110, 40, 132, KK, 5), cz(280, 110, 280, 132, KK, 5),
     dik(70, 46, 100, 40, AMBER, '#a86400', 1.8, 4), yazi(120, 71, 'koliler', 13),
     dik(170, 56, 42, 30, '#fff', KK, 1.8, 5), daire(95, 88, 10, '#fff'), daire(188, 88, 10, '#fff'),
     cz(266, 76, 266, 98, KOYU, 3), daire(266, 42, 32, '#fff', '#d02a2a', 5), yazi(266, 40, '3,5', 16, KOYU), yazi(266, 57, 'ton', 13, KOYU)]
ekle('Bir köprüden en çok 3,5 tonluk araç geçebiliyor. Boş hâli 2 ton olan bir kamyonete, her biri 50 kg olan koliler yükleniyor.',
     svg(322, 136, *g).replace('width="322" height="136"', 'width="262" height="111"'), 'Kamyonet bu köprüden en çok kaç koliyle geçebilir?',
     [('20', 20), ('30', 30), ('40', 40), ('70', 70)], max(n for n in range(0, 500) if 2000 + 50 * n <= 3500),
     '2000 + 50n ≤ 3500, n ≤ 30', senaryo=True)

# ===== 14 çözümdeki ilk hata =====
asil = kume(lambda x: -4 * x + 3 > 19)
adimlar = [('−4x &gt; 19 − 3', lambda x: -4 * x > 19 - 3), ('−4x &gt; 16', lambda x: -4 * x > 16),
           ('x &gt; −4', lambda x: x > -4), ('x = 0 çözümdür.', lambda x: x > -4)]
ilk_hata = next(i for i, (_, f) in enumerate(adimlar, 1) if kume(f) != asil)
ekle('Deniz, −4x + 3 &gt; 19 eşitsizliğini adım adım çözüyor.',
     '<div class="kod" style="line-height:20px;padding:7px 16px">' + '<br>'.join(f'<b>{i}. adım:</b> {m}' for i, (m, _) in enumerate(adimlar, 1)) + '</div>',
     'Deniz ilk hatayı kaçıncı adımda yapmıştır?',
     [(f'{i}', i) for i in range(1, 5)], ilk_hata,
     '−4’e bölünce yön değişir: 3. adım x &lt; −4 olmalıydı.')

# ===== 15 en büyük tam sayı =====
ekle('Aşağıdaki eşitsizlik veriliyor.', ifade('6x − 5 &lt; 2x + 19'), 'Eşitsizliği sağlayan en büyük tam sayı kaçtır?',
     [('5', 5), ('6', 6), ('7', 7), ('8', 8)], max(x for x in range(-100, 101) if 6 * x - 5 < 2 * x + 19),
     '4x &lt; 24, x &lt; 6; en büyük tam sayı 5')

# ===== 16 her zaman tek =====
ifd = [('4k + 2', lambda k: 4 * k + 2), ('2k + 4', lambda k: 2 * k + 4), ('8k', lambda k: 8 * k), ('6k + 3', lambda k: 6 * k + 3)]
ekle('k bir tam sayıdır.', '', 'Aşağıdakilerden hangisi her k için tek sayıdır?',
     [(s, all(f(k) % 2 == 1 for k in range(-50, 51))) for s, f in ifd], True,
     '6k + 3 = 2(3k + 1) + 1 biçimindedir; diğerleri çifttir.', sirali=False)

# ===== 17 takvimde 2×2 kare =====
g = []
for t in range(1, 22):
    sat, sut = divmod(t - 1, 7)
    x, y = 36 + sut * 36, 6 + sat * 30
    g.append(dik(x, y, 36, 30, AMBER if t in (3, 4, 10, 11) else '#fff', KK, 1.2) + yazi(x + 18, y + 20, str(t), 13, KOYU))
bloklar = [(n, n + 1, n + 7, n + 8) for n in range(1, 100) if (n - 1) % 7 < 6]
ekle('Bir takvimde 2 × 2’lik kare içine dört tarih alınıyor. Şekilde örnek bir kare boyanmıştır.', svg(322, 100, *g),
     'Sol üstteki tarih n ise dört tarihin toplamı her zaman hangisine tam bölünür?',
     [(str(b), all(sum(k) % b == 0 for k in bloklar)) for b in (3, 4, 5, 8)], True,
     'n + (n + 1) + (n + 7) + (n + 8) = 4n + 16 = 4(n + 4)', sirali=False)


# ===== 18 akış şeması =====
def asagi(x, y1, y2):
    return cz(x, y1, x, y2 - 6, KK, 1.8) + f'<path d="M{x} {y2}l-5 -9h10z" fill="{KK}"/>'


g = [dik(100, 2, 100, 28, DOLGU, KK, 1.6, 14) + yazi(150, 21, 'Başla', 13), asagi(150, 30, 46),
     dik(95, 46, 110, 30, '#fff') + yazi(150, 66, 'n = 4', 14), asagi(150, 76, 96),
     cok([(150, 96), (228, 122), (150, 148), (72, 122)], AMBER, '#a86400'), yazi(150, 127, 'n &lt; 50 mi?', 13, KOYU),
     cz(228, 122, 266, 122, KK, 1.8), yazi(246, 114, 'Evet', 12), asagi(266, 122, 168),
     dik(214, 168, 104, 32, '#fff') + yazi(266, 189, 'n = 2n + 3', 13),
     cz(266, 200, 266, 214, KK, 1.8), cz(266, 214, 320, 214, KK, 1.8), cz(320, 214, 320, 86, KK, 1.8),
     cz(320, 86, 156, 86, KK, 1.8), f'<path d="M150 86l10 -5v10z" fill="{KK}"/>',
     cz(72, 122, 52, 122, KK, 1.8), yazi(56, 114, 'Hayır', 12), asagi(52, 122, 168),
     cok([(14, 168), (104, 168), (92, 200), (2, 200)], '#fff') + yazi(53, 189, 'n’yi yaz', 13), asagi(52, 200, 226),
     dik(4, 226, 96, 28, DOLGU, KK, 1.6, 14) + yazi(52, 245, 'Bitir', 13)]
n = 4
while n < 50:
    n = 2 * n + 3
ekle('Aşağıdaki akış şeması çalıştırılıyor.', svg(322, 258, *g).replace('width="322" height="258"', 'width="294" height="236"'), 'Yazılan sayı kaçtır?',
     [('11', 11), ('25', 25), ('53', 53), ('109', 109)], n, '4 → 11 → 25 → 53; 53 &lt; 50 olmadığı için 53 yazılır.')


# ===== 19 otopark (senaryo) =====
def ucret(s):
    if s <= 2:
        return 60
    return 60 + (s - 2) * 25


kod = ('<div class="kod"><b>BAŞLA</b><br>s: kalınan süre (saat)<br><b>EĞER</b> s ≤ 2 <b>ise</b><br>&emsp;&emsp;ücret = 60<br>'
       '<b>DEĞİLSE</b><br>&emsp;&emsp;ücret = 60 + (s − 2) × 25<br>ücreti yaz<br><b>BİTİR</b></div>')
ekle('Bir otopark, ücreti (TL) tam saat üzerinden aşağıdaki sözde koda göre hesaplıyor.', kod,
     '185 TL ödeyen bir sürücü otoparkta kaç saat kalmıştır?',
     [('4', 4), ('5', 5), ('6', 6), ('7', 7)], tek([s for s in range(1, 100) if ucret(s) == 185]),
     '60 + (s − 2) · 25 = 185, s − 2 = 5, s = 7', senaryo=True)


# ===== 20 bisiklet (senaryo) =====
def tarife(x, ad, a, b, dolgu):
    return (dik(x, 6, 148, 78, dolgu, KK, 1.8, 10) + yazi(x + 74, 29, ad + ' tarifesi', 14)
            + yazi(x + 74, 52, a, 12) + yazi(x + 74, 73, b, 12))


ekle('Bir bisiklet kiralama durağında iki tarife vardır. Süre tam dakika olarak ölçülür.',
     svg(316, 90, tarife(6, 'A', 'Açılış: 40 TL', 'Dakikası: 3 TL', ACIK), tarife(162, 'B', 'Açılış ücreti yok', 'Dakikası: 5 TL', '#fff')),
     'A tarifesinin B’den ucuz olması için bisiklet en az kaç dakika kullanılmalıdır?',
     [('21', 21), ('22', 22), ('40', 40), ('41', 41)], min(d for d in range(1, 1000) if 40 + 3 * d < 5 * d),
     '40 + 3d &lt; 5d, d &gt; 20; en az 21 dakika', senaryo=True)


# kolaydan zora, sütunlar dolu olacak sıra
SORU[:] = [SORU[i - 1] for i in (1, 2, 7, 3, 4, 16, 5, 6, 8, 12, 9, 10, 11, 13, 14, 15, 17, 18, 19, 20)]

# ---------- denetim ----------
assert len(SORU) == 20
senaryolu = [i for i, z in enumerate(SORU, 1) if z['senaryo']]
assert 6 <= len(senaryolu) <= 7, senaryolu
anahtar = ''.join(z['harf'] for z in SORU)
assert Counter(anahtar) == Counter(A=5, B=5, C=5, D=5), Counter(anahtar)
assert not any(anahtar[i] == anahtar[i + 1] == anahtar[i + 2] for i in range(18)), anahtar


# ---------- sayfa ----------
def soru(n, z):
    k = 2 if n in (3, 4, 5, 6, 7, 8, 10) else 4
    return (f'<div class="soru" style="padding-bottom:{PAD.get(n, 0)}px"><span class="no">{n}</span><p>{z["metin"]}</p>{z["sekil"]}<p>{z["sor"]}</p>'
            f'<div class="siklar" style="grid-template-columns:repeat({k},1fr)">'
            + ''.join(f'<div class="sik"><b>{h})</b> {o}</div>' for h, o in zip('ABCD', z['sik'])) + '</div></div>')


KIR = (4, 7, 11, 14, 18)
# soru altı boşluk (px): sütunlar dengeli dolsun
PAD = {1: 44, 2: 44, 4: 24, 5: 24, 7: 30, 8: 30, 9: 30, 11: 66, 12: 66, 14: 13, 15: 13, 16: 13, 18: 10, 19: 10}
sorular = ''.join(('<div style="break-after:column"></div>' if i in KIR else '') + soru(i, z) for i, z in enumerate(SORU, 1))
tablo = ('<table class="anahtar">' + ''.join(
    '<tr>' + ''.join(f'<th>{i + j + 1}</th>' for j in range(10)) + '</tr><tr>'
    + ''.join(f'<td>{SORU[i + j]["harf"]}</td>' for j in range(10)) + '</tr>' for i in (0, 10)) + '</table>')
cozumler = ''.join(f'<div class="cozum"><b>{i}.</b> {z["cozum"]}</div>' for i, z in enumerate(SORU, 1))

CSS = TEMALAR['lgs'] + '''
.not2{font-size:11.5px;color:#5f7378;text-align:center;margin:-4px 0 8px}
.kod{background:var(--mz1);border:1px solid var(--kenar);border-radius:9px;padding:9px 16px;margin:6px 0 9px;font-size:13.5px;line-height:21px;color:var(--lacivert)}
.serit{background:var(--mz1);border-left-color:var(--mavi)}
.sorular{column-rule-color:#c4e3e8;font-size:13.5px;line-height:1.45;height:auto}
.soru{margin:0;padding-bottom:22px}.soru p{margin:0 0 6px}
.soru svg{display:block;margin:6px auto 9px}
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
     '<meta name="ust-yazi" content="7. Sınıf Matematik • Cebirsel Düşünme"><meta name="tema" content="lgs">'
     f'<meta name="qr" content="https://pdf.mustafaktoriyel.com/k/{PID}/">'
     f'<link rel="stylesheet" href="../sablon.css"><title>Cebir ve Algoritma – Yeni Nesil Test</title><style>{CSS}</style></head><body>'
     '<div class="baslik-kutusu"><img class="logo-tam" src="../logo-tam.png" alt="mustafaktoriyel"><div><h1>7. Sınıf Matematik<br>'
     'Cebir ve Algoritma – Yeni Nesil Test</h1><div class="alt">Cebirsel ifadeler&nbsp;• Denklemler&nbsp;• Eşitsizlikler&nbsp;• '
     'İspat&nbsp;• Algoritma</div></div></div>'
     '<div class="bilgi"><span class="a">Adı Soyadı:</span><span class="b">Sınıf:</span><span class="c">No:</span><span class="d">Süre: 40 dk</span></div>'
     '<div class="serit">Bu test <b>20 sorudan</b> oluşmaktadır. Her sorunun yalnızca bir doğru cevabı vardır. '
     'Önce <b>Cebir ve Algoritma Konu Özetini</b> gözden geçirmen önerilir.</div>'
     f'<div class="bolum">CEBİRSEL İFADELER VE ALGORİTMA <span class="t">(Sorular 1–20)</span></div><div class="sorular">{sorular}</div>'
     f'<div style="break-before:page"></div><div class="bolum">CEVAP ANAHTARI</div>{tablo}'
     f'<div class="bolum">KISA ÇÖZÜMLER</div><div class="cozumler">{cozumler}</div></body></html>')
with open(os.path.join(D, 'test.html'), 'w', encoding='utf-8') as f:
    f.write(H)
print(anahtar, 'senaryolu:', senaryolu)
