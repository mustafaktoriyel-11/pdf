"""7. Sınıf Tam Sayılar ve Rasyonel Sayılar yeni nesil test (20 soru, 4 şık). Kullanım: python3 uret.py  ->  test.html
Her cevap sorunun verilerinden kesirli (tam) aritmetikle hesaplanır; dört şıktan yalnız birinin doğru olduğu assert ile denetlenir."""
import os, sys
from collections import Counter
from fractions import Fraction as Q
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.dont_write_bytecode = True
from ayt_ozet import TEMALAR, kesir

PID = '7-sinif-sayilar-1-yeni-nesil-test'
K, KK, DOLGU, ACIK, KOYU = '#007A91', '#00525F', '#d4eef2', '#ecf9fb', '#222'


# ---------- SVG ----------
def svg(w, h, *g):
    assert w <= 322
    return f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}">{"".join(g)}</svg>'


def yazi(x, y, m, boy=15, renk=KK, hiza='middle'):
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


def kk(a, b):
    return ('−' if a < 0 else '') + kesir(abs(a), b)


def nw(*x):
    return '<span style="white-space:nowrap">' + ''.join(x) + '</span>'


def kesir_s(x, y, a, b, eksi=True):
    """svg içinde kesir (eksi=True ise önüne −); y: kesir çizgisi."""
    g = yazi(x, y - 6, a, 18) + cz(x - 11, y, x + 11, y, KK, 2) + yazi(x, y + 20, b, 18)
    return g + (yazi(x - 21, y + 6, '−', 20) if eksi else '')


# ===== 1 sayı doğrusunda tam sayı oku =====
X = lambda v: 160 + v * 36 + 72
s1 = svg(316, 64, cz(6, 30, 308, 30, KOYU, 1.8), '<path d="M314 30l-10 -5v10zM0 30l10 -5v10z" fill="#222"/>',
         *[cz(X(v), 23, X(v), 37, KK, 1.6) for v in range(-6, 2)],
         daire(X(-5), 30, 8, K), yazi(X(-5), 17, 'A', 16), yazi(X(0), 58, '0', 16), yazi(X(1), 58, '1', 16))
ekle('Sayı doğrusundaki çentikler arasında eşit uzaklık vardır.', s1, 'A noktası hangi tam sayıyı gösterir?',
     [('−6', -6), ('−5', -5), ('−4', -4), ('5', 5)], round((X(-5) - X(0)) / (X(1) - X(0))),
     'A, 0’ın 5 aralık solundadır: −5.')

# ===== 2 sayı doğrusunda rasyonel sayı =====
X = lambda v: 40 + (float(v) + 2) * 230
s2 = svg(316, 66, cz(10, 30, 308, 30, KOYU, 1.8), '<path d="M314 30l-10 -5v10zM4 30l10 -5v10z" fill="#222"/>',
         *[cz(X(Q(i, 5)), 22, X(Q(i, 5)), 38, KK, 1.6) for i in range(-10, -4)],
         daire(X(Q(-7, 5)), 30, 8, K), yazi(X(Q(-7, 5)), 15, 'B', 16), yazi(X(-2), 60, '−2', 16), yazi(X(-1), 60, '−1', 16))
ekle('Sayı doğrusunda −2 ile −1 arası 5 eş parçaya ayrılmıştır.', s2, 'B noktası hangi rasyonel sayıyı gösterir?',
     [(kk(-7, 5), Q(-7, 5)), (kk(-3, 5), Q(-3, 5)), (kk(-2, 5), Q(-2, 5)), (kk(7, 5), Q(7, 5))],
     -1 - Q(2, 5), f'B, −1’in 2 parça solundadır: −1 − {kk(2,5)} = {kk(-7,5)}')

# ===== 3 mutlak değer: kaç tam sayı =====
ekle('Bir a tam sayısının mutlak değeri 3’ten küçüktür.', '<div class="ifade">|a| &lt; 3</div>',
     'a yerine kaç farklı tam sayı yazılabilir?', [('2', 2), ('3', 3), ('4', 4), ('5', 5)],
     sum(1 for a in range(-50, 51) if abs(a) < 3), '−2, −1, 0, 1, 2 → 5 tane')

# ===== 4 rasyonel ama tam sayı değil =====
ss = [(kk(-15, 5), Q(-15, 5)), ('0', Q(0)), (kk(-14, 4), Q(-14, 4)), (kesir(18, 6), Q(18, 6))]
ekle('Her tam sayı bir rasyonel sayıdır; ama her rasyonel sayı tam sayı değildir.', '',
     'Aşağıdakilerden hangisi rasyonel sayı olduğu hâlde tam sayı <u>değildir</u>?',
     [(a, d.denominator != 1) for a, d in ss], True,
     f'{kk(-14,4)} = −3,5 tam sayı değildir. Diğerleri −3, 0 ve 3’tür.', sirali=False)


# ===== 5 devirli gösterim =====
def devirli(f):
    n = f.denominator
    for p in (2, 5):
        while n % p == 0:
            n //= p
    return n != 1


ss = [(3, 8), (7, 20), (5, 6), (9, 25)]
ekle('Aşağıda dört kesir verilmiştir.', '', 'Bu kesirlerden hangisinin ondalık gösterimi <u>devirlidir</u>?',
     [(kesir(a, b), devirli(Q(a, b))) for a, b in ss], True,
     '5 ÷ 6 = 0,8333… (3 tekrar eder). Diğerleri 0,375; 0,35 ve 0,36 olur.', sirali=False)

# ===== 6 yarışma puanı (senaryo) =====
dogru_s, yanlis_s, art, eksi = 6, 8, 5, -3
s6 = svg(300, 108, dik(6, 6, 138, 96, '#fff', KK, 1.8, 10), yazi(75, 36, 'Doğru cevap', 14), yazi(75, 76, f'+{art} puan', 22),
         dik(156, 6, 138, 96, ACIK, KK, 1.8, 10), yazi(225, 36, 'Yanlış cevap', 14), yazi(225, 76, f'−{-eksi} puan', 22))
ekle(f'Bir bilgi yarışmasına 0 puanla başlanıyor. Ece {dogru_s} soruyu doğru, {yanlis_s} soruyu yanlış cevaplıyor.', s6,
     'Ece’nin son puanı kaçtır?', [('−6', -6), ('6', 6), ('30', 30), ('54', 54)], dogru_s * art + yanlis_s * eksi,
     f'6 × 5 = 30, 8 × (−3) = −24; 30 + (−24) = 6', senaryo=True)

# ===== 7 toplama-çıkarma =====
ekle('Aşağıdaki işlem veriliyor.', '<div class="ifade">(−14) − (−9) + (−6)</div>', 'İşlemin sonucu kaçtır?',
     [('−11', -11), ('1', 1), ('11', 11), ('29', 29)], (-14) - (-9) + (-6), '−14 + 9 = −5; −5 + (−6) = −11')

# ===== 8 saat farkı (senaryo) =====
fk, fl, saat = 6, -7, 15


def saatkutu(x, ad, m):
    return dik(x, 6, 92, 66, '#fff', KK, 1.8, 10) + yazi(x + 46, 31, ad, 13) + yazi(x + 46, 60, m, 18)


s8 = svg(312, 80, saatkutu(6, 'K şehri', '+6 saat'), saatkutu(110, 'Ankara', '0'), saatkutu(214, 'L şehri', '−7 saat'))
ekle('Kartlarda, iki şehrin saatinin Ankara’ya göre farkı yazılıdır (+ ileri, − geri).', s8,
     f'K şehrinde saat {saat}.00 iken L şehrinde saat kaçtır?',
     [('02.00', 2), ('08.00', 8), ('14.00', 14), ('16.00', 16)], (saat - fk + fl) % 24,
     'İki şehir arasında 6 − (−7) = 13 saat vardır: 15 − 13 = 2', senaryo=True)

# ===== 9 çarpım piramidi =====
def tugla(x, y, m):
    return dik(x, y, 76, 36, '#fff' if m else DOLGU, KK, 1.8, 6) + yazi(x + 38, y + 25, m, 17)


alt = (-2, 3, -1)
s9 = svg(250, 118, tugla(87, 4, '?'), tugla(49, 41, ''), tugla(125, 41, ''),
         *[tugla(11 + i * 76, 78, str(v).replace('-', '−')) for i, v in enumerate(alt)])
ekle('Aşağıdaki piramitte her kutuya, hemen altındaki iki kutudaki sayıların <b>çarpımı</b> yazılacaktır.', s9,
     '“?” yerine hangi sayı gelmelidir?', [('−18', -18), ('−9', -9), ('6', 6), ('18', 18)],
     (alt[0] * alt[1]) * (alt[1] * alt[2]), 'Orta sıra: −6 ve −3; tepe: (−6) × (−3) = 18')

# ===== 10 bölmede bilinmeyen sayı =====
ekle('Aşağıdaki bölme işleminde ▲ bir tam sayıdır.', '<div class="ifade">▲ ÷ (−7) = −6</div>', '▲ kaçtır?',
     [('−42', -42), ('−13', -13), ('13', 13), ('42', 42)], next(a for a in range(-100, 101) if Q(a, -7) == -6),
     '▲ = (−6) × (−7) = 42')

# ===== 11 sıralama =====
KLM = {'K': Q(-3, 4), 'L': Q('-0.7'), 'M': Q(-4, 5)}
sira = sorted(KLM, key=KLM.get)
s11 = svg(316, 82, *[dik(6 + i * 104, 6, 96, 70, '#fff', KK, 1.8, 9) + yazi(6 + i * 104 + 48, 25, h, 14) for i, h in enumerate('KLM')],
          kesir_s(54, 51, 3, 4), yazi(158, 59, '−0,7', 19), kesir_s(262, 51, 4, 5))
ekle('K, L ve M kartlarında birer rasyonel sayı yazılıdır.', s11, 'Bu sayıların küçükten büyüğe sıralanışı hangisidir?',
     [(' &lt; '.join(o), list(o) == sira) for o in ('KLM', 'LKM', 'MKL', 'MLK')], True,
     'K = −0,75, L = −0,70, M = −0,80 → M &lt; K &lt; L', sirali=False)

# ===== 12 su deposu (senaryo) =====
dolu, kullan, ekle_ = Q(5, 6), Q(1, 2), Q(1, 4)
s12 = svg(250, 140, dik(70, 8, 110, 126, '#fff', KK, 2.2, 10),
          '<rect x="71.5" y="29" width="107" height="103.5" rx="8" fill="#b9dfe6"/>',
          *[cz(70, 8 + i * 21, 86, 8 + i * 21, KK, 1.6) for i in range(1, 6)], cz(70, 29, 180, 29, K, 2),
          kesir_s(215, 29, 5, 6, False), yazi(125, 90, 'su', 17))
ekle(f'Bir deponun {nw(kesir(5,6), "’sı")} su doludur. Önce deponun {nw(kesir(1,2), "’si")} kadar su kullanılıyor, sonra deponun {nw(kesir(1,4), "’ü")} kadar su ekleniyor.', s12,
     'Son durumda deponun kaçta kaçı doludur?',
     [(kesir(7, 12), Q(7, 12)), (kesir(2, 3), Q(2, 3)), (kesir(3, 4), Q(3, 4)), (kesir(11, 12), Q(11, 12))],
     dolu - kullan + ekle_, f'{kesir(10,12)} − {kesir(6,12)} + {kesir(3,12)} = {kesir(7,12)}', senaryo=True)

# ===== 13 aradaki tam sayılar =====
ekle('Aşağıda iki rasyonel sayı veriliyor.', '<div class="ifade">−2,4 &nbsp;ve&nbsp; 1,5</div>',
     'Bu iki sayının arasında kaç tam sayı vardır?', [('2', 2), ('3', 3), ('4', 4), ('5', 5)],
     sum(1 for a in range(-20, 21) if Q('-2.4') < a < Q('1.5')), '−2, −1, 0, 1 → 4 tane')

# ===== 14 tarif (senaryo) =====
sut, oran = Q(3, 4), Q(2, 3)
s14 = svg(300, 96, dik(20, 6, 260, 84, '#fff', KK, 1.8, 12), yazi(150, 30, 'Kek tarifi (tamamı)', 15), cz(34, 41, 266, 41, '#9fc9d1', 1.4),
          yazi(114, 72, 'Süt:', 17, KK, 'end'), kesir_s(140, 66, 3, 4, False), yazi(160, 72, 'su bardağı', 15, KK, 'start'))
ekle(f'Deniz, kartta verilen tarifin yalnız {nw(kesir(2,3), "’ü")} kadar kek yapacaktır.', s14, 'Kaç su bardağı süt kullanmalıdır?',
     [(kesir(1, 12), Q(1, 12)), (kesir(1, 4), Q(1, 4)), (kesir(1, 3), Q(1, 3)), (kesir(1, 2), Q(1, 2))],
     sut * oran, f'{kesir(3,4)} × {kesir(2,3)} = {kesir(6,12)} = {kesir(1,2)}', senaryo=True)

# ===== 15 rasyonel bölme =====
ekle('Aşağıdaki bölme işlemi veriliyor.', f'<div class="ifade">({kk(-5,6)}) ÷ {kesir(10,9)}</div>', 'İşlemin sonucu kaçtır?',
     [(kk(-4, 3), Q(-4, 3)), (kk(-3, 4), Q(-3, 4)), (kesir(3, 4), Q(3, 4)), (kesir(4, 3), Q(4, 3))],
     Q(-5, 6) / Q(10, 9), f'({kk(-5,6)}) × {kesir(9,10)} = {kk(-45,60)} = {kk(-3,4)}')

# ===== 16 bahçe (senaryo) =====
d_, b_ = Q(2, 5), Q(2, 3)
s16 = svg(300, 108, dik(20, 8, 260, 92, ACIK, KK, 2, 6), dik(30, 18, 240, 72, '#fff', K, 1.4, 4),
          *[cz(x, 3, x, 15, KK, 2.4) for x in range(32, 280, 31)], yazi(150, 60, 'bahçe', 17))
ekle(f'Bir bahçenin {nw(kesir(2,5), "’ine")} domates, <b>kalan</b> bölümün {nw(kesir(2,3), "’üne")} biber ekiliyor. Geri kalan yer boş bırakılıyor.', s16,
     'Bahçenin kaçta kaçı boş kalmıştır?',
     [(kesir(1, 5), Q(1, 5)), (kesir(4, 15), Q(4, 15)), (kesir(2, 5), Q(2, 5)), (kesir(3, 5), Q(3, 5))],
     1 - d_ - (1 - d_) * b_, f'Kalan {kesir(3,5)}; biber {kesir(3,5)} × {kesir(2,3)} = {kesir(2,5)}; boş {kesir(3,5)} − {kesir(2,5)} = {kesir(1,5)}', senaryo=True)

# ===== 17 ters elemanlar =====
ekle(f'M sayısı {nw(kesir(2,5), "’in")} çarpmaya göre tersi, N sayısı ise −4’ün toplamaya göre tersidir.', '', 'M × N kaçtır?',
     [('−10', Q(-10)), (kk(-8, 5), Q(-8, 5)), (kesir(8, 5), Q(8, 5)), ('10', Q(10))],
     (1 / Q(2, 5)) * -Q(-4), f'M = {kesir(5,2)}, N = 4; {kesir(5,2)} × 4 = 10')

# ===== 18 averaj (senaryo) =====
onceki, maclar = -4, [(5, 1), (0, 3)]
s18 = svg(300, 104, *[dik(6 + i * 148, 6, 140, 92, '#fff', KK, 1.8, 10) + yazi(76 + i * 148, 29, f'{i+4}. maç', 14)
                      + yazi(76 + i * 148, 62, f'{a} – {b}', 26) + yazi(76 + i * 148, 86, 'attı – yedi', 11)
                      for i, (a, b) in enumerate(maclar)])
ekle('Averaj, atılan gol sayısından yenilen gol sayısının çıkarılmasıyla bulunur. Bir takımın ilk 3 maç sonunda averajı −4’tür.', s18,
     'Bu iki maçtan sonra takımın averajı kaç olur?', [('−11', -11), ('−5', -5), ('−3', -3), ('3', 3)],
     onceki + sum(a - b for a, b in maclar), '−4 + (5 − 1) + (0 − 3) = −4 + 4 − 3 = −3', senaryo=True)

# ===== 19 karışık işlem =====
ekle('Aşağıdaki işlem veriliyor.', f'<div class="ifade">({kk(-2,3)}) × {kesir(9,4)} + {kesir(5,2)}</div>', 'İşlemin sonucu kaçtır?',
     [('−1', Q(-1)), ('1', Q(1)), ('4', Q(4)), ('5', Q(5))], Q(-2, 3) * Q(9, 4) + Q(5, 2),
     f'Önce çarpma: {kk(-3,2)}; {kk(-3,2)} + {kesir(5,2)} = 1')

# ===== 20 robot (senaryo) =====
adim, kac, geri = Q(3, 4), 6, Q(2)


def robot(x, y):
    return (dik(x - 17, y, 34, 26, DOLGU, KK, 1.8, 6) + daire(x - 7, y + 11, 3.5, KK) + daire(x + 7, y + 11, 3.5, KK)
            + cz(x, y, x, y - 9, KK, 1.8) + daire(x, y - 11, 3, K) + daire(x - 9, y + 31, 5, '#fff') + daire(x + 9, y + 31, 5, '#fff'))


s20 = svg(316, 92, robot(158, 20), cz(10, 57, 306, 57, KOYU, 1.6), yazi(158, 82, 'başlangıç (0)', 13),
          yazi(62, 30, '← sol (−)', 14), yazi(256, 30, 'sağ (+) →', 14))
ekle(f'Bir robot başlangıçtan sola doğru her biri {nw(kesir(3,4), ' m')} olan {kac} adım atıyor. Sonra sağa doğru 2 m gidiyor.', s20,
     'Başlangıç noktası 0 kabul edilirse robot son durumda hangi sayıdadır? (birim: m)',
     [(kk(-13, 2), Q(-13, 2)), (kk(-5, 2), Q(-5, 2)), (kesir(5, 2), Q(5, 2)), (kesir(13, 2), Q(13, 2))],
     kac * -adim + geri, f'6 × ({kk(-3,4)}) = {kk(-9,2)}; {kk(-9,2)} + 2 = {kk(-5,2)}', senaryo=True)

# ---------- denetim ----------
assert len(SORU) == 20
senaryolu = [i for i, z in enumerate(SORU, 1) if z['senaryo']]
assert 6 <= len(senaryolu) <= 7, senaryolu
anahtar = ''.join(z['harf'] for z in SORU)
assert Counter(anahtar) == Counter(A=5, B=5, C=5, D=5), Counter(anahtar)
assert not any(anahtar[i] == anahtar[i + 1] == anahtar[i + 2] for i in range(18)), anahtar


# ---------- sayfa ----------
def soru(n, z):
    k = 2 if n == 11 else 4
    bos = ' style="padding-bottom:34px"' if n in (4, 5, 11, 12, 18, 19) else ''
    return (f'<div class="soru"{bos}><span class="no">{n}</span><p>{z["metin"]}</p>{z["sekil"]}<p>{z["sor"]}</p>'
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
     '<meta name="ust-yazi" content="7. Sınıf Matematik • Tam Sayılar ve Rasyonel Sayılar"><meta name="tema" content="lgs">'
     f'<meta name="qr" content="https://pdf.mustafaktoriyel.com/k/{PID}/">'
     f'<link rel="stylesheet" href="../sablon.css"><title>Tam ve Rasyonel Sayılar – Yeni Nesil Test</title><style>{CSS}</style></head><body>'
     '<div class="baslik-kutusu"><img class="logo-tam" src="../logo-tam.png" alt="mustafaktoriyel"><div><h1>7. Sınıf Matematik<br>'
     'Tam ve Rasyonel Sayılar – Test</h1><div class="alt">Tam sayılar&nbsp;• Mutlak değer&nbsp;• Rasyonel sayılar&nbsp;• '
     'Sıralama&nbsp;• Dört işlem</div></div></div>'
     '<div class="bilgi"><span class="a">Adı Soyadı:</span><span class="b">Sınıf:</span><span class="c">No:</span><span class="d">Süre: 40 dk</span></div>'
     '<div class="serit">Bu test <b>20 sorudan</b> oluşmaktadır. Her sorunun yalnızca bir doğru cevabı vardır. '
     'Önce <b>Tam ve Rasyonel Sayılar Konu Özetini</b> gözden geçirmen önerilir.</div>'
     f'<div class="bolum">TAM VE RASYONEL SAYILAR <span class="t">(Sorular 1–20)</span></div><div class="sorular">{sorular}</div>'
     f'<div style="break-before:page"></div><div class="bolum">CEVAP ANAHTARI</div>{tablo}'
     f'<div class="bolum">KISA ÇÖZÜMLER</div><div class="cozumler">{cozumler}</div></body></html>')
with open(os.path.join(D, 'test.html'), 'w', encoding='utf-8') as f:
    f.write(H)
print(anahtar, 'senaryolu:', senaryolu)
