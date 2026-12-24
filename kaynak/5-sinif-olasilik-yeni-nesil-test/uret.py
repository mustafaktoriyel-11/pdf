"""5. Sınıf Veriden Olasılığa yeni nesil test (20 soru, 4 şık). Kullanım: python3 uret.py  ->  test.html
Her cevap sorunun verilerinden (torba, çark, kart listeleri) yeniden hesaplanır; dört şıktan yalnız birinin doğru olduğu assert ile denetlenir."""
import math, os, sys
from collections import Counter
from fractions import Fraction as Q
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.dont_write_bytecode = True
from ayt_ozet import TEMALAR, kesir

PID = '5-sinif-olasilik-yeni-nesil-test'
K, KK, DOLGU, ACIK, KOYU = '#007A91', '#00525F', '#d4eef2', '#ecf9fb', '#222'
RENK = {'kırmızı': '#e4574c', 'mavi': '#3d7fd6', 'yeşil': '#2f9e62', 'sarı': '#f2c230', 'turuncu': '#f08a2c',
        'pembe': '#e572a8', 'boş': '#fff', 'gri': '#b8c2c5'}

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


def kucuk(s, k):
    """svg'yi viewBox'ı koruyarak küçültür."""
    w, h = (float(x) for x in s.split('viewBox="0 0 ')[1].split('"')[0].split())
    return s.replace(f' width="{w:g}" height="{h:g}">', f' width="{w * k:g}" height="{h * k:g}">', 1)


# ---------- soru kaydı ----------
SORU = []


def ekle(metin, sekil, sor, siklar, dogru, cozum, senaryo=False, sirali=True, kos=None, sutun=4):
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
                     cozum=cozum, senaryo=senaryo, sutun=sutun))




def top(x, y, renk, r=12):
    h = {'kırmızı': 'K', 'mavi': 'M', 'yeşil': 'Y', 'sarı': 'S', 'turuncu': 'T', 'pembe': 'P'}[renk]
    return (daire(x, y, r, RENK[renk], '#333', 1) + daire(x - r * .42, y - r * .42, r * .17, '#fff', 'none', 0)
            + yazi(x, y + r * .36, h, r * .95, '#222' if renk == 'sarı' else '#fff'))


def dilim(cx, cy, r, a, b, dolgu):
    P = lambda t: (cx + r * math.sin(2 * math.pi * t), cy - r * math.cos(2 * math.pi * t))
    (x1, y1), (x2, y2) = P(a), P(b)
    return (f'<path d="M{cx} {cy}L{x1:.2f} {y1:.2f}A{r} {r} 0 {int(b - a > .5)} 1 {x2:.2f} {y2:.2f}Z" fill="{dolgu}" '
            f'stroke="{KK}" stroke-width="1.6"/>')


def cark(cx, cy, r, dilimler, etiket, t_ibre=None, boy=13):
    """eş dilimli çark; dilimler: renk adları."""
    n, g = len(dilimler), []
    for i, c in enumerate(dilimler):
        g.append(dilim(cx, cy, r, i / n, (i + 1) / n, RENK[c]))
        a = 2 * math.pi * (i + .5) / n
        g.append(yazi(cx + r * .68 * math.sin(a), cy - r * .68 * math.cos(a) + boy * .36, etiket[i], boy,
                      KOYU if c in ('sarı', 'boş', 'gri') else '#fff'))
    g.append(daire(cx, cy, r, 'none', KK, 2.6))
    if t_ibre is not None:
        x, y = cx + r * .42 * math.sin(2 * math.pi * t_ibre), cy - r * .42 * math.cos(2 * math.pi * t_ibre)
        g.append(cz(cx, cy, x, y, KOYU, 4.5) + daire(x, y, 3.5, KOYU, KOYU))
    g.append(daire(cx, cy, 6, '#fff', KOYU, 2.6))
    return ''.join(g)


def kavanoz(x, y, w, h):
    return (dik(x + w * .2, y, w * .6, 11, '#b9dfe6', KK, 1.6, 3) + dik(x, y + 11, w, h - 11, '#f4fcfd', KK, 2, 14))


# ===== 1 olası durum: harf kartları =====
SOZ = 'KELEBEK'
s1 = svg(312, 60, *[dik(4 + i * 44, 4, 39, 52, '#fff', KK, 1.8, 7) + yazi(23.5 + i * 44, 39, h, 22) for i, h in enumerate(SOZ)])
s1 = kucuk(s1, 0.92)
ekle('KELEBEK sözcüğünün harfleri eş kartlara yazılıp bir torbaya atılıyor. Bakmadan bir kart çekiliyor.', s1,
     'Kartta kaç farklı harf görülebilir?', [('3', 3), ('4', 4), ('5', 5), ('7', 7)], len(set(SOZ)),
     f'Olası harfler K, E, L, B: {len(set(SOZ))} farklı harf.')

# ===== 2 imkânsız =====
NUM = set(range(1, 10))
g = [dik(8, 6, 296, 110, '#f4fcfd', KK, 2.2, 14)]
for i, n in enumerate(sorted(NUM)):
    x, y = (40 + i * 58, 36) if i < 5 else (69 + (i - 5) * 58, 86)
    g.append(daire(x, y, 22, '#fff', K, 2.4) + yazi(x, y + 7, str(n), 19))
s2 = svg(312, 122, *g)
olaylar = [('10 numaralı', lambda n: n == 10), ('çift numaralı', lambda n: n % 2 == 0),
           ('1 numaralı', lambda n: n == 1), ('9’dan küçük numaralı', lambda n: n < 9)]
s2 = kucuk(s2, 0.68)
ekle('Kutudaki toplardan biri bakmadan çekilecektir.', s2, 'Çekilen topun hangisi olması <u>imkânsızdır</u>?',
     [(a, not any(f(n) for n in NUM)) for a, f in olaylar], True, 'Kutuda 10 numaralı top yoktur.', sirali=False, sutun=2)

# ===== 3 kesin: şekil kartları =====
SEKIL = {'üçgen': 3, 'kare': 4, 'dikdörtgen': 4, 'beşgen': 5}


def kart_sekil(x, ad):
    g = dik(x, 4, 70, 80, '#fff', KK, 1.8, 9)
    cx, cy = x + 35, 44
    if ad == 'kare':
        return g + dik(cx - 21, cy - 21, 42, 42)
    if ad == 'dikdörtgen':
        return g + dik(cx - 27, cy - 16, 54, 32)
    n = SEKIL[ad]
    return g + cok([(cx + 27 * math.sin(2 * math.pi * i / n), cy + 3 - 27 * math.cos(2 * math.pi * i / n)) for i in range(n)])


s3 = svg(312, 90, *[kart_sekil(5 + i * 77, a) for i, a in enumerate(SEKIL)])
olaylar = [('kare olması', lambda a, n: a == 'kare'), ('dörtgen olması', lambda a, n: n == 4),
           ('çokgen olması', lambda a, n: n >= 3), ('üçgen olması', lambda a, n: n == 3)]
s3 = kucuk(s3, 0.8)
ekle('Üzerinde birer şekil olan dört karttan biri rastgele seçiliyor.', s3, 'Seçilen kartta aşağıdakilerden hangisinin olması <u>kesindir</u>?',
     [(a, all(f(x, n) for x, n in SEKIL.items())) for a, f in olaylar], True,
     'Üçgen, kare, dikdörtgen ve beşgenin hepsi çokgendir.', sirali=False, sutun=2)

# ===== 4 spektrum noktası =====
SEPET = ['elma'] * 11 + ['armut']
g = []
for i, m in enumerate(SEPET):
    x, y = 66 + (i % 6) * 36, 24 + (i // 6) * 36
    if m == 'elma':
        g.append(daire(x, y, 14, '#e4574c', '#333', 1) + cz(x, y - 13, x + 3, y - 20, '#6b4a00', 2.4))
    else:
        g.append(f'<path d="M{x} {y - 17}C{x + 9} {y - 16} {x + 6} {y - 4} {x + 13} {y + 3}C{x + 19} {y + 18} {x - 19} {y + 18} {x - 13} {y + 3}C{x - 6} {y - 4} {x - 9} {y - 16} {x} {y - 17}Z" fill="#a9cf46" stroke="#333" stroke-width="1"/>')
g.append(yazi(156, 94, '11 elma, 1 armut', 13))
YER = {'K': Q(0), 'L': Q(1, 10), 'M': Q(1, 2), 'N': Q(9, 10)}
g.append(cz(24, 132, 288, 132, KK, 3))
for h, t in YER.items():
    x = 24 + float(t) * 264
    g.append(daire(x, 132, 6, '#fff', KK, 2.6) + yazi(x, 118, h, 15))
g.append(yazi(24, 157, '0', 14, KOYU) + yazi(156, 157, '½', 16, KOYU) + yazi(288, 157, '1', 14, KOYU))
g.append(cz(288, 124, 288, 140))
s4 = svg(312, 162, *g)
pay = Q(SEPET.count('armut'), len(SEPET))
assert 0 < pay < Q(1, 4)
ekle('Sepetteki meyvelerden biri bakmadan alınıyor.', s4, 'Armut alma olayı spektrumda hangi noktaya <u>en uygundur</u>?',
     [(h, h) for h in YER], min(YER, key=lambda h: abs(YER[h] - pay)),
     'Armut çok az: olay imkânsız değil ama 0’a yakın (L).')

# ===== 5 uçurtma: dört eş üçgen =====
c5 = ['sarı'] + ['mavi'] * 3
O, UC = (120, 80), [(120, 6), (194, 80), (120, 154), (46, 80)]
g = []
for i, c in enumerate(c5):
    a_, b_ = UC[i], UC[(i + 1) % 4]
    g.append(cok([O, a_, b_], RENK[c], KK, 2.2))
    g.append(yazi((O[0] + a_[0] + b_[0]) / 3, (O[1] + a_[1] + b_[1]) / 3 + 5, c, 13, KOYU if c == 'sarı' else '#fff'))
g.append(f'<path d="M120 154q22 10 8 22t10 20" fill="none" stroke="{KK}" stroke-width="2"/>')
s5 = svg(240, 200, *g)
ekle('Uçurtma dört eş üçgene ayrılmıştır. Uçurtmaya rastgele bir yağmur damlası düşüyor.', s5, 'Damlanın sarı parçaya düşme olasılığı hangisidir?',
     [('0', Q(0)), (kesir(1, 4), Q(1, 4)), (kesir(1, 2), Q(1, 2)), (kesir(3, 4), Q(3, 4))], Q(c5.count('sarı'), len(c5)),
     '4 eş parçanın 1’i sarıdır: çeyrek, yani ¼.')

# ===== 6 gofret (senaryo) =====
odul = Q(3, 20)
s6 = svg(290, 96, cok([(10, 16), (22, 6), (268, 6), (280, 16), (280, 80), (268, 90), (22, 90), (10, 80)], '#ffe6a8', '#a86400', 2),
         yazi(145, 36, 'ÇITIR GOFRET', 17, '#6b4a00'), dik(42, 48, 206, 32, '#fff', '#a86400', 1.6, 8),
         yazi(145, 69, 'Ödül çıkma olasılığı: 3/20', 12.5, KOYU))
ekle('Bir gofret paketinin üzerinde şu bilgi yazılıdır.', s6, 'Bu olasılık aşağıdakilerden hangisine eşittir?',
     [('%3', Q(3, 100)), ('%6', Q(6, 100)), ('%15', Q(15, 100)), ('%30', Q(30, 100))], odul,
     '3/20 = 15/100 = %15', senaryo=True)

# ===== 7 servis (senaryo) =====
GUN = [True] * 20
GUN[6] = GUN[13] = False
g = []
for i, iyi in enumerate(GUN):
    x, y = 27 + (i % 10) * 26, 6 + (i // 10) * 34
    g.append(dik(x, y, 24, 30, '#e2f5ea' if iyi else '#fdeceb', KK, 1.2, 5) + yazi(x + 12, y + 21, '✓' if iyi else '✗', 16, '#1d7a48' if iyi else '#b4342b'))
g.append(yazi(156, 92, '✓ zamanında    ✗ geç', 13))
s7 = svg(312, 98, *g)
oran = Q(sum(GUN), len(GUN))
ekle('Okul servisinin son 20 günde durağa zamanında gelip gelmediği işaretlenmiştir.', s7,
     'Bu bilgiye göre servisin yarın zamanında gelme olasılığı için en uygun tahmin hangisidir?',
     [('%0', Q(0)), ('%10', Q(1, 10)), ('%90', Q(9, 10)), ('%100', Q(1))], oran,
     '20 günün 18’inde zamanında: 18/20 = 90/100. Kesin değil ama çok olası.', senaryo=True)

# ===== 8 şeker makinesi: sıralama =====
MAK = {'pembe': 6, 'yeşil': 9, 'sarı': 3}
top_ = ['yeşil', 'pembe', 'yeşil', 'sarı', 'yeşil', 'pembe', 'pembe', 'yeşil', 'sarı', 'yeşil', 'pembe', 'yeşil', 'yeşil', 'pembe', 'yeşil', 'sarı', 'pembe', 'yeşil']
assert Counter(top_) == Counter(MAK)
g = [daire(156, 86, 82, '#f4fcfd', KK, 2.4)]
yerler = [(108 + j * 24, 148) for j in range(5)] + [(96 + j * 24, 126) for j in range(6)] + [(96 + j * 24, 104) for j in range(6)] + [(156, 82)]
g += [top(x, y, c, 11.5) for (x, y), c in zip(yerler, top_)]
g.append(cok([(114, 166), (198, 166), (212, 214), (100, 214)], '#e4574c', KK, 2) + dik(141, 182, 30, 22, '#fff', KK, 2, 4))
s8 = svg(312, 218, *g)
sira = sorted(MAK, key=MAK.get)
BAS = lambda t: t[0].upper() + t[1:]
s8 = kucuk(s8, 0.9)
ekle('Makineden rastgele bir top şeker düşüyor. Toplar eştir (P: pembe, Y: yeşil, S: sarı).', s8,
     'Renklerin gelme olasılıkları <u>azdan çoğa</u> nasıl sıralanır?',
     [(' &lt; '.join(BAS(c) for c in o), list(o) == sira) for o in
      (('sarı', 'pembe', 'yeşil'), ('pembe', 'sarı', 'yeşil'), ('yeşil', 'pembe', 'sarı'), ('sarı', 'yeşil', 'pembe'))], True,
     f'Sarı {MAK["sarı"]}, pembe {MAK["pembe"]}, yeşil {MAK["yeşil"]} tane: sarı &lt; pembe &lt; yeşil.', sirali=False, sutun=1)

# ===== 9 eşit olasılıklı olaylar =====
KART = range(1, 11)
s9 = svg(312, 94, *[dik(6 + (i % 5) * 61, 4 + (i // 5) * 46, 55, 40, '#fff', KK, 1.8, 7) + yazi(33.5 + (i % 5) * 61, 31 + (i // 5) * 46, str(n), 18) for i, n in enumerate(KART)])
ciftler = [('“5’ten küçük” ile “5’ten büyük”', lambda n: n < 5, lambda n: n > 5), ('“3’ten küçük” ile “7’den büyük”', lambda n: n < 3, lambda n: n > 7),
           ('“1 gelmesi” ile “8’den büyük”', lambda n: n == 1, lambda n: n > 8), ('“tek sayı” ile “çift sayı”', lambda n: n % 2 == 1, lambda n: n % 2 == 0)]
s9 = kucuk(s9, 0.85)
ekle('1’den 10’a kadar numaralı eş kartlardan biri bakmadan çekiliyor.', s9, 'Hangi iki olayın olasılığı <u>eşittir</u>?',
     [(a, sum(f(n) for n in KART) == sum(h(n) for n in KART)) for a, f, h in ciftler], True,
     '1–10 arasında 5 tek, 5 çift sayı vardır.', sirali=False, sutun=1)

# ===== 10 çark seçme =====
M_, KR, SA = 'mavi', 'kırmızı', 'sarı'
CARKLAR = {'K': [M_, KR, M_, M_, KR, M_, KR, M_], 'L': [M_, M_, KR, KR, M_, M_, KR, KR],
           'M': [M_, M_, SA, KR, M_, SA, M_, KR], 'N': [KR, KR, M_, KR, M_, KR, M_, KR]}
g = []
for i, (ad, c) in enumerate(CARKLAR.items()):
    cx, cy = 82 + (i % 2) * 150, 64 + (i // 2) * 144
    g.append(cark(cx, cy, 60, c, [{'mavi': 'M', 'kırmızı': 'K', 'sarı': 'S'}[x] for x in c], boy=17) + yazi(cx, cy + 78, ad + ' çarkı', 13))
s10 = svg(312, 292, *g)
uyan = [a for a, c in CARKLAR.items() if c.count(M_) > c.count(KR) and SA not in c]
assert len(uyan) == 1
s10 = kucuk(s10, 0.72)
ekle('Eş dilimli bir çarkta mavi (M) gelme olasılığı kırmızıdan (K) fazla, sarı (S) gelmesi ise imkânsızdır.', s10,
     'Bu çark hangisidir?', [(a, a) for a in CARKLAR], uyan[0],
     'K çarkında 5 mavi, 3 kırmızı dilim var; sarı yok.')

# ===== 11 hava (senaryo) =====
HAVA = [('Pazartesi', '%30', Q(30, 100)), ('Salı', '0,6', Q('0.6')), ('Çarşamba', '1/2', Q(1, 2)), ('Perşembe', '9/20', Q(9, 20))]
g = []
for i, (ad, m, _) in enumerate(HAVA):
    x = 4 + i * 78
    g.append(dik(x, 4, 74, 92, '#fff', KK, 1.6, 10) + yazi(x + 37, 22, ad, 10.5))
    g.append(f'<path d="M{x + 20} 52a10 10 0 0 1 3 -19a14 14 0 0 1 27 2a9 9 0 0 1 0 17z" fill="{DOLGU}" stroke="{KK}" stroke-width="1.6"/>')
    g += [cz(x + 24 + j * 12, 57, x + 21 + j * 12, 66, '#3d7fd6', 2.4) for j in range(3)]
    g.append(yazi(x + 37, 88, m, 16, KOYU))
s12 = svg(316, 100, *g)
ekle('Hava durumu sayfasında dört günün yağmur olasılıkları farklı biçimlerde yazılmıştır.', s12,
     'Yağmur yağma olasılığı en fazla olan gün hangisidir?', [(a, a) for a, _, _ in HAVA], max(HAVA, key=lambda h: h[2])[0],
     '%30, 0,6 = %60, 1/2 = %50, 9/20 = %45. En büyüğü salı.', senaryo=True, sirali=False, sutun=2)

# ===== 12 akvaryum (senaryo) =====
AKV = {'K': 2, 'L': 5, 'M': 7, 'N': 4}


def balik(x, y, turuncu):
    c = '#f08a2c' if turuncu else '#fff'
    g = (f'<path d="M{x + 7} {y}l9 -7v14z" fill="{c}" stroke="#333" stroke-width="1"/>'
         f'<ellipse cx="{x - 2}" cy="{y}" rx="11" ry="7.5" fill="{c}" stroke="#333" stroke-width="1"/>'
         + daire(x - 8, y - 2, 1.6, '#222', 'none', 0))
    return g + (yazi(x - 1, y + 4.6, 'T', 13, KOYU) if turuncu else '')


g = []
YERI = [3, 6, 0, 5, 1, 7, 2, 4]
for i, (ad, n) in enumerate(AKV.items()):
    x0, y0 = 6 + (i % 2) * 156, 6 + (i // 2) * 126
    g.append(dik(x0, y0, 144, 94, '#e3f4fb', KK, 2.2, 10))
    for j in range(8):
        g.append(balik(x0 + 36 + (j % 2) * 66 + (j // 2 % 2) * 12, y0 + 15 + (j // 2) * 21, YERI[j] < n))
    g.append(yazi(x0 + 72, y0 + 111, ad + ' akvaryumu', 13))
s11 = svg(312, 250, *g)
assert all(sum(YERI[j] < n for j in range(8)) == n for n in AKV.values())
yarim = [a for a, n in AKV.items() if Q(n, 8) == Q(1, 2)]
assert len(yarim) == 1
s11 = kucuk(s11, 0.76)
ekle('Her akvaryumda eş büyüklükte 8 balık vardır: turuncular T ile gösterilmiş, kalanlar beyazdır. Bir akvaryumdan bakmadan bir balık yakalanacaktır.', s11,
     'Hangi akvaryumda turuncu balık yakalama olasılığı ½’dir?', [(a, a) for a in AKV], yarim[0],
     'N akvaryumunda 8 balığın 4’ü turuncudur: yarısı.', senaryo=True)

# ===== 13 küp açınımı =====
YUZ = [3, 2, 5, 3, 5, 5]
a = 52
kon = [(52, 4), (0, 56), (52, 56), (104, 56), (156, 56), (52, 108)]
s13 = svg(216, 166, *[dik(x + 4, y, a, a) + yazi(x + 30, y + 34, str(n), 22) for (x, y), n in zip(kon, YUZ)])
yarisi = [n for n in (2, 3, 4, 5) if Q(YUZ.count(n), 6) == Q(1, 2)]
assert len(yarisi) == 1
s13 = kucuk(s13, 0.8)
ekle('Açınımı verilen kâğıt katlanarak küp biçiminde bir zar yapılıyor ve zar atılıyor.', s13,
     'Hangi sayının üste gelme olasılığı %50’dir?', [(str(n), n) for n in (2, 3, 4, 5)], yarisi[0],
     '6 yüzün 3’ünde 5 yazar: yarısı, yani %50.')

# ===== 14 adil yapma =====
FIS = {'yeşil': 8, 'turuncu': 5}
g = [dik(6, 6, 300, 92, '#f4fcfd', KK, 2.2, 14)]
g += [top(34 + i * 35, 32, 'yeşil', 14) for i in range(FIS['yeşil'])]
g += [top(86 + i * 35, 72, 'turuncu', 14) for i in range(FIS['turuncu'])]
s14 = svg(312, 104, *g)
ISLEM = [('3 yeşil çıkarmak', 'yeşil', -3), ('3 yeşil eklemek', 'yeşil', 3), ('5 turuncu eklemek', 'turuncu', 5), ('2 turuncu çıkarmak', 'turuncu', -2)]


def adil(renk, d):
    s = dict(FIS)
    s[renk] += d
    return s['yeşil'] == s['turuncu']


ekle(f'Torbada {FIS["yeşil"]} yeşil (Y), {FIS["turuncu"]} turuncu (T) eş fiş var. Yeşil çekilirse Ada, turuncu çekilirse Efe kazanacaktır.', s14,
     'Hangi fiş değişikliği oyunu <u>adil</u> yapar?', [(a_, adil(r, d)) for a_, r, d in ISLEM], True,
     '8 − 3 = 5: yeşil ve turuncu fiş sayıları eşit olur.', sirali=False, sutun=2)

# ===== 15 adil kural =====
SAYI = range(1, 9)
s15 = svg(240, 180, cark(120, 94, 82, ['boş', 'gri'] * 4, [str(n) for n in SAYI], None, 18),
          cok([(120, 24), (111, 4), (129, 4)], '#e4574c', KOYU, 1.2))
KURAL = [('Arda: 1, 2, 3 · Buse: 4, 5, 6, 7, 8', {1, 2, 3}, {4, 5, 6, 7, 8}), ('Arda: tek sayılar · Buse: çift sayılar', {1, 3, 5, 7}, {2, 4, 6, 8}),
         ('Arda: 1, 2 · Buse: 6, 7, 8', {1, 2}, {6, 7, 8}), ('Arda: 6’dan küçükler · Buse: diğerleri', {n for n in SAYI if n < 6}, {n for n in SAYI if n >= 6})]
s15 = kucuk(s15, 1.15)
ekle('Eş dilimli çark çevriliyor. Ok kimin sayısında durursa o kazanıyor; kimsenin olmayan sayıda yeniden çevriliyor.', s15,
     'Hangi kuralla oyun <u>adil</u> olur?', [(t, len(a_) == len(b_)) for t, a_, b_ in KURAL], True,
     'Tek sayılar 4, çift sayılar 4 dilimdir.', sirali=False, sutun=1)

# ===== 16 meyve suyu dolabı (senaryo) =====
ONCE = {'portakallı': 6, 'vişneli': 4}


def kutucuk(x, y, c, h):
    return dik(x, y, 25, 38, c, '#333', 1, 4) + cz(x + 15, y, x + 20, y - 7, '#333', 2) + yazi(x + 12.5, y + 25, h, 14, '#fff')


g = [dik(58, 4, 196, 112, '#f4fcfd', KK, 2.2, 10), cz(58, 60, 254, 60, KK, 2)]
g += [kutucuk(66 + i * 30, 16, '#c96a10', 'P') for i in range(ONCE['portakallı'])] + [kutucuk(66 + i * 30, 70, '#8a2f5c', 'V') for i in range(ONCE['vişneli'])]
s16 = kucuk(svg(204, 120, f'<g transform="translate(-54 0)">', *g, '</g>'), 1.45)
EKLE = [('2 portakallı', 2, 0), ('1 vişneli', 0, 1), ('2 vişneli', 0, 2), ('3 vişneli', 0, 3)]
assert ONCE['portakallı'] > ONCE['vişneli']
ekle('Ece dolaptan bakmadan bir meyve suyu alacaktır (P: portakallı, V: vişneli). Kutular eştir. Dolaba kutu eklenince Ece, “Artık vişneli almam, portakallı almamdan daha olası.” diyor.', s16,
     'Dolaba hangisi eklenmiş olabilir?', [(t, ONCE['vişneli'] + v > ONCE['portakallı'] + p) for t, p, v in EKLE], True,
     '3 vişneli eklenirse 7 vişneli, 6 portakallı olur. 2 vişneli eklenirse 6’ya 6 eşit kalır.', senaryo=True, sirali=False, sutun=2)

# ===== 17 araç sayımı (senaryo) =====
ARAC = {'beyaz': 22, 'siyah': 10, 'kırmızı': 6, 'mavi': 2}
g = []
for v in range(0, 25, 2):
    y = 244 - v * 9
    g.append(cz(40, y, 306, y, '#c4e3e8', 1) + yazi(32, y + 4, str(v), 10.5, KOYU, 'end'))
for i, ((ad, n), c) in enumerate(zip(ARAC.items(), ('#fff', '#555', '#e4574c', '#3d7fd6'))):
    x = 56 + i * 64
    g.append(dik(x, 244 - n * 9, 40, n * 9, c, '#333', 1.4) + yazi(x + 20, 263, ad, 12, KOYU))
g.append(cz(40, 22, 40, 244, KOYU, 1.4) + cz(40, 244, 306, 244, KOYU, 1.4) + yazi(8, 12, 'Araç sayısı', 11, KOYU, 'start'))
s17 = svg(312, 270, *g)
YARGI = [('En olası renk beyazdır.', max(ARAC, key=ARAC.get) == 'beyaz'),
         ('Mavi, kırmızıdan az olasıdır.', ARAC['mavi'] < ARAC['kırmızı']),
         ('Sıradaki aracın beyaz olması kesindir.', ARAC['beyaz'] == sum(ARAC.values())),
         ('Siyah, beyazdan az olasıdır.', ARAC['siyah'] < ARAC['beyaz'])]
s17 = kucuk(s17, 1)
ekle('Mert, evinin önünden geçen araçların rengini saymış ve grafiği çizmiştir. Sıradaki araç için tahmin yapıyor.', s17,
     'Bu verilere göre hangisi <u>yanlıştır</u>?', [(t, not d) for t, d in YARGI], True,
     'Beyaz çok olasıdır ama başka renkte araç da gelebilir: kesin değildir.', senaryo=True, sirali=False, sutun=1)

# ===== 18 boş dilim boyama =====
c18 = ['mavi', 'mavi', 'kırmızı'] + ['boş'] * 5
s18 = svg(240, 172, cark(120, 86, 82, c18, ['M', 'M', 'K', '', '', '', '', ''], None, 18))
bos = c18.count('boş')
en_az = min(k for k in range(bos + 1) if c18.count('kırmızı') + k > c18.count('mavi') + bos - k)
s18 = kucuk(s18, 1.2)
ekle('Eş dilimli çarktaki boş dilimlerin her biri kırmızıya (K) ya da maviye (M) boyanacaktır. Kırmızı gelme olasılığının maviden fazla olması isteniyor.', s18,
     'Boş dilimlerin <u>en az</u> kaçı kırmızıya boyanmalıdır?', [(str(n), n) for n in (2, 3, 4, 5)], en_az,
     '4 tanesi boyanırsa 5 kırmızı, 3 mavi olur. 3 tanesi yetmez: 4’e 4 eşit kalır.')

# ===== 19 park planı =====
PLAN = ['ÇÇÇÇKKK', 'ÇÇÇKKHH', 'ÇÇKKHHH', 'ÇÇTTTHH', 'ÇÇTTÇÇÇ']
say = Counter(''.join(PLAN))
BOLGE = {'Ç': ('çim', '#bfe3a1'), 'K': ('kum', '#ffe6a8'), 'H': ('havuz', '#9fd0f0'), 'T': ('taş', '#c6cdd0')}
g = []
for j, sat in enumerate(PLAN):
    for i, h in enumerate(sat):
        x, y = 30 + i * 36, 6 + j * 44
        g.append(dik(x, y, 36, 44, BOLGE[h][1], '#6d8f97', 1) + yazi(x + 18, y + 27, h, 13, KOYU))
g.append(dik(30, 6, 252, 220, 'none', KK, 2.4))
for i, (h, (ad, c)) in enumerate(BOLGE.items()):
    x = (6, 80, 154, 246)[i]
    g.append(dik(x, 238, 16, 16, c, '#6d8f97', 1) + yazi(x + 21, 251, f'{h}: {ad}', 11, KOYU, 'start'))
s19 = svg(312, 260, *g)
ciftler = [('K', 'H'), ('Ç', 'K'), ('H', 'T'), ('K', 'T')]
s19 = kucuk(s19, 1)
ekle('Eş karelere bölünmüş park planında bir yaprak rastgele bir yere düşecektir.', s19,
     'Yaprağın hangi iki bölgeye düşme olasılıkları <u>eşittir</u>?',
     [(f'{BOLGE[a_][0]} – {BOLGE[b_][0]}', say[a_] == say[b_]) for a_, b_ in ciftler], True,
     f'Kum {say["K"]} kare, havuz {say["H"]} karedir: alanları eşittir.', sirali=False, sutun=2)

# ===== 20 sözcü çekilişi (senaryo) =====
TORBA = {'K': (1, 2, 3), 'L': (3, 3, 2), 'M': (1, 1, 4), 'N': (2, 2, 2)}
g = []
for i, (ad, sayilar) in enumerate(TORBA.items()):
    x0, y0 = 8 + (i % 2) * 154, 4 + (i // 2) * 134
    g.append(kavanoz(x0, y0, 142, 108))
    kagit = [h for h, n in zip('ABC', sayilar) for _ in range(n)]
    for j, h in enumerate(kagit):
        x, y = x0 + 14 + (j % 4) * 30, y0 + 72 - (j // 4) * 34
        g.append(dik(x, y, 25, 28, {'A': '#fff', 'B': '#ffe6a8', 'C': '#c9ecf1'}[h], '#555', 1.2, 3) + yazi(x + 12.5, y + 20, h, 14, KOYU))
    g.append(yazi(x0 + 71, y0 + 125, ad + ' torbası', 13))
s20 = svg(312, 272, *g)
esit = [a for a, s in TORBA.items() if len(set(s)) == 1]
assert len(esit) == 1
s20 = kucuk(s20, 1)
ekle('Asya (A), Bora (B) ve Can (C) sınıf sözcüsü olmak istiyor. Adlarının yazılı olduğu eş kâğıtlardan biri bakmadan çekilecektir.', s20,
     'Hangi torbayla yapılan çekiliş <u>adildir</u>?', [(a, a) for a in TORBA], esit[0],
     'N torbasında herkesin 2 kâğıdı var: olasılıklar eşit.', senaryo=True)

# ---------- denetim ----------
assert len(SORU) == 20
senaryolu = [i for i, z in enumerate(SORU, 1) if z['senaryo']]
assert 6 <= len(senaryolu) <= 7, senaryolu
anahtar = ''.join(z['harf'] for z in SORU)
assert Counter(anahtar) == Counter(A=5, B=5, C=5, D=5), Counter(anahtar)
assert not any(anahtar[i] == anahtar[i + 1] == anahtar[i + 2] for i in range(18)), anahtar


# ---------- sayfa ----------
def soru(n, z):
    k = z['sutun']
    return (f'<div class="soru"><span class="no">{n}</span><p>{z["metin"]}</p>{z["sekil"]}<p>{z["sor"]}</p>'
            f'<div class="siklar" style="grid-template-columns:repeat({k},1fr)">'
            + ''.join(f'<div class="sik"><b>{h})</b> {o}</div>' for h, o in zip('ABCD', z['sik'])) + '</div></div>')


KIR = (4, 6, 9, 12, 15, 17, 19)
sorular = ''.join(('<div style="break-after:column"></div>' if i in KIR else '') + soru(i, z) for i, z in enumerate(SORU, 1))
tablo = ('<table class="anahtar">' + ''.join(
    '<tr>' + ''.join(f'<th>{i + j + 1}</th>' for j in range(10)) + '</tr><tr>'
    + ''.join(f'<td>{SORU[i + j]["harf"]}</td>' for j in range(10)) + '</tr>' for i in (0, 10)) + '</table>')
cozumler = ''.join(f'<div class="cozum"><b>{i}.</b> {z["cozum"]}</div>' for i, z in enumerate(SORU, 1))

CSS = TEMALAR['lgs'] + '''
.serit{background:var(--mz1);border-left-color:var(--mavi)}
.sorular{column-rule-color:#c4e3e8;font-size:13.5px;line-height:1.45;height:auto}
.soru{margin:0;padding-bottom:15px}.soru p{margin:0 0 6px}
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
     '<meta name="ust-yazi" content="5. Sınıf Matematik • Veriden Olasılığa"><meta name="tema" content="lgs">'
     f'<meta name="qr" content="https://pdf.mustafaktoriyel.com/k/{PID}/">'
     f'<link rel="stylesheet" href="../sablon.css"><title>Veriden Olasılığa – Yeni Nesil Test</title><style>{CSS}</style></head><body>'
     '<div class="baslik-kutusu"><img class="logo-tam" src="../logo-tam.png" alt="mustafaktoriyel"><div><h1>5. Sınıf Matematik<br>'
     'Veriden Olasılığa – Yeni Nesil Test</h1><div class="alt">Olası durumlar&nbsp;• İmkânsız ve kesin&nbsp;• Spektrum&nbsp;• Az ve çok olasılık&nbsp;• Adil oyun&nbsp;• Yeni bilgi</div></div></div>'
     '<div class="bilgi"><span class="a">Adı Soyadı:</span><span class="b">Sınıf:</span><span class="c">No:</span><span class="d">Süre: 40 dk</span></div>'
     '<div class="serit">Bu test <b>20 sorudan</b> oluşmaktadır. Her sorunun yalnızca bir doğru cevabı vardır. '
     'Önce <b>Veriden Olasılığa Konu Özetini</b> gözden geçirmen önerilir.</div>'
     f'<div class="bolum">VERİDEN OLASILIĞA <span class="t">(Sorular 1–20)</span></div><div class="sorular">{sorular}</div>'
     f'<div style="break-before:page"></div><div class="bolum">CEVAP ANAHTARI</div>{tablo}'
     f'<div class="bolum">KISA ÇÖZÜMLER</div><div class="cozumler">{cozumler}</div></body></html>')
with open(os.path.join(D, 'test.html'), 'w', encoding='utf-8') as f:
    f.write(H)
print(anahtar, 'senaryolu:', senaryolu)
