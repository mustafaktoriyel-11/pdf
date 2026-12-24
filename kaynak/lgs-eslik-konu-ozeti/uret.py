"""8. Sınıf (LGS) Eşlik ve Benzerlik konu özeti (8 kutu, 8 sayfa). Kullanım: python3 uret.py  ->  konu-ozeti.html"""
import os, sys
from fractions import Fraction as Q
from math import dist
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.path.insert(0, D)
sys.dont_write_bytecode = True
from ayt_ozet import *
from sekil import *
from sekil import svg, yazi, cz, daire

PID = 'lgs-eslik-ve-benzerlik-konu-ozeti'
ES, BZ = '≅', '∼'
SAYAC = [0]


def kosul(m):
    return f'<div class="kural" style="font-size:13px">{m}</div>'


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


# ================= 1. Eş şekiller: noktalı kâğıtta döndürülmüş / ters çevrilmiş kopyalar =================
b = 26
ana = [(0, 0), (3, 0), (3, 1), (1, 3), (0, 3)]
don = [(3 - y, x) for x, y in ana]          # çeyrek tur
ters = [(3 - x, y) for x, y in ana]         # ters çevrilmiş
kare_uz = lambda p: sorted((p[i][0] - p[i-1][0]) ** 2 + (p[i][1] - p[i-1][1]) ** 2 for i in range(len(p)))
assert kare_uz(ana) == kare_uz(don) == kare_uz(ters)
g = [noktali(30, 16, 22, 5, b)]
for p_, ox, ad in ((ana, 1, 'şekil'), (don, 9, 'döndürülmüş'), (ters, 17, 'ters çevrilmiş')):
    x0 = 30 + ox * b
    poly, q = izgara_cokgen(x0, 16 + b, b, p_)
    g.append(poly)
    g.append(yazi(x0 + 1.5 * b, 16 + 5 * b + 26, ad, 14))
S1 = svg(640, 180, *g)
B1 = kutu(1, 'Eş Şekiller', f'Biçimleri ve büyüklükleri aynı olan şekiller <b>eştir</b>. Eşlik {ES} ile gösterilir.',
    S1 + kosul('Şekli kaydırmak, döndürmek ya da ters çevirmek eşliği bozmaz.'),
    ornek(1, f'Kenarı 4 cm olan bir kare ile kenarı 4 cm olan başka bir kare eş midir?', ['Açılar 90°, kenarlar 4 cm'], 'Evet, eştir.'),
    ornek(2, '2 cm × 6 cm ve 3 cm × 4 cm dikdörtgenler eş midir? (İkisinin de alanı 12 cm².)', ['Kenar uzunlukları farklı'], 'Hayır, eş değildir.'),
    dene('Yarıçapları 5 cm olan iki daire eş midir?', 'Evet')
    + dene('5 cm × 8 cm ve 8 cm × 5 cm dikdörtgenler eş midir?', 'Evet')
    + dene('Eş iki üçgenden birinin çevresi 19 cm ise ötekinin çevresi kaç cm’dir?', '19 cm')
    + hata('Alanları eşit iki şekil', 'Eştir', 'Eş olmayabilir', 'Eşlik için biçim de kenar uzunlukları da aynı olmalı.'))

# ================= 2. Karşılıklı kenar ve açılar =================
ABC = ucgen(7, 6, 5)
DEF = dondur(ABC, 140)
p1, p2 = yerlestir([ABC, DEF], 30, 24, 590, 150, 90)
g = []
for p_, ad in ((p1, 'ABC'), (p2, 'DEF')):
    g.append(cokgen(p_))
    g.append(koseler(p_, list(ad), 17, 15))
    for i in range(3):
        g.append(cizik(p_, i, i + 1))
        g.append(aci_yay(p_, i, kat=i + 1, r=15))
S2 = svg(650, 204, *g)
tablo = ('<table class="tb"><tr><th>Köşe</th><td>A ↔ D</td><td>B ↔ E</td><td>C ↔ F</td></tr>'
         '<tr><th>Açı</th><td>m(A) = m(D)</td><td>m(B) = m(E)</td><td>m(C) = m(F)</td></tr>'
         '<tr><th>Kenar</th><td>|AB| = |DE|</td><td>|BC| = |EF|</td><td>|CA| = |FD|</td></tr></table>')
B2 = kutu(2, 'Karşılıklı Kenar ve Açılar', f'ABC {ES} DEF yazımında harflerin <b>sırası</b> hangi köşenin hangisine karşılık geldiğini söyler.',
    S2 + tablo,
    ornek(1, f'ABC {ES} DEF ve |BC| = 9 cm ise hangi kenar 9 cm’dir?', ['B ↔ E, C ↔ F'], '|EF| = 9 cm'),
    ornek(2, f'KLM {ES} PRS, m(K) = 50°, m(L) = 60° ise m(S) kaçtır?', ['m(M) = 180° − 50° − 60° = 70°', 'M ↔ S'], '70°'),
    dene(f'ABC {ES} KLM ve |KM| = 8 cm ise hangi kenar 8 cm’dir?', '|AC|')
    + dene(f'DEF {ES} PRS ve m(E) = 35° ise hangi açı 35°’dir?', 'R açısı')
    + dene(f'ABC {ES} TUV; |AB| = 4, |UV| = 6, |CA| = 7 cm. ABC’nin çevresi?', '17 cm')
    + hata(f'ABC {ES} EFD ise |AB| hangisine eşit?', '|DE|', '|EF|', 'Alfabeye değil yazılış sırasına bak: A ↔ E, B ↔ F.'))

# ================= 3. Benzer şekiller: noktalı kâğıtta büyütme =================
b = 28
kucuk = [(0, 2), (4, 2), (3, 0), (0, 0)]
buyuk = [(2 * x, 2 * y) for x, y in kucuk]
g = [noktali(45, 34, 20, 4, b)]
for p_, ox, oy, ad, adim in ((kucuk, 2, 1, 'ABCD', 1), (buyuk, 11, 0, 'EFGH', 2)):
    poly, q = izgara_cokgen(45 + ox * b, 34 + oy * b, b, p_)
    g += [poly, koseler(q, list(ad), 16, 15)]
    g.append(yazi((q[0][0] + q[1][0]) / 2, q[0][1] + 24, f'{4*adim} birim', 14, AMBER))
    g.append(yazi(q[3][0] - 12, (q[3][1] + q[0][1]) / 2 + 5, f'{2*adim} birim', 14, AMBER, 'end'))
    g.append(yazi((q[2][0] + q[3][0]) / 2, q[3][1] - 8, f'{3*adim} birim', 14, AMBER))
    for i in range(4):
        g.append(aci_yay(q, i, kat=1 if i < 2 else 2, r=12 if i < 2 else 10))
S3 = svg(650, 180, *g)
B3 = kutu(3, 'Benzer Şekiller', f'Karşılıklı <b>açıları eşit</b> ve karşılıklı <b>kenarları orantılı</b> olan çokgenler benzerdir ({BZ}).',
    S3 + kosul(f'ABCD {BZ} EFGH: açılar aynı kaldı, her kenar 2 katına çıktı.'),
    ornek(1, 'Kenarı 2 cm ve 7 cm olan iki kare benzer midir?', ['Açılar 90°', 'Her kenarın oranı 2/7'], 'Evet, benzerdir.'),
    ornek(2, f'ABC {BZ} DEF ve m(A) = 72° ise m(D) kaçtır?', ['Benzerlikte karşılıklı açılar eşittir.'], '72°'),
    dene('İki eşkenar üçgenin kenarları 3 cm ve 10 cm’dir. Benzer midir?', 'Evet')
    + dene(f'KLMN {BZ} PRST ve m(M) = 105° ise hangi açı 105°’dir?', 'S açısı')
    + dene('Büyütülen bir üçgende bir açı 40° ise görüntüdeki karşılığı kaç derecedir?', '40°')
    + hata('Üçgen 3 kat büyütülürse 30°’lik açısı', '90°', '30°', 'Kenarlar 3 katına çıkar, açılar değişmez.'))

# ================= 4. Benzerlik oranı: çubuk model =================
kisa, uzun = [4, 6, 8], [6, 9, 12]
assert {Q(a, c) for a, c in zip(kisa, uzun)} == {Q(2, 3)}
tri1, tri2 = ucgen(8, 6, 4), ucgen(12, 9, 6)
p1, p2 = yerlestir([tri1, tri2], 20, 24, 610, 108, 120)
g = []
for p_, ad, uz in ((p1, 'ABC', kisa), (p2, 'DEF', uzun)):
    g += [cokgen(p_), koseler(p_, list(ad), 16, 14)]
    for i, m in zip((1, 2, 0), uz):
        g.append(kenar(p_, i, f'{m} cm', 14, 9))
for j, (ad1, ad2, a, c) in enumerate((('|BC|', '|EF|', 6, 9), ('|CA|', '|FD|', 4, 6), ('|AB|', '|DE|', 8, 12))):
    y = 156 + j * 52
    for u, ad, n, dolgu in ((0, ad1, a, DOLGU), (20, ad2, c, AMBERZ)):
        yy = y + u
        g.append(yazi(100, yy + 14, ad, 13, KOYU, 'end'))
        parca = n // (a // 2)
        for t in range(n // ({6: 3, 4: 2, 8: 4}[a])):
            es = {6: 3, 4: 2, 8: 4}[a]
            g.append(f'<rect x="{112 + t * es * 30}" y="{yy}" width="{es * 30}" height="18" fill="{dolgu}" stroke="{KK}" stroke-width="1.5"/>')
            g.append(yazi(112 + t * es * 30 + es * 15, yy + 14, f'{es} cm', 12))
    g.append(yazi(560, y + 25, f'{a}/{c} = 2/3', 17, K))
S4 = svg(650, 312, *g)
B4 = kutu(4, 'Benzerlik Oranı', 'Karşılıklı iki kenarın uzunlukları oranıdır. Benzer şekillerde her kenar çiftinde <b>aynı</b> sayıdır.',
    S4 + kosul('ABC’nin DEF’ye benzerlik oranı 2/3’tür; DEF’nin ABC’ye benzerlik oranı 3/2’dir.'),
    ornek(1, f'ABC {BZ} KLM, |AB| = 5 cm, |KL| = 15 cm. ABC’nin KLM’ye benzerlik oranı?', ['5/15'], '1/3'),
    ornek(2, f'PRS {BZ} TUV ve benzerlik oranı 5/2’dir. |TU| = 4 cm ise |PR| kaç cm’dir?', ['|PR| / 4 = 5/2'], '10 cm'),
    dene('Karşılıklı kenarlar 14 cm ve 21 cm. Küçüğün büyüğe oranı?', '2/3')
    + dene('Benzerlik oranı 4 olan iki karenin küçüğünün kenarı 3 cm. Büyüğünün kenarı?', '12 cm')
    + dene('Karşılıklı kenarlar 18 cm ve 12 cm. Birincinin ikinciye oranı?', '3/2')
    + hata('Kenarları 3 cm → 12 cm olan büyütmede oran (büyük / küçük)', '12 − 3 = 9', '12 : 3 = 4', 'Benzerlik oranı farkla değil bölmeyle bulunur.'))

# ================= 5. Bilinmeyen kenar: oran tablosu =================
S = cokgen_aci([90, 90, 120, 60], 4, 3)
uz = kenarlar(S)
assert abs(uz[3] - 6) > .1
q1 = cokgen_aci([90, 90, 120, 60], 8, 6)      # AB=8, BC=6
q2 = buyut(q1, 1.5)
p1, p2 = yerlestir([q1, q2], 70, 22, 500, 150, 120)
g = []
for p_, ad, et in ((p1, 'ABCD', ['8', '6', '', '']), (p2, 'EFGH', ['12', 'x', '', ''])):
    g += [cokgen(p_), koseler(p_, list(ad), 16, 14), dik_isaret(p_, 0), dik_isaret(p_, 1)]
    for i, m in enumerate(et):
        if m:
            g.append(kenar(p_, i, m + (' cm' if m != 'x' else ''), 15, 9, AMBER if m == 'x' else KK))
S5 = svg(650, 196, *g)
assert Q(6) * Q(12, 8) == 9
tablo = ('<table class="tb"><tr><th></th><th>alt kenar</th><th>sağ kenar</th></tr>'
         '<tr><th>ABCD</th><td>8</td><td>6</td></tr><tr><th>EFGH</th><td>12</td><td><b>x</b></td></tr></table>')
B5 = kutu(5, 'Bilinmeyen Kenarı Bulma', 'Karşılıklı kenarları alt alta yaz; her sütunda oran aynı olmalı.',
    S5 + tablo + kosul(f'ABCD {BZ} EFGH:&nbsp; 8/12 = 6/x &nbsp;→&nbsp; 8 · x = 72 &nbsp;→&nbsp; x = 9 cm'),
    ornek(1, f'ABC {BZ} DEF; |AB| = 10, |DE| = 15, |BC| = 8 cm. |EF| kaç cm’dir?', ['10/15 = 8/|EF|'], '12 cm'),
    ornek(2, f'KLM {BZ} PRS; |KL| = 21, |PR| = 7, |RS| = 5 cm. |LM| kaç cm’dir?', ['Kenarlar 3 katı: 5 · 3'], '15 cm'),
    dene(f'ABC {BZ} DEF; |AB| = 3, |DE| = 12, |AC| = 5 cm. |DF|?', '20 cm')
    + dene(f'ABC {BZ} KLM; |BC| = 16, |LM| = 12, |AB| = 20 cm. |KL|?', '15 cm')
    + dene(f'ABCD {BZ} PRST; |CD| = 9, |ST| = 6, |PT| = 10 cm. |AD|?', '15 cm')
    + hata('4/10 = 6/x ise', 'x = 12 (6 ekledim)', 'x = 15', 'Fark sabit kalmaz; 4 · x = 60 olur.'))

# ================= 6. Eşlik – benzerlik ilişkisi: küme modeli =================
g = [f'<rect x="10" y="8" width="630" height="240" rx="26" fill="{ACIK}" stroke="{K}" stroke-width="2.4"/>',
     f'<rect x="338" y="44" width="286" height="190" rx="22" fill="#fff3cf" stroke="{AMBER}" stroke-width="2.4"/>',
     yazi(30, 36, 'BENZER şekil çiftleri', 17, K, 'start'), yazi(481, 72, 'EŞ şekil çiftleri (oran 1)', 16, AMBER)]
T = ucgen(4, 3, 2.6)
for x, w, ks, et, dl in ((34, 280, (1, 1.8), 'oran 5/9: benzer, eş değil', DOLGU), (354, 254, (1.4, 1.4), 'oran 1: hem eş hem benzer', AMBERZ)):
    a_, b_ = yerlestir([buyut(T, ks[0]), buyut(T, ks[1])], x, 92, w, 92, 34, olcek=24)
    g += [cokgen(a_, dl), cokgen(b_, dl), yazi(x + w / 2, 214, et, 13.5, KOYU)]
S6 = svg(650, 256, *g)
assert Q(1) / Q('1.8') == Q(5, 9)
B6 = kutu(6, 'Her Eş Benzerdir', f'Eş şekiller aynı zamanda benzerdir; benzerlik oranı <b>1</b>’dir. Tersi her zaman doğru değildir.',
    S6 + kosul(f'A {ES} B ise A {BZ} B. &nbsp; A {BZ} B ise A {ES} B olması için oran 1 olmalı.'),
    ornek(1, f'ABC {BZ} DEF, |AB| = 7 cm, |DE| = 7 cm. Bu üçgenler eş midir?', ['Oran 7/7 = 1'], 'Evet, eştir.'),
    ornek(2, 'Kenarları 5 cm ve 6 cm olan iki kare için ne söylenir?', ['Açılar eşit, oran 5/6'], 'Benzer ama eş değil'),
    dene('Eş iki beşgenin benzerlik oranı kaçtır?', '1')
    + dene(f'ABC {BZ} KLM ve oran 1’dir. |AC| = 11 cm ise |KM|?', '11 cm')
    + dene('Kenarları 4 cm ve 6 cm olan iki eşkenar üçgen eş midir?', 'Hayır')
    + hata('Açıları eşit iki eşkenar üçgen (kenarları 4 cm, 9 cm)', 'Eştir', 'Yalnız benzerdir', 'Açılar boyutu belirlemez; kenarlar da eşit olmalı.'))

# ================= 7. Benzer mi, değil mi: iki koşul birlikte =================
kare_ = [(0, 0), (3, 0), (3, 3), (0, 3)]
baklava = cokgen_aci([60, 120, 60, 120], 4.5, 4.5)
r1, r2 = [(0, 0), (3, 0), (3, 2), (0, 2)], [(0, 0), (5, 0), (5, 4), (0, 4)]
g = []
a_, b_ = yerlestir([kare_, baklava], 20, 34, 270, 108, 34, olcek=27)
for p_, m in ((a_, '3'), (b_, '4,5')):
    g += [cokgen(p_), kenar(p_, 0, m + ' cm', 13, 8)]
g += [dik_isaret(a_, i) for i in range(4)] + [aci_yay(b_, 0, '60°', 15, 12, uzak=33)]
a_, b_ = yerlestir([r1, r2], 360, 34, 270, 108, 40, olcek=27)
for p_, m1, m2 in ((a_, '3', '2'), (b_, '5', '4')):
    g += [cokgen(p_), kenar(p_, 0, m1 + ' cm', 13, 8), kenar(p_, 3, m2, 13, 7)] + [dik_isaret(p_, i) for i in range(4)]
g += [cz((325, 8), (325, 228), '#a9d6de'),
      yazi(155, 20, 'Kare ve eşkenar dörtgen', 14), yazi(495, 20, 'İki dikdörtgen', 14),
      yazi(155, 178, 'kenar oranları: 3/4,5 hep aynı ✓', 13, KOYU), yazi(155, 199, 'açılar: 90° ≠ 60° ✗', 13, AMBER),
      yazi(495, 178, 'açılar: hepsi 90° ✓', 13, KOYU), yazi(495, 199, '3/5 ≠ 2/4 ✗', 13, AMBER),
      yazi(155, 225, 'BENZER DEĞİL', 15, KK), yazi(495, 225, 'BENZER DEĞİL', 15, KK)]
S7 = svg(650, 232, *g)
assert Q(3, 5) != Q(2, 4) and Q(6, 9) == Q(8, 12) and Q(4, 8) != Q(10, 14)
B7 = kutu(7, 'Benzer mi, Değil mi?', 'Çokgenlerde iki koşula da bak: açılar eşit mi, kenar oranları aynı mı? Biri bozulursa benzer değildir.',
    S7,
    ornek(1, '6 × 8 ve 9 × 12 dikdörtgenleri benzer midir?', ['Açılar 90°; 6/9 = 8/12 = 2/3'], 'Evet, benzerdir.'),
    ornek(2, '4 × 10 ve 8 × 14 dikdörtgenleri benzer midir?', ['4/8 = 1/2 ama 10/14 = 5/7'], 'Hayır, değildir.'),
    dene('5 × 7 ve 15 × 21 dikdörtgenleri benzer midir?', 'Evet')
    + dene('2 × 5 ve 4 × 7 dikdörtgenleri benzer midir?', 'Hayır')
    + dene('Bir açısı 50° olan eşkenar dörtgen, bir açısı 80° olanla benzer midir?', 'Hayır')
    + hata('3 × 4 dikdörtgenin her kenarına 2 cm eklenirse', 'Benzer kalır', 'Benzer olmaz', '3/5 ile 4/6 eşit değildir; kenarlar aynı sayıyla çarpılmalı.'))

# ================= 8. Benzer çokgen oluşturma: adımları çarp =================
adimlar = [('→', 4), ('↑', 2), ('←', 2), ('↑', 2), ('←', 2), ('↓', 4)]


def yol(k):
    x, y, p = 0, 0, []
    for yon, n in adimlar:
        p.append((x, y))
        dx, dy = {'→': (1, 0), '↑': (0, -1), '←': (-1, 0), '↓': (0, 1)}[yon]
        x, y = x + dx * n * k, y + dy * n * k
    assert (x, y) == (0, 0)
    return p


b = 21
g = [noktali(30, 14, 28, 6, b)]
for k, ox, oy, ad in ((Q(1, 2), 1, 5, 'oran 1/2'), (1, 6, 6, 'verilen şekil'), (Q(3, 2), 17, 6, 'oran 3/2')):
    poly, q = izgara_cokgen(30 + ox * b, 14 + oy * b, b, [(float(a), float(c)) for a, c in yol(k)], AMBERZ if k == 1 else DOLGU)
    g += [poly, daire(q[0], 4.5, AMBER, AMBER), yazi((q[0][0] + q[1][0]) / 2, 14 + 6 * b + 24, ad, 14)]
S8 = svg(650, 168, *g)


def adim_satir(ad, k):
    return f'<tr><th>{ad}</th>' + ''.join(f'<td>{yon} {int(n * k)}</td>' for yon, n in adimlar) + '</tr>'


tablo = '<table class="tb">' + adim_satir('verilen', 1) + adim_satir('oran 1/2', Q(1, 2)) + adim_satir('oran 3/2', Q(3, 2)) + '</table>'
B8 = kutu(8, 'Benzer Çokgen Oluşturma', 'Yönleri ve açıları koru; bütün kenar uzunluklarını <b>aynı pozitif sayıyla</b> çarp.',
    S8 + tablo + kosul('Sayı 1’den büyükse şekil büyür, 1’den küçükse küçülür, 1 ise eşi çizilir.'),
    ornek(1, '2 cm × 5 cm dikdörtgen 3 oranında büyütülürse kenarları kaç olur?', ['2 · 3 ve 5 · 3'], '6 cm ve 15 cm'),
    ornek(2, 'Kenarları 9, 12, 15 cm olan üçgen 1/3 oranında küçültülüyor. Yeni kenarlar?', ['Her kenar 3’e bölünür.'], '3, 4 ve 5 cm'),
    dene('Kenarı 8 cm olan kare 1/4 oranında küçültülürse kenarı?', '2 cm')
    + dene('4, 6, 6 cm kenarlı üçgen 3/2 oranında büyütülürse kenarları?', '6, 9, 9 cm')
    + dene('Noktalı kâğıtta “→ 6” adımı, oran 2/3 ise kaç birim olur?', '4 birim')
    + hata('Şekli 2 oranında büyütürken', 'yalnız tabanı çarpmak', 'her kenarı çarpmak', 'Tek yönde uzatılan şeklin biçimi bozulur.'))

yaz(D, PID, 'Eşlik ve Benzerlik', 'Eşlik ve Benzerlik – Konu Özeti',
    ['Eş şekiller', 'Karşılıklı elemanlar', 'Benzer şekiller', 'Benzerlik oranı', 'Bilinmeyen kenar',
     'Benzer çokgen çizme'],
    '', 'EŞLİK VE BENZERLİK', [[B1], [B2], [B3], [B4], [B5], [B6], [B7], [B8]], sinav='LGS', ders='8. Sınıf Matematik', tema='lgs')
