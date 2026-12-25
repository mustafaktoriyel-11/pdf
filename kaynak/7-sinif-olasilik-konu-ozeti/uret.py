"""7. Sınıf Teorik Olasılık konu özeti (8 kutu, 8 sayfa). Kullanım: python3 uret.py  ->  konu-ozeti.html"""
import math, os, sys
from fractions import Fraction as Q
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.dont_write_bytecode = True
from ayt_ozet import *

PID = '7-sinif-olasilik-konu-ozeti'
K, KK, KA, A, AA, KOYU, SOLUK = '#007A91', '#00525F', '#c9ecf1', '#a86400', '#ffe6a8', '#222', '#5f7378'
k = kesir


def bk(a, b):
    return f'<span class="bk">{kesir(a, b)}</span>'


SAYAC = [0]


def hata(durum, yanlis, dogru, neden):
    """'Sık hata' şeridi + tek cümlelik neden."""
    SAYAC[0] = 0
    return (f'<div class="hata"><b class="et">Sık hata</b><div class="d">{durum}<br><span style="font-size:12px;color:#6b4a00">{neden}</span></div>'
            f'<div class="s">{YOK} {yanlis}</div><div class="s">{VAR} {dogru}</div></div>')


def dene(soru, cevap):
    """Öğrencinin çözeceği soru; cevap ters yazılır."""
    SAYAC[0] += 1
    return (f'<div style="display:flex;align-items:center;gap:10px;padding:3px 12px;border-top:1px solid var(--kenar);font-size:13.5px">'
            f'<b style="color:{K}">Sen dene {SAYAC[0]}</b><span style="flex:1">{soru}</span>'
            f'<span style="display:inline-block;transform:rotate(180deg);font-size:11px;color:{SOLUK}">Cevap: {cevap}</span></div>'
            f'<div style="flex:1;min-height:52px;display:flex;flex-direction:column;margin:0 12px 8px;border:1px dashed #9fc9d1;border-radius:10px;'
            f'background:#fff radial-gradient(#b4d3d9 1px,transparent 1.2px) 0 0/18px 18px"><span style="align-self:flex-start;background:#fff;padding:2px 8px;border-radius:10px;font-size:12px;color:{SOLUK}">İşlem alanın</span></div>')


def acik(m):
    return f'<div class="kural" style="font-size:13px">{m}</div>'


# ---------- SVG ----------
def svg(w, h, *g):
    return f'<svg class="graf" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{"".join(g)}</svg>'


def yazi(x, y, m, renk=KK, boy=15, hiza='middle'):
    return (f'<text x="{x:g}" y="{y:g}" text-anchor="{hiza}" font-family="DejaVu Sans" font-size="{boy}" '
            f'font-weight="700" fill="{renk}">{m}</text>')


def cz(a, b, c, d, renk=KOYU, kal=1.4, kesik=False):
    ek = ' stroke-dasharray="5 4"' if kesik else ''
    return f'<line x1="{a:g}" y1="{b:g}" x2="{c:g}" y2="{d:g}" stroke="{renk}" stroke-width="{kal}"{ek}/>'


def dik(x, y, w, h, dolgu='#fff', renk=KK, kal=1.4, rx=0):
    return (f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{rx}" fill="{dolgu}" '
            f'stroke="{renk}" stroke-width="{kal}"/>')


def daire(x, y, r, dolgu='#fff', renk=KK, kal=1.6):
    return f'<circle cx="{x:g}" cy="{y:g}" r="{r:g}" fill="{dolgu}" stroke="{renk}" stroke-width="{kal}"/>'


def dilim(cx, cy, r, a0, a1, dolgu):
    """açı: 12 yönünden saat yönünde, derece."""
    P = lambda a: (cx + r * math.sin(math.radians(a)), cy - r * math.cos(math.radians(a)))
    (x0, y0), (x1, y1) = P(a0), P(a1)
    return (f'<path d="M{cx:g} {cy:g}L{x0:.2f} {y0:.2f}A{r} {r} 0 {int(a1 - a0 > 180)} 1 {x1:.2f} {y1:.2f}Z" '
            f'fill="{dolgu}" stroke="{KK}" stroke-width="1.6" stroke-linejoin="round"/>')


def zar(x, y, n, a=34, dolgu='#fff'):
    yer = {1: [(2, 2)], 2: [(1, 1), (3, 3)], 3: [(1, 1), (2, 2), (3, 3)], 4: [(1, 1), (1, 3), (3, 1), (3, 3)],
           5: [(1, 1), (1, 3), (2, 2), (3, 1), (3, 3)], 6: [(1, 1), (1, 2), (1, 3), (3, 1), (3, 2), (3, 3)]}[n]
    assert len(yer) == n
    return dik(x, y, a, a, dolgu, KK, 1.8, 7) + ''.join(daire(x + a * i / 4, y + a * j / 4, a / 13, KK, KK, 0) for i, j in yer)


def P(cikti, kosul):
    cikti = list(cikti)
    return Q(sum(1 for c in cikti if kosul(c)), len(cikti))


ZAR = range(1, 7)

# ================= 1. Deney, çıktı, örnek uzay, olay: ağaç şeması =================
olay1 = [n for n in ZAR if n > 4]
assert olay1 == [5, 6]
g = [dik(265, 6, 120, 34, KA, KK, 1.8, 9), yazi(325, 29, 'Zar atma', KK, 15), yazi(255, 29, 'deney →', SOLUK, 13, 'end')]
for i, n in enumerate(ZAR):
    x = 70 + i * 102
    sec = n in olay1
    g.append(cz(325, 40, x, 90, A if sec else K, 2.6 if sec else 1.8))
    g.append(zar(x - 23, 91, n, 46, AA if sec else '#fff'))
    g.append(yazi(x, 158, str(n), A if sec else KK, 17))
g.append(f'<path d="M36 170v10H614v-10" fill="none" stroke="{K}" stroke-width="1.8"/>')
g.append(yazi(325, 201, 'Örnek uzay: 1, 2, 3, 4, 5, 6 (6 çıktı)', K, 16))
g.append(yazi(325, 226, 'Sarı olanlar “4’ten büyük sayı gelmesi” olayıdır: 5, 6', A, 15))
S1 = svg(650, 234, *g)
SOZ = 'KALEM'
assert len(set(SOZ)) == 5
asal = [n for n in ZAR if n > 1 and all(n % d for d in range(2, n))]
assert asal == [2, 3, 5]
MEVSIM = ['ilkbahar', 'yaz', 'sonbahar', 'kış']
assert len(MEVSIM) == 4 and [n for n in ZAR if n < 3] == [1, 2] and len([n for n in range(11, 20) if n % 2]) == 5
B1 = kutu(1, 'Deney, Çıktı, Örnek Uzay, Olay',
    'Bir deneyin olabilecek her sonucu bir <u>çıktıdır</u>. Tüm çıktılar <u>örnek uzayı</u>, örnek uzaydan seçtiklerimiz bir <u>olayı</u> oluşturur.',
    S1 + acik('Örnek uzayı <b>liste</b> ile ya da yukarıdaki gibi <b>ağaç şeması</b> ile gösterebilirsin.'),
    ornek(1, '“KALEM” sözcüğünün harfleri eş kartlara yazılıp bir kart çekiliyor. Örnek uzay nedir?', ['Her kart bir çıktıdır.'], 'K, A, L, E, M'),
    ornek(2, 'Bir zar atılıyor. “Asal sayı gelmesi” olayının çıktıları nelerdir?', ['Zardaki asal sayılara bak.'], '2, 3, 5'),
    dene('Dört mevsimin adı eş kartlarda; biri çekiliyor. Örnek uzayda kaç çıktı vardır?', '4')
    + dene('Zarda “3’ten küçük sayı gelmesi” olayının çıktıları nelerdir?', '1 ve 2')
    + dene('11’den 19’a kadar numaralı eş toplar var. “Tek sayı” olayı kaç çıktılıdır?', '5')
    + hata('Zar atılıyor. “Çift sayı gelmesi” olayının çıktıları', 'yalnız “çift”', '2, 4, 6', '“Çift sayı gelmesi” olayın adıdır; çıktılar zarın yüzündeki sayılardır.'))

# ================= 2. Olasılık formülü: bilyeler =================
bil = 'TSTTSTSTSTST'  # T: turkuaz, S: sarı
assert len(bil) == 12
bil = 'TTTTT' + 'SSSSSSS'
g = [yazi(325, 22, '12 eş bilye: biri bakmadan çekiliyor', KK, 15)]
for i, c in enumerate(bil):
    x = 120 + i * 37
    g.append(daire(x, 62, 16, K if c == 'T' else AA, KK, 1.8))
    g.append(yazi(x, 67, str(i + 1), '#fff' if c == 'T' else KK, 13))
g.append(f'<path d="M104 86v10H284v-10" fill="none" stroke="{K}" stroke-width="2"/>')
g.append(yazi(194, 119, 'istenen: 5 turkuaz', K, 15))
g.append(f'<path d="M104 130v10H543v-10" fill="none" stroke="{KK}" stroke-width="2"/>')
g.append(yazi(325, 163, 'tümü: 12 bilye', KK, 15))
S2 = svg(650, 172, *g)
assert P(bil, lambda c: c == 'T') == Q(5, 12)
assert P(range(1, 21), lambda n: n % 4 == 0) == Q(1, 4)
AY = ['Ocak', 'Şubat', 'Mart', 'Nisan', 'Mayıs', 'Haziran', 'Temmuz', 'Ağustos', 'Eylül', 'Ekim', 'Kasım', 'Aralık']
assert P(ZAR, lambda n: n > 2) == Q(2, 3) and P(AY, lambda a: a[0] == 'M') == Q(1, 6) and Q(4, 4 + 7) == Q(4, 11)
B2 = kutu(2, 'Olasılık Nasıl Hesaplanır?',
    'Çıktıların şansı eşitse: olasılık = olaya uyan çıktı sayısı ÷ tüm çıktı sayısı.',
    S2 + formul(f'Olasılık = {k("olayın çıktı sayısı", "tüm çıktı sayısı")}', f'O(turkuaz) = {k(5, 12)}')
    + acik('“O(turkuaz)”, “turkuaz bilye gelme olasılığı” demektir.'),
    ornek(1, '1’den 20’ye kadar numaralı eş kartlardan biri çekiliyor. 4’ün katı gelme olasılığı kaçtır?',
          ['4, 8, 12, 16, 20 → 5 çıktı'], bk(5, 20) + ' = ' + bk(1, 4)),
    ornek(2, 'Ayların adları eş kartlara yazılıp biri çekiliyor. “M” ile başlama olasılığı kaçtır?',
          ['Mart, Mayıs → 2 çıktı, tümü 12'], bk(2, 12) + ' = ' + bk(1, 6)),
    dene('Zarda 2’den büyük sayı gelme olasılığı kaçtır?', '2/3')
    + dene('Dışı aynı 11 çikolatanın 4’ü fındıklı. Biri alınıyor. Fındıklı gelme olasılığı kaçtır?', '4/11')
    + dene('1’den 15’e kadar numaralı kartlardan 5’in katı gelme olasılığı kaçtır?', '1/5')
    + hata('3 kırmızı, 1 mavi eş top: kırmızı gelme olasılığı', k(1, 2), k(3, 4), 'Renk sayısı değil, top sayısı sayılır.'))
assert P(range(1, 16), lambda n: n % 5 == 0) == Q(1, 5) and P('KKKM', lambda c: c == 'K') == Q(3, 4)

# ================= 3. 0 ile 1 arası: çarklar ve doğru =================
g = []
X = lambda v: 75 + float(v) * 500
degerler = [(Q(0), '0', '0', '%0', 'imkânsız'), (Q(1, 4), '1/4', '0,25', '%25', ''), (Q(1, 2), '1/2', '0,5', '%50', 'yarı yarıya'),
            (Q(3, 4), '3/4', '0,75', '%75', ''), (Q(1), '1', '1', '%100', 'kesin')]
g.append(cz(X(0), 128, X(1), 128, K, 7))
for v, ks, on, yz, ad in degerler:
    x = X(v)
    assert Q(yz[1:]) / 100 == v and Q(on.replace(',', '.')) == v
    g.append(daire(x, 50, 36, '#fff'))
    if v == 1:
        g.append(daire(x, 50, 36, K, KK))
    elif v:
        g.append(dilim(x, 50, 36, 0, float(v) * 360, K))
    g.append(daire(x, 128, 8, '#fff', KK, 2.6))
    g.append(yazi(x, 160, ks, KK, 18) + yazi(x, 182, on, K, 15) + yazi(x, 204, yz, A, 15))
    if ad:
        g.append(yazi(x, 227, ad, SOLUK, 13))
g.append(yazi(325, 251, 'boyalı gelme olasılığı  •  sağa gittikçe olay daha olası', SOLUK, 13))
S3 = svg(650, 260, *g)
assert Q(7, 20) == Q('0.35') and Q(3, 5) * 100 == 60 and Q(9, 25) == Q('0.36') and Q(45, 100) == Q(9, 20)
B3 = kutu(3, '0 ile 1 Arasında', 'Her olayın olasılığı 0 ile 1 arasındadır. Kesir, ondalık ya da yüzde olarak yazılabilir.',
    S3 + formul('0 ≤ olasılık ≤ 1') + acik('İmkânsız olayın olasılığı 0, kesin olayın olasılığı 1’dir.'),
    ornek(1, 'Olasılığı ' + k(7, 20) + ' olan olayı ondalık ve yüzde olarak yaz.', [k(7, 20) + ' = ' + k(35, 100)], '0,35 = %35'),
    ornek(2, 'Zar atılıyor. 7 gelme ve 7’den küçük gelme olasılıkları kaçtır?', ['7 yok; bütün yüzler 7’den küçük.'], '0 ve 1'),
    dene(f'{k(3, 5)} olasılığını yüzde olarak yaz.', '%60')
    + dene('%45 olasılığını en sade kesirle yaz.', '9/20')
    + dene(f'Hangisi daha olası: olasılığı {k(9, 25)} olan mı, 0,4 olan mı?', '0,4 olan')
    + hata('0,4 olasılığını yüzde olarak yaz.', '%4', '%40', '0,4 = 0,40 = 40/100 eder; virgülden sonraki tek rakama aldanma.'))
assert Q(9, 25) < Q('0.4') and P(ZAR, lambda n: n == 7) == 0 and P(ZAR, lambda n: n < 7) == 1

# ================= 4. Göreli sıklık =================
veri = [(10, 7), (50, 21), (100, 56), (200, 93), (500, 262), (1000, 489), (2000, 1006)]
X = lambda i: 112 + i * 80
Y = lambda v: 190 - (float(v) - 0.3) * 360
g = []
for v, ad in ((0.3, '0,3'), (0.5, '0,5'), (0.7, '0,7')):
    g.append(cz(80, Y(v), 620, Y(v), A if v == 0.5 else '#c9dfe3', 2.2 if v == 0.5 else 1, v == 0.5))
    g.append(yazi(70, Y(v) + 5, ad, A if v == 0.5 else SOLUK, 13, 'end'))
g.append(yazi(658, Y(0.5) - 24, 'teorik: 0,5', A, 13, 'end'))
pts = [(X(i), Y(Q(t, n))) for i, (n, t) in enumerate(veri)]
g.append(f'<polyline points="{" ".join(f"{x:g},{y:g}" for x, y in pts)}" fill="none" stroke="{K}" stroke-width="3"/>')
yaz_ = lambda q: f'{float(q):.3f}'.rstrip('0').replace('.', ',')
for i, ((x, y), (n, t)) in enumerate(zip(pts, veri)):
    g.append(daire(x, y, 5, K, KK))
    ust = Q(t, n) >= Q(1, 2)
    g.append(yazi(x, y - 11 if ust else y + 21, yaz_(Q(t, n)), KK, 13))
    g.append(yazi(x, 214, f'{n:,}'.replace(',', '\u00a0'), KK, 14) + yazi(x, 235, f'{t:,}'.replace(',', '\u00a0'), SOLUK, 13))
g.append(yazi(64, 214, 'atış', KK, 13, 'end') + yazi(64, 235, 'yazı', SOLUK, 13, 'end'))
g.append(yazi(10, 14, 'Bir paranın atışlarında “yazı”nın göreli sıklığı', KK, 14, 'start'))
S4 = svg(660, 242, *g)
assert Q(26, 40) == Q('0.65') and Q(18, 60) == Q('0.3') and Q(36, 80) == Q('0.45') and Q(3, 6) == Q(1, 2)
assert P(ZAR, lambda n: n == 4) == Q(1, 6)
B4 = kutu(4, 'Deney Sayısı Artınca', 'Göreli sıklık = olayın gerçekleşme sayısı ÷ deney sayısı. Deney sayısı çok artınca teorik olasılığa yaklaşır.',
    S4 + acik('Göreli sıklık her adımda yaklaşmak zorunda değildir; çok sayıda denemede yaklaşma eğilimi görülür.'),
    ornek(1, 'Bir para 40 kez atılıyor, 26 kez yazı geliyor. Yazının göreli sıklığı kaçtır?', ['26 ÷ 40'], '0,65'),
    ornek(2, 'Bir zar 6000 kez atılacak. 4 gelmesinin göreli sıklığının hangi sayıya yaklaşması beklenir?', ['Teorik olasılığa bak: 6 yüzden 1’i 4.'], bk(1, 6)),
    dene('Zar 60 kez atıldı, 18 kez 6 geldi. 6’nın göreli sıklığı kaçtır?', '0,3')
    + dene('Para 80 kez atıldı, 36 kez tura geldi. Turanın göreli sıklığı kaçtır?', '0,45')
    + dene('Zarda tek sayı gelmesinin teorik olasılığı kaçtır?', '1/2')
    + hata('Para art arda 4 kez yazı geldi. 5. atışta tura gelme olasılığı', '1/2’den büyük', '1/2', 'Para önceki atışları hatırlamaz; her atışta iki çıktı eşit şanslıdır.'))

# ================= 5. Tümleyen olay =================
harf = [(i % 10) < 3 for i in range(10)]
g = [yazi(325, 20, '1’den 10’a numaralı eş kartlar  •  A: “3 ya da daha küçük sayı”', KK, 15)]
for i in range(10):
    x = 45 + i * 56
    in_a = i + 1 <= 3
    g.append(dik(x, 36, 52, 66, AA if in_a else KA, KK, 1.8, 8) + yazi(x + 26, 78, str(i + 1), KK, 21))
g.append(f'<path d="M45 110v10H209v-10" fill="none" stroke="{A}" stroke-width="2"/>')
g.append(yazi(127, 145, 'A: 3 kart', A, 16) + yazi(127, 169, 'O(A) = 0,3', A, 16))
g.append(f'<path d="M213 110v10H601v-10" fill="none" stroke="{K}" stroke-width="2"/>')
g.append(yazi(407, 145, 'A’nın tümleyeni: 7 kart', K, 16) + yazi(407, 169, 'O(A olmaması) = 0,7', K, 16))
S5 = svg(650, 178, *g)
assert P(range(1, 11), lambda n: n <= 3) == Q('0.3') and 1 - Q('0.3') == Q('0.7')
assert 1 - Q(2, 9) == Q(7, 9) and 100 - 85 == 15 and 1 - P(ZAR, lambda n: n == 6) == Q(5, 6)
assert 1 - Q('0.04') == Q('0.96') and 1 - Q(5, 8) == Q(3, 8)
B5 = kutu(5, 'Tümleyen Olay', 'Bir olayın gerçekleşmemesi, o olayın <u>tümleyenidir</u>. İkisinin olasılıkları toplamı 1’dir.',
    S5 + formul('O(A) + O(A olmaması) = 1') + acik('0,3 + 0,7 = 1 &nbsp;•&nbsp; Bir olasılığı biliyorsan 1’den çıkar.'),
    ornek(1, f'Bir torbadan beyaz boncuk çekme olasılığı {k(2, 9)}. Beyaz çekmeme olasılığı kaçtır?', ['1 − ' + k(2, 9)], bk(7, 9)),
    ornek(2, 'Bir kutudaki ampullerden rastgele seçilenin sağlam olma olasılığı %85. Bozuk olma olasılığı kaçtır?', ['%100 − %85'], '%15'),
    dene('Zarda 6 gelmeme olasılığı kaçtır?', '5/6')
    + dene('Bir çekilişte kazanma olasılığı 0,04. Kazanamama olasılığı kaçtır?', '0,96')
    + dene(f'O(A olmaması) = {k(5, 8)} ise O(A) kaçtır?', '3/8')
    + hata('“Zarda 5’ten büyük gelmesi” olayının tümleyeni', '5’ten küçük', '5 ya da daha küçük', 'Tümleyen, geriye kalan bütün çıktıları alır; 5 de kalanlardandır.'))


# ================= 6. Eşit olasılıklı olan / olmayan =================
def cark(cx, cy, r, parcalar):
    g, a = [], 0
    for ad, derece, renk in parcalar:
        g.append(dilim(cx, cy, r, a, a + derece, renk))
        m = math.radians(a + derece / 2)
        g.append(yazi(cx + r * .62 * math.sin(m), cy - r * .62 * math.cos(m) + 7, ad, '#fff' if renk == K else KK, 19))
        a += derece
    assert a == 360
    return ''.join(g) + daire(cx, cy, 5, '#222', '#222')


g = [yazi(170, 20, 'Eşit olasılıklı', K, 16), yazi(480, 20, 'Eşit olasılıklı değil', A, 16),
     cark(170, 126, 90, [('K', 120, K), ('L', 120, AA), ('M', 120, '#fff')]),
     cark(480, 126, 90, [('K', 180, K), ('L', 90, AA), ('M', 90, '#fff')]),
     yazi(170, 243, 'O(K) = O(L) = O(M) = 1/3', KK, 15), yazi(480, 243, 'O(K) = 1/2,  O(L) = O(M) = 1/4', KK, 15),
     cz(325, 12, 325, 248, '#a9d6de')]
S6 = svg(650, 252, *g)
assert Q(180, 360) == Q(1, 2) and Q(90, 360) == Q(1, 4)
assert P(ZAR, lambda n: n % 2 == 0) == P(ZAR, lambda n: n <= 3) and P(ZAR, lambda n: n % 3 == 0) != P(ZAR, lambda n: n % 2 == 0)
assert P('AAAABBBB', lambda c: c == 'A') == P('AAAABBBB', lambda c: c == 'B') and P(ZAR, lambda n: n < 3) == P(ZAR, lambda n: n > 4)
B6 = kutu(6, 'Eşit Olasılıklı Olaylar', 'Olasılıkları aynı olan olaylar <u>eşit olasılıklıdır</u>. İki seçenek olması, ikisinin şansı eşit demek değildir.',
    S6 + acik('Çarkta dilimin büyüklüğü, ibrenin orada durma şansını belirler.'),
    ornek(1, 'Zarda “çift sayı” ile “4’ten küçük sayı” olayları eşit olasılıklı mı?', ['2, 4, 6 → 3 çıktı; 1, 2, 3 → 3 çıktı'], 'Evet, ikisi de ' + bk(1, 2)),
    ornek(2, 'Zarda “3’ün katı” ile “tek sayı” olayları eşit olasılıklı mı?', ['3, 6 → 2 çıktı; 1, 3, 5 → 3 çıktı'], 'Hayır'),
    dene('Torbada 4 sarı, 4 mor eş top var. İki rengin olasılığı eşit mi?', 'evet')
    + dene('Zarda “3’ten küçük” ile “4’ten büyük” eşit olasılıklı mı?', 'evet, ikisi 1/3')
    + dene('Sağdaki çarkta L ile M eşit olasılıklı mı?', 'evet')
    + hata('“Zarda 6 gelir ya da gelmez.” 6 gelme olasılığı', k(1, 2), k(1, 6), 'İki olay var ama şansları eşit değil: 6 için 1, gelmemesi için 5 çıktı var.'))


# ================= 7. Ayrık olaylar =================
def sayi(x, y, n, dolgu='#fff'):
    return daire(x, y, 17, dolgu, KK, 1.6) + yazi(x, y + 6, str(n), KK, 16)


AKUME, BKUME = [1, 2, 3], [8, 9, 10]
assert not set(AKUME) & set(BKUME)
g = [dik(6, 6, 638, 220, '#fff', KK, 1.6, 12), yazi(20, 29, 'Örnek uzay: 1’den 10’a numaralı toplar', KK, 14, 'start'),
     f'<ellipse cx="170" cy="130" rx="118" ry="66" fill="{KA}" stroke="{K}" stroke-width="2.4"/>',
     f'<ellipse cx="480" cy="130" rx="118" ry="66" fill="{AA}" stroke="{A}" stroke-width="2.4"/>',
     yazi(170, 56, 'A: 4’ten küçük', K, 15), yazi(480, 56, 'B: 7’den büyük', A, 15)]
g += [sayi(120 + i * 50, 132, n) for i, n in enumerate(AKUME)]
g += [sayi(430 + i * 50, 132, n) for i, n in enumerate(BKUME)]
g += [sayi(325, 72 + i * 41, n) for i, n in enumerate([4, 5, 6, 7])]
g.append(yazi(325, 250, 'İki bölgenin ortak sayısı yok: A ile B ayrık olaylardır.', KK, 15))
S7 = svg(650, 258, *g)
assert not {n for n in ZAR if n < 3} & {n for n in ZAR if n > 3}
assert {n for n in range(1, 11) if n % 2 == 0} & {n for n in range(1, 11) if n % 5 == 0} == {10}
B7 = kutu(7, 'Ayrık Olaylar', 'Aynı örnek uzaydaki iki olayın <u>ortak çıktısı yoksa</u> bu olaylar ayrıktır: ikisi aynı anda gerçekleşemez.',
    S7,
    ornek(1, 'Zarda “3’ten küçük” ile “3’ten büyük” olayları ayrık mı?', ['1, 2 ve 4, 5, 6'], 'Evet, ayrık'),
    ornek(2, '1’den 10’a numaralı toplarda “çift sayı” ile “5’in katı” ayrık mı?', ['10 sayısı ikisinde de var.'], 'Hayır'),
    dene('Zarda “1 gelmesi” ile “6 gelmesi” ayrık mı?', 'evet')
    + dene('Zarda “tek sayı” ile “3’ün katı” ayrık mı?', 'hayır (3)')
    + dene('“ELMA”nın harf kartlarında “sesli harf” ile “M” ayrık mı?', 'evet')
    + hata('Zarda “çift” ile “4’ten büyük” olayları', 'ayrık', 'ayrık değil', '6 hem çifttir hem de 4’ten büyüktür.'))
assert {1, 3, 5} & {3, 6} == {3} and {2, 4, 6} & {5, 6} == {6}

# ================= 8. Ayrık olmayan olaylar; tümleyen =================
CIFT = [n for n in range(1, 13) if n % 2 == 0]
UC = [n for n in range(1, 13) if n % 3 == 0]
ORTAK = sorted(set(CIFT) & set(UC))
assert ORTAK == [6, 12]
g = [dik(6, 6, 638, 208, '#fff', KK, 1.6, 12), yazi(18, 205, '1–12 kartları', KK, 13, 'start'),
     f'<ellipse cx="250" cy="122" rx="150" ry="80" fill="{KA}" fill-opacity=".8" stroke="{K}" stroke-width="2.4"/>',
     f'<ellipse cx="410" cy="122" rx="150" ry="80" fill="{AA}" fill-opacity=".55" stroke="{A}" stroke-width="2.4"/>',
     yazi(190, 36, 'C: çift sayı', K, 15), yazi(470, 36, 'D: 3’ün katı', A, 15),
     yazi(330, 80, 'ortak', KK, 13)]
for (x, y), n in zip([(140, 122), (185, 92), (185, 152), (232, 122)], [n for n in CIFT if n not in ORTAK]):
    g.append(sayi(x, y, n))
g += [sayi(330, 108, 6), sayi(330, 150, 12)]
g += [sayi(455, 106, 3), sayi(455, 150, 9)]
for i, n in enumerate([n for n in range(1, 13) if n not in CIFT + UC]):
    g.append(sayi(600, 46 + i * 45, n))
assert [n for n in CIFT if n not in ORTAK] == [2, 4, 8, 10] and [n for n in range(1, 13) if n not in CIFT + UC] == [1, 5, 7, 11]
g.append(yazi(325, 236, '6 ve 12 iki olayda da var: C ile D ayrık değildir.', KK, 15))
g.append(dik(75, 250, 250, 36, KA, KK, 1.8, 6) + dik(325, 250, 250, 36, '#fff', KK, 1.8, 6))
g.append(yazi(200, 273, 'C: çift sayılar', KK, 14) + yazi(450, 273, 'C olmaması: tek sayılar', KK, 14))
g.append(yazi(325, 306, 'Bir olay ile tümleyeni her zaman ayrıktır.', K, 15))
S8 = svg(650, 314, *g)
assert not {1, 2} & {5, 6} and {1, 2} | {5, 6} != set(ZAR)
B8 = kutu(8, 'Ayrık Olmayan Olaylar', 'En az bir ortak çıktısı olan olaylar <u>ayrık değildir</u>. Ortak çıktı gelirse ikisi birden gerçekleşir.',
    S8,
    ornek(1, 'Zarda “4’ten küçük” ile “asal sayı” olaylarının ortak çıktıları nelerdir?', ['1, 2, 3 ve 2, 3, 5'], '2 ve 3'),
    ornek(2, 'Zarda “5 gelmesi” olayının tümleyeni nedir? İkisi ayrık mı?', ['Tümleyen: 1, 2, 3, 4, 6'], 'Evet, ayrık'),
    dene('1–12 kartlarında “4’ün katı” ile “6’nın katı” ortak çıktısı nedir?', '12')
    + dene('“Tek sayı gelmesi” olayının zardaki tümleyeni nedir?', 'çift sayı gelmesi')
    + dene('Zarda “2’den büyük” ile “5’ten küçük” ayrık mı?', 'hayır (3, 4)')
    + hata('Zarda {1, 2} ile {5, 6} ayrıktır; o hâlde bunlar', 'tümleyendir', 'yalnız ayrıktır', 'Tümleyen olsalardı birlikte bütün çıktıları içerirlerdi; 3 ve 4 dışarıda.'))
assert {n for n in ZAR if n < 4} & set(asal) == {2, 3} and {n for n in range(1, 13) if n % 4 == 0} & {6, 12} == {12}
assert {n for n in ZAR if 2 < n < 5} == {3, 4}

yaz(D, PID, 'Olasılık', 'Teorik Olasılık – Konu Özeti',
    ['Örnek uzay ve olay', 'Olasılık hesabı', '0–1 arası', 'Göreli sıklık', 'Tümleyen olay', 'Eşit olasılık', 'Ayrık olaylar'],
    '', 'OLASILIK', [[B1], [B2], [B3], [B4], [B5], [B6], [B7], [B8]], ders='7. Sınıf Matematik', tema='lgs')
