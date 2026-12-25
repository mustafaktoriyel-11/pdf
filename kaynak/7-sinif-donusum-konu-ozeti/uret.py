"""7. Sınıf Yansıma Dönüşümü, Orta Dikme ve Açıortay konu özeti (8 kutu, 8 sayfa). Kullanım: python3 uret.py  ->  konu-ozeti.html"""
import os, sys, math
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.path.insert(0, D)
sys.dont_write_bytecode = True
from ayt_ozet import kutu, ornek, yaz, YOK, VAR
from ciz import *

PID = '7-sinif-donusum-konu-ozeti'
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
            f'<div style="flex:1;min-height:38px;display:flex;flex-direction:column;margin:0 12px 9px;border:1px dashed #9fc9d1;border-radius:10px;'
            f'background:#fff radial-gradient(#b4d3d9 1px,transparent 1.2px) 0 0/18px 18px"><span style="align-self:flex-start;background:#fff;padding:2px 8px;border-radius:10px;font-size:12px;color:{SOLUK}">İşlem alanın</span></div>')


def aciklama(m):
    return f'<div class="kural" style="font-size:13px;font-weight:400;color:#222">{m}</div>'


# ================= 1. Yansıma ve simetri doğrusu: göldeki görüntü =================
def gol():
    su = 128
    dag = [(150, su), (255, 30), (305, 76), (345, 48), (430, su)]
    cam = [(480, su), (480, 108), (458, 108), (495, 72), (472, 72), (504, 34), (536, 72), (513, 72), (550, 108), (528, 108), (528, su)]

    def alt(ps):
        r = [yans(p, (0, su), (1, su)) for p in ps]
        return [(float(x), float(y)) for x, y in r]
    g = [kutu_(70, su, 540, 108, '#e6f4fb', '#e6f4fb')]
    g += [cok(dag), cok(cam, '#bfe3c9'), cok(alt(dag), '#dcf2f5', '#6aa9b5', 1.5), cok(alt(cam), '#dcefe0', '#6aa9b5', 1.5)]
    g += [eksen(70, su, 610, su)]
    g += [yazi(108, 60, 'şekil', 15, KK), yazi(108, 196, 'görüntü', 15, KK), yazi(618, su + 5, 'd', 18, A, 'start')]
    p, q = (255, 30), (255, 2 * su - 30)
    g += [cz(*p, *q, KOYU, 1.2, True), nokta(*p), nokta(*q), diklik(255, su, 1, -1), centik(p, (255, su)), centik((255, su), q),
          yazi(255, 20, 'T', 15), yazi(255, 246, 'T′', 15)]
    return svg(660, 250, *g)


B1 = kutu(1, 'Yansıma ve Simetri Doğrusu',
    'Bir şeklin bir doğruya göre ayna görüntüsünü almaya yansıma, o doğruya simetri doğrusu denir.',
    gol() + aciklama('Kâğıdı <b>d</b> doğrusundan katlarsan şekil ile görüntüsü üst üste gelir. Bir şeklin iki yarısı katlanınca<br>çakışıyorsa o katlama çizgisi şeklin simetri doğrusudur. T′, “T üssü” diye okunur.'),
    ornek(1, 'Bir karenin kaç simetri doğrusu vardır?', ['2 tanesi kenar ortalarından,', '2 tanesi köşelerden geçer.'], '4 simetri doğrusu'),
    ornek(2, 'Kare olmayan bir dikdörtgeni köşegeninden katlarsan yarılar çakışır mı?', ['Köşeler dışarıda kalır, çakışmaz.'], 'Hayır; köşegen simetri doğrusu değildir.'),
    dene('A harfinin kaç simetri doğrusu vardır?', '1') + dene('H harfinin kaç simetri doğrusu vardır?', '2')
    + dene('Eşkenar üçgenin kaç simetri doğrusu vardır?', '3')
    + hata('Kare olmayan dikdörtgenin kaç simetri doğrusu vardır?', '4', '2', 'Yalnız kenar ortalarından geçen iki doğru katlanınca çakışır.'))


# ================= 2. Nokta ve doğru parçası =================
def nokta_yans():
    z = Kare(122, 24, 14, 7, 30)
    d = 7
    Ap, Bp = (2, 2), (5, 5)
    A1, B1_ = yans(Ap, (d, 0), (d, 1)), yans(Bp, (d, 0), (d, 1))
    g = [z.zemin(), z.eksen((d, -.4), (d, 7)), yazi(z.P((d, 0))[0] + 12, 18, 'd', 17, A)]
    g += [cz(*z.P(Ap), *z.P(Bp), KK, 3.2), cz(*z.P(A1), *z.P(B1_), A, 3.2)]
    for p, q, ad in ((Ap, A1, 'A'), (Bp, B1_, 'B')):
        y = p[1]
        g += [cz(*z.P(p), *z.P(q), KOYU, 1.3, True), diklik(z.P((d, y))[0], z.P((d, y))[1], -1, -1, 9),
              centik(z.P(p), z.P((d, y))), centik(z.P((d, y)), z.P(q))]
        u = d - p[0]
        dy = 20 if ad == 'B' else -8
        g += [z.nokta(p, ad, -12, dy, KK, 16), z.nokta(q, ad + '′', 14, dy, A, 16)]
        alt = 19 if ad == 'B' else -8
        g += [yazi(z.P((d - u / 2, y))[0], z.P((0, y))[1] + alt, f'{u} br', 14, KK),
              yazi(z.P((d + u / 2, y))[0], z.P((0, y))[1] + alt, f'{u} br', 14, A)]
    return svg(660, 240, *g)


assert yans((2, 2), (7, 0), (7, 1)) == (12, 2) and yans((5, 5), (7, 0), (7, 1)) == (9, 5)
B2 = kutu(2, 'Nokta ve Doğru Parçasının Yansıması',
    'Nokta ile görüntüsü, simetri doğrusuna dik olan aynı doğru üzerinde ve doğruya eşit uzaklıktadır.',
    nokta_yans() + aciklama('<b>Dik</b>: doğruyla 90° yapan yön. Uzaklık hep bu yönde ölçülür.<br>Bir doğru parçasını yansıtmak için iki ucunu yansıtıp görüntüleri birleştir: [AB] → [A′B′].'),
    ornek(1, 'P noktası d doğrusuna 6 cm uzaktadır. P ile görüntüsü P′ arası kaç cm’dir?', ['6 cm bu yanda, 6 cm öbür yanda'], '6 + 6 = 12 cm'),
    ornek(2, 'R ile görüntüsü R′ arası 18 cm ise R′ noktası doğruya kaç cm uzaktadır?', ['İki uzaklık eşittir.'], '18 : 2 = 9 cm'),
    dene('S noktası doğruya 4,5 cm uzaktaysa |SS′| kaç cm’dir?', '9') + dene('|TT′| = 15 cm ise T doğruya kaç cm uzaktadır?', '7,5')
    + dene('M noktası simetri doğrusunun üzerindeyse |MM′| kaç cm’dir?', '0 (M′ = M)')
    + hata('Noktadan doğruya eğik bir yol çizip aynı boyu karşıya taşımak', 'eğik ölç', 'dik ölç', 'Görüntü, doğruya dik inen yolun devamındadır.'))
assert 6 + 6 == 12 and 18 / 2 == 9 and 4.5 * 2 == 9 and 15 / 2 == 7.5


# ================= 3. Kareli kâğıtta şekil =================
def sekil_yans():
    z = Kare(14, 30, 12, 7, 28)
    S = [(1, 1), (4, 1), (4, 3), (2, 6), (1, 6)]
    T = [yans(p, (6, 0), (6, 1)) for p in S]
    g = [yazi(z.P((6, 0))[0], 17, 'dikey doğru: yana doğru say', 14), z.zemin(), z.cok(S), z.cok(T, SARI, A), z.eksen((6, -.2), (6, 7.2))]
    g += [z.nokta((1, 1), 'A', -10, -5), z.nokta((11, 1), 'A′', 14, -5, A), z.nokta((4, 3), 'B', 11, 16), z.nokta((8, 3), 'B′', -13, 16, A)]
    w = Kare(410, 30, 8, 8, 28)
    U = [(1, 2), (1, 6), (3, 6)]
    V = [yans(p, (0, 0), (1, 1)) for p in U]
    assert V == [(2, 1), (6, 1), (6, 3)]
    g += [yazi(w.P((4, 0))[0], 17, 'eğik doğru: karelerin köşesinden', 13.5), w.zemin(), w.cok(U), w.cok(V, SARI, A), w.eksen((0, 0), (8, 8))]
    g += [cz(*w.P((1, 2)), *w.P((2, 1)), KOYU, 1.6, True), w.nokta((1, 2), 'C', -11, 4), w.nokta((2, 1), 'C′', 0, -8, A)]
    return svg(650, 258, *g)


B3 = kutu(3, 'Kareli Kâğıtta Şeklin Yansıması',
    'Her köşeyi tek tek yansıt, sonra görüntü köşelerini aynı sırayla birleştir.',
    sekil_yans() + aciklama('① Köşeden doğruya dik yönde kaç birim olduğunu say. ② Karşıya o kadar say. ③ Köşeleri birleştir.<br>Eğik doğruda dik yön de eğiktir: C ile C′ küçük karelerin öbür köşegeni üzerindedir.'),
    ornek(1, 'Bir köşe, dikey doğrunun 3 birim solunda ve alttan 2. çizgidedir. Görüntüsü nerede?', ['Dikey doğru: yükseklik değişmez.'], '3 birim sağda, yine 2. çizgide'),
    ornek(2, 'Bir köşe, yatay simetri doğrusunun 4 birim üstündedir. Görüntüsü nerede?', ['Yatay doğru: aşağı doğru say.'], '4 birim altında, aynı hizada'),
    dene('Dikey doğrunun 5 birim sağındaki köşenin görüntüsü nerede?', '5 birim solda')
    + dene('Yatay doğrunun 2 birim altındaki köşe ile görüntüsü arası kaç birimdir?', '4')
    + dene('Beşgen bir şekli yansıtmak için kaç köşeyi yansıtman yeter?', '5')
    + hata('Dikey doğruya göre yansıtırken', 'şekli aynen kaydır', 'sağı solu çevir', 'Doğruya yakın köşenin görüntüsü de doğruya yakın olur.'))


# ================= 4. Eşlik =================
def eslik():
    z = Kare(70, 16, 16, 6, 33)
    S = [(1, 5), (6, 5), (6, 1)]
    T = [yans(p, (8, 0), (8, 1)) for p in S]
    g = [z.cok(S), z.cok(T, SARI, A), z.eksen((8, -.3), (8, 6.2)), yazi(z.P((8, 0))[0] + 13, 18, 'd', 17, A)]
    for ps, r, us_ in ((S, KK, ''), (T, A, '′')):
        a, b, c = [z.P(p) for p in ps]
        y = 1 if not us_ else -1
        g += [yazi(a[0] - 14 * y, a[1] + 16, 'A' + us_, 16, r), yazi(b[0] + 12 * y, b[1] + 16, 'B' + us_, 16, r),
              yazi(c[0] + 12 * y, c[1] - 4, 'C' + us_, 16, r)]
        g += [yazi((a[0] + b[0]) / 2, a[1] + 20, '5 cm', 15, r), yazi(b[0] + 12 * y, (b[1] + c[1]) / 2 + 5, '4 cm', 15, r, 'start' if y > 0 else 'end'),
              yazi((a[0] + c[0]) / 2 - 24 * y, (a[1] + c[1]) / 2 - 4, '6,4 cm', 15, r)]
        g += [diklik(b[0], b[1], -y, -1, 12, r), yay(a, 34, 0 if y > 0 else 141, 39 if y > 0 else 180, r, 2.2)]
    return svg(660, 232, *g)


assert abs(math.hypot(5, 4) - 6.4) < .01
B4 = kutu(4, 'Şekil ile Görüntüsü Eştir',
    'Yansıma uzunlukları ve açıları değiştirmez; yalnız şeklin yönünü ters çevirir.',
    eslik() + aciklama('<b>Eş</b> şekiller üst üste konunca tam çakışır. Katlayınca A ile A′, B ile B′, C ile C′ çakışır.<br>Bu yüzden |AB| = |A′B′| olur (|AB|: AB’nin uzunluğu) ve A açısı A′ açısına eşittir.'),
    ornek(1, 'Kenarları 7 cm, 8 cm ve 9 cm olan üçgenin yansımasının çevresi kaç cm’dir?', ['Kenarlar aynı kalır.'], '7 + 8 + 9 = 24 cm'),
    ornek(2, 'Alanı 30 cm² olan dörtgenin görüntüsünün alanı kaçtır?', ['Eş şekillerin alanları eşittir.'], '30 cm²'),
    dene('Ölçüsü 75° olan açının yansımadaki görüntüsü kaç derecedir?', '75°')
    + dene('Kenarı 6 cm olan karenin görüntüsünün çevresi kaç cm’dir?', '24')
    + dene('Bir üçgen ile görüntüsünün çevreleri toplamı 34 cm ise üçgenin çevresi?', '17 cm')
    + hata('d’den uzaktaki şeklin görüntüsü nasıl olur?', 'daha küçük', 'aynı boyda', 'Uzaklık, görüntünün yerini belirler; boyunu değiştirmez.'))


# ================= 5. Simetrik mi? =================
def simetrik_mi():
    F = [(0, 0), (3, 1), (2, 2), (2, 4), (0, 4)]
    g = []
    for x0, baslik, T, ok in ((14, 'Simetrik ✓', [(8 - x, y) for x, y in F], True), (356, 'Eş ama simetrik değil ✗', [(x + 5, y) for x, y in F], False)):
        z = Kare(x0, 30, 10, 6, 29)
        S = [(x + 1, y + 1) for x, y in F]
        U = [(x + 1, y + 1) for x, y in T]
        g += [yazi(z.P((5, 0))[0], 18, baslik, 15, '#12894f' if ok else A), z.zemin(), z.cok(S), z.cok(U, SARI, A)]
        ortalar = []
        for i, ad in ((0, 'A'), (1, 'B'), (4, 'C')):
            p, q = S[i], U[i]
            m = ((p[0] + q[0]) / 2, p[1])
            ortalar.append(m[0])
            g += [cz(*z.P(p), *z.P(q), KOYU, 1.2, True), z.nokta(m, '', r=4.5, renk=A)]
            g += [z.nokta(p, ad, -10, -4), z.nokta(q, ad + '′', 12, -4, A)]
        if ok:
            assert len(set(ortalar)) == 1
            g += [z.eksen((5, -.1), (5, 6.1))]
        else:
            assert len(set(ortalar)) > 1
    return svg(660, 208, *g)


B5 = kutu(5, 'Simetrik mi? Simetri Doğrusunu Bul',
    'Karşılıklı köşeleri birleştiren parçaların orta noktaları, hepsine dik tek bir doğru üzerindeyse şekiller simetriktir.',
    simetrik_mi() + aciklama('Simetri doğrusunu bulmak için: eşlenen iki noktayı birleştir, ortasını işaretle, oradan dik doğru çiz.<br>Sağdaki şekiller eştir ama yalnız yer değiştirmiştir; turuncu orta noktalar tek doğruya dizilmez.'),
    ornek(1, 'Bir sırada A noktası soldan 2., görüntüsü A′ ise 10. çizgidedir. Dikey simetri doğrusu kaçıncı çizgide?', ['Aralarında 8 birim; yarısı 4'], '2 + 4 = 6. çizgi'),
    ornek(2, 'Simetri doğrusu 7. çizgide, B noktası 3. çizgidedir. B′ kaçıncı çizgidedir?', ['B doğruya 4 birim uzak'], '7 + 4 = 11. çizgi'),
    dene('A 1. çizgide, A′ 13. çizgide ise simetri doğrusu kaçıncı çizgide?', '7.')
    + dene('Doğru 9. çizgide, C 14. çizgide ise C′ kaçıncı çizgide?', '4.')
    + dene('|DD′| = 10 birim, |EE′| = 4 birim ve ikisi aynı doğruya göre simetrik. D, doğruya E’den kaç birim daha uzak?', '3')
    + hata('“İki şekil eşse simetriktir.”', 'her zaman', 'her zaman değil', 'Simetri için eşlik yetmez; yerleri de ayna gibi olmalıdır.'))
assert (2 + 10) / 2 == 6 and 2 * 7 - 3 == 11 and (1 + 13) / 2 == 7 and 2 * 9 - 14 == 4 and 10 / 2 - 4 / 2 == 3


# ================= 6. Orta dikme =================
def od():
    g = []
    for i, (x, t) in enumerate(((112, '① A’dan yay çiz'), (332, '② B’den aynı açıklık'), (552, '③ Kesişimleri birleştir'))):
        g += [orta_dikme(x, 112, 78, i + 1, True, 15), yazi(x, 240, t, 14)]
    g += [cz(222, 14, 222, 244, '#a9d6de', 1.2), cz(442, 14, 442, 244, '#a9d6de', 1.2)]
    return svg(664, 248, *g)


B6 = kutu(6, 'Orta Dikme Çizimi',
    'Orta dikme, doğru parçasını ortasından dik kesen doğrudur; o parçanın simetri doğrusudur.',
    od() + aciklama('Yalnız <b>pergel</b> ve <b>ölçüsüz cetvel</b> kullanılır. Pergel açıklığı AB’nin yarısından büyük olmalı ve iki uçta aynı kalmalı.<br>Katlayınca A, B’nin üstüne gelir. Bu yüzden orta dikme üzerindeki her nokta A’ya ve B’ye eşit uzaklıktadır.'),
    ornek(1, '|AB| = 14 cm’dir. Orta dikme AB’yi M noktasında keserse |AM| kaç cm’dir?', ['M orta noktadır.'], '14 : 2 = 7 cm'),
    ornek(2, 'P noktası AB’nin orta dikmesindedir. |PA| = 9 cm ise |PB| kaç cm’dir?', ['P, iki uca eşit uzaklıktadır.'], '9 cm'),
    dene('|MB| = 4,5 cm ise |AB| kaç cm’dir? (M orta nokta)', '9')
    + dene('Orta dikme ile AB arasındaki açı kaç derecedir?', '90°')
    + dene('|AB| = 8 cm için pergel 3 cm açılırsa yaylar kesişir mi?', 'Hayır (4 cm’den büyük olmalı)')
    + hata('B’den çizerken pergel açıklığını değiştirmek', 'farklı açıklık', 'aynı açıklık', 'Açıklık farklıysa kesişim noktaları A’ya ve B’ye eşit uzaklıkta olmaz.'))
assert 14 / 2 == 7 and 4.5 * 2 == 9 and 3 < 8 / 2


# ================= 7. Açıortay =================
def ao():
    g = []
    for i, (x, t) in enumerate(((36, '① O’dan yay: D ve E'), (254, '② D ve E’den eşit yay'), (472, '③ [OF ışınını çiz'))):
        g += [aciortay((x, 172), 56, 180, i + 1), yazi(x + 80, 214, t, 14)]
    g += [cz(222, 14, 222, 218, '#a9d6de', 1.2), cz(442, 14, 442, 218, '#a9d6de', 1.2)]
    return svg(664, 222, *g)


B7 = kutu(7, 'Açıortay Çizimi',
    'Açıortay, açıyı iki eş açıya ayıran ışındır; açının simetri doğrusu üzerindedir.',
    ao() + aciklama('① O merkezli yay kolları D ve E’de keser: |OD| = |OE|. ② D ve E merkezli, aynı açıklıkta iki yay F’de kesişir.<br>③ O’dan F’ye ışın çiz: [OC açıortaydır. Katlayınca D ile E, iki kol da üst üste gelir.'),
    ornek(1, '70°’lik bir açının açıortayı çiziliyor. Oluşan açıların her biri kaç derecedir?', ['İki açı eştir.'], '70° : 2 = 35°'),
    ornek(2, '[OC açıortaydır ve AOC açısı 28°’dir. AOB açısının tamamı kaç derecedir?', ['İki eş parça'], '28° · 2 = 56°'.replace('·', '×')),
    dene('130°’lik açının açıortayı her yanda kaç derece bırakır?', '65°')
    + dene('Açıortayın ayırdığı parçalardan biri 41° ise açının tamamı?', '82°')
    + dene('Bir dik açının açıortayı kollarla kaç derecelik açı yapar?', '45°')
    + hata('Kolları uzun çizilmiş açı', 'daha büyüktür', 'kola bağlı değil', 'Açıyı kolların boyu değil, kollar arasındaki açıklık belirler.'))
assert 70 / 2 == 35 and 28 * 2 == 56 and 130 / 2 == 65 and 41 * 2 == 82 and 90 / 2 == 45


# ================= 8. Sanatta ve doğada simetri: ardışık yansımayla kilim =================
MOTIF = [(0, 3), (1, 3), (1, 2), (2, 2), (2, 1), (3, 1), (3, 0), (4, 0), (2, 4), (3, 3), (4, 2), (4, 4)]


def kilim():
    def parca(x0, y0, yatay, dikey, koyu):
        z = Kare(x0, y0, 5, 5, 22)
        hs = [((4 - i) if yatay else i, (4 - j) if dikey else j) for i, j in MOTIF]
        return z.zemin() + z.boya(hs, K if koyu else A)
    g = [parca(14, 66, False, False, True), yazi(69, 58, 'motif', 14),
         yazi(148, 122, '→', 26, A),
         parca(172, 66, False, False, True), parca(282, 66, True, False, False), eksen(282, 52, 282, 188),
         yazi(282, 46, '① dikey doğru', 13.5, A),
         yazi(416, 122, '→', 26, A),
         parca(438, 14, False, False, True), parca(548, 14, True, False, True),
         parca(438, 124, False, True, True), parca(548, 124, True, True, True), eksen(548, 4, 548, 244), eksen(428, 124, 668, 124),
         yazi(548, 260, '② yatay doğru', 13.5, A)]
    return svg(670, 266, *g)


B8 = kutu(8, 'Sanatta ve Doğada Simetri',
    'Bir motifi art arda yansıtarak kilim, çini ve süsleme desenleri yapılır.',
    kilim() + aciklama('Önce motif dikey doğruya göre, sonra oluşan ikili yatay doğruya göre yansıtıldı.<br>Kelebeğin kanatları, bazı yapraklar ve cami çinilerindeki pek çok motif de yaklaşık olarak simetriktir.'),
    ornek(1, 'Türk bayrağının simetri doğrusu yatay mıdır, dikey midir?', ['Ay-yıldız üstten alta katlanınca', 'kendi üstüne gelir.'], 'Yatay'),
    ornek(2, 'Bir motif dikey doğruda, sonra ikisi birlikte yatay doğruda yansıtılıyor. Kaç motif olur?', ['1 → 2 → 4'], '4 motif'),
    dene('4 motifli desen bir doğruda daha yansıtılıp yana eklenirse kaç motif olur?', '8')
    + dene('Yukarıdaki dörtlü kilim deseninin yatay ve dikey kaç simetri doğrusu vardır?', '2')
    + dene('1 motifte 12 boyalı kare varsa dörtlü desende kaç boyalı kare olur?', '48')
    + hata('Motifi çevirmeden yana kopyalamak', 'aynen kopyala', 'ters çevir', 'Yansımada motifin doğruya yakın tarafı görüntüde de doğruya yakındır.'))
assert len(MOTIF) == 12 and 12 * 4 == 48 and 4 * 2 == 8

yaz(D, PID, 'Yansıma, Orta Dikme, Açıortay', 'Yansıma ve Açıortay – Konu Özeti',
    ['Simetri doğrusu', 'Kareli kâğıtta yansıma', 'Orta dikme', 'Açıortay', 'Sanatta simetri'],
    '', 'DÖNÜŞÜM', [[B1], [B2], [B3], [B4], [B5], [B6], [B7], [B8]], sinav='7. Sınıf', ders='7. Sınıf Matematik', tema='lgs')
