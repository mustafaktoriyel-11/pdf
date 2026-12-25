"""TYT Mutlak Değer testi (30 soru). Kullanım: python3 uret.py  ->  test.html"""
import os, sys
from fractions import Fraction as Q
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.dont_write_bytecode = True
from ayt_test import *

T = Test('tyt-mutlak-deger-yeni-nesil-test', 'Mutlak Değer',
         ['Uzaklık olarak mutlak değer', 'İşarete göre açma', 'Denklemler', 'Eşitsizlikler',
          'Uzaklıklar toplamı', 'Gerçek yaşam modelleri'], sure=50, sinav='TYT')

IZGARA = [Q(n, 4) for n in range(-160, 161)]      # −40 … 40, çeyrek adım
TAM = range(-200, 201)


def e(n):
    """Sayı yazımı: eksi işareti ve ondalık virgül."""
    n = Q(n)
    s = str(abs(n.numerator)) if n.denominator == 1 else f'{float(abs(n)):g}'.replace('.', ',')
    return ('−' if n < 0 else '') + s


def S(*v):
    """Sayısal şıklar: küçükten büyüğe."""
    return [(e(i), float(i)) for i in sorted(v)]


def tek(liste):
    liste = list(liste)
    assert len(liste) == 1, liste
    return liste[0]


def oncul_siklari(dogrular, secenekler):
    ad = {1: 'I', 2: 'II', 3: 'III'}

    def yaz(k):
        if len(k) == 1:
            return 'Yalnız ' + ad[min(k)]
        r = [ad[i] for i in sorted(k)]
        return ', '.join(r[:-1]) + ' ve ' + r[-1]
    return [(yaz(k), k == dogrular) for k in secenekler]


def dogru_doku(x0, x1, noktalar=(), sayilar=None, bant=(), w=290):
    """Ölçekli sayı doğrusu. noktalar: (değer, ad, boş mu); sayilar: {değer: yazı}."""
    c = Cizim(w, 68)
    y = 34
    X = lambda v: 16 + (v - x0) * (w - 32) / (x1 - x0)
    c.cizgi(4, y, w - 4, y, '#222', 1.3)
    c.yol(f'M{w-1} {y}l-8-4v8zM1 {y}l8-4v8z', '#222', 'none', 0)
    for n in range(x0, x1 + 1):
        c.cizgi(X(n), y - 4, X(n), y + 4, '#222', 1.1)
    for a, b in bant:
        p = X(a) if a is not None else 9
        q = X(b) if b is not None else w - 9
        c.cizgi(p, y, q, y, MAVI, 5)
    for v, ad, bos in noktalar:
        c.daire(X(v), y, 4.6, '#fff' if bos else MAVI, MAVI, 2.2)
        if ad:
            c.yazi(X(v), y - 13, ad, 13)
    for v, m in (sayilar or {}).items():
        c.yazi(X(v), y + 21, m, 12, '#222')
    return c.svg()


def birimli(vals):
    return {v: e(v) for v in vals}


# ───────── 1. Uzaklık olarak mutlak değer ─────────
# 1
a1, b1, c1 = -5, 2, 4
ab = dict(a=a1, b=b1, c=c1)
sira = sorted('abc', key=lambda k: abs(ab[k]))
assert len({abs(v) for v in ab.values()}) == 3


def sr(s):
    return (' &lt; '.join(f'|{k}|' for k in s), list(s) == sira)


T.soru('Eşit aralıklarla bölünmüş sayı doğrusunda a, b ve c sayıları gösterilmiştir.',
       [sr('abc'), sr('bac'), sr('bca'), sr('cab'), sr('cba')], dogru=True,
       sekil=dogru_doku(-6, 6, [(a1, 'a', False), (b1, 'b', False), (c1, 'c', False)], {0: '0', 1: '1'}),
       sor='Buna göre aşağıdaki sıralamalardan hangisi doğrudur?',
       cozum=f'0’a uzaklıklar: |a| = {abs(a1)}, |b| = {abs(b1)}, |c| = {abs(c1)}.')

# 2
m2, r2 = -3, 4
kok2 = [x for x in TAM if abs(x - m2) == r2]
on = [all(abs(x - m2) == r2 for x in kok2) and len(kok2) == 2, sum(kok2) == 2 * m2, 7 in kok2]
d2 = {i for i, v in enumerate(on, 1) if v}
assert all((abs(x + 3) == 4) == (abs(x - (-3)) == 4) for x in IZGARA)
T.soru('|x + 3| = 4 eşitliği ile ilgili' + onculler('x’in sayı doğrusunda −3’e uzaklığı 4 birimdir.',
       'x’in alabileceği değerlerin toplamı −6’dır.', 'x’in alabileceği değerlerden biri 7’dir.')
       + 'ifadelerinden hangileri doğrudur?',
       oncul_siklari(d2, [{1, 2}, {1}, {2}, {1, 3}, {1, 2, 3}]), dogru=True,
       cozum='|x − (−3)| = 4, x’in −3’e uzaklığıdır: x = 1 veya x = −7. Toplam −6.')

# 3
p3, q3, dp, dq = -3, 7, 2, 8
x3 = tek(x for x in TAM if abs(x - p3) == dp and abs(x - q3) == dq)
T.soru('Sayı doğrusundaki K noktasının iki noktaya olan uzaklıkları tabloda verilmiştir.',
       S(-15, -11, -5, x3, 15), dogru=x3,
       sekil=tablo(['Nokta', e(p3), e(q3)], ['K’ye uzaklığı (birim)', dp, dq]),
       sor='Buna göre K noktasına karşılık gelen sayı kaçtır?',
       cozum='−3’e 2 birim uzaktaki sayılar −5 ve −1’dir; 7’ye 8 birim uzak olan −1’dir.')

# 4
kat, uz = 3, 20
a4, b4 = tek((a, b) for a in range(-60, 0) for b in range(1, 60) if abs(a) == kat * abs(b) and abs(a - b) == uz)
T.soru(f'Sayı doğrusunda a negatif, b pozitif bir sayıdır. a’nın 0’a uzaklığı, b’nin 0’a uzaklığının {kat} katı; '
       f'a ile b arasındaki uzaklık {uz} birimdir.<br>Buna göre a kaçtır?', S(-30, a4, -10, -5, 5), dogru=a4,
       cozum=f'|b| = k ise |a| = 3k ve 3k + k = 20 → k = 5, a = −15.')

# 5
C = [(a, b) for a in range(-6, 7) for b in range(-6, 7) if abs(a) == abs(b)]
d5 = {i for i, f in enumerate((lambda a, b: a == b, lambda a, b: a * a == b * b, lambda a, b: a + b == 0), 1)
      if all(f(a, b) for a, b in C)}
T.soru('a ve b gerçek sayıları için |a| = |b| olduğuna göre'
       + onculler('a = b', 'a² = b²', 'a + b = 0') + 'eşitliklerinden hangileri <b>her zaman</b> doğrudur?',
       oncul_siklari(d5, [{1}, {2}, {3}, {1, 2}, {2, 3}]), dogru=True,
       cozum='a ile b, 0’a eşit uzaklıktadır: a = b veya a = −b. Her iki durumda a² = b².')

# ───────── 2. İşarete göre açma ─────────
# 6
ORN = [(a, b) for a in IZGARA[::3] for b in IZGARA[::3] if a < 0 < b and abs(a) > abs(b)]


def ayni(f, secenek, ornek):
    return all(f(*o) == secenek(*o) for o in ornek)


f6 = lambda a, b: abs(a + b) + abs(a - b)
T.soru('Sayı doğrusunda a ve b sayıları gösterilmiştir.',
       [(m, ayni(f6, g, ORN)) for m, g in [('−2a', lambda a, b: -2 * a), ('2a', lambda a, b: 2 * a),
        ('−2b', lambda a, b: -2 * b), ('2b', lambda a, b: 2 * b), ('0', lambda a, b: 0)]], dogru=True,
       sekil=dogru_doku(-6, 4, [(-5, 'a', False), (2, 'b', False)], {0: '0'}),
       sor='Buna göre |a + b| + |a − b| ifadesinin eşiti nedir?',
       cozum='a + b &lt; 0 ve a − b &lt; 0: (−a − b) + (b − a) = −2a.')

# 7
NEG = [x for x in IZGARA if x < 0]
adim = [all(abs(x - 1) == 1 - x for x in NEG), all(2 * x - (1 - x) == 3 * x - 1 for x in NEG),
        all(abs(3 * x - 1) == 3 * x - 1 for x in NEG), True]          # IV, III’ün sonucunu aynen yazar
ilk = adim.index(False) + 1
T.soru('Bir öğrenci x &lt; 0 için |2x − |x − 1|| ifadesini aşağıdaki adımlarla sadeleştirmiştir.'
       + tablo(['I', '|x − 1| = 1 − x'], ['II', '2x − (1 − x) = 3x − 1'],
               ['III', '|3x − 1| = 3x − 1'], ['IV', 'Sonuç: 3x − 1']),
       [('I', ilk == 1), ('II', ilk == 2), ('III', ilk == 3), ('IV', ilk == 4), ('Hata yok', ilk == 0)], dogru=True,
       sor='Buna göre <b>ilk</b> hata hangi adımda yapılmıştır?',
       cozum='x &lt; 0 ise 3x − 1 &lt; 0 olur; III. adımda |3x − 1| = 1 − 3x yazılmalıydı.')

# 8
ORN = [(a, b) for a in IZGARA[::3] for b in IZGARA[::3] if a < b < 0]
f8 = lambda a, b: abs(a - b) - abs(a) + abs(a + b)
T.soru('a &lt; b &lt; 0 olduğuna göre |a − b| − |a| + |a + b| ifadesinin eşiti aşağıdakilerden hangisidir?',
       [(m, ayni(f8, g, ORN)) for m, g in [('a', lambda a, b: a), ('−a', lambda a, b: -a), ('2b − a', lambda a, b: 2 * b - a),
        ('−b', lambda a, b: -b), ('−a − 2b', lambda a, b: -a - 2 * b)]], dogru=True,
       cozum='(b − a) − (−a) + (−a − b) = −a.')

# 9
ORN = [(x, y) for x in IZGARA[::3] for y in IZGARA[::3] if x < 0 < y]
T.soru('x &lt; 0 &lt; y olduğuna göre aşağıdakilerden hangisi <b>her zaman</b> pozitiftir?',
       [(m, all(g(x, y) > 0 for x, y in ORN)) for m, g in [
           ('|x| − |y|', lambda x, y: abs(x) - abs(y)), ('x + |y|', lambda x, y: x + abs(y)),
           ('y − |x|', lambda x, y: y - abs(x)), ('|x − y| + x', lambda x, y: abs(x - y) + x),
           ('x · |y|', lambda x, y: x * abs(y))]], dogru=True,
       cozum='x − y &lt; 0 olduğundan |x − y| + x = (y − x) + x = y &gt; 0.')

# 10
ORN = [(x,) for x in IZGARA if -2 < x < 1]
f10 = lambda x: abs(x - 1) - abs(x + 2) + abs(x - 4)
T.soru('−2 &lt; x &lt; 1 olduğuna göre |x − 1| − |x + 2| + |x − 4| ifadesinin eşiti aşağıdakilerden hangisidir?',
       [(m, ayni(f10, g, ORN)) for m, g in [('3 − x', lambda x: 3 - x), ('7 − x', lambda x: 7 - x),
        ('x − 7', lambda x: x - 7), ('x + 3', lambda x: x + 3), ('3 − 3x', lambda x: 3 - 3 * x)]], dogru=True,
       cozum='(1 − x) − (x + 2) + (4 − x) = 3 − 3x.')

# ───────── 3. Denklemler ─────────
# 11
r1, r2_ = -2, 8
am, bm = tek((a, b) for a in TAM[::1] for b in range(1, 40) if [x for x in range(-40, 41) if abs(x - a) == b] == [r1, r2_])
T.soru('|x − a| = b denkleminin kökleri sayı doğrusunda işaretlenmiştir.',
       S(3, 5, am + bm, 10, 13), dogru=am + bm,
       sekil=dogru_doku(-4, 10, [(r1, '', False), (r2_, '', False)], birimli([r1, 0, r2_])),
       sor='Buna göre a + b toplamı kaçtır?',
       cozum='a, köklerin orta noktası: 3; b, köklerin a’ya uzaklığı: 5 → a + b = 8.')

# 12
f12 = lambda x: abs(x - 3) - 1
assert f12(0) == 2 and f12(3) == -1
kk = [x for x in range(-40, 41) if f12(x) == 4]
g = Graf(-3.6, 8.6, -1.8, 5.2, 22, 24)
g.egri(f12, -1.8, 7.8, n=96)
g.kilavuz(3, -1)
g.cizgi_px(g.X(0), g.Y(-1), g.X(3), g.Y(-1), GRI, 1, True)
g.isaret_x(3, ust=True); g.isaret_y(-1); g.isaret_y(2)
g.nokta(3, -1); g.nokta(0, 2)
g.yazi(6, f12(6), 'y = f(x)', MAVI, 12, 'end', dx=-9, dy=-6)
T.soru('f(x) = |x − a| + b fonksiyonunun grafiği aşağıda verilmiştir.',
       S(-2, 2, 3, 4, sum(kk)), dogru=sum(kk), sekil=g.svg(),
       sor='Buna göre f(x) = 4 denklemini sağlayan x değerlerinin toplamı kaçtır?',
       cozum='|x − 3| − 1 = 4 → |x − 3| = 5 → x = 8 veya x = −2; toplam 6.')

# 13
kk13 = {k: [x for x in IZGARA if abs(x - 3) == k] for k in [Q(n, 4) for n in range(0, 61)]}
on = [all(len(v) == 2 for k, v in kk13.items() if k > 0), len(kk13[0]) == 0,
      all(sum(v) == 6 for k, v in kk13.items() if k > 0)]
d13 = {i for i, v in enumerate(on, 1) if v}
T.soru('k bir gerçek sayı olmak üzere |x − 3| = k denklemi ile ilgili'
       + onculler('k &gt; 0 ise iki farklı kök vardır.', 'k = 0 ise çözüm yoktur.',
                  'k &gt; 0 ise köklerin toplamı 6’dır.')
       + 'ifadelerinden hangileri doğrudur?',
       oncul_siklari(d13, [{1}, {3}, {1, 2}, {1, 3}, {1, 2, 3}]), dogru=True,
       cozum='k &gt; 0 için x = 3 ∓ k (toplam 6); k = 0 için tek kök x = 3 vardır.')

# 14
kk14 = [x for x in IZGARA if abs(x - 2) == 2 * x - 7]
T.soru('|x − 2| = 2x − 7 denklemini sağlayan x değerlerinin toplamı kaçtır?',
       S(-5, 3, sum(kk14), 8, 9), dogru=float(sum(kk14)),
       cozum='x = 5 veya x = 3 bulunur; x = 3 için sağ taraf negatif olduğundan yalnız 5 sağlar.')

# 15
x15, y15 = tek((x, y) for x in range(-20, 21) for y in range(-20, 21) if abs(x - 2 * y) + abs(y - 3) == 0)
T.soru('x ve y gerçek sayıları için |x − 2y| + |y − 3| = 0 olduğuna göre x + y toplamı kaçtır?',
       S(-9, 0, 3, 6, x15 + y15), dogru=x15 + y15,
       cozum='Mutlak değerler negatif olamaz; ikisi de 0’dır: y = 3, x = 6.')

# ───────── 4. Eşitsizlikler ─────────
# 16
l16, u16 = -1, 7
kume = lambda x: x <= l16 or x >= u16
T.soru('Bir eşitsizliğin çözüm kümesi sayı doğrusunda boyalı olarak gösterilmiştir.',
       [(m, all(g(x) == kume(x) for x in IZGARA)) for m, g in [
           ('|x − 3| ≤ 4', lambda x: abs(x - 3) <= 4), ('|x − 4| ≥ 3', lambda x: abs(x - 4) >= 3),
           ('|x + 3| ≥ 4', lambda x: abs(x + 3) >= 4), ('|x − 3| ≥ 4', lambda x: abs(x - 3) >= 4),
           ('|x − 3| ≥ 8', lambda x: abs(x - 3) >= 8)]], dogru=True,
       sekil=dogru_doku(-4, 10, [(l16, '', False), (u16, '', False)], birimli([l16, 0, u16]),
                        [(None, l16), (u16, None)]),
       sor='Buna göre bu eşitsizlik aşağıdakilerden hangisidir?',
       cozum='Uçların ortası 3, uçlara uzaklığı 4’tür; boyalı bölge dışta: |x − 3| ≥ 4.')

# 17
t17 = sum(x for x in TAM if abs(2 * x + 1) <= 7)
T.soru('|2x + 1| ≤ 7 eşitsizliğini sağlayan x tam sayılarının toplamı kaçtır?',
       S(-7, t17, -3, 0, 3), dogru=t17,
       cozum='−7 ≤ 2x + 1 ≤ 7 → −4 ≤ x ≤ 3; toplam −4.')

# 18
m18 = min(x for x in TAM if abs(x - 4) < abs(x + 2))
T.soru('Sayı doğrusunda A ve B noktaları gösterilmiştir. x tam sayısının B’ye uzaklığı, A’ya uzaklığından küçüktür.',
       S(-2, -1, 0, 1, m18), dogru=m18,
       sekil=dogru_doku(-4, 7, [(-2, 'A', False), (4, 'B', False)], birimli([-2, 0, 4])),
       sor='Buna göre x en az kaçtır?',
       cozum='−2 ile 4’ün orta noktası 1’dir; 4’e daha yakın olmak için x &gt; 1, en az 2.')

# 19
f19 = lambda x: abs(x - 2)
n19 = sum(1 for x in TAM if f19(x) < 3)
g = Graf(-3.6, 7.6, -.9, 5.6, 23.5, 24)
g.egri(f19, -2.8, 6.8, n=96)
g.parca((-3.4, 3), (7.2, 3), TURUNCU, 2)
g.isaret_x(2); g.isaret_y(2)
g.cizgi_px(g.X(0) - 3.5, g.Y(3), g.X(0) + 3.5, g.Y(3), '#222', 1.2)
g.yazi(0, 3, '3', '#222', 12, 'end', dx=-8, dy=-6)
g.yazi(7.2, 3, 'y = 3', TURUNCU, 12, 'end', dy=17)
g.yazi(5.6, f19(5.6), 'y = |x − 2|', MAVI, 12, 'end', dx=-12, dy=-8)
T.soru('Aşağıda y = |x − 2| fonksiyonunun grafiği ile y = 3 doğrusu verilmiştir.',
       S(n19, 6, 7, 8, 9), dogru=n19, sekil=g.svg(),
       sor='Buna göre kaç x tam sayısı için grafik, doğrunun <b>altında</b> kalır?',
       cozum='|x − 2| &lt; 3 → −1 &lt; x &lt; 5; tam sayılar 0, 1, 2, 3, 4 olmak üzere 5 tanedir.')

# 20
m20 = min(x - y for x in range(-10, 11) for y in range(-10, 11) if abs(x) <= 3 and abs(y - 2) <= 1)
T.soru('x ve y tam sayıları için |x| ≤ 3 ve |y − 2| ≤ 1 olduğuna göre x − y farkı en az kaçtır?',
       S(m20, -4, -2, 0, 2), dogru=m20,
       cozum='−3 ≤ x ≤ 3 ve 1 ≤ y ≤ 3; en küçük fark −3 − 3 = −6.')

# ───────── 5. Uzaklıklar toplamı ─────────
# 21
v21 = tek({abs(x + 2) + abs(x - 3) for x in IZGARA if -2 < x < 3})
T.soru('Sayı doğrusunda x, −2 ile 3 arasında bir sayıdır.',
       [(m, val == v21) for m, val in [('1', 1), ('5', 5), ('2x − 1', None), ('2x + 1', None), ('1 − 2x', None)]],
       dogru=True, sekil=dogru_doku(-4, 5, [(-2, '', True), (1, 'x', False), (3, '', True)], birimli([-2, 0, 3])),
       sor='Buna göre |x + 2| + |x − 3| ifadesinin eşiti nedir?',
       cozum='x’in −2 ve 3’e uzaklıkları toplamı, bu iki sayı arasındaki uzaklıktır: 5.')

# 22
p22 = [x for x in IZGARA if abs(x - 2) + abs(x - 10) == 12]
assert len(p22) == 2
T.soru('Düz bir yolun 2. ve 10. kilometresinde birer market vardır. Bu yol üzerindeki bir evin iki markete '
       'uzaklıkları toplamı 12 km’dir.', S(sum(p22), 14, 16, 20, 24), dogru=float(sum(p22)),
       sekil=dogru_doku(-1, 13, [(2, 'M₁', False), (10, 'M₂', False)], birimli([0, 2, 10])),
       sor='Buna göre evin bulunabileceği noktaların kilometre değerleri toplamı kaçtır?',
       cozum='Marketler arası 8 km; ev dışarıda ve yakın markete 2 km uzaktadır: 0 ve 12 → toplam 12.')

# 23
f23 = lambda x: abs(x + 1) + abs(x - 3)
g = Graf(-4.2, 6.2, -.9, 9.6, 25, 17)
for u in (-1, 3):
    g.kilavuz(u, 4)
g.cizgi_px(g.X(-1), g.Y(4), g.X(0), g.Y(4), GRI, 1, True)
g.egri(f23, -3.4, 5.4, n=176)
g.isaret_x(-1); g.isaret_x(3); g.cizgi_px(g.X(0) - 3.5, g.Y(4), g.X(0) + 3.5, g.Y(4), '#222', 1.2)
g.yazi(0, 4, '4', '#222', 12, 'start', dx=7, dy=-7)
g.nokta(-1, 4); g.nokta(3, 4)
g.yazi(4.6, f23(4.6), 'y = f(x)', MAVI, 12, 'end', dx=-9, dy=-4)
assert all(f23(x) == 4 for x in IZGARA if -1 <= x <= 3)
T.soru('a &lt; b olmak üzere f(x) = |x − a| + |x − b| fonksiyonunun grafiği aşağıda verilmiştir.',
       S(9, 10, 12, f23(8), 18), dogru=f23(8), sekil=g.svg(), sor='Buna göre f(8) kaçtır?',
       cozum='Kırılma noktaları a = −1, b = 3 → f(8) = 9 + 5 = 14.')

# 24
A = lambda x: abs(x - 1) + abs(x - 7)
on = [min(A(x) for x in IZGARA) == 6, [x for x in IZGARA if A(x) == 6] == [4],
      sum(x for x in IZGARA if A(x) == 10) == 8]
d24 = {i for i, v in enumerate(on, 1) if v}
T.soru('A = |x − 1| + |x − 7| ifadesi ile ilgili'
       + onculler('A’nın en küçük değeri 6’dır.', 'A = 6 eşitliğini yalnız x = 4 sağlar.',
                  'A = 10 denkleminin kökleri toplamı 8’dir.') + 'ifadelerinden hangileri doğrudur?',
       oncul_siklari(d24, [{1}, {1, 2}, {1, 3}, {2, 3}, {1, 2, 3}]), dogru=True,
       cozum='[1, 7] aralığındaki her x için A = 6’dır. A = 10 ise x = −1 veya x = 9; toplam 8.')

# 25
aa = [a for a in range(-40, 41) if min(abs(x - a) + abs(x - 5) for x in range(-60, 61)) == 8]
T.soru('x gerçek sayı olmak üzere |x − a| + |x − 5| toplamının alabileceği en küçük değer 8’dir.<br>'
       'Buna göre a’nın alabileceği değerlerin toplamı kaçtır?', S(-6, -3, 5, 8, sum(aa)), dogru=sum(aa),
       cozum='En küçük değer |a − 5|’tir: |a − 5| = 8 → a = 13 veya a = −3; toplam 10.')

# ───────── 6. Gerçek yaşam modelleri ─────────
# 26
olc = [478, 495, 521, 515, 480]
hed, sinir = 500, 20
n26 = sum(abs(s - hed) > sinir for s in olc)
T.soru(f'Bir su tankındaki sensör, ölçtüğü S litre değeri için |S − {hed}| &gt; {sinir} olduğunda alarm vermektedir. '
       'Gün içindeki ölçümler tabloda verilmiştir.', S(1, n26, 3, 4, 5), dogru=n26,
       sekil=tablo(['Saat', '08', '10', '12', '14', '16'], ['S (L)'] + olc),
       sor='Buna göre sensör kaç ölçümde alarm vermiştir?',
       cozum='Sapmalar 22, 5, 21, 15, 20 L’dir; 20’den büyük olan 2 tanedir.')

# 27
gun = ['Pzt', 'Sal', 'Çar', 'Per', 'Cum']
sc = [3, -2, 4, 1, -5]
t27 = sum(abs(v - u) for u, v in zip(sc, sc[1:]))
c = Cizim(290, 180)
Y = lambda v: 24 + (4 - v) * 12.5
c.cizgi(30, Y(0), 284, Y(0), '#222', 1.1, True)
c.yazi(18, Y(0) + 4, '0', 12, '#222')
X = lambda i: 58 + i * 52
for i in range(4):
    c.cizgi(X(i), Y(sc[i]), X(i + 1), Y(sc[i + 1]), MAVI, 2.2)
for i, v in enumerate(sc):
    c.daire(X(i), Y(v), 4, MAVI, MAVI)
    ust = i in (0, 2)
    dx = 0 if i in (0, 2, 4) else (-16 if i == 1 else 14)
    dy = -10 if ust else (19 if i != 3 else -8)
    c.yazi(X(i) + dx, Y(v) + dy, e(v), 12)
    c.yazi(X(i), 175, gun[i], 12, '#222')
T.soru('Beş gün boyunca öğlen ölçülen sıcaklıklar (°C) grafikte verilmiştir.',
       S(8, 9, 15, t27, 24), dogru=t27, sekil=c.svg(),
       sor='Buna göre ardışık günler arasındaki sıcaklık değişimlerinin mutlak değerleri toplamı kaç °C’dir?',
       cozum='Değişimlerin mutlak değerleri: 5 + 6 + 3 + 6 = 20.')

# 28
et, pay, adet = 500, 8, 4
koli = range(adet * (et - pay), adet * (et + pay) + 1)
sec28 = [1964, 1968, 1990, 2010, 2032]
yok28 = tek(v for v in sec28 if v not in koli)
T.soru(f'Üzerinde “{et} g” yazan bir paketin gram cinsinden gerçek kütlesi m, |m − {et}| ≤ {pay} koşulunu sağlamaktadır.<br>'
       f'Buna göre bu paketlerden {adet} tanesinin toplam kütlesi gram cinsinden aşağıdakilerden hangisi <b>olamaz</b>?',
       S(*sec28), dogru=yok28,
       cozum=f'{et - pay} ≤ m ≤ {et + pay} olduğundan toplam {koli[0]} ile {koli[-1]} g arasındadır; {yok28} olamaz.')

# 29
atis = [-3, 5, 1]
top29 = 29
x29 = tek(x for x in range(-10, 0) if sum(10 - abs(a) for a in atis + [x]) == top29)
T.soru('Bir oyunda sayı doğrusu üzerindeki x noktasına atış yapan oyuncu 10 − |x| puan almaktadır. '
       'Ece’nin ilk üç atışı aşağıda gösterilmiştir.', S(-8, -4, x29, 2, 8), dogru=x29,
       sekil=dogru_doku(-6, 6, [(a, '', False) for a in atis], birimli(atis + [0])),
       sor=f'Ece dört atışta toplam {top29} puan aldığına ve dördüncü atışını negatif bir noktaya yaptığına göre '
           'bu nokta kaçtır?',
       cozum='İlk üç atış 7 + 5 + 9 = 21 puandır; 10 − |x| = 8 → |x| = 2, x &lt; 0 olduğundan x = −2.')

# 30
ilac = [('A', 5, 3), ('B', 10, 4)]
DERECE = [Q(n, 4) for n in range(-80, 121)]
ortak30 = [t for t in DERECE if all(abs(t - m) <= r for _, m, r in ilac)]
T.soru('İki ilacın saklanabileceği sıcaklıklar (t, °C) aşağıdaki tabloda verilmiştir.',
       [(m, [t for t in DERECE if abs(t - o) <= r] == ortak30) for m, o, r in [
           ('|t − 8| ≤ 6', 8, 6), ('|t − 7,5| ≤ 3,5', Q(15, 2), Q(7, 2)), ('|t − 5| ≤ 1', 5, 1),
           ('|t − 8| ≤ 1', 8, 1), ('|t − 7| ≤ 1', 7, 1)]], dogru=True,
       sekil=tablo(['İlaç'] + [a for a, _, _ in ilac], ['Koşul'] + [f'|t − {m}| ≤ {r}' for _, m, r in ilac]),
       sor='Buna göre iki ilacın birlikte saklanabileceği tüm sıcaklıkları veren eşitsizlik hangisidir?',
       cozum='A için 2 ≤ t ≤ 8, B için 6 ≤ t ≤ 14; ortak bölge 6 ≤ t ≤ 8, yani |t − 7| ≤ 1.')

T.yaz(D)
