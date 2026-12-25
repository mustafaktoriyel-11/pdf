"""7. Sınıf Oran ve Doğru Orantı testi (20 soru, 4 şık). Kullanım: python3 uret.py  ->  test.html
Her cevap sorunun verilerinden kesirli (tam) aritmetikle yeniden hesaplanır; yalnız bir şıkkın doğru olduğu assert ile denetlenir."""
import math, os, sys
from collections import Counter
from fractions import Fraction as Q
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.dont_write_bytecode = True
from ayt_ozet import TEMALAR, kesir

PID = '7-sinif-oran-oranti-yeni-nesil-test'
K, KK, DOLGU, ACIK, KOYU = '#007A91', '#00525F', '#d4eef2', '#ecf9fb', '#222'
SARI, AMBER = '#ffe6a8', '#a86400'


def kr(x):
    x = Q(x)
    return str(x.numerator) if x.denominator == 1 else kesir(x.numerator, x.denominator)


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


# ---------- soru kaydı ----------
SORU = []


def ekle(metin, sekil, sor, siklar, dogru, cozum, senaryo=False, sirali=True, kos=None):
    """siklar: [(yazı, değer)]; dogru: soru verilerinden hesaplanan değer; yalnız bir şık ona eşit olmalı."""
    n = len(SORU) + 1
    assert len(siklar) == 4 and len({s for s, _ in siklar}) == 4, n
    degerler = [d for _, d in siklar]
    uyan = [i for i, d in enumerate(degerler) if d == dogru and (kos is None or kos(siklar[i][0]))]
    assert len(uyan) == 1, (n, uyan)
    if sirali:
        assert all(a < b for a, b in zip(degerler, degerler[1:])), (n, 'şıklar sıralı değil')
    SORU.append(dict(metin=metin, sekil=sekil, sor=sor, sik=[s for s, _ in siklar], harf='ABCD'[uyan[0]],
                     cozum=cozum, senaryo=senaryo))


def say(v):
    return [(str(x), Q(x)) for x in v]


def eksen(x0, y0, nx, ny, bx, by, xad, yad, xs, ys):
    """iki çokluk ekseni; xs/ys: yazılacak değerler."""
    X = lambda v: x0 + v * bx
    Y = lambda v: y0 - v * by
    g = []
    for v in xs:
        g.append(cz(X(v), y0, X(v), Y(ny), '#cfe3e7', 1) + yazi(X(v), y0 + 16, str(v), 12, KOYU))
    for v in ys:
        g.append(cz(x0, Y(v), X(nx), Y(v), '#cfe3e7', 1) + yazi(x0 - 6, Y(v) + 4, str(v), 12, KOYU, 'end'))
    g.append(yazi(x0 - 6, y0 + 16, '0', 12, KOYU, 'end'))
    g.append(cz(x0, y0, X(nx) + 12, y0, KOYU, 1.8) + cz(x0, y0, x0, Y(ny) - 12, KOYU, 1.8))
    g.append(f'<path d="M{X(nx)+19} {y0}l-9 -4.5v9zM{x0} {Y(ny)-19}l-4.5 9h9z" fill="{KOYU}"/>')
    g.append(yazi(x0 - 4, Y(ny) - 26, yad, 12.5, KK, 'start') + yazi(X(nx) + 16, y0 + 33, xad, 12.5, KK, 'end'))
    return ''.join(g), X, Y


# ===== 1 çarpımsal karşılaştırma =====
kedi, kopek = 4, 20


def tarti(x, ad, kg):
    return (dik(x, 40, 110, 36, DOLGU, KK, 2, 8) + yazi(x + 55, 64, f'{kg} kg', 18)
            + dik(x + 8, 28, 94, 10, '#b9dfe6', KK, 1.6, 4) + yazi(x + 55, 18, ad, 15))


s = svg(300, 82, tarti(20, 'Kedi', kedi), tarti(170, 'Köpek', kopek))
yargi = [(f'Köpek, kediden {kopek-kedi} kg ağırdır.', False),
         (f'Köpeğin kütlesi, kedininkinin {kopek//kedi} katıdır.', Q(kopek, kedi) == 5),
         (f'Köpeğin kütlesi, kedininkinin {kopek-kedi} katıdır.', Q(kopek, kedi) == kopek - kedi),
         (f'Kedi, köpekten {kopek-kedi} kg hafiftir.', False)]
ekle('Bir kedi ile bir köpeğin kütleleri tartıların üzerinde yazılıdır.', s,
     'Hangisi doğru bir <u>çarpımsal</u> karşılaştırmadır?', yargi, True,
     f'Çarpımsal karşılaştırmada bölünür: {kopek} ÷ {kedi} = {kopek//kedi} katı.', sirali=False)

# ===== 2 kesilen kurdele =====
ilk, kalan_k = 60, 36
s = svg(312, 88, yazi(156, 14, f'ilk boy: {ilk} cm', 14),
        f'<path d="M12 27v-5H300v5" fill="none" stroke="{KOYU}" stroke-width="1.4"/>',
        dik(12, 32, 96, 26, SARI, AMBER, 1.8), dik(116, 32, 184, 26, DOLGU, KK, 1.8),
        cz(112, 28, 112, 62, KOYU, 1.6, True), yazi(60, 78, 'kesilen', 13, AMBER), yazi(208, 78, f'kalan: {kalan_k} cm', 13))
ekle(f'{ilk} cm’lik bir kurdeleden bir parça kesiliyor ve {kalan_k} cm kurdele kalıyor.',
     s + '<div class="nt">Şekil ölçekli değildir.</div>', 'Kesilen parçanın kurdelenin ilk boyuna oranı kaçtır?',
     [(kr(x), x) for x in (Q(2, 5), Q(3, 5), Q(2, 3), Q(3, 2))], Q(ilk - kalan_k, ilk),
     f'Kesilen parça {ilk} − {kalan_k} = 24 cm; 24/{ilk} = 2/5')

# ===== 3 denk olmayan oran =====
ciftler = [(2, 3), (12, 18), (18, 27), (9, 12)]
ekle('Kartta bir oran yazılıdır.', '<div class="ifade">6 : 9</div>', 'Aşağıdakilerden hangisi bu orana denk <u>değildir</u>?',
     [(f'{a} : {b}', Q(a, b) != Q(6, 9)) for a, b in ciftler], True,
     '6 : 9, 2 : 3, 12 : 18 ve 18 : 27 denktir. 9 : 12 ise 3 : 4’tür.', sirali=False)

# ===== 4 birimli oran =====
kartlar = [('4 kız', '6 erkek', 'öğrenci', 'öğrenci'), ('5 cm', '8 cm', 'cm', 'cm'),
           ('120 kelime', '3 dakika', 'kelime', 'dakika'), ('2 kg', '7 kg', 'kg', 'kg')]
ekle('Aşağıdaki şıklarda oranı alınacak çokluk çiftleri verilmiştir.', '',
     'Hangisinin oranı <u>birimli</u> orandır?', [(f'{a} : {b}', u != v_) for a, b, u, v_ in kartlar], True,
     '120 kelime ÷ 3 dakika = 40 kelime/dakika; birimler farklı olduğu için birim kalır.', sirali=False)

# ===== 5 birim dönüştürerek oran karşılaştırma =====
oranlar = [('25 cm : 1 m', Q(25, 100)), ('250 g : 2 kg', Q(250, 2000)), ('30 dk : 1 saat', Q(30, 60)),
           ('200 m : 1 km', Q(200, 1000))]
ekle('Aşağıda, birimleri farklı yazılmış dört oran verilmiştir.', '',
     f'Hangisinin değeri {kesir(1, 4)}’tür?', [(a, v) for a, v in oranlar], Q(1, 4),
     '1 m = 100 cm; 25 cm : 100 cm = 1/4. Diğerleri 1/8, 1/2 ve 1/5’tir.', sirali=False)

# ===== 6 parça modeli (senaryo) =====
po, so, top_ = 3, 5, 40
g = [dik(12 + i * 36, 28, 36, 38, SARI if i < po else DOLGU, AMBER if i < po else KK) for i in range(po + so)]
g.append(f'<path d="M12 23v-6H300v6" fill="none" stroke="{KOYU}" stroke-width="1.4"/>' + yazi(156, 12, f'{top_} bardak içecek', 14))
g.append(yazi(12 + po * 18, 84, 'portakal suyu', 13, AMBER) + yazi(12 + po * 36 + so * 18, 84, 'soda', 13))
s = svg(312, 90, *g)
ekle(f'Bir kermes içeceğinde portakal suyunun sodaya oranı {po} : {so}’tir. Modeldeki parçalar eşittir.', s,
     'Bu içecekte kaç bardak portakal suyu vardır?', say((8, 15, 24, 25)), Q(top_, po + so) * po,
     f'{po+so} eş parça {top_} bardak: 1 parça 5 bardak, {po} parça 15 bardak', senaryo=True)


# ===== 7 çarklar =====
def cark(cx, cy, r, dis, dolgu):
    g = [daire(cx + (r + 3) * math.cos(t * 2 * math.pi / dis), cy + (r + 3) * math.sin(t * 2 * math.pi / dis), 5, dolgu) for t in range(dis)]
    return ''.join(g) + daire(cx, cy, r, dolgu) + daire(cx, cy, 6, '#fff')


bt, kt, sbt = 3, 5, 18
s = svg(300, 150, cark(90, 68, 55, 20, DOLGU), cark(212, 68, 33, 12, SARI), yazi(90, 146, 'büyük çark', 13), yazi(212, 126, 'küçük çark', 13))
ekle(f'Birbirini döndüren iki çarktan büyüğü {bt} tur attığında küçüğü {kt} tur atıyor.', s,
     f'Büyük çark {sbt} tur attığında küçük çark kaç tur atar?', say((16, 20, 30, 90)), Q(sbt, bt) * kt,
     f'{sbt} = {bt} × 6 olduğundan küçük çark {kt} × 6 = 30 tur atar.')

# ===== 8 iki süt paketi (senaryo) =====
kn, kf, ln_, ucuz = 6, 150, 10, 3


def koli(x, ad, n, f_):
    return (dik(x, 4, 140, 72, DOLGU, KK, 1.8, 8) + yazi(x + 70, 25, ad + ' paketi', 13)
            + yazi(x + 70, 46, f'{n} kutu süt', 14) + yazi(x + 70, 67, f_, 16, AMBER))


s = svg(312, 80, koli(8, 'K', kn, f'{kf} TL'), koli(164, 'L', ln_, '? TL'))
ekle(f'Bir markette eş süt kutuları iki paketle satılıyor. L paketinde bir kutu, K paketindekinden {ucuz} TL ucuza geliyor.',
     s, 'L paketinin fiyatı kaç TL’dir?', say((150, 180, 200, 220)), (Q(kf, kn) - ucuz) * ln_,
     'K’de 1 kutu 150 ÷ 6 = 25 TL; L’de 25 − 3 = 22 TL. L paketi 10 × 22 = 220 TL.', senaryo=True)

# ===== 9 doğru orantılı durum =====
durum = [('Tanesi 8 TL olan simitlerin sayısı ile ödenen para', lambda n: 8 * n),
         ('Bir küpün ayrıt uzunluğu ile hacmi', lambda n: n ** 3),
         ('200 sayfalık bir kitapta okunan ve kalan sayfa sayıları', lambda n: 200 - n),
         ('Yanan bir mumun yanma süresi ile kalan boyu', lambda n: 20 - n)]
ekle('Aşağıdaki şıklarda dört durum verilmiştir.', '', 'Hangisindeki iki çokluk <u>doğru orantılıdır</u>?',
     [(a, len({Q(fn(n), n) for n in (1, 2, 5)}) == 1) for a, fn in durum], True,
     'Yalnız simitte para ÷ adet hep 8 kalır.', sirali=False)

# ===== 10 sayı makinesi =====
gir, cik, gir2, cik3 = 3, 12, 5, 44


def mak(y, a, b):
    return (dik(16, y, 62, 32, '#fff', KK, 1.8, 7) + yazi(47, y + 22, a, 17) + cz(78, y + 16, 116, y + 16)
            + dik(116, y - 2, 80, 36, DOLGU, KK, 2, 8) + yazi(156, y + 21, 'makine', 13) + cz(196, y + 16, 232, y + 16)
            + f'<path d="M234 {y+16}l-9 -5v10z" fill="{KK}"/>' + dik(234, y, 62, 32, SARI, AMBER, 1.8, 7) + yazi(265, y + 22, b, 17))


s = svg(312, 132, mak(4, str(gir), str(cik)), mak(50, str(gir2), 'A'), mak(96, 'B', str(cik3)))
kat = Q(cik, gir)
ekle('Bu makineye giren sayı ile çıkan sayı doğru orantılıdır.', s, 'A + B kaçtır?', say((23, 25, 31, 53)),
     gir2 * kat + cik3 / kat, 'Çıkan, girenin 4 katıdır: A = 20, B = 11, A + B = 31')

# ===== 11 harita (senaryo) =====
cm1, km1, cm2 = 3, 12, 7
s = svg(300, 128, dik(6, 6, 288, 116, ACIK, KK, 1.6, 10),
        f'<path d="M50 80Q110 20 160 62T250 44" fill="none" stroke="{AMBER}" stroke-width="3" stroke-dasharray="7 5"/>',
        daire(50, 80, 7, KK), daire(250, 44, 7, KK), yazi(50, 104, 'Çamlı', 13), yazi(250, 28, 'Dereli', 13),
        yazi(170, 102, f'haritada {cm2} cm', 14, AMBER))
ekle(f'Bir haritada {cm1} cm, gerçekte {km1} km’yi gösteriyor. İki köy arasındaki yol haritada {cm2} cm’dir.',
     s + '<div class="nt">Şekil ölçekli değildir.</div>',
     'Bu yolun gerçek uzunluğu kaç kilometredir?', say((16, 21, 28, 36)), Q(km1, cm1) * cm2,
     f'1 cm → {km1} ÷ {cm1} = 4 km; {cm2} cm → 28 km', senaryo=True)

# ===== 12 grafikten tabloya =====
hiz = Q(4)
g, X, Y = eksen(40, 188, 8, 32, 30, 4.6, 'süre (dakika)', 'yol (cm)', (2, 4, 6, 8), (8, 16, 24, 32))
g += cz(X(0), Y(0), X(8), Y(32), K, 3) + daire(X(2), Y(8), 4.5, K) + daire(X(6), Y(24), 4.5, K)
s = svg(312, 226, g)


def tb(satir):
    return ('<table class="mini"><tr><th>dk</th>' + ''.join(f'<td>{a}</td>' for a, _ in satir)
            + '</tr><tr><th>cm</th>' + ''.join(f'<td>{b}</td>' for _, b in satir) + '</tr></table>')


tablolar = [[(3, 12), (5, 16), (10, 24)], [(3, 9), (5, 15), (10, 30)], [(3, 14), (5, 16), (10, 21)], [(3, 12), (5, 20), (10, 40)]]
ekle('Grafik, sabit süratle ilerleyen bir salyangozun aldığı yolu gösteriyor.', s,
     'Aşağıdaki tablolardan hangisi bu salyangoza ait olabilir?',
     [(tb(t), all(Q(b) == hiz * a for a, b in t)) for t in tablolar], True,
     'Grafikte 2 dk → 8 cm, yani dakikada 4 cm. Yalnız D tablosunda her sütun böyledir.', sirali=False)

# ===== 13 dört grafik =====
yollar = {'I': ('M{0} {1}L{2} {3}', (0, 34, 100, 84)), 'II': ('M{0} {1}L{2} {3}', (0, 0, 100, 80)),
          'III': ('M{0} {1}Q{2} {3} {4} {5}', (0, 0, 76, 4, 96, 88)), 'IV': ('M{0} {1}L{2} {3}', (0, 80, 100, 0))}
# (0'dan başlıyor mu, düz mü, artıyor mu)
ozellik = {'I': (False, True, True), 'II': (True, True, True), 'III': (True, False, True), 'IV': (False, True, False)}
g = []
for i, (ad, (kalip, v)) in enumerate(yollar.items()):
    x, y = 4 + (i % 2) * 156, 2 + (i // 2) * 126
    pts = [(x + 24 + v[j]) if j % 2 == 0 else (y + 104 - v[j]) for j in range(len(v))]
    g.append(yazi(x + 6, y + 14, ad, 14, KK, 'start') + cz(x + 24, y + 104, x + 134, y + 104, KOYU, 1.6)
             + cz(x + 24, y + 104, x + 24, y + 8, KOYU, 1.6) + yazi(x + 17, y + 118, '0', 12, KOYU)
             + f'<path d="{kalip.format(*pts)}" fill="none" stroke="{K}" stroke-width="3"/>')
s = svg(312, 252, *g)
ekle('İki çokluk arasındaki ilişkiyi gösteren dört grafik veriliyor.', s, 'Hangisi doğru orantıyı gösterir?',
     [(a, all(ozellik[a])) for a in yollar], True, 'Doğru orantı grafiği 0’dan çıkan düz ışındır: II.', sirali=False)

# ===== 14 iki musluk (senaryo) =====
pv, rv, t_ = 6, 3, 10
g, X, Y = eksen(40, 238, 6, 36, 40, 5.6, 'süre (dakika)', 'su (litre)', (2, 4, 6), (6, 12, 18, 24, 30, 36))
g += cz(X(0), Y(0), X(6), Y(6 * pv), K, 3) + cz(X(0), Y(0), X(6), Y(6 * rv), AMBER, 3)
g += yazi(X(6) + 14, Y(36) + 4, 'P', 15, K) + yazi(X(6) + 14, Y(18) + 4, 'R', 15, AMBER)
g += cz(X(2), Y(0), X(2), Y(12), '#8aa3a9', 1.2, True) + cz(X(0), Y(12), X(2), Y(12), '#8aa3a9', 1.2, True)
g += daire(X(2), Y(12), 4.5, K) + daire(X(2), Y(6), 4.5, AMBER, AMBER)
s = svg(312, 280, g)
ekle('İki boş bidon, aynı anda açılan P ve R musluklarıyla dolduruluyor. Grafik, bidonlarda biriken suyu gösteriyor.', s,
     f'Musluklar aynı biçimde akarsa {t_}. dakikada P’nin doldurduğu su, R’ninkinden kaç litre fazla olur?',
     say((30, 36, 50, 60)), Q(12, 2) * t_ - Q(6, 2) * t_, 'P dakikada 6 L, R 3 L akıtır: 10 × 6 − 10 × 3 = 30 L', senaryo=True)

# ===== 15 yakıt (senaryo) =====
yak, yol0, yol, fiy = 6, 100, 350, 50


def tabela(y, ust, alt_):
    return dik(56, y, 200, 62, DOLGU, KK, 2, 8) + yazi(156, y + 25, ust, 14) + yazi(156, y + 50, alt_, 16, AMBER)


s = svg(312, 140, tabela(4, f'{yol0} km’de', f'{yak} litre yakıt'), tabela(74, '1 litre yakıt', f'{fiy} TL'))
ekle(f'Bir aile {yol} km yol gidecektir. Arabanın harcadığı yakıt, alınan yolla doğru orantılıdır.', s,
     'Bu yolculukta kaç TL’lik yakıt harcanır?', [('300', Q(300)), ('1050', Q(1050)), ('1750', Q(1750)), ('2100', Q(2100))],
     Q(yak, yol0) * yol * fiy, f'{yol} km için {yak} × 3,5 = 21 L; 21 × {fiy} = 1050 TL', senaryo=True)

# ===== 16 koltuk yüzdesi =====
koltuk, dolu = 80, 35
g = [dik(8 + j * 18.6, 6 + i * 21, 13, 15, DOLGU, KK, 1.3, 4) for i in range(5) for j in range(16)]
assert len(g) == koltuk
s = svg(312, 112, *g)
ekle(f'{koltuk} koltuklu bir salonda koltukların %{dolu}’i doludur.', s, 'Salonda kaç boş koltuk vardır?',
     say((28, 45, 52, 65)), koltuk - Q(dolu, 100) * koltuk, f'Boş koltuklar %65’tir: {koltuk} × 65/100 = 52')


# ===== 17 iki mağaza (senaryo) =====
def magaza(x, ad, fiyat, ind):
    return (cok([(x, 30), (x + 70, 4), (x + 140, 30)], '#b9dfe6') + dik(x, 30, 140, 76, '#fff', KK, 2)
            + yazi(x + 70, 50, ad + ' mağazası', 13) + yazi(x + 70, 74, f'{fiyat} TL', 18) + yazi(x + 70, 96, f'%{ind} indirim', 14, AMBER))


m1, m2 = (400, 30), (350, 10)
s = svg(312, 110, magaza(6, 'K', *m1), magaza(166, 'L', *m2))
son_ = [f_ * (100 - i_) / Q(100) for f_, i_ in (m1, m2)]
ekle('Aynı sırt çantasının iki mağazadaki etiket fiyatı ve indirim oranı şekildeki gibidir.', s,
     'İndirimli fiyatlar arasındaki fark kaç TL’dir?', say((35, 50, 70, 85)), abs(son_[0] - son_[1]),
     'K: 400 − 120 = 280 TL; L: 350 − 35 = 315 TL; fark 35 TL', senaryo=True)

# ===== 18 artıştan önceki miktar =====
yeni_g, zam = 1380, 15
s = svg(300, 130, cok([(80, 30), (100, 8), (200, 8), (220, 30)], '#b9dfe6'), dik(80, 30, 140, 96, DOLGU, KK, 2),
        yazi(150, 56, 'DETERJAN', 14), yazi(150, 84, f'{yeni_g} g', 22), dik(84, 94, 132, 24, SARI, AMBER, 1.6, 6),
        yazi(150, 111, f'%{zam} fazlasıyla', 13, AMBER))
ekle(f'Kampanyalı deterjan kutusunda, normal kutudakinden %{zam} daha fazla deterjan vardır.', s,
     'Normal kutuda kaç gram deterjan bulunur?',
     [(x, Q(int(x))) for x in ('1035', '1150', '1173', '1200')], Q(yeni_g * 100, 100 + zam),
     f'{yeni_g} g, normal miktarın %115’idir: %1’i 1380 ÷ 115 = 12 g, %100’ü 1200 g.')

# ===== 19 yüzlük kart =====
boyali = [(i, j) for i in range(10) for j in range(10) if i < 3 or (i == 3 and j < 6)]
g = [dik(36 + j * 24, 2 + i * 24, 24, 24, SARI if (i, j) in boyali else '#fff', KK, .9) for i in range(10) for j in range(10)]
s = svg(312, 244, *g)
kisi = 250
ekle(f'Yüzlük kartta boyalı kısım, bir okuldaki {kisi} yedinci sınıf öğrencisinden satranç bilenlerin yüzdesini gösteriyor.', s,
     'Satranç bilen kaç öğrenci vardır?', say((36, 54, 64, 90)), Q(len(boyali), 100) * kisi,
     f'{len(boyali)} kare boyalı: %{len(boyali)}. {kisi} × {len(boyali)}/100 = 90')

# ===== 20 kalan üzerinden yüzde (senaryo) =====
para, y1, y2 = 600, 30, 50


def adim(y, ad, not_):
    return dik(46, y, 220, 40, DOLGU, KK, 2, 8) + yazi(156, y + 25, ad, 14) + (yazi(156, y + 62, not_, 12.5, AMBER) if not_ else '')


s = svg(312, 188, adim(4, f'Harçlık: {para} TL', f'▼ %{y1}’u kitaba'), adim(76, 'Kalan para', f'▼ kalanın %{y2}’si oyuna'),
        dik(46, 148, 220, 36, SARI, AMBER, 2, 8), yazi(156, 171, 'Son kalan: ? TL', 14))
kalan = para - Q(y1, 100) * para
ekle(f'Bir öğrenci {para} TL’sinin %{y1}’u ile kitap, sonra <u>kalan paranın</u> %{y2}’si ile oyun alıyor.', s,
     'Öğrencinin kaç TL’si kalır?', say((180, 210, 240, 420)), kalan - Q(y2, 100) * kalan,
     'Kitaptan sonra 600 − 180 = 420 TL kalır; yarısı oyuna gider: 210 TL kalır.', senaryo=True)

# ---------- denetim ----------
assert len(SORU) == 20
senaryolu = [i for i, z in enumerate(SORU, 1) if z['senaryo']]
assert 6 <= len(senaryolu) <= 7, senaryolu
anahtar = ''.join(z['harf'] for z in SORU)
assert Counter(anahtar) == Counter(A=5, B=5, C=5, D=5), (anahtar, Counter(anahtar))
assert not any(anahtar[i] == anahtar[i + 1] == anahtar[i + 2] for i in range(18)), anahtar


# ---------- sayfa ----------
def soru(n, z):
    stil = {1: '1fr', 3: 'repeat(2,1fr)', 4: '1fr', 5: 'repeat(2,1fr)', 9: '1fr', 12: 'repeat(2,1fr)'}.get(n, 'repeat(4,1fr)')
    ek = ' style="white-space:normal"' if n in (1, 9) else ''
    alt = f' style="padding-bottom:{BOSLUK[n]}px"' if n in BOSLUK else ''
    return (f'<div class="soru"{alt}><span class="no">{n}</span><p>{z["metin"]}</p>{z["sekil"]}<p>{z["sor"]}</p>'
            f'<div class="siklar" style="grid-template-columns:{stil}">'
            + ''.join(f'<div class="sik"{ek}><b>{h})</b> {o}</div>' for h, o in zip('ABCD', z['sik'])) + '</div></div>')


KIR = (3, 6, 9, 12, 14, 16, 19)
# son soru sayfasında sütunları dengeli doldurmak için soru altı boşluk (px)
BOSLUK = {1: 60, 3: 34, 4: 34, 6: 42, 7: 42, 9: 28, 10: 28, 12: 62, 14: 75, 16: 50, 17: 50, 19: 70}
sorular = ''.join(('<div style="break-after:column"></div>' if i in KIR else '') + soru(i, z) for i, z in enumerate(SORU, 1))
tablo = ('<table class="anahtar">' + ''.join(
    '<tr>' + ''.join(f'<th>{i + j + 1}</th>' for j in range(10)) + '</tr><tr>'
    + ''.join(f'<td>{SORU[i + j]["harf"]}</td>' for j in range(10)) + '</tr>' for i in (0, 10)) + '</table>')
cozumler = ''.join(f'<div class="cozum"><b>{i}.</b> {z["cozum"]}</div>' for i, z in enumerate(SORU, 1))

CSS = TEMALAR['lgs'] + '''
.serit{background:var(--mz1);border-left-color:var(--mavi)}
.sorular{column-rule-color:#c4e3e8;font-size:14.8px;line-height:1.5;height:auto}
.soru{margin:0;padding-bottom:26px}.soru p{margin:0 0 6px}
.soru svg{display:block;margin:10px auto 12px;width:100%;height:auto;max-width:330px}
.siklar{margin-top:8px;gap:10px 6px;font-size:15.5px}
.sik{white-space:nowrap}
.nt{text-align:center;font-size:11px;color:#5f7378;margin:-5px 0 8px}
.mini{border-collapse:collapse;display:inline-table;vertical-align:middle;font-size:12.5px;margin:0;width:auto}
.mini th,.mini td{border:1px solid #8fc6cf;padding:0 6px;height:19px;text-align:center}.mini th{background:#daf3f6}
.ifade{text-align:center;font-size:19px;font-weight:700;color:var(--lacivert);background:var(--mz1);border:1px solid var(--kenar);border-radius:9px;padding:13px 6px;margin:6px 0 9px}
.anahtar{width:calc(100% - 2px)!important}.anahtar th,.anahtar td{border-color:#8fc6cf}
.cozumler{font-size:12.8px;line-height:19px}.cozum{margin-bottom:9px}
body>.serit,body>.bolum,.baslik-kutusu{margin-right:2px}
'''
H = ('<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8">'
     '<meta name="ust-yazi" content="7. Sınıf Matematik • Oran ve Doğru Orantı"><meta name="tema" content="lgs">'
     f'<meta name="qr" content="https://pdf.mustafaktoriyel.com/k/{PID}/">'
     f'<link rel="stylesheet" href="../sablon.css"><title>Oran ve Doğru Orantı – Yeni Nesil Test</title><style>{CSS}</style></head><body>'
     '<div class="baslik-kutusu"><img class="logo-tam" src="../logo-tam.png" alt="mustafaktoriyel"><div><h1>7. Sınıf Matematik<br>'
     'Oran ve Doğru Orantı – Yeni Nesil Test</h1><div class="alt">Karşılaştırma&nbsp;• Oran&nbsp;• Denk oranlar&nbsp;• '
     'Doğru orantı&nbsp;• Grafik&nbsp;• Yüzde</div></div></div>'
     '<div class="bilgi"><span class="a">Adı Soyadı:</span><span class="b">Sınıf:</span><span class="c">No:</span><span class="d">Süre: 40 dk</span></div>'
     '<div class="serit">Bu test <b>20 sorudan</b> oluşmaktadır. Her sorunun yalnızca bir doğru cevabı vardır. '
     'Önce <b>Oran ve Doğru Orantı Konu Özetini</b> gözden geçirmen önerilir.</div>'
     f'<div class="bolum">ORAN VE DOĞRU ORANTI <span class="t">(Sorular 1–20)</span></div><div class="sorular">{sorular}</div>'
     f'<div style="break-before:page"></div><div class="bolum">CEVAP ANAHTARI</div>{tablo}'
     f'<div class="bolum">KISA ÇÖZÜMLER</div><div class="cozumler">{cozumler}</div></body></html>')
with open(os.path.join(D, 'test.html'), 'w', encoding='utf-8') as f:
    f.write(H)
print(anahtar, 'senaryolu:', senaryolu)
