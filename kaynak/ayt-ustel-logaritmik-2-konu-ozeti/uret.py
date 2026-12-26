"""AYT Üstel–Logaritmik 2 konu özeti (mavi tema, 8 konu, 8 sayfa: yeni düzen). Kullanım: python3 uret.py  ->  konu-ozeti.html"""
import os, sys
from math import log, log2, log10, floor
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


PID = 'ayt-ustel-logaritmik-2-konu-ozeti'
L = lambda a, x: log(x) / log(a)
us = lambda m: f'<sup>{m}</sup>'
al = lambda m: f'<sub>{m}</sub>'
_formul = formul


def formul(*f):
    """Alt/üst simgeler flex boşluğuyla ayrılmasın diye her formül tek span içinde."""
    return _formul(*(f'<span>{x}</span>' for x in f))


izgara = [i / 100 for i in range(-600, 1201)]


def coz(kosul):
    """x ∈ [−6, 12] ızgarasında koşulu sağlayanlar (tanımsız olanlar sayılmaz)."""
    s = []
    for x in izgara:
        try:
            if kosul(x):
                s.append(x)
        except (ValueError, ZeroDivisionError):
            pass
    return s


def tablo(*satirlar):
    return '<table class="tb">' + ''.join(
        '<tr>' + ''.join(f'<{"th" if i == 0 or j == 0 else "td"}>{h}</{"th" if i == 0 or j == 0 else "td"}>'
                         for j, h in enumerate(s)) + '</tr>' for i, s in enumerate(satirlar)) + '</table>'


# ================= 1. Logaritma fonksiyonunun grafiği =================
g = Graf(-.7, 8.6, -2.6, 2.8, 33, 15)
g.egri(lambda x: L(2, x), .18, 6.9, n=300)
g.egri(lambda x: L(4, x), .04, 6.9, TURUNCU, n=300)
g.isaret_x(1); g.nokta(1, 0)
for a, c in ((2, MAVI), (4, TURUNCU)):
    g.kilavuz(a, 1); g.nokta(a, 1, c); g.isaret_x(a)
g.cizgi_px(g.X(0), g.Y(1), g.X(4), g.Y(1), GRI, 1, True); g.isaret_y(1)
g.yazi(5.6, L(2, 5.6), 'log₂ x', MAVI, 13, 'end', dy=-9)
g.yazi(6.9, L(4, 6.9), 'log₄ x', TURUNCU, 13, 'start', dx=6, dy=4)
Ga = g.svg()
g = Graf(-.7, 6.6, -2.8, 3, 29, 14)
g.egri(lambda x: L(.5, x), .13, 6, n=300)
g.isaret_x(1); g.nokta(1, 0); g.isaret_x(.5, ''); g.kilavuz(.5, 1); g.nokta(.5, 1)
g.yazi(4, L(.5, 4), 'log<tspan baseline-shift="sub" font-size="9">½</tspan> x', MAVI, 13, dy=19)
g.yazi(.5, 1, '(a, 1)', MAVI, 12, 'start', dx=8, dy=-2)
Gb = g.svg()
f1 = lambda x: log2(6 - x)
assert yakin(f1(-2), 3) and coz(lambda x: f1(x) is not None)[-1] == 5.99
g1 = lambda x: log2(x + 8)
assert yakin(g1(-7), 0) and yakin(g1(0), 3)
B1 = kutu(1, 'Logaritma Grafiği',
    'y = log<sub>a</sub> x (a &gt; 0, a ≠ 1): tanım kümesi x &gt; 0, görüntü kümesi ℝ, düşey asimptot x&nbsp;=&nbsp;0. '
    '(1, 0) ve (a, 1) noktalarından geçer.',
    yanyana((Ga, 'a &gt; 1: artan; x &gt; 1’de büyük taban x eksenine yakın'), (Gb, '0 &lt; a &lt; 1: azalan')),
    ornek(1, f"f(x) = log{al(2)}(6 − x) için tanım kümesi, asimptot ve f(−2) nedir?",
          ['6 − x &gt; 0: x &lt; 6, asimptot x = 6', f"f(−2) = log{al(2)}8"], 'f(−2) = 3'),
    ornek(2, f"y = log{al(2)}(x + 8) grafiği eksenleri hangi noktalarda keser?",
          ['y = 0: x + 8 = 1, x = −7', f'x = 0: y = log{al(2)}8 = 3'], '(−7, 0) ve (0, 3)'),
    hata(f"log{al(4)}(x − 5) grafiğinin asimptotu", 'x = 0', 'x = 5'))

# ================= 2. Ters fonksiyon =================
g = Graf(-3.2, 5.6, -2.2, 5.3, 25, 15)
g.parca((-2, -2), (5, 5), GRI, 1.4, True)
g.egri(lambda x: 2 ** x, -3, log2(5.3), n=200)
g.egri(log2, 2 ** -2, 5.4, TURUNCU, n=300)
g.nokta(2, 4); g.nokta(4, 2, TURUNCU)
g.yazi(2, 4, '(2, 4)', MAVI, 12, 'end', dx=-8, dy=-2)
g.yazi(4, 2, '(4, 2)', TURUNCU, 12, dy=19)
g.yazi(1.6, 5, '2ˣ', MAVI, 14, 'end')
g.yazi(5.4, log2(5.4), 'log₂ x', TURUNCU, 13, 'end', dy=-9)
g.yazi(5, 5, 'y = x', GRI, 12, dy=-8)
Gt = g.svg()
ters = lambda x: L(5, x + 3) - 2
assert all(yakin(ters(5 ** (x + 2) - 3), x) for x in (-1, 0, 2))
assert 3 ** 2 + 1 == 10
tf = us('−1')
tf1 = f"f(x) = aˣ ⇒ f{tf}(x) = log{al('a')}x"
tf2 = f"f(m) = n ⇔ f{tf}(n) = m"
B2 = kutu(2, 'Üstel ve Logaritma Tersliği', 'y = aˣ ile y = log<sub>a</sub> x birbirinin tersidir; grafikleri y = x’e göre simetriktir.',
    f'<div class="yandan">{formul(tf1, tf2)}{Gt}</div>',
    ornek(1, f"f(x) = 5{us('x+2')} − 3 ise f{us('−1')}(x) nedir?",
          [f"y + 3 = 5{us('x+2')}", f"x = log{al(5)}(y + 3) − 2"], f"f{us('−1')}(x) = log{al(5)}(x + 3) − 2"),
    ornek(2, f"a &gt; 0, a ≠ 1, f(x) = aˣ + 1 ve f{us('−1')}(10) = 2 ise a kaçtır?",
          ['f(2) = 10', 'a² + 1 = 10, a &gt; 0'], 'a = 3'),
    hata(f"f(x) = 2ˣ için f{us('−1')}(x)", kesir(1, '2ˣ'), f'log{al(2)}x'))

# ================= 3. Üstel denklemler =================
u1 = lambda x: 3 ** (x + 2) - 3 ** x
assert u1(2) == 72
assert [x for x in range(-10, 11) if yakin(2 ** x + 2 ** (3 - x), 6)] == [1, 2]
B3 = kutu(3, 'Üstel Denklemler', 'Tabanları eşitleyebiliyorsan üsleri eşitle; olmuyorsa aˣ = t yaz (t &gt; 0).',
    formul(f"a{us('f(x)')} = a{us('g(x)')} ⇔ f(x) = g(x) &nbsp;(a &gt; 0, a ≠ 1)")
    + formul(f"aˣ = b ⇔ x = log{al('a')}b &nbsp;(b &gt; 0)", f"t = aˣ kökleri: t₁ · t₂ = a{us('x₁+x₂')}")
    + tablo(['Gördüğün', f"4{us('x')}", f"e{us('2x')}", f"2{us('x+1')}", f"2{us('x−1')}"],
            ['t ile yaz', 't² (t = 2ˣ)', 't² (t = eˣ)', '2t', kesir('t', 2)]),
    ornek(1, f"3{us('x+2')} − 3ˣ = 72 ise x kaçtır?",
          [f"3ˣ · (9 − 1) = 72", '3ˣ = 9'], 'x = 2'),
    ornek(2, f"2ˣ + 2{us('3−x')} = 6 denkleminin köklerini bul.",
          [f"t = 2ˣ: t + {kesir(8, 't')} = 6", 't² − 6t + 8 = 0, t = 2 veya 4'], 'x = 1 veya x = 2'),
    hata('t = 3ˣ, denklemde t = −4 kökü çıktı', '3ˣ = −4’ten x ara', 't &gt; 0, bu kök atılır'))

# ================= 4. Logaritmik denklemler =================
assert yakin(L(3, log2(9 - 1)), 1)


def d2(x):
    return x * x - 8 > 0 and 2 * x > 0 and yakin(x * x - 8, 2 * x)


assert coz(d2) == [4]
assert coz(lambda x: x - 3 > 0 and 2 * x - 1 > 0 and yakin(x - 3, 2 * x - 1)) == []
akis = ('<div style="display:flex;gap:10px;align-items:center">'
        + '<b style="font-size:19px;color:var(--mavi)">→</b>'.join(
            f'<div class="formul" style="font-size:14px;line-height:19px;text-align:center;white-space:normal;width:192px;height:48px;padding:2px 6px;display:block">{m}</div>'
            for m in ('1) Koşul:<br>iç &gt; 0, taban &gt; 0, ≠ 1', '2) Denklemi<br>çöz', '3) Kökü koşulda<br>dene'))
        + '</div>')
B4 = kutu(4, 'Logaritmik Denklemler', 'Önce koşulu yaz, sonra çöz; koşulu sağlamayan kökü at.',
    akis
    + formul(f"log{al('a')}f = log{al('a')}g ⇔ f = g &gt; 0", f"log{al('a')}f = b ⇔ f = a{us('b')}")
    + formul(f"log x + log y = log(x·y)", f"log x − log y = log {kesir('x', 'y')}")
    + '<div class="kural" style="font-weight:400;font-size:13.5px">Toplam–fark kuralında x, y &gt; 0. (log x)² varsa log x = t yaz; '
      'x<sup>log x</sup> varsa iki tarafın logaritmasını al.</div>',
    ornek(1, f"log{al(3)}(log{al(2)}(x − 1)) = 1 ise x kaçtır?",
          [f"Dıştan aç: log{al(2)}(x − 1) = 3", 'x − 1 = 8'], 'x = 9'),
    ornek(2, f"log{al(5)}(x² − 8) = log{al(5)}(2x) denklemini çöz.",
          ['x² − 2x − 8 = 0, x = 4 veya −2', 'x = −2 için 2x &lt; 0, atılır.'], 'x = 4'),
    hata('log(x − 3) = log(2x − 1)', 'x = −2', 'Çözüm yok (x − 3 &lt; 0)'))


# ================= 5. Üstel eşitsizlikler =================
def us_graf(taban, ad):
    g = Graf(-2.6, 2.9, -.8, 5.2, 37, 22)
    g.egri(lambda x: taban ** x, -2.3, 2.3)
    sol, sag = -1, 1.8
    for x, m in ((sol, 'x₁'), (sag, 'x₂')):
        g.kilavuz(x, taban ** x); g.nokta(x, taban ** x); g.isaret_x(x, m)
    g.yazi(2.3 if taban > 1 else -2.3, taban ** (2.3 if taban > 1 else -2.3), ad, MAVI, 14,
           'end' if taban > 1 else 'start', dx=-9 if taban > 1 else 9, dy=2)
    return g.svg()


s1 = coz(lambda x: .5 ** (x * x) > .5 ** (x + 6))
assert [x for x in s1 if x == int(x)] == [-1, 0, 1, 2]
s2 = coz(lambda x: 9 ** x - 8 * 3 ** x - 9 < -1e-9)
assert s2[0] == -6 and s2[-1] == 1.99
B5 = kutu(5, 'Üstel Eşitsizlikler', 'Tabanları eşitle: a &gt; 1 ise yön aynı kalır, 0 &lt; a &lt; 1 ise yön değişir.',
    yanyana((us_graf(2, 'aˣ'), f"a &gt; 1: a{us('x₁')} &lt; a{us('x₂')} ⇔ x₁ &lt; x₂"),
            (us_graf(.5, 'aˣ'), f"0 &lt; a &lt; 1: a{us('x₁')} &gt; a{us('x₂')} ⇔ x₁ &lt; x₂")),
    ornek(1, f"(0,5){us('x²')} &gt; (0,5){us('x+6')} eşitsizliğini kaç tam sayı sağlar?",
          ['Taban &lt; 1: x² &lt; x + 6', '−2 &lt; x &lt; 3'], '4 tam sayı'),
    ornek(2, f"9ˣ − 8 · 3ˣ − 9 &lt; 0 eşitsizliğini çöz.",
          ['t = 3ˣ: (t − 9)(t + 1) &lt; 0', 't &gt; 0 olduğundan 0 &lt; 3ˣ &lt; 9'], 'x &lt; 2'),
    hata(f"({kesir(1, 3)})ˣ &gt; ({kesir(1, 3)})²", 'x &gt; 2', 'x &lt; 2'))


# ================= 6. Logaritmik eşitsizlikler =================
def dogru():
    w, x0 = 520, lambda x: 130 + x * 120
    o = []
    def yz(x, y, m, c, h='middle'):
        o.append(f'<text x="{x}" y="{y}" text-anchor="{h}" font-family="DejaVu Sans" font-size="13" font-weight="700" fill="{c}">{m}</text>')
    for y, ad, a, b, c in ((20, 'koşul', 1, None, GRI), (48, 'eşitsizlik', None, 2, TURUNCU), (76, 'çözüm', 1, 2, MAVI)):
        yz(6, y + 4, ad, c, 'start')
        o.append(f'<line x1="{x0(0)}" y1="{y}" x2="{x0(3)}" y2="{y}" stroke="#b9c4f2" stroke-width="1.2"/>')
        o.append(f'<line x1="{x0(a if a is not None else 0)}" y1="{y}" x2="{x0(b if b is not None else 3)}" y2="{y}" stroke="{c}" stroke-width="5"/>')
        for u in (a, b):
            if u is not None:
                o.append(f'<circle cx="{x0(u)}" cy="{y}" r="5" fill="#fff" stroke="{c}" stroke-width="2"/>')
    yz(x0(1), 101, '1', LACIVERT); yz(x0(2), 101, '2', LACIVERT)
    return f'<svg class="graf" viewBox="0 0 520 108" width="{w}" height="108">{"".join(o)}</svg>'


s0 = coz(lambda x: L(.5, log2(x)) > 1e-9)
assert s0[0] == 1.01 and s0[-1] == 1.99
s3 = coz(lambda x: L(3, x) + L(3, x - 6) < 3 - 1e-9)
assert s3[0] == 6.01 and s3[-1] == 8.99
s4 = coz(lambda x: L(.25, x * x - 3 * x) >= -1 - 1e-9)
assert [x for x in s4 if x == int(x)] == [-1, 4]
assert coz(lambda x: L(.5, x) > 3)[-1] == .12
B6 = kutu(6, 'Logaritmik Eşitsizlikler', 'a &gt; 1 ise yön aynı, 0 &lt; a &lt; 1 ise ters; çözümü “iç &gt; 0” ile kesiştir.',
    tablo(['İfade', 'a &gt; 1', '0 &lt; a &lt; 1'],
          [f"log{al('a')}f &lt; log{al('a')}g", '0 &lt; f &lt; g', 'f &gt; g &gt; 0'],
          [f"log{al('a')}f &lt; b", f"0 &lt; f &lt; a{us('b')}", f"f &gt; a{us('b')}"],
          [f"log{al('a')}f &gt; b", f"f &gt; a{us('b')}", f"0 &lt; f &lt; a{us('b')}"])
    + f'<div style="text-align:center"><div class="kural" style="font-size:13.5px">log{al('0,5')}(log{al(2)}x) &gt; 0 ⇒ log{al(2)}x &gt; 0 ve log{al(2)}x &lt; 1</div>{dogru()}</div>',
    ornek(1, f"log{al(3)}x + log{al(3)}(x − 6) &lt; 3 eşitsizliğini çöz.",
          ['x &gt; 6 ve x(x − 6) &lt; 27', '−3 &lt; x &lt; 9 ile kesiştir.'], '6 &lt; x &lt; 9'),
    ornek(2, f"log{al('1/4')}(x² − 3x) ≥ −1 eşitsizliğini sağlayan tam sayıların toplamı kaçtır?",
          ['0 &lt; x² − 3x ≤ 4', '[−1, 0) ∪ (3, 4]: x = −1, 4'], '3'),
    hata(f"log{al('0,5')}x &gt; 3", f"x &lt; {kesir(1, 8)}", f"0 &lt; x &lt; {kesir(1, 8)}"))


# ================= 7. Büyüme ve azalma =================
def model(art):
    g = Graf(-.5, 2.8, -.8, 4.7, 56, 13.5, pay=16)
    f = (lambda x: 2 ** x) if art else (lambda x: 4 * .5 ** x)
    g.egri(f, 0, 2.2)
    for t in (1, 2):
        g.kilavuz(t, f(t)); g.isaret_x(t, 'T' if t == 1 else '2T'); g.nokta(t, f(t))
    g.nokta(0, f(0))
    for t, m in ((0, 'N₀'), (1, '2N₀'), (2, '4N₀')) if art else ((0, 'm₀'), (1, 'm₀/2'), (2, 'm₀/4')):
        if t:
            g.cizgi_px(g.X(0), g.Y(f(t)), g.X(t), g.Y(f(t)), GRI, 1, True)
        g.isaret_y(f(t), m)
    return g.svg().replace('>x</text>', '>t</text>').replace('>y</text>', f'>{"N" if art else "m"}</text>')


assert yakin(400000 * .9 ** 3, 291600) and yakin(50000 * 1.2 ** 2, 72000)
B7 = kutu(7, 'Büyüme ve Azalma', 'Her dönemde aynı sayıyla çarpılır; süre logaritmayla bulunur.',
    tablo(['Bileşik faiz', 'Yüzde azalma', 'Katlanma', 'Yarı ömür'],
          [f"P(1 + r){us('t')}", f"m₀(1 − r){us('t')}", f"N₀ · 2{us('t/T')}", f"m₀ · ({kesir(1, 2)}){us('t/T')}"]).replace(
        f"<th>P(1 + r){us('t')}</th>", f"<td>P(1 + r){us('t')}</td>")
    + '<div class="kural" style="font-weight:400;font-size:12px;line-height:15px">P, N₀, m₀: başlangıç • r: oran (%10 = 0,1) • t: süre • T: katlanma ya da yarı ömür</div>'
    + yanyana((model(True), 'Katlanma'), (model(False), 'Yarı ömür')).replace('<span>Katlanma</span>', '').replace('<span>Yarı ömür</span>', '')
    + f'<div class="kural">cᵗ = k ⇔ t = log{al("c")}k = {kesir("log k", "log c")} &nbsp;(c, k &gt; 0, c ≠ 1)</div>',
    ornek(1, '400 000 TL’lik bir araç her yıl %10 değer kaybederse 3 yıl sonra değeri kaç TL olur?',
          ['400 000 · (0,9)³', '400 000 · 0,729'], '291 600 TL'),
    ornek(2, '50 000 TL, yıllık bileşik faizle 2 yılda 72 000 TL oluyor. Yıllık faiz oranı yüzde kaçtır?',
          ['50 000 · (1 + r)² = 72 000', '(1 + r)² = 1,44, 1 + r = 1,2'], '%20'),
    hata('%25 azalmada her dönemin çarpanı', '0,25', '1 − 0,25 = 0,75'))


# ================= 8. Logaritmik ölçekler =================
def olcek():
    o = []
    def yz(x, y, m, c=LACIVERT, b=14):
        o.append(f'<text x="{x}" y="{y}" text-anchor="middle" font-family="DejaVu Sans" font-size="{b}" font-weight="700" fill="{c}">{m}</text>')
    o.append('<line x1="80" y1="44" x2="505" y2="44" stroke="#222" stroke-width="1.3"/>')
    for i, m in enumerate(('1', '10', '100', '1000', '10 000')):
        x = 110 + i * 92
        o.append(f'<circle cx="{x}" cy="44" r="4.5" fill="{MAVI}"/>')
        yz(x, 68, m); yz(x, 88, i, MAVI)
        if i < 4:
            o.append(f'<path d="M{x+6} 36Q{x+46} 8 {x+86} 36" fill="none" stroke="{TURUNCU}" stroke-width="2"/>')
            o.append(f'<path d="M{x+86} 36l-9-1.5l4.5-6.5z" fill="{TURUNCU}"/>')
            yz(x + 46, 16, '×10', TURUNCU, 13)
    yz(30, 68, 'N'); yz(30, 88, 'log N', MAVI)
    return f'<svg class="graf" viewBox="0 0 520 96" width="380" height="70">{"".join(o)}</svg>'


assert yakin(10 ** -2.7, 2e-3, 1e-5) and yakin(log10(50000), 4.7, 2e-3) and len(str(10 ** 6)) == floor(log10(10 ** 6)) + 1 == 7
B8 = kutu(8, 'Logaritmik Ölçekler', 'log N’deki 1 birimlik artış, N’nin 10 katına çıkmasıdır (A: genlik, I: ses şiddeti).',
    olcek()
    + formul('pH = −log[H⁺]', f"M = log {kesir('A', 'A₀')}", f"L = 10 · log {kesir('I', 'I₀')}")
    + tablo(['Değişim', 'M 1 artar', 'pH 1 azalır', 'L 10 dB artar', 'L ≈ 3 dB artar'],
            ['Sonuç', 'A 10 katı', '[H⁺] 10 katı', 'I 10 katı', 'I 2 katı'])
    + '<div class="kural" style="font-size:13px;line-height:17px">N pozitif tam sayısının basamak sayısı: ⟦log N⟧ + 1 &nbsp;(⟦ ⟧: tam kısım)</div>',
    ornek(1, 'pH değeri 2,7 olan çözeltide [H⁺] kaç mol/L’dir? (log 2 ≈ 0,3)',
          [f"[H⁺] = 10{us('−2,7')} = 10{us('0,3')} · 10{us('−3')}", f"10{us('0,3')} ≈ 2"], f"2 · 10{us('−3')} mol/L"),
    ornek(2, 'Dalga genliği A = 50 000 · A₀ olan depremin büyüklüğü kaçtır? (log 5 ≈ 0,7)',
          ['M = log 50 000 = log 5 + log 10⁴', 'M ≈ 0,7 + 4'], 'M ≈ 4,7'),
    hata('10⁶ kaç basamaklıdır?', 'log 10⁶ = 6 basamak', '6 + 1 = 7 basamak'))


# ---------- yeni düzen: Neden?, Sen dene, sık hata gerekçesi ----------
_lg = lambda a, x: log(x) / log(a)
assert yakin(_lg(2, 8), 3) and yakin(_lg(2, 4 + 4) + 2, 5) and 3 ** 2 == 9 and yakin(_lg(3, 27), 3)
assert yakin(2 ** (_lg(2, 9 - 1) + 3 - 3) + 1, 9) and 2 ** (5 - 1) == 16
assert all(4 ** x - 5 * 2 ** x + 4 == 0 for x in (0, 2)) and all(5 ** (2 * x) - 30 * 5 ** x + 125 == 0 for x in (1, 2))
assert yakin(log10(5) + log10(2), 1) and yakin(_lg(2, 4) ** 2 - 5 * _lg(2, 4) + 6, 0) and yakin(_lg(2, 8) ** 2 - 5 * _lg(2, 8) + 6, 0)
assert [x for x in range(-20, 21) if 4 ** x - 6 * 2 ** x + 8 <= 0] == [1, 2] and (1 / 3) ** (-1 - 1) >= 9 - 1e-9
assert [x for x in range(2, 40) if _lg(2, x - 1) < 3 - 1e-9] == list(range(2, 9))
assert [x for x in range(1, 40) if _lg(1 / 3, x) >= -2 - 1e-9] == list(range(1, 10))
assert [x for x in range(3, 40) if _lg(2, x - 2) + _lg(2, x) <= 3 + 1e-9] == [3, 4]
assert yakin(1000 * 1.2 ** 2, 1440) and 50 * 2 ** 4 == 800 and 80 / 2 ** 4 == 5 and 10 ** (6 - 4) == 100 and len(str(3 ** 20)) == 10

EK = [
 ('Logaritma yalnız pozitif sayılar için tanımlıdır; a⁰ = 1 ve a¹ = a olduğundan grafik (1, 0) ile (a, 1)’den geçer.',
  'Asimptot, logaritmanın içini sıfır yapan yerdedir.',
  [(f"f(x) = log{al(3)}(x − 2) fonksiyonunun tanım kümesi nedir?", '(2, ∞)'),
   ('a kaçtır?', '2'),
   (f"f(x) = log{al(2)}(x + 4) + k grafiği (4, 5) noktasından geçiyorsa k kaçtır?", '2')]),
 ('y = aˣ üzerindeki (m, n) noktasının yeri değişince (n, m) olur; bu nokta logaritma grafiğindedir.',
  'Ters fonksiyon 1/f(x) değildir.',
  [(f"f(x) = 3ˣ ise f{us('−1')}(x) nedir?", f"log{al(3)}x"),
   (f"f{us('−1')}(27) kaçtır?", '3'),
   (f"f(x) = log{al(2)}(x − 1) + 3 ise f{us('−1')}(x) nedir?", f"2{us('x−3')} + 1")]),
 ('Üstel fonksiyon bire birdir: aynı tabanlı iki kuvvet eşitse üsleri de eşittir.',
  'aˣ her zaman pozitiftir.',
  [(f"2{us('x−1')} = 16 ise x kaçtır?", '5'),
   (f"4ˣ − 5 · 2ˣ + 4 = 0 denkleminin köklerinin toplamı kaçtır?", '2'),
   (f"5{us('2x')} − 30 · 5ˣ + 125 = 0 denkleminin köklerinin toplamı kaçtır?", '3')]),
 ('Logaritmanın içi ve tabanı koşul getirir; dönüşümlerden sonra çıkan her kök bu koşulu sağlamayabilir.',
  'Koşulu sağlamayan kök atılır.',
  [(f"log{al(2)}(x + 3) = 4 ise x kaçtır?", '13'),
   ('log x + log(x − 3) = 1 ise x kaçtır?', '5'),
   (f"(log{al(2)}x)² − 5 log{al(2)}x + 6 = 0 denkleminin köklerinin çarpımı kaçtır?", '32')]),
 ('a &gt; 1 iken üstel fonksiyon artar, sıra korunur; 0 &lt; a &lt; 1 iken azalır, sıra tersine döner.',
  'Taban 1’den küçük olduğu için yön değişir.',
  [('2ˣ &gt; 8 eşitsizliğinin çözümü nedir?', 'x &gt; 3'),
   (f"({kesir(1, 3)}){us('x−1')} ≥ 9 eşitsizliğini çöz.", 'x ≤ −1'),
   ('4ˣ − 6 · 2ˣ + 8 ≤ 0 eşitsizliğini kaç tam sayı sağlar?', '2')]),
 ('Logaritma da tabanı 1’den büyükse artar, küçükse azalır; ayrıca içi pozitif kalmalıdır.',
  'İçin pozitif olma koşulu unutulmaz.',
  [(f"log{al(2)}(x − 1) &lt; 3 eşitsizliğini kaç tam sayı sağlar?", '7'),
   (f"log{al('1/3')}x ≥ −2 eşitsizliğini kaç tam sayı sağlar?", '9'),
   (f"log{al(2)}(x − 2) + log{al(2)}x ≤ 3 eşitsizliğini sağlayan tam sayıların toplamı kaçtır?", '7')]),
 ('Her dönemde değer aynı oranla değiştiği için çarpan art arda tekrarlanır: bu bir kuvvettir.',
  'Kalan oran çarpan olur: 1 − r.',
  [('1000 TL, yıllık %20 bileşik faizle 2 yılda kaç TL olur?', '1440'),
   ('Bakteri sayısı şekildeki gibi üstel artıyor. 12. saatte kaç olur?', '800'),
   ('Yarı ömrü 8 gün olan 80 g madde kaç günde 5 g kalır?', '32')]),
 ('Ölçek, sayının kendisini değil 10’un kaçıncı kuvveti olduğunu gösterir; 1 adım 10 kat demektir.',
  'Basamak sayısı tam kısmın 1 fazlasıdır.',
  [(f"[H⁺] = 10{us('−5')} mol/L ise pH kaçtır?", '5'),
   ('Büyüklüğü 6 olan depremin genliği, büyüklüğü 4 olanınkinin kaç katıdır?', '100'),
   (f"log 3 ≈ 0,477 ise 3{us(20)} sayısı kaç basamaklıdır?", '10')]),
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

g = sk_g(lambda x: _lg(2, x), .2, 9, -.8, 9.6, -2.6, 3.8, 17, 15)
g.nokta(8, 3); g.kilavuz(8, 3); g.isaret_x(8); g.isaret_y(3); g.isaret_x(1); g.nokta(1, 0)
sk_koy(1, 2, f"Şekilde y = log{al('a')}x grafiği veriliyor. a kaçtır?", g.svg())
g = sk_g(lambda x: 3 ** x, -2, 2.15, -2.4, 3.4, -1, 11.5, 27, 8)
g.nokta(2, 9); g.kilavuz(2, 9); g.isaret_x(2); g.isaret_y(9)
sk_koy(2, 2, f"Şekilde f(x) = aˣ grafiği veriliyor. f{us('−1')}(27) kaçtır?", g.svg())
g = sk_g(lambda x: 2 ** x, -2, 3.3, -2.4, 4.2, -1, 10.5, 24, 9)
g.parca((-2.2, 8), (4, 8), TURUNCU, 2); g.yazi(-2.2, 8, 'y = 8', TURUNCU, 11, 'start', dy=-5)
g.yazi(2.9, 9.9, 'y = 2ˣ', MAVI, 11, 'end', dx=-4)
sk_koy(5, 1, 'Şekildeki grafiğe göre 2ˣ &gt; 8 eşitsizliğinin çözümü nedir?', g.svg())
g = sk_g(lambda t: 50 * 2 ** (t / 3), 0, 7, -1.9, 8, -40, 310, 18, .34)
for t_, n_ in ((0, 50), (3, 100), (6, 200)):
    g.nokta(t_, n_); g.isaret_y(n_)
    if t_:
        g.kilavuz(t_, n_); g.isaret_x(t_)
g.g = [e.replace('>x</text>', '>t</text>').replace('>y</text>', '>N</text>') for e in g.g]
sk_koy(7, 2, 'Bakteri sayısı şekildeki gibi üstel artıyor (t: saat). 12. saatte kaç olur?', g.svg())
ic = [sk_l(10, 30, 180, 30, '#222', 1.3)]
for i_, v_ in enumerate((3, 4, 5, 6, 7)):
    x_ = 22 + 36 * i_
    ic += [sk_nokta(x_, 30, TURUNCU if v_ in (4, 6) else MAVI), sk_t(x_, 47, v_)]
ic += [sk_p('M58 24Q76 6 94 24', TURUNCU, 1.6), sk_p('M94 24Q112 6 130 24', TURUNCU, 1.6), sk_t(94, 11, '?', TURUNCU, 13), sk_t(94, 60, 'büyüklük', '#222', 10)]
sk_koy(8, 2, 'Büyüklüğü 6 olan depremin genliği, büyüklüğü 4 olanınkinin kaç katıdır?', sk_svg(190, 64, *ic))
assert len(EK) == 8

KONU = 'Üstel–Logaritmik 2'
yaz_ozet(D, PID, KONU,
    ['Log grafiği', 'Ters fonksiyon', 'Üstel denklem', 'Log denklem', 'Üstel eşitsizlik',
     'Log eşitsizlik', 'Büyüme–azalma', 'Log ölçekler'],
    [sayfa(b, e) for b, e in zip([B1, B2, B3, B4, B5, B6, B7, B8], EK)], sinav='AYT')

# uzun konu adı başlık kutusuna sığsın: eski özetin başlık biçimi korunur
_yol = os.path.join(D, 'konu-ozeti.html')
_h = open(_yol, encoding='utf-8').read()
_eski = f'<br>{KONU} – Konu Özeti</h1>'
assert _eski in _h
open(_yol, 'w', encoding='utf-8').write(_h.replace(_eski, '<br>' + 'Üstel–Logaritmik 2 – Konu Özeti' + '</h1>'))
