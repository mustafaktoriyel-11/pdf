"""AYT Eşitsizlikler konu özeti (mavi tema, 10 konu, 10 sayfa: yeni düzen). Kullanım: python3 uret.py  ->  konu-ozeti.html"""
import os, sys
from fractions import Fraction as Fr
from math import isclose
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


PID = 'ayt-esitsizlikler-konu-ozeti'
IZGARA = [Fr(i, 8) for i in range(-160, 161)]            # -20..20, 1/8 adım


def ayni(kosul, cozum):
    """Eşitsizlik ile yazdığımız çözüm kümesi ızgarada birebir aynı mı (kaba kuvvet)."""
    for x in IZGARA:
        try:
            k = kosul(x)
        except ZeroDivisionError:
            k = False
        assert bool(k) == bool(cozum(x)), x
    return True


def f(*s):
    stil = 'font-size:14.5px;line-height:19px;padding:2px 10px'
    return ('<div class="fs" style="gap:6px">' + ''.join(f'<div class="formul" style="{stil}"><span>{x}</span></div>' for x in s)
            + '</div>')


def tablo(basliklar, satirlar, stil=''):
    return (f'<table class="tb" style="{stil}"><tr>' + ''.join(f'<th style="height:22px;font-size:13px">{b}</th>' for b in basliklar) + '</tr>'
            + ''.join('<tr>' + ''.join(f'<td style="height:20px;font-size:13px">{h}</td>' for h in s) + '</tr>' for s in satirlar) + '</table>')


def kucult(s, k):
    import re
    return re.sub(r' width="([\d.]+)" height="([\d.]+)"',
                  lambda m: f' width="{float(m[1]) * k:.0f}" height="{float(m[2]) * k:.0f}"', s, count=1)


# ---------- küçük SVG araçları ----------
def svg(w, h, g):
    return f'<svg class="graf" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{"".join(g)}</svg>'


def cz(a, b, c, d, renk='#222', k=1.2, kesik=False):
    ek = ' stroke-dasharray="4 3"' if kesik else ''
    return f'<line x1="{a}" y1="{b}" x2="{c}" y2="{d}" stroke="{renk}" stroke-width="{k}"{ek}/>'


def yz(x, y, m, renk=LACIVERT, boy=13, hiza='middle'):
    return (f'<text x="{x}" y="{y}" text-anchor="{hiza}" font-family="DejaVu Sans" font-size="{boy}" '
            f'font-weight="700" fill="{renk}">{m}</text>')


def nk(x, y, renk=MAVI, bos=False):
    return f'<circle cx="{x}" cy="{y}" r="4.2" fill="{"#fff" if bos else renk}" stroke="{renk}" stroke-width="1.9"/>'


def ok_x(a, b, y):
    return cz(a, y, b, y) + f'<path d="M{b+6} {y}l-8-3.6v7.2z" fill="#222"/>'


def dogru(satirlar, isaretler, w=520, aralik=44, sol=110):
    """Sayı doğrusu satırları. isaretler: {ad: x pikseli}. satır: (etiket, [(uç1, uç2, k1, k2)], renk)
    uç None ise o yöne sonsuz; k: True dâhil (dolu), False hariç (boş)."""
    g = []
    for i, (et, parcalar, renk) in enumerate(satirlar):
        y = 16 + i * aralik
        g.append(yz(4, y + 4.5, et, renk, 12.5, 'start'))
        g.append(ok_x(sol, w - 10, y))
        for u, v, k1, k2 in parcalar:
            a = sol if u is None else isaretler[u]
            b = w - 16 if v is None else isaretler[v]
            g.append(cz(a, y, b, y, renk, 4.5))
            for ad, k, x in ((u, k1, a), (v, k2, b)):
                if ad is not None:
                    g.append(nk(x, y, renk, not k))
        for ad, x in isaretler.items():
            g.append(yz(x, y + 20, ad, '#222', 12))
    return svg(w, 16 + (len(satirlar) - 1) * aralik + 26, g)


def parabol(a, kokler, w=170, h=120, isaret=True, adlar=('x₁', 'x₂')):
    """Eksen + parabol. kokler: 2 (iki kök), 1 (çift kök), 0 (kök yok). a: +1 / -1."""
    cx, ox = w / 2, h / 2 if kokler == 2 else (h - 30 if a > 0 else 30)
    g = [ok_x(6, w - 12, ox), yz(w - 8, ox + (17 if a > 0 or kokler != 0 else -8), 'x', '#222', 12 if kokler else 15.5)]
    r = w * .19
    if kokler == 2:
        fn = lambda t: ox - a * 36 * ((t * t) - 1)
        lo, hi = -1.55, 1.55
    else:
        dy = 0 if kokler == 1 else 18
        k = (h - 30 - dy - 5) / 2.25
        fn = lambda t: ox - a * (dy + k * t * t)
        lo, hi = -1.5, 1.5
    olc = r if kokler == 2 else w * .2
    pts = [(cx + olc * (lo + (hi - lo) * i / 80), fn(lo + (hi - lo) * i / 80)) for i in range(81)]
    assert all(2 <= y <= h - 2 for _, y in pts), 'parabol taşıyor'
    g.append('<path d="M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in pts) + f'" fill="none" stroke="{MAVI}" stroke-width="2.4"/>')
    if kokler == 2:
        for s, ad in ((-1, adlar[0]), (1, adlar[1])):
            x = cx + s * r
            g.append(nk(x, ox, TURUNCU))
            g.append(yz(x + s * 12, ox + (18 if a > 0 else -10), ad, '#222', 12))
        if isaret:
            ic, dis = ('−', '+') if a > 0 else ('+', '−')
            renk = lambda c: YESIL if c == '+' else KIRMIZI
            g.append(yz(cx, ox + (-9 if a > 0 else 21), ic, renk(ic), 19))
            for s in (-1, 1):
                g.append(yz(cx + s * (r + 40), ox + (-11 if a > 0 else 22), dis, renk(dis), 19))
    if kokler == 1:
        g.append(nk(cx, ox, TURUNCU))
        g.append(yz(cx, ox + (18 if a > 0 else -10), 'x₀', '#222', 12))
    return svg(w, h, g)


# ================= 1. Temel özellikler =================
X = lambda v: 260 + v * 52
g = []
for y, ad, pts in ((24, 'a &lt; b', ((1, 'a', MAVI), (3, 'b', TURUNCU))), (90, '−b &lt; −a', ((-3, '−b', TURUNCU), (-1, '−a', MAVI)))):
    g += [ok_x(72, 470, y), cz(X(0), y - 5, X(0), y + 5), yz(X(0), y + 21, '0', '#222', 12), yz(2, y + 4, ad, LACIVERT, 13, 'start')]
    for v, t, r in pts:
        g += [nk(X(v), y, r), yz(X(v), y - 10, t, r, 13)]
g.append(yz(X(0), 61, '↓ (−1) ile çarp: sıra ters döner', KIRMIZI, 12.5))
S1 = kucult(svg(490, 115, g), .84)
xs = [Fr(i, 16) for i in range(16, 64)]; ys = [Fr(i, 16) for i in range(-32, 49)]
assert all(-1 < 2 * x - y < 10 for x in xs[1:] for y in ys[1:-1])
assert min(2 * x - y for x in xs[1:] for y in ys[1:-1]) < -1 + Fr(1, 4) and max(2 * x - y for x in xs[1:] for y in ys[1:-1]) > 10 - Fr(1, 4)
kare = [Fr(i, 16) ** 2 for i in range(-32, 48)]
assert min(kare) == 0 and max(kare) < 9 and max(kare) > 8.5
B1 = kutu(1, 'Temel Özellikler', 'Negatif sayıyla çarpar ya da bölersen eşitsizliğin yönü değişir.',
    S1 + f('a &lt; b ⇒ a + c &lt; b + c', 'c &gt; 0: ac &lt; bc', 'c &lt; 0: ac &gt; bc')
    + f(f"0 &lt; a &lt; b ⇒ a² &lt; b², {kesir(1,'a')} &gt; {kesir(1,'b')}", f"a &lt; b &lt; 0 ⇒ a² &gt; b², {kesir(1,'a')} &gt; {kesir(1,'b')}, ab &gt; 0")
    + f('p &lt; x &lt; r, s &lt; y &lt; t ⇒ p + s &lt; x + y &lt; r + t', 'p − t &lt; x − y &lt; r − s'),
    ornek(1, '1 &lt; x &lt; 4, −2 &lt; y &lt; 3 ise 2x − y aralığı?',
          ['2 &lt; 2x &lt; 8 ve −3 &lt; −y &lt; 2', 'Taraf tarafa topla.'], '−1 &lt; 2x − y &lt; 10'),
    ornek(2, '−2 ≤ x &lt; 3 ise x² aralığı?',
          ['Aralıkta 0 var: en küçük kare 0', '3 dâhil değil: x² &lt; 9'], '0 ≤ x² &lt; 9'),
    hata('a &lt; b ise a² &lt; b² mi?', 'Her zaman doğru', 'a = −5, b = 1: 25 &gt; 1'))

# ================= 2. Birinci derece ve sistemler =================
S2 = dogru([('x &gt; m', [('m', None, False, False)], MAVI), ('x ≤ n', [(None, 'n', False, True)], TURUNCU),
            ('ortak', [('m', 'n', False, True)], YESIL)], {'m': 230, 'n': 390}, aralik=34)
assert ayni(lambda x: -7 < 5 - 3 * x <= 11, lambda x: -2 <= x < 4)
def say(a): return [k for k in range(-50, 51) if k > a and k <= 7]
assert [a for a in range(-20, 20) if len(say(a)) == 3] == [4]
B2 = kutu(2, 'Birinci Derece Eşitsizlikler', 'x’i yalnız bırak (üç tarafa aynı işlem); sistemde kesişimi al.',
    f(f"ax + b &gt; 0: &nbsp;a &gt; 0 ise x &gt; −{kesir('b','a')}", f"a &lt; 0 ise x &lt; −{kesir('b','a')}")
    + kucult(S2, .9),
    ornek(1, '−7 &lt; 5 − 3x ≤ 11 eşitsizliğini çöz.',
          ['−12 &lt; −3x ≤ 6', '−3’e böl, yön değişir.'], '−2 ≤ x &lt; 4'),
    ornek(2, 'x &gt; a ve x ≤ 7 sisteminde tam 3 tam sayı çözüm varsa a tam sayısı kaçtır?',
          ['Çözümler 5, 6, 7 olmalı.', '4 ≤ a &lt; 5'], 'a = 4'),
    hata('−2x &lt; 10', 'x &lt; −5', 'x &gt; −5'))

# ================= 3. Mutlak değer =================
def mutlak(baslik, ic):
    g = [ok_x(14, 232, 34)]
    xa, xm, xb = 60, 125, 190
    renk = MAVI
    if ic:
        g.append(cz(xa, 34, xb, 34, renk, 4.5))
    else:
        g += [cz(14, 34, xa, 34, renk, 4.5), cz(xb, 34, 226, 34, renk, 4.5)]
    g += [nk(xa, 34), nk(xb, 34), cz(xm, 29, xm, 39), yz(xa, 54, 'a − b', '#222', 12), yz(xm, 54, 'a', '#222', 12),
          yz(xb, 54, 'a + b', '#222', 12), yz((xa + xm) / 2, 22, 'b', TURUNCU), yz((xm + xb) / 2, 22, 'b', TURUNCU)]
    return svg(245, 60, g), baslik


# |x−p| + |x−q| grafiği (p < q)
p_, q_ = 110, 250
g = [ok_x(20, 350, 62), yz(352, 79, 'x', '#222', 12),
     f'<path d="M72 4L{p_} 44L{q_} 44L288 4" fill="none" stroke="{MAVI}" stroke-width="2.6"/>',
     cz(p_, 44, p_, 62, GRI, 1, True), cz(q_, 44, q_, 62, GRI, 1, True), nk(p_, 44), nk(q_, 44),
     yz(p_, 79, 'p', '#222', 12), yz(q_, 79, 'q', '#222', 12), yz(180, 34, 'en küçük: q − p', TURUNCU, 12)]
S3b = svg(365, 82, g)
assert ayni(lambda x: abs(4 - 2 * x) > 6, lambda x: x < -1 or x > 5)
topl = [abs(x - 1) + abs(x + 5) for x in IZGARA]
assert min(topl) == 6 and not any(t < 6 for t in topl) and any(t < Fr(49, 8) for t in topl)
B3 = kutu(3, 'Mutlak Değerli Eşitsizlikler', '|x − a|, x’in a’ya uzaklığıdır: “küçük” içeride, “büyük” dışarıda kalır (b &gt; 0).',
    yanyana(mutlak('|x − a| ≤ b: a − b ≤ x ≤ a + b', True), mutlak('|x − a| ≥ b: x ≤ a − b veya x ≥ a + b', False))
    + f('k &lt; 0: |A| &lt; k için ∅', 'k &lt; 0: |A| &gt; k için ℝ')
    + '<div class="kural" style="font-size:13px">y = |x − p| + |x − q| (p &lt; q): x &lt; p, p ≤ x ≤ q, x &gt; q diye parçala.</div>' + S3b,
    ornek(1, '|4 − 2x| &gt; 6 eşitsizliğini çöz.',
          ['4 − 2x &gt; 6 veya 4 − 2x &lt; −6', '−2’ye bölünce yön döner.'], 'x &lt; −1 veya x &gt; 5'),
    ornek(2, '|x − 1| + |x + 5| &lt; k eşitsizliğinin çözümü yoksa k en çok kaçtır?',
          ['Sol tarafın en küçük değeri: 1 − (−5) = 6', 'Çözüm olmaması için k ≤ 6'], '6'),
    hata('|x − 1| &gt; −4', 'x &gt; −3', 'Her x sağlar: ℝ'))

# ================= 4. İkinci derece =================
assert ayni(lambda x: 2 * x * x - x - 3 > 0, lambda x: x < -1 or x > Fr(3, 2))
assert [k for k in range(-30, 61) if sum(1 for x in IZGARA if x * x - 10 * x + k <= 0) == 1] == [25]
B4 = kutu(4, 'İkinci Derece Eşitsizlikler', 'Kökleri bul: kökler dışında işaret a ile aynı, arasında terstir.',
    yanyana((parabol(1, 2, 230, 106), 'a &gt; 0: arası negatif'), (parabol(-1, 2, 230, 106), 'a &lt; 0: arası pozitif'))
    + '<div style="display:flex;gap:30px;align-items:center">' + yanyana((parabol(1, 1, 170, 92), 'Δ = 0: çift kök x₀'))
    + tablo(['Eşitsizlik', 'Çözüm'], [['(x − x₀)² &gt; 0', '<b>ℝ − {x₀}</b>'], ['(x − x₀)² ≥ 0', '<b>ℝ</b>'],
                                    ['(x − x₀)² &lt; 0', '<b>∅</b>'], ['(x − x₀)² ≤ 0', '<b>{x₀}</b>']]) + '</div>',
    ornek(1, '2x² − x − 3 &gt; 0 eşitsizliğini çöz.',
          ['(2x − 3)(x + 1) &gt; 0', f"a &gt; 0: köklerin dışı"], f"x &lt; −1 veya x &gt; {kesir(3,2)}"),
    ornek(2, 'x² − 10x + k ≤ 0’ın tek çözümü varsa k?',
          ['Çift kök olmalı: Δ = 100 − 4k = 0', 'Çözüm: (x − 5)² ≤ 0, x = 5'], 'k = 25'),
    hata('x² &gt; 16', 'x &gt; 4', 'x &lt; −4 veya x &gt; 4'))

# ================= 5. Her x için =================
assert [k for k in range(-60, 61) if k * k - 64 <= 0] == list(range(-8, 9))
def hep(m):
    a, b, c = m - 2, 2 * (m - 2), 3
    if a == 0:
        return c > 0
    return a > 0 and b * b - 4 * a * c < 0
assert [m for m in range(-60, 61) if hep(m)] == [2, 3, 4]
B5 = kutu(5, 'Her x İçin Pozitif / Negatif', 'Parabol x eksenini kesmiyorsa işaret değişmez; baş katsayı parametreyse 0 durumunu ayrıca dene.',
    yanyana((kucult(parabol(1, 0, 230, 96), .76), 'a &gt; 0, Δ &lt; 0: hep pozitif'), (kucult(parabol(-1, 0, 230, 96), .76), 'a &lt; 0, Δ &lt; 0: hep negatif'))
    + tablo(['Her x ∈ ℝ için', 'Koşul'], [['ax² + bx + c &gt; 0', '<b>a &gt; 0 ve Δ &lt; 0</b>'], ['ax² + bx + c ≥ 0', '<b>a &gt; 0 ve Δ ≤ 0</b>'],
                                         ['ax² + bx + c &lt; 0', '<b>a &lt; 0 ve Δ &lt; 0</b>'], ['ax² + bx + c ≤ 0', '<b>a &lt; 0 ve Δ ≤ 0</b>']]),
    ornek(1, f"{kok('x² + kx + 16')} her x için tanımlı; k kaç tam sayı?",
          ['Δ = k² − 64 ≤ 0', '−8 ≤ k ≤ 8'], '17'),
    ornek(2, 'Her x için (m − 2)x² + 2(m − 2)x + 3 &gt; 0 ise m kaç tam sayı?',
          ['m = 2: 3 &gt; 0 sağlanır.', 'm &gt; 2 ve (m − 2)(m − 5) &lt; 0: 2 &lt; m &lt; 5'], '2, 3, 4: <b>3 değer</b>'),
    hata('−x² + x − 2, Δ &lt; 0', 'Hep pozitif', 'a &lt; 0: hep negatif'))

# ================= 6. İşaret tablosu =================
h6 = lambda x: (x + 2) * (x - 1) ** 2 / (x - 3)
for x, s in ((-3, 1), (0, -1), (2, -1), (4, 1)):
    assert (h6(Fr(x)) > 0) == (s > 0)
y0 = 62
g = [ok_x(14, 510, y0),
     f'<path d="M30 16C80 20 100 40 130 {y0}C170 100 230 {y0} 265 {y0}C300 {y0} 345 112 392 118" fill="none" stroke="{MAVI}" stroke-width="2.6"/>',
     f'<path d="M408 8C420 36 450 46 500 48" fill="none" stroke="{MAVI}" stroke-width="2.6"/>',
     cz(400, 6, 400, 122, KIRMIZI, 1.4, True), nk(130, y0, TURUNCU), nk(265, y0, TURUNCU), nk(400, y0, KIRMIZI, True),
     yz(114, y0 + 20, '−2', '#222', 16), yz(265, y0 - 12, '1', '#222', 16), yz(416, y0 + 20, '3', '#222', 16),
     yz(70, 52, '+', YESIL, 24), yz(198, 55, '−', KIRMIZI, 24), yz(330, 55, '−', KIRMIZI, 24), yz(458, 30, '+', YESIL, 24),
     yz(100, 141, 'tek katlı: değişir', '#222', 15), yz(292, 141, 'çift katlı: değişmez', '#222', 15), yz(458, 141, 'payda: boş', KIRMIZI, 15)]
S6 = kucult(svg(520, 148, g), .88)
assert ayni(lambda x: (3 - x) * (x + 2) * (x - 5) ** 2 >= 0, lambda x: -2 <= x <= 3 or x == 5)
assert ayni(lambda x: x * (x - 4) / (x - 1) ** 2 < 0, lambda x: 0 < x < 4 and x != 1)
B6 = kutu(6, 'Çarpım ve Bölüm', 'En sağın işaretini bul, sola giderken köklerde işareti takip et.',
    f(f"{kesir('(x + 2)(x − 1)²', 'x − 3')} işaret şeması") + S6
    + tablo(['Adım', 'Kural'], [['En sağ aralık', 'baş katsayıların işaretlerinin çarpımı'],
                                ['Kökler', 'pay: ≤, ≥ için dâhil; <b>payda: asla</b>'],
                                ['x² + 1 gibi çarpan', 'hep pozitif: işareti etkilemez']]),
    ornek(1, '(3 − x)(x + 2)(x − 5)² ≥ 0 eşitsizliğini çöz.',
          ['En sağ işaret −; 5’te işaret değişmez.', 'x = 5 ifadeyi 0 yapar.'], '[−2, 3] ∪ {5}'),
    ornek(2, f"{kesir('x(x − 4)', '(x − 1)²')} &lt; 0 eşitsizliğini çöz.",
          ['Payda pozitif, ama x ≠ 1', 'x(x − 4) &lt; 0: 0 &lt; x &lt; 4'], '(0, 1) ∪ (1, 4)'),
    hata(f"{kesir('(x − 7)²','x − 8')} ≥ 0", '(8, ∞)', '{7} ∪ (8, ∞)'))

# ================= 7. Kesirli =================
assert ayni(lambda x: 2 / x >= 1, lambda x: 0 < x <= 2)
assert ayni(lambda x: 1 / (x - 2) < 1 / (x + 1), lambda x: -1 < x < 2)
assert ayni(lambda x: x <= 4 / x, lambda x: x <= -2 or 0 < x <= 2)
gr = Graf(-4.4, 5.4, -2.6, 4.6, 34, 22)
a_, b_ = 2 / 4.5, 5.2
gr.egri(lambda x: 2 / x, a_, b_); gr.egri(lambda x: 2 / x, -4.3, -2 / 2.5)
gr.parca((-4.3, 1), (5.2, 1), TURUNCU, 2)
gr.kilavuz(2, 1); gr.isaret_x(2); gr.nokta(2, 1, TURUNCU)
gr.cizgi_px(gr.X(0), gr.Y(0), gr.X(2), gr.Y(0), YESIL, 5)
gr.nokta(2, 0, YESIL); gr.nokta(0, 0, YESIL, bos=True)
gr.yazi(4.6, 1, 'y = 1', TURUNCU, 12, dy=-8)
gr.yazi(1, 2, f'y = 2/x', MAVI, 12, 'start', dx=12, dy=-10)
S7 = gr.svg()
assert ayni(lambda x: (x - 7) ** 2 / (x - 8) >= 0, lambda x: x == 7 or x > 8)
assert ayni(lambda x: 6 / x > -2, lambda x: x != 0 and (2 * x + 6) / x > 0)
B7 = kutu(7, 'Kesirli Eşitsizlikler', 'Bir tarafı 0 yap, tek kesir kur, işaret tablosu çiz; içler dışlar çarpımı yapma.',
    f(f"{kesir('P', 'Q')} ≥ c &nbsp;⇒&nbsp; {kesir('P − c·Q', 'Q')} ≥ 0 &nbsp;(Q ≠ 0)")
    + yandan((f"{kesir(2,'x')} ≥ 1", f"{kesir('2 − x','x')} ≥ 0", '0 &lt; x ≤ 2'), S7),
    ornek(1, f"{kesir(1,'x − 2')} &lt; {kesir(1,'x + 1')} eşitsizliğini çöz.",
          [f"{kesir(3,'(x − 2)(x + 1)')} &lt; 0", 'Payda negatif olmalı.'], '−1 &lt; x &lt; 2'),
    ornek(2, f"x ≤ {kesir(4,'x')} eşitsizliğini çöz.",
          [f"{kesir('(x − 2)(x + 2)','x')} ≤ 0", 'Kökler −2, 0, 2; x ≠ 0'], 'x ≤ −2 veya 0 &lt; x ≤ 2'),
    hata(f"{kesir(6,'x')} &gt; −2", '6 &gt; −2x', f"{kesir('2x + 6','x')} &gt; 0"))

# ================= 8. Sistemler =================
A = lambda x: x * x - x - 6 <= 0
Bk = lambda x: x * x - 1 > 0
assert ayni(lambda x: A(x) and Bk(x), lambda x: -2 <= x < -1 or 1 < x <= 3)
S8 = dogru([('① ', [('−2', '3', True, True)], MAVI), ('②', [(None, '−1', False, False), ('1', None, False, False)], TURUNCU),
            ('ortak', [('−2', '−1', True, False), ('1', '3', False, True)], YESIL)],
           {'−2': 180, '−1': 240, '1': 350, '3': 440}, aralik=42)
assert ayni(lambda x: 3 < x * x - 2 * x <= 8, lambda x: -2 <= x < -1 or 3 < x <= 4)
assert ayni(lambda x: (x - 3) / (x + 1) < 0 and x * x >= 4, lambda x: 2 <= x < 3)
B8 = kutu(8, 'Eşitsizlik Sistemleri', 'Her eşitsizliği ayrı çöz, alt alta çiz, hepsinin boyandığı yeri al.',
    f('① x² − x − 6 ≤ 0', '② x² − 1 &gt; 0') + S8 + f('Ortak: [−2, −1) ∪ (1, 3]')
    + '<div class="kural" style="font-size:13px">Dolu nokta dâhil, boş nokta hariç.</div>',
    ornek(1, '3 &lt; x² − 2x ≤ 8 eşitsizliğini çöz.',
          ['x² − 2x − 3 &gt; 0: x &lt; −1 veya x &gt; 3', 'x² − 2x − 8 ≤ 0: −2 ≤ x ≤ 4'], '[−2, −1) ∪ (3, 4]'),
    ornek(2, f"{kesir('x − 3','x + 1')} &lt; 0 ve x² ≥ 4 sistemini çöz.",
          ['İlki: −1 &lt; x &lt; 3', 'İkincisi: x ≤ −2 veya x ≥ 2'], '[2, 3)'),
    hata('(1, 5] ∩ [5, 8)', '∅', '{5}'))

# ================= 9. Köklerin işaretleri =================
def kokler(b, c):
    d = b * b - 4 * c
    return d, ([(-b - d ** .5) / 2, (-b + d ** .5) / 2] if d >= 0 else [])
assert [m for m in range(-100, 100) if kokler(8, m)[0] > 0 and all(r < 0 for r in kokler(8, m)[1])] == list(range(1, 16))
for i in range(-80, 81):
    a = i / 8
    r = kokler(a - 4, -5)[1]
    assert r[0] < 0 < r[1] and (abs(r[1]) > abs(r[0])) == (a < 4)


def kokler_svg(x1, x2, ad):
    w, h = 170, 124
    X = lambda v: 85 + v * 25
    Y = lambda v: 72 - v * 7.4
    m = (x1 + x2) / 2
    k = 6 / ((x2 - x1) / 2) ** 2
    fn = lambda x: k * (x - x1) * (x - x2)
    yari = ((x2 - x1) / 2) * 1.55
    pts = [(m - yari + 2 * yari * i / 80) for i in range(81)]
    assert X(pts[0]) >= 2 and X(pts[-1]) <= w - 2 and Y(fn(pts[0])) >= 2
    g = [ok_x(4, w - 12, Y(0)), cz(X(0), h - 2, X(0), 6),
         f'<path d="M{X(0)} 2l-3.6 8h7.2z" fill="#222"/>',
         '<path d="M' + 'L'.join(f'{X(x):.1f} {Y(fn(x)):.1f}' for x in pts) + f'" fill="none" stroke="{MAVI}" stroke-width="2.3"/>',
         nk(X(x1), Y(0), TURUNCU), nk(X(x2), Y(0), TURUNCU),
         yz(X(x1) - 11, Y(0) + 20, 'x₁', '#222', 15.5), yz(X(x2) + 11, Y(0) + 20, 'x₂', '#222', 15.5)]
    return svg(w, h, g), ad


B9 = kutu(9, 'Köklerin İşaretleri', 'Köklerin işaretini, denklemi çözmeden toplam ve çarpımdan oku.',
    f(f"x₁ + x₂ = −{kesir('b','a')}", f"x₁ · x₂ = {kesir('c','a')}", 'Δ = b² − 4ac')
    + yanyana(*[(kucult(a, .95), b) for a, b in (kokler_svg(-1.3, 1.9, 'ters işaretli'), kokler_svg(.9, 2.5, 'ikisi pozitif'), kokler_svg(-2.5, -.9, 'ikisi negatif'))])
    + tablo(['Durum', 'Koşul'], [['Gerçek kökler', 'Δ &gt; 0: iki farklı, Δ = 0: çift, Δ &lt; 0: yok'],
                               ['Ters işaretli kökler', '<b>x₁x₂ &lt; 0</b> (Δ &gt; 0 kendiliğinden)'],
                               ['İki kök de pozitif', '<b>Δ ≥ 0, x₁x₂ &gt; 0, x₁ + x₂ &gt; 0</b>'],
                               ['İki kök de negatif', '<b>Δ ≥ 0, x₁x₂ &gt; 0, x₁ + x₂ &lt; 0</b>']]),
    ornek(1, 'x² + 8x + m = 0’ın iki farklı negatif kökü varsa m kaç tam sayı?',
          ['Δ = 64 − 4m &gt; 0, çarpım m &gt; 0', 'Toplam −8 &lt; 0; 0 &lt; m &lt; 16'], '15'),
    ornek(2, 'x² + (a − 4)x − 5 = 0’da mutlak değerce büyük kök pozitifse a?',
          ['x₁x₂ &lt; 0; toplam pozitif olmalı.', '4 − a &gt; 0'], 'a &lt; 4'),
    hata('İki pozitif (gerçek) kök', 'Toplam ve çarpım pozitif yeter', 'Δ ≥ 0 da şart'))

# ================= 10. Geometri ve modeller =================
def dik_isareti(ax, ay, bx, by, cx, cy, d=10):
    def birim(px, py):
        n = ((px - cx) ** 2 + (py - cy) ** 2) ** .5
        return (px - cx) / n * d, (py - cy) / n * d
    (ux, uy), (vx, vy) = birim(ax, ay), birim(bx, by)
    return (f'<path d="M{cx+ux:.1f} {cy+uy:.1f}L{cx+ux+vx:.1f} {cy+uy+vy:.1f}L{cx+vx:.1f} {cy+vy:.1f}" '
            f'fill="none" stroke="#222" stroke-width="1.2"/>')


def ucgen(C, ad, kose):
    ax, bx, y = 20, 150, 96
    cx, cy = C
    a2 = (cx - bx) ** 2 + (cy - y) ** 2; b2 = (cx - ax) ** 2 + (cy - y) ** 2; c2 = (bx - ax) ** 2
    assert c2 > max(a2, b2)
    assert {'dar': c2 < a2 + b2 - 100, 'dik': isclose(c2, a2 + b2, rel_tol=.002), 'geniş': c2 > a2 + b2 + 100}[kose]
    g = [f'<polygon points="{ax},{y} {bx},{y} {cx},{cy}" fill="#eef1ff" stroke="{MAVI}" stroke-width="2.2"/>',
         (dik_isareti(ax, y, bx, y, cx, cy) if kose == 'dik' else ''),
         yz(85, 114, 'c', '#222'), yz((ax + cx) / 2 - 10, (y + cy) / 2 - 2, 'b', '#222', 13, 'end'),
         yz((bx + cx) / 2 + 10, (y + cy) / 2 - 2, 'a', '#222', 13, 'start')]
    return kucult(svg(172, 120, g), .94), ad


assert max((x for x in IZGARA if x > 0 and (20 + 2 * x) * (14 + 2 * x) <= 520)) == 3
def dar(x): return 2 * x - 1 > x + 1 and (x + 1) ** 2 < (x - 1) ** 2 + x ** 2
assert min(n for n in range(2, 60) if dar(n)) == 5 and all(dar(x) == (x > 4) for x in IZGARA if x > 1)
B10 = kutu(10, 'Geometri ve Modeller', 'Sözü eşitsizliğe çevir, çöz, sonra anlamsız değerleri (negatif uzunluk, süre) ele.',
    f('Üçgen: |a − b| &lt; c &lt; a + b', 'Açı türü: c en uzun kenar')
    + yanyana(ucgen((70, 8), 'dar: c² &lt; a² + b²', 'dar'), ucgen((51.25, 96 - (31.25 * 98.75) ** .5), 'dik: c² = a² + b²', 'dik'),
              ucgen((60, 62), 'geniş: c² &gt; a² + b²', 'geniş'))
    + f('Alan: A(x) ≥ k', 'Gelir, kâr: G(x) ≥ hedef', 'Yükseklik: h(t) ≥ k'),
    ornek(1, '20×14 cm resme x cm enli çerçeve eklenince toplam alan en çok 520 cm². x aralığı?',
          ['(20 + 2x)(14 + 2x) ≤ 520', '(x + 20)(x − 3) ≤ 0, x &gt; 0'], '0 &lt; x ≤ 3'),
    ornek(2, 'Kenarları x − 1, x, x + 1 olan dar açılı üçgende x tam sayısı en az kaçtır?',
          ['(x + 1)² &lt; (x − 1)² + x²', 'x² &gt; 4x, x &gt; 4'], '5'),
    hata('Kenar x için x(x − 6) ≥ 0', 'x ≤ 0 veya x ≥ 6', 'x ≥ 6'))


# ---------- yeni düzen: Neden?, Sen dene, sık hata gerekçesi ----------
tam = list(range(-200, 201))
def say_(k): return len([x for x in tam if k(x)])
assert (-3 * 5, -3 * 2) == (-15, -6) and (4 - 3, 4 - -1) == (1, 5)
assert len({v for v in range(0, 20) if 0 <= v < 9}) == 9
assert ayni(lambda x: 3 * x - 4 > 11, lambda x: x > 5) and say_(lambda x: -1 <= 2 * x + 3 < 9) == 5
assert sum(x for x in tam if 2 * x - 1 > 5 and x + 4 <= 12) == 30
assert ayni(lambda x: abs(x - 3) < 2, lambda x: 1 < x < 5) and ayni(lambda x: abs(2 * x + 1) >= 5, lambda x: x <= -3 or x >= 2)
assert say_(lambda x: abs(x + 2) + abs(x - 4) <= 8) == 9
assert ayni(lambda x: x * x - 5 * x + 6 < 0, lambda x: 2 < x < 3) and say_(lambda x: x * x <= 9) == 7
assert sum(x for x in tam if -x * x + 2 * x + 8 > 0) == 5
assert min(k for k in tam if 16 - 4 * k < 0) == 5 and len([k for k in tam if k * k - 36 <= 0]) == 13
assert len([m for m in tam if (m - 2) ** 2 - 16 < 0]) == 7
assert ayni(lambda x: (x - 2) * (x + 5) <= 0, lambda x: -5 <= x <= 2)
assert ayni(lambda x: (x - 1) / (x + 3) <= 0, lambda x: -3 < x <= 1)
assert say_(lambda x: (x + 1) * (x - 2) ** 2 * (x - 5) < 0) == 4
assert ayni(lambda x: 3 / (x - 1) > 0, lambda x: x > 1) and say_(lambda x: x != 2 and (x + 4) / (x - 2) <= 0) == 6
assert say_(lambda x: x != 3 and Fr(2 * x - 1, x - 3) < 1) == 4
assert say_(lambda x: x > 1 and x < 6) == 4 and ayni(lambda x: x * x - 4 < 0 and x > 0, lambda x: 0 < x < 2)
assert sum(x for x in tam if x * x - 7 * x + 10 <= 0 and x * x - 9 > 0) == 9
assert len([m for m in tam if 36 - 4 * m > 0 and m > 0]) == 8
assert say_(lambda x: 9 - 4 < x < 9 + 4) == 7
assert [t for t in range(0, 5) if 20 * t - 5 * t * t >= 15] == [1, 2, 3]
assert max(x for x in range(1, 10) if x * (10 - x) >= 21) == 7

EK = [
 ('−1 ile çarpınca sayılar 0’ın öbür yanına yansır: sağdaki sola geçer, sıra tersine döner.',
  'Negatif sayılarda kare alınca sıra bozulabilir.',
  [('2 &lt; x &lt; 5 ise −3x hangi aralıktadır?', '(−15, −6)'),
   ('−1 &lt; x &lt; 3 ise 4 − x hangi aralıktadır?', '(1, 5)'),
   ('−3 &lt; x &lt; 2 ise x² kaç farklı tam sayı değeri alabilir?', '9')]),
 ('İki tarafa aynı sayıyı eklemek sırayı bozmaz. Sistemde ise x bütün koşulları birden sağlamalıdır.',
  '−2’ye bölünce yön değişir.',
  [('3x − 4 &gt; 11 eşitsizliğini çöz.', 'x &gt; 5'),
   ('−1 ≤ 2x + 3 &lt; 9 eşitsizliğini sağlayan kaç x tam sayısı vardır?', '5'),
   ('2x − 1 &gt; 5 ve x + 4 ≤ 12 sisteminin tam sayı çözümlerinin toplamı kaçtır?', '30')]),
 ('“Uzaklık b’den küçük” demek x’in a’ya yakın olması, “büyük” demek a’dan iki yöne doğru uzaklaşması demektir.',
  'Mutlak değer en az 0’dır; −4’ten her zaman büyüktür.',
  [('|x − 3| &lt; 2 eşitsizliğini çöz.', '1 &lt; x &lt; 5'),
   ('|2x + 1| ≥ 5 eşitsizliğini çöz.', 'x ≤ −3 veya x ≥ 2'),
   ('|x + 2| + |x − 4| ≤ 8 eşitsizliğini sağlayan kaç x tam sayısı vardır?', '9')]),
 ('İkinci dereceden ifade yalnız köklerde işaret değiştirebilir; köklerden uzakta işareti ax² belirler.',
  'Karekök alınca |x| &gt; 4 olur; negatif taraf unutulmaz.',
  [('x² − 5x + 6 &lt; 0 eşitsizliğini çöz.', '(2, 3)'),
   ('x² ≤ 9 eşitsizliğini sağlayan kaç x tam sayısı vardır?', '7'),
   ('−x² + 2x + 8 &gt; 0 eşitsizliğinin tam sayı çözümlerinin toplamı kaçtır?', '5')]),
 ('Parabol x eksenine hiç değmiyorsa bütün grafik eksenin tek tarafında kalır; hangi taraf olduğunu a söyler.',
  'Kollar aşağı ve eksen kesilmiyorsa grafik hep alttadır.',
  [('Her x için x² + 4x + k &gt; 0 ise k’nin en küçük tam sayı değeri kaçtır?', '5'),
   ('Her x için x² − kx + 9 ≥ 0 ise k kaç tam sayı değeri alır?', '13'),
   ('Her x için −x² + (m − 2)x − 4 &lt; 0 ise m kaç tam sayı değeri alır?', '7')]),
 ('Tek katlı kökte o çarpan işaret değiştirir. Çift katlı kökte kare negatif olmadığından işaret aynı kalır.',
  'x = 7’de ifade 0 olur ve ≥ 0 koşulunu sağlar.',
  [('(x − 2)(x + 5) ≤ 0 eşitsizliğini çöz.', '[−5, 2]'),
   (f"{kesir('x − 1', 'x + 3')} ≤ 0 eşitsizliğini çöz.", '(−3, 1]'),
   ('(x + 1)(x − 2)²(x − 5) &lt; 0 eşitsizliğini sağlayan kaç x tam sayısı vardır?', '4')]),
 ('Paydanın işaretini bilmeden onunla çarparsan eşitsizliğin yönünü de bilemezsin.',
  'x negatifse çarpınca yön değişirdi; bu yüzden tek kesir kur.',
  [(f"{kesir(3, 'x − 1')} &gt; 0 eşitsizliğini çöz.", 'x &gt; 1'),
   (f"{kesir('x + 4', 'x − 2')} ≤ 0 eşitsizliğini sağlayan kaç x tam sayısı vardır?", '6'),
   (f"{kesir('2x − 1', 'x − 3')} &lt; 1 eşitsizliğini sağlayan kaç x tam sayısı vardır?", '4')]),
 ('Sistem “ve” demektir: bir sayının çözüm olması için bütün eşitsizlikleri aynı anda sağlaması gerekir.',
  '5 iki aralıkta da bulunur.',
  [('x &gt; 1 ve x &lt; 6 sistemini sağlayan kaç x tam sayısı vardır?', '4'),
   ('x² − 4 &lt; 0 ve x &gt; 0 sistemini çöz.', '(0, 2)'),
   ('x² − 7x + 10 ≤ 0 ve x² − 9 &gt; 0 sisteminin tam sayı çözümlerinin toplamı kaçtır?', '9')]),
 ('Çarpım negatifse köklerin işaretleri farklıdır; pozitifse aynıdır ve hangisi olduğunu toplam söyler.',
  'Δ &lt; 0 iken gerçek kök yoktur; toplam ve çarpım yine pozitif olabilir.',
  [('x² − 3x − 10 = 0 denkleminin köklerinin işaretleri için ne söylersin?', 'ters işaretli'),
   ('x² − 6x + m − 2 = 0 denkleminin ters işaretli iki kökü varsa m’nin aralığı nedir?', 'm &lt; 2'),
   ('x² − 6x + m = 0 denkleminin iki farklı pozitif kökü varsa m kaç tam sayı değeri alır?', '8')]),
 ('Uzunluk, süre ve adet negatif olamaz; eşitsizliğin çözümünü bu gerçek koşullarla kesiştirirsin.',
  'Kenar pozitiftir; x ≤ 0 kolu atılır.',
  [('Kenarları 4, 9 ve x olan üçgende x kaç tam sayı değeri alır?', '7'),
   ('h(t) = 20t − 5t² (m) ise top kaç saniye boyunca en az 15 m yüksekte kalır?', '2'),
   ('Çevresi 20 m olan dikdörtgenin alanı en az 21 m² ise bir kenarı en çok kaç m olabilir?', '7')]),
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

g = sk_g(lambda x: x * x - 5 * x + 6, .6, 4.4, -.6, 5.4, -1, 4.2, 26, 18)
sk_isx(g, (2, -9), (3, 9))
g.yazi(4.4, 3.4, 'f', MAVI, 13, 'start', dx=5)
sk_koy(4, 1, 'Şekilde ikinci dereceden f’nin grafiği veriliyor. f(x) &lt; 0 eşitsizliğinin çözüm kümesi nedir?', g.svg())
f_ = lambda x: (x + 1) * (x - 2) ** 2 * (x - 5)
assert [x for x in range(-20, 21) if f_(x) < 0] == [0, 1, 3, 4]
g = sk_g(f_, -1.15, 5.15, -2, 6.2, -23, 12, 21, 2.5)
sk_isx(g, (-1, -10), (2, 0), (5, 9))
g.yazi(5.15, 9, 'f', MAVI, 13, 'start', dx=5)
sk_koy(6, 3, 'Şekilde dördüncü dereceden f’nin grafiği veriliyor. f(x) &lt; 0 sağlayan kaç x tam sayısı vardır?', g.svg())
assert len([x for x in range(1, 40) if 4 + 9 > x > 9 - 4]) == 7
sk_koy(10, 1, 'Şekildeki üçgende x kaç farklı tam sayı değeri alır?', sk_svg(140, 80,
       sk_p('M10 66L130 66L48 16Z', MAVI, 2, '#eef1ff'), sk_t(20, 38, '4'), sk_t(98, 36, '9'), sk_t(70, 78, 'x', TURUNCU, 13)))

yaz_ozet(D, PID, 'Eşitsizlikler',
    ['Özellikler', '1. derece', 'Mutlak değer', '2. derece', 'Her x için', 'Çarpım/bölüm',
     'Kesirli', 'Sistemler', 'Kök işareti', 'Modeller'],
    [sayfa(b, e) for b, e in zip([B1, B2, B3, B4, B5, B6, B7, B8, B9, B10], EK)], sinav='AYT')
