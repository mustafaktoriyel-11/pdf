"""AYT Türev 1 konu özeti (mavi tema, 8 konu, 8 sayfa: yeni düzen). Kullanım: python3 uret.py  ->  konu-ozeti.html"""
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


PID = 'ayt-turev-1-konu-ozeti'
T = turev

# ================= 1. Türevin tanımı =================
f1 = lambda x: x * x / 4 + .5
g = Graf(-.6, 6.2, -.8, 7.4, 40, 14)
g.egri(f1, -.6, 5.2)
a, ah = 2, 4.4
m_t = a / 2                                            # teğet eğimi
m_k = (f1(ah) - f1(a)) / (ah - a)                      # kiriş eğimi
assert yakin(T(f1, a), m_t)
g.parca((.5, f1(a) + m_t * (.5 - a)), (5, f1(a) + m_t * (5 - a)), TURUNCU, 2)
g.parca((1, f1(a) + m_k * (1 - a)), (5, f1(a) + m_k * (5 - a)), GRI, 1.6, True)
for x, ad in ((a, 'a'), (ah, 'a + h')):
    g.kilavuz(x, f1(x)); g.isaret_x(x, ad); g.nokta(x, f1(x))
g.yazi(5, f1(a) + m_t * 3, 'teğet', TURUNCU, dx=8, dy=14, hiza='start')
g.yazi(5, f1(a) + m_k * 3, 'kiriş', GRI, dx=8, dy=2, hiza='start')
G1 = g.svg()

fa = lambda x: x * x - 5 * x
assert all(yakin(T(fa, x), 2 * x - 5) for x in (-2, 0, 3))
fo = lambda x: x ** 3 / 9 - x / 1          # f'(3) = 2 olan herhangi bir fonksiyon
h = 1e-6; assert yakin(T(fo, 3), 2) and yakin((fo(3 + 4 * h) - fo(3)) / h, 8)
assert yakin(T(lambda x: x * x, 5), 10)
B1 = kutu(1, 'Türevin Tanımı', 'h sıfıra yaklaşırken kiriş teğete dönüşür: türev, teğetin eğimidir.',
    yandan((f"f′(a) = {lim('h→0')} {kesir('f(a+h) − f(a)', 'h')}",
            f"f′(a) = {lim('x→a')} {kesir('f(x) − f(a)', 'x − a')}"), G1),
    ornek(1, f"f′(3) = 2 ise {lim('h→0')} {kesir('f(3+4h) − f(3)', 'h')} limiti kaçtır?",
          [f"Payda da 4h olmalı: 4 · {kesir('f(3+4h) − f(3)', '4h')}", '4 · f′(3) = 4 · 2'], '8'),
    ornek(2, 'f(x) = x² − 5x’in türevini tanımdan bul.',
          [kesir('f(x+h) − f(x)', 'h') + ' = 2x + h − 5', 'h → 0 için h terimi sıfıra gider.'], 'f′(x) = 2x − 5'),
    hata('f(x) = x² için f′(5)', 'f(5) = 25, türevi 0', 'f′(x) = 2x, f′(5) = 10'))

# ================= 2. Anlık değişim hızı =================
s = lambda t: t ** 3 - 6 * t ** 2 + 20 * t
v = lambda t: 3 * t * t - 12 * t + 20
assert yakin(T(s, 2), v(2)) and yakin(T(v, 2), 0, 1e-3) and v(2) == 8
V = lambda t: t * t - 40 * t + 400
assert yakin(T(V, 4), -32)
assert yakin(T(lambda t: t * t, 5), 10) and (25 - 0) / 5 == 5
p = lambda t: t * t / 4
g = Graf(-.3, 7.3, -.8, 9.6, 38, 10.5)
g.egri(p, 0, 6)
a, b = 2, 6
g.parca((a, p(a)), (b, p(b)), GRI, 1.6, True)
m = T(p, 4); assert yakin(m, (p(b) - p(a)) / (b - a))
g.parca((2.2, p(4) + m * (2.2 - 4)), (5.8, p(4) + m * (5.8 - 4)), TURUNCU, 2)
for t in (2, 4, 6):
    g.kilavuz(t, p(t)); g.isaret_x(t); g.nokta(t, p(t), TURUNCU if t == 4 else MAVI)
g.yazi(4.3, 7.8, 'kiriş (ortalama)', GRI, 12, 'end')
g.yazi(4.5, 2.4, 'teğet (anlık)', TURUNCU, 12, 'start')
G2 = g.svg().replace('>x</text>', '>t</text>').replace('>y</text>', '>s</text>')
B2 = kutu(2, 'Anlık Değişim Hızı', '“Anlık hız”, “değişim hızı” görürsen türev al.',
    yandan((f"Ortalama = {kesir('s(b) − s(a)', 'b − a')}", 'Hız: v(t) = s′(t)', 'İvme: a(t) = v′(t)'), G2),
    ornek(1, 's(t) = t³ − 6t² + 20t (m) ise ivmenin sıfır olduğu anda hız kaç m/sn’dir?',
          ['v(t) = 3t² − 12t + 20', 'a(t) = 6t − 12 = 0, t = 2'], 'v(2) = 8 m/sn'),
    ornek(2, 'Tankta V(t) = t² − 40t + 400 litre su var (t dakika, t ≤ 20). t = 4’te su hangi hızla azalır?',
          ['V′(t) = 2t − 40', 'V′(4) = −32 (eksi: azalıyor)'], '32 L/dk'),
    hata('s(t) = t², t = 5 anındaki hız', f"{kesir('s(5)', '5')} = 5", 's′(5) = 10'))

# ================= 3. Temel kurallar =================
tablo = ('<table class="tb"><tr><th>f(x)</th><td>c</td><td>xⁿ</td><td>c · g(x)</td><td>g(x) ∓ k(x)</td>'
         f"<td>{kok('x')}</td><td>{kesir(1, 'x')}</td></tr>"
         '<tr><th>f′(x)</th><td><b>0</b></td><td><b>n·xⁿ⁻¹</b></td><td><b>c · g′(x)</b></td><td><b>g′(x) ∓ k′(x)</b></td>'
         f"<td><b>{kesir(1, '2' + kok('x'))}</b></td><td><b>−{kesir(1, 'x²')}</b></td></tr></table>")
q = lambda x: x * x - 6 * x + 1
assert yakin(T(q, 4), 2) and q(4) == -7
r = lambda x: 8 * x ** .5 + 4 / x
assert yakin(T(r, 4), 7 / 4)
assert yakin(T(lambda x: x ** -3, 2), -3 / 2 ** 4)
B3 = kutu(3, 'Temel Türev Kuralları', 'Kök ve kesri üslü yaz: üs başa çarpan olarak iner, sonra 1 azalır.', tablo,
    ornek(1, 'y = x² − 6x + 1 eğrisinin hangi noktasındaki teğeti y = 2x + 5 doğrusuna paraleldir?',
          ['Paralel: eğimler eşit, y′ = 2', '2x − 6 = 2, x = 4'], '(4, −7)'),
    ornek(2, f"f(x) = 8{kok('x')} + {kesir(4, 'x')} için f′(4) kaçtır?",
          [f"f′(x) = {kesir(4, kok('x'))} − {kesir(4, 'x²')}", f"f′(4) = 2 − {kesir(1, 4)}"], kesir(7, 4)),
    hata(f"f(x) = {kesir(1, 'x³')} = x⁻³", f"f′(x) = {kesir(1, '3x²')}", f"f′(x) = −{kesir(3, 'x⁴')}"))

# ================= 4. Çarpım ve bölüm =================
fx = lambda x: x ** 3 - 1                      # f(2) = 7 olan herhangi bir fonksiyon
assert fx(2) == 7 and yakin(T(lambda x: (x - 2) * fx(x), 2), 7)
bl = lambda x: (x * x + 3) / (x - 1)
assert yakin(T(bl, 3), 0) and yakin(T(bl, -1), 0) and 3 + (-1) == 2
assert yakin(T(lambda x: x ** 2 * x ** 3, 2), 5 * 2 ** 4)
B4 = kutu(4, 'Çarpım ve Bölüm Kuralı', 'Çarpımda sırayla birinin türevini al; bölümde eksi işaretinin sırasını koru.',
    formul('(f · g)′ = f′·g + f·g′') + formul(f"({kesir('f', 'g')})′ = {kesir('f′·g − f·g′', 'g²')}"),
    ornek(1, 'f türevlenebilir, f(2) = 7 ve h(x) = (x − 2) · f(x) ise h′(2) kaçtır?',
          ['h′(x) = 1 · f(x) + (x − 2) · f′(x)', 'h′(2) = f(2) + 0'], '7'),
    ornek(2, f"f(x) = {kesir('x² + 3', 'x − 1')} için f′(x) = 0 yapan x değerlerinin toplamı kaçtır?",
          [f"f′(x) = {kesir('x² − 2x − 3', '(x − 1)²')}", 'x² − 2x − 3 = 0, x = 3 veya x = −1'], '2'),
    hata('(x² · x³)′', '2x · 3x² = 6x³', '2x·x³ + x²·3x² = 5x⁴'))

# ================= 5. Zincir kuralı =================
kk = lambda x: (3 * x * x - 4) ** (1 / 3)
assert yakin(T(kk, 2), 1)
F = lambda u: ((u - 3) / 2) ** 2 + 4 * (u - 3) / 2          # f(2x+3) = x² + 4x
assert all(yakin(F(2 * x + 3), x * x + 4 * x) for x in (0, 1, 5)) and yakin(T(F, 7), 4)
assert yakin(T(lambda x: (5 * x + 1) ** 3, 1), 15 * 36, 1e-2)
B5 = kutu(5, 'Zincir Kuralı', 'Dışın türevini al, içi aynen bırak, sonra için türeviyle çarp.',
    formul('[ f(g(x)) ]′ = f′(g(x)) · g′(x)') + formul('[ (g(x))ⁿ ]′ = n · (g(x))ⁿ⁻¹ · g′(x)',
        f"[ {kok('g(x)')} ]′ = {kesir('g′(x)', '2' + kok('g(x)'))}"),
    ornek(1, f"f(x) = {kok('3x² − 4', 3)} için f′(2) kaçtır?",
          [f"f′(x) = {kesir(1, 3)} (3x² − 4)<sup>−2/3</sup> · 6x", f"f′(2) = {kesir(1, 3)} · {kesir(1, 4)} · 12"], '1'),
    ornek(2, 'f(2x + 3) = x² + 4x ise f′(7) kaçtır?',
          ['İki tarafın türevi: 2 · f′(2x + 3) = 2x + 4', 'x = 2 için 2 · f′(7) = 8'], 'f′(7) = 4'),
    hata('[ (5x + 1)³ ]′', '3(5x + 1)²', '15(5x + 1)²'))

# ================= 6. Grafikte türev =================
c = lambda x: (x ** 3 / 3 - x * x / 2 - 6 * x) / 4
assert yakin(T(c, -2), 0) and yakin(T(c, 3), 0)
assert [n for n in range(-4, 6) if T(c, n) < -1e-6] == [-1, 0, 1, 2]
g = Graf(-4.4, 6.1, -3.9, 2.9, 24, 23)
g.egri(c, -4.2, 5.2)
for x in (-2, 3):
    g.kilavuz(x, c(x)); g.parca((x - 1, c(x)), (x + 1, c(x)), TURUNCU, 2.2); g.nokta(x, c(x))
g.isaret_x(-2); g.isaret_x(3, ust=True)
g.yazi(-2, c(-2), 'f′ = 0', TURUNCU, 12, dy=-9)
g.yazi(3, c(3), 'f′ = 0', TURUNCU, 12, dy=18)
g.yazi(-3.4, .7, 'f′ &gt; 0', YESIL, 12, 'end')
g.yazi(.9, -.7, 'f′ &lt; 0', KIRMIZI, 12, 'start')
g.yazi(4.6, -2.8, 'f′ &gt; 0', YESIL, 12, 'start')
Ga = g.svg()

P = [(-3, -1), (-1, 3), (1, 3), (4, -3)]
def pl(x):
    for (a, ya), (b, yb) in zip(P, P[1:]):
        if a <= x <= b: return ya + (yb - ya) * (x - a) / (b - a)
assert pl(2) == 1 and yakin(T(pl, 2), -2) and yakin(T(lambda x: pl(x) ** 2, 2), -4)
g = Graf(-3.6, 4.6, -3.5, 3.9, 25, 22)
for u, w in zip(P, P[1:]): g.parca(u, w)
for u in P: g.nokta(*u)
for x, y in P: g.kilavuz(x, y)
g.isaret_x(-3, ust=True); g.isaret_x(-1); g.isaret_x(1); g.isaret_x(4, ust=True)
g.yazi(0, 3, '3', '#222', 12, 'start', dx=7, dy=-7); g.isaret_y(-1, sag=True); g.isaret_y(-3)
g.cizgi_px(g.X(-1), g.Y(3), g.X(0), g.Y(3), GRI, 1, True)
g.cizgi_px(g.X(-3), g.Y(-1), g.X(0), g.Y(-1), GRI, 1, True)
g.cizgi_px(g.X(0), g.Y(-3), g.X(4), g.Y(-3), GRI, 1, True)
g.yazi(2.6, .4, 'f', MAVI, 14, 'start', egik=True)
Gb = g.svg()
B6 = kutu(6, 'Grafikte Türev', 'Grafik yükseliyorsa f′ pozitif, alçalıyorsa negatif, teğet yataysa sıfırdır.',
    yanyana((Ga, 'Grafik I: eğri'), (Gb, 'Grafik II: doğru parçalarında türev = eğim')),
    ornek(1, 'Grafik I’de −4 &lt; x &lt; 5 aralığında f′(x) &lt; 0 yapan kaç x tam sayısı vardır?',
          ['Grafik −2 ile 3 arasında alçalıyor.', 'x = −1, 0, 1, 2'], '4'),
    ornek(2, 'Grafik II’de g(x) = [f(x)]² ise g′(2) kaçtır?',
          ['Parça: f(2) = 1, f′(2) = −2', 'g′(2) = 2 · f(2) · f′(2)'], '−4'),
    hata('f′(x) &lt; 0 ne demek?', 'Grafik x ekseninin altında', 'Grafik alçalıyor'))

# ================= 7. Türevlenebilirlik =================
def kucuk(): return Graf(-2.6, 2.8, -.6, 3.2, 30, 24)
g = kucuk(); kir = lambda x: abs(x - .8) * 1.2 + .6
g.egri(lambda x: 1.2 * (.8 - x) + .6, -1.2, .8); g.egri(lambda x: 1.2 * (x - .8) + .6, .8, 2.6)
g.kilavuz(.8, .6); g.isaret_x(.8, 'a'); g.nokta(.8, .6); Gk = g.svg()
g = kucuk()
g.egri(lambda x: .35 * x + 1, -2.3, 1); g.egri(lambda x: .35 * x + 2.1, 1, 2.6)
g.kilavuz(1, 2.45); g.isaret_x(1, 'a'); g.nokta(1, 1.35); g.nokta(1, 2.45, bos=True); Gs = g.svg()
g = kucuk(); g.egri(lambda x: .3 * (x - .4) ** 2 + .9, -2.2, 2.6)
ya = .3 * (1.4 - .4) ** 2 + .9
g.parca((.2, ya - .6 * 1.2), (2.6, ya + .6 * 1.2), TURUNCU, 2); g.kilavuz(1.4, ya); g.isaret_x(1.4, 'a'); g.nokta(1.4, ya)
Gy = g.svg()

m4 = lambda x: abs(x * x - 4 * x)
sol = lambda f, a: (f(a) - f(a - 1e-6)) / 1e-6
sag = lambda f, a: (f(a + 1e-6) - f(a)) / 1e-6
for a, l, rr in ((0, -4, 4), (4, -4, 4)):
    assert yakin(sol(m4, a), l) and yakin(sag(m4, a), rr)
assert yakin(sol(m4, 2), sag(m4, 2))
m3 = lambda x: abs(x - 3) * (x - 3)
assert yakin(sol(m3, 3), 0) and yakin(sag(m3, 3), 0)
B7 = kutu(7, 'Türevlenebilirlik', 'Türev için fonksiyon sürekli olmalı ve soldan türev sağdan türeve eşit olmalı.',
    yanyana((Gk, f'{YOK} Kırık nokta: eğimler farklı'), (Gs, f'{YOK} Kopukluk: sürekli değil'), (Gy, f'{VAR} Tek teğet: türev var')),
    ornek(1, 'f(x) = |x² − 4x| fonksiyonunun türevli olmadığı x değerlerinin toplamı kaçtır?',
          ['İçi x = 0 ve x = 4’te işaret değiştirir.', 'İkisinde de eğimler −4 ve 4'], '0 + 4 = 4'),
    ornek(2, 'f(x) = (x − 3) · |x − 3| fonksiyonunun x = 3’te türevi var mı?',
          ['x &lt; 3: −(x − 3)², soldan türev 0', 'x ≥ 3: (x − 3)², sağdan türev 0'], 'Var, f′(3) = 0'),
    hata('f(x) = |x| için x = 0', 'Sürekli, o hâlde türevli', 'Sürekli ama türevsiz'))

# ================= 8. Parçalı fonksiyon =================
g = Graf(-.6, 3.6, -.8, 5.4, 40, 22)
g.egri(lambda x: x * x, 0, 1); g.egri(lambda x: 2 * x - 1, 1, 3, TURUNCU)
assert yakin(1 ** 2, 2 * 1 - 1) and yakin(T(lambda x: x * x, 1), 2)
g.kilavuz(1, 1); g.isaret_x(1); g.nokta(1, 1)
g.yazi(2, 3, '2x − 1', TURUNCU, 12, 'start', dx=9, dy=8); g.yazi(.75, .56, 'x²', MAVI, 12, 'end', dx=-8, dy=-4)
Gu = g.svg()
g = Graf(-.6, 3.6, -.8, 5.4, 40, 22)
g.egri(lambda x: x * x, 0, 1); g.egri(lambda x: .5 * x + .5, 1, 3, TURUNCU)
g.kilavuz(1, 1); g.isaret_x(1); g.nokta(1, 1)
g.yazi(2.4, 1.7, f'0,5x + 0,5', TURUNCU, 12, dy=-12); g.yazi(.75, .56, 'x²', MAVI, 12, 'end', dx=-8, dy=-4)
Gv = g.svg()

fa_ = lambda x: 2 * x ** 3 if x <= 1 else 6 * x - 4
assert yakin(fa_(1), 6 * 1 - 4) and yakin(sol(fa_, 1), 6, 1e-3) and yakin(sag(fa_, 1), 6, 1e-3) and 2 + (-4) == -2
fb = lambda x: x * x + 1 if x < 3 else 6 * x - 8
assert yakin(3 * 3 + 1, 6 * 3 - 8) and yakin(sol(fb, 3), sag(fb, 3), 1e-3)
assert 1 ** 2 != 2 * 1 + 3
B8 = kutu(8, 'Parçalı Fonksiyonda Türev', 'Birleşim noktasında hem değerleri hem türevleri eşitle.',
    formul('1) g(a) = k(a)', '2) g′(a) = k′(a)')
    + yanyana((Gu, f'{VAR} Değer ve eğim eşit'), (Gv, f'{YOK} Değer eşit, eğim farklı')),
    ornek(1, f"f(x) = {parcali(('ax³', 'x ≤ 1'), ('6x + b', 'x &gt; 1'))} her yerde türevli ise a + b kaçtır?",
          ['Türev: 3a = 6, a = 2', 'Değer: 2 = 6 + b, b = −4'], 'a + b = −2'),
    ornek(2, f"f(x) = {parcali(('x² + 1', 'x &lt; a'), ('6x − 8', 'x ≥ a'))} her yerde türevli ise a kaçtır?",
          ['Türev: 2a = 6, a = 3', 'Değer: 10 = 10, sağlandı.'], 'a = 3'),
    hata(f"{parcali(('x²', 'x ≤ 1'), ('2x + 3', 'x &gt; 1'))}, x = 1", '2 = 2, türev var', '1 ≠ 5, türev yok'))


_L = lim('h→0')
EK = [
('Kirişin eğimi iki nokta arasındaki ortalama değişimdir; h küçüldükçe ikinci nokta birinciye kayar ve kiriş teğet olur.',
 'Önce türev alınır, sonra sayı konur; sayıyı önce koyarsan sabit kalır ve türevi 0 çıkar.',
 [('Doğru, f’ye x = 2’de teğettir. f′(2) kaçtır?', '2'),
  (f'{lim("x→3")} {kesir("x² − 9", "x − 3")} kaçtır? Bu, hangi fonksiyonun x = 3’teki türevidir?', '6; f(x) = x²'),
  (f'f′(1) = 4 ise {_L} {kesir("f(1+2h) − f(1−h)", "h")} kaçtır?', '12')]),
('Ortalama hız bir aralığa bakar; aralığı sıfıra küçültünce o andaki hız, yani türev kalır.',
 'Yol bölü zaman, baştan o ana kadarki ortalama hızdır; anlık hız değildir.',
 [('s(t) = t² + 3t (m, sn) ise t = 4’teki hız kaç m/sn’dir?', '11 m/sn'),
  ('s(t) = t³ − 3t² ise ivme hangi t anında sıfırdır?', 't = 1'),
  ('Havaya atılan topun yüksekliği h(t) = 20t − 5t² metredir. En çok kaç metreye çıkar?', '20 m')]),
('(x + h)ⁿ − xⁿ açılıp h’ye bölününce h’siz tek terim n·xⁿ⁻¹ kalır; diğerleri limitte sıfırlanır.',
 'x⁻³’te üs başa iner ve 1 azalır: −3x⁻⁴. Paydayı tek başına türetemezsin.',
 [('f(x) = 4x³ − 2x + 7 için f′(1) kaçtır?', '10'),
  (f'f(x) = x{kok("x")} için f′(4) kaçtır?', '3'),
  ('f(x) = ax² + bx, f′(1) = 7 ve f′(2) = 11 ise a · b kaçtır?', '6')]),
('İki çarpan da x ile değişir; toplam değişim, birinin ve ötekinin değişiminden gelen iki parçanın toplamıdır.',
 'Çarpımın türevi, türevlerin çarpımı değildir; her terimde yalnız bir çarpan türetilir.',
 [('f(x) = (x² + 1)(x − 2) için f′(2) kaçtır?', '5'),
  (f'f(x) = {kesir("2x", "x + 1")} için f′(1) kaçtır?', kesir(1, 2)),
  (f'f(2) = 3, f′(2) = −1 ve g(x) = {kesir("f(x)", "x")} ise g′(2) kaçtır?', '−' + kesir(5, 4))]),
('x değişince önce iç değişir, iç değiştiği için dış değişir; iki değişim oranı çarpılır.',
 'İçteki 5x + 1’in türevi olan 5’i de çarpmalısın.',
 [('f(x) = (2x − 3)⁵ için f′(2) kaçtır?', '10'),
  (f'f(x) = {kok("x² + 9")} için f′(4) kaçtır?', kesir(4, 5)),
  ('f(3x − 1) = x³ + x ise f′(5) kaçtır?', kesir(13, 3))]),
('Türev teğetin eğimidir: yukarı giden teğetin eğimi artı, aşağı gidenin eksi, yatayınki sıfırdır.',
 'f′’nün işareti grafiğin yüksekliğini değil, yönünü anlatır.',
 [('f′(1) kaçtır?', '2'),
  ('Sen dene 1’deki grafikte f′(3) kaçtır?', '−2'),
  ('Sen dene 1’deki grafikte g(x) = x · f(x) ise g′(3) kaçtır?', '−3')]),
('Türev için tek bir teğet eğimi gerekir: kırık noktada iki farklı eğim vardır, kopuk noktada ise kiriş teğete yaklaşamaz.',
 'Süreklilik türev için gereklidir ama yetmez; V köşesinde eğimler −1 ve 1’dir.',
 [('f(x) = |x − 5| hangi x değerinde türevsizdir?', 'x = 5'),
  ('f, (0, 5) aralığında kaç noktada türevsizdir?', '2'),
  ('f(x) = |x² − 9|’un türevsiz olduğu noktalardaki sağdan türevlerinin toplamı kaçtır?', '12')]),
('Değerler eşit değilse grafik kopar, eğimler eşit değilse köşe oluşur; türev için ikisi de olmamalı.',
 'Önce süreklilik: değerler 1 ve 5’tir; kopuk grafikte türev olmaz.',
 [(f'f(x) = {parcali(("x²", "x ≤ 2"), ("mx + n", "x &gt; 2"))} türevli ise m + n kaçtır?', '0'),
  (f'f(x) = {parcali(("x² + ax", "x &lt; 1"), ("3x + b", "x ≥ 1"))} türevli ise a · b kaçtır?', '−1'),
  (f'f(x) = {parcali(("ax² + b", "x ≤ 1"), (kesir(4, "x"), "x &gt; 1"))} türevli ise a · b kaçtır?', '−12')]),
]
_T = turev
assert yakin(_T(lambda x: x * x, 3), 6) and 4 * 2 + 4 == 12
assert yakin(_T(lambda t: t * t + 3 * t, 4), 11) and 6 * 1 - 6 == 0 and 20 * 2 - 5 * 4 == 20
assert yakin(_T(lambda x: 4 * x**3 - 2 * x + 7, 1), 10) and yakin(_T(lambda x: x * x**.5, 4), 3)
assert 2 * 2 + 3 == 7 and 4 * 2 + 3 == 11
assert yakin(_T(lambda x: (x * x + 1) * (x - 2), 2), 5) and yakin(_T(lambda x: 2 * x / (x + 1), 1), .5)
assert yakin((-1 * 2 - 3) / 4, -1.25)
assert yakin(_T(lambda x: (2 * x - 3)**5, 2), 10) and yakin(_T(lambda x: (x * x + 9)**.5, 4), .8)
assert yakin(_T(lambda u: ((u + 1) / 3)**3 + (u + 1) / 3, 5), 13 / 3)
_h = 1e-6
_m = lambda x: abs(x * x - 9)
assert yakin(sum((_m(a + _h) - _m(a)) / _h for a in (-3, 3)), 12, 1e-3)
assert 4 + (-4) == 0 and 2 + 1 == 3 and 1 + 1 == 3 - 1 and -2 + 6 == 4 and 2 * -2 == -4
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


_g = sk_g(lambda x: .5 * (x - 2)**2 + 2 * (x - 2) + 3, .5, 3, -.6, 4.2, -.6, 6.4, 26, 13)
_g.parca((1, 1), (3.4, 5.8), TURUNCU, 2); _g.nokta(2, 3); _g.nokta(1, 1, TURUNCU)
for x, y in ((2, 3), (1, 1)): _g.kilavuz(x, y); _g.isaret_x(x); _g.isaret_y(y)
sk_koy(1, 1, 'Doğru, f’ye x = 2’de teğettir ve (1, 1) noktasından geçer. f′(2) kaçtır?', _g.svg())
_g = sk_g(lambda x: 20 * x - 5 * x * x, 0, 4, -.4, 4.6, -3, 25, 26, 3.2)
_g.isaret_x(4)
_g.yazi(2, 20, 'en yüksek', TURUNCU, 11, dy=-6); _g.nokta(2, 20, TURUNCU)
sk_koy(2, 3, 'Havaya atılan topun yüksekliği h(t) = 20t − 5t² metredir. En çok kaç metreye çıkar?',
       _g.svg().replace('>x</text>', '>t</text>').replace('>y</text>', '>h</text>'))
_g = Graf(-.6, 5.8, -1.8, 5.8, 24, 14, pay=12)
_g.parca((0, 1), (2, 5)); _g.parca((2, 5), (5, -1))
for x, y in ((0, 1), (2, 5), (5, -1)): _g.nokta(x, y)
for x, y in ((2, 5), (5, -1)): _g.kilavuz(x, y)
_g.isaret_x(2); _g.isaret_x(5, ust=True); _g.isaret_y(1); _g.isaret_y(5); _g.isaret_y(-1)
sk_koy(6, 1, 'Grafik iki doğru parçasından oluşuyor. f′(1) kaçtır?', _g.svg())
_g = Graf(-.6, 5.8, -.6, 4.8, 24, 16, pay=12)
_g.parca((0, 1), (1, 3)); _g.parca((1, 3), (3, 1)); _g.parca((3, 3), (5, 4))
_g.nokta(3, 1); _g.nokta(3, 3, bos=True)
for x, y in ((1, 3), (3, 3), (5, 4)): _g.kilavuz(x, y)
for x in (1, 3, 5): _g.isaret_x(x)
sk_koy(7, 2, 'f, (0, 5) aralığında kaç noktada türevsizdir?', _g.svg())

# ================= 2 sayfalık düzen: her konuda "Mantığı" + "Sorular" sayfası =================
KONU = 'Türev 1'
KUTULAR = [B1, B2, B3, B4, B5, B6, B7, B8]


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


def mantik_sayfa(i, parca, ic, ust_goster=True):
    no, ad, kural, ust = parca[:4]
    return (f'<div class="kutu"><div class="bas">{no}. {ad}: Mantığı</div><div class="ic" style="padding:6px 12px;gap:8px;justify-content:space-evenly;align-items:center">'
            f'<div class="kural">{kural}</div>{ust if ust_goster else ""}{ic}'
            f'<div class="kural" style="font-size:13px;font-weight:400;color:#222"><b style="color:var(--mavi)">Neden?</b> {EK[i][0]}</div></div></div>')


def soru_sayfa(i, parca, ornek_ayt):
    no, ad, kural, ust, o1, o2, (durum, yanlis, dogru) = parca
    _, gerekce, sorular = EK[i]
    grafik = (yanyana((Ga, 'Grafik I: eğri'), (Gb, 'Grafik II: doğru parçalarında türev = eğim')) if no == 6 else '')
    return (f'<div class="kutu"><div class="bas">{no}. {ad}: Sorular</div><div class="ic">{grafik}<div class="iki"' + (' style="border-top:0"' if no != 6 else '') + f'>{o1}{o2}</div>'
            f'{ornek_ayt}{denemeler(*sorular)}{sik_hata(durum, gerekce, yanlis, dogru)}</div></div>')


# ---------- 1. konu: tanım ----------
_f1 = lambda x: x * x


def panel(h):
    g = Graf(-.4, 3.5, -1.2, 9.8, 58, 13, pay=14)
    g.egri(_f1, -.4, 3.1, MAVI, 2.6)
    if h:
        b = 1 + h
        m = (_f1(b) - 1) / h
        assert yakin(m, 2 + h)
        ust = min(b + .25, 1 + 8.6 / m)
        g.parca((.55, 1 - .45 * m), (ust, 1 + m * (ust - 1)), TURUNCU, 2)
        g.parca((1, 1), (b, 1), GRI, 1.6, True)
        g.parca((b, 1), (b, _f1(b)), YESIL, 2.4)
        g.yazi(b, (1 + _f1(b)) / 2, 'Δy', YESIL, 12, 'start', dx=6, dy=4)
        g.nokta(b, _f1(b), TURUNCU)
        alt = f'<b style="color:{TURUNCU}">kirişin eğimi = {f"{m:g}".replace(".", ",")}</b>'
    else:
        g.parca((.2, -.6), (3.3, 5.6), KIRMIZI, 2.6)
        alt = f'<b style="color:{KIRMIZI}">teğetin eğimi = 2</b>'
    g.nokta(1, 1)
    g.yazi(1, 1, 'A', LACIVERT, 13, 'end', dx=-7, dy=-5)
    return g.svg(), alt


assert all(yakin((_f1(1 + h) - 1) / h, 2 + h, 1e-6) for h in (2, 1, .5, .1, .01))
_tablo = ('<table class="tb" style="font-size:13px"><tr><th>h</th>' + ''.join(f'<td style="height:24px">{v}</td>' for v in ('2', '1', '0,5', '0,1', '0,01'))
          + '<td><b>→ 0</b></td></tr><tr><th>eğim</th>' + ''.join(f'<td style="height:24px">{v}</td>' for v in ('4', '3', '2,5', '2,1', '2,01'))
          + f'<td><b style="color:{KIRMIZI}">→ 2</b></td></tr></table>')
M1 = ('<div class="kutu"><div class="bas">1. Türevin Tanımı: Mantığı</div><div class="ic" style="padding:6px 12px;gap:6px;justify-content:space-between;align-items:center">'
      '<div class="kural">Bir noktadaki değişim hızını nasıl ölçersin? Eğim için iki nokta gerekir, elinde bir nokta var.</div>'
      '<div style="font-size:13px"><b>h sıfıra yaklaşırken kiriş teğete dönüşür: türev, teğetin eğimidir.</b></div>'
      '<div style="font-size:13px">Çare: A(1, 1)’in yanına ikinci bir nokta koy, sonra onu A’ya yaklaştır. (f(x) = x²)</div>'
      + izgara(2, kart('① h = 2: nokta uzakta', *panel(2)), kart('② h = 1: yaklaştır', *panel(1)),
               kart('③ h = 0,5: daha da yaklaştır', *panel(.5)), kart('④ h → 0: kiriş teğet oldu', *panel(0)))
      + _tablo
      + '<div class="kural" style="font-size:13px;font-weight:400;color:#222"><b style="color:var(--mavi)">Neden h = 0 yazamıyoruz?</b> '
      + f"Eğim {kesir('0', '0')} olur. Önce sadeleştir: {kesir('(1+h)² − 1', 'h')} = {kesir('h² + 2h', 'h')} = h + 2. Şimdi h → 0: sonuç <b>2</b>.</div>"
      + formul(f"f′(a) = {lim('h→0')} {kesir('f(a+h) − f(a)', 'h')}", f"f′(a) = {lim('x→a')} {kesir('f(x) − f(a)', 'x − a')}")
      + '<div style="font-size:12.5px;text-align:center">İkisi aynı şey: x = a + h yazarsan birinden ötekine geçersin. <b>f′(a) = teğetin eğimi = anlık değişim hızı.</b></div>'
      '</div></div>')

_g = Graf(-.6, 3.6, -.8, 7.6, 30, 13, pay=12)
_fo = lambda x: .6 * (x - 2) ** 2 + 2 * (x - 2) + 5
_g.egri(_fo, .3, 2.8)
_g.parca((-.3, .4), (3.1, 7.2), TURUNCU, 2)
_g.nokta(0, 1); _g.nokta(2, 5); _g.kilavuz(2, 5); _g.isaret_x(2); _g.isaret_y(1); _g.isaret_y(5)
_g.cizgi_px(_g.X(0), _g.Y(5), _g.X(2), _g.Y(5), GRI, 1, True)
_g.yazi(3.1, 6.2, 'f', MAVI, 13, 'start', egik=True)
assert yakin(turev(_fo, 2), 2) and yakin((_fo(2 + 3e-6) - _fo(2 - 1e-6)) / 1e-6, 8, 1e-3)
_f13 = lambda x: 3 + 5 * (x - 2) + (x - 2) ** 2
assert yakin((2.000001 * _f13(2.000001) - 6) / 1e-6, 13, 1e-3)
A1 = (ayt('grafikten', f"Turuncu doğru, f’ye x = 2’de teğettir. {lim('h→0')} {kesir('f(2+3h) − f(2−h)', 'h')} kaçtır?",
          (f"Grafikten eğim: f′(2) = {kesir('5 − 1', '2 − 0')} = 2",
           f"Araya − f(2) + f(2) koy: {kesir('f(2+3h) − f(2)', 'h')} + {kesir('f(2) − f(2−h)', 'h')}",
           'Her parça kendi adımı kadar: 3·f′(2) + 1·f′(2) = 4 · 2 = <b class="cv">8</b>'), _g.svg())
      + ayt('fonksiyon bilinmiyor', f"f türevli, f(2) = 3 ve f′(2) = 5. {lim('x→2')} {kesir('x · f(x) − 6', 'x − 2')} kaçtır?",
            ('x = 2 için pay 2·3 − 6 = 0: <b>0/0</b>. Bu bir türev limiti.',
             'Payı böl: x·f(x) − 6 = x·(f(x) − 3) + 3·(x − 2)',
             'Limit: 2 · f′(2) + 3 = <b class="cv">13</b>')))
EK[0] = (EK[0][0], 'Sayıyı türevden sonra koy.',
         [(f"f(x) = {kok('x')} için {lim('x→4')} {kesir('f(x) − 2', 'x − 4')} kaçtır?", kesir(1, 4)),
          (f"f′(1) = 4 ise {lim('h→0')} {kesir('f(1+2h) − f(1−h)', 'h')} kaçtır?", '12'),
          (f"f(1) = 2 ve f′(1) = 4 ise {lim('x→1')} {kesir('f²(x) − 4', 'x² − 1')} kaçtır?", '8')])
assert yakin(turev(lambda x: x ** .5, 4), .25) and 2 * 4 + 4 == 12 and 2 * 2 * 4 / 2 == 8

# ---------- 2. konu: konum, hız, ivme ----------
_s = lambda t: t ** 3 - 6 * t * t + 9 * t
_v = lambda t: 3 * t * t - 12 * t + 9
_a = lambda t: 6 * t - 12
assert all(yakin(turev(_s, t), _v(t)) and yakin(turev(_v, t), _a(t)) for t in (0, 1.5, 3, 4))


def _kat(fn, y0, y1, by, ad, renk):
    g = Graf(-.3, 4.4, y0, y1, 68, by, pay=14)
    g.egri(fn, 0, 4, renk, 2.6)
    for t in (1, 2, 3):
        g.cizgi_px(g.X(t), g.Y(y0), g.X(t), g.Y(y1), GRI, 1, True)
        g.isaret_x(t)
    for t in ((1, 3) if ad != 'a' else (2,)):
        g.nokta(t, fn(t), TURUNCU)
    g.yazi(4, fn(4), ad + '(t)', renk, 13, 'start', dx=7)
    return g.svg().replace('>x</text>', '>t</text>').replace('>y</text>', f'>{ad}</text>')


_k3 = ('<div style="display:flex;gap:10px;align-items:center;align-self:stretch">'
       '<div>' + _kat(_s, -.6, 4.8, 24, 's', MAVI) + _kat(_v, -3.6, 9.4, 10, 'v', YESIL) + _kat(_a, -12.5, 12.5, 4.8, 'a', TURUNCU) + '</div>'
       '<div style="flex:1;display:flex;flex-direction:column;justify-content:space-around;align-self:stretch;font-size:12.5px;text-align:left">'
       '<div><b style="color:var(--mavi)">Konum s</b><br>s(t) = t³ − 6t² + 9t<br>t = 1 ve t = 3’te cisim durur: teğet yatay.</div>'
       '<div><b style="color:#12894f">Hız v = s′</b><br>v &gt; 0: ileri, v &lt; 0: geri.<br>(0, 1) ileri, (1, 3) <b>geri</b>, (3, 4) ileri.</div>'
       '<div><b style="color:#d96a05">İvme a = v′</b><br>a = 0 olduğu t = 2’de hız en küçük: v(2) = −3.</div></div></div>')
assert _v(2) == -3 and _s(1) == 4 and _s(3) == 0
M2 = mantik_sayfa(1, B2, _k3, ust_goster=False).replace('<div class="kural">“Anlık hız”', formul(f"Ortalama = {kesir('s(b) − s(a)', 'b − a')}", 'v(t) = s′(t)', 'a(t) = v′(t)') + '<div class="kural">“Anlık hız”')
A2 = ayt('yol ve hız', 'Bir cismin konumu s(t) = t³ − 6t² + 9t (m). Cisim geri yönde giderken toplam kaç metre yol alır?',
         ('Geri gidiyorsa v &lt; 0: 3(t − 1)(t − 3) &lt; 0, yani 1 &lt; t &lt; 3',
          'Uçlardaki konumlar: s(1) = 4, s(3) = 0',
          'Alınan yol: |0 − 4| = <b class="cv">4 m</b>'))

# ---------- 3. konu: kurallar ----------
_kare = ('<svg class="graf" viewBox="0 0 300 250" width="360" height="300">'
         '<rect x="40" y="50" width="170" height="170" fill="#e8edff" stroke="#1e3fd8" stroke-width="2"/>'
         '<rect x="210" y="50" width="40" height="170" fill="#ffe9d2" stroke="#d96a05" stroke-width="2"/>'
         '<rect x="40" y="10" width="170" height="40" fill="#ffe9d2" stroke="#d96a05" stroke-width="2"/>'
         '<rect x="210" y="10" width="40" height="40" fill="#fde0e0" stroke="#d02a2a" stroke-width="2"/>'
         '<g font-family="DejaVu Sans" font-weight="700" text-anchor="middle" font-size="16" fill="#0b1a7a">'
         '<text x="125" y="142">x²</text><text x="230" y="142">x·h</text><text x="125" y="36">x·h</text><text x="230" y="36">h²</text>'
         '<text x="125" y="241">x</text><text x="230" y="241">h</text><text x="24" y="142">x</text><text x="24" y="36">h</text></g></svg>')
M3 = mantik_sayfa(2, B3,
    '<div class="kural" style="font-size:13px">(x²)′ = 2x’in resmi: kenarı x olan karenin kenarını h kadar büyüt.</div>' + _kare
    + adimlar('Alandaki artış: 2·x·h + h²', 'h’ye böl: 2x + h', 'h → 0: h² köşesi etkisiz kalır, geriye <b>2x</b> (iki şerit) kalır.')
    + formul('(x + h)³ − x³ = 3x²h + 3xh² + h³ ⇒ (x³)′ = 3x²'))
_f3 = lambda x: x ** 3 - x * x + x
assert yakin(turev(_f3, 1), 2) and yakin(turev(_f3, -1), 6)
A3 = ayt('bilinmeyen katsayı', 'f(x) = x³ + ax² + bx için f′(1) = 2 ve f′(−1) = 6 ise a · b kaçtır?',
         ('f′(x) = 3x² + 2ax + b', 'f′(1) = 3 + 2a + b = 2 ve f′(−1) = 3 − 2a + b = 6', 'Taraf tarafa çıkar: a = −1, sonra b = 1. a · b = <b class="cv">−1</b>'))

# ---------- 4. konu: çarpım ve bölüm ----------
_dik = ('<svg class="graf" viewBox="0 0 320 210" width="420" height="276">'
        '<rect x="50" y="50" width="180" height="120" fill="#e8edff" stroke="#1e3fd8" stroke-width="2"/>'
        '<rect x="230" y="50" width="50" height="120" fill="#ffe9d2" stroke="#d96a05" stroke-width="2"/>'
        '<rect x="50" y="18" width="180" height="32" fill="#dff5e8" stroke="#12894f" stroke-width="2"/>'
        '<rect x="230" y="18" width="50" height="32" fill="#fde0e0" stroke="#d02a2a" stroke-width="2"/>'
        '<g font-family="DejaVu Sans" font-weight="700" text-anchor="middle" font-size="14" fill="#0b1a7a">'
        '<text x="140" y="115">f · g</text><text x="255" y="115">g·Δf</text><text x="140" y="39">f·Δg</text><text x="255" y="39">Δf·Δg</text>'
        '<text x="140" y="190">f</text><text x="255" y="190">Δf</text><text x="34" y="115">g</text><text x="30" y="39">Δg</text></g></svg>')
M4 = mantik_sayfa(3, B4,
    '<div class="kural" style="font-size:13px">Kenarları f ve g olan dikdörtgen: x azıcık artınca iki kenar da uzar.</div>' + _dik
    + adimlar('Alandaki artış: g·Δf + f·Δg + Δf·Δg', 'Δx’e bölüp limit al: ilk iki parça g·f′ + f·g′ olur.', 'Δf·Δg köşesi iki küçük sayının çarpımıdır; limitte <b>sıfırlanır</b>.'))
_f4 = lambda x: 2 + 3 * (x - 1)
assert yakin(turev(lambda x: x * x * _f4(x) / (x + 1), 1), 3)
A4 = ayt('iki kural birden', f"f(1) = 2, f′(1) = 3 ve g(x) = {kesir('x² · f(x)', 'x + 1')} ise g′(1) kaçtır?",
         ('Pay P = x²·f(x): P(1) = 2', 'P′ = 2x·f(x) + x²·f′(x), P′(1) = 4 + 3 = 7',
          f"g′(1) = {kesir('7 · 2 − 2 · 1', '2²')} = <b class=\"cv\">3</b>"))

# ---------- 5. konu: zincir ----------
def _kutucuk(x, y, ad, alt, renk):
    return (f'<rect x="{x}" y="{y}" width="110" height="56" rx="10" fill="#fff" stroke="{renk}" stroke-width="2"/>'
            f'<text x="{x + 55}" y="{y + 25}" text-anchor="middle" font-family="DejaVu Sans" font-size="15" font-weight="700" fill="{renk}">{ad}</text>'
            f'<text x="{x + 55}" y="{y + 45}" text-anchor="middle" font-family="DejaVu Sans" font-size="12" fill="#222">{alt}</text>')


def _ok(x, y, ust, alt):
    return (f'<line x1="{x}" y1="{y}" x2="{x + 68}" y2="{y}" stroke="#222" stroke-width="1.8"/><path d="M{x + 76} {y}l-10-5v10z" fill="#222"/>'
            f'<text x="{x + 38}" y="{y - 10}" text-anchor="middle" font-family="DejaVu Sans" font-size="12.5" font-weight="700" fill="#d96a05">{ust}</text>'
            f'<text x="{x + 38}" y="{y + 22}" text-anchor="middle" font-family="DejaVu Sans" font-size="11.5" fill="#222">{alt}</text>')


_mak = ('<svg class="graf" viewBox="0 0 512 90" width="614" height="108">'
        + _kutucuk(6, 16, 'x', 'x = 1', LACIVERT) + _ok(120, 44, 'g: 2x + 1', 'hız × 2')
        + _kutucuk(200, 16, 'u', 'u = 3', YESIL) + _ok(314, 44, 'f: u²', 'hız × 6')
        + _kutucuk(394, 16, 'y', 'y = 9', TURUNCU) + '</svg>')
assert yakin(turev(lambda x: (2 * x + 1) ** 2, 1), 12)
M5 = mantik_sayfa(4, B5,
    '<div class="kural" style="font-size:13px">y = (2x + 1)²: iki makine art arda çalışır. x = 1’de hızları izle.</div>' + _mak
    + adimlar('x 0,01 artarsa u = 2x + 1 bunun 2 katı, yani 0,02 artar.', 'u = 3 iken u² yaklaşık 2u = 6 katı hızla değişir: 0,02 · 6 = 0,12',
              'Toplam kat: 6 · 2 = <b>12</b>. Yani y′(1) = 12. Hızlar <b>çarpılır</b>, toplanmaz.')
    + '<table class="tb" style="font-size:13px"><tr><th>x</th><td>1</td><td>1,01</td></tr><tr><th>u = 2x + 1</th><td>3</td><td>3,02</td></tr><tr><th>y = u²</th><td>9</td><td>9,1204</td></tr></table>')
_f5 = lambda u: 4 + 5 * (u - 3)
assert yakin(turev(lambda x: _f5(2 * x - 1) ** 2, 2), 80, 1e-3)
A5 = ayt('üç katlı zincir', 'f(3) = 4, f′(3) = 5 ve g(x) = [f(2x − 1)]² ise g′(2) kaçtır?',
         ('Dıştan içe üç katman: kare, f, 2x − 1', 'g′(x) = 2·f(2x − 1) · f′(2x − 1) · 2', 'x = 2: 2 · 4 · 5 · 2 = <b class="cv">80</b>'))

# ---------- 6. konu: grafikte türev ----------
_c = lambda x: (x ** 3 / 3 - x * x / 2 - 6 * x) / 4
_cp = lambda x: (x * x - x - 6) / 4
assert all(yakin(turev(_c, x), _cp(x)) for x in (-3, 0, 2, 4))


def _alt_ust(fn, y0, y1, by, ad, renk):
    g = Graf(-4.6, 5.8, y0, y1, 44, by, pay=14)
    for a, b, z in ((-4.2, -2, '#eaf8f0'), (-2, 3, '#fdecec'), (3, 5, '#eaf8f0')):
        g.g.insert(0, f'<rect x="{g.X(a)}" y="{g.Y(y1)}" width="{g.X(b) - g.X(a)}" height="{g.Y(y0) - g.Y(y1)}" fill="{z}"/>')
    g.egri(fn, -4.2, 5, renk, 2.6)
    for x in (-2, 3):
        g.cizgi_px(g.X(x), g.Y(y0), g.X(x), g.Y(y1), GRI, 1, True)
        g.nokta(x, fn(x), TURUNCU)
    g.yazi(-2, 0, '−2', LACIVERT, 12, 'end', dx=-3, dy=15); g.yazi(3, 0, '3', LACIVERT, 12, 'start', dx=4, dy=15)
    g.yazi(5, fn(5), ad, renk, 14, 'start', dx=6)
    return g.svg().replace('>y</text>', f'>{ad}</text>')


_iki = ('<div>' + _alt_ust(_c, -3.8, 2.8, 24, 'f', MAVI) + _alt_ust(_cp, -2.2, 4, 24, 'f′', KIRMIZI) + '</div>'
        '<table class="tb" style="font-size:13px"><tr><th>x</th><td>x &lt; −2</td><td>−2</td><td>(−2, 3)</td><td>3</td><td>x &gt; 3</td></tr>'
        '<tr><th>f′</th><td>+</td><td>0</td><td>−</td><td>0</td><td>+</td></tr>'
        '<tr><th>f</th><td>artar ↗</td><td>tepe</td><td>azalır ↘</td><td>çukur</td><td>artar ↗</td></tr></table>')
M6 = mantik_sayfa(5, B6, '<div class="kural" style="font-size:13px">Üstte f, altta aynı f’nin türevi. Renk şeritlerini yukarıdan aşağıya oku.</div>' + _iki, ust_goster=False)


def _pl(x):
    P = [(-3, -1), (-1, 3), (1, 3), (4, -3)]
    for (p, yp), (q, yq) in zip(P, P[1:]):
        if p <= x <= q:
            return yp + (yq - yp) * (x - p) / (q - p)


assert yakin(turev(lambda x: _pl(_pl(x)), -1.5), -4)
A6 = ayt('bileşke ve grafik', 'Grafik II’deki f için h(x) = f(f(x)) ise h′(−3/2) kaçtır?',
         ('h′(x) = f′(f(x)) · f′(x)', 'x = −3/2 ilk parçada: f = 2, f′ = 2',
          'f′(2) = −2 (son parça). h′ = (−2) · 2 = <b class="cv">−4</b>'))

# ---------- 7. konu: türevlenebilirlik ----------
def _yakinlas(fn, r, orta):
    g = Graf(-r, r, -r * .25, r * 1.75, 68 / r, 68 / r, pay=10)
    a = r if fn(r) <= r * 1.75 else (r * 1.75) ** .5
    g.egri(fn, -a, a, MAVI, 2.6, n=200)
    g.nokta(0, 0, TURUNCU)
    g.w += 8
    return g.svg()


_zum = izgara(3,
    kart('y = x²', _yakinlas(lambda x: x * x, 1.5, 0), 'uzaktan: eğri'), kart('5 kat yakın', _yakinlas(lambda x: x * x, .3, 0), 'neredeyse düz'),
    kart('25 kat yakın', _yakinlas(lambda x: x * x, .06, 0), f'{VAR} <b>doğru: türev var</b>'),
    kart('y = |x|', _yakinlas(abs, 1.5, 0), 'uzaktan: köşe'), kart('5 kat yakın', _yakinlas(abs, .3, 0), 'yine köşe'),
    kart('25 kat yakın', _yakinlas(abs, .06, 0), f'{YOK} <b>hep köşe: türev yok</b>'))
M7 = mantik_sayfa(6, B7, '<div class="kural" style="font-size:13px">Türev var demek: noktaya çok yaklaşınca grafik tek bir doğru gibi görünür.</div>' + _zum
    + '<div class="kural" style="font-size:13px">Üç engel: kopukluk, kırık (sivri) nokta, düşey teğet.</div>')
_f7 = lambda x: (x - 1) * abs(x * x - 4 * x + 3)
_sol = lambda a: (_f7(a) - _f7(a - 1e-7)) / 1e-7
_sag = lambda a: (_f7(a + 1e-7) - _f7(a)) / 1e-7
assert yakin(_sol(1), _sag(1), 1e-3) and not yakin(_sol(3), _sag(3), 1e-3)
A7 = ayt('çarpanın kurtardığı köşe', 'f(x) = (x − 1) · |x² − 4x + 3| hangi x değerinde türevsizdir?',
         ('Aday noktalar mutlak değerin kökleri: x = 1 ve x = 3',
          'x = 1’de dıştaki (x − 1) de sıfır: iki yandan eğim 0, türev var.',
          'x = 3’te eğimler −4 ve 4: yalnız <b class="cv">x = 3</b>'))

# ---------- 8. konu: parçalı ----------
def _uc(m, n):
    g = Graf(-.5, 2.8, -.8, 5.2, 52, 30, pay=12)
    g.egri(lambda x: x * x, -.3, 1, MAVI, 2.6)
    g.egri(lambda x: m * x + n, 1, 2.3, TURUNCU, 2.6)
    g.nokta(1, 1)
    if m + n != 1:
        g.nokta(1, m + n, TURUNCU, bos=True)
    g.isaret_x(1)
    return g.svg()


M8 = mantik_sayfa(7, B8,
    '<div class="kural" style="font-size:13px">Soldaki parça x². Sağa mx + n ekliyorsun; iki ayarı sırayla yap.</div>'
    + izgara(3, kart('① Rastgele', _uc(2, .5), f'{YOK} kopuk: değerler farklı'), kart('② Değeri eşitle', _uc(.5, .5), f'{YOK} köşe: m + n = 1'),
             kart('③ Eğimi de eşitle', _uc(2, -1), f'{VAR} m = 2, n = −1')), ust_goster=True)
_f8 = lambda x: x * x - 2 * x + 8 if x < 2 else 6 * x - x * x
assert yakin(_f8(2 - 1e-9), _f8(2), 1e-6) and yakin((_f8(2) - _f8(2 - 1e-6)) / 1e-6, (_f8(2 + 1e-6) - _f8(2)) / 1e-6, 1e-3)
A8 = ayt('iki parabol', f"f(x) = {parcali(('x² + ax + b', 'x &lt; 2'), ('6x − x²', 'x ≥ 2'))} her yerde türevli ise a + b kaçtır?",
         ('Türevler: solda 2x + a, sağda 6 − 2x', 'x = 2: 4 + a = 2, a = −2', 'Değer: 4 − 4 + b = 8, b = 8. a + b = <b class="cv">6</b>'))

MANTIK = [M1, M2, M3, M4, M5, M6, M7, M8]
ORNEK_AYT = [A1, A2, A3, A4, A5, A6, A7, A8]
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
_U = {1: B1[3],
      2: formul(f"Ortalama = {kesir('s(b) − s(a)', 'b − a')}", 'Hız: v(t) = s′(t)', 'İvme: a(t) = v′(t)'),
      3: B3[3], 4: B4[3], 5: B5[3], 6: B6[3], 7: B7[3], 8: formul('1) g(a) = k(a)', '2) g′(a) = k′(a)')}
_P = [
    tahta('f(x) = x², x = 1’de türev', (f"f′(1) = {lim('h→0')} {kesir('f(1+h) − f(1)', 'h')}", 'tanımı yaz'), (f"= {lim('h→0')} {kesir('2h + h²', 'h')}", 'yerine koy'), (f"= {lim('h→0')} (2 + h)", 'h ile sadeleştir'), ('= 2', 'teğetin eğimi')),
    tahta('s(t) = t² + 2t (m), t saniye', (f"{kesir('s(3) − s(1)', '3 − 1')} = {kesir('15 − 3', '2')} = 6 m/s", '[1, 3] ortalama hız'), ('v(t) = s′(t) = 2t + 2', 'anlık hız'), ('v(1) = 4 m/s', 't = 1 anında'), ('a(t) = v′(t) = 2 m/s²', 'ivme')),
    tahta('Terim terim türet', ('f(x) = 3x⁴ − 2x² + 5x − 7', ''), ('f′(x) = 12x³ − 4x + 5', 'üs öne iner, 1 azalır'), (f"g(x) = {kok('x')} = x<sup>1/2</sup>", 'kökü üslü yaz'), (f"g′(x) = {kesir(1, '2' + kok('x'))}", '')),
    tahta('Örnekle', ('[x² · (x + 1)]′', 'çarpım'), ('= 2x(x + 1) + x² · 1 = 3x² + 2x', 'birinciyi türet + ikinciyi türet'), (f"[{kesir('x', 'x + 1')}]′", 'bölüm'), (f"= {kesir('1 · (x + 1) − x · 1', '(x + 1)²')} = {kesir(1, '(x + 1)²')}", 'sıra önemli: eksi var')),
    tahta('f(x) = (2x + 1)³', ('dış: ( )³, iç: 2x + 1', 'ayır'), ('f′(x) = 3(2x + 1)² · 2', 'dışın türevi · için türevi'), ('= 6(2x + 1)²', 'düzenle')),
    tahta('Grafikten türev okuma', ('f′(a) = teğetin eğimi', 'eğri'), ('f′(a) = o parçanın eğimi', 'doğru parçası'), ('tepe ve çukurda f′ = 0', 'teğet yatay'), ('köşede türev yok', 'iki farklı eğim')),
    tahta('f(x) = |x − 2|, x = 2', ('soldan: f(x) = 2 − x, eğim −1', ''), ('sağdan: f(x) = x − 2, eğim 1', ''), ('−1 ≠ 1', 'x = 2’de türev yok'), ('f sürekli', 'süreklilik yetmez')),
    tahta('g(x) = x² (x ≤ 1), k(x) = 2x − 1 (x &gt; 1)', ('g(1) = 1, k(1) = 1', 'sürekli'), ('g′(1) = 2, k′(1) = 2', 'eğimler eşit'), ('x = 1’de türevli', 'iki şart da sağlandı')),
]
_bs = (B1, B2, B3, B4, B5, B6, B7, B8)
MANTIK = [tsayfa(i + 1, _bs[i], EK[i][0], _P[i], _U[i + 1]) for i in range(8)]

SAYFALAR = []
for i, (parca, m, a) in enumerate(zip(KUTULAR, MANTIK, ORNEK_AYT)):
    SAYFALAR += [m, soru_sayfa(i, parca, a)]
yaz(D, PID, KONU, f'{KONU} – Konu Özeti',
    ['Türevin tanımı', 'Anlık değişim hızı', 'Türev kuralları', 'Çarpım ve bölüm', 'Zincir kuralı', 'Grafikte türev', 'Türevlenebilirlik'],
    '', 'TÜREV 1', [[s] for s in SAYFALAR])
