"""AYT Limit konu özeti (mavi tema, 8 konu, 8 sayfa: yeni düzen). Kullanım: python3 uret.py  ->  konu-ozeti.html"""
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


PID = 'ayt-limit-konu-ozeti'
E = 1e-7
solL = lambda f, a: f(a - E)
sagL = lambda f, a: f(a + E)


def iki_yan(f, a, L):
    """sayısal limit denetimi: iki yandan da L'ye yaklaşıyor."""
    assert yakin(solL(f, a), L) and yakin(sagL(f, a), L), (solL(f, a), sagL(f, a), L)


def ok(g, p, q, renk=MAVI):
    """p'den q'ya (veri koordinatı) ok."""
    x1, y1, x2, y2 = g.X(p[0]), g.Y(p[1]), g.X(q[0]), g.Y(q[1])
    n = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** .5
    ux, uy = (x2 - x1) / n, (y2 - y1) / n
    g.cizgi_px(x1, y1, x2 - 6 * ux, y2 - 6 * uy, renk, 2.2)
    g.g.append(f'<path d="M{x2:.1f} {y2:.1f}L{x2-9*ux-4.5*uy:.1f} {y2-9*uy+4.5*ux:.1f}'
               f'L{x2-9*ux+4.5*uy:.1f} {y2-9*uy-4.5*ux:.1f}z" fill="{renk}"/>')


def yatay(g, x, y):
    g.cizgi_px(g.X(0), g.Y(y), g.X(x), g.Y(y), GRI, 1, True)


# ================= 1. Limit kavramı =================
f1 = lambda x: x * x / 5 + 1
g = Graf(-1, 5.4, -1, 6.4, 38, 11.5)
g.egri(f1, -.6, 5)
a = 3; L = f1(a)
g.kilavuz(a, L); yatay(g, a, L); g.isaret_x(a, 'a'); g.isaret_y(L, 'L'); g.nokta(a, L, bos=True)
ok(g, (.9, 0), (2.7, 0)); ok(g, (5, 0), (3.3, 0), TURUNCU)
ok(g, (0, 1.25), (0, L - .15)); ok(g, (0, 5.5), (0, L + .2), TURUNCU)
g.yazi(5, f1(5), 'f', MAVI, 14, 'start', dx=8, egik=True)
G1 = g.svg()

def satir(bas, *h):
    st = 'height:20px;padding:0 7px;border:1px solid #b9c4f2'
    return f'<tr><th style="{st}">{bas}</th>' + ''.join(f'<td style="{st}">{x}</td>' for x in h) + '</tr>'


tablo1 = ('<table style="border-collapse:collapse;font-size:12.5px;text-align:center;margin:3px auto 0">'
          + satir('x', '2,9', '2,99', '3,01', '3,1') + satir('f(x)', '6,8', '6,98', '7,02', '7,2') + '</table>')
f11 = lambda x: 1 if x == 3 else 2 * x + 1
assert all(yakin(f11(x), y) for x, y in ((2.9, 6.8), (2.99, 6.98), (3.01, 7.02), (3.1, 7.2))) and f11(3) == 1
iki_yan(f11, 3, 7)
iki_yan(lambda x: x * x - 3 * x, -2, 10)
B1 = kutu(1, 'Limit Kavramı', 'x, a’ya iki yandan yaklaşırken (a olmadan) f(x) → L ise limit L’dir.',
    yandan((f"{lim('x→a')} f(x) = L", f"Polinom: {lim('x→a')} P(x) = P(a)"), G1),
    ornek(1, 'f(3) = 1. Tabloya göre x → 3 limiti kaçtır?' + tablo1,
          ['İki yandan 7’ye yaklaşıyor.'], '7'),
    ornek(2, f"{lim('x→−2')} (x² + kx) = 10 ise k kaçtır?",
          ['Polinom: x yerine −2 yaz.', '4 − 2k = 10'], 'k = −3'),
    hata('Tabloda f(3) = 1', 'Limit 1', 'Limit 7'))

# ================= 2. Soldan ve sağdan limit =================
g = Graf(-1, 6.8, -.8, 6.4, 38, 14.5)
a, L1, L2 = 3, 4.5, 2
sol_f = lambda x: L1 - .5 * (a - x)
sag_f = lambda x: L2 + .6 * (x - a)
g.egri(sol_f, .6, a); g.egri(sag_f, a, 6.2, TURUNCU)
g.cizgi_px(g.X(a), g.Y(0), g.X(a), g.Y(L1), GRI, 1, True)
yatay(g, a, L1); yatay(g, a, L2)
g.isaret_x(a, 'a'); g.isaret_y(L1, 'L₁'); g.isaret_y(L2, 'L₂')
g.nokta(a, L1, bos=True); g.nokta(a, L2, TURUNCU)
ok(g, (1.2, sol_f(1.2) + .5), (2.6, sol_f(2.6) + .5)); ok(g, (5.6, sag_f(5.6) + .55), (3.9, sag_f(3.9) + .55), TURUNCU)
g.yazi(1.6, sol_f(1.6), 'soldan: x → a⁻', MAVI, 12, dx=-4, dy=-23)
g.yazi(5.2, sag_f(5.2), 'sağdan: x → a⁺', TURUNCU, 12, dy=-27)
G2 = g.svg()

L2a = 4; assert 2 * L2a + L2a == 12
tek = lambda x: 2 * x + 1 if x > 0 else 2 * x - 1          # tek fonksiyon, sağdan 2'de 5
assert all(yakin(tek(-x), -tek(x)) for x in (.5, 2, 3)) and yakin(sagL(tek, 2), 5) and yakin(solL(tek, -2), -5)
B2 = kutu(2, 'Soldan ve Sağdan Limit', 'Limit var ⇔ soldan limit = sağdan limit. Grafikte yaklaşılan yüksekliğe bak.',
    yandan((f"{lim('x→a⁻')} f(x) = L₁", f"{lim('x→a⁺')} f(x) = L₂"), G2),
    ornek(1, f"{lim('x→3')} f(x) var. Soldan limitin 2 katı ile sağdan limitin toplamı 12 ise {lim('x→3')} [f(x)]² kaçtır?",
          ['Limit var: iki yan da L', '2L + L = 12, L = 4'], '16'),
    ornek(2, f"f tek fonksiyon ve {lim('x→2⁺')} f(x) = 5 ise {lim('x→−2⁻')} f(x) kaçtır?",
          ['f(x) = −f(−x)', 'x → −2⁻ iken −x → 2⁺'], '−5'),
    hata('Yukarıdaki grafikte L₁ ≠ L₂', 'Dolu nokta var: limit L₂', 'Sıçrama var: limit yok'))

# ================= 3. Limit ve fonksiyon değeri =================
par = lambda x: .3 * (x - 2) ** 2 + 1.4
def kare(tur):
    g = Graf(-.9, 4.3, -.7, 4.6, 34, 32)
    g.egri(par, .2, 3.9)
    a = 2.6; L = par(a)
    g.kilavuz(a, L if tur != 2 else 3.6); yatay(g, a, L); g.isaret_x(a, 'a'); g.isaret_y(L, 'L')
    if tur == 1:
        g.nokta(a, L)
    else:
        g.nokta(a, L, bos=True)
    if tur == 2:
        yatay(g, a, 3.6); g.isaret_y(3.6, 'f(a)'); g.nokta(a, 3.6)
    return g.svg()

k = 7; iki_yan(lambda x: 2 * x + 1, 3, k)
iki_yan(lambda x: x * x - 1, 2, 3); assert 3 == 0 + 3
B3 = kutu(3, 'Limit ve Fonksiyon Değeri', 'Limit yaklaşılan yükseklik, f(a) dolu noktadır. Süreklilik için ikisi eşit olmalı.',
    yanyana((kare(1), f'f(a) = L: sürekli {VAR}'), (kare(2), 'limit L, f(a) ≠ L'), (kare(3), 'limit L, f(a) tanımsız')),
    ornek(1, f"f(x) = {parcali(('2x + 1', 'x ≠ 3'), ('k', 'x = 3'))} x = 3’te sürekli ise k kaçtır?",
          [f"{lim('x→3')} f(x) = 7", 'f(3) = limit olmalı.'], 'k = 7'),
    ornek(2, f"x ≠ 2 için f(x) = x² − 1’dir. {lim('x→2')} f(x) = f(2) + 3 ise f(2) kaçtır?",
          ['Limit: 4 − 1 = 3', '3 = f(2) + 3'], 'f(2) = 0'),
    hata('f(a) tanımsız', 'Limit de yoktur', 'Limit yine olabilir'))

# ================= 4. Limit özellikleri =================
ozl = ('<table class="tb"><tr><th colspan="3">x → a iken lim f(x) = L ve lim g(x) = M ise</th></tr>'
       '<tr><td>lim (f ∓ g) = <b>L ∓ M</b></td><td>lim (f · g) = <b>L · M</b></td><td>lim (k · f) = <b>k · L</b></td></tr>'
       f"<tr><td>lim {kesir('f', 'g')} = <b>{kesir('L', 'M')}</b> (M ≠ 0)</td><td>lim fⁿ = <b>Lⁿ</b></td>"
       f"<td>lim {kok('f')} = <b>{kok('L')}</b> (L &gt; 0)</td></tr></table>")
assert (7 + 1) / 2 == 4 and (7 - 1) / 2 == 3 and 4 * 3 == 12
assert yakin((2 * 8 + 3 ** 2) ** .5, 5)
h0 = lambda x: abs(x) / x
assert solL(h0, 0) == -1 and sagL(h0, 0) == 1
B4 = kutu(4, 'Limit Özellikleri', 'Limitler varsa işlemler limitin dışına çıkar.',
    ozl,
    ornek(1, f"{lim('x→1')} [f(x) + g(x)] = 7 ve {lim('x→1')} [f(x) − g(x)] = 1 ise f · g’nin x → 1 limiti kaçtır?",
          ['Toplayıp çıkar: lim f = 4, lim g = 3', '4 · 3'], '12'),
    ornek(2, f"f’nin x → 3 limiti vardır. {lim('x→3')} {kok('2f(x) + x²')} = 5 ise {lim('x→3')} f(x) kaçtır?",
          [f"{kok('2L + 9')} = 5", '2L + 9 = 25'], 'L = 8'),
    hata(f"f = {kesir('|x|', 'x')}, g = −f; x → 0", 'f + g’nin de limiti yok', 'f + g = 0, limit 0'))

# ================= 5. Parçalı ve mutlak değer =================
g = Graf(-1, 6.4, -.8, 5.0, 36, 22)
g.egri(lambda x: .25 * (x - 3) ** 2 + 2, .2, 3); g.egri(lambda x: 5 - x, 3, 5.2, TURUNCU)
g.kilavuz(3, 2); g.isaret_x(3, 'a'); g.nokta(3, 2)
g.yazi(1.7, 3.4, 'x &lt; a: g(x)', MAVI, 12, dy=-6)
g.yazi(4.3, 2.4, 'x &gt; a: k(x)', TURUNCU, 12, 'start')
G5 = g.svg()

kok5 = [a for a in range(-20, 21) if a * a == a + 6]
assert kok5 == [-2, 3] and sum(kok5) == 1
for c in kok5:
    iki_yan(lambda x: x * x if x < c else x + 6, c, c + 6)
s5 = lambda x: (abs(x - 6) / (x - 6)) ** 2
iki_yan(s5, 6, 1)
B5 = kutu(5, 'Parçalı Fonksiyon ve Mutlak Değer', 'Kritik noktada solda sol kuralı, sağda sağ kuralı kullan.',
    yandan((f"|x − a| = {parcali(('a − x', 'x &lt; a'), ('x − a', 'x ≥ a'))}",
            f"sol limit: {lim('x→a⁻')} g(x)", f"sağ limit: {lim('x→a⁺')} k(x)"), G5),
    ornek(1, f"f(x) = {parcali(('x²', 'x &lt; a'), ('x + 6', 'x ≥ a'))} her noktada limitli ise a’nın alabileceği değerlerin toplamı kaçtır?",
          ['x = a’da: a² = a + 6', 'a = 3 ya da a = −2'], '1'),
    ornek(2, f"f(x) = {kesir('|x − 6|', 'x − 6')} ise {lim('x→6')} [f(x)]² kaçtır?",
          ['Sol: (−1)² = 1', 'Sağ: 1² = 1'], '1'),
    hata('x = a için ayrı bir değer verilmiş', 'Limitte o değeri kullan', 'g(x) ve k(x)’e bak'))

# ================= 6. 0/0 çarpanlara ayırma =================
g = Graf(-1.6, 4.6, -.9, 5.6, 36, 21)
g.egri(lambda x: x + 1, -1, 4)
g.kilavuz(2, 3); yatay(g, 2, 3); g.isaret_x(2); g.isaret_y(3); g.nokta(2, 3, bos=True)
g.yazi(2, 3, 'delik (2, 3)', YESIL, 12, 'start', dx=10, dy=13)
G6 = g.svg()
iki_yan(lambda x: (x * x - x - 2) / (x - 2), 2, 3)

iki_yan(lambda x: (1 / x - 1 / 4) / (x - 4), 4, -1 / 16)
iki_yan(lambda x: (x ** 3 + 8) / (x * x + 2 * x), -2, -6)
B6 = kutu(6, '0/0 Belirsizliği: Çarpanlar', '0/0 çıkarsa: çarpanlara ayır, sadeleştir, sonra yerine koy.',
    yandan(('a² − b² = (a − b)(a + b)', 'a³ − b³ = (a − b)(a² + ab + b²)', 'a³ + b³ = (a + b)(a² − ab + b²)'), G6)
    + f"<div class=\"kural\" style=\"font-size:13px\">Grafik: y = {kesir('x² − x − 2', 'x − 2')} = x + 1 (x ≠ 2). Payda → 0 iken limit sonluysa pay → 0.</div>",
    ornek(1, f"{lim('x→4')} {kesir(kesir(1, 'x') + ' − ' + kesir(1, 4), 'x − 4')} kaçtır?",
          [f"Pay = {kesir('4 − x', '4x')}", f"Sadeleşince −{kesir(1, '4x')} → −{kesir(1, 16)}"], '−' + kesir(1, 16)),
    ornek(2, f"{lim('x→−2')} {kesir('x³ + 8', 'x² + 2x')} kaçtır?",
          [kesir('(x + 2)(x² − 2x + 4)', 'x(x + 2)'), f"{kesir('x² − 2x + 4', 'x')} → {kesir(12, '−2')}"], '−6'),
    hata(f"{kesir('0', '0')} görünce", 'Limit 0, 1 ya da yok', 'Önce sadeleştir'))

# ================= 7. Eşlenik =================
es = ('<table class="tb" style="font-size:15px"><tr><th>İfade</th><th>Eşleniği</th><th>Çarpımları</th></tr>'
      f"<tr><td>{kok('x')} − a</td><td>{kok('x')} + a</td><td><b>x − a²</b></td></tr>"
      f"<tr><td>{kok('A')} − B</td><td>{kok('A')} + B</td><td><b>A − B²</b></td></tr>"
      f"<tr><td>{kok('A')} − {kok('B')}</td><td>{kok('A')} + {kok('B')}</td><td><b>A − B</b></td></tr></table>")
iki_yan(lambda x: ((x + 5) ** .5 - 3) / (x ** .5 - 2), 4, 2 / 3)
assert yakin((lambda x: (x * x - 5 * x) / ((x + 4) ** .5 - 3))(5 + E), 30, 1e-3)
assert yakin((lambda x: (x * x - 5 * x) / ((x + 4) ** .5 - 3))(5 - E), 30, 1e-3)
B7 = kutu(7, 'Köklü İfadeler: Eşlenik', 'Kökte 0/0 varsa pay ve paydayı eşlenikle çarp.',
    es + formul('1) eşlenikle çarp &nbsp;→&nbsp; 2) sadeleştir &nbsp;→&nbsp; 3) yerine koy'),
    ornek(1, f"{lim('x→4')} {kesir(kok('x + 5') + ' − 3', kok('x') + ' − 2')} kaçtır?",
          ['İki eşlenik: ' + kesir(kok('x') + ' + 2', kok('x + 5') + ' + 3'), f"(x − 4) sadeleşir: {kesir(4, 6)}"], kesir(2, 3)),
    ornek(2, f"{lim('x→5')} {kesir('x² − 5x', kok('x + 4') + ' − 3')} kaçtır?",
          [kesir(f"x(x − 5)({kok('x + 4')} + 3)", 'x − 5'), '5 · (3 + 3)'], '30'),
    hata('Eşlenikle genişletme', 'Yalnız payı çarp', 'Payı da paydayı da çarp'))

# ================= 8. Bileşke ve anlık değişim =================
f8 = lambda x: .5 * x + 3 if x <= 2 else x - 1
g = Graf(-1.6, 6.2, -.8, 5.4, 34, 27)
g.egri(f8, -1, 2); g.egri(lambda x: x - 1, 2, 5.6, TURUNCU)
g.kilavuz(2, 4); yatay(g, 2, 4); yatay(g, 2, 1); g.kilavuz(3, 2); yatay(g, 3, 2)
g.isaret_x(3); g.isaret_y(2)
g.isaret_x(2); g.isaret_y(4); g.isaret_y(1); g.nokta(2, 4); g.nokta(2, 1, TURUNCU, bos=True)
g.yazi(5, 4, 'y = f(x)', MAVI, 13, 'end', dx=-8, dy=-6)
G8 = g.svg()
ff = lambda x: f8(f8(x))
assert yakin(f8(3), 2) and yakin(ff(3 - E), 4) and yakin(ff(3 + E), 1)
ort = lambda h: 12 - 3 * h
yol = lambda t: 12 * (t - 5) - 3 * (t - 5) ** 2          # [5, 5+h] ortalama hızı 12 − 3h olan bir yol
assert all(yakin((yol(5 + h) - yol(5)) / h, ort(h)) for h in (.1, 1, 2)) and yakin(turev(yol, 5), 12)
B8 = kutu(8, 'Bileşke ve Anlık Değişim', 'f(g(x))’te önce g(x)’in hangi sayıya, hangi yönden gittiğini bul.',
    yandan((f"g(x) → b⁺: lim f(g(x)) = {lim('t→b⁺')} f(t)", f"g(x) → b⁻: lim f(g(x)) = {lim('t→b⁻')} f(t)",
            f"v(t) = {lim('h→0')} {kesir('s(t+h) − s(t)', 'h')}"), G8),
    ornek(1, f"Grafikteki f için {lim('x→3⁻')} f(f(x)) kaçtır?",
          ['x → 3⁻ iken f(x) → 2⁻', f"{lim('t→2⁻')} f(t)"], '4'),
    ornek(2, 'Bir cismin [5, 5 + h] saniye aralığındaki ortalama hızı (12 − 3h) m/sn’dir. t = 5 anındaki anlık hızı kaç m/sn’dir?',
          [f"v(5) = {lim('h→0')} (12 − 3h)"], '12'),
    hata('x → 3⁺ iken f(f(x))', 'f(x) → 2, sonuç f(2) = 4', 'f(x) → 2⁺: limit 1'))

ADLAR = ['Limit kavramı', 'Tek yönlü limit', 'Limit ve f(a)', 'Özellikler', 'Parçalı fonksiyon',
         '0/0 belirsizliği', 'Eşlenik', 'Bileşke']


# ---------- yeni düzen: Neden?, Sen dene, sık hata gerekçesi ----------
assert 3 * 2 + 1 == 7 and (-1) ** 2 - 3 + 4 == 2 and 1 + 4 == 5 and 2 * 1 + 3 == 1 + 4
assert 3 * 1 + 2 == 5 and 7 + 2 == 9 and 3 * -2 == -6 and 4 ** 2 + 4 ** .5 == 18 and (2 * 5 - 3, 5 + 3) == (7, 8)
assert 2 ** 2 + 1 == 3 * 2 - 1
iki_yan(lambda x: (x * x - 9) / (x - 3), 3, 6)
iki_yan(lambda x: (x * x + 2 * x - 3) / (x - 1), 1, 4)
iki_yan(lambda x: (x * x + 3 * x - 10) / (x - 2), 2, 7)
assert abs((9.000001 ** .5 - 3) / .000001 - 1 / 6) < 1e-4 and abs((4.000001 ** .5 - 2) / .000001 - .25) < 1e-4
assert abs(.000001 / (4.000001 ** .5 - 2) - 4) < 1e-4
_f = lambda x: x + 1 if x < 3 else x - 2
assert yakin(_f(_f(2 + E)), 1) and yakin(_f(2 + 1e-4 ** 2), 3) and yakin(turev(lambda t: t * t, 3), 6)

EK = [
 ('Limit, a noktasındaki değere değil yakınındaki değerlerin neye yaklaştığına bakar.',
  'f(a) limiti belirlemez.',
  [(f"{lim('x→2')} (3x + 1) kaçtır?", '7'),
   (f"{lim('x→1')} f(x) kaçtır?", '3'),
   (f"{lim('x→−1')} (x² + ax + 4) = 2 ise a kaçtır?", '3')]),
 ('İki taraftan farklı sayılara yaklaşılıyorsa yaklaşılan tek bir değer yoktur.',
  'Dolu nokta limiti belirlemez; iki yan farklıysa limit yoktur.',
  [(f"Soldan limit − sağdan limit (x → 2) kaçtır?", '3'),
   (f"f(x) = {parcali(('x + k', 'x &lt; 1'), ('2x + 3', 'x ≥ 1'))} için x → 1 limiti varsa k kaçtır?", '4'),
   (f"{lim('x→0⁻')} {kesir('|x|', 'x')} kaçtır?", '−1')]),
 ('Limit yaklaşılan yüksekliktir; f(a) ise o noktaya sonradan verilmiş herhangi bir değer olabilir.',
  'Limit, fonksiyon tanımsızken de bulunabilir.',
  [(f"{lim('x→2')} f(x) + f(2) kaçtır?", '8'),
   (f"f(x) = {parcali(('3x + 2', 'x ≠ 1'), ('k', 'x = 1'))} x = 1’de sürekli ise k kaçtır?", '5'),
   (f"f, x = 2’de sürekli ve {lim('x→2')} (f(x) + x) = 9 ise f(2) kaçtır?", '7')]),
 ('f L’ye, g M’ye yaklaşıyorsa toplamları, çarpımları da L + M ve L · M’ye yaklaşır.',
  'İki limit yokken toplamlarının limiti yine olabilir.',
  [(f"x → a iken lim f = 3, lim g = −2 ise lim (f · g) kaçtır?", '−6'),
   (f"x → a iken lim f = 4 ise lim (f² + {kok('f')}) kaçtır?", '18'),
   (f"x → a iken lim (2f − g) = 7 ve lim (f + g) = 8 ise lim {kesir('f', 'g')} kaçtır?", kesir(5, 3))]),
 ('Kritik noktanın solunda bir kural, sağında başka kural geçerlidir; her yan kendi kuralıyla hesaplanır.',
  'Limit, noktanın değerine değil iki yandaki kurallara bakar.',
  [(f"f(x) = {parcali(('x² + 1', 'x &lt; 2'), ('ax − 1', 'x ≥ 2'))} için x → 2 limiti varsa a kaçtır?", '3'),
   (f"f(x) = {kesir('|x − 3|', 'x − 3')} için sağdan limit − soldan limit (x → 3) kaçtır?", '2'),
   ('f’nin limiti kaç noktada yoktur?', '2')]),
 ('x, a’ya eşit olmadığından x − a sıfır değildir; bu yüzden sadeleştirmek serbesttir.',
  '0/0 bir sonuç değil, devam et işaretidir.',
  [(f"{lim('x→3')} {kesir('x² − 9', 'x − 3')} kaçtır?", '6'),
   (f"{lim('x→1')} {kesir('x² + 2x − 3', 'x − 1')} kaçtır?", '4'),
   (f"{lim('x→2')} {kesir('x² + ax − 10', 'x − 2')} limiti bir reel sayı ise limit kaçtır?", '7')]),
 ('Eşlenikle çarpınca iki kare farkı kök işaretini kaldırır ve sıfır yapan çarpan görünür.',
  'Kesrin değeri değişmesin diye ikisi de çarpılır.',
  [(f"{lim('x→9')} {kesir(kok('x') + ' − 3', 'x − 9')} kaçtır?", kesir(1, 6)),
   (f"{lim('x→0')} {kesir(kok('x + 4') + ' − 2', 'x')} kaçtır?", kesir(1, 4)),
   (f"{lim('x→3')} {kesir('x − 3', kok('x + 1') + ' − 2')} kaçtır?", '4')]),
 ('İçteki fonksiyonun hangi yönden yaklaştığı, dıştakinin hangi tek yanlı limitine bakacağını belirler.',
  'g(x)’in yaklaşma yönü x’inkiyle aynı olmayabilir.',
  [(f"{lim('x→2⁺')} f(f(x)) kaçtır?", '1'),
   (f"Aynı f için {lim('x→0')} f(2 + x²) kaçtır?", '3'),
   ('s(t) = t² (m) ise t = 3 anındaki anlık hız kaç m/sn’dir?', '6')]),
]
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


def sk_g(f, a, b, x0, x1, y0, y1, bx, by, renk=MAVI):
    g = Graf(x0, x1, y0, y1, bx, by, pay=12)
    g.egri(f, a, b, renk)
    return g

g = sk_g(lambda x: x + 2, -.6, 2.6, -1, 3.6, -.8, 5.4, 28, 14)
g.nokta(1, 3, bos=True); g.kilavuz(1, 3); g.isaret_x(1); g.isaret_y(3)
sk_koy(1, 2, f"Şekildeki f grafiğine göre {lim('x→1')} f(x) kaçtır?", g.svg())
g = sk_g(lambda x: x + 2, -.4, 2, -1, 4.6, -.8, 5.4, 24, 14)
g.egri(lambda x: x - 1, 2, 4.2, TURUNCU)
g.nokta(2, 4, bos=True); g.nokta(2, 1, TURUNCU); g.isaret_x(2); g.isaret_y(4); g.isaret_y(1); g.kilavuz(2, 4)
sk_koy(2, 1, f"Şekildeki f için x → 2 iken soldan limit − sağdan limit kaçtır?", g.svg())
g = sk_g(lambda x: x + 1, -.6, 3.8, -1, 4.6, -.8, 6.2, 24, 13)
g.nokta(2, 3, bos=True); g.nokta(2, 5); g.kilavuz(2, 5); g.isaret_x(2); g.isaret_y(3); g.isaret_y(5); g.parca((0, 3), (2, 3), GRI, 1, True)
sk_koy(3, 1, f"Şekildeki f için {lim('x→2')} f(x) + f(2) kaçtır?", g.svg())
g = Graf(-.6, 6.4, -.8, 5.2, 25, 14, pay=12)
g.parca((-.4, 1), (1, 2)); g.parca((1, 4), (4, 2)); g.parca((4, 3), (6, 4.5))
g.nokta(1, 2, bos=True); g.nokta(1, 4); g.nokta(2.5, 3, bos=True); g.nokta(4, 2); g.nokta(4, 3, bos=True)
for x_ in (1, 2.5, 4):
    g.isaret_x(x_, str(x_).replace('.', ','))
sk_koy(5, 3, 'Şekildeki f’nin (0, 6) aralığında limiti kaç noktada yoktur?', g.svg())
g = sk_g(lambda x: x + 1, -.6, 3, -1.2, 6.4, -.8, 4.8, 20, 16)
g.egri(lambda x: x - 2, 3, 6, TURUNCU)
g.nokta(3, 4, bos=True); g.nokta(3, 1, TURUNCU); g.isaret_x(3); g.isaret_y(4); g.isaret_y(1); g.kilavuz(3, 4)
g.yazi(1, 2, 'f', MAVI, 13, 'end', dx=-4, dy=-4)
sk_koy(8, 1, f"Şekildeki f için {lim('x→2⁺')} f(f(x)) kaçtır?", g.svg())
assert len(EK) == 8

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
_U[5] = formul('a² − b² = (a − b)(a + b)', 'a³ − b³ = (a − b)(a² + ab + b²)', 'a³ + b³ = (a + b)(a² − ab + b²)', 'Payda → 0 iken limit sonluysa pay → 0')
_l = lim
_P = [
    tahta('x → 2 iken f(x) = x² + 1', ('f(1,9) = 4,61', 'soldan yaklaş'), ('f(1,99) = 4,9601', ''), ('f(2,01) = 5,0401', 'sağdan yaklaş'), (f"{_l('x→2')} (x² + 1) = 5", 'iki yan 5’e gidiyor')),
    tahta('f(x) = x + 1 (x &lt; 2), 5 − x (x &gt; 2)', (f"{_l('x→2⁻')} (x + 1) = 3", 'sol kural'), (f"{_l('x→2⁺')} (5 − x) = 3", 'sağ kural'), (f"{_l('x→2')} f(x) = 3", 'eşitler: limit var')),
    tahta(f"f(x) = {kesir('x² − 1', 'x − 1')} (x ≠ 1), f(1) = 5", (f"{_l('x→1')} f(x) = {_l('x→1')} (x + 1) = 2", 'yaklaşılan değer'), ('f(1) = 5', 'o noktadaki değer'), ('2 ≠ 5', 'limit var, sürekli değil')),
    tahta('lim f = 2 ve lim g = −3 ise', ('lim (f + g) = −1', ''), ('lim (f · g) = −6', ''), (f"lim {kesir('f²', 'g')} = −{kesir(4, 3)}", 'payda limiti 0 değil')),
    tahta(f"f(x) = {kesir('|x − 3|', 'x − 3')}, x = 3", ('x &lt; 3: f(x) = −1', 'sol limit −1'), ('x &gt; 3: f(x) = 1', 'sağ limit 1'), ('−1 ≠ 1', 'limit yok')),
    tahta(f"{_l('x→2')} {kesir('x² − 4', 'x − 2')}", (kesir(0, 0), 'yerine koyunca'), (f"= {kesir('(x − 2)(x + 2)', 'x − 2')}", 'çarpanlara ayır'), ('= x + 2', 'sadeleştir'), ('limit 4', 'yerine koy')),
    tahta(f"{_l('x→4')} {kesir(kok('x') + ' − 2', 'x − 4')}", (f"{kesir('(' + kok('x') + ' − 2)(' + kok('x') + ' + 2)', '(x − 4)(' + kok('x') + ' + 2)')}", 'eşlenikle çarp'), (f"= {kesir(1, kok('x') + ' + 2')}", 'x − 4 sadeleşir'), (f"limit {kesir(1, 4)}", 'yerine koy')),
    tahta('s(t) = t², t = 3’teki anlık hız', (f"{_l('h→0')} {kesir('(3 + h)² − 9', 'h')}", 'tanım'), (f"= {_l('h→0')} (6 + h)", 'sadeleştir'), ('= 6 m/s', 'anlık hız')),
]
_A = [
    ayt_ornek('katsayı bulma', f"{_l('x→3')} (x² + ax) = 15 ise a kaçtır?", 'Polinomda x yerine 3 yaz: 9 + 3a', '9 + 3a = 15 → <b class="cv">a = 2</b>'),
    ayt_ornek('limitin var olması', f"f(x) = x² + a (x &lt; 1), 3x − a (x ≥ 1) fonksiyonunun x = 1’de limiti varsa bu limit kaçtır?", 'Sol: 1 + a, sağ: 3 − a', '1 + a = 3 − a → a = 1', 'Limit <b class="cv">2</b>'),
    ayt_ornek('sürekli fonksiyon', f"f sürekli ve {_l('x→2')} [f(x) + 3x] = 10 ise f(2) kaçtır?", f"{_l('x→2')} f(x) + 6 = 10", 'Sürekli olduğundan f(2) = limit = <b class="cv">4</b>'),
    ayt_ornek('iki bilinmeyen limit', f"x → 1 iken lim (2f − g) = 7 ve lim (f + g) = 5 ise lim (f · g) kaçtır?", 'Taraf tarafa topla: 3 · lim f = 12', 'lim f = 4, lim g = 1', 'Çarpım <b class="cv">4</b>'),
    ayt_ornek('mutlak değerli toplam', f"{_l('x→2')} (|x − 2| + x²) kaçtır?", '|x − 2| iki yandan da 0’a gider', '0 + 4 = <b class="cv">4</b>'),
    ayt_ornek('pay sıfır olmalı', f"{_l('x→3')} {kesir('x² + ax − 6', 'x − 3')} = L gerçek sayı ise a + L kaçtır?", 'Payda → 0, o hâlde pay → 0: 9 + 3a − 6 = 0, a = −1', 'x² − x − 6 = (x − 3)(x + 2), L = 5', 'a + L = <b class="cv">4</b>'),
    ayt_ornek('köklü limit', f"{_l('x→0')} {kesir(kok('x + 9') + ' − 3', 'x')} kaçtır?", f"Eşlenik: {kesir('x + 9 − 9', 'x (' + kok('x + 9') + ' + 3)')}", f"= {kesir(1, kok('x + 9') + ' + 3')} → <b class=\"cv\">{kesir(1, 6)}</b>"),
    ayt_ornek('bileşke', f"f(x) = x + 1 (x &lt; 4), 10 − x (x ≥ 4) ise {_l('x→2⁺')} f(x²) kaçtır?", 'x → 2⁺ iken t = x² → 4⁺', 't ≥ 4 kuralı: 10 − 4 = <b class="cv">6</b>'),
]
assert (9 + 3 * 2 == 15) and 1 + 1 == 3 - 1 and 9 + 3 * -1 - 6 == 0

MANTIK = [tsayfa(i + 1, _bs[i], EK[i][0], _P[i], _U[i]) for i in range(8)]
SAYFALAR = []
for i in range(8):
    SAYFALAR += [MANTIK[i], soru_sayfa(i, _bs[i], _A[i])]
yaz(D, PID, 'Limit', 'Limit – Konu Özeti', [x.replace(' ', '&nbsp;') for x in ADLAR], '', 'LİMİT', [[s] for s in SAYFALAR])
