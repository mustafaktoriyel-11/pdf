"""5. Sınıf Geometrik Şekiller konu özeti (10 kutu, 10 sayfa). Kullanım: python3 uret.py  ->  konu-ozeti.html"""
import os, sys, math
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.dont_write_bytecode = True
from ayt_ozet import *

PID = '5-sinif-geometrik-sekiller-konu-ozeti'
K, KK, KA, A, AA, KOYU, SOLUK = '#007A91', '#00525F', '#c9ecf1', '#a86400', '#ffe6a8', '#222', '#5f7378'
MOR, MA = '#7b3fa0', '#ecdcf4'


# ---------- yazım ----------
def dg(m):
    """doğru gösterimi: üstünde çift yönlü ok."""
    return f'<span class="dg">{m}</span>'


def sapka(m):
    """açı gösterimi: köşe harfinin üstünde şapka."""
    return f'{m[0]}<span class="sp">{m[1]}</span>{m[2]}'


STIL = ('<style>.dg{display:inline-block;position:relative}.dg::before{content:"↔";position:absolute;left:0;right:0;top:-.68em;text-align:center;font-size:.85em;line-height:1}'
        '.sp{display:inline-block;position:relative;margin-top:2px}.sp::before{content:"^";position:absolute;left:0;right:0;top:-.55em;text-align:center;font-size:.95em;line-height:1}</style>')


def hata(durum, yanlis, dogru, neden):
    SAYAC[0] = 0
    return (f'<div class="hata"><b class="et">Sık hata</b><div class="d">{durum}<br><span style="font-size:12px;color:#6b4a00">{neden}</span></div>'
            f'<div class="s">{YOK} {yanlis}</div><div class="s">{VAR} {dogru}</div></div>')


SAYAC = [0]


def dene(soru, cevap):
    SAYAC[0] += 1
    return (f'<div style="display:flex;align-items:center;gap:10px;padding:3px 12px;border-top:1px solid var(--kenar);font-size:13.5px">'
            f'<b style="color:{K}">Sen dene {SAYAC[0]}</b><span style="flex:1">{soru}</span>'
            f'<span style="display:inline-block;transform:rotate(180deg);font-size:11px;color:{SOLUK}">Cevap: {cevap}</span></div>'
            f'<div style="flex:1;min-height:34px;display:flex;flex-direction:column;margin:0 12px 7px;border:1px dashed #9fc9d1;border-radius:10px;'
            f'background:#fff radial-gradient(#b4d3d9 1px,transparent 1.2px) 0 0/18px 18px"><span style="align-self:flex-start;background:#fff;padding:1px 8px;border-radius:10px;font-size:11.5px;color:{SOLUK}">İşlem alanın</span></div>')


def not_(m):
    return f'<div class="kural" style="font-size:13px">{m}</div>'


# ---------- SVG ----------
def svg(w, h, *g):
    assert w <= 670
    return f'<svg class="graf" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{"".join(g)}</svg>'


def yazi(x, y, m, renk=KK, boy=15, hiza='middle'):
    return (f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{hiza}" font-family="DejaVu Sans" font-size="{boy}" '
            f'font-weight="700" fill="{renk}">{m}</text>')


def cz(a, b, c, d, renk=KOYU, kal=2.4, kesik=False):
    ek = ' stroke-dasharray="6 5"' if kesik else ''
    return f'<line x1="{a:.1f}" y1="{b:.1f}" x2="{c:.1f}" y2="{d:.1f}" stroke="{renk}" stroke-width="{kal}" stroke-linecap="round"{ek}/>'


def daire(x, y, r, dolgu=KOYU, renk=None, kal=1.6):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{dolgu}" stroke="{renk or dolgu}" stroke-width="{kal}"/>'


def cok(ps, dolgu=KA, renk=KK, kal=2.4):
    return (f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in ps)}" fill="{dolgu}" stroke="{renk}" '
            f'stroke-width="{kal}" stroke-linejoin="round"/>')


def dik(x, y, w, h, dolgu='#fff', renk=KK, kal=1.6, rx=0):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{dolgu}" stroke="{renk}" stroke-width="{kal}"/>'


def yon(cx, cy, r, a):
    """a: derece, saat yönünün tersine (yukarı artar)."""
    return cx + r * math.cos(math.radians(a)), cy - r * math.sin(math.radians(a))


def ok(x, y, a, renk=KOYU, b=11):
    p = yon(x, y, b, a + 155), yon(x, y, b, a - 155)
    return f'<path d="M{x:.1f} {y:.1f}L{p[0][0]:.1f} {p[0][1]:.1f}L{p[1][0]:.1f} {p[1][1]:.1f}Z" fill="{renk}"/>'


def dilim(cx, cy, r, a1, a2, dolgu=KA, renk=K):
    """a1'den a2'ye (saat yönü tersine) açı dilimi."""
    p, q = yon(cx, cy, r, a1), yon(cx, cy, r, a2)
    buyuk = 1 if a2 - a1 > 180 else 0
    return (f'<path d="M{cx:.1f} {cy:.1f}L{p[0]:.1f} {p[1]:.1f}A{r} {r} 0 {buyuk} 0 {q[0]:.1f} {q[1]:.1f}Z" '
            f'fill="{dolgu}" stroke="{renk}" stroke-width="1.6"/>')


def dikisaret(x, y, a1, b=14, renk=KK):
    p, r = yon(x, y, b, a1), yon(x, y, b, a1 + 90)
    q = (p[0] + r[0] - x, p[1] + r[1] - y)
    return f'<path d="M{p[0]:.1f} {p[1]:.1f}L{q[0]:.1f} {q[1]:.1f}L{r[0]:.1f} {r[1]:.1f}" fill="none" stroke="{renk}" stroke-width="1.8"/>'


def etiket_aci(cx, cy, r, a1, a2, m, renk=KK, boy=16):
    x, y = yon(cx, cy, r, (a1 + a2) / 2)
    return yazi(x, y + boy * .36, m, renk, boy)


def derece(a, b, c):
    """b köşesindeki açı (noktalardan)."""
    u = (a[0] - b[0], a[1] - b[1]); v = (c[0] - b[0], c[1] - b[1])
    return math.degrees(math.acos((u[0] * v[0] + u[1] * v[1]) / math.hypot(*u) / math.hypot(*v)))


# ================= 1. Nokta, doğru, ışın, doğru parçası =================
def satir1():
    g = []
    X1, X2 = 170, 450
    def baslik(y, ad, gos, ornek_):
        g.append(dik(6, y - 24, 648, 56, '#fff', '#c4e3e8', 1.4, 10))
        g.append(yazi(20, y - 1, ad, KK, 16, 'start'))
        g.append(yazi(20, y + 21, ornek_, SOLUK, 12, 'start'))
        g.append(dik(520, y - 17, 122, 42, '#ecf9fb', '#b4dde4', 1.2, 8))
        g.append(gos)
    # nokta
    y = 30
    baslik(y, 'Nokta', yazi(581, y + 10, 'A noktası', K, 15), 'iğne ucu')
    g.append(daire(310, y + 6, 6) + yazi(310, y - 7, 'A', KK, 16))
    # doğru
    y = 94
    baslik(y, 'Doğru', yazi(581, y + 16, 'AB', K, 18) + cz(568, y - 6, 594, y - 6, K, 1.6) + ok(597, y - 6, 0, K, 8) + ok(565, y - 6, 180, K, 8), 'iki yöne uzar')
    g.append(cz(X1, y + 8, X2, y + 8, K, 3) + ok(X2 + 10, y + 8, 0, K, 14) + ok(X1 - 10, y + 8, 180, K, 14))
    for x, h in ((250, 'A'), (370, 'B')):
        g.append(daire(x, y + 8, 5) + yazi(x, y - 5, h))
    # ışın
    y = 158
    baslik(y, 'Işın', yazi(581, y + 12, '[AB', K, 18), 'el feneri ışığı')
    g.append(f'<path d="M{X1+4} {y+8}l48 -18v36z" fill="{AA}" stroke="none"/>')
    g.append(dik(X1 - 38, y - 2, 30, 20, '#8fb9c2', KK, 1.6, 4) + cok([(X1 - 8, y - 2), (X1 + 4, y - 9), (X1 + 4, y + 25), (X1 - 8, y + 18)], '#c9ecf1', KK, 1.6))
    g.append(cz(250, y + 8, X2, y + 8, K, 3) + ok(X2 + 10, y + 8, 0, K, 14) + daire(250, y + 8, 6))
    g.append(yazi(250, y - 5, 'A') + daire(370, y + 8, 5) + yazi(370, y - 5, 'B'))
    # doğru parçası
    y = 222
    baslik(y, 'Doğru parçası', yazi(581, y + 12, '[AB]', K, 18), 'cetvelle ölçülür')
    g.append(dik(238, y + 11, 144, 17, AA, A, 1.4, 3))
    for i in range(7):
        g.append(cz(250 + i * 20, y + 11, 250 + i * 20, y + 18, A, 1.3) + yazi(250 + i * 20, y + 27, str(i), A, 9))
    g.append(cz(250, y + 6, 370, y + 6, K, 3.4) + daire(250, y + 6, 5.5) + daire(370, y + 6, 5.5))
    g.append(yazi(236, y + 3, 'A') + yazi(384, y + 3, 'B'))
    return ''.join(g)


S1 = svg(660, 258, satir1())
import itertools
assert len(list(itertools.combinations('KLM', 2))) == 3
B1 = kutu(1, 'Nokta, Doğru, Işın, Doğru Parçası',
    'Nokta yer belirtir; doğru iki yöne, ışın tek yöne sonsuza uzar; doğru parçasının iki ucu vardır.',
    STIL + S1,
    ornek(1, 'K, L ve M aynı doğru üzerinde. Uçları bu noktalar olan kaç doğru parçası vardır?', ['[KL], [LM], [KM]'], '3 tane'),
    ornek(2, f'[KL gösterimi neyi anlatır? Hangi noktadan başlar?', ['Bir ucu var, öbür tarafı uzar.'], 'K’den başlayan ışın'),
    dene('[PR] gösterimi neyi anlatır?', 'doğru parçası') + dene('Bir noktadan kaç doğru geçer?', 'sonsuz sayıda')
    + dene('Farklı iki noktadan kaç doğru geçer?', 'yalnız 1')
    + hata('[AB ve [BA aynı ışın mıdır?', 'Aynıdır', 'Farklıdır', '[AB, A’dan başlar; [BA ise B’den başlar.'))


# ================= 2. Doğruların durumları ve dikme =================
def durum():
    g = []
    for i, (ad, alt) in enumerate((('Paralel (a ∥ b)', 'ortak nokta yok'), ('Kesişen', '1 ortak nokta'), ('Çakışık', 'bütün noktalar ortak'))):
        x = 6 + i * 218
        g.append(dik(x, 4, 210, 132, '#fff', '#c4e3e8', 1.4, 10) + yazi(x + 105, 25, ad, KK, 15) + yazi(x + 105, 126, alt, SOLUK, 12.5))
    g.append(cz(30, 58, 196, 58, K, 3.4) + cz(30, 96, 196, 96, A, 3.4) + yazi(202, 54, 'a', K, 15, 'end') + yazi(202, 92, 'b', A, 15, 'end'))
    g.append(cz(250, 46, 414, 106, K, 3.4) + cz(250, 104, 414, 50, A, 3.4))
    # kesişme noktası
    t = (104 - 46) / ((106 - 46) / 164 + (104 - 50) / 164)
    g.append(daire(250 + t, 46 + t * 60 / 164, 6))
    g.append(cz(462, 78, 628, 78, A, 9) + cz(462, 78, 628, 78, K, 3.4) + yazi(472, 66, 'c', K) + yazi(612, 100, 'd', A))
    return ''.join(g)


def dikme():
    g = [dik(6, 4, 648, 176, '#fbfeff', '#c4e3e8', 1.4, 10)]
    taban = 146
    hx, px, py = 250, 250, 40
    # gönye: dik kenarı dikme boyunca, öbür kenarı doğru üzerinde
    g.append(cok([(hx, taban), (hx, 52), (hx + 150, taban)], AA, A, 2))
    g.append(cok([(hx + 22, taban - 20), (hx + 22, 92), (hx + 78, taban - 20)], '#fbfeff', A, 1.4))
    g.append(cz(40, taban, 450, taban, K, 3.4) + ok(460, taban, 0, K, 14) + ok(30, taban, 180, K, 14) + yazi(70, taban - 9, 'd', K, 17))
    g.append(cz(px, py, hx, taban, KOYU, 3.4) + daire(px, py, 6) + yazi(px - 16, py + 5, 'P', KK, 17))
    g.append(dikisaret(hx, taban, 0, 17, KOYU) + yazi(hx - 10, taban + 22, 'H', KK, 16))
    for qx in (130, 370):
        g.append(cz(px, py, qx, taban, SOLUK, 1.8, True))
    g.append(yazi(118, 96, 'dik değil', SOLUK, 12.5))
    g.append(yazi(472, 46, 'Gönyenin dik köşesiyle', KK, 13, 'start') + yazi(472, 67, 'P’den d’ye dikme:', KK, 14, 'start')
             + yazi(472, 96, '[PH] ⊥ d', K, 19, 'start') + yazi(472, 126, 'Böyle yalnız', A, 14, 'start') + yazi(472, 146, '1 dikme çizilir.', A, 14, 'start'))
    return ''.join(g)


S2 = svg(660, 140, durum())
S2b = svg(660, 184, dikme())
B2 = kutu(2, 'Doğruların Durumları ve Dikme',
    'İki doğru paralel, kesişen ya da çakışık olur; dik (90°) kesişen doğrulara dik doğrular denir.',
    S2 + S2b,
    ornek(1, 'Düz giden tren yolunun iki rayı nasıl iki doğruya benzer?', ['Aralarındaki uzaklık hep aynıdır.'], 'Paralel'),
    ornek(2, 'd doğrusunun dışındaki M noktasından d’ye kaç dikme çizilir?', ['Gönyeyi d’ye yasla, M’ye kaydır.'], '1 tane'),
    dene('Yalnız bir ortak noktası olan iki doğruya ne denir?', 'kesişen') + dene('Dik kesişen iki doğru arasındaki açı kaç derecedir?', '90°')
    + dene('Paralel iki doğrunun kaç ortak noktası vardır?', '0')
    + hata('Kâğıtta uçları birbirine değmeyen iki doğru', 'Kesin paraleldir', 'Kesişebilirler', 'Doğrular sonsuza uzar; uzayınca kesişebilirler.'))


# ================= 3. Çember ve daire =================
def cember():
    g = []
    cx, cy, r = 130, 130, 92
    g.append(daire(cx, cy, r, 'none', K, 5))
    a = yon(cx, cy, r, 200); b = yon(cx, cy, r, 20); c = yon(cx, cy, r, 105)
    g.append(cz(*a, *b, A, 3.4) + cz(cx, cy, *c, KOYU, 3.4) + daire(cx, cy, 6) + daire(*a, 5) + daire(*b, 5) + daire(*c, 5))
    g.append(yazi(cx + 36, cy + 27, 'O (merkez)', KK, 14))
    g.append(yazi(cx + 4, cy - 46, 'yarıçap', KOYU, 14, 'start'))
    g.append(yazi(cx - 40, cy + 54, 'çap', A, 16))
    g.append(yazi(cx, 252, 'Çember: yalnız kenar', K, 15))
    g.append(daire(360, cy, r, KA, K, 5) + daire(360, cy, 6) + yazi(360, cy + 24, 'O', KK, 15) + yazi(360, 252, 'Daire: kenar + içi', K, 15))
    # pergel
    mx, ty = 555, cy + 34
    g.append(daire(mx - 30, ty, 62, 'none', '#9fc9d1', 2))
    ux, ic = mx - 30, ty
    kx = ux + 62
    tepe = (ux + 31, ty - 118)
    g.append(cz(*tepe, ux, ty, KK, 6) + cz(*tepe, kx, ty, KK, 6) + daire(*tepe, 11, AA, KK, 2.4) + cz(tepe[0], tepe[1] - 11, tepe[0], tepe[1] - 34, KK, 7))
    g.append(cz(ux, ty, kx, ty, A, 2.4, True) + daire(ux, ty, 5) + daire(kx, ty, 5, A) + yazi(ux + 31, ty + 82, 'açıklık = yarıçap', A, 13))
    g.append(yazi(525, 267, 'Pergelle çizim', K, 15))
    return ''.join(g)


S3 = svg(660, 270, cember())
assert 2 * 30 == 60 and 2 * 4 == 8 and 14 / 2 == 7
B3 = kutu(3, 'Çember ve Daire', 'Çemberin her noktası merkeze eşit uzaklıktadır; çap, yarıçapın 2 katıdır.',
    S3 + not_('Çap, merkezden geçer ve çemberin iki noktasını birleştirir.'),
    ornek(1, 'Bisiklet tekerinin merkezinden kenarına uzanan tel 30 cm. Çap kaç cm?', ['2 × 30'], '60 cm'),
    ornek(2, 'Pergeli 4 cm açtın. Çizdiğin çemberin çapı kaç cm olur?', ['Açıklık yarıçaptır: 2 × 4'], '8 cm'),
    dene('Çapı 14 cm olan çemberin yarıçapı kaç cm’dir?', '7 cm') + dene('Yarıçapı 9 cm olan dairenin çapı kaç cm’dir?', '18 cm')
    + dene('Parmaktaki ince yüzük çembere mi, daireye mi benzer?', 'çembere')
    + hata('Yarıçapı 6 cm olan çemberin çapı', '3 cm', '12 cm', 'Çap iki yarıçap uzunluğundadır; bölme değil, çarpma yapılır.'))


# ================= 4. Açı ve açıölçer =================
def acioler(cx, cy, r, a):
    g = [f'<path d="M{cx-r-14} {cy+16}V{cy}A{r+14} {r+14} 0 0 1 {cx+r+14} {cy}V{cy+16}Z" fill="#eef9fb" stroke="{KK}" stroke-width="2"/>']
    g.append(dilim(cx, cy, 56, 0, a, AA, A))
    for t in range(0, 181, 5):
        u = 12 if t % 10 == 0 else 7
        g.append(cz(*yon(cx, cy, r + 14, t), *yon(cx, cy, r + 14 - u, t), KK, 1.2))
    sayilar, HALE = [], '<text stroke="#eef9fb" stroke-width="5" paint-order="stroke" '
    for t in range(0, 181, 30):
        d1 = yon(cx, cy, r - 12, t); d2 = yon(cx, cy, r - 36, t)
        dy = -5 if t in (0, 180) else 5
        sayilar.append(yazi(d1[0], d1[1] + dy, str(180 - t), SOLUK, 12.5).replace('<text ', HALE))
        sayilar.append(yazi(d2[0], d2[1] + dy, str(t), K, 14).replace('<text ', HALE))
    # kollar
    s = yon(cx, cy, r + 46, 0); u = yon(cx, cy, r + 46, a)
    g.append(cz(cx, cy, *s, KOYU, 3.4) + ok(*s, 0, KOYU, 14) + cz(cx, cy, *u, KOYU, 3.4) + ok(*u, a, KOYU, 14))
    g += sayilar
    g.append(daire(cx, cy, 6) + yazi(cx - 2, cy + 36, 'B (köşe)', KK, 14))
    g.append(yazi(s[0] - 4, cy + 26, 'C', KK, 17) + yazi(u[0] + 20, u[1] + 6, 'A', KK, 17))
    g.append(etiket_aci(cx, cy, 36, 0, a, f'{a}°', A, 15))
    return ''.join(g)


S4 = svg(660, 274, acioler(280, 226, 176, 60),
         yazi(492, 60, '1. Merkez köşeye', KK, 14, 'start'), yazi(492, 92, '2. Bir kol 0’a', KK, 14, 'start'),
         yazi(492, 124, '3. O 0’dan başlayan', KK, 14, 'start'), yazi(510, 144, 'sayıları oku', KK, 14, 'start'))
B4 = kutu(4, 'Açı ve Açıölçer',
    'Açı, başlangıç noktası aynı iki ışının oluşturduğu şekildir; açıölçerle derece (°) olarak ölçülür.',
    S4 + not_(f'{sapka("ABC")} : köşe ortadaki harftir (B); [BA ve [BC kollardır. Ölçüsü: m({sapka("ABC")}) = 60°'),
    ornek(1, f'{sapka("KLM")} açısının köşesi ve kolları hangileridir?', ['Ortadaki harf köşedir.'], 'Köşe L; [LK ve [LM'),
    ornek(2, 'Bir kol sol 0’da. Öbür kol, 110 ve 70 yazan çizgide. Açı kaç derece?', ['Sol 0’dan başlayan ölçeği oku.', 'Geniş açı görünüyor.'], '110°'),
    dene('Açıölçerin merkezi açının neresine konur?', 'köşesine') + dene(f'{sapka("DEF")} açısının köşesi hangi noktadır?', 'E')
    + dene('Bir kol sağ 0’da, öbür kol 30 ve 150 yazan çizgide; açı dar. Kaç derece?', '30°')
    + hata('Yukarıdaki açıyı (kol sağ 0’da) okurken', '120°', '60°', 'Sağdaki 0’dan başlayan sayılar okunur; öbür ölçek 120 gösterir.'))


# ================= 5. Açı türleri =================
def turler():
    g = []
    veri = [('Dar açı', '0° – 90° arası', 50, 'sandviç köşesi'), ('Dik açı', '90°', 90, 'defter köşesi'),
            ('Geniş açı', '90° – 180° arası', 130, 'açık dizüstü'), ('Doğru açı', '180°', 180, 'düz çubuk'),
            ('Tam açı', '360°', 360, 'tam bir tur')]
    yer = [(6, 4), (226, 4), (446, 4), (116, 148), (336, 148)]
    for (ad, ar, a, _), (x, y) in zip(veri, yer):
        g.append(dik(x, y, 208, 138, '#fff', '#c4e3e8', 1.4, 10) + yazi(x + 104, y + 22, ad, KK, 16) + yazi(x + 104, y + 128, ar, A, 14))
        cx, cy = x + 104, y + 98
        if a == 50:
            cx -= 36
        if a == 90:
            cx -= 26
        if a == 130:
            cx += 10
        L = 66
        if a == 360:
            cy = y + 72
            g.append(daire(cx, cy, 30, KA, K, 2.4) + ok(cx + 30, cy + 2, 270, K, 12) + cz(cx, cy, cx + 74, cy, KOYU, 3.4) + daire(cx, cy, 5))
        else:
            g.append(dikisaret(cx, cy, 0, 20) if a == 90 else dilim(cx, cy, 28, 0, a))
            for t in (0, a):
                p = yon(cx, cy, L, t)
                g.append(cz(cx, cy, *p, KOYU, 3.4) + ok(*p, t, KOYU, 12))
            g.append(daire(cx, cy, 5))
    return ''.join(g)


S5 = svg(660, 290, turler())


def tur(a):
    return 'dar' if 0 < a < 90 else 'dik' if a == 90 else 'geniş' if 90 < a < 180 else 'doğru' if a == 180 else 'tam'


assert [tur(x) for x in (89, 135, 180, 90, 95)] == ['dar', 'geniş', 'doğru', 'dik', 'geniş']
B5 = kutu(5, 'Açı Türleri', 'Açının türünü, ölçüsünü 90° ve 180° ile karşılaştırarak bulursun.',
    S5,
    ornek(1, '89°’lik açı hangi türdür?', ['89, 90’dan küçüktür.'], 'Dar açı'),
    ornek(2, '135°’lik açı hangi türdür?', ['90’dan büyük, 180’den küçük.'], 'Geniş açı'),
    dene('180°’lik açı hangi türdür?', 'doğru açı') + dene('90°’lik açı hangi türdür?', 'dik açı') + dene('95°’lik açı hangi türdür?', 'geniş açı')
    + hata('Kolları çok uzun çizilmiş 40°’lik açı', 'Geniş açı', 'Dar açı', 'Kolların uzunluğu açının ölçüsünü değiştirmez.'))


# ================= 6. Komşu, tümler, bütünler =================
def ucler():
    g = []
    for i, (ad, alt) in enumerate((('Komşu açılar', 'ortak köşe, ortak kol'), ('Tümler açılar', 'toplam 90°'), ('Bütünler açılar', 'toplam 180°'))):
        x = 6 + i * 218
        g.append(dik(x, 4, 210, 232, '#fff', '#c4e3e8', 1.4, 10) + yazi(x + 105, 28, ad, KK, 16) + yazi(x + 105, 222, alt, A, 14))
    # komşu
    cx, cy = 40, 180
    g.append(dilim(cx, cy, 70, 0, 30) + dilim(cx, cy, 58, 30, 75, AA, A))
    for t in (0, 30, 75):
        L = 140 if t < 75 else 130
        g.append(cz(cx, cy, *yon(cx, cy, L, t), A if t == 30 else KOYU, 3.4))
    g.append(daire(cx, cy, 5) + etiket_aci(cx, cy, 96, 0, 30, '1', K, 18) + etiket_aci(cx, cy, 90, 30, 75, '2', A, 18))
    x, y = yon(cx, cy, 148, 30)
    g.append(yazi(x + 10, y - 4, 'ortak kol', A, 12))
    # tümler
    cx, cy = 260, 188
    g.append(dilim(cx, cy, 84, 0, 30) + dilim(cx, cy, 84, 30, 90, AA, A))
    for t in (0, 30, 90):
        g.append(cz(cx, cy, *yon(cx, cy, 138, t), KOYU, 3.4))
    g.append(dikisaret(cx, cy, 0, 20) + daire(cx, cy, 5) + etiket_aci(cx, cy, 108, 0, 30, '30°', K) + etiket_aci(cx, cy, 108, 30, 90, '60°', A))
    # bütünler
    cx, cy = 547, 158
    g.append(dilim(cx, cy, 58, 0, 70) + dilim(cx, cy, 58, 70, 180, AA, A))
    for t in (0, 70, 180):
        g.append(cz(cx, cy, *yon(cx, cy, 90, t), KOYU, 3.4))
    g.append(daire(cx, cy, 5) + etiket_aci(cx, cy, 80, 0, 70, '70°', K) + etiket_aci(cx, cy, 80, 70, 180, '110°', A))
    g.append(yazi(cx, cy + 30, '70° + 110° = 180°', KK, 13))
    return ''.join(g)


S6 = svg(660, 240, ucler())
assert 90 - 35 == 55 and 180 - 105 == 75 and 90 - 72 == 18 and 180 - 48 == 132 and 180 - 95 == 85
B6 = kutu(6, 'Komşu, Tümler, Bütünler Açılar',
    'Tümler iki açının toplamı 90°, bütünler iki açının toplamı 180°’dir.',
    S6 + not_('Komşu açıların iç bölgeleri üst üste gelmez. Tümler ya da bütünler açılar komşu olmak zorunda değildir.'),
    ornek(1, '35°’lik açının tümleri kaç derecedir?', ['90 − 35'], '55°'),
    ornek(2, '105°’lik açının bütünleri kaç derecedir?', ['180 − 105'], '75°'),
    dene('72°’lik açının tümleri kaç derecedir?', '18°') + dene('48°’lik açının bütünleri kaç derecedir?', '132°')
    + dene('Bütünleri 95° olan açı kaç derecedir?', '85°')
    + hata('40°’lik açının tümleri', '140°', '50°', 'Tümler 90°’ye, bütünler 180°’ye tamamlar.'))


# ================= 7. Kesişen doğrular, ters açılar, kesen =================
def kesisen():
    g = []
    cx, cy, a = 190, 130, 50
    for t1, t2, d, r in ((0, a, AA, A), (180, 180 + a, AA, A), (a, 180, KA, K), (180 + a, 360, KA, K)):
        g.append(dilim(cx, cy, 52, t1, t2, d, r))
    for t in (0, a):
        g.append(cz(*yon(cx, cy, 135, t), *yon(cx, cy, 135, t + 180), KOYU, 3.4))
    g.append(daire(cx, cy, 5))
    for t1, t2, m, r in ((0, a, '50°', A), (180, 180 + a, '50°', A), (a, 180, '130°', K), (180 + a, 360, '130°', K)):
        g.append(etiket_aci(cx, cy, 76, t1, t2, m, r, 17))
    g.append(yazi(cx, 262, 'Karşılıklı (ters) açılar eşittir.', KK, 14))
    # kesen
    g.append(dik(392, 6, 262, 262, '#fff', '#c4e3e8', 1.4, 10) + yazi(523, 32, 'Kesen', KK, 17))
    for y, h in ((92, 'a'), (180, 'b')):
        g.append(cz(410, y + (8 if h == 'b' else 0), 636, y - (6 if h == 'b' else 0), K, 3.4) + yazi(628, y - 12, h, K, 16))
    g.append(cz(470, 52, 572, 220, A, 3.8) + yazi(462, 66, 'k', A, 17))
    def kes(y1, y2):
        # k doğrusu ile (410,y1)-(636,y2) kesişimi
        m = (y2 - y1) / 226; n = 168 / 102
        x = (y1 - m * 410 - 52 + n * 470) / (n - m)
        return x, 52 + n * (x - 470)
    g.append(daire(*kes(92, 92), 6) + daire(*kes(188, 174), 6))
    g.append(yazi(523, 240, 'k, a ve b’yi farklı', SOLUK, 13) + yazi(523, 258, 'noktalarda kesiyor.', SOLUK, 13))
    return ''.join(g)


S7 = svg(660, 272, kesisen())
assert 180 - 40 == 140 and 180 - 125 == 55
B7 = kutu(7, 'Kesişen Doğrular ve Ters Açılar',
    'Kesişen iki doğruda ters açılar eşit, yan yana duran açılar bütünlerdir.',
    S7 + not_('İki ya da daha çok doğruyu farklı noktalarda kesen doğruya kesen denir.'),
    ornek(1, 'Kesişen iki doğrunun bir açısı 40°. Tersindeki açı kaç derece?', ['Ters açılar eşittir.'], '40°'),
    ornek(2, 'Aynı şekilde 40°’lik açının yanındaki açı kaç derece?', ['180 − 40'], '140°'),
    dene('125°’lik açının ters açısı kaç derecedir?', '125°') + dene('125°’lik açının yanındaki açı kaç derecedir?', '55°')
    + dene('Kesişen doğruların bir açısı 90° ise öbür üçü kaç derecedir?', 'hepsi 90°')
    + hata('Açılardan biri 70° ise yanındaki açı', '70°', '110°', 'Yan yana olan açılar ters değildir; toplamları 180°’dir.'))


# ================= 8. Çokgenler =================
def duzgun(cx, cy, r, n, bas=90):
    return [yon(cx, cy, r, bas + i * 360 / n) for i in range(n)]


def cokgenler():
    g = []
    ps = [(240, 40), (358, 92), (326, 190), (184, 196), (146, 98)]
    g.append(cok(ps))
    g.append(dilim_nokta(ps, 3))
    g.append(cz(*ps[0], *ps[2], A, 2.8, True))
    for h, p, dx, dy in zip('ABCDE', ps, (0, 15, 13, -13, -15), (-10, 4, 18, 18, 4)):
        g.append(daire(*p, 5.5) + yazi(p[0] + dx, p[1] + dy, h, KK, 16))
    def bag(x1, y1, x2, y2, m, r, hiza='start'):
        g.append(cz(x1, y1, x2, y2, r, 1.2) + yazi(x2 + (6 if hiza == 'start' else -6), y2 + 5, m, r, 15, hiza))
    bag(ps[1][0] + 8, ps[1][1] - 6, 420, 50, 'köşe: B', KK)
    bag((ps[1][0] + ps[2][0]) / 2 + 4, 141, 420, 122, 'kenar: [BC]', K)
    bag(292, 108, 420, 182, 'köşegen: [AC]', A)
    bag(190, 178, 118, 178, 'iç açı (D)', MOR, 'end')
    g.append(yazi(590, 40, 'Köşegen,', A, 15) + yazi(590, 62, 'komşu olmayan', A, 14) + yazi(590, 82, 'iki köşeyi', A, 14) + yazi(590, 102, 'birleştirir.', A, 14))
    return ''.join(g)


def dilim_nokta(ps, i):
    b, a, c = ps[i], ps[i - 1], ps[(i + 1) % len(ps)]
    t1 = math.degrees(math.atan2(b[1] - a[1], a[0] - b[0])) % 360
    t2 = math.degrees(math.atan2(b[1] - c[1], c[0] - b[0])) % 360
    if (t2 - t1) % 360 > 180:
        t1, t2 = t2, t1
    if t2 < t1:
        t2 += 360
    return dilim(b[0], b[1], 30, t1, t2, MA, MOR)


def duzgunler():
    g = [yazi(330, 18, 'Düzgün çokgen: bütün kenarları eşit VE bütün iç açıları eşit', KK, 15)]
    for i, (n, ad, bas) in enumerate(((3, 'eşkenar üçgen', 90), (4, 'kare', 45), (5, 'düzgün beşgen', 90), (6, 'düzgün altıgen', 0))):
        cx = 84 + i * 164
        ps = duzgun(cx, 74, 46 if n != 4 else 48, n, bas)
        g.append(cok(ps, AA if i % 2 else KA) + yazi(cx, 136, ad, K, 13.5))
        for j in range(n):
            p, q = ps[j], ps[(j + 1) % n]
            mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
            u = math.hypot(q[0] - p[0], q[1] - p[1])
            nx, ny = -(q[1] - p[1]) / u * 6, (q[0] - p[0]) / u * 6
            g.append(cz(mx - nx, my - ny, mx + nx, my + ny, KOYU, 1.6))
    return ''.join(g)


S8 = svg(660, 218, cokgenler())
S8b = svg(660, 142, duzgunler())
B8 = kutu(8, 'Çokgenler', 'Çokgen, doğru parçalarıyla çizilen kapalı şekildir; kenar, köşe ve iç açı sayıları eşittir.',
    S8 + S8b,
    ornek(1, 'KLMN dörtgeninde [KM] kenar mı, köşegen mi?', ['K ile M komşu köşe değildir.'], 'Köşegen'),
    ornek(2, 'Kenarları eşit, açıları 60° ve 120° olan baklava şekli düzgün müdür?', ['Açılar eşit değil.'], 'Hayır'),
    dene('Altıgenin kaç köşesi vardır?', '6') + dene('PRSTU beşgeninde [TU] kenar mı, köşegen mi?', 'kenar')
    + dene('Düzgün beşgenin bir kenarı 4 cm ise öbür kenarları kaçar cm’dir?', '4 cm')
    + hata('Dikdörtgen (kare değil) düzgün çokgen midir?', 'Evet', 'Hayır', 'Açıları eşittir ama bütün kenarları eşit değildir.'))


# ================= 9. Üçgende açılar =================
def yirt():
    A_, B_, C_ = (30, 186), (270, 186), (105, 30)
    acilar = [derece(C_, A_, B_), derece(A_, B_, C_), derece(A_, C_, B_)]
    al, be, ga = acilar
    g = [cok([A_, B_, C_], '#fff')]
    g.append(dilim(*A_, 36, 0, al, KA, K))
    g.append(dilim(*B_, 36, 180 - be, 180, AA, A))
    g.append(dilim(*C_, 36, 180 + al, 360 - be, MA, MOR))
    g.append(cok([A_, B_, C_], 'none'))
    for p, m, r, a1, a2 in ((A_, '1', K, 0, al), (B_, '2', A, 180 - be, 180), (C_, '3', MOR, 180 + al, 360 - be)):
        g.append(etiket_aci(*p, 52, a1, a2, m, r, 17))
    g.append(yazi(150, 214, 'Köşeleri kopar...', KK, 14))
    g.append(f'<path d="M290 110h56" stroke="{K}" stroke-width="3"/>' + ok(360, 110, 0, K, 16))
    cx, cy = 500, 146
    g.append(dilim(cx, cy, 86, 0, al, KA, K) + dilim(cx, cy, 86, al, al + ga, MA, MOR) + dilim(cx, cy, 86, al + ga, 180, AA, A))
    for t1, t2, m, r in ((0, al, '1', K), (al, al + ga, '3', MOR), (al + ga, 180, '2', A)):
        g.append(etiket_aci(cx, cy, 58, t1, t2, m, r, 18))
    g.append(cz(cx - 130, cy, cx + 130, cy, KOYU, 3) + daire(cx, cy, 5))
    g.append(yazi(cx, 180, '...yan yana koy: doğru açı', KK, 14) + yazi(cx, 208, '1 + 2 + 3 = 180°', A, 18))
    return ''.join(g)


def uc_tur():
    g = []
    for i, (ad, acl) in enumerate((('dar açılı', (60, 70, 50)), ('dik açılı', (90, 40, 50)), ('geniş açılı', (115, 35, 30)))):
        # köşe açıları verilen üçgen: taban açıları sol, sağ
        sol, sag = (acl[0], acl[1]) if i else (acl[0], acl[1])
        x0, y0, w = 20 + i * 220, 84, 170
        t1, t2 = math.tan(math.radians(sol)) if sol != 90 else None, math.tan(math.radians(sag))
        if i == 0:
            xt = w * t2 / (t1 + t2); h = xt * t1
        elif i == 1:
            xt = 0; h = w * t2
        else:
            sol, sag = 115, 30
            t1, t2 = math.tan(math.radians(sol)), math.tan(math.radians(sag))
            xt = w * t2 / (t1 + t2); h = xt * t1
        o = 72 / h
        o = min(o, 1)
        p = [(x0 + (170 - w * o) / 2, y0), (x0 + (170 - w * o) / 2 + w * o, y0), (x0 + (170 - w * o) / 2 + xt * o, y0 - h * o)]
        assert (i == 0) == all(x < 90 for x in (derece(p[2], p[0], p[1]), derece(p[0], p[1], p[2]), derece(p[0], p[2], p[1])))
        g.append(cok(p, (KA, AA, MA)[i]) + yazi(x0 + 85, 106, ad, KK, 14))
        if i == 1:
            g.append(dikisaret(*p[0], 0, 13))
    return ''.join(g)


S9 = svg(660, 220, yirt())
S9b = svg(660, 112, uc_tur())
assert 180 - 50 - 60 == 70 and (180 - 40) / 2 == 70 and 180 - 90 - 35 == 55 and 180 / 3 == 60 and 180 - 30 - 40 == 110
B9 = kutu(9, 'Üçgende Açılar', 'Her üçgenin iç açılarının toplamı 180°’dir.',
    S9 + S9b + not_('İkizkenar üçgende eşit kenarların karşısındaki açılar eşittir; eşkenar üçgende her açı 60°’dir.'),
    ornek(1, 'Bir üçgenin iki açısı 50° ve 60°. Üçüncü açı kaç derece?', ['180 − 50 − 60'], '70°'),
    ornek(2, 'İkizkenar üçgende eşit kenarların arasındaki açı 40°. Öbür açılar?', ['180 − 40 = 140', '140 ÷ 2'], '70° ve 70°'),
    dene('Açılarından ikisi 90° ve 35° olan üçgenin üçüncü açısı?', '55°') + dene('Eşkenar üçgenin bir açısı kaç derecedir?', '60°')
    + dene('Açıları 30° ve 40° olan üçgen dar mı, dik mi, geniş açılı mı?', 'geniş (110°)')
    + hata('Açılarından biri 100° olan üçgende öbür ikisinin toplamı', '260°', '80°', 'Üç açının toplamı 180°’dir; 360° değil.'))


# ================= 10. Çemberlerle üçgen çizimi =================
def cizim():
    g = []
    B = 24  # 1 cm = 24 birim
    for i, (c, ra, rb, ad) in enumerate(((4, 4, 4, 'eşkenar'), (3, 4, 4, 'ikizkenar'), (5, 4, 3, 'çeşitkenar'))):
        x0 = 6 + i * 220
        g.append(dik(x0, 4, 210, 262, '#fff', '#c4e3e8', 1.4, 10))
        L, r1, r2 = c * 22, ra * 22, rb * 22
        a = (x0 + 105 - L / 2, 158); b = (a[0] + L, 158)
        x = (r1 ** 2 - r2 ** 2 + L ** 2) / (2 * L); y = math.sqrt(r1 ** 2 - x ** 2)
        C = (a[0] + x, a[1] - y)
        for p, r, renk, q in ((a, r1, K, C), (b, r2, A, C)):
            t = math.degrees(math.atan2(p[1] - q[1], q[0] - p[0]))
            s, e = yon(*p, r, t - 28), yon(*p, r, t + 28)
            g.append(f'<path d="M{s[0]:.1f} {s[1]:.1f}A{r} {r} 0 0 0 {e[0]:.1f} {e[1]:.1f}" fill="none" stroke="{renk}" stroke-width="2.4"/>')
        g.append(cok([a, b, C], KA))
        assert abs(math.dist(a, C) - r1) < .01 and abs(math.dist(b, C) - r2) < .01
        for p, h, dx, dy in ((a, 'A', -12, 8), (b, 'B', 12, 8), (C, 'C', 0, -12)):
            g.append(daire(*p, 5) + yazi(p[0] + dx, p[1] + dy, h, KK, 15))
        g.append(yazi(x0 + 105, 184, f'|AB| = {c} cm', KOYU, 13.5))
        g.append(yazi(x0 + 105, 206, f'A’da yarıçap {ra} cm', K, 13.5))
        g.append(yazi(x0 + 105, 228, f'B’de yarıçap {rb} cm', A, 13.5))
        g.append(yazi(x0 + 105, 254, ad, KK, 16))
    return ''.join(g)


S10 = svg(660, 270, cizim())
B10 = kutu(10, 'Çemberlerle Üçgen Çizimi',
    '[AB]’yi çiz; A ve B merkezli iki yayın kesiştiği C noktası üçgenin üçüncü köşesidir.',
    S10 + not_('Aynı çemberin noktaları merkeze eşit uzaklıktadır: yarıçaplar [AC] ve [BC] kenarlarının uzunluğu olur.'),
    ornek(1, '|AB| = 6 cm; A ve B’de yarıçap 6 cm. Hangi üçgen çizilir?', ['Üç kenar da 6 cm.'], 'Eşkenar üçgen'),
    ornek(2, '|AB| = 4 cm; A ve B’de yarıçap 5 cm. Hangi üçgen çizilir?', ['Kenarlar 4, 5, 5 cm.'], 'İkizkenar üçgen'),
    dene('|AB| = 5 cm; yarıçaplar A’da 3 cm, B’de 4 cm. Üçgen hangi türdür?', 'çeşitkenar')
    + dene('Kenarı 9 cm olan eşkenar üçgen için yarıçaplar kaçar cm olur?', '9 cm ve 9 cm')
    + dene('|AB| = 7 cm; A’da yarıçap 5 cm, B’de 7 cm. Üçgen hangi türdür?', 'ikizkenar')
    + hata('|AB| = 8 cm; iki yarıçap 5 cm. Üçgen', 'Eşkenar', 'İkizkenar', 'Yalnız iki kenar 5 cm’dir; üçüncü kenar 8 cm.'))

yaz(D, PID, 'Geometrik Şekiller', 'Geometrik Şekiller – Konu Özeti',
    ['Nokta, doğru, ışın', 'Paralel ve dik', 'Çember, daire', 'Açılar', 'Çokgenler', 'Üçgen'],
    '', 'GEOMETRİK ŞEKİLLER', [[B1], [B2], [B3], [B4], [B5], [B6], [B7], [B8], [B9], [B10]], sinav='LGS', ders='5. Sınıf Matematik', tema='lgs')
