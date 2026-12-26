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
  ('Aynı grafikte f′(3) kaçtır?', '−2'),
  ('Aynı grafikte g(x) = x · f(x) ise g′(3) kaçtır?', '−3')]),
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

KONU = 'Türev 1'
yaz_ozet(D, PID, KONU,
    ['Türevin tanımı', 'Anlık değişim hızı', 'Türev kuralları', 'Çarpım ve bölüm', 'Zincir kuralı', 'Grafikte türev',
     'Türevlenebilirlik'],
    [sayfa(b, e) for b, e in zip([B1, B2, B3, B4, B5, B6, B7, B8], EK)], sinav='AYT')

# uzun konu adı başlık kutusuna sığsın: eski özetin başlık biçimi korunur
_yol = os.path.join(D, 'konu-ozeti.html')
_h = open(_yol, encoding='utf-8').read()
_eski = f'<br>{KONU} – Konu Özeti</h1>'
assert _eski in _h
open(_yol, 'w', encoding='utf-8').write(_h.replace(_eski, '<br>' + 'Türev 1 – Konu Özeti' + '</h1>'))
