"""TYT Temel Kavramlar 2 testi (30 soru). Kullanım: python3 uret.py  ->  test.html"""
import os, sys
from math import gcd, factorial as F, isqrt, prod
from itertools import permutations, product
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.dont_write_bytecode = True
from ayt_test import *

T = Test('tyt-temel-kavramlar-2-yeni-nesil-test', 'Temel Kavramlar 2',
         ['Asal sayılar', 'Aralarında asal sayılar', 'Faktöriyel', 'Sondaki sıfırlar',
          'Basamak sayısı', 'En büyük–en küçük değer problemleri'], sure=50, sinav='TYT')


def S(*v):
    """Sayısal şıklar: küçükten büyüğe."""
    return [(str(i).replace('-', '−'), i) for i in sorted(v)]


def asal(n):
    return n > 1 and all(n % k for k in range(2, isqrt(n) + 1))


def sifir(n):
    s = str(n)
    return len(s) - len(s.rstrip('0'))


def onc_sik(dogru_kume, *kumeler):
    R = {1: 'I', 2: 'II', 3: 'III'}
    def ad(k):
        a = [R[i] for i in sorted(k)]
        if len(a) == 1:
            return 'Yalnız ' + a[0]
        return ', '.join(a[:-1]) + ' ve ' + a[-1]
    return [(ad(k), set(k) == dogru_kume) for k in kumeler]


def kutular(icerik, g=46, ara=14):
    """Yan yana kutular (metin listesi)."""
    w = len(icerik) * g + (len(icerik) - 1) * ara + 4
    c = Cizim(w, 46)
    for i, m in enumerate(icerik):
        x = 2 + i * (g + ara)
        c.dik(x, 2, g, 42, '#fff' if m == '?' else DOLGU, LACIVERT, 1.6, 5)
        c.yazi(x + g / 2, 29, m, 16)
    return c.svg()


# ---------------- Asal sayılar ----------------
# 1
harfler = 'KLMNPRST'
sayilar = [39, 41, 51, 57, 61, 87, 91, 97]
T.soru('Aşağıdaki tabloda sekiz doğal sayı harflerle gösterilmiştir.', S(2, 3, 4, 5, 6),
       dogru=sum(map(asal, sayilar)),
       sekil=tablo(['Harf', *harfler[:4]], ['Sayı', *sayilar[:4]]) + '<div style="height:5px"></div>'
       + tablo(['Harf', *harfler[4:]], ['Sayı', *sayilar[4:]]),
       sor='Buna göre bu sayılardan kaç tanesi asaldır?',
       cozum='Asal olanlar 41, 61 ve 97’dir. 39, 51, 57, 87 sayıları 3 ile; 91 sayısı 7 ile bölünür.')

# 2
top = 15
(c2,) = {a * b for a in range(2, top) for b in range(2, top) if a + b == top and asal(a) and asal(b)}
T.soru(f'a ve b asal sayılar olmak üzere a + b = {top} olduğuna göre a · b çarpımı kaçtır?',
       S(14, 15, 22, 24, 26), dogru=c2,
       cozum='Toplam tek olduğundan sayılardan biri 2’dir: 2 + 13 = 15 → 2 · 13 = 26.')

# 3
A, B = 22, 38
c = Cizim(304, 62)
X = lambda v: 14 + (v - 20) * 13.6
c.cizgi(4, 32, 300, 32, '#222', 1.3)
for v in range(20, 41):
    c.cizgi(X(v), 28, X(v), 36, '#222', 1.1)
    if v % 2 == 0:
        c.yazi(X(v), 52, v, 11, '#222')
for v, ad in ((A, 'A'), (B, 'B')):
    c.daire(X(v), 32, 4.5, MAVI, MAVI)
    c.yazi(X(v), 18, ad, 14, MAVI)
asallar = [n for n in range(A + 1, B) if asal(n)]
T.soru('Aşağıdaki sayı doğrusu eş aralıklara bölünmüş, üzerinde A ve B noktaları işaretlenmiştir.',
       S(83, 89, 120, 147, 153), dogru=sum(asallar), sekil=c.svg(),
       sor='Buna göre A ile B arasında kalan asal sayıların toplamı kaçtır?',
       cozum=f'A = {A}, B = {B}; aradaki asallar ' + ', '.join(map(str, asallar)) + f' → toplam {sum(asallar)}.')

# 4
P = [n for n in range(2, 400) if asal(n)]
bolen_say = lambda n: sum(n % k == 0 for k in range(1, n + 1))
d4 = {i for i, v in ((1, all((p + q) % 2 == 0 for p in P[1:40] for q in P[1:40])),
                     (2, not any(asal(n) and asal(n + 1) for n in range(1, 500))),
                     (3, all(bolen_say(p * q) == 4 for p in P[:15] for q in P[:15] if p != q))) if v}
T.soru('Asal sayılarla ilgili aşağıdaki ifadeler veriliyor.'
       + onculler('2’den büyük iki asal sayının toplamı çift sayıdır.',
                  'Ardışık iki doğal sayının ikisi birden asal olamaz.',
                  'İki farklı asal sayının çarpımının tam 4 pozitif böleni vardır.')
       + 'Bu ifadelerden hangileri <b>her zaman</b> doğrudur?',
       onc_sik(d4, {1}, {3}, {1, 2}, {1, 3}, {1, 2, 3}), dogru=True,
       cozum='II yanlıştır: 2 ve 3 ardışık asallardır. İki tek sayının toplamı çifttir; p · q’nun bölenleri 1, p, q, pq’dur.')

# 5
k5, k5b, t5 = 2, 3, 31
c5 = [(x, y) for x in range(2, t5) for y in range(2, t5) if asal(x) and asal(y) and k5 * x + k5b * y == t5]
T.soru(f'x ve y asal sayılar olmak üzere<div class="mb">{k5}x + {k5b}y = {t5}</div>'
       'eşitliğini sağlayan kaç farklı (x, y) sıralı ikilisi vardır?', S(1, 2, 3, 4, 5), dogru=len(c5),
       cozum='y yerine asallar denenir: ' + ', '.join(f'({x}, {y})' for x, y in sorted(c5)) + ' → 2 ikili.')

# 6
f1, f2, sinir = 2, 6, 20
c6 = [x for x in range(1, sinir) if asal(x) and asal(x + f1) and asal(x + f2)]
T.soru(f'Yaşı {sinir}’den küçük olan Ali’nin bugünkü yaşı, {f1} yıl sonraki yaşı ve {f2} yıl sonraki yaşı '
       'birer asal sayıdır.<br>Buna göre Ali’nin bugünkü yaşı kaç farklı değer alabilir?',
       S(1, 2, 3, 4, 5), dogru=len(c6),
       cozum='x, x + 2, x + 6 asal olmalı: x = ' + ', '.join(map(str, c6)) + ' → 3 değer.')

# ---------------- Aralarında asal ----------------
# 7
n7 = 60
c7 = [(a, n7 // a) for a in range(1, n7 + 1) if n7 % a == 0 and a < n7 // a and gcd(a, n7 // a) == 1]
T.soru(f'a ve b aralarında asal pozitif tam sayılar, a &lt; b ve a · b = {n7}’tır.<br>'
       'Buna göre kaç farklı (a, b) sıralı ikilisi vardır?', S(4, 5, 6, 8, 12), dogru=len(c7),
       cozum=', '.join(f'({a}, {b})' for a, b in c7) + ' → 4 ikili. (2, 30) ve (6, 10) aralarında asal değildir.')

# 8
sol, sag, ust = 14, 15, 20
c8 = [n for n in range(1, ust + 1) if gcd(n, sol) == 1 and gcd(n, sag) == 1]
T.soru(f'Aşağıdaki ortadaki kutuya 1’den {ust}’ye kadar olan doğal sayılardan biri yazılacaktır. '
       'Yan yana duran her iki sayının aralarında asal olması isteniyor.', S(2, 3, 4, 5, 6), dogru=len(c8),
       sekil=kutular([sol, '?', sag]), sor='Buna göre ortadaki kutuya kaç farklı sayı yazılabilir?',
       cozum='Sayı 2, 3, 5, 7 ile bölünmemeli: ' + ', '.join(map(str, c8)) + ' → 5 sayı.')

# 9
d9 = {i for i, v in ((1, all(asal(a) or asal(b) for a in range(2, 80) for b in range(2, 80) if gcd(a, b) == 1)),
                     (2, all(gcd(n, n + 1) == 1 for n in range(1, 2000))),
                     (3, all(gcd(p, q) == 1 for p in P for q in P if p != q))) if v}
T.soru('Aralarında asal sayılarla ilgili aşağıdaki ifadeler veriliyor.'
       + onculler('1’den büyük, aralarında asal iki sayıdan en az biri asaldır.',
                  'Ardışık iki pozitif tam sayı aralarında asaldır.', 'İki farklı asal sayı aralarında asaldır.')
       + 'Bu ifadelerden hangileri <b>her zaman</b> doğrudur?',
       onc_sik(d9, {2}, {3}, {1, 2}, {1, 3}, {2, 3}), dogru=True,
       cozum='I yanlıştır: 8 ve 9 asal değildir ama aralarında asaldır. II ve III doğrudur.')

# 10
m = 18
c = Cizim(304, 58)
X = lambda k: 14 + k * 276 / m
c.cizgi(4, 20, 300, 20, '#222', 1.3)
for k in range(m + 1):
    c.cizgi(X(k), 15, X(k), 25, '#222', 1.1)
    if 0 < k < m:
        c.daire(X(k), 20, 3.2, MAVI, MAVI)
c.yazi(X(0), 46, '0', 13, '#222')
c.yazi(X(m), 46, '1', 13, '#222')
c10 = [k for k in range(1, m) if gcd(k, m) == 1]
T.soru(f'0 ile 1 arası {m} eş parçaya bölünmüş ve aradaki her bölme noktası {kesir("k", m)} kesri ile eşlenmiştir.',
       S(4, 6, 8, 9, 12), dogru=len(c10), sekil=c.svg(),
       sor='Buna göre bu kesirlerden kaç tanesi sadeleştirilemez?',
       cozum=f'k ile {m} aralarında asal olmalı: k = ' + ', '.join(map(str, c10)) + ' → 6 tane.')

# 11
p, q = 20, 28
(c11,) = [(x, y) for x in range(-1, 100) for y in range(2, 100)
          if x + 2 > 0 and gcd(x + 2, y - 1) == 1 and (x + 2) * q == (y - 1) * p]
T.soru(f'x + 2 ve y − 1 aralarında asal pozitif tam sayılardır.<div class="mb">{kesir("x + 2", "y − 1")} = '
       f'{kesir(p, q)}</div>olduğuna göre x + y toplamı kaçtır?', S(11, 12, 13, 35, 47), dogru=sum(c11),
       cozum='20/28 = 5/7 → x + 2 = 5, y − 1 = 7 → x = 3, y = 8 → 11.')

# ---------------- Faktöriyel ----------------
# 12
cikis = 56
(n12,) = [n for n in range(1, 40) if F(n + 1) // F(n - 1) == cikis]
c = Cizim(304, 52)
c.dik(4, 10, 40, 32, '#fff', LACIVERT, 1.6, 5); c.yazi(24, 31, 'n', 15)
c.dik(88, 4, 128, 44, DOLGU, LACIVERT, 1.6, 7)
c.yazi(152, 20, '(n + 1)!', 13); c.cizgi(112, 26, 192, 26, LACIVERT, 1.4); c.yazi(152, 42, '(n − 1)!', 13)
c.dik(260, 10, 40, 32, '#fff', LACIVERT, 1.6, 5); c.yazi(280, 31, cikis, 15)
for a, b in ((48, 84), (220, 256)):
    c.cizgi(a, 26, b - 6, 26, TURUNCU, 2)
    c.yol(f'M{b} 26l-9-5v10z', TURUNCU, TURUNCU, 1)
T.soru('Aşağıdaki işlem makinesi, girilen n doğal sayısı için ortadaki kesrin değerini vermektedir.',
       S(5, 6, 7, 8, 9), dogru=n12, sekil=c.svg(), sor=f'Çıkan sayı {cikis} olduğuna göre n kaçtır?',
       cozum='(n + 1) · n = 56 = 8 · 7 → n = 7.')

# 13
s13 = sum(F(k) for k in range(1, 11))
T.soru('1! + 2! + 3! + … + 10! toplamının birler basamağındaki rakam kaçtır?', S(0, 1, 3, 7, 9), dogru=s13 % 10,
       cozum='5! ve sonrası 0 ile biter: 1 + 2 + 6 + 24 = 33 → 3.')

# 14
deger = [(F(8) - F(6)) / F(6),                          # verilen ifade
         (8 * 7 * F(6) - F(6)) / F(6),                  # 1. adım
         (F(6) * (8 * 7)) / F(6),                       # 2. adım
         (56 * F(6)) / F(6),                            # 3. adım
         56 * 1,                                        # 4. adım
         56]                                            # 5. adım
ilk = next(i for i in range(1, 6) if deger[i] != deger[i - 1])
T.soru(f'Bir öğrenci {kesir("8! − 6!", "6!")} işlemini aşağıdaki adımlarla yapıp yanlış sonuç bulmuştur.',
       [(f'{i}. adım', i == ilk) for i in range(1, 6)], dogru=True,
       sekil=tablo(['1. adım', kesir('8 · 7 · 6! − 6!', '6!')], ['2. adım', kesir('6! · (8 · 7)', '6!')],
                   ['3. adım', kesir('56 · 6!', '6!')], ['4. adım', '56 · 1'], ['5. adım', '56']),
       sor='Buna göre öğrenci ilk hatayı hangi adımda yapmıştır?',
       cozum='2. adımda 6! parantezine alınınca 6! · (8 · 7 − 1) olmalıdır; doğru sonuç 55’tir.')

# 15
m15 = 98
n15 = next(n for n in range(1, 100) if F(n) % m15 == 0)
T.soru(f'n! sayısı {m15} ile tam bölünebildiğine göre n doğal sayısı en az kaçtır?',
       S(7, 8, 9, 12, 14), dogru=n15, cozum='98 = 2 · 7². İki tane 7 çarpanı için 7 ve 14 gerekir → n = 14.')

# 16
A16 = F(9) + F(10)
d16 = {i for i, k in ((1, 11), (2, 121), (3, 81)) if A16 % k == 0}
T.soru('A = 9! + 10! sayısı için aşağıdaki ifadeler veriliyor.'
       + onculler('A, 11 ile tam bölünür.', 'A, 121 ile tam bölünür.', 'A, 81 ile tam bölünür.')
       + 'Bu ifadelerden hangileri doğrudur?',
       onc_sik(d16, {1}, {3}, {1, 3}, {1, 2}, {1, 2, 3}), dogru=True,
       cozum='A = 9! · (1 + 10) = 9! · 11. 9! içinde 3⁴ = 81 vardır, 11 yoktur; 121’e bölünmez.')

# ---------------- Sondaki sıfırlar ----------------
# 17
son = 19
g = Graf(0, 20, 0, 4, 12.8, 27, pay=20)
for v in (5, 10, 15, son):
    g.isaret_x(v)
for v in (1, 2, 3):
    g.isaret_y(v)
    g.cizgi_px(g.X(0), g.Y(v), g.X(son), g.Y(v), '#c9cfe6', 1, True)
for n in range(1, son + 1):
    g.nokta(n, sifir(F(n)))
sv = g.svg().replace('>x</text>', '>n</text>').replace('>y</text>', '>sıfır sayısı</text>', 1)
sv = sv.replace(f'x="{g.X(0) + 11}" y="{g.Y(4) - 8 + 3}" text-anchor="middle"',
                f'x="{g.X(0) + 9}" y="{g.Y(4) - 8 + 3}" text-anchor="start"')
dort = [n for n in range(1, 100) if sifir(F(n)) == 4]
T.soru(f'Aşağıdaki grafik, 1’den {son}’a kadar olan n doğal sayıları için n! sayısının sonundaki sıfır sayısını '
       'göstermektedir.', S(39, 41, 43, 44, 49), dogru=min(dort) + max(dort), sekil=sv,
       sor='Grafikteki düzen sürdürüldüğünde, sonunda tam 4 sıfır bulunan n! için n’nin en küçük ve en büyük '
       'değerlerinin toplamı kaç olur?',
       cozum='Her 5’in katında sıfır sayısı artar: 4 sıfır n = 20, …, 24 için olur → 20 + 24 = 44.')

# 18
n18 = max(n for n in range(60) if F(40) % 10**n == 0)
T.soru('40! sayısı 10<sup>n</sup> ile tam bölünebildiğine göre n doğal sayısı en çok kaçtır?',
       S(8, 9, 10, 12, 16), dogru=n18, cozum='40’ı 5’e bölerek: 8 + 1 = 9.')

# 19
s19 = str(F(35) - 1)
T.soru('35! − 1 sayısının sonunda kaç tane 9 rakamı vardır?', S(5, 6, 7, 8, 9),
       dogru=len(s19) - len(s19.rstrip('9')),
       cozum='35!’in sonunda 7 + 1 = 8 sıfır vardır; 1 çıkarılınca bu 8 sıfır 9 olur.')

# 20
c20 = max(sifir(F(20) * 5**n) for n in range(60))
T.soru('n bir doğal sayı olmak üzere 20! · 5<sup>n</sup> sayısının sonunda en çok kaç sıfır bulunabilir?',
       S(4, 8, 14, 18, 22), dogru=c20,
       cozum='20! içinde 18 tane 2 çarpanı vardır. 5’ler artırılsa da sıfır sayısı 2’lerin sayısını (18) geçemez.')

# ---------------- Basamak sayısı ----------------
# 21
buyuk21, kucuk21 = 7, 4
fark21 = 10**(buyuk21 - 1) - (10**kucuk21 - 1)
T.soru('En küçük yedi basamaklı doğal sayıdan en büyük dört basamaklı doğal sayı çıkarılıyor.<br>'
       'Buna göre elde edilen sayının rakamları toplamı kaçtır?', S(9, 18, 19, 27, 28),
       dogru=sum(map(int, str(fark21))),
       cozum='1 000 000 − 9999 = 990 001 → 9 + 9 + 1 = 19.')

# 22
us5 = 9
hane = 10
n22 = sum(1 for n in range(0, 40) if len(str(2**n * 5**us5)) == hane)
T.soru(f'n bir doğal sayı olmak üzere, 2<sup>n</sup> · 5<sup>{us5}</sup> sayısı {hane} basamaklıdır.<br>'
       'Buna göre n kaç farklı değer alabilir?', S(4, 5, 6, 7, 9), dogru=n22,
       cozum='n = 9, 10, 11, 12 için sayı 10<sup>9</sup>, 2·10<sup>9</sup>, 4·10<sup>9</sup>, 8·10<sup>9</sup> olur (10 basamak). n = 8 için 9, n = 13 için 11 basamaklıdır: 4 değer.')

# 23
s23 = str(8**4 * 25**5)
T.soru('A = 8<sup>4</sup> · 25<sup>5</sup> sayısının basamak sayısı ile rakamları toplamının toplamı kaçtır?',
       S(11, 12, 14, 15, 16), dogru=len(s23) + sum(map(int, s23)),
       cozum='A = 2¹² · 5¹⁰ = 4 · 10¹⁰: 11 basamak, rakamları toplamı 4 → 15.')

# 24
bas = {len(str(a * b)) for a in (100, 999) for b in (1000, 9999)}
T.soru('A üç basamaklı, B dört basamaklı birer doğal sayıdır.<br>'
       'Buna göre A · B çarpımının basamak sayısının alabileceği değerlerin toplamı kaçtır?',
       S(6, 7, 11, 12, 13), dogru=sum(range(min(bas), max(bas) + 1)),
       cozum='En küçük: 100 · 1000 (6 basamak), en büyük: 999 · 9999 (7 basamak) → 13.')

# ---------------- En büyük – en küçük ----------------
# 25
kart = [2, 5, 7, 8]
fark = min(abs(10*a + b - 10*c_ - d) for a, b, c_, d in permutations(kart))
T.soru('Aşağıdaki dört kartın her biri birer kez kullanılarak iki basamaklı iki sayı oluşturuluyor.',
       S(7, 13, 17, 23, 33), dogru=fark, sekil=kutular(kart, 40, 16),
       sor='Buna göre bu iki sayının pozitif farkı en az kaçtır?',
       cozum='Onlar basamakları yakın seçilir: 82 − 75 = 7.')

# 26
gunler = ['Pzt', 'Sal', 'Çar', 'Per', 'Cum']
bilinen = {0: 12, 2: 18}
toplam_s = 80
en = 0
for a in range(13, 80):
    for b in range(13, 80):
        e = toplam_s - sum(bilinen.values()) - a - b
        v = [12, a, 18, b, e]
        if e > 12 and len(set(v)) == 5:
            en = max(en, a, b, e)
c = Cizim(304, 150)
c.cizgi(14, 126, 298, 126, '#222', 1.3)
for i, gun in enumerate(gunler):
    x = 26 + i * 55
    if i in bilinen:
        h = bilinen[i] * 5
        c.dik(x, 126 - h, 34, h)
        c.yazi(x + 17, 119 - h, bilinen[i], 13)
    else:
        c.yazi(x + 17, 114, '?', 18, TURUNCU)
    c.yazi(x + 17, 144, gun, 12, '#222')
T.soru(f'Bir öğrencinin beş günde okuduğu sayfa sayılarının bir kısmı grafikte verilmiştir. Beş günde toplam '
       f'{toplam_s} sayfa okunmuş, her gün farklı sayıda sayfa okunmuş ve en az sayfa pazartesi günü okunmuştur.', S(23, 24, 25, 26, 48),
       dogru=en, sekil=c.svg(), sor='Buna göre bir günde okunan sayfa sayısı en çok kaç olabilir?',
       cozum='Kalan üç günün toplamı 80 − 30 = 50. İkisi 13 ve 14 seçilirse üçüncü gün 23 olur.')

# 27
rk = [4, 6, 7]
c27 = max((10*a + b) * d for a, b, d in permutations(rk))
c = Cizim(150, 46)
for x in (4, 46, 112):
    c.dik(x, 3, 34, 40, '#fff', LACIVERT, 1.6, 5)
c.yazi(96, 30, '×', 18)
T.soru('4, 6 ve 7 rakamlarının her biri birer kez aşağıdaki kutulara yazılarak iki basamaklı bir sayı ile bir '
       'rakamın çarpımı oluşturuluyor.', S(304, 322, 444, 448, 532), dogru=c27, sekil=c.svg(),
       sor='Buna göre bu çarpım en çok kaçtır?', cozum='Adaylar 64 · 7 = 448 ve 74 · 6 = 444’tür → 448.')

# 28
cevre = 36
c28 = max(a * (cevre//2 - a) for a in range(1, cevre//2) if gcd(a, cevre//2 - a) == 1)
T.soru(f'Kenar uzunlukları santimetre cinsinden aralarında asal tam sayılar olan bir dikdörtgenin çevresi {cevre} cm’dir.'
       '<br>Buna göre bu dikdörtgenin alanı en çok kaç cm² olabilir?', S(17, 45, 65, 72, 77), dogru=c28,
       cozum='Kenarların toplamı 18. 9 ve 9 aralarında asal değildir; 8 ile 10 da değil. 7 · 11 = 77.')

# 29
c29 = max(x * y for x in range(1, 61) for y in range(1, 61) if 3*x + 4*y == 60)
T.soru('x ve y pozitif tam sayılar olmak üzere <div class="mb">3x + 4y = 60</div>'
       'olduğuna göre x · y çarpımı en çok kaç olabilir?', S(48, 72, 75, 144, 225), dogru=c29,
       cozum='(x, y) = (16, 3), (12, 6), (8, 9), (4, 12) → en büyük çarpım 72.')

# 30
c30 = max(x + y + z for y in range(1, 13) if 12 % y == 0 and 18 % y == 0
          for x in [12 // y] for z in [18 // y])
T.soru('x, y ve z pozitif tam sayılardır.<div class="mb">x · y = 12 &nbsp;&nbsp; y · z = 18</div>'
       'Buna göre x + y + z toplamı en çok kaçtır?', S(11, 19, 31, 37, 43), dogru=c30,
       cozum='y küçük seçilir: y = 1 → x = 12, z = 18 → 31.')

T.yaz(D)
