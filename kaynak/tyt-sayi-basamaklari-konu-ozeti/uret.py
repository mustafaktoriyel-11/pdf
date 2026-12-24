"""TYT Sayı Basamakları konu özeti (mavi tema, 8 kutu, 4 sayfa). Kullanım: python3 uret.py  ->  konu-ozeti.html"""
import os, sys
from itertools import permutations
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.dont_write_bytecode = True
from ayt_ozet import *

PID = 'tyt-sayi-basamaklari-konu-ozeti'
ACIK, KENAR = '#e9edfd', '#b9c4f2'
IKI = range(10, 100)
UC = range(100, 1000)
farkli = lambda n: len(set(str(n))) == len(str(n))


def svg(w, h, g):
    return f'<svg class="graf" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{"".join(g)}</svg>'


def T(x, y, m, boy=13, renk=LACIVERT, hiza='middle'):
    return (f'<text x="{x}" y="{y}" text-anchor="{hiza}" font-family="DejaVu Sans" font-size="{boy}" '
            f'font-weight="700" fill="{renk}">{m}</text>')


def R(x, y, w, h, dolgu=ACIK, cizgi=MAVI, k=1.5, rx=5):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{dolgu}" stroke="{cizgi}" stroke-width="{k}"/>'


def L(a, b, c, d, renk=MAVI, k=1.8):
    return f'<line x1="{a}" y1="{b}" x2="{c}" y2="{d}" stroke="{renk}" stroke-width="{k}"/>'


def ok(a, b, c, d, renk=TURUNCU):
    """(a,b)'den (c,d)'ye ok; uç aşağı bakar."""
    return L(a, b, c, d - 5, renk, 2) + f'<path d="M{c} {d}l-4.5-8h9z" fill="{renk}"/>'


def hucre(x, y, m, w=40, h=40, boy=20, dolgu=ACIK, cizgi=MAVI):
    return R(x, y, w, h, dolgu, cizgi) + T(x + w / 2, y + h / 2 + boy * .36, m, boy)


# ilk sayfada başlık yer kapladığı için kutular sıkı dizilir
SIKI = ('<style>.sayfa:first-child .formul{font-size:15px;line-height:20px;padding:2px 12px}'
        '.sayfa:first-child .ust-k{gap:2px;padding:2px 10px}</style>')

# ================= 1. Basamak ve sayı değeri =================
g = []
adlar = ['binler', 'yüzler', 'onlar', 'birler', 'onda birler', 'yüzde birler']
rakam = '630582'
deger = ['6000', '300', '0', '5', '0,8', '0,02']
assert [int(r) * 10 ** (3 - i) for i, r in enumerate(rakam)] == [6000, 300, 0, 5, .8, .02]
xs = [70, 170, 270, 370, 500, 600]
g.append(T(435, 58, ',', 28))
for x, a, r, v in zip(xs, adlar, rakam, deger):
    g.append(T(x, 13, a, 13, GRI))
    g.append(hucre(x - 25, 19, r, 50, 40, 23))
    g.append(ok(x, 61, x, 74))
    g.append(T(x, 90, v, 15, TURUNCU))
S1 = svg(670, 95, g)

n1 = 5838
assert str(n1).count('8') == 2 and 8 * 100 - 8 * 1 == 792
yeni = int('2946'.translate(str.maketrans('94', '49')))
assert yeni == 2496 and 2946 - yeni == 450
B1 = kutu(1, 'Basamak ve Sayı Değeri', 'Sayı değeri rakamın kendisidir; basamak değeri bulunduğu yere göre değişir.',
    S1 + SIKI + formul('Basamak değeri = rakam × basamağın değeri'),
    ornek(1, '5 838 sayısındaki iki 8 rakamının basamak değerleri farkı kaçtır?',
          ['Yüzlerdeki 8: 800, birlerdeki 8: 8', '800 − 8'], '792'),
    ornek(2, '2 946 sayısında 9 ile 4 yer değiştirirse sayı kaç azalır?',
          ['Yeni sayı: 2 496', '2946 − 2496'], '450'),
    hata('6 174 sayısında 7’nin basamak değeri', '7', '70'))

# ================= 2. Çözümleme =================
g = []
for k in range(2):                       # 2 yüzlük
    x0 = 10 + k * 112
    g.append(R(x0, 8, 100, 100, ACIK, MAVI, 1.5, 0))
    for i in range(1, 10):
        g.append(L(x0 + 10 * i, 8, x0 + 10 * i, 108, KENAR, 1))
        g.append(L(x0, 8 + 10 * i, x0 + 100, 8 + 10 * i, KENAR, 1))
for k in range(4):                       # 4 onluk
    x0 = 256 + k * 22
    g.append(R(x0, 8, 10, 100, ACIK, MAVI, 1.3, 0))
    for i in range(1, 10):
        g.append(L(x0, 8 + 10 * i, x0 + 10, 8 + 10 * i, MAVI, .8))
for k in range(3):                       # 3 birlik
    g.append(R(372 + k * 18, 98, 10, 10, TURUNCU, TURUNCU, 1, 0))
g += [T(116, 130, '2 yüzlük'), T(294, 130, '4 onluk'), T(395, 130, '3 birlik'),
      T(500, 68, '= 243', 24, MAVI)]
assert 2 * 100 + 4 * 10 + 3 == 243
S2 = svg(550, 138, g).replace('width="550" height="138"', 'width="418" height="105"')

c1 = {a + b + c for a in range(1, 10) for b in range(1, 10) for c in range(1, 10)
      if (10 * a + b) + (10 * b + c) + (10 * c + a) == 143}
assert c1 == {13}
c2 = {b for a in range(1, 10) for b in range(10) for c in range(10)
      if (100 * a + 10 * b + c) - (100 * a + c) == 70}
assert c2 == {7}
B2 = kutu(2, 'Çözümleme', 'Her rakamı basamağının değeriyle çarpıp topla; boş basamağa 0 yazılır.',
    S2 + SIKI + formul('AB = 10A + B', 'ABC = 100A + 10B + C', '0,ab = a·10<sup>−1</sup> + b·10<sup>−2</sup>').replace(
        '0,ab = a·10<sup>−1</sup> + b·10<sup>−2</sup>', '<span>0,ab = a·10<sup>−1</sup> + b·10<sup>−2</sup></span>'),
    ornek(1, 'AB, BC, CA iki basamaklı; AB + BC + CA = 143 ise A + B + C kaçtır?',
          ['11A + 11B + 11C = 143', '11 · (A + B + C) = 143'], '13'),
    ornek(2, 'ABC ve A0C üç basamaklı sayılar, ABC − A0C = 70 ise B kaçtır?',
          ['100A + 10B + C − (100A + C) = 70', '10B = 70'], 'B = 7'),
    hata('AB iki basamaklı sayısı', 'A · B', '10A + B'))


# ================= 3. AB ve BA =================
def kartlar(harfler, x, y):
    return ''.join(hucre(x + i * 46, y, h, 42, 46, 22) for i, h in enumerate(harfler))


g = [kartlar('AB', 70, 8), kartlar('BA', 440, 8),
     T(115, 78, '10A + B', 15, TURUNCU), T(485, 78, '10B + A', 15, TURUNCU),
     L(188, 31, 412, 31, MAVI, 2), '<path d="M180 31l10-6v12zM420 31l-10-6v12z" fill="#1e3fd8"/>',
     T(300, 20, 'rakamlar yer değiştirir', 13, GRI)]
S3 = svg(600, 86, g)
for a in range(1, 10):
    for b in range(1, 10):
        ab, ba = 10 * a + b, 10 * b + a
        assert ab + ba == 11 * (a + b) and ab - ba == 9 * (a - b) and int(f'{ab}{ab}') == 101 * ab
e31 = {a + b for a in range(1, 10) for b in range(1, 10) if int((11 * (a + b)) ** .5) ** 2 == 11 * (a + b)}
assert e31 == {11}
e32 = {(11 * (a + b)) / (a + b) + (9 * (a - b)) / (a - b) for a in range(1, 10) for b in range(1, 10) if a != b}
assert e32 == {20}
B3 = kutu(3, 'AB ve BA', 'AB ile BA’nın toplamı 11’in, farkı 9’un katıdır (A, B ≠ 0).',
    S3 + formul('AB + BA = 11(A + B)', 'AB − BA = 9(A − B)', 'ABAB = 101 · AB'),
    ornek(1, 'AB ve BA iki basamaklı. AB + BA bir tam kare ise A + B kaçtır?',
          ['11(A + B) tam kare, A + B ≤ 18', 'A + B = 11 olmalı.'], '11'),
    ornek(2, f"A ≠ B olmak üzere {kesir('AB + BA', 'A + B')} + {kesir('AB − BA', 'A − B')} kaçtır? (A, B ≠ 0)",
          [f"{kesir('11(A + B)', 'A + B')} + {kesir('9(A − B)', 'A − B')} = 11 + 9"], '20'),
    hata('AB − BA', '11(A − B)', '9(A − B)'))

# ================= 4. ABC ve CBA =================
g = [kartlar('ABC', 40, 20), T(203, 49, '−', 24), kartlar('CBA', 232, 20)]
# orta basamaklar götürür
for x0 in (86, 278):
    g.append(L(x0 + 4, 62, x0 + 38, 24, TURUNCU, 2.5))
g += [T(129, 86, '10B − 10B = 0', 14, TURUNCU, 'start'),
      T(420, 49, '= 99A − 99C', 18, MAVI, 'start')]
S4 = svg(590, 94, g)
for n in UC:
    a, b, c = map(int, str(n))
    if a and c:
        m = int(str(n)[::-1])
        assert n - m == 99 * (a - c) and n + m == 101 * (a + c) + 20 * b
e41 = max(n - int(str(n)[::-1]) for n in UC if n % 10)
assert e41 == 792
e42 = {n // 10 % 10 for n in UC if n % 10 and n + int(str(n)[::-1]) == 968}
assert e42 == {8}
B4 = kutu(4, 'ABC ve CBA', 'Farkta ortadaki B yok olur, toplamda 20B olarak kalır (A, C ≠ 0).',
    S4 + formul('ABC − CBA = 99(A − C)', 'ABC + CBA = 101(A + C) + 20B'),
    ornek(1, 'ABC ve CBA üç basamaklı sayılar ise ABC − CBA farkı en çok kaçtır?',
          ['A = 9, C = 1 için A − C = 8', '99 · 8'], '792'),
    ornek(2, 'ABC ve CBA üç basamaklı, ABC + CBA = 968 ise B kaçtır?',
          ['101(A + C) + 20B = 968', 'A + C = 8, 20B = 160'], 'B = 8'),
    hata('ABC + CBA', '101(A + B + C)', '101(A + C) + 20B'))

# ================= 5. Rakam ekleme =================
def kart(x, y, m, w=40, ek=False):
    return hucre(x, y, m, w, 40, 20, '#fdeedd' if ek else ACIK, TURUNCU if ek else MAVI)


g = []
# sağa ekleme
g += [T(150, 16, 'Sağına 4 yaz', 14), kart(105, 28, '3'), kart(149, 28, '6'),
      ok(147, 72, 147, 98), kart(83, 102, '3'), kart(127, 102, '6'), kart(171, 102, '4', ek=True),
      T(150, 166, '36 · 10 + 4', 15, TURUNCU)]
g.append(L(300, 10, 300, 165, KENAR, 1.5))
g += [T(450, 16, 'Soluna 4 yaz', 14), kart(427, 28, '3'), kart(471, 28, '6'),
      ok(471, 72, 471, 98), kart(405, 102, '4', ek=True), kart(449, 102, '3'), kart(493, 102, '6'),
      T(450, 166, '4 · 100 + 36', 15, TURUNCU)]
S5 = svg(600, 174, g)
assert 36 * 10 + 4 == 364 and 4 * 100 + 36 == 436
e51 = [x for x in IKI if int(f'{x}3') - int(f'3{x}') == 216]
assert e51 == [57]
e52 = [x for x in IKI if int(f'1{x}1') == 23 * x]
assert e52 == [77]
B5 = kutu(5, 'Rakam Ekleme', 'Sağa rakam yazınca eski sayı 10 katına çıkar; sola yazınca eski sayı aynen kalır.',
    S5 + formul('Sağa k: 10x + k', '<span>Sola k: k · 10<sup>n</sup> + x &nbsp;(n: x’in basamak sayısı)</span>'),
    ornek(1, 'İki basamaklı x’in sağına 3 yazılan sayı, soluna 3 yazılan sayıdan 216 fazladır. x kaçtır?',
          ['(10x + 3) − (300 + x) = 216', '9x = 513'], 'x = 57'),
    ornek(2, 'İki basamaklı AB’nin iki yanına 1 yazılınca oluşan 1AB1, AB’nin 23 katıdır. AB kaçtır?',
          ['1001 + 10 · AB = 23 · AB', '13 · AB = 1001'], 'AB = 77'),
    hata('x iki basamaklı, soluna 5 yaz', '50 + x', '500 + x'))

# ================= 6. Koşullu rakamlar =================
g = []
for x0, baslik, harf, notlar in ((20, 'En büyük sayı', ['9', '8', '7'], 'büyükten küçüğe'),
                                 (370, 'En küçük sayı', ['1', '0', '2'], 'başa 0 gelmez')):
    g.append(T(x0 + 100, 16, baslik + ' (rakamları farklı)', 13))
    for i, h in enumerate(harf):
        g.append(hucre(x0 + 25 + i * 52, 28, h, 46, 48, 24))
    g.append(T(x0 + 100, 98, notlar, 13, TURUNCU))
g.append(L(295, 10, 295, 100, KENAR, 1.5))
S6 = svg(590, 106, g)
assert max(filter(farkli, UC)) == 987 and min(filter(farkli, UC)) == 102
dort = [int(''.join(p)) for p in permutations('0358') if p[0] != '0']
assert max(dort) - min(dort) == 5472 and max(dort) == 8530 and min(dort) == 3058
e62 = max(n for n in UC if farkli(n) and n % 10 == 3 * (n // 10 % 10))
assert e62 == 926
B6 = kutu(6, 'Koşullu Rakamlar', 'Soldaki basamak en ağırdır: önce koşulu, sonra en soldan rakamları yerleştir.',
    S6 + formul('“En az bir” = tümü − hiç olmayanlar', 'A &gt; B &gt; C: 3 rakam seç, sıra tektir'),
    ornek(1, '0, 3, 5, 8 rakamlarının her biri birer kez kullanılarak yazılan en büyük ve en küçük dört basamaklı sayıların farkı kaçtır?',
          ['En büyük 8530, en küçük 3058', '8530 − 3058'], '5472'),
    ornek(2, 'Rakamları farklı, birler basamağı onlar basamağının 3 katı olan en büyük üç basamaklı sayı kaçtır?',
          ['(onlar, birler): (1,3), (2,6), (3,9)', 'Yüzler 9 iken en büyüğü seç.'], '926'),
    hata('0, 4, 7 birer kez: en küçük üç basamaklı sayı', '047', '407'))

# ================= 7. Rakam sayısı =================
g = []
for x0, w, aralik, adet, top in ((10, 110, '1 – 9', '9 sayı × 1', '9 rakam'),
                                 (130, 190, '10 – 99', '90 sayı × 2', '180 rakam'),
                                 (330, 270, '100 – 999', '900 sayı × 3', '2700 rakam')):
    g += [T(x0 + w / 2, 18, aralik, 15), R(x0, 28, w, 38), T(x0 + w / 2, 52, adet, 14, MAVI),
          T(x0 + w / 2, 87, top, 14, TURUNCU)]
S7 = svg(610, 94, g)
yaz_ = lambda a, b: ''.join(map(str, range(a, b + 1)))
assert (len(yaz_(1, 9)), len(yaz_(10, 99)), len(yaz_(100, 999))) == (9, 180, 2700)
assert yaz_(1, 60)[50 - 1] == '3'
assert yaz_(1, 100).count('5') == 20
assert sum(map(int, str(10 ** 12 - 1))) == 9 * 12
B7 = kutu(7, 'Rakam Sayısı', 'Sayıları basamak sayısına göre grupla; adet = son − ilk + 1.',
    S7 + formul('<span>10<sup>n</sup> − 1 = 99…9 → rakamlar toplamı 9n</span>'),
    ornek(1, '123456789101112…60 sayısında soldan 50. rakam kaçtır?',
          ['50 − 9 = 41 = 20 · 2 + 1', 'İki basamaklıların 21.’si 30, ilk rakamı'], '3'),
    ornek(2, '1’den 100’e kadar sayılar yazılırken 5 rakamı kaç kez kullanılır?',
          ['Birlerde 10 kez (5, 15, …, 95)', 'Onlarda 10 kez (50, …, 59)'], '20'),
    hata('10’dan 99’a kadar kaç sayı var?', '99 − 10 = 89', '99 − 10 + 1 = 90'))


# ================= 8. İşlemde basamaklar =================
def sutun(x, y, metin, renk=LACIVERT):
    """Sağa yaslı rakam sütunu: x, birler sütununun merkezi."""
    return ''.join(T(x - i * 22, y, c, 20, renk) for i, c in enumerate(reversed(metin)))


assert 68 + 57 == 125 and 46 * 23 == 46 * 3 + 46 * 20 == 1058
g = [T(110, 14, 'Toplamada elde', 13),
     T(128, 34, '1', 13, TURUNCU), sutun(150, 60, '68'), sutun(150, 88, '57'), T(80, 88, '+', 20),
     L(70, 99, 164, 99), sutun(150, 126, '125', MAVI),
     L(250, 10, 250, 180, KENAR, 1.5),
     T(430, 14, 'Çarpmada kaydırma', 13), sutun(460, 42, '46'), sutun(460, 70, '23'), T(380, 70, '×', 20),
     L(368, 80, 474, 80), sutun(460, 106, '138'), sutun(438, 132, '92'), T(380, 132, '+', 20),
     L(368, 143, 474, 143), sutun(460, 170, '1058', MAVI),
     T(486, 106, '46 · 3', 13, GRI, 'start'), T(486, 132, '46 · 20', 13, TURUNCU, 'start')]
S8 = svg(560, 180, g)
e81 = {(a, b) for a in range(10) for b in range(10) if 3 * (40 + a) == 101 + 10 * b}
assert e81 == {(7, 4)}
e82 = [x * 34 for x in range(1, 10000) if x * 3 + x * 4 == 406]
assert e82 == [1972]
B8 = kutu(8, 'Toplama ve Çarpma', 'İşleme birlerden başla; eldeyi sola taşı, onlar satırını bir basamak kaydır.',
    S8,
    ornek(1, '4A + 4A + 4A = 1B1 ise A + B kaçtır? (4A iki, 1B1 üç basamaklı)',
          ['3 · A’nın son rakamı 1: A = 7', '3 · 47 = 141, B = 4'], 'A + B = 11'),
    ornek(2, 'Bir sayı 34 ile çarpılırken satırlar kaydırılmadan toplanınca 406 bulunuyor. Doğru sonuç kaçtır?',
          ['3x + 4x = 406, x = 58', '58 · 34'], '1972'),
    hata('46 · 23 işleminde ikinci satır', '46 · 2 = 92', '46 · 20 = 920'))

yaz(D, PID, 'Sayı Basamakları', 'Sayı Basamakları – Konu Özeti',
    ['Basamak değeri', 'Çözümleme', 'AB ve BA', 'ABC ve CBA', 'Rakam ekleme', 'Koşullu rakamlar', 'Rakam sayısı', 'Toplama ve çarpma'],
    '', 'SAYI BASAMAKLARI', [[B1, B2], [B3, B4], [B5, B6], [B7, B8]], sinav='TYT')
