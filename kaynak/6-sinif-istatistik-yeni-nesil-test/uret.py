"""6. Sınıf İstatistiksel Araştırma yeni nesil test (20 soru, 4 şık). Kullanım: python3 uret.py  ->  test.html
Her cevap sorunun verilerinden bağımsız hesaplanır; dört şıktan yalnız birinin doğru olduğu assert ile denetlenir."""
import os, sys
from collections import Counter
from fractions import Fraction as Q
from statistics import median
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.dont_write_bytecode = True
from ayt_ozet import TEMALAR

PID = '6-sinif-istatistik-yeni-nesil-test'
K, KK, DOLGU, ACIK, KOYU = '#007A91', '#00525F', '#d4eef2', '#ecf9fb', '#222'


# ---------- SVG ----------
def svg(w, h, *g):
    assert w <= 322
    return f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}">{"".join(g)}</svg>'


def yazi(x, y, m, boy=15, renk=KK, hiza='middle'):
    return (f'<text x="{x:g}" y="{y:g}" text-anchor="{hiza}" font-family="DejaVu Sans" font-size="{boy}" '
            f'font-weight="700" fill="{renk}">{m}</text>')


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




def ort(v):
    return Q(sum(v), len(v))


def aciklik(v):
    return max(v) - min(v)


def tepeler(v):
    c = Counter(v)
    m = max(c.values())
    return [] if m == 1 else [x for x in c if c[x] == m]


def tek(v):
    t = tepeler(v)
    assert len(t) == 1
    return t[0]


def vg(x):
    """ondalıkta virgül."""
    return f'{float(x):g}'.replace('.', ',')


def say(*v):
    return [(vg(x), Q(str(x))) for x in v]


def nokta_g(x0, y0, veri, lo, hi, ara, r=8, baslik='', boy=13):
    c = Counter(veri)
    X = lambda v: x0 + (v - lo) * ara
    g = [cz(X(lo) - ara / 2, y0, X(hi) + ara / 2, y0, KOYU, 1.6)]
    for v in range(lo, hi + 1):
        g.append(cz(X(v), y0 - 3, X(v), y0 + 4, KOYU) + yazi(X(v), y0 + 18, v, boy, KOYU))
        for i in range(c[v]):
            g.append(daire(X(v), y0 - r - 4 - i * (2 * r + 2), r, K, KK, 1))
    if baslik:
        g.append(yazi((X(lo) + X(hi)) / 2, y0 + 37, baslik, 12.5))
    assert sum(c[v] for v in range(lo, hi + 1)) == len(veri)
    return ''.join(g)


def kok_yaprak(veri, baslik):
    kokler = list(range(min(veri) // 10, max(veri) // 10 + 1))
    h = 28
    g = [yazi(150, 15, baslik, 14),
         dik(40, 22, 60, 26, '#ffe6a8', '#a86400'), yazi(70, 41, 'Kök', 14),
         dik(100, 22, 160, 26, DOLGU), yazi(180, 41, 'Yaprak', 14)]
    for i, k_ in enumerate(kokler):
        y = 48 + i * h
        g.append(dik(40, y, 60, h, '#fff', '#a86400', 1.1) + dik(100, y, 160, h, '#fff', K, 1.1) + yazi(70, y + 20, k_, 16, '#a86400'))
        for j, u in enumerate(sorted(v % 10 for v in veri if v // 10 == k_)):
            g.append(yazi(120 + j * 27, y + 20, u, 16, K))
    ex = sorted(veri)[0]
    g.append(yazi(150, 48 + len(kokler) * h + 19, f'Anahtar: {ex // 10} | {ex % 10} = {ex}', 12.5))
    return svg(300, 48 + len(kokler) * h + 26, *g)


def liste(v):
    return ', '.join(map(str, v))


def ifade(m):
    return f'<div class="ifade">{m}</div>'


# 1 cevaplardan araştırma sorusuna
s = [('En sevdiğin yemek hangisi?', 'ad'), ('Okulumuzun adı ne?', 'tek'),
     ('Geçen ay kaç kez tiyatroya gittin?', 'sayı'), ('Hangi mevsimde doğdun?', 'ad')]
ekle('Bir öğrenci, araştırma sorusunu arkadaşlarına soruyor ve şu cevapları topluyor:', ifade('0, 2, 1, 0, 3, 1'),
     'Bu öğrenci hangi soruyu sormuş olabilir?', [(a, b == 'sayı') for a, b in s], True,
     'Cevaplar kişiden kişiye değişen sayılardır; tiyatroya gitme sayısı sorulmuş olabilir.', sirali=False)

# 2 kategorik veri
s = [('En sevdiğin ağaç hangisi?', 'ad'), ('Bu hafta markete kaç kez gittin?', 'sayı'),
     ('Cüzdanında kaç madenî para var?', 'sayı'), ('Kaç süt dişin döküldü?', 'sayı')]
ekle('Dört öğrenci, arkadaşlarına sormak için birer soru hazırlıyor.', '',
     'Hangi sorunun cevapları <u>kategorik</u> veridir?', [(a, b == 'ad') for a, b in s], True,
     'Ağaç adları gruptur; diğer cevaplar sayılarak bulunur.', sirali=False)

# 3 doğru nokta grafiği
veri = [3, 1, 4, 3, 2, 3, 4, 1, 3, 2]
secenek = {'A': [1, 1, 2, 2, 2, 3, 3, 3, 4, 4], 'B': sorted(veri), 'C': [1, 1, 2, 2, 3, 3, 3, 3, 4],
           'D': [1, 2, 2, 3, 3, 3, 3, 4, 4, 4]}


def mini(x, y, h, v):
    return dik(x, y, 150, 108, '#fff', '#a9d6de', 1.2, 8) + yazi(x + 14, y + 19, h + ')', 14) + nokta_g(x + 33, y + 83, v, 1, 4, 28, 7)


g = [mini(4 + (i % 2) * 158, 4 + (i // 2) * 116, h, v) for i, (h, v) in enumerate(secenek.items())]
ekle(f'10 öğrenciye kaç çeşit sebze yetiştirdikleri soruluyor. Cevaplar: {liste(veri)}.', svg(316, 232, *g),
     'Bu verinin nokta grafiği hangisidir?', [(h, Counter(v) == Counter(veri)) for h, v in secenek.items()], True,
     '1’den 2, 2’den 2, 3’ten 4, 4’ten 2 nokta olmalıdır.', sirali=False)

# 4 iki ortalamayı karşılaştırma: balık
kaan, nil = [7, 9, 11], [8, 10, 11, 15]
g = []
for i, (ad, v) in enumerate((('Kaan (3 gün)', kaan), ('Nil (4 gün)', nil))):
    y = 6 + i * 50
    g.append(dik(8, y, 300, 42, DOLGU if i == 0 else '#fff', KK, 1.8, 9) + yazi(22, y + 27, ad, 13, KK, 'start')
             + yazi(222, y + 28, ' · '.join(map(str, v)), 17))
ekle('Kaan 3 gün, Nil 4 gün balık tutmuştur. Her gün tuttukları balık sayıları aşağıdadır.', svg(316, 102, *g),
     'Nil’in günlük ortalaması, Kaan’ınkinden kaç fazladır?', say(1, 2, 11, 17), ort(nil) - ort(kaan),
     f'Kaan: {sum(kaan)} ÷ 3 = {vg(ort(kaan))}. Nil: {sum(nil)} ÷ 4 = {vg(ort(nil))}. Fark {vg(ort(nil) - ort(kaan))}.')

# 5 kök-yaprak: en büyük iki veri
v4 = [23, 16, 34, 25, 43, 17, 27, 38, 25]
iki = sorted(v4)[-2:]
ekle('Bir kulüpteki öğrencilerin yaptığı kâğıttan kuş sayıları aşağıda gösterilmiştir.', kok_yaprak(v4, 'Kuş sayıları'),
     'En büyük iki verinin toplamı kaçtır?', say(11, 33, 77, 81), Q(sum(iki)),
     f'En büyük iki veri {iki[1]} ve {iki[0]}; {iki[1]} + {iki[0]} = {sum(iki)}.')

# 6 tepe değer: ayakkabı
v6 = [36, 39, 38, 37, 38, 40, 36, 38, 39, 38, 37, 36]
g = [dik(x := 8 + (i % 6) * 51, 8 + (i // 6) * 42, 44, 34, '#fff', KK, 1.6, 7) + yazi(8 + (i % 6) * 51 + 22, 31 + (i // 6) * 42, n, 16) for i, n in enumerate(v6)]
ekle('Bir mağaza bugün sattığı ayakkabıların numaralarını not etmiştir. En çok satılan numaradan yeni sipariş verecektir.',
     svg(314, 90, *g), 'Mağaza hangi numarayı sipariş etmelidir?', say(36, 37, 38, 39), Q(tek(v6)),
     f'38 numara {v6.count(38)} kez satılmıştır; tepe değer 38’dir.', senaryo=True)

# 7 ortanca: formalar
v7 = [23, 17, 31, 19, 26, 14, 28]
g = []
for i, n in enumerate(v7):
    x, y = 12 + (i % 4) * 76 + (38 if i >= 4 else 0), 8 + (i // 4) * 72
    g.append(cok([(x + 16, y), (x + 26, y + 7), (x + 40, y + 7), (x + 50, y), (x + 66, y + 14), (x + 56, y + 27), (x + 52, y + 23),
                  (x + 52, y + 62), (x + 14, y + 62), (x + 14, y + 23), (x + 10, y + 27), (x, y + 14)]) + yazi(x + 33, y + 45, n, 18))
ekle('Yedi oyuncunun bu sezon oynadığı maç sayısı formasının üstüne yazılmıştır.', svg(316, 148, *g), 'Bu sayıların ortancası kaçtır?',
     say(19, 23, 26, 31), Q(median(v7)), f'Sıra: {liste(sorted(v7))}; ortadaki sayı {median(v7)}.')

# 8 kök-yaprak tepe değer
v8 = [12, 16, 21, 16, 33, 24, 16, 33, 28]
ekle('Bir sınıftaki bazı öğrencilerin topladığı kestane sayıları gösterilmiştir.', kok_yaprak(v8, 'Kestane sayıları'),
     'Bu verilerin tepe değeri kaçtır?', say(16, 21, 24, 33), Q(tek(v8)), f'16 üç kez, 33 iki kez geçer. Tepe değer {tek(v8)}.')

# 9 otopark: gösterimden bulunamayan bilgi
v9 = [45, 31, 27, 47, 53, 40, 36, 51, 29, 42, 56, 34, 47, 38]
assert len(v9) == 14
s = [('En çok araç gelen günde kaç araç geldiği', 'deger'), ('Verilerin açıklığı', 'deger'),
     ('Verilerin tepe değeri', 'deger'), ('İlk gün kaç araç geldiği', 'sira')]
ekle('Bir otoparka 14 gün boyunca gelen araç sayıları gösterilmiştir.', kok_yaprak(v9, 'Günlük araç sayıları'),
     'Hangisi bu gösterimden <u>bulunamaz</u>?', [(a, b == 'sira') for a, b in s], True,
     'Yapraklar küçükten büyüğe dizilir; hangi sayının hangi güne ait olduğu belli değildir.', senaryo=True, sirali=False)

# 10 nokta grafiğinden ortalama
v10 = [1, 2, 3, 3, 3, 4, 4, 4, 5, 5]
ekle('10 öğrencinin kısa bir sınavdaki doğru sayıları nokta grafiğinde gösterilmiştir.',
     svg(300, 118, nokta_g(46, 75, v10, 1, 5, 52, 9, 'Doğru sayısı')), 'Doğru sayılarının ortalaması kaçtır?',
     say(3, '3.2', '3.4', 4), ort(v10), f'Toplam {sum(v10)}; {sum(v10)} ÷ 10 = {vg(ort(v10))}')

# 11 ortalama değişimi
n11, o11, ek = 5, 9, 10
ekle(f'Beş arkadaşın bilye sayılarının ortalaması {o11}’dur. Arkadaşlardan biri {ek} bilye daha alıyor. Diğerlerinin bilye sayısı değişmiyor.',
     '', 'Yeni ortalama kaç olur?', say(11, 12, 19, 55), Q(n11 * o11 + ek, n11),
     f'Toplam 5 · 9 = 45 iken 55 olur; 55 ÷ 5 = 11.')

# 12 eksik kart, ortanca
kartlar = [4, 6, None, 11, 13, 17]
g = []
for i, n in enumerate(kartlar):
    x = 8 + i * 51
    g.append(dik(x, 8, 44, 56, '#fff' if n else '#ffe6a8', KK if n else '#a86400', 2, 8) + yazi(x + 22, 43, n if n else '?', 19))
uyan = [t for t in range(kartlar[1], kartlar[3] + 1) if median([t if z is None else z for z in kartlar]) == 9]
assert len(uyan) == 1
ekle('Kartlardaki doğal sayılar küçükten büyüğe dizilmiştir. Bir sayı kapatılmıştır. Ortanca 9’dur.',
     svg(316, 72, *g), 'Kapalı karttaki sayı kaçtır?', say(6, 7, 8, 9), Q(uyan[0]),
     f'Ortanca, 3. ve 4. sayının ortasıdır: (? + 11) ÷ 2 = 9 olması için ? = {uyan[0]}.')

# 13 dördüncü gün
bilinen, hedef = [12, 17, 11], 14
g = []
for i, n in enumerate(bilinen + ['?']):
    x = 8 + i * 77
    g.append(dik(x, 8, 70, 60, DOLGU if n != '?' else '#ffe6a8', KK, 1.8, 8) + yazi(x + 35, 28, f'{i+1}. gün', 12) + yazi(x + 35, 56, n, 20))
dorduncu = [t for t in range(0, 101) if ort(bilinen + [t]) == hedef]
ekle(f'Zeynep bulmaca kitabından dört gün boyunca soru çözüyor. Dört günün ortalaması {hedef} sorudur.', svg(316, 76, *g),
     '4. gün kaç soru çözmüştür?', say(12, 14, 15, 16), Q(dorduncu[0]),
     f'Toplam 4 · 14 = 56. İlk üç gün {sum(bilinen)}; 56 − {sum(bilinen)} = {dorduncu[0]}.', senaryo=True)

# 14 çift sayıda ortanca
v14 = [9, 4, 12, 7, 15, 6, 10, 11]
ekle('Bir basketbol takımının sekiz maçta attığı üçlük sayıları verilmiştir.', ifade('&nbsp; '.join(map(str, v14))),
     'Bu verilerin ortancası kaçtır?', say(8, 9, '9.5', 11), Q(str(median(v14))),
     f'Sıra: {liste(sorted(v14))}; (9 + 10) ÷ 2 = 9,5')

# 15 nokta grafiğinden açıklık
v15 = [3, 4, 4, 5, 5, 5, 6, 7, 7, 9, 11, 11]
ekle('Bir sinemada 12 seansta boş kalan koltuk sayıları gösterilmiştir.',
     svg(316, 110, nokta_g(30, 68, v15, 3, 11, 32, 8, 'Boş koltuk sayısı')), 'Bu verilerin açıklığı kaçtır?',
     say(8, 9, 11, 12), Q(aciklik(v15)), f'{max(v15)} − {min(v15)} = {aciklik(v15)}')

# 16 açıklık, herkes büyüyünce
ac, yil = 9, 4
yaslar = [5, 8, 11, 14]
assert aciklik(yaslar) == ac
ekle(f'Dört kuzenin bugünkü yaşlarının açıklığı {ac}’dur.', '',
     f'{yil} yıl sonra bu dört kuzenin yaşlarının açıklığı kaç olur?', say(5, 9, 13, 17), Q(aciklik([y + yil for y in yaslar])),
     'En büyük ve en küçük yaş 4’er artar; aralarındaki fark yine 9’dur.', senaryo=True)

# 17 ortalamanın uygun olmadığı takım
tk = {'A': [20, 22, 23, 25], 'B': [14, 15, 17, 18], 'C': [41, 43, 44, 48], 'D': [6, 7, 9, 58]}
g = []
for i, (h, v) in enumerate(tk.items()):
    x, y = 6 + (i % 2) * 156, 6 + (i // 2) * 62
    g.append(dik(x, y, 148, 54, '#fff', KK, 1.8, 9) + yazi(x + 74, y + 21, h + ' takımı', 13) + yazi(x + 74, y + 43, ' · '.join(map(str, v)), 15))


def uzaklik(v):
    s_ = sorted(v)
    return Q(s_[-1] - s_[-2], s_[-2] - s_[0])


ekle('Bir yarışmada dört takımın üyelerinin aldığı puanlar kartlara yazılmıştır.', svg(312, 130, *g),
     'Hangi takımın puanlarını anlatmak için ortalama uygun <u>değildir</u>?',
     [(h, uzaklik(v) > 2) for h, v in tk.items()], True,
     'D takımında 58 uçtaki değerdir; ortalama 20 olur ve üç puandan da çok büyüktür.', senaryo=True, sirali=False)

# 18 yeni veri: hangisi değişmez
v18 = [6, 7, 7, 8, 12]
v18y = v18 + [50]
olc = [('Tepe değer', tek), ('Ortalama', ort), ('Ortanca', median), ('Açıklık', aciklik)]
ekle(f'{liste(v18)} verilerine 50 sayısı ekleniyor.', ifade(f'{liste(v18)} &nbsp;+&nbsp; 50'),
     'Aşağıdakilerden hangisinin değeri <u>değişmez</u>?', [(a, f(v18) == f(v18y)) for a, f in olc], True,
     'Tepe değer yine 7’dir. Ortalama, ortanca ve açıklık büyür.', sirali=False)

# 19 Efe’nin iddiası
ls = [[6, 7, 8], [5, 7, 9], [5, 6, 10], [4, 6, 8]]
ekle('Efe, “Ortalama 7 ise verilerden biri mutlaka 7’dir.” diyor. Arkadaşı bir örnekle Efe’nin yanıldığını gösteriyor.', '',
     'Arkadaşı hangi verileri göstermiş olabilir?', [(liste(v), ort(v) == 7 and 7 not in v) for v in ls], True,
     '5, 6, 10 sayılarının ortalaması 7’dir ama içlerinde 7 yoktur.', senaryo=True, sirali=False)

# 20 yanlış yorum
v20 = [1, 1, 2, 2, 2, 2, 3, 3, 3, 4, 4, 6]
ifd = [('12 öğrenciden veri toplanmıştır.', len(v20) == 12), ('Tepe değer 2’dir.', tek(v20) == 2),
       ('Verilerin açıklığı 5’tir.', aciklik(v20) == 5),
       ('Öğrencilerin yarıdan fazlası 3’ten çok bulmaca çözmüştür.', sum(x > 3 for x in v20) > len(v20) / 2)]
ekle('Grafik, bir gruptaki öğrencilerin hafta sonu çözdüğü bulmaca sayılarını gösteriyor.',
     svg(300, 122, nokta_g(40, 80, v20, 1, 6, 44, 8, 'Bulmaca sayısı')), 'Aşağıdakilerden hangisi <u>yanlıştır</u>?',
     [(a, not d) for a, d in ifd], True, '3’ten çok çözen 3 öğrenci vardır; 12’nin yarısından azdır.', sirali=False)

# ---------- denetim ----------
assert len(SORU) == 20
senaryolu = [i for i, z in enumerate(SORU, 1) if z['senaryo']]
assert 6 <= len(senaryolu) <= 7, senaryolu
anahtar = ''.join(z['harf'] for z in SORU)
assert Counter(anahtar) == Counter(A=5, B=5, C=5, D=5), (anahtar, Counter(anahtar))
assert not any(anahtar[i] == anahtar[i + 1] == anahtar[i + 2] for i in range(18)), anahtar


# ---------- sayfa ----------
def soru(n, z):
    uz = max(len(o) for o in z['sik'])
    k = 4 if uz <= 6 else (2 if uz <= 14 else 1)
    return (f'<div class="soru"><span class="no">{n}</span><p>{z["metin"]}</p>{z["sekil"]}<p>{z["sor"]}</p>'
            f'<div class="siklar" style="grid-template-columns:repeat({k},1fr)">'
            + ''.join(f'<div class="sik"><b>{h})</b> {o}</div>' for h, o in zip('ABCD', z['sik'])) + '</div><div class="alan"></div></div>')


SUTUN = ((1, 2), (3, 4), (5, 6, 7), (8, 9), (10, 11, 12), (13, 14, 15), (16, 17, 18), (19, 20))
assert [i for s_ in SUTUN for i in s_] == list(range(1, 21))


def sutun(ns):
    return '<div class="sutun">' + ''.join(soru(i, SORU[i - 1]) for i in ns) + '</div>'


tablo = ('<table class="anahtar">' + ''.join(
    '<tr>' + ''.join(f'<th>{i + j + 1}</th>' for j in range(10)) + '</tr><tr>'
    + ''.join(f'<td>{SORU[i + j]["harf"]}</td>' for j in range(10)) + '</tr>' for i in (0, 10)) + '</table>')
cozumler = ''.join(f'<div class="cozum"><b>{i}.</b> {z["cozum"]}</div>' for i, z in enumerate(SORU, 1))
CSS = TEMALAR['lgs'] + '''
.serit{background:var(--mz1);border-left-color:var(--mavi)}
.sorular{column-rule-color:#c4e3e8;font-size:14.3px;line-height:1.5;height:auto}
.soru{margin:0;padding-bottom:36px}.soru p{margin:0 0 6px}
.soru svg{display:block;margin:6px auto 9px}
.siklar{margin-top:10px;gap:11px 6px;font-size:15px}
.sik{white-space:normal}
.sayfa{height:966px;display:flex;flex-direction:column}.sayfa+.sayfa{break-before:page}
.sayfa>*{flex:none}
.sayfa>.ikili{flex:1;min-height:0;display:grid;grid-template-columns:1fr 1fr;gap:0 24px;font-size:14.3px;line-height:1.5}
.sutun{display:flex;flex-direction:column;min-height:0;gap:14px}.sutun+.sutun{border-left:1px solid #c4e3e8;padding-left:14px;margin-left:-14px}
.sutun>.soru{flex:1 1 auto;display:flex;flex-direction:column;padding:0}
.soru>svg,.soru>p,.soru>.ifade,.soru>.siklar,.soru>.no{flex:none}.soru>.no{align-self:flex-start}
.alan{flex:1;min-height:0;margin:9px 2px 0 0;border-radius:9px;background:radial-gradient(#b4d3d9 1px,transparent 1.2px) 0 0/18px 18px}
.us{white-space:nowrap}
sup{font-size:.74em}
.ifade{text-align:center;font-size:19px;font-weight:700;color:var(--lacivert);background:var(--mz1);border:1px solid var(--kenar);border-radius:9px;padding:13px 6px;margin:6px 2px 9px 0}
.baslik-kutusu h1{font-size:19px!important;line-height:1.3!important}
.anahtar{width:calc(100% - 2px)!important}.anahtar th,.anahtar td{border-color:#8fc6cf}
.cozumler{font-size:12.8px;line-height:19px}.cozum{margin-bottom:9px}
.sayfa>.serit,.sayfa>.bolum,body>.bolum,.baslik-kutusu{margin-right:2px}
'''
BAS = ('<div class="baslik-kutusu"><img class="logo-tam" src="../logo-tam.png" alt="mustafaktoriyel"><div><h1>6. Sınıf Matematik<br>'
     'İstatistiksel Araştırma – Yeni Nesil Test</h1><div class="alt">Veri türleri&nbsp;• Grafikler&nbsp;• Ortalama&nbsp;• '
     'Ortanca&nbsp;• Tepe değer&nbsp;• Açıklık&nbsp;• Yorumlama</div></div></div>'
     '<div class="bilgi"><span class="a">Adı Soyadı:</span><span class="b">Sınıf:</span><span class="c">No:</span><span class="d">Süre: 40 dk</span></div>'
     '<div class="serit">Bu test <b>20 sorudan</b> oluşmaktadır. Her sorunun yalnızca bir doğru cevabı vardır. '
     'Önce <b>İstatistiksel Araştırma Konu Özetini</b> gözden geçirmen önerilir.</div>'
       '<div class="bolum">İSTATİSTİKSEL ARAŞTIRMA <span class="t">(Sorular 1–20)</span></div>')
H = ('<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8">'
     '<meta name="ust-yazi" content="6. Sınıf Matematik • İstatistiksel Araştırma"><meta name="tema" content="lgs">'
     f'<meta name="qr" content="https://pdf.mustafaktoriyel.com/k/{PID}/">'
     f'<link rel="stylesheet" href="../sablon.css"><title>İstatistiksel Araştırma – Yeni Nesil Test</title><style>{CSS}</style></head><body>'
     + ''.join(f'<div class="sayfa">{BAS if i == 0 else ""}<div class="ikili">{sutun(SUTUN[2*i])}{sutun(SUTUN[2*i+1])}</div></div>' for i in range(4)) +
     f'<div style="break-before:page"></div><div class="bolum">CEVAP ANAHTARI</div>{tablo}'
     f'<div class="bolum">KISA ÇÖZÜMLER</div><div class="cozumler">{cozumler}</div></body></html>')
with open(os.path.join(D, 'test.html'), 'w', encoding='utf-8') as f:
    f.write(H)
print(anahtar, 'senaryolu:', senaryolu)
