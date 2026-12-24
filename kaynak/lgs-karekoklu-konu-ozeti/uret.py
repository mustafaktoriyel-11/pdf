"""8. Sınıf (LGS) Kareköklü İfadeler konu özeti (8 kutu, 8 sayfa). Kullanım: python3 uret.py  ->  konu-ozeti.html"""
import os, sys
from fractions import Fraction as Q
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.dont_write_bytecode = True
from ayt_ozet import *

PID = 'lgs-karekoklu-ifadeler-konu-ozeti'
k = kesir
# tema renkleri: ana = turkuaz, ikinci vurgu = amber
K, KK, KA, A, AA, KOYU, SOLUK = '#007A91', '#00525F', '#c9ecf1', '#a86400', '#ffe6a8', '#222', '#5f7378'


def s(x):
    return f'<span>{x}</span>'


def r(x, a=''):
    """HTML'de a√x."""
    return f'{a}{kok(x)}'


def ff(*x):
    return formul(*[s(i) for i in x])


def kosul(m):
    return f'<div class="kural" style="font-size:13px">{m}</div>'


def ffk(kos, *f):
    """formüller ve koşul tek satırda (dikey yer az olan kutular)."""
    return ff(*f)[:-6] + f'<div class="kural" style="font-size:12.5px;align-self:center">{kos}</div></div>'


SAYAC = [0]


def hata(durum, yanlis, dogru, neden):
    """'Sık hata' şeridi + tek cümlelik neden."""
    SAYAC[0] = 0
    return (f'<div class="hata"><b class="et">Sık hata</b><div class="d">{durum}<br><span style="font-size:12px;color:#6b4a00">{neden}</span></div>'
            f'<div class="s">{YOK} {yanlis}</div><div class="s">{VAR} {dogru}</div>'
            '</div>')


def dene(soru, cevap):
    """Öğrencinin çözeceği soru; cevap ters yazılır."""
    SAYAC[0] += 1
    return (f'<div style="display:flex;align-items:center;gap:10px;padding:3px 12px;border-top:1px solid var(--kenar);font-size:13.5px">'
            f'<b style="color:{K}">Sen dene {SAYAC[0]}</b><span style="flex:1">{soru}</span>'
            f'<span style="display:inline-block;transform:rotate(180deg);font-size:11px;color:{SOLUK}">Cevap: {cevap}</span></div>'
            + f'<div style="flex:1;min-height:56px;display:flex;flex-direction:column;margin:0 12px 10px;border:1px dashed #9fc9d1;border-radius:10px;'
              f'background:#fff radial-gradient(#b4d3d9 1px,transparent 1.2px) 0 0/18px 18px"><span style="align-self:flex-start;background:#fff;padding:2px 8px;border-radius:10px;font-size:12px;color:{SOLUK}">İşlem alanın</span></div>')


def acilim(m):
    return f'<div class="kural" style="font-size:13px">{m}</div>'


# ---------- SVG ----------
def svg(w, h, *g):
    return f'<svg class="graf" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{"".join(g)}</svg>'


def yazi(x, y, m, renk=KK, boy=15, hiza='middle'):
    return (f'<text x="{x:g}" y="{y:g}" text-anchor="{hiza}" font-family="DejaVu Sans" font-size="{boy}" '
            f'font-weight="700" fill="{renk}">{m}</text>')


def kk(x, y, a, b, boy=17, renk=KK, hiza='middle'):
    """SVG'de a√b (kök çizgisi elle çizilir)."""
    a, b = str(a), str(b)
    wa = len(a) * boy * .7
    wb = sum(.38 if c in ',.' else .7 for c in b) * boy + boy * .1
    w = wa + boy * .56 + wb
    x0 = x - w / 2 if hiza == 'middle' else x - w if hiza == 'end' else x
    g = yazi(x0, y, a, renk, boy, 'start') if a else ''
    s0 = x0 + wa
    g += (f'<path d="M{s0 + boy * .04:g} {y - boy * .34:g}l{boy * .12:g} {-boy * .07:g}l{boy * .17:g} {boy * .39:g}'
          f'L{s0 + boy * .52:g} {y - boy * .95:g}H{s0 + boy * .56 + wb:g}" fill="none" stroke="{renk}" stroke-width="{boy * .095:g}"/>')
    return g + yazi(s0 + boy * .58, y, b, renk, boy, 'start')


def cz(a, b, c, d, renk=KOYU, kal=1.4, kesik=False):
    ek = ' stroke-dasharray="5 4"' if kesik else ''
    return f'<line x1="{a:g}" y1="{b:g}" x2="{c:g}" y2="{d:g}" stroke="{renk}" stroke-width="{kal}"{ek}/>'


def dik(x, y, w, h, dolgu='#fff', renk=KK, kal=1.4, rx=0):
    return (f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{rx}" fill="{dolgu}" '
            f'stroke="{renk}" stroke-width="{kal}"/>')


def daire(x, y, r, dolgu, renk=KK, kal=1.6):
    return f'<circle cx="{x:g}" cy="{y:g}" r="{r}" fill="{dolgu}" stroke="{renk}" stroke-width="{kal}"/>'


def ayrac(x1, x2, y, renk, boy=8):
    return f'<path d="M{x1:g} {y:g}v{boy}H{x2:g}v{-boy}" fill="none" stroke="{renk}" stroke-width="1.6"/>'


def uc(x, y, yon, renk):
    """ok ucu; yon: 'sag', 'sol', 'asagi'."""
    d = {'sag': 'l-9 -5v10z', 'sol': 'l9 -5v10z', 'asagi': 'l-5 -9h10z'}[yon]
    return f'<path d="M{x:g} {y:g}{d}" fill="{renk}"/>'


from math import isqrt, sqrt


def tam(n):
    return isqrt(n) ** 2 == n


def sade(n):
    """√n = a√b (b'de tam kare çarpan kalmaz) -> (a, b)."""
    a = max(i for i in range(1, isqrt(n) + 1) if n % (i * i) == 0)
    return a, n // (a * a)


def izgara(x0, y0, kenar, n, dolgu=KA):
    """kenarı 'kenar' olan kare, n×n parçaya bölünmüş."""
    h = kenar / n
    g = [dik(x0 + i * h, y0 + j * h, h, h, dolgu, '#5f9aa5', 1) for i in range(n) for j in range(n)]
    return ''.join(g) + dik(x0, y0, kenar, kenar, 'none', KK, 2.2)


# ================= 1. Tam kare ve karekök: büyüyen kareler =================
g = []
x = 30
for n in (1, 2, 3, 4):
    e = n * 34
    g.append(izgara(x, 170 - e, e, n))
    g.append(yazi(x + e / 2, 160 - e, f'alan {n * n}', K, 14))
    g.append(ayrac(x, x + e, 176, KK, 6))
    g.append(kk(x + e / 2 + 2, 206, '', n * n, 17, KK, 'end') + yazi(x + e / 2 + 7, 206, f'= {n}', KK, 17, 'start'))
    assert isqrt(n * n) == n
    x += e + 82
S1 = svg(650, 214, *g)
assert isqrt(64) == 8 and isqrt(400) == 20 and tam(64) and tam(400)
assert isqrt(49) == 7 and isqrt(169) == 13 and [n for n in range(20, 31) if tam(n)] == [25]
B1 = kutu(1, 'Tam Kare Sayılar ve Karekök',
    f'Alanı a olan karenin bir kenarı {r("a")} birimdir. n pozitif tam sayıysa {r("n²")} = n olur; n² sayısına <b>tam kare</b> denir.',
    S1,
    ornek(1, f'{r(64)} kaçtır?', ['8 · 8 = 64'], '8'),
    ornek(2, f'400 tam kare midir? {r(400)} kaçtır?', ['20 · 20 = 400'], 'Evet; 20'),
    dene(f'{r(49)} kaçtır?', '7') + dene(f'{r(169)} kaçtır?', '13') + dene('20 ile 30 arasındaki tam kare sayı hangisidir?', '25')
    + hata(f'{r(16)} kaçtır?', '8', '4', 'Karekök, yarısını almak değildir: 4 · 4 = 16.'))


# ================= 2. Tam kare olmayan karekök: sayı doğrusu =================
X = lambda v: 45 + (v - 3) * 190
g = [cz(20, 88, 636, 88, KOYU, 1.8), uc(644, 88, 'sag', KOYU)]
for n in (3, 4, 5, 6):
    g.append(cz(X(n), 79, X(n), 97, KK, 2.4) + yazi(X(n), 118, str(n), KK, 19))
    g.append(kk(X(n), 146, '', n * n, 15, SOLUK))
for i in range(31, 60):
    g.append(cz(X(i / 10), 84, X(i / 10), 92, '#7fa9b1', 1))
for m, renk, alt, ust_ in ((20, K, 4, '4’e yakın'), (32, A, 6, '6’ya yakın')):
    v = sqrt(m)
    g.append(daire(X(v), 88, 7, renk, renk) + cz(X(v), 80, X(v), 54, renk, 1.6, True))
    g.append(kk(X(v), 42, '', m, 20, renk) + yazi(X(v), 16, ust_, renk, 14))
    assert abs(v - alt) < .5
S2 = svg(660, 152, *g)
assert 7 < sqrt(58) < 8 and 64 - 58 < 58 - 49 and 9 < sqrt(85) < 10 and 85 - 81 < 100 - 85
assert 3 < sqrt(12) < 4 and round(sqrt(70)) == 8 and 10 < sqrt(110) < 11 and 6 < sqrt(40) < 7
B2 = kutu(2, 'Karekök Hangi Sayılar Arasında?',
    'Tam kare olmayan sayıyı, kendisinden önceki ve sonraki tam kareler arasına yerleştir.',
    acilim(f'16 &lt; 20 &lt; 25 → 4 &lt; {r(20)} &lt; 5 &nbsp; • &nbsp; 25 &lt; 32 &lt; 36 → 5 &lt; {r(32)} &lt; 6') + S2
    + ffk('a, b, c pozitif', f'a &lt; b &lt; c ise {r("a")} &lt; {r("b")} &lt; {r("c")}')
    + kosul('Sayı hangi tam kareye daha yakınsa, karekökü de o tam karenin köküne daha yakındır.'),
    ornek(1, f'{r(58)} hangi iki doğal sayı arasındadır, hangisine yakındır?', ['49 &lt; 58 &lt; 64; 58, 64’e yakın'], '7 ile 8; 8’e yakın'),
    ornek(2, f'{r(85)} en yakın hangi doğal sayıdır?', ['81 &lt; 85 &lt; 100; 85, 81’e yakın'], '9'),
    dene(f'{r(12)} hangi iki doğal sayı arasındadır?', '3 ile 4') + dene(f'{r(70)} en yakın hangi doğal sayıdır?', '8')
    + dene(f'{r(110)} hangi iki doğal sayı arasındadır?', '10 ile 11')
    + hata(f'{r(40)} hangi iki doğal sayı arasındadır?', '19 ile 21', '6 ile 7', '36 &lt; 40 &lt; 49 olduğu için kök, 6 ile 7 arasındadır; karekök, sayıyı ikiye bölmek değildir.'))


# ================= 3. a√b: eş karelerden büyük kare =================
g = [izgara(70, 34, 156, 3), yazi(148, 20, 'alanı 18', KK, 16)]
for i in range(3):
    for j in range(3):
        g.append(yazi(96 + i * 52, 65 + j * 52, '2', KK, 15))
g.append(ayrac(70, 226, 196, K, 7) + kk(148, 230, 3, 2, 20, K))
g.append(cz(325, 20, 325, 230, '#a9d6de'))
g.append(izgara(424, 34, 156, 2, AA) + yazi(502, 20, 'alanı 12', KK, 16))
for i in range(2):
    for j in range(2):
        g.append(yazi(463 + i * 78, 79 + j * 78, '3', KK, 16))
g.append(ayrac(424, 580, 196, A, 7) + kk(502, 230, 2, 3, 20, A))
S3 = svg(650, 238, *g)
assert sade(18) == (3, 2) and sade(12) == (2, 3) and sade(80) == (4, 5) and 7 * 7 * 2 == 98
assert sade(28) == (2, 7) and sade(45) == (3, 5) and 3 * 3 * 7 == 63 and sade(50) == (5, 2)
B3 = kutu(3, 'a√b Biçiminde Yazma',
    'Kök içindeki tam kare çarpan, karekökü alınarak dışarı çıkar; dışarıdaki katsayı, karesi alınarak içeri girer.',
    acilim(f'Küçük karenin kenarı {r(2)} ise büyük karenin kenarı 3 tane {r(2)}’dir: {r(18)} = {r("9 · 2")} = {r(2, 3)}') + S3
    + ffk('a, b doğal sayı', f'{r("a² · b")} = a{r("b")}'),
    ornek(1, f'{r(80)} sayısını a{r("b")} biçiminde yaz.', [f'{r(80)} = {r("16 · 5")}'], r(5, 4)),
    ornek(2, f'{r(2, 7)} sayısında katsayıyı kök içine al.', [f'{r("7² · 2")} = {r("49 · 2")}'], r(98)),
    dene(f'{r(28)} sayısını a{r("b")} biçiminde yaz.', r(7, 2)) + dene(f'{r(45)} sayısını a{r("b")} biçiminde yaz.', r(5, 3))
    + dene(f'{r(7, 3)} = {r("▢")} ise ▢ kaçtır?', '63')
    + hata(f'{r(50)} = ?', r(2, 25), r(2, 5), 'Dışarıya 25 değil, 25’in karekökü olan 5 çıkar.'))


# ================= 4. Çarpma, bölme: karolu dikdörtgen =================
g = []
h = 62
for i in range(3):
    for j in range(2):
        x, y = 232 + i * h, 36 + j * h
        g.append(dik(x, y, h, h, KA if (i + j) % 2 == 0 else '#fff', '#5f9aa5', 1.2) + yazi(x + h / 2, y + h / 2 + 6, '2', KK, 17))
g.append(dik(232, 36, 3 * h, 2 * h, 'none', KK, 2.4))
g.append(ayrac(232, 232 + 3 * h, 168, K, 7) + kk(232 + 1.5 * h, 202, 3, 2, 19, K))
g.append(f'<path d="M224 36h-7V160h7" fill="none" stroke="{A}" stroke-width="1.6"/>' + kk(206, 104, 2, 2, 19, A, 'end'))
g.append(yazi(232 + 1.5 * h, 22, '6 kare, her birinin alanı 2', SOLUK, 13))
g.append(yazi(448, 92, 'alan = 6 · 2 = 12', KK, 17, 'start'))
g.append(yazi(448, 124, '2 · 3 · √2 · √2 = 12', K, 15, 'start'))
S4 = svg(650, 210, *g)
assert 3 * 2 * 2 == 12 and isqrt(6 * 24) == 12 and tam(6 * 24) and isqrt(98 // 2) == 7 and 98 % 2 == 0
assert isqrt(2 * 32) == 8 and isqrt(75 // 3) == 5 and 2 * 4 * 3 == 24
B4 = kutu(4, 'Çarpma ve Bölme',
    'Çarparken katsayılar kendi arasında, kök içleri kendi arasında çarpılır. Bölmede de aynısı yapılır.',
    acilim(f'({r(2)} · {r(3)}) · ({r(2)} · {r(3)}) = 2 · 3 = 6 olduğundan {r(2)} · {r(3)} = {r(6)}') + S4
    + ffk('a, b ≥ 0<br>bölmede b &gt; 0', f'{r("a")} · {r("b")} = {r("a · b")}', f'{r("a")} : {r("b")} = {r("a : b")}'),
    ornek(1, f'{r(6)} · {r(24)} kaçtır?', [f'{r("6 · 24")} = {r(144)}'], '12'),
    ornek(2, f'{r(98)} : {r(2)} kaçtır?', [f'{r("98 : 2")} = {r(49)}'], '7'),
    dene(f'{r(2)} · {r(32)} kaçtır?', '8') + dene(f'{r(75)} : {r(3)} kaçtır?', '5') + dene(f'{r(2, 3)} · {r(7, 5)} işleminin sonucu nedir?', r(14, 15))
    + hata(f'{r(3, 2)} · {r(3, 4)}', r(3, 8), '24', f'{r(3)} · {r(3)} = 3 olur: 2 · 4 · 3 = 24.'))


# ================= 5. Toplama, çıkarma: eş parçalı şeritler =================
B_ = 78


def serit(x, y, n, dolgu, renk):
    return ''.join(dik(x + i * B_, y, B_, 34, dolgu, renk, 1.8, 3) + kk(x + i * B_ + B_ / 2, y + 23, '', 5, 16) for i in range(n))


g = [serit(40, 30, 2, KA, K), serit(40 + 2 * B_ + 44, 30, 3, AA, A)]
g.append(yazi(40 + 2 * B_ + 22, 55, '+', KK, 24))
g.append(kk(40 + B_, 22, '', 20, 17, K) + kk(40 + 2 * B_ + 44 + 1.5 * B_, 22, '', 45, 17, A))
g.append(serit(128, 104, 2, KA, K) + serit(128 + 2 * B_, 104, 3, AA, A))
g.append(yazi(96, 130, '=', KK, 24))
g.append(ayrac(128, 128 + 5 * B_, 144, KK, 7) + kk(128 + 2.5 * B_, 180, 5, 5, 20))
S5 = svg(650, 188, *g)
assert sade(20) == (2, 5) and sade(45) == (3, 5) and 7 - 3 + 1 == 5 and sade(50) == (5, 2)
assert sade(63) == (3, 7) and sade(24) == (2, 6) and sade(54) == (3, 6) and isqrt(9) + isqrt(16) == 7
B5 = kutu(5, 'Toplama ve Çıkarma',
    'Yalnız kök içleri aynı olan terimler toplanır ya da çıkarılır: katsayılar işleme girer, kök aynen kalır.',
    acilim(f'{r(20)} + {r(45)} = {r(5, 2)} + {r(5, 3)} = {r(5, 5)}  (2 tane ve 3 tane {r(5)}, toplam 5 tane)') + S5
    + ffk('c ≥ 0', f'a{r("c")} + b{r("c")} = (a + b){r("c")}', f'a{r("c")} − b{r("c")} = (a − b){r("c")}'),
    ornek(1, f'{r(6, 7)} − {r(6, 3)} + {r(6)} işleminin sonucu nedir?', ['7 − 3 + 1 = 5'], r(6, 5)),
    ornek(2, f'{r(50)} + {r(2)} işleminin sonucu nedir?', [f'{r(2, 5)} + {r(2)}'], r(2, 6)),
    dene(f'{r(7, 4)} + {r(7, 5)} işleminin sonucu nedir?', r(7, 9)) + dene(f'{r(63)} − {r(7)} işleminin sonucu nedir?', r(7, 2))
    + dene(f'{r(24)} + {r(54)} işleminin sonucu nedir?', r(6, 5))
    + hata(f'{r(9)} + {r(16)} = ?', r(25), '7', 'Kök içleri toplanmaz: 3 + 4 = 7 olur, 5 olmaz.'))


# ================= 6. Doğal sayı yapan çarpan: asal çarpan eşleri =================
def top(x, y, m, yeni=False):
    ek = ' stroke-dasharray="5 4"' if yeni else ''
    return (f'<circle cx="{x}" cy="{y}" r="18" fill="{AA if yeni else KA}" stroke="{A if yeni else KK}" stroke-width="1.8"{ek}/>'
            + yazi(x, y + 6, m, KK, 16))


def sira(y, n, asallar, ek, carpan, sonuc):
    """asallar çiftli (eşler yan yana), son eleman eşsiz; ek = ona eş olan yeni çarpan."""
    g = [kk(20, y + 7, '', n, 21, KK, 'start')]
    x = 130
    for i, q in enumerate(asallar):
        g.append(top(x, y, q))
        if i < len(asallar) - 1:
            x += 44 if i % 2 == 0 else 68
    g.append(top(x + 44, y, ek, True))
    for i in range(len(asallar) // 2):
        g.append(ayrac(130 + i * 112, 174 + i * 112, y + 22, K, 6))
    g.append(ayrac(x, x + 44, y + 22, A, 6))
    g.append(yazi(x + 22, y + 48, 'eşi geldi', A, 13))
    g.append(yazi(430, y + 7, '· ', KK, 20, 'end') + kk(434, y + 7, '', carpan, 20, A, 'start')
             + yazi(500, y + 7, f'→ {sonuc}', K, 20, 'start'))
    return ''.join(g)


S6 = svg(650, 150, sira(26, 12, [2, 2, 3], 3, 3, 6), sira(100, 50, [5, 5, 2], 2, 2, 10))
assert 2 * 2 * 3 == 12 and isqrt(12 * 3) == 6 and tam(12 * 3) and 5 * 5 * 2 == 50 and isqrt(50 * 2) == 10
assert min(k for k in range(2, 99) if tam(28 * k)) == 7 and isqrt(28 * 7) == 14 and 4 * 11 == 44
assert min(k for k in range(2, 99) if tam(45 * k)) == 5 and isqrt(45 * 5) == 15 and 2 * 6 == 12
assert min(k for k in range(2, 99) if tam(32 * k)) == 2 and isqrt(64) == 8 and min(k for k in range(2, 99) if tam(8 * k)) == 2
B6 = kutu(6, 'Sonucu Doğal Sayı Yapan Çarpan',
    'Kök içini asal çarpanlarına ayır. Eşi olmayan her çarpana bir eş getirirsen sonuç doğal sayı olur.',
    S6 + ffk('a doğal sayı', f'{r("a")} · {r("a")} = a')
    + kosul(f'Tek çarpan bu değildir: {r(12)} sayısını {r(12)} ya da {r(27)} ile çarpmak da doğal sayı verir.'),
    ornek(1, f'{r(28)} ile çarpımı doğal sayı olan {r("k")} sayılarında k en az kaçtır? (k doğal sayı, k &gt; 1)', [f'28 = 2 · 2 · 7; 7 eşsiz', f'{r(28)} · {r(7)} = {r(196)} = 14'], '7'),
    ornek(2, f'{r(11, 4)} · {r(11)} kaçtır?', ['4 · 11'], '44'),
    dene(f'{r(45)} · {r(5)} kaçtır?', '15') + dene(f'{r(6, 2)} · {r(6)} kaçtır?', '12')
    + dene(f'{r(32)} · {r("k")} doğal sayı ise 1’den büyük en küçük k doğal sayısı kaçtır?', '2')
    + hata(f'{r(8)} · {r("k")} doğal sayı olsun. 1’den büyük en küçük k doğal sayısı?', '8', '2', f'{r(8)} = {r(2, 2)} olduğundan {r(2)} yeter: {r(16)} = 4.'))


# ================= 7. Ondalık ifadelerin karekökü: yüzlük kare =================
g = []
h = 19
for i in range(10):
    for j in range(10):
        ic = i < 7 and j >= 3
        g.append(dik(130 + i * h, 8 + j * h, h, h, KA if ic else '#fff', '#8fbcc5', .9))
g.append(dik(130, 8, 190, 190, 'none', KK, 2.2) + dik(130, 8 + 3 * h, 7 * h, 7 * h, 'none', K, 3))
g.append(ayrac(130, 130 + 7 * h, 204, K, 7) + yazi(130 + 3.5 * h, 230, '0,7', K, 18))
g.append(yazi(350, 46, 'Büyük kare: 1 birimkare', KK, 15, 'start'))
g.append(yazi(350, 80, 'Boyalı kare: 49 küçük kare', KK, 15, 'start'))
g.append(yazi(350, 104, '= 0,49 birimkare', KK, 15, 'start'))
g.append(yazi(350, 148, 'Bir kenarı: 7 tane 0,1', K, 15, 'start'))
g.append(kk(350, 186, '', '0,49', 21, K, 'start') + yazi(424, 186, '= 0,7', K, 21, 'start'))
S7 = svg(650, 236, *g)
for kare_, kok_ in (('0.49', '0.7'), ('0.81', '0.9'), ('2.25', '1.5'), ('0.04', '0.2'), ('0.64', '0.8'), ('6.25', '2.5'), ('0.09', '0.3')):
    assert Q(kok_) ** 2 == Q(kare_)
B7 = kutu(7, 'Ondalık İfadelerin Karekökü',
    'Ondalık sayıyı paydası 100 (ya da 10 000) olan kesir yap; payın ve paydanın karekökünü ayrı ayrı al.',
    S7 + ff(f'{r("0,49")} = {r(k(49, 100))} = {k(7, 10)} = 0,7'),
    ornek(1, f'{r("0,81")} kaçtır?', [f'{r(k(81, 100))} = {k(9, 10)}'], '0,9'),
    ornek(2, f'{r("2,25")} kaçtır?', [f'{r(k(225, 100))} = {k(15, 10)}'], '1,5'),
    dene(f'{r("0,04")} kaçtır?', '0,2') + dene(f'{r("0,64")} kaçtır?', '0,8') + dene(f'{r("6,25")} kaçtır?', '2,5')
    + hata(f'{r("0,09")} kaçtır?', '0,03', '0,3', '0,3 · 0,3 = 0,09 olur; 0,03 · 0,03 ise 0,0009’dur.'))


# ================= 8. Gerçek sayılar: küme şeması =================
g = [dik(10, 6, 630, 216, '#fff', KK, 2.2, 14), yazi(325, 30, 'GERÇEK SAYILAR', KK, 16)]
g.append(dik(26, 42, 402, 168, '#ecf9fb', K, 1.8, 12) + yazi(40, 64, 'Rasyonel sayılar', K, 15, 'start'))
g.append(dik(44, 76, 250, 124, KA, K, 1.6, 10) + yazi(58, 98, 'Tam sayılar', KK, 14, 'start'))
g.append(dik(60, 110, 134, 78, '#fff', K, 1.6, 9) + yazi(127, 132, 'Doğal sayılar', KK, 13))
g.append(yazi(127, 168, '0 • 7 • ', KK, 16, 'end') if False else '')
g.append(yazi(84, 168, '0', KK, 17) + yazi(120, 168, '7', KK, 17) + kk(162, 168, '', 25, 16))
g.append(yazi(242, 140, '−3', KK, 17) + kk(242, 178, '−', 16, 16))
g.append(yazi(354, 108, '1/2', KK, 17) + yazi(354, 140, '−0,6', KK, 17) + yazi(354, 172, '0,333…', KK, 17))
g.append(kk(354, 200, '', '0,25', 14))
g.append(dik(446, 42, 178, 168, AA, A, 1.8, 12) + yazi(535, 64, 'İrrasyonel sayılar', KK, 13.5))
g.append(kk(490, 112, '', 2, 20) + kk(580, 112, '−', 7, 20) + yazi(535, 156, 'π', KK, 24) + yazi(535, 192, '1,010010001…', KK, 14))
S8 = svg(650, 228, *g)
assert tam(25) and tam(16) and Q('0.5') ** 2 == Q('0.25') and not tam(2) and not tam(7)
assert Q('0.6') ** 2 == Q('0.36') and not tam(12) and isqrt(64) == 8 and not tam(15)
B8 = kutu(8, 'Gerçek Sayılar',
    'a ve b tam sayı, b ≠ 0 iken a/b biçiminde yazılabilen sayı <b>rasyoneldir</b>; yazılamayan gerçek sayı <b>irrasyoneldir</b>.',
    S8 + kosul('Tam kare olmayan doğal sayıların karekökü irrasyoneldir. π de irrasyoneldir; 3, 3,14 ve 22/7 onun yaklaşık değerleridir.'),
    ornek(1, f'{r("0,36")} rasyonel mi, irrasyonel mi?', [f'0,6 = {k(3, 5)}'], 'Rasyonel'),
    ornek(2, f'{r(12)} rasyonel mi, irrasyonel mi?', ['12 tam kare değil.'], 'İrrasyonel'),
    dene(f'−{r(64)} bir tam sayı mıdır?', 'Evet, −8') + dene('0,7777… rasyonel mi, irrasyonel mi?', 'Rasyonel')
    + dene(f'{r(15)} rasyonel mi, irrasyonel mi?', 'İrrasyonel')
    + hata('“π = 22/7 olduğu için π rasyoneldir.”', 'rasyonel', 'irrasyonel', '22/7, π’nin kendisi değil yaklaşık değeridir.'))

# kök işareti: çizgisi √ ile birleşik çizilir (yalnız bu belge)
TEMALAR['lgs'] += '.rad::before{content:"";font-size:1em;flex:none;align-self:stretch;width:.64em;background:currentColor;clip-path:polygon(0 57%,24% 48%,44% 79%,calc(100% - .1em) 0,100% 0,100% .085em,52% 100%,41% 100%,18% 61%,4% 66%)}\n.rad>span{align-self:baseline;border-top:0;margin-left:0;padding:.085em .12em 0;background:linear-gradient(currentColor,currentColor) top left/100% .085em no-repeat}\n'
yaz(D, PID, 'Kareköklü İfadeler', 'Kareköklü İfadeler – Konu Özeti',
    ['Tam kare ve karekök', 'Yaklaşık değer', 'a√b biçimi', 'Dört işlem', 'Doğal sayı yapan çarpan',
     'Ondalık karekök', 'Gerçek sayılar'],
    '', 'KAREKÖKLÜ İFADELER', [[B1], [B2], [B3], [B4], [B5], [B6], [B7], [B8]], sinav='LGS', ders='8. Sınıf Matematik', tema='lgs')
