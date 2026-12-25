"""6. Sınıf Kesirler ve Ondalık Gösterim yeni nesil test (20 soru, 4 şık). Kullanım: python3 uret.py  ->  test.html
Her cevap kesirli (tam) aritmetikle soru verilerinden yeniden hesaplanır."""
import os, sys
from collections import Counter
from fractions import Fraction as Q
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.dont_write_bytecode = True
from ayt_ozet import TEMALAR, kesir

PID = '6-sinif-sayilar-2-yeni-nesil-test'
K, KK, DOLGU, ACIK, KOYU = '#007A91', '#00525F', '#d4eef2', '#ecf9fb', '#222'
k = kesir


def v(x):
    """'3,475' -> tam kesir."""
    return Q(str(x).replace(' ', '').replace(',', '.'))


def vg(x):
    """tam kesir -> virgüllü yazım (sonlu ondalık)."""
    for n in range(4):
        if (x * 10 ** n).denominator == 1:
            return f'{float(x):.{n}f}'.replace('.', ',')
    raise ValueError(x)


def sec(*m):
    """ondalık şıklar: (yazı, değer)."""
    return [(x, v(x)) for x in m]


# ---------- SVG ----------
OLCEK = .83


def svg(w, h, *g):
    assert w <= 322
    return f'<svg viewBox="0 0 {w} {h}" width="{w * OLCEK:g}" height="{h * OLCEK:g}">{"".join(g)}</svg>'


def yazi(x, y, m, boy=15, renk=KK, hiza='middle'):
    return (f'<text x="{x:g}" y="{y:g}" text-anchor="{hiza}" font-family="DejaVu Sans" font-size="{boy}" '
            f'font-weight="700" fill="{renk}">{m}</text>')


def cz(a, b, c, d, renk=KK, kal=1.6, kesik=False):
    ek = ' stroke-dasharray="5 4"' if kesik else ''
    return f'<line x1="{a:g}" y1="{b:g}" x2="{c:g}" y2="{d:g}" stroke="{renk}" stroke-width="{kal}"{ek}/>'


def dik(x, y, w, h, dolgu=DOLGU, renk=KK, kal=1.6, rx=0):
    return (f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{rx}" fill="{dolgu}" '
            f'stroke="{renk}" stroke-width="{kal}"/>')


def cok(ps, dolgu=DOLGU, renk=KK, kal=1.6):
    return (f'<polygon points="{" ".join(f"{x:g},{y:g}" for x, y in ps)}" fill="{dolgu}" stroke="{renk}" '
            f'stroke-width="{kal}" stroke-linejoin="round"/>')


def daire(x, y, r, dolgu=DOLGU, renk=KK, kal=1.6):
    return f'<circle cx="{x:g}" cy="{y:g}" r="{r:g}" fill="{dolgu}" stroke="{renk}" stroke-width="{kal}"/>'


def olcu(x1, y1, x2, y2):
    """ölçü çizgisi (uçlarda kısa dik çentik)."""
    g = cz(x1, y1, x2, y2, KOYU, 1.1)
    for x, y in ((x1, y1), (x2, y2)):
        g += cz(x, y - 5, x, y + 5, KOYU, 1.1) if y1 == y2 else cz(x - 5, y, x + 5, y, KOYU, 1.1)
    return g


# ---------- soru kaydı ----------
SORU = []


def ekle(metin, sekil, sor, siklar, dogru, cozum, senaryo=False, sirali=True, kos=None):
    """siklar: [(yazı, değer)]; dogru: soru verilerinden hesaplanan değer; yalnız bir şık ona eşit olmalı.
    kos: değer eşitliğine ek koşul (bilimsel gösterim gibi)."""
    n = len(SORU) + 1
    assert len(siklar) == 4 and len({s for s, _ in siklar}) == 4, n
    degerler = [d for _, d in siklar]
    uyan = [i for i, d in enumerate(degerler) if d == dogru and (kos is None or kos(siklar[i][0]))]
    assert len(uyan) == 1, (n, uyan)
    if sirali:
        assert all(a <= b for a, b in zip(degerler, degerler[1:])), (n, 'şıklar sıralı değil')
    SORU.append(dict(metin=metin, sekil=sekil, sor=sor, sik=[s for s, _ in siklar], harf='ABCD'[uyan[0]],
                     cozum=cozum, senaryo=senaryo))


# ===== 1 yuvarlama: tartı =====
tarti = '2,647'
s1 = svg(250, 122, dik(30, 58, 190, 56, DOLGU, KK, 2, 10), dik(62, 68, 126, 36, '#fff', KK, 1.6, 6),
         yazi(125, 93, tarti + ' kg', 20), dik(50, 44, 150, 10, ACIK, KK, 1.8, 4), cz(125, 54, 125, 58, KK, 8),
         '<path d="M74 44q-6-30 24-32q10-12 34-6q34-6 40 20q10 6 4 18z" fill="#ffe6a8" stroke="#a86400" stroke-width="1.8"/>')
ekle('Bir manavda tartıya konan kavunun kütlesi ekranda görülmektedir.', s1,
     'Bu sayı yüzde birler basamağına yuvarlanırsa kaç olur?',
     sec('2,6', '2,64', '2,65', '2,7'), Q(int(v(tarti) * 100 + Q(1, 2)), 100),
     'Binde birler basamağı 7: yüzde birler 1 artar, 2,65.')

# ===== 2 kartlardan sayı =====
grup = [(3, '1', Q(1)), (5, kesir(1, 100), Q(1, 100)), (8, kesir(1, 1000), Q(1, 1000))]


def kart2(x, ad, adet):
    return (dik(x + 10, 8, 84, 52, ACIK, KK, 1.4, 8) + dik(x + 5, 13, 84, 52, ACIK, KK, 1.4, 8) + dik(x, 18, 84, 52, '#fff', KK, 1.8, 8)
            + ad(x + 42) + yazi(x + 42, 90, f'{adet} kart', 14))


def kk_(a):
    def f(x):
        return yazi(x, 40, '1', 17) + cz(x - 22, 45, x + 22, 45, KK, 1.8) + yazi(x, 64, a, 17)
    return f


s2 = svg(320, 96, kart2(6, lambda x: yazi(x, 52, '1', 24), 3), kart2(113, kk_('100'), 5), kart2(220, kk_('1000'), 8))
ekle('Elif’in üç çeşit kartı vardır. Her kartın üzerindeki sayı ve o karttan kaç tane olduğu aşağıda verilmiştir.', s2,
     'Bütün kartlardaki sayıların toplamı kaçtır?', sec('0,358', '3,058', '3,13', '3,58'),
     sum(n * d for n, _, d in grup), f'3 + {k(5,100)} + {k(8,1000)} = 3,058')

# ===== 3 uzun atlama (senaryo) =====
atlama = {'Ada': '3,4', 'Bora': '3,375', 'Cem': '3,09', 'Deniz': '3,35'}
g = [dik(4, 4, 308, 30, DOLGU, KK, 1.6, 6), yazi(80, 24, 'Sporcu', 14), yazi(234, 24, 'Atlama (m)', 14)]
for i, (ad, m) in enumerate(atlama.items()):
    y = 34 + i * 28
    g.append(dik(4, y, 152, 28, '#fff', KK, 1.2) + dik(156, y, 156, 28, '#fff', KK, 1.2)
             + yazi(80, y + 20, ad, 14, KOYU) + yazi(234, y + 20, m, 15, KOYU))
en = max(atlama, key=lambda a: v(atlama[a]))
ekle('Okuldaki uzun atlama yarışmasında dört öğrencinin dereceleri tabloda verilmiştir.', svg(316, 150, *g),
     'Yarışmayı en uzağa atlayan kazandığına göre birinci kimdir?', [(a, a) for a in atlama], en,
     '3,400 &gt; 3,375 &gt; 3,350 &gt; 3,090 olduğundan birinci Ada’dır.', senaryo=True, sirali=False)

# ===== 4 iki sayı arasındaki ondalık =====
alt_, ust_ = v('4,5'), v('4,6')
s4 = svg(300, 74, yazi(46, 46, '4,5', 22), yazi(96, 46, '&lt;', 22), dik(120, 14, 60, 48, '#fff', '#a86400', 2.4, 9),
         yazi(150, 47, '?', 24, '#a86400'), yazi(204, 46, '&lt;', 22), yazi(254, 46, '4,6', 22))
adaylar = ['4,05', '4,65', '4,499', '4,507']
ekle('Aşağıdaki kutuya, sıralama doğru olacak şekilde bir sayı yazılacaktır.', s4, 'Kutuya hangisi yazılabilir?',
     [(x, alt_ < v(x) < ust_) for x in adaylar], True, '4,500 &lt; 4,507 &lt; 4,600', sirali=False)

# ===== 5 devirli =====
kesirler = [(3, 8), (7, 25), (5, 6), (9, 20)]


def devirli(a, b):
    n = Q(a, b).denominator
    for p_ in (2, 5):
        while n % p_ == 0:
            n //= p_
    return n != 1


ekle('Aşağıda dört kesir verilmiştir.', '', 'Hangisinin ondalık gösterimi <u>devirlidir</u>?',
     [(k(a, b), devirli(a, b)) for a, b in kesirler], True, '5 ÷ 6 = 0,8333… (3 tekrar eder); diğer bölmeler biter.', sirali=False)

# ===== 6 ayran (senaryo) =====
litre, adet = 7, 8


def surahi(x, y):
    return (f'<path d="M{x} {y}h24l-2 8q8 8 8 18v14q0 6-6 6h-24q-6 0-6-6v-14q0-10 8-18z" fill="#fff" stroke="{KK}" stroke-width="1.6"/>'
            f'<path d="M{x+28} {y+14}q16 2 4 20" fill="none" stroke="{KK}" stroke-width="2"/>')


s6 = svg(320, 122, *[surahi(22 + (i % 4) * 76, 6 + (i // 4) * 58) for i in range(adet)])
ekle(f'Bir kır düğününde {litre} litre ayran, şekildeki {adet} eş sürahiye eşit olarak paylaştırılacaktır.', s6,
     'Her sürahide kaç litre ayran olur?', sec('0,78', '0,875', '1,125', '1,4'), Q(litre, adet),
     '7 ÷ 8 = 0,875 litre', senaryo=True)

# ===== 7 km – m =====
a_km, b_m = '1,25', 80


def ev(x, y, ad):
    return (cok([(x - 20, y), (x, y - 18), (x + 20, y)], DOLGU) + dik(x - 16, y, 32, 24, '#fff')
            + yazi(x, y + 42, ad, 13))


s7 = svg(320, 100, ev(32, 34, 'Ev'), ev(206, 34, 'Okul'), ev(288, 34, 'Kitaplık'),
         cz(54, 48, 184, 48, K, 2.4, True), cz(228, 48, 266, 48, K, 2.4, True),
         yazi(119, 38, a_km + ' km', 14), yazi(247, 38, f'{b_m} m', 13))
ekle('Zeynep evinden okula, okuldan da kitaplığa şekildeki yolları yürüyerek gitmiştir.', s7,
     'Zeynep toplam kaç metre yürümüştür?',
     [(str(x), x) for x in (205, 1258, 1305, 1330)], v(a_km) * 1000 + b_m, '1,25 km = 1250 m; 1250 + 80 = 1330 m')

# ===== 8 dm, mm, cm =====
kalem, silgi = '1,4', 35
g = [dik(10, 14, 196, 26, '#ffe6a8', '#a86400', 1.8), cok([(206, 14), (240, 27), (206, 40)], '#f3d9b0', '#a86400'),
     cok([(229, 22.8), (240, 27), (229, 31.2)], KOYU, KOYU), dik(240, 14, 66, 26, DOLGU, KK, 1.8, 6),
     olcu(10, 56, 240, 56), olcu(240, 56, 306, 56), yazi(125, 78, kalem + ' dm', 15), yazi(273, 78, f'{silgi} mm', 15)]
ekle('Bir kalem ile bir silgi masanın üzerine şekildeki gibi uç uca konmuştur.', svg(316, 86, *g),
     'İkisinin toplam uzunluğu kaç santimetredir?', sec('4,9', '14,35', '17,5', '36,4'),
     v(kalem) * 10 + Q(silgi, 10), '1,4 dm = 14 cm, 35 mm = 3,5 cm; 14 + 3,5 = 17,5 cm')

# ===== 9 duvar boyama (senaryo) =====
mavi, sari = Q(2, 5), Q(1, 4)
g = [dik(20, 8, 240, 96, '#fff', KK, 2)]
for i in range(1, 6):
    g.append(cz(20, 8 + i * 16, 260, 8 + i * 16, '#c4dfe3', 1))
g += [dik(276, 26, 34, 14, '#5fbccb', KK, 1.6, 4), cz(293, 40, 293, 56, KK, 3), cz(293, 56, 280, 56, KK, 3), cz(280, 56, 280, 92, KK, 6),
      yazi(140, 62, 'duvar', 15)]
ekle(f'Okul duvarının önce {k(2,5)}’si maviye, sonra {k(1,4)}’i sarıya boyanmıştır. Boyanan bölümler üst üste gelmemiştir.',
     svg(316, 112, *g), 'Duvarın kaçta kaçı henüz boyanmamıştır?',
     [(k(a, b), Q(a, b)) for a, b in ((7, 20), (13, 20), (2, 3), (7, 9))], 1 - mavi - sari,
     f'1 − ({k(8,20)} + {k(5,20)}) = {k(7,20)}', senaryo=True)

# ===== 10 kurdele =====
tam, kes = 4 + Q(1, 4), 1 + Q(2, 3)
g = [dik(10, 30, 296, 26, '#ffe6a8', '#a86400', 1.8), cz(126, 14, 126, 68, KK, 2, True),
     yazi(68, 24, 'kesilen', 14), yazi(216, 24, 'kalan', 14)]
s10 = svg(316, 72, *g)
ekle(f'Uzunluğu 4{k(1,4)} m olan kurdelenin 1{k(2,3)} m’lik kısmı kesiliyor.', s10, 'Geriye kaç metre kurdele kalır?',
     [(f'{t}{k(a, b)}', t + Q(a, b)) for t, a, b in ((2, 5, 12), (2, 7, 12), (3, 5, 12), (5, 11, 12))], tam - kes,
     f'4{k(3,12)} − 1{k(8,12)} = 2{k(7,12)} m')

# ===== 11 bahçe: kesrin kesri =====
ekili, dom = Q(3, 4), Q(2, 5)
g = [dik(14, 8, 292, 108, ACIK, '#7a9a3a', 3, 8)]
for x, y in ((50, 40), (110, 82), (170, 38), (232, 86), (270, 44)):
    g.append(cz(x, y + 16, x, y, '#2f7d46', 2.4) + daire(x - 7, y + 4, 6, '#cfe8c4', '#2f7d46') + daire(x + 7, y + 2, 6, '#cfe8c4', '#2f7d46'))
ekle(f'Bir bahçenin {k(3,4)}’ü ekilmiştir. Ekilen bölümün <span style="white-space:nowrap">{k(2,5)}’sinde</span> domates yetiştirilmektedir.', svg(320, 124, *g),
     'Domates yetiştirilen bölüm, bahçenin tamamının kaçta kaçıdır?',
     [(k(a, b), Q(a, b)) for a, b in ((2, 15), (1, 5), (3, 10), (23, 20))], ekili * dom,
     f'{k(3,4)} × {k(2,5)} = {k(6,20)} = {k(3,10)}')

# ===== 12 1'den büyük kesirle çarpma =====
carp = [(3, 4), (8, 8), (11, 12), (10, 9)]
ekle('Aşağıdaki işlemlerin her birinde 36 sayısı bir kesirle çarpılıyor.', '', 'Hangisinin sonucu 36’dan büyüktür?',
     [(f'36 × {k(a, b)}', 36 * Q(a, b) > 36) for a, b in carp], True,
     f'Yalnız {k(10,9)} kesri 1’den büyüktür: 36 × {k(10,9)} = 40', sirali=False)

# ===== 13 limonata (senaryo) =====
toplam, bardak = 6, Q(3, 8)
g = [f'<path d="M36 10h96l-8 118q-2 10-12 10h-56q-10 0-12-10z" fill="#fff" stroke="{KK}" stroke-width="2"/>',
     f'<path d="M40 40h88l-6 88q-1 7-8 7h-60q-7 0-8-7z" fill="#ffe6a8"/>', yazi(84, 92, f'{toplam} L', 20),
     f'<path d="M206 62h50l-7 70h-36z" fill="#fff" stroke="{KK}" stroke-width="2"/>',
     '<path d="M209 82h44l-5 48h-34z" fill="#ffe6a8"/>', yazi(231, 36, '1 bardak:', 14), yazi(284, 92, 'L', 17),
     yazi(270, 84, '3', 15), cz(262, 88, 278, 88, KK, 1.8), yazi(270, 104, '8', 15)]
ekle(f'Sürahideki {toplam} litre limonatanın tamamı, her biri {k(3,8)} litre alan bardaklara doldurulacaktır.', svg(310, 146, *g),
     'Kaç bardak dolar?', [(str(x), x) for x in (16, 18, 24, 48)], toplam / bardak,
     f'6 ÷ {k(3,8)} = 6 × {k(8,3)} = 16', senaryo=True)

# ===== 14 kesir ÷ doğal sayı =====
kg, paket = Q(9, 10), 3
g = [f'<path d="M{x} 20h52l8 16v54q0 8-8 8h-52q-8 0-8-8v-54z" fill="#fff" stroke="{KK}" stroke-width="1.8"/>' + yazi(x + 26, 72, '?', 22)
     for x in (40, 130, 220)]
ekle(f'{k(9,10)} kilogram fındık, {paket} eş pakete eşit olarak paylaştırılıyor.', svg(320, 104, *g),
     'Bir pakette kaç kilogram fındık olur?',
     [(k(a, b), Q(a, b)) for a, b in ((1, 10), (3, 10), (27, 10), (10, 3))], kg / paket,
     f'{k(9,10)} ÷ 3 = {k(9,10)} × {k(1,3)} = {k(3,10)}')

# ===== 15 market (senaryo) =====
para, peynir, zeytin = 200, '63,75', '48,5'
g = [dik(70, 4, 180, 118, '#fff', KK, 1.8, 6), yazi(160, 27, 'MARKET FİŞİ', 14), cz(84, 38, 236, 38, KK, 1.2, True)]
for y, ad, f in ((60, 'Peynir', peynir + ' TL'), (84, 'Zeytin', zeytin + ' TL')):
    g.append(yazi(86, y, ad, 14, KOYU, 'start') + yazi(234, y, f, 14, KOYU, 'end'))
g.append(cz(84, 96, 236, 96, KK, 1.2, True) + yazi(86, 114, 'Toplam', 14, KK, 'start') + yazi(234, 114, '?', 16, KK, 'end'))
ekle(f'Ayşe Hanım, fişi verilen alışveriş için kasaya {para} TL uzatıyor.', svg(320, 126, *g), 'Kaç lira para üstü alır?',
     sec('15,25', '77,75', '87,25', '87,75'), para - v(peynir) - v(zeytin),
     '63,75 + 48,50 = 112,25; 200 − 112,25 = 87,75 TL', senaryo=True)

# ===== 16 kumaş =====
metre, boy = '84,5', '2,4'
g = [dik(20, 22, 200, 56, DOLGU, KK, 1.8), f'<ellipse cx="220" cy="50" rx="14" ry="28" fill="{ACIK}" stroke="{KK}" stroke-width="1.8"/>',
     daire(220, 50, 5, KK), dik(236, 30, 76, 40, '#fff', '#a86400', 1.8, 6), yazi(274, 47, metre + ' TL', 13), yazi(274, 64, '(1 metre)', 11),
     yazi(115, 56, 'kumaş', 15)]
ekle(f'Metresi {metre} TL olan kumaştan {boy} metre alınıyor.', svg(320, 84, *g), 'Kaç lira ödenir?',
     sec('20,28', '86,9', '202,8', '2028'), v(metre) * v(boy), '845 × 24 = 20 280; iki ondalık basamak: 202,80 TL')

# ===== 17 tel =====
tel, par = '13,5', '0,45'
g = [f'<path d="M14 40' + ''.join(f'q14 {-18} 28 0t28 0' for _ in range(4)) + f'" fill="none" stroke="{KK}" stroke-width="3"/>',
     yazi(126, 70, tel + ' m tel', 15), dik(262, 30, 46, 20, 'none', '#7fb3bd', 1, 4), cz(266, 40, 304, 40, KK, 3),
     yazi(285, 70, par + ' m', 15)]
ekle(f'{tel} m uzunluğundaki tel, her biri {par} m olan eş parçalara ayrılacaktır.', svg(320, 80, *g), 'Kaç parça elde edilir?',
     [(str(x), x) for x in (30, 33, 300, 3000)], v(tel) / v(par), '1350 ÷ 45 = 30 (iki sayı da 100 ile çarpıldı).')

# ===== 18 10, 100, 1000 =====
islemler = [('4,2 × 100', v('4,2') * 100), ('42 × 100', v(42) * 100), ('4200 ÷ 10', v(4200) / 10), ('0,42 × 1000', v('0,42') * 1000)]
farkli = [d for _, d in islemler if [e for _, e in islemler].count(d) == 1]
assert len(farkli) == 1
ekle('Aşağıda dört işlem verilmiştir.', '', 'Hangisinin sonucu diğer üçünden <u>farklıdır</u>?',
     islemler, farkli[0], '42 × 100 = 4200; diğer üç işlemin sonucu 420’dir.', sirali=False)

# ===== 19 indirim oranı (senaryo) =====
eski, yeni = 1250, 1000
g = [f'<path d="M92 22l34-14q18 14 36 0l34 14 26 50-24 12-10-18v72h-88v-72l-10 18-24-12z" fill="{DOLGU}" stroke="{KK}" stroke-width="2"/>',
     cz(144, 16, 144, 136, KK, 1.6), dik(232, 26, 86, 74, '#fff', '#a86400', 2, 8), yazi(275, 54, f'{eski} TL', 14),
     cz(246, 49, 304, 49, '#c0392b', 2), yazi(275, 86, f'{yeni} TL', 16, '#a86400')]
ekle('Mağazadaki bir montun eski ve indirimli fiyatı etiketinde yazılıdır.', svg(320, 142, *g), 'Montta yüzde kaç indirim yapılmıştır?',
     [(f'%{x}', x) for x in (20, 25, 75, 80)], (eski - yeni) / Q(eski, 100),
     'İndirim 250 TL; %1’i 12,5 TL; 250 ÷ 12,5 = 20, yani %20', senaryo=True)

# ===== 20 öğrenci sayısı (senaryo) =====
mevcut, kiz = 600, 45
g = [dik(20, 24, 130, 84, DOLGU, KK, 2, 4), cok([(12, 24), (85, 3), (158, 24)], ACIK), dik(70, 74, 30, 34, '#fff')]
g += [dik(x, y, 20, 16, '#fff', KK, 1.4) for x in (34, 75, 116) for y in (32, 54)]
g += [dik(170, 24, 136, 74, '#fff', KK, 1.8, 8), yazi(238, 52, f'{mevcut} öğrenci', 16), yazi(238, 80, f'kız: %{kiz}', 16, '#a86400')]
ekle('Bir okuldaki öğrenci sayısı ve kız öğrencilerin yüzdesi şekildeki panoda yazılıdır.', svg(316, 112, *g),
     'Bu okulda kaç erkek öğrenci vardır?', [(str(x), x) for x in (270, 300, 315, 330)], mevcut - Q(mevcut, 100) * kiz,
     '%1’i 6 öğrenci; kızlar 45 × 6 = 270; erkekler 600 − 270 = 330', senaryo=True)

# ---------- denetim ----------
# sütun dengesi için 3↔4 ve 17↔18 yer değiştirir
SORU[2], SORU[3] = SORU[3], SORU[2]
SORU[16], SORU[17] = SORU[17], SORU[16]
assert len(SORU) == 20
senaryolu = [i for i, z in enumerate(SORU, 1) if z['senaryo']]
assert 6 <= len(senaryolu) <= 7, senaryolu
anahtar = ''.join(z['harf'] for z in SORU)
assert Counter(anahtar) == Counter(A=5, B=5, C=5, D=5), (anahtar, Counter(anahtar))
assert not any(anahtar[i] == anahtar[i + 1] == anahtar[i + 2] for i in range(18)), anahtar


# ---------- sayfa ----------
def soru(n, z):
    k_ = 2 if n in (12, 17) else 4
    alt = {1: 10, 2: 10, 3: 10, 4: 16, 5: 16, 6: 16, 7: 8, 8: 8, 9: 8, 10: 8, 11: 56, 12: 56, 13: 40,
           14: 20, 15: 20, 16: 20, 17: 20}.get(n, 56)
    return (f'<div class="soru" style="padding-bottom:{alt}px"><span class="no">{n}</span><p>{z["metin"]}</p>{z["sekil"]}<p>{z["sor"]}</p>'
            f'<div class="siklar" style="grid-template-columns:repeat({k_},1fr)">'
            + ''.join(f'<div class="sik"><b>{h})</b> {o}</div>' for h, o in zip('ABCD', z['sik'])) + '</div></div>')


KIR = (4, 7, 11, 14, 18)
sorular = ''.join(('<div style="break-after:column"></div>' if i in KIR else '') + soru(i, z) for i, z in enumerate(SORU, 1))
tablo = ('<table class="anahtar">' + ''.join(
    '<tr>' + ''.join(f'<th>{i + j + 1}</th>' for j in range(10)) + '</tr><tr>'
    + ''.join(f'<td>{SORU[i + j]["harf"]}</td>' for j in range(10)) + '</tr>' for i in (0, 10)) + '</table>')
cozumler = ''.join(f'<div class="cozum"><b>{i}.</b> {z["cozum"]}</div>' for i, z in enumerate(SORU, 1))

CSS = TEMALAR['lgs'] + '''
.serit{background:var(--mz1);border-left-color:var(--mavi)}
.sorular{column-rule-color:#c4e3e8;font-size:13.5px;line-height:1.45;height:auto}
.soru{margin:0;padding-bottom:18px}.soru p{margin:0 0 6px}
.soru svg{display:block;margin:6px auto 9px}
.siklar{margin-top:8px;gap:8px 6px;font-size:14.5px}
.sik{white-space:nowrap}
.baslik-kutusu h1{font-size:19px;line-height:25px}
.sik .frac{font-size:.95em}
sup{font-size:.74em}
.ifade{text-align:center;font-size:19px;font-weight:700;color:var(--lacivert);background:var(--mz1);border:1px solid var(--kenar);border-radius:9px;padding:13px 6px;margin:6px 0 9px}
.anahtar{width:calc(100% - 2px)!important}.anahtar th,.anahtar td{border-color:#8fc6cf}
.cozumler{font-size:12.8px;line-height:19px}.cozum{margin-bottom:9px}
body>.serit,body>.bolum,.baslik-kutusu{margin-right:2px}
'''
H = ('<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8">'
     '<meta name="ust-yazi" content="6. Sınıf Matematik • Kesirler ve Ondalık Gösterim"><meta name="tema" content="lgs">'
     f'<meta name="qr" content="https://pdf.mustafaktoriyel.com/k/{PID}/">'
     f'<link rel="stylesheet" href="../sablon.css"><title>Kesirler ve Ondalık Gösterim – Yeni Nesil Test</title><style>{CSS}</style></head><body>'
     '<div class="baslik-kutusu"><img class="logo-tam" src="../logo-tam.png" alt="mustafaktoriyel"><div><h1>6. Sınıf Matematik<br>'
     'Kesirler ve Ondalık Gösterim<br>Yeni Nesil Test</h1><div class="alt">Ondalık gösterim&nbsp;• Uzunluk&nbsp;• '
     'Kesirlerle işlemler&nbsp;• Yüzde</div></div></div>'
     '<div class="bilgi"><span class="a">Adı Soyadı:</span><span class="b">Sınıf:</span><span class="c">No:</span><span class="d">Süre: 40 dk</span></div>'
     '<div class="serit">Bu test <b>20 sorudan</b> oluşmaktadır. Her sorunun yalnızca bir doğru cevabı vardır. '
     'Önce <b>Kesirler ve Ondalık Gösterim Konu Özetini</b> gözden geçirmen önerilir.</div>'
     f'<div class="bolum">KESİRLER VE ONDALIK GÖSTERİM <span class="t">(Sorular 1–20)</span></div><div class="sorular">{sorular}</div>'
     f'<div style="break-before:page"></div><div class="bolum">CEVAP ANAHTARI</div>{tablo}'
     f'<div class="bolum">KISA ÇÖZÜMLER</div><div class="cozumler">{cozumler}</div></body></html>')
with open(os.path.join(D, 'test.html'), 'w', encoding='utf-8') as f:
    f.write(H)
print(anahtar, 'senaryolu:', senaryolu)
