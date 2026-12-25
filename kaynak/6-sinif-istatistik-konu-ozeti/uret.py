"""6. Sınıf İstatistiksel Araştırma konu özeti (9 kutu, 9 sayfa). Kullanım: python3 uret.py  ->  konu-ozeti.html"""
import os, sys
from collections import Counter
from fractions import Fraction as Q
from statistics import median, multimode
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.dont_write_bytecode = True
from ayt_ozet import *

PID = '6-sinif-istatistik-konu-ozeti'
K, KK, KA, A, AA, KOYU, SOLUK = '#007A91', '#00525F', '#c9ecf1', '#a86400', '#ffe6a8', '#222', '#5f7378'


def ort(v):
    return Q(sum(v), len(v))


def tepe(v):
    """bütün veriler birer kez geçiyorsa tepe değer yoktur."""
    return [] if max(Counter(v).values()) == 1 else sorted(multimode(v))


def aciklik(v):
    return max(v) - min(v)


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
            f'<div style="flex:1;min-height:44px;display:flex;flex-direction:column;margin:0 12px 8px;border:1px dashed #9fc9d1;border-radius:10px;'
            f'background:#fff radial-gradient(#b4d3d9 1px,transparent 1.2px) 0 0/18px 18px"><span style="align-self:flex-start;background:#fff;padding:1px 8px;border-radius:10px;font-size:12px;color:{SOLUK}">İşlem alanın</span></div>')


def not_(m):
    return f'<div class="kural" style="font-size:13px">{m}</div>'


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


def daire(x, y, r, dolgu=K, renk=KK, kal=1.4):
    return f'<circle cx="{x:g}" cy="{y:g}" r="{r}" fill="{dolgu}" stroke="{renk}" stroke-width="{kal}"/>'


def ok(x1, y, x2, renk=A):
    return cz(x1, y, x2 - 8, y, renk, 3) + f'<path d="M{x2} {y}l-11 -7v14z" fill="{renk}"/>'


def nokta_g(x0, y0, veri, lo, hi, ara, r=7, baslik='', renk=K, boy=14):
    """nokta grafiği; y0: eksen çizgisi."""
    c = Counter(veri)
    X = lambda v: x0 + (v - lo) * ara
    g = [cz(X(lo) - ara / 2, y0, X(hi) + ara / 2, y0, KOYU, 1.6)]
    for v in range(lo, hi + 1):
        g.append(cz(X(v), y0 - 3, X(v), y0 + 4) + yazi(X(v), y0 + 19, v, KOYU, boy))
        for i in range(c[v]):
            g.append(daire(X(v), y0 - r - 4 - i * (2 * r + 2), r, renk, KK, 1))
    if baslik:
        g.append(yazi((X(lo) + X(hi)) / 2, y0 + 38, baslik, SOLUK, 13))
    assert sum(c[v] for v in range(lo, hi + 1)) == len(veri)
    return ''.join(g)


def liste(v):
    return ', '.join(map(str, v))


# ================= 1. Araştırma sorusu ve veri türü =================
g = [dik(150, 4, 350, 46, '#fff', KK, 2, 10), yazi(325, 24, 'Araştırma sorusu', A, 13),
     yazi(325, 42, 'Cevaplar kişiden kişiye değişir.', KK, 14),
     cz(325, 50, 325, 62, KK, 2), cz(163, 62, 487, 62, KK, 2), cz(163, 62, 163, 74, KK, 2), cz(487, 62, 487, 74, KK, 2)]
for x, renk, dolgu, ad, alt_, sorular in (
        (8, K, KA, 'KATEGORİK VERİ', 'cevap bir ad, bir grup', [('Göz rengin ne?', 'kahve, mavi, yeşil'), ('Hangi ayda doğdun?', 'mart, ekim, ocak')]),
        (332, A, AA, 'KESİKLİ NİCEL VERİ', 'cevap sayarak bulunan sayı', [('Kaç kardeşin var?', '0, 1, 2, 3'), ('Evinizde kaç oda var?', '2, 3, 4, 5')])):
    g.append(dik(x, 74, 310, 156, '#fff', renk, 2, 12) + dik(x, 74, 310, 40, dolgu, renk, 2, 12))
    g.append(yazi(x + 155, 92, ad, KK, 15) + yazi(x + 155, 108, alt_, KK, 12))
    for i, (s, c) in enumerate(sorular):
        y = 138 + i * 48
        g.append(yazi(x + 155, y, s, KK, 15) + yazi(x + 155, y + 20, c, renk, 14))
S1 = svg(650, 234, *g)
B1 = kutu(1, 'Araştırma Sorusu ve Veri Türü',
    'Araştırma sorusunu cevaplamak için veri toplanır. Veri ya kategorik (grup adı) ya da kesikli niceldir (sayılan).',
    S1 + not_('Cevabı tek olan soru (“Bir haftada kaç gün var?”) araştırma sorusu değildir.'),
    ornek(1, '“Sınıfındakilerin en sevdiği meyve hangisi?” sorusunun verisi hangi türdür?', ['Cevaplar meyve adı: elma, muz…'], 'Kategorik veri'),
    ornek(2, '“Arkadaşlarının evinde kaç saksı var?” sorusunun verisi hangi türdür?', ['Saksılar tek tek sayılır: 0, 1, 2…'], 'Kesikli nicel veri'),
    dene('“Takımdaki oyuncuların forma rengi ne?” Veri türü nedir?', 'kategorik')
    + dene('“Her öğrencinin çantasında kaç kalem var?” Veri türü nedir?', 'kesikli nicel')
    + dene('“Annemin adı ne?” bir araştırma sorusu mudur?', 'hayır, tek cevabı var')
    + hata('“Kapı numaran kaç?” sorusunun veri türü', 'nicel', 'kategorik', 'Kapı numarası sayılmaz; yalnız bir kapıya verilen addır.'))

# ================= 2. Veri toplama ve nokta grafiği =================
kardes = [1, 2, 0, 1, 3, 1, 2, 1, 4, 2, 0, 1, 2, 3, 1, 2]
C = Counter(kardes)
g = [yazi(120, 18, '1) Topla: 16 cevap', KK, 15)]
for i, v in enumerate(kardes):
    x, y = 27 + (i % 4) * 52, 32 + (i // 4) * 40
    g.append(dik(x, y, 34, 32, KA, K, 1.4, 6) + yazi(x + 17, y + 22, v, KK, 16))
g.append(ok(242, 108, 292))
g.append(yazi(480, 18, '2) Her cevap için bir nokta koy', KK, 15))
g.append(nokta_g(360, 170, kardes, 0, 4, 60, 10, 'Kardeş sayısı', K, 15))
S2 = svg(660, 214, *g)
assert C[1] == 6 and sum(v for k_, v in C.items() if k_ >= 2) == 8 and C[0] == 2
B2 = kutu(2, 'Veri Toplama ve Nokta Grafiği',
    'Nokta grafiğinde sayı doğrusunun üstündeki her nokta bir veridir.',
    S2 + not_('Nokta sayısı veri sayısına eşit olmalı: 2 + 6 + 5 + 2 + 1 = 16'),
    ornek(1, 'Yukarıdaki grafikte 1 kardeşi olan kaç öğrenci var?', ['1’in üstündeki noktaları say.'], C[1]),
    ornek(2, '2 ya da daha çok kardeşi olan kaç öğrenci var?', [f'{C[2]} + {C[3]} + {C[4]}'], C[2] + C[3] + C[4]),
    dene('Kardeşi olmayan kaç öğrenci var?', C[0])
    + dene('En az 3 kardeşi olan kaç öğrenci var?', C[3] + C[4])
    + dene('16 öğrencinin toplam kaç kardeşi var?', sum(kardes))
    + hata('4’ün üstünde 1 nokta var. Anlamı nedir?', '4 öğrenci', '1 öğrenci', 'Alttaki sayı cevaptır; noktalar kaç kişinin o cevabı verdiğini sayar.'))

# ================= 3. Kök-yaprak =================
ip = [34, 52, 41, 28, 47, 33, 41, 56, 25, 44, 38, 41]
kok_ = {k_: sorted(v % 10 for v in ip if v // 10 == k_) for k_ in sorted({v // 10 for v in ip})}
g = [yazi(130, 18, 'İp atlama sayıları', KK, 15)]
for i, v in enumerate(ip):
    x, y = 14 + (i % 4) * 60, 32 + (i // 4) * 42
    g.append(dik(x, y, 50, 34, '#fff', K, 1.4, 7) + yazi(x + 14 + 4, y + 23, v // 10, A, 18) + yazi(x + 32, y + 23, v % 10, K, 18))
g.append(ok(266, 96, 318))
g.append(dik(350, 6, 80, 30, AA, A, 1.6) + yazi(390, 27, 'Kök', KK, 15) + dik(430, 6, 210, 30, KA, K, 1.6) + yazi(535, 27, 'Yaprak', KK, 15))
for i, (k_, ys) in enumerate(kok_.items()):
    y = 36 + i * 32
    g.append(dik(350, y, 80, 32, '#fff', A, 1.2) + dik(430, y, 210, 32, '#fff', K, 1.2) + yazi(390, y + 23, k_, A, 19))
    for j, u in enumerate(ys):
        g.append(yazi(456 + j * 34, y + 23, u, K, 19))
g.append(yazi(495, 190, 'Anahtar: 4 | 7 = 47', KK, 14))
S3 = svg(660, 198, *g)
assert list(kok_) == [2, 3, 4, 5] and sum(map(len, kok_.values())) == 12
B3 = kutu(3, 'Kök-Yaprak Gösterimi',
    'İki basamaklı veride onlar basamağı kök, birler basamağı yapraktır. Yapraklar küçükten büyüğe yazılır.',
    S3 + not_('Aynı sayı kaç kez varsa yaprağı o kadar yazılır.'),
    ornek(1, 'Yukarıda kaç kişi 40 ve daha fazla ip atlamıştır?', [f'4 kökünde {len(kok_[4])}, 5 kökünde {len(kok_[5])} yaprak'], sum(v >= 40 for v in ip)),
    ornek(2, 'En çok ve en az atlayış arasındaki fark kaçtır?', [f'{max(ip)} − {min(ip)}'], max(ip) - min(ip)),
    dene('30 ile 40 arasında kaç veri vardır?', len(kok_[3]))
    + dene('Gösterimde 41 kaç kez yer alıyor?', ip.count(41))
    + dene('Kök 6, yaprak 0 hangi sayıdır?', '60')
    + hata('30 sayısı kök-yaprakta nasıl yazılır?', 'kök 3, yaprak yok', 'kök 3, yaprak 0', 'Birler basamağı 0 ise yaprak olarak 0 yazılır.'))

# ================= 4. Aritmetik ortalama =================
bilye = [3, 7, 2, 8]
m = ort(bilye)
assert m == 5


def kule(x, n, fazla_ust=None, eksik=0):
    g = []
    for i in range(n):
        renk = AA if fazla_ust is not None and i >= fazla_ust else KA
        g.append(dik(x, 172 - (i + 1) * 18, 36, 18, renk, A if renk == AA else K, 1.6, 3))
    return ''.join(g)


g = [yazi(130, 16, 'Kutulardaki bilyeler', KK, 15)]
for i, n in enumerate(bilye):
    x = 20 + i * 60
    g.append(kule(x, n, 5) + yazi(x + 18, 192, n, KK, 16))
g.append(cz(10, 172 - 5 * 18, 250, 172 - 5 * 18, A, 2, True))
g.append(ok(274, 120, 344) + yazi(309, 100, 'eşit', A, 13) + yazi(309, 147, 'paylaştır', A, 13))
g.append(yazi(505, 16, 'Her kutuda aynı sayı', KK, 15))
for i in range(4):
    x = 395 + i * 60
    g.append(kule(x, 5) + yazi(x + 18, 192, 5, KK, 16))
g.append(cz(385, 82, 625, 82, A, 2, True))
S4 = svg(650, 198, *g)
# denge
X = lambda v: 95 + v * 50
g = [cz(X(0), 56, X(10), 56, KOYU, 3)]
for v in range(11):
    g.append(cz(X(v), 52, X(v), 61) + yazi(X(v), 76, v, KOYU, 13))
for v in bilye:
    g.append(daire(X(v), 45, 9))
g.append(f'<path d="M{X(5)} 80l-16 24h32z" fill="{A}"/>' + yazi(X(5) + 30, 101, 'denge noktası = ortalama', A, 14, 'start'))
g.append(yazi((X(2) + X(5)) / 2, 18, 'solda: 3 + 2 = 5 birim', K, 14) + yazi((X(5) + X(8)) / 2 + 40, 18, 'sağda: 2 + 3 = 5 birim', K, 14))
S4b = svg(650, 108, *g)
assert sum(5 - v for v in bilye if v < 5) == sum(v - 5 for v in bilye if v > 5) == 5
o41, o42 = [12, 9, 15], [6, 8, 5, 9]
B4 = kutu(4, 'Aritmetik Ortalama',
    'Ortalama = verilerin toplamı ÷ veri sayısı. Toplamı herkese eşit paylaştırmak gibidir.',
    S4 + formul('(3 + 7 + 2 + 8) ÷ 4 = 20 ÷ 4 = 5') + S4b,
    ornek(1, 'Üç günde 12, 9 ve 15 ceviz toplandı. Günlük ortalama kaçtır?', [f'{sum(o41)} ÷ 3'], ort(o41)),
    ornek(2, '6, 8, 5, 9 sayılarının ortalaması kaçtır?', [f'{sum(o42)} ÷ 4'], f'{float(ort(o42)):g}'.replace('.', ',')),
    dene('4, 10, 7 sayılarının ortalaması kaçtır?', ort([4, 10, 7]))
    + dene('11, 3, 0, 6 sayılarının ortalaması kaçtır?', ort([11, 3, 0, 6]))
    + dene('Ortalaması 8 olan 5 sayının toplamı kaçtır?', 8 * 5)
    + hata('2, 0, 7 sayılarının ortalaması', '9 ÷ 2 = 4,5', '9 ÷ 3 = 3', '0 da bir veridir; veri sayısına katılır.'))

# ================= 5. Ortanca =================
t1 = [14, 9, 21, 11, 17]
t2 = [8, 15, 6, 12, 19, 10]


def kartlar(y, v, cift):
    g = []
    n = len(v)
    s = sorted(v)
    w, ara = 50, 62
    x0 = 340 - (n * ara - (ara - w)) / 2 + 40
    orta = [n // 2 - 1, n // 2] if cift else [n // 2]
    for i, a in enumerate(s):
        x = x0 + i * ara
        o = i in orta
        g.append(dik(x, y, w, 50, AA if o else '#fff', A if o else K, 3 if o else 1.6, 8) + yazi(x + w / 2, y + 33, a, KK, 21))
        if not o:
            g.append(cz(x + 7, y + 43, x + w - 7, y + 7, '#d02a2a', 2.2))
    return ''.join(g), x0, ara, w


k1, x0, ara, w = kartlar(30, t1, False)
k2, x1, _, _ = kartlar(140, t2, True)
g = [yazi(8, 16, f'Tek sayıda veri: {liste(t1)}', KK, 14, 'start'), yazi(8, 61, 'sırala', A, 15, 'start'), k1,
     yazi(x0 + 2 * ara + w / 2, 100, f'ortanca = {median(t1)}', A, 16),
     yazi(8, 128, f'Çift sayıda veri: {liste(t2)}', KK, 14, 'start'), yazi(8, 171, 'sırala', A, 15, 'start'), k2,
     yazi(x1 + 3 * ara - 6, 212, f'ortanca = (10 + 12) ÷ 2 = {median(t2):g}', A, 16)]
S5 = svg(660, 220, *g)
assert median(t1) == 14 and median(t2) == 11
o51, o52 = [7, 2, 9, 4, 5], [13, 20, 16, 11]
B5 = kutu(5, 'Ortanca',
    'Veriler küçükten büyüğe sıralanınca ortada kalan sayıdır. Ortada iki sayı kalırsa toplayıp 2’ye böl.',
    S5 + not_('İki uçtan birer birer sil: sona kalan ortadadır.'),
    ornek(1, f'{liste(o51)} verilerinin ortancası kaçtır?', [f'{liste(sorted(o51))}'], median(o51)),
    ornek(2, f'{liste(o52)} verilerinin ortancası kaçtır?', [f'{liste(sorted(o52))}', '(13 + 16) ÷ 2'], f'{median(o52):g}'.replace('.', ',')),
    dene('6, 1, 8 verilerinin ortancası kaçtır?', median([6, 1, 8]))
    + dene('30, 24, 27, 21, 35, 33 verilerinin ortancası?', f'{median([30,24,27,21,35,33]):g}'.replace('.', ','))
    + dene('5, 5, 9, 2, 7, 5, 8 verilerinin ortancası?', median([5, 5, 9, 2, 7, 5, 8]))
    + hata('9, 3, 5 verilerinin ortancası', '3', '5', 'Sıralamadan ortadaki alınmaz; önce 3, 5, 9 diye dizilir.'))
assert median([9, 3, 5]) == 5

# ================= 6. Tepe değer =================
p1 = [2, 3, 3, 4, 4, 4, 4, 5, 6]
p2 = [1, 2, 2, 2, 3, 4, 5, 5, 5]
p3 = [1, 2, 3, 4, 5, 6]
assert tepe(p1) == [4] and tepe(p2) == [2, 5] and tepe(p3) == []
g = []
for i, (v, ad, alt_) in enumerate(((p1, 'Bir tepe değer', 'tepe değer: 4'), (p2, 'İki tepe değer', 'tepe değerler: 2 ve 5'),
                                   (p3, 'Tepe değer yok', 'her sayı 1 kez'))):
    x = 6 + i * 218
    g.append(dik(x, 4, 204, 184, '#fff', '#a9d6de', 1.4, 10) + yazi(x + 102, 26, ad, KK, 15))
    g.append(nokta_g(x + 27, 136, v, 1, 6, 30, 9, '', K, 14))
    g.append(yazi(x + 102, 178, alt_, A, 14))
S6 = svg(656, 192, *g)
o61, o62 = [7, 4, 9, 7, 2, 7, 4], ['kedi', 'kuş', 'balık', 'kuş', 'kedi', 'kuş']
assert tepe(o61) == [7] and tepe(o62) == ['kuş']
B6 = kutu(6, 'Tepe Değer',
    'En çok tekrar eden veridir. Bir tane ya da birden çok olabilir; her veri birer kez geçiyorsa yoktur.',
    S6 + not_('Kategorik veride de bulunur: en çok söylenen grup adıdır.'),
    ornek(1, f'{liste(o61)} verilerinin tepe değeri kaçtır?', ['7 üç kez, 4 iki kez geçiyor.'], 7),
    ornek(2, f'Evcil hayvanlar: {liste(o62)}. Tepe değer nedir?', ['kuş 3, kedi 2, balık 1'], 'kuş'),
    dene('10, 12, 15, 12, 18 verilerinin tepe değeri?', tepe([10, 12, 15, 12, 18])[0])
    + dene('3, 8, 8, 1, 3 verilerinin tepe değeri?', '3 ve 8')
    + dene('21, 25, 29, 33 verilerinin tepe değeri?', 'yoktur')
    + hata('6, 6, 6, 9, 9 verilerinin tepe değeri', '3', '6', 'Tepe değer kaç kez geçtiği değil, en çok geçen verinin kendisidir.'))

# ================= 7. Açıklık ve dağılım =================
ada, can = [6, 7, 7, 7, 8], [3, 5, 7, 9, 11]
assert ort(ada) == ort(can) == 7 and aciklik(ada) == 2 and aciklik(can) == 8
g = [yazi(8, 40, 'Ada', KK, 17, 'start'), yazi(8, 62, 'ortalama 7', SOLUK, 12, 'start'),
     nokta_g(140, 80, ada, 2, 12, 46, 9, '', K),
     yazi(8, 158, 'Can', KK, 17, 'start'), yazi(8, 180, 'ortalama 7', SOLUK, 12, 'start'),
     nokta_g(140, 196, can, 2, 12, 46, 9, '', A)]
for y, lo, hi, renk in ((108, 6, 8, K), (226, 3, 11, A)):
    a, b = 140 + (lo - 2) * 46, 140 + (hi - 2) * 46
    g.append(f'<path d="M{a} {y}v7H{b}v-7" fill="none" stroke="{renk}" stroke-width="2"/>')
    g.append(yazi((a + b) / 2, y + 23, f'açıklık {hi - lo}', renk, 14))
S7 = svg(660, 260, yazi(370, 14, 'Beş turda atılan basket sayıları', KK, 14), '<g transform="translate(0,6)">' + ''.join(g) + '</g>')
o71 = [18, 25, 11, 30, 22]
B7 = kutu(7, 'Açıklık ve Dağılım',
    'Açıklık = en büyük veri − en küçük veri. Açıklık büyüdükçe veriler daha geniş bir aralığa yayılır.',
    S7 + not_('Ortalamalar eşit ama Ada’nın sayıları birbirine yakın, Can’ınkiler dağınık.'),
    ornek(1, f'{liste(o71)} verilerinin açıklığı kaçtır?', [f'{max(o71)} − {min(o71)}'], aciklik(o71)),
    ornek(2, 'K: 14, 15, 16 ve L: 5, 15, 25. Hangisi daha dağınıktır?', ['Açıklık: K için 2, L için 20'], 'L'),
    dene('44, 37, 52, 41 verilerinin açıklığı kaçtır?', aciklik([44, 37, 52, 41]))
    + dene('En küçüğü 13, açıklığı 9 olan verinin en büyüğü?', 13 + 9)
    + dene('8, 8, 8, 8 verilerinin açıklığı kaçtır?', 0)
    + hata('20, 3, 16, 9 verilerinin açıklığı', '20 − 9 = 11', '20 − 3 = 17', 'İlk ve son yazılan değil, en büyük ve en küçük veri kullanılır.'))

# ================= 8. Hangi ölçü uygun =================
u = [4, 5, 5, 6, 30]
assert ort(u) == 10 and median(u) == 5 and tepe(u) == [5]
X = lambda v: 40 + v * 19
g = [yazi(330, 16, 'Beş evdeki pencere sayısı: ' + liste(u), KK, 15), cz(X(0) - 10, 110, X(31) + 10, 110, KOYU, 1.6)]
for v in range(0, 31, 5):
    g.append(cz(X(v), 106, X(v), 116) + yazi(X(v), 132, v, KOYU, 13))
cc = Counter()
for v in u:
    g.append(daire(X(v), 101 - cc[v] * 19, 8.5))
    cc[v] += 1
g.append(f'<path d="M{X(5)} 136l-9 18h18z" fill="{K}"/>' + yazi(X(5), 172, 'ortanca 5', K, 15))
g.append(f'<path d="M{X(10)} 136l-9 18h18z" fill="{A}"/>' + yazi(X(10) + 14, 172, 'ortalama 10', A, 15, 'start'))
g.append(yazi(X(30), 82, 'uçtaki değer', A, 14) + cz(X(30), 87, X(30), 93, A, 2))
g.append(yazi(330, 196, 'Uçtaki değer ortalamayı kendine çeker; ortanca yerinde kalır.', KK, 14))
S8 = svg(660, 204, *g)
tbl = ('<table class="tb"><tr><th>Veri</th><th>Uygun ölçü</th></tr><tr><td>Nicel, uçta değer yok</td><td>ortalama</td></tr>'
       '<tr><td>Nicel, uçta değer var</td><td>ortanca</td></tr><tr><td>Kategorik</td><td>yalnız tepe değer</td></tr></table>')
o81 = [12, 13, 14, 15, 71]
B8 = kutu(8, 'Hangi Ölçü Uygun?',
    'Ölçü, veriyi iyi temsil etmeli. Diğerlerinden çok uzaktaki sayıya uçtaki değer denir.',
    S8 + tbl,
    ornek(1, f'{liste(o81)} için ortalama mı, ortanca mı daha uygundur?', ['71 uçtaki değerdir. Ortanca: ' + str(median(o81))], 'ortanca'),
    ornek(2, '“En çok hangi renk bisiklet var?” sorusunda hangi ölçü bulunur?', ['Renkler toplanıp bölünemez.'], 'tepe değer'),
    dene('“Okula en çok neyle geliniyor?” Hangi ölçü uygundur?', 'tepe değer')
    + dene('2, 40, 41, 43, 44 verilerinde uçtaki değer hangisi?', '2')
    + dene('8, 9, 10, 11, 12 için ortalama kaçtır? Uygun mu?', '10, uygun')
    + hata('Renk verisi: mor, mor, sarı. Ortalaması?', 'bulunur', 'bulunmaz', 'Ad olan veriler toplanamaz; yalnız tepe değer söylenir.'))

# ================= 9. Hatalı ve yanlı yorum =================
g = [yazi(160, 18, 'Okulda 60 öğrenci', KK, 15)]
for i in range(60):
    x, y = 26 + (i % 10) * 29, 42 + (i // 10) * 27
    sor = i % 10 >= 7 and i // 10 < 2
    g.append(daire(x, y, 10, A if sor else KA, KK, 1))
g.append(f'<rect x="{26+7*29-15}" y="28" width="{3*29+2}" height="56" rx="10" fill="none" stroke="{A}" stroke-width="3"/>')
g.append(yazi(160, 214, 'Yalnız servis durağındaki 6 kişiye soruldu.', A, 13))
g.append(dik(350, 32, 300, 60, '#fff', KK, 2, 12) + yazi(500, 56, '“6 kişiden 5’i servisle geliyor.', KK, 14) + yazi(500, 77, 'Okulun çoğu servisle geliyor!”', KK, 14))
g.append(f'<path d="M490 100h20v14h10l-20 16-20-16h10z" fill="{A}"/>')
g.append(dik(350, 138, 300, 68, '#fff3cf', A, 2, 12) + yazi(500, 162, 'Yanlı: sorulanlar okulu', KK, 14)
         + yazi(500, 182, 'temsil etmiyor. Her sınıftan', KK, 14) + yazi(500, 200, 'rastgele öğrenci seçilmeli.', KK, 14))
S9 = svg(660, 222, *g)
o92 = [40, 90, 95, 95, 100]
assert ort(o92) == 84 and sum(v < 84 for v in o92) == 1 and median(o92) == 95
B9 = kutu(9, 'Hatalı ve Yanlı Yorumlar',
    'Bir yoruma inanmadan sor: Kimlere soruldu? Kaç kişiye? Sonuç verinin söylediğinden fazlasını mı söylüyor?',
    S9,
    ornek(1, 'Veriler 2, 3, 3, 4, 18. “Ortalama 6, demek ki çoğu 6 civarında.” Doğru mu?', ['Dört veri 6’dan küçük.'], 'Yanlış'),
    ornek(2, 'Yalnız kütüphanedekilere “Kitap okumayı sever misin?” soruldu. Sorun ne?', ['Seçilenler okulu temsil etmiyor.'], 'Yanlı seçim'),
    dene(f'Puanlar {liste(o92)}; ortalama 84. Kaç puan ortalamanın altında?', 1)
    + dene('Tek gün yağmur yağdı. “Bu ay hep yağmurlu” denebilir mi?', 'hayır, veri çok az')
    + dene('A’nın ortalaması 8, B’ninki 6. A’daki her veri daha mı büyük?', 'bilinemez')
    + hata('A’nın açıklığı 2, B’ninki 9. “B daha başarılı.”', 'doğru', 'söylenemez', 'Açıklık başarıyı değil, verilerin ne kadar yayıldığını gösterir.'))

yaz(D, PID, 'İstatistiksel Araştırma', 'İstatistiksel Araştırma – Konu Özeti',
    ['Veri türleri', 'Nokta grafiği', 'Kök-yaprak', 'Ortalama', 'Ortanca', 'Tepe değer', 'Açıklık', 'Yorumlama'],
    '', 'İSTATİSTİKSEL ARAŞTIRMA', [[B1], [B2], [B3], [B4], [B5], [B6], [B7], [B8], [B9]], sinav='LGS', ders='6. Sınıf Matematik', tema='lgs')
