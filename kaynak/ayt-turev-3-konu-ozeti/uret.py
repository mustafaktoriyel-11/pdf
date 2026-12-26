"""AYT Türev 3 konu özeti (mavi tema, 8 konu, 8 sayfa: yeni düzen). Kullanım: python3 uret.py  ->  konu-ozeti.html"""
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

from math import pi, hypot

PID = 'ayt-turev-3-konu-ozeti'
T = turev
T2 = lambda f, x, h=1e-4: (f(x + h) - 2 * f(x) + f(x - h)) / h ** 2
def aralik(a, b, n=60000): return [a + (b - a) * i / n for i in range(n + 1)]
def svg(w, h, ic):
    return f'<svg class="graf" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{ic}</svg>'
def yz(x, y, m, renk=LACIVERT, boy=13, hiza='middle'):
    return (f'<text x="{x}" y="{y}" text-anchor="{hiza}" font-family="DejaVu Sans" font-size="{boy}" '
            f'font-weight="700" fill="{renk}">{m}</text>')

# ================= 1. Kapalı aralıkta en büyük - en küçük =================
f1 = lambda x: (x ** 3 / 3 - 3 * x * x + 8 * x) / 2 - .2     # tepe x = 2, çukur x = 4
assert yakin(T(f1, 2), 0) and yakin(T(f1, 4), 0)
a, b = .6, 6
g = Graf(-.6, 6.9, -.5, 6.4, 46, 14)
g.egri(f1, a, b)
for x in (2, 4):
    g.parca((x - .6, f1(x)), (x + .6, f1(x)), TURUNCU, 2.2)
for x, ad in ((a, 'a'), (2, 'c'), (4, 'd'), (b, 'b')):
    g.kilavuz(x, f1(x)); g.isaret_x(x, ad)
for x in (2, 4): g.nokta(x, f1(x))
assert max(f1(x) for x in (a, 2, 4, b)) == f1(b) and min(f1(x) for x in (a, 2, 4, b)) == f1(a)
g.nokta(a, f1(a), KIRMIZI); g.nokta(b, f1(b), YESIL)
g.yazi(b, f1(b), 'en büyük', YESIL, 12, 'end', dx=-12, dy=-2)
g.yazi(a, f1(a), 'en küçük', KIRMIZI, 10.5, 'start', dx=3, dy=14)
g.yazi(2, f1(2), 'f′ = 0', TURUNCU, 12, dy=-9)
g.yazi(4, f1(4), 'f′ = 0', TURUNCU, 12, dy=-10)
G1 = g.svg()

h1 = lambda x: x ** 3 - 3 * x * x - 6
assert yakin(max(h1(x) for x in aralik(-1, 4)), 10, 1e-6)
h2 = lambda x: x + 4 / x
degerler = [h2(x) for x in aralik(1, 5)]
assert [n for n in range(-20, 21) if min(degerler) - 1e-9 <= n <= max(degerler) + 1e-9] == [4, 5]
B1 = kutu(1, 'En Büyük ve En Küçük Değer', '[a, b]’de sürekli f için f′ = 0 noktaları ile uç noktalardaki değerleri karşılaştır.',
    G1,
    ornek(1, 'f(x) = x³ − 3x² + k fonksiyonunun [−1, 4] aralığındaki en büyük değeri 10 ise k kaçtır?',
          ['f′ = 0: x = 0, 2. f(−1) = f(2) = k − 4', 'f(0) = k, f(4) = k + 16 = 10'], 'k = −6'),
    ornek(2, f"f(x) = x + {kesir(4, 'x')} fonksiyonu [1, 5] aralığında kaç farklı tam sayı değeri alır?",
          ['f′ = 0: x = 2. f(1) = 5, f(2) = 4, f(5) = 5,8', 'Değerler [4; 5,8]: 4 ve 5'], '2'),
    hata('[0, 3]’te f(x) = (x − 1)²', 'En büyük f(1) = 0', 'Uçta: f(3) = 4'))

# ================= 2. Optimizasyon adımları =================
def adim(n, ad, alt):
    return (f'<div class="formul" style="flex-direction:column;gap:0;font-size:14px;line-height:19px;padding:2px 10px">'
            f'<span>{n}. {ad}</span><span style="font-weight:400;font-size:12.5px">{alt}</span></div>')
adimlar = ('<div style="display:grid;grid-template-columns:auto auto;gap:6px">' + adim(1, 'Değişken seç', 'x ve aralığı')
           + adim(2, 'Fonksiyon kur', 'koşulu kullan, tek değişken') + adim(3, 'Türevi sıfırla', 'f′(x) = 0')
           + adim(4, 'Kontrol et', 'işaret tablosu, uçlar') + '</div>')
p = lambda x: 4 - (x - 3) ** 2
g = Graf(-.6, 6.2, -.6, 4.9, 40, 18)
g.egri(p, 1, 5)
g.parca((2, 4), (4, 4), TURUNCU, 2.4); g.kilavuz(3, 4); g.nokta(3, 4)
g.isaret_x(3, 'x₀')
g.yazi(3, 4, 'f′(x₀) = 0', TURUNCU, 12, dy=-10)
g.yazi(1.6, 2.4, 'f′ &gt; 0', YESIL, 12, 'end')
g.yazi(4.4, 2.4, 'f′ &lt; 0', KIRMIZI, 12, 'start')
G2 = g.svg()

pr = lambda a: a * a * (9 - 2 * a)        # 8a + 4h = 36  =>  h = 9 - 2a
assert yakin(max(pr(a) for a in aralik(0, 4.5)), 27, 1e-5) and yakin(pr(3), 27)
kare = lambda x: (x / 4) ** 2 + ((40 - x) / 4) ** 2
assert yakin(min(kare(x) for x in aralik(0, 40)), 50, 1e-5)
B2 = kutu(2, 'Optimizasyon Adımları', '“En çok, en az” soruluyorsa büyüklüğü tek değişkenli fonksiyon yap.',
    f'<div class="yandan">{adimlar}{G2}</div>',
    ornek(1, 'Ayrıtlarının uzunlukları toplamı 36 cm olan bir kare dik prizmanın hacmi en çok kaç cm³ olabilir?',
          ['8a + 4h = 36, V = a²(9 − 2a)', 'V′ = 18a − 6a² = 0, a = 3'], 'V(3) = 27'),
    ornek(2, '40 cm’lik tel iki parçaya kesilip her parçadan bir kare yapılıyor. Alanlar toplamı en az kaç cm²’dir?',
          ['A = (x² + (40 − x)²) / 16', 'A′ = 0, x = 20'], '50'),
    hata('Soru hacmin en büyüğünü istiyor', 'Cevap: a = 3', 'Cevap: V(3) = 27'))

# ================= 3. Geometrik optimizasyon =================
def c(x1, y1, x2, y2, renk='#222', k=1.4, kesik=False):
    ek = ' stroke-dasharray="4 3"' if kesik else ''
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{renk}" stroke-width="{k}"{ek}/>'
# karton: a = 120 px, x = 20 px
kart = '<rect x="22" y="20" width="120" height="120" fill="#e8edff" stroke="#1e3fd8" stroke-width="2"/>'
for X, Y in ((22, 20), (122, 20), (22, 120), (122, 120)):
    kart += f'<rect x="{X}" y="{Y}" width="20" height="20" fill="#fff" stroke="{KIRMIZI}" stroke-width="1.4" stroke-dasharray="4 3"/>'
kart += yz(82, 13, 'a') + yz(12, 35, 'x') + yz(32, 156, 'x') + yz(82, 85, 'a − 2x')
# nehir kenarı: L = 4x
neh = ('<rect x="14" y="30" width="144" height="18" fill="#bfe0fa"/>' + yz(86, 43, 'nehir', boy=12)
       + '<rect x="30" y="48" width="112" height="56" fill="#e6f7ec"/>'
       + c(30, 48, 30, 104, YESIL, 2.6) + c(142, 48, 142, 104, YESIL, 2.6) + c(30, 104, 142, 104, YESIL, 2.6)
       + yz(19, 81, 'x') + yz(153, 81, 'x') + yz(86, 124, 'L − 2x'))
# köşegeni sabit dikdörtgen: kare
kg = ('<rect x="30" y="30" width="90" height="90" fill="#e8edff" stroke="#1e3fd8" stroke-width="2"/>'
      + c(30, 120, 120, 30, TURUNCU, 2) + yz(63, 70, 'k', TURUNCU) + yz(75, 140, 'x') + yz(132, 80, 'x'))
def sek(s, ad, f): return (s, f'<div style="text-align:center">{ad}<br><b style="color:{MAVI};font-size:13.5px">{f}</b></div>')
sekiller = yanyana(sek(svg(160, 165, kart), 'Köşelerden kare kes', 'en büyük V: x = a/6'),
                   sek(svg(172, 135, neh), 'Üç kenarı L telle çevir', 'en büyük A: x = L/4'),
                   sek(svg(150, 148, kg), 'Köşegeni k sabit', 'en büyük alan: kare'))
kutu_v = lambda x: x * (6 - 2 * x) ** 2
assert abs(max(aralik(0, 3), key=kutu_v) - 1) < 1e-3
assert abs(max(aralik(0, 4), key=lambda x: x * (8 - 2 * x)) - 2) < 1e-3
assert abs(max(aralik(0, 10), key=lambda x: x * (100 - x * x) ** .5) ** 2 - 50) < .01
assert yakin(min(hypot(x, 14 - x) for x in aralik(0, 14)), 7 * 2 ** .5, 1e-6)
assert yakin(max(pi * r * r * (15 - r) for r in aralik(0, 15)) / pi, 500, 1e-5)
B3 = kutu(3, 'Geometrik Optimizasyon', 'Şekli çiz, x’i yerleştir; en kısa uzaklıkta d yerine d²’nin türevini al.',
    sekiller,
    ornek(1, 'Çevresi 28 cm olan bir dikdörtgenin köşegeni en az kaç cm olabilir?',
          ['d² = x² + (14 − x)²', '(d²)′ = 4x − 28 = 0, x = 7'], 'd = 7√2'),
    ornek(2, 'Çevresi 30 cm olan bir dikdörtgen bir kenarı etrafında döndürülüyor. Oluşan silindirin hacmi en çok kaç cm³’tür?',
          ['h = 15 − r, V = π(15r² − r³)', 'V′ = π(30r − 3r²) = 0, r = 10'], '500π'),
    hata('Kesilen x için aralık', 'x &gt; 0 yeter', '0 &lt; x &lt; a/2'))

# ================= 4. İkinci türev ve çukurluk =================
def cuk(yon, renk):
    g = Graf(-3, 3.2, -.6, 5.8, 36, 19)
    f = (lambda x: .5 * x * x + 1) if yon > 0 else (lambda x: 5.2 - .5 * x * x)
    g.egri(f, -2.5, 2.5, renk, 2.6)
    for x0 in (-1.6, 1.6):
        m = T(f, x0)
        g.parca((x0 - .7, f(x0) - .7 * m), (x0 + .7, f(x0) + .7 * m), TURUNCU, 2)
        g.nokta(x0, f(x0), renk)
    sol, sag = (('eğim −', 'eğim +') if yon > 0 else ('eğim +', 'eğim −'))
    y = .45 if yon > 0 else 1.6
    g.yazi(-1.5, y, sol, TURUNCU, 12); g.yazi(1.5, y, sag, TURUNCU, 12)
    return g.svg()
q = lambda x: x ** 4 + 4 * x ** 3 + 6 * x * x
assert min(a for a in range(-10, 30) if all(T2(lambda x: x ** 4 + 4 * x ** 3 + a * x * x, x) >= -1e-4 for x in aralik(-6, 6, 1200))) == 6
r4 = lambda x: x ** 4 - 8 * x * x + 3
assert yakin(T(r4, 0), 0) and T2(r4, 0) < 0 and r4(0) == 3
B4 = kutu(4, 'İkinci Türev ve Çukurluk', 'f″ &gt; 0 ise eğim artar: çukur yukarı. f″ &lt; 0 ise eğim azalır: çukur aşağı.',
    yanyana((cuk(1, YESIL), 'f″ &gt; 0: çukur yukarı (∪)'), (cuk(-1, KIRMIZI), 'f″ &lt; 0: çukur aşağı (∩)'))
    + formul('f′(a) = 0, f″(a) &gt; 0: yerel min', 'f′(a) = 0, f″(a) &lt; 0: yerel maks'),
    ornek(1, 'f(x) = x⁴ + 4x³ + ax² her yerde çukur yukarı <span style="white-space:nowrap">(f″(x) ≥ 0)</span> ise a tam sayısı en az kaçtır?',
          ['f″ = 12x² + 24x + 2a ≥ 0', 'Δ = 576 − 96a ≤ 0, a ≥ 6'], '6'),
    ornek(2, 'f(x) = x⁴ − 8x² + 3 fonksiyonunun yerel maksimum değeri kaçtır?',
          ['f′ = 4x³ − 16x = 0: x = −2, 0, 2', 'f″ = 12x² − 16, yalnız f″(0) &lt; 0'], 'f(0) = 3'),
    hata('f′(a) = 0 ve f″(a) &gt; 0', 'a’da yerel maksimum', 'a’da yerel minimum'))

# ================= 5. Büküm noktası =================
k3 = lambda x: (x ** 3 - 3 * x) / 1.0
g = Graf(-2.7, 2.9, -2.8, 3.2, 36, 20)
g.egri(k3, -2.05, 0, KIRMIZI, 2.6); g.egri(k3, 0, 2.05, YESIL, 2.6)
g.nokta(0, 0, TURUNCU)
g.yazi(-1.1, -.9, 'f″ &lt; 0', KIRMIZI, 12)
g.yazi(1.1, .7, 'f″ &gt; 0', YESIL, 12)
g.yazi(.25, 1.9, 'büküm', TURUNCU, 12, 'start')
g.cizgi_px(g.X(.55), g.Y(1.75), g.X(.06), g.Y(.2), TURUNCU, 1.2)
Ga = g.svg()
g = Graf(-2.2, 4.2, -.8, 5.8, 36, 20)
g.egri(lambda x: x ** 4, -1.53, 1.53, MAVI, 2.6); g.nokta(0, 0)
g.yazi(1.25, .6, 'f(x) = x⁴', MAVI, 12, 'start', dx=6)
Gb = g.svg()

m3 = lambda x: x ** 3 + 3 * x * x - 4
assert yakin(T2(m3, -1), 0, 1e-3) and yakin(T(m3, -1), -3)
m4 = lambda x: x ** 4 - 6 * x ** 3 + 12 * x * x
assert yakin(T2(m4, 1), 0, 1e-3) and yakin(T2(m4, 2), 0, 1e-3) and T2(m4, .9) > 0 > T2(m4, 1.5) and T2(m4, 2.1) > 0
assert (m4(2) - m4(1)) / 1 == 9
B5 = kutu(5, 'Büküm Noktası', 'Grafiğin sürekli olduğu bir noktada f″ işaret değiştiriyorsa orası büküm noktasıdır.',
    yanyana((Ga, f'{VAR} İşaret değişiyor: büküm var'), (Gb, f'{YOK} f″(0) = 0 ama büküm yok'))
    + formul(f"f(x) = ax³ + bx² + cx + d için büküm apsisi: x = −{kesir('b', '3a')}"),
    ornek(1, 'f(x) = x³ + 3x² − 4 grafiğine büküm noktasında çizilen teğetin eğimi kaçtır?',
          ['f″ = 6x + 6 = 0, x = −1', 'f′(−1) = 3 − 6'], '−3'),
    ornek(2, 'f(x) = x⁴ − 6x³ + 12x² grafiğinin büküm noktalarından geçen doğrunun eğimi kaçtır?',
          ['f″ = 12(x − 1)(x − 2) = 0: x = 1, 2', 'f(1) = 7, f(2) = 16'], '9'),
    hata('f(x) = x⁴, f″(0) = 0', '(0, 0) büküm noktası', 'f″ işaret değiştirmez'))

# ================= 6. f, f′, f″ ilişkisi =================
F = lambda x: x ** 3 / 3 - x * x
F1 = lambda x: x * x - 2 * x
F2 = lambda x: 2 * x - 2
assert all(yakin(T(F, x), F1(x)) and yakin(T(F1, x), F2(x)) for x in (-1, 0, 1, 2, 3))
def panel(f, a, b, y0, y1, by, renk, isaretler, noktalar):
    g = Graf(-1.5, 3.5, y0, y1, 36, by)
    g.egri(f, a, b, renk, 2.6)
    for x in isaretler: g.nokta(x, f(x), TURUNCU)
    for x, ust in noktalar: g.isaret_x(x, ust=ust)
    return g
g = panel(F, -1, 3.2, -2.4, 1.8, 23, MAVI, (0, 1, 2), ((1, True), (2, True)))
g.kilavuz(1, F(1)); g.kilavuz(2, F(2))
g.yazi(-.15, F(0), 'maks', TURUNCU, 11, 'end', dy=-8); g.yazi(2, F(2), 'min', TURUNCU, 11, dy=18)
g.yazi(.68, -1.4, 'büküm', TURUNCU, 11, dy=4)
P1 = g.svg()
g = panel(F1, -.9, 2.9, -1.8, 3.4, 19, YESIL, (0, 1, 2), ((1, True),))
g.kilavuz(1, -1); g.yazi(2, 0, '2', '#222', 12, dx=9, dy=15)
g.yazi(1, -1, 'tepe', TURUNCU, 11, dy=18)
P2 = g.svg()
g = panel(F2, -.8, 2.8, -4.2, 4.2, 12, KIRMIZI, (1,), ())
g.yazi(1, 0, '1', '#222', 12, dx=-9, dy=-7)
P3 = g.svg()

az = lambda x: x ** 3 / 3 - 3 * x * x
assert [n for n in range(-20, 21) if T(az, n) < -1e-3 and T2(az, n) > 1e-3] == [4, 5]
d1 = lambda x: (x - 3) ** 2 * (x + 1)
assert [n for n in (-1, 3) if d1(n - .01) * d1(n + .01) < 0] == [-1]
B6 = kutu(6, 'f, f′, f″ İlişkisi', 'f′ işaret değiştirirse f’de ekstremum, f′ ekstremum yaparsa f’de büküm olur.',
    yanyana((P1, 'f: kübik'), (P2, 'f′: parabol'), (P3, 'f″: doğru'))
    + '<table class="tb" style="font-size:13px"><tr style="height:24px"><th>İşaret</th><td>f′ &gt; 0</td><td>f′ &lt; 0</td><td>f″ &gt; 0</td><td>f″ &lt; 0</td></tr>'
      '<tr><th>Anlamı</th><td>f artan</td><td>f azalan</td><td>f′ artan, f ∪</td><td>f′ azalan, f ∩</td></tr></table>',
    ornek(1, 'f′(x) = x² − 6x ise f’nin hem azalan hem çukur yukarı olduğu aralıkta kaç x tam sayısı vardır?',
          ['Azalan: 0 &lt; x &lt; 6', 'f″ = 2x − 6 &gt; 0: x &gt; 3. Tam sayılar 4, 5'], '2'),
    ornek(2, 'f′(x) = (x − 3)² · (x + 1) ise f’nin kaç yerel ekstremumu vardır?',
          ['x = 3’te f′ işaret değiştirmez.', 'Yalnız x = −1’de (− → +)'], '1'),
    hata('f′ grafiği x eksenini keserek geçiyor', 'f’nin kökü', 'f’nin ekstremumu'))

# ================= 7. Hareket =================
def kutucuk(x, w, ust, alt, renk, zemin):
    return (f'<rect x="{x}" y="6" width="{w}" height="46" rx="10" fill="{zemin}" stroke="{renk}" stroke-width="1.6"/>'
            + yz(x + w / 2, 27, ust, renk, 15) + yz(x + w / 2, 44, alt, renk, 11.5))
def ok(x1, y1, x2, renk='#222'):
    s = 1 if x2 > x1 else -1
    return c(x1, y1, x2 - 7 * s, y1, renk, 2.4) + f'<path d="M{x2} {y1}l{-9*s} -5v10z" fill="{renk}"/>'
zincir = (kutucuk(20, 110, 's(t)', 'konum', LACIVERT, '#eef1ff') + ok(140, 29, 190)
          + kutucuk(200, 130, 'v = s′(t)', 'hız', YESIL, '#eefaf3') + ok(340, 29, 390)
          + kutucuk(400, 130, 'a = v′(t)', 'ivme', TURUNCU, '#fff5ea'))
yol = (c(30, 108, 535, 108, '#222', 1.3)
       + ''.join(c(x, 103, x, 113) for x in (70, 190, 370, 500))
       + yz(70, 130, 's(0)') + yz(190, 130, 's(t₂)') + yz(370, 130, 's(t₁)') + yz(500, 130, 's(b)')
       + ok(70, 46, 370, MAVI) + yz(220, 38, 'ileri', MAVI, 12)
       + ok(370, 68, 190, KIRMIZI) + yz(280, 61, 'geri (v &lt; 0)', KIRMIZI, 12)
       + ok(190, 90, 500, MAVI) + yz(345, 84, 'ileri', MAVI, 12)
       + c(370, 46, 370, 68, GRI, 1, True) + c(190, 68, 190, 90, GRI, 1, True))
yol = yol.replace('y="38"', 'y="38"')
G7 = svg(550, 56, zincir) + f'<svg class="graf" viewBox="0 26 550 110" width="550" height="110">{yol}</svg>'
s = lambda t: t ** 3 - 9 * t * t + 15 * t
zam = aralik(0, 7)
assert yakin(sum(max(s(u) - s(w), 0) for u, w in zip(zam, zam[1:])), 32, 1e-4)
assert yakin(min(T(lambda t: t ** 3 - 6 * t * t + 17 * t, t) for t in aralik(0, 6, 6000)), 5, 1e-3)
B7 = kutu(7, 'Konum, Hız, İvme', 'v = 0 olup işaret değiştirince yön değişir; en büyük, en küçük hızda a = 0’a ve uçlara bak.',
    G7 + formul('Toplam yol = |s(t₁) − s(0)| + |s(t₂) − s(t₁)| + |s(b) − s(t₂)|'),
    ornek(1, 's(t) = t³ − 9t² + 15t (m, sn; t ≥ 0) ile hareket eden cisim geri yönde toplam kaç metre yol alır?',
          ['v = 3(t − 1)(t − 5) &lt; 0: 1 &lt; t &lt; 5', 's(1) = 7, s(5) = −25'], '32 m'),
    ornek(2, 's(t) = t³ − 6t² + kt (t ≥ 0) hareketinde hızın en küçük değeri 5 m/sn ise k kaçtır?',
          ['a = 6t − 12 = 0, t = 2', 'v(2) = k − 12 = 5'], 'k = 17'),
    hata('[0, b]’de toplam yol', '|s(b) − s(0)|', 'Dönüş anlarında böl'))

# ================= 8. En dik nokta ve ekonomi =================
S = lambda x: -(x - 3) ** 3 / 8 + .9 * (x - 3) + 3
assert yakin(T2(S, 3), 0, 1e-3) and T(S, 3) > max(T(S, 2.5), T(S, 3.5))
g = Graf(-.6, 6.6, -.6, 5.8, 34, 20)
g.egri(S, .5, 5.5)
m = T(S, 3)
g.parca((1.4, 3 - 1.6 * m), (4.6, 3 + 1.6 * m), TURUNCU, 2)
g.kilavuz(3, 3); g.isaret_x(3, 'x₀'); g.nokta(3, 3, TURUNCU)
g.yazi(2.7, 4, 'en dik yer', TURUNCU, 12, 'end')
g.yazi(3.4, 2.2, 'f″(x₀) = 0', TURUNCU, 12, 'start')
G8 = g.svg()
u = lambda x: x ** 3 - 9 * x * x + 30 * x
assert abs(min(aralik(-2, 8), key=lambda x: T(u, x)) - 3) < 1e-3 and yakin(T(u, 3), 3) and u(3) == 3 * 3 + 27
kar = lambda x: x * (100 - x) - (20 * x + 300)
assert max(kar(x) for x in range(101)) == 1300
B8 = kutu(8, 'En Dik Nokta ve Ekonomi', 'Eğimin en büyük ya da en küçük değeri istenirse f′’nün türevini al.',
    yandan(('En dik: f″(x) = 0, işaret değişir', 'Gelir = birim fiyat · adet', 'Kâr = gelir − maliyet',
            f"Birim maliyet = {kesir('C(x)', 'x')}"), G8).replace('<div class="fs">', '<div class="fs" style="gap:4px">'),
    ornek(1, 'f(x) = x³ − 9x² + 30x grafiğinin eğimi en küçük olan teğetinin denklemi nedir?',
          ['f″ = 6x − 18 = 0, x = 3', 'f′(3) = 3, f(3) = 36'], 'y = 3x + 27'),
    ornek(2, 'x ürünün her biri (100 − x) TL’ye satılıyor, toplam maliyet (20x + 300) TL’dir. Kâr en çok kaç TL olur?',
          ['K(x) = x(100 − x) − 20x − 300', 'K′ = 80 − 2x = 0, x = 40'], '1300 TL'),
    hata('En küçük birim maliyet', 'C′(x) = 0', '(C(x)/x)′ = 0'))


EK = [
('Kapalı aralıkta sürekli fonksiyon en uç değerini ya tepede/çukurda ya da aralığın ucunda alır; başka aday yoktur.',
 'f′ = 0 noktası burada en küçük değeri verir; en büyük değer uçtadır.',
 [('f(x) = x² − 4x fonksiyonunun [0, 5] aralığındaki en büyük değeri kaçtır?', '5'),
  ('Grafiğe göre f’nin en büyük ve en küçük değerlerinin toplamı kaçtır?', '3'),
  ('f(x) = x³ − 12x + 1 fonksiyonunun [−3, 1] aralığındaki en büyük değeri kaçtır?', '17')]),
('Koşul, değişkenlerden birini diğeri cinsinden yazdırır; tek değişkene inince f′ = 0 uç değeri gösterir.',
 'Soru neyi istiyorsa onu yaz: bulduğun a, hacmin kendisi değildir.',
 [('Toplamı 12 olan iki sayının çarpımı en çok kaçtır?', '36'),
  (f'x &gt; 0 için x + {kesir(9, "x")} ifadesi en az kaçtır?', '6'),
  ('x + y = 9 ve x, y pozitif ise x² · y en çok kaçtır?', '108')]),
('Uzaklık negatif olamayacağından d en küçükken d² de en küçüktür; kök gidince türev kolaylaşır.',
 'Kartonun tabanı a − 2x olduğundan x, a’nın yarısından küçük olmalıdır.',
 [('Köşesi y = 6 − x doğrusunda olan dikdörtgenin alanı en çok kaçtır?', '9'),
  ('Bir kenarı nehir olan dikdörtgen bahçenin üç kenarı 40 m telle çevriliyor. Alan en çok kaç m²’dir?', '200'),
  ('y = x² eğrisinin (3, 0) noktasına en yakın noktasının uzaklığı kaçtır?', kok(5))]),
('f″, f′’nün türevidir: pozitifse teğet eğimi sağa gittikçe artar, grafik yukarı kıvrılır.',
 'Çukur yukarı kısımdaki yatay teğet en alt noktadadır.',
 [('f(x) = x³ − 6x² hangi aralıkta çukur yukarıdır?', 'x &gt; 2'),
  ('f′(3) = 0 ve f″(3) = −5 ise x = 3’te ne vardır?', 'Yerel maksimum'),
  ('f(x) = x³ + ax² + 4 fonksiyonunun x = 2’de yerel minimumu varsa bu değer kaçtır?', '0')]),
('Büküm noktasında eğimin artışı azalışa (ya da tersi) döner; bunun için f″’nün işareti değişmelidir.',
 'f″ = 12x² iki yanda da artıdır; çukurluk yönü değişmez.',
 [('f(x) = x³ − 9x² grafiğinin büküm noktasının apsisi kaçtır?', '3'),
  ('f(x) = x³ + ax² + x grafiğinin büküm apsisi 1 ise a kaçtır?', '−3'),
  ('f(x) = x³ + ax² + bx grafiğinin büküm noktası (1, 2) ise b kaçtır?', '4')]),
('f′, f’nin eğimini; f″ de f′’nün eğimini verir. Artma ve azalma, bir sonraki türevin işaretinden okunur.',
 'f′ ekseni kesip işaret değiştirirse bu, f’nin kökü değil tepe ya da çukurudur.',
 [('Grafik f′’ye aittir. f’nin ekstremum apsisi ve türü nedir?', 'x = 2, minimum'),
  ('f′(x) = x² − 4x ise f’nin büküm noktasının apsisi kaçtır?', '2'),
  ('f′(x) = x² − 6x + 5 ise f’nin hem azalan hem çukur yukarı olduğu aralıkta kaç tam sayı vardır?', '1')]),
('Konumun değişme hızı hız, hızın değişme hızı ivmedir; bu yüzden her adımda bir türev alınır.',
 'Dönüş varsa yer değiştirme ile yol farklıdır; parçalar mutlak değerle toplanır.',
 [('s(t) = t² − 6t hareketinde cisim hangi t anında durur?', 't = 3'),
  ('Şekil hız–zaman grafiğidir. Cisim kaç kez yön değiştirir?', '2'),
  ('s(t) = t² − 4t (m) ise cisim [0, 5] süresinde toplam kaç metre yol alır?', '13 m')]),
('Eğim f′ ile verilir; eğimin en büyüğünü ya da en küçüğünü bulmak için f′’yü de türetirsin: f″.',
 'Birim maliyet bir bölümdür; en küçüğü istenen C(x)/x’in kendisi türetilir.',
 [('f(x) = x³ − 3x² grafiğinin teğet eğimi en az kaçtır?', '−3'),
  ('C(x) = x² + 5x + 100 TL ise birim maliyet kaç ürün için en azdır?', '10'),
  ('Ürünün maliyeti 10 TL. Satış fiyatı p TL iken (60 − p) adet satılıyor. Kâr p kaç TL iken en çoktur?', '35 TL')]),
]
_n = [i / 1000 for i in range(-3000, 5001)]
assert max(x * x - 4 * x for x in _n if 0 <= x <= 5) == 5
assert yakin(max(x**3 - 12 * x + 1 for x in _n if -3 <= x <= 1), 17)
assert max(x * (12 - x) for x in range(13)) == 36 and yakin(min(x + 9 / x for x in _n if x > 0), 6)
assert yakin(max(x * x * (9 - x) for x in _n if 0 <= x), 108) if False else max(x * x * (9 - x) for x in range(10)) == 108
assert yakin(max(x * (6 - x) for x in _n if 0 <= x <= 5), 9) and max(x * (40 - 2 * x) for x in range(21)) == 200
assert yakin(min(((x - 3)**2 + x**4)**.5 for x in _n), 5**.5)
assert 12 + 4 * -3 == 0 and 8 - 12 + 4 == 0 and 6 * 3 - 18 == 0 and 6 - 6 == 0 and 1 - 3 + 4 == 2
assert len([x for x in range(2, 5) if x > 3]) == 1
_s = [t * t - 4 * t for t in (i / 1000 for i in range(5001))]
assert yakin(sum(abs(b - a) for a, b in zip(_s, _s[1:])), 13)
assert min(3 * x * x - 6 * x for x in _n) == -3 and min(range(1, 101), key=lambda x: (x * x + 5 * x + 100) / x) == 10
assert max(range(10, 61), key=lambda p: (p - 10) * (60 - p)) == 35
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


_g = Graf(-2.8, 4.8, -1.8, 4.8, 21, 15, pay=12)
_g.parca((-2, 1), (0, 4)); _g.parca((0, 4), (2, -1)); _g.parca((2, -1), (4, 2))
for x, y in ((-2, 1), (0, 4), (2, -1), (4, 2)): _g.nokta(x, y)
for x, y in ((-2, 1), (2, -1), (4, 2)): _g.kilavuz(x, y)
_g.isaret_x(-2); _g.isaret_x(2, ust=True); _g.isaret_x(4); _g.isaret_y(4); _g.isaret_y(-1); _g.isaret_y(2); _g.isaret_y(1)
sk_koy(1, 2, 'Grafiğe göre f’nin en büyük ve en küçük değerlerinin toplamı kaçtır?', _g.svg())
_g = Graf(-.8, 7.4, -.8, 7, 18, 15, pay=12)
_g.parca((-.4, 6.4), (6.6, -.6), LACIVERT)
_g.parca((0, 3.5), (2.5, 3.5), TURUNCU); _g.parca((2.5, 0), (2.5, 3.5), TURUNCU); _g.nokta(2.5, 3.5, TURUNCU)
_g.isaret_x(6); _g.isaret_y(6); _g.yazi(3.6, 3.6, 'y = 6 − x', LACIVERT, 11, 'start')
sk_koy(3, 1, 'Köşesi y = 6 − x doğrusunda olan dikdörtgenin alanı en çok kaçtır?', _g.svg())
sk_koy(3, 2, 'Bir kenarı nehir olan dikdörtgen bahçenin üç kenarı 40 m telle çevriliyor. Alan en çok kaç m²’dir?',
       sk_svg(130, 74, '<rect x="4" y="4" width="122" height="14" fill="#bfe0fa"/>', sk_t(65, 15, 'nehir', boy=11),
              sk_l(25, 18, 25, 58, MAVI, 2.5), sk_l(105, 18, 105, 58, MAVI, 2.5), sk_l(25, 58, 105, 58, MAVI, 2.5),
              sk_t(15, 42, 'x'), sk_t(115, 42, 'x')))
_g = sk_g(lambda x: 1.2 * x - 2.4, -.2, 4, -.6, 4.6, -3, 2.8, 24, 17)
_g.nokta(2, 0); _g.yazi(2, 0, '2', LACIVERT, 11, 'end', dx=-3, dy=-6); _g.yazi(3.7, 2, 'f′', MAVI, 13, 'end', dx=-8)
sk_koy(6, 1, 'Grafik f′’ye aittir. f’nin ekstremum apsisi ve türü nedir?', _g.svg())
_g = sk_g(lambda t: .6 * (t - 1) * (t - 4), 0, 5.2, -.6, 6, -1.8, 3, 24, 17)
for t in (1, 4): _g.nokta(t, 0)
_g.yazi(1, 0, '1', LACIVERT, 11, 'start', dx=3, dy=-6); _g.yazi(4, 0, '4', LACIVERT, 11, 'end', dx=-3, dy=-6)
sk_koy(7, 2, 'Şekil hız–zaman grafiğidir. Cisim kaç kez yön değiştirir?',
       _g.svg().replace('>x</text>', '>t</text>').replace('>y</text>', '>v</text>'))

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

KUTULAR = [B1, B2, B3, B4, B5, B6, B7, B8]
T = turev


def tablo(*satirlar):
    return '<table class="tb" style="font-size:13px">' + ''.join('<tr>' + f'<th>{r[0]}</th>' + ''.join(f'<td style="height:26px">{v}</td>' for v in r[1:]) + '</tr>' for r in satirlar) + '</table>'


# 1. adaylar
_f = lambda x: x ** 3 - 3 * x * x
assert [_f(x) for x in (-1, 0, 2, 4)] == [-4, 0, -4, 16]
_g1 = ciz(-2, 5.6, -6, 18, 58, 11, [(_f, -1, 4, MAVI)], noktalar=[(-1, -4, TURUNCU), (0, 0, TURUNCU), (2, -4, TURUNCU), (4, 16, KIRMIZI)],
    x_=(), yazilar=[(-1, -4, '(−1, −4)', TURUNCU, 'end', -4, 14), (0, 0, '(0, 0)', TURUNCU, 'end', -6, -8), (2, -4, '(2, −4)', TURUNCU, 'middle', 0, 19),
                     (4, 16, '(4, 16)', KIRMIZI, 'end', -8, 2)])
M1 = mantik_sayfa(0, B1, not_('f(x) = x³ − 3x², [−1, 4] aralığı: yalnız dört adayı hesapla.') + _g1
    + tablo(('aday x', '−1 (uç)', '0 (f′ = 0)', '2 (f′ = 0)', '4 (uç)'), ('f(x)', '−4', '0', '−4', f'<b style="color:{KIRMIZI}">16</b>'))
    + not_('En büyük 16 (uçta), en küçük −4 (hem uçta hem çukurda).'))
_h = lambda x: x ** 3 - 3 * x * x - 9 * x
assert [_h(x) for x in (-2, -1, 3, 4)] == [-2, 5, -27, -20]
A1 = ayt('önce k’yi bul', 'f(x) = x³ − 3x² − 9x + k’nin [−2, 4] aralığındaki en büyük değeri 7 ise en küçük değeri kaçtır?',
    ('f′ = 3(x + 1)(x − 3) = 0 → x = −1, 3', 'Adaylar: f(−2) = k − 2, f(−1) = k + 5, f(3) = k − 27, f(4) = k − 20',
     'k + 5 = 7 → k = 2; en küçük k − 27 = <b class="cv">−25</b>'))

# 2. kutu yap
_V = lambda x: x * (12 - 2 * x) ** 2
assert [_V(x) for x in (1, 2, 3)] == [100, 128, 108] and yakin(T(_V, 2), 0)
def _kutu3(x):
    a, h = (12 - 2 * x) * 11, x * 16
    ox, oy = 75 - (a + 30) / 2, 120
    on = f'<rect x="{ox}" y="{oy - h}" width="{a}" height="{h}" fill="#e8edff" stroke="#1e3fd8" stroke-width="2"/>'
    ust = f'<path d="M{ox} {oy - h}l30 -22h{a}l-30 22z" fill="#fff" stroke="#1e3fd8" stroke-width="2"/>'
    yan = f'<path d="M{ox + a} {oy}l30 -22v{-h}l-30 22z" fill="#cfd9ff" stroke="#1e3fd8" stroke-width="2"/>'
    return f'<svg class="graf" viewBox="0 0 150 128" width="150" height="128">{on}{ust}{yan}</svg>'
_gV = ciz(-.8, 6.8, -15, 150, 62, 1.05, [(_V, 0, 6, MAVI)], noktalar=[(1, 100, GRI), (2, 128, TURUNCU), (3, 108, GRI)], x_=(1, 2, 3, 6),
    yazilar=[(2, 128, 'en büyük: V(2) = 128', TURUNCU, 'start', 8, -6), (5, 20, 'V(x)', MAVI, 'start', 4, -8)])
M2 = mantik_sayfa(1, B2, not_('12 cm’lik kare kartonun köşelerinden x kenarlı kareler kes, kutu yap: V = x(12 − 2x)².')
    + izgara(3, kart('x = 1: geniş, sığ', _kutu3(1), 'V = 100'), kart('x = 2', _kutu3(2), '<b>V = 128</b>'), kart('x = 3: dar, derin', _kutu3(3), 'V = 108'))
    + _gV + not_('Hacim önce artar, sonra azalır: döndüğü yerde V′ = 0.'))
assert yakin(T(lambda r: 3.14159 * r * r + 54 * 3.14159 / r, 3), 0, 1e-3)
A2 = ayt('en az malzeme', 'Hacmi 27π cm³ olan üstü açık silindir bir kap en az kaç cm² malzemeyle yapılır?',
    (f"πr²h = 27π → h = {kesir(27, 'r²')}", f"A = πr² + 2πrh = πr² + {kesir('54π', 'r')}", f"A′ = 2πr − {kesir('54π', 'r²')} = 0 → r = 3, A = <b class=\"cv\">27π</b>"))

# 3. parabol altındaki dikdörtgen
_p = lambda x: 12 - x * x
assert [2 * x * _p(x) for x in (1, 2, 3)] == [22, 32, 18]
def _dik(x):
    g = Graf(-4, 4.6, -1.5, 13.5, 20, 11, pay=10)
    y = _p(x)
    g.g.insert(0, f'<rect x="{g.X(-x)}" y="{g.Y(y)}" width="{g.X(x) - g.X(-x)}" height="{g.Y(0) - g.Y(y)}" fill="#ffe9d2" stroke="#d96a05" stroke-width="2"/>')
    g.egri(_p, -3.5, 3.5, MAVI, 2.4)
    g.nokta(x, y, TURUNCU)
    g.w += 6
    return g.svg()
M3 = mantik_sayfa(2, B3, not_('y = 12 − x² altındaki dikdörtgen: genişlik 2x, yükseklik 12 − x².')
    + izgara(3, kart('x = 1: dar, uzun', _dik(1), 'alan 22'), kart('x = 2', _dik(2), '<b>alan 32</b>'), kart('x = 3: geniş, kısa', _dik(3), 'alan 18'))
    + formul('A = 2x(12 − x²) ⇒ A′ = 24 − 6x² = 0 ⇒ x = 2').replace('class="formul"', 'class="formul" style="font-size:15px"'))
_q = lambda x: 4 - x * x
_ar = lambda a: (a * a + 4) ** 2 / (4 * a)
assert yakin(T(_ar, 2 / 3 ** .5), 0, 1e-4) and yakin(_ar(2 / 3 ** .5), 32 * 3 ** .5 / 9)
_gt = ciz(-.5, 3.4, -1, 6.6, 40, 21, [(_q, 0, 2, MAVI)], [((0, 5), (2.5, 0), TURUNCU)], [(1, 3, TURUNCU)], x_=(2,), y_=(4,))
A3 = ayt('teğetin kestiği üçgen', 'y = 4 − x²’ye I. bölgede çizilen teğetin eksenlerle oluşturduğu üçgenin alanı en az kaçtır?',
    ('(a, 4 − a²)’de teğet: y = −2ax + a² + 4', f"Alan: A(a) = {kesir('(a² + 4)²', '4a')}",
     f"A′ = 0 → 3a² = 4, a = {kesir(2, kok('3'))}; A = <b class=\"cv\">{kesir('32' + kok('3'), 9)}</b>"), _gt)

# 4. eğim nasıl değişiyor
_k = lambda x: x ** 3 - 3 * x
def _egimli():
    g = Graf(-2.9, 3.1, -3.2, 3.4, 90, 40, pay=14)
    g.egri(_k, -2.02, 0, KIRMIZI, 3); g.egri(_k, 0, 2.02, YESIL, 3)
    for x in (-1.6, -1, 0, 1, 1.6):
        m = T(_k, x)
        d = .35 / max(1, abs(m) * .55)
        g.parca((x - d, _k(x) - m * d), (x + d, _k(x) + m * d), TURUNCU, 3.5)
        g.nokta(x, _k(x), LACIVERT)
        g.yazi(x, _k(x), 'm = ' + f'{m:.1f}'.replace('.0', '').replace('-', '−').replace('.', ','), TURUNCU, 12,
               'middle', dx=(-34 if x == -1.6 else 34 if x == 1.6 else 18 if x == 0 else 0), dy=(-12 if x <= 0 else 20))
    g.yazi(-1.6, -2.5, 'f″ &lt; 0: eğim azalıyor', KIRMIZI, 13); g.yazi(1.6, 2.7, 'f″ &gt; 0: eğim artıyor', YESIL, 13)
    return g.svg()
M4 = mantik_sayfa(3, B4, not_('f(x) = x³ − 3x üzerinde soldan sağa yürü ve teğetin eğimini izle.') + _egimli()
    + tablo(('x', '−1,6', '−1', '0', '1', '1,6'), ('f′ = 3x² − 3', '4,7', '0', '−3', '0', '4,7'), ('f″ = 6x', '−', '−', '0', '+', '+')))
assert [a for a in range(-20, 21) if 36 * a * a - 576 <= 0] == list(range(-4, 5))
A4 = ayt('parametreli çukurluk', 'f(x) = x⁴ + ax³ + 6x² her yerde çukur yukarı (f″ ≥ 0) ise a kaç tam sayı değeri alır?',
    ('f″ = 12x² + 6ax + 12 ≥ 0', 'Δ = 36a² − 576 ≤ 0', '−4 ≤ a ≤ 4 → <b class="cv">9</b> tam sayı'))

# 5. büküm: teğet eğrinin öbür tarafına geçer
_c = lambda x: x ** 3 - 3 * x * x
assert yakin(T(_c, 1), -3) and _c(1) == -2 and -3 * -.5 + 1 == 2.5 and yakin(-3 * 2.2 + 1, -5.6)
_g5 = ciz(-1.8, 4.4, -5.6, 3, 76, 34, [(_c, -.9, 1, KIRMIZI), (_c, 1, 3.2, YESIL)], [((-.5, 2.5), (2.2, -5.6), TURUNCU)],
    [(1, -2, TURUNCU)], x_=(1, 3), yazilar=[(1, -2, 'büküm (1, −2)', TURUNCU, 'start', 10, -6), (-.2, -2.6, 'f″ &lt; 0', KIRMIZI, 'middle', 0, 0),
    (2.4, -1, 'f″ &gt; 0', YESIL, 'middle', 0, 0), (2.2, -5.4, 'teğet: y = −3x + 1', TURUNCU, 'start', 6, 0)])
M5 = mantik_sayfa(4, B5, not_('f(x) = x³ − 3x²: büküm noktasındaki teğet eğriyi keser; bir yanda üstte, öbür yanda altta kalır.') + _g5
    + adimlar('f″ = 6x − 6 = 0 → x = 1 (aday)', 'f″, x = 1’de − → + oluyor: büküm var.', 'Teğet eğimi f′(1) = −3: eğimin en küçük olduğu yer.'))
_u = lambda x: x ** 3 - 3 * x * x + 2 * x + 2
assert yakin(T(_u, 1), -1) and _u(1) == 2 and _u(2) == 2
A5 = ayt('büküm ve teğet birlikte', 'f(x) = x³ + ax² + bx + c’nin büküm noktası x = 1’de; bu noktadaki teğeti y = −x + 3. f(2) kaçtır?',
    ('Büküm: f″(1) = 6 + 2a = 0 → a = −3', 'Eğim: f′(1) = 3 − 6 + b = −1 → b = 2', 'f(1) = 2 → c = 2; f(2) = 8 − 12 + 4 + 2 = <b class="cv">2</b>'))

# 6. alt alta üç grafik
_F = lambda x: x ** 3 / 3 - x * x
_F1 = lambda x: x * x - 2 * x
_F2 = lambda x: 2 * x - 2
def _alt(f, a, b, y0, y1, by, ad, renk, isaret):
    g = Graf(-1.7, 3.9, y0, y1, 72, by, pay=14)
    for x in (0, 1, 2):
        g.cizgi_px(g.X(x), g.Y(y0), g.X(x), g.Y(y1), GRI, 1, True)
    g.egri(f, a, b, renk, 2.6)
    for x in isaret:
        g.nokta(x, f(x), TURUNCU)
    g.isaret_x(1); g.isaret_x(2)
    g.yazi(b, f(b), ad, renk, 14, 'start', dx=7)
    return g.svg().replace('>y</text>', f'>{ad}</text>')
_ut = ('<table class="tb" style="font-size:13px"><tr style="height:24px"><th>İşaret</th><td>f′ &gt; 0</td><td>f′ &lt; 0</td><td>f″ &gt; 0</td><td>f″ &lt; 0</td></tr>'
       '<tr><th>Anlamı</th><td>f artan</td><td>f azalan</td><td>f′ artan, f ∪</td><td>f′ azalan, f ∩</td></tr></table>')
M6 = mantik_sayfa(5, B6, not_('f: kübik, f′: parabol, f″: doğru. Kesik çizgileri yukarıdan aşağı takip et: x = 0, 1, 2.')
    + '<div>' + _alt(_F, -1, 3.2, -2.2, 1.6, 36, 'f', MAVI, (0, 1, 2)) + _alt(_F1, -.9, 3, -1.6, 3.6, 27, 'f′', YESIL, (0, 1, 2))
    + _alt(_F2, -.8, 2.9, -4, 4.2, 17, 'f″', KIRMIZI, (1,)) + '</div>'
    + tablo(('x', '0', '1', '2'), ('yukarıda', 'f′ = 0, + → −', 'f″ = 0, − → +', 'f′ = 0, − → +'), ('f’de', 'yerel maks.', 'büküm', 'yerel min.')), ust=_ut)
_fp = lambda x: -x * x + 4 * x
_fa = lambda x: -x ** 3 / 3 + 2 * x * x + 1
assert yakin(T(_fa, 1.7), _fp(1.7)) and _fa(0) == 1 and _fp(2) == 4
_g6 = ciz(-1.2, 5.4, -2.4, 5.4, 30, 17, [(_fp, -.4, 4.4, MAVI)], noktalar=[(2, 4, TURUNCU)], x_=(2, 4), y_=(4,), yazilar=[(4.4, -1.8, 'f′', MAVI, 'start', 4, 0)])
A6 = ayt('parabolden f’ye', 'Parabol f′’ye aittir, tepesi (2, 4) ve f(0) = 1. f’nin büküm teğetinin eğimi ile yerel minimum değerinin toplamı kaçtır?',
    ('f′ = −x² + 4x → f = −x³/3 + 2x² + 1', 'Büküm f′’nün tepesinde (x = 2): eğim 4', 'f′, x = 0’da − → +: yerel min f(0) = 1. Toplam <b class="cv">5</b>'), _g6)

# 7. konum grafiği
_s = lambda t: t ** 3 - 9 * t * t + 15 * t
assert _s(1) == 7 and _s(5) == -25 and _s(6) == -18
_g7 = ciz(-.6, 7.2, -30, 14, 62, 4.6, [(_s, 0, 1, MAVI), (_s, 1, 5, KIRMIZI), (_s, 5, 6, MAVI)], noktalar=[(1, 7, TURUNCU), (5, -25, TURUNCU)], x_=(1, 5),
    yazilar=[(1, 7, 's(1) = 7: döndü', TURUNCU, 'start', 6, -6), (5, -25, 's(5) = −25: döndü', TURUNCU, 'middle', 0, 19), (3.2, -6, 'geri (v &lt; 0)', KIRMIZI, 'start', 6, -6)])
M7 = mantik_sayfa(6, B7, not_('Örnek: s(t) = t³ − 9t² + 15t. Grafik inerken cisim geri gidiyor.') + _g7.replace('>x</text>', '>t</text>').replace('>y</text>', '>s</text>'))
assert max(30 * t - 5 * t * t for t in range(7)) == 45
A7 = ayt('yükseklikten ilk hıza', 'Yerden v₀ hızıyla atılan topun yüksekliği h(t) = v₀t − 5t² (m). Top en çok 45 m yükseliyorsa yere hangi hızla çarpar?',
    (f"Tepede h′ = v₀ − 10t = 0 → t = {kesir('v₀', 10)}", f"h = {kesir('v₀²', 20)} = 45 → v₀ = 30", 'Yere iniş t = 6: h′(6) = 30 − 60 = <b class="cv">−30 m/s</b>'))

# 8. birim maliyet
_bm = lambda x: x + 100 / x
assert [_bm(x) for x in (5, 10, 20)] == [25, 20, 25]
_g8 = ciz(-3, 30, -5, 48, 14, 4.6, [(_bm, 2.4, 27, MAVI)], noktalar=[(5, 25, GRI), (10, 20, TURUNCU), (20, 25, GRI)], x_=(5, 10, 20), y_=(20,),
    yazilar=[(10, 20, 'en ucuz üretim', TURUNCU, 'middle', 0, 20), (23, 32, 'C(x)/x', MAVI, 'middle', 0, 0)])
M8 = mantik_sayfa(7, B8, not_('C(x) = x² + 100: birim maliyet C(x)/x = x + 100/x. Az üretince de çok üretince de pahalı.') + _g8
    + tablo(('ürün sayısı', '5', '10', '20'), ('birim maliyet', '25', '<b>20</b>', '25')))
_kr = lambda x: x * (120 - 2 * x) - (x * x + 30 * x + 100)
assert max(range(61), key=_kr) == 15 and _kr(15) == 575
A8 = ayt('fiyat adede bağlı', 'x ürünün tanesi (120 − 2x) TL’den satılıyor, toplam maliyet x² + 30x + 100 TL. En büyük kâr kaç TL’dir?',
    ('Kâr = x(120 − 2x) − (x² + 30x + 100)', 'K = −3x² + 90x − 100, K′ = −6x + 90 = 0 → x = 15', 'K(15) = <b class="cv">575 TL</b>'))

MANTIK = [M1, M2, M3, M4, M5, M6, M7, M8]
AYT_ = [A1, A2, A3, A4, A5, A6, A7, A8]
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
# ikinci türev, çukurluk ve büküm programda yok: çıkarıldı
def _ornek2(b, no, ad, kural, o1, o2):
    return (no, ad, kural, b[3], o1, o2, b[6])


_b6 = (B6[0], 'f ve f′ İlişkisi', 'f′ işaret değiştirirse f’de ekstremum olur.', B6[3],
       ornek(1, 'f′(x) = x² − 6x ise f’nin azalan olduğu aralıkta kaç x tam sayısı vardır?', ['x² − 6x &lt; 0: 0 &lt; x &lt; 6', '1, 2, 3, 4, 5'], '5'), B6[5], B6[6])
_b8 = (B8[0], 'Ekonomi Problemleri', 'Kâr = gelir − maliyet; en büyük ya da en küçük değer için türevi sıfırla.', B8[3],
       ornek(1, 'x ürünün toplam maliyeti x² + 10x + 400 TL’dir. Birim maliyet en az kaç TL olur?', [f"C(x)/x = x + 10 + {kesir(400, 'x')}", f"1 − {kesir(400, 'x²')} = 0, x = 20"], '50 TL'), B8[5], B8[6])
assert 20 + 10 + 400 / 20 == 50
_sec = [(B1, 0), (B2, 1), (B3, 2), (_b6, 5), (B7, 6), (_b8, 7)]
_ek = [EK[i] for _, i in _sec]
_ek[3] = ('f′, f’nin eğimini verir: artı ise f artar, eksi ise azalır.', _ek[3][1],
          [_ek[3][2][0], ('f′(x) = x² − 4x ise f’nin yerel maksimum apsisi kaçtır?', '0'), ('f′(x) = x² − 6x + 5 ise f’nin azalan olduğu aralıkta kaç tam sayı vardır?', '3')])
_ek[5] = ('Kârı tek değişkenli fonksiyon yazınca en büyük değeri türevin sıfır olduğu yerde aranır.', _ek[5][1],
          [('x ürünün geliri 80x − x² TL’dir. Gelir en çok kaç TL olur?', '1600 TL')] + list(_ek[5][2][1:]))
_f = lambda x: -x ** 3 / 3 + 2 * x * x + 1
assert yakin(_f(0) + _f(4), 38 / 3)
_a6 = ayt('f′’den f’ye', 'f′(x) = −x² + 4x ve f(0) = 1 ise f’nin yerel minimum ve yerel maksimum değerlerinin toplamı kaçtır?',
          (f"f(x) = −{kesir('x³', 3)} + 2x² + 1", 'f′ = 0: x = 0 (min), x = 4 (maks)', f"f(0) + f(4) = 1 + {kesir(35, 3)} = <b class=\"cv\">{kesir(38, 3)}</b>"))
AYT_ = [AYT_[0], AYT_[1], AYT_[2], _a6, AYT_[6], AYT_[7]]
EK = _ek
KUTULAR = [(k + 1,) + tuple(b[1:]) for k, (b, _) in enumerate(_sec)]
_svg = _re.findall(r'<svg.*?</svg>', B6[3], flags=_re.S)
_U = [B1[3], formul('1. Değişken seç: x ve aralığı', '2. Fonksiyon kur: tek değişken', '3. Türevi sıfırla: f′(x) = 0', '4. Kontrol et: işaret tablosu, uçlar'), B3[3],
      '<div style="display:flex;gap:16px;align-items:center;text-align:center;font-weight:700">' + ''.join(f'<div>{_re.sub(chr(60) + r"text[^>]*>büküm</text>", "", s)}<div>{t}</div></div>' for s, t in ((_svg[0], 'f'), (_svg[1], 'f′'))) + '</div>',
      formul('v(t) = s′(t)', 'a(t) = v′(t)', 'Toplam yol = |s(t₁) − s(0)| + |s(t₂) − s(t₁)| + |s(b) − s(t₂)|'),
      formul('Gelir = birim fiyat · adet', 'Kâr = gelir − maliyet', f"Birim maliyet = {kesir('C(x)', 'x')}")]
_P = [
    tahta('f(x) = x³ − 3x, [0, 3]', ('f′(x) = 3x² − 3 = 0, x = 1', 'aday'), ('f(0) = 0, f(3) = 18', 'uçlar'), ('f(1) = −2', ''), ('en büyük 18, en küçük −2', 'karşılaştır')),
    tahta('Çevresi 20 olan dikdörtgenin en büyük alanı', ('kenarlar x ve 10 − x', 'değişken'), ('A(x) = 10x − x²', 'fonksiyon'), ('A′(x) = 10 − 2x = 0', 'x = 5'), ('A = 25', 'en büyük')),
    tahta('12 cm’lik kare kartondan üstü açık kutu', ('V(x) = x(12 − 2x)²', 'x: kesilen kare'), ('V′(x) = (12 − 2x)(12 − 6x) = 0', ''), ('x = 2', '0 &lt; x &lt; 6'), ('V = 2 · 8² = 128 cm³', 'en büyük')),
    tahta('f(x) = x³ − 3x²', ('f′(x) = 3x² − 6x = 0', 'x = 0, x = 2'), ('x = 0: f′ + → −', 'yerel maks. f = 0'), ('x = 2: f′ − → +', 'yerel min. f = −4')),
    tahta('s(t) = t³ − 6t² + 9t', ('v(t) = 3t² − 12t + 9', 'hız'), ('v = 0: t = 1, t = 3', 'yön değiştirir'), ('a(t) = 6t − 12', 'ivme'), ('s(1) = 4, s(3) = 0', 'konumlar')),
    tahta('Tanesi (50 − x) TL, maliyet 10x + 100 TL', ('K(x) = x(50 − x) − 10x − 100', 'kâr'), ('K(x) = −x² + 40x − 100', ''), ('K′(x) = 40 − 2x = 0', 'x = 20'), ('K(20) = 300 TL', 'en büyük kâr')),
]
MANTIK = [tsayfa(i + 1, KUTULAR[i], EK[i][0], _P[i], _U[i]) for i in range(6)]

SAYFALAR = []
for i in range(6):
    SAYFALAR += [MANTIK[i], soru_sayfa(i, KUTULAR[i], AYT_[i])]
yaz(D, PID, 'Türev 3', 'Türev 3 – Konu Özeti',
    ['En büyük–en küçük', 'Optimizasyon', 'Geometri', 'f–f′ ilişkisi', 'Hareket', 'Ekonomi'],
    '', 'TÜREV 3', [[s] for s in SAYFALAR])
