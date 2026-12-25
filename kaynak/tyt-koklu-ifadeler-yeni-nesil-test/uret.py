"""TYT Köklü İfadeler testi (30 soru). Kullanım: python3 uret.py  ->  test.html"""
import os, sys, math
from fractions import Fraction
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.dont_write_bytecode = True
from ayt_test import *

T = Test('tyt-koklu-ifadeler-yeni-nesil-test', 'Köklü İfadeler',
         ['Kök dışına çıkarma', 'Köklü işlemler', 'Eşlenik', 'Sıralama', 'Rasyonel üs', 'Geometri uygulamaları'],
         sure=50, sinav='TYT')

r = math.sqrt
R = kok
cb = lambda v: math.copysign(abs(v) ** (1 / 3), v)
es = lambda u, v: math.isclose(u, v, rel_tol=1e-9, abs_tol=1e-9)


def S(*p):
    """Sayısal şıklar (yazı, değer): küçükten büyüğe."""
    return sorted(p, key=lambda i: i[1])


def kr(a, b=1):
    """a√b yazısı ve değeri."""
    yazi = R(b) if a == 1 else ('−' if a == -1 else f'{a}'.replace('-', '−')) + (R(b) if b != 1 else '')
    return (yazi, a * r(b))


def tam(n):
    return (str(n).replace('-', '−'), n)


def sade(n):
    """√n = a√b (b karesiz)."""
    a = max(k for k in range(1, int(r(n)) + 1) if n % (k * k) == 0)
    return a, n // (a * a)


def onc_sik(dogru_kume, *secenek):
    ad = {(1,): 'Yalnız I', (2,): 'Yalnız II', (3,): 'Yalnız III', (1, 2): 'I ve II', (1, 3): 'I ve III',
          (2, 3): 'II ve III', (1, 2, 3): 'I, II ve III'}
    return [(ad[s], set(s) == dogru_kume) for s in secenek]


def yazi_kutu(c, x, y, w, h, m, boy=12, dolgu=DOLGU):
    c.dik(x, y, w, h, dolgu, rx=5)
    c.yazi(x + w / 2, y + h / 2 + boy * .36, m, boy)


def dogru_cizgisi(a, b, genislik, isaretler, noktalar=(), taban=40, h=64, boyali=None):
    """Ölçekli sayı doğrusu: isaretler [(değer, yazı)], noktalar [(değer, ad)]."""
    c = Cizim(genislik, h)
    X = lambda v: 14 + (v - a) * (genislik - 34) / (b - a)
    if boyali:
        c.dik(X(boyali[0]), taban - 5, X(boyali[1]) - X(boyali[0]), 10, TURUNCU, TURUNCU, 1)
    c.cizgi(2, taban, genislik - 8, taban, '#222', 1.3)
    c.yol(f'M{genislik-2} {taban}l-8 -4v8z', '#222', '#222', 0)
    for v, m in isaretler:
        c.cizgi(X(v), taban - 5, X(v), taban + 5, '#222', 1.3)
        if m:
            c.yazi(X(v), taban + 20, m, 12, '#222')
    for v, ad in noktalar:
        c.daire(X(v), taban, 4, TURUNCU, TURUNCU)
        c.yazi(X(v), taban - 13, ad, 12.5)
    return c.svg()


# ================= Kök dışına çıkarma =================
# 1
adim = [(180, 36 * 5), (r(36 * 5), r(36) * r(5)), (r(36) * r(5), 18 * r(5)), (18 * r(5), r(1620))]
ilk_hata = next(i for i, (u, v) in enumerate(adim, 1) if not es(u, v))
T.soru(f'Bir öğrenci {R(180)} sayısını aşağıdaki adımlarla düzenliyor.'
       + tablo(['1. adım', '180 = 36 · 5'], ['2. adım', f'{R("36 · 5")} = {R(36)} · {R(5)}'],
               ['3. adım', f'{R(36)} · {R(5)} = 18{R(5)}'], ['4. adım', f'18{R(5)} = {R(1620)}']),
       [(f'{i}. adım', i) for i in range(1, 5)] + [('Hata yok', 0)], dogru=ilk_hata,
       sor='Buna göre ilk hata hangi adımda yapılmıştır?',
       cozum=f'{R(36)} = 6’dır; 3. adımda 36’nın yarısı alınmıştır. Doğrusu 6{R(5)}.')

# 2
q = {i for i, n in enumerate((75, 54, 192), 1) if sade(n)[1] == 3}
T.soru('Aşağıdaki sayılardan hangileri, a bir tam sayı olmak üzere a' + R(3) + ' biçiminde yazılabilir?'
       + onculler(R(75), R(54), R(192)),
       onc_sik(q, (1,), (3,), (1, 2), (1, 3), (1, 2, 3)), dogru=True,
       cozum=f'{R(75)} = 5{R(3)}, {R(54)} = 3{R(6)}, {R(192)} = 8{R(3)} → I ve III.')

# 3
alan = 72
n3 = next(n for n in range(1, 500) if math.isqrt(alan * n) ** 2 == alan * n)
T.soru('Alanı 72 · n cm² olan kare biçiminde bir kâğıdın bir kenar uzunluğu santimetre cinsinden tam sayıdır.<br>'
       'n pozitif tam sayı olduğuna göre n’nin alabileceği en küçük değer kaçtır?',
       S(tam(n3), tam(3), tam(6), tam(8), tam(18)), dogru=n3,
       cozum='72 = 36 · 2 olduğundan 72n’nin tam kare olması için en küçük n = 2’dir.')

# 4
neg = [-k / 4 for k in range(1, 41)]
q = {i for i, f in enumerate((lambda a: es(r(a * a), -a), lambda a: es(cb(a ** 3), -a),
                              lambda a: es(r(4 * a * a), -2 * a)), 1) if all(f(a) for a in neg)}
T.soru('a negatif bir gerçek sayıdır. Buna göre aşağıdaki eşitliklerden hangileri her zaman doğrudur?'
       + onculler(f'{R("a²")} = −a', f'{R("a³", 3)} = −a', f'{R("4a²")} = −2a'),
       onc_sik(q, (1,), (1, 3), (2, 3), (1, 2), (1, 2, 3)), dogru=True,
       cozum=f'{R("a²")} = |a| = −a ve {R("4a²")} = 2|a| = −2a; {R("a³", 3)} = a’dır.')

# 5
hac = (16, 54, 128)
kat = [next(k for k in range(6, 0, -1) if v % k ** 3 == 0) for v in hac]
assert all(v // k ** 3 == 2 for v, k in zip(hac, kat))
top = sum(kat)
T.soru('Küp biçimindeki üç kutunun hacimleri tabloda verilmiştir.'
       + tablo(['Kutu', 'K', 'L', 'M'], ['Hacim (dm³)'] + list(hac)),
       S((f'{top}{R(2, 3)}', top * cb(2)), (f'7{R(2, 3)}', 7 * cb(2)), (R(198, 3), cb(198)),
         (f'3{R(22, 3)}', 3 * cb(22)), (f'5{R(2, 3)}', 5 * cb(2))), dogru=sum(cb(v) for v in hac),
       sor='Bu kutular yan yana dizildiğinde oluşan sıranın uzunluğu kaç desimetredir?',
       cozum=f'Ayrıtlar {R(16, 3)} = 2{R(2, 3)}, {R(54, 3)} = 3{R(2, 3)}, {R(128, 3)} = 4{R(2, 3)} → toplam 9{R(2, 3)}.')

# 6
va, vb = -2.6, 1.7
ornek = [(-k / 3, m / 7) for k in range(1, 30) for m in range(1, 30)]
ad6 = [('b − 2a', lambda a, b: b - 2 * a), ('b', lambda a, b: b), ('2a − b', lambda a, b: 2 * a - b),
       ('−b', lambda a, b: -b), ('a + b', lambda a, b: a + b)]
ad6 = [ad6[i] for i in (2, 0, 1, 3, 4)]
T.soru('Sayı doğrusunda 0, a ve b sayılarının yerleri gösterilmiştir.',
       [(m, all(es(f(a, b), r(a * a) + r((a - b) ** 2)) for a, b in ornek)) for m, f in ad6], dogru=True,
       sekil=dogru_cizgisi(-3.6, 2.7, 270, [(va, 'a'), (0, '0'), (vb, 'b')], h=66, taban=20),
       sor=f'Buna göre {R("a²")} + {R("(a − b)²")} ifadesinin eşiti nedir?',
       cozum='a &lt; 0 &lt; b: |a| = −a ve |a − b| = b − a → toplam b − 2a.')

# ================= Köklü işlemler =================
# 7
al = (18, 50, 8)
k = 20
c = Cizim(300, 172)
x = 8
for A, ad in zip(al, ('18 m²', '50 m²', '8 m²')):
    s = r(A) * k
    c.dik(x, 150 - s, s, s)
    c.yazi(x + s / 2, 150 - s / 2 + 5, ad)
    x += s
c.cizgi(8, 162, x, 162, TURUNCU, 2)
c.cizgi(8, 156, 8, 168, TURUNCU)
c.cizgi(x, 156, x, 168, TURUNCU)
top = sum(sade(A)[0] for A in al)
assert all(sade(A)[1] == 2 for A in al)
T.soru('Alanları 18 m², 50 m² ve 8 m² olan kare biçimindeki üç parsel, alt kenarları aynı doğru üzerinde olacak biçimde yan yana dizilmiştir.',
       S(kr(top, 2), kr(14, 2), kr(8, 2), (R(76), r(76)), kr(12, 2)), dogru=sum(r(A) for A in al), sekil=c.svg(),
       sor='Buna göre parsellerin alt kenarlarının toplam uzunluğu kaç metredir?',
       cozum=f'Kenarlar 3{R(2)}, 5{R(2)}, 2{R(2)} → toplam 10{R(2)} m.')

# 8
sat, sut = (2, 8), (18, 50)
top8 = sum(r(u * v) for u in sat for v in sut)
T.soru('Tablodaki her boş kutuya, bulunduğu satırın ve sütunun başındaki sayıların çarpımı yazılacaktır.'
       + tablo(['×', R(18), R(50)], [R(2), '', ''], [R(8), '', '']),
       S(tam(16), tam(28), tam(32), tam(round(top8)), tam(64)), dogru=top8,
       sor='Buna göre kutulara yazılan dört sayının toplamı kaçtır?',
       cozum='Çarpımlar 6, 10, 12 ve 20’dir; toplamları 48.')

# 9
q = {i for i, (u, v) in enumerate(((r(9) + r(16), r(25)), (r(2) * r(8), 4), (r(50) - r(32), r(2))), 1) if es(u, v)}
T.soru('Aşağıdaki eşitliklerden hangileri doğrudur?'
       + onculler(f'{R(9)} + {R(16)} = {R(25)}', f'{R(2)} · {R(8)} = 4', f'{R(50)} − {R(32)} = {R(2)}'),
       onc_sik(q, (2, 3), (1,), (2,), (1, 2), (1, 2, 3)), dogru=True,
       cozum=f'3 + 4 ≠ 5; {R(16)} = 4; 5{R(2)} − 4{R(2)} = {R(2)} → II ve III.')

# 10
bol = (75, 27, 12)
k = 16.6
c = Cizim(300, 62)
x = 6
for i, A in enumerate(bol):
    w = r(A) * k
    c.dik(x, 26, w, 10, (DOLGU, TURUNCU, DOLGU)[i])
    c.yazi(x + w / 2, 17, f'√{A} km', 12)
    c.yazi(x + w / 2, 54, f'{i+1}. bölüm', 11)
    x += w
fark = sade(75)[0] + sade(12)[0] - sade(27)[0]
T.soru('Bir yürüyüş parkurunun üç bölümünün uzunlukları verilmiştir. Ali 1. ve 3. bölümleri, Can ise yalnız 2. bölümü yürümüştür.',
       S(kr(1, 3), kr(2, 3), kr(3, 3), kr(fark, 3), kr(10, 3)), dogru=r(75) + r(12) - r(27), sekil=c.svg(),
       sor='Buna göre Ali, Can’dan kaç kilometre fazla yürümüştür?',
       cozum=f'(5{R(3)} + 2{R(3)}) − 3{R(3)} = 4{R(3)} km.')

# 11
A_, B_ = -r(8), r(18)
orta = (A_ + B_) / 2
T.soru(f'Sayı doğrusunda A noktası −{R(8)} sayısına, B noktası ise {R(18)} sayısına karşılık gelmektedir.',
       S((f'{kesir(R(2), 2)}', r(2) / 2), (kesir('−' + R(2), 2), -r(2) / 2), kr(1, 2), (kesir(f'5{R(2)}', 2), 5 * r(2) / 2), kr(5, 2)),
       dogru=orta, sekil=dogru_cizgisi(-3.8, 5.2, 290, [(0, '0')], [(A_, 'A'), (B_, 'B')]),
       sor='Buna göre [AB] doğru parçasının orta noktası hangi sayıya karşılık gelir?',
       cozum=f'(−2{R(2)} + 3{R(2)}) ÷ 2 = {kesir(R(2), 2)}.')

# 12
cikis = (r(75) * r(3) - r(12)) / r(3)
c = Cizim(280, 44)
x = 1
for i, (w, m) in enumerate(((42, '√75'), (50, '× √3'), (54, '− √12'), (50, '÷ √3'), (25, '?'))):
    yazi_kutu(c, x, 8, w, 28, m, 13, '#fff' if i in (0, 4) else DOLGU)
    x += w
    if i < 4:
        c.cizgi(x + 2, 22, x + 9, 22)
        c.yol(f'M{x+13} 22l-6 -3.5v7z', LACIVERT, LACIVERT, 0)
        x += 14
T.soru(f'Aşağıdaki işlem şemasına {R(75)} sayısı giriliyor ve işlemler soldan sağa sırayla uygulanıyor.',
       S((f'5{R(3)} − 2', 5 * r(3) - 2), kr(5, 3), (f'15{R(3)} − 2', 15 * r(3) - 2), tam(13), (f'15 − 2{R(3)}', 15 - 2 * r(3))),
       dogru=cikis, sekil=c.svg(), sor='Buna göre şemanın sonunda elde edilen sayı kaçtır?',
       cozum=f'{R(75)}·{R(3)} = 15; 15 − 2{R(3)}; ({R(3)}’e bölünce) 5{R(3)} − 2.')

# ================= Eşlenik =================
# 13
kisa, uzun_ = r(3) - r(2), 1 / (r(3) - r(2))
T.soru('Alanı 1 m² olan dikdörtgen biçimindeki bir camın bir kenarının uzunluğu (' + R(3) + ' − ' + R(2) + ') metredir.',
       S((f'{R(3)} − {R(2)}', kisa), tam(1), (f'{R(3)} + {R(2)}', r(3) + r(2)), (R(5) + ' + 2', r(5) + 2), tam(5)),
       dogru=uzun_, sor='Buna göre camın diğer kenarının uzunluğu kaç metredir?',
       cozum=f'{kesir(1, R(3) + " − " + R(2))} = {kesir(R(3) + " + " + R(2), "3 − 2")} = {R(3)} + {R(2)}.')

# 14
taban = r(5) - r(3)
rasy = lambda v: abs(v - round(v)) < 1e-9
q = {i for i, v in enumerate((r(5) + r(3), r(5) - r(3), r(20) + r(12)), 1) if rasy(taban * v)}
T.soru(f'({R(5)} − {R(3)}) sayısı aşağıdakilerden hangileriyle çarpılırsa sonuç bir rasyonel sayı olur?'
       + onculler(f'{R(5)} + {R(3)}', f'{R(5)} − {R(3)}', f'{R(20)} + {R(12)}'),
       onc_sik(q, (1,), (2,), (1, 2), (1, 3), (1, 2, 3)), dogru=True,
       cozum=f'I: 5 − 3 = 2. II: 8 − 2{R(15)}. III: 2({R(5)} + {R(3)}) ile çarpım 4 → I ve III.')

# 15
xx = 3 / (r(7) - 2)
nk = [(r(7) - 2, 'K'), (1.5, 'L'), (r(7), 'M'), (3.5, 'N'), (r(7) + 2, 'P')]
T.soru('Sayı doğrusu üzerinde K, L, M, N ve P noktaları işaretlenmiştir.',
       [(a, es(v, xx)) for v, a in nk], dogru=True,
       sekil=dogru_cizgisi(0, 5, 300, [(i, str(i)) for i in range(6)], nk),
       sor=f'Buna göre {kesir(3, R(7) + " − 2")} sayısına karşılık gelen nokta hangisidir?',
       cozum=f'{kesir(3, R(7) + " − 2")} = {kesir("3(" + R(7) + " + 2)", "7 − 4")} = {R(7)} + 2 ≈ 4,65 → P noktası.')

# 16
v16 = 4 / (r(3) + 1) + 6 / r(3)
T.soru(f'{kesir(4, R(3) + " + 1")} + {kesir(6, R(3))} işleminin sonucu kaçtır?',
       S((f'4{R(3)} − 4', 4 * r(3) - 4), (f'4{R(3)} − 2', 4 * r(3) - 2), kr(4, 3), (f'4{R(3)} + 2', 4 * r(3) + 2), (f'8{R(3)} − 4', 8 * r(3) - 4)),
       dogru=v16, cozum=f'İlk terim 2({R(3)} − 1), ikinci terim 2{R(3)} → 4{R(3)} − 2.')

# 17
a, b = r(6) + r(5), r(6) - r(5)
v17 = a / b + b / a
T.soru(f'a = {R(6)} + {R(5)} ve b = {R(6)} − {R(5)} olduğuna göre {kesir("a", "b")} + {kesir("b", "a")} toplamı kaçtır?',
       S(tam(2), tam(11), (f'4{R(30)}', 4 * r(30)), tam(12), tam(round(v17))), dogru=v17,
       cozum=f'a · b = 1 → toplam a² + b² = (11 + 2{R(30)}) + (11 − 2{R(30)}) = 22.')

# ================= Sıralama =================
# 18
say = sum(1 for n in range(-20, 40) if r(10) < n < r(90))
T.soru(f'{R(10)} ile {R(90)} sayıları arasında kaç tane tam sayı vardır?',
       S(tam(say), tam(7), tam(8), tam(9), tam(80)), dogru=say,
       cozum=f'3 &lt; {R(10)} &lt; 4 ve 9 &lt; {R(90)} &lt; 10 → 4, 5, …, 9: 6 tane.')

# 19
a, b, c_ = 2 * r(3), 3 * r(2), 4
q = {i for i, d in enumerate((a < c_, b < c_, a + b > 7), 1) if d}
T.soru(f'a = 2{R(3)}, b = 3{R(2)} ve c = 4 olduğuna göre aşağıdakilerden hangileri doğrudur?'
       + onculler('a &lt; c', 'b &lt; c', 'a + b &gt; 7'),
       onc_sik(q, (1,), (3,), (1, 3), (1, 2), (1, 2, 3)), dogru=True,
       cozum=f'a = {R(12)} &lt; {R(16)}, b = {R(18)} &gt; {R(16)}; a ≈ 3,46, b ≈ 4,24 → a + b ≈ 7,71.')

# 20
say = sum(1 for n in range(1, 100) if min(range(0, 12), key=lambda t: abs(r(n) - t)) == 5)
T.soru(f'n pozitif bir tam sayıdır ve {R("n")} sayısına en yakın tam sayı 5’tir.',
       S(tam(5), tam(8), tam(9), tam(say), tam(11)), dogru=say,
       sor='Buna göre n’nin alabileceği kaç farklı değer vardır?',
       cozum=f'4,5 &lt; {R("n")} &lt; 5,5 → 20,25 &lt; n &lt; 30,25 → n = 21, …, 30: 10 değer.')

# 21
kos = [('Ali', 3, 5), ('Ece', 5, 2), ('Can', 4, 3), ('Su', 2, 11), ('Efe', 6, 1)]
ikinci = sorted(kos, key=lambda t: t[1] * r(t[2]))[-2][0]
T.soru('Beş arkadaşın bir haftada koştukları toplam mesafeler tabloda verilmiştir.'
       + tablo(['Koşucu'] + [t[0] for t in kos], ['km'] + [f'<span style="white-space:nowrap">{kr(t[1], t[2])[0]}</span>' for t in kos]),
       [(m, m == ikinci) for m in ('Ali', 'Ece', 'Can', 'Su', 'Efe')], dogru=True,
       sor='Buna göre en uzun mesafeyi koşan <b>ikinci</b> kişi kimdir?',
       cozum=f'Sırasıyla {R(45)}, {R(50)}, {R(48)}, {R(44)}, {R(36)} → büyükten ikinci {R(48)}: Can.')

# ================= Rasyonel üs =================
# 22
kart = [(27, Fraction(2, 3)), (32, Fraction(3, 5)), (81, Fraction(1, 4))]
v22 = sum(t ** float(u) for t, u in kart)
T.soru('Bir oyunda oyuncunun puanı, elindeki üç kartta yazan sayıların toplamıdır.'
       + tablo(['Kart', '1', '2', '3'], ['Sayı'] + [us(t, f'{u.numerator}/{u.denominator}') for t, u in kart]),
       S(tam(18), tam(round(v22)), tam(21), tam(23), tam(25)), dogru=v22, sor='Buna göre oyuncunun puanı kaçtır?',
       cozum='27<sup>2/3</sup> = 9, 32<sup>3/5</sup> = 8, 81<sup>1/4</sup> = 3 → 20.')

# 23
poz = [k / 4 for k in range(1, 60)]
q = {i for i, f in enumerate((lambda a: es(a ** .5 * a ** (1 / 3), a ** (5 / 6)), lambda a: es((a ** (2 / 3)) ** 3, a * a),
                              lambda a: es(a ** .5 + a ** .5, a)), 1) if all(f(a) for a in poz)}
T.soru('a pozitif bir gerçek sayıdır. Buna göre aşağıdaki eşitliklerden hangileri her zaman doğrudur?'
       + onculler('a<sup>1/2</sup> · a<sup>1/3</sup> = a<sup>5/6</sup>', '(a<sup>2/3</sup>)<sup>3</sup> = a<sup>2</sup>',
                  'a<sup>1/2</sup> + a<sup>1/2</sup> = a'),
       onc_sik(q, (1, 2), (1,), (2,), (1, 3), (1, 2, 3)), dogru=True,
       cozum='I ve II üs kurallarıdır. III’te sol taraf 2a<sup>1/2</sup>’dir; her a için a’ya eşit olmaz.')

# 24
n24 = next(n for n in range(2, 9) if es(16 ** (1 / n), 2))
f = lambda v: v ** (1 / n24)
g = Graf(-1.4, 18.4, -.45, 2.8, 13, 38)
g.egri(f, 0, 18, n=500)
g.kilavuz(16, 2)
g.cizgi_px(g.X(0), g.Y(2), g.X(16), g.Y(2), GRI, 1, True)
g.nokta(16, 2, TURUNCU)
g.isaret_x(16)
g.isaret_y(2)
g.yazi(16, 2, '(16, 2)', LACIVERT, 12, 'middle', dy=-12)
T.soru('n pozitif bir tam sayı olmak üzere f(x) = x<sup>1/n</sup> fonksiyonunun grafiği şekildeki gibidir ve <span style="white-space:nowrap">(16, 2)</span> noktasından geçmektedir.',
       S(tam(2), tam(round(81 ** (1 / n24))), tam(4), tam(9), (kesir(81, 8), 81 / 8)), dogru=81 ** (1 / n24), sekil=g.svg(),
       sor='Buna göre f(81) kaçtır?', cozum='16<sup>1/n</sup> = 2 → n = 4; f(81) = 81<sup>1/4</sup> = 3.')

# 25
ad25 = [('6V<sup>1/3</sup>', lambda V: 6 * V ** (1 / 3)), ('V<sup>2/3</sup>', lambda V: V ** (2 / 3)),
        ('6V<sup>1/2</sup>', lambda V: 6 * V ** .5), ('6V<sup>3/2</sup>', lambda V: 6 * V ** 1.5),
        ('6V<sup>2/3</sup>', lambda V: 6 * V ** (2 / 3))]
T.soru('Hacmi V cm³ olan bir küpün yüzey alanını santimetrekare cinsinden veren ifade aşağıdakilerden hangisidir?',
       [(m, all(es(f(e ** 3), 6 * e * e) for e in (2, 3, 5, 7))) for m, f in ad25], dogru=True,
       cozum='Ayrıt V<sup>1/3</sup>, bir yüzün alanı V<sup>2/3</sup> → yüzey alanı 6V<sup>2/3</sup>.')

# ================= Geometri uygulamaları =================
# 26
alan = 8 + 2 * r(15)
T.soru('Alanı (8 + 2' + R(15) + ') cm² olan kare biçiminde bir karo tasarlanmıştır.',
       S(kr(2, 2), (f'{R(7)} + 1', r(7) + 1), (f'{R(6)} + {R(2)}', r(6) + r(2)), (R(15), r(15)),
         (f'{R(5)} + {R(3)}', r(5) + r(3))),
       dogru=r(alan), sor='Buna göre karonun bir kenarının uzunluğu kaç santimetredir?',
       cozum=f'8 + 2{R(15)} = ({R(5)} + {R(3)})² çünkü 5 + 3 = 8, 5 · 3 = 15. Kenar {R(5)} + {R(3)}.')

# 27
e = 2 * r(3)
L = e * 29
dx, dy = L * .42, L * .34
x0, y0 = 62, dy + 8
c = Cizim(250, round(y0 + L + 26))
o = [(x0, y0), (x0 + L, y0), (x0 + L, y0 + L), (x0, y0 + L)]
ar = [(u + dx, v - dy) for u, v in o]
for i in range(4):
    j = (i + 1) % 4
    gizli_ar = i in (2, 3)
    c.cizgi(*o[i], *o[j])
    c.cizgi(*ar[i], *ar[j], kesik=gizli_ar)
    c.cizgi(*o[i], *ar[i], kesik=(i == 3))
c.cizgi(*o[3], *ar[1], TURUNCU, 2.6)
c.yazi(x0 + L / 2, y0 + L + 19, '2√3 dm', 12.5)
T.soru(f'Bir ayrıtı 2{R(3)} dm olan küp biçimindeki boş bir kutunun içine, birbirine en uzak iki köşesi arasına düz bir çubuk yerleştirilmiştir.',
       S(kr(2, 6), tam(5), tam(round(e * r(3))), kr(6, 3), tam(12)), dogru=r(3 * e * e), sekil=c.svg(),
       sor='Buna göre çubuğun uzunluğu kaç desimetredir?',
       cozum=f'Cisim köşegeni a{R(3)} = 2{R(3)} · {R(3)} = 6 dm.')

# 28
A, B, C = (0, 0), (4, 4), (6, 2)
u = 26
P = lambda p: (30 + p[0] * u, 124 - p[1] * u)
c = Cizim(216, 150)
for i in range(7):
    c.cizgi(P((i, 0))[0], P((i, 0))[1], P((i, 4))[0], P((i, 4))[1], '#c9cfe6', 1)
for j in range(5):
    c.cizgi(*P((0, j)), *P((6, j)), '#c9cfe6', 1)
c.cokgen([P(A), P(B), P(C)], 'none', LACIVERT, 2.2)
for p, ad, ox, oy in ((A, 'A', -13, 14), (B, 'B', 0, -9), (C, 'C', 14, 5)):
    c.daire(*P(p), 3.5, TURUNCU, TURUNCU)
    c.yazi(P(p)[0] + ox, P(p)[1] + oy, ad)
cevre = math.dist(A, B) + math.dist(B, C) + math.dist(C, A)
T.soru('Birim karelerden oluşan zeminde, köşeleri ızgara noktalarında olan ABC üçgeni çizilmiştir.',
       S((f'6{R(2)} + 2{R(10)}', 6 * r(2) + 2 * r(10)), (f'8{R(2)} + 2{R(10)}', 8 * r(2) + 2 * r(10)), (f'6{R(2)} + 4{R(5)}', 6 * r(2) + 4 * r(5)),
         (f'6{R(2)} + 2{R(13)}', 6 * r(2) + 2 * r(13)), (f'12 + 2{R(10)}', 12 + 2 * r(10))),
       dogru=cevre, sekil=c.svg(), sor='Buna göre ABC üçgeninin çevresi kaç birimdir?',
       cozum=f'|AB| = 4{R(2)}, |BC| = 2{R(2)}, |AC| = {R("36 + 4")} = 2{R(10)}.')

# 29
boy, ayak = 2 * r(10), 2
yuk = r(boy ** 2 - ayak ** 2)
k = 17
zemin = yuk * k + 14
c = Cizim(220, round(zemin + 28))
dv = 70
c.cizgi(dv, 4, dv, zemin, '#222', 2.4)
c.cizgi(dv, zemin, 200, zemin, '#222', 2.4)
c.cizgi(dv, zemin - yuk * k, dv + ayak * k, zemin, TURUNCU, 3)
c.yol(f'M{dv} {zemin-10}h10v10', k=1.2)
c.yazi(dv + ayak * k / 2, zemin + 19, '2 m', 12.5)
c.yazi(dv + ayak * k / 2 + 14, zemin - yuk * k / 2, '2√10 m', 12.5, hiza='start')
c.yazi(dv - 14, zemin - yuk * k / 2 + 5, '?', 14, TURUNCU)
T.soru(f'2{R(10)} m uzunluğundaki bir merdiven, alt ucu duvardan 2 m uzakta olacak biçimde dik bir duvara yaslanmıştır.',
       S(tam(4), kr(2, 6), kr(4, 2), tam(round(yuk)), kr(2, 11)), dogru=yuk, sekil=c.svg(),
       sor='Buna göre merdivenin üst ucu yerden kaç metre yüksektedir?',
       cozum=f'h² = (2{R(10)})² − 2² = 40 − 4 = 36 → h = 6 m.')

# 30
s1, s2 = r(12), r(27)
k = 19
c = Cizim(280, round(s2 * k + 12))
x0, y0, alt_ = 10, 6, 6 + s2 * k
c.dik(x0, y0, (s1 + s2) * k, s2 * k, TURUNCU)
c.dik(x0, alt_ - s1 * k, s1 * k, s1 * k, '#fff')
c.dik(x0 + s1 * k, y0, s2 * k, s2 * k, '#fff')
c.yazi(x0 + s1 * k / 2, alt_ - s1 * k / 2 + 5, '12 m²')
c.yazi(x0 + s1 * k + s2 * k / 2, y0 + s2 * k / 2 + 5, '27 m²')
boyali = (s1 + s2) * s2 - 12 - 27
T.soru('Dikdörtgen bir bahçeye, alanları 12 m² ve 27 m² olan kare çiçeklikler, büyük karenin bir kenarı bahçenin kısa kenarının tamamını kaplayacak ve kareler yan yana olacak biçimde şekildeki gibi yapılmış; boyalı bölgeye çim ekilecektir.',
       S(tam(3), tam(round(boyali)), tam(9), tam(15), tam(18)), dogru=boyali, sekil=c.svg(),
       sor='Buna göre boyalı bölgenin alanı kaç m²’dir?',
       cozum=f'Kenarlar 2{R(3)} ve 3{R(3)}. Boyalı dikdörtgen: 2{R(3)} · (3{R(3)} − 2{R(3)}) = 6 m².')

T.yaz(D)
