"""AYT Sayma ve Olasılık testi (30 soru). Kullanım: python3 uret.py -> test.html"""
import os, sys
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak')); sys.dont_write_bytecode = True
from ayt_test import *
from fractions import Fraction as Fr
from itertools import permutations, combinations, product
from math import comb, cos, sin, radians

T = Test('ayt-sayma-ve-olasilik-yeni-nesil-test', 'Sayma ve Olasılık',
         ['Çarpma ilkesi', 'Permütasyon', 'Kombinasyon', 'En kısa yol', 'Binom açılımı', 'Pascal üçgeni',
          'Olasılık', 'Koşullu olasılık'], sure=50)

HEDEF = 'CBADCEBDCBEACDBEDACEBADECABDAE'


def S(metin, degerler, dogru, cozum, sekil='', sor='', yazi=None):
    """Sayısal şıklar küçükten büyüğe; yazi verilirse görünen metinler."""
    if yazi is None:
        assert list(degerler) == sorted(degerler), (len(T.S) + 1, degerler)
        yazi = [f'{d.numerator}/{d.denominator}' if isinstance(d, Fr) else str(d).replace('-', '−') for d in degerler]
    T.soru(metin, list(zip(yazi, degerler)), dogru, cozum, sekil=sekil, sor=sor)
    n = len(T.S)
    assert T.S[-1]['harf'] == HEDEF[n - 1], (n, T.S[-1]['harf'])


def say(it, kosul=lambda p: True):
    return sum(1 for p in it if kosul(p))


# 1
S('Bir lokantada öğle menüsü 3 çeşit çorbadan biri, 4 çeşit ana yemekten biri ve <b>istenirse</b> '
  '2 çeşit tatlıdan biri seçilerek oluşturuluyor. Buna göre kaç farklı menü oluşturulabilir?',
  [12, 24, 36, 48, 72], len(list(product(range(3), range(4), [None, 0, 1]))),
  'Tatlı için “almama” ile 3 seçenek vardır: 3 · 4 · 3 = 36.')

# 2 boyama: 2×2 kare
c = Cizim(130, 108)
for ad, x, y in (('1', 15, 4), ('2', 65, 4), ('4', 15, 54), ('3', 65, 54)):
    c.dik(x, y, 50, 50, dolgu='#fff')
    c.yazi(x + 25, y + 30, ad, 14)
komsu = [(0, 1), (1, 2), (2, 3), (3, 0)]
S('Şekildeki dört kare bölge 3 farklı renk kullanılarak boyanacaktır. Ortak kenarı olan bölgeler farklı '
  'renkte olacaktır. Renklerin hepsini kullanmak zorunlu değildir.',
  [12, 18, 24, 36, 81], say(product(range(3), repeat=4), lambda p: all(p[a] != p[b] for a, b in komsu)),
  '1 ve 3 aynı renkse 3 · 2 · 2 = 12; farklıysa 3 · 2 · 1 · 1 = 6. Toplam 18.',
  sekil=c.svg(), sor='Buna göre kaç farklı boyama yapılabilir?')

# 3
S('0, 1, 2, 3, 4, 5 rakamları kullanılarak rakamları birbirinden farklı, dört basamaklı kaç çift sayı yazılabilir?',
  [156, 180, 240, 300, 360], say(permutations(range(6), 4), lambda p: p[0] != 0 and p[3] % 2 == 0),
  'Birler 0: 5 · 4 · 3 = 60. Birler 2 veya 4: 2 · 4 · 4 · 3 = 96. Toplam 156.')

# 4
S('ANKARA kelimesinin harfleri yer değiştirilerek anlamlı ya da anlamsız altı harfli diziler yazılıyor. '
  'Buna göre N ile başlayıp K ile <b>bitmeyen</b> kaç farklı dizi yazılabilir?',
  [4, 12, 14, 16, 20], say(set(permutations('ANKARA')), lambda p: p[0] == 'N' and p[-1] != 'K'),
  'N başta: 5!/3! = 20. N başta, K sonda: 4!/3! = 4. Fark 16.')

# 5
dairesel = [p for p in permutations(range(1, 6))]  # 0 numaralı kişi sabit
S('Aralarında iki kardeşin de bulunduğu 6 kişi yuvarlak bir masanın etrafına, iki kardeş yan yana gelecek '
  'biçimde oturacaktır. Buna göre kaç farklı oturma düzeni oluşur?',
  [24, 36, 48, 120, 240], say(dairesel, lambda p: p[0] == 1 or p[-1] == 1),
  'Kardeşler tek kişi sayılır: (5 − 1)! · 2! = 48.')

# 6
S('Birbirinden farklı 5 kitap bir rafa yan yana dizilecektir. Belirli iki kitap <b>yan yana gelmemek</b> '
  'koşuluyla kaç farklı dizilim yapılabilir?',
  [24, 36, 48, 60, 72], say(permutations(range(5)), lambda p: abs(p.index(0) - p.index(1)) != 1),
  'Tüm dizilimlerden yan yana olanlar çıkarılır: 5! − 4! · 2! = 120 − 48 = 72.')

# 7
S('1, 1, 2, 2, 2, 3 rakamlarının tamamı kullanılarak yazılan altı basamaklı sayılardan kaç tanesi '
  '200 000’den büyüktür?',
  [30, 40, 50, 60, 90], say(set(permutations('112223')), lambda p: int(''.join(p)) > 200000),
  '2 ile başlayan: 5!/(2! · 2!) = 30. 3 ile başlayan: 5!/(2! · 3!) = 10. Toplam 40.')

# 8
S('Aralarında Ali ve Ayşe’nin de bulunduğu 9 kişiden 3 kişilik bir komisyon seçilecektir. Buna göre '
  'Ali ve Ayşe’den <b>en az birinin</b> komisyonda bulunduğu kaç farklı seçim yapılabilir?',
  [14, 35, 42, 49, 56], say(combinations(range(9), 3), lambda p: 0 in p or 1 in p),
  'C(9, 3) − C(7, 3) = 84 − 35 = 49.')

# 9 öncül
c83 = comb(8, 3)
o = {'I': say(combinations(range(8), 3)) == c83,
     'II': say(permutations(range(8), 3)) == c83,
     'III': say(product('SY', repeat=8), lambda p: p.count('S') == 3) == c83}
dk = {k for k, v_ in o.items() if v_}
sik = [('Yalnız I', {'I'}), ('I ve II', {'I', 'II'}), ('I ve III', {'I', 'III'}), ('II ve III', {'II', 'III'}),
       ('I, II ve III', {'I', 'II', 'III'})]
S(onculler('Herhangi üçü doğrusal olmayan 8 noktanın belirlediği üçgen sayısı',
           '8 yarışmacının katıldığı bir yarışta ilk üç sıranın kaç farklı biçimde oluşabileceği',
           'Kare ızgarada 3 birim sağa, 5 birim yukarı gidilerek izlenebilecek en kısa yol sayısı'),
  [k == dk for _, k in sik], True,
  'I ve III seçimdir: C(8, 3). II’de sıra önemlidir: P(8, 3).',
  sor='Yukarıdakilerden hangileri C(8, 3) ifadesine eşittir?', yazi=[a for a, _ in sik])


# ---- ızgara
def yollar(m, n):
    for r in combinations(range(m + n), m):
        x = y = 0
        yol = [(0, 0)]
        for i in range(m + n):
            if i in r:
                x += 1
            else:
                y += 1
            yol.append((x, y))
        yield yol


def izgara(m, n, k=34):
    c = Cizim(m * k + 44, n * k + 40)
    X, Y = (lambda x: 22 + x * k), (lambda y: 20 + (n - y) * k)
    for i in range(m + 1):
        c.cizgi(X(i), Y(0), X(i), Y(n), '#7d8bd0', 1.4)
    for j in range(n + 1):
        c.cizgi(X(0), Y(j), X(m), Y(j), '#7d8bd0', 1.4)
    c.daire(X(0), Y(0), 4, LACIVERT)
    c.daire(X(m), Y(n), 4, LACIVERT)
    c.yazi(X(0) - 13, Y(0) + 15, 'A')
    c.yazi(X(m) + 13, Y(n) - 7, 'B')
    return c, X, Y


# 10 tablo: toplama ve çarpma
tablo_ = {'11': {'K': 3, 'E': 4}, '12': {'K': 5, 'E': 2}}
aday = [(s, g) for s, v in tablo_.items() for g, adet in v.items() for _ in range(adet)]
S('Bir okulun bilgi yarışmasına başvuran öğrencilerin sınıf ve cinsiyete göre sayıları tabloda verilmiştir. '
  'Biri kız, biri erkek olan ve <b>farklı sınıflardan</b> seçilen iki öğrencilik bir ekip kurulacaktır.',
  [22, 26, 48, 49, 91], say(combinations(aday, 2), lambda p: p[0][0] != p[1][0] and p[0][1] != p[1][1]),
  '11’den kız, 12’den erkek: 3 · 2 = 6. 12’den kız, 11’den erkek: 5 · 4 = 20. Toplam 26.',
  sekil=tablo(['Sınıf', *[f'{s}. sınıf' for s in tablo_]],
              ['Kız', *[str(v['K']) for v in tablo_.values()]],
              ['Erkek', *[str(v['E']) for v in tablo_.values()]]),
  sor='Buna göre kaç farklı ekip kurulabilir?')

# 11 paralel doğrular
c = Cizim(260, 96)
U = [(30 + 52 * i, 22) for i in range(4)]
A_ = [(22 + 45 * i, 76) for i in range(5)]
c.cizgi(8, 22, 226, 22)
c.cizgi(8, 76, 226, 76)
for x, y in U + A_:
    c.daire(x, y, 3.6, MAVI, MAVI)
c.yazi(242, 26, 'd₁')
c.yazi(242, 80, 'd₂')


def alan2(p, q, r):
    return (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])


S('Birbirine paralel d<sub>1</sub> ve d<sub>2</sub> doğrularından birinin üzerinde 4, diğerinin üzerinde 5 nokta '
  'işaretlenmiştir.',
  [20, 30, 40, 60, 70], say(combinations(U + A_, 3), lambda p: alan2(*p) != 0),
  'İki nokta bir doğrudan, bir nokta diğerinden: C(4, 2) · 5 + C(5, 2) · 4 = 70.',
  sekil=c.svg(), sor='Köşeleri bu 9 noktadan seçilen kaç farklı üçgen çizilebilir?')

# 12 dikdörtgenler
c = Cizim(220, 140)
for j in range(4):
    c.cizgi(10, 16 + 36 * j, 210, 16 + 36 * j)
for i in range(5):
    c.cizgi(22 + 44 * i, 4, 22 + 44 * i, 136)
S('Aşağıdaki şekil, birbirine paralel 4 yatay doğru parçası ile bunlara dik olan 5 doğru parçasından oluşmaktadır.',
  [60, 72, 100, 120, 240], say(product(combinations(range(4), 2), combinations(range(5), 2))),
  'İki yatay ve iki dikey parça seçilir: C(4, 2) · C(5, 2) = 60.',
  sekil=c.svg(), sor='Buna göre şekilde kaç farklı dikdörtgen vardır?')

# 13 kapalı kavşak
c, X, Y = izgara(4, 3)
c.daire(X(2), Y(2), 8, '#fff', KIRMIZI, 2)
c.cizgi(X(2) - 5.5, Y(2) - 5.5, X(2) + 5.5, Y(2) + 5.5, KIRMIZI, 2)
S('Aşağıdaki kare ızgarada çizgiler üzerinde yalnızca sağa ve yukarı ilerlenerek A’dan B’ye gidilecektir. '
  'İşaretli kavşak yol çalışması nedeniyle kapalıdır.',
  [15, 16, 17, 18, 35], say(yollar(4, 3), lambda p: (2, 2) not in p),
  'Tüm yollar C(7, 3) = 35; kapalı kavşaktan geçen C(4, 2) · C(3, 1) = 18. Fark 17.',
  sekil=c.svg(), sor='Buna göre kaç farklı yol izlenebilir?')

# 14
S('Özdeş 7 top; A, B ve C kutularına, her kutuda <b>en az bir top</b> olacak biçimde kaç farklı şekilde '
  'dağıtılabilir?',
  [10, 12, 14, 15, 36], say(product(range(1, 8), repeat=3), lambda p: sum(p) == 7),
  'Her kutuya 1 top konur; kalan 4 top 3 kutuya C(6, 2) = 15 yolla dağıtılır.')

# 15 Pascal
P = [[comb(n, r) for r in range(n + 1)] for n in range(7)]
c = Cizim(230, 164)
for n, satir in enumerate(P):
    for r, d in enumerate(satir):
        x, y = 115 - 16 * n + 32 * r, 2 + 23 * n
        c.dik(x - 14, y, 28, 19, dolgu='#fff', k=1.1, rx=3)
        m = str(d) if n < 6 else ('?' if r == 3 else '')
        if m:
            c.yazi(x, y + 14, m, 12, KIRMIZI if m == '?' else LACIVERT)
S('Aşağıda Pascal üçgeninin ilk yedi satırı verilmiş, son satırdaki sayılar gizlenmiştir.',
  [36, 44, 49, 54, 64], sum(P[6]) - P[6][3],
  'Son satırın toplamı 2<sup>6</sup> = 64, “?” = C(6, 3) = 20. Fark 44.',
  sekil=c.svg(), sor='Buna göre son satırdaki sayıların toplamı, “?” yerine gelecek sayıdan kaç fazladır?')


def carp(p, q):
    r = {}
    for i, a in p.items():
        for j, b in q.items():
            r[i + j] = r.get(i + j, 0) + a * b
    return r


def kuvvet(p, n):
    r = {0: 1}
    for _ in range(n):
        r = carp(r, p)
    return r


# 16
S('(2x − 1)<sup>5</sup> ifadesinin açılımında x<sup>3</sup>’lü terimin katsayısı kaçtır?',
  [-80, -40, 10, 40, 80], kuvvet({1: 2, 0: -1}, 5)[3],
  'C(5, 2) · (2x)<sup>3</sup> · (−1)<sup>2</sup> = 80x<sup>3</sup>.')

# 17
S(f'<span>(x + {kesir(2, "x")})<sup>6</sup> ifadesinin açılımında sabit terim kaçtır?</span>',
  [20, 60, 120, 160, 240], kuvvet({1: 1, -1: 2}, 6)[0],
  'x’in üssü sıfır için iki çarpandan üçer tane alınır: C(6, 3) · 2<sup>3</sup> = 160.')

# 18
n18 = next(n for n in range(1, 20) if sum(kuvvet({1: 3, 0: -1}, n).values()) == 64)
S('n bir doğal sayı olmak üzere (3x − 1)<sup>n</sup> ifadesinin açılımındaki katsayıların toplamı 64’tür. '
  'Buna göre açılımda kaç terim vardır?',
  [7, 8, 12, 32, 64], len(kuvvet({1: 3, 0: -1}, n18)),
  'x = 1: 2<sup>n</sup> = 64 → n = 6; terim sayısı n + 1 = 7.')

# 19
ns = [n for n in range(7, 60) if comb(n, 2) == comb(n, 7)]
assert ns == [9]
S('(x + y)<sup>n</sup> ifadesinin x’in azalan kuvvetlerine göre yapılan açılımında baştan 3. terimin katsayısı '
  'ile baştan 8. terimin katsayısı eşittir. Buna göre açılımdaki katsayıların toplamı kaçtır?',
  [128, 256, 512, 1024, 2048], sum(comb(ns[0], r) for r in range(ns[0] + 1)),
  'C(n, 2) = C(n, 7) → n = 9; katsayılar toplamı 2<sup>9</sup> = 512.')


def olasilik(uzay, kosul):
    u = list(uzay)
    return Fr(say(u, kosul), len(u))


# 20
S('Bir torbada renkleri dışında özdeş 4 kırmızı ve 3 mavi bilye vardır. Torbadan geri atılmamak üzere art arda '
  'iki bilye çekiliyor. Buna göre bilyelerin farklı renkte olma olasılığı kaçtır?',
  [Fr(2, 7), Fr(3, 7), Fr(24, 49), Fr(1, 2), Fr(4, 7)],
  olasilik(permutations('KKKKMMM', 2), lambda p: p[0] != p[1]),
  'KM veya MK: 2 · (4/7) · (3/6) = 4/7.')

# 21
S('5 kız ve 4 erkek öğrenci arasından rastgele 4 kişilik bir ekip seçiliyor. Buna göre ekipte 2 kız ve 2 erkek '
  'bulunma olasılığı kaçtır?',
  [Fr(5, 21), Fr(10, 21), Fr(1, 2), Fr(5, 9), Fr(4, 7)],
  olasilik(combinations(range(9), 4), lambda p: say(p, lambda i: i < 5) == 2),
  'C(5, 2) · C(4, 2) / C(9, 4) = 60/126 = 10/21.')

# 22
S('KİTAP kelimesinin harfleri yazılı beş kart rastgele yan yana diziliyor. Buna göre ünlü harflerden birinin '
  'başta, diğerinin sonda olma olasılığı kaçtır?',
  [Fr(1, 10), Fr(1, 5), Fr(3, 10), Fr(2, 5), Fr(3, 5)],
  olasilik(permutations('KİTAP'), lambda p: {p[0], p[-1]} == {'İ', 'A'}),
  '2! · 3! / 5! = 12/120 = 1/10.')

# 23 sütun grafiği
veri = [('Kırmızı', 70, '#e76a6a'), ('Mavi', 50, '#5a73e0'), ('Yeşil', 80, '#62b374')]
c = Cizim(250, 188)
Y = lambda v_: 160 - 1.3 * v_
for v_ in range(0, 101, 10):
    c.cizgi(40, Y(v_), 242, Y(v_), '#c5cbe6', .8)
    if v_ % 20 == 0:
        c.yazi(33, Y(v_) + 4, str(v_), 11, hiza='end')
for i, (ad, v_, renk) in enumerate(veri):
    x = 58 + 64 * i
    c.dik(x, Y(v_), 36, 1.3 * v_, dolgu=renk, k=1)
    c.yazi(x + 18, 176, ad, 11)
c.cizgi(40, 160, 242, 160, '#222', 1.2)
c.cizgi(40, 160, 40, 22, '#222', 1.2)
c.yazi(8, 12, 'Gelme sayısı', 11, hiza='start')
S('Üç renge boyanmış bir çark 200 kez çevrilmiş ve sonuçlar aşağıdaki sütun grafiğinde gösterilmiştir.',
  [250, 333, 350, 400, 500], Fr(veri[2][1], sum(v_ for _, v_, _ in veri)) * 1000,
  'Yeşilin deneysel olasılığı 80/200 = 2/5; 1000 · 2/5 = 400.',
  sekil=c.svg(), sor='Bu sonuçlara göre çark 1000 kez daha çevrilirse yeşilin yaklaşık kaç kez gelmesi beklenir?')

# 24 çark
kirmizi = [0, 3, 5]
c = Cizim(150, 154)
for i in range(8):
    a, b = radians(-90 + 45 * i), radians(-45 + 45 * i)
    c.yol(f'M75 82L{75 + 66 * cos(a):.1f} {82 + 66 * sin(a):.1f}A66 66 0 0 1 {75 + 66 * cos(b):.1f} '
          f'{82 + 66 * sin(b):.1f}Z', '#f4a3a3' if i in kirmizi else '#fff')
    if i in kirmizi:
        m = (a + b) / 2
        c.yazi(75 + 44 * cos(m), 87 + 44 * sin(m), 'K', 13)
c.daire(75, 82, 4, LACIVERT)
c.cokgen([(68, 2), (82, 2), (75, 14)], dolgu=LACIVERT)
S('Şekildeki çark 8 eş dilime ayrılmış, kırmızı dilimler K ile gösterilmiştir. Çark iki kez çevriliyor.',
  [Fr(9, 64), Fr(3, 8), Fr(25, 64), Fr(15, 32), Fr(39, 64)],
  olasilik(product(range(8), repeat=2), lambda p: p[0] in kirmizi or p[1] in kirmizi),
  'Hiç K gelmeme olasılığı (5/8)<sup>2</sup> = 25/64; istenen 39/64.',
  sekil=c.svg(), sor='Buna göre okun en az bir kez kırmızı bir dilimi gösterme olasılığı kaçtır?')

# 25
zar = list(product(range(1, 7), repeat=2))
S('Hilesiz iki zar birlikte atılıyor. Üst yüze gelen sayıların toplamının 8 olduğu bilindiğine göre zarlardan '
  'birinin 3 olma olasılığı kaçtır?',
  [Fr(1, 18), Fr(1, 5), Fr(2, 5), Fr(1, 2), Fr(3, 5)],
  olasilik([z for z in zar if sum(z) == 8], lambda z: 3 in z),
  'Toplam 8: (2,6), (3,5), (4,4), (5,3), (6,2). İkisinde 3 var: 2/5.')

# 26
p = [Fr(1, 2), Fr(2, 3), Fr(3, 4)]
iki = Fr(0)
for d in product((0, 1), repeat=3):
    w = Fr(1)
    for q, x in zip(p, d):
        w *= q if x else 1 - q
    if sum(d) == 2:
        iki += w
S('Ece, Can ve Ali’nin bir hedefi vurma olasılıkları sırasıyla 1/2, 2/3 ve 3/4’tür. Atıcılar birbirinden '
  'bağımsız olarak birer atış yapıyor. Buna göre hedefin <b>tam olarak iki kez</b> vurulma olasılığı kaçtır?',
  [Fr(11, 24), Fr(1, 2), Fr(7, 12), Fr(17, 24), Fr(3, 4)], iki,
  'Iskalayan tek kişiye göre: (6 + 3 + 2)/24 = 11/24.')

# 27
pa, pu = Fr(1, 3), Fr(3, 5)
S('A ve B bağımsız olaylardır. P(A) = 1/3 ve P(A ∪ B) = 3/5 olduğuna göre P(B) kaçtır?',
  [Fr(4, 15), Fr(2, 5), Fr(7, 15), Fr(3, 5), Fr(2, 3)], (pu - pa) / (1 - pa),
  'P(A ∪ B) = P(A) + P(B) − P(A) · P(B) → 3/5 = 1/3 + (2/3) · P(B) → P(B) = 2/5.')

# 28 Venn
F1, FB, B1, H = 12, 6, 8, 4
c = Cizim(264, 156)
c.dik(2, 2, 260, 152, dolgu='#fff')
c.daire(102, 82, 54)
c.daire(162, 82, 54)
c.yazi(40, 28, 'F')
c.yazi(224, 28, 'B')
c.yazi(76, 87, str(F1))
c.yazi(132, 87, str(FB))
c.yazi(188, 87, str(B1))
c.yazi(240, 142, str(H))
ogr = ['F'] * F1 + ['FB'] * FB + ['B'] * B1 + [''] * H
S('Bir sınıftaki öğrencilerden futbol (F) ve basketbol (B) oynayanların sayıları aşağıdaki Venn şemasında '
  'verilmiştir.',
  [Fr(1, 5), Fr(1, 4), Fr(1, 3), Fr(3, 7), Fr(7, 15)],
  olasilik([o_ for o_ in ogr if 'B' in o_], lambda o_: 'F' in o_),
  'Basketbol oynayan 6 + 8 = 14 kişiden 6’sı futbol da oynar: 6/14 = 3/7.',
  sekil=c.svg(), sor='Rastgele seçilen öğrencinin basketbol oynadığı bilindiğine göre futbol da oynama olasılığı kaçtır?')

# 29 torbalar
t1, t2 = 'BBBSS', 'BSSSS'
c = Cizim(280, 66)
for bx, tor, ad in ((8, t1, 'I. torba'), (150, t2, 'II. torba')):
    c.dik(bx, 4, 122, 34, dolgu='#f8efe0', rx=10)
    for i, r in enumerate(tor):
        c.daire(bx + 17 + 22 * i, 21, 8.5, '#fff' if r == 'B' else '#333')
    c.yazi(bx + 61, 57, ad, 12)
S('Hilesiz bir zar atılıyor. Zar 1 veya 2 gelirse I. torbadan, diğer durumlarda II. torbadan rastgele bir bilye '
  'çekiliyor. Torbalardaki beyaz ve siyah bilyeler aşağıda gösterilmiştir.',
  [Fr(1, 3), Fr(2, 5), Fr(7, 15), Fr(1, 2), Fr(3, 5)],
  olasilik([(z, b) for z in range(1, 7) for b in (t1 if z <= 2 else t2)], lambda x: x[1] == 'B'),
  '(1/3) · (3/5) + (2/3) · (1/5) = 5/15 = 1/3.',
  sekil=c.svg(), sor='Buna göre çekilen bilyenin beyaz olma olasılığı kaçtır?')

# 30 ağaç
c = Cizim(270, 144)
c.daire(10, 72, 3.5, LACIVERT)
for yk, ad, pay, h, s in ((36, 'A', '0,40', '0,05', '0,95'), (108, 'B', '0,60', '0,02', '0,98')):
    c.cizgi(10, 72, 100, yk, MAVI, 1.6)
    c.yazi(114, yk + 5, ad, 14)
    c.cizgi(128, yk, 232, yk - 22, MAVI, 1.6)
    c.cizgi(128, yk, 232, yk + 22, MAVI, 1.6)
    c.yazi(48, 40 if ad == 'A' else 114, pay, 12, TURUNCU)
    c.yazi(172, yk - 19, h, 12, TURUNCU)
    c.yazi(172, yk + 28, s, 12, TURUNCU)
    c.yazi(248, yk - 17, 'H', 13)
    c.yazi(248, yk + 27, 'H′', 13)
ah, bh = Fr(40, 100) * Fr(5, 100), Fr(60, 100) * Fr(2, 100)
S('Bir fabrikada ürünler A ve B makinelerinde üretilmektedir. Aşağıdaki ağaç şemasında makinelerin üretim payları '
  've ürünlerin hatalı (H) ya da sağlam (H′) olma olasılıkları verilmiştir.',
  [Fr(1, 50), Fr(4, 125), Fr(3, 8), Fr(2, 5), Fr(5, 8)], ah / (ah + bh),
  'P(H) = 0,020 + 0,012 = 0,032; istenen 0,020/0,032 = 5/8.',
  sekil=c.svg(), sor='Rastgele seçilen bir ürünün hatalı olduğu bilindiğine göre A makinesinde üretilmiş olma olasılığı kaçtır?')

assert T.anahtar() == HEDEF
T.yaz(D)
