"""TYT Fonksiyonlar 1 konu özeti (mavi tema, 10 kutu, 5 sayfa). Kullanım: python3 uret.py  ->  konu-ozeti.html"""
import os, sys
from fractions import Fraction as F
from itertools import product
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.dont_write_bytecode = True
import ayt_ozet
from ayt_ozet import *

PID = 'tyt-fonksiyonlar-1-konu-ozeti'
ayt_ozet.CSS += '''.formul{font-size:16px;line-height:22px;padding:4px 14px}'''


def txt(x, y, m, renk=LACIVERT, boy=14, hiza='middle'):
    return (f'<text x="{x}" y="{y}" text-anchor="{hiza}" font-family="DejaVu Sans" font-size="{boy}" '
            f'font-weight="700" fill="{renk}">{m}</text>')


def cz(a, b, c, d, renk='#222', k=1.4, kesik=False):
    ek = ' stroke-dasharray="5 4"' if kesik else ''
    return f'<line x1="{a}" y1="{b}" x2="{c}" y2="{d}" stroke="{renk}" stroke-width="{k}"{ek}/>'


def ok(a, b, c, d, renk=MAVI, k=1.8):
    dx, dy = c - a, d - b
    u = (dx * dx + dy * dy) ** .5
    ux, uy = dx / u, dy / u
    p, q = c - 9 * ux, d - 9 * uy
    return (cz(a, b, p, q, renk, k) +
            f'<path d="M{c:.1f} {d:.1f}L{p-4.5*uy:.1f} {q+4.5*ux:.1f}L{p+4.5*uy:.1f} {q-4.5*ux:.1f}z" fill="{renk}"/>')


def svg(w, h, g):
    return f'<svg class="graf" viewBox="0 0 {w} {h}" width="{w}" height="{h}">' + ''.join(g) + '</svg>'


def esle(sol, sag, oklar, baslik=('A', 'B'), w=190, aralik=22, vurgu=()):
    """Eşleme şeması: sol ve sağ elemanlar, oklar (i, j)."""
    n = max(len(sol), len(sag))
    h = 30 + n * aralik + 14
    cy = 26 + n * aralik / 2
    x1, x2 = 42, w - 42
    g = [f'<ellipse cx="{x1}" cy="{cy}" rx="34" ry="{n*aralik/2+10}" fill="#eef1ff" stroke="{MAVI}" stroke-width="1.6"/>',
         f'<ellipse cx="{x2}" cy="{cy}" rx="34" ry="{n*aralik/2+10}" fill="#fff6ec" stroke="{TURUNCU}" stroke-width="1.6"/>',
         txt(x1, 12, baslik[0], MAVI), txt(x2, 12, baslik[1], TURUNCU)]
    Y = lambda L, i: cy + (i - (len(L) - 1) / 2) * aralik
    for L, x in ((sol, x1), (sag, x2)):
        for i, e in enumerate(L):
            g.append(txt(x, Y(L, i) + 5, e, '#222' if not (L is sag and i in vurgu) else GRI, 14))
    for i, j in oklar:
        g.append(ok(x1 + 14, Y(sol, i), x2 - 14, Y(sag, j)))
    return svg(w, h, g)


# ===== 1. Fonksiyon kavramı =====
a = ['1', '2', '3']
S1 = yanyana((esle(a, ['a', 'b', 'c'], [(0, 0), (1, 0), (2, 2)]), f'{VAR} Fonksiyon'),
             (esle(a, ['a', 'b', 'c'], [(0, 0), (0, 1), (1, 1), (2, 2)]), f'{YOK} 1’den iki ok çıkıyor'),
             (esle(a, ['a', 'b', 'c'], [(0, 0), (1, 1)]), f'{YOK} 3 açıkta kaldı'))
A, B = [-2, 0, 2], [0, 1, 2]
assert [x for x in A if x * x not in B] == [-2, 2]
uygun = [x for x in (1, 2, 3, 4) if all(len({y for p, y in {(1, 5), (2, 7), (3, 5), (x, 9)} if p == q}) == 1 for q in (1, 2, 3, 4))]
assert uygun == [4]
B1 = kutu(1, 'Fonksiyon Kavramı', 'f: A → B fonksiyonunda A’nın her elemanı B’de tam bir elemanla eşlenir.', S1,
    ornek(1, 'A = {−2, 0, 2}, B = {0, 1, 2} için f(x) = x² kuralı A’dan B’ye fonksiyon mudur?',
          ['f(−2) = f(2) = 4 ve 4 ∉ B', '−2 ile 2’nin B’de görüntüsü yok.'], 'Fonksiyon değil'),
    ornek(2, '{(1, 5), (2, 7), (3, 5), (k, 9)} bir fonksiyon ve k ∈ {1, 2, 3, 4} ise k kaçtır?',
          ['1, 2, 3’ün görüntüsü zaten var.', 'İkinci bir görüntü alamazlar.'], 'k = 4'),
    hata('İki eleman aynı görüntüye gidiyor.', 'Fonksiyon olamaz', 'Fonksiyon olabilir'))

# ===== 2. Düşey doğru testi =====
def g2():
    return Graf(-2.6, 2.8, -2.4, 2.8, 21)


def dusey(g, x, ys):
    g.parca((x, -2.3), (x, 2.5), KIRMIZI, 1.5, True)
    for y in ys:
        g.nokta(x, y, KIRMIZI)


g = g2(); p = lambda x: x * x / 2 - 1
g.egri(p, -2.5, 2.5); dusey(g, 1.5, [p(1.5)]); Ga = g.svg()
g = g2(); r = 1.9
g.g.append(f'<circle cx="{g.X(0)}" cy="{g.Y(0)}" r="{r*21}" fill="none" stroke="{MAVI}" stroke-width="2.4"/>')
ye = (r * r - 1) ** .5; dusey(g, 1, [ye, -ye]); Gb = g.svg()
g = g2(); g.egri(lambda x: x ** 3 / 8 + .3, -2.5, 2.5); dusey(g, -1.5, [(-1.5) ** 3 / 8 + .3]); Gc = g.svg()
assert [y for y in range(-9, 10) if abs(y) == 3] == [-3, 3]
A5 = range(6)
assert all(len([y for y in A5 if x + y == 5]) == 1 for x in A5)
B2 = kutu(2, 'Düşey Doğru Testi', 'Tanım kümesindeki her x’te çizilen düşey doğru grafiği tam bir noktada kesmelidir.',
    yanyana((Ga, f'{VAR} Tek nokta'), (Gb, f'{YOK} İki nokta'), (Gc, f'{VAR} Tek nokta')),
    ornek(1, 'x = |y| bağıntısında y, x’in bir fonksiyonu mudur?',
          ['x = 3 için |y| = 3', 'y = 3 veya y = −3'], 'Fonksiyon değil'),
    ornek(2, 'A = {0, 1, 2, 3, 4, 5} ise x + y = 5 (x, y ∈ A) bağıntısı A’dan A’ya fonksiyon mu?',
          ['Her x ∈ A için y = 5 − x', 'Bu y tektir ve A’dadır.'], 'Fonksiyondur'),
    hata('Yatay doğru grafiği iki noktada kesiyor.', 'Fonksiyon değil', 'Teste yalnız düşey doğru girer'))

# ===== 3. Tanım, değer, görüntü =====
S3a = esle(['p', 'r', 's'], ['1', '2', '3', '4'], [(0, 0), (1, 2), (2, 2)], w=220, aralik=38, vurgu=(1, 3))
g = Graf(-.8, 6.2, -.8, 5.2, 40, 32)
q = lambda x: x / 2 + 1.5
g.egri(q, 1, 5)
for x, ad in ((1, 'm'), (5, 'n')):
    g.kilavuz(x, q(x)); g.cizgi_px(g.X(0), g.Y(q(x)), g.X(x), g.Y(q(x)), GRI, 1, True)
    g.isaret_x(x, ad); g.nokta(x, q(x))
g.parca((1, 0), (5, 0), MAVI, 6); g.parca((0, q(1)), (0, q(5)), TURUNCU, 6)
g.isaret_y(q(1), 'c'); g.isaret_y(q(5), 'd')
g.yazi(3, 0, 'tanım', MAVI, 12, dy=19); g.yazi(0, 3, 'görüntü', TURUNCU, 12, 'start', dx=8, dy=19)
S3 = (yanyana((S3a, 'f(A) = {1, 3}, B = {1, 2, 3, 4}'), (g.svg(), 'x ekseni: tanım, y ekseni: görüntü'))
      + formul('f(A) = { f(x) | x ∈ A } ⊂ B'))
assert sorted({abs(x) + 2 for x in (-3, -1, 1, 3)}) == [3, 5]
h = lambda x: 2 * x + 1
assert (h(-1), h(4)) == (-1, 9)
B3 = kutu(3, 'Tanım ve Görüntü Kümesi', 'A tanım, B değer kümesidir; okların ulaştığı elemanlar görüntü kümesidir.', S3,
    ornek(1, 'A = {−3, −1, 1, 3} ve f(x) = |x| + 2 ise f(A) kümesini yaz.',
          ['f(∓3) = 5, f(∓1) = 3', 'Tekrar eden eleman bir kez yazılır.'], '{3, 5}'),
    ornek(2, 'f: [−1, 4) → ℝ, f(x) = 2x + 1 fonksiyonunun görüntü kümesi nedir?',
          ['Artan doğru: f(−1) = −1, f(4) = 9', '4 dâhil değil, 9 da dâhil değil.'], '[−1, 9)'),
    hata('Görüntü kümesi neresi?', 'Her zaman B’nin tamamı', 'Yalnız oku gelen elemanlar'))

# ===== 4. En geniş tanım kümesi =====
g = [cz(14, 62, 620, 62), f'<path d="M628 62l-10-4.5v9z" fill="#222"/>', cz(14, 62, 190, 62, MAVI, 6),
     cz(190, 62, 430, 62, MAVI, 6), cz(430, 62, 612, 62, MAVI, 6)]
for x, ad in ((190, 'a'), (430, 'b')):
    g.append(f'<circle cx="{x}" cy="62" r="9" fill="#fff" stroke="{KIRMIZI}" stroke-width="3"/>')
    g.append(txt(x, 92, ad, '#222', 17)); g.append(txt(x, 34, 'payda = 0', KIRMIZI, 14))
S4 = (svg(640, 104, g)
      + formul(f"<span>f(x) = {kesir('g(x)', '(x − a)(x − b)')}</span>", '<span>g polinom ise tanım kümesi: ℝ − {a, b}</span>'))


def tanimsiz(f):
    s = []
    for i in range(-100, 101):
        try:
            f(F(i, 2))
        except ZeroDivisionError:
            s.append(F(i, 2))
    return s


assert tanimsiz(lambda x: 1 / (x - 2) + x / (x + 5)) == [-5, 2]
assert [m for m in range(-50, 51) if tanimsiz(lambda x: (x + 2) / (x * x - 6 * x + m)) == [3]] == [9]
B4 = kutu(4, 'En Geniş Tanım Kümesi', 'Polinom her gerçek sayıda tanımlıdır; kesirde paydayı sıfır yapanlar atılır.', S4,
    ornek(1, f"f(x) = {kesir(1, 'x − 2')} + {kesir('x', 'x + 5')} fonksiyonunun en geniş tanım kümesi nedir?",
          ['x − 2 ≠ 0 ve x + 5 ≠ 0', 'x ≠ 2 ve x ≠ −5'], 'ℝ − {−5, 2}'),
    ornek(2, f"f(x) = {kesir('x + 2', 'x² − 6x + m')} fonksiyonunun en geniş tanım kümesi ℝ − {{3}} ise m kaçtır?",
          ['Paydanın tek kökü 3 olmalı:', '(x − 3)² = x² − 6x + 9'], 'm = 9'),
    hata(f"f(x) = {kesir('x − 1', 'x − 6')}", 'ℝ − {1, 6}', 'ℝ − {6}'))

# ===== 5. Fonksiyon değeri =====
g = [f'<rect x="200" y="16" width="240" height="96" rx="16" fill="#eef1ff" stroke="{MAVI}" stroke-width="2.2"/>',
     txt(320, 58, 'f(x) = 3x − 2', LACIVERT, 20), txt(320, 90, '3 · 4 − 2', MAVI, 17),
     ok(92, 64, 196, 64), ok(444, 64, 548, 64),
     txt(56, 72, '4', TURUNCU, 26), txt(584, 72, '10', TURUNCU, 26),
     txt(140, 50, 'girdi', GRI, 14), txt(496, 50, 'çıktı', GRI, 14)]
assert 3 * 4 - 2 == 10
S5 = svg(640, 126, g) + formul('x yerine ne gelirse sağda da o yazılır', 'f(ax + b) verilmişse: ax + b = t de')
f5 = lambda x: x * x + 2 * x
assert all(f5(x) - f5(x - 1) == 2 * x + 1 for x in range(-20, 21))
r5 = {1: 3}
for n_ in (1, 2, 3):
    r5[n_ + 1] = r5[n_] + 2 * n_
assert r5[4] == 15
B5 = kutu(5, 'Fonksiyon Değeri', 'f(k) değerini bulmak için kuraldaki her x’in yerine parantez içinde k yaz.', S5,
    ornek(1, 'f(x) = x² + 2x ise f(x) − f(x − 1) ifadesinin eşiti nedir?',
          ['f(x − 1) = (x − 1)² + 2(x − 1) = x² − 1', 'x² + 2x − (x² − 1)'], '2x + 1'),
    ornek(2, 'Her x için f(x + 1) = f(x) + 2x ve f(1) = 3 ise f(4) kaçtır?',
          ['x = 1, 2, 3 yaz: f(2) = 5, f(3) = 9', 'f(4) = f(3) + 6'], '15'),
    hata('f(x) = x² ise f(−3)', '−3² = −9', '(−3)² = 9'))

# ===== 6. Fonksiyon sayısı =====
g = [txt(28, 126, 'f', LACIVERT, 18), txt(160, 16, 'f(a)', MAVI, 15), txt(390, 16, 'f(b)', TURUNCU, 15),
     txt(566, 16, 'fonksiyon', GRI, 13)]
for i in range(3):
    y = 60 + i * 66
    g += [cz(38, 122, 142, y, MAVI, 1.8), f'<circle cx="160" cy="{y}" r="13" fill="#eef1ff" stroke="{MAVI}" stroke-width="1.8"/>',
          txt(160, y + 5, i + 1)]
    for j in range(3):
        z = y + (j - 1) * 21
        g += [cz(175, y, 374, z, TURUNCU, 1.3), txt(390, z + 5, j + 1, '#222', 13),
              txt(566, z + 5, f'{3*i+j+1}.', GRI, 12)]
assert len(list(product((1, 2, 3), repeat=2))) == 9
S6 = (svg(640, 222, g)
      + formul('<span>A = {a, b}, B = {1, 2, 3}: 3 · 3 = 9</span>', '<span>Fonksiyon sayısı = s(B)<sup>s(A)</sup></span>'))
assert sum(1 for f in product(range(4), repeat=2) if f[0] + f[1] == 3) == 4
assert sum(1 for f in product(range(1, 6), repeat=3) if f[0] % 2 == 0) == 50
B6 = kutu(6, 'Fonksiyon Sayısı', 'A’nın her elemanı, B’den görüntüsünü ötekilerden bağımsız seçer.', S6,
    ornek(1, 'A = {1, 2}, B = {0, 1, 2, 3} olsun. f(1) + f(2) = 3 koşulunu sağlayan kaç f: A → B vardır?',
          ['(f(1), f(2)): (0, 3), (1, 2),', '(2, 1), (3, 0)'], '4'),
    ornek(2, 'A = {1, 2, 3}, B = {1, 2, 3, 4, 5} olsun. f(1) çift sayı olan kaç f: A → B vardır?',
          ['f(1) için 2 seçim (2 veya 4)', '2 · 5 · 5'], '50'),
    hata('s(A) = 2, s(B) = 5', '2⁵ = 32', '5² = 25'))

# ===== 7. Doğrusal fonksiyon =====
g = Graf(-2.4, 6.2, -1.4, 5.6, 42, 21)
d = lambda x: x / 2 + 2
g.egri(d, -2.2, 6)
g.parca((2, d(2)), (4, d(2)), TURUNCU, 2.2, True); g.parca((4, d(2)), (4, d(4)), TURUNCU, 2.2, True)
g.nokta(2, d(2)); g.nokta(4, d(4)); g.nokta(0, 2, TURUNCU)
g.yazi(3, 3, 'Δx = 2', TURUNCU, 13, dy=18); g.yazi(4, 3.5, 'Δy = 1', TURUNCU, 13, 'start', dx=8, dy=5)
g.isaret_x(2); g.isaret_x(4)
for y in (3, 4):
    g.isaret_y(y)
g.yazi(0, 2, '2', '#222', 12, 'start', dx=8, dy=15)
g.yazi(5.4, d(5.4), 'f', MAVI, 16, dy=-12, egik=True)
assert F(d(4) - d(2)) / 2 == F(1, 2) and d(0) == 2
S7 = yandan(('f(x) = ax + b', f"<span>a = {kesir('Δy', 'Δx')} = {kesir(1, 2)}</span>", 'b = f(0) = 2'), g.svg())
f7 = lambda x: 4 * x - 1
assert all(f7(x + 3) - f7(x) == 12 for x in range(-9, 9)) and f7(0) == -1 and f7(5) == 19
assert [(m, n) for m in range(-20, 21) for n in range(-20, 21)
        if all(m * x + n + m * (x + 1) + n == 6 * x - 1 for x in range(3))] == [(3, -2)]
B7 = kutu(7, 'Doğrusal Fonksiyon', 'a ≠ 0 iken f(x) = ax + b grafiği eğik doğrudur; x 1 artınca f(x), a kadar değişir.', S7,
    ornek(1, 'f doğrusal, f(0) = −1 ve her x için f(x + 3) − f(x) = 12 ise f(5) kaçtır?',
          ['3a = 12, a = 4; b = −1', 'f(5) = 4 · 5 − 1'], '19'),
    ornek(2, 'f doğrusal ve f(x) + f(x + 1) = 6x − 1 ise f(x) nedir?',
          ['2ax + a + 2b = 6x − 1', 'a = 3, b = −2'], 'f(x) = 3x − 2'),
    hata('(1, 2) ve (3, 8) noktaları için eğim', f"a = {kesir(2, 6)}", f"a = {kesir(6, 2)} = 3"))

# ===== 8. Sabit ve birim =====
def g8():
    g = Graf(-3.2, 3.4, -3.2, 3.4, 27)
    return g


g = g8(); g.egri(lambda x: 2, -3, 3); g.yazi(0, 2, 'c', '#222', 13, 'end', dx=-8, dy=-6); g.yazi(2.2, 2, 'f(x) = c', MAVI, 13, dy=-10); Gs = g.svg()
g = g8(); g.egri(lambda x: x, -3, 3)
g.kilavuz(2, 2); g.cizgi_px(g.X(0), g.Y(2), g.X(2), g.Y(2), GRI, 1, True)
g.isaret_x(2, 'k'); g.isaret_y(2, 'k'); g.nokta(2, 2); g.yazi(0, -1.6, 'f(x) = x', MAVI, 13, 'start', dx=10); Gi = g.svg()
S8 = (yanyana((Gs, 'Sabit: her x’in görüntüsü c'), (Gi, 'Birim: her x kendisine gider'))
      + formul('Sabit: f(x) = c', 'Birim: f(x) = x'))
assert [a_ for a_ in range(-20, 21) if len({F(a_ * x + 6, x + 2) for x in range(0, 9)}) == 1] == [3]
assert [k for k in range(-50, 51) if 3 * k - 4 == k + 6] == [5]
B8 = kutu(8, 'Sabit ve Birim Fonksiyon', 'Sabit fonksiyonda çıktı hiç değişmez; birim fonksiyonda çıktı girdinin aynısıdır.', S8,
    ornek(1, f"x ≠ −2 için f(x) = {kesir('ax + 6', 'x + 2')} sabit fonksiyon ise a kaçtır?",
          [f"Oranlar eşit: {kesir('a', 1)} = {kesir(6, 2)}", 'f(x) her x için 3 olur.'], 'a = 3'),
    ornek(2, 'f birim fonksiyon ve f(3k − 4) = k + 6 ise k kaçtır?',
          ['f(3k − 4) = 3k − 4', '3k − 4 = k + 6'], 'k = 5'),
    hata('f sabit fonksiyon ve f(2) = 4 ise f(8)', '4 · 4 = 16', '4'))

# ===== 9. Parçalı fonksiyon =====
g = Graf(-3.4, 4.6, -2.4, 4.4, 40, 27)
u = lambda x: -x - 1
g.egri(u, -3.3, 1)
g.egri(lambda x: x, 1, 4.2, TURUNCU)
g.nokta(1, -2, MAVI, True); g.nokta(1, 1, TURUNCU)
g.cizgi_px(g.X(1), g.Y(-2), g.X(1), g.Y(1), GRI, 1, True)
g.isaret_x(1, ust=False); g.isaret_y(1); g.isaret_y(-2)
g.yazi(-2.2, u(-2.2), '−x − 1', MAVI, 13, 'start', dx=8, dy=-6); g.yazi(3, 3, 'x', TURUNCU, 14, 'end', dx=-9, dy=-4)
S9 = yandan((f"<span>f(x) = {parcali(('−x − 1', 'x &lt; 1'), ('x', 'x ≥ 1'))}</span>", 'f(1) = 1',
             '● dâhil, ○ hariç'), g.svg())
f9 = lambda x: x * x - 1 if x < 0 else 3 * x + 2
assert [x for x in range(-30, 31) if f9(x) == 8] == [-3, 2]
assert all(f9(F(i, 6)) != 8 or F(i, 6) in (-3, 2) for i in range(-200, 200))
assert [a_ for a_ in range(-30, 31) if (1 + a_) + 2 * 4 == 14] == [5]
assert not [x for x in (F(i, 2) for i in range(-60, 2)) if x < 1 and x - 5 == -2]
B9 = kutu(9, 'Parçalı Fonksiyon', 'Önce x’in hangi aralıkta olduğuna bak, sonra yalnız o aralığın kuralını uygula.', S9,
    ornek(1, f"f(x) = {parcali(('x² − 1', 'x &lt; 0'), ('3x + 2', 'x ≥ 0'))} ise f(x) = 8 yapan x değerleri nelerdir?",
          ['x &lt; 0: x² = 9, x = −3', 'x ≥ 0: 3x = 6, x = 2'], '−3 ve 2'),
    ornek(2, f"f(x) = {parcali(('x + a', 'x &lt; 3'), ('2x', 'x ≥ 3'))} ve f(1) + f(4) = 14 ise a kaçtır?",
          ['(1 + a) + 8 = 14'], 'a = 5'),
    hata('f(x) = x − 5 (x &lt; 1) için f(x) = −2', 'x = 3 çözümdür', '3 &lt; 1 değil, alınmaz'))

# ===== 10. Grafik okuma =====
P = [(-4, -2), (-2, 2), (1, 2), (5, -2)]


def pl(x):
    for (x1, y1), (x2, y2) in zip(P, P[1:]):
        if x1 <= x <= x2:
            return y1 + F(y2 - y1, x2 - x1) * (x - x1)
    raise ValueError


g = Graf(-4.8, 5.8, -2.8, 3, 46, 34)
for x in (-4, -3, -2, -1, 1, 2, 3, 4, 5):
    g.cizgi_px(g.X(x), g.Y(-2), g.X(x), g.Y(2), '#dfe3f3', 1)
for y in (-2, -1, 1, 2):
    g.cizgi_px(g.X(-4), g.Y(y), g.X(5), g.Y(y), '#dfe3f3', 1)
for p_, q_ in zip(P, P[1:]):
    g.parca(p_, q_)
for x in (-4, -2, -1, 1, 2, 4, 5):
    g.isaret_x(x, ust=x in (-4, 5))
for x, dx in ((-3, 11), (3, -9)):
    g.cizgi_px(g.X(x), g.Y(0) - 3.5, g.X(x), g.Y(0) + 3.5, '#222', 1.2)
    g.yazi(x, 0, str(x).replace('-', '−'), '#222', 12, dx=dx, dy=16)
for x, y in ((-4, -2), (-2, 2), (1, 2), (5, -2)):
    g.kilavuz(x, y); g.nokta(x, y)
g.cizgi_px(g.X(-4), g.Y(-2), g.X(5), g.Y(-2), GRI, 1, True)
g.cizgi_px(g.X(-2), g.Y(2), g.X(0), g.Y(2), GRI, 1, True)
for y in (2, -2):
    g.cizgi_px(g.X(0) - 3.5, g.Y(y), g.X(0) + 3.5, g.Y(y), '#222', 1.2)
    g.yazi(0, y, str(y).replace('-', '−'), '#222', 12, 'end', dx=-7, dy=-6)
g.g.append(f'<rect x="{g.X(2.1)+3}" y="{g.Y(1.3)-13}" width="66" height="18" fill="#fbfcff"/>')
g.yazi(2.1, 1.3, 'y = f(x)', MAVI, 13, 'start', dx=6)
S10 = g.svg()
assert pl(pl(pl(-4))) == 1
assert [x for x in range(-4, 6) if x * pl(x) < 0] == [-2, -1, 4, 5]
B10 = kutu(10, 'Grafik Okuma', 'f(a) = b ise (a, b) noktası grafiktedir: x’ten düşey git, y’yi oku.', S10,
    ornek(1, 'Grafiğe göre f(f(f(−4))) kaçtır?',
          ['f(−4) = −2 ve f(−2) = 2', 'f(2) = 1'], '1'),
    ornek(2, 'Grafiğe göre x · f(x) &lt; 0 koşulunu sağlayan kaç x tam sayısı vardır?',
          ['x ile f(x) zıt işaretli olmalı.', 'x = −2, −1, 4, 5'], '4'),
    hata('f(3) = 0 ise grafikteki nokta', '(0, 3)', '(3, 0)'))

yaz(D, PID, 'Fonksiyonlar 1', 'Fonksiyonlar 1 – Konu Özeti',
    ['Fonksiyon kavramı', 'Tanım ve görüntü kümesi', 'Fonksiyon değeri', 'Fonksiyon sayısı',
     'Doğrusal, sabit, birim fonksiyon', 'Parçalı fonksiyon', 'Grafik okuma'],
    '', 'FONKSİYONLAR 1', [[B1, B2], [B3, B4], [B5, B6], [B7, B8], [B9, B10]], sinav='TYT')
