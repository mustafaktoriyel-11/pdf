"""7. Sınıf Cisimlerin Görünümü; Dikdörtgenler Prizmasının Alanı ve Hacmi konu özeti (10 kutu, 10 sayfa).
Kullanım: python3 uret.py  ->  konu-ozeti.html"""
import os, sys
from fractions import Fraction as Q
from itertools import combinations_with_replacement, product
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.path.insert(0, D)
sys.dont_write_bytecode = True
from ayt_ozet import kutu, ornek, formul, yaz, YOK, VAR
from ciz import *

PID = '7-sinif-geometrik-nicelikler-1-konu-ozeti'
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
            + f'<div style="flex:1;min-height:46px;display:flex;flex-direction:column;margin:0 12px 8px;border:1px dashed #9fc9d1;border-radius:10px;'
              f'background:#fff radial-gradient(#b4d3d9 1px,transparent 1.2px) 0 0/18px 18px"><span style="align-self:flex-start;background:#fff;padding:2px 8px;border-radius:10px;font-size:12px;color:{SOLUK}">İşlem alanın</span></div>')


def ff(*x):
    return formul(*[f'<span>{i}</span>' for i in x])


def not_(m):
    return f'<div class="kural" style="font-size:12.8px">{m}</div>'


def sayi(n):
    return f'{n:,}'.replace(',', '\u00a0')


def alan(a, b, c):
    return 2 * (a * b + a * c + b * c)


def prizmalar(n):
    return [t for t in combinations_with_replacement(range(1, n + 1), 3) if t[0] * t[1] * t[2] == n]


# ===== 1. Görünümler =====
H1 = [[3, 1, 2], [2, 1, 1], [1, 0, 0]]
assert onden(H1) == [3, 1, 2] and sagdan(H1) == [1, 2, 3] and kup_sayisi(H1) == 11
w, h, ic = yapi(H1, 34, etiket=True)
g = [grup(0, 6, ic)]
for x, ad, (vw, vh, vi) in ((272, 'Önden', sutunlar(onden(H1), 24, 3)), (376, 'Sağdan', sutunlar(sagdan(H1), 24, 3)),
                            (480, 'Üstten', plan(ustten(H1), 24, bos=True))):
    g.append(grup(x, 62, vi) + yazi(x + vw / 2, 46, ad, 15))
g.append(yazi(480 + 37, 154, '↑ ön', 12, A))
S1 = svg(560, max(h + 12, 170), *g)
ilk = kup_sayisi(H1)
B1 = kutu(1, 'Küp Yapılarının Görünümü',
    'Bir yapıya önden, yandan ve üstten bakınca gördüğün kareleri düz bir resim olarak çizersin.',
    S1 + not_('Birim küp: her kenarı 1 birim olan küp. Arka arkaya duran küpler görünümde tek kare gibi görünür.'),
    ornek(1, 'Yukarıdaki yapıda kaç birim küp vardır?', ['Sütunlar: 3 + 1 + 2 + 2 + 1 + 1 + 1'], f'{ilk} küp'),
    ornek(2, 'Yukarıdaki yapının önden görünümünde kaç kare vardır?', ['Soldan sağa: 3 + 1 + 2'], f'{sum(onden(H1))} kare'),
    dene('Yan yana 3 küp var; ortadakinin üstüne 1 küp daha konuyor. Önden görünümde kaç kare olur?', sum(onden([[1, 2, 1]])))
    + dene('Aynı yapının üstten görünümünde kaç kare olur?', sum(map(sum, ustten([[1, 2, 1]]))))
    + dene('Üst üste 4 küpten oluşan bir kulenin üstten görünümü kaç karedir?', sum(map(sum, ustten([[4]]))))
    + hata('Yukarıdaki yapının üstten görünümündeki kare sayısı', f'{ilk}', f'{sum(map(sum, ustten(H1)))}', 'Üstten bakınca yükseklik görünmez; yalnız taban karelerini sayarsın.'))

# ===== 2. Görünümlerden yapı kurma =====
H2 = [[2, 3, 1], [1, 2, 0]]
assert onden(H2) == [2, 3, 1] and sagdan(H2) == [2, 3] and kup_sayisi(H2) == 9
g = []
for x, ad, (vw, vh, vi) in ((6, '1) Üstten', plan(ustten(H2), 30, bos=True)), (130, '2) Önden', sutunlar(onden(H2), 30, 3)),
                            (250, '3) Sağdan', sutunlar(sagdan(H2), 30, 3))):
    g.append(yazi(x + vw / 2, 18, ad, 14) + grup(x, 30 + (92 - vh), vi))
g.append(ok(336, 78, 366, 78))
vw, vh, vi = plan(H2, 34, sayi=True, bos=True)
g.append(yazi(380 + vw / 2, 18, '4) Kat planı', 14) + grup(380, 46, vi) + yazi(380 + vw / 2, 132, '↑ ön', 12, A))
w, h, ic = yapi(H2, 30)
g.append(ok(494, 78, 524, 78) + yazi(532 + w / 2, 18, '5) Yapı', 14) + grup(532, 34, ic))
S2 = svg(532 + w + 4, max(140, 36 + h), *g)


def yapilar(ust, on):
    secenek = [range(1, on[c] + 1) if ust[r][c] else [0] for r in range(len(ust)) for c in range(len(ust[0]))]
    n = len(ust[0])
    hepsi = [[list(p[i:i + n]) for i in range(0, len(p), n)] for p in product(*secenek)]
    return [H for H in hepsi if onden(H) == on]


y22 = yapilar([[1, 1], [1, 1]], [2, 1])
en_az, en_cok = min(map(kup_sayisi, y22)), max(map(kup_sayisi, y22))
assert (en_az, en_cok) == (5, 6)
B2 = kutu(2, 'Görünümlerden Yapı Kurma',
    'Üstten görünüm küplerin yerini, önden ve yandan görünüm her sıranın en büyük yüksekliğini verir.',
    S2 + not_('Kat planı: üstten görünümdeki her kareye, o yerdeki küp sayısını yazmaktır.'),
    ornek(1, 'Kat planında ön sırada 2 ve 1, arka sırada 3 ve 1 yazıyor. Kaç küp gerekir?', ['2 + 1 + 3 + 1'], f'{2+1+3+1} küp'),
    ornek(2, 'Üstten görünüm 2×2 dolu kare; önden görünümün sol sütunu 2, sağ sütunu 1 kare. En çok kaç küp olur?', ['Sol: 2 + 2 &nbsp; Sağ: 1 + 1'], f'{en_cok} küp'),
    dene('Örnek 2’deki yapı en az kaç küple kurulabilir?', en_az)
    + dene('Kat planında yan yana 4, 1 ve 2 yazıyor (tek sıra). Önden görünümde kaç kare olur?', sum(onden([[4, 1, 2]])))
    + dene('Aynı yapıya sağdan bakılırsa kaç kare görünür?', sum(sagdan([[4, 1, 2]])))
    + hata('Görünümleri aynı olan yapılar', 'Hep tek yapıdır.', 'Farklı olabilir.', 'Örnek 2’de 5 ve 6 küplü yapılar, üstten ve önden aynı görünür.'))


# ===== 3. Prizma ve açınım =====
def yuzlu_acinim(x, y, a, b, c, yazilar, renkler=(DOLGU, '#fff', AA)):
    """a: genişlik, b: derinlik, c: yükseklik (piksel). Yüz sırası: arka, üst/kapak ... (ad, x, y, w, h, renk)."""
    on, taban, yan = renkler
    yuz = [('Üst', x + b, y, a, b, taban), ('Arka', x + b, y + b, a, c, on), ('Alt', x + b, y + b + c, a, b, taban),
           ('Ön', x + b, y + 2 * b + c, a, c, on), ('Sol', x, y + b, b, c, yan), ('Sağ', x + b + a, y + b, b, c, yan)]
    return ''.join(dik(px, py, pw, ph, r) + yazi(px + pw / 2, py + ph / 2 + 5, yazilar.get(ad, ad), 13)
                   for ad, px, py, pw, ph, r in yuz)


w, h, ic = prizma(150, 76, 62)
g = [grup(20, 62, ic), yazi(96, 62 + h - 26, 'Ön', 14), yazi(115, 62 + 29, 'Üst', 13),
     yazi(199, 62 + 57, 'Sağ', 12), yazi(120, 200, '6 yüz • 12 ayrıt • 8 köşe', 13, SOLUK), ok(258, 108, 316, 108),
     yazi(287, 96, 'açınımı', 12, A)]
g.append(yuzlu_acinim(350, 4, 110, 44, 60, {}))
S3 = svg(560, 4 + 2 * 44 + 2 * 60 + 8, *g)
w, h, ic = acinim([(1, 0), (0, 1), (1, 1), (2, 1), (1, 2), (1, 3)], 25)
harfler = {(1, 0): 'A', (0, 1): 'B', (1, 1): 'C', (2, 1): 'D', (1, 2): 'E', (1, 3): 'F'}
hac = svg(w, h, ic, ''.join(yazi(1 + c * 25 + 12.5, 1 + r * 25 + 18, m, 13) for (c, r), m in harfler.items()))
assert kup_olur(list(harfler))
B3 = kutu(3, 'Dikdörtgenler Prizması ve Açınımı',
    'Prizmanın yüzlerini ayrıtlarından açıp düzleme yayarsan açınımı elde edersin; karşılıklı yüzler eştir.',
    S3 + not_('Ayrıt: iki yüzün birleştiği kenar. Eş: üst üste tam oturan. Küp, bütün yüzleri kare olan prizmadır.'),
    ornek(1, 'Yukarıdaki prizmada “Üst” yüze eş olan yüz hangisidir?', ['Üstün karşısındaki yüz'], 'Alt yüz'),
    ornek(2, 'Bir küpün açınımında kaç kare bulunur?', ['Küpün 6 yüzü de karedir.'], '6 eş kare'),
    dene('Dikdörtgenler prizmasının kaç çift karşılıklı yüzü vardır?', 3)
    + dene('Açınımda “Sol” yüzün karşısındaki yüz hangisidir?', 'Sağ')
    + dene(f'<span style="display:inline-flex;align-items:center;gap:14px">{hac}<span>Bu açınım küp yapılırsa A’nın karşısına hangi harf gelir?</span></span>', 'E')
    + hata('Küp açınımında karşılıklı yüzler', 'yan yana iki kare', 'aynı sırada, arada bir kare olan iki kare', 'Kenarı ortak olan iki kare katlanınca komşu yüz olur.'))


# ===== 4. Yüzey alanı =====
a, b, c, u = 5, 2, 3, 26
assert alan(5, 2, 3) == 62
g = [yuzlu_acinim(170, 6, a * u, b * u, c * u, {'Üst': '5×2 = 10', 'Alt': '5×2 = 10', 'Ön': '5×3 = 15', 'Arka': '5×3 = 15',
                                                'Sol': '6', 'Sağ': '6'})]
H4 = 6 + 2 * b * u + 2 * c * u
g.append(yazi(170 + b * u + a * u / 2, H4 + 18, '5 cm', 13, KOYU))
g.append(yazi(170 + b * u - 6, 6 + b * u / 2 + 5, '2 cm', 13, KOYU, 'end'))
g.append(yazi(170 + 2 * b * u + a * u + 8, 6 + b * u + c * u / 2 + 5, '3 cm', 13, KOYU, 'start'))
g.append(yazi(60, 40, 'Sol = Sağ =', 12, A) + yazi(60, 58, '2 × 3 = 6', 14, A))
S4 = svg(520, H4 + 24, *g)
B4 = kutu(4, 'Yüzey Alanı', 'Yüzey alanı, 6 yüzün alanlarının toplamıdır. Eş yüzler ikişer ikişer gelir.',
    S4 + ff('15 + 15 + 10 + 10 + 6 + 6 = 62 cm²') + not_('Ayrıtları a, b, c ise: 2×(a×b + a×c + b×c) &nbsp; • &nbsp; Küpte: 6×a×a'),
    ornek(1, 'Ayrıtları 4 cm, 4 cm ve 1 cm olan prizmanın yüzey alanı kaçtır?', ['2×(16 + 4 + 4)'], f'{alan(4,4,1)} cm²'),
    ornek(2, 'Ayrıtı 3 cm olan küpün yüzey alanı kaçtır?', ['Bir yüz 3×3 = 9', '6 × 9'], f'{alan(3,3,3)} cm²'),
    dene('Ayrıtları 6 cm, 2 cm ve 1 cm olan prizmanın yüzey alanı kaç cm²’dir?', alan(6, 2, 1))
    + dene('Ayrıtı 10 cm olan küpün yüzey alanı kaç cm²’dir?', alan(10, 10, 10))
    + dene('Ayrıtları 5 cm, 5 cm, 2 cm olan prizmanın yüzey alanı kaç cm²’dir?', alan(5, 5, 2))
    + hata('5 cm, 2 cm, 3 cm’lik prizmanın yüzey alanı', f'{5*2+5*3+2*3} cm²', f'{alan(5,2,3)} cm²', 'Görünmeyen üç yüzü de eklemelisin.'))

# ===== 5. Hacim: doldurma =====
g = []
x = 30
for ad, alt, (nx, ny, nz) in (('1 birim küp', '1', (1, 1, 1)), ('1 sıra', '4', (4, 1, 1)), ('1 katman', '3 × 4 = 12', (4, 3, 1)),
                              ('2 katman', '2 × 12 = 24', (4, 3, 2))):
    w, h, ic = yapi([[nz] * nx for _ in range(ny)], 28)
    g.append(yazi(x + w / 2, 18, ad, 14) + grup(x, 124 - h, ic) + yazi(x + w / 2, 146, alt, 15, K))
    if nz != 2:
        g.append(ok(x + w + 3, 104, x + w + 19, 104))
    x += w + 24
assert 4 * 3 * 2 == 24
S5 = svg(x - 16, 152, *g)
B5 = kutu(5, 'Hacim: İçini Doldurma', 'Hacim, bir cismin boşluk bırakmadan kaç birim küple dolduğunu söyler.',
    S5 + not_('Ayrıtı 1 cm olan küpün hacmi 1 santimetreküptür (1 cm³).'),
    ornek(1, 'Bir sırada 5 küp, bir katmanda 2 sıra, toplam 3 katman var. Kaç küp kullanılmıştır?', ['5 × 2 = 10 (bir katman)', '10 × 3'], f'{5*2*3} küp'),
    ornek(2, 'Ayrıtı 1 cm olan 40 küple doldurulan kutunun hacmi nedir?', ['Her küp 1 cm³'], '40 cm³'),
    dene('Bir katmanında 15 birim küp olan 4 katmanlı prizmada kaç küp vardır?', 15 * 4)
    + dene('Tek katmanda 6 sıra, her sırada 7 birim küp var. Kaç küp eder?', 6 * 7)
    + dene('48 birim küp, her katmanda 16 küp olacak şekilde diziliyor. Kaç katman olur?', 48 // 16)
    + hata('Ayrıtı 3 birim olan küpte birim küp sayısı', f'{27-1}', f'{3**3}', 'Dışarıdan görünmeyen ortadaki küp de hacme katılır.'))

# ===== 6. Taban alanı × yükseklik =====
g = []
for k in range(5):
    w, h, ic = prizma(168, 74, 16, yuz=(DOLGU if k % 2 else AA, ACIK, YAN))
    g.append(grup(96, 14 + (4 - k) * 29, ic))
    g.append(yazi(96 + w + 10, 14 + (4 - k) * 29 + 52, f'{k+1} kat: {24*(k+1)}', 13, K, 'start'))
g.append(cz(80, 55, 80, 187, KOYU, 1.2) + cz(74, 55, 86, 55, KOYU, 1.2) + cz(74, 187, 86, 187, KOYU, 1.2)
         + yazi(68, 119, '5 cm', 14, KOYU, 'end') + yazi(68, 138, 'yükseklik', 11, SOLUK, 'end'))
g.append(yazi(96 + 84, 208, '6 cm', 14, KOYU) + yazi(96 + 168 + 36, 196, '4 cm', 14, KOYU, 'start'))
S6 = svg(520, 214, *g)
B6 = kutu(6, 'Hacim = Taban Alanı × Yükseklik', 'Her 1 cm’lik katta taban alanı kadar küp vardır; kat sayısı yüksekliktir.',
    S6 + ff('V = 6 × 4 × 5 = 24 × 5 = 120 cm³') + not_('V: hacim &nbsp; • &nbsp; Küpte: V = a × a × a'),
    ornek(1, 'Ayrıtları 7 cm, 3 cm, 2 cm olan prizmanın hacmi kaçtır?', ['Taban: 7 × 3 = 21', '21 × 2'], f'{7*3*2} cm³'),
    ornek(2, 'Taban alanı 50 cm², yüksekliği 8 cm olan prizmanın hacmi kaçtır?', ['50 × 8'], f'{50*8} cm³'),
    dene('Ayrıtı 4 cm olan küpün hacmi kaç cm³’tür?', 4 ** 3)
    + dene('Taban alanı 18 cm², yüksekliği 5 cm olan prizmanın hacmi kaç cm³’tür?', 18 * 5)
    + dene('Ayrıtları 10 cm, 6 cm, 3 cm olan prizmanın hacmi kaç cm³’tür?', 10 * 6 * 3)
    + hata('5 cm, 4 cm, 3 cm’lik prizmanın hacmi', f'{5+4+3} cm³', f'{5*4*3} cm³', 'Hacimde üç uzunluk toplanmaz, çarpılır.'))

# ===== 7. Aynı hacim, farklı prizmalar =====
P12 = prizmalar(12)
assert sorted(P12) == [(1, 1, 12), (1, 2, 6), (1, 3, 4), (2, 2, 3)]
g = []
for x, y, (nx, ny, nz) in ((8, 0, (12, 1, 1)), (368, 0, (6, 2, 1)), (60, 118, (4, 3, 1)), (388, 118, (3, 2, 2))):
    w, h, ic = yapi([[nz] * nx for _ in range(ny)], 25)
    g.append(grup(x, y + 68 - h, ic))
    g.append(yazi(x + w / 2, y + 86, f'{nx} × {ny} × {nz} = 12', 14) + yazi(x + w / 2, y + 104, f'yüzey alanı {alan(nx,ny,nz)}', 12, A))
    assert nx * ny * nz == 12
S7 = svg(560, 226, *g)
B7 = kutu(7, 'Aynı Hacim, Farklı Prizmalar', 'Aynı sayıda küple farklı prizmalar kurulabilir: Hacim aynı kalır, biçim ve yüzey alanı değişebilir.',
    S7 + not_('Prizma ararken çarpımı küp sayısını veren üç sayıyı sırayla dene.'),
    ornek(1, '8 birim küpün hepsiyle kaç farklı prizma kurulur? (Döndürülmüş hâli aynı sayılır.)', ['1×1×8, &nbsp;1×2×4, &nbsp;2×2×2'], f'{len(prizmalar(8))} prizma'),
    ornek(2, '2×3×4 ve 1×4×6 prizmalarının hacimleri eşit mi, yüzey alanları eşit mi?', [f'Hacim: 24 = 24', f'Alan: {alan(2,3,4)} ve {alan(1,4,6)}'], 'Hacim eşit, alan değil'),
    dene('6 birim küpün hepsiyle kaç farklı prizma kurulur?', len(prizmalar(6)))
    + dene('10 birim küpün hepsiyle kaç farklı prizma kurulur?', len(prizmalar(10)))
    + dene('2×6×3 ile 4×3×3 prizmalarının hacimleri eşit midir?', 'Evet (36)' if 2*6*3 == 4*3*3 else 'Hayır')
    + hata('Hacimleri eşit iki prizma', 'Yüzey alanları da eşittir.', 'Alanları farklı olabilir.', f'12 küple kurulan prizmalarda alan {alan(2,2,3)} de {alan(1,1,12)} de olur.'))

# ===== 8. Hacim birimleri =====
s, n = 130, 10
w, h, ic = prizma(s, s, s, dx=52, dy=40)
g = [grup(20, 8, ic)]
x0, y0 = 21, 8 + 41
for i in range(1, n):
    t = i * s / n
    g.append(cz(x0 + t, y0, x0 + t, y0 + s, '#5fa9b7', .8) + cz(x0, y0 + t, x0 + s, y0 + t, '#5fa9b7', .8)
             + cz(x0 + t, y0, x0 + t + 52, y0 - 40, '#5fa9b7', .8) + cz(x0 + 5.2 * i, y0 - 4 * i, x0 + s + 5.2 * i, y0 - 4 * i, '#5fa9b7', .8))
g.append(dik(x0, y0 + s - s / n, s / n, s / n, '#e8960c', A, 1))
g.append(yazi(x0 + s / 2, 198, '1 m = 10 dm', 13, KOYU) + yazi(x0 + s / 2, 216, '1 m³ = 1000 dm³', 14, K))
g.append(yazi(x0, 232, 'turuncu kare: 1 dm³’lük bir küpün yüzü', 11, A, 'start'))
for i, ad in enumerate(('m³', 'dm³', 'cm³', 'mm³')):
    x, y = 232 + i * 86, 46 + i * 34
    g.append(dik(x, y, 62, 34, ACIK, KK, 1.6, 8) + yazi(x + 31, y + 23, ad, 16))
    if i < 3:
        g.append(ok(x + 64, y + 10, x + 96, y + 32) + yazi(x + 88, y + 10, '× 1000', 12, A))
g.append(yazi(300, 196, 'küçük birime: × 1000', 13, A) + yazi(300, 218, 'büyük birime: ÷ 1000', 13, K))
assert 10 ** 3 == 1000
S8 = svg(560, 236, *g)
B8 = kutu(8, 'Hacim Ölçü Birimleri', 'Birbirine komşu hacim birimleri arasında 1000 kat vardır.',
    S8 + not_('Kenarın her biri 10 kat olduğundan küp sayısı 10 × 10 × 10 = 1000 kat olur.'),
    ornek(1, '2 m³ kaç dm³’tür?', ['Küçük birime: 2 × 1000'], f'{sayi(2000)} dm³'),
    ornek(2, '7000 cm³ kaç dm³’tür?', ['Büyük birime: 7000 ÷ 1000'], '7 dm³'),
    dene('4 dm³ kaç cm³’tür?', sayi(4000))
    + dene('0,5 cm³ kaç mm³’tür?', int(Q('0.5') * 1000))
    + dene('2500 dm³ kaç m³’tür?', '2,5')
    + hata('3 m³ kaç dm³ eder?', '30', sayi(3000), 'Uzunlukta 10 kat olur; hacimde 1000 kat.'))

# ===== 9. Sıvı ölçüleri =====
w, h, ic = prizma(88, 88, 88, dx=32, dy=26)
g = [grup(10, 30, ic), yazi(55, 108, '1 dm³', 15), yazi(62, 168, '10 cm’lik küp', 12, SOLUK), yazi(156, 112, '=', 30, K)]
g.append('<path d="M188 44h72l-7 106q-1 8 -9 8h-40q-8 0 -9 -8z" fill="#fff" stroke="#00525F" stroke-width="2"/>'
         '<path d="M191 66h66l-5 84q-1 5 -6 5h-44q-5 0 -6 -5z" fill="#c9ecf1"/>')
g.append(yazi(224, 116, '1 L', 18))
for i, ad in enumerate(('L', 'dL', 'cL', 'mL')):
    x, y = 290 + i * 70, 40 + i * 30
    g.append(dik(x, y, 48, 32, ACIK, KK, 1.6, 8) + yazi(x + 24, y + 22, ad, 16))
    if i < 3:
        g.append(ok(x + 50, y + 10, x + 80, y + 29) + yazi(x + 74, y + 9, '× 10', 12, A))
g.append(yazi(360, 182, '1 L = 10 dL = 100 cL = 1000 mL', 13, K))
S9 = svg(560, 190, *g)
B9 = kutu(9, 'Sıvı Ölçüleri', '1 litre, 1 dm³’lük kabı tam dolduran sıvı kadardır; komşu sıvı birimleri arasında 10 kat vardır.',
    S9 + ff('1 L = 1 dm³', '1 mL = 1 cm³'),
    ornek(1, '450 mL kaç cL’dir?', ['mL → cL: 450 ÷ 10'], '45 cL'),
    ornek(2, '2 dm³’lük kap kaç mL su alır?', ['2 dm³ = 2 L', '2 × 1000'], f'{sayi(2000)} mL'),
    dene('7 dL kaç mL’dir?', 700)
    + dene('2,5 L kaç dL’dir?', int(Q('2.5') * 10))
    + dene('400 cm³ sıvı kaç dL’dir?', 400 // 100)
    + hata('3 L kaç cL eder?', '30', '300', 'L’den cL’ye iki basamak inilir: 10 × 10 = 100.'))

# ===== 10. Problem çözme =====
w, h, ic = prizma(62, 62, 156, dx=30, dy=24)
g = [grup(24, 6, ic), yazi(56, 208, '7 cm', 13, KOYU), yazi(130, 190, '7 cm', 13, KOYU, 'start'), yazi(56, 112, 'SÜT', 16),
     yazi(130, 106, '20 cm', 13, KOYU, 'start')]
adimlar = [('1. Anla', 'Kutu 1 L süt alır mı? → hacim'), ('2. Tahmin et', '7 × 7 ≈ 50, &nbsp;50 × 20 = 1000 cm³'),
           ('3. Hesapla', '7 × 7 × 20 = 980 cm³ = 980 mL'), ('4. Kontrol et', 'Tahmine yakın. 1 L’den 20 mL az.')]
for i, (bas, m) in enumerate(adimlar):
    y = 8 + i * 52
    g.append(dik(194, y, 360, 44, AA if i == 1 else ACIK, KK, 1.4, 9) + yazi(206, y + 18, bas, 13, A, 'start')
             + yazi(206, y + 36, m.replace('&nbsp;', ' '), 13, KK, 'start'))
assert 7 * 7 * 20 == 980
S10 = svg(560, 216, *g)
B10 = kutu(10, 'Alan ve Hacim Problemleri', 'Kaplamak, boyamak alan ister; doldurmak hacim ister. Önce birimleri aynı yap, tahmin et, sonra hesapla.',
    S10,
    ornek(1, '19 cm, 11 cm, 5 cm’lik kutunun hacmini tahmin et.', ['20 × 10 × 5 = 1000', f'Gerçek değer: {sayi(19*11*5)}'], 'yaklaşık 1000 cm³'),
    ornek(2, '100 cm² kartonla ayrıtı 4 cm olan kapalı küp kaplanır mı?', [f'6 × 16 = {alan(4,4,4)} cm²'], f'Evet, {100-alan(4,4,4)} cm² artar.'),
    dene('Bir kutunun dışını kâğıtla kaplamak için alan mı, hacim mi hesaplanır?', 'alan')
    + dene('Ayrıtı 5 cm olan küp biçimli kap 100 mL sıvıyı alır mı?', f'Evet ({5**3} mL)')
    + dene('Ayrıtları 2 m, 1 m, 1 m olan depo kaç dm³’tür?', sayi(20 * 10 * 10))
    + hata('2 m × 50 cm × 1 m’lik deponun hacmi', '100 m³', '1 m³', 'Önce aynı birim: 50 cm = 0,5 m.'))
assert 2 * Q('0.5') * 1 == 1

yaz(D, PID, 'Cisimler, Alan ve Hacim', 'Cisimler, Alan ve Hacim – Konu Özeti',
    ['Görünümler', 'Prizma açınımı', 'Yüzey alanı', 'Hacim', 'Hacim ve sıvı birimleri', 'Problemler'],
    '', 'CİSİMLERİN GÖRÜNÜMÜ, ALAN VE HACİM', [[B] for B in (B1, B2, B3, B4, B5, B6, B7, B8, B9, B10)],
    sinav='', ders='7. Sınıf Matematik', tema='lgs')
