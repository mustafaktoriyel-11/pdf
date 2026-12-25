"""6. Sınıf Cebirsel İfadeler ve Örüntüler yeni nesil test (20 soru, 4 şık). Kullanım: python3 uret.py  ->  test.html
Her cevap, sorunun verilerinden hesaplanır; dört şıktan yalnız birinin doğru olduğu assert ile denetlenir."""
import os, sys, math
from collections import Counter
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.dont_write_bytecode = True
from ayt_ozet import TEMALAR

PID = '6-sinif-cebirsel-dusunme-yeni-nesil-test'
K, KK, DOLGU, ACIK, KOYU = '#007A91', '#00525F', '#d4eef2', '#ecf9fb', '#222'
A, AA, SOLUK = '#a86400', '#ffe6a8', '#5f7378'


# ---------- SVG ----------
def svg(w, h, *g, gen=None):
    """gen: sayfaya sığdırmak için çizimin gösterim genişliği."""
    gen = gen or w
    assert gen <= 322
    return f'<svg viewBox="0 0 {w} {h}" width="{gen}" height="{h * gen / w:.0f}">{"".join(g)}</svg>'


def yazi(x, y, m, boy=15, renk=KK, hiza='middle'):
    return (f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{hiza}" font-family="DejaVu Sans" font-size="{boy}" '
            f'font-weight="700" fill="{renk}">{m}</text>')


def cz(a, b, c, d, renk=KOYU, kal=2.2, kesik=False):
    ek = ' stroke-dasharray="5 4"' if kesik else ''
    return f'<line x1="{a:.1f}" y1="{b:.1f}" x2="{c:.1f}" y2="{d:.1f}" stroke="{renk}" stroke-width="{kal}" stroke-linecap="round"{ek}/>'


def dik(x, y, w, h, dolgu=DOLGU, renk=KK, kal=1.6, rx=0):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{dolgu}" stroke="{renk}" stroke-width="{kal}"/>'


def cok(ps, dolgu=DOLGU, renk=KK, kal=2.2):
    return (f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in ps)}" fill="{dolgu}" stroke="{renk}" '
            f'stroke-width="{kal}" stroke-linejoin="round"/>')


def daire(x, y, r, dolgu=KOYU, renk=None, kal=1.6):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{dolgu}" stroke="{renk or dolgu}" stroke-width="{kal}"/>'


def yon(cx, cy, r, a):
    return cx + r * math.cos(math.radians(a)), cy - r * math.sin(math.radians(a))


def ok(x, y, a, renk=KOYU, b=10):
    p, q = yon(x, y, b, a + 155), yon(x, y, b, a - 155)
    return f'<path d="M{x:.1f} {y:.1f}L{p[0]:.1f} {p[1]:.1f}L{q[0]:.1f} {q[1]:.1f}Z" fill="{renk}"/>'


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
    SORU.append(dict(metin=metin, sekil=sekil, sor=sor, sik=[s for s, _ in siklar], harf='ABCD'[uyan[0]],
                     cozum=cozum, senaryo=senaryo))


def say(*v):
    return [(str(x), x) for x in v]


def der(*v):
    return [(f'{x}°', x) for x in v]


def ifade(*satir, w=300, boy=22):
    h = 24 + 34 * len(satir)
    return svg(w, h, dik(2, 2, w - 4, h - 4, ACIK, '#b4dde4', 1.4, 10),
               *[yazi(w / 2, 36 + 34 * i, m, boy) for i, m in enumerate(satir)])


def deg(f):
    """ifadenin birçok değerdeki sonucu: denk ifadeler aynı diziyi verir."""
    return tuple(f(v) for v in range(2, 12))


def ifs(*ciftler):
    return [(y, deg(f)) for y, f in ciftler]


def say(*v):
    return [(str(x), x) for x in v]


# ===== 1 sözden ifadeye =====
SISE = 3
g = [dik(36, 30, 70, 84, DOLGU, KK, 2.6, 12), dik(56, 14, 30, 18, AA, A, 2, 3), yazi(71, 70, 't', 22), yazi(71, 94, 'litre', 14),
     cz(122, 72, 150, 72, A, 3), ok(158, 72, 0, A)]
for i in range(SISE):
    x = 174 + i * 40
    g += [dik(x, 50, 28, 64, ACIK, KK, 2, 8), dik(x + 8, 38, 12, 14, AA, A, 1.6, 2)]
ekle(f'Bir bidonda t litre meyve suyu vardır. Suyun tamamı {SISE} eş şişeye eşit olarak paylaştırılıyor.', svg(300, 122, *g),
     'Bir şişedeki meyve suyu kaç litredir?',
     ifs(('3t', lambda t: 3 * t), ('t ÷ 3', lambda t: t / 3), ('t − 3', lambda t: t - 3), ('t + 3', lambda t: t + 3)),
     deg(lambda t: t / SISE), 't litre 3 eşit parçaya bölünür: t ÷ 3', sirali=False)

# ===== 2 araçlar =====
ARAC = (('otomobil', 4, 'a'), ('motosiklet', 2, 'm'))


def arac(x, ad, teker, harf):
    g = [dik(x, 4, 148, 96, ACIK, '#b4dde4', 1.4, 10)]
    if teker == 4:
        g += [cok([(x + 40, 40), (x + 54, 20), (x + 96, 20), (x + 112, 40)], DOLGU, KK, 2), dik(x + 24, 38, 102, 24, DOLGU, KK, 2, 8),
              daire(x + 46, 64, 11, '#fff', KOYU, 3), daire(x + 104, 64, 11, '#fff', KOYU, 3)]
    else:
        g += [daire(x + 44, 60, 15, 'none', KOYU, 3), daire(x + 106, 60, 15, 'none', KOYU, 3),
              cz(x + 44, 60, x + 68, 38, KK, 4), cz(x + 68, 38, x + 94, 38, KK, 6), cz(x + 94, 38, x + 106, 60, KK, 4),
              cz(x + 94, 38, x + 86, 20, KK, 3), cz(x + 86, 20, x + 98, 18, KK, 3)]
    g.append(yazi(x + 74, 93, f'{harf} tane {ad}', 13))
    return ''.join(g)


s = svg(308, 104, arac(2, *ARAC[0]), arac(158, *ARAC[1]))
ekle('Bir otoparkta a otomobil ve m motosiklet vardır. Her otomobilin 4, her motosikletin 2 tekerleği bulunur.', s,
     'Otoparktaki araçların toplam tekerlek sayısı hangisidir?',
     [(y, tuple(f(a, m) for a in range(1, 6) for m in range(1, 6))) for y, f in (
         ('6(a + m)', lambda a, m: 6 * (a + m)), ('2a + 4m', lambda a, m: 2 * a + 4 * m),
         ('4a + 2m', lambda a, m: 4 * a + 2 * m), ('a + m + 6', lambda a, m: a + m + 6))],
     tuple(ARAC[0][1] * a + ARAC[1][1] * m for a in range(1, 6) for m in range(1, 6)),
     'Otomobiller 4a, motosikletler 2m: 4a + 2m', senaryo=True, sirali=False)

# ===== 3 katsayı ve sabit terim: yanlış ifade =====
kats = {'r': 8, 's': 1}
sab, TERIM = 3, 3
sik3 = (('s’nin katsayısı 0’dır.', kats['s'] == 0), ('r’nin katsayısı 8’dir.', kats['r'] == 8),
        ('Sabit terim 3’tür.', sab == 3), ('Üç terim vardır.', len(kats) + 1 == TERIM))
ekle('Aşağıdaki kartta bir cebirsel ifade yazılıdır.', ifade('8r + s + 3', boy=28), 'Bu ifadeyle ilgili hangisi <u>yanlıştır</u>?',
     list(sik3), False, 's = 1 · s olduğundan s’nin katsayısı 1’dir.', sirali=False)

# ===== 4 terim sayısı ve sabit terim =====
kart = {'P': ['5a', '2b'], 'R': ['5a', '2b', '8'], 'S': ['a', '5'], 'T': ['2a', 'b', '5']}
g = []
for i, (h, t) in enumerate(kart.items()):
    x, y = 2 + (i % 2) * 154, 2 + (i // 2) * 56
    g += [dik(x, y, 148, 48, ACIK, KK, 1.6, 9), yazi(x + 18, y + 30, h, 13, A), yazi(x + 86, y + 30, ' + '.join(t), 15)]
ekle('P, R, S ve T kartlarında birer cebirsel ifade yazılıdır.', svg(308, 108, *g),
     'Hangi kartta 3 terim vardır ve sabit terim 5’tir?',
     [(h, len(t) == 3 and [x for x in t if x.isdigit()] == ['5']) for h, t in kart.items()], True,
     'T kartı: 2a, b, 5 üç terimdir; sabit terim 5’tir.', sirali=False)

# ===== 5 iki kiralama ücreti =====
SAAT = 6
ua, ub = lambda h: 20 + 4 * h, lambda h: 7 * h
g = []
for i, (ad, m) in enumerate((('A firması', '(20 + 4s) TL'), ('B firması', '7s TL'))):
    x = 8 + i * 150
    g += [dik(x, 4, 134, 66, ACIK, KK, 1.8, 10), yazi(x + 67, 25, ad, 13, A), yazi(x + 67, 54, m, 17)]
ekle('İki firmada bisikleti s saat kiralamanın ücreti kartlarda yazılıdır.', svg(300, 74, *g),
     f'{SAAT} saat için hangi firma kaç TL daha ucuzdur?',
     [(f'{ad}, {fark} TL', (ad, fark)) for ad, fark in (('A', 2), ('A', 18), ('B', 2), ('B', 18))],
     ('A' if ua(SAAT) < ub(SAAT) else 'B', abs(ua(SAAT) - ub(SAAT))),
     'A: 20 + 4 · 6 = 44 TL, B: 7 · 6 = 42 TL. B, 2 TL ucuzdur.', senaryo=True, sirali=False)

# ===== 6 kamp =====
KISI, GOREVLI, CADIR = 4, 3, 9
g = []
for i in range(3):
    x = 14 + i * 74
    g += [cok([(x, 66), (x + 32, 14), (x + 64, 66)], AA, A, 2), cok([(x + 22, 66), (x + 32, 36), (x + 42, 66)], '#fff', A, 1.6)]
g += [yazi(262, 52, '…', 24), yazi(125, 88, 'ç tane çadır, her birinde 4 öğrenci', 13)]
ekle(f'Bir kampta ç çadırın her birinde {KISI} öğrenci kalıyor. Kampta ayrıca {GOREVLI} görevli vardır.', svg(300, 96, *g),
     f'Çadır sayısı {CADIR} olduğunda kampta toplam kaç kişi bulunur?', say(36, 39, 48, 63), KISI * CADIR + GOREVLI,
     '4ç + 3 ifadesinde ç = 9: 36 + 3 = 39', senaryo=True)

# ===== 7 hedef tahtası =====
x7, y7 = 9, 4
ic, dis = [(132, 56), (162, 72)], [(96, 60), (150, 118), (200, 76)]
g = [daire(148, 72, 66, ACIK, KK, 2.4), daire(148, 72, 34, AA, A, 2.4), yazi(148, 98, 'x', 17, A), yazi(148, 27, 'y', 17)]
for px, py in ic + dis:
    g += [cz(px - 5, py - 5, px + 5, py + 5, KOYU, 3), cz(px - 5, py + 5, px + 5, py - 5, KOYU, 3)]
assert all(math.dist(p, (148, 72)) < 34 for p in ic) and all(34 < math.dist(p, (148, 72)) < 66 for p in dis)
ekle('Bir hedefte iç bölgeye isabet eden ok x puan, dış bölgeye isabet eden ok y puan kazandırıyor. Okların yerleri × ile gösterilmiştir.',
     svg(300, 142, *g), f'x = {x7} ve y = {y7} ise toplam puan kaçtır?',
     say(30, 35, 45, 65), len(ic) * x7 + len(dis) * y7, '2x + 3y = 2 · 9 + 3 · 4 = 30', senaryo=False)

# ===== 8 para =====
g = []
for i, (m, t) in enumerate((('başta', '9c TL'), ('harcadı', '4c TL'), ('kazandı', '2c TL'))):
    x = 8 + i * 100
    g += [dik(x, 4, 84, 60, AA if i else ACIK, A if i else KK, 1.8, 9), yazi(x + 42, 26, m, 13, SOLUK), yazi(x + 42, 52, t, 19)]
g += [ok(104, 34, 0, A), ok(204, 34, 0, A)]
ekle('Ayşe’nin 9c TL’si vardı. Önce 4c TL harcadı, sonra 2c TL kazandı.', svg(300, 70, *g), 'Ayşe’nin şimdi kaç TL’si vardır?',
     ifs(('3c', lambda c: 3 * c), ('5c', lambda c: 5 * c), ('15c', lambda c: 15 * c), ('7c', lambda c: 7 * c)),
     deg(lambda c: 9 * c - 4 * c + 2 * c), '9c − 4c + 2c = 7c', sirali=False)

# ===== 9 uç uca kurdeleler =====
UZUN_N, KISA_N, KISA_CM = 5, 4, 3
g, x = [], 4
for i in range(UZUN_N):
    g += [dik(x, 20, 38, 24, DOLGU, KK, 1.8, 3), yazi(x + 19, 37, 't', 15)]
    x += 38
for i in range(KISA_N):
    g += [dik(x, 20, 27, 24, AA, A, 1.8, 3), yazi(x + 13.5, 37, str(KISA_CM), 14, A)]
    x += 27
g.append(yazi(153, 66, 'uzunluklar santimetredir', 12, SOLUK))
ekle(f'Her biri t cm olan {UZUN_N} mavi kurdele ile her biri {KISA_CM} cm olan {KISA_N} sarı kurdele uç uca ekleniyor.',
     svg(306, 74, *g), 'Oluşan şeridin uzunluğu kaç santimetredir?',
     ifs(('5t + 4', lambda t: 5 * t + 4), ('5t + 12', lambda t: 5 * t + 12), ('8t + 4', lambda t: 8 * t + 4), ('17t', lambda t: 17 * t)),
     deg(lambda t: sum([t] * UZUN_N) + sum([KISA_CM] * KISA_N)), '5 · t + 4 · 3 = 5t + 12', sirali=False)

# ===== 10 denk olmayan =====
sik10 = (('p + p + 4p', lambda p: p + p + 4 * p), ('8p − 2p', lambda p: 8 * p - 2 * p),
         ('3p + 3p', lambda p: 3 * p + 3 * p), ('6 + p', lambda p: 6 + p))
ekle('Aşağıda bir cebirsel ifade verilmiştir.', ifade('6p', boy=30), 'Hangisi bu ifadeye denk <u>değildir</u>?',
     [(y, deg(f) == deg(lambda p: 6 * p)) for y, f in sik10], False,
     '6 + p, p’ye 6 eklemektir; diğer üçü 6p eder.', sirali=False)

# ===== 11 parantez açınca katsayı ve sabit terim =====
C11, K11, S11 = 3, 2, 5
ekle('Aşağıdaki ifade, parantez açılarak yazılacaktır.', ifade(f'{C11}({K11}k + {S11})', boy=28),
     'Yeni yazılışta k’nin katsayısı ile sabit terimin toplamı kaçtır?',
     say(21, 17, 11, 10), C11 * K11 + C11 * S11, '3(2k + 5) = 6k + 15; 6 + 15 = 21', sirali=False)

# ===== 12 iki kartın toplamı =====
g = []
for i, (h, m) in enumerate((('K', '2(m + 4)'), ('L', '3(m + 1)'))):
    x = 8 + i * 150
    g += [dik(x, 4, 134, 66, ACIK, KK, 1.8, 10), yazi(x + 67, 24, f'{h} kartı', 12, A), yazi(x + 67, 54, m, 21)]
ekle('K ve L kartlarında birer cebirsel ifade yazılıdır.', svg(300, 76, *g), 'İki kartın toplamı hangisine denktir?',
     ifs(('5m + 5', lambda m: 5 * m + 5), ('5m + 7', lambda m: 5 * m + 7), ('5m + 11', lambda m: 5 * m + 11), ('16m', lambda m: 16 * m)),
     deg(lambda m: 2 * (m + 4) + 3 * (m + 1)), '2m + 8 + 3m + 3 = 5m + 11', sirali=False)

# ===== 13 kuraldan iki adım =====
kural = lambda n: 6 * n - 1
ekle('Bir sayı örüntüsünün n. adımının kuralı kartta verilmiştir.', ifade('6n − 1', boy=28),
     '4. ve 5. adımlardaki sayıların toplamı kaçtır?', say(48, 52, 54, 58), kural(4) + kural(5),
     '4. adım 23, 5. adım 29: toplam 52')

# ===== 14 kitap okuma =====
gun = [14, 18, 22]
g = []
for i, v in enumerate(gun):
    x = 8 + i * 84
    g += [dik(x, 4, 74, 70, ACIK, KK, 1.8, 8), dik(x, 4, 74, 24, DOLGU, KK, 1.8, 8),
          yazi(x + 37, 22, f'{i + 1}. gün', 13), yazi(x + 37, 52, str(v), 22), yazi(x + 37, 68, 'sayfa', 11, SOLUK)]
g.append(yazi(276, 46, '…', 24))
ekle('Emre her gün, bir önceki günden aynı sayıda fazla sayfa okuyor. İlk üç gün okudukları verilmiştir.', svg(300, 80, *g),
     'Emre bu düzenle 10. gün kaç sayfa okur?', say(40, 46, 50, 54), gun[0] + 9 * (gun[1] - gun[0]),
     'Her gün 4 sayfa artar: 14, 18, 22, …, 10. gün 50', senaryo=True)


# ===== 15 üç kollu nokta örüntüsü =====
def kollu(cx, cy, n):
    g = [daire(cx, cy, 5.5, A)]
    say_ = 1
    for a in (90, 210, 330):
        for i in range(1, n + 1):
            g.append(daire(*yon(cx, cy, 14 * i, a), 5.5, K))
            say_ += 1
    return ''.join(g), say_


g, nokta = [], []
for n, cx in ((1, 40), (2, 120), (3, 236)):
    s_, v = kollu(cx, 58, n)
    nokta.append(v)
    g += [s_, yazi(cx, 112, f'{n}. adım', 13)]
ekle('Noktalarla kurulan bir örüntünün ilk üç adımı verilmiştir. Her adımda her kola 1 nokta eklenir.', svg(300, 118, *g),
     '8. adımda kaç nokta olur?', say(18, 22, 24, 25), nokta[0] + 7 * (nokta[1] - nokta[0]),
     'Ortada 1, üç kolda 8’er nokta: 3 · 8 + 1 = 25')

# ===== 16 grafik =====
nk = [(1, 2), (2, 6), (3, 10), (4, 14)]
ox, oy, bx, by = 40, 138, 56, 8.4
g = []
for _, v in nk:
    g += [cz(ox, oy - v * by, ox + 4.3 * bx, oy - v * by, '#c4e3e8', 1.2), yazi(ox - 9, oy - v * by + 5, str(v), 13, KK, 'end')]
g += [cz(ox, oy, ox + 4.4 * bx, oy), ok(ox + 4.5 * bx, oy, 0), cz(ox, oy, ox, 12), ok(ox, 5, 90),
      yazi(ox + 9, 11, 'sayı', 12, KK, 'start'), yazi(ox + 2.5 * bx, oy + 36, 'adım', 12)]
for n, v in nk:
    g += [cz(ox + n * bx, oy, ox + n * bx, oy - v * by, '#9fc9d1', 1.2, True), daire(ox + n * bx, oy - v * by, 5.5, K),
          yazi(ox + n * bx, oy + 17, str(n), 13)]
ekle('Grafikteki örüntünün artışı aynı biçimde sürüyor.', svg(300, 180, *g, gen=225),
     '7. adımdaki sayı kaçtır?', say(26, 28, 30, 32), nk[0][1] + 6 * (nk[1][1] - nk[0][1]),
     'Her adımda 4 artar: 18, 22, 26')


# ===== 17 iki çokgen =====
def cokgen(n, cx, cy, r):
    return cok([yon(cx, cy, r, 90 + 360 * i / n) for i in range(n)], DOLGU, KK, 2.4)


ic_top = lambda n: (n - 2) * 180
ekle('Şekilde dört kenarlı ve yedi kenarlı iki çokgen verilmiştir.', svg(300, 132, cokgen(4, 76, 68, 62), cokgen(7, 220, 68, 64)),
     'Yedi kenarlının iç açıları toplamı, dört kenarlınınkinden kaç derece fazladır?', [(f'{v}°', v) for v in (180, 360, 540, 900)],
     ic_top(7) - ic_top(4), '5 · 180° − 2 · 180° = 900° − 360° = 540°')

# ===== 18 pistte dönüş =====
N18, KOSE = 10, 3
p = [yon(130, 70, 62, 360 * i / N18) for i in range(N18)]
g = [cok(p, ACIK, KK, 2.4), yazi(130, 76, 'pist', 14)]
for px, py in p[1:1 + KOSE]:
    g.append(daire(px, py, 6, A))
g += [daire(*p[0], 6, K), yazi(p[0][0] + 12, p[0][1] + 5, 'başlangıç', 12, KK, 'start')]
ekle(f'Pist, düzgün on kenarlı çokgen biçimindedir. Ali her köşede dış açı kadar döner. Turuncu işaretli {KOSE} köşeden geçiyor.', svg(280, 140, *g, gen=290),
     'Ali bu 3 köşede toplam kaç derece döner?', [(f'{v}°', v) for v in (36, 108, 360, 432)], KOSE * 360 // N18,
     'Bir dış açı 360° ÷ 10 = 36°; 3 · 36° = 108°', senaryo=True)

# ===== 19 çıktıdan algoritmaya =====
alg = (('x’i 3 ile çarp, sonra 4 ekle.', lambda x: x * 3 + 4), ('x’e 4 ekle, sonra 3 ile çarp.', lambda x: (x + 4) * 3),
       ('x’i 4 ile çarp, sonra 3 ekle.', lambda x: x * 4 + 3), ('x’i 7 ile çarp.', lambda x: x * 7))
g = [dik(70, 2, 160, 34, '#fff', KK, 1.8, 17), yazi(150, 25, 'x sayısını al', 14), cz(150, 36, 150, 48), ok(150, 52, 270),
     dik(70, 52, 160, 34, AA, A, 1.8, 4), yazi(150, 76, '?', 20, A), cz(150, 86, 150, 98), ok(150, 102, 270),
     dik(70, 102, 160, 34, '#fff', KK, 1.8, 17), yazi(150, 125, 'Çıktı: 3x + 4', 15)]
ekle('Akış şemasındaki “?” yerine bir komut yazılacaktır.', svg(300, 140, *g), 'Hangi komut bu çıktıyı verir?',
     ifs(*alg), deg(lambda x: 3 * x + 4), 'Önce 3x elde edilir, sonra 4 eklenir.', sirali=False)

# ===== 20 hatalı adım =====
y_ = 7          # satırların denkliği birçok değerde denetlenir
satirlar = [('3(y + 4) + 2y', lambda y: 3 * (y + 4) + 2 * y), ('3y + 12 + 2y', lambda y: 3 * y + 12 + 2 * y),
            ('3y + 2y + 12', lambda y: 3 * y + 2 * y + 12), ('5y + 12', lambda y: 5 * y + 12), ('17y', lambda y: 17 * y)]
ilk = next(i for i in range(1, 5) if deg(satirlar[i][1]) != deg(satirlar[i - 1][1]))
g = []
for i, (m, _) in enumerate(satirlar):
    y = 4 + i * 36
    g += [dik(40, y, 228, 31, '#fff' if i else AA, KK if i else A, 1.6, 7),
          yazi(54, y + 21, f'{i}. adım' if i else 'İfade', 13, K, 'start'), yazi(190, y + 21, m, 16)]
ekle('Mert bir cebirsel ifadeyi adım adım sadeleştiriyor.', svg(308, 184, *g), 'Mert ilk hatayı kaçıncı adımda yapmıştır?',
     [('1. adım', 1), ('2. adım', 2), ('3. adım', 3), ('4. adım', 4)], ilk,
     '5y ile 12 toplanmaz; 4. adımda 17y yazılmış.', senaryo=True, sirali=False)

# ---------- denetim ----------
assert len(SORU) == 20
senaryolu = [i for i, z in enumerate(SORU, 1) if z['senaryo']]
assert 6 <= len(senaryolu) <= 7, senaryolu
anahtar = ''.join(z['harf'] for z in SORU)
assert Counter(anahtar) == Counter(A=5, B=5, C=5, D=5), (anahtar, Counter(anahtar))
assert not any(anahtar[i] == anahtar[i + 1] == anahtar[i + 2] for i in range(18)), anahtar


# ---------- sayfa ----------
def soru(n, z):
    k = 2 if max(len(x) for x in z['sik']) > 9 or sum(len(x) for x in z['sik']) > 19 else 4
    k = 1 if max(len(x) for x in z['sik']) > 20 else k
    return (f'<div class="soru"><span class="no">{n}</span><p>{z["metin"]}</p>{z["sekil"]}<p>{z["sor"]}</p>'
            f'<div class="siklar" style="grid-template-columns:repeat({k},1fr)">'
            + ''.join(f'<div class="sik"><b>{h})</b> {o}</div>' for h, o in zip('ABCD', z['sik'])) + '</div></div>')


# sayfa sayfa iki sütun; sütundaki sorular boyu paylaşır, boş kalan yer işlem alanı olur.
SUTUN = [[(1, 2), (3, 4)], [(5, 6, 7), (8, 9, 10)], [(11, 12, 13), (14, 15, 16)], [(17, 18), (19, 20)]]
ISLEM = {(i, j) for i in range(4) for j in range(2)}
assert [n for sf in SUTUN for st in sf for n in st] == list(range(1, 21))
sorular = ''.join(
    f'<div class="sorular s{i}">' + ''.join(
        f'<div class="sutun{" is" if (i, j) in ISLEM else ""}">' + ''.join(soru(n, SORU[n - 1]) for n in st) + '</div>'
        for j, st in enumerate(sf)) + '</div>'
    for i, sf in enumerate(SUTUN))
tablo = ('<table class="anahtar">' + ''.join(
    '<tr>' + ''.join(f'<th>{i + j + 1}</th>' for j in range(10)) + '</tr><tr>'
    + ''.join(f'<td>{SORU[i + j]["harf"]}</td>' for j in range(10)) + '</tr>' for i in (0, 10)) + '</table>')
cozumler = ''.join(f'<div class="cozum"><b>{i}.</b> {z["cozum"]}</div>' for i, z in enumerate(SORU, 1))

CSS = TEMALAR['lgs'] + '''
.serit{background:var(--mz1);border-left-color:var(--mavi)}
.sorular{column-count:auto;display:grid;grid-template-columns:1fr 1fr;column-gap:34px;font-size:13.5px;line-height:1.45;height:972px;break-before:page}
.sorular.s0{height:720px;break-before:auto}
.sutun{display:flex;flex-direction:column;min-width:0}.sutun+.sutun{border-left:1px solid #c4e3e8;padding-left:17px;margin-left:-17px}
.soru{margin:0;flex:1 0 auto;padding-bottom:8px}
.is .soru{display:flex;flex-direction:column;padding-bottom:8px}.is .soru svg{flex:none;margin-left:auto;margin-right:auto}.is .no{align-self:flex-start}
.is .soru::after{content:"İşlem alanın";flex:1;min-height:26px;margin-top:8px;border:1px dashed #9fc9d1;border-radius:10px;padding:3px 9px;font-size:12px;color:#5f7378;background:radial-gradient(#b4d3d9 1px,transparent 1.2px) 0 0/18px 18px}.soru p{margin:0 0 6px}
.soru svg{display:block;margin:6px auto 9px}
.siklar{margin-top:8px;gap:8px 6px;font-size:14.5px}
.sik{white-space:nowrap}
.dg{display:inline-block;position:relative}.dg::before{content:"↔";position:absolute;left:0;right:0;top:-.68em;text-align:center;font-size:.85em;line-height:1}
.anahtar{width:calc(100% - 2px)!important}.anahtar th,.anahtar td{border-color:#8fc6cf}
.cozumler{font-size:12.8px;line-height:19px}.cozum{margin-bottom:9px}
body>.serit,body>.bolum,.baslik-kutusu{margin-right:2px}
'''
H = ('<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8">'
     '<meta name="ust-yazi" content="6. Sınıf Matematik • Cebirsel İfadeler ve Örüntüler"><meta name="tema" content="lgs">'
     f'<meta name="qr" content="https://pdf.mustafaktoriyel.com/k/{PID}/">'
     f'<link rel="stylesheet" href="../sablon.css"><title>Cebirsel İfadeler ve Örüntüler – Yeni Nesil Test</title><style>{CSS}</style></head><body>'
     '<div class="baslik-kutusu"><img class="logo-tam" src="../logo-tam.png" alt="mustafaktoriyel"><div><h1>6. Sınıf Matematik<br>'
     '<span style="font-size:17px;white-space:nowrap">Cebirsel İfadeler ve Örüntüler – Yeni Nesil Test</span></h1><div class="alt">Değişken&nbsp;• Terim ve katsayı&nbsp;• '
     'Denk ifadeler&nbsp;• Örüntüler&nbsp;• Çokgen açıları&nbsp;• Algoritmalar</div></div></div>'
     '<div class="bilgi"><span class="a">Adı Soyadı:</span><span class="b">Sınıf:</span><span class="c">No:</span><span class="d">Süre: 40 dk</span></div>'
     '<div class="serit">Bu test <b>20 sorudan</b> oluşmaktadır. Her sorunun yalnızca bir doğru cevabı vardır. '
     'Önce <b>Cebirsel İfadeler ve Örüntüler Konu Özetini</b> gözden geçirmen önerilir. Şekiller ölçekli değildir.</div>'
     f'<div class="bolum">CEBİRSEL İFADELER VE ÖRÜNTÜLER <span class="t">(Sorular 1–20)</span></div>{sorular}'
     f'<div style="break-before:page"></div><div class="bolum">CEVAP ANAHTARI</div>{tablo}'
     f'<div class="bolum">KISA ÇÖZÜMLER</div><div class="cozumler">{cozumler}</div></body></html>')
with open(os.path.join(D, 'test.html'), 'w', encoding='utf-8') as f:
    f.write(H)
print(anahtar, 'senaryolu:', senaryolu)
