"""6. Sınıf Cebirsel İfadeler ve Örüntüler konu özeti (9 kutu, 9 sayfa). Kullanım: python3 uret.py  ->  konu-ozeti.html"""
import os, sys, math
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.dont_write_bytecode = True
from ayt_ozet import *

PID = '6-sinif-cebirsel-dusunme-konu-ozeti'
K, KK, KA, A, AA, KOYU, SOLUK = '#007A91', '#00525F', '#c9ecf1', '#a86400', '#ffe6a8', '#222', '#5f7378'
SAYAC = [0]


def hata(durum, yanlis, dogru, neden):
    SAYAC[0] = 0
    return (f'<div class="hata"><b class="et">Sık hata</b><div class="d">{durum}<br><span style="font-size:12px;color:#6b4a00">{neden}</span></div>'
            f'<div class="s">{YOK} {yanlis}</div><div class="s">{VAR} {dogru}</div></div>')


def dene(soru, cevap):
    SAYAC[0] += 1
    return (f'<div style="display:flex;align-items:center;gap:10px;padding:3px 12px;border-top:1px solid var(--kenar);font-size:13.5px">'
            f'<b style="color:{K}">Sen dene {SAYAC[0]}</b><span style="flex:1">{soru}</span>'
            f'<span style="display:inline-block;transform:rotate(180deg);font-size:11px;color:{SOLUK}">Cevap: {cevap}</span></div>'
            f'<div style="flex:1;min-height:34px;display:flex;flex-direction:column;margin:0 12px 7px;border:1px dashed #9fc9d1;border-radius:10px;'
            f'background:#fff radial-gradient(#b4d3d9 1px,transparent 1.2px) 0 0/18px 18px"><span style="align-self:flex-start;background:#fff;padding:1px 8px;border-radius:10px;font-size:11.5px;color:{SOLUK}">İşlem alanın</span></div>')


def not_(m):
    return f'<div class="kural" style="font-size:13px">{m}</div>'


# ---------- SVG ----------
def svg(w, h, *g):
    assert w <= 670
    return f'<svg class="graf" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{"".join(g)}</svg>'


def yazi(x, y, m, renk=KK, boy=15, hiza='middle'):
    return (f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{hiza}" font-family="DejaVu Sans" font-size="{boy}" '
            f'font-weight="700" fill="{renk}">{m}</text>')


def cz(a, b, c, d, renk=KOYU, kal=2.4, kesik=False):
    ek = ' stroke-dasharray="6 5"' if kesik else ''
    return f'<line x1="{a:.1f}" y1="{b:.1f}" x2="{c:.1f}" y2="{d:.1f}" stroke="{renk}" stroke-width="{kal}" stroke-linecap="round"{ek}/>'


def daire(x, y, r, dolgu=KOYU, renk=None, kal=1.6):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{dolgu}" stroke="{renk or dolgu}" stroke-width="{kal}"/>'


def cok(ps, dolgu=KA, renk=KK, kal=2.4):
    return (f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in ps)}" fill="{dolgu}" stroke="{renk}" '
            f'stroke-width="{kal}" stroke-linejoin="round"/>')


def dik(x, y, w, h, dolgu='#fff', renk=KK, kal=1.6, rx=0):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{dolgu}" stroke="{renk}" stroke-width="{kal}"/>'


def ok(x, y, a, renk=KOYU, b=11):
    yon = lambda t: (x + b * math.cos(math.radians(t)), y - b * math.sin(math.radians(t)))
    p, q = yon(a + 155), yon(a - 155)
    return f'<path d="M{x:.1f} {y:.1f}L{p[0]:.1f} {p[1]:.1f}L{q[0]:.1f} {q[1]:.1f}Z" fill="{renk}"/>'


def sag_ok(x1, x2, y, renk=K):
    return cz(x1, y, x2 - 6, y, renk, 2.6) + ok(x2, y, 0, renk)


def asagi(x, y1, y2, renk=K):
    return cz(x, y1, x, y2 - 6, renk, 2.4) + ok(x, y2, 270, renk)


# ================= 1. Değişken ve cebirsel ifade =================
def kapali(x, y, m='m'):
    return (dik(x, y + 14, 74, 56, AA, A, 2.2, 6) + dik(x - 4, y + 4, 82, 14, '#ffd97a', A, 2.2, 4)
            + yazi(x + 37, y + 52, m, KK, 24))


def bilye(x, y):
    return daire(x, y, 11, KA, KK, 2) + daire(x - 3.5, y - 3.5, 3, '#fff')


g = [yazi(330, 18, 'Kapalı kutuda kaç misket olduğunu bilmiyoruz: sayısına m diyelim.', SOLUK, 13)]
# m + 3
g += [kapali(14, 34)] + [bilye(106 + 28 * i, 88) for i in range(3)] + [yazi(98, 128, 'm + 3', KK, 21)]
# 2m + 1
g += [kapali(234, 34), kapali(320, 34), bilye(418, 88), yazi(330, 128, '2m + 1', KK, 21)]
# m - 2
g += [kapali(520, 34), yazi(632, 66, '2 tanesi', A, 12), yazi(632, 82, 'alındı', A, 12)]
g += [yazi(560, 128, 'm − 2', KK, 21), cz(208, 34, 208, 132, '#a9d6de', 1.4), cz(464, 34, 464, 132, '#a9d6de', 1.4)]
for i, (soz, ifd) in enumerate((('3 fazlası', 'm + 3'), ('2 eksiği', 'm − 2'), ('4 katı', '4m'), ('yarısı', 'm ÷ 2'))):
    x = 8 + i * 164
    g.append(dik(x, 146, 150, 66, '#fff', '#b4dde4', 1.4, 10) + yazi(x + 75, 170, 'm’nin ' + soz, SOLUK, 13.5) + yazi(x + 75, 200, ifd, K, 21))
S1 = svg(660, 216, *g)
B1 = kutu(1, 'Değişken ve Cebirsel İfade',
    'Değişken, bilinmeyen ya da değişebilen bir sayıyı gösteren harftir.<br>Harf, sayı ve işlemlerle yazılan anlatıma cebirsel ifade denir.',
    S1 + not_('Harf nesneyi değil, sayıyı gösterir: m “misket” değil, “misket sayısı”dır. 4m = 4 · m'),
    ornek(1, 'Bir kalem k TL’dir. 6 kalem kaç TL eder?', ['6 tane k: 6 · k'], '6k TL'),
    ornek(2, 'Can y yaşında. Ablası ondan 5 yaş büyük. Ablasının yaşını yaz.', ['Büyük: 5 fazlası'], 'y + 5'),
    dene('Bir s sayısının 7 fazlasını yaz.', 's + 7')
    + dene('p sayfalık kitabın 30 sayfası okundu. Kaç sayfa kaldı?', 'p − 30')
    + dene('Bir n sayısının 3 katının 1 eksiğini yaz.', '3n − 1')
    + hata('“t sayısının 4 eksiği”', '4 − t', 't − 4', '“Eksiği” dediğinde sayıdan çıkarırsın.'))


# ================= 2. Terim, katsayı, sabit terim =================
def s2():
    g = [yazi(330, 20, 'Toplama işaretleri ifadeyi parçalara, yani terimlere ayırır.', SOLUK, 13)]
    for x, m, dolgu, renk in ((70, '4a', KA, K), (260, '3b', KA, K), (450, '7', AA, A)):
        g.append(dik(x, 56, 140, 70, dolgu, renk, 2.4, 12) + yazi(x + 70, 104, m, KK, 38))
    g += [yazi(235, 102, '+', KOYU, 34), yazi(425, 102, '+', KOYU, 34)]
    for x, ad in ((140, '1. terim'), (330, '2. terim'), (520, '3. terim')):
        g.append(yazi(x, 46, ad, K, 14))
    for x, ust, alt in ((140, 'katsayı: 4', 'değişken: a'), (330, 'katsayı: 3', 'değişken: b')):
        g.append(asagi(x, 130, 154) + yazi(x, 176, ust, KK, 17) + yazi(x, 200, alt, SOLUK, 14))
    g.append(asagi(520, 130, 154, A) + yazi(520, 176, 'sabit terim: 7', A, 17) + yazi(520, 200, 'harf yok, değeri değişmez', SOLUK, 12.5))
    g.append(dik(150, 218, 360, 34, '#fff', '#b4dde4', 1.4, 8) + yazi(330, 241, 'a = 1 · a  →  a’nın katsayısı 1’dir', KK, 14.5))
    return ''.join(g)


B2 = kutu(2, 'Terim, Katsayı, Sabit Terim',
    'Toplama ve çıkarma işaretlerinin ayırdığı parçalar terimdir. Harfin çarpıldığı sayı<br>katsayı, yalnız sayıdan oluşan terim sabit terimdir.',
    svg(660, 258, s2()),
    ornek(1, '6x + 2y + 9 ifadesinin katsayılarını ve sabit terimini yaz.', ['Harflerin önündeki sayılar: 6 ve 2'], 'Sabit terim: 9'),
    ornek(2, 'm + 8n + 5 ifadesinde katsayılar toplamı kaçtır?', ['m’nin katsayısı 1: 1 + 8'], '9'),
    dene('7p + 10 ifadesinin sabit terimi kaçtır?', '10')
    + dene('3a + b + 4c ifadesinde kaç terim vardır?', '3')
    + dene('x + 12 ifadesinde x’in katsayısı kaçtır?', '1')
    + hata('5y + 2 ifadesinde sabit terim', '5', '2', '5, y ile çarpılan sayıdır; yani katsayıdır.'))


# ================= 3. Değer yerine koyma =================
def s3():
    g = [yazi(330, 18, 'Sayı makinesi: 4x + 3', KK, 17)]
    g.append(dik(8, 50, 100, 56, '#fff', K, 2.4, 10) + yazi(58, 86, 'x = 5', KK, 20))
    g.append(sag_ok(110, 156, 78))
    g.append(dik(158, 36, 344, 84, ACIKT, KK, 2.6, 16))
    g.append(dik(176, 56, 140, 44, '#fff', K, 1.8, 8) + yazi(246, 84, '4 ile çarp', KK, 15))
    g.append(sag_ok(318, 342, 78))
    g.append(dik(344, 56, 140, 44, '#fff', K, 1.8, 8) + yazi(414, 84, '3 ekle', KK, 15))
    g.append(sag_ok(504, 550, 78))
    g.append(dik(552, 50, 100, 56, AA, A, 2.4, 10) + yazi(602, 86, '23', KK, 22))
    g.append(yazi(58, 126, 'giren', SOLUK, 12.5) + yazi(602, 126, 'çıkan', SOLUK, 12.5))
    g.append(yazi(330, 150, '4 · 5 + 3 = 20 + 3 = 23', K, 18))
    for i, (bas_, a, b, c) in enumerate((('x', '2', '5', '10'), ('4x + 3', '11', '23', '43'))):
        y = 168 + i * 38
        g.append(dik(150, y, 120, 38, KA, K, 1.6) + yazi(210, y + 25, bas_, KK, 17))
        for j, v in enumerate((a, b, c)):
            g.append(dik(270 + j * 80, y, 80, 38, '#fff', K, 1.6) + yazi(310 + j * 80, y + 25, v, KK, 17))
    assert [4 * x + 3 for x in (2, 5, 10)] == [11, 23, 43]
    return ''.join(g)


ACIKT = '#ecf9fb'
B3 = kutu(3, 'Değer Yerine Koyma',
    'Harfin yerine verilen sayıyı yaz; önce çarpma ve bölmeyi, sonra toplama ve çıkarmayı yap.',
    svg(660, 250, s3()) + not_('x değişince ifadenin değeri de değişir.'),
    ornek(1, 'a = 8 için 2a + 9 kaçtır?', ['2 · 8 + 9 = 16 + 9'], '25'),
    ornek(2, 'b = 6 için 30 − 3b kaçtır?', ['30 − 3 · 6 = 30 − 18'], '12'),
    dene('c = 4 için 7c + 1 kaçtır?', '29')
    + dene('m = 3 için 5m − 8 kaçtır?', '7')
    + dene('a = 6 ve b = 2 için 3a + 4b kaçtır?', '26')
    + hata('y = 3 ise 6y kaçtır?', '63', '18', '6y, “6 çarpı y” demektir; rakamlar yan yana yazılmaz.'))


# ================= 4. Denk ifadeler =================
def serit(x, y, n, harf, dolgu=KA, renk=KK, gen=62):
    return ''.join(dik(x + i * gen, y, gen, 36, dolgu, renk, 2, 5) + yazi(x + i * gen + gen / 2, y + 25, harf, KK, 19) for i in range(n))


def s4():
    g = [yazi(8, 20, 'Toplama: aynı boydaki a parçaları uç uca', SOLUK, 13, 'start')]
    g += [serit(8, 46, 1, 'a'), serit(78, 46, 2, 'a', AA, A), serit(210, 46, 1, 'a')]
    g += [yazi(39, 40, 'a', K, 14), yazi(140, 40, '2a', A, 14), yazi(241, 40, 'a', K, 14)]
    g += [yazi(336, 72, '=', KOYU, 28), serit(372, 46, 4, 'a'), yazi(496, 106, '4a', KK, 22), yazi(140, 106, 'a + 2a + a', KK, 20)]
    g += [cz(8, 122, 652, 122, '#a9d6de', 1.4), yazi(8, 144, 'Çıkarma: 5 tane b’den 2 tanesi gidiyor', SOLUK, 13, 'start')]
    g.append(serit(8, 156, 3, 'b') + serit(194, 156, 2, 'b', '#fff', '#8fa9af'))
    for i in range(2):
        g.append(cz(202 + i * 62, 188, 248 + i * 62, 160, '#d02a2a', 2.6))
    g += [yazi(336, 182, '=', KOYU, 28), serit(372, 156, 3, 'b'), yazi(465, 216, '3b', KK, 22), yazi(163, 216, '5b − 2b', KK, 20)]
    g += [cz(8, 232, 652, 232, '#a9d6de', 1.4), yazi(8, 254, 'Farklı harfler birleşmez: a ile b aynı sayı olmayabilir', SOLUK, 13, 'start')]
    g += [serit(8, 266, 2, 'a'), serit(132, 266, 3, 'b', AA, A, 44), yazi(336, 292, '=', KOYU, 28), yazi(372, 291, '2a + 3b  (böyle kalır)', KK, 19, 'start')]
    return ''.join(g)


assert all(a + 2 * a + a == 4 * a and 5 * a - 2 * a == 3 * a for a in range(20))
B4 = kutu(4, 'Denk İfadeler',
    'Aynı değişkenli terimlerde katsayıları topla ya da çıkar; harf aynı kalır.<br>Harfin her değeri için aynı sonucu veren ifadeler denktir.',
    svg(660, 306, s4()) + not_('Dene: a = 5 için a + 2a + a = 5 + 10 + 5 = 20 ve 4a = 20'),
    ornek(1, '3x + 5x − 2x ifadesini sadeleştir.', ['(3 + 5 − 2) tane x'], '6x'),
    ornek(2, '4y + 6 + y + 3 ifadesini sadeleştir.', ['(4y + y) + (6 + 3)'], '5y + 9'),
    dene('9k − 4k ifadesini sadeleştir.', '5k')
    + dene('2m + m + 6m ifadesini sadeleştir.', '9m')
    + dene('8 + 3t + 2 + 4t ifadesini sadeleştir.', '7t + 10')
    + hata('3p + 2 ifadesi', '5p', '3p + 2', 'p’li terim ile sabit terim toplanmaz.'))


# ================= 5. Parantezle çarpma =================
def s5():
    g = [yazi(190, 20, '3 sıra, her sırada k + 1', SOLUK, 13.5)]
    for i in range(3):
        y = 34 + i * 48
        g.append(dik(40, y, 240, 48, KA, KK, 2.2) + yazi(160, y + 32, 'k', KK, 22))
        g.append(dik(280, y, 60, 48, AA, A, 2.2) + yazi(310, y + 32, '1', KK, 20))
    g += [yazi(20, 114, '3', KK, 24), yazi(160, 204, 'k', K, 17), yazi(310, 204, '1', A, 17)]
    g += [cz(40, 184, 280, 184, K, 2), cz(280, 184, 340, 184, A, 2)]
    g.append(sag_ok(362, 410, 106))
    g.append(dik(422, 44, 230, 124, '#fff', '#b4dde4', 1.6, 12))
    g += [yazi(537, 74, 'mavi parçalar: 3k', K, 15.5), yazi(537, 102, 'sarı parçalar: 3', A, 15.5),
          yazi(537, 148, '3(k + 1) = 3k + 3', KK, 19)]
    return ''.join(g)


assert all(3 * (k + 1) == 3 * k + 3 for k in range(30))
B5 = kutu(5, 'Parantezin Önündeki Sayı',
    'Parantezin önündeki doğal sayı, parantez içindeki her terimle ayrı ayrı çarpılır.<br>3(k + 1) yazımı 3 · (k + 1) demektir.',
    svg(660, 212, s5()) + formul('a(b + c) = ab + ac'),
    ornek(1, '5(x + 2) ifadesine denk ifadeyi yaz.', ['5 · x + 5 · 2'], '5x + 10'),
    ornek(2, '4(2y + 3) ifadesine denk ifadeyi yaz.', ['4 · 2y + 4 · 3'], '8y + 12'),
    dene('6(m + 5) ifadesine denk ifadeyi yaz.', '6m + 30')
    + dene('2(7 + n) ifadesine denk ifadeyi yaz.', '14 + 2n')
    + dene('3(4t + 1) + t ifadesini sadeleştir.', '13t + 3')
    + hata('7(a + 2) ifadesi', '7a + 2', '7a + 14', '7 sayısı 2 ile de çarpılır.'))


# ================= 6. Sayı örüntüleri =================
def s6():
    g = [yazi(330, 20, 'Örüntü: 5, 9, 13, 17, …', KK, 19)]
    ys = (60, 106, 152)
    for y, ad, dolgu in zip(ys, ('adım sayısı', 'sayı (terim)', 'nasıl bulunur?'), (KA, '#fff', ACIKT)):
        g.append(dik(8, y, 140, 46, KA, K, 1.6) + yazi(78, y + 29, ad, KK, 14))
        for j in range(5):
            n = j + 1
            x = 148 + j * 101
            m = (str(n), str(4 * n + 1), f'4 · {n} + 1')[ys.index(y)]
            if j == 4:
                m = ('n', '4n + 1', '4 · n + 1')[ys.index(y)]
            g.append(dik(x, y, 101, 46, AA if j == 4 else dolgu, K, 1.6) + yazi(x + 50.5, y + 30, m, KK, 17 if y != 152 else 15))
    for j in range(3):
        x = 198.5 + j * 101
        g.append(f'<path d="M{x + 6} 57Q{x + 50} 30 {x + 95} 57" fill="none" stroke="{A}" stroke-width="2.4"/>' + ok(x + 96, 58, 315, A, 10))
        g.append(yazi(x + 50, 40, '+4', A, 15))
    g.append(yazi(330, 224, 'Fark hep 4 → n’nin katsayısı 4. 1. adım 5 olsun diye 1 eklenir.', K, 14.5))
    assert [4 * n + 1 for n in (1, 2, 3, 4)] == [5, 9, 13, 17]
    return ''.join(g)


B6 = kutu(6, 'Sayı Örüntüleri ve n. Adım',
    'Sayılar hep aynı miktarda artıyorsa bu fark n’nin katsayısıdır.<br>Sonra 1. adımı tutturan sayıyı ekler ya da çıkarırsın.',
    svg(660, 232, s6()) + not_('n, adım sayısını gösterir. Kuralı en az üç adımda dene.'),
    ornek(1, '3, 5, 7, 9, … örüntüsünün n. adımı nedir?', ['Fark 2; 2 · 1 + 1 = 3'], '2n + 1'),
    ornek(2, 'Kuralı 6n + 2 olan örüntünün 20. adımı kaçtır?', ['6 · 20 + 2'], '122'),
    dene('7, 10, 13, 16, … örüntüsünün n. adımını yaz.', '3n + 4')
    + dene('Kuralı 9n − 4 olan örüntünün 8. adımı kaçtır?', '68')
    + dene('4, 9, 14, 19, … örüntüsünün 10. adımı kaçtır?', '49')
    + hata('2, 7, 12, 17, … örüntüsünün n. adımı', 'n + 5', '5n − 3', 'n + 5 yazarsan 1. adım 6 olur; oysa 2’dir.'))


# ================= 7. Şekil örüntüleri ve grafiği =================
def besgenler(x0, y0, n, e=30):
    """yan yana n ev biçimli beşgen (ortak dik çubuklar)."""
    g, say = [], 0
    g.append(cz(x0, y0, x0, y0 - e, A, 4)); say += 1
    for i in range(n):
        x = x0 + i * e
        for p, q in (((x, y0), (x + e, y0)), ((x + e, y0), (x + e, y0 - e)), ((x, y0 - e), (x + e / 2, y0 - e - 20)),
                     ((x + e / 2, y0 - e - 20), (x + e, y0 - e))):
            g.append(cz(*p, *q, K, 4)); say += 1
    assert say == 4 * n + 1
    return ''.join(g)


def s7():
    g = [yazi(170, 16, 'Çubuklarla yan yana beşgenler', SOLUK, 13)]
    for n, y in ((1, 84), (2, 166), (3, 248)):
        g.append(besgenler(20, y, n) + yazi(140, y - 30, f'{n}. adım', SOLUK, 13.5, 'start') + yazi(140, y - 8, f'{4 * n + 1} çubuk', KK, 17, 'start'))
    g.append(yazi(170, 274, 'Sarı çubuk hep 1; her adımda 4 çubuk eklenir.', A, 12.5))
    ox, oy, bx, by = 408, 240, 58, 11
    for v in (5, 9, 13, 17):
        g.append(cz(ox, oy - v * by, ox + 4 * bx + 10, oy - v * by, '#d3eef1', 1.2) + yazi(ox - 8, oy - v * by + 5, str(v), KK, 13, 'end'))
    g.append(cz(ox, oy, ox + 4 * bx + 24, oy, KOYU, 1.8) + ok(ox + 4 * bx + 32, oy, 0))
    g.append(cz(ox, oy, ox, 36, KOYU, 1.8) + ok(ox, 28, 90))
    for n in (1, 2, 3, 4):
        x, y = ox + n * bx, oy - (4 * n + 1) * by
        g.append(cz(x, oy, x, y, '#9fc9d1', 1.2, True) + daire(x, y, 6, K) + yazi(x, oy + 18, str(n), KK, 14))
    g.append(yazi(ox + 8, 26, 'çubuk sayısı', KK, 13, 'start') + yazi(ox + 2 * bx, 274, 'adım sayısı', KK, 13))
    g.append(cz(364, 16, 364, 268, '#a9d6de', 1.4))
    return ''.join(g)


B7 = kutu(7, 'Şekil Örüntüleri ve Grafiği',
    'Neyin sabit kaldığını, her adımda neyin eklendiğini bul. Adımları grafikte nokta<br>olarak gösterirsen sabit artışta noktalar aynı doğru üzerinde dizilir.',
    svg(660, 282, s7()) + formul('n. adımdaki çubuk sayısı: 4n + 1'),
    ornek(1, 'Bu örüntünün 12. adımında kaç çubuk vardır?', ['4 · 12 + 1'], '49'),
    ornek(2, 'Bir örüntünün grafiğinde (1. adım, 4), (2, 6), (3, 8) noktaları var. 5. adım kaçtır?', ['Her adımda 2 artar: 8, 10, 12'], '12'),
    dene('Beşgen örüntüsünün 7. adımında kaç çubuk vardır?', '29')
    + dene('1., 2., 3. adımı 3, 6, 9 olan örüntünün n. adımı nedir?', '3n')
    + dene('Beşgen örüntüsünü sürdür: 25 çubuk kaçıncı adımdadır?', '6. adımda')
    + hata('10. adımdaki çubuk sayısı', '50', '41', 'Komşu beşgenlerin ortak çubuğu iki kez sayılmaz.'))


# ================= 8. Çokgenlerde açı örüntüsü =================
def duzgun(cx, cy, r, n, bas=90):
    return [(cx + r * math.cos(math.radians(bas + 360 * i / n)), cy - r * math.sin(math.radians(bas + 360 * i / n))) for i in range(n)]


def s8():
    g = []
    for i, n in enumerate((4, 5, 6)):
        cx = 92 + i * 168
        p = duzgun(cx, 76, 62, n, 135 if n == 4 else 90)
        g.append(cok(p))
        for j in range(2, n - 1):
            g.append(cz(*p[0], *p[j], A, 2.4, True))
        g.append(daire(*p[0], 5, A))
        g += [yazi(cx, 160, f'{n} kenar', KK, 15), yazi(cx, 181, f'{n - 2} üçgen', A, 15), yazi(cx, 204, f'{n - 2} · 180° = {(n - 2) * 180}°', K, 14.5)]
    g.append(dik(560, 40, 92, 100, AA, A, 1.8, 10) + yazi(606, 68, 'n kenar', KK, 14) + yazi(606, 94, 'n − 2', A, 17) + yazi(606, 118, 'üçgen', A, 14))
    g.append(cz(8, 220, 652, 220, '#a9d6de', 1.4))
    # dış açılar
    p = duzgun(150, 318, 66, 5)
    g.append(cok(p))
    for i in range(5):
        a, b = p[i - 1], p[i]
        u = ((b[0] - a[0]) / math.dist(a, b), (b[1] - a[1]) / math.dist(a, b))
        v = ((p[(i + 1) % 5][0] - b[0]) / math.dist(a, b), (p[(i + 1) % 5][1] - b[1]) / math.dist(a, b))
        q, r = (b[0] + u[0] * 22, b[1] + u[1] * 22), (b[0] + v[0] * 22, b[1] + v[1] * 22)
        g.append(f'<path d="M{b[0]:.1f} {b[1]:.1f}L{q[0]:.1f} {q[1]:.1f}A22 22 0 0 {1 if u[0] * v[1] - u[1] * v[0] > 0 else 0} {r[0]:.1f} {r[1]:.1f}Z" fill="{AA}" stroke="{A}" stroke-width="1.4"/>')
        g.append(cz(*b, b[0] + u[0] * 36, b[1] + u[1] * 36, A, 1.8, True))
    g += [yazi(300, 262, 'Dış açı: bir kenarın uzantısı ile', KK, 14.5, 'start'), yazi(300, 284, 'sonraki kenar arasındaki açı (sarı).', KK, 14.5, 'start'),
          yazi(300, 316, 'Çevreyi bir tur dönersin: toplam 360°.', A, 14.5, 'start'),
          yazi(300, 350, 'Düzgün beşgen: 360° ÷ 5 = 72°', K, 17, 'start'),
          yazi(300, 376, 'Düzgün: bütün kenarlar ve açılar eşit', SOLUK, 12.5, 'start')]
    return ''.join(g)


B8 = kutu(8, 'Çokgenlerde Açı Örüntüsü',
    'n kenarlı çokgenin iç açıları toplamı (n − 2) · 180°’dir.<br>Düzgün çokgende bir dış açı 360° ÷ n olur.',
    svg(660, 398, s8()),
    ornek(1, '8 kenarlı bir çokgenin iç açıları toplamı kaç derecedir?', ['(8 − 2) · 180°'], '1080°'),
    ornek(2, 'Düzgün altıgenin bir dış açısı kaç derecedir?', ['360° ÷ 6'], '60°'),
    dene('10 kenarlı çokgenin iç açıları toplamı kaçtır?', '1440°')
    + dene('Düzgün 12 kenarlı çokgenin bir dış açısı kaçtır?', '30°')
    + dene('9 kenarlı çokgenin iç açıları toplamı kaçtır?', '1260°')
    + hata('5 kenarlının iç açıları toplamı', '5 · 180°', '3 · 180°', 'Beşgende 5 değil, 3 üçgen oluşur.'))


# ================= 9. Algoritmalar =================
def kt(x, y, w, m, dolgu=KA, rx=8, boy=14.5):
    return dik(x, y, w, 36, dolgu, KK, 1.8, rx) + yazi(x + w / 2, y + 23, m, KK, boy)


def s9():
    g = [yazi(130, 16, 'Akış şeması', SOLUK, 13)]
    for i, (m, dolgu, rx) in enumerate((('Başla', '#fff', 18), ('x sayısını al', KA, 4), ('5 ile çarp', KA, 4), ('2 ekle', KA, 4), ('Sonucu yaz', '#fff', 18))):
        y = 28 + i * 58
        g.append(kt(40, y, 180, m, dolgu, rx))
        if i:
            g.append(asagi(130, y - 22, y))
    g.append(yazi(450, 16, 'x = 4 ile adım adım', SOLUK, 13))
    for y, m, v in ((86, 'x', '4'), (144, '5x', '20'), (202, '5x + 2', '22')):
        g.append(cz(224, y + 18, 300, y + 18, '#9fc9d1', 1.6, True))
        g.append(dik(300, y, 150, 36, '#fff', K, 1.6, 6) + yazi(375, y + 24, m, KK, 18) + dik(456, y, 130, 36, AA, A, 1.6, 6) + yazi(521, y + 24, v, KK, 18))
    g += [yazi(375, 70, 'ifade', K, 14), yazi(521, 70, 'değer', A, 14), yazi(443, 276, 'Algoritmanın çıktısı: 5x + 2', KK, 18)]
    return ''.join(g)


B9 = kutu(9, 'Cebirsel İfadeli Algoritmalar',
    'Algoritma, sırayla yapılan adımlardır. Her adımı ifadeye ekleyerek çıktıyı yazarsın.',
    svg(660, 300, s9()) + not_('Hata ararken her adımı sırayla yeniden hesapla.'),
    ornek(1, '“x’i al, 6 ekle, sonucu 3 ile çarp.” Çıktıyı yaz.', ['3(x + 6) = 3 · x + 3 · 6'], '3x + 18'),
    ornek(2, 'n = 5 için 3n + 4: 1. adım 3 · 5 = 15, 2. adım 15 + 4 = 20. Hata nerede?', ['15 + 4 = 19 olmalı.'], '2. adımda'),
    dene('“x’i al, 2 ile çarp, 7 ekle.” x = 9 için çıktı kaçtır?', '25')
    + dene('“x’i al, 4 ekle, sonucu 5 ile çarp.” Çıktıyı yaz.', '5x + 20')
    + dene('a = 4 için 2a + 5: 1. adım 2 · 4 = 6, 2. adım 6 + 5 = 11. Hata kaçıncı adımda?', '1. adımda')
    + hata('“x’e 3 ekle, sonra 4 ile çarp.”', 'x + 3 · 4', '4(x + 3)', 'Önce toplama yapılacaksa parantez gerekir.'))

yaz(D, PID, 'Cebirsel İfadeler ve Örüntüler',
    '<span style="font-size:18px;white-space:nowrap">Cebirsel İfadeler ve Örüntüler – Konu Özeti</span>',
    ['Değişken', 'Terim ve katsayı', 'Denk ifadeler', 'Örüntüler', 'Çokgen açıları', 'Algoritmalar'],
    '', 'CEBİRSEL İFADELER VE ÖRÜNTÜLER', [[B1], [B2], [B3], [B4], [B5], [B6], [B7], [B8], [B9]],
    sinav='LGS', ders='6. Sınıf Matematik', tema='lgs')
