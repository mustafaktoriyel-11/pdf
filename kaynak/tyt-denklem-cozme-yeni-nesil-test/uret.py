"""TYT Denklem Çözme testi (30 soru). Kullanım: python3 uret.py  ->  test.html"""
import os, sys
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak')); sys.dont_write_bytecode = True
from tyt_yardim import *

T = TYT('tyt-denklem-cozme-yeni-nesil-test', 'Denklem Çözme',
        ['Birinci dereceden denklemler', 'Özel durumlar', 'Denklem sistemleri', 'Denklem kurma'], 11)

def bul(f, a=-500, b=2000, payda=1):
    s = [Q(k, payda) for k in range(a * payda, b * payda + 1) if f(Q(k, payda))]
    assert len(s) == 1, s
    return s[0]

def terazi(sol, sag):
    c = Cizim(300, 150)
    c.cizgi(50, 30, 250, 30, KOYU, 3); c.cizgi(150, 30, 150, 125, KOYU, 3)
    c.cokgen([(150, 118), (135, 142), (165, 142)], '#555', KOYU)
    for m, yuk in ((50, sol), (250, sag)):
        c.cizgi(m, 30, m - 44, 96, GRI, 1.2); c.cizgi(m, 30, m + 44, 96, GRI, 1.2)
        c.cizgi(m - 48, 98, m + 48, 98, KOYU, 3)
        x0 = m - 11 * len(yuk)
        for i, ad in enumerate(yuk):
            c.dik(x0 + 22 * i, 75, 21, 21, '#ffe6cc' if not ad.isdigit() else DOLGU)
            c.yazi(x0 + 22 * i + 10.5, 90, ad, 12)
    return c.svg()

# --- birinci dereceden
x = bul(lambda x: 3*x + 4 == x + 10)
T.n('Eşit kollu terazinin kefelerinde özdeş kutular (x kg) ile 4 kg ve 10 kg’lık ağırlıklar vardır. Terazi dengededir.',
    x, f'3x + 4 = x + 10 → x = {x}.', terazi(['x', 'x', 'x', '4'], ['x', '10']), 'Buna göre bir kutu kaç kilogramdır?')
x = bul(lambda x: 3*(x - 2) - 2*(x + 1) == 4)
T.n('3(x − 2) − 2(x + 1) = 4 denklemini sağlayan x değeri kaçtır?', x, f'x − 8 = 4 → x = {x}.')
x = bul(lambda x: Q(x, 3) + Q(x, 4) == 14)
T.n(f'{kesir("x", 3)} + {kesir("x", 4)} = 14 olduğuna göre x kaçtır?', x, f'7x = 168 → x = {x}.', adim=6)
x = bul(lambda x: (2*x - 1) / 3 == (x + 4) / 2)
T.n(f'{kesir("2x − 1", 3)} = {kesir("x + 4", 2)} denklemini sağlayan x değeri kaçtır?', x, f'4x − 2 = 3x + 12 → x = {x}.', adim=2)
x = bul(lambda x: 3*(x + 2) == 2*x + 14)
T.n('Aşağıdaki iki şeridin uzunlukları eşittir. Parça uzunlukları santimetre cinsinden üzerlerine yazılmıştır.',
    x, f'3x + 6 = 2x + 14 → x = {x}.',
    serit([('x + 2', 1), ('x + 2', 1), ('x + 2', 1)], [('x', 80, '#ffe6cc'), ('x', 80, '#ffe6cc'), ('14', 116, '#fff')]),
    'Buna göre x kaçtır?')
ilk = next(i + 1 for i, v in enumerate([3*5 - 6 - 2*5 + 2 == 3*5 - 6 - 2*5 - 2, True, True, True]) if not v)
assert ilk == 1
T.s('Ece, 3(x − 2) − 2(x + 1) = 4 denklemini şu adımlarla çözmüştür:'
    + onculler('3x − 6 − 2x + 2 = 4', 'x − 4 = 4', 'x = 4 + 4', 'x = 8'),
    ['I', 'II', 'III', 'IV', 'Hata yoktur.'], 'I', 'Dağıtma hatası: −2x − 2 olmalıydı (doğru kök 12).',
    sor='Buna göre Ece ilk hatayı hangi adımda yapmıştır?')
# 7 makine
x = bul(lambda x: 3*(2*x + 5) - 7 == 50)
c = Cizim(304, 54)
for i, ad in enumerate(['x', '2 katı, +5', '3 katı, −7', '50']):
    px = 4 + [0, 62, 160, 258][i]; w = [40, 76, 76, 42][i]
    c.dik(px, 10, w, 34, DOLGU if i in (1, 2) else '#fff', LACIVERT, 1.6, 7); c.yazi(px + w/2, 32, ad, 12.5)
    if i < 3:
        c.cizgi(px + w + 3, 27, px + w + 16, 27, KOYU); c.yol(f'M{px+w+20} 27l-7-4v8z', KOYU, KOYU, 1)
T.n('Aşağıdaki işlem makinesine x sayısı girilmiş, sırasıyla gösterilen işlemler uygulanınca 50 çıkmıştır.',
    x, f'3(2x + 5) − 7 = 50 → 2x + 5 = 19 → x = {x}.', c.svg(), 'Buna göre x kaçtır?')
# 8 sonsuz
T.n('ax + 3 = 2x + b denkleminin çözüm kümesi sonsuz elemanlıdır.', 5, 'a = 2, b = 3 → a + b = 5.',
    sor='Buna göre a + b kaçtır?')
a = bul(lambda a: (a - 3) == 0 and 2 != 7)
T.n('(a − 3)x + 2 = 7 denkleminin çözüm kümesi boş kümedir.', a, f'x’in katsayısı 0 olmalı: a = {a}.', sor='Buna göre a kaçtır?')
T.o(('k ve m gerçek sayılar olmak üzere (k − 2)x = m + 1 denklemi veriliyor.', 'k ≠ 2 ise tek çözüm vardır.',
     'k = 2 ve m = −1 ise sonsuz çözüm vardır.', 'k = 2 ise çözüm kümesi her zaman boştur.'), {1, 2},
    'k = 2, m = −1 iken 0 · x = 0 olur; III yanlıştır.')
a = bul(lambda a: a*4 - 5 == 2*4 + 2*a + 1)
T.n('ax − 5 = 2x + 2a + 1 denkleminin kökü 4’tür.', a, f'4a − 5 = 9 + 2a → a = {a}.', sor='Buna göre a kaçtır?')
# mutlak olmayan iç içe
x = bul(lambda x: 2*(x - (3 - x)) == 3*x + 1)
T.n('2[x − (3 − x)] = 3x + 1 olduğuna göre x kaçtır?', x, f'4x − 6 = 3x + 1 → x = {x}.')
x = bul(lambda x: (2*x - 1) - 3 == 15 - (2*x - 1))
T.n('Sayı doğrusunda L noktası, K ile M noktalarının tam ortasındadır. K = 3, L = 2x − 1 ve M = 15’tir.', x,
    f'2x − 1 = 9 → x = {x}.', sayi_dogrusu(0, 18, [(3, 'K'), (9, 'L'), (15, 'M')], etiket=[(3, '3'), (9, '2x − 1'), (15, '15')]),
    'Buna göre x kaçtır?')
# --- sistemler
(xx, yy), = [(p, q) for p in range(-20, 21) for q in range(-20, 21) if 2*p + 3*q == 12 and p - q == 1]
T.n('2x + 3y = 12 ve x − y = 1 olduğuna göre x · y kaçtır?', xx*yy, f'x = {xx}, y = {yy} → x · y = {xx*yy}.')
g = Graf(-1, 7, -1, 7, 24)
g.parca((0, 6), (6, 0)); g.parca((0.5, 0), (6, 5.5), TURUNCU)
g.yazi(0.9, 6.1, 'x + y = 6', MAVI, 12, 'start'); g.yazi(5.2, 6, 'x − y = k', TURUNCU, 12)
g.kilavuz(4, 2); g.nokta(4, 2); g.isaret_x(4); g.isaret_y(2)
k = bul(lambda k: 4 - 2 == k and 4 + 2 == 6)
T.n('Şekilde denklemleri verilen iki doğru (4, 2) noktasında kesişmektedir.', 4*k, f'k = 4 − 2 = {k} → 4k = {4*k}.',
    g.svg(), 'Buna göre 4k kaçtır?')
(a_, e_), = [(a, e) for a in range(1, 40) for e in range(1, 40) if 2*e + 3*a == 31 and 3*e + 2*a == 29]
T.n('Bir manavda 2 elma ile 3 armut 31 TL, 3 elma ile 2 armut 29 TL’dir.', a_, f'Toplarsak e + a = 12; çıkarırsak a − e = 2 → a = {a_}.',
    sor='Buna göre bir armut kaç TL’dir?')
c = Cizim(300, 92)
def sek(x0, y, tur):
    if tur == 'k': c.dik(x0, y, 22, 22, DOLGU)
    else: c.cokgen([(x0 + 11, y), (x0, y + 22), (x0 + 22, y + 22)], '#ffe6cc')
for y, sira, top in ((8, 'kkü', 16), (50, 'küü', 14)):
    for i, s in enumerate(sira):
        sek(30 + 58*i, y, s)
        if i < 2: c.yazi(70 + 58*i, y + 17, '+', 16)
    c.yazi(214, y + 17, f'= {top}', 16)
(kk, uu), = [(p, q) for p in range(1, 20) for q in range(1, 20) if 2*p + q == 16 and p + 2*q == 14]
T.n('Aşağıda her şekil bir sayıyı göstermektedir. Aynı şekiller aynı sayıdır.', kk - uu,
    f'2k + ü = 16, k + 2ü = 14 → k − ü = {kk - uu}.', c.svg(), 'Buna göre karenin değeri üçgenin değerinden kaç fazladır?')
(p, q, r), = [(a, b, c_) for a in range(30) for b in range(30) for c_ in range(30) if a + b == 9 and b + c_ == 14 and a + c_ == 11]
T.n('x + y = 9, y + z = 14 ve x + z = 11 olduğuna göre x + y + z kaçtır?', p + q + r, f'Toplam: 2(x + y + z) = 34 → {p+q+r}.')
assert Q(1, 4) + Q(1, 6) == Q(5, 12) and Q(1, 4) - Q(1, 6) == Q(1, 12)
T.n(f'{kesir(1, "x")} + {kesir(1, "y")} = {kesir(5, 12)} ve {kesir(1, "x")} − {kesir(1, "y")} = {kesir(1, 12)} olduğuna göre x + y kaçtır?',
    10, '2/x = 1/2 → x = 4; 1/y = 1/6 → y = 6.')
# --- denklem kurma
x = bul(lambda n: n + (n + 1) + (n + 2) == 87)
T.n('Ardışık üç tam sayının toplamı 87’dir.', x + 2, f'3n + 3 = 87 → n = {x}; en büyüğü {x+2}.', sor='Buna göre en büyük sayı kaçtır?')
x = bul(lambda x: 2*(x + x + 6) == 56)
c = Cizim(230, 118)
c.dik(30, 10, 170, 80, '#e8f5e9'); c.yazi(115, 110, 'x + 6'); c.yazi(16, 55, 'x'); c.yazi(115, 55, 'Çevre = 56 m', 13, KOYU)
T.n('Şekildeki dikdörtgen bahçenin çevresi 56 metredir.', x, f'4x + 12 = 56 → x = {x}.', c.svg(), 'Buna göre x kaçtır?')
x = bul(lambda s: 2*s + 8 == 3*(s - 2), 0, 100)
T.n('Bir sınıfta öğrenciler sıralara 2’şer oturursa 8 kişi ayakta kalıyor, 3’er oturursa 2 sıra boş kalıyor.',
    2*x + 8, f'2s + 8 = 3(s − 2) → s = {x} → {2*x+8} öğrenci.', sor='Buna göre sınıfta kaç öğrenci vardır?', adim=2)
x = bul(lambda x: x - Q(x, 4) - (x - Q(x, 4))/3 == 120)
T.n(f'Deniz bir kitabın ilk gün {kesir(1, 4)}’ünü, ikinci gün kalan sayfaların {kesir(1, 3)}’ünü okumuş, geriye 120 sayfa kalmıştır.',
    x, f'Kalan kitabın yarısıdır: x = {x}.', serit([('1. gün', 80), ('2. gün', 90, '#ffe6cc'), ('120 sayfa', 110, '#fff')]),
    'Buna göre kitap kaç sayfadır?', adim=40)
x = bul(lambda d: 4*d - (25 - d) == 70, 0, 25)
T.n('25 soruluk bir sınavda her doğru 4 puan kazandırmakta, her yanlış 1 puan kaybettirmektedir. Tüm soruları yanıtlayan Can 70 puan almıştır.',
    x, f'5d − 25 = 70 → d = {x}.', sor='Buna göre Can’ın doğru sayısı kaçtır?')
g = Graf(-12, 112, -14, 115, 2.1, 1.35)
g.parca((0, 40), (100, 90)); g.parca((0, 20), (75, 87.5), TURUNCU)
g.yazi(100, 90, 'A', MAVI, 13, dy=-8); g.yazi(75, 87.5, 'B', TURUNCU, 13, dy=-8)
g.isaret_y(40); g.isaret_y(20)
x = bul(lambda d: 40 + d/2 == 20 + Q(9, 10)*d)
T.n('A tarifesinde aylık ücret 40 + 0,5x TL, B tarifesinde 20 + 0,9x TL’dir (x: konuşma süresi, dakika).',
    x, f'20 = 0,4x → x = {x}.', g.svg(), 'Buna göre iki tarifenin ücreti kaç dakikada eşit olur?', adim=10)
x = bul(lambda C: C == Q(9, 5)*C + 32)
T.n('Fahrenheit (F) ile Celsius (C) arasında F = 1,8C + 32 bağıntısı vardır.', x, f'−0,8C = 32 → C = {yaz_sayi(x)}.',
    sor='Buna göre iki ölçekte de aynı sayıyla gösterilen sıcaklık kaçtır?', adim=8, alt_sinir=None)
x = bul(lambda t: 40 + t == 2*(12 + t))
T.n('Bir anne 40, kızı 12 yaşındadır.', x, f'40 + t = 2(12 + t) → t = {x}.', sor='Kaç yıl sonra annenin yaşı kızının yaşının 2 katı olur?', adim=2)
x = bul(lambda o: 4*o + 2*(30 - o) == 100, 0, 30)
T.n('Bir otoparktaki 30 aracın bir kısmı otomobil, kalanı motosiklettir. Toplam tekerlek sayısı 100’dür.', 30 - x,
    f'4o + 2(30 − o) = 100 → o = {x}; motosiklet {30-x}.', sor='Buna göre kaç motosiklet vardır?', adim=2)
x = bul(lambda f: f + 2*2 == 16)
c = Cizim(180, 180)
c.dik(10, 10, 160, 160, '#e8c39e'); c.dik(34, 34, 112, 112, '#dff1ff'); c.yazi(90, 27, '2 cm', 12, KOYU); c.yazi(90, 95, 'fotoğraf', 12)
T.n('Kare bir fotoğrafın çevresine 2 cm genişliğinde çerçeve yapılınca oluşan karenin çevresi 64 cm olmuştur.', x,
    f'Dış kenar 16 → 16 − 4 = {x} cm.', c.svg(), 'Buna göre fotoğrafın bir kenarı kaç santimetredir?', adim=2)
x = bul(lambda x: Q(x, 2) - Q(x, 3) == 60)
c = Cizim(130, 150)
c.dik(30, 10, 70, 130, '#fff'); c.dik(30, 97, 70, 43, '#8ecbff'); c.cizgi(24, 75, 106, 75, KIRMIZI, 1.4, True)
c.yazi(65, 123, '1/3'); c.yazi(116, 79, '1/2', 12, KIRMIZI)
T.n(f'{kesir(1, 3)}’ü dolu olan depoya 60 litre su eklenince deponun yarısı dolmaktadır.', x, f'x/2 − x/3 = 60 → x = {x}.',
    c.svg(), 'Buna göre depo kaç litre su alır?', adim=60)
T.yaz(D)
