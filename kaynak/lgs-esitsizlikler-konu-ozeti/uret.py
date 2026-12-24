"""8. Sınıf (LGS) Eşitsizlikler konu özeti (8 kutu, 8 sayfa). Kullanım: python3 uret.py  ->  konu-ozeti.html"""
import os, sys
from fractions import Fraction as Q
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.dont_write_bytecode = True
from ayt_ozet import *

PID = 'lgs-esitsizlikler-konu-ozeti'
k = kesir
# tema renkleri: ana = turkuaz, ikinci vurgu = amber
K, KK, KA, A, AA, KOYU, SOLUK = '#007A91', '#00525F', '#c9ecf1', '#a86400', '#ffe6a8', '#222', '#5f7378'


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



def ff(*x):
    return formul(*[f'<span>{i}</span>' for i in x])


def kosul(m):
    return f'<div class="kural" style="font-size:13px">{m}</div>'


# ---------- bağımsız denetim: eşitsizlik ile bulunan çözüm aynı sayıları sağlamalı ----------
NOKTA = [Q(i, 4) for i in range(-400, 401)]


def ayni(f, g):
    assert [f(x) for x in NOKTA] == [g(x) for x in NOKTA]
    assert any(f(x) for x in NOKTA) and not all(f(x) for x in NOKTA)


def sdogru(x0, x1, y, a, birim, nokta, dahil, sag, renk=K, boy=13):
    """sayı doğrusu: a..b tam sayıları; nokta'da daire, sag yönünde kalın ışın."""
    b = a + int((x1 - x0) / birim)
    X = lambda v: x0 + (v - a) * birim
    g = [cz(x0 - 14, y, x1 + 12, y, KOYU, 1.5), uc(x1 + 20, y, 'sag', KOYU)]
    for v in range(a, b + 1):
        g.append(cz(X(v), y - 5, X(v), y + 5, KOYU, 1.2) + yazi(X(v), y + 22, str(v).replace('-', '−'), KOYU, boy))
    son = x1 + 8 if sag else x0 - 10
    g.append(cz(X(nokta), y, son, y, renk, 6) + uc(son + (9 if sag else -9), y, 'sag' if sag else 'sol', renk))
    g.append(daire(X(nokta), y, 7, renk if dahil else '#fff', renk, 3))
    return ''.join(g)


# ================= 1. Sözden sembole: hangi sayılar uyar? =================
def secim(y, soz, sembol, f):
    g = [dik(6, y, 640, 34, '#fff', '#a9d6de', 1.2, 8), yazi(18, y + 23, soz, KK, 15, 'start'),
         yazi(218, y + 24, sembol, A, 19)]
    for i, v in enumerate(range(5, 10)):
        x = 300 + i * 68
        ok = f(v)
        g.append(daire(x, y + 17, 13, KA if ok else '#fff', K if ok else '#b8c4c6', 2 if ok else 1.2))
        g.append(yazi(x, y + 22, str(v), KK if ok else '#98a8ab', 14))
    return ''.join(g)


S1 = svg(652, 172, secim(4, 'x, en az 7', 'x ≥ 7', lambda v: v >= 7), secim(46, 'x, en çok 7', 'x ≤ 7', lambda v: v <= 7),
         secim(88, 'x, 7’den fazla', 'x &gt; 7', lambda v: v > 7), secim(130, 'x, 7’den az', 'x &lt; 7', lambda v: v < 7))
B1 = kutu(1, 'Sözden Sembole', '&lt;, &gt;, ≤, ≥ işaretlerinden biriyle yapılan karşılaştırmaya eşitsizlik denir.',
    S1 + kosul('Boyalı sayılar uyar. “En az” ve “en çok” sınırın kendisini de alır.'),
    ornek(1, 'Bir oyuna katılmak için yaş (y) en az 12 olmalıdır.', ['12 yaşındaki de katılır.'], 'y ≥ 12'),
    ornek(2, 'Bir sayının (x) 4 eksiği 10’dan küçüktür.', ['4 eksiği: x − 4'], 'x − 4 &lt; 10'),
    dene('Sınıftaki öğrenci sayısı (n) en çok 30’dur.', 'n ≤ 30') + dene('Bir sayının (x) 2 katı 15’ten büyüktür.', '2x &gt; 15')
    + dene('Çantanın kütlesi (m kg) 5 kg’dan azdır.', 'm &lt; 5')
    + hata('“x en az 3” nasıl yazılır?', 'x &gt; 3', 'x ≥ 3', '“En az 3” derken 3’ün kendisi de olabilir.'))

# ================= 2. Durumdan eşitsizlik: çubuk modeli =================
g = [yazi(20, 22, '3 defter (tanesi x TL) ve 5 TL’lik bir kalem', KK, 15, 'start')]
for i in range(3):
    g.append(dik(20 + i * 150, 34, 150, 44, KA, KK, 1.8) + yazi(95 + i * 150, 63, 'x', KK, 20))
g.append(dik(470, 34, 60, 44, AA, KK, 1.8) + yazi(500, 63, '5', KK, 18))
g.append(ayrac(20, 530, 82, K, 8) + yazi(275, 112, 'ödenen: 3x + 5', K, 16))
g.append(dik(20, 126, 600, 36, '#fff', A, 2) + yazi(320, 150, 'eldeki para: 50 TL', A, 16))
g.append(cz(530, 34, 530, 126, A, 1.4, True) + yazi(575, 63, 'artabilir', SOLUK, 12))
S2 = svg(650, 170, *g)
B2 = kutu(2, 'Günlük Durumdan Eşitsizlik', 'Bilinmeyene harf ver, işlemleri sırayla yaz, sınırı doğru sembolle bağla.',
    S2 + ff('Para yetiyorsa: 3x + 5 ≤ 50'),
    ornek(1, 'Bir sayının 4 katının 7 fazlası 35’ten büyüktür.', ['4 katı: 4x, 7 fazlası: 4x + 7'], '4x + 7 &gt; 35'),
    ornek(2, '100 TL ile tanesi x TL olan 6 simit alınınca 10 TL’den fazla artıyor.', ['Artan para: 100 − 6x'], '100 − 6x &gt; 10'),
    dene('Bir sayının yarısının 3 eksiği en çok 8’dir.', 'x/2 − 3 ≤ 8')
    + dene('Tanesi x TL olan 5 bilet ile 12 TL’lik bir su için en çok 80 TL ödeniyor.', '5x + 12 ≤ 80')
    + dene('60 yapraktan her gün x yaprak kullanılınca 4 gün sonra 20’den az kalıyor.', '60 − 4x &lt; 20')
    + hata('Bir sayının 5 fazlasının 2 katı 16’dan azdır.', '2x + 5 &lt; 16', '2(x + 5) &lt; 16', 'Önce 5 fazlası alınır, sonra bu toplamın tamamı 2 ile çarpılır.'))


# ================= 3. Sayı doğrusu =================
def satir(y, ad, dahil, sag):
    return yazi(10, y + 6, ad, KK, 19, 'start') + sdogru(150, 450, y, -2, 50, 1, dahil, sag) + yazi(490, y + 5, ('dolu: 1 dahil' if dahil else 'boş: 1 dahil değil'), A if dahil else SOLUK, 13, 'start')


S3 = svg(650, 232, satir(22, 'x &gt; 1', False, True), satir(80, 'x ≥ 1', True, True),
         satir(138, 'x &lt; 1', False, False), satir(196, 'x ≤ 1', True, False))
B3 = kutu(3, 'Sayı Doğrusunda Gösterme', '≤ ve ≥ için dolu daire, &lt; ve &gt; için boş daire çiz; uyan sayıların yönünü boya.',
    S3,
    ornek(1, 'x &gt; −2 nasıl gösterilir?', ['−2’de boş daire'], 'sağa doğru boyanır'),
    ornek(2, '−3’te dolu daire var, sola doğru boyalı. Eşitsizlik?', ['−3 dahil, küçükler'], 'x ≤ −3'),
    dene('x ≤ 5 için daire dolu mu, yön neresi?', 'dolu, sola') + dene('4’te boş daire, sola boyalı: eşitsizlik?', 'x &lt; 4')
    + dene('x ≥ −1 eşitsizliğini sağlayan en küçük tam sayı?', '−1')
    + hata('x ≥ 2 gösterilirken 2 noktasına', 'boş daire', 'dolu daire', '≥ işaretinde eşitlik de vardır; 2 çözüme dahildir.'))


# ================= 4. Toplama, çıkarma: terazi =================
def terazi(cx, sol, sag, baslik):
    """sol kefe ağır (aşağıda). sol/sag: (torba sayısı, küp sayısı)."""
    g = [yazi(cx, 16, baslik, KK, 18)]
    ly, ry = 112, 82
    g.append(cz(cx - 105, ly - 0, cx + 105, ry, KK, 4))
    g.append(f'<path d="M{cx} 97l-20 58h40z" fill="{KA}" stroke="{KK}" stroke-width="2"/>')
    for (px, py, (t, k)) in ((cx - 105, ly, sol), (cx + 105, ry, sag)):
        g.append(cz(px - 62, py, px + 62, py, KOYU, 4))
        bas = px - (t * 34 + min(k, 4) * 19) / 2
        for i in range(t):
            g.append(dik(bas, py - 32, 30, 30, K, KK, 1.5, 6) + yazi(bas + 15, py - 11, 'x', '#fff', 17))
            bas += 34
        for i in range(k):
            g.append(dik(bas + (i % 4) * 19, py - 19 - (i // 4) * 19, 17, 17, AA, A, 1.3, 2))
    return ''.join(g)


ayni(lambda x: x + 3 > 8, lambda x: x > 5)
S4 = svg(650, 182, terazi(165, (1, 3), (0, 8), 'x + 3 &gt; 8'), terazi(485, (1, 0), (0, 5), 'x &gt; 5'),
         yazi(325, 150, '→', K, 30), yazi(325, 176, 'iki kefeden de 3 küp al: ağır taraf değişmez', A, 14))
for f, c in ((lambda x: x - 7 <= 2, lambda x: x <= 9), (lambda x: x + 9 < 4, lambda x: x < -5), (lambda x: x + 6 > 10, lambda x: x > 4),
             (lambda x: x - 5 < -8, lambda x: x < -3), (lambda x: 12 + x >= 7, lambda x: x >= -5), (lambda x: x - 4 > 1, lambda x: x > 5)):
    ayni(f, c)
B4 = kutu(4, 'Toplama ve Çıkarma ile Çözme', 'İki tarafa aynı sayıyı eklersen ya da ikisinden aynı sayıyı çıkarırsan yön değişmez.',
    S4 + ff('a &lt; b ise a + c &lt; b + c ve a − c &lt; b − c'),
    ornek(1, 'x − 7 ≤ 2 eşitsizliğini çöz.', ['İki tarafa 7 ekle.'], 'x ≤ 9'),
    ornek(2, 'x + 9 &lt; 4 eşitsizliğini çöz.', ['İki taraftan 9 çıkar.'], 'x &lt; −5'),
    dene('x + 6 &gt; 10', 'x &gt; 4') + dene('x − 5 &lt; −8', 'x &lt; −3') + dene('12 + x ≥ 7', 'x ≥ −5')
    + hata('x − 4 &gt; 1 eşitsizliğinin çözümü', 'x &gt; −3', 'x &gt; 5', '−4’ü yok etmek için iki tarafa 4 eklenir.'))

# ================= 5. Pozitif sayıyla çarpma, bölme: eş gruplar =================
g = [yazi(325, 18, '3x &lt; 12 : üç eş torba, 12 küpten hafif', KK, 16)]
for i in range(3):
    x = 70 + i * 185
    g.append(dik(x, 32, 140, 126, '#fff', '#a9d6de', 1.4, 12))
    g.append(dik(x + 46, 42, 48, 46, K, KK, 1.6, 12) + yazi(x + 70, 72, 'x', '#fff', 22))
    g.append(yazi(x + 70, 108, '&lt;', A, 22))
    for j in range(4):
        g.append(dik(x + 20 + j * 26, 122, 22, 22, AA, A, 1.4, 3))
g.append(yazi(325, 186, 'her torba 4 küpten hafif: x &lt; 4', K, 17))
S5 = svg(650, 194, *g)
for f, c in ((lambda x: 3 * x < 12, lambda x: x < 4), (lambda x: 5 * x >= -20, lambda x: x >= -4), (lambda x: x / 4 < 3, lambda x: x < 12),
             (lambda x: 6 * x > 42, lambda x: x > 7), (lambda x: x / 5 <= -2, lambda x: x <= -10), (lambda x: 8 * x <= 36, lambda x: x <= Q(9, 2)),
             (lambda x: 2 * x < -10, lambda x: x < -5)):
    ayni(f, c)
B5 = kutu(5, 'Pozitif Sayıyla Çarpma, Bölme', 'İki tarafı aynı pozitif sayıyla çarpar ya da bölersen yön değişmez.',
    S5 + ff('a &lt; b ve c &gt; 0 ise a · c &lt; b · c ve a : c &lt; b : c'),
    ornek(1, '5x ≥ −20 eşitsizliğini çöz.', ['İki tarafı 5’e böl.'], 'x ≥ −4'),
    ornek(2, 'x/4 &lt; 3 eşitsizliğini çöz.', ['İki tarafı 4 ile çarp.'], 'x &lt; 12'),
    dene('6x &gt; 42', 'x &gt; 7') + dene('x/5 ≤ −2', 'x ≤ −10') + dene('8x ≤ 36', 'x ≤ 4,5')
    + hata('2x &lt; −10 eşitsizliğinin çözümü', 'x &gt; −5', 'x &lt; −5', 'Bölen 2 pozitiftir; sağdaki sayının negatif olması yönü değiştirmez.'))

# ================= 6. Negatif sayıyla çarpma, bölme: sıfıra göre yansıma =================
X = lambda v: 325 + v * 52
g = []
for y in (48, 160):
    g.append(cz(20, y, 632, y, KOYU, 1.6) + uc(642, y, 'sag', KOYU))
    for v in range(-5, 6):
        g.append(cz(X(v), y - 5, X(v), y + 5, KOYU, 1.2) + yazi(X(v), y + 23, str(v).replace('-', '−'), KOYU, 13))
for v, r in ((2, K), (5, A)):
    g.append(cz(X(v), 48, X(-v), 160, r, 1.6, True) + daire(X(v), 48, 8, r, r) + daire(X(-v), 160, 8, r, r))
g.append(yazi(X(3.5), 24, '2 &lt; 5 : 2 solda', KK, 17) + yazi(X(-3.5), 204, '−5 &lt; −2 : −2 sağda', KK, 17))
g.append(dik(X(0) - 92, 91, 184, 26, '#fff', A, 1.4, 8) + yazi(X(0), 109, 'ikisini −1 ile çarp', A, 14))
S6 = svg(650, 212, *g)
assert 2 < 5 and -2 > -5
for f, c in ((lambda x: -3 * x > 12, lambda x: x < -4), (lambda x: x / -2 <= 5, lambda x: x >= -10), (lambda x: -x < 7, lambda x: x > -7),
             (lambda x: -5 * x >= 30, lambda x: x <= -6), (lambda x: x / -3 > -4, lambda x: x < 12), (lambda x: -2 * x < 8, lambda x: x > -4)):
    ayni(f, c)
B6 = kutu(6, 'Negatif Sayıyla Çarpma, Bölme', 'İki tarafı negatif bir sayıyla çarparsan ya da bölersen eşitsizliğin yönü değişir.',
    S6 + ff('a &lt; b ve c &lt; 0 ise a · c &gt; b · c ve a : c &gt; b : c'),
    ornek(1, '−3x &gt; 12 eşitsizliğini çöz.', ['−3’e böl, yönü çevir.'], 'x &lt; −4'),
    ornek(2, 'x/(−2) ≤ 5 eşitsizliğini çöz.', ['−2 ile çarp, yönü çevir.'], 'x ≥ −10'),
    dene('−x &lt; 7', 'x &gt; −7') + dene('−5x ≥ 30', 'x ≤ −6') + dene('x/(−3) &gt; −4', 'x &lt; 12')
    + hata('−2x &lt; 8 eşitsizliğinin çözümü', 'x &lt; −4', 'x &gt; −4', '−2’ye bölerken &lt; işareti &gt; olur.'))


# ================= 7. İki işlem: geri dönüş yolu =================
def kutucuk(x, y, m, dolgu='#fff', w=112):
    return dik(x, y, w, 46, dolgu, KK, 1.8, 10) + yazi(x + w / 2, y + 30, m, KK, 18)


g = [yazi(10, 18, 'Kurulurken', K, 15, 'start'), kutucuk(10, 28, 'x', KA), kutucuk(250, 28, '−4x'), kutucuk(488, 28, '−4x + 3 ≤ 23', KA, 158)]
g.append(yazi(10, 118, 'Çözerken geriye doğru', A, 15, 'start'))
g += [kutucuk(10, 128, 'x ≥ −5', AA), kutucuk(250, 128, '−4x ≤ 20'), kutucuk(488, 128, '−4x + 3 ≤ 23', KA, 158)]
for x1, x2, m in ((126, 246, '· (−4)'), (366, 484, '+ 3')):
    g.append(cz(x1, 51, x2 - 8, 51, K, 2.4) + uc(x2, 51, 'sag', K) + yazi((x1 + x2) / 2, 42, m, K, 15))
for x1, x2, m, n in ((484, 366, '− 3', 'yön aynı'), (246, 126, ': (−4)', 'yön değişir')):
    g.append(cz(x1, 151, x2 + 8, 151, A, 2.4) + uc(x2, 151, 'sol', A) + yazi((x1 + x2) / 2, 142, m, A, 15) + yazi((x1 + x2) / 2, 172, n, A, 13))
S7 = svg(650, 180, *g)
for f, c in ((lambda x: -4 * x + 3 <= 23, lambda x: x >= -5), (lambda x: 2 * x + 5 < 17, lambda x: x < 6), (lambda x: 9 - 3 * x >= 0, lambda x: x <= 3),
             (lambda x: 4 * x - 7 > 13, lambda x: x > 5), (lambda x: x / 3 + 2 <= 6, lambda x: x <= 12), (lambda x: 10 - 2 * x < 4, lambda x: x > 3),
             (lambda x: 3 * x + 6 < 15, lambda x: x < 3)):
    ayni(f, c)
B7 = kutu(7, 'İki İşlemli Eşitsizlikler', 'Önce toplanan ya da çıkarılan sayıyı, sonra bilinmeyenin katsayısını yok et.',
    S7,
    ornek(1, '2x + 5 &lt; 17 eşitsizliğini çöz.', ['5 çıkar: 2x &lt; 12'], 'x &lt; 6'),
    ornek(2, '9 − 3x ≥ 0 eşitsizliğini çöz.', ['−3x ≥ −9, sonra −3’e böl'], 'x ≤ 3'),
    dene('4x − 7 &gt; 13', 'x &gt; 5') + dene('x/3 + 2 ≤ 6', 'x ≤ 12') + dene('10 − 2x &lt; 4', 'x &gt; 3')
    + hata('3x + 6 &lt; 15 eşitsizliğinde ilk adım', 'x + 6 &lt; 5', '3x &lt; 9', '3’e bölersen her terimi bölmelisin; önce 6 çıkarmak daha kolaydır.'))

# ================= 8. Tam sayı çözümler =================
X = lambda v: 60 + (v + 1) * 90
g = [cz(30, 66, 620, 66, KOYU, 1.6), uc(630, 66, 'sag', KOYU), cz(X(3.5), 66, 34, 66, K, 7), uc(24, 66, 'sol', K)]
for v in range(-1, 6):
    g.append(yazi(X(v), 92, str(v).replace('-', '−'), KOYU, 14))
    g.append(daire(X(v), 66, 9 if v == 3 else 6, A if v == 3 else (KK if v < 3.5 else '#fff'), A if v == 3 else KK, 2))
g.append(daire(X(3.5), 66, 8, '#fff', K, 3) + yazi(X(3.5), 42, '3,5', K, 15))
g.append(yazi(X(3) - 40, 20, 'en büyük tam sayı: 3', A, 16))
g.append(yazi(325, 118, 'x &lt; 3,5 için tam sayı çözümler: … , 0, 1, 2, 3', KK, 15))
S8 = svg(650, 126, *g)
tam = range(-100, 101)
assert max(v for v in tam if v < Q(7, 2)) == 3 and min(v for v in tam if 2 * v - 1 > 6) == 4 and max(v for v in tam if 5 * v + 8 <= 44) == 7
assert max(v for v in tam if v + 2 < 9) == 6 and min(v for v in tam if 3 * v >= 14) == 5 and max(v for v in tam if -2 * v > 5) == -3 and max(v for v in tam if v < 6) == 5
B8 = kutu(8, 'En Büyük, En Küçük Tam Sayı', 'Önce eşitsizliği çöz; sonra sorunun istediği tam sayıyı sayı doğrusundan seç.',
    S8,
    ornek(1, '2x − 1 &gt; 6 için en küçük tam sayı?', ['x &gt; 3,5'], '4'),
    ornek(2, 'Bir sayının 5 katının 8 fazlası en çok 44’tür. Sayı en çok hangi tam sayıdır?', ['5x + 8 ≤ 44, x ≤ 7,2'], '7'),
    dene('x + 2 &lt; 9 için en büyük tam sayı?', '6') + dene('3x ≥ 14 için en küçük tam sayı?', '5') + dene('−2x &gt; 5 için en büyük tam sayı?', '−3')
    + hata('x &lt; 6 için en büyük tam sayı', '6', '5', '6 çözüme dahil değildir.'))

yaz(D, PID, 'Eşitsizlikler', 'Eşitsizlikler – Konu Özeti',
    ['Sözden sembole', 'Eşitsizlik yazma', 'Sayı doğrusu', 'Eşitsizlik çözme', 'Negatifle çarpma ve bölme', 'Tam sayı çözümler'],
    '', 'EŞİTSİZLİKLER', [[B1], [B2], [B3], [B4], [B5], [B6], [B7], [B8]], sinav='LGS', ders='8. Sınıf Matematik', tema='lgs')
