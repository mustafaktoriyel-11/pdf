"""8. Sınıf (LGS) Eşitsizlikler yeni nesil test (20 soru, 4 şık). Kullanım: python3 uret.py  ->  test.html
Her cevap sorunun verilerinden kodla (tam aritmetik, deneme noktaları) yeniden hesaplanır; yalnız bir şık doğrudur."""
import os, re, sys
from collections import Counter
from fractions import Fraction as Q
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.dont_write_bytecode = True
from ayt_ozet import TEMALAR

PID = 'lgs-esitsizlikler-yeni-nesil-test'
K, KK, DOLGU, ACIK, KOYU, A, AA = '#007A91', '#00525F', '#d4eef2', '#ecf9fb', '#222', '#a86400', '#ffe6a8'


def m(x):
    return str(x).replace('-', '−')


# ---------- SVG ----------
def svg(w, h, *g):
    assert w <= 322
    return f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}">{"".join(g)}</svg>'


def yazi(x, y, t, boy=15, renk=KK, hiza='middle'):
    return (f'<text x="{x:g}" y="{y:g}" text-anchor="{hiza}" font-family="DejaVu Sans" font-size="{boy}" '
            f'font-weight="700" fill="{renk}">{t}</text>')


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


def dogru(y, nokta, dahil, sag, x0=22, x1=262, adim=30, etiket=None):
    """nokta ortada olacak biçimde sayı doğrusu; kalın ışın çözüm kümesi."""
    a = nokta - 4
    X = lambda v: x0 + (v - a) * adim
    g = [cz(x0 - 12, y, x1 + 14, y, KOYU, 1.5), f'<path d="M{x1+24} {y}l-10 -5v10z" fill="#222"/>']
    for v in range(a, a + 9):
        g.append(cz(X(v), y - 5, X(v), y + 5, KOYU, 1.2) + yazi(X(v), y + 21, m(v), 12.5, KOYU))
    son = x1 + 6 if sag else x0 - 6
    u = son + (9 if sag else -9)
    g.append(cz(X(nokta), y, son, y, K, 6) + f'<path d="M{u} {y}l{-10 if sag else 10} -8v16z" fill="{K}"/>')
    g.append(daire(X(nokta), y, 7, K if dahil else '#fff', K, 3))
    return ''.join(g)


# ---------- çözüm kümesi denetimi ----------
NOKTA = [Q(i, 6) for i in range(-360, 361)]


def kume(f):
    r = frozenset(x for x in NOKTA if f(x))
    assert 0 < len(r) < len(NOKTA)
    return r


def es(op, c):
    """'x op c' şıkkının yazısı ve çözüm kümesi."""
    f = {'&lt;': lambda x: x < c, '&gt;': lambda x: x > c, '≤': lambda x: x <= c, '≥': lambda x: x >= c}[op]
    return (f'x {op} {m(c)}', kume(f))


# ---------- soru kaydı ----------
SORU = []


def ekle(metin, sekil, sor, siklar, dogru_, cozum, senaryo=False, sirali=True, kolon=None):
    """siklar: [(yazı, değer)]; dogru_: soru verilerinden hesaplanan değer; yalnız bir şık ona eşit olmalı."""
    n = len(SORU) + 1
    assert len(siklar) == 4 and len({s for s, _ in siklar}) == 4, n
    degerler = [d for _, d in siklar]
    assert len(set(degerler)) >= 2, n
    uyan = [i for i, d in enumerate(degerler) if d == dogru_]
    assert len(uyan) == 1, (n, uyan)
    if sirali:
        assert all(a < b for a, b in zip(degerler, degerler[1:])), (n, 'şıklar sıralı değil')
    SORU.append(dict(metin=metin, sekil=sekil, sor=sor, sik=[s for s, _ in siklar], harf='ABCD'[uyan[0]],
                     cozum=cozum, senaryo=senaryo, kolon=kolon))


def sayilar(*v):
    return [(m(x), x) for x in v]


def enb(f):
    return max(n for n in range(-300, 1001) if f(n))


def enk(f):
    return min(n for n in range(-300, 1001) if f(n))


# ===== 1 dondurucu =====
s1 = svg(300, 150, dik(20, 8, 120, 134, '#fff', KK, 2.2, 14), cz(20, 54, 140, 54, KK, 2), cz(122, 24, 122, 40, KK, 4),
         cz(122, 68, 122, 92, KK, 4), yazi(76, 104, 'dondurucu', 16),
         dik(172, 34, 112, 70, ACIK, KK, 1.8, 10), yazi(228, 60, 'En fazla', 17), yazi(228, 88, '−18 °C', 21))
t_ = 'Bir dondurucunun iç sıcaklığı t °C’dir. Etikete göre sıcaklık en fazla −18 °C olmalıdır.'
ekle(t_, s1, 'Uygun sıcaklıkları gösteren eşitsizlik hangisidir?',
     [(f't {op} −18', kume(f)) for op, f in (('&gt;', lambda t: t > -18), ('≤', lambda t: t <= -18),
                                             ('&lt;', lambda t: t < -18), ('≥', lambda t: t >= -18))],
     kume(lambda t: not t > -18), '“En fazla −18” demek −18 ya da daha küçük demektir: t ≤ −18.', sirali=False)

# ===== 2 sayı doğrusundan tam sayı sayma =====
ekle('Bir eşitsizliğin çözüm kümesi sayı doğrusunda gösterilmiştir.', svg(312, 70, dogru(30, -4, True, True)),
     'Bu kümede kaç tane negatif tam sayı vardır?', sayilar(1, 2, 3, 4), sum(x >= -4 for x in range(-50, 0)),
     '−4 dahil (dolu daire): −4, −3, −2, −1 olmak üzere 4 tane.')

# ===== 3 dikdörtgen çevresi =====
kisa, sinir = 4, 30
s3 = svg(290, 112, dik(20, 10, 200, 66), yazi(120, 103, 'x cm', 23), yazi(230, 52, f'{kisa} cm', 23, KK, 'start'))
ekle(f'Şekildeki dikdörtgenin çevresi {sinir} cm’den azdır.', s3, 'Bu durumu anlatan eşitsizlik hangisidir?',
     [('2x + 8 &lt; 30', kume(lambda x: 2 * x + 8 < 30)), ('x + 4 &lt; 30', kume(lambda x: x + 4 < 30)),
      ('2x + 8 ≤ 30', kume(lambda x: 2 * x + 8 <= 30)), ('4x &lt; 30', kume(lambda x: 4 * x < 30))],
     kume(lambda x: x + kisa + x + kisa < sinir), 'Çevre: x + 4 + x + 4 = 2x + 8; “30’dan az” → 2x + 8 &lt; 30', sirali=False)


# ===== 4 çözümü sayı doğrusunda =====
def secenek(nokta, dahil, sag):
    return svg(292, 70, dogru(30, nokta, dahil, sag, 14, 246))


siklar4 = [(4, True, True), (-8, True, False), (4, True, False), (4, False, False)]
fs = lambda n, d, s: (lambda x: (x >= n if d else x > n) if s else (x <= n if d else x < n))
ekle('x − 6 ≤ −2 eşitsizliği veriliyor.', '', 'Çözüm kümesi aşağıdakilerden hangisinde doğru gösterilmiştir?',
     [(secenek(*z), kume(fs(*z))) for z in siklar4], kume(lambda x: x - 6 <= -2),
     'İki tarafa 6 ekle: x ≤ 4 (4’te dolu daire, sola doğru).', sirali=False, kolon=1)

# ===== 5 asansör =====
kap, gorevli, koli = 400, 75, 25
s5 = svg(312, 158, dik(14, 6, 170, 146, '#fff', KK, 2.4, 6), dik(36, 14, 126, 30, AA, A, 1.5, 6), yazi(99, 35, f'En çok {kap} kg', 14, KOYU),
         daire(62, 72, 13), dik(46, 87, 32, 60, DOLGU, KK, 1.6, 9), dik(98, 106, 40, 40), dik(138, 106, 40, 40), dik(116, 66, 40, 40),
         yazi(248, 78, 'Görevli:', 14), yazi(248, 98, f'{gorevli} kg', 17), yazi(248, 128, 'Her koli:', 14), yazi(248, 148, f'{koli} kg', 17))
ekle('Bir görevli, eş kolilerle birlikte şekildeki yük asansörüne binecektir.', s5,
     'Görevli tek seferde en çok kaç koli taşıyabilir?', sayilar(12, 13, 14, 16), enb(lambda n: gorevli + koli * n <= kap),
     '75 + 25n ≤ 400 → 25n ≤ 325 → n ≤ 13', senaryo=True)

# ===== 6 negatif katsayı: sağlayan sayı =====
ekle('Aşağıdaki eşitsizlik veriliyor.', '<div class="ifade">−4x &gt; 20</div>', 'Hangi sayı bu eşitsizliği sağlar?',
     [(m(v), -4 * v > 20) for v in (-8, -5, -4, 6)], True,
     '−4’e bölünce yön değişir: x &lt; −5. Seçeneklerden yalnız −8 uyar.', sirali=False)

# ===== 7 kartlar =====
kartlar = [6, 9, 10, 12, 15]
s7 = svg(312, 130, *[dik(x, y, 84, 56, '#fff', KK, 1.8, 9) + yazi(x + 42, y + 37, str(v), 22)
                     for v, (x, y) in zip(kartlar, [(12, 4), (114, 4), (216, 4), (63, 70), (165, 70)])])
ekle('Aşağıdaki kartlardaki sayılar <span class="nw">x/3 − 1 &gt; 2</span> eşitsizliğinde x yerine yazılacaktır.', s7,
     'Kaç kart eşitsizliği sağlar?', sayilar(1, 2, 3, 4), sum(Q(v, 3) - 1 > 2 for v in kartlar),
     'x/3 &gt; 3 → x &gt; 9; uyan kartlar 10, 12, 15: 3 kart.')

# ===== 8 kumbara =====
ilk, hafta, hedef = 90, 35, 300
g = [f'<path d="M38 66Q38 26 100 26Q162 26 162 76Q162 112 134 118L134 134L116 134L112 122L82 122L78 134L60 134L60 112Q42 102 38 84L24 82L24 68Z" fill="{DOLGU}" stroke="{KK}" stroke-width="2"/>',
     cz(84, 36, 118, 36, KK, 5), daire(62, 62, 4, KK), yazi(102, 80, f'{ilk} TL', 19)]
g.append(yazi(248, 48, 'Her hafta', 14) + yazi(248, 74, f'+{hafta} TL', 21) + yazi(248, 108, 'Hedef:', 14) + yazi(248, 132, f'{hedef} TL’den fazla', 13.5))
ekle('Ece’nin kumbarasındaki para ve biriktirme planı şekilde verilmiştir.', svg(312, 142, *g),
     'Ece hedefine en az kaç hafta sonunda ulaşır?', sayilar(6, 7, 8, 9), enk(lambda h: ilk + hafta * h > hedef),
     '90 + 35h &gt; 300 → 35h &gt; 210 → h &gt; 6; en az 7 hafta.', senaryo=True)

# ===== 9 çözümü farklı olan =====
dort = [('x + 3 &gt; 5', lambda x: x + 3 > 5), ('2x &gt; 4', lambda x: 2 * x > 4), ('−x &lt; −2', lambda x: -x < -2), ('−2x &gt; −4', lambda x: -2 * x > -4)]
kk_ = [kume(f) for _, f in dort]
farkli = [s for (s, _), c in zip(dort, kk_) if kk_.count(c) == 1]
assert len(farkli) == 1
ekle('Aşağıdaki dört eşitsizlikten üçünün çözüm kümesi aynıdır.', '', 'Çözüm kümesi <u>farklı</u> olan hangisidir?',
     [(s, s) for s, _ in dort], farkli[0], 'İlk üçünün çözümü x &gt; 2; −2x &gt; −4 ise x &lt; 2 olur.', sirali=False)

# ===== 10 doğal sayı çözümlerini sayma =====
ekle('Aşağıdaki eşitsizlik veriliyor.', '<div class="ifade">5 − 2x &gt; −9</div>',
     'Bu eşitsizliği sağlayan kaç doğal sayı vardır?', sayilar(5, 6, 7, 8), sum(5 - 2 * x > -9 for x in range(0, 200)),
     '−2x &gt; −14 → x &lt; 7; 0’dan 6’ya kadar 7 doğal sayı.')

# ===== 11 telefon faturası =====
sabit, ek, ust_ = 120, 4, 150
s11 = svg(300, 156, dik(24, 4, 92, 148, '#fff', KK, 2.4, 16), dik(34, 24, 72, 102, ACIK, KK, 1.2, 4), daire(70, 140, 6), yazi(70, 80, 'GB', 22),
          dik(140, 18, 148, 120, '#fff', KK, 1.8, 10), yazi(214, 46, 'Sabit ücret', 16), yazi(214, 68, f'{sabit} TL', 19),
          cz(154, 82, 274, 82, KK, 1, True), yazi(214, 104, 'Her ek 1 GB', 16), yazi(214, 126, f'{ek} TL', 19))
ekle(f'Bir telefon tarifesinin ücretleri şekildedir. Deniz faturasının {ust_} TL’yi geçmesini istemiyor.', s11,
     'Deniz en çok kaç tam GB ek internet alabilir?', sayilar(7, 8, 30, 37), enb(lambda g: sabit + ek * g <= ust_),
     '120 + 4g ≤ 150 → g ≤ 7,5; en çok 7 GB.', senaryo=True)

# ===== 12 a < b =====
a_, b_ = -2, 3
X = lambda v: 40 + (v + 4) * 32
s12 = svg(316, 74, cz(12, 34, 298, 34, KOYU, 1.6), '<path d="M308 34l-10 -5v10z" fill="#222"/>', cz(X(0), 27, X(0), 41, KOYU, 2), yazi(X(0), 62, '0', 14, KOYU),
          daire(X(a_), 34, 6, K, K), daire(X(b_), 34, 6, K, K), yazi(X(a_), 18, 'a', 18), yazi(X(b_), 18, 'b', 18))
ciftler = [(Q(i, 2), Q(j, 2)) for i in range(-12, 13) for j in range(-12, 13) if i < 0 < j]
onermeler = [('a + 3 &gt; b + 3', lambda a, b: a + 3 > b + 3), ('a − 5 &gt; b − 5', lambda a, b: a - 5 > b - 5),
             ('2a &gt; 2b', lambda a, b: 2 * a > 2 * b), ('−3a &gt; −3b', lambda a, b: -3 * a > -3 * b)]
dogrular = [s for s, f in onermeler if all(f(a, b) for a, b in ciftler)]
assert len(dogrular) == 1
ekle('a ve b sayıları sayı doğrusunda işaretlenmiştir.', s12, 'Aşağıdakilerden hangisi doğrudur?',
     [(s, s) for s, _ in onermeler], dogrular[0], 'a &lt; b’dir. −3 ile çarpınca yön değişir: −3a &gt; −3b.', sirali=False)

# ===== 13 su deposu =====
dolu, akis, alt_ = 240, 8, 80
s13 = svg(300, 164, dik(40, 10, 140, 140, '#fff', KK, 2.4, 8), dik(42, 28, 136, 120, '#bfe3ea', 'none', 0), dik(40, 10, 140, 140, 'none', KK, 2.4, 8),
          yazi(110, 92, f'{dolu} L', 22), cz(180, 138, 214, 138, KK, 7), cz(212, 135, 212, 150, KK, 7), daire(212, 160, 3.5, K, K),
          yazi(246, 62, 'Musluktan', 17), yazi(246, 84, 'dakikada', 17), yazi(246, 110, f'{akis} L', 19))
ekle(f'İçinde {dolu} L su bulunan deponun musluğu açılıyor. Depoda {alt_} L’den fazla su kalması gerekiyor.', s13,
     'Musluk en çok kaç tam dakika açık kalabilir?', sayilar(17, 18, 19, 20), enb(lambda t: dolu - akis * t > alt_),
     '240 − 8t &gt; 80 → −8t &gt; −160 → t &lt; 20; en çok 19 dakika.', senaryo=True)

# ===== 14 hatalı adım =====
adim = [('I', '7 − 3x &lt; 19', '−3x &lt; 19 − 7'), ('II', '−3x &lt; 12', 'x &lt; −4'), ('III', 'en büyük tam sayı', 'x = −5'), ('IV', '−5, sayı doğrusunda', 'işaretlenir')]
assert kume(lambda x: 7 - 3 * x < 19) == kume(lambda x: -3 * x < 19 - 7)
assert kume(lambda x: -3 * x < 12) != kume(lambda x: x < -4)
assert enb(lambda x: x < -4) == -5
s14 = ('<table class="adim">' + ''.join(f'<tr><th>{a}. adım</th><td>{b}{" → " if a != "IV" else " "}{c}</td></tr>' for a, b, c in adim) + '</table>')
ekle('Kaan, 7 − 3x &lt; 19 eşitsizliğini sağlayan bir tam sayıyı aşağıdaki adımlarla arıyor.', s14, 'Kaan <u>ilk</u> hatayı kaçıncı adımda yapmıştır?',
     [(a, a) for a, _, _ in adim], 'II', '−3’e bölerken yön değişmeli: x &gt; −4 olmalıydı.', sirali=False)

# ===== 15 tişört =====
gider, fiyat, kar = 900, 60, 500
tisort = lambda x, y: cok([(x + 18, y), (x + 34, y), (x + 42, y + 9), (x + 50, y), (x + 66, y), (x + 86, y + 20), (x + 72, y + 34),
                            (x + 64, y + 27), (x + 64, y + 82), (x + 20, y + 82), (x + 20, y + 27), (x + 12, y + 34), (x - 2, y + 20)])
s15 = svg(300, 122, tisort(30, 14), yazi(72, 70, 'LGS', 16), yazi(72, 116, f'tanesi {fiyat} TL', 14),
          dik(164, 26, 124, 66, AA, A, 1.6, 10), yazi(226, 52, 'Baskı kalıbı', 13, KOYU), yazi(226, 78, f'{gider} TL', 19, KOYU))
ekle(f'Bir okul kulübü, {gider} TL’lik tek gider yaparak tişört satacaktır. Satış gelirinden bu gider çıkınca en az {kar} TL kalması isteniyor.', s15,
     'En az kaç tişört satılmalıdır?', sayilar(9, 15, 23, 24), enk(lambda n: fiyat * n - gider >= kar),
     '60n − 900 ≥ 500 → 60n ≥ 1400 → n ≥ 23,3…; en az 24.', senaryo=True)

# ===== 16 ikizkenar üçgen =====
taban, cevre = 7, 31
s16 = svg(250, 154, cok([(85, 130), (165, 130), (125, 10)]), yazi(125, 150, f'{taban} cm', 16), yazi(96, 68, 'x cm', 16, KK, 'end'), yazi(154, 68, 'x cm', 16, KK, 'start'))
ekle(f'Şekildeki ikizkenar üçgenin çevresi en az {cevre} cm’dir. x bir tam sayıdır.', s16, 'x’in alabileceği en küçük değer kaçtır?',
     sayilar(11, 12, 13, 19), enk(lambda x: 2 * x + taban >= cevre and 2 * x > taban), '2x + 7 ≥ 31 → x ≥ 12')

# ===== 17 en küçük tam sayı =====
ekle('Aşağıdaki eşitsizliği sağlayan x tam sayıları düşünülüyor.', '<div class="ifade">x/(−4) + 1 &lt; 3</div>',
     'x’in alabileceği en küçük değer kaçtır?', sayilar(-7, -3, 7, 9), enk(lambda x: Q(x, -4) + 1 < 3),
     'x/(−4) &lt; 2 → x &gt; −8; en küçük tam sayı −7.')

# ===== 18 kitap =====
sayfa, okunan, gun = 420, 96, 9
s18 = svg(312, 118, cok([(20, 22), (86, 34), (152, 22), (152, 92), (86, 104), (20, 92)], '#fff', KK, 2), cz(86, 34, 86, 104),
          *[cz(32, 42 + i * 13, 74, 50 + i * 13, '#7fb3bd', 2) + cz(98, 50 + i * 13, 140, 42 + i * 13, '#7fb3bd', 2) for i in range(4)],
          yazi(236, 36, f'Toplam: {sayfa} sayfa', 14.5), yazi(236, 66, f'Okunan: {okunan} sayfa', 14.5), yazi(236, 96, f'Kalan süre: {gun} gün', 14.5))
ekle('Mert, kitabını bitirmek için kalan her gün eşit sayıda, x sayfa okuyacaktır.', s18,
     'Kitabın süresinde bitmesi için x en az kaç olmalıdır?', sayilar(32, 34, 35, 36), enk(lambda x: okunan + gun * x >= sayfa),
     '96 + 9x ≥ 420 → 9x ≥ 324 → x ≥ 36', senaryo=True)

# ===== 19 çözümden eşitsizliğe =====
dort = [('2x + 3 ≤ 9', lambda x: 2 * x + 3 <= 9), ('x − 3 &gt; 0', lambda x: x - 3 > 0),
        ('−2x + 3 ≤ −3', lambda x: -2 * x + 3 <= -3), ('−2x − 3 ≥ 3', lambda x: -2 * x - 3 >= 3)]
ekle('Aşağıda bir eşitsizliğin çözüm kümesi gösterilmiştir.', svg(312, 70, dogru(30, 3, True, True)), 'Bu eşitsizlik hangisi olabilir?',
     [(s, kume(f)) for s, f in dort], kume(lambda x: x >= 3), 'Gösterilen küme x ≥ 3. −2x + 3 ≤ −3 → −2x ≤ −6 → x ≥ 3', sirali=False)

# ===== 20 eşitsizlikten duruma =====
# her durumun eşitsizliği ayrı yazılır; yalnız biri 4x − 30 > 90 ile aynı kümeyi verir
durum = [('Tanesi x TL olan 4 biletten 30 TL indirim yapılınca ödenen para 90 TL’den fazladır.', lambda x: 4 * x - 30 > 90),
         ('Tanesi x TL olan 4 bilet ve 30 TL’lik mısır için ödenen para 90 TL’den fazladır.', lambda x: 4 * x + 30 > 90),
         ('Tanesi x TL olan 4 biletten 30 TL indirim yapılınca ödenen para en az 90 TL’dir.', lambda x: 4 * x - 30 >= 90),
         ('x TL’nin 30 TL’si harcanınca kalan paranın 4 katı 90 TL’den fazladır.', lambda x: 4 * (x - 30) > 90)]
ekle('<span class="nw">4x − 30 &gt; 90</span> eşitsizliği aşağıdaki durumlardan hangisini anlatır?', '', '',
     [(s, kume(f)) for s, f in durum], kume(lambda x: 4 * x - 30 > 90),
     '4x: 4 biletin tutarı; −30: indirim; “90’dan fazla”: &gt; 90.', senaryo=True, sirali=False, kolon=1)

# ---------- denetim ----------
assert len(SORU) == 20
senaryolu = [i for i, z in enumerate(SORU, 1) if z['senaryo']]
assert 6 <= len(senaryolu) <= 7, senaryolu
anahtar = ''.join(z['harf'] for z in SORU)
assert Counter(anahtar) == Counter(A=5, B=5, C=5, D=5), (anahtar, Counter(anahtar))
assert not any(anahtar[i] == anahtar[i + 1] == anahtar[i + 2] for i in range(18)), anahtar

# ---------- sayfa ----------
# her test sayfası iki sütun; sütundaki sorular sayfa boyuna eşit aralıkla yayılır (altta boşluk kalmaz)
SAYFA = [((1, 2, 3), (4, 5)), ((6, 7, 8, 9), (10, 11, 12, 13)), ((14, 15, 16), (17, 18, 19, 20))]
# şekil ölçeği: sütunlar sayfaya tam otursun
OLCEK = {1: .66, 2: .92, 3: .66, 11: .78, 13: .74, 16: 1.1, 18: .8, 20: .78}


def olcekle(s, f):
    return re.sub(r'(<svg viewBox="[^"]+") width="(\d+)" height="(\d+)"',
                  lambda g: f'{g[1]} width="{int(g[2]) * f:.0f}" height="{int(g[3]) * f:.0f}"', s, count=1)


def soru(n):
    z = dict(SORU[n - 1])
    z['sekil'] = olcekle(z['sekil'], OLCEK.get(n, 1))
    k = z['kolon'] or (2 if n in (1, 3, 6, 9, 12, 19) else 4)
    if n == 4:
        k = 1
    return (f'<div class="soru"><span class="no">{n}</span><p>{z["metin"]}</p>{z["sekil"]}<p>{z["sor"]}</p>'
            f'<div class="siklar{" cizgili" if n == 4 else ""}" style="grid-template-columns:repeat({k},1fr)">'
            + ''.join(f'<div class="sik"><b>{h})</b> {o}</div>' for h, o in zip('ABCD', z['sik'])) + '</div></div>')


def sayfa(i, sol, sag):
    return (f'<div class="sorular s{i}">' + ''.join(
        '<div class="dol">' + ''.join(soru(n) for n in c) + '</div>' for c in (sol, sag)) + '</div>')


assert sorted(n for s in SAYFA for c in s for n in c) == list(range(1, 21))
sorular = ''.join(('<div style="break-before:page"></div>' if i else '') + sayfa(i, *s) for i, s in enumerate(SAYFA))
tablo = ('<table class="anahtar">' + ''.join(
    '<tr>' + ''.join(f'<th>{i + j + 1}</th>' for j in range(10)) + '</tr><tr>'
    + ''.join(f'<td>{SORU[i + j]["harf"]}</td>' for j in range(10)) + '</tr>' for i in (0, 10)) + '</table>')
cozumler = ''.join(f'<div class="cozum"><b>{i}.</b> {z["cozum"]}</div>' for i, z in enumerate(SORU, 1))

CSS = TEMALAR['lgs'] + '''
.serit{background:var(--mz1);border-left-color:var(--mavi)}
.sorular{column-count:auto;display:flex;gap:34px;font-size:13.5px;line-height:1.45}
.dol{flex:1 1 0;min-width:0;display:flex;flex-direction:column;justify-content:space-between;height:952px}
.sorular{gap:16px}.dol+.dol{border-left:1px solid #c4e3e8;padding-left:16px}
.s0 .dol{height:718px}
.soru{margin:0}.soru p{margin:0 0 6px}
.soru svg{display:block;margin:6px auto 9px}
.siklar{margin-top:8px;gap:8px 6px;font-size:14.5px}
.sik{white-space:nowrap}.s2 .siklar[style*="repeat(1,"] .sik{white-space:normal;font-size:13.5px;line-height:1.4}
.cizgili .sik{display:flex;align-items:flex-start;gap:4px}.cizgili .sik svg{margin:0}
.cizgili{gap:4px}
.nw{white-space:nowrap}
.s2 .ifade{padding:6px}
.ifade{text-align:center;font-size:19px;font-weight:700;color:var(--lacivert);background:var(--mz1);border:1px solid var(--kenar);border-radius:9px;padding:13px 6px;margin:6px 0 9px}
.adim{width:100%;border-collapse:collapse;margin:6px 0 9px;font-size:13px}.adim th,.adim td{border:1px solid #a9d6de;padding:13px 7px;text-align:left}
.adim th{background:var(--mz2);color:var(--lacivert);white-space:nowrap}
.anahtar{width:calc(100% - 2px)!important}.anahtar th,.anahtar td{border-color:#8fc6cf}
.cozumler{font-size:12.8px;line-height:19px}.cozum{margin-bottom:9px}
body>.serit,body>.bolum,.baslik-kutusu{margin-right:2px}
'''
H = ('<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8">'
     '<meta name="ust-yazi" content="8. Sınıf Matematik • Eşitsizlikler"><meta name="tema" content="lgs">'
     f'<meta name="qr" content="https://pdf.mustafaktoriyel.com/k/{PID}/">'
     f'<link rel="stylesheet" href="../sablon.css"><title>Eşitsizlikler – Yeni Nesil Test</title><style>{CSS}</style></head><body>'
     '<div class="baslik-kutusu"><img class="logo-tam" src="../logo-tam.png" alt="mustafaktoriyel"><div><h1>8. Sınıf Matematik<br>'
     'Eşitsizlikler – Yeni Nesil Test</h1><div class="alt">Eşitsizlik yazma&nbsp;• Sayı doğrusu&nbsp;• Eşitsizlik çözme&nbsp;• '
     'Negatifle çarpma ve bölme&nbsp;• Problemler</div></div></div>'
     '<div class="bilgi"><span class="a">Adı Soyadı:</span><span class="b">Sınıf:</span><span class="c">No:</span><span class="d">Süre: 30 dk</span></div>'
     '<div class="serit">Bu test <b>20 sorudan</b> oluşmaktadır. Her sorunun yalnızca bir doğru cevabı vardır. '
     'Önce <b>Eşitsizlikler Konu Özetini</b> gözden geçirmen önerilir.</div>'
     f'<div class="bolum">EŞİTSİZLİKLER <span class="t">(Sorular 1–20)</span></div>{sorular}'
     f'<div style="break-before:page"></div><div class="bolum">CEVAP ANAHTARI</div>{tablo}'
     f'<div class="bolum">KISA ÇÖZÜMLER</div><div class="cozumler">{cozumler}</div></body></html>')
with open(os.path.join(D, 'test.html'), 'w', encoding='utf-8') as f:
    f.write(H)
print(anahtar, 'senaryolu:', senaryolu)
