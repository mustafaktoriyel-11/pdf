"""7. Sınıf Yansıma, Orta Dikme ve Açıortay yeni nesil test (20 soru, 4 şık). Kullanım: python3 uret.py  ->  test.html
Her cevap sorunun verilerinden (koordinat, uzunluk, açı) yeniden hesaplanır; yalnız bir şıkkın doğru olduğu assert ile denetlenir."""
import os, sys, math
from collections import Counter
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.path.insert(0, os.path.join(D, '..', '7-sinif-donusum-konu-ozeti'))
sys.dont_write_bytecode = True
from ayt_ozet import TEMALAR
from ciz import *
from ciz import svg as _svg

PID = '7-sinif-donusum-yeni-nesil-test'


def svg(w, h, *g):
    assert w <= 322
    return _svg(w, h, *g).replace(' class="graf"', '')


def olcu(x1, y, x2, m, alt=True):
    g = cz(x1, y, x2, y, KOYU, 1.1) + cz(x1, y - 5, x1, y + 5, KOYU, 1.1) + cz(x2, y - 5, x2, y + 5, KOYU, 1.1)
    return g + yazi((x1 + x2) / 2, y + 18 if alt else y - 7, m, 14)


SORU = []


def ekle(metin, sekil, sor, siklar, dogru, cozum, senaryo=False, sirali=True):
    """siklar: [(yazı, değer)]; dogru: soru verilerinden hesaplanan değer; yalnız bir şık ona eşit olmalı."""
    n = len(SORU) + 1
    assert len(siklar) == 4 and len({s for s, _ in siklar}) == 4, n
    degerler = [d for _, d in siklar]
    uyan = [i for i, d in enumerate(degerler) if d == dogru]
    assert len(uyan) == 1, (n, uyan)
    if sirali:
        assert all(a < b for a, b in zip(degerler, degerler[1:])), (n, 'şıklar sıralı değil')
    SORU.append(dict(metin=metin, sekil=sekil, sor=sor, sik=[s for s, _ in siklar], harf='ABCD'[uyan[0]],
                     cozum=cozum, senaryo=senaryo))


def kume(ps):
    return frozenset((int(x), int(y)) for x, y in ps)


def yk(ps, a, b):
    return kume(yans(p, a, b) for p in ps)


# ===== 1 hangi çift simetrik =====
S = [(0, 0), (3, 0), (3, 1), (1, 1), (1, 3), (0, 3)]


def yer(ps, dx, dy):
    return [(x + dx, y + dy) for x, y in ps]


def cift(sol, sag):
    z = Kare(4, 8, 8, 5, 15)
    return svg(128, 90, z.zemin(), z.cok(sol, DOLGU, KK, 1.6), z.cok(sag, SARI, A, 1.6), eksen(*z.P((4, -.4)), *z.P((4, 5.4)), A, 2.2))


sol = yer(S, 0, 1)
dogru_sag = [(8 - x, y) for x, y in sol]
adaylar = [yer(sol, 4, 0), yer(dogru_sag, 0, -1), [(x, 5 - y) for x, y in dogru_sag], dogru_sag]
assert len({kume(a) for a in adaylar}) == 4
ekle('Kareli kâğıtların her birinde iki boyalı şekil ve bir <b>d</b> doğrusu çizilmiştir.', '',
     'Hangisinde iki şekil d doğrusuna göre simetriktir?',
     [(cift(sol, a), kume(a) == yk(sol, (4, 0), (4, 1))) for a in adaylar], True,
     'Yalnız D’de karşılıklı köşeler d’ye eşit uzaklıkta ve aynı hizadadır.', sirali=False)

# ===== 2 aynı dikme üzerinde iki nokta =====
kd, ld = 3, 8
s2 = svg(310, 96, cz(10, 46, 300, 46, KOYU, 1.3, True), eksen(170, 8, 170, 88), yazi(182, 18, 'd', 16, A),
         nokta(30, 46), nokta(120, 46), nokta(220, 46, A), yazi(30, 36, 'L'), yazi(120, 36, 'K'), yazi(220, 36, 'K′', 15, A),
         diklik(170, 46, -1, -1, 9), olcu(120, 62, 170, f'{kd} cm'), olcu(30, 82, 170, ''), yazi(75, 77, f'{ld} cm', 14))
ekle('L ve K noktaları, d doğrusuna dik olan aynı doğru üzerindedir. K′ noktası, K’nin d’ye göre yansımasıdır.', s2,
     '|K′L| kaç santimetredir?', [('5', 5), ('8', 8), ('11', 11), ('16', 16)], abs(yans((-kd, 0), (0, 0), (0, 1))[0] - (-ld)),
     'K′, d’nin öbür yanında 3 cm uzaktadır: 8 + 3 = 11 cm')


# ===== 3 simetri doğrusu olan kartlar =====
def simetrisi_var(ps):
    """çokgenin en az bir simetri doğrusu var mı: ağırlık noktasından geçen aday doğruların hepsi denenir."""
    n = len(ps)
    cx, cy = sum(x for x, _ in ps) / n, sum(y for _, y in ps) / n
    aday = list(ps) + [((ps[i][0] + ps[(i + 1) % n][0]) / 2, (ps[i][1] + ps[(i + 1) % n][1]) / 2) for i in range(n)]
    for ax, ay in aday:
        dx, dy = ax - cx, ay - cy
        u = dx * dx + dy * dy
        if u < 1e-9:
            continue
        goruntu = []
        for x, y in ps:
            t = ((x - cx) * dx + (y - cy) * dy) / u
            goruntu.append((2 * (cx + t * dx) - x, 2 * (cy + t * dy) - y))
        if all(any(math.hypot(gx - x, gy - y) < 1e-6 for x, y in ps) for gx, gy in goruntu):
            return True
    return False


yamuk = [(18, 58), (32, 16), (68, 16), (82, 58)]
paralel = [(8, 56), (30, 22), (96, 22), (74, 56)]
ucurtma = [(50, 6), (74, 26), (50, 68), (26, 26)]
cesit = [(8, 58), (42, 18), (92, 58)]
yarim = [pol((50, 56), 38, a) for a in range(0, 181, 5)]
kartlar = [('ikizkenar yamuk', yamuk), ('paralelkenar', paralel), ('uçurtma', ucurtma), ('çeşitkenar üçgen', cesit), ('yarım daire', yarim)]


def kart(x, y, ad, ps):
    return (kutu_(x, y, 100, 92, '#fff', KK, 1.6, 9) + cok([(x + a, y + b) for a, b in ps])
            + yazi(x + 50, y + 84, ad, 9.6))


s3 = svg(312, 194, *[kart(3 + i * 103, 2, *k) for i, k in enumerate(kartlar[:3])],
         *[kart(55 + i * 103, 100, *k) for i, k in enumerate(kartlar[3:])])
ekle('Aşağıdaki beş kartın her birinde bir şekil vardır.', s3, 'Kaç şeklin en az bir simetri doğrusu vardır?',
     [('2', 2), ('3', 3), ('4', 4), ('5', 5)], sum(simetrisi_var(p) for _, p in kartlar),
     'İkizkenar yamuk, uçurtma ve yarım daire: 3 şekil')

# ===== 4 damga (senaryo) =====
F = [(0, 0), (3, 0), (3, 1), (1, 1), (1, 2), (2, 2), (2, 3), (1, 3), (1, 4), (0, 4)]


def damga(ps, h, w=4, hh=5):
    z = Kare(3, 3, w, hh, h)
    return svg(w * h + 6, hh * h + 6, z.zemin(), z.cok([(x + .5, y + .5) for x, y in ps], K, KK, 1.4))


ayna = [(3 - x, y) for x, y in F]
ters = [(x, 4 - y) for x, y in F]
donuk = [(3 - x, 4 - y) for x, y in F]
ekle('Deniz, bir silgiye şekildeki deseni oyup damga yapıyor. Damga kâğıda basılınca desenin sağı ile solu yer değiştiriyor.',
     damga(F, 24), 'Kâğıtta çıkan iz hangisidir?',
     [(damga(a, 13), kume(a) == yk(F, (1.5, 0), (1.5, 1))) for a in (F, ayna, ters, donuk)], True,
     'İz, desenin dikey doğruya göre yansımasıdır.', senaryo=True, sirali=False)


# ===== 5 aynadaki saat (senaryo) =====
def saat(akrep, yelkovan):
    c = (80, 80)
    g = [daire(80, 80, 72, '#fff', KK, 3)]
    for i in range(12):
        g.append(cz(*pol(c, 62 if i % 3 == 0 else 66, i * 30), *pol(c, 71, i * 30), KK, 3 if i % 3 == 0 else 1.6))
    g += [cz(*c, *pol(c, 38, 90 - akrep * 30), KOYU, 6), cz(*c, *pol(c, 58, 90 - yelkovan * 30), KOYU, 2.6), nokta(80, 80, A, 5)]
    return svg(160, 160, *g)


aynada = 4
gercek = (-aynada) % 12          # dikey aynada h saat yönü, 12 − h olarak görünür
ekle('Ece, arkasındaki duvar saatini karşısındaki düz aynada görüyor. Aynadaki görüntü aşağıdaki gibidir (kalın kol akrep).',
     saat(aynada, 0), 'Gerçekte saat kaçtır?',
     [('02.00', 2), ('04.00', 4), ('08.00', 8), ('10.00', 10)], gercek,
     'Ayna sağı ve solu değiştirir: akrep gerçekte 8’i gösterir.', senaryo=True)

# ===== 6 yansıyan dörtgenin çevresi =====
Ddg = [(40, 30), (90, 18), (118, 96), (14, 112)]
Gg = [(312 - x, y) for x, y in Ddg]
s6 = svg(312, 140, cok(Ddg), cok(Gg, SARI, A), eksen(156, 6, 156, 134), yazi(168, 134, 'd', 16, A),
         yazi(60, 15, '6 cm', 14), yazi(111, 52, '8 cm', 14, KK, 'start'), yazi(70, 124, '9 cm', 14), yazi(14, 72, '?', 18))
kenar, cevre = (6, 8, 9), 30
ekle(f'Bir dörtgenin d doğrusuna göre yansıması çizilmiştir. Görüntü olan dörtgenin çevresi {cevre} cm’dir.', s6,
     '“?” ile gösterilen kenar kaç santimetredir?', [('7', 7), ('9', 9), ('11', 11), ('13', 13)], cevre - sum(kenar),
     'Eş dörtgenlerin çevresi eşittir: 30 − (6 + 8 + 9) = 7 cm')

# ===== 7 açılar =====
ucg = [(14, 112), (130, 112), (79, 23)]
ucg2 = [(312 - x, y) for x, y in ucg]
s7 = svg(312, 138, cok(ucg), cok(ucg2, SARI, A), eksen(156, 4, 156, 134),
         yazi(12, 131, 'A'), yazi(132, 131, 'B'), yazi(79, 16, 'C'), yazi(300, 131, 'A′', 15, A), yazi(180, 131, 'B′', 15, A), yazi(233, 16, 'C′', 15, A),
         yazi(48, 106, '48°', 14), yazi(104, 106, '75°', 14), yazi(233, 58, '?', 17, A))
aA, aB = 48, 75
ekle('A′B′C′ üçgeni, ABC üçgeninin yansımasıdır. ABC üçgeninde iki açının ölçüsü şekildedir.', s7,
     'C′ açısı kaç derecedir?', [('48', 48), ('57', 57), ('75', 75), ('123', 123)], 180 - aA - aB,
     'C açısı 180° − 48° − 75° = 57°; yansımada açı değişmez.')

# ===== 8 boyanacak kare =====
boyali = {(1, 0), (2, 1), (2, 2), (5, 2), (6, 1), (2, 3), (6, 4), (1, 3)}
z = Kare(36, 8, 8, 6, 29)
s8 = svg(312, 190, z.zemin(), z.boya(boyali), eksen(*z.P((-.6, 3)), *z.P((8.4, 3))), yazi(z.P((8, 3))[0] + 24, z.P((0, 3))[1] + 5, 'd', 16, A))
tam = boyali | {(i, 5 - j) for i, j in boyali}
ekle('Kareli kâğıtta bazı kareler boyanmıştır. Desen, d doğrusuna göre simetrik yapılacaktır.', s8,
     'En az kaç kare daha boyanmalıdır?', [('4', 4), ('6', 6), ('8', 8), ('10', 10)], len(tam - boyali),
     'Eşi boyalı olmayan 4 kare vardır; yalnız onların karşısı boyanır.')

# ===== 9 eğik doğruya göre =====
z = Kare(36, 8, 8, 8, 29)
P = (1, 2)
noktalar = {'K': (1, 6), 'L': (7, 2), 'M': (6, 7), 'N': (5, 6)}
s9 = svg(312, 248, z.zemin(), z.eksen((0, 8), (8, 0)), z.nokta(P, 'P', -12, -4, KK, 16, 5),
         ''.join(z.nokta(p, n, 13, -4, KK, 16, 5) for n, p in noktalar.items()), yazi(z.P((8, 0))[0] + 12, 18, 'd', 16, A))
goruntu = yans(P, (0, 8), (8, 0))
ekle('Kareli kâğıtta d doğrusu karelerin köşegenleri boyunca çizilmiştir.', s9,
     'P noktasının d doğrusuna göre yansıması hangisidir?', [(n, p) for n, p in noktalar.items()], (int(goruntu[0]), int(goruntu[1])),
     'P’den d’ye dik (öbür köşegen yönünde) gidip aynı kadar devam edince M bulunur.', sirali=False)

# ===== 10 salon planı (senaryo) =====
s10 = svg(312, 138, kutu_(6, 8, 300, 100, '#fff', KK, 2), kutu_(37, 34, 74, 48, DOLGU), kutu_(201, 34, 74, 48, DOLGU),
          eksen(156, 2, 156, 112), yazi(166, 24, 'd', 15, A), olcu(37, 104, 111, '3 m', False), olcu(111, 58, 201, '', False), yazi(133, 51, '4 m', 14),
          olcu(6, 58, 37, '?', False), olcu(6, 118, 306, '16 m'), yazi(74, 62, 'halı', 13), yazi(238, 62, 'halı', 13))
gen, hali, ara = 16, 3, 4
ekle('Bir salonun planında d doğrusu salonu iki eş parçaya ayırıyor. İki eş halı d’ye göre simetrik serilmiştir.', s10,
     'Soldaki halı ile sol duvar arası kaç metredir?', [('1', 1), ('2', 2), ('3', 3), ('5', 5)], gen / 2 - ara / 2 - hali,
     'd’den duvara 8 m, d’den halıya 2 m, halı 3 m: 8 − 2 − 3 = 3 m', senaryo=True)

# ===== 11 pergel açıklığı =====
ab = 12
s11 = svg(300, 44, cz(40, 22, 260, 22, KOYU, 2), nokta(40, 22, KOYU), nokta(260, 22, KOYU), yazi(26, 27, 'A', 15, KOYU),
          yazi(274, 27, 'B', 15, KOYU), yazi(150, 15, f'{ab} cm', 14))
acik = [5, 7, 9, 10]
ekle(f'|AB| = {ab} cm olan doğru parçasının orta dikmesi, A ve B merkezli eşit yarıçaplı yaylarla çizilecektir.', s11,
     'Pergel açıklığı aşağıdakilerden hangisi <u>olamaz</u>?', [(f'{r} cm', r) for r in acik], [r for r in acik if 2 * r <= ab][0],
     'Açıklık 12 : 2 = 6 cm’den büyük olmalı; 5 cm ile yaylar kesişmez.')

# ===== 12 durak (senaryo) =====
ab, ka = 10, 7
s12 = svg(300, 176, cz(40, 140, 260, 140, KOYU, 3), cz(40, 140, 150, 24, KOYU, 3), cz(260, 140, 150, 24, KOYU, 3),
          daire(40, 140, 8, K), daire(260, 140, 8, K), daire(150, 24, 9, SARI, A, 2.4), yazi(22, 145, 'A', 16), yazi(278, 145, 'B', 16),
          yazi(170, 22, 'K (durak)', 14, A, 'start'), yazi(150, 162, f'{ab} km', 14), yazi(70, 78, f'{ka} km', 14))
ekle('A ve B köylerine hizmet edecek K durağı, [AB]’nin orta dikmesi üzerine kurulmuştur. Yollar doğrusaldır.', s12,
     'Servis K → A → B → K turunda kaç kilometre yol alır?', [('17', 17), ('24', 24), ('27', 27), ('34', 34)], ka + ab + ka,
     '|KB| = |KA| = 7 km olduğundan 7 + 10 + 7 = 24 km', senaryo=True)

# ===== 13 iki orta dikme =====
ab, bc = 8, 14
X = {0: 24, ab: 140, ab + bc: 288}.get          # ölçekli değil
s13 = svg(312, 110, cz(X(0), 44, X(ab + bc), 44, KOYU, 2), *[nokta(X(v), 44, KOYU) + yazi(X(v), 30, h, 15, KOYU) for v, h in ((0, 'A'), (ab, 'B'), (ab + bc, 'C'))],
          eksen(82, 10, 82, 68, K), eksen(214, 10, 214, 68), yazi(96, 18, 'm', 15),
          yazi(226, 18, 'n', 15, A), olcu(X(0), 96, X(ab), f'{ab} cm', False), olcu(X(ab), 96, X(ab + bc), f'{bc} cm', False))
ekle('A, B ve C noktaları doğrusaldır. m doğrusu [AB]’nin, n doğrusu [BC]’nin orta dikmesidir.', s13,
     'm ile n doğruları arasındaki uzaklık kaç santimetredir?', [('11', 11), ('14', 14), ('19', 19), ('22', 22)],
     (ab + (ab + bc)) / 2 - (0 + ab) / 2,
     'B’den m’ye 4 cm, B’den n’ye 7 cm: 4 + 7 = 11 cm')

# ===== 14 her zaman doğru olmayan =====
cx, cy, yari = 150, 112, 76
a_, b_ = (cx - yari, cy), (cx + yari, cy)
s14 = svg(300, 226, orta_dikme(cx, cy, yari, 3, False), yazi(a_[0] - 12, cy + 5, 'C', 15, KOYU), yazi(b_[0] + 12, cy + 5, 'D', 15, KOYU),
          yazi(cx - 17, cy - 76, 'P', 15), yazi(cx - 11, cy + 20, 'N', 15))
ekle('[CD]’nin orta dikmesi pergel ve ölçüsüz cetvelle çizilmiştir. Doğru, [CD]’yi N’de keser; P yayların kesişimidir.', s14,
     'Aşağıdakilerden hangisi her zaman doğru <u>değildir</u>?',
     [('|CN| = |ND|', False), ('|PC| = |PD|', False), ('PND açısı 90°’dir.', False), ('|PN| = |ND|', True)], True,
     '|PN| pergel açıklığına göre değişir; öteki üçü orta dikmenin özelliğidir.', sirali=False)

# ===== 15 pasta (senaryo) =====
o = (150, 150)
s15 = svg(300, 166, f'<path d="M{o[0]} {o[1]}L{pol(o, 134, 18)[0]:.1f} {pol(o, 134, 18)[1]:.1f}A134 134 0 0 0 {pol(o, 134, 162)[0]:.1f} {pol(o, 134, 162)[1]:.1f}Z" fill="{SARI}" stroke="{A}" stroke-width="2.4"/>',
          yay(o, 34, 18, 162, KK, 2), yazi(150, 100, '144°', 17), nokta(*o))
dilim = 144
ekle('Ali, açısı 144° olan pasta dilimini açıortayından ikiye kesiyor. Sonra parçalardan birini yine açıortayından kesiyor.', s15,
     'En küçük parçanın açısı kaç derecedir?', [('36', 36), ('48', 48), ('72', 72), ('108', 108)], dilim / 2 / 2,
     '144° : 2 = 72°, sonra 72° : 2 = 36°', senaryo=True)

# ===== 16 doğru açı ve açıortay =====
o = (156, 146)
aoc = 34
cizim = 43          # ölçekli değil
uc_ = {'A': 0, 'C': cizim, 'B': 2 * cizim, 'D': 180}
g = [cz(*o, *pol(o, 120, a), KOYU, 2) for a in uc_.values()]
g += [yazi(*[v + d for v, d in zip(pol(o, 136, a), (0, 5))], h, 15, KOYU) for h, a in uc_.items()]
g += [yay(o, 44, 0, cizim, A, 2.2), yay(o, 50, cizim, 2 * cizim, A, 2.2), yay(o, 28, 2 * cizim, 180, K, 2.2),
      yazi(*pol(o, 72, cizim / 2), f'{aoc}°', 14), yazi(*pol(o, 48, 134), '?', 18), nokta(*o, KOYU), yazi(156, 166, 'O', 15, KOYU)]
s16 = svg(312, 172, *g)
ekle('A, O, D noktaları doğrusaldır ve [OC, AOB açısının açıortayıdır.', s16, 'BOD açısı kaç derecedir?',
     [('56', 56), ('68', 68), ('78', 78), ('112', 112)], 180 - 2 * aoc, 'AOB = 2 × 34° = 68°, BOD = 180° − 68° = 112°')

# ===== 17 adımlar =====
s17 = ('<div class="adim"><p><b>I.</b> D ve E merkezli, eşit açıklıkta iki yay çizip kesiştirmek</p>'
       '<p><b>II.</b> O merkezli bir yayla açının kollarını D ve E’de kesmek</p>'
       '<p><b>III.</b> O’dan yayların kesişim noktasına ışın çizmek</p></div>')
ekle('Tepe noktası O olan bir açının açıortayı çizilecektir. Adımlar karışık sırada verilmiştir.', s17, 'Doğru sıra hangisidir?',
     [(s.replace('-', ' → '), tuple(s.split('-'))) for s in ('I-II-III', 'I-III-II', 'III-II-I', 'II-I-III')], ('II', 'I', 'III'),
     'Önce D ve E bulunur, sonra yaylar kesiştirilir, en son ışın çizilir.', sirali=False)

# ===== 18 katlanmış kâğıt (senaryo) =====
kes = [(0, 1), (2, 2), (1, 3), (2, 5), (0, 4)]          # x: katlama çizgisinden uzaklık
sag = [(3 + x, y) for x, y in kes]
solY = [(3 - x, y) for x, y in kes]


def kagit(par, h=13):
    z = Kare(3, 3, 6, 6, h)
    return svg(6 * h + 6, 6 * h + 6, kutu_(3, 3, 6 * h, 6 * h, ACIK, KK, 1.6), ''.join(z.cok(p, '#fff', KK, 1.6) for p in par),
               eksen(*z.P((3, 0)), *z.P((3, 6)), A, 1.6))


z = Kare(10, 10, 3, 6, 25)
s18 = svg(190, 176, z.zemin(), z.cok(kes, '#fff', KK, 2.4), eksen(*z.P((0, -.3)), *z.P((0, 6.3))),
          yazi(96, 80, '← katlama', 13, A, 'start'), yazi(96, 98, 'çizgisi', 13, A, 'start'))
dogru_ = [sag, solY]
bas = [sag, [(3 - x, 6 - y) for x, y in kes]]
tek = [sag]
beklenen = {kume(sag), yk(sag, (3, 0), (3, 1))}
ekle('Elif, kare kâğıdı ortadan ikiye katlıyor. Katlı hâlde, katlama çizgisine değen şekildeki parçayı kesip atıyor.', s18,
     'Kâğıt açıldığında nasıl görünür?',
     [(kagit(p), {kume(q) for q in p} == beklenen) for p in ([sag, kes], bas, dogru_, tek)], True,
     'İki yarıdaki boşluk, katlama çizgisine göre birbirinin yansımasıdır.', senaryo=True, sirali=False)

# ===== 19 bordür (senaryo) =====
uzun, karo = 90, 6
M = [(8, 8), (38, 8), (38, 18), (18, 38), (8, 38)]
g = []
for i in range(4):
    x = 8 + i * 60
    g += [kutu_(x, 8, 60, 60, '#fff', KK, 1.4), cok([(x + (a if i % 2 == 0 else 60 - a), 8 + b - 2 + 4) for a, b in M], DOLGU if i % 2 == 0 else SARI, KK if i % 2 == 0 else A)]
    g.append(yazi(x + 30, 86, f'{i + 1}.', 13))
g += [yazi(268, 44, '…', 24, KK, 'start'), olcu(8, 100, 68, f'{karo} cm')]
s19 = svg(300, 122, *g)
adet = uzun // karo
ekle(f'Bir usta, {uzun} cm’lik şeride kare karoları yan yana diziyor. Her karo, solundaki karonun ortak kenara göre yansımasıdır.', s19,
     'Şeritte deseni 1. karoya göre ters duran kaç karo vardır?', [('6', 6), ('7', 7), ('8', 8), ('15', 15)],
     sum(1 for i in range(1, adet + 1) if i % 2 == 0), '90 : 6 = 15 karo; çift sıradakiler (2, 4, …, 14) terstir: 7 karo', senaryo=True)

# ===== 20 iki doğruya göre =====
boyali = {(0, 0), (1, 1), (4, 1), (2, 2), (5, 5), (0, 4)}
z = Kare(69, 24, 6, 6, 29)
s20 = svg(312, 204, z.zemin(), z.boya(boyali), eksen(*z.P((-.5, 3)), *z.P((6.5, 3))), eksen(*z.P((3, -.4)), *z.P((3, 6.2))),
          yazi(z.P((6, 3))[0] + 24, z.P((0, 3))[1] + 5, 'm', 16, A), yazi(z.P((3, 0))[0] + 14, 16, 'n', 16, A))
tam = {(a, b) for i, j in boyali for a in (i, 5 - i) for b in (j, 5 - j)}
ekle('Desenin hem m hem de n doğrusuna göre simetrik olması isteniyor.', s20, 'En az kaç kare daha boyanmalıdır?',
     [('4', 4), ('6', 6), ('8', 8), ('10', 10)], len(tam - boyali), 'Boyalı kareler, birbirinin yansıması olan 4 takımdandır; her takım 4 kareye tamamlanır: 16 − 6 = 10')

# ---------- sütunlar dengeli dolsun diye baskı sırası ----------
SORU[:] = [SORU[i - 1] for i in (1, 3, 2, 4, 5, 6, 7, 8, 9, 11, 10, 12, 13, 14, 15, 16, 17, 19, 18, 20)]

# ---------- denetim ----------
assert len(SORU) == 20
senaryolu = [i for i, z in enumerate(SORU, 1) if z['senaryo']]
assert 6 <= len(senaryolu) <= 7, senaryolu
anahtar = ''.join(z['harf'] for z in SORU)
print(anahtar)
assert Counter(anahtar) == Counter(A=5, B=5, C=5, D=5), Counter(anahtar)
assert not any(anahtar[i] == anahtar[i + 1] == anahtar[i + 2] for i in range(18)), anahtar


# ---------- sayfa ----------
def soru(n, z):
    k = 2 if n in (1, 4, 14, 17, 19) else 4
    return (f'<div class="soru"><span class="no">{n}</span><p>{z["metin"]}</p>{z["sekil"]}<p>{z["sor"]}</p>'
            f'<div class="siklar" style="grid-template-columns:repeat({k},1fr)">'
            + ''.join(f'<div class="sik"><b>{h})</b> {o}</div>' for h, o in zip('ABCD', z['sik'])) + '</div></div>')


KIR = (3, 5, 8, 11, 14, 16, 19)
sorular = ''.join(('<div style="break-after:column"></div>' if i in KIR else '') + soru(i, z) for i, z in enumerate(SORU, 1))
tablo = ('<table class="anahtar">' + ''.join(
    '<tr>' + ''.join(f'<th>{i + j + 1}</th>' for j in range(10)) + '</tr><tr>'
    + ''.join(f'<td>{SORU[i + j]["harf"]}</td>' for j in range(10)) + '</tr>' for i in (0, 10)) + '</table>')
cozumler = ''.join(f'<div class="cozum"><b>{i}.</b> {z["cozum"]}</div>' for i, z in enumerate(SORU, 1))

CSS = TEMALAR['lgs'] + '''
.siklar .sik svg{display:inline-block;margin:0 0 0 4px;vertical-align:top}
.serit{background:var(--mz1);border-left-color:var(--mavi)}
.sorular{column-rule-color:#c4e3e8;font-size:13.5px;line-height:1.45;height:auto}
.soru{margin:0;padding-bottom:22px}.soru p{margin:0 0 6px}
.soru svg{display:block;margin:6px auto 9px}
.siklar{margin-top:8px;gap:8px 6px;font-size:14.5px}
.sik{white-space:nowrap}
.us{white-space:nowrap}
.adim{background:var(--mz1);border:1px solid var(--kenar);border-radius:9px;padding:8px 10px 2px;margin:6px 0 9px}
sup{font-size:.74em}
.ifade{text-align:center;font-size:19px;font-weight:700;color:var(--lacivert);background:var(--mz1);border:1px solid var(--kenar);border-radius:9px;padding:13px 6px;margin:6px 0 9px}
.anahtar{width:calc(100% - 2px)!important}.anahtar th,.anahtar td{border-color:#8fc6cf}
.cozumler{font-size:12.8px;line-height:19px}.cozum{margin-bottom:9px}
body>.serit,body>.bolum,.baslik-kutusu{margin-right:2px}
'''
H = ('<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8">'
     '<meta name="ust-yazi" content="7. Sınıf Matematik • Yansıma, Orta Dikme, Açıortay"><meta name="tema" content="lgs">'
     f'<meta name="qr" content="https://pdf.mustafaktoriyel.com/k/{PID}/">'
     f'<link rel="stylesheet" href="../sablon.css"><title>Yansıma ve Açıortay – Yeni Nesil Test</title><style>{CSS}</style></head><body>'
     '<div class="baslik-kutusu"><img class="logo-tam" src="../logo-tam.png" alt="mustafaktoriyel"><div><h1>7. Sınıf Matematik<br>'
     'Yansıma ve Açıortay – Yeni Nesil Test</h1><div class="alt">Simetri doğrusu&nbsp;• Kareli kâğıtta yansıma&nbsp;• Orta dikme&nbsp;• Açıortay</div></div></div>'
     '<div class="bilgi"><span class="a">Adı Soyadı:</span><span class="b">Sınıf:</span><span class="c">No:</span><span class="d">Süre: 40 dk</span></div>'
     '<div class="serit">Bu test <b>20 sorudan</b> oluşmaktadır. Her sorunun yalnızca bir doğru cevabı vardır. '
     'Şekiller ölçekli değildir.</div>'
     f'<div class="bolum">DÖNÜŞÜM <span class="t">(Sorular 1–20)</span></div><div class="sorular">{sorular}</div>'
     f'<div style="break-before:page"></div><div class="bolum">CEVAP ANAHTARI</div>{tablo}'
     f'<div class="bolum">KISA ÇÖZÜMLER</div><div class="cozumler">{cozumler}</div></body></html>')
with open(os.path.join(D, 'test.html'), 'w', encoding='utf-8') as f:
    f.write(H)
print(anahtar, 'senaryolu:', senaryolu)
