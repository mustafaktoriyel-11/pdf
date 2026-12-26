"""AYT Parabol konu özeti (mavi tema, 10 konu, 10 sayfa: yeni düzen). Kullanım: python3 uret.py  ->  konu-ozeti.html"""
import os, sys
from fractions import Fraction as Fr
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


PID = 'ayt-parabol-konu-ozeti'
DELTA = lambda a, b, c: b * b - 4 * a * c
tara = [i / 100 for i in range(-2000, 2001)]


def eksen_x(g):
    """y ekseni gerekmeyen küçük şekiller: yalnız x ekseni kalır."""
    ox, sag, oy = g.X(0), g.X(g.x1) + 8, g.Y(0)
    ust = g.Y(g.y1) - 8
    del g.g[4]
    del g.g[1]
    g.g[1] = f'<path d="M{sag+5} {oy}l-8-3.6v7.2z" fill="#222"/>'
    return g


# ================= 1. İkinci dereceden fonksiyon =================
g = Graf(-2.2, 3.8, -2.2, 2.6, 25, 15)
p = lambda x: x * x / 2 - x - 1
g.egri(p, -1.6, 3.5); g.nokta(0, -1, TURUNCU)
g.yazi(0, -1, '(0, c)', TURUNCU, 12, 'end', dx=-8, dy=17)
Ga = g.svg()
g = Graf(-3.8, 2.2, -2.2, 2.6, 25, 15)
q = lambda x: -x * x / 2 - x + 1.5
g.egri(q, -3.5, 1.6); g.nokta(0, 1.5, TURUNCU)
g.yazi(0, 1.5, '(0, c)', TURUNCU, 12, 'start', dx=8, dy=-4)
Gb = g.svg()
g = Graf(-2.6, 3.7, -.6, 5.2, 27, 14)
g.egri(lambda x: 2 * x * x, -1.5, 1.5, TURUNCU)
g.egri(lambda x: x * x, -2.1, 2.1)
g.egri(lambda x: x * x / 2, -2.5, 2.5, YESIL)
g.yazi(1.5, 4.5, '2x²', TURUNCU, 12, 'end', dx=-7, dy=-2)
g.yazi(2.1, 4.41, 'x²', MAVI, 12, 'start', dx=5, dy=2)
g.yazi(2.5, 3.125, 'x²/2', YESIL, 12, 'start', dx=7, dy=8)
Gc = g.svg()
assert [k for k in range(-50, 51) if k + 2 > 0 and 5 - k > 0] == list(range(-1, 5))
assert max(-x * x + 0 * x + 2 for x in tara) == 2
B1 = kutu(1, 'İkinci Dereceden Fonksiyon', 'f(x) = ax² + bx + c (a ≠ 0) grafiği paraboldür; y eksenini (0, c)’de keser.',
    yanyana((Ga, 'a &gt; 0: tepe en küçük'), (Gb, 'a &lt; 0: tepe en büyük'),
            (Gc, '|a| büyüdükçe daralır'))
    + '<div class="kural" style="font-size:13px">Tepe y ekseninin sağında: a·b &lt; 0 • solunda: a·b &gt; 0 • üstünde: b = 0</div>',
    ornek(1, 'y = (k + 2)x² ve y = (5 − k)x²’nin kolları yukarıysa kaç k tam sayısı vardır?',
          ['k + 2 &gt; 0 ve 5 − k &gt; 0', '−2 &lt; k &lt; 5: k = −1, 0, …, 4'], '6'),
    ornek(2, 'f(x) = −x² + (m − 4)x + 2’nin tepesi y ekseni üzerindeyse f en çok kaç olur?',
          ['b = m − 4 = 0, m = 4', 'f(x) = −x² + 2'], '2'),
    hata('−3x² ile 2x²: hangisi dar?', '2x², çünkü 2 &gt; −3', '−3x², çünkü |−3| &gt; |2|'))

# ================= 2. Tepe noktası =================
f = lambda x: (x - 3) ** 2 - 2
g = Graf(-.7, 7, -2.9, 6.2, 37, 11.5)
g.egri(f, .2, 5.8)
r, pp, qq = 3, 1, 5
assert f(pp) == f(qq)
g.cizgi_px(g.X(r), g.Y(5.6), g.X(r), g.Y(-2), GRI, 1.2, True)
g.cizgi_px(g.X(pp), g.Y(f(pp)), g.X(qq), g.Y(f(qq)), YESIL, 1.4, True)
for x, ad in ((pp, 'p'), (qq, 'q')):
    g.kilavuz(x, f(x)); g.nokta(x, f(x), YESIL); g.isaret_x(x, ad)
g.nokta(3, -2, TURUNCU)
g.yazi(3, -2, 'T(r, k)', TURUNCU, 13, dy=19)
g.yazi(3, 5.6, 'x = r', LACIVERT, 12, 'start', dx=6, dy=10)
g.yazi(2, 2, 'f(p) = f(q)', YESIL, 11, dy=-7)
Gt = g.svg()
assert -(-6) / 2 == 3 and 9 - 18 + 15 == 2 * 3
h = lambda x: (x - 3) ** 2          # f(-1)=f(7) olan herhangi bir parabol
assert h(-1) == h(7) and h(5) == h(1)
B2 = kutu(2, 'Tepe Noktası ve Simetri Ekseni', 'Parabol x = r doğrusuna göre simetriktir; tepe bu doğrunun üzerindedir.',
    yandan((f"<span>r = −{kesir('b', '2a')}, k = f(r)</span>", f"<span>r = {kesir('p + q', '2')} = {kesir('x₁ + x₂', '2')}</span>"), Gt),
    ornek(1, 'f(x) = x² − 6x + c’nin tepe noktası y = 2x doğrusu üzerindeyse c kaçtır?',
          ['r = 3, tepe (3, 6)', 'f(3) = c − 9 = 6'], 'c = 15'),
    ornek(2, 'f parabolünde f(−1) = f(7) ve f(5) = 4 ise f(1) kaçtır?',
          [f"r = {kesir('−1 + 7', '2')} = 3", '1 ile 5, r’ye eşit uzaklıkta.'], 'f(1) = 4'),
    hata('f(x) = x² + 8x + 3 için r', f"{kesir(8, 2)} = 4", f"−{kesir(8, 2)} = −4"))

# ================= 3. Denklem yazma =================
g = Graf(-.6, 6, -2.2, 3.2, 27, 16)
g.egri(lambda x: .5 * (x - 3) ** 2 - 1.4, .2, 5.8); g.kilavuz(3, -1.4); g.nokta(3, -1.4, TURUNCU)
g.yazi(3, -1.4, 'T(r, k)', TURUNCU, 12, dy=18)
G1 = g.svg()
g = Graf(-.6, 6, -2.2, 3.2, 27, 16)
g.egri(lambda x: .5 * (x - 1.5) * (x - 4.5), .3, 5.7)
for x, ad, hz, dx in ((1.5, 'x₁', 'end', -7), (4.5, 'x₂', 'start', 7)):
    g.nokta(x, 0, YESIL); g.yazi(x, 0, ad, YESIL, 12, hz, dx=dx, dy=17)
G2 = g.svg()
tablo = ('<table class="tb" style="line-height:17px"><tr><th style="height:20px">Verilen</th><th style="height:20px">Yazacağın biçim</th></tr>'
         '<tr><td style="height:22px">Tepe T(r, k) + nokta</td><td><b>a(x − r)² + k</b></td></tr>'
         '<tr><td style="height:22px">Kökler x₁, x₂ + nokta</td><td><b>a(x − x₁)(x − x₂)</b></td></tr>'
         '<tr><td style="height:22px">Üç nokta</td><td><b>ax² + bx + c</b> (3 denklem)</td></tr></table>')
f1 = lambda x: 2 * (x + 2) * (x - 4)
assert f1(-2) == f1(4) == 0 and min(f1(x) for x in tara) == -18 and f1(0) == -16
f2 = lambda x: 2 * x * x + x - 1
assert (f2(0), f2(1), f2(-1)) == (-1, 2, 0)
B3 = kutu(3, 'Parabol Denklemi Yazma', 'Verilene uygun biçimi seç; son bilinen noktayı yerine koyup a’yı bul.',
    yanyana((G1, 'Tepe biliniyor'), (G2, 'Kökler biliniyor')) + tablo,
    ornek(1, 'Kökleri −2 ve 4 olan bir parabolün en küçük değeri −18 ise f(0) kaçtır?',
          ['f(x) = a(x + 2)(x − 4), r = 1', 'f(1) = −9a = −18, a = 2'], '−16'),
    ornek(2, '(−1, 0), (0, −1), (1, 2) noktalarından geçen parabolün denklemi nedir?',
          ['c = −1; a − b = 1, a + b = 3', 'a = 2, b = 1'], 'y = 2x² + x − 1'),
    hata('Kökleri 2 ve 5 olan parabol', 'f(x) = (x − 2)(x − 5)', 'f(x) = a(x − 2)(x − 5)'))

# ================= 4. Diskriminant =================
def dg(k, renk_nokta):
    g = Graf(-2.4, 2.4, -1.8, 3.4, 33, 15)
    g.egri(lambda x: .7 * x * x + k, -1.9, 1.9)
    if k < 0:
        for x in (-(-k / .7) ** .5, (-k / .7) ** .5): g.nokta(x, 0, renk_nokta)
    if k == 0: g.nokta(0, 0, TURUNCU)
    return eksen_x(g).svg()
assert DELTA(2, -5, -3) == 49 and all(2 * x * x - 5 * x - 3 == 0 for x in (3, -.5))
assert min(k for k in range(-20, 21) if DELTA(1, 2, k) < 0) == 2
B4 = kutu(4, 'Diskriminant ve Kökler', 'Δ = b² − 4ac, parabolün x eksenini kaç noktada kestiğini söyler.',
    yanyana((dg(-1.4, YESIL), 'Δ &gt; 0: iki farklı kök'), (dg(0, YESIL), 'Δ = 0: çift kök, teğet'),
            (dg(.8, YESIL), 'Δ &lt; 0: gerçek kök yok'))
    + formul(f"x₁,₂ = {kesir('−b ± ' + kok('Δ'), '2a')}",
             '<span>Δ &lt; 0 ve a &gt; 0: hep f(x) &gt; 0<br>Δ &lt; 0 ve a &lt; 0: hep f(x) &lt; 0</span>'),
    ornek(1, 'y = x² + 2x + k parabolü x eksenini kesmiyorsa k en küçük hangi tam sayıdır?',
          ['Δ = 4 − 4k &lt; 0', 'k &gt; 1'], '2'),
    ornek(2, 'y = 2x² − 5x − 3 parabolü x eksenini hangi apsislerde keser?',
          ['Δ = 25 + 24 = 49', f"x = {kesir('5 ± 7', '4')}"], f"3 ve −{kesir(1, 2)}"),
    hata('x² − 3x − 4 için Δ', '9 − 16 = −7', '9 + 16 = 25'))

# ================= 5. Kökler ve katsayılar =================
g = Graf(-2.6, 5, -4.4, 2.8, 34, 18)
w = lambda x: .5 * (x + 1.4) * (x - 3.6)
g.g.append(f'<path d="M{g.X(-1.4)} {g.Y(0)}L{g.X(3.6)} {g.Y(0)}L{g.X(0)} {g.Y(w(0))}Z" fill="#dfe5ff" stroke="{TURUNCU}" stroke-width="1.6"/>')
g.egri(w, -2.3, 4.5)
g.nokta(-1.4, 0, YESIL); g.nokta(3.6, 0, YESIL); g.nokta(0, w(0), TURUNCU)
g.yazi(-1.4, 0, 'x₁', YESIL, 13, 'end', dx=-8, dy=17)
g.yazi(3.6, 0, 'x₂', YESIL, 13, 'start', dx=8, dy=17)
g.yazi(0, w(0), '(0, c)', TURUNCU, 12, 'end', dx=-7, dy=15)
Gk = g.svg()
s = lambda a, b, c: [(-b + e * DELTA(a, b, c) ** .5) / (2 * a) for e in (1, -1)]
x1, x2 = s(1, -7, 4); assert yakin(1 / x1 + 1 / x2, 7 / 4)
x1, x2 = s(1, -16, 16); assert yakin(x1 + x2, x1 * x2) and x1 != x2
B5 = kutu(5, 'Kökler ve Katsayılar', 'Δ ≥ 0 iken köklerin toplamını ve çarpımını kök bulmadan yazarsın.',
    yandan((f"<span>x₁ + x₂ = −{kesir('b', 'a')}, x₁ · x₂ = {kesir('c', 'a')}</span>",
            f"<span>|x₁ − x₂| = {kesir(kok('Δ'), '|a|')}</span>", '<span>(x₁ − x₂)² = (x₁ + x₂)² − 4x₁x₂</span>',
            f"<span>Taralı alan = {kesir(1, 2)} · |x₁ − x₂| · |c|</span>"), Gk),
    ornek(1, f"x² − 7x + 4 = 0 denkleminin kökleri x₁, x₂ ise {kesir(1, 'x₁')} + {kesir(1, 'x₂')} kaçtır?",
          [f"= {kesir('x₁ + x₂', 'x₁ · x₂')}", 'x₁ + x₂ = 7, x₁ · x₂ = 4'], kesir(7, 4)),
    ornek(2, 'x² − 2mx + m + 8 = 0 denkleminin farklı iki kökünün toplamı çarpımına eşitse m kaçtır?',
          ['2m = m + 8, m = 8', 'x² − 16x + 16 için Δ &gt; 0'], 'm = 8'),
    hata('x² − 5x + 2 = 0 kökler toplamı', '−5', '5'))

# ================= 6. Parabol ve doğru =================
def pd(n, m, kes, a, b):
    g = Graf(-2.4, 2.6, -2.6, 3.6, 31, 14)
    g.egri(lambda x: x * x - .5, -1.9, 1.9)
    g.parca((a, m * a + n), (b, m * b + n), TURUNCU, 2)
    if kes:
        d = (m * m + 4 * (n + .5)) ** .5
        for x in ((m - d) / 2, (m + d) / 2) if d > 1e-6 else (m / 2,):
            g.nokta(x, m * x + n, YESIL)
    del g.g[:5]
    return g.svg()
assert all(x * x + 4 * x + 1 == 2 * x + 4 for x in (-3, 1)) and (-3 + 1) / 2 == -1 and 2 * (-1) + 4 == 2
a1, a2 = lambda x: x * x, lambda x: 2 * x * x - 4 * x + 3
assert a1(1) == a2(1) and a1(3) == a2(3) and (a1(3) - a1(1)) / 2 == 4
B6 = kutu(6, 'Parabol ve Doğru', 'Parabol–doğru ya da iki parabol: eşitle; ikinci derece çıkarsa Δ’ya bak.',
    yanyana((pd(.9, .7, True, -2.1, 2.1), 'Δ &gt; 0: iki noktada keser'), (pd(-1.5, 2, True, -.45, 2.1), 'Δ = 0: teğet'),
            (pd(-1.9, .35, False, -1.8, 2.1), 'Δ &lt; 0: kesişmez'))
    + formul('ax² + bx + c = mx + n', f"<span>|AB| = {kok('(x₂ − x₁)² + (y₂ − y₁)²')}</span>"),
    ornek(1, 'y = x² + 4x + 1 ile y = 2x + 4 A ve B’de kesişiyor. [AB]’nin orta noktası nedir?',
          ['x² + 2x − 3 = 0, x₁ + x₂ = −2', 'Orta apsis −1; y = 2(−1) + 4'], '(−1, 2)'),
    ornek(2, 'y = x² ve y = 2x² − 4x + 3 parabollerinin kesim noktalarından geçen doğrunun eğimi kaçtır?',
          ['x² − 4x + 3 = 0, x = 1, 3', f"(1, 1), (3, 9): {kesir('9 − 1', '3 − 1')}"], '4'),
    hata('x = 2 doğrusu ve y = x²', 'Tek ortak nokta: teğet', 'Keser, teğet değil'))

# ================= 7. Öteleme =================
g = Graf(-2.6, 6.4, -.8, 6.4, 40, 18)
g.egri(lambda x: x * x, -2.3, 2.3, GRI)
g.egri(lambda x: (x - 3) ** 2 + 2, 1, 5)
g.kilavuz(3, 2); g.cizgi_px(g.X(0), g.Y(2), g.X(3), g.Y(2), GRI, 1, True)
g.nokta(3, 2, TURUNCU); g.nokta(0, 0, GRI); g.isaret_x(3, 'r'); g.isaret_y(2, 'k')
g.yazi(3, 2, 'T(r, k)', TURUNCU, 12, 'start', dx=8, dy=15)
g.yazi(-2.1, 4.41, 'y = x²', GRI, 12, 'start', dx=12, dy=-6)
g.yazi(5, 4.6, 'y = (x − r)² + k', MAVI, 12, 'start', dx=14, dy=4)
g.w += 76
Go = g.svg()
assert all(((x - 3) + 3) ** 2 + 2 - 2 == x * x for x in range(-3, 4))
assert all((x + 3) ** 2 + 2 == x * x + 6 * x + 11 for x in range(-3, 4))
assert min(x * x - 4 * x + 7 for x in tara) == 3
B7 = kutu(7, 'Öteleme', 'y = f(x) grafiği r birim sağa, k birim yukarı ötelenirse y = f(x − r) + k olur.',
    Go + formul('r &lt; 0: |r| birim sola', 'k &lt; 0: |k| birim aşağı'),
    ornek(1, 'y = x² + 6x + 11 grafiği hangi ötelemeyle y = x² grafiğine dönüşür?',
          ['y = (x + 3)² + 2', 'Tepe (−3, 2), (0, 0)’a gider.'], '3 sağa, 2 aşağı'),
    ornek(2, 'y = x² − 4x + 7 parabolü kaç birim aşağı ötelenirse x eksenine teğet olur?',
          ['y = (x − 2)² + 3', 'Tepenin ordinatı 0 olmalı.'], '3'),
    hata('y = (x + 4)² grafiği, y = x²’nin', '4 birim sağa ötelenmişi', '4 birim sola ötelenmişi'))

# ================= 8. En büyük - en küçük =================
def bahce(bolmeli):
    s = '<svg class="graf" viewBox="0 0 170 122" width="145" height="104" font-family="DejaVu Sans" font-size="13" font-weight="700" fill="#0b1a7a">'
    yaz_ = lambda x, y, m: f'<text x="{x}" y="{y}" text-anchor="middle">{m}</text>'
    s += '<rect x="28" y="14" width="114" height="80" fill="#eaf7f0"/>'
    if not bolmeli:
        s += f'<rect x="14" y="4" width="142" height="10" fill="{GRI}"/>'
        s += f'<path d="M28 14V94H142V14" fill="none" stroke="{YESIL}" stroke-width="2.5"/>'
        s += yaz_(17, 59, 'x') + yaz_(153, 59, 'x') + yaz_(85, 114, 'L − 2x')
    else:
        s += f'<path d="M28 14H142V94H28ZM85 14V94" fill="none" stroke="{YESIL}" stroke-width="2.5"/>'
        s += yaz_(17, 59, 'x') + yaz_(153, 59, 'x') + yaz_(96, 59, 'x') + yaz_(85, 114, 'y')
    return s + '</svg>'
g = Graf(-.6, 5, -1.4, 13.8, 30, 6)
g.parca((0, 12), (4, 0), TURUNCU, 2.2)
g.g.append(f'<rect x="{g.X(0)}" y="{g.Y(8.4)}" width="{g.X(1.2)-g.X(0)}" height="{g.Y(0)-g.Y(8.4)}" fill="#1e3fd8" fill-opacity=".15" stroke="{MAVI}" stroke-width="2"/>')
assert yakin(12 - 3 * 1.2, 8.4)
g.nokta(1.2, 8.4); g.isaret_x(4); g.isaret_y(12)
g.yazi(2.4, 4.8, 'y = 12 − 3x', TURUNCU, 12, 'start', dx=8, dy=-4)
Gd = g.svg()
assert max(x * (12 - 3 * x) for x in [i / 100 for i in range(0, 401)]) == 12
assert min(n * n - 7 * n + 20 for n in range(-50, 51)) == 8
B8 = kutu(8, 'En Büyük ve En Küçük Değer', 'İstenen niceliği ikinci derece yaz: a &lt; 0 ise en büyük, a &gt; 0 ise en küçük tepede.',
    yanyana((bahce(False), 'Duvarlı: x(L − 2x), L: tel'), (bahce(True), 'Ortadan bölmeli: 3x + 2y = L'), (Gd, 'Örnek 1’in şekli'))
    + '<div class="kural" style="font-size:13px">Toplam sabitse çarpım, sayılar eşitken en büyük • Gelir = fiyat × adet<br>x yalnız tam sayıysa tepeye en yakın tam sayıyı al.</div>',
    ornek(1, 'Bir köşesi orijinde, iki kenarı eksenlerde, karşı köşesi y = 12 − 3x üzerinde (x &gt; 0, y &gt; 0) olan dikdörtgenin alanı en çok kaçtır?',
          ['A(x) = x(12 − 3x)', 'Tepe x = 2, A = 2 · 6'], '12'),
    ornek(2, 'n bir tam sayı ise n² − 7n + 20 ifadesi en az kaç olur?',
          ['Tepe n = 3,5; tam sayı değil.', 'n = 3 veya 4: 9 − 21 + 20'], '8'),
    hata('−x² + 6x + 1’in en büyük değeri', '3 (tepenin apsisi)', 'f(3) = 10'))
assert max(-x * x + 6 * x + 1 for x in tara) == 10

# ================= 9. Modelleme =================
hh = lambda t: 30 * t - 5 * t * t
g = Graf(-.6, 7, -5, 57, 36, 2.1)
g.egri(hh, 0, 6)
g.cizgi_px(g.X(0), g.Y(25), g.X(5), g.Y(25), YESIL, 1.4, True)
for x, ad in ((1, 't₁'), (5, 't₂')):
    g.kilavuz(x, 25); g.nokta(x, 25, YESIL); g.isaret_x(x, ad)
assert hh(1) == hh(5) == 25
g.nokta(3, hh(3), TURUNCU); g.isaret_y(25, 'm')
g.yazi(3, hh(3), 'en yüksek', TURUNCU, 12, dy=-9)
Gh = g.svg().replace('>x</text>', '>t</text>').replace('>y</text>', '>h</text>')
g = Graf(-3.8, 3.8, -.8, 6.4, 31, 17)
g.egri(lambda x: 5 - 5 * x * x / 9, -3, 3)
g.nokta(0, 5, TURUNCU); g.isaret_x(-3, '−d'); g.isaret_x(3, 'd')
g.yazi(0, 5, '(0, k)', TURUNCU, 12, 'start', dx=9, dy=-7)
Gk2 = g.svg()
assert hh(2) == hh(4)
su = lambda x: x * (8 - x) / 4
assert su(0) == su(8) == 0 and su(2) == 3 and max(su(x) for x in tara if 0 <= x <= 8) == 4
B9 = kutu(9, 'Parabolle Modelleme', 'Atışta tepe en yüksek noktadır; fıskiye ve basket atışında verilen x için y’yi bul.',
    yanyana((Gh, 'h(t) ≥ m süresi: t₂ − t₁'), (Gk2, 'Simetri ekseni y: y = k − ax²'))
    + formul('Yere düşme: h(t) = 0, t &gt; 0', 'Kemerde uç: y(d) = 0 ile a bulunur'),
    ornek(1, 'h(t) = 30t − 5t² (m): top, 2. saniyedeki yüksekliğine ikinci kez kaçıncı saniyede gelir?',
          [f"r = {kesir(30, 10)} = 3", '2 ile simetrik an: 3 + 1'], '4. saniye'),
    ornek(2, 'Parabol çizerek sıçrayan bir çekirge 8 dm ileride yere konuyor. Yatayda 2 dm ilerideyken yüksekliği 3 dm ise en çok kaç dm yükselir?',
          [f"y = ax(8 − x), 12a = 3, a = {kesir(1, 4)}", 'Tepe x = 4: y = 4'], '4 dm'),
    hata('Atılan topun yere düşme anı', 'Tepe anı: t = r', 'h(t) = 0 kökü'))

# ================= 10. Eşitsizlik =================
def es(a):
    g = Graf(-3.2, 3.4, -3, 3, 34, 16)
    g.egri(lambda x: a * (.6 * x * x - 1.8), -2.7, 2.7)
    k = 3 ** .5
    for x, ad, hz, dx in ((-k, 'x₁', 'start', 6), (k, 'x₂', 'end', -6)):
        g.nokta(x, 0, YESIL); g.yazi(x, 0, ad, LACIVERT, 12, hz, dx=dx, dy=-8 if a > 0 else 17)
    ic, dis = ('−', '+') if a > 0 else ('+', '−')
    g = eksen_x(g)
    g.yazi(0, -a * .75, ic, TURUNCU, 22, dy=7)
    for x in (-2.8, 2.8):
        g.yazi(x, a * .8, dis, TURUNCU, 22, dy=7)
    return g.svg()
assert all((-x * x + x + 6 <= 0) == (x <= -2 or x >= 3) for x in tara)
for m in [i / 4 for i in range(-40, 41)]:
    assert (m < 0 and DELTA(m, -6, m) < 0) == (m < -3)
B10 = kutu(10, 'Parabol ve Eşitsizlikler', 'f(x) &gt; 0: grafik x ekseninin üstünde; f(x) &lt; 0: altında (kökler x₁ &lt; x₂).',
    yanyana((es(1), 'a &gt; 0: kökler arasında f(x) &lt; 0'), (es(-1), 'a &lt; 0: kökler arasında f(x) &gt; 0'))
    + formul('Her x için f(x) &gt; 0: a &gt; 0, Δ &lt; 0', 'Her x için f(x) &lt; 0: a &lt; 0, Δ &lt; 0')
    + '<div class="kural" style="font-size:13px">≤ ve ≥ işaretlerinde kökler çözüme dahildir.</div>',
    ornek(1, '−x² + x + 6 ≤ 0 eşitsizliğinin çözümü nedir?',
          ['Kökler −2 ve 3, a &lt; 0', '≤ 0: kökler ve dışı'], 'x ≤ −2 veya x ≥ 3'),
    ornek(2, 'Her gerçek x için mx² − 6x + m &lt; 0 ise m’nin değer aralığı nedir?',
          ['m &lt; 0 ve 36 − 4m² &lt; 0', 'm² &gt; 9'], 'm &lt; −3'),
    hata('x² − 4 &gt; 0', 'x &gt; 2', 'x &lt; −2 veya x &gt; 2'))


# ---------- yeni düzen: Neden?, Sen dene, sık hata gerekçesi ----------
tam = list(range(-200, 201))
assert max(m for m in tam if m - 4 < 0) == 3 and [m for m in tam if 2 * m - 6 == 0] == [3] and 2 * 2 + 3 == 7
assert -(-10) / 2 == 5 and (2, -4 + 8 + 1) == (2, 5)
assert [b for b in tam if 4 + 2 * b == 64 + 8 * b] == [-10]
assert 2 * (0 - 1) * (0 - 5) == 10 and 2 * (4 - 2) ** 2 - 1 == 7 and 2 * (0 - 2) ** 2 - 1 == 7
assert DELTA(1, -4, 4) == 0 and max(m for m in tam if DELTA(1, -6, m) > 0) == 8
assert [k for k in range(1, 100) if DELTA(1, -(k + 1), 9) == 0] == [5]
assert [x for x in tam if x * x - 6 * x + 5 == 0] == [1, 5]
assert [x for x in tam if x * x - 2 * x - 8 == 0] == [-2, 4] and 6 * 8 / 2 == 24
assert [x for x in tam if x * x - 1 == 3] == [-2, 2] and [n for n in tam if 4 + 4 * n == 0] == [-1]
assert yakin(sum(x for x in tam if x * x - 3 * x - 4 == 0) / 2, 1.5)
assert all((x + 4 - 3) ** 2 - 4 + 4 == (x + 1) ** 2 for x in tam) and (0 + 1) ** 2 == 1
assert min(x * x - 8 * x + 20 for x in tam) == 4 and max(x * (12 - x) for x in tam) == 36
assert max((40 + x) * (100 - 2 * x) for x in range(0, 51)) == 4050
assert max(20 * t - 5 * t * t for t in tam) == 20 and [t for t in range(1, 50) if 40 * t - 5 * t * t == 0] == [8]
assert 9 - 4 ** 2 / 4 == 5 and 9 - 6 ** 2 / 4 == 0
assert [x for x in tam if x * x - x - 6 < 0] == [-1, 0, 1, 2] and len([x for x in tam if -x * x + 4 >= 0]) == 5
assert min(m for m in tam if m > 0 and DELTA(m, 4, m) < 0) == 3

EK = [
 ('x = 0 yazınca ax² ve bx yok olur, geriye c kalır. |a| büyüdükçe aynı x’te y daha hızlı büyür.',
  'Darlığı a’nın işareti değil büyüklüğü belirler.',
  [('y = 2x² − 3x + 5 parabolü y eksenini hangi noktada keser?', '(0, 5)'),
   ('y = (m − 4)x² parabolünün kolları aşağı ise m en büyük hangi tam sayıdır?', '3'),
   ('f(x) = x² + (2m − 6)x + m parabolünün tepesi y ekseni üzerindeyse f(2) kaçtır?', '7')]),
 ('Simetri eksenine eşit uzaklıktaki iki x aynı y’yi verir; tepe de bu iki noktanın tam ortasındadır.',
  'Formüldeki eksiyi unutma: r = −b/2a.',
  [('y = x² − 10x + 7 parabolünün simetri ekseni x = r ise r kaçtır?', '5'),
   ('y = −x² + 4x + 1 parabolünün tepe noktası nedir?', '(2, 5)'),
   ('f(x) = x² + bx + c parabolünde f(2) = f(8) ise b kaçtır?', '−10')]),
 ('Tepe ya da kökler bilindiğinde ifadenin biçimi hazırdır; geriye yalnız kolların açıklığını belirleyen a kalır.',
  'Aynı kökleri olan sonsuz parabol vardır; a yazılmazsa biri seçilmiş olur.',
  [('Tepesi (1, 2) ve a = 1 olan parabolün denklemi nedir?', 'y = (x − 1)² + 2'),
   ('Kökleri 1 ve 5 olan parabol (0, 10) noktasından geçiyorsa a kaçtır?', '2'),
   ('Tepesi (2, −1) olan parabol (4, 7) noktasından geçiyor. f(0) kaçtır?', '7')]),
 ('x ekseninde y = 0’dır; kesişim sayısı ax² + bx + c = 0 denkleminin farklı kök sayısıdır.',
  'c negatif olduğundan −4ac pozitif olur.',
  [('y = x² − 4x + 4 parabolü x ekseniyle kaç ortak noktaya sahiptir?', '1'),
   ('y = x² − 6x + m parabolü x eksenini iki noktada kesiyorsa m en büyük hangi tam sayıdır?', '8'),
   ('y = x² − (k + 1)x + 9 parabolü x eksenine teğet ve k &gt; 0 ise k kaçtır?', '5')]),
 ('Parabolün x eksenini kestiği apsisler denklemin kökleridir; toplam ve çarpım formülleri aynen geçerlidir.',
  '−b/a’da b = −5 olduğu için sonuç 5’tir.',
  [('y = x² − 8x + 12 parabolünün x eksenini kestiği apsislerin çarpımı kaçtır?', '12'),
   ('y = x² − 6x + 5 parabolünün x eksenini kestiği iki nokta arası kaç birimdir?', '4'),
   ('y = x² − 2x − 8 parabolünün eksenleri kestiği üç noktayla oluşan üçgenin alanı kaçtır?', '24')]),
 ('Ortak noktada iki y eşittir. İkinci derece denklemde tek kök çıkıyorsa doğru parabole teğettir.',
  'Düşey doğru parabolü bir kez keser ama teğet değildir.',
  [('y = x² − 1 parabolü ile y = 3 doğrusunun kesim noktalarının apsisleri nelerdir?', '−2 ve 2'),
   ('y = 2x + n doğrusu y = x² parabolüne teğet ise n kaçtır?', '−1'),
   ('y = x² − 2x ile y = x + 4 grafikleri A ve B’de kesişiyor. [AB]’nin orta noktasının apsisi kaçtır?', kesir(3, 2))]),
 ('Tepe (0, 0)’dan (r, k)’ye taşınır; grafiğin her noktası aynı miktarda kayar, şekli değişmez.',
  'x + 4 = 0 için x = −4 olur: tepe sola gider.',
  [('y = x² grafiği 2 birim sola, 3 birim yukarı ötelenirse denklemi ne olur?', 'y = (x + 2)² + 3'),
   ('y = (x − 1)² + 4 parabolünün tepe noktası nedir?', '(1, 4)'),
   ('y = x² − 6x + 5 grafiği 4 birim sola, 4 birim yukarı ötelenirse y eksenini hangi ordinatta keser?', '1')]),
 ('Parabolün en uç noktası tepesidir; istenen niceliği ikinci derece yazınca aradığın değer k olur.',
  '3, en büyük değeri veren x’tir; değer f(3)’tür.',
  [('x² − 8x + 20 ifadesinin en küçük değeri kaçtır?', '4'),
   ('Çevresi 24 cm olan dikdörtgenin alanı en çok kaç cm² olur?', '36'),
   ('Bir bilet 40 TL iken 100 kişi alıyor; her 1 TL zamda 2 kişi azalıyor. Gelir en çok kaç TL olur?', '4050')]),
 ('Parabolik atışta yükseliş ve iniş simetriktir; aynı yüksekliğe tepe anından eşit süre önce ve sonra ulaşılır.',
  'Yere düşünce yükseklik 0 olur; tepe anında cisim en yüksektedir.',
  [('h(t) = 20t − 5t² (m) ise top en çok kaç m yükselir?', '20'),
   ('h(t) = 40t − 5t² (m) ise top atıldıktan kaç saniye sonra yere düşer?', '8'),
   ('Parabol biçimli kemerin yerdeki açıklığı 12 m, yüksekliği 9 m. Ortadan 4 m uzakta yükseklik kaç m’dir?', '5')]),
 ('“f(x) &gt; 0” sorusu “grafik hangi x’lerde eksenin üstünde?” demektir; cevabı grafikten okursun.',
  'Negatif tarafta da x², 4’ten büyük olur.',
  [('x² − x − 6 &lt; 0 eşitsizliğini çöz.', '(−2, 3)'),
   ('−x² + 4 ≥ 0 eşitsizliğini sağlayan kaç x tam sayısı vardır?', '5'),
   ('Her x için mx² + 4x + m &gt; 0 ise m’nin en küçük tam sayı değeri kaçtır?', '3')]),
]
assert len(EK) == 10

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


def sk_isx(g, *p):
    """x ekseni üzerindeki sayılar: (x, dx) — eğriyle çakışmasın diye yana kaydırılır."""
    for x, dx in p:
        g.nokta(x, 0)
        g.yazi(x, 0, str(x).replace('-', '−'), '#222', 11, dx=dx, dy=14)

f_ = lambda x: x * x - 10 * x + 24
assert f_(2) == f_(8)
g = sk_g(f_, .9, 9.1, -1, 10.5, -2, 16.5, 16, 5.5)
g.parca((2, f_(2)), (8, f_(8)), TURUNCU, 1.4, True)
for x_ in (2, 8):
    g.nokta(x_, f_(x_)); g.kilavuz(x_, f_(x_)); g.isaret_x(x_)
sk_koy(2, 3, 'Şekilde f(x) = x² + bx + c grafiğinde f(2) = f(8)’dir. b kaçtır?', g.svg())
f_ = lambda x: 2 * (x - 1) * (x - 5)
assert f_(0) == 10
g = sk_g(f_, -.3, 6.3, -1.2, 7.2, -10, 15, 20, 5)
sk_isx(g, (1, -8), (5, 8)); g.nokta(0, 10); g.isaret_y(10)
sk_koy(3, 2, 'Şekildeki parabol y = a(x − 1)(x − 5) biçimindedir. a kaçtır?', g.svg())
f_ = lambda x: x * x - 2 * x - 8
g = sk_g(f_, -2.8, 4.8, -3.6, 5.8, -10.5, 6, 17, 7.5)
g.g.insert(0, f'<path d="M{g.X(-2)} {g.Y(0)}L{g.X(4)} {g.Y(0)}L{g.X(0)} {g.Y(-8)}Z" fill="#fde6cf" stroke="{TURUNCU}" stroke-width="1.4"/>')
g.nokta(-2, 0); g.nokta(4, 0); g.nokta(0, -8)
assert .5 * (4 - -2) * 8 == 24
sk_koy(5, 3, 'Şekilde y = x² − 2x − 8 grafiği veriliyor. Taralı üçgenin alanı kaçtır?', g.svg())
g = sk_g(lambda x: x * x - 2 * x, -1.6, 4.4, -2.4, 5.6, -2, 11.5, 20, 8)
g.parca((-2, 2), (5, 9), TURUNCU, 2)
g.nokta(-1, 3, '#222'); g.nokta(4, 8, '#222')
g.yazi(-1, 3, 'A', LACIVERT, 12, dx=-9, dy=-4); g.yazi(4, 8, 'B', LACIVERT, 12, dx=10, dy=6)
g.yazi(-2.4, 8.6, 'y = x + 4', TURUNCU, 10, 'start')
sk_koy(6, 3, 'Şekildeki y = x² − 2x ile y = x + 4 grafikleri A ve B’de kesişiyor. [AB]’nin orta noktasının apsisi kaçtır?', g.svg())
kemer = lambda x: 9 * (1 - (x / 6) ** 2)
assert abs(kemer(4) - 5) < 1e-9
ic = sk_p('M15 82Q75 -62 135 82', MAVI, 2.4), sk_l(8, 82, 142, 82, '#222', 1.2), sk_l(75, 82, 75, 10, TURUNCU, 1.4, True), sk_l(115, 82, 115, 42, TURUNCU, 2)
sk_koy(9, 3, 'Şekildeki parabol kemerde yerdeki açıklık 12 m, yükseklik 9 m’dir. h kaç m’dir?', sk_svg(150, 100,
       *ic, sk_t(64, 50, '9', TURUNCU), sk_t(123, 66, 'h', TURUNCU, 13), sk_t(95, 79, '4', '#222', 11), sk_t(45, 96, '12 m', '#222', 11),
       sk_l(15, 86, 135, 86, '#222', .8, True)))
g = sk_g(lambda x: 4 - x * x, -2.7, 2.7, -3.4, 3.8, -3.6, 5.2, 21, 11)
sk_isx(g, (-2, -10), (2, 9)); g.isaret_y(4, sag=True)
g.yazi(2.7, -3, 'f', MAVI, 13, 'start', dx=5)
sk_koy(10, 2, 'Şekilde f(x) = −x² + 4 grafiği veriliyor. f(x) ≥ 0 sağlayan kaç x tam sayısı vardır?', g.svg())

yaz_ozet(D, PID, 'Parabol',
    ['Grafik', 'Tepe noktası', 'Denklem', 'Diskriminant', 'Kökler', 'Parabol–doğru', 'Öteleme',
     'En büyük–en küçük', 'Modelleme', 'Eşitsizlik'],
    [sayfa(b, e) for b, e in zip([B1, B2, B3, B4, B5, B6, B7, B8, B9, B10], EK)], sinav='AYT')
