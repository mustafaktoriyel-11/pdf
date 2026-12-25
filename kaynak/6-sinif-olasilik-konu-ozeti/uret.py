"""6. Sınıf Deneysel Olasılık konu özeti (8 kutu, 8 sayfa). Kullanım: python3 uret.py  ->  konu-ozeti.html"""
import os, sys
from collections import Counter
from fractions import Fraction as Q
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.dont_write_bytecode = True
from ayt_ozet import *

PID = '6-sinif-olasilik-konu-ozeti'
K, KK, KA, A, AA, KOYU, SOLUK = '#007A91', '#00525F', '#c9ecf1', '#a86400', '#ffe6a8', '#222', '#5f7378'
YSL = '#12894f'


def bk(a, b):
    return f'<span class="bk">{kesir(a, b)}</span>'


def kosul(m):
    return f'<div class="kural" style="font-size:13px">{m}</div>'


SAYAC = [0]


def hata(durum, yanlis, dogru, neden):
    SAYAC[0] = 0
    return (f'<div class="hata"><b class="et">Sık hata</b><div class="d">{durum}<br><span style="font-size:12px;color:#6b4a00">{neden}</span></div>'
            f'<div class="s">{YOK} {yanlis}</div><div class="s">{VAR} {dogru}</div></div>')


def dene(soru, cevap):
    SAYAC[0] += 1
    return (f'<div style="display:flex;align-items:center;gap:10px;padding:3px 12px;border-top:1px solid var(--kenar);font-size:13.5px">'
            f'<b style="color:{K};white-space:nowrap">Sen dene {SAYAC[0]}</b><span style="flex:1">{soru}</span>'
            f'<span style="display:inline-block;transform:rotate(180deg);font-size:11px;color:{SOLUK};white-space:nowrap">Cevap: {cevap}</span></div>'
            f'<div style="flex:1;min-height:40px;display:flex;flex-direction:column;margin:0 12px 8px;border:1px dashed #9fc9d1;border-radius:10px;'
            f'background:#fff radial-gradient(#b4d3d9 1px,transparent 1.2px) 0 0/18px 18px"><span style="align-self:flex-start;background:#fff;padding:2px 8px;border-radius:10px;font-size:12px;color:{SOLUK}">İşlem alanın</span></div>')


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


def daire(x, y, r, dolgu, renk=KK, kal=1.6):
    return f'<circle cx="{x:g}" cy="{y:g}" r="{r:g}" fill="{dolgu}" stroke="{renk}" stroke-width="{kal}"/>'


def elips(x, y, rx, ry, dolgu, renk=KK, kal=1.8):
    return f'<ellipse cx="{x:g}" cy="{y:g}" rx="{rx}" ry="{ry}" fill="{dolgu}" stroke="{renk}" stroke-width="{kal}"/>'


def cetele(x, y, n, renk=KK, boy=26):
    g = []
    for i in range(n):
        grup, j = divmod(i, 5)
        bx = x + grup * 46
        if j < 4:
            g.append(cz(bx + j * 9, y, bx + j * 9, y + boy, renk, 2.6))
        else:
            g.append(cz(bx - 5, y + boy - 5, bx + 32, y + 5, renk, 2.6))
    return ''.join(g)


# ================= 1. Deney ve çıktı: pet kapak =================
def kapak(x, y, tur):
    disli = lambda x0, y0, w, h: ''.join(cz(x0 + i * w / 9, y0 + 3, x0 + i * w / 9, y0 + h - 3, K, 1.2) for i in range(1, 9))
    if tur == 'ters':      # içi (boşluğu) yukarı
        return (dik(x - 40, y, 80, 30, KA, KK, 2, 3) + disli(x - 40, y, 80, 30) + elips(x, y, 40, 11, KA)
                + elips(x, y, 31, 7.5, KK, KK))
    if tur == 'duz':       # kapalı tarafı yukarı
        return dik(x - 40, y, 80, 30, KA, KK, 2, 3) + disli(x - 40, y, 80, 30) + elips(x, y, 40, 11, '#e6f7f9')
    return (elips(x + 15, y + 8, 14, 34, KA) + dik(x - 20, y - 26, 35, 68, KA, KA, 0)
            + ''.join(cz(x - 20, y - 26 + i * 68 / 7, x + 8, y - 26 + i * 68 / 7, K, 1.2) for i in range(1, 7))
            + cz(x - 20, y - 26, x + 15, y - 26, KK, 2) + cz(x - 20, y + 42, x + 15, y + 42, KK, 2)
            + elips(x - 20, y + 8, 14, 34, '#e6f7f9') + elips(x - 20, y + 8, 10, 26, KK, KK))


S1 = svg(650, 190,
         yazi(325, 18, 'Deney: pet şişe kapağını havaya atmak', KK, 16),
         kapak(120, 70, 'duz'), kapak(325, 70, 'ters'), kapak(530, 62, 'yan'),
         yazi(120, 135, 'düz', K, 17), yazi(325, 135, 'ters', K, 17), yazi(530, 135, 'yan', K, 17),
         '<path d="M70 147v9H580v-9" fill="none" stroke="%s" stroke-width="1.8"/>' % A,
         yazi(325, 178, '3 çıktı: düz, ters, yan', A, 16))

B1 = kutu(1, 'Deney ve Çıktı',
    'Sonucunu önceden kesin bilemediğin bir işi yapıp sonucuna bakmak <b>deneydir</b>.<br>Deneyde elde edilebilecek her sonuca <b>çıktı</b> denir.',
    S1 + kosul('Deneyi bir kez yapmak 1 <b>tekrar</b> (deneme) demektir. 30 kez attıysan tekrar sayısı 30’dur.'),
    ornek(1, 'Bir zar atılıp üst yüzdeki sayıya bakılıyor. Kaç çıktı vardır?', ['1, 2, 3, 4, 5, 6'], '6 çıktı'),
    ornek(2, 'Kutuda yeşil, mor ve turuncu boncuklar var. Bir boncuk çekilip rengine bakılıyor. Çıktılar neler?', ['Sorulan: renk'], 'yeşil, mor, turuncu'),
    dene('Bir madenî para atılıyor. Çıktıları yaz.', 'yazı, tura')
    + dene('1’den 10’a kadar numaralı kartlardan biri çekiliyor. Kaç çıktı vardır?', '10')
    + dene('Ali zarı atınca sırayla 3, 1, 3, 6, 2 geldi. Tekrar sayısı kaç?', str(len([3, 1, 3, 6, 2])))
    + hata('Torbada 4 kırmızı, 2 mavi top var. Çekilen topun rengine bakılınca kaç çıktı olur?', '6', '2',
           'Bakılan şey renk: kırmızı ya da mavi.'))

# ================= 2. Kaydetme: çetele, sıklık tablosu, nokta grafiği =================
cekilis = 'M Y M T M Y Y M T M M Y M T Y M M Y M T'.split()
say = Counter(cekilis)
assert len(cekilis) == 20 and dict(say) == {'M': 10, 'Y': 6, 'T': 4}
RENK = {'M': '#7b4bb3', 'Y': YSL, 'T': '#e07b1a'}
AD = {'M': 'mor', 'Y': 'yeşil', 'T': 'turuncu'}
g = [yazi(325, 16, '20 kez top çekildi; her seferinde rengine bakılıp top torbaya geri kondu:', KK, 14)]
for i, c in enumerate(cekilis):
    g.append(daire(30 + i * 31, 42, 12.5, RENK[c], RENK[c]) + yazi(30 + i * 31, 47, c, '#fff', 13))
g.append(dik(8, 70, 390, 34, KA, KK, 1.3))
g += [yazi(55, 93, 'Renk', KK, 15), yazi(190, 93, 'Çetele', KK, 15), yazi(348, 93, 'Sıklık', KK, 15)]
for i, c in enumerate('MYT'):
    y = 104 + i * 42
    g.append(dik(8, y, 390, 42, '#fff', KK, 1.3) + yazi(55, y + 27, AD[c], RENK[c], 15) + cetele(125, y + 8, say[c]) + yazi(348, y + 28, str(say[c]), KK, 19))
g += [cz(104, 70, 104, 230), cz(296, 70, 296, 230)]
g.append(yazi(525, 82, 'Nokta grafiği', KK, 15))
g.append(cz(420, 244, 630, 244, KOYU, 1.8))
for i, c in enumerate('MYT'):
    x = 455 + i * 70
    for j in range(say[c]):
        g.append(daire(x, 235 - j * 14.5, 5.8, RENK[c], RENK[c]))
    g.append(yazi(x, 264, AD[c], RENK[c], 14))
g.append(yazi(200, 256, 'Sıklıkların toplamı = tekrar sayısı: 10 + 6 + 4 = 20', A, 13.5))
S2 = svg(650, 272, *g)
B2 = kutu(2, 'Sonuçları Kaydetme',
    'Bir çıktının kaç kez görüldüğüne <b>sıklık</b> denir. Sonuçları çetele, sıklık tablosu ya da nokta grafiğiyle kaydedersin.',
    S2 + kosul('Çetelede 5’inci çizgi, dört çizginin üstüne çapraz çekilir. Nokta grafiğinde her nokta 1 sonuçtur.'),
    ornek(1, 'Çetelede bir sonucun karşısında ' + svg(130, 26, cetele(6, 2, 13, KK, 22)).replace('class="graf"', 'style="vertical-align:middle"') + ' var. Sıklığı kaç?',
          ['5 + 5 + 3'], '13'),
    ornek(2, 'Zar deneyinin nokta grafiğinde 4’ün üstünde 6 nokta var. Bir atış daha yapılıyor ve yine 4 geliyor. Kaç nokta olur?', ['6 + 1'], '7 nokta'),
    dene('Bir sıklık tablosunda 8, 5 ve 7 yazıyor. Deney kaç kez yapılmıştır?', str(8 + 5 + 7))
    + dene('Para 30 kez atıldı, 18 kez yazı geldi. Turanın sıklığı kaç?', str(30 - 18))
    + dene('Nokta grafiğinde 1’in üstünde 7, 2’nin üstünde 9 nokta var. Toplam kaç nokta?', str(7 + 9))
    + hata('Çetelede ' + svg(78, 24, cetele(6, 1, 7, KK, 22)).replace('class="graf"', 'style="vertical-align:middle"') + ' kaçı gösterir?', '3', '7',
           'Çapraz çizgili demet 1 değil, 5 sonuçtur.'))

# ================= 3. Göreli sıklık: raptiye =================
def raptiye(x, y, yukari):
    if yukari:
        return daire(x, y, 17, KA, K) + elips(x, y + 6, 10, 3.6, '#9aa9ad', KK, 1.2) + cz(x, y + 5, x, y - 9, KK, 2.6)
    return (daire(x, y, 17, '#fff', '#9fb3b8') + f'<g transform="rotate(-35 {x} {y})">' + elips(x - 5, y, 3.6, 10, '#9aa9ad', KK, 1.2)
            + cz(x - 4, y, x + 11, y, KK, 2.6) + '</g>')


durum = 'UYYUYYUYYYUUYYUYUYUY'.replace('U', '1').replace('Y', '0')
durum = [c == '1' for c in durum]
n, u = len(durum), sum(durum)
assert (n, u) == (20, 8)
g = [yazi(325, 18, 'Bir raptiye 20 kez atıldı. Renkli olanlarda sivri uç yukarıda.', KK, 14.5)]
for i, d_ in enumerate(durum):
    g.append(raptiye(62 + (i % 10) * 58, 52 + (i // 10) * 48, d_))
g.append(yazi(150, 160, 'sivri uç yukarı', K, 15) + yazi(150, 188, f'{u} / {n}', K, 22))
g.append(yazi(500, 160, 'sivri uç yukarıda değil', SOLUK, 15) + yazi(500, 188, f'{n-u} / {n}', SOLUK, 22))
g.append(dik(40, 202, 570 * u / n, 24, K, KK) + dik(40 + 570 * u / n, 202, 570 * (n - u) / n, 24, '#fff', KK))
g.append(yazi(325, 248, f'{u}/{n} + {n-u}/{n} = 1 (bütün denemeler)', A, 15))
S3 = svg(650, 256, *g)
assert Q(u, n) == Q(2, 5) and Q(20, 50) == Q(2, 5) and Q(6, 40) == Q(3, 20)
B3 = kutu(3, 'Göreli Sıklık',
    'Bir olayın göreli sıklığı, olayın gerçekleşme sayısının tekrar sayısına bölümüdür.',
    S3 + formul('göreli sıklık = ' + kesir('olayın gerçekleşme sayısı', 'tekrar sayısı'))
    + kosul('<b>Olay</b>, merak ettiğin sonuçtur. Göreli sıklık 0 ile 1 arasındadır (0 ve 1 olabilir).'),
    ornek(1, 'Bir kapak 50 kez atıldı, 20 kez düz durdu. Düz durmanın göreli sıklığı?', [f'{bk(20, 50)} = {bk(2, 5)}'], bk(2, 5)),
    ornek(2, 'Zar 40 kez atıldı, 6 kez 3 geldi. “3 gelmesi” olayının göreli sıklığı?', [f'{bk(6, 40)} = {bk(3, 20)}'], bk(3, 20)),
    dene('25 çekilişte 10 kez mavi geldi. Mavinin göreli sıklığı?', '2/5')
    + dene('Para 50 kez atıldı, 24 kez yazı geldi. Yazının göreli sıklığı?', '12/25')
    + dene('40 denemenin 15’inde hedef olay oldu. Göreli sıklık?', '3/8')
    + hata('Para 20 kez atıldı: 5 tura, 15 yazı. Turanın göreli sıklığı?', bk(5, 15), bk(5, 20),
           'Bölen, öbür sonucun sayısı değil, tekrar sayısıdır.'))

# ================= 4. Deneysel olasılık: kesir, ondalık, yüzde =================
g = []
boyali = Q(7, 20) * 100
assert boyali == 35
for i in range(100):
    s_, t = divmod(i, 10)
    g.append(dik(20 + s_ * 19, 14 + t * 19, 19, 19, K if i < boyali else '#fff', '#85b4bd', 1))
g.append(yazi(115, 224, '100 karenin 35’i boyalı', SOLUK, 13))
g.append(yazi(440, 30, 'Topaç 20 kez çevrildi,', KK, 15) + yazi(440, 52, '7 kez boyalı yüzde durdu.', KK, 15))
for i, (et, v) in enumerate([('kesir', '7/20 = 35/100'), ('ondalık', '0,35'), ('yüzde', '%35')]):
    y = 74 + i * 48
    g.append(dik(270, y, 90, 38, KA, K, 1.3, 7) + yazi(315, y + 25, et, KK, 15))
    g.append(dik(372, y, 250, 38, '#fff', K, 1.3, 7) + yazi(497, y + 26, v, K, 19))
S4 = svg(650, 232, *g)
assert Q(50, 200) == Q(1, 4) and Q(9, 25) == Q(36, 100) and Q(13, 50) == Q(26, 100) and Q(11, 20) == Q('0.55') and Q(30, 40) == Q(3, 4)
B4 = kutu(4, 'Deneysel Olasılık',
    'Deney sonuçlarından bulduğun göreli sıklığa, o olayın <b>deneysel olasılığı</b> denir.<br>Kesir, ondalık gösterim ya da yüzde ile yazabilirsin.',
    S4 + formul('deneysel olasılık = ' + kesir('olayın gerçekleşme sayısı', 'tekrar sayısı'))
    + kosul('Yüzdeye çevirmek için paydayı 100 yap: 7/20 = 35/100 = %35'),
    ornek(1, '200 denemenin 50’sinde olay gerçekleşti. Deneysel olasılık kaç?', [f'{bk(50, 200)} = {bk(1, 4)}'], '0,25 = %25'),
    ornek(2, '25 denemenin 9’unda olay gerçekleşti. Yüzde kaçtır?', [f'{bk(9, 25)} = {bk(36, 100)}'], '%36'),
    dene('50 denemede 13 kez. Deneysel olasılık yüzde kaç?', '%26')
    + dene('20 denemede 11 kez. Ondalık gösterimle yaz.', '0,55')
    + dene('40 denemede 30 kez. Yüzde kaç?', '%75')
    + hata('Deneysel olasılık 9/20 ise yüzde kaçtır?', '%9', '%45', 'Önce payda 100 olur: 9/20 = 45/100.'))

# ================= 5. Aynı deney, farklı sonuç =================
seriler = [('Ada', 'TYTTYYTYYTYYTYTYYTYY'), ('Berk', 'YTTYTYTTYTYYTTYTYTYT'), ('Cem', 'TTYTTYTTYTTYTYTTYTTY')]
g = [yazi(325, 18, 'Üç arkadaş aynı parayı 20’şer kez attı (T: tura, Y: yazı).', KK, 14.5)]
turalar = []
for i, (ad, s_) in enumerate(seriler):
    assert len(s_) == 20
    y = 36 + i * 52
    t = s_.count('T'); turalar.append(t)
    g.append(yazi(8, y + 22, ad, KK, 16, 'start'))
    for j, c in enumerate(s_):
        g.append(dik(62 + j * 24, y + 4, 22, 28, K if c == 'T' else '#fff', K, 1.2, 4) + yazi(73 + j * 24, y + 24, c, '#fff' if c == 'T' else SOLUK, 13))
    g.append(yazi(646, y + 24, f'{t}/20', K, 18, 'end'))
assert turalar == [8, 11, 13]
g.append(yazi(325, 212, 'Turanın göreli sıklığı: %40, %55, %65', A, 16))
S5 = svg(650, 222, *g)
assert Q(18, 40) == Q(45, 100) and Q(22, 40) == Q(55, 100) and Q(10, 25) == Q(40, 100) and Q(9, 25) == Q(36, 100)
B5 = kutu(5, 'Aynı Deney, Farklı Sonuç',
    'Rastgele bir deneyi aynı biçimde tekrarlasan da sonuçlar ve göreli sıklıklar farklı çıkabilir.',
    S5 + kosul('<b>Rastgele:</b> Sıradaki sonucu önceden kesin olarak bilemezsin. Farklı sonuç, hata yapıldığı anlamına gelmez.'),
    ornek(1, 'İki grup aynı kapağı 25’er kez attı: ilkinde 10, ikincisinde 9 kez düz durdu. Yüzdeleri bul.',
          [f'{bk(10, 25)} = %40', f'{bk(9, 25)} = %36'], '%40 ve %36'),
    ornek(2, 'Ece bir torbadan 40 çekilişte 18, sonraki 40 çekilişte 22 kez sarı çekti. Göreli sıklıklar?',
          [f'{bk(18, 40)} = 0,45', f'{bk(22, 40)} = 0,55'], '0,45 ve 0,55'),
    dene('10 atışın 10’unda da tura gelmesi mümkün mü?', 'mümkün (ama seyrek)')
    + dene('Bir deneyi yineleyen kişi aynı sayıyı kesin bulur mu?', 'hayır')
    + dene('20’şer atışta biri 6, öbürü 9 tura buldu. Göreli sıklıklar arasındaki fark kaç?', '3/20')
    + hata('Arka arkaya 4 kez yazı geldi. 5. atışta ne gelir?', 'Kesin tura', 'Bilinemez',
           'Para önceki atışları hatırlamaz; yazı da tura da gelebilir.'))

# ================= 6. Tekrar sayısı arttıkça =================
X = lambda v: 100 + v * 530
az = [6, 8, 9, 11, 12, 14]                  # 20 atışlık 6 deney: tura sayıları
cok = [91, 96, 99, 101, 105, 108]           # 200 atışlık 6 deney
g = [yazi(325, 18, 'Aynı para: altışar deneyde turanın göreli sıklığı (her nokta bir deney)', KK, 14)]
for y, ad, veri, N, renk in ((78, '20 atış', az, 20, A), (178, '200 atış', cok, 200, K)):
    g.append(yazi(10, y + 5, ad, renk, 15, 'start') + cz(X(0), y, X(1), y, KOYU, 1.6))
    for t in range(11):
        g.append(cz(X(t / 10), y - 5, X(t / 10), y + 5))
    for t, m in ((0, '0'), (.25, '0,25'), (.5, '0,5'), (.75, '0,75'), (1, '1')):
        g.append(cz(X(t), y - 7, X(t), y + 7, KOYU, 2) + yazi(X(t), y + 25, m, KOYU, 13))
    for i, v in enumerate(veri):
        dy = 13 if N == 20 else 11 + (i % 2) * 11
        g.append(daire(X(v / N), y - dy, 5.5, renk, renk))
    lo, hi = min(veri) / N, max(veri) / N
    g.append(f'<path d="M{X(lo):g} {y-30}v-7H{X(hi):g}v7" fill="none" stroke="{renk}" stroke-width="1.8"/>')
    g.append(yazi((X(lo) + X(hi)) / 2, y - 42, 'geniş yayılım' if N == 20 else 'dar yayılım', renk, 14))
S6 = svg(650, 208, *g)
assert max(az) / 20 - min(az) / 20 > 4 * (max(cok) / 200 - min(cok) / 200)
assert Q(12, 20) == Q('0.6') and Q(45, 100) == Q('0.45') and Q(84, 200) == Q('0.42') and Q(26, 40) == Q(65, 100) and Q(104, 200) == Q(52, 100)
B6 = kutu(6, 'Tekrar Sayısı Artınca',
    'Tekrar sayısı arttıkça göreli sıklıktaki dalgalanma genellikle azalır; değerler belli bir sayıya yaklaşma eğilimindedir.',
    S6 + kosul('Bu yüzden çok tekrarlı deneyden yapılan tahmin genellikle daha güvenilirdir. “Kesin eşit olur” denemez.'),
    ornek(1, 'Bir raptiye için göreli sıklıklar: 20 atışta 0,60; 100 atışta 0,45; 200 atışta 0,42. Tahmin için hangisini alırsın?',
          ['En çok tekrar: 200'], '0,42'),
    ornek(2, 'Göreli sıklıklar A’da 0,30; 0,70; 0,45, B’de 0,49; 0,52; 0,50. Hangisinde tekrar sayısı büyük olasılıkla fazladır?',
          ['B’de değerler birbirine yakın.'], 'B'),
    dene('40 atışta 26 tura yüzde kaçtır?', '%65')
    + dene('200 atışta 104 tura yüzde kaçtır?', '%52')
    + dene('Tekrar arttıkça göreli sıklık her adımda 0,5’e daha çok yaklaşmak zorunda mı?', 'hayır')
    + hata('Parayı 1000 kez atarsam kaç tura gelir?', 'Tam 500', '500 dolayında olabilir',
           'Deney sonucu kesin bir sayı vermez.'))

# ================= 7. Tahmin ile deney =================
tahmin, sonuc = 20, 11
g = [yazi(325, 18, 'Nehir’in tahmini: “40 atışta kapak yaklaşık 20 kez düz durur.”', KK, 14.5)]
for i, (ad, v, renk) in enumerate((('Tahmin', tahmin, A), ('Deney', sonuc, K))):
    y = 40 + i * 62
    g.append(yazi(10, y + 24, ad, renk, 16, 'start'))
    for j in range(40):
        g.append(dik(92 + j * 13, y, 13, 36, (AA if renk == A else K) if j < v else '#fff', '#85b4bd', 1))
    g.append(yazi(646, y + 25, str(v), renk, 19, 'end'))
    g.append(yazi(92 + v * 13 / 2, y + 54, f'{v}/40 = %{str(float(Q(v, 40) * 100)).replace(".0", "").replace(".", ",")}', renk, 14))
g.append(yazi(500, 156, f'fark: {tahmin} − {sonuc} = {tahmin-sonuc} atış', KK, 16))
S7 = svg(650, 164, *g)
assert Q(20, 40) == Q(1, 2) and Q(11, 40) * 100 == Q('27.5') and Q(31, 50) == Q(62, 100) and Q(5, 25) == Q(20, 100) and Q(8, 20) < Q(1, 2)
B7 = kutu(7, 'Tahmin ve Deney Sonucu',
    'Önce tahmin et ve nedenini söyle, sonra deneyi yap. İki sonucu aynı tekrar sayısı ya da yüzde üzerinden karşılaştır.',
    S7 + kosul('Aradaki fark büyükse deneyi daha çok tekrarla ve tahminini yeniden düşün.'),
    ornek(1, 'Tahmin %50. Deneyde 50 çekilişin 31’inde kırmızı geldi. Yüzdeler arasındaki fark kaç?',
          [f'{bk(31, 50)} = %62', '62 − 50'], '12'),
    ornek(2, 'Efe 40 atışta 20 tura bekledi, 17 tura geldi. Fark kaç?', ['20 − 17'], '3'),
    dene('Tahmin 100’de 30, deney 100’de 42. Fark kaç?', str(42 - 30))
    + dene('Tahmin %20, deneyde 25 denemede 5 kez. Deney yüzde kaç?', '%20')
    + dene('Tahmin 1/2, deneyde 20 atışta 8 kez. Deney sonucu tahminden büyük mü, küçük mü?', 'küçük')
    + hata('Deney sonucu tahminle aynı çıkmadı.', 'Deney yanlış', 'Fark olabilir',
           'Rastgele deneyde sonuç tahminden farklı çıkabilir.'))

# ================= 8. Deneyden karar =================
basari, deneme, hedef = 30, 50, 200
beklenen = Q(basari, deneme) * hedef
assert beklenen == 120
g = [yazi(325, 18, 'Oyuncak kurbağa 50 zıplamanın 30’unda ayaklarının üstüne düştü.', KK, 14.5)]
for k in range(4):
    x = 25 + k * 150
    ilk = k == 0
    g.append(dik(x, 48, 150, 46, '#fff', KK, 1.6))
    g.append(dik(x, 48, 150 * basari / deneme, 46, K if ilk else KA, KK, 1.6))
    g.append(yazi(x + 45, 78, '30', '#fff' if ilk else KK, 18))
    g.append(yazi(x + 75, 116, '50 zıplama', SOLUK, 13))
g.append('<path d="M25 128v10H625v-10" fill="none" stroke="%s" stroke-width="1.8"/>' % A)
g.append(yazi(325, 162, '200 zıplamada yaklaşık 4 · 30 = 120 kez', A, 17))
g.append(yazi(100, 38, 'ölçülen', K, 13) + yazi(400, 38, 'beklenen (aynı göreli sıklıkla)', SOLUK, 13))
S8 = svg(650, 172, *g).replace('4 · 30', '4 × 30')
zar = [20, 22, 19, 21, 18, 100]
assert sum(zar) == 200 and Q(30, 100) * 500 == 150 and Q(5, 20) * 80 == 20 and Q(32, 200) * 400 == 64 and Q(30, 40) > Q(1, 2)
B8 = kutu(8, 'Deneyden Karar Verme',
    'Göreli sıklığı kullanarak daha çok tekrarda olayın <b>yaklaşık</b> kaç kez olacağını tahmin edebilirsin.',
    S8 + formul('beklenen sayı ≈ göreli sıklık × yeni tekrar sayısı') + kosul('≈ işareti “yaklaşık” demektir. Aynı koşullarda yapılan deney için geçerlidir.'),
    ornek(1, '100 çekilişin 30’unda beyaz geldi. 500 çekilişte yaklaşık kaç beyaz beklersin?',
          [f'{bk(30, 100)} × 500'], '150'),
    ornek(2, 'Bir zar 200 kez atıldı: 1’den 5’e her sayı 18–22 kez, 6 ise 100 kez geldi. Ne düşünürsün?',
          ['6, öbürlerinden çok daha sık gelmiş.'], 'Zar dengesiz olabilir.'),
    dene('20 denemede 5 kez olan olay, 80 denemede yaklaşık kaç kez olur?', '20')
    + dene('200 denemede 32 kez olan olay, 400 denemede yaklaşık kaç kez olur?', '64')
    + dene('40 atışta 30 kez A yüzü geldi. Sıradaki atışta A mı, öbür yüz mü daha olası?', 'A')
    + hata('20 atışta 6 isabet oldu. 100 atışta kaç isabet olur?', 'Kesin 30', 'Yaklaşık 30',
           'Göreli sıklıkla yapılan hesap bir tahmindir.'))

yaz(D, PID, 'Deneysel Olasılık', 'Deneysel Olasılık – Konu Özeti',
    ['Deney ve çıktı', 'Kaydetme', 'Göreli sıklık', 'Deneysel olasılık', 'Rastgelelik', 'Tekrar sayısı', 'Tahmin', 'Karar'],
    '', 'DENEYSEL OLASILIK', [[B1], [B2], [B3], [B4], [B5], [B6], [B7], [B8]], sinav='6', ders='6. Sınıf Matematik', tema='lgs')
