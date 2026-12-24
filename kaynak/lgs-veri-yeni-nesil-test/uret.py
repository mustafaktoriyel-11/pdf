"""8. Sınıf (LGS) Veri Analizi yeni nesil test (20 soru, 4 şık). Kullanım: python3 uret.py  ->  test.html
Her cevap sorunun grafiğine verilen verilerden kodla hesaplanır; dört şıktan yalnız birinin doğru olduğu assert ile denetlenir."""
import os, sys
from collections import Counter
from fractions import Fraction as Q
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.path.insert(0, os.path.join(D, '..', 'lgs-veri-konu-ozeti'))
sys.dont_write_bytecode = True
from ayt_ozet import TEMALAR
from grafik import K, KK, AMBER, AK, MOR, KOYU, SOLUK, STIL, yazi, cz, dik, cubuk, anahtar, sutun, cizgi, pasta, dik_aci

PID = 'lgs-veri-analizi-yeni-nesil-test'
LILA = '#ece6f6'


def svg(w, h, *g):
    assert w <= 322
    return f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}">{"".join(g)}</svg>'


def aci(n, toplam):
    a = Q(n * 360, toplam)
    assert a.denominator == 1
    return int(a)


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


# ===== 1 ölçeği verilmeyen sütun grafiği =====
birim = {'Elma': 3, 'Armut': 5, 'Ayva': 2, 'Nar': 4}
g = [cz(40, 150 - i * 24, 306, 150 - i * 24, '#cfe3e7', 1) for i in range(1, 6)]
for i, (ad, n) in enumerate(birim.items()):
    x = 58 + i * 64
    g += [cubuk(x, 150 - n * 24, 34, n * 24, 0), yazi(x + 17, 168, ad, 13, KOYU)]
g += [cz(40, 16, 40, 150, KOYU, 1.6), cz(40, 150, 306, 150, KOYU, 1.6), yazi(75, 70, '18', 16),
      yazi(34, 20, 'kasa', 11, SOLUK, 'end'), yazi(34, 154, '0', 12, KOYU, 'end')]
deger = Q(18, birim['Elma'])
ekle('Bir manavdaki kasalar grafikte gösterilmiştir. Eksendeki çizgiler eşit aralıklıdır ve elma kasası sayısı yazılmıştır.',
     svg(312, 176, *g), 'Manavda kaç kasa armut vardır?',
     [('20', 20), ('24', 24), ('30', 30), ('36', 36)], birim['Armut'] * deger,
     f'Elma 3 aralık = 18, 1 aralık = 6 kasa. Armut 5 aralık: 30')

# ===== 2 daire: kalan dilim yüzde =====
a1, a2 = 90, 162
s2 = svg(300, 196, pasta(150, 98, 82, [(a1, K, '', ''), (a2, AMBER, '162°', ''), (360 - a1 - a2, LILA, '?', '')], 16), dik_aci(150, 98, 13),
         yazi(214, 30, 'Masal', 13, KOYU, 'start'), yazi(132, 193, 'Roman', 13, KOYU, 'end'), yazi(72, 50, 'Şiir', 13, KOYU, 'end'))
ekle('Daire grafiği, bir kitaplıktaki kitapların türlerine göre dağılımını gösteriyor.', s2,
     'Şiir kitapları, tüm kitapların yüzde kaçıdır?',
     [('%25', 25), ('%30', 30), ('%35', 35), ('%40', 40)], Q((360 - a1 - a2) * 100, 360),
     '360° − 90° − 162° = 108°; 108/360 = %30')

# ===== 3 tabloya uyan çizgi grafiği =====
gun = ['Pt', 'Sa', 'Ça', 'Pe']
tablo_v = [4, 8, 6, 10]
s3 = svg(310, 66, dik(30, 6, 270, 27, '#c9ecf1', KK), dik(30, 33, 270, 27, '#fff', KK), cz(100, 6, 100, 60, KK),
         yazi(65, 25, 'Gün', 13), yazi(65, 52, 'Sayfa', 13),
         *[yazi(125 + i * 50, 25, a, 13) + yazi(125 + i * 50, 52, str(v), 15, KOYU) for i, (a, v) in enumerate(zip(gun, tablo_v))])


def mini_cizgi(v):
    return svg(140, 102, cizgi(24, 14, 112, 68, gun, [v], 10, 2, boy=11.5))


ss = [[4, 6, 8, 10], [4, 8, 10, 6], [6, 8, 4, 10], [4, 8, 6, 10]]
ekle('Tablo, Elif’in dört günde okuduğu sayfa sayılarını gösteriyor.', s3,
     'Bu tabloya ait çizgi grafiği aşağıdakilerden hangisidir?',
     [(mini_cizgi(v), v == tablo_v) for v in ss], True,
     'Noktalar sırasıyla 4, 8, 6, 10 olmalı: artış, azalış, artış.', sirali=False)

# ===== 4 iki yönlü yatay sütun =====
kulup = {'Satranç': (12, 16), 'Tiyatro': (18, 9), 'Gezi': (14, 15), 'Bilim': (10, 15)}
g = [dik(46, 6, 13, 13, K) + yazi(64, 17, 'Kız', 12.5, KOYU, 'start'), dik(236, 6, 13, 13, AMBER) + yazi(254, 17, 'Erkek', 12.5, KOYU, 'start')]
for i, (ad, (kz, er)) in enumerate(kulup.items()):
    y = 28 + i * 28
    g += [dik(121 - kz * 5, y, kz * 5, 24, K, KK), dik(191, y, er * 5, 24, AMBER, AK),
          yazi(116 - kz * 5, y + 17, str(kz), 12.5, KOYU, 'end'), yazi(196 + er * 5, y + 17, str(er), 12.5, KOYU, 'start'),
          yazi(156, y + 17, ad, 12.5)]
farklar = {a: abs(x - y) for a, (x, y) in kulup.items()}
enb = max(farklar, key=farklar.get)
assert list(farklar.values()).count(max(farklar.values())) == 1
ekle('Grafikte dört kulüpteki kız ve erkek öğrenci sayıları gösterilmiştir.', svg(312, 138, *g),
     'Kız ve erkek sayıları arasındaki fark hangi kulüpte en fazladır?',
     [(a, a) for a in kulup], enb, 'Farklar: 4, 9, 1, 5. En büyüğü Tiyatro’dadır.', sirali=False)

# ===== 5 kumbaradaki toplam (senaryo) =====
ay = ['Oca', 'Şub', 'Mar', 'Nis', 'May']
toplam = [40, 90, 110, 190, 220]
atilan = [b - a for a, b in zip([0] + toplam, toplam)]
s5 = svg(312, 188, cizgi(40, 26, 266, 136, ay, [toplam], 240, 40, 'Kumbaradaki para (TL)'))
tam = dict(zip(ay, atilan))
ekle('Ocak başında boş olan bir kumbaradan hiç para alınmıyor. Grafik, ay sonlarında kumbarada biriken parayı gösteriyor.', s5,
     'Kumbaraya en çok para hangi ayda atılmıştır?',
     [(u, a) for u, a in (('Ocak', 'Oca'), ('Şubat', 'Şub'), ('Nisan', 'Nis'), ('Mayıs', 'May'))], max(tam, key=tam.get),
     'Aylık atılan: 40, 50, 20, 80, 30 TL → Nisan', senaryo=True, sirali=False)

# ===== 6 açı farkından toplam =====
mavi, kirmizi = 150, 90
s6 = svg(300, 200, pasta(150, 100, 80, [(kirmizi, AMBER, '', 'Kırmızı'), (mavi, K, '150°', 'Mavi'), (120, LILA, '', 'Yeşil')], 14), dik_aci(150, 100, 13))
ekle('Grafik, öğrencilerin en sevdiği renkleri gösteriyor. Maviyi seçenler, kırmızıyı seçenlerden 12 kişi fazladır.', s6,
     'Ankete kaç öğrenci katılmıştır?',
     [('60', 60), ('72', 72), ('90', 90), ('120', 120)], Q(12 * 360, mavi - kirmizi),
     '150° − 90° = 60° → 12 kişi. 360° = 6 · 60° → 6 · 12 = 72')

# ===== 7 sütundan daireye =====
tur = [6, 9, 3]
RENK = [K, AMBER, LILA]
g = []
Y = lambda v: 128 - v * 12
for v in range(0, 10, 3):
    g += [cz(40, Y(v), 290, Y(v), '#cfe3e7', 1), yazi(33, Y(v) + 4, str(v), 12, KOYU, 'end')]
for i, (ad, v) in enumerate(zip(['A', 'B', 'C'], tur)):
    x = 70 + i * 76
    g += [dik(x, Y(v), 46, v * 12, RENK[i], KK), yazi(x + 23, 146, ad, 14, KOYU)]
g += [cz(40, 10, 40, 128, KOYU, 1.6), cz(40, 128, 290, 128, KOYU, 1.6)]
dogru_ac = [aci(v, sum(tur)) for v in tur]


def mini_pasta(acilar):
    return svg(124, 112, pasta(62, 56, 53, [(a, r, f'{a}°', '') for a, r in zip(acilar, RENK)], 12))


ss = [dogru_ac, [180, 120, 60], [90, 180, 90], [120, 150, 90]]
ekle('Sütun grafiğindeki veriler, dilimleri sütunlarla aynı renkte olan bir daire grafiğine dönüştürülecektir.', svg(300, 152, *g),
     'Doğru daire grafiği hangisidir?', [(mini_pasta(a), a == dogru_ac) for a in ss], True,
     'Toplam 18, 1 birim 20°: A = 120°, B = 180°, C = 60°', sirali=False)

# ===== 8 üç şube (senaryo) =====
aylar = ['Mart', 'Nisan', 'Mayıs', 'Haz.']
sube = [[10, 20, 25, 15], [30, 25, 20, 20], [15, 15, 30, 30]]
s8 = svg(312, 208, anahtar(20, 16, ['K şubesi', 'L şubesi', 'M şubesi'], 100, 12, True),
         cizgi(36, 52, 272, 130, aylar, sube, 35, 5, 'bisiklet'))
top = [sum(s[j] for s in sube) for j in range(4)]
assert top.count(max(top)) == 1
ekle('Bir firmanın üç şubesinin dört ayda sattığı bisiklet sayıları grafikte verilmiştir.', s8,
     'Üç şubenin toplam satışı hangi ayda en fazladır?',
     [('Mart', 'Mart'), ('Nisan', 'Nisan'), ('Mayıs', 'Mayıs'), ('Haziran', 'Haz.')], aylar[top.index(max(top))],
     f'Toplamlar: {", ".join(map(str, top))} → Mayıs', senaryo=True, sirali=False)

# ===== 9 daire grafiği için uygun veri =====
ss = [('Bir şehrin 12 ay boyunca ortalama sıcaklığı', False), ('Beş atletin 100 metreyi koşma süreleri', False),
      ('Bir çocuğun 1’den 8 yaşa kadar boy uzunluğu', False), ('Bir okuldaki öğrencilerin kan gruplarına göre dağılımı', True)]
ekle('Bir öğrenci, topladığı verileri parça–bütün ilişkisini gösteren bir grafikle sunmak istiyor.', '',
     'Aşağıdakilerden hangisi için daire grafiği en uygundur?', ss, True,
     'Kan grupları, bütün öğrencilerin paylaşımıdır.', sirali=False)

# ===== 10 sütun grafiği + fiyat tablosu =====
adet = {'Tost': 30, 'Simit': 60, 'Ayran': 40, 'Poğaça': 50}
fiyat = {'Tost': 15, 'Simit': 5, 'Ayran': 10, 'Poğaça': 6}
gelir = {a: adet[a] * fiyat[a] for a in adet}
enb10 = max(gelir, key=gelir.get)
assert list(gelir.values()).count(gelir[enb10]) == 1
s10 = svg(312, 322,
          sutun(40, 30, 266, 200, list(adet), [list(adet.values())], 60, 10, 'Satılan adet'),
          dik(4, 258, 72, 28, '#c9ecf1', KK), dik(4, 286, 72, 28, '#fff', KK),
          yazi(40, 277, 'Ürün', 12.5), yazi(40, 305, 'Fiyat', 12.5),
          *[dik(76 + i * 58, 258, 58, 28, '#c9ecf1', KK) + yazi(105 + i * 58, 277, a, 11.5)
            + dik(76 + i * 58, 286, 58, 28, '#fff', KK) + yazi(105 + i * 58, 305, f'{fiyat[a]} TL', 12, KOYU)
            for i, a in enumerate(adet)])
ekle('Bir kantinde bir günde satılan ürün sayıları grafikte, birim fiyatları tabloda verilmiştir.', s10,
     'Kantin o gün en çok parayı hangi ürünün satışından kazanmıştır?',
     [(a, a) for a in adet], enb10,
     'Tost 450, simit 300, ayran 400, poğaça 300 TL → Tost', sirali=False)

# ===== 11 iki depo (senaryo) =====
saat = ['09', '10', '11', '12', '13']
d1, d2 = [80, 70, 55, 40, 30], [20, 35, 45, 50, 65]
s11 = svg(312, 278, anahtar(70, 16, ['I. depo', 'II. depo'], 110, 12, True), cizgi(40, 52, 266, 200, saat, [d1, d2], 90, 10, 'litre'),
          yazi(8, 270, 'saat:', 11.5, SOLUK, 'start'))
ekle('İki depodaki su miktarı saat başlarında ölçülmüş ve grafikte gösterilmiştir.', s11,
     'Kaç ölçümde iki depodaki suyun toplamı tam 100 litredir?',
     [('1', 1), ('2', 2), ('3', 3), ('4', 4)], sum(x + y == 100 for x, y in zip(d1, d2)),
     'Toplamlar: 100, 105, 100, 90, 95 → 2 ölçüm', senaryo=True)

# ===== 12 tablo + daire =====
fut, yuz, fa = 16, 14, 144
top12 = Q(fut * 360, fa)
vol = top12 - fut - yuz
assert vol > 0
s12 = svg(312, 298,
          dik(56, 4, 200, 30, '#c9ecf1', KK), yazi(106, 24, 'Spor', 13), yazi(206, 24, 'Kişi', 13),
          *[dik(56, 34 + i * 28, 200, 28, '#fff', KK, 1) + yazi(106, 53 + i * 28, a, 12.5, KOYU) + yazi(206, 53 + i * 28, b, 14)
            for i, (a, b) in enumerate((('Futbol', '16'), ('Voleybol', '?'), ('Yüzme', '14')))],
          cz(156, 4, 156, 118, KK, 1),
          pasta(156, 199, 70, [(fa, K, '144°', ''), (aci(int(vol), int(top12)), AMBER, '', ''), (aci(yuz, int(top12)), LILA, '', '')], 14),
          dik(52, 282, 11, 11, K), yazi(68, 292, 'Futbol', 12, KOYU, 'start'), dik(130, 282, 11, 11, AMBER), yazi(146, 292, 'Voleybol', 12, KOYU, 'start'),
          dik(226, 282, 11, 11, LILA), yazi(242, 292, 'Yüzme', 12, KOYU, 'start'))
ekle('Aynı ankete ait tabloda bir sayı silinmiştir. Daire grafiğinde futbol diliminin açısı verilmiştir.', s12,
     'Voleybolu kaç kişi seçmiştir?', [('6', 6), ('8', 8), ('10', 10), ('12', 12)], vol,
     '144° → 16 kişi, 360° → 40 kişi. 40 − 16 − 14 = 10')

# ===== 13 boş sütun =====
ali, ece = [20, 30, 25], [35, 15, 0]
eksik = sum(ali) - sum(ece)
ece2 = [35, 15, eksik]
s13 = svg(312, 268, anahtar(100, 16, ['Ali', 'Ece'], 80),
          sutun(40, 50, 266, 192, ['Pazartesi', 'Salı', 'Çarşamba'], [ali, ece2], 40, 5, 'Soru', bos={(1, 2)}))
ekle('Ali ile Ece’nin üç günde çözdükleri toplam soru sayıları eşittir. Ece’nin çarşamba sütunu çizilmemiştir.', s13,
     'Ece çarşamba günü kaç soru çözmüştür?', [('10', 10), ('15', 15), ('20', 20), ('25', 25)], eksik,
     'Ali: 75. Ece: 35 + 15 = 50, 75 − 50 = 25')

# ===== 14 24 saat: eşit iki bilinmeyen dilim (senaryo) =====
okul, ders = 90, 60
uyku = Q(360 - okul - ders, 2)
s14 = svg(310, 252, pasta(155, 126, 100, [(float(uyku), K, '?', 'Uyku'), (okul, AMBER, '90°', 'Okul'), (ders, LILA, '60°', 'Ders'),
                                        (float(uyku), '#fff', '', 'Diğer')], 14))
ekle('Daire grafiği, Deniz’in bir günündeki 24 saati gösteriyor. Uyku ve Diğer dilimlerinin açıları eşittir.', s14,
     'Deniz günde kaç saat uyumaktadır?',
     [('7', 7), ('8', 8), ('9', 9), ('10', 10)], uyku * 24 / 360,
     '360° − 90° − 60° = 210°, uyku 105°. 1 saat = 15° → 7 saat', senaryo=True)

# ===== 15 yüzdelik daire =====
y1, y2, top15 = 35, 40, 240
y3 = 100 - y1 - y2
s15 = svg(310, 250, pasta(146, 125, 90, [(y1 * Q(18, 5), K, '%35', 'Domates'), (y2 * Q(18, 5), AMBER, '%40', 'Biber'),
                                     (y3 * Q(18, 5), LILA, '', 'Patlıcan')], 14))
ekle(f'Bir bahçeye {top15} fide dikilmiştir. Grafik, fidelerin türlerine göre dağılımını gösteriyor.', s15,
     'Kaç patlıcan fidesi dikilmiştir?', [('60', 60), ('72', 72), ('84', 84), ('96', 96)], Q(top15 * y3, 100),
     '%100 − %35 − %40 = %25; 240’ın %25’i 60')

# ===== 16 depo stoğu (senaryo) =====
g16 = ['Pzt', 'Salı', 'Çar', 'Per', 'Cuma']
stok = [60, 45, 70, 50, 30]
s16 = svg(312, 252, cizgi(40, 26, 266, 200, g16, [stok], 80, 10, 'Depodaki koli'))
satis = sum(max(0, a - b) for a, b in zip(stok, stok[1:]))
ekle('Grafik gün sonlarındaki koli sayısıdır. Depoya yalnız çarşamba günü koli gelmiş, o gün satış yapılmamıştır.', s16,
     'Salıdan cumaya kadar (bu günler dâhil) toplam kaç koli satılmıştır?',
     [('30', 30), ('40', 40), ('55', 55), ('60', 60)], satis, 'Salı 15, perşembe 20, cuma 20: toplam 55', senaryo=True)

# ===== 17 iki daire, iki toplam =====
na, nb, aa, ab = 24, 36, 150, 90
ya, yb = Q(na * aa, 360), Q(nb * ab, 360)
s17 = svg(312, 196,
          pasta(78, 98, 74, [(aa, K, '150°', ''), (360 - aa, '#fff', '', '')], 14),
          pasta(234, 98, 74, [(ab, K, '', ''), (360 - ab, '#fff', '', '')], 14), dik_aci(234, 98, 13),
          yazi(78, 190, f'8/A: {na} öğrenci', 13), yazi(234, 190, f'8/B: {nb} öğrenci', 13),
          dik(112, 0, 11, 11, K), yazi(128, 10, 'yürüyenler', 11.5, KOYU, 'start'))
ekle('İki sınıfta okula yürüyerek gelenlerin dilimleri boyanmıştır.', s17, 'Aşağıdakilerden hangisi doğrudur?',
     [('İki sınıfta yürüyenlerin sayısı eşittir.', ya == yb),
      ('8/B’de yürüyenler daha çoktur.', yb > ya),
      ('8/A’da yürüyenler, 8/B’dekilerin 2 katıdır.', ya == 2 * yb),
      ('8/A’da yürüyenler, 8/B’dekilerden 1 fazladır.', ya - yb == 1)], True,
     '8/A: 24 · 150/360 = 10; 8/B: 36 · 90/360 = 9', sirali=False)

# ===== 18 üç sütunlu madalya =====
okul_ad = ['K', 'L', 'M', 'N']
altin, gumus, bronz = [8, 6, 9, 5], [3, 4, 5, 2], [4, 3, 2, 3]
s18 = svg(312, 266, anahtar(46, 16, ['Altın', 'Gümüş', 'Bronz'], 92),
          sutun(34, 50, 274, 190, [a + ' okulu' for a in okul_ad], [altin, gumus, bronz], 10, 1 * 2, 'Madalya', en=.72))
ekle('Dört okulun bir yarışmada kazandığı madalyalar grafikte gösterilmiştir.', s18,
     'Kaç okulda altın madalya sayısı, gümüş ve bronz toplamından fazladır?',
     [('1', 1), ('2', 2), ('3', 3), ('4', 4)], sum(a > b + c for a, b, c in zip(altin, gumus, bronz)),
     'K: 8 &gt; 7, L: 6 &lt; 7, M: 9 &gt; 7, N: 5 = 5 → 2 okul')

# ===== 19 yeni üyeler (senaryo) =====
n19, va, ek = 90, 120, 18
vol19 = Q(n19 * va, 360)
yeni = (vol19 + ek) * 360 / (n19 + ek)
s19 = svg(310, 252, pasta(155, 126, 90, [(va, K, '120°', 'Voleybol'), (135, AMBER, '', 'Futbol'), (105, LILA, '', 'Tenis')], 14))
ekle(f'Grafik, bir spor okulundaki {n19} sporcunun dağılımıdır. Okula {ek} yeni sporcu katılıyor ve hepsi voleybolu seçiyor.', s19,
     'Yeni daire grafiğinde voleybol diliminin açısı kaç derece olur?',
     [('120°', 120), ('140°', 140), ('150°', 150), ('160°', 160)], yeni,
     'Voleybol 30 + 18 = 48, toplam 108; 48/108 · 360° = 160°', senaryo=True)

# ===== 20 sütun ve daire birlikte (senaryo) =====
elma, armut, muz_a = 30, 45, 90
muz = Q(elma + armut, 360 - muz_a) * muz_a
e_a, a_a = aci(elma, int(elma + armut + muz)), aci(armut, int(elma + armut + muz))
s20 = svg(316, 356,
          sutun(40, 30, 266, 130, ['Elma', 'Armut', 'Muz'], [[elma, armut, 0]], 50, 10, 'kg'),
          yazi(261.7, 148, '?', 18),
          pasta(158, 254, 74, [(e_a, K, '', ''), (a_a, AMBER, '', ''), (muz_a, LILA, '90°', '')], 14),
          dik(56, 340, 11, 11, K), yazi(72, 350, 'Elma', 12, KOYU, 'start'), dik(134, 340, 11, 11, AMBER), yazi(150, 350, 'Armut', 12, KOYU, 'start'),
          dik(224, 340, 11, 11, LILA), yazi(240, 350, 'Muz', 12, KOYU, 'start'))
ekle('Bir manavın bir günde sattığı meyveler iki grafikle gösterilmiştir. Sütun grafiğine muz henüz çizilmemiştir.', s20,
     'Manav kaç kilogram muz satmıştır?', [('25', 25), ('30', 30), ('35', 35), ('45', 45)], muz,
     'Muz 90° = dörtte bir. Elma + armut = 75 kg = dörtte üç; muz 25 kg', senaryo=True)

# ---------- denetim ----------
assert len(SORU) == 20
senaryolu = [i for i, z in enumerate(SORU, 1) if z['senaryo']]
assert 6 <= len(senaryolu) <= 7, senaryolu
anahtar = ''.join(z['harf'] for z in SORU)
assert Counter(anahtar) == Counter(A=5, B=5, C=5, D=5), Counter(anahtar)
assert not any(anahtar[i] == anahtar[i + 1] == anahtar[i + 2] for i in range(18)), anahtar


# ---------- sayfa ----------
def soru(n, z):
    k = 1 if n in (9, 17) else 2 if n in (3, 7) else 4
    return (f'<div class="soru"><span class="no">{n}</span><p>{z["metin"]}</p>{z["sekil"]}<p>{z["sor"]}</p>'
            f'<div class="siklar" style="grid-template-columns:repeat({k},1fr)">'
            + ''.join(f'<div class="sik"><b>{h})</b> {o}</div>' for h, o in zip('ABCD', z['sik'])) + '</div></div>')


KIR = ()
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
.sik svg{display:inline-block;vertical-align:top;margin:0}.sik{white-space:normal}
.us{white-space:nowrap}
sup{font-size:.74em}
.ifade{text-align:center;font-size:19px;font-weight:700;color:var(--lacivert);background:var(--mz1);border:1px solid var(--kenar);border-radius:9px;padding:13px 6px;margin:6px 0 9px}
.anahtar{width:calc(100% - 2px)!important}.anahtar th,.anahtar td{border-color:#8fc6cf}
.cozumler{font-size:12.8px;line-height:19px}.cozum{margin-bottom:9px}
body>.serit,body>.bolum,.baslik-kutusu{margin-right:2px}
'''
H = ('<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8">'
     '<meta name="ust-yazi" content="8. Sınıf Matematik • Veri Analizi"><meta name="tema" content="lgs">'
     f'<meta name="qr" content="https://pdf.mustafaktoriyel.com/k/{PID}/">'
     f'<link rel="stylesheet" href="../sablon.css"><title>Veri Analizi – Yeni Nesil Test</title><style>{CSS}</style></head><body>'
     '<div class="baslik-kutusu"><img class="logo-tam" src="../logo-tam.png" alt="mustafaktoriyel"><div><h1>8. Sınıf Matematik<br>'
     'Veri Analizi – Yeni Nesil Test</h1><div class="alt">Sütun grafiği&nbsp;• Çizgi grafiği&nbsp;• Daire grafiği&nbsp;• '
     'Dönüşüm&nbsp;• Grafik seçme</div></div></div>'
     '<div class="bilgi"><span class="a">Adı Soyadı:</span><span class="b">Sınıf:</span><span class="c">No:</span><span class="d">Süre: 30 dk</span></div>'
     '<div class="serit">Bu test <b>20 sorudan</b> oluşmaktadır. Her sorunun yalnızca bir doğru cevabı vardır. '
     'Önce <b>Veri Analizi Konu Özetini</b> gözden geçirmen önerilir.</div>'
     f'<div class="bolum">VERİ ANALİZİ <span class="t">(Sorular 1–20)</span></div><div class="sorular">{sorular}</div>'
     f'<div style="break-before:page"></div><div class="bolum">CEVAP ANAHTARI</div>{tablo}'
     f'<div class="bolum">KISA ÇÖZÜMLER</div><div class="cozumler">{cozumler}</div></body></html>')
with open(os.path.join(D, 'test.html'), 'w', encoding='utf-8') as f:
    f.write(H)
print(anahtar, 'senaryolu:', senaryolu)
