"""7. Sınıf Cebirsel İfadeler, Denklem, Eşitsizlik ve Algoritma konu özeti (10 kutu, 10 sayfa). python3 uret.py -> konu-ozeti.html"""
import os, sys
from fractions import Fraction as Q
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.dont_write_bytecode = True
from ayt_ozet import *

PID = '7-sinif-cebirsel-dusunme-konu-ozeti'
k = kesir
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



def esit(f, g):
    """iki ifade denk mi (birkaç değerde bağımsız denetim)."""
    return all(f(x) == g(x) for x in map(Q, (-7, -2, 0, 1, 3, 11)))


def coz(sol, sag):
    """birinci dereceden denklem: kök, iki noktadan bulunur ve yerine konur."""
    f = lambda x: sol(Q(x)) - sag(Q(x))
    kok_ = -f(0) / (f(1) - f(0))
    assert f(kok_) == 0
    return kok_


def adim(*x):
    return '<div style="display:flex;gap:8px;justify-content:center;flex-wrap:wrap">' + ''.join(
        f'<span style="background:var(--mz2);border-radius:14px;padding:3px 12px;font-size:12.5px;font-weight:700;color:{KK}">{i}. {m}</span>'
        for i, m in enumerate(x, 1)) + '</div>'


def karo(x, y, tur, w=None):
    """cebir karosu: 'x', 'y', '1'; başında '-' ise eksi (amber)."""
    eksi = tur.startswith('-')
    t = tur.lstrip('-')
    w = w or {'x': 64, 'y': 46, '1': 28}[t]
    return (dik(x, y, w, 28, AA if eksi else KA, A if eksi else KK, 1.6, 4)
            + yazi(x + w / 2, y + 20, ('−' if eksi else '') + t, A if eksi else KK, 14))


def carpi(x, y, w, h=28):
    return cz(x - 2, y + h + 2, x + w + 2, y - 2, '#d02a2a', 2.2)


# ================= 1. terim, katsayı, benzer terim: karolar =================
g = [yazi(330, 34, '3x − 2y + 5', KK, 34)]
for cx, ad, alt in ((242, 'terim: 3x', 'katsayı 3'), (330, 'terim: −2y', 'katsayı −2'), (420, 'terim: 5', 'sabit terim')):
    tx_ = {242: 110, 330: 330, 420: 550}[cx]
    g.append(cz(cx, 44, tx_, 70, K, 1.4))
    g.append(dik(tx_ - 76, 70, 152, 46, '#ecf9fb', K, 1.3, 8) + yazi(tx_, 89, ad, KK, 15) + yazi(tx_, 108, alt, A, 14))
for i in range(3):
    g.append(karo(14 + i * 70, 140, 'x'))
for i in range(2):
    g.append(karo(278 + i * 52, 140, '-y'))
for i in range(5):
    g.append(karo(468 + i * 34, 140, '1'))
g.append(yazi(118, 190, '3x: üç tane x', K, 14) + yazi(327, 190, '−2y: iki tane −y', A, 14) + yazi(550, 190, '5: beş tane 1', K, 14))
S1 = svg(660, 198, *g)
B1 = kutu(1, 'Terim, Katsayı, Sabit Terim',
    'Benzer terimlerin harfli kısmı aynıdır; yalnız benzer terimler birleştirilir.',
    acilim('x, bilmediğimiz ya da değişebilen bir sayıdır. + ve − ile ayrılan her parça bir <b>terim</b>dir.') + S1
    + kosul('4a ile −a benzerdir. 4a ile 4b benzer değildir.'),
    ornek(1, '7k − k + 9 ifadesinin katsayıları ve sabit terimi nedir?', ['k’nin katsayıları: 7 ve −1'], 'sabit terim: 9'),
    ornek(2, '5m + 2n − 3m ifadesini sadeleştir.', ['Benzer terimler: 5m ve −3m'], '2m + 2n'),
    dene('−6t + 4 ifadesinde t’nin katsayısı kaçtır?', '−6') + dene('8a − 3b + 2a ifadesini sadeleştir.', '10a − 3b')
    + dene('x, 3y, −4x, 7 terimlerinden hangileri benzerdir?', 'x ile −4x')
    + hata('4x + 3 ifadesini sadeleştir.', '7x', '4x + 3', '3 sabit terimdir, x’li terimle benzer değildir.'))


# ================= 2. toplama–çıkarma: sıfır çiftleri =================
g = [yazi(10, 22, '(3x + 2) + (2x − 5)', KK, 18, 'start')]
def sira(y, xs, birler, iptal=0):
    h = ''
    for i in range(xs):
        h += karo(40 + i * 70, y, 'x')
    for i, b in enumerate(birler):
        px = 270 + i * 34
        h += karo(px, y, b)
        if i < iptal:
            h += carpi(px, y, 28)
    return h
g.append(sira(36, 3, ['1', '1'], 2) + sira(74, 2, ['-1'] * 5, 2))
g.append(yazi(466, 76, '(+1) + (−1) = 0', A, 15, 'start'))
g.append(cz(20, 116, 640, 116, '#a9d6de', 1.4))
g.append(yazi(10, 142, 'Kalan:', KK, 15, 'start'))
g.append(''.join(karo(80 + i * 66, 126, 'x', 60) for i in range(5)) + ''.join(karo(420 + i * 34, 126, '-1') for i in range(3)))
g.append(yazi(330, 186, '= 5x − 3', K, 20))
S2 = svg(660, 194, *g)
assert esit(lambda x: (3*x+2) + (2*x-5), lambda x: 5*x-3)
assert esit(lambda x: (9*x+4) - (2*x-6), lambda x: 7*x+10) and esit(lambda x: (4*x-1)+(x+8), lambda x: 5*x+7)
assert esit(lambda a: (7*a+2)-(3*a+5), lambda a: 4*a-3) and esit(lambda m: (6-2*m)+(5*m-9), lambda m: 3*m-3)
assert esit(lambda p: 8*p-(3*p-4), lambda p: 5*p+4)
B2 = kutu(2, 'Toplama ve Çıkarma',
    'Toplarken benzer terimleri birleştir; çıkarırken çıkan ifadenin her teriminin işaretini değiştir.',
    S2 + ff('a − (b − c) = a − b + c'),
    ornek(1, '(4x − 1) + (x + 8) işleminin sonucu nedir?', ['4x + x − 1 + 8'], '5x + 7'),
    ornek(2, '(9y + 4) − (2y − 6) işleminin sonucu nedir?', ['9y + 4 − 2y + 6'], '7y + 10'),
    dene('(7a + 2) − (3a + 5) işlemini yap.', '4a − 3') + dene('(6 − 2m) + (5m − 9) işlemini yap.', '3m − 3')
    + dene('8p − (3p − 4) işlemini yap.', '5p + 4')
    + hata('6x − (x − 2)', '5x − 2', '5x + 2', 'Eksi, parantezdeki −2’yi de değiştirir: +2 olur.'))


# ================= 3. dağılma: alan modeli =================
g = [dik(70, 40, 250, 120, KA, KK, 2), dik(320, 40, 200, 120, AA, KK, 2),
     yazi(195, 28, 'x', KK, 18), yazi(420, 28, '4', KK, 18), yazi(50, 107, '3', KK, 20),
     yazi(195, 108, '3 · x = 3x', KK, 20), yazi(420, 108, '3 · 4 = 12', A, 20),
     yazi(295, 190, 'Büyük dikdörtgenin alanı: 3(x + 4) = 3x + 12', K, 17)]
S3 = svg(600, 198, *g)
assert esit(lambda x: 3*(x+4), lambda x: 3*x+12) and esit(lambda x: -2*(x-5), lambda x: -2*x+10)
assert esit(lambda x: 5*(2*x-3), lambda x: 10*x-15) and esit(lambda x: Q(1,2)*(8*x+10), lambda x: 4*x+5)
assert esit(lambda a: 4*(a+7), lambda a: 4*a+28) and esit(lambda y: -3*(2*y-1), lambda y: -6*y+3) and esit(lambda m: Q(2,3)*(6*m-9), lambda m: 4*m-6)
B3 = kutu(3, 'Sayıyla Çarpma (Dağılma)',
    'Parantezin önündeki sayı, parantezdeki her terimle çarpılır.',
    S3 + ff('a(b + c) = ab + ac', '−2(x − 5) = −2x + 10')
    + kosul('Her x için aynı değeri veren 3(x + 4) ile 3x + 12 <b>denk ifadelerdir</b>.'),
    ornek(1, '5(2x − 3) ifadesini parantezsiz yaz.', ['5 · 2x − 5 · 3'], '10x − 15'),
    ornek(2, f'{k(1,2)}(8y + 10) ifadesini parantezsiz yaz.', ['8y’nin yarısı 4y, 10’un yarısı 5'], '4y + 5'),
    dene('4(a + 7) ifadesini parantezsiz yaz.', '4a + 28') + dene('−3(2y − 1) ifadesini parantezsiz yaz.', '−6y + 3')
    + dene(f'{k(2,3)}(6m − 9) ifadesini parantezsiz yaz.', '4m − 6')
    + hata('2(x + 6)', '2x + 6', '2x + 12', '2 sayısı yalnız x ile değil, 6 ile de çarpılır.'))


# ================= 4. denklem: terazi =================
def terazi(cx, y, sol, sag, ad):
    """kefeler: ('k', n) kutu sayısı + birlik ağırlık sayısı."""
    g = [cz(cx - 88, y, cx + 88, y, KK, 4), f'<path d="M{cx} {y+2}l-17 30h34z" fill="{K}"/>']
    for dx, (kutu_, bir) in ((-52, sol), (52, sag)):
        m = cx + dx
        g.append(cz(m - 40, y - 3, m + 40, y - 3, A, 4))
        ust = y - 5
        for i in range(bir):
            g.append(dik(m - 39 + (i % 6) * 13, ust - 13 - (i // 6) * 13, 12, 12, AA, A, 1.1, 2))
        ust -= 13 * ((bir + 5) // 6) + 2
        for i in range(kutu_):
            gen = kutu_ if kutu_ < 3 else 3
            px = m - gen * 13 + (i % 3) * 26
            py = ust - 24 - (i // 3) * 26
            g.append(dik(px + 1, py, 24, 24, KA, KK, 1.6, 4) + yazi(px + 13, py + 17, 'x', KK, 15))
    g.append(yazi(cx, y + 52, ad, KK, 16))
    return ''.join(g)


S4 = svg(660, 160, terazi(105, 92, (2, 3), (0, 11), '2x + 3 = 11'), terazi(330, 92, (2, 0), (0, 8), '2x = 8'),
         terazi(555, 92, (1, 0), (0, 4), 'x = 4'),
         yazi(218, 22, '−3', A, 18), yazi(218, 38, 'iki taraftan', A, 11.5), yazi(218, 62, '→', A, 18),
         yazi(443, 22, '÷2', A, 18), yazi(443, 38, 'iki tarafı', A, 11.5), yazi(443, 62, '→', A, 18))
assert coz(lambda x: 2*x+3, lambda x: 11) == 4 and coz(lambda x: 4*x-5, lambda x: 27) == 8 and coz(lambda x: -3*x+10, lambda x: 31) == -7
assert coz(lambda x: x+9, lambda x: 4) == -5 and coz(lambda x: 6*x-2, lambda x: 40) == 7 and coz(lambda x: x/4+1, lambda x: 6) == 20
B4 = kutu(4, 'Denklem: ax + b = c',
    'Eşitliğin iki tarafına aynı işlemi yap ve x’i yalnız bırak (a ≠ 0).',
    S4 + kosul('Denklemi doğru yapan sayıya <b>çözüm</b> denir.<br>Kontrol: 2 · 4 + 3 = 11 ✓'),
    ornek(1, '4x − 5 = 27 denklemini çöz.', ['4x = 32 (iki tarafa 5 ekle)'], 'x = 8'),
    ornek(2, '−3x + 10 = 31 denklemini çöz.', ['−3x = 21 (iki taraftan 10 çıkar)'], 'x = −7'),
    dene('x + 9 = 4 denklemini çöz.', 'x = −5') + dene('6x − 2 = 40 denklemini çöz.', 'x = 7')
    + dene(f'{k("x",4)} + 1 = 6 denklemini çöz.', 'x = 20')
    + hata('x − 7 = 12', 'x = 5', 'x = 19', '−7’yi yok etmek için iki tarafa 7 eklenir.'))


# ================= 5. iki tarafta x =================
S5 = svg(660, 188, terazi(105, 120, (5, 2), (2, 14), '5x + 2 = 2x + 14'), terazi(330, 120, (3, 2), (0, 14), '3x + 2 = 14'),
         terazi(555, 120, (1, 0), (0, 4), 'x = 4'),
         yazi(218, 26, '−2x', A, 18), yazi(218, 46, 'iki taraftan', A, 11.5), yazi(218, 62, '→', A, 18),
         yazi(443, 26, '−2, ÷3', A, 17), yazi(443, 46, 'iki tarafa', A, 11.5), yazi(443, 62, '→', A, 18))
assert coz(lambda x: 5*x+2, lambda x: 2*x+14) == 4 and coz(lambda x: 7*x-4, lambda x: 3*x+20) == 6
assert coz(lambda x: 2*x+15, lambda x: 7*x-10) == 5 and coz(lambda x: 6*x+1, lambda x: 4*x+9) == 4
assert coz(lambda x: 3*x-8, lambda x: 5*x+2) == -5 and coz(lambda x: 2*(x+3), lambda x: x+11) == 5
B5 = kutu(5, 'İki Tarafta x: ax + b = cx + d',
    'Önce x’li terimleri bir tarafta, sayıları öbür tarafta topla.',
    S5 + kosul('Kontrol: sol taraf 5 · 4 + 2 = 22, sağ taraf 2 · 4 + 14 = 22 ✓'),
    ornek(1, '7x − 4 = 3x + 20 denklemini çöz.', ['4x = 24'], 'x = 6'),
    ornek(2, '2x + 15 = 7x − 10 denklemini çöz.', ['15 + 10 = 7x − 2x, yani 25 = 5x'], 'x = 5'),
    dene('6x + 1 = 4x + 9 denklemini çöz.', 'x = 4') + dene('3x − 8 = 5x + 2 denklemini çöz.', 'x = −5')
    + dene('2(x + 3) = x + 11 denklemini çöz.', 'x = 5')
    + hata('8x = 3x + 10', '11x = 10', '5x = 10', '3x’i yok etmek için iki taraftan 3x çıkarılır.'))


# ================= 6. problem: çubuk modeli =================
def cubuk(x, y, w, ic, dolgu=KA, renk=KK):
    return dik(x, y, w, 36, dolgu, renk, 1.8, 3) + yazi(x + w / 2, y + 24, ic, renk, 17)


g = [yazi(330, 18, 'İki sayının toplamı 50. Büyük sayı, küçüğün 3 katından 2 fazla.', KK, 15),
     yazi(100, 62, 'küçük sayı', KK, 14, 'end'), cubuk(112, 38, 110, 'x'),
     yazi(100, 116, 'büyük sayı', KK, 14, 'end'), cubuk(112, 92, 110, 'x'), cubuk(222, 92, 110, 'x'), cubuk(332, 92, 110, 'x'),
     cubuk(442, 92, 52, '2', AA, A),
     f'<path d="M508 40h12v86h-12" fill="none" stroke="{A}" stroke-width="2.2"/>', yazi(532, 89, 'toplam 50', A, 16, 'start'),
     yazi(330, 165, 'x + 3x + 2 = 50  →  4x = 48  →  x = 12', K, 18),
     yazi(330, 189, 'Sayılar 12 ve 38.  Kontrol: 12 + 38 = 50 ✓', KK, 15)]
S6 = svg(660, 198, *g)
assert coz(lambda x: x+3*x+2, lambda x: 50) == 12 and 3*12+2 == 38
assert coz(lambda x: 3*x-7, lambda x: 29) == 12 and coz(lambda x: x+(x+4), lambda x: 30) == 13
assert coz(lambda x: 5*x+6, lambda x: 41) == 7 and coz(lambda x: x+2*x, lambda x: 36) == 12 and coz(lambda x: x+(x+1), lambda x: 45) == 22
B6 = kutu(6, 'Denklem Problemleri',
    'Bilinmeyene x de, cümleyi denkleme çevir, çöz ve sonucu soruda kontrol et.',
    adim('x’i seç', 'denklemi kur', 'çöz', 'kontrol et') + S6,
    ornek(1, 'Bir sayının 3 katının 7 eksiği 29’dur. Sayı kaçtır?', ['3x − 7 = 29, 3x = 36'], 'x = 12'),
    ornek(2, 'Elif, kardeşinden 4 yaş büyüktür. Yaşları toplamı 30. Kardeş kaç yaşında?', ['x + (x + 4) = 30, 2x = 26'], '13'),
    dene('Bir sayının 5 katının 6 fazlası 41’dir. Sayı kaç?', '7') + dene('Bir sınıfta 36 öğrenci var. Kızlar erkeklerin 2 katı. Erkek kaç?', '12')
    + dene('Ardışık iki sayının toplamı 45. Küçüğü kaç?', '22')
    + hata('“x’in 4 eksiğinin 2 katı”', '2x − 4', '2(x − 4)', 'Önce 4 çıkarılır, sonucun tamamı 2 ile çarpılır.'))


# ================= 7. eşitsizlik: sayı doğrusu =================
def sayi_dogrusu(y, a, b, nokta, yon, dolu, baslik, renk=K, x0=190, ara=42):
    X = lambda v: x0 + (v - a) * ara
    g = [yazi(20, y + 6, baslik, renk, 19, 'start'), cz(X(a) - 22, y, X(b) + 22, y, KOYU, 1.6)]
    for v in range(a, b + 1):
        g.append(cz(X(v), y - 6, X(v), y + 6) + yazi(X(v), y + 25, str(v).replace('-', '−'), KOYU, 13))
    son = X(b) + 26 if yon > 0 else X(a) - 26
    g.append(cz(X(nokta), y, son, y, renk, 6))
    g.append(uc(son + yon * 8, y, 'sag' if yon > 0 else 'sol', renk))
    g.append(daire(X(nokta), y, 8, renk if dolu else '#fff', renk, 3))
    return ''.join(g)


S7 = svg(660, 180, sayi_dogrusu(34, -3, 6, 2, 1, False, 'x &gt; 2'), yazi(400, 16, '2 dahil değil: boş nokta', K, 13),
         sayi_dogrusu(108, -3, 6, 2, -1, True, 'x ≤ 2', A), yazi(400, 90, '2 dahil: dolu nokta', A, 13),
         yazi(330, 168, '&gt; büyüktür  ·  &lt; küçüktür  ·  ≥ büyük ya da eşit  ·  ≤ küçük ya da eşit', KK, 13.5))
assert 7 + 3 > 8 and not (5 + 3 > 8)
assert [x for x in range(-3, 4) if x >= -1][0] == -1
B7 = kutu(7, 'Eşitsizlik ve Çözümü',
    'Eşitsizliği doğru yapan sayıların her biri bir çözümdür; çözüm çoğu zaman tek sayı değildir.',
    S7 + kosul('x + 3 &gt; 8 için: x = 7 çözümdür (10 &gt; 8 ✓), x = 5 değildir (8 &gt; 8 ✗).'),
    ornek(1, 'Bir oyuncağa binmek için boy en az 120 cm olmalı. Boy b ise eşitsizliği yaz.', ['“En az 120”: 120 ve daha fazlası'], 'b ≥ 120'),
    ornek(2, 'x + 4 &lt; 10 eşitsizliğini çöz.', ['İki taraftan 4 çıkar.'], 'x &lt; 6'),
    dene('“s, en çok 50’dir” cümlesini eşitsizlikle yaz.', 's ≤ 50') + dene('x − 5 ≥ 2 eşitsizliğini çöz.', 'x ≥ 7')
    + dene('n ≤ 3 eşitsizliğini sağlayan en büyük tam sayı kaç?', '3')
    + hata('x &lt; 4 için en büyük tam sayı', '4', '3', '4 sayısı 4’ten küçük değildir.'))


# ================= 8. negatifle çarpınca yön değişir =================
X = lambda v: 330 + v * 56
g = [cz(30, 110, 630, 110, KOYU, 1.8), uc(640, 110, 'sag', KOYU)]
for v in range(-5, 6):
    g.append(cz(X(v), 104, X(v), 116) + yazi(X(v), 137, str(v).replace('-', '−'), KOYU, 14))
for a, b, r, h in ((2, -2, K, 70), (4, -4, A, 98)):
    g.append(f'<path d="M{X(a)} 102Q{X(0)} {102-h*1.6:g} {X(b)+9} 98" fill="none" stroke="{r}" stroke-width="2.2"/>')
    g.append(f'<path d="M{X(b)} 104l3 -14l11 9z" fill="{r}"/>')
    g.append(daire(X(a), 110, 7, r, r) + daire(X(b), 110, 7, r, r))
g.append(yazi(X(0), 14, '(−1) ile çarp: sayılar 0’ın öbür yanına geçer', KK, 14))
g.append(yazi(X(3), 164, '2 &lt; 4', KK, 20) + yazi(X(-3), 164, '−2 &gt; −4', KK, 20))
S8 = svg(660, 172, *g)


def cozum_kumesi(f):
    return {Q(i, 4) for i in range(-200, 201) if f(Q(i, 4))}


assert cozum_kumesi(lambda x: -2*x < 10) == cozum_kumesi(lambda x: x > -5)
assert cozum_kumesi(lambda x: 5*x-3 < 2*x+12) == cozum_kumesi(lambda x: x < 5)
assert cozum_kumesi(lambda x: 3*x+1 >= 16) == cozum_kumesi(lambda x: x >= 5)
assert cozum_kumesi(lambda x: -x/3 > 2) == cozum_kumesi(lambda x: x < -6)
assert cozum_kumesi(lambda x: 2*x+9 <= 6*x+1) == cozum_kumesi(lambda x: x >= 2)
B8 = kutu(8, 'Eşitsizlikte İşlemler',
    'Negatif sayıyla çarpar ya da bölersen eşitsizliğin yönü değişir.',
    S8 + kosul('Toplama, çıkarma ve pozitif sayıyla çarpma, bölme yönü değiştirmez.'),
    ornek(1, '−2x &lt; 10 eşitsizliğini çöz.', ['İki tarafı −2’ye böl, yön değişsin.'], 'x &gt; −5'),
    ornek(2, '5x − 3 &lt; 2x + 12 eşitsizliğini çöz.', ['3x &lt; 15'], 'x &lt; 5'),
    dene('3x + 1 ≥ 16 eşitsizliğini çöz.', 'x ≥ 5') + dene(f'−{k("x",3)} &gt; 2 eşitsizliğini çöz.', 'x &lt; −6')
    + dene('2x + 9 ≤ 6x + 1 eşitsizliğini çöz.', 'x ≥ 2')
    + hata('−x &lt; 7', 'x &lt; −7', 'x &gt; −7', '(−1) ile çarpınca &lt; işareti &gt; olur.'))


# ================= 9. ispat: eşleşen noktalar =================
def cift(x, y, n, renk, dolgu, tek=True):
    g = []
    for i in range(n):
        g.append(dik(x + i * 30 - 4, y - 13, 26, 56, 'none', '#9fc9d1', 1.2, 13))
        g.append(daire(x + i * 30 + 9, y, 9, dolgu, renk) + daire(x + i * 30 + 9, y + 30, 9, dolgu, renk))
    if tek:
        g.append(daire(x + n * 30 + 9, y, 9, AA, A, 2.4))
    return ''.join(g)


g = [cift(14, 34, 3, KK, KA), yazi(75, 100, '7 = 2 · 3 + 1', KK, 15), yazi(165, 56, '+', KK, 28),
     cift(196, 34, 2, KK, KA), yazi(242, 100, '5 = 2 · 2 + 1', KK, 15), yazi(318, 56, '=', KK, 28),
     cift(350, 34, 5, KK, KA, False),
     dik(500 - 4, 21, 26, 56, AA, A, 2, 13), daire(509, 34, 9, AA, A, 2.4), daire(509, 64, 9, AA, A, 2.4),
     yazi(432, 100, '12 = 2 · 6', KK, 15), yazi(590, 44, 'iki “tek”', A, 14), yazi(590, 64, 'eşleşti', A, 14),
     yazi(330, 140, '(2a + 1) + (2b + 1) = 2a + 2b + 2 = 2(a + b + 1)', K, 18),
     yazi(330, 166, '2 ile bir tam sayının çarpımı: çift sayı', KK, 14)]
S9 = svg(660, 174, *g)
assert 7 + 5 == 12
for a in range(-6, 7):
    for b in range(-6, 7):
        assert (2*a+1 + 2*b+1) % 2 == 0 and (2*a + 2*b+1) % 2 == 1 and (a + a+1) % 2 == 1 and ((2*a+1) + (2*a+3)) % 4 == 0
        assert (2*a + 2*b) % 2 == 0 and (5*(2*a)) % 2 == 0
B9 = kutu(9, 'Varsayım ve Cebirsel İspat',
    'Birkaç örnek yalnız varsayım verir; harflerle gösterirsen her tam sayı için ispatlarsın.',
    acilim('k, a, b tam sayı olmak üzere <b>çift sayı 2k</b>, <b>tek sayı 2k + 1</b> ile gösterilir.') + S9,
    ornek(1, 'Bir çift ile bir tek sayının toplamı tek midir?', ['2a + (2b + 1) = 2(a + b) + 1'], 'Evet, tektir.'),
    ornek(2, 'Ardışık iki tam sayının toplamı nasıl bir sayıdır?', ['n + (n + 1) = 2n + 1'], 'tek sayı'),
    dene('2a + 2b toplamını 2 parantezine alarak yaz. Toplam tek mi, çift mi?', '2(a + b), çift')
    + dene('k tam sayı ise 2k + 7 tek mi, çift mi?', 'tek')
    + dene('Ardışık iki tek sayı: 2k + 1 ve 2k + 3. Toplamları 4’ün katı mı?', 'evet: 4(k + 1)')
    + hata('“3, 5, 7 asal; öyleyse her tek sayı asaldır.”', 'ispatlandı', 'yanlış: 9',
           'Tek bir aykırı örnek, varsayımı çürütür.'))


# ================= 10. algoritma: akış şeması =================
def ok_(x1, y1, x2, y2):
    g = cz(x1, y1, x2, y2, KK, 1.8)
    return g + (uc(x2, y2, 'asagi', KK) if x1 == x2 else uc(x2, y2, 'sag' if x2 > x1 else 'sol', KK))


g = [dik(120, 4, 120, 32, KA, KK, 1.8, 16) + yazi(180, 25, 'Başla', KK, 14), ok_(180, 36, 180, 52),
     f'<path d="M122 52H258L238 86H102Z" fill="#fff" stroke="{KK}" stroke-width="1.8"/>' + yazi(180, 74, 'n sayısını al', KK, 14),
     ok_(180, 86, 180, 104),
     f'<path d="M180 104L292 140L180 176L68 140Z" fill="{AA}" stroke="{A}" stroke-width="1.8"/>' + yazi(180, 138, 'n, 2 ile tam', KOYU, 13) + yazi(180, 156, 'bölünür mü?', KOYU, 13),
     cz(68, 140, 52, 140), ok_(52, 140, 52, 200), yazi(38, 132, 'Evet', K, 14),
     cz(292, 140, 308, 140), ok_(308, 140, 308, 200), yazi(324, 132, 'Hayır', A, 14),
     f'<path d="M26 200H116L100 234H10Z" fill="#fff" stroke="{KK}" stroke-width="1.8"/>' + yazi(63, 222, '“çift” yaz', KK, 13),
     f'<path d="M270 200H362L346 234H254Z" fill="#fff" stroke="{KK}" stroke-width="1.8"/>' + yazi(308, 222, '“tek” yaz', KK, 13),
     cz(63, 234, 63, 254), ok_(63, 254, 120, 254), cz(308, 234, 308, 254), ok_(308, 254, 240, 254),
     dik(120, 238, 120, 32, KA, KK, 1.8, 16) + yazi(180, 259, 'Bitir', KK, 14),
     dik(392, 30, 262, 214, '#fff', K, 1.4, 8), yazi(408, 54, 'Sözde kod', A, 14, 'start')]
for i, (m, gir) in enumerate((('BAŞLA', 0), ('n sayısını al', 0), ('EĞER n ÷ 2 kalansız ise', 0), ('“çift” yaz', 1),
                            ('DEĞİLSE', 0), ('“tek” yaz', 1), ('BİTİR', 0))):
    g.append(yazi(408 + gir * 22, 82 + i * 25, m, KK, 14, 'start'))
S10 = svg(660, 276, *g)


b_ = 2 * 6
b_ = b_ - 5
assert b_ == 7 and Q(250, 100) == Q('2.5') and abs(-8) == 8 and Q(4 + 8 + 9, 3) == 7
t, i = 0, 1
while i <= 4:
    t += i
    i += 1
assert t == 10
B10 = kutu(10, 'Algoritma',
    'Algoritma, bir işi bitiren sıralı ve açık adımlardır: cümleyle, sözde kodla ya da şemayla yazılır.',
    S10 + kosul('Oval: başla/bitir · Paralelkenar: veri al/yaz · Eşkenar dörtgen: karar · Dikdörtgen: işlem'),
    ornek(1, '“Santimetre olarak uzunluğu al. 100’e böl. Sonucu yaz.” Girdi 250 ise çıktı nedir?', ['250 ÷ 100'], '2,5'),
    ornek(2, '“Sayıyı al. Negatifse işaretini değiştir. Sayıyı yaz.” Girdi −8 ise çıktı nedir?', ['−8 negatif, işareti değişir.'], '8'),
    dene('“Üç sayıyı al, topla, 3’e böl.” Girdiler 4, 8, 9 ise çıktı?', '7')
    + dene('a = 6. “a’yı 2 ile çarp, sonuçtan 5 çıkar, bulduğunu yaz.” Çıktı?', '7')
    + dene('T = 0. 1’den 4’e kadar her sayıyı T’ye ekle. T kaç olur?', '10')
    + hata('“x’i yaz” adımı, “x’e değer ver” adımından önce gelirse?', 'sorun olmaz', 'sıra yanlış',
           'Adımlar yukarıdan aşağı sırayla yapılır.'))

yaz(D, PID, 'Cebirsel Düşünme', 'Cebir ve Algoritma – Konu Özeti',
    ['Cebirsel ifadeler', 'Dağılma', 'Denklemler', 'Problemler', 'Eşitsizlikler', 'İspat', 'Algoritma'],
    '', 'CEBİRSEL İFADELER, DENKLEM, EŞİTSİZLİK, ALGORİTMA',
    [[B1], [B2], [B3], [B4], [B5], [B6], [B7], [B8], [B9], [B10]], ders='7. Sınıf Matematik', tema='lgs')
