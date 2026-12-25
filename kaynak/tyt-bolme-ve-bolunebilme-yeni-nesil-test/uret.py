"""TYT Bölme ve Bölünebilme testi (30 soru). Kullanım: python3 uret.py  ->  test.html"""
import os, sys
from itertools import permutations
from math import prod
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.dont_write_bytecode = True
from ayt_test import *

T = Test('tyt-bolme-ve-bolunebilme-yeni-nesil-test', 'Bölme ve Bölünebilme',
         ['Bölme algoritması', 'Kalan problemleri', 'Bölünebilme kuralları', 'Döngü problemleri'], sure=50, sinav='TYT')


def S(*v):
    """Sayısal şıklar: küçükten büyüğe."""
    return [(str(i), i) for i in sorted(v)]


def tek(kume):
    kume = list(kume)
    assert len(kume) == 1, kume
    return kume[0]


def onc_sik(dk, *secenek):
    ad = {(1,): 'Yalnız I', (2,): 'Yalnız II', (3,): 'Yalnız III', (1, 2): 'I ve II', (1, 3): 'I ve III',
          (2, 3): 'II ve III', (1, 2, 3): 'I, II ve III'}
    return [(ad[s], set(s) == dk) for s in secenek]


def sema(cizim, x, y, bolunen, bolen, bolum, kalan):
    """Bölme şeması: sol üst köşe (x, y); genişlik 112, yükseklik 72."""
    cizim.yazi(x + 28, y + 16, bolunen, 15)
    cizim.yazi(x + 84, y + 16, bolen, 15)
    cizim.cizgi(x + 56, y + 2, x + 56, y + 48)
    cizim.cizgi(x + 56, y + 26, x + 112, y + 26)
    cizim.yazi(x + 84, y + 46, bolum, 15)
    cizim.cizgi(x + 6, y + 48, x + 50, y + 48)
    cizim.yazi(x + 28, y + 68, kalan, 15, TURUNCU)


def yay(c, x1, x2, y, h, renk, alt=False):
    yon = 1 if alt else -1
    c.yol(f'M{x1:g} {y:g}Q{(x1 + x2) / 2:g} {y + yon * 2 * h:g} {x2:g} {y:g}', 'none', renk, 1.8)


def cizgi_no(c, x, y):
    c.cizgi(x, y - 5, x, y + 5, '#222', 1.3)


# ================= Bölme algoritması =================
# 1
b0, k0, ic_bolen, ic_bolum, ic_kalan = 8, 5, 6, 4, 3
Bs = ic_bolen * ic_bolum + ic_kalan
As = b0 * Bs + k0
c = Cizim(280, 84)
sema(c, 8, 4, 'A', str(b0), 'B', str(k0))
sema(c, 160, 4, 'B', str(ic_bolen), str(ic_bolum), str(ic_kalan))
dg = tek(A for A in range(1000) if A % b0 == k0 and (A // b0) % ic_bolen == ic_kalan and (A // b0) // ic_bolen == ic_bolum)
T.soru('A ve B doğal sayılardır. Aşağıda iki bölme işlemi verilmiştir.',
       S(b0 * ic_bolen * ic_bolum + k0, b0 * Bs, dg, dg + ic_kalan, b0 * Bs + ic_bolen),
       dogru=dg, sekil=c.svg(), sor='Buna göre A kaçtır?',
       cozum=f'B = {ic_bolen} · {ic_bolum} + {ic_kalan} = {Bs}; A = {b0} · {Bs} + {k0} = {As}.')

# 2
sat = [('I', 53, 8, 6, 5), ('II', 65, 7, 8, 9), ('III', 90, 9, 10, 0)]
dogruk = {i for i, (_, A, B, q, k) in enumerate(sat, 1) if (q, k) == divmod(A, B)}
assert all(A == B * q + k for _, A, B, q, k in sat)
T.soru('Bir öğrencinin yaptığı üç bölme işleminin sonuçları tabloda verilmiştir.',
       onc_sik(dogruk, (1,), (3,), (1, 2), (1, 3), (1, 2, 3)), dogru=True,
       sekil=tablo(['İşlem'] + [s[0] for s in sat], ['Bölünen'] + [s[1] for s in sat], ['Bölen'] + [s[2] for s in sat],
                   ['Bölüm'] + [s[3] for s in sat], ['Kalan'] + [s[4] for s in sat]),
       sor='Bu işlemlerden hangileri kurallara uygun yapılmıştır?',
       cozum='II’de kalan 9, bölen 7’den küçük değildir (bölüm 9, kalan 2 olmalı). I ve III doğrudur.')

# 3
n, qsay, L, Bk, B, K = 7, 7, 67, 9, 9, 4
assert qsay * Bk + K == L
olc = 4.1
x0, y = 12, 52
c = Cizim(300, 80)
c.cizgi(x0, y, x0 + L * olc + 8, y, '#222', 1.4)
for i in range(qsay):
    a1, a2 = x0 + i * B * olc, x0 + (i + 1) * B * olc
    yay(c, a1, a2, y, 16, MAVI)
    c.yazi((a1 + a2) / 2, y - 22, 'B', 13, MAVI)
    cizgi_no(c, a1, y)
a1, a2 = x0 + qsay * B * olc, x0 + L * olc
yay(c, a1, a2, y, 8, TURUNCU)
c.yazi((a1 + a2) / 2, y - 14, str(K), 13, TURUNCU)
cizgi_no(c, a1, y)
cizgi_no(c, a2, y)
c.yazi(x0, y + 22, '0', 12, '#222')
c.yazi(a2, y + 22, str(L), 12, '#222')
dg = tek(b for b in range(K + 1, L) if divmod(L, b) == (qsay, K))
T.soru(f'Sayı doğrusunda 0’dan başlanarak B birimlik {qsay} eş adım, ardından {K} birimlik bir adım atılınca '
       f'{L} sayısına ulaşılıyor.', S(qsay, dg, 10, 11, 12), dogru=dg, sekil=c.svg(), sor='Buna göre B kaçtır?',
       cozum=f'{L} = {qsay} · B + {K} → {qsay}B = {L - K} → B = {dg}.')

# 4
kol, art, ek = 9, 7, 20
f = {(divmod(kol * q + art + ek, kol)[0] - q, (kol * q + art + ek) % kol) for q in range(1, 100)}
fq, fk = tek(f)
T.soru(f'Bir çiftçi yumurtalarını {kol}’lu kolilere yerleştirdiğinde {art} yumurta artıyor. Çiftçi {ek} yumurta '
       f'daha toplayıp tüm yumurtaları yeniden {kol}’lu kolilere yerleştiriyor.<br>'
       'Buna göre dolu koli sayısı ve artan yumurta sayısı için aşağıdakilerden hangisi doğrudur?',
       [(f'{p} koli artar, {"yumurta artmaz" if r == 0 else f"{r} yumurta artar"}.', (p, r) == (fq, fk))
        for p, r in ((2, 2), (2, 7), (3, 0), (3, 2), (20, 7))], dogru=True,
       cozum=f'Artan {art} + {ek} = 27 = 3 · 9 → 3 koli daha dolar, yumurta artmaz.')

# 5
dg = max(15 * k + k for k in range(15) if divmod(15 * k + k, 15) == (k, k))
assert dg == max(A for A in range(10000) if A // 15 == A % 15)
T.soru('Bir kütüphanede kitaplar her rafa 15 kitap gelecek biçimde dizildiğinde, tamamen dolan raf sayısı ile '
       'artan kitap sayısı birbirine eşit oluyor.<br>Buna göre kütüphanede <b>en çok</b> kaç kitap vardır?',
       S(196, 208, 210, 216, dg), dogru=dg,
       cozum='Kitap sayısı 15k + k = 16k ve kalan k ≤ 14 → en çok 16 · 14 = 224.')

# 6
q0, k0, m = 7, 5, 3
c = Cizim(290, 84)
sema(c, 8, 4, 'A', 'B', str(q0), str(k0))
sema(c, 170, 4, f'{m}A', f'{m}B', '?', '?')
kal = tek({(m * (q0 * b + k0)) % (m * b) for b in range(k0 + 1, 300)})
T.soru('A ve B doğal sayılardır. A’nın B’ye bölümünden elde edilen bölüm ve kalan soldaki şemada verilmiştir.',
       S(0, k0, q0, kal, 21), dogru=kal, sekil=c.svg(), sor=f'Buna göre {m}A’nın {m}B’ye bölümünden kalan kaçtır?',
       cozum=f'A = 7B + 5 → 3A = 7 · (3B) + 15. B &gt; 5 olduğundan 15 &lt; 3B’dir; kalan {kal}.')

# 7
q0, k0 = 5, 11
deg = [b for b in range(k0 + 1, 100) if 10 <= q0 * b + k0 <= 99]
T.soru(f'İki basamaklı bir A doğal sayısının B doğal sayısına bölümünden elde edilen bölüm {q0}, kalan {k0}’dir.<br>'
       'Buna göre B kaç farklı değer alabilir?', S(5, len(deg), 7, 17, 18),
       dogru=len({b for A in range(10, 100) for b in range(1, 100) if divmod(A, b) == (q0, k0)}),
       cozum='B &gt; 11 ve 5B + 11 ≤ 99 → B ≤ 17. B = 12, 13, …, 17: 6 değer.')

# 8
u, v, ku, kv = 61, 46, 5, 4
x_ = [x for x in range(1, 100) if u % x == ku and v % x == kv]
T.soru(f'{u} sayısı x doğal sayısına bölündüğünde {ku} kalanını, {v} sayısı x’e bölündüğünde {kv} kalanını '
       'veriyor.<br>Buna göre x’in alabileceği değerlerin toplamı kaçtır?',
       S(7, 14, sum(x_), 23, 35), dogru=sum(x_),
       cozum='x, 56 ve 42’yi böler ve x &gt; 5’tir: x = 7 veya 14 → toplam 21.')

# 9
top, kalan = 100, 4
g_ = [g for g in range(1, top + 1) if top % g == kalan and (top - kalan) // g >= 2]
T.soru(f'{top} öğrenci, her grupta eşit sayıda öğrenci olacak biçimde gruplara ayrıldığında {kalan} öğrenci '
       'açıkta kalıyor. Açıkta kalan öğrenci sayısı grup sayısından azdır ve her grupta en az 2 öğrenci vardır.<br>'
       'Buna göre grup sayısı kaç farklı değer alabilir?', S(4, 5, 6, len(g_), 8), dogru=len(g_),
       cozum='Grup sayısı 96’nın 4’ten büyük bölenidir; her grupta en az 2 öğrenci olduğundan 96 olamaz: 6, 8, 12, 16, 24, 32, 48 → 7 değer.')

# 10
bolen, hedef = 6, 75
g = Graf(-.6, 13.6, -.8, 6.1, 19, 20)
for i in range(14):
    g.nokta(i, i % bolen)
for i in range(1, 14):
    g.cizgi_px(g.X(i), g.Y(0) - 3, g.X(i), g.Y(0) + 3, '#222', 1)
    g.yazi_px(g.X(i), g.Y(0) + 17, str(i), '#222', 11)
for i in range(1, 6):
    g.isaret_y(i)
sv = g.svg().replace('>x</text>', '>n</text>').replace('>y</text>', '>k</text>')
T.soru('n doğal sayısının b sayma sayısına bölümünden kalan k’dir. n = 0, 1, 2, …, 13 için (n, k) noktaları '
       'aşağıda gösterilmiştir.', S(1, hedef % bolen, hedef % 7, 4, 6), dogru=hedef % bolen, sekil=sv,
       sor=f'Buna göre {hedef} sayısının b ile bölümünden kalan kaçtır?',
       cozum=f'Kalanlar 0, 1, …, 5 diye tekrar ettiğinden b = 6’dır. {hedef} = 6 · 12 + 3 → kalan 3.')

# ================= Kalan problemleri =================
# 11
M, ra, rb = 11, 7, 9
ifade = [('A + B', lambda a, b: a + b, 5), ('A · B', lambda a, b: a * b, 8), ('B − A', lambda a, b: b - a, 2),
         ('3A', lambda a, b: 3 * a, 10), ('A²', lambda a, b: a * a, 7)]
yanlis = {ad for ad, fn, iddia in ifade if fn(M * 3 + ra, M * 5 + rb) % M != iddia}
assert len(yanlis) == 1
T.soru(f'A ve B doğal sayılarının {M} ile bölümünden kalanlar sırasıyla {ra} ve {rb}’dur (B &gt; A). '
       'Bir öğrenci bazı ifadelerin 11 ile bölümünden kalanları aşağıdaki gibi yazmıştır.',
       [(ad, ad in yanlis) for ad, _, _ in ifade], dogru=True,
       sekil=tablo(['İfade'] + [i[0] for i in ifade], ['Kalan'] + [i[2] for i in ifade]),
       sor='Buna göre öğrenci hangi ifadenin kalanını <b>yanlış</b> yazmıştır?',
       cozum='A² için kalan 7² = 49 = 4 · 11 + 5 olduğundan 5’tir. Diğerleri doğrudur.')

# 12
dizi = ['d', 'k', 'u', 'u', 'k']
N = 87
c = Cizim(300, 46)
for i in range(10):
    x = 14 + i * 28
    s = dizi[i % 5]
    if s == 'd':
        c.daire(x, 22, 10, DOLGU)
    elif s == 'k':
        c.dik(x - 9, 13, 18, 18)
    else:
        c.cokgen([(x, 11), (x - 11, 31), (x + 11, 31)], '#ffe3c4', TURUNCU)
c.yazi(291, 27, '…', 14)
dg = sum(1 for i in range(N) if dizi[i % 5] == 'u')
T.soru('Aşağıdaki dizide ilk beş şekil, aynı sırayla sürekli tekrar etmektedir.',
       S(dg, dg + 1, dg + 2, 51, 52), dogru=dg, sekil=c.svg(),
       sor=f'Buna göre dizinin ilk {N} şeklinin kaç tanesi üçgendir?',
       cozum='87 = 5 · 17 + 2. Her grupta 2 üçgen: 34. Artan iki şekil daire ve karedir → 34.')

# 13
ara, bas, doz = 7, 8, 20
gunler = ['Pazartesi', 'Salı', 'Çarşamba', 'Perşembe', 'Cuma', 'Cumartesi', 'Pazar']


def an(h):
    return f'{gunler[(h // 24) % 7]} {h % 24:02d}.00'


h = bas + ara * (doz - 1)
T.soru(f'Bir hasta ilacını {ara} saatte bir düzenli olarak almaktadır. İlk dozların zamanı tabloda verilmiştir.',
       [(an(t), an(t) == an(h)) for t in (h - 24, h - 12, h, h + ara, h + 24)], dogru=True,
       sekil=tablo(['Doz', '1.', '2.', '3.', '4.'], ['Gün', 'Pzt', 'Pzt', 'Pzt', 'Salı'],
                   ['Saat'] + [f'{(bas + ara * i) % 24:02d}.00' for i in range(4)]),
       sor=f'Buna göre {doz}. doz ne zaman alınır?',
       cozum='1. dozdan sonra 19 · 7 = 133 saat = 5 gün 13 saat geçer: Pazartesi 08.00 → Cumartesi 21.00.')

# 14
us_ = 50
dg = pow(7, us_, 10)
T.soru(f'{us(7, us_)} sayısının birler basamağındaki rakam kaçtır?', S(1, 3, 5, 7, dg), dogru=dg,
       cozum='7’nin kuvvetlerinde birler basamağı 7, 9, 3, 1 diye tekrar eder. 50 = 4 · 12 + 2 → 9.')

# 15
kal = tek({(8 * (5 * m + 2) + 3) % 40 for m in range(50)})
T.soru('Bir fabrikada çikolatalar 8’erli kutulara konduğunda 3 çikolata artıyor. Dolan kutular 5’erli kolilere '
       'konduğunda ise 2 kutu artıyor.<br>Buna göre toplam çikolata sayısının 40 ile bölümünden kalan kaçtır?',
       S(3, 5, 11, kal, 27), dogru=kal,
       cozum='Kutu sayısı 5m + 2 → çikolata 8(5m + 2) + 3 = 40m + 19 → kalan 19.')

# 16
dg = min(n for n in range(101, 2000) if (n % 4, n % 5, n % 6) == (3, 4, 5))
T.soru('Bir tören alanındaki öğrenciler 4’erli sıralandığında 3, 5’erli sıralandığında 4, 6’şarlı '
       'sıralandığında 5 öğrenci artıyor.<br>Öğrenci sayısı 100’den fazla olduğuna göre <b>en az</b> kaçtır?',
       S(101, dg, 121, 179, 181), dogru=dg,
       cozum='n + 1 sayısı 4, 5 ve 6’ya bölünür, yani 60’ın katıdır: n = 119.')

# 17
sol, y, olc = 10, 44, 15.5
X = lambda v: sol + v * olc
c = Cizim(300, 92)
c.cizgi(sol - 4, y, X(18) + 6, y, '#222', 1.4)
for i in range(19):
    cizgi_no(c, X(i), y)
for a in (3, 7, 11):
    yay(c, X(a), X(a + 4), y - 5, 14, MAVI)
for a in (5, 11):
    yay(c, X(a), X(a + 6), y + 5, 16, TURUNCU, alt=True)
for v in (3,):
    c.yazi(X(v), y + 19, str(v), 11, '#222')
for v in (5,):
    c.yazi(X(v), y + 20, str(v), 11, '#222')
c.yazi(X(9), 10, '4’er', 12, MAVI)
c.yazi(X(14), 88, '6’şar', 12, TURUNCU)
ortak = [n for n in range(100) if n >= 3 and (n - 3) % 4 == 0 and n >= 5 and (n - 5) % 6 == 0]
T.soru('Sayı doğrusunda bir mavi işaret 3’ten başlayıp 4’er, bir turuncu işaret 5’ten başlayıp 6’şar birim '
       'ilerlemektedir.', S(len(ortak), 9, 10, 15, 16), dogru=len(ortak), sekil=c.svg(),
       sor='İki işaret de aynı kurala göre devam ederse <b>100’den küçük</b> kaç sayıya ikisi de uğrar?',
       cozum='Ortak sayılar 11, 23, 35, …, 95 (12’şer artar): (95 − 11) : 12 + 1 = 8.')

# 18
ler = [a for a in range(1200) if a % 12 == 7]
dk = {i for i, ok in enumerate((all(a % 4 == 3 for a in ler), all(a % 6 == 1 for a in ler),
                                all(a % 8 == 7 for a in ler)), 1) if ok}
T.soru('a doğal sayısının 12 ile bölümünden kalan 7’dir.' +
       onculler('a’nın 4 ile bölümünden kalan 3’tür.', 'a’nın 6 ile bölümünden kalan 1’dir.',
                'a’nın 8 ile bölümünden kalan 7’dir.') + 'ifadelerinden hangileri <b>her zaman</b> doğrudur?',
       onc_sik(dk, (1,), (2,), (1, 2), (2, 3), (1, 2, 3)), dogru=True,
       cozum='4 ve 6, 12’yi böler: 7’nin kalanları 3 ve 1’dir. III yanlıştır (a = 19 için kalan 3).')

# 19
assert [pow(3, i, 5) for i in range(1, 5)] == [3, 4, 2, 1]
gercek = pow(3, 43, 5)
adim_dogru = [True, True, divmod(43, 4) == (10, 3), pow(3, 10, 5) == gercek]
ilk = adim_dogru.index(False) + 1
T.soru(f'Bir öğrenci {us(3, 43)} sayısının 5 ile bölümünden kalanı aşağıdaki adımlarla bulmaya çalışmıştır.'
       + onculler(f'3¹, 3², 3³, 3⁴ sayılarının 5 ile bölümünden kalanlar 3, 4, 2, 1’dir.',
                  'Kalanlar 4’lü gruplar hâlinde tekrar eder.', '43 = 4 · 10 + 3 olur.',
                  f'Bölüm 10 olduğundan aranan kalan, {us(3, 10)} sayısının 5 ile bölümünden kalana eşittir.')
       + 'Buna göre ilk hata hangi adımda yapılmıştır?',
       [('I', ilk == 1), ('II', ilk == 2), ('III', ilk == 3), ('IV', ilk == 4), ('Hata yoktur.', False)],
       dogru=True, cozum='Döngüde bölüm değil kalan (3) kullanılır: aranan, 3³’ün kalanı olan 2’dir.')

# 20
kal = tek({(6 * k + 4) ** 2 % 12 for k in range(200)})
T.soru('Kare biçimindeki bir bahçenin kenar uzunluğu metre cinsinden bir doğal sayıdır ve bu sayının 6 ile '
       'bölümünden kalan 4’tür.<br>Buna göre bahçenin metrekare cinsinden alanının 12 ile bölümünden kalan kaçtır?',
       S(1, kal, 6, 8, 10), dogru=kal,
       cozum='Alan = (6k + 4)² = 36k² + 48k + 16 → 16’nın 12 ile bölümünden kalan 4.')

# ================= Bölünebilme kuralları =================
# 21
sol_, orta, sag, dis = [51, 141], [132, 174], [92, 128], [86]
c = Cizim(300, 204)
c.dik(4, 4, 292, 196, '#fff', GRI, 1.2, 8)
c.daire(112, 112, 74, 'none', MAVI, 2)
c.daire(188, 112, 74, 'none', TURUNCU, 2)
c.yazi(80, 24, '3’e bölünenler', 12, MAVI)
c.yazi(220, 24, '4’e bölünenler', 12, TURUNCU)
for xs, ss in ((73, sol_), (150, orta), (227, sag)):
    for i, s in enumerate(ss):
        c.yazi(xs, 100 + i * 36, str(s))
c.yazi(30, 188, str(dis[0]))
yerler = [(s, (True, False)) for s in sol_] + [(s, (True, True)) for s in orta] + \
         [(s, (False, True)) for s in sag] + [(s, (False, False)) for s in dis]
hatali = tek(s for s, b in yerler if (s % 3 == 0, s % 4 == 0) != b)
T.soru('Aşağıdaki şemada bazı sayılar, 3’e ve 4’e tam bölünme durumlarına göre yerleştirilmiştir.',
       S(51, 86, 128, 132, hatali), dogru=hatali, sekil=c.svg(),
       sor='Buna göre hangi sayı <b>yanlış</b> bölgeye yazılmıştır?',
       cozum='174 sayısı 3’e bölünür ama 4’e bölünmez (son iki basamağı 74, 4’ün katı değil); ortak bölgede olamaz.')

# 22
dg = max(int(f'3{a}8{b}') for a in range(10) for b in range(10) if int(f'3{a}8{b}') % 11 == 0)
T.soru('Dört basamaklı 3a8b sayısı 11’e tam bölünmektedir.<br>Buna göre bu sayı <b>en çok</b> kaç olabilir?',
       S(3080, 3893, 3971, dg, 3990), dogru=dg,
       cozum='(b + a) − (8 + 3) = a + b − 11, 11’in katıdır. a = 9 için b = 2 → 3982.')

# 23
dg = max(a + b for a in range(10) for b in range(10) if int(f'4{a}7{b}') % 6 == 0)
T.soru('Dört basamaklı 4a7b sayısı 6’ya tam bölünmektedir.<br>Buna göre a + b toplamı <b>en çok</b> kaçtır?',
       S(dg, 17, 18, 19, 20), dogru=dg,
       cozum='b çift ve 11 + a + b, 3’ün katıdır. En büyük değer a + b = 16 (a = 8, b = 8).')

# 24
xs_ = {x for x in range(10) for y in range(10) if int(f'7{x}48{y}') % 5 == 3 and int(f'7{x}48{y}') % 9 == 4}
T.soru('Beş basamaklı 7x48y sayısının 5 ile bölümünden kalan 3, 9 ile bölümünden kalan 4’tür.<br>'
       'Buna göre x’in alabileceği değerlerin toplamı kaçtır?',
       S(4, 9, 10, 12, sum(xs_)), dogru=sum(xs_),
       cozum='y = 3 veya 8. Rakamlar toplamının 9’a kalanı 4 olmalı: y = 3 → x = 0, 9; y = 8 → x = 4. Toplam 13.')

# 25
kart = [0, 2, 4, 5, 7]
sayi = [100 * a + 10 * b + d for a, b, d in permutations(kart, 3) if a and (100 * a + 10 * b + d) % 15 == 0]
c = Cizim(260, 52)
for i, v in enumerate(kart):
    c.dik(12 + i * 49, 4, 38, 44, ACIK, MAVI, 1.8, 6)
    c.yazi(31 + i * 49, 33, str(v), 20)
T.soru('Aşağıdaki kartların üçü yan yana dizilerek üç basamaklı sayılar oluşturuluyor.',
       S(len(sayi) - 1, len(sayi), len(sayi) + 2, len(sayi) + 4, len(sayi) + 6), dogru=len(sayi), sekil=c.svg(),
       sor='Buna göre oluşturulabilecek sayılardan kaç tanesi 15’e tam bölünür?',
       cozum='Son rakam 0 veya 5, rakamlar toplamı 3’ün katı: ' + ', '.join(map(str, sorted(sayi))) + f' → {len(sayi)} sayı.')

# 26
N_ = int('2026' * 5)
T.soru('2026 sayısı yan yana beş kez yazılarak 20 basamaklı<div class="mb">20262026202620262026</div>'
       'sayısı elde ediliyor.<br>Buna göre bu sayının 9 ile bölümünden kalan kaçtır?',
       S(1, 2, N_ % 9, 6, 8), dogru=N_ % 9,
       cozum='Rakamlar toplamı 5 · 10 = 50 = 9 · 5 + 5 → kalan 5.')

# 27
R = range(1, 3001)
dk = {i for i, ok in enumerate((all(n % 18 == 0 for n in R if n % 2 == 0 and n % 9 == 0),
                                all(n % 18 == 0 for n in R if n % 3 == 0 and n % 6 == 0),
                                all(n % 3 == 0 for n in R if sum(map(int, str(n))) % 9 == 0)), 1) if ok}
T.soru('Doğal sayılarla ilgili,' +
       onculler('2’ye ve 9’a tam bölünen her sayı 18’e tam bölünür.',
                '3’e ve 6’ya tam bölünen her sayı 18’e tam bölünür.',
                'Rakamları toplamı 9’un katı olan her sayı 3’e tam bölünür.')
       + 'ifadelerinden hangileri doğrudur?',
       onc_sik(dk, (1,), (3,), (1, 2), (1, 3), (1, 2, 3)), dogru=True,
       cozum='II yanlıştır: 12, 3’e ve 6’ya bölünür ama 18’e bölünmez (3 ve 6 aralarında asal değil).')

# 28
carp = [n * (n + 1) * (n + 2) for n in range(1, 500)]
T.soru('Ardışık üç sayma sayısının çarpımı aşağıdakilerden hangisine <b>her zaman</b> tam bölünür?',
       [(str(m), all(v % m == 0 for v in carp)) for m in (4, 5, 6, 9, 12)], dogru=True,
       cozum='Sayılardan en az biri çift, biri 3’ün katıdır → çarpım 6’ya bölünür (örnek: 1 · 2 · 3 = 6).')

# 29
c = Cizim(300, 190)


def kutucuk(x, y, w, m, dolgu=ACIK, renk=MAVI):
    c.dik(x, y, w, 28, dolgu, renk, 1.6, 6)
    c.yazi(x + w / 2, y + 19, m, 12)


def ok_(x1, y1, x2, y2):
    c.cizgi(x1, y1, x2, y2)
    if x1 == x2:
        c.cokgen([(x2, y2), (x2 - 4, y2 - 7), (x2 + 4, y2 - 7)], LACIVERT)
    else:
        c.cokgen([(x2, y2), (x2 - 7, y2 - 4), (x2 - 7, y2 + 4)], LACIVERT)


kutucuk(50, 4, 110, 'N sayısı', '#fff')
ok_(105, 32, 105, 54)
kutucuk(35, 54, 140, '4’e bölünür mü?')
ok_(175, 68, 248, 68)
c.yazi(207, 60, 'Hayır', 11)
kutucuk(248, 54, 40, 'K', '#fff', TURUNCU)
ok_(105, 82, 105, 110)
c.yazi(130, 100, 'Evet', 11)
kutucuk(35, 110, 140, '9’a bölünür mü?')
ok_(175, 124, 248, 124)
c.yazi(207, 116, 'Hayır', 11)
kutucuk(248, 110, 40, 'L', '#fff', TURUNCU)
ok_(105, 138, 105, 160)
c.yazi(130, 154, 'Evet', 11)
kutucuk(85, 160, 40, 'M', '#fff', TURUNCU)
dg = sum(1 for n in range(10, 100) if n % 4 == 0 and n % 9 != 0)
T.soru('Aşağıdaki akış şemasına göre her N doğal sayısı K, L veya M kutusuna ulaşmaktadır.',
       S(dg, 22, 24, 68, 70), dogru=dg, sekil=c.svg(), sor='Buna göre iki basamaklı kaç doğal sayı L kutusuna ulaşır?',
       cozum='İki basamaklı 4’ün katları 22 tanedir; 36 ve 72 M’ye gider → 22 − 2 = 20.')

# 30
en = min(n for n in range(1000, 10000) if n % 12 == 0 and len(set(str(n))) == 4)
rt = sum(map(int, str(en)))
T.soru('Rakamları birbirinden farklı, dört basamaklı ve 12’ye tam bölünen <b>en küçük</b> doğal sayının '
       'rakamları toplamı kaçtır?', S(rt, 9, 12, 15, 18), dogru=rt,
       cozum=f'3 ve 4’e bölünmelidir. 1023’ten itibaren koşulu sağlayan ilk sayı {en}’dir → toplam {rt}.')

print(T.anahtar(), {h: T.anahtar().count(h) for h in 'ABCDE'})
T.yaz(D)
