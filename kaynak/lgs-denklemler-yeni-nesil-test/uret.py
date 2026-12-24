"""8. Sınıf (LGS) Doğrusal Denklemler yeni nesil test (20 soru, 4 şık). Kullanım: python3 uret.py  ->  test.html
Her cevap kesirli (tam) aritmetikle yeniden hesaplanır; dört şıktan yalnız birinin doğru olduğu assert ile denetlenir."""
import os, sys
from collections import Counter
from fractions import Fraction as Q
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.dont_write_bytecode = True
from ayt_ozet import TEMALAR, Graf, kesir

PID = 'lgs-dogrusal-denklemler-yeni-nesil-test'
K, KK, DOLGU, ACIK, KOYU = '#007A91', '#00525F', '#d4eef2', '#ecf9fb', '#222'
A_ = '#a86400'


def p(a, n):
    return f'<span class="us">{a}<sup>{str(n).replace("-", "−")}</sup></span>'


def bil(a, n):
    return f'<span class="us">{a} · {p(10, n)}</span>'


def v(a, n):
    """a·10ⁿ değerinin tam (kesirli) karşılığı; a: '7,5' gibi."""
    return Q(str(a).replace(',', '.')) * Q(10) ** n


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


def coz(sol, sag):
    """1. dereceden sol(x) = sag(x) denkleminin kökü."""
    f = lambda x: sol(Q(x)) - sag(Q(x))
    a = f(1) - f(0)
    assert a != 0 and f(2) - f(1) == a
    return -f(0) / a


def say(*x):
    return [(str(i).replace('-', '−'), Q(i)) for i in x]


def m(x):
    return str(x).replace('-', '−')


def ifade(x):
    return f'<div class="ifade">{x}</div>'


def eks(x0, x1, y0, y1, bx, by=None, adim=1, ady=1, pay=18, etiket=True):
    """kareli koordinat düzlemi."""
    g = Graf(x0, x1, y0, y1, bx, by, pay)
    izg = [f'<line x1="{g.X(i)}" y1="{g.Y(y0)}" x2="{g.X(i)}" y2="{g.Y(y1)}" stroke="#d3e9ed" stroke-width="1"/>' for i in range(x0, x1 + 1, adim)]
    izg += [f'<line x1="{g.X(x0)}" y1="{g.Y(j)}" x2="{g.X(x1)}" y2="{g.Y(j)}" stroke="#d3e9ed" stroke-width="1"/>' for j in range(y0, y1 + 1, ady)]
    g.g = izg + g.g
    if etiket:
        for i in range(x0, x1 + 1, adim):
            if i:
                g.isaret_x(i)
        for j in range(y0, y1 + 1, ady):
            if j and (g.by >= 24 or j % 2 == 0):
                g.isaret_y(j)
        g.yazi(0, 0, 'O', '#222', 12, 'end', -5, 14)
    assert g.w <= 322
    return g


# ===== 1 parantezli denklem =====
ekle('Aşağıdaki denklem veriliyor.', ifade('4(x + 1) − 3(x − 2) = 17'), 'x kaçtır?', say(3, 5, 7, 9),
     coz(lambda x: 4 * (x + 1) - 3 * (x - 2), lambda x: 17), '4x + 4 − 3x + 6 = 17 → x + 10 = 17 → x = 7')

# ===== 2 koordinat: hangi nokta =====
g = eks(-4, 4, -4, 4, 31, 20)
N = {'K': (3, -2), 'L': (-2, 3), 'M': (-3, 2), 'N': (2, -3)}
for ad, (x, y) in N.items():
    g.nokta(x, y, K)
    g.yazi(x, y, ad, KK, 15, 'middle', 0, -9)
ekle('Koordinat sisteminde K, L, M ve N noktaları işaretlenmiştir.', g.svg(), 'Koordinatları (−2, 3) olan nokta hangisidir?',
     [(h, N[h] == (-2, 3)) for h in 'KLMN'], True, 'Orijinden 2 birim sola, 3 birim yukarı: L noktası.', sirali=False)

# ===== 3 dikdörtgenin çevresi =====
s = svg(316, 132, dik(20, 10, 190, 88), olcu(20, 111, 210, 111), yazi(115, 129, '(2x − 1) cm', 15),
        olcu(223, 10, 223, 98), yazi(232, 59, '(x + 3) cm', 14, KK, 'start'))
ekle('Şekildeki dikdörtgenin çevresi 40 cm’dir.', s, 'x kaçtır?', say(3, 4, 5, 6),
     coz(lambda x: 2 * ((2 * x - 1) + (x + 3)), lambda x: 40), '2(3x + 2) = 40 → 3x + 2 = 20 → x = 6')

# ===== 4 sıralı ikili denklemi sağlar =====
ikili = [(3, 2), (2, 3), (4, 2), (6, 1)]
ekle('Aşağıdaki doğrusal denklem veriliyor.', ifade('2x + 3y = 12'), 'Hangi sıralı ikili bu denklemi sağlar?',
     [(f'({a}, {b})', 2 * a + 3 * b == 12) for a, b in ikili], True, '2 · 3 + 3 · 2 = 12 olduğundan (3, 2)', sirali=False)


# ===== 5 sayı piramidi =====
def tugla(x, y, ic):
    return dik(x, y, 88, 38, '#fff', KK, 1.8, 5) + yazi(x + 44, y + 25, ic, 16)


s = svg(300, 122, tugla(106, 4, '30'), tugla(62, 42, ''), tugla(150, 42, ''), tugla(18, 80, 'x'), tugla(106, 80, '5'), tugla(194, 80, 'x + 2'))
ekle('Şekildeki sayı piramidinde her kutudaki sayı, hemen altındaki iki kutunun toplamına eşittir.', s, 'x kaçtır?', say(7, 8, 9, 12),
     coz(lambda x: (x + 5) + (5 + x + 2), lambda x: 30), '(x + 5) + (x + 7) = 30 → 2x + 12 = 30 → x = 9')

# ===== 6 kesirli denklem =====
ekle('Aşağıdaki denklem veriliyor.', ifade(f'{kesir("x + 4", 3)} = {kesir("x", 2)}'), 'x kaçtır?', say(6, 8, 10, 12),
     coz(lambda x: (x + 4) / 3, lambda x: x / 2), 'İki taraf 6 ile çarpılır: 2x + 8 = 3x → x = 8')

# ===== 7 dikdörtgenin dördüncü köşesi (senaryo) =====
g = eks(-5, 5, -5, 4, 28, 19)
kose = {'K': (-3, 2), 'L': (4, 2), 'M': (4, -3)}
for ad, (x, y) in kose.items():
    g.nokta(x, y, A_)
    g.yazi(x, y, ad, KK, 15, 'middle', 10, -8 if y > 0 else 18)
dorduncu = (kose['K'][0], kose['M'][1])
ekle('Bir bahçede dikdörtgen biçimindeki çiçekliğin üç köşesine K, L ve M çubukları dikilmiştir.', g.svg(),
     'Dördüncü köşenin koordinatları hangisidir?',
     [(f'({m(a)}, {m(b)})', (a, b) == dorduncu) for a, b in ((-3, -3), (-3, -2), (2, -3), (4, 4))], True,
     'Dördüncü köşe K’nin altında, M’nin solundadır: (−3, −3)', senaryo=True, sirali=False)

# ===== 8 grafikten denklem =====
g = eks(-2, 6, -2, 8, 30, 17)
g.parca((-1, 8), (4, -2), K, 3)
g.nokta(3, 0, K)
g.nokta(0, 6, K)
sec = [('y = 2x + 6', lambda t: 2 * t + 6), ('y = −' + kesir('x', 2) + ' + 3', lambda t: -Q(t, 2) + 3),
       ('y = 3x + 6', lambda t: 3 * t + 6), ('y = −2x + 6', lambda t: -2 * t + 6)]
ekle('Aşağıda bir doğrunun grafiği verilmiştir. Doğru, eksenleri işaretli noktalarda kesmektedir.', g.svg(), 'Bu doğrunun denklemi hangisidir?',
     [(a, f(3) == 0 and f(0) == 6) for a, f in sec], True, '(0, 6) ve (3, 0): x 3 artarken y 6 azalır, eğim −2; y = −2x + 6', sirali=False)

# ===== 9 doğrularla dikdörtgen =====
koseler = [(0, 0), (4, 0), (4, -3), (0, -3)]
taban = max(x for x, _ in koseler) - min(x for x, _ in koseler)
yuk = max(y for _, y in koseler) - min(y for _, y in koseler)
ekle('x = 4 ve y = −3 doğruları, koordinat eksenleriyle birlikte bir dikdörtgen oluşturuyor.', '', 'Bu dikdörtgenin alanı kaç birimkaredir?',
     say(12, 14, 24, 28), Q(taban * yuk), 'Kenarlar 4 ve 3 birimdir: 4 · 3 = 12')

# ===== 10 doğrusal tablo =====
def tablocuk(x0, y0, ad, ys):
    g = [yazi(x0 + 4, y0 + 17, ad, 16, KK, 'start')]
    for j, (bas_, deg) in enumerate((('x', [1, 2, 3, 4]), ('y', ys))):
        yy = y0 + 24 + j * 25
        for i, d in enumerate([bas_] + deg):
            g.append(dik(x0 + i * 29, yy, 29, 25, ACIK if i == 0 else '#fff', KK, 1.1) + yazi(x0 + i * 29 + 14.5, yy + 18, str(d), 14))
    return ''.join(g)


tb = {'K': [2, 4, 8, 16], 'L': [1, 4, 9, 16], 'M': [5, 6, 8, 11], 'N': [3, 7, 11, 15]}
s = svg(308, 164, *[tablocuk(4 + (i % 2) * 155, 2 + (i // 2) * 82, h, v) for i, (h, v) in enumerate(tb.items())])
ekle('K, L, M ve N tablolarında x ile y arasındaki ilişkiler verilmiştir.', s, 'Hangi tablodaki ilişki doğrusaldır?',
     [(h, len({b - a for a, b in zip(v, v[1:])}) == 1) for h, v in tb.items()], True,
     'Yalnız N’de y her seferinde aynı miktarda (4) artar.', sirali=False)

# ===== 11 değişkenler =====
fy = lambda x: 18 - 6 * x
ekle('Bir dağda x kilometre yükselindiğinde hava sıcaklığı y °C oluyor ve y = 18 − 6x eşitliği sağlanıyor.', '', 'Aşağıdakilerden hangisi doğrudur?',
     [('y bağımsız değişkendir.', False), ('y’nin değeri x’e bağlıdır.', fy(1) != fy(2)), ('x arttıkça y artar.', fy(2) > fy(1)),
      ('x = 0 iken y = 0 olur.', fy(0) == 0)], True,
     'Sıcaklık (y), yüksekliğe (x) bağlıdır: y bağımlı, x bağımsız değişkendir.', sirali=False)

# ===== 12 kitap (senaryo) =====
s = svg(300, 112, '<path d="M150 22Q96 2 24 14V98Q96 86 150 106Q204 86 276 98V14Q204 2 150 22Z" fill="#fff" stroke="#00525F" stroke-width="2"/>',
        cz(150, 22, 150, 106), yazi(87, 46, '1. gün', 13), yazi(87, 70, 'kitabın ¼’ü', 14),
        yazi(213, 46, '2. gün', 13), yazi(213, 70, '30 sayfa', 14))
ekle('Elif bir kitabın ilk gün dörtte birini, ikinci gün 30 sayfasını okuyor. Geriye kitabın yarısı kalıyor.', s,
     'Kitap kaç sayfadır?', say(120, 150, 160, 180), coz(lambda t: t - t / 4 - 30, lambda t: t / 2),
     'x/4 + 30 = x/2 → x + 120 = 2x → x = 120', senaryo=True)

# ===== 13 iki noktadan eğim =====
g = eks(-4, 6, -3, 5, 27, 19)
g.parca((-3.5, -2), (5.5, 4), K, 2.8)
for ad, x, y in (('A', -2, -1), ('B', 4, 3)):
    assert Q(-2) + (Q(str(x)) + Q(7, 2)) * Q(6, 9) == y
    g.nokta(x, y, A_)
    g.yazi(x, y, ad, KK, 15, 'middle', *((10, 18) if ad == 'A' else (-4, -10)))
ekle('Koordinat düzlemindeki A ve B noktalarından bir doğru geçmektedir.', g.svg(), 'Bu doğrunun eğimi kaçtır?',
     [('−' + kesir(3, 2), Q(-3, 2)), ('−' + kesir(2, 3), Q(-2, 3)), (kesir(2, 3), Q(2, 3)), (kesir(3, 2), Q(3, 2))],
     Q(3 - (-1), 4 - (-2)), 'Dikey: 3 − (−1) = 4, yatay: 4 − (−2) = 6; eğim 4/6 = 2/3')

# ===== 14 dört doğru =====
g = eks(-5, 5, -5, 5, 28, 21, etiket=False)
for i in (-4, -2, 2, 4):
    g.isaret_x(i)
for j in (-4, 4):
    g.isaret_y(j)
dogrular = {'d₁': (Q(2), Q(-1), (-2, 3)), 'd₂': (Q(1, 2), Q(3), (-5, 4)), 'd₃': (Q(-1, 2), Q(-2), (-5, 4)), 'd₄': (Q(-2), Q(1), (-2, 3))}
yer = {'d₁': (-2, -4.8, -15), 'd₄': (-2, 4.6, -13), 'd₃': (5, -3.7, -4), 'd₂': (4.6, 5, 0)}
for ad, (e, n, ara) in dogrular.items():
    f = lambda t: float(e) * t + float(n)
    lo, hi = sorted(((-5 - float(n)) / float(e), (5 - float(n)) / float(e)))
    lo, hi = max(lo, -5), min(hi, 5)
    g.parca((lo, f(lo)), (hi, f(hi)), A_ if ad in ('d₃', 'd₂') else K, 2.4)
    x, y, dx = yer[ad]
    g.yazi(x, y, ad, KK, 15, 'middle', dx, 6)
ekle('Koordinat düzleminde d₁, d₂, d₃ ve d₄ doğruları çizilmiştir.', g.svg(), 'Eğimi −2 olan doğru hangisidir?',
     [(h, e == -2) for h, (e, n, a) in dogrular.items()], True, 'd₄ doğrusunda x 1 artarken y 2 azalır.', sirali=False)

# ===== 15 yol–zaman (senaryo) =====
g = eks(0, 8, 0, 560, 30, .24, 1, 70, pay=34, etiket=False)
for i in (1, 2, 3, 4, 5, 6, 7):
    g.isaret_x(i)
for j in (140, 350, 490):
    g.isaret_y(j)
g.parca((0, 0), (8, 560), K, 3)
g.kilavuz(5, 350)
g.cizgi_px(g.X(0), g.Y(350), g.X(5), g.Y(350), '#7a81a8', 1, True)
g.nokta(5, 350, A_)
g.yazi(0, 560, 'yol (m)', KK, 12, 'start', 22, 0)
g.yazi(8, 0, 'dakika', KK, 12, 'end', 14, -10)
ekle('Sabit hızla yürüyen Deniz’in aldığı yolun zamana göre grafiği verilmiştir.', g.svg(), 'Deniz aynı hızla 18 dakikada kaç metre yürür?',
     say(1190, 1260, 1400, 1610), Q(350, 5) * 18, 'Dakikada 350 : 5 = 70 m; 70 · 18 = 1260 m', senaryo=True)


# ===== 16 sıralar (senaryo) =====
def sira(x, y, n):
    g = dik(x, y + 24, 62, 12, '#e9c48f', '#8a5a00', 1.4, 3) + cz(x + 8, y + 36, x + 8, y + 46) + cz(x + 54, y + 36, x + 54, y + 46)
    return g + ''.join(daire(x + (31 if n == 1 else 18 + i * 26), y + 11, 10) for i in range(n))


s = svg(316, 134, yazi(6, 13, '2’şer otururlarsa:', 13, KK, 'start'), sira(8, 19, 2), sira(84, 19, 2), yazi(166, 53, '…', 20),
        yazi(250, 50, '6 öğrenci ayakta', 12),
        yazi(6, 91, '3’er otururlarsa:', 13, KK, 'start'),
        ''.join(dik(x, 114, 62, 12, '#e9c48f', '#8a5a00', 1.4, 3) + ''.join(daire(x + 12 + i * 19, 105, 8) for i in range(3)) for x in (8, 84)),
        cz(16, 126, 16, 132), cz(62, 126, 62, 132), cz(92, 126, 92, 132), cz(138, 126, 138, 132),
        yazi(166, 122, '…', 20), yazi(250, 122, '4 sıra boş', 12))
sn = coz(lambda n: 2 * n + 6, lambda n: 3 * (n - 4))
ekle('Bir sınıfta öğrenciler sıralara 2’şer otururlarsa 6 öğrenci ayakta kalıyor. 3’er otururlarsa 4 sıra boş kalıyor.', s,
     'Sınıfta kaç öğrenci vardır?', say(30, 33, 36, 42), 2 * sn + 6,
     '2n + 6 = 3(n − 4) → n = 18 sıra; öğrenci: 2 · 18 + 6 = 42', senaryo=True)

# ===== 17 doğru üzerindeki nokta =====
ekle('(a, 7) noktası y = 3x − 5 doğrusunun üzerindedir.', '', 'a kaçtır?', say(2, 4, 6, 16),
     coz(lambda t: 3 * t - 5, lambda t: 7), '7 = 3a − 5 → 3a = 12 → a = 4')

# ===== 18 havuz (senaryo) =====
g = eks(0, 8, 0, 700, 29, .22, 1, 100, pay=34, etiket=False)
for i in (1, 2, 3, 4, 5, 6, 7):
    g.isaret_x(i)
for j in (200, 500):
    g.isaret_y(j)
g.parca((0, 200), (7, 620), K, 3)
g.kilavuz(5, 500)
g.cizgi_px(g.X(0), g.Y(500), g.X(5), g.Y(500), '#7a81a8', 1, True)
g.nokta(0, 200, A_)
g.nokta(5, 500, A_)
g.yazi(0, 700, 'su (L)', KK, 12, 'start', 22, 0)
g.yazi(8, 0, 'dakika', KK, 12, 'end', 14, -10)
ekle('İçinde bir miktar su bulunan 1400 litrelik bir havuza sabit hızla su dolduruluyor. Havuzdaki suyun zamana göre grafiği verilmiştir.', g.svg(),
     'Havuz, doldurma başladıktan kaç dakika sonra dolar?', say(14, 18, 20, 24),
     coz(lambda t: 200 + Q(500 - 200, 5) * t, lambda t: 1400), 'y = 200 + 60x; 200 + 60x = 1400 → x = 20', senaryo=True)

# ===== 19 doğrunun eksenlerle oluşturduğu alan =====
ekle('3x + 4y = 24 doğrusu, x ekseni ve y ekseni ile bir üçgen oluşturuyor.', '', 'Bu üçgenin alanı kaç birimkaredir?', say(24, 28, 48, 96),
     coz(lambda x: 3 * x, lambda x: 24) * coz(lambda y: 4 * y, lambda y: 24) / 2,
     'Eksenleri (8, 0) ve (0, 6) noktalarında keser: 8 · 6 : 2 = 24')

# ===== 20 kargo (senaryo) =====
s = svg(300, 84, *[dik(8 + i * 71, 8 + j * 34, 71, 34, ACIK if i == 0 else '#fff', KK, 1.3) + yazi(8 + i * 71 + 35.5, 8 + j * 34 + 22, v, 14)
                   for j, sat in enumerate((('kütle', '2 kg', '5 kg', '9 kg'), ('ücret', '44 TL', '71 TL', '?'))) for i, v in enumerate(sat)])
birim = Q(71 - 44, 5 - 2)
ekle('Bir kargo şirketinde ücret ile paketin kütlesi arasında doğrusal bir ilişki vardır. İki paketin ücreti tabloda verilmiştir.', s,
     '9 kilogramlık bir paketin ücreti kaç TL’dir?', say(98, 99, 107, 116), 44 + birim * (9 - 2),
     '1 kg farkı (71 − 44) : 3 = 9 TL; 71 + 4 · 9 = 107 TL', senaryo=True)

# ---------- denetim ----------
assert len(SORU) == 20
# baskı sırası: sütunlar dengeli dolsun diye komşu sorular yer değiştirir
SIRA = (1, 2, 3, 4, 6, 7, 5, 8, 9, 11, 10, 12, 14, 13, 15, 16, 17, 18, 19, 20)
assert sorted(SIRA) == list(range(1, 21))
SORU[:] = [SORU[i - 1] for i in SIRA]
senaryolu = [i for i, z in enumerate(SORU, 1) if z['senaryo']]
assert 6 <= len(senaryolu) <= 7, senaryolu
anahtar = ''.join(z['harf'] for z in SORU)
assert Counter(anahtar) == Counter(A=5, B=5, C=5, D=5), Counter(anahtar)
assert not any(anahtar[i] == anahtar[i + 1] == anahtar[i + 2] for i in range(18)), anahtar


# ---------- sayfa ----------
# her sütun ayrı blok: sorular sütun boyunca eşit aralıkla dağılır
SUTUN = ((1, 2, 3), (4, 5, 6), (7, 8, 9, 10), (11, 12, 13), (14, 15, 16), (17, 18, 19, 20))
ILK, DIGER = 708, 950


def soru(n, z):
    k = 1 if 'değişken' in z['sik'][0] else 2 if z['sik'][0].startswith(('y = 2x', '(−3, ')) else 4
    return (f'<div class="soru"><span class="no">{n}</span><p>{z["metin"]}</p>{z["sekil"]}<p>{z["sor"]}</p>'
            f'<div class="siklar" style="grid-template-columns:repeat({k},1fr)">'
            + ''.join(f'<div class="sik"><b>{h})</b> {o}</div>' for h, o in zip('ABCD', z['sik'])) + '</div></div>')


assert [i for g in SUTUN for i in g] == list(range(1, 21))
sorular = ''.join(f'<div class="dol" style="height:{ILK if j < 2 else DIGER}px">' + ''.join(soru(i, SORU[i - 1]) for i in g) + '</div>'
                  for j, g in enumerate(SUTUN))
tablo = ('<table class="anahtar">' + ''.join(
    '<tr>' + ''.join(f'<th>{i + j + 1}</th>' for j in range(10)) + '</tr><tr>'
    + ''.join(f'<td>{SORU[i + j]["harf"]}</td>' for j in range(10)) + '</tr>' for i in (0, 10)) + '</table>')
cozumler = ''.join(f'<div class="cozum"><b>{i}.</b> {z["cozum"]}</div>' for i, z in enumerate(SORU, 1))

CSS = TEMALAR['lgs'] + '''
.serit{background:var(--mz1);border-left-color:var(--mavi)}
.sorular{column-rule-color:#c4e3e8;font-size:13.5px;line-height:1.4;height:auto}
.dol{display:flex;flex-direction:column;justify-content:space-between;break-inside:avoid;break-after:column}.dol:last-child{break-after:auto}
.soru{margin:0}.soru p{margin:0 0 6px}
.soru svg{display:block;margin:2px auto 5px}.soru .no{margin-bottom:3px}.soru p{margin-bottom:4px}
.siklar{margin-top:4px;gap:4px 6px;font-size:14.5px}
.sik{white-space:nowrap}
.us{white-space:nowrap}
sup{font-size:.74em}
.ifade{text-align:center;font-size:19px;font-weight:700;color:var(--lacivert);background:var(--mz1);border:1px solid var(--kenar);border-radius:9px;padding:8px 6px;margin:3px 0 6px}
.anahtar{width:calc(100% - 2px)!important}.anahtar th,.anahtar td{border-color:#8fc6cf}
.cozumler{font-size:12.8px;line-height:19px}.cozum{margin-bottom:9px}
body>.serit,body>.bolum,.baslik-kutusu{margin-right:2px}
'''
H = ('<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8">'
     '<meta name="ust-yazi" content="8. Sınıf Matematik • Doğrusal Denklemler"><meta name="tema" content="lgs">'
     f'<meta name="qr" content="https://pdf.mustafaktoriyel.com/k/{PID}/">'
     f'<link rel="stylesheet" href="../sablon.css"><title>Doğrusal Denklemler – Yeni Nesil Test</title><style>{CSS}</style></head><body>'
     '<div class="baslik-kutusu"><img class="logo-tam" src="../logo-tam.png" alt="mustafaktoriyel"><div><h1>8. Sınıf Matematik<br>'
     'Doğrusal Denklemler – Yeni Nesil Test</h1><div class="alt">Denklem çözme&nbsp;• Koordinat sistemi&nbsp;• '
     'Doğrusal ilişki&nbsp;• Grafik&nbsp;• Eğim&nbsp;• Günlük hayat</div></div></div>'
     '<div class="bilgi"><span class="a">Adı Soyadı:</span><span class="b">Sınıf:</span><span class="c">No:</span><span class="d">Süre: 30 dk</span></div>'
     '<div class="serit">Bu test <b>20 sorudan</b> oluşmaktadır. Her sorunun yalnızca bir doğru cevabı vardır. '
     'Önce <b>Doğrusal Denklemler Konu Özetini</b> gözden geçirmen önerilir.</div>'
     f'<div class="bolum">DOĞRUSAL DENKLEMLER <span class="t">(Sorular 1–20)</span></div><div class="sorular">{sorular}</div>'
     f'<div style="break-before:page"></div><div class="bolum">CEVAP ANAHTARI</div>{tablo}'
     f'<div class="bolum">KISA ÇÖZÜMLER</div><div class="cozumler">{cozumler}</div></body></html>')
with open(os.path.join(D, 'test.html'), 'w', encoding='utf-8') as f:
    f.write(H)
print(anahtar, 'senaryolu:', senaryolu)
