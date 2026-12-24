"""5. Sınıf Veriden Olasılığa konu özeti (8 kutu, 8 sayfa). Kullanım: python3 uret.py  ->  konu-ozeti.html"""
import math, os, sys
from fractions import Fraction as Q
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.dont_write_bytecode = True
from ayt_ozet import *

PID = '5-sinif-olasilik-konu-ozeti'
K, KK, KA, A, AA, KOYU, SOLUK = '#007A91', '#00525F', '#c9ecf1', '#a86400', '#ffe6a8', '#222', '#5f7378'
RENK = {'K': '#e4574c', 'M': '#3d7fd6', 'Y': '#2f9e62', 'S': '#f2c230', 'T': '#f08a2c', 'R': '#8a5cc2', 'P': '#e572a8', 'G': '#9aa7ab'}
HARF = {'R': 'Mo'}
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
            f'<div style="flex:1;min-height:56px;display:flex;flex-direction:column;margin:0 12px 10px;border:1px dashed #9fc9d1;border-radius:10px;'
            f'background:#fff radial-gradient(#b4d3d9 1px,transparent 1.2px) 0 0/18px 18px"><span style="align-self:flex-start;background:#fff;padding:2px 8px;border-radius:10px;font-size:12px;color:{SOLUK}">İşlem alanın</span></div>')


# ---------- SVG ----------
def svg(w, h, *g):
    return f'<svg class="graf" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{"".join(g)}</svg>'


def yazi(x, y, m, renk=KK, boy=15, hiza='middle'):
    return (f'<text x="{x:g}" y="{y:g}" text-anchor="{hiza}" font-family="DejaVu Sans" font-size="{boy}" '
            f'font-weight="700" fill="{renk}">{m}</text>')


def cz(a, b, c, d, renk=KK, kal=1.6):
    return f'<line x1="{a:g}" y1="{b:g}" x2="{c:g}" y2="{d:g}" stroke="{renk}" stroke-width="{kal}" stroke-linecap="round"/>'


def dik(x, y, w, h, dolgu='#fff', renk=KK, kal=1.6, rx=0):
    return f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{rx}" fill="{dolgu}" stroke="{renk}" stroke-width="{kal}"/>'


def daire(x, y, r, dolgu, renk=KK, kal=1.6):
    return f'<circle cx="{x:g}" cy="{y:g}" r="{r:g}" fill="{dolgu}" stroke="{renk}" stroke-width="{kal}"/>'


def bilye(x, y, c, r=13):
    """renkli bilye; içinde renk harfi (siyah-beyaz çıktıda da sayılabilsin)."""
    return (daire(x, y, r, RENK[c], '#333', 1) + daire(x - r * .42, y - r * .42, r * .17, '#fff', 'none', 0)
            + yazi(x, y + r * .36, HARF.get(c, c), '#222' if c == 'S' else '#fff', r * (.8 if c in HARF else .95)))


def bilyeler(x, y, dizi, sutun, r=13, ara=2):
    """alt sıradan yukarı dizilir; (x,y) alt sol bilyenin merkezi."""
    d = 2 * r + ara
    return ''.join(bilye(x + (i % sutun) * d, y - (i // sutun) * d, c, r) for i, c in enumerate(dizi))


def kavanoz(x, y, w, h):
    return (dik(x + w * .2, y, w * .6, 14, '#b9dfe6', KK, 1.8, 4)
            + dik(x, y + 14, w, h - 14, '#f4fcfd', KK, 2.2, 18))


def dilim(cx, cy, r, a, b, dolgu):
    """a, b: tur kesri (0 üstte, saat yönünde)."""
    P = lambda t: (cx + r * math.sin(2 * math.pi * t), cy - r * math.cos(2 * math.pi * t))
    (x1, y1), (x2, y2) = P(a), P(b)
    return (f'<path d="M{cx} {cy}L{x1:.2f} {y1:.2f}A{r} {r} 0 {int(b - a > .5)} 1 {x2:.2f} {y2:.2f}Z" fill="{dolgu}" '
            f'stroke="#fff" stroke-width="2"/>')


def ibre(cx, cy, r, t):
    x, y = cx + r * math.sin(2 * math.pi * t), cy - r * math.cos(2 * math.pi * t)
    return (cz(cx, cy, x, y, KOYU, 5) + daire(cx, cy, 8, '#fff', KOYU, 3)
            + daire(x, y, 4.5, KOYU, KOYU, 1))


NOKTA = {1: [(0, 0)], 2: [(-1, -1), (1, 1)], 3: [(-1, -1), (0, 0), (1, 1)], 4: [(-1, -1), (1, -1), (-1, 1), (1, 1)],
         5: [(-1, -1), (1, -1), (0, 0), (-1, 1), (1, 1)], 6: [(-1, -1), (1, -1), (-1, 0), (1, 0), (-1, 1), (1, 1)]}


def zar(x, y, s, n, dolgu='#fff'):
    return dik(x, y, s, s, dolgu, KK, 2, s * .18) + ''.join(
        daire(x + s / 2 + i * s * .27, y + s / 2 + j * s * .27, s * .085, KK, KK, 0) for i, j in NOKTA[n])


def kosul(m):
    return f'<div class="kural" style="font-size:12.5px;color:{SOLUK}">{m}</div>'


def yuzde(x):
    v = x * 100
    assert v.denominator == 1
    return f'%{v.numerator}'


# ================= 1. Olay ve olası durumlar =================
yuzler = range(1, 7)
cift = [n for n in yuzler if n % 2 == 0]
g = [yazi(325, 18, 'Deneme: bir zar atılıyor', KK, 16)]
for n in yuzler:
    x = 34 + (n - 1) * 102
    g.append(zar(x, 36, 72, n, AA if n in cift else '#fff'))
    g.append(yazi(x + 36, 128, str(n), A if n in cift else KK, 18))
g.append(f'<path d="M20 140v10H630v-10" fill="none" stroke="{KK}" stroke-width="2"/>')
g.append(yazi(325, 172, f'{len(yuzler)} olası durum', KK, 16))
g.append(dik(190, 186, 270, 34, AA, A, 1.6, 10) + yazi(325, 209, 'Olay: çift sayı gelmesi → 2, 4, 6', '#6b4a00', 14))
S1 = svg(650, 226, *g)
assert cift == [2, 4, 6] and [n for n in yuzler if n > 4] == [5, 6] and [n for n in yuzler if n < 3] == [1, 2]
assert len(('kırmızı', 'sarı', 'yeşil')) == 3 and len({'kırmızı'} | {'mavi'}) == 2
B1 = kutu(1, 'Olay ve Olası Durumlar',
          'Bir denemede çıkabilecek her sonuç bir <u>olası durumdur</u>.<br>Merak ettiğin sonuç ya da sonuçlar ise <u>olaydır</u>.',
          S1,
          ornek(1, 'Bir madenî para atılıyor. Olası durumlar nelerdir?', ['Üste yazı ya da tura gelir.'], '2 olası durum: yazı, tura'),
          ornek(2, 'Zar atılıyor. “4’ten büyük sayı gelmesi” olayında hangi sonuçlar vardır?', ['1, 2, 3, 4 olmaz.'], '5 ve 6'),
          dene('Trafik ışığına bakınca kırmızı, sarı ya da yeşil görülür. Kaç olası durum vardır?', '3')
          + dene('Zar atılıyor. “3’ten küçük sayı gelmesi” olayında hangi sonuçlar var?', '1 ve 2')
          + dene('Haftanın günlerinden biri rastgele seçiliyor. Kaç olası durum var?', '7')
          + hata('Torbada 3 kırmızı, 1 mavi bilye var. Çekilen bilyenin <u>rengi</u> için kaç olası durum vardır?', '4', '2',
                 'Sorulan renk: kırmızı ya da mavi.'))


# ================= 2. İmkânsız ve kesin =================
def kav2(x, dizi, baslik, soru, sonuc, deger, r, d):
    g = [yazi(x + 98, 18, baslik, KK, 14), kavanoz(x + 48, 28, 100, 112), bilyeler(x + 70, 124, dizi, 3, 13)]
    g.append(dik(x + 6, 152, 184, 82, d, r, 1.8, 10))
    g.append(yazi(x + 98, 172, soru, KOYU, 12.5) + yazi(x + 98, 198, sonuc, r, 16) + yazi(x + 98, 223, deger, KK, 14))
    return ''.join(g)


S2 = svg(650, 238,
         kav2(10, 'Y' * 6, 'Kavanozda hep yeşil', 'Yeşil bilye çekmek', 'KESİN', 'olasılığı 1 = %100', '#1d7a48', '#e2f5ea'),
         kav2(227, 'Y' * 6, 'Aynı kavanoz', 'Kırmızı bilye çekmek', 'İMKÂNSIZ', 'olasılığı 0 = %0', '#b4342b', '#fdeceb'),
         kav2(444, 'YKYYKY', 'Karışık kavanoz', 'Kırmızı bilye çekmek', 'OLABİLİR', '0 ile 1 arasında', A, '#fff3cf'))
assert all(n < 7 for n in yuzler) and 7 not in yuzler
B2 = kutu(2, 'İmkânsız ve Kesin Olaylar',
          'Hiç gerçekleşemeyen olay <u>imkânsız olaydır</u>; olasılığı 0’dır.<br>Mutlaka gerçekleşen olay <u>kesin olaydır</u>; olasılığı 1’dir.',
          S2,
          ornek(1, 'Zar atınca 7 gelmesi nasıl bir olaydır?', ['Zarda 7 yazan yüz yok.'], 'İmkânsız: %0'),
          ornek(2, 'Zar atınca 7’den küçük sayı gelmesi nasıl bir olaydır?', ['1’den 6’ya hepsi 7’den küçük.'], 'Kesin: %100'),
          dene('Pazartesiden sonraki günün salı olması nasıl bir olaydır?', 'kesin')
          + dene('Yalnız limonlu şeker olan kavanozdan çilekli şeker çekmek nasıl bir olaydır?', 'imkânsız')
          + dene('Atılan parada tura gelmesi kesin mi, imkânsız mı?', 'ikisi de değil')
          + hata('Torbada 99 sarı, 1 mor bilye var. Sarı çekmek kesin midir?', 'Kesin', 'Kesin değil',
                 'Bir tane olsa da mor bilye gelebilir.'))


# ================= 3. Olasılık spektrumu =================
g = ['<defs><linearGradient id="sp" x1="0" x2="1"><stop offset="0" stop-color="#e8f7f9"/><stop offset="1" stop-color="#007A91"/></linearGradient></defs>']
X = lambda t: 65 + float(t) * 520
g.append(dik(X(0), 82, 520, 26, 'url(#sp)', KK, 2, 13))
for i, (t, ad) in enumerate(zip([Q(i, 4) for i in range(5)], ['imkânsız', 'az olasılıklı', 'yarı yarıya', 'çok olasılıklı', 'kesin'])):
    x = X(t)
    g.append(yazi(x, 40, ad, KK, 14) + cz(x, 52, x, 82) + daire(x, 95, 8, '#fff', KK, 2.4))
    g.append(cz(x, 108, x, 130))
    g.append(dik(x - 38, 130, 76, 78, '#f4fcfd', KK, 2, 16) + bilyeler(x - 15, 189, 'K' * i + 'M' * (4 - i), 2, 14))
    g.append(yazi(x, 228, f'{i} kırmızı', KOYU, 12.5) + yazi(x, 245, f'{4 - i} mavi', KOYU, 12.5))
g.append(yazi(X(0), 70, '0', A, 17, 'end').replace(f'x="{X(0):g}"', f'x="{X(0) - 9:g}"'))
g.append(yazi(X(1) + 9, 70, '1', A, 17, 'start') + yazi(X(Q(1, 2)) + 9, 70, '½', A, 19, 'start'))
g.append(yazi(325, 270, 'Torbadan bakmadan kırmızı bilye çekme olayı', SOLUK, 13))
S3 = svg(650, 276, *g)
B3 = kutu(3, 'Olasılık Spektrumu',
          '<u>Olasılık spektrumu</u> 0’dan 1’e uzanan bir çizgidir.<br>Olay ne kadar olasıysa yeri o kadar sağdadır.',
          S3,
          ornek(1, 'Torbada 9 mavi, 1 sarı bilye var. Sarı çekme olayının yeri neresidir?', ['10 bilyeden yalnız 1’i sarı.'], '0’a yakın (az olasılıklı)'),
          ornek(2, 'Atılan parada yazı gelmesi spektrumda nereye konur?', ['Yazı ve tura eş şanslı.'], 'Tam ortaya (½)'),
          dene('Zar atınca 6’dan küçük sayı gelmesi 0’a mı, 1’e mi yakındır?', '1’e yakın')
          + dene('Zar atınca 8 gelmesi spektrumda nereye konur?', '0 noktasına')
          + dene('5 kırmızı, 5 beyaz toptan kırmızı çekmek nereye konur?', 'ortaya (½)')
          + hata('“Az olasılıklı” olay hiç gerçekleşmez mi?', 'Gerçekleşmez', 'Gerçekleşebilir',
                 'Hiç gerçekleşmeyen yalnız imkânsız olaydır (0 noktası).'))


# ================= 4. Üç ad: kesir, ondalık, yüzde =================
X = lambda t: 130 + float(t) * 470
ceyrek = [Q(i, 4) for i in range(5)]
g = [dik(X(Q(3, 4)) - 34, 4, 68, 238, AA, A, 1.8, 14)]
satirlar = [('kesir', ['0', '¼', '½', '¾', '1'], 18), ('ondalık', ['0', '0,25', '0,5', '0,75', '1'], 16), ('yüzde', [yuzde(t) for t in ceyrek], 16)]
for j, (ad, etiket, boy) in enumerate(satirlar):
    y = 48 + j * 76
    g.append(yazi(12, y + 6, ad, K, 16, 'start') + cz(X(0), y, X(1), y, KK, 3))
    for t, m in zip(ceyrek, etiket):
        g.append(cz(X(t), y - 8, X(t), y + 8, KK, 2.4) + yazi(X(t), y - 17, m, A if t == Q(3, 4) else KK, boy + (2 if j == 0 else 0)))
g.append(yazi(X(Q(3, 4)), 232, 'aynı yer', '#6b4a00', 13))
S4 = svg(650, 246, *g)
assert [float(t) for t in ceyrek] == [0, .25, .5, .75, 1] and Q(60, 100) == Q(3, 5) == Q('0.6') and Q(1, 5) == Q(20, 100)
assert Q('0.9') == Q(90, 100) and Q(7, 10) == Q('0.7') and Q('0.5') == Q(50, 100)
B4 = kutu(4, 'Kesir, Ondalık ve Yüzdeyle Söyleme',
          'Spektrumdaki bir yeri kesirle, ondalık gösterimle ya da yüzdeyle söyleyebilirsin.<br>Üçü de aynı değeri anlatır.',
          S4 + formul(f'{kesir(3, 4)} = 0,75 = %75'),
          ornek(1, 'Yağmur olasılığı %60 ise bunu kesir ve ondalıkla söyle.', [f'%60 = {kesir(60, 100)} = {kesir(3, 5)}'], '0,6'),
          ornek(2, f'Olasılığı {kesir(1, 5)} olan olayın olasılığı yüzde kaçtır?', [f'{kesir(1, 5)} = {kesir(20, 100)}'], '%20'),
          dene('%25’i kesirle söyle.', '¼') + dene('Olasılığı 0,9 olan olayın olasılığı yüzde kaçtır?', '%90')
          + dene(f'{kesir(7, 10)} olasılığını ondalık gösterimle yaz.', '0,7')
          + hata('0,5 olasılığı yüzde kaçtır?', '%5', '%50', f'0,5 = {kesir(5, 10)} = {kesir(50, 100)}'))

# ================= 5. Az ve çok olasılıklı =================
torba = {'T': 6, 'M': 3, 'Y': 1}
dizi = 'TTMTYTMTMT'
assert all(dizi.count(c) == n for c, n in torba.items()) and len(dizi) == 10
g = ['<path d="M92 50Q20 120 30 180Q40 222 130 222Q220 222 230 180Q240 120 168 50Z" fill="#f4fcfd" stroke="#00525F" stroke-width="2.4"/>',
     cz(92, 50, 80, 24, KK, 2.4), cz(168, 50, 180, 24, KK, 2.4), cz(88, 52, 172, 52, A, 6),
     bilyeler(70, 198, dizi, 4, 18, 4), yazi(130, 18, '10 eş bilye', KK, 14)]
for i, (c, ad, m) in enumerate((('T', 'turuncu', 'en çok olası'), ('M', 'mavi', ''), ('Y', 'yeşil', 'en az olası'))):
    y = 52 + i * 62
    g.append(yazi(262, y + 22, ad, KK, 14, 'start'))
    for j in range(torba[c]):
        g.append(dik(338 + j * 30, y + 4, 27, 27, RENK[c], '#333', 1, 4))
    x = 338 + torba[c] * 30 + 8
    g.append(yazi(x, y + 23, str(torba[c]), KOYU, 16, 'start'))
    if m:
        g.append(yazi(640, y + 52 if c == 'T' else y + 23, m, A, 14, 'end'))
S5 = svg(650, 234, *g)
assert Q(3, 4) > Q(1, 2) > Q(3, 12) and 8 > 5
B5 = kutu(5, 'Az ve Çok Olasılıklı Olaylar',
          'Eş bilyelerden biri bakmadan çekiliyorsa, torbada sayısı çok olan rengi<br>çekme olasılığı daha fazladır. Sayılar eşitse olasılıklar da eşittir.',
          S5,
          ornek(1, 'Kutuda 5 çilekli, 8 muzlu eş şeker var. Bakmadan hangisini çekmek daha olasıdır?', ['8 &gt; 5'], 'Muzlu şeker'),
          ornek(2, '4 beyaz, 4 siyah eş düğmeden biri çekiliyor. Renkleri karşılaştır.', ['4 = 4'], 'Olasılıklar eşit'),
          dene('3 sarı, 7 mor, 2 yeşil fişten en az olasılıklı renk hangisi?', 'yeşil')
          + dene('6 kurşun, 6 tükenmez kalemden biri çekiliyor. Olasılıklar nasıl?', 'eşit')
          + dene('4 sarı boncuk var. Kırmızı çekmek daha olası olsun. En az kaç kırmızı gerekir?', '5')
          + hata('A’da 3 kırmızı, 1 mavi; B’de 3 kırmızı, 9 mavi bilye var. Kırmızı çekme olasılıkları eşit mi?', 'Eşit', 'A’da fazla',
                 'A’da kırmızılar çoğunlukta, B’de azınlıkta.'))

# ================= 6. Çark ve hedef =================
CARK = [('M', Q(1, 2), 'mavi'), ('S', Q(1, 4), 'sarı'), ('P', Q(1, 8), 'pembe'), ('Y', Q(1, 8), 'yeşil')]
assert sum(p for _, p, _ in CARK) == 1
g = [yazi(150, 16, 'Çark', KK, 16)]
t = Q(0)
for c, p, ad in CARK:
    g.append(dilim(150, 128, 102, float(t), float(t + p), RENK[c]))
    a = 2 * math.pi * float(t + p / 2)
    g.append(yazi(150 + 70 * math.sin(a), 128 - 70 * math.cos(a) + 5, ad, KOYU if c == 'S' else '#fff', 14 if p > Q(1, 8) else 12))
    t += p
g.append(daire(150, 128, 102, 'none', KK, 3) + ibre(150, 128, 46, .42))
R = [28, 58, 98]
alan = [R[0] ** 2, R[1] ** 2 - R[0] ** 2, R[2] ** 2 - R[1] ** 2]
assert alan[0] < alan[1] < alan[2]
g.append(yazi(455, 16, 'Hedef tahtası', KK, 16))
for r, d in zip(R[::-1], ('#9fd6df', '#ffd873', '#e4574c')):
    g.append(daire(455, 128, r, d, KK, 2))
g.append(yazi(455, 133, 'iç', '#fff', 14) + yazi(455, 89, 'orta', KOYU, 13) + yazi(455, 50, 'dış', KOYU, 13))
for y, m, yy in ((50, 'en geniş alan', 45), (184, '', 0)):
    pass
g.append(cz(472, 128, 570, 128, KOYU, 1.2) + yazi(575, 124, 'en küçük', KOYU, 12.5, 'start') + yazi(575, 141, 'alan', KOYU, 12.5, 'start'))
g.append(cz(510, 54, 570, 44, KOYU, 1.2) + yazi(575, 40, 'en geniş', KOYU, 12.5, 'start') + yazi(575, 57, 'alan', KOYU, 12.5, 'start'))
S6 = svg(650, 236, *g)
B6 = kutu(6, 'Çark ve Hedef Tahtası',
          'Bir rengin kapladığı alan büyüdükçe o renge gelme olasılığı artar.',
          kosul('Ok rastgele durur; atışlar nişan almadan yapılır ve tahtaya saplanır.') + S6,
          ornek(1, 'Çarkta ok mavide mi, pembede mi durur? Hangisi daha olası?', ['Mavi alan daha büyük.'], 'Mavi'),
          ornek(2, 'Hedefte okun saplanması en az olası bölge hangisidir?', ['İç dairenin alanı en küçük.'], 'İç bölge'),
          dene('Çarkta yeşil ile olasılığı eşit olan renk hangisi?', 'pembe')
          + dene('Çarkta mavi gelme olasılığı yüzde kaçtır?', '%50')
          + dene('Çarkta hangi renk mavinin yarısı kadar yer kaplar?', 'sarı')
          + hata('Çarkın yarısı tek parça kırmızı. Öbür yarısı 4 küçük mavi dilim. Hangisi daha olası?', 'Mavi', 'Eşit',
                 'Dilim sayısına değil, kaplanan toplam alana bak.'))


# ================= 7. Adil oyun: terazi =================
def terazi(x0, sol, sag, baslik, karar, renk):
    egim = (len(sag) - len(sol)) * 11
    g = [yazi(x0 + 150, 18, baslik, KK, 14)]
    xs, ys, xr, yr = x0 + 70, 128 - egim, x0 + 230, 128 + egim
    g.append(f'<path d="M{x0 + 150} 132l-30 62h60z" fill="#b9dfe6" stroke="{KK}" stroke-width="2"/>')
    e = egim / 80
    g.append(cz(x0 + 30, 128 - 120 * e, x0 + 270, 128 + 120 * e, KK, 6) + daire(x0 + 150, 128, 7, AA, KK, 2.5))
    aci = math.degrees(math.atan(e))
    for x, y, yuz, ad in ((xs, ys, sol, 'Ela'), (xr, yr, sag, 'Can')):
        g.append(f'<g transform="rotate({aci:.2f} {x} {y})">')
        for i, n in enumerate(yuz):
            sat = i // 2
            tek = len(yuz) - sat * 2 == 1
            g.append(zar(x - (15 if tek else 32) + (0 if tek else (i % 2) * 34), y - 34 - sat * 34, 30, n))
        g.append('</g>')
        g.append(yazi(x, y + 30, ad, KK, 15))
    g.append(yazi(x0 + 150, 218, karar, renk, 17))
    return ''.join(g)


assert len([1, 2, 3]) == len([4, 5, 6]) and len([1, 2]) < len([3, 4, 5, 6])
S7 = svg(650, 226, terazi(10, [1, 2, 3], [4, 5, 6], '3 yüz – 3 yüz', 'ADİL', '#1d7a48'), cz(325, 20, 325, 210, '#a9d6de'),
         terazi(340, [1, 2], [3, 4, 5, 6], '2 yüz – 4 yüz', 'ADİL DEĞİL', '#b4342b'))
B7 = kutu(7, 'Adil Oyun',
          'Oyuncuların kazanma olasılıkları eşitse oyun <u>adildir</u>.',
          kosul('Zar atılır; üste gelen sayı kimin tarafındaysa o kazanır.') + S7,
          ornek(1, 'Para atılıyor. Yazı gelirse Ali, tura gelirse Veli kazanıyor. Oyun adil mi?', ['Yazı ve tura eş şanslı.'], 'Adil'),
          ornek(2, 'Zarda 6 gelirse Ada, 1–5 gelirse Efe kazanıyor. Oyun adil mi?', ['Ada’nın 1, Efe’nin 5 sonucu var.'], 'Adil değil'),
          dene('Zarda 1–2 Nur’a, 3–4 Kaan’a, 5–6 Ali’ye kazandırıyor. Adil mi?', 'adil')
          + dene('4 kırmızı, 5 mavi bilye var. Kırmızı İpek’e, mavi Ozan’a. Adil mi?', 'adil değil')
          + dene('Çarkın yarısı kırmızı, yarısı mavi. Kırmızı Su’nun, mavi Ali’nin. Adil mi?', 'adil')
          + hata('Oyunu iki kişi oynuyor. O hâlde oyun adil midir?', 'Hep adil', 'Olasılığa bağlı',
                 'Kişi sayısına değil, kazanma olasılıklarına bakılır.'))


# ================= 8. Yeni bilgi, yeni tahmin =================
def panel(x, baslik, ic, alt, yer, sonuc):
    g = [dik(x, 6, 200, 244, '#fff', K, 1.8, 14), yazi(x + 100, 28, baslik, KK, 14), ic, yazi(x + 100, 164, alt, KOYU, 12.5)]
    g.append(dik(x + 24, 190, 152, 10, KA, KK, 1.4, 5) + yazi(x + 24, 216, '0', KK, 12) + yazi(x + 100, 216, '½', KK, 14) + yazi(x + 176, 216, '1', KK, 12))
    g.append(cz(x + 100, 188, x + 100, 202, KK, 2))
    if yer is not None:
        g.append(daire(x + 24 + 152 * float(yer), 195, 9, AA, A, 3))
    g.append(yazi(x + 100, 240, sonuc, A, 13))
    return ''.join(g)


once, eklenen = {'S': 8, 'R': 2}, {'R': 10}
sonra = {'S': once['S'], 'R': once['R'] + eklenen['R']}
assert once['S'] > once['R'] and sonra['S'] < sonra['R']
g = [panel(8, '1. Kutu kapalı', dik(58, 56, 100, 84, '#b9dfe6', KK, 2.4, 8) + yazi(108, 116, '?', KK, 46), 'sarı ve mor toplar var', None, 'henüz bilemem'),
     panel(225, '2. İçine baktım', dik(247, 44, 156, 104, '#f4fcfd', KK, 2, 10) + bilyeler(265, 132, 'S' * 8 + 'R' * 2, 5, 14, 2), '8 sarı, 2 mor', Q(8, 10), 'sarı: çok olasılıklı'),
     panel(442, '3. 10 mor eklendi', dik(464, 40, 156, 106, '#f4fcfd', KK, 2, 10) + bilyeler(496, 131, 'S' * 8 + 'R' * 12, 5, 10.5, 2), '8 sarı, 12 mor', Q(8, 20), 'sarı: yarımdan az')]
S8 = svg(650, 256, *g)
assert 5 + 3 > 5 and 2 + 6 > 6
B8 = kutu(8, 'Yeni Bilgi, Yeni Tahmin',
          'Tahminini bir nedene dayandır.<br>Yeni bilgi gelirse tahminini yeniden düşün.',
          kosul('Soru: Bakmadan çekilen top sarı olur mu?') + S8,
          ornek(1, 'Sabah yağmur olasılığı %10 idi, öğlen %85 oldu. Tahmin nasıl değişir?', ['%85, %100’e yakın.'], 'Yağmur artık çok olası'),
          ornek(2, 'Kutuda 2 yeşil, 6 gri fiş var. 6 yeşil fiş ekleniyor. Şimdi hangi renk daha olası?', ['8 yeşil, 6 gri oldu.'], 'Yeşil'),
          dene('Torbada 5 pembe, 5 beyaz eş balon var. 3 beyaz eklendi. Hangi renk daha olası?', 'beyaz')
          + dene('Hepsi kırmızı bilyeli torbaya 1 beyaz eklendi. Kırmızı çekmek hâlâ kesin mi?', 'hayır')
          + dene('Torbadaki mavilerin hepsi alındı. Mavi çekme olasılığı kaç oldu?', '0')
          + hata('Dün yağmur yağdı. Bugün de kesin yağar mı?', 'Kesin yağar', 'Kesin değil',
                 'Tahmin için bugünün hava bilgisine de bak.'))

yaz(D, PID, 'Veriden Olasılığa', 'Veriden Olasılığa – Konu Özeti',
    ['Olası durumlar', 'İmkânsız ve kesin', 'Spektrum', 'Kesir ve yüzde', 'Az ve çok', 'Çark', 'Adil oyun', 'Yeni bilgi'],
    '', 'VERİDEN OLASILIĞA', [[B1], [B2], [B3], [B4], [B5], [B6], [B7], [B8]], ders='5. Sınıf Matematik', tema='lgs')
