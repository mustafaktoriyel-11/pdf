"""AYT Süreklilik konu özeti (mavi tema, 8 kutu, 4 sayfa). Kullanım: python3 uret.py  ->  konu-ozeti.html"""
import os, sys
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.dont_write_bytecode = True
from ayt_ozet import *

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
    + '<div class="kural" style="font-size:12.5px;line-height:16px">Polinom, |x|, sin x, cos x her yerde; rasyonel fonksiyon tanım kümesinde süreklidir.</div>',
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

yaz(D, PID, 'Süreklilik', 'Süreklilik – Konu Özeti',
    ['Süreklilik tanımı', 'Grafikte süreklilik', 'Süreksizlik türleri', 'Rasyonel', 'Parçalı',
     '0/0', 'İşlemler', 'Mutlak değer'],
    '', 'SÜREKLİLİK', [[B1, B2], [B3, B4], [B5, B6], [B7, B8]])
