"""AYT İntegral 1 konu özeti (mavi tema, 8 konu, 8 sayfa: yeni düzen). Kullanım: python3 uret.py  ->  konu-ozeti.html"""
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


PID = 'ayt-integral-1-konu-ozeti'
T = turev
I = 'İ'


def integ(f, a, b, n=400):
    """assert denetimleri için Simpson ile sayısal integral."""
    h = (b - a) / n
    return h / 3 * (f(a) + f(b) + sum((4 if i % 2 else 2) * f(a + i * h) for i in range(1, n)))


def ters(F, f, xs=(.3, 1.1, 2.4, 3.7)):
    """F, f'nin ters türevi mi?"""
    return all(abs(T(F, x) - f(x)) < 1e-4 * (1 + abs(f(x))) for x in xs)


def yz(x, y, m, renk=LACIVERT, boy=14, egik=False):
    aile = 'DejaVu Serif' if egik else 'DejaVu Sans'
    ek = ' font-style="italic"' if egik else ''
    return (f'<text x="{x}" y="{y}" text-anchor="middle" font-family="{aile}" font-size="{boy}" '
            f'font-weight="700" fill="{renk}"{ek}>{m}</text>')


def akis(dugumler, oklar, w=116, ara=92, h=42, aciklama=None):
    """Kutu -> ok -> kutu şeması; oklar[i] okun üstündeki etiket."""
    n = len(dugumler)
    W = n * w + (n - 1) * ara + 4
    H = h + 24
    g = []
    for i, m in enumerate(dugumler):
        x = 2 + i * (w + ara)
        g.append(f'<rect x="{x}" y="20" width="{w}" height="{h}" rx="9" fill="#eef1ff" stroke="{MAVI}" stroke-width="1.6"/>')
        g.append(yz(x + w / 2, 20 + h / 2 + 5, m, boy=14.5))
        if i < n - 1:
            a, b, y = x + w + 6, x + w + ara - 6, 20 + h / 2
            g.append(f'<line x1="{a}" y1="{y}" x2="{b - 7}" y2="{y}" stroke="#222" stroke-width="1.6"/>'
                     f'<path d="M{b} {y}l-9-4.5v9z" fill="#222"/>')
            g.append(yz((a + b) / 2, y - 11, oklar[i], TURUNCU, 14))
    return f'<svg class="graf" viewBox="0 0 {W} {H}" width="{W}" height="{H}">{"".join(g)}</svg>'


# ================= 1. Ters türev =================
F0 = lambda x: x * x / 4
g = Graf(-4.2, 4.2, -.8, 9.6, 34, 11.8)
egim = .5 * 2
for c, renk, ad in ((5, TURUNCU, 'F(x) + 2'), (3, MAVI, 'F(x)'), (1, YESIL, 'F(x) − 2')):
    g.egri(lambda x, c=c: F0(x) + c, -3.6, 3.6, renk)
    g.parca((1.3, F0(2) + c + egim * (1.3 - 2)), (2.9, F0(2) + c + egim * (2.9 - 2)), '#222', 1.5)
    g.nokta(2, F0(2) + c, renk)
    g.yazi(-3.6, F0(-3.6) + c, ad, renk, 13, 'end', dx=-6, dy=4)
    assert yakin(T(lambda x: F0(x) + c, 2), egim)
g.cizgi_px(g.X(2), g.Y(0), g.X(2), g.Y(6), GRI, 1, True)
g.isaret_x(2, 'a')
g.w, sol = g.w + 40, 40
G1 = g.svg().replace('viewBox="0 0', f'viewBox="{-sol} 0')

assert ters(lambda x: x * x + 3 * x + 5, lambda x: 2 * x + 3) and 1 + 3 + 5 == 9
assert ters(lambda x: x ** 3 + 5 * x * x, lambda x: 3 * x * x + 10 * x)
B1 = kutu(1, 'Ters Türev (İlkel Fonksiyon)',
    'Türevi f olan her F, f’nin bir ters türevidir; hepsi yalnız sabit kadar farklıdır.',
    formul('F′(x) = f(x) ⇔ ∫ f(x) dx = F(x) + c', 'f′ = g′ ⇒ f − g sabit') + G1,
    ornek(1, 'F ve G aynı f fonksiyonunun ters türevleri, F(x) = x² + 3x ve G(1) = 9 ise G(x) nedir?',
          ['G(x) = x² + 3x + c', 'G(1) = 4 + c = 9, c = 5'], 'x² + 3x + 5'),
    ornek(2, 'F(x) = x³ + ax², f(x) = 3x² + 10x’in bir ters türevi ise a kaçtır?',
          ['F′(x) = 3x² + 2ax', '2a = 10'], 'a = 5'),
    hata('∫ 3x² dx', 'x³', 'x³ + c'))

# ================= 2. Temel kurallar =================
def satir(a, b): return f'<tr><th style="font-weight:700">{a}</th><td><b>{b}</b></td></tr>'
def tablo2(*s):
    return '<table class="tb" style="font-size:14px;white-space:nowrap">' + ''.join(satir(a, b).replace('<td>', '<td style="height:32px;padding:1px 9px">').replace('<th ', '<th ').replace('<th style="', '<th style="padding:1px 9px;') for a, b in s) + '</table>'
t1 = tablo2(('∫ k dx', 'kx + c'),
            ('∫ xⁿ dx &nbsp;(n ≠ −1)', f"{kesir('xⁿ⁺¹', 'n + 1')} + c"),
            ('∫ k · f(x) dx', 'k · ∫ f(x) dx'))
t2 = tablo2(('∫ [ f(x) ± g(x) ] dx', '∫ f(x) dx ± ∫ g(x) dx'),
            (f"∫ {kok('x')} dx", f"{kesir(2, 3)} x{kok('x')} + c"),
            (f"∫ {kesir(1, kok('x'))} dx", f"2{kok('x')} + c"))
assert ters(lambda x: 7 * x, lambda x: 7) and ters(lambda x: 2 / 3 * x * x ** .5, lambda x: x ** .5)
assert ters(lambda x: 2 * x ** .5, lambda x: x ** -.5)
assert ters(lambda x: x ** 3 + x * x - x, lambda x: (3 * x - 1) * (x + 1))
assert ters(lambda x: x * x - 5 / x, lambda x: (2 * x ** 3 + 5) / x ** 2)
assert ters(lambda x: x ** 4 / 4, lambda x: x * x * x)
B2 = kutu(2, 'Temel İntegral Kuralları', 'Üssü 1 artır, yeni üsse böl; kökü üslü yaz, çarpımı aç, bölümü ayır.',
    f'<div style="display:flex;gap:18px">{t1}{t2}</div>',
    ornek(1, '∫ (3x − 1)(x + 1) dx integrali nedir?',
          ['∫ (3x² + 2x − 1) dx'], 'x³ + x² − x + c'),
    ornek(2, f"∫ {kesir('2x³ + 5', 'x²')} dx integrali nedir?",
          ['∫ (2x + 5x<sup>−2</sup>) dx'], f"x² − {kesir(5, 'x')} + c"),
    hata('∫ x · x² dx', f"{kesir('x²', 2)} · {kesir('x³', 3)} + c", f"∫ x³ dx = {kesir('x⁴', 4)} + c"))

# ================= 3. Türev – integral ilişkisi =================
S1 = akis(['f(x)', 'F(x) + c', 'f(x)'], ['∫ dx', 'd/dx'])
S2 = akis(['f(x)', 'f′(x)', 'f(x) + c'], ['d/dx', '∫ dx'])
f31 = lambda x: x ** 3 - 5 * x + 6
assert ters(f31, lambda x: 3 * x * x - 5) and f31(1) == 2 and f31(3) == 18
assert ters(lambda x: x ** 3 + x * x, lambda x: x * (3 * x + 2)) and 3 * 4 + 2 == 14
B3 = kutu(3, 'Türev – İntegral İlişkisi', 'Son işlem türevse sabit kalmaz; son işlem integralse + c gelir.',
    f'<div style="display:flex;flex-direction:column;align-items:center;gap:8px">{S1}'
    + formul(f"{kesir('d', 'dx')} [ ∫ f(x) dx ] = f(x)") + '</div>'
    + f'<div style="display:flex;flex-direction:column;align-items:center;gap:8px">{S2}'
    + formul('∫ f′(x) dx = f(x) + c') + '</div>',
    ornek(1, '∫ f′(x) dx = x³ − 5x + c ve f(1) = 2 ise f(3) kaçtır?',
          ['f(x) = x³ − 5x + k', 'f(1) = k − 4 = 2, k = 6'], 'f(3) = 18'),
    ornek(2, '∫ x · f(x) dx = x³ + x² + c ise f(4) kaçtır?',
          ['x · f(x) = 3x² + 2x', 'f(x) = 3x + 2'], 'f(4) = 14'),
    hata(f"{kesir('d', 'dx')} [ ∫ x² dx ]", 'x² + c', 'x²'))

# ================= 4. Başlangıç koşulu =================
g = Graf(-3.6, 4.6, -1.4, 7.4, 34, 19)
for c, renk in ((0, GRI), (3.4, GRI), (2, MAVI)):
    g.egri(lambda x, c=c: x * x / 4 + c, -3.2, 3.6, renk, 2.8 if renk == MAVI else 1.6)
g.cizgi_px(g.X(2), g.Y(0), g.X(2), g.Y(3), GRI, 1, True)
g.cizgi_px(g.X(0), g.Y(3), g.X(2), g.Y(3), GRI, 1, True)
g.nokta(2, 3, TURUNCU); g.isaret_x(2, 'a'); g.isaret_y(3, 'b')
g.yazi(3.6, 3.6 ** 2 / 4 + 2, 'y = f(x)', MAVI, 13, 'start', dx=7, dy=4)
g.w += 34
G4 = g.svg()

f41 = lambda x: x * x + 4 * x + 4
assert ters(f41, lambda x: 2 * x + 4) and f41(-2) == 0 and yakin(T(f41, -2), 0) and f41(1) == 9
f42 = lambda x: 2 * x * x - 8 * x + 5
assert ters(f42, lambda x: 4 * x - 8) and yakin(T(f42, 2), 0) and f42(0) == 5 and f42(3) == -1
assert ters(lambda x: x * x + 3, lambda x: 2 * x) and 1 + 3 == 4
B4 = kutu(4, 'Başlangıç Koşulu', 'Verilen nokta, eğri ailesinden tek eğriyi seçer: f(a) = b yazıp c’yi bul.',
    yandan(('f(x) = ∫ f′(x) dx', 'f(a) = b ⇒ c', 'Teğet eğimi = f′(x)', 'Ekstremum: f′(x₀) = 0'), G4),
    ornek(1, 'f′(x) = 2x + 4 ve y = f(x) eğrisi x eksenine teğet ise f(1) kaçtır?',
          ['f′ = 0, x = −2; f(x) = x² + 4x + c', 'f(−2) = 0, c = 4'], 'f(1) = 9'),
    ornek(2, 'f′(x) = 4x − k, f(0) = 5 ve f’nin x = 2’de yerel ekstremumu var. f(3) kaçtır?',
          ['f′(2) = 0, k = 8', 'f(x) = 2x² − 8x + 5'], 'f(3) = −1'),
    hata('f′(x) = 2x ve f(1) = 4', 'f(x) = x² + 4', 'f(x) = x² + 3'))

# ================= 5. Değişken değiştirme =================
S5 = akis(['u = g(x)', 'du = g′(x) dx', '∫ uⁿ du', 'u = g(x)'], ['türet', 'yerine', 'geri'], w=116, ara=74)
assert ters(lambda x: (3 * x + 2) ** 4, lambda x: 12 * (3 * x + 2) ** 3)
assert ters(lambda x: -1 / (x * x + 3 * x + 1), lambda x: (2 * x + 3) / (x * x + 3 * x + 1) ** 2)
assert ters(lambda x: (4 * x + 1) ** 3 / 12, lambda x: (4 * x + 1) ** 2)
assert ters(lambda x: (2 * x + 5) ** 4 / 8, lambda x: (2 * x + 5) ** 3, (.3, 1.1))
B5 = kutu(5, 'Değişken Değiştirme', 'İçe u de; türevi integralde hazırsa du yaz, sonunda geri dön.',
    S5
    + formul(f"∫ (ax + b)ⁿ dx = {kesir('(ax + b)ⁿ⁺¹', 'a · (n + 1)')} + c &nbsp;(n ≠ −1)")
    + formul(f"∫ [g(x)]ⁿ · g′(x) dx = {kesir('[g(x)]ⁿ⁺¹', 'n + 1')} + c &nbsp;(n ≠ −1)",
             f"∫ f′(ax + b) dx = {kesir('f(ax + b)', 'a')} + c"),
    ornek(1, '∫ 12(3x + 2)³ dx integrali nedir?',
          [f"12 · {kesir('(3x + 2)⁴', '3 · 4')} + c"], '(3x + 2)⁴ + c'),
    ornek(2, f"∫ {kesir('2x + 3', '(x² + 3x + 1)²')} dx integrali nedir?",
          ['u = x² + 3x + 1, du = (2x + 3) dx', '∫ u<sup>−2</sup> du = −u<sup>−1</sup> + c'],
          f"−{kesir(1, 'x² + 3x + 1')} + c"),
    hata('∫ (4x + 1)² dx', f"{kesir('(4x + 1)³', 3)} + c", f"{kesir('(4x + 1)³', 12)} + c"))

# ================= 6. Hareket =================
S6 = akis(['a(t) ivme', 'v(t) hız', 's(t) konum'], ['∫ dt', '∫ dt'], w=132, ara=96)
g = Graf(-.5, 6.4, -.6, 5.6, 40, 18)
s = lambda t: t * (6 - t) / 2
g.egri(s, 0, 6)
g.parca((1.8, 4.5), (4.2, 4.5), TURUNCU, 2.4); g.cizgi_px(g.X(3), g.Y(0), g.X(3), g.Y(4.5), GRI, 1, True)
g.nokta(3, 4.5, TURUNCU)
g.yazi(3, 4.5, 'en yüksek: v = 0', TURUNCU, 12.5, dy=-10)
g.yazi(1.75, 1.5, 'v &gt; 0', YESIL, 12.5)
g.yazi(4.25, 1.5, 'v &lt; 0', KIRMIZI, 12.5)
G6 = g.svg().replace('>x</text>', '>t</text>').replace('>y</text>', '>s</text>')

v1 = lambda t: t * t - 4 * t + 5
assert ters(v1, lambda t: 2 * t - 4) and v1(0) == 5 and min(v1(i / 100) for i in range(1001)) == v1(2) == 1
v2 = lambda t: 3 * t * t - 12 * t + 9
assert v2(1) == 0 and v2(.9) > 0 > v2(1.1) and all(v2(i / 100) > 0 for i in range(100))
assert yakin(2 + integ(v2, 0, 1), 6)
B6 = kutu(6, 'Hareket Problemleri', 's′ = v ve v′ = a; geriye integralle dönülür, sabitler v(0), s(0) ile bulunur.',
    S6 + G6,
    ornek(1, 'İvmesi a(t) = 2t − 4 (m/s²) olan cismin ilk hızı 5 m/s’dir. Hızı en az kaç m/s olur?',
          ['v(t) = t² − 4t + 5', 'v′ = a = 0, t = 2'], 'v(2) = 1 m/s'),
    ornek(2, 'v(t) = 3t² − 12t + 9 (m/s), s(0) = 2 m. Cisim ilk kez yön değiştirirken konumu kaç metredir?',
          ['v = 0 ilk kez t = 1', 's(t) = t³ − 6t² + 9t + 2'], 's(1) = 6 m'),
    hata('v(t) = 2t ve s(0) = 5', 's(t) = t²', 's(t) = t² + 5'))

# ================= 7. Değişim hızından miktar =================
dM = lambda t: 4 - 1.6 * t
M = lambda t: 1.2 + 4 * t - .8 * t * t
assert ters(M, dM) and yakin(dM(2.5), 0)
def eksen(svg, y):
    return svg.replace('>x</text>', '>t</text>').replace('>y</text>', f' dx="5">{y}</text>')
g = Graf(-.5, 5.6, -4.4, 5.2, 38, 11.5)
g.egri(dM, 0, 5); g.isaret_x(2.5, 'k'); g.nokta(2.5, 0, TURUNCU)
g.yazi(1.6, 2.6, 'M′ &gt; 0', YESIL, 12.5, 'start')
g.yazi(3.7, -2.2, 'M′ &lt; 0', KIRMIZI, 12.5, 'end', dx=-6, dy=8)
Ga = eksen(g.svg(), 'M′')
g = Graf(-.5, 5.6, -1.4, 7.8, 38, 12)
g.egri(M, 0, 5); g.cizgi_px(g.X(2.5), g.Y(0), g.X(2.5), g.Y(M(2.5)), GRI, 1, True)
g.parca((1.6, M(2.5)), (3.4, M(2.5)), TURUNCU, 2.2); g.nokta(2.5, M(2.5), TURUNCU); g.isaret_x(2.5, 'k')
g.yazi(2.5, M(2.5), 'en çok', TURUNCU, 12.5, dy=-10)
g.cizgi_px(g.X(0) - 3.5, g.Y(M(0)), g.X(0) + 3.5, g.Y(M(0)), '#222', 1.2)
g.yazi(0, M(0), 'M(0)', '#222', 12, 'end', dx=-7, dy=4)
g.w, sol = g.w + 16, 16
Gb = eksen(g.svg(), 'M').replace('viewBox="0 0', f'viewBox="{-sol} 0')

P = lambda t: 3 * t * t + 10 * t + 50
assert ters(P, lambda t: 6 * t + 10) and P(0) == 50 and P(6) == 218
assert yakin(integ(lambda t: 6 * t * t + 2 * t, 2, 4), 124)
assert 30 + integ(lambda t: 2 * t, 0, 4) == 46
B7 = kutu(7, 'Değişim Hızından Miktar', 'Hızın integralini al, sabiti başlangıç miktarıyla bul.',
    formul('M(t) = ∫ M′(t) dt, &nbsp;sabit: M(0)', 'Artış = M(b) − M(a)')
    + yanyana((Ga, 'Hız işaret değiştirirse'), (Gb, 'miktar tepe (ya da dip) yapar')),
    ornek(1, 'Kumbarada 50 TL var; para t. haftada 6t + 10 TL/hafta hızıyla artıyor. Kaç hafta sonra 218 TL olur?',
          ['P(t) = 3t² + 10t + 50 = 218', '(t − 6)(3t + 28) = 0'], '6 hafta'),
    ornek(2, 'Bakteri sayısı 6t² + 2t (adet/saat) hızıyla artıyor. 2. saatten 4. saate kaç bakteri artar?',
          ['B(t) = 2t³ + t² + c', 'B(4) − B(2) = 144 − 20'], '124'),
    hata('M′(t) = 2t, M(0) = 30, M(4)', '16', '16 + 30 = 46'))

# ================= 8. f′ grafiği =================
g = Graf(-.8, 7, -2.9, 4, 36, 17.5)
g.parca((0, 3), (2, 3)); g.parca((2, -2), (6, -2))
g.cizgi_px(g.X(2), g.Y(-2), g.X(2), g.Y(3), GRI, 1, True)
g.cizgi_px(g.X(6), g.Y(0), g.X(6), g.Y(-2), GRI, 1, True)
g.nokta(0, 3, bos=True); g.nokta(2, 3, bos=True); g.nokta(2, -2, bos=True); g.nokta(6, -2, bos=True)
g.isaret_y(3); g.isaret_y(-2)
g.yazi(2, 0, '2', '#222', 12, 'start', dx=6, dy=16); g.isaret_x(6, ust=True)
Gs = g.svg().replace('>y</text>', '>f′</text>')
g = Graf(-1.2, 4.6, -5, 4.6, 38, 12.6)
d2 = lambda x: 2 * x - 4
g.egri(d2, -.2, 4)
g.isaret_x(2)
g.cizgi_px(g.X(0) - 3.5, g.Y(-4), g.X(0) + 3.5, g.Y(-4), '#222', 1.2)
g.yazi(0, -4, '−4', '#222', 12, 'end', dx=-8, dy=0)
g.nokta(2, 0); g.nokta(0, -4)
Gl = g.svg().replace('>y</text>', '>f′</text>')

d1 = lambda x: 3 if x < 2 else -2
Df = lambda k: integ(lambda x: d1(min(x, 1.999)), 0, min(k, 2)) + (integ(lambda x: -2, 2, k) if k > 2 else 0)
assert yakin(Df(5), 0) and [i for i in range(1, 601) if abs(Df(i / 100)) < 1e-6] == [500]
f8 = lambda x: x * x - 4 * x + 5
assert ters(f8, d2) and f8(2) == 1 and f8(0) == 5
B8 = kutu(8, 'f′ Grafiğinden f’yi Bulma',
    'Doğruysa denklemini yazıp integral al; sabit parçada f’nin değişimi = f′ × aralık uzunluğu.',
    formul('f′ &gt; 0: f artar, &nbsp;f′ &lt; 0: f azalır', 'İşaret değişimi: ekstremum')
    + yanyana((Gs, 'Grafik I: sabit parçalar'), (Gl, 'Grafik II: doğru')),
    ornek(1, 'Grafik I’de f, [0, 6]’da sürekli ve k &gt; 0’dır. f(k) = f(0) ise k kaçtır?',
          ['f(2) − f(0) = 3 · 2 = 6', '6 − 2(k − 2) = 0'], 'k = 5'),
    ornek(2, 'Grafik II’de f’nin yerel minimum değeri 1 ise f(0) kaçtır?',
          ['f′ = 2x − 4, f = x² − 4x + c', 'f(2) = c − 4 = 1, c = 5'], 'f(0) = 5'),
    hata('2 &lt; x &lt; 6’da f′ = −2', 'f, 8 artar', 'f, 8 azalır'))


EK = [
('Sabitin türevi sıfırdır; türevde kaybolan sabit geri dönerken bilinemez, bu yüzden c yazılır.',
 'c’yi yazmazsan sonsuz ters türevden yalnız birini vermiş olursun.',
 [('∫ 2x dx integrali nedir?', 'x² + c'),
  ('F ve G aynı f’nin ters türevleridir. F(1) − G(1) = 3 ise F(5) − G(5) kaçtır?', '3'),
  ('F(x) = x³ + ax, f’nin bir ters türevi ve f(1) = 7 ise a kaçtır?', '4')]),
('Kuralı türevle sınayabilirsin: xⁿ⁺¹/(n + 1)’in türevi xⁿ’dir. Toplam ve sabit çarpan da türevdeki gibi ayrılır.',
 'Çarpımın integrali, integrallerin çarpımı değildir; önce çarp, sonra integral al.',
 [('∫ (4x³ + 3) dx integrali nedir?', 'x⁴ + 3x + c'),
  ('∫ (x + 2)² dx integrali nedir?', f'{kesir("x³", 3)} + 2x² + 4x + c'),
  (f'∫ {kesir("x² − 1", "x + 1")} dx integrali nedir?', f'{kesir("x²", 2)} − x + c')]),
('Türev ve integral birbirinin tersidir; ama türev sabiti siler, bu yüzden hangisinin sonra yapıldığı önemlidir.',
 'En son türev alındığı için sabit silinir.',
 [(f'{kesir("d", "dx")} [ ∫ (x³ − x) dx ] nedir?', 'x³ − x'),
  ('∫ f(x) dx = x⁴ − 2x + c ise f(1) kaçtır?', '2'),
  ('∫ f′(x) dx = x² + 3x + c ve f(0) = −1 ise f(2) kaçtır?', '9')]),
('Ters türevlerin grafikleri birbirinin düşey kaydırılmışıdır; verilen noktadan yalnız biri geçer.',
 '1² + c = 4 olduğundan c = 3’tür; verilen değeri doğrudan c sanma.',
 [('f′(x) = 3x² ve f(0) = 2 ise f(2) kaçtır?', '10'),
  ('f′(x) = 2x ve f’nin grafiği şekildeki noktadan geçiyor. f(3) kaçtır?', '10'),
  ('Teğet eğimi her x için 4x − 3 olan eğri (2, 5)’ten geçiyor. y eksenini hangi ordinatta keser?', '3')]),
('Bu, zincir kuralının tersidir: içteki ifadenin türevi çarpan olarak duruyorsa integral yalnız u cinsinden yazılır.',
 'İçin türevi 4’tür; ayrıca 4’e bölmelisin.',
 [('∫ (2x + 1)³ dx integrali nedir?', f'{kesir("(2x + 1)⁴", 8)} + c'),
  ('∫ 2x (x² + 1)⁴ dx integrali nedir?', f'{kesir("(x² + 1)⁵", 5)} + c'),
  (f'F′(x) = x · {kok("x² + 9")} ve F(0) = 9 ise F(4) kaçtır?', kesir(125, 3))]),
('Hız konumun, ivme hızın türevidir; geriye giderken integral alınır ve her adımda bir sabit bulunur.',
 's(0) = 5 integral sabitidir; başlangıç konumunu unutma.',
 [('Şekildeki hız grafiği için s(0) = 1 m ise s(2) kaç metredir?', '11 m'),
  ('a(t) = 6t (m/s²) ve v(0) = 2 m/s ise v(3) kaçtır?', '29 m/s'),
  ('Yerden 20 m/s hızla yukarı atılan topun ivmesi −10 m/s²’dir. En çok kaç metre yükselir?', '20 m')]),
('M′ miktarın her andaki değişme hızıdır; integral bu küçük değişimleri toplayıp toplam değişimi verir.',
 'İntegral yalnız değişimi verir; baştaki miktarı eklemelisin.',
 [('Depoda 100 L su var; su 5 L/dk hızla artıyor. 8 dakika sonra kaç L olur?', '140 L'),
  ('Suyun artış hızı V′(t) = 3t² (L/dk) ise 1. ile 3. dakika arasında kaç L artar?', '26 L'),
  ('M(0) = 10 ve grafikteki hız M′(t) = 12 − 2t ise M en çok kaç olur?', '46')]),
('f′, f’nin değişme hızıdır: grafik eksenin üstündeyken f artar, altındayken azalır.',
 'Eksi hız azalış demektir: 4 birimde 2 · 4 = 8 azalır.',
 [('Grafik f′’ye aittir ve f(0) = 1’dir. f(3) kaçtır?', '7'),
  ('Grafik f′’ye aittir ve f(0) = 1’dir. f’nin yerel maksimum değeri kaçtır?', '3'),
  ('Grafik f′’ye aittir, f sürekli ve f(0) = 3’tür. f(5) kaçtır?', '8')]),
]
_T = turev
assert 3 * 1 + 4 == 7
assert yakin(_T(lambda x: x**3 / 3 + 2 * x * x + 4 * x, 1.5), 3.5**2) and yakin(_T(lambda x: x * x / 2 - x, 2.5), (2.5**2 - 1) / 3.5)
assert 1 - 2 == -1 and 4 * 1 - 2 == 2 and 4 + 6 - 1 == 9
assert 8 + 2 == 10 and 9 + 1 == 10 and 8 - 6 + 3 == 5
assert yakin(_T(lambda x: (2 * x + 1)**4 / 8, .5), 8) and yakin(_T(lambda x: (x * x + 9)**1.5 / 3, 2), 2 * 13**.5)
assert yakin((25**1.5 - 9**1.5) / 3 + 9, 125 / 3)
assert 4 + 6 + 1 == 11 and 3 * 9 + 2 == 29 and 20 * 2 - 5 * 4 == 20
assert 100 + 40 == 140 and 27 - 1 == 26 and 10 + 12 * 6 - 36 == 46
assert 1 + 2 * 3 == 7 and 1 + 2 * 2 - 2 == 3 and 3 + 4 * 2 - 1 * 3 == 8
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


_g = sk_g(lambda x: .12 * x * x + 2.2, -.4, 4.4, -.6, 5.6, -.8, 5.6, 22, 14)
_g.egri(lambda x: .12 * x * x + .7, -.4, 5.2, TURUNCU)
_g.parca((1, .82), (1, 2.32), GRI, 1.6, True); _g.isaret_x(1)
_g.yazi(1, 1.55, '3', LACIVERT, 12, 'start', dx=4, dy=4)
_g.yazi(2.5, 3.6, 'F', MAVI, 12); _g.yazi(4, 1.7, 'G', TURUNCU, 12)
sk_koy(1, 2, 'F ve G aynı f’nin ters türevleridir; x = 1’deki düşey uzaklık 3’tür. F(5) − G(5) kaçtır?', _g.svg())
_g = sk_g(lambda x: x * x + 1, -1.6, 1.8, -2.4, 2.8, -.6, 4.4, 24, 15)
_g.nokta(1, 2); _g.kilavuz(1, 2); _g.isaret_x(1); _g.isaret_y(2)
sk_koy(4, 2, 'f′(x) = 2x ve f’nin grafiği şekildeki noktadan geçiyor. f(3) kaçtır?', _g.svg())
def _v(f, a, b, x0, x1, y0, y1, bx, by, ad, xx='x'):
    g = sk_g(f, a, b, x0, x1, y0, y1, bx, by)
    return g, lambda: g.svg().replace('>x</text>', f'>{xx}</text>').replace('>y</text>', f'>{ad}</text>')
_g, _s = _v(lambda t: 2 * t + 3, 0, 2, -.5, 2.8, -.8, 8.4, 34, 10, 'v', 't')
_g.nokta(0, 3); _g.nokta(2, 7); _g.kilavuz(2, 7); _g.isaret_x(2); _g.isaret_y(3); _g.isaret_y(7)
sk_koy(6, 1, 'Şekildeki hız grafiği doğrusaldır ve s(0) = 1 m’dir. s(2) kaç metredir?', _s())
_g, _s = _v(lambda t: 12 - 2 * t, 0, 8, -.8, 9, -5, 14, 15, 5, 'M′', 't')
_g.nokta(6, 0); _g.nokta(0, 12); _g.isaret_x(6); _g.isaret_y(12)
sk_koy(7, 3, 'M(0) = 10 ve grafikte hız M′(t) veriliyor. M en çok kaç olur?', _s())
_g, _s = _v(lambda x: 2, 0, 3, -.5, 4, -.6, 3.2, 28, 13, 'f′')
_g.nokta(0, 2); _g.nokta(3, 2); _g.kilavuz(3, 2); _g.isaret_x(3); _g.isaret_y(2)
sk_koy(8, 1, 'Grafik f′’ye aittir ve f(0) = 1’dir. f(3) kaçtır?', _s())
_g, _s = _v(lambda x: 2 - x, 0, 3.4, -.5, 4.2, -1.4, 3, 28, 12, 'f′')
_g.nokta(0, 2); _g.nokta(2, 0); _g.isaret_x(2); _g.isaret_y(2)
sk_koy(8, 2, 'Doğru f′’ye aittir ve f(0) = 1’dir. f’nin yerel maksimum değeri kaçtır?', _s())
_g, _s = _v(lambda x: 4, 0, 2, -.5, 5.8, -1.6, 5.2, 22, 9, 'f′')
_g.egri(lambda x: -1, 2, 5); _g.kilavuz(2, 4); _g.kilavuz(5, -1); _g.isaret_x(2); _g.isaret_x(5, ust=True)
_g.isaret_y(4); _g.isaret_y(-1)
sk_koy(8, 3, 'Grafik f′’ye aittir, f sürekli ve f(0) = 3’tür. f(5) kaçtır?', _s())

# ================= 2 sayfalık düzen =================
def adim(no, metin):
    return (f'<div style="display:flex;gap:8px;align-items:baseline;text-align:left"><b style="background:{MAVI};color:#fff;border-radius:50%;width:19px;height:19px;'
            f'display:inline-block;text-align:center;line-height:19px;font-size:12px;flex:none">{no}</b><span>{metin}</span></div>')


def adimlar(*m):
    return '<div style="display:flex;flex-direction:column;gap:5px">' + ''.join(adim(i, x) for i, x in enumerate(m, 1)) + '</div>'


def kart(baslik, ic, alt=''):
    return ('<div style="display:flex;flex-direction:column;align-items:center;justify-content:space-between;border:1px solid var(--kenar);border-radius:8px;background:#fff;padding:4px 6px;gap:2px;text-align:center">'
            f'<b style="font-size:13px;color:var(--lacivert)">{baslik}</b>{ic}<span style="font-size:12.5px">{alt}</span></div>')


def izgara(n, *k):
    return f'<div style="display:grid;grid-template-columns:repeat({n},auto);gap:8px;justify-content:center;align-self:stretch">' + ''.join(k) + '</div>'


def ayt(baslik, soru, adimlari, sekil=''):
    return ('<div style="border-top:1px solid var(--kenar);padding:5px 12px;display:flex;flex-direction:column;gap:4px">'
            f'<b class="et">AYT tipi örnek: {baslik}</b><div style="display:flex;align-items:center;gap:10px">'
            f'<div style="flex:1;display:flex;flex-direction:column;gap:5px"><div>{soru}</div>{adimlar(*adimlari)}</div>{sekil}</div></div>')


def mantik_sayfa(i, parca, ic, ust=None):
    no, ad, kural, u = parca[:4]
    return (f'<div class="kutu"><div class="bas">{no}. {ad}: Mantığı</div><div class="ic" style="padding:6px 12px;gap:8px;justify-content:space-evenly;align-items:center">'
            f'<div class="kural">{kural}</div>{u if ust is None else ust}{ic}'
            f'<div class="kural" style="font-size:13px;font-weight:400;color:#222"><b style="color:var(--mavi)">Neden?</b> {EK[i][0]}</div></div></div>')


def soru_sayfa(i, parca, ornek_ayt, grafik=''):
    no, ad, kural, ust, o1, o2, (durum, yanlis, dogru) = parca
    _, gerekce, sorular = EK[i]
    cizgi = '' if grafik else ' style="border-top:0"'
    return (f'<div class="kutu"><div class="bas">{no}. {ad}: Sorular</div><div class="ic">{grafik}<div class="iki"{cizgi}>{o1}{o2}</div>'
            f'{ornek_ayt}{denemeler(*sorular)}{sik_hata(durum, gerekce, yanlis, dogru)}</div></div>')


def not_(m):
    return f'<div class="kural" style="font-size:13px">{m}</div>'


def ciz(x0, x1, y0, y1, bx, by, egriler=(), dogrular=(), noktalar=(), x_=(), y_=(), yazilar=(), pay=14):
    g = Graf(x0, x1, y0, y1, bx, by, pay=pay)
    for f, a, b, renk in egriler:
        g.egri(f, a, b, renk, 2.6, n=200)
    for p, q, renk in dogrular:
        g.parca(p, q, renk, 2.2)
    for x in x_:
        g.isaret_x(x)
    for y in y_:
        g.isaret_y(y)
    for x, y, renk in noktalar:
        g.nokta(x, y, renk)
    for x, y, m, renk, hiza, dx, dy in yazilar:
        g.yazi(x, y, m, renk, 13, hiza, dx=dx, dy=dy)
    g.w += 8
    return g.svg()


def sek(x0, x1, bx, yuk, egriler=(), boyalar=(), dogrular=(), noktalar=(), x_=(), y_=(), yazilar=(), ad_x='x', ad_y='y', dikme=()):
    """y aralığı veriden hesaplanan grafik: yuk = piksel yüksekliği."""
    ys = [0]
    for f, a, b, _ in egriler:
        ys += [f(a + (b - a) * i / 200) for i in range(201)]
    ys += [p[1] for d in dogrular for p in d[:2]] + [n[1] for n in noktalar]
    lo, hi = min(ys), max(ys)
    pay_y = (hi - lo) * .1
    lo, hi = lo - pay_y, hi + pay_y
    g = Graf(x0, x1, lo, hi, bx, yuk / (hi - lo), pay=14)
    for f, alt, a, b, renk in boyalar:
        xs = [a + (b - a) * i / 120 for i in range(121)]
        p = [(x, f(x)) for x in xs] + [(x, alt(x)) for x in reversed(xs)]
        g.g.insert(0, '<path d="M' + 'L'.join(f'{g.X(x)} {g.Y(y)}' for x, y in p) + f'Z" fill="{renk}"/>')
    for x in dikme:
        g.cizgi_px(g.X(x), g.Y(lo), g.X(x), g.Y(hi), GRI, 1, True)
    for f, a, b, renk in egriler:
        g.egri(f, a, b, renk, 2.6, n=200)
    for p, q, renk in dogrular:
        g.parca(p, q, renk, 2.4)
    for x in x_:
        g.isaret_x(x)
    for y in y_:
        g.isaret_y(y)
    for x, y, renk in noktalar:
        g.nokta(x, y, renk)
    for x, y, m, renk, hiza, dx, dy in yazilar:
        g.yazi(x, y, m, renk, 13, hiza, dx=dx, dy=dy)
    g.w += 14
    return g.svg().replace('>x</text>', f'>{ad_x}</text>').replace('>y</text>', f' dx="3">{ad_y}</text>')


def tablo_(*satirlar):
    return '<table class="tb" style="font-size:13px">' + ''.join('<tr>' + f'<th>{r[0]}</th>' + ''.join(f'<td style="height:26px">{v}</td>' for v in r[1:]) + '</tr>' for r in satirlar) + '</table>'


def sayi(v, n=2):
    return f'{v:.{n}f}'.rstrip('0').rstrip('.').replace('-', '−').replace('.', ',')


def sifir(x):
    return 0


ACIKM, PEMBEM, SARIM = '#d3daf9', '#fbd0d0', '#ffe2c2'


def sayim(f, a, b, n=4000):
    h = (b - a) / n
    return h / 3 * (f(a) + f(b) + sum((4 if i % 2 else 2) * f(a + i * h) for i in range(1, n)))


def bitir(ad_, altlar, bolum, mantik, ayt_, grafik=None):
    sayfalar = []
    for i in range(8):
        sayfalar += [mantik[i], soru_sayfa(i, KUTULAR[i], ayt_[i], (grafik or {}).get(i, ''))]
    yaz(D, PID, ad_, f'{ad_} – Konu Özeti', altlar, '', bolum, [[s] for s in sayfalar])

KUTULAR = [B1, B2, B3, B4, B5, B6, B7, B8]
# 1. eğim alanı
_g = Graf(-4.2, 4.4, -1.4, 7.6, 62, 38, pay=14)
for i in range(-7, 8):
    for j in range(0, 8):
        x, y = i * .55, j * .95 - .4
        m = x / 2
        d = .17 / (1 + m * m) ** .5
        _g.parca((x - d, y - m * d), (x + d, y + m * d), '#9aa3cf', 1.6)
for c, renk, ad in ((-.4, YESIL, 'c = −0,4'), (1.5, MAVI, 'c = 1,5'), (3.4, TURUNCU, 'c = 3,4')):
    _g.egri(lambda x, c=c: x * x / 4 + c, -3.6, 3.6, renk, 2.8)
    _g.yazi(3.6, 3.24 + c, ad, renk, 13, 'start', dx=5)
_g.w += 44
M1 = mantik_sayfa(0, B1, not_('f(x) = x/2 her noktada “eğimin şu olsun” der: küçük çizgileri izleyen her eğri bir ters türevdir.') + _g.svg()
    + not_('Eğriler aynı x’te aynı eğimde; aralarındaki düşey uzaklık hep aynı: c farkı.'), ust=formul('F′(x) = f(x) ⇔ ∫ f(x) dx = F(x) + c', 'f′ = g′ ⇒ f − g sabit'))
A1 = ayt('sabit fark', 'F ve G aynı f’nin ters türevleri; F(2) = 5, G(2) = 1 ve F(4) = 11 ise G(4) kaçtır?',
    ('F(x) − G(x) sabittir', 'x = 2: fark 5 − 1 = 4', 'G(4) = F(4) − 4 = <b class="cv">7</b>'))
# 2. alan biriktirme
def _alan(f, ust):
    return sek(-.3, 2.6, 60, 130, [(f, 0, 2.3, MAVI)], [(f, sifir, 0, 2, ACIKM)], x_=(), yazilar=[(2, 0, 'x', LACIVERT, 'middle', 0, 16)])
M2 = mantik_sayfa(1, B2, not_('Belirsiz integrali “0’dan x’e biriken alan” gibi düşünebilirsin:')
    + izgara(3, kart('y = 2', _alan(lambda t: 2, 0), 'dikdörtgen: <b>2x</b>'), kart('y = x', _alan(lambda t: t, 0), f'üçgen: <b>{kesir("x²", 2)}</b>'),
             kart('y = x²', _alan(lambda t: t * t / 2.4, 0), f'eğri altı: <b>{kesir("x³", 3)}</b>')).replace('gap:8px', 'gap:4px')
    + not_('Üs her seferinde 1 artıyor ve yeni üsse bölünüyor.'))
assert yakin(turev(lambda x: x ** 3 / 3 - x * x + 4 * x, 1.3), (1.3 ** 3 + 8) / 3.3)
A2 = ayt('önce sadeleştir', f"∫ {kesir('x³ + 8', 'x + 2')} dx integrali nedir?",
    ('x³ + 8 = (x + 2)(x² − 2x + 4)', '∫ (x² − 2x + 4) dx', f"<b class=\"cv\">{kesir('x³', 3)} − x² + 4x + c</b>"))
# 3. sabit kaybolur
M3 = mantik_sayfa(2, B3, not_('Somut deneme: x³ + 5’ten başla, önce türev al, sonra integral.')
    + akis(['x³ + 5', '3x²', 'x³ + c'], ['d/dx', '∫ dx']) + not_('5 gitti, yerine bilinmeyen c geldi. Ters sırada ise hiçbir şey kaybolmaz:')
    + akis(['3x²', 'x³ + c', '3x²'], ['∫ dx', 'd/dx']))
_f3 = lambda x: 2 * x + 1
assert yakin(turev(lambda x: x * _f3(x) - x * x, 1.7), _f3(1.7))
A3 = ayt('iki yanın türevi', 'f türevli, f(1) = 3 ve ∫ f(x) dx = x · f(x) − x² + c ise f(4) kaçtır?',
    ('İki yanın türevini al: f = f + x · f′ − 2x', 'x · f′ = 2x → f′ = 2', 'f(x) = 2x + 1 → f(4) = <b class="cv">9</b>'))
# 4. tek eğriyi seç
def _ail(nokta, tek):
    return sek(-2.4, 2.6, 36, 140, ([] if tek else [(lambda x, c=c: x * x / 2 + c, -2, 2, GRI) for c in (0, 2)]) + [(lambda x: x * x / 2 + 1, -2, 2, MAVI)],
               noktalar=[(1, 1.5, TURUNCU)] if nokta else [], x_=(1,))
M4 = mantik_sayfa(3, B4, not_('f′(x) = x ve f(1) = 1,5: üç adım.')
    + izgara(3, kart('① Aile', _ail(False, False), f'f = {kesir("x²", 2)} + c'), kart('② Nokta', _ail(True, False), 'f(1) = 1,5'),
             kart('③ Tek eğri', _ail(True, True), '<b>c = 1</b>')).replace('gap:8px', 'gap:4px'))
_f4 = lambda x: x ** 3 - x + 3
assert yakin(turev(_f4, 1), 2) and _f4(0) == 3 and _f4(2) == 9
A4 = ayt('iki kez integral', 'f″(x) = 6x, f′(1) = 2 ve f(0) = 3 ise f(2) kaçtır?',
    ('f′ = 3x² + c₁; f′(1) = 2 → c₁ = −1', 'f = x³ − x + c₂; f(0) = 3 → c₂ = 3', 'f(2) = 8 − 2 + 3 = <b class="cv">9</b>'))
# 5. dönüşüm kartı
def _k(m, renk, zemin):
    return f'<span style="background:{zemin};color:{renk};border:1.5px solid {renk};border-radius:6px;padding:1px 6px;font-weight:700">{m}</span>'
_ic = _k('x² + 1', MAVI, '#eef1ff'); _tu = _k('2x dx', TURUNCU, '#fff5ea'); _u = _k('u', MAVI, '#eef1ff'); _du = _k('du', TURUNCU, '#fff5ea')
M5 = mantik_sayfa(4, B5, not_('Renkleri eşleştir: mavi içi u olur, turuncu türevi du olur.')
    + '<div style="display:flex;flex-direction:column;gap:14px;font-size:19px;text-align:center">'
    + f'<div>∫ ( {_ic} )³ · {_tu}</div><div style="font-size:22px;color:{GRI}">↓ u = x² + 1, du = 2x dx</div>'
    + f'<div>∫ {_u}³ · {_du}</div><div style="font-size:22px;color:{GRI}">↓ kuralı uygula</div>'
    + f'<div>{kesir("u⁴", 4)} + c</div><div style="font-size:22px;color:{GRI}">↓ geri dön</div><div>{kesir("( " + _ic + " )⁴", 4)} + c</div></div>')
assert yakin(turev(lambda x: (x * x + 5) ** .5, 1.4), 1.4 / (1.4 ** 2 + 5) ** .5)
A5 = ayt('köklü payda', f"F′(x) = {kesir('x', kok('x² + 5'))} ve F(2) = 4 ise F({kok('20')}) kaçtır?",
    ('u = x² + 5, du = 2x dx', f"F = {kok('x² + 5')} + c; F(2) = 3 + c = 4 → c = 1", f"F({kok('20')}) = 5 + 1 = <b class=\"cv\">6</b>"))
# 6. a -> v -> s alt alta
_a = lambda t: 2 * t - 4
_v = lambda t: t * t - 4 * t + 5
_s = lambda t: t ** 3 / 3 - 2 * t * t + 5 * t
def _kt(f, ad, renk, nok):
    return sek(-.3, 4.3, 78, 105, [(f, 0, 4, renk)], noktalar=[(2, f(2), nok)], x_=(2,), dikme=(2,), ad_x='t', ad_y=ad)
M6 = mantik_sayfa(5, B6, not_('İvmeden başla, her ok bir integral. Örnek: a = 2t − 4, v(0) = 5, s(0) = 0.')
    + '<div>' + _kt(_a, 'a', TURUNCU, TURUNCU) + _kt(_v, 'v', YESIL, TURUNCU) + _kt(_s, 's', MAVI, TURUNCU) + '</div>'
    + tablo_(('', 't &lt; 2', 't = 2', 't &gt; 2'), ('a', '−', '0', '+'), ('v', 'azalır', 'en küçük: 1', 'artar'), ('s', 'artar (v &gt; 0)', 'büküm', 'artar')) + not_('Yukarı atılan cisim en yüksek noktadayken: v = 0.'), ust=akis(['a(t) ivme', 'v(t) hız', 's(t) konum'], ['∫ dt', '∫ dt'], w=132, ara=96))
_s6 = lambda t: -t ** 3 / 3 + 3 * t * t - 5 * t
assert yakin(turev(_s6, 2), -4 + 12 - 5) and yakin(_s6(5) - _s6(1), 32 / 3)
A6 = ayt('ivmeden yola', 'a(t) = 6 − 2t (m/s²) ve v(0) = −5 m/s. Cisim ileri yönde giderken toplam kaç metre yol alır?',
    ('v = −t² + 6t − 5 = −(t − 1)(t − 5)', 'İleri: v &gt; 0 → 1 &lt; t &lt; 5', f"∫₁⁵ v dt = <b class=\"cv\">{kesir(32, 3)} m</b>"))
# 7. birikim
_g7 = sek(-.4, 4.8, 70, 190, boyalar=[(lambda t: 2 * t, sifir, 0, 3, ACIKM)], egriler=[(lambda t: 2 * t, 0, 4, MAVI)], x_=(1, 2, 3), y_=(6,), dikme=(),
          yazilar=[(2.2, 1.6, 'artış = 9', LACIVERT, 'middle', 0, 0), (4, 8, 'M′ = 2t', MAVI, 'end', -8, 0)], ad_x='t', ad_y='M′')
M7 = mantik_sayfa(6, B7, not_('Musluk giderek açılıyor: M′ = 2t L/dk, başta 30 L. Hız grafiğinin altındaki alan, biriken sudur.') + _g7
    + tablo_(('t (dk)', '0', '1', '2', '3'), ('biriken (alan)', '0', '1', '4', '9'), ('M = 30 + t²', '30', '31', '34', '<b>39</b>')), ust=formul('M(t) = ∫ M′(t) dt, &nbsp;sabit: M(0)', 'Artış = M(b) − M(a)')
    + yanyana((Ga, 'Hız işaret değiştirirse'), (Gb, 'miktar tepe (ya da dip) yapar')))
assert min(50 + 3 * t * t - 12 * t for t in range(8)) == 38
A7 = ayt('giren ve çıkan', 'Depoda 50 L su var. Su 6t L/dk hızla girerken 12 L/dk hızla çıkıyor. Depoda en az kaç litre su olur?',
    ('Net hız: M′ = 6t − 12, sıfır: t = 2', 'M = 50 + 3t² − 12t', 'M(2) = <b class="cv">38 L</b>'))
# 8. f′'den f'yi çiz
def _fp(x):
    return 2 if x < 2 else (-2 if x < 5 else x - 5)
def _f(x):
    return 1 + 2 * x if x < 2 else (5 - 2 * (x - 2) if x < 5 else -1 + (x - 5) ** 2 / 2)
assert _f(2) == 5 and _f(5) == -1 and _f(7) == 1 and all(yakin(turev(_f, x), _fp(x)) for x in (1, 3, 6))
_ust8 = sek(-.6, 7.6, 58, 120, [(lambda x: 2, 0, 2, KIRMIZI), (lambda x: -2, 2, 5, KIRMIZI), (lambda x: x - 5, 5, 7, KIRMIZI)],
            [(lambda x: 2, sifir, 0, 2, ACIKM), (lambda x: -2, sifir, 2, 5, PEMBEM), (lambda x: x - 5, sifir, 5, 7, ACIKM)],
            x_=(2, 5, 7), dikme=(2, 5), yazilar=[(1, .9, '+4', LACIVERT, 'middle', 0, 0), (3.5, -1, '−6', KIRMIZI, 'middle', 0, 0), (6.4, .45, '+2', LACIVERT, 'middle', 0, 0)], ad_y='f′')
_alt8 = sek(-.6, 7.6, 58, 140, [(_f, 0, 7, MAVI)], noktalar=[(0, 1, TURUNCU), (2, 5, TURUNCU), (5, -1, TURUNCU), (7, 1, TURUNCU)], x_=(2, 5, 7), dikme=(2, 5), y_=(1, 5), ad_y='f')
M8 = mantik_sayfa(7, B8, not_('Üstte f′, altta f (f(0) = 1). f′’nün altındaki her alan, f’deki değişimdir.') + '<div>' + _ust8 + _alt8 + '</div>'
    + tablo_(('x', '0', '2', '5', '7'), ('f(x)', '1', '1 + 4 = 5', '5 − 6 = −1', '−1 + 2 = 1')), ust=formul('f′ &gt; 0: f artar, &nbsp;f′ &lt; 0: f azalır', 'İşaret değişimi: ekstremum'))
_g8 = sek(-.6, 5.8, 34, 110, dogrular=[((0, 0), (2, 4), MAVI), ((2, 4), (5, 4), MAVI)], noktalar=[(2, 4, MAVI), (5, 4, MAVI)], x_=(2, 5), y_=(4,), dikme=(), ad_y='f′')
assert 1 + 2 * 4 / 2 + 3 * 4 == 17
A8 = ayt('alanla değer', 'Grafik f′’ye aittir ve f(0) = 1’dir. f(5) kaçtır?',
    ('[0, 2]: üçgen alanı 4 → f(2) = 5', '[2, 5]: dikdörtgen alanı 3 · 4 = 12', 'f(5) = 5 + 12 = <b class="cv">17</b>'), _g8)
def _kucult(s, k=.72):
    import re
    return re.sub(r'width="([\d.]+)" height="([\d.]+)"', lambda m: f'width="{float(m[1])*k:.0f}" height="{float(m[2])*k:.0f}"', s, count=1)
GR = {7: '<div style="padding-top:6px">' + yanyana((_kucult(Gs), 'Grafik I: sabit parçalar'), (_kucult(Gl), 'Grafik II: doğru')) + '</div>'}
bitir('İntegral 1', ['Ters türev', 'İntegral kuralları', 'Türev–integral ilişkisi', 'Başlangıç koşulu', 'Değişken değiştirme', 'Hareket problemleri', 'Değişim hızı', 'f′ grafiği'],
      'İNTEGRAL 1', [M1, M2, M3, M4, M5, M6, M7, M8], [A1, A2, A3, A4, A5, A6, A7, A8], GR)
