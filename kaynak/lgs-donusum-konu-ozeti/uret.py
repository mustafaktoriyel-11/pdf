"""8. Sınıf (LGS) Dönüşüm Geometrisi konu özeti (8 kutu, 8 sayfa). Kullanım: python3 uret.py  ->  konu-ozeti.html"""
import os, sys
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.path.insert(0, D)
sys.dont_write_bytecode = True
from ayt_ozet import *
from ciz import *

PID = 'lgs-donusum-geometrisi-konu-ozeti'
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
            f'<div style="flex:1;min-height:46px;display:flex;flex-direction:column;margin:0 12px 8px;border:1px dashed #9fc9d1;border-radius:10px;'
            f'background:#fff radial-gradient(#b4d3d9 1px,transparent 1.2px) 0 0/18px 18px"><span style="align-self:flex-start;background:#fff;padding:2px 8px;border-radius:10px;font-size:12px;color:{SOLUK}">İşlem alanın</span></div>')


def ff(*x):
    return formul(*[f'<span>{i}</span>' for i in x])


def kosul(t):
    return f'<div class="kural" style="font-size:13px">{t}</div>'


# ================= 1. Öteleme: kareli kâğıt =================
S1P = [(1, 0), (3, 0), (3, 1), (2, 1), (2, 3), (1, 3)]
S1Q = otele(S1P, 9, 1)
g = Izgara(0, 16, 0, 5, 30, pay=22)
g.cok(S1P)
g.cok(S1Q, SARI, A)
for i, ad in ((0, 'A'), (1, 'B'), (5, 'C')):
    g.ok(S1P[i], S1Q[i], K, 2, True, 5)
for i, ad, dx, dy, h in ((0, 'A', -5, 15, 'end'), (1, 'B', 5, 15, 'start'), (5, 'C', -5, -6, 'end')):
    g.nokta(S1P[i], ad, KK, dx, dy, 14, h)
    g.nokta(S1Q[i], ad + '′', A, dx, -6 if ad == 'A' else dy, 14, h)
assert all((q[0] - p[0], q[1] - p[1]) == (9, 1) for p, q in zip(S1P, S1Q))
B1 = kutu(1, 'Öteleme', 'Ötelemede şeklin her noktası aynı yönde ve aynı miktarda kayar.',
    g.svg() + kosul('A, B, C köşelerinin her biri 9 birim sağa, 1 birim yukarı gitti. Şekil eş kaldı, yönü değişmedi.'),
    ornek(1, 'Bir köşesi 6 birim sola kayacak şekilde ötelenen karenin öbür köşeleri nasıl hareket eder?', ['Her nokta aynı hareketi yapar.'], '6 birim sola'),
    ornek(2, 'Bir kenarı 5 cm olan üçgen 7 birim ötelenirse bu kenarın görüntüsü kaç cm olur?', ['Öteleme uzunlukları değiştirmez.'], '5 cm'),
    dene('Alanı 12 br² olan şekil 3 birim sola ötelenirse görüntüsünün alanı kaç br² olur?', '12')
    + dene('Bir şekil 6 birim sağa ötelendi. Eski yerine hangi öteleme ile döner?', '6 birim sola')
    + dene('Bir köşesi 4 birim yukarı kayan beşgenin kaç köşesi 4 birim yukarı kaymıştır?', '5')
    + hata('Öteleme miktarı kaç kare?', 'Aradaki boşluk', 'Köşeden köşeye', 'A ile A′ arasını say.'))


# ================= 2. Koordinat sisteminde öteleme =================
P = (-4, -2)
P1 = (P[0] + 7, P[1])
P2 = (P1[0], P1[1] + 5)
assert P2 == (3, 3)
g = Izgara(-7, 8, -3, 4, 29, 'eksen', pay=24)
g.ok(P, P1, A, 3, False, 5)
g.ok(P1, P2, K, 3, False, 6)
g.nokta(P, 'P' + nk(P), KK, -6, 18, 14, 'end')
g.nokta(P1, None, A)
g.nokta(P2, 'P′' + nk(P2), KK, 8, -8)
g.yazi(-1.2, -2, '7 birim sağa: x + 7', A, 13.5, dy=19)
g.yazi(3, 1.5, '5 birim yukarı: y + 5', K, 13.5, 'start', dx=8, dy=4)


def otn(p, dx, dy):
    return otele([p], dx, dy)[0]


assert otn((2, -5), -4, 0) == (-2, -5) and otn((-1, 3), 6, -5) == (5, -2)
assert otn((4, 1), 0, 3) == (4, 4) and otn((0, -2), -5, 0) == (-5, -2) and otn((3, 2), -4, 4) == (-1, 6) and otn((2, 5), -3, 0) == (-1, 5)
B2 = kutu(2, 'Koordinat Sisteminde Öteleme', 'Sağa–sola öteleme x’i, yukarı–aşağı öteleme y’yi değiştirir.',
    g.svg() + ff('sağa a: (x + a, y)', 'sola a: (x − a, y)', 'yukarı a: (x, y + a)', 'aşağı a: (x, y − a)').replace('class="formul"', 'class="formul" style="font-size:14.5px;padding:4px 9px"')
    + kosul('a pozitif sayı'),
    ornek(1, 'A(2, −5) noktası 4 birim sola ötelenirse görüntüsü ne olur?', ['(2 − 4, −5)'], '(−2, −5)'),
    ornek(2, 'B(−1, 3) noktası 6 birim sağa, 5 birim aşağı ötelenirse?', ['(−1 + 6, 3 − 5)'], '(5, −2)'),
    dene('C(4, 1) noktası 3 birim yukarı ötelenirse görüntüsü ne olur?', '(4, 4)')
    + dene('D(0, −2) noktası 5 birim sola ötelenirse görüntüsü ne olur?', '(−5, −2)')
    + dene('E(3, 2) noktasının görüntüsü (−1, 6) ise hangi öteleme yapılmıştır?', '4 birim sola, 4 birim yukarı')
    + hata('K(2, 5) noktasını 3 birim sola ötele.', '(2, 2)', '(−1, 5)', 'Sola gitmek y’yi değil, x’i azaltır.'))


# ================= 3. Yansıma: dik ve eşit uzaklık =================
S3P = [(1, 1), (5, 2), (3, 3), (3, 5)]
S3Q = dikey(S3P, 7)
g = Izgara(0, 14, 0, 6, 34)
g.cz((7, 0), (7, 6), A, 3.5)
g.cok(S3P)
g.cok(S3Q, SARI, A)
for (x, y), ad in ((S3P[0], 'A'), (S3P[2], 'B'), (S3P[3], 'C')):
    g.cz((x, y), (14 - x, y), KOYU, 1.3, True)
    g.dikisaret(7, y, 1, 1)
    u = 7 - x
    g.yazi((x + 7) / 2, y, f'{u} br', K, 13, dy=-5)
    g.yazi((21 - x) / 2, y, f'{u} br', A, 13, dy=-5)
    g.nokta((x, y), ad, KK, -6, -7, 14, 'end')
    g.nokta((14 - x, y), ad + '′', A, 6, -7, 14)
g.yazi(7, 6, 'd', A, 16, 'start', dx=8, dy=14)
B3 = kutu(3, 'Yansıma', 'Nokta ile görüntüsünü birleştiren doğru parçası simetri doğrusuna diktir; iki uç doğruya eşit uzaktır.',
    g.svg() + kosul('d simetri doğrusudur. Her köşeden d’ye dik say, karşı tarafta aynı sayıda kare ilerle.'),
    ornek(1, 'P noktası simetri doğrusuna 4 br uzaktadır. P ile görüntüsü arası kaç br’dir?', ['4 + 4'], '8 br'),
    ornek(2, 'A ile görüntüsü A′ arası 14 br ise A, simetri doğrusuna kaç br uzaktadır?', ['14 : 2'], '7 br'),
    dene('Simetri doğrusuna 9 br uzaktaki bir nokta, görüntüsüne kaç br uzaktadır?', '18')
    + dene('Simetri doğrusunun üzerindeki bir noktanın görüntüsü nerededir?', 'kendisi')
    + dene('B ile görüntüsü arası 5 br ise B doğruya kaç br uzaktadır?', '2,5')
    + hata('Simetri doğrusu yatay ise', 'Noktayı sağa ya da sola taşı.', 'Yukarı–aşağı say.', 'Sayma yönü doğruya dik olmalıdır.'))


# ================= 4. Eksenlere göre yansıma =================
A0 = (4, 3)
Ax, Ay = yx([A0])[0], yy([A0])[0]
g = Izgara(-8, 8, -4, 4, 28, 'eksen', pay=20)
g.cz(A0, Ax, K, 2.4, True)
g.cz(A0, Ay, A, 2.4, True)
g.nokta(A0, 'A' + nk(A0), KK)
g.nokta(Ax, 'A₁' + nk(Ax), K, 8, 17)
g.nokta(Ay, 'A₂' + nk(Ay), A, -8, -8, 14, 'end')
g.yazi(4, 1.5, 'x eksenine göre', K, 12.5, 'start', dx=6)
g.yazi(-2, 3, 'y eksenine göre', A, 12.5, dy=17)
assert yx([(-2, 5)]) == [(-2, -5)] and yy([(6, -1)]) == [(-6, -1)] and yy([(-3, -4)]) == [(3, -4)] and yx([(0, 7)]) == [(0, -7)] and yx([(5, 2)]) == [(5, -2)] and yy([(3, 4)]) == [(-3, 4)]
B4 = kutu(4, 'Eksenlere Göre Yansıma', 'Yansımada eksen boyunca giden koordinat aynı kalır, öbürünün işareti değişir.',
    g.svg() + ff('x eksenine göre: (x, y) → (x, −y)', 'y eksenine göre: (x, y) → (−x, y)'),
    ornek(1, 'B(−2, 5) noktasının x eksenine göre görüntüsü nedir?', ['x aynı, y’nin işareti değişir.'], '(−2, −5)'),
    ornek(2, 'C(6, −1) noktasının y eksenine göre görüntüsü nedir?', ['y aynı, x’in işareti değişir.'], '(−6, −1)'),
    dene('D(−3, −4) noktasının y eksenine göre görüntüsü nedir?', '(3, −4)')
    + dene('E(0, 7) noktasının x eksenine göre görüntüsü nedir?', '(0, −7)')
    + dene('F(5, 2) noktasının görüntüsü (5, −2) ise hangi eksene göre yansımıştır?', 'x ekseni')
    + hata('(3, 4) noktasını y eksenine göre yansıt.', '(3, −4)', '(−3, 4)', 'y ekseninin karşısına geçerken x’in işareti değişir.'))


# ================= 5. Öteleme ile yansımayı ayırt etme: noktalı kâğıt =================
F = [(1, 1), (2, 1), (2, 3), (4, 4), (2, 5), (1, 5)]
Fo = otele(F, 6, 0)
Fy = dikey(F, 9.5)
assert norm(F) == norm(Fo) and norm(F) != norm(Fy)
g = Izgara(0, 19, 0, 7, 29, 'nokta')
g.cok(F)
g.cok(Fo, '#d8f0d0', '#12894f')
g.cok(Fy, SARI, A)
for x, t, r in ((2.5, 'şekil', KK), (8.5, 'öteleme', '#12894f'), (16.5, 'yansıma', A)):
    g.yazi(x, 6, t, r, 15)
g.yazi(8.5, 0, 'yön aynı', '#12894f', 13)
g.yazi(16.5, 0, 'yön ters', A, 13)
B5 = kutu(5, 'Öteleme mi, Yansıma mı?', 'İki dönüşümde de şekil ile görüntüsü eştir. Ötelemede yön aynı kalır, yansımada ters döner.',
    g.svg() + ff('uzunluklar aynı', 'açılar aynı', 'alan ve çevre aynı'),
    ornek(1, 'Çevresi 18 cm olan bir çokgen yansıtılırsa görüntüsünün çevresi kaç cm olur?', ['Görüntü, şekle eştir.'], '18 cm'),
    ornek(2, 'ABC üçgeninde A açısı 50°’dir. Yansıma sonrası A′ açısı kaç derecedir?', ['Karşılıklı açılar eştir.'], '50°'),
    dene('Alanı 20 cm² olan şekil yansıtılırsa görüntüsünün alanı kaç cm² olur?', '20')
    + dene('|AB| = 6 cm olan şekil ötelenirse |A′B′| kaç cm olur?', '6')
    + dene('Sağı gösteren bir ok düşey bir doğruya göre yansıtılırsa nereyi gösterir?', 'solu')
    + hata('Görüntü ters dönmüş görünüyor.', 'Yönü değiştiyse eş değildir.', 'Yine eştir.', 'Yansıma yönü çevirir, ölçüleri değiştirmez.'))


# ================= 6. Ardışık iki öteleme =================
T = [(1, 1), (4, 1), (1, 3)]
T1 = otele(T, 8, 3)
T2 = otele(T1, 7, -2)
assert T2 == otele(T, 15, 1)
g = Izgara(0, 20, 0, 7, 30, 'nokta')
g.cok(T)
g.cok(T1, BEYAZ, K, 2, True)
g.cok(T2, SARI, A)
g.ok(T[2], T1[2], K, 2.4, False, 3)
g.ok(T1[2], T2[2], K, 2.4, False, 3)
g.ok(T[0], T2[0], A, 2.4, True, 3)
g.yazi(4, 5, '① 8 sağa, 3 yukarı', K, 13.5, dy=-6)
g.yazi(12.5, 5, '② 7 sağa, 2 aşağı', K, 13.5, 'start', dy=-16)
g.yazi(9, 1, 'tek öteleme: 15 sağa, 1 yukarı', A, 13.5, dy=16)
assert otn(otn((1, 1), 3, 4), -6, -1) == (-2, 4) and otn(otn((-2, 0), 5, 0), 0, -3) == (3, -3)
B6 = kutu(6, 'Ardışık İki Öteleme', 'İki öteleme art arda yapılırsa sonuç tek bir ötelemeyle de elde edilir.',
    g.svg() + ff('aynı yöndekiler toplanır', 'zıt yöndekiler çıkarılır'),
    ornek(1, '5 birim sağa, sonra 2 birim sola öteleme tek seferde nasıl yapılır?', ['5 − 2 = 3'], '3 birim sağa'),
    ornek(2, 'A(1, 1): önce 3 sağa 4 yukarı, sonra 6 sola 1 aşağı ötele.', ['(4, 5) → (4 − 6, 5 − 1)'], '(−2, 4)'),
    dene('4 birim yukarı ve ardından 7 birim yukarı öteleme, tek hangi ötelemedir?', '11 birim yukarı')
    + dene('2 birim sağa ve ardından 8 birim sola öteleme, tek hangi ötelemedir?', '6 birim sola')
    + dene('B(−2, 0) noktasını 5 birim sağa, sonra 3 birim aşağı ötele.', '(3, −3)')
    + hata('6 birim sola, sonra 4 birim sağa', '10 birim sağa', '2 birim sola', 'Zıt yönler toplanmaz; fark, büyük olanın yönündedir.'))


# ================= 7. Yansıma ve öteleme: sıra =================
A0 = (2, 1)
a1 = yx([A0])[0]
a2 = otn(a1, 0, 3)
b1 = otn(A0, 0, 3)
b2 = yx([b1])[0]
assert a2 == (2, 2) and b2 == (2, -4)


def duzlem(ara, son, etiket1, etiket2):
    g = Izgara(-2, 5, -5, 5, 24, 'eksen')
    g.ok(A0, ara, K, 2.6, False, 5)
    x = 3.4
    g.ok((x, ara[1]), (x, son[1]), A, 2.6)
    g.cz(ara, (x, ara[1]), A, 1, True)
    g.cz(son, (x, son[1]), A, 1, True)
    g.nokta(A0, 'A', KK, 7, -6)
    g.nokta(ara, etiket1, K, 7, 5 if ara[1] > 0 else 16)
    g.nokta(son, etiket2, A, -7, -5 if son[1] > 0 else 15, 14, 'end')
    return g.svg()


S7 = yanyana((duzlem(a1, a2, '①', '②'), 'önce x eksenine göre yansıt,<br>sonra 3 birim yukarı ötele<br>② = ' + nk(a2)),
             (duzlem(b1, b2, '①', '②'), 'önce 3 birim yukarı ötele,<br>sonra x eksenine göre yansıt<br>② = ' + nk(b2)))
assert otn(yy([(3, 2)])[0], 5, 0) == (2, 2) and yy(yx([(-4, 1)])) == [(4, -1)] and otn(yx([(1, -3)])[0], -2, 0) == (-1, 3)
assert yy([otn((-2, -2), 4, 0)]) == [(-2, -2)] and otn(yy([(5, 0)])[0], 0, 6) == (-5, 6)
B7 = kutu(7, 'Yansıma ve Öteleme Art Arda', 'İşlemleri verilen sırayla yap; ikinci işlem, ilk görüntüye uygulanır.',
    S7 + kosul('Aynı iki işlem, sıra değişince burada farklı sonuç verdi.'),
    ornek(1, 'C(3, 2): y eksenine göre yansıt, sonra 5 birim sağa ötele.', ['(−3, 2) → (−3 + 5, 2)'], '(2, 2)'),
    ornek(2, 'D(−4, 1): önce x eksenine, sonra y eksenine göre yansıt.', ['(−4, −1) → (4, −1)'], '(4, −1)'),
    dene('E(1, −3): x eksenine göre yansıt, sonra 2 birim sola ötele.', '(−1, 3)')
    + dene('F(−2, −2): 4 birim sağa ötele, sonra y eksenine göre yansıt.', '(−2, −2)')
    + dene('G(5, 0): y eksenine göre yansıt, sonra 6 birim yukarı ötele.', '(−5, 6)')
    + hata('A(2, 1): x eksenine göre yansıt, sonra 3 yukarı.', '(2, −4)', '(2, 2)', 'Önce yansıtılır; öteleme (2, −1) noktasına uygulanır.'))


# ================= 8. Desen ve motif: çini karosu =================
YAPRAK = [(0, 0), (1, 0), (3, 2), (3, 3), (2, 3), (0, 1)]
UC = [(2, 0), (3, 0), (3, 1)]


def karo(g, ox, hepsi=True):
    for P0, d, r in ((YAPRAK, DOLGU, KK), (UC, SARI, A)):
        sol = P0
        for Q in ([sol, dikey(sol, 3), yatay(sol, 3), yatay(dikey(sol, 3), 3)] if hepsi else [sol]):
            g.cok(otele(Q, ox, 0), d, r, 1.6, False, 1)
    g.cok([(ox, 0), (ox + 6, 0), (ox + 6, 6), (ox, 6)], 'none', KK, 2.5)


g1 = Izgara(0, 6, 0, 6, 24, pay=8)
karo(g1, 0, False)
g2 = Izgara(0, 6, 0, 6, 24, pay=8)
karo(g2, 0)
g2.cz((3, 0), (3, 6), KOYU, 1.6, True)
g2.cz((0, 3), (6, 3), KOYU, 1.6, True)
g3 = Izgara(0, 12, 0, 6, 24, pay=8)
karo(g3, 0)
karo(g3, 6)
S8 = yanyana((g1.svg(), '1) motif'), (g2.svg(), '2) yansıtarak karo'), (g3.svg(), '3) öteleyerek desen'))
assert 3 * 4 == 12 and 100 // 20 == 5 and 8 * 5 == 40 and 9 * 2 == 18
B8 = kutu(8, 'Desen ve Motif', 'Çini, seramik ve dokumada bir motif öteleme ve yansımayla çoğaltılır.',
    S8 + kosul('Karonun içinde yansıma, karolar yan yana dizilirken öteleme kullanıldı.'),
    ornek(1, 'Alanı 3 br² olan motif, yansımalarla 4 eş parçaya çoğaltılırsa toplam motif alanı kaç br² olur?', ['4 · 3'], '12 br²'),
    ornek(2, 'Kenarı 20 cm olan kare karolar ötelenerek 1 m’lik şeride dizilirse kaç karo gerekir?', ['100 : 20'], '5'),
    dene('Alanı 5 cm² olan motif ötelenerek 8 kez basılırsa toplam kaç cm² boyanır?', '40')
    + dene('Simetrik bir motifin yarısı 9 br²’dir. Tamamı kaç br²’dir?', '18')
    + dene('Bir kilimde motif yönü hiç değişmeden tekrar ediyor. Hangi dönüşümdür?', 'öteleme')
    + hata('Motifin ayna görüntüsü yan yana konmuş.', 'öteleme', 'yansıma', 'Ötelemede motif ters dönmez.'))

yaz(D, PID, 'Dönüşüm Geometrisi', 'Dönüşüm Geometrisi – Konu Özeti',
    ['Öteleme', 'Koordinatta öteleme', 'Yansıma', 'Eksenlere göre yansıma', 'Ardışık dönüşümler', 'Desen ve motif'],
    '', 'DÖNÜŞÜM GEOMETRİSİ', [[B1], [B2], [B3], [B4], [B5], [B6], [B7], [B8]], sinav='LGS', ders='8. Sınıf Matematik', tema='lgs')
