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

KONU = 'İntegral 1'
yaz_ozet(D, PID, KONU,
    ['Ters türev', 'İntegral kuralları', 'Türev–integral', 'Başlangıç koşulu', 'Değişken değiştirme',
     'Hareket', 'Değişim hızı', 'f′ grafiği'],
    [sayfa(b, e) for b, e in zip([B1, B2, B3, B4, B5, B6, B7, B8], EK)], sinav='AYT')

# uzun konu adı başlık kutusuna sığsın: eski özetin başlık biçimi korunur
_yol = os.path.join(D, 'konu-ozeti.html')
_h = open(_yol, encoding='utf-8').read()
_eski = f'<br>{KONU} – Konu Özeti</h1>'
assert _eski in _h
open(_yol, 'w', encoding='utf-8').write(_h.replace(_eski, '<br>' + 'İntegral 1 – Konu Özeti' + '</h1>'))
