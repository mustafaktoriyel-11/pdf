"""8. Sınıf (LGS) Kareköklü İfadeler yeni nesil test (20 soru, 4 şık). Kullanım: python3 uret.py  ->  test.html
Her cevap kesirli (tam) aritmetikle yeniden hesaplanır; dört şıktan yalnız birinin doğru olduğu assert ile denetlenir."""
import os, sys
from collections import Counter
from fractions import Fraction as Q
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.dont_write_bytecode = True
from ayt_ozet import TEMALAR, kesir, kok
from math import isqrt

PID = 'lgs-karekoklu-ifadeler-yeni-nesil-test'
K, KK, DOLGU, ACIK, KOYU = '#007A91', '#00525F', '#d4eef2', '#ecf9fb', '#222'


def r(b, a=''):
    """HTML'de a√b."""
    return f'<span class="us">{a}{kok(b)}</span>'


def R(a, b=1):
    """pozitif a√b'nin karesi (tam sayı/kesir): karşılaştırma ve eşitlik bununla yapılır."""
    return Q(a) * Q(a) * b


def tam(n):
    return isqrt(n) ** 2 == n


def sade(n):
    """√n = a√b."""
    a = max(i for i in range(1, isqrt(n) + 1) if n % (i * i) == 0)
    return a, n // (a * a)


def topla(*terim):
    """(katsayı, kök içi) terimlerini sadeleştirip toplar; hepsi aynı köke inmeli."""
    s = [(k * sade(n)[0], sade(n)[1]) for k, n in terim]
    assert len({b for _, b in s}) == 1, s
    return sum(k for k, _ in s), s[0][1]


def karekok(x):
    """tam kare kesrin karekökü."""
    x = Q(x)
    y = Q(isqrt(x.numerator), isqrt(x.denominator))
    assert y * y == x, x
    return y


# ---------- SVG ----------
def svg(w, h, *g):
    assert w <= 322
    return f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}">{"".join(g)}</svg>'


def yazi(x, y, m, boy=15, renk=KK, hiza='middle'):
    return (f'<text x="{x:g}" y="{y:g}" text-anchor="{hiza}" font-family="DejaVu Sans" font-size="{boy}" '
            f'font-weight="700" fill="{renk}">{m}</text>')


def kk(x, y, a, b, boy=16, renk=KK, hiza='middle'):
    """SVG'de a√b (kök çizgisi elle çizilir)."""
    a, b = str(a), str(b)
    wa = len(a) * boy * .7
    wb = sum(.38 if c in ',.' else .7 for c in b) * boy + boy * .1
    w = wa + boy * .56 + wb
    x0 = x - w / 2 if hiza == 'middle' else x - w if hiza == 'end' else x
    g = yazi(x0, y, a, boy, renk, 'start') if a else ''
    s0 = x0 + wa
    g += (f'<path d="M{s0 + boy * .04:g} {y - boy * .34:g}l{boy * .12:g} {-boy * .07:g}l{boy * .17:g} {boy * .39:g}'
          f'L{s0 + boy * .52:g} {y - boy * .95:g}H{s0 + boy * .56 + wb:g}" fill="none" stroke="{renk}" stroke-width="{boy * .095:g}"/>')
    return g + yazi(s0 + boy * .58, y, b, boy, renk, 'start')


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


# ===== 1 tam kare kartları =====
def kart(x, y, ic, w=92):
    return dik(x, y, w, 50, '#fff', KK, 1.8, 9) + yazi(x + w / 2, y + 32, ic, 20)


sayilar = [36, 48, 81, 100, 120]
s1 = svg(312, 116, *[kart(8 + i * 102, 4, str(m)) for i, m in enumerate(sayilar[:3])],
         *[kart(59 + i * 102, 62, str(m)) for i, m in enumerate(sayilar[3:])])
ekle('Kartların her birinde bir sayı yazılıdır.', s1, 'Kaç karttaki sayının karekökü doğal sayıdır?',
     [('1', 1), ('2', 2), ('3', 3), ('4', 4)], sum(1 for m in sayilar if tam(m)),
     f'36, 81 ve 100 tam karedir: 3 kart.')

# ===== 2 bahçe çiti (senaryo) =====
g = [dik(70, 14, 130, 130, ACIK)]
g += [dik(x - 4, y - 4, 8, 8, KK, KK, 1) for x in (70, 113, 157, 200) for y in (14, 144)]
g += [dik(x - 4, y - 4, 8, 8, KK, KK, 1) for y in (57, 101) for x in (70, 200)]
g.append(yazi(135, 74, 'bahçe', 15) + yazi(135, 98, '225 m²', 18))
s2 = svg(270, 154, *g)
ekle(f'Alanı 225 m² olan kare biçimindeki bahçenin çevresine 3 sıra tel çekilecektir.', s2, 'Toplam kaç metre tel gerekir?',
     [('45', 45), ('60', 60), ('90', 90), ('180', 180)], 4 * karekok(225) * 3,
     f'Bir kenar {r(225)} = 15 m; 4 · 15 · 3 = 180 m', senaryo=True)

# ===== 3 a√b =====
ekle(f'{r(75)} = a{r("b")} eşitliğinde a ve b doğal sayı, b ise olabildiğince küçüktür.', f'<div class="ifade">{r(75)} = a{r("b")}</div>',
     'a + b kaçtır?', [('5', 5), ('8', 8), ('15', 15), ('28', 28)], sum(sade(75)),
     f'{r(75)} = {r("25 · 3")} = {r(3, 5)}; 5 + 3 = 8')

# ===== 4 makine =====
g = [kk(40, 36, 6, 2, 21), kk(40, 88, 4, 5, 21), dik(104, 12, 112, 88, DOLGU, KK, 2, 12), yazi(160, 52, 'kök içine', 14), yazi(160, 74, 'al', 14),
     cz(72, 30, 102, 30), cz(72, 82, 102, 82), cz(218, 30, 250, 30), cz(218, 82, 250, 82), yazi(268, 38, '?', 22), yazi(268, 90, '?', 22),
     '<path d="M104 30l-9 -5v10zM104 82l-9 -5v10zM252 30l-9 -5v10zM252 82l-9 -5v10z" fill="#00525F"/>']
s4 = svg(316, 112, *g)
ekle(f'Bir makine, a{r("b")} biçiminde girilen sayıyı {r("c")} biçimine çevirip ekrana c sayısını yazıyor.', s4,
     f'{r(5, 4)} için yazılan sayı, {r(2, 6)} için yazılandan kaç fazladır?', [('2', 2), ('4', 4), ('6', 6), ('8', 8)],
     R(4, 5) - R(6, 2), f'{r(5, 4)} = {r(80)}, {r(2, 6)} = {r(72)}; 80 − 72 = 8')

# ===== 5 koşu yolu ve tabelalar (senaryo) =====
X = lambda v: 24 + v * 28
g = [cz(X(0), 62, 306, 62, KK, 5)]
g += [cz(X(0), 50, X(0), 74, KK, 3), yazi(X(0) - 8, 42, 'başlangıç', 12, KK, 'start')]
for v, ad, m in ((10, 'K', 10), (80, 'L', 80)):
    x = X(v ** .5)
    g += [daire(x, 62, 6, '#ffe6a8', '#a86400', 2.4), yazi(x, 46, ad, 15), cz(x, 70, x, 80, '#a86400', 1.4),
          kk(x, 100, '', m, 16, KK, 'end'), yazi(x + 4, 100, 'km', 13, KK, 'start')]
s5 = svg(316, 108, *g)
ekle('Bir koşu yolunda her kilometrede (1., 2., 3., … km) bir tabela vardır. Koşucu K noktasından L noktasına koşuyor.', s5,
     'Koşucu kaç tabelanın yanından geçer?',
     [('4', 4), ('5', 5), ('6', 6), ('7', 7)], sum(1 for n in range(1, 20) if 10 < n * n < 80),
     f'3 &lt; {r(10)} &lt; 4 ve 8 &lt; {r(80)} &lt; 9; Tabelalar 4, 5, 6, 7 ve 8. km’de: 5 tane.', senaryo=True)

# ===== 6 çarpım piramidi =====
def kutucuk(x, y, ic='', dolgu='#fff'):
    return dik(x, y, 92, 42, dolgu, KK, 1.8, 6) + ic


g = [kutucuk(112, 4, kk(158, 32, 12, 6, 19), ACIK), kutucuk(63, 52), kutucuk(161, 52),
     kutucuk(14, 100, kk(60, 128, '', 2, 19)), kutucuk(112, 100, yazi(158, 129, '?', 21), DOLGU), kutucuk(210, 100, kk(256, 128, '', 3, 19))]
s6 = svg(316, 146, *g)
ekle('Aşağıdaki piramitte her kutuya, hemen altındaki iki kutuda yazan sayıların çarpımı yazılmaktadır.', s6,
     '“?” yerine yazılacak pozitif sayı hangisidir?',
     [(r(3), R(1, 3)), (r(6), R(1, 6)), (r(3, 2), R(2, 3)), ('12', R(12))], karekok(R(12, 6) / (R(1, 2) * R(1, 3))),
     f'En üstte {r(2)} · ? · ? · {r(3)} = {r(6)} · ?² olur. ?² = 12, ? = {r(3, 2)}')

# ===== 7 üçgenin çevresi =====
s7 = svg(316, 150, cok([(30, 118), (286, 118), (112, 30)], ACIK), kk(158, 141, '', 32, 17) + yazi(184, 141, 'cm', 15, KK, 'start'),
         kk(25, 68, '', 8, 17) + yazi(44, 68, 'cm', 15, KK, 'start'), kk(214, 64, '', 18, 17) + yazi(240, 64, 'cm', 15, KK, 'start'))
kat, ic = topla((1, 8), (1, 18), (1, 32))
ekle('Kenar uzunlukları şekilde verilen üçgen biçiminde bir çerçeve yapılıyor.', s7, 'Çerçevenin çevresi kaç santimetredir?',
     [(r(58), R(1, 58)), (r(2, 9), R(9, 2)), (r(6, 9), R(9, 6)), (r(2, 24), R(24, 2))], R(kat, ic),
     f'{r(2, 2)} + {r(2, 3)} + {r(2, 4)} = {r(2, 9)}')

# ===== 8 kartın uzun kenarı =====
s8 = svg(316, 136, dik(30, 12, 220, 90, ACIK, KK, 2, 6), yazi(140, 54, 'alan:', 15),
         kk(140, 82, 12, 10, 18, KK, 'end') + yazi(145, 82, 'cm²', 15, KK, 'start'),
         olcu(264, 12, 264, 102), kk(272, 62, 2, 5, 15, KK, 'start'), olcu(30, 114, 250, 114), yazi(140, 134, '?', 19))
assert sade(10 * 10 // 5) == (2, 5)
ekle('Dikdörtgen biçimindeki davetiyenin alanı ve kısa kenarı şekilde verilmiştir. Uzunluklar santimetredir.', s8,
     'Uzun kenar kaç santimetredir?',
     [(r(2, 6), R(6, 2)), (r(5, 6), R(6, 5)), (r(2, 10), R(10, 2)), (r(50, 6), R(6, 50))], R(12, 10) / R(2, 5),
     f'{r(10, 12)} : {r(5, 2)} = {r(2, 6)}')

# ===== 9 torbalar =====
TORBA = {'K': [('√', 2), ('√', 9), ('', 'π')], 'L': [('√', 5), ('', '0,4'), ('√', 7)],
         'M': [('√', '0,16'), ('√', 3), ('√', 11)], 'N': [('√', 8), ('', 'π'), ('√', 15)]}


def irrasyonel(tur, x):
    if tur == '':
        return x == 'π'
    q = Q(str(x).replace(',', '.'))
    return not (tam(q.numerator) and tam(q.denominator))


g = []
for i, (ad, ic) in enumerate(TORBA.items()):
    x = 6 + i * 78
    g.append(f'<path d="M{x + 18} 8h34l-8 14q28 14 28 62q0 40 -37 40t-37 -40q0 -48 28 -62z" fill="{ACIK}" stroke="{KK}" stroke-width="1.8" stroke-linejoin="round"/>')
    for j, (tur, m) in enumerate(ic):
        y = 52 + j * 26
        g.append(kk(x + 35, y, '', m, 16) if tur else yazi(x + 35, y, m, 16))
    g.append(yazi(x + 35, 146, ad, 16))
s9 = svg(316, 152, *g)
ekle('Dört torbanın her birine üç gerçek sayı yazılmıştır.', s9, 'Hangi torbadaki sayıların üçü de irrasyoneldir?',
     [(ad, all(irrasyonel(*z) for z in ic)) for ad, ic in TORBA.items()], True,
     f'N torbasında {r(8)}, π ve {r(15)} irrasyoneldir. Diğerlerinde {r(9)} = 3, 0,4 ya da {r("0,16")} = 0,4 vardır.', sirali=False)

# ===== 10 terazi =====
def kutle(x, a):
    g = dik(x, 46, 62, 36, DOLGU, KK, 1.8, 4)
    if a is None:
        return g + yazi(x + 31, 71, '?', 20)
    return g + kk(x + 24, 70, '', a, 14) + yazi(x + 53, 70, 'kg', 11)


g = [kutle(14, '0,49'), kutle(80, '0,49'), kutle(172, '1,21'), kutle(238, None),
     dik(10, 82, 136, 8, KK, KK, 1), dik(170, 82, 136, 8, KK, KK, 1), cz(78, 90, 78, 104, KK, 4), cz(238, 90, 238, 104, KK, 4),
     cz(78, 104, 238, 104, KK, 5), cok([(158, 106), (138, 138), (178, 138)], ACIK)]
s10 = svg(316, 142, *g)
ekle('Eşit kollu terazi şekildeki gibi dengededir.', s10, 'Soru işaretli kutunun kütlesi kaç kilogramdır?',
     [('0,03', Q('0.03')), ('0,15', Q('0.15')), ('0,3', Q('0.3')), ('2,5', Q('2.5'))], 2 * karekok('0.49') - karekok('1.21'),
     f'Sol kefe 0,7 + 0,7 = 1,4 kg; {r("1,21")} = 1,1. 1,4 − 1,1 = 0,3 kg')

# ===== 11 doğal sayı yapan =====
g = [kart(20, 6, '', 110), kk(75, 39, '', 20, 22), yazi(158, 40, '·', 26), dik(186, 6, 110, 50, ACIK, KK, 1.8, 9), yazi(241, 39, '?', 22)]
s11 = svg(316, 62, *g)
adaylar = [5, 2, 8, 10]
ekle('Soru işaretli karta yazılan sayı ile çarpım bir doğal sayı olacaktır.', s11, 'Karta aşağıdakilerden hangisi yazılabilir?',
     [(r(n), tam(20 * n)) for n in adaylar], True, f'{r(20)} · {r(5)} = {r(100)} = 10', sirali=False)

# ===== 12 kâğıt uçaklar (senaryo) =====
def ucak(x, ad, a, b):
    return (cok([(x + 8, 34), (x + 90, 14), (x + 46, 56), (x + 40, 40)], DOLGU) + cz(x + 40, 40, x + 90, 14)
            + yazi(x + 49, 82, ad, 14) + kk(x + 38, 104, a, b, 17) + yazi(x + 63 + (6 if b > 9 else 0), 104, 'm', 15, KK, 'start'))


ucuslar = {'Ada': (3, 5), 'Bora': (4, 3), 'Cem': (2, 11)}
sira = sorted(ucuslar, key=lambda h: R(*ucuslar[h]))
s12 = svg(316, 112, *[ucak(4 + i * 106, h, *ucuslar[h]) for i, h in enumerate(ucuslar)])
ekle('Üç arkadaşın kâğıt uçaklarının aldığı yollar aşağıdaki gibidir.', s12,
     'Alınan yolların küçükten büyüğe sıralanışı hangisidir?',
     [(' &lt; '.join(o), list(o) == sira) for o in (('Ada', 'Cem', 'Bora'), ('Cem', 'Ada', 'Bora'), ('Cem', 'Bora', 'Ada'), ('Bora', 'Ada', 'Cem'))], True,
     f'Ada {r(45)}, Bora {r(48)}, Cem {r(44)}: Cem &lt; Ada &lt; Bora', senaryo=True, sirali=False)

# ===== 13 rafa sığan kutu (senaryo) =====
s13 = svg(316, 132, cz(40, 92, 220, 92, KK, 5), cz(40, 30, 40, 95, KK, 5), cz(220, 30, 220, 95, KK, 5),
          olcu(43, 112, 217, 112), yazi(130, 130, '13 cm', 15),
          dik(250, 24, 56, 56, ACIK), yazi(278, 57, '?', 20), yazi(278, 98, 'kare taban', 11))
alanlar = [160, 180, 200, 225]
assert [a for a in alanlar if a <= 13 ** 2] == [160]
ekle('Kitaplığın genişliği 13 cm olan bölmesine, tabanı kare olan bir kutu, ön yüzü rafın kenarına paralel olacak biçimde konacaktır.', s13,
     'Taban alanı (cm²) aşağıdakilerden hangisi olan kutu bu bölmeye sığar?',
     [(str(a), a <= 13 ** 2) for a in alanlar], True,
     f'Kenar en çok 13 cm, alan en çok 169 cm² olabilir: {r(160)} &lt; 13.', senaryo=True, sirali=False)

# ===== 14 yan yana iki kare =====
s14 = svg(316, 146, dik(40, 8, 100, 100, ACIK), dik(140, 68, 40, 40, DOLGU), yazi(90, 63, '50 cm²', 16), yazi(160, 93, '8 cm²', 10),
          olcu(40, 122, 180, 122), yazi(110, 137, '?', 17))
kat, ic = topla((1, 50), (1, 8))
ekle('İki kare, tabanları aynı doğru üzerinde olacak biçimde yan yana çizilmiştir.', s14, 'Toplam taban uzunluğu kaç santimetredir?',
     [(r(2, 3), R(3, 2)), (r(5, 2), R(2, 5)), (r(58), R(1, 58)), (r(2, 7), R(7, 2))], R(kat, ic),
     f'{r(50)} + {r(8)} = {r(2, 5)} + {r(2, 2)} = {r(2, 7)}')

# ===== 15 kurdele (senaryo) =====
g = [dik(14, 26, 200, 26, '#ffe6a8', '#a86400', 1.8, 4), kk(114, 18, 10, 3, 16, KK, 'end') + yazi(119, 18, 'm kurdele', 14, KK, 'start'),
     dik(236, 40, 64, 50, DOLGU), cz(268, 40, 268, 90, '#a86400', 4), cz(236, 63, 300, 63, '#a86400', 4),
     yazi(268, 108, '1 paket:', 12), kk(268, 128, '', 12, 15) + yazi(290, 128, 'm', 13, KK, 'start')]
s15 = svg(316, 134, *g)
ekle('Bir mağazada kurdelenin tamamı, her birine eşit uzunlukta kurdele kullanılan paketleri süslemek için kesiliyor.', s15,
     'Kaç paket süslenir?', [('5', 5), ('8', 8), ('20', 20), ('60', 60)], karekok(R(10, 3) / R(1, 12)),
     f'{r(3, 10)} : {r(12)} = {r(3, 10)} : {r(3, 2)} = 5', senaryo=True)

# ===== 16 çerçeve genişliği =====
s16 = svg(316, 196, dik(68, 8, 180, 180, DOLGU), dik(108, 48, 100, 100, '#fff'), yazi(158, 96, 'fotoğraf', 13), yazi(158, 118, '50 cm²', 15),
          olcu(208, 98, 248, 98), yazi(228, 90, '?', 17), yazi(158, 32, 'dış kare: 162 cm²', 13))
kat, ic = topla((1, 162), (-1, 50))
ekle('Kare bir fotoğraf, her yanında aynı genişlikte boşluk kalacak biçimde kare bir çerçevenin ortasına yerleştirilmiştir.', s16,
     'Çerçevenin genişliği kaç santimetredir?',
     [(r(2), R(1, 2)), (r(2, 2), R(2, 2)), (r(2, 4), R(4, 2)), (r(112), R(1, 112))], R(Q(kat, 2), ic),
     f'({r(162)} − {r(50)}) : 2 = ({r(2, 9)} − {r(2, 5)}) : 2 = {r(2, 2)}')

# ===== 17 duraklar =====
kat, ic = topla((1, 48), (1, 27), (-1, 12))
K_, L_, M_, N_ = 25, 131, 237, 290
g = [cz(14, 66, 302, 66, KK, 3)]
g += [daire(x, 66, 5.5, '#fff', KK, 2.4) + yazi(x + dx, 58, h, 15) for x, h, dx in ((K_, 'K', -10), (L_, 'L', -10), (M_, 'M', 10), (N_, 'N', 10))]
g += [cz(K_, 26, M_, 26, KOYU, 1.1), cz(K_, 21, K_, 40, KOYU, 1.1), cz(M_, 21, M_, 40, KOYU, 1.1),
      kk(131, 17, '', 48, 15, KK, 'end'), yazi(135, 17, 'km', 13, KK, 'start'),
      kk(184, 55, '', 12, 14, KK, 'end'), yazi(187, 55, 'km', 12, KK, 'start'),
      olcu(L_, 92, N_, 92), kk(210, 116, '', 27, 15, KK, 'end'), yazi(214, 116, 'km', 13, KK, 'start')]
s17 = svg(316, 122, *g)
ekle('Düz bir cadde üzerindeki K, L, M ve N duraklarının bazıları arasındaki uzaklıklar şekilde verilmiştir.', s17,
     'K ile N durakları arası kaç kilometredir?',
     [(r(3, 3), R(3, 3)), (r(63), R(1, 63)), (r(3, 5), R(5, 3)), (r(3, 9), R(9, 3))], R(kat, ic),
     f'KM + LN’de LM iki kez sayılır: {r(48)} + {r(27)} − {r(12)} = {r(3, 4)} + {r(3, 3)} − {r(3, 2)} = {r(3, 5)}')

# ===== 18 seramik sırası (senaryo) =====
g = [dik(14 + i * 34, 50, 34, 34, ACIK if i % 2 else DOLGU) for i in range(4)]
g += [yazi(165, 73, '…', 20), dik(186, 50, 34, 34, DOLGU)]
g += [olcu(14, 100, 220, 100), yazi(117, 122, '3,6 m', 15), yazi(270, 40, '1 seramik', 12), dik(245, 50, 50, 50, DOLGU), yazi(270, 80, '?', 17),
      yazi(270, 122, '0,16 m²', 14)]
s18 = svg(316, 130, *g)
ekle('Kare biçimindeki eş seramikler aralıksız yan yana dizilerek 3,6 m uzunluğunda tek sıralı bir şerit yapılacaktır.', s18,
     'Kaç seramik gerekir?', [('9', 9), ('12', 12), ('18', 18), ('23', 23)], Q('3.6') / karekok('0.16'),
     f'Bir kenar {r("0,16")} = 0,4 m; 3,6 : 0,4 = 9', senaryo=True)

# ===== 19 kaç doğal sayı =====
ekle('n bir doğal sayıdır ve aşağıdaki sıralama doğrudur.', f'<div class="ifade">5 &lt; {r("n")} &lt; 6</div>',
     'n yerine kaç farklı doğal sayı yazılabilir?', [('1', 1), ('9', 9), ('10', 10), ('11', 11)],
     sum(1 for n in range(100) if 25 < n < 36), 'n, 25 ile 36 arasındadır: 26, 27, …, 35 → 10 sayı.')

# ===== 20 sahne ışığı (senaryo) =====
g = [dik(40, 14, 200, 80, ACIK, KK, 2), yazi(140, 60, 'sahne', 15)]
g += [daire(x, y, 3.5, '#ffe6a8', '#a86400', 1.4) for x in range(40, 241, 20) for y in (14, 94)]
g += [daire(x, y, 3.5, '#ffe6a8', '#a86400', 1.4) for x in (40, 240) for y in (34, 54, 74)]
g += [kk(140, 120, 5, 3, 17, KK, 'end') + yazi(145, 120, 'm', 15, KK, 'start'),
      kk(250, 60, 2, 3, 17, KK, 'start') + yazi(292, 60, 'm', 15, KK, 'start')]
s20 = svg(316, 134, *g)
kat, ic = topla((2, 75), (2, 12))
cevre2 = R(kat, ic)
assert not tam(int(cevre2))
ekle('Dikdörtgen biçimindeki sahnenin çevresine bir sıra ışıklı şerit döşenecektir. Şerit, metreyle ve yalnız tam sayı uzunlukta satılmaktadır.', s20,
     'En az kaç metre şerit alınmalıdır?', [('14', 14), ('21', 21), ('24', 24), ('25', 25)], isqrt(int(cevre2)) + 1,
     f'Çevre {r(3, 14)} = {r(588)} m; 24² = 576 &lt; 588 &lt; 625 = 25² → en az 25 m', senaryo=True)

# ---------- denetim ----------
assert len(SORU) == 20
senaryolu = [i for i, z in enumerate(SORU, 1) if z['senaryo']]
assert 6 <= len(senaryolu) <= 7, senaryolu
anahtar = ''.join(z['harf'] for z in SORU)
assert Counter(anahtar) == Counter(A=5, B=5, C=5, D=5), Counter(anahtar)
assert not any(anahtar[i] == anahtar[i + 1] == anahtar[i + 2] for i in range(18)), anahtar


# ---------- sayfa ----------
def soru(n, z):
    k = 2 if n == 12 else 4
    return (f'<div class="soru"><span class="no">{n}</span><p>{z["metin"]}</p>{z["sekil"]}<p>{z["sor"]}</p>'
            f'<div class="siklar" style="grid-template-columns:repeat({k},1fr)">'
            + ''.join(f'<div class="sik"><b>{h})</b> {o}</div>' for h, o in zip('ABCD', z['sik'])) + '</div></div>')


KIR = (3, 5, 8, 11, 13, 16, 18)
sorular = ''.join(('<div style="break-after:column"></div>' if i in KIR else '') + soru(i, z) for i, z in enumerate(SORU, 1))
tablo = ('<table class="anahtar">' + ''.join(
    '<tr>' + ''.join(f'<th>{i + j + 1}</th>' for j in range(10)) + '</tr><tr>'
    + ''.join(f'<td>{SORU[i + j]["harf"]}</td>' for j in range(10)) + '</tr>' for i in (0, 10)) + '</table>')
cozumler = ''.join(f'<div class="cozum"><b>{i}.</b> {z["cozum"]}</div>' for i, z in enumerate(SORU, 1))

CSS = TEMALAR['lgs'] + '''
.serit{background:var(--mz1);border-left-color:var(--mavi)}
.sorular{column-rule-color:#c4e3e8;font-size:13.5px;line-height:1.45;height:auto}
.soru{margin:0;padding-bottom:30px}.soru p{margin:0 0 6px}
.soru svg{display:block;margin:6px auto 9px}
.siklar{margin-top:8px;gap:8px 6px;font-size:14.5px}
.sik{white-space:nowrap}
.us{white-space:nowrap}
.rad::before{content:"";font-size:1em;flex:none;align-self:stretch;width:.64em;background:currentColor;clip-path:polygon(0 57%,24% 48%,44% 79%,calc(100% - .1em) 0,100% 0,100% .085em,52% 100%,41% 100%,18% 61%,4% 66%)}
.rad>span{align-self:baseline;border-top:0;margin-left:0;padding:.085em .12em 0;background:linear-gradient(currentColor,currentColor) top left/100% .085em no-repeat}
sup{font-size:.74em}
.ifade{text-align:center;font-size:19px;font-weight:700;color:var(--lacivert);background:var(--mz1);border:1px solid var(--kenar);border-radius:9px;padding:13px 6px;margin:6px 0 9px}
.anahtar{width:calc(100% - 2px)!important}.anahtar th,.anahtar td{border-color:#8fc6cf}
.cozumler{font-size:12.8px;line-height:19px}.cozum{margin-bottom:9px}
body>.serit,body>.bolum,.baslik-kutusu{margin-right:2px}
'''
H = ('<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8">'
     '<meta name="ust-yazi" content="8. Sınıf Matematik • Kareköklü İfadeler"><meta name="tema" content="lgs">'
     f'<meta name="qr" content="https://pdf.mustafaktoriyel.com/k/{PID}/">'
     f'<link rel="stylesheet" href="../sablon.css"><title>Kareköklü İfadeler – Yeni Nesil Test</title><style>{CSS}</style></head><body>'
     '<div class="baslik-kutusu"><img class="logo-tam" src="../logo-tam.png" alt="mustafaktoriyel"><div><h1>8. Sınıf Matematik<br>'
     'Kareköklü İfadeler – Yeni Nesil Test</h1><div class="alt">Tam kare ve karekök&nbsp;• Yaklaşık değer&nbsp;• a√b biçimi&nbsp;• '
     'Dört işlem&nbsp;• Ondalık karekök&nbsp;• Gerçek sayılar</div></div></div>'
     '<div class="bilgi"><span class="a">Adı Soyadı:</span><span class="b">Sınıf:</span><span class="c">No:</span><span class="d">Süre: 30 dk</span></div>'
     '<div class="serit">Bu test <b>20 sorudan</b> oluşmaktadır. Her sorunun yalnızca bir doğru cevabı vardır. '
     'Önce <b>Kareköklü İfadeler Konu Özetini</b> gözden geçirmen önerilir.</div>'
     f'<div class="bolum">KAREKÖKLÜ İFADELER <span class="t">(Sorular 1–20)</span></div><div class="sorular">{sorular}</div>'
     f'<div style="break-before:page"></div><div class="bolum">CEVAP ANAHTARI</div>{tablo}'
     f'<div class="bolum">KISA ÇÖZÜMLER</div><div class="cozumler">{cozumler}</div></body></html>')
with open(os.path.join(D, 'test.html'), 'w', encoding='utf-8') as f:
    f.write(H)
print(anahtar, 'senaryolu:', senaryolu)
