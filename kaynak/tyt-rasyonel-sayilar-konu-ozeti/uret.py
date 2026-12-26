"""TYT Rasyonel Sayılar konu özeti (yeni düzen: sayfa başına bir konu). Kullanım: python3 uret.py -> konu-ozeti.html"""
import os, sys, itertools
from fractions import Fraction as F
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.dont_write_bytecode = True
from ayt_ozet import *

PID = 'tyt-rasyonel-sayilar-konu-ozeti'
k = kesir
MZ = '#c9d3fb'   # açık mavi dolgu
TZ = '#ffd9b0'   # açık turuncu dolgu


# ---------- SVG yardımcıları ----------
def svg(w, h, *g):
    return f'<svg class="graf" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{"".join(g)}</svg>'


def yazi(x, y, m, renk=LACIVERT, boy=14, hiza='middle'):
    return (f'<text x="{x:g}" y="{y:g}" text-anchor="{hiza}" font-family="DejaVu Sans" font-size="{boy}" '
            f'font-weight="700" fill="{renk}">{m}</text>')


def sk(x, y, a, b, renk=LACIVERT, boy=13, eksi=False):
    """Dikey kesir; (x, y) kesir çizgisinin ortası."""
    w = max(len(str(a)), len(str(b))) * boy * .66 + 4
    s = (yazi(x, y - 4, a, renk, boy) + cizgi(x - w / 2, y, x + w / 2, y, renk, 1.4)
         + yazi(x, y + boy + 1, b, renk, boy))
    if eksi:
        s += yazi(x - w / 2 - 7, y + 4.5, '−', renk, boy)
    return s


def cizgi(a, b, c, d, renk='#222', k_=1.2):
    return f'<line x1="{a:g}" y1="{b:g}" x2="{c:g}" y2="{d:g}" stroke="{renk}" stroke-width="{k_}"/>'


def dik(x, y, w, h, dolgu='#fff', renk=LACIVERT, kal=1.3, rx=0):
    return f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{rx}" fill="{dolgu}" stroke="{renk}" stroke-width="{kal}"/>'


def nokta(x, y, renk=MAVI):
    return f'<circle cx="{x:g}" cy="{y:g}" r="4.5" fill="{renk}"/>'


def serit_(x, y, w, h, n, dolu, renk=MZ):
    return ''.join(dik(x + i * w / n, y, w / n, h, renk if i < dolu else '#fff') for i in range(n))



# ===== yeni düzen: sayfa başına bir konu (kaynak/DEVIR-OZET-YENILEME.md) =====
import sys, itertools
from fractions import Fraction as Q
sys.path.insert(0, os.path.join(D, '..', 'ortak')); sys.dont_write_bytecode = True
import ayt_ozet as A
import ozet_yeni as YN
RENK = {'#0f5c3a': '#0b1a7a', '#1b8a5a': '#1e3fd8', '#8fd0ae': '#aebcf5', '#edf8f2': '#eef1ff', '#d4efe1': '#dfe5ff',
        '#cdebdc': '#dfe5ff', '#cfd8d3': '#d5d9ea', '#9cc7b3': '#a9b5e8', '#12894f': '#1e3fd8'}
def boya(s):
    for a, b in RENK.items():
        s = s.replace(a, b)
    return s.replace('<b style="color:#1e3fd8">✓', '<b style="color:#12894f">✓')
KUTU = {}
def ornek(no, soru, cozum, cevap):
    return (f'<div class="h"><b class="et">Örnek {no}</b><p>{soru}</p><div class="y">'
            + ''.join(f'<div>{c}</div>' for c in cozum) + f'<div class="cv">{cevap}</div></div></div>')
def hata(durum, yanlis, dogru):
    return (durum, yanlis, dogru)
def _kaydet(no, ad, kural, ust, o1, o2, h):
    KUTU[no] = (ad, kural, ust, o1, o2, h)
    return ''

RENK.clear()
def kutu(no, ad, kural, ust, o1, o2, h):
    return _kaydet(no, ad, kural, ust, o1, o2, h)
# ================= 1. Sadeleştirme ve genişletme =================
g = []
for i, (n, d) in enumerate(((2, 3), (4, 6), (8, 12))):
    y = 2 + i * 22
    g.append(serit_(20, y, 480, 18, d, n))
    g.append(yazi(540, y + 14, f'{n}/{d}', boy=13))
assert F(2, 3) == F(4, 6) == F(8, 12)
S1 = svg(580, 66, *g)

c1 = {a for a in range(1, 300) for b in range(1, 300) if F(a, b) == F(4, 7) and a + b == 55}
assert c1 == {20}
c2 = [x for x in range(-100, 101) if (7 % (2 * x - 1)) == 0]
assert sorted(c2) == [-3, 0, 1, 4]
assert F(2 + 3, 2 + 5) == F(5, 7) != F(3, 5)
SIKI = '<style>.sayfa:first-child .ust-k{padding:2px 10px;gap:2px}.sayfa:first-child .h p{margin-bottom:1px}.sayfa:first-child .formul{padding:2px 14px}</style>'
B1 = kutu(1, 'Sadeleştirme ve Genişletme',
    'Pay ile paydayı sıfırdan farklı aynı sayıyla çarpmak ya da bölmek değeri değiştirmez.',
    SIKI + S1 + formul(f"<span>{k('a', 'b')} = {k('a · k', 'b · k')} = {k('a : m', 'b : m')}</span>", "<span>b, k, m ≠ 0</span>",
                      "<span>0 : b = 0</span>"),
    ornek(1, f"<span>{k('a', 'b')} = {k(4, 7)} ve a + b = 55 ise a? (a, b ∈ Z⁺)</span>",
          ['a = 4k, b = 7k; 11k = 55', 'k = 5'], 'a = 20'),
    ornek(2, f"<span>{k(7, '2x − 1')} ifadesini tam sayı yapan kaç x tam sayısı vardır?</span>",
          ['2x − 1 = −7, −1, 1, 7', 'x = −3, 0, 1, 4'], '4 tane'),
    hata(f"<span>{k('2 + 3', '2 + 5')} ifadesi</span>", f"<span>2’ler gider: {k(3, 5)}</span>",
         f"<span>Toplam: {k(5, 7)}</span>"))

# ================= 2. Sayı doğrusu ve kesir türleri =================
X = lambda v: 320 + v * 140
g = [cizgi(20, 52, 620, 52, k_=1.5), '<path d="M628 52l-9-4v8zM12 52l9-4v8z" fill="#222"/>']
for i in range(-8, 9):
    buyuk = i % 4 == 0
    g.append(cizgi(X(i / 4), 52 - (9 if buyuk else 5), X(i / 4), 52 + (9 if buyuk else 5), k_=1.6 if buyuk else 1))
for v in (-2, -1, 0, 1, 2):
    g.append(yazi(X(v), 76, str(v).replace('-', '−')))
g += [nokta(X(-5 / 4), 52, TURUNCU), sk(X(-5 / 4), 20, 5, 4, TURUNCU, eksi=True),
      nokta(X(3 / 4), 52), sk(X(3 / 4), 20, 3, 4, MAVI),
      nokta(X(7 / 4), 52), sk(X(7 / 4), 20, 7, 4, MAVI)]
S2 = svg(640, 80, *g)

assert [a for a in range(-20, 20) if a < F(-17, 5) < a + 1] == [-4]
c = [x for x in range(1, 200) if abs(x + 2) < 9 and 11 >= x + 7]
assert c == [1, 2, 3, 4]
B2 = kutu(2, 'Sayı Doğrusu ve Kesir Türleri',
    'İki ardışık tam sayının arası n eşit parçaya bölünürse her parça 1/n olur.',
    S2 + formul(f"<span>Basit: |a| &lt; |b|</span>", "<span>Bileşik: |a| ≥ |b| &gt; 0</span>",
                f"<span>A {k('b', 'c')} = {k('A · c + b', 'c')} (A, b, c &gt; 0)</span>"),
    ornek(1, f"<span>a &lt; −{k(17, 5)} &lt; a + 1 ise a tam sayısı kaçtır?</span>",
          [f"<span>−{k(17, 5)} = −3 {k(2, 5)}</span>", f"<span>−4 &lt; −3 {k(2, 5)} &lt; −3</span>"], 'a = −4'),
    ornek(2, f"<span>x pozitif tam sayı; {k('x + 2', 9)} basit, {k(11, 'x + 7')} bileşik kesir ise x kaç farklı değer alır?</span>",
          ['x + 2 &lt; 9 ve x + 7 ≤ 11', 'x = 1, 2, 3, 4'], '4 değer'),
    hata(f"<span>−2 {k(1, 3)} sayısı</span>", f"<span>−2 + {k(1, 3)}</span>", f"<span>−2 − {k(1, 3)}</span>"))

# ================= 3. Sıralama =================
g = []
for i, d in enumerate((4, 5, 7)):
    y = 6 + i * 36
    g.append(sk(30, y + 13, 3, d))
    g.append(dik(58, y, 560, 26))
    g.append(dik(58, y, 560 * 3 / d, 26, MZ))
    g += [cizgi(58 + j * 560 / d, y, 58 + j * 560 / d, y + 26, LACIVERT, 1) for j in range(1, d)]
X = lambda v: 320 + v * 290
g.append(cizgi(20, 165, 620, 165, k_=1.5))
for v, ad in ((-1, '−1'), (0, '0'), (1, '1')):
    g += [cizgi(X(v), 157, X(v), 173, k_=1.6), yazi(X(v), 193, ad)]
for d in (4, 5, 7):
    for s in (1, -1):
        v = s * 3 / d
        g += [nokta(X(v), 165, MAVI if s > 0 else TURUNCU), sk(X(v), 136, 3, d, MAVI if s > 0 else TURUNCU, eksi=s < 0)]
assert F(3, 4) > F(3, 5) > F(3, 7) and -F(3, 4) < -F(3, 5) < -F(3, 7)
S3 = svg(640, 200, *g)

assert -F(3, 5) < -F(4, 7) < -F(6, 11)
c = [x for x in range(1, 500) if F(2, 5) < F(6, x) < F(3, 4)]
assert c == list(range(9, 15))
B3 = kutu(3, 'Kesirlerde Sıralama',
    'Pozitif kesirlerde paylar eşitse paydası küçük olan büyüktür; negatiflerde sıra tersine döner.',
    S3,
    ornek(1, f"<span>−{k(3, 5)}, −{k(4, 7)}, −{k(6, 11)} sayılarını küçükten büyüğe sırala.</span>",
          [f"<span>Payları 12 yap: −{k(12, 20)}, −{k(12, 21)}, −{k(12, 22)}</span>"],
          f"<span>−{k(3, 5)} &lt; −{k(4, 7)} &lt; −{k(6, 11)}</span>"),
    ornek(2, f"<span>x pozitif tam sayı ve {k(2, 5)} &lt; {k(6, 'x')} &lt; {k(3, 4)} ise x kaç farklı değer alır?</span>",
          [f"<span>{k(6, 15)} &lt; {k(6, 'x')} &lt; {k(6, 8)}, yani 8 &lt; x &lt; 15</span>"], '9, …, 14: 6 değer'),
    hata(f"<span>−{k(1, 5)} ile −{k(1, 7)}</span>", f"<span>−{k(1, 5)} büyük</span>", f"<span>−{k(1, 7)} büyük</span>"))

# ================= 4. Toplama ve çıkarma =================
g = [serit_(20, 26, 180, 40, 4, 1), serit_(230, 26, 180, 40, 3, 1, TZ),
     yazi(215, 52, '+', boy=20), yazi(425, 52, '=', boy=20),
     ''.join(dik(440 + i * 15, 26, 15, 40, MZ if i < 3 else TZ if i < 7 else '#fff') for i in range(12)),
     sk(110, 92, 1, 4, MAVI, 15), sk(320, 92, 1, 3, TURUNCU, 15), sk(530, 92, 7, 12, LACIVERT, 15),
     yazi(530, 15, '12 eş parça', GRI, 12)]
assert F(1, 4) + F(1, 3) == F(7, 12)
S4 = svg(640, 112, *g)

assert F(5, 6) - F(3, 8) + F(1, 4) == F(17, 24)
x = F(11, 24); assert x - F(2, 3) == F(1, 4) - x
assert F(2, 3) - (F(1, 4) - F(1, 6)) == F(2, 3) - F(1, 4) + F(1, 6)
B4 = kutu(4, 'Toplama ve Çıkarma',
    'Paydaları eşitle (en küçüğü EKOK), sonra yalnız payları topla ya da çıkar.',
    S4 + formul(f"<span>{k('a', 'c')} ∓ {k('b', 'c')} = {k('a ∓ b', 'c')}</span>",
                f"<span>{k('a', 'b')} ∓ {k('c', 'd')} = {k('a·d ∓ b·c', 'b·d')}</span>")
    + '<div style="font-weight:700">b, c, d ≠ 0</div>',
    ornek(1, f"<span>{k(5, 6)} − {k(3, 8)} + {k(1, 4)} kaçtır?</span>",
          [f"<span>{k(20, 24)} − {k(9, 24)} + {k(6, 24)}</span>"], f"<span>{k(17, 24)}</span>"),
    ornek(2, f"<span>x − {k(2, 3)} = {k(1, 4)} − x ise x kaçtır?</span>",
          [f"<span>2x = {k(1, 4)} + {k(2, 3)} = {k(11, 12)}</span>"], f"<span>x = {k(11, 24)}</span>"),
    hata(f"<span>{k(2, 3)} − ({k(1, 4)} − {k(1, 6)})</span>", f"<span>{k(2, 3)} − {k(1, 4)} − {k(1, 6)}</span>",
         f"<span>{k(2, 3)} − {k(1, 4)} + {k(1, 6)}</span>"))

# ================= 5. Çarpma ve bölme =================
x0, y0, w, h = 190, 6, 75, 32
g = []
for i in range(5):
    for j in range(3):
        renk = '#8fa2f0' if i < 4 and j < 2 else MZ if i < 4 else TZ if j < 2 else '#fff'
        g.append(dik(x0 + i * w, y0 + j * h, w, h, renk))
g += [cizgi(x0, 110, x0 + 4 * w, 110, MAVI, 2), cizgi(x0, 105, x0, 115, MAVI, 2), cizgi(x0 + 4 * w, 105, x0 + 4 * w, 115, MAVI, 2),
      sk(x0 + 2 * w, 130, 4, 5, MAVI, 15),
      cizgi(176, y0, 176, y0 + 2 * h, TURUNCU, 2), cizgi(171, y0, 181, y0, TURUNCU, 2), cizgi(171, y0 + 2 * h, 181, y0 + 2 * h, TURUNCU, 2),
      sk(150, y0 + h, 2, 3, TURUNCU, 15)]
assert F(2, 3) * F(4, 5) == F(8, 15) and 2 * 4 == 8
S5 = svg(640, 148, *g)

assert F(5, 4) * F(2, 15) / F(5, 9) == F(3, 10)
assert [n for n in range(1, 1000) if n * F(3, 5) * F(2, 7) == 12] == [70]
assert 3 * F(2, 7) == F(6, 7)
B5 = kutu(5, 'Çarpma ve Bölme',
    'Çarpmada pay payla, payda paydayla çarpılır; bölmede bölen ters çevrilip çarpılır.',
    S5 + formul(f"<span>{k('a', 'b')} · {k('c', 'd')} = {k('a·c', 'b·d')}</span>",
                f"<span>{k('a', 'b')} : {k('c', 'd')} = {k('a', 'b')} · {k('d', 'c')}</span>")
    + '<div style="font-weight:700">b, d ≠ 0; bölmede c ≠ 0</div>',
    ornek(1, f"<span>(1 {k(1, 4)} · {k(2, 15)}) : {k(5, 9)} kaçtır?</span>",
          [f"<span>{k(5, 4)} · {k(2, 15)} = {k(1, 6)}</span>", f"<span>{k(1, 6)} · {k(9, 5)}</span>"], f"<span>{k(3, 10)}</span>"),
    ornek(2, f"<span>Bir sayının {k(3, 5)}’inin {k(2, 7)}’si 12 ise bu sayı kaçtır?</span>",
          [f"<span>x · {k(3, 5)} · {k(2, 7)} = 12</span>", f"<span>x · {k(6, 35)} = 12</span>"], '70'),
    hata(f"<span>3 · {k(2, 7)}</span>", f"<span>{k(6, 21)}</span>", f"<span>{k(6, 7)}</span>"))

# ================= 6. Merdivenli kesirler =================
def kart(x, ust, ic, renk=MZ):
    return dik(x, 22, 160, 76, renk, rx=10) + yazi(x + 80, 14, ust, GRI, 12) + ic


g = [kart(15, '1. en içteki işlem', yazi(62, 66, '1 −') + sk(103, 61, 2, 5) + yazi(122, 66, '=', hiza='start') + sk(151, 61, 3, 5)),
     kart(240, '2. ters çevirip çarp', yazi(272, 66, '2 :') + sk(308, 61, 3, 5) + yazi(337, 66, '=') + sk(368, 61, 10, 3)),
     kart(465, '3. en dışı bitir', sk(495, 61, 10, 3) + yazi(530, 66, '− 3') + yazi(565, 66, '=') + sk(596, 61, 1, 3), TZ),
     '<path d="M182 60h44M407 60h44" stroke="#1e3fd8" stroke-width="3"/><path d="M234 60l-10-6v12zM459 60l-10-6v12z" fill="#1e3fd8"/>']
assert 1 - F(2, 5) == F(3, 5) and 2 / F(3, 5) == F(10, 3) and F(10, 3) - 3 == F(1, 3)
S6 = svg(640, 104, *g)

assert 3 - 2 / (1 + F(1, 3)) == F(3, 2)
assert F(4) / F(2, 3) - F(4, 2) / 3 == F(16, 3)
assert F(2, 3) / 4 == F(1, 6) != 2 / F(3, 4)
B6 = kutu(6, 'Merdivenli Kesirler',
    'Ana kesir çizgisini belirle; en içteki işlemden başlayıp dışarı doğru ilerle.',
    f'<div style="font-weight:700;font-size:15px"><span>Örnek akış: {k(2, "1 − " + k(2, 5))} − 3 &nbsp;(hiçbir adımda payda 0 olamaz)</span></div>' + S6,
    ornek(1, f"<span>3 − {k(2, '1 + ' + k(1, 3))} kaçtır?</span>",
          [f"<span>2 : {k(4, 3)} = {k(3, 2)}</span>", f"<span>3 − {k(3, 2)}</span>"], f"<span>{k(3, 2)}</span>"),
    ornek(2, f"<span>{k('&nbsp;&nbsp;4&nbsp;&nbsp;', k(2, 3))} − {k(k(4, 2), '&nbsp;&nbsp;3&nbsp;&nbsp;')} kaçtır?</span>",
          [f"<span>4 · {k(3, 2)} = 6 ve 2 : 3 = {k(2, 3)}</span>", f"<span>6 − {k(2, 3)}</span>"], f"<span>{k(16, 3)}</span>"),
    hata(f"<span>{k(2, 3)} : 4</span>", f"<span>{k('2 · 4', 3)}</span>", f"<span>{k(2, '3 · 4')}</span>"))

# ================= 7. Kesir problemleri =================
g = [serit_(100, 4, 520, 30, 5, 2), yazi(50, 24, 'bütün', LACIVERT, 13),
     sk(204, 56, 2, 5, MAVI), yazi(250, 60, 'giden', MAVI, 13),
     sk(464, 56, 3, 5, GRI), yazi(512, 60, 'kalan', GRI, 13),
     ''.join(dik(308 + i * 104, 86, 104, 30, TZ if i == 0 else '#fff') for i in range(3)),
     '<path d="M308 34V86M620 34V86" stroke="#7a81a8" stroke-width="1" stroke-dasharray="4 3" fill="none"/>',
     sk(360, 138, 1, 3, TURUNCU), yazi(240, 142, 'kalanın', TURUNCU, 13),
     sk(516, 138, 2, 5), yazi(584, 142, 'son kalan', LACIVERT, 13)]
assert F(3, 5) * F(1, 3) == F(1, 5) and F(3, 5) * F(2, 3) == F(2, 5)
S7 = svg(640, 156, *g)

c = [(bos, bal) for bos in range(1, 900) for bal in [900 - bos] if bos + bal * F(3, 5) == 660]
assert c == [(300, 600)]
assert 128 * F(3, 4) ** 3 == 54
assert 1 - F(1, 3) - F(1, 4) != F(2, 3) * F(3, 4)
B7 = kutu(7, 'Kesir Problemleri',
    '“Kalanın” denirse kesri bütünden değil, o anda kalandan al.',
    S7 + formul(f"<span>Parça = bütün · {k('a', 'b')}</span>", f"<span>Bütün = parça : {k('a', 'b')}</span>", "<span>a, b ≠ 0</span>"),
    ornek(1, f"<span>Bal dolu kavanoz 900 g’dır. Balın {k(2, 5)}’i yenince 660 g oluyor. Boş kavanoz kaç g’dır?</span>",
          [f"<span>Balın {k(2, 5)}’i 240 g, tümü 600 g</span>", '900 − 600'], '300 g'),
    ornek(2, f"<span>Bir top her seferinde düştüğü yüksekliğin {k(3, 4)}’ü kadar sıçrıyor. 3. sıçrayışta 54 cm yükseliyorsa ilk kaç cm’den bırakılmıştır?</span>",
          [f"<span>h · {k(3, 4)} · {k(3, 4)} · {k(3, 4)} = 54</span>", f"<span>h · {k(27, 64)} = 54</span>"], '128 cm'),
    hata(f"<span>{k(1, 3)}’i, sonra kalanın {k(1, 4)}’ü gidiyor. Kalan?</span>",
         f"<span>1 − {k(1, 3)} − {k(1, 4)}</span>", f"<span>{k(2, 3)} · {k(3, 4)}</span>"))

# ================= 8. Ondalık sayılar =================
g = []
for i, (ad, r, d) in enumerate((('onlar', '4', 10), ('birler', '7', 1), ('onda', '3', F(1, 10)), ('yüzde', '5', F(1, 100)), ('binde', '8', F(1, 1000)))):
    x = 90 + i * 92 + (20 if i > 1 else 0)
    g += [dik(x, 4, 92, 30, TZ if i > 1 else MZ), yazi(x + 46, 24, ad, boy=13), dik(x, 34, 92, 44), yazi(x + 46, 65, r, boy=24)]
g.append(yazi(284, 66, ',', KIRMIZI, 30))
assert 40 + 7 + 3 * F(1, 10) + 5 * F(1, 100) + 8 * F(1, 1000) == F(47358, 1000)
S8 = svg(640, 84, *g)

assert F(36, 100) / F(9, 10) + F(7, 100) / F(35, 100) == F(3, 5)
assert F(8, 1000) * 250 == 2
assert F(2, 10) * F(3, 10) == F(6, 100)
B8 = kutu(8, 'Ondalık Sayılar',
    'Çarpmada ondalık basamak sayıları toplanır; bölmede iki virgül eşit miktarda sağa kayar.',
    S8 + formul(f"<span>47,358 = {k('47 358', '1000')}</span>")
    + formul('<span>2,4 · 0,03 = 0,072</span>', '<span>2,4 : 0,03 = 240 : 3 = 80</span>'),
    ornek(1, f"<span>{k('0,36', '0,9')} + {k('0,07', '0,35')} kaçtır?</span>",
          [f"<span>{k(36, 90)} + {k(7, 35)} = 0,4 + 0,2</span>"], '0,6'),
    ornek(2, '0,008 · x = 2 ise x kaçtır?',
          [f"<span>x = {k('2', '0,008')} = {k('2000', '8')}</span>"], '250'),
    hata('0,2 · 0,3', '0,6', '0,06'))

# ================= 9. Devirli ondalık =================
def dev(a):
    return f'<span style="text-decoration:overline">{a}</span>'


g = [dik(135, 6, 355, 126, '#f3f5ff', MZ, rx=10),
     yazi(345, 36, '100x = 45,4545…', hiza='end', boy=19), yazi(345, 70, 'x =   0,4545…', hiza='end', boy=19),
     yazi(175, 70, '−', boy=20), cizgi(165, 83, 360, 83, LACIVERT, 2),
     yazi(345, 112, '99x = 45', hiza='end', boy=19, renk=MAVI),
     dik(376, 94, 102, 30, TZ, TURUNCU, rx=6), yazi(427, 114, 'x = 5/11', boy=15),
     yazi(425, 45, 'devreden', TURUNCU, 13), yazi(425, 63, 'kısımlar götürür', TURUNCU, 12)]
assert F(45, 99) == F(5, 11)
S9 = svg(640, 138, *g)

# 0,(36): 36/99
r, rak = 4, []
for _ in range(30):
    r *= 10
    rak.append(r // 33)
    r %= 33
assert rak[-1] == 2
c = {a + b for a in range(10) for b in range(10) if F(a, 9) + F(b, 9) == 1 + F(2, 9)}
assert c == {11}
assert F(25 - 2, 90) != F(25, 99)
B9 = kutu(9, 'Devirli Ondalık Sayılar',
    'Payda: devreden her rakam için 9, virgülden sonra devretmeyen her rakam için 0.',
    S9 + formul(f"<span>{k('virgülsüz sayı − devretmeyen kısım', '99…9 0…0')}</span>")
    + f'<div style="font-weight:700">Üstü çizgili rakamlar sonsuza dek tekrar eder. 0,{dev(9)} = 1</div>',
    ornek(1, f"<span>{k(4, 33)} ondalık yazılınca virgülden sonraki 30. rakam kaç olur?</span>",
          [f"<span>{k(4, 33)} = {k(12, 99)} = 0,{dev(12)}</span>", '30 çift: ikinci rakam'], '2'),
    ornek(2, f"<span>a ve b rakam, 0,{dev('a')} + 0,{dev('b')} = 1,{dev(2)} ise a + b kaçtır?</span>",
          [f"<span>{k('a', 9)} + {k('b', 9)} = {k('12 − 1', 9)}</span>"], 'a + b = 11'),
    hata(f"<span>0,2{dev(5)} kesri</span>", f"<span>{k(25, 99)}</span>", f"<span>{k('25 − 2', 90)}</span>"))

# ================= 10. Kısa yoldan toplam =================
X = lambda v: 30 + v * 590
g = [cizgi(X(0), 70, X(1), 70, k_=1.5), cizgi(X(0), 63, X(0), 77), yazi(X(0), 98, '0')]
n_ = [F(1, 5), F(1, 4), F(1, 3), F(1, 2), F(1)]
for i, v in enumerate(n_):
    g.append(cizgi(X(v), 62, X(v), 78, k_=1.6))
    g.append(yazi(X(v), 98, '1') if v == 1 else sk(X(v), 96, 1, v.denominator))
for i, (a, b) in enumerate(zip(n_, n_[1:])):
    renk = TURUNCU if i % 2 else MAVI
    g.append(f'<path d="M{X(a)+2:g} 59v-9H{X(b)-2:g}v9" fill="none" stroke="{renk}" stroke-width="2"/>')
    fark = b - a
    assert fark.numerator == 1
    g.append(sk((X(a) + X(b)) / 2, 24, 1, fark.denominator, renk))
S10 = svg(640, 122, *g)

assert sum(F(1, n * (n + 1)) for n in range(2, 9)) == F(7, 18)
x = F(5, 7) + F(8, 11) + F(12, 13)
assert F(2, 7) + F(3, 11) + F(1, 13) == 3 - x
assert F(1, 110) == F(1, 10) - F(1, 11)
B10 = kutu(10, 'Kısa Yoldan Toplama',
    'Her terimi bir fark olarak yazarsan uzun toplamlar kısalır.',
    S10 + formul(f"<span>{k(1, 'n · (n+1)')} = {k(1, 'n')} − {k(1, 'n+1')}</span>",
                 f"<span>{k('a', 'b')} = 1 − {k('b − a', 'b')}</span>")
    + '<div style="font-weight:700">n pozitif tam sayı, b ≠ 0</div>',
    ornek(1, f"<span>{k(1, '2·3')} + {k(1, '3·4')} + … + {k(1, '8·9')} kaçtır?</span>",
          [f"<span>({k(1, 2)} − {k(1, 3)}) + … + ({k(1, 8)} − {k(1, 9)})</span>", f"<span>{k(1, 2)} − {k(1, 9)}</span>"], f"<span>{k(7, 18)}</span>"),
    ornek(2, f"<span>{k(5, 7)} + {k(8, 11)} + {k(12, 13)} = x ise {k(2, 7)} + {k(3, 11)} + {k(1, 13)} toplamının x cinsinden eşiti nedir?</span>",
          [f"<span>(1 − {k(5, 7)}) + (1 − {k(8, 11)}) + (1 − {k(12, 13)})</span>"], '3 − x'),
    hata(f"<span>{k(1, '10 · 11')} ifadesini ayırma</span>", f"<span>{k(1, 11)} − {k(1, 10)}</span>",
         f"<span>{k(1, 10)} − {k(1, 11)}</span>"))


if 8 not in KUTU:
    d = B8[B8.index('<div class="dort">'):]
    while d.count('</div>') > d.count('<div'):
        d = d[:d.rfind('</div>')]
    KUTU[8] = ('Sık Tuzaklar', 'Bu dört tuzağa sınavda çok düşülür; ✗ yanlış, ✓ doğru.', d, '', '', None)
def sayfa(n, neden, dene, nedeni='', on=''):
    ad, kural, ust, o1, o2, h = KUTU[n]
    alt = YN.denemeler(*dene)
    if h:
        alt += YN.sik_hata(h[0], nedeni, h[1], h[2])
    return A.kutu(n, ad, kural, on + boya(ust) + YN.neden(neden), boya(o1), boya(o2), alt)

# ---------- cevap denetimi (Sen dene) ----------

from fractions import Fraction as R
assert R(18,24) == R(3,4) and R(5,8) == R(25,40) and sum(1 for n in range(-50,50) if n > 1 and 12 % (n-1) == 0) == 6
assert 2+R(3,4) == R(11,4) and -3 < R(-7,3) < -2 and sum(1 for x in range(1,50) if 5 >= x >= 3) == 3
assert max(R(3,7),R(3,5),R(3,11)) == R(3,5) and R(7,8) < R(8,9) < R(9,10) and sum(R(1,4) < R(x,24) < R(2,3) for x in range(99)) == 9
assert R(1,2)+R(1,3) == R(5,6) and 2-R(3,4)+R(1,8) == R(11,8) and R(1,2)-(R(1,3)-R(1,4)) == R(5,12)
assert R(3,4)*R(8,9) == R(2,3) and 6/R(3,4) == 8 and (1-R(1,2))*(1-R(1,3))*(1-R(1,4)) == R(1,4)
assert 1+1/(1+R(1,2)) == R(5,3) and 2-1/(2-R(1,2)) == R(4,3) and 1+2/(1+R(3,3)) == 2
assert 60*R(3,5) == 36 and 240*R(3,4)*R(2,3) == 120 and 96*R(1,3)+40 == 96*R(3,4)
assert R('1.25')+R('0.8') == R('2.05') and R('0.6')*R('0.05') == R('0.03') and R('0.12')/R('0.4')+R('1.5')/R('0.05') == R('30.3')
assert R(3,9) == R(1,3) and R(16-1,90) == R(1,6) and R(7,9)+R(2,9) == 1
assert sum(R(1,n*(n+1)) for n in range(1,4)) == R(3,4) and R(3,2)*R(4,3)*R(5,4)*R(6,5) == 3 and sum(R(1,n*(n+1)) for n in range(1,20)) == R(19,20)

EKCSS = """<style>.ust-k svg{display:block;margin:0 auto;max-width:100%}.ust-k .ip{margin:0 8px;text-align:center;font-size:13px;line-height:19px;background:var(--mz1);border-radius:6px;padding:4px 10px}.ust-k .tb{margin:0 auto}.ust-k .tb td,.ust-k .tb th{border-color:var(--kenar);height:23px;padding:1px 14px;font-size:13px}.ust-k .tb td:last-child{font-weight:700;color:var(--lacivert)}.dort{display:grid;grid-template-columns:1fr 1fr;align-self:stretch}.tz{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:4px;text-align:center;padding:8px 10px;font-size:13px}.tz:nth-child(odd){border-right:1px solid var(--kenar)}.tz:nth-child(n+3){border-top:1px solid var(--kenar)}.tz p{margin:0;line-height:18px}.tz .s{font-weight:700}.tz .nd{color:#4a5280;font-size:11.5px}.tz svg{margin:0}.baslik-kutusu h1{font-size:18px;line-height:25px}.baslik-kutusu .alt{font-size:11px;line-height:15px}</style>"""

S = [
sayfa(1, 'Pay ve paydayı aynı sayıyla çarpmak bütünü daha çok parçaya böler ama aldığın miktar değişmez.',
  [('Şekilde boyalı kısmı gösteren kesrin en sade hâli nedir?<svg width="216" height="58" viewBox="0 0 216 58" style="display:block;margin:3px auto 1px;font-family:inherit"><rect x="6" y="2" width="26" height="18" rx="0" fill="#9fb0f0" stroke="#1e3fd8" stroke-width="1.4"/><rect x="32" y="2" width="26" height="18" rx="0" fill="#9fb0f0" stroke="#1e3fd8" stroke-width="1.4"/><rect x="58" y="2" width="26" height="18" rx="0" fill="#9fb0f0" stroke="#1e3fd8" stroke-width="1.4"/><rect x="84" y="2" width="26" height="18" rx="0" fill="#9fb0f0" stroke="#1e3fd8" stroke-width="1.4"/><rect x="110" y="2" width="26" height="18" rx="0" fill="#9fb0f0" stroke="#1e3fd8" stroke-width="1.4"/><rect x="136" y="2" width="26" height="18" rx="0" fill="#9fb0f0" stroke="#1e3fd8" stroke-width="1.4"/><rect x="162" y="2" width="26" height="18" rx="0" fill="#9fb0f0" stroke="#1e3fd8" stroke-width="1.4"/><rect x="188" y="2" width="26" height="18" rx="0" fill="#9fb0f0" stroke="#1e3fd8" stroke-width="1.4"/><rect x="6" y="20" width="26" height="18" rx="0" fill="#9fb0f0" stroke="#1e3fd8" stroke-width="1.4"/><rect x="32" y="20" width="26" height="18" rx="0" fill="#9fb0f0" stroke="#1e3fd8" stroke-width="1.4"/><rect x="58" y="20" width="26" height="18" rx="0" fill="#9fb0f0" stroke="#1e3fd8" stroke-width="1.4"/><rect x="84" y="20" width="26" height="18" rx="0" fill="#9fb0f0" stroke="#1e3fd8" stroke-width="1.4"/><rect x="110" y="20" width="26" height="18" rx="0" fill="#9fb0f0" stroke="#1e3fd8" stroke-width="1.4"/><rect x="136" y="20" width="26" height="18" rx="0" fill="#9fb0f0" stroke="#1e3fd8" stroke-width="1.4"/><rect x="162" y="20" width="26" height="18" rx="0" fill="#9fb0f0" stroke="#1e3fd8" stroke-width="1.4"/><rect x="188" y="20" width="26" height="18" rx="0" fill="#9fb0f0" stroke="#1e3fd8" stroke-width="1.4"/><rect x="6" y="38" width="26" height="18" rx="0" fill="#9fb0f0" stroke="#1e3fd8" stroke-width="1.4"/><rect x="32" y="38" width="26" height="18" rx="0" fill="#9fb0f0" stroke="#1e3fd8" stroke-width="1.4"/><rect x="58" y="38" width="26" height="18" rx="0" fill="#fff" stroke="#1e3fd8" stroke-width="1.4"/><rect x="84" y="38" width="26" height="18" rx="0" fill="#fff" stroke="#1e3fd8" stroke-width="1.4"/><rect x="110" y="38" width="26" height="18" rx="0" fill="#fff" stroke="#1e3fd8" stroke-width="1.4"/><rect x="136" y="38" width="26" height="18" rx="0" fill="#fff" stroke="#1e3fd8" stroke-width="1.4"/><rect x="162" y="38" width="26" height="18" rx="0" fill="#fff" stroke="#1e3fd8" stroke-width="1.4"/><rect x="188" y="38" width="26" height="18" rx="0" fill="#fff" stroke="#1e3fd8" stroke-width="1.4"/></svg>', '3/4'), ('5/8 = x/40 ise x kaçtır?', '25'), ('12/(n − 1) ifadesini pozitif tam sayı yapan kaç n tam sayısı vardır?', '6')],
  'Sadeleştirme yalnız çarpanlar arasında yapılır, terimler arasında yapılmaz.'),
sayfa(2, 'Payda bir birimin kaç eş parçaya bölündüğünü, pay ise sıfırdan kaç parça gidildiğini gösterir.',
  [('2 ile 3 arası dört eş parçaya bölünmüştür. A noktasını bileşik kesir olarak yaz.<svg width="360" height="58" viewBox="0 0 360 58" style="display:block;margin:3px auto 1px;font-family:inherit"><line x1="20" y1="30" x2="340" y2="30" stroke="#0c1a6b" stroke-width="1.4"/><line x1="60" y1="23" x2="60" y2="37" stroke="#0c1a6b" stroke-width="1.4"/><line x1="120" y1="23" x2="120" y2="37" stroke="#0c1a6b" stroke-width="1.4"/><line x1="180" y1="23" x2="180" y2="37" stroke="#0c1a6b" stroke-width="1.4"/><line x1="240" y1="23" x2="240" y2="37" stroke="#0c1a6b" stroke-width="1.4"/><line x1="300" y1="23" x2="300" y2="37" stroke="#0c1a6b" stroke-width="1.4"/><text x="60" y="52" text-anchor="middle" font-size="13" font-weight="700" fill="#0c1a6b">2</text><text x="300" y="52" text-anchor="middle" font-size="13" font-weight="700" fill="#0c1a6b">3</text><circle cx="240" cy="30" r="6" fill="#d96a0b"/><text x="240" y="17" text-anchor="middle" font-size="14" font-weight="700" fill="#d96a0b">A</text></svg>', '11/4'), ('−7/3 sayısı hangi iki ardışık tam sayı arasındadır?', '−3 ile −2'), ('5/x bileşik, x/3 bileşik kesir olacak şekilde kaç pozitif x tam sayısı vardır?', '3')],
  'Negatif tam sayılı kesirde kesir kısmı da eksi yönde eklenir.'),
sayfa(3, 'Aynı sayıda parça alırken parçalar ne kadar küçükse toplam o kadar küçüktür.',
  [('3/7, 3/5, 3/11 sayılarının en büyüğü hangisidir?', '3/5'), ('a = 7/8, b = 8/9, c = 9/10 sayılarını küçükten büyüğe sırala.', 'a < b < c'), ('1/4 < x/24 < 2/3 koşulunu sağlayan kaç x tam sayısı vardır?', '9')],
  'Negatif sayılarda sıfıra yakın olan büyüktür.'),
sayfa(4, 'Yalnız aynı büyüklükteki parçalar toplanabilir; payda eşitlemek parçaları eşit boya getirir.',
  [('1/2 + 1/3 toplamı kaçtır?', '5/6'), ('2 − 3/4 + 1/8 işleminin sonucu kaçtır?', '11/8'), ('1/2 − (1/3 − 1/4) işleminin sonucu kaçtır?', '5/12')],
  'Parantezin önündeki eksi, içerideki bütün işaretleri değiştirir.'),
sayfa(5, 'Bir sayıya bölmek, “içinde kaç tane var?” sorusudur; bu da bölenin tersiyle çarpmaya eşittir.',
  [('3/4 · 8/9 işleminin sonucu kaçtır?', '2/3'), ('6 : 3/4 işleminin sonucu kaçtır?', '8'), ('(1 − 1/2) · (1 − 1/3) · (1 − 1/4) çarpımı kaçtır?', '1/4')],
  'Tam sayı ile çarparken yalnız pay çarpılır.'),
sayfa(6, 'Uzun kesir çizgisi parantez gibidir: önce üstü ve altı ayrı ayrı bitirilir.',
  [('1 + 1/(1 + 1/2) işleminin sonucu kaçtır?', '5/3'), ('2 − 1/(2 − 1/2) işleminin sonucu kaçtır?', '4/3'), ('1 + 2/(1 + 3/x) = 2 ise x kaçtır?', '3')],
  'Kesir çizgisinin boyu, hangi bölmenin önce yapılacağını gösterir.'),
sayfa(7, '“Kalanın” sözü bütünü değiştirir: yeni kesir artık o anda kalan miktarın parçasıdır.',
  [('60 sayfalık kitabın 2/5’i okundu. Kaç sayfa kaldı?', '36'), ('Parasının 1/4’ünü, sonra kalanın 1/3’ünü harcayan birinin 120 TL’si kaldı. Başta kaç TL’si vardı?', '240'), ('1/3’ü dolu depoya 40 L su eklenince depo 3/4 doluyor. Depo kaç litre alır?<svg width="340" height="90" viewBox="0 0 340 90" style="display:block;margin:3px auto 1px;font-family:inherit"><rect x="40" y="48.00000000000001" width="70" height="22.0" rx="0" fill="#9fb0f0" stroke="none" stroke-width="1.4"/><rect x="40" y="4" width="70" height="66" rx="0" fill="none" stroke="#1e3fd8" stroke-width="1.4"/><text x="75" y="86" text-anchor="middle" font-size="13" font-weight="700" fill="#0c1a6b">1/3</text><rect x="230" y="20.5" width="70" height="49.5" rx="0" fill="#9fb0f0" stroke="none" stroke-width="1.4"/><rect x="230" y="4" width="70" height="66" rx="0" fill="none" stroke="#1e3fd8" stroke-width="1.4"/><text x="265" y="86" text-anchor="middle" font-size="13" font-weight="700" fill="#0c1a6b">3/4</text><text x="170" y="34" text-anchor="middle" font-size="13" font-weight="700" fill="#d96a0b">+40 L</text><line x1="130" y1="42" x2="208" y2="42" stroke="#d96a0b" stroke-width="2"/><path d="M216 42 L205 37 L205 47 Z" fill="#d96a0b"/></svg>', '96')],
  'İkinci kesir bütünden değil, kalandan alınır.'),
sayfa(8, 'Ondalık sayı paydası 10, 100, 1000 olan bir kesirdir; kurallar buradan gelir.',
  [('1,25 + 0,8 toplamı kaçtır?', '2,05'), ('0,6 · 0,05 çarpımı kaçtır?', '0,03'), ('(0,12 : 0,4) + (1,5 : 0,05) işleminin sonucu kaçtır?', '30,3')],
  'Virgülden sonraki basamak sayıları toplanır: 1 + 1 = 2.'),
sayfa(9, 'Devreden kısım 10’un katlarıyla çarpılıp çıkarılınca yok olur; paydadaki 9’lar bundan gelir.',
  [('0,333… sayısının kesir hâli nedir?', '1/3'), ('0,1666… sayısının kesir hâli nedir?', '1/6'), ('0,777… + 0,222… toplamı kaçtır?', '1')],
  'Devretmeyen rakam paydaya 0, devreden rakam 9 olarak yansır.'),
sayfa(10, 'Ardışık terimlerdeki aynı sayılar biri artı biri eksi gelir ve birbirini götürür.',
  [('1/(1·2) + 1/(2·3) + 1/(3·4) toplamı kaçtır?', '3/4'), ('(1 + 1/2) · (1 + 1/3) · (1 + 1/4) · (1 + 1/5) çarpımı kaçtır?', '3'), ('1/(1·2) + 1/(2·3) + … + 1/(19·20) toplamı kaçtır?', '19/20')],
  '1/(n·(n+1)) = 1/n − 1/(n+1); büyük olan önce gelir.'),

]
S[0] = EKCSS + S[0]
YN.yaz_ozet(D, PID, 'Rasyonel Sayılar', ['Sadeleştirme', 'Sayı doğrusu', 'Sıralama', 'Toplama ve çıkarma', 'Çarpma ve bölme', 'Merdivenli kesirler', 'Kesir problemleri', 'Ondalık sayılar', 'Devirli sayılar', 'Kısa yoldan toplama'], S)
