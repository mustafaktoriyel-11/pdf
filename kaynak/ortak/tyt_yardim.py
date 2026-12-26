"""TYT testleri için kısayollar: doğru şıkkın harfi dengeli dağıtılır, sayısal şıklar küçükten büyüğe dizilir."""
import os, sys, math, random, re
from fractions import Fraction as Q
from itertools import product, permutations, combinations
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ayt_test import *


def yaz_sayi(v):
    v = Q(v)
    s = str(abs(v.numerator)) if v.denominator == 1 else kesir(abs(v.numerator), v.denominator)
    return ('−' if v < 0 else '') + s


class TYT(Test):
    def __init__(self, pid, konu, altlar, tohum):
        super().__init__(pid, konu, altlar, sure=50, sinav='TYT')
        self.r = random.Random(tohum)

    def harf(self):
        """Sıradaki doğru şık için en az kullanılan harf (art arda üç aynı olmadan)."""
        a = self.anahtar()
        yasak = a[-1] if len(a) > 1 and a[-1] == a[-2] else ''
        aday = [i for i in range(5) if 'ABCDE'[i] != yasak]
        az = min(a.count('ABCDE'[i]) for i in aday)
        return self.r.choice([i for i in aday if a.count('ABCDE'[i]) <= az])

    def n(self, metin, dogru, cozum, sekil='', sor='', aday=(), adim=1, alt_sinir=1, yaz=None):
        """Sayısal soru. aday: çeldirici önerileri."""
        d, adim = Q(dogru), Q(adim)
        h = self.harf()
        aday = [Q(a) for a in aday]

        def yan(yon, adet):
            s = [a for a in aday if (a - d) * yon > 0 and (alt_sinir is None or a >= alt_sinir)]
            s = sorted(set(s), key=lambda a: abs(a - d))[:adet]
            k = 1
            while len(s) < adet and k < 60:
                a = d + yon * k * adim
                k += 1
                if a not in s and (alt_sinir is None or a >= alt_sinir):
                    s.append(a)
            return s

        alt = yan(-1, h)
        ust = yan(1, 4 - len(alt))
        v = sorted(alt + [d] + ust)
        yaz = yaz or yaz_sayi
        self.soru(metin, [(yaz(i), i) for i in v], d, cozum, sekil, sor)

    def m(self, metin, dogru, yanlis, cozum, sekil='', sor=''):
        """Metin şıklı soru: dogru + 4 yanlış."""
        assert len(yanlis) == 4
        s = [(y, False) for y in yanlis]
        s.insert(self.harf(), (dogru, True))
        self.soru(metin, s, True, cozum, sekil, sor)

    def s(self, metin, secenekler, dogru, cozum, sekil='', sor=''):
        """Sırası sabit şıklar (adım, harf, nokta adı)."""
        self.soru(metin, [(y, y == dogru) for y in secenekler], True, cozum, sekil, sor)

    def o(self, metin, dogrular, cozum, sekil='', sor='İfadelerinden hangileri doğrudur?', ust=''):
        """Öncüllü soru: metin = (giriş, I, II, III); dogrular hesaplanan küme ör. {1, 3}."""
        giris, *p = metin
        hepsi = {'Yalnız I': {1}, 'Yalnız II': {2}, 'Yalnız III': {3}, 'I ve II': {1, 2}, 'I ve III': {1, 3},
                 'II ve III': {2, 3}, 'I, II ve III': {1, 2, 3}}
        dogru = next(k for k, v in hepsi.items() if v == set(dogrular))
        sira = list(hepsi)
        r = random.Random(len(self.S) * 7 + len(giris))
        i = sira.index(dogru)
        h = self.harf()
        az = max(0, 4 - (len(sira) - i - 1))
        k = min(max(h, az), min(i, 4))
        sec = r.sample(sira[:i], k) + [dogru] + r.sample(sira[i + 1:], 4 - k)
        s = [(y, y == dogru) for y in sorted(sec, key=sira.index)]
        self.soru(giris + onculler(*p), s, True, cozum, sekil, sor)


# ---------- şekiller ----------
def serit(*satirlar, w=288):
    """serit([(yazı, genişlik ağırlığı, renk), ...], ...)"""
    c = Cizim(w + 8, 42 * len(satirlar))
    for j, s in enumerate(satirlar):
        top = sum(a for _, a, *_ in s)
        x = 4
        for ad, a, *renk in s:
            g = w * a / top
            c.dik(x, 6 + 42 * j, g, 30, renk[0] if renk else DOLGU)
            c.yazi(x + g / 2, 26 + 42 * j, ad)
            x += g
    return c.svg()


def sayi_dogrusu(a, b, noktalar=(), araliklar=(), etiket=()):
    """noktalar: (değer, ad, boş mu); araliklar: (sol, sağ) kalın çizilir; etiket: altına yazılacak (değer, yazı)."""
    c = Cizim(304, 60)
    X = lambda v: 20 + (v - a) * 264 / (b - a)
    c.cizgi(4, 28, 298, 28, KOYU, 1.3)
    c.yol('M300 28l-8-3.6v7.2z', KOYU, KOYU, 1)
    for p, q in araliklar:
        c.cizgi(X(p), 28, X(q), 28, TURUNCU, 5)
    for v, yazi in etiket:
        c.cizgi(X(v), 23, X(v), 33, KOYU, 1.2)
        c.yazi(X(v), 50, yazi, 12.5, KOYU)
    for v, ad, *bos in noktalar:
        c.daire(X(v), 28, 4.5, '#fff' if bos and bos[0] else MAVI, MAVI, 2)
        if ad:
            c.yazi(X(v), 15, ad)
    return c.svg()


def venn2(a='A', b='B', bolge=('', '', '', ''), boyali=()):
    """bolge: (yalnız A, kesişim, yalnız B, dış) yazıları. boyali: {'a','k','b','d'}"""
    c = Cizim(260, 150)
    c.dik(2, 2, 256, 146, TURUNCU if 'd' in boyali else '#fff', GRI, 1.2)
    A, B, r = (102, 80), (158, 80), 55
    c.daire(*A, r, TURUNCU if 'a' in boyali else '#fff'); c.daire(*B, r, TURUNCU if 'b' in boyali else '#fff')
    h = math.sqrt(r * r - 28 * 28)
    c.yol(f'M130 {80-h:.2f}A{r} {r} 0 0 1 130 {80+h:.2f}A{r} {r} 0 0 1 130 {80-h:.2f}Z',
          TURUNCU if 'k' in boyali else ('#fff'), 'none', 0)
    c.daire(*A, r); c.daire(*B, r)
    c.yazi(56, 26, a); c.yazi(204, 26, b); c.yazi(240, 20, 'E', 12, KOYU)
    for x, y, m in ((74, 85, bolge[0]), (130, 85, bolge[1]), (186, 85, bolge[2]), (236, 138, bolge[3])):
        c.yazi(x, y, m, 13, KOYU)
    return c.svg()


def venn3(adlar, v):
    """v: yalnız1, yalnız2, yalnız3, 12, 13, 23, 123"""
    c = Cizim(260, 196)
    for x, y in ((102, 76), (158, 76), (130, 122)):
        c.daire(x, y, 56)
    for (x, y), m in zip(((48, 22), (212, 22), (130, 193)), adlar):
        c.yazi(x, y, m)
    for (x, y), m in zip(((76, 68), (184, 68), (130, 156), (130, 62), (96, 112), (164, 112), (130, 98)), v):
        c.yazi(x, y, str(m), 13, KOYU)
    return c.svg()


def izgara(noktalar, xm, ym, kare=30):
    """Tam sayı noktaları (1. bölge)."""
    g = Graf(-.6, xm + .5, -.6, ym + .5, kare)
    for x in range(1, xm + 1):
        g.cizgi_px(g.X(x), g.Y(0), g.X(x), g.Y(ym), '#d5dbf3', 1)
        g.yazi(x, 0, str(x), KOYU, 12, dy=15)
    for y in range(1, ym + 1):
        g.cizgi_px(g.X(0), g.Y(y), g.X(xm), g.Y(y), '#d5dbf3', 1)
        g.yazi(0, y, str(y), KOYU, 12, dx=-10, dy=4)
    for p in noktalar:
        g.nokta(*p)
    return g.svg()


def ok_semasi(sol, sag, oklar, ad='f', A='A', B='B'):
    h = 30 * max(len(sol), len(sag)) + 34
    c = Cizim(220, h)
    for x, m, ad2 in ((52, sol, A), (168, sag, B)):
        c.g.append(f'<ellipse cx="{x}" cy="{h/2+10}" rx="34" ry="{h/2-14}" fill="{ACIK}" stroke="{LACIVERT}" stroke-width="1.5"/>')
        c.yazi(x, 14, ad2)
    Y = lambda lst, i: h / 2 + 10 + (i - (len(lst) - 1) / 2) * 28
    for x, lst in ((52, sol), (168, sag)):
        for i, v in enumerate(lst):
            c.yazi(x, Y(lst, i) + 4.5, str(v), 13, KOYU)
    for a, b in oklar:
        y1, y2 = Y(sol, sol.index(a)), Y(sag, sag.index(b))
        c.cizgi(64, y1, 154, y2, MAVI, 1.3)
        t = math.atan2(y2 - y1, 90)
        p = lambda d, r: (154 - r * math.cos(t + d), y2 - r * math.sin(t + d))
        c.cokgen([(154, y2), p(.4, 9), p(-.4, 9)], MAVI, MAVI, 1)
    if ad:
        c.yazi(110, 14, ad, 13, MAVI)
    return c.svg()


def dgraf(noktalar, x0, x1, y0, y1, b=22, ad='f', isaretli=True, ek=()):
    """Kırık çizgi grafiği. noktalar: [(x, y), ...]; ek: (liste, renk, ad)."""
    g = Graf(x0, x1, y0, y1, b)
    for lst, renk, isim in ((noktalar, MAVI, ad),) + tuple(ek):
        for p, q in zip(lst, lst[1:]):
            g.parca(p, q, renk)
        for x, y in lst:
            if isaretli:
                g.kilavuz(x, y)
                if x:
                    g.isaret_x(x)
                if y:
                    g.isaret_y(y)
            g.nokta(x, y, renk)
        if isim:
            g.yazi(lst[-1][0], lst[-1][1], isim, renk, 13, 'start', dx=6, dy=-6)
    return g.svg()


def parcali_f(xs, ys):
    """Kırık çizgi fonksiyonu."""
    def f(x):
        for (a, b), (c, d) in zip(zip(xs, ys), zip(xs[1:], ys[1:])):
            if a <= x <= c:
                return Q(b) + Q(d - b, c - a) * (Q(x) - a)
        raise ValueError(x)
    return f


def kutular(yazilar, w=40):
    """Yan yana basamak/koltuk kutuları."""
    c = Cizim(len(yazilar) * (w + 6) + 4, 42)
    for i, m in enumerate(yazilar):
        c.dik(4 + i * (w + 6), 4, w, 34, DOLGU if m == '' else '#ffe6cc', LACIVERT, 1.6, 5)
        c.yazi(4 + i * (w + 6) + w / 2, 27, m or '•', 13)
    return c.svg()


def yol_izgara(m, n, yasak=(), nokta=None):
    """m×n birim kare ızgarası; A sol alt, B sağ üst."""
    k = 34
    c = Cizim(m * k + 44, n * k + 34)
    X = lambda i: 22 + i * k
    Y = lambda j: 16 + (n - j) * k
    for i in range(m + 1):
        c.cizgi(X(i), Y(0), X(i), Y(n), LACIVERT, 1.4)
    for j in range(n + 1):
        c.cizgi(X(0), Y(j), X(m), Y(j), LACIVERT, 1.4)
    for (i, j), ad, dx, dy in (((0, 0), 'A', -12, 12), ((m, n), 'B', 12, -2)) + (((nokta, 'C', -10, -6),) if nokta else ()):
        c.daire(X(i), Y(j), 4, TURUNCU, TURUNCU)
        c.yazi(X(i) + dx, Y(j) + dy, ad)
    return c.svg()


def cember_noktalar(n, adlar=True):
    c = Cizim(170, 170)
    c.daire(85, 85, 62)
    for i in range(n):
        t = -math.pi / 2 + 2 * math.pi * i / n
        c.daire(85 + 62 * math.cos(t), 85 + 62 * math.sin(t), 4, MAVI, MAVI)
        if adlar:
            c.yazi(85 + 76 * math.cos(t), 90 + 76 * math.sin(t), 'ABCDEFGHIJKL'[i], 12)
    return c.svg()


def cark(degerler, renkler=None):
    n = len(degerler)
    c = Cizim(170, 176)
    for i, d in enumerate(degerler):
        a, b = -math.pi / 2 + 2 * math.pi * i / n, -math.pi / 2 + 2 * math.pi * (i + 1) / n
        P = lambda t: (85 + 74 * math.cos(t), 92 + 74 * math.sin(t))
        c.yol(f'M85 92L{P(a)[0]:.2f} {P(a)[1]:.2f}A74 74 0 0 1 {P(b)[0]:.2f} {P(b)[1]:.2f}Z',
              renkler[i] if renkler else (DOLGU if i % 2 else '#fff'))
        c.yazi(85 + 48 * math.cos((a + b) / 2), 97 + 48 * math.sin((a + b) / 2), str(d), 14)
    c.cokgen([(77, 4), (93, 4), (85, 24)], KIRMIZI, KIRMIZI, 1)
    return c.svg()


def torba(sayilar):
    """sayilar: [(adet, renk, harf)]"""
    toplar = [(r, h) for n, r, h in sayilar for _ in range(n)]
    random.Random(4).shuffle(toplar)
    sat = (len(toplar) + 4) // 5
    c = Cizim(180, sat * 30 + 22)
    c.dik(10, 4, 160, sat * 30 + 14, '#fff', LACIVERT, 2, 18)
    for i, (r, h) in enumerate(toplar):
        x, y = 30 + 30 * (i % 5), 24 + 30 * (i // 5)
        c.daire(x, y, 12, r)
        c.yazi(x, y + 4.5, h, 11, '#111')
    return c.svg()


def sutun_grafik(adlar, deger, adim=2, birim=''):
    ust = max(deger) + adim
    c = Cizim(300, 176)
    Y = lambda v: 146 - v * 128 / ust
    for v in range(0, ust + 1, adim):
        c.cizgi(30, Y(v), 296, Y(v), '#d5dbf3', 1)
        c.yazi(24, Y(v) + 4, str(v), 11, KOYU, 'end')
    w = 260 / len(adlar)
    for i, (a, v) in enumerate(zip(adlar, deger)):
        c.dik(36 + i * w, Y(v), w - 12, 146 - Y(v), MAVI if i % 2 else TURUNCU, LACIVERT, 1)
        c.yazi(36 + i * w + (w - 12) / 2, 164, a, 11.5)
    c.cizgi(30, 146, 296, 146, KOYU, 1.4); c.cizgi(30, 10, 30, 146, KOYU, 1.4)
    if birim:
        c.yazi(34, 12, birim, 11, KOYU, 'start')
    return c.svg()


def daire_grafik(dilimler):
    """[(ad, açı, renk)]"""
    assert sum(a for _, a, _ in dilimler) == 360
    c = Cizim(230, 206)
    bas = -90
    for ad, a, renk in dilimler:
        P = lambda t: (115 + 98 * math.cos(math.radians(t)), 103 + 98 * math.sin(math.radians(t)))
        (x0, y0), (x1, y1) = P(bas), P(bas + a)
        c.yol(f'M115 103L{x0:.2f} {y0:.2f}A98 98 0 {int(a > 180)} 1 {x1:.2f} {y1:.2f}Z', renk)
        o = math.radians(bas + a / 2)
        c.yazi(115 + 62 * math.cos(o), 100 + 62 * math.sin(o), ad, 12)
        c.yazi(115 + 62 * math.cos(o), 116 + 62 * math.sin(o), f'{a}°', 12, KOYU)
        bas += a
    return c.svg()


# ---------- açı şekilleri (matematiksel yön: derece, saat yönünün tersi) ----------
def uc(p, derece, r):
    return (p[0] + r * math.cos(math.radians(derece)), p[1] - r * math.sin(math.radians(derece)))


def yon(p, q):
    return math.degrees(math.atan2(p[1] - q[1], q[0] - p[0])) % 360


def yay(c, v, a, b, yazi, r=19, uzak=14, renk=TURUNCU):
    """v köşesinde a yönünden b yönüne (saat tersi) yay."""
    fark = (b - a) % 360
    if abs(fark - 90) < 1e-6 and yazi == '':
        k = 11
        p1, p3 = uc(v, a, k), uc(v, b, k)
        p2 = (p1[0] + p3[0] - v[0], p1[1] + p3[1] - v[1])
        c.yol(f'M{p1[0]:.1f} {p1[1]:.1f}L{p2[0]:.1f} {p2[1]:.1f}L{p3[0]:.1f} {p3[1]:.1f}', renk=renk)
        return
    p1, p2 = uc(v, a, r), uc(v, b, r)
    c.yol(f'M{p1[0]:.1f} {p1[1]:.1f}A{r} {r} 0 {int(fark > 180)} 0 {p2[0]:.1f} {p2[1]:.1f}', renk=renk)
    if yazi:
        uz = uzak + (10 if fark < 40 else 0) + max(0, len(yazi) - 3) * 3
        t = uc(v, a + fark / 2, r + uz)
        c.yazi(t[0], t[1] + 4, yazi, 12, KOYU)


def isinlar(yonler, aralik, w=260, h=118, merkez=(130, 100), r=84, adlar=()):
    """Bir noktadan çıkan ışınlar. aralik: [(i, j, yazı, yarıçap)] yonler[i]'den yonler[j]'ye."""
    c = Cizim(w, h)
    for i, d in enumerate(yonler):
        p = uc(merkez, d, r)
        c.cizgi(*merkez, *p, LACIVERT, 1.8)
    for i, j, yazi, *rr in aralik:
        yay(c, merkez, yonler[i], yonler[j], yazi, rr[0] if rr else 22)
    c.daire(*merkez, 3, KOYU, KOYU)
    return c.svg()


def paralel(noktalar, yaylar, w=270, h=150, ust=24, alt=126):
    """d₁ // d₂ ve aradaki kırık çizgi. noktalar: [(x, y), ...]; yaylar: [(i, taraf, yazı)] ya da
    (i, (yön1, yön2), yazı). i: noktanın sırası."""
    c = Cizim(w, h)
    for y, ad in ((ust, 'd₁'), (alt, 'd₂')):
        c.cizgi(8, y, w - 12, y, LACIVERT, 1.6)
        c.yazi(w - 8, y - 6, ad, 12)
    for p, q in zip(noktalar, noktalar[1:]):
        c.cizgi(*p, *q, MAVI, 2)
    for i, (a, b), yazi in yaylar:
        yay(c, noktalar[i], a, b, yazi, 16)
    return c.svg()


def zigzag(aci1, aci2, yazi1, yazi2, yazi_orta, w=270):
    """d₁'den d₂'ye tek kırılmalı yol (M kuralı): üst açı aci1, alt açı aci2, kırık açı aci1 + aci2."""
    ust, alt, orta = 24, 130, 24 + 106 * math.sin(math.radians(aci1)) / (
        math.sin(math.radians(aci1)) + math.sin(math.radians(aci2)))
    xk = 170
    P = (xk - (orta - ust) / math.tan(math.radians(aci1)), ust)
    R = (xk - (alt - orta) / math.tan(math.radians(aci2)), alt)
    K = (xk, orta)
    pts = [P, K, R]
    return paralel(pts, [(0, (360 - (180 - aci1) if False else 0, 0), '')] if False else
                   [(0, (yon(P, K), 360), yazi1), (2, (0, yon(R, K)), yazi2), (1, (yon(K, P), yon(K, R)), yazi_orta)], w, 154, ust, alt)


def ucgen(A, B, adlar=('A', 'B', 'C'), yazilar=('', '', ''), dis='', w=280, ekler=None):
    """B açısı B, C açısı 180 − A − B olan ABC üçgeni. dis: C köşesindeki dış açı yazısı.
    ekler(c, P): ek çizim; P köşe sözlüğü."""
    C = 180 - A - B
    assert C > 0
    taban = 1.0
    ab = taban * math.sin(math.radians(C)) / math.sin(math.radians(A))
    ax, ay = ab * math.cos(math.radians(B)), ab * math.sin(math.radians(B))
    xs, ys = (0, taban, ax), (0, 0, ay)
    sag = 64 if dis else 24
    k = min((w - 24 - sag) / (max(xs) - min(xs)), 100 / max(ys))
    ox = 24 - min(xs) * k
    oy = 24 + ay * k
    Pb, Pc, Pa = (ox, oy), (ox + k, oy), (ox + ax * k, oy - ay * k)
    c = Cizim(w, round(oy + 24))
    c.cokgen([Pa, Pb, Pc], ACIK)
    for p, ad, dx, dy in ((Pa, adlar[0], 0, -8), (Pb, adlar[1], -12, 12), (Pc, adlar[2], 8, 16)):
        if ad:
            c.yazi(p[0] + dx, p[1] + dy, ad)
    for p, q, r, yazi in ((Pa, Pb, Pc, yazilar[0]), (Pb, Pc, Pa, yazilar[1]), (Pc, Pa, Pb, yazilar[2])):
        if yazi:
            a1, a2 = yon(p, q), yon(p, r)
            if (a2 - a1) % 360 > 180:
                a1, a2 = a2, a1
            yay(c, p, a1, a2, yazi, 18)
    if dis:
        c.cizgi(*Pc, Pc[0] + 52, Pc[1])
        yay(c, Pc, 0, yon(Pc, Pa), dis, 18, 16)
    if ekler:
        ekler(c, {'A': Pa, 'B': Pb, 'C': Pc})
    return c.svg()


class Geometri(TYT):
    """TYT Geometri: turuncu tema (geometri.css), başlıkta 'TYT Geometri'; şekil renkleri de turuncu."""
    SVG_RENK = {'#1e3fd8': '#d2752f', '#0b1a7a': '#b85a1c', '#dfe5ff': '#fde6cf', '#eef1ff': '#fef3e6', '#d96a05': '#333'}

    def html(self):
        h = super().html().replace('TYT Matematik', 'TYT Geometri')

        def boya(m):
            s = m.group(0)
            for eski, yeni in self.SVG_RENK.items():
                s = s.replace(eski, yeni)
            return s
        h = re.sub(r'<svg.*?</svg>', boya, h, flags=re.S)
        return h.replace('</style></head>', '</style><link rel="stylesheet" href="../geometri.css"><meta name="tema" content="turuncu"></head>')
