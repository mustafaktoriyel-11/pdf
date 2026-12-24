"""TYT Mutlak Değer konu özeti (mavi tema, 10 kutu, 5 sayfa). Kullanım: python3 uret.py  ->  konu-ozeti.html"""
import os, sys
from fractions import Fraction as F
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.dont_write_bytecode = True
from ayt_ozet import *

PID = 'tyt-mutlak-deger-konu-ozeti'
import ayt_ozet
ayt_ozet.CSS += '''.formul{font-size:15.5px;line-height:21px;padding:2px 12px}
.ust-k{padding:3px 10px;gap:3px}.h p{margin-bottom:3px}'''
W = 640


def eksi(n):
    return str(n).replace('-', '−')


def rk(x):
    return f'<span>{x}</span>'


class Dogru:
    """Ölçekli sayı doğrusu (x0..x1)."""

    def __init__(self, x0, x1, h, y):
        self.x0, self.x1, self.h, self.y, self.g = x0, x1, h, y, []

    def X(self, x):
        return round(30 + (x - self.x0) * (W - 60) / (self.x1 - self.x0), 2)

    def cizgi(self, a, b, c, d, renk='#222', k=1.3, kesik=False):
        ek = ' stroke-dasharray="4 3"' if kesik else ''
        self.g.append(f'<line x1="{a}" y1="{b}" x2="{c}" y2="{d}" stroke="{renk}" stroke-width="{k}"{ek}/>')

    def yazi(self, x, y, m, renk=LACIVERT, boy=15, hiza='middle'):
        self.g.append(f'<text x="{x}" y="{y}" text-anchor="{hiza}" font-family="DejaVu Sans" font-size="{boy}" '
                      f'font-weight="700" fill="{renk}">{m}</text>')

    def eksen(self, etiket=None):
        y = self.y
        self.cizgi(8, y, W - 8, y)
        self.g.append(f'<path d="M{W-3} {y}l-9-4v8zM3 {y}l9-4v8z" fill="#222"/>')
        for n in range(self.x0, self.x1 + 1):
            self.cizgi(self.X(n), y - 5, self.X(n), y + 5)
            if etiket is None:
                self.yazi(self.X(n), y + 24, eksi(n), '#222', 13)
        for n, ad in (etiket or {}).items():
            self.yazi(self.X(n), y + 24, ad, '#222', 15)

    def bant(self, a, b, renk=MAVI):
        self.cizgi(a, self.y, b, self.y, renk, 6)

    def nokta(self, x, renk=MAVI, bos=False):
        self.g.append(f'<circle cx="{self.X(x)}" cy="{self.y}" r="6" fill="{"#fff" if bos else renk}" '
                      f'stroke="{renk}" stroke-width="2.4"/>')

    def yay(self, a, b, yuk, m, renk=MAVI):
        p, q, y = self.X(a), self.X(b), self.y - 9
        self.g.append(f'<path d="M{p} {y}Q{(p+q)/2} {y-2*yuk} {q} {y}" fill="none" stroke="{renk}" stroke-width="2.2"/>')
        self.yazi((p + q) / 2, y - yuk - 8, m, renk)

    def ok(self, x, uz, m, renk):
        p, y = self.X(x), self.y - 24
        q = p + uz
        s = 1 if uz > 0 else -1
        self.cizgi(p, y, q - 8 * s, y, renk, 3)
        self.g.append(f'<path d="M{q} {y}l{-11*s}-6v12z" fill="{renk}"/>')
        self.yazi((p + q) / 2, y - 14, m, renk)

    def svg(self):
        return f'<svg class="graf" viewBox="0 0 {W} {self.h}" width="{W}" height="{self.h}">' + ''.join(self.g) + '</svg>'


# ===== 1. Anlamı =====
d = Dogru(-7, 7, 96, 62)
d.eksen(); d.yay(-5, 0, 28, '|−5| = 5', TURUNCU); d.yay(0, 5, 28, '|5| = 5'); d.nokta(-5, TURUNCU); d.nokta(5); d.nokta(0, '#222')
assert abs(-6) * 1 == 6 and [a - b for a in (-6, 6) for b in (-2, 2) if a < 0 < b] == [-8]
assert all(((x * x) ** .5 + abs(-x)) == -2 * x for x in range(-20, 0))
B1 = kutu(1, 'Mutlak Değerin Anlamı', '|x|, x sayısının sayı doğrusunda 0’a uzaklığıdır; negatif olamaz.',
    d.svg() + formul(rk(f"|x| = {parcali(('x', 'x ≥ 0'), ('−x', 'x &lt; 0'))}"),
                     '|−a| = |a|', rk('|a|² = a²'))
    + formul(rk(f"{kok('a²')} = |a|"), '|a · b| = |a| · |b|', rk(f"|{kesir('a', 'b')}| = {kesir('|a|', '|b|')} (b ≠ 0)")),
    ornek(1, 'a &lt; 0 &lt; b, |a| = 6 ve |b| = 2 ise a − b kaçtır?', ['a = −6, b = 2', 'a − b = −6 − 2'], '−8'),
    ornek(2, f"x &lt; 0 ise {kok('x²')} + |−x| ifadesinin eşiti nedir?", ['|x| + |x| = (−x) + (−x)'], '−2x'),
    hata(f"{kok('(−9)²')} = ?", '−9', '9'))

# ===== 2. İki nokta =====
d = Dogru(-6, 8, 98, 66)
d.eksen(); d.bant(d.X(-4), d.X(5)); d.yay(-4, 5, 26, '|5 − (−4)| = 9 birim'); d.nokta(-4); d.nokta(5)
d.yazi(d.X(-4) - 6, 50, 'A', LACIVERT, 16, 'end'); d.yazi(d.X(5) + 6, 50, 'B', LACIVERT, 16, 'start')
assert [b for b in range(1, 40) if abs(b - (-7)) == 12] == [5]
assert [x for x in range(-3, 10) if abs(x + 3) == 2 * abs(x - 9)] == [5]
B2 = kutu(2, 'İki Nokta Arası Uzaklık', 'a ile b arasındaki uzaklık, farklarının mutlak değeridir.',
    d.svg() + formul(rk('AB = |a − b| = |b − a|'), rk(f"Orta nokta: {kesir('a + b', 2)}")),
    ornek(1, 'A(−7) ile B(b) arası 12 birimdir. b &gt; 0 ise b kaçtır?', ['|b + 7| = 12 ve b &gt; 0', 'b + 7 = 12'], '5'),
    ornek(2, '−3 ile 9 arasındaki x’in −3’e uzaklığı, 9’a uzaklığının 2 katıdır. x = ?', ['x + 3 = 2(9 − x)', '3x = 15'], '5'),
    hata('A(−2), B(7) arası', '|7 − 2| = 5', '|7 − (−2)| = 9'))

# ===== 3. İşaret =====
d = Dogru(-6, 8, 118, 68)
d.eksen({2: 'a'}); d.bant(14, d.X(2) - 8, TURUNCU); d.bant(d.X(2) + 8, W - 16); d.nokta(2, '#222')
d.yazi(d.X(-2), 24, 'x &lt; a : içi negatif', TURUNCU); d.yazi(d.X(-2), 50, '|x − a| = a − x', TURUNCU)
d.yazi(d.X(5.4), 24, 'x ≥ a : içi negatif değil', MAVI); d.yazi(d.X(5.4), 50, '|x − a| = x − a', MAVI)
assert all(abs(x - abs(x)) == -2 * x for x in range(-30, 0))
assert sum(1 for x in range(0, 500) if abs(x - 7) == 7 - x) == 8
tb = ('<table class="tb"><tr><th>İfadenin içi</th><th>Mutlak değerden çıkışı</th></tr>'
      '<tr><td>A &gt; 0</td><td><b>|A| = A</b> (aynen)</td></tr><tr><td>A = 0</td><td><b>|A| = 0</b></td></tr>'
      '<tr><td>A &lt; 0</td><td><b>|A| = −A</b> (işaret değişir)</td></tr></table>')
B3 = kutu(3, 'Mutlak Değerden Çıkarma', 'Önce içinin işaretini bul: pozitifse aynen, negatifse işaret değiştirerek çıkar.',
    d.svg() + tb,
    ornek(1, 'x &lt; 0 ise |x − |x|| ifadesinin eşiti nedir?', ['|x − (−x)| = |2x|', '2x &lt; 0'], '−2x'),
    ornek(2, '|x − 7| = 7 − x eşitliğini sağlayan kaç x doğal sayısı vardır?', ['x − 7 ≤ 0, yani x ≤ 7', 'x = 0, 1, …, 7'], '8'),
    hata('x &lt; 4 iken |x − 4|', 'x − 4', '4 − x'))

# ===== 4. Denklem =====
d = Dogru(-6, 8, 118, 80)
d.eksen(); d.yay(-3, 1, 30, '4 birim'); d.yay(1, 5, 30, '4 birim'); d.nokta(-3); d.nokta(5); d.nokta(1, TURUNCU)
d.yazi(320, 15, '|x − 1| = 4  →  x = −3 veya x = 5', LACIVERT)
assert [x for x in range(-50, 50) if abs(abs(x) - 5) == 2] == [-7, -3, 3, 7]
kok4 = [x for x in (F(n, 4) for n in range(-80, 81)) if abs(x - 2) == abs(3 * x)]
assert kok4 == [-1, F(1, 2)]
B4 = kutu(4, 'Mutlak Değerli Denklemler', '|x − a| = b, “x’in a’ya uzaklığı b” demektir.',
    d.svg() + formul(rk('|A| = b (b &gt; 0) → A = b veya A = −b'))
    + formul(rk('|A| = 0 → A = 0'), rk('|A| = b (b &lt; 0) → çözüm yok'))
    + formul(rk('|A| = |B| → A = B veya A = −B')),
    ornek(1, '||x| − 5| = 2 denklemini sağlayan kaç x değeri vardır?', ['|x| = 7 veya |x| = 3', 'x = ∓7, ∓3'], '4'),
    ornek(2, '|x − 2| = |3x| denklemini çöz.', ['x − 2 = 3x → x = −1', 'x − 2 = −3x → x = ' + kesir(1, 2)], 'x = −1 veya x = ' + kesir(1, 2)),
    hata('|x + 4| = −3', 'x + 4 = ∓3', 'Çözüm yok'))

# ===== 5. Küçük eşitsizlik =====
d = Dogru(-6, 8, 118, 80)
d.eksen(); d.bant(d.X(-2), d.X(4)); d.yay(-2, 1, 28, '3 birim'); d.yay(1, 4, 28, '3 birim'); d.nokta(-2); d.nokta(4); d.nokta(1, TURUNCU)
d.yazi(320, 15, '|x − 1| ≤ 3  →  −2 ≤ x ≤ 4', LACIVERT)
say = lambda a: sum(1 for x in range(-100, 100) if abs(x - 4) <= a)
assert [a for a in range(0, 50) if say(a) == 9] == [4]
assert all((abs(x - 4) <= 5) == (-1 <= x <= 9) for x in (F(n, 2) for n in range(-40, 41)))
B5 = kutu(5, 'Eşitsizlik: Yakın Bölge', '“En fazla b uzaklıkta” olan sayılar a’nın iki yanındaki aralıktır.',
    d.svg() + formul(rk('|x − a| ≤ b → a − b ≤ x ≤ a + b'))
    + formul(rk('|A| &lt; b → −b &lt; A &lt; b'))
    + formul(rk('Koşul: b &gt; 0'), rk('Orta = a, yarı genişlik = b')),
    ornek(1, 'a doğal sayı. |x − 4| ≤ a eşitsizliğini 9 tam sayı sağlıyorsa a = ?', ['4 − a ≤ x ≤ 4 + a', 'Sayısı 2a + 1 = 9'], '4'),
    ornek(2, '−1 ≤ x ≤ 9 aralığını tek bir mutlak değerli eşitsizlikle yaz.', [f"Orta: 4, yarı genişlik: 5"], '|x − 4| ≤ 5'),
    hata('|x| &lt; 3 tam sayıları', '−3, …, 3 (7 tane)', '−2, …, 2 (5 tane)'))

# ===== 6. Büyük eşitsizlik =====
d = Dogru(-6, 8, 118, 80)
d.eksen(); d.bant(14, d.X(-3), TURUNCU); d.bant(d.X(5), W - 16, TURUNCU); d.yay(-3, 1, 28, '4 birim'); d.yay(1, 5, 28, '4 birim')
d.nokta(-3, TURUNCU); d.nokta(5, TURUNCU); d.nokta(1)
d.yazi(320, 15, '|x − 1| ≥ 4  →  x ≤ −3 veya x ≥ 5', LACIVERT)
assert [x for x in range(-100, 100) if 3 < abs(x) <= 5] == [-5, -4, 4, 5]
assert min(x for x in range(1, 100) if abs(3 - x) >= 8) == 11
B6 = kutu(6, 'Eşitsizlik: Dış Bölge', '“En az b uzaklıkta” olan sayılar iki ayrı uca gider.',
    d.svg() + formul(rk('|x − a| ≥ b → x ≤ a − b veya x ≥ a + b'))
    + formul(rk('|A| &gt; b → A &lt; −b veya A &gt; b'))
    + formul(rk('Koşul: b &gt; 0'), rk('≤, ≥ uçlar dahil; &lt;, &gt; hariç')),
    ornek(1, '3 &lt; |x| ≤ 5 koşulunu sağlayan kaç x tam sayısı vardır?', ['|x| = 4 veya |x| = 5', 'x = ∓4, ∓5'], '4'),
    ornek(2, '|3 − x| ≥ 8 eşitsizliğini sağlayan en küçük pozitif x tam sayısı kaçtır?', ['|x − 3| ≥ 8 → x ≤ −5 veya x ≥ 11'], '11'),
    hata('|x − 1| &gt; 6', '−6 &gt; x − 1 &gt; 6', 'x − 1 &lt; −6 veya x − 1 &gt; 6'))

# ===== 7. Uzaklıklar toplamı =====
tp = lambda x: abs(x + 3) + abs(x - 4)
g = Graf(-6, 7, -1.2, 13.6, 40, 8)
for x in (-3, 4):
    g.kilavuz(x, 7)
g.egri(tp, -5.6, -3, TURUNCU); g.egri(tp, -3, 4); g.egri(tp, 4, 6.6, TURUNCU)
for x in (-3, 4):
    g.isaret_x(x); g.nokta(x, 7)
g.yazi(2, 7, 'arada hep 7', MAVI, 14, dy=-10)
g.yazi(.4, 11.8, 'y = |x + 3| + |x − 4|', LACIVERT, 14, 'start')
assert all(tp(F(n, 4)) == 7 for n in range(-12, 17)) and min(tp(F(n, 4)) for n in range(-40, 41)) == 7
assert sum(1 for x in range(-100, 100) if abs(x + 4) + abs(x - 2) == 6) == 7
uc = lambda x: abs(x - 1) + abs(x - 5) + abs(x - 8)
assert min(uc(F(n, 4)) for n in range(-80, 81)) == 7 == uc(5)
B7 = kutu(7, 'Uzaklıklar Toplamı', 'a &lt; b iken |x − a| + |x − b|, a ile b arasında sabittir ve en küçüktür.',
    g.svg() + formul(rk('Toplam = k ise: k &lt; b − a → çözüm yok'), rk('k = b − a → tüm aralık'), rk('k &gt; b − a → iki çözüm')),
    ornek(1, '|x + 4| + |x − 2| = 6 eşitliğini sağlayan kaç x tam sayısı vardır?', ['6 = 2 − (−4), yani −4 ≤ x ≤ 2'], '7'),
    ornek(2, '|x − 1| + |x − 5| + |x − 8| en az kaçtır?', ['Ortadaki noktada: x = 5', '4 + 0 + 3'], '7'),
    hata('|x − 3| + |x − 9| = 4', 'İki çözümü var', 'Çözüm yok (4 &lt; 6)'))

# ===== 8. Grafik =====
v = lambda x: abs(x - 1) - 3
g = Graf(-5, 7, -4, 4, 40, 24)
g.egri(v, -4.6, 6.6)
g.kilavuz(1, -3); g.cizgi_px(g.X(0), g.Y(-3), g.X(1), g.Y(-3), GRI, 1, True)
for x in (-2, 1, 4):
    g.isaret_x(x, ust=(x == 1))
g.isaret_y(-3)
g.nokta(-2, 0); g.nokta(4, 0); g.nokta(1, -3, TURUNCU)
g.yazi(1, -3, 'tepe (1, −3)', TURUNCU, 14, 'start', dx=14, dy=8)
g.yazi(2.2, 2.6, 'y = |x − 1| − 3', LACIVERT, 14, 'middle')
assert v(1) == -3 and v(-2) == v(4) == 0
z = [x for x in range(-50, 50) if abs(x - 3) - 2 == 0]
assert z == [1, 5] and z[1] - z[0] == 4
ff = lambda x: abs(x + 1) + 4
assert min(range(-30, 30), key=ff) == -1 and ff(-1) == 4 and ff(2) == 7
B8 = kutu(8, 'Mutlak Değer Grafiği', 'y = |x − a| + k grafiği V biçimindedir; tepesi (a, k) noktasıdır.',
    g.svg() + formul(rk('Tepe: içi 0 yapan x'), rk('En küçük değer: k'))
    + formul(rk('y = k − |x − a|: ters V, en büyük değer k')),
    ornek(1, 'y = |x − 3| − 2 grafiğinin x eksenini kestiği noktalar arası kaç birimdir?', ['|x − 3| = 2 → x = 1, 5'], '4'),
    ornek(2, 'f(x) = |x − a| + b grafiğinin tepesi (−1, 4) ise f(2) = ?', ['f(x) = |x + 1| + 4', 'f(2) = 3 + 4'], '7'),
    hata('y = |x + 6| tepesi', '(6, 0)', '(−6, 0)'))

# ===== 9. Sokak yolu =====
g = Graf(-4, 7, -2, 5.6, 40, 27)
kare = [f'<line x1="{g.X(i)}" y1="{g.Y(5.6)}" x2="{g.X(i)}" y2="{g.Y(-2)}" stroke="#dfe3f5"/>' for i in range(-4, 8)]
kare += [f'<line x1="{g.X(-4)}" y1="{g.Y(j)}" x2="{g.X(7)}" y2="{g.Y(j)}" stroke="#dfe3f5"/>' for j in range(-2, 6)]
g.g[0:0] = kare
g.parca((-2, -1), (5, 4), GRI, 1.8, True); g.parca((-2, -1), (5, -1), TURUNCU, 3.4); g.parca((5, -1), (5, 4), TURUNCU, 3.4)
g.nokta(-2, -1); g.nokta(5, 4)
g.yazi(-2, -1, 'A(−2, −1)', LACIVERT, 14, 'end', dx=-9, dy=5)
g.yazi(5, 4, 'B(5, 4)', LACIVERT, 14, 'start', dx=9, dy=-6)
g.yazi(1.5, -1, '7 birim', TURUNCU, 14, dy=22)
g.yazi(5, 1.5, '5 birim', TURUNCU, 14, 'start', dx=9, dy=5)
assert abs(5 - (-2)) + abs(4 - (-1)) == 12
assert [x for x in range(2, 60) if abs(x - 1) + abs(6 - 2) == 9] == [6]
assert sum(1 for x in range(-5, 6) for y in range(-5, 6) if abs(x) + abs(y) == 2) == 8
B9 = kutu(9, 'Sokak Yolu (Koordinat)', 'Yalnız yatay ve dikey gidiliyorsa en kısa yol, iki farkın mutlak değer toplamıdır.',
    g.svg() + formul(rk('Yol = |x₂ − x₁| + |y₂ − y₁|')) + formul(rk('Kesikli doğru (kuş uçuşu) daha kısadır.')),
    ornek(1, 'A(1, 2) ile B(x, 6) arası sokak yolu 9 birimdir. x &gt; 1 ise x = ?', ['(x − 1) + 4 = 9'], '6'),
    ornek(2, '(0, 0)’a sokak uzaklığı 2 birim olan, tam sayı koordinatlı kaç nokta vardır?', ['|x| + |y| = 2', '(∓2, 0), (0, ∓2), (∓1, ∓1)'], '8'),
    hata('(0, 0) → (6, 8) sokak yolu', f"{kok('6² + 8²')} = 10", '6 + 8 = 14'))

# ===== 10. Hareket =====
d = Dogru(-8, 8, 122, 88)
d.eksen(); d.ok(-2, -75, '1 br/sn', MAVI); d.ok(2, 110, '2 br/sn', TURUNCU); d.nokta(-2); d.nokta(2, TURUNCU)
d.yazi(d.X(-3), 16, 'P: −2 − t', MAVI); d.yazi(d.X(3.5), 16, 'Q: 2 + 2t', TURUNCU)
assert all(abs((-2 - t) - (2 + 2 * t)) == 3 * t + 4 for t in range(0, 50))
assert [t for t in range(1, 100) if abs(-3 + 2 * t) == abs(-3)] == [3]
sure = [t for t in (F(n, 4) for n in range(0, 201)) if abs(-9 + 2 * t) <= 5]
assert (sure[0], sure[-1]) == (2, 7) and len(sure) == 21
B10 = kutu(10, 'Hareket ve Uzaklık', 'Her hareketlinin konumunu yaz; uzaklık konum farkının mutlak değeridir.',
    d.svg() + formul(rk('Sağa: a + v·t'), rk('Sola: a − v·t'), rk('(t ≥ 0)'))
    + formul(rk('Uzaklık = |(−2 − t) − (2 + 2t)| = 3t + 4')),
    ornek(1, 'K, −3’ten sağa 2 br/sn ile gidiyor. Kaç sn sonra 0’a uzaklığı yine 3 birim olur? (t &gt; 0)', ['|−3 + 2t| = 3'], '3 sn'),
    ornek(2, 'M, −9’dan sağa 2 br/sn ile gidiyor. Kaç saniye boyunca 0’a uzaklığı en fazla 5 birim olur?', ['|−9 + 2t| ≤ 5', '2 ≤ t ≤ 7'], '5 sn'),
    hata('7’den sola 2 br/sn', 'Konum: 7 + 2t', 'Konum: 7 − 2t'))

yaz(D, PID, 'Mutlak Değer', 'Mutlak Değer – Konu Özeti',
    ['Uzaklık olarak mutlak değer', 'İşarete göre açma', 'Denklemler', 'Eşitsizlikler', 'Uzaklıklar toplamı',
     'Mutlak değer grafiği', 'Gerçek yaşam modelleri'],
    '', 'MUTLAK DEĞER', [[B1, B2], [B3, B4], [B5, B6], [B7, B8], [B9, B10]], sinav='TYT')
