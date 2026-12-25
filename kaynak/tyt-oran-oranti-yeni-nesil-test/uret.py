"""TYT Oran Orantı testi (30 soru). Kullanım: python3 uret.py  ->  test.html"""
import os, sys, math
from fractions import Fraction as Q
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.dont_write_bytecode = True
from ayt_test import *

T = Test('tyt-oran-oranti-yeni-nesil-test', 'Oran Orantı',
         ['Oran', 'Orantı', 'Doğru ve ters orantı', 'Paylaştırma', 'Ölçek', 'Karışım', 'Bileşik orantı'],
         sure=50, sinav='TYT')


def yaz_sayi(v):
    v = Q(v)
    if v.denominator == 1:
        s = f'{abs(v.numerator):,}'.replace(',', ' ') if abs(v) >= 10000 else str(abs(v.numerator))
    else:
        s = kesir(abs(v.numerator), v.denominator)
    return ('−' if v < 0 else '') + s


def S(*v):
    """Sayısal şıklar: küçükten büyüğe."""
    return [(yaz_sayi(i), Q(i)) for i in sorted(v)]


def tek(liste):
    s = set(liste)
    assert len(s) == 1, s
    return s.pop()


def K(metin_dogruluk):
    """Metin şıkları: (yazı, True/False)."""
    return metin_dogruluk


def oncul_sik(dogrular, secenekler):
    return [(y, set(k) == dogrular) for y, k in secenekler]


# ===================== ORAN =====================
# 1
satir, sutun, boyali = 4, 5, {0, 1, 2, 5, 6, 10, 11, 15}
toplam_k, n_b = satir * sutun, len(boyali)
c = Cizim(5 * 36 + 4, 4 * 36 + 4)
for i in range(toplam_k):
    c.dik(2 + 36 * (i % sutun), 2 + 36 * (i // sutun), 36, 36, TURUNCU if i in boyali else '#fff')
ek = tek([k for k in range(toplam_k - n_b) if Q(n_b + k, toplam_k - n_b - k) == Q(3, 2)])
T.soru('Aşağıda eş karelerden oluşan şeklin bazı kareleri boyanmıştır.', S(ek, 6, 8, 10, 12), dogru=ek,
       sekil=c.svg(), sor='Boyalı karelerin sayısının boyasız karelerin sayısına oranının 3/2 olması için kaç kare daha boyanmalıdır?',
       cozum=f'Toplam {toplam_k} karenin {kesir(3, 5)}’i, yani {n_b + ek} karesi boyalı olmalı: {n_b + ek} − {n_b} = {ek}.')

# 2
kx, mx = -7, 18
lx = tek([v for v in range(kx + 1, mx) if Q(v - kx, mx - v) == Q(2, 3)])
c = Cizim(304, 58)
X = lambda v: 27 + (v - kx) * 10
c.cizgi(6, 24, 298, 24, KOYU, 1.4)
c.yol('M298 24l-8-3.6v7.2z', KOYU, KOYU, 1)
for v, ad, deger in ((kx, 'K', '−7'), (lx, 'L', None), (mx, 'M', '18')):
    c.daire(X(v), 24, 3.6, MAVI, MAVI)
    c.yazi(X(v), 13, ad)
    if deger:
        c.yazi(X(v), 46, deger, 12.5, KOYU)
T.soru('Aşağıdaki sayı doğrusunda K, L ve M noktaları gösterilmiştir.', S(-1, 1, lx, 8, 10), dogru=lx,
       sekil=c.svg(), sor=f'{kesir("|KL|", "|LM|")} = {kesir(2, 3)} olduğuna göre L noktasına karşılık gelen sayı kaçtır?',
       cozum=f'|KM| = 25 ve |KL| : |LM| = 2 : 3 → |KL| = 10 → L = −7 + 10 = {yaz_sayi(lx)}.')

# 3
sinif = {'A': (12, 18), 'B': (15, 25), 'C': (18, 24), 'D': (20, 35), 'E': (21, 28)}
ciftler = [(p, q) for p in sinif for q in sinif if p < q and Q(*sinif[p]) == Q(*sinif[q])]
es = tek(ciftler)
T.soru('Aşağıdaki tabloda beş sınıftaki kız ve erkek öğrenci sayıları verilmiştir.',
       [(f'{p} ve {q}', (p, q) == es) for p, q in (('A', 'B'), ('A', 'C'), ('B', 'D'), ('C', 'E'), ('D', 'E'))],
       dogru=True, sekil=tablo(['Sınıf'] + list(sinif), ['Kız'] + [v[0] for v in sinif.values()],
                               ['Erkek'] + [v[1] for v in sinif.values()]),
       sor='Buna göre hangi iki sınıfta kız öğrenci sayısının erkek öğrenci sayısına oranı aynıdır?',
       cozum=f'Sadeleşmiş oranlar: A {kesir(2, 3)}, B {kesir(3, 5)}, C {kesir(3, 4)}, D {kesir(4, 7)}, E {kesir(3, 4)}.')

# 4
cf = [(a, b) for a in range(1, 400) for b in range(1, 400) if Q(a, b) == Q(3, 5)]
dg = {r for r, f in (('I', lambda a, b: (a + b) % 8 == 0), ('II', lambda a, b: Q(a + 2, b + 2) == Q(3, 5)),
                     ('III', lambda a, b: (b - a) % 2 == 0)) if all(f(a, b) for a, b in cf)}
T.soru(f'a ve b pozitif tam sayılar olmak üzere {kesir("a", "b")} = {kesir(3, 5)} veriliyor.'
       + onculler('a + b sayısı 8’in katıdır.', f'{kesir("a + 2", "b + 2")} = {kesir(3, 5)} olur.',
                  'b − a sayısı çift sayıdır.'),
       oncul_sik(dg, [('Yalnız I', ['I']), ('I ve II', ['I', 'II']), ('I ve III', ['I', 'III']),
                      ('II ve III', ['II', 'III']), ('I, II ve III', ['I', 'II', 'III'])]),
       dogru=True, sor='İfadelerinden hangileri her zaman doğrudur?',
       cozum='a = 3k, b = 5k (k pozitif tam sayı): a + b = 8k, b − a = 2k. II ise yanlıştır (k = 1 için 5/7).')

# 5
mevcut = 32
kiz = tek([g for g in range(1, mevcut) if Q(g, mevcut - g) == Q(3, 5)])
gelen = tek([g for g in range(0, 100) if Q(kiz + g, mevcut - kiz) == Q(4, 5)])
T.soru(f'{mevcut} kişilik bir sınıfta kız öğrenci sayısının erkek öğrenci sayısına oranı {kesir(3, 5)}’tir.<br>'
       f'Bu oranın {kesir(4, 5)} olması için sınıfa kaç kız öğrenci daha gelmelidir?',
       S(gelen, 6, 8, 12, 16), dogru=gelen,
       cozum=f'Kız {kiz}, erkek {mevcut - kiz}. Oran 4/5 için kız sayısı {kiz + gelen} olmalı: {gelen} kız gelmelidir.')

# ===================== ORANTI =====================
# 6
k = tek([Q(n, 2) for n in range(1, 200) if 2 * 3 * Q(n, 2) + 4 * Q(n, 2) - 5 * Q(n, 2) == 15])
T.soru(f'{kesir("a", 3)} = {kesir("b", 4)} = {kesir("c", 5)} ve 2a + b − c = 15 olduğuna göre a + c kaçtır?',
       S(9, 12, 15, 18, 8 * k), dogru=8 * k,
       cozum=f'a = 3k, b = 4k, c = 5k → 5k = 15 → k = 3 → a + c = 8k = {8 * k}.')

# 7
cv = tek([c_ for a in range(1, 80) for b in range(1, 80) for c_ in [70 - a - b]
          if c_ > 0 and Q(a, b) == Q(2, 3) and Q(b, c_) == Q(4, 5)])
T.soru(f'{kesir("a", "b")} = {kesir(2, 3)}, {kesir("b", "c")} = {kesir(4, 5)} ve a + b + c = 70 olduğuna göre c kaçtır?',
       S(cv, 35, 36, 40, 45), dogru=cv,
       cozum=f'a : b : c = 8 : 12 : 15 → 35k = 70 → k = 2 → c = {cv}.')

# 8
dortlu = [(a, b, c_, a_d) for a in range(1, 13) for b in range(1, 13) for c_ in range(1, 25)
          for a_d in [Q(c_ * b, a)] if a_d.denominator == 1]
dg = {r for r, f in (('I', lambda a, b, c_, d: Q(a + b, b) == Q(c_ + d, d)),
                     ('II', lambda a, b, c_, d: Q(a, c_) == Q(b, d)),
                     ('III', lambda a, b, c_, d: Q(a + 1, b + 1) == Q(c_ + 1, d + 1)))
      if all(f(a, b, c_, int(d)) for a, b, c_, d in dortlu)}
T.soru(f'a, b, c ve d pozitif sayılar olmak üzere {kesir("a", "b")} = {kesir("c", "d")} orantısı veriliyor.'
       + onculler(f'{kesir("a + b", "b")} = {kesir("c + d", "d")}', f'{kesir("a", "c")} = {kesir("b", "d")}',
                  f'{kesir("a + 1", "b + 1")} = {kesir("c + 1", "d + 1")}'),
       oncul_sik(dg, [('Yalnız I', ['I']), ('I ve II', ['I', 'II']), ('I ve III', ['I', 'III']),
                      ('II ve III', ['II', 'III']), ('I, II ve III', ['I', 'II', 'III'])]),
       dogru=True, sor='Eşitliklerinden hangileri her zaman doğrudur?',
       cozum='I: iki tarafa 1 eklenir. II: içler yer değiştirir. III genelde yanlıştır (1/2 = 2/4 için 2/3 ≠ 3/5).')

# 9
boyutlar = [(18, 27), (15, 20), (20, 25), (24, 29), (30, 40)]
T.soru('Kenar uzunlukları 10 cm ve 15 cm olan dikdörtgen bir fotoğraf, kenarlarının oranı değişmeden büyütülecektir.<br>'
       'Buna göre büyütülmüş fotoğrafın boyutları (cm) aşağıdakilerden hangisi olabilir?',
       [(f'{a} × {b}', Q(a, b) == Q(10, 15) and a > 10) for a, b in boyutlar], dogru=True,
       cozum='Kenar oranı 10/15 = 2/3 olmalıdır: 18/27 = 2/3.')

# ===================== DOĞRU VE TERS ORANTI =====================
# 10
egim = Q(10, 4)
g = Graf(-1, 8, -2.5, 19, 30, 8)
g.egri(lambda u: 2.5 * u, 0, 7)
g.kilavuz(4, 10); g.cizgi_px(g.X(0), g.Y(10), g.X(4), g.Y(10), GRI, 1, True)
g.isaret_x(4); g.isaret_y(10); g.nokta(4, 10)
xs = tek([u for u in range(1, 200) if egim * u == 60])
T.soru('Bir atölyede üretilen ürün sayısı (y), harcanan elektrik miktarı (x, birim) ile doğru orantılıdır. '
       'Bu ilişkinin grafiği aşağıdadır.', S(15, 18, 20, xs, 150), dogru=xs, sekil=g.svg(),
       sor='Buna göre 60 ürün üretmek için kaç birim elektrik harcanır?',
       cozum=f'y/x = 10/4 = 5/2 → 60 = {kesir(5, 2)} · x → x = {xs}.')

# 11
sabit = 3 * 16
assert sabit == 4 * 12
m, n = Q(sabit, 6), Q(sabit, 3)
T.soru('Aşağıdaki tabloda ters orantılı x ve y çokluklarının bazı değerleri verilmiştir.',
       S(11, 18, m + n, 28, 32), dogru=m + n,
       sekil=tablo(['x', 3, 4, 6, 'n'], ['y', 16, 12, 'm', 3]), sor='Buna göre m + n toplamı kaçtır?',
       cozum=f'x · y = 48 → m = {m}, n = {n} → m + n = {m + n}.')

# 12
veri = {'K': ([2, 4, 6], [5, 10, 15]), 'L': ([2, 4, 6], [5, 7, 9]), 'M': ([2, 4, 6], [12, 6, 4])}
oranli = {a for a, (xx, yy) in veri.items()
          if len({Q(q, p) for p, q in zip(xx, yy)}) == 1 or len({p * q for p, q in zip(xx, yy)}) == 1}
sek = ''.join(f'<div style="margin-bottom:5px">{tablo([f"{a}: x"] + xx, [f"{a}: y"] + yy)}</div>'
              for a, (xx, yy) in veri.items())
T.soru('Aşağıda K, L ve M tablolarında x ile y çokluklarının bazı değerleri verilmiştir.',
       oncul_sik(oranli, [('Yalnız K', 'K'), ('Yalnız M', 'M'), ('K ve L', 'KL'), ('K ve M', 'KM'),
                          ('K, L ve M', 'KLM')]), dogru=True, sekil=sek,
       sor='Tablolardan hangilerindeki x ile y arasında doğru orantı ya da ters orantı vardır?',
       cozum='K’de y/x = 5/2 (doğru), M’de x · y = 24 (ters). L’de ne oran ne çarpım sabittir.')

# 13
dogru_gun = Q(6 * 10, 15)
adim_dogru = [dogru_gun < 10,                      # I
              Q(6, 10) == Q(15, dogru_gun),        # II
              6 * 25 == 10 * 15,                   # III (II'deki orantıdan)
              Q(150, 6) == 25]                     # IV
ilk_hata = ['I', 'II', 'III', 'IV'][adim_dogru.index(False)]
T.soru('“Özdeş 6 işçi bir işi 10 günde bitiriyor. Aynı işi 15 işçi kaç günde bitirir?” sorusunu Deniz şöyle çözmüştür:'
       + onculler('İşçi sayısı artarsa işin süresi kısalır.', f'{kesir(6, 10)} = {kesir(15, "x")} orantısı kurulur.',
                  '6 · x = 10 · 15 olur.', 'x = 25 gün bulunur.'),
       [('I', ilk_hata == 'I'), ('II', ilk_hata == 'II'), ('III', ilk_hata == 'III'), ('IV', ilk_hata == 'IV'),
        ('Hata yoktur.', all(adim_dogru))], dogru=True,
       sor='Buna göre Deniz ilk hatayı hangi adımda yapmıştır?',
       cozum=f'İşçi sayısı ile süre ters orantılıdır: 6 · 10 = 15 · x yazılmalıydı (x = {dogru_gun}). Hata II. adımdadır.')

# 14
dA, dB = 24, 36
tA = tek([u for u in range(1, 50) if u * dA == (50 - u) * dB])
mod = 4.0
rA, rB = mod * dA / 2, mod * dB / 2
c = Cizim(270, 176)


def disli(cx, cy, n, r, faz, dolgu):
    p = []
    adim = 2 * math.pi / n
    for i in range(n):
        for oran, rr in ((-.32, r - 3.5), (-.16, r + 3.5), (.16, r + 3.5), (.32, r - 3.5)):
            a = faz + (i + oran) * adim
            p.append((round(cx + rr * math.cos(a), 2), round(cy + rr * math.sin(a), 2)))
    c.cokgen(p, dolgu, LACIVERT, 1.3)


cxA = 14 + rA
disli(cxA, 80, dA, rA, 0, DOLGU)
disli(cxA + rA + rB, 80, dB, rB, math.pi + math.pi / dB, '#ffe6cc')
c.yazi(cxA, 85, 'A', 15); c.yazi(cxA + rA + rB, 85, 'B', 15)
c.yazi(cxA, 170, f'{dA} diş', 12.5); c.yazi(cxA + rA + rB, 170, f'{dB} diş', 12.5)
T.soru('Şekildeki A çarkı 24, B çarkı 36 dişlidir. Çarklar birbirini döndürmektedir.', S(20, tA, 32, 36, 45),
       dogru=tA, sekil=c.svg(),
       sor='İki çarkın yaptığı tur sayılarının toplamı 50 olduğunda A çarkı kaç tur dönmüş olur?',
       cozum=f'24 · t<sub>A</sub> = 36 · t<sub>B</sub> → t<sub>A</sub> : t<sub>B</sub> = 3 : 2 → t<sub>A</sub> = {tA}.')

# 15
vK, vL = Q(180, 2), Q(180, 3)
yolL = vL * (450 / vK)
g = Graf(-.6, 4.3, -32, 300, 54, .45)
g.egri(lambda u: float(vK) * u, 0, 3.1)
g.egri(lambda u: float(vL) * u, 0, 4, TURUNCU)
g.cizgi_px(g.X(0), g.Y(180), g.X(3), g.Y(180), GRI, 1, True)
for u in (2, 3):
    g.kilavuz(u, 180); g.isaret_x(u); g.nokta(u, 180, MAVI if u == 2 else TURUNCU)
g.isaret_y(180)
g.yazi(3.1, float(vK) * 3.1, 'K', MAVI, 13, 'start', dx=8, dy=4)
g.yazi(4, float(vL) * 4, 'L', TURUNCU, 13, 'middle', dy=-10)
sv = g.svg().replace('>x</text>', '>t</text>').replace('>y</text>', ' dx="10">yol</text>')
T.soru('Sabit hızlarla giden K ve L araçlarının aldığı yolun (km) zamana (saat) göre grafiği verilmiştir.',
       S(135, 180, 240, 270, yolL), dogru=yolL, sekil=sv,
       sor='İki araç aynı anda, aynı yerden, aynı yöne hareket ediyor. K aracı 450 km yol aldığında L aracı kaç km yol almış olur?',
       cozum=f'Hızlar 90 ve 60 km/sa; oran 3 : 2. Aynı sürede L, 450 · {kesir(2, 3)} = {yolL} km gider.')

# 16
azalis = tek([(1 - Q(1) / Q(5, 4)) * 100])
T.soru('x ve y pozitif, ters orantılı iki çokluktur.<br>x değeri %25 artırılırsa y değeri yüzde kaç azalır?',
       S(azalis, 25, 30, 40, 75), dogru=azalis,
       cozum=f'x · y sabit: x, {kesir(5, 4)} katına çıkarsa y, {kesir(4, 5)} katına iner; azalış %{azalis}.')

# ===================== PAYLAŞTIRMA =====================
# 17
aci = {'Kira': 150, 'Gıda': 120, 'Ulaşım': 90}
assert sum(aci.values()) == 360
top = Q(6000 * 360, aci['Gıda'])
c = Cizim(230, 206)
cx, cy, r = 115, 103, 98
bas = -90
for (ad, a), renk in zip(aci.items(), (DOLGU, '#ffe6cc', '#fff')):
    p = lambda t: (cx + r * math.cos(math.radians(t)), cy + r * math.sin(math.radians(t)))
    (x0, y0), (x1, y1) = p(bas), p(bas + a)
    c.yol(f'M{cx} {cy}L{x0:.2f} {y0:.2f}A{r} {r} 0 0 1 {x1:.2f} {y1:.2f}Z', renk)
    om = math.radians(bas + a / 2)
    tx, ty = cx + 58 * math.cos(om), cy + 58 * math.sin(om)
    c.yazi(round(tx, 1), round(ty - 3, 1), ad, 12.5)
    c.yazi(round(tx, 1), round(ty + 13, 1), f'{a}°', 12.5, KOYU)
    bas += a
T.soru('Bir ailenin aylık kira, gıda ve ulaşım harcamalarının dağılımı daire grafiğinde verilmiştir. '
       'Gıda harcaması 6000 TL’dir.', S(12000, 15000, top, 21600, 24000), dogru=top, sekil=c.svg(),
       sor='Buna göre bu üç harcamanın toplamı kaç TL’dir?',
       cozum=f'120° → 6000 TL ise 360° → 3 · 6000 = {yaz_sayi(top)} TL.')

# 18
paylar = [Q(4800 * y, 6 + 8 + 10) for y in (6, 8, 10)]
T.soru('4800 TL, yaşları 6, 8 ve 10 olan üç kardeşe yaşlarıyla doğru orantılı olarak paylaştırılıyor.<br>'
       'Buna göre en büyük kardeş kaç TL alır?', S(1200, 1600, 1800, max(paylar), 2400), dogru=max(paylar),
       cozum=f'Paylar 3k, 4k, 5k → 12k = 4800 → k = 400 → 5k = {max(paylar)} TL.')

# 19
ag = [Q(1, a) for a in (2, 3, 6)]
en_az = min(1200 * a / sum(ag) for a in ag)
T.soru('1200 TL; 2, 3 ve 6 sayılarıyla ters orantılı olarak üç parçaya ayrılıyor.<br>'
       'Buna göre en küçük parça kaç TL’dir?', S(en_az, 300, 400, 600, 800), dogru=en_az,
       cozum=f'{kesir(1, 2)} : {kesir(1, 3)} : {kesir(1, 6)} = 3 : 2 : 1 → 6k = 1200 → k = {en_az} TL.')

# 20
d1 = Q(360 * 4, 9)
t1 = 360 * Q(1, 4) / (Q(1, 4) + Q(1, 5))
fark = t1 - d1
T.soru('360 TL, Ece ile Mert arasında sırasıyla 4 ve 5 sayılarıyla doğru orantılı olarak paylaştırılacakken '
       'yanlışlıkla ters orantılı olarak paylaştırılmıştır.<br>Buna göre Ece olması gerekenden kaç TL fazla almıştır?',
       S(5, 10, 20, 30, fark), dogru=fark,
       cozum=f'Doğru orantıda Ece {d1} TL, ters orantıda (5 : 4 oranıyla) {t1} TL alır; fark {fark} TL.')

# ===================== ÖLÇEK =====================
# 21
a_cm, b_cm = 1, 7
c = Cizim(304, 100)
X = lambda v: 16 + 34 * v
c.dik(X(0) - 8, 50, 34 * 8 + 16, 40, '#fff7d6')
for i in range(9):
    c.cizgi(X(i), 50, X(i), 61, KOYU, 1.2)
    c.yazi(X(i), 80, str(i), 12, KOYU)
for i in range(8):
    c.cizgi(X(i + .5), 50, X(i + .5), 56, KOYU, 1)
c.yol(f'M{X(a_cm)} 40C{X(2.6)} 2,{X(5)} 62,{X(b_cm)} 40', renk=GRI, k=2)
for v, ad in ((a_cm, 'A'), (b_cm, 'B')):
    c.daire(X(v), 40, 4, MAVI, MAVI); c.yazi(X(v), 25, ad, 14)
    c.cizgi(X(v), 40, X(v), 50, MAVI, 1.2, True)
olcek = Q((b_cm - a_cm), 24 * 100000)
T.soru('Aşağıda bir haritadaki A ve B kentleri, haritanın üzerine konulan cetvelle gösterilmiştir (sayılar cm’dir).',
       [(f'1 : {yaz_sayi(p)}', Q(1, p) == olcek) for p in (40000, 240000, 400000, 600000, 4000000)],
       dogru=True, sekil=c.svg(),
       sor='A ile B arasındaki kuş uçuşu gerçek uzaklık 24 km olduğuna göre haritanın ölçeği kaçtır?',
       cozum='Haritada 7 − 1 = 6 cm, gerçekte 2 400 000 cm → ölçek 6 : 2 400 000 = 1 : 400 000.')

# 22
en, boy, kare, olc = 5, 3, 30, 200
c = Cizim(7 * kare + 4, 5 * kare + 4)
c.dik(2 + kare, 2 + kare, en * kare, boy * kare, DOLGU, 'none', 0)
for i in range(8):
    c.cizgi(2 + i * kare, 2, 2 + i * kare, 2 + 5 * kare, '#b9c4f2', 1)
for i in range(6):
    c.cizgi(2, 2 + i * kare, 2 + 7 * kare, 2 + i * kare, '#b9c4f2', 1)
c.dik(2 + kare, 2 + kare, en * kare, boy * kare, 'none', LACIVERT, 2.4)
alan = Q(en * olc, 100) * Q(boy * olc, 100)
T.soru(f'Aşağıda 1 : {olc} ölçekli bir planda dikdörtgen biçimindeki bir salon boyalı olarak gösterilmiştir. '
       'Plandaki her karenin bir kenarı 1 cm’dir.', S(15, 16, 30, 32, alan), dogru=alan, sekil=c.svg(),
       sor='Buna göre salonun gerçek alanı kaç m²’dir?',
       cozum=f'Planda 5 cm × 3 cm, gerçekte 10 m × 6 m → alan {alan} m².')

# 23
o1 = all(Q(u, p) > Q(u, p + 1000) for u in (10**5, 10**6) for p in (1000, 25000, 100000))
o2 = 4 * 25000 == 1 * 100000
o3 = Q(10**6, 100000) == 2 * Q(10**6, 50000)
dg = {r for r, v in zip(('I', 'II', 'III'), (o1, o2, o3)) if v}
T.soru('Ölçeği 1 : n biçiminde verilen haritalarla ilgili aşağıdaki ifadeler veriliyor.'
       + onculler('n büyüdükçe aynı yol haritada daha kısa görünür.',
                  '1 : 25 000 ölçekli haritada 4 cm, gerçekte 1 km’dir.',
                  '1 : 100 000 ölçekli haritadaki bir uzunluk, 1 : 50 000 ölçekli haritadakinin 2 katıdır (aynı yol için).'),
       oncul_sik(dg, [('Yalnız I', ['I']), ('Yalnız II', ['II']), ('I ve II', ['I', 'II']),
                      ('I ve III', ['I', 'III']), ('I, II ve III', ['I', 'II', 'III'])]),
       dogru=True, sor='İfadelerinden hangileri doğrudur?',
       cozum='I doğru; II: 4 · 25 000 = 100 000 cm = 1 km, doğru. III yanlış: uzunluk 2 katı değil, yarısıdır.')

# ===================== KARIŞIM =====================
# 24
ornekler = [(Q(m), Q(4 * m)) for m in range(1, 60)]          # (tuz, su): tuz/su = 1/4
oran = tek([t / w for t, w in ornekler])
dg = {r for r, f in (('I', lambda t, w: t / (t + w) == Q(20, 100)),
                     ('II', lambda t, w: all((t + e) / (w + e) == oran for e in range(1, 60))),
                     ('III', lambda t, w: all((t - t * Q(p, 100)) / (w - w * Q(p, 100)) == oran for p in range(1, 100))))
      if all(f(t, w) for t, w in ornekler)}
T.soru(f'Bir tuzlu su karışımında tuz kütlesinin su kütlesine oranı {kesir(1, 4)}’tür.'
       + onculler('Karışımın kütlece %20’si tuzdur.',
                  'Karışıma eşit kütlede tuz ve su eklenirse bu oran değişmez.',
                  'Karışımın bir kısmı dökülürse kalan karışımda bu oran değişmez.'),
       oncul_sik(dg, [('Yalnız I', ['I']), ('I ve II', ['I', 'II']), ('I ve III', ['I', 'III']),
                      ('II ve III', ['II', 'III']), ('I, II ve III', ['I', 'II', 'III'])]),
       dogru=True, sor='İfadelerinden hangileri doğrudur?',
       cozum='I: tuz k, su 4k → k/5k = %20. II yanlış: (k + e)/(4k + e) oranı 1/4’ten büyük olur. '
             'III: karışım her yerinde aynı olduğundan oran korunur.')

# 25
sonuc = (Q(1, 4) + Q(1, 5)) / (Q(3, 4) + Q(4, 5))
c = Cizim(292, 76)
for y, ad, n in ((4, 'K', 4), (42, 'L', 5)):
    c.yazi(14, y + 21, ad, 14)
    for i in range(n):
        w = 260 / n
        c.dik(28 + i * w, y, w, 30, TURUNCU if i == 0 else DOLGU)
        c.yazi(28 + i * w + w / 2, y + 20, 'tuz' if i == 0 else 'su', 12, '#fff' if i == 0 else LACIVERT)
T.soru('Kütleleri eşit K ve L tuzlu su karışımlarının bileşimi, eş parçalarla aşağıda gösterilmiştir.',
       S(Q(9, 40), Q(1, 4), Q(2, 7), sonuc, Q(9, 20)), dogru=sonuc, sekil=c.svg(),
       sor='K ve L karışımlarının tamamı karıştırılırsa yeni karışımda tuzun suya oranı kaç olur?',
       cozum=f'Her biri 20 g alınsın: tuz 5 + 4 = 9 g, su 15 + 16 = 31 g → {kesir(9, 31)}.')

# 26
boya = {'K': (2, 6), 'L': (3, 7), 'M': (4, 11), 'N': (5, 13), 'P': (6, 18)}
pay = {a: Q(s, s + b) for a, (s, b) in boya.items()}
koyu = max(pay, key=pay.get)
assert list(pay.values()).count(pay[koyu]) == 1
T.soru('Siyah ve beyaz boya karıştırılarak beş farklı gri boya hazırlanmıştır. Karışımda siyah boyanın oranı '
       'büyüdükçe gri renk koyulaşmaktadır.', [(a, a == koyu) for a in boya], dogru=True,
       sekil=tablo(['Boya'] + list(boya), ['Siyah (L)'] + [v[0] for v in boya.values()],
                   ['Beyaz (L)'] + [v[1] for v in boya.values()]),
       sor='Buna göre en koyu gri boya hangisidir?',
       cozum=f'Siyah/beyaz oranları: K 1/3, L 3/7, M 4/11, N 5/13, P 1/3. En büyüğü {koyu}’dir.')

# 27
seker = Q(200, 5)
ekle = tek([e for e in range(0, 400) if (seker + e) / (200 - seker) == Q(1, 2)])
T.soru(f'200 g şekerli suda şeker kütlesinin su kütlesine oranı {kesir(1, 4)}’tür.<br>'
       f'Bu oranın {kesir(1, 2)} olması için karışıma kaç gram şeker eklenmelidir?', S(10, 20, 25, 30, ekle),
       dogru=ekle,
       cozum=f'Şeker {seker} g, su {200 - seker} g. Oran 1/2 için şeker 80 g olmalı: {ekle} g eklenir.')

# ===================== BİLEŞİK ORANTI =====================
# 28
hiz = Q(400, 5 * 8)
sa = Q(720) / (6 * hiz)
T.soru('Özdeş 5 makine 8 saatte 400 parça üretmektedir.<br>'
       'Buna göre bu makinelerin 6 tanesi 720 parçayı kaç saatte üretir?', S(10, sa, 15, 18, 20), dogru=sa,
       cozum=f'Bir makine saatte {hiz} parça üretir: 6 · {hiz} · t = 720 → t = {sa} saat.')

# 29
kat = tek([(Q(3 * a) / (Q(b, 2))) / Q(a, b) for a in range(1, 20) for b in range(1, 20)])
T.soru('Pozitif z çokluğu, x ile doğru ve y ile ters orantılıdır.<br>'
       'x 3 katına çıkarılır, y yarıya indirilirse z kaç katına çıkar?', S(Q(3, 2), Q(5, 2), 3, 5, kat), dogru=kat,
       cozum=f'z = k · x / y → yeni z = k · 3x / (y/2) = 6 · z.')

# 30
gun = Q(12 * 8 * 10, 16 * 5)
T.soru('Aynı hızla çalışan işçilerin aynı işi bitirme planları tabloda verilmiştir.',
       S(8, 9, 10, gun, 15), dogru=gun,
       sekil=tablo(['Plan', '1', '2'], ['İşçi sayısı', 12, 16], ['Günlük çalışma (saat)', 8, 5],
                   ['Süre (gün)', 10, '?']),
       sor='Buna göre tabloda “?” yerine hangi sayı gelmelidir?',
       cozum=f'İşçi · saat · gün sabit: 12 · 8 · 10 = 16 · 5 · g → g = {gun}.')

T.yaz(D)
