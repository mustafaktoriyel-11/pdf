"""7. Sınıf İstatistiksel Araştırma Süreci yeni nesil test (20 soru). Kullanım: python3 uret.py  ->  test.html
Her cevap sorunun verilerinden yeniden hesaplanır; dört şıktan yalnız birinin doğru olduğu assert ile denetlenir."""
import os, sys
from collections import Counter
from fractions import Fraction as Q
from statistics import median
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.dont_write_bytecode = True
from ayt_ozet import TEMALAR

PID = '7-sinif-istatistik-yeni-nesil-test'
K, KK, DOLGU, ACIK, KOYU, A, AA = '#007A91', '#00525F', '#d4eef2', '#ecf9fb', '#222', '#a86400', '#ffe6a8'

# ---------- SVG ----------
def svg(w, h, *g):
    assert w <= 322
    return f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}">{"".join(g)}</svg>'


def yazi(x, y, m, boy=15, renk=KK, hiza='middle'):
    return (f'<text x="{x:g}" y="{y:g}" text-anchor="{hiza}" font-family="DejaVu Sans" font-size="{boy}" '
            f'font-weight="700" fill="{renk}">{m}</text>')


def us(a, n, boy):
    n = str(n).replace('-', '−')
    return f'{a}<tspan dy="{-boy * .42:g}" font-size="{boy * .72:g}">{n}</tspan><tspan dy="{boy * .42:g}">&#8203;</tspan>'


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



def ort(v):
    return Q(sum(v), len(v))


def oms(v):
    m = ort(v)
    return sum(abs(x - m) for x in v) / len(v)


def kart(x, y, w, h, *satir, boy=14):
    g = dik(x, y, w, h, '#fff', KK, 1.8, 9)
    for i, m in enumerate(satir):
        g += yazi(x + w / 2, y + h / 2 + 5 + (i - (len(satir) - 1) / 2) * 18, m, boy)
    return g


def metin_sik(liste, dogru_mu):
    """metin şıkları: (yazı, doğru mu)."""
    return [(m, d) for m, d in zip(liste, dogru_mu)]


def nokta_graf(say, etiket, x0=None, alt=None):
    v = list(say)
    n = max(say.values())
    h = n * 19 + 56
    adim = 270 / (len(v) - 1)
    g = [cz(12, h - 42, 310, h - 42, KOYU, 1.6)]
    for i, k in enumerate(v):
        x = 26 + i * adim
        g.append(cz(x, h - 46, x, h - 38, KOYU, 1.4) + yazi(x, h - 22, str(k), 13, KOYU))
        g += [daire(x, h - 52 - j * 19, 7.5, K) for j in range(say[k])]
    g.append(yazi(161, h - 3, etiket, 12.5))
    return svg(320, h, *g)


def cizgi_graf(adlar, deger, ust, adim, baslik, ek=0):
    X = lambda i: 58 + i * (248 / (len(adlar) - 1))
    T = 158 + ek
    Y = lambda v: T - v / ust * (132 + ek)
    g = [yazi(4, 12, baslik, 12, KK, 'start')]
    for v in range(0, ust + 1, adim):
        g.append(cz(42, Y(v), 314, Y(v), '#c4e3e8', 1) + yazi(37, Y(v) + 4, str(v), 11.5, KOYU, 'end'))
    g.append(cz(42, T, 314, T, KOYU, 1.6) + cz(42, T, 42, 20, KOYU, 1.6))
    g.append(f'<polyline points="{" ".join(f"{X(i):g},{Y(v):g}" for i, v in enumerate(deger))}" fill="none" stroke="{K}" stroke-width="2.6"/>')
    for i, (a, v) in enumerate(zip(adlar, deger)):
        assert v <= ust
        g.append(daire(X(i), Y(v), 4.5, K) + yazi(X(i), T + 18, a, 11.5, KOYU))
    return svg(320, T + 24, *g)


def tablo_(satirlar):
    return ('<table class="veri">' + ''.join('<tr>' + ''.join(f'<{"th" if j == 0 else "td"}>{h}</{"th" if j == 0 else "td"}>' for j, h in enumerate(s)) + '</tr>' for s in satirlar) + '</table>')


UZUN = (1, 3, 4, 12, 16, 17, 19, 20)
IKILI = (2, 13)

# ===== 1 karşılaştırma sorusu =====
s1 = ['“Sınıfımızdaki öğrenciler günde kaç dakika yürüyor?”', '“Spor yapanlar ile yapmayanların günlük adım sayıları farklı mı?”',
      '“Okulumuz hangi yıl açıldı?”', '“Kardeşim bugün kaç adım attı?”']
iki_grup = [False, True, False, False]
ekle('Bir araştırmacı <u>iki grubu karşılaştıran</u> bir istatistiksel araştırma sorusu yazmak istiyor.', '', 'Aşağıdakilerden hangisini seçmelidir?',
     metin_sik(s1, iki_grup), True, 'Yalnız B’de iki grup (spor yapan / yapmayan) ve değişen veriler var.', sirali=False)

# ===== 2 sürekli veri =====
kartlar = [('K', 'Bavulların', 'kütlesi', 'surekli'), ('L', 'Yolcuların', 'gittiği şehir', 'kategorik'), ('M', 'Uçuşların', 'süresi', 'surekli'), ('N', 'Uçaktaki', 'koltuk sayısı', 'sayma')]
s2 = svg(316, 168, *[kart(4 + (i % 2) * 158, 4 + (i // 2) * 82, 150, 76, k[0] + ' kartı', k[1] + ' ' + k[2], boy=10.5) for i, k in enumerate(kartlar)])
surekli = {k[0] for k in kartlar if k[3] == 'surekli'}
ss = ['K ve L', 'L ve N', 'K ve M', 'M ve N']
ekle('Bir havalimanında dört farklı veri toplanıyor.', s2, 'Hangi kartlardaki veriler <u>sürekli</u> nicel veridir?',
     [(m, set(m.split(' ve ')) == surekli) for m in ss], True,
     'Kütle ve süre ölçülür (sürekli). Şehir kategorik; koltuk sayısı sayılır.', sirali=False)

# ===== 3 örneklem (senaryo) =====
def insan(x, y, dolgu):
    return daire(x, y, 6, dolgu) + f'<path d="M{x - 9} {y + 22}q0 -15 9 -15q9 0 9 15z" fill="{dolgu}" stroke="{KK}" stroke-width="1.4"/>'


s3 = svg(300, 62, *[insan(30 + i * 34, 14 + (i % 2) * 8, DOLGU if i % 3 else AA) for i in range(8)])
yontem = [('Yalnız sabah parkta koşanlara sorulsun.', False), ('Yalnız parkın yanındaki sitede oturanlara sorulsun.', False),
          ('Yalnız parka hiç gitmeyenlere sorulsun.', False), ('Her mahalleden rastgele seçilen kişilere sorulsun.', True)]
ekle('Belediye, ilçede yaşayanların yeni parkta ne istediğini öğrenmek istiyor. Herkese soramayacağı için bir örneklem seçecek.', s3,
     'İlçeyi en iyi temsil eden seçim hangisidir?', yontem, True, 'Evrenin her kesimine seçilme şansı veren yöntem D’dir.', senaryo=True, sirali=False)

# ===== 4 veri toplama (senaryo) =====
s4 = svg(240, 96, cz(20, 82, 220, 82, KOYU, 1.6), dik(96, 56, 48, 26, AA), cz(120, 56, 120, 22, KK, 3),
         f'<path d="M120 36q-26 -16 -34 0q18 14 34 0M120 26q26 -16 34 0q-18 14 -34 0" fill="{DOLGU}" stroke="{KK}" stroke-width="1.6"/>')
yol = [('Her sabah aynı saatte boyunu cetvelle ölçüp yazmak', True), ('Arkadaşlarına fasulyenin boyunu tahmin ettirmek', False),
       ('Deneyin son günü boyunu bir kez ölçmek', False), ('Başka bir okulun eski deney sonuçlarını yazmak', False)]
ekle('Nehir, sınıfta yetiştirdiği fasulyenin boyunun 10 gün boyunca <u>nasıl değiştiğini</u> araştırıyor.', s4,
     'Verileri nasıl toplamalıdır?', yol, True, 'Değişimi görmek için kendi bitkisini düzenli aralıklarla ölçmelidir.', senaryo=True, sirali=False)

# ===== 5 nokta grafiği: sıfırlar çıkınca ortanca =====
kit = {0: 5, 1: 2, 2: 2, 3: 3, 4: 2}
alan = [k for k, n in kit.items() for _ in range(n) if k > 0]
ekle('Bir grup öğrencinin bir ayda kütüphaneden aldığı kitap sayıları grafikte gösterilmiştir.', nokta_graf(kit, 'Alınan kitap sayısı'),
     'Yalnız kitap alan öğrenciler düşünülürse ortanca kaç olur?',
     [('1,5', Q(3, 2)), ('2', Q(2)), ('3', Q(3)), ('4', Q(4))], Q(median(alan)),
     f'0’lar çıkınca: 1, 1, 2, 2, 3, 3, 3, 4, 4 → ortadaki (5.) değer {median(alan)}.')

# ===== 6 açıklık ve tepe değer =====
yar = {5: 1, 6: 2, 7: 2, 8: 4, 9: 3, 10: 2}
L = [k for k, n in yar.items() for _ in range(n)]
tepe = Counter(L).most_common(1)[0][0]
ekle('Bir bilgi yarışmasında yarışmacıların doğru cevap sayıları grafikte verilmiştir.', nokta_graf(yar, 'Doğru cevap sayısı'),
     'Bu verilerin tepe değeri, açıklığından kaç fazladır?', [('2', 2), ('3', 3), ('4', 4), ('5', 5)], tepe - (max(L) - min(L)),
     f'Tepe değer {tepe}, açıklık 10 − 5 = 5; fark 3.')

# ===== 7 depoya su ekleme =====
gun = ['Pzt', 'Sal', 'Çar', 'Per', 'Cum', 'Cmt']
depo = [900, 800, 550, 600, 450, 400]
eklenen = 250
ekle('Bir su deposundaki su miktarı her akşam ölçülüp grafiğe işlenmiştir.', cizgi_graf(gun, depo, 1000, 100, 'Su (L)'),
     f'Çarşamba–perşembe arasında depoya {eklenen} L su eklenmiştir. Bu arada kaç litre su kullanılmıştır?',
     [(str(x), x) for x in (200, 250, 300, 350)], depo[2] + eklenen - depo[3],
     'Kullanım olmasa 550 + 250 = 800 L olurdu. 800 − 600 = 200 L')

# ===== 8 ortalamanın üstündeki günler (senaryo) =====
gunler = ['Pzt', 'Sal', 'Çar', 'Per', 'Cum', 'Cmt', 'Paz']
simit = [20, 55, 60, 55, 30, 55, 75]
ekle('Bir simitçi bir hafta boyunca sattığı simit sayılarını grafikte göstermiştir.', cizgi_graf(gunler, simit, 80, 10, 'Simit sayısı'),
     'Kaç gün, günlük ortalama satıştan fazla simit satmıştır?', [('2', 2), ('3', 3), ('4', 4), ('5', 5)],
     sum(1 for x in simit if x > ort(simit)), f'Ortalama 350 ÷ 7 = 50. 50’den fazla: 55, 60, 55, 55, 75 → 5 gün.', senaryo=True)

# ===== 9 ortalama ile ortanca farkı =====
km = [5, 9, 7, 18, 6]
ekle('Ece’nin beş gün boyunca bisikletle gittiği yol tabloda verilmiştir.',
     tablo_([['Gün', '1', '2', '3', '4', '5'], ['Yol (km)'] + [str(x) for x in km]]),
     'Günlük yolların ortalaması, ortancasından kaç kilometre fazladır?', [(str(x), x) for x in (1, 2, 3, 4)], ort(km) - median(km),
     'Ortalama 45 ÷ 5 = 9; sıralı: 5, 6, 7, 9, 18 → ortanca 7; fark 2.')

# ===== 10 eksik veri (senaryo) =====
nt = [70, 85, 75, 90]
s10 = svg(320, 68, *[kart(4 + i * 63, 6, 57, 56, f'{i + 1}. sınav', str(n) if n else '?', boy=12) for i, n in enumerate(nt + [0])])
hedef = 82
ekle(f'Deniz’in ilk dört sınav notu kartlarda yazılıdır. Deniz, beş sınavın ortalamasının {hedef} olmasını istiyor.', s10,
     '5. sınavdan kaç almalıdır?', [('82', 82), ('86', 86), ('90', 90), ('94', 94)], 5 * hedef - sum(nt),
     f'Toplam 5 × 82 = 410 olmalı. 410 − 320 = 90', senaryo=True)

# ===== 11 ortancadan kapalı kartı bulma =====
acik = [2, 3, 4, None, 7, 9]
s11 = svg(318, 52, *[dik(6 + i * 52, 6, 44, 40, DOLGU if t else AA, KK, 1.8, 6) + yazi(28 + i * 52, 33, str(t or '?'), 18) for i, t in enumerate(acik)])
uygun = [x for x in [Q(n, 2) for n in range(8, 15)] if median([2, 3, 4, x, 7, 9]) == Q(9, 2)]
assert len(uygun) == 1
ekle('Altı kargo paketinin kaç günde teslim edildiği kartlara küçükten büyüğe dizilmiştir. Kartlardan biri kapalıdır.', s11,
     'Teslim sürelerinin ortancası 4,5 gün ise kapalı kartta kaç yazar?',
     [('3,5', Q(7, 2)), ('4', Q(4)), ('4,5', Q(9, 2)), ('5', Q(5))], uygun[0],
     'Ortanca, 3. ve 4. kartın ortalamasıdır: (4 + ?) ÷ 2 = 4,5 → ? = 5')

# ===== 12 kategorik veride tepe değer =====
hay = {'Kedi': 9, 'Kuş': 6, 'Balık': 4, 'Yok': 5}
mod = max(hay, key=hay.get)
ifade = [('Verilerin tepe değeri 9’dur.', False), ('Verilerin tepe değeri “kedi”dir.', mod == 'Kedi'),
         ('Verilerin ortalaması “kuş”tur.', False), ('Verilerin ortancası “balık”tır.', False)]
ekle('Bir sınıftaki öğrencilerin evde besledikleri hayvan sorulmuş, cevaplar tabloya yazılmıştır.',
     tablo_([['Hayvan'] + list(hay), ['Öğrenci'] + [str(x) for x in hay.values()]]), 'Aşağıdakilerden hangisi doğrudur?',
     ifade, True, 'Tepe değer en çok verilen cevaptır (kedi); 9 onun sayısıdır. Kategorik veride ortalama, ortanca aranmaz.', sirali=False)

# ===== 13 aykırı değer =====
once = [20, 25, 25, 30, 35]
sonra = once + [200]
s13 = svg(318, 62, *[kart(4 + i * 53, 4, 46, 54, f'{i + 1}.', str(t), boy=13) for i, t in enumerate(sonra)])
fark = {'Ortalama': abs(ort(sonra) - ort(once)), 'Ortanca': abs(median(sonra) - median(once)),
        'Tepe değer': abs(Counter(sonra).most_common(1)[0][0] - Counter(once).most_common(1)[0][0])}
ekle('Kaan’ın altı hafta boyunca kumbarasına attığı paralar (TL) kartlarda sırayla yazılıdır.', s13,
     'Altıncı haftanın eklenmesi aşağıdakilerden hangisini <u>en çok</u> değiştirir?',
     [(m, m) for m in ('Ortalama', 'Ortanca', 'Tepe değer')] + [('Hiçbiri değişmez', 'yok')], max(fark, key=fark.get),
     'Ortalama 27’den yaklaşık 56’ya çıkar; ortanca 25 → 27,5; tepe değer 25 kalır.', sirali=False)

# ===== 14 en ağır çıkınca açıklık =====
bal = [248, 250, 257, 249, 251]


def kavanoz(x, m):
    return dik(x + 10, 6, 34, 10, AA, KK, 1.4, 3) + dik(x, 18, 54, 50, DOLGU, KK, 1.8, 10) + yazi(x + 27, 49, m, 14)


s14 = svg(320, 74, *[kavanoz(4 + i * 64, str(b)) for i, b in enumerate(bal)])
kalan = sorted(bal)[:-1]
ekle('Beş bal kavanozunun kütlesi (gram) üzerlerinde yazılıdır. En ağır kavanoz satılıyor.', s14,
     'Kalan kavanozların açıklığı, ilk açıklıktan kaç gram küçüktür?', [(str(x), x) for x in (3, 4, 6, 9)],
     (max(bal) - min(bal)) - (max(kalan) - min(kalan)), 'İlk açıklık 257 − 248 = 9; sonra 251 − 248 = 3; 9 − 3 = 6 g.')


# ===== 15 ortalama mutlak sapmadan eksik uzaklık =====
def yumurta(x, m):
    return f'<ellipse cx="{x}" cy="36" rx="27" ry="33" fill="#fff" stroke="{KK}" stroke-width="1.8"/>' + yazi(x, 42, m, 15)


uz = [5, 1, 2]
s15 = svg(316, 74, *[yumurta(44 + i * 76, m) for i, m in enumerate([f'{y} g' for y in uz] + ['?'])])
ekle('Dört yumurtanın her birinin kütlesinin ortalamaya uzaklığı şeklin içine yazılmış, biri silinmiştir.', s15,
     'Ortalama mutlak sapma 3 g ise silinen uzaklık kaç gramdır?', [(str(x), x) for x in (3, 4, 5, 6)], 4 * 3 - sum(uz),
     'Uzaklıkların toplamı 4 × 3 = 12; 12 − (5 + 1 + 2) = 4')

# ===== 16 iki oyuncu (senaryo) =====
oy = {'K': (18, 7), 'L': (16, 2)}
s16 = tablo_([['Oyuncu', 'K', 'L'], ['Ortalama (sayı)'] + [str(v[0]) for v in oy.values()], ['Ort. mutlak sapma (sayı)'] + [str(v[1]) for v in oy.values()]])
c16 = [('L daha çok sayı atar; çünkü sapması küçüktür.', oy['L'][0] > oy['K'][0]),
       ('K’nin sayıları birbirine daha yakındır; çünkü ortalaması büyüktür.', oy['K'][1] < oy['L'][1]),
       ('İki oyuncu aynı derecede tutarlıdır.', oy['K'][1] == oy['L'][1]),
       ('K’nin ortalaması daha yüksek, L ise daha tutarlıdır.', oy['K'][0] > oy['L'][0] and oy['L'][1] < oy['K'][1])]
ekle('Bir antrenör, iki basketbolcunun son maçlarda attığı sayıları inceleyip tabloyu hazırlıyor.', s16,
     'Tabloya göre hangisi doğrudur?', c16, True,
     'Ortalama başarı düzeyini (18 &gt; 16), sapma tutarlılığı gösterir (2 &lt; 7).', senaryo=True, sirali=False)

# ===== 17 iki grup nokta grafiği (senaryo) =====
gc, gd = [3, 4, 5, 5, 5, 6, 7], [1, 3, 5, 6, 8, 9, 10]


def cift(a, b):
    g = []
    for y, ad, v, renk in ((74, '7-C', a, K), (170, '7-D', b, A)):
        g.append(yazi(4, y - 40, ad, 14, renk, 'start') + cz(12, y, 310, y, KOYU, 1.6))
        for t in range(0, 11):
            x = 22 + t * 28
            g.append(cz(x, y - 4, x, y + 4, KOYU, 1.3) + yazi(x, y + 19, str(t), 12, KOYU))
        s = Counter()
        for t in v:
            g.append(daire(22 + t * 28, y - 12 - s[t] * 18, 7, renk, renk))
            s[t] += 1
    g.append(yazi(161, 208, 'Toplanan atık (kg)', 12.5))
    return svg(320, 212, *g)


R = lambda v: max(v) - min(v)
c17 = [('İki sınıfın ortalamaları eşittir.', ort(gc) == ort(gd)), ('7-C’nin açıklığı 7-D’ninkinden büyüktür.', R(gc) > R(gd)),
       ('7-D’nin hem ortalaması hem açıklığı daha büyüktür.', ort(gd) > ort(gc) and R(gd) > R(gc)), ('İki sınıfın ortancaları eşittir.', median(gc) == median(gd))]
ekle('Geri dönüşüm kampanyasında iki sınıftan yedişer öğrencinin topladığı atık miktarları gösterilmiştir.', cift(gc, gd),
     'Grafiklere göre hangisi doğrudur?', c17, True, '7-C: ortalama 5, açıklık 4. 7-D: ortalama 6, açıklık 9.', senaryo=True, sirali=False)

# ===== 18 kişi ayrılınca ortalama =====
kisi, ortalama, giden = 6, 13, 18
s18 = svg(316, 118, *[insan(98 + (i % 3) * 60, 12 + (i // 3) * 52, AA if i == 5 else DOLGU) for i in range(6)], yazi(274, 80, f'{giden} yaşında', 12, A))
ekle(f'Bir korodaki {kisi} kişinin yaş ortalaması {ortalama}’tür. {giden} yaşındaki üye korodan ayrılıyor.', s18,
     'Kalanların yaş ortalaması kaç olur?', [('12', 12), ('13', 13), ('14', 14), ('15', 15)], Q(kisi * ortalama - giden, kisi - 1),
     '6 × 13 = 78; 78 − 18 = 60; 60 ÷ 5 = 12')

# ===== 19 eşit olmayan eksen aralıkları (senaryo) =====
yil = ['2023', '2024', '2025', '2026']
uye = [10, 20, 40, 80]
isaret = [0] + uye
Y = lambda v: 148 - isaret.index(v) * 30
g = [yazi(4, 12, 'Üye sayısı', 12, KK, 'start')]
for v in isaret:
    g.append(cz(48, Y(v), 310, Y(v), '#c4e3e8', 1) + yazi(42, Y(v) + 4, str(v), 11.5, KOYU, 'end'))
g.append(cz(48, 148, 310, 148, KOYU, 1.6) + cz(48, 148, 48, 22, KOYU, 1.6))
for i, (ad, v) in enumerate(zip(yil, uye)):
    g.append(dik(66 + i * 62, Y(v), 36, 148 - Y(v), DOLGU) + yazi(84 + i * 62, 166, ad, 12, KOYU))
s19 = svg(320, 172, *g)
artis = [b - a for a, b in zip(uye, uye[1:])]
c19 = [('Üye sayısı her yıl aynı miktarda artmıştır.', len(set(artis)) == 1),
       ('2026’daki üye sayısı, 2023’tekinin 4 katıdır.', uye[-1] == 4 * uye[0]),
       ('Grafik doğru çizilmiştir; her yıl 10 üye artmıştır.', artis == [10, 10, 10]),
       ('Artışlar eşit değildir; eksen aralıkları yüzünden eşit görünür.', len(set(artis)) > 1)]
ekle('Bir tiyatro kulübü, dört yıldaki üye sayısını aşağıdaki grafikle duyurmuştur.', s19, 'Aşağıdakilerden hangisi doğrudur?',
     c19, True, 'Artışlar 10, 20, 40. Eksende eşit boylu aralıklar farklı miktarları gösteriyor.', senaryo=True, sirali=False)

# ===== 20 yorumu denetleme =====
ay = ['Oca', 'Şub', 'Mar', 'Nis', 'May']
zy = [300, 450, 400, 500, 600]
c20 = [('Yanlış; şubattan marta ziyaretçi azalmıştır.', zy[2] < zy[1]), ('Doğru; mayıs, ocağın 2 katıdır.', zy[4] == 2 * zy[0] and all(b > a for a, b in zip(zy, zy[1:]))),
       ('Yanlış; mayıstaki sayı ocaktakinden azdır.', zy[4] < zy[0]), ('Doğru; en büyük değer son aydadır.', all(b > a for a, b in zip(zy, zy[1:])))]
ekle('Bir müzenin aylık ziyaretçi sayıları grafikte verilmiştir. Bir görevli “Ziyaretçi sayısı her ay arttı.” diyor.',
     cizgi_graf(ay, zy, 700, 100, 'Ziyaretçi', 80), 'Bu söz için hangisi doğrudur?', c20, True,
     'Şubat 450, mart 400: bir ayda azalma var. Başta ve sonda artış olması “her ay” demeye yetmez.', sirali=False)

# sütunlar dolsun diye soru sırası
for i, z in enumerate(SORU, 1):
    z['ilk'] = i
SORU[:] = [SORU[i - 1] for i in (1, 2, 3, 4, 5, 6, 9, 7, 8, 11, 10, 12, 16, 14, 15, 13, 17, 19, 18, 20)]

# ---------- denetim ----------
assert len(SORU) == 20
senaryolu = [i for i, z in enumerate(SORU, 1) if z['senaryo']]
assert 6 <= len(senaryolu) <= 7, senaryolu
anahtar = ''.join(z['harf'] for z in SORU)
assert Counter(anahtar) == Counter(A=5, B=5, C=5, D=5), Counter(anahtar)
assert not any(anahtar[i] == anahtar[i + 1] == anahtar[i + 2] for i in range(18)), anahtar


# ---------- sayfa ----------
def soru(n, z):
    k = 1 if z['ilk'] in UZUN else (2 if z['ilk'] in IKILI else 4)
    return (f'<div class="soru"><span class="no">{n}</span><p>{z["metin"]}</p>{z["sekil"]}<p>{z["sor"]}</p>'
            f'<div class="siklar{" u" if k == 1 else ""}" style="grid-template-columns:repeat({k},1fr)">'
            + ''.join(f'<div class="sik"><b>{h})</b> {o}</div>' for h, o in zip('ABCD', z['sik'])) + '</div></div>')


KIR = (3, 5, 8, 11, 14, 17, 19)
sorular = ''.join(('<div style="break-after:column"></div>' if i in KIR else '') + soru(i, z) for i, z in enumerate(SORU, 1))
tablo = ('<table class="anahtar">' + ''.join(
    '<tr>' + ''.join(f'<th>{i + j + 1}</th>' for j in range(10)) + '</tr><tr>'
    + ''.join(f'<td>{SORU[i + j]["harf"]}</td>' for j in range(10)) + '</tr>' for i in (0, 10)) + '</table>')
cozumler = ''.join(f'<div class="cozum"><b>{i}.</b> {z["cozum"]}</div>' for i, z in enumerate(SORU, 1))

CSS = TEMALAR['lgs'] + '''
.serit{background:var(--mz1);border-left-color:var(--mavi)}
.sorular{column-rule-color:#c4e3e8;font-size:13.5px;line-height:1.45;height:auto}
.soru{margin:0;padding-bottom:22px}.soru p{margin:0 0 6px}
.soru svg{display:block;margin:6px auto 9px}
.siklar{margin-top:8px;gap:8px 6px;font-size:14.5px}
.sik{white-space:nowrap}.siklar.u .sik{white-space:normal;padding-left:20px;text-indent:-20px;line-height:1.35}
.us{white-space:nowrap}
sup{font-size:.74em}
.ifade{text-align:center;font-size:19px;font-weight:700;color:var(--lacivert);background:var(--mz1);border:1px solid var(--kenar);border-radius:9px;padding:13px 6px;margin:6px 0 9px}
.anahtar{width:calc(100% - 2px)!important}.anahtar th,.anahtar td{border-color:#8fc6cf}
.cozumler{font-size:12.8px;line-height:19px}.cozum{margin-bottom:9px}
body>.serit,body>.bolum,.baslik-kutusu{margin-right:2px}
table.veri{border-collapse:collapse;margin:6px auto 9px;font-size:13.5px;text-align:center}
table.veri td,table.veri th{border:1px solid #8fc6cf;padding:4px 8px}table.veri th{background:var(--mz2);color:var(--lacivert)}
'''
H = ('<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8">'
     '<meta name="ust-yazi" content="7. Sınıf Matematik • İstatistiksel Araştırma"><meta name="tema" content="lgs">'
     f'<meta name="qr" content="https://pdf.mustafaktoriyel.com/k/{PID}/">'
     f'<link rel="stylesheet" href="../sablon.css"><title>İstatistiksel Araştırma – Yeni Nesil Test</title><style>{CSS}</style></head><body>'
     '<div class="baslik-kutusu"><img class="logo-tam" src="../logo-tam.png" alt="mustafaktoriyel"><div><h1>7. Sınıf Matematik<br>'
     'İstatistik – Yeni Nesil Test</h1><div class="alt">Araştırma sorusu&nbsp;• Veri türleri&nbsp;• Grafikler&nbsp;• '
     'Merkez ve yayılım&nbsp;• Yorumlama</div></div></div>'
     '<div class="bilgi"><span class="a">Adı Soyadı:</span><span class="b">Sınıf:</span><span class="c">No:</span><span class="d">Süre: 40 dk</span></div>'
     '<div class="serit">Bu test <b>20 sorudan</b> oluşmaktadır. Her sorunun yalnızca bir doğru cevabı vardır. '
     'Önce <b>İstatistiksel Araştırma Konu Özetini</b> gözden geçirmen önerilir.</div>'
     f'<div class="bolum">İSTATİSTİKSEL ARAŞTIRMA SÜRECİ <span class="t">(Sorular 1–20)</span></div><div class="sorular">{sorular}</div>'
     f'<div style="break-before:page"></div><div class="bolum">CEVAP ANAHTARI</div>{tablo}'
     f'<div class="bolum">KISA ÇÖZÜMLER</div><div class="cozumler">{cozumler}</div></body></html>')
with open(os.path.join(D, 'test.html'), 'w', encoding='utf-8') as f:
    f.write(H)
print(anahtar, 'senaryolu:', senaryolu)
