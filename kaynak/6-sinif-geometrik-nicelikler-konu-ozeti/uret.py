"""6. Sınıf Alan ve Çemberin Uzunluğu konu özeti (9 kutu, 9 sayfa). Kullanım: python3 uret.py  ->  konu-ozeti.html"""
import os, sys, math
from fractions import Fraction as Q
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.dont_write_bytecode = True
from ayt_ozet import *

PID = '6-sinif-geometrik-nicelikler-konu-ozeti'
K, KK, KA, A, AA, KOYU, SOLUK = '#007A91', '#00525F', '#c9ecf1', '#a86400', '#ffe6a8', '#222', '#5f7378'
BOS = '\u00a0'


def hata(durum, yanlis, dogru, neden):
    SAYAC[0] = 0
    return (f'<div class="hata"><b class="et">Sık hata</b><div class="d">{durum}<br><span style="font-size:12px;color:#6b4a00">{neden}</span></div>'
            f'<div class="s">{YOK} {yanlis}</div><div class="s">{VAR} {dogru}</div></div>')


SAYAC = [0]


def dene(soru, cevap):
    SAYAC[0] += 1
    return (f'<div style="display:flex;align-items:center;gap:10px;padding:3px 12px;border-top:1px solid var(--kenar);font-size:13.5px">'
            f'<b style="color:{K};flex:none">Sen dene {SAYAC[0]}</b><span style="flex:1">{soru}</span>'
            f'<span style="display:inline-block;transform:rotate(180deg);font-size:11px;color:{SOLUK}">Cevap: {cevap}</span></div>'
            f'<div style="flex:1;min-height:52px;display:flex;flex-direction:column;margin:0 12px 8px;border:1px dashed #9fc9d1;border-radius:10px;'
            f'background:#fff radial-gradient(#b4d3d9 1px,transparent 1.2px) 0 0/18px 18px"><span style="align-self:flex-start;background:#fff;padding:1px 8px;border-radius:10px;font-size:11.5px;color:{SOLUK}">İşlem alanın</span></div>')


def not_(m):
    return f'<div class="kural" style="font-size:13px">{m}</div>'


def ff(*x):
    return formul(*[f'<span>{i}</span>' for i in x])


# ---------- SVG ----------
def svg(w, h, *g):
    assert w <= 660
    return f'<svg class="graf" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{"".join(g)}</svg>'


def yazi(x, y, m, renk=KK, boy=15, hiza='middle'):
    return (f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{hiza}" font-family="DejaVu Sans" font-size="{boy}" '
            f'font-weight="700" fill="{renk}">{m}</text>')


def cz(a, b, c, d, renk=KOYU, kal=2.2, kesik=False):
    ek = ' stroke-dasharray="6 5"' if kesik else ''
    return f'<line x1="{a:.1f}" y1="{b:.1f}" x2="{c:.1f}" y2="{d:.1f}" stroke="{renk}" stroke-width="{kal}" stroke-linecap="round"{ek}/>'


def cok(ps, dolgu=KA, renk=KK, kal=2.2, kesik=False):
    ek = ' stroke-dasharray="6 5"' if kesik else ''
    return (f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in ps)}" fill="{dolgu}" stroke="{renk}" '
            f'stroke-width="{kal}" stroke-linejoin="round"{ek}/>')


def kare(x, y, w, h, dolgu='#fff', renk=KK, kal=1.4, rx=0):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{dolgu}" stroke="{renk}" stroke-width="{kal}"/>'


def daire(x, y, r, dolgu='none', renk=KK, kal=2.4):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{dolgu}" stroke="{renk}" stroke-width="{kal}"/>'


def yon(cx, cy, r, a):
    return cx + r * math.cos(math.radians(a)), cy - r * math.sin(math.radians(a))


def yay(cx, cy, r, a1, a2, renk=A, kal=6, dolgu='none'):
    p, q = yon(cx, cy, r, a1), yon(cx, cy, r, a2)
    return (f'<path d="M{p[0]:.1f} {p[1]:.1f}A{r} {r} 0 {1 if a2 - a1 > 180 else 0} 0 {q[0]:.1f} {q[1]:.1f}" fill="{dolgu}" '
            f'stroke="{renk}" stroke-width="{kal}" stroke-linecap="round"/>')


def dikim(x, y, sx=1, sy=-1, b=11):
    """(x,y) köşesinde dik açı işareti."""
    return f'<path d="M{x + sx * b:.1f} {y}v{sy * b}h{-sx * b}" fill="none" stroke="{KOYU}" stroke-width="1.6"/>'


def ok(x, y, a, renk=A, b=11):
    p, q = yon(x, y, b, a + 155), yon(x, y, b, a - 155)
    return f'<path d="M{x:.1f} {y:.1f}L{p[0]:.1f} {p[1]:.1f}L{q[0]:.1f} {q[1]:.1f}Z" fill="{renk}"/>'


# ================= 1. Alan birimleri =================
def b1():
    g = []
    x, y, u = 56, 34, 17
    for i in range(10):
        for j in range(10):
            g.append(kare(x + i * u, y + j * u, u, u, AA if (i, j) == (0, 0) else ('#ecf9fb' if j else KA), '#6fa9b3', .8))
    g.append(kare(x, y, 10 * u, 10 * u, 'none', KK, 2.6))
    g.append(yazi(x + 5 * u, 24, '1 dm = 10 cm', KK, 15))
    g.append(yazi(x + 5 * u, y + 10 * u + 22, '10 sıra × 10 kare = 100 cm²', K, 14))
    g.append(yazi(x - 6, y + 13, '1 cm²', A, 11.5, 'end'))
    # birim merdiveni
    bx, by = 262, 20
    for i, (ad, renk) in enumerate((('km²', KA), ('hm²', '#f1f1f1'), ('dam²', '#f1f1f1'), ('m²', KA), ('dm²', KA), ('cm²', KA), ('mm²', KA))):
        px, py = bx + i * 54, by + i * 24
        g.append(kare(px, py, 52, 30, renk, KK, 1.6, 5) + yazi(px + 26, py + 20, ad, KK if renk == KA else SOLUK, 14))
    g.append(yazi(472, 40, 'Aşağı inerken her basamakta × 100', A, 13.5))
    g.append(yazi(472, 58, 'yukarı çıkarken ÷ 100', A, 13.5))
    g.append(yazi(350, 205, 'hm² ve dam²’yi tanıman yeter:', SOLUK, 12.5) + yazi(350, 223, 'bunlar ara basamaklardır.', SOLUK, 12.5))
    return svg(650, 232, *g)


assert 4 * 100 == 400 and Q(2_500_000, 1_000_000) == Q('2.5') and 7 * 100 == 700 and 3 * 1000 ** 2 == 3_000_000 and 900 // 100 == 9 and 100 ** 2 == 10_000
B1 = kutu(1, 'Alan Ölçme Birimleri', 'Komşu iki alan birimi arasında 100 kat vardır: kenar 10 kat büyür, alan 10 × 10 kat büyür.',
          '<style>.baslik-kutusu h1{font-size:19px;line-height:25px}</style>' + b1() + ff(f'1 m² = 100 dm²', f'1 km² = 1{BOS}000{BOS}000 m²')
          + not_('1 km = 1000 m olduğu için 1 km² = 1000 × 1000 m². 1 cm² ise 100 mm²’dir.'),
          ornek(1, '4 m² kaç dm²’dir?', ['4 × 100'], '400 dm²'),
          ornek(2, f'2{BOS}500{BOS}000 m² kaç km²’dir?', [f'2{BOS}500{BOS}000 ÷ 1{BOS}000{BOS}000'], '2,5 km²'),
          dene('7 cm² kaç mm²’dir?', '700 mm²')
          + dene('3 km² kaç m²’dir?', f'3{BOS}000{BOS}000 m²')
          + dene('900 dm² kaç m²’dir?', '9 m²')
          + hata('1 m² kaç cm²’dir?', '100', f'10{BOS}000', '1 m = 100 cm’dir; alanda iki kenar da çevrilir: 100 × 100.'))


# ================= 2. Yükseklik =================
def b2():
    g = []
    # dar açılı
    g.append(cok([(20, 170), (190, 170), (80, 45)]))
    g.append(cz(80, 45, 80, 170, A, 3) + dikim(80, 170) + yazi(92, 115, 'h', A, 20, 'start') + yazi(105, 192, 'taban', KK, 14))
    g.append(yazi(105, 22, 'h içeride', KK, 15))
    # dik
    g.append(cok([(235, 170), (375, 170), (235, 45)]))
    g.append(cz(235, 45, 235, 170, A, 3.4) + dikim(235, 170) + yazi(225, 115, 'h', A, 20, 'end') + yazi(305, 192, 'taban', KK, 14))
    g.append(yazi(305, 22, 'h bir kenar', KK, 15))
    # geniş açılı
    g.append(cok([(470, 170), (570, 170), (630, 45)]))
    g.append(cz(570, 170, 630, 170, KK, 1.8, True) + cz(630, 45, 630, 170, A, 3) + dikim(630, 170, -1) + yazi(622, 135, 'h', A, 20, 'end')
             + yazi(520, 192, 'taban', KK, 14))
    g.append(yazi(545, 22, 'h dışarıda', KK, 15))
    # paralelkenar
    g.append(cok([(150, 340), (400, 340), (470, 232), (220, 232)], '#ecf9fb'))
    for px in (220, 330):
        g.append(cz(px, 232, px, 340, A, 3) + dikim(px, 340) + yazi(px + 10, 292, 'h', A, 20, 'start'))
    g.append(yazi(285, 362, 'taban', KK, 14))
    g.append(yazi(486, 278, 'İki kenar arasındaki', KK, 13.5, 'start') + yazi(486, 298, 'dik uzaklık her', KK, 13.5, 'start')
             + yazi(486, 318, 'yerde aynıdır.', KK, 13.5, 'start'))
    return svg(650, 370, *g)


B2 = kutu(2, 'Yükseklik', 'Yükseklik (h), tabana ya da tabanın uzantısına dik inen doğru parçasıdır; hep bir tabana aittir.',
          b2() + not_('Üçgende her kenar taban olabilir. Taban değişirse yükseklik de değişir.'),
          ornek(1, 'Dik üçgende dik kenarlar 12 cm ve 5 cm’dir. Taban 12 cm’lik kenarsa yükseklik kaç cm’dir?', ['Öteki dik kenar tabana diktir.'], '5 cm'),
          ornek(2, 'Bir üçgende kaç farklı taban seçip yükseklik çizebilirsin?', ['3 kenar, her birine 1 yükseklik'], '3'),
          dene('Yükseklik tabanla kaç derecelik açı yapar?', '90°')
          + dene('Dikdörtgende taban 9 cm, yandaki kenar 4 cm. Bu tabana ait yükseklik?', '4 cm')
          + dene('Geniş açının kolu olan bir kenar tabansa yükseklik üçgenin içinde mi, dışında mı?', 'dışında')
          + hata('Paralelkenarda eğik kenar yükseklik midir?', 'Evet', 'Hayır', 'Eğik kenar tabana dik değildir; yükseklik 90° ile iner.'))


# ================= 3. Paralelkenarın alanı: kes–kaydır =================
def b3():
    g = []
    u = 26
    y0, y1 = 40, 40 + 5 * u

    def izg(x0):
        return (''.join(cz(x0 + i * u, y0, x0 + i * u, y1, '#d5eaee', 1) for i in range(11))
                + ''.join(cz(x0, y0 + j * u, x0 + 10 * u, y0 + j * u, '#d5eaee', 1) for j in range(6)))

    x = 20
    g.append(izg(x))
    g.append(cok([(x, y1), (x + 3 * u, y0), (x + 3 * u, y1)], AA, A))
    g.append(cok([(x + 3 * u, y1), (x + 3 * u, y0), (x + 10 * u, y0), (x + 7 * u, y1)]))
    g.append(cz(x + 3 * u, y0, x + 3 * u, y1, '#c0392b', 2.6, True) + yazi(x + 3 * u, 26, '✂ kes', '#c0392b', 14))
    g.append(yazi(x + 3.5 * u, y1 + 24, 'taban: 7 br', KK, 14))
    g.append(yazi(298, 92, 'kaydır', A, 14) + cz(276, 108, 318, 108, A, 3) + ok(324, 108, 0))
    x = 360
    g.append(izg(x))
    g.append(cok([(x + 3 * u, y1), (x + 3 * u, y0), (x + 10 * u, y0), (x + 10 * u, y1)]))
    g.append(cok([(x + 7 * u, y1), (x + 10 * u, y0), (x + 10 * u, y1)], AA, A))
    g.append(dikim(x + 3 * u, y1))
    g.append(yazi(x + 6.5 * u, y1 + 24, 'taban: 7 br', KK, 14) + yazi(x + 3 * u - 8, y0 + 2.5 * u + 5, 'h = 5 br', A, 14, 'end'))
    return svg(640, 200, *g)


assert 7 * 5 == 35 and 9 * 4 == 36 and 35 // 7 == 5 and 11 * 6 == 66 and 100 * 30 == 3000 and 54 // 9 == 6 and 8 * 5 == 40
B3 = kutu(3, 'Paralelkenarın Alanı', 'Bir uçtaki üçgeni kesip öbür uca kaydırınca paralelkenar, aynı taban ve yükseklikli dikdörtgen olur.',
          b3() + ff('Alan = taban × yükseklik', 'A = a × h') + not_('Hiçbir parça atılmadı: alan değişmedi. Buradaki alan 7 × 5 = 35 birim karedir.'),
          ornek(1, 'Tabanı 9 cm, bu tabana ait yüksekliği 4 cm olan paralelkenarın alanı kaç cm²’dir?', ['9 × 4'], '36 cm²'),
          ornek(2, 'Alanı 35 m², tabanı 7 m olan paralelkenarın bu tabana ait yüksekliği kaç metredir?', ['35 ÷ 7'], '5 m'),
          dene('Taban 11 cm, yükseklik 6 cm. Alan kaç cm²’dir?', '66 cm²')
          + dene('Taban 1 m, yükseklik 30 cm. Alan kaç cm²’dir?', f'3000 cm²')
          + dene('Alan 54 cm², yükseklik 9 cm. Taban kaç cm’dir?', '6 cm')
          + hata('Taban 8 cm, eğik kenar 6 cm, yükseklik 5 cm. Alan?', '48 cm²', '40 cm²', 'Tabanla eğik kenar değil, tabanla ona ait yükseklik çarpılır.'))


# ================= 4. Üçgenin alanı =================
def b4():
    g = []
    A_, B_, C_ = (20, 190), (220, 190), (80, 50)
    g.append(cok([A_, B_, C_]))
    g.append(cz(80, 50, 80, 190, A, 2.6, True) + dikim(80, 190) + yazi(90, 135, 'h', A, 19, 'start') + yazi(120, 214, 'taban a', KK, 14))
    g.append(yazi(120, 28, 'Üçgen', KK, 16))
    g.append(yazi(272, 100, 'bir eşini', A, 14) + yazi(272, 118, 'çevirip ekle', A, 14) + cz(246, 134, 290, 134, A, 3) + ok(296, 134, 0))
    A2, B2_, C2 = (330, 190), (530, 190), (390, 50)
    D2 = (B2_[0] + C2[0] - A2[0], 50)
    g.append(cok([A2, B2_, C2]))
    g.append(cok([B2_, D2, C2], AA, A))
    g.append(cz(390, 50, 390, 190, A, 2.6, True) + dikim(390, 190) + yazi(400, 135, 'h', A, 19, 'start') + yazi(430, 214, 'taban a', KK, 14))
    g.append(yazi(460, 28, 'Paralelkenar: a × h', KK, 16))
    return svg(620, 222, *g)


assert Q(10 * 7, 2) == 35 and Q(30 * 20, 2) == 300 and Q(12 * 8, 2) == 48 and Q(6 * 9, 2) == 27 and Q(20 * 2, 8) == 5 and Q(6 * 4, 2) == 12
B4 = kutu(4, 'Üçgenin Alanı', 'İki eş üçgen bir paralelkenar oluşturur; bir üçgenin alanı bu paralelkenarın yarısıdır.',
          b4() + ff('Alan = (taban × yükseklik) ÷ 2', 'A = (a × h) ÷ 2') + not_('Dik üçgende dik kenarlardan biri taban, öteki yüksekliktir.'),
          ornek(1, 'Tabanı 10 cm, yüksekliği 7 cm olan üçgenin alanı kaç cm²’dir?', ['10 × 7 = 70', '70 ÷ 2'], '35 cm²'),
          ornek(2, 'Üçgen biçimindeki köşe rafının tabanı 30 cm, yüksekliği 20 cm’dir. Alanı?', ['30 × 20 = 600', '600 ÷ 2'], '300 cm²'),
          dene('Taban 12 cm, yükseklik 8 cm. Üçgenin alanı?', '48 cm²')
          + dene('Dik kenarları 6 m ve 9 m olan dik üçgenin alanı?', '27 m²')
          + dene('Alanı 20 cm², tabanı 8 cm olan üçgenin yüksekliği?', '5 cm')
          + hata('Taban 6 cm, yükseklik 4 cm. Üçgenin alanı?', '24 cm²', '12 cm²', '6 × 4 paralelkenarın alanıdır; üçgen onun yarısıdır.'))


# ================= 5. Birleşik şekil: tekne =================
def b5():
    g = []
    u = 30
    x, y = 110, 190
    g.append(cok([(x, y), (x + 10 * u, y), (x + 12 * u, y + 3 * u), (x + 2 * u, y + 3 * u)], KA))
    g.append(cok([(x + 3 * u, y), (x + 9 * u, y), (x + 3 * u, y - 5 * u)], AA, A))
    g.append(dikim(x + 3 * u, y))
    g.append(yazi(x + 6 * u, y - 8, '6 m', A, 15) + yazi(x + 3 * u - 8, y - 2.5 * u, '5 m', A, 15, 'end'))
    g.append(cz(x + 2 * u, y, x + 2 * u, y + 3 * u, KK, 2, True) + dikim(x + 2 * u, y + 3 * u) + yazi(x + 2 * u + 8, y + 1.7 * u, '3 m', KK, 15, 'start'))
    g.append(yazi(x + 7 * u, y + 3 * u + 22, '10 m', KK, 15))
    g.append(yazi(x + 4.5 * u, y - 1.2 * u, '2', A, 22) + yazi(x + 7 * u, y + 1.8 * u, '1', KK, 22))
    g.append(yazi(540, 80, '1: paralelkenar', KK, 14.5) + yazi(540, 102, '10 × 3 = 30 m²', KK, 14.5)
             + yazi(540, 136, '2: üçgen', A, 14.5) + yazi(540, 158, '(6 × 5) ÷ 2 = 15 m²', A, 14.5))
    return svg(650, 308, *g)


assert 10 * 3 + Q(6 * 5, 2) == 45 and 8 * 3 + 3 * 4 == 36 and 10 * 10 - Q(10 * 4, 2) == 80 and 30 + 12 == 42 and 2 * Q(5 * 4, 2) == 20 and 7 * 6 - Q(4 * 5, 2) == 32 and 24 + Q(6 * 4, 2) == 36
B5 = kutu(5, 'Alan Problemleri: Birleşik Şekil', 'Şekli bildiğin parçalara ayır; alanları topla ya da büyük alandan boş yeri çıkar.',
          b5() + ff('Toplam alan = 30 + 15 = 45 m²'),
          ornek(1, 'L biçimindeki zemin 8 m × 3 m ve 3 m × 4 m’lik iki dikdörtgene ayrılıyor. Alanı?', ['8 × 3 + 3 × 4'], '36 m²'),
          ornek(2, '10 cm kenarlı kare kâğıttan tabanı 10 cm, yüksekliği 4 cm olan üçgen kesiliyor. Kalan alan?', ['100 − (10 × 4) ÷ 2'], '80 cm²'),
          dene('30 cm²’lik paralelkenara 12 cm²’lik üçgen ekleniyor. Toplam alan?', '42 cm²')
          + dene('Tabanı 5 cm, yüksekliği 4 cm olan iki eş üçgenin alanları toplamı?', '20 cm²')
          + dene('7 m × 6 m’lik dikdörtgenden dik kenarları 4 m ve 5 m olan dik üçgen ayrılıyor. Kalan?', '32 m²')
          + hata('24 cm²’lik paralelkenar + tabanı 6, yüksekliği 4 cm olan üçgen?', '48 cm²', '36 cm²', 'Üçgen parçada ÷ 2 unutulmaz: (6 × 4) ÷ 2 = 12.'))


# ================= 6. Pi =================
def b6():
    g = []
    d = 120
    g.append(daire(90, 90, d / 2, '#ecf9fb', KK, 4) + cz(30, 90, 150, 90, A, 3) + yazi(90, 80, 'çap', A, 15))
    g.append(yazi(90, 172, 'çevreyi aç, düzle', KK, 13.5))
    x, y = 190, 70
    for i in range(3):
        g.append(cz(x + i * d, y, x + (i + 1) * d, y, KK if i % 2 == 0 else K, 9))
        g.append(yazi(x + i * d + d / 2, y - 16, f'{i + 1}. çap', A, 14))
    ek = d * (math.pi - 3)
    g.append(cz(x + 3 * d, y, x + 3 * d + ek, y, '#c0392b', 9) + yazi(x + 3 * d + ek / 2 + 12, y - 16, '+ biraz', '#c0392b', 13))
    for i in range(4):
        g.append(cz(x + i * d, y - 10, x + i * d, y + 10, KOYU, 1.8))
    g.append(cz(x, y + 26, x + math.pi * d, y + 26, KK, 1.6) + cz(x, y + 20, x, y + 32, KK, 1.6) + cz(x + math.pi * d, y + 20, x + math.pi * d, y + 32, KK, 1.6))
    g.append(yazi(x + math.pi * d / 2, y + 50, 'çevre ≈ 3,14 tane çap', KK, 15))
    return svg(650, 184, *g)


def tablo():
    s = [('Madenî para', '2 cm', '6,28 cm'), ('Tabak', '20 cm', '62,8 cm'), ('Tepsi', '40 cm', '125,6 cm')]
    for _, d, c in s:
        assert Q(c.split()[0].replace(',', '.')) / Q(d.split()[0]) == Q('3.14')
    return ('<table class="tb"><tr><th>Nesne</th><th>Çap</th><th>Çevre</th><th>Çevre ÷ çap</th></tr>'
            + ''.join(f'<tr><td>{a}</td><td>{b}</td><td>{c}</td><td><b>3,14</b></td></tr>' for a, b, c in s) + '</table>')


assert Q('31.4') / 10 == Q('3.14') and Q('15.7') / 5 == Q('3.14') and 100 * 3 == 300
B6 = kutu(6, 'Pi Sayısı (π)', 'Her çemberde çevre ÷ çap aynı sayıdır; bu sayıya pi denir ve π ile gösterilir.',
          b6() + tablo() + not_('π’nin ondalık kısmı bitmez. Sorularda 3; 3,14 ya da 22/7 alınır: hangisi verildiyse onu kullan.'),
          ornek(1, 'Çapı 10 cm olan bir kapağın çevresi 31,4 cm ölçülüyor. Çevre ÷ çap kaçtır?', ['31,4 ÷ 10'], '3,14'),
          ornek(2, 'Çapı 7 cm olan çemberin çevresi 22 cm’ye yakındır. Çevre ÷ çap yaklaşık kaçtır?', ['22 ÷ 7'], '22/7'),
          dene('Çevresi 15,7 cm, çapı 5 cm. Çevre ÷ çap kaçtır?', '3,14')
          + dene('Çapı 100 cm olan çemberin çevresi yaklaşık kaç cm’dir? (π = 3)', '300 cm')
          + dene('Çap 2 katına çıkarsa çevre kaç katına çıkar?', '2 katına')
          + hata('Büyük çemberde π daha mı büyüktür?', 'Evet', 'Hayır', 'Çevre de çap da aynı oranda büyür; bölüm değişmez.'))


# ================= 7. Çemberin uzunluğu =================
def b7():
    g = []
    for cx, yaricap in ((120, False), (390, True)):
        g.append(daire(cx, 110, 85, '#ecf9fb', KK, 4) + daire(cx, 110, 3.5, KOYU, KOYU))
        if yaricap:
            g.append(cz(cx, 110, cx + 85, 110, A, 3.4) + yazi(cx + 42, 100, 'r', A, 20) + yazi(cx, 222, 'yarıçap r: Ç = 2 × π × r', KK, 15))
        else:
            g.append(cz(cx - 85, 110, cx + 85, 110, A, 3.4) + yazi(cx, 100, 'çap', A, 17) + yazi(cx, 222, 'çap: Ç = π × çap', KK, 15))
    g.append(yazi(570, 100, 'çap =', KK, 16) + yazi(570, 124, '2 × r', KK, 16))
    return svg(650, 232, *g)


assert 2 * Q('3.14') * 5 == Q('31.4') and Q(22, 7) * 14 == 44 and 3 * 9 == 27 and 2 * Q('3.14') * 10 == Q('62.8') and Q(48, 3) == 16 and 2 * 3 * 6 == 36
B7 = kutu(7, 'Çemberin Uzunluğu', 'Çevre, çapın π katıdır; çap da yarıçapın 2 katıdır.',
          b7() + ff('Ç = π × çap', 'Ç = 2 × π × r') + not_('Çevre verilirse çapı bulmak için çevreyi π’ye bölersin.'),
          ornek(1, 'Yarıçapı 5 cm olan çemberin uzunluğu kaç cm’dir? (π = 3,14)', ['2 × 3,14 × 5'], '31,4 cm'),
          ornek(2, 'Çapı 14 cm olan bardak altlığının kenarına bir sıra kurdele yapıştırılıyor. Kaç cm gerekir? (π = 22/7)', ['22/7 × 14'], '44 cm'),
          dene('Çapı 9 m olan çemberin uzunluğu? (π = 3)', '27 m')
          + dene('Yarıçapı 10 cm olan çemberin uzunluğu? (π = 3,14)', '62,8 cm')
          + dene('Uzunluğu 48 cm olan çemberin çapı kaç cm’dir? (π = 3)', '16 cm')
          + hata('Yarıçapı 6 cm olan çemberin uzunluğu? (π = 3)', '18 cm', '36 cm', 'π, çapla çarpılır; çap 2 × 6 = 12 cm’dir.'))


# ================= 8. Merkez açı ve yay =================
def b8():
    g = []
    for i, a in enumerate((180, 90, 120, 60)):
        cx, cy, r = 82 + i * 162, 92, 62
        pay = Q(a, 360)
        g.append(daire(cx, cy, r, '#fff', '#a9d6de', 3))
        p, q = yon(cx, cy, r, 0), yon(cx, cy, r, a)
        g.append(f'<path d="M{cx} {cy}L{p[0]:.1f} {p[1]:.1f}A{r} {r} 0 0 0 {q[0]:.1f} {q[1]:.1f}Z" fill="{KA}"/>')
        g.append(cz(cx, cy, *p, KK, 2) + cz(cx, cy, *q, KK, 2) + yay(cx, cy, r, 0, a) + daire(cx, cy, 3.5, KOYU, KOYU))
        x, y = yon(cx, cy, 30, a / 2)
        g.append(yazi(x, y + (0 if a < 180 else -2), f'{a}°', KK, 15))
        ek = {2: 'si', 4: 'ü', 3: 'ü', 6: 'sı'}[pay.denominator]
        g.append(yazi(cx, 182, f'{a} ÷ 360', SOLUK, 13) + yazi(cx, 202, 'yay = çemberin', A, 13.5) + yazi(cx, 222, f'{pay.numerator}/{pay.denominator}’{ek}', A, 16))
    return svg(650, 230, *g)


assert [Q(a, 360) for a in (180, 90, 120, 60)] == [Q(1, 2), Q(1, 4), Q(1, 3), Q(1, 6)]
assert Q(30, 360) == Q(1, 12) and 360 // 5 == 72 and Q(45, 360) == Q(1, 8) and Q(40, 360) == Q(1, 9) and Q(2, 3) * 360 == 240
B8 = kutu(8, 'Merkez Açı ve Yay', 'Köşesi merkezde olan açı merkez açıdır. Gördüğü yay, çemberin “açı ÷ 360” kadarıdır.',
          b8() + not_('Yay, çemberin iki nokta arasındaki parçasıdır (turuncu). Bütün çemberin merkez açısı 360°’dir.')
          + ff('yayın payı = merkez açı ÷ 360'),
          ornek(1, '30°’lik merkez açının gördüğü yay, çemberin kaçta kaçıdır?', ['30 ÷ 360'], '1/12'),
          ornek(2, 'Yuvarlak pidenin kenarı 5 eş yaya bölünüyor. Her yayı gören merkez açı kaç derecedir?', ['360 ÷ 5'], '72°'),
          dene('45°’lik merkez açının yayı çemberin kaçta kaçıdır?', '1/8')
          + dene('40°’lik merkez açının yayı çemberin kaçta kaçıdır?', '1/9')
          + dene('Çemberin 2/3’ü kadar yayı gören merkez açı kaç derecedir?', '240°')
          + hata('Küçük ve büyük iki çemberde 60°’lik yayların uzunlukları?', 'Eşittir', 'Farklıdır', 'İkisi de kendi çemberinin 1/6’sıdır; büyük çemberin yayı daha uzundur.'))


# ================= 9. Yay uzunluğu =================
def b9():
    g = []
    cx, cy, r = 130, 120, 95
    g.append(daire(cx, cy, r, '#fff', '#a9d6de', 4))
    g.append(cz(cx, cy, *yon(cx, cy, r, 0), KK) + cz(cx, cy, *yon(cx, cy, r, 120), KK) + yay(cx, cy, r, 0, 120, A, 8) + daire(cx, cy, 4, KOYU, KOYU))
    g.append(yazi(cx + 14, cy - 18, '120°', KK, 16) + yazi(cx + 47, cy + 20, '6 cm', KK, 15))
    g.append(yazi(*yon(cx, cy, r + 20, 62), '?', A, 22))
    for i, (bas, islem) in enumerate((('1. Bütün çember', '2 × 3 × 6 = 36 cm'), ('2. Yayın payı', '120 ÷ 360 = 1/3'), ('3. Yayın uzunluğu', '36 ÷ 3 = 12 cm'))):
        y = 30 + i * 68
        g.append(kare(300, y, 320, 54, '#ecf9fb', '#b4dde4', 1.4, 8) + yazi(316, y + 22, bas, SOLUK, 13, 'start') + yazi(316, y + 43, islem, KK, 17, 'start'))
    g.append(yazi(cx, 242, 'π = 3 alındı', SOLUK, 13))
    return svg(640, 250, *g)


assert 2 * 3 * 6 * Q(120, 360) == 12 and 2 * Q('3.14') * 10 * Q(90, 360) == Q('15.7') and 3 * 4 * Q(1, 2) == 6
assert 2 * 3 * 12 * Q(60, 360) == 12 and Q(22, 7) * 14 / 2 == 22 and 2 * 3 * 2 * Q(45, 360) == Q('1.5') and 3 * 10 / 2 + 10 == 25
B9 = kutu(9, 'Yay Uzunluğu ve Çember Problemleri', 'Önce bütün çemberin uzunluğunu bul, sonra merkez açının payı kadarını al.',
          b9() + ff('Yay = 2 × π × r × (açı ÷ 360)') + not_('Bir şeklin etrafı soruluyorsa yaya düz kenarları da eklemeyi unutma.'),
          ornek(1, 'Yarıçapı 10 cm olan çemberde 90°’lik yayın uzunluğu? (π = 3,14)', ['2 × 3,14 × 10 = 62,8', '62,8 ÷ 4'], '15,7 cm'),
          ornek(2, 'Çapı 4 m olan yarım çember biçimindeki kemerin eğri kısmı kaç metredir? (π = 3)', ['3 × 4 = 12', '12 ÷ 2'], '6 m'),
          dene('r = 12 cm, merkez açı 60°. Yay kaç cm? (π = 3)', '12 cm')
          + dene('Çapı 14 cm olan yarım çemberin yayı? (π = 22/7)', '22 cm')
          + dene('Yarıçapı 2 m olan havuzun kenarında 45°’lik yay boyunca bank var. Boyu kaç m? (π = 3)', '1,5 m')
          + hata('Çapı 10 cm olan yarım dairenin çevresi? (π = 3)', '15 cm', '25 cm', '15 cm yalnız eğri kısımdır; 10 cm’lik düz kenar da çevreye girer.'))

yaz(D, PID, 'Alan ve Çemberin Uzunluğu', 'Alan ve Çemberin Uzunluğu<br>Konu Özeti',
    ['Alan birimleri', 'Yükseklik', 'Paralelkenar ve üçgen', 'π ve çember', 'Yay uzunluğu'],
    '', 'ALAN VE ÇEMBERİN UZUNLUĞU', [[B1], [B2], [B3], [B4], [B5], [B6], [B7], [B8], [B9]], sinav='6', ders='6. Sınıf Matematik', tema='lgs')
