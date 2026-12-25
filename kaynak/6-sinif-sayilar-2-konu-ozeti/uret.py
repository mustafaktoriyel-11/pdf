"""6. Sınıf Kesirler ve Ondalık Gösterim konu özeti (10 kutu, 10 sayfa). Kullanım: python3 uret.py  ->  konu-ozeti.html"""
import os, sys
from fractions import Fraction as Q
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.dont_write_bytecode = True
from ayt_ozet import *

PID = '6-sinif-sayilar-2-konu-ozeti'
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


def v(x):
    """'3,475' -> tam kesir."""
    return Q(x.replace(' ', '').replace(',', '.'))


def fr(x, y, a, b, boy=16, renk=KK):
    """SVG içinde kesir; (x, y) kesir çizgisinin ortası."""
    w = max(len(str(a)), len(str(b))) * boy * .36 + 3
    return (yazi(x, y - boy * .3, a, renk, boy) + cz(x - w, y, x + w, y, renk, 1.8) + yazi(x, y + boy * .98, b, renk, boy))


def serit(x, y, w, h, n, dolu=0, renk=KA, bas=0):
    """n eş parçalı şerit; bas'tan başlayarak dolu kadarı boyalı."""
    return ''.join(dik(x + i * w / n, y, w / n, h, renk if bas <= i < bas + dolu else '#fff', KK, 1.3) for i in range(n))


# ================= 1. Basamak değeri: basamak tablosu =================
g = []
for i, (ad, r, deg, kes) in enumerate([('onlar', '2', '20', None), ('birler', '3', '3', None),
                                       ('onda birler', '4', '0,4', (4, 10)), ('yüzde birler', '7', '0,07', (7, 100)),
                                       ('binde birler', '5', '0,005', (5, 1000))]):
    x = 20 + i * 122 + (22 if i > 1 else 0)
    renk, d = (A, AA) if i > 1 else (K, KA)
    g.append(dik(x, 6, 114, 28, d, renk, 1.4, 6) + yazi(x + 57, 25, ad, KK, 13))
    g.append(dik(x, 40, 114, 62, '#fff', renk, 1.6, 6) + yazi(x + 57, 82, r, KK, 34))
    if kes:
        g.append(fr(x + 57, 134, *kes, 17, renk))
    else:
        g.append(yazi(x + 57, 140, f'{r} × {10 if i == 0 else 1}', renk, 17))
    g.append(yazi(x + 57, 182, deg, KK, 19))
g.append(yazi(20 + 2 * 122 + 7, 94, ',', KOYU, 44))
S1 = svg(660, 190, *g).replace('width="660" height="190"', 'width="590" height="170"')
assert 20 + 3 + Q(4, 10) + Q(7, 100) + Q(5, 1000) == v('23,475')
assert 5 + Q(2, 100) + Q(9, 1000) == v('5,029') and Q(6, 10) + Q(1, 1000) == v('0,601') and 7 + Q(3, 10) + Q(8, 100) == v('7,38')
assert 2 + Q(8, 100) == v('2,08') and 14 + Q(6, 1000) == v('14,006')
B1 = kutu(1, 'Basamak Değeri ve Çözümleme', f'Virgülün sağındaki basamaklar sırayla onda birler ({k(1,10)}), yüzde birler ({k(1,100)}) ve binde birlerdir ({k(1,1000)}).',
    S1 + ff(f'23,475 = 20 + 3 + {k(4,10)} + {k(7,100)} + {k(5,1000)}')
    + kosul('Çözümleme: sayıyı basamak değerlerinin toplamı olarak yazmak.'),
    ornek(1, '2,08 sayısını çözümle.', ['2 birlik, 0 onda bir, 8 yüzde bir'], f'2 + {k(8,100)}'),
    ornek(2, f'14 + {k(6,1000)} hangi ondalık gösterimdir?', ['Onda ve yüzde birler boş: 0 yaz.'], '14,006'),
    dene(f'5 + {k(2,100)} + {k(9,1000)} toplamı hangi sayıdır?', '5,029') + dene(f'{k(6,10)} + {k(1,1000)} toplamı hangi sayıdır?', '0,601') + dene('7,38 sayısını çözümle.', '7 + 3/10 + 8/100')
    + hata(f'{k(3,100)} ondalık gösterimle', '0,3', '0,03', 'Yüzde birler, virgülün sağındaki ikinci basamaktır.'))


# ================= 2. Karşılaştırma ve yuvarlama: büyüteçli sayı doğrusu =================
def dogru(y, bas, adim, etiket, vurgulu=()):
    g = [cz(24, y, 636, y, KOYU, 1.8)]
    for i in range(11):
        x = 40 + i * 58
        g.append(cz(x, y - 7, x, y + 7, KOYU, 1.6 if i in (0, 10) else 1.1))
        if i in etiket:
            g.append(yazi(x, y + 27, str(bas + i * adim).replace('.', ',') if False else etiket[i], KK, 14))
    return ''.join(g)


g = [dogru(36, 0, 0, {i: f'3,{i}' if i < 10 else '4,0' for i in range(11)})]
x6, x7 = 40 + 6 * 58, 40 + 7 * 58
g.append(cz(x6, 36, x7, 36, A, 7))
g.append(f'<path d="M{x6} 68L40 108M{x7} 68L620 108" stroke="{A}" stroke-width="1.6" stroke-dasharray="5 4" fill="none"/>')
g.append(dogru(128, 0, 0, {0: '3,60', 2: '3,62', 5: '3,65', 8: '3,68', 10: '3,70'}))
for i, ad, renk in ((2, '3,62', K), (8, '3,68', A)):
    x = 40 + i * 58
    g.append(daire(x, 128, 7, renk, renk) + yazi(x, 112, ad, renk, 16))
g.append(yazi(330, 185, 'Sağdaki sayı büyüktür: 3,62 &lt; 3,68', KK, 16))
S2 = svg(660, 194, *g)
assert v('3,62') < v('3,68') and v('3,6') < v('3,62') < v('3,68') < v('3,7')


def yuvarla(x, n):
    """n ondalık basamağa yuvarlama (yarım yukarı)."""
    m = 10 ** n
    return Q(int(v(x) * m + Q(1, 2)), m)


assert yuvarla('3,62', 1) == v('3,6') and yuvarla('3,68', 1) == v('3,7')
assert yuvarla('8,246', 2) == v('8,25') and v('0,7') > v('0,645')
assert yuvarla('5,83', 1) == v('5,8') and yuvarla('2,397', 2) == v('2,40') and v('1,09') < v('1,4')
B2 = kutu(2, 'Karşılaştırma ve Yuvarlama', 'Tam kısımlar eşitse onda birler, sonra yüzde birler, sonra binde birler basamağını karşılaştır.',
    S2 + kosul('Yuvarlama: istenen basamağın sağındaki rakam 0–4 ise basamak aynı kalır, 5–9 ise 1 artar.<br>Onda birlere yuvarlarsan 3,62 → 3,6 ve 3,68 → 3,7 olur.'),
    ornek(1, '0,7 ile 0,645 sayılarından hangisi büyüktür?', ['0,700 ve 0,645 diye yaz.'], '0,7 &gt; 0,645'),
    ornek(2, '8,246 sayısını yüzde birler basamağına yuvarla.', ['Sağdaki rakam 6: basamak 1 artar.'], '8,25'),
    dene('1,4 ile 1,09 sayılarından hangisi küçüktür?', '1,09') + dene('5,83 sayısını onda birler basamağına yuvarla.', '5,8') + dene('2,397 sayısını yüzde birler basamağına yuvarla.', '2,40')
    + hata('4,5 ile 4,38', '4,38 büyük', '4,5 büyük', 'Virgülden sonra çok rakam olması sayıyı büyütmez.'))


# ================= 3. Kesir = bölme: paylaşım ve devirli ondalık =================
g = [yazi(165, 18, '3 pide, 4 kişi', KK, 16)]
renkler = [KA, AA, '#e8dcf5', '#d5efd9']
for p_ in range(3):
    cx, cy, r = 58 + p_ * 108, 76, 46
    for i, (dx, dy) in enumerate([(1, 0), (0, 1), (-1, 0), (0, -1)]):
        ex, ey = (0, -1) if (dx, dy) == (1, 0) else ((1, 0) if (dx, dy) == (0, 1) else ((0, 1) if (dx, dy) == (-1, 0) else (-1, 0)))
        g.append(f'<path d="M{cx} {cy}L{cx+ex*r} {cy+ey*r}A{r} {r} 0 0 1 {cx+dx*r} {cy+dy*r}Z" fill="{renkler[i]}" stroke="{KK}" stroke-width="1.5"/>')
        aci = [(1, -1), (1, 1), (-1, 1), (-1, -1)][i]
        g.append(yazi(cx + aci[0] * 19, cy + aci[1] * 19 + 5, str(i + 1), KK, 14))
g.append(yazi(165, 148, 'Aynı numaralar bir kişinin.', SOLUK, 13))
g.append(yazi(165, 176, 'Her kişiye 3 çeyrek pide düşer.', KK, 14))
g.append(cz(322, 10, 322, 186, '#a9d6de'))


def satir(y, a, b, sonuc, tur, renk):
    return (fr(346, y, a, b, 18) + yazi(376, y + 6, '=', KK, 17) + yazi(392, y + 6, f'{a} ÷ {b}', KK, 17, 'start')
            + yazi(470, y + 6, '=', KK, 17) + yazi(484, y + 6, sonuc, renk, 18, 'start')
            + yazi(484, y + 27, tur, renk, 12.5, 'start'))


g.append(satir(34, 3, 4, '0,75', 'sonlu ondalık', K))
g.append(satir(98, 1, 3, '0,333…', 'devirli: 3 tekrar eder', A))
g.append(satir(162, 5, 11, '0,4545…', 'devirli: 45 tekrar eder', A))
S3 = svg(660, 194, *g)
assert Q(3, 4) == v('0,75') and int(Q(1, 3) * 10 ** 6) == 333333 and int(Q(5, 11) * 10 ** 6) == 454545
assert Q(5, 8) == v('0,625') and int(Q(4, 9) * 10 ** 6) == 444444 and Q(7, 20) == v('0,35') and int(Q(2, 3) * 10 ** 4) == 6666 and Q(9, 8) == v('1,125')


def dv(tam, tekrar):
    return f'{tam}<span style="text-decoration:overline">{tekrar}</span>'


B3 = kutu(3, 'Kesir Bir Bölmedir', 'Kesir çizgisi bölme demektir. Payı paydaya bölersen ondalık gösterimi bulursun.',
    S3 + ff(f'{k("a","b")} = a ÷ b', f'0,333… = {dv("0,","3")}', f'0,4545… = {dv("0,","45")}')
    + kosul('b sıfırdan farklı. Bölme biterse ondalık sonludur; bir rakam grubu hiç bitmeden tekrar ederse devirlidir.<br>Tekrar eden rakamların üstüne çizgi çekilir.'),
    ornek(1, f'{k(5,8)} kesrini ondalık gösterimle yaz.', ['5 ÷ 8 bölmesi biter.'], '0,625'),
    ornek(2, f'{k(4,9)} kesrini ondalık gösterimle yaz.', ['4 ÷ 9 = 0,444… (4 tekrar eder)'], dv('0,', '4')),
    dene(f'{k(7,20)} kesrini ondalık gösterimle yaz.', '0,35') + dene(f'{k(2,3)} kesrinin ondalık gösterimi sonlu mu, devirli mi?', 'devirli') + dene(f'{k(9,8)} kesrini ondalık gösterimle yaz.', '1,125')
    + hata(f'{k(2,5)} kesrinin ondalık gösterimi', '2,5', '0,4', 'Pay ile payda virgülle yan yana yazılmaz; 2, 5’e bölünür.'))


# ================= 4. Uzunluk ölçme birimleri: basamaklar ve cetvel =================
g = []
birim = ['km', 'hm', 'dam', 'm', 'dm', 'cm', 'mm']
for i, b in enumerate(birim):
    x, y = 14 + i * 90, 28 + i * 12
    soluk = b in ('hm', 'dam')
    g.append(dik(x, y, 90, 38, '#f1f4f4' if soluk else KA, '#9fb8bd' if soluk else KK, 1.5))
    g.append(yazi(x + 45, y + 26, b, '#8a9ea2' if soluk else KK, 19))
g.append(yazi(380, 18, 'Sağa bir basamak: × 10', K, 15) + yazi(130, 122, 'Sola bir basamak: ÷ 10', A, 15))
g.append(yazi(150, 142, 'hm ve dam: adlarını bil', SOLUK, 12.5))
# cetvel: 3 cm = 30 mm
g.append(yazi(330, 172, 'Cetvelde bak: 1 cm = 10 mm', K, 14))
g.append(dik(40, 182, 580, 48, AA, A, 1.5, 4))
for i in range(31):
    x = 70 + i * 17.4
    g.append(cz(x, 182, x, 182 + (22 if i % 10 == 0 else 15 if i % 5 == 0 else 9), KOYU, 1.1))
    if i % 10 == 0:
        g.append(yazi(x, 222, f'{i//10} cm', KOYU, 12))
S4 = svg(660, 232, *g)
assert v('2,6') * 1000 == 2600 and v('45') / 10 == v('4,5') and Q(3500, 1000) == v('3,5') and v('0,8') * 100 == 80 and Q(1250, 1000) == v('1,25')
assert v('1,2') * 1000 == 1200 and v('7') / 100 == v('0,07')
B4 = kutu(4, 'Uzunluk Ölçme Birimleri', 'Büyük birimden küçüğe geçerken çarp, küçükten büyüğe geçerken böl.',
    S4 + ff('1 km = 1000 m', '1 m = 10 dm = 100 cm = 1000 mm')
    + kosul('km: kilometre · hm: hektometre · dam: dekametre · m: metre<br>dm: desimetre · cm: santimetre · mm: milimetre'),
    ornek(1, '2,6 km kaç metredir?', ['2,6 × 1000'], '2600 m'),
    ornek(2, '45 mm kaç santimetredir?', ['45 ÷ 10'], '4,5 cm'),
    dene('3500 m kaç kilometredir?', '3,5 km') + dene('0,8 m kaç santimetredir?', '80 cm') + dene('1,2 m kaç milimetredir?', '1200 mm')
    + hata('7 cm kaç metredir?', '700 m', '0,07 m', 'Küçük birimden büyüğe geçerken sayı küçülür: 100’e bölünür.'))


# ================= 5. Kesirlerle toplama, çıkarma: şeritler =================
def etk(y, a, b):
    return fr(48, y + 17, a, b, 17)


g = [etk(6, 1, 3), serit(90, 6, 480, 34, 3, 1), etk(56, 1, 4), serit(90, 56, 480, 34, 4, 1, AA)]
g.append(yazi(330, 115, 'İkisini de 12’lik parçalara ayır:', SOLUK, 14))
g.append(etk(128, 4, 12) + serit(90, 128, 480, 34, 12, 4) + etk(178, 3, 12) + serit(90, 178, 480, 34, 12, 3, AA))
g.append(etk(234, 7, 12) + serit(90, 234, 480, 34, 12, 4))
g.append(''.join(dik(90 + i * 40, 234, 40, 34, AA, KK, 1.3) for i in range(4, 7)))
g.append(yazi(618, 256, 'toplam', KK, 14))
S5 = svg(660, 272, *g)
assert Q(1, 3) + Q(1, 4) == Q(7, 12) and Q(5, 6) - Q(1, 4) == Q(7, 12) and Q(3, 2) + Q(2, 5) == Q(19, 10)
assert Q(1, 2) + Q(1, 5) == Q(7, 10) and Q(7, 8) - Q(1, 4) == Q(5, 8) and 3 - Q(5, 3) == Q(4, 3)
B5 = kutu(5, 'Kesirlerle Toplama ve Çıkarma', 'Önce paydaları eşitle, sonra yalnız payları topla ya da çıkar. Payda aynı kalır.',
    S5 + ff(f'{k(1,3)} + {k(1,4)} = {k(4,12)} + {k(3,12)} = {k(7,12)}'),
    ornek(1, f'{k(5,6)} − {k(1,4)} kaçtır?', [f'{k(10,12)} − {k(3,12)}'], k(7, 12)),
    ornek(2, f'1{k(1,2)} + {k(2,5)} kaçtır?', [f'1{k(5,10)} + {k(4,10)}'], f'1{k(9,10)}'),
    dene(f'{k(1,2)} + {k(1,5)} kaçtır?', '7/10') + dene(f'{k(7,8)} − {k(1,4)} kaçtır?', '5/8') + dene(f'3 − 1{k(2,3)} kaçtır?', '4/3')
    + hata(f'{k(1,2)} + {k(1,3)}', k(2, 5), k(5, 6), 'Paylar ve paydalar ayrı ayrı toplanmaz; parçalar eş olmalı.'))


# ================= 6. Kesirlerle çarpma: alan modeli =================
g = []
x0, y0, W, H = 40, 30, 250, 150
for i in range(5):
    for j in range(3):
        d = '#5fbccb' if i < 4 and j < 2 else (KA if i < 4 else (AA if j < 2 else '#fff'))
        g.append(dik(x0 + i * 50, y0 + j * 50, 50, 50, d, KK, 1.4))
g.append(ayrac(x0, x0 + 200, y0 - 2, K, -7) + yazi(x0 + 100, y0 - 14, '5 sütunun 4’ü', K, 13))
g.append(f'<path d="M{x0+W+5} {y0}h8v100h-8" fill="none" stroke="{A}" stroke-width="1.6"/>' + yazi(x0 + W + 20, y0 + 46, '3 satırın', A, 13, 'start') + yazi(x0 + W + 20, y0 + 64, '2’si', A, 13, 'start'))
g.append(fr(420, 98, 2, 3, 22) + yazi(453, 106, '×', KK, 22) + fr(486, 98, 4, 5, 22) + yazi(522, 106, '=', KK, 22) + fr(562, 98, 8, 15, 22, K))
g.append(yazi(490, 156, '15 eş parçanın 8’i koyu', SOLUK, 13))
S6 = svg(660, 184, *g)
assert Q(2, 3) * Q(4, 5) == Q(8, 15)
assert 8 * Q(3, 4) == 6 < 8 and 8 * Q(5, 4) == 10 > 8
assert Q(3, 4) * Q(2, 9) == Q(1, 6) and 12 * Q(5, 6) == 10
assert Q(1, 2) * Q(3, 7) == Q(3, 14) and Q(3, 5) * 20 == 12 and Q(3, 2) * Q(4, 5) == Q(6, 5)
B6 = kutu(6, 'Kesirlerle Çarpma', 'Payları çarpıp paya, paydaları çarpıp paydaya yaz.',
    S6 + ff(f'8 × {k(3,4)} = 6  (8’den küçük)', f'8 × {k(4,4)} = 8  (aynı)', f'8 × {k(5,4)} = 10  (8’den büyük)')
    + kosul('Pozitif bir sayıyı 1’den küçük kesirle çarparsan küçülür, 1’den büyük kesirle çarparsan büyür.'),
    ornek(1, f'{k(3,4)} × {k(2,9)} kaçtır?', [f'{k(6,36)}, sadeleştir.'], k(1, 6)),
    ornek(2, f'12 kg unun {k(5,6)}’i kaç kilogramdır?', [f'12 × {k(5,6)} = {k(60,6)}'], '10 kg'),
    dene(f'{k(1,2)} × {k(3,7)} kaçtır?', '3/14') + dene(f'20’nin {k(3,5)}’ü kaçtır?', '12') + dene(f'1{k(1,2)} × {k(4,5)} kaçtır?', '6/5')
    + hata(f'3 × {k(2,7)}', k(6, 21), k(6, 7), 'Doğal sayı yalnız payla çarpılır: 3, paydası 1 olan bir kesirdir.'))


# ================= 7. Kesirlerle bölme: ölçme ve paylaşma =================
g = [yazi(10, 18, 'Ölçme: 3’ün içinde kaç tane 3/4 var?', KK, 15, 'start')]
for i in range(12):
    g.append(dik(20 + i * 51, 30, 51, 36, KA if (i // 3) % 2 == 0 else AA, KK, 1))
for i in range(4):
    x = 20 + i * 153
    g.append(ayrac(x + 2, x + 151, 70, K, 7) + yazi(x + 76, 96, f'{i+1}. parça', K, 13))
for i in range(4):
    g.append(cz(20 + i * 204, 24, 20 + i * 204, 72, KK, 3))
g.append(yazi(330, 120, '3 bütünün her biri 4 çeyrek: 12 çeyrek ÷ 3 çeyrek = 4', SOLUK, 13))
g.append(cz(10, 134, 650, 134, '#a9d6de'))
g.append(yazi(10, 158, 'Paylaşma: 2/3’sini 4 eşit parçaya ayır', KK, 15, 'start'))
g.append(serit(20, 170, 612, 34, 3, 2))
g.append(yazi(330, 224, '↓', KK, 16))
g.append(serit(20, 232, 612, 34, 12, 8) + ''.join(dik(20 + i * 102, 232, 102, 34, 'none', KK, 3) for i in range(4)))
g.append(dik(20, 232, 102, 34, '#5fbccb', KK, 3))
g.append(yazi(330, 290, 'Bir parça (koyu): bütünün 2/12’si, yani 1/6’i', SOLUK, 13))
S7 = svg(660, 298, *g)
assert 3 / Q(3, 4) == 4 and Q(2, 3) / 4 == Q(1, 6)
assert 4 / Q(2, 5) == 10 and Q(5, 6) / Q(5, 12) == 2
assert Q(6, 7) / 3 == Q(2, 7) and 5 / Q(1, 3) == 15 and Q(3, 4) / Q(3, 8) == 2
B7 = kutu(7, 'Kesirlerle Bölme', 'Birinci sayıyı aynen yaz, ikinciyi (böleni) ters çevirip çarp.',
    S7 + ff(f'3 ÷ {k(3,4)} = 3 × {k(4,3)} = 4', f'{k(2,3)} ÷ 4 = {k(2,3)} × {k(1,4)} = {k(1,6)}'),
    ornek(1, f'4 ÷ {k(2,5)} kaçtır?', [f'4 × {k(5,2)} = {k(20,2)}'], '10'),
    ornek(2, f'{k(5,6)} ÷ {k(5,12)} kaçtır?', [f'{k(5,6)} × {k(12,5)} = {k(60,30)}'], '2'),
    dene(f'{k(6,7)} ÷ 3 kaçtır?', '2/7') + dene(f'5 ÷ {k(1,3)} kaçtır?', '15') + dene(f'{k(3,4)} ÷ {k(3,8)} kaçtır?', '2')
    + hata(f'6 ÷ {k(1,2)}', '3', '12', '6’nın içinde 12 tane yarım vardır; yarıya bölmek, 2’ye bölmek değildir.'))


# ================= 8. Ondalıklarla toplama, çıkarma, çarpma =================
g = [yazi(150, 18, 'Virgüller alt alta', KK, 15)]
for y, s_, isr in ((58, ['1', '2', '4', '0'], ''), (94, ['', '3', '8', '5'], '+'), (146, ['1', '6', '2', '5'], '')):
    for x, r in zip((100, 135, 185, 220), s_):
        g.append(yazi(x, y, r, K if y == 146 else KK, 28))
    g.append(yazi(160, y, ',', KOYU, 28) + yazi(60, y, isr, KK, 26))
g.append(dik(205, 34, 30, 30, 'none', A, 1.6, 5) + cz(48, 112, 242, 112, KOYU, 2))
g.append(yazi(150, 182, '12,4 = 12,40 (boşa 0 yaz)', A, 13))
g.append(cz(318, 10, 318, 232, '#a9d6de'))
g.append(yazi(490, 18, '0,3 × 0,4 = 0,12', KK, 17))
for i in range(10):
    for j in range(10):
        d = '#5fbccb' if i < 4 and j < 3 else (KA if i < 4 else (AA if j < 3 else '#fff'))
        g.append(dik(400 + i * 18, 34 + j * 18, 18, 18, d, '#6fa7b1', .8))
g.append(ayrac(400, 472, 218, K, 6) + yazi(436, 242, '0,4', K, 15))
g.append(f'<path d="M394 34h-7v54h7" fill="none" stroke="{A}" stroke-width="1.6"/>' + yazi(380, 66, '0,3', A, 15, 'end'))
g.append(yazi(590, 116, '100 karenin', SOLUK, 13, 'start') + yazi(590, 134, '12’si koyu', SOLUK, 13, 'start'))
S8 = svg(690, 248, *g).replace('width="690"', 'width="660"').replace('height="248"', 'height="237"')
assert v('12,4') + v('3,85') == v('16,25') and v('0,3') * v('0,4') == v('0,12')
assert v('9') - v('2,65') == v('6,35') and v('1,5') * v('2,4') == v('3,6')
assert v('4,7') + v('0,56') == v('5,26') and v('8,2') - v('3,75') == v('4,45') and v('0,6') * v('0,7') == v('0,42')
B8 = kutu(8, 'Ondalıklarla Toplama, Çıkarma, Çarpma', 'Toplarken ve çıkarırken virgülleri alt alta getir. Çarparken virgülü yok say, sonra basamakları say.',
    S8 + kosul('Çarpımda virgülden sonraki basamak sayısı = iki çarpandaki ondalık basamak sayılarının toplamı.'),
    ornek(1, '9 − 2,65 kaçtır?', ['9,00 − 2,65'], '6,35'),
    ornek(2, '1,5 × 2,4 kaçtır?', ['15 × 24 = 360', '1 + 1 = 2 basamak: 3,60'], '3,6'),
    dene('4,7 + 0,56 kaçtır?', '5,26') + dene('8,2 − 3,75 kaçtır?', '4,45') + dene('0,6 × 0,7 kaçtır?', '0,42')
    + hata('0,2 × 0,3', '0,6', '0,06', 'İki çarpanda birer ondalık basamak var; sonuçta iki basamak olur.'))


# ================= 9. Ondalıklarla bölme: iki sayıyı birlikte büyütme =================
def kut(x, y, m, w=150, dolgu=KA):
    return dik(x, y, w, 46, dolgu, KK, 1.6, 9) + yazi(x + w / 2, y + 30, m, KK, 20)


g = [kut(60, 26, '7,2 ÷ 0,4'), kut(450, 26, '72 ÷ 4', 150, AA)]
g.append(f'<path d="M222 49H430" stroke="{A}" stroke-width="2.6"/>' + uc(442, 49, 'sag', A))
g.append(yazi(330, 24, 'ikisini de × 10', A, 15) + yazi(330, 72, 'bölüm değişmez', SOLUK, 13))
g.append(yazi(525, 98, '= 18', K, 22))
g.append(cz(20, 114, 640, 114, '#a9d6de'))
g.append(yazi(330, 138, 'Kısa yol: virgül kaç basamak kayar?', KK, 15))
for i, (isl, son, ok) in enumerate([('× 10', '36,5', '1 sağa'), ('× 100', '365', '2 sağa'), ('× 1000', '3650', '3 sağa'),
                                    ('÷ 10', '0,365', '1 sola'), ('÷ 100', '0,0365', '2 sola')]):
    x = 14 + i * 130
    d, r = (KA, K) if i < 3 else (AA, A)
    g.append(dik(x, 150, 116, 78, d, r, 1.4, 9) + yazi(x + 58, 173, '3,65 ' + isl, KK, 15)
             + yazi(x + 58, 198, son, KK, 19) + yazi(x + 58, 219, ok, r, 13))
S9 = svg(660, 232, *g)
assert v('7,2') / v('0,4') == 18 and [v('3,65') * m for m in (10, 100, 1000)] == [v('36,5'), 365, 3650]
assert v('3,65') / 10 == v('0,365') and v('3,65') / 100 == v('0,0365')
assert v('8,4') / 6 == v('1,4') and v('4,5') / v('0,05') == 90
assert v('9,6') / v('0,8') == 12 and v('52,7') / 100 == v('0,527') and v('0,08') * 1000 == 80
B9 = kutu(9, 'Ondalıklarla Bölme ve Kısa Yol', 'Bölen ondalıklıysa iki sayıyı da aynı 10, 100 ya da 1000 ile çarp; bölen doğal sayı olsun.',
    S9 + kosul('10, 100, 1000 ile çarparken virgül sağa, bölerken sola; sıfır sayısı kadar basamak kayar.'),
    ornek(1, '8,4 ÷ 6 kaçtır?', ['84 onda bir ÷ 6 = 14 onda bir'], '1,4'),
    ornek(2, '4,5 ÷ 0,05 kaçtır?', ['İkisini de × 100: 450 ÷ 5'], '90'),
    dene('9,6 ÷ 0,8 kaçtır?', '12') + dene('52,7 ÷ 100 kaçtır?', '0,527') + dene('0,08 × 1000 kaçtır?', '80')
    + hata('6 ÷ 0,2', '3', '30', 'Yalnız bölen değil, 6 da 10 ile çarpılır: 60 ÷ 2.'))


# ================= 10. Yüzde: %1’lik kısım =================
g = [yazi(330, 18, 'Bir sayının tamamı %100’dür: 400 TL', KK, 16)]
g.append(dik(30, 30, 600, 36, KA, KK, 1.6))
g += [cz(30 + i * 6, 30, 30 + i * 6, 66, '#6fa7b1', .6) for i in range(1, 100)]
g.append(dik(30, 30, 6, 36, A, A, 1))
g.append(f'<path d="M33 70v18h20" fill="none" stroke="{A}" stroke-width="1.8"/>' + yazi(60, 93, '%1 = 400 ÷ 100 = 4 TL', A, 16, 'start'))


def cubuk(y, oran, sol, sag, ust):
    w = 600 * oran / 100
    return (yazi(30, y - 7, ust, KK, 14, 'start') + dik(30, y, w, 34, KA, KK, 1.5)
            + dik(30 + w, y, 600 - w, 34, AA, A, 1.5) + yazi(30 + w / 2, y + 23, sol, KK, 15)
            + yazi(30 + w + (600 - w) / 2, y + 23, sag, A, 14))


g.append(cubuk(126, 75, 'ödenen %75 = 75 × 4 = 300 TL', 'indirim %25', '%25 indirim:'))
g.append(dik(30, 192, 480, 34, KA, KK, 1.5) + dik(510, 192, 120, 34, '#d5efd9', '#12894f', 1.5) + yazi(30, 185, '%25 kâr (400 TL’ye alınmış):', KK, 14, 'start')
         + yazi(270, 215, 'alış %100 = 400 TL', KK, 15) + yazi(570, 215, '+100 TL', '#12894f', 14))
S10 = svg(660, 232, *g)
assert 400 * Q(75, 100) == 300 and 400 * Q(125, 100) == 500
assert 600 * Q(1, 100) * 15 == 90 and 250 + 250 * Q(20, 100) == 300
assert Q(3500, 100) == 35 and 80 - 80 * Q(30, 100) == 56 and 900 - 900 * Q(10, 100) == 810
B10 = kutu(10, 'Yüzde Problemleri', 'Önce %1’lik kısmı bul (100’e böl), sonra istenen yüzde sayısıyla çarp.',
    S10 + kosul('İndirim ve zararda çıkar; kâr ve KDV’de (Katma Değer Vergisi) ekle.'),
    ornek(1, '600 sayısının %15’i kaçtır?', ['%1’i: 6', '15 × 6'], '90'),
    ornek(2, '250 TL’lik ürüne %20 KDV eklenirse kaç TL olur?', ['%20’si: 50', '250 + 50'], '300 TL'),
    dene('3500 sayısının %1’i kaçtır?', '35') + dene('80 TL’lik kitapta %30 indirim var. Kaç TL ödenir?', '56 TL') + dene('900 TL’ye alınan eşya %10 zararla satılıyor. Satış fiyatı kaç TL?', '810 TL')
    + hata('200 TL’lik üründe %10 indirimli fiyat', '190 TL', '180 TL', '%10, 10 TL demek değildir: 200’ün %10’u 20 TL’dir.'))

B1 = B1.replace('min-height:56px', 'min-height:42px')
TEMALAR['lgs'] += '.baslik-kutusu h1{font-size:19px;line-height:25px}'
yaz(D, PID, 'Kesirler ve Ondalık Gösterim', 'Kesirler ve Ondalık Gösterim<br>Konu Özeti',
    ['Basamak değeri', 'Kesir ve bölme', 'Uzunluk', 'Dört işlem', 'Yüzde'],
    '', 'KESİRLER VE ONDALIK GÖSTERİM', [[B1], [B2], [B3], [B4], [B5], [B6], [B7], [B8], [B9], [B10]], sinav='LGS', ders='6. Sınıf Matematik', tema='lgs')
