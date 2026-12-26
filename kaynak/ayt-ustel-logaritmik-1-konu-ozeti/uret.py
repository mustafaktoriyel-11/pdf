"""AYT Üstel–Logaritmik 1 konu özeti (mavi tema, 8 konu, 8 sayfa: yeni düzen). Kullanım: python3 uret.py  ->  konu-ozeti.html"""
import os, sys
from math import log, log10, e, sqrt, exp
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.dont_write_bytecode = True
from ayt_ozet import *

# ---------- yeni düzen: kutular önce parça olarak tutulur, her biri ayrı sayfa olur ----------
import ayt_ozet as _A
from ozet_yeni import neden, denemeler, sik_hata, yaz_ozet


def hata(durum, yanlis, dogru):
    return (durum, yanlis, dogru)


def kutu(*p):
    return p


def sayfa(parca, ek):
    no, ad, kural, ust, o1, o2, (durum, yanlis, dogru) = parca
    nd, gerekce, sorular = ek
    return _A.kutu(no, ad, kural, ust + neden(nd), o1, o2, denemeler(*sorular) + sik_hata(durum, gerekce, yanlis, dogru))


PID = 'ayt-ustel-logaritmik-1-konu-ozeti'
lg = lambda a, x: log(x) / log(a)


def s(t):
    """üs"""
    return f'<sup>{t}</sup>'


def lb(a):
    return f'log<sub>{a}</sub>'


_formul = formul


def formul(*f):
    """Üs/alt simgeler ayrı flex öğesine bölünmesin diye her formül tek span içinde."""
    return _formul(*(f'<span>{x}</span>' for x in f))


def yandan(formuller, svg):
    return f'<div class="yandan">{formul(*formuller)}{svg}</div>'


# ================= 1. Üstel fonksiyon =================
g = Graf(-4.6, 4.6, -.5, 6, 34, 18)
g.egri(lambda x: 2 ** x, -4.4, 2.5)
g.egri(lambda x: .5 ** x, -2.5, 4.4, TURUNCU)
g.nokta(0, 1, LACIVERT)
g.yazi(1.05, 1, '(0, 1)', LACIVERT, 12, 'start', dy=-1)
g.yazi(2.2, 2 ** 2.2, 'a &gt; 1', MAVI, 13, 'start', dx=10, dy=4)
g.yazi(-2.2, 2 ** 2.2, '0 &lt; a &lt; 1', TURUNCU, 13, 'end', dx=-10, dy=4)
G1 = g.svg()

f = lambda x: 5 ** x
assert f(1 + 2) - f(1 + 1) == 100
assert min(m for m in range(-20, 40) if (2 / 3) ** m < (2 / 3) ** 4) == 5
B1 = kutu(1, 'Üstel Fonksiyon', 'x üsteyse fonksiyon üsteldir: 2ˣ üstel fonksiyondur, x² değildir.',
    yandan((f'f(x) = a{s("x")}, a &gt; 0, a ≠ 1', 'a &gt; 1 artan, 0 &lt; a &lt; 1 azalan',
            'Görüntü (0, ∞): x’i kesmez'), G1),
    ornek(1, f'f(x) = 5{s("x")} ve f(x + 2) − f(x + 1) = 100 ise x kaçtır?',
          [f'5{s("x+1")} · (5 − 1) = 100', f'5{s("x+1")} = 25'], 'x = 1'),
    ornek(2, f'({kesir(2, 3)}){s("m")} &lt; ({kesir(2, 3)}){s("4")} ise en küçük m tam sayısı kaçtır?',
          ['Taban 1’den küçük: yön değişir.', 'm &gt; 4'], '5'),
    hata(f'f(x) = (0,9){s("x")} fonksiyonu', 'Taban pozitif, artan', 'Taban 1’den küçük, azalan'))

# ================= 2. Öteleme ve asimptot =================
H, K = 2, 2.5
g = Graf(-3.3, 4.8, -.5, 6.1, 40, 18)
g.egri(lambda x: 2 ** x, -3.2, 2.5, GRI, 1.8)
g.egri(lambda x: 2 ** (x - H) + K, -3.2, 3.8)
g.cizgi_px(g.X(-3.3), g.Y(K), g.X(4.8), g.Y(K), TURUNCU, 1.6, True)
g.yazi(4.6, K, 'y = k', TURUNCU, 12, 'end', dy=16)
g.nokta(0, 1, GRI); g.nokta(H, 1 + K)
g.parca((0, 1), (H, 1), LACIVERT, 1.4, True); g.parca((H, 1), (H, 1 + K), LACIVERT, 1.4, True)
assert 2 ** (H - H) + K == 1 + K
g.yazi(1.35, 1, 'h', LACIVERT, 13, dy=-5, egik=True)
g.yazi(H, 3, 'k', LACIVERT, 13, 'start', dx=7, dy=6, egik=True)
g.yazi(1.9, 2 ** 1.9, f'y = aˣ', GRI, 12, 'end', dx=-8)
g.yazi(3.8, 2 ** (3.8 - H) + K, 'f', MAVI, 14, 'start', dx=7, dy=6, egik=True)
G2 = g.svg()

gg = lambda x: 5 ** (x + 3) - 4
assert gg(0) == 121
fz = lambda x: 2 ** (x + 3) - 5
assert fz(-30) > -5 and abs(fz(-30) + 5) < 1e-6
B2 = kutu(2, 'Öteleme ve Asimptot', 'aˣ grafiği h birim sağa, k birim yukarı kayar (h, k &gt; 0).',
    yandan((f'f(x) = a{s("x−h")} + k', 'Yatay asimptot y = k', 'Görüntü kümesi (k, ∞)',
            'Kesim: f(x) = 0 ve f(0)'), G2),
    ornek(1, f'y = 5{s("x")} grafiği 3 birim sola, 4 birim aşağı ötelenirse y eksenini hangi ordinatta keser?',
          [f'g(x) = 5{s("x+3")} − 4', 'g(0) = 125 − 4'], '121'),
    ornek(2, f'f(x) = 2{s("x+3")} − 5 fonksiyonunun görüntü kümesinde olmayan en büyük tam sayı kaçtır?',
          [f'2{s("x+3")} &gt; 0 olduğundan f(x) &gt; −5', 'Görüntü kümesi (−5, ∞)'], '−5'),
    hata(f'y = 3{s("x+2")} − 1', '2 sağa, asimptot y = 2', '2 sola, asimptot y = −1'))

# ================= 3. Logaritmanın tanımı =================
def lgraf(a, ad):
    g = Graf(-.7, 5.6, -2.7, 2.9, 34, 25)
    x0, x1 = (a ** -2.6, 5.2) if a > 1 else (a ** 2.6, 5.2)
    # düşey asimptota yakın kısım için sık örnekleme
    xs = [x0 * (x1 / x0) ** (i / 120) for i in range(121)]
    assert all(-2.7 <= lg(a, x) <= 2.9 for x in xs)
    g.g.append('<path d="M' + 'L'.join(f'{g.X(x)} {g.Y(lg(a, x))}' for x in xs)
               + f'" fill="none" stroke="{MAVI if a > 1 else TURUNCU}" stroke-width="2.4"/>')
    g.nokta(1, 0, LACIVERT); g.nokta(a, 1, LACIVERT)
    g.kilavuz(a, 1); g.isaret_x(a, 'a')
    if a > 1:
        g.yazi(1, 0, '1', '#222', 12, 'start', dx=4, dy=16)
    else:
        g.yazi(1, 0, '1', '#222', 12, 'start', dx=3, dy=-9)
    g.cizgi_px(g.X(0), g.Y(1), g.X(a), g.Y(1), GRI, 1, True)
    g.isaret_y(1)
    g.yazi(3.6, lg(a, 3.6), ad, MAVI if a > 1 else TURUNCU, 12, dy=-12 if a > 1 else 20)
    return g.svg()

assert yakin(4 ** 1.5, 8) and yakin(lg(4, 8), 1.5)
assert 2 ** 5 < 40 < 2 ** 6
B3 = kutu(3, 'Logaritmanın Tanımı', f'{lb("a")} b: “a’nın kaçıncı kuvveti b eder?” (log x: taban 10)',
    formul(f'a{s("c")} = b ⇔ {lb("a")} b = c', 'a &gt; 0, a ≠ 1, b &gt; 0', f'{lb("a")} 1 = 0, {lb("a")} a = 1')
    + yanyana((lgraf(2, 'a &gt; 1'), 'artan, x = 0 düşey asimptot'),
              (lgraf(.5, '0 &lt; a &lt; 1'), 'azalan, x = 0 düşey asimptot'))
    + f'<div class="kural">{lb("a")} x ile a{s("x")} grafikleri y = x’e göre simetrik. İç içe logu dıştan içe çöz.</div>',
    ornek(1, f'{lb("a")} 8 = {kesir(3, 2)} ise a kaçtır?',
          [f'a{s("3/2")} = 8', f'a = 8{s("2/3")}'], 'a = 4'),
    ornek(2, f'{lb(2)} 40 hangi ardışık iki tam sayı arasındadır?',
          ['32 &lt; 40 &lt; 64', f'2{s(5)} &lt; 40 &lt; 2{s(6)}'], '5 ile 6'),
    hata(f'{lb(7)} 1 kaçtır?', '1', '0'))

# ================= 4. Tanım kümesi =================
tb = ('<table class="tb"><tr><th>İfade</th><th>Koşul</th></tr>'
      f'<tr><td>{lb("a")} f(x)</td><td><b>f(x) &gt; 0</b></td></tr>'
      f'<tr><td>{lb("g(x)")} f(x)</td><td><b>f(x) &gt; 0, g(x) &gt; 0, g(x) ≠ 1</b></td></tr>'
      '<tr><td>Log bir paydadaysa</td><td><b>ayrıca payda ≠ 0</b></td></tr>'
      '<tr><td>Log bir kökün içindeyse (çift dereceli)</td><td><b>ayrıca kök içi ≥ 0</b></td></tr></table>')
ok1 = lambda x: x - 2 >= 0 and 6 - x > 0
ok2 = lambda x: x - 4 > 0 and abs(x - 5) > 1e-9
for i in range(-200, 201):
    x = i / 10
    assert ok1(x) == (2 <= x < 6) and ok2(x) == (x > 4 and x != 5)
B4 = kutu(4, 'Tanım Kümesi', 'Her koşulu ayrı çöz, cevap koşulların ortak kısmıdır.', tb,
    ornek(1, f'f(x) = {kok("x − 2")} + log(6 − x) fonksiyonunun tanım kümesi nedir?',
          ['x − 2 ≥ 0 ve 6 − x &gt; 0', 'x ≥ 2 ve x &lt; 6'], '[2, 6)'),
    ornek(2, f'f(x) = {kesir(1, lb(3) + " (x − 4)")} fonksiyonunun tanım kümesi nedir?',
          ['İçi: x &gt; 4', f'Payda: {lb(3)} (x − 4) ≠ 0, x ≠ 5'], '(4, ∞) − {5}'),
    hata(f'{lb("x")} 8 ne zaman tanımlı?', 'x &gt; 0', 'x &gt; 0 ve x ≠ 1'))

# ================= 5. Logaritma özellikleri =================
oz = ('<table class="tb">'
      f'<tr><th>{lb("a")} (x · y)</th><td><b>{lb("a")} x + {lb("a")} y</b></td>'
      f'<th>{lb("a")} {kesir("x", "y")}</th><td><b>{lb("a")} x − {lb("a")} y</b></td></tr>'
      f'<tr><th>{lb("a")} x{s("n")}</th><td><b>n · {lb("a")} x</b></td>'
      f'<th>{lb("a<sup>m</sup>")} x{s("n")}</th><td><b>{kesir("n", "m")} · {lb("a")} x</b></td></tr>'
      f'<tr><th>a{s("log<sub>a</sub> x")}</th><td colspan="3"><b>x</b></td></tr></table>'
      '<div class="kural">a &gt; 0, a ≠ 1, x &gt; 0, y &gt; 0, m ≠ 0</div>')
for a, x, y, n, m in ((2, 3., 7., 4, 3), (5, .4, 9., -2, 5)):
    assert yakin(lg(a, x * y), lg(a, x) + lg(a, y)) and yakin(lg(a, x / y), lg(a, x) - lg(a, y))
    assert yakin(lg(a ** m, x ** n), n / m * lg(a, x)) and yakin(a ** lg(a, x), x)
assert yakin(lg(5, 9) + lg(5, 4), lg(5, 36))
assert yakin(lg(9, 27 ** 4), 6)
B5 = kutu(5, 'Logaritma Özellikleri', 'Çarpım toplama, bölüm farka, üs çarpana dönüşür. Sayıları asal çarpanlarına ayır.', oz,
    ornek(1, f'{lb(5)} x + {lb(5)} 4 = {lb(5)} 36 ise x kaçtır?',
          [f'{lb(5)} (4x) = {lb(5)} 36', '4x = 36'], 'x = 9'),
    ornek(2, f'x &gt; 0 ve {lb(9)} x{s(4)} = 6 ise x kaçtır?',
          [f'{lb("3<sup>2</sup>")} x{s(4)} = 2 · {lb(3)} x = 6', f'{lb(3)} x = 3'], 'x = 27'),
    hata('log (2 + 8) kaçtır?', 'log 2 + log 8', 'log 10 = 1'))

# ================= 6. Taban değiştirme =================
g = Graf(-.6, 7.3, -2.6, 3.4, 36, 30)
for a, renk in ((2, MAVI), (3, TURUNCU), (5, YESIL)):
    xs = [.2 + (6.3 - .2) * (i / 160) ** 2 for i in range(161)]
    assert all(-2.6 <= lg(a, x) <= 3.4 for x in xs)
    g.g.append('<path d="M' + 'L'.join(f'{g.X(x)} {g.Y(lg(a, x))}' for x in xs)
               + f'" fill="none" stroke="{renk}" stroke-width="2.2"/>')
    g.yazi(6.3, lg(a, 6.3), f'log<tspan font-size="9" dy="3">{a}</tspan><tspan dy="-3"> x</tspan>',
           renk, 12, 'start', dx=6, dy={2: 4, 3: 1, 5: 7}[a])
g.nokta(1, 0, LACIVERT)
g.yazi(1, 0, '1', '#222', 12, 'start', dx=3, dy=15)
G6 = g.svg()

assert yakin(1 / lg(4, 36) + 1 / lg(9, 36), 1)
assert yakin(lg(2, 16) + lg(4, 16), 6)
for x in (1.5, 4, 9): assert lg(2, x) > lg(3, x) > lg(5, x)
for x in (.3, .8): assert lg(2, x) < lg(3, x) < lg(5, x)
B6 = kutu(6, 'Taban Değiştirme', 'Tabanlar 1’den büyükken: x &gt; 1’de büyük tabanlı log küçük, 0 &lt; x &lt; 1’de büyüktür.',
    yandan((f'{lb("a")} b = {kesir("log b", "log a")}', f'{lb("a")} b = {kesir(1, lb("b") + " a")} (b ≠ 1)',
            f'{lb("a")} b · {lb("b")} c = {lb("a")} c'), G6)
    + '<div class="kural">Her logaritmada taban pozitif ve 1’den farklı, içi pozitif.</div>',
    ornek(1, f'{kesir(1, lb(4) + " 36")} + {kesir(1, lb(9) + " 36")} toplamı kaçtır?',
          [f'{lb(36)} 4 + {lb(36)} 9', f'= {lb(36)} 36'], '1'),
    ornek(2, f'{lb(2)} x + {lb(4)} x = 6 ise x kaçtır?',
          [f'{lb(2)} x + {kesir(1, 2)} · {lb(2)} x = 6', f'{lb(2)} x = 4'], 'x = 16'),
    hata(f'{lb(3)} 7 ifadesini çevir', kesir('log 3', 'log 7'), kesir('log 7', 'log 3')))

# ================= 7. e sayısı ve ln =================
g = Graf(-3.2, 4.6, -2.8, 4.6, 31, 31)
g.egri(exp, -3.1, 1.5)
g.egri(log, exp(-2.7), 4.4, TURUNCU)
g.parca((-2.5, -2.5), (4.2, 4.2), GRI, 1.3, True)
g.nokta(0, 1); g.nokta(1, 0, TURUNCU)
g.yazi(0, 1, '1', '#222', 12, 'end', dx=-8, dy=-4)
g.yazi(1, 0, '1', '#222', 12, 'start', dx=3, dy=16)
g.yazi(1.3, exp(1.3), 'eˣ', MAVI, 14, 'end', dx=-9)
g.yazi(4, log(4), 'ln x', TURUNCU, 14, dy=22)
g.yazi(4.2, 4.2, 'y = x', GRI, 12, 'end', dx=-12)
G7 = g.svg()

assert yakin(exp(2 * log(3) + log(2)), 18)
r = .69 / 5
assert yakin(r, .138) and abs(exp(5 * r) - 2) < .01
B7 = kutu(7, 'e Sayısı ve ln', 'ln, tabanı e ≈ 2,718 olan logaritmadır; log özellikleri aynen geçerlidir.',
    yandan(('ln x = log<sub>e</sub> x', 'ln e = 1, ln 1 = 0', f'e{s("ln x")} = x (x &gt; 0)', f'ln e{s("x")} = x',
            f'Sürekli faiz: A = P · e{s("rt")}'), G7)
    + '<div class="kural">P: ana para, r: yıllık oran, t: yıl. eˣ ile ln x, y = x’e göre simetriktir.</div>',
    ornek(1, f'e{s("2 ln 3 + ln 2")} kaçtır?',
          [f'e{s("ln 9")} · e{s("ln 2")}', '= 9 · 2'], '18'),
    ornek(2, 'Sürekli bileşik faizle para 5 yılda 2 katına çıkıyor. ln 2 ≈ 0,69 ise yıllık faiz yaklaşık yüzde kaçtır?',
          [f'e{s("5r")} = 2, 5r = ln 2', 'r ≈ 0,138'], '% 13,8'),
    hata('ln 10 kaçtır?', '1 (log 10 gibi)', 'yaklaşık 2,30'))

# ================= 8. Ters fonksiyon ve basamak =================
bt = ('<table class="tb"><tr><th>N</th><td>1 ≤ N &lt; 10</td><td>10 ≤ N &lt; 100</td><td>100 ≤ N &lt; 1000</td>'
      '<td>10ᵏ ≤ N &lt; 10ᵏ⁺¹</td></tr>'
      '<tr><th>log N</th><td>0, …</td><td>1, …</td><td>2, …</td><td>k, …</td></tr>'
      '<tr><th>Basamak</th><td><b>1</b></td><td><b>2</b></td><td><b>3</b></td><td><b>k + 1</b></td></tr></table>')
fi = lambda x: lg(3, x + 2) - 1
ft = lambda x: 3 ** (x + 1) - 2
assert all(yakin(fi(ft(x)), x) for x in (-2, 0, 1.5))
assert [n for n in range(1, 60) if len(str(4 ** n)) == 7] == [10, 11]
assert 6 / .602 > 9 and 7 / .602 < 12 and all(int(n * .602) + 1 == len(str(4 ** n)) for n in range(8, 14))
B8 = kutu(8, 'Ters Fonksiyon ve Basamak', f'Ters için x’i yalnız bırak, sonra x ile y’yi değiştir. f⁻¹(x), {kesir(1, "f(x)")} değildir.',
    formul(f'y = a{s("x")} ⇔ x = {lb("a")} y', 'Basamak sayısı = [log N] + 1')
    + '<div class="kural">N pozitif tam sayı, [log N]: log N’nin tam kısmı</div>' + bt,
    ornek(1, f'f(x) = {lb(3)} (x + 2) − 1 ise f⁻¹(x) nedir?',
          [f'y + 1 = {lb(3)} (x + 2)', f'x = 3{s("y+1")} − 2'], f'f⁻¹(x) = 3{s("x+1")} − 2'),
    ornek(2, f'log 2 ≈ 0,301 ise 4{s("n")} sayısı kaç farklı n doğal sayısı için 7 basamaklıdır?',
          ['6 ≤ n · 0,602 &lt; 7', 'n = 10, 11'], '2'),
    hata('N pozitif tam sayı, log N ≈ 8,3 ise N', '8 basamaklı', '9 basamaklı'))


# ---------- yeni düzen: Neden?, Sen dene, sık hata gerekçesi ----------
assert 3 ** 2 + 3 ** 0 == 10 and 2 ** (4 + 1) == 32 and min(a for a in range(-20, 21) if a - 2 > 1) == 4
assert yakin(3 ** (0 - 1) - 2, -5 / 3) and [k for k in range(-20, 21) if 2 ** (3 - 1) + k == 1] == [-3]
assert yakin(lg(2, 32), 5) and yakin(lg(3, 10 - 1), 2) and yakin(lg(2, lg(3, 9)), 1)
assert len([x for x in range(-20, 21) if 9 - x * x > 0]) == 5
assert [x for x in range(-20, 21) if x - 1 > 0 and x - 1 != 1 and 7 - x > 0] == [3, 4, 5, 6]
assert yakin(lg(6, 4) + lg(6, 9), 2) and yakin(lg(2, 48) - lg(2, 3), 4) and yakin(log10(12), 2 * log10(2) + log10(3))
assert yakin(lg(2, 5) * lg(5, 8), 3) and yakin(lg(9, 27), 1.5) and yakin(lg(6, 12), (2 + lg(2, 3)) / (1 + lg(2, 3)))
assert yakin(log(e ** 3), 3) and yakin(log(1), 0) and yakin(exp(log(3)) + log(sqrt(e)), 3.5)
assert int(4.7) + 1 == 5 and len(str(2 ** 20)) == 7

EK = [
 ('1’den büyük bir tabanla her çarpışta değer büyür; 0 ile 1 arasındaki bir tabanla her çarpışta küçülür.',
  'Artan olmak tabanın pozitifliğine değil, 1’den büyük olmasına bağlıdır.',
  [(f"f(x) = 3{s('x')} ise f(2) + f(0) kaçtır?", '10'),
   (f"2{s('x+1')} = 32 ise x kaçtır?", '4'),
   (f"f(x) = (a − 2){s('x')} artan üstel fonksiyon ise a’nın en küçük tam sayı değeri kaçtır?", '4')]),
 ('x yerine x − h yazmak grafiği h birim sağa kaydırır; k eklemek bütün noktaları ve asimptotu k kadar yukarı taşır.',
  'x + 2 = 0 için x = −2: sola gider. Asimptotu dışarıdaki sayı verir.',
  [(f"y = 2{s('x')} + 3 fonksiyonunun yatay asimptotu nedir?", 'y = 3'),
   (f"y = 3{s('x−1')} − 2 grafiği y eksenini hangi ordinatta keser?", '−' + kesir(5, 3)),
   (f"f(x) = 2{s('x−1')} + k grafiği (3, 1) noktasından geçiyorsa k kaçtır?", '−3')]),
 ('Logaritma üssü sorar, yani üstel fonksiyonun tersidir. Pozitif bir tabanın hiçbir kuvveti 0 ya da negatif olmadığı için b &gt; 0’dır.',
  'a⁰ = 1 olduğundan 1’in logaritması her tabanda 0’dır.',
  [(f"{lb(2)} 32 kaçtır?", '5'),
   (f"{lb(3)} (x − 1) = 2 ise x kaçtır?", '10'),
   (f"{lb(2)} ({lb(3)} x) = 1 ise x kaçtır?", '9')]),
 ('Üstel ifadeler hep pozitif olduğundan logaritmanın içi pozitiftir; taban 1 olsaydı her kuvveti yine 1 olurdu.',
  'Taban 1 olamaz.',
  [('f(x) = log(x − 5) fonksiyonunun tanım kümesi nedir?', '(5, ∞)'),
   (f"f(x) = {lb(2)} (9 − x²) fonksiyonunun tanım kümesinde kaç tam sayı vardır?", '5'),
   (f"f(x) = {lb('x − 1')} (7 − x) fonksiyonunun tanım kümesinde kaç tam sayı vardır?", '4')]),
 ('Logaritma bir üstür: aynı tabanlı kuvvetler çarpılırken üsler toplandığı için logaritmalar da toplanır.',
  'Toplamın logaritması ayrılmaz; ayrılan, çarpımın logaritmasıdır.',
  [(f"{lb(6)} 4 + {lb(6)} 9 kaçtır?", '2'),
   (f"{lb(2)} 48 − {lb(2)} 3 kaçtır?", '4'),
   ('log 2 = a ve log 3 = b ise log 12’nin a ve b türünden eşiti nedir?', '2a + b')]),
 (f"a{s('x')} = b eşitliğinde iki tarafın aynı tabanda logaritmasını alınca x = log b / log a çıkar.",
  'Eski taban paydaya yazılır.',
  [(f"{lb(2)} 5 · {lb(5)} 8 kaçtır?", '3'),
   (f"{lb(9)} 27 kaçtır?", kesir(3, 2)),
   (f"{lb(2)} 3 = a ise {lb(6)} 12’nin a türünden eşiti nedir?", kesir('2 + a', '1 + a'))]),
 ('e sürekli büyümenin doğal tabanıdır; ln x de “e’nin kaçıncı kuvveti x eder?” sorusunun cevabıdır.',
  'ln’nin tabanı 10 değil e’dir.',
  [(f"ln e{s(3)} kaçtır?", '3'),
   ('ln x = 0 ise x kaçtır?', '1'),
   (f"e{s('ln 3')} + ln {kok('e')} kaçtır?", kesir(7, 2))]),
 ('Üstel ile logaritma birbirinin tersidir; log N’nin tam kısmı N’nin 10’un hangi kuvvetleri arasında olduğunu söyler.',
  'Basamak sayısı tam kısmın 1 fazlasıdır.',
  [(f"f(x) = 2{s('x')} ise f⁻¹(x) nedir?", f"{lb(2)} x"),
   ('N pozitif tam sayı ve log N ≈ 4,7 ise N kaç basamaklıdır?', '5'),
   (f"log 2 ≈ 0,301 ise 2{s(20)} sayısı kaç basamaklıdır?", '7')]),
]
assert len(EK) == 8

# ---------- Sen dene şekilleri ----------
def sk_svg(w, h, *ic):
    return f'<svg class="graf" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{"".join(ic)}</svg>'


def sk_l(x1, y1, x2, y2, renk=LACIVERT, k=1.8, kesik=False):
    ek = ' stroke-dasharray="4 3"' if kesik else ''
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{renk}" stroke-width="{k}"{ek}/>'


def sk_t(x, y, m, renk=LACIVERT, boy=12, hiza='middle'):
    return (f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{hiza}" font-family="DejaVu Sans" font-size="{boy}" '
            f'font-weight="700" fill="{renk}">{m}</text>')


def sk_p(d, renk=MAVI, k=2, dolgu='none'):
    return f'<path d="{d}" fill="{dolgu}" stroke="{renk}" stroke-width="{k}" stroke-linejoin="round"/>'


def sk_nokta(x, y, renk=MAVI):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.2" fill="{renk}"/>'


def sk_uc(x, y, r, a):
    import math
    return x + r * math.cos(math.radians(a)), y - r * math.sin(math.radians(a))


def sk_yay(x, y, r, a, b, renk=TURUNCU, k=1.8):
    p, q = sk_uc(x, y, r, a), sk_uc(x, y, r, b)
    return sk_p(f'M{p[0]:.1f} {p[1]:.1f}A{r} {r} 0 {int(b - a > 180)} 0 {q[0]:.1f} {q[1]:.1f}', renk, k)


def sk_koy(i, j, metin, sekil):
    """i. sayfanın j. Sen dene sorusu: metin solda, şekil sağda; cevap değişmez."""
    cevap = EK[i - 1][2][j - 1][1]
    EK[i - 1][2][j - 1] = ('<span style="display:flex;align-items:center;justify-content:space-between;gap:8px">'
                           f'<span style="flex:1">{metin}</span>{sekil}</span>', cevap)

f_ = lambda x: 2 ** (x - 1) - 3
assert f_(3) == 1
g = Graf(-2.6, 3.9, -3.8, 2.6, 24, 17, pay=13)
g.egri(f_, -2.4, 3.3)
g.parca((-2.6, -3), (3.8, -3), TURUNCU, 1.4, True)
g.nokta(3, 1); g.kilavuz(3, 1); g.isaret_x(3); g.isaret_y(1)
g.yazi(3.8, -3, 'y = k', TURUNCU, 11, 'end', dy=-5)
sk_koy(2, 3, f"Şekilde f(x) = 2{s('x−1')} + k grafiği ve asimptotu veriliyor. k kaçtır?", g.svg())

KONU = 'Üstel–Logaritmik 1'
yaz_ozet(D, PID, KONU,
    ['Üstel fonksiyon', 'Öteleme', 'Logaritma tanımı', 'Tanım kümesi', 'Özellikler',
     'Taban değiştirme', 'e ve ln', 'Ters fonksiyon', 'Basamak'],
    [sayfa(b, e) for b, e in zip([B1, B2, B3, B4, B5, B6, B7, B8], EK)], sinav='AYT')

# uzun konu adı başlık kutusuna sığsın: eski özetin başlık biçimi korunur
_yol = os.path.join(D, 'konu-ozeti.html')
_h = open(_yol, encoding='utf-8').read()
_eski = f'<br>{KONU} – Konu Özeti</h1>'
assert _eski in _h
open(_yol, 'w', encoding='utf-8').write(_h.replace(_eski, '<br>' + 'Üstel–Logaritmik 1 – Konu Özeti' + '</h1>'))
