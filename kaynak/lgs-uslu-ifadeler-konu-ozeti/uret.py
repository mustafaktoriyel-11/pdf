"""8. Sınıf (LGS) Üslü İfadeler konu özeti (8 kutu, 8 sayfa). Kullanım: python3 uret.py  ->  konu-ozeti.html"""
import os, sys
from fractions import Fraction as Q
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.dont_write_bytecode = True
from ayt_ozet import *

PID = 'lgs-uslu-ifadeler-konu-ozeti'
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


# ================= 1. Üs ve işaret: çarpanları ikişer eşleştir =================
def eslestir(y, us_, adet, sonuc):
    g = [yazi(20, y + 7, us('(−3)', us_, 22), KK, 22, 'start')]
    g.append(yazi(128, y + 6, '=', KK, 20))
    xs = []
    x = 172
    for i in range(adet):
        xs.append(x)
        g.append(daire(x, y, 19, KA) + yazi(x, y + 6, '−3', KK, 16))
        x += 52 if i % 2 == 0 else 74
    for i in range(0, adet - 1, 2):
        g.append(ayrac(xs[i], xs[i + 1], y + 23, K, 6))
        g.append(yazi((xs[i] + xs[i + 1]) / 2, y + 46, '+9', K, 16))
    if adet % 2:
        g.append(yazi(xs[-1], y + 46, '−3', A, 16))
    g.append(yazi(640, y + 7, sonuc, K if adet % 2 == 0 else A, 20, 'end'))
    return ''.join(g)


S1 = svg(650, 134, eslestir(20, 4, 4, '= +81'), eslestir(84, 3, 3, '= −27'))
assert (-3) ** 4 == 81 and (-3) ** 3 == -27 and (-3) ** 2 == 9

o11 = (-6) ** 3
assert o11 == -216
assert (-10) ** 4 == 10000 and -(10 ** 4) == -10000 and 5 * 5 * 5 == 125
B1 = kutu(1, 'Üs ve İşaret', f'{p("a","n")}, n tane a’nın çarpımıdır (n pozitif tam sayı). Negatif tabanda çift üs +, tek üs − verir.',
    S1,
    ornek(1, f'{p("(−6)",3)} kaçtır?', ['(−6) · (−6) · (−6)'], '−216'),
    ornek(2, f'{p("(−10)",4)} ve −{p(10,4)} kaçtır?', ['Parantez yoksa eksi, üssün dışındadır.'], '10 000 ve −10 000'),
    dene(f'−{p(2,4)} ve {p("(−2)",4)} kaçtır?', '−16 ve 16') + dene(f'{p("(−5)",3)} kaçtır?', '−125') + dene(f'{p("(−1)",10)} + {p("(−1)",7)} kaçtır?', '0') + hata(f'−{p(3,2)} kaçtır?', '9', '−9', 'Parantez yok: yalnız 3’ün karesi alınır, eksi dışarıda kalır.'))


assert -(2 ** 4) == -16 and (-2) ** 4 == 16 and -(3 ** 2) == -9 and Q(2) ** -4 == Q(1, 16) and 3 ** 7 // 3 ** 4 == 27 and (5 ** 2) ** 3 == 5 ** 6
assert 2 * 10 + 9 * Q(10) ** -2 == Q('20.09') and 45 * 10 ** 4 == Q('4.5') * 10 ** 5 and Q('3.7') * Q(10) ** -4 == Q('0.00037') and 4 * Q(10) ** -5 > 9 * Q(10) ** -6


assert (-5) ** 3 == -125 and (-1) ** 10 + (-1) ** 7 == 0 and Q(-2) ** -3 == Q(-1, 8) and Q(2, 5) ** -2 == Q(25, 4)
assert Q(4) ** 5 * Q(4) ** -3 == 16 and Q(7 ** 9, 7 ** 4 * 7 ** 3) == 49 and 5 ** 4 * 2 ** 4 == 10000 and Q((2 ** 3) ** 4, 2 ** 10) == 4
assert 6 * 10 ** 3 + 4 + 5 * Q(10) ** -1 == Q('6004.5') and 3 * Q(10) ** -1 + 8 * Q(10) ** -3 == Q('0.308')
assert Q('0.6') * Q(10) ** -2 == 6 * Q(10) ** -3 and 5200 * Q(10) ** -7 == Q('5.2') * Q(10) ** -4
assert Q('4.2') * 10 ** 7 == 42_000_000 and 350 * Q(10) ** -6 == Q('3.5') * Q(10) ** -4
assert 2 * Q(10) ** -2 > 7 * Q(10) ** -3 and 9 * 10 ** 4 < 2 * 10 ** 5 < 4 * 10 ** 5


# ================= 2. Sıfır ve negatif üs: birim kare =================
def kare(x, n):
    w, y = 92, 26
    g = [dik(x, y, w, w)]
    sut, sat = [(1, 1), (3, 1), (3, 3), (9, 3)][n]
    assert sut * sat == 3 ** n
    g.append(dik(x, y, w / sut, w / sat, KA, K, 1.6))
    for i in range(1, sut):
        g.append(cz(x + i * w / sut, y, x + i * w / sut, y + w, KK, 1))
    for j in range(1, sat):
        g.append(cz(x, y + j * w / sat, x + w, y + j * w / sat, KK, 1))
    g.append(dik(x, y, w, w, 'none', KK, 2))
    g.append(yazi(x + w / 2, 18, us(3, -n if n else 0, 18), KK, 18))
    cx, m = x + w + 36, y + w / 2
    g.append(yazi(x + w + 9, m + 6, '=', KK, 16))
    if n == 0:
        g.append(yazi(cx, m + 7, '1', K, 20))
    else:
        g.append(yazi(cx, m - 7, '1', K, 17) + cz(cx - 13, m, cx + 13, m, K, 1.8) + yazi(cx, m + 20, str(3 ** n), K, 17))
    return ''.join(g)


S2 = svg(650, 120, *[kare(8 + i * 164, i) for i in range(4)])

assert Q(-5) ** -2 == Q(1, 25) and Q(3, 4) ** -3 == Q(64, 27) and Q(-9) ** 0 == 1
B2 = kutu(2, 'Sıfır ve Negatif Üs', 'Sıfırıncı kuvvet 1’dir. Negatif üs, tabanı ters çevirir.',
    '<style>.bk,.bk .frac{font-size:17px}</style>' + acilim(f'{p(3,2)} = 9 → {p(3,1)} = 3 → {p(3,0)} = 1 → {p(3,"−1")} = 1/3 (üs 1 azalınca sayı 3’e bölünür)') + S2 + ff(f'{p("a",0)} = 1', f'{p("a","−n")} = {k(1, p("a","n"))}',
            f'{p("(" + k("a","b") + ")","−n")} = {p("(" + k("b","a") + ")","n")}')
    + kosul('a ≠ 0, b ≠ 0; n tam sayı'),
    ornek(1, f'{p("(−5)","−2")} kaçtır?', [bk(1, p("(−5)", 2))], bk(1, 25)),
    ornek(2, f'{p("(" + k(3,4) + ")","−3")} kaçtır?', [bk_(p("(" + k(4,3) + ")", 3))], bk(64, 27)),
    dene(f'{p(2,"−4")} kaçtır?', '1/16') + dene(f'{p("(−2)","−3")} kaçtır?', '−1/8') + dene(f'{p("(2/5)","−2")} kaçtır?', '25/4') + hata(f'{p("(−9)",0)} kaçtır?', '0', '1', f'Üs 0, sonucu 0 yapmaz: {p("(−9)",2)} : {p("(−9)",2)} = {p("(−9)",0)} = 1.'))


# ================= 3. Aynı tabanda çarpma, bölme: üs doğrusu =================
def dogru(y, a, b, renk, baslik):
    X = lambda i: 45 + i * 80
    g = [yazi(10, y - 50, baslik, renk, 17, 'start'), cz(20, y, 640, y, KOYU, 1.6)]
    for i in range(8):
        g.append(daire(X(i), y, 5, renk if i in (a, b) else '#fff', renk if i in (a, b) else KOYU))
        g.append(yazi(X(i), y + 27, us(2, i, 16), KK, 16))
        g.append(yazi(X(i), y + 44, str(2 ** i), SOLUK, 13))
    m = (X(a) + X(b)) / 2
    g.append(f'<path d="M{X(a)} {y-8}Q{m:g} {y-66} {X(b)} {y-8}" fill="none" stroke="{renk}" stroke-width="2.4"/>')
    g.append(f'<path d="M{X(b)} {y-8}l{-12 if b > a else 12} -4l{6 if b > a else -6} -8z" fill="{renk}"/>')
    g.append(yazi(m, y - 44, f'{abs(b-a)} adım {"sağa" if b > a else "sola"}', renk, 14))
    return ''.join(g)


S3 = svg(650, 242, dogru(70, 2, 6, K, us(2, 2, 17) + ' · ' + us(2, 4, 17) + ' = ' + us(2, 6, 17)),
         dogru(192, 6, 1, A, us(2, 6, 17) + ' : ' + us(2, 5, 17) + ' = ' + us(2, 1, 17)))
assert 2 ** 2 * 2 ** 4 == 2 ** 6 and Q(2 ** 6, 2 ** 5) == 2

assert Q(6) ** 8 * Q(6) ** -5 == 216 and Q((-4) ** 6, (-4) ** 4) == 16 and 5 ** 2 * 5 ** 6 == 5 ** 8 != 25 ** 8
B3 = kutu(3, 'Aynı Tabanda Çarpma, Bölme', 'Tabanlar aynıysa çarparken üsleri topla, bölerken çıkar.',
    acilim(f'{p(2,2)} · {p(2,4)} = (2·2) · (2·2·2·2) = {p(2,6)}  (2 + 4 = 6 tane 2)<br>{p(2,6)} : {p(2,5)} = (2·2·2·2·2·2) : (2·2·2·2·2) = {p(2,1)}  (6 − 5 = 1 tane 2 kalır)') + S3 + ffk('a ≠ 0; m, n tam sayı', f'{p("a","m")} · {p("a","n")} = {p("a","m+n")}',
             f'{p("a","m")} : {p("a","n")} = {p("a","m−n")}'),
    ornek(1, f'{p(6,8)} · {p(6,"−5")} kaçtır?', [f'{p(6,"8+(−5)")} = {p(6,3)}'], '216'),
    ornek(2, f'{p("(−4)",6)} : {p("(−4)",4)} kaçtır?', [f'{p("(−4)","6−4")} = {p("(−4)",2)}'], '16'),
    dene(f'{p(3,7)} : {p(3,4)} kaçtır?', '27') + dene(f'{p(4,5)} · {p(4,"−3")} kaçtır?', '16') + dene(f'{p(7,9)} : ({p(7,4)} · {p(7,3)}) kaçtır?', '49') + hata(f'{p(5,2)} · {p(5,6)}', p(25, 8), p(5, 8), 'Tabanlar çarpılmaz; taban 5 kalır, üsler toplanır.'))


# ================= 4. Kuvvetin kuvveti, aynı üs: kareli modeller =================
def izgara(x0, y0, hucre, n, blok, renkli=True):
    """n×n birim kare; blok×blok'luk parçalar dama gibi boyalı."""
    g = []
    for i in range(n):
        for j in range(n):
            koyu = (i // blok + j // blok) % 2 == 0
            g.append(dik(x0 + i * hucre, y0 + j * hucre, hucre, hucre, KA if koyu else AA, '#85b4bd', .7))
    for t in range(0, n + 1, blok):
        g.append(cz(x0 + t * hucre, y0, x0 + t * hucre, y0 + n * hucre, KK, 2))
        g.append(cz(x0, y0 + t * hucre, x0 + n * hucre, y0 + t * hucre, KK, 2))
    return ''.join(g)


assert 9 * 9 == (3 ** 2) ** 2 == 3 ** 4 and 6 * 6 == 2 ** 2 * 3 ** 2 == (2 * 3) ** 2
S4 = svg(620, 208,
         yazi(150, 18, '(' + us(3, 2, 17) + ')' + us('', 2, 17) + ' = ' + us(3, 4, 17), KK, 17),
         izgara(78, 30, 16, 9, 3),
         yazi(150, 201, '9 blok, her blokta 9 kare', SOLUK, 13),
         cz(310, 12, 310, 204, '#a9d6de'),
         yazi(470, 18, us(2, 2, 17) + ' · ' + us(3, 2, 17) + ' = ' + us(6, 2, 17), KK, 17),
         izgara(398, 30, 24, 6, 2),
         yazi(470, 201, '9 blok, her blokta 4 kare', SOLUK, 13))

assert Q(1, 100) ** 3 == Q(10) ** -6 and Q(14 ** 5, 7 ** 5) == 32 and 2 ** 3 * 3 ** 3 == 6 ** 3 != 6 ** 6
B4 = kutu(4, 'Kuvvetin Kuvveti, Aynı Üs', 'Kuvvetin kuvvetinde üsler çarpılır. Üsler aynıysa tabanlar çarpılır ya da bölünür.',
    S4 + ffk('a, b ≠ 0<br>m, n tam sayı', f'{p("(" + p("a","m") + ")","n")} = {p("a","m·n")}', f'{p("a","n")} · {p("b","n")} = {p("(a·b)","n")}',
            f'{p("a","n")} : {p("b","n")} = {p("(a:b)","n")}'),
    ornek(1, f'{p("(" + p(10,"−2") + ")",3)} sayısını 10’un kuvveti olarak yaz.', [p(10, "(−2)·3")], p(10, "−6")),
    ornek(2, f'{p(14,5)} : {p(7,5)} kaçtır?', [f'{p("(14:7)",5)} = {p(2,5)}'], '32'),
    dene(f'{p("(" + p(5,2) + ")",3)} sayısını 5’in kuvveti olarak yaz.', p(5,6)) + dene(f'{p(5,4)} · {p(2,4)} kaçtır?', '10 000') + dene(f'{p("(" + p(2,3) + ")",4)} : {p(2,10)} kaçtır?', '4') + hata(f'{p(2,3)} · {p(3,3)}', p(6, 6), p(6, 3), 'Üsler toplanmaz: (2·3) çarpımı 3 kez yazılır.'))


# ================= 5. Çözümleme: basamak tablosu =================
def tablo(sayi_tam, sayi_ond):
    g = []
    hane = sayi_tam + sayi_ond
    usler = list(range(len(sayi_tam) - 1, -len(sayi_ond) - 1, -1))
    ad = ['yüzler', 'onlar', 'birler', 'onda birler', 'yüzde birler', 'binde birler']
    for i, (h, n) in enumerate(zip(hane, usler)):
        x = 6 + i * 103 + (30 if n < 0 else 0)
        r, d = (A, AA) if n < 0 else (K, KA)
        g.append(dik(x, 6, 96, 24, d, r, 1.3, 5) + yazi(x + 48, 23, ad[i], KK, 11.5))
        g.append(dik(x, 34, 96, 50, '#fff', r, 1.5, 5) + yazi(x + 48, 69, h, KK, 27))
        g.append(yazi(x + 48, 108, '× ' + us(10, n, 17), r, 17))
    g.append(yazi(6 + 3 * 103 + 11, 77, ',', KOYU, 40))
    return ''.join(g)


S5 = svg(660, 120, tablo('305', '072'))
assert 3 * 10 ** 2 + 5 * Q(10) ** 0 + 7 * Q(10) ** -2 + 2 * Q(10) ** -3 == Q('305.072')
assert 4 * 10 + 6 * Q(10) ** -1 + 8 * Q(10) ** -3 == Q('40.608')
assert 7 * 10 ** 2 + 2 + 9 * Q(10) ** -2 == Q('702.09') and 5 * Q(10) ** -2 == Q('0.05')
B5 = kutu(5, 'Ondalık Sayıyı Çözümleme', 'Her rakamı, basamağının 10’un kuvveti olan değeriyle çarpıp topla.',
    S5 + ff(f'305,072 = 3 · {p(10,2)} + 5 · {p(10,0)} + 7 · {p(10,"−2")} + 2 · {p(10,"−3")}')
    + kosul('Rakamı 0 olan basamağı yazmana gerek yok.'),
    ornek(1, '40,608 sayısını çözümle.', ['4 onluk, 6 onda bir, 8 binde bir'],
          f'4 · {p(10,1)} + 6 · {p(10,"−1")} + 8 · {p(10,"−3")}'),
    ornek(2, f'7 · {p(10,2)} + 2 · {p(10,0)} + 9 · {p(10,"−2")} hangi sayıdır?', ['700 + 2 + 0,09'], '702,09'),
    dene('20,09 sayısını çözümle.', f'2 · {p(10,1)} + 9 · {p(10,"−2")}') + dene(f'6 · {p(10,3)} + 4 · {p(10,0)} + 5 · {p(10,"−1")} hangi sayıdır?', '6004,5') + dene('0,308 sayısını çözümle.', f'3 · {p(10,"−1")} + 8 · {p(10,"−3")}') + hata('0,05 çözümlenirse', f'5 · {p(10,"−1")}', f'5 · {p(10,"−2")}', '5, yüzde birler basamağındadır.'))


# ================= 6. Farklı 10 kuvvetleriyle yazma: merdiven =================
g = []
merdiven = [('7200', 1), ('720', 2), ('72', 3), ('7,2', 4), ('0,72', 5)]
for i, (a, n) in enumerate(merdiven):
    assert Q(a.replace(',', '.')) * 10 ** n == 72000
    x, y = 20 + i * 124, 102
    g.append(dik(x, y, 124, 56, KA if i % 2 == 0 else '#ecf9fb', KK, 1.4))
    g.append(yazi(x + 62, y + 35, a + ' · ' + us(10, n, 17), KK, 17))
g.append(f'<path d="M80 82L560 82" fill="none" stroke="{A}" stroke-width="2.4"/><path d="M572 82l-13 -6v12z" fill="{A}"/>')
g.append(yazi(20, 28, 'üs 1 artar,', A, 15, 'start') + yazi(20, 49, 'öndeki sayı 10’a bölünür', A, 15, 'start'))
g.append(yazi(330, 190, 'Her basamak aynı sayıdır: 72 000', KK, 15))
S6 = svg(660, 200, *g)

assert 360 * Q(10) ** -5 == Q('3.6') * Q(10) ** -3 and Q('0.08') * 10 ** 7 == 8 * 10 ** 5
assert 250 * 10 ** 3 == Q('2.5') * 10 ** 5
B6 = kutu(6, '10’un Farklı Kuvvetleri', 'Öndeki sayı küçülürse üs büyür, büyürse üs küçülür; değer değişmez.',
    S6 + ff(f'a · {p(10,"n")} = (a : 10) · {p(10,"n+1")} = (a · 10) · {p(10,"n−1")}') + kosul('n tam sayı'),
    ornek(1, f'360 · {p(10,"−5")} = 3,6 · {p(10,"▢")} ise ▢ kaçtır?', ['360 → 3,6: iki kez 10’a böl', '−5 + 2'], '−3'),
    ornek(2, f'0,08 · {p(10,7)} = 8 · {p(10,"▢")} ise ▢ kaçtır?', ['0,08 → 8: iki kez 10 ile çarp', '7 − 2'], '5'),
    dene(f'45 · {p(10,4)} = 4,5 · {p(10,"▢")} ise ▢ kaçtır?', '5') + dene(f'0,6 · {p(10,"−2")} = 6 · {p(10,"▢")} ise ▢ kaçtır?', '−3') + dene(f'5200 · {p(10,"−7")} = 5,2 · {p(10,"▢")} ise ▢ kaçtır?', '−4') + hata(f'250 · {p(10,3)} = 2,5 · {p(10,"▢")}', '▢ = 1', '▢ = 5', 'Öndeki sayı iki kez 10’a bölündü, üs 2 artmalı.'))


# ================= 7. Bilimsel gösterim: a'nın yeri =================
X = lambda v: 40 + v * 46
g = [cz(20, 70, 632, 70, KOYU, 1.6), uc(640, 70, 'sag', KOYU)]
for v in range(0, 13):
    g.append(cz(X(v), 64, X(v), 76) + yazi(X(v), 96, str(v), KOYU, 14))
g.append(cz(X(1), 70, X(10), 70, K, 8))
g.append(daire(X(1), 70, 8, K, K) + daire(X(10), 70, 8, '#fff', K, 3))
g.append(yazi(X(5.5), 22, 'a burada olmalı: 1 ≤ a &lt; 10', K, 17))
for v, m, r in ((0.4, '0,4 ✗', A), (6.3, '6,3 ✓', '#12894f'), (11.5, '11,5 ✗', A)):
    g.append(daire(X(v), 70, 5.5, r, r) + yazi(X(v), 50, m, r, 15))
S7 = svg(650, 104, *g)

assert Q('1.5') * 10 ** 8 == 150_000_000 and Q('2.5') * Q(10) ** -5 == Q('0.000025')
assert Q('0.6') * 10 ** 4 == 6 * 10 ** 3
B7 = kutu(7, 'Bilimsel Gösterim', 'Pozitif bir sayıyı, öndeki a sayısı ile 10’un bir kuvvetinin çarpımı olarak yaz.',
    ff(f'a · {p(10,"n")}') + S7 + kosul('n tam sayı: 10 ve daha büyük sayılarda pozitif, 1’den küçük sayılarda negatif.'),
    ornek(1, 'Dünya–Güneş uzaklığı yaklaşık 150 000 000 km’dir. Bilimsel gösterimi nedir?',
          ['Virgül 8 basamak sola'], f'1,5 · {p(10,8)} km'),
    ornek(2, 'Bir toz taneciğinin eni 0,000 025 m’dir. Bilimsel gösterimi nedir?',
          ['Virgül 5 basamak sağa'], f'2,5 · {p(10,"−5")} m'),
    dene('0,000 37 sayısının bilimsel gösterimi nedir?', f'3,7 · {p(10,"−4")}') + dene('42 000 000 sayısının bilimsel gösterimi nedir?', f'4,2 · {p(10,7)}') + dene(f'350 · {p(10,"−6")} sayısının bilimsel gösterimi nedir?', f'3,5 · {p(10,"−4")}') + hata(f'0,6 · {p(10,4)} sayısının bilimsel gösterimi', f'0,6 · {p(10,4)}', f'6 · {p(10,3)}', '0,6 sayısı 1’den küçük; a en az 1 olmalı.'))


# ================= 8. Karşılaştırma: büyüklük cetveli =================
X = lambda n: 48 + (n + 6) * 43
g = [cz(20, 112, 650, 112, KOYU, 1.8), uc(660, 112, 'sag', KOYU)]
for n in range(-6, 8 + 1):
    g.append(cz(X(n), 105, X(n), 119) + yazi(X(n), 139, us(10, n, 13), KK, 13))
nesneler = [('Bakteri', '2', -6, 1), ('Karınca', '4', -3, 0), ('Çocuk', '1,4', 0, 1),
            ('Ağrı Dağı', '5,1', 3, 0), ('Dünya’nın çapı', '1,3', 7, 1)]
for ad, a, n, ust in nesneler:
    v = float(a.replace(',', '.'))
    assert 1 <= v < 10
    from math import log10
    x = X(n + log10(v))
    y = 26 if ust else 66
    tx = min(max(x, 48), 596)
    g.append(cz(x, y + 26, x, 112, K, 1.3, True) + daire(x, 112, 5.5, K, K))
    g.append(yazi(tx, y, ad, KK, 14) + yazi(tx, y + 19, a + ' · ' + us(10, n, 14) + ' m', K, 14))
g.append(yazi(30, 166, '← küçük', SOLUK, 14, 'start') + yazi(640, 166, 'büyük →', SOLUK, 14, 'end'))
g.append(yazi(345, 166, 'her aralık: 10 katı', A, 14))
S8 = svg(670, 174, *g)

buyuk = max(Q('9.8') * 10 ** 6, Q('1.2') * 10 ** 7)
assert buyuk == Q('1.2') * 10 ** 7
uc_ = {'K': 3 * Q(10) ** -8, 'L': 5 * Q(10) ** -9, 'M': 2 * Q(10) ** -8}
assert sorted(uc_, key=uc_.get) == ['L', 'M', 'K'] and Q(10) ** -4 > Q(10) ** -6
B8 = kutu(8, 'Sayıları Karşılaştırma', 'Bilimsel gösterimde önce üslere bak; üsler eşitse a sayılarını karşılaştır.',
    S8 + ff(f'm &gt; n ise a · {p(10,"m")} &gt; b · {p(10,"n")}', f'a &gt; b ise a · {p(10,"n")} &gt; b · {p(10,"n")}')
    + kosul('1 ≤ a, b &lt; 10; m, n tam sayı'),
    ornek(1, f'9,8 · {p(10,6)} ile 1,2 · {p(10,7)} sayılarından hangisi büyüktür?', ['Üsler: 7 &gt; 6'], f'1,2 · {p(10,7)}'),
    ornek(2, f'K = 3 · {p(10,"−8")}, L = 5 · {p(10,"−9")}, M = 2 · {p(10,"−8")} sayılarını sırala.',
          ['Önce üs: −9 &lt; −8', 'Sonra a: 2 &lt; 3'], 'L &lt; M &lt; K'),
    dene(f'4 · {p(10,"−5")} mi büyük, 9 · {p(10,"−6")} mı?', f'4 · {p(10,"−5")}') + dene(f'7 · {p(10,"−3")} mü büyük, 2 · {p(10,"−2")} mi?', f'2 · {p(10,"−2")}') + dene(f'A = 4 · {p(10,5)}, B = 9 · {p(10,4)}, C = 2 · {p(10,5)} sayılarını sırala.', 'B &lt; C &lt; A') + hata(f'{p(10,"−6")} mı büyük, {p(10,"−4")} mü?', p(10, "−6"), p(10, "−4"), 'Üs −4, −6’dan büyüktür; 6’nın 4’ten büyük olması yanıltmasın.'))

yaz(D, PID, 'Üslü İfadeler', 'Üslü İfadeler – Konu Özeti',
    ['Üs ve işaret', 'Sıfır ve negatif üs', 'Üs kuralları', 'Ondalık çözümleme', '10’un kuvvetleri',
     'Bilimsel gösterim', 'Karşılaştırma'],
    '', 'ÜSLÜ İFADELER', [[B1], [B2], [B3], [B4], [B5], [B6], [B7], [B8]], sinav='LGS', ders='8. Sınıf Matematik', tema='lgs')
