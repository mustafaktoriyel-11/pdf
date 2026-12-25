"""6. Sınıf Çarpanlar ve Katlar konu özeti (8 kutu, 8 sayfa). Kullanım: python3 uret.py  ->  konu-ozeti.html"""
import os, sys
from math import gcd
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.dont_write_bytecode = True
from ayt_ozet import *

PID = '6-sinif-sayilar-1-konu-ozeti'
k = kesir
# tema renkleri: ana = turkuaz, ikinci vurgu = amber
K, KK, KA, A, AA, KOYU, SOLUK = '#007A91', '#00525F', '#c9ecf1', '#a86400', '#ffe6a8', '#222', '#5f7378'


def bk(a, b):
    return bk_(kesir(a, b))


def bk_(x):
    return f'<span class="bk">{x}</span>'


def s(x):
    return f'<span>{x}</span>'


def p(a, b):
    return f'{a}<sup>{b}</sup>'


def ff(*x):
    return formul(*[s(i) for i in x])


def kosul(m):
    return f'<div class="kural" style="font-size:13px">{m}</div>'


def ffk(kos, *f):
    """formüller ve koşul tek satırda (dikey yer az olan kutular)."""
    return ff(*f)[:-6] + f'<div class="kural" style="font-size:12.5px;align-self:center">{kos}</div></div>'


SAYAC = [0]


def hata(durum, yanlis, dogru, neden):
    """'Sık hata' şeridi + tek cümlelik neden."""
    SAYAC[0] = 0
    return (f'<div class="hata"><b class="et">Sık hata</b><div class="d">{durum}<br><span style="font-size:12px;color:#6b4a00">{neden}</span></div>'
            f'<div class="s">{YOK} {yanlis}</div><div class="s">{VAR} {dogru}</div>'
            '</div>')


def dene(soru, cevap):
    """Öğrencinin çözeceği soru; cevap ters yazılır."""
    SAYAC[0] += 1
    return (f'<div style="display:flex;align-items:center;gap:10px;padding:3px 12px;border-top:1px solid var(--kenar);font-size:13.5px">'
            f'<b style="color:{K}">Sen dene {SAYAC[0]}</b><span style="flex:1">{soru}</span>'
            f'<span style="display:inline-block;transform:rotate(180deg);font-size:11px;color:{SOLUK}">Cevap: {cevap}</span></div>'
            + f'<div style="flex:1;min-height:56px;display:flex;flex-direction:column;margin:0 12px 10px;border:1px dashed #9fc9d1;border-radius:10px;'
              f'background:#fff radial-gradient(#b4d3d9 1px,transparent 1.2px) 0 0/18px 18px"><span style="align-self:flex-start;background:#fff;padding:2px 8px;border-radius:10px;font-size:12px;color:{SOLUK}">İşlem alanın</span></div>')


def acilim(m):
    return f'<div class="kural" style="font-size:13px">{m}</div>'


# ---------- SVG ----------
def svg(w, h, *g):
    return f'<svg class="graf" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{"".join(g)}</svg>'


def yazi(x, y, m, renk=KK, boy=15, hiza='middle'):
    return (f'<text x="{x:g}" y="{y:g}" text-anchor="{hiza}" font-family="DejaVu Sans" font-size="{boy}" '
            f'font-weight="700" fill="{renk}">{m}</text>')


def us(a, n, boy):
    """taban + üs (SVG tspan; unicode üst simgeden daha okunaklı)."""
    n = str(n).replace('-', '−')
    return f'{a}<tspan dy="{-boy*.42:g}" font-size="{boy*.68:g}">{n}</tspan><tspan dy="{boy*.42:g}">&#8203;</tspan>'


def cz(a, b, c, d, renk=KOYU, kal=1.4, kesik=False):
    ek = ' stroke-dasharray="5 4"' if kesik else ''
    return f'<line x1="{a:g}" y1="{b:g}" x2="{c:g}" y2="{d:g}" stroke="{renk}" stroke-width="{kal}"{ek}/>'


def dik(x, y, w, h, dolgu='#fff', renk=KK, kal=1.4, rx=0):
    return (f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{rx}" fill="{dolgu}" '
            f'stroke="{renk}" stroke-width="{kal}"/>')


def daire(x, y, r, dolgu, renk=KK, kal=1.6):
    return f'<circle cx="{x:g}" cy="{y:g}" r="{r}" fill="{dolgu}" stroke="{renk}" stroke-width="{kal}"/>'


def ayrac(x1, x2, y, renk, boy=8):
    return f'<path d="M{x1:g} {y:g}v{boy}H{x2:g}v{-boy}" fill="none" stroke="{renk}" stroke-width="1.6"/>'


def uc(x, y, yon, renk):
    """ok ucu; yon: 'sag', 'sol', 'asagi'."""
    d = {'sag': 'l-9 -5v10z', 'sol': 'l9 -5v10z', 'asagi': 'l-5 -9h10z'}[yon]
    return f'<path d="M{x:g} {y:g}{d}" fill="{renk}"/>'




def bol(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def asal(n):
    return len(bol(n)) == 2


def ac(n):
    """asal çarpanlar, küçükten büyüğe."""
    r, d = [], 2
    while n > 1:
        while n % d == 0:
            r.append(d)
            n //= d
        d += 1
    return r


def carp(x):
    r = 1
    for a in x:
        r *= a
    return r


def katlar(n, ust):
    return list(range(n, ust + 1, n))


def virgul(x):
    return ', '.join(map(str, x))


def rt(n):
    return sum(int(c) for c in str(n))


def ok(x1, y1, x2, y2, renk=KK):
    return cz(x1, y1, x2, y2, renk, 2.2) + uc(x2, y2, 'sag', renk)


YE = '#12894f'

# ================= 1. Çarpan: aynı 20 kare, üç dikdörtgen =================
def dizi(x, y, sat, sut, h):
    assert sat * sut == 20
    return ''.join(dik(x + i * h, y + j * h, h, h, KA, KK, 1.1) for i in range(sut) for j in range(sat))


g = [dizi(55, 6, 1, 20, 27), yazi(325, 57, '1 × 20 = 20', K, 17),
     dizi(40, 76, 2, 10, 30), yazi(190, 162, '2 × 10 = 20', K, 17),
     dizi(450, 76, 4, 5, 30), yazi(525, 222, '4 × 5 = 20', K, 17),
     yazi(325, 252, '20’nin çarpanları (bölenleri): 1, 2, 4, 5, 10, 20', KK, 17)]
S1 = svg(650, 262, *g)
assert bol(20) == [1, 2, 4, 5, 10, 20]
assert bol(30) == [1, 2, 3, 5, 6, 10, 15, 30] and bol(49) == [1, 7, 49]
assert bol(32) == [1, 2, 4, 8, 16, 32] and len(bol(52)) == 6 and [d for d in bol(54) if d > 10] == [18, 27, 54]
assert 18 % 4 == 2
B1 = kutu(1, 'Çarpan (Bölen)', 'Bir doğal sayıyı kalansız bölen doğal sayılar, o sayının çarpanlarıdır. “Çarpan” yerine “bölen” de denir.',
    S1 + kosul('Kenar uzunlukları çarpan çiftidir. 1’den başlayıp çiftleri sırayla ara.'),
    ornek(1, '30’un çarpanları hangileridir?', ['1×30, 2×15, 3×10, 5×6'], virgul(bol(30))),
    ornek(2, '49’un kaç çarpanı vardır?', ['1×49 ve 7×7 (7 bir kez yazılır)'], '3 tane'),
    dene('32’nin çarpanları hangileridir?', virgul(bol(32))) + dene('52’nin kaç çarpanı vardır?', '6')
    + dene('54’ün 10’dan büyük çarpanları hangileridir?', '18, 27, 54')
    + hata('4 sayısı 18’in çarpanı mıdır?', 'Evet, 18 ÷ 4 yapılır', 'Hayır', '18 ÷ 4 işleminde 2 kalır; çarpan kalansız böler.'))

# ================= 2. Katlar: yüzlük tablo =================
g = []
for n in range(1, 101):
    x, y = 85 + (n - 1) % 10 * 48, 4 + (n - 1) // 10 * 23
    boya = n % 8 == 0
    g.append(dik(x, y, 48, 23, K if boya else '#fff', '#8fc6cf', 1))
    g.append(yazi(x + 24, y + 16.5, str(n), '#fff' if boya else SOLUK, 13))
g.append(yazi(325, 258, '8’in katları: 8, 16, 24, 32, … (8’er 8’er ilerle)', KK, 17))
S2 = svg(650, 266, *g)
assert katlar(8, 100)[:4] == [8, 16, 24, 32]
assert katlar(13, 52) == [13, 26, 39, 52] and katlar(15, 99)[-1] == 90
assert katlar(12, 60) == [12, 24, 36, 48, 60] and katlar(9, 108)[11] == 108 and katlar(7, 84).index(84) == 11
B2 = kutu(2, 'Bir Sayının Katları', 'Bir sayıyı 1, 2, 3, 4, … ile çarparsan katlarını bulursun.',
    S2 + kosul('Bir sayının çarpanları sayılıdır (biter); katları sonsuzdur (bitmez).'),
    ornek(1, '13’ün ilk dört katı hangileridir?', ['13×1, 13×2, 13×3, 13×4'], '13, 26, 39, 52'),
    ornek(2, '100’den küçük en büyük 15 katı kaçtır?', ['15×6 = 90, 15×7 = 105'], '90'),
    dene('12’nin ilk beş katı hangileridir?', '12, 24, 36, 48, 60') + dene('9’un 12. katı kaçtır?', '108')
    + dene('84 sayısı 7’nin kaçıncı katıdır?', '12.')
    + hata('6’nın katları', '1, 2, 3, 6', '6, 12, 18, …', '1, 2, 3, 6 sayıları 6’nın çarpanlarıdır.'))

# ================= 3. 2, 5, 10: onluklar + birler =================
g = [yazi(325, 24, '2 735 = 273 onluk + 5 birlik', KK, 19)]
g.append(dik(60, 40, 390, 74, KA, KK, 2, 10) + yazi(255, 72, '273 × 10 = 2 730', KK, 19) + yazi(255, 98, '10, 2 ve 5’e hep bölünür', K, 14))
g.append(yazi(478, 85, '+', KK, 26))
g.append(dik(506, 40, 90, 74, AA, A, 2.4, 10) + yazi(551, 87, '5', KOYU, 30) + yazi(551, 136, 'yalnız buna bak', A, 14))
for r, (ad, iyi) in enumerate((('2’ye', (0, 2, 4, 6, 8)), ('5’e', (0, 5)), ('10’a', (0,)))):
    y = 150 + r * 34
    g.append(yazi(150, y + 20, ad + ' bölünür:', KK, 15, 'end'))
    for d in range(10):
        e = d in iyi
        g.append(dik(164 + d * 44, y, 40, 28, K if e else '#fff', K if e else '#a9d6de', 1.4, 6)
                 + yazi(184 + d * 44, y + 20, str(d), '#fff' if e else '#9ab0b5', 15))
g.append(yazi(380, 268, 'birler basamağındaki rakam', SOLUK, 14))
S3 = svg(650, 276, *g)
assert 2735 == 273 * 10 + 5 and 4318 % 2 == 0 and 4318 % 5 and 7250 % 10 == 0 and 9465 % 5 == 0 and 9465 % 2
assert next(n for n in range(9466, 9999) if n % 10 == 0) == 9470 and [n for n in (874, 1005, 2360) if n % 10 == 0] == [2360] and 1352 % 5
B3 = kutu(3, '2, 5 ve 10 ile Bölünebilme', 'Birler basamağı çift ise sayı 2’ye, 0 ya da 5 ise 5’e, 0 ise 10’a kalansız bölünür.',
    S3,
    ornek(1, '4 318 sayısı 2, 5, 10’dan hangilerine bölünür?', ['Birler basamağı 8'], 'Yalnız 2’ye'),
    ornek(2, '7 250 sayısı 2, 5, 10’dan hangilerine bölünür?', ['Birler basamağı 0'], 'Üçüne de'),
    dene('9 465 sayısı 2, 5, 10’dan hangilerine bölünür?', 'yalnız 5’e') + dene('9 465’ten büyük, 10’a bölünen en küçük sayı kaçtır?', '9 470')
    + dene('874, 1 005, 2 360 sayılarından hangisi 10’a bölünür?', '2 360')
    + hata('1 352 sayısı 5’e bölünür mü?', 'Evet, içinde 5 var', 'Hayır', 'Yalnız birler basamağına bakılır; o da 2.'))

# ================= 4. 3 ve 9: her basamaktan artan =================
g = [yazi(325, 22, '4 725 sayısını 9’lu gruplara ayır', KK, 17)]
for i, (r, b, d9) in enumerate(((4, 1000, 999), (7, 100, 99), (2, 10, 9), (5, 1, 0))):
    x = 20 + i * 156
    g.append(dik(x, 36, 144, 40, '#fff', KK, 2, 8) + yazi(x + 72, 62, f'{r} × {b:,}'.replace(',', ' '), KK, 17))
    if d9:
        g.append(dik(x, 84, 144, 44, KA, K, 1.4, 8) + yazi(x + 72, 111, f'{r} × {d9}', KK, 16))
    else:
        g.append(yazi(x + 72, 111, '—', SOLUK, 16))
    g.append(dik(x + 42, 138, 60, 40, AA, A, 2, 8) + yazi(x + 72, 165, str(r), KOYU, 20))
g.append(yazi(325, 202, 'Mavi parçalar 9’a (ve 3’e) tam bölünür.', K, 15))
g.append(yazi(325, 232, 'Artanlar: 4 + 7 + 2 + 5 = 18  →  18, 9’a bölünür ✓', '#8a5a00', 18))
S4 = svg(650, 242, *g)
assert 4 * 999 + 7 * 99 + 2 * 9 + rt(4725) == 4725 and rt(4725) == 18 and 4725 % 9 == 0
assert rt(5172) == 15 and rt(8046) == 18 and rt(7314) == 15 and rt(2583) == 18 and next(n for n in range(601, 999) if n % 9 == 0) == 603 and rt(1839) == 21
B4 = kutu(4, '3 ve 9 ile Bölünebilme', 'Rakamlar toplamı 3’ün katıysa sayı 3’e, 9’un katıysa 9’a kalansız bölünür.',
    S4,
    ornek(1, '5 172 sayısı 3’e ve 9’a bölünür mü?', ['5 + 1 + 7 + 2 = 15'], '3’e evet, 9’a hayır'),
    ornek(2, '8 046 sayısı 3’e ve 9’a bölünür mü?', ['8 + 0 + 4 + 6 = 18'], 'İkisine de evet'),
    dene('7 314 sayısı 3’e ve 9’a bölünür mü?', '3’e evet, 9’a hayır') + dene('2 583 sayısı 9’a bölünür mü?', 'evet')
    + dene('600’den büyük, 9’a bölünen en küçük sayı kaçtır?', '603')
    + hata('1 839 sayısı 9’a bölünür mü?', 'Evet, sonu 9', 'Hayır', 'Rakamlar toplamı 21’dir; 21, 9’un katı değildir.'))

# ================= 5. 4: son iki basamak; 6: iki koşul =================
g = [yazi(160, 20, '3 128 = 31 yüzlük + 28', KK, 17)]
for i in range(4):
    x = 30 + i * 66
    g.append(dik(x, 34, 62, 40, KA, KK, 1.6, 6) + yazi(x + 31, 60, '25', KK, 17))
g.append(yazi(160, 96, '100 = 4 × 25', K, 16) + yazi(160, 120, 'Yüzlükler 4’e hep bölünür.', K, 14))
g.append(dik(52, 134, 130, 46, '#fff', KK, 2, 8) + yazi(117, 164, '31 yüz', SOLUK, 17))
g.append(dik(190, 134, 80, 46, AA, A, 2.4, 8) + yazi(230, 164, '28', KOYU, 20))
g.append(yazi(160, 206, '28 = 4 × 7 → 3 128 bölünür ✓', '#8a5a00', 15))
g.append(cz(325, 8, 325, 212, '#a9d6de', 1.4, True))
g.append(yazi(488, 20, '6’ya bölünme: iki kapı', KK, 17))
for y, m, alt in ((34, '2’ye bölünüyor mu?', 'birler basamağı çift'), (108, '3’e bölünüyor mu?', 'rakamlar toplamı 3’ün katı')):
    g.append(dik(378, y, 220, 52, KA, KK, 1.8, 10) + yazi(488, y + 23, m, KK, 15) + yazi(488, y + 42, alt, K, 12))
g.append(cz(488, 86, 488, 108, KK, 2) + uc(488, 108, 'asagi', KK) + cz(488, 160, 488, 178, KK, 2) + uc(488, 178, 'asagi', KK))
g.append(dik(398, 178, 180, 34, AA, A, 2.4, 10) + yazi(488, 201, 'İkisi de evet → 6 ✓', KOYU, 15))
S5 = svg(650, 218, *g)
assert 3128 % 4 == 0 and 28 == 4 * 7 and 5716 % 4 == 0 and 4134 % 6 == 0 and rt(4134) == 12 and 2354 % 4 and 7512 % 6 == 0 and rt(7512) == 15
assert [n for n in (4100, 4110, 4130) if n % 4 == 0] == [4100] and 915 % 3 == 0 and 915 % 6
B5 = kutu(5, '4 ve 6 ile Bölünebilme', 'Son iki basamağın oluşturduğu sayı 4’ün katıysa (ya da 00 ise) sayı 4’e; hem 2’ye hem 3’e bölünen sayı 6’ya bölünür.',
    S5,
    ornek(1, '5 716 sayısı 4’e bölünür mü?', ['Son iki basamak: 16 = 4×4'], 'Evet'),
    ornek(2, '4 134 sayısı 6’ya bölünür mü?', ['Sonu çift; 4 + 1 + 3 + 4 = 12'], 'Evet'),
    dene('2 354 sayısı 4’e bölünür mü?', 'hayır') + dene('7 512 sayısı 6’ya bölünür mü?', 'evet')
    + dene('4 100, 4 110, 4 130 sayılarından hangisi 4’e bölünür?', '4 100')
    + hata('915 sayısı 6’ya bölünür mü?', 'Evet, 3’e bölünüyor', 'Hayır', '915 tektir, 2’ye bölünmez.'))

# ================= 6. Asal sayılar: Eratosthenes kalburu 1–50 =================
RENK = {2: ('#c9ecf1', K), 3: ('#ffe6a8', A), 5: ('#d5f0dc', YE), 7: ('#eadcf7', '#6b3fa0')}
g = []
for n in range(1, 51):
    x, y = 55 + (n - 1) % 10 * 54, 4 + (n - 1) // 10 * 38
    if n == 1:
        g.append(dik(x, y, 54, 38, '#fff', '#8fc6cf', 1) + yazi(x + 27, y + 25, '1', '#9ab0b5', 16))
    elif asal(n):
        g.append(dik(x, y, 54, 38, '#fff', '#8fc6cf', 1) + daire(x + 27, y + 19, 16, K, KK, 2) + yazi(x + 27, y + 25, str(n), '#fff', 16))
    else:
        dolgu, renk = RENK[ac(n)[0]]
        g.append(dik(x, y, 54, 38, dolgu, '#8fc6cf', 1) + yazi(x + 27, y + 25, str(n), '#55696e', 15)
                 + cz(x + 12, y + 30, x + 42, y + 8, renk, 2))
for i, (d, (dolgu, renk)) in enumerate(RENK.items()):
    x = 90 + i * 132
    g.append(dik(x, 202, 20, 16, dolgu, renk, 1.4, 3) + yazi(x + 28, 215, f'{d}’nin katı' if d in (2, 7) else (f'{d}’ün katı' if d == 3 else f'{d}’in katı'), KK, 14, 'start'))
S6 = svg(650, 224, *g)
assert [n for n in range(1, 51) if asal(n)] == [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]
assert [n for n in range(61, 70) if asal(n)] == [61, 67] and bol(91) == [1, 7, 13, 91]
assert [n for n in (71, 75, 77, 79) if asal(n)] == [71, 79] and not asal(87) and asal(53)
B6 = kutu(6, 'Asal Sayılar', 'Tam iki çarpanı (1 ve kendisi) olan doğal sayıya asal sayı denir.',
    kosul('Kalbur: 2’yi bırak, katlarını ele. Sonra 3, 5 ve 7 için aynısını yap. Dairede kalanlar asaldır.') + S6
    + kosul('1 asal değildir (tek çarpanı var). Çift olan tek asal sayı 2’dir.'),
    ornek(1, '61, 63, 65, 67, 69 sayılarından hangileri asaldır?', ['63 = 7×9, 65 = 5×13, 69 = 3×23'], '61 ve 67'),
    ornek(2, '91 asal sayı mıdır?', ['91 = 7×13'], 'Hayır'),
    dene('71, 75, 77, 79 sayılarından hangileri asaldır?', '71 ve 79') + dene('87 asal sayı mıdır?', 'hayır, 3×29')
    + dene('53 asal sayı mıdır?', 'evet')
    + hata('En küçük asal sayı kaçtır?', '1', '2', '1’in yalnız bir çarpanı vardır.'))


# ================= 7. Asal çarpanlar: ağaç ve bölme listesi =================
def dugum(x, y, n):
    if asal(n):
        return daire(x, y, 17, AA, A, 2.2) + yazi(x, y + 6, str(n), KOYU, 16)
    return dik(x - 24, y - 16, 48, 32, KA, KK, 1.6, 8) + yazi(x, y + 6, str(n), KK, 17)


assert 10 * 15 == 150
g = [yazi(200, 16, 'Çarpan ağacı', K, 15)]
for x1, y1, x2, y2 in ((200, 44, 120, 112), (200, 44, 280, 112), (120, 112, 80, 184), (120, 112, 160, 184), (280, 112, 240, 184), (280, 112, 320, 184)):
    g.append(cz(x1, y1, x2, y2, KK, 1.6))
for x, y, n in ((200, 44, 150), (120, 112, 10), (280, 112, 15), (80, 184, 2), (160, 184, 5), (240, 184, 3), (320, 184, 5)):
    g.append(dugum(x, y, n))
g.append(cz(385, 8, 385, 205, '#a9d6de', 1.4, True) + yazi(512, 16, 'Bölme listesi', K, 15))
n = 150
for i, d in enumerate(ac(150) + [None]):
    y = 52 + i * 36
    g.append(yazi(495, y, str(n), KK, 19, 'end'))
    if d:
        g.append(daire(535, y - 7, 15, AA, A, 2) + yazi(535, y - 1, str(d), KOYU, 16))
        n //= d
assert n == 1 and ac(150) == [2, 3, 5, 5]
g.append(cz(514, 30, 514, 200, KOYU, 2))
g.append(yazi(325, 234, '150 = 2 × 3 × 5 × 5', KK, 21))
S7 = svg(650, 244, *g)
assert ac(44) == [2, 2, 11] and ac(105) == [3, 5, 7] and ac(66) == [2, 3, 11] and ac(125) == [5, 5, 5] and 2 * 2 * 7 * 3 == 84 and ac(20) == [2, 2, 5]
B7 = kutu(7, 'Asal Çarpanlar', 'Bir sayının asal olan çarpanları asal çarpanlarıdır. 1’den büyük her doğal sayı ya asaldır ya da asal sayıların çarpımıdır.',
    S7 + kosul('İki yol da aynı asal sayıları verir: uçlarda yalnız asal sayılar kalana kadar böl.'),
    ornek(1, '44’ü asal çarpanlarının çarpımı olarak yaz.', ['44 = 4 × 11'], '2 × 2 × 11'),
    ornek(2, '105’in asal çarpanları hangileridir?', ['105 = 5 × 21 = 5 × 3 × 7'], '3, 5 ve 7'),
    dene('66’yı asal çarpanlarının çarpımı olarak yaz.', '2 × 3 × 11') + dene('125’i asal çarpanlarının çarpımı olarak yaz.', '5 × 5 × 5')
    + dene('2 × 2 × 3 × 7 hangi sayıdır?', '84')
    + hata('20’yi asal çarpanlarının çarpımı olarak yaz.', '2 × 5', '2 × 2 × 5', 'Tekrar eden asal çarpan her seferinde yazılır; 2 × 5 = 10 eder.'))


# ================= 8. Ortak bölen, ortak kat, aralarında asal =================
def sira(y, ad, liste, ortak, x0, ara, renk):
    g = [yazi(x0 - 26, y + 5, ad, renk, 15, 'end')]
    for i, d in enumerate(liste):
        e = d in ortak
        g.append(daire(x0 + i * ara, y, 16, AA if e else '#fff', A if e else KK, 2.6 if e else 1.3) + yazi(x0 + i * ara, y + 5, str(d), KOYU, 14))
    return ''.join(g)


ob = sorted(set(bol(20)) & set(bol(32)))
ok_ = sorted(set(katlar(9, 99)) & set(katlar(15, 99)))
assert ob == [1, 2, 4] and ok_ == [45, 90]
g = [yazi(10, 16, 'Ortak bölen: iki sayıyı da böler', K, 15, 'start'),
     sira(44, '20', bol(20), ob, 150, 46, KK), sira(82, '32', bol(32), ob, 150, 46, KK),
     yazi(445, 68, 'ortak: 1, 2, 4', '#8a5a00', 16, 'start'),
     cz(10, 108, 640, 108, '#a9d6de', 1.4, True),
     yazi(10, 130, 'Ortak kat: iki sayının da katı', K, 15, 'start'),
     sira(158, '9', katlar(9, 90), ok_, 90, 40, KK), sira(196, '15', katlar(15, 90), ok_, 90, 40, KK),
     yazi(360, 201, 'ortak: 45, 90, …  (ilki 45)', '#8a5a00', 16, 'start'),
     cz(10, 220, 640, 220, '#a9d6de', 1.4, True),
     yazi(10, 244, 'Aralarında asal: tek ortak bölen 1', K, 15, 'start'),
     yazi(90, 277, '14 = 2 × 7', KK, 17, 'start'), yazi(260, 277, '25 = 5 × 5', KK, 17, 'start'),
     yazi(430, 277, 'ortak asal çarpan yok ✓', YE, 16, 'start')]
S8 = svg(650, 292, *g)
assert gcd(14, 25) == 1
assert sorted(set(bol(27)) & set(bol(36))) == [1, 3, 9] and min(x for x in katlar(10, 200) if x % 14 == 0) == 70
assert sorted(set(bol(24)) & set(bol(40))) == [1, 2, 4, 8] and min(x for x in katlar(12, 200) if x % 20 == 0) == 60 and gcd(21, 32) == 1 and gcd(15, 35) == 5
B8 = kutu(8, 'Ortak Bölen, Ortak Kat, Aralarında Asal', '1’den başka ortak böleni olmayan iki doğal sayıya aralarında asal sayılar denir.',
    S8,
    ornek(1, '27 ile 36’nın ortak bölenleri hangileridir?', ['27: 1, 3, 9, 27'], '1, 3, 9'),
    ornek(2, '10 ile 14’ün ilk ortak katı kaçtır?', ['14, 28, 42, 56, 70'], '70'),
    dene('24 ile 40’ın ortak bölenleri hangileridir?', '1, 2, 4, 8') + dene('12 ile 20’nin ilk ortak katı kaçtır?', '60')
    + dene('21 ile 32 aralarında asal mıdır?', 'evet')
    + hata('15 ile 35 aralarında asal mıdır?', 'Evet', 'Hayır', 'İkisini de 5 böler.'))

yaz(D, PID, 'Çarpanlar ve Katlar', 'Çarpanlar ve Katlar – Konu Özeti',
    ['Çarpanlar', 'Katlar', 'Bölünebilme kuralları', 'Asal sayılar', 'Asal çarpanlar', 'Ortak bölen ve ortak kat'],
    '', 'ÇARPANLAR VE KATLAR', [[B1], [B2], [B3], [B4], [B5], [B6], [B7], [B8]], ders='6. Sınıf Matematik', tema='lgs')
