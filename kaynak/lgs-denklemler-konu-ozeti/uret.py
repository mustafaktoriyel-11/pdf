"""8. Sınıf (LGS) Doğrusal Denklemler konu özeti (8 kutu, 8 sayfa). Kullanım: python3 uret.py  ->  konu-ozeti.html"""
import os, sys
from fractions import Fraction as Q
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.dont_write_bytecode = True
from ayt_ozet import *

PID = 'lgs-dogrusal-denklemler-konu-ozeti'
k = kesir
# tema renkleri: ana = turkuaz, ikinci vurgu = amber
K, KK, KA, A, AA, KOYU, SOLUK = '#007A91', '#00525F', '#c9ecf1', '#a86400', '#ffe6a8', '#222', '#5f7378'


def bk(a, b):
    return bk_(kesir(a, b))


def bk_(x):
    return f'<span class="bk">{x}</span>'


def s(x):
    return f'<span>{x}</span>'


def p(a, b):
    return f'{a}<sup>{b}</sup>'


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


def us(a, n, boy):
    """taban + üs (SVG tspan; unicode üst simgeden daha okunaklı)."""
    n = str(n).replace('-', '−')
    return f'{a}<tspan dy="{-boy*.42:g}" font-size="{boy*.68:g}">{n}</tspan><tspan dy="{boy*.42:g}">&#8203;</tspan>'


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


def coz(sol, sag):
    """1. dereceden sol(x) = sag(x) denkleminin kökü (denetim için)."""
    f = lambda x: sol(Q(x)) - sag(Q(x))
    a = f(1) - f(0)
    assert a != 0 and f(2) - f(1) == a
    return -f(0) / a


def eks(x0, x1, y0, y1, bx, by=None, adim=1, ady=1, etiket=True, pay=18):
    """kareli koordinat düzlemi."""
    g = Graf(x0, x1, y0, y1, bx, by, pay)
    izg = [f'<line x1="{g.X(i)}" y1="{g.Y(y0)}" x2="{g.X(i)}" y2="{g.Y(y1)}" stroke="#d3e9ed" stroke-width="1"/>' for i in range(x0, x1 + 1, adim)]
    izg += [f'<line x1="{g.X(x0)}" y1="{g.Y(j)}" x2="{g.X(x1)}" y2="{g.Y(j)}" stroke="#d3e9ed" stroke-width="1"/>' for j in range(y0, y1 + 1, ady)]
    g.g = izg + g.g
    if etiket:
        for i in range(x0, x1 + 1, adim):
            if i:
                g.isaret_x(i)
        for j in range(y0, y1 + 1, ady):
            if j:
                g.isaret_y(j)
        g.yazi(0, 0, 'O', '#222', 12, 'end', -5, 14)
    return g


# ================= 1. Denge terazisi =================
def terazi(x0, y0, sol, sag, baslik):
    g = [yazi(x0 + 150, y0 + 14, baslik, KK, 16)]
    taban = y0 + 66
    for ox, parca in ((x0 + 8, sol), (x0 + 166, sag)):
        gen = [30 if p == 'x' else 40 for p in parca]
        x = ox + (126 - sum(gen) - 3 * (len(gen) - 1)) / 2
        for p, w in zip(parca, gen):
            if p == 'x':
                g.append(dik(x, taban - 30, w, 30, KA, K, 1.6, 4) + yazi(x + w / 2, taban - 9, 'x', KK, 17))
            else:
                g.append(daire(x + w / 2, taban - 17, 17, AA, A) + yazi(x + w / 2, taban - 12, p, KK, 15))
            x += w + 3
        g.append(cz(ox, taban + 1, ox + 126, taban + 1, KK, 4))
    g.append(cz(x0 + 71, taban + 3, x0 + 229, taban + 3, KK, 2))
    g.append(f'<path d="M{x0+150} {taban+3}l-14 24h28z" fill="{K}"/>')
    return ''.join(g)


S1 = svg(640, 204,
         terazi(0, 0, ['x', 'x', 'x', '2'], ['x', '10'], '3x + 2 = x + 10'),
         terazi(336, 0, ['x', 'x', '2'], ['10'], 'iki taraftan x al: 2x + 2 = 10'),
         terazi(0, 108, ['x', 'x'], ['8'], 'iki taraftan 2 al: 2x = 8'),
         terazi(336, 108, ['x'], ['4'], 'iki tarafı 2’ye böl: x = 4'))
assert coz(lambda x: 3 * x + 2, lambda x: x + 10) == 4
assert coz(lambda x: 5 * x - 4, lambda x: 2 * x + 11) == 5 and coz(lambda x: 7 - 3 * x, lambda x: 22) == -5
assert coz(lambda x: 4 * x + 3, lambda x: 31) == 7 and coz(lambda x: 6 * x - 5, lambda x: 2 * x + 19) == 6
assert coz(lambda x: 9 - 2 * x, lambda x: x - 12) == 7 and coz(lambda x: 2 * x + 5, lambda x: 17) == 6
B1 = kutu(1, 'Denklem Çözme', 'Eşitliğin iki tarafına aynı işlemi yaparsan denge bozulmaz. Amaç x’i yalnız bırakmak.',
    S1 + kosul('Terazide her kutu aynı x’tir; yuvarlaklar bilinen ağırlıklardır.'),
    ornek(1, '5x − 4 = 2x + 11 ise x kaçtır?', ['5x − 2x = 11 + 4', '3x = 15'], 'x = 5'),
    ornek(2, '7 − 3x = 22 ise x kaçtır?', ['−3x = 15', 'İki tarafı −3’e böl.'], 'x = −5'),
    dene('4x + 3 = 31 ise x kaçtır?', '7') + dene('6x − 5 = 2x + 19 ise x kaçtır?', '6') + dene('9 − 2x = x − 12 ise x kaçtır?', '7')
    + hata('2x + 5 = 17', '2x = 22', '2x = 12', '+5 karşı tarafa −5 olarak geçer.'))


# ================= 2. Parantez ve kesir: şerit modeli =================
def serit_(y, adet, dolu, renk, dolgu, ic, w=84, x0=110):
    return ''.join(dik(x0 + i * w, y, w, 34, dolgu if i < dolu else '#fff', renk, 1.6) + (yazi(x0 + i * w + w / 2, y + 23, ic, KK, 15) if ic and i < dolu else '')
                   for i in range(adet))


S2 = svg(640, 196,
         yazi(362, 16, 'x (tamamı 6 eş parça)', KK, 15), serit_(24, 6, 6, K, '#ecf9fb', ''),
         yazi(100, 93, 'x/2', K, 17, 'end'), serit_(70, 6, 3, K, KA, ''),
         yazi(100, 135, 'x/3', A, 17, 'end'), serit_(112, 6, 2, A, AA, ''),
         ayrac(110, 530, 158, KK), yazi(320, 188, 'x/2 + x/3 = 5 parça = 20  →  1 parça 4, x = 24', KK, 16))
assert coz(lambda x: x / 2 + x / 3, lambda x: 20) == 24
assert coz(lambda x: 3 * (x - 2), lambda x: x + 8) == 7 and coz(lambda x: x / 4 + Q(1, 2), lambda x: 2) == 6
assert coz(lambda x: 2 * (x + 5), lambda x: 24) == 7 and coz(lambda x: x / 3 - 2, lambda x: 4) == 18
assert coz(lambda x: Q(1, 2) * x + 3, lambda x: 7) == 8 and coz(lambda x: x / 2 + 3, lambda x: 7) == 8
B2 = kutu(2, 'Parantezli ve Kesirli Denklemler', 'Parantezi dağıt. Kesir varsa iki tarafı paydaların ortak katıyla çarp.',
    S2 + ff(f'{k("x", 2)} + {k("x", 3)} = 20', '3x + 2x = 120', 'x = 24') + kosul('Burada iki tarafın her terimi 6 ile çarpıldı.'),
    ornek(1, '3(x − 2) = x + 8 ise x kaçtır?', ['3x − 6 = x + 8', '2x = 14'], 'x = 7'),
    ornek(2, f'{k("x", 4)} + {k(1, 2)} = 2 ise x kaçtır?', ['4 ile çarp: x + 2 = 8'], 'x = 6'),
    dene('2(x + 5) = 24 ise x kaçtır?', '7') + dene(f'{k("x", 3)} − 2 = 4 ise x kaçtır?', '18') + dene('0,5x + 3 = 7 ise x kaçtır?', '8')
    + hata(f'{k("x", 2)} + 3 = 7 (2 ile çarpılıyor)', 'x + 3 = 14', 'x + 6 = 14', '2 ile her terim çarpılır, 3 de.'))


# ================= 3. Koordinat sistemi =================
g = eks(-6, 6, -5, 5, 40, 24)
for ad, x, y, dx in (('A', 3, 2, 1), ('B', -4, 3, -1), ('C', -2, -3, -1), ('D', 4, -2, 1)):
    g.cizgi_px(g.X(x), g.Y(0), g.X(x), g.Y(y), A, 1.6, True)
    g.cizgi_px(g.X(0), g.Y(y), g.X(x), g.Y(y), A, 1.6, True)
    g.nokta(x, y, K)
    g.yazi(x, y, f'{ad}({x}, {y})'.replace('-', '−'), KK, 13, 'middle', 4 * dx, -9 if y > 0 else 19)
for ad, x, y in (('1. bölge (+, +)', 3, 4.25), ('2. bölge (−, +)', -3, 4.25), ('3. bölge (−, −)', -3.5, -4.6), ('4. bölge (+, −)', 3.5, -4.6)):
    g.yazi(x, y, ad, A, 13)
S3 = g.svg()
B3 = kutu(3, 'Koordinat Sistemi, Sıralı İkili', '(a, b) sıralı ikilisinde a yatay (x), b dikey (y) konumdur. Önce sağa–sola, sonra yukarı–aşağı git.',
    S3 + kosul('Eksenlerin üzerindeki noktalar hiçbir bölgede değildir. O(0, 0): orijin.'),
    ornek(1, 'K(−5, 7) noktası hangi bölgededir?', ['x negatif, y pozitif'], '2. bölge'),
    ornek(2, 'Orijinden 3 birim sola, 6 birim yukarı gidince hangi noktaya varılır?', ['Sola: x = −3', 'Yukarı: y = 6'], '(−3, 6)'),
    dene('(6, −1) noktası hangi bölgededir?', '4. bölge') + dene('(0, −8) noktası hangi eksenin üzerindedir?', 'y ekseni')
    + dene('(2, 3) noktası 5 birim sola ötelenirse hangi nokta olur?', '(−3, 3)')
    + hata('(2, 5) ile (5, 2)', 'aynı nokta', 'farklı noktalar', 'Sıra önemlidir: ilk sayı her zaman x’tir.'))
assert (2 - 5, 3) == (-3, 3)


# ================= 4. Doğrusal ilişki: kibrit çöpü =================
def kibrit(x, y, adet, a=34):
    def cop(x1, y1, x2, y2):
        ux, uy = (x2 - x1) / a, (y2 - y1) / a
        return (f'<line x1="{x1+3*ux:g}" y1="{y1+3*uy:g}" x2="{x2-6*ux:g}" y2="{y2-6*uy:g}" stroke="#c48a3a" stroke-width="4" stroke-linecap="round"/>'
                + daire(x2 - 5 * ux, y2 - 5 * uy, 3.6, '#b3361f', '#b3361f', 1))
    g = [cop(x, y, x, y + a)]
    n = 1
    for i in range(adet):
        for c in ((x + i * a, y, x + (i + 1) * a, y), (x + (i + 1) * a, y, x + (i + 1) * a, y + a), (x + i * a, y + a, x + (i + 1) * a, y + a)):
            g.append(cop(*c))
            n += 1
    assert n == 3 * adet + 1
    return ''.join(g)


S4 = svg(620, 84, kibrit(34, 10, 1), yazi(51, 72, '1 kare: 4 çöp', KK, 14),
         kibrit(170, 10, 2), yazi(204, 72, '2 kare: 7 çöp', KK, 14),
         kibrit(340, 10, 3), yazi(391, 72, '3 kare: 10 çöp', KK, 14), yazi(540, 34, '…', KK, 30))
tb = ('<table class="tb"><tr><th>Kare sayısı (x)</th><td>1</td><td>2</td><td>3</td><td>4</td></tr>'
      '<tr><th>Çöp sayısı (y)</th><td>4</td><td>7</td><td>10</td><td>13</td></tr></table>')
assert [3 * x + 1 for x in range(1, 5)] == [4, 7, 10, 13]
assert coz(lambda x: 3 * x + 1, lambda x: 46) == 15 and [3 * x + 2 for x in (1, 2, 3)] == [5, 8, 11]
B4 = kutu(4, 'Doğrusal İlişki: Tablo ve Denklem', 'x her 1 arttığında y hep aynı miktarda artıyor ya da azalıyorsa ilişki doğrusaldır.',
    S4 + tb + ff('y = 3x + 1') + kosul('x: bağımsız değişken · y: x’e bağlı olduğu için bağımlı değişken'),
    ornek(1, '10 kare için kaç çöp gerekir?', ['y = 3 · 10 + 1'], '31 çöp'),
    ornek(2, '46 çöple kaç kare yapılır?', ['3x + 1 = 46', '3x = 45'], '15 kare'),
    dene('Aynı dizilişte 20 kare için kaç çöp gerekir?', '61') + dene('x: 1, 2, 3 iken y: 5, 8, 11. y’yi x’e bağlı yaz.', 'y = 3x + 2')
    + dene('Tanesi 8 TL olan x defterin tutarı y TL’dir. Denklemi yaz.', 'y = 8x')
    + hata('Bu modelde bağımlı değişken', 'kare sayısı', 'çöp sayısı', 'Çöp sayısı, seçtiğin kare sayısına göre belli olur.'))


# ================= 5. Grafik çizme =================
g = eks(-3, 8, -5, 4, 36, 23)
g.parca((-0.1, -4.2), (4, 4), K, 3)
for x in (0, 1, 2, 3):
    g.nokta(x, 2 * x - 4, K)
g.nokta(0, -4, A)
g.nokta(2, 0, A)
g.yazi(0, -4, '(0, −4): y eksenini keser', A, 13, 'start', 12, 5)
g.yazi(2, 0, '(2, 0): x eksenini keser', A, 13, 'start', 16, 34)
g.yazi(4, 4, 'y = 2x − 4', KK, 14, 'end', -12, 8)
tb = ('<table class="tb"><tr><th>x</th><td>0</td><td>1</td><td>2</td><td>3</td></tr>'
      '<tr><th>y = 2x − 4</th><td>−4</td><td>−2</td><td>0</td><td>2</td></tr></table>')
assert [2 * x - 4 for x in range(4)] == [-4, -2, 0, 2]
assert coz(lambda x: x + 3, lambda x: 0) == -3 and coz(lambda x: 2 * x, lambda x: 6) == 3
assert coz(lambda x: 3 * x - 9, lambda x: 0) == 3 and coz(lambda x: 4 * x, lambda x: 12) == 3 and Q(12, 3) == 4
B5 = kutu(5, 'Doğrunun Grafiği', 'İki nokta bul, işaretle, cetvelle birleştir. En kolayı eksenleri kestiği noktalardır.',
    tb + g.svg() + ff('y ekseni için x = 0', 'x ekseni için y = 0'),
    ornek(1, 'y = x + 3 doğrusu x eksenini hangi noktada keser?', ['y = 0: x + 3 = 0'], '(−3, 0)'),
    ornek(2, '2x + y = 6 doğrusu eksenleri hangi noktalarda keser?', ['y = 0: x = 3', 'x = 0: y = 6'], '(3, 0) ve (0, 6)'),
    dene('y = 3x − 9 doğrusu x eksenini nerede keser?', '(3, 0)') + dene('y = −x + 5 doğrusu y eksenini nerede keser?', '(0, 5)')
    + dene('4x + 3y = 12 doğrusu eksenleri nerede keser?', '(3, 0) ve (0, 4)')
    + hata('x eksenini kestiği nokta aranırken', 'x = 0 yazmak', 'y = 0 yazmak', 'x ekseninin üzerindeki her noktada y sıfırdır.'))


# ================= 6. Özel doğrular =================
def ozel(ad, p1, p2, renk):
    g = eks(-3, 3, -3, 4, 24, 24, etiket=False, pay=16)
    g.parca(p1, p2, renk, 3.2)
    for i in (-2, 2):
        g.isaret_x(i)
        g.isaret_y(i)
    g.yazi(0, 0, 'O', '#222', 12, 'end', -5, 14)
    return g


g1 = ozel('', (-1.5, -3), (2, 4), K)
g1.nokta(0, 0, A)
g1.nokta(1, 2, K)
g1.yazi(1, 2, '(1, 2)', KK, 12, 'start', 8, 6)
g2 = ozel('', (-3, 3), (3, 3), K)
g2.nokta(0, 3, A)
g3 = ozel('', (-2, -3), (-2, 4), K)
g3.nokta(-2, 0, A)
S6 = yanyana((g1.svg(), 'y = 2x<br>orijinden geçer'), (g2.svg(), 'y = 3<br>x eksenine paralel'), (g3.svg(), 'x = −2<br>y eksenine paralel'))
assert Q(10, 2) == 5 and Q(-12, 3) == -4
B6 = kutu(6, 'Orijinden Geçen ve Eksenlere Paralel Doğrular', 'Sabit terim yoksa doğru orijinden geçer. Tek değişken varsa doğru bir eksene paraleldir.',
    S6 + ffk('a, b, m: sayı<br>m, a, b ≠ 0', 'y = mx', 'y = b', 'x = a'),
    ornek(1, '(4, −1) noktasından geçen, y eksenine paralel doğrunun denklemi nedir?', ['x hep 4 kalır.'], 'x = 4'),
    ornek(2, 'y = mx doğrusu (2, 10) noktasından geçiyorsa m kaçtır?', ['10 = m · 2'], 'm = 5'),
    dene('(−6, 5) noktasından geçen, x eksenine paralel doğrunun denklemi nedir?', 'y = 5') + dene('y = 4x doğrusu orijinden geçer mi?', 'geçer')
    + dene('y = mx doğrusu (3, −12) noktasından geçiyorsa m kaçtır?', '−4')
    + hata('x = 4 doğrusu', 'x eksenine paraleldir', 'y eksenine paraleldir', 'x hep 4’tür, y serbestçe değişir: doğru dik durur.'))


# ================= 7. Eğim =================
g = []
x, y = 34, 150
yol = f'M{x} {y}'
for i in range(4):
    yol += 'v-30h45'
g.append(f'<path d="{yol}V150Z" fill="{KA}" stroke="{KK}" stroke-width="2"/>')
g.append(cz(34, 150, 214, 30, A, 2.6, True))
g.append(cz(34, 164, 214, 164, KOYU, 1.3) + cz(34, 158, 34, 170) + cz(214, 158, 214, 170) + yazi(124, 184, 'yatay: 6 br', KK, 14))
g.append(cz(226, 30, 226, 150, KOYU, 1.3) + cz(220, 30, 232, 30) + cz(220, 150, 232, 150) + yazi(236, 95, 'dikey: 4 br', KK, 14, 'start'))
merd = svg(330, 190, *g)
assert Q(4 * 30, 4 * 45) == Q(2, 3) == Q(4, 6)
g1 = eks(-1, 4, -1, 5, 27, 25, etiket=False, pay=18)
g1.parca((-0.5, 0), (2, 5), K, 3)
g1.yazi(2.2, 1.6, 'sağa doğru', K, 12)
g1.yazi(2.2, 0.8, 'yükselir: +', K, 12)
g2 = eks(-1, 4, -1, 5, 27, 25, etiket=False, pay=18)
g2.parca((-0.5, 5), (3.5, -1), A, 3)
g2.yazi(2.6, 3.6, 'sağa doğru', A, 12)
g2.yazi(2.6, 2.8, 'alçalır: −', A, 12)
S7 = (f'<div style="display:flex;align-items:center;justify-content:space-around;align-self:stretch">{merd}{g1.svg()}{g2.svg()}</div>')
assert Q(8 - 2, 4 - 1) == 2 and Q(7 - 1, 2 - 0) == 3 and Q('0.25') * 12 == 3
B7 = kutu(7, 'Eğim', 'Eğim, dikey değişimin yatay değişime oranıdır. Değeri büyüdükçe (işarete bakmadan) doğru dikleşir.',
    S7 + ff(f'eğim = {k("dikey değişim", "yatay değişim")} = {k(4, 6)} = {k(2, 3)}', 'y = mx + n doğrusunda eğim m'),
    ornek(1, '(1, 2) ve (4, 8) noktalarından geçen doğrunun eğimi kaçtır?', ['Dikey: 8 − 2 = 6, yatay: 4 − 1 = 3'], '6 : 3 = 2'),
    ornek(2, 'Bir rampa yatayda 8 m ilerlerken 1 m yükseliyor. Eğimi kaçtır?', ['dikey : yatay'], bk(1, 8)),
    dene('y = −5x + 2 doğrusunun eğimi kaçtır?', '−5') + dene('(0, 1) ve (2, 7) noktalarından geçen doğrunun eğimi kaçtır?', '3')
    + dene('Eğimi 0,25 olan yol yatayda 12 m ilerlerken kaç m yükselir?', '3 m')
    + hata('y = 3x + 5 doğrusunun eğimi', '5', '3', 'Eğim, x’in katsayısıdır; 5 ise y eksenini kestiği yerdir.'))


# ================= 8. Günlük hayat: mum =================
g = [cz(14, 160, 300, 160, KK, 2.5)]
for i, h in enumerate((24, 20, 16, 12)):
    assert h == 24 - 4 * i
    cx = 46 + i * 72
    g.append(dik(cx - 14, 160 - 5 * h, 28, 5 * h, AA, A, 1.6, 3))
    g.append(cz(cx, 160 - 5 * h, cx, 160 - 5 * h - 6, KOYU, 1.6))
    g.append(f'<path d="M{cx} {160-5*h-24}q9 11 0 18q-9 -7 0 -18z" fill="#f08a1d"/>')
    g.append(yazi(cx, 150, f'{h} cm', KK, 12) + yazi(cx, 180, f'{i}. saat', KK, 13))
mum = svg(310, 186, *g)
g = Graf(0, 7, 0, 24, 34, 6.6, 26)
for j in (8, 16, 24):
    g.isaret_y(j)
for i in (1, 2, 3, 6):
    g.isaret_x(i)
g.parca((0, 24), (6, 0), K, 3)
for i in range(4):
    g.nokta(i, 24 - 4 * i, K)
g.nokta(6, 0, A)
g.yazi(0, 24, 'boy (cm)', KK, 12, 'start', 26, 4)
g.yazi(7, 0, 'saat', KK, 12, 'end', 6, -10)
g.yazi(4, 12, '6. saatte biter', A, 12, 'start')
S8 = f'<div style="display:flex;align-items:center;justify-content:space-around;align-self:stretch">{mum}{g.svg()}</div>'
assert coz(lambda x: 24 - 4 * x, lambda x: 0) == 6
assert 30 + 25 * 8 == 230 and coz(lambda x: 60 - 4 * x, lambda x: 0) == 15
assert 24 - 4 * 5 == 4 and 50 + 20 * 6 == 170 and coz(lambda x: 120 - 8 * x, lambda x: 40) == 10
B8 = kutu(8, 'Günlük Hayatta Doğrusal İlişki', 'y = başlangıç değeri + (1 birimdeki değişim) · x. Azalma varsa değişim eksiyle yazılır.',
    S8 + ff('y = 24 − 4x') + kosul('24 cm’lik mum saatte 4 cm kısalıyor (0 ≤ x ≤ 6).'),
    ornek(1, 'Açılışı 30 TL, her kilometresi 25 TL olan takside 8 km kaç TL tutar?', ['y = 30 + 25x', '30 + 25 · 8'], '230 TL'),
    ornek(2, '60 L su bulunan depodan dakikada 4 L akıyor. Depo kaç dakikada boşalır?', ['60 − 4x = 0'], '15 dakika'),
    dene('Yukarıdaki mumun 5. saatteki boyu kaç cm’dir?', '4 cm') + dene('50 TL’si olan Ece haftada 20 TL biriktiriyor. 6 hafta sonra kaç TL’si olur?', '170 TL')
    + dene('y = 120 − 8x ilişkisinde y = 40 ise x kaçtır?', '10')
    + hata('30 cm’lik mum saatte 2 cm kısalıyor.', 'y = 30x − 2', 'y = 30 − 2x', 'x ile çarpılan, her saat değişen miktardır.'))

yaz(D, PID, 'Doğrusal Denklemler', 'Doğrusal Denklemler – Konu Özeti',
    ['Denklem çözme', 'Koordinat sistemi', 'Doğrusal ilişki', 'Grafik', 'Eğim', 'Günlük hayat'],
    '', 'DOĞRUSAL DENKLEMLER', [[B1], [B2], [B3], [B4], [B5], [B6], [B7], [B8]], sinav='LGS', ders='8. Sınıf Matematik', tema='lgs')
