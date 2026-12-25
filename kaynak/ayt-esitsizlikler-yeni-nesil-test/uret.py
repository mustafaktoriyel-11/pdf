"""AYT Eşitsizlikler testi (30 soru). Kullanım: python3 uret.py -> test.html"""
import os, sys, math
from fractions import Fraction as Fr
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak')); sys.dont_write_bytecode = True
from ayt_test import *

T = Test('ayt-esitsizlikler-yeni-nesil-test', 'Eşitsizlikler',
         ['Özellikler', 'Birinci derece', 'Mutlak değer', 'İkinci derece', 'İşaret tablosu',
          'Sistemler', 'Kök işaretleri', 'Modelleme'], sure=50)

IZ = [Fr(i, 8) for i in range(-400, 401)]          # -50..50, 1/8 adım
TAM = range(-200, 201)


def kume(kosul):
    s = []
    for x in IZ:
        try:
            s.append(bool(kosul(x)))
        except ZeroDivisionError:
            s.append(False)
    return tuple(s)


def tamlar(kosul, a=-200, b=200):
    out = []
    for x in range(a, b + 1):
        try:
            if kosul(Fr(x)):
                out.append(x)
        except ZeroDivisionError:
            pass
    return out


def sayi(*v):
    return [(str(x).replace('-', '−'), x) for x in v]


def kumeler(*p):
    return [(y, kume(k)) for y, k in p]


def yaz_g(g, x, y, m, dx=0, dy=0, renk='#222', boy=12, hiza='middle'):
    g.yazi(x, y, m, renk, boy, hiza, dx, dy)


def eksen(g, x='x', y='y'):
    s = g.svg()
    s = s.replace('>x</text>', f'>{x}</text>')
    if len(y) > 1:          # uzun eksen adı ok ucuna değmesin
        i = s.index('>y</text>'); j = s.rindex('<text x="', 0, i) + 9; k = s.index('"', j)
        s = s[:j] + f'{g.X(0) + 18:g}' + s[k:]
    return s.replace('>y</text>', f'>{y}</text>')


def dogru_ciz(isaretler, parcalar=(), w=300):
    """isaretler: [(x piksel, ad)], parcalar: [(a, b, dolu_a, dolu_b)] (None: sonsuz)."""
    c = Cizim(w, 52)
    y = 22
    c.cizgi(6, y, w - 10, y, '#222', 1.2)
    c.yol(f'M{w-3} {y}l-8-3.6v7.2z', '#222', '#222', 1)
    for x, ad in isaretler:
        c.cizgi(x, y - 6, x, y + 6, '#222', 1.2)
        c.yazi(x, y + 22, ad)
    for a, b, ka, kb in parcalar:
        c.cizgi(a if a is not None else 8, y, b if b is not None else w - 14, y, MAVI, 4.5)
        for x, k in ((a, ka), (b, kb)):
            if x is not None:
                c.daire(x, y, 4.2, MAVI if k else '#fff', MAVI, 1.9)
    return c.svg()


# 1 -------- eşitsizliğin özellikleri
ornek = [Fr(i, 2) for i in range(-10, 11)]
ciftler = [(a, b) for a in ornek for b in ornek if a < b]
dogrular = {i for i, f in enumerate((lambda a, b: a - 5 < b - 5, lambda a, b: -2 * a < -2 * b,
                                     lambda a, b: a * a < b * b), 1) if all(f(a, b) for a, b in ciftler)}
T.soru('a ve b gerçek sayıları için a &lt; b veriliyor. Buna göre' + onculler('a − 5 &lt; b − 5', '−2a &lt; −2b', 'a² &lt; b²')
       + 'ifadelerinden hangileri her zaman doğrudur?',
       [('Yalnız I', dogrular == {1}), ('Yalnız II', dogrular == {2}), ('I ve II', dogrular == {1, 2}),
        ('I ve III', dogrular == {1, 3}), ('I, II ve III', dogrular == {1, 2, 3})], True,
       'Her iki taraftan 5 çıkarmak yönü korur. −2 ile çarpınca yön döner; a = −3, b = 1 için a² &gt; b².')

# 2 -------- aralık
xs = [Fr(-3) + Fr(5 * i, 200) for i in range(1, 200)]      # 0 bu örneklemde var
ys = [Fr(1) + Fr(3 * i, 200) for i in range(1, 200)]
alt_ = min(x * x for x in xs) + 2 * min(ys)
ust_ = max(x * x for x in xs) + 2 * max(ys)
d2 = len([k for k in TAM if 2 < k < 17])      # 0 ≤ x² < 9, 2 < 2y < 8
assert 0 in xs and 2 < alt_ < 3 and 16 < ust_ < 17
T.soru('x ve y gerçek sayıları için −3 &lt; x &lt; 2 ve 1 &lt; y &lt; 4 veriliyor.'
       '<br>Buna göre x² + 2y ifadesinin alabileceği kaç farklı tam sayı değeri vardır?',
       sayi(10, 12, 13, 14, 16), d2, '0 ≤ x² &lt; 9 ve 2 &lt; 2y &lt; 8 → 2 &lt; x² + 2y &lt; 17: 3, …, 16.')

# 3 -------- mutlak değer modeli
kabul = lambda x: Fr(498, 10) <= x <= Fr(502, 10)
ag = [Fr(i, 40) for i in range(-4400, 4401)]
def m3(f):
    return all(bool(f(x)) == kabul(x) for x in ag)
s3 = [('|x − 0,2| ≤ 50', lambda x: abs(x - Fr(1, 5)) <= 50), ('|x − 50| ≤ 0,2', lambda x: abs(x - 50) <= Fr(1, 5)),
      ('|x + 50| ≤ 0,2', lambda x: abs(x + 50) <= Fr(1, 5)), ('|x − 50| ≥ 0,2', lambda x: abs(x - 50) >= Fr(1, 5)),
      ('|x − 49,8| ≤ 0,2', lambda x: abs(x - Fr(498, 10)) <= Fr(1, 5))]
T.soru('Bir fabrikada üretilen vidaların ideal uzunluğu 50 mm’dir. İdeal uzunluktan en fazla 0,2 mm sapan vidalar kabul edilmektedir.'
       '<br>Buna göre kabul edilen vidaların x uzunluğunu (mm) gösteren eşitsizlik aşağıdakilerden hangisidir?',
       [(y, m3(f)) for y, f in s3], True, 'x’in 50’ye uzaklığı en fazla 0,2 olmalı: |x − 50| ≤ 0,2.')

# 4 -------- |2x−5|<7
d4 = len(tamlar(lambda x: abs(2 * x - 5) < 7))
T.soru('|2x − 5| &lt; 7 eşitsizliğini sağlayan kaç farklı x tam sayısı vardır?',
       sayi(3, 4, 5, 6, 7), d4, '−7 &lt; 2x − 5 &lt; 7 → −1 &lt; x &lt; 6: 0, 1, …, 5.')

# 5 -------- taksi grafiği
fa, fb = (lambda x: 30 + 6 * x), (lambda x: 50 + 4 * x)
g = Graf(0, 17, 0, 140, 12, 1.15, pay=30)
g.egri(fa, 0, 17, MAVI); g.egri(fb, 0, 17, TURUNCU)
g.isaret_y(30); g.isaret_y(50)
yaz_g(g, 17, fa(17), 'A', dx=12, dy=4, renk=MAVI, boy=13)
yaz_g(g, 17, fb(17), 'B', dx=12, dy=4, renk=TURUNCU, boy=13)
s5 = kumeler(('x &lt; 5', lambda x: 0 <= x < 5), ('x &lt; 10', lambda x: 0 <= x < 10), ('x &lt; 20', lambda x: 0 <= x < 20),
             ('x &gt; 10', lambda x: x > 10), ('x &gt; 5', lambda x: x > 5))
T.soru('A ve B taksi firmalarının x km’lik yolculuk için aldığı ücretler (TL) aşağıda doğrusal grafiklerle gösterilmiştir. '
       'Açılış ücretleri A’da 30 TL, B’de 50 TL; km başına ücretler A’da 6 TL, B’de 4 TL’dir.',
       s5, kume(lambda x: x >= 0 and fa(x) < fb(x)), '30 + 6x &lt; 50 + 4x → x &lt; 10.',
       sekil=eksen(g, 'km', 'TL'), sor='Buna göre hangi x mesafelerinde A firması daha ucuzdur?')

# 6 -------- alarm
d6 = len([t for t in range(-10, 11) if abs(t - 3) >= 5])
T.soru('Bir soğuk hava deposunda hedef sıcaklık 3 °C’dir. Sıcaklık hedeften 5 °C veya daha fazla saparsa alarm çalmaktadır.'
       '<br>Buna göre −10 °C ile 10 °C arasındaki (her ikisi dâhil) tam sayı sıcaklık değerlerinin kaçında alarm çalar?',
       sayi(9, 10, 11, 12, 13), d6, '|T − 3| ≥ 5 → T ≤ −2 (9 değer) veya T ≥ 8 (3 değer).')

# 7 -------- sayı doğrusu a<b<0
orn = [(Fr(i, 4), Fr(j, 4)) for i in range(-20, 0) for j in range(-20, 0) if i < j]
ifade = [('a² &lt; b²', lambda a, b: a * a < b * b), (f"{kesir(1,'a')} &lt; {kesir(1,'b')}", lambda a, b: 1 / a < 1 / b),
         ('a · b &lt; 0', lambda a, b: a * b < 0), ('a + b &gt; 0', lambda a, b: a + b > 0), ('a² &gt; b²', lambda a, b: a * a > b * b)]
T.soru('a ve b gerçek sayıları sayı doğrusunda aşağıdaki gibi gösterilmiştir.',
       [(y, all(f(a, b) for a, b in orn)) for y, f in ifade], True,
       'a &lt; b &lt; 0 olduğundan |a| &gt; |b|, yani a² &gt; b².',
       sekil=dogru_ciz([(50, 'a'), (140, 'b'), (240, '0')]), sor='Buna göre aşağıdakilerden hangisi kesinlikle doğrudur?')

# 8 -------- grafik f<0
f8 = lambda x: 0.4 * (x + 1) * (x - 4)
g = Graf(-2, 5, -3, 3, 34, 24, pay=22)
g.egri(f8, -1.9, 4.9)
g.isaret_x(-1, ' '); g.isaret_x(4, ' ')
yaz_g(g, -1, 0, '−1', dx=-12, dy=16); yaz_g(g, 4, 0, '4', dx=10, dy=16)
yaz_g(g, 4.9, f8(4.9), 'y = f(x)', dx=-10, dy=3, renk=MAVI, hiza='end')
d8 = len([k for k in TAM if f8(k) < -1e-9])
assert f8(-1) == 0 and f8(4) == 0
T.soru('Aşağıda ikinci dereceden bir f fonksiyonunun grafiği verilmiştir.',
       sayi(2, 3, 4, 5, 6), d8, 'f(x) &lt; 0 köklerin arasında: −1 &lt; x &lt; 4 → 0, 1, 2, 3.',
       sekil=g.svg(), sor='Buna göre f(x) &lt; 0 eşitsizliğini sağlayan kaç tam sayı vardır?')

# 9 -------- işaret tablosu
h9 = lambda x: (x - 1) * (x + 3) / (x - 4)
d9 = len(tamlar(lambda x: h9(x) >= 0, -5, 6))
for x, c in ((-5, (-1, -1, -1)), (0, (-1, 1, -1)), (2, (1, 1, -1)), (5, (1, 1, 1))):
    assert tuple(1 if v > 0 else -1 for v in (x - 1, x + 3, x - 4)) == c
T.soru(f"Bir öğrenci {kesir('(x − 1)(x + 3)', 'x − 4')} ≥ 0 eşitsizliğini çözmek için aşağıdaki işaret tablosunu hazırlamıştır.",
       sayi(4, 5, 6, 7, 8), d9, 'Çözüm [−3, 1] ∪ (4, ∞). [−5, 6] içinde: −3, −2, −1, 0, 1, 5, 6.',
       sekil=tablo(['x', '(−∞, −3)', '(−3, 1)', '(1, 4)', '(4, ∞)'], ['x − 1', '−', '−', '+', '+'],
                   ['x + 3', '−', '+', '+', '+'], ['x − 4', '−', '−', '−', '+']),
       sor='Buna göre eşitsizliği sağlayan ve [−5, 6] aralığında bulunan kaç tam sayı vardır?')

# 10 -------- tam kare
T.soru('x² + 6x + 9 &gt; 0 eşitsizliğinin gerçek sayılardaki çözüm kümesi aşağıdakilerden hangisidir?',
       kumeler(('ℝ − {−3}', lambda x: x != -3), ('ℝ', lambda x: True), ('∅', lambda x: False),
               ('(−3, ∞)', lambda x: x > -3), ('{−3}', lambda x: x == -3)),
       kume(lambda x: x * x + 6 * x + 9 > 0), '(x + 3)² &gt; 0 → yalnız x = −3 sağlamaz.')

# 11 -------- iki doğru, çarpım
f11, g11 = (lambda x: x + 2), (lambda x: 3 - x)
g = Graf(-4, 5, -2, 6, 28, 22, pay=22)
g.egri(f11, -4, 4, MAVI); g.egri(g11, -2.8, 5, TURUNCU)
g.isaret_x(-2, ' '); g.isaret_x(3, ' ')
yaz_g(g, -2, 0, '−2', dx=13, dy=16); yaz_g(g, 3, 0, '3', dx=-10, dy=16)
yaz_g(g, 4, f11(4), 'y = f(x)', dx=-8, dy=-2, renk=MAVI, hiza='end')
yaz_g(g, -2.8, g11(-2.8), 'y = g(x)', dx=8, dy=0, renk=TURUNCU, hiza='start')
assert f11(-2) == 0 and g11(3) == 0
d11 = len(tamlar(lambda x: f11(x) * g11(x) > 0))
T.soru('Aşağıda f ve g doğrusal fonksiyonlarının grafikleri verilmiştir.',
       sayi(3, 4, 5, 6, 7), d11, 'f ile g aynı işaretli olmalı: −2 &lt; x &lt; 3 → −1, 0, 1, 2.',
       sekil=g.svg(), sor='Buna göre f(x) · g(x) &gt; 0 eşitsizliğini sağlayan kaç tam sayı vardır?')

# 12 -------- top
h = lambda t: -5 * t * t + 30 * t
g = Graf(0, 7, 0, 50, 34, 3, pay=28)
g.egri(h, 0, 6)
g.isaret_x(6); g.isaret_y(40)
g.parca((0, 40), (6.3, 40), TURUNCU, 1.4, True)
yaz_g(g, 5.3, h(5.3), 'h(t)', dx=10, dy=-4, renk=MAVI, boy=13, hiza='start')
ts = [Fr(i, 100) for i in range(0, 601) if h(Fr(i, 100)) >= 40]
d12 = int(max(ts) - min(ts))
assert d12 == max(ts) - min(ts)
T.soru('Yerden yukarı doğru atılan bir topun t saniye sonraki yüksekliği h(t) = −5t² + 30t metredir.',
       sayi(1, 2, 3, 4, 6), d12, '−5t² + 30t ≥ 40 → (t − 2)(t − 4) ≤ 0 → 2 ≤ t ≤ 4: 2 saniye.',
       sekil=eksen(g, 't', 'h'), sor='Buna göre top kaç saniye boyunca yerden en az 40 m yüksekte kalır?')

# 13 -------- gelir
G = lambda p: p * (100 - 2 * p)
g = Graf(0, 52, 0, 1450, 4.6, 0.11, pay=40)
g.egri(G, 0, 50)
g.isaret_x(50); g.isaret_y(1200)
g.parca((0, 1200), (50, 1200), TURUNCU, 1.4, True)
yaz_g(g, 40, G(40), 'G(p)', dx=10, dy=-4, renk=MAVI, boy=13, hiza='start')
T.soru('Bir ürün p TL’den satıldığında elde edilen günlük gelir G(p) = p(100 − 2p) TL’dir.',
       [('[10, 40]', (10, 40)), ('[15, 35]', (15, 35)), ('[20, 25]', (20, 25)), ('[20, 30]', (20, 30)), ('[25, 30]', (25, 30))],
       (min(p for p in range(51) if G(p) >= 1200), max(p for p in range(51) if G(p) >= 1200)),
       'p(100 − 2p) ≥ 1200 → (p − 20)(p − 30) ≤ 0.',
       sekil=eksen(g, 'p', 'G'), sor='Günlük gelirin en az 1200 TL olması için p hangi aralıkta olmalıdır?')

# 14 -------- çift katlı
d14 = max(tamlar(lambda x: (x - 2) ** 2 * (x + 1) < 0))
T.soru('(x − 2)²(x + 1) &lt; 0 eşitsizliğini sağlayan en büyük x tam sayısı kaçtır?',
       sayi(-2, -1, 0, 1, 3), d14, '(x − 2)² ≥ 0 olduğundan x + 1 &lt; 0 → x &lt; −1.')

# 15 -------- parabol-doğru
p15, l15 = (lambda x: x * x), (lambda x: 2 * x + 8)
g = Graf(-4, 5, 0, 20, 28, 8.5, pay=26)
g.egri(p15, -4, math.sqrt(20), MAVI); g.egri(l15, -4, 5, TURUNCU)
yaz_g(g, -4, p15(-4), 'y = x²', dx=8, dy=0, renk=MAVI, hiza='start')
yaz_g(g, 5, l15(5), 'y = 2x + 8', dx=-42, dy=-4, renk=TURUNCU, hiza='end')
ic = [x for x in IZ if p15(x) <= l15(x)]
d15 = int(max(ic) - min(ic))
assert (min(ic), max(ic)) == (-2, 4)
T.soru('Aşağıda y = x² parabolü ile y = 2x + 8 doğrusu verilmiştir.',
       sayi(2, 4, 5, 6, 8), d15, 'x² − 2x − 8 ≤ 0 → −2 ≤ x ≤ 4; uzunluk 6.',
       sekil=g.svg(), sor='Buna göre x² ≤ 2x + 8 eşitsizliğinin çözüm kümesi olan aralığın uzunluğu kaç birimdir?')

# 16 -------- mutlak değer grafiği
u, v16 = (lambda x: abs(2 * x - 4)), (lambda x: x + 1)
g = Graf(-3.6, 6, 0, 8, 29, 22, pay=20)
g.egri(u, -1, 6, MAVI, n=140); g.egri(v16, -1, 6, TURUNCU)
yaz_g(g, -1, u(-1), 'y = |2x − 4|', dx=-8, dy=4, renk=MAVI, hiza='end')
yaz_g(g, 6, v16(6), 'y = x + 1', dx=-30, dy=-2, renk=TURUNCU, hiza='end')
d16 = sum(tamlar(lambda x: u(x) <= v16(x)))
T.soru('Aşağıda y = |2x − 4| ve y = x + 1 fonksiyonlarının grafikleri verilmiştir.',
       sayi(9, 10, 12, 14, 15), d16, 'Kesişimler x = 1 ve x = 5; çözüm [1, 5] → 1 + 2 + 3 + 4 + 5 = 15.',
       sekil=g.svg(), sor='Buna göre |2x − 4| ≤ x + 1 eşitsizliğini sağlayan tam sayıların toplamı kaçtır?')

# 17 -------- sistem
d17 = len(tamlar(lambda x: x * x - 4 < 0 and x * x - x >= 0))
T.soru('<p>Aşağıdaki eşitsizlik sistemi veriliyor.</p><div class="mb">x² − 4 &lt; 0<br>x² − x ≥ 0</div>'
       '<p>Buna göre sistemi sağlayan kaç tam sayı vardır?</p>',
       sayi(1, 2, 3, 4, 5), d17, '−2 &lt; x &lt; 2 ile (x ≤ 0 veya x ≥ 1) kesişimi: −1, 0, 1.')

# 18 -------- üçüncü derece
d18 = len(tamlar(lambda x: x ** 3 - 4 * x > 0, -5, 5))
T.soru('x³ − 4x &gt; 0 eşitsizliğini sağlayan ve [−5, 5] aralığında bulunan kaç tam sayı vardır?',
       sayi(0, 1, 2, 3, 4), d18, 'x(x − 2)(x + 2) &gt; 0 → (−2, 0) ∪ (2, ∞): −1, 3, 4, 5.')

# 19 -------- çözüm kümesinden eşitsizlik
s19 = [(kesir('x + 1', 'x − 3') + ' ≥ 0', lambda x: (x + 1) / (x - 3) >= 0),
       (kesir('x − 3', 'x + 1') + ' ≥ 0', lambda x: (x - 3) / (x + 1) >= 0),
       ('(x + 1)(x − 3) ≥ 0', lambda x: (x + 1) * (x - 3) >= 0),
       (kesir('x + 1', 'x − 3') + ' ≤ 0', lambda x: (x + 1) / (x - 3) <= 0),
       (kesir('x − 1', 'x + 3') + ' ≥ 0', lambda x: (x - 1) / (x + 3) >= 0)]
T.soru('Bir eşitsizliğin çözüm kümesi sayı doğrusunda aşağıda gösterilmiştir. (● dâhil, ○ dâhil değil)',
       kumeler(*s19), kume(lambda x: x <= -1 or x > 3),
       'Kökler −1 (dâhil) ve 3 (payda, dâhil değil); dışarıda pozitif.',
       sekil=dogru_ciz([(100, '−1'), (200, '3')], [(None, 100, False, True), (200, None, False, False)]),
       sor='Buna göre bu eşitsizlik aşağıdakilerden hangisi olabilir?')

# 20 -------- kesirli
T.soru(f"{kesir('x − 1', 'x + 2')} ≥ 1 eşitsizliğinin çözüm kümesi aşağıdakilerden hangisidir?",
       kumeler(('(−2, ∞)', lambda x: x > -2), ('(−∞, −2)', lambda x: x < -2), ('(−∞, −2]', lambda x: x <= -2),
               ('[1, ∞)', lambda x: x >= 1), ('∅', lambda x: False)),
       kume(lambda x: (x - 1) / (x + 2) >= 1), f"{kesir('−3', 'x + 2')} ≥ 0 → x + 2 &lt; 0.")

# 21 -------- parametreli mutlak değer
def bes(a):
    return len(tamlar(lambda x: abs(x - 3) < a, -30, 30)) == 5
av = [Fr(i, 8) for i in range(1, 81)]
s21 = [('[2, 3)', lambda a: 2 <= a < 3), ('(2, 3)', lambda a: 2 < a < 3), ('(2, 3]', lambda a: 2 < a <= 3),
       ('[3, 4)', lambda a: 3 <= a < 4), ('(3, 4]', lambda a: 3 < a <= 4)]
T.soru('a pozitif gerçek sayı olmak üzere |x − 3| &lt; a eşitsizliğini sağlayan tam 5 tane x tam sayısı vardır.'
       '<br>Buna göre a’nın alabileceği değerlerin en geniş aralığı hangisidir?',
       [(y, all(f(a) == bes(a) for a in av)) for y, f in s21], True,
       'Tam sayılar 1, 2, 3, 4, 5 olmalı: 2 &lt; a ≤ 3.')

# 22 -------- iki nokta uzaklığı
d22 = len(tamlar(lambda x: abs(x - 1) + abs(x - 5) <= 6))
c = Cizim(300, 66)
px = lambda v: 56 + v * 26
c.cizgi(8, 30, 290, 30, '#222', 1.2); c.yol('M297 30l-8-3.6v7.2z', '#222', '#222', 1)
for v in range(-1, 9):
    c.cizgi(px(v), 26, px(v), 34, '#222', 1.2); c.yazi(px(v), 52, str(v).replace('-', '−'), 12, '#222')
for v, ad in ((1, 'A'), (5, 'B')):
    c.daire(px(v), 30, 4.5, MAVI, MAVI); c.yazi(px(v), 17, ad, 13, MAVI)
T.soru('Düz bir yol üzerinde A durağı 1. km’de, B durağı 5. km’de bulunmaktadır.',
       sayi(3, 4, 5, 6, 7), d22, '|x − 1| + |x − 5| ≤ 6 → 0 ≤ x ≤ 6: 7 nokta.',
       sekil=c.svg(), sor='Konumu tam sayı (km) olan noktalardan kaçının A ve B’ye uzaklıkları toplamı en fazla 6 km’dir?')

# 23 -------- farklı iki kök
d23 = min(m for m in range(1, 50) if 4 * m * m - 36 > 0)
T.soru('x² − 2mx + 9 = 0 denkleminin birbirinden farklı iki gerçek kökü vardır.'
       '<br>Buna göre m’nin alabileceği en küçük pozitif tam sayı değeri kaçtır?',
       sayi(2, 3, 4, 5, 6), d23, 'Δ = 4m² − 36 &gt; 0 → m² &gt; 9.')

# 24 -------- her x için pozitif
d24 = min(m for m in range(-50, 50) if all(x * x - 4 * x + m > 0 for x in IZ))
T.soru('f(x) = x² − 4x + m fonksiyonunun grafiği x eksenini kesmemekte ve her x gerçek sayısı için f(x) &gt; 0 olmaktadır.'
       '<br>Buna göre m’nin alabileceği en küçük tam sayı değeri kaçtır?',
       sayi(1, 2, 3, 4, 5), d24, 'Δ = 16 − 4m &lt; 0 → m &gt; 4.')

# 25 -------- ters işaretli kökler
def ters(m):
    b, cc = -(m - 2), m + 1
    d = b * b - 4 * cc
    return d > 0 and (-b - math.sqrt(d)) / 2 < 0 < (-b + math.sqrt(d)) / 2
ms = [Fr(i, 8) for i in range(-160, 161)]
s25 = [('m &lt; −1', lambda m: m < -1), ('m &gt; −1', lambda m: m > -1), ('m &lt; 2', lambda m: m < 2),
       ('m &gt; 2', lambda m: m > 2), ('−1 &lt; m &lt; 2', lambda m: -1 < m < 2)]
T.soru('x² − (m − 2)x + m + 1 = 0 denkleminin köklerinden biri pozitif, diğeri negatiftir.'
       '<br>Buna göre m’nin alabileceği değerler aşağıdakilerden hangisidir?',
       [(y, all(f(m) == ters(m) for m in ms)) for y, f in s25], True, 'Ters işaretli kökler: x₁x₂ = m + 1 &lt; 0.')

# 26 -------- bahçe
d26 = len([x for x in range(1, 20) if x * (20 - x) >= 96])
c = Cizim(240, 130)
c.dik(72, 6, 144, 96)          # 12 × 8 oranında
assert 144 * 8 == 96 * 12
c.yazi(144, 122, 'x', 14); c.yazi(60, 58, '20 − x', 13, LACIVERT, 'end')
T.soru('Çevresi 40 m olan dikdörtgen biçimindeki bir bahçenin alanının en az 96 m² olması istenmektedir.',
       sayi(3, 4, 5, 6, 7), d26, 'x(20 − x) ≥ 96 → (x − 8)(x − 12) ≤ 0: 8, …, 12.',
       sekil=c.svg(), sor='Buna göre bahçenin x kenarı metre cinsinden kaç farklı tam sayı değeri alabilir?')

# 27 -------- geniş açılı üçgen
d27 = len([x for x in range(8, 13) if x < 5 + 8 and x * x > 25 + 64])
X_ = 11.0
s = 22.0
cx_ = (X_ ** 2 + 25 - 64) / (2 * X_); cy_ = math.sqrt(25 - cx_ ** 2)
c = Cizim(290, 112)
A, B, C = (24, 86), (24 + X_ * s, 86), (24 + cx_ * s, 86 - cy_ * s)
c.cokgen([A, B, C])
c.yazi((A[0] + C[0]) / 2 - 12, (A[1] + C[1]) / 2 - 4, '5')
c.yazi((B[0] + C[0]) / 2 + 8, (B[1] + C[1]) / 2 - 8, '8')
c.yazi((A[0] + B[0]) / 2, 106, 'x')
T.soru('Kenar uzunlukları 5 cm, 8 cm ve x cm olan geniş açılı bir üçgende en uzun kenar x’tir.',
       sayi(2, 3, 4, 5, 6), d27, '8 ≤ x &lt; 13 ve x² &gt; 89 → x = 10, 11, 12.',
       sekil=c.svg(), sor='Buna göre x’in alabileceği kaç farklı tam sayı değeri vardır?')

# 28 -------- mx²+4x+m
def poz(m):
    if m == 0:
        return False
    return m > 0 and 16 - 4 * m * m < 0
for m in ms:
    if m > 0:
        assert poz(m) == (m * (Fr(-2) / m) ** 2 + 4 * (Fr(-2) / m) + m > 0)
s30 = [('m &gt; 0', lambda m: m > 0), ('m &lt; −2', lambda m: m < -2), ('−2 &lt; m &lt; 2', lambda m: -2 < m < 2),
       ('m ≥ 2', lambda m: m >= 2), ('m &gt; 2', lambda m: m > 2)]
T.soru('mx² + 4x + m ifadesi her x gerçek sayısı için pozitiftir.'
       '<br>Buna göre m’nin alabileceği değerler aşağıdakilerden hangisidir?',
       [(y, all(f(m) == poz(m) for m in ms)) for y, f in s30], True, 'm &gt; 0 ve Δ = 16 − 4m² &lt; 0 → m &gt; 2.')

# 29 -------- polinom grafiği
f28 = lambda x: 0.2 * (x + 3) * x * x * (x - 2)
g = Graf(-4, 3, -4, 4, 36, 15, pay=20)
g.egri(f28, -3.3, 2.35, n=200)
for v in (-3, 2):
    g.isaret_x(v, ' ')
yaz_g(g, -3, 0, '−3', dx=-12, dy=16); yaz_g(g, 2, 0, '2', dx=10, dy=16)
yaz_g(g, 0, 0, 'O', dx=10, dy=16)
yaz_g(g, 2.35, f28(2.35), 'y = f(x)', dx=2, dy=-8, renk=MAVI)
T.soru('Grafiği verilen f polinom fonksiyonu x eksenini apsisi −3 ve 2 olan noktalarda kesmekte, O noktasında x eksenine teğettir.',
       kumeler(('[−3, 2]', lambda x: -3 <= x <= 2), ('(−∞, −3] ∪ [2, ∞)', lambda x: x <= -3 or x >= 2),
               ('(−∞, −3] ∪ {0} ∪ [2, ∞)', lambda x: x <= -3 or x == 0 or x >= 2),
               ('[−3, 0] ∪ [2, ∞)', lambda x: -3 <= x <= 0 or x >= 2), ('(−∞, −3] ∪ [0, ∞)', lambda x: x <= -3 or x >= 0)),
       kume(lambda x: (x + 3) * x * x * (x - 2) >= 0), 'Eksenin üstü: x ≤ −3, x ≥ 2; ayrıca f(0) = 0.',
       sekil=g.svg(), sor='Buna göre f(x) ≥ 0 eşitsizliğinin çözüm kümesi hangisidir?')

# 30 -------- grafik + kesir
f29 = lambda x: (x + 2) * (x - 4) / 2
g = Graf(-4, 6, -5, 4, 25, 14.5, pay=18)
g.egri(f29, -3, 5)
for v in (-2, 4):
    g.isaret_x(v, ' ')
yaz_g(g, -2, 0, '−2', dx=-12, dy=16); yaz_g(g, 4, 0, '4', dx=10, dy=16)
yaz_g(g, 5, f29(5), 'y = f(x)', dx=-8, dy=0, renk=MAVI, hiza='end')
T.soru('Aşağıda ikinci dereceden bir f fonksiyonunun grafiği verilmiştir.',
       kumeler(('(−∞, −2] ∪ (1, 4]', lambda x: x <= -2 or 1 < x <= 4), ('[−2, 1) ∪ [4, ∞)', lambda x: -2 <= x < 1 or x >= 4),
               ('(−∞, −2] ∪ [1, 4]', lambda x: x <= -2 or 1 <= x <= 4), ('[−2, 4]', lambda x: -2 <= x <= 4),
               ('(1, 4]', lambda x: 1 < x <= 4)),
       kume(lambda x: (x + 2) * (x - 4) / 2 / (x - 1) <= 0), 'İşaret −2, 1, 4’te değişir; en sağ aralık pozitif; x ≠ 1.',
       sekil=g.svg(), sor=f"Buna göre {kesir('f(x)', 'x − 1')} ≤ 0 eşitsizliğinin çözüm kümesi hangisidir?")

T.yaz(D)
