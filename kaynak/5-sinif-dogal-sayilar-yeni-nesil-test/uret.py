"""5. Sınıf Doğal Sayılar ve İşlemler yeni nesil test (20 soru, 4 şık). Kullanım: python3 uret.py  ->  test.html
Her cevap sorunun verilerinden yeniden hesaplanır; dört şıktan yalnız birinin doğru olduğu assert ile denetlenir."""
import math, os, re, sys
from collections import Counter
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.dont_write_bytecode = True
from ayt_ozet import TEMALAR

PID = '5-sinif-dogal-sayilar-yeni-nesil-test'
K, KK, DOLGU, ACIK, KOYU = '#007A91', '#00525F', '#d4eef2', '#ecf9fb', '#222'
A, AA, SOLUK = '#a86400', '#ffe6a8', '#5f7378'


def N(n):
    """büyük sayı: üçlü bölükler, kırılmayan boşluk."""
    return f'{n:,}'.replace(',', '\u00a0')


def oku(n):
    """sayının Türkçe okunuşu (denetim ve cevaplar için)."""
    bir = ['', 'bir', 'iki', 'üç', 'dört', 'beş', 'altı', 'yedi', 'sekiz', 'dokuz']
    on = ['', 'on', 'yirmi', 'otuz', 'kırk', 'elli', 'altmış', 'yetmiş', 'seksen', 'doksan']
    c = []
    for us, ad in ((9, 'milyar'), (6, 'milyon'), (3, 'bin'), (0, '')):
        g = n // 10 ** us % 1000
        if not g:
            continue
        y, o, b = g // 100, g // 10 % 10, g % 10
        s = ([bir[y]] if y > 1 else []) + (['yüz'] if y else []) + [on[o], bir[b]]
        if us == 3 and g == 1:
            s = []
        c += [x for x in s if x] + ([ad] if ad else [])
    return ' '.join(c)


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


def ok(x1, y1, x2, y2, renk=K, kal=2.2):
    a = math.atan2(y2 - y1, x2 - x1)
    p = [(x2 - 9 * math.cos(a + t), y2 - 9 * math.sin(a + t)) for t in (.45, -.45)]
    return cz(x1, y1, x2 - 4 * math.cos(a), y2 - 4 * math.sin(a), renk, kal) + \
        f'<path d="M{x2:g} {y2:g}L{p[0][0]:.1f} {p[0][1]:.1f}L{p[1][0]:.1f} {p[1][1]:.1f}z" fill="{renk}"/>'


def S(n):
    """sayı şıkkı: (yazı, değer)."""
    return (N(n), n)


# ===== 1 izlenme sayısı (senaryo) =====
izlenme = 32045608
s1 = svg(300, 138, dik(10, 4, 280, 130, '#fff', KK, 2.4, 14), dik(22, 16, 256, 72, DOLGU, DOLGU, 1, 8),
         daire(150, 52, 24, '#fff'), cok([(143, 39), (143, 65), (165, 52)], K, K),
         yazi(150, 116, N(izlenme) + ' izlenme', 20))
ekle('Bir şarkının videosunun altında izlenme sayısı yazıyor.', s1, 'Bu sayının okunuşu hangisidir?',
     [(oku(n).capitalize() if oku(n)[0] != 'i' else 'İ' + oku(n)[1:], oku(n)) for n in (32450608, izlenme, 3204568, 32045068)],
     oku(izlenme), '32 | 045 | 608 → otuz iki milyon kırk beş bin altı yüz sekiz', senaryo=True, sirali=False)

# ===== 2 yazma =====
parca = {'milyar': 4, 'milyon': 70, 'bin': 900, 'bir': 5}
s2n = parca['milyar'] * 10 ** 9 + parca['milyon'] * 10 ** 6 + parca['bin'] * 1000 + parca['bir']
ekle('Bir kartta aşağıdaki sayı sözle yazılmıştır.', f'<div class="ifade">{oku(s2n)}</div>', 'Bu sayının rakamlarla yazılışı hangisidir?',
     [S(470900005), S(4007900005), S(4070000905), S(4070900005)], s2n, f'4 | 070 | 900 | 005 = {N(s2n)}')

# ===== 3 bölük =====
s3n = 507340218006
s3 = svg(300, 146, dik(6, 4, 288, 112, DOLGU, KK, 3, 12), dik(18, 16, 264, 88, '#fff', KK, 1.5, 6), yazi(150, 70, N(s3n), 26),
         cok([(132, 116), (168, 116), (178, 135), (122, 135)], DOLGU, KK, 2), dik(92, 135, 116, 8, KK, KK, 1, 4))
ekle('Ekranda on iki basamaklı bir sayı görünüyor.', s3, 'Bu sayının milyonlar bölüğünde hangi rakamlar vardır?',
     [('006', 6), ('218', 218), ('340', 340), ('507', 507)], s3n // 10 ** 6 % 1000,
     '507 | 340 | 218 | 006: sağdan üçüncü bölük milyonlardır.')

# ===== 4 araba sayacı =====
km = 184729
g = ['<path d="M20 150C20 40 80 8 160 8S300 40 300 150z" fill="#d4eef2" stroke="#00525F" stroke-width="2.4"/>']
g += [cz(160 - 112 * math.cos(t / 8 * math.pi), 128 - 100 * math.sin(t / 8 * math.pi),
         160 - 98 * math.cos(t / 8 * math.pi), 128 - 87 * math.sin(t / 8 * math.pi), KK, 2.5) for t in range(1, 8)]
g += [cz(160, 96, 100, 62, '#a86400', 4), daire(160, 96, 7, KK)]
for i, h in enumerate(str(km)):
    g.append(dik(70 + i * 30, 108, 27, 34, '#fff', KK, 1.5, 4) + yazi(83.5 + i * 30, 133, h, 22))
g.append(yazi(276, 133, 'km', 14))
ekle('Bir arabanın göstergesinde gidilen toplam yol aşağıdaki gibidir.', svg(320, 154, *g), 'Araba 10 000 km daha yol giderse göstergede hangi sayı görünür?',
     [S(184739), S(184829), S(185729), S(194729)], km + 10000, 'On binler basamağı 1 artar: 8 yerine 9 gelir, 194 729.')

# ===== 5 iki kart yer değiştirir =====
s5n = '46395'
g = []
for i, h in enumerate(s5n):
    boyali = i in (1, 3)
    g.append(dik(20 + i * 56 + (16 if i >= 2 else 0), 6, 50, 60, AA if boyali else '#fff', A if boyali else KK, 2, 9)
             + yazi(45 + i * 56 + (16 if i >= 2 else 0), 47, h, 30, A if boyali else KK))
s5y = s5n[0] + s5n[3] + s5n[2] + s5n[1] + s5n[4]
ekle('Aşağıdaki sayıda boyalı iki kartın yerleri değiştiriliyor.', svg(320, 72, *g), 'Yeni sayı, ilk sayıdan kaç fazla olur?',
     [S(3), S(30), S(2970), S(3030)], int(s5y) - int(s5n), f'{N(int(s5y))} − {N(int(s5n))} = 2 970')

# ===== 6 oyun jetonları (senaryo) =====
renk6 = {1000000: (DOLGU, K), 10000: (AA, A), 100: ('#fff', KK)}
M_, O_, Y_ = 1000000, 10000, 100
kart6 = [O_, Y_, M_, Y_, O_, Y_, O_, Y_, M_, O_, M_, Y_, O_, Y_, Y_]
g = []
for i, v in enumerate(kart6):
    x, y = 4 + (i % 3) * 108, 4 + (i // 3) * 36
    d, r = renk6[v]
    g.append(dik(x, y, 96, 29, d, r, 2, 8) + yazi(x + 48, y + 20, N(v), 13, r))
ekle('Bir oyunda kartların üzerindeki sayılar puanı gösterir. Ece’nin topladığı kartlar aşağıdadır.', svg(320, 182, *g),
     'Ece toplam kaç puan toplamıştır?', [S(350700), S(3005700), S(3050700), S(3500700)],
     sum(kart6), f'{kart6.count(M_)} milyonluk, {kart6.count(O_)} on binlik, {kart6.count(Y_)} yüzlük: 3 000 000 + 50 000 + 700 = 3 050 700', senaryo=True)

# ===== 7 çözümlemede eksik =====
s7n, bilinen = 6080450, [6000000, 400, 50]
ekle('Aşağıdaki çözümlemede bir sayının yerine ▢ konmuştur.',
     f'<div class="ifade">{N(s7n)} =<br>{N(bilinen[0])} + ▢ + {bilinen[1]} + {bilinen[2]}</div>', '▢ yerine hangi sayı gelmelidir?',
     [S(8000), S(80000), S(800000), S(8000000)], s7n - sum(bilinen), '8, on binler basamağındadır: ▢ = 80 000.')

# ===== 8 şerit model =====
ek, tum = 15, 87
g = [dik(12 + i * 74, 38, 74, 46, DOLGU, KK, 2) + yazi(49 + i * 74, 68, '?', 22) for i in range(3)]
g += [dik(234, 38, 58, 46, AA, A, 2), yazi(263, 68, str(ek), 20, A),
      f'<path d="M12 34v-8H292v8" fill="none" stroke="{KK}" stroke-width="2"/>', yazi(152, 19, str(tum), 18)]
ekle('Şeritte soru işaretli üç parça birbirine eşittir.', svg(320, 90, *g), 'Buna göre <b>?</b> yerine hangi sayı gelmelidir?',
     [S(24), S(29), S(34), S(72)], (tum - ek) // 3, f'{tum} − {ek} = 72, 72 ÷ 3 = 24')
assert (tum - ek) % 3 == 0

# ===== 9 toplamada silinen rakam =====
x1, x2 = 36487, 28175
top = x1 + x2
g = []


def sat(y, yazilar, renk=KK):
    return ''.join(f'<text x="{230 - i * 30}" y="{y}" text-anchor="middle" font-family="DejaVu Sans" font-size="26" font-weight="700" fill="{renk}">{h}</text>'
                   for i, h in enumerate(reversed(yazilar)) if h != ' ')


g = [sat(30, str(x1)[:3] + ' ' + str(x1)[4:]), dik(230 - 30 - 13, 7, 26, 29, AA, A, 2, 4), sat(68, str(x2)),
     yazi(68, 68, '+', 26), cz(56, 82, 248, 82, KK, 2.5), sat(114, str(top))]
ekle('Aşağıdaki toplama işleminde bir rakam silinmiş, yerine kutu çizilmiştir.', svg(320, 122, *g), 'Kutuya hangi rakam yazılmalıdır?',
     [S(5), S(6), S(7), S(8)], (top - x2) // 10 % 10, f'{N(top)} − {N(x2)} = {N(x1)}; silinen rakam 8.')

# ===== 10 dağ tırmanışı (senaryo) =====
zirve, basla, cikti = 5137, 2200, 1450


def Y(m):
    return 184 - (m - basla) * 160 / (zirve - basla)


g = [cok([(76, 188), (136, Y(zirve)), (150, Y(zirve) + 12), (164, Y(zirve)), (214, 188)], DOLGU, KK, 2.4),
     cok([(122, 50), (136, Y(zirve)), (150, Y(zirve) + 12), (164, Y(zirve)), (175, 50), (162, 44), (148, 54), (135, 43)], '#fff', KK, 1.6)]
for m, ad in ((zirve, 'zirve: ' + N(zirve) + ' m'), (basla + cikti, 'kamp: ?'), (basla, 'başlangıç: ' + N(basla) + ' m')):
    g.append(cz(72, Y(m), 214, Y(m), SOLUK, 1.3, True) + daire(150 if m != zirve else 164, Y(m), 4.5, A, A))
g += [yazi(222, Y(zirve) + 5, 'zirve', 13, KK, 'start'), yazi(222, Y(zirve) + 22, N(zirve) + ' m', 14, KK, 'start'),
      yazi(222, Y(basla + cikti) + 5, 'kamp', 13, KK, 'start'),
      yazi(222, Y(basla) - 14, 'başlangıç', 13, KK, 'start'), yazi(222, Y(basla) + 3, N(basla) + ' m', 14, KK, 'start'),
      ok(72, Y(basla), 72, Y(basla + cikti), A), yazi(8, (Y(basla) + Y(basla + cikti)) / 2 - 4, N(cikti) + ' m', 13, A, 'start'),
      yazi(8, (Y(basla) + Y(basla + cikti)) / 2 + 13, 'çıktılar', 13, A, 'start')]
ekle(f'Dağcılar {N(basla)} metreden tırmanmaya başladı ve {N(cikti)} metre yükselip kamp kurdu.', svg(320, 194, *g),
     'Zirveye ulaşmak için kaç metre daha yükselmeliler?', [S(1487), S(2937), S(3650), S(3687)],
     zirve - (basla + cikti), f'{N(basla)} + {N(cikti)} = 3 650; {N(zirve)} − 3 650 = 1 487', senaryo=True)

# ===== 11 sayı makinesi (geriye doğru) =====
cik, eksi, arti = 9300, 2750, 1400
g = []
for i, m in enumerate(('?', '− ' + N(eksi), '+ ' + N(arti), N(cik))):
    x = 2 + i * 82
    makine = i in (1, 2)
    g.append(dik(x, 24, 70, 48, AA if makine else '#fff', A if makine else KK, 2, 8 if makine else 24) + yazi(x + 35, 54, m, 14 if i else 22, KK))
    if i < 3:
        g.append(ok(x + 71, 48, x + 81, 48, KK))
g += [yazi(37, 16, 'giren', 13, SOLUK), yazi(160, 16, 'makine', 13, SOLUK), yazi(283, 16, 'çıkan', 13, SOLUK)]
ekle('Bir sayı makinesi, giren sayıya sırayla aşağıdaki iki işlemi yapıyor.', svg(320, 76, *g), 'Makineye giren sayı kaçtır?',
     [S(7950), S(10650), S(12250), S(13450)], cik - arti + eksi,
     f'Sondan başa: {N(cik)} − {N(arti)} = 7 900; 7 900 + {N(eksi)} = 10 650')

# ===== 12 alt alta çarpma =====
c1, c2 = 214, 23


def rak(y, m, kay=0):
    return ''.join(yazi(220 - (i + kay) * 28, y, h, 24) for i, h in enumerate(reversed(m)))


g = [rak(28, str(c1)), rak(60, str(c2)), yazi(100, 60, '×', 24), cz(96, 72, 236, 72, KK, 2.5),
     rak(100, str(c1 * (c2 % 10))), dik(123, 110, 82, 30, AA, A, 2, 5), yazi(164, 132, '?', 20, A), yazi(100, 116, '+', 24),
     cz(96, 150, 236, 150, KK, 2.5), rak(178, str(c1 * c2))]
ekle(f'Aşağıdaki çarpma işleminde {c2} sayısının 2 rakamıyla bulunan satır kapatılmıştır.', svg(320, 186, *g),
     'Kapalı satırın gösterdiği gerçek değer kaçtır?', [S(428), S(642), S(4280), S(4922)], c1 * (c2 // 10 * 10),
     f'2 rakamı 20 demektir: {c1} × 20 = 4 280')

# ===== 13 iki depo (senaryo) =====
depo = {'K': (36, 125), 'L': (48, 90)}
g = []
for j, (ad, (koli, adet)) in enumerate(depo.items()):
    x = 6 + j * 160
    g.append(cok([(x, 40), (x + 74, 4), (x + 148, 40)], AA, A, 2) + dik(x + 8, 40, 132, 90, '#fff', KK, 2))
    for i in range(4):
        g.append(dik(x + 18 + i * 29, 100, 25, 24, '#e8c48a', '#8a5a1a', 1.2, 2) + dik(x + 27 + i * 29, 100, 7, 24, '#f4ddb0', '#8a5a1a', .8))
    g.append(yazi(x + 74, 33, ad + ' deposu', 13) + yazi(x + 74, 64, f'{koli} koli', 16) + yazi(x + 74, 86, f'her kolide {adet}', 13))
ekle('İki depodaki kolilerde ampul vardır. Koli sayıları ve her kolideki ampul sayısı depoların üzerinde yazılıdır.', svg(320, 134, *g),
     'K deposunda L deposundan kaç ampul fazla vardır?', [S(180), S(420), S(1080), S(8820)],
     math.prod(depo['K']) - math.prod(depo['L']), '36 × 125 = 4 500, 48 × 90 = 4 320; fark 180', senaryo=True)

# ===== 14 kalp atışı (senaryo) =====
atis, saat = 85, 2
g = [f'<path d="M70 126C20 92 12 62 24 42C38 20 62 24 70 44C78 24 102 20 116 42C128 62 120 92 70 126z" fill="{AA}" stroke="{A}" stroke-width="2.4"/>',
     f'<path d="M26 74h28l8-20l12 40l10-20h30" fill="none" stroke="{KK}" stroke-width="3"/>',
     yazi(70, 150, f'1 dakikada {atis} atış', 13), daire(236, 66, 52, '#fff', KK, 3)]
g += [cz(236 + 43 * math.sin(t / 12 * 2 * math.pi), 66 - 43 * math.cos(t / 12 * 2 * math.pi),
         236 + 49 * math.sin(t / 12 * 2 * math.pi), 66 - 49 * math.cos(t / 12 * 2 * math.pi), KK, 2) for t in range(12)]
g += [cz(236, 66, 236, 30, KK, 3), cz(236, 66, 258.5, 53, KK, 4), daire(236, 66, 4, KK), yazi(236, 150, f'süre: {saat} saat', 13)]
ekle(f'Dinlenen bir çocuğun kalbi dakikada {atis} kez atıyor.', svg(320, 156, *g),
     f'Kalbi {saat} saatte kaç kez atar?', [S(170), S(5100), S(10200), S(17000)], atis * saat * 60,
     f'{saat} saat = 120 dakika; 85 × 120 = 10 200', senaryo=True)

# ===== 15 bisiklet taksiti =====
fiyat, ay = 4320, 12
g = [daire(70, 92, 38, 'none', KK, 6), daire(200, 92, 38, 'none', KK, 6),
     f'<path d="M70 92L112 42H176L200 92M112 42L134 92H70M134 92L176 42L168 24H186M112 42L106 28H94H122" fill="none" stroke="{K}" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"/>',
     daire(134, 92, 9, KK), cok([(226, 24), (242, 6), (319, 6), (319, 42), (242, 42)], AA, A, 2), daire(238, 24, 3, '#fff', A),
     yazi(281, 29, N(fiyat) + ' ₺', 14, A)]
ekle(f'Fiyatı {N(fiyat)} lira olan bisikletin parası {ay} eşit taksitle ödenecektir.', svg(320, 136, *g), 'Bir taksit kaç liradır?',
     [S(36), S(360), S(3600), S(4308)], fiyat // ay, f'{N(fiyat)} ÷ {ay} = 360')
assert fiyat % ay == 0

# ===== 16 yük asansörü (senaryo) =====
sinir, koli, toplam = 320, 25, 40
g = [dik(30, 4, 170, 164, ACIK, KK, 3, 4), cz(115, 4, 115, 34, KK, 2, True), dik(38, 40, 154, 120, '#fff', KK, 2)]
for i, (x, y) in enumerate(((50, 114), (98, 114), (146, 114), (74, 68), (122, 68))):
    g.append(dik(x, y, 44, 44, '#e8c48a', '#8a5a1a', 1.8, 3) + yazi(x + 22, y + 27, f'{koli} kg', 12, KOYU))
g += [dik(216, 44, 100, 62, AA, A, 2, 8), yazi(266, 68, 'en çok', 14, A), yazi(266, 92, f'{sinir} kg', 18, A),
      yazi(266, 138, f'{toplam} koli', 15)]
ekle(f'Her biri {koli} kilogram olan {toplam} koli, en çok {sinir} kilogram taşıyan yük asansörüyle yukarı çıkarılacaktır. Koliler bölünmez.',
     svg(320, 172, *g), 'Asansör en az kaç sefer yapmalıdır?', [S(3), S(4), S(12), S(13)],
     -(-toplam // (sinir // koli)),
     '320 ÷ 25 → bir seferde en çok 12 koli; 40 ÷ 12 → 3 sefer 36 koli eder, kalan 4 koli için 1 sefer daha: 4.', senaryo=True)

# ===== 17 kurdele =====
boy, par = 500, 35
g = [dik(10, 40, 300, 30, DOLGU, KK, 2)]
for i in range(1, 4):
    g.append(cz(10 + i * 48, 30, 10 + i * 48, 80, A, 2, True))
for i in range(3):
    g.append(yazi(34 + i * 48, 60, f'{par} cm', 11))
g += [yazi(232, 62, '· · ·', 20), olcu(10, 92, 310, 92), yazi(160, 112, f'{boy} cm', 16), yazi(58, 24, '✂', 18, A)]
ekle(f'{boy} cm uzunluğundaki kurdeleden {par} cm’lik parçalar kesiliyor. Kesilebildiği kadar parça kesiliyor.', svg(320, 118, *g),
     'Bir parça daha kesilebilmesi için kurdele en az kaç cm daha uzun olmalıydı?',
     [S(10), S(14), S(15), S(25)], par - boy % par, '500 = 35 × 14 + 10; 35 − 10 = 25 cm')

# ===== 18 bölme işleminde bölünen =====
bolen, bolum, kalan = 18, 24, 7
assert kalan < bolen
g = [dik(64, 8, 56, 36, AA, A, 2, 6), yazi(92, 35, '?', 24, A), cz(152, 4, 152, 112, KK, 3), yazi(190, 34, str(bolen), 24),
     cz(152, 46, 240, 46, KK, 3), yazi(190, 76, str(bolum), 24), yazi(92, 76, '· · ·', 20), cz(56, 88, 130, 88, KK, 2),
     yazi(92, 112, f'0{kalan}', 24), yazi(36, 112, 'kalan', 13, SOLUK), yazi(262, 34, 'bölen', 13, SOLUK), yazi(262, 76, 'bölüm', 13, SOLUK)]
ekle('Aşağıdaki bölme işleminde bölünen sayı kapatılmıştır.', svg(300, 120, *g), 'Kapatılan sayı kaçtır?',
     [S(49), S(425), S(432), S(439)], bolen * bolum + kalan, '18 × 24 + 7 = 439')

# ===== 19 tahmin kartları =====
kartlar = {'K': (39, 52), 'L': (82, 11), 'M': (19, 52), 'N': (61, 49)}
yuv = {h: round(a, -1) * round(b, -1) for h, (a, b) in kartlar.items()}
g = []
for i, (h, (a, b)) in enumerate(kartlar.items()):
    x, y = 14 + (i % 2) * 152, 4 + (i // 2) * 68
    g.append(dik(x, y, 140, 60, '#fff', KK, 2, 10) + yazi(x + 70, y + 20, h + ' kartı', 13, SOLUK) + yazi(x + 70, y + 47, f'{a} × {b}', 20))
yakin_ = [h for h in kartlar if abs(math.prod(kartlar[h]) - 2000) == min(abs(math.prod(v) - 2000) for v in kartlar.values())]
assert len(yakin_) == 1 and yuv[yakin_[0]] == 2000
ekle('Dört kartta birer çarpma işlemi yazılıdır. Sayıları en yakın onluğa yuvarlayarak tahmin yap.', svg(320, 136, *g),
     'Hangi kartın sonucu 2 000’e en yakındır?', [(h, h) for h in 'KLMN'], yakin_[0],
     'K: 40 × 50 = 2 000. Diğerleri yaklaşık L: 800, M: 1 000, N: 3 000.', sirali=False)

# ===== 20 elma bahçesi (senaryo) =====
agac, kg, kasa, para = 18, 45, 15, 240
g = []
for i in range(3):
    x = 34 + i * 58
    g.append(dik(x - 6, 74, 12, 46, '#b98a4a', '#8a5a1a', 1) + daire(x, 52, 30, DOLGU, KK, 2))
    g += [daire(x + dx, 52 + dy, 6, '#e0a63a', A, 1) for dx, dy in ((-12, -8), (10, -12), (0, 8), (14, 10), (-16, 12))]
g += [yazi(92, 138, f'{agac} ağaç', 13), yazi(92, 156, f'her birinde {kg} kg', 13),
      dik(204, 66, 104, 54, '#e8c48a', '#8a5a1a', 2, 4), cz(204, 84, 308, 84, '#8a5a1a', 2), cz(204, 102, 308, 102, '#8a5a1a', 2),
      yazi(256, 58, f'1 kasa: {kasa} kg', 13), yazi(256, 138, 'kasası', 13, A), yazi(256, 156, f'{para} lira', 13, A)]
ekle(f'Bir bahçedeki {agac} ağacın her birinden {kg} kg elma toplanıyor. Elmaların tamamı {kasa} kg’lık kasalara konuyor.', svg(320, 162, *g),
     f'Her kasa {para} liraya satılırsa toplam kaç lira kazanılır?', [S(12960), S(14400), S(19440), S(194400)],
     agac * kg // kasa * para, '18 × 45 = 810 kg; 810 ÷ 15 = 54 kasa; 54 × 240 = 12 960 lira', senaryo=True)
assert agac * kg % kasa == 0

# ---------- denetim ----------
assert len(SORU) == 20
senaryolu = [i for i, z in enumerate(SORU, 1) if z['senaryo']]
assert 6 <= len(senaryolu) <= 7, senaryolu
anahtar = ''.join(z['harf'] for z in SORU)
assert Counter(anahtar) == Counter(A=5, B=5, C=5, D=5), Counter(anahtar)
assert not any(anahtar[i] == anahtar[i + 1] == anahtar[i + 2] for i in range(18)), anahtar


# ---------- sayfa ----------
def soru(n, z):
    k = 1 if n == 1 else 2 if n in (2, 4, 6, 7, 20) else 4
    return (f'<div class="soru"><span class="no">{n}</span><p>{z["metin"]}</p>{buyut(z["sekil"])}<p>{z["sor"]}</p>'
            f'<div class="siklar{" uzun" if k == 1 else ""}" style="grid-template-columns:repeat({k},1fr)">'
            + ''.join(f'<div class="sik"><b>{h})</b> {o}</div>' for h, o in zip('ABCD', z['sik'])) + '</div></div>')


# sayfa sayfa iki sütun; her sütundaki sorular sütun boyunu eşit paylaşır (altta işlem yeri kalır)
SUTUN = [[(1, 2), (3, 4)], [(5, 6, 7), (8, 9, 10)], [(11, 12, 13), (14, 15, 16)], [(17, 18), (19, 20)]]
assert [n for sf in SUTUN for st in sf for n in st] == list(range(1, 21))


def buyut(h, kat=1.14):
    """şekli sütun genişliğini aşmadan büyütür."""
    def f(m):
        w, y = float(m[1]), float(m[2])
        k = min(kat, 322 / w)
        return f'width="{w * k:.0f}" height="{y * k:.0f}">'
    return re.sub(r'width="([\d.]+)" height="([\d.]+)">', f, h, count=1) if '<svg' in h else h


def sayfa(i, sf):
    return (f'<div class="sorular s{i}">' + ''.join(
        '<div class="sutun">' + ''.join(soru(n, SORU[n - 1]) for n in st) + '</div>' for st in sf) + '</div>')


sorular = ''.join(sayfa(i, sf) for i, sf in enumerate(SUTUN))
tablo = ('<table class="anahtar">' + ''.join(
    '<tr>' + ''.join(f'<th>{i + j + 1}</th>' for j in range(10)) + '</tr><tr>'
    + ''.join(f'<td>{SORU[i + j]["harf"]}</td>' for j in range(10)) + '</tr>' for i in (0, 10)) + '</table>')
cozumler = ''.join(f'<div class="cozum"><b>{i}.</b> {z["cozum"]}</div>' for i, z in enumerate(SORU, 1))

CSS = TEMALAR['lgs'] + '''
.serit{background:var(--mz1);border-left-color:var(--mavi)}
.sorular{column-count:auto;display:grid;grid-template-columns:1fr 1fr;column-gap:34px;font-size:14.2px;line-height:1.45;height:972px;break-before:page}
.sorular.s0{height:720px;break-before:auto}
.sutun{display:flex;flex-direction:column;min-width:0}.sutun+.sutun{border-left:1px solid #c4e3e8;padding-left:17px;margin-left:-17px}
.soru{margin:0;flex:1 0 auto;padding-bottom:8px}.soru p{margin:0 0 6px}
.soru svg{display:block;margin:6px auto 9px}
.siklar{margin-top:8px;gap:8px 6px;font-size:15px}
.sik{white-space:nowrap}.uzun{font-size:13.4px}
.s3 .soru{display:flex;flex-direction:column;padding-bottom:14px}.s3 .soru svg{flex:none;margin-left:auto;margin-right:auto}.s3 .no{align-self:flex-start}
.s3 .soru::after{content:"İşlem alanın";flex:1;min-height:40px;margin-top:10px;border:1px dashed #9fc9d1;border-radius:10px;padding:3px 9px;font-size:12px;color:#5f7378;background:radial-gradient(#b4d3d9 1px,transparent 1.2px) 0 0/18px 18px}
.us{white-space:nowrap}
sup{font-size:.74em}
.ifade{text-align:center;font-size:19px;font-weight:700;color:var(--lacivert);background:var(--mz1);border:1px solid var(--kenar);border-radius:9px;padding:13px 6px;margin:6px 0 9px}
.anahtar{width:calc(100% - 2px)!important}.anahtar th,.anahtar td{border-color:#8fc6cf}
.cozumler{font-size:12.8px;line-height:19px}.cozum{margin-bottom:9px}
body>.serit,body>.bolum,.baslik-kutusu{margin-right:2px}
'''
H = ('<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8">'
     '<meta name="ust-yazi" content="5. Sınıf Matematik • Doğal Sayılar"><meta name="tema" content="lgs">'
     f'<meta name="qr" content="https://pdf.mustafaktoriyel.com/k/{PID}/">'
     f'<link rel="stylesheet" href="../sablon.css"><title>Doğal Sayılar – Yeni Nesil Test</title><style>{CSS}</style></head><body>'
     '<div class="baslik-kutusu"><img class="logo-tam" src="../logo-tam.png" alt="mustafaktoriyel"><div><h1>5. Sınıf Matematik<br>'
     'Doğal Sayılar – Yeni Nesil Test</h1><div class="alt">Büyük sayılar&nbsp;• Basamak değeri&nbsp;• Dört işlem&nbsp;• Tahmin</div></div></div>'
     '<div class="bilgi"><span class="a">Adı Soyadı:</span><span class="b">Sınıf:</span><span class="c">No:</span><span class="d">Süre: 40 dk</span></div>'
     '<div class="serit">Bu test <b>20 sorudan</b> oluşmaktadır. Her sorunun yalnızca bir doğru cevabı vardır. '
     'Önce <b>Doğal Sayılar Konu Özetini</b> gözden geçirmen önerilir.</div>'
     f'<div class="bolum">DOĞAL SAYILAR VE İŞLEMLER <span class="t">(Sorular 1–20)</span></div>{sorular}'
     f'<div style="break-before:page"></div><div class="bolum">CEVAP ANAHTARI</div>{tablo}'
     f'<div class="bolum">KISA ÇÖZÜMLER</div><div class="cozumler">{cozumler}</div></body></html>')
with open(os.path.join(D, 'test.html'), 'w', encoding='utf-8') as f:
    f.write(H)
print(anahtar, 'senaryolu:', senaryolu)
