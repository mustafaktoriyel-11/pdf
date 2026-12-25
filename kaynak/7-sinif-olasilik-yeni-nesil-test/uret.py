"""7. Sınıf Teorik Olasılık yeni nesil test (20 soru, 4 şık). Kullanım: python3 uret.py  ->  test.html
Her cevap sorunun verilerinden kesirli (tam) aritmetikle yeniden hesaplanır; yalnız bir şık doğru olduğu assert ile denetlenir."""
import math, os, sys
from collections import Counter
from fractions import Fraction as Q
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.dont_write_bytecode = True
from ayt_ozet import TEMALAR, kesir

PID = '7-sinif-olasilik-yeni-nesil-test'
K, KK, DOLGU, ACIK, KOYU = '#007A91', '#00525F', '#d4eef2', '#ecf9fb', '#222'
SARI, GRI = '#ffe6a8', '#c3d3d7'


# ---------- SVG ----------
def svg(w, h, *g):
    assert w <= 322
    return f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}">{"".join(g)}</svg>'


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


# ---------- olasılık yardımcıları ----------
k = kesir


def P(cikti, kosul):
    cikti = list(cikti)
    return Q(sum(1 for c in cikti if kosul(c)), len(cikti))


def on(x):
    """'0,36' / '%12' yazımının tam değeri."""
    return Q(x[1:]) / 100 if x.startswith('%') else Q(x.replace(',', '.'))


def say(*a):
    return [(str(x), Q(x)) for x in a]


def ondalik(*a):
    return [(x, on(x)) for x in a]


def kesirler(*a):
    return [(k(x, y), Q(x, y)) for x, y in a]


def dilim(cx, cy, r, a0, a1, dolgu):
    """açı: 12 yönünden saat yönünde, derece."""
    n = lambda a: (cx + r * math.sin(math.radians(a)), cy - r * math.cos(math.radians(a)))
    (x0, y0), (x1, y1) = n(a0), n(a1)
    return (f'<path d="M{cx:g} {cy:g}L{x0:.2f} {y0:.2f}A{r} {r} 0 {int(a1 - a0 > 180)} 1 {x1:.2f} {y1:.2f}Z" '
            f'fill="{dolgu}" stroke="{KK}" stroke-width="1.5" stroke-linejoin="round"/>')


def yildiz(x, y, r, dolgu=K):
    ps = [(x + (r if i % 2 == 0 else r * .45) * math.sin(i * math.pi / 5),
           y - (r if i % 2 == 0 else r * .45) * math.cos(i * math.pi / 5)) for i in range(10)]
    return cok(ps, dolgu, KK, 1)


def duzgun(x, y, r, n, don=0, dolgu=DOLGU):
    return cok([(x + r * math.sin(math.radians(don + 360 * i / n)), y - r * math.cos(math.radians(don + 360 * i / n)))
                for i in range(n)], dolgu, KK, 2)


def tablo_svg(satirlar, gen, yuk=30, boy=14):
    g, y = [], 2
    for i, sat in enumerate(satirlar):
        x = 2
        for m, w in zip(sat, gen):
            g.append(dik(x, y, w, yuk, DOLGU if i == 0 else '#fff', KK, 1.4) + yazi(x + w / 2, y + yuk / 2 + 5, m, boy))
            x += w
        y += yuk
    return svg(sum(gen) + 4, y + 2, *g)


# ===== 1 olayın çıktı sayısı =====
KOSE = {'üçgen': 3, 'daire': 0, 'kare': 4, 'elips': 0, 'beşgen': 5, 'altıgen': 6}


def sekil(ad, x, y):
    if ad == 'daire':
        return daire(x, y, 22)
    if ad == 'elips':
        return f'<ellipse cx="{x}" cy="{y}" rx="26" ry="17" fill="{DOLGU}" stroke="{KK}" stroke-width="2"/>'
    n = KOSE[ad]
    return duzgun(x, y + (4 if n == 3 else 0), 25, n, 45 if n == 4 else 0)


s = svg(294, 156, *[dik(4 + (i % 3) * 98, 4 + (i // 3) * 78, 90, 70, '#fff', KK, 1.8, 9)
                    + sekil(a, 49 + (i % 3) * 98, 39 + (i // 3) * 78) for i, a in enumerate(KOSE)])
ekle('Şekildeki eş kartlardan biri, üzerleri görülmeden seçiliyor.', s,
     '“Köşesi olan bir şekil gelmesi” olayının kaç çıktısı vardır?', say(3, 4, 5, 6),
     Q(sum(1 for n in KOSE.values() if n > 0)), 'Üçgen, kare, beşgen, altıgen: 4 çıktı.')

# ===== 2 akvaryum =====
BALIK = list('TGGTGGGTGG')


def balik(x, y, t):
    r = '#e8871e' if t == 'T' else '#e3ecee'
    return (f'<path d="M{x+11} {y}l13 -9v18z" fill="{r}" stroke="{KK}" stroke-width="1.3"/>'
            f'<ellipse cx="{x}" cy="{y}" rx="15" ry="10" fill="{r}" stroke="{KK}" stroke-width="1.3"/>' + daire(x - 7, y - 2, 1.8, KK, KK, 0))


s = svg(296, 150, dik(3, 3, 290, 144, ACIK, KK, 2, 12),
        *[balik(32 + (i % 5) * 54 + (i // 5 % 2) * 10, 44 + (i // 5) * 60, t) for i, t in enumerate(BALIK)])
ekle('Akvaryumdaki balıkların bir kısmı turuncu, kalanı gridir. Balıklardan biri kepçeyle rastgele alınıyor.', s,
     'Alınan balığın turuncu olma olasılığı kaçtır?', kesirler((1, 7), (1, 5), (3, 10), (3, 7)),
     P(BALIK, lambda t: t == 'T'), f'10 balığın 3’ü turuncudur: {k(3, 10)}')

# ===== 3 kareli kâğıt: yüzde =====
BOYALI = {1, 3, 7, 11, 14, 18, 22}
s = svg(204, 204, *[dik(2 + (i % 5) * 40, 2 + (i // 5) * 40, 40, 40, K if i in BOYALI else '#fff') for i in range(25)])
ekle('Eş karelerden oluşan şekilden rastgele bir kare seçiliyor.', s, 'Seçilen karenin boyalı olma olasılığı yüzde kaçtır?',
     ondalik('%28', '%35', '%70', '%72'), Q(len(BOYALI), 25), f'{k(7, 25)} = {k(28, 100)} = %28')

# ===== 4 olasılık olamayan =====
ss = [('0', Q(0)), ('0,07', on('0,07')), ('%100', on('%100')), (k(7, 6), Q(7, 6))]
ekle('Aşağıda dört sayı verilmiştir.', '', 'Bunlardan hangisi bir olayın olasılığı <u>olamaz</u>?',
     [(a, not 0 <= v <= 1) for a, v in ss], True, f'{k(7, 6)} sayısı 1’den büyüktür.', sirali=False)

# ===== 5 kermes çekilişi (senaryo) =====
BILET, ZEYNEP = 50, {4, 13, 21, 27, 38, 46}
s = svg(312, 148, *[dik(6 + (i % 10) * 30, 6 + (i // 10) * 28, 27, 23, SARI if i in ZEYNEP else '#fff', KK, 1.3, 4)
                    for i in range(BILET)])
ekle(f'Kermeste numaralı {BILET} biletten biri çekilecektir. Zeynep’in aldığı biletler sarıyla gösterilmiştir.', s,
     'Zeynep’in çekilişi kazanma olasılığı kaçtır?', ondalik('%6', '%12', '%44', '%50'),
     Q(len(ZEYNEP), BILET), f'{k(6, 50)} = {k(12, 100)} = %12', senaryo=True)

# ===== 6 tümleyen =====
kat = 3
ekle(f'Bir A olayının olasılığı, tümleyeninin olasılığının {kat} katıdır.', '', 'A olayının olasılığı kaçtır?',
     ondalik('0,25', '0,5', '0,75', '0,8'), Q(kat, kat + 1),
     'İkisinin toplamı 1’dir: 1’i 4 eş parçaya böl; 3 parça A, 1 parça tümleyendir: 0,75.')

# ===== 7 eşit olasılık: kalemlikler =====
KALEMLIK = {'P': (4, 3, 2), 'R': (5, 2, 2), 'T': (3, 3, 4), 'V': (3, 3, 3)}
TON = ['#e9787a', '#4d86d9', '#f2c14e']
AD_ = 'KMS'  # kırmızı, mavi, sarı


def kalemlik(x, y, ad, say_):
    renkler = [i for i, n in enumerate(say_) for _ in range(n)]
    renkler = [renkler[(j * 3) % len(renkler)] if len(renkler) % 3 else renkler[j] for j in range(len(renkler))]
    assert sorted(renkler) == [i for i, n in enumerate(say_) for _ in range(n)]
    n, g = len(renkler), ''
    for j, r_ in enumerate(renkler):
        px = x + 70 - n * 6 + j * 12
        g += dik(px, y + 16, 9, 56, TON[r_], KK, 1) + cok([(px, y + 16), (px + 4.5, y + 4), (px + 9, y + 16)], '#f3dcc0', KK, 1)
        g += yazi(px + 4.5, y + 50, AD_[r_], 9, KOYU)
    return g + dik(x + 8, y + 62, 124, 34, ACIK, KK, 1.8, 6) + yazi(x + 70, y + 85, ad + ' kalemliği', 13)


s = svg(300, 214, *[kalemlik(4 + (i % 2) * 152, 4 + (i // 2) * 106, h, v) for i, (h, v) in enumerate(KALEMLIK.items())])
ekle('Kalemlerin üzerinde K (kırmızı), M (mavi), S (sarı) harfleri vardır. Her kalemlikten rastgele bir kalem alınacaktır.', s,
     'Hangi kalemlikte üç rengin gelme olasılıkları birbirine eşittir?',
     [(h, len(set(v)) == 1) for h, v in KALEMLIK.items()], True,
     'V kalemliğinde her renkten 3 kalem vardır.', sirali=False)

# ===== 8 boncuk çekme deneyi (senaryo) =====
SONUC = {'Kırmızı': 18, 'Yeşil': 22, 'Mavi': 10}
s = tablo_svg([['Renk'] + list(SONUC), ['Gelme sayısı'] + [str(v) for v in SONUC.values()]], (108, 66, 58, 58), 34, 13)
ekle('Elif, bir kutudan rastgele bir boncuk çekip rengini not ediyor ve boncuğu geri atıyor. 50 çekilişin sonucu tablodadır.', s,
     'Kırmızı boncuk gelmesinin göreli sıklığı kaçtır?', ondalik('0,36', '0,44', '0,56', '0,64'),
     Q(SONUC['Kırmızı'], sum(SONUC.values())), '18 : 50 = 0,36', senaryo=True)

# ===== 9 ayrık çift: balonlar =====
BALON = [('sarı', 1), ('mor', 0), ('turkuaz', 1), ('sarı', 0), ('mor', 0), ('turkuaz', 0), ('sarı', 1), ('mor', 0)]
BTON = {'sarı': '#f7d46a', 'mor': '#b79ae0', 'turkuaz': '#7fc9d3'}


def balon(x, y, renk, yz):
    g = (cz(x, y + 26, x - 3, y + 46, KK, 1.2) + f'<ellipse cx="{x}" cy="{y}" rx="25" ry="27" fill="{BTON[renk]}" stroke="{KK}" stroke-width="1.6"/>')
    return g + (yildiz(x, y - 7, 9, '#fff') if yz else '') + yazi(x, y + 16, renk, 9, KOYU)


s = svg(296, 160, *[balon(40 + (i % 4) * 72, 30 + (i // 4) * 80, *b) for i, b in enumerate(BALON)])
CIFTLER = [('Sarı balon – yıldızlı balon', lambda b: b[0] == 'sarı', lambda b: b[1]),
           ('Mor balon – yıldızlı balon', lambda b: b[0] == 'mor', lambda b: b[1]),
           ('Turkuaz balon – yıldızsız balon', lambda b: b[0] == 'turkuaz', lambda b: not b[1]),
           ('Sarı balon – yıldızsız balon', lambda b: b[0] == 'sarı', lambda b: not b[1])]
ekle('Şekildeki balonlardan biri rastgele seçiliyor.', s, 'Aşağıdaki olay çiftlerinden hangisi ayrıktır?',
     [(a, not any(f(b) and g_(b) for b in BALON)) for a, f, g_ in CIFTLER], True,
     'Yıldızlı mor balon yoktur.', sirali=False)

# ===== 10 deney sayısı =====
DENEY = {'Ali': 20, 'Buse': 80, 'Cem': 300, 'Derya': 1200}
s = tablo_svg([['Öğrenci'] + list(DENEY), ['Çevirme sayısı'] + [f'{v:,}'.replace(',', '\u00a0') for v in DENEY.values()]],
              (112, 48, 48, 48, 54), 34, 13)
en = max(DENEY, key=DENEY.get)
ekle('Dört öğrenci aynı çarkı çevirip “mavi” gelmesinin göreli sıklığını hesaplayacaktır.', s,
     'Kimin bulduğu değerin teorik olasılığa en yakın olması beklenir?', [(a + '’' + {'Ali': 'nin', 'Buse': 'nin', 'Cem': 'in', 'Derya': 'nın'}[a], a == en) for a in DENEY], True,
     'Deney sayısı arttıkça göreli sıklık teorik olasılığa yaklaşır: en çok çeviren Derya’dır.', sirali=False)

# ===== 11 ortak çıktılar: takvim =====
GUNLER, ILK = range(1, 31), 2  # ayın 1'i çarşamba
ADLAR = ['Pzt', 'Sal', 'Çar', 'Per', 'Cum', 'Cmt', 'Paz']
g = [dik(2 + i * 43, 2, 43, 24, K, KK, 1.2) + yazi(23.5 + i * 43, 19, a, 12, '#fff') for i, a in enumerate(ADLAR)]
for n in GUNLER:
    i = n - 1 + ILK
    g.append(dik(2 + (i % 7) * 43, 26 + (i // 7) * 27, 43, 27, '#fff', KK, 1) + yazi(23.5 + (i % 7) * 43, 45 + (i // 7) * 27, str(n), 13))
s = svg(305, 164, *g)
sali = {n for n in GUNLER if ADLAR[(n - 1 + ILK) % 7] == 'Sal'}
sonra = {n for n in GUNLER if n > 15}
ekle('Takvimdeki 30 günden biri kurayla seçiliyor. A olayı “salı günü”, B olayı “ayın 15’inden sonraki bir gün” seçilmesidir.', s,
     'A ile B olaylarının kaç ortak çıktısı vardır?', say(2, 4, 15, 19), Q(len(sali & sonra)),
     'Salılar 7, 14, 21, 28’dir; 15’ten sonra olanlar 21 ve 28: 2 tane.')

# ===== 12 puan zarfları (senaryo) =====
PUAN = [20, 50, 10, 30, 5, 25, 50, 10, 40]


def zarf(x, y, p):
    return (dik(x, y, 54, 44, SARI, KK, 1.8, 5)
            + f'<path d="M{x} {y + 3}L{x + 27} {y + 19}L{x + 54} {y + 3}" fill="none" stroke="{KK}" stroke-width="1.3"/>'
            + yazi(x + 27, y + 38, str(p), 17))


s = svg(304, 108, *[zarf(4 + (i % 5) * 60 + (i // 5) * 30, 4 + (i // 5) * 54, p) for i, p in enumerate(PUAN)])
ekle('Bir yarışmada her zarfın içinde, üzerinde yazan kadar puan vardır. Yarışmacı eş zarflardan birini rastgele seçiyor.', s,
     'Yarışmacının en az 30 puan alma olasılığı kaçtır?', kesirler((2, 9), (1, 3), (4, 9), (5, 9)),
     P(PUAN, lambda p: p >= 30), f'30, 40, 50 ve 50 yazan 4 zarf vardır: {k(4, 9)}', senaryo=True)

# ===== 13 olasılıktan sayı =====
TUM, OB = 24, Q(3, 8)


def cicek(x, y):
    return ''.join(daire(x + 8 * math.cos(t * math.pi / 3), y + 8 * math.sin(t * math.pi / 3), 6, '#eef3f4', KK, 1) for t in range(6)) + daire(x, y, 4.5, GRI, KK, 1)


s = svg(304, 120, *[cicek(22 + (i % 8) * 37, 22 + (i // 8) * 38) for i in range(TUM)])
ekle(f'Bir sepette {TUM} karanfil vardır. Rastgele alınan bir karanfilin beyaz olma olasılığı {k(3, 8)} olarak veriliyor. (Şekilde renkler gösterilmemiştir.)', s,
     'Sepette kaç beyaz karanfil vardır?', say(8, 9, 15, 16), TUM * OB, f'24 · {k(3, 8)} = 9'.replace('·', '×'))

# ===== 14 en olası olay: sekizgen çark =====
SEKIZ = range(1, 9)
g = []
for n in SEKIZ:
    g.append(cok([(110, 100)] + [(110 + 94 * math.sin(math.radians(45 * (n - 1) + d)), 100 - 94 * math.cos(math.radians(45 * (n - 1) + d))) for d in (0, 45)],
                 DOLGU if n % 2 else '#fff'))
    m = math.radians(45 * n - 22.5)
    g.append(yazi(110 + 62 * math.sin(m), 106 - 62 * math.cos(m), str(n), 18))
s = svg(220, 200, *g, daire(110, 100, 7, KOYU, KOYU))
OLAY = [('6’dan büyük sayı gelmesi', lambda n: n > 6), ('3’ün katı gelmesi', lambda n: n % 3 == 0),
        ('Asal sayı gelmesi', lambda n: n in (2, 3, 5, 7)), ('8 gelmemesi', lambda n: n != 8)]
assert all(all(n % d for d in range(2, n)) == (n in (2, 3, 5, 7)) for n in range(2, 9))
olas = [P(SEKIZ, f) for _, f in OLAY]
ekle('Sekiz eş bölmeli çark bir kez çevriliyor.', s, 'Aşağıdaki olaylardan hangisinin olasılığı en büyüktür?',
     [(a, o == max(olas)) for (a, _), o in zip(OLAY, olas)], True,
     f'Olasılıklar sırasıyla {k(2, 8)}, {k(2, 8)}, {k(4, 8)}, {k(7, 8)}’dir.', sirali=False)

# ===== 15 torbaya ekleme (senaryo) =====
KIR_, MAV = 3, 9
s = svg(280, 150, f'<path d="M96 24Q140 40 184 24L172 44Q262 74 250 122Q240 148 140 148Q40 148 30 122Q18 74 108 44Z" fill="{ACIK}" stroke="{KK}" stroke-width="2"/>',
        cz(104, 44, 176, 44, KK, 4),
        *[daire(66 + (i % 6) * 30, 80 + (i // 6) * 34, 13, '#e9787a' if i in (1, 6, 10) else '#4d86d9') for i in range(12)])
ekle('Ozan’ın torbasında 3 kırmızı, 9 mavi eş top vardır. Ozan, rastgele çekilen topun kırmızı olma olasılığını ' + k(1, 2) + ' yapmak istiyor.', s,
     'Torbaya kaç kırmızı top eklemelidir?', say(6, 9, 12, 15),
     Q(next(e for e in range(50) if Q(KIR_ + e, KIR_ + MAV + e) == Q(1, 2))),
     f'6 eklenince 9 kırmızı, 9 mavi olur: {k(9, 18)} = {k(1, 2)}', senaryo=True)

# ===== 16 otopark (senaryo) =====
ARAC = {'Beyaz': 14, 'Siyah': 10, 'Gri': 11, 'Kırmızı': 5}
s = tablo_svg([['Renk', 'Araç sayısı']] + [[a, str(v)] for a, v in ARAC.items()], (130, 130), 25, 13.5)
ekle('Bir otoparktaki araçların renklerine göre sayıları tablodadır. Bu araçlardan biri rastgele seçiliyor.', s,
     'Seçilen aracın beyaz <u>olmama</u> olasılığı kaçtır?', ondalik('%35', '%60', '%65', '%74'),
     1 - Q(ARAC['Beyaz'], sum(ARAC.values())), f'40 aracın 26’sı beyaz değildir: {k(26, 40)} = %65', senaryo=True)

# ===== 17 sıralama =====
KLM = {'K': Q(3, 5), 'L': on('%55'), 'M': on('0,62')}
sira = sorted(KLM, key=KLM.get)
s = svg(312, 78, *[dik(5 + i * 105, 5, 95, 68, '#fff', KK, 1.8, 9) + yazi(52 + i * 105, 27, 'O(' + h + ')', 14) for i, h in enumerate('KLM')],
          yazi(52, 46, '3', 16), cz(40, 52, 64, 52), yazi(52, 68, '5', 16), yazi(157, 58, '%55', 19), yazi(262, 58, '0,62', 19))
ekle('K, L ve M olaylarının olasılıkları kartlarda verilmiştir.', s, 'Bu olayların <u>en az</u> olasıdan en çok olasıya sıralanışı hangisidir?',
     [(', '.join(o), list(o) == sira) for o in ('KLM', 'LKM', 'LMK', 'MKL')], True,
     'K = 0,60; L = 0,55; M = 0,62 olduğundan sıra L, K, M’dir.', sirali=False)

# ===== 18 asansör (senaryo) =====
KAT = range(1, 10)
SECENEK = [('4’ten büyük numaralı kat', {n for n in KAT if n > 4}), ('Tek numaralı kat', {n for n in KAT if n % 2}),
           ('3’ün katı olan kat', {n for n in KAT if n % 3 == 0}), ('1 ya da 9 numaralı kat', {1, 9})]
A_ = {n for n in KAT if n % 2 == 0}
s = svg(160, 196, dik(2, 2, 156, 192, ACIK, KK, 2, 16),
        *[daire(34 + (i % 3) * 46, 144 - (i // 3) * 48, 18, '#fff', KK, 2) + yazi(34 + (i % 3) * 46, 150 - (i // 3) * 48, str(n), 17)
          for i, n in enumerate(KAT)], yazi(80, 184, 'ASANSÖR', 12))
s = s.replace('width="160" height="196"', 'width="106" height="130"')
ekle('Asansörde 1’den 9’a kadar kat düğmelerinden birine rastgele basılıyor. A olayı “çift numaralı kat” seçilmesidir.', s,
     'Hangi olay A ile ayrıktır ama A’nın tümleyeni <u>değildir</u>?',
     [(a, not (A_ & b) and (A_ | b) != set(KAT)) for a, b in SECENEK], True,
     '1 ve 9 çift değildir; 3, 5, 7 dışarıda kaldığı için tümleyen de değildir.', sirali=False, senaryo=True)

# ===== 19 göreli sıklık ile teorik fark =====
DILIM, YIL, ATIS, GELEN = 5, 2, 200, 74
g = [dilim(100, 98, 90, i * 72, (i + 1) * 72, '#fff') for i in range(DILIM)]
for i in (0, 2):
    m = math.radians(i * 72 + 36)
    g.append(yildiz(100 + 56 * math.sin(m), 98 - 56 * math.cos(m), 17))
s = svg(200, 192, *g, daire(100, 98, 6, KOYU, KOYU))
ekle(f'Beş eş bölmeli çark {ATIS} kez çevrilmiş ve {GELEN} kez yıldız gelmiştir.', s,
     'Yıldız gelmesinin göreli sıklığı ile teorik olasılığı arasındaki fark kaçtır?', ondalik('0,03', '0,26', '0,37', '0,4'),
     abs(Q(GELEN, ATIS) - Q(YIL, DILIM)), 'Teorik: 2 : 5 = 0,4. Göreli sıklık: 74 : 200 = 0,37. Fark 0,03.')

# ===== 20 kampanya çarkı (senaryo) =====
N, YZ, OAY = 16, 4, Q(5, 16)
g = [dilim(110, 108, 102, i * 22.5, (i + 1) * 22.5, '#fff') for i in range(N)]
for i in (1, 5, 9, 14):
    m = math.radians(i * 22.5 + 11.25)
    g.append(yildiz(110 + 81 * math.sin(m), 108 - 81 * math.cos(m), 11))
assert len((1, 5, 9, 14)) == YZ
s = svg(220, 214, *g, daire(110, 108, 7, KOYU, KOYU))
ekle(f'Bir marketin 16 eş bölmeli çarkında yıldızlı bölmeler gösterilmiştir. Diğer bölmelerin her birinde ay ya da güneş vardır. '
     f'Ay gelme olasılığı {k(5, 16)} olarak veriliyor.', s, 'Güneş gelme olasılığı kaçtır?', kesirler((1, 4), (5, 16), (7, 16), (11, 16)),
     Q(N - YZ - int(N * OAY), N), f'Ay 5, yıldız 4 bölmede; güneş 16 − 9 = 7 bölmede: {k(7, 16)}', senaryo=True)

# ---------- denetim ----------
assert len(SORU) == 20
senaryolu = [i for i, z in enumerate(SORU, 1) if z['senaryo']]
assert 6 <= len(senaryolu) <= 7, senaryolu
anahtar = ''.join(z['harf'] for z in SORU)
assert Counter(anahtar) == Counter(A=5, B=5, C=5, D=5), Counter(anahtar)
assert not any(anahtar[i] == anahtar[i + 1] == anahtar[i + 2] for i in range(18)), anahtar


# ---------- sayfa ----------
K_SUTUN = {9: 1, 10: 2, 14: 1, 17: 2, 18: 1}
def soru(n, z):
    k = K_SUTUN.get(n, 4)
    return (f'<div class="soru"><span class="no">{n}</span><p>{z["metin"]}</p>{z["sekil"]}<p>{z["sor"]}</p>'
            f'<div class="siklar" style="grid-template-columns:repeat({k},1fr)">'
            + ''.join(f'<div class="sik"><b>{h})</b> {o}</div>' for h, o in zip('ABCD', z['sik'])) + '</div></div>')


KIR = (3, 5, 8, 11, 14, 16, 19)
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
.sik{white-space:nowrap}
.us{white-space:nowrap}
sup{font-size:.74em}
.ifade{text-align:center;font-size:19px;font-weight:700;color:var(--lacivert);background:var(--mz1);border:1px solid var(--kenar);border-radius:9px;padding:13px 6px;margin:6px 0 9px}
.anahtar{width:calc(100% - 2px)!important}.anahtar th,.anahtar td{border-color:#8fc6cf}
.cozumler{font-size:12.8px;line-height:19px}.cozum{margin-bottom:9px}
body>.serit,body>.bolum,.baslik-kutusu{margin-right:2px}
'''
H = ('<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8">'
     '<meta name="ust-yazi" content="7. Sınıf Matematik • Olasılık"><meta name="tema" content="lgs">'
     f'<meta name="qr" content="https://pdf.mustafaktoriyel.com/k/{PID}/">'
     f'<link rel="stylesheet" href="../sablon.css"><title>Teorik Olasılık – Yeni Nesil Test</title><style>{CSS}</style></head><body>'
     '<div class="baslik-kutusu"><img class="logo-tam" src="../logo-tam.png" alt="mustafaktoriyel"><div><h1>7. Sınıf Matematik<br>'
     'Teorik Olasılık – Yeni Nesil Test</h1><div class="alt">Örnek uzay&nbsp;• Olasılık hesabı&nbsp;• Göreli sıklık&nbsp;• '
     'Tümleyen olay&nbsp;• Eşit olasılık&nbsp;• Ayrık olaylar</div></div></div>'
     '<div class="bilgi"><span class="a">Adı Soyadı:</span><span class="b">Sınıf:</span><span class="c">No:</span><span class="d">Süre: 40 dk</span></div>'
     '<div class="serit">Bu test <b>20 sorudan</b> oluşmaktadır. Her sorunun yalnızca bir doğru cevabı vardır. '
     'Önce <b>Teorik Olasılık Konu Özetini</b> gözden geçirmen önerilir.</div>'
     f'<div class="bolum">OLASILIK <span class="t">(Sorular 1–20)</span></div><div class="sorular">{sorular}</div>'
     f'<div style="break-before:page"></div><div class="bolum">CEVAP ANAHTARI</div>{tablo}'
     f'<div class="bolum">KISA ÇÖZÜMLER</div><div class="cozumler">{cozumler}</div></body></html>')
with open(os.path.join(D, 'test.html'), 'w', encoding='utf-8') as f:
    f.write(H)
print(anahtar, 'senaryolu:', senaryolu)
