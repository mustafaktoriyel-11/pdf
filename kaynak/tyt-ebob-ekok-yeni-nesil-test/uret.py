"""TYT EBOB – EKOK testi (30 soru). Kullanım: python3 uret.py  ->  test.html"""
import os, sys
from math import gcd, lcm, sqrt, cos, sin, pi
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.dont_write_bytecode = True
from ayt_test import *

T = Test('tyt-ebob-ekok-yeni-nesil-test', 'EBOB – EKOK',
         ['Kaplama ve bölme problemleri', 'Periyodik olaylar', 'Kalanlı EKOK', 'EBOB · EKOK bağıntısı'], sure=50, sinav='TYT')


def S(*v, f=str):
    """Sayısal şıklar: küçükten büyüğe."""
    return [(f(i), i) for i in sorted(v)]


def bir(s):
    s = list(s)
    assert len(s) == 1, s
    return s[0]


def saat(dk):
    return f'{dk // 60:02d}.{dk % 60:02d}'


def bolenler(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def asallar(n):
    p, r = 2, []
    while n > 1:
        if n % p == 0:
            r.append(p); n //= p
        else:
            p += 1
    return r


def usyaz(n):
    l = asallar(n)
    return ' · '.join(us(p, l.count(p)) if l.count(p) > 1 else str(p) for p in sorted(set(l)))


def carp(l):
    r = 1
    for i in l:
        r *= i
    return r


# ================= Kaplama ve bölme problemleri =================
# 1 Venn şeması
yA, ort, yB = [2, 3], [2, 5], [7]
A, B = carp(yA + ort), carp(ort + yB)
assert gcd(A, B) == carp(ort)
c = Cizim(260, 116)
c.daire(98, 60, 52, renk=MAVI, k=2)
c.daire(162, 60, 52, renk=TURUNCU, k=2)
c.yazi(36, 22, 'A', 14, MAVI)
c.yazi(224, 22, 'B', 14, TURUNCU)
for x, l in ((73, yA), (130, ort), (188, yB)):
    c.yazi(x, 65, ' · '.join(map(str, l)), 14)
oran = lcm(A, B) // gcd(A, B)
T.soru('Şemada A ve B sayılarının asal çarpanları verilmiştir; her sayı, kendi çemberindeki sayıların çarpımıdır.',
       S(21, 42, 84, 420, 840), dogru=oran, sekil=c.svg(),
       sor=f'Buna göre {kesir("EKOK(A, B)", "EBOB(A, B)")} kaçtır?',
       cozum=f'EBOB = {carp(ort)}, EKOK = {lcm(A, B)} → oran {oran}.')

# 2 öncüllü: a, b'nin katı
cift = [(k * b, b) for b in range(1, 40) for k in range(1, 30)]
dI = all(gcd(a, b) == b for a, b in cift)
dII = all(lcm(a, b) == a for a, b in cift)
dIII = all(gcd(a, b) * lcm(a, b) == a * a for a, b in cift)
k = {i for i, v in enumerate((dI, dII, dIII), 1) if v}
T.soru('a ve b pozitif tam sayılardır ve a, b’nin tam katıdır.'
       + onculler('EBOB(a, b) = b', 'EKOK(a, b) = a', 'EBOB(a, b) · EKOK(a, b) = a²')
       + 'ifadelerinden hangileri <b>her zaman</b> doğrudur?',
       [('Yalnız I', k == {1}), ('Yalnız II', k == {2}), ('I ve II', k == {1, 2}), ('II ve III', k == {2, 3}),
        ('I, II ve III', k == {1, 2, 3})], dogru=True,
       cozum='b, a’yı böldüğünden EBOB = b, EKOK = a’dır. Çarpımları a · b olur; a² değil.')

# 3 üslü tablo
eb, ek = 12, 360
a_, b_ = bir((a, b) for a in range(12) for b in range(12)
             if gcd(2**a * 3**2 * 5, 2**2 * 3**b) == eb and lcm(2**a * 3**2 * 5, 2**2 * 3**b) == ek)
T.soru('Tabloda A ve B’nin asal çarpanlarının üsleri verilmiştir.',
       S(2, 3, 4, 5, 6), dogru=a_ + b_,
       sekil=tablo(['Asal çarpan', '2', '3', '5'], ['A’daki üs', 'a', '2', '1'], ['B’deki üs', '2', 'b', '0']),
       sor=f'EBOB(A, B) = {eb} ve EKOK(A, B) = {ek} olduğuna göre a + b kaçtır?',
       cozum=f'{eb} = 2² · 3 → b = 1. {ek} = 2³ · 3² · 5 → a = 3. a + b = 4.')

# 4 hatalı çözüm
m, n = 84, 120
ebob_yanlis = 24
adim = [(f'{m} = 2² · 3 · 7', carp([2, 2, 3, 7]) == m),
        (f'{n} = 2³ · 3 · 5', carp([2, 2, 2, 3, 5]) == n),
        ('Ortak asal çarpanlar 2 ve 3’tür.', sorted(set(asallar(m)) & set(asallar(n))) == [2, 3]),
        (f'EBOB = 2³ · 3 = {ebob_yanlis}', gcd(m, n) == ebob_yanlis),
        (f'EKOK = {kesir(f"{m} · {n}", ebob_yanlis)} = {m * n // ebob_yanlis}', True)]   # 4. adımın sonucunu kullanır
ilk = next(i for i, (_, d) in enumerate(adim) if not d)
T.soru(f'Bir öğrenci {m} ile {n} sayılarının EBOB ve EKOK’unu aşağıdaki adımlarla bulmuştur.'
       + '<div class="onc">' + ''.join(f'<div><b>{i}.</b><span>{a}</span></div>' for i, (a, _) in enumerate(adim, 1))
       + '</div>Buna göre ilk hata hangi adımda yapılmıştır?',
       [(f'{i}.', i - 1 == ilk) for i in range(1, 6)], dogru=True,
       cozum=f'EBOB’da ortak asalların küçük üsleri alınır: 2² · 3 = {gcd(m, n)}. Hata 4. adımdadır.')

# 5 karo
en, boy = 240, 144
d = max(x for x in range(1, boy + 1) if en % x == 0 and boy % x == 0)
karo = (en // d) * (boy // d)
T.soru(f'{boy} cm × {en} cm boyutlarındaki dikdörtgen bir zemin, kenarı santimetre cinsinden tam sayı olan eş '
       'kare karolarla, karolar kesilmeden ve boşluk kalmadan kaplanacaktır.',
       S(8, 15, 16, 48, 60), dogru=karo, sor='Buna göre bu iş için en az kaç karo gerekir?',
       cozum=f'Karonun kenarı EBOB({en}, {boy}) = {d} cm → {en // d} · {boy // d} = {karo}.')

# 6 L biçimli zemin
W, H, cw, ch = 180, 150, 60, 60
kenar = [W, H, W - cw, ch, cw, H - ch]
d = gcd(*kenar)
alan = W * H - cw * ch
c = Cizim(290, 188)
s, x0, y0 = .95, 64, 24
P = [(0, 0), (W - cw, 0), (W - cw, ch), (W, ch), (W, H), (0, H)]
c.cokgen([(x0 + x * s, y0 + y * s) for x, y in P])
c.yazi(x0 + (W - cw) * s / 2, y0 - 8, f'{W - cw} cm')
c.yazi(x0 + (W - cw) * s + 7, y0 + ch * s / 2 + 4, f'{ch} cm', hiza='start')
c.yazi(x0 + (W - cw / 2) * s, y0 + ch * s + 17, f'{cw} cm')
c.yazi(x0 - 7, y0 + H * s / 2 + 4, f'{H} cm', hiza='end')
c.yazi(x0 + W * s / 2, y0 + H * s + 18, f'{W} cm')
T.soru('Komşu kenarları birbirine dik olan şekildeki zemin, eş kare karolarla, karolar kesilmeden ve boşluk '
       'kalmadan kaplanacaktır.', S(13, 26, 30, 52, 104), dogru=alan // d**2, sekil=c.svg(),
       sor='Karonun bir kenarı santimetre cinsinden tam sayı olduğuna göre en az kaç karo gerekir?',
       cozum=f'Kenar, bütün uzunlukları bölmeli: en çok {d} cm. Karo sayısı = ({W}·{H} − {cw}·{ch}) / {d}² = {alan // d**2}.')

# 7 şerit kesme
L = [84, 126, 210]
d = gcd(*L)
c = Cizim(300, 108)
s = 1.1
for i, (l, renk) in enumerate(zip(L, (MAVI, TURUNCU, LACIVERT))):
    c.dik(8, 10 + 32 * i, l * s, 18, renk=renk)
    c.yazi(15 + l * s, 24 + 32 * i, f'{l} cm', 12, hiza='start')
kesim = sum(l // d - 1 for l in L)
T.soru('Şekildeki üç kumaş şeridi, hiç kumaş artmayacak biçimde, eşit uzunlukta ve olabildiğince uzun parçalara '
       'kesilecektir. Her kesimde tek şerit bir kez kesilir.', S(7, 8, 9, 10, 12), dogru=kesim, sekil=c.svg(),
       sor='Buna göre toplam kaç kesim yapılır?',
       cozum=f'EBOB = {d} cm → parça sayıları 2, 3, 5; kesim sayıları 1 + 2 + 4 = {kesim}.')

# 8 üçgen bahçe
a, b, t = 84, 72, 48          # taban, sol, sağ
d = gcd(a, b, t)
px = (a * a + b * b - t * t) / (2 * a)
py = sqrt(b * b - px * px)
s = 2.4
c = Cizim(290, round(py * s + 36))
x0, y0 = 40, round(py * s + 10)
P = [(x0, y0), (x0 + a * s, y0), (x0 + px * s, y0 - py * s)]
c.cokgen(P)
for x, y in P:
    c.daire(x, y, 4, dolgu=TURUNCU, renk=TURUNCU)
c.yazi(x0 + a * s / 2, y0 + 20, f'{a} m')
c.yazi(x0 + px * s / 2 - 8, y0 - py * s / 2, f'{b} m', hiza='end')
c.yazi((P[1][0] + P[2][0]) / 2 + 10, (P[1][1] + P[2][1]) / 2, f'{t} m', hiza='start')
say = len({(i, k) for i, l in enumerate((a, b, t)) for k in range(l // d)})
T.soru('Üçgen biçimindeki bir bahçenin çevresine, her köşeye de bir fidan gelecek şekilde eşit aralıklarla fidan '
       'dikilecektir.', S(9, 12, 14, 16, 17), dogru=say, sekil=c.svg(),
       sor='Ardışık iki fidan arasındaki uzaklık metre cinsinden tam sayı olduğuna göre en az kaç fidan dikilir?',
       cozum=f'Aralık EBOB({a}, {b}, {t}) = {d} m. Kapalı çevre: ({a} + {b} + {t}) / {d} = {say}.')

# 9 lambalar
N = [0, 360, 840, 1260]
d = gcd(*N[1:])
c = Cizim(304, 66)
s = 252 / N[-1]
c.cizgi(20, 30, 20 + N[-1] * s, 30, k=2.4)
for i, v in enumerate(N):
    c.daire(20 + v * s, 30, 5, dolgu=TURUNCU, renk=TURUNCU)
    c.yazi(20 + v * s, 54, f'{v} m' if v else '0', 12)
    if 0 < i < 3:
        c.yazi(20 + v * s, 16, 'kavşak', 12, MAVI)
lamba = len(range(0, N[-1] + 1, d))
T.soru(f'{N[-1]} m uzunluğundaki düz bir yolun bir kenarına eşit aralıklarla lamba dikilecektir. Yolun başında, '
       'sonunda ve şekilde gösterilen iki kavşakta mutlaka birer lamba olacaktır.',
       S(21, 22, 23, 42, 43), dogru=lamba, sekil=c.svg(), sor='Buna göre en az kaç lamba gerekir?',
       cozum=f'Aralık EBOB(360, 840, 1260) = {d} m → {N[-1]} / {d} + 1 = {lamba}.')

# 10 kalem paketleri
top, pk = 96, 12
deger = [k for k in range(1, top) if k < top - k and gcd(k, top - k) == pk]
T.soru(f'Toplam {top} tane kırmızı ve mavi kalem, her pakette tek renk kalem ve bütün paketlerde eşit sayıda kalem '
       f'olacak biçimde hiç artmadan paketlenecektir. Bir pakete konabilecek en fazla kalem sayısı {pk}’dir.<br>'
       'Kırmızı kalemler mavi kalemlerden az olduğuna göre kırmızı kalem sayısı kaç farklı değer alabilir?',
       S(2, 3, 4, 6, 7), dogru=len(deger),
       cozum=f'12x + 12y = 96 → x + y = 8, x ile y aralarında asal, x &lt; y: (1, 7), (3, 5) → {len(deger)} değer.')

# 11 EBOB ve EKOK verilmiş
g_, l_ = 8, 240
top_ = min(a + b for a in range(g_ + 1, l_ + 1) for b in range(g_ + 1, l_ + 1) if gcd(a, b) == g_ and lcm(a, b) == l_)
T.soru(f'8’den büyük a ve b tam sayıları için EBOB(a, b) = {g_} ve EKOK(a, b) = {l_}’tır.<br>'
       'Buna göre a + b toplamı en az kaçtır?', S(64, 88, 104, 128, 248), dogru=top_,
       cozum='a = 8x, b = 8y; x · y = 30, aralarında asal ve 1’den büyük. En küçük x + y = 5 + 6 → 88.')

# 12 EBOB grafiği
kk = 18
deg = [gcd(i, kk) for i in range(1, 13)]
c = Cizim(304, 176)
x0, y0, bx, by = 30, 148, 21, 13
c.cizgi(x0, y0, x0 + 12 * bx + 6, y0, KOYU, 1.3)
c.cizgi(x0, y0, x0, 12, KOYU, 1.3)
for v in sorted(set(deg)):
    c.cizgi(x0 - 4, y0 - v * by, x0, y0 - v * by, KOYU, 1.3)
    c.yazi(x0 - 8, y0 - v * by + 4, str(v), 11, KOYU, 'end')
for i, v in enumerate(deg, 1):
    c.dik(x0 + (i - 1) * bx + 5, y0 - v * by, 13, v * by, renk=MAVI, k=1.4)
    c.yazi(x0 + (i - 1) * bx + 11.5, y0 + 16, str(i), 11, KOYU)
c.yazi(x0 + 12 * bx + 12, y0 + 16, 'n', 12, KOYU)
c.yazi(x0 + 8, 18, 'EBOB(n, k)', 12, KOYU, 'start')
T.soru('k &lt; 50 olan bir k pozitif tam sayısı için n = 1, 2, …, 12 değerlerine karşılık EBOB(n, k) değerleri '
       'aşağıdaki grafikte verilmiştir.', S(6, 9, 12, 16, 18), dogru=kk, sekil=c.svg(), sor='Buna göre k kaçtır?',
       cozum='EBOB(9, k) = 9 → k, 9’un katı; EBOB(2, k) = 2 → çift; EBOB(4, k) = 2 → 4’ün katı değil. k = 18.')
assert bir(k for k in range(1, 50) if [gcd(i, k) for i in range(1, 13)] == deg) == 18

# 13 fotoğraf panosu
fa, fb, sinir = 15, 20, 150
kare = max(x for x in range(1, sinir) if x % fa == 0 and x % fb == 0)
foto = (kare // fa) * (kare // fb)
T.soru(f'Boyutları {fa} cm × {fb} cm olan eş fotoğraflar, aynı yönde, boşluk bırakmadan ve üst üste getirmeden '
       f'yan yana ve alt alta dizilerek kare biçiminde bir pano oluşturulacaktır. Panonun bir kenarı {sinir} cm’den '
       'kısadır.<br>Buna göre panoda en fazla kaç fotoğraf kullanılabilir?',
       S(12, 24, 36, 48, 96), dogru=foto,
       cozum=f'Kenar EKOK(15, 20) = 60’ın katıdır: en çok {kare} cm → {kare // fa} · {kare // fb} = {foto}.')

# 14 artan ve eksik
kal, art, sil, eks = 75, 3, 104, 4
og = max(d for d in range(max(art, eks) + 1, 200) if (kal - art) % d == 0 and (sil + eks) % d == 0)
pay = (kal - art) // og + (sil + eks) // og
T.soru('Bir sınıfta kalemler ve silgiler öğrencilere eşit sayıda dağıtılmak isteniyor. Tablodaki sonuçlar elde '
       'ediliyor.', S(3, 4, 5, 6, 8), dogru=pay,
       sekil=tablo(['Eşya', 'Eldeki sayı', 'Dağıtım sonunda'], ['Kalem', kal, f'{art} tane artıyor'],
                   ['Silgi', sil, f'{eks} tane eksik geliyor']),
       sor='Öğrenci sayısı olabilecek en büyük değeri aldığında bir öğrenciye toplam kaç kalem ve silgi verilir?',
       cozum=f'Öğrenci sayısı EBOB({kal} − {art}, {sil} + {eks}) = {og}. Kalem 2, silgi 3 → {pay}.')

# ================= Periyodik olaylar =================
# 15 zaman çizelgesi
pa, pb, son = 6, 8, 120
c = Cizim(304, 108)
x0, s = 40, 13
for y, p, renk, ad in ((24, pa, MAVI, 'A'), (58, pb, TURUNCU, 'B')):
    c.cizgi(x0, y, x0 + 18.8 * s, y, GRI, 1.2)
    c.yazi(16, y + 5, ad, 14, renk)
    for t in range(0, 19, p):
        c.daire(x0 + t * s, y, 6, dolgu=renk, renk=renk)
for t in (0, 6, 8, 12, 16, 18):
    c.yazi(x0 + t * s, 86, str(t), 12, KOYU)
c.yazi(x0 + 9 * s, 104, 'zaman (dakika)', 11, KOYU)
kez = len([t for t in range(0, son + 1) if t % pa == 0 and t % pb == 0])
T.soru('A ve B zilleri düzenli aralıklarla çalmaktadır. Zillerin ilk 18 dakikada çaldığı anlar şekilde '
       'noktalarla gösterilmiştir.', S(6, 7, 8, 10, 15), dogru=kez, sekil=c.svg(),
       sor=f'Buna göre 0. dakika ile {son}. dakika arasında (ikisi de dâhil) iki zil kaç kez birlikte çalar?',
       cozum=f'Periyotlar 6 ve 8, EKOK = 24: 0, 24, 48, 72, 96, 120 → {kez} kez.')

# 16 farklı başlangıç
A0, PA, B0, PB = 420, 12, 423, 15
ortak = min(set(range(A0, 1440, PA)) & set(range(B0, 1440, PB)))
T.soru('Bir duraktan kalkan iki hattın ilk üç kalkış saati tabloda verilmiştir. Her hat gün boyunca aynı aralıkla '
       'sefer yapmaktadır.', [(saat(v), v) for v in (444, 456, 468, 480, 528)], dogru=ortak,
       sekil=tablo(['A hattı'] + [saat(A0 + PA * i) for i in range(3)], ['B hattı'] + [saat(B0 + PB * i) for i in range(3)]),
       sor='Buna göre iki hattın araçları ilk kez saat kaçta aynı anda kalkar?',
       cozum=f'A: 07.00, 07.12, 07.24, 07.36, 07.48; B: 07.03, 07.18, 07.33, 07.48 → ilk ortak saat {saat(ortak)}.')

# 17 nöbet günü
per = [6, 8, 9]
GUN = ['Pazartesi', 'Salı', 'Çarşamba', 'Perşembe', 'Cuma', 'Cumartesi', 'Pazar']
ilk_ = next(t for t in range(1, 1000) if all(t % p == 0 for p in per))
gun = GUN[(GUN.index('Salı') + ilk_) % 7]
T.soru('Bir hastanede üç hemşire sırasıyla 6, 8 ve 9 günde bir nöbet tutmaktadır. Üçü ilk kez bir salı günü '
       'birlikte nöbet tutmuştur.<br>Buna göre üçü bir sonraki birlikte nöbetlerini hangi gün tutar?',
       [(g, g == gun) for g in ('Salı', 'Çarşamba', 'Perşembe', 'Cuma', 'Cumartesi')], dogru=True,
       cozum=f'EKOK(6, 8, 9) = {ilk_} gün; 72 = 7 · 10 + 2 → salıdan 2 gün sonra: {gun}.')

# 18 dişliler
za, zb = 24, 40
m_ = 3.2
ra, rb = m_ * za / 2, m_ * zb / 2


def disli(c, cx, cy, z, r, faz, dolgu):
    p = []
    for i in range(z):
        for u, rr in ((-.32, r - 3.2), (-.14, r + 3.2), (.14, r + 3.2), (.32, r - 3.2)):
            a = faz + 2 * pi * (i + u) / z
            p.append((round(cx + rr * cos(a), 2), round(cy + rr * sin(a), 2)))
    c.cokgen(p, dolgu=dolgu, k=1.3)


c = Cizim(260, 140)
cy, xa = 70, 50
xb = xa + ra + rb
disli(c, xa, cy, za, ra, 0, DOLGU)
disli(c, xb, cy, zb, rb, pi + pi / zb, ACIK)
c.daire(xa + ra - 7, cy, 3.5, dolgu=TURUNCU, renk=TURUNCU)
c.daire(xb - rb + 7, cy, 3.5, dolgu=TURUNCU, renk=TURUNCU)
for x, ad, z in ((xa - 5, 'A', za), (xb + 4, 'B', zb)):
    c.yazi(x, cy - 4, ad, 14)
    c.yazi(x, cy + 14, f'{z} diş', 12)
tur = lcm(za, zb) // za
T.soru('Şekildeki A ve B dişli çarkları birbirini döndürmektedir. Başlangıçta turuncu noktayla işaretli dişler '
       'temas noktasındadır.', S(5, 6, 8, 10, 15), dogru=tur, sekil=c.svg(),
       sor='İşaretli dişler aynı konumda ilk kez yeniden buluştuğunda A çarkı kaç tur dönmüş olur?',
       cozum=f'EKOK(24, 40) = 120 diş geçer → A çarkı 120 / 24 = {tur} tur döner.')

# 19 koşucular
sure = [60, 75, 90]
bul = lcm(*sure)
fark = bul // min(sure) - bul // max(sure)
T.soru('Üç koşucu dairesel bir pistte aynı noktadan, aynı anda ve aynı yönde koşmaya başlıyor. Her koşucunun bir '
       'turu tamamlama süresi tabloda verilmiştir ve hızları değişmemektedir.', S(5, 6, 10, 15, 30), dogru=fark,
       sekil=tablo(['Koşucu', 'Ada', 'Bora', 'Cem'], ['1 tur (saniye)'] + sure),
       sor='Üçü başlangıç noktasında ilk kez yeniden buluştuğunda Ada, Cem’den kaç tur fazla atmış olur?',
       cozum=f'EKOK(60, 75, 90) = {bul} sn. Ada 15, Cem 10 tur → fark {fark}.')

# 20 periyot öncülleri
ab = [(a, b) for a in range(1, 40) for b in range(1, 40)]


def ilkb(a, b):
    return next(t for t in range(1, 10**5) if t % a == 0 and t % b == 0)


dI = all(ilkb(a, b) == a * b for a, b in ab if gcd(a, b) == 1)
dII = all(ilkb(2 * a, 2 * b) == 4 * ilkb(a, b) for a, b in ab)
dIII = all(ilkb(a, b) == a for a, b in ab if a % b == 0)
k = {i for i, v in enumerate((dI, dII, dIII), 1) if v}
T.soru('İki lamba sırasıyla a ve b saniyede bir yanıp sönerek ışık vermekte (a, b pozitif tam sayı) ve şu anda '
       'birlikte ışık vermiştir.'
       + onculler('a ile b aralarında asal ise ilk kez a · b saniye sonra yeniden birlikte ışık verirler.',
                  'a ve b’nin ikisi de 2 katına çıkarılırsa birlikte ışık verme aralığı 4 katına çıkar.',
                  'a, b’nin tam katı ise birlikte ışık verme aralığı a saniyedir.')
       + 'ifadelerinden hangileri doğrudur?',
       [('Yalnız I', k == {1}), ('Yalnız III', k == {3}), ('I ve II', k == {1, 2}), ('I ve III', k == {1, 3}),
        ('I, II ve III', k == {1, 2, 3})], dogru=True,
       cozum='II yanlıştır: EKOK(2a, 2b) = 2 · EKOK(a, b). I ve III doğrudur.')

# 21 bilinmeyen periyot
pA, ortk, ust = 18, 90, 50
xs = [x for x in range(1, ust) if lcm(pA, x) == ortk]
T.soru(f'Bir A uyarısı {pA} dakikada bir, B uyarısı ise x dakikada bir çalmaktadır. Birlikte çaldıktan sonra ilk '
       f'kez {ortk} dakika sonra yeniden birlikte çalıyorlar.<br>x, {ust}’den küçük pozitif bir tam sayı olduğuna '
       'göre x kaç farklı değer alabilir?', S(1, 2, 3, 4, 5), dogru=len(xs),
       cozum=f'EKOK(18, x) = 90 → x = {", ".join(map(str, xs))} → {len(xs)} değer.')

# 22 birim dönüşümü
z1, z2, bas_ = 40, 60 + 10, 8 * 60
son_ = bas_ + lcm(z1, z2)
T.soru('Bir okuldaki iki zilden biri 40 dakikada bir, diğeri 1 saat 10 dakikada bir çalmaktadır. İki zil saat '
       '08.00’de birlikte çalmıştır.<br>Buna göre iki zil bir sonraki sefer saat kaçta birlikte çalar?',
       [(saat(v), v) for v in (590, 640, 710, 760, 840)], dogru=son_,
       cozum=f'EKOK(40, 70) = {lcm(z1, z2)} dk = 4 saat 40 dk → {saat(son_)}.')

# ================= Kalanlı EKOK =================
# 23
kit = bir(n for n in range(201, 300) if all(n % b == 4 for b in (6, 8, 10)))
T.soru('Bir kütüphanedeki kitaplar 6’şarlı, 8’erli veya 10’arlı paketlendiğinde her seferinde 4 kitap artıyor.<br>'
       'Kitap sayısı 200 ile 300 arasında olduğuna göre kütüphanede kaç kitap vardır?',
       S(204, 236, 240, 244, 284), dogru=kit,
       cozum=f'n − 4, EKOK(6, 8, 10) = 120’nin katıdır: n = {kit}.')

# 24 eksik sabit
bk = [(5, 2), (6, 3), (8, 5)]
og = next(n for n in range(100, 1000) if all(n % b == r for b, r in bk))
T.soru('Bir grup öğrenci üç farklı biçimde sıraya diziliyor. Her dizilişte sıraya giremeyip artan öğrenci sayısı '
       'tabloda verilmiştir.', S(107, 117, 123, 237, 243), dogru=og,
       sekil=tablo(['Sıradaki kişi', '5', '6', '8'], ['Artan öğrenci', '2', '3', '5']),
       sor='Öğrenci sayısı üç basamaklı olduğuna göre en az kaçtır?',
       cozum=f'Her durumda 3 öğrenci daha gelse artan olmaz: n + 3 = 120k → en küçük n = {og}.')

# 25 her zaman doğru
kume = [n for n in range(1, 2000) if n % 4 == 1 and n % 6 == 1]
onerme = [('n − 1 sayısı 24’ün katıdır.', lambda n: (n - 1) % 24 == 0),
          ('n − 1 sayısı 12’nin katıdır.', lambda n: (n - 1) % 12 == 0),
          ('n sayısının 10’a bölümünden kalan 1’dir.', lambda n: n % 10 == 1),
          ('n sayısının 8’e bölümünden kalan 1’dir.', lambda n: n % 8 == 1),
          ('n bir asal sayıdır.', lambda n: n > 1 and len(bolenler(n)) == 2)]
T.soru('n doğal sayısının 4’e bölümünden de 6’ya bölümünden de kalan 1’dir.<br>'
       'Buna göre aşağıdakilerden hangisi <b>her zaman</b> doğrudur?',
       [(t, all(f(n) for n in kume)) for t, f in onerme], dogru=True,
       cozum='n − 1 hem 4’ün hem 6’nın katı, yani EKOK(4, 6) = 12’nin katıdır.')

# 26 sayı doğrusu
bas0, a1, a2 = 3, 9, 12
c = Cizim(304, 112)
x0, s = 14, 8.6
X = lambda t: round(x0 + t * s, 2)
c.cizgi(X(0), 70, X(32.5), 70, KOYU, 1.3)
for adim_, yuk, renk in ((a1, 34, MAVI), (a2, 58, TURUNCU)):
    for t in range(bas0, 32 - adim_ + 1, adim_):
        c.yol(f'M{X(t)} 70Q{X(t + adim_ / 2)} {70 - 2 * yuk * .8:g} {X(t + adim_)} 70', renk=renk, k=2)
ciz = sorted(set(range(bas0, 33, a1)) | set(range(bas0, 33, a2)))
for t in [0] + ciz:
    c.cizgi(X(t), 66, X(t), 74, KOYU, 1.3)
    c.yazi(X(t), 92, str(t), 12, KOYU)
hedef = next(t for t in range(101, 500) if (t - bas0) % a1 == 0 and (t - bas0) % a2 == 0)
T.soru(f'Sayı doğrusunda {bas0} noktasından başlayan iki kurbağadan biri her sıçrayışta {a1} birim (mavi), diğeri '
       f'{a2} birim (turuncu) sağa sıçramaktadır. İlk sıçrayışlar şekilde gösterilmiştir.',
       S(105, 108, 111, 120, 147), dogru=hedef, sekil=c.svg(),
       sor='Buna göre iki kurbağanın da üzerine bastığı, 100’den büyük en küçük sayı kaçtır?',
       cozum=f'Ortak noktalar 3 + 36k biçimindedir: 3, 39, 75, {hedef}.')

# 27 toplam
ns = [n for n in range(201, 300) if n % 6 == 5 and n % 8 == 7 and n % 9 == 8]
T.soru('200 ile 300 arasındaki bir n doğal sayısının 6’ya bölümünden kalan 5, 8’e bölümünden kalan 7, 9’a '
       'bölümünden kalan 8’dir.<br>Buna göre n’nin alabileceği değerlerin toplamı kaçtır?',
       S(215, 287, 431, 502, 504), dogru=sum(ns),
       cozum=f'n + 1 = 72k → n = {ns[0]} veya {ns[1]}; toplam {sum(ns)}.')

# 28 en büyük üç basamaklı
nb = max(n for n in range(100, 1000) if n % 9 == 4 and n % 15 == 4)
rt = sum(map(int, str(nb)))
T.soru('9’a ve 15’e bölündüğünde 4 kalanını veren üç basamaklı en büyük doğal sayının rakamları toplamı kaçtır?',
       S(13, 18, 19, 20, 22), dogru=rt,
       cozum=f'n − 4, EKOK(9, 15) = 45’in katıdır: en büyük n = {nb} → {rt}.')

# 29 Venn
kes = [n for n in range(1, 101) if n % 6 == 1 and n % 8 == 1]
c = Cizim(304, 176)
c.daire(110, 104, 66, renk=MAVI, k=2)
c.daire(194, 104, 66, renk=TURUNCU, k=2)
c.yazi(78, 16, '6 ile bölümünde', 12, MAVI)
c.yazi(78, 31, 'kalan 1', 12, MAVI)
c.yazi(226, 16, '8 ile bölümünde', 12, TURUNCU)
c.yazi(226, 31, 'kalan 1', 12, TURUNCU)
c.yazi(152, 110, '?', 17)
T.soru('1’den 100’e kadar (1 ve 100 dâhil) olan doğal sayılardan, verilen koşulu sağlayanlar şemadaki iki kümeye '
       'yerleştiriliyor.', S(1, 2, 3, 4, 5), dogru=len(kes), sekil=c.svg(),
       sor='Buna göre kesişim bölgesinde (?) kaç sayı bulunur?',
       cozum=f'n = 24k + 1: {", ".join(map(str, kes))} → {len(kes)} sayı.')

# 30 boş koltuk
sal = bir(n for n in range(101, 140) if -n % 8 == 5 and -n % 10 == 5)
T.soru('Bir gruptaki öğrenciler salonda 8’erli sıralara oturtulduğunda son sırada 5 koltuk boş kalıyor. 10’arlı '
       'sıralara oturtulduğunda da son sırada 5 koltuk boş kalıyor.<br>Öğrenci sayısı 100 ile 140 arasında olduğuna '
       'göre kaçtır?', S(115, 120, 125, 130, 135), dogru=sal,
       cozum=f'n + 5, EKOK(8, 10) = 40’ın katıdır: n + 5 = 120 → n = {sal}.')

# saat şıkları (16, 22) tek satıra tam sığsın
_html = T.html
T.html = lambda: _html().replace('</style>', '.siklar{column-gap:4px}</style>', 1)
T.yaz(D)
