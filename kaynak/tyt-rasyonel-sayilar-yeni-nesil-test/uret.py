"""TYT Rasyonel Sayılar testi (30 soru). Kullanım: python3 uret.py  ->  test.html"""
import os, sys
from fractions import Fraction as Q
from math import ceil, sin, cos, radians
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.dont_write_bytecode = True
from ayt_test import *

T = Test('tyt-rasyonel-sayilar-yeni-nesil-test', 'Rasyonel Sayılar',
         ['Sadeleştirme ve genişletme', 'Sayı doğrusu', 'Sıralama', 'Dört işlem', 'Kesir problemleri',
          'Merdivenli kesirler', 'Ondalık ve devirli ondalık sayılar'], sure=50, sinav='TYT')


def F(v):
    """Rasyonel sayının HTML yazımı."""
    v = Q(v)
    s = str(abs(v.numerator)) if v.denominator == 1 else kesir(abs(v.numerator), v.denominator)
    return ('−' if v < 0 else '') + s


def S(*v, yaz=F):
    """Sayısal şıklar: küçükten büyüğe."""
    return [(yaz(i), Q(i)) for i in sorted(v)]


def K(p, q):
    return kesir(p, q)


def ana(p, q):
    """Merdivenli kesirde ana çizgisi belirgin kesir."""
    return kesir(f'&nbsp;{p}&nbsp;', f'&nbsp;{q}&nbsp;')


def ek_(k, e):
    """Kesir ile eki aynı satırda tutar."""
    return f'<span style="white-space:nowrap">{k}{e}</span>'


def dec(v, n=2):
    s = f'{float(v):.{n}f}'
    return s.replace('.', ',').replace('-', '−')


def ust(s):
    """Devreden basamaklar (üst çizgi)."""
    return f'<span style="text-decoration:overline">{s}</span>'


def devir(tam, sabit, devreden):
    """tam,sabit(devreden) sayısının kesir değeri."""
    k, m = len(sabit), len(devreden)
    return tam + Q(int(sabit + devreden) - int(sabit or 0), (10**m - 1) * 10**k)


def kume(dogru_kume, secenekler):
    """Öncül şıkları: (yazı, o küme doğru mu)."""
    ad = {1: 'I', 2: 'II', 3: 'III'}
    out = []
    for s in secenekler:
        r = [ad[i] for i in s]
        yazi = ('Yalnız ' + r[0]) if len(r) == 1 else (', '.join(r[:-1]) + ' ve ' + r[-1])
        out.append((yazi, set(s) == set(dogru_kume)))
    return out


ORNEK = [Q(i, 97) for i in range(1, 97)]   # (0, 1) aralığında tarama değerleri


def dogrusu(x0, x1, adim, noktalar=(), tikyazi=None, w=300, h=62):
    """Ölçekli sayı doğrusu. noktalar: (değer, ad, renk)."""
    c = Cizim(w, h)
    pay, y = 18, 32
    X = lambda v: pay + float((Q(v) - x0) / (Q(x1) - x0)) * (w - 2 * pay)
    c.cizgi(4, y, w - 4, y, '#222', 1.3)
    c.yol(f'M{w-1} {y}l-7-3.4v6.8zM1 {y}l7-3.4v6.8z', '#222', '#222', .5)
    n = (Q(x1) - x0) / adim
    assert n.denominator == 1
    for i in range(int(n) + 1):
        v = x0 + i * adim
        c.cizgi(X(v), y - 5, X(v), y + 5, '#222', 1.3)
    for v, m in (tikyazi or {}).items():
        c.yazi(X(v), y + 21, m, 12, '#222')
    for v, m, renk in noktalar:
        c.daire(X(v), y, 4, renk, renk)
        c.yazi(X(v), y - 11, m, 13, renk)
    return c.svg()


# ---------------- Sadeleştirme ve genişletme ----------------
# 1
sekiller = [(3, 2, {0, 1, 3, 5}), (3, 3, {0, 2, 3, 4, 7, 8}), (4, 3, {0, 1, 2, 4, 5, 7, 8, 10, 11})]
oran = [Q(len(b), s * r) for s, r, b in sekiller]
c = Cizim(300, 92)
for i, ((sut, sat, boyali), ad) in enumerate(zip(sekiller, ('I', 'II', 'III'))):
    x0 = 8 + i * 102
    for k in range(sut * sat):
        c.dik(x0 + (k % sut) * 80 / sut, 8 + (k // sut) * 60 / sat, 80 / sut, 60 / sat,
              MAVI if k in boyali else '#fff', k=1.3)
    c.yazi(x0 + 40, 86, ad)
ciftler = [('I ve II', [0, 1]), ('I ve III', [0, 2]), ('II ve III', [1, 2]), ('I, II ve III', [0, 1, 2])]
denk = [i for i in range(3) if sum(oran[i] == o for o in oran) > 1]
sik = [(a, k == denk) for a, k in ciftler] + [('Hiçbiri', denk == [])]
T.soru('Eş dikdörtgenlerin her biri kendi içinde eş parçalara ayrılmış ve bazı parçalar boyanmıştır.', sik,
       dogru=True, sekil=c.svg(), sor='Boyalı kısmı gösteren kesirlerden hangileri birbirine denktir?',
       cozum=f'I: {K(4,6)} = {K(2,3)}, II: {K(6,9)} = {K(2,3)}, III: {K(9,12)} = {K(3,4)}. Denk olanlar I ve II.')

# 2
deg = [(a, b) for a in range(3, 60, 3) for b in range(a + 3, 90, 3)]
ifade = [lambda a, b: Q(3 * a, 3 * b), lambda a, b: Q(a + 3, b + 3), lambda a, b: Q(a // 3, b // 3)]
dk = [i + 1 for i, f in enumerate(ifade) if all(f(a, b) == Q(a, b) for a, b in deg)]
T.soru('<p>a ve b, 3’ün katı olan pozitif tam sayılar ve a &lt; b’dir.</p>' +
       onculler(f'{K("3 · a", "3 · b")} = {K("a", "b")}', f'{K("a + 3", "b + 3")} = {K("a", "b")}',
                f'{K("a : 3", "b : 3")} = {K("a", "b")}') + '<p>eşitliklerinden hangileri her zaman doğrudur?</p>',
       kume(dk, [[1], [1, 3], [3], [1, 2], [1, 2, 3]]), dogru=True,
       cozum='Pay ve payda aynı sayıyla çarpılır ya da bölünürse değer değişmez; aynı sayı eklenirse değişir.')

# 3
adet = sum(1 for a in range(1, 200) for b in range(1, 300) if Q(a, b) == Q(3, 8) and 10 <= a + b <= 99)
T.soru(f'En sade hâli {K(3, 8)} olan {K("a", "b")} kesirlerinde a ve b pozitif tam sayılardır.<br>'
       'Buna göre a + b toplamı iki basamaklı olan kaç farklı {0} kesri yazılabilir?'.format(K("a", "b")),
       S(6, 7, 8, 9, 10), dogru=adet,
       cozum=f'a = 3k, b = 8k → a + b = 11k. 10 ≤ 11k ≤ 99 → k = 1, 2, …, {adet}; {adet} kesir yazılır.')

# 4
(p, q), = [(a, b) for a in range(1, 60) for b in range(1, 60) if Q(a + 3, b) == 1 and Q(a, b + 4) == Q(1, 2)]
T.soru(f'{K("a", "b")} kesrinin payına 3 eklenince kesrin değeri 1, paydasına 4 eklenince ise {K(1, 2)} oluyor.<br>'
       f'Buna göre {K("a", "b")} kesri aşağıdakilerden hangisidir?',
       S(Q(4, 7), Q(3, 5), Q(5, 8), Q(2, 3), Q(7, 10)), dogru=Q(p, q),
       cozum=f'a + 3 = b ve 2a = b + 4 → a = {p}, b = {q}.')

# ---------------- Sayı doğrusu ----------------
# 5
A, B = 0 + 3 * Q(1, 4), 1 + 3 * Q(1, 4)
sek = dogrusu(Q(0), 2, Q(1, 4), [(A, 'A', MAVI), (B, 'B', TURUNCU)], {0: '0', 1: '1', 2: '2'})
T.soru('Aşağıdaki sayı doğrusunda ardışık iki tam sayının arası eş parçalara ayrılmıştır.',
       S(Q(7, 16), Q(15, 16), Q(21, 16), Q(21, 8), Q(5, 2)), dogru=A * B, sekil=sek, sor='Buna göre A · B çarpımı kaçtır?',
       cozum=f'Her parça {K(1,4)}’dir: A = {F(A)}, B = {F(B)} → A · B = {F(A*B)}.')

# 6
A, B = Q(-1, 2), Q(5, 4)
C = (A + B) / 2
sek = dogrusu(Q(-1), 2, Q(1, 4), [(A, 'A', MAVI), (C, 'C', TURUNCU), (B, 'B', MAVI)],
              {-1: '−1', 0: '0', 1: '1', 2: '2'})
T.soru('Aşağıdaki sayı doğrusunda ardışık iki tam sayının arası dört eş parçaya ayrılmıştır. C noktası, A ile B’nin '
       'tam ortasındadır.', S(Q(1, 4), Q(3, 8), Q(1, 2), Q(3, 4), Q(7, 8)), dogru=C, sekil=sek,
       sor='Buna göre C noktasına karşılık gelen sayı kaçtır?',
       cozum=f'A = {F(A)}, B = {F(B)} → C = (A + B) : 2 = {F(C)}.')

# 7
k, l, m = Q(-5, 3), Q(-2, 3), Q(1, 3)
sek = dogrusu(Q(-2), 1, Q(1, 3), [(k, 'K', MAVI), (l, 'L', MAVI), (m, 'M', MAVI)],
              {-2: '−2', -1: '−1', 0: '0', 1: '1'})
dk = [i for i, t in enumerate([k == -(1 + Q(2, 3)), k * l > 1, k + m == -2], 1) if t]
T.soru('Aşağıdaki sayı doğrusunda ardışık iki tam sayının arası üç eş parçaya ayrılmıştır.',
       kume(dk, [[1], [2], [1, 2], [1, 3], [1, 2, 3]]), dogru=True, sekil=sek,
       sor=onculler(f'K = −1{K(2,3)}', 'K · L &gt; 1', 'K + M = −2') + 'ifadelerinden hangileri doğrudur?',
       cozum=f'K = {F(k)}, L = {F(l)}, M = {F(m)}: K · L = {F(k*l)} &gt; 1, K + M = {F(k+m)}.')

# 8
bas, son = Q(1, 4), Q(2, 3)
ad = (son - bas) / 5
N = bas + 3 * ad
sek = dogrusu(bas, son, ad, [(N, 'N', TURUNCU)], {bas: '1/4', son: '2/3'})
T.soru(f'Aşağıdaki sayı doğrusunda {K(1,4)} ile {K(2,3)} arası beş eş parçaya ayrılmıştır.',
       S(Q(2, 5), Q(5, 12), Q(1, 2), Q(7, 12), Q(3, 5)), dogru=N, sekil=sek, sor='Buna göre N noktasına karşılık gelen sayı kaçtır?',
       cozum=f'Bir parça ({F(son)} − {F(bas)}) : 5 = {F(ad)} → N = {F(bas)} + 3 · {F(ad)} = {F(N)}.')

# ---------------- Sıralama ----------------
# 9
yol = dict(a=Q(7, 9), b=Q(11, 13), c=Q(5, 6))
sira = ''.join(sorted(yol, key=yol.get))
sik = [(' &lt; '.join(s), s == sira) for s in ('abc', 'acb', 'bca', 'cab', 'cba')]
T.soru(f'Aynı parkurda koşan Ali yolun {ek_(K(7,9), "’sini")}, Burak {ek_(K(11,13), "’ini")}, Cem ise {ek_(K(5,6), "’ini")} tamamlamıştır. '
       'Bu kesirler sırasıyla a, b ve c’dir.<br>Buna göre aşağıdaki sıralamalardan hangisi doğrudur?', sik, dogru=True,
       cozum=f'Kalanlar: {K(2,9)} &gt; {K(2,12)} &gt; {K(2,13)}. Kalanı büyük olan küçüktür: a &lt; c &lt; b.')

# 10
atlama = {'Ali': ('2,08', Q(208, 100)), 'Can': ('2,1', Q(21, 10)), 'Deniz': ('2,075', Q(2075, 1000)),
          'Ece': ('2,009', Q(2009, 1000))}
sira = sorted(atlama, key=lambda i: -atlama[i][1])
sik = [(', '.join(s), list(s) == sira) for s in (
    ('Ali', 'Can', 'Deniz', 'Ece'), ('Can', 'Deniz', 'Ali', 'Ece'), ('Deniz', 'Ece', 'Ali', 'Can'),
    ('Ece', 'Deniz', 'Can', 'Ali'), ('Can', 'Ali', 'Deniz', 'Ece'))]
T.soru('Bir uzun atlama yarışında dört sporcunun dereceleri aşağıdaki tabloda verilmiştir.', sik, dogru=True,
       sekil=tablo(['Sporcu', *atlama], ['Derece (m)', *[v[0] for v in atlama.values()]]),
       sor='Sporcuların en uzun atlayandan en kısa atlayana doğru sıralanışı hangisidir?',
       cozum='2,100 &gt; 2,080 &gt; 2,075 &gt; 2,009 → Can, Ali, Deniz, Ece.')

# 11
on = [lambda x: x * x < x, lambda x: x < 1 / x, lambda x: x / 2 > x * x]
dk = [i + 1 for i, f in enumerate(on) if all(f(x) for x in ORNEK)]
T.soru('<p>0 &lt; x &lt; 1 olmak üzere,</p>' + onculler('x² &lt; x', f'x &lt; {K(1, "x")}', f'{K("x", 2)} &gt; x²') +
       '<p>eşitsizliklerinden hangileri her zaman doğrudur?</p>',
       kume(dk, [[1], [2], [1, 2], [1, 3], [1, 2, 3]]), dogru=True,
       cozum=f'I ve II her x ∈ (0, 1) için doğrudur. III, x = {K(3,4)} için yanlıştır.')

# 12
atis = {'Cem': (24, 18), 'Ada': (30, 21), 'Bora': (40, 27), 'Dila': (20, 14), 'Efe': (36, 25)}
oran = {i: Q(v[1], v[0]) for i, v in atis.items()}
(en,) = [i for i in oran if oran[i] == max(oran.values())]
T.soru('Beş basketbolcunun attığı ve isabet ettirdiği şut sayıları tabloda verilmiştir.',
       [(i, i == en) for i in atis], dogru=True,
       sekil=tablo(['Oyuncu', *atis], ['Atış', *[v[0] for v in atis.values()]], ['İsabet', *[v[1] for v in atis.values()]]),
       sor=f'İsabet oranı ({K("isabet", "atış")}) en yüksek olan oyuncu hangisidir?',
       cozum=f'Cem {dec(oran["Cem"])}; Ada 0,70; Bora 0,675; Dila 0,70; Efe yaklaşık 0,69. En büyük oran Cem’indir.')

# ---------------- Dört işlem ----------------
# 13
serit = [(3, 2), (4, 1), (6, 5)]
c = Cizim(260, 96)
for i, (n, b) in enumerate(serit):
    for j in range(n):
        c.dik(10 + j * 240 / n, 6 + i * 32, 240 / n, 22, MAVI if j < b else '#fff', k=1.4)
top = sum(Q(b, n) for n, b in serit)
T.soru('Eş uzunluktaki üç şeridin her biri kendi içinde eş parçalara ayrılıp bazı parçaları boyanmıştır.',
       S(Q(13, 12), Q(5, 4), Q(3, 2), Q(7, 4), Q(11, 6)), dogru=top, sekil=c.svg(),
       sor='Buna göre boyalı kısımların toplam uzunluğu bir şeridin kaç katıdır?',
       cozum=f'{K(2,3)} + {K(1,4)} + {K(5,6)} = {F(top)}.')

# 14
sol, sag1 = [Q(1, 2), Q(3, 4)], Q(2, 3)
x = sum(sol) - sag1
c = Cizim(280, 132)
c.cizgi(40, 74, 240, 74, k=3)
c.cokgen([(140, 74), (120, 122), (160, 122)])
for merkez, yazilar in ((70, ('1/2', '3/4')), (210, ('2/3', '?'))):
    c.cizgi(merkez - 52, 60, merkez + 52, 60, k=3)
    c.cizgi(merkez, 60, merkez, 74)
    for i, m in enumerate(yazilar):
        bx = merkez - 46 + i * 50
        c.dik(bx, 22, 42, 36, ACIK, rx=4)
        c.yazi(bx + 21, 45, m, 13)
T.soru('Aşağıdaki eşit kollu terazi dengededir. Kütlelerin üzerinde kilogram cinsinden değerleri yazılıdır.',
       S(Q(7, 12), Q(2, 3), Q(3, 4), Q(5, 4), Q(23, 12)), dogru=x, sekil=c.svg(), sor='Buna göre “?” ile gösterilen kütle kaç kilogramdır?',
       cozum=f'{K(1,2)} + {K(3,4)} = {K(2,3)} + ? → ? = {F(sum(sol))} − {K(2,3)} = {F(x)}.')

# 15
carp, cik, bol, cikti = Q(3, 4), Q(1, 2), Q(5, 8), Q(2)
giris = (cikti * bol + cik) / carp
assert (giris * carp - cik) / bol == cikti
c = Cizim(300, 46)
c.yazi(12, 28, 'x', 14)
for i, m in enumerate(('× 3/4', '− 1/2', ': 5/8')):
    bx = 40 + i * 77
    c.cizgi(bx - 20, 23, bx - 3, 23)
    c.yol(f'M{bx-1} 23l-7-3.5v7z', LACIVERT, LACIVERT, .5)
    c.dik(bx, 8, 54, 30, ACIK, rx=6)
    c.yazi(bx + 27, 28, m, 13)
c.cizgi(249, 23, 266, 23)
c.yol('M269 23l-7-3.5v7z', LACIVERT, LACIVERT, .5)
c.yazi(283, 28, '2', 14, TURUNCU)
T.soru('Aşağıdaki düzenekte girilen x sayısına, soldan sağa doğru kutulardaki işlemler sırayla uygulanmaktadır.',
       S(Q(7, 6), Q(4, 3), Q(7, 4), Q(7, 3), Q(18, 5)), dogru=giris, sekil=c.svg(),
       sor='Çıkan sayı 2 olduğuna göre x kaçtır?',
       cozum=f'Sondan geriye: 2 · {K(5,8)} = {K(5,4)}; {K(5,4)} + {K(1,2)} = {K(7,4)}; {K(7,4)} : {K(3,4)} = {F(giris)}.')

# 16
h32, h23, h54, h13 = Q(3, 2), Q(2, 3), Q(5, 4), Q(1, 3)
degerler = [(h32 - h23) / h54 + h13,            # verilen ifade
            (Q(3, 2) - Q(2, 3)) / h54 + h13,
            (Q(9, 6) - Q(4, 6)) / h54 + h13,
            Q(5, 6) * Q(4, 5) + h13,
            Q(5, 6) * (Q(4, 5) + h13),
            Q(5, 6) * Q(17, 15)]
hatali = next(i for i in range(1, 6) if degerler[i] != degerler[i - 1])
adimlar = [f'({K(3,2)} − {K(2,3)}) : {K(5,4)} + {K(1,3)}', f'({K(9,6)} − {K(4,6)}) : {K(5,4)} + {K(1,3)}',
           f'{K(5,6)} · {K(4,5)} + {K(1,3)}', f'{K(5,6)} · ({K(4,5)} + {K(1,3)})', f'{K(5,6)} · {K(17,15)}']
T.soru(f'Bir öğrenci (1{K(1,2)} − {K(2,3)}) : {K(5,4)} + {K(1,3)} işlemini aşağıdaki adımlarla yapmıştır.',
       [(f'{i}.', Q(i)) for i in range(1, 6)], dogru=Q(hatali),
       sekil=tablo(*[[f'{i}. adım', s] for i, s in enumerate(adimlar, 1)]),
       sor='Buna göre ilk hata kaçıncı adımda yapılmıştır?',
       cozum=f'4. adımda toplama çarpmadan önce yapılmıştır. Doğrusu: {K(2,3)} + {K(1,3)} = 1.')

# 17
carpim = Q(1)
for n in range(2, 11):
    carpim *= 1 - Q(1, n)
T.soru(f'(1 − {K(1,2)}) · (1 − {K(1,3)}) · (1 − {K(1,4)}) · … · (1 − {K(1,10)})<br>çarpımının sonucu kaçtır?',
       S(Q(1, 20), Q(1, 10), Q(1, 9), Q(1, 2), Q(9, 10)), dogru=carpim,
       cozum=f'{K(1,2)} · {K(2,3)} · {K(3,4)} · … · {K(9,10)} = {F(carpim)} (ara çarpanlar sadeleşir).')

# ---------------- Kesir problemleri ----------------
# 18
once, sonra, ek = Q(2, 5), Q(7, 10), 24
depo = Q(ek) / (sonra - once)
c = Cizim(270, 134)
for x0, o, alt_ in ((40, once, 'Önce'), (180, sonra, 'Sonra')):
    h = 100
    c.dik(x0, 10 + h * float(1 - o), 60, h * float(o), '#9db0ff', 'none', 0)
    c.dik(x0, 10, 60, h, 'none', k=1.8)
    for i in range(1, 10):
        c.cizgi(x0, 10 + i * 10, x0 + 8, 10 + i * 10, k=1.1)
    c.yazi(x0 + 30, 129, alt_, 12)
T.soru('Eş aralıklarla işaretlenmiş bir su deposuna 24 litre su eklenmiştir. Deponun su eklenmeden önceki ve sonraki '
       'durumu aşağıda gösterilmiştir.', S(48, 60, 64, 72, 80), dogru=depo, sekil=c.svg(),
       sor='Buna göre deponun tamamı kaç litre su alır?',
       cozum=f'Doluluk {K(4,10)}’ten {K(7,10)}’ye çıkmıştır: {K(3,10)} depo = 24 L → depo = {depo} L.')

# 19
kalan = (1 - Q(1, 4)) * (1 - Q(1, 3)) * (1 - Q(2, 5))
maas = Q(6000) / kalan
T.soru(f'Elif maaşının {ek_(K(1,4), "’ini")} kiraya, kalan paranın {ek_(K(1,3), "’ini")} faturalara, en son kalan paranın '
       f'{ek_(K(2,5), "’sini")} mutfağa ayırınca elinde 6000 TL kalıyor.<br>Buna göre Elif’in maaşı kaç TL’dir?',
       S(15000, 18000, 20000, 24000, 30000), dogru=maas,
       cozum=f'{K(3,4)} · {K(2,3)} · {K(3,5)} = {K(3,10)} → maaşın {K(3,10)}’ü 6000 TL → maaş = {maas} TL.')

# 20
goz = Q(3, 7) * Q(1, 3) + Q(4, 7) * Q(1, 4)
mevcut = Q(8) / goz
T.soru(f'Bir sınıfın {ek_(K(3,7), "’ü")} kızdır. Kızların {ek_(K(1,3), "’i")}, erkeklerin {ek_(K(1,4), "’i")} gözlüklüdür. Sınıfta toplam '
       '8 gözlüklü öğrenci vardır.<br>Buna göre sınıf mevcudu kaçtır?', S(21, 28, 35, 42, 56), dogru=mevcut,
       cozum=f'Gözlüklüler: {K(3,7)} · {K(1,3)} + {K(4,7)} · {K(1,4)} = {F(goz)} → mevcut = 8 : {F(goz)} = {mevcut}.')

# 21
roman_a, oyku_a = 150, 90
siir_a = 360 - roman_a - oyku_a
toplam_k = Q(56 * 360, siir_a)
roman = toplam_k * roman_a / 360
c = Cizim(220, 190)
cx, cy, r = 110, 95, 88
nk = lambda a, rr=r: (cx + rr * sin(radians(a)), cy - rr * cos(radians(a)))
# dilimler saat yönünde: öykü 0–90, roman 90–240, şiir 240–360
for a0, a1, renk in ((0, oyku_a, DOLGU), (oyku_a, oyku_a + roman_a, '#b9c6ff'), (oyku_a + roman_a, 360, '#fff')):
    (x1, y1), (x2, y2) = nk(a0), nk(a1)
    c.yol(f'M{cx} {cy}L{x1:.2f} {y1:.2f}A{r} {r} 0 {int(a1-a0 > 180)} 1 {x2:.2f} {y2:.2f}Z', renk)
c.yol(f'M{cx} {cy-13}h13v13', k=1.3)
c.yazi(*nk(45, 52), 'Öykü')
x_, y_ = nk(oyku_a + roman_a / 2, 54)
c.yazi(x_, y_, 'Roman'); c.yazi(x_, y_ + 17, f'{roman_a}°')
x_, y_ = nk(oyku_a + roman_a + siir_a / 2, 50)
c.yazi(x_, y_, 'Şiir')
T.soru('Bir kitaplıktaki öykü, roman ve şiir kitaplarının sayılarının dağılımı daire grafiğinde verilmiştir.',
       S(42, 56, 70, 84, 140), dogru=roman, sekil=c.svg(), sor='Kitaplıkta 56 şiir kitabı olduğuna göre kaç roman vardır?',
       cozum=f'Şiir: 360° − 90° − 150° = 120°. 120° → 56 kitap, 150° → 56 · {K(150,120)} = {roman} kitap.')

# 22
g1, g2 = Q(3, 4), Q(3, 8)
depo2 = Q(18) / (g1 - g2)


def gosterge(c, cx, o, alt_):
    cy, r = 80, 58
    pt = lambda o_, rr: (cx - rr * cos(radians(180 * float(o_))), cy - rr * sin(radians(180 * float(o_))))
    c.yol(f'M{cx-r} {cy}A{r} {r} 0 0 1 {cx+r} {cy}')
    for i in range(9):
        c.cizgi(*pt(Q(i, 8), r - (10 if i % 4 == 0 else 6)), *pt(Q(i, 8), r), k=1.6)
    c.cizgi(cx, cy, *pt(o, r - 15), TURUNCU, 3)
    c.daire(cx, cy, 4, LACIVERT)
    c.yazi(cx - r, cy + 17, 'E', 12); c.yazi(cx + r, cy + 17, 'F', 12)
    c.yazi(cx, cy + 22, alt_, 12)


c = Cizim(300, 108)
gosterge(c, 76, g1, 'Önce'); gosterge(c, 224, g2, 'Sonra')
T.soru('Yakıt göstergesinde E deponun boş, F dolu olduğunu gösterir; çizgiler eş aralıklıdır. Bir otomobil 18 litre '
       'yakıt harcayınca gösterge aşağıdaki gibi değişmiştir.', S(36, 40, 44, 48, 54), dogru=depo2, sekil=c.svg(),
       sor='Buna göre otomobilin deposu kaç litre yakıt alır?',
       cozum=f'İbre {K(6,8)}’dan {K(3,8)}’e inmiştir: {K(3,8)} depo = 18 L → depo = {depo2} L.')

# 23
(sayfa,) = [n for n in range(5, 1000, 5) if Q(n - (Q(n, 5) + 6), 2) == 33]
T.soru('Ece bir kitabı üç günde bitirmiştir. Okuduğu sayfalar tablodaki gibidir.',
       S(72, 75, 80, 84, 90), dogru=sayfa,
       sekil=tablo(['Gün', 'Okunan'], ['1.', f'Kitabın {K(1,5)}’i ve 6 sayfa daha'],
                   ['2.', 'Kalan sayfaların yarısı'], ['3.', '33 sayfa']),
       sor='Buna göre kitap kaç sayfadır?',
       cozum=f'Kitap x sayfa olsun. 2. günden sonra 33 sayfa kaldığına göre 1. günden sonra 66 sayfa vardır: {K("4x", 5)} − 6 = 66 → x = {sayfa}.')

# ---------------- Merdivenli kesirler ----------------
# 24
v = 1 + 1 / (1 + 1 / (1 + Q(1, 2)))
T.soru(f'<div class="mb">1 + {ana(1, "1 + " + K(1, "1 + " + K(1, 2)))}</div><p>işleminin sonucu kaçtır?</p>',
       S(Q(8, 5), Q(13, 8), Q(5, 3), Q(7, 4), 2), dogru=v,
       cozum=f'En içten: 1 + {K(1,2)} = {K(3,2)} → 1 + {K(2,3)} = {K(5,3)} → 1 + {K(3,5)} = {F(v)}.')

# 25
(kok_,) = [Q(i, 2) for i in range(-40, 41) if i not in (-2, -4) and Q(2) / (1 + 1 / (1 + Q(i, 2))) == Q(3, 2)]
T.soru(f'<div class="mb">{ana(2, "1 + " + K(1, "1 + x"))} = {K(3, 2)}</div><p>eşitliğini sağlayan x değeri kaçtır?</p>',
       S(Q(1, 2), 1, 2, 3, 4), dogru=kok_,
       cozum=f'1 + {K(1, "1 + x")} = {K(4,3)} → {K(1, "1 + x")} = {K(1,3)} → x = {kok_}.')

# 26
mx, my = Q(2, 3) / 4, 2 / Q(3, 4)
T.soru(f'Ana kesir çizgisi uzun olmak üzere,<div class="mb">x = {ana(K(2, 3), 4)} &nbsp;&nbsp; ve &nbsp;&nbsp; '
       f'y = {ana(2, K(3, 4))}</div><p>olduğuna göre {K("y", "x")} kaçtır?</p>',
       S(Q(1, 16), 1, 4, 16, 24), dogru=my / mx,
       cozum=f'x = {K(2,3)} : 4 = {F(mx)}, y = 2 : {K(3,4)} = {F(my)} → y : x = {F(my/mx)}.')

# ---------------- Ondalık ve devirli ondalık ----------------
# 27
urun = [('Elma', Q(5, 2), Q(248, 10)), ('Muz', Q(6, 5), Q(455, 10))]
ustu = 200 - sum(m * f for _, m, f in urun)
T.soru('Bir müşteri tablodaki ürünleri alıp kasaya 200 TL veriyor.',
       [(dec(i), i) for i in sorted([Q(824, 10), Q(834, 10), Q(836, 10), Q(846, 10), Q(1166, 10)])],
       dogru=ustu, sekil=tablo(['Ürün', 'Miktar (kg)', '1 kg fiyatı (TL)'],
                               *[[u, dec(m, 1), dec(f)] for u, m, f in urun]),
       sor='Buna göre müşteri kaç TL para üstü alır?',
       cozum=f'2,5 · 24,80 = 62 ve 1,2 · 45,50 = 54,60 → 200 − 116,60 = {dec(ustu)} TL.')

# 28
t = devir(0, '', '3') + devir(0, '1', '6')
T.soru(f'0,{ust(3)} + 0,1{ust(6)} toplamı kaçtır?', S(Q(1, 2), Q(5, 9), Q(17, 30), Q(3, 5), Q(2, 3)), dogru=t,
       cozum=f'0,{ust(3)} = {K(1,3)}, 0,1{ust(6)} = {K(15,90)} = {K(1,6)} → toplam {F(t)}.')

# 29
tur = ceil((3 + Q(1, 2)) / Q(2, 5))
T.soru(f'Bir turu 0,4 km olan pistte Selin en az 3{K(1,2)} km koşmak istiyor.<br>'
       'Buna göre Selin en az kaç tam tur koşmalıdır?', S(8, 9, 10, 14, 35), dogru=tur,
       cozum=f'3,5 : 0,4 = 8,75 → en az {tur} tam tur.')

# 30
dk = [i for i, t_ in enumerate([devir(0, '', '9') == 1, devir(0, '4', '5') == Q(41, 90),
                                devir(0, '', '27') == Q(27, 90)], 1) if t_]
T.soru(onculler(f'0,{ust(9)} = 1', f'0,4{ust(5)} = {K(41, 90)}', f'0,{ust(27)} = {K(27, 90)}') +
       '<p>eşitliklerinden hangileri doğrudur?</p>',
       kume(dk, [[1], [2], [2, 3], [1, 2, 3], [1, 2]]), dogru=True,
       cozum=f'0,4{ust(5)} = {K("45 − 4", 90)}; 0,{ust(27)} = {K(27, 99)} olduğundan III yanlıştır.')

T.yaz(D)
