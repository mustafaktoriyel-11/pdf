"""TYT Temel Kavramlar 1 testi (30 soru). Kullanım: python3 uret.py  ->  test.html"""
import os, sys, math, itertools
from fractions import Fraction as Q
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.dont_write_bytecode = True
from ayt_test import *
import sympy as sp

T = Test('tyt-temel-kavramlar-1-yeni-nesil-test', 'Temel Kavramlar 1',
         ['Rakam ve sayı', 'Sayı kümeleri', 'İşlem önceliği', 'Tek ve çift sayılar',
          'Pozitif ve negatif sayılar', 'Ardışık sayılar ve toplamları'], sure=50, sinav='TYT')


def say(v):
    return str(v).replace('-', '−')


def S(*v):
    """Sayısal şıklar: küçükten büyüğe."""
    return [(say(i), i) for i in sorted(v)]


def K(dogru_kume, *secenek):
    """Öncül şıkları: (yazı, küme doğru mu)."""
    ad = lambda k: 'Yalnız ' + k[0] if len(k) == 1 else (' ve '.join(k) if len(k) == 2 else ', '.join(k[:-1]) + ' ve ' + k[-1])
    return [(ad(k), list(k) == dogru_kume) for k in secenek]


ARA = range(-12, 13)
ROMA = ['I', 'II', 'III']

# ---------------- Rakam ve sayı ----------------
# 1
rakam = range(10)
o = [all(r >= 0 and r == int(r) for r in rakam),
     all(n in rakam for n in range(0, 1000)),
     min(range(10, 100)) + max(rakam) == 19]
dk_ = [r for r, v in zip(ROMA, o) if v]
T.soru('Aşağıdaki ifadeler veriliyor.'
       + onculler('Her rakam bir doğal sayıdır.', 'Her doğal sayı bir rakamdır.',
                  'En küçük iki basamaklı doğal sayı ile en büyük rakamın toplamı 19’dur.')
       + 'Buna göre ifadelerden hangileri doğrudur?',
       K(dk_, ['I'], ['I', 'II'], ['II', 'III'], ['I', 'III'], ['I', 'II', 'III']), dogru=True,
       cozum='Rakamlar 0–9 arasındaki doğal sayılardır; 10 doğal sayıdır ama rakam değildir (II yanlış). 10 + 9 = 19.')

# 2
farkli = [n for n in range(100, 1000) if len(set(str(n))) == 3]
buyuk = max(n for n in farkli if n % 2 == 0)
kucuk = min(n for n in farkli if n % 2 == 1)
T.soru('Rakamları farklı üç basamaklı en büyük çift doğal sayıdan, rakamları farklı üç basamaklı en küçük tek '
       'doğal sayı çıkarılıyor.<br>Buna göre sonuç kaçtır?', S(881, 883, 885, 887, 897), dogru=buyuk - kucuk,
       cozum=f'En büyük çift: {buyuk}, en küçük tek: {kucuk} → {buyuk} − {kucuk} = {buyuk - kucuk}.')

# 3
top, fark = 12, 36
(ab,) = [n for n in range(10, 100) if sum(map(int, str(n))) == top and int(str(n)[::-1]) - n == fark]
T.soru(f'İki basamaklı AB sayısının rakamları toplamı {top}’dir. Rakamlarının yeri değiştirilerek elde edilen BA sayısı, '
       f'AB sayısından {fark} fazladır.<br>Buna göre AB sayısı kaçtır?', S(39, 48, 57, 66, 84), dogru=ab,
       cozum=f'BA − AB = 9(B − A) = 36 → B − A = 4; A + B = 12 → A = 4, B = 8.')

# 4
hedef = 20
kk = min(n for n in range(100, 1000) if sum(map(int, str(n))) == hedef)
T.soru(f'Rakamları toplamı {hedef} olan üç basamaklı en küçük doğal sayı kaçtır?',
       S(299, 389, 479, 569, 992), dogru=kk,
       cozum='Yüzler basamağı küçük olmalıdır; diğer iki rakam en çok 9 + 9 = 18 eder → 299.')

# 5
son = 120
adet = sum(len(str(n)) for n in range(1, son + 1))
T.soru(f'{son} sayfalık bir kitabın sayfaları 1’den başlayarak numaralandırılıyor.<br>'
       'Buna göre bu işlem için toplam kaç rakam yazılır?', S(240, 249, 252, 255, 360), dogru=adet,
       cozum='1–9: 9; 10–99: 90 · 2 = 180; 100–120: 21 · 3 = 63 → 252.')

# ---------------- Sayı kümeleri ----------------
# 6
c = Cizim(300, 150)
c.dik(2, 2, 296, 146, '#fff', LACIVERT, rx=8)
c.dik(10, 26, 210, 114, ACIK, MAVI, rx=7)
c.dik(18, 50, 150, 82, DOLGU, MAVI, rx=6)
c.dik(26, 74, 84, 50, '#fff', MAVI, rx=5)
c.yazi(10, 18, 'R', 13, LACIVERT, 'start')
c.yazi(18, 42, 'Q', 13, MAVI, 'start')
c.yazi(26, 66, 'Z', 13, MAVI, 'start')
c.yazi(34, 90, 'N', 13, MAVI, 'start')
c.yazi(76, 108, 'I', 16, TURUNCU)
c.yazi(139, 108, 'II', 16, TURUNCU)
c.yazi(194, 108, 'III', 16, TURUNCU)
c.yazi(259, 108, 'IV', 16, TURUNCU)


def bolge(v):
    v = sp.nsimplify(v)
    if v.is_integer:
        return 'I' if v >= 0 else 'II'
    return 'III' if v.is_rational else 'IV'


es = [('0', sp.Integer(0), 'I'), (f'−{kesir(6, 2)}', sp.Rational(-6, 2), 'II'), ('1,5', sp.Rational(3, 2), 'III'),
      (kok('16'), sp.sqrt(16), 'I'), (kok('10'), sp.sqrt(10), 'III')]
T.soru('Aşağıdaki şemada N, Z, Q ve R sayı kümeleri gösterilmiş, oluşan bölgeler I, II, III ve IV ile adlandırılmıştır.',
       [(f'{y} → {b}', bolge(v) != b) for y, v, b in es], dogru=True, sekil=c.svg(),
       sor='Buna göre aşağıdaki “sayı → bölge” eşleştirmelerinden hangisi <b>yanlıştır</b>?',
       cozum=f'{kok("10")} irrasyoneldir; III. değil IV. bölgededir.')

# 7
kartlar = [('−3', sp.Integer(-3)), (kesir(2, 3), sp.Rational(2, 3)), (kok('16'), sp.sqrt(16)), ('0', sp.Integer(0)),
           ('−1,5', sp.Rational(-3, 2)), (kesir(7, 7), sp.Integer(7) / 7), (f'−{kesir(12, 4)}', sp.Rational(-12, 4)),
           (kok('5'), sp.sqrt(5))]
kart = ('<div style="display:grid;grid-template-columns:repeat(4,52px);gap:8px">'
        + ''.join(f'<div style="border:1.6px solid {MAVI};background:{ACIK};border-radius:6px;height:40px;display:flex;'
                  f'align-items:center;justify-content:center;font-weight:700;color:{LACIVERT};font-size:14px">{y}</div>'
                  for y, _ in kartlar) + '</div>')
tam = sum(1 for _, v in kartlar if v.is_integer)
T.soru('Aşağıdaki kartların her birinde bir sayı yazılıdır.', S(3, 4, 5, 6, 7), dogru=tam, sekil=kart,
       sor='Buna göre bu kartlardan kaçında bir tam sayı yazılıdır?',
       cozum=f'Tam sayılar: −3, {kok("16")} = 4, 0, {kesir(7, 7)} = 1, −{kesir(12, 4)} = −3 → 5 kart.')

# 8
r2 = sp.sqrt(2)
o1 = all((x + y).is_irrational for x in (r2, -r2, sp.pi) for y in (r2, -r2, sp.pi))
o2 = all(sp.Integer(n).is_rational for n in ARA)
o3 = all((sp.Rational(p, 3) + y).is_irrational for p in ARA for y in (r2, -r2, sp.pi))
dk_ = [r for r, v in zip(ROMA, (o1, o2, o3)) if v]
T.soru('Sayı kümeleri ile ilgili aşağıdaki ifadeler veriliyor.'
       + onculler('İki irrasyonel sayının toplamı her zaman irrasyoneldir.', 'Her tam sayı bir rasyonel sayıdır.',
                  'Bir rasyonel sayı ile bir irrasyonel sayının toplamı irrasyoneldir.')
       + 'Buna göre ifadelerden hangileri doğrudur?',
       K(dk_, ['II', 'III'], ['I'], ['II'], ['I', 'III'], ['I', 'II', 'III']), dogru=True,
       cozum=f'I yanlıştır: {kok("2")} + (−{kok("2")}) = 0 rasyoneldir. II ve III doğrudur.')

# 9
sec = [(kok('0,04'), sp.sqrt(sp.Rational(4, 100))), ('0,444…', sp.Rational(4, 9)), (f'−{kok("64")}', -sp.sqrt(64)),
       (kok('1,6'), sp.sqrt(sp.Rational(16, 10))), (kok('6,25'), sp.sqrt(sp.Rational(625, 100)))]
T.soru('Aşağıdakilerden hangisi irrasyonel sayıdır?', [(y, bool(v.is_irrational)) for y, v in sec], dogru=True,
       cozum=f'{kok("1,6")} rasyonel değildir. {kok("0,04")} = 0,2; {kok("6,25")} = 2,5; −{kok("64")} = −8; 0,444… = {kesir(4, 9)}.')

# ---------------- İşlem önceliği ----------------
# 10
v = Q(24, 4) * 3 - 2 * (5 - 8)
T.soru('24 : 4 · 3 − 2 · (5 − 8)<br>işleminin sonucu kaçtır?', S(-48, 0, 8, 12, 24), dogru=int(v),
       cozum='24 : 4 · 3 = 18 ve 2 · (−3) = −6 → 18 − (−6) = 24.')

# 11
adim = [('20 − 2 · 4² : 8', 20 - Q(2 * 4**2, 8)), ('20 − 8² : 8', 20 - Q(8**2, 8)),
        ('20 − 64 : 8', 20 - Q(64, 8)), ('12', Q(12))]
once = 20 - Q(2 * (7 - 3)**2, 8)
ilk = next(i for i, (_, d) in enumerate(adim, 1) if d != once)
T.soru('Bir öğrenci 20 − 2 · (7 − 3)² : 8 işlemini aşağıdaki gibi yapmıştır.',
       [(f'{i}. adım', i == ilk) for i in range(1, 5)] + [('Hata yoktur.', False)], dogru=True,
       sekil=tablo(*[[f'{i}. adım', a] for i, (a, _) in enumerate(adim, 1)]),
       sor='Buna göre ilk hata hangi adımda yapılmıştır?',
       cozum='Üs, çarpmadan önce gelir: 2 · 4² = 2 · 16 = 32. 2. adımda 2 · 4 önce yapılmıştır; doğru sonuç 16’dır.')

# 12
a, b, cc = 2**3 - 3**2, (-2)**3 + 3**2, -2**2 + 2
deg = dict(a=a, b=b, c=cc)
T.soru('a = 2³ − 3², b = (−2)³ + 3² ve c = −2² + 2<br>olduğuna göre a, b ve c’nin doğru sıralanışı aşağıdakilerden hangisidir?',
       [(' &lt; '.join(s), deg[s[0]] < deg[s[1]] < deg[s[2]]) for s in ('abc', 'acb', 'bac', 'cba', 'cab')], dogru=True,
       cozum='a = 8 − 9 = −1, b = −8 + 9 = 1, c = −4 + 2 = −2 → c &lt; a &lt; b.')

# 13
c = Cizim(180, 46)
for x in (8, 76, 144):
    c.dik(x, 8, 30, 30, ACIK, MAVI, rx=4)
c.yazi(57, 29, '+', 18)
c.yazi(125, 29, '·', 20)
enb = max(p + q * r for p, q, r in itertools.permutations(range(10), 3))
T.soru('Aşağıdaki kutuların her birine birbirinden farklı birer rakam yazılacaktır.', S(72, 79, 80, 89, 135), dogru=enb,
       sekil=c.svg(), sor='Buna göre işlemin sonucu en çok kaç olur?',
       cozum='Önce çarpma yapılır: çarpım 9 · 8 = 72, toplanan 7 → 79.')

# 14
c = Cizim(190, 46)
c.yazi(24, 29, '12', 17)
c.dik(48, 10, 26, 26, ACIK, MAVI, rx=3)
c.yazi(96, 29, '4', 17)
c.cokgen([(118, 36), (148, 36), (133, 10)], ACIK, MAVI)
c.yazi(170, 29, '2', 17)
isl = {'+': lambda x, y: x + y, '−': lambda x, y: x - y, '·': lambda x, y: x * y, ':': lambda x, y: Q(x) / y}


def hesap(p, q):
    if p in '+−' and q in '·:':
        return isl[p](12, isl[q](4, 2))
    return isl[q](isl[p](12, 4), 2)


enb = max(hesap(p, q) for p, q in itertools.permutations(isl, 2))
T.soru('Aşağıdaki işlemde kare ve üçgen yerine +, −, · ve : işaretlerinden birbirinden farklı ikisi yazılacaktır.',
       S(24, 32, 46, 50, 96), dogru=int(enb), sekil=c.svg(), sor='Buna göre işlemin sonucu en çok kaç olur?',
       cozum='Kareye “·”, üçgene “+” yazılır: 12 · 4 + 2 = 50.')

# ---------------- Tek ve çift ----------------
# 15
uygun = [(p, q, r) for p, q, r in itertools.product(ARA, repeat=3) if (p * q) % 2 and (p + r) % 2 == 0]
sec = [('a + b + c', lambda a, b, c: a + b + c), ('a + b', lambda a, b, c: a + b), ('b + c', lambda a, b, c: b + c),
       ('a · b + c', lambda a, b, c: a * b + c), ('a² + c', lambda a, b, c: a * a + c)]
T.soru('a, b ve c tam sayıları için a · b çarpımı tek, a + c toplamı çifttir.<br>'
       'Buna göre aşağıdakilerden hangisi kesinlikle tektir?',
       [(y, all(f(*u) % 2 for u in uygun)) for y, f in sec], dogru=True,
       cozum='a ve b tektir; a + c çift olduğundan c de tektir. Üç tek sayının toplamı tektir.')

# 16
durum = [(1, 1), (1, 0), (0, 1), (0, 0)]
ad = lambda n: 'Tek' if n % 2 else 'Çift'
kural = lambda x, y: x * y + x + y
istenen = [kural(x, y) % 2 for x, y in durum]
sec = [('x + y', lambda x, y: x + y), ('x · y', lambda x, y: x * y), ('x² + y²', lambda x, y: x * x + y * y),
       ('x · y + x + y', kural), ('x · y + x', lambda x, y: x * y + x)]
tb = ('<table class="vt"><tr><th>x</th><th>y</th><th>K</th></tr>'
      + ''.join(f'<tr><td>{ad(x)}</td><td>{ad(y)}</td><td>{ad(k)}</td></tr>' for (x, y), k in zip(durum, istenen))
      + '</table>')
T.soru('x ve y tam sayılarının tek ya da çift olmasına göre K ifadesinin durumu tabloda verilmiştir.',
       [(y, [f(p, q) % 2 for p, q in durum] == istenen) for y, f in sec], dogru=True, sekil=tb,
       sor='Buna göre K aşağıdakilerden hangisi olabilir?',
       cozum='K yalnız x ve y’nin ikisi de çiftken çifttir. Tabloyu yalnız x · y + x + y sağlar.')

# 17
o = [all((n * n + n) % 2 == 0 for n in ARA), all((3 * n + 1) % 2 == 1 for n in ARA),
     all((n**3 - n + 1) % 2 == 1 for n in ARA)]
dk_ = [r for r, v in zip(ROMA, o) if v]
T.soru('n bir tam sayı olmak üzere,' + onculler('n² + n çift sayıdır.', '3n + 1 tek sayıdır.', 'n³ − n + 1 tek sayıdır.')
       + 'ifadelerinden hangileri her zaman doğrudur?',
       K(dk_, ['I'], ['II'], ['I', 'II'], ['II', 'III'], ['I', 'III']), dogru=True,
       cozum='n² + n = n(n + 1) çifttir; n³ − n de ardışık sayı çarpımı olduğundan çifttir. 3n + 1, n tekse çifttir.')

# 18
f = lambda n: n // 2 if n % 2 == 0 else 3 * n + 1
c = Cizim(300, 132)
c.dik(108, 4, 84, 26, ACIK, MAVI, rx=5)
c.yazi(150, 22, 'Giriş: n', 12)
c.cizgi(150, 30, 150, 40)
c.cizgi(70, 40, 230, 40)
for x, u, v in ((70, 'n çift ise', 'n : 2'), (230, 'n tek ise', '3n + 1')):
    c.cizgi(x, 40, x, 52)
    c.dik(x - 52, 52, 104, 40, DOLGU, MAVI, rx=5)
    c.yazi(x, 68, u, 12)
    c.yazi(x, 85, v, 13, TURUNCU)
    c.cizgi(x, 92, x, 115)
c.cizgi(70, 115, 108, 115)
c.cizgi(192, 115, 230, 115)
c.dik(108, 102, 84, 26, ACIK, MAVI, rx=5)
c.yazi(150, 120, 'Çıkış', 12)
cikis = 10
girdiler = [n for n in range(1, 500) if f(f(n)) == cikis]
T.soru('Şekildeki düzenek, girilen pozitif tam sayıya tek ya da çift olmasına göre bir işlem uygular. '
       'Bir n sayısı düzeneğe girilmiş, çıkan sayı düzeneğe tekrar girilmiştir.',
       S(23, 40, 43, 46, 49), dogru=sum(girdiler), sekil=c.svg(),
       sor=f'İkinci çıkış {cikis} olduğuna göre n’nin alabileceği değerlerin toplamı kaçtır?',
       cozum='İkinci girişe 20 ya da 3 girmiş olabilir. İlk çıkış 20 ise n = 40; 3 ise n = 6 → toplam 46.')

# 19
c = Cizim(186, 104)
for x, y, m in ((63, 4, 'T'), (33, 36, ''), (93, 36, ''), (3, 68, 'a'), (63, 68, 'b'), (123, 68, 'c')):
    c.dik(x, y, 60, 32, ACIK if m != 'T' else DOLGU, MAVI)
    if m:
        c.yazi(x + 30, y + 21, m, 14)
ust = lambda a, b, c: (a + b) + (b + c)
uygun = [u for u in itertools.product(ARA, repeat=3) if ust(*u) % 2]
sec = [('a + c', lambda a, b, c: a + c), ('a + b', lambda a, b, c: a + b), ('b + c', lambda a, b, c: b + c),
       ('a · c', lambda a, b, c: a * c), ('a + b + c', lambda a, b, c: a + b + c)]
T.soru('Aşağıdaki sayı piramidinde her kutuya, altındaki iki kutuda bulunan sayıların toplamı yazılıyor. '
       'a, b ve c tam sayılardır.', [(y, all(f(*u) % 2 for u in uygun)) for y, f in sec], dogru=True, sekil=c.svg(),
       sor='T sayısı tek olduğuna göre aşağıdakilerden hangisi kesinlikle tektir?',
       cozum='T = (a + b) + (b + c) = a + c + 2b. 2b çift olduğundan a + c tektir.')

# 20
n_ = sum(1 for n in range(10, 100) if (n // 10) * (n % 10) % 2)
T.soru('Rakamları çarpımı tek sayı olan kaç tane iki basamaklı doğal sayı vardır?', S(20, 24, 25, 30, 45), dogru=n_,
       cozum='İki rakam da tek olmalıdır: 5 · 5 = 25.')


# ---------------- Pozitif ve negatif ----------------
def sayi_dogrusu(noktalar, lo, hi, birim, tikler=False, w=304):
    c = Cizim(w, 62)
    x0 = (w - (hi - lo) * birim) / 2
    X = lambda v: x0 + (v - lo) * birim
    c.cizgi(2, 28, w - 2, 28, KOYU, 1.4)
    c.cokgen([(w - 1, 28), (w - 9, 24), (w - 9, 32)], KOYU, KOYU, 1)
    if tikler:
        for v in range(lo, hi + 1):
            c.cizgi(X(v), 24, X(v), 32, KOYU, 1.2)
            c.yazi(X(v), 48, say(v), 10.5, KOYU)
    for ad_, v in noktalar:
        c.daire(X(v), 28, 4, MAVI, MAVI)
        c.yazi(X(v), 16 if tikler else 49, ad_, 14, MAVI)
    return c.svg()


# 21
sv = sayi_dogrusu([('a', -5), ('b', -2), ('0', 0), ('c', 4)], -7, 6, 21)
uygun = [(a, b, c) for a, b, c in itertools.product(ARA, repeat=3) if a < b < 0 < c]
sec = [('a · b · c', lambda a, b, c: a * b * c), ('a − b', lambda a, b, c: a - b), ('b · c', lambda a, b, c: b * c),
       ('a + b', lambda a, b, c: a + b), (kesir('c', 'a'), lambda a, b, c: c / a)]
T.soru('a, b ve c sayıları aşağıdaki sayı doğrusunda gösterilmiştir.',
       [(y, all(f(*u) > 0 for u in uygun)) for y, f in sec], dogru=True, sekil=sv,
       sor='Buna göre aşağıdakilerden hangisi pozitiftir?',
       cozum='a &lt; b &lt; 0 &lt; c: a · b &gt; 0, c &gt; 0 → a · b · c &gt; 0.')

# 22
uygun = [(a, b, c) for a, b, c in itertools.product(ARA, repeat=3) if a * b * c and a > 0 and a * b < 0 and b * c > 0]
sec = [('a · c', lambda a, b, c: a * c), ('b + c', lambda a, b, c: b + c), ('c − a', lambda a, b, c: c - a),
       ('a · b', lambda a, b, c: a * b), ('a − c', lambda a, b, c: a - c)]
T.soru('a, b ve c sıfırdan farklı tam sayılardır.<div class="mb">a &gt; 0, a · b &lt; 0 ve b · c &gt; 0</div>'
       'olduğuna göre aşağıdakilerden hangisi kesinlikle pozitiftir?',
       [(y, all(f(*u) > 0 for u in uygun)) for y, f in sec], dogru=True,
       cozum='a &gt; 0 ve a · b &lt; 0 ise b &lt; 0; b · c &gt; 0 ise c &lt; 0. a − c = a + (−c) iki pozitifin toplamıdır.')

# 23
uygun = [(a, b) for a, b in itertools.product(ARA, repeat=2) if a < 0 < b]
o = [all(a * a + b > 0 for a, b in uygun), all(a + b < 0 for a, b in uygun), all(a**3 * b < 0 for a, b in uygun)]
dk_ = [r for r, v in zip(ROMA, o) if v]
T.soru('a &lt; 0 &lt; b olmak üzere,' + onculler('a² + b &gt; 0', 'a + b &lt; 0', 'a³ · b &lt; 0')
       + 'ifadelerinden hangileri her zaman doğrudur?',
       K(dk_, ['I', 'III'], ['I'], ['III'], ['I', 'II'], ['I', 'II', 'III']), dogru=True,
       cozum='a² ve b pozitiftir (I). a + b’nin işareti büyüklüklere bağlıdır. a³ &lt; 0 ve b &gt; 0 olduğundan çarpım negatiftir (III).')

# 24
gun = [('Pzt', -7, 1), ('Sal', -3, 6), ('Çar', -9, -2), ('Per', -5, 6), ('Cum', -1, 8)]
c = Cizim(304, 190)
Y = lambda t: 78 - 8 * t
for i, (g_, lo, hi) in enumerate(gun):
    x = 26 + 60 * i
    c.cizgi(x, Y(lo), x, Y(hi), MAVI, 3)
    c.daire(x, Y(lo), 4, MAVI, MAVI)
    c.daire(x, Y(hi), 4, TURUNCU, TURUNCU)
    c.yazi(x + 9, Y(hi) + 4, say(hi), 12, TURUNCU, 'start')
    c.yazi(x + 9, Y(lo) + 4, say(lo), 12, MAVI, 'start')
    c.yazi(x, 178, g_, 12, LACIVERT)
enb = max(hi - lo for _, lo, hi in gun)
T.soru('Grafikte bir şehrin beş gündeki en düşük ve en yüksek sıcaklıkları (°C) gösterilmiştir.',
       S(8, 9, 11, 13, 15), dogru=enb, sekil=c.svg(),
       sor='Gün içindeki sıcaklık farkı en büyük olan günde bu fark kaç °C’dir?',
       cozum='Farklar: 8, 9, 7, 11, 9. En büyüğü Perşembe: 6 − (−5) = 11.')

# 25
A, B = -7, 5
C = Q(A) + Q(B - A, 3)
sv = sayi_dogrusu([('A', A), ('B', B)], -8, 6, 20, tikler=True)
T.soru('Aşağıdaki sayı doğrusunda A ve B noktaları verilmiştir. [AB] üzerindeki C noktasının A’ya uzaklığı, '
       'B’ye uzaklığının yarısıdır.', S(-5, -3, -2, -1, 1), dogru=int(C), sekil=sv,
       sor='Buna göre C noktası hangi sayıya karşılık gelir?',
       cozum='|AB| = 12 ve |AC| : |CB| = 1 : 2 → |AC| = 4 → C = −7 + 4 = −3.')

# ---------------- Ardışık sayılar ----------------
# 26
(eb,) = [n + 8 for n in range(-200, 200, 2) if sum(range(n, n + 10, 2)) == 130]
T.soru('Toplamları 130 olan beş ardışık çift sayının en büyüğü kaçtır?', S(26, 28, 30, 32, 34), dogru=eb,
       cozum='Ortanca sayı 130 : 5 = 26 → sayılar 22, 24, 26, 28, 30.')

# 27
c = Cizim(300, 82)
x = 28
for n in range(1, 5):
    for r in range(1, n + 1):
        for k in range(r):
            c.daire(x + 14 * k, 10 + 14 * (r - 1) + 14 * (4 - n), 4.5, MAVI, MAVI, 1)
    c.yazi(x + 7 * (n - 1), 77, f'{n}. adım', 11)
    x += 14 * (n - 1) + 55
c.yazi(289, 45, '…', 16)
(adim_,) = [n for n in range(1, 100) if sum(range(1, n + 1)) == 210]
T.soru('Aşağıda noktalarla oluşturulan bir örüntünün ilk dört adımı verilmiştir.', S(18, 19, 20, 21, 22),
       dogru=adim_, sekil=c.svg(), sor='Buna göre örüntünün kaçıncı adımında 210 nokta bulunur?',
       cozum=f'n. adımda 1 + 2 + … + n = {kesir("n(n + 1)", 2)} nokta vardır: n(n + 1) = 420 → n = 20.')

# 28
bos, gunsay, toplam_ = 2, 30, 144
hucre = [''] * bos + [str(i) for i in range(1, gunsay + 1)]
hucre += [''] * (-len(hucre) % 7)
tb = ('<table class="vt"><tr>' + ''.join(f'<th>{g_}</th>' for g_ in ('Pt', 'Sa', 'Ça', 'Pe', 'Cu', 'Ct', 'Pz'))
      + '</tr>' + ''.join('<tr>' + ''.join(f'<td>{h}</td>' for h in hucre[i:i + 7]) + '</tr>'
                          for i in range(0, len(hucre), 7)) + '</table>')
bloklar = []
for r in range(len(hucre) // 7 - 2):
    for k in range(5):
        blok = [hucre[(r + i) * 7 + k + j] for i in range(3) for j in range(3)]
        if all(blok) and sum(map(int, blok)) == toplam_:
            bloklar.append(list(map(int, blok)))
assert len(bloklar) == 1
T.soru('Aşağıdaki takvim yaprağında, içinde dokuz gün bulunan 3 × 3’lük bir kare seçiliyor.', S(16, 20, 23, 24, 25),
       dogru=max(bloklar[0]), sekil=tb,
       sor=f'Seçilen dokuz sayının toplamı {toplam_} olduğuna göre bu sayıların en büyüğü kaçtır?',
       cozum='Ortadaki sayı 144 : 9 = 16’dır; en büyük sayı bir alt satırda bir sağdadır: 16 + 7 + 1 = 24.')

# 29
T.soru('11 + 13 + 15 + … + 29<br>toplamı kaçtır?', S(180, 190, 200, 210, 220), dogru=sum(range(11, 30, 2)),
       cozum=f'Terim sayısı (29 − 11) : 2 + 1 = 10, ortalama 20 → toplam 200.')

# 30
n, sonuc = 40, 770
(kx,) = [k for k in range(1, n + 1) if sum(range(1, n + 1)) - 2 * k == sonuc]
T.soru(f'1’den {n}’a kadar olan tam sayılar toplanırken bir sayının önüne “+” yerine “−” yazılmış ve sonuç {sonuc} '
       'bulunmuştur.<br>Buna göre önüne “−” yazılan sayı kaçtır?', S(20, 25, 30, 35, 50), dogru=kx,
       cozum='Doğru toplam 40 · 41 : 2 = 820. Fark 50, sayının iki katıdır → 25.')

T.yaz(D)
