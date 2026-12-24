"""5. Sınıf İşlemlerle Cebirsel Düşünme yeni nesil test (20 soru, 4 şık). Kullanım: python3 uret.py  ->  test.html
Her cevap sorunun verilerinden hesaplanır; dört şıktan yalnız birinin doğru olduğu assert ile denetlenir."""
import os, sys
from collections import Counter
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.dont_write_bytecode = True
from ayt_ozet import TEMALAR

PID = '5-sinif-cebirsel-dusunme-yeni-nesil-test'
K, KK, DOLGU, ACIK, KOYU = '#007A91', '#00525F', '#d4eef2', '#ecf9fb', '#222'
A, AA = '#a86400', '#ffe6a8'


def p(a, n):
    assert n in (2, 3)
    return f'<span class="us">{a}<sup>{n}</sup></span>'


# ---------- SVG ----------
def svg(w, h, *g):
    assert w <= 322
    return f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}">{"".join(g)}</svg>'


def yazi(x, y, m, boy=15, renk=KK, hiza='middle'):
    return (f'<text x="{x:g}" y="{y:g}" text-anchor="{hiza}" font-family="DejaVu Sans" font-size="{boy}" '
            f'font-weight="700" fill="{renk}">{m}</text>')


def cz(a, b, c, d, renk=KK, kal=1.6, kesik=False):
    ek = ' stroke-dasharray="5 4"' if kesik else ''
    return f'<line x1="{a:g}" y1="{b:g}" x2="{c:g}" y2="{d:g}" stroke="{renk}" stroke-width="{kal}" stroke-linecap="round"{ek}/>'


def dik(x, y, w, h, dolgu=DOLGU, renk=KK, kal=1.6, rx=0):
    return (f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{rx}" fill="{dolgu}" '
            f'stroke="{renk}" stroke-width="{kal}"/>')


def cok(ps, dolgu=DOLGU, renk=KK, kal=1.6):
    return (f'<polygon points="{" ".join(f"{x:g},{y:g}" for x, y in ps)}" fill="{dolgu}" stroke="{renk}" '
            f'stroke-width="{kal}" stroke-linejoin="round"/>')


def daire(x, y, r, dolgu=DOLGU, renk=KK, kal=1.6):
    return f'<circle cx="{x:g}" cy="{y:g}" r="{r:g}" fill="{dolgu}" stroke="{renk}" stroke-width="{kal}"/>'


def ifade(m):
    return f'<div class="ifade">{m}</div>'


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



def sayi(*v):
    return [(str(i), i) for i in v]


# ===== 1 eşitlik: bir yandan çıkarma =====
sol, cikan = 35 + 10, 10
sag = 45
islem = [('Sağ yana 10 eklenmeli.', lambda s: s + 10), ('Sağ yandan 10 çıkarılmalı.', lambda s: s - 10),
         ('Sağ yan 10’a bölünmeli.', lambda s: s / 10), ('Sağ yan değişmemeli.', lambda s: s)]
ekle('Kartta doğru bir eşitlik yazılıdır. Sol yandaki “+&nbsp;10” siliniyor.', ifade('35 + 10 = 45'),
     'Eşitliğin bozulmaması için ne yapılmalıdır?',
     [(t, f(sag) == sol - cikan) for t, f in islem], True, 'Sol yandan 10 gitti; sağ yandan da 10 çıkar: 35 = 35.', sirali=False)

# ===== 2 kare ve küp: kartlar =====
kartlar = [(5, 2), (2, 3), (3, 3), (4, 2)]
deger = [a ** n for a, n in kartlar]
s2 = svg(316, 76, *[dik(4 + i * 79, 6, 70, 62, '#fff', KK, 1.8, 10)
                   + yazi(4 + i * 79 + 35, 46, f'{a}<tspan dy="-9" font-size="16">{n}</tspan>', 23)
                   for i, (a, n) in enumerate(kartlar)])
ekle('Dört kartta birer ifade yazılıdır.', s2, 'Hangi kartın değeri en büyüktür?',
     [(p(a, n), a ** n == max(deger)) for a, n in kartlar], True,
     f'{p(5, 2)} = 25, {p(2, 3)} = 8, {p(3, 3)} = 27, {p(4, 2)} = 16', sirali=False)


# ===== 3 kantin (senaryo) =====
def tost(x, y):
    return (cok([(x, y + 34), (x + 30, y), (x + 60, y + 34)], '#f3c46b', A, 2) + cz(x + 8, y + 26, x + 52, y + 26, '#4c9a4c', 5)
            + dik(x + 2, y + 34, 56, 9, '#f3c46b', A, 1.6, 4) + yazi(x + 30, y + 64, '8 TL', 15))


adet, fiyat, para = 3, 8, 50
s3 = svg(316, 82, dik(4, 14, 96, 50, '#d9f0dc', '#2f7d46', 2, 7) + daire(52, 39, 17, '#fff', '#2f7d46') + yazi(52, 45, '50', 17, '#2f7d46'),
         tost(112, 6), tost(180, 6), tost(248, 6))
ekle('Elif kantinden 3 tost alıyor ve 50 TL veriyor.', s3, 'Elif kaç TL para üstü alır?',
     sayi(18, 26, 34, 42), para - adet * fiyat, '50 − 3 × 8 = 50 − 24 = 26', senaryo=True)

# ===== 4 değişme özelliği =====
esit = [('14 + 23 = 23 + 14', 'degisme'), ('(5 + 4) + 6 = 5 + (4 + 6)', 'birlesme'),
        ('3 × (10 + 2) = 30 + 6', 'dagilma'), ('9 + 0 = 9', 'sifir')]
ekle('Aşağıdaki eşitlikleri incele.', '', 'Hangisi <b>değişme özelliğini</b> gösterir?',
     [(m, ad == 'degisme') for m, ad in esit], True, '14 ile 23’ün yalnız yerleri değişmiş.', sirali=False)

# ===== 5 kapı numaraları =====
nolar = [3, 7, 11, 15, None, 23]
g = []
for i, no in enumerate(nolar):
    x = 4 + i * 53
    g.append(cok([(x, 34), (x + 23, 8), (x + 46, 34)], '#f3c46b', A) + dik(x + 3, 34, 40, 48, AA if no is None else DOLGU)
             + dik(x + 15, 58, 16, 24, '#fff') + yazi(x + 23, 52, '?' if no is None else str(no), 16))
g.append(cz(2, 83, 318, 83, KOYU, 2))
fark = nolar[1] - nolar[0]
assert nolar[3] - nolar[2] == fark and nolar[5] - nolar[3] == 2 * fark
ekle('Bir sokaktaki evlerin kapı numaraları bir kurala göre artıyor.', svg(320, 88, *g), '“?” yazan evin numarası kaçtır?',
     sayi(16, 17, 18, 19), nolar[3] + fark, 'Her evde 4 artıyor: 15 + 4 = 19')

# ===== 6 dağılma: hangisi eşit =====
sec = [('6 × 30 + 8', 6 * 30 + 8), ('6 × 30 + 6 × 8', 6 * 30 + 6 * 8), ('6 + 30 × 6 + 8', 6 + 30 * 6 + 8), ('6 × 40 − 2', 6 * 40 - 2)]
ekle('Aşağıdaki çarpma işlemi veriliyor.', ifade('6 × 38'), 'Bu işleme eşit olan hangisidir?',
     [(m, d) for m, d in sec], 6 * 38, '6 × (30 + 8) = 6 × 30 + 6 × 8 = 228', sirali=False)

# ===== 7 robot komutları (senaryo) =====
BAS, HEDEF, KAYA = (0, 0), (4, 2), {(2, 0), (1, 2), (3, 1)}
YON = {'→': (1, 0), '←': (-1, 0), '↑': (0, 1), '↓': (0, -1)}


def yuru(komut):
    x, y = BAS
    for k in komut.replace(' ', ''):
        x, y = x + YON[k][0], y + YON[k][1]
        if (x, y) in KAYA or not (0 <= x < 5 and 0 <= y < 3):
            return False
    return (x, y) == HEDEF


def hucre(i, j):
    return 58 + i * 42, 6 + (2 - j) * 42


g = [dik(*hucre(i, j), 42, 42, '#fff', '#7fb3bd', 1.2) for i in range(5) for j in range(3)]
for i, j in KAYA:
    x, y = hucre(i, j)
    g.append(cok([(x + 6, y + 35), (x + 10, y + 18), (x + 20, y + 8), (x + 32, y + 14), (x + 37, y + 35)], '#b9b2a6', '#6b6358'))
x, y = hucre(*BAS)
g.append(dik(x + 9, y + 14, 24, 20, K, KK, 1.6, 5) + daire(x + 16, y + 22, 3, '#fff') + daire(x + 26, y + 22, 3, '#fff')
         + cz(x + 21, y + 14, x + 21, y + 6) + daire(x + 21, y + 6, 3, AA, A))
x, y = hucre(*HEDEF)
import math
g.append(cok([(x + 21 + (16 if t % 2 == 0 else 7) * math.sin(t * math.pi / 5), y + 22 - (16 if t % 2 == 0 else 7) * math.cos(t * math.pi / 5))
              for t in range(10)], '#ffd24d', A))
yollar = ['→ → → → ↑ ↑', '↑ ↑ → → → →', '→ ↑ → → ↓ →', '↑ → → ↑ → →']
ekle('Robot her okta, ok yönünde 1 kare gider. Kayalı karelere giremez.', svg(320, 138, *g),
     'Hangi komut sırası robotu yıldıza götürür?', [(f'<span class="ok">{m}</span>', yuru(m)) for m in yollar], True,
     'Yalnız D’deki yol kayaya çarpmadan yıldızda biter.', senaryo=True, sirali=False)


# ===== 8 artı biçimli şekil örüntüsü =====
def arti(cx, cy, n, a=10):
    kareler = [(0, 0)] + [(i * dx, i * dy) for i in range(1, n + 1) for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))]
    return kareler, ''.join(dik(cx + i * a - a / 2, cy + j * a - a / 2, a, a, AA if (i, j) == (0, 0) else DOLGU, KK, 1.2) for i, j in kareler)


g, sayilar = [], []
for n, cx in ((1, 34), (2, 122), (3, 240)):
    kk, s = arti(cx, 46, n, 12)
    sayilar.append(len(kk))
    g.append(s + yazi(cx, 104, f'{n}. adım', 13))
assert sayilar == [5, 9, 13]
ekle('Eş karelerle kurulan şekil örüntüsünün ilk üç adımı verilmiştir.', svg(290, 110, *g), '5. adımda kaç kare kullanılır?',
     sayi(17, 20, 21, 25), sayilar[2] + 2 * (sayilar[1] - sayilar[0]), 'Her adımda 4 kare artar: 5, 9, 13, 17, 21')

# ===== 9 iki yanda kutu olan terazi (senaryo) =====
SOL, SAG = (3, 0), (1, 8)          # (kutu sayısı, kg)


def kutular(x, n):
    return ''.join(dik(x + i * 30, 54, 28, 28, AA, A, 1.8, 4) + yazi(x + i * 30 + 14, 74, '?', 15, A) for i in range(n))


def agirlik(x, kg):
    return (cok([(x, 82), (x + 8, 52), (x + 44, 52), (x + 52, 82)], '#c3ced3', '#4b5a61')
            + daire(x + 26, 47, 6, 'none', '#4b5a61', 2) + yazi(x + 26, 73, f'{kg} kg', 13, KOYU))


g = [cz(78, 100, 242, 100, KK, 5), cok([(160, 102), (142, 124), (178, 124)]), cz(78, 100, 78, 89, KK, 4), cz(242, 100, 242, 89, KK, 4),
     dik(8, 83, 140, 6, KK, KK, 1, 3), dik(172, 83, 140, 6, KK, KK, 1, 3),
     kutular(34, SOL[0]), kutular(194, SAG[0]), agirlik(234, SAG[1])]
cevap = [k for k in range(1, 30) if SOL[0] * k + SOL[1] == SAG[0] * k + SAG[1]]
assert len(cevap) == 1
ekle('Manavdaki terazi dengededir. Kutuların ağırlıkları birbirine eşittir.',
     svg(320, 88, '<g transform="translate(0 -38)">', *g, '</g>'), 'Bir kutu kaç kilogramdır?',
     sayi(4, 5, 6, 8), cevap[0], 'İki yandan 1 kutu al: 2 kutu = 8 kg, 1 kutu = 4 kg', senaryo=True)

# ===== 10 sonucu 20 olan =====
sec = [('(12 − 2) × 3', (12 - 2) * 3), ('12 − 2 × 3', 12 - 2 * 3), ('30 − 20 ÷ 2', 30 - 20 // 2), ('(30 − 20) ÷ 2', (30 - 20) // 2)]
ekle('Dört işlemden yalnız birinin sonucu 20’dir.', '', 'Bu işlem hangisidir?', sec, 20,
     '30 − 20 ÷ 2 = 30 − 10 = 20', sirali=False)

# ===== 11 küp − kare =====
ekle('8 sayısının küpü ve karesi hesaplanıyor.', ifade(f'{p(8, 3)} &nbsp;ve&nbsp; {p(8, 2)}'),
     '8’in küpü, karesinden kaç fazladır?', sayi(8, 56, 64, 448), 8 * 8 * 8 - 8 * 8, '512 − 64 = 448')

# ===== 12 kâğıt katlama (senaryo) =====
kat = [2 ** 1, 2 * 2, 2 * 2 * 2]
g = [dik(6, 8, 92, 62, '#fff'), cz(52, 8, 52, 70, KK, 1.4, True),
     f'<path d="M30 30Q52 6 74 30" fill="none" stroke="{A}" stroke-width="2.2"/><path d="M78 36l-11 -3l8 -8z" fill="{A}"/>']
for i, (k, ad) in enumerate(zip(kat + ['?'], ['1. katlama', '2. katlama', '3. katlama', '5. katlama'])):
    y = 4 + i * 24
    g.append(dik(116, y, 116, 24, ACIK, '#7fb3bd', 1) + dik(232, y, 82, 24, AA if k == '?' else '#fff', '#7fb3bd', 1)
             + yazi(174, y + 17, ad, 13) + yazi(273, y + 17, f'{k} kat', 14))
deger = kat[2]
for _ in range(2):
    deger *= 2
ekle('Deniz bir kâğıdı hep ortadan katlıyor. Her katlamada kat sayısı 2 katına çıkıyor.', svg(320, 102, *g),
     '5. katlamadan sonra kâğıt kaç kat olur?', sayi(10, 16, 32, 64), deger, '2, 4, 8, 16, 32', senaryo=True)

# ===== 13 birleşme: eksik sayı =====
cevap = (16 + 29) + 4 - (16 + 4)
ekle('Aşağıdaki eşitlik, toplamanın özellikleri kullanılarak yazılmıştır.', ifade('(16 + 29) + 4 = (16 + 4) + ▢'),
     '▢ yerine hangi sayı yazılmalıdır?', sayi(16, 29, 45, 49), cevap, 'Sayılar aynı kalır, yalnız grup değişir: ▢ = 29')


# ===== 14 fırın tepsileri (senaryo) =====
def tepsi(x, y, ad, n, renk):
    g = dik(x, y, 148, 84, '#fff', KK, 1.8, 8) + yazi(x + 74, y + 17, ad, 12)
    for i in range(n):
        g += daire(x + 14 + (i % 8) * 17, y + 36 + (i // 8) * 24, 7, renk, A, 2)
    return g


tepsi_say, simit, pogaca = 6, 14, 16
s14 = svg(320, 92, tepsi(6, 4, 'Simit: 14 tane', simit, '#e9b765'), tepsi(166, 4, 'Poğaça: 16 tane', pogaca, '#ffe09a'))
toplam = sum(simit + pogaca for _ in range(tepsi_say))
sec = [('6 × (14 + 16)', 6 * (14 + 16)), ('6 × 14 + 16', 6 * 14 + 16), ('6 + 14 + 16', 6 + 14 + 16), ('(6 + 14) × 16', (6 + 14) * 16)]
ekle('Fırında 6 simit tepsisi ve 6 poğaça tepsisi var. Her tepside şekildeki kadar ürün vardır.', s14,
     'Toplam ürün sayısını hangisi verir?', sec, toplam, '6 × 14 + 6 × 16 = 6 × (14 + 16) = 180', senaryo=True, sirali=False)


# ===== 15 kurallı akış =====
def kural(s):
    return s // 2 if s % 2 == 0 else s + 3


son = 14
for _ in range(3):
    son = kural(son)


def kt(x, y, w, m, dolgu=DOLGU):
    return dik(x, y, w, 30, dolgu, KK, 1.6, 8) + yazi(x + w / 2, y + 20, m, 13)


ok = lambda x, y: f'<path d="M{x} {y}l-5 -8h10z" fill="{KK}"/>'
g = [kt(105, 4, 110, 'Sayı: 14', '#fff'), cz(160, 34, 160, 44), ok(160, 50),
     cok([(160, 50), (240, 74), (160, 98), (80, 74)], AA, A), yazi(160, 79, 'Sayı çift mi?', 13),
     cz(80, 74, 62, 74), cz(62, 74, 62, 104), ok(62, 112), yazi(48, 68, 'Evet', 13, '#12894f'),
     cz(240, 74, 258, 74), cz(258, 74, 258, 104), ok(258, 112), yazi(276, 68, 'Hayır', 13, '#b03030'),
     kt(12, 112, 100, '2’ye böl'), kt(208, 112, 100, '3 ekle')]
ekle('Bu akışta çıkan yeni sayı tekrar başa gönderiliyor.', svg(320, 146, *g),
     '14 ile başlanıp akış 3 kez uygulanırsa son sayı kaç olur?', sayi(5, 7, 10, 13), son, '14 → 7 → 10 → 5')


# ===== 16 birleştirilen masalar (senaryo) =====
def masalar(x, y, n):
    g, say = '', 0
    for i in range(n):
        g += dik(x + i * 30, y, 30, 26, '#e9c891', A, 1.6)
        for cy in (y - 10, y + 36):
            for dx in (8, 22):
                g += daire(x + i * 30 + dx, cy, 6)
                say += 1
    for cx in (x - 10, x + n * 30 + 10):
        g += daire(cx, y + 13, 6)
        say += 1
    return g, say


g, say = '', []
for n, x in ((1, 24), (2, 100), (3, 212)):
    s, c = masalar(x, 22, n)
    say.append(c)
    g += s + yazi(x + n * 15, 84, f'{n} masa', 13)
assert say == [6, 10, 14]
kisi = say[0]
for _ in range(8 - 1):
    kisi += say[1] - say[0]
ekle('Bir lokantada masalar şekildeki gibi yan yana ekleniyor. Her daire bir sandalyedir.', svg(320, 90, g),
     '8 masa yan yana gelirse kaç kişi oturur?', sayi(24, 32, 34, 48), kisi, 'Üstte ve altta 2 × 8, uçlarda 2: 32 + 2 = 34', senaryo=True)

# ===== 17 hesabı paylaşma (senaryo) =====
g = ''
for x in (38, 104):
    g += daire(x, 38, 29, '#f3c46b', A, 3) + ''.join(daire(x + dx, 38 + dy, 5, '#d9534f', '#a33', 1) for dx, dy in ((-12, -10), (12, -6), (-4, 12), (14, 14)))
    g += yazi(x, 90, '90 TL', 13)
for x in (158, 213, 268):
    g += cok([(x, 14), (x + 30, 14), (x + 25, 66), (x + 5, 66)], '#fff') + cok([(x + 3, 30), (x + 27, 30), (x + 25, 66), (x + 5, 66)], '#dff1f4')
    g += yazi(x + 15, 90, '10 TL', 13)
pay = (2 * 90 + 3 * 10) // 3
assert (2 * 90 + 3 * 10) % 3 == 0
ekle('Üç arkadaş 2 pizza ve 3 ayran alıyor. Hesabı eşit paylaşıyorlar.', svg(320, 96, g), 'Her biri kaç TL öder?',
     sayi(60, 70, 100, 210), pay, '(2 × 90 + 3 × 10) ÷ 3 = 210 ÷ 3 = 70', senaryo=True)

# ===== 18 kare ve eşitlik =====
cevap = [k for k in range(1, 50) if k * k + 1 == 50]
assert len(cevap) == 1
ekle('▢ yerine bir doğal sayı yazılacaktır.', ifade(f'{p("▢", 2)} + 1 = 50'), '▢ kaçtır?', sayi(4, 5, 6, 7), cevap[0],
     f'İki yandan 1 çıkar: {p("▢", 2)} = 49, ▢ = 7')

# ===== 19 sözle verilen kural =====
diziler = [[3, 6, 11, 18], [3, 4, 5, 6], [4, 6, 8, 10], [2, 5, 10, 17]]
hedef = [n * n + 2 for n in range(1, 5)]
ekle('Bir örüntünün kuralı: <b>adım sayısının karesinin 2 fazlası.</b>', '', 'İlk dört terim hangisidir?',
     [(', '.join(map(str, d)), d == hedef) for d in diziler], True, '1 + 2, 4 + 2, 9 + 2, 16 + 2 → 3, 6, 11, 18', sirali=False)

# ===== 20 sayı makinesi (tersten) =====
giris = [s for s in range(0, 100) if s * 6 + 4 == 58]
assert len(giris) == 1
g = [yazi(26, 54, '?', 26, A), cz(46, 46, 66, 46, KK, 3), f'<path d="M74 46l-10 -6v12z" fill="{KK}"/>',
     dik(78, 8, 164, 78, ACIK, KK, 2.4, 14), dik(92, 20, 136, 24, '#fff', KK, 1.4, 6), yazi(160, 37, '6 ile çarp', 14),
     dik(92, 52, 136, 24, '#fff', KK, 1.4, 6), yazi(160, 69, '4 ekle', 14),
     cz(246, 46, 266, 46, KK, 3), f'<path d="M274 46l-10 -6v12z" fill="{KK}"/>', yazi(298, 54, '58', 22)]
ekle('Sayı makinesine atılan sayı, içeride sırayla iki işlemden geçiyor.', svg(320, 92, *g),
     'Çıkan sayı 58 ise makineye hangi sayı atılmıştır?', sayi(6, 7, 8, 9), giris[0], '58 − 4 = 54, 54 ÷ 6 = 9')

# ---------- denetim ----------
assert len(SORU) == 20
senaryolu = [i for i, z in enumerate(SORU, 1) if z['senaryo']]
assert 6 <= len(senaryolu) <= 7, senaryolu
anahtar = ''.join(z['harf'] for z in SORU)
assert Counter(anahtar) == Counter(A=5, B=5, C=5, D=5), Counter(anahtar)
assert not any(anahtar[i] == anahtar[i + 1] == anahtar[i + 2] for i in range(18)), anahtar


# ---------- sayfa ----------
def soru(n, z):
    k = 1 if n in (1, 4) else 2 if n in (6, 7, 10, 14, 19) else 4
    return (f'<div class="soru"><span class="no">{n}</span><p>{z["metin"]}</p>{z["sekil"]}<p>{z["sor"]}</p>'
            f'<div class="siklar" style="grid-template-columns:repeat({k},1fr)">'
            + ''.join(f'<div class="sik"><b>{h})</b> {o}</div>' for h, o in zip('ABCD', z['sik'])) + '</div></div>')


KIR = (10, 14)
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
.ok{font-size:15px;letter-spacing:1px}
.ifade{text-align:center;font-size:19px;font-weight:700;color:var(--lacivert);background:var(--mz1);border:1px solid var(--kenar);border-radius:9px;padding:13px 6px;margin:6px 2px 9px 0}
.anahtar{width:calc(100% - 2px)!important}.anahtar th,.anahtar td{border-color:#8fc6cf}
.cozumler{font-size:12.8px;line-height:19px}.cozum{margin-bottom:9px}
body>.serit,body>.bolum,.baslik-kutusu{margin-right:2px}
'''
H = ('<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8">'
     '<meta name="ust-yazi" content="5. Sınıf Matematik • Cebirsel Düşünme"><meta name="tema" content="lgs">'
     f'<meta name="qr" content="https://pdf.mustafaktoriyel.com/k/{PID}/">'
     f'<link rel="stylesheet" href="../sablon.css"><title>Cebirsel Düşünme – Yeni Nesil Test</title><style>{CSS}</style></head><body>'
     '<div class="baslik-kutusu"><img class="logo-tam" src="../logo-tam.png" alt="mustafaktoriyel"><div><h1>5. Sınıf Matematik<br>'
     'Cebirsel Düşünme – Yeni Nesil Test</h1><div class="alt">Eşitlik&nbsp;• İşlem özellikleri&nbsp;• Kare ve küp&nbsp;• '
     'İşlem önceliği&nbsp;• Örüntüler&nbsp;• Algoritmalar</div></div></div>'
     '<div class="bilgi"><span class="a">Adı Soyadı:</span><span class="b">Sınıf:</span><span class="c">No:</span><span class="d">Süre: 40 dk</span></div>'
     '<div class="serit">Bu test <b>20 sorudan</b> oluşmaktadır. Her sorunun yalnızca bir doğru cevabı vardır. '
     'Önce <b>Cebirsel Düşünme Konu Özetini</b> gözden geçirmen önerilir.</div>'
     f'<div class="bolum">İŞLEMLERLE CEBİRSEL DÜŞÜNME <span class="t">(Sorular 1–20)</span></div><div class="sorular">{sorular}</div>'
     f'<div style="break-before:page"></div><div class="bolum">CEVAP ANAHTARI</div>{tablo}'
     f'<div class="bolum">KISA ÇÖZÜMLER</div><div class="cozumler">{cozumler}</div></body></html>')
with open(os.path.join(D, 'test.html'), 'w', encoding='utf-8') as f:
    f.write(H)
print(anahtar, 'senaryolu:', senaryolu)
