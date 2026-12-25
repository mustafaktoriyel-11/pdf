"""TYT Üslü İfadeler testi (30 soru). Kullanım: python3 uret.py  ->  test.html"""
import os, sys
from fractions import Fraction as Q
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.dont_write_bytecode = True
from ayt_test import *

T = Test('tyt-uslu-ifadeler-yeni-nesil-test', 'Üslü İfadeler',
         ['Üslü işlemler', 'Negatif üs ve taban', 'Bilimsel gösterim', 'Üslü denklemler', 'Büyüme modelleri'],
         sure=50, sinav='TYT')

SUP = str.maketrans('0123456789-+nx', '⁰¹²³⁴⁵⁶⁷⁸⁹⁻⁺ⁿˣ')


def p(a, n):
    """aⁿ (HTML)."""
    return us(a, n)


def u(a, n):
    """aⁿ (SVG yazısı)."""
    return f'{a}{str(n).translate(SUP)}'


def im(v):
    return str(v).replace('-', '−')


def rasyonel(v):
    v = Q(v)
    s = str(abs(v.numerator)) if v.denominator == 1 else kesir(abs(v.numerator), v.denominator)
    return ('−' if v < 0 else '') + s


def S(*v):
    """Sayısal şıklar: küçükten büyüğe."""
    return [(rasyonel(i), Q(i)) for i in sorted(v)]


def P(taban, *usler):
    """Aynı tabanlı kuvvet şıkları: üsler küçükten büyüğe."""
    return [(p(taban, n), taban ** n) for n in sorted(usler)]


def us_bul(deger, taban=2):
    [n] = [n for n in range(-80, 200) if Q(taban) ** n == deger]
    return n


def tek(kume):
    kume = list(kume)
    assert len(kume) == 1, kume
    return kume[0]


def oncul_siklari(*kumeler, dogru):
    ad = ('I', 'II', 'III', 'IV')
    def yaz(k):
        r = [ad[i - 1] for i in sorted(k)]
        return 'Yalnız ' + r[0] if len(r) == 1 else ', '.join(r[:-1]) + ' ve ' + r[-1]
    return [(yaz(k), k == dogru) for k in kumeler]


# ============ Üslü işlemler ============
# 1
en, boy = 4 ** 3, 2 ** 5
c = Cizim(300, 138)
k = 3
x0, y0 = 40, 10
c.dik(x0, y0, en * k, boy * k)
c.yazi(x0 + en * k / 2, y0 + boy * k + 22, u(4, 3) + ' cm')
c.yazi(x0 + en * k + 8, y0 + boy * k / 2 + 5, u(2, 5) + ' cm', hiza='start')
T.soru('Kenar uzunlukları şekilde verilen dikdörtgenin alanı kaç santimetrekaredir?',
       [(p(2, 8), 2 ** 8), (p(2, 11), 2 ** 11), (p(2, 15), 2 ** 15), (p(2, 30), 2 ** 30), (p(8, 8), 8 ** 8)],
       dogru=en * boy, sekil=c.svg(),
       cozum=f'4³ = 2⁶ olduğundan alan 2⁶ · 2⁵ = {p(2, us_bul(en * boy))} cm².')

# 2  (yanlış olan eşitlik)
esitlikler = [(f'{p(2,3)} · {p(2,4)} = {p(2,7)}', 2**3 * 2**4 == 2**7),
              (f'{p(3,8)} : {p(3,2)} = {p(3,6)}', Q(3**8, 3**2) == 3**6),
              (f'({p(5,2)})³ = {p(5,6)}', (5**2)**3 == 5**6),
              (f'{p(2,5)} · {p(3,5)} = {p(6,5)}', 2**5 * 3**5 == 6**5),
              (f'{p(4,2)} + {p(4,2)} = {p(4,4)}', 4**2 + 4**2 == 4**4)]
T.soru('Aşağıdaki eşitliklerden hangisi <b>yanlıştır</b>?', [(m, not d) for m, d in esitlikler], dogru=True,
       cozum=f'4² + 4² = 2 · 4² = 32 eder; {p(4,4)} = 256 değildir.')

# 3  (çarpma tablosu)
sut1, sat2 = 4 ** 2, 8
h1, h2 = 2 ** 9, 2 ** 8
A, B = Q(h1, sut1), Q(h2, sat2)
T.soru('Aşağıdaki çarpma tablosunda her kutuya, bulunduğu satır ve sütunun başındaki sayıların çarpımı yazılacaktır. Kutulardan ikisi doldurulmuştur.',
       P(2, 8, 10, 12, 17, 25), dogru=A * B,
       sekil=tablo(['×', p(4, 2), 'B'], ['A', p(2, 9), '?'], [str(sat2), '', p(2, 8)]),
       sor='Buna göre “?” yazan kutudaki sayı kaçtır?',
       cozum=f'A = {p(2,9)} : {p(2,4)} = {p(2,us_bul(A))}, B = {p(2,8)} : {p(2,3)} = {p(2,us_bul(B))} → A · B = {p(2,us_bul(A*B))}.')

# 4  (hatalı adım)
adimlar = [(Q(9**4), Q(3**8)), (Q(27**3), Q(3**9)), (Q(3**8 * 3**5), Q(3**40)), (Q(3**40, 3**9), Q(3**31))]
ilk = next(i for i, (a, b) in enumerate(adimlar, 1) if a != b)
T.soru(f'Bir öğrenci {kesir(p(9,4) + " · " + p(3,5), p(27,3))} işlemini aşağıdaki adımlarla yapmıştır.',
       [(a, i == ilk) for i, a in enumerate(('I', 'II', 'III', 'IV'), 1)] + [('Hata yok', ilk == 0)], dogru=True,
       sekil=tablo(['I', f'{p(9,4)} = {p(3,8)}'], ['II', f'{p(27,3)} = {p(3,9)}'],
                   ['III', f'{p(3,8)} · {p(3,5)} = {p(3,40)}'], ['IV', f'{p(3,40)} : {p(3,9)} = {p(3,31)}']),
       sor='Buna göre ilk hata hangi adımda yapılmıştır?',
       cozum=f'III. adımda üsler toplanmalıydı: {p(3,8)} · {p(3,5)} = {p(3,13)}.')

# 5  (işlem makinesi)
cikti = 2 ** 15
giris = tek(x for x in range(1, 2000) if x ** 3 * 8 == cikti)
c = Cizim(304, 62)
def ok_(a, b, y=34):
    c.cizgi(a, y, b - 5, y, GRI, 1.8)
    c.yol(f'M{b} {y}l-8 -4.5v9z', GRI, GRI, 0)
c.yazi(12, 39, 'n', 15)
ok_(24, 50)
c.dik(50, 16, 72, 36, rx=8); c.yazi(86, 39, 'Küpünü al', 10.5)
ok_(122, 148)
c.dik(148, 16, 72, 36, rx=8); c.yazi(184, 39, '8 ile çarp', 10.5)
ok_(220, 252)
c.yazi(276, 39, u(2, 15), 16, TURUNCU)
T.soru('Şekildeki işlem makinesine pozitif bir n sayısı girildiğinde sonuç 2¹⁵ oluyor.',
       S(2, 4, 8, 12, 16), dogru=giris, sekil=c.svg(), sor='Buna göre n kaçtır?',
       cozum=f'n³ · 2³ = {p(2,15)} → n³ = {p(2,12)} → n = {p(2,4)} = 16.')

# 6
x = 3 ** 5
kat = Q(3**7 + 3**6 - 3**5, x)
T.soru(f'x = {p(3,5)} olduğuna göre {p(3,7)} + {p(3,6)} − {p(3,5)} ifadesinin x türünden eşiti nedir?',
       [(f'{n}x', Q(n)) for n in (3, 7, 9, 10, 11)], dogru=kat,
       cozum=f'{p(3,7)} = 9x, {p(3,6)} = 3x → 9x + 3x − x = {kat}x.')

# 7  (öncüllü)
N = range(1, 9)
dk = {i for i, f in enumerate((lambda n: 4**n == (2**n)**2, lambda n: 2**n + 2**n == 2**(n+1),
                               lambda n: 2**n * 3**n == 6**(2*n)), 1) if all(f(n) for n in N)}
T.soru('n pozitif bir tam sayıdır.' + onculler(f'{p(4,"n")} = ({p(2,"n")})²', f'{p(2,"n")} + {p(2,"n")} = {p(2,"n+1")}',
                                              f'{p(2,"n")} · {p(3,"n")} = {p(6,"2n")}') +
       'ifadelerinden hangileri her zaman doğrudur?',
       oncul_siklari({1}, {2}, {1, 2}, {1, 3}, {1, 2, 3}, dogru=dk), dogru=True,
       cozum=f'I ve II doğrudur. III yanlıştır: {p(2,"n")} · {p(3,"n")} = {p(6,"n")}.')

# 8
secenek = {'a³ · b²': lambda a, b: a**3 * b**2, 'a² · b³': lambda a, b: a**2 * b**3,
           'a³ + b²': lambda a, b: a**3 + b**2, 'a⁶ · b⁶': lambda a, b: a**6 * b**6,
           '6 · a · b': lambda a, b: 6 * a * b}
T.soru(f'n pozitif bir tam sayı, a = {p(2,"n")} ve b = {p(3,"n")} olduğuna göre {p(72,"n")} ifadesinin a ve b türünden eşiti nedir?',
       [(m, all(f(2**n, 3**n) == 72**n for n in N)) for m, f in secenek.items()], dogru=True,
       cozum=f'72 = 2³ · 3² → {p(72,"n")} = ({p(2,"n")})³ · ({p(3,"n")})² = a³ · b².')

# 9
b_ay, k_ay = 3 ** 4, 3 ** 2
adet = (b_ay // k_ay) ** 3
T.soru(f'Bir ayrıtı {p(3,4)} cm olan küp biçimindeki bir kutu, bir ayrıtı {p(3,2)} cm olan küp biçimindeki özdeş '
       'kutucuklarla hiç boşluk kalmayacak biçimde doldurulacaktır.<br>Buna göre kaç kutucuk gerekir?',
       P(3, 2, 3, 4, 5, 6), dogru=adet,
       cozum=f'Her ayrıt boyunca {p(3,4)} : {p(3,2)} = {p(3,2)} kutucuk dizilir → ({p(3,2)})³ = {p(3,6)}.')

# 10
iki_us, bes_us = 11, 13
say = 2**iki_us * 5**bes_us
fark = bes_us - iki_us
T.soru(f'{p(2,iki_us)} · {p(5,bes_us)} sayısı kaç basamaklıdır?', S(11, 12, 13, 14, 24), dogru=len(str(say)),
       cozum=f'{p(2,iki_us)} · {p(5,bes_us)} = {p(5,fark)} · {p(10,iki_us)} = {5**fark} · {p(10,iki_us)} → {len(str(5**fark))} + {iki_us} = {len(str(say))} basamak.')

# 11
d = {'a': 2**60, 'b': 3**40, 'c': 5**20}
sira = ' &lt; '.join(sorted(d, key=d.get))
T.soru(f'a = {p(2,60)}, b = {p(3,40)} ve c = {p(5,20)} sayıları için aşağıdaki sıralamalardan hangisi doğrudur?',
       [(s, s == sira) for s in ('a &lt; b &lt; c', 'a &lt; c &lt; b', 'b &lt; a &lt; c', 'c &lt; a &lt; b',
                                  'c &lt; b &lt; a')], dogru=True,
       cozum=f'a = {p(8,20)}, b = {p(9,20)}, c = {p(5,20)} → c &lt; a &lt; b.')

# ============ Negatif üs ve taban ============
# 12
K, L, M = Q(3)**0, Q(3)**-1, Q(3)**-2
T.soru('Aşağıdaki tabloda 3 sayısının bazı kuvvetleri verilmiştir. Üs 1 azaldıkça sonuç belli bir kurala göre değişmektedir.',
       S(Q(1, 3), Q(2, 3), Q(4, 3), 3, 4), dogru=K + M / L * 9,
       sekil=tablo(['n', '2', '1', '0', '−1', '−2'], [p(3, 'n'), '9', '3', 'K', 'L', 'M']),
       sor='Buna göre K + 9 · M : L işleminin sonucu kaçtır?',
       cozum=f'K = 1, L = {kesir(1,3)}, M = {kesir(1,9)} → 9 · M = 1, 1 : L = 3 → 1 + 3 = 4.')

# 13
deg = [Q(-(5**2)), Q(-5)**-2, -(Q(-5)**3), -(Q(-5)**0)]
poz = {i for i, v in enumerate(deg, 1) if v > 0}
T.soru(onculler('−5²', p('(−5)', -2), '−(−5)³', '−(−5)⁰') + 'ifadelerinden hangilerinin değeri pozitiftir?',
       oncul_siklari({2}, {3}, {1, 2}, {2, 3}, {2, 3, 4}, dogru=poz), dogru=True,
       cozum=f'Değerler sırasıyla −25, {kesir(1,25)}, 125, −1 → yalnız II ve III pozitiftir.')

# 14 (sayı doğrusu)
nok = {'K': Q(-3, 4), 'L': Q(-1, 4), 'M': Q(1, 4), 'N': Q(1, 2), 'P': Q(3, 4)}
hedef = Q(-2)**-2 + Q(-2)**-1
c = Cizim(304, 66)
X = lambda v: 152 + float(v) * 132
c.cizgi(6, 36, 298, 36, KOYU, 1.4)
for i in range(-4, 5):
    c.cizgi(X(Q(i, 4)), 31, X(Q(i, 4)), 41, KOYU, 1.2)
for v in (-1, 0, 1):
    c.yazi(X(v), 58, im(v), 12, KOYU)
for ad, v in nok.items():
    c.daire(X(v), 36, 3.8, TURUNCU, TURUNCU, 1)
    c.yazi(X(v), 21, ad, 13)
T.soru('Aşağıdaki sayı doğrusunda −1 ile 1 arası 8 eş parçaya ayrılmıştır.',
       [(a, v == hedef) for a, v in nok.items()], dogru=True, sekil=c.svg(),
       sor=f'Buna göre {p("(−2)",-2)} + {p("(−2)",-1)} sayısı hangi noktaya karşılık gelir?',
       cozum=f'{kesir(1,4)} + (−{kesir(1,2)}) = −{kesir(1,4)} → L noktası.')

# 15
d = {'a': Q(-2)**-3, 'b': Q(-3)**-2, 'c': -(Q(4)**-1)}
sira = ' &lt; '.join(sorted(d, key=d.get))
T.soru(f'a = {p("(−2)",-3)}, b = {p("(−3)",-2)} ve c = −{p(4,-1)} sayıları için aşağıdaki sıralamalardan hangisi doğrudur?',
       [(s, s == sira) for s in ('a &lt; b &lt; c', 'a &lt; c &lt; b', 'b &lt; c &lt; a', 'c &lt; a &lt; b',
                                  'c &lt; b &lt; a')], dogru=True,
       cozum=f'a = −{kesir(1,8)}, b = {kesir(1,9)}, c = −{kesir(1,4)} → c &lt; a &lt; b.')

# 16
isaret = {(Q(-2)**(2*n+1) * Q(-3)**(2*n)) > 0 for n in range(1, 12)}
sec = [('Her zaman pozitiftir.', isaret == {True}), ('Her zaman negatiftir.', isaret == {False}),
       ('n tek ise pozitif, çift ise negatiftir.',
        all(((Q(-2)**(2*n+1) * Q(-3)**(2*n)) > 0) == (n % 2 == 1) for n in range(1, 12))),
       ('n çift ise pozitif, tek ise negatiftir.',
        all(((Q(-2)**(2*n+1) * Q(-3)**(2*n)) > 0) == (n % 2 == 0) for n in range(1, 12))),
       ('Sıfıra eşittir.', all(Q(-2)**(2*n+1) * Q(-3)**(2*n) == 0 for n in range(1, 12)))]
T.soru(f'n pozitif bir tam sayı olmak üzere {p("(−2)","2n+1")} · {p("(−3)","2n")} ifadesi için aşağıdakilerden hangisi doğrudur?',
       sec, dogru=True, cozum='2n + 1 tek olduğundan ilk çarpan negatif, 2n çift olduğundan ikinci çarpan pozitiftir.')

# 17
orn = [(Q(a, 2), n) for a in range(-7, 0) for n in range(1, 7)]
fs = {p('a', '2n'): lambda a, n: a**(2*n), p('a', 'n'): lambda a, n: a**n,
      p('a', '2n+1'): lambda a, n: a**(2*n+1), '−' + p('a', '2n'): lambda a, n: -a**(2*n),
      p('a', -1): lambda a, n: a**-1}
T.soru('a negatif bir gerçek sayı ve n pozitif bir tam sayıdır.<br>Buna göre aşağıdakilerden hangisi her zaman pozitiftir?',
       [(m, all(f(a, n) > 0 for a, n in orn)) for m, f in fs.items()], dogru=True,
       cozum=f'2n çift sayıdır; negatif sayının çift kuvveti pozitiftir: {p("a","2n")} &gt; 0.')

# ============ Bilimsel gösterim ============
# 18
v = Q('0.000072')
[(a_, n_)] = [(v / Q(10)**n, n) for n in range(-12, 12) if 1 <= v / Q(10)**n < 10]
def on(x):
    s = f'{float(x):g}'.replace('.', ',')
    return s.replace('-', '−')
T.soru('0,000 072 sayısının bilimsel gösterimi a · 10<sup>n</sup> olduğuna göre a + n toplamı kaçtır?',
       [(on(x), x) for x in sorted((Q('1.2'), Q('2.2'), Q('3.2'), Q('12.2'), Q('13.2')))], dogru=a_ + n_,
       cozum=f'0,000 072 = 7,2 · {p(10,-5)} → 7,2 + (−5) = 2,2.')

# 19
d = {'K': 52 * 10**4, 'L': 6 * 10**5, 'M': Q(48, 100) * 10**6}
sira = ' &gt; '.join(sorted(d, key=d.get, reverse=True))
T.soru('Üç şehirden derlenen geri dönüştürülen atık miktarları aşağıdaki tabloda verilmiştir.',
       [(s, s == sira) for s in ('K &gt; L &gt; M', 'K &gt; M &gt; L', 'L &gt; K &gt; M', 'L &gt; M &gt; K',
                                  'M &gt; L &gt; K')], dogru=True,
       sekil=tablo(['Şehir', 'K', 'L', 'M'], ['Atık (kg)', f'52 · {p(10,4)}', f'6 · {p(10,5)}', f'0,48 · {p(10,6)}']),
       sor='Buna göre şehirlerin atık miktarlarına göre büyükten küçüğe sıralanışı hangisidir?',
       cozum=f'K = 5,2 · {p(10,5)}, L = 6 · {p(10,5)}, M = 4,8 · {p(10,5)} → L &gt; K &gt; M.')

# 20
virus_nm, sac = 100, 8 * Q(10)**-5
oran = sac / (virus_nm * Q(10)**-9)
T.soru('Aşağıdaki tabloda bir virüsün çapı ile bir saç telinin kalınlığı verilmiştir. (1 nanometre = 10<sup>−9</sup> metre)',
       S(8, 80, 800, 8000, 80000), dogru=oran,
       sekil=tablo(['', 'Uzunluk'], ['Virüs çapı', f'{virus_nm} nanometre'], ['Saç teli kalınlığı', f'8 · {p(10,-5)} metre']),
       sor='Buna göre saç telinin kalınlığı virüsün çapının kaç katıdır?',
       cozum=f'100 nm = {p(10,-7)} m → 8 · {p(10,-5)} : {p(10,-7)} = 800.')

# 21
boy_b, yol = 2 * Q(10)**-6, Q(1, 100)
T.soru(f'Her birinin uzunluğu 2 · {p(10,-6)} m olan bakteriler, aralarında boşluk kalmadan uç uca dizilerek '
       '1 cm uzunluğunda bir sıra oluşturuyor.<br>Buna göre sırada kaç bakteri vardır?',
       [(f'5 · {p(10,3)}', 5000), (f'2 · {p(10,4)}', 20000), (f'5 · {p(10,4)}', 50000),
        (f'2 · {p(10,5)}', 200000), (f'5 · {p(10,5)}', 500000)], dogru=yol / boy_b,
       cozum=f'1 cm = {p(10,-2)} m → {p(10,-2)} : (2 · {p(10,-6)}) = 0,5 · {p(10,4)} = 5 · {p(10,3)}.')

# ============ Üslü denklemler ============
# 22
coz = tek(x for x in range(-30, 31) if Q(4)**x == Q(8)**(x - 1))
T.soru(f'{p(4,"x")} = {p(8,"x−1")} olduğuna göre x kaçtır?', S(-3, -1, 1, 2, 3), dogru=coz,
       cozum=f'{p(2,"2x")} = {p(2,"3x−3")} → 2x = 3x − 3 → x = 3.')

# 23
toplam_ = 117
x = tek(x for x in range(-5, 12) if Q(3)**(x+2) + Q(3)**(x+1) + Q(3)**x == toplam_)
parca_ = [3**(x+2), 3**(x+1), 3**x]
c = Cizim(304, 82)
x0 = 12
for h, ad, dol in zip(parca_, (u(3, 'x+2'), u(3, 'x+1'), u(3, 'x')), (DOLGU, ACIK, '#ffe3c7')):
    w = 280 * h / toplam_
    c.dik(x0, 10, w, 30, dol)
    c.yazi(x0 + w / 2, 30, ad, 12)
    x0 += w
c.yol('M12 47v8H292v-8', 'none', GRI, 1.3)
c.yazi(152, 74, f'{toplam_} litre', 13)
T.soru('Üç su deposunun hacimleri litre türünden aşağıda ölçekli olarak gösterilmiştir. Depoların hacimleri toplamı 117 litredir.',
       S(27, 39, 81, 108, 243), dogru=max(parca_), sekil=c.svg(),
       sor='Buna göre en büyük deponun hacmi kaç litredir?',
       cozum=f'{p(3,"x")} · (9 + 3 + 1) = 117 → {p(3,"x")} = 9 → en büyük hacim 9 · 9 = 81.')

# 24  (2^x = 5  ->  4^(x+1) = 4·(2^x)^2)
iki_x = 5
T.soru(f'{p(2,"x")} = 5 olduğuna göre {p(4,"x+1")} ifadesinin değeri kaçtır?',
       S(20, 40, 50, 100, 625), dogru=4 * iki_x**2,
       cozum=f'{p(4,"x+1")} = 4 · ({p(2,"x")})² = 4 · 25 = 100.')

# 25
kokler = [x for x in range(-60, 61) if not (x == 3 and x + 2 <= 0) and Q(x - 3)**(x + 2) == 1]
T.soru(f'{p("(x − 3)","x+2")} = 1 eşitliğini sağlayan x tam sayılarının toplamı kaçtır?',
       S(-2, 2, 4, 6, 8), dogru=sum(kokler),
       cozum='x = 4 (taban 1), x = −2 (üs 0), x = 2 (taban −1, üs çift) → 4 − 2 + 2 = 4.')

# 26
orn = [Q(i, 1) for i in range(-6, 7)]
dk = {i for i, f in enumerate((lambda x, y: not (Q(2)**x == Q(2)**y) or x == y,
                               lambda x, y: not (x**2 == y**2) or x == y,
                               lambda x, y: not (Q(1)**x == Q(1)**y) or x == y), 1)
      if all(f(int(x), int(y)) for x in orn for y in orn)}
T.soru('x ve y tam sayıları için' + onculler(f'{p(2,"x")} = {p(2,"y")} ise x = y’dir.', 'x² = y² ise x = y’dir.',
                                            f'{p(1,"x")} = {p(1,"y")} ise x = y’dir.') +
       'ifadelerinden hangileri her zaman doğrudur?',
       oncul_siklari({1}, {2}, {1, 2}, {1, 3}, {1, 2, 3}, dogru=dk), dogru=True,
       cozum='II: x = 2, y = −2 olabilir. III: 1’in bütün kuvvetleri 1’dir. Yalnız I doğrudur.')

# ============ Büyüme modelleri ============
# 27 (yarılanma grafiği)
M0, T_, son = 640, 5, 30
veri = [(t, M0 // 2**(t // T_)) for t in (0, 5, 10)]
g = Graf(0, 34, 0, 700, 6.8, .23, pay=36)
for t, m in veri:
    if t:
        g.kilavuz(t, m)
        g.cizgi_px(g.X(0), g.Y(m), g.X(t), g.Y(m), GRI, 1, True)
        g.isaret_x(t)
    g.isaret_y(m)
    g.nokta(t, m, TURUNCU)
g.isaret_x(son)
g.yazi_px(g.X(0) - 8, g.Y(0) + 15, '0', '#222', 12, 'end')
sv = g.svg().replace('>x</text>', '>gün</text>').replace('>y</text>', '>g</text>')
T.soru('Radyoaktif bir maddenin kütlesi, eşit zaman aralıklarında yarıya inmektedir. Grafikte maddenin bazı günlerdeki kütlesi gösterilmiştir.',
       S(10, 20, 40, 80, 160), dogru=Q(M0, 2**(son // T_)), sekil=sv,
       sor='Buna göre 30. günün sonunda maddenin kütlesi kaç gram olur?',
       cozum=f'Kütle 5 günde bir yarılanır; 30 günde 6 kez: 640 : {p(2,6)} = 10 g.')

# 28
tam = 20
gun = tek(n for n in range(0, 41) if Q(2)**(n - tam) == Q(1, 4))
T.soru('Bir göldeki nilüferlerin kapladığı alan her gün bir önceki günün 2 katına çıkmaktadır. Nilüferler gölün tamamını '
       '20. günün sonunda kaplamıştır.<br>Buna göre gölün dörtte biri kaçıncı günün sonunda kaplanmıştır?',
       S(5, 10, 16, 18, 19), dogru=gun,
       cozum='Geriye doğru her gün alan yarıya iner: 19. gün yarısı, 18. gün dörtte biri.')

# 29 (ağaç)
c = Cizim(304, 128)
kokx = 188
orta = [kokx - 78, kokx, kokx + 78]
for i, xo in enumerate(orta):
    c.cizgi(kokx, 18, xo, 64, GRI, 1.3)
    for j in (-1, 0, 1):
        c.cizgi(xo, 64, xo + j * 24, 110, GRI, 1.3)
c.daire(kokx, 18, 8, DOLGU)
for xo in orta:
    c.daire(xo, 64, 7, DOLGU)
    for j in (-1, 0, 1):
        c.daire(xo + j * 24, 110, 6, DOLGU)
for y, ad in ((22, 'başta'), (68, '1. adım'), (114, '2. adım')):
    c.yazi(4, y, ad, 12, GRI, 'start')
adim = next(n for n in range(100) if 3**n > 1000)
T.soru('Bir kâğıt 3 eş parçaya kesiliyor. Sonraki her adımda elde edilen parçaların her biri yeniden 3 eş parçaya kesiliyor. '
       'İlk iki adım şekilde modellenmiştir.', S(7, 8, 9, 10, 11), dogru=adim, sekil=c.svg(),
       sor='Buna göre parça sayısı ilk kez kaçıncı adımın sonunda 1000’i geçer?',
       cozum=f'n. adımda {p(3,"n")} parça olur: {p(3,6)} = 729, {p(3,7)} = 2187 → 7. adım.')

# 30
odenen = [2**(g_ - 1) for g_ in range(1, 11)]
T.soru('Bir öğrenci kumbarasına her gün, bir önceki gün attığının 2 katı kadar para atmaktadır. İlk üç günde attığı '
       'paralar tabloda verilmiştir.', S(512, 1023, 1024, 2047, 2048), dogru=sum(odenen),
       sekil=tablo(['Gün', 1, 2, 3], ['Atılan (TL)', *odenen[:3]]),
       sor='Buna göre ilk 10 günde kumbaraya toplam kaç TL atılmıştır?',
       cozum=f'1 + 2 + 4 + … + {p(2,9)} = {p(2,10)} − 1 = 1023 TL.')

T.yaz(D)
