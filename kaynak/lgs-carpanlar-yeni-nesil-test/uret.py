"""8. Sınıf (LGS) Çarpanlar ve Katlar yeni nesil test (20 soru, 4 şık). Kullanım: python3 uret.py  ->  test.html
Her cevap sorunun verilerinden kodla yeniden hesaplanır; dört şıktan yalnız birinin doğru olduğu assert ile denetlenir."""
import os, sys
from collections import Counter
from fractions import Fraction as Q
from math import cos, gcd, pi, sin
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.dont_write_bytecode = True
from ayt_ozet import TEMALAR, kesir

PID = 'lgs-carpanlar-ve-katlar-yeni-nesil-test'
K, KK, DOLGU, ACIK, KOYU = '#007A91', '#00525F', '#d4eef2', '#ecf9fb', '#222'


def p(a, n):
    return f'<span class="us">{a}<sup>{str(n).replace("-", "−")}</sup></span>'


def bil(a, n):
    return f'<span class="us">{a} · {p(10, n)}</span>'


def v(a, n):
    """a·10ⁿ değerinin tam (kesirli) karşılığı; a: '7,5' gibi."""
    return Q(str(a).replace(',', '.')) * Q(10) ** n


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


def asallar(n):
    return [d for d in bol(n) if asal(d)]


def ekok(a, b):
    return a * b // gcd(a, b)


def sayi(*v):
    return [(str(x), x) for x in v]


def kart(x, y, m, w=88, h=48, boy=20, dolgu='#fff'):
    return dik(x, y, w, h, dolgu, KK, 1.8, 9) + yazi(x + w / 2, y + h / 2 + boy * .36, m, boy)


# ===== 1 çarpan kartları =====
kartlar = (6, 9, 12, 14, 16, 32)
ekle('Aşağıdaki kartlarda altı sayı yazılıdır.',
     svg(300, 116, *[kart(10 + (i % 3) * 96, 6 + (i // 3) * 56, m) for i, m in enumerate(kartlar)]),
     'Kartlardan kaçında 48’in bir çarpanı yazılıdır?', sayi(2, 3, 4, 5), sum(1 for m in kartlar if 48 % m == 0),
     '48’i kalansız bölenler 6, 12 ve 16’dır: 3 kart.')

# ===== 2 kapalı çarpanlar =====
serit = [1, 2, 3, '▲', 11, '■', 33, 66]
kapali = sorted(set(bol(66)) - {x for x in serit if isinstance(x, int)})
assert len(kapali) == 2 and len(bol(66)) == len(serit)
ekle('66’nın pozitif çarpanları küçükten büyüğe yazılmış, ikisinin üzeri şekillerle kapatılmıştır.',
     svg(320, 46, *[dik(4 + i * 39.2, 4, 37, 38, DOLGU if isinstance(m, int) else '#ffe6a8', KK, 1.5)
                    + yazi(22.5 + i * 39.2, 29, str(m), 16) for i, m in enumerate(serit)]),
     '▲ + ■ kaçtır?', sayi(17, 25, 28, 39), sum(kapali), '▲ = 6 ve ■ = 22 olur; toplamları 28’dir.')

# ===== 3 balonlar =====
balon = (21, 23, 27, 31, 33, 39)
g = []
for i, m in enumerate(balon):
    x, y = 30 + i * 52, 34 + (i % 2) * 16
    g.append(cz(x, y + 26, 160, 128, '#7fb3bd', 1) + daire(x, y, 24, DOLGU if i % 2 else '#ffe6a8') + yazi(x, y + 6, str(m), 17))
ekle('Balonların üzerine sayılar yazılmıştır.', svg(320, 132, *g), 'Üzerinde asal sayı yazan balonlardaki sayıların toplamı kaçtır?',
     sayi(54, 60, 75, 87), sum(m for m in balon if asal(m)), 'Asal olanlar 23 ve 31’dir: 23 + 31 = 54.')

# ===== 4 kilit şifresi =====
s4 = svg(220, 134, f'<path d="M70 58V46a40 40 0 0 1 80 0V58" fill="none" stroke="{KK}" stroke-width="10"/>',
         dik(40, 56, 140, 74, DOLGU, KK, 2, 12), *[kart(52 + i * 40, 70, '?', 36, 44, 22) for i in range(3)])
ekle('Kilidin üç basamaklı şifresi, 140’ın farklı asal çarpanları soldan sağa küçükten büyüğe yazılarak oluşturulmuştur.', s4,
     'Kilidin şifresi kaçtır?', sayi(235, 257, 357, 457), int(''.join(map(str, asallar(140)))), '140 = 2² · 5 · 7; şifre 257’dir.')


# ===== 5 üslü yazım =====
def us_bul(n, p_):
    a = 0
    while n % p_ == 0:
        n //= p_
        a += 1
    return a


assert 2 ** us_bul(504, 2) * 3 ** us_bul(504, 3) * 7 == 504
ekle('504 sayısı asal çarpanlarının çarpımı biçiminde yazılmıştır.',
     '<div class="ifade">504 = 2<sup>a</sup> · 3<sup>b</sup> · 7</div>', 'a + b kaçtır?',
     sayi(2, 3, 4, 5), us_bul(504, 2) + us_bul(504, 3), '504 = 2³ · 3² · 7; a + b = 3 + 2 = 5')

# ===== 6 sayı makinesi =====
s6 = svg(320, 100, dik(96, 14, 128, 72, DOLGU, KK, 2, 14), yazi(160, 46, 'SAYI', 15), yazi(160, 68, 'MAKİNESİ', 15),
         kart(6, 28, '110', 60, 44), cz(68, 50, 92, 50, KOYU, 2), f'<path d="M96 50l-10 -5v10z" fill="#222"/>',
         cz(224, 50, 248, 50, KOYU, 2), f'<path d="M254 50l-10 -5v10z" fill="#222"/>', kart(256, 28, '?', 58, 44))
ekle('Bu makine, içine atılan sayının en küçük asal çarpanı ile en büyük asal çarpanını toplayıp dışarı verir.', s6,
     '110 atılırsa makineden hangi sayı çıkar?', sayi(7, 10, 13, 16), min(asallar(110)) + max(asallar(110)),
     '110 = 2 · 5 · 11; 2 + 11 = 13')

# ===== 7 sayı piramidi (alt sıradan yukarı: önce EKOK, sonra EBOB) =====
def kutucuk(x, y, m, dolgu='#fff'):
    return kart(x, y, m, 82, 40, 18, dolgu)


s7 = svg(300, 146, kutucuk(109, 4, '?', '#ffe6a8'), kutucuk(64, 52, ''), kutucuk(154, 52, ''),
         kutucuk(19, 100, '4'), kutucuk(109, 100, '6'), kutucuk(199, 100, '9'))
ekle('Ortadaki her kutuya altındaki iki sayının EKOK’u, en üstteki kutuya ise altındaki iki sayının EBOB’u yazılacaktır.', s7,
     '“?” yerine hangi sayı yazılır?', sayi(6, 12, 18, 36), gcd(ekok(4, 6), ekok(6, 9)),
     'EKOK(4, 6) = 12, EKOK(6, 9) = 18; EBOB(12, 18) = 6')

# ===== 8 forma numarası (senaryo) =====
s8 = svg(220, 128, cok([(72, 8), (92, 8), (110, 20), (128, 8), (148, 8), (188, 36), (170, 60), (154, 50), (154, 122),
                        (66, 122), (66, 50), (50, 60), (32, 36)], DOLGU, KK, 2), yazi(110, 90, '??', 36))
forma = max(n for n in range(10, 100) if asallar(n) == [2, 3])
ekle('Deniz’in forma numarası iki basamaklıdır. Bu sayının asal çarpanları yalnız 2 ve 3’tür.', s8,
     'Forma numarası en çok kaç olabilir?', sayi(81, 84, 90, 96), forma,
     '96 = 2<sup>5</sup> · 3. 97 asaldır; 98 = 2 · 7², 99 = 3² · 11 koşula uymaz.', senaryo=True)

# ===== 9 buketler (senaryo) =====
def cicek(x, y, renk):
    return (cz(x, y, x, y + 34, '#12894f', 3)
            + ''.join(daire(x + 9 * cos(2 * pi * i / 5), y + 9 * sin(2 * pi * i / 5), 7, renk, KK, 1) for i in range(5))
            + daire(x, y, 5, '#fff', KK, 1))


s9 = svg(300, 88, cicek(70, 20, '#f4a3a3'), yazi(70, 80, '36 gül', 15), cicek(220, 20, '#ffd58a'), yazi(220, 80, '48 karanfil', 15))
ekle('Bir çiçekçi güllerin ve karanfillerin tamamıyla birbirinin aynısı olan, en çok sayıda buket hazırlayacaktır.', s9,
     'Bir bukette toplam kaç çiçek olur?', sayi(6, 7, 12, 14), 36 // gcd(36, 48) + 48 // gcd(36, 48),
     'EBOB(36, 48) = 12 buket; her bukette 3 gül + 4 karanfil = 7 çiçek', senaryo=True)

# ===== 10 aralarında asal çift =====
ciftler = [(14, 35), (18, 27), (22, 35), (24, 39)]
ekle('Her kutuda bir sayı çifti verilmiştir.',
     svg(312, 58, *[kart(4 + i * 78, 6, f'{a} – {b}', 72, 46, 14) for i, (a, b) in enumerate(ciftler)]),
     'Hangi kutudaki sayılar aralarında asaldır?', [(f'{a} – {b}', gcd(a, b) == 1) for a, b in ciftler], True,
     '22 = 2 · 11 ve 35 = 5 · 7’nin 1’den başka ortak böleni yoktur.', sirali=False)

# ===== 11 çark dilimleri =====
dilim = (3, 5, 9, 12, 13, 15, 21, 25)
g = [daire(110, 108, 100, ACIK, KK, 2)]
for i, m in enumerate(dilim):
    a = 2 * pi * i / 8
    g.append(cz(110, 108, 110 + 100 * cos(a), 108 + 100 * sin(a), KK, 1.2))
    g.append(yazi(110 + 68 * cos(a + pi / 8), 108 + 68 * sin(a + pi / 8) + 6, str(m), 17))
g.append(daire(110, 108, 22, '#ffe6a8') + yazi(110, 114, '20', 17))
ekle('Şekildeki çarkın dilimlerinde sayılar, ortasında 20 sayısı yazılıdır.', svg(220, 214, *g),
     'Kaç dilimdeki sayı 20 ile aralarında asaldır?', sayi(4, 5, 6, 7), sum(1 for m in dilim if gcd(m, 20) == 1),
     '20 = 2² · 5; 2 ve 5’e bölünmeyenler 3, 9, 13, 21: 4 dilim')


# ===== 12 sinema koltukları (senaryo) =====
def koltuk(x, y, m):
    return dik(x, y, 40, 30, DOLGU, KK, 1.5, 9) + dik(x - 3, y + 25, 46, 11, '#b9dfe6', KK, 1.5, 4) + yazi(x + 20, y + 20, m, 14)


s12 = svg(316, 46, *[koltuk(8 + i * 52, 4, m) for i, m in enumerate(('1', '2', '3', '…', '99', '100'))])
ekle('Bir salonda 1’den 100’e kadar numaralı koltuklar vardır. Numarası hem 6’nın hem de 9’un katı olan koltuklara hediye bırakılacaktır.',
     s12, 'Kaç hediye gerekir?', sayi(2, 3, 4, 5), sum(1 for n in range(1, 101) if n % 6 == 0 and n % 9 == 0),
     'EKOK(6, 9) = 18; 18, 36, 54, 72, 90: 5 hediye', senaryo=True)

# ===== 13 lambalı yol (senaryo) =====
s13 = svg(316, 150, f'<path d="M30 30H260V126" fill="none" stroke="#b9c9cc" stroke-width="12" stroke-linejoin="round"/>',
          *[daire(x, y, 8, '#ffd58a', KK, 2) for x, y in ((30, 30), (260, 30), (260, 126))],
          yazi(145, 62, '84 m', 16), yazi(248, 84, '60 m', 16, KK, 'end'))
ekle('Şekildeki yola eşit aralıklarla lamba dikilecektir. İşaretli üç noktada mutlaka lamba olacaktır.', s13,
     'En az kaç lamba gerekir?', sayi(12, 13, 14, 24), 84 // gcd(84, 60) + 60 // gcd(84, 60) + 1,
     'EBOB(84, 60) = 12 m; 7 + 5 = 12 aralık, 13 lamba', senaryo=True)

# ===== 14 en küçük çarpan =====
s14 = svg(320, 112, kart(18, 8, '84', 66, 44), yazi(104, 37, '·', 26), dik(124, 8, 66, 44, '#ffe6a8', KK, 2, 9),
          yazi(157, 38, '?', 22), yazi(210, 37, '=', 22), kart(232, 8, '■', 70, 44),
          kart(62, 66, '8’in katı', 94, 38, 14, ACIK), kart(166, 66, '9’un katı', 94, 38, 14, ACIK))
ekle('84 sayısı bir doğal sayıyla çarpılıyor. Sonucun hem 8’in hem de 9’un katı olması isteniyor.', s14,
     'Sarı kutuya yazılabilecek en küçük doğal sayı kaçtır?', sayi(2, 3, 6, 12),
     next(k for k in range(1, 100) if 84 * k % 8 == 0 and 84 * k % 9 == 0),
     '84 = 2² · 3 · 7; 8 = 2³ için bir 2, 9 = 3² için bir 3 eksiktir: 2 · 3 = 6')

# ===== 15 çarpım bulmacası =====
g = []
for x, y, m in ((60, 8, 'a'), (130, 8, 'b'), (60, 70, 'c'), (130, 70, 'd')):
    g.append(dik(x, y, 62, 54, '#fff', KK, 2, 8) + yazi(x + 31, y + 34, m, 20))
for x, y, m in ((206, 8, '14'), (206, 70, '15'), (60, 132, '6'), (130, 132, '35')):
    g.append(dik(x, y, 62, 54 if x > 200 else 40, '#ffe6a8', '#a86400', 1.5, 8) + yazi(x + 31, y + (34 if x > 200 else 27), m, 19))
coz15 = [(a, b, c, d) for a in range(2, 36) for b in range(2, 36) for c in range(2, 36) for d in (15 // c if c <= 15 and 15 % c == 0 else 0,)
         if d > 1 and a * b == 14 and a * c == 6 and b * d == 35]
assert coz15 == [(2, 7, 3, 5)]
ekle('a, b, c, d 1’den büyük doğal sayılardır. Sarı kutularda, bulunduğu satırdaki ya da sütundaki iki sayının çarpımı yazılıdır.',
     svg(320, 178, *g), 'b + c kaçtır?', sayi(10, 12, 14, 16), coz15[0][1] + coz15[0][2],
     'a, hem 14’ün hem 6’nın çarpanıdır: a = 2. Buradan b = 7, c = 3, d = 5; b + c = 10')

# ===== 16 üsleri bulma =====
us16 = [(a, b) for a in range(1, 10) for b in range(1, 10)
        if gcd(2 ** a * 3, 2 ** 3 * 3 ** b) == 12 and ekok(2 ** a * 3, 2 ** 3 * 3 ** b) == 72]
assert us16 == [(2, 2)]
ekle('A ve B sayıları için <b>EBOB(A, B) = 12</b> ve <b>EKOK(A, B) = 72</b>’dir.',
     '<div class="ifade">A = 2<sup>a</sup> · 3<br>B = 2<sup>3</sup> · 3<sup>b</sup></div>', 'a + b kaçtır?',
     sayi(1, 2, 3, 4), sum(us16[0]), '12 = 2² · 3 olduğundan a = 2; 72 = 2³ · 3² olduğundan b = 2; a + b = 4')

# ===== 17 noktaları birleştirme =====
nokta = (4, 9, 10, 15, 7)
g = []
for i, m in enumerate(nokta):
    a = -pi / 2 + 2 * pi * i / 5
    g.append(daire(150 + 78 * cos(a), 90 + 70 * sin(a), 20, DOLGU) + yazi(150 + 78 * cos(a), 96 + 70 * sin(a), str(m), 17))
ekle('Aralarında asal olan her iki sayının arasına bir doğru parçası çizilecektir.', svg(300, 170, *g),
     'Toplam kaç doğru parçası çizilir?', sayi(6, 7, 8, 9),
     sum(1 for i, x in enumerate(nokta) for y in nokta[i + 1:] if gcd(x, y) == 1),
     '4–9, 4–15, 4–7, 9–10, 9–7, 10–7, 15–7: 7 doğru parçası')

# ===== 18 artan kalem ve silgi (senaryo) =====
g = []
for x, m, ad, art in ((20, '47', 'kalem', '5 kalem'), (180, '62', 'silgi', '2 silgi')):
    g.append(dik(x, 8, 120, 56, DOLGU, KK, 2, 10) + yazi(x + 60, 43, f'{m} {ad}', 17) + yazi(x + 60, 86, f'artan: {art}', 14, '#8a5a00'))
ekle('Bir öğretmen kalem ve silgileri öğrencilerine eşit olarak dağıtınca 5 kalem ve 2 silgi artıyor.', svg(320, 94, *g),
     'Bu koşula uyan en çok öğrenci sayısı kaçtır?', sayi(6, 12, 15, 21),
     max(n for n in range(1, 63) if 47 % n == 5 and 62 % n == 2),
     '47 − 5 = 42, 62 − 2 = 60; EBOB(42, 60) = 6', senaryo=True)

# ===== 19 bilinmeyen x =====
s19 = svg(316, 66, cz(8, 26, 308, 26, KOYU, 1.8), cz(58, 17, 58, 35, KOYU, 2), cz(258, 17, 258, 35, KOYU, 2),
          daire(158, 26, 9, '#ffe6a8'), yazi(158, 58, 'x', 18), yazi(58, 58, '30', 16), yazi(258, 58, '60', 16))
ekle('30 ile 60 arasındaki x doğal sayıları için <b>EBOB(x, 24) = 8</b> eşitliği sağlanıyor.', s19,
     'x’in alabileceği değerlerin toplamı kaçtır?', sayi(72, 96, 128, 176), sum(x for x in range(31, 60) if gcd(x, 24) == 8),
     '8’in katları 32, 40, 48, 56; EBOB(48, 24) = 24 olduğundan 32 + 40 + 56 = 128')


# ===== 20 kalem paketleri (senaryo) =====
def paket(x, adet):
    return (dik(x, 30, adet * 7 + 10, 62, DOLGU, KK, 2, 6)
            + ''.join(dik(x + 6 + i * 7, 12, 5, 34, '#ffd58a', KK, 1) for i in range(adet))
            + yazi(x + (adet * 7 + 10) / 2, 76, f'{adet}’li', 15))


ekle('Bir kurs, 12’li ve 18’li kalem paketlerinden alacaktır. İki paket türünden eşit sayıda kalem ve toplamda 100’den fazla kalem alınacaktır.',
     svg(300, 98, paket(30, 12), paket(160, 18)), 'En az kaç paket alınmalıdır?', sayi(5, 6, 8, 10),
     next(t // 2 // 12 + t // 2 // 18 for t in range(101, 1000) if t % 2 == 0 and t // 2 % 12 == 0 and t // 2 % 18 == 0),
     'Her türden 36’nın katı kadar kalem olur; 72 + 72 = 144. 72 : 12 + 72 : 18 = 10 paket', senaryo=True)


# ---------- denetim ----------
assert len(SORU) == 20
senaryolu = [i for i, z in enumerate(SORU, 1) if z['senaryo']]
assert 6 <= len(senaryolu) <= 7, senaryolu
anahtar = ''.join(z['harf'] for z in SORU)
assert Counter(anahtar) == Counter(A=5, B=5, C=5, D=5), Counter(anahtar)
assert not any(anahtar[i] == anahtar[i + 1] == anahtar[i + 2] for i in range(18)), anahtar


# ---------- sayfa ----------
SUTUN = ((12, 13), (14, 15), (16, 17, 18), (19, 20))  # 3. ve 4. sayfanın sütunları


def soru(n, z):
    k = 2 if n == 10 else 4
    sekil = z['sekil']
    if n >= 12 and sekil.startswith('<svg'):
        w = int(sekil.split('width="')[1].split('"')[0])
        h = int(sekil.split('height="')[1].split('"')[0])
        o = min(1.22, 318 / w, 215 / h)
        sekil = sekil.replace(f'width="{w}" height="{h}"', f'width="{w * o:.0f}" height="{h * o:.0f}"', 1)
    return (f'<div class="soru"><span class="no">{n}</span><p>{z["metin"]}</p>{sekil}<p>{z["sor"]}</p>'
            f'<div class="siklar" style="grid-template-columns:repeat({k},1fr)">'
            + ''.join(f'<div class="sik"><b>{h})</b> {o}</div>' for h, o in zip('ABCD', z['sik'])) + '</div></div>')


sorular = ''.join(soru(i, z) for i, z in enumerate(SORU[:11], 1))
sorular += ''.join('<div class="dol">' + ''.join(soru(i, SORU[i - 1]) for i in grup) + '</div>' for grup in SUTUN)
tablo = ('<table class="anahtar">' + ''.join(
    '<tr>' + ''.join(f'<th>{i + j + 1}</th>' for j in range(10)) + '</tr><tr>'
    + ''.join(f'<td>{SORU[i + j]["harf"]}</td>' for j in range(10)) + '</tr>' for i in (0, 10)) + '</table>')
cozumler = ''.join(f'<div class="cozum"><b>{i}.</b> {z["cozum"]}</div>' for i, z in enumerate(SORU, 1))

CSS = TEMALAR['lgs'] + '''
.serit{background:var(--mz1);border-left-color:var(--mavi)}
.sorular{column-rule-color:#c4e3e8;font-size:13.5px;line-height:1.45;height:auto}
.dol{height:925px;display:flex;flex-direction:column;justify-content:space-between;break-inside:avoid}
.soru{margin:0;padding-bottom:22px}.soru p{margin:0 0 6px}
.soru svg{display:block;margin:6px auto 9px}
.dol .soru{padding-bottom:0}
.siklar{margin-top:8px;gap:8px 6px;font-size:14.5px}
.sik{white-space:nowrap}
.us{white-space:nowrap}
sup{font-size:.74em}
.ifade{text-align:center;font-size:19px;font-weight:700;color:var(--lacivert);background:var(--mz1);border:1px solid var(--kenar);border-radius:9px;padding:13px 6px;margin:6px 0 9px}
.anahtar{width:calc(100% - 2px)!important}.anahtar th,.anahtar td{border-color:#8fc6cf}
.cozumler{font-size:12.8px;line-height:19px}.cozum{margin-bottom:9px}
body>.serit,body>.bolum,.baslik-kutusu{margin-right:2px}
'''
H = ('<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8">'
     '<meta name="ust-yazi" content="8. Sınıf Matematik • Çarpanlar ve Katlar"><meta name="tema" content="lgs">'
     f'<meta name="qr" content="https://pdf.mustafaktoriyel.com/k/{PID}/">'
     f'<link rel="stylesheet" href="../sablon.css"><title>Çarpanlar ve Katlar – Yeni Nesil Test</title><style>{CSS}</style></head><body>'
     '<div class="baslik-kutusu"><img class="logo-tam" src="../logo-tam.png" alt="mustafaktoriyel"><div><h1>8. Sınıf Matematik<br>'
     'Çarpanlar ve Katlar – Yeni Nesil Test</h1><div class="alt">Çarpanlar&nbsp;• Asal çarpanlar&nbsp;• EBOB&nbsp;• '
     'EKOK&nbsp;• Problemler&nbsp;• Aralarında asal</div></div></div>'
     '<div class="bilgi"><span class="a">Adı Soyadı:</span><span class="b">Sınıf:</span><span class="c">No:</span><span class="d">Süre: 30 dk</span></div>'
     '<div class="serit">Bu test <b>20 sorudan</b> oluşmaktadır. Her sorunun yalnızca bir doğru cevabı vardır. '
     'Önce <b>Çarpanlar ve Katlar Konu Özetini</b> gözden geçirmen önerilir.</div>'
     f'<div class="bolum">ÇARPANLAR VE KATLAR <span class="t">(Sorular 1–20)</span></div><div class="sorular">{sorular}</div>'
     f'<div style="break-before:page"></div><div class="bolum">CEVAP ANAHTARI</div>{tablo}'
     f'<div class="bolum">KISA ÇÖZÜMLER</div><div class="cozumler">{cozumler}</div></body></html>')
with open(os.path.join(D, 'test.html'), 'w', encoding='utf-8') as f:
    f.write(H)
print(anahtar, 'senaryolu:', senaryolu)
