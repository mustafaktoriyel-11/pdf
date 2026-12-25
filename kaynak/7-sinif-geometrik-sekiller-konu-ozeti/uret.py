"""7. Sınıf Üçgende Kenarortay, Açıortay ve Yükseklik konu özeti (8 kutu, 8 sayfa). Kullanım: python3 uret.py  ->  konu-ozeti.html"""
import os, sys, math
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.dont_write_bytecode = True
from ayt_ozet import *

PID = '7-sinif-geometrik-sekiller-konu-ozeti'
K, KK, KA, A, AA, KOYU, SOLUK = '#007A91', '#00525F', '#c9ecf1', '#a86400', '#ffe6a8', '#222', '#5f7378'
DOLGU = '#ecf9fb'

# ---------- geometri çizim yardımcıları ----------
def orta(p, q):
    return ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)


def ara(p, q, t):
    return (p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t)


def uzak(p, q):
    return math.hypot(p[0] - q[0], p[1] - q[1])


def ayak(p, a, b):
    """p noktasından ab doğrusuna inen dikmenin ayağı."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    t = ((p[0] - a[0]) * dx + (p[1] - a[1]) * dy) / (dx * dx + dy * dy)
    return (a[0] + t * dx, a[1] + t * dy)


def acio(a, b, c):
    """a köşesinin açıortayının bc kenarını kestiği nokta (yalnız çizim/denetim için)."""
    u, v = uzak(a, b), uzak(a, c)
    return ara(b, c, u / (u + v))


def aci(a, v, b):
    """v köşesindeki açının ölçüsü (derece)."""
    x, y = (a[0] - v[0], a[1] - v[1]), (b[0] - v[0], b[1] - v[1])
    return math.degrees(math.acos((x[0] * y[0] + x[1] * y[1]) / math.hypot(*x) / math.hypot(*y)))


def kesisim(a, b, c, d):
    den = (a[0] - b[0]) * (c[1] - d[1]) - (a[1] - b[1]) * (c[0] - d[0])
    t = ((a[0] - c[0]) * (c[1] - d[1]) - (a[1] - c[1]) * (c[0] - d[0])) / den
    return ara(a, b, t)


def ucgen_aci(b, c, B, C):
    """tabanı bc (soldan sağa), taban açıları B ve C olan üçgenin tepe noktası (ekranda yukarıda)."""
    tb, tc = math.tan(math.radians(B)), math.tan(math.radians(C))
    w = c[0] - b[0]
    if B == 90:
        return (b[0], b[1] - w * tc)
    x = w * tc / (tb + tc)
    return (b[0] + x, b[1] - x * tb)


def yazi(x, y, m, boy=15, renk=KK, hiza='middle'):
    return (f'<text x="{x:g}" y="{y:g}" text-anchor="{hiza}" font-family="DejaVu Sans" font-size="{boy}" '
            f'font-weight="700" fill="{renk}">{m}</text>')


def cz(p, q, renk=KK, kal=1.6, kesik=False):
    ek = ' stroke-dasharray="6 4"' if kesik else ''
    return f'<line x1="{p[0]:.1f}" y1="{p[1]:.1f}" x2="{q[0]:.1f}" y2="{q[1]:.1f}" stroke="{renk}" stroke-width="{kal}" stroke-linecap="round"{ek}/>'


def cok(ps, dolgu=DOLGU, renk=KK, kal=1.8):
    return (f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in ps)}" fill="{dolgu}" stroke="{renk}" '
            f'stroke-width="{kal}" stroke-linejoin="round"/>')


def nok(p, r=3.4, renk=KK, dolgu=None):
    return f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="{r}" fill="{dolgu or renk}" stroke="{renk}" stroke-width="1.6"/>'


def ad(p, m, dx=0, dy=0, boy=15, renk=KK):
    """noktanın yanına harf; dx, dy noktaya göre harfin ortası."""
    return yazi(p[0] + dx, p[1] + dy + boy * .36, m, boy, renk)


def tik(p, q, n=1, renk=KK, boy=6):
    """eş parça işareti: parçanın ortasında n çentik."""
    m, u = orta(p, q), uzak(p, q)
    ex, ey = (q[0] - p[0]) / u, (q[1] - p[1]) / u
    g = ''
    for i in range(n):
        k = (i - (n - 1) / 2) * 4.5
        c = (m[0] + ex * k, m[1] + ey * k)
        g += cz((c[0] - ey * boy, c[1] + ex * boy), (c[0] + ey * boy, c[1] - ex * boy), renk, 1.8)
    return g


def yay(v, p, q, r=22, renk=KK, n=1, tikli=False):
    """v köşesinde vp ile vq arasındaki açının yayı; tikli: eş açı çentiği."""
    a = math.atan2(p[1] - v[1], p[0] - v[0])
    b = math.atan2(q[1] - v[1], q[0] - v[0])
    f = (b - a + math.pi) % (2 * math.pi) - math.pi
    g = ''
    for i in range(n):
        rr = r + 4 * i
        s = (v[0] + rr * math.cos(a), v[1] + rr * math.sin(a))
        e = (v[0] + rr * math.cos(a + f), v[1] + rr * math.sin(a + f))
        g += (f'<path d="M{s[0]:.1f} {s[1]:.1f}A{rr} {rr} 0 0 {1 if f > 0 else 0} {e[0]:.1f} {e[1]:.1f}" '
              f'fill="none" stroke="{renk}" stroke-width="1.8"/>')
    if tikli:
        o = a + f / 2
        g += cz((v[0] + (r - 4) * math.cos(o), v[1] + (r - 4) * math.sin(o)),
                (v[0] + (r + 4) * math.cos(o), v[1] + (r + 4) * math.sin(o)), renk, 1.8)
    return g


def aciyaz(v, p, q, m, r=36, boy=13, renk=KK):
    """açının içine (açıortayı üzerinde, r uzaklıkta) yazı."""
    a = math.atan2(p[1] - v[1], p[0] - v[0])
    b = math.atan2(q[1] - v[1], q[0] - v[0])
    o = a + ((b - a + math.pi) % (2 * math.pi) - math.pi) / 2
    return yazi(v[0] + r * math.cos(o), v[1] + r * math.sin(o) + boy * .36, m, boy, renk)


def dikisaret(f, p, q, s=10, renk=KK):
    """f köşesinde fp ve fq yönleri arasında dik açı işareti."""
    u = [((x[0] - f[0]) / uzak(x, f) * s, (x[1] - f[1]) / uzak(x, f) * s) for x in (p, q)]
    a = (f[0] + u[0][0], f[1] + u[0][1])
    b = (a[0] + u[1][0], a[1] + u[1][1])
    c = (f[0] + u[1][0], f[1] + u[1][1])
    return f'<path d="M{a[0]:.1f} {a[1]:.1f}L{b[0]:.1f} {b[1]:.1f}L{c[0]:.1f} {c[1]:.1f}" fill="none" stroke="{renk}" stroke-width="1.5"/>'


def svg(w, h, *g):
    return f'<svg class="graf" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{"".join(g)}</svg>'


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
            f'<div style="flex:1;min-height:52px;display:flex;flex-direction:column;margin:0 12px 9px;border:1px dashed #9fc9d1;border-radius:10px;'
            f'background:#fff radial-gradient(#b4d3d9 1px,transparent 1.2px) 0 0/18px 18px"><span style="align-self:flex-start;background:#fff;padding:2px 8px;border-radius:10px;font-size:12px;color:{SOLUK}">İşlem alanın</span></div>')


def not_(m):
    return f'<div class="kural" style="font-size:13px">{m}</div>'


def aln(x):
    return f'[{x}]'


def ucgen(a, b, c, adlar='ABC', dolgu=DOLGU):
    g = cok([a, b, c], dolgu)
    return g + ad(a, adlar[0], 0, -12) + ad(b, adlar[1], -11, 7) + ad(c, adlar[2], 11, 7)


# ================= 1. Kenarortay: her kenarın kendi kenarortayı =================
def kucuk(x, kose):
    A_, B_, C_ = (x + 98, 36), (x + 22, 160), (x + 196, 160)
    pts = [A_, B_, C_]
    i = 'ABC'.index(kose)
    v, p, q = pts[i], pts[(i + 1) % 3], pts[(i + 2) % 3]
    m = orta(p, q)
    assert abs(uzak(p, m) - uzak(m, q)) < 1e-9
    kar = {'A': 'BC', 'B': 'AC', 'C': 'AB'}[kose]
    harf = {'A': 'D', 'B': 'E', 'C': 'F'}[kose]
    dxy = {'A': (0, 13), 'B': (12, -6), 'C': (-12, -6)}[kose]
    return (ucgen(A_, B_, C_) + cz(v, m, A, 3) + nok(m, 4, A) + tik(p, m) + tik(m, q) + ad(m, harf, *dxy, renk=A)
            + yazi(x + 107, 192, f'[{kose}{harf}]: [{kar}] kenarına ait', 13, KK))


S1 = svg(660, 200, *[kucuk(i * 220, k) for i, k in enumerate('ABC')])
B1 = kutu(1, 'Kenarortay', 'Bir köşeyi karşı kenarın orta noktasına birleştiren doğru parçasına kenarortay denir.',
    not_('Orta nokta: kenarı iki eş parçaya ayıran nokta. Eş parçalar aynı sayıda çentikle gösterilir.') + S1
    + not_('Her üçgenin 3 köşesi olduğu için 3 kenarortayı vardır.'),
    ornek(1, '[AD] kenarortay ve |BC| = 12 cm ise |BD| kaç cm’dir?', ['D orta nokta: |BD| = |DC|', '12 ÷ 2'], '6 cm'),
    ornek(2, '[BE] kenarortay ve |AE| = 6,5 cm ise |AC| kaç cm’dir?', ['|EC| de 6,5 cm’dir.', '6,5 + 6,5'], '13 cm'),
    dene('[AD] kenarortay, |DC| = 8 cm ise |BC| kaç cm’dir?', '16 cm')
    + dene('[CF] kenarortay ise F hangi kenarın orta noktasıdır?', '[AB]')
    + dene('[CF] kenarortay ve |AB| = 15 cm ise |AF| kaç cm’dir?', '7,5 cm')
    + hata('[AD] kenarortay ise hangisi her zaman doğrudur?', 'm(BAD) = m(DAC)', '|BD| = |DC|',
           'Kenarortay kenarı ortadan böler; açıyı ortadan bölmesi gerekmez.'))

# ================= 2. Açıortay =================
A_, B_, C_ = (245, 26), (50, 224), (560, 224)
N = acio(A_, B_, C_)
assert abs(aci(B_, A_, N) - aci(N, A_, C_)) < 1e-6
S2 = svg(620, 250, ucgen(A_, B_, C_), cz(A_, N, A, 3), nok(N, 4, A), ad(N, 'N', 0, 15, renk=A),
         yay(A_, B_, N, 38, A, 1, True), yay(A_, N, C_, 38, A, 1, True),
         yazi(452, 70, 'iki eş açı', 15, A), cz((410, 72), (272, 72), A, 1.2, True),
         yazi(475, 92, 'm(BAN) = m(NAC)', 14, KK))
B2 = kutu(2, 'Üçgende Açıortay', 'Açıortay, köşedeki açıyı iki eş açıya ayırır. Üçgende açıortay parçası karşı kenarda biter.',
    S2 + not_('m(BAN): “BAN açısının ölçüsü” demektir. [AN] açıortay ise A açısının yarısı BAN, yarısı NAC açısıdır.'),
    ornek(1, '[AN] açıortay, m(BAC) = 70° ise m(BAN) kaç derecedir?', ['70° ÷ 2'], '35°'),
    ornek(2, '[AN] açıortay, m(BAC) = 110°, m(B) = 30° ise m(ANB) kaç derecedir?', ['m(BAN) = 55°', '180° − 30° − 55°'], '95°'),
    dene('[AN] açıortay, m(BAN) = 28° ise m(BAC) kaç derecedir?', '56°')
    + dene('[AN] açıortay, m(BAC) = 94° ise m(NAC) kaç derecedir?', '47°')
    + dene('m(B) = 50°, m(C) = 70° ve [AN] açıortay ise m(BAN) kaçtır?', '30°')
    + hata('[AN] açıortay, |BC| = 10 cm. N kesin orta nokta mı?', '|BN| = 5 cm', 'Kesin değil',
           'Açıortay açıyı ikiye böler; karşı kenarı ikiye bölmek zorunda değildir.'))

# ================= 3. Yükseklik: dar, dik, geniş =================
g = []
# dar
a, b, c = (80, 42), (16, 184), (204, 184)
h = ayak(a, b, c)
g += [ucgen(a, b, c), cz(a, h, A, 3), dikisaret(h, a, c, 11, A), ad(h, 'H', 0, 14, renk=A),
      yazi(110, 236, 'Dar açılı üçgen', 14), yazi(110, 256, 'yükseklik içeride', 13, A)]
# dik
a, b, c = (260, 42), (260, 184), (426, 184)
h = ayak(b, a, c)
assert abs(aci(a, b, c) - 90) < 1e-9
g += [ucgen(a, b, c), cz(a, b, A, 3.4), cz(b, c, A, 3.4), dikisaret(b, a, c, 12, A),
      cz(b, h, K, 2.4), dikisaret(h, b, c, 9, K), ad(h, 'H', 10, -9, renk=K),
      yazi(343, 236, 'Dik açılı üçgen', 14), yazi(343, 256, 'iki yükseklik dik kenardır', 13, A)]
# geniş
a, b, c = (482, 42), (536, 184), (642, 184)
h = ayak(a, b, c)
assert aci(a, b, c) > 90 and h[0] < b[0]
g += [ucgen(a, b, c), cz(b, h, KK, 1.6, True), cz(a, h, A, 3), dikisaret(h, a, c, 11, A), ad(h, 'H', -10, 10, renk=A),
      yazi(562, 236, 'Geniş açılı üçgen', 14), yazi(562, 256, 'yükseklik dışarıda', 13, A)]
S3 = svg(660, 264, *g)
B3 = kutu(3, 'Yükseklik', 'Köşeden karşı kenara (ya da uzantısına) inen dik doğru parçasına yükseklik denir.',
    S3 + not_('Uzantı: kenarın aynı doğrultuda uzatılmış kısmı (kesik çizgi). Dik: 90°’lik açı yapan.'),
    ornek(1, 'ABC’de m(B) = 90°, |AB| = 6 cm, |BC| = 8 cm. [BC] kenarına ait yükseklik kaç cm’dir?',
          ['[AB], [BC]’ye diktir.'], '6 cm'),
    ornek(2, '[AH] yükseklik, H noktası [BC] üzerinde ve m(B) = 55° ise m(BAH) kaçtır?',
          ['m(AHB) = 90°', '180° − 90° − 55°'], '35°'),
    dene('[AH] yükseklik, H [BC] üzerinde, m(C) = 48° ise m(HAC) kaçtır?', '42°')
    + dene('m(A) = 90°, |AC| = 5 cm ise [AB]’ye ait yükseklik kaç cm’dir?', '5 cm')
    + dene('Dar açılı üçgende kaç yükseklik üçgenin içindedir?', '3')
    + hata('“Yükseklik her zaman üçgenin içindedir.”', 'Doğru', 'Yanlış',
           'Geniş açılı üçgende dar açıların köşelerinden inen yükseklikler dışarıda kalır.'))


# ================= 4. Ayırt etme: kâğıt katlama ve orta dikme =================
def katla(x, tur):
    a, b, c = (x + 58, 44), (x + 18, 172), (x + 146, 172)
    g = [ucgen(a, b, c)]
    if tur == 0:
        m = orta(b, c)
        g += [cz(a, m, A, 3), tik(b, m), tik(m, c), nok(m, 4, A)]
        bas, alt = 'Kenarortay', ('B’yi C’ye katla,', 'orta noktayı bul,', 'A ile birleştir.')
    elif tur == 1:
        n = acio(a, b, c)
        g += [cz(a, n, A, 3), yay(a, b, n, 22, A, 1, True), yay(a, n, c, 22, A, 1, True)]
        bas, alt = 'Açıortay', ('[AB] kenarını', '[AC] üstüne', 'gelecek gibi katla.')
    elif tur == 2:
        h = ayak(a, b, c)
        g += [cz(a, h, A, 3), dikisaret(h, a, c, 10, A)]
        bas, alt = 'Yükseklik', ('A’dan geçen izle', '[BC] kendi üstüne', 'gelecek gibi katla.')
    else:
        m = orta(b, c)
        g += [cz((m[0], 34), (m[0], 190), K, 2.4, True), tik(b, m), tik(m, c), dikisaret(m, (m[0], 34), c, 10, K)]
        bas, alt = 'Orta dikme', ('B’yi C’ye katla:', 'iz ortadan ve dik', 'geçer (A’dan değil).')
    g.append(yazi(x + 80, 18, bas, 15, K if tur == 3 else A))
    g += [yazi(x + 80, 210 + i * 17, s, 12, KK) for i, s in enumerate(alt)]
    return ''.join(g)


S4 = svg(670, 250, *[katla(i * 168, i) for i in range(4)], cz((502, 8), (502, 246), '#a9d6de', 1.4))
B4 = kutu(4, 'Üçünü Ayırt Etme', 'Kenarortay orta noktaya gider, açıortay açıyı böler, yükseklik kenara dik iner.',
    S4 + not_('Üçü de bir köşeden çıkar. Orta dikme ise kenarın ortasından dik geçer; köşeden geçmesi gerekmez.'),
    ornek(1, '[AD], [BC]’ye diktir ama |BD| ≠ |DC|. [AD] nedir?', ['Dik iniyor, ortadan geçmiyor.'], 'Yalnız yükseklik'),
    ornek(2, 'Bir doğru [BC]’yi ortasından dik kesiyor, A’dan geçmiyor. Bu doğru nedir?',
          ['Köşeden çıkan bir parça değil.'], '[BC]’nin orta dikmesi'),
    dene('A’dan çıkan parça m(A)’yı iki eş açıya ayırıyorsa adı nedir?', 'açıortay')
    + dene('A’dan çıkan parça [BC]’nin orta noktasında bitiyorsa nedir?', 'kenarortay')
    + dene('Bir kenarın orta dikmesi o kenarla kaç derecelik açı yapar?', '90°')
    + hata('Orta noktadan geçen her doğru orta dikme midir?', 'Evet', 'Hayır',
           'Orta dikme kenarın ortasından geçmeli ve kenara dik olmalı; iki koşul birlikte.'))

# ================= 5. Ağırlık merkezi =================
a, b, c = (170, 30), (30, 214), (400, 214)
d, e, f = orta(b, c), orta(a, c), orta(a, b)
G = kesisim(a, d, b, e)
assert uzak(G, kesisim(a, d, c, f)) < 1e-9
g = [ucgen(a, b, c), cz(a, d, A, 2.6), cz(b, e, A, 2.6), cz(c, f, A, 2.6), tik(b, d), tik(d, c), tik(a, e, 2), tik(e, c, 2),
     tik(a, f, 3), tik(f, b, 3), ad(d, 'D', 0, 14), ad(e, 'E', 13, -6), ad(f, 'F', -13, -4), nok(G, 6, A), ad(G, 'G', 16, -15, 17, A)]
# denge: kalemin ucunda karton
u, v, w = (452, 116), (645, 104), (560, 72)
m = ((u[0] + v[0] + w[0]) / 3, (u[1] + v[1] + w[1]) / 3)
g += [cok([u, v, w], AA, A), nok(m, 4, A), ad(m, 'G', 0, -13, 13, A),
      cok([(m[0], m[1] + 5), (m[0] - 10, m[1] + 30), (m[0] + 10, m[1] + 30)], '#fff', KK),
      cok([(m[0] - 10, m[1] + 30), (m[0] + 10, m[1] + 30), (m[0] + 10, 210), (m[0] - 10, 210)], KA, KK),
      yazi(548, 234, 'Karton, G noktasından', 13), yazi(548, 252, 'kalem ucunda dengede durur.', 13)]
S5 = svg(660, 258, *g)
B5 = kutu(5, 'Ağırlık Merkezi', 'Üç kenarortay tek bir noktada kesişir. Bu noktaya ağırlık merkezi denir, G ile gösterilir.',
    S5 + not_('İki kenarortayın kesiştiği noktadan üçüncü kenarortay da geçer.'),
    ornek(1, 'G ağırlık merkezi, [AD] G’den geçiyor, D [BC] üzerinde, |BC| = 16 cm. |BD| kaçtır?',
          ['[AD] kenarortaydır.', '16 ÷ 2'], '8 cm'),
    ornek(2, 'Dik açılı bir üçgenin ağırlık merkezi nerededir?', ['Kenarortaylar üçgenin içindedir.'], 'Üçgenin içinde'),
    dene('G’yi bulmak için en az kaç kenarortay çizmelisin?', '2')
    + dene('[BE], G’den geçip [AC]’de bitiyor. |AC| = 14 cm ise |AE|?', '7 cm')
    + dene('Ağırlık merkezi üçgenin dışında olabilir mi?', 'Hayır')
    + hata('Ağırlık merkezi hangi parçaların kesişimidir?', 'yükseklikler', 'kenarortaylar',
           'G, köşeleri karşı kenarların orta noktalarına birleştiren parçalardadır.'))

# ================= 6. İkizkenar üçgen =================
a, b, c = (170, 30), (60, 222), (280, 222)
d = orta(b, c)
assert abs(uzak(a, b) - uzak(a, c)) < 1e-9 and abs(aci(a, d, b) - 90) < 1e-9 and abs(aci(b, a, d) - aci(d, a, c)) < 1e-9
g = [ucgen(a, b, c), cz(a, d, A, 3), tik(a, b), tik(a, c), tik(b, d, 2), tik(d, c, 2),
     yay(a, b, d, 30, A, 1, True), yay(a, d, c, 30, A, 1, True), dikisaret(d, a, c, 12, A), ad(d, 'D', 0, 14, renk=A)]
for i, (bas, acik) in enumerate((('kenarortay', '|BD| = |DC|'), ('açıortay', 'm(BAD) = m(DAC)'), ('yükseklik', '[AD] ⊥ [BC]'))):
    y = 44 + i * 62
    g.append(f'<rect x="368" y="{y}" width="262" height="50" rx="9" fill="{DOLGU}" stroke="#a9d6de" stroke-width="1.4"/>')
    g += [yazi(499, y + 20, '[AD] ' + bas, 15, A), yazi(499, y + 40, acik, 14, KK)]
S6 = svg(660, 250, *g)
B6 = kutu(6, 'İkizkenar Üçgen', 'İkizkenar üçgende tabana ait kenarortay, hem açıortay hem yüksekliktir.',
    not_('İkizkenar: iki kenarı eş (|AB| = |AC|). Üçüncü kenar [BC] tabandır.') + S6
    + not_('Neden? Üçgeni [AD] boyunca katlarsan iki yarı tam üst üste gelir. ⊥ işareti “diktir” demektir.'),
    ornek(1, '|AB| = |AC|, [AD] yükseklik (D [BC]’de), |BC| = 10 cm. |BD| kaç cm’dir?', ['[AD] kenarortaydır da.', '10 ÷ 2'], '5 cm'),
    ornek(2, '|AB| = |AC|, [AD] açıortay (D [BC]’de), |BD| = 4,5 cm. |BC| kaç cm’dir?', ['|DC| = 4,5 cm', '4,5 + 4,5'], '9 cm'),
    dene('|AB| = |AC|, [AD] kenarortay ise m(ADB) kaç derecedir?', '90°')
    + dene('|AB| = |AC|, [AD] yükseklik, m(BAC) = 40° ise m(BAD)?', '20°')
    + dene('|AB| = |AC|, [AD] açıortay, |BC| = 14 cm ise |DC|?', '7 cm')
    + hata('|AB| = |AC|. [AB]’ye ait kenarortay da yükseklik midir?', 'Kesinlikle', 'Gerekmez',
           'Bu özellik yalnız eş kenarların arasındaki köşeden tabana inen parça içindir.'))

# ================= 7. Eşkenar üçgen =================
def eskenar(x, kose, dolu=False):
    y0 = 200
    s = 180
    a, b, c = (x + 108, y0 - s * math.sqrt(3) / 2), (x + 18, y0), (x + 198, y0)
    pts = [a, b, c]
    g = [ucgen(a, b, c)]
    for i in (range(3) if dolu else [kose]):
        v, p, q = pts[i], pts[(i + 1) % 3], pts[(i + 2) % 3]
        m = orta(p, q)
        assert uzak(m, ayak(v, p, q)) < 1e-9 and uzak(m, acio(v, p, q)) < 1e-9
        g.append(cz(v, m, A, 3))
        if not dolu:
            g += [dikisaret(m, v, q, 10, A), tik(p, m), tik(m, q), yay(v, p, m, 24, A, 1, True), yay(v, m, q, 24, A, 1, True)]
    return ''.join(g)


S7 = svg(668, 232, eskenar(0, 0), eskenar(225, 1), eskenar(450, 0, True),
         yazi(100, 228, 'A’dan: üçü tek parça', 13), yazi(325, 228, 'B’den: yine tek parça', 13), yazi(550, 228, 'toplam 3 parça', 13, A))
B7 = kutu(7, 'Eşkenar Üçgen', 'Eşkenar üçgende her köşeden çizilen kenarortay, açıortay ve yükseklik aynı parçadır.',
    not_('Eşkenar: üç kenarı da eş; her açısı 60°.') + S7
    + not_('Her köşe iki eş kenarın arasındadır; yani ikizkenar üçgendeki özellik üç köşede de geçerlidir.'),
    ornek(1, 'ABC eşkenar, [AD] yükseklik, |AB| = 8 cm. |BD| kaç cm’dir?', ['[AD] kenarortaydır da.', '8 ÷ 2'], '4 cm'),
    ornek(2, 'ABC eşkenar, [AD] kenarortay. m(BAD) kaç derecedir?', ['[AD] açıortaydır da.', '60° ÷ 2'], '30°'),
    dene('ABC eşkenar, [BE] açıortay ise m(BEA) kaç derecedir?', '90°')
    + dene('Kenarı 9 cm olan eşkenar üçgende [CF] yükseklik ise |AF|?', '4,5 cm')
    + dene('Eşkenar üçgende açıortaylar ile kenarortaylar kaç farklı parçadır?', '3')
    + hata('Eşkenar üçgende yükseklik kenara eşit midir?', 'Evet', 'Hayır',
           'Yükseklik, köşeden kenara en kısa yoldur; kenardan kısadır.'))


# ================= 8. İnşa =================
def insa(x, adim):
    a, b, c = (x + 46, 42), (x + 24, 116), (x + 142, 116)
    d = orta(b, c)
    r = 78
    assert r > uzak(b, c) / 2
    hh = math.sqrt(r * r - (uzak(b, c) / 2) ** 2)
    g = [ucgen(a, b, c)]
    ust, alt = (d[0], d[1] - hh), (d[0], d[1] + hh)

    def kisa(o, p):
        t = math.atan2(p[1] - o[1], p[0] - o[0])
        s = (o[0] + r * math.cos(t - .22), o[1] + r * math.sin(t - .22))
        e = (o[0] + r * math.cos(t + .22), o[1] + r * math.sin(t + .22))
        return f'<path d="M{s[0]:.1f} {s[1]:.1f}A{r} {r} 0 0 1 {e[0]:.1f} {e[1]:.1f}" fill="none" stroke="{A}" stroke-width="2"/>'

    for o, ilk in ((b, 1), (c, 2)):
        if adim >= ilk:
            g += [kisa(o, ust), kisa(o, alt)]
    if adim >= 3:
        g += [cz((d[0], ust[1] - 8), (d[0], alt[1] + 8), K, 1.8, True), nok(d, 4.5, A), ad(d, 'D', 11, 13, renk=A)]
    if adim >= 4:
        g += [cz(a, d, A, 3.2), tik(b, d), tik(d, c)]
    return ''.join(g)


def yazilar(i, *satir):
    return (yazi(i * 167 + 83, 196, f'{i + 1}. adım', 14, A)
            + ''.join(yazi(i * 167 + 83, 215 + 16 * k, m, 12) for k, m in enumerate(satir)))


S8 = svg(668, 252, *[insa(i * 167, i + 1) for i in range(4)],
         yazilar(0, 'Pergeli |BC|’nin', 'yarısından fazla', 'aç; B’den yay çiz.'),
         yazilar(1, 'Açıklığı', 'bozmadan', 'C’den yay çiz.'),
         yazilar(2, 'Yayların kesiştiği', 'noktaları birleştir:', 'D orta nokta.'),
         yazilar(3, 'A ile D’yi', 'birleştir:', '[AD] kenarortay.'))
B8 = kutu(8, 'Kenarortayı İnşa Etme', 'Pergel ve ölçüsüz cetvelle önce kenarın orta noktasını (orta dikmeyle) bul, sonra köşeyle birleştir.',
    S8,
    ornek(1, '|BC| = 11 cm. Çizdiğin orta dikme [BC]’yi D’de kesiyor. |BD| kaç cm’dir?', ['D orta noktadır.', '11 ÷ 2'], '5,5 cm'),
    ornek(2, '3. adımdaki doğru [BC]’nin orta dikmesidir. Kenarortay hangisidir?', ['Köşeden orta noktaya giden'], '[AD]'),
    dene('[AC]’ye ait kenarortay için yayları hangi iki noktadan çizersin?', 'A ve C')
    + dene('[AC]’nin orta noktasını hangi köşeyle birleştirirsin?', 'B')
    + dene('Orta noktayı bulmak için cetveldeki sayılara bakmak gerekir mi?', 'Hayır')
    + hata('|BC| = 8 cm için pergel açıklığı ne olabilir?', '3 cm', '5 cm',
           'Açıklık 4 cm’den fazla olmazsa iki yay iki noktada kesişmez.'))

yaz(D, PID, 'Kenarortay, Açıortay, Yükseklik', 'Üçgenin Elemanları – Konu Özeti',
    ['Kenarortay', 'Açıortay', 'Yükseklik', 'Ağırlık merkezi', 'İkizkenar, eşkenar', 'İnşa'],
    '', 'ÜÇGENİN YARDIMCI ELEMANLARI', [[B1], [B2], [B3], [B4], [B5], [B6], [B7], [B8]], ders='7. Sınıf Matematik', tema='lgs')
