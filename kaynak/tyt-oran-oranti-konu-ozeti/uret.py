"""TYT Oran Orantı konu özeti (mavi tema, 10 kutu, 5 sayfa). Kullanım: python3 uret.py  ->  konu-ozeti.html"""
import os, sys
from fractions import Fraction as F
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.dont_write_bytecode = True
from ayt_ozet import *
import ayt_ozet

PID = 'tyt-oran-oranti-konu-ozeti'
ayt_ozet.CSS += '''.formul{font-size:15.5px;line-height:21px;padding:2px 12px}
.ust-k{padding:3px 10px;gap:3px}.h p{margin-bottom:3px}'''
W = 640
ACIK, ACIKT = '#dbe2ff', '#ffe6cc'


def rk(x):
    return f'<span>{x}</span>'


class C:
    """Basit SVG tuvali (piksel koordinatı)."""

    def __init__(self, h, w=W):
        self.h, self.w, self.g = h, w, []

    def yazi(self, x, y, m, renk=LACIVERT, boy=14, hiza='middle'):
        self.g.append(f'<text x="{x}" y="{y}" text-anchor="{hiza}" font-family="DejaVu Sans" font-size="{boy}" '
                      f'font-weight="700" fill="{renk}">{m}</text>')

    def cizgi(self, a, b, c, d, renk='#222', k=1.4, kesik=False):
        ek = ' stroke-dasharray="4 3"' if kesik else ''
        self.g.append(f'<line x1="{a}" y1="{b}" x2="{c}" y2="{d}" stroke="{renk}" stroke-width="{k}"{ek}/>')

    def dik(self, x, y, w, h, dolgu=ACIK, renk=MAVI, r=0):
        self.g.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{dolgu}" stroke="{renk}" stroke-width="1.8"/>')

    def daire(self, x, y, r, dolgu=ACIK, renk=MAVI):
        self.g.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{dolgu}" stroke="{renk}" stroke-width="2"/>')

    def ok(self, a, b, c, d, renk=MAVI, k=2.2):
        import math
        t = math.atan2(d - b, c - a)
        self.cizgi(a, b, c - 8 * math.cos(t), d - 8 * math.sin(t), renk, k)
        p = [(c - 11 * math.cos(t + s), d - 11 * math.sin(t + s)) for s in (.45, -.45)]
        self.g.append(f'<path d="M{c} {d}L{p[0][0]:.1f} {p[0][1]:.1f}L{p[1][0]:.1f} {p[1][1]:.1f}z" fill="{renk}"/>')

    def bolmeler(self, x, y, n, en, boy=28, dolgu=ACIK, renk=MAVI, ic='k'):
        for i in range(n):
            self.dik(x + i * en, y, en, boy, dolgu, renk)
            if ic:
                self.yazi(x + i * en + en / 2, y + boy / 2 + 5, ic, LACIVERT, 14)

    def svg(self):
        return f'<svg class="graf" viewBox="0 0 {self.w} {self.h}" width="{self.w}" height="{self.h}">' + ''.join(self.g) + '</svg>'


# ===== 1. Oran =====
s = C(70)
s.yazi(96, 25, 'a', MAVI, 18, 'end'); s.bolmeler(112, 6, 2, 66, 26)
s.yazi(96, 61, 'b', TURUNCU, 18, 'end'); s.bolmeler(112, 42, 5, 66, 26, ACIKT, TURUNCU)
s.yazi(260, 24, '2 parça', MAVI, 14, 'start'); s.yazi(456, 60, '5 parça', TURUNCU, 14, 'start')
assert [k for k in range(1, 200) if 7 * k - 4 * k == 24] == [8] and 4 * 8 == 32
sonuc = [2 * k for k in range(1, 200) if F(2 * k + 6, 3 * k + 6) == F(3, 4)]
assert sonuc == [12] and F(750, 3000) == F(1, 4)
B1 = kutu(1, 'Oran', 'Oran, aynı cins iki çokluğun aynı birimle yazılmış bölümüdür.',
    s.svg() + formul(rk(f"{kesir('a', 'b')} = {kesir(2, 5)} → a = 2k, b = 5k"), rk('b ≠ 0, k ≠ 0')),
    ornek(1, f"Uzunlukları oranı {kesir(4, 7)} olan iki ipten biri diğerinden 24 cm uzundur. Kısa ip kaç cm’dir?",
          ['7k − 4k = 24, k = 8', 'Kısa ip = 4 · 8'], '32 cm'),
    ornek(2, f"Oranı {kesir(2, 3)} olan iki pozitif sayının her birine 6 eklenince oran {kesir(3, 4)} oluyor. Küçük sayı kaçtır?",
          [kesir('2k + 6', '3k + 6') + ' = ' + kesir(3, 4), '8k + 24 = 9k + 18, k = 6'], '12'),
    hata('750 g’ın 3 kg’a oranı', f"{kesir(750, 3)} = 250", f"{kesir(750, 3000)} = {kesir(1, 4)}"))

# ===== 2. Orantı =====
s = C(96)
for x, y, m, r in ((250, 22, 'a', MAVI), (250, 74, 'b', TURUNCU), (390, 22, 'c', TURUNCU), (390, 74, 'd', MAVI)):
    s.daire(x, y, 21, ACIK if r == MAVI else ACIKT, r); s.yazi(x, y + 6, m, LACIVERT, 18)
s.cizgi(224, 48, 276, 48, '#222', 2.4); s.cizgi(364, 48, 416, 48, '#222', 2.4); s.yazi(320, 24, '=', '#222', 22)
s.cizgi(269, 32, 371, 65, MAVI, 2.4); s.cizgi(371, 32, 269, 65, TURUNCU, 2.4)
s.yazi(200, 54, 'a · d', MAVI, 17, 'end'); s.yazi(440, 54, 'b · c', TURUNCU, 17, 'start')
assert [a for a in range(1, 200) if F(4, a) == F(a, 25)] == [10]
assert {5 * k + 5 * m for k in range(1, 8) for m in range(1, 8) if 3 * k + 3 * m == 21} == {35}
B2 = kutu(2, 'Orantı', 'İki oranın eşitliği orantıdır: içler çarpımı dışlar çarpımına eşittir.',
    s.svg() + formul(rk(f"{kesir('a', 'b')} = {kesir('c', 'd')} ⇔ a · d = b · c (b, d ≠ 0)"),
                     rk(f"{kesir('a', 'b')} = {kesir('c', 'd')} = k → {kesir('a + c', 'b + d')} = k (b + d ≠ 0)")),
    ornek(1, f"a &gt; 0 ve {kesir(4, 'a')} = {kesir('a', 25)} ise a kaçtır?", ['a · a = 4 · 25', 'a² = 100'], '10'),
    ornek(2, f"{kesir('a', 'b')} = {kesir('c', 'd')} = {kesir(3, 5)} ve a + c = 21 ise b + d kaçtır?",
          [kesir('a + c', 'b + d') + ' = ' + kesir(3, 5), kesir(21, 'b + d') + ' = ' + kesir(3, 5)], '35'),
    hata(f"{kesir('m', 'n')} = {kesir(5, 9)}", 'm = 5, n = 9', 'm = 5k, n = 9k (k ≠ 0)'))

# ===== 3. Doğru orantı =====
g = Graf(-.8, 8, -1.5, 13.5, 40, 9.6)
g.egri(lambda x: 1.5 * x, 0, 8)
for x in (2, 4, 6):
    y = int(1.5 * x); g.kilavuz(x, y); g.cizgi_px(g.X(0), g.Y(y), g.X(x), g.Y(y), GRI, 1, True)
    g.isaret_x(x); g.isaret_y(y); g.nokta(x, y)
g.yazi(5.3, 12, 'y = 1,5x', LACIVERT, 14, 'end')
assert F(8, 6) * 15 == 20 and all(F(8, 6) * (x + 6) - F(8, 6) * x == 8 for x in range(1, 20))
assert [x for x in range(1, 500) if F(x, 9 - 1) == F(12, 4 - 1)] == [32]
B3 = kutu(3, 'Doğru Orantı', 'Biri m katına çıkınca diğeri de m katına çıkıyorsa bölüm sabittir.',
    g.svg() + formul(rk(f"{kesir('y', 'x')} = k → y = k · x (x ≠ 0, k &gt; 0)"), rk('Grafik orijinden çıkar')),
    ornek(1, 'x ile y doğru orantılıdır. x 6 artınca y 8 artıyorsa x = 15 iken y kaçtır?',
          [f"k = {kesir(8, 6)} = {kesir(4, 3)}", f"y = {kesir(4, 3)} · 15"], '20'),
    ornek(2, 'x, (y − 1) ile doğru orantılıdır. y = 4 iken x = 12 ise y = 9 iken x kaçtır?',
          ['x = k(y − 1), 12 = 3k, k = 4', 'x = 4 · 8'], '32'),
    hata('y = x + 3 ilişkisi', 'Artıyor, doğru orantı', 'Orantı değil: y/x sabit değil'))

# ===== 4. Ters orantı =====
g = Graf(-.8, 13, -1.5, 13.5, 36, 9.6)
g.egri(lambda x: 24 / x, 1.85, 13)
for x, y, r, d in ((2, 12, None, 0), (4, 6, ACIK, 0), (8, 3, ACIKT, 0)):
    if r:
        g.g.insert(0, f'<rect x="{g.X(0)}" y="{g.Y(y)}" width="{g.X(x)-g.X(0)}" height="{g.Y(0)-g.Y(y)}" fill="{r}" fill-opacity=".6"/>')
    g.kilavuz(x, y); g.cizgi_px(g.X(0), g.Y(y), g.X(x), g.Y(y), GRI, 1, True)
    g.isaret_x(x); g.isaret_y(y); g.nokta(x, y)
g.yazi(7, 9.5, 'x · y = 24 (x &gt; 0)', LACIVERT, 14, 'start')
assert F(6 * 14, 21) == 4 and F(20 * (18 - 6), 20 + 10) == 8
B4 = kutu(4, 'Ters Orantı', 'Biri m katına çıkarken diğeri m’de birine iniyorsa çarpım sabittir.',
    g.svg() + formul(rk(f"x · y = k → y = {kesir('k', 'x')} (x ≠ 0, k &gt; 0)"), rk('Her dikdörtgenin alanı k')),
    ornek(1, 'x ile y ters orantılıdır. x = 6 iken y = 14 ise y = 21 iken x kaçtır?', ['6 · 14 = x · 21'], '4'),
    ornek(2, 'Bir miktar yem 20 tavuğa 18 gün yeter. 6 gün sonra 10 tavuk daha gelirse kalan yem kaç gün yeter?',
          ['Kalan: 20 · 12 = 240 tavuk·gün', '240 : 30 = 8'], '8 gün'),
    hata('a, b ile ters orantılı', f"{kesir('a', 'b')} = k", 'a · b = k'))

# ===== 5. Bileşik orantı =====
s = C(150)
s.dik(245, 52, 150, 46, ACIK, MAVI, 8); s.yazi(320, 81, 'üretilen iş', LACIVERT, 15)
for i, m in enumerate(('işçi sayısı', 'günlük saat', 'gün sayısı')):
    y = 8 + i * 50
    s.dik(40, y, 140, 34, ACIKT, TURUNCU, 8); s.yazi(110, y + 22, m)
    s.ok(182, y + 17, 243, 62 + i * 13, TURUNCU)
s.yazi(412, 72, 'hepsiyle', MAVI, 14, 'start'); s.yazi(412, 94, 'doğru orantılı', MAVI, 14, 'start')
k = F(9) / F(6, 4); assert k * F(10, 5) == 12
birim = F(60, 4 * 6 * 5); assert F(144) / (6 * 8 * birim) == 6
B5 = kutu(5, 'Bileşik Orantı', 'Doğru orantılı olanlar paya, ters orantılı olanlar paydaya yazılır.',
    s.svg() + formul(rk(f"z, x ile doğru, y ile ters: z = {kesir('k · x', 'y')} (k, y ≠ 0)"))
    + formul(rk(f"{kesir('işçi · saat · gün', 'iş')} = sabit (özdeş işçiler)")),
    ornek(1, 'a, b ile doğru, c ile ters orantılıdır. b = 6, c = 4 iken a = 9 ise b = 10, c = 5 iken a kaçtır?',
          [f"9 = {kesir('k · 6', 4)}, k = 6", f"a = {kesir('6 · 10', 5)}"], '12'),
    ornek(2, 'Özdeş 4 terzi günde 6 saat çalışıp 5 günde 60 gömlek dikiyor. 6 terzi günde 8 saat çalışıp 144 gömleği kaç günde diker?',
          [kesir('4 · 6 · 5', 60) + ' = ' + kesir('6 · 8 · g', 144), '2 = ' + kesir('g', 3)], '6 gün'),
    hata('Aynı işte işçi 2 katı, günlük saat yarısı olursa', 'Süre yarıya iner', 'Süre değişmez'))

# ===== 6. Üç çokluk =====
s = C(150)
for y, ad, n, r, renk in ((10, 'a', 9, ACIK, MAVI), (58, 'b', 12, ACIKT, TURUNCU), (106, 'c', 14, ACIK, MAVI)):
    s.yazi(72, y + 21, ad, renk, 18, 'end'); s.bolmeler(86, y, n, 32, 30, r, renk, '')
    s.yazi(86 + n * 32 + 12, y + 21, f'{n}k', renk, 15, 'start')
assert F(9, 12) == F(3, 4) and F(12, 14) == F(6, 7)
coz = [(a, b, c) for a in range(1, 200) for b in range(1, 200) for c in [F(2 * b, 5)] if 3 * a == 4 * b and a - c == 42]
assert [t[1] for t in coz] == [45]
assert [F(12 * t, 2) for t in range(1, 40) if F(12 * t, 2) + F(12 * t, 3) + F(12 * t, 4) == 52] == [24]
B6 = kutu(6, 'Üç Çokluğun Oranı', 'İki oranda ortak olan çokluğu aynı sayıya (EKOK) eşitle.',
    s.svg() + formul(rk('a : b = 3 : 4 = 9 : 12'), rk('b : c = 6 : 7 = 12 : 14'))
    + formul(rk('a : b : c = 9 : 12 : 14')),
    ornek(1, 'Pozitif a, b, c için 3a = 4b, 2b = 5c ve a − c = 42 ise b kaçtır?',
          ['a : b : c = 20 : 15 : 6', '14k = 42, k = 3'], 'b = 45'),
    ornek(2, '2a = 3b = 4c ve a + b + c = 52 ise a kaçtır?', ['a = 6k, b = 4k, c = 3k', '13k = 52, k = 4'], '24'),
    hata('5x = 2y (x, y ≠ 0)', f"{kesir('x', 'y')} = {kesir(5, 2)}", f"{kesir('x', 'y')} = {kesir(2, 5)}"))

# ===== 7. Paylaştırma =====
s = C(140)
s.yazi(320, 16, '70 TL → 2 ve 5 ile doğru orantılı', MAVI, 14)
s.bolmeler(110, 24, 2, 60, 30, ACIK, MAVI, '10'); s.bolmeler(230, 24, 5, 60, 30, ACIKT, TURUNCU, '10')
s.yazi(320, 86, '70 TL → 2 ve 5 ile ters orantılı', TURUNCU, 14)
s.bolmeler(110, 94, 5, 60, 30, ACIK, MAVI, '10'); s.bolmeler(410, 94, 2, 60, 30, ACIKT, TURUNCU, '10')
assert (2 * 10, 5 * 10) == (20, 50) and F(20, 2) == F(50, 5) and 50 * 2 == 20 * 5
kar = [12 * k for k in range(1, 5000) if 7 * k - 2 * k == 4500]; assert kar == [10800]
assert 3000 * F(6, 2) / (F(6, 2) + F(8, 4)) == 1800
B7 = kutu(7, 'Orantılı Paylaştırma', 'Doğru orantıda paylar sayılarla, ters orantıda sayıların tersleriyle orantılıdır.',
    s.svg() + formul(rk('a, b, c ile doğru: ak, bk, ck'), rk(f"Ters: {kesir('k', 'a')}, {kesir('k', 'b')}, {kesir('k', 'c')} (a, b, c &gt; 0)")),
    ornek(1, 'Kâr, 2, 3 ve 7 ile doğru orantılı paylaşılıyor. En büyük pay en küçükten 4500 TL fazlaysa kâr kaç TL’dir?',
          ['7k − 2k = 4500, k = 900', '12k = 12 · 900'], '10800 TL'),
    ornek(2, '3000 TL prim kıdemle doğru, geç kalma sayısıyla ters orantılı bölünüyor. Ada: 6 yıl, 2 kez; Efe: 8 yıl, 4 kez. Ada kaç TL alır?',
          [f"Ada : Efe = {kesir(6, 2)} : {kesir(8, 4)} = 3 : 2", '5k = 3000, 3k = 1800'], '1800 TL'),
    hata('3 ve 4 ile ters orantılı iki pay', '3k ve 4k', '4k ve 3k'))

# ===== 8. Ölçek =====
s = C(150)
s.dik(30, 8, 580, 134, '#f3f5ff', MAVI, 10)
s.yazi(46, 32, 'Ölçek 1 : 250 000', LACIVERT, 15, 'start')
xa, xb, y = 140, 500, 80            # 8 cm, 1 cm = 45 px
s.cizgi(xa, y, xb, y, TURUNCU, 3)
for i in range(9):
    s.cizgi(xa + 45 * i, y - 6, xa + 45 * i, y + 6, TURUNCU, 2)
s.daire(xa, y, 7, MAVI); s.daire(xb, y, 7, MAVI)
s.yazi(xa - 16, y + 5, 'A', LACIVERT, 16, 'end'); s.yazi(xb + 16, y + 5, 'B', LACIVERT, 16, 'start')
s.yazi(320, 60, 'haritada 8 cm', TURUNCU, 14); s.yazi(320, 116, 'gerçekte 20 km', MAVI, 14)
assert (xb - xa) / 45 == 8 and 8 * 250000 == 20 * 100000
assert F(9 * 400000, 600000) == 6 and F(700, F(7, 2)) == 200 and F(24, 10) * 200 / 100 == F(24, 5)
B8 = kutu(8, 'Ölçek', 'Ölçek, çizimdeki uzunluğun aynı birimdeki gerçek uzunluğa oranıdır.',
    s.svg() + formul(rk(f"Ölçek = {kesir('çizim', 'gerçek')}"), rk('1 m = 100 cm'), rk('1 km = 100 000 cm')),
    ornek(1, '1 : 400 000 ölçekli haritada 9 cm olan yol, 1 : 600 000 ölçekli haritada kaç cm’dir?',
          ['Gerçek: 9 · 400 000 cm', '3 600 000 : 600 000'], '6 cm'),
    ornek(2, 'Bir planda 7 m’lik duvar 3,5 cm çizilmiştir. Planda 2,4 cm olan duvar kaç m’dir?',
          [f"Ölçek: {kesir('3,5', '700')} = {kesir(1, 200)}", '2,4 · 200 = 480 cm'], '4,8 m'),
    hata('2 km kaç cm’dir?', '2000 cm', '200 000 cm'))

# ===== 9. Karışım =====
s = C(154)


def kap(x, oran, ust, alt, ic_su, ic_tuz):
    s.g.append(f'<path d="M{x} 24V126H{x+120}V24" fill="none" stroke="#222" stroke-width="2"/>')
    h = 90 * oran
    s.dik(x + 2, 125 - h, 116, h, ACIKT, TURUNCU)
    s.dik(x + 2, 35, 116, 90 - h, ACIK, MAVI)
    s.yazi(x + 60, 18, ust); s.yazi(x + 60, 147, alt)
    s.yazi(x + 60, 70, ic_su); s.yazi(x + 60, 125 - h / 2 + 5, ic_tuz, LACIVERT, 13)


kap(100, 1 / 4, '%25 tuzlu', '200 g', 'su %75', 'tuz %25')
kap(420, 1 / 4, 'tuz : su = 1 : 3', '50 g tuz, 150 g su', 'su: 3 pay', 'tuz: 1 pay')
s.ok(240, 80, 400, 80); s.yazi(320, 68, 'paylara ayır', MAVI, 13)
assert 200 // 4 == 50 and F(50, 150) == F(1, 3)
ilk = [8 * k for k in range(1, 100) if 5 * k == 3 * k + 10]; assert ilk == [40]
assert F(14 * 24 + 22 * 8, 32) == 16
B9 = kutu(9, 'Karışım ve Ayar', 'Her maddenin miktarını ayrı hesapla; yüzde, maddenin tüm karışıma oranıdır.',
    s.svg() + formul(rk(f"Oran = {kesir('madde', 'toplam karışım')}"), rk(f"{kesir('ayar', 24)} = saf altın oranı")),
    ornek(1, 'Fındık ile fıstığın oranı 5 : 3 olan karışıma 10 kg fıstık eklenince miktarlar eşitleniyor. İlk karışım kaç kg’dır?',
          ['5k = 3k + 10, k = 5', '8k = 40'], '40 kg'),
    ornek(2, '24 g 14 ayar ile 8 g 22 ayar altın eritilirse yeni altın kaç ayar olur?',
          [kesir('24 · 14 + 8 · 22', '24 + 8') + ' = ' + kesir(512, 32)], '16 ayar'),
    hata('%20 tuzlu suda tuz : su', '20 : 100', '20 : 80'))

# ===== 10. Dişli ve hız =====
s = C(162)
px = 2.0                                            # yarıçap = diş sayısı · px


def cark(x, n, ad, dolgu, renk):
    s.g.append(f'<circle cx="{x}" cy="78" r="{n*px+3}" fill="none" stroke="{renk}" stroke-width="5" pathLength="{2*n}" stroke-dasharray="1 1"/>')
    s.daire(x, 78, n * px, dolgu, renk); s.daire(x, 78, 3, '#222', '#222')
    s.yazi(x, 158, ad, renk, 14)


cark(190, 12, 'A: 12 diş', ACIK, MAVI)
cark(190 + 42 * px + 6, 30, 'B: 30 diş', ACIKT, TURUNCU)
s.ok(70, 45, 150, 58, MAVI); s.yazi(66, 41, '30 tur', MAVI, 14, 'end')
s.ok(480, 58, 390, 46, TURUNCU); s.yazi(486, 63, '12 tur', TURUNCU, 14, 'start')
assert 12 * 30 == 30 * 12
assert F(25 * 12, 30) == 10 and 10 * 20 == 10 * 20 and F(10 * 20, 10) == 20
sure = [3 * m for m in range(1, 50) if 4 * m - 3 * m == 2]; assert sure == [6] and 3 * 8 == 4 * 6
B10 = kutu(10, 'Dişli ve Hız', 'Birbirini döndüren çarklarda diş × tur, aynı yolda hız × süre sabittir.',
    s.svg() + formul(rk('diş₁ · tur₁ = diş₂ · tur₂'), rk('v₁ · t₁ = v₂ · t₂ (yol sabit)'))
    + formul(rk('Süre sabitse yollar hızlarla doğru orantılı')),
    ornek(1, 'A (12 diş), B’yi (30 diş) döndürüyor. B ile aynı mildeki C (20 diş), D’yi (10 diş) döndürüyor. A 25 tur atarsa D kaç tur atar?',
          ['B ve C: 12 · 25 : 30 = 10 tur', 'D: 20 · 10 : 10'], '20'),
    ornek(2, 'Aynı yolu giden iki aracın hızları oranı 3 : 4’tür. Yavaş olan 2 saat geç varıyorsa hızlı olan kaç saatte gider?',
          ['Süreler 4 : 3 → 4m − 3m = 2', 'm = 2, 3m = 6'], '6 saat'),
    hata('Aynı mile bağlı iki çark', 'diş × tur eşittir', 'tur sayıları eşittir'))

yaz(D, PID, 'Oran Orantı', 'Oran Orantı – Konu Özeti',
    ['Oran ve orantı', 'Doğru ve ters orantı', 'Bileşik orantı', 'Üç çokluğun oranı', 'Paylaştırma', 'Ölçek',
     'Karışım ve ayar', 'Dişli ve hız'],
    '', 'ORAN ORANTI', [[B1, B2], [B3, B4], [B5, B6], [B7, B8], [B9, B10]], sinav='TYT')
