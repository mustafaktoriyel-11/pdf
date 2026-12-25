"""7. Sınıf İstatistiksel Araştırma Süreci konu özeti (10 kutu, 10 sayfa). Kullanım: python3 uret.py  ->  konu-ozeti.html"""
import os, sys
from fractions import Fraction as Q
from collections import Counter
from statistics import median
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.dont_write_bytecode = True
from ayt_ozet import *

PID = '7-sinif-istatistik-konu-ozeti'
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
            + f'<div style="flex:1;min-height:44px;display:flex;flex-direction:column;margin:0 12px 8px;border:1px dashed #9fc9d1;border-radius:10px;'
              f'background:#fff radial-gradient(#b4d3d9 1px,transparent 1.2px) 0 0/18px 18px"><span style="align-self:flex-start;background:#fff;padding:2px 8px;border-radius:10px;font-size:12px;color:{SOLUK}">İşlem alanın</span></div>')


def not_(m):
    return f'<div class="kural" style="font-size:13px">{m}</div>'


def svg(w, h, *g):
    return f'<svg class="graf" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{"".join(g)}</svg>'


def yazi(x, y, m, renk=KK, boy=14, hiza='middle'):
    return (f'<text x="{x:g}" y="{y:g}" text-anchor="{hiza}" font-family="DejaVu Sans" font-size="{boy}" '
            f'font-weight="700" fill="{renk}">{m}</text>')


def cz(a, b, c, d, renk=KOYU, kal=1.4, kesik=False):
    ek = ' stroke-dasharray="5 4"' if kesik else ''
    return f'<line x1="{a:g}" y1="{b:g}" x2="{c:g}" y2="{d:g}" stroke="{renk}" stroke-width="{kal}"{ek}/>'


def dik(x, y, w, h, dolgu='#fff', renk=KK, kal=1.4, rx=0):
    return (f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{rx}" fill="{dolgu}" '
            f'stroke="{renk}" stroke-width="{kal}"/>')


def daire(x, y, r, dolgu=KA, renk=KK, kal=1.6):
    return f'<circle cx="{x:g}" cy="{y:g}" r="{r}" fill="{dolgu}" stroke="{renk}" stroke-width="{kal}"/>'


def ok(x1, x2, y, renk=K):
    s = 1 if x2 > x1 else -1
    return cz(x1, y, x2 - s * 6, y, renk, 2.2) + f'<path d="M{x2:g} {y:g}l{-9 * s} -5v10z" fill="{renk}"/>'


def kart(x, y, w, h, satirlar, dolgu='#fff', renk=KK, boy=13.5):
    g = dik(x, y, w, h, dolgu, renk, 1.6, 9)
    n = len(satirlar)
    for i, m in enumerate(satirlar):
        g += yazi(x + w / 2, y + h / 2 + 5 + (i - (n - 1) / 2) * (boy + 5), m, KK, boy)
    return g


def tr(v):
    return f'{float(v):g}'.replace('.', ',')


def ort(v):
    return Q(sum(v), len(v))


def oms(v):
    m = ort(v)
    return sum(abs(x - m) for x in v) / len(v)


# ================= 1. Araştırma sorusu =================
g = []
for i, ad in enumerate([['Soru', 'sor'], ['Veri', 'topla'], ['Düzenle,', 'göster'], ['Analiz', 'et'], ['Karar', 'ver']]):
    g.append(kart(6 + i * 130, 6, 104, 58, ad, KA if i == 0 else '#fff', KK, 15))
    if i < 4:
        g.append(ok(113 + i * 130, 133 + i * 130, 35))
g.append(cz(58, 64, 58, 82, K, 2) + cz(58, 82, 485, 82, K, 2) + cz(162, 82, 162, 98, K, 2) + cz(485, 82, 485, 98, K, 2))
g.append(kart(12, 98, 300, 84, ['BETİMLEME sorusu', 'Bir grubu anlatır:', '“Sınıfımız kaç saat uyuyor?”'], '#ecf9fb'))
g.append(kart(335, 98, 300, 84, ['KARŞILAŞTIRMA sorusu', 'İki grubu karşılaştırır:', '“Kim daha çok uyuyor: 7-A mı, 7-B mi?”'], '#fff3cf', A, 13))
B1 = kutu(1, 'Araştırma Sorusu', 'İstatistiksel araştırma sorusunun cevabı, birbirinden <u>farklı</u> olabilen birçok veri toplanarak bulunur.',
    svg(650, 190, *g),
    ornek(1, '“Okulumuzdaki 7. sınıflar akşamları kaç dakika kitap okuyor?” hangi tür sorudur?', ['Tek bir grup anlatılıyor.'], 'Betimleme'),
    ornek(2, '“Kız ve erkek voleybol takımlarının antrenman süreleri farklı mı?” hangi tür sorudur?', ['İki grup yan yana konuyor.'], 'Karşılaştırma'),
    dene('“Sınıfımızdakilerin okula geliş süresi kaç dakikadır?” hangi tür sorudur?', 'Betimleme')
    + dene('“Sabahçılar mı öğlenciler mi daha çok su içiyor?” hangi tür sorudur?', 'Karşılaştırma')
    + dene('“Müdürümüzün adı nedir?” istatistiksel araştırma sorusu mudur?', 'Hayır, tek cevabı var')
    + hata('“Ben dün gece kaç saat uyudum?”', 'Araştırma sorusudur', 'Değildir', 'Cevabı tek bir değerdir; değişen veri yoktur.'))

# ================= 2. Kategorik ve nicel veri =================
g = [kart(270, 4, 110, 40, ['VERİ'], KA, KK, 17)]
g.append(cz(325, 44, 325, 58, K, 2) + cz(150, 58, 500, 58, K, 2) + cz(150, 58, 150, 72, K, 2) + cz(500, 58, 500, 72, K, 2))
g.append(kart(30, 72, 240, 50, ['KATEGORİK', 'gruplara, adlara ayrılır'], '#ecf9fb'))
g.append(kart(380, 72, 240, 50, ['NİCEL', 'sayı ile ifade edilir'], '#fff3cf', A))
for i, m in enumerate(['göz rengi', 'ulaşım aracı', 'en sevilen ders']):
    g.append(kart(12 + i * 94, 138, 88, 46, m.split(' ', 1) if ' ' in m else [m], '#fff', KK, 11.5))
g.append(cz(500, 122, 500, 134, A, 2))
g.append(kart(380, 134, 240, 34, ['Sürekli: ölçülerek bulunur'], '#fff', A, 12.5))
X = lambda v: 390 + (v - 150) * 22
g.append(cz(386, 200, 618, 200, KOYU, 1.6))
for v in range(150, 161):
    g.append(cz(X(v), 195, X(v), 205) + (yazi(X(v), 220, str(v), KOYU, 12) if v % 5 == 0 else ''))
g.append(daire(X(153.4), 200, 5, A, A) + yazi(X(153.4), 188, '153,4 cm', A, 13))
g.append(yazi(500, 240, 'Aradaki her değer mümkündür.', SOLUK, 12.5))
B2 = kutu(2, 'Kategorik ve Nicel Veri', 'Kategorik veri grup adı bildirir; nicel veri sayma ya da ölçme sonucu olan sayıdır.',
    svg(650, 246, *g) + not_('Kardeş sayısı gibi sayılarak bulunan veri de niceldir; ama sürekli değildir.'),
    ornek(1, '“Sınıftakilerin tuttuğu takım” hangi tür veridir?', ['Cevaplar takım adıdır.'], 'Kategorik'),
    ornek(2, '“Karpuzların kütlesi” hangi tür veridir?', ['Ölçülür: 4,2 kg, 4,35 kg…'], 'Nicel (sürekli)'),
    dene('“100 metreyi koşma süresi” hangi tür veridir?', 'Nicel (sürekli)')
    + dene('“Doğduğun ay” hangi tür veridir?', 'Kategorik')
    + dene('“Kitaplığındaki kitap sayısı” nicel midir, sürekli midir?', 'Nicel; sürekli değil')
    + hata('Forma numaraları: 7, 10, 23', 'Nicel veri', 'Kategorik veri', 'Numara bir ad gibidir; numaraları toplamanın anlamı yoktur.'))

# ================= 3. Evren, örneklem =================
g = [dik(6, 26, 390, 176, '#fff', KK, 2, 12), yazi(201, 18, 'EVREN: okulun bütün öğrencileri (60 kişi)', KK, 14)]
secili = {0: (2, 9, 13, 17), 1: (1, 6, 14, 18), 2: (4, 7, 11, 16)}
for s in range(3):
    x0 = 20 + s * 128
    g.append(dik(x0, 36, 112, 140, '#ecf9fb', '#9fc9d1', 1.2, 8) + yazi(x0 + 56, 194, f'{s + 5}. sınıflar', KK, 12))
    for i in range(20):
        sec = i in secili[s]
        g.append(daire(x0 + 17 + (i % 4) * 26, 52 + (i // 4) * 27, 9, AA if sec else KA, A if sec else KK, 2.6 if sec else 1.2))
assert sum(len(v) for v in secili.values()) == 12
g.append(ok(402, 448, 112, A))
g.append(dik(454, 50, 188, 128, '#fff3cf', A, 2, 12) + yazi(548, 42, 'ÖRNEKLEM (12 kişi)', A, 14))
for i in range(12):
    g.append(daire(486 + (i % 4) * 42, 76 + (i // 4) * 38, 11, AA, A, 2.6))
B3 = kutu(3, 'Evren, Örneklem, Veri Toplama', 'Evren, hakkında bilgi istenen grubun tamamıdır; örneklem, evrenden seçilip veri alınan kısımdır.',
    svg(650, 204, *g) + not_('Her kesimden, rastgele seç. Veriyi anketle, ölçümle ya da hazır kaynaktan topla.<br>Anket için izin al; gerekmeyen kişisel bilgiyi sorma, cevapları gizli tut.'),
    ornek(1, '24 sınıflı bir okulda her sınıftan rastgele 5 öğrenciye anket yapılıyor. Örneklem kaç kişidir?', ['24 × 5'], '120 kişi'),
    ornek(2, 'Ankara’nın son 30 yıldaki yağış miktarı araştırılacak. Veri nasıl bulunur?', ['Geçmişi sen ölçemezsin.'], 'Meteorolojinin hazır verisi'),
    dene('Okulda en sevilen spor, yalnız basketbol takımına soruluyor. Bu örneklem okulu temsil eder mi?', 'Hayır, yanlı')
    + dene('8 sınıfın her birinden 6 öğrenci seçiliyor. Örneklem kaç kişidir?', '48')
    + dene('Bir ilçedeki herkesin ulaşım alışkanlığı araştırılıyor; 500 kişiye soruluyor. Evren nedir?', 'İlçedeki herkes')
    + hata('Uyku anketine herkesin adı ve telefonu yazdırılıyor.', 'Yazdırılmalı', 'Yazdırılmamalı', 'Araştırma için gerekmeyen kişisel bilgi istenmez.'))

# ================= 4. Nokta grafiği =================
kardes = {0: 2, 1: 5, 2: 4, 3: 2, 4: 0, 5: 1}
liste = [k for k, n in kardes.items() for _ in range(n)]
X = lambda v: 110 + v * 86
g = [cz(70, 150, 590, 150, KOYU, 1.8), yazi(330, 196, 'Kardeş sayısı', KK, 14)]
for v, n in kardes.items():
    g.append(cz(X(v), 146, X(v), 155) + yazi(X(v), 172, str(v), KOYU, 14))
    g += [daire(X(v), 137 - i * 25, 10, K, KK) for i in range(n)]
g.append(yazi(X(1) + 24, 42, '← 5 öğrenci', A, 13, 'start'))
assert len(liste) == 14 and Counter(liste).most_common(1)[0][0] == 1
assert sum(1 for v in liste if v > 2) == 3 and sum(liste) == 24
B4 = kutu(4, 'Nokta Grafiği', 'Her veri için, değerinin üstüne bir nokta konur. En yüksek nokta sütunu tepe değeri gösterir.',
    svg(650, 200, *g) + not_('Bir sınıftaki öğrencilerin kardeş sayıları (her nokta 1 öğrenci)'),
    ornek(1, 'Grafikte kaç öğrencinin verisi var?', ['2 + 5 + 4 + 2 + 1'], '14 öğrenci'),
    ornek(2, 'En çok görülen kardeş sayısı (tepe değer) kaçtır?', ['En yüksek sütun 1’in üstünde.'], '1'),
    dene('2’den çok kardeşi olan kaç öğrenci vardır?', '3')
    + dene('Bu öğrencilerin kardeş sayıları toplamı kaçtır?', '24')
    + dene('Hiçbir öğrencide görülmeyen ama 0 ile 5 arasında kalan kardeş sayısı kaçtır?', '4')
    + hata('Tepe değer kaçtır?', '5', '1', '5, nokta sayısıdır; tepe değer yatay eksendeki sayıdır.'))

# ================= 5. Çizgi grafiği =================
saat, sic = [8, 10, 12, 14, 16, 18], [6, 9, 14, 17, 15, 11]
X = lambda i: 90 + i * 100
Y = lambda v: 222 - v * 10
g = [cz(60, 222, 632, 222, KOYU, 1.8), cz(60, 222, 60, 24, KOYU, 1.8), yazi(60, 16, 'Sıcaklık (°C)', KK, 13)]
for v in range(0, 21, 4):
    g.append(cz(60, Y(v), 620, Y(v), '#cfe6ea', 1) + yazi(50, Y(v) + 5, str(v), KOYU, 12, 'end'))
g.append(f'<polyline points="{" ".join(f"{X(i)},{Y(v)}" for i, v in enumerate(sic))}" fill="none" stroke="{K}" stroke-width="3"/>')
for i, (s, v) in enumerate(zip(saat, sic)):
    g.append(daire(X(i), Y(v), 5.5, K, KK) + yazi(X(i), Y(v) - 11, str(v), KK, 13) + yazi(X(i), 240, f'{s:02d}.00', KOYU, 12))
art = [sic[i + 1] - sic[i] for i in range(5)]
assert art[1] == 5 == max(art) and max(sic) == 17 and sic[3] - sic[5] == 6
B5 = kutu(5, 'Çizgi Grafiği', 'Zaman içindeki değişimi gösterir: çizgi çıkıyorsa artış, iniyorsa azalış var; dik parça büyük değişim demektir.',
    svg(650, 246, *g),
    ornek(1, '10.00 ile 12.00 arasında sıcaklık kaç derece artmıştır?', ['14 − 9'], '5 °C'),
    ornek(2, 'Ölçülen en yüksek sıcaklık kaçtır, saat kaçta ölçülmüştür?', ['En üstteki nokta'], '17 °C, 14.00'),
    dene('14.00 ile 18.00 arasında sıcaklık kaç derece düşmüştür?', '6 °C')
    + dene('Hangi iki ölçüm arasında artış en fazladır?', '10.00–12.00')
    + dene('Sıcaklığın 10 °C’un altında olduğu ölçüm saatleri hangileridir?', '08.00 ve 10.00')
    + hata('13.00’te sıcaklık kaçtır?', 'Kesin 15,5 °C', 'Ölçülmedi', 'İki nokta arasındaki çizgiden ancak tahmin yapılır.'))

# ================= 6. Merkez ölçüleri =================
veri = [2, 3, 3, 7, 10]
m = ort(veri)
assert m == 5 and median(veri) == 3 and Counter(veri).most_common(1)[0][0] == 3


def kule(x0, hs, baslik):
    g = [yazi(x0 + 110, 16, baslik, KK, 14)]
    for i, h in enumerate(hs):
        for j in range(h):
            fazla = j >= m
            g.append(dik(x0 + i * 46, 172 - (j + 1) * 14, 34, 14, AA if fazla else KA, A if fazla else KK, 1.2))
        g.append(yazi(x0 + i * 46 + 17, 190, str(h), KK, 14))
    g.append(cz(x0 - 6, 172 - int(m) * 14, x0 + 224, 172 - int(m) * 14, A, 2, True))
    return ''.join(g)


g = [kule(20, veri, 'Küp kuleleri'), ok(268, 368, 110, A), yazi(318, 96, 'eşitle', A, 14), kule(390, [int(m)] * 5, 'Hepsi 5 oldu')]
B6 = kutu(6, 'Ortalama, Ortanca, Tepe Değer', 'Ortalama: toplam ÷ veri sayısı. Ortanca: sıralanınca ortadaki değer. Tepe değer: en çok tekrar eden.',
    svg(650, 196, *g) + not_('Veriler 2, 3, 3, 7, 10 → ortalama 25 ÷ 5 = 5 • ortanca 3 • tepe değer 3<br>Veri sayısı çiftse ortanca, ortadaki iki değerin ortalamasıdır.'),
    ornek(1, '8, 12, 7, 13 sayılarının ortalaması kaçtır?', ['(8+12+7+13) ÷ 4 = 40 ÷ 4'], '10'),
    ornek(2, 'Ayakkabı numaraları 36, 38, 35, 37, 38, 40. Ortanca ve tepe değer?', ['35, 36, 37, 38, 38, 40', 'ortanca (37+38) ÷ 2'], '37,5 ve 38'),
    dene('4, 9, 5 sayılarının ortalaması kaçtır?', '6')
    + dene('11, 3, 8, 5, 6 sayılarının ortancası kaçtır?', '6')
    + dene('2, 5, 2, 9, 5, 2 verilerinin tepe değeri kaçtır?', '2')
    + hata('7, 2, 5 sayılarının ortancası', '2', '5', 'Önce sırala: 2, 5, 7. Sonra ortadakini al.'))
assert ort([8, 12, 7, 13]) == 10 and median([36, 38, 35, 37, 38, 40]) == 37.5 and ort([4, 9, 5]) == 6 and median([11, 3, 8, 5, 6]) == 6

# ================= 7. Açıklık =================
bek = [3, 5, 6, 8, 14]
X = lambda v: 40 + v * 37
g = [cz(30, 90, 630, 90, KOYU, 1.8)]
for v in range(0, 17):
    g.append(cz(X(v), 85, X(v), 95) + yazi(X(v), 112, str(v), KOYU, 13))
g += [daire(X(v), 90, 8, K, KK) for v in bek]
g.append(f'<path d="M{X(3)} 72v-16H{X(14)}v16" fill="none" stroke="{A}" stroke-width="2.6"/>')
g.append(yazi((X(3) + X(14)) / 2, 44, 'açıklık = 14 − 3 = 11', A, 17))
g.append(yazi(X(3), 134, 'en küçük', K, 13) + yazi(X(14), 134, 'en büyük', K, 13) + yazi(330, 158, 'Otobüs bekleme süreleri (dakika)', SOLUK, 13))
assert max(bek) - min(bek) == 11 and max([23, 31, 19, 27]) - min([23, 31, 19, 27]) == 12 and max([45, 52, 40, 61]) - 40 == 21
B7 = kutu(7, 'Açıklık', 'Açıklık = en büyük değer − en küçük değer. Verilerin ne kadar geniş bir aralığa yayıldığını gösterir.',
    svg(650, 164, *g) + not_('Açıklık büyükse uçtaki iki veri birbirinden uzaktır.'),
    ornek(1, '23, 31, 19, 27 verilerinin açıklığı kaçtır?', ['31 − 19'], '12'),
    ornek(2, 'Açıklığı 15, en küçük değeri 8 olan verilerin en büyük değeri kaçtır?', ['8 + 15'], '23'),
    dene('45, 52, 40, 61 verilerinin açıklığı kaçtır?', '21')
    + dene('6, 6, 6, 6 verilerinin açıklığı kaçtır?', '0')
    + dene('Açıklığı 35, en büyük değeri 90 olan verilerin en küçük değeri kaçtır?', '55')
    + hata('7, 2, 9, 4 verilerinin açıklığı', '7 − 4 = 3', '9 − 2 = 7', 'İlk ve son yazılan değil, en büyük ve en küçük alınır.'))

# ================= 8. Ortalama mutlak sapma =================
ok_ = [4, 6, 9, 9, 12]
assert ort(ok_) == 8 and oms(ok_) == Q(12, 5)
X = lambda v: 40 + v * 42
g = [cz(30, 196, 630, 196, KOYU, 1.8)]
for v in range(2, 15):
    g.append(cz(X(v), 191, X(v), 201) + yazi(X(v), 218, str(v), KOYU, 13))
g.append(cz(X(8), 26, X(8), 196, A, 2.4, True) + yazi(X(8), 18, 'ortalama = 8', A, 14))
for i, v in enumerate(ok_):
    y = 48 + i * 30
    g.append(cz(X(v), y, X(8), y, K, 2.4) + daire(X(v), y, 8, K, KK))
    g.append(yazi((X(v) + X(8)) / 2, y - 6, str(abs(v - 8)), KK, 14))
B8 = kutu(8, 'Ortalama Mutlak Sapma', 'Her verinin ortalamaya uzaklığını bul, bu uzaklıkların ortalamasını al.',
    svg(650, 224, *g) + not_('Okçunun puanları 4, 6, 9, 9, 12 → (4 + 2 + 1 + 1 + 4) ÷ 5 = 2,4<br>Sapma küçükse veriler ortalamaya yakındır.'),
    ornek(1, '5, 7, 9, 11 verilerinin ortalama mutlak sapması kaçtır?', ['Ortalama 8; uzaklıklar 3, 1, 1, 3', '8 ÷ 4'], '2'),
    ornek(2, '10, 10, 10, 10 verilerinin ortalama mutlak sapması kaçtır?', ['Her uzaklık 0'], '0'),
    dene('3, 7 verilerinin ortalama mutlak sapması kaçtır?', '2')
    + dene('1, 5, 6, 8 verilerinin ortalama mutlak sapması kaçtır?', '2')
    + dene('6, 8, 10, 12, 14 verilerinin ortalama mutlak sapması kaçtır?', '2,4')
    + hata('1 ve 5’in ortalaması 3. Uzaklıkların toplamı?', '−2 + 2 = 0', '2 + 2 = 4', 'Uzaklık negatif olmaz; yön yazılmaz.'))
assert oms([5, 7, 9, 11]) == 2 and oms([3, 7]) == 2 and oms([1, 5, 6, 8]) == 2 and oms([6, 8, 10, 12, 14]) == Q(12, 5)

# ================= 9. İki grubu karşılaştırma =================
ada, efe = [14, 15, 15, 15, 16], [12, 13, 15, 17, 18]
assert ort(ada) == ort(efe) == 15 and oms(ada) == Q(2, 5) and oms(efe) == 2 and max(ada) - min(ada) == 2 and max(efe) - min(efe) == 6
X = lambda v: 160 + (v - 11) * 58
g = []
for y, ad, v_, r in ((78, 'Ada', ada, K), (168, 'Efe', efe, A)):
    g.append(yazi(20, y - 22, ad, r, 17, 'start') + yazi(20, y - 2, 'ort. 15 sn', SOLUK, 12.5, 'start') + cz(150, y, 630, y, KOYU, 1.6))
    for v in range(11, 20):
        g.append(cz(X(v), y - 4, X(v), y + 4))
    say = Counter()
    for v in v_:
        g.append(daire(X(v), y - 12 - say[v] * 19, 8, r, r))
        say[v] += 1
for v in range(11, 20):
    g.append(yazi(X(v), 190, str(v), KOYU, 13))
g.append(cz(X(15), 8, X(15), 174, KK, 1.6, True) + yazi(395, 212, 'Koşu süresi (saniye)', SOLUK, 13))
B9 = kutu(9, 'Grupları Karşılaştırma ve Karar', 'Önce merkeze (ortalama, ortanca), sonra yayılıma (açıklık, ortalama mutlak sapma) bak.',
    svg(650, 216, *g) + not_('Ortalamalar eşit. Ada: açıklık 2, sapma 0,4 • Efe: açıklık 6, sapma 2 → Ada daha tutarlı.'),
    ornek(1, 'K şubesi: ortalama 70, sapma 6. L şubesi: ortalama 78, sapma 6. Hangisi daha başarılı?', ['Yayılım aynı; ortalamaya bak.'], 'L şubesi'),
    ornek(2, 'İki fidanlığın ortalama fidan boyu aynı. Sapmalar 3 cm ve 9 cm. Hangisinde boylar birbirine yakın?', ['Küçük sapma, yakın boy'], 'Sapması 3 cm olan'),
    dene('Aynı ortalamalı iki atıcıdan birinin açıklığı 4, diğerinin 11’dir. Uç puanları birbirine daha yakın olan hangisi?', 'Açıklığı 4 olan')
    + dene('Yüzme süresinde M: ortalama 42 sn, N: ortalama 39 sn; sapmalar eşit. Hangisi daha hızlı?', 'N')
    + dene('2, 8 ve 4, 6 gruplarının ortalama mutlak sapmaları kaçtır?', '3 ve 1')
    + hata('İki grubun ortalaması eşit.', 'Gruplar aynıdır', 'Yayılıma bak', 'Aynı ortalama, çok farklı dağılımlardan çıkabilir.'))
assert oms([2, 8]) == 3 and oms([4, 6]) == 1

# ================= 10. Yanıltıcı grafik =================
a, b = 50, 55


def sutunlar(x0, alt, baslik, renk):
    ust = 60
    g = [yazi(x0 + 135, 18, baslik, renk, 14), cz(x0 + 40, 180, x0 + 260, 180), cz(x0 + 40, 180, x0 + 40, 30)]
    Y = lambda v: 180 - (v - alt) / (ust - alt) * 140
    adim = 3 if alt else 15
    for v in range(alt, ust + 1, adim):
        g.append(cz(x0 + 36, Y(v), x0 + 40, Y(v)) + yazi(x0 + 32, Y(v) + 4, str(v), KOYU, 11.5, 'end'))
    for i, (ad, v) in enumerate((('A', a), ('B', b))):
        x = x0 + 75 + i * 100
        g.append(dik(x, Y(v), 56, 180 - Y(v), KA if i == 0 else AA, KK) + yazi(x + 28, Y(v) - 7, str(v), KK, 13) + yazi(x + 28, 198, ad, KK, 13))
    return ''.join(g)


assert Q(b - 48, a - 48) == Q(7, 2) and Q(b, a) == Q(11, 10)
g = [sutunlar(10, 48, 'Yanıltıcı: eksen 48’den', A), sutunlar(350, 0, 'Dürüst: eksen 0’dan', K), yazi(330, 220, 'A ve B markalarının satışı (aynı veri, iki görünüm)', SOLUK, 13)]
B10 = kutu(10, 'Yanıltıcı Grafik ve Yorum', 'Grafiğe bakınca eksenin başlangıcını, eşit aralıkları ve verinin kimden toplandığını kontrol et.',
    svg(660, 226, *g),
    ornek(1, 'Soldaki grafikte B sütunu A’nın kaç katı uzunlukta görünür?', ['(55 − 48) ÷ (50 − 48) = 7 ÷ 2'], '3,5 kat (gerçekte 1,1)'),
    ornek(2, '3 arkadaşına soran biri “Herkes satranç seviyor.” diyor. Bu yorum güvenilir mi?', ['Örneklem çok küçük, rastgele değil.'], 'Güvenilir değil'),
    dene('Sütun grafiğinde eksen 100’den başlıyor. Değerler 110 ve 130 ise uzunluklar oranı kaçtır?', '1 : 3')
    + dene('Zaman ekseninde yıllar 2010, 2020, 2021, 2022 diye eşit aralıkla dizilmiş. Sorun nedir?', 'Aralıklar eşit zaman değil')
    + dene('Yalnız satışın arttığı 2 ay gösterilip “Hep artıyor” deniyor. Ne eksiktir?', 'Diğer ayların verisi')
    + hata('Sütun 2 kat uzun görünüyor.', 'Değer de 2 kattır', 'Önce eksene bak', 'Eksen 0’dan başlamıyorsa uzunluklar oranı yanıltır.'))

yaz(D, PID, 'İstatistiksel Araştırma', 'İstatistiksel Araştırma – Konu Özeti',
    ['Araştırma sorusu', 'Veri türleri', 'Örneklem', 'Nokta ve çizgi grafiği', 'Ortalama, ortanca, tepe değer', 'Yayılım', 'Yanıltıcı grafik'],
    '', 'İSTATİSTİKSEL ARAŞTIRMA SÜRECİ',
    [[B1], [B2], [B3], [B4], [B5], [B6], [B7], [B8], [B9], [B10]], sinav='LGS', ders='7. Sınıf Matematik', tema='lgs')
