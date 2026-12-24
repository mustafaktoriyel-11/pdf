"""AYT İntegral 2 konu özeti (mavi tema, 8 kutu, 4 sayfa). Kullanım: python3 uret.py  ->  konu-ozeti.html"""
import os, sys
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.dont_write_bytecode = True
from ayt_ozet import *

PID = 'ayt-integral-2-konu-ozeti'


def I(a, b):
    """Sınırlı integral işareti."""
    a, b = (str(v).replace('-', '−') for v in (a, b))
    return ('<span style="display:inline-flex;align-items:center;vertical-align:middle;margin-right:1px">'
            '<span style="font-family:DejaVu Serif;font-size:1.75em;font-weight:400;line-height:1">∫</span>'
            '<span style="display:inline-flex;flex-direction:column;justify-content:space-between;font-size:.66em;'
            f'line-height:1.05;height:2.75em;text-align:left"><span>{b}</span><span>{a}</span></span></span>')


def S(f, a, b, n=4000):
    """assert denetimleri için Simpson integrali."""
    h = (b - a) / n
    return (f(a) + f(b) + sum((4 if i % 2 else 2) * f(a + i * h) for i in range(1, n))) * h / 3


def boya(g, f, a, b, renk='#d5dcfb', n=60):
    """y = f(x) ile x ekseni arasını boyar (eksenlerin altında kalır)."""
    p = [(a + (b - a) * i / n, f(a + (b - a) * i / n)) for i in range(n + 1)]
    d = f'M{g.X(a)} {g.Y(0)}L' + 'L'.join(f'{g.X(x)} {g.Y(y)}' for x, y in p) + f'L{g.X(b)} {g.Y(0)}Z'
    g.g.insert(0, f'<path d="{d}" fill="{renk}"/>')


def dikdortgen(g, x0, x1, y):
    g.g.insert(0, f'<rect x="{g.X(x0)}" y="{g.Y(y)}" width="{g.X(x1) - g.X(x0):.2f}" height="{g.Y(0) - g.Y(y):.2f}" '
                  f'fill="#d5dcfb" stroke="{MAVI}" stroke-width="1.1"/>')


def sira(formuller, *p):
    """Solda alt alta formüller, yanında şekiller (başlık kutulu ilk sayfa için)."""
    return ('<div class="yandan" style="gap:6px">'
            + formul(*formuller)
            + ''.join(f'<div style="display:flex;flex-direction:column;align-items:center;font-size:11.5px;font-weight:700;'
                      f'color:{LACIVERT};line-height:15px">{sv}<span>{ad}</span></div>' for sv, ad in p) + '</div>')


# ================= 1. Riemann toplamı =================
fr = lambda x: x * x / 4 + 1


def riemann(kay):
    g = Graf(-.5, 4.6, -.5, 5.3, 41, 15, pay=13)
    for i in range(4):
        dikdortgen(g, i, i + 1, fr(i + kay))
    g.egri(fr, 0, 4, TURUNCU)
    for x in (1, 2, 3):
        g.isaret_x(x)
    g.isaret_x(4, 'b'); g.yazi(0, 0, 'a', '#222', 12, dx=-9, dy=15)
    return g.svg()


assert sum(fr(i) for i in range(4)) < S(fr, 0, 4) < sum(fr(i + 1) for i in range(4))
q = lambda x: 12 - x * x
sag = sum(q(i) for i in (1, 2, 3)); sol = sum(q(i) for i in (0, 1, 2))
assert sol == 31 and sag == 22 and sag < S(q, 0, 3) < sol and sol - sag == 9
assert 2 * (8 + 12 + 15) == 70
tb = ('<table class="tb" style="margin:0 auto 3px;font-size:12px;line-height:15px"><tr><th style="height:17px;padding:0 9px">t (sn)</th>'
      + ''.join(f'<td style="height:17px;padding:0 9px">{v}</td>' for v in (0, 2, 4, 6))
      + '</tr><tr><th style="height:17px;padding:0 9px">v (m/sn)</th>'
      + ''.join(f'<td style="height:17px;padding:0 9px">{v}</td>' for v in (5, 8, 12, 15)) + '</tr></table>')
B1 = kutu(1, 'Riemann Toplamı', 'n eşit parçaya böl; n büyüdükçe dikdörtgenler toplamı integrale yaklaşır.',
    sira((f"Δx = {kesir('b − a', 'n')}", f"<span>Σ f(x<sub>i</sub>) Δx → {I('a', 'b')} f</span>"),
         (riemann(0), 'Sol uç: artanda eksik'), (riemann(1), 'Sağ uç: artanda fazla')),
    ornek(1, 'f(x) = 12 − x², [0, 3] aralığı 3 eşit parça. Sol uç toplamı sağ uç toplamından kaç fazladır?',
          ['Sol: 12 + 11 + 8 = 31', 'Sağ: 11 + 8 + 3 = 22'], '31 − 22 = 9'),
    ornek(2, 'Sağ uç hızlarıyla [0, 6] sn aralığında alınan yolu tahmin et.' + tb,
          ['Δt = 2 sn', '2 · (8 + 12 + 15)'], '70 m'),
    hata('Azalan fonksiyonda sol uç toplamı', 'Gerçek alandan küçük', 'Gerçek alandan büyük'))

# ================= 2. Temel teorem =================
ft = lambda x: .12 * x * x + 1
g = Graf(-.6, 5.5, -.6, 4.8, 31, 17, pay=13)
boya(g, ft, 1.2, 4.2); g.egri(ft, 0, 5)
for x, ad in ((1.2, 'a'), (4.2, 'b')):
    g.kilavuz(x, ft(x)); g.isaret_x(x, ad)
g.yazi(2.8, .6, 'alan', LACIVERT, 13)
Ga = g.svg()
ort = S(ft, 1.2, 4.2) / 3
g = Graf(-.6, 5.5, -.6, 4.8, 31, 17, pay=13)
dikdortgen(g, 1.2, 4.2, ort); g.egri(ft, 0, 5, TURUNCU)
for x, ad in ((1.2, 'a'), (4.2, 'b')):
    g.kilavuz(x, ft(x)); g.isaret_x(x, ad)
g.cizgi_px(g.X(0), g.Y(ort), g.X(1.2), g.Y(ort), GRI, 1, True)
g.yazi(0, ort, 'ort', MAVI, 12, 'end', dx=-6, dy=-5)
Go = g.svg()
F = lambda x: 2 * x ** 1.5
assert yakin(S(lambda x: 3 * x ** .5, 1, 4), 14) and F(4) - F(1) == 14
k = 6
assert yakin(S(lambda x: 2 * x + 1, 1, k) / (k - 1), 8)
B2 = kutu(2, 'İntegralin Temel Teoremi', 'F′ = f ise üst sınırdaki F değerinden alt sınırdakini çıkar; sabit c sadeleşir.',
    sira((f"<span>{I('a', 'b')} f = F(b) − F(a)</span>", f"<span>ort = {kesir(1, 'b − a')} {I('a', 'b')} f</span>"),
         (Ga, 'Alan: F(b) − F(a)'), (Go, 'ort: aynı alanlı dikdörtgen')),
    ornek(1, f"{I(1, 4)} 3{kok('x')} dx kaçtır?",
          [f"F(x) = 2x{kok('x')}", 'F(4) − F(1) = 16 − 2'], '14'),
    ornek(2, 'f(x) = 2x + 1 fonksiyonunun [1, k] aralığındaki ortalama değeri 8 ise k kaçtır? (k &gt; 1)',
          [f"{kesir('k² + k − 2', 'k − 1')} = k + 2", 'k + 2 = 8'], 'k = 6'),
    hata(f"{I(0, 2)} 3x² dx", 'F(0) − F(2) = −8', 'F(2) − F(0) = 8'))

# ================= 3. Özellikler =================
def hucre(x):
    return f'<td style="height:38px;padding:1px 14px;font-weight:700;color:{LACIVERT}">{x}</td>'


tablo = ('<table class="tb">'
         f"<tr>{hucre(I('a', 'a') + ' f = 0')}{hucre(I('b', 'a') + ' f = − ' + I('a', 'b') + ' f')}</tr>"
         f"<tr>{hucre(I('a', 'b') + ' k·f = k ' + I('a', 'b') + ' f')}"
         f"{hucre(I('a', 'b') + ' (f ± g) = ' + I('a', 'b') + ' f ± ' + I('a', 'b') + ' g')}</tr>"
         f"<tr>{hucre(I('a', 'b') + ' f + ' + I('b', 'c') + ' f = ' + I('a', 'c') + ' f')}"
         f"{hucre(I('a', 'b') + ' f(x/2) dx = 2 ' + I('a/2', 'b/2') + ' f(u) du')}</tr></table>")
fo = lambda x: .2 * (x - 2.5) ** 2 + 1.4
g = Graf(-.4, 6, -.5, 4.2, 48, 16, pay=13)
boya(g, fo, .8, 2.8); boya(g, fo, 2.8, 5, '#ffe2c2'); g.egri(fo, .3, 5.4)
for x, ad in ((.8, 'a'), (2.8, 'b'), (5, 'c')):
    g.cizgi_px(g.X(x), g.Y(0), g.X(x), g.Y(fo(x)), GRI, 1, True); g.isaret_x(x, ad)
g.yazi(1.8, .6, 'a → b', LACIVERT, 12); g.yazi(3.9, .6, 'b → c', TURUNCU, 12)
Gp = g.svg()
assert yakin(S(lambda x: (x / 2) ** 2, 1, 4), 2 * S(lambda u: u * u, .5, 2))
assert 10 - (-3) == 13
assert (9 + 1) / 2 == 5 and 9 - 5 == 4
assert yakin(S(lambda t: 1, 0, 1), 1)
B3 = kutu(3, 'Belirli İntegralin Özellikleri', 'Belirli integral bir sayıdır (gerekirse k de): parçalara ayır, sabiti dışarı al, sınır dönerse işareti değiştir.',
    tablo + Gp,
    ornek(1, f"{I(0, 7)} f = 10 ve {I(7, 4)} f = 3 ise {I(0, 4)} f kaçtır?",
          [f"{I(4, 7)} f = −3", '10 = (istenen) + (−3)'], '13'),
    ornek(2, f"{I(2, 5)} (f + g) = 9 ve {I(2, 5)} (f − g) = 1 ise {I(5, 2)} g kaçtır?",
          [f"Farkları: 2 {I(2, 5)} g = 8", 'Sınırlar ters: işaret değişir.'], '−4'),
    hata(f"f(x) = 2x + {I(0, 1)} f(t) dt ise f′(x)", '2 + f(x)', '2 (integral sabit sayı)'))

# ================= 4. İşaretli alan =================
P = [(0, 0), (2, 3), (4, 0), (6, -2), (7, 0)]


def pl(x):
    for (a, ya), (b, yb) in zip(P, P[1:]):
        if a <= x <= b:
            return ya + (yb - ya) * (x - a) / (b - a)


assert yakin(S(pl, 0, 4, 400), 6) and yakin(S(pl, 4, 7, 300), -3)
g = Graf(-.5, 7.8, -2.4, 3.4, 34, 21)
boya(g, pl, 0, 4, n=40); boya(g, pl, 4, 7, '#fbd5d5', n=30)
for u, w in zip(P, P[1:]):
    g.parca(u, w)
g.isaret_x(2); g.isaret_x(4); g.isaret_x(7, ust=True)
g.yazi(2, 1.1, '+6', YESIL, 14); g.yazi(5.75, -.65, '−3', KIRMIZI, 14)
Gi = g.svg()
v = lambda t: 4 - 2 * t
assert yakin(S(v, 0, 3, 3000), 3) and yakin(S(lambda t: abs(v(t)), 0, 3, 3000), 5)
pp = lambda x: x * x - x - 2
assert yakin(S(pp, -1, 2), -9 / 2) and pp(-1) == 0 == pp(2)
B4 = kutu(4, 'İşaretli Alan', 'Eksen üstü artı, altı eksi sayılır; doğru parçalarında üçgen ve yamuk alanı kullan.',
    yandan((f"İntegral = üst − alt = 3", 'Toplam alan = üst + alt = 9',
            f"Yer değiştirme = {I('a', 'b')} v(t) dt", f"Alınan yol = {I('a', 'b')} |v(t)| dt"), Gi),
    ornek(1, 'v(t) = 4 − 2t (m/sn) hızıyla giden cisim 0 ile 3. sn arasında kaç metre yol alır?',
          ['t = 2’de yön değişir.', 'İleri 4 m, geri 1 m'], '5 m'),
    ornek(2, 'y = x² − x − 2 eğrisi ile x ekseni arasındaki kapalı bölgenin alanı kaçtır?',
          ['Kökler −1 ve 2; eğri arada eksenin altında.', f"{I(-1, 2)} (x² − x − 2) dx = −{kesir(9, 2)}"], kesir(9, 2)),
    hata('Alan sorulunca integral negatif çıktı', f"Alan = −{kesir(9, 2)}", f"Alan = {kesir(9, 2)}"))

# ================= 5. Parçalı ve mutlak değer =================
gm = lambda x: x * x - 2 * x
g = Graf(-1, 3.4, -1.5, 3.6, 46, 22)
boya(g, lambda x: abs(gm(x)), 0, 2)
g.egri(gm, -.8, 0, MAVI); g.egri(lambda x: abs(gm(x)), 0, 2); g.egri(gm, 2, 3)
pts = 'L'.join(f'{g.X(i / 30)} {g.Y(gm(i / 30))}' for i in range(61))
g.g.append(f'<path d="M{pts}" fill="none" stroke="{GRI}" stroke-width="1.6" stroke-dasharray="4 3"/>')
g.isaret_x(2)
g.yazi(2.75, 3.1, '|g|', MAVI, 13, 'end'); g.yazi(.45, -1.15, 'g', GRI, 13, 'end', egik=True)
Gm = g.svg()
g = Graf(-.5, 4.8, -1.5, 3.6, 40, 22)
boya(g, lambda x: .6 * x + .8, 0, 2); boya(g, lambda x: 3.6 - .5 * x, 2, 4, '#ffe2c2')
g.egri(lambda x: .6 * x + .8, 0, 2); g.egri(lambda x: 3.6 - .5 * x, 2, 4, TURUNCU)
g.cizgi_px(g.X(2), g.Y(0), g.X(2), g.Y(2), GRI, 1, True)
g.nokta(2, 2, bos=True); g.nokta(2, 2.6, TURUNCU)
g.isaret_x(2, 'c')
g.yazi(1, 2.5, 'f₁', MAVI, 13); g.yazi(3.2, 2.45, 'f₂', TURUNCU, 13)
Gc = g.svg()
xa = lambda x: x * abs(x)
assert yakin(S(xa, -1, 2, 3000), 7 / 3) and yakin(S(xa, -1, 0), -1 / 3) and yakin(S(xa, 0, 2), 8 / 3)
kk = 5
assert yakin(S(lambda x: 3 * x * x, 0, 1) + S(lambda x: kk, 1, 3), 11)
assert yakin(S(lambda x: abs(x ** 3), -1, 1, 2000), .5) and yakin(S(lambda x: x ** 3, -1, 1), 0)
B5 = kutu(5, 'Parçalı ve Mutlak Değer', 'Kuralın değiştiği noktada integrali böl; mutlak değerde önce kökleri bul.',
    formul(f"|g(x)| = {parcali(('g(x)', 'g(x) ≥ 0'), ('−g(x)', 'g(x) &lt; 0'))}",
           f"{I('a', 'b')} f = {I('a', 'c')} f₁ + {I('c', 'b')} f₂")
    + yanyana((Gm, 'Eksi kısım yukarı katlanır'), (Gc, 'Her parçada kendi kuralı')),
    ornek(1, f"{I(-1, 2)} x · |x| dx kaçtır?",
          [f"{I(-1, 0)} (−x²) dx + {I(0, 2)} x² dx", f"−{kesir(1, 3)} + {kesir(8, 3)}"], kesir(7, 3)),
    ornek(2, f"f(x) = {parcali(('3x²', 'x &lt; 1'), ('k', 'x ≥ 1'))} ve {I(0, 3)} f(x) dx = 11 ise k kaçtır?",
          [f"{I(0, 1)} 3x² dx + {I(1, 3)} k dx", '1 + 2k = 11'], 'k = 5'),
    hata(f"{I(-1, 1)} |x³| dx", f"{I(-1, 1)} x³ dx = 0", f"{kesir(1, 4)} + {kesir(1, 4)} = {kesir(1, 2)}"))

# ================= 6. Simetri =================
g = Graf(-2.8, 2.9, -.8, 4, 42, 26)
ce = lambda x: 3.2 - .7 * x * x
boya(g, ce, -1.9, 1.9); g.egri(ce, -1.9, 1.9)
for x, ad in ((-1.9, '−a'), (1.9, 'a')):
    g.kilavuz(x, ce(x)); g.isaret_x(x, ad)
Gce = g.svg()
g = Graf(-2.8, 2.9, -2.4, 2.4, 42, 26)
te = lambda x: .3 * x ** 3
boya(g, te, -1.9, 0, '#fbd5d5'); boya(g, te, 0, 1.9); g.egri(te, -1.95, 1.95)
for x, ad, ust in ((-1.9, '−a', True), (1.9, 'a', False)):
    g.kilavuz(x, te(x)); g.isaret_x(x, ad, ust=ust)
g.yazi(1.45, .25, '+', YESIL, 15); g.yazi(-1.45, -.5, '−', KIRMIZI, 15)
Gte = g.svg()
assert 18 / 2 - 2 == 7
ft6 = lambda x: x ** 3 - 4 * x + .0          # tek fonksiyon örneği
assert yakin(S(ft6, -1, 1), 0) and yakin(S(ft6, -1, 3), S(ft6, 1, 3))
assert yakin(S(lambda x: x, -1, 3), 4)
B6 = kutu(6, 'Simetri: Tek ve Çift', 'Sınırlar −a ve a ise önce fonksiyonun tek mi çift mi olduğuna bak.',
    formul(f"Çift, f(−x) = f(x): {I('−a', 'a')} f = 2 {I(0, 'a')} f",
           f"Tek, f(−x) = −f(x): {I('−a', 'a')} f = 0")
    + yanyana((Gce, 'Çift: iki yan eşit (x², x⁴, sabit)'), (Gte, 'Tek: alanlar götürür (x, x³)')),
    ornek(1, f"f çift fonksiyon, {I(-4, 4)} f = 18 ve {I(0, 1)} f = 2 ise {I(1, 4)} f kaçtır?",
          [f"{I(0, 4)} f = 9", '9 − 2'], '7'),
    ornek(2, f"f tek fonksiyon ve {I(-1, 3)} f = 6 ise {I(1, 3)} f kaçtır?",
          [f"{I(-1, 3)} f = {I(-1, 1)} f + {I(1, 3)} f", f"6 = 0 + {I(1, 3)} f"], '6'),
    hata(f"{I(-1, 3)} x dx (sınırlar simetrik değil)", 'x tek, sonuç 0', 'Sonuç 4'))

# ================= 7. İntegralin türevi =================
fy = lambda t: .45 * (t - 1.2) * (t - 4.2)
g = Graf(-.6, 5.6, -1.8, 2.8, 66, 29)
boya(g, fy, 0, 1.2); boya(g, fy, 1.2, 4.2, '#fbd5d5'); boya(g, fy, 4.2, 5.1)
g.egri(fy, 0, 5.1)
g.nokta(1.2, 0, TURUNCU); g.nokta(4.2, 0, TURUNCU)
g.yazi(1.2, 0, 'x₁', '#222', 12, 'start', dx=4, dy=-8); g.yazi(4.2, 0, 'x₂', '#222', 12, 'end', dx=-5, dy=-8)
g.yazi(2.7, 1.75, 'x₁: F yerel maks. (+ → −)', TURUNCU, 12)
g.yazi(2.7, .9, 'x₂: F yerel min. (− → +)', TURUNCU, 12)
g.yazi(5.35, 1.5, 'f', MAVI, 14, egik=True)
Gf = g.svg().replace('>x</text>', '>t</text>')
F7 = lambda x: S(lambda t: t * t + 1, x, 5)
assert yakin(turev(F7, 3), -10)
F8 = lambda x: S(lambda t: t ** 3 + 1, 1, x)
assert yakin(F8(1), 0) and yakin(turev(F8, 1), 2)
B7 = kutu(7, 'İntegralin Türevi', 'Üst sınırı t yerine yaz, sınırın türeviyle çarp; alt sınır değişkense işaret eksi.',
    formul(f"{kesir('d', 'dx')} {I('a', 'g(x)')} f(t) dt = f(g(x)) · g′(x)",
           f"{kesir('d', 'dx')} {I('x', 'a')} f(t) dt = −f(x)")
    + '<div style="text-align:center;font-weight:700;color:#0b1a7a">F(x) = ' + I('a', 'x')
    + ' f(t) dt: f’nin işaret değiştirdiği yerde F’nin yerel uç noktası var.</div>' + Gf,
    ornek(1, f"F(x) = {I('x', 5)} (t² + 1) dt ise F′(3) kaçtır?",
          ['F′(x) = −(x² + 1)', 'F′(3) = −(9 + 1)'], '−10'),
    ornek(2, f"F(x) = {I(1, 'x')} (t³ + 1) dt eğrisinin x = 1’deki teğetinin denklemi nedir?",
          ['F(1) = 0', 'F′(x) = x³ + 1, F′(1) = 2'], 'y = 2x − 2'),
    hata(f"{kesir('d', 'dx')} {I(0, 'x²')} f(t) dt", 'f(x²)', 'f(x²) · 2x'))

# ================= 8. Değişken değiştirme =================
def eksenler():
    o = ['<svg class="graf" viewBox="0 0 460 124" width="460" height="124">']
    def yaz_(x, y, m, renk=LACIVERT, boy=14, hiza='middle'):
        o.append(f'<text x="{x}" y="{y}" text-anchor="{hiza}" font-family="DejaVu Sans" font-size="{boy}" '
                 f'font-weight="700" fill="{renk}">{m}</text>')
    for y, a, b, renk, ad in ((28, 'a', 'b', MAVI, 'x'), (96, 'g(a)', 'g(b)', TURUNCU, 'u')):
        o.append(f'<line x1="50" y1="{y}" x2="410" y2="{y}" stroke="#222" stroke-width="1.2"/>'
                 f'<path d="M416 {y}l-8-3.6v7.2z" fill="#222"/>'
                 f'<line x1="130" y1="{y}" x2="330" y2="{y}" stroke="{renk}" stroke-width="5"/>')
        for x, m in ((130, a), (330, b)):
            o.append(f'<circle cx="{x}" cy="{y}" r="5" fill="{renk}"/>')
            yaz_(x, y - 12 if y < 60 else y + 23, m)
        yaz_(432, y + 5, ad, renk)
    for x in (130, 330):
        o.append(f'<line x1="{x}" y1="39" x2="{x}" y2="80" stroke="{GRI}" stroke-width="1.6"/>'
                 f'<path d="M{x} 87l-4.5-9h9z" fill="{GRI}"/>')
    yaz_(230, 67, 'u = g(x)', LACIVERT, 14)
    return ''.join(o) + '</svg>'


assert yakin(S(lambda x: 3 * x * x / (x ** 3 + 1) ** 2, 0, 2), 8 / 9)
fz = lambda x: 1.5 * x + .5     # f(1)=2, f(3)=5
assert fz(1) == 2 and fz(3) == 5 and yakin(S(lambda x: 2 * fz(x) * turev(fz, x), 1, 3), 21)
assert yakin(S(lambda x: 2 * x * (x * x - 1) ** 4, 0, 2), S(lambda u: u ** 4, -1, 3))
B8 = kutu(8, 'Belirli İntegralde Sınır Değiştirme', 'u seçince du’yu yaz ve sınırları da u’ya çevir; x’e dönmene gerek kalmaz.',
    formul('u = g(x)', 'du = g′(x) dx',
           f"{I('a', 'b')} f(g(x)) · g′(x) dx = {I('g(a)', 'g(b)')} f(u) du") + eksenler(),
    ornek(1, f"{I(0, 2)} {kesir('3x²', '(x³ + 1)²')} dx kaçtır?",
          [f"u = x³ + 1: {I(1, 9)} {kesir('du', 'u²')}", f"1 − {kesir(1, 9)}"], kesir(8, 9)),
    ornek(2, f"f(1) = 2, f(3) = 5 ve f′ sürekli ise {I(1, 3)} 2 f(x) · f′(x) dx kaçtır?",
          [f"u = f(x): {I(2, 5)} 2u du", '25 − 4'], '21'),
    hata(f"{I(0, 2)} 2x (x² − 1)⁴ dx, u = x² − 1", f"{I(0, 2)} u⁴ du", f"{I(-1, 3)} u⁴ du"))

yaz(D, PID, 'İntegral 2', 'İntegral 2 – Konu Özeti',
    ['Riemann toplamı', 'Temel teorem', 'Özellikler', 'İşaretli alan', 'Mutlak değer',
     'Simetri', 'İntegralin türevi', 'Sınır değiştirme'],
    '', 'İNTEGRAL 2', [[B1, B2], [B3, B4], [B5, B6], [B7, B8]])
