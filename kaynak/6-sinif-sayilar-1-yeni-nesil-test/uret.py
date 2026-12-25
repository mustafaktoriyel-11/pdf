"""6. Sınıf Çarpanlar ve Katlar yeni nesil test (20 soru, 4 şık). Kullanım: python3 uret.py  ->  test.html
Her cevap sorunun verilerinden kodla yeniden hesaplanır; dört şıktan yalnız birinin doğru olduğu assert ile denetlenir."""
import os, sys
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, permutations
from math import gcd, prod
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.dont_write_bytecode = True
from ayt_ozet import TEMALAR

PID = '6-sinif-sayilar-1-yeni-nesil-test'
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


def bol(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def asal(n):
    return len(bol(n)) == 2


def sayi(*v):
    return [(f'{x:,}'.replace(',', ' '), x) for x in v]


def bs(n):
    return f'{n:,}'.replace(',', ' ')


def kart(x, y, m, w=64, h=46, boy=19, dolgu='#fff'):
    return dik(x, y, w, h, dolgu, KK, 1.8, 9) + yazi(x + w / 2, y + h / 2 + boy * .36, m, boy)


def ok(x1, y1, x2, y2, yon='sag'):
    d = {'sag': 'l-10 -5v10z', 'asagi': 'l-5 -10h10z'}[yon]
    return cz(x1, y1, x2, y2, KOYU, 2) + f'<path d="M{x2:g} {y2:g}{d}" fill="{KOYU}"/>'


# ===== 1 çarpan sayısı en çok =====
k1 = (25, 30, 33, 49)
ekle('Aşağıdaki dört kartta birer doğal sayı yazılıdır.',
     svg(300, 58, *[kart(6 + i * 74, 6, str(n)) for i, n in enumerate(k1)]),
     'Hangi kartta yazan sayının çarpanı en çoktur?', sayi(*k1), max(k1, key=lambda n: len(bol(n))),
     '25: 3, 30: 8, 33: 4, 49: 3 çarpan. En çok çarpan 30’dadır.')
assert sum(len(bol(n)) == max(len(bol(m)) for m in k1) for n in k1) == 1

# ===== 2 sıçrayan kurbağa =====
g = [cz(12, 62, 306, 62, KOYU, 1.8)]
for i in range(4):
    x = 24 + i * 62
    g.append(cz(x, 56, x, 68, KOYU, 1.6))
    if i < 3:
        g.append(f'<path d="M{x} 56Q{x+31} 6 {x+62} 56" fill="none" stroke="{K}" stroke-width="2.4"/>')
g += [yazi(24, 88, '0', 15), yazi(210, 88, '27', 15), yazi(272, 45, '…', 20)]
ekle('Bir kurbağa 0’dan başlayıp hep aynı uzunlukta sıçrıyor ve 3. sıçrayışta 27’ye geliyor.', svg(316, 96, *g),
     'Kurbağa devam ederse aşağıdaki sayılardan hangisine basar?', sayi(46, 56, 63, 75),
     next(n for n in (46, 56, 63, 75) if n % (27 // 3) == 0), 'Sıçrayış 27 : 3 = 9 birimdir. 63 = 9 × 7')

# ===== 3 aralıktaki katlar =====
g = [cz(12, 30, 306, 30, KOYU, 1.8), cz(40, 30, 280, 30, K, 7)]
for x, m in ((40, '40'), (280, '90')):
    g.append(daire(x, 30, 8, '#fff', KK, 2.6) + yazi(x, 58, m, 16))
ekle('Sayı doğrusunda 40 ile 90 arasındaki bölüm boyanmıştır.', svg(316, 66, *g),
     'Boyalı bölümde 12’nin kaç katı vardır?', sayi(4, 5, 6, 7), sum(1 for n in range(41, 90) if n % 12 == 0),
     '12’nin katları: 48, 60, 72, 84; toplam 4 tane.')

# ===== 4 rakam kartları, 5'e bölünen =====
uc_ = [int(''.join(p)) for p in permutations('305') if p[0] != '0']
bes = [n for n in uc_ if n % 5 == 0]
ekle('Üç rakam kartının her biri birer kez kullanılarak üç basamaklı sayılar yazılıyor.',
     svg(220, 62, *[kart(14 + i * 68, 6, m, 56, 50, 24, AMBER) for i, m in enumerate('305')]),
     '5’e bölünebilen en büyük sayı ile en küçüğünün farkı kaçtır?', sayi(180, 225, 305, 530), max(bes) - min(bes),
     '5’e bölünenler 305, 350, 530’dur: 530 − 305 = 225')


# ===== 5 fırın (senaryo) =====
def tepsi(x, y, gun, n):
    return (dik(x, y, 144, 56, '#fff', KK, 1.8, 10) + yazi(x + 72, y + 22, gun, 13, K)
            + yazi(x + 72, y + 46, bs(n) + ' poğaça', 16))


gunler = [3470, 3482, 3486, 3495]
ekle('Bir fırın dört günde aşağıdaki kadar poğaça yapmıştır. Bir gün poğaçalar 5’erli paketlenince hiç artmamış, 2’şerli paketlenince 1 poğaça artmıştır.',
     svg(312, 128, *[tepsi(6 + (i % 2) * 156, 6 + (i // 2) * 62, a, n)
                     for i, (a, n) in enumerate(zip(('Pazartesi', 'Salı', 'Çarşamba', 'Perşembe'), gunler))]),
     'O gün kaç poğaça yapılmıştır?', sayi(*gunler), next(n for n in gunler if n % 5 == 0 and n % 2 == 1),
     '5’e bölünür ve tektir: sonu 5 olan 3 495.', senaryo=True)

# ===== 6 silinen rakam, 9 =====
r6 = [d for d in range(10) if int(f'52{d}4') % 9 == 0]
assert r6 == [7]
ekle('Aşağıdaki dört basamaklı sayının bir rakamı silinmiştir. Sayı 9’a kalansız bölünmektedir.',
     svg(260, 62, *[kart(14 + i * 60, 6, m, 52, 50, 24, AMBER if m == '?' else '#fff') for i, m in enumerate(('5', '2', '?', '4'))]),
     'Silinen rakam kaçtır?', sayi(4, 7, 8, 9), r6[0], '5 + 2 + 4 = 11; toplam 18 olmalı: silinen rakam 7.')

# ===== 7 3'e bölünüp 9'a bölünmeyen =====
k7 = (4215, 4518, 5018, 6111)
ekle('Aşağıda dört kütüphane kitabının kayıt numaraları verilmiştir. Numaralardan biri 3’e kalansız bölünüyor, 9’a bölünmüyor.',
     svg(312, 56, *[kart(4 + i * 78, 6, bs(n), 72, 44, 16) for i, n in enumerate(k7)]),
     'Bu numara hangisidir?', sayi(*k7), next(n for n in k7 if n % 3 == 0 and n % 9),
     'Rakam toplamı 4 215 için 12’dir: 3’ün katı, 9’un katı değil.')
assert sum(n % 3 == 0 and n % 9 != 0 for n in k7) == 1

# ===== 8 kapak toplama (senaryo) =====
sinif = (('6/A', 738), ('6/B', 652), ('6/C', 1116), ('6/D', 864))
g = [dik(30, 6, 240, 28, DOLGU, KK, 1.5), yazi(90, 25, 'Sınıf', 14), yazi(204, 25, 'Kapak sayısı', 14)]
for i, (a, n) in enumerate(sinif):
    y = 34 + i * 28
    g.append(dik(30, y, 120, 28, '#fff', KK, 1.2) + dik(150, y, 120, 28, '#fff', KK, 1.2) + yazi(90, y + 19, a, 14) + yazi(210, y + 19, bs(n), 15))
ekle('Sınıfların topladığı kapaklar tabloda verilmiştir. Her sınıf, kendi kapaklarını hiç artmayacak biçimde 9 kutuya eşit paylaştırmak istiyor.',
     svg(300, 152, *g), 'Kaç sınıf bunu yapabilir?', sayi(1, 2, 3, 4), sum(1 for _, n in sinif if n % 9 == 0),
     'Rakam toplamları 18, 13, 9, 18; üç sayı 9’a bölünür.', senaryo=True)

# ===== 9 4 ile bölünme, rakam sayısı =====
r9 = [d for d in range(10) if int(f'73{d}6') % 4 == 0]
ekle('Aşağıdaki dört basamaklı sayıda bir rakam yerine ▲ konmuştur.',
     svg(260, 62, *[kart(14 + i * 60, 6, m, 52, 50, 24, AMBER if m == '▲' else '#fff') for i, m in enumerate(('7', '3', '▲', '6'))]),
     'Sayı 4’e bölünüyorsa ▲ yerine kaç farklı rakam yazılabilir?', sayi(2, 3, 4, 5), len(r9),
     '▲6 sayısı 4’ün katı olmalı: 16, 36, 56, 76, 96. Beş rakam.')

# ===== 10 iki küme: 2'ye ve 3'e =====
g = [f'<circle cx="112" cy="70" r="64" fill="{DOLGU}" fill-opacity=".6" stroke="{K}" stroke-width="2.2"/>',
     f'<circle cx="198" cy="70" r="64" fill="{AMBER}" fill-opacity=".55" stroke="#a86400" stroke-width="2.2"/>',
     yazi(80, 66, '2’ye', 14), yazi(80, 84, 'bölünür', 12), yazi(232, 66, '3’e', 14), yazi(232, 84, 'bölünür', 12),
     yazi(155, 80, '★', 26)]
k10 = (112, 318, 405, 515)
ekle('Şekildeki iki halkanın ortak bölümünde ★ vardır.', svg(310, 140, *g), '★ yerine aşağıdaki sayılardan hangisi yazılabilir?',
     sayi(*k10), next(n for n in k10 if n % 6 == 0), '318 çifttir ve 3 + 1 + 8 = 12, 3’ün katıdır.')
assert sum(n % 2 == 0 and n % 3 == 0 for n in k10) == 1

# ===== 11 asal labirenti =====
L = [[21, 11, 39, 23],
     [5, 13, 49, 57],
     [33, 29, 37, 91],
     [19, 15, 2, 47]]
gor, sira_ = {(1, 0)}, [(1, 0)]
assert asal(L[1][0])
while sira_:
    r, c = sira_.pop()
    for a, b in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
        if 0 <= a < 4 and 0 <= b < 4 and (a, b) not in gor and asal(L[a][b]):
            gor.add((a, b))
            sira_.append((a, b))
cikis = [h for i, h in enumerate('ABCD') if (i, 3) in gor]
assert len(cikis) == 1
g = []
for r in range(4):
    for c in range(4):
        g.append(dik(62 + c * 48, 4 + r * 36, 48, 36, '#fff', KK, 1.4) + yazi(86 + c * 48, 28 + r * 36, str(L[r][c]), 17))
    g.append(ok(256, 22 + r * 36, 278, 22 + r * 36) + yazi(292, 28 + r * 36, 'ABCD'[r], 17, K))
g.append(ok(30, 58, 60, 58) + yazi(28, 45, 'Giriş', 13))
ekle('Girişten başlayan robot yalnız asal sayı yazan karelerden geçiyor; sağa, sola, yukarı ya da aşağı ilerleyebiliyor.',
     svg(310, 152, *g), 'Robot hangi çıkışa ulaşabilir?', [(h + ' çıkışı', h) for h in 'ABCD'], cikis[0],
     'Yol: 5 → 13 → 29 → 37 → 2 → 47; D çıkışı.')

# ===== 12 terazi: iki asalın toplamı =====
cift = [(a, 24 - a) for a in range(2, 13) if asal(a) and asal(24 - a)]
g = [cz(60, 30, 260, 30, KK, 5), cz(160, 30, 160, 92, KK, 5), cok([(130, 104), (190, 104), (160, 82)]),
     dik(36, 36, 50, 34, AMBER, KK, 1.8, 6), dik(90, 36, 50, 34, AMBER, KK, 1.8, 6), yazi(61, 60, '?', 20), yazi(115, 60, '?', 20),
     dik(206, 36, 64, 40, '#fff', KK, 1.8, 6), yazi(238, 63, '24', 20), yazi(88, 20, 'iki asal sayı', 13)]
ekle('Dengedeki terazinin sol kefesindeki iki kutuda birer asal sayı yazılıdır. Bu sayıların toplamı 24’tür.', svg(316, 110, *g),
     'Kutulara kaç farklı asal sayı ikilisi yazılabilir? (Sıra önemsizdir.)', sayi(3, 4, 5, 6), len(cift),
     '5 + 19, 7 + 17, 11 + 13: üç ikili.')

# ===== 13 asal kartlarının çarpımı =====
k13 = (2, 2, 3, 5, 7)
assert all(asal(n) for n in k13)
elde = {prod(s) for r in range(2, len(k13) + 1) for s in combinations(k13, r)}
s13 = (18, 20, 42, 70)
ekle('Her kartta bir asal sayı yazılıdır. Bazı kartlar seçilip üzerlerindeki sayılar çarpılacaktır. Her kart en çok bir kez kullanılır.',
     svg(300, 62, *[kart(5 + i * 59, 6, str(n), 52, 50, 24, AMBER) for i, n in enumerate(k13)]),
     'Aşağıdaki sayılardan hangisi bu yolla elde edilemez?', sayi(*s13), next(n for n in s13 if n not in elde),
     '18 = 2 × 3 × 3 için iki tane 3 gerekir; kartlarda bir tane 3 vardır.')
assert sum(n not in elde for n in s13) == 1

# ===== 14 iç içe kutular (senaryo) =====
def carpanlar(n):
    r, d = [], 2
    while n > 1:
        while n % d == 0:
            r.append(d)
            n //= d
        d += 1
    return r


a14 = carpanlar(102)
assert len(a14) == 3
g = [yazi(160, 20, 'raf × (raftaki kutu) × (kutudaki silgi) = 102', 12)]
for i, ad in enumerate(('raf', 'raftaki kutu', 'kutudaki silgi')):
    x = 8 + i * 104
    g.append(dik(x, 32, 96, 52, AMBER if i == 0 else '#fff', KK, 1.8, 9) + yazi(x + 48, 58, '?', 22) + yazi(x + 48, 76, ad, 10.5, K))
ekle('Bir kırtasiyede 102 silginin tamamı raflardaki kutulardadır. Her rafta eşit sayıda kutu, her kutuda eşit sayıda silgi vardır. Aşağıdaki üç sayı da 1’den büyüktür.',
     svg(320, 90, *g), 'Bu üç sayının toplamı kaçtır?', sayi(19, 22, 37, 53), sum(a14),
     '102 = 2 × 3 × 17 olduğundan sayılar 2, 3, 17; toplamları 22.', senaryo=True)

# ===== 15 ortak bölen: kalem fiyatı (senaryo) =====
g = []
for x, n, ad in ((12, 28, 'Ece'), (168, 42, 'Can')):
    g.append(dik(x, 8, 140, 58, '#fff', KK, 2, 12) + yazi(x + 70, 32, ad + ' ödedi', 14, K) + yazi(x + 70, 55, f'{n} TL', 17))
s15 = (4, 6, 7, 12)
ekle('Ece ile Can aynı kalemden birkaçar tane almıştır. Bir kalemin fiyatı lira olarak bir doğal sayıdır.',
     svg(320, 74, *g), 'Bir kalemin fiyatı kaç lira olabilir?', sayi(*s15), next(n for n in s15 if 28 % n == 0 and 42 % n == 0),
     'Fiyat hem 28’i hem 42’yi bölmelidir: ortak bölenler 1, 2, 7, 14.', senaryo=True)
assert sum(28 % n == 0 and 42 % n == 0 for n in s15) == 1

# ===== 16 kitap sayfaları (senaryo) =====
def kitap(x):
    return (dik(x, 8, 64, 84, '#fff', KK, 2, 4) + dik(x + 64, 8, 64, 84, '#fff', KK, 2, 4)
            + ''.join(cz(x + 10, 22 + i * 12, x + 54, 22 + i * 12, '#a9d6de', 2) for i in range(5)))


g = [kitap(92), dik(168, 20, 40, 30, DOLGU, K, 1.5, 4), daire(178, 30, 5, AMBER), cok([(172, 46), (188, 34), (204, 46)], K, K, 1),
     yazi(188, 75, '?', 24, K)]
ekle('Bir dergide 8, 16, 24, … numaralı sayfalarda resim; 14, 28, 42, … numaralı sayfalarda bulmaca vardır.', svg(320, 100, *g),
     'Hem resim hem bulmaca olan ilk sayfanın numarası kaçtır?', sayi(22, 28, 56, 112),
     min(n for n in range(1, 200) if n % 8 == 0 and n % 14 == 0), '14’ün katları: 14, 28, 42, 56. İlk ortak kat 56.', senaryo=True)

# ===== 17 iki makineden geçen en büyük sayı =====
g = [kart(8, 34, '?', 54, 46, 22, AMBER), ok(64, 57, 84, 57)]
for i, (x, m) in enumerate(((86, '10'), (200, '15'))):
    g.append(dik(x, 24, 90, 66, DOLGU, KK, 2, 12) + yazi(x + 45, 52, ':  ' + m, 19) + yazi(x + 45, 75, 'kalan 0', 12, K))
g.append(ok(178, 57, 198, 57))
ekle('İki basamaklı bir sayı hem 10’a hem 15’e kalansız bölünüyor.', svg(300, 96, *g),
     'Bu sayı en çok kaç olabilir?', sayi(45, 60, 75, 90), max(n for n in range(10, 100) if n % 10 == 0 and n % 15 == 0),
     'Ortak katlar 30, 60, 90; iki basamaklı en büyüğü 90.')

# ===== 18 biriyle aralarında asal, ötekiyle değil =====
k18 = (11, 21, 35, 49)
g = []
for x, m, c, renk in ((12, '15', 'EVET', DOLGU), (168, '14', 'HAYIR', AMBER)):
    g.append(dik(x, 8, 140, 70, renk, KK, 2, 12) + yazi(x + 70, 33, f'? ile {m}', 17)
             + yazi(x + 70, 51, 'aralarında asal mı?', 11.5, K) + yazi(x + 70, 70, c, 15))
ekle('Gizli bir sayı için iki ipucu verilmiştir.', svg(320, 86, *g),
     'Gizli sayı aşağıdakilerden hangisi olabilir?', sayi(*k18), next(n for n in k18 if gcd(n, 15) == 1 and gcd(n, 14) != 1),
     '49’un 15 ile ortak böleni yalnız 1’dir; 14 ile ortak böleni 7’dir.')
assert sum(gcd(n, 15) == 1 and gcd(n, 14) != 1 for n in k18) == 1

# ===== 19 yaş bulmacası (senaryo) =====
s19 = (8, 9, 12, 18)
g = [dik(70, 58, 180, 46, DOLGU, KK, 2, 10), dik(90, 40, 140, 20, '#fff', KK, 2, 6)]
g.append(cz(160, 40, 160, 22, KK, 6) + daire(160, 13, 7, AMBER, '#a86400'))
g.append(yazi(160, 88, 'Yaşım: ?', 17))
ekle('Ela’nın yaşı 4’ün bir katı ve 36’nın bir çarpanıdır. Ela 5 yaşından büyüktür, 20 yaşından küçüktür.', svg(320, 110, *g),
     'Ela kaç yaşındadır?', sayi(*s19), next(n for n in s19 if n % 4 == 0 and 36 % n == 0 and 5 < n < 20),
     '36’nın çarpanlarından 4’ün katı olanlar 4, 12, 36; koşula 12 uyar.', senaryo=True)
assert [n for n in range(6, 20) if n % 4 == 0 and 36 % n == 0] == [12]

# ===== 20 6'ya bölünen: rakamların toplamı =====
r20 = [d for d in range(10) if int(f'51{d}') % 6 == 0]
ekle('Üç basamaklı 51● sayısı 6’ya kalansız bölünüyor.',
     svg(220, 62, *[kart(14 + i * 68, 6, m, 56, 50, 24, AMBER if m == '●' else '#fff') for i, m in enumerate(('5', '1', '●'))]),
     '● yerine yazılabilecek rakamların toplamı kaçtır?', sayi(6, 9, 15, 18), sum(r20),
     '● çift ve 6 + ● 3’ün katı olmalı: 0 ya da 6. Toplam 6.')

# ---------- denetim ----------
assert len(SORU) == 20
senaryolu = [i for i, z in enumerate(SORU, 1) if z['senaryo']]
assert 6 <= len(senaryolu) <= 7, senaryolu
anahtar = ''.join(z['harf'] for z in SORU)
assert Counter(anahtar) == Counter(A=5, B=5, C=5, D=5), (anahtar, Counter(anahtar))
assert not any(anahtar[i] == anahtar[i + 1] == anahtar[i + 2] for i in range(18)), anahtar


# ---------- sayfa ----------
def soru(n, z):
    k = 2 if max(len(x) for x in z['sik']) > 9 else 4
    return (f'<div class="soru"><span class="no">{n}</span><p>{z["metin"]}</p>{z["sekil"]}<p>{z["sor"]}</p>'
            f'<div class="siklar" style="grid-template-columns:repeat({k},1fr)">'
            + ''.join(f'<div class="sik"><b>{h})</b> {o}</div>' for h, o in zip('ABCD', z['sik'])) + '</div></div>')


# sayfa sayfa iki sütun; sütundaki sorular boyu paylaşır. "is" sütunlarında boş kalan yer işlem alanı olur.
SUTUN = [[(1, 2, 3), (4, 5)], [(6, 7, 8), (9, 10)], [(11, 12, 13), (14, 15, 16)], [(17, 18), (19, 20)]]
ISLEM = {(0, 1), (1, 0), (1, 1), (2, 0), (2, 1), (3, 0), (3, 1)}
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
.is .soru{display:flex;flex-direction:column;padding-bottom:14px}.is .soru svg{flex:none;margin-left:auto;margin-right:auto}.is .no{align-self:flex-start}
.is .soru::after{content:"İşlem alanın";flex:1;min-height:40px;margin-top:10px;border:1px dashed #9fc9d1;border-radius:10px;padding:3px 9px;font-size:12px;color:#5f7378;background:radial-gradient(#b4d3d9 1px,transparent 1.2px) 0 0/18px 18px}.soru p{margin:0 0 6px}
.soru svg{display:block;margin:6px auto 9px}
.siklar{margin-top:8px;gap:8px 6px;font-size:14.5px}
.sik{white-space:nowrap}
.s2 .is .soru{padding-bottom:6px}.s2 .is .soru::after{min-height:30px;margin-top:6px}.s2 .soru svg{margin:3px auto 5px}.s2 .siklar{margin-top:4px}
.ifade{text-align:center;font-size:19px;font-weight:700;color:var(--lacivert);background:var(--mz1);border:1px solid var(--kenar);border-radius:9px;padding:13px 6px;margin:6px 0 9px}
.anahtar{width:calc(100% - 2px)!important}.anahtar th,.anahtar td{border-color:#8fc6cf}
.cozumler{font-size:12.8px;line-height:19px}.cozum{margin-bottom:9px}
body>.serit,body>.bolum,.baslik-kutusu{margin-right:2px}
'''
H = ('<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8">'
     '<meta name="ust-yazi" content="6. Sınıf Matematik • Çarpanlar ve Katlar"><meta name="tema" content="lgs">'
     f'<meta name="qr" content="https://pdf.mustafaktoriyel.com/k/{PID}/">'
     f'<link rel="stylesheet" href="../sablon.css"><title>Çarpanlar ve Katlar – Yeni Nesil Test</title><style>{CSS}</style></head><body>'
     '<div class="baslik-kutusu"><img class="logo-tam" src="../logo-tam.png" alt="mustafaktoriyel"><div><h1>6. Sınıf Matematik<br>'
     'Çarpanlar ve Katlar – Yeni Nesil Test</h1><div class="alt">Çarpan ve kat&nbsp;• Bölünebilme&nbsp;• Asal sayılar&nbsp;• '
     'Asal çarpanlar&nbsp;• Ortak bölen ve kat</div></div></div>'
     '<div class="bilgi"><span class="a">Adı Soyadı:</span><span class="b">Sınıf:</span><span class="c">No:</span><span class="d">Süre: 40 dk</span></div>'
     '<div class="serit">Bu test <b>20 sorudan</b> oluşmaktadır. Her sorunun yalnızca bir doğru cevabı vardır. '
     'Önce <b>Çarpanlar ve Katlar Konu Özetini</b> gözden geçirmen önerilir.</div>'
     f'<div class="bolum">ÇARPANLAR VE KATLAR <span class="t">(Sorular 1–20)</span></div>{sorular}'
     f'<div style="break-before:page"></div><div class="bolum">CEVAP ANAHTARI</div>{tablo}'
     f'<div class="bolum">KISA ÇÖZÜMLER</div><div class="cozumler">{cozumler}</div></body></html>')
with open(os.path.join(D, 'test.html'), 'w', encoding='utf-8') as f:
    f.write(H)
print(anahtar, 'senaryolu:', senaryolu)
