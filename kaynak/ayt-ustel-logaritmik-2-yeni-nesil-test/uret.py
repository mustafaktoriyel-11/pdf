"""AYT Üstel–Logaritmik 2 testi. Kullanım: python3 uret.py -> test.html"""
import os, sys
from math import log, log2, log10, exp, e, floor, ceil, prod
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak')); sys.dont_write_bytecode = True
from ayt_test import *

L = lambda a, x: log(x) / log(a)


def kokler(f, a, b, n=20000):
    """[a, b] aralığındaki tek katlı kökler (işaret değişimi + ikiye bölme); tanımsız yerler atlanır."""
    def d(x):
        try:
            return f(x)
        except (ValueError, ZeroDivisionError, OverflowError):
            return None
    s, h = [], (b - a) / n
    for i in range(n):
        p, q = a + i * h + h * 1e-3, a + (i + 1) * h + h * 1e-3
        u, v = d(p), d(q)
        if u is None or v is None or u * v > 0:
            continue
        for _ in range(80):
            m = (p + q) / 2
            if d(p) * d(m) <= 0:
                q = m
            else:
                p = m
        if abs(d(p)) < 1e-6:
            s.append(round(p, 8))
    return s


def tek(f, a, b):
    k = kokler(f, a, b)
    assert len(k) == 1, k
    return k[0]


def tamlar(kosul, a=-60, b=60):
    s = []
    for x in range(a, b + 1):
        try:
            if kosul(x):
                s.append(x)
        except (ValueError, ZeroDivisionError):
            pass
    return s


def sayi(*v):
    return [(str(x).replace('-', '−').replace('.', ','), x) for x in v]


def eksen(g, x='x', y='y'):
    return g.svg().replace('>x</text>', f'>{x}</text>').replace('>y</text>', f'>{y}</text>')


T = Test('ayt-ustel-logaritmik-2-yeni-nesil-test', 'Üstel–Logaritmik 2',
         ['Logaritma grafiği', 'Ters fonksiyon', 'Üstel denklemler', 'Logaritmik denklemler',
          'Eşitsizlikler', 'Büyüme–azalma', 'Logaritmik ölçekler'], sure=50)
x_ = us('2', 'x')

# 1
T.soru(f'{us("4","x")} − 3 · {x_} − 4 = 0 denklemini sağlayan x değeri kaçtır?',
       sayi(-1, 1, 2, 4, 16), tek(lambda x: 4 ** x - 3 * 2 ** x - 4, -10, 10),
       f'{x_} = t: t² − 3t − 4 = 0, t &gt; 0 olduğundan t = 4 ve x = 2.')
# 2
T.soru(f'{us("3","2x − 1")} = {us("27","x − 2")} olduğuna göre x kaçtır?',
       sayi(-1, 1, 3, 5, 7), tek(lambda x: (2 * x - 1) - L(3, 27) * (x - 2), -20, 20),
       '2x − 1 = 3(x − 2) → x = 5.')
# 3
T.soru(f'{alt("log","2")} x + {alt("log","2")}(x − 2) = 3 denkleminin çözümü kaçtır?',
       sayi(4, 5, 6, 8, 10), tek(lambda x: log2(x) + log2(x - 2) - 3, -10, 30),
       'x(x − 2) = 8 → x = 4 veya x = −2; tanım için x &gt; 2 olduğundan x = 4.')
# 4
T.soru(f'{alt("log","3")}(x + 1) − {alt("log","3")}(x − 1) = 1 olduğuna göre x kaçtır?',
       sayi(2, 3, 4, 5, 6), tek(lambda x: L(3, x + 1) - L(3, x - 1) - 1, -10, 30),
       f'{kesir("x + 1", "x − 1")} = 3 → x = 2.')
# 5
s5 = tamlar(lambda x: .5 ** (x - 3) > 8)
T.soru(f'({kesir(1, 2)})<sup>x − 3</sup> &gt; 8 eşitsizliğini sağlayan en büyük x tam sayısı kaçtır?',
       sayi(-3, -2, -1, 0, 5), max(s5), 'Taban 1’den küçük: x − 3 &lt; −3 → x &lt; 0.')
# 6
a6 = 1 / 3
assert yakin(a6 ** -1, 3)
g = Graf(-2.4, 2.8, -.8, 5.2, 36, 24)
g.egri(lambda x: a6 ** x, -log(5.1, 3), 2.6)
g.kilavuz(-1, 3); g.cizgi_px(g.X(0), g.Y(3), g.X(-1), g.Y(3), GRI, 1, True)
g.nokta(-1, 3); g.isaret_x(-1); g.isaret_y(3, sag=True); g.nokta(0, 1)
g.yazi(1.5, a6 ** 1.5, f'y = a<tspan baseline-shift="super" font-size="9">x</tspan>', MAVI, 13, dy=-12)
s6 = tamlar(lambda x: a6 ** (x - 1) <= 9 + 1e-9)
T.soru('Şekilde y = a<sup>x</sup> fonksiyonunun grafiği verilmiştir.',
       sayi(-3, -1, 0, 1, 3), min(s6),
       f'a<sup>−1</sup> = 3 → a = {kesir(1, 3)}. {us("3","1 − x")} ≤ 9 → x ≥ −1.', sekil=g.svg(),
       sor='Buna göre a<sup>x − 1</sup> ≤ 9 eşitsizliğini sağlayan en küçük x tam sayısı kaçtır?')
# 7
T.soru(f'{alt("log","1/3")}(x − 2) &gt; −2 eşitsizliğini sağlayan kaç tam sayı vardır?',
       sayi(4, 5, 6, 7, 8), len(tamlar(lambda x: L(1 / 3, x - 2) > -2 + 1e-9)),
       'Taban 1’den küçük: 0 &lt; x − 2 &lt; 9 → 2 &lt; x &lt; 11.')
# 8
k8 = kokler(lambda x: log(x) ** 2 - 3 * log(x) + 2, .01, 20)
assert len(k8) == 2
d8 = prod(k8)
assert yakin(d8, e ** 3, 1e-5)
T.soru('(ln x)² − 3 · ln x + 2 = 0 denkleminin kökler çarpımı kaçtır?',
       [('2', 2), ('3', 3), ('e²', e ** 2), ('e³', e ** 3), ('e⁶', e ** 6)], e ** 3,
       'ln x = 1 veya ln x = 2 → x = e, e²; çarpım e³.')
# 9
T.soru('Bir yatırımın değeri her 3 yılda bir 2 katına çıkmaktadır. Başlangıçta 1000 TL yatırılmıştır.<br>'
       'Buna göre paranın değeri kaç yıl sonra 16 000 TL olur?',
       sayi(9, 12, 15, 16, 48), tek(lambda t: 1000 * 2 ** (t / 3) - 16000, 0, 100),
       '16 = 2⁴ → 4 kez katlanır: 4 · 3 = 12 yıl.')
# 10
f10 = lambda x: log2(x - 1) + 3
assert yakin(f10(3), 4)
g = Graf(-.8, 8.4, -1.4, 6.4, 25, 20)
g.parca((1, -1.4), (1, 6.2), GRI, 1.3, True)
g.egri(f10, 1 + 2 ** -4.3, 8.2, n=500)
g.kilavuz(3, 4); g.cizgi_px(g.X(0), g.Y(4), g.X(3), g.Y(4), GRI, 1, True); g.nokta(3, 4)
g.isaret_x(3); g.isaret_y(4)
g.yazi(1, 5.7, 'x = 1', GRI, 12, 'start', dx=6)
T.soru(f'Şekilde f(x) = {alt("log","2")}(x − a) + b fonksiyonunun grafiği verilmiştir. x = 1 doğrusu grafiğin '
       'düşey asimptotudur.', sayi(4, 5, 6, 7, 8), f10(9),
       f'a = 1; f(3) = 1 + b = 4 → b = 3. f(9) = {alt("log","2")}8 + 3 = 6.', sekil=g.svg(), sor='Buna göre f(9) kaçtır?')
# 11
a11 = 9 ** (1 / 2)
g = Graf(-.8, 10.4, -2.2, 2.8, 22, 25)
g.egri(lambda x: L(a11, x), 3 ** -2, 10.2, n=600)
g.kilavuz(9, 2); g.cizgi_px(g.X(0), g.Y(2), g.X(9), g.Y(2), GRI, 1, True); g.nokta(9, 2); g.nokta(1, 0)
g.isaret_x(9); g.isaret_y(2)
g.yazi(1, 0, '1', '#222', 12, 'start', dx=4, dy=16)
T.soru(f'Şekilde f(x) = {alt("log","a")} x fonksiyonunun grafiği verilmiştir.',
       [('−3', -3), ('−2', -2), (f'−{kesir(1, 3)}', -1 / 3), (kesir(1, 3), 1 / 3), ('3', 3)], L(a11, 1 / 27),
       f'{alt("log","a")}9 = 2 → a = 3; f({kesir(1, 27)}) = −3.', sekil=g.svg(),
       sor=f'Buna göre f({kesir(1, 27)}) kaçtır?')
# 12
T.soru('Bir depremin büyüklüğü, A dalga genliği ve A₀ sabit bir genlik olmak üzere M = log ' + kesir('A', 'A₀') +
       ' formülüyle hesaplanıyor.<br>Buna göre büyüklüğü 7 olan depremin dalga genliği, büyüklüğü 5 olan depremin '
       'dalga genliğinin kaç katıdır?', sayi(2, 10, 20, 100, 1000), round(10 ** 7 / 10 ** 5),
       f'7 − 5 = log {kesir("A₁", "A₂")} → {kesir("A₁", "A₂")} = 100.')
# 13
k13 = kokler(lambda x: log2(x * x + 2 * x) - 3, -20, 20)
assert len(k13) == 2
T.soru(f'{alt("log","2")}(x² + 2x) = 3 denkleminin kökler toplamı kaçtır?',
       sayi(-2, 2, 4, 6, 8), round(sum(k13), 6), 'x² + 2x − 8 = 0 → x = 2, −4 (ikisi de geçerli); toplam −2.')
# 14
T.soru('Bir çözeltinin pH değeri, [H<sup>+</sup>] hidrojen iyonu derişimi (mol/L) olmak üzere '
       'pH = −log [H<sup>+</sup>] ile hesaplanır.<br>[H<sup>+</sup>] = 4 · 10<sup>−6</sup> olan çözeltinin pH değeri '
       'kaçtır? (log 2 ≈ 0,3)', sayi(4.6, 5.4, 5.7, 6.4, 6.6), round(-(2 * .3 - 6), 6),
       'pH = 6 − log 4 = 6 − 0,6 = 5,4.')
assert yakin(-log10(4e-6), 5.4, .01)
# 15
a15 = 4 ** (1 / 2)
m15, n15 = a15 ** 5, L(a15, 64)
T.soru(f'Aşağıdaki tabloda f(x) = {alt("log","a")} x fonksiyonunun bazı değerleri verilmiştir.',
       sayi(16, 22, 37, 38, 70), round(m15 + n15, 6), 'log<sub>a</sub>4 = 2 → a = 2; m = 2⁵ = 32, n = 6.',
       sekil=tablo(['x', '4', 'm', '64'], ['f(x)', '2', '5', 'n']), sor='Buna göre m + n toplamı kaçtır?')
# 16
m16 = lambda t: 640 * .5 ** (t / 8)
assert yakin(m16(8), 320)
g = Graf(-3, 46, -50, 700, 4.7, .21, pay=22)
g.egri(m16, 0, 45)
g.kilavuz(8, 320); g.cizgi_px(g.X(0), g.Y(320), g.X(8), g.Y(320), GRI, 1, True)
g.isaret_x(8); g.isaret_y(640); g.isaret_y(320); g.nokta(0, 640); g.nokta(8, 320)
T.soru('Grafikte, radyoaktif bir maddenin gram cinsinden kütlesinin gün cinsinden zamana göre '
       'm(t) = m₀ · (' + kesir(1, 2) + ')<sup>t/T</sup> modeliyle değişimi verilmiştir.',
       sayi(8, 16, 24, 32, 40), tek(lambda t: m16(t) - 20, 0, 100),
       f'm₀ = 640, T = 8. 20 = 640 · ({kesir(1, 2)})<sup>t/8</sup> → t/8 = 5 → t = 40.', sekil=eksen(g, 't', 'm'),
       sor='Buna göre kaç gün sonra 20 gram madde kalır?')
# 17
f17 = lambda x: 2 ** (x - 1) + 3
lg = f'{alt("log","2")}'
adaylar = [(f'{lg}(x − 3) − 1', lambda y: log2(y - 3) - 1), (f'{lg}(x − 1) + 3', lambda y: log2(y - 1) + 3),
           (f'{lg}(x + 3) − 1', lambda y: log2(y + 3) - 1), (f'{lg}(x + 3) + 1', lambda y: log2(y + 3) + 1),
           (f'{lg}(x − 3) + 1', lambda y: log2(y - 3) + 1)]
T.soru(f'f(x) = {us("2","x − 1")} + 3 fonksiyonunun tersi f<sup>−1</sup>(x) aşağıdakilerden hangisidir?',
       [(s, all(yakin(h(f17(t)), t) for t in (-1, 0, 2, 5))) for s, h in adaylar], True,
       f'y − 3 = {us("2","x − 1")} → x = {lg}(y − 3) + 1.')
# 18
f18 = lambda x: L(.5, x - 1)
p = (tamlar(lambda x: f18(x) is not None) == list(range(2, 61)) and kokler(lambda x: x - 1, -5, 5) == [1.0],
     f18(5) > f18(3), yakin(f18(3), -1))
dk = {i + 1 for i, v in enumerate(p) if v}
T.soru(f'f(x) = {alt("log","1/2")}(x − 1) fonksiyonu için'
       + onculler('Tanım kümesi (1, ∞) aralığıdır.', 'Artan bir fonksiyondur.', 'Grafiği (3, −1) noktasından geçer.')
       + 'ifadelerinden hangileri doğrudur?',
       [('I ve III', dk == {1, 3}), ('Yalnız I', dk == {1}), ('Yalnız III', dk == {3}), ('I ve II', dk == {1, 2}),
        ('I, II ve III', dk == {1, 2, 3})], True,
       'x − 1 &gt; 0 → x &gt; 1; taban 1’den küçük olduğundan azalandır; f(3) = −1.')
# 19
T.soru('log 3 ≈ 0,477 alınırsa 3<sup>20</sup> sayısı kaç basamaklıdır?',
       sayi(6, 7, 8, 9, 10), len(str(3 ** 20)), 'log 3²⁰ ≈ 9,54 → 9 + 1 = 10 basamak.')
assert floor(20 * .477) + 1 == len(str(3 ** 20))
# 20
T.soru('Bir şehrin nüfusu her yıl %10 artmaktadır.<br>Buna göre nüfus en az kaç tam yıl sonra başlangıçtaki '
       'nüfusun iki katını geçer? (log 1,1 ≈ 0,04 ve log 2 ≈ 0,3)',
       sayi(4, 5, 6, 7, 8), next(t for t in range(1, 50) if 1.1 ** t >= 2),
       '(1,1)<sup>t</sup> ≥ 2 → 0,04t ≥ 0,3 → t ≥ 7,5 → 8.')
assert ceil(.3 / .04) == 8
# 21
a, b, c = 2, 3, .5
g = Graf(-.7, 7.2, -2.7, 3.1, 28, 25)
g.egri(lambda x: L(a, x), .17, 6.6, n=600)
g.egri(lambda x: L(b, x), .06, 6.6, YESIL, n=900)
g.egri(lambda x: L(c, x), .12, 6, KIRMIZI, n=600)
g.nokta(1, 0); g.yazi(1, 0, '1', '#222', 12, dy=17)
g.yazi(6.6, L(a, 6.6), 'f', MAVI, 14, 'start', dx=6, dy=2)
g.yazi(6.6, L(b, 6.6), 'g', YESIL, 14, 'start', dx=6, dy=1)
g.yazi(6, L(c, 6), 'h', KIRMIZI, 14, 'start', dx=6, dy=4)
s21 = [('a &lt; b &lt; c', a < b < c), ('c &lt; a &lt; b', c < a < b), ('b &lt; a &lt; c', b < a < c),
       ('c &lt; b &lt; a', c < b < a), ('a &lt; c &lt; b', a < c < b)]
T.soru(f'Şekilde f(x) = {alt("log","a")} x, g(x) = {alt("log","b")} x ve h(x) = {alt("log","c")} x '
       'fonksiyonlarının grafikleri verilmiştir.', s21, True,
       'h azalan → c &lt; 1. x &gt; 1 için f &gt; g &gt; 0 → 1 &lt; a &lt; b.', sekil=g.svg(),
       sor='Buna göre a, b ve c’nin sıralanışı aşağıdakilerden hangisidir?')
# 22
k22 = [x for x in tamlar(lambda x: x > 0 and x != 1 and 6 * x - 8 > 0 and yakin(L(x, 6 * x - 8), 2))]
assert k22 == [2, 4]
T.soru(f'{alt("log","x")}(6x − 8) = 2 denkleminin kökler toplamı kaçtır?',
       sayi(2, 4, 5, 6, 8), sum(k22), 'x² = 6x − 8 → x = 2, 4 (koşullar sağlanır); toplam 6.')
# 23
k23 = kokler(lambda t: t * t - t - 2, -10, 10)
kk = [10 ** t for t in k23]
assert all(yakin(x ** log10(x) / (100 * x), 1) for x in kk)
assert yakin(prod(kk), 10)
T.soru('x<sup>log x</sup> = 100x denkleminin kökler çarpımı kaçtır?',
       [(kesir(1, 10), .1), ('1', 1), ('10', 10), ('100', 100), ('1000', 1000)], round(prod(kk), 4),
       f'(log x)² = 2 + log x → log x = 2 veya −1; x = 100, {kesir(1, 10)}.')
# 24
f24 = lambda x: log2(x + 2)
assert yakin(f24(0), 1)
g = Graf(-3.4, 5.6, -2.2, 3.3, 27, 26)
g.parca((-2, -2.2), (-2, 3.1), GRI, 1.3, True)
g.egri(f24, -2 + 2 ** -2.1, 5.4, n=600)
g.nokta(0, 1)
g.yazi(0, 1, '(0, 1)', MAVI, 12, 'end', dx=-7, dy=-8)
g.yazi(-2, 2.8, 'x = −2', GRI, 12, 'end', dx=-4)
T.soru(f'Şekilde f(x) = {alt("log","a")}(x + b) fonksiyonunun grafiği ve x = −2 düşey asimptotu verilmiştir.',
       sayi(2, 3, 4, 5, 6), len(tamlar(lambda x: f24(x) <= 2 + 1e-9)),
       'b = 2, a = 2. 0 &lt; x + 2 ≤ 4 → x = −1, 0, 1, 2.', sekil=g.svg(),
       sor='Buna göre f(x) ≤ 2 eşitsizliğini sağlayan kaç tam sayı vardır?')
# 25
b25 = 15 / 5
assert 5 * b25 ** 2 == 45
T.soru('Bir göldeki nilüfer sayısı f(t) = a · b<sup>t</sup> modeline göre artmaktadır (t: hafta).',
       sayi(135, 225, 315, 405, 1215), round(5 * b25 ** 4), 'a = 5, b = 3 → f(4) = 5 · 3⁴ = 405.',
       sekil=tablo(['t', '0', '1', '2', '4'], ['f(t)', '5', '15', '45', '?']),
       sor='Tabloya göre 4. haftada kaç nilüfer olur?')
# 26
f26 = lambda x: 2 * 3 ** x
assert f26(0) == 2 and f26(2) == 18
g = Graf(-2.4, 2.8, -2.4, 21.5, 34, 7)
g.egri(f26, -2.3, 2.1)
g.nokta(0, 2); g.nokta(2, 18)
g.yazi(0, 2, '(0, 2)', MAVI, 12, 'end', dx=-8, dy=-8)
g.yazi(2, 18, '(2, 18)', MAVI, 12, 'end', dx=-9, dy=2)
T.soru('Şekilde y = k · b<sup>x</sup> fonksiyonunun grafiği verilmiştir.',
       sayi(24, 27, 36, 48, 54), f26(3),
       'k = 2; 2b² = 18 → b = 3. y = 2 · 3³ = 54.', sekil=g.svg(), sor='Buna göre x = 3 için y kaçtır?')
# 27
T.soru('Kandaki bir ilacın miktarı her saat %20 azalmaktadır. Başlangıçta kanda 100 mg ilaç vardır.<br>'
       'Buna göre kaç saat sonra kanda 51,2 mg ilaç kalır?',
       sayi(2, 3, 4, 5, 6), round(tek(lambda t: 100 * .8 ** t - 51.2, 0, 30), 6),
       '(0,8)<sup>t</sup> = 0,512 → t = 3.')
# 28
s28 = tamlar(lambda x: x - 1 > 0 and 5 - x > 0 and L(.5, x - 1) >= L(.5, 5 - x) - 1e-9)
assert s28 == [2, 3]
T.soru(f'{alt("log","0,5")}(x − 1) ≥ {alt("log","0,5")}(5 − x) eşitsizliğini sağlayan kaç tam sayı vardır?',
       sayi(2, 3, 4, 5, 6), len(s28), 'Tanım: 1 &lt; x &lt; 5. Taban 1’den küçük: x − 1 ≤ 5 − x → x ≤ 3; x = 2, 3.')
# 29
k29 = kokler(lambda x: exp(2 * x) - 5 * exp(x) + 6, -5, 5)
assert len(k29) == 2 and yakin(sum(k29), log(6), 1e-6)
T.soru(f'{us("e","2x")} − 5{us("e","x")} + 6 = 0 denkleminin kökler toplamı kaçtır?',
       [('ln 2 · ln 3', log(2) * log(3)), ('ln 5', log(5)), ('ln 6', log(6)), ('5', 5), ('6', 6)], log(6),
       'e<sup>x</sup> = 2 veya 3 → ln 2 + ln 3 = ln 6.')
# 30
d30 = 60 + 10 * .3
assert yakin(10 * log10(2 * 10 ** 6), d30, .02)
T.soru('Ses düzeyi L, ses şiddeti I ve sabit I₀ olmak üzere L = 10 · log ' + kesir('I', 'I₀') + ' desibel (dB) '
       'formülüyle hesaplanır.<br>60 dB ses çıkaran bir makinenin yanında aynı şiddette ses veren ikinci bir makine '
       'çalıştırılıyor. Şiddetler toplandığına göre ses düzeyi kaç dB olur? (log 2 ≈ 0,3)',
       sayi(61, 63, 66, 90, 120), round(d30), 'Şiddet 2 katına çıkar: 60 + 10 · log 2 = 63 dB.')

T.yaz(D)
