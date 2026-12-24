"""8. Sınıf (LGS) Üslü İfadeler yeni nesil test (20 soru, 4 şık). Kullanım: python3 uret.py  ->  test.html
Her cevap kesirli (tam) aritmetikle yeniden hesaplanır; dört şıktan yalnız birinin doğru olduğu assert ile denetlenir."""
import os, sys
from collections import Counter
from fractions import Fraction as Q
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.dont_write_bytecode = True
from ayt_ozet import TEMALAR, kesir

PID = 'lgs-uslu-ifadeler-yeni-nesil-test'
K, KK, DOLGU, ACIK, KOYU = '#007A91', '#00525F', '#d4eef2', '#ecf9fb', '#222'


def p(a, n):
    return f'<span class="us">{a}<sup>{str(n).replace("-", "−")}</sup></span>'


def bil(a, n):
    return f'<span class="us">{a} · {p(10, n)}</span>'


def v(a, n):
    """a·10ⁿ değerinin tam (kesirli) karşılığı; a: '7,5' gibi."""
    return Q(str(a).replace(',', '.')) * Q(10) ** n


# ---------- SVG ----------
def svg(w, h, *g):
    assert w <= 322
    return f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}">{"".join(g)}</svg>'


def yazi(x, y, m, boy=15, renk=KK, hiza='middle'):
    return (f'<text x="{x:g}" y="{y:g}" text-anchor="{hiza}" font-family="DejaVu Sans" font-size="{boy}" '
            f'font-weight="700" fill="{renk}">{m}</text>')


def us(a, n, boy):
    n = str(n).replace('-', '−')
    return f'{a}<tspan dy="{-boy * .42:g}" font-size="{boy * .72:g}">{n}</tspan><tspan dy="{boy * .42:g}">&#8203;</tspan>'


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


# ===== 1 işaret: kartlar =====
def kart(x, y, ic):
    return dik(x, y, 92, 54, '#fff', KK, 1.8, 9) + yazi(x + 46, y + 35, ic, 20)


kartlar = [('(−7)' + us('', 2, 20), Q((-7) ** 2)), ('−8' + us('', 2, 20), Q(-(8 ** 2))), (us('(−2)', 5, 20), Q((-2) ** 5)),
           (us('(−1)', 8, 20), Q((-1) ** 8)), ('−(−4)' + us('', 3, 20), Q(-((-4) ** 3)))]
s1 = svg(312, 128, *[kart(8 + i * 102, 6, m) for i, (m, _) in enumerate(kartlar[:3])],
         *[kart(59 + i * 102, 68, m) for i, (m, _) in enumerate(kartlar[3:])])
ekle('Aşağıdaki kartlarda beş ifade yazılıdır.', s1, 'Kaç kartın değeri negatiftir?',
     [('1', 1), ('2', 2), ('3', 3), ('4', 4)], sum(1 for _, d in kartlar if d < 0),
     f'Yalnız −{p(8, 2)} ve {p("(−2)", 5)} negatiftir: 2 kart.')

# ===== 2 negatif üs =====
ekle(f'{p("(−4)", -3)} ifadesi veriliyor.', '', 'Bu ifadenin değeri kaçtır?',
     [('−64', Q(-64)), ('−' + kesir(1, 12), Q(-1, 12)), ('−' + kesir(1, 64), Q(-1, 64)), (kesir(1, 64), Q(1, 64))],
     Q(-4) ** -3, f'{p("(−4)", -3)} = 1 : {p("(−4)", 3)} = −1/64')

# ===== 3 dikdörtgenin alanı =====
s3 = svg(320, 84, dik(10, 10, 234, 26), olcu(10, 52, 244, 52), yazi(127, 76, us(3, 4, 17) + ' cm', 17),
         olcu(256, 10, 256, 36), yazi(265, 30, us(3, 2, 17) + ' cm', 17, KK, 'start'))
ekle('Şekilde bir dikdörtgen verilmiştir.', s3, 'Dikdörtgenin alanı kaç santimetrekaredir?',
     [(p(3, 2), Q(3 ** 2)), (p(3, 6), Q(3 ** 6)), (p(3, 8), Q(3 ** 8)), (p(9, 6), Q(9 ** 6))],
     Q(3 ** 4 * 3 ** 2), f'{p(3, 4)} · {p(3, 2)} = {p(3, "4+2")} = {p(3, 6)}')

# ===== 4 çözümlemede kullanılmayan kuvvet =====
rakam = dict(zip((3, 2, 1, 0, -1, -2, -3), (3, 0, 4, 0, 2, 0, 9)))
assert sum(r * Q(10) ** n for n, r in rakam.items()) == Q('3040.209')
ekle('Aşağıdaki sayı, 10’un tam sayı kuvvetleri kullanılarak çözümlenecektir. Rakamı 0 olan basamaklar yazılmayacaktır.',
     '<div class="ifade">3040,209</div>', 'Bu çözümlemede aşağıdakilerden hangisi <u>kullanılmaz</u>?',
     [(p(10, n), rakam[n] == 0) for n in (-3, -2, 1, 3)], True,
     f'Yüzde birler basamağı 0’dır, {p(10, -2)} yazılmaz.', sirali=False)


# ===== 5 koli (senaryo) =====
def koli(x, y):
    g = [cok([(x, y + 26), (x + 30, y), (x + 190, y), (x + 160, y + 26)], ACIK),
         cok([(x + 160, y + 26), (x + 190, y), (x + 190, y + 74), (x + 160, y + 100)], '#b9dfe6'),
         dik(x, y + 26, 160, 74)]
    return ''.join(g) + yazi(x + 80, y + 72, us(3, 2, 17) + ' paket', 17) + yazi(x + 80, y + 93, '(1 koli)', 12)


s5 = svg(320, 126, koli(6, 14),
         dik(222, 52, 90, 62, '#fff', KK, 1.8, 8), yazi(267, 80, us(3, 3, 16), 16), yazi(267, 102, 'silgi', 14),
         yazi(267, 42, '1 paket', 12))
ekle(f'Bir depoda {p(3, 4)} tane koli vardır. Her kolide {p(3, 2)} paket, her pakette {p(3, 3)} silgi bulunur.', s5,
     'Depoda toplam kaç silgi vardır?',
     [(p(3, 9), Q(3 ** 9)), (p(9, 9), Q(9 ** 9)), (p(3, 24), Q(3 ** 24)), (p(27, 9), Q(27 ** 9))],
     Q(3 ** 4 * 3 ** 2 * 3 ** 3), f'{p(3, 4)} · {p(3, 2)} · {p(3, 3)} = {p(3, 9)}', senaryo=True)

# ===== 6 aynı üs, bölme =====
ekle('Aşağıdaki bölme işlemi veriliyor.', f'<div class="ifade">{p(12, 7)} : {p(4, 7)}</div>', 'İşlemin sonucu kaçtır?',
     [('1', Q(1)), ('3', Q(3)), (p(3, 7), Q(3 ** 7)), (p(8, 7), Q(8 ** 7))], Q(12 ** 7, 4 ** 7),
     f'{p("(12:4)", 7)} = {p(3, 7)}')

# ===== 7 küp =====
x, y, a, d = 60, 52, 110, 42
s7 = svg(270, 196, cok([(x, y), (x + d, y - d), (x + a + d, y - d), (x + a, y)], ACIK),
         cok([(x + a, y), (x + a + d, y - d), (x + a + d, y + a - d), (x + a, y + a)], '#b9dfe6'),
         dik(x, y, a, a), olcu(x, y + a + 14, x + a, y + a + 14), yazi(x + a / 2, y + a + 33, us(5, 4, 17) + ' cm', 17))
ekle('Şekilde bir küp verilmiştir.', s7, 'Küpün hacmi kaç santimetreküptür?',
     [(p(15, 4), Q(15 ** 4)), (p(5, 7), Q(5 ** 7)), (p(5, 12), Q(5 ** 12)), (p(5, 64), Q(5 ** 64))],
     Q((5 ** 4) ** 3), f'{p("(" + p(5, 4) + ")", 3)} = {p(5, 12)}')

# ===== 8 kâğıt destesi (senaryo) =====
g = [cok([(50, 40), (100, 10), (250, 10), (200, 40)], '#fff')]
g.append(cok([(200, 40), (250, 10), (250, 62), (200, 92)], '#b9dfe6'))
g.append(dik(50, 40, 150, 52, '#fff'))
g += [cz(50, 40 + i * 6.5, 200, 40 + i * 6.5, '#7fb3bd', 1) + cz(200, 40 + i * 6.5, 250, 10 + i * 6.5, '#7fb3bd', 1) for i in range(1, 8)]
g.append(olcu(36, 40, 36, 92) + yazi(24, 72, '?', 20))
g.append(yazi(150, 116, us('5 · 10', 2, 16) + ' yaprak', 16))
s8 = svg(280, 124, *g)
ekle(f'Bir yaprağının kalınlığı {p(10, -4)} m olan kâğıtlardan {bil(5, 2)} tanesi üst üste konuyor.', s8,
     'Destenin yüksekliği kaç santimetredir?',
     [('0,005', v('0,005', 0)), ('0,05', v('0,05', 0)), ('0,5', v('0,5', 0)), ('5', Q(5))],
     v(5, 2) * v(1, -4) * 100, f'{bil(5, 2)} · {p(10, -4)} = {bil(5, -2)} m = 0,05 m = 5 cm', senaryo=True)

# ===== 9 eşit olmayan yazım =====
hedef = v('7,3', -4)
ss = [('0,073', -5), ('0,73', -3), ('73', -5), ('730', -6)]
ekle(f'{bil("7,3", -4)} sayısı farklı biçimlerde yazılmak isteniyor.', '', 'Aşağıdakilerden hangisi bu sayıya eşit <u>değildir</u>?',
     [(bil(a, n), v(a, n) != hedef) for a, n in ss], True,
     f'{bil("0,073", -5)} = {bil("7,3", -7)} olur; diğer üçü {bil("7,3", -4)} sayısına eşittir.', sirali=False)

# ===== 10 negatif üs + çarpma =====
ekle('Aşağıdaki çarpma işlemi veriliyor.',
     f'<div class="ifade">{p("(" + kesir(1, 4) + ")", -3)} · {p(4, -5)}</div>', 'İşlemin sonucu kaçtır?',
     [(kesir(1, 16), Q(1, 16)), (kesir(1, 4), Q(1, 4)), ('4', Q(4)), ('16', Q(16))],
     Q(1, 4) ** -3 * Q(4) ** -5, f'{p(4, 3)} · {p(4, -5)} = {p(4, -2)} = 1/16')

# ===== 11 mikroskop (senaryo) =====
s11 = svg(250, 162, daire(125, 56, 52, DOLGU), daire(125, 56, 22, ACIK, '#7fb3bd'),
          olcu(73, 130, 177, 130), cz(73, 56, 73, 125, KOYU, 1, True), cz(177, 56, 177, 125, KOYU, 1, True),
          yazi(125, 153, '0,000 007 5 m', 16))
ekle('Mikroskopta incelenen bir hücrenin çapı şekildeki gibi ölçülmüştür.', s11,
     'Bu uzunluğun metre cinsinden bilimsel gösterimi hangisidir?',
     [(bil('7,5', -7), v('7,5', -7)), (bil('75', -7), v('75', -7)), (bil('7,5', -6), v('7,5', -6)), (bil('7,5', 6), v('7,5', 6))],
     v('0.0000075', 0), f'Virgül 6 basamak sağa: {bil("7,5", -6)} (a sayısı 7,5; 1 ile 10 arasında)', senaryo=True,
     kos=lambda s: '>7,5 ·' in s)

# ===== 12 sıralama =====
KLM = {'K': Q(-1, 2) ** -3, 'L': -(Q(5) ** 0), 'M': Q(4) ** -1}
sira = sorted(KLM, key=KLM.get)
s12 = svg(316, 70, *[dik(6 + i * 104, 6, 96, 58, '#fff', KK, 1.8, 9) + yazi(6 + i * 104 + 48, 24, h, 14)
                     for i, h in enumerate('KLM')],
          yazi(54, 54, us('(−½)', -3, 18), 18), yazi(158, 54, '−' + us(5, 0, 18), 18), yazi(262, 54, us(4, -1, 18), 18))
s12 = s12.replace('(−½)', '(−1/2)')
ekle('K, L ve M kartlarında birer sayı yazılıdır.', s12, 'Bu sayıların küçükten büyüğe sıralanışı hangisidir?',
     [(' &lt; '.join(o), list(o) == sira) for o in ('KLM', 'LKM', 'MLK', 'KML')], True,
     'K = −8, L = −1, M = 1/4 olduğundan K &lt; L &lt; M', sirali=False)


# ===== 13 barajlar (senaryo) =====
def baraj(x, y, ad, a, n):
    return (cok([(x, y), (x + 140, y), (x + 116, y + 62), (x + 24, y + 62)], DOLGU, KK, 2)
            + yazi(x + 70, y + 13, ad + ' barajı', 12) + yazi(x + 70, y + 46, us(a + ' · 10', n, 16), 16))


barajlar = [('K', '47', 7), ('L', '5,4', 8), ('M', '0,39', 9), ('N', '610', 6)]
s13 = svg(312, 148, *[baraj(6 + (i % 2) * 160, 6 + (i // 2) * 74, *b) for i, b in enumerate(barajlar)])
ekle('Dört barajda biriken su miktarı metreküp cinsinden üzerlerinde yazılıdır.', s13,
     'En çok suyu olan barajdaki miktarın bilimsel gösterimi hangisidir?',
     [(bil(a, 8), v(a, 8)) for a in ('3,9', '4,7', '5,4', '6,1')], max(v(a, n) for _, a, n in barajlar),
     f'{bil("4,7", 8)}, {bil("5,4", 8)}, {bil("3,9", 8)}, {bil("6,1", 8)} → en büyüğü {bil("6,1", 8)}', senaryo=True)

# ===== 14 levhadan kare kesme =====
s14 = svg(300, 208, dik(90, 10, 164, 164, ACIK), dik(90, 153.5, 20.5, 20.5),
          olcu(90, 190, 254, 190), yazi(172, 207, us(2, 5, 16) + ' cm', 16),
          olcu(76, 153.5, 76, 174), yazi(66, 170, us(2, 2, 16) + ' cm', 16, KK, 'end'))
ekle('Kare biçimindeki levhanın tamamı, şekilde biri gösterilen eş küçük karelere ayrılacaktır.', s14, 'Kaç küçük kare elde edilir?',
     [(p(2, 3), Q(2 ** 3)), (p(2, 6), Q(2 ** 6)), (p(2, 7), Q(2 ** 7)), (p(2, 14), Q(2 ** 14))],
     Q((2 ** 5) ** 2, (2 ** 2) ** 2), f'Alanlar oranı: {p(2, 10)} : {p(2, 4)} = {p(2, 6)}')

# ===== 15 farklı tabanlar =====
ekle('Aşağıdaki bölme işlemi veriliyor.', f'<div class="ifade">{p(8, 5)} : {p(4, 6)}</div>', 'İşlemin sonucu kaçtır?',
     [(kesir(1, 8), Q(1, 8)), ('2', Q(2)), ('4', Q(4)), ('8', Q(8))], Q(8 ** 5, 4 ** 6),
     f'{p("(" + p(2, 3) + ")", 5)} : {p("(" + p(2, 2) + ")", 6)} = {p(2, 15)} : {p(2, 12)} = {p(2, 3)} = 8')

# ===== 16 pirinç çuvalı (senaryo) =====
s16 = svg(250, 178,
          '<path d="M82 34Q125 50 168 34L160 54Q214 96 206 152Q200 170 125 170Q50 170 44 152Q36 96 90 54Z" '
          f'fill="{DOLGU}" stroke="{KK}" stroke-width="2"/>', cz(88, 55, 162, 55, KK, 4),
          yazi(125, 104, us('8 · 10', 5, 18), 18), yazi(125, 128, 'pirinç tanesi', 14),
          yazi(125, 154, '? kg', 18))
ekle(f'Bir çuvaldaki pirinç tanelerinin her biri yaklaşık {bil(2, -2)} gramdır. Çuvalda {bil(8, 5)} tane pirinç vardır.', s16,
     'Çuvaldaki pirinç yaklaşık kaç kilogramdır?',
     [('1,6', v('1,6', 0)), ('16', Q(16)), ('160', Q(160)), ('1600', Q(1600))], v(8, 5) * v(2, -2) / 1000,
     f'{bil(8, 5)} · {bil(2, -2)} = {bil(16, 3)} g = 16 kg', senaryo=True)

# ===== 17 prizma =====
x, y, w, h, dx, dy = 34, 62, 170, 30, 62, 46
s17 = svg(316, 136, cok([(x, y), (x + dx, y - dy), (x + w + dx, y - dy), (x + w, y)], ACIK),
          cok([(x + w, y), (x + w + dx, y - dy), (x + w + dx, y + h - dy), (x + w, y + h)], '#b9dfe6'),
          dik(x, y, w, h), olcu(x, y + h + 13, x + w, y + h + 13), yazi(x + w / 2, y + h + 34, us(4, 3, 16) + ' cm', 16),
          yazi(x + w + dx / 2 + 8, y + h - dy / 2 + 18, us(8, 2, 16) + ' cm', 16, KK, 'start'),
          olcu(20, y, 20, y + h), yazi(10, y + h / 2 + 7, '?', 20))
ekle(f'Hacmi {p(2, 15)} cm³ olan dikdörtgenler prizmasının iki ayrıt uzunluğu şekilde verilmiştir.', s17,
     'Prizmanın yüksekliği kaç santimetredir?',
     [(p(2, 3), Q(2 ** 3)), (p(2, 9), Q(2 ** 9)), (p(2, 10), Q(2 ** 10)), (p(2, 27), Q(2 ** 27))],
     Q(2 ** 15, 4 ** 3 * 8 ** 2), f'{p(4, 3)} · {p(8, 2)} = {p(2, 6)} · {p(2, 6)} = {p(2, 12)}; {p(2, 15)} : {p(2, 12)} = {p(2, 3)}')

# ===== 18 mesaj zinciri (senaryo) =====
g = [daire(158, 18, 13)]
for i in range(4):
    cx = 41 + i * 78
    g.append(cz(158, 31, cx, 66) + daire(cx, 78, 12))
    for j in range(4):
        ux = cx - 27 + j * 18
        g.append(cz(cx, 90, ux, 124) + daire(ux, 131, 7))
g.append(yazi(12, 23, 'Başlatan', 13, KK, 'start') + yazi(316, 60, '1. adım', 12, KK, 'end')
         + yazi(160, 160, '2. adım … böyle devam ediyor', 12))
s18 = svg(320, 166, *g)
ekle('Bir duyuruyu bir öğrenci 4 kişiye iletiyor. Sonraki her adımda, duyuruyu yeni alan herkes 4 yeni kişiye iletiyor.', s18,
     '6. adımda duyuruyu alan kişi sayısı, 3. adımda alanların kaç katıdır?',
     [('2', Q(2)), ('3', Q(3)), ('16', Q(16)), ('64', Q(64))], Q(4 ** 6, 4 ** 3),
     f'{p(4, 6)} : {p(4, 3)} = {p(4, 3)} = 64', senaryo=True)

# ===== 19 arada kalan sayı =====
s19 = svg(316, 92, cz(8, 44, 308, 44, KOYU, 1.8), cz(66, 33, 66, 55, KOYU, 2), cz(250, 33, 250, 55, KOYU, 2),
          daire(158, 44, 9, '#fff'), yazi(158, 24, 'A = ?', 16), yazi(66, 80, us('3 · 10', -7, 16), 16),
          yazi(250, 80, us('2 · 10', -6, 16), 16), '<path d="M314 44l-10 -5v10z" fill="#222"/>')
alt_, ust_ = v(3, -7), v(2, -6)
ss = [(4, -8), (2, -7), (8, -7), (5, -6)]
ekle('Sayı doğrusundaki A sayısı, işaretli iki sayının arasındadır.', s19, 'A sayısı aşağıdakilerden hangisi olabilir?',
     [(bil(a, n), alt_ < v(a, n) < ust_) for a, n in ss], True,
     f'{bil(3, -7)} &lt; {bil(8, -7)} &lt; {bil(2, -6)}', sirali=False)

# ===== 20 boncuk kavanozu (senaryo) =====
g = [dik(58, 8, 104, 18, '#b9dfe6', KK, 2, 4), dik(40, 28, 140, 150, '#fff', KK, 2, 22)]
for i, sat in enumerate(range(4)):
    for j in range(7 - i % 2):
        g.append(daire(55 + j * 18.5 + (i % 2) * 9, 164 - i * 17, 8.5))
g.append(yazi(110, 62, 'Boncuklar:', 13) + yazi(110, 86, us('4,8 · 10', 2, 17) + ' g', 17))
g.append(daire(250, 78, 36, 'none', '#7fb3bd', 2))
import math
g += [daire(250 + 36 * math.cos(t / 14 * 2 * math.pi), 78 + 36 * math.sin(t / 14 * 2 * math.pi), 7) for t in range(14)]
g.append(yazi(250, 140, '1 bileklik:', 13) + yazi(250, 162, us('8 · 10', 1, 15) + ' boncuk', 14))
s20 = svg(320, 184, *g)
ekle(f'Kavanozdaki eş boncukların her biri {bil(4, -2)} gramdır. Boncukların tamamıyla eş bileklikler yapılacaktır.', s20,
     'Kaç bileklik yapılabilir?', [('15', Q(15)), ('60', Q(60)), ('90', Q(90)), ('150', Q(150))],
     v('4,8', 2) / v(4, -2) / v(8, 1), f'{bil("4,8", 2)} : {bil(4, -2)} = {bil("1,2", 4)} boncuk; {bil("1,2", 4)} : 80 = 150', senaryo=True)

# ---------- denetim ----------
assert len(SORU) == 20
senaryolu = [i for i, z in enumerate(SORU, 1) if z['senaryo']]
assert 6 <= len(senaryolu) <= 7, senaryolu
anahtar = ''.join(z['harf'] for z in SORU)
assert Counter(anahtar) == Counter(A=5, B=5, C=5, D=5), Counter(anahtar)
assert not any(anahtar[i] == anahtar[i + 1] == anahtar[i + 2] for i in range(18)), anahtar


# ---------- sayfa ----------
def soru(n, z):
    k = 2 if n in (4, 9, 11, 12, 13, 19) else 4
    return (f'<div class="soru"><span class="no">{n}</span><p>{z["metin"]}</p>{z["sekil"]}<p>{z["sor"]}</p>'
            f'<div class="siklar" style="grid-template-columns:repeat({k},1fr)">'
            + ''.join(f'<div class="sik"><b>{h})</b> {o}</div>' for h, o in zip('ABCD', z['sik'])) + '</div></div>')


KIR = (15, 17, 19)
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
     '<meta name="ust-yazi" content="8. Sınıf Matematik • Üslü İfadeler"><meta name="tema" content="lgs">'
     f'<meta name="qr" content="https://pdf.mustafaktoriyel.com/k/{PID}/">'
     f'<link rel="stylesheet" href="../sablon.css"><title>Üslü İfadeler – Yeni Nesil Test</title><style>{CSS}</style></head><body>'
     '<div class="baslik-kutusu"><img class="logo-tam" src="../logo-tam.png" alt="mustafaktoriyel"><div><h1>8. Sınıf Matematik<br>'
     'Üslü İfadeler – Yeni Nesil Test</h1><div class="alt">Üs ve işaret&nbsp;• Negatif üs&nbsp;• Üs kuralları&nbsp;• '
     'Çözümleme&nbsp;• Bilimsel gösterim&nbsp;• Karşılaştırma</div></div></div>'
     '<div class="bilgi"><span class="a">Adı Soyadı:</span><span class="b">Sınıf:</span><span class="c">No:</span><span class="d">Süre: 30 dk</span></div>'
     '<div class="serit">Bu test <b>20 sorudan</b> oluşmaktadır. Her sorunun yalnızca bir doğru cevabı vardır. '
     'Önce <b>Üslü İfadeler Konu Özetini</b> gözden geçirmen önerilir.</div>'
     f'<div class="bolum">ÜSLÜ İFADELER <span class="t">(Sorular 1–20)</span></div><div class="sorular">{sorular}</div>'
     f'<div style="break-before:page"></div><div class="bolum">CEVAP ANAHTARI</div>{tablo}'
     f'<div class="bolum">KISA ÇÖZÜMLER</div><div class="cozumler">{cozumler}</div></body></html>')
with open(os.path.join(D, 'test.html'), 'w', encoding='utf-8') as f:
    f.write(H)
print(anahtar, 'senaryolu:', senaryolu)
