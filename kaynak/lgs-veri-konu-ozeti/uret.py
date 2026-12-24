"""8. Sınıf (LGS) Veri Analizi konu özeti (8 kutu, 8 sayfa). Kullanım: python3 uret.py  ->  konu-ozeti.html"""
import os, sys
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.path.insert(0, D)
sys.dont_write_bytecode = True
from ayt_ozet import *
from grafik import K, KK, AMBER, AK, MOR, KOYU, SOLUK, STIL, yazi, cz, dik, cubuk, anahtar, sutun, cizgi, pasta

PID = 'lgs-veri-analizi-konu-ozeti'
ACIK, DOLGU = '#ecf9fb', '#c9ecf1'
SAYAC = [0]


def s(x):
    return f'<span>{x}</span>'


def ff(*x):
    return formul(*[s(i) for i in x])


def kosul(m):
    return f'<div class="kural" style="font-size:13px">{m}</div>'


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


def svg(w, h, *g):
    return f'<svg class="graf" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{"".join(g)}</svg>'


def not_(x, y, x2, y2, m, hiza='start'):
    """açıklama balonu: (x,y) yazı, (x2,y2) gösterilen yer."""
    bx = x - 6 if hiza == 'start' else x + 6
    return (cz(bx, y - 4, x2, y2, AK, 1.2) + f'<circle cx="{x2}" cy="{y2}" r="3" fill="{AK}"/>'
            + yazi(x, y, m, 13, AK, hiza))


# ================= 1. Sütun grafiğinin parçaları =================
gun = ['Pzt', 'Salı', 'Çar', 'Per', 'Cuma']
kitap = [20, 35, 15, 40, 30]
X1 = 100
g = [yazi(X1 + 185, 16, 'Kütüphaneden ödünç alınan kitaplar', 14.5),
     sutun(X1, 48, 370, 148, gun, [kitap], 40, 5, 'Kitap sayısı'),
     not_(492, 22, 450, 14, 'başlık: ne ölçülmüş?'),
     cz(474, 66.5, 474, 85, AK, 1.6), cz(470, 66.5, 478, 66.5, AK, 1.6), cz(470, 85, 478, 85, AK, 1.6),
     not_(492, 76, 475, 75.75, 'iki çizgi arası: 5 kitap'),
     not_(492, 120, 417, 90, 'sütunun tepesi: 30'),
     not_(492, 213, 474, 210, 'yatay eksen: günler')]
S1 = svg(670, 218, *g)
assert max(kitap) == 40 and kitap[3] - kitap[2] == 25 and sum(kitap) == 140
assert kitap[1] == 35 and kitap[1] - kitap[0] == 15 and kitap[0] + kitap[1] == 55 and kitap[4] == 2 * kitap[2]
assert gun[kitap.index(min(kitap))] == 'Çar'

B1 = kutu(1, 'Sütun Grafiğini Okuma', 'Önce başlığı, eksen adlarını ve ölçeği oku; sonra sütunun tepesinden sola bak.',
    S1,
    ornek(1, 'Grafiğe göre en çok ve en az kitap alınan günler arasındaki fark kaçtır?', ['Perşembe 40, Çarşamba 15', '40 − 15'], '25'),
    ornek(2, 'Grafiğe göre beş günde toplam kaç kitap alınmıştır?', ['20 + 35 + 15 + 40 + 30'], '140'),
    dene('Salı günü, Pazartesiden kaç kitap fazla alınmıştır?', '15') + dene('Cuma günü alınan kitap, Çarşambadakinin kaç katıdır?', '2') + dene('Pazartesi ve Salı toplam kaç kitap alınmıştır?', '55')
    + hata('Ekseni 30’dan başlayan grafikte A sütunu 1, B sütunu 2 aralık (aralık: 10).', 'B, A’nın 2 katı', 'A = 40, B = 50', 'Sütun boylarını oranlamadan önce eksenin 0’dan başlayıp başlamadığına bak.'))


# ================= 2. Üç veri grubu: kümeli sütun =================
ay = ['Eylül', 'Ekim', 'Kasım']
sinif = [[30, 45, 50], [40, 35, 55], [20, 45, 60]]
g = [yazi(335, 15, 'Sınıfların okuduğu kitap sayıları', 14.5),
     anahtar(210, 40, ['8/A', '8/B', '8/C']),
     sutun(70, 74, 560, 148, ay, sinif, 60, 10, 'Kitap', deger=True, en=.66, boy=13.5)]
S2 = svg(670, 246, *g)
top = [sum(a) for a in sinif]
ayt = [sum(a[j] for a in sinif) for j in range(3)]
assert top == [125, 130, 125] and ayt == [90, 125, 165]
assert sinif[2][2] - sinif[2][0] == 40 and sinif[1][0] - sinif[2][0] == 20

B2 = kutu(2, 'En Fazla Üç Veri Grubu', 'Anahtardan hangi desenin hangi gruba ait olduğunu bul. Yan yana sütunlar grupları, yan yana kümeler zamanı karşılaştırır.',
    S2,
    ornek(1, 'Üç ayda toplam en çok kitabı hangi sınıf okumuştur?', ['8/A: 125, 8/B: 130, 8/C: 125'], '8/B'),
    ornek(2, 'Kasımda üç sınıfın okuduğu toplam kitap, Eylüldekinden kaç fazladır?', ['Kasım: 165, Eylül: 90', '165 − 90'], '75'),
    dene('Ekimde hangi iki sınıf eşit sayıda kitap okumuştur?', '8/A ve 8/C') + dene('8/C, Kasımda Eylüle göre kaç fazla kitap okumuştur?', '40') + dene('Ekimde üç sınıf toplam kaç kitap okumuştur?', '125')
    + hata('Eylülde en çok kitap okuyan sınıf', '8/A (ilk sütun)', '8/B', 'Sütunun sırasına değil, yüksekliğine ve anahtardaki desenine bak.'))


# ================= 3. Çizgi grafiği: artış, azalış, sabit =================
saat = ['08.00', '10.00', '12.00', '14.00', '16.00', '18.00']
sic = [6, 10, 16, 18, 18, 11]
x0, w, y0, h = 90, 550, 52, 150
g = [yazi(365, 16, 'Bir gün boyunca hava sıcaklığı', 14.5), cizgi(x0, y0, w, h, saat, [sic], 20, 4, 'Sıcaklık (°C)')]
X = lambda j: x0 + (j + .5) * w / 6
Y = lambda v: y0 + h - v / 20 * h
for j in range(5):
    fark = sic[j + 1] - sic[j]
    m, r = (f'+{fark}', KK) if fark > 0 else (f'−{-fark}', AK) if fark < 0 else ('sabit', SOLUK)
    mx, my = (X(j) + X(j + 1)) / 2, (Y(sic[j]) + Y(sic[j + 1])) / 2
    dx, dy = {1: (-17, -6), 2: (-17, -6), 0: (-17, -6), 3: (0, -12), 4: (22, -4)}[j]
    g.append(yazi(mx + dx, my + dy, m, 14, r))
for j, v in enumerate(sic):
    g.append(yazi(X(j) + (0 if j < 5 else 16), Y(v) + (20 if j < 5 else 14), f'{v}°', 12.5, KOYU))
S3 = svg(670, 228, *g)
fk = [b - a for a, b in zip(sic, sic[1:])]
assert fk == [4, 6, 2, 0, -7] and max(sic) - min(sic) == 12 and sic[-1] - sic[0] == 5

B3 = kutu(3, 'Çizgi Grafiği: Değişim', 'Çizgi yükseliyorsa artış, iniyorsa azalış, yataysa değişim yok. Zaman aralıkları eşitse dik parça daha büyük değişimdir.',
    S3,
    ornek(1, 'Sıcaklık iki saatte en çok hangi aralıkta artmıştır?', ['Artışlar: 4, 6, 2'], '10.00–12.00'),
    ornek(2, 'En yüksek ve en düşük sıcaklık arasındaki fark kaç derecedir?', ['18 − 6'], '12 °C'),
    dene('Sıcaklık hangi saat aralığında değişmemiştir?', '14.00–16.00') + dene('Sıcaklık 16.00–18.00 arasında kaç derece düşmüştür?', '7') + dene('18.00’deki sıcaklık, 08.00’dekinden kaç derece fazladır?', '5')
    + hata('En büyük değişim hangi aralıktadır?', '10.00–12.00', '16.00–18.00', 'Azalış da değişimdir: 7 derecelik düşüş, 6 derecelik artıştan büyüktür.'))


# ================= 4. İki çizgi: kesişim ve aradaki fark =================
hafta = ['1', '2', '3', '4', '5']
fa, fb = [8, 12, 18, 24, 28], [14, 16, 18, 20, 22]
x0, w, y0, h = 70, 440, 56, 156
g = [yazi(335, 16, 'İki fidanın boyu (cm)', 14.5), anahtar(220, 40, ['K fidanı', 'L fidanı'], 120, cizgi=True),
     cizgi(x0, y0, w, h, hafta, [fa, fb], 32, 4, 'cm'), yazi(x0 + w + 6, y0 + h + 18, 'hafta', 12, SOLUK, 'start')]
X = lambda j: x0 + (j + .5) * w / 5
Y = lambda v: y0 + h - v / 32 * h
for j in (0, 4):
    bx = X(j) + 14
    g.append(cz(bx, Y(fa[j]), bx, Y(fb[j]), KOYU, 1.6) + cz(bx - 5, Y(fa[j]), bx + 5, Y(fa[j])) + cz(bx - 5, Y(fb[j]), bx + 5, Y(fb[j])))
    g.append(yazi(bx + 9, (Y(fa[j]) + Y(fb[j])) / 2 + 5, f'{abs(fa[j]-fb[j])} cm', 13, KOYU, 'start'))
g.append(not_(525, 150, X(2) + 7, Y(18) + 5, 'kesişim: boylar eşit'))
S4 = svg(670, 236, *g)
assert [abs(a - b) for a, b in zip(fa, fb)] == [6, 4, 0, 4, 6] and fa[4] - fa[0] == 20 and fb[4] - fb[0] == 8
assert fa[3] - fb[3] == 4 and fb[1] - fa[1] == 4

B4 = kutu(4, 'İki Çizgiyi Karşılaştırma', 'Aynı noktadaki düşey aralık farkı gösterir. Çizgilerin kesiştiği yerde iki değer eşittir.',
    S4,
    ornek(1, 'Fidanların boyu hangi hafta eşittir?', ['Çizgiler 18 cm’de kesişir.'], '3. hafta'),
    ornek(2, '1. haftadan 5. haftaya hangi fidan daha çok uzamıştır?', ['K: 28 − 8 = 20 cm', 'L: 22 − 14 = 8 cm'], 'K fidanı'),
    dene('4. haftada K fidanı, L fidanından kaç cm uzundur?', '4') + dene('2. haftada hangi fidan uzundur, fark kaç cm’dir?', 'L, 4 cm') + dene('Hangi haftalarda K fidanı L’den kısadır?', '1 ve 2')
    + hata('1. haftada L uzundu; 5. haftada da L mi uzundur?', 'Evet, baştaki gibi', 'Hayır, K uzun', 'Kesişimden sonra üstteki çizgi değişir.'))


# ================= 5. Daire grafiği oluşturma: şeritten daireye =================
ulasim = [('Yürüyerek', 20, K), ('Servis', 10, AMBER), ('Otobüs', 6, '#ece6f6'), ('Bisiklet', 4, '#fff')]
assert sum(n for _, n, _ in ulasim) == 40
acilar = [n * 360 // 40 for _, n, _ in ulasim]
assert acilar == [180, 90, 54, 36]
g = [yazi(165, 18, '40 öğrenci okula nasıl geliyor?', 14.5)]
k_ = 0
for ad, n, r in ulasim:
    for _ in range(n):
        g.append(dik(45 + (k_ % 10) * 24, 34 + (k_ // 10) * 24, 24, 24, r, KK, 1))
        k_ += 1
for i, (ad, n, r) in enumerate(ulasim):
    px, py = 34 + (i % 2) * 150, 152 + (i // 2) * 24
    g.append(dik(px, py, 14, 14, r) + yazi(px + 20, py + 12, f'{ad}: {n}', 13, KOYU, 'start'))
g.append(f'<path d="M313 96h38" stroke="{AK}" stroke-width="3"/><path d="M363 96l-14 -7v14z" fill="{AK}"/>')
g.append(pasta(495, 112, 80, [(a, r, f'{a}°', ad if i != 3 else 'Bisiklet') for i, (a, (ad, n, r)) in enumerate(zip(acilar, ulasim))], 13))
g.append(yazi(335, 214, '1 öğrenci = 360° : 40 = 9°', 14, AK))
S5 = svg(670, 220, *g)
assert 360 // 24 * 8 == 120 and 15 * 360 // 60 == 90 and 7 * 360 // 36 == 70

B5 = kutu(5, 'Daire Grafiği Oluşturma', 'Dairenin tamamı (360°) toplam veriyi gösterir. Her dilim, verinin toplamdaki payı kadardır.',
    S5 + ff('dilimin açısı = (grubun sayısı : toplam) · 360°'),
    ornek(1, '24 kişiden 8’i çayı seçmiştir. Çay dilimi kaç derecedir?', ['360° : 24 = 15°', '8 · 15°'], '120°'),
    ornek(2, '60 ağacın 15’i çamdır. Çam dilimi kaç derecedir?', ['15/60 = 1/4', '360° : 4'], '90°'),
    dene('36 öğrenciden 7’si satranç oynuyor. Satranç dilimi kaç derecedir?', '70°') + dene('Bir grubun payı 1/5 ise dilimi kaç derecedir?', '72°') + dene('50 kişinin yarısı kadındır. Kadın dilimi kaç derecedir?', '180°')
    + hata('40 kişiden 10’u servisle geliyor. Servis dilimi kaç derecedir?', '10°', '90°', 'Kişi sayısı açı değildir; önce 1 kişiye düşen açıyı bul.'))


# ================= 6. Daire grafiğinden veriye: çift sayı doğrusu =================
g = [yazi(130, 18, '72 üyeli sanat kulübü', 14.5),
     pasta(130, 130, 82, [(150, K, '150°', ''), (120, AMBER, '120°', ''), (90, '#ece6f6', '90°', '')], 14)]
g.append(dik(30, 226, 13, 13, K) + yazi(48, 237, 'Koro', 12.5, KOYU, 'start') + dik(102, 226, 13, 13, AMBER) + yazi(120, 237, 'Resim', 12.5, KOYU, 'start')
         + dik(180, 226, 13, 13, '#ece6f6') + yazi(198, 237, 'Tiyatro', 12.5, KOYU, 'start'))
X = lambda a: 300 + a * 340 / 360
g.append(yazi(300, 62, 'açı', 13, SOLUK, 'start') + cz(300, 100, 640, 100, KOYU, 1.6) + cz(300, 140, 640, 140, KOYU, 1.6)
         + yazi(300, 190, 'üye sayısı', 13, SOLUK, 'start'))
for a in (0, 90, 120, 150, 360):
    uye = a * 72 // 360
    assert a * 72 % 360 == 0
    g.append(cz(X(a), 94, X(a), 146, KK, 1.4, '4 3' if 0 < a < 360 else ''))
    yk = 84 if a != 120 else 62
    g.append(yazi(X(a), yk, f'{a}°', 14, KK) + yazi(X(a), 166, str(uye), 15, K))
    if a == 120:
        g.append(cz(X(a), 67, X(a), 94, KK, 1, '2 3'))
g.append(yazi(470, 214, '5° açı = 1 üye', 15, AK))
S6 = svg(670, 244, *g)
assert [a * 72 // 360 for a in (150, 120, 90)] == [30, 24, 18]
assert 45 * 160 // 360 == 20 and 25 * 360 // 100 == 90 and 14 * 360 // 84 == 60

B6 = kutu(6, 'Daire Grafiğinden Sayıya', 'Açı ile sayı doğru orantılıdır: açı kaç katına çıkarsa sayı da o kadar katına çıkar.',
    S6 + ff('grubun sayısı = (dilimin açısı : 360°) · toplam'),
    ornek(1, 'Grafiğe göre koroda resimden kaç üye fazladır?', ['150° − 120° = 30°', '30° : 5° = 6'], '6'),
    ornek(2, 'Bir dilim 45°, toplam 160 kişi ise dilimde kaç kişi vardır?', ['45° = 360°’nin 1/8’i', '160 : 8'], '20'),
    dene('Bir daire grafiğinde %25’lik dilim kaç derecedir?', '90°') + dene('60°’lik dilim 14 kişiyse toplam kaç kişidir?', '84') + dene('Kulüpte tiyatroda kaç üye vardır?', '18')
    + hata('Bir dilim 90° ve toplam 200 kişi', '90 kişi', '50 kişi', '90°, dairenin dörtte biridir; 200’ün dörtte biri alınır.'))


# ================= 7. Gösterimler arası dönüşüm =================
ad = ['Portakal', 'Vişne', 'Elma', 'Şeftali']
say = [12, 9, 6, 3]
ac = [n * 360 // sum(say) for n in say]
assert sum(say) == 30 and ac == [144, 108, 72, 36]
g = [yazi(72, 20, '1) Tablo', 14, AK), yazi(320, 20, '2) Sütun grafiği', 14, AK), yazi(565, 20, '3) Daire grafiği', 14, AK),
     dik(8, 36, 132, 28, DOLGU, KK) + yazi(42, 55, 'Tat', 13) + yazi(112, 55, 'Kişi', 13)]
for i, (a, n) in enumerate(zip(ad, say)):
    g.append(dik(8, 64 + i * 28, 132, 28, '#fff', KK, 1) + yazi(42, 83 + i * 28, a, 12.5, KOYU) + yazi(112, 83 + i * 28, str(n), 14))
g.append(cz(78, 36, 78, 176, KK, 1))
g.append(sutun(196, 52, 244, 124, ad, [say], 12, 3, 'Kişi', en=.55, boy=11.5))
g.append(pasta(565, 112, 66, [(a, r, f'{a}°', d) for a, r, d in zip(ac, [K, AMBER, '#ece6f6', '#fff'], ['', '', '', ''])], 12.5))
for i, (a, r) in enumerate(zip(ad, [K, AMBER, '#ece6f6', '#fff'])):
    px, py = 500 + (i % 2) * 85, 192 + (i // 2) * 20
    g.append(dik(px, py - 11, 12, 12, r) + yazi(px + 17, py, a, 12, KOYU, 'start'))
g.append(yazi(225, 226, 'Aynı veri, üç gösterim: toplam 30 kişi, 1 kişi = 12°', 13.5))
S7 = svg(670, 232, *g)
assert 100 * 12 // 30 == 40 and 100 * 9 // 30 == 30 and 100 * 6 // 30 == 20 and 108 * 50 // 360 == 15

B7 = kutu(7, 'Gösterimi Dönüştürme', 'Gösterim değişir, veri değişmez: sütun boyu sayıyı, daire dilimi aynı sayının toplamdaki payını gösterir.',
    S7,
    ornek(1, 'Portakalı seçenler daire grafiğinde yüzde kaçtır?', ['12/30 = 4/10'], '%40'),
    ornek(2, 'Toplam 50 kişilik bir daire grafiğinde 108°’lik dilimin sütunu kaç birim boyunda olur? (1 birim = 1 kişi)', ['108/360 = 3/10', '50 · 3/10'], '15'),
    dene('Elmayı seçenler yüzde kaçtır?', '%20') + dene('Daire grafiğinde 90° ve 270°’lik iki dilim var. Küçüğün sütunu 8 birimse büyüğünki kaç birimdir?', '24') + dene('Vişne sütunu 2 birim uzasa, öteki sütunlar aynı kalsa toplam kaç kişi olur?', '32')
    + hata('Sütun grafiğinden daire grafiğine geçerken', '12 kişi = %12', '12 kişi = %40', 'Yüzde, sayının toplama (30) oranıyla bulunur.'))


# ================= 8. Hangi grafik uygun? =================
def cerceve(x, baslik, ic, arti, eksi):
    g = [dik(x, 4, 212, 222, '#fff', '#a9d6de', 1.4, 10), yazi(x + 106, 24, baslik, 14.5), ic]
    g.append(yazi(x + 12, 172, '✓ güçlü yanı', 12.5, '#12894f', 'start') + yazi(x + 12, 188, arti, 12, KOYU, 'start', 400))
    g.append(yazi(x + 12, 204, '✗ zayıf yanı', 12.5, '#c02626', 'start') + yazi(x + 12, 220, eksi, 12, KOYU, 'start', 400))
    return ''.join(g)


S8 = svg(670, 230,
         cerceve(4, 'Sütun', sutun(40, 44, 154, 92, ['A', 'B', 'C', 'D'], [[5, 8, 3, 6]], 8, 2, sayi=False),
                 'sayıları karşılaştırmak', 'bütündeki payı zor görülür'),
         cerceve(229, 'Çizgi', cizgi(265, 44, 154, 92, ['1', '2', '3', '4'], [[2, 4, 7, 5]], 8, 2, sayi=False),
                 'zamanla değişimi izlemek', 'pay göstermez'),
         cerceve(454, 'Daire', pasta(560, 94, 50, [(150, K, '', ''), (110, AMBER, '', ''), (100, '#ece6f6', '', '')]),
                 'parça–bütün ilişkisi', 'sayılar doğrudan okunmaz'))

B8 = kutu(8, 'Doğru Grafiği Seçme', 'Sorduğun soruya bak: karşılaştırma mı, zamanla değişim mi, bütünün paylaşımı mı?',
    S8,
    ornek(1, 'Bir bebeğin 12 ay boyunca kilosu hangi grafikle gösterilmelidir?', ['Aynı değerin zamanla değişimi izlenir.'], 'Çizgi grafiği'),
    ornek(2, 'Aylık harçlığın hangi kalemlere ne oranda harcandığı hangi grafikle gösterilmelidir?', ['Bütünün parçaları sorulur.'], 'Daire grafiği'),
    dene('5 ilin nüfusunu karşılaştırmak için hangi grafik uygundur?', 'Sütun grafiği') + dene('Bir ağacın yıllara göre boyu için hangi grafik uygundur?', 'Çizgi grafiği') + dene('Bir okulda kız ve erkek oranı için hangi grafik uygundur?', 'Daire grafiği')
    + hata('Yalnız daire grafiği verilmiş, toplam bilinmiyor.', 'Kişi sayısı okunur', 'Yalnız oran okunur', 'Daire grafiğinden sayı bulmak için toplam ya da bir grubun sayısı gerekir.'))

yaz(D, PID, 'Veri Analizi', 'Veri Analizi – Konu Özeti',
    ['Sütun grafiği', 'Üç veri grubu', 'Çizgi grafiği', 'Daire grafiği', 'Gösterimler arası dönüşüm', 'Grafik seçme'],
    '', 'VERİ ANALİZİ', [[B1], [B2], [B3], [B4], [B5], [B6], [B7], [B8]], sinav='LGS', ders='8. Sınıf Matematik', tema='lgs')
