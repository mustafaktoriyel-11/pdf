"""AYT Türev 2 konu özeti (mavi tema, 8 kutu, 4 sayfa). Kullanım: python3 uret.py  ->  konu-ozeti.html"""
import os, sys, math
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.dont_write_bytecode = True
from ayt_ozet import *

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

yaz(D, PID, 'Türev 2', 'Türev 2 – Konu Özeti',
    ['Teğet', 'Normal', 'Eğimi verilen teğet', 'Artan–azalan', 'Yerel ekstremum',
     'f′ grafiği', 'Yatay teğetler', 'Teğet eğriler, en dik nokta'],
    '',
    'TÜREV 2', [[B1, B2], [B3, B4], [B5, B6], [B7, B8]])
