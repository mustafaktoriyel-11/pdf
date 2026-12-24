"""5. Sınıf İstatistiksel Araştırma Süreci yeni nesil test (20 soru, 4 şık). Kullanım: python3 uret.py  ->  test.html
Her cevap sorunun verilerinden yeniden hesaplanır; dört şıktan yalnız birinin doğru olduğu assert ile denetlenir."""
import math, os, sys
from collections import Counter
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.dont_write_bytecode = True
from ayt_ozet import TEMALAR

PID = '5-sinif-veri-yeni-nesil-test'
K, KK, DOLGU, ACIK, KOYU = '#007A91', '#00525F', '#d4eef2', '#ecf9fb', '#222'
SARI, YES, KIRM, MAVI2, MOR, TUR = '#f2b92c', '#5cbf7a', '#e5837a', '#6fa8dc', '#a58bd0', '#e99a55'


# ---------- SVG ----------
def svg(w, h, *g):
    assert w <= 322
    return f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}">{"".join(g)}</svg>'


def yazi(x, y, m, boy=14, renk=KK, hiza='middle'):
    return (f'<text x="{x:g}" y="{y:g}" text-anchor="{hiza}" font-family="DejaVu Sans" font-size="{boy}" '
            f'font-weight="700" fill="{renk}">{m}</text>')


def cz(a, b, c, d, renk=KK, kal=1.6):
    return f'<line x1="{a:g}" y1="{b:g}" x2="{c:g}" y2="{d:g}" stroke="{renk}" stroke-width="{kal}" stroke-linecap="round"/>'


def dik(x, y, w, h, dolgu=DOLGU, renk=KK, kal=1.6, rx=0):
    return (f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{rx}" fill="{dolgu}" '
            f'stroke="{renk}" stroke-width="{kal}"/>')


def daire(x, y, r, dolgu=DOLGU, renk=KK, kal=1.4):
    return f'<circle cx="{x:g}" cy="{y:g}" r="{r:g}" fill="{dolgu}" stroke="{renk}" stroke-width="{kal}"/>'


def yol(d, dolgu='none', renk=KK, kal=1.6):
    return f'<path d="{d}" fill="{dolgu}" stroke="{renk}" stroke-width="{kal}" stroke-linejoin="round" stroke-linecap="round"/>'


def nokta_grafigi(veri, renk, baslik, w=300):
    """veri: [(ad, sayı)]; her nokta 1 birim."""
    enb = max(n for _, n in veri)
    taban = 30 + enb * 17 + 6
    g = [yazi(w / 2, 15, baslik, 13)]
    ara = (w - 10) / len(veri)
    for i, (ad, n) in enumerate(veri):
        x = 5 + ara * (i + .5)
        g += [daire(x, taban - 10 - j * 17, 7, renk) for j in range(n)]
        g.append(yazi(x, taban + 17, ad, 12.5))
    g.append(cz(8, taban, w - 8, taban, KOYU, 1.8))
    return svg(w, taban + 23, *g)


def sutun_grafigi(veri, adim, ust, eksen, renk=MAVI2, px=17, w=312):
    """veri: [(ad, sayı ya da None)]; None: sütunu çizilmemiş grup (?)."""
    taban = 32 + ust / adim * px
    Y = lambda v: taban - v / adim * px
    g = [yazi(4, 14, eksen, 12, KK, 'start')]
    for k in range(ust // adim + 1):
        v = k * adim
        g.append(cz(34, Y(v), w - 4, Y(v), '#bcdde3', 1) + yazi(28, Y(v) + 4.5, str(v), 11.5, KOYU, 'end'))
    ara = (w - 40) / len(veri)
    for i, (ad, n) in enumerate(veri):
        x = 36 + ara * (i + .5)
        if n is None:
            g.append(yazi(x, taban - 12, '?', 24, '#a86400'))
        else:
            assert n <= ust
            g.append(dik(x - 18, Y(n), 36, taban - Y(n), renk, KK, 1.3))
        g.append(yazi(x, taban + 17, ad, 11.5))
    g.append(cz(34, taban, w - 4, taban, KOYU, 1.8) + cz(34, 22, 34, taban, KOYU, 1.8))
    return svg(w, taban + 23, *g)


def dilimler(cx, cy, r, parcalar):
    """parcalar: [(kesir 0-1, renk)] 12 yönünden saat yönünde."""
    p = lambda a: (cx + r * math.sin(2 * math.pi * a), cy - r * math.cos(2 * math.pi * a))
    g, a = [], 0
    for f, renk in parcalar:
        (x0, y0), (x1, y1) = p(a), p(a + f)
        g.append(yol(f'M{cx} {cy}L{x0:.2f} {y0:.2f}A{r} {r} 0 {int(f > .5)} 1 {x1:.2f} {y1:.2f}z', renk, KK, 1.4))
        a += f
    assert abs(a - 1) < 1e-9
    return ''.join(g)


def cetele(x, y, n, ara=7, boy=20):
    g = []
    while n > 0:
        m = min(n, 5)
        g += [cz(x + i * ara, y, x + i * ara, y + boy, KK, 2.2) for i in range(min(m, 4))]
        if m == 5:
            g.append(cz(x - 4, y + boy - 3, x + 3 * ara + 4, y + 3, '#a86400', 2.4))
        x += 3 * ara + 15
        n -= 5
    return ''.join(g)


def tablo_h(basliklar, satirlar):
    return ('<table class="tablo">' + ('<tr>' + ''.join(f'<th>{b}</th>' for b in basliklar) + '</tr>' if basliklar else '')
            + ''.join('<tr>' + ''.join(f'<td>{h}</td>' for h in s) + '</tr>' for s in satirlar) + '</table>')


def sayilar(*n):
    return [(str(x), x) for x in n]


# ---------- soru kaydı ----------
SORU = []


def ekle(metin, sekil, sor, siklar, dogru, cozum, senaryo=False, sirali=True, kos=None, sutun=4):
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
                     cozum=cozum, senaryo=senaryo, sutun=sutun))


# ===== 1 araştırma sorusu =====
s = [('Bir haftada kaç gün vardır?', False, False), ('Senin adında kaç harf vardır?', False, False),
     ('Okulumuzdaki 5. sınıflar teneffüste en çok hangi oyunu oynar?', True, True), ('Türkiye’nin başkenti neresidir?', False, False)]
ekle('Araştırma sorusu, cevaplamak için birçok kişiden veri toplanan sorudur.', '',
     'Aşağıdakilerden hangisi bir araştırma sorusudur?', [(m, cok and degisir) for m, cok, degisir in s], True,
     'Cevabı bulmak için birçok öğrenciden veri toplamak gerekir.', sirali=False, sutun=1)

# ===== 2 kategorik veri =====
kartlar = [('En sevdiği', 'çizgi film', 'ad'), ('Boyunun', 'uzunluğu', 'sayi'), ('Kardeş', 'sayısı', 'sayi'), ('Çantasının', 'kütlesi', 'sayi')]
g = []
for i, (a1, a2, _) in enumerate(kartlar):
    x, y = 6 + (i % 2) * 156, 4 + (i // 2) * 70
    g.append(dik(x, y, 148, 62, '#fff', KK, 1.8, 10) + yazi(x + 74, y + 17, f'{i+1}. kart', 11.5, '#a86400') + yazi(x + 74, y + 36, a1, 14) + yazi(x + 74, y + 54, a2, 14))
ekle('Her öğrenciye aşağıdaki kartlardaki bilgiler soruluyor.', svg(316, 140, *g), 'Hangi karttaki sorunun cevapları kategorik veridir?',
     [(f'{i}. kart', kartlar[i - 1][2] == 'ad') for i in (1, 2, 3, 4)], True,
     'Çizgi film adları grup adıdır; diğerleri sayma ya da ölçme ile bulunan sayılardır.', sirali=False)

# ===== 3 uygun anket sorusu (senaryo) =====
raf = svg(280, 88, dik(10, 6, 260, 76, '#f3dfb6', '#a8793a', 2, 4), cz(10, 44, 270, 44, '#a8793a', 4),
          *[dik(20 + i * 17, 12 + (i * 7) % 9, 13, 30 - (i * 7) % 9, [MAVI2, KIRM, YES, SARI, MOR][i % 5], KK, 1) for i in range(10)],
          *[dik(92 + i * 17, 50 + (i * 5) % 8, 13, 31 - (i * 5) % 8, [SARI, MOR, MAVI2, KIRM, YES][i % 5], KK, 1) for i in range(10)])
s = [('“Okumayı seviyorsun, değil mi?”', False, True), ('“Kütüphane hangi katta?”', True, False),
     ('“Kaç yaşındasın?”', True, False), ('“En çok hangi tür kitap okumak istersin?”', True, True)]
ekle('Defne, okul kütüphanesine en çok hangi türde kitap alınması gerektiğini araştırıyor.', raf,
     'Defne ankette hangi soruyu sormalıdır?', [(m, tarafsiz and ilgili) for m, tarafsiz, ilgili in s], True,
     'Soru hem tarafsız olmalı hem de kitap türünü sormalı.', senaryo=True, sirali=False, sutun=1)

# ===== 4 iki şey bir arada =====
form = svg(300, 108, dik(8, 8, 284, 96, '#fff', KK, 2, 10), dik(115, 1, 70, 15, '#d5dee0', '#6d858b', 1.4, 5),
           yazi(150, 42, 'Süt ve muz sever misin?', 15), dik(70, 62, 17, 17, '#fff', KK, 1.6, 3), yazi(96, 76, 'Evet', 14, KK, 'start'),
           dik(180, 62, 17, 17, '#fff', KK, 1.6, 3), yazi(206, 76, 'Hayır', 14, KK, 'start'))
konu_sayisi = len('süt ve muz'.split(' ve '))
s = [('Soru çok kısadır.', 'kisa'), ('Bir soruda iki ayrı şey sorulmuştur.', 2), ('Evet ve Hayır seçeneği birlikte olmaz.', 'secenek'), ('Ankette yiyecek sorulmaz.', 'yasak')]
ekle('Bir öğrenci sütü seviyor, muzu sevmiyor. Aşağıdaki formu dolduramıyor.', form, 'Bunun nedeni hangisidir?',
     [(m, d) for m, d in s], konu_sayisi, 'Süt ve muz ayrı ayrı sorulmalıdır.', sirali=False, sutun=1)

# ===== 5 çetele tablosu okuma =====
kitap = {'Masal': 8, 'Roman': 6, 'Şiir': 3, 'Bilim': 7}
g = [dik(6, 4, 296, 24, K, K) + yazi(66, 21, 'Kitap türü', 13, '#fff') + yazi(212, 21, 'Çetele', 13, '#fff')]
for i, (ad, n) in enumerate(kitap.items()):
    y = 28 + i * 30
    g.append(dik(6, y, 296, 30, '#fff', '#85b4bd', 1) + yazi(66, y + 20, ad, 13.5) + cetele(145, y + 5, n))
g.append(cz(126, 4, 126, 148, KK, 1.2))
ekle('Bir günde kütüphaneden alınan kitaplar çeteleyle kaydedilmiştir.', svg(310, 152, *g),
     'Masal ve bilim kitaplarının sayısı toplam kaçtır?', sayilar(13, 14, 15, 16), kitap['Masal'] + kitap['Bilim'], 'Masal 8, bilim 7: 8 + 7 = 15')

# ===== 6 simgelerden çetele =====
hava = 'G B G Y G G B Y G B G Y B G'.split()


def hsimge(x, y, t):
    if t == 'G':
        return ''.join(cz(x + 8 * math.cos(a * math.pi / 4), y + 8 * math.sin(a * math.pi / 4), x + 13 * math.cos(a * math.pi / 4), y + 13 * math.sin(a * math.pi / 4), '#c98a00', 2) for a in range(8)) + daire(x, y, 6.5, SARI, '#c98a00')
    bulut = yol(f'M{x-11} {y+4}q-3 -9 6 -9q3 -9 11 -4q10 -1 8 8q1 5 -4 5z', '#dfe7ea', '#607d86', 1.4)
    if t == 'B':
        return bulut
    return bulut + ''.join(cz(x + d, y + 8, x + d - 3, y + 14, '#2a78c2', 2) for d in (-5, 2, 9))


g = [hsimge(28 + (i % 7) * 43, 18 + (i // 7) * 38, t) for i, t in enumerate(hava)]
ekle('Bir köyde 14 günün hava durumu resimlerle gösterilmiştir.', svg(310, 76, *g), 'Güneşli günlerin çetelesi hangisidir?',
     [(svg(84, 24, cetele(8, 2, n)), n) for n in (6, 7, 8, 9)], hava.count('G'), 'Güneş resmi 7 tanedir: 1 beşlik ve 2 çizgi.', sutun=2)

# ===== 7 eksik sıklık değeri =====
kulup = {'Satranç': 8, 'Resim': None, 'Müzik': 7, 'Robotik': 9}
toplam = 30
ekle(f'{toplam} öğrencinin her biri bir kulüp seçmiştir.',
     tablo_h(['Kulüp', 'Sıklık değeri'], [[a, '▢' if n is None else n] for a, n in kulup.items()]),
     '▢ yerine hangi sayı yazılmalıdır?', sayilar(6, 7, 8, 9), toplam - sum(n for n in kulup.values() if n), '30 − (8 + 7 + 9) = 6')

# ===== 8 kuş gözlemi: yanlış çizilen sütun (senaryo) =====
notlar = {'Serçe': 7, 'Güvercin': 4, 'Karga': 3, 'Martı': 2}
cizilen = [('Serçe', 7), ('Güvercin', 4), ('Karga', 3), ('Martı', 3)]
(yanlis,) = [(a, n - notlar[a]) for a, n in cizilen if n != notlar[a]]
ekle('Ege’nin notu: ' + ', '.join(f'{n} {a.lower()}' for a, n in notlar.items()) + '. Grafiği çizerken bir sütunu yanlış yapmıştır.',
     nokta_grafigi(cizilen, '#b98a62', 'Görülen kuşlar (1 nokta = 1 kuş)'), 'Grafiği düzeltmek için ne yapmalıdır?',
     [('Serçeden bir nokta silmeli.', ('Serçe', 1)), ('Güvercine bir nokta eklemeli.', ('Güvercin', -1)),
      ('Kargaya bir nokta eklemeli.', ('Karga', -1)), ('Martıdan bir nokta silmeli.', ('Martı', 1))], yanlis,
     'Notta 2 martı var, grafikte 3 nokta çizilmiş.', senaryo=True, sirali=False, sutun=1)

# ===== 9 grafiğe uyan tablo =====
calgi = [('Flüt', 4), ('Gitar', 6), ('Keman', 2), ('Davul', 3)]


def mt(v):
    return tablo_h(None, [[a for a, _ in calgi], list(v)])


s = [(4, 6, 3, 2), (4, 6, 2, 3), (4, 5, 2, 3), (6, 4, 2, 3)]
ekle('Bir müzik kursundaki öğrencilerin çaldığı çalgılar gösterilmiştir.', nokta_grafigi(calgi, MOR, 'Çalınan çalgı'),
     'Aşağıdaki tablolardan hangisi bu grafiğe uyar?', [(mt(v), v) for v in s], tuple(n for _, n in calgi),
     'Flüt 4, Gitar 6, Keman 2, Davul 3', sirali=False, sutun=1)

# ===== 10 eşit olması için =====
renkler = [('Mavi', 8), ('Kırmızı', 4), ('Yeşil', 5), ('Mor', 2)]
ekle('Bir sınıfta en sevilen renkler gösterilmiştir.', nokta_grafigi(renkler, '#5aa7d6', 'En sevilen renk (1 nokta = 1 öğrenci)'),
     'Sınıfa yeni gelen kaç öğrenci moru seçerse mor ile mavi eşit olur?', sayilar(3, 4, 5, 6),
     dict(renkler)['Mavi'] - dict(renkler)['Mor'], 'Mavi 8, mor 2: 8 − 2 = 6')

# ===== 11 geri dönüşüm (senaryo) =====
atik = [('Kâğıt', 14), ('Plastik', 10), ('Cam', 6), ('Metal', 4)]
sec = [('Plastik ve metal', ['Plastik', 'Metal']), ('Plastik ve cam', ['Plastik', 'Cam']),
       ('Cam ve metal', ['Cam', 'Metal']), ('Cam, plastik, metal', ['Cam', 'Plastik', 'Metal'])]
ekle('Bir okulda geri dönüşüm kutularındaki atıklar sayılmıştır.', sutun_grafigi(atik, 2, 16, 'Atık sayısı', YES, px=14),
     'Kâğıt atık sayısı, hangi atıkların toplamına eşittir?', [(m, sum(dict(atik)[a] for a in ads)) for m, ads in sec],
     dict(atik)['Kâğıt'], 'Kâğıt 14; plastik + metal = 10 + 4 = 14', senaryo=True, sirali=False, sutun=2)

# ===== 12 sekiz eş dilim =====
spor = [('Yüzme', 3, MAVI2), ('Okçuluk', 2, SARI), ('Tenis', 2, YES), ('Judo', 1, KIRM)]
g = [dilimler(95, 66, 62, [(1 / 8, r) for _, n, r in spor for _ in range(n)])]
for i, (ad, n, r) in enumerate(spor):
    g.append(dik(196, 18 + i * 28, 18, 18, r, KK, 1.2, 4) + yazi(222, 32 + i * 28, ad, 14, KK, 'start'))
ekle('40 öğrencinin seçtiği spor kursları, 8 eş dilime ayrılmış daire grafiğinde gösterilmiştir.', svg(310, 132, *g),
     'Yüzme kursunu kaç öğrenci seçmiştir?', sayilar(3, 5, 8, 15), 40 // sum(n for _, n, _ in spor) * spor[0][1],
     'Bir dilim 40 ÷ 8 = 5 kişi; yüzme 3 dilim: 3 × 5 = 15')

# ===== 13 yanlış ifade =====
gun = dict([('Pzt.', 20), ('Salı', 35), ('Çar.', 25), ('Per.', 10), ('Cuma', 30)])
ifade = [('En az öğrenci perşembe günü gelmiştir.', min(gun, key=gun.get) == 'Per.'),
         ('Cuma günü, çarşambadan 5 kişi fazla gelmiştir.', gun['Cuma'] - gun['Çar.'] == 5),
         ('Salı günü gelenler, perşembenin 3 katıdır.', gun['Salı'] == 3 * gun['Per.']),
         ('Pazartesi ve cuma toplam 50 kişi gelmiştir.', gun['Pzt.'] + gun['Cuma'] == 50)]
ekle('Grafik, kütüphaneye gelen öğrenci sayılarını gösteriyor.', sutun_grafigi(list(gun.items()), 5, 40, 'Öğrenci sayısı', MAVI2, px=19),
     'Aşağıdakilerden hangisi <u>yanlıştır</u>?', ifade, False,
     'Salı 35, perşembe 10; 10’un 3 katı 30 eder, 35 etmez.', sirali=False, sutun=1)

# ===== 14 eksik sütun (senaryo) =====
fidan = [('Çam', 15), ('Meşe', 10), ('Ladin', None), ('Kavak', 5)]
ekle('Bir köyde toplam 40 fidan dikilmiştir. Ladin sütunu henüz çizilmemiştir.', sutun_grafigi(fidan, 5, 20, 'Fidan sayısı', '#7cbf5a', px=26),
     'Kaç ladin fidanı dikilmiştir?', sayilar(5, 10, 15, 30), 40 - sum(n for _, n in fidan if n), '40 − (15 + 10 + 5) = 10', senaryo=True)

# ===== 15 çeyrekten bütüne (senaryo) =====
g = [dilimler(100, 66, 60, [(.5, '#f3c7a0'), (.25, '#b9d98c'), (.25, '#e9a3b0')]),
     yazi(130, 71, 'Poğaça', 13), yazi(73, 97, 'Simit', 13), yazi(73, 43, 'Börek', 13),
     dik(200, 42, 106, 48, '#fff', KK, 1.6, 8), yazi(253, 62, 'Simit:', 14), yazi(253, 82, '7 tane', 14)]
ekle('Bir kermeste satılan yiyecekler daire grafiğinde gösterilmiştir. Simit dilimi dairenin çeyreğidir.', svg(310, 132, *g),
     'Toplam kaç yiyecek satılmıştır?', sayilar(14, 21, 28, 35), 7 * int(1 / .25), 'Çeyrek 7 ise bütün 4 × 7 = 28', senaryo=True)

# ===== 16 tabloya uyan daire =====
boncuk = [('Kırmızı', 8, KIRM), ('Mavi', 4, MAVI2), ('Sarı', 4, SARI)]
top = sum(n for _, n, _ in boncuk)
paylar = [(8 / top, 4 / top, 4 / top), (1 / 3, 1 / 3, 1 / 3), (.25, .5, .25), (.75, .125, .125)]
anahtarcik = ''.join(dik(62 + i * 72, 3, 13, 13, r, KK, 1, 3) + yazi(80 + i * 72, 14, a, 11.5, KK, 'start') for i, (a, _, r) in enumerate(boncuk))
ekle('Bir kutudaki boncukların renkleri tabloda verilmiştir.',
     tablo_h(['Renk', 'Boncuk sayısı'], [[a, n] for a, n, _ in boncuk]) + svg(290, 20, anahtarcik),
     'Bu tabloya uyan daire grafiği hangisidir?',
     [(svg(48, 48, dilimler(24, 24, 23, list(zip(p, [r for *_, r in boncuk])))), p) for p in paylar],
     tuple(n / top for _, n, _ in boncuk), '16 boncuğun 8’i kırmızı (yarısı), 4’ü mavi ve 4’ü sarı (çeyrek).', sirali=False, sutun=4)

# ===== 17 daire grafiğini yorumlama =====
yer = [('Park', 5, TUR), ('Sinema', 2, MOR), ('Müze', 1, YES)]
pay = {a: n / 8 for a, n, _ in yer}
g = [dilimler(95, 52, 48, [(pay[a], r) for a, _, r in yer])]
for i, (ad, _, r) in enumerate(yer):
    g.append(dik(196, 18 + i * 28, 18, 18, r, KK, 1.2, 4) + yazi(222, 32 + i * 28, ad, 14, KK, 'start'))
s = [('Park, diğer ikisinin toplamından azdır.', pay['Park'] < pay['Sinema'] + pay['Müze']),
     ('Kaç kişiye sorulduğu okunabilir.', False),
     ('Sinema ile müze eşit seçilmiştir.', pay['Sinema'] == pay['Müze']),
     ('Yarıdan fazlası parkı seçmiştir.', pay['Park'] > .5)]
ekle('Öğrencilere hafta sonu nereye gitmek istedikleri sorulmuştur.', svg(310, 104, *g), 'Daire grafiğine göre hangisi doğrudur?',
     s, True, 'Park dilimi yarım daireden büyüktür.', sirali=False, sutun=1)

# ===== 18 iki sınıf, farklı bütün (senaryo, iki grup) =====
mevcut = {'5/A': (12, .5), '5/B': (32, .25)}
g = []
for i, (ad, (n, pay)) in enumerate(mevcut.items()):
    cx = 80 + i * 150
    g.append(yazi(cx, 15, f'{ad}: {n} öğrenci', 13) + dilimler(cx, 68, 42, [(pay, YES), (1 - pay, '#e4ecee')]))
g.append(dik(96, 118, 14, 14, YES, KK, 1, 3) + yazi(116, 130, 'Satranç oynayanlar', 12.5, KK, 'start'))
kisi = {a: int(n * p) for a, (n, p) in mevcut.items()}
ekle('Ali: “5/A’nın dilimi büyük, demek ki 5/A’da satranç oynayan daha çoktur.” diyor.', svg(310, 138, *g),
     'Gerçekte 5/B’de satranç oynayan kaç kişi fazladır?', sayilar(1, 2, 4, 20), kisi['5/B'] - kisi['5/A'],
     '5/A: 12’nin yarısı 6. 5/B: 32’nin çeyreği 8. Fark 8 − 6 = 2.', senaryo=True)


# ===== 19 taraflı grup (senaryo) =====
def kisi_c(x, y, r):
    return daire(x, y, 7, r) + yol(f'M{x-11} {y+28}q0 -19 11 -19q11 0 11 19z', r, KK, 1.4)


g = [kisi_c(20 + i * 30, 12, [MAVI2, KIRM, YES, SARI, MOR][i % 5]) for i in range(10)]
s = [('Her sınıftan rastgele seçilen 5 öğrenciye', True, True), ('Yalnız kendi sıra arkadaşına', False, False),
     ('Yalnız aşçılık kulübü üyelerine', False, True), ('Yalnız öğretmenlere', False, True)]
ekle('Yemekhaneye yeni bir yemek eklenecektir.', svg(310, 44, *g),
     'Kimlere sorulursa okul en iyi temsil edilir?', [(m, her and kalabalik) for m, her, kalabalik in s], True,
     'Her sınıftan öğrenci sorulursa bütün okul temsil edilir.', senaryo=True, sirali=False, sutun=1)

# ===== 20 grafikten söylenemeyen =====
kahv = dict([('Peynir', 9), ('Zeytin', 5), ('Yumurta', 12), ('Bal', 4)])
bilgi = {'adet'}  # grafikte yalnız kişi sayıları var
ifade = [('En çok yumurta seçilmiştir.', {'adet'}), ('Toplam 30 kişi cevap vermiştir.', {'adet'}),
         ('Yumurtayı en çok kızlar seçmiştir.', {'adet', 'kız-erkek'}), ('Bal, en az seçilen kahvaltılıktır.', {'adet'})]
assert max(kahv, key=kahv.get) == 'Yumurta' and sum(kahv.values()) == 30 and min(kahv, key=kahv.get) == 'Bal'
ekle('Öğrencilerin en sevdiği kahvaltılıklar:', sutun_grafigi(list(kahv.items()), 2, 12, 'Öğrenci sayısı', TUR, px=13),
     'Bu grafikten hangisi <u>söylenemez</u>?', [(m, g_ <= bilgi) for m, g_ in ifade], False,
     'Grafikte kız ve erkek sayıları verilmemiştir.', sirali=False, sutun=1)

# ---------- denetim ----------
assert len(SORU) == 20
senaryolu = [i for i, z in enumerate(SORU, 1) if z['senaryo']]
assert 6 <= len(senaryolu) <= 7, senaryolu
anahtar = ''.join(z['harf'] for z in SORU)
assert Counter(anahtar) == Counter(A=5, B=5, C=5, D=5), Counter(anahtar)
assert not any(anahtar[i] == anahtar[i + 1] == anahtar[i + 2] for i in range(18)), anahtar


# ---------- sayfa ----------
def soru(n, z):
    k = z['sutun']
    return (f'<div class="soru"><span class="no">{n}</span><p>{z["metin"]}</p>{z["sekil"]}<p>{z["sor"]}</p>'
            f'<div class="siklar" style="grid-template-columns:repeat({k},1fr)">'
            + ''.join(f'<div class="sik{" g" if "<svg" in o or "<table" in o else ""}"><b>{h})</b> {o}</div>' for h, o in zip('ABCD', z['sik'])) + '</div></div>')


KIR = (3, 5, 8, 10, 13, 15, 18)
sorular = ''.join(('<div style="break-after:column"></div>' if i in KIR else '') + soru(i, z) for i, z in enumerate(SORU, 1))
tablo = ('<table class="anahtar">' + ''.join(
    '<tr>' + ''.join(f'<th>{i + j + 1}</th>' for j in range(10)) + '</tr><tr>'
    + ''.join(f'<td>{SORU[i + j]["harf"]}</td>' for j in range(10)) + '</tr>' for i in (0, 10)) + '</table>')
cozumler = ''.join(f'<div class="cozum"><b>{i}.</b> {z["cozum"]}</div>' for i, z in enumerate(SORU, 1))

CSS = TEMALAR['lgs'] + '''
.serit{background:var(--mz1);border-left-color:var(--mavi)}
.sorular{column-rule-color:#c4e3e8;font-size:14px;line-height:1.45;height:auto}
.soru{margin:0;padding-bottom:12px}.soru p{margin:0 0 6px}
.soru svg{display:block;margin:6px auto 9px}
.siklar{margin-top:8px;gap:8px 6px;font-size:14.5px}
.sik{white-space:normal}
.sik svg{display:inline-block;margin:0;vertical-align:middle}.sik.g{display:flex;align-items:center;gap:3px}
.baslik-kutusu h1{font-size:19px}
.tablo{margin:4px auto 9px;width:auto;min-width:74%;font-size:13px}.tablo td,.tablo th{border-color:#a9d6de;padding:2px 12px;line-height:19px}
.sik .tablo{margin:0;min-width:0;display:inline-table;vertical-align:top;font-size:11.5px}.sik .tablo td,.sik .tablo th{padding:0 7px;line-height:16px}
.ifade{text-align:center;font-size:19px;font-weight:700;color:var(--lacivert);background:var(--mz1);border:1px solid var(--kenar);border-radius:9px;padding:13px 6px;margin:6px 0 9px}
.anahtar{width:calc(100% - 2px)!important}.anahtar th,.anahtar td{border-color:#8fc6cf}
.cozumler{font-size:12.8px;line-height:19px}.cozum{margin-bottom:9px}
body>.serit,body>.bolum,.baslik-kutusu{margin-right:2px}
'''
H = ('<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8">'
     '<meta name="ust-yazi" content="5. Sınıf Matematik • İstatistiksel Araştırma"><meta name="tema" content="lgs">'
     f'<meta name="qr" content="https://pdf.mustafaktoriyel.com/k/{PID}/">'
     f'<link rel="stylesheet" href="../sablon.css"><title>İstatistiksel Araştırma – Yeni Nesil Test</title><style>{CSS}</style></head><body>'
     '<div class="baslik-kutusu"><img class="logo-tam" src="../logo-tam.png" alt="mustafaktoriyel"><div><h1>5. Sınıf Matematik<br>'
     'İstatistiksel Araştırma – Yeni Nesil Test</h1><div class="alt">Anket&nbsp;• Sıklık tablosu&nbsp;• '
     'Grafikler&nbsp;• Yorumlama</div></div></div>'
     '<div class="bilgi"><span class="a">Adı Soyadı:</span><span class="b">Sınıf:</span><span class="c">No:</span><span class="d">Süre: 40 dk</span></div>'
     '<div class="serit">Bu test <b>20 sorudan</b> oluşmaktadır. Her sorunun yalnızca bir doğru cevabı vardır. '
     'Önce <b>İstatistiksel Araştırma</b> konu özetini gözden geçirmen önerilir.</div>'
     f'<div class="bolum">İSTATİSTİKSEL ARAŞTIRMA SÜRECİ <span class="t">(Sorular 1–20)</span></div><div class="sorular">{sorular}</div>'
     f'<div style="break-before:page"></div><div class="bolum">CEVAP ANAHTARI</div>{tablo}'
     f'<div class="bolum">KISA ÇÖZÜMLER</div><div class="cozumler">{cozumler}</div></body></html>')
with open(os.path.join(D, 'test.html'), 'w', encoding='utf-8') as f:
    f.write(H)
print(anahtar, 'senaryolu:', senaryolu)
