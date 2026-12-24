"""8. Sınıf (LGS) Basit Olayların Olma Olasılığı konu özeti (8 kutu, 8 sayfa). Kullanım: python3 uret.py  ->  konu-ozeti.html"""
import os, sys
from fractions import Fraction as Q
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.dont_write_bytecode = True
from ayt_ozet import *

PID = 'lgs-olasilik-konu-ozeti'
k = kesir
# tema renkleri: ana = turkuaz, ikinci vurgu = amber
K, KK, KA, A, AA, KOYU, SOLUK = '#007A91', '#00525F', '#c9ecf1', '#a86400', '#ffe6a8', '#222', '#5f7378'


def bk(a, b):
    return bk_(kesir(a, b))


def bk_(x):
    return f'<span class="bk">{x}</span>'


def s(x):
    return f'<span>{x}</span>'


def p(a, b):
    return f'{a}<sup>{b}</sup>'


def ff(*x):
    return formul(*[s(i) for i in x])


def kosul(m):
    return f'<div class="kural" style="font-size:13px">{m}</div>'


def ffk(kos, *f):
    """formüller ve koşul tek satırda (dikey yer az olan kutular)."""
    return ff(*f)[:-6] + f'<div class="kural" style="font-size:12.5px;align-self:center">{kos}</div></div>'


SAYAC = [0]


def hata(durum, yanlis, dogru, neden):
    """'Sık hata' şeridi + tek cümlelik neden."""
    SAYAC[0] = 0
    return (f'<div class="hata"><b class="et">Sık hata</b><div class="d">{durum}<br><span style="font-size:12px;color:#6b4a00">{neden}</span></div>'
            f'<div class="s">{YOK} {yanlis}</div><div class="s">{VAR} {dogru}</div>'
            '</div>')


def dene(soru, cevap):
    """Öğrencinin çözeceği soru; cevap ters yazılır."""
    SAYAC[0] += 1
    return (f'<div style="display:flex;align-items:center;gap:10px;padding:3px 12px;border-top:1px solid var(--kenar);font-size:13.5px">'
            f'<b style="color:{K}">Sen dene {SAYAC[0]}</b><span style="flex:1">{soru}</span>'
            f'<span style="display:inline-block;transform:rotate(180deg);font-size:11px;color:{SOLUK}">Cevap: {cevap}</span></div>'
            + f'<div style="flex:1;min-height:56px;display:flex;flex-direction:column;margin:0 12px 10px;border:1px dashed #9fc9d1;border-radius:10px;'
              f'background:#fff radial-gradient(#b4d3d9 1px,transparent 1.2px) 0 0/18px 18px"><span style="align-self:flex-start;background:#fff;padding:2px 8px;border-radius:10px;font-size:12px;color:{SOLUK}">İşlem alanın</span></div>')


def acilim(m):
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


def daire(x, y, r, dolgu, renk=KK, kal=1.6):
    return f'<circle cx="{x:g}" cy="{y:g}" r="{r}" fill="{dolgu}" stroke="{renk}" stroke-width="{kal}"/>'


def ayrac(x1, x2, y, renk, boy=8):
    return f'<path d="M{x1:g} {y:g}v{boy}H{x2:g}v{-boy}" fill="none" stroke="{renk}" stroke-width="1.6"/>'


def uc(x, y, yon, renk):
    """ok ucu; yon: 'sag', 'sol', 'asagi'."""
    d = {'sag': 'l-9 -5v10z', 'sol': 'l9 -5v10z', 'asagi': 'l-5 -9h10z'}[yon]
    return f'<path d="M{x:g} {y:g}{d}" fill="{renk}"/>'


import math

SARI, BEYAZ = '#f2b544', '#ffffff'
RENK = {'M': (K, '#fff'), 'S': (SARI, KOYU), 'B': (BEYAZ, KK), 'T': (KOYU, '#fff')}


def top(x, y, r, kod, harf=True):
    d, y_ = RENK[kod]
    return daire(x, y, r, d, KK, 1.6) + (yazi(x, y + r * .36, kod, y_, r * 1.0) if harf else '')


def torba(x, y, w, h, toplar, sut, r, harf=True):
    """ağzı açık kavanoz; toplar alttan yukarı dizilir."""
    g = [f'<path d="M{x} {y}v{h-14}q0 14 14 14h{w-28}q14 0 14 -14v{-(h-14)}" fill="#f4fcfd" stroke="{KK}" stroke-width="2.2"/>']
    ara = (w - 2 * r * sut) / (sut + 1)
    for i, c in enumerate(toplar):
        sat, s_ = divmod(i, sut)
        g.append(top(x + ara + r + s_ * (2 * r + ara), y + h - 6 - r - sat * (2 * r + 3), r, c, harf))
    return ''.join(g)


def zar(x, y, a, n, secili=False):
    yer = {1: [(2, 2)], 2: [(1, 1), (3, 3)], 3: [(1, 1), (2, 2), (3, 3)], 4: [(1, 1), (1, 3), (3, 1), (3, 3)],
           5: [(1, 1), (1, 3), (2, 2), (3, 1), (3, 3)], 6: [(1, 1), (1, 2), (1, 3), (3, 1), (3, 2), (3, 3)]}[n]
    assert len(yer) == n
    g = dik(x, y, a, a, AA if secili else '#fff', A if secili else KK, 2.2, 10)
    return g + ''.join(daire(x + a * i / 4, y + a * j / 4, 5, KK, KK, 0) for i, j in yer)


def dilim(cx, cy, r, a1, a2, dolgu):
    """açılar derece, saat 12'den saat yönünde."""
    n = lambda a: (cx + r * math.sin(math.radians(a)), cy - r * math.cos(math.radians(a)))
    (x1, y1), (x2, y2) = n(a1), n(a2)
    return (f'<path d="M{cx} {cy}L{x1:.1f} {y1:.1f}A{r} {r} 0 {int(a2-a1 > 180)} 1 {x2:.1f} {y2:.1f}Z" fill="{dolgu}" '
            f'stroke="{KK}" stroke-width="1.6"/>')


def ibre(cx, cy, r, a):
    x, y = cx + r * .62 * math.sin(math.radians(a)), cy - r * .62 * math.cos(math.radians(a))
    return cz(cx, cy, x, y, KOYU, 3) + daire(x, y, 4, KOYU, KOYU) + daire(cx, cy, 5, '#fff', KOYU, 2)


# ================= 1. Olası durumlar: zarın altı yüzü =================
g = [yazi(10, 20, 'Deney: zarı bir kez atmak', KK, 16, 'start'), yazi(640, 20, '6 olası durum', K, 16, 'end')]
for i in range(6):
    g.append(zar(19 + i * 106, 34, 82, i + 1, (i + 1) % 2 == 0))
    g.append(yazi(60 + i * 106, 140, str(i + 1), KK, 17))
for i in (1, 3, 5):
    g.append(ayrac(34 + i * 106, 86 + i * 106, 148, A, 8))
g.append(yazi(325, 184, 'Olay: “çift sayı gelmesi” → 2, 4, 6 (3 olası durum)', A, 16))
S1 = svg(650, 194, *g)

assert [n for n in range(1, 7) if n % 2 == 0] == [2, 4, 6]
assert [n for n in range(1, 7) if n % 3 == 0] == [3, 6] and [n for n in range(1, 7) if n > 4] == [5, 6]
assert len([n for n in range(1, 21) if n % 5 == 0]) == 4 and len([n for n in range(1, 7) if n % 2]) == 3
B1 = kutu(1, 'Olası Durumlar', 'Bir deneyde çıkabilecek her sonuç bir olası durumdur (çıktı). Bir olay, istediğimiz çıktılardan oluşur.',
    S1,
    ornek(1, '1’den 9’a kadar numaralı 9 karttan biri çekiliyor. Kaç olası durum vardır?', ['1, 2, 3, 4, 5, 6, 7, 8, 9'], '9'),
    ornek(2, 'Zar atılıyor. “3’ün katı gelmesi” olayında kaç olası durum vardır?', ['3’ün katları: 3, 6'], '2'),
    dene('Madenî para bir kez atılıyor. Olası durumlar nelerdir?', 'yazı, tura')
    + dene('Zar atılıyor. “4’ten büyük sayı gelmesi” olayının çıktıları nelerdir?', '5, 6')
    + dene('1–20 numaralı toplardan biri çekiliyor. “5’in katı gelmesi” olayında kaç durum vardır?', '4')
    + hata('Zarda “tek sayı gelmesi” olayında kaç olası durum vardır?', '6', '3', '6, bütün durumların sayısıdır; olayda yalnız 1, 3, 5 vardır.'))


# ================= 2. Daha fazla / eşit / daha az: kavanoz ve sayım çubukları =================
ic = ['M', 'M', 'M', 'M', 'S', 'S', 'S', 'M', 'M', 'B', 'B', 'B']
assert ic.count('M') == 6 and ic.count('S') == ic.count('B') == 3
g = [torba(30, 14, 190, 176, ic, 4, 20)]
for i, (ad, kod, n) in enumerate((('mavi (M)', 'M', 6), ('sarı (S)', 'S', 3), ('beyaz (B)', 'B', 3))):
    y = 30 + i * 52
    g.append(yazi(345, y + 20, ad, KK, 15, 'end'))
    for j in range(n):
        g.append(dik(358 + j * 34, y, 32, 28, RENK[kod][0], KK, 1.4, 4))
    g.append(yazi(368 + n * 34, y + 20, f'{n} top', KK, 15, 'start'))
g.append(yazi(345, 214, 'mavi daha olası  •  sarı ile beyaz eşit olasılıklı', A, 15))
S2 = svg(650, 222, *g)

B2 = kutu(2, 'Hangisi Daha Olası?', 'Eş toplardan biri rastgele çekilirken sayısı çok olan rengin gelme olasılığı daha fazla, sayıları eşit olan renklerin olasılığı eşittir.',
    S2,
    ornek(1, 'Kutuda 7 yeşil, 4 pembe eş silgi var. Rastgele alınan bir silginin hangi renk olması daha olasıdır?', ['7 &gt; 4'], 'yeşil'),
    ornek(2, 'Zar atılıyor. “3’ten küçük” ile “3’ten büyük” gelmesi olaylarından hangisi daha olasıdır?',
          ['1, 2 → 2 durum', '4, 5, 6 → 3 durum'], '3’ten büyük'),
    dene('1–10 numaralı kartlardan biri çekiliyor. Tek sayı mı, çift sayı mı daha olası?', 'eşit olasılıklı (5’er)')
    + dene('Torbada 5 mor, 8 turuncu eş bilye var. Hangi rengin olasılığı daha azdır?', 'mor')
    + dene('Zarda “6 gelmesi” mi, “tek sayı gelmesi” mi daha olasıdır?', 'tek sayı gelmesi')
    + hata('Torbada 3 kırmızı, 5 lacivert eş top var. İki renk olduğuna göre olasılıklar eşit mi?', 'Eşit', 'Lacivert daha olası', 'Renk sayısına değil, her renkten kaç top olduğuna bak.'))


# ================= 3. Eş olasılıklı çıktılar: eş dilimli çarklar =================
g = []
for i, n in enumerate((4, 6, 8)):
    cx, cy, r = 110 + i * 215, 88, 78
    for j in range(n):
        g.append(dilim(cx, cy, r, j * 360 / n, (j + 1) * 360 / n, KA if j == 0 else '#fff'))
    g.append(ibre(cx, cy, r, 360 * (n - 1.5) / n))
    g.append(yazi(cx, 192, f'{n} eş dilim', KK, 15))
    g.append(yazi(cx, 215, f'boyalı dilim: 1/{n}', K, 16))
S3 = svg(650, 224, *g)

assert Q(1, 4) * 4 == Q(1, 6) * 6 == Q(1, 8) * 8 == 1
B3 = kutu(3, 'Eş Olasılıklı Durumlar', 'Her çıktının gerçekleşme şansı aynıysa çıktılar eş olasılıklıdır. n eş olasılıklı çıktının her birinin olasılığı 1/n’dir.',
    S3 + ffk('n: çıktı sayısı', f'Bir çıktının olasılığı = {k(1, "n")}', f'n tane {k(1, "n")} toplamı = 1'),
    ornek(1, 'Zar atıldığında 5 gelme olasılığı kaçtır?', ['6 eş olasılıklı durum'], bk(1, 6)),
    ornek(2, '1–25 numaralı eş kartlardan biri çekiliyor. 13 numaralı kartın gelme olasılığı kaçtır?', ['25 eş olasılıklı durum'], bk(1, 25)),
    dene('Madenî para atılıyor. Tura gelme olasılığı kaçtır?', '1/2')
    + dene('10 eş dilimli çarkta 1–10 yazılıdır. 7 gelme olasılığı kaçtır?', '1/10')
    + dene('Her çıktısının olasılığı 1/12 olan deneyde kaç eş olasılıklı çıktı vardır?', '12')
    + hata('Çarkın yarısı K, çeyreği L, çeyreği M bölgesidir. K gelme olasılığı kaçtır?', '1/3', '1/2', 'Bölmeler eş değil; 3 bölme var diye her biri 1/3 olmaz.'))


# ================= 4. Basit olayın olasılığı: kart dizisi =================
g = []
for i in range(12):
    n = i + 1
    x, y, s_ = 17 + (i % 6) * 106, 8 + (i // 6) * 70, n % 3 == 0
    g.append(dik(x, y, 86, 58, AA if s_ else '#fff', A if s_ else KK, 2.4 if s_ else 1.6, 9) + yazi(x + 43, y + 38, str(n), KK, 23))
g.append(yazi(325, 170, '“3’ün katı”: 4 istenen durum, 12 olası durum', A, 16))
S4 = svg(650, 180, *g)

assert [n for n in range(1, 13) if n % 3 == 0] == [3, 6, 9, 12] and Q(4, 12) == Q(1, 3)
assert len([n for n in range(1, 31) if n % 7 == 0]) == 4 and Q(4, 30) == Q(2, 15)
assert Q(len([n for n in range(1, 7) if n in (2, 3, 5)]), 6) == Q(1, 2)
assert Q(4, 4 + 4) == Q(1, 2) and Q(len([n for n in range(1, 16) if n > 10]), 15) == Q(1, 3)
B4 = kutu(4, 'Basit Olayın Olasılığı', 'Durumlar eş olasılıklıysa istenen durumları say, tüm durumların sayısına böl.',
    S4 + ff(f'Olasılık = {k("istenen durum sayısı", "tüm olası durum sayısı")}', f'{k(4, 12)} = {k(1, 3)}'),
    ornek(1, '5 kırmızı, 7 mavi eş bilyeden biri çekiliyor. Mavi gelme olasılığı kaçtır?', ['Tüm durum: 5 + 7 = 12'], bk(7, 12)),
    ornek(2, '1–30 numaralı eş kartlardan biri çekiliyor. 7’nin katı gelme olasılığı kaçtır?', ['7, 14, 21, 28', f'{k(4, 30)} sadeleşir'], bk(2, 15)),
    dene('Zarda asal sayı gelme olasılığı kaçtır?', '1/2')
    + dene('Kutuda 4 muzlu, 4 çilekli eş sakız var. Rastgele alınanın çilekli olma olasılığı kaçtır?', '1/2')
    + dene('1–15 numaralı kartlardan 10’dan büyük sayı gelme olasılığı kaçtır?', '1/3')
    + hata('3 kırmızı, 5 beyaz toptan kırmızı çekme olasılığı', '3/5', '3/8', 'Payda öteki renk değil, bütün topların sayısıdır: 3 + 5 = 8.'))


# ================= 5. 0 ile 1 arası: olasılık doğrusu =================
g = []
X = lambda i: 65 + i * 130
for i in range(5):
    g.append(torba(X(i) - 40, 8, 80, 82, ['T'] * i + ['B'] * (4 - i), 2, 15, False))
    g.append(cz(X(i), 94, X(i), 124, K, 1.4, True))
g.append(cz(X(0), 130, X(4), 130, KK, 5))
for i, m in enumerate(('0', '1/4', '1/2', '3/4', '1')):
    g.append(daire(X(i), 130, 8, K if i in (0, 4) else '#fff', KK, 2.4) + yazi(X(i), 160, m, KK, 18))
g.append(yazi(X(0), 184, 'imkânsız', A, 15) + yazi(X(4), 184, 'kesin', A, 15))
g.append(yazi(X(2), 184, 'siyah top çekme olasılığı', SOLUK, 14))
S5 = svg(650, 192, *g)

assert not [n for n in range(1, 7) if n == 7] and len([n for n in range(1, 7) if n < 7]) == 6 and Q(7, 6) > 1
assert not [n for n in (2, 4, 6, 8) if n % 2]
B5 = kutu(5, 'Kesin ve İmkânsız Olay', 'Olasılık 0 ile 1 arasında bir sayıdır. İmkânsız olayın olasılığı 0, kesin olayın olasılığı 1’dir.',
    S5 + ff('0 ≤ olasılık ≤ 1'),
    ornek(1, 'Zar atıldığında 7 gelme olasılığı kaçtır?', ['Zarda 7 yok: imkânsız olay'], '0'),
    ornek(2, 'Zar atıldığında 7’den küçük sayı gelme olasılığı kaçtır?', ['6 durumun 6’sı: kesin olay'], '1'),
    dene('Torbada yalnız sarı toplar var. Sarı top çekme olasılığı kaçtır?', '1')
    + dene('2, 4, 6, 8 kartlarından tek sayı çekme olasılığı kaçtır?', '0')
    + dene('3/5, 0,9 ve 7/6 sayılarından hangisi bir olasılık olamaz?', '7/6')
    + hata('Olasılığı 1/100 olan olay için ne söylenir?', 'İmkânsızdır', 'Az olasıdır', 'Yalnız olasılığı 0 olan olay imkânsızdır.'))


# ================= 6. Olma + olmama = 1: bütün şeridi =================
g = []
for i in range(10):
    g.append(dik(25 + i * 60, 46, 60, 56, SARI if i < 3 else KA, KK, 1.6))
    g.append(yazi(55 + i * 60, 81, 'S' if i < 3 else 'M', KOYU if i < 3 else KK, 18))
g.append(f'<path d="M27 40v-8H203v8M207 40v-8H623v8" fill="none" stroke="{KK}" stroke-width="1.8"/>')
g.append(yazi(115, 22, 'sarı: 3/10', A, 17) + yazi(415, 22, 'sarı değil: 7/10', K, 17))
g.append(ayrac(27, 623, 108, KK, 9) + yazi(325, 142, 'bütün: 3/10 + 7/10 = 1', KK, 17))
S6 = svg(650, 152, *g)

assert Q(3, 10) + Q(7, 10) == 1 and 1 - Q(2, 9) == Q(7, 9) and Q(15 - 4, 15) == Q(11, 15)
assert 1 - Q(1, 6) == Q(5, 6) and 1 - Q('0.35') == Q('0.65') and Q(len([n for n in range(1, 21) if n % 6]), 20) == Q(17, 20)
B6 = kutu(6, 'Olma ve Olmama Olasılığı', 'Bir olay ya gerçekleşir ya gerçekleşmez. İki olasılığın toplamı 1’dir.',
    S6 + ff('olmama olasılığı = 1 − olma olasılığı'),
    ornek(1, 'Bir oyunu kazanma olasılığı 2/9’dur. Kazanmama olasılığı kaçtır?', [f'1 − {k(2, 9)}'], bk(7, 9)),
    ornek(2, '15 eş toptan 4’ü kırmızıdır. Çekilen topun kırmızı olmama olasılığı kaçtır?', ['15 − 4 = 11 top kırmızı değil'], bk(11, 15)),
    dene('Zarda 2 gelmeme olasılığı kaçtır?', '5/6')
    + dene('Yağmur yağma olasılığı 0,35 ise yağmama olasılığı kaçtır?', '0,65')
    + dene('1–20 numaralı kartlardan 6’nın katı gelmeme olasılığı kaçtır?', '17/20')
    + hata('Olma olasılığı 1/4 ise olmama olasılığı', '4', '3/4', 'Kesir ters çevrilmez; 1’den çıkarılır.'))


# ================= 7. Eş bölmeler: kareli hedef ve çark =================
boyali = {(0, 0), (1, 0), (2, 0), (0, 1), (1, 1), (4, 2), (5, 2), (4, 3), (5, 3)}
g = []
for i in range(6):
    for j in range(4):
        g.append(dik(40 + i * 42, 10 + j * 42, 42, 42, K if (i, j) in boyali else '#fff', KK, 1.4))
assert len(boyali) == 9 and Q(9, 24) == Q(3, 8)
g.append(yazi(166, 200, '24 eş karenin 9’u boyalı', KK, 15) + yazi(166, 223, '9/24 = 3/8', K, 17))
ads = 'KKKLLLLM'
for j, h in enumerate(ads):
    g.append(dilim(480, 94, 84, j * 45, (j + 1) * 45, {'K': KA, 'L': '#fff', 'M': AA}[h]))
    a = math.radians(j * 45 + 22.5)
    g.append(yazi(480 + 58 * math.sin(a), 100 - 58 * math.cos(a), h, KK, 17))
assert Q(ads.count('K'), 8) == Q(3, 8) and Q(ads.count('L'), 8) == Q(1, 2)
g.append(yazi(480, 200, '8 eş dilim: K 3, L 4, M 1 tane', KK, 15) + yazi(480, 223, 'K: 3/8   L: 1/2   M: 1/8', K, 17))
S7 = svg(650, 232, *g)

assert Q(4, 10) == Q(2, 5) and Q(25 - 10, 25) == Q(3, 5) and Q(2, 8) == Q(9, 36) == Q(1, 4) and 1 - Q(5, 6) == Q(1, 6)
B7 = kutu(7, 'Eş Bölmelerle Olasılık', 'Seçim ya da ibre rastgele ve bölmeler eşse, bölmeleri saymak yeter.',
    S7 + ff(f'Olasılık = {k("istenen eş bölme sayısı", "tüm eş bölme sayısı")}'),
    ornek(1, '10 eş dilimli çarkın 4 dilimi yeşildir. İbrenin yeşilde durma olasılığı kaçtır?', [f'{k(4, 10)} sadeleşir'], bk(2, 5)),
    ornek(2, '25 eş kareden 10’u boyalıdır. Seçilen karenin boyasız olma olasılığı kaçtır?', ['25 − 10 = 15 boyasız'], bk(3, 5)),
    dene('8 eş dilimli çarkın 2 dilimi mor. Mor gelme olasılığı kaçtır?', '1/4')
    + dene('36 eş kareden 9’u boyalı. Boyalı kare seçme olasılığı kaçtır?', '1/4')
    + dene('6 eş dilimin 5’i mavi. İbrenin mavide durmama olasılığı kaçtır?', '1/6')
    + hata('8 eş dilim: 5 kırmızı, 2 sarı, 1 yeşil. Kırmızı gelme olasılığı', '1/3', '5/8', 'Renk sayısı değil, dilim sayısı sayılır.'))


# ================= 8. Olasılıktan sayıya: önce / sonra =================
o1 = ['T'] * 2 + ['B'] * 6
o2 = ['T'] * 2 + ['B'] * 6 + ['T'] * 4
assert Q(o1.count('T'), len(o1)) == Q(1, 4) and Q(o2.count('T'), len(o2)) == Q(1, 2)
g = [torba(70, 14, 170, 134, o1, 4, 16, False), torba(410, 14, 170, 134, o2, 4, 16, False)]
g.append(f'<path d="M268 84H368" fill="none" stroke="{A}" stroke-width="3"/>' + uc(382, 84, 'sag', A) + yazi(325, 70, '+4 siyah top', A, 15))
g.append(yazi(155, 172, '8 toptan 2’si siyah', KK, 15) + yazi(155, 195, 'siyah: 2/8 = 1/4', K, 16))
g.append(yazi(495, 172, '12 toptan 6’sı siyah', KK, 15) + yazi(495, 195, 'siyah: 6/12 = 1/2', K, 16))
S8 = svg(650, 204, *g)

assert Q(2, 5) * 20 == 8 and Q(3 + 2, 8 + 2) == Q(1, 2) and Q(1, 3) * 18 == 6 and Q(4, 20) == Q(1, 5) and Q(2, 8 - 2) == Q(1, 3) and Q(3 + 1, 8 + 1) == Q(4, 9)
B8 = kutu(8, 'Olasılıktan Sayı Bulma', 'Olasılık, tüm durumların ne kadarının istendiğini söyler. Top eklenir ya da alınırsa toplam da değişir.',
    S8 + ff('istenen durum sayısı = tüm durum sayısı · olasılık'),
    ornek(1, '20 eş toptan birini çekince mavi gelme olasılığı 2/5’tir. Kaç mavi top vardır?', [f'20 · {k(2, 5)}'], '8'),
    ornek(2, '3 kırmızı, 5 beyaz top var. Kaç kırmızı top eklenirse kırmızı çekme olasılığı 1/2 olur?', ['Kırmızı sayısı 5 olmalı', '5 − 3'], '2'),
    dene('18 eş kalemden siyah çekme olasılığı 1/3’tür. Kaç siyah kalem vardır?', '6')
    + dene('4 sarı topun bulunduğu torbada sarı çekme olasılığı 1/5’tir. Toplam kaç top vardır?', '20')
    + dene('2 yeşil, 6 mor toptan 2 mor top alınıyor. Yeşil çekme olasılığı kaç olur?', '1/3')
    + hata('3 kırmızı, 5 mavi topa 1 kırmızı top ekleniyor. Kırmızı çekme olasılığı', '4/8', '4/9', 'Eklenen top toplam sayıyı da artırır.'))

yaz(D, PID, 'Olasılık', 'Olasılık – Konu Özeti',
    ['Olası durumlar', 'Daha olası olay', 'Eş olasılık', 'Basit olay', 'Kesin ve imkânsız', 'Olmama olasılığı',
     'Eş bölmeler', 'Sayı bulma'],
    '', 'BASİT OLAYLARIN OLMA OLASILIĞI', [[B1], [B2], [B3], [B4], [B5], [B6], [B7], [B8]], sinav='LGS', ders='8. Sınıf Matematik', tema='lgs')
