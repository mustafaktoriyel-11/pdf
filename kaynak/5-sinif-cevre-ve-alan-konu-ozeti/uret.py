"""5. Sınıf Dikdörtgenin Çevresi ve Alanı konu özeti (8 kutu, 8 sayfa). Kullanım: python3 uret.py  ->  konu-ozeti.html"""
import os, sys
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.dont_write_bytecode = True
from ayt_ozet import *

PID = '5-sinif-cevre-ve-alan-konu-ozeti'
K, KK, KA, A, AA, KOYU, SOLUK = '#007A91', '#00525F', '#c9ecf1', '#a86400', '#ffe6a8', '#222', '#5f7378'
YSL, CIM = '#12894f', '#d5efd0'


def cevre(a, b):
    return 2 * (a + b)


def alan(a, b):
    """birim kareleri tek tek sayar."""
    return len({(i, j) for i in range(a) for j in range(b)})


def dikdortgenler(c=None, al=None):
    """kenarları doğal sayı olan farklı dikdörtgenler (kare dahil)."""
    return [(a, b) for a in range(1, 101) for b in range(a, 101)
            if (c is None or cevre(a, b) == c) and (al is None or a * b == al)]


SAYAC = [0]


def hata(durum, yanlis, dogru, neden):
    SAYAC[0] = 0
    return (f'<div class="hata"><b class="et">Sık hata</b><div class="d">{durum}<br><span style="font-size:12px;color:#6b4a00">{neden}</span></div>'
            f'<div class="s">{YOK} {yanlis}</div><div class="s">{VAR} {dogru}</div></div>')


def dene(soru, cevap):
    SAYAC[0] += 1
    return (f'<div style="display:flex;align-items:center;gap:10px;padding:3px 12px;border-top:1px solid var(--kenar);font-size:14px">'
            f'<b style="color:{K};flex:none">Sen dene {SAYAC[0]}</b><span style="flex:1">{soru}</span>'
            f'<span style="display:inline-block;transform:rotate(180deg);font-size:11px;color:{SOLUK};flex:none">Cevap: {cevap}</span></div>'
            f'<div style="flex:1;min-height:56px;display:flex;flex-direction:column;margin:0 12px 10px;border:1px dashed #9fc9d1;border-radius:10px;'
            f'background:#fff radial-gradient(#b4d3d9 1px,transparent 1.2px) 0 0/18px 18px"><span style="align-self:flex-start;background:#fff;padding:2px 8px;border-radius:10px;font-size:12px;color:{SOLUK}">İşlem alanın</span></div>')


def not_(m):
    return f'<div class="kural" style="font-size:13.5px">{m}</div>'


def ff(*x):
    return formul(*[f'<span>{i}</span>' for i in x])


# ---------- SVG ----------
def svg(w, h, *g):
    return f'<svg class="graf" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{"".join(g)}</svg>'


def yazi(x, y, m, renk=KK, boy=15, hiza='middle'):
    return (f'<text x="{x:g}" y="{y:g}" text-anchor="{hiza}" font-family="DejaVu Sans" font-size="{boy}" '
            f'font-weight="700" fill="{renk}">{m}</text>')


def cz(a, b, c, d, renk=KOYU, kal=1.4, kesik=False):
    ek = ' stroke-dasharray="5 4"' if kesik else ''
    return f'<line x1="{a:g}" y1="{b:g}" x2="{c:g}" y2="{d:g}" stroke="{renk}" stroke-width="{kal}"{ek}/>'


def dik(x, y, w, h, dolgu='#fff', renk=KK, kal=1.4, rx=0):
    return (f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{rx}" fill="{dolgu}" '
            f'stroke="{renk}" stroke-width="{kal}"/>')


def daire(x, y, r, dolgu, renk=KK, kal=1.6):
    return f'<circle cx="{x:g}" cy="{y:g}" r="{r}" fill="{dolgu}" stroke="{renk}" stroke-width="{kal}"/>'


def ok(x1, y, x2, renk=A):
    return cz(x1, y, x2 - 8, y, renk, 3) + f'<path d="M{x2:g} {y:g}l-11 -6.5v13z" fill="{renk}"/>'


def izgara(x, y, sut, sat, h, dolgu=KA, renk='#6fa9b3', dis=KK, kal=2.2):
    g = [dik(x + i * h, y + j * h, h, h, dolgu, renk, .9) for i in range(sut) for j in range(sat)]
    g.append(dik(x, y, sut * h, sat * h, 'none', dis, kal))
    return ''.join(g)


# ================= 1. Çevre: kenarı aç, düz çizgi yap =================
def b1():
    b = 26
    x, y, w, h = 50, 34, 6 * b, 4 * b
    g = [dik(x, y, w, h, CIM, 'none', 0)]
    for i, (i1, j1) in enumerate([(1, 1), (5, 1), (2, 3), (4, 3)]):
        g.append(daire(x + i1 * b - 6, y + j1 * b - 6, 8, '#8fcf86', YSL, 1.2))
    kenar = [(x, y, x + w, y, K), (x + w, y, x + w, y + h, A), (x + w, y + h, x, y + h, K), (x, y + h, x, y, A)]
    for a, c, d, e, r in kenar:
        g.append(cz(a, c, d, e, r, 6))
    g += [daire(px, py, 5, '#fff', KK, 2) for px in (x, x + w) for py in (y, y + h)]
    g.append(yazi(x + w / 2, y - 11, '6 m', K, 16) + yazi(x + w / 2, y + h + 24, '6 m', K, 16))
    g.append(yazi(x - 8, y + h / 2 + 5, '4 m', A, 15, 'end') + yazi(x + w + 8, y + h / 2 + 5, '4 m', A, 15, 'start'))
    g.append(yazi(x + w / 2, y + h / 2 + 6, 'bahçe', YSL, 15))
    # açılmış kenarlar
    u, ox, oy = 17, 296, 88
    bas = ox
    for n, r in ((6, K), (4, A), (6, K), (4, A)):
        g.append(cz(bas, oy, bas + n * u, oy, r, 8))
        for i in range(n + 1):
            g.append(cz(bas + i * u, oy - 7, bas + i * u, oy + 7, '#fff', 1.2))
        g.append(yazi(bas + n * u / 2, oy - 14, str(n), r, 17))
        bas += n * u
    for t in (ox, bas):
        g.append(cz(t, oy - 12, t, oy + 30, KK, 1.6))
    g.append(cz(ox, oy + 24, bas, oy + 24, KK, 1.6))
    g.append(yazi((ox + bas) / 2, oy + 46, 'toplam 20 m', KK, 17))
    g.append(yazi((ox + bas) / 2, 30, 'Kenarları aç, uç uca diz', SOLUK, 14))
    assert bas - ox == cevre(6, 4) * u == 20 * u
    return svg(650, 170, *g)


assert cevre(6, 4) == 6 + 4 + 6 + 4 == 20 and cevre(9, 5) == 28 and 4 * 8 == cevre(8, 8) == 32
assert cevre(8, 3) == 22 and cevre(5, 5) == 20 and cevre(10, 6) == 32 and cevre(7, 2) == 18
B1 = kutu(1, 'Dikdörtgen ve Karenin Çevresi', 'Çevre, bir şeklin etrafını bir kez dolaşan yolun uzunluğudur: kenarların hepsini topla.',
          b1() + ff('Dikdörtgen: 6 + 4 + 6 + 4 = 20 m', 'Kare: 4 × bir kenar')
          + not_('Dikdörtgende karşılıklı kenarlar eşittir. Karede dört kenar da eşittir.'),
          ornek(1, 'Kenarları 9 cm ve 5 cm olan dikdörtgenin çevresi kaç cm’dir?', ['9 + 5 + 9 + 5'], '28 cm'),
          ornek(2, 'Bir kenarı 8 cm olan karenin çevresi kaç cm’dir?', ['4 × 8'], '32 cm'),
          dene('Kenarları 8 cm ve 3 cm olan dikdörtgenin çevresi kaç cm’dir?', '22 cm')
          + dene('Bir kenarı 5 m olan karenin çevresi kaç metredir?', '20 m')
          + dene('ABCD dikdörtgeninde AB = 10 cm, BC = 6 cm. Ç(ABCD) kaçtır?', '32 cm')
          + hata('Kenarları 7 cm ve 2 cm olan dikdörtgenin çevresi?', '9 cm', '18 cm', '7 + 2 yalnız yarım turdur. Dört kenarı da say.'))


# ================= 2. Çevresi belli dikdörtgen: kibrit çöpleri =================
def kibrit(x1, y1, x2, y2):
    dx, dy = (x2 - x1), (y2 - y1)
    a, b = (x1 + dx * .1, y1 + dy * .1), (x1 + dx * .9, y1 + dy * .9)
    return (f'<line x1="{a[0]:g}" y1="{a[1]:g}" x2="{b[0]:g}" y2="{b[1]:g}" stroke="#d9a35b" stroke-width="5" stroke-linecap="round"/>'
            + f'<circle cx="{b[0]:g}" cy="{b[1]:g}" r="4.2" fill="#c0392b"/>')


def kibritli(x, y, w, h, u=30):
    g, n = [], 0
    for i in range(w):
        g += [kibrit(x + i * u, y, x + (i + 1) * u, y), kibrit(x + (i + 1) * u, y + h * u, x + i * u, y + h * u)]
        n += 2
    for j in range(h):
        g += [kibrit(x + w * u, y + j * u, x + w * u, y + (j + 1) * u), kibrit(x, y + (j + 1) * u, x, y + j * u)]
        n += 2
    assert n == 14
    g.append(yazi(x + w * u / 2, 145, f'{w} + {h} = {w + h}', K, 17))
    return ''.join(g)


assert dikdortgenler(c=14) == [(1, 6), (2, 5), (3, 4)]
S2 = svg(650, 152, kibritli(22, 24, 6, 1), kibritli(260, 24, 5, 2), kibritli(468, 24, 4, 3))
assert 18 // 2 - 6 == 3 and len(dikdortgenler(c=12)) == 3 and 20 // 2 - 7 == 3 and 36 // 4 == 9 and len(dikdortgenler(c=10)) == 2 and 16 // 2 - 5 == 3
B2 = kutu(2, 'Çevresi Belli Dikdörtgen', 'Çevrenin yarısı, yan yana duran iki kenarın toplamıdır.',
          not_('14 kibrit çöpüyle 3 farklı dikdörtgen kurulur. Hepsinde iki kenarın toplamı 14 ÷ 2 = 7’dir.')
          + S2 + ff('Uzun kenar + kısa kenar = Çevre ÷ 2')
          + not_('Kenarları doğal sayı olan bütün ikilileri küçükten başlayarak yaz; hiçbirini atlama.'),
          ornek(1, 'Çevresi 18 cm olan dikdörtgenin bir kenarı 6 cm. Öteki kenarı kaç cm’dir?', ['18 ÷ 2 = 9', '9 − 6 = 3'], '3 cm'),
          ornek(2, 'Çevresi 12 cm olan kaç farklı dikdörtgen çizilir? (Kenarlar doğal sayı; kare de sayılır.)', ['12 ÷ 2 = 6', '1 ile 5, 2 ile 4, 3 ile 3'], '3 tane'),
          dene('Çevresi 20 cm olan dikdörtgenin bir kenarı 7 cm. Öteki kaç cm?', '3 cm')
          + dene('Çevresi 36 m olan karenin bir kenarı kaç metredir?', '9 m')
          + dene('Çevresi 10 cm olan kaç farklı dikdörtgen vardır? (Kenarlar doğal sayı.)', '2 tane')
          + hata('Çevresi 16 cm, bir kenarı 5 cm. Öteki kenar?', '11 cm', '3 cm', 'Önce çevrenin yarısını al: 16 ÷ 2 = 8, sonra 8 − 5 = 3.'))


# ================= 3. Birim kare: boşluk yok, üst üste yok =================
def b3():
    u = 34
    g = []
    # yanlış: boşluklu
    x = 14
    g.append(dik(x, 34, 3 * u, 2 * u, '#fff', KK, 2.2))
    for i, j in ((0, 0), (1, 0), (2, 0), (0, 1), (1, 1), (2, 1)):
        g.append(dik(x + i * u + 4, 34 + j * u + 4, u - 8, u - 8, AA, A, 1.2))
    g.append(yazi(x + 1.5 * u, 24, '✗ boşluk var', '#c0392b', 14))
    # yanlış: üst üste
    x = 150
    g.append(dik(x, 34, 3 * u, 2 * u, '#fff', KK, 2.2))
    for j in range(2):
        for i in range(4):
            g.append(f'<rect x="{x + i * 22.6:g}" y="{34 + j * u}" width="{u}" height="{u}" fill="{AA}" fill-opacity=".75" stroke="{A}" stroke-width="1.2"/>')
    g.append(yazi(x + 1.5 * u, 24, '✗ üst üste', '#c0392b', 14))
    g.append(cz(296, 12, 296, 150, '#a9d6de'))
    # doğru
    x, y = 346, 34
    g.append(izgara(x, y, 6, 3, u))
    for j in range(3):
        for i in range(6):
            g.append(yazi(x + i * u + u / 2, y + j * u + u / 2 + 5, str(j * 6 + i + 1), KK, 13.5))
    g.append(yazi(x + 3 * u, 24, '✓ tam kaplandı: 18 birim kare', YSL, 14))
    # birim
    g.append(dik(14, 120, 30, 30, KA, KK, 2) + yazi(56, 141, '= 1 birim kare', KK, 15, 'start'))
    assert alan(6, 3) == 18
    return svg(650, 160, *g)


assert alan(8, 3) == 24 and 28 // 7 == 4 and alan(9, 2) == 18 and alan(4, 5) == 20 and 30 // 5 == 6 and alan(5, 4) == 20
B3 = kutu(3, 'Birim Karelerle Alan Ölçme', 'Alan, bir şeklin içini boşluksuz ve üst üste bindirmeden kaplayan birim kare sayısıdır.',
          b3() + not_('Kareleri tek tek saymak yerine sıra sıra say: her sırada 6 kare, 3 sıra → 6 + 6 + 6 = 18.'),
          ornek(1, 'Bir dikdörtgende 3 sıra, her sırada 8 birim kare var. Alanı kaçtır?', ['8 + 8 + 8'], '24 birim kare'),
          ornek(2, '28 birim kareyle, her sırada 7 kare olan dikdörtgen yapılıyor. Kaç sıra olur?', ['7, 14, 21, 28'], '4 sıra'),
          dene('2 sıra, her sırada 9 birim kare: alan kaç birim karedir?', '18')
          + dene('5 sıra, her sırada 4 birim kare: alan kaç birim karedir?', '20')
          + dene('Alan 30 birim kare, sıra sayısı 5. Her sırada kaç kare var?', '6')
          + hata('4 sıra, her sırada 5 birim kare: alan?', '9', '20', 'Sıra sayısı ile sıradaki kare sayısı toplanmaz; 5 kare 4 kez sayılır.'))


# ================= 4. Alan = iki kenarın çarpımı =================
def b4():
    u = 30
    x, y = 70, 34
    g = [izgara(x, y, 7, 5, u, '#fff')]
    g += [dik(x + i * u, y, u, u, KA, K, 1.6) for i in range(7)]
    g.append(yazi(x + 3.5 * u, 24, '7 cm: bir sırada 7 kare', K, 15))
    for i in range(7):
        g.append(yazi(x + i * u + u / 2, y + 20, str(i + 1), KK, 13))
    for j in range(5):
        g.append(yazi(x - 12, y + j * u + 20, str(j + 1), A, 15, 'end'))
    g.append(yazi(x + 3.5 * u, y + 5 * u + 24, '5 cm: 5 sıra', A, 15))
    # birimler
    g.append(dik(340, 40, 30, 30, KA, KK, 2) + yazi(355, 90, '1 cm', KK, 13))
    g.append(yazi(382, 52, '1 cm²', KK, 18, 'start') + yazi(382, 72, 'parmak ucu kadar', SOLUK, 12.5, 'start'))
    g.append(dik(525, 30, 110, 110, AA, A, 2.4))
    g.append(yazi(580, 62, '1 m²', KK, 20) + yazi(580, 84, 'yere çizilen', SOLUK, 12.5) + yazi(580, 101, 'büyük kare', SOLUK, 12.5))
    g.append(yazi(580, 160, '1 m', A, 14) + cz(525, 146, 635, 146, A, 1.6))
    g.append(yazi(425, 122, 'Küçük yüzey: cm²', KK, 14) + yazi(425, 144, 'Büyük yüzey: m²', KK, 14))
    return svg(650, 214, *g)


assert alan(7, 5) == 35 and alan(9, 6) == 54 and alan(8, 8) == 64 and alan(10, 4) == 40 and alan(7, 7) == 49 and 42 // 6 == 7 and alan(6, 6) == 36
B4 = kutu(4, 'Alan: Kenarları Çarp', 'Dikdörtgenin alanı, yan yana duran iki kenarının çarpımıdır.',
          b4() + ff('Alan = 7 × 5 = 35 cm²', 'Karenin alanı = kenar × kenar'),
          ornek(1, 'Kenarları 9 cm ve 6 cm olan dikdörtgenin alanı kaçtır?', ['9 × 6'], '54 cm²'),
          ornek(2, 'Bir kenarı 8 m olan kare salonun alanı kaçtır?', ['8 × 8'], '64 m²'),
          dene('Kenarları 10 m ve 4 m olan dikdörtgenin alanı kaç m²’dir?', '40 m²')
          + dene('KLMN karesinde KL = 7 cm. A(KLMN) kaçtır?', '49 cm²')
          + dene('Alanı 42 cm², bir kenarı 6 cm olan dikdörtgenin öteki kenarı?', '7 cm')
          + hata('Bir kenarı 6 cm olan karenin alanı?', '24 cm²', '36 cm²', '4 × 6 = 24 karenin çevresidir. Alan için 6 × 6 yapılır.'))


# ================= 5. Aynı çevre, farklı alan: ipten ağıllar =================
def b5():
    u = 26
    g, x = [], 12
    for a, b in ((1, 7), (2, 6), (3, 5), (4, 4)):
        assert cevre(a, b) == 16
        w, h = b * u, a * u
        y = 142 - h
        g.append(izgara(x, y, b, a, u, CIM, '#9fcf96', A, 3.5))
        g += [daire(px, py, 4, '#8a5a2b', '#8a5a2b', 1) for px in (x, x + w) for py in (y, y + h)]
        g.append(yazi(x + w / 2, 166, f'{b} m × {a} m', KK, 14))
        g.append(yazi(x + w / 2, 188, f'{alan(a, b)} m²', K, 18))
        x += w + 18
    g.append(yazi(330, 16, 'Her birinin etrafında 16 m ip var', A, 15))
    assert x - 18 == 650 - 12
    return svg(650, 196, *g)


assert cevre(1, 5) == cevre(3, 3) == 12 and max(a * b for a, b in dikdortgenler(c=20)) == 25
assert alan(3, 4) - alan(1, 6) == 6 and cevre(1, 6) == cevre(3, 4) == 14 and max(a * b for a, b in dikdortgenler(c=10)) == 6 and alan(2, 18 // 2 - 2) == 14
B5 = kutu(5, 'Aynı Çevre, Farklı Alan', 'Çevreleri aynı olan dikdörtgenlerin alanları farklı olabilir. (Kenarlar doğal sayı.)',
          b5() + not_('Kenarlar birbirine yaklaştıkça alan büyür. En büyük alan burada karededir: 16 m².')
          + not_('(Kare de özel bir dikdörtgendir.)'),
          ornek(1, 'Çevresi 12 cm olan iki dikdörtgen: 5 × 1 ve 3 × 3. Alanları kaçtır?', ['5 × 1 = 5', '3 × 3 = 9'], '5 cm² ve 9 cm²'),
          ornek(2, 'Çevresi 20 m olan dikdörtgenin alanı en çok kaç m² olur?', ['İki kenarın toplamı 10', 'En yakın kenarlar: 5 ve 5'], '25 m²'),
          dene('6 cm × 1 cm ile 4 cm × 3 cm dikdörtgenlerin alanları farkı?', '6 cm²')
          + dene('Çevresi 10 cm olan dikdörtgenin alanı en çok kaç cm²’dir?', '6 cm²')
          + dene('Çevresi 18 cm, kısa kenarı 2 cm olan dikdörtgenin alanı?', '14 cm²')
          + hata('Çevreleri eşit iki dikdörtgenin alanları için ne denir?', 'Hep eşittir', 'Farklı olabilir', '7 × 1 ile 4 × 4’ün çevresi 16’dır; alanları 7 ve 16’dır.'))


# ================= 6. Aynı alan, farklı çevre: 24 karo =================
def b6():
    u = 17
    g = []

    def bir(x, y, sut, sat):
        assert sut * sat == 24
        w = sut * u
        g.append(izgara(x, y, sut, sat, u, KA, '#6fa9b3', KK, 2.6))
        g.append(yazi(x + w / 2, y + sat * u + 20, f'{sut} × {sat} → çevre {cevre(sut, sat)} birim', KK, 14))

    bir(121, 26, 24, 1)
    bir(14, 96, 12, 2)
    bir(260, 88, 8, 3)
    bir(490, 80, 6, 4)
    g.append(yazi(325, 16, 'Her dikdörtgen tam 24 birim kare', K, 15))
    return svg(650, 174, *g)


assert dikdortgenler(al=24) == [(1, 24), (2, 12), (3, 8), (4, 6)] and [cevre(a, b) for a, b in dikdortgenler(al=24)] == [50, 28, 22, 20]
assert cevre(2, 6) == 16 and cevre(3, 4) == 14 and min(cevre(a, b) for a, b in dikdortgenler(al=16)) == 16
assert cevre(2, 9) == 22 and len(dikdortgenler(al=20)) == 3 and min(cevre(a, b) for a, b in dikdortgenler(al=36)) == 24 and cevre(3, 3) == 12
B6 = kutu(6, 'Aynı Alan, Farklı Çevre', 'Alanları aynı olan dikdörtgenlerin çevreleri farklı olabilir. (Kenarlar doğal sayı.)',
          b6() + not_('İnce uzun dikdörtgenin çevresi büyüktür. Kenarlar birbirine yaklaştıkça çevre küçülür.'),
          ornek(1, 'Alanı 12 cm² olan 6 × 2 ve 4 × 3 dikdörtgenlerinin çevreleri?', ['6 + 2 + 6 + 2 = 16', '4 + 3 + 4 + 3 = 14'], '16 cm ve 14 cm'),
          ornek(2, 'Alanı 16 cm² olan dikdörtgenin çevresi en az kaç cm’dir?', ['16×1, 8×2, 4×4', 'Çevreler: 34, 20, 16'], '16 cm'),
          dene('Alanı 18 cm², bir kenarı 2 cm olan dikdörtgenin çevresi?', '22 cm')
          + dene('Alanı 20 birim kare olan kaç farklı dikdörtgen vardır?', '3 tane')
          + dene('Alanı 36 birim kare olan dikdörtgenin çevresi en az kaç birimdir?', '24 birim')
          + hata('Alanı 9 cm² olan karenin çevresi?', '9 cm', '12 cm', 'Alan ile çevre aynı şey değil. Kenar 3 cm’dir: 4 × 3 = 12.'))


# ================= 7. Kes, birleştir =================
def b7():
    u = 24
    g = []
    x, y = 14, 40
    g.append(izgara(x, y, 6, 2, u, KA) + izgara(x, y + 2 * u, 6, 2, u, AA, '#d3ad5a'))
    g.append(cz(x - 8, y + 2 * u, x + 6 * u + 8, y + 2 * u, '#c0392b', 2.6, True))
    g.append(yazi(x + 6 * u + 14, y + 2 * u + 8, '✂', '#c0392b', 22, 'start'))
    g.append(yazi(x + 3 * u, 30, 'Önce: 6 × 4', KK, 15))
    g.append(yazi(x + 3 * u, y + 4 * u + 24, 'alan 24 · çevre 20', KK, 14))
    g.append(ok(196, y + 2 * u, 248))
    x2 = 270
    y2 = y + u
    u2 = 30
    g.append(izgara(x2, y2, 6, 2, u2, KA) + izgara(x2 + 6 * u2, y2, 6, 2, u2, AA, '#d3ad5a'))
    g.append(yazi(x2 + 6 * u2, 30, 'Sonra: 12 × 2', KK, 15))
    g.append(yazi(x2 + 6 * u2, y2 + 2 * u2 + 24, 'alan 24 · çevre 28', KK, 14))
    assert alan(6, 4) == alan(12, 2) == alan(6, 2) * 2 == 24 and cevre(6, 4) == 20 and cevre(12, 2) == 28
    return svg(650, 172, *g)


assert alan(16, 2) == alan(8, 4) == 32 and alan(5, 4) + alan(3, 4) == 32 and cevre(8, 4) == 24
assert 6 + 10 == 16 and alan(9, 4) - 15 == 21 and cevre(6, 4) == 20
B7 = kutu(7, 'Kes, Yeniden Birleştir', 'Bir şekli kesip parçaları boşluksuz ve üst üste bindirmeden birleştirirsen alan değişmez.',
          b7() + not_('Hiçbir kare kaybolmadı, yeni kare de gelmedi. Ama şeklin etrafı değişti: çevre değişebilir.'),
          ornek(1, '8 cm × 4 cm karton iki parçaya kesilip 16 cm × 2 cm dikdörtgen yapılıyor. Yeni alan?', ['Alan değişmez: 8 × 4'], '32 cm²'),
          ornek(2, '5 × 4 ve 3 × 4 cm’lik iki dikdörtgen, 4 cm’lik kenarlarından birleşiyor. Alan ve çevre?', ['Yeni şekil: 8 cm × 4 cm', '8 × 4 = 32 · 8+4+8+4 = 24'], '32 cm² ve 24 cm'),
          dene('6 cm² ve 10 cm²’lik iki parça birleşince alan kaç cm² olur?', '16 cm²')
          + dene('9 cm × 4 cm kâğıt ikiye kesiliyor. Bir parça 15 cm² ise öteki?', '21 cm²')
          + dene('4 × 4 cm’lik kareye 2 × 4 cm’lik dikdörtgen ekleniyor (4 cm’lik kenardan). Çevre?', '20 cm')
          + hata('Kesilip yeniden birleştirilen şeklin çevresi için ne denir?', 'Hep aynı kalır', 'Değişebilir', 'Aynı kalan alandır. 6 × 4’te çevre 20, 12 × 2’de 28’dir.'))


# ================= 8. Problemler: etrafı mı, içi mi? =================
def b8():
    g = []
    # çevre: çerçeve
    g.append(yazi(150, 20, 'ETRAFI DOLAŞIYORSA: ÇEVRE', A, 15))
    g.append(dik(50, 34, 200, 120, '#e7b25f', '#8a5a2b', 2) + dik(66, 50, 168, 88, '#cfeaf7', '#8a5a2b', 2))
    g.append('<path d="M66 138l48 -52 34 34 30 -26 56 44z" fill="#7cbf74"/>' + daire(200, 72, 12, '#ffd54a', '#e2a400', 1.4))
    g.append(dik(58, 42, 184, 104, 'none', '#c0392b', 2.4).replace('/>', ' stroke-dasharray="7 5"/>'))
    g.append(yazi(150, 176, 'çerçeve · çit · kurdele · süpürgelik', KK, 13.5))
    g.append(cz(325, 14, 325, 182, '#a9d6de'))
    g.append(yazi(500, 20, 'İÇİNİ KAPLIYORSA: ALAN', K, 15))
    x, y = 400, 34
    g.append(dik(x, y, 210, 120, '#f3dfbf', KK, 2.4))
    g.append(dik(x + 8, y + 8, 194, 104, '#8fd0da', K, 2.4, 4))
    g += [cz(x + 8, y + 8 + j * 17, x + 202, y + 8 + j * 17, '#c9ecf1', 5) for j in range(1, 6)]
    g.append(dik(x + 24, y + 22, 162, 76, 'none', KK, 2.4, 3))
    g.append(yazi(505, 176, 'halı · çim · boya · kaplama', KK, 13.5))
    return svg(650, 186, *g)


assert 3 * cevre(8, 5) == 78 and 5 * alan(8, 5) == 200 and cevre(2, 2) == 8 and alan(5, 3) == 15 and cevre(9, 6) - 2 == 28 and alan(8, 5) <= 100
B8 = kutu(8, 'Çevre ve Alan Problemleri', 'Önce karar ver: soru şeklin etrafını mı, içini mi soruyor?',
          b8() + ff('Çevre → cm, m', 'Alan → cm², m²'),
          ornek(1, '8 m × 5 m bahçenin etrafına 3 sıra tel çekiliyor. Kaç metre tel gerekir?', ['Çevre: 8+5+8+5 = 26', '3 × 26'], '78 m'),
          ornek(2, '8 m × 5 m yere çim seriliyor. 1 m² çim 5 lira. Kaç lira ödenir?', ['Alan: 8 × 5 = 40', '40 × 5'], '200 lira'),
          dene('Bir kenarı 2 m olan kare örtünün etrafına kaç metre dantel gerekir?', '8 m')
          + dene('5 m × 3 m zemine, 1 m²’lik kare halılardan kaç tane gerekir?', '15')
          + dene('9 m × 6 m bahçeye çit çekiliyor. 2 m’lik kapı boş kalıyor. Çit kaç m?', '28 m')
          + hata('Odayı halıyla kaplamak için hangisi bulunur?', 'Çevre', 'Alan', 'Halı odanın içini kaplar; etrafını dolaşmaz.'))

yaz(D, PID, 'Çevre ve Alan', 'Çevre ve Alan – Konu Özeti',
    ['Dikdörtgen ve kare', 'Birim kare', 'Alan', 'Kes–birleştir', 'Problemler'],
    '', 'ÇEVRE VE ALAN', [[B1], [B2], [B3], [B4], [B5], [B6], [B7], [B8]], sinav='5', ders='5. Sınıf Matematik', tema='lgs')
