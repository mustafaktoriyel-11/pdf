"""8. Sınıf (LGS) Basit Olayların Olma Olasılığı yeni nesil test (20 soru, 4 şık). Kullanım: python3 uret.py  ->  test.html
Her cevap kesirli (tam) aritmetikle yeniden hesaplanır; dört şıktan yalnız birinin doğru olduğu assert ile denetlenir."""
import os, sys
from collections import Counter
from fractions import Fraction as Q
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.dont_write_bytecode = True
from ayt_ozet import TEMALAR, kesir

PID = 'lgs-olasilik-yeni-nesil-test'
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


import math

SARI, GRI = '#f2b544', '#9bb0b5'


def k(a, b):
    return kesir(a, b)


def kesirler(*c):
    """[(a, b)] -> (yazı, tam değer)."""
    return [(k(a, b), Q(a, b)) for a, b in c]


def sayilar(*c):
    return [(str(a), Q(a)) for a in c]


def olasilik(durumlar, kosul):
    return Q(sum(1 for d in durumlar if kosul(d)), len(durumlar))


def nokta(x, y, r=3.4, renk=KK):
    return daire(x, y, r, renk, renk, 0)


# ===== 1 farklı harf =====
SOZCUK = 'ÇANAKKALE'
s = svg(230, 98, *[dik(3 + (i % 5) * 45 + (i // 5) * 22.5, 3 + (i // 5) * 49, 40, 43, '#fff', KK, 1.8, 7)
                   + yazi(23 + (i % 5) * 45 + (i // 5) * 22.5, 32 + (i // 5) * 49, h, 20) for i, h in enumerate(SOZCUK)])
ekle('Şekildeki eş kartlar ters çevrilip karıştırılıyor ve biri çekiliyor.', s,
     'Çekilen kartta yazan harf için kaç <u>farklı</u> olası durum vardır?', sayilar(5, 6, 8, 9), len(set(SOZCUK)),
     'Farklı harfler Ç, A, N, K, L, E olduğundan 6 olası durum vardır.')


# ===== 2 imkânsız olay: meyve tabağı =====
def meyve(x, y, tur):
    if tur == 'elma':
        return daire(x, y, 17, '#e9787a', KK, 1.6) + cz(x, y - 17, x + 4, y - 27)
    if tur == 'limon':
        return f'<ellipse cx="{x}" cy="{y}" rx="21" ry="15" fill="#f6dc5a" stroke="{KK}" stroke-width="1.6"/>'
    return (f'<path d="M{x} {y-24}C{x+8} {y-22} {x+5} {y-8} {x+14} {y+2}C{x+24} {y+22} {x-24} {y+22} {x-14} {y+2}'
            f'C{x-5} {y-8} {x-8} {y-22} {x} {y-24}Z" fill="#b9d86a" stroke="{KK}" stroke-width="1.6"/>')


tabak = ['elma', 'armut', 'elma', 'armut', 'elma', 'elma']
s = svg(230, 140, f'<ellipse cx="115" cy="76" rx="111" ry="62" fill="{ACIK}" stroke="{KK}" stroke-width="2"/>',
        *[meyve(58 + (i % 3) * 57, 54 + (i // 3) * 52, t) for i, t in enumerate(tabak)])
olaylar = [('Alınan meyvenin elma olması', 'elma' in tabak), ('Alınan meyvenin armut olması', 'armut' in tabak),
           ('Alınan meyvenin elma olmaması', any(t != 'elma' for t in tabak)), ('Alınan meyvenin limon olması', 'limon' in tabak)]
ekle('Tabaktaki meyvelerden biri, bakılmadan alınıyor.', s, 'Aşağıdakilerden hangisi <u>imkânsız</u> olaydır?',
     [(a, not v_) for a, v_ in olaylar], True, 'Tabakta limon yoktur; bu olayın olasılığı 0’dır.', sirali=False)

# ===== 3 en az olası: düğmeler =====
dug = {'kare': 5, 'yuvarlak': 7, 'üçgen': 3}
dizi = ['yuvarlak', 'kare', 'üçgen', 'yuvarlak', 'kare', 'yuvarlak', 'kare', 'yuvarlak', 'üçgen', 'kare', 'yuvarlak', 'üçgen', 'yuvarlak', 'kare', 'yuvarlak']
assert Counter(dizi) == Counter(dug)


def dugme(x, y, t):
    if t == 'kare':
        g = dik(x - 15, y - 15, 30, 30, DOLGU, KK, 1.8, 6)
    elif t == 'yuvarlak':
        g = daire(x, y, 17, '#ffe6a8', KK, 1.8)
    else:
        g = cok([(x, y - 19), (x + 19, y + 14), (x - 19, y + 14)], '#f3c6c6', KK, 1.8)
    return g + nokta(x - 5, y + 1, 2.6) + nokta(x + 5, y + 1, 2.6)


s = svg(276, 138, dik(2, 2, 272, 134, '#fff', KK, 2, 14),
        *[dugme(34 + (i % 5) * 52, 28 + (i // 5) * 42 + (i % 2) * 2, t) for i, t in enumerate(dizi)])
ekle('Kutudaki eş büyüklükte düğmelerden biri rastgele alınıyor.', s, 'En az olasılıklı olay hangisidir?',
     [(a, b == min(dug, key=dug.get)) for a, b in (('Üçgen düğme gelmesi', 'üçgen'), ('Kare düğme gelmesi', 'kare'),
                                                 ('Yuvarlak düğme gelmesi', 'yuvarlak'))] + [('Hepsi eşit olasılıklıdır', False)],
     True, 'Üçgen 3, kare 5, yuvarlak 7 tanedir; en azı üçgendir.', sirali=False)

# ===== 4 haftanın günleri =====
GUN = ['Pazartesi', 'Salı', 'Çarşamba', 'Perşembe', 'Cuma', 'Cumartesi', 'Pazar']
s = svg(304, 82, *[dik(2 + (i % 4) * 76 + (38 if i > 3 else 0), 2 + (i // 4) * 42, 72, 36, '#fff', KK, 1.6, 7)
                   + yazi(38 + (i % 4) * 76 + (38 if i > 3 else 0), 25 + (i // 4) * 42, g, 10.5) for i, g in enumerate(GUN)])
ekle('Haftanın günlerinin adları eş kartlara yazılıyor ve bir kart rastgele çekiliyor.', s,
     'Çekilen gün adının “P” harfiyle başlama olasılığı kaçtır?', kesirler((1, 7), (2, 7), (1, 3), (3, 7)),
     olasilik(GUN, lambda g: g[0] == 'P'), f'Pazartesi, Perşembe, Pazar: {k(3, 7)}')

# ===== 5 sınıf grafiği (senaryo) =====
sinif = {'Kız': 16, 'Erkek': 12}
g = [cz(52, 8, 52, 138, KOYU, 1.4), cz(52, 138, 250, 138, KOYU, 1.4)]
for v_ in (4, 8, 12, 16):
    y = 138 - v_ * 7.4
    g.append(cz(52, y, 250, y, '#bcd9de', 1, True) + yazi(45, y + 5, str(v_), 12, KOYU, 'end'))
for i, (ad, n) in enumerate(sinif.items()):
    g.append(dik(78 + i * 92, 138 - n * 7.4, 50, n * 7.4, DOLGU if i == 0 else '#9fd0da') + yazi(103 + i * 92, 158, ad, 13))
g.append(yazi(62, 12, 'Öğrenci sayısı', 11, KOYU, 'start'))
ekle('Grafik, bir sınıftaki öğrenci sayılarını gösteriyor. Nöbetçi, sınıf listesinden rastgele seçilecektir.', svg(256, 164, *g),
     'Nöbetçinin erkek öğrenci olma olasılığı kaçtır?', kesirler((3, 7), (4, 7), (2, 3), (3, 4)),
     Q(sinif['Erkek'], sum(sinif.values())), f'{k(12, "16 + 12")} = {k(3, 7)}', senaryo=True)


# ===== 6 eş olmayan bölgeli kare hedef =====
O = (100, 100)
UST_SOL, UST_SAG, ALT_SAG, ALT_SOL, ALT_ORTA = (4, 4), (196, 4), (196, 196), (4, 196), (100, 196)
bol = {'K': (UST_SOL, UST_SAG, O), 'L': (UST_SAG, ALT_SAG, O), 'M': (ALT_SOL, ALT_ORTA, O),
       'N': (ALT_ORTA, ALT_SAG, O), 'P': (UST_SOL, ALT_SOL, O)}


def alan(p):
    return Q(abs(sum(p[i][0] * p[i - 1][1] - p[i - 1][0] * p[i][1] for i in range(len(p)))), 2)


assert sum(alan(p) for p in bol.values()) == 192 * 192 and alan(bol['M']) == alan(bol['N'])
g = []
for h, p in bol.items():
    g.append(cok(p, {'K': DOLGU, 'L': '#fff', 'M': '#ffe6a8', 'N': '#9fd0da', 'P': '#fff'}[h], KK, 1.8))
    g.append(yazi(sum(x for x, _ in p) / 3, sum(y for _, y in p) / 3 + 6, h, 17))
ekle('Kare hedef tahtası köşegenleriyle dört eş üçgene ayrılmış, alttaki üçgen de M ve N eş parçalarına bölünmüştür.',
     svg(200, 200, *g), 'Tahtaya rastgele saplanan bir okun M bölgesinde olma olasılığı kaçtır?',
     kesirler((1, 16), (1, 8), (1, 5), (1, 4)), alan(bol['M']) / (192 * 192),
     f'Alttaki çeyrek iki eş parçaya bölünmüştür: {k(1, 4)} : 2 = {k(1, 8)}')

# ===== 7 domino =====
tas = [(1, 4), (2, 6), (3, 3), (5, 5), (0, 5), (2, 3), (4, 6), (1, 2)]


def benek(x, y, n):
    yer = {0: [], 1: [(2, 2)], 2: [(1, 1), (3, 3)], 3: [(1, 1), (2, 2), (3, 3)], 4: [(1, 1), (1, 3), (3, 1), (3, 3)],
           5: [(1, 1), (1, 3), (2, 2), (3, 1), (3, 3)], 6: [(1, 1), (1, 2), (1, 3), (3, 1), (3, 2), (3, 3)]}[n]
    assert len(yer) == n
    return ''.join(nokta(x + 34 * i / 4, y + 34 * j / 4) for i, j in yer)


s = svg(302, 156, *[dik(2 + (i % 4) * 76, 2 + (i // 4) * 80, 70, 72, 'none', 'none', 0)
                    + dik(20 + (i % 4) * 76, 2 + (i // 4) * 80, 36, 72, '#fff', KK, 1.8, 6)
                    + cz(20 + (i % 4) * 76, 38 + (i // 4) * 80, 56 + (i % 4) * 76, 38 + (i // 4) * 80)
                    + benek(21 + (i % 4) * 76, 3 + (i // 4) * 80, a) + benek(21 + (i % 4) * 76, 39 + (i // 4) * 80, b)
                    for i, (a, b) in enumerate(tas)])
ekle('Şekildeki domino taşları kapalı olarak karıştırılıyor ve biri seçiliyor.', s,
     'Seçilen taşın üzerindeki toplam benek sayısının 5 olma olasılığı kaçtır?', kesirler((1, 8), (1, 4), (3, 8), (1, 2)),
     olasilik(tas, lambda t: sum(t) == 5), f'Toplamı 5 olanlar: 1–4, 0–5, 2–3 → {k(3, 8)}')

# ===== 8 kesin olay: numaralı toplar =====
TOP8 = [15, 25, 30, 45, 60]
g = [f'<path d="M6 8v70q0 16 16 16h264q16 0 16 -16V8" fill="{ACIK}" stroke="{KK}" stroke-width="2.2"/>']
for i, n in enumerate(TOP8):
    g.append(daire(42 + i * 56, 62, 25, '#fff') + yazi(42 + i * 56, 68, str(n), 18))
olay8 = [('30’dan büyük sayı', lambda n: n > 30), ('Çift sayı', lambda n: n % 2 == 0),
         ('3’ün katı', lambda n: n % 3 == 0), ('5’in katı', lambda n: n % 5 == 0)]
ekle('Üzerinde sayı yazan eş toplardan biri torbadan rastgele çekiliyor.', svg(308, 98, *g),
     'Hangisinin çekilmesi <u>kesin</u> olaydır?', [(a, olasilik(TOP8, f)) for a, f in olay8], Q(1),
     'Toplardaki sayıların hepsi 5’in katıdır; bu olayın olasılığı 1’dir.', sirali=False)

# ===== 9 şifre (senaryo) =====
tus = ['1', '2', '3', '4', '5', '6', '7', '8', '9', '', '0', '']
s = svg(196, 214, dik(2, 2, 192, 210, ACIK, KK, 2, 18),
        ''.join(f'<rect x="{18 + (i % 3) * 56}" y="{14 + (i // 3) * 48}" width="48" height="40" rx="10" fill="#fff" stroke="{KK}" stroke-width="1.6"/>'
                + yazi(42 + (i % 3) * 56, 41 + (i // 3) * 48, t, 19) for i, t in enumerate(tus) if t))
ekle('Ece, şifresinin yalnız son rakamını unutmuştur. Bu rakamın <b>tek</b> olduğunu hatırlıyor ve tek rakamlardan birini rastgele tuşluyor.', s,
     'Ece’nin doğru rakamı tuşlama olasılığı kaçtır?', kesirler((1, 10), (1, 9), (1, 5), (1, 2)),
     Q(1, len([r for r in range(10) if r % 2])), f'Tek rakamlar 1, 3, 5, 7, 9: 5 eş olasılıklı durum → {k(1, 5)}', senaryo=True)

# ===== 10 kumbara (senaryo) =====
g = [f'<ellipse cx="112" cy="84" rx="96" ry="66" fill="#f6c9cf" stroke="{KK}" stroke-width="2.2"/>',
     dik(196, 66, 34, 38, '#f0aeb8', KK, 2, 12), nokta(208, 85, 3.5), nokta(219, 85, 3.5),
     cok([(150, 30), (182, 8), (184, 46)], '#f0aeb8', KK, 2), dik(56, 144, 22, 22, '#f0aeb8'), dik(146, 144, 22, 22, '#f0aeb8'),
     cz(86, 28, 136, 28, KK, 6), nokta(172, 62, 4),
     yazi(108, 76, 'Toplam', 15), yazi(108, 98, '24 madenî para', 15), yazi(108, 120, '1 TL ve 50 kuruş', 12)]
ekle(f'Her paranın çıkma olasılığının eşit olduğu bir kumbaradan rastgele çıkan bir paranın 1 TL olma olasılığı {k(5, 8)}’dir.', svg(236, 170, *g),
     'Kumbarada kaç tane 50 kuruş vardır?', sayilar(5, 9, 12, 15), 24 - 24 * Q(5, 8),
     f'1 TL sayısı 24 · {k(5, 8)} = 15; 50 kuruş 24 − 15 = 9', senaryo=True)

# ===== 11 saat kadranı =====
g = [daire(105, 105, 102, '#fff', KK, 3)]
for n in range(1, 13):
    a = math.radians(n * 30)
    g.append(yazi(105 + 82 * math.sin(a), 111 - 82 * math.cos(a), str(n), 16))
g.append(cz(105, 105, 105, 52, KOYU, 3) + cz(105, 105, 140, 125, KOYU, 4) + nokta(105, 105, 6, KOYU))
ekle('Bir duvar saatinin kadranındaki 12 sayıdan biri rastgele seçiliyor.', svg(210, 210, *g),
     'Seçilen sayının yazılışında “1” rakamı bulunma olasılığı kaçtır?', kesirler((1, 12), (1, 6), (1, 4), (1, 3)),
     olasilik(range(1, 13), lambda n: '1' in str(n)), f'1, 10, 11, 12 → {k(4, 12)} = {k(1, 3)}')

# ===== 12 olasılığı değiştirmeyen ekleme =====
Y_, M_ = 4, 6
g = [dik(30, 2, 240, 96, '#fff', KK, 2, 16)]
for i in range(Y_ + M_):
    x, y = 62 + (i % 5) * 44, 28 + (i // 5) * 42
    g.append(daire(x, y, 17, '#a8dcae' if i < Y_ else '#cdb6e8') + yazi(x, y + 5, 'Y' if i < Y_ else 'M', 15))
ek = [(2, 3), (1, 1), (2, 2), (3, 2)]
ekle(f'Torbada {Y_} yeşil (Y), {M_} mor (M) eş top vardır.', svg(300, 100, *g),
     'Torbaya aşağıdakilerden hangisi eklenirse yeşil top çekme olasılığı <u>değişmez</u>?',
     [(f'{a} yeşil, {b} mor', Q(Y_ + a, Y_ + M_ + a + b) == Q(Y_, Y_ + M_)) for a, b in ek], True,
     f'Başta {k(4, 10)} = {k(2, 5)}; 2 yeşil, 3 mor eklenince {k(6, 15)} = {k(2, 5)}', sirali=False)

# ===== 13 hangi kutu (senaryo) =====
KUTU = {'A': (3, 5), 'B': (5, 9), 'C': (7, 12), 'D': (4, 7)}
g = []
for i, (h, (a, b)) in enumerate(KUTU.items()):
    x, y = 4 + (i % 2) * 154, 4 + (i // 2) * 84
    g.append(dik(x, y + 14, 142, 62, DOLGU, KK, 1.8, 6) + dik(x - 3, y, 148, 17, '#9fd0da', KK, 1.8, 5)
             + yazi(x + 71, y + 13, h + ' kutusu', 11) + yazi(x + 71, y + 40, f'{b} kâğıt', 14) + yazi(x + 71, y + 64, f'{a} tanesi ödüllü', 12))
en = max(KUTU, key=lambda h: Q(*KUTU[h]))
ekle('Ali, aşağıdaki kutulardan birini seçip içinden rastgele bir kâğıt çekecektir. Kâğıtlar eştir.', svg(306, 164, *g),
     'Ali, ödül kazanma olasılığının en yüksek olması için hangi kutuyu seçmelidir?',
     [(h, h == en) for h in KUTU], True,
     f'{k(3, 5)} = 0,6; {k(5, 9)} ≈ 0,56; {k(7, 12)} ≈ 0,58; {k(4, 7)} ≈ 0,57. En büyüğü A.', senaryo=True, sirali=False)

# ===== 14 kitaplık tablosu =====
raf = {'Roman': 18, 'Hikâye': 12, 'Şiir': 6, 'Masal': 4}
g = []
for i, (ad, n) in enumerate(raf.items()):
    g.append(dik(4 + i * 76, 4, 76, 30, DOLGU, KK, 1.4) + yazi(42 + i * 76, 24, ad, 13)
             + dik(4 + i * 76, 34, 76, 36, '#fff', KK, 1.4) + yazi(42 + i * 76, 58, str(n), 17))
ekle('Tabloda bir raftaki kitapların türlerine göre sayıları verilmiştir. Raftan rastgele bir kitap alınıyor.', svg(312, 74, *g),
     'Alınan kitabın hikâye <u>olmama</u> olasılığı kaçtır?', kesirler((3, 10), (2, 5), (7, 10), (9, 10)),
     Q(sum(raf.values()) - raf['Hikâye'], sum(raf.values())), f'Hikâye olmayan 40 − 12 = 28 kitap: {k(28, 40)} = {k(7, 10)}')

# ===== 15 küp açınımı: sıralama =====
YUZ = ['yıldız', 'üçgen', 'yıldız', 'daire', 'üçgen', 'üçgen']
YER = [(1, 0), (0, 1), (1, 1), (2, 1), (3, 1), (1, 2)]


def isaret(x, y, t):
    if t == 'daire':
        return daire(x, y, 13, '#9fd0da', KK, 1.8)
    if t == 'üçgen':
        return cok([(x, y - 15), (x + 14, y + 11), (x - 14, y + 11)], '#f3c6c6', KK, 1.8)
    return cok([(x + (16 if i % 2 == 0 else 7) * math.sin(i * math.pi / 5),
                 y - (16 if i % 2 == 0 else 7) * math.cos(i * math.pi / 5)) for i in range(10)], SARI, KK, 1.5)


s = svg(180, 136, *[dik(2 + i * 44, 2 + j * 44, 44, 44, '#fff', KK, 1.8) + isaret(24 + i * 44, 24 + j * 44, t)
                    for (i, j), t in zip(YER, YUZ)])
OL = {'K': olasilik(YUZ, lambda t: t == 'yıldız'), 'L': olasilik(YUZ, lambda t: t != 'daire'),
      'M': olasilik(YUZ, lambda t: t == 'daire')}
sira = sorted(OL, key=OL.get)
assert len(set(OL.values())) == 3
ekle('Açınımı verilen küp katlanıp zar gibi atılıyor. K: yıldız gelmesi, L: daire gelmemesi, M: daire gelmesi olaylarıdır.', s,
     'Bu olayların olasılıklarının küçükten büyüğe sıralanışı hangisidir?',
     [(' &lt; '.join(o), list(o) == sira) for o in ('KLM', 'MKL', 'LKM', 'MLK')], True,
     f'K = {k(2, 6)}, L = {k(5, 6)}, M = {k(1, 6)} olduğundan M &lt; K &lt; L', sirali=False)

# ===== 16 üç renkli şeker (senaryo) =====
g = [cok([(30, 46), (12, 24), (10, 92), (30, 72)], '#9fd0da'), cok([(236, 46), (254, 24), (256, 92), (236, 72)], '#9fd0da'),
     f'<ellipse cx="133" cy="60" rx="108" ry="55" fill="{ACIK}" stroke="{KK}" stroke-width="2.2"/>',
     yazi(133, 40, '36 eş şeker', 16), yazi(133, 66, 'çilekli, limonlu,', 13), yazi(133, 86, 'naneli', 13)]
ekle(f'Paketteki şekerlerden rastgele alınan birinin çilekli olma olasılığı {k(1, 4)}, limonlu olma olasılığı {k(5, 12)}’dir.', svg(266, 120, *g),
     'Pakette kaç naneli şeker vardır?', sayilar(7, 9, 12, 15), 36 - 36 * Q(1, 4) - 36 * Q(5, 12),
     'Çilekli 9, limonlu 15, naneli 36 − 9 − 15 = 12', senaryo=True)

# ===== 17 rakam karşılaştırma =====
sayi = list(range(30, 50))
s = svg(308, 66, *[daire(27 + i * 51, 33, 23, '#fff') + yazi(27 + i * 51, 39, t, 16) for i, t in enumerate(('30', '31', '32', '…', '48', '49'))])
ekle('30’dan 49’a kadar (30 ve 49 dâhil) her doğal sayı birer eş topa yazılmış ve toplardan biri çekilmiştir.', s,
     'Çekilen sayının birler basamağındaki rakamın, onlar basamağındaki rakamdan büyük olma olasılığı kaçtır?',
     kesirler((1, 2), (11, 20), (3, 5), (13, 20)), olasilik(sayi, lambda n: n % 10 > n // 10),
     f'34–39 (6 tane) ve 45–49 (5 tane): {k(11, 20)}')

# ===== 18 toplam sayı ne olamaz =====
g = [cok([(92, 30), (78, 8), (102, 16), (120, 4), (138, 16), (162, 8), (148, 30)], '#f0d9a8'),
     f'<path d="M92 30Q40 76 54 118Q64 142 120 142Q176 142 186 118Q200 76 148 30Z" fill="#f7e8c6" stroke="{KK}" stroke-width="2"/>',
     cz(90, 30, 150, 30, KK, 5), yazi(120, 82, 'kırmızı bilye', 13), yazi(120, 101, 'olasılığı', 13), yazi(120, 127, '3/8', 20)]
top_ = [16, 24, 36, 40]
ekle(f'Bir torbada eş bilyeler vardır. Rastgele çekilen bir bilyenin kırmızı olma olasılığı {k(3, 8)}’dir.', svg(240, 148, *g),
     'Torbadaki toplam bilye sayısı aşağıdakilerden hangisi <u>olamaz</u>?',
     [(str(n), (n * Q(3, 8)).denominator != 1) for n in top_], True,
     f'Kırmızı sayısı doğal sayı olmalı: 36 · {k(3, 8)} = 13,5 olamaz.', sirali=False)

# ===== 19 bilinmeyen kart =====
acik = [3, 8, 12, 7, 10]
s = svg(308, 66, *[dik(4 + i * 51, 4, 46, 58, '#fff' if i < 5 else '#ffe6a8', KK, 1.8, 8)
                   + yazi(27 + i * 51, 40, str(n), 20) for i, n in enumerate(acik + ['?'])])
aday = [9, 10, 12, 14]
ekle('Altı karttan birinin üzerindeki sayı gizlenmiştir. Kartlardan biri rastgele çekildiğinde çift sayı gelme olasılığı tek sayı gelme olasılığına eşittir.', s,
     'Gizlenen sayı aşağıdakilerden hangisi olabilir?',
     [(str(a), olasilik(acik + [a], lambda n: n % 2 == 0) == olasilik(acik + [a], lambda n: n % 2 == 1)) for a in aday], True,
     'Açık kartlarda 3 çift (8, 12, 10), 2 tek (3, 7) vardır; gizli sayı tek olmalı: 9', sirali=False)

# ===== 20 oyun yolu (senaryo) =====
baslangic, tuzak = 13, {15, 18}
g = []
for i, n in enumerate(range(13, 21)):
    x, y = (4 + i * 76, 8) if i < 4 else (4 + (7 - i) * 76, 68)
    g.append(dik(x, y, 72, 54, '#f6b9ba' if n in tuzak else ('#a8dcae' if n == baslangic else '#fff'), KK, 1.8, 8) + yazi(x + 36, y + 20, str(n), 14))
    if n in tuzak:
        g.append(yazi(x + 36, y + 42, 'tuzak', 12, '#8a1f1f'))
    if n == baslangic:
        g.append(daire(x + 36, y + 38, 10, KK))
hedefler = [baslangic + z for z in range(1, 7)]
ekle('Bir oyunda Mert’in piyonu 13. karededir. Mert zarı bir kez atıp piyonunu gelen sayı kadar ileri götürecektir.', svg(308, 130, *g),
     'Piyonun tuzak <u>olmayan</u> bir kareye gelme olasılığı kaçtır?', kesirler((1, 6), (1, 3), (1, 2), (2, 3)),
     olasilik(hedefler, lambda n: n not in tuzak), f'Gidilebilecek kareler 14–19; tuzaklar 15 ve 18: {k(4, 6)} = {k(2, 3)}', senaryo=True)

# ---------- denetim ----------
assert len(SORU) == 20
senaryolu = [i for i, z in enumerate(SORU, 1) if z['senaryo']]
assert 6 <= len(senaryolu) <= 7, senaryolu
anahtar = ''.join(z['harf'] for z in SORU)
print(anahtar, Counter(anahtar))
assert Counter(anahtar) == Counter(A=5, B=5, C=5, D=5), Counter(anahtar)
assert not any(anahtar[i] == anahtar[i + 1] == anahtar[i + 2] for i in range(18)), anahtar

# ---------- sayfa ----------
UZUN = {2, 3}                         # tek sütun şık
IKILI = {8, 12, 15}                      # iki sütun şık
SUTUN = [[1, 2], [3, 4], [5, 6], [7, 8, 9], [10, 11], [12, 13, 14], [15, 16, 17], [18, 19, 20]]
BOY = {5: 1.25, 7: .9, 9: .8, 10: 1.2, 11: 1.1}       # dar sütunda yer açmak için şeklin taban boyu
assert [n for c in SUTUN for n in c] == list(range(1, 21))


def soru(n):
    z = SORU[n - 1]
    kk = 1 if n in UZUN else 2 if n in IKILI else 4
    w, h = (float(t) for t in z['sekil'].split('viewBox="0 0 ')[1].split('"')[0].split())
    h *= BOY.get(n, 1)
    return (f'<div class="soru" style="flex-grow:{h:g}"><span class="no">{n}</span><p>{z["metin"]}</p>'
            f'<div class="sek" style="flex:1 1 {h:g}px;min-height:{h * .9:g}px;max-height:{h * 1.45:g}px">{z["sekil"]}</div><p>{z["sor"]}</p>'
            f'<div class="siklar" style="grid-template-columns:repeat({kk},1fr)">'
            + ''.join(f'<div class="sik"><b>{h_})</b> {o}</div>' for h_, o in zip('ABCD', z['sik'])) + '</div></div>')


sutun = ['<div class="kol">' + ''.join(soru(n) for n in c) + '</div>' for c in SUTUN]
tablo = ('<table class="anahtar">' + ''.join(
    '<tr>' + ''.join(f'<th>{i + j + 1}</th>' for j in range(10)) + '</tr><tr>'
    + ''.join(f'<td>{SORU[i + j]["harf"]}</td>' for j in range(10)) + '</tr>' for i in (0, 10)) + '</table>')
cozumler = ''.join(f'<div class="cozum"><b>{i}.</b> {z["cozum"]}</div>' for i, z in enumerate(SORU, 1))

CSS = TEMALAR['lgs'] + '''
.serit{background:var(--mz1);border-left-color:var(--mavi)}
body>.serit,body>.bolum,.baslik-kutusu,.sayfa>*{margin-right:2px}
.sayfa{height:966px;display:flex;flex-direction:column;break-after:page}
.sayfa>*{flex:none}
.sayfa>.sutunlar{flex:1;min-height:0;display:flex;font-size:13.5px;line-height:1.45}
.kol{flex:1 1 0;min-width:0;display:flex;flex-direction:column;gap:20px;padding-bottom:6px}
.kol+.kol{border-left:1px solid #c4e3e8;padding-left:17px;margin-left:17px}
.soru{margin:0;display:flex;flex-direction:column;flex-basis:auto}
.soru>*{flex:none}.soru p{margin:0 0 6px}
.soru .no{align-self:flex-start}
.soru .sek{display:flex;justify-content:center;margin:4px 0 9px;overflow:hidden}
.sek svg{display:block;width:100%;height:100%}
.siklar{margin-top:6px;gap:7px 6px;font-size:14.5px}
.sik{white-space:nowrap}
.anahtar{width:calc(100% - 2px)!important}.anahtar th,.anahtar td{border-color:#8fc6cf}
.cozumler{font-size:12.8px;line-height:19px}.cozum{margin-bottom:9px}
'''
bas_ = ('<div class="baslik-kutusu"><img class="logo-tam" src="../logo-tam.png" alt="mustafaktoriyel"><div><h1>8. Sınıf Matematik<br>'
        'Olasılık – Yeni Nesil Test</h1><div class="alt">Olası durumlar&nbsp;• Daha olası olay&nbsp;• Basit olayın olasılığı&nbsp;• '
        'Kesin ve imkânsız olay&nbsp;• Sayı bulma</div></div></div>'
        '<div class="bilgi"><span class="a">Adı Soyadı:</span><span class="b">Sınıf:</span><span class="c">No:</span><span class="d">Süre: 30 dk</span></div>'
        '<div class="serit">Bu test <b>20 sorudan</b> oluşmaktadır. Her sorunun yalnızca bir doğru cevabı vardır. '
        'Önce <b>Olasılık Konu Özetini</b> gözden geçirmen önerilir.</div>'
        '<div class="bolum">BASİT OLAYLARIN OLMA OLASILIĞI <span class="t">(Sorular 1–20)</span></div>')
sayfalar = ''.join(f'<div class="sayfa">{bas_ if i == 0 else ""}<div class="sutunlar">{sutun[2 * i]}{sutun[2 * i + 1]}</div></div>'
                   for i in range(len(SUTUN) // 2))
H = ('<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8">'
     '<meta name="ust-yazi" content="8. Sınıf Matematik • Olasılık"><meta name="tema" content="lgs">'
     f'<meta name="qr" content="https://pdf.mustafaktoriyel.com/k/{PID}/">'
     f'<link rel="stylesheet" href="../sablon.css"><title>Olasılık – Yeni Nesil Test</title><style>{CSS}</style></head><body>'
     f'{sayfalar}<div class="bolum">CEVAP ANAHTARI</div>{tablo}'
     f'<div class="bolum">KISA ÇÖZÜMLER</div><div class="cozumler">{cozumler}</div></body></html>')
with open(os.path.join(D, 'test.html'), 'w', encoding='utf-8') as f:
    f.write(H)
print(anahtar, 'senaryolu:', senaryolu)
