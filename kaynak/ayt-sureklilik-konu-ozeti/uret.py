"""AYT Süreklilik konu özeti (mavi tema, 8 konu, 8 sayfa: yeni düzen). Kullanım: python3 uret.py  ->  konu-ozeti.html"""
import os, sys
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


PID = 'ayt-sureklilik-konu-ozeti'
LIM = lambda: lim('x→a')


def sol(f, a, e=1e-7):
    return f(a - e)


def sag(f, a, e=1e-7):
    return f(a + e)


def y(a, b):
    return yakin(a, b, 1e-4)


def ciz(g):
    return g.svg()


# ================= 1. Süreklilik tanımı =================
g = Graf(-.6, 5.2, -.6, 4.2, 40, 23)
f1 = lambda x: .12 * x * x + 1
g.egri(f1, -.5, 4.9)
g.kilavuz(3, f1(3)); g.cizgi_px(g.X(0), g.Y(f1(3)), g.X(3), g.Y(f1(3)), GRI, 1, True)
g.isaret_x(3, 'a'); g.isaret_y(f1(3), 'f(a)'); g.nokta(3, f1(3))
G1 = ciz(g)

p1 = lambda x: x * x - 2 * x if x < 4 else (9 if x == 4 else 3 * x - 4)
assert y(sol(p1, 4), 8) and y(sag(p1, 4), 8) and p1(4) == 9
assert 2 * 5 - 1 == 9
B1 = kutu(1, 'Süreklilik Tanımı', 'x = a’da üç şart birden sağlanırsa grafik kopmaz.',
    yandan((f"Sürekli ⇔ {LIM()} f(x) = f(a)", '<span style="text-align:left">1) f(a) tanımlı<br>2) Sol limit = sağ limit<br>3) Limit = f(a)</span>'), G1)
    + '<div class="kural" style="font-size:12.5px;line-height:16px">Polinom ve |x| her yerde; rasyonel fonksiyon tanım kümesinde süreklidir.</div>',
    ornek(1, f"f(x) = {parcali(('x² − 2x', 'x &lt; 4'), ('9', 'x = 4'), ('3x − 4', 'x &gt; 4'))} için x = 4’te hangi şart bozulur?",
          ['Sol limit 8, sağ limit 8, f(4) = 9', 'Limit var ama f(4)’e eşit değil.'], '3. şart: süreksiz'),
    ornek(2, f"f sürekli ve {lim('x→3')} [2f(x) − 1] = 9 ise f(3) kaçtır?",
          ['Süreklilikten: 2f(3) − 1 = 9'], 'f(3) = 5'),
    hata(f"{LIM()} f(x) = 6 veriliyor", 'f(a) = 6’dır', 'Süreklilik yoksa bilinmez'))

# ================= 2. Grafikte süreklilik =================
def fg(x):
    if x < -2: return x + 3
    if x == -2: return 3
    if x < 1: return -x - 1
    if x <= 3: return .5 * x + 1.5
    return -x + 6

assert y(sol(fg, -2), 1) and y(sag(fg, -2), 1) and fg(-2) == 3
assert y(sol(fg, 1), -2) and y(sag(fg, 1), 2) and fg(1) == 2
assert y(sol(fg, 3), 3) and y(sag(fg, 3), 3) and fg(3) == 3
g = Graf(-4.6, 5.8, -2.6, 3.5, 42, 18)
for p, q in (((-4, -1), (-2, 1)), ((-2, 1), (1, -2)), ((1, 2), (3, 3)), ((3, 3), (5, 1))):
    g.parca(p, q)
for x, yy in ((-4, -1), (-2, 1), (1, -2), (1, 2), (3, 3), (5, 1)):
    g.cizgi_px(g.X(x), g.Y(0), g.X(x), g.Y(yy), GRI, 1, True)
for yy, x in ((2, 1), (1, -2), (-2, 1)):
    g.cizgi_px(g.X(0), g.Y(yy), g.X(x), g.Y(yy), GRI, 1, True)
g.cizgi_px(g.X(0), g.Y(3), g.X(3), g.Y(3), GRI, 1, True)
g.cizgi_px(g.X(-2), g.Y(1), g.X(-2), g.Y(3), GRI, 1, True)
g.isaret_x(-4, ust=True); g.isaret_x(-2); g.isaret_x(1, ' '); g.yazi(1, 0, '1', '#222', 12, 'end', dx=-4, dy=16); g.isaret_x(3); g.isaret_x(5)
g.isaret_y(-2); g.isaret_y(1, sag=True); g.isaret_y(2); g.isaret_y(3)
g.nokta(-4, -1); g.nokta(-2, 1, bos=True); g.nokta(-2, 3); g.nokta(1, -2, bos=True); g.nokta(1, 2)
g.nokta(5, 1)
g.yazi(4.3, 2.3, 'y = f(x)', MAVI, 13, 'start')
G2 = ciz(g)
B2 = kutu(2, 'Grafikte Süreklilik', 'Kalemi kaldırdığın yer süreksizliktir. Dolu nokta f(a)’dır.',
    G2,
    ornek(1, 'Limiti olup süreksiz olduğu x kaçtır?',
          ['x = −2: iki yandan limit 1', 'f(−2) = 3, eşit değil.'], 'x = −2'),
    ornek(2, 'f, x = 3’te sürekli midir?',
          ['Sol limit = sağ limit = 3', 'f(3) = 3'], 'Süreklidir.'),
    hata('Sivri köşe (x = 3)', 'Süreksiz', 'Kopma yok, sürekli'))

# ================= 3. Süreksizlik türleri =================
def kg():
    return Graf(-1.2, 4.2, -.6, 5, 34, 21)

g = kg(); g.egri(lambda x: .6 * x + 1, -1, 4); g.kilavuz(2, 3.6); g.isaret_x(2, 'a')
g.nokta(2, 2.2, bos=True); g.nokta(2, 3.6); Ga = ciz(g)
g = kg(); g.egri(lambda x: .4 * x + .8, -1, 2); g.egri(lambda x: .4 * x + 2.8, 2, 4)
g.kilavuz(2, 3.6); g.isaret_x(2, 'a'); g.nokta(2, 1.6, bos=True); g.nokta(2, 3.6); Gb = ciz(g)
g = kg(); h3 = lambda x: .5 / (x - 2) ** 2 + .3
r = (.5 / 4.5) ** .5
g.egri(h3, -1, 2 - r, n=200); g.egri(h3, 2 + r, 4, n=200)
g.cizgi_px(g.X(2), g.Y(0), g.X(2), g.Y(4.9), GRI, 1.2, True); g.isaret_x(2, 'a'); Gc = ciz(g)

q1 = lambda x: x * x + 1 if x < 2 else 8 - x
assert y(sol(q1, 2), 5) and y(sag(q1, 2), 6)
q2 = lambda x: (x + 1) / (x - 3) ** 2
assert sol(q2, 3, 1e-4) > 1e6 and sag(q2, 3, 1e-4) > 1e6
B3 = kutu(3, 'Süreksizlik Türleri', 'Türü limit belirler: Var mı, iki yan aynı mı, sonlu mu?',
    yanyana(*[(s_, f'<span style="display:block;text-align:center">{a_}</span>') for s_, a_ in (
        (Ga, 'Kaldırılabilir<br>limit var, f(a) farklı/yok'),
        (Gb, 'Sıçrama<br>sol limit ≠ sağ limit'),
        (Gc, 'Sonsuz<br>bir yanda bile ±∞'))]),
    ornek(1, f"f(x) = {parcali(('x² + 1', 'x &lt; 2'), ('8 − x', 'x ≥ 2'))} için x = 2’deki süreksizliğin türü nedir?",
          ['Sol limit 5, sağ limit 6'], 'Sıçrama'),
    ornek(2, f"f(x) = {kesir('x + 1', '(x − 3)²')} için x = 3’teki süreksizliğin türü nedir?",
          ['Pay 4’e, payda 0⁺’ya gider.', f"{lim('x→3')} f(x) = +∞"], 'Sonsuz'),
    hata('Limit +∞ çıktı', 'Limit var, kaldırılabilir', 'Sonsuz süreksizlik'))

# ================= 4. Rasyonel fonksiyonlar =================
fr = lambda x: (x - 2) / (x * x - x - 2)
assert all(y(fr(x), 1 / (x + 1)) for x in (-3, 0, 1, 4)) and y(sag(fr, 2), 1 / 3)
g = Graf(-4.2, 4.6, -3.4, 3.4, 27, 18)
fc = lambda x: 1 / (x + 1)
g.egri(fc, -4.1, -1 - 1 / 3.3, n=200); g.egri(fc, -1 + 1 / 3.3, 4.4, n=200)
g.cizgi_px(g.X(-1), g.Y(-3.4), g.X(-1), g.Y(3.4), GRI, 1.2, True)
g.kilavuz(2, 1 / 3); g.isaret_x(-1, ' '); g.yazi(-1, 0, '−1', '#222', 12, 'end', dx=-4, dy=16); g.isaret_x(2); g.nokta(2, 1 / 3, bos=True)
g.yazi(-1, 3, 'sonsuz', TURUNCU, 12, 'end', dx=-6)
g.yazi(2, 1 / 3, 'delik', TURUNCU, 12, dy=-12)
G4 = ciz(g)

assert [k for k in range(-20, 21) if k * k - 36 < 0] == list(range(-5, 6))
den = lambda x: x ** 3 - 9 * x
assert [n for n in range(-10, 11) if den(n) == 0] == [-3, 0, 3]
f42 = lambda x: (x + 3) / den(x)
assert y(sol(f42, -3), 1 / 18) and y(sag(f42, -3), 1 / 18) and abs(sag(f42, 0)) > 1e5 and abs(sag(f42, 3)) > 1e5
tablo = (f'<table class="tb"><tr><th>x = a’da (Q(a) = 0)</th><th>Tür</th></tr>'
         '<tr><td>P(a) ≠ 0</td><td><b>Sonsuz</b></td></tr>'
         '<tr><td>P(a) = 0, sadeleşince payda ≠ 0</td><td><b>Kaldırılabilir</b></td></tr>'
         '<tr><td>P(a) = 0, sadeleşince payda yine 0</td><td><b>Sonsuz</b></td></tr></table>')
B4 = kutu(4, 'Rasyonel Fonksiyonlar', f"f(x) = {kesir('P(x)', 'Q(x)')} paydayı sıfır yapan her x’te süreksizdir.",
    '<div class="yandan">' + tablo + f'<div>{G4}<div class="kural" style="font-size:12.5px">y = {kesir("x − 2", "x² − x − 2")}</div></div></div>'
    + formul('Paydada Δ &lt; 0 → her yerde sürekli', 'Paydada Δ &gt; 0 → kök toplamı −b/a').replace('class="formul"', 'class="formul" style="font-size:14px"'),
    ornek(1, f"f(x) = {kesir('5x', 'x² + kx + 9')} her gerçel sayıda sürekli ise k kaç tam sayı değeri alır?",
          ['Δ = k² − 36 &lt; 0', '−6 &lt; k &lt; 6'], '11'),
    ornek(2, f"f(x) = {kesir('x + 3', 'x³ − 9x')} kaç noktada süreksizdir? Kaldırılabilir olan hangisi?",
          ['Payda: x(x − 3)(x + 3) = 0', 'x + 3 yalnız x = −3 için sadeleşir.'], '3 nokta; x = −3'),
    hata(f"f(x) = {kesir('x − 4', 'x − 4')}", 'Sadeleşti, sürekli', 'f(4) tanımsız, süreksiz'))

# ================= 5. Parçalı fonksiyon =================
def pg(kop):
    g = Graf(-.6, 5.2, -.6, 4.4, 40, 19)
    g.egri(lambda x: .25 * x * x + .5, 0, 2)
    s = .9 if kop else 0
    g.egri(lambda x: -.5 * x + 2.5 + s, 2, 4.8, TURUNCU)
    g.kilavuz(2, 1.5 + s); g.isaret_x(2, 'a')
    if kop:
        g.nokta(2, 1.5, bos=True); g.nokta(2, 2.4, TURUNCU)
    else:
        g.nokta(2, 1.5)
    g.yazi(1.1, .8, 'g(x)', MAVI, 13, 'end', dy=-12)
    g.yazi(3.8, .6 + s, 'k(x)', TURUNCU, 13, dy=-6)
    return ciz(g)

assert y(.25 * 4 + .5, -.5 * 2 + 2.5)
assert sorted(a for a in range(-20, 21) if a * a == 5 * a - 6) == [2, 3]
q5 = lambda x: 2 * x + 5 if x < -1 else (x * x if x < 2 else 6 - x)
assert y(sol(q5, -1), 3) and y(sag(q5, -1), 1) and y(sol(q5, 2), 4) and y(sag(q5, 2), 4)
B5 = kutu(5, 'Parçalı Fonksiyonda Süreklilik', 'Kuralın değiştiği her noktayı ayrı incele.',
    formul('sol limit = f(a) = sağ limit', 'İki bilinmeyen → iki denklem')
    + yanyana((pg(False), f'{VAR} Parçalar buluşuyor'), (pg(True), f'{YOK} Parçalar kopuk')),
    ornek(1, f"f(x) = {parcali(('x²', 'x ≤ a'), ('5x − 6', 'x &gt; a'))} her yerde sürekli ise a’nın alabileceği değerler toplamı kaçtır?",
          ['a² = 5a − 6', 'a = 2 veya a = 3'], '5'),
    ornek(2, f"f(x) = {parcali(('2x + 5', 'x &lt; −1'), ('x²', '−1 ≤ x &lt; 2'), ('6 − x', 'x ≥ 2'))} hangi noktada süreksizdir?",
          ['x = −1: sol 3, sağ 1', 'x = 2: sol 4, sağ 4'], 'x = −1'),
    hata('f(a) ayrı bir değer olarak verilmiş', 'Yalnız iki yanı eşitle', 'f(a)’yı da eşitle'))

# ================= 6. 0/0 ve süreklilik =================
g = Graf(-.7, 5.2, -.6, 4.4, 40, 19)
g.egri(lambda x: .6 * x + 1, -.5, 4.8)
g.kilavuz(3, 2.8); g.cizgi_px(g.X(0), g.Y(2.8), g.X(3), g.Y(2.8), GRI, 1, True)
g.isaret_x(3, 'a'); g.isaret_y(2.8, 'L'); g.nokta(3, 2.8, bos=True)
g.yazi(3, 2.8, 'f(a) = ?', TURUNCU, 13, 'start', dx=9, dy=17)
G6 = ciz(g)
f61 = lambda x: ((x + 6) ** .5 - 3) / (x - 3)
assert y(sol(f61, 3, 1e-6), 1 / 6) and y(sag(f61, 3, 1e-6), 1 / 6)
f62 = lambda x: (x * x - 3 * x - 10) / (x - 5)
assert y(sol(f62, 5), 7) and y(sag(f62, 5), 7)
B6 = kutu(6, '0/0 ve Süreklilik', 'Deliği limit değeriyle doldurursan fonksiyon sürekli olur.',
    yandan((f"f(a) = {LIM()} f(x) = L", 'Payda → 0, limit sonlu<br>⇒ pay → 0'), G6)
    + '<div class="kural" style="font-size:13px">x² − a² = (x − a)(x + a) &nbsp;•&nbsp; x³ − a³ = (x − a)(x² + ax + a²) &nbsp;•&nbsp; Köklü: eşlenik</div>',
    ornek(1, f"f(x) = {parcali((kesir(kok('x+6') + ' − 3', 'x − 3'), 'x ≠ 3'), ('k', 'x = 3'))} x = 3’te sürekli ise k kaçtır?",
          [f"Eşlenik: k = {lim('x→3')} {kesir(1, kok('x+6') + ' + 3')}"], kesir(1, 6)),
    ornek(2, 'f sürekli ve her x için (x − 5) · f(x) = x² − 3x − 10 ise f(5) kaçtır?',
          ['x ≠ 5 için f(x) = x + 2', f"f(5) = {lim('x→5')} (x + 2)"], '7'),
    hata('Payda a’da 0 ama f(a) ayrıca tanımlı', 'Kesin süreksiz', 'f(a) = limit ise sürekli'))

# ================= 7. İşlemler =================
tb7 = ('<table class="tb"><tr><th>f, g x = a’da sürekli</th><th>x = a’da sürekli olan</th></tr>'
       '<tr><td>Koşulsuz</td><td><b>f + g, f − g, f · g, c · f</b></td></tr>'
       f"<tr><td>g(a) ≠ 0 ise</td><td><b>{kesir('f', 'g')}</b></td></tr></table>")
tb7b = ('<table class="tb"><tr><th>Bileşke</th><td>g, a’da ve f, g(a)’da sürekli ⇒ <b>f ∘ g</b>, a’da sürekli</td></tr></table>')
assert (4 + 3 * 2) / 2 == 5
assert [n for n in range(-20, 21) if (n * n - 2 * n - 1) - 7 == 0] == [-2, 4]
B7 = kutu(7, 'Sürekli Fonksiyonlarda İşlemler', 'Sürekli parçalarla işlem yaparsan süreklilik korunur.',
    tb7 + tb7b + formul('sürekli + süreksiz = süreksiz', 'süreksiz + süreksiz: sürekli olabilir').replace('class="formul"', 'class="formul" style="font-size:14px"'),
    ornek(1, f"f, g x = 1’de sürekli, g(1) = 2 ve {lim('x→1')} {kesir('f(x) + 3g(x)', 'g(x)')} = 5 ise f(1) kaçtır?",
          [kesir('f(1) + 6', '2') + ' = 5'], 'f(1) = 4'),
    ornek(2, f"f(x) = {kesir(1, 'x − 7')}, g(x) = x² − 2x − 1 ise f ∘ g hangi noktalarda süreksizdir?",
          [f"(f ∘ g)(x) = {kesir(1, 'x² − 2x − 8')}", '(x − 4)(x + 2) = 0'], 'x = −2 ve x = 4'),
    hata('f ve g süreksiz', 'f + g de süreksiz', 'Sürekli olabilir'))
f71 = lambda x: 1 if x >= 0 else -1          # süreksiz f ve g = −f: toplam sabit 0
assert all(f71(x) + (-f71(x)) == 0 for x in (-1, -1e-9, 0, 1e-9, 2))

# ================= 8. Mutlak değer =================
g = Graf(-1.6, 6.2, -2, 1.9, 40, 25)
g.parca((-1.4, -1), (2.5, -1)); g.parca((2.5, 1), (5.8, 1))
g.kilavuz(2.5, 1); g.cizgi_px(g.X(2.5), g.Y(0), g.X(2.5), g.Y(-1), GRI, 1, True)
g.isaret_x(2.5, ' ')
g.yazi(2.5, 0, 'a', '#222', 13, 'start', dx=6, dy=16)
g.isaret_y(1); g.isaret_y(-1, ' '); g.yazi(0, -1, '−1', '#222', 12, 'start', dx=7, dy=16)
g.nokta(2.5, -1, bos=True); g.nokta(2.5, 1, bos=True)
G8 = ciz(g)
f81 = lambda x: 0 if x == 4 else (x - 4) * abs(x - 4) / (x - 4)
assert y(sol(f81, 4), 0) and y(sag(f81, 4), 0)
for c in (3, 5):
    fc_ = lambda x: (x - c) * abs(x - 4) / (x - 4)
    assert not y(sol(fc_, 4), sag(fc_, 4))
f82 = lambda x: abs(x) / x + abs(x - 3)
assert not y(sol(f82, 0), sag(f82, 0)) and y(sol(f82, 3), sag(f82, 3))
B8 = kutu(8, 'Mutlak Değer ve Sıçrama', 'Mutlak değeri parçalı yaz, iki yanı ayrı incele.',
    formul(f"{kesir('|x − a|', 'x − a')} = {parcali(('1', 'x &gt; a'), ('−1', 'x &lt; a'))}")
    + G8 + '<div class="kural" style="font-size:13px">x = a’da sıçrama: sağ limit − sol limit = 2</div>',
    ornek(1, f"f(x) = (x − c) · {kesir('|x − 4|', 'x − 4')} (x ≠ 4) ve f(4) = 0 veriliyor. f sürekli ise c kaçtır?",
          ['Sol: −(4 − c), sağ: 4 − c', '4 − c = c − 4'], 'c = 4'),
    ornek(2, f"f(x) = {kesir('|x|', 'x')} + |x − 3| kaç noktada süreksizdir?",
          ['|x − 3| her yerde sürekli.', 'Yalnız x = 0’da sıçrama var.'], '1'),
    hata(f"{kesir('|x − a|', 'x − a')} için f(a) = 1 seçildi", 'Artık sürekli', 'Hiçbir f(a) sürekli yapmaz'))


_L = lambda a: lim(f'x→{a}')
EK = [
('Limit, x a’ya yaklaşırken grafiğin gittiği yeri söyler; f(a) ise o noktadaki değerdir. Grafik kopmuyorsa bu ikisi aynı olmalıdır.',
 'Limit tek başına f(a)’yı söylemez; nokta başka bir yerde olabilir.',
 [(f'f, x = 2’de sürekli ve {_L(2)} f(x) = 7 ise f(2) kaçtır?', '7'),
  ('f(x) = x² + 1 (x ≠ 3) ve f(3) = k. f, x = 3’te sürekli ise k kaçtır?', '10'),
  (f'f sürekli, f(2) = 4 ve {_L(2)} [x · f(x) + k] = 11 ise k kaçtır?', '3')]),
('Kalemi kaldırman gereken yerde ya iki yan farklı yere gider ya da nokta başka yerdedir; ikisinde de üç şarttan biri bozulur.',
 'Sivri köşede iki yan aynı noktada buluşur; köşe sürekliliği bozmaz.',
 [('f’nin süreksiz olduğu x değerlerinin toplamı kaçtır?', '6'),
  ('Aynı grafikte limiti olduğu hâlde süreksiz olunan nokta x = a ise (x = a’daki limit) + f(a) kaçtır?', '4'),
  (f'Aynı grafikte {lim("x→4⁺")} f(x) + f(4) + f(5) kaçtır?', '6')]),
('Limit varsa tek bir noktayı doldurmak kopukluğu kapatır; sıçramada ve sonsuzda tek nokta yetmez.',
 '±∞ bir sayı değildir; limit yoktur, delik doldurulamaz.',
 [(f'f(x) = {kesir("x² − 1", "x − 1")} için x = 1’deki süreksizliğin türü nedir?', 'Kaldırılabilir'),
  ('x = 2’deki süreksizliğin türü nedir? (Sağ limit − sol limit) kaçtır?', 'Sıçrama, 2'),
  (f'f(x) = {kesir("x² − 4", "x² − 5x + 6")} için kaldırılabilir süreksizlik x = a’da, sonsuz süreksizlik x = b’de ise a + b kaçtır?', '5')]),
('Polinomlar her yerde sürekli olduğu için bölümde tek sorun paydanın sıfır olmasıdır: sıfıra bölme tanımsızdır.',
 'Sadeleştirme tanım kümesini değiştirmez; x = 4’te payda yine 0 olur.',
 [(f'f(x) = {kesir("x + 1", "x² − 4")} kaç noktada süreksizdir?', '2'),
  (f'f(x) = {kesir(3, "x² − 6x + k")} her gerçel sayıda sürekli ise k en az hangi tam sayıdır?', '10'),
  (f'f(x) = {kesir("x + 5", "x² + ax + b")} yalnız x = 1 ve x = 3’te süreksiz ise a + b kaçtır?', '−1')]),
('Her parça kendi içinde sürekliyse kopma yalnız kuralın değiştiği sınırda olabilir.',
 'f(a) ayrı verildiyse nokta, iki yanın buluştuğu yerde olmayabilir.',
 [(f'f(x) = {parcali(("x + 4", "x ≤ 1"), ("kx", "x &gt; 1"))} sürekli ise k kaçtır?', '5'),
  ('Şekildeki iki parça x = 2’de birleşiyorsa a kaçtır?', '5'),
  (f'f(x) = {parcali(("ax + 1", "x &lt; 1"), ("4", "x = 1"), ("x² + b", "x &gt; 1"))} sürekli ise a + b kaçtır?', '6')]),
('x ≠ a iken f, sadeleşmiş ifadeye eşittir; sürekli olması için f(a) o ifadenin gittiği değeri almalıdır.',
 'Süreklilik f(a) ile limitin eşitliğine bakar; f(a) ayrıca verildiyse paydanın 0 olması sorun olmayabilir.',
 [(f'f(x) = {parcali((kesir("x² − 16", "x − 4"), "x ≠ 4"), ("k", "x = 4"))} sürekli ise k kaçtır?', '8'),
  (f'f(x) = {parcali((kesir("x³ − 8", "x − 2"), "x ≠ 2"), ("k", "x = 2"))} sürekli ise k kaçtır?', '12'),
  (f'f(x) = {parcali((kesir("x² + ax − 6", "x − 2"), "x ≠ 2"), ("b", "x = 2"))} sürekli ise a + b kaçtır?', '6')]),
('Toplamın ve çarpımın limiti, limitlerin toplamı ve çarpımıdır; limitler değerlere eşitse sonuç da süreklidir.',
 'İki sıçrama birbirini götürebilir; toplam sürekli çıkabilir.',
 [(f'f, g x = 2’de sürekli, f(2) = 3 ve g(2) = −1 ise {_L(2)} [f²(x) + 2g(x)] kaçtır?', '7'),
  (f'f(x) = {kesir(1, "x − 2")} ve g(x) = x + 5 ise f ∘ g hangi x değerinde süreksizdir?', 'x = −3'),
  (f'f(x) = {kesir("x + 1", "x² − 9")} ve g(x) = 2x + 1 ise f ∘ g’nin süreksiz olduğu x değerlerinin toplamı kaçtır?', '−1')]),
('Mutlak değerin içi işaret değiştirince kural da değişir; bu yüzden bölüm −1’den 1’e atlar.',
 'İki yan −1 ve 1’e gider; f(a) ne seçilirse seçilsin ikisine birden eşit olamaz.',
 [(f'f(x) = {kesir("|x − 3|", "x − 3")} için x = 3’te (sağ limit − sol limit) kaçtır?', '2'),
  (f'Şekil y = {kesir("|x − a|", "x − a")} + b grafiğidir. a + b kaçtır?', '5'),
  (f'f(x) = (x² − c) · {kesir("|x − 3|", "x − 3")} (x ≠ 3) ve f(3) = 0. f sürekli ise c kaçtır?', '9')]),
]
assert 4 * 2 + 3 == 11 and 3**2 + 1 == 10
assert [x for x in range(-9, 10) if x * x - 4 == 0] == [-2, 2]
assert min(k for k in range(-50, 50) if 36 - 4 * k < 0) == 10
assert all(x * x - 4 * x + 3 == 0 for x in (1, 3)) and -4 + 3 == -1
assert 1 + 4 == 5 and 2 + 3 == 2 * 2 + 1 == 5 and 3 + 1 == 4 and 1 + 3 == 4
assert yakin(((4.000001)**2 - 16) / 1e-6, 8, 1e-3) and yakin(((2.000001)**3 - 8) / 1e-6, 12, 1e-3)
assert 2**2 + 2 * 1 - 6 == 0 and 2 + 3 == 5 and 1 + 5 == 6
assert 3**2 + 2 * -1 == 7 and -3 + 5 == 2 and sum(x for x in range(-20, 21) if (2 * x + 1)**2 == 9) == -1
assert 9 - 9 == 0 and (1 + 2, -1 + 2, 3 + 2) == (3, 1, 5)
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
    import re
    sekil = re.sub(r'viewBox="0 0 ([\d.]+) ([\d.]+)" width="[\d.]+" height="[\d.]+"',
                   lambda m: f'viewBox="-6 -8 {float(m[1]) + 16} {float(m[2]) + 10}" width="{float(m[1]) + 16}" height="{float(m[2]) + 10}"',
                   sekil, count=1)
    cevap = EK[i - 1][2][j - 1][1]
    EK[i - 1][2][j - 1] = ('<span style="display:flex;align-items:center;justify-content:space-between;gap:8px">'
                           f'<span style="flex:1">{metin}</span>{sekil}</span>', cevap)


def sk_g(f, a, b, x0, x1, y0, y1, bx, by, renk=MAVI):
    ys = [f(a + (b - a) * i / 400) for i in range(401)]
    g = Graf(x0, x1, min(y0, min(ys)), max(y1, max(ys)), bx, by, pay=12)
    g.egri(f, a, b, renk)
    return g


_g = sk_g(lambda x: x + 1, 0, 2, -.4, 6.4, -.4, 4.6, 24, 17)
for p, q in (((2, 3), (4, 1)), ((4, 3), (5, 2)), ((5, 2), (6, 3))):
    _g.parca(p, q)
for x, y in ((0, 1), (2, 1), (4, 1), (6, 3)): _g.nokta(x, y)
for x, y in ((2, 3), (4, 3)): _g.nokta(x, y, bos=True)
for x in (2, 4, 5): _g.isaret_x(x)
for y in (1, 2, 3): _g.isaret_y(y)
for x, y in ((2, 3), (4, 3), (5, 2)): _g.kilavuz(x, y)
sk_koy(2, 1, 'f’nin süreksiz olduğu x değerlerinin toplamı kaçtır?', _g.svg())
_g = sk_g(lambda x: .5 * x, 0, 2, -.4, 4.4, -.4, 4.6, 24, 15)
_g.egri(lambda x: .5 * x + 2, 2, 4); _g.nokta(2, 1, bos=True); _g.nokta(2, 3)
_g.kilavuz(2, 1); _g.kilavuz(2, 3); _g.isaret_x(2); _g.isaret_y(1); _g.isaret_y(3)
sk_koy(3, 2, 'x = 2’deki süreksizliğin türü nedir? (Sağ limit − sol limit) kaçtır?', _g.svg())
_g = sk_g(lambda x: x + 1, 0, 2, -.4, 4.6, -.4, 4.2, 24, 16)
_g.egri(lambda x: 5 - x, 2, 4.2, TURUNCU); _g.nokta(2, 3); _g.kilavuz(2, 3); _g.isaret_x(2)
_g.yazi(.7, 2.3, 'x + 1', MAVI, 12, 'end'); _g.yazi(3.3, 2.3, 'a − x', TURUNCU, 12, 'start')
sk_koy(5, 2, 'Şekildeki iki parça x = 2’de birleşiyorsa a kaçtır?', _g.svg())
_g = sk_g(lambda x: 1, 0, 3, -.6, 5.6, -.6, 3.9, 24, 17)
_g.egri(lambda x: 3, 3, 5.4); _g.nokta(3, 1, bos=True); _g.nokta(3, 3, bos=True)
_g.kilavuz(3, 3); _g.isaret_x(3); _g.isaret_y(1); _g.isaret_y(3)
sk_koy(8, 2, f'Şekil y = {kesir("|x − a|", "x − a")} + b grafiğidir. a + b kaçtır?', _g.svg())

# ================= tahta düzeni: anlatım sayfaları =================
import re as _re


def tahta(baslik, *satirlar):
    ic = ''.join(f'<div style="font-size:17px;font-weight:700;color:#111;white-space:nowrap">{a}</div>'
                 f'<div style="font-size:13px;color:var(--mavi);text-align:left">{b}</div>' for a, b in satirlar)
    return ('<div style="align-self:stretch;background:#fff;border:1px solid var(--kenar);border-radius:10px;padding:12px 14px">'
            f'<div style="font-weight:700;color:var(--lacivert);font-size:14px;margin-bottom:10px;text-align:left">{baslik}</div>'
            f'<div style="display:grid;grid-template-columns:auto auto;gap:13px 20px;align-items:center;justify-content:center">{ic}</div></div>')


def tsayfa(no, parca, neden_, pano, ust):
    return (f'<div class="kutu"><div class="bas">{no}. {parca[1]}: Mantığı</div><div class="ic" style="padding:6px 12px;gap:10px;justify-content:space-evenly;align-items:center">'
            f'<div class="kural">{parca[2]}</div>{ust}{pano}'
            f'<div class="kural" style="font-size:13px;font-weight:400;color:#222"><b style="color:var(--mavi)">Neden?</b> {neden_}</div></div></div>')


def adim(no, metin):
    return (f'<div style="display:flex;gap:8px;align-items:baseline;text-align:left"><b style="background:{MAVI};color:#fff;border-radius:50%;width:19px;height:19px;'
            f'display:inline-block;text-align:center;line-height:19px;font-size:12px;flex:none">{no}</b><span>{metin}</span></div>')


def ayt_ornek(baslik, soru, *adimlari):
    return ('<div style="border-top:1px solid var(--kenar);padding:6px 12px;display:flex;flex-direction:column;gap:5px">'
            f'<b class="et">AYT tipi örnek: {baslik}</b><div>{soru}</div>' + ''.join(adim(i, x) for i, x in enumerate(adimlari, 1)) + '</div>')


def soru_sayfa(i, parca, ornek_ayt):
    no, ad, kural, ust, o1, o2, (durum, yanlis, dogru) = parca
    _, gerekce, sorular = EK[i]
    return (f'<div class="kutu"><div class="bas">{no}. {ad}: Sorular</div><div class="ic"><div class="iki" style="border-top:0">{o1}{o2}</div>'
            f'{ornek_ayt}{denemeler(*sorular)}{sik_hata(durum, gerekce, yanlis, dogru)}</div></div>')


def _sade(h):
    return _re.sub(r'<svg.*?</svg>', '', h, flags=_re.S)
_bs = [B1, B2, B3, B4, B5, B6, B7, B8]
_U = [b[3] for b in _bs]
_U[3] = formul('P(a) ≠ 0, Q(a) = 0: sonsuz süreksizlik', 'P(a) = 0, sadeleşince payda ≠ 0: kaldırılabilir', 'Paydada Δ &lt; 0 ise her yerde sürekli')
_U[5] = formul('f(a) = lim f(x) = L', 'Payda → 0, limit sonlu ⇒ pay → 0', 'x² − a² = (x − a)(x + a)', 'x³ − a³ = (x − a)(x² + ax + a²)', 'Köklü: eşlenik')
_l = lim
_P = [
    tahta('f(x) = x² + 1, x = 2', ('f(2) = 5', '1) tanımlı'), (f"sol limit = sağ limit = 5", '2) limit var'), ('limit = f(2)', '3) eşit'), ('x = 2’de sürekli', '')),
    tahta('Grafiğe bakarken', ('dolu nokta', 'f(a) orada'), ('boş nokta', 'o değer alınmıyor'), ('iki yan farklı yükseklik', 'limit yok'), ('delik, limit var', 'yine süreksiz')),
    tahta('Üç örnek', (kesir('x² − 1', 'x − 1') + ', x = 1', 'kaldırılabilir'), (kesir('|x|', 'x') + ', x = 0', 'sıçrama'), (kesir(1, 'x') + ', x = 0', 'sonsuz')),
    tahta(f"f(x) = {kesir('x + 1', 'x² − 5x + 6')}", ('x² − 5x + 6 = 0', 'paydayı sıfırla'), ('(x − 2)(x − 3) = 0', ''), ('x = 2 ve x = 3', 'süreksiz olduğu noktalar')),
    tahta('f(x) = x + a (x &lt; 2), x² (x ≥ 2)', ('sol limit: 2 + a', ''), ('sağ limit ve f(2): 4', ''), ('2 + a = 4, a = 2', 'sürekli olması için')),
    tahta(f"f(x) = {kesir('x² − 9', 'x − 3')} (x ≠ 3), f(3) = k", (f"{_l('x→3')} (x + 3) = 6", 'limit'), ('k = 6', 'deliği doldur')),
    tahta('f(x) = x², g(x) = x − 2', ('f + g ve f · g', 'her yerde sürekli'), (kesir('f', 'g') + ' = ' + kesir('x²', 'x − 2'), 'x = 2’de süreksiz')),
    tahta(f"f(x) = {kesir('|x − 3|', 'x − 3')}", ('sol limit −1', ''), ('sağ limit 1', ''), ('sıçrama: 1 − (−1) = 2', 'hiçbir f(3) kapatmaz')),
]
_A = [
    ayt_ornek('süreklilikten değer', f"f sürekli ve {_l('x→1')} f(x) = 4 ise f(1) + [f(1)]² kaçtır?", 'Sürekli: f(1) = limit = 4', '4 + 16 = <b class="cv">20</b>'),
    ayt_ornek('üç kurallı fonksiyon', 'f(x) = x + 2 (x &lt; 1), 4 (x = 1), 5 − 2x (x &gt; 1) fonksiyonu x = 1’de sürekli midir?', 'Sol: 3, sağ: 3, limit 3', 'f(1) = 4 ≠ 3: <b class="cv">süreksiz</b>'),
    ayt_ornek('türü belirle', f"f(x) = {kesir('x − 2', 'x² − 4')} fonksiyonunun kaldırılabilir süreksiz olduğu noktada limiti kaçtır?", 'x = 2 ve x = −2’de tanımsız', f"x ≠ 2: {kesir(1, 'x + 2')}; x = 2 kaldırılabilir", f"Limit <b class=\"cv\">{kesir(1, 4)}</b>"),
    ayt_ornek('her yerde sürekli', f"f(x) = {kesir(1, 'x² − 4x + k')} her gerçek sayıda sürekli ise k’nin en küçük tam sayı değeri kaçtır?", 'Payda hiç sıfır olmamalı: Δ &lt; 0', '16 − 4k &lt; 0, k &gt; 4', '<b class="cv">k = 5</b>'),
    ayt_ornek('iki bilinmeyen', 'f(x) = ax + 1 (x &lt; 1), 3 (x = 1), x² + b (x &gt; 1) sürekli ise a · b kaçtır?', 'a + 1 = 3, a = 2', '1 + b = 3, b = 2', 'a · b = <b class="cv">4</b>'),
    ayt_ornek('pay da sıfır', f"f(x) = {kesir('x² + ax − 2', 'x − 1')} (x ≠ 1), f(1) = b sürekli ise a + b kaçtır?", 'Pay → 0: 1 + a − 2 = 0, a = 1', 'Sadeleşince x + 2, b = 3', 'a + b = <b class="cv">4</b>'),
    ayt_ornek('süreksiz çarpan', 'f(x) = x − 1; g(x) = 1 (x ≥ 1), −1 (x &lt; 1). f · g, x = 1’de sürekli midir?', 'İki yandan limit 0 · (±1) = 0', '(f · g)(1) = 0: <b class="cv">süreklidir</b>'),
    ayt_ornek('sıçramayı kapat', f"g(x) = (x − k) · {kesir('|x − 5|', 'x − 5')} fonksiyonunun x = 5’te limiti varsa k kaçtır?", 'Sol: −(5 − k), sağ: 5 − k', '−(5 − k) = 5 − k → <b class="cv">k = 5</b>'),
]

MANTIK = [tsayfa(i + 1, _bs[i], EK[i][0], _P[i], _U[i]) for i in range(8)]
SAYFALAR = []
for i in range(8):
    SAYFALAR += [MANTIK[i], soru_sayfa(i, _bs[i], _A[i])]
yaz(D, PID, 'Süreklilik', 'Süreklilik – Konu Özeti', ['Süreklilik tanımı', 'Grafikte süreklilik', 'Süreksizlik türleri', 'Rasyonel', 'Parçalı', '0/0', 'İşlemler', 'Mutlak değer'], '', 'SÜREKLİLİK', [[s] for s in SAYFALAR])
