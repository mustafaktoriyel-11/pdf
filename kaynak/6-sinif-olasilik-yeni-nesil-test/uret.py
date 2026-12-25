"""6. Sınıf Deneysel Olasılık yeni nesil test (20 soru, 4 şık). Kullanım: python3 uret.py  ->  test.html
Her cevap sorunun verilerinden kesirli (tam) aritmetikle hesaplanır; dört şıktan yalnız birinin doğru olduğu assert ile denetlenir."""
import os, sys
from collections import Counter
from fractions import Fraction as Q
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.dont_write_bytecode = True
from ayt_ozet import TEMALAR, kesir

PID = '6-sinif-olasilik-yeni-nesil-test'
K, KK, DOLGU, ACIK, KOYU = '#007A91', '#00525F', '#d4eef2', '#ecf9fb', '#222'
SARI, BEYAZ = '#ffe6a8', '#fff'


def k(a, b):
    return kesir(a, b)


def yuzde(x):
    return f'%{x}'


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



def elips(x, y, rx, ry, dolgu=DOLGU, renk=KK, kal=1.6):
    return f'<ellipse cx="{x:g}" cy="{y:g}" rx="{rx}" ry="{ry}" fill="{dolgu}" stroke="{renk}" stroke-width="{kal}"/>'


def yol(d, dolgu=DOLGU, renk=KK, kal=1.6):
    return f'<path d="{d}" fill="{dolgu}" stroke="{renk}" stroke-width="{kal}" stroke-linejoin="round"/>'


def cetele(x, y, n, boy=22):
    g = []
    for i in range(n):
        grup, j = divmod(i, 5)
        bx = x + grup * 36
        if j < 4:
            g.append(cz(bx + j * 7, y, bx + j * 7, y + boy, KK, 2.2))
        else:
            g.append(cz(bx - 4, y + boy - 4, bx + 25, y + 4, KK, 2.2))
    return ''.join(g)


def tablo_svg(satirlar, genis, yuk=30, boy=14):
    """satirlar[0] başlık satırı; hücre: metin ya da ('cetele', n)."""
    w = sum(genis)
    g = []
    for i, sat in enumerate(satirlar):
        x, y = (320 - w) / 2, 2 + i * yuk
        for j, h in enumerate(sat):
            g.append(dik(x, y, genis[j], yuk, DOLGU if i == 0 or j == 0 else BEYAZ, KK, 1.2))
            if isinstance(h, tuple):
                g.append(cetele(x + 12, y + 5, h[1], yuk - 10))
            else:
                g.append(yazi(x + genis[j] / 2, y + yuk / 2 + boy * .36, h, boy))
            x += genis[j]
    return svg(320, len(satirlar) * yuk + 4, *g)


# ===== 1 deney ve çıktı: silgi =====
def prizma(x, y, a, b, c):
    """ön yüz a×b, derinlik c."""
    d = c * .7
    return (cok([(x, y), (x + d, y - d), (x + a + d, y - d), (x + a, y)], ACIK)
            + cok([(x + a, y), (x + a + d, y - d), (x + a + d, y + b - d), (x + a, y + b)], '#b9dfe6')
            + dik(x, y, a, b))


s1 = svg(300, 92, prizma(80, 34, 110, 40, 34), yazi(135, 59, 'silgi', 15))
yuzler = ['büyük', 'büyük', 'orta', 'orta', 'küçük', 'küçük']
ekle('Dikdörtgen prizma biçimindeki bir silginin eş yüzleri aynı boydadır: 2 büyük, 2 orta, 2 küçük yüzü vardır. Silgi masaya atılıyor.', s1,
     'Üste gelen yüzün boyuna bakılırsa bu deneyin kaç farklı çıktısı olur?',
     [('2', 2), ('3', 3), ('4', 4), ('6', 6)], len(set(yuzler)), 'Çıktılar: büyük, orta, küçük. 3 tane.')

# ===== 2 çetele =====
c2 = {'▲': 9, '■': 7, '●': 12}
s2 = tablo_svg([['Şekil', 'Çetele'], *[[a, ('cetele', n)] for a, n in c2.items()]], (70, 150))
ekle('Bir kutudan şekilli kart çekilip şekline bakılıyor ve kart geri konuyor. Sonuçlar çeteleye yazılmıştır.', s2,
     'Bu deney kaç kez tekrarlanmıştır?', [('12', 12), ('24', 24), ('28', 28), ('33', 33)], sum(c2.values()),
     f'{" + ".join(map(str, c2.values()))} = {sum(c2.values())}')

# ===== 3 nokta grafiği =====
c3 = {1: 3, 2: 6, 3: 4, 4: 7}
g = [cz(40, 118, 280, 118, KOYU, 1.8)]
for i, (a, n) in enumerate(c3.items()):
    x = 70 + i * 60
    g += [daire(x, 108 - j * 14, 5.5, K, K) for j in range(n)]
    g.append(yazi(x, 137, str(a), 15))
g.append(yazi(160, 155, 'Üste gelen sayı', 12))
s3 = svg(320, 160, *g)
ekle('1’den 4’e kadar numaralı dört yüzlü bir zar atılmış, sonuçlar nokta grafiğinde gösterilmiştir.', s3,
     'Çift sayılar, tek sayılardan kaç kez fazla gelmiştir?', [('6', 6), ('7', 7), ('13', 13), ('20', 20)],
     c3[2] + c3[4] - c3[1] - c3[3], f'Çift: {c3[2]} + {c3[4]} = 13, tek: {c3[1]} + {c3[3]} = 7, fark 6.')

# ===== 4 listeden sıklık =====
liste = 'K S M K K M S K M K S K M K S'.split()
c4 = Counter(liste)
g = []
for i, h in enumerate(liste):
    x, y = 20 + (i % 8) * 38 + (19 if i >= 8 else 0), 4 + (i // 8) * 40
    g += [dik(x, y, 32, 32, BEYAZ, KK, 1.6, 6), yazi(x + 16, y + 22, h, 16)]
s4 = svg(320, 80, *g)


def uclu(a, b, c):
    return (f'K: {a}, S: {b}, M: {c}', (a, b, c))


ekle('Bir torbadan top çekilip rengi yazılıyor ve top geri konuyor (K: kırmızı, S: sarı, M: mavi).', s4,
     'Bu sonuçların sıklık tablosu aşağıdakilerden hangisidir?',
     [uclu(5, 6, 4), uclu(6, 5, 4), uclu(7, 3, 5), uclu(7, 4, 4)], (c4['K'], c4['S'], c4['M']),
     f'Sayınca K {c4["K"]}, S {c4["S"]}, M {c4["M"]} tanedir.')

# ===== 5 karton bardak (senaryo) =====
c5 = {'ağzı üstte': 4, 'ters': 10, 'yan yatık': 26}
def bardak(x, y, tur):
    if tur == 0:
        return yol(f'M{x-22} {y}L{x-14} {y+44}H{x+14}L{x+22} {y}Z') + elips(x, y, 22, 6, BEYAZ)
    if tur == 1:
        return yol(f'M{x-14} {y}L{x-22} {y+44}H{x+22}L{x+14} {y}Z') + elips(x, y, 14, 4, ACIK)
    return yol(f'M{x-22} {y+14}L{x+24} {y+24}V{y+44}L{x-22} {y+44}Z') + elips(x - 22, y + 29, 6, 15, BEYAZ)


s5 = svg(320, 126, *[bardak(58 + i * 102, 6, i) + yazi(58 + i * 102, 70, a, 13) + dik(20 + i * 102, 80, 76, 38, BEYAZ, KK, 1.4, 7)
                     + yazi(58 + i * 102, 106, f'{n} kez', 16) for i, (a, n) in enumerate(c5.items())])
ekle('Elif, boş bir karton bardağı 40 kez havaya atmış ve bardağın nasıl durduğunu kaydetmiştir.', s5,
     'Bardağın ters durmasının göreli sıklığı kaçtır?',
     [(k(1, 4), Q(1, 4)), (k(1, 3), Q(1, 3)), (k(5, 13), Q(5, 13)), (k(13, 20), Q(13, 20))],
     Q(c5['ters'], sum(c5.values())), f'10/40 = 1/4', senaryo=True)

# ===== 6 şişe çevirme: ondalık =====
s6 = svg(300, 108, yol('M70 10h16v16q14 10 14 24v46q0 6-6 6H62q-6 0-6-6V50q0-14 14-24Z', DOLGU), dik(68, 4, 20, 9, KK),
         yazi(206, 40, 'Atış: 50', 16), yazi(206, 68, 'Dik durma: 8', 16))
ekle('Yarısı su dolu bir şişe havaya atılıp masaya düşürülüyor.', s6, 'Şişenin dik durmasının göreli sıklığı ondalık gösterimle kaçtır?',
     [('0,08', Q(8, 100)), ('0,16', Q(16, 100)), ('0,19', Q(19, 100)), ('0,42', Q(42, 100))], Q(8, 50), '8/50 = 16/100 = 0,16')

# ===== 7 yüzde: sıklık tablosu =====
c7 = {'Ay': 9, 'Yıldız': 6, 'Bulut': 5}
s7 = tablo_svg([['Şekil', 'Sıklık'], *[[a, str(n)] for a, n in c7.items()]], (90, 90))
ekle('Bir bilgisayar programı her çalıştırıldığında ay, yıldız ya da bulut gösteriyor. 20 çalıştırmanın sonuçları tablodadır.', s7,
     'Deneye göre yıldız gösterilmesinin deneysel olasılığı yüzde kaçtır?',
     [('%6', 6), ('%25', 25), ('%30', 30), ('%45', 45)], Q(c7['Yıldız'], sum(c7.values())) * 100, '6/20 = 30/100 = %30')

# ===== 8 eksik sıklık =====
top, a8, c8 = 40, 14, 11
s8 = tablo_svg([['Hareket', 'Taş', 'Kâğıt', 'Makas', 'Toplam'], ['Sıklık', str(a8), '?', str(c8), str(top)]], (72, 56, 56, 56, 64))
ekle('Bir oyuncak robot her düğmeye basışta rastgele taş, kâğıt ya da makas gösteriyor.', s8,
     'Kâğıt göstermenin göreli sıklığı kaçtır?',
     [(k(11, 40), Q(11, 40)), (k(7, 20), Q(7, 20)), (k(3, 8), Q(3, 8)), (k(3, 5), Q(3, 5))],
     Q(top - a8 - c8, top), f'Kâğıt: 40 − 14 − 11 = 15; 15/40 = 3/8')

# ===== 9 kaşık: sayı bulma (senaryo) =====
s9 = svg(300, 82, elips(60, 36, 34, 24), elips(60, 36, 24, 15, ACIK), yol('M92 30L250 30q14 6 0 12L92 42Z'),
         yazi(175, 76, 'çukur yüz üstte: %35', 14))
ekle('Deniz, bir kaşığı 200 kez havaya atmış ve düştüğünde hangi yüzünün üstte olduğuna bakmıştır.', s9,
     'Çukur yüz kaç kez üste gelmiştir?', [('30', 30), ('35', 35), ('65', 65), ('70', 70)], Q(35, 100) * 200,
     '200’ün %35’i = 70', senaryo=True)

# ===== 10 mandal: tekrar sayısı =====
s10 = svg(300, 84, cok([(50, 14), (200, 30), (200, 40), (50, 30)]), cok([(50, 66), (200, 50), (200, 40), (50, 50)]),
          daire(128, 40, 12, BEYAZ), daire(128, 40, 4, KK), yazi(255, 32, 'yan: 12', 14), yazi(255, 54, '(0,3)', 14))
ekle('Bir mandal art arda atılıyor. Mandal 12 kez yan durmuştur ve yan durmanın göreli sıklığı 0,3 olarak hesaplanmıştır.', s10,
     'Mandal kaç kez atılmıştır?', [('15', 15), ('36', 36), ('40', 40), ('120', 120)], Q(12) / Q('0.3'),
     '0,3 = 3/10 = 12/40; 40 kez')

# ===== 11 aynı deney tekrar =====
ekle('Selin bir zarı 50 kez atmış ve 8 kez 6 gelmiştir. Aynı zarı 50 kez daha atacaktır.', '',
     'İkinci deney için hangisi söylenebilir?',
     [('6 yine tam 8 kez gelir.', 'tam8'), ('6 kesinlikle 8’den az gelir.', 'az'),
      ('6 kesinlikle 8’den çok gelir.', 'cok'), ('6, 8’den farklı sayıda gelebilir.', 'farkli')],
     'farkli', 'Rastgele deney tekrarlanınca sonuç değişebilir.', sirali=False)

# ===== 12 en büyük göreli sıklık (senaryo) =====
c12 = {'A': (9, 20), 'B': (13, 25), 'C': (19, 40), 'D': (23, 50)}
def dugme(x, y):
    return daire(x, y, 17) + ''.join(daire(x + dx, y + dy, 3, BEYAZ) for dx in (-5, 5) for dy in (-5, 5))


s12 = svg(320, 154, *[dik(6 + (i % 2) * 160, 4 + (i // 2) * 76, 148, 70, BEYAZ, KK, 1.6, 9)
                      + dugme(34 + (i % 2) * 160, 39 + (i // 2) * 76) + yazi(102 + (i % 2) * 160, 26 + (i // 2) * 76, a + ' grubu', 14)
                      + yazi(102 + (i % 2) * 160, 46 + (i // 2) * 76, f'{t} atışta', 13) + yazi(102 + (i % 2) * 160, 64 + (i // 2) * 76, f'{n} kez', 13)
                      for i, (a, (n, t)) in enumerate(c12.items())])
oran = {a: Q(n, t) for a, (n, t) in c12.items()}
ekle('Dört grup eş düğmeleri atıp işaretli yüzün kaç kez üste geldiğini saymıştır.', s12,
     'Hangi grupta işaretli yüzün göreli sıklığı en büyüktür?',
     [(a, oran[a]) for a in 'ABCD'], max(oran.values()), 'Yüzdeler: A %45, B %52, C %47,5, D %46. En büyük B.',
     senaryo=True, sirali=False)

# ===== 13 tekrar arttıkça =====
v13 = [(20, '0,70'), (40, '0,55'), (100, '0,61'), (200, '0,58')]
s13 = tablo_svg([['Atış sayısı', *[str(a) for a, _ in v13], '500'], ['Göreli sıklık', *[b for _, b in v13], '?']],
                (100, 40, 40, 40, 40, 40), 32, 13)
son = Q(v13[-1][1].replace(',', '.'))
s13s = [('0,28', Q('0.28')), ('0,59', Q('0.59')), ('0,90', Q('0.90')), ('0,98', Q('0.98'))]
ekle('Bir yüzü kırmızı, öbür yüzü beyaz bir pul atılıyor. Tabloda kırmızı yüzün üste gelme göreli sıklığı verilmiştir.', s13,
     '500 atış sonunda göreli sıklığın hangisi olması en çok beklenir?', s13s,
     min((d for _, d in s13s), key=lambda d: abs(d - son)), 'Tekrar arttıkça değerler yaklaşık 0,6 çevresinde toplanıyor.')

# ===== 14 iki kişinin sonuçlarını birleştirme =====
v14 = [('Sude', 40, 14), ('Arda', 60, 26)]
s14 = tablo_svg([['Kişi', 'Atış', 'Boyalı yüz üstte'], *[[a, str(t), str(n)] for a, t, n in v14]], (80, 70, 150))
ekle('Sude ile Arda, bir yüzü boyalı aynı fasulye tanesini atmıştır. İkisinin sonuçları tek deney gibi birleştirilecektir.', s14,
     'Birleştirilen sonuçlara göre boyalı yüzün deneysel olasılığı yüzde kaçtır?',
     [('%35', 35), ('%37', 37), ('%39', 39), ('%40', 40)], Q(sum(n for *_, n in v14), sum(t for _, t, _ in v14)) * 100,
     '(14 + 26) / (40 + 60) = 40/100 = %40')

# ===== 15 baştan sayılan göreli sıklıktan son atışlar (senaryo) =====
v15 = [(20, '0,60'), (50, '0,44')]
say15 = [Q(t) * Q(o.replace(',', '.')) for t, o in v15]
s15 = tablo_svg([['Baştan beri atış', *[str(t) for t, _ in v15]], ['Göreli sıklık', *[o for _, o in v15]]], (150, 60, 60), 34)
ekle('Umut bir deniz kabuğunu 50 kez atmış, açık yüzün üstte olma göreli sıklığını 20. ve 50. atıştan sonra, ilk atıştan başlayarak hesaplamıştır.', s15,
     'Son 30 atışın kaçında açık yüz üste gelmiştir?', [('10', 10), ('12', 12), ('22', 22), ('28', 28)],
     say15[1] - say15[0], '50 × 0,44 = 22 ve 20 × 0,60 = 12. 22 − 12 = 10', senaryo=True)

# ===== 16 en yakın tahmin =====
tahm = {'Ali': 20, 'Bade': 30, 'Can': 45, 'Deniz': 66}
acilan, resimli = 200, 66
g = [yol('M30 16Q70 2 100 18Q130 2 170 16V84Q130 70 100 86Q70 70 30 84Z', BEYAZ), cz(100, 18, 100, 86),
     cok([(42, 60), (58, 36), (68, 50), (76, 42), (88, 60)])]
g += [cz(112, 32 + i * 12, 158, 32 + i * 12, KK, 1.4) for i in range(4)]
g += [yazi(245, 40, f'{acilan} açışta', 15), yazi(245, 64, f'{resimli} resimli', 15)]
s16 = svg(320, 90, *g)
gercek = Q(resimli, acilan) * 100
yakin_ = min(tahm, key=lambda a: abs(tahm[a] - gercek))
ekle('Bir sözlüğün rastgele bir sayfası 200 kez açılıp sayfada resim olup olmadığına bakılıyor. Deneyden önceki tahminler: '
     + ', '.join(f'{a} %{v}' for a, v in tahm.items()) + '.', s16,
     'Deney sonucuna en yakın tahmini kim yapmıştır?', [(a, a) for a in ('Bade', 'Ali', 'Can', 'Deniz')], yakin_,
     '66/200 = %33. En yakın tahmin %30: Bade.', sirali=False)

# ===== 17 kalem: beklenen sayı (senaryo) =====
den, boz, yeni = 50, 3, 1000
def kalem(x, y, bozuk):
    f = '#f0a81c' if bozuk else DOLGU
    return dik(x, y, 9, 21, f, KK, 1.2) + cok([(x, y + 21), (x + 9, y + 21), (x + 4.5, y + 29)], f, KK, 1.2)


bozuklar = (7, 23, 41)
assert len(bozuklar) == boz
s17 = svg(320, 188, *[kalem(43 + (i % 10) * 25, 4 + (i // 10) * 32, i in bozuklar) for i in range(den)],
          yazi(160, 182, f'Denenen {den} kalemin {boz}’ü yazmıyor.', 14))
ekle('Bir fabrikada rastgele seçilen 50 kalem denenmiş, 3 tanesinin yazmadığı görülmüştür.', s17,
     'Bu sonuca göre aynı üretimden 1000 kalemin yaklaşık kaçının yazmaması beklenir?',
     [('3', 3), ('20', 20), ('30', 30), ('60', 60)], Q(boz, den) * yeni, '1000 = 20 × 50, yaklaşık 20 × 3 = 60', senaryo=True)

# ===== 18 göreli sıklığı verilen olayı bulma =====
c18 = {1: 7, 2: 9, 3: 4, 4: 8, 5: 6, 6: 6}
s18 = tablo_svg([['Sayı', 'Sıklık'], *[[str(a), str(n)] for a, n in c18.items()]], (90, 90))
def sik18(ad, kosul_):
    return (ad, Q(sum(n for a, n in c18.items() if kosul_(a)), sum(c18.values())))


ss18 = [sik18('3’ten küçük sayı gelmesi', lambda a: a < 3), sik18('4’ten büyük sayı gelmesi', lambda a: a > 4),
        sik18('3’ün katı gelmesi', lambda a: a % 3 == 0), sik18('Tek sayı gelmesi', lambda a: a % 2 == 1)]
ekle('1’den 6’ya kadar numaralı bir zar atılmış, sonuçlar sıklık tablosuna yazılmıştır.', s18,
     'Aşağıdaki olaylardan hangisinin göreli sıklığı <span class="us">' + k(2, 5) + '</span> olur?', ss18, Q(2, 5),
     '40 atışın 2/5’i 16’dır. 3’ten küçük (1 ve 2): 7 + 9 = 16.', sirali=False)

# ===== 19 külah: iki olayın beklenen farkı (senaryo) =====
yan_, ust_, az_, cokk = 31, 19, 50, 400
assert yan_ + ust_ == az_
s19 = svg(320, 170, yol('M82 8L28 130H136Z'), elips(82, 130, 54, 13, ACIK), yazi(82, 164, f'ağzı altta: {ust_}', 14),
          yol('M172 78L288 36V120Z'), elips(288, 78, 13, 42, BEYAZ), yazi(236, 164, f'yan yatık: {yan_}', 14))
ekle('Karton bir külah 50 kez atılmış, 19 kez ağzı altta, 31 kez yan yatık durmuştur. Aynı külah 400 kez atılacaktır.', s19,
     'Yan durma sayısının ağzı altta durma sayısından yaklaşık kaç fazla olması beklenir?',
     [('12', 12), ('48', 48), ('96', 96), ('152', 152)], (Q(yan_, az_) - Q(ust_, az_)) * cokk,
     '400 = 8 × 50; yan ≈ 248, altta ≈ 152; fark 96', senaryo=True)

# ===== 20 tohum: karar =====
th = {'X': (40, 34), 'Y': (50, 41)}
def paket(x, ad, ek, cim):
    y = 6
    filiz = (cz(x + 65, 96, x + 65, 66, KK, 2.4) + yol(f'M{x+65} 74Q{x+40} 72 {x+38} 52Q{x+62} 52 {x+65} 74Z', ACIK)
             + yol(f'M{x+65} 68Q{x+90} 66 {x+92} 44Q{x+68} 46 {x+65} 68Z', ACIK) + cz(x + 42, 96, x + 88, 96, KK, 2.4))
    return (dik(x, y, 130, 156, BEYAZ, KK, 1.8, 8) + dik(x, y, 130, 28, DOLGU, KK, 1.8, 8) + yazi(x + 65, 25, ad + ' tohumu', 14)
            + filiz + yazi(x + 65, 124, f'{ek} ekildi', 14) + yazi(x + 65, 148, f'{cim} çimlendi', 14))


s20 = svg(320, 168, *[paket(14 + i * 162, a, e, c) for i, (a, (e, c)) in enumerate(th.items())])
en = max(th, key=lambda a: Q(th[a][1], th[a][0]))
bek = Q(th[en][1], th[en][0]) * 200
ss = [('Y tohumu, 164', ('Y', 164)), ('X tohumu, 170', ('X', 170)), ('Y tohumu, 191', ('Y', 191)), ('X tohumu, 194', ('X', 194))]
ekle('Bir bahçıvan iki çeşit tohumu denemiştir. Çimlenme olasılığı daha büyük görünen tohumdan 200 tane ekecektir.', s20,
     'Hangi tohumu seçmeli ve yaklaşık kaçının çimlenmesini beklemelidir?', ss, (en, bek),
     'X: 34/40 = %85, Y: 41/50 = %82. X seçilir; 200’ün %85’i 170.', sirali=False)

# ---------- denetim ----------
assert len(SORU) == 20
senaryolu = [i for i, z in enumerate(SORU, 1) if z['senaryo']]
assert 6 <= len(senaryolu) <= 7, senaryolu
anahtar = ''.join(z['harf'] for z in SORU)
print(anahtar)
assert Counter(anahtar) == Counter(A=5, B=5, C=5, D=5), Counter(anahtar)
assert not any(anahtar[i] == anahtar[i + 1] == anahtar[i + 2] for i in range(18)), anahtar


# ---------- sayfa ----------
# sütun altı boşluğu için: soru no -> (şekil üstü/altı boşluk, soru altı boşluk)
ARA = {1: (22, 48), 2: (22, 28), 3: (8, 56), 4: (18, 28), 5: (0, 38), 6: (0, 38), 7: (5, 28), 8: (20, 52), 9: (15, 52), 10: (25, 28),
       11: (0, 58), 12: (8, 50), 13: (16, 28), 14: (0, 42), 15: (5, 38), 17: (0, 58), 18: (10, 28), 19: (15, 58), 20: (15, 28)}
def soru(n, z):
    k = 1 if n in (11, 18, 20) else 2 if n in (4, 14, 17, 19) else 4
    m, alt = ARA.get(n, (0, 28))
    sekil = f'<div style="padding:{m}px 0">{z["sekil"]}</div>' if z['sekil'] else ''
    return (f'<div class="soru" style="padding-bottom:{alt}px"><span class="no">{n}</span><p>{z["metin"]}</p>{sekil}<p>{z["sor"]}</p>'
            f'<div class="siklar" style="grid-template-columns:repeat({k},1fr)">'
            + ''.join(f'<div class="sik"><b>{h})</b> {o}</div>' for h, o in zip('ABCD', z['sik'])) + '</div></div>')


KIR = (3, 5, 8, 11, 14, 17, 19)
sorular = ''.join(('<div style="break-after:column"></div>' if i in KIR else '') + soru(i, z) for i, z in enumerate(SORU, 1))
tablo = ('<table class="anahtar">' + ''.join(
    '<tr>' + ''.join(f'<th>{i + j + 1}</th>' for j in range(10)) + '</tr><tr>'
    + ''.join(f'<td>{SORU[i + j]["harf"]}</td>' for j in range(10)) + '</tr>' for i in (0, 10)) + '</table>')
cozumler = ''.join(f'<div class="cozum"><b>{i}.</b> {z["cozum"]}</div>' for i, z in enumerate(SORU, 1))

CSS = TEMALAR['lgs'] + '''
.serit{background:var(--mz1);border-left-color:var(--mavi)}
.sorular{column-rule-color:#c4e3e8;font-size:14px;line-height:1.5;height:auto}
.soru{margin:0;padding-bottom:28px}.soru p{margin:0 0 6px}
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
     '<meta name="ust-yazi" content="6. Sınıf Matematik • Deneysel Olasılık"><meta name="tema" content="lgs">'
     f'<meta name="qr" content="https://pdf.mustafaktoriyel.com/k/{PID}/">'
     f'<link rel="stylesheet" href="../sablon.css"><title>Deneysel Olasılık – Yeni Nesil Test</title><style>{CSS}</style></head><body>'
     '<div class="baslik-kutusu"><img class="logo-tam" src="../logo-tam.png" alt="mustafaktoriyel"><div><h1>6. Sınıf Matematik<br>'
     'Deneysel Olasılık – Yeni Nesil Test</h1><div class="alt">Deney ve çıktı&nbsp;• Kaydetme&nbsp;• Göreli sıklık&nbsp;• Deneysel olasılık&nbsp;• '
     'Tekrar sayısı&nbsp;• Tahmin&nbsp;• Karar</div></div></div>'
     '<div class="bilgi"><span class="a">Adı Soyadı:</span><span class="b">Sınıf:</span><span class="c">No:</span><span class="d">Süre: 40 dk</span></div>'
     '<div class="serit">Bu test <b>20 sorudan</b> oluşmaktadır. Her sorunun yalnızca bir doğru cevabı vardır. '
     'Önce <b>Deneysel Olasılık Konu Özetini</b> gözden geçirmen önerilir.</div>'
     f'<div class="bolum">DENEYSEL OLASILIK <span class="t">(Sorular 1–20)</span></div><div class="sorular">{sorular}</div>'
     f'<div style="break-before:page"></div><div class="bolum">CEVAP ANAHTARI</div>{tablo}'
     f'<div class="bolum">KISA ÇÖZÜMLER</div><div class="cozumler">{cozumler}</div></body></html>')
with open(os.path.join(D, 'test.html'), 'w', encoding='utf-8') as f:
    f.write(H)
print(anahtar, 'senaryolu:', senaryolu)
