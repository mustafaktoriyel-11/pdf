"""TYT Sayı Basamakları konu özeti (yeni düzen: sayfa başına bir konu). Kullanım: python3 uret.py -> konu-ozeti.html"""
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


# ===== yeni düzen: sayfa başına bir konu (kaynak/DEVIR-OZET-YENILEME.md) =====
import sys, itertools
from fractions import Fraction as Q
sys.path.insert(0, os.path.join(D, '..', 'ortak')); sys.dont_write_bytecode = True
import ayt_ozet as A
import ozet_yeni as YN
RENK = {'#0f5c3a': '#0b1a7a', '#1b8a5a': '#1e3fd8', '#8fd0ae': '#aebcf5', '#edf8f2': '#eef1ff', '#d4efe1': '#dfe5ff',
        '#cdebdc': '#dfe5ff', '#cfd8d3': '#d5d9ea', '#9cc7b3': '#a9b5e8', '#12894f': '#1e3fd8'}
def boya(s):
    for a, b in RENK.items():
        s = s.replace(a, b)
    return s.replace('<b style="color:#1e3fd8">✓', '<b style="color:#12894f">✓')
KUTU = {}
def ornek(no, soru, cozum, cevap):
    return (f'<div class="h"><b class="et">Örnek {no}</b><p>{soru}</p><div class="y">'
            + ''.join(f'<div>{c}</div>' for c in cozum) + f'<div class="cv">{cevap}</div></div></div>')
def hata(durum, yanlis, dogru):
    return (durum, yanlis, dogru)
def _kaydet(no, ad, kural, ust, o1, o2, h):
    KUTU[no] = (ad, kural, ust, o1, o2, h)
    return ''

RENK.clear()
def kutu(no, ad, kural, ust, o1, o2, h):
    return _kaydet(no, ad, kural, ust, o1, o2, h)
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


if 8 not in KUTU:
    d = B8[B8.index('<div class="dort">'):]
    while d.count('</div>') > d.count('<div'):
        d = d[:d.rfind('</div>')]
    KUTU[8] = ('Sık Tuzaklar', 'Bu dört tuzağa sınavda çok düşülür; ✗ yanlış, ✓ doğru.', d, '', '', None)
def sayfa(n, neden, dene, nedeni='', on=''):
    ad, kural, ust, o1, o2, h = KUTU[n]
    alt = YN.denemeler(*dene)
    if h:
        alt += YN.sik_hata(h[0], nedeni, h[1], h[2])
    return A.kutu(n, ad, kural, on + boya(ust) + YN.neden(neden), boya(o1), boya(o2), alt)

# ---------- cevap denetimi (Sen dene) ----------

I = range(10,100)
assert 700+70+3 == 773 and 7000+70 == 7070 and 200-30 == 170 and 5000+300+40 == 5340
assert {Q(n%10, n//10) for n in I if n == 7*sum(divmod(n,10))} == {Q(1,2)}
assert {n//100 for n in range(100,1000) if n - n%100 == 600} == {6}
r = lambda n: int(str(n)[::-1])
assert {sum(divmod(n,10)) for n in I if n % 10 and n + r(n) == 154} == {14}
assert {n//10 - n%10 for n in I if n % 10 and n - r(n) == 54} == {6} and sum(1 for n in I if n % 10 and n - r(n) == 36) == 5
U = [n for n in range(100,1000) if n % 10]
assert {n//100 - n%10 for n in U if n - r(n) == 396} == {4}
assert {n + r(n) for n in U if n//100 + n%10 == 9 and n//10%10 == 5} == {1009}
assert {(n//100)*(n%10) for n in U if n - r(n) == 297 and n//100 + n%10 == 11} == {28}
assert [n for n in I if 10*n - n == 378] == [42]
assert len(list(itertools.permutations('1234',2))) == 12 and min(n for n in range(100,1000) if str(n)[0] > str(n)[1] > str(n)[2]) == 210
assert sum('7' in str(n) for n in I) == 18
rk = lambda n: sum(len(str(i)) for i in range(1,n+1))
assert rk(30) == 51 and rk(120) == 252 and rk(136) == 300
assert {a+b for a in range(1,10) for b in range(10) if a != b and b != 7 and 3*(10*a+b) == 70+b} == {7}
assert 5*36 == 180 and 215 % 5 == 0 and 215//5 == 43 and 43*23 == 989

EKCSS = """<style>.ust-k svg{display:block;margin:0 auto;max-width:100%}.ust-k .ip{margin:0 8px;text-align:center;font-size:13px;line-height:19px;background:var(--mz1);border-radius:6px;padding:4px 10px}.ust-k .tb{margin:0 auto}.ust-k .tb td,.ust-k .tb th{border-color:var(--kenar);height:23px;padding:1px 14px;font-size:13px}.ust-k .tb td:last-child{font-weight:700;color:var(--lacivert)}.dort{display:grid;grid-template-columns:1fr 1fr;align-self:stretch}.tz{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:4px;text-align:center;padding:8px 10px;font-size:13px}.tz:nth-child(odd){border-right:1px solid var(--kenar)}.tz:nth-child(n+3){border-top:1px solid var(--kenar)}.tz p{margin:0;line-height:18px}.tz .s{font-weight:700}.tz .nd{color:#4a5280;font-size:11.5px}.tz svg{margin:0}.baslik-kutusu h1{font-size:18px;line-height:25px}.baslik-kutusu .alt{font-size:11px;line-height:15px}</style>"""

S = [
sayfa(1, 'Sayma sistemimiz onluktur: her basamak sağındakinin 10 katı değerindedir.',
  [('4 275 sayısında 2’nin basamak değeri kaçtır?', '200'), ('7 373 sayısındaki 7’lerin basamak değerleri toplamı kaçtır?', '7070'), ('Üç basamaklı bir sayının yüzler basamağı 2 artırılıp onlar basamağı 3 azaltılırsa sayı kaç artar?', '170')],
  'Basamak değeri, rakamın bulunduğu yere göre hesaplanır.'),
sayfa(2, 'Sayıyı basamak değerlerine ayırınca harfler üzerinde toplama ve çıkarma yapabilirsin.',
  [('Şekildeki yüzlük ve birlik blokların gösterdiği sayıya 5 onluk eklenirse hangi sayı elde edilir?<svg width="272" height="66" viewBox="0 0 272 66" style="display:block;margin:3px auto 1px;font-family:inherit"><rect x="10" y="6" width="54" height="54" rx="0" fill="#e9edfb" stroke="#1e3fd8" stroke-width="1.4"/><line x1="15.4" y1="6" x2="15.4" y2="60" stroke="#1e3fd8" stroke-width="0.5"/><line x1="10" y1="11.4" x2="64" y2="11.4" stroke="#1e3fd8" stroke-width="0.5"/><line x1="20.8" y1="6" x2="20.8" y2="60" stroke="#1e3fd8" stroke-width="0.5"/><line x1="10" y1="16.8" x2="64" y2="16.8" stroke="#1e3fd8" stroke-width="0.5"/><line x1="26.200000000000003" y1="6" x2="26.200000000000003" y2="60" stroke="#1e3fd8" stroke-width="0.5"/><line x1="10" y1="22.200000000000003" x2="64" y2="22.200000000000003" stroke="#1e3fd8" stroke-width="0.5"/><line x1="31.6" y1="6" x2="31.6" y2="60" stroke="#1e3fd8" stroke-width="0.5"/><line x1="10" y1="27.6" x2="64" y2="27.6" stroke="#1e3fd8" stroke-width="0.5"/><line x1="37.0" y1="6" x2="37.0" y2="60" stroke="#1e3fd8" stroke-width="0.5"/><line x1="10" y1="33.0" x2="64" y2="33.0" stroke="#1e3fd8" stroke-width="0.5"/><line x1="42.400000000000006" y1="6" x2="42.400000000000006" y2="60" stroke="#1e3fd8" stroke-width="0.5"/><line x1="10" y1="38.400000000000006" x2="64" y2="38.400000000000006" stroke="#1e3fd8" stroke-width="0.5"/><line x1="47.800000000000004" y1="6" x2="47.800000000000004" y2="60" stroke="#1e3fd8" stroke-width="0.5"/><line x1="10" y1="43.800000000000004" x2="64" y2="43.800000000000004" stroke="#1e3fd8" stroke-width="0.5"/><line x1="53.2" y1="6" x2="53.2" y2="60" stroke="#1e3fd8" stroke-width="0.5"/><line x1="10" y1="49.2" x2="64" y2="49.2" stroke="#1e3fd8" stroke-width="0.5"/><line x1="58.6" y1="6" x2="58.6" y2="60" stroke="#1e3fd8" stroke-width="0.5"/><line x1="10" y1="54.6" x2="64" y2="54.6" stroke="#1e3fd8" stroke-width="0.5"/><rect x="72" y="6" width="54" height="54" rx="0" fill="#e9edfb" stroke="#1e3fd8" stroke-width="1.4"/><line x1="77.4" y1="6" x2="77.4" y2="60" stroke="#1e3fd8" stroke-width="0.5"/><line x1="72" y1="11.4" x2="126" y2="11.4" stroke="#1e3fd8" stroke-width="0.5"/><line x1="82.8" y1="6" x2="82.8" y2="60" stroke="#1e3fd8" stroke-width="0.5"/><line x1="72" y1="16.8" x2="126" y2="16.8" stroke="#1e3fd8" stroke-width="0.5"/><line x1="88.2" y1="6" x2="88.2" y2="60" stroke="#1e3fd8" stroke-width="0.5"/><line x1="72" y1="22.200000000000003" x2="126" y2="22.200000000000003" stroke="#1e3fd8" stroke-width="0.5"/><line x1="93.6" y1="6" x2="93.6" y2="60" stroke="#1e3fd8" stroke-width="0.5"/><line x1="72" y1="27.6" x2="126" y2="27.6" stroke="#1e3fd8" stroke-width="0.5"/><line x1="99.0" y1="6" x2="99.0" y2="60" stroke="#1e3fd8" stroke-width="0.5"/><line x1="72" y1="33.0" x2="126" y2="33.0" stroke="#1e3fd8" stroke-width="0.5"/><line x1="104.4" y1="6" x2="104.4" y2="60" stroke="#1e3fd8" stroke-width="0.5"/><line x1="72" y1="38.400000000000006" x2="126" y2="38.400000000000006" stroke="#1e3fd8" stroke-width="0.5"/><line x1="109.80000000000001" y1="6" x2="109.80000000000001" y2="60" stroke="#1e3fd8" stroke-width="0.5"/><line x1="72" y1="43.800000000000004" x2="126" y2="43.800000000000004" stroke="#1e3fd8" stroke-width="0.5"/><line x1="115.2" y1="6" x2="115.2" y2="60" stroke="#1e3fd8" stroke-width="0.5"/><line x1="72" y1="49.2" x2="126" y2="49.2" stroke="#1e3fd8" stroke-width="0.5"/><line x1="120.6" y1="6" x2="120.6" y2="60" stroke="#1e3fd8" stroke-width="0.5"/><line x1="72" y1="54.6" x2="126" y2="54.6" stroke="#1e3fd8" stroke-width="0.5"/><rect x="134" y="6" width="54" height="54" rx="0" fill="#e9edfb" stroke="#1e3fd8" stroke-width="1.4"/><line x1="139.4" y1="6" x2="139.4" y2="60" stroke="#1e3fd8" stroke-width="0.5"/><line x1="134" y1="11.4" x2="188" y2="11.4" stroke="#1e3fd8" stroke-width="0.5"/><line x1="144.8" y1="6" x2="144.8" y2="60" stroke="#1e3fd8" stroke-width="0.5"/><line x1="134" y1="16.8" x2="188" y2="16.8" stroke="#1e3fd8" stroke-width="0.5"/><line x1="150.2" y1="6" x2="150.2" y2="60" stroke="#1e3fd8" stroke-width="0.5"/><line x1="134" y1="22.200000000000003" x2="188" y2="22.200000000000003" stroke="#1e3fd8" stroke-width="0.5"/><line x1="155.6" y1="6" x2="155.6" y2="60" stroke="#1e3fd8" stroke-width="0.5"/><line x1="134" y1="27.6" x2="188" y2="27.6" stroke="#1e3fd8" stroke-width="0.5"/><line x1="161.0" y1="6" x2="161.0" y2="60" stroke="#1e3fd8" stroke-width="0.5"/><line x1="134" y1="33.0" x2="188" y2="33.0" stroke="#1e3fd8" stroke-width="0.5"/><line x1="166.4" y1="6" x2="166.4" y2="60" stroke="#1e3fd8" stroke-width="0.5"/><line x1="134" y1="38.400000000000006" x2="188" y2="38.400000000000006" stroke="#1e3fd8" stroke-width="0.5"/><line x1="171.8" y1="6" x2="171.8" y2="60" stroke="#1e3fd8" stroke-width="0.5"/><line x1="134" y1="43.800000000000004" x2="188" y2="43.800000000000004" stroke="#1e3fd8" stroke-width="0.5"/><line x1="177.2" y1="6" x2="177.2" y2="60" stroke="#1e3fd8" stroke-width="0.5"/><line x1="134" y1="49.2" x2="188" y2="49.2" stroke="#1e3fd8" stroke-width="0.5"/><line x1="182.6" y1="6" x2="182.6" y2="60" stroke="#1e3fd8" stroke-width="0.5"/><line x1="134" y1="54.6" x2="188" y2="54.6" stroke="#1e3fd8" stroke-width="0.5"/><rect x="210" y="49" width="11" height="11" rx="0" fill="#fbe3cc" stroke="#d96a0b" stroke-width="1.4"/><rect x="224" y="49" width="11" height="11" rx="0" fill="#fbe3cc" stroke="#d96a0b" stroke-width="1.4"/><rect x="238" y="49" width="11" height="11" rx="0" fill="#fbe3cc" stroke="#d96a0b" stroke-width="1.4"/><rect x="252" y="49" width="11" height="11" rx="0" fill="#fbe3cc" stroke="#d96a0b" stroke-width="1.4"/></svg>', '354'), ('AB iki basamaklı, AB = 7 · (A + B) ise B’nin A’ya oranı kaçtır?', '1/2'), ('ABC üç basamaklı bir sayı, BC iki basamaklı bir sayı ve ABC − BC = 600 ise A kaçtır?', '6')],
  'AB yazımı çarpım değil, iki basamaklı bir sayıdır.'),
sayfa(3, 'AB + BA = 10A + B + 10B + A = 11A + 11B olur; çıkarınca 9A − 9B kalır.',
  [('AB + BA = 154 ise A + B kaçtır?', '14'), ('AB − BA = 54 ise A − B kaçtır?', '6'), ('Rakamları sıfırdan farklı olan AB sayıları için aşağıdaki işlem veriliyor. Kaç farklı AB sayısı vardır?<svg width="230" height="46" viewBox="0 0 230 46" style="display:block;margin:3px auto 1px;font-family:inherit"><rect x="4" y="4" width="32" height="36" rx="5" fill="#e9edfb" stroke="#1e3fd8" stroke-width="1.4"/><text x="20" y="29" text-anchor="middle" font-size="18" font-weight="700" fill="#0c1a6b">A</text><rect x="40" y="4" width="32" height="36" rx="5" fill="#e9edfb" stroke="#1e3fd8" stroke-width="1.4"/><text x="56" y="29" text-anchor="middle" font-size="18" font-weight="700" fill="#0c1a6b">B</text><rect x="100" y="4" width="32" height="36" rx="5" fill="#e9edfb" stroke="#1e3fd8" stroke-width="1.4"/><text x="116" y="29" text-anchor="middle" font-size="18" font-weight="700" fill="#0c1a6b">B</text><rect x="136" y="4" width="32" height="36" rx="5" fill="#e9edfb" stroke="#1e3fd8" stroke-width="1.4"/><text x="152" y="29" text-anchor="middle" font-size="18" font-weight="700" fill="#0c1a6b">A</text><text x="86" y="29" text-anchor="middle" font-size="18" font-weight="700" fill="#0c1a6b">−</text><text x="202" y="29" text-anchor="middle" font-size="18" font-weight="700" fill="#0c1a6b">= 36</text></svg>', '5')],
  '10A + B − (10B + A) = 9A − 9B.'),
sayfa(4, 'Ters çevirince yüzler ile birler yer değiştirir, onlar yerinde kalır.',
  [('ABC − CBA = 396 ise A − C kaçtır?', '4'), ('A + C = 9 ve B = 5 ise ABC + CBA kaçtır?', '1009'), ('ABC − CBA = 297 ve A + C = 11 ise A · C kaçtır?', '28')],
  'B iki sayıda da onlar basamağındadır: 10B + 10B = 20B.'),
sayfa(5, 'Sağa bir rakam yazınca eski rakamların her biri bir basamak sola kayar, yani 10 katına çıkar.',
  [('x sayısının sağına 7 yazılınca oluşan sayıyı x cinsinden yaz.', '10x + 7'), ('İki basamaklı x’in soluna 4 yazılınca sayı kaç artar?', '400'), ('İki basamaklı bir sayının sağına 0 yazılınca sayı 378 artıyor. Bu sayı kaçtır?', '42')],
  'İki basamaklı sayının soluna yazılan rakam yüzler basamağına gelir.'),
sayfa(6, 'En soldaki basamağa konan rakam sayının büyüklüğünü en çok etkiler.',
  [('1, 2, 3, 4 rakamlarıyla, rakamları farklı kaç iki basamaklı sayı yazılır?', '12'), ('Rakamları soldan sağa azalan üç basamaklı en küçük sayı kaçtır?', '210'), ('En az bir rakamı 7 olan kaç iki basamaklı doğal sayı vardır?', '18')],
  'Sayının başındaki 0 basamak sayılmaz.'),
sayfa(7, '1–9 arasında her sayı 1 rakam, 10–99 arasında her sayı 2 rakamla yazılır; grupları ayrı saymak gerekir.',
  [('1’den 30’a kadar sayılar yan yana yazılırsa kaç rakam kullanılır?', '51'), ('Bir kitabın sayfaları 1’den 120’ye kadar numaralanıyor. Kaç rakam kullanılır?', '252'), ('Sayfa numaralandırmasında 300 rakam kullanılan kitap kaç sayfadır?', '136')],
  'İki uç da sayıldığı için farka 1 eklenir.'),
sayfa(8, 'İkinci çarpanın onlar basamağı 10’larca değer taşır; bu yüzden o satır bir basamak sola kaydırılır.',
  [('Şekildeki toplama işleminde ▲ ve ■ birer rakamdır. ▲ + ■ kaçtır?<svg width="120" height="76" viewBox="0 0 120 76" style="display:block;margin:3px auto 1px;font-family:inherit"><text x="52" y="18" text-anchor="middle" font-size="17" font-weight="700" fill="#0c1a6b">3</text><rect x="66" y="4" width="17" height="17" rx="0" fill="#e9edfb" stroke="#1e3fd8" stroke-width="1.4"/><text x="74.5" y="17" text-anchor="middle" font-size="11" font-weight="700" fill="#1e3fd8">▲</text><text x="20" y="43" text-anchor="middle" font-size="17" font-weight="700" fill="#0c1a6b">+</text><rect x="43" y="29" width="17" height="17" rx="0" fill="#fbe3cc" stroke="#d96a0b" stroke-width="1.4"/><text x="51.5" y="42" text-anchor="middle" font-size="11" font-weight="700" fill="#d96a0b">■</text><text x="74" y="43" text-anchor="middle" font-size="17" font-weight="700" fill="#0c1a6b">7</text><line x1="14" y1="52" x2="92" y2="52" stroke="#0c1a6b" stroke-width="1.8"/><text x="52" y="71" text-anchor="middle" font-size="17" font-weight="700" fill="#0c1a6b">8</text><text x="74" y="71" text-anchor="middle" font-size="17" font-weight="700" fill="#0c1a6b">2</text></svg>', '9'), ('Bir çarpma işleminde çarpanlardan biri 36’dır. Öteki çarpan 5 artırılırsa sonuç kaç artar?', '180'), ('Bir sayı 23 ile çarpılırken satırlar kaydırılmadan toplanınca 215 bulunuyor. Doğru sonuç kaçtır?', '989')],
  'Onlar basamağındaki 2 aslında 20’dir.'),

]
S[0] = EKCSS + S[0]
YN.yaz_ozet(D, PID, 'Sayı Basamakları', ['Basamak değeri', 'Çözümleme', 'AB ve BA', 'ABC ve CBA', 'Rakam ekleme', 'Koşullu rakamlar', 'Rakam sayısı', 'Toplama ve çarpma'], S)
