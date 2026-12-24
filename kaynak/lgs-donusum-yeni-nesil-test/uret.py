"""8. Sınıf (LGS) Dönüşüm Geometrisi yeni nesil test (20 soru, 4 şık). Kullanım: python3 uret.py  ->  test.html
Her cevap sorunun verilerine dönüşümler uygulanarak hesaplanır; dört şıktan yalnız birinin doğru olduğu assert ile denetlenir."""
import os, sys
from collections import Counter
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.path.insert(0, os.path.join(D, '..', 'lgs-donusum-konu-ozeti'))
sys.dont_write_bytecode = True
from ayt_ozet import TEMALAR
from ciz import *

PID = 'lgs-donusum-geometrisi-yeni-nesil-test'
YESIL = '#12894f'
SORU = []


def ekle(metin, sekil, sor, siklar, dogru, cozum, senaryo=False, sirali=True, sutun=None):
    """siklar: [(yazı, değer)]; dogru: soru verilerinden hesaplanan değer; yalnız bir şık ona eşit olmalı."""
    n = len(SORU) + 1
    assert len(siklar) == 4 and len({s for s, _ in siklar}) == 4, n
    degerler = [d for _, d in siklar]
    uyan = [i for i, d in enumerate(degerler) if d == dogru]
    assert len(uyan) == 1, (n, uyan)
    if sirali:
        assert all(a < b for a, b in zip(degerler, degerler[1:])), (n, 'şıklar sıralı değil')
    SORU.append(dict(metin=metin, sekil=sekil, sor=sor, sik=[s for s, _ in siklar], harf='ABCD'[uyan[0]],
                     cozum=cozum, senaryo=senaryo, sutun=sutun))


def noktalar(*p):
    return [(nk(x), x) for x in p]


def s_(g):
    assert g.w <= 326, g.w
    return g.svg('')


def ot(p, dx, dy):
    return otele([p], dx, dy)[0]


def kay(dx, dy):
    a = f'{abs(dx)} birim {"sağa" if dx > 0 else "sola"}'
    b = f'{abs(dy)} birim {"yukarı" if dy > 0 else "aşağı"}'
    return f'{a}, {b}'


# ===== 1 öteleme miktarı =====
S = [(1, 3), (3, 3), (3, 5), (1, 6)]
T = otele(S, 7, -2)
g = Izgara(0, 12, 0, 7, 23)
g.cok(S)
g.cok(T, SARI, A)
g.yazi(2, 4.2, 'K', KK, 16)
g.yazi(9, 2.2, 'K′', A, 16)
d = {(T[i][0] - S[i][0], T[i][1] - S[i][1]) for i in range(4)}
assert len(d) == 1
ekle('Kareli kâğıtta K şekli ötelenerek K′ şekli elde edilmiştir.', s_(g), 'Yapılan öteleme aşağıdakilerden hangisidir?',
     [(kay(*v), v) for v in ((5, -2), (7, -2), (-7, 2), (9, -2))], d.pop(),
     'Karşılıklı köşeler arasında 7 birim sağa, 2 birim aşağı vardır.', sirali=False)

# ===== 2 koordinatta öteleme =====
U = [(-4, 1), (-2, 4), (-1, 2)]
A1 = (1, -2)
g = Izgara(-5, 5, -3, 5, 22, 'eksen')
g.cok(U, sef=.45)
for p, ad, dx, dy, h in ((U[0], 'A', -5, 15, 'end'), (U[1], 'B', 0, -8, 'middle'), (U[2], 'C', 0, -8, 'middle')):
    g.nokta(p, ad, KK, dx, dy, 15, h)
g.nokta(A1, 'A′', A, 7, -6, 15)
ekle('ABC üçgeni öteleniyor ve A köşesi A′ noktasına geliyor.', s_(g),
     'B köşesinin görüntüsü hangi noktadır?', noktalar((-7, 7), (3, 7), (3, 1), (4, -1)),
     ot(U[1], A1[0] - U[0][0], A1[1] - U[0][1]),
     'A, 5 sağa 3 aşağı gitmiştir; B(−2, 4) → (3, 1).', sirali=False)

# ===== 3 y eksenine göre yansıma =====
U = [(1, 1), (3, 4), (5, 2)]
g = Izgara(-6, 6, -2, 5, 22, 'eksen')
g.cok(U, sef=.45)
for p, ad, dx, dy, h in ((U[0], 'A', 3, 16, 'start'), (U[1], 'B', 0, -8, 'middle'), (U[2], 'C', 7, -5, 'start')):
    g.nokta(p, ad, KK, dx, dy, 15, h)
ekle('Koordinat sisteminde ABC üçgeni verilmiştir. Üçgenin y eksenine göre yansıması alınıyor.', s_(g),
     'Aşağıdakilerden hangisi görüntü üçgeninin bir köşesi <u>değildir</u>?',
     [(nk(p), p not in yy(U)) for p in ((-5, -2), (-1, 1), (-3, 4), (-5, 2))], True,
     'Görüntünün köşeleri (−1, 1), (−3, 4) ve (−5, 2)’dir.', sirali=False)

# ===== 4 hangi şekil ötelenmiş =====
Ks = [(1, 6), (4, 6), (4, 7), (2, 7), (2, 9), (1, 9)]
aday = {'A': otele(dikey(Ks, 2.5), 6, 0), 'B': otele(yatay(Ks, 7.5), 11, 0),
        'C': otele(yatay(dikey(Ks, 2.5), 7.5), 1, -6), 'D': otele(Ks, 8, -6)}
g = Izgara(0, 17, -1, 10, 17.5)
g.cok(Ks, SARI, A)
g.yazi(2.5, 5, 'K', A, 16)
for ad, P_ in aday.items():
    g.cok(P_)
    xs, ys = [p[0] for p in P_], [p[1] for p in P_]
    g.yazi((min(xs) + max(xs)) / 2, min(ys) - 1, ad, KK, 15)
ekle('Kareli kâğıtta K şekli ile dört farklı şekil verilmiştir.', s_(g),
     'Hangisi K şeklinin yalnız öteleme ile elde edilmiş görüntüsüdür?',
     [(h, norm(aday[h]) == norm(Ks)) for h in 'ABCD'], True,
     'Ötelemede şeklin yönü değişmez; yönü K ile aynı olan yalnız D’dir.', sirali=False)

# ===== 5 robot süpürge (senaryo) =====
bas_, ilk, L_ = (1, 1), (5, 1), (4, 4)
ara = ot(bas_, *ilk)
g = Izgara(0, 9, 0, 5, 22)
g.nokta(bas_, None, A, r=8)
g.yazi(1, 1, 'Robot', A, 13, dy=20)
g.nokta(L_, 'L', KK, 6, -6, 15)
ekle('Robot süpürge önce 5 birim sağa, 1 birim yukarı gidiyor. İkinci bir öteleme hareketiyle L noktasına varıyor.', s_(g),
     'İkinci hareket hangisidir?', [(kay(*v).replace(' birim', ''), v) for v in ((2, 2), (-2, 2), (-3, 1), (-2, 3))],
     (L_[0] - ara[0], L_[1] - ara[1]),
     'Toplamda 3 sağa, 3 yukarı gitmelidir: ikinci hareket 2 sola, 2 yukarı.', senaryo=True, sirali=False)

# ===== 6 noktalı kâğıtta yansıma =====
P = (4, 5)
ad_ = {'A': (8, 5), 'B': (4, 0), 'C': (4, 1), 'D': (2, 1)}
g = Izgara(0, 10, 0, 6, 26, 'nokta')
g.cz((0, 3), (10, 3), A, 3)
g.yazi(10, 3, 'd', A, 16, 'end', dy=-8)
g.nokta(P, 'P', A, 8, -5, 15)
for k_, p in ad_.items():
    g.nokta(p, k_, KK, 8, -5, 15)
ekle('Noktalı kâğıtta P noktası ve d doğrusu verilmiştir.', s_(g),
     'P noktasının d doğrusuna göre yansıması hangisidir?', [(k_, p) for k_, p in ad_.items()], yatay([P], 3)[0],
     'P, d’nin 2 birim üstündedir; görüntüsü tam altında, 2 birim aşağıdadır.', sirali=False)

# ===== 7 simetri doğrusu =====
S = [(1, 1), (4, 1), (4, 5), (3, 3)]
T = dikey(S, 7)
g = Izgara(0, 14, 0, 7, 21)
g.cok(S)
g.cok(T)
dog = {'k': 7, 'm': 5, 'n': 8, 'p': 9}
for ad, x in dog.items():
    g.cz((x, 0), (x, 6), A, 2.2, True)
    g.yazi(x, 6, ad, A, 15, dy=-6)
ekle('Aşağıdaki iki şekil, kesik çizgili doğrulardan birine göre birbirinin yansımasıdır.', s_(g),
     'Simetri doğrusu hangisidir?', [(a, ayni(dikey(S, x), T)) for a, x in dog.items()], True,
     'Karşılıklı köşelerin tam ortasından k doğrusu geçer.', sirali=False)

# ===== 8 kilim (senaryo) =====
motif = [(0, 0), (4, 0), (2, 3)]
g = Izgara(0, 13, -2, 4, 22.5, 'bos')
g.cok([(0, 0), (13, 0), (13, 3), (0, 3)], '#f7fbfc', SOLUK, 1.2)
for i in range(3):
    g.cok(otele(motif, 4 * i, 0), DOLGU if i != 1 else DOLGU)
    g.yazi(2.8 + 4 * i, .5, f'{i+1}.', KK, 13)
g.yazi(12.55, 1.2, '…', KK, 18)


def olcu(g, x1, x2, y, t):
    g.cz((x1, y), (x2, y), KOYU, 1.2)
    for x in (x1, x2):
        g.cz((x, y - .2), (x, y + .2), KOYU, 1.2)
    g.yazi((x1 + x2) / 2, y, t, KOYU, 13.5, dy=17)


olcu(g, 0, 2, -.6, '2 dm')
olcu(g, 2, 6, -.6, '4 dm')
g.cz((2, 3), (2, -.6), KOYU, 1, True)
g.cz((6, 3), (6, -.6), KOYU, 1, True)
ekle('Bir kilimde üçgen motif, her seferinde 4 dm sağa ötelenerek tekrarlanıyor.', s_(g),
     '7. motifin tepe noktası, kilimin sol ucundan kaç desimetre uzaktadır?',
     [(str(v), v) for v in (22, 24, 26, 30)], otele([motif[2]], 4 * 6, 0)[0][0],
     '1. tepeden sonra 6 öteleme vardır: 2 + 6 · 4 = 26 dm', senaryo=True)

# ===== 9 yansıyınca değişmeyen harf =====
HARF = {'F': [(0, 0), (1, 0), (1, 2), (2, 2), (2, 3), (1, 3), (1, 4), (3, 4), (3, 5), (0, 5)],
        'T': [(1, 0), (2, 0), (2, 4), (3, 4), (3, 5), (0, 5), (0, 4), (1, 4)],
        'L': [(0, 0), (3, 0), (3, 1), (1, 1), (1, 5), (0, 5)],
        'P': [(0, 0), (1, 0), (1, 2), (3, 2), (3, 5), (0, 5)]}


def harf(P_):
    g = Izgara(0, 3, 0, 5, 13, 'kare', pay=3)
    g.cok(P_)
    return g.svg('')


def yansiyinca_ayni(P_):
    xs = [p[0] for p in P_]
    return ayni(dikey(P_, (min(xs) + max(xs)) / 2), P_)


ekle('Kareli kâğıda dört harf çizilmiştir. Her biri düşey bir doğruya göre yansıtılıyor.', '',
     'Hangi harfin görüntüsü, kendisiyle aynı görünür?',
     [(harf(v), yansiyinca_ayni(v)) for v in HARF.values()], True,
     'T harfinin sol ve sağ yarısı birbirinin yansımasıdır.', sirali=False, sutun=4)

# ===== 10 görüntüden asıl noktaya =====
G = (-6, 5)
g = Izgara(-7, 7, -2, 6, 21, 'eksen')
g.nokta(G, 'K′', A, 6, -7, 15)
ekle('K noktasının y eksenine göre yansıması alınınca şekildeki K′(−6, 5) noktası elde ediliyor.', s_(g),
     'K noktasının koordinatları nedir?', noktalar((-6, -5), (-5, 6), (5, -6), (6, 5)), yy([G])[0],
     'Yansımayı geri al: x’in işareti yeniden değişir, K(6, 5).', sirali=False)

# ===== 11 gemi (senaryo) =====
L, hamle = (1, 1), [(7, 2), (-3, 5)]
yol = [L]
for h in hamle:
    yol.append(ot(yol[-1], *h))
g = Izgara(0, 10, 0, 9, 22)
g.ok(yol[0], yol[1], K, 2.6)
g.ok(yol[1], yol[2], K, 2.6)
g.nokta(yol[0], 'Liman', A, 0, 19, 14, 'middle')
g.nokta(yol[2], 'Gemi', KK, 8, -6, 14)
donus = (L[0] - yol[-1][0], L[1] - yol[-1][1])
ekle('Bir gemi limandan çıkıp önce 7 birim sağa, 2 birim yukarı; sonra 3 birim sola, 5 birim yukarı gidiyor.', s_(g),
     'Gemiyi tek bir öteleme ile limana döndüren hareket hangisidir?',
     [(kay(*v), v) for v in ((-4, -7), (4, 7), (-10, -7), (-4, -3))], donus,
     'Gidiş toplamı 4 sağa, 7 yukarı; dönüş 4 sola, 7 aşağıdır.', senaryo=True, sirali=False)

# ===== 12 x = 6 doğrusuna göre =====
P = (2, 3)
g = Izgara(-1, 12, -1, 5, 23, 'eksen')
g.cz((6, -1), (6, 5), A, 3)
g.yazi(6, 5, 'd', A, 16, 'start', dx=6, dy=13)
g.nokta(P, 'A(2, 3)', KK, 0, -9, 14, 'middle')
ekle('Şekildeki d doğrusu y eksenine paraleldir ve x eksenini 6’da keser.', s_(g),
     'A noktasının d doğrusuna göre yansıması hangisidir?', noktalar((6, 3), (2, 9), (8, 3), (10, 3)), dikey([P], 6)[0],
     'A, d’ye 4 birim uzaktadır; öbür tarafta 6 + 4 = 10. Görüntü (10, 3).', sirali=False)

# ===== 13 değişen özellik =====
S = [(1, 1), (2, 1), (2, 3), (4, 3), (4, 4), (2, 4), (2, 5), (5, 5), (5, 6), (1, 6)]
T = dikey(S, 6.5)
g = Izgara(0, 13, 0, 7, 21)
g.cok(S)
g.cok(T, SARI, A)
g.cz((6.5, 0), (6.5, 7), KOYU, 1.6, True)


def alan(P_):
    return abs(sum(P_[i][0] * P_[i - 1][1] - P_[i - 1][0] * P_[i][1] for i in range(len(P_)))) / 2


def kenarlar(P_):
    return sorted(((P_[i][0] - P_[i - 1][0]) ** 2 + (P_[i][1] - P_[i - 1][1]) ** 2) for i in range(len(P_)))


def acilar(P_):
    v = []
    for i in range(len(P_)):
        a, b, c = P_[i - 1], P_[i], P_[(i + 1) % len(P_)]
        v.append((a[0] - b[0]) * (c[0] - b[0]) + (a[1] - b[1]) * (c[1] - b[1]))
    return sorted(v)


degisir = {'Kenar uzunlukları': kenarlar(S) != kenarlar(T), 'Açı ölçüleri': acilar(S) != acilar(T),
           'Alanı': alan(S) != alan(T), 'Yönü': norm(S) != norm(T)}
ekle('Şekilde bir harf motifi ve düşey doğruya göre yansıması verilmiştir.', s_(g),
     'Görüntüde aşağıdakilerden hangisi <u>değişmiştir</u>?', list(degisir.items()), True,
     'Yansımada ölçüler korunur, şeklin yönü ters döner.', sirali=False)

# ===== 14 kâğıt katlama (senaryo) =====
H = [(1, 1), (3, 1), (3, 3)]
g = Izgara(0, 8, 0, 4, 24, 'bos')
g.cok([(0, 0), (4, 0), (4, 4), (0, 4)], '#fff3d6', A, 2)
g.cok(H, '#fff', KOYU, 1.8, False, 1)
g.cz((4, 0), (4, 4), KOYU, 2.4, True)
g.yazi(4, 2, '← kat yeri', KOYU, 13.5, 'start', dx=8, dy=5)


def acik(sag):
    g = Izgara(0, 8, 0, 4, 15, 'bos', pay=3)
    g.cok([(0, 0), (8, 0), (8, 4), (0, 4)], '#fff3d6', A, 1.6)
    g.cok(H, '#fff', KOYU, 1.4, False, 1)
    g.cok(sag, '#fff', KOYU, 1.4, False, 1)
    g.cz((4, 0), (4, 4), A, 1, True)
    return g.svg('')


sag_ = {'A': dikey(H, 4), 'B': otele(H, 4, 0), 'C': yatay(dikey(H, 4), 2), 'D': yatay(otele(H, 4, 0), 2)}
ekle('Dikdörtgen biçimindeki kâğıt ortadan ikiye katlanıyor ve katlı kâğıttan şekildeki üçgen kesilip çıkarılıyor.', s_(g),
     'Kâğıt açıldığında görünümü hangisi olur?',
     [(acik(v), frozenset(v)) for v in sag_.values()], frozenset(dikey(H, 4)),
     'İki delik, kat yerine göre birbirinin yansımasıdır.', senaryo=True, sirali=False)

# ===== 15 ortak bölge =====
R = [(1, 1), (7, 1), (7, 5), (1, 5)]
T = otele(R, 2, 1)
g = Izgara(0, 11, 0, 7, 24)
g.cok(R)
ortak = sum(1 for i in range(11) for j in range(7)
            if all(min(p[0] for p in Q) < i + .5 < max(p[0] for p in Q) and min(p[1] for p in Q) < j + .5 < max(p[1] for p in Q)
                   for Q in (R, T)))
ekle('Kareli kâğıttaki dikdörtgen 2 birim sağa, 1 birim yukarı öteleniyor. Her kare 1 br²’dir.', s_(g),
     'Dikdörtgen ile görüntüsünün ortak bölgesi kaç br²’dir?', [(str(v), v) for v in (8, 12, 18, 24)], ortak,
     'Ortak bölge 6 − 2 = 4 br ve 4 − 1 = 3 br kenarlıdır: 12 br²')

# ===== 16 bilinmeyen koordinat =====
a_ = [a for a in range(-20, 21) if ot(yy([(a, 3)])[0], 4, 0) == (-1, 3)]
assert len(a_) == 1
ekle('K(a, 3) noktası önce y eksenine göre yansıtılıyor, sonra 4 birim sağa öteleniyor. Son görüntü (−1, 3) noktasıdır.',
     '<div class="ifade">K(a, 3) → ☐ → (−1, 3)</div>', 'Buna göre a kaçtır?',
     [(m(v), v) for v in (-5, 3, 5, 9)], a_[0], 'Yansıma: (−a, 3); öteleme: −a + 4 = −1 ise a = 5.')

# ===== 17 yansıma ve öteleme: başladığı yere dönen nokta =====
donen = lambda p: ot(yx([p])[0], 0, 4) == p
ekle('Bir noktaya önce x eksenine göre yansıma, sonra 4 birim yukarı öteleme uygulanınca nokta başladığı yere dönüyor.',
     '<div class="ifade">N → yansıt → ötele → N</div>', 'N noktası aşağıdakilerden hangisi olabilir?',
     [(nk(p), donen(p)) for p in ((4, 2), (4, 4), (2, 4), (4, -2))], True,
     '(4, 2) → (4, −2) → (4, 2)', sirali=False)

# ===== 18 oyun (senaryo) =====
Ko = [(-5, 1), (-2, 1), (-5, 3)]
Mo = [(5, -3), (2, -3), (5, -1)]
g = Izgara(-6, 6, -4, 4, 23, 'eksen')
g.cok(Ko)
g.cok(Mo, SARI, A)
g.yazi(-4, 1.6, 'K', KK, 15)
g.yazi(4, -2.4, 'M', A, 15)
yol = [('7 birim sağa, 4 birim aşağı ötele', otele(otele(Ko, 7, 0), 0, -4)),
       ('y eksenine göre yansıt, 4 aşağı ötele', otele(yy(Ko), 0, -4)),
       ('x eksenine göre yansıt, 7 sağa ötele', otele(yx(Ko), 7, 0)),
       ('y eksenine, sonra x eksenine göre yansıt', yx(yy(Ko)))]
ekle('Bir bilgisayar oyununda K parçasının iki hamleyle M yuvasına yerleşmesi gerekiyor.', s_(g),
     'Hangi hamleler bunu sağlar?', [(t, ayni(v, Mo)) for t, v in yol], True,
     'y eksenine göre yansıyınca yön M ile aynı olur; 4 birim aşağı ötelemek yeter.', senaryo=True, sirali=False, sutun=1)

# ===== 19 simetri doğrusunu bulup uygulamak =====
P, P1, Bn = (1, 2), (9, 2), (7, 4)
a_ = (P[0] + P1[0]) // 2
assert dikey([P], a_) == [P1]
g = Izgara(-1, 11, -1, 5, 24, 'eksen')
g.nokta(P, 'A', KK, 0, -9, 15, 'middle')
g.nokta(P1, 'A′', A, 0, -9, 15, 'middle')
g.nokta(Bn, 'B', KK, 0, -9, 15, 'middle')
ekle('y eksenine paralel bir d doğrusuna göre A noktasının yansıması A′ noktasıdır.', s_(g),
     'Aynı doğruya göre B noktasının yansıması hangisidir?', noktalar((1, 4), (7, 0), (3, 4), (-7, 4)), dikey([Bn], a_)[0],
     'd, AA′ doğru parçasının ortasından geçer (x = 5). B(7, 4) → (3, 4).', sirali=False)

# ===== 20 dokuma (senaryo) =====
BIC = [(0, 0), (4, 0), (0, 3)]
NOK = (1, 1)
seri, nokta_ = [BIC], [NOK]
for i in range(1, 6):
    seri.append(dikey(seri[-1], 4 * i))
    nokta_.append(dikey([nokta_[-1]], 4 * i)[0])
g = Izgara(0, 13, -1, 3, 22.5, 'kare')
for i in range(3):
    g.cok(seri[i], DOLGU if i % 2 == 0 else SARI)
    if i == 0:
        g.nokta(nokta_[i], None, KOYU)
    g.yazi(4 * i + 2, -1, f'{i+1}. motif', KK, 13, dy=-2)
for i in range(1, 3):
    g.cz((4 * i, 0), (4 * i, 3), KOYU, 1.6, True)
g.yazi(1, 1, 'P', KOYU, 14, dx=10, dy=4)
g.yazi(12.55, 1.2, '…', KK, 18)
ekle('Bir dokumada her motif, bir öncekinin sağ kenarına göre yansıtılarak elde ediliyor. Her kare 1 cm’dir.', s_(g),
     '6. motifteki P noktasının görüntüsü, dokumanın sol ucundan kaç santimetre uzaktadır?',
     [(str(v), v) for v in (19, 21, 22, 23)], nokta_[5][0],
     '6. motif 20–24 cm arasındadır ve terstir: P sağ kenardan 1 cm içeride, 23 cm.', senaryo=True)

# ---------- sütun düzeni: her sütunda iki soru (kolaydan zora) ----------
SIRA = [9, 6, 5, 3, 1, 2, 4, 7, 8, 10, 12, 15, 13, 11, 19, 14, 16, 17, 20, 18]
assert sorted(SIRA) == list(range(1, 21))
SORU = [SORU[i - 1] for i in SIRA]

# ---------- denetim ----------
assert len(SORU) == 20
senaryolu = [i for i, z in enumerate(SORU, 1) if z['senaryo']]
assert 6 <= len(senaryolu) <= 7, senaryolu
anahtar = ''.join(z['harf'] for z in SORU)
assert Counter(anahtar) == Counter(A=5, B=5, C=5, D=5), (Counter(anahtar), anahtar)
assert not any(anahtar[i] == anahtar[i + 1] == anahtar[i + 2] for i in range(18)), anahtar


# ---------- sayfa ----------
def soru(n, z):
    uzun = max(len(o) for o in z['sik'])
    if z['sik'][0].startswith('<svg'):
        k = z['sutun'] or 2
    else:
        k = z['sutun'] or (1 if uzun > 22 else 2 if uzun > 6 else 4)
    return (f'<div class="soru"><span class="no">{n}</span><p>{z["metin"]}</p>{z["sekil"]}<p>{z["sor"]}</p>'
            f'<div class="siklar{" resim" if z["sik"][0].startswith("<svg") else ""}" style="grid-template-columns:repeat({k},1fr)">'
            + ''.join(f'<div class="sik"><b>{h})</b> {o}</div>' for h, o in zip('ABCD', z['sik'])) + '</div><div class="alan"></div></div>')


def sutun(i):
    return '<div class="sutun">' + soru(i + 1, SORU[i]) + soru(i + 2, SORU[i + 1]) + '</div>'


sorular = ''.join(f'<div class="sorular{" ilk" if i == 0 else ""}">{sutun(i)}{sutun(i + 2)}</div>' for i in range(0, 20, 4))
tablo = ('<table class="anahtar">' + ''.join(
    '<tr>' + ''.join(f'<th>{i + j + 1}</th>' for j in range(10)) + '</tr><tr>'
    + ''.join(f'<td>{SORU[i + j]["harf"]}</td>' for j in range(10)) + '</tr>' for i in (0, 10)) + '</table>')
cozumler = ''.join(f'<div class="cozum"><b>{i}.</b> {z["cozum"]}</div>' for i, z in enumerate(SORU, 1))

CSS = TEMALAR['lgs'] + '''
.serit{background:var(--mz1);border-left-color:var(--mavi)}
.sorular{column-count:auto;display:grid;grid-template-columns:1fr 1fr;column-gap:34px;font-size:13.5px;line-height:1.45;height:956px;break-before:page}
.sorular.ilk{height:716px;break-before:auto}
.sutun{display:flex;flex-direction:column;min-height:0;gap:14px}.sutun+.sutun{border-left:1px solid #c4e3e8;margin-left:-17px;padding-left:16px}
.soru>.no{align-self:flex-start}
.soru{margin:0;display:flex;flex-direction:column;flex:1 1 auto}
.alan{flex:1;min-height:0;margin-top:10px;border-radius:8px;background:radial-gradient(#b4d3d9 1px,transparent 1.2px) 0 0/18px 18px}
.soru p{margin:0 0 6px}
.soru>svg{display:block;flex:none;margin:6px auto 9px}
.siklar{margin-top:8px;gap:8px 6px;font-size:14.5px}
.sik{white-space:nowrap}
.resim .sik{display:flex;gap:4px;align-items:flex-start}.resim svg{display:block}
.ifade{text-align:center;font-size:19px;font-weight:700;color:var(--lacivert);background:var(--mz1);border:1px solid var(--kenar);border-radius:9px;padding:13px 6px;margin:6px 0 9px}
.anahtar{width:calc(100% - 2px)!important}.anahtar th,.anahtar td{border-color:#8fc6cf}
.cozumler{font-size:12.8px;line-height:19px}.cozum{margin-bottom:9px}
body>.serit,body>.bolum,.baslik-kutusu{margin-right:2px}
'''
H_ = ('<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8">'
      '<meta name="ust-yazi" content="8. Sınıf Matematik • Dönüşüm Geometrisi"><meta name="tema" content="lgs">'
      f'<meta name="qr" content="https://pdf.mustafaktoriyel.com/k/{PID}/">'
      f'<link rel="stylesheet" href="../sablon.css"><title>Dönüşüm Geometrisi – Yeni Nesil Test</title><style>{CSS}</style></head><body>'
      '<div class="baslik-kutusu"><img class="logo-tam" src="../logo-tam.png" alt="mustafaktoriyel"><div><h1>8. Sınıf Matematik<br>'
      'Dönüşüm Geometrisi – Yeni Nesil Test</h1><div class="alt">Öteleme&nbsp;• Yansıma&nbsp;• Koordinat sistemi&nbsp;• '
      'Ardışık dönüşümler&nbsp;• Desen ve motif</div></div></div>'
      '<div class="bilgi"><span class="a">Adı Soyadı:</span><span class="b">Sınıf:</span><span class="c">No:</span><span class="d">Süre: 30 dk</span></div>'
      '<div class="serit">Bu test <b>20 sorudan</b> oluşmaktadır. Her sorunun yalnızca bir doğru cevabı vardır. '
      'Önce <b>Dönüşüm Geometrisi Konu Özetini</b> gözden geçirmen önerilir.</div>'
      f'<div class="bolum">DÖNÜŞÜM GEOMETRİSİ <span class="t">(Sorular 1–20)</span></div>{sorular}'
      f'<div style="break-before:page"></div><div class="bolum">CEVAP ANAHTARI</div>{tablo}'
      f'<div class="bolum">KISA ÇÖZÜMLER</div><div class="cozumler">{cozumler}</div></body></html>')
with open(os.path.join(D, 'test.html'), 'w', encoding='utf-8') as f:
    f.write(H_)
print(anahtar, 'senaryolu:', senaryolu)
