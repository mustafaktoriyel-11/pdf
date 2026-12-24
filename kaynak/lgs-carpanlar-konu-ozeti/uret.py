"""8. Sınıf (LGS) Çarpanlar ve Katlar konu özeti (8 kutu, 8 sayfa). Kullanım: python3 uret.py  ->  konu-ozeti.html"""
import os, sys
from math import gcd
from fractions import Fraction as Q
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.dont_write_bytecode = True
from ayt_ozet import *

PID = 'lgs-carpanlar-ve-katlar-konu-ozeti'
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


def bol(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def asal(n):
    return n > 1 and len(bol(n)) == 2


def ac(n):
    """asal çarpan listesi (küçükten büyüğe)."""
    r, d = [], 2
    while n > 1:
        while n % d == 0:
            r.append(d)
            n //= d
        d += 1
    return r


def ekok(a, b):
    return a * b // gcd(a, b)


def yaz_(x, y, m, renk=KK, boy=15, hiza='middle'):
    return yazi(x, y, m, renk, boy, hiza)


# ================= 1. Çarpanlar: aynı sayıda kare, farklı dikdörtgenler =================
def dizi(x, y, sat, sut, h=13):
    assert sat * sut == 24
    return ''.join(dik(x + i * h, y + j * h, h, h, KA, KK, 1) for i in range(sut) for j in range(sat))


g = [dizi(12, 4, 1, 24, 18), yazi(456, 19, '1 · 24', K, 18, 'start')]
for x, sat, sut in ((12, 2, 12), (262, 3, 8), (462, 4, 6)):
    g.append(dizi(x, 42, sat, sut, 18))
    g.append(yazi(x + sut * 9, 42 + 4 * 18 + 24, f'{sat} · {sut}', K, 18))
g.append(yazi(325, 170, '24’ün çarpanları: 1, 2, 3, 4, 6, 8, 12, 24', KK, 18))
S1 = svg(650, 180, *g)
assert bol(24) == [1, 2, 3, 4, 6, 8, 12, 24]
assert bol(36) == [1, 2, 3, 4, 6, 9, 12, 18, 36] and len(bol(40)) == 8
assert bol(18) == [1, 2, 3, 6, 9, 18] and len(bol(45)) == 6 and sum(bol(28)) == 56 and bol(16) == [1, 2, 4, 8, 16]
B1 = kutu(1, 'Bir Sayının Çarpanları', 'Bir pozitif tam sayıyı kalansız bölen pozitif tam sayılar, o sayının çarpanlarıdır (bölenleridir).',
    S1 + kosul('Çarpanları ikişer ikişer bul: 1’den başla, çarpımı sayıyı veren eşleri yaz.'),
    ornek(1, '36’nın pozitif çarpanları nelerdir?', ['1·36, 2·18, 3·12, 4·9, 6·6'], '1, 2, 3, 4, 6, 9, 12, 18, 36'),
    ornek(2, '40’ın kaç pozitif çarpanı vardır?', ['1·40, 2·20, 4·10, 5·8'], '8 tane'),
    dene('18’in pozitif çarpanları nelerdir?', '1, 2, 3, 6, 9, 18') + dene('45’in kaç pozitif çarpanı vardır?', '6') + dene('28’in pozitif çarpanlarının toplamı kaçtır?', '56') + hata('16’nın pozitif çarpanları', '2, 4, 8', '1, 2, 4, 8, 16', '1 ve sayının kendisi de çarpandır.'))


# ================= 2. Asal çarpanlar: çarpan ağacı =================
def dugum(x, y, n):
    if asal(n):
        return daire(x, y, 17, '#ffe6a8', A, 2) + yazi(x, y + 6, str(n), KOYU, 16)
    return dik(x - 22, y - 16, 44, 32, KA, KK, 1.6, 8) + yazi(x, y + 6, str(n), KK, 17)


def agac(cx, a, b):
    assert a * b == 60
    g, yap = [], []

    def dal(x, y, n, ac_, derin):
        g.append(dugum(x, y, n))
        if asal(n):
            yap.append(n)
            return
        p, q = ac_
        for xx, m in ((x - ac_w[derin], p), (x + ac_w[derin], q)):
            g.insert(0, cz(x, y, xx, y + 62, KK, 1.5))
            dal(xx, y + 62, m, (ac(m)[0], m // ac(m)[0]), derin + 1)

    ac_w = [70, 36, 24]
    dal(cx, 22, 60, (a, b), 0)
    assert sorted(yap) == [2, 2, 3, 5]
    return ''.join(g)


S2 = svg(650, 196, agac(165, 6, 10), agac(485, 4, 15), cz(325, 10, 325, 160, '#a9d6de', 1.4, True),
         yazi(325, 190, 'İki ağaçta da uçlardaki asal sayılar aynı: 2, 2, 3, 5', KK, 17))
assert [n for n in range(20, 31) if asal(n)] == [23, 29]
assert sorted(set(ac(42))) == [2, 3, 7] and sorted(set(ac(50))) == [2, 5] and sum(n for n in range(10) if asal(n)) == 17
assert sorted(set(ac(70))) == [2, 5, 7] and sorted(set(ac(12))) == [2, 3] and not asal(1)
B2 = kutu(2, 'Asal Sayılar ve Asal Çarpanlar', 'Yalnız iki pozitif çarpanı (1 ve kendisi) olan sayı asaldır: 2, 3, 5, 7, 11, 13, … (1 asal değildir.)',
    S2 + kosul('Bir sayının asal olan çarpanlarına o sayının asal çarpanları denir.'),
    ornek(1, '20 ile 30 arasındaki asal sayılar hangileridir?', ['21 = 3·7, 25 = 5·5, 27 = 3·9'], '23 ve 29'),
    ornek(2, '42’nin asal çarpanları nelerdir?', ['42 = 6 · 7 = 2 · 3 · 7'], '2, 3 ve 7'),
    dene('50’nin asal çarpanları nelerdir?', '2 ve 5') + dene('10’dan küçük asal sayıların toplamı kaçtır?', '17') + dene('70’in asal çarpanları nelerdir?', '2, 5 ve 7') + hata('12’nin asal çarpanları', '1, 2, 3', '2, 3', '1’in tek pozitif çarpanı vardır; asal sayılmaz.'))


# ================= 3. Asal çarpanların çarpımı: bölme listesi =================
g = []
n = 360
asallar = ac(n)
for i, d in enumerate(asallar + [None]):
    y = 26 + i * 34
    renk = {2: K, 3: A, 5: '#12894f'}.get(d, KK)
    g.append(yazi(196, y, str(n), KK, 19, 'end'))
    if d:
        g.append(daire(238, y - 7, 15, '#fff', renk, 2) + yazi(238, y - 1, str(d), renk, 17))
        n //= d
assert n == 1 and asallar == [2, 2, 2, 3, 3, 5]
g.append(cz(214, 4, 214, 236, KOYU, 2))
for i, j, ust, renk in ((0, 2, us(2, 3, 20), K), (3, 4, us(3, 2, 20), A), (5, 5, '5', '#12894f')):
    y1, y2 = 26 + i * 34 - 21, 26 + j * 34 + 7
    g.append(f'<path d="M272 {y1}h10V{y2}h-10" fill="none" stroke="{renk}" stroke-width="2"/>')
    g.append(yazi(300, (y1 + y2) / 2 + 7, ust, renk, 20, 'start'))
g.append(yazi(400, 100, '360 =', KK, 21, 'start') + yazi(400, 134, us(2, 3, 21) + ' · ' + us(3, 2, 21) + ' · 5', KK, 21, 'start'))
g.append(yazi(6, 70, 'Sol: bölümler', SOLUK, 13, 'start') + yazi(6, 92, 'Sağ: asal bölenler', SOLUK, 13, 'start'))
S3 = svg(650, 240, *g)
assert ac(84) == [2, 2, 3, 7] and ac(200) == [2, 2, 2, 5, 5] and ac(48) == [2] * 4 + [3] and ac(90) == [2, 3, 3, 5]
assert 2 ** 2 * 3 * 5 ** 2 == 300 and ac(72) == [2, 2, 2, 3, 3]
B3 = kutu(3, 'Asal Çarpanların Çarpımı Biçiminde Yazma', 'Sayıyı 1 kalana kadar asal sayılara böl. Sağdaki asal sayıların çarpımı, sayının kendisidir.',
    S3 + kosul('Tekrar eden asal çarpanları üslü yaz.'),
    ornek(1, '84’ü asal çarpanlarının çarpımı olarak yaz.', ['84 = 2 · 2 · 3 · 7'], f'{p(2,2)} · 3 · 7'),
    ornek(2, '200’ü asal çarpanlarının çarpımı olarak yaz.', ['200 = 2 · 2 · 2 · 5 · 5'], f'{p(2,3)} · {p(5,2)}'),
    dene('48’i asal çarpanlarının üslü çarpımı olarak yaz.', f'{p(2,4)} · 3') + dene('90’ı asal çarpanlarının üslü çarpımı olarak yaz.', f'2 · {p(3,2)} · 5') + dene(f'{p(2,2)} · 3 · {p(5,2)} hangi sayıdır?', '300') + hata('72’nin asal çarpanlarının çarpımı', '8 · 9', f'{p(2,3)} · {p(3,2)}', '8 ve 9 asal değildir; bölmeyi sürdür.'))


# ================= 4. EBOB: kesişen iki küme =================
def venn(sol, sag, a, b):
    g = [f'<circle cx="245" cy="112" r="106" fill="#c9ecf1" fill-opacity=".6" stroke="{K}" stroke-width="2.4"/>',
         f'<circle cx="405" cy="112" r="106" fill="#ffe6a8" fill-opacity=".55" stroke="{A}" stroke-width="2.4"/>',
         yazi(70, 30, f'{a}’in', K, 17), yazi(70, 52, 'çarpanları', K, 14),
         yazi(580, 30, f'{b}’un', A, 17), yazi(580, 52, 'çarpanları', A, 14)]
    return g


A18, B30 = set(bol(18)), set(bol(30))
ortak = sorted(A18 & B30)
assert sorted(A18 - B30) == [9, 18] and ortak == [1, 2, 3, 6] and sorted(B30 - A18) == [5, 10, 15, 30]
g = venn(None, None, 18, 30)
g[2] = yazi(70, 30, '18’in', K, 17)
g[4] = yazi(580, 30, '30’un', A, 17)
for x, y, m in ((185, 92, 9), (185, 140, 18), (445, 72, 5), (470, 112, 10), (445, 152, 15), (405, 190, 30)):
    g.append(yazi(x, y, str(m), KOYU, 20))
for x, y, m in ((325, 72, 1), (325, 106, 2), (325, 140, 3)):
    g.append(yazi(x, y, str(m), KOYU, 20))
g.append(daire(325, 170, 17, '#fff', KK, 2.6) + yazi(325, 177, '6', KK, 20))
g.append(yazi(325, 244, 'Ortadakiler ortak çarpanlar; en büyüğü: EBOB(18, 30) = 6', KK, 17))
S4 = svg(650, 252, *g)
assert gcd(16, 40) == 8 and gcd(21, 35) == 7 and gcd(12, 32) == 4 and gcd(27, 45) == 9 and gcd(14, 42) == 14 and gcd(20, 30) == 10
B4 = kutu(4, 'En Büyük Ortak Bölen (EBOB)', 'İki doğal sayıyı birlikte kalansız bölen en büyük doğal sayı, bu sayıların EBOB’udur.',
    S4,
    ornek(1, 'EBOB(16, 40) kaçtır?', ['Ortak bölenler: 1, 2, 4, 8'], '8'),
    ornek(2, 'EBOB(21, 35) kaçtır?', ['21 = 3 · 7 ve 35 = 5 · 7'], '7'),
    dene('EBOB(12, 32) kaçtır?', '4') + dene('EBOB(27, 45) kaçtır?', '9') + dene('EBOB(14, 42) kaçtır?', '14') + hata('EBOB(20, 30) kaçtır?', '2', '10', '2 ortak bölendir ama en büyüğü değildir.'))


# ================= 5. EKOK: sayı doğrusunda sıçramalar =================
X = lambda v: 30 + v * 16
g = [cz(20, 112, 628, 112, KOYU, 1.8), uc(638, 112, 'sag', KOYU)]
for v in range(0, 37):
    g.append(cz(X(v), 108, X(v), 116, KOYU, 1))
for v in range(0, 37, 4):
    g.append(yazi(X(v), 134, str(v), K, 14))
    if v < 36:
        g.append(f'<path d="M{X(v)} 108Q{X(v+2)} 58 {X(v+4)} 108" fill="none" stroke="{K}" stroke-width="2.2"/>')
for v in range(0, 37, 6):
    g.append(yazi(X(v), 160, str(v), A, 14))
    if v < 36:
        g.append(f'<path d="M{X(v)} 116Q{X(v+3)} 222 {X(v+6)} 116" fill="none" stroke="none"/>')
        g.append(f'<path d="M{X(v)} 166Q{X(v+3)} 212 {X(v+6)} 166" fill="none" stroke="{A}" stroke-width="2.2"/>')
for v in (12, 24, 36):
    assert v % 4 == 0 and v % 6 == 0
    g.append(f'<rect x="{X(v)-15}" y="119" width="30" height="47" rx="8" fill="none" stroke="#12894f" stroke-width="2.4"/>')
g.append(yazi(30, 44, '4’er 4’er', K, 16, 'start') + yazi(30, 214, '6’şar 6’şar', A, 16, 'start'))
g.append(yazi(325, 246, 'Ortak katlar: 12, 24, 36, …   En küçüğü: EKOK(4, 6) = 12', KK, 17))
S5 = svg(650, 256, *g)
assert [v for v in range(1, 37) if v % 4 == 0 and v % 6 == 0] == [12, 24, 36]
assert ekok(6, 8) == 24 and ekok(5, 15) == 15 and ekok(8, 12) == 24 and ekok(3, 7) == 21 and ekok(10, 25) == 50 and ekok(4, 10) == 20
B5 = kutu(5, 'En Küçük Ortak Kat (EKOK)', 'İki sayma sayısının ikisine de kat olan en küçük pozitif sayı, bu sayıların EKOK’udur.',
    S5,
    ornek(1, 'EKOK(6, 8) kaçtır?', ['8’in katları: 8, 16, 24'], '24'),
    ornek(2, 'EKOK(5, 15) kaçtır?', ['15, zaten 5’in katıdır.'], '15'),
    dene('EKOK(8, 12) kaçtır?', '24') + dene('EKOK(3, 7) kaçtır?', '21') + dene('EKOK(10, 25) kaçtır?', '50') + hata('EKOK(4, 10) kaçtır?', '40', '20', 'İki sayının çarpımı ortak kattır ama her zaman en küçüğü değildir.'))


# ================= 6. Asal çarpanlarla EBOB–EKOK: ortak bölme tablosu =================
a, b = 72, 120
g = [cz(264, 6, 264, 244, KOYU, 2)]
ortak_c, hepsi, y = [], [], 28
for d in (2, 2, 2, 3, 3, 5):
    iki = a % d == 0 and b % d == 0
    assert a % d == 0 or b % d == 0
    hepsi.append(d)
    if iki:
        ortak_c.append(d)
        g.append(dik(80, y - 23, 224, 31, '#ffe6a8', 'none', 0, 7))
    g.append(yazi(288, y, str(d), A if iki else KK, 19))
    g.append(yazi(130, y, str(a), KK, 19) + yazi(220, y, str(b), KK, 19))
    a, b = (a // d if a % d == 0 else a), (b // d if b % d == 0 else b)
    y += 35
g.append(yazi(130, y, str(a), KK, 19) + yazi(220, y, str(b), KK, 19))
assert a == 1 and b == 1 and ortak_c == [2, 2, 2, 3]
ebob_, ekok_ = 1, 1
for d in ortak_c:
    ebob_ *= d
for d in hepsi:
    ekok_ *= d
assert ebob_ == gcd(72, 120) == 24 and ekok_ == ekok(72, 120) == 360
g.append(dik(338, 50, 300, 68, '#ffe6a8', A, 1.8, 10) + yazi(488, 76, 'boyalı satırlar (ikisini de böler)', KOYU, 13)
         + yazi(488, 103, 'EBOB = ' + us(2, 3, 18) + ' · 3 = 24', KK, 18))
g.append(dik(338, 140, 300, 68, '#ecf9fb', K, 1.8, 10) + yazi(488, 166, 'bütün satırlar', KOYU, 13)
         + yazi(488, 193, 'EKOK = ' + us(2, 3, 18) + ' · ' + us(3, 2, 18) + ' · 5 = 360', KK, 18))
S6 = svg(650, 250, *g)
assert gcd(2 ** 2 * 3, 2 * 3 ** 2) == 6 and ekok(2 ** 3 * 5, 2 ** 2 * 5 ** 2) == 200
assert gcd(48, 60) == 12 and ekok(18, 24) == 72 and ekok(2 * 7, 7 ** 2) == 98 and gcd(2 ** 3 * 3, 2 ** 2 * 3 ** 2) == 2 ** 2 * 3
B6 = kutu(6, 'Asal Çarpanlarla EBOB ve EKOK', 'EBOB: ortak asal çarpanların küçük üslüleri. EKOK: bütün asal çarpanların büyük üslüleri çarpılır.',
    S6,
    ornek(1, f'A = {p(2,2)} · 3 ve B = 2 · {p(3,2)} ise EBOB(A, B) kaçtır?', ['Küçük üsler: 2 · 3'], '6'),
    ornek(2, f'EKOK({p(2,3)} · 5, {p(2,2)} · {p(5,2)}) kaçtır?', [f'Büyük üsler: {p(2,3)} · {p(5,2)}'], '200'),
    dene('EBOB(48, 60) kaçtır?', '12') + dene('EKOK(18, 24) kaçtır?', '72') + dene(f'EKOK(2 · 7, {p(7,2)}) kaçtır?', '98') + hata(f'EBOB({p(2,3)} · 3, {p(2,2)} · {p(3,2)})', f'{p(2,3)} · {p(3,2)}', f'{p(2,2)} · 3', 'EBOB’da ortak asalların küçük üssü alınır.'))


# ================= 7. Problemler: parçalama ve üst üste dizme =================
g = [yazi(10, 20, 'Eşit ve en uzun parçalara ayır → EBOB', KK, 16, 'start')]
for y, boy in ((34, 42), (74, 56)):
    g.append(yazi(58, y + 20, f'{boy} cm', KK, 15, 'end'))
    for i in range(boy // gcd(42, 56)):
        g.append(dik(68 + i * 112, y, 112, 28, KA if y == 34 else '#ffe6a8', KK, 2) + yazi(124 + i * 112, y + 20, '14 cm', KOYU, 14))
g.append(yazi(640, 54, 'EBOB(42, 56) = 14', K, 16, 'end'))
g.append(cz(10, 118, 640, 118, '#a9d6de', 1.4, True))
g.append(yazi(10, 142, 'Üst üste dizip aynı boya ulaş → EKOK', KK, 16, 'start'))
for x, h, dolgu in ((150, 8, KA), (270, 12, '#ffe6a8')):
    adet = ekok(8, 12) // h
    for i in range(adet):
        g.append(dik(x, 280 - (i + 1) * h * 5, 90, h * 5, dolgu, KK, 2) + yazi(x + 45, 280 - (i + .5) * h * 5 + 5, f'{h} cm', KOYU, 14))
g.append(cz(120, 160, 390, 160, A, 2, True) + cz(120, 280, 390, 280, KOYU, 2))
g.append(yazi(404, 165, '24 cm', A, 16, 'start') + yazi(640, 230, 'EKOK(8, 12) = 24', K, 16, 'end'))
S7 = svg(650, 290, *g)
assert gcd(45, 60) == 15 and 45 // 15 + 60 // 15 == 7 and ekok(12, 18) == 36
assert 40 // gcd(40, 64) + 64 // gcd(40, 64) == 13 and 28 // gcd(28, 42) + 42 // gcd(28, 42) == 5
assert min(n for n in range(3, 99) if n % 5 == 2 and n % 7 == 2) == 37 and ekok(4, 6) == 12
B7 = kutu(7, 'EBOB – EKOK Problemleri', 'Bütünleri eşit parçalara ayırıyorsan EBOB; eşit aralıkla tekrar edenleri buluşturuyorsan EKOK kullan.',
    S7 + kosul('Artan varsa: EBOB’da önce artanı çıkar, EKOK’ta bulduğun sayıya artanı ekle.'),
    ornek(1, '45 kg pirinç ile 60 kg bulgur karıştırılmadan eşit ve en büyük torbalara konacak. Kaç torba gerekir?', ['EBOB(45, 60) = 15 kg', '45 : 15 + 60 : 15'], '7 torba'),
    ornek(2, 'İki otobüs 12 ve 18 dakikada bir kalkıyor. 09.00’da birlikte kalktılar. Sonraki birlikte kalkış saat kaçta?', ['EKOK(12, 18) = 36 dakika'], '09.36'),
    dene('28 kız ve 42 erkek, yalnız kız ya da yalnız erkek olan eşit ve en kalabalık gruplara ayrılıyor. Kaç grup olur?', '5') + dene('40 m ve 64 m kumaş, eşit ve en uzun parçalara kesiliyor. Toplam kaç parça olur?', '13') + dene('5’e ve 7’ye bölününce 2 kalanını veren, 2’den büyük en küçük sayı kaçtır?', '37') + hata('4 ve 6 günde bir yapılan iki iş en az kaç gün sonra yine aynı gün yapılır?', '2', '12', 'Buluşma günü iki sayının da katıdır: EKOK.'))


# ================= 8. Aralarında asal: ortak çarpan köprüleri =================
def kopru(x, a, b):
    A_, B_ = bol(a), bol(b)
    ara = 42
    xa = lambda i, L: x + (i - (len(L) - 1) / 2) * ara
    g = [yazi(x - 140, 40, str(a), K, 21), yazi(x - 140, 134, str(b), A, 21)]
    ortaklar = sorted(set(A_) & set(B_))
    for d in ortaklar:
        g.append(cz(xa(A_.index(d), A_), 48, xa(B_.index(d), B_), 112, '#12894f', 2.6))
    for L, y, dolgu in ((A_, 32, KA), (B_, 128, '#ffe6a8')):
        for i, d in enumerate(L):
            g.append(daire(xa(i, L), y, 17, dolgu, '#12894f' if d in ortaklar else KK, 3 if d in ortaklar else 1.4)
                     + yazi(xa(i, L), y + 6, str(d), KOYU, 15))
    iyi = gcd(a, b) == 1
    g.append(yazi(x, 172, 'Ortak çarpan: ' + ', '.join(map(str, ortaklar)), KK, 15))
    g.append(yazi(x, 196, 'aralarında asal ✓' if iyi else 'aralarında asal değil ✗', '#12894f' if iyi else '#b3261e', 16))
    return ''.join(g)


S8 = svg(660, 204, kopru(175, 8, 15), kopru(505, 14, 21), cz(336, 12, 336, 196, '#a9d6de', 1.4, True))
assert gcd(8, 15) == 1 and gcd(14, 21) == 7 and gcd(9, 16) == 1 and gcd(26, 39) == 13 and gcd(10, 21) == 1 and gcd(15, 27) == 3
assert len([n for n in range(1, 10) if gcd(n, 5) == 1]) == 8 and gcd(9, 10) == 1
B8 = kutu(8, 'Aralarında Asal Sayılar', '1’den başka ortak pozitif böleni olmayan iki doğal sayı aralarında asaldır.',
    S8 + kosul('Sayıların tek tek asal olması gerekmez. Aralarında asal iki sayıda EBOB = 1, EKOK = sayıların çarpımıdır.'),
    ornek(1, '9 ile 16 aralarında asal mıdır?', [f'9 = {p(3,2)}, 16 = {p(2,4)}'], 'Evet'),
    ornek(2, '26 ile 39 aralarında asal mıdır?', ['26 = 2 · 13, 39 = 3 · 13'], 'Hayır (ortak: 13)'),
    dene('10 ile 21 aralarında asal mıdır?', 'Evet') + dene('15 ile 27 aralarında asal mıdır?', 'Hayır') + dene('10’dan küçük kaç pozitif tam sayı 5 ile aralarında asaldır?', '8') + hata('9 ile 10 aralarında asal mıdır?', 'Hayır', 'Evet', 'İkisi de asal değil ama 1’den başka ortak bölenleri yok.'))

yaz(D, PID, 'Çarpanlar ve Katlar', 'Çarpanlar ve Katlar – Konu Özeti',
    ['Çarpanlar', 'Asal çarpanlar', 'Üslü yazım', 'EBOB', 'EKOK', 'Problemler', 'Aralarında asal'],
    '', 'ÇARPANLAR VE KATLAR', [[B1], [B2], [B3], [B4], [B5], [B6], [B7], [B8]], sinav='LGS', ders='8. Sınıf Matematik', tema='lgs')
