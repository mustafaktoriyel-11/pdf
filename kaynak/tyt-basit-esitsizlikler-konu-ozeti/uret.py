"""TYT Basit Eşitsizlikler konu özeti (mavi tema, 10 kutu, 5 sayfa). Kullanım: python3 uret.py  ->  konu-ozeti.html"""
import os, sys, math
from fractions import Fraction as F
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.dont_write_bytecode = True
from ayt_ozet import *

PID = 'tyt-basit-esitsizlikler-konu-ozeti'
IZ = [F(i, 100) for i in range(-3000, 3001)]          # brüt kuvvet ızgarası


def aralik(a, b, n=120):
    """(a, b) içinden uçlara çok yakın noktalar dâhil örnekler."""
    e = F(1, 10 ** 6)
    return [F(a) + e, F(b) - e] + [F(a) + (F(b) - F(a)) * F(i, n) for i in range(1, n)]


def tam(f, lo=-200, hi=200):
    return [x for x in range(lo, hi + 1) if f(x)]


# ---------- sayı doğrusu ----------
def m(s):
    return str(s).replace('-', '−')


def yz(x, y, t, renk=LACIVERT, boy=14, hiza='middle'):
    return (f'<text x="{x}" y="{y}" text-anchor="{hiza}" font-family="DejaVu Sans" font-size="{boy}" '
            f'font-weight="700" fill="{renk}">{t}</text>')


def cz(a, b, c, d, renk='#222', k=1.3, kesik=False):
    ek = ' stroke-dasharray="4 3"' if kesik else ''
    return f'<line x1="{a}" y1="{b}" x2="{c}" y2="{d}" stroke="{renk}" stroke-width="{k}"{ek}/>'


def svg(w, h, g):
    return f'<svg class="graf" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{"".join(g)}</svg>'


def dogru(x0, x1, birim, y, segs, isaretler, sol=14, renk=MAVI):
    """segs: (a, b, a_acik, b_acik); a/b None ise sonsuz. isaretler: (sayı, yazı)."""
    X = lambda v: round(sol + (v - x0) * birim, 1)
    s, t = X(x0), X(x1)
    g = [cz(s - 10, y, t + 10, y),
         f'<path d="M{t+16} {y}l-8-4v8zM{s-16} {y}l8-4v8z" fill="#222"/>']
    for v, ad in isaretler:
        g += [cz(X(v), y - 4, X(v), y + 4), yz(X(v), y + 21, ad, '#222', 13)]
    for a, b, aa, ba in segs:
        p, q = X(a) if a is not None else s - 8, X(b) if b is not None else t + 8
        g.append(cz(p, y, q, y, renk, 5))
        for v, acik in ((a, aa), (b, ba)):
            if v is not None:
                g.append(f'<circle cx="{X(v)}" cy="{y}" r="5.5" fill="{"#fff" if acik else renk}" stroke="{renk}" stroke-width="2.2"/>')
    return g


def satirlar(rows, x0, x1, birim, ad_en=190, adim=50):
    """Aynı ölçekte alt alta sayı doğruları; solda adları."""
    g = []
    for i, (ad, segs, isr) in enumerate(rows):
        y = 16 + i * adim
        g.append(yz(8, y + 5, ad, LACIVERT, 14, 'start'))
        g += dogru(x0, x1, birim, y, segs, [(v, m(v)) for v in isr], sol=ad_en)
    return svg(ad_en + (x1 - x0) * birim + 24, 16 + (len(rows) - 1) * adim + 28, g)


# ================= 1. Aralıklar =================
S1 = satirlar([('2 &lt; x &lt; 5 : (2, 5)', [(2, 5, True, True)], [0, 2, 5]),
               ('2 ≤ x ≤ 5 : [2, 5]', [(2, 5, False, False)], [0, 2, 5]),
               ('2 ≤ x &lt; 5 : [2, 5)', [(2, 5, False, True)], [0, 2, 5]),
               ('x &gt; 2 : (2, ∞)', [(2, None, True, None)], [0, 2]),
               ('x ≤ 5 : (−∞, 5]', [(None, 5, None, False)], [0, 5])], -1, 7, 52, adim=32)
o = [x for x in IZ if -3 <= x < 2 and 0 < x <= 5]
assert min(o) == F(1, 100) and max(o) == F(199, 100)
assert [a for a in range(-10, 30) if len(tam(lambda x: -4 < x <= a)) == 6] == [2]
B1 = kutu(1, 'Aralık Gösterimi', '&lt;, &gt; ucu almaz (boş nokta); ≤, ≥ alır (dolu nokta); ∞ yanı hep açık.',
    S1,
    ornek(1, 'A = [−3, 2) ve B = (0, 5] ise A ∩ B aralığını yaz.',
          ['İki aralığın ortak kısmını al.', '0 ve 2 kesişime girmez.'], '(0, 2)'),
    ornek(2, 'a tam sayı. (−4, a] aralığında 6 tam sayı varsa a kaçtır?',
          ['Sayılar −3’ten a’ya kadar: a + 4 tane', 'a + 4 = 6'], 'a = 2'),
    hata('x ≥ 7', '(7, ∞)', '[7, ∞)'))

# ================= 2. Özellikler =================
g = dogru(-6, 6, 48, 50, [], [(v, m(v)) for v in (-5, -2, 0, 2, 5)], sol=26)
X = lambda v: 26 + (v + 6) * 48
for v, renk in ((2, MAVI), (5, TURUNCU)):
    ust = 8 if v == 5 else 24
    g.append(f'<path d="M{X(v)} 44C{X(v)} {ust-8} {X(-v)} {ust-8} {X(-v)} 44" fill="none" stroke="{renk}" stroke-width="2" stroke-dasharray="5 3"/>')
    g.append(f'<path d="M{X(-v)} 45l-4.5-9h9z" fill="{renk}"/>')
    for u in (v, -v):
        g.append(f'<circle cx="{X(u)}" cy="50" r="5" fill="{renk}"/>')
g.append(yz(X(0), 92, '2 &lt; 5 iken −2 &gt; −5', LACIVERT, 14))
S2 = svg(628, 96, g)
assert all(-F(a, 3) > -F(b, 3) for a in range(-9, 9) for b in range(a + 1, 10))
v = [12 - 3 * x for x in aralik(-1, 2)] + [12 - 3 * 2]
assert min(v) == 6 and max(v) < 15 and 15 - max(v) < F(1, 1000)
B2 = kutu(2, 'Eşitsizliğin Özellikleri', 'Negatifle çarpma/bölme yönü çevirir; toplama, pozitifle çarpma korur.',
    S2 + formul('a &lt; b ⇒ a + c &lt; b + c', 'a &lt; b, c &gt; 0 ⇒ ac &lt; bc', 'a &lt; b, c &lt; 0 ⇒ ac &gt; bc').replace('class="formul"', 'class="formul" style="font-size:14.5px;padding:4px 10px"'),
    ornek(1, f"a &lt; b ise {kesir('−a', 3)} ile {kesir('−b', 3)} sayılarını sırala.",
          ['İki tarafı −3’e böl: yön değişir.'], f"<span>{kesir('−a', 3)} &gt; {kesir('−b', 3)}</span>"),
    ornek(2, '3x + y = 12 ve −1 &lt; x ≤ 2 ise y hangi aralıktadır?',
          ['y = 12 − 3x, −6 ≤ −3x &lt; 3', '12 ekle.'], '6 ≤ y &lt; 15'),
    hata('−x &lt; 4', 'x &lt; −4', 'x &gt; −4'))

# ================= 3. Birinci derece =================
S3 = ('<div class="yan"><div>' + svg(300, 56, dogru(-6, 2, 33, 18, [(-3, None, False, None)], [(-3, '−3'), (0, '0')], sol=18))
      + '<span>2x + 6 ≥ 0 ⇒ x ≥ −3</span></div><div>'
      + svg(300, 56, dogru(-6, 2, 33, 18, [(None, -3, None, False)], [(-3, '−3'), (0, '0')], sol=18, renk=TURUNCU))
      + '<span>−2x − 6 ≥ 0 ⇒ x ≤ −3</span></div></div>')
assert all((2 * x + 6 >= 0) == (x >= -3) and (-2 * x - 6 >= 0) == (x <= -3) for x in IZ)
assert all((F(x, 2) - F(x, 5) <= 6) == (x <= 20) for x in IZ)
B3 = kutu(3, 'Birinci Derece Eşitsizlik', 'Denklem gibi çöz; yalnız negatifle çarpıp bölerken yönü çevir.',
    formul(f"ax + b &gt; 0, a &gt; 0 ⇒ x &gt; −{kesir('b', 'a')}", f"ax + b &gt; 0, a &lt; 0 ⇒ x &lt; −{kesir('b', 'a')}") + S3,
    ornek(1, f"{kesir('x', 2)} − {kesir('x', 5)} ≤ 6 eşitsizliğinin çözüm kümesini bul.",
          ['10 ile çarp: 5x − 2x ≤ 60', '3x ≤ 60'], '(−∞, 20]'),
    ornek(2, f"Çift taraflı: −2 ≤ {kesir('3 − x', 4)} &lt; 1 ise x hangi aralıktadır?",
          ['−8 ≤ 3 − x &lt; 4, −11 ≤ −x &lt; 1', '−1 ile çarp: yön değişir.'], '−1 &lt; x ≤ 11'),
    hata(f"−{kesir('x', 2)} ≥ 3", 'x ≥ −6', 'x ≤ −6'))

# ================= 4. Tam sayı =================
assert all((-2 <= (3 - x) / 4 < 1) == (-1 < x <= 11) for x in IZ)
g = dogru(-4, 6, 56, 44, [(-2.5, 4.7, True, False)], [(v, m(v)) for v in range(-4, 7)], sol=30)
for v in range(-2, 5):
    g.append(f'<circle cx="{30 + (v + 4) * 56}" cy="44" r="6" fill="{TURUNCU}"/>')
g += [yz(30 + 1.5 * 56, 22, '−2,5', MAVI), yz(30 + 8.7 * 56, 22, '4,7', MAVI), yz(30 + 5.1 * 56, 92, '−2,5 &lt; x ≤ 4,7 : en küçük −2, en büyük 4', LACIVERT, 14)]
S4 = svg(622, 100, g)
assert tam(lambda x: -2.5 < x <= 4.7) == list(range(-2, 5))
s = tam(lambda x: x > 0 and x * x > 10 and x * x < 80); assert s == [4, 5, 6, 7, 8]
s = [n + 1 for n in range(-100, 100) if (n - 1) + n + (n + 1) < 40]; assert max(s) == 14
B4 = kutu(4, 'Tam Sayı Değerleri', 'Aralığın içindeki tam sayıları al; eşit gruplarda grup büyüklüğü bölendir.',
    S4 + formul('x tam sayı, −3 &lt; x &lt; 6 ⇒ en küçük −2, en büyük 5') + formul('N kişi x’erli eşit gruplara ⇒ x, N’nin böleni'),
    ornek(1, f"{kok(10)} &lt; x &lt; {kok(80)} koşulunu sağlayan kaç x tam sayısı vardır?",
          [f"3 &lt; {kok(10)} &lt; 4 ve 8 &lt; {kok(80)} &lt; 9", 'x = 4, 5, 6, 7, 8'], '5'),
    ornek(2, 'Ardışık üç tam sayının toplamı 40’tan küçükse en büyük sayı en çok kaç olur?',
          ['n − 1, n, n + 1: 3n &lt; 40', 'En büyük n = 13'], '14'),
    hata('−4 &lt; x &lt; 9, x tam sayı', 'En büyük x = 9', 'En büyük x = 8'))

# ================= 5. Ters alma =================
g = Graf(-4.6, 4.6, -3.4, 3.4, 44, 17)
g.egri(lambda x: 1 / x, .3, 4.4); g.egri(lambda x: 1 / x, -4.4, -.3, TURUNCU)
for x in (1, 3):
    g.kilavuz(x, 1 / x); g.nokta(x, 1 / x); g.isaret_x(x, 'a' if x == 1 else 'b')
for x in (-3, -1):
    g.kilavuz(x, 1 / x); g.nokta(x, 1 / x, TURUNCU); g.isaret_x(x, 'c' if x == -3 else 'd', ust=True)
g.yazi(1.1, 2.4, f'y = 1/x', MAVI, 14, 'start')
G5 = g.svg()
assert all((2 <= F(12) / x < 6) == (2 < x <= 6) for x in IZ if x > 0)
s = tam(lambda x: x > 0 and F(3, x or 1) > F(1, 4)); assert len(s) == 11
assert all(F(1, x) < F(-1, 2) or F(1, x) > F(1, 3) for x in aralik(-2, 3) if x)
B5 = kutu(5, 'Ters Alma', 'İki ucu aynı işaretli aralıkta ters alırsan yön değişir.',
    formul(f"0 &lt; a &lt; b ⇒ {kesir(1, 'a')} &gt; {kesir(1, 'b')}", f"c &lt; d &lt; 0 ⇒ {kesir(1, 'c')} &gt; {kesir(1, 'd')}") + G5,
    ornek(1, f"x &gt; 0 ve 2 ≤ {kesir(12, 'x')} &lt; 6 ise x hangi aralıktadır?",
          [f"Ters al: {kesir(1, 6)} &lt; {kesir('x', 12)} ≤ {kesir(1, 2)}", '12 ile çarp.'], '2 &lt; x ≤ 6'),
    ornek(2, f"{kesir(3, 'x')} &gt; {kesir(1, 4)} koşulunu sağlayan kaç pozitif x tam sayısı vardır?",
          ['x &gt; 0: 4x ile çarp, 12 &gt; x', 'x = 1, 2, …, 11'], '11'),
    hata('−2 &lt; x &lt; 3, x ≠ 0', f"<span>{kesir(1, 3)} &lt; {kesir(1, 'x')} &lt; −{kesir(1, 2)}</span>",
         f"<span>{kesir(1, 'x')} &lt; −{kesir(1, 2)} veya {kesir(1, 'x')} &gt; {kesir(1, 3)}</span>"))

# ================= 6. Aralıklarla işlemler =================
S6 = satirlar([('1 &lt; x &lt; 3', [(1, 3, True, True)], [0, 1, 3]),
               ('2 &lt; y &lt; 5', [(2, 5, True, True)], [0, 2, 5]),
               ('3 &lt; x + y &lt; 8', [(3, 8, True, True)], [0, 3, 8])], -1, 9, 44, ad_en=150, adim=34)
tbl = ('<table class="tb"><tr><th>a &lt; x &lt; b, c &lt; y &lt; d</th><th>Sonuç</th></tr>'
       '<tr><td>x + y</td><td><b>a + c &lt; x + y &lt; b + d</b></td></tr>'
       '<tr><td>x − y</td><td><b>a − d &lt; x − y &lt; b − c</b></td></tr>'
       '<tr><td>x · y</td><td><b>uç çarpımlarının en küçüğü ile en büyüğü arası</b></td></tr></table>')
p = [s - a for a in aralik(-2, 3, 60) for s in aralik(4, 6, 40)]
assert 1 < min(p) < F(101, 100) and F(799, 100) < max(p) < 8
p = [a * a - b for a in aralik(2, 5, 60) for b in aralik(-3, -1, 40)]
assert 5 < min(p) < F(501, 100) and F(2799, 100) < max(p) < 28
p = [x - y for x in aralik(1, 6, 50) for y in aralik(2, 4, 40)]
assert -3 < min(p) < F(-299, 100) and F(399, 100) < max(p) < 4
B6 = kutu(6, 'Aralıklarla İşlemler', 'Aynı yönlü eşitsizlikler toplanır; çıkarmak için önce −1 ile çarp.',
    S6 + tbl.replace('class="tb"', 'class="tb k"') + '<style>.tb.k td{height:25px}.tb.k th{height:22px}</style>',
    ornek(1, '−2 &lt; a &lt; 3 ve 4 &lt; a + b &lt; 6 ise b hangi aralıktadır?',
          ['b = (a + b) − a, −3 &lt; −a &lt; 2', 'Taraf tarafa topla.'], '1 &lt; b &lt; 8'),
    ornek(2, '2 &lt; a &lt; 5 ve −3 &lt; b &lt; −1 ise a² − b hangi aralıktadır?',
          ['4 &lt; a² &lt; 25 ve 1 &lt; −b &lt; 3', 'Taraf tarafa topla.'], '5 &lt; a² − b &lt; 28'),
    hata('1 &lt; x &lt; 6, 2 &lt; y &lt; 4', '−1 &lt; x − y &lt; 2', '−3 &lt; x − y &lt; 4'))

# ================= 7. Kare =================
g = Graf(-3.8, 3.4, -.9, 10, 46, 17)
g.egri(lambda x: x * x, -3.1, 3.1, GRI, 1.4)
g.egri(lambda x: x * x, -2, 3)
g.parca((-2, 0), (3, 0), TURUNCU, 5)
for x in (-2, 3):
    g.kilavuz(x, x * x); g.nokta(x, x * x); g.isaret_x(x)
g.nokta(0, 0, TURUNCU)
g.isaret_y(4, sag=True); g.isaret_y(9)
g.yazi(-1.5, 7.2, 'y = x²', MAVI, 14)
G7 = g.svg()
v = [x * x for x in IZ if -2 <= x <= 3]; assert min(v) == 0 and max(v) == 9
assert all(x * x < x < math.sqrt(x) for x in (i / 100 for i in range(1, 100)))
v = {math.floor(x * x) for x in aralik(-3, 1, 3000)}
assert v == set(range(9)) and len(v) == 9
v = [x * x for x in aralik(-2, 1, 300)]; assert min(v) == 0 and F(399, 100) < max(v) < 4
B7 = kutu(7, 'Karesi Alınan Aralık', 'x²: en büyük uzak uçtan; en küçük 0 aralıktaysa 0, değilse yakın uçtan.',
    formul('−2 ≤ x ≤ 3 ⇒ 0 ≤ x² ≤ 9') + G7,
    ornek(1, f"0 &lt; x &lt; 1 ise x, x² ve {kok('x')} sayılarını sırala.",
          [f"x = {kesir(1, 4)} dene: x² = {kesir(1, 16)}, {kok('x')} = {kesir(1, 2)}"], f"<span>x² &lt; x &lt; {kok('x')}</span>"),
    ornek(2, 'x gerçek sayı ve −3 &lt; x &lt; 1 ise x² kaç farklı tam sayı değeri alır?',
          ['0 ≤ x² &lt; 9', '0, 1, 2, …, 8'], '9'),
    hata('−2 &lt; x &lt; 1', '1 &lt; x² &lt; 4', '0 ≤ x² &lt; 4'))

# ================= 8. İşaret =================
g = dogru(-5, 4, 66, 40, [], [(0, '0')], sol=30)
for v, ad in ((-4, 'a'), (-2, 'b'), (2.5, 'c')):
    x = 30 + (v + 5) * 66
    g += [f'<circle cx="{x}" cy="40" r="6" fill="{MAVI}"/>', yz(x, 22, ad, MAVI, 17)]
g += [yz(30 + 2.5 * 66, 84, 'negatif', KIRMIZI, 14), yz(30 + 7 * 66, 84, 'pozitif', YESIL, 14),
      cz(46, 68, 30 + 5 * 66 - 12, 68, KIRMIZI, 2), cz(30 + 5 * 66 + 12, 68, 30 + 9 * 66, 68, YESIL, 2)]
S8 = svg(654, 92, g)
tb8 = ('<table class="tb"><tr><th>çarpım / bölüm</th><th>(+)(+)</th><th>(−)(−)</th><th>(+)(−)</th></tr>'
       '<tr><td>sonuç</td><td><b>+</b></td><td><b>+</b></td><td><b>−</b></td></tr></table>')
R = [i for i in range(-6, 7)]
assert all(x < 0 and y < 0 for x in R for y in R if x * x * y < 0 and x * y > 0)
assert all(F((b - a) * c, a) < 0 for a in R for b in R for c in R if a < b < 0 < c)
B8 = kutu(8, 'İşaret Yorumu', '0’ın solu negatif, sağı pozitiftir; sağdaki sayı her zaman daha büyüktür.',
    S8 + tb8.replace('class="tb"', 'class="tb k"') + formul('x ≠ 0 ⇒ x² &gt; 0', 'x &lt; 0 ⇒ x³ &lt; 0'),
    ornek(1, 'x²·y &lt; 0 ve x·y &gt; 0 ise x ile y’nin işareti nedir?',
          ['x² &gt; 0 olduğundan y &lt; 0', 'x·y &gt; 0: işaretler aynı'], 'x &lt; 0, y &lt; 0'),
    ornek(2, f"a &lt; b &lt; 0 &lt; c ise {kesir('(b − a) · c', 'a')} ifadesinin işareti nedir?",
          ['b − a &gt; 0, c &gt; 0, a &lt; 0', f"{kesir('(+)(+)', '(−)')}"], 'Negatif'),
    hata('a &lt; b ise', 'a² &lt; b²', '<span>Şart değil: −5 &lt; 2, 25 &gt; 4</span>'))

# ================= 9. Problem kurma =================
tb9 = ('<table class="tb"><tr><th>Söz</th><th>Simge</th><th>Örnek</th></tr>'
       '<tr><td>en az</td><td><b>≥</b></td><td>en az 18 yaş: y ≥ 18</td></tr>'
       '<tr><td>en fazla, en çok</td><td><b>≤</b></td><td>en çok 4 kişi: n ≤ 4</td></tr>'
       '<tr><td>… den fazla</td><td><b>&gt;</b></td><td>50 TL’den fazla: p &gt; 50</td></tr>'
       '<tr><td>… den az</td><td><b>&lt;</b></td><td>2 saatten az: t &lt; 2</td></tr></table>')
g = []
for i, (ad, renk) in enumerate((('Sözü oku', MAVI), ('Harf ver', MAVI), ('Eşitsizlik kur', MAVI), ('Çöz, yuvarla', TURUNCU))):
    x = 4 + i * 168
    g += [f'<rect x="{x}" y="4" width="140" height="44" rx="10" fill="#eef1ff" stroke="{renk}" stroke-width="2"/>',
          yz(x + 70, 31, ad, LACIVERT, 14)]
    if i < 3:
        g.append(f'<path d="M{x+144} 26h14m-6-6l7 6l-7 6" fill="none" stroke="{MAVI}" stroke-width="2.4"/>')
S9 = svg(652, 52, g)
s = tam(lambda d: 5 * d - 2 * (20 - d) >= 60, 0, 20); assert s[0] == 15
s = tam(lambda t: 90 + 35 * t > 300 - 20 * t, 0, 15); assert s[0] == 4
B9 = kutu(9, 'Eşitsizlik Kurma', 'Sözü simgeye çevir, kur, çöz; tam sayı isteniyorsa koşula uyan yöne yuvarla.',
    S9 + tb9.replace('class="tb"', 'class="tb k"'),
    ornek(1, '20 soruluk sınavda doğru 5 puan, yanlış −2 puandır. Tümünü yanıtlayan biri en az 60 puan için en az kaç doğru yapmalı?',
          ['5d − 2(20 − d) ≥ 60', f"d ≥ {kesir(100, 7)}"], '15'),
    ornek(2, 'Ali’nin 90 TL’si var, haftada 35 TL ekliyor. Ece’nin 300 TL’si var, haftada 20 TL harcıyor. En az kaç hafta sonra Ali’nin parası daha çok olur?',
          ['90 + 35t &gt; 300 − 20t', f"t &gt; {kesir(42, 11)}"], '4 hafta'),
    hata('n tam sayı, n ≥ 7,2; en küçük n', '7', '8'))

# ================= 10. Tam sayı ve üçgen =================
def ucgen(a, b, c):
    return a + b > c and a + c > b and b + c > a

B = 26
# ölçekli: kenarları 8, 6, 5 olan üçgen
px = (8 ** 2 + 5 ** 2 - 6 ** 2) / 16
py = math.sqrt(25 - px * px)
ax, ay = 30, 150
C = (round(ax + px * B, 1), round(ay - py * B, 1))
g = [f'<path d="M{ax} {ay}H{ax+8*B}L{C[0]} {C[1]}Z" fill="#eef1ff" stroke="{MAVI}" stroke-width="3"/>',
     yz(ax + 4 * B, ay + 20, '8'), yz((ax + C[0]) / 2 - 14, (ay + C[1]) / 2 - 4, '5'),
     yz((ax + 8 * B + C[0]) / 2 + 14, (ay + C[1]) / 2 - 4, '6'),
     yz(ax + 4 * B, ay + 42, '✓ 5 + 6 &gt; 8', YESIL)]
bx = 350
g += [cz(bx, ay, bx + 8 * B, ay, MAVI, 3), yz(bx + 4 * B, ay + 20, '8')]
for x0, u, yon in ((bx, 3, 1), (bx + 8 * B, 4, -1)):
    ex, ey = x0 + yon * u * B * math.cos(math.radians(35)), ay - u * B * math.sin(math.radians(35))
    g += [cz(x0, ay, round(ex, 1), round(ey, 1), TURUNCU, 3), yz(round((x0 + ex) / 2 - yon * 8, 1), round((ay + ey) / 2 - 9, 1), str(u), TURUNCU)]
g.append(yz(bx + 4 * B, ay + 42, '✗ 3 + 4 &lt; 8 : uçlar birleşmez', KIRMIZI))
S10 = svg(580, 158, g).replace('viewBox="0 0 580 158"', 'viewBox="0 40 580 158"').replace('width="580"', 'width="624"').replace('height="158"', 'height="170"')
s = [t for t in (3, 8) if ucgen(3, 8, t)]; assert s == [8] and 3 + 8 + 8 == 19
s = [(a, b) for a in range(1, 11) for b in range(1, 11) if 2 * a + b == 11 and ucgen(a, a, b)]
assert len(s) == 3
B10 = kutu(10, 'Üçgen Eşitsizliği', 'Her kenar, diğer iki kenarın toplamından küçük, farklarının mutlak değerinden büyüktür.',
    formul('|a − b| &lt; c &lt; a + b') + S10,
    ornek(1, 'İkizkenar bir üçgenin iki kenarı 3 cm ve 8 cm’dir. Çevresi kaç cm’dir?',
          ['3, 3, 8 olmaz: 3 + 3 &lt; 8', 'Kenarlar 3, 8, 8'], '19'),
    ornek(2, 'Kenarları tam sayı, çevresi 11 olan kaç farklı ikizkenar üçgen çizilir?',
          ['a, a, 11 − 2a: 2a &gt; 11 − 2a &gt; 0', 'a = 3, 4, 5'], '3'),
    hata('Kenarlar 3, 5, 8', 'Üçgen olur.', 'Olmaz: 3 + 5 = 8'))

yaz(D, PID, 'Basit Eşitsizlikler', 'Basit Eşitsizlikler – Konu Özeti',
    ['Aralıklar', 'Eşitsizlik özellikleri', 'Birinci derece eşitsizlikler', 'Tam sayı değerleri', 'Aralıklarla işlemler',
     'Kare ve işaret', 'Eşitsizlik problemleri', 'Üçgen eşitsizliği'],
    '', 'BASİT EŞİTSİZLİKLER', [[B1, B2], [B3, B4], [B5, B6], [B7, B8], [B9, B10]], sinav='TYT')
