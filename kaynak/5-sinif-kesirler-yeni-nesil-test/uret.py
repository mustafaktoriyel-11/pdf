"""5. Sınıf Kesirler, Ondalık Gösterim ve Yüzde yeni nesil test (20 soru, 4 şık). Kullanım: python3 uret.py  ->  test.html
Her cevap sorunun verilerinden (şekli çizen listeler) kesirli (tam) aritmetikle yeniden hesaplanır; yalnız bir şık doğrudur."""
import os, re, sys, math
from collections import Counter
from fractions import Fraction as Q
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.dont_write_bytecode = True
from ayt_ozet import TEMALAR, kesir as k

PID = '5-sinif-kesirler-yeni-nesil-test'
K, KK, DOLGU, ACIK, KOYU = '#007A91', '#00525F', '#d4eef2', '#ecf9fb', '#222'
BOYA, AMBER = '#6cc6d4', '#a86400'


def tk(t, a, b):
    return f'<span class="tk">{t}{k(a, b)}</span>'


def ks(a, b):
    """(yazı, değer) kesir şıkkı."""
    return k(a, b), Q(a, b)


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


def sk(x, y, a, b, renk=KK, boy=17):
    """SVG kesri; y kesir çizgisinin yüksekliği."""
    w = max(len(str(a)), len(str(b))) * boy * .34 + 4
    return yazi(x, y - boy * .28, a, boy, renk) + cz(x - w, y, x + w, y, renk, 2) + yazi(x, y + boy * .98, b, boy, renk)


def dilim(cx, cy, r, i, n, dolgu, renk=KK, kal=1.5):
    a, b = [2 * math.pi * t / n - math.pi / 2 for t in (i, i + 1)]
    return (f'<path d="M{cx} {cy}L{cx+r*math.cos(a):.2f} {cy+r*math.sin(a):.2f}A{r} {r} 0 0 1 '
            f'{cx+r*math.cos(b):.2f} {cy+r*math.sin(b):.2f}Z" fill="{dolgu}" stroke="{renk}" stroke-width="{kal}"/>')


# ===== 1 apartman pencereleri =====
ISIK = {(0, 1), (0, 3), (1, 0), (2, 2), (2, 3)}
pencere = [(r, c) for r in range(3) for c in range(4)]
g = [cok([(66, 30), (156, 4), (246, 30)], '#b9dfe6'), dik(72, 30, 168, 142, ACIK)]
for r, c in pencere:
    x, y = 82 + c * 39, 40 + r * 36
    g.append(dik(x, y, 31, 28, '#ffd24d' if (r, c) in ISIK else '#47656c', KK, 1.6, 3))
    g.append(cz(x + 15.5, y, x + 15.5, y + 28, KK, 1.2))
g.append(dik(141, 146, 30, 26, '#8a5a2b'))
ekle('Bir apartmanın ön yüzünde eş pencereler vardır. Sarı pencerelerin ışığı yanıyor.', svg(312, 178, *g),
     'Işığı yanan pencereler, tüm pencerelerin kaçta kaçıdır?',
     [ks(5, 12), ks(7, 12), ks(5, 7), ks(12, 5)], Q(len(ISIK), len(pencere)),
     f'{len(pencere)} pencereden {len(ISIK)} tanesi yanıyor: {k(5, 12)}')

# ===== 2 altıgen parçaları =====
def ucgen(x, y, ters=False, dolgu=BOYA):
    ps = [(x, y), (x + 34, y), (x + 17, y + 29)] if ters else [(x, y + 29), (x + 34, y + 29), (x + 17, y)]
    return cok(ps, dolgu)


def altigen(cx, cy, r, dolgu):
    p = [(cx + r * math.cos(math.pi / 3 * i), cy + r * math.sin(math.pi / 3 * i)) for i in range(6)]
    return ''.join(cok([(cx, cy), p[i], p[(i + 1) % 6]], dolgu) for i in range(6))


PARCA = [(118 + (i % 4) * 46 + (i // 4) * 10, 8 + (i // 4) * 40, i % 3 == 1) for i in range(11)]
g = [altigen(52, 50, 44, '#fff'), yazi(52, 114, '1 bütün', 13)] + [ucgen(*p) for p in PARCA]
ekle('Bir altıgen, 6 eş üçgen parçadan oluşuyor. Ece’nin elinde bu parçalardan aşağıdaki kadar vardır.', svg(318, 126, *g),
     'Ece’nin elindeki parçaların tamamını hangi sayı gösterir?',
     [(k(5, 6), Q(5, 6)), (tk(1, 1, 6), Q(7, 6)), (tk(1, 4, 6), Q(10, 6)), (tk(1, 5, 6), Q(11, 6))],
     Q(len(PARCA), 6), f'11 parça = 6 parça (1 bütün) ve 5 parça: {tk(1, 5, 6)}')

# ===== 3 sayı doğrusunda bileşik kesir =====
BAS, BOL, SIRA = 2, 5, 3
X = lambda v: 26 + (float(v) - 1) * 90
g = [cz(10, 46, 304, 46, KOYU, 1.8), '<path d="M314 46l-10 -5v10z" fill="#222"/>']
for t in (1, 2, 3, 4):
    g.append(cz(X(t), 34, X(t), 58, KOYU, 2) + yazi(X(t), 78, str(t), 16))
g += [cz(X(BAS + Q(i, BOL)), 40, X(BAS + Q(i, BOL)), 52, KOYU, 1.2) for i in range(1, BOL)]
xk = X(BAS + Q(SIRA, BOL))
g.append(daire(xk, 46, 6, AMBER, AMBER) + yazi(xk, 24, 'K', 17, AMBER))
ekle('Sayı doğrusunda 2 ile 3 arası eş parçalara ayrılmıştır.', svg(316, 86, *g),
     'K noktasını gösteren bileşik kesir hangisidir?',
     [ks(3, 5), ks(8, 5), ks(13, 5), ks(23, 5)], BAS + Q(SIRA, BOL),
     f'K noktası {tk(2, 3, 5)} sayısıdır; 2 bütün 10 tane {k(1, 5)} eder, 10 + 3 = 13: {k(13, 5)}')

# ===== 4 denk olmayan kart =====
kartlar = [(2, 3), (12, 18), (8, 12), (18, 30)]
g = []
for i, (a, b) in enumerate(kartlar):
    x = 10 + i * 76
    g.append(dik(x, 6, 68, 70, '#fff', KK, 1.8, 9) + sk(x + 34, 40, a, b, KK, 20))
ekle(f'{k(24, 36)} kesrine denk kesirler kartlara yazılmak isteniyor. Kartlardan biri yanlıştır.', svg(312, 82, *g),
     'Yanlış kart hangisidir?', [(k(a, b), Q(a, b) != Q(24, 36)) for a, b in kartlar], True,
     f'{k(24, 36)} = {k(2, 3)}; fakat {k(18, 30)} = {k(3, 5)} olur.', sirali=False)

# ===== 5 kesir makinesi =====
GIREN, CIKAN, YENI = (3, 8), (15, 40), (5, 6)
kat = CIKAN[0] // GIREN[0]
assert (GIREN[0] * kat, GIREN[1] * kat) == CIKAN
def makine(y, giren, cikan):
    g = [dik(8, y, 62, 56, '#fff', KK, 1.8, 8), sk(39, y + 28, *giren, KK, 17),
         cz(74, y + 28, 100, y + 28, KOYU, 2), f'<path d="M106 {y+28}l-10 -5v10z" fill="#222"/>',
         dik(110, y + 2, 96, 52, DOLGU, KK, 2, 12), yazi(158, y + 33, 'MAKİNE', 13),
         cz(210, y + 28, 236, y + 28, KOYU, 2), f'<path d="M242 {y+28}l-10 -5v10z" fill="#222"/>',
         dik(246, y, 62, 56, '#fff', KK, 1.8, 8)]
    g.append(sk(277, y + 28, *cikan, KK, 17) if cikan else yazi(277, y + 37, '?', 24, AMBER))
    return ''.join(g)
ekle('Bir makine, içine atılan her kesri aynı sayıyla genişletiyor.', svg(316, 132, makine(4, GIREN, CIKAN), makine(72, YENI, None)),
     'Soru işaretinin yerine hangi kesir gelmelidir?',
     [ks(10, 30), ks(25, 30), ks(37, 38), ks(25, 6)], Q(YENI[0] * kat, YENI[1] * kat),
     f'Makine {kat} ile genişletiyor: {k("5 × 5", "6 × 5")} = {k(25, 30)}')

# ===== 6 fiyat etiketi (senaryo) =====
LIRA, KURUS = 3, 5
g = [cok([(70, 30), (104, 6), (246, 6), (246, 86), (104, 86), (70, 62)], ACIK, KK, 2), daire(98, 46, 7, '#fff'),
     yazi(176, 40, f'{LIRA} lira {KURUS} kuruş', 17), yazi(176, 68, '▢ TL', 19, AMBER)]
ekle('Kırtasiyedeki bir silginin etiketine fiyatı virgülle yazılacaktır. 1 lira 100 kuruştur.', svg(316, 92, *g),
     '▢ yerine hangi sayı yazılmalıdır?',
     [('3,05', Q('3.05')), ('3,50', Q('3.50')), ('30,50', Q('30.50')), ('35,00', Q(35))], LIRA + Q(KURUS, 100),
     f'5 kuruş, liranın {k(5, 100)} kadarıdır: 3,05 TL', senaryo=True)

# ===== 7 yanlış eşleştirme =====
es = [('K', 3, 10, '0,3'), ('L', 3, 100, '0,03'), ('M', 30, 100, '0,30'), ('N', 13, 10, '0,13')]
g = []
for i, (ad, a, b, o) in enumerate(es):
    x, y = 6 + (i % 2) * 156, 6 + (i // 2) * 66
    g.append(dik(x, y, 148, 58, '#fff', KK, 1.8, 9) + yazi(x + 18, y + 35, ad, 15, AMBER) + sk(x + 52, y + 29, a, b, KK, 17)
             + yazi(x + 111, y + 36, '= ' + o, 17))
ekle('Dört kartta birer kesir ve ondalık gösterimi yazılıdır.', svg(318, 136, *g), 'Hangi kartta hata vardır?',
     [(ad, Q(o.replace(',', '.')) != Q(a, b)) for ad, a, b, o in es], True,
     f'{k(13, 10)} = {tk(1, 3, 10)} = 1,3 olmalıdır.', sirali=False)

# ===== 8 telefon şarjı (senaryo) =====
SARJ = 45
g = [dik(70, 14, 164, 66, '#fff', KK, 3, 12), dik(234, 33, 13, 28, KK, KK, 1, 3),
     dik(77, 21, 150 * SARJ / 100, 52, BOYA, BOYA, 0, 7), yazi(152, 57, f'%{SARJ}', 26)]
ekle('Bir tabletin pilinde kalan şarj şekilde yüzde olarak gösteriliyor.', svg(316, 92, *g),
     'Kalan şarjı gösteren kesir aşağıdakilerden hangisidir?',
     [ks(9, 25), ks(9, 20), ks(9, 10), ks(45, 10)], Q(SARJ, 100),
     f'%45 = {k(45, 100)} = {k(9, 20)}', senaryo=True)

# ===== 9 yumurta kolileri =====
KOLI = [10, 10, 4]
g = []
for i, dolu in enumerate(KOLI):
    x = 3 + i * 106
    g.append(dik(x, 6, 100, 50, '#e9dcc3', '#8a6a3a', 1.8, 8))
    for j in range(10):
        cx, cy = x + 12 + (j % 5) * 19, 19 + (j // 5) * 24
        g.append(daire(cx, cy, 8.5, '#d8c6a2', '#a88c5c', 1))
        if j < dolu:
            g.append(f'<ellipse cx="{cx}" cy="{cy}" rx="6.5" ry="8" fill="#fffaf0" stroke="{AMBER}" stroke-width="1.4"/>')
ekle('Yumurtalar 10 gözlü eş kolilere diziliyor. Her dolu gözde bir yumurta vardır.', svg(318, 62, *g),
     'Yumurtalar kaç koli eder? Virgülle yazılışını seç.',
     [('2,4', Q('2.4')), ('4,2', Q('4.2')), ('20,4', Q('20.4')), ('24', Q(24))], Q(sum(KOLI), 10),
     f'2 dolu koli ve 1 kolinin {k(4, 10)} kadarı: {tk(2, 4, 10)} = 2,4')

# ===== 10 sınav (senaryo) =====
YANLIS = {3, 8, 11, 17, 20, 24}
kagit = list(range(25))
g = [dik(76, 4, 164, 164, '#fff', KK, 2, 10)]
for i in kagit:
    x, y = 96 + (i % 5) * 31, 24 + (i // 5) * 31
    if i in YANLIS:
        g.append(daire(x, y, 12, '#ffe6a8', AMBER) + cz(x - 5, y - 5, x + 5, y + 5, AMBER, 2.6) + cz(x - 5, y + 5, x + 5, y - 5, AMBER, 2.6))
    else:
        g.append(daire(x, y, 12, DOLGU) + f'<path d="M{x-6} {y}l4 5l8 -10" fill="none" stroke="{KK}" stroke-width="2.6"/>')
dogru_say = len([i for i in kagit if i not in YANLIS])
ekle('Deniz’in çözdüğü testteki sorular aşağıda işaretlenmiştir. Tik doğruyu, çarpı yanlışı gösteriyor.', svg(316, 172, *g),
     'Deniz soruların yüzde kaçını doğru yapmıştır?',
     [('%19', 19), ('%24', 24), ('%38', 38), ('%76', 76)], Q(dogru_say, len(kagit)) * 100,
     f'25 sorunun {dogru_say} tanesi doğru: {k(19, 25)} = {k(76, 100)} = %76', senaryo=True)

# ===== 11 %75 boyalı şekil =====
SEKIL = {'K': (9, 12), 'L': (14, 20), 'M': (5, 8), 'N': (4, 5)}
g = []
a, b = SEKIL['K']
g += [dilim(78, 62, 50, i, b, BOYA if i < a else '#fff') for i in range(b)]
a, b = SEKIL['L']
g += [dik(183 + (i % 5) * 24, 14 + (i // 5) * 24, 24, 24, BOYA if i < a else '#fff') for i in range(b)]
a, b = SEKIL['M']
g += [dik(28 + (i % 4) * 26, 164 + (i // 4) * 33, 26, 33, BOYA if i < a else '#fff') for i in range(b)]
a, b = SEKIL['N']
g += [dik(183 + i * 24, 158, 24, 66, BOYA if i < a else '#fff') for i in range(b)]
g += [yazi(x, y, ad, 16, AMBER) for ad, x, y in (('K', 78, 132), ('L', 243, 132), ('M', 80, 254), ('N', 243, 254))]
ekle('Aşağıdaki her şekil kendi içinde eş parçalara ayrılmıştır.', svg(318, 266, *g),
     'Hangi şeklin boyalı kısmı %75’tir?', [(ad, Q(*v)) for ad, v in SEKIL.items()], Q(75, 100),
     f'K’de 12 parçanın 9’u boyalı: {k(9, 12)} = {k(3, 4)} = %75', sirali=False)

# ===== 12 kurdele (senaryo) =====
MAVI_K = (7, 12)
g = [yazi(8, 14, '1 metre', 12, KK, 'start')]
g.append(cz(8, 24, 308, 24, KOYU, 1.4) + cz(8, 18, 8, 30, KOYU, 1.4) + cz(308, 18, 308, 30, KOYU, 1.4))
g.append(dik(8, 40, 300 * MAVI_K[0] / MAVI_K[1], 22, '#7fb0e8', '#2b5a9a', 1.6, 3) + yazi(8 + 87, 56, 'mavi kurdele', 12, '#10305c'))
g.append(sk(218, 52, *MAVI_K, KK, 15) + yazi(236, 57, 'm', 14, KK, 'start'))
g.append(daire(26, 98, 17, '#ffd24d', AMBER, 2) + daire(26, 98, 6, '#fff', AMBER) + cz(26, 115, 62, 115, AMBER, 4))
g.append(yazi(74, 96, 'sarı kurdele (makarada)', 13, '#5a3a00', 'start') + yazi(74, 116, 'boyu: ? m', 14, AMBER, 'start'))
ss = [(5, 12), (11, 12), (6, 12), (13, 12)]
ekle('Makaradaki sarı kurdele, mavi kurdeleden uzun ve 1 metreden kısadır.', svg(316, 120, *g),
     'Sarı kurdelenin boyu metre olarak hangisi olabilir?',
     [(k(a, b), Q(*MAVI_K) < Q(a, b) < 1) for a, b in ss], True,
     f'{k(7, 12)} &lt; {k(11, 12)} &lt; 1', sirali=False, senaryo=True)

# ===== 13 masalar (senaryo) =====
MASA = [('1. masa', 6), ('2. masa', 9), ('3. masa', 4)]
g = []
for i, (ad, n) in enumerate(MASA):
    cx = 55 + i * 104
    g.append(daire(cx, 52, 30, ACIK) + daire(cx, 52, 17, '#ffd98a', '#c98a3c', 3) + daire(cx, 52, 4, '#c8402f', '#8f2a1e', 1))
    g += [daire(cx + 39 * math.cos(2 * math.pi * j / n), 52 + 39 * math.sin(2 * math.pi * j / n), 7, '#7fb3bd') for j in range(n)]
    g.append(yazi(cx, 118, ad, 13) + yazi(cx, 137, f'{n} kişi', 14, AMBER))
ekle('Üç masanın her birine eş birer pasta konuyor. Her masa, pastasını kendi arasında eşit paylaşıyor.', svg(318, 144, *g),
     'En büyük dilimi alan kişilerden biri, pastanın ne kadarını alır?',
     [ks(1, 9), ks(1, 6), ks(1, 5), ks(1, 4)], max(Q(1, n) for _, n in MASA),
     f'En az kişi 3. masada: {k(1, 4)} &gt; {k(1, 6)} &gt; {k(1, 9)}', senaryo=True)

# ===== 14 arada kalan birim kesirler =====
ekle('▢ yerine bir doğal sayı yazılacaktır.',
     f'<div class="ifade">{k(1, 8)} &lt; {k(1, "▢")} &lt; {k(1, 4)}</div>', 'Kaç farklı sayı yazılabilir?',
     [('2', 2), ('3', 3), ('4', 4), ('5', 5)], sum(1 for n in range(1, 100) if Q(1, 8) < Q(1, n) < Q(1, 4)),
     '▢ yerine 5, 6 ve 7 yazılabilir: 3 sayı.')

# ===== 15 yarımdan büyük =====
ss = [(8, 15), (7, 15), (6, 13), (9, 19)]
ekle('', '', 'Aşağıdaki kesirlerden hangisi yarımdan büyüktür?',
     [(k(a, b), Q(a, b) > Q(1, 2)) for a, b in ss], True,
     f'Yalnız 8, 15’in yarısından (yedi buçuktan) büyüktür: {k(8, 15)}', sirali=False)

# ===== 16 indirilen dosyalar (senaryo) =====
DOSYA = [('Oyun', 4, 5), ('Film', 6, 7), ('Müzik', 9, 10), ('Kitap', 7, 8)]
g = []
for i, (ad, a, b) in enumerate(DOSYA):
    x = 8 + i * 77
    g.append(dik(x, 4, 70, 104, '#fff', KK, 1.8, 10) + yazi(x + 35, 25, ad, 13)
             + f'<path d="M{x+35} 33v17m-8 -8l8 8l8 -8M{x+23} 56h24" fill="none" stroke="{K}" stroke-width="3"/>'
             + sk(x + 35, 82, a, b, KK, 16))
en = max(DOSYA, key=lambda d: Q(d[1], d[2]))
ekle('Dört dosya indiriliyor. Her kartta, dosyanın ne kadarının indiği yazıyor.', svg(316, 112, *g),
     'Hangi dosyanın indirilmesi tamamlanmaya en yakındır?',
     [(ad, ad == en[0]) for ad, _, _ in DOSYA], True,
     f'Kalan kısımlar {k(1, 5)}, {k(1, 7)}, {k(1, 10)}, {k(1, 8)}; en küçüğü {k(1, 10)}: Müzik', sirali=False, senaryo=True)

# ===== 17 kumbaralar (senaryo) =====
KUMBARA = {'Ali': (Q(3, 5), k(3, 5)), 'Bora': (Q('0.54'), '0,54'), 'Cem': (Q(58, 100), '%58')}
g = []
for i, (ad, (_, y_)) in enumerate(KUMBARA.items()):
    cx = 55 + i * 104
    g.append(f'<ellipse cx="{cx}" cy="50" rx="42" ry="32" fill="{DOLGU}" stroke="{KK}" stroke-width="2"/>')
    g.append(dik(cx - 26, 76, 11, 13, KK) + dik(cx + 15, 76, 11, 13, KK) + dik(cx - 13, 22, 26, 5, KK)
             + daire(cx + 40, 50, 9, '#b9dfe6') + daire(cx + 24, 39, 2.5, KK))
    g.append(sk(cx - 6, 52, 3, 5, KK, 16) if ad == 'Ali' else yazi(cx - 5, 58, y_, 16))
    g.append(yazi(cx, 108, ad, 14, AMBER))
sira = sorted(KUMBARA, key=lambda a: KUMBARA[a][0])
ekle('Üç arkadaş eş kumbaralar almıştır. Her kumbaranın üstünde ne kadarının dolduğu yazıyor.', svg(318, 114, *g),
     'Kumbaraların en az dolu olandan en çok dolu olana sıralanışı hangisidir?',
     [(', '.join(o), list(o) == sira) for o in (('Ali', 'Cem', 'Bora'), ('Cem', 'Bora', 'Ali'), ('Bora', 'Cem', 'Ali'), ('Bora', 'Ali', 'Cem'))], True,
     'Ali %60, Bora %54, Cem %58 doldurmuştur: Bora, Cem, Ali', sirali=False, senaryo=True)

# ===== 18 iki sayı arasında =====
ALT, UST = Q('0.3'), Q(1, 2)
X = lambda v: 18 + float(v) * 280
g = [dik(X(ALT), 40, X(UST) - X(ALT), 16, '#ffe6a8', '#ffe6a8'), cz(8, 48, 304, 48, KOYU, 1.8), '<path d="M314 48l-10 -5v10z" fill="#222"/>']
for t, ad in ((0, '0'), (1, '1')):
    g.append(cz(X(t), 39, X(t), 57, KOYU, 2) + yazi(X(t), 78, ad, 16))
g.append(cz(X(ALT), 36, X(ALT), 60, AMBER, 2.6) + cz(X(UST), 36, X(UST), 60, AMBER, 2.6))
g.append(yazi(X(ALT) - 4, 82, '0,3', 16, AMBER) + sk(X(UST) + 4, 80, 1, 2, AMBER, 15))
ss = [(k(1, 4), Q(1, 4)), ('%45', Q(45, 100)), ('0,55', Q('0.55')), (k(3, 4), Q(3, 4))]
ekle('Sayı doğrusunda 0,3 ile yarım arasındaki bölüm boyanmıştır.', svg(316, 100, *g),
     'Aşağıdakilerden hangisi boyalı bölümdedir?', ss, next(v for _, v in ss if ALT < v < UST),
     f'0,3 = %30 ve {k(1, 2)} = %50 arasında %45 vardır.')
assert sum(ALT < v < UST for _, v in ss) == 1

# ===== 19 saksılar =====
CICEK = [1, 1, 0, 1, 0, 1, 0, 1, 1, 0, 1, 0, 1, 1, 0, 1, 0, 1, 1, 0]
g = []
for i, c in enumerate(CICEK):
    x, y = 24 + (i % 10) * 30, 30 + (i // 10) * 62
    if c:
        g.append(cz(x, y, x, y + 16, '#2f7d46', 2.4))
        g += [daire(x + 6 * math.cos(t * 1.2566), y - 2 + 6 * math.sin(t * 1.2566), 5, '#f28a9b', '#b5475c', 1) for t in range(5)]
        g.append(daire(x, y - 2, 4, '#ffd24d', AMBER, 1))
    g.append(cok([(x - 11, y + 16), (x + 11, y + 16), (x + 8, y + 34), (x - 8, y + 34)], '#d98b5f', '#8a4a28'))
ekle('Balkonda eş saksılar vardır. Saksıların bir kısmında çiçek açmıştır.', svg(320, 130, *g),
     'Çiçek açan saksılar, tüm saksıların kaçta kaçıdır? En sade kesri seç.',
     [ks(2, 5), ks(1, 2), ks(3, 5), ks(3, 4)], Q(sum(CICEK), len(CICEK)),
     f'{len(CICEK)} saksının {sum(CICEK)} tanesi çiçekli: {k(12, 20)} = {k(3, 5)}')

# ===== 20 arada kalan paylar =====
ekle('▢ yerine bir doğal sayı yazılacaktır.',
     f'<div class="ifade">%35 &lt; {k("▢", 20)} &lt; 0,5</div>', 'Kaç farklı sayı yazılabilir?',
     [('0', 0), ('1', 1), ('2', 2), ('3', 3)], sum(1 for n in range(0, 100) if Q(35, 100) < Q(n, 20) < Q('0.5')),
     f'%35 = {k(7, 20)} ve 0,5 = {k(10, 20)}; ▢ yerine 8 ve 9 yazılır: 2 sayı.')

# ---------- denetim ----------
assert len(SORU) == 20
senaryolu = [i for i, z in enumerate(SORU, 1) if z['senaryo']]
assert 6 <= len(senaryolu) <= 7, senaryolu
anahtar = ''.join(z['harf'] for z in SORU)
assert Counter(anahtar) == Counter(A=5, B=5, C=5, D=5), Counter(anahtar)
assert not any(anahtar[i] == anahtar[i + 1] == anahtar[i + 2] for i in range(18)), anahtar


# ---------- sayfa ----------
def soru(n, z):
    k = 2 if n == 17 else 4
    return (f'<div class="soru"><span class="no">{n}</span><p>{z["metin"]}</p>{buyut(z["sekil"], KAT.get(n, 1.15))}<p>{z["sor"]}</p>'
            f'<div class="siklar" style="grid-template-columns:repeat({k},1fr)">'
            + ''.join(f'<div class="sik"><b>{h})</b> {o}</div>' for h, o in zip('ABCD', z['sik'])) + '</div></div>')


# sayfa sayfa iki sütun; her sütundaki sorular sütun boyunu eşit paylaşır (altta işlem yeri kalır)
SUTUN = [[(1, 2), (3, 4)], [(5, 6, 7), (8, 9, 10)], [(11, 12), (13, 14, 15)], [(16, 17), (18, 19, 20)]]
assert [n for sf in SUTUN for st in sf for n in st] == list(range(1, 21))
KAT = {}
ISLEM = (2, 3)  # "İşlem alanın" kutusu olan sayfalar


def buyut(h, kat):
    """şekli sütun genişliğini aşmadan büyütür."""
    def f(m):
        w, y = float(m[1]), float(m[2])
        o = min(kat, 322 / w)
        return f'width="{w * o:.0f}" height="{y * o:.0f}">'
    return re.sub(r'width="([\d.]+)" height="([\d.]+)">', f, h, count=1) if '<svg' in h else h


def sayfa(i, sf):
    ek = ' islem' if i in ISLEM else ''
    return (f'<div class="sorular s{i}{ek}">' + ''.join(
        '<div class="sutun">' + ''.join(soru(n, SORU[n - 1]) for n in st) + '</div>' for st in sf) + '</div>')


sorular = ''.join(sayfa(i, sf) for i, sf in enumerate(SUTUN))
tablo = ('<table class="anahtar">' + ''.join(
    '<tr>' + ''.join(f'<th>{i + j + 1}</th>' for j in range(10)) + '</tr><tr>'
    + ''.join(f'<td>{SORU[i + j]["harf"]}</td>' for j in range(10)) + '</tr>' for i in (0, 10)) + '</table>')
cozumler = ''.join(f'<div class="cozum"><b>{i}.</b> {z["cozum"]}</div>' for i, z in enumerate(SORU, 1))

CSS = TEMALAR['lgs'] + '''
.tk{white-space:nowrap}.tk .frac{margin-left:.15em}.sik .frac{font-size:.95em}
.serit{background:var(--mz1);border-left-color:var(--mavi)}
.sorular{column-count:auto;display:grid;grid-template-columns:1fr 1fr;column-gap:34px;font-size:14.2px;line-height:1.45;height:972px;break-before:page}
.sorular.s0{height:720px;break-before:auto}
.sutun{display:flex;flex-direction:column;min-width:0}.sutun+.sutun{border-left:1px solid #c4e3e8;padding-left:17px;margin-left:-17px}
.soru{margin:0;flex:1 0 auto;padding-bottom:8px}
.islem .soru{display:flex;flex-direction:column;padding-bottom:14px}.islem .soru svg{flex:none}.islem .no{align-self:flex-start}
.islem .soru::after{content:"İşlem alanın";flex:1;min-height:30px;margin-top:8px;border:1px dashed #9fc9d1;border-radius:10px;padding:3px 9px;font-size:12px;color:#5f7378;background:radial-gradient(#b4d3d9 1px,transparent 1.2px) 0 0/18px 18px}.ifade{margin-right:2px!important}.soru p{margin:0 0 6px}
.soru svg{display:block;margin:6px auto 9px}
.siklar{margin-top:8px;gap:8px 6px;font-size:15px}
.sik{white-space:nowrap}
.us{white-space:nowrap}
sup{font-size:.74em}
.ifade{text-align:center;font-size:19px;font-weight:700;color:var(--lacivert);background:var(--mz1);border:1px solid var(--kenar);border-radius:9px;padding:13px 6px;margin:6px 0 9px}
.anahtar{width:calc(100% - 2px)!important}.anahtar th,.anahtar td{border-color:#8fc6cf}
.cozumler{font-size:12.8px;line-height:19px}.cozum{margin-bottom:9px}
body>.serit,body>.bolum,.baslik-kutusu{margin-right:2px}
'''
H = ('<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8">'
     '<meta name="ust-yazi" content="5. Sınıf Matematik • Kesirler ve Yüzde"><meta name="tema" content="lgs">'
     f'<meta name="qr" content="https://pdf.mustafaktoriyel.com/k/{PID}/">'
     f'<link rel="stylesheet" href="../sablon.css"><title>Kesirler ve Yüzde – Yeni Nesil Test</title><style>{CSS}</style></head><body>'
     '<div class="baslik-kutusu"><img class="logo-tam" src="../logo-tam.png" alt="mustafaktoriyel"><div><h1>5. Sınıf Matematik<br>'
     'Kesirler ve Yüzde – Yeni Nesil Test</h1><div class="alt">Birim kesir&nbsp;• Denk kesirler&nbsp;• Ondalık gösterim&nbsp;• '
     'Yüzde&nbsp;• Karşılaştırma</div></div></div>'
     '<div class="bilgi"><span class="a">Adı Soyadı:</span><span class="b">Sınıf:</span><span class="c">No:</span><span class="d">Süre: 40 dk</span></div>'
     '<div class="serit">Bu test <b>20 sorudan</b> oluşmaktadır. Her sorunun yalnızca bir doğru cevabı vardır. '
     'Önce <b>Kesirler ve Yüzde Konu Özetini</b> gözden geçirmen önerilir.</div>'
     f'<div class="bolum">KESİRLER VE YÜZDE <span class="t">(Sorular 1–20)</span></div>{sorular}'
     f'<div style="break-before:page"></div><div class="bolum">CEVAP ANAHTARI</div>{tablo}'
     f'<div class="bolum">KISA ÇÖZÜMLER</div><div class="cozumler">{cozumler}</div></body></html>')
with open(os.path.join(D, 'test.html'), 'w', encoding='utf-8') as f:
    f.write(H)
print(anahtar, 'senaryolu:', senaryolu)
