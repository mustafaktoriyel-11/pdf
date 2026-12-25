"""7. Sınıf Üçgende Kenarortay, Açıortay ve Yükseklik yeni nesil test (20 soru, 4 şık). Kullanım: python3 uret.py  ->  test.html
Her cevap sorunun verilerinden bağımsız hesaplanır (verilerden üçgen kurulup ölçülür); yalnız bir şık doğru olmalı."""
import os, sys, math, re
from collections import Counter
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.dont_write_bytecode = True
from ayt_ozet import TEMALAR

PID = '7-sinif-geometrik-sekiller-yeni-nesil-test'
K, KK, DOLGU, ACIK, KOYU, A = '#007A91', '#00525F', '#ecf9fb', '#d4eef2', '#222', '#a86400'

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
    assert w <= 322
    return f'<svg viewBox="0 -3 {w} {h + 8}" width="{w}" height="{h + 8}">{"".join(g)}</svg>'


def yuv(x):
    return round(x, 6)


def harfler(a, b, c, adlar='ABC'):
    return ad(a, adlar[0], 0, -12) + ad(b, adlar[1], -11, 6) + ad(c, adlar[2], 11, 6)


SORU = []


def ekle(metin, sekil, sor, siklar, dogru, cozum, senaryo=False, sirali=True, kos=None):
    """siklar: [(yazı, değer)]; dogru: soru verilerinden hesaplanan değer; yalnız bir şık ona eşit olmalı."""
    n = len(SORU) + 1
    assert len(siklar) == 4 and len({s for s, _ in siklar}) == 4, n
    degerler = [d for _, d in siklar]
    uyan = [i for i, d in enumerate(degerler) if d == dogru and (kos is None or kos(siklar[i][0]))]
    assert len(uyan) == 1, (n, uyan, dogru)
    if sirali:
        assert all(a <= b for a, b in zip(degerler, degerler[1:])), (n, 'şıklar sıralı değil')
    SORU.append(dict(metin=metin, sekil=sekil, sor=sor, sik=[s for s, _ in siklar], harf='ABCD'[uyan[0]],
                     cozum=cozum, senaryo=senaryo))


def sayilar(*x, birim=''):
    return [(str(v).replace('.', ',') + birim, v) for v in x]


def derece(*x):
    return sayilar(*x, birim='°')


# ===== 1 hangi parça kenarortay =====
a, b, c = (118, 26), (24, 160), (290, 160)
parca = {'AK': ayak(a, b, c), 'AL': acio(a, b, c), 'AM': orta(b, c)}
g = [cok([a, b, c]), harfler(a, b, c)]
for isim, p in parca.items():
    g += [cz(a, p, KK, 1.8), ad(p, isim[1], 0, 15)]
k_, l_, m_ = parca['AK'], parca['AL'], parca['AM']
assert k_[0] + 14 < l_[0] < m_[0] - 14, (k_, l_, m_)
g += [dikisaret(k_, a, c, 9), tik(b, m_, 1, A), tik(m_, c, 1, A), yay(a, b, l_, 30, A, 1, True), yay(a, l_, c, 30, A, 1, True)]
dogru = [i for i, p in parca.items() if yuv(uzak(b, p)) == yuv(uzak(p, c))]
ekle('Şekilde [BC] üzerinde K, L, M noktaları ve A’dan çizilen parçalar verilmiştir. Eş işaretler eş parçaları ya da eş açıları gösterir.',
     svg(314, 182, *g), 'Hangisi [BC] kenarına ait <b>kenarortaydır</b>?',
     [('[AB]', 'AB'), ('[AK]', 'AK'), ('[AL]', 'AL'), ('[AM]', 'AM')], dogru[0],
     'M noktası [BC]’yi iki eş parçaya ayırır.', sirali=False)

# ===== 2 kareli zemin: kenarortay ile yükseklik ayakları =====
h_, x0, y0 = 26, 30, 24
B_, C_, A_ = (0, 0), (10, 0), (2, 5)


def gr(p, top=5):
    return (x0 + p[0] * h_, y0 + (top - p[1]) * h_)


def izgara(nx, ny):
    return ''.join(cz((x0 + i * h_, y0), (x0 + i * h_, y0 + ny * h_), '#b4d3d9', 1) for i in range(nx + 1)) + \
        ''.join(cz((x0, y0 + j * h_), (x0 + nx * h_, y0 + j * h_), '#b4d3d9', 1) for j in range(ny + 1))


d_, h2 = orta(B_, C_), ayak(A_, B_, C_)
g = [izgara(10, 5), cok([gr(A_), gr(B_), gr(C_)], 'none'), harfler(gr(A_), gr(B_), gr(C_))]
ekle('Birim karelere ayrılmış zemine ABC üçgeni çizilmiştir. A’dan [BC]’ye kenarortay [AD] ve yükseklik [AH] çizilecektir.',
     svg(314, 174, *g), '|DH| kaç birimdir?', sayilar(3, 4, 5, 6), int(uzak(d_, h2)),
     'D, B’den 5 birim; H ise B’den 2 birim sağdadır: 5 − 2 = 3.')


# ===== 3 ardışık açıortaylar =====
def isin(o, derec, r=130):
    return (o[0] + r * math.cos(math.radians(derec)), o[1] - r * math.sin(math.radians(derec)))


a, b, c = (160, 22), (70, 180), (250, 180)
BAC = 96
n = acio(a, b, c)
p = acio(a, b, n)
g = [cok([a, b, c]), harfler(a, b, c), cz(a, n, KK, 1.8), cz(a, p, KK, 1.8), ad(n, 'N', 0, 15), ad(p, 'P', 0, 15)]
# verilerden: her açıortay açıyı yarıya böler
kenar = {'B': 0.0, 'C': float(BAC)}
kenar['N'] = (kenar['B'] + kenar['C']) / 2
kenar['P'] = (kenar['B'] + kenar['N']) / 2
ekle(f'ABC üçgeninde m(BAC) = {BAC}° dir. [AN], BAC açısının; [AP] ise BAN açısının açıortayıdır.', svg(320, 198, *g),
     'm(PAC) kaç derecedir?', derece(24, 48, 64, 72), int(kenar['C'] - kenar['P']),
     'm(BAN) = 48°, m(BAP) = 24°; m(PAC) = 96° − 24° = 72°.')

# ===== 4 çevre farkı =====
AB_, AC_, BC_ = 15, 11, 12
a, b, c = (118, 20), (26, 138), (288, 138)
d = orta(b, c)
g = [cok([a, b, c]), harfler(a, b, c), cz(a, d, A, 2.4), ad(d, 'D', 0, 15), tik(b, d), tik(d, c),
     yazi(52, 72, f'{AB_} cm', 14), yazi(234, 76, f'{AC_} cm', 14)]
Bx, Cx = (0, 0), (BC_, 0)
ax = (BC_ ** 2 + AB_ ** 2 - AC_ ** 2) / (2 * BC_)
Ax = (ax, math.sqrt(AB_ ** 2 - ax ** 2))
Dx = orta(Bx, Cx)
fark = yuv(uzak(Ax, Bx) + uzak(Bx, Dx) + uzak(Dx, Ax) - (uzak(Ax, Dx) + uzak(Dx, Cx) + uzak(Cx, Ax)))
ekle('ABC üçgeninde [AD] kenarortaydır.', svg(314, 158, *g),
     'ABD üçgeninin çevresi, ADC üçgeninin çevresinden kaç santimetre fazladır?', sayilar(2, 4, 8, 13), fark,
     '[AD] ortak, |BD| = |DC|; fark 15 − 11 = 4 cm.')

# ===== 5 geniş açılı üçgende [AB]'ye ait yükseklik =====
a, b, c = (26, 156), (166, 156), (262, 30)
dd = ayak(c, a, b)
e = orta(a, b)
f = acio(c, a, b)
assert aci(a, b, c) > 90 and dd[0] > b[0]
g = [cok([a, b, c]), ad(a, 'A', -11, 6), ad(b, 'B', 2, 15), ad(c, 'C', 8, -10), cz(b, dd, KK, 1.5, True),
     cz(c, dd), cz(c, e), cz(c, f), dikisaret(dd, c, a, 10), ad(dd, 'D', 12, 6), ad(e, 'E', 0, 15), ad(f, 'F', 0, 15),
     tik(a, e, 2, A), tik(e, b, 2, A), yay(c, a, f, 34, A, 1, True), yay(c, f, b, 34, A, 1, True)]
assert e[0] + 12 < f[0]
dikler = [isim for isim, p in (('CD', dd), ('CE', e), ('CF', f), ('CB', b)) if yuv(aci(c, p, a)) == 90]
assert dikler == ['CD']
ekle('Geniş açılı ABC üçgeninde C köşesinden çizilen parçalar ve [AB]’nin uzantısı gösterilmiştir.', svg(310, 180, *g),
     '[AB] kenarına ait yükseklik hangisidir?', [('[CB]', 'CB'), ('[CE]', 'CE'), ('[CD]', 'CD'), ('[CF]', 'CF')], dikler[0],
     'Yükseklik, kenarın doğrusuna dik inen parçadır: [CD].', sirali=False)

# ===== 6 zincir kenarortay =====
BC_ = 24
a, b, c = (88, 20), (24, 138), (294, 138)
d = orta(b, c)
e = orta(b, d)
g = [cok([a, b, c]), harfler(a, b, c), cz(a, d, KK, 2), cz(a, e, KK, 2), ad(d, 'D', 0, 15), ad(e, 'E', 0, 15)]
D1 = BC_ / 2
E1 = D1 / 2
ekle(f'ABC üçgeninde [AD], [BC] kenarına; [AE] ise ABD üçgeninde [BD] kenarına ait kenarortaydır. |BC| = {BC_} cm’dir.',
     svg(316, 160, *g), '|EC| kaç santimetredir?', sayilar(6, 12, 16, 18, birim=' cm'), BC_ - E1,
     '|BD| = 12, |BE| = 6; |EC| = 24 − 6 = 18 cm.')

# ===== 7 inşa adımları =====
adimlar = {'I': 'Bulunan orta noktayı K köşesiyle birleştir.',
           'II': 'Pergeli |LM|’nin yarısından fazla açıp L ve M’den yaylar çiz.',
           'III': 'Doğrunun [LM]’yi kestiği noktayı işaretle.',
           'IV': 'Yayların kesiştiği iki noktadan bir doğru çiz.'}
onkosul = {'II': set(), 'IV': {'II'}, 'III': {'IV'}, 'I': {'III'}}


def gecerli(s):
    yap = set()
    for x in s:
        if not onkosul[x] <= yap:
            return False
        yap.add(x)
    return len(yap) == 4


sira = ['I, II, IV, III', 'II, III, IV, I', 'II, IV, III, I', 'IV, II, III, I']
ekle('KLM üçgeninde [LM] kenarına ait kenarortay pergel ve ölçüsüz cetvelle çizilecektir. Adımlar karışık verilmiştir.',
     '<div class="ifade" style="font-size:13px;font-weight:400;color:#222;text-align:left;padding:8px 10px">'
     + ''.join(f'<div><b>{i}.</b> {m}</div>' for i, m in adimlar.items()) + '</div>',
     'Doğru sıralama hangisidir?', [(s, gecerli(s.split(', '))) for s in sira], True,
     'Yaylar → doğru (orta dikme) → orta nokta → köşeyle birleştirme: II, IV, III, I.', sirali=False)

# ===== 8 park: en kısa yol (senaryo) =====
a, b, c = (196, 30), (24, 148), (292, 148)
yol = {'P': ayak(a, b, c), 'R': acio(a, b, c), 'S': orta(b, c)}
# çizim sırası: S, R, P (soldan sağa)
assert yol['S'][0] < yol['R'][0] - 12 < yol['P'][0] - 24, yol
g = [cok([a, b, c]), harfler(a, b, c)]
for i, p in yol.items():
    g += [cz(a, p, KK, 2, True), ad(p, i, 0, 15)]
g += [dikisaret(yol['P'], a, c, 9), tik(b, yol['S'], 1, A), tik(yol['S'], c, 1, A),
      yay(a, b, yol['R'], 24, A, 1, True), yay(a, yol['R'], c, 24, A, 1, True),
      cz(b, c, '#8a8f93', 5), yazi(70, 174, 'bisiklet yolu', 13)]
en_kisa = min(yol, key=lambda i: uzak(a, yol[i]))
ekle('Üçgen biçimli bir parkın A köşesindeki çeşmeden [BC] boyunca uzanan bisiklet yoluna düz bir patika yapılacaktır.',
     svg(316, 180, *g), 'Patikanın <b>en kısa</b> olması için hangisi seçilmelidir?',
     [('[AB]', 'B'), ('[AP]', 'P'), ('[AR]', 'R'), ('[AS]', 'S')], en_kisa,
     'Bir noktadan doğruya en kısa yol dik inen parçadır: yükseklik [AP].', senaryo=True, sirali=False)

# ===== 9 dik açıdan hipotenüse yükseklik =====
Bd = 38
b, c = (24, 152), (296, 152)
a = (170, 152 - math.sqrt((170 - 24) * (296 - 170)))   # şematik: B açısı ölçekli değil
h = ayak(a, b, c)
g = [cok([a, b, c]), harfler(a, b, c), cz(a, h, A, 2.4), ad(h, 'H', 0, 15), dikisaret(h, a, c, 10), dikisaret(a, b, c, 12),
     yay(b, a, c, 26, KK), aciyaz(b, a, c, f'{Bd}°', 46)]
assert abs(aci(b, a, c) - 90) < 1e-9
tepe = ucgen_aci((0, 0), (100, 0), Bd, 90 - Bd)
ayk = ayak(tepe, (0, 0), (100, 0))
ekle(f'Şekilde m(BAC) = 90°, m(ABC) = {Bd}° ve [AH], [BC] kenarına ait yüksekliktir.', svg(320, 172, *g),
     'm(BAH), m(HAC)’den kaç derece fazladır?', derece(14, 38, 52, 76),
     round(aci((0, 0), tepe, ayk) - aci(ayk, tepe, (100, 0))),
     'm(BAH) = 90° − 38° = 52°; m(HAC) = 90° − 52° = 38°; fark 14°.')

# ===== 10 tarla teli (senaryo) =====
AB_, AD_, BC_ = 40, 38, 70
a, b, c = (112, 24), (26, 150), (290, 150)
d = orta(b, c)
g = [cok([a, b, c], '#eef6dd'), cok([a, b, d], '#d9ebb3', A, 3), harfler(a, b, c), ad(d, 'D', 0, 15), tik(b, d), tik(d, c),
     yazi(46, 82, f'{AB_} m', 14), yazi(150, 100, f'{AD_} m', 14, KK, 'start'), yazi(158, 188, f'|BC| = {BC_} m', 14)]
ekle('Üçgen biçimli bir tarlada [AD] kenarortaydır. Çiftçi yalnız boyalı ABD bölümünün çevresine bir sıra tel çekecektir.',
     svg(316, 196, *g), 'Kaç metre tel gerekir?', sayilar(73, 83, 108, 113, birim=' m'), AB_ + AD_ + BC_ // 2,
     '|BD| = 35 m; 40 + 38 + 35 = 113 m.', senaryo=True)

# ===== 11 iki açıortay =====
Ad_, Bd = 70, 50
b, c = (70, 188), (250, 188)
a = ucgen_aci(b, c, 48, 80)
n, m = acio(a, b, c), acio(b, a, c)
i_ = kesisim(a, n, b, m)
g = [cok([a, b, c]), harfler(a, b, c), cz(a, n, KK, 2), cz(b, m, KK, 2), ad(n, 'N', 0, 15), ad(m, 'M', 13, -6),
     ad(i_, 'T', 12, -12), nok(i_)]
a2 = ucgen_aci((0, 0), (100, 0), Bd, 180 - Ad_ - Bd)
n2, m2 = acio(a2, (0, 0), (100, 0)), acio((0, 0), a2, (100, 0))
t2 = kesisim(a2, n2, (0, 0), m2)
ekle(f'ABC üçgeninde [AN] ve [BM] açıortayları T noktasında kesişiyor. m(BAC) = {Ad_}°, m(ABC) = {Bd}°.',
     svg(320, 206, *g), 'm(ATB) kaç derecedir?', derece(100, 120, 130, 140), round(aci(a2, t2, (0, 0))),
     'm(BAT) = 35°, m(ABT) = 25°; m(ATB) = 180° − 60° = 120°.')

# ===== 12 parktaki üç yol (senaryo) =====
AB_, BC_ = 180, 140
a, b, c = (128, 26), (24, 158), (294, 158)
d, e, f = orta(b, c), orta(a, c), orta(a, b)
G = kesisim(a, d, b, e)
g = [cok([a, b, c], '#eef6dd'), harfler(a, b, c), cz(a, d, KK, 2), cz(b, e, KK, 2), cz(c, f, A, 2.4, True),
     ad(d, 'D', 0, 15), ad(e, 'E', 12, -7), ad(f, 'F', -12, -6), nok(G, 5, A), ad(G, 'G', 6, -18)]
Ax, Bx, Cx = (30, 90), (0, 0), (BC_, 0)
Ax = (50, math.sqrt(AB_ ** 2 - 50 ** 2))
Gx = kesisim(Ax, orta(Bx, Cx), Bx, orta(Ax, Cx))
Fx, Dx = kesisim(Cx, Gx, Ax, Bx), kesisim(Ax, Gx, Bx, Cx)
ekle(f'Üçgen parkta iki yol, köşelerden karşı kenarların orta noktalarına ([AD], [BE]) gider ve G’de kesişir. Üçüncü yol C’den '
     f'G’den geçerek F’ye uzanacaktır. |AB| = {AB_} m, |BC| = {BC_} m.', svg(316, 182, *g), '|AF| + |BD| kaç metredir?',
     sayilar(90, 140, 160, 250, birim=' m'), round(uzak(Ax, Fx) + uzak(Bx, Dx)),
     'G ağırlık merkezidir, [CF] de kenarortaydır: 90 + 70 = 160 m.', senaryo=True)

# ===== 13 kareli zeminde ağırlık merkezi =====
h_ = 26
A_, B_, C_ = (2, 8), (0, 0), (10, 4)


def g8(p):
    return (x0 + p[0] * 22, y0 + (8 - p[1]) * 22)


izg = ''.join(cz(g8((i, 0)), g8((i, 8)), '#b4d3d9', 1) for i in range(11)) + ''.join(cz(g8((0, j)), g8((10, j)), '#b4d3d9', 1) for j in range(9))
adaylar = {'P': (3, 4), 'R': (4, 3), 'S': (4, 4), 'T': (5, 4)}
g = [izg, cok([g8(A_), g8(B_), g8(C_)], 'none'), harfler(g8(A_), g8(B_), g8(C_))]
for i, p in adaylar.items():
    dx, dy = {'P': (-10, -8), 'R': (0, 13), 'S': (3, -11), 'T': (10, -8)}[i]
    g += [nok(g8(p), 4, A), ad(g8(p), i, dx, dy, 13, A)]
gm = kesisim(A_, orta(B_, C_), B_, orta(A_, C_))
merkez = [i for i, p in adaylar.items() if (yuv(gm[0]), yuv(gm[1])) == p]
ekle('Birim kareli zeminde ABC üçgeni ve dört nokta verilmiştir.', svg(282, 208, *g),
     'Bu üçgenin ağırlık merkezi hangi noktadır?', [(i, i) for i in adaylar], merkez[0],
     'B’den sayarsak [BC]’nin ortası 5 sağda 2 yukarıda, [AC]’ninki 6 sağda 6 yukarıdadır. A’dan ve B’den çizilen kenarortaylar S’de kesişir.', sirali=False)

# ===== 14 çatı makası (senaryo) =====
tep = 124
a, b, c = (160, 26), (22, 118), (298, 118)
d = orta(b, c)
g = [cok([a, b, c], '#f6ead2', A, 3), harfler(a, b, c), cz(a, d, KK, 3), ad(d, 'D', 0, 15), tik(b, d, 2), tik(d, c, 2), tik(a, b), tik(a, c),
     yay(a, b, c, 20, KK), yazi(160, 16 + 62, f'{tep}°', 13, KK, 'middle')]
g[-1] = yazi(184, 76, f'{tep}°', 13)
yr = (180 - tep) / 2
a2 = ucgen_aci((0, 0), (100, 0), yr, yr)
assert round(aci((0, 0), a2, (100, 0))) == tep
ekle(f'Bir çatı makasında |AB| = |AC| ve m(BAC) = {tep}° dir. Usta, tepeden tabanın tam ortasına [AD] dikmesini takacaktır.',
     svg(320, 142, *g), 'm(ABD) kaç derecedir?', derece(28, 34, 56, 62),
     round(180 - aci(a2, (50, 0), (0, 0)) - aci((0, 0), a2, (50, 0))),
     '[AD] açıortay ve yüksekliktir: m(BAD) = 62°, m(ABD) = 90° − 62° = 28°.', senaryo=True)

# ===== 15 üç levha: dışarıda kalan yükseklikler (senaryo) =====
levha = {'K': (50, 60, 70), 'L': (90, 45, 45), 'M': (120, 30, 30)}
g = []
for j, (i, acilar) in enumerate(levha.items()):
    x = 6 + j * 106
    g.append(f'<rect x="{x}" y="8" width="98" height="104" rx="9" fill="{DOLGU}" stroke="{KK}" stroke-width="1.6"/>')
    g += [yazi(x + 49, 29, i + ' levhası', 13, A)] + [yazi(x + 49, 53 + 20 * t, f'{v}°', 15) for t, v in enumerate(acilar)]
    assert sum(acilar) == 180


def disarida(acilar):
    B, C = acilar[1], acilar[2]
    u = [ucgen_aci((0, 0), (100, 0), B, C) if B != 90 else (0, -100), (0, 0), (100, 0)]
    say = 0
    for q in range(3):
        v, p, r = u[q], u[(q + 1) % 3], u[(q + 2) % 3]
        f_ = ayak(v, p, r)
        t = ((f_[0] - p[0]) * (r[0] - p[0]) + (f_[1] - p[1]) * (r[1] - p[1])) / uzak(p, r) ** 2
        say += t < -1e-9 or t > 1 + 1e-9
    return say


ekle('Bir atölyede açı ölçüleri verilen üç üçgen levhanın her birinde üç yükseklik de çizilecektir.', svg(322, 120, *g),
     'Toplam kaç yükseklik, levhanın <b>dışına</b> taşar?', sayilar(1, 2, 3, 4), sum(disarida(v) for v in levha.values()),
     'Yalnız geniş açılı M’de iki yükseklik dışarıdadır; dik üçgende dışarı taşan yoktur.', senaryo=True)

# ===== 16 ikizkenarda taban yarısı ve çevreden eş kenar =====
cevre, bh = 40, 7
a, b, c = (160, 22), (100, 150), (220, 150)   # şematik
h = orta(b, c)
g = [cok([a, b, c]), harfler(a, b, c), cz(a, h, A, 2.4), ad(h, 'H', 0, 15), dikisaret(h, a, c, 10), tik(a, b), tik(a, c),
     yazi(125, 174, f'{bh} cm', 14)]
ekle(f'Çevresi {cevre} cm olan ABC üçgeninde |AB| = |AC|, [AH] ise [BC] kenarına ait yüksekliktir. |BH| = {bh} cm’dir.',
     svg(320, 180, *g), '|AB| kaç santimetredir?', sayilar(13, 16.5, 26, 33, birim=' cm'), (cevre - 2 * bh) / 2,
     '[AH] kenarortaydır da: |BC| = 14 cm; |AB| = (40 − 14) ÷ 2 = 13 cm.')

# ===== 17 her zaman doğru olmayan =====
a, b, c = (160, 22), (84, 140), (236, 140)
d = orta(b, c)
g = [cok([a, b, c]), harfler(a, b, c), cz(a, d, A, 2.4), ad(d, 'D', 0, 15), dikisaret(d, a, c, 10), tik(a, b), tik(a, c)]
ornekler = []
for yuk in (30, 90, 200):   # farklı ikizkenar üçgenler
    P0, P1, P2 = (0, yuk), (-50, 0), (50, 0)
    H = ayak(P0, P1, P2)
    ornekler.append([yuv(uzak(P1, H)) == yuv(uzak(H, P2)), yuv(aci(P1, P0, H)) == yuv(aci(H, P0, P2)),
                     yuv(aci(P0, H, P1)) == 90, yuv(uzak(P0, H)) == yuv(uzak(P1, P2))])
hep = [all(o[i] for o in ornekler) for i in range(4)]
ifade = ['|BD| = |DC|', 'm(BAD) = m(DAC)', '[AD] ⊥ [BC]', '|AD| = |BC|']
ekle('|AB| = |AC| olan ABC üçgeninde [AD], [BC] kenarına ait yüksekliktir.', svg(320, 164, *g),
     'Aşağıdakilerden hangisi her zaman doğru <b>değildir</b>?', list(zip(ifade, hep)), False,
     'İkizkenar üçgen basık ya da sivri olabilir; yükseklik tabana eşit olmak zorunda değildir.', sirali=False)

# ===== 18 yükseklik ile açıortay =====
Bd, Cd = 70, 30
b, c = (30, 160), (296, 160)
a = ucgen_aci(b, c, 62, 36)
h, n = ayak(a, b, c), acio(a, b, c)
assert n[0] - h[0] > 22, (h, n)
g = [cok([a, b, c]), harfler(a, b, c), cz(a, h, KK, 2), cz(a, n, A, 2), ad(h, 'H', -3, 15), ad(n, 'N', 3, 15),
     dikisaret(h, a, b, 9), yay(b, a, c, 22), aciyaz(b, a, c, f'{Bd}°', 40), yay(c, a, b, 28), aciyaz(c, a, b, f'{Cd}°', 48)]
a2 = ucgen_aci((0, 0), (100, 0), Bd, Cd)
ekle(f'ABC üçgeninde [AH] yükseklik, [AN] açıortaydır. m(ABC) = {Bd}°, m(ACB) = {Cd}°.', svg(320, 178, *g),
     'm(HAN) kaç derecedir?', derece(10, 20, 30, 40),
     round(aci(ayak(a2, (0, 0), (100, 0)), a2, acio(a2, (0, 0), (100, 0)))),
     'm(A) = 80°, m(BAN) = 40°, m(BAH) = 20°; fark 20°.')

# ===== 19 eşkenar uyarı levhası (senaryo) =====
ken, cub = 90, 78
a, b, c = (150, 18), (66, 163.5), (234, 163.5)
d = orta(b, c)
g = [cok([a, b, c], '#fff', A, 7), cok([a, b, d], '#ffe6a8', 'none', 0), cok([a, b, c], 'none', A, 3), harfler(a, b, c),
     cz(a, d, KK, 3), ad(d, 'D', 0, 17), yazi(92, 88, f'{ken} cm', 14, KK, 'end'), yazi(157, 126, f'{cub} cm', 14, KK, 'start')]
ekle(f'Kenarı {ken} cm olan eşkenar üçgen biçimli levhaya, A açısının açıortayı boyunca {cub} cm’lik [AD] çubuğu takılmıştır.',
     svg(300, 190, *g), 'ABD üçgeninin çevresi kaç santimetredir?', sayilar(213, 258, 303, 348, birim=' cm'), ken + ken // 2 + cub,
     'Eşkenar üçgende açıortay kenarortaydır: |BD| = 45; 90 + 45 + 78 = 213 cm.', senaryo=True)

# ===== 20 eşkenar: üç farklı parça =====
cevre = 42
a, b, c = (160, 22), (80, 160.6), (240, 160.6)
d, e, f = orta(b, c), orta(a, c), orta(a, b)
g = [cok([a, b, c]), harfler(a, b, c), cz(a, d, KK, 2), cz(b, e, KK, 2), cz(c, f, KK, 2),
     ad(d, 'D', 0, 15), ad(e, 'E', 12, -7), ad(f, 'F', -12, -7)]
s_ = cevre / 3
P0, P1, P2 = (s_ / 2, s_ * math.sqrt(3) / 2), (0, 0), (s_, 0)
top_ = uzak(P1, ayak(P0, P1, P2)) + uzak(P0, acio(P1, P0, P2)[:2]) + uzak(P0, orta(P0, P1))
ekle(f'Çevresi {cevre} cm olan eşkenar ABC üçgeninde [AD] yükseklik, [BE] açıortay, [CF] kenarortaydır.',
     svg(320, 184, *g), '|BD| + |AE| + |AF| kaç santimetredir?', sayilar(14, 18, 21, 28, birim=' cm'), round(top_),
     'Kenar 14 cm; D, E, F orta noktadır: 7 + 7 + 7 = 21 cm.')

# ---------- denetim ----------
assert len(SORU) == 20
senaryolu = [i for i, z in enumerate(SORU, 1) if z['senaryo']]
anahtar = ''.join(z['harf'] for z in SORU)
print(anahtar, 'senaryolu:', senaryolu, Counter(anahtar))
assert 6 <= len(senaryolu) <= 7, senaryolu
assert Counter(anahtar) == Counter(A=5, B=5, C=5, D=5), Counter(anahtar)
assert not any(anahtar[i] == anahtar[i + 1] == anahtar[i + 2] for i in range(18)), anahtar

IKI = (7, 17)
# sayfa -> (sol sütun, sağ sütun); 3 sorulu sütunlarda şekiller biraz küçülür
SAYFA = [((1, 2), (3, 4)), ((5, 6, 7), (8, 9, 10)), ((11, 12, 13), (14, 15, 16)), ((17, 18), (19, 20))]
# ---------- sayfa ----------
def kucult(svg_, o):
    return re.sub(r'width="(\d+)" height="(\d+)"(?=><)', lambda m: f'width="{int(m[1]) * o:.0f}" height="{int(m[2]) * o:.0f}"', svg_, count=1)


def soru(n, z, o=1):
    k = 2 if n in IKI else 4
    return (f'<div class="soru"><span class="no">{n}</span><p>{z["metin"]}</p>{kucult(z["sekil"], o)}<p>{z["sor"]}</p>'
            f'<div class="siklar" style="grid-template-columns:repeat({k},1fr)">'
            + ''.join(f'<div class="sik"><b>{h})</b> {o}</div>' for h, o in zip('ABCD', z['sik'])) + '</div></div>')


assert [n for p_ in SAYFA for c in p_ for n in c] == list(range(1, 21))


def sutun(c, son):
    o = {(11, 12, 13): .76, (8, 9, 10): .82, (14, 15, 16): .93}.get(c, .85) if len(c) == 3 else 1
    alan = '<div class="alan"><span>İşlem alanın</span></div>' if son else ''
    return '<div class="sutun">' + ''.join(soru(n, SORU[n - 1], o) for n in c) + alan + '</div>'


sayfalar = ['<div class="sayfa">' + '<div class="sorular">' + ''.join(sutun(c, i == len(SAYFA) - 1) for c in p_) + '</div></div>'
            for i, p_ in enumerate(SAYFA)]
tablo = ('<table class="anahtar">' + ''.join(
    '<tr>' + ''.join(f'<th>{i + j + 1}</th>' for j in range(10)) + '</tr><tr>'
    + ''.join(f'<td>{SORU[i + j]["harf"]}</td>' for j in range(10)) + '</tr>' for i in (0, 10)) + '</table>')
cozumler = ''.join(f'<div class="cozum"><b>{i}.</b> {z["cozum"]}</div>' for i, z in enumerate(SORU, 1))

CSS = TEMALAR['lgs'] + '''
.serit{background:var(--mz1);border-left-color:var(--mavi)}
.sayfa{height:962px;display:flex;flex-direction:column}
.sayfa+.sayfa{break-before:page}
.sayfa>*{flex:none}
.sayfa>.sorular{flex:1 1 0;min-height:0;display:grid;grid-template-columns:1fr 1fr;column-gap:27px;columns:auto;font-size:13.5px;line-height:1.45;height:auto}
.sutun{display:flex;flex-direction:column;gap:14px;justify-content:space-between;min-height:0}
.sutun+.sutun{border-left:1px solid #c4e3e8;padding-left:13px;margin-left:-14px}
.alan{flex:1;margin-top:6px;border:1px dashed #9fc9d1;border-radius:10px;background:#fff radial-gradient(#b4d3d9 1px,transparent 1.2px) 0 0/18px 18px}
.alan span{background:#fff;padding:2px 8px;border-radius:10px;font-size:12px;color:#5f7378}
.soru{margin:0;padding-bottom:4px;flex:none}.soru p{margin:0 0 6px}
.soru svg{display:block;margin:6px auto 9px}
.siklar{margin-top:8px;gap:8px 6px;font-size:14.5px}
.sik{white-space:nowrap}
.us{white-space:nowrap}
sup{font-size:.74em}
.ifade{text-align:center;font-size:19px;font-weight:700;color:var(--lacivert);background:var(--mz1);border:1px solid var(--kenar);border-radius:9px;padding:13px 6px;margin:6px 0 9px}
.anahtar{width:calc(100% - 2px)!important}.anahtar th,.anahtar td{border-color:#8fc6cf}
.cozumler{font-size:12.8px;line-height:19px}.cozum{margin-bottom:9px}
body>.serit,body>.bolum,.baslik-kutusu{margin-right:2px}
'''
bas = ('<div class="baslik-kutusu"><img class="logo-tam" src="../logo-tam.png" alt="mustafaktoriyel"><div><h1>7. Sınıf Matematik<br>'
     'Üçgenin Elemanları – Test</h1><div class="alt">Kenarortay&nbsp;• Açıortay&nbsp;• Yükseklik&nbsp;• '
     'Ağırlık merkezi&nbsp;• İkizkenar, eşkenar&nbsp;• İnşa</div></div></div>'
     '<div class="bilgi"><span class="a">Adı Soyadı:</span><span class="b">Sınıf:</span><span class="c">No:</span><span class="d">Süre: 40 dk</span></div>'
     '<div class="serit">Bu test <b>20 sorudan</b> oluşmaktadır. Her sorunun yalnızca bir doğru cevabı vardır. '
     '<b>Şekiller ölçekli değildir.</b> Önce konu özetini gözden geçirmen önerilir.</div>'
     
       f'<div class="bolum">ÜÇGENİN YARDIMCI ELEMANLARI <span class="t">(Sorular 1–20)</span></div>')
sayfalar[0] = sayfalar[0].replace('<div class="sayfa">', '<div class="sayfa">' + bas, 1)
govde = ''.join(sayfalar)
H = ('<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8">'
     '<meta name="ust-yazi" content="7. Sınıf Matematik • Kenarortay, Açıortay, Yükseklik"><meta name="tema" content="lgs">'
     f'<meta name="qr" content="https://pdf.mustafaktoriyel.com/k/{PID}/">'
     f'<link rel="stylesheet" href="../sablon.css"><title>Üçgenin Elemanları – Yeni Nesil Test</title><style>{CSS}</style></head><body>'
     + govde
     + f'<div style="break-before:page"></div><div class="bolum">CEVAP ANAHTARI</div>{tablo}'
     f'<div class="bolum">KISA ÇÖZÜMLER</div><div class="cozumler">{cozumler}</div></body></html>')
with open(os.path.join(D, 'test.html'), 'w', encoding='utf-8') as f:
    f.write(H)
print(anahtar, 'senaryolu:', senaryolu)
