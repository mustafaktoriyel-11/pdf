"""TYT Sayı Basamakları testi (30 soru). Kullanım: python3 uret.py  ->  test.html"""
import os, sys
from itertools import permutations, combinations
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.dont_write_bytecode = True
from ayt_test import *

T = Test('tyt-sayi-basamaklari-yeni-nesil-test', 'Sayı Basamakları',
         ['Basamak ve sayı değeri', 'Çözümleme', 'AB ve BA', 'ABC ve CBA', 'Rakam ekleme',
          'Koşullu rakamlar', 'Rakam sayısı'], sure=50, sinav='TYT')

IKI, UC = range(10, 100), range(100, 1000)


def yz(n):
    """Beş ve daha çok basamaklı sayıyı üçlü gruplar."""
    s = str(abs(n))
    if len(s) > 4:
        s = f'{abs(n):,}'.replace(',', '&#8239;')
    return ('−' if n < 0 else '') + s


def S(*v):
    """Sayısal şıklar: küçükten büyüğe."""
    return [(yz(i), i) for i in sorted(v)]


def tek(kume):
    k = set(kume)
    assert len(k) == 1, k
    return k.pop()


def O(dk, *secenek):
    """Öncül şıkları."""
    ad = {1: 'I', 2: 'II', 3: 'III'}

    def yaz_(s):
        a = [ad[i] for i in s]
        if len(a) == 1:
            return 'Yalnız ' + a[0]
        return ', '.join(a[:-1]) + ' ve ' + a[-1]
    return [(yaz_(s), set(s) == dk) for s in secenek]


ONC = ([1], [1, 2], [1, 3], [2, 3], [1, 2, 3])


def islem(ust, alt_, isaret, sonuc):
    """Alt alta işlem: rakamlar sütun sütun."""
    n = max(len(ust), len(alt_), len(sonuc))
    a = 22
    g = Cizim(a * n + 56, 92)
    for y, m, renk in ((20, ust, LACIVERT), (48, alt_, LACIVERT), (84, sonuc, TURUNCU)):
        for i, c in enumerate(reversed(m)):
            g.yazi(g.w - 16 - i * a, y, c, 17, renk)
    g.yazi(14, 48, isaret, 17)
    g.cizgi(6, 60, g.w - 6, 60)
    return g.svg()


# ================= Basamak ve sayı değeri =================
# 1
n1 = 4728
s1 = str(n1)
bd = lambda s, r: int(r) * 10 ** (len(s) - 1 - s.index(r))
T.soru('Aşağıda bir sayının basamak tablosu verilmiştir.',
       S(72, bd(s1, '7') + 2, 709, 720, 7002),
       dogru=bd(s1, '7') + int('2'),
       sekil=tablo(['Basamak', 'binler', 'yüzler', 'onlar', 'birler'], ['Rakam', *s1]),
       sor='Buna göre 7’nin basamak değeri ile 2’nin sayı değerinin toplamı kaçtır?',
       cozum='7’nin basamak değeri 700, 2’nin sayı değeri 2’dir: 700 + 2 = 702.')

# 2
rakam = [2, 4, 3, 5]
n2 = int(''.join(map(str, rakam)))
yeni = int(f'{rakam[0]}{rakam[1] + 1}{rakam[2] - 1}{rakam[3]}')
g = Cizim(248, 150)
g.cizgi(16, 122, 232, 122, LACIVERT, 3)
for i, (r, ad) in enumerate(zip(rakam, ['binler', 'yüzler', 'onlar', 'birler'])):
    x = 40 + 56 * i
    g.cizgi(x, 18, x, 122, GRI, 2)
    for k in range(r):
        g.daire(x, 113 - 17 * k, 8, MAVI, LACIVERT, 1.2)
    g.yazi(x, 141, ad, 12)
fark = yeni - n2
T.soru('Aşağıdaki abaküste dört basamaklı bir sayı gösterilmiştir.',
       [('10 artar', 10), ('90 azalır', -90), ('90 artar', 90), ('100 artar', 100), ('110 artar', 110)],
       dogru=fark, sekil=g.svg(),
       sor='Onlar çubuğundaki boncuklardan biri yüzler çubuğuna takılırsa sayı nasıl değişir?',
       cozum=f'Yüzler basamağı 1 artar (+100), onlar basamağı 1 azalır (−10): sayı {fark} artar.')

# 3
s3 = '70425'
d3 = {i for i, v in ((1, bd(s3, '7') == 7 * 10**4), (2, bd(s3, '4') == 4),
                     (3, sum(map(int, s3)) == 18)) if v}
T.soru(f'{yz(int(s3))} sayısı ile ilgili'
       + onculler('7 rakamının basamak değeri 7 · 10⁴’tür.', '4 rakamının basamak değeri 4’tür.',
                  'Rakamlarının sayı değerleri toplamı 18’dir.')
       + 'ifadelerinden hangileri doğrudur?', O(d3, [1], [1, 2], [2, 3], [1, 2, 3], [1, 3]), dogru=True,
       cozum='4’ün basamak değeri 400’dür (sayı değeri 4). I ve III doğrudur.')

# 4
deg = {100: 2, 10: -3, 1: 4}
net = sum(k * v for k, v in deg.items())
ornekler = [n for n in UC if 1 <= n // 100 <= 7 and n // 10 % 10 >= 3 and n % 10 <= 5]
assert {int(f'{n//100+2}{n//10%10-3}{n%10+4}') - n for n in ornekler} == {net}
T.soru('Üç basamaklı bir sayının rakamları tablodaki gibi değiştirildiğinde yine üç basamaklı bir sayı elde ediliyor.',
       [('26 azalır', -26), ('9 artar', 9), ('166 artar', 166), ('174 artar', 174), ('234 artar', 234)],
       dogru=net,
       sekil=tablo(['Basamak', 'yüzler', 'onlar', 'birler'], ['Değişim', '+2', '−3', '+4']),
       sor='Buna göre sayı nasıl değişir?',
       cozum='Değişim: 2 · 100 − 3 · 10 + 4 = 174. Sayı 174 artar.')

# ================= Çözümleme =================
# 5
adet = {100: 3, 10: 15, 1: 18}
top = sum(k * v for k, v in adet.items())
T.soru('Bir sayı; yüzlük, onluk ve birlik bloklarla modellenmiştir. Kullanılan blok sayıları tabloda verilmiştir.',
       S(368, 458, top, 483, 31518), dogru=top,
       sekil=tablo(['Blok', 'yüzlük', 'onluk', 'birlik'], ['Blok sayısı', 3, 15, 18]),
       sor='Buna göre modellenen sayı kaçtır?',
       cozum='3 · 100 + 15 · 10 + 18 = 300 + 150 + 18 = 468.')

# 6
asil = 2 * 10**4 + 15 * 10**2 + 8
adim = [('2 · 10 000 + 15 · 100 + 8', 2 * 10000 + 15 * 100 + 8),
        ('20 000 + 150 + 8', 20000 + 150 + 8),
        ('20 000 + 158', 20000 + 158),
        ('20 158', 20158)]
ilk = next((i for i, (_, v) in enumerate(adim, 1) if v != asil), 0)
T.soru('Bir öğrenci 2 · 10⁴ + 15 · 10² + 8 sayısını aşağıdaki adımlarla hesaplıyor.',
       [('1. adım', ilk == 1), ('2. adım', ilk == 2), ('3. adım', ilk == 3), ('4. adım', ilk == 4),
        ('Hata yoktur.', ilk == 0)], dogru=True,
       sekil=tablo(*[[f'{i}. adım', '= ' + m] for i, (m, _) in enumerate(adim, 1)]),
       sor='Buna göre ilk hata hangi adımda yapılmıştır?',
       cozum=f'15 · 100 = 1500 olmalıydı; 2. adımda 150 yazılmıştır. Doğru sonuç {yz(asil)}’dir.')

# 7
from fractions import Fraction as Q
a7 = 5 * 10 + 2 * Q(1, 10) + 6 * Q(1, 1000)
sk = [('5,206', Q(5206, 1000)), ('50,026', Q(50026, 1000)), ('50,206', Q(50206, 1000)),
      ('50,26', Q(5026, 100)), ('52,06', Q(5206, 100))]
T.soru('5 · 10<sup>1</sup> + 2 · 10<sup>−1</sup> + 6 · 10<sup>−3</sup> biçiminde çözümlenmiş sayı aşağıdakilerden hangisidir?',
       sk, dogru=a7, cozum='50 + 0,2 + 0,006 = 50,206. Yüzde birler basamağı 0’dır.')

# 8
c8 = [(n // 100, n // 10 % 10, n % 10) for n in UC if n - n // 10 == 482]
A8, B8, C8 = tek(c8)
T.soru('ABC üç basamaklı, AB iki basamaklı doğal sayıdır.', S(12, A8 + B8 + C8, 14, 15, 16), dogru=A8 + B8 + C8,
       sekil=islem('ABC', 'AB', '−', '482'), sor='Buna göre A + B + C toplamı kaçtır?',
       cozum=f'ABC − AB = 90A + 9B + C = 482 → A = {A8}, B = {B8}, C = {C8} → toplam {A8+B8+C8}.')

# ================= AB ve BA =================
ters = lambda n: int(str(n)[::-1])
# 9
c9 = [n for n in IKI if n % 10 and n - ters(n) == 27]
T.soru('İki basamaklı AB sayısının rakamlarının yeri değiştirildiğinde elde edilen iki basamaklı BA sayısı, AB’den 27 küçüktür.<br>'
       'Buna göre bu koşulu sağlayan kaç farklı AB sayısı vardır?',
       S(3, 4, 5, len(c9), 9), dogru=len(c9),
       cozum='9(A − B) = 27 → A − B = 3 ve B ≥ 1: 41, 52, 63, 74, 85, 96 → 6 sayı.')

# 10
c10 = [n for n in IKI if n % 10 and n + ters(n) == 110 and ters(n) - n == 36]
x10 = tek(c10)
px = lambda v: 24 + (v - x10) * 6
g = Cizim(264, 82)
g.cizgi(4, 48, 260, 48)
g.yol('M260 48l-8 -4v8z', LACIVERT)
for v, ad in ((x10, 'AB'), (ters(x10), 'BA')):
    g.daire(px(v), 48, 4, MAVI, MAVI)
    g.yazi(px(v), 70, ad, 13)
g.cizgi(px(x10), 30, px(ters(x10)), 30, TURUNCU, 1.6)
for v in (x10, ters(x10)):
    g.cizgi(px(v), 25, px(v), 38, TURUNCU, 1.6)
g.yazi((px(x10) + px(ters(x10))) / 2, 20, f'{ters(x10) - x10} birim', 12, TURUNCU)
T.soru('AB ve BA iki basamaklı sayılarının sayı doğrusundaki yerleri aşağıda gösterilmiştir. '
       'Bu iki sayının toplamı 110’dur.', S(28, x10, 46, 64, 73), dogru=x10, sekil=g.svg(),
       sor='Buna göre AB sayısı kaçtır?',
       cozum='11(A + B) = 110 → A + B = 10; 9(B − A) = 36 → B − A = 4 → AB = 37.')

# 11
c = [n for n in IKI if n % 10]
d11 = {i for i, v in ((1, all((n + ters(n)) % 11 == 0 for n in c)),
                      (2, all((n - ters(n)) % 9 == 0 for n in c)),
                      (3, all((n + ters(n)) % 2 == 0 for n in c))) if v}
T.soru('A ve B sıfırdan farklı rakamlar olmak üzere AB ve BA iki basamaklı sayıları için'
       + onculler('AB + BA, 11’e tam bölünür.', 'AB − BA, 9’a tam bölünür.', 'AB + BA çift sayıdır.')
       + 'ifadelerinden hangileri <b>her zaman</b> doğrudur?', O(d11, [1, 2], [1], [1, 3], [2, 3], [1, 2, 3]), dogru=True,
       cozum='AB + BA = 11(A + B), AB − BA = 9(A − B). A + B tek olabilir (12 + 21 = 33).')

# 12
x12 = tek([n for n in c if ters(n) == 2 * n - 1])
T.soru('İki basamaklı AB sayısının rakamlarının yeri değiştirildiğinde elde edilen BA sayısı, AB’nin 2 katından 1 eksiktir.<br>'
       'Buna göre AB sayısı kaçtır?', S(x12, 38, 47, 49, 73), dogru=x12,
       cozum='10B + A = 2(10A + B) − 1 → 8B = 19A − 1 → A = 3, B = 7.')

# 13
c13 = [n for n in IKI if n == 7 * (n // 10 + n % 10)]
T.soru('Rakamları toplamının 7 katına eşit olan kaç farklı iki basamaklı AB sayısı vardır?',
       S(0, 1, 2, 3, len(c13)), dogru=len(c13),
       cozum='10A + B = 7A + 7B → A = 2B → 21, 42, 63, 84: 4 sayı.')

# ================= ABC ve CBA =================
farkli = lambda n: len(set(str(n))) == len(str(n))
# 14
c14 = [n for n in UC if n % 10 and farkli(n) and n - ters(n) == 396]
x14 = max(c14)
T.soru('ABC ve CBA rakamları farklı üç basamaklı sayılardır.', S(945, 959, 984, x14, 995), dogru=x14,
       sekil=islem('ABC', 'CBA', '−', '396'), sor='Buna göre ABC sayısı en çok kaçtır?',
       cozum='99(A − C) = 396 → A − C = 4; A = 9, C = 5, B = 8 → 985.')

# 15
ust = max(101 * (a + c_) + 20 * b for a, b, c_ in permutations(range(10), 3) if a and c_)
T.soru('A, B, C birbirinden farklı rakamlar, ABC ve CBA üç basamaklı sayılardır.<br>'
       'Buna göre ABC + CBA toplamı en çok kaçtır?',
       S(1737, ust, 1877, 1978, 1998), dogru=ust,
       cozum='Toplam 101(A + C) + 20B’dir. A + C = 17 (9 ve 8), kalan en büyük rakam B = 7: 1717 + 140 = 1857.')

# 16
yb = lambda n: int(str(n)[::-1])                      # yüzler ile birler yer değiştirir
ob = lambda n: 100 * (n // 100) + 10 * (n % 10) + n // 10 % 10   # onlar ile birler yer değiştirir
azalis, artis, rt = 297, 18, 13
x16 = tek([n for n in UC if n % 10 and n - yb(n) == azalis and ob(n) - n == artis
           and sum(map(int, str(n))) == rt])
T.soru('Üç basamaklı ABC sayısında rakamların yeri iki ayrı biçimde değiştiriliyor ve sayıdaki değişim tabloda veriliyor.',
       S(427, 472, 634, x16, 742), dogru=x16,
       sekil=tablo(['Yer değiştiren', 'Sayıdaki değişim'], ['A ile C', f'{azalis} azalır'], ['B ile C', f'{artis} artar']),
       sor=f'A + B + C = {rt} olduğuna göre ABC sayısı kaçtır?',
       cozum='99(A − C) = 297 → A = C + 3; 9(C − B) = 18 → B = C − 2. 3C + 1 = 13 → C = 4 ve ABC = 724.')

# 17
c17 = [n for n in UC if n % 10 and n - ters(n) == 495]
d17 = {i for i, v in ((1, all(n // 100 - n % 10 == 5 for n in c17)),
                      (2, len({n // 10 % 10 for n in c17}) == 1),
                      (3, all((n + ters(n)) % 2 == 1 for n in c17))) if v}
T.soru('A ve C sıfırdan farklı rakamlar olmak üzere üç basamaklı ABC ve CBA sayıları için ABC − CBA = 495’tir. Buna göre'
       + onculler('A − C = 5’tir.', 'B rakamı tek bir değer alır.', 'ABC + CBA toplamı tek sayıdır.')
       + 'ifadelerinden hangileri doğrudur?', O(d17, [1], [1, 3], [1, 2], [2, 3], [1, 2, 3]), dogru=True,
       cozum='99(A − C) = 495 → A − C = 5; B serbesttir. A + C tek olduğundan 101(A + C) + 20B tektir.')

# ================= Rakam ekleme =================
# 18
x18 = tek([n for n in IKI if (10 * n + 5) - n == 437])
T.soru('İki basamaklı bir sayının sağına 5 rakamı yazılınca oluşan üç basamaklı sayı, ilk sayıdan 437 fazla oluyor.<br>'
       'Buna göre ilk sayı kaçtır?', S(x18, 49, 52, 57, 58), dogru=x18,
       cozum='(10x + 5) − x = 437 → 9x = 432 → x = 48.')

# 19
x19 = tek([n for n in UC if int(f'2{n}') == 9 * n])
T.soru('Üç basamaklı bir sayının soluna 2 rakamı yazıldığında elde edilen dört basamaklı sayı, ilk sayının 9 katına eşit oluyor.<br>'
       'Buna göre ilk sayı kaçtır?', S(200, 225, x19, 275, 325), dogru=x19,
       cozum='2000 + x = 9x → 8x = 2000 → x = 250.')

# 20
c20 = [n for n in IKI if int(f'{n//10}0{n%10}') - n == 540]
T.soru('İki basamaklı AB sayısının rakamları arasına 0 yazılarak A0B üç basamaklı sayısı elde ediliyor. '
       'Bu sayı, AB sayısından 540 fazladır.<br>Buna göre AB sayısı en çok kaçtır?',
       S(60, max(c20), 78, 96, 99), dogru=max(c20),
       cozum='A0B − AB = 100A + B − 10A − B = 90A = 540 → A = 6; B en çok 9 → 69.')

# 21
d21 = {i for i, v in ((1, all(10 * x - x == 9 * x for x in UC)),
                      (2, all(int(f'2{x}') - x == 200 for x in UC)),
                      (3, all(int(f'{x}3') == 10 * x + 3 for x in UC))) if v}
assert all(int(f'{x}0') == 10 * x for x in UC)
T.soru('x üç basamaklı bir doğal sayı olmak üzere'
       + onculler('x’in sağına 0 yazılırsa sayı 9x artar.', 'x’in soluna 2 yazılırsa sayı 200 artar.',
                  'x’in sağına 3 yazılırsa 10x + 3 elde edilir.')
       + 'ifadelerinden hangileri <b>her zaman</b> doğrudur?',
       O(d21, [1], [3], [1, 2], [2, 3], [1, 3]), dogru=True,
       cozum='Soldaki 2 binler basamağındadır; sayı 2000 artar. I ve III doğrudur.')

# ================= Koşullu rakamlar =================
# 22
x22 = min(n for n in UC if farkli(n) and sum(map(int, str(n))) == 15)
T.soru('Rakamları birbirinden farklı ve rakamları toplamı 15 olan en küçük üç basamaklı doğal sayı kaçtır?',
       S(x22, 168, 177, 249, 267), dogru=x22,
       cozum='Yüzler 1 olursa diğer iki rakamın toplamı 14: en küçük onlar 5, birler 9 → 159.')

# 23
kart = [0, 2, 5, 7]
say = [100 * a + 10 * b + c_ for a, b, c_ in permutations(kart, 3) if a]
buyuk, kucuk = max(n for n in say if n % 2), min(n for n in say if n % 2 == 0)
g = Cizim(226, 62)
for i, k in enumerate(kart):
    g.dik(6 + 56 * i, 6, 46, 50, '#fff', rx=7)
    g.yazi(29 + 56 * i, 39, str(k), 22)
T.soru('Aşağıdaki kartlardan üçü yan yana dizilerek üç basamaklı sayılar oluşturuluyor.',
       S(323, 455, 473, buyuk - kucuk, 545), dogru=buyuk - kucuk, sekil=g.svg(),
       sor='Buna göre yazılabilen en büyük tek sayı ile en küçük çift sayının farkı kaçtır?',
       cozum=f'En büyük tek sayı {buyuk}, en küçük çift sayı {kucuk} → fark {buyuk - kucuk}.')

# 24
c24 = [sum(map(int, str(a) + str(100 - a))) for a in IKI
       if 10 <= 100 - a <= 99 and '0' not in str(a) + str(100 - a)]
x24 = tek(c24)
T.soru('A, B, C, D sıfırdan farklı rakamlar olmak üzere AB ve CD iki basamaklı sayılarının toplamı aşağıda verilmiştir.',
       S(9, 10, 18, x24, 20), dogru=x24, sekil=islem('AB', 'CD', '+', '100'),
       sor='Buna göre A + B + C + D toplamı kaçtır?',
       cozum='B + D = 10 (elde 1), A + C + 1 = 10 → A + C = 9. Toplam 19.')

# 25
x25 = max(sum(map(int, f'{h:02d}{m:02d}')) for h in range(24) for m in range(60))
T.soru('Bir dijital saat, 00:00 ile 23:59 arasındaki zamanları dört rakamla göstermektedir.<br>'
       'Buna göre ekrandaki dört rakamın toplamı en çok kaç olabilir?',
       S(x25, 25, 26, 28, 32), dogru=x25,
       cozum='Saat için en büyük rakam toplamı 19 (10), dakika için 59 (14): toplam 24.')

# 26
c26 = [n for n in UC if '7' in str(n)]
T.soru('100’den 999’a kadar olan üç basamaklı sayılardan kaç tanesinde en az bir tane 7 rakamı vardır?',
       S(171, 225, 243, 249, len(c26)), dogru=len(c26),
       cozum='Tümü 900, hiç 7 içermeyenler 8 · 9 · 9 = 648 → 900 − 648 = 252.')

# ================= Rakam sayısı =================
rs = lambda a, b: sum(len(str(i)) for i in range(a, b + 1))
# 27
p, q = rs(1, 9), rs(10, 99)
bir = ''.join(map(str, range(100, 200))).count('1')
d27 = {i for i, v in ((1, rs(1, 99) == 189), (2, q == 20 * p), (3, bir == 100)) if v}
T.soru('Rakamlar kullanılarak sayılar yazılıyor. Buna göre'
       + onculler('1’den 99’a kadar olan sayılar için toplam 189 rakam kullanılır.',
                  'İki basamaklı doğal sayılar için kullanılan rakam sayısı, 1’den 9’a kadar olanlar için kullanılanın 20 katıdır.',
                  '100’den 199’a kadar olan sayılar yazılırken 1 rakamı 100 kez kullanılır.')
       + 'ifadelerinden hangileri doğrudur?', O(d27, [1], [1, 3], [1, 2], [2, 3], [1, 2, 3]), dogru=True,
       cozum=f'1–99 için 9 + 180 = 189 ve 180 = 20 · 9. 100–199’da 1 rakamı 100 + 10 + 10 = {bir} kez kullanılır.')

# 28
x28 = tek([n for n in range(1, 1000) if rs(1, n) == 312])
T.soru('Bir kitabın sayfaları 1’den başlayarak numaralandırılmış ve bu iş için toplam 312 rakam kullanılmıştır.<br>'
       'Buna göre kitap kaç sayfadır?', S(104, 139, x28, 141, 156), dogru=x28,
       cozum='312 − 189 = 123 → 123 : 3 = 41 tane üç basamaklı sayfa → 99 + 41 = 140.')

# 29
m29 = rs(1, 99)
n29 = tek([n for n in range(100, 1000) if rs(1, n) == 249])
g = Graf(0, 140, 0, 270, 1.6, .7, 40)
g.parca((0, 0), (9, 9)); g.parca((9, 9), (99, m29)); g.parca((99, m29), (n29, 249))
g.kilavuz(99, m29); g.kilavuz(n29, 249)
g.cizgi_px(g.X(0), g.Y(m29), g.X(99), g.Y(m29), GRI, 1, True)
g.cizgi_px(g.X(0), g.Y(249), g.X(n29), g.Y(249), GRI, 1, True)
for u, v in ((9, 9), (99, m29), (n29, 249)):
    g.nokta(u, v)
g.isaret_x(9); g.isaret_x(99); g.isaret_x(n29, 'b'); g.isaret_y(m29, 'a'); g.isaret_y(249)
g.g = [e.replace('>x</text>', '>n</text>').replace('>y</text>', '></text>') for e in g.g]
g.yazi_px(g.X(0) + 9, g.Y(270) - 4, 'rakam sayısı', '#222', 12, 'start')
T.soru('Bir kitabın sayfaları 1’den n’ye kadar numaralandırılıyor. Grafik, n’ye göre kullanılan toplam rakam sayısını göstermektedir.',
       S(270, 278, 288, 298, m29 + n29), dogru=m29 + n29, sekil=g.svg(), sor='Buna göre a + b toplamı kaçtır?',
       cozum=f'a = 9 + 90 · 2 = {m29}; (249 − {m29}) : 3 = 20 → b = {n29}; a + b = {m29+n29}.')

# 30
x30 = sum(map(int, str(10**15 - 7)))
T.soru('10<sup>15</sup> − 7 sayısının rakamları toplamı kaçtır?',
       S(x30, 133, 135, 136, 142), dogru=x30,
       cozum='10<sup>15</sup> − 7 = 99…93 (14 tane 9 ve bir 3) → 14 · 9 + 3 = 129.')

T.yaz(D)
