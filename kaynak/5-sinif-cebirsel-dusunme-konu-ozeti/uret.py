"""5. Sınıf İşlemlerle Cebirsel Düşünme konu özeti (8 kutu, 8 sayfa). Kullanım: python3 uret.py  ->  konu-ozeti.html"""
import os, sys
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.dont_write_bytecode = True
from ayt_ozet import *

PID = '5-sinif-cebirsel-dusunme-konu-ozeti'
K, KK, KA, A, AA, KOYU, SOLUK = '#007A91', '#00525F', '#c9ecf1', '#a86400', '#ffe6a8', '#222', '#5f7378'


def ff(*x):
    return formul(*[f'<span>{i}</span>' for i in x])


def kosul(m):
    return f'<div class="kural" style="font-size:13px">{m}</div>'


def p(a, n):
    return f'{a}<sup>{n}</sup>'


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
            f'<div style="flex:1;min-height:52px;display:flex;flex-direction:column;margin:0 12px 8px;border:1px dashed #9fc9d1;border-radius:10px;'
            f'background:#fff radial-gradient(#b4d3d9 1px,transparent 1.2px) 0 0/18px 18px"><span style="align-self:flex-start;background:#fff;padding:2px 8px;border-radius:10px;font-size:12px;color:{SOLUK}">İşlem alanın</span></div>')


# ---------- SVG ----------
def svg(w, h, *g):
    return f'<svg class="graf" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{"".join(g)}</svg>'


def yazi(x, y, m, renk=KK, boy=15, hiza='middle'):
    return (f'<text x="{x:g}" y="{y:g}" text-anchor="{hiza}" font-family="DejaVu Sans" font-size="{boy}" '
            f'font-weight="700" fill="{renk}">{m}</text>')


def cz(a, b, c, d, renk=KOYU, kal=1.4):
    return f'<line x1="{a:g}" y1="{b:g}" x2="{c:g}" y2="{d:g}" stroke="{renk}" stroke-width="{kal}" stroke-linecap="round"/>'


def dik(x, y, w, h, dolgu='#fff', renk=KK, kal=1.4, rx=0):
    return (f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{rx}" fill="{dolgu}" '
            f'stroke="{renk}" stroke-width="{kal}"/>')


def daire(x, y, r, dolgu, renk=KK, kal=1.6):
    return f'<circle cx="{x:g}" cy="{y:g}" r="{r}" fill="{dolgu}" stroke="{renk}" stroke-width="{kal}"/>'


def cok(ps, dolgu, renk=KK, kal=1.3):
    return (f'<polygon points="{" ".join(f"{x:g},{y:g}" for x, y in ps)}" fill="{dolgu}" stroke="{renk}" '
            f'stroke-width="{kal}" stroke-linejoin="round"/>')


def okuc(x, y, yon, renk):
    d = {'sag': 'l-9 -5v10z', 'sol': 'l9 -5v10z', 'asagi': 'l-5 -9h10z', 'yukari': 'l-5 9h10z'}[yon]
    return f'<path d="M{x:g} {y:g}{d}" fill="{renk}"/>'


# ================= 1. Eşitliğin korunumu: terazi =================
def terazi(cx, kutu_, sol_top, sag_top):
    """kutu_: sol kefede ▢ kutusu var mı; *_top: kefedeki 1'lik top sayısı."""
    g = [cz(cx - 105, 104, cx + 105, 104, KK, 5), cok([(cx, 107), (cx - 22, 138), (cx + 22, 138)], KA, KK, 2)]
    for yan, adet, kt in ((-1, sol_top, kutu_), (1, sag_top, False)):
        m = cx + yan * 80
        g.append(cz(m, 104, m, 90, KK, 3) + dik(m - 62, 85, 124, 6, KK, KK, 1, 3))
        sol = m - 58
        if kt:
            g.append(dik(sol, 45, 40, 40, AA, A, 2, 5) + yazi(sol + 20, 72, '?', A, 22))
            sol += 46
        sut = 3 if kt else 4
        bas = sol if kt else m - sut * 9.5
        for i in range(adet):
            g.append(daire(bas + 9.5 + (i % sut) * 19, 76 - (i // sut) * 19, 8.6, KA))
    return ''.join(g)


S1 = svg(660, 162, terazi(160, True, 3, 8), terazi(500, True, 0, 5),
         cz(302, 58, 350, 58, A, 2.6), okuc(360, 58, 'sag', A),
         yazi(330, 24, 'iki yandan', A, 14), yazi(330, 42, '3 top al', A, 14),
         yazi(160, 158, '▢ + 3 = 8', KK, 17), yazi(500, 158, '▢ = 5', KK, 17))
assert 8 - 3 == 5 and 5 + 3 == 8
assert 30 - 14 == 16 and 16 + 14 == 30 and 36 // 4 == 9 and 24 - 9 == 15 and 35 // 5 == 7 and (12 + 8) * 3 == 60 and 20 - 6 == 14
B1 = kutu(1, 'Eşitliğin Korunumu', 'Eşitliğin iki yanına aynı işlemi yaparsan eşitlik bozulmaz.',
    S1 + ff('İki yana aynı sayıyı ekle ya da çıkar.')
    + kosul('İki yanı aynı sayıyla çarpabilir ya da bölebilirsin (bu sayı 0 olmaz).'),
    ornek(1, '▢ + 14 = 30 ise ▢ kaçtır?', ['İki yandan 14 çıkar: 30 − 14'], '▢ = 16'),
    ornek(2, '▢ × 4 = 36 ise ▢ kaçtır?', ['İki yanı 4’e böl: 36 ÷ 4'], '▢ = 9'),
    dene('▢ − 9 = 15 ise ▢ kaçtır?', '24') + dene('▢ ÷ 5 = 7 ise ▢ kaçtır?', '35')
    + dene('12 + 8 = 20 eşitliğinin iki yanını 3 ile çarp. İki yan kaç olur?', '60')
    + hata('▢ + 6 = 20 ise ▢ kaçtır?', '26', '14', '6’yı sağa ekleme; iki yandan da 6 çıkar.'))


# ================= 2. Değişme ve birleşme =================
def dizi(x, y, sat, sut, a=26):
    return ''.join(daire(x + j * a, y + i * a, 10, KA if i % 2 == 0 else AA) for i in range(sat) for j in range(sut))


g = [dizi(70, 30, 3, 5), yazi(122, 122, '3 sıra, her sırada 5', SOLUK, 13), yazi(122, 144, '3 × 5 = 15', KK, 17),
     f'<path d="M225 46Q300 4 385 40" fill="none" stroke="{A}" stroke-width="2.6"/>', okuc(394, 46, 'sag', A),
     yazi(306, 50, 'yan çevir', A, 14),
     ''.join(daire(438 + i * 26, 18 + j * 26, 10, KA if i % 2 == 0 else AA) for i in range(3) for j in range(5)),
     yazi(570, 62, '5 × 3 = 15', KK, 17), yazi(570, 84, '5 sıra, 3’er', SOLUK, 13),
     cz(30, 160, 630, 160, '#a9d6de')]


def boncuk(x, y, parantez):
    renk = [KA] * 3 + [AA] * 4 + ['#fff'] * 2
    xs = [x + i * 23 + (8 if i >= 3 else 0) + (8 if i >= 7 else 0) for i in range(9)]
    s = ''.join(daire(a, y, 10, r) for a, r in zip(xs, renk))
    i, j = parantez
    s += dik(xs[i] - 14, y - 16, xs[j] - xs[i] + 28, 32, 'none', A, 2.4, 14)
    return s


g += [boncuk(36, 196, (0, 6)), yazi(146, 236, '(3 + 4) + 2 = 9', KK, 17), yazi(330, 202, '=', KK, 24),
      boncuk(404, 196, (3, 8)), yazi(514, 236, '3 + (4 + 2) = 9', KK, 17)]
S2 = svg(660, 244, *g)
assert 3 * 5 == 5 * 3 == 15 and (3 + 4) + 2 == 3 + (4 + 2) == 9
assert 37 + 48 + 63 == (37 + 63) + 48 == 148 and 2 * 29 * 5 == 290 and 75 + 19 + 25 == 119 and 4 * 17 * 25 == 1700 and 9 * 6 == 6 * 9
assert (20 - 8) - 3 == 9 and 20 - (8 - 3) == 15
B2 = kutu(2, 'Değişme ve Birleşme Özelliği', 'Toplamada ve çarpmada sayıların yerini ya da grubunu değiştirirsen sonuç aynı kalır.',
    S2 + ff('Değişme: yerler değişir', 'Birleşme: parantez yer değiştirir'),
    ornek(1, '37 + 48 + 63 işlemini kolay yoldan yap.', ['(37 + 63) + 48 = 100 + 48'], '148'),
    ornek(2, '2 × 29 × 5 işlemini kolay yoldan yap.', ['(2 × 5) × 29 = 10 × 29'], '290'),
    dene('75 + 19 + 25 işleminin sonucu kaçtır?', '119') + dene('4 × 17 × 25 işleminin sonucu kaçtır?', '1700')
    + dene('9 × 6 = 6 × ▢ ise ▢ kaçtır?', '9')
    + hata('(20 − 8) − 3 ile 20 − (8 − 3) aynı mıdır?', 'Aynı', 'Farklı: 9 ve 15', 'Çıkarma ve bölmede bu özellikler yoktur.'))


# ================= 3. Dağılma özelliği: kareli alan modeli =================
def izgara(x0, y0, sat, sut, h, renk):
    return ''.join(dik(x0 + j * h, y0 + i * h, h, h, renk(j), '#5ba3b0', .9) for i in range(sat) for j in range(sut))


h = 22
g = [yazi(143, 20, '4 × (10 + 3)', KK, 18), izgara(0, 36, 4, 13, h, lambda j: KA if j < 10 else AA),
     cz(10 * h, 30, 10 * h, 130, A, 3), yazi(110, 146, '4 × 10 = 40', K, 15), yazi(253, 146, '4 × 3', A, 14),
     yazi(253, 164, '= 12', A, 14), yazi(143, 194, '40 + 12 = 52', KK, 18)]
x0 = 420
g += [yazi(x0 + 110, 20, '4 × (10 − 2)', KK, 18), izgara(x0, 36, 4, 10, h, lambda j: KA if j < 8 else '#eee')]
for i in range(4):
    for j in (8, 9):
        g.append(cz(x0 + j * h + 4, 40 + i * h, x0 + j * h + h - 4, 36 + i * h + h - 4, '#b03030', 2))
g += [yazi(x0 + 88, 146, 'kalan: 4 × 8', K, 15), yazi(x0 + 198, 146, 'silinen', '#b03030', 13), yazi(x0 + 198, 164, '4 × 2', '#b03030', 13),
      yazi(x0 + 110, 194, '40 − 8 = 32', KK, 18), cz(353, 20, 353, 195, '#a9d6de')]
S3 = svg(660, 202, *g)
assert 4 * (10 + 3) == 40 + 12 == 52 and 4 * (10 - 2) == 40 - 8 == 32
assert 6 * 104 == 624 and 7 * 99 == 693 and 8 * 52 == 416 and 5 * 98 == 490 and 9 * 14 + 9 * 6 == 180 and 5 * (20 + 3) == 115
B3 = kutu(3, 'Dağılma Özelliği', 'Parantezde toplama ya da çıkarma varsa dışarıdaki sayıyı içerideki iki sayıyla ayrı ayrı çarp.',
    S3 + ff('4 × (10 + 3) = 4 × 10 + 4 × 3', '4 × (10 − 2) = 4 × 10 − 4 × 2'),
    ornek(1, '6 × 104 işlemini zihinden yap.', ['6 × (100 + 4) = 600 + 24'], '624'),
    ornek(2, '7 × 99 işlemini zihinden yap.', ['7 × (100 − 1) = 700 − 7'], '693'),
    dene('8 × 52 işleminin sonucu kaçtır?', '416') + dene('5 × 98 işleminin sonucu kaçtır?', '490')
    + dene('9 × 14 + 9 × 6 işleminin sonucu kaçtır?', '180')
    + hata('5 × (20 + 3) kaçtır?', '103', '115', '5 sayısı hem 20 hem de 3 ile çarpılır.'))


# ================= 4. Kare ve küp =================
g = [yazi(150, 22, '4 sıra, her sırada 4 kare', SOLUK, 13)]
g += [dik(70 + j * 40, 34 + i * 40, 40, 40, KA if (i + j) % 2 == 0 else AA, KK, 1.3) for i in range(4) for j in range(4)]
g += [yazi(150, 224, '4 × 4 = 16', KK, 19), yazi(150, 250, 'dördün karesi', K, 14)]


def kup(x, y, n, a, d):
    """(x, y): ön yüzün sol üst köşesi; n×n×n birim küp."""
    s = n * a
    dx, dy = n * d, n * d * .7
    o = [cok([(x, y), (x + dx, y - dy), (x + s + dx, y - dy), (x + s, y)], '#ecf9fb'),
         cok([(x + s, y), (x + s + dx, y - dy), (x + s + dx, y + s - dy), (x + s, y + s)], '#9fd3dc'),
         dik(x, y, s, s, KA)]
    for i in range(1, n):
        o += [cz(x + i * a, y, x + i * a, y + s, KK, 1.3), cz(x, y + i * a, x + s, y + i * a, KK, 1.3),
              cz(x + i * a, y, x + i * a + dx, y - dy, KK, 1.3), cz(x + i * d, y - i * d * .7, x + s + i * d, y - i * d * .7, KK, 1.3),
              cz(x + s, y + i * a, x + s + dx, y + i * a - dy, KK, 1.3), cz(x + s + i * d, y - i * d * .7, x + s + i * d, y + s - i * d * .7, KK, 1.3)]
    return ''.join(o)


g += [yazi(500, 22, '3 kat, her katta 9 küp', SOLUK, 13), kup(420, 80, 3, 40, 16),
      yazi(500, 224, '3 × 3 × 3 = 27', KK, 19), yazi(500, 250, 'üçün küpü', K, 14), cz(325, 20, 325, 250, '#a9d6de')]
S4 = svg(660, 258, *g)
assert 4 ** 2 == 16 and 3 ** 3 == 27 and 7 ** 2 == 49 and 5 ** 3 == 125 and 9 ** 2 == 81 and 4 ** 3 == 64 and 6 ** 2 == 36
B4 = kutu(4, 'Bir Sayının Karesi ve Küpü', 'Kare: sayıyı 2 kez yazıp çarp. Küp: sayıyı 3 kez yazıp çarp.',
    S4 + ff(f'{p(4, 2)} = 4 × 4', f'{p(3, 3)} = 3 × 3 × 3') + kosul('Sağ üstteki küçük 2 ya da 3, sayının kaç kez çarpılacağını söyler.'),
    ornek(1, f'{p(7, 2)} kaçtır?', ['7 × 7'], '49'),
    ornek(2, f'{p(5, 3)} kaçtır?', ['5 × 5 × 5 = 25 × 5'], '125'),
    dene(f'{p(9, 2)} kaçtır?', '81') + dene(f'{p(4, 3)} kaçtır?', '64') + dene('Karesi 36 olan doğal sayı kaçtır?', '6')
    + hata(f'{p(6, 2)} kaçtır?', '12', '36', f'{p(6, 2)}, 6 × 2 değil 6 × 6 demektir.'))


# ================= 5. İşlem önceliği: basamaklar ve adım adım çözüm =================
g = [yazi(130, 20, 'Sıra', KK, 16)]
for i, (no, ad) in enumerate([(1, 'Parantez ( )'), (2, 'Kare ve küp'), (3, 'Çarpma, bölme  × ÷'), (4, 'Toplama, çıkarma  + −')]):
    x, y = 8 + i * 22, 34 + i * 56
    g.append(dik(x, y, 250, 46, KA if i % 2 == 0 else '#ecf9fb', KK, 1.6, 9) + daire(x + 24, y + 23, 14, KK, KK)
             + yazi(x + 24, y + 29, str(no), '#fff', 16) + yazi(x + 140, y + 28, ad, KK, 13.5))
satirlar = [('30 − 2 × (1 + 2)²', 'parantez'), ('30 − 2 × 3²', 'kare'), ('30 − 2 × 9', 'çarpma'), ('30 − 18', 'çıkarma'), ('12', '')]
for i, (m, ne) in enumerate(satirlar):
    y = 46 + i * 47
    g.append(dik(352, y - 24, 190, 34, AA if not ne else '#fff', A if not ne else '#b4dde4', 1.5, 8) + yazi(447, y - 1, m, KK, 18))
    if ne:
        g.append(cz(447, y + 11, 447, y + 17, A, 2) + okuc(447, y + 23, 'asagi', A) + yazi(556, y - 1, ne, A, 14, 'start'))
S5 = svg(660, 258, *g)
assert 30 - 2 * (1 + 2) ** 2 == 12 and 18 - 12 // 4 + 5 == 20 and (7 + 3) * 2 ** 3 - 30 == 50
assert 4 + 6 * 5 == 34 and 40 // 8 * 5 == 25 and 5 ** 2 - (9 - 4) * 3 == 10 and 20 - 8 + 5 == 17
B5 = kutu(5, 'İşlem Önceliği', 'Birden çok işlem varsa şu sırayı izle. Aynı sıradakiler soldan sağa yapılır.', S5,
    ornek(1, '18 − 12 ÷ 4 + 5 kaçtır?', ['18 − 3 + 5 = 15 + 5'], '20'),
    ornek(2, f'(7 + 3) × {p(2, 3)} − 30 kaçtır?', ['10 × 8 − 30 = 80 − 30'], '50'),
    dene('4 + 6 × 5 kaçtır?', '34') + dene('40 ÷ 8 × 5 kaçtır?', '25') + dene(f'{p(5, 2)} − (9 − 4) × 3 kaçtır?', '10')
    + hata('20 − 8 + 5 kaçtır?', '7', '17', 'Toplama ve çıkarma aynı sıradadır: soldan başla.'))


# ================= 6. Sayı örüntüleri: sıçramalar =================
def sicra(y, sayilar, etiket, renk):
    g = []
    for i, s in enumerate(sayilar):
        x = 70 + i * 130
        g.append(daire(x, y, 26, KA if renk == K else AA, renk, 2) + yazi(x, y + 7, str(s), KK, 19))
        if i < len(sayilar) - 1:
            g.append(f'<path d="M{x+14} {y-28}Q{x+65} {y-62} {x+116} {y-28}" fill="none" stroke="{renk}" stroke-width="2.4"/>'
                     + f'<path d="M{x+118} {y-26}l-12 -2l7 -10z" fill="{renk}"/>' + yazi(x + 65, y - 52, etiket, renk, 16))
    return ''.join(g)


S6 = svg(660, 214, sicra(72, [4, 7, 10, 13, 16], '+ 3', K), sicra(180, [2, 6, 18, 54, 162], '× 3', A))
assert all(b - a == 3 for a, b in zip([4, 7, 10, 13], [7, 10, 13, 16])) and all(b == 3 * a for a, b in zip([2, 6, 18, 54], [6, 18, 54, 162]))
assert [3 * n + 1 for n in range(1, 6)] == [4, 7, 10, 13, 16]
assert 27 - 6 == 21 and 5 * 10 + 2 == 52 and 21 + 5 == 26 and 24 * 2 == 48 and 8 ** 2 == 64
B6 = kutu(6, 'Sayı Örüntüleri', 'Bir kurala göre dizilen sayılar örüntü oluşturur. Her sayıya “terim” denir.',
    S6 + ff('Üstteki kural: adım sayısının 3 katının 1 fazlası')
    + kosul('1. adım: 3 × 1 + 1 = 4 &nbsp;•&nbsp; 2. adım: 3 × 2 + 1 = 7 &nbsp;•&nbsp; 5. adım: 3 × 5 + 1 = 16'),
    ornek(1, '45, 39, 33, 27, ▢ örüntüsünde ▢ kaçtır?', ['Her adımda 6 azalıyor: 27 − 6'], '21'),
    ornek(2, 'Kural: adım sayısının 5 katının 2 fazlası. 10. terim kaçtır?', ['5 × 10 + 2'], '52'),
    dene('6, 11, 16, 21, ▢ örüntüsünde ▢ kaçtır?', '26') + dene('3, 6, 12, 24, ▢ örüntüsünde ▢ kaçtır?', '48')
    + dene('Kural: adım sayısının karesi. 8. terim kaçtır?', '64')
    + hata('1, 4, 16, ▢ örüntüsünde ▢ kaçtır?', '19', '64', 'Kural + 3 olsaydı 4’ten sonra 7 gelirdi. Kural × 4’tür.'))


# ================= 7. Şekil örüntüleri: kibrit çubukları =================
def kareler(x, y, n, a=46):
    g = []
    cubuk = lambda x1, y1, x2, y2, r: (cz(x1 + (x2 - x1) * .08, y1 + (y2 - y1) * .08, x2 - (x2 - x1) * .08, y2 - (y2 - y1) * .08, r, 5.5)
                                        + daire(x1 + (x2 - x1) * .1, y1 + (y2 - y1) * .1, 4.4, '#b03030', '#b03030', 1))
    say = 1
    g.append(cubuk(x, y + a, x, y, K))
    for i in range(n):
        r = A if i == n - 1 and n > 1 else K
        l = x + i * a
        for c in ((l, y, l + a, y), (l + a, y + a, l, y + a), (l + a, y, l + a, y + a)):
            g.append(cubuk(*c, r))
            say += 1
    assert say == 3 * n + 1
    return ''.join(g)


g = []
for n, x in ((1, 30), (2, 170), (3, 388)):
    g.append(kareler(x, 16, n))
    g.append(yazi(x + n * 23, 90, f'{n}. adım', SOLUK, 13) + yazi(x + n * 23, 112, f'{3*n+1} çubuk', KK, 17))
g.append(yazi(330, 146, '4 = 1 + 3 &#160;&#160;&#160; 7 = 1 + 3 + 3 &#160;&#160;&#160; 10 = 1 + 3 + 3 + 3', K, 15))
S7 = svg(660, 156, *g)
assert 3 * 10 + 1 == 31 and 7 ** 2 == 49 and 2 * 6 + 1 == 13 and 6 + 2 * 5 == 16 and 2 * 12 + 3 == 27
B7 = kutu(7, 'Şekil Örüntüleri', 'Her adımda neyin aynı kaldığına, neyin arttığına bak.',
    S7 + ff('Çubuk sayısı: adım sayısının 3 katının 1 fazlası'),
    ornek(1, 'Yukarıdaki örüntünün 10. adımında kaç çubuk olur?', ['3 × 10 + 1'], '31'),
    ornek(2, 'Noktalar kare diziliyor: 1, 4, 9, … 7. adımda kaç nokta olur?', ['Adım sayısının karesi: 7 × 7'], '49'),
    dene('Yan yana üçgenler 3, 5, 7, … çubukla yapılıyor. 6. adımda kaç çubuk olur?', '13')
    + dene('Daire sayıları 6, 8, 10, … diye gidiyor. 6. adımda kaç daire olur?', '16')
    + dene('Kural: adım sayısının 2 katının 3 fazlası. 12. adımda kaç kare olur?', '27')
    + hata('Çubuk örüntüsünde 10. adım kaç çubuktur?', '40', '31', 'Komşu kareler bir çubuğu paylaşır; 10 × 4 olmaz.'))


# ================= 8. Algoritmalar: akış şeması =================
def kut(x, y, w, m, dolgu=KA, rx=8, boy=14):
    return dik(x, y, w, 36, dolgu, KK, 1.6, rx) + yazi(x + w / 2, y + 23, m, KK, boy)


def asagi(x, y1, y2):
    return cz(x, y1, x, y2 - 7, KK, 2) + okuc(x, y2, 'asagi', KK)


g = [kut(100, 4, 180, 'Başla: sayı 3', '#fff', 18), asagi(190, 40, 62), kut(100, 62, 180, 'Sayıyı 2 ile çarp'),
     asagi(190, 98, 122), cok([(190, 122), (300, 152), (190, 182), (80, 152)], AA, A, 1.8), yazi(190, 157, '50’den büyük mü?', KK, 13),
     cz(80, 152, 36, 152, KK, 2), cz(36, 152, 36, 80, KK, 2), cz(36, 80, 92, 80, KK, 2), okuc(100, 80, 'sag', KK),
     yazi(65, 144, 'Hayır', '#b03030', 13), asagi(190, 182, 208), yazi(216, 200, 'Evet', '#12894f', 13),
     kut(100, 208, 180, 'Sayıyı yaz', '#fff', 18)]
g.append(yazi(500, 18, 'Adım adım izle', KK, 16))
izler = [(3, 6, 'Hayır'), (6, 12, 'Hayır'), (12, 24, 'Hayır'), (24, 48, 'Hayır'), (48, 96, 'Evet')]
for j, b in enumerate(['sayı', '× 2', '50’den büyük mü?']):
    x, w = [(375, 60), (435, 60), (495, 150)][j]
    g.append(dik(x, 30, w, 30, KK, KK, 1) + yazi(x + w / 2, 50, b, '#fff', 13))
    for i, sat in enumerate(izler):
        assert sat[1] == sat[0] * 2 and (sat[2] == 'Evet') == (sat[1] > 50)
        g.append(dik(x, 60 + i * 30, w, 30, AA if i == 4 else '#fff', '#a9d6de', 1.2) + yazi(x + w / 2, 80 + i * 30, str(sat[j]), KK, 14))
g.append(yazi(510, 232, 'Yazılan sayı: 96', A, 17))
S8 = svg(660, 250, *g)
assert (4 + 8) * 3 == 36 and [100 - 30 * i for i in range(4)] == [100, 70, 40, 10] and 7 ** 2 - 9 == 40 and (12 // 4) ** 3 == 27
s = 1
while s <= 50:
    s *= 3
assert s == 81 and (5 + 2) * 3 == 21
B8 = kutu(8, 'Algoritmalar', 'Algoritma, bir işi bitirmek için sırayla uygulanan komutlardır.', S8,
    ornek(1, 'Sayıyı al, 8 ekle, sonucu 3 ile çarp. Sayı 4 ise sonuç kaç olur?', ['4 + 8 = 12, sonra 12 × 3'], '36'),
    ornek(2, '100’den başla. Sayı 20’den küçük olana kadar 30 çıkar. Son sayı kaçtır?', ['100 → 70 → 40 → 10'], '10'),
    dene('7’yi al, karesini al, 9 çıkar. Sonuç kaçtır?', '40') + dene('12’yi al, 4’e böl, sonucun küpünü al. Sonuç kaçtır?', '27')
    + dene('1’den başla, sayı 50’yi geçene kadar 3 ile çarp. Son sayı kaçtır?', '81')
    + hata('5’i al, 2 ekle, sonra 3 ile çarp.', '11', '21', 'Komutlar yazıldığı sırayla yapılır: (5 + 2) × 3.'))

yaz(D, PID, 'Cebirsel Düşünme', 'Cebirsel Düşünme – Konu Özeti',
    ['Eşitlik', 'İşlem özellikleri', 'Kare ve küp', 'İşlem önceliği', 'Örüntüler', 'Algoritmalar'],
    '', 'İŞLEMLERLE CEBİRSEL DÜŞÜNME', [[B1], [B2], [B3], [B4], [B5], [B6], [B7], [B8]], ders='5. Sınıf Matematik', tema='lgs')
