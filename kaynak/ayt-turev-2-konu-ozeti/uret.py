"""AYT Türev 2 konu özeti (mavi tema, 8 konu, 8 sayfa: yeni düzen). Kullanım: python3 uret.py  ->  konu-ozeti.html"""
import os, sys, math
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


PID = 'ayt-turev-2-konu-ozeti'
T = turev
T2 = lambda f, x, h=1e-4: (f(x + h) - 2 * f(x) + f(x - h)) / (h * h)
araliklar = lambda a, b, n=400: [a + (b - a) * i / n for i in range(n + 1)]
YESILC = YESIL
kck = lambda t: f'<span style="font-size:14px">{t}</span>'

# ================= 1. Teğet denklemi =================
f = lambda x: x * x / 4 + 1
g = Graf(-2.8, 6.4, -1.6, 7.2, 32, 11.5)
g.egri(f, -2.4, 4.8)
a = 3; m = a / 2
assert yakin(T(f, a), m)
g.parca((.3, f(a) + m * (.3 - a)), (5.2, f(a) + m * (5.2 - a)), TURUNCU, 2)
g.kilavuz(a, f(a)); g.cizgi_px(g.X(0), g.Y(f(a)), g.X(a), g.Y(f(a)), GRI, 1, True)
g.isaret_x(a, 'a'); g.isaret_y(f(a), 'f(a)'); g.nokta(a, f(a))
g.yazi(5.2, f(a) + m * 2.2, 'teğet', TURUNCU, 12, 'start', dx=3, dy=14)
g.yazi(-2.4, f(-2.4), 'f', MAVI, 14, egik=True, dy=-9)
G1 = g.svg()

r = math.sqrt
assert yakin(T(r, 4), 1 / 4) and yakin(r(4), 4 / 4 + 1)
assert 2 * 3 - 1 == 5 and 5 + 2 == 7
assert yakin(T(lambda x: x * x, 3), 6)
B1 = kutu(1, 'Teğet Denklemi', '(a, f(a)) noktasındaki teğetin eğimi f′(a)’dır.',
    yandan(('m = f′(a)', 'y − f(a) = f′(a) · (x − a)'), G1),
    ornek(1, f"f(x) = {kok('x')} eğrisine x = 4 noktasında çizilen teğetin denklemi nedir?",
          [f"f(4) = 2, f′(4) = {kesir(1, 4)}"], f"y = {kesir('x', 4)} + 1"),
    ornek(2, 'f’nin x = 3 noktasındaki teğeti y = 2x − 1 ise f(3) + f′(3) kaçtır?',
          ['Değme noktası doğruda: f(3) = 5', 'Eğim: f′(3) = 2'], '5 + 2 = 7'),
    hata('y = x², x = 3’te teğetin eğimi', 'f(3) = 9', 'f′(3) = 6'))

# ================= 2. Normal denklemi =================
p = lambda x: x * x / 4
g = Graf(-2.2, 4.8, -.8, 3.8, 26)
g.egri(p, -2, 3.6)
assert yakin(T(p, 2), 1)
g.parca((.4, -.6), (4.2, 3.2), TURUNCU, 2)
g.parca((.3, 2.7), (3.5, -.5), YESILC, 2)
g.kilavuz(2, 1); g.cizgi_px(g.X(0), g.Y(1), g.X(2), g.Y(1), GRI, 1, True)
g.isaret_x(2, 'a'); g.isaret_y(1, 'f(a)'); g.nokta(2, 1)
g.yazi(4.2, 3.2, 'teğet', TURUNCU, 12, 'start', dx=-6, dy=18)
g.yazi(.5, 2.7, 'normal', YESILC, 12, 'start', dx=6)
Ga = g.svg()
q = lambda x: (x - 2) ** 2 / 3 + 1
g = Graf(-.8, 4.8, -.8, 3.8, 26)
g.egri(q, -.4, 4.4)
g.parca((.5, 1), (3.7, 1), TURUNCU, 2)
g.parca((2, 0), (2, 3.5), YESILC, 2)
g.isaret_x(2, 'a'); g.nokta(2, 1)
g.yazi(3.6, 1, 'teğet', TURUNCU, 12, 'middle', dy=18)
g.yazi(2, 3.3, 'normal', YESILC, 12, 'start', dx=8)
Gb = g.svg()

h4 = lambda x: 4 / x
assert yakin(T(h4, 2), -1) and h4(2) == 2
k = lambda x: x * x - 6 * x + 11
assert yakin(T(k, 3), 0)
B2 = kutu(2, 'Normal Denklemi', 'Normal, değme noktasında teğete dik olan doğrudur.',
    yanyana((Ga, '<span>f′(a) ≠ 0: m<sub>n</sub> = −1 / f′(a)</span>'), (Gb, 'f′(a) = 0: normal x = a')),
    ornek(1, f"f(x) = {kesir(4, 'x')} eğrisine x = 2 noktasında çizilen normalin denklemi nedir?",
          [f"f(2) = 2, f′(2) = −1, m<sub>n</sub> = 1", 'y − 2 = x − 2'], 'y = x'),
    ornek(2, 'y = x² − 6x + 11 parabolüne tepe noktasında çizilen normalin denklemi nedir?',
          ['y′ = 2x − 6 = 0, x = 3', 'Teğet yatay, normal düşey.'], 'x = 3'),
    hata('f′(a) = 0 iken normal', 'Eğim −1/0 diye yazılır', 'Normal x = a doğrusu'))

# ================= 3. Eğimi verilen teğet =================
g = Graf(-2.4, 6, -2.8, 4.4, 27)
g.egri(p, -2.2, 4.1)
assert yakin(T(p, 2), 1) and p(2) == 1
g.parca((-.6, -1.6), (4.8, 3.8), TURUNCU, 2)
g.parca((.8, -2.6), (5.6, 2.2), GRI, 2)
g.kilavuz(2, 1); g.isaret_x(2, 'a'); g.nokta(2, 1)
g.yazi(4.8, 3.8, 'teğet', TURUNCU, 12, 'start', dx=4, dy=2)
g.yazi(5.6, 2.2, 'd', GRI, 14, 'middle', dx=3, dy=18, egik=True)
G3 = g.svg()

u = lambda x: x * x - 5 * x
assert yakin(T(u, 3), math.tan(math.pi / 4)) and u(3) == -6
w = lambda x: x * x + 2 * x
assert yakin(T(w, 1), 4) and w(1) == 3 and (-1 / 4) * 4 == -1
B3 = kutu(3, 'Eğimi Verilen Teğet', 'Eğim m ise f′(x) = m denklemi değme noktasının apsisini verir.',
    yandan(('f′(x) = m', '<span>Paralel: m = m<sub>d</sub></span>', '<span>Dik: m · m<sub>d</sub> = −1</span>', 'Doğru–parabol teğet: Δ = 0'), G3),
    ornek(1, 'y = x² − 5x eğrisinin x ekseniyle pozitif yönde 45° açı yapan teğeti hangi noktada değer?',
          ['m = tan45° = 1', '2x − 5 = 1, x = 3'], '(3, −6)'),
    ornek(2, 'y = x² + 2x eğrisinin hangi noktasındaki teğeti x + 4y = 0 doğrusuna diktir?',
          [f"m<sub>d</sub> = −{kesir(1, 4)}, m = 4", '2x + 2 = 4, x = 1'], '(1, 3)'),
    hata('Eğimi 2 olan doğruya dik teğet', 'm = −2', f"m = −{kesir(1, 2)}"))

# ================= 4. Artan ve azalan =================
c = lambda x: .25 * (x ** 3 / 3 - x * x - 3 * x) + 1
assert yakin(T(c, -1), 0) and yakin(T(c, 3), 0) and T(c, -2) > 0 > T(c, 1) and T(c, 4) > 0
g = Graf(-3.6, 5.8, -1.9, 2.3, 50, 26)
g.egri(c, -3, -1, YESILC, 3); g.egri(c, -1, 3, KIRMIZI, 3); g.egri(c, 3, 5, YESILC, 3)
for x in (-1, 3):
    g.kilavuz(x, c(x)); g.nokta(x, c(x))
g.isaret_x(-1); g.isaret_x(3, ust=True)
g.yazi(-2.3, 1.25, 'f′ &gt; 0', YESILC, 13)
g.yazi(1.85, .85, 'f′ &lt; 0', KIRMIZI, 13)
g.yazi(4.55, -1.1, 'f′ &gt; 0', YESILC, 13)
G4 = g.svg()

s = lambda x: r(x) - x
assert all(T(s, x) < 0 for x in (.26, 1, 9)) and T(s, .24) > 0 and yakin(T(s, .25), 0)
assert max(a_ for a_ in range(-50, 50) if 2 * a_ - 1 < a_ + 3) == 3
B4 = kutu(4, 'Artan ve Azalan', 'Aralıkta f′(x) &gt; 0 ise f artan, f′(x) &lt; 0 ise f azalandır.',
    G4 + formul(kck('Artan: f′ ≥ 0 (tek tek sıfır olabilir)'), kck('f′ = ax² + bx + c: a &gt; 0, Δ ≤ 0')),
    ornek(1, f"f(x) = {kok('x')} − x fonksiyonu hangi aralıkta azalandır?",
          [f"f′(x) = {kesir(1, '2' + kok('x'))} − 1 &lt; 0", f"{kok('x')} &gt; {kesir(1, 2)}"], f"x &gt; {kesir(1, 4)}"),
    ornek(2, 'f her yerde artan ve f(2a − 1) &lt; f(a + 3) ise a’nın en büyük tam sayı değeri kaçtır?',
          ['Artan: sıra korunur.', '2a − 1 &lt; a + 3, a &lt; 4'], '3'),
    hata('f(x) = x³ her yerde artan mı?', 'Hayır, f′(0) = 0', 'Evet, f′ yalnız 0’da sıfır'))

# ================= 5. Yerel ekstremum =================
art = lambda t: f'<b style="font-size:24px;color:{YESIL if t == "↗" else KIRMIZI}">{t}</b>'
tablo = ('<table class="tb" style="font-size:16px"><tr><th style="padding:4px 22px">x</th><th style="width:80px"></th><th style="width:100px">a</th>'
         '<th style="width:80px"></th><th style="width:100px">b</th><th style="width:80px"></th></tr>'
         f'<tr><th>f′(x)</th><td style="color:{YESIL}"><b>+</b></td><td><b>0</b></td><td style="color:{KIRMIZI}"><b>−</b></td>'
         f'<td><b>0</b></td><td style="color:{YESIL}"><b>+</b></td></tr>'
         f'<tr><th>f(x)</th><td style="height:52px">{art("↗")}</td><td><b>yerel maks.</b></td><td>{art("↘")}</td>'
         f'<td><b>yerel min.</b></td><td>{art("↗")}</td></tr></table>')
m4 = lambda x: x ** 4 - 4 * x ** 3
assert yakin(T(m4, 3), 0) and m4(3) == -27 and T(m4, -1) < 0 and T(m4, 1) < 0 and T(m4, 4) > 0
v = lambda x: x * x + 16 / x
assert yakin(T(v, 2), 0) and T(v, 1.9) < 0 < T(v, 2.1)
B5 = kutu(5, 'Yerel Ekstremum', 'f′(a) = 0 adaydır; f′ işaret değiştirirse ekstremum: + → − maks., − → + min.',
    tablo,
    ornek(1, 'f(x) = x⁴ − 4x³ fonksiyonunun yerel ekstremum değeri kaçtır?',
          ['f′(x) = 4x²(x − 3)', 'İşaret yalnız x = 3’te değişir (min.).'], 'f(3) = −27'),
    ornek(2, f"f(x) = x² + {kesir('a', 'x')} fonksiyonunun x = 2’de yerel ekstremumu varsa a kaçtır?",
          [f"f′(x) = 2x − {kesir('a', 'x²')}", f"f′(2) = 4 − {kesir('a', 4)} = 0"], 'a = 16'),
    hata('f(x) = (x − 2)³, x = 2', 'f′(2) = 0, ekstremum var', 'İşaret değişmez, yok'))

# ================= 6. f′ grafiği =================
d = lambda x: .12 * (x + 3) * x * x * (x - 2)
assert all(d(x) > 0 for x in (-3.3, 2.3)) and all(d(x) < 0 for x in (-2, -1, 1))
g = Graf(-4.3, 3.6, -2.3, 4, 58, 27)
g.egri(d, -3.45, 2.45, n=200)
for x in (-3, 0, 2): g.nokta(x, 0)
g.yazi(-3, 0, '−3', '#222', 12, dx=-15, dy=17)
g.yazi(2, 0, '2', '#222', 12, dx=12, dy=17)
g.yazi(-3.1, 3, 'y = f′(x)', MAVI, 14, 'start', dx=8)
G6 = g.svg()

F = lambda x: .12 * (x ** 5 / 5 + x ** 4 / 4 - 2 * x ** 3)
assert all(yakin(T(F, x), d(x)) for x in (-2, 0, 1)) and F(-2) > F(0) > F(1)
dd = lambda x: (x - 4) ** 2 * (x + 1) ** 3
assert dd(-1.1) < 0 < dd(-.9) and dd(3.9) > 0 and dd(4.1) > 0
B6 = kutu(6, 'f′ Grafiğini Yorumlama', 'f′ eksenin üstündeyse f artar, altındaysa azalır; kesip geçtiği yer ekstremumdur.',
    G6 + formul(kck('Kesip geçer: ekstremum var'), kck('Değip döner: ekstremum yok')),
    ornek(1, 'Grafiğe göre f(−2), f(0) ve f(1) değerlerini büyükten küçüğe sırala.',
          ['(−3, 2)’de f′ ≤ 0 (yalnız 0’da sıfır)', 'f azalandır.'], 'f(−2) &gt; f(0) &gt; f(1)'),
    ornek(2, 'f′(x) = (x − 4)² · (x + 1)³ ise f’nin yerel ekstremum noktasının apsisi kaçtır?',
          ['x = 4 çift katlı: işaret değişmez.', 'x = −1’de − → +, minimum'], '−1'),
    hata('f′ grafiğinin tepe noktası', 'f’nin de tepe noktası', 'Eğimin yerel en büyüğü'))

# ================= 7. Yatay teğetler =================
y3 = lambda x: .6 * (x ** 3 - 3 * x) + 2.3
g = Graf(-2.8, 2.9, -.8, 4.3, 36, 26)
g.egri(y3, -2.1, 2.1)
for x in (-1, 1):
    assert yakin(T(y3, x), 0)
    g.parca((x - .65, y3(x)), (x + .65, y3(x)), TURUNCU, 2.4); g.nokta(x, y3(x))
g.yazi(-1, y3(-1), 'f′ = 0', TURUNCU, 13, dy=-10)
g.yazi(1, y3(1), 'f′ = 0', TURUNCU, 13, dy=19)
Ga = g.svg()
t2 = lambda x: .5 * (x - 2) ** 2
g = Graf(-.8, 4.9, -.8, 4.3, 36, 26)
g.egri(t2, -.4, 4.4)
g.parca((.9, 0), (3.1, 0), TURUNCU, 3)
g.isaret_x(2, 'a'); g.nokta(2, 0)
Gb = g.svg()

pk = lambda x: x * x - 4 * x + 7
assert yakin(T(pk, 2), 0) and pk(2) == 3
n3 = lambda x: x ** 3 - 3 * x * x
assert yakin(T(n3, 0), 0) and yakin(T(n3, 2), 0) and abs(n3(0) - n3(2)) == 4
B7 = kutu(7, 'Yatay Teğetler', 'Tepe ve çukurda f′ = 0; anlık durmada v = s′(t) = 0.',
    formul(kck('Yatay teğet: f′(a) = 0'), kck('x eksenine teğet: f(a) = f′(a) = 0'))
    + yanyana((Ga, 'Tepe ve çukur: teğet yatay'), (Gb, 'Eğri x eksenine teğet')),
    ornek(1, 'k &gt; 0 ve y = x² − 2kx + 7 parabolünün yatay teğeti y = 3 ise k kaçtır?',
          ['y′ = 2x − 2k = 0, x = k', 'k² − 2k² + 7 = 3'], 'k = 2'),
    ornek(2, 'y = x³ − 3x² eğrisinin yatay teğetleri arasındaki uzaklık kaç birimdir?',
          ['y′ = 3x(x − 2) = 0', 'Teğetler: y = 0 ve y = −4'], '4'),
    hata('Ekstremum değeri isteniyor', 'f′(x) = 0’ı sağlayan x', 'O x için f(x)'))

# ================= 8. Teğet eğriler, en dik =================
ust = lambda x: .4 * (x - 2) ** 2 + .5 * (x - 2) + 1.8
alt = lambda x: -.35 * (x - 2) ** 2 + .5 * (x - 2) + 1.8
assert yakin(T(ust, 2), T(alt, 2)) and ust(2) == alt(2)
g = Graf(-.8, 4.9, -.8, 4.3, 36, 26)
g.egri(ust, .4, 3.9); g.egri(alt, .3, 4.3, YESILC)
g.parca((.4, 1.0), (4.3, 2.95), TURUNCU, 2, True)
g.kilavuz(2, 1.8); g.isaret_x(2, 'a'); g.nokta(2, 1.8)
g.yazi(3.9, ust(3.9), 'f', MAVI, 14, 'start', dx=7, egik=True)
g.yazi(4.3, alt(4.3), 'g', YESILC, 14, 'start', dx=5, dy=8, egik=True)
Ga = g.svg()
es = lambda x: 2 + 1.2 * (x - 2) - (x - 2) ** 3 / 6
assert abs(T2(es, 2)) < 1e-4 and max(araliklar(0, 4), key=lambda x: T(es, x)) == 2
g = Graf(-.8, 4.9, -.8, 4.3, 36, 26)
g.egri(es, 0, 4)
g.parca((.8, 2 - 1.2 * 1.2), (3.2, 2 + 1.2 * 1.2), TURUNCU, 2)
g.kilavuz(2, 2); g.isaret_x(2, 'a'); g.nokta(2, 2)
Gb = g.svg()

e1 = lambda x: x ** 3 + 4
e2 = lambda x: x * x + 1 * x + 3
assert e1(1) == e2(1) == 5 and yakin(T(e1, 1), T(e2, 1)) and 1 + 3 == 4
fz = lambda x: 5 - x          # pozitif ve azalan örnek
assert all(T(lambda x: fz(x) ** 2, x) < 0 for x in (0, 2, 4))
B8 = kutu(8, 'Teğet Eğriler, En Dik Nokta', 'Teğet eğride değer ve eğim eşit; en dik yerde eğim en uçtadır.',
    formul(kck('f(a) = g(a) ve f′(a) = g′(a)'), kck('En dik adayı: f″(a) = 0'), kck('(f²)′ = 2f · f′'))
    + yanyana((Ga, 'x = a’da teğet eğriler'), (Gb, 'x = a’da eğim en büyük')),
    ornek(1, 'f(x) = x³ + 4 ve g(x) = x² + mx + n eğrileri x&nbsp;=&nbsp;1’de teğet ise m + n kaçtır?',
          ['Eğim: 3 = 2 + m, m = 1', 'Değer: 5 = 1 + 1 + n, n = 3'], '4'),
    ornek(2, 'f pozitif ve azalan, türevlenebilir bir fonksiyon (f′ &lt; 0). g = f² artan mı, azalan mı?',
          ['g′ = 2 · f · f′', 'f &gt; 0, f′ &lt; 0: g′ &lt; 0'], 'Azalan'),
    hata('İki eğri x = a’da teğet', 'Yalnız f′(a) = g′(a)', 'f(a) = g(a) de gerekli'))


EK = [
('Bir nokta ve bir eğim doğruyu belirler; nokta eğrinin üstünden, eğim ise türevden gelir.',
 'f(3) noktanın yüksekliğidir; eğim türevin o noktadaki değeridir.',
 [('y = x³ eğrisine x = 1 noktasında çizilen teğetin denklemi nedir?', 'y = 3x − 2'),
  ('Doğru, f’ye x = 2’de teğettir. f(2) · f′(2) kaçtır?', '1'),
  ('(0, 0) noktasından y = x² + 1 eğrisine çizilen pozitif eğimli teğetin eğimi kaçtır?', '2')]),
('Dik doğruların eğimleri çarpımı −1’dir; teğetin eğimi f′(a) ise normalinki −1 / f′(a) olur.',
 'Teğet yataysa normal düşeydir; düşey doğrunun eğimi yoktur.',
 [('y = x² eğrisine x = 1’de çizilen normalin eğimi kaçtır?', '−' + kesir(1, 2)),
  (f'y = {kok("x")} eğrisine x = 4’te çizilen normalin denklemi nedir?', 'y = −4x + 18'),
  ('y = x² eğrisine x = 1’de çizilen normal y eksenini hangi noktada keser?', '(0, ' + kesir(3, 2) + ')')]),
('f′(x) her noktadaki teğet eğimini verir; istenen eğime eşitlemek o teğetin değdiği yeri bulur.',
 'Dik doğrunun eğimi hem ters çevrilir hem işaret değiştirir.',
 [('y = x² eğrisinin eğimi 6 olan teğeti hangi noktada değer?', '(3, 9)'),
  ('y = x³ − 3x eğrisinin eğimi 9 olan teğetlerinin değme apsisleri çarpımı kaçtır?', '−4'),
  ('y = 2x + k doğrusu y = x² − 4x + 5 parabolüne teğet ise k kaçtır?', '−4')]),
('f′ teğet eğimidir: aralıkta hep artıysa grafik sağa gittikçe yükselir, hep eksiyse alçalır.',
 'Türevin tek noktada sıfır olması artışı bozmaz; 3x² başka her yerde pozitiftir.',
 [('f(x) = x² − 8x hangi aralıkta azalandır?', 'x &lt; 4'),
  ('Grafiğe göre f hangi aralıkta azalandır?', '(1, 4)'),
  ('f(x) = x³ + kx² + 12x her yerde artan ise k kaç tam sayı değeri alır?', '13')]),
('Önce artıp sonra azalan fonksiyon dönüş yerinde tepe yapar; işaret değişmiyorsa dönüş yoktur.',
 'f′ = 3(x − 2)² iki yanda da artıdır; f′(a) = 0 tek başına yetmez.',
 [('f(x) = x² − 6x + 1 fonksiyonunun yerel minimum değeri kaçtır?', '−8'),
  ('f(x) = x³ − 3x fonksiyonunun yerel maksimum değeri kaçtır?', '2'),
  ('f(x) = x³ + ax² + bx fonksiyonunun ekstremum noktaları x = 1 ve x = 3 ise a + b kaçtır?', '3')]),
('Bu grafikte y değeri f’nin eğimidir: eksenin üstü artı eğim, altı eksi eğim demektir.',
 'f′ grafiğinin tepesinde eğim sıfır değilse f orada tepe yapmaz.',
 [('Grafik f′’ye aittir. f’nin yerel minimum noktasının apsisi kaçtır?', '−1'),
  ('Aynı grafiğe göre f’nin kaç yerel ekstremumu vardır?', '1'),
  ('Aynı grafiğe göre f(0), f(1), f(3) değerlerini küçükten büyüğe sırala.', 'f(0) &lt; f(1) &lt; f(3)')]),
('Yatay doğrunun eğimi 0’dır; teğet yataysa f′ de 0 olmalıdır.',
 'f′(x) = 0 yalnız yeri verir; değer istenirse o x’i f’de yerine koy.',
 [('y = x² − 10x eğrisinin teğeti hangi x değerinde yataydır?', 'x = 5'),
  ('y = x³ − 12x eğrisinin yatay teğetleri arasındaki uzaklık kaç birimdir?', '32'),
  ('k &gt; 0 ve y = x² − kx + 9 eğrisi x eksenine teğet ise k kaçtır?', '6')]),
('Teğet iki eğri aynı noktadan aynı doğrultuda geçer: bu yüzden hem değerler hem eğimler eşittir.',
 'Eğimler eşit, değerler farklıysa eğriler o noktada birbirine değmez.',
 [('f(1) = 2, f′(1) = −3 ve g = f² ise g′(1) kaçtır?', '−12'),
  ('f(x) = x³ − 6x² + 5x eğrisinin teğet eğimi en az kaçtır?', '−7'),
  ('y = x² + k ile y = 4x − x² eğrileri birbirine teğet ise k kaçtır?', '2')]),
]
_T = turev
assert yakin(_T(lambda x: x**3, 1), 3) and 3 - 2 == 1 and 2 * .5 == 1
assert 0 == 2 * (0 - 1) + 2
assert -4 * 4 + 18 == 2 and -.5 * (0 - 1) + 1 == 1.5
assert 3 * 4 - 3 == 9 and 9 - 12 + 5 == 2 * 3 - 4 and 2 * 3 - 4 == 2
assert len([k for k in range(-50, 51) if 4 * k * k - 4 * 3 * 12 <= 0]) == 13
assert 9 - 18 + 1 == -8 and -1 + 3 == 2 and 3 - 12 + 9 == 0 and 27 - 36 + 9 == 0
assert (-8 + 24) - (8 - 24) == 32 and 36 - 36 == 0
assert 2 * 2 * -3 == -12 and 3 * 4 - 12 * 2 + 5 == -7 and 1 + 2 == 4 - 1 and 2 * 1 == 4 - 2 * 1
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


_g = sk_g(lambda x: .25 * (x - 2)**2 + .5 * (x - 2) + 2, -.2, 3.8, -.6, 5.2, -.6, 4.4, 26, 17)
_g.parca((-.4, .8), (5, 3.5), TURUNCU, 2); _g.nokta(2, 2); _g.nokta(0, 1, TURUNCU); _g.nokta(4, 3, TURUNCU)
for x, y in ((2, 2), (4, 3)): _g.kilavuz(x, y); _g.isaret_x(x)
_g.isaret_y(1); _g.isaret_y(2); _g.isaret_y(3)
sk_koy(1, 2, 'Doğru, f’ye x = 2’de teğettir. f(2) · f′(2) kaçtır?', _g.svg())
_g = sk_g(lambda x: x * x, -1.2, 1.85, -1.8, 3, -.6, 3.6, 30, 22)
_g.parca((-1, 2), (2.6, .2), TURUNCU, 2); _g.nokta(1, 1); _g.kilavuz(1, 1); _g.isaret_x(1)
_g.yazi(2.6, .2, 'normal', TURUNCU, 11, 'end', dy=-10)
sk_koy(2, 3, 'y = x² eğrisine x = 1’de çizilen normal y eksenini hangi noktada keser?', _g.svg())
_f = lambda x: (x**3 / 3 - 2.5 * x * x + 4 * x) / 2 + 2
_g = sk_g(_f, -.2, 5.4, -.6, 6, -.6, 4.4, 24, 17)
for x in (1, 4): _g.nokta(x, _f(x)); _g.kilavuz(x, _f(x)); _g.isaret_x(x)
sk_koy(4, 2, 'Grafiğe göre f hangi aralıkta azalandır?', _g.svg())
_g = sk_g(lambda x: .35 * (x + 1) * (x - 2)**2, -1.7, 3.6, -2.2, 4.2, -2.2, 3, 24, 17)
for x in (-1, 2): _g.nokta(x, 0)
_g.yazi(-1, 0, '−1', LACIVERT, 11, 'end', dx=-3, dy=-6); _g.yazi(2, 0, '2', LACIVERT, 11, dy=15)
_g.yazi(3.2, 1.9, 'f′', MAVI, 13, 'end', dx=-8)
sk_koy(6, 1, 'Grafik f′’ye aittir. f’nin yerel minimum noktasının apsisi kaçtır?', _g.svg())
_g = sk_g(lambda x: x * x + 2, -.6, 2.3, -1.2, 3.8, -.8, 5.4, 26, 14)
_g.egri(lambda x: 4 * x - x * x, -.1, 3.4, TURUNCU); _g.nokta(1, 3)
_g.yazi(1.7, 5, 'x² + k', MAVI, 11, 'end', dx=-4); _g.yazi(3, 2.4, '4x − x²', TURUNCU, 11, 'end', dx=8, dy=14)
sk_koy(8, 3, 'Şekildeki y = x² + k ile y = 4x − x² eğrileri teğettir. k kaçtır?', _g.svg())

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

# 1. teğet: üç adım
_f = lambda x: x * x - 2 * x + 3
assert _f(2) == 3 and yakin(T(_f, 2), 2)
def _t1(nokta, cizgi):
    return ciz(-1, 4, -1.6, 9, 34, 17, [(_f, -.6, 3.6, MAVI)], [((.3, -.4), (4, 7), TURUNCU)] if cizgi else [],
               ([(2, 3, TURUNCU)] if nokta else []), x_=(2,), y_=(3,))
M1 = mantik_sayfa(0, B1, not_('f(x) = x² − 2x + 3 eğrisine x = 2’de teğet: üç adım.')
    + izgara(3, kart('① Nokta', _t1(True, False), 'f(2) = 3 → (2, 3)'), kart('② Eğim', _t1(True, False), 'f′(x) = 2x − 2 → f′(2) = 2'),
             kart('③ Doğru', _t1(True, True), '<b>y − 3 = 2(x − 2)</b>')).replace('gap:8px', 'gap:4px'))
_k = lambda x: x ** 3 - 3 * x
assert yakin(T(_k, 2), 9) and _k(-4) == 9 * -4 - 16 == -52
A1 = ayt('teğet eğriyi yine keser', 'f(x) = x³ − 3x eğrisine x = 2’de çizilen teğet, eğriyi başka hangi x’te keser?',
    ('f(2) = 2, f′(2) = 9 → y = 9x − 16', 'x³ − 3x = 9x − 16 → x³ − 12x + 16 = 0',
     'Teğet noktası çift kök: (x − 2)²(x + 4) = 0 → <b class="cv">x = −4</b>'))

# 2. normal: eğim üçgenini 90° döndür
_p = lambda x: x * x
def _t2(normal):
    g = Graf(-2.4, 4.4, -1, 4.6, 42, 42, pay=14)
    g.egri(_p, -2.1, 2.1, MAVI, 2.6)
    g.parca((.2, -.6), (2.6, 4.2), TURUNCU, 2.2)
    g.parca((1, 1), (2, 1), GRI, 1.6, True); g.parca((2, 1), (2, 3), TURUNCU, 2.6)
    g.yazi(1.5, 1, '1', GRI, 13, dy=15); g.yazi(2, 2, '2', TURUNCU, 13, 'start', dx=6)
    if normal:
        g.parca((-2, 2.5), (3.6, -.3), YESIL, 2.4)
        g.parca((1, 1), (3, 1), GRI, 1.6, True); g.parca((3, 1), (3, 0), YESIL, 2.6)
        g.yazi(3, .5, '1', YESIL, 13, 'start', dx=6, dy=4); g.yazi(2.6, 1, '2', GRI, 13, dy=-5)
        g.yazi(-2, 2.5, 'normal', YESIL, 13, 'start', dy=-8)
    g.nokta(1, 1)
    g.yazi(2.6, 4.2, 'teğet', TURUNCU, 13, 'start', dx=4, dy=8)
    return g.svg()
M2 = mantik_sayfa(1, B2, not_('y = x², A(1, 1): teğetin eğim üçgenini 90° döndürürsen normalinki çıkar.')
    + izgara(2, kart('① Teğet: 1 sağa, 2 yukarı', _t2(False), 'm = 2'), kart('② Dik: 2 sağa, 1 aşağı', _t2(True), f'm<sub>n</sub> = −{kesir(1, 2)}')))
assert yakin((-1.5) ** 2, -.5 * -1.5 + 1.5)
A2 = ayt('normal eğriyi yine keser', 'y = x² eğrisine x = 1’de çizilen normal, parabolü başka hangi x’te keser?',
    (f"m = 2 → m<sub>n</sub> = −{kesir(1, 2)}; normal: y = −{kesir('x', 2)} + {kesir(3, 2)}", 'x² ile eşitle: 2x² + x − 3 = 0',
     f"(x − 1)(2x + 3) = 0 → <b class=\"cv\">x = −{kesir(3, 2)}</b>"))

# 3. eğimi verilen: paralel doğru ailesi
_g3 = ciz(-3, 4.6, -5.5, 9.5, 62, 22, [(_p, -3, 3, MAVI)],
    [((-1.8, -.6), (3, 9), GRI), ((-1.6, -4.2), (3.6, 6.2), TURUNCU), ((0, -4), (4.4, 4.8), YESIL)],
    [(1, 1, KIRMIZI)], x_=(1,), y_=(1,),
    yazilar=[(3, 9, 'y = 2x + 3', GRI, 'start', 5, 6), (3.6, 6.2, 'y = 2x − 1', TURUNCU, 'start', 4, 6), (4.4, 4.8, 'y = 2x − 4', YESIL, 'end', 6, -10)])
M3 = mantik_sayfa(2, B3, not_('Eğimi 2 olan doğruyu yukarıdan aşağı kaydır: y = 2x + k. Yalnız biri teğet.') + _g3
    + '<table class="tb" style="font-size:13px"><tr><th>k</th><td>3</td><td><b>−1</b></td><td>−4</td></tr><tr><th>x² − 2x − k = 0, Δ = 4 + 4k</th><td>Δ &gt; 0</td><td><b>Δ = 0</b></td><td>Δ &lt; 0</td></tr>'
      '<tr><th>ortak nokta</th><td>2</td><td><b>1 (teğet)</b></td><td>yok</td></tr></table>', ust=formul('f′(x) = m', '<span>Paralel: m = m<sub>d</sub></span>', '<span>Dik: m · m<sub>d</sub> = −1</span>', 'Doğru–parabol teğet: Δ = 0'))
A3 = ayt('en kısa uzaklık', 'y = x² parabolü ile y = 2x − 4 doğrusu arasındaki en kısa uzaklık kaçtır?',
    ('En yakın noktada teğet doğruya paraleldir: 2x = 2 → (1, 1)', 'Doğru: 2x − y − 4 = 0',
     f"Uzaklık: {kesir('|2 − 1 − 4|', kok('5'))} = <b class=\"cv\">{kesir(3, kok('5'))}</b>"))

# 4. artan–azalan
_c = lambda x: (x ** 3 - 3 * x * x - 9 * x + 2) / 6
_cp = lambda x: (x * x - 2 * x - 3) / 2
assert all(yakin(T(_c, x), _cp(x)) for x in (-2, 0, 4))
def _serit(f, y0, y1, by, ad, renk):
    g = Graf(-3.2, 5.6, y0, y1, 46, by, pay=14)
    for a, b, z in ((-2.6, -1, '#eaf8f0'), (-1, 3, '#fdecec'), (3, 4.8, '#eaf8f0')):
        g.g.insert(0, f'<rect x="{g.X(a)}" y="{g.Y(y1)}" width="{g.X(b) - g.X(a)}" height="{g.Y(y0) - g.Y(y1)}" fill="{z}"/>')
    g.egri(f, -2.6, 4.8, renk, 2.6)
    for x in (-1, 3):
        g.cizgi_px(g.X(x), g.Y(y0), g.X(x), g.Y(y1), GRI, 1, True)
        g.nokta(x, f(x), TURUNCU)
    g.yazi(-1, 0, '−1', LACIVERT, 12, 'end', dx=-3, dy=15); g.yazi(3, 0, '3', LACIVERT, 12, 'start', dx=4, dy=15)
    g.yazi(4.8, f(4.8), ad, renk, 14, 'start', dx=6)
    return g.svg().replace('>y</text>', f'>{ad}</text>')
_y = [_c(x) for x in (-2.6, -1, 3, 4.8)]
M4 = mantik_sayfa(3, B4, not_('f(x) = (x³ − 3x² − 9x + 2)/6 için f′ = (x + 1)(x − 3)/2. Üç adım: türev al, kök bul, işarete bak.')
    + '<div>' + _serit(_c, min(_y) - .5, max(_y) + .7, 24, 'f', MAVI) + _serit(_cp, -2.6, max(_cp(-2.6), _cp(4.8)) + .5, 17, 'f′', KIRMIZI) + '</div>'
    + '<table class="tb" style="font-size:13px"><tr><th>x</th><td>x &lt; −1</td><td>(−1, 3)</td><td>x &gt; 3</td></tr><tr><th>f′</th><td>+</td><td>−</td><td>+</td></tr><tr><th>f</th><td>artar ↗</td><td>azalır ↘</td><td>artar ↗</td></tr></table>',
    ust=formul('Artan: f′ ≥ 0 (tek tek sıfır olabilir)', 'f′ = ax² + bx + c: a &gt; 0, Δ ≤ 0').replace('class="formul"', 'class="formul" style="font-size:14px"'))
assert [a for a in range(-20, 21) if 4 * a * a - 4 * (a + 2) <= 0] == [-1, 0, 1, 2]
A4 = ayt('her yerde artan', f"f(x) = {kesir('x³', 3)} − ax² + (a + 2)x her yerde artan ise a’nın tam sayı değerleri toplamı kaçtır?",
    ('f′(x) = x² − 2ax + a + 2 ≥ 0 olmalı', 'Δ = 4a² − 4(a + 2) ≤ 0 → (a − 2)(a + 1) ≤ 0', 'a = −1, 0, 1, 2 → toplam <b class="cv">2</b>'))

# 5. yerel ekstremum: işaret değişimi
def _t5(f, egim):
    g = Graf(-2.2, 2.6, -1.9, 2.6, 36, 36, pay=12)
    g.egri(f, -1.5, 1.5, MAVI, 2.8)
    for x in (-1, 0, 1):
        m = T(f, x)
        renk = TURUNCU if abs(m) < 1e-6 else (YESIL if m > 0 else KIRMIZI)
        d = .45 / max(1, abs(m) * .8)
        g.parca((x - d, f(x) - m * d), (x + d, f(x) + m * d), renk, 3.4)
        g.nokta(x, f(x), renk)
    return g.svg()
M5 = mantik_sayfa(4, B5, izgara(3, kart('+ → 0 → −', _t5(lambda x: 1.6 - x * x, 0), '<b>yerel maksimum</b>'),
    kart('− → 0 → +', _t5(lambda x: x * x - .4, 0), '<b>yerel minimum</b>'), kart('+ → 0 → +', _t5(lambda x: x ** 3 / 2, 0), '<b>ekstremum değil</b>'))
    .replace('gap:8px', 'gap:4px') + not_('Kısa çizgiler teğet: yeşil artı eğim, turuncu sıfır, kırmızı eksi eğim.'))
_e = lambda x: x ** 3 - 3 * x * x - 9 * x + 5
assert yakin(T(_e, -1), 0) and yakin(T(_e, 3), 0) and _e(-1) == 10 and _e(3) == -22
A5 = ayt('katsayıları bul', 'f(x) = x³ + ax² + bx + c’nin yerel maks. noktası x = −1, yerel min. noktası x = 3 ve maks. değeri 10’dur. Min. değeri kaçtır?',
    ('f′ = 3(x + 1)(x − 3) = 3x² − 6x − 9 → a = −3, b = −9', 'f(−1) = 5 + c = 10 → c = 5', 'f(3) = 27 − 27 − 27 + 5 = <b class="cv">−22</b>'))

# 6. f′ grafiği -> f
_fp = lambda x: (x + 1) * (x - 2) ** 2 / 4
_F = lambda x: (x ** 4 / 4 - x ** 3 + 4 * x) / 4
assert all(yakin(T(_F, x), _fp(x)) for x in (-2, 0, 3))
def _alt(f, y0, y1, by, ad, renk):
    g = Graf(-2.6, 4.6, y0, y1, 56, by, pay=14)
    for a, b, z in ((-1.7, -1, '#fdecec'), (-1, 3.6, '#eaf8f0')):
        g.g.insert(0, f'<rect x="{g.X(a)}" y="{g.Y(y1)}" width="{g.X(b) - g.X(a)}" height="{g.Y(y0) - g.Y(y1)}" fill="{z}"/>')
    g.egri(f, -1.7, 3.6, renk, 2.6)
    for x in (-1, 2):
        g.cizgi_px(g.X(x), g.Y(y0), g.X(x), g.Y(y1), GRI, 1, True)
        g.nokta(x, f(x), TURUNCU)
    g.yazi(-1, 0, '−1', LACIVERT, 12, 'end', dx=-3, dy=15); g.yazi(2, 0, '2', LACIVERT, 12, 'start', dx=4, dy=15)
    g.yazi(3.6, f(3.6), ad, renk, 14, 'start', dx=6)
    return g.svg().replace('>y</text>', f'>{ad}</text>')
_yf = [_F(-1.7 + i * 5.3 / 100) for i in range(101)]
_yp = [_fp(-1.7 + i * 5.3 / 100) for i in range(101)]
M6 = mantik_sayfa(5, B6, not_('Üstte verilen f′, altta ondan çıkan f. Üstte işarete, altta yöne bak.')
    + '<div>' + _alt(_fp, min(_yp) - .3, max(_yp) + .5, 24, 'f′', KIRMIZI) + _alt(_F, min(_yf) - .3, max(_yf) + .4, 26, 'f', MAVI) + '</div>'
    + '<table class="tb" style="font-size:13px"><tr><th>x</th><td>x &lt; −1</td><td>−1</td><td>(−1, 2)</td><td>2</td><td>x &gt; 2</td></tr><tr><th>f′</th><td>−</td><td>0</td><td>+</td><td>0</td><td>+</td></tr>'
      '<tr><th>f</th><td>↘</td><td>min</td><td>↗</td><td>yatay teğet</td><td>↗</td></tr></table>',
    ust=formul('Kesip geçer: ekstremum var', 'Değip döner: ekstremum yok').replace('class="formul"', 'class="formul" style="font-size:14px"'))
_dg = ciz(-2.2, 3.4, -1.2, 4.4, 30, 17, dogrular=[((-1.8, -.8), (3, 4), MAVI)], noktalar=[(0, 1, MAVI), (2, 3, MAVI)], x_=(2,), y_=(1, 3),
          yazilar=[(3, 4, 'f′', MAVI, 'start', 5, 4)])
A6 = ayt('yeni fonksiyon kur', 'Doğru f′’ye aittir. g(x) = f(x) − 3x fonksiyonunun yerel minimum noktasının apsisi kaçtır?',
    ('Grafikten: f′(x) = x + 1', 'g′(x) = f′(x) − 3 = x − 2', 'g′ işareti x = 2’de − → +: <b class="cv">2</b>'), _dg)
import re as _re
G6 = _re.sub(r' width="([\d.]+)" height="([\d.]+)"', lambda m: f' width="{float(m[1]) * .72:g}" height="{float(m[2]) * .72:g}"', G6, count=1)
GRAFIK6 = f'<div style="display:flex;flex-direction:column;align-items:center">{G6}<b style="font-size:12.5px;color:var(--lacivert)">Örnek 1’in grafiği: y = f′(x)</b></div>'

# 7. yatay teğetler: eğriyi kaydır
_q = lambda x: x ** 3 - 3 * x
_g7 = ciz(-3, 3.4, -5, 5.2, 70, 27, [(lambda x: _q(x) + 2, -2, 2.1, YESIL), (_q, -2.1, 2.1, GRI), (lambda x: _q(x) - 2, -2.1, 2, TURUNCU)],
    noktalar=[(1, 0, YESIL), (-1, 0, TURUNCU)], x_=(), yazilar=[(1, 0, '1', LACIVERT, 'middle', 0, 18), (-1, 0, '−1', LACIVERT, 'middle', 0, -9),
    (2.1, _q(2.1) + 2 - .2, 'k = 2', YESIL, 'start', 6, 4), (2.1, _q(2.1), 'k = 0', GRI, 'start', 6, 4), (2, 0, 'k = −2', TURUNCU, 'start', 8, 14)])
M7 = mantik_sayfa(6, B7, not_('y = x³ − 3x + k: k eğriyi yalnız yukarı-aşağı kaydırır, yatay teğet yerleri (x = ±1) değişmez.') + _g7)
assert all(yakin(_q(x) + k, 0) for x, k in ((1, 2), (-1, -2)))
A7 = ayt('x eksenine teğet', 'y = x³ − 3x + k eğrisi x eksenine teğet ise k’nin alabileceği değerlerin çarpımı kaçtır?',
    ('Yatay teğet: 3x² − 3 = 0 → x = ±1', 'Değme noktası eksende: y(1) = k − 2 = 0, y(−1) = k + 2 = 0', 'k = ±2 → çarpım <b class="cv">−4</b>'))

# 8. teğet eğriler
def _t8(g_, alt_):
    return ciz(-.6, 2.8, -1, 4.6, 52, 30, [(_p, -.5, 2.1, MAVI), (g_, alt_[0], alt_[1], YESIL)], noktalar=[(1, 1, TURUNCU)], x_=(1,))
M8 = mantik_sayfa(7, B8, izgara(3, kart('Kesişir', _t8(lambda x: 2 - x, (-.2, 2.6)), 'değer eşit, eğim farklı'),
    kart('Paralel', _t8(lambda x: 2 * x + .2, (-.4, 2)), 'eğim eşit, değer farklı'), kart('Teğet', _t8(lambda x: 2 * x - 1, (.1, 2.4)), f'{VAR} <b>ikisi de eşit</b>'))
    .replace('gap:8px', 'gap:4px'))
assert 1 - 3 + 3 == 1 and 2 - 3 == -1
A8 = ayt('parabol ve hiperbol', f"f(x) = x² + ax + b ile g(x) = {kesir(1, 'x')} eğrileri x = 1’de teğet ise a · b kaçtır?",
    ('g(1) = 1, g′(1) = −1', 'f′(1) = 2 + a = −1 → a = −3', 'f(1) = 1 − 3 + b = 1 → b = 3. a · b = <b class="cv">−9</b>'))

for _j in (1, 2):
    _q_, _c_ = EK[5][2][_j]
    EK[5][2][_j] = (_q_.replace('Aynı grafiğe göre', 'Sen dene 1’deki grafiğe göre'), _c_)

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
B8 = (B8[0], 'Teğet Eğriler', 'Teğet eğrilerde değme noktasında hem değerler hem eğimler eşittir.') + tuple(B8[3:])
KUTULAR = [B1, B2, B3, B4, B5, B6, B7, B8]
_U = {1: B1[3], 2: B2[3], 3: formul('f′(x) = m', 'Paralel: m = m<sub>d</sub>', 'Dik: m · m<sub>d</sub> = −1', 'Doğru–parabol teğet: Δ = 0'),
      4: B4[3], 5: B5[3], 6: B6[3], 7: B7[3], 8: formul('f(a) = g(a) ve f′(a) = g′(a)', '(f²)′ = 2f · f′')}
_P = [
    tahta('f(x) = x², x = 3’teki teğet', ('f(3) = 9', 'nokta'), ('f′(x) = 2x, f′(3) = 6', 'eğim'), ('y − 9 = 6(x − 3)', 'nokta–eğim'), ('y = 6x − 9', 'teğet')),
    tahta('f(x) = x², x = 1’deki normal', ('nokta (1, 1)', ''), ('teğet eğimi f′(1) = 2', ''), (f"normal eğimi −{kesir(1, 2)}", 'çarpımları −1'), (f"y − 1 = −{kesir(1, 2)}(x − 1)", 'normal')),
    tahta('y = x² − 4x’in y = 2x’e paralel teğeti', ('2x − 4 = 2', 'f′(x) = m'), ('x = 3, y = −3', 'değme noktası'), ('y + 3 = 2(x − 3)', ''), ('y = 2x − 9', 'teğet')),
    tahta('f(x) = x³ − 3x', ('f′(x) = 3x² − 3 = 0', 'x = −1, x = 1'), ('x &lt; −1: f′ &gt; 0', 'artan'), ('−1 &lt; x &lt; 1: f′ &lt; 0', 'azalan'), ('x &gt; 1: f′ &gt; 0', 'artan')),
    tahta('Aynı fonksiyon: f(x) = x³ − 3x', ('x = −1: f′ + → −', 'yerel maks.'), ('f(−1) = 2', 'maks. değeri'), ('x = 1: f′ − → +', 'yerel min.'), ('f(1) = −2', 'min. değeri')),
    tahta('f′ grafiğine bakarken', ('f′ eksenin üstünde', 'f artan'), ('f′ eksenin altında', 'f azalan'), ('f′ ekseni keser', 'ekstremum var'), ('f′ eksene değip döner', 'ekstremum yok')),
    tahta('f(x) = x² − 6x + 9', ('f′(x) = 2x − 6 = 0', 'yatay teğet'), ('x = 3', ''), ('f(3) = 0', 'eğri x eksenine teğet')),
    tahta('y = x² ile y = 2x − 1, x = 1', ('1 = 2 · 1 − 1 = 1', 'değerler eşit'), ('2x → 2 ve 2', 'eğimler eşit'), ('x = 1’de teğetler', '')),
]
MANTIK = [tsayfa(i + 1, KUTULAR[i], EK[i][0], _P[i], _U[i + 1]) for i in range(8)]

SAYFALAR = []
for i in range(8):
    SAYFALAR += [MANTIK[i], soru_sayfa(i, KUTULAR[i], AYT_[i], GRAFIK6 if i == 5 else '')]
yaz(D, PID, 'Türev 2', 'Türev 2 – Konu Özeti',
    ['Teğet', 'Normal', 'Eğimi verilen teğet', 'Artan–azalan', 'Yerel ekstremum', 'f′ grafiği', 'Yatay teğetler', 'Teğet eğriler'],
    '', 'TÜREV 2', [[s] for s in SAYFALAR])
