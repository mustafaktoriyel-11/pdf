"""AYT İntegral 2 konu özeti (mavi tema, 8 konu, konu başına 2 sayfa). Kullanım: python3 uret.py  ->  konu-ozeti.html"""
import os, sys
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.dont_write_bytecode = True
from ayt_ozet import *
from ozet_yeni import denemeler, sik_hata


# 2 sayfalık düzen: kutu ve hata parça olarak tutulur
def kutu(*p):
    return p


def hata(durum, yanlis, dogru):
    return (durum, yanlis, dogru)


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
    sira((f"<span>{I('a', 'b')} f = F(b) − F(a)</span>",),
         (Ga, 'Alan: F(b) − F(a)')),
    ornek(1, f"{I(1, 4)} 3{kok('x')} dx kaçtır?",
          [f"F(x) = 2x{kok('x')}", 'F(4) − F(1) = 16 − 2'], '14'),
    ornek(2, f"{I(1, 'k')} (2x + 1) dx = 18 ise k kaçtır? (k &gt; 1)",
          ['k² + k − 2 = 18', '(k − 4)(k + 5) = 0'], 'k = 4'),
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
B7 = kutu(7, 'İntegralin Türevi', 'Üst sınırı x olan integralin türevi, t yerine x yazılmış fonksiyondur.',
    formul(f"F(x) = {I('a', 'x')} f(t) dt ⇒ F′(x) = f(x)")
    + '<div style="text-align:center;font-weight:700;color:#0b1a7a">F(x) = ' + I('a', 'x')
    + ' f(t) dt: f’nin işaret değiştirdiği yerde F’nin yerel uç noktası var.</div>' + Gf,
    ornek(1, f"F(x) = {I(0, 'x')} (t² + 1) dt ise F′(3) kaçtır?",
          ['F′(x) = x² + 1', 'F′(3) = 9 + 1'], '10'),
    ornek(2, f"F(x) = {I(1, 'x')} (t³ + 1) dt eğrisinin x = 1’deki teğetinin denklemi nedir?",
          ['F(1) = 0', 'F′(x) = x³ + 1, F′(1) = 2'], 'y = 2x − 2'),
    hata(f"F(x) = {I(0, 'x')} (t² + 1) dt ise F′(x)", f"{kesir('x³', 3)} + x", 'x² + 1'))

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

def _sq(q, svg):
    return q + '<div style="margin-top:3px">' + svg + '</div>'
assert sum(i*i for i in (1,2,3,4)) == 30 and 3+5+7 == 15 and 18 + 10 - 2 == 26
assert yakin(sayim(lambda x: 3*x*x+1, 0, 2), 10) and yakin(sayim(lambda x: 3*x*x, 0, 3)/3, 9)
assert yakin(sayim(lambda x: 2*x - 4, 0, 2), -4) and yakin(sayim(lambda t: abs(3*t*t-12*t+9), 0, 3, 6000), 8, 1e-5)
assert yakin(sayim(lambda x: abs(x-1), 0, 3, 6000), 2.5, 1e-5) and yakin(sayim(lambda x: abs(x*x-2*x), 0, 4, 8000), 8, 1e-5)
assert yakin(sayim(lambda x: 3*x*x + x**5, -1, 1), 2)
assert yakin(sayim(lambda x: x*x-4*x+3, 0, 1), 4/3) and yakin(sayim(lambda x: 2*x*(x*x+1)**3, 0, 1), 15/4)
_d4 = sek(-.3, 4.5, 30, 80, dogrular=[((0, 2), (4, -2), MAVI)], x_=(2, 4), y_=(2, -2))
EK = [
 ('Eğri altındaki alanı doğrudan hesaplayamayız ama dikdörtgeni hesaplarız; dikdörtgenler inceldikçe taşan ve eksik kalan parçalar sıfıra gider.',
  'Azalan fonksiyonda her aralığın sol ucu en yüksek noktadır; dikdörtgen taşar.',
  [('f(x) = x², [0, 4] aralığı 4 eşit parça. Sağ uç toplamı kaçtır?', '30'),
   ('f(x) = 2x + 1, [1, 4] aralığı 3 eşit parça. Sol uç toplamı kaçtır?', '15'),
   ('f artan; [0, 4] aralığı 4 eşit parçaya bölünüyor. Sol uç toplamı 18, f(0) = 2 ve f(4) = 10 ise sağ uç toplamı kaçtır?', '26')]),
 ('F biriken alanı ölçtüğü için F(b) − F(a) yalnız a ile b arasında birikeni verir; + c iki terimde de olduğundan sadeleşir.',
  'Sıra her zaman üst eksi alttır.',
  [(f"{I(1, 3)} 2x dx kaçtır?", '8'), (f"{I(0, 2)} (3x² + 1) dx kaçtır?", '10'),
   (f"{I(0, 'k')} 3x² dx = 27 ise k kaçtır?", '3')]),
 ('İntegral ince şeritlerin toplamıdır; toplamda sabit dışarı alınır, parçalar uç uca eklenir.',
  'Sınırları sayı olan integral bir sayıdır; sayının türevi sıfırdır.',
  [(f"{I(2, 5)} f = 4 ise {I(2, 5)} 3f kaçtır?", '12'), (f"{I(1, 6)} f = 10 ve {I(1, 3)} f = 4 ise {I(3, 6)} f kaçtır?", '6'),
   (f"f(x) = 2x + {I(0, 2)} f(t) dt ise f(1) kaçtır?", '−2')]),
 ('Eksen altında f(x) negatiftir; f(x) · Δx de negatif çıkar. Alan ise uzunluk gibi negatif olmaz.',
  'Bölge tümüyle eksenin altındaysa integralin mutlak değerini al.',
  [(_sq('Doğru ile x ekseni arasında, [0, 4] aralığında kalan toplam alan kaçtır?', _d4), '4'),
   (f"{I(0, 2)} (2x − 4) dx kaçtır?", '−4'),
   ('v(t) = 3t² − 12t + 9 (m/sn) ise 0 ile 3. saniye arasında alınan yol kaç metredir?', '8 m')]),
 ('Tek bir kural bütün aralıkta geçerli değilse tek integral yazılamaz; kuralın değiştiği yerden ayırırız.',
  'x³ tek fonksiyondur, integrali sıfırdır; |x³| ise hiçbir yerde negatif değildir.',
  [(f"{I(0, 3)} |x − 1| dx kaçtır?", kesir(5, 2)),
   (f"f(x) = {parcali(('2x', 'x &lt; 2'), ('4', 'x ≥ 2'))} ise {I(0, 5)} f kaçtır?", '16'),
   (f"{I(0, 4)} |x² − 2x| dx kaçtır?", '8')]),
 ('Çift fonksiyonda soldaki her şeridin sağda aynısı vardır; tek fonksiyonda ters işaretlisi vardır.',
  'Simetri kısa yolu yalnız sınırlar −a ve a iken çalışır.',
  [(f"{I(-2, 2)} x³ dx kaçtır?", '0'), (f"{I(-1, 1)} (3x² + x⁵) dx kaçtır?", '2'),
   (f"f tek, {I(0, 5)} f = 7 ve {I(0, 2)} f = 3 ise {I(-2, 5)} f kaçtır?", '4')]),
 ('Üst sınır ilerleyince alana f(x) yüksekliğinde ince bir şerit eklenir.',
  'Türev, integrali geri alır; yeniden integral alınmaz.',
  [(f"F(x) = {I(0, 'x')} (t² + 3) dt ise F′(2) kaçtır?", '7'),
   (f"F(x) = {I(1, 'x')} (3t² − 1) dt ise F′(2) kaçtır?", '11'),
   (f"F(x) = {I(0, 'x')} (t² − 4t + 3) dt fonksiyonunun yerel maksimum değeri kaçtır?", kesir(4, 3))]),
 ('u = g(x) yeni bir eksendir; integralin uçları da bu eksende ölçülmelidir.',
  'x = 0 iken u = −1, x = 2 iken u = 3 olur.',
  [(f"{I(0, 1)} 2x (x² + 1)³ dx kaçtır?", kesir(15, 4)),
   (f"{I(0, 4)} x · {kok('x² + 9')} dx kaçtır?", kesir(98, 3)),
   (f"{I(0, 8)} f = 12 ise {I(0, 2)} x² · f(x³) dx kaçtır?", '4')]),
]

KUTULAR = [B1, B2, B3, B4, B5, B6, B7, B8]
# 1. n büyüdükçe
_fr = lambda x: x * x / 4 + 1
def _rp(n):
    d = 4 / n
    g = Graf(-.3, 4.4, -.4, 5.3, 36, 26, pay=15)
    for i in range(n):
        dikdortgen(g, i * d, (i + 1) * d, _fr(i * d))
    g.egri(_fr, 0, 4, TURUNCU)
    g.isaret_x(4)
    g.w += 4
    return g.svg(), sum(_fr(i * d) * d for i in range(n))
_R = {n: _rp(n) for n in (4, 8, 16)}
assert yakin(sayim(_fr, 0, 4), 28 / 3) and _R[4][1] < _R[8][1] < _R[16][1] < 28 / 3
M1 = mantik_sayfa(0, B1, not_('y = x²/4 + 1, [0, 4]: dikdörtgen sayısını artır, boşluk küçülür.')
    + izgara(3, *[kart(f'n = {n}', _R[n][0], f'toplam {sayi(_R[n][1])}') for n in (4, 8, 16)]).replace('gap:8px', 'gap:4px')
    + tablo_(('n', '4', '8', '16', '→ ∞'), ('sol uç toplamı', sayi(_R[4][1]), sayi(_R[8][1]), sayi(_R[16][1]), f'<b style="color:{KIRMIZI}">{kesir(28, 3)} ≈ 9,33</b>')),
    ust=formul(f"Δx = {kesir('b − a', 'n')}", f"<span>Σ f(x<sub>i</sub>) Δx → {I('a', 'b')} f</span>") + yanyana((riemann(0), 'Sol uç: artanda eksik'), (riemann(1), 'Sağ uç: artanda fazla')))
assert abs(sum((k / 3000) ** 2 for k in range(1, 3001)) / 3000 - 1 / 3) < 1e-3
A1 = ayt('sağ uç toplamı', 'f(x) = x², [0, 2] aralığı 4 eşit parça. Sağ uç toplamı kaçtır?',
    (f"Δx = {kesir(1, 2)}", f"{kesir(1, 2)} · ({kesir(1, 4)} + 1 + {kesir(9, 4)} + 4)", f"<b class=\"cv\">{kesir(15, 4)}</b>"))
assert .5 * (.25 + 1 + 2.25 + 4) == 3.75
# 2. alan farkı
def _fark(a, b):
    f = lambda t: .45 * t + .8
    return sek(-.3, 4.6, 32, 120, [(f, 0, 4.3, MAVI)], [(f, sifir, a, b, ACIKM)], x_=(1, 3.5) if False else (), dikme=(),
               yazilar=[(1, 0, 'a', LACIVERT, 'middle', 0, 16), (3.5, 0, 'b', LACIVERT, 'middle', 0, 16)])
M2 = mantik_sayfa(1, B2, not_('F(x): 0’dan x’e kadar biriken alan olsun.')
    + izgara(3, kart('F(b)', _fark(0, 3.5), 'b’ye kadar'), kart('− F(a)', _fark(0, 1), 'a’ya kadar'), kart('= aradaki alan', _fark(1, 3.5), f'<b>{I("a", "b")} f</b>')).replace('gap:8px', 'gap:4px'),
    ust=formul(f"<span>{I('a', 'b')} f = F(b) − F(a)</span>") + yanyana((Ga, 'Alan: F(b) − F(a)')))
assert yakin(sayim(lambda x: 2 * x - 2, 1, 4), 9)
A2 = ayt('sınır bilinmiyor', f"a &gt; 1 ve {I(1, 'a')} (2x − 2) dx = 9 ise a kaçtır?",
    ('F(x) = x² − 2x', 'F(a) − F(1) = a² − 2a + 1 = (a − 1)²', '(a − 1)² = 9 → a = <b class="cv">4</b>'))
# 3. özellikler resimle
_fo2 = lambda x: .25 * (x - 2) ** 2 + 1
def _oz(boyalar, f=_fo2):
    return sek(-.3, 4.6, 42, 115, [(f, .2, 4.3, MAVI)], [(f, sifir, a, b, r) for a, b, r in boyalar])
M3 = mantik_sayfa(2, B3, izgara(2, kart('Parçala', _oz(((.6, 2.2, ACIKM), (2.2, 4, SARIM))), 'mavi + turuncu = tamamı'),
    kart('Sabit çarpan', _oz(((.6, 4, ACIKM),), lambda x: 1.7 * _fo2(x)), 'boyu k katı → alan k katı'))
    + not_('Sınırlar ters dönerse Δx negatif olur: sonuç işaret değiştirir.'), ust=tablo)
assert 2 * 8 + 6 == 22
A3 = ayt('parçala ve dağıt', f"{I(1, 5)} f = 12 ve {I(3, 5)} f = 4 ise {I(1, 3)} (2f(x) + 3) dx kaçtır?",
    (f"{I(1, 3)} f = 12 − 4 = 8", f"2 · 8 + {I(1, 3)} 3 dx", '16 + 6 = <b class="cv">22</b>'))
# 4. birikim fonksiyonu
def _g(x):
    return sayim(pl, 0, x, 400) if x > 0 else 0
def _gx(x):
    top = 0
    for (a, ya), (b, yb) in zip(P, P[1:]):
        if x <= a:
            break
        u = min(x, b)
        top += (ya + pl(u)) / 2 * (u - a)
    return top
assert yakin(_gx(4), 6) and yakin(_gx(7), 3)
_u4 = sek(-.5, 7.8, 56, 140, dogrular=[(u, w, MAVI) for u, w in zip(P, P[1:])], boyalar=[(pl, sifir, 0, 4, ACIKM), (pl, sifir, 4, 7, PEMBEM)],
          x_=(2, 4, 7), y_=(3, -2), dikme=(4,), yazilar=[(2, 1.1, '+6', YESIL, 'middle', 0, 0), (5.7, -.7, '−3', KIRMIZI, 'middle', 0, 0)], ad_y='f')
_a4 = sek(-.5, 7.8, 56, 130, [(_gx, 0, 7, YESIL)], noktalar=[(4, 6, TURUNCU), (7, 3, TURUNCU)], x_=(2, 4, 7), y_=(3, 6), dikme=(4,), ad_y='g')
M4 = mantik_sayfa(3, B4, not_(f'Üstte f, altta g(x) = {I(0, "x")} f: alan biriktikçe g artar, eksi alan gelince azalır.') + '<div>' + _u4 + _a4 + '</div>',
    ust=formul('İntegral = üst − alt', 'Toplam alan = üst + alt', f"Yer değiştirme = {I('a', 'b')} v dt", f"Alınan yol = {I('a', 'b')} |v| dt").replace('class="formul"', 'class="formul" style="font-size:13.5px"'))
A4 = ayt('biriken alan fonksiyonu', f"Grafikteki f için g(x) = {I(0, 'x')} f(t) dt. g’nin en büyük değeri ile g(7)’nin toplamı kaçtır?",
    ('g′ = f: g, x = 4’e kadar artar', 'En büyük g(4) = 6', 'g(7) = 6 − 3 = 3; toplam <b class="cv">9</b>'), Gi)
# 5. katlama
_h = lambda x: x * x - 4
def _m5(kat):
    f = (lambda x: abs(_h(x))) if kat else _h
    return sek(-.5, 3.6, 46, 140, [(f, 0, 3.2, MAVI)], [(f, sifir, 0, 2, PEMBEM if not kat else ACIKM), (f, sifir, 2, 3, ACIKM)], x_=(2, 3))
M5 = mantik_sayfa(4, B5, not_('|x² − 4|, [0, 3]: eksenin altındaki parça yukarı katlanır.')
    + izgara(2, kart('① g(x) = x² − 4', _m5(False), 'x = 2’de işaret değişir'), kart('② |g(x)|', _m5(True), 'iki parça da artı')))
assert yakin(sayim(lambda x: abs(x * x - 4), 0, 3, 6000), 23 / 3, 1e-5)
A5 = ayt('katla ve böl', f"{I(0, 3)} |x² − 4| dx kaçtır?",
    (f"{I(0, 2)} (4 − x²) dx = {kesir(16, 3)}", f"{I(2, 3)} (x² − 4) dx = {kesir(7, 3)}", f"Toplam <b class=\"cv\">{kesir(23, 3)}</b>"))
# 6. simetri
def _s6(f, iki):
    return sek(-2.6, 2.6, 44, 140, [(f, -2.1, 2.1, MAVI)], [(f, sifir, -2, 0, ACIKM if iki else PEMBEM), (f, sifir, 0, 2, ACIKM)], x_=(-2, 2))
M6 = mantik_sayfa(5, B6, not_('Sağ tarafı çizince sol taraf bellidir:')
    + izgara(2, kart('Çift: y eksenine göre ayna', _s6(lambda x: x * x / 2 + .5, True), 'alanlar aynı → <b>2 kat</b>'),
             kart('Tek: orijine göre dönme', _s6(lambda x: x ** 3 / 4, False), 'biri +, biri − → <b>0</b>')))
assert yakin(sayim(lambda x: x ** 3 + 3 * x * x + x * abs(x), -2, 2), 16)
A6 = ayt('karışık toplam', f"{I(-2, 2)} (x³ + 3x² + x · |x|) dx kaçtır?",
    ('x³ tek, x·|x| de tek: ikisi 0 verir', '3x² çift', f"2 · {I(0, 2)} 3x² dx = 2 · 8 = <b class=\"cv\">16</b>"))
# 7. f ve F alt alta
_Fy = lambda x: .45 * (x ** 3 / 3 - 2.7 * x * x + 5.04 * x)
assert yakin(turev(_Fy, 2), fy(2))
_u7 = sek(-.6, 5.8, 70, 130, [(fy, 0, 5.2, KIRMIZI)], [(fy, sifir, 0, 1.2, ACIKM), (fy, sifir, 1.2, 4.2, PEMBEM), (fy, sifir, 4.2, 5.2, ACIKM)],
          dikme=(1.2, 4.2), yazilar=[(1.2, 0, 'x₁', LACIVERT, 'start', 4, -8), (4.2, 0, 'x₂', LACIVERT, 'end', -4, -8)], ad_x='t', ad_y='f')
_a7 = sek(-.6, 5.8, 70, 130, [(_Fy, 0, 5.2, MAVI)], noktalar=[(1.2, _Fy(1.2), TURUNCU), (4.2, _Fy(4.2), TURUNCU)], dikme=(1.2, 4.2), ad_y='F')
M7 = mantik_sayfa(6, B7, not_(f'F(x) = {I("a", "x")} f(t) dt: sınırı azıcık ilerletince alana f(x) yüksekliğinde ince bir şerit eklenir. Yani F′ = f.')
    + '<div>' + _u7 + _a7 + '</div>' + not_('f’nin işaret değiştirdiği yerde F’nin yerel uç noktası var.<br>x₁: F yerel maks. (f: + → −) • x₂: F yerel min. (f: − → +)'),
    ust=formul(f"F(x) = {I('a', 'x')} f(t) dt ⇒ F′(x) = f(x)").replace('class="formul"', 'class="formul" style="font-size:14px"'))
A7 = ayt('en küçük değer', f"F(x) = {I(0, 'x')} (2t − 4) dt fonksiyonunun en küçük değeri kaçtır?",
    ('F′(x) = 2x − 4 = 0 → x = 2', f"F(2) = {I(0, 2)} (2t − 4) dt", '<b class="cv">−4</b>'))
assert yakin(sayim(lambda t: 2 * t - 4, 0, 2), -4)
# 8. aynı alan
_x8 = lambda x: 2 * x * (x * x) / 2
_u8 = lambda u: u / 2
assert yakin(sayim(_x8, 0, 2), sayim(_u8, 0, 4)) and yakin(sayim(_x8, 0, 2), 4)
M8 = mantik_sayfa(7, B8, not_(f'{I(0, 2)} x³ dx ile {I(0, 4)} u/2 du: u = x² ile ekseni esnetirsin, alan değişmez.')
    + izgara(2, kart('x dünyası: y = x³', sek(-.4, 2.6, 62, 150, [(_x8, 0, 2, MAVI)], [(_x8, sifir, 0, 2, ACIKM)], x_=(2,)), 'alan 4'),
             kart('u dünyası: y = u/2', sek(-.6, 4.8, 36, 150, [(_u8, 0, 4, TURUNCU)], [(_u8, sifir, 0, 4, SARIM)], x_=(4,), ad_x='u'), 'alan 4')))
assert yakin(sayim(lambda x: x * (x * x + 16) ** .5, 0, 3), 61 / 3)
A8 = ayt('köklü ifade', f"{I(0, 3)} x · {kok('x² + 16')} dx kaçtır?",
    ('u = x² + 16, du = 2x dx; sınırlar 16 ve 25', f"{kesir(1, 2)} {I(16, 25)} {kok('u')} du = {kesir(1, 3)} (125 − 64)", f"<b class=\"cv\">{kesir(61, 3)}</b>"))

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

_P = [
    tahta('f(x) = x², [0, 2], 4 eşit parça', ('Δx = 0,5', ''), ('sol uç: 0,5 · (0 + 0,25 + 1 + 2,25) = 1,75', ''), ('sağ uç: 0,5 · (0,25 + 1 + 2,25 + 4) = 3,75', ''), ('1,75 &lt; alan &lt; 3,75', 'f artan')),
    tahta(f"{I(1, 3)} 2x dx", ('F(x) = x²', 'ters türev'), ('F(3) − F(1)', 'üst − alt'), ('= 9 − 1 = 8', '')),
    tahta(f"{I(1, 4)} f = 5 ve {I(4, 6)} f = 2 ise", (f"{I(1, 6)} f = 5 + 2 = 7", 'parçalar eklenir'), (f"{I(4, 1)} f = −5", 'sınır döndü'), (f"{I(1, 4)} 3f = 15", 'sabit dışarı')),
    tahta('f(x) = x − 2, [0, 4]', (f"{I(0, 4)} (x − 2) dx = 0", 'integral: üst − alt'), ('alan = 2 + 2 = 4', 'alan: üst + alt')),
    tahta(f"{I(0, 3)} |x − 1| dx", ('x = 1’de kural değişir', 'böl'), (f"{I(0, 1)} (1 − x) dx = {kesir(1, 2)}", ''), (f"{I(1, 3)} (x − 1) dx = 2", ''), (f"toplam {kesir(5, 2)}", '')),
    tahta('Sınırlar −2 ve 2', (f"{I(-2, 2)} x³ dx = 0", 'tek'), (f"{I(-2, 2)} 3x² dx = 2 · {I(0, 2)} 3x² dx = 16", 'çift')),
    tahta(f"F(x) = {I(0, 'x')} (t² − 4) dt", ('F′(x) = x² − 4', ''), ('F′(3) = 5', ''), ('x = −2: + → −', 'yerel maks.'), ('x = 2: − → +', 'yerel min.')),
    tahta(f"{I(0, 1)} 2x (x² + 1)³ dx", ('u = x² + 1, du = 2x dx', ''), ('x = 0 → u = 1, x = 1 → u = 2', 'sınırları çevir'), (f"{I(1, 2)} u³ du = {kesir(15, 4)}", '')),
]
M1, M2, M3, M4, M5, M6, M7, M8 = [tsayfa(i + 1, KUTULAR[i], EK[i][0], _P[i], KUTULAR[i][3]) for i in range(8)]
bitir('İntegral 2', ['Riemann toplamı', 'Temel teorem', 'Özellikler', 'İşaretli alan', 'Mutlak değer', 'Simetri', 'İntegralin türevi', 'Sınır değiştirme'],
      'İNTEGRAL 2', [M1, M2, M3, M4, M5, M6, M7, M8], [A1, A2, A3, A4, A5, A6, A7, A8])
