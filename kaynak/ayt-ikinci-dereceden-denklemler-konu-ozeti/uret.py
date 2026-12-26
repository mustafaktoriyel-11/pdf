"""AYT İkinci Dereceden Denklemler konu özeti (mavi tema, 8 konu, 8 sayfa: yeni düzen). python3 uret.py -> konu-ozeti.html"""
import os, sys
from math import sqrt, isqrt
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


PID = 'ayt-ikinci-dereceden-denklemler-konu-ozeti'


def kokler(a, b, c):
    """ax² + bx + c = 0 denkleminin reel kökleri (küçükten büyüğe)."""
    d = b * b - 4 * a * c
    if d < -1e-9: return []
    r = sqrt(max(d, 0))
    return sorted({(-b - r) / (2 * a), (-b + r) / (2 * a)})


def ayni(x, y):
    return len(x) == len(y) and all(yakin(a, b) for a, b in zip(sorted(x), sorted(y)))


def svg(w, h, ic):
    return f'<svg class="graf" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{ic}</svg>'


def yazi(x, y, m, renk=LACIVERT, boy=13, hiza='middle'):
    return (f'<text x="{x}" y="{y}" text-anchor="{hiza}" font-family="DejaVu Sans" font-size="{boy}" '
            f'font-weight="700" fill="{renk}">{m}</text>')


def dortgen(x, y, w, h, dolgu, kenar=MAVI):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{dolgu}" stroke="{kenar}" stroke-width="1.6"/>'


def tablo(satirlar, stil=''):
    ic = '<tr>' + ''.join(f'<th>{h}</th>' for h in satirlar[0]) + '</tr>'
    ic += ''.join('<tr>' + ''.join(f'<td>{h}</td>' for h in s) + '</tr>' for s in satirlar[1:])
    return f'<table class="tb" style="{stil}">{ic}</table>'


# ================= 1. Çarpanlara ayırma =================
alan = svg(250, 172,
           dortgen(40, 26, 130, 100, '#dfe5ff') + dortgen(170, 26, 64, 100, '#eef1ff')
           + dortgen(40, 126, 130, 40, '#eef1ff') + dortgen(170, 126, 64, 40, '#fff1e2')
           + yazi(105, 81, 'x²', boy=17) + yazi(202, 81, 'nx') + yazi(105, 151, 'mx') + yazi(202, 151, 'mn')
           + yazi(105, 18, 'x', MAVI, 14) + yazi(202, 18, 'n', TURUNCU, 14)
           + yazi(24, 81, 'x', MAVI, 14) + yazi(24, 151, 'm', TURUNCU, 14))
alan = alan.replace('width="250" height="172"', 'width="203" height="140"')
assert ayni(kokler(1, -3, -10), [-2, 5]) and all(yakin((x - 4) * (x + 1), 6) for x in (-2, 5))
assert ayni(kokler(3, 1, -2), [-1, 2 / 3])
assert ayni(kokler(1, -7, 0), [0, 7])
B1 = kutu(1, 'Çarpanlara Ayırma', 'Her şeyi bir yana topla, çarpanlara ayır; kökler çözüm kümesini oluşturur.',
    f'<div class="yandan">{formul("ax² + bx + c = 0 (a ≠ 0)", "x² + (m+n)x + mn = (x+m)(x+n)", "A · B = 0 ⇒ A = 0 veya B = 0")}{alan}</div>',
    ornek(1, '(x − 4)(x + 1) = 6 denkleminin çözüm kümesi nedir?',
          ['x² − 3x − 10 = 0', '(x − 5)(x + 2) = 0'], 'Ç.K. = {−2, 5}'),
    ornek(2, '3x² + x − 2 = 0 denklemini çöz.',
          ['(3x − 2)(x + 1) = 0', '3x − 2 = 0 veya x + 1 = 0'], f"x = {kesir(2, 3)} veya x = −1"),
    hata('x² = 7x', 'x’e böl: x = 7', 'x(x − 7) = 0: x = 0 veya 7'))


# ================= 2. Diskriminant =================
def parabol(h, k):
    f = lambda x: .6 * (x - h) ** 2 + k
    g = Graf(-2.2, 3.4, -1.7, 3.3, 30, 20, 15)
    yari = sqrt((3.2 - k) / .6)
    g.egri(f, max(-2.1, h - yari), min(3.3, h + yari))
    for r in kokler(.6, -1.2 * h, .6 * h * h + k): g.nokta(r, 0, TURUNCU)
    return g.svg()

assert len(kokler(.6, -1.2, .6 - 1.4)) == 2 and len(kokler(.6, -1.2, .6)) == 1 and not kokler(.6, -1.2, .6 + 1)
assert not kokler(1, -5, 8) and 25 - 32 == -7
poz = [m for m in range(1, 100) if m != 1 and len(kokler(m - 1, 6, 3)) == 2]
assert poz == [2, 3] and sum(poz) == 5
assert 2 ** 2 - 4 * 1 * (-3) == 16
B2 = kutu(2, 'Diskriminant ve Kök Sayısı', 'Δ = b² − 4ac, parabolün x ekseniyle kaç ortak noktası olduğunu söyler (a ≠ 0).',
    yanyana((parabol(1, -1.3), 'Δ &gt; 0: farklı iki reel kök'), (parabol(1, 0), 'Δ = 0: çakışık kök (teğet)'),
            (parabol(1, 1), 'Δ &lt; 0: reel kök yok')),
    ornek(1, 'x² − 5x + 8 = 0 denkleminin kaç reel kökü vardır?',
          ['Δ = 25 − 4 · 8 = −7 &lt; 0'], 'Reel kökü yoktur.'),
    ornek(2, '(m − 1)x² + 6x + 3 = 0 (m ≠ 1) denkleminin iki farklı reel kökü varsa pozitif m tam sayılarının toplamı kaçtır?',
          ['Δ = 36 − 12(m − 1) &gt; 0, m &lt; 4', 'm ≠ 1 olduğundan m = 2, 3'], '5'),
    hata('x² + 2x − 3 = 0', 'Δ = 4 − 12 = −8', 'Δ = 4 + 12 = 16'))

# ================= 3. Kök bulma formülü =================
f3 = lambda x: .5 * (x - 1) * (x - 5)
g = Graf(-1, 7.4, -2.6, 4.4, 36, 24)
g.egri(f3, -.2, 6.2)
p, q = kokler(.5, -3, 2.5 - 2)
assert yakin(f3(p), 2) and yakin(f3(q), 2)
g.parca((0, 2), (p, 2), GRI, 1, True)
g.parca((p, 2), (q, 2), TURUNCU, 2.4)
for r in (p, q): g.nokta(r, 2, TURUNCU)
for r, ad, dx in ((1, 'x₁', -12), (5, 'x₂', 12)):
    g.nokta(r, 0); g.yazi(r, 0, ad, MAVI, 13, dx=dx, dy=17)
g.isaret_y(2, 'k')
g.yazi(3, 2, 'genişlik', TURUNCU, 12.5, dy=-8)
G3 = g.svg()
assert ayni(kokler(2, -7, 4), [(7 - sqrt(17)) / 4, (7 + sqrt(17)) / 4])
assert ayni(kokler(1, -2, -4), [1 - sqrt(5), 1 + sqrt(5)])
assert ayni(kokler(1, -6, 4), [(6 - sqrt(20)) / 2, (6 + sqrt(20)) / 2])
B3 = kutu(3, 'Kök Bulma Formülü', 'Çarpanlara ayıramıyorsan formülü kullan. Kesişim ararken iki ifadeyi eşitle.',
    yandan((f"x = {kesir('−b ± ' + kok('Δ'), '2a')} (Δ ≥ 0)", 'y = k genişliği: iki apsisin farkı'), G3),
    ornek(1, '2x² − 7x + 4 = 0 denklemini çöz.',
          ['Δ = 49 − 32 = 17'], f"x = {kesir('7 ± ' + kok('17'), 4)}"),
    ornek(2, 'y = x² parabolü ile y = 2x + 4 doğrusunun kesişim noktalarının apsisleri nedir?',
          ['x² − 2x − 4 = 0, Δ = 20', f"x = {kesir('2 ± 2' + kok('5'), 2)}"], f"x = 1 ± {kok('5')}"),
    hata('x² − 6x + 4 = 0', f"x = 6 ± {kesir(kok('20'), 2)}", f"x = {kesir('6 ± ' + kok('20'), 2)}"))

# ================= 4. Kökler ve katsayılar =================
g = Graf(-1, 6.6, -2.6, 2.8, 33, 25)
f4 = lambda x: .55 * (x - 1.4) * (x - 4.8)
g.egri(f4, .3, 5.9)
for r, ad, dx in ((1.4, 'x₁', -13), (4.8, 'x₂', 13)):
    g.nokta(r, 0); g.yazi(r, 0, ad, MAVI, 13, dx=dx, dy=17)
g.parca((1.4, 1.5), (4.8, 1.5), TURUNCU, 2.4)
for r in (1.4, 4.8):
    g.parca((r, 1.2), (r, 1.8), TURUNCU, 2)
g.yazi(3.1, 1.5, '|x₁ − x₂|', TURUNCU, 12.5, dy=-9)
G4 = g.svg()
x1, x2 = kokler(1, -6, 2)
assert yakin((x1 - 2) * (x2 - 2), -6)
x1, x2 = kokler(1, -5, 4)
assert yakin(x2 - x1, 3)
assert yakin(sum(kokler(3, 12, 5)), -4)
B4 = kutu(4, 'Kökler ve Katsayılar', 'Reel kökleri bulmadan toplamı, çarpımı ve farkı katsayılardan oku.',
    yandan((f"x₁ + x₂ = −{kesir('b', 'a')}", f"x₁ · x₂ = {kesir('c', 'a')}", f"|x₁ − x₂| = {kesir(kok('Δ'), '|a|')}"), G4)
    + tablo([['İfade', 'x₁² + x₂²', f"{kesir(1, 'x₁')} + {kesir(1, 'x₂')}", 'x₁²x₂ + x₁x₂²'],
             ['Eşiti', '<b>(x₁+x₂)² − 2x₁x₂</b>', f"<b>{kesir('x₁ + x₂', 'x₁x₂')}</b> (x₁x₂ ≠ 0)", '<b>x₁x₂(x₁ + x₂)</b>']]),
    ornek(1, 'x² − 6x + 2 = 0 denkleminin kökleri x₁, x₂ ise (x₁ − 2)(x₂ − 2) kaçtır?',
          ['x₁x₂ − 2(x₁ + x₂) + 4', '2 − 12 + 4'], '−6'),
    ornek(2, 'x² − 5x + m = 0 denkleminin kökleri farkının mutlak değeri 3 ise m kaçtır?',
          [f"{kok('25 − 4m')} = 3", '25 − 4m = 9'], 'm = 4'),
    hata('3x² + 12x + 5 = 0, x₁ + x₂', '−(−12) / 3 = 4', '−12 / 3 = −4'))


# ================= 5. Kökleri verilen denklem =================
def akis():
    ic = ''
    for x, w, a, b, renk in ((2, 150, 'Eski denklem', 'S ve P’yi oku', '#eef1ff'),
                             (196, 150, 'Yeni kökler', 'S′ ve P′ bul', '#fff1e2'),
                             (390, 190, 'Yeni denklem', 'x² − S′x + P′ = 0', '#dfe5ff')):
        ic += (f'<rect x="{x}" y="3" width="{w}" height="50" rx="9" fill="{renk}" stroke="{MAVI}" stroke-width="1.6"/>'
               + yazi(x + w / 2, 23, a, GRI, 12) + yazi(x + w / 2, 43, b, LACIVERT, 13.5))
    for x in (158, 352):
        ic += f'<path d="M{x} 28h24" stroke="{TURUNCU}" stroke-width="3"/><path d="M{x+33} 28l-10-6v12z" fill="{TURUNCU}"/>'
    return svg(584, 56, ic)

a1, a2 = kokler(1, -8, 13)
assert a1 > 0 and yakin(2 * (a1 + a2), 16) and yakin(a1 * a2, 13)
assert ayni(kokler(1, -14, 12), [2 * r for r in kokler(1, -7, 3)])
assert ayni(kokler(1, -5, -6), [-1, 6])
for k in (2, -3):
    e = kokler(1, -5, 3); S, P = 5, 3
    assert ayni(kokler(1, -(S + 2 * k), P + k * S + k * k), [r + k for r in e])
    assert ayni(kokler(1, -k * S, k * k * P), [k * r for r in e])
    assert ayni(kokler(1, -(S * S - 2 * P), P * P), [r * r for r in e])
B5 = kutu(5, 'Kökleri Verilen Denklem', 'Başkatsayısı 1 olan denklem, köklerin toplamı S ve çarpımı P ile kurulur.',
    formul('x² − Sx + P = 0', 'a(x − x₁)(x − x₂) = 0 (a ≠ 0)') + akis()
    + tablo([['Yeni kökler', 'x₁ + k, x₂ + k', 'k·x₁, k·x₂', 'x₁², x₂²'],
             ['S′', '<b>S + 2k</b>', '<b>k·S</b>', '<b>S² − 2P</b>'],
             ['P′', '<b>P + k·S + k²</b>', '<b>k²·P</b>', '<b>P²</b>']]).replace('class="tb"', 'class="tb tk"'),
    ornek(1, 'Çevresi 16 cm, alanı 13 cm² olan dikdörtgenin kenar uzunluklarını kök kabul eden, başkatsayısı 1 olan denklemi yaz.',
          ['S = 16 / 2 = 8', 'P = 13'], 'x² − 8x + 13 = 0'),
    ornek(2, 'x² − 7x + 3 = 0 denkleminin köklerinin 2 katlarını kök kabul eden denklemi yaz.',
          ['S′ = 2 · 7 = 14', 'P′ = 4 · 3 = 12'], 'x² − 14x + 12 = 0'),
    hata('Kökler −1 ve 6', 'x² + 5x − 6 = 0', 'x² − 5x − 6 = 0'))


# ================= 6. Bağlı kökler =================
def mini(egriler, noktalar):
    g = Graf(-3.2, 3.4, -3, 3.4, 27, 23)
    for f, a, b, renk in egriler: g.egri(f, a, b, renk)
    for x, ad, dx in noktalar:
        g.nokta(x, 0, TURUNCU); g.yazi(x, 0, ad, LACIVERT, 13, dx=dx, dy=18)
    return g.svg()

s1 = mini([(lambda x: .6 * (x * x - 3.24), -2.95, 2.95, MAVI)], [(-1.8, '−r', -13), (1.8, 'r', 12)])
s2 = mini([(lambda x: 1.3 * (x - .7) * (x - 2.2), -.15, 3, MAVI)], [(.7, 'r', -9), (2.2, 'kr', 11)])
# ortak kök r = 1
s3 = mini([(lambda x: .7 * (x - 1) * (x + 2), -3, 2.1, MAVI), (lambda x: -.7 * (x - 1) * (x - 2.8), -.1, 3.3, TURUNCU)],
          [(1, '', -10)])
s3 = s3.replace('</svg>', f'<text x="{16 + 4.2 * 27 - 12}" y="{16 + 3.4 * 23 - 8}" text-anchor="middle" font-family="DejaVu Sans" font-size="13" font-weight="700" fill="{LACIVERT}">r</text></svg>')
# Örnek 1: x₂ = x₁²
bul = [m for m in range(-60, 61) if len(k := kokler(1, -m, 8)) == 2 and (yakin(k[1], k[0] ** 2) or yakin(k[0], k[1] ** 2))]
assert bul == [6]
# Örnek 2: yalnız bir ortak kök
ortak = [m for m in range(-60, 61)
         if sum(any(yakin(a, b) for b in kokler(1, 2, m)) for a in kokler(1, m, 2)) == 1]
assert ortak == [-3]
B6 = kutu(6, 'Özel Kök Durumları', 'Kökler bağlıysa tek harfe indir. Ortak kök iki denklemi de sağlar.',
    yanyana((s1, 'Simetrik: toplam 0, b = 0'), (s2, 'r, kr: S = (k+1)r, P = kr²'), (s3, 'Ortak kök: r’yi ikisine yaz'))
    + '<div style="font-size:12.5px;font-weight:700;color:#7a81a8;text-align:center">Ortak kök: kolay denklemin her kökünü dene ya da iki denklemi taraf tarafa çıkar.</div>',
    ornek(1, 'x² − mx + 8 = 0 denkleminin bir kökü diğerinin karesi ise m kaçtır?',
          ['r · r² = 8, r = 2', 'kökler 2 ve 4'], 'm = 6'),
    ornek(2, 'x² + mx + 2 = 0 ile x² + 2x + m = 0 denklemlerinin yalnız bir ortak kökü varsa m kaçtır?',
          ['Fark: (m − 2)(r − 1) = 0, m ≠ 2', 'r = 1: 1 + m + 2 = 0'], 'm = −3'),
    hata('x₁ = −x₂ ise', 'c = 0', 'b = 0'))

# ================= 7. Değişken değiştirme =================
dogru = svg(420, 66,
            '<line x1="14" y1="30" x2="400" y2="30" stroke="#222" stroke-width="1.4"/><path d="M409 30l-10-4.5v9z" fill="#222"/>'
            + ''.join(f'<circle cx="{x}" cy="30" r="5" fill="{r}"/>' for x, r in ((80, TURUNCU), (210, '#222'), (340, TURUNCU)))
            + yazi(80, 56, '−t', TURUNCU, 14) + yazi(210, 56, '0', '#222', 14) + yazi(340, 56, 't', TURUNCU, 14)
            + yazi(145, 19, 't birim', GRI, 12) + yazi(275, 19, 't birim', GRI, 12))
ck = sorted(r for t in kokler(1, -11, 24) for r in kokler(1, -2, -t))
assert ayni(ck, [-2, -1, 3, 4])
def uc_kok(m):
    return {round(s * t, 6) for t in kokler(1, -4, m) if t >= 0 for s in (-1, 1)}
assert [m for m in range(-60, 61) if len(uc_kok(m)) == 3] == [0] and uc_kok(0) == {-4, 0, 4}
B7 = kutu(7, 'Denkleme Dönüşenler', 'Tekrar eden ifadeye t de, t’yi bul, sonra mutlaka x’e dön.',
    tablo([['Tekrar eden', 'x + 5', 'x²', '|x|'], ['t koşulu', '<b>her reel sayı</b>', '<b>t ≥ 0</b>', '<b>t ≥ 0</b>']])
    + formul('|x| = t ve t &gt; 0 ⇒ x = ±t', 't = 0 ⇒ x = 0') + dogru,
    ornek(1, '(x² − 2x)² − 11(x² − 2x) + 24 = 0 denklemini çöz.',
          ['t² − 11t + 24 = 0, t = 3 veya 8', 'x² − 2x = 3 veya x² − 2x = 8'], 'Ç.K. = {−2, −1, 3, 4}'),
    ornek(2, 'x² − 4|x| + m = 0 denkleminin tam üç farklı reel kökü varsa m kaçtır?',
          ['|x| = t: t² − 4t + m = 0', 'köklerden biri t = 0, diğeri t = 4 &gt; 0'], 'm = 0'),
    hata('x² = t ve t = −4', 'x = ±2', 'Buradan reel kök gelmez.'))

# ================= 8. Problemler =================
cerceve = svg(214, 150,
              dortgen(6, 6, 170, 116, '#fff1e2', TURUNCU) + dortgen(30, 30, 122, 68, '#dfe5ff')
              + yazi(91, 70, 'resim', GRI, 12.5) + yazi(91, 45, 'a', MAVI, 14) + yazi(44, 70, 'b', MAVI, 14)
              + yazi(91, 23, 'x', TURUNCU) + yazi(91, 115, 'x', TURUNCU) + yazi(18, 68, 'x', TURUNCU) + yazi(164, 68, 'x', TURUNCU)
              + yazi(91, 141, 'a + 2x', LACIVERT, 12.5) + yazi(183, 68, 'b + 2x', LACIVERT, 12.5, 'start'))
cerceve = cerceve.replace('viewBox="0 0 214 150" width="214"', 'viewBox="0 0 234 150" width="234"')
kucuk = [r for r in range(1, 200) if yakin(r * (r + 6) / (2 * r + 6), 4)]
assert kucuk == [6]
assert yakin(24 / (10 + 2) + 24 / (10 - 2), 5) and ayni(kokler(5, -48, -20), [-.4, 10])
prob = tablo([['Problem', 'Eşitlik'], ['Yol', '<b>zaman = yol / hız</b>'],
              ['İş (birlikte t saat)', f"<b>{kesir(1, 'x')} + {kesir(1, 'y')} = {kesir(1, 't')}</b>"],
              ['Paylaşım', '<b>kişi başı = toplam / kişi</b>'], ['Çerçeveli alan', '<b>(a + 2x)(b + 2x)</b>'],
              ['Paralel direnç', f"<b>R = {kesir('R₁R₂', 'R₁ + R₂')}</b>"]], 'font-size:13px').replace('class="tb"', 'class="tb tk"')
B8 = kutu(8, 'Denklem Kurma', 'Bilinmeyene x de, eşitliği kur, çöz, anlamsız kökü at.',
    f'<div class="yandan">{prob}{cerceve}</div>',
    ornek(1, 'Paralel bağlı iki dirençten biri diğerinden 6 Ω büyük, eşdeğer direnç 4 Ω ise küçük direnç kaç Ω’dur?',
          [f"{kesir('x(x + 6)', '2x + 6')} = 4", 'x² − 2x − 24 = 0'], 'x = 6 Ω'),
    ornek(2, 'Akıntı hızı 2 km/sa olan nehirde bir tekne 24 km gidip dönüyor. Toplam 5 saat sürdüyse teknenin durgun sudaki hızı kaç km/sa’dır?',
          [f"{kesir(24, 'v + 2')} + {kesir(24, 'v − 2')} = 5", '5v² − 48v − 20 = 0, v &gt; 2'], 'v = 10'),
    hata('Uzunluk x: x = −8 veya x = 5', 'İki değer de cevap', 'Yalnız x = 5'))


# ---------- yeni düzen: Neden?, Sen dene, sık hata gerekçesi ----------
tam = range(-200, 201)
assert ayni(kokler(1, -9, 20), [4, 5]) and ayni(kokler(2, -5, -3), [-.5, 3])
assert [x for x in tam if (x - 2) * (x + 3) == 14] == [-5, 4]
assert 16 - 4 == 12 and [k for k in tam if 36 - 4 * k == 0] == [9]
assert len([k for k in tam if (k - 1) ** 2 - 16 < 0]) == 7
assert ayni(kokler(1, -2, -1), [1 - sqrt(2), 1 + sqrt(2)])
assert ayni(kokler(1, 3, 1), [(-3 - sqrt(5)) / 2, (-3 + sqrt(5)) / 2])
assert yakin(kokler(1, -4, 1)[1] - kokler(1, -4, 1)[0], 2 * sqrt(3))
assert 7 + 10 == 17 and yakin(sum(r * r for r in kokler(1, -4, 1)), 14)
assert [m for m in tam if (k := kokler(1, -6, m)) and len(k) == 2 and yakin(k[1], 2 * k[0])] == [8]
assert ayni(kokler(1, -9, 14), [2, 7]) and ayni(kokler(1, -2, -2), [1 - sqrt(3), 1 + sqrt(3)])
assert ayni(kokler(1, -7, 8), [r + 1 for r in kokler(1, -5, 2)])
assert [m for m in tam if (k := kokler(1, m - 3, -16)) and yakin(k[0] + k[1], 0)] == [3]
assert [m for m in tam if (k := kokler(1, -12, m)) and len(k) == 2 and yakin(k[1], 3 * k[0])] == [27]
assert sum(k for k in tam if sum(any(yakin(a, b) for b in kokler(1, k, -6)) for a in (1, 3)) == 1) == 4
assert [x for x in tam if x ** 4 - 5 * x * x + 4 == 0] == [-2, -1, 1, 2]
assert [x for x in tam if (x + 1) ** 2 - 5 * (x + 1) + 6 == 0] == [1, 2]
assert [x for x in tam if x ** 4 - 3 * x * x - 4 == 0] == [-2, 2]
assert [n for n in range(1, 100) if n * (n + 1) == 72] == [8] and [a for a in range(1, 100) if a * (a + 4) == 45] == [5]
assert [n for n in range(1, 100) if yakin(600 / n - 600 / (n + 5), 20)] == [10]

EK = [
 ('Çarpımın 0 olması için çarpanlardan en az biri 0 olmalıdır. Bu kural yalnız sağ taraf 0 iken işler.',
  'x’e bölersen x = 0 kökünü kaybedersin.',
  [('x² − 9x + 20 = 0 denkleminin kökleri nelerdir?', '4 ve 5'),
   ('2x² − 5x − 3 = 0 denkleminin kökleri nelerdir?', f"−{kesir(1, 2)} ve 3"),
   ('(x − 2)(x + 3) = 14 denkleminin çözüm kümesi nedir?', '{−5, 4}')]),
 ('Kök formülünde Δ’nın karekökü alınır: Δ pozitifse iki değer, sıfırsa tek değer çıkar; negatifin reel karekökü yoktur.',
  'c negatif olduğundan −4ac pozitiftir.',
  [('x² − 4x + 1 = 0 denkleminin Δ değeri kaçtır?', '12'),
   ('x² + 6x + k = 0 denkleminin çakışık iki kökü varsa k kaçtır?', '9'),
   ('x² + (k − 1)x + 4 = 0 denkleminin reel kökü yoksa k kaç tam sayı değeri alır?', '7')]),
 ('Formül, denklemi tam kareye tamamlayınca elde edilir; bu yüzden çarpanlarına ayıramadığın denklemde de çalışır.',
  'Payda 2a, −b’nin de altındadır.',
  [('x² − 2x − 1 = 0 denklemini çöz.', f"1 ± {kok('2')}"),
   ('x² + 3x + 1 = 0 denklemini çöz.', kesir('−3 ± ' + kok('5'), 2)),
   ('y = x² ile y = 4x − 1 grafiklerinin kesim noktalarının apsisleri farkı (mutlak değerce) kaçtır?', f"2{kok('3')}")]),
 ('a(x − x₁)(x − x₂) çarpımını açıp ax² + bx + c ile karşılaştırınca kökler toplamı ve çarpımı ortaya çıkar.',
  'Toplam −b/a’dır; b = 12 olduğu için sonuç negatiftir.',
  [('x² − 7x + 10 = 0 için x₁ + x₂ + x₁x₂ kaçtır?', '17'),
   ('x² − 4x + 1 = 0 için x₁² + x₂² kaçtır?', '14'),
   ('x² − 6x + m = 0 denkleminin bir kökü diğerinin 2 katı ise m kaçtır?', '8')]),
 ('Kökleri x₁, x₂ olan denklem (x − x₁)(x − x₂) = 0’dır; parantezleri açınca x² − Sx + P elde edilir.',
  'x’in katsayısı −S’dir; S = 5 olduğundan −5x yazılır.',
  [('Kökleri 2 ve 7 olan, başkatsayısı 1 olan denklem nedir?', 'x² − 9x + 14 = 0'),
   (f"Kökleri 1 − {kok('3')} ve 1 + {kok('3')} olan, başkatsayısı 1 olan denklem nedir?", 'x² − 2x − 2 = 0'),
   ('x² − 5x + 2 = 0 köklerinin 1’er fazlasını kök kabul eden denklem nedir?', 'x² − 7x + 8 = 0')]),
 ('Kökler arasındaki bağ fazladan bir denklem verir; toplamda ya da çarpımda tek harf kalır.',
  'Toplam 0 olur; −b/a = 0 için b = 0 gerekir.',
  [('x² + (m − 3)x − 16 = 0 denkleminin simetrik iki kökü varsa m kaçtır?', '3'),
   ('x² − 12x + m = 0 denkleminin bir kökü diğerinin 3 katı ise m kaçtır?', '27'),
   ('x² − 4x + 3 = 0 ile x² + kx − 6 = 0 yalnız bir ortak köke sahipse k’nin alabileceği değerlerin toplamı kaçtır?', '4')]),
 ('Tekrar eden ifadeye tek harf verince denklem ikinci dereceye iner; ama aranan t değil x’tir.',
  'Hiçbir reel sayının karesi negatif olamaz.',
  [('x⁴ − 5x² + 4 = 0 denkleminin kaç reel kökü vardır?', '4'),
   ('(x + 1)² − 5(x + 1) + 6 = 0 denkleminin kökleri nelerdir?', '1 ve 2'),
   ('x⁴ − 3x² − 4 = 0 denkleminin reel köklerinin çarpımı kaçtır?', '−4')]),
 ('Sözdeki bağıntı denkleme dönüşür; ama denklemin her kökü sorudaki duruma uymayabilir.',
  'Uzunluk negatif olamaz.',
  [('Ardışık iki pozitif tam sayının çarpımı 72 ise küçük olanı kaçtır?', '8'),
   ('Uzun kenarı kısa kenarından 4 cm fazla olan dikdörtgenin alanı 45 cm². Kısa kenar kaç cm’dir?', '5'),
   ('600 TL eşit paylaşılacaktır. 5 kişi daha katılınca kişi başı 20 TL azalıyor. Başta kaç kişi vardı?', '10')]),
]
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

g = sk_g(lambda x: x * x, -1.6, 4.2, -2.2, 5.2, -3, 18.5, 22, 5.5)
g.parca((-.4, -2.6), (4.6, 17.4), TURUNCU, 2)
for x_ in (2 - sqrt(3), 2 + sqrt(3)):
    g.nokta(x_, 4 * x_ - 1, '#222')
g.yazi(-1.6, 5, 'y = x²', MAVI, 11, dy=-2); g.yazi(5.1, 3, 'y = 4x − 1', TURUNCU, 11, 'end', dy=8)
sk_koy(3, 3, 'Şekildeki grafiklerin kesim noktalarının apsisleri farkı (mutlak değerce) kaçtır?', g.svg())
assert 5 * (5 + 4) == 45
sk_koy(8, 2, 'Şekildeki dikdörtgenin alanı 45 cm²’dir. Kısa kenar kaç cm’dir?', sk_svg(150, 82,
       '<rect x="34" y="8" width="108" height="56" fill="#eef1ff" stroke="#1e3fd8" stroke-width="2"/>',
       sk_t(18, 40, 'x', TURUNCU, 13), sk_t(88, 78, 'x + 4', TURUNCU, 12), sk_t(88, 41, '45 cm²')))

yaz_ozet(D, PID, 'İkinci Dereceden Denklemler',
    ['Çarpanlara ayırma', 'Diskriminant', 'Kök formülü', 'Kök–katsayı', 'Denklem yazma',
     'Özel kökler', 'Dönüşümler', 'Problemler'],
    [sayfa(b, e) for b, e in zip([B1, B2, B3, B4, B5, B6, B7, B8], EK)], sinav='AYT')

# uzun konu adı başlık kutusuna sığsın
_yol = os.path.join(D, 'konu-ozeti.html')
_h = open(_yol, encoding='utf-8').read()
_h = _h.replace('<br>İkinci Dereceden Denklemler – Konu Özeti</h1>',
                '<br><span style="font-size:17px">İkinci Dereceden Denklemler – Konu Özeti</span></h1>')
assert 'font-size:17px">İkinci' in _h
open(_yol, 'w', encoding='utf-8').write(_h)
