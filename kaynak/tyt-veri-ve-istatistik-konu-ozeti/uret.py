"""TYT Veri ve İstatistik konu özeti (mavi tema, 8 kutu, 4 sayfa). Kullanım: python3 uret.py  ->  konu-ozeti.html"""
import os, sys, math, itertools, statistics as st
from fractions import Fraction as F
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.dont_write_bytecode = True
from ayt_ozet import *
import ayt_ozet

PID = 'tyt-veri-ve-istatistik-konu-ozeti'
ayt_ozet.CSS += '''.formul{font-size:15.5px;line-height:21px;padding:3px 12px}
.ust-k{padding:3px 10px;gap:3px}.h p{margin-bottom:3px}
.rad{align-items:stretch;vertical-align:middle}
.rad::before{content:"";width:11px;background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 10 20' preserveAspectRatio='none'%3E%3Cpath d='M0 13L2.5 11.5L5.5 19L10 .5' fill='none' stroke='%230b1a7a' stroke-width='1.5' vector-effect='non-scaling-stroke'/%3E%3C/svg%3E") no-repeat;background-size:100% 100%}
.rad>span{margin-left:-1px}'''


def rk(x):
    return f'<span>{x}</span>'


def T(x, y, m, renk=LACIVERT, boy=14, hiza='middle'):
    return (f'<text x="{x:g}" y="{y:g}" text-anchor="{hiza}" font-family="DejaVu Sans" font-size="{boy}" '
            f'font-weight="700" fill="{renk}">{m}</text>')


def L(a, b, c, d, renk='#222', k=1.3, kesik=False):
    ek = ' stroke-dasharray="5 4"' if kesik else ''
    return f'<line x1="{a:g}" y1="{b:g}" x2="{c:g}" y2="{d:g}" stroke="{renk}" stroke-width="{k}"{ek}/>'


def R(x, y, w, h, dolgu, cerceve=LACIVERT, k=1.2, r=0):
    return (f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{r}" fill="{dolgu}" '
            f'stroke="{cerceve}" stroke-width="{k}"/>')


def C(x, y, r, dolgu):
    return f'<circle cx="{x:g}" cy="{y:g}" r="{r}" fill="{dolgu}"/>'


def S(w, h, g):
    return f'<svg class="graf" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{"".join(g)}</svg>'


def virg(x):
    return f'{x:g}'.replace('.', ',')


def ceyrek(v):
    v = sorted(v); n = len(v)
    return st.median(v[:n // 2]), st.median(v), st.median(v[(n + 1) // 2:])


# ================= 1. Aritmetik ortalama =================
veri = [2, 9, 4, 7, 8]; ort = st.mean(veri); assert ort == 6
g = []
Y = lambda v: 86 - 8 * v
for i, v in enumerate(veri):
    x = 70 + i * 70
    g.append(R(x, Y(v), 40, 8 * v, '#c9d3f7'))
    g.append(T(x + 20, 103, v, boy=15))
g.append(L(55, 86, 425, 86))
g.append(L(55, Y(ort), 425, Y(ort), TURUNCU, 2.2, True))
g.append(T(434, Y(ort) + 5, f'ortalama = {ort}', TURUNCU, 14, 'start'))
g.append(T(434, 103, 'toplam = 30', LACIVERT, 14, 'start'))
G1 = S(580, 108, g)
o1 = [F(a) for a in (7, 10, 13)]                      # ortalaması 10 olan örnek üçlü
assert st.mean(o1) == 10 and st.mean([o1[0] + 4, o1[1] - 1, o1[2] + 9]) == 14
assert [e for e in range(1, 100) if F(14 * 162 + e * 174, 14 + e) == 166] == [7]
assert F(5 * 6 + 6, 6) == 6
B1 = kutu(1, 'Aritmetik Ortalama', 'Ortalama, toplamın veri sayısına bölümüdür; toplam = ortalama × veri sayısı.',
    G1 + formul(rk(f"x̄ = {kesir('x₁ + x₂ + … + xₙ', 'n')}"),
                rk(f"Ağırlıklı: x̄ = {kesir('a₁·x₁ + … + aₖ·xₖ', 'a₁ + … + aₖ')}")),
    ornek(1, 'a, b, c sayılarının ortalaması 10 ise a&nbsp;+&nbsp;4, b&nbsp;−&nbsp;1, c&nbsp;+&nbsp;9 sayılarının ortalaması kaçtır?',
          ['Toplam 30 + 4 − 1 + 9 = 42 olur.', '42 ÷ 3'], '14'),
    ornek(2, 'Bir grupta boy ortalaması kızlarda 162, erkeklerde 174, tüm grupta 166 cm’dir. 14 kız varsa kaç erkek vardır?',
          ['14 · 162 + 174e = 166 · (14 + e)', '8e = 56'], '7 erkek'),
    hata('Ortalaması 6 olan 5 sayıya 6 eklenirse', 'ortalama artar', 'ortalama 6 kalır'))

# ================= 2. Medyan ve mod =================
def kartlar(x0, y, v, vurgu):
    g = []
    for i, n in enumerate(v):
        x = x0 + i * 46
        a = i in vurgu
        g.append(R(x, y, 38, 34, '#fdebd8' if a else '#eef1ff', TURUNCU if a else '#9fb0ee', 1.8, 6))
        g.append(T(x + 19, y + 23, n, TURUNCU if a else LACIVERT, 17))
    return g

tek, cift = [2, 5, 6, 9, 13], [1, 3, 4, 8, 10, 10]
assert st.median(tek) == 6 and st.median(cift) == 6 and st.multimode(cift) == [10]
g = [T(113, 15, 'Tek sayıda veri')] + kartlar(2, 25, tek, {2}) + [T(113, 82, 'medyan = 6', TURUNCU)]
g += [T(456, 15, 'Çift sayıda veri')] + kartlar(322, 25, cift, {2, 3})
g += [T(456, 82, 'medyan = (4 + 8) ÷ 2 = 6', TURUNCU), L(506, 65, 590, 65, MAVI, 2.5),
      T(548, 102, 'mod = 10', MAVI)]
G2 = S(600, 107, g)
assert [x for x in range(5, 12) if st.median([3, 5, x, 11, 14, 20]) == 9] == [7]
en = max(max(c) for c in itertools.combinations_with_replacement(range(1, 32), 5)
         if sum(c) == 35 and c[2] == 6 and st.multimode(c) == [4])
assert en == 14
assert st.median([8, 2, 5]) == 5
B2 = kutu(2, 'Medyan ve Mod', 'Sıralanmış verinin ortası medyan, en çok tekrar eden değeri moddur.',
    G2 + formul(rk('Hiçbir değer tekrar etmiyorsa mod yoktur; birden çok mod olabilir.')),
    ornek(1, 'Küçükten büyüğe sıralı 3, 5, x, 11, 14, 20 verilerinin medyanı 9 ise x kaçtır?',
          [f"{kesir('x + 11', 2)} = 9"], 'x = 7'),
    ornek(2, 'Beş pozitif tam sayının tek modu 4, medyanı 6, ortalaması 7’dir. En büyük sayı en çok kaçtır?',
          ['4, 4, 6, a, b ve a + b = 21, 6 &lt; a &lt; b', 'En küçük a = 7 için b = 14'], '14'),
    hata('8, 2, 5 verilerinin medyanı', '2 (ortada duran)', '5 (sıralayınca)'))

# ================= 3. Açıklık ve çeyrekler =================
v = [3, 4, 6, 7, 10, 12, 13, 15, 18]
q1, q2, q3 = ceyrek(v); assert (q1, q2, q3) == (5, 10, 14) and q3 - q1 == 9 and max(v) - min(v) == 15
X = lambda a: 50 + (a - 3) * 36
g = [L(30, 92, 610, 92)]
for a in v:
    g += [C(X(a), 92, 6.5, TURUNCU if a == q2 else MAVI), T(X(a), 114, a, '#222', 13)]
for a, ad in ((q1, 'Q₁ = 5'), (q2, 'Q₂ = 10'), (q3, 'Q₃ = 14')):
    g += [L(X(a), 58, X(a), 82, TURUNCU, 2), T(X(a), 51, ad, TURUNCU)]
g += [L(X(q1), 70, X(q2), 70, TURUNCU, 1.2, True), L(X(q2), 70, X(q3), 70, TURUNCU, 1.2, True)]
def ayrac(a, b, y, ad, yy):
    return [L(X(a), y, X(b), y, LACIVERT, 2), L(X(a), y - 6, X(a), y + 6, LACIVERT, 2),
            L(X(b), y - 6, X(b), y + 6, LACIVERT, 2), T((X(a) + X(b)) / 2, yy, ad)]
g += ayrac(q1, q3, 27, 'çeyrekler açıklığı = 14 − 5 = 9', 16)
g += ayrac(3, 18, 136, 'açıklık = 18 − 3 = 15', 161)
G3 = S(640, 168, g)
c = [(a, b) for a in range(7, 13) for b in range(15, 23)
     if ceyrek([4, 7, a, 12, 15, b, 22, 26])[0::2] == (8, 19)]
assert c == [(9, 16)] and sum(c[0]) == 25
xs = [x for x in range(-100, 200) if max(8, 15, 11, x, 20) - min(8, 15, 11, x, 20) == 18]
assert xs == [2, 26] and sum(xs) == 28
assert ceyrek([1, 4, 5, 8, 9])[0] == 2.5
B3 = kutu(3, 'Açıklık ve Çeyrekler', 'Q₁ alt yarının, Q₃ üst yarının medyanıdır; veri sayısı tekse medyan yarılara katılmaz.',
    G3 + formul(rk('Açıklık = en büyük − en küçük'), rk('ÇA = Q₃ − Q₁')),
    ornek(1, 'Sıralı 4, 7, a, 12, 15, b, 22, 26 verilerinde Q₁ = 8 ve Q₃ = 19 ise a + b kaçtır?',
          ['(7 + a) ÷ 2 = 8, (b + 22) ÷ 2 = 19', 'a = 9, b = 16'], '25'),
    ornek(2, '8, 15, 11, x, 20 verilerinin açıklığı 18 ise x’in alabileceği değerlerin toplamı kaçtır?',
          ['x − 8 = 18 veya 20 − x = 18', 'x = 26 veya x = 2'], '28'),
    hata('1, 4, 5, 8, 9 için Q₁', '4 (5’i yarıya katmak)', '(1 + 4) ÷ 2 = 2,5'))

# ================= 4. Kutu grafiği =================
mn, k1, k2, k3, mx = 12, 20, 32, 38, 52
X = lambda a: 40 + (a - 10) * 560 / 45
g = [L(X(mn), 62, X(k1), 62, LACIVERT, 2), L(X(k3), 62, X(mx), 62, LACIVERT, 2),
     L(X(mn), 46, X(mn), 78, LACIVERT, 2), L(X(mx), 46, X(mx), 78, LACIVERT, 2),
     R(X(k1), 36, X(k3) - X(k1), 52, '#c9d3f7', LACIVERT, 2), L(X(k2), 36, X(k2), 88, TURUNCU, 3.2)]
for a, ad in ((mn, 'en küçük'), (k1, 'Q₁'), (k2, 'medyan'), (k3, 'Q₃'), (mx, 'en büyük')):
    g.append(T(X(a), 24, ad, TURUNCU if a == k2 else LACIVERT))
for a, b in ((mn, k1), (k1, k2), (k2, k3), (k3, mx)):
    g.append(T((X(a) + X(b)) / 2, 108, '%25', MAVI, 13))
g.append(L(25, 130, 615, 130))
for a in (mn, k1, k2, k3, mx):
    g += [L(X(a), 125, X(a), 135), T(X(a), 153, a, '#222', 13)]
G4 = S(640, 160, g)
assert 15 + 60 == 75 and [q for q in range(30, 76) if q - 30 == 25] == [55]
genis = {(mn, k1): k1 - mn, (k1, k2): k2 - k1, (k2, k3): k3 - k2, (k3, mx): mx - k3}
assert max(genis, key=genis.get) == (38, 52) and genis[(38, 52)] == 14
B4 = kutu(4, 'Kutu Grafiği', 'Beş değerle çizilir ve veriyi yaklaşık %25’lik dört parçaya ayırır.',
    G4 + formul(rk('Kutu: Q₁’den Q₃’e (ortadaki yaklaşık %50)'), rk('Kutunun boyu = ÇA')),
    ornek(1, 'En küçük değeri 15, açıklığı 60, Q₁’i 30, çeyrekler açıklığı 25 olan verinin en büyük değeri ve Q₃’ü kaçtır?',
          ['En büyük = 15 + 60', 'Q₃ = 30 + 25'], '75 ve 55'),
    ornek(2, 'Yukarıdaki grafikte hangi %25’lik parça en geniş aralığa yayılmıştır?',
          ['Uzunluklar: 8, 12, 6, 14', 'En uzun parça: 52 − 38 = 14'], '38 – 52 arası'),
    hata('Kutudaki bir parça daha uzunsa', 'orada daha çok veri var', 'veriler daha yayılmış'))

# ================= 5. Standart sapma =================
A, Bv = [9, 10, 11], [4, 10, 16]
assert st.mean(A) == st.mean(Bv) == 10 and st.stdev(A) == 1 and st.stdev(Bv) == 6
X = lambda a: 130 + (a - 4) * 38
g = []
for y, d, renk, ad in ((28, A, YESIL, 'A: σ = 1'), (72, Bv, KIRMIZI, 'B: σ = 6')):
    g += [T(8, y + 5, ad, renk, 15, 'start'), L(115, y, 600, y, '#b9c4f2', 1.5)]
    g += [C(X(a), y, 8, renk) for a in d]
g += [L(X(10), 8, X(10), 104, TURUNCU, 1.8, True), L(115, 104, 600, 104)]
for a in range(4, 17, 2):
    g += [L(X(a), 100, X(a), 108), T(X(a), 126, a, '#222', 13)]
g.append(T(X(10), 148, 'ortalama = 10', TURUNCU, 13))
G5 = S(610, 154, g)
assert [m for m in range(1, 43) if st.pstdev([m] * 6) == 0 and 6 * m == 42] == [7]
d = [c for c in itertools.combinations_with_replacement(range(-20, 41), 3)
     if sum(c) == 24 and 8 in c and yakin(st.stdev(c), 5)]
assert d == [(3, 8, 13)]
assert yakin(st.stdev([3 * a for a in (1, 5, 9)]), 3 * st.stdev([1, 5, 9]))
assert yakin(st.stdev([a + 5 for a in (1, 5, 9)]), 4) and st.stdev([1, 5, 9]) == 4
B5 = kutu(5, 'Standart Sapma', 'Veriler ortalamadan uzaklaştıkça standart sapma (σ) büyür, tutarlılık azalır.',
    G5 + formul(rk(f"n ≥ 2 için σ = {kok(kesir('(x₁ − x̄)² + … + (xₙ − x̄)²', 'n − 1'))}"),
                rk('k &gt; 0 ile çarpılan verilerde<br>σ de k katı olur.')),
    ornek(1, 'Toplamı 42 olan 6 sayının standart sapması 0 ise medyanı kaçtır?',
          ['σ = 0: sayıların hepsi eşittir.', '42 ÷ 6'], '7'),
    ornek(2, 'Ortalaması 8, standart sapması 5 olan üç sayıdan biri 8’dir. En büyüğü kaçtır?',
          ['Sayılar 8 − d, 8, 8 + d (d &gt; 0)', f"σ = {kok(kesir('d² + d² + 0', 2))} = d = 5"], '13'),
    hata('σ = 4 iken her veriye 5 eklenirse', 'σ = 9', 'σ = 4 (değişmez)'))

# ================= 6. Sütun, çizgi, resim =================
g = []
Y = lambda a: 140 - 2 * a
def eksen(x0, x1, deger):
    e = [L(x0, 140, x1, 140), L(x0, 140, x0, 24)]
    for a in deger:
        e += [L(x0 - 4, Y(a), x0, Y(a)), T(x0 - 7, Y(a) + 4, a, '#222', 11, 'end')]
    return e
g += eksen(30, 184, (0, 15, 30, 45))
for i, (ad, a) in enumerate((('A', 30), ('B', 45), ('C', 15))):
    x = 45 + i * 46
    g += [R(x, Y(a), 28, 2 * a, '#c9d3f7'), T(x + 14, 158, ad)]
g.append(T(107, 178, 'Sütun: karşılaştırır', MAVI, 13))
aylik = [20, 35, 30, 50]
g += eksen(230, 390, (0, 20, 35, 50))
P = [(252 + i * 40, Y(a)) for i, a in enumerate(aylik)]
g.append('<path d="M' + 'L'.join(f'{x} {y}' for x, y in P) + f'" fill="none" stroke="{MAVI}" stroke-width="2.6"/>')
for i, (x, y) in enumerate(P):
    g += [C(x, y, 4.5, MAVI), T(x, 158, i + 1)]
g += [T(P[2][0], P[2][1] + 20, '30', '#222', 11), T(310, 178, 'Çizgi: değişimi gösterir', MAVI, 13)]
g.append(T(248, 16, 'satış', '#222', 11))
simge = {'Pzt': 3, 'Salı': 4.5}
for j, (ad, n) in enumerate(simge.items()):
    y = 52 + j * 36
    g.append(T(415, y + 5, ad, LACIVERT, 13, 'start'))
    for i in range(int(n)):
        g.append(C(466 + i * 28, y, 11, MAVI))
    if n % 1:
        x = 466 + int(n) * 28
        g.append(f'<path d="M{x} {y-11}a11 11 0 0 0 0 22z" fill="{MAVI}"/>')
g += [C(470, 126, 11, MAVI), T(488, 131, '= 12 kitap', '#222', 13, 'start'),
      T(515, 178, 'Resim: simgeyle sayar', MAVI, 13)]
G6 = S(640, 186, g)
assert F(aylik[-1] - aylik[0], aylik[0]) * 100 == 150
assert F(int(simge['Salı'] * 12), int(simge['Pzt'] * 12)) == F(3, 2) and F(50 - 40, 40) * 100 == 25
B6 = kutu(6, 'Sütun, Çizgi, Resim Grafiği', 'Önce eksenleri ya da anahtarı oku, sonra değerleri karşılaştır.',
    G6 + formul(rk(f"Artış yüzdesi = {kesir('yeni − eski', 'eski')} · 100 (eski &gt; 0)")),
    ornek(1, 'Çizgi grafiğinde satış 1. aydan 4. aya yüzde kaç artmıştır?',
          [f"20’den 50’ye: {kesir('50 − 20', 20)} · 100"], '%150'),
    ornek(2, 'Resim grafiğinde salı günü okunan kitap, pazartesinin kaç katıdır?',
          ['Simge sayıları: 4,5 ve 3', '4,5 ÷ 3'], '1,5 katı'),
    hata('40’tan 50’ye artış yüzdesi', f"{kesir(10, 50)}: %20", f"{kesir(10, 40)}: %25"))

# ================= 7. Daire grafiği =================
acilar = [('A', 144, '#1e3fd8'), ('B', 90, '#6f86e8'), ('C', 72, '#d96a05'), ('D', 54, '#0b1a7a')]
assert sum(a for _, a, _ in acilar) == 360
cx, cy, r, bas, g = 100, 96, 92, 0, []
nok = lambda t, rr: (round(cx + rr * math.sin(math.radians(t)), 2), round(cy - rr * math.cos(math.radians(t)), 2))
for i, (ad, a, renk) in enumerate(acilar):
    p, q = nok(bas, r), nok(bas + a, r)
    g.append(f'<path d="M{cx} {cy}L{p[0]} {p[1]}A{r} {r} 0 0 1 {q[0]} {q[1]}Z" fill="{renk}" stroke="#fff" stroke-width="2"/>')
    m = nok(bas + a / 2, r * .63)
    g.append(T(m[0], m[1] + 5, f'{a}°', '#fff', 14))
    y = 42 + i * 34
    g += [R(215, y, 18, 18, renk, renk), T(242, y + 14, f'{ad}: %{a * 100 // 360}', LACIVERT, 15, 'start')]
    bas += a
G7 = S(320, 192, g)
assert [n for n in range(1, 2000) if F(144 - 90, 360) * n == 27] == [180]
u = [F(k * 360, 12) for k in (3, 4, 5)]; assert max(u) - min(u) == 60
assert F(72, 360) * 90 == 18
B7 = kutu(7, 'Daire Grafiği', 'Dilimin merkez açısı, parçanın bütüne oranıyla 360°’nin çarpımıdır.',
    f'<div class="yandan">{G7}{formul(rk("Açı = " + kesir("parça", "bütün") + " · 360°"), rk("%1 ↔ 3,6°"), rk("Açıların toplamı 360°"))}</div>',
    ornek(1, 'Yukarıdaki grafikte A dilimindekiler B dilimindekilerden 27 kişi fazladır. Toplam kaç kişi vardır?',
          ['144° − 90° = 54° → 27 kişi', '360° → 27 · 360 ÷ 54'], '180 kişi'),
    ornek(2, 'Üç dilimli bir grafikte merkez açılar 3, 4, 5 ile orantılıdır. En büyük ve en küçük açının farkı kaçtır?',
          ['3k + 4k + 5k = 360°, k = 30°', '5k − 3k = 2k'], '60°'),
    hata('90 kişilik grupta 72°’lik dilim', '72 kişi', '18 kişi'))

# ================= 8. Histogram ve dal–yaprak =================
sik = [4, 7, 9, 5]
assert sum(sik) == 25
g = []
Y = lambda a: 160 - 14 * a
g += [L(46, 160, 330, 160), L(46, 160, 46, 18)]
for a in sik:
    g += [L(46, Y(a), 62, Y(a), GRI, 1, True), T(39, Y(a) + 4, a, '#222', 12, 'end')]
for i, a in enumerate(sik):
    g.append(R(62 + i * 62, Y(a), 62, 14 * a, '#c9d3f7'))
    if i:
        g.append(L(46, Y(a), 62 + i * 62, Y(a), GRI, 1, True))
for i in range(5):
    g.append(T(62 + i * 62, 178, 20 + 10 * i, '#222', 12))
g += [T(46, 11, 'kişi', '#222', 12), T(190, 198, 'süre (dk)', '#222', 12)]
dal = {1: [3, 6, 9], 2: [0, 4, 4, 8], 3: [1, 5]}
dv = [10 * d + y for d, ys in dal.items() for y in ys]
g += [R(395, 36, 70, 30, '#dfe5fb'), R(465, 36, 150, 30, '#dfe5fb'), T(430, 56, 'Dal'), T(540, 56, 'Yaprak')]
for i, (d_, ys) in enumerate(dal.items()):
    y = 66 + i * 30
    g += [R(395, y, 70, 30, '#fff'), R(465, y, 150, 30, '#fff'), T(430, y + 20, d_, TURUNCU, 15),
          T(480, y + 20, '&#160;&#160;'.join(map(str, ys)), LACIVERT, 15, 'start')]
g.append(T(505, 180, '2 | 4 → 24', '#222', 13))
G8 = S(630, 204, g)
kume = list(itertools.accumulate(sik)); assert next(i for i, t in enumerate(kume) if t >= (25 + 1) // 2) == 2
assert [x for x in range(36, 100) if max(dv + [x]) - min(dv + [x]) == 27] == [40]
B8 = kutu(8, 'Histogram ve Dal–Yaprak', 'Histogramda bitişik sütunlar aralıkları, dal–yaprakta her yaprak bir veriyi gösterir.',
    G8 + formul(rk('[20, 30): 20 dahil, 30 hariç'), rk('Grup genişliği burada 10')),
    ornek(1, 'Histogramdaki 25 kişinin sürelerinin medyanı hangi aralıktadır?',
          ['Medyan 13. veridir.', 'Birikimli sayılar: 4, 11, 20'], '[40, 50)'),
    ornek(2, 'Dal–yapraktaki verilere 35’ten büyük bir sayı eklenince açıklık 27 oluyor. Eklenen sayı kaçtır?',
          ['En küçük veri 13', 'x − 13 = 27'], '40'),
    hata('2 | 0 4 4 8 satırı', '3 veri (4’ü bir kez say)', '4 veri'))

U = 'Veri ve İstatistik'
yaz(D, PID, U, f'{U} – Konu Özeti',
    ['Ortalama', 'Medyan ve mod', 'Çeyrekler', 'Kutu grafiği', 'Standart sapma', 'Grafikler',
     'Daire grafiği', 'Histogram'],
    '', 'VERİ VE İSTATİSTİK', [[B1, B2], [B3, B4], [B5, B6], [B7, B8]], sinav='TYT')
