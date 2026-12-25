"""6. Sınıf Geometrik Şekiller konu özeti (10 kutu, 10 sayfa). Kullanım: python3 uret.py  ->  konu-ozeti.html"""
import os, sys, math
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'ortak'))
sys.dont_write_bytecode = True
from ayt_ozet import *

PID = '6-sinif-geometrik-sekiller-konu-ozeti'
K, KK, KA, A, AA, KOYU, SOLUK = '#007A91', '#00525F', '#c9ecf1', '#a86400', '#ffe6a8', '#222', '#5f7378'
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


def daire(x, y, r, dolgu=KOYU):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{dolgu}"/>'


def cok(ps, dolgu=KA, renk=KK, kal=2.4):
    return (f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in ps)}" fill="{dolgu}" stroke="{renk}" '
            f'stroke-width="{kal}" stroke-linejoin="round"/>')


def kart(x, y, w, h):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="#fff" stroke="#c4e3e8" stroke-width="1.4"/>'


def yon(p, r, a):
    return p[0] + r * math.cos(math.radians(a)), p[1] - r * math.sin(math.radians(a))


def aci_yonu(p, q):
    return math.degrees(math.atan2(p[1] - q[1], q[0] - p[0])) % 360


def dilim(p, a1, a2, r, dolgu=KA, renk=K):
    """p köşesinde a1'den a2'ye (saat yönü tersine) açı dilimi."""
    a2 = a1 + (a2 - a1) % 360
    s, t = yon(p, r, a1), yon(p, r, a2)
    return (f'<path d="M{p[0]:.1f} {p[1]:.1f}L{s[0]:.1f} {s[1]:.1f}A{r} {r} 0 {1 if a2 - a1 > 180 else 0} 0 {t[0]:.1f} {t[1]:.1f}Z" '
            f'fill="{dolgu}" stroke="{renk}" stroke-width="1.5"/>')


def etiket(p, a1, a2, r, m, renk=KK, boy=15):
    a2 = a1 + (a2 - a1) % 360
    x, y = yon(p, r, (a1 + a2) / 2)
    return yazi(x, y + boy * .36, m, renk, boy)


def ic_aci(a, b, c):
    """b köşesindeki iç açının (başlangıç, bitiş) yönleri."""
    u, v = aci_yonu(b, a), aci_yonu(b, c)
    return (u, v) if (v - u) % 360 < 180 else (v, u)


def aci(b, a1a2, r, dolgu=KA, renk=K, m=None, mr=None, yr=KK, boy=15):
    g = dilim(b, *a1a2, r, dolgu, renk)
    if m is not None:
        g += etiket(b, *a1a2, mr or r + 15, m, yr, boy)
    return g


def olcu(a, b, c):
    u, v = ic_aci(a, b, c)
    return (v - u) % 360


def ucgen(x0, y0, w, al, be):
    t1, t2 = math.tan(math.radians(al)), math.tan(math.radians(be))
    x = w * t2 / (t1 + t2)
    return (x0, y0), (x0 + w, y0), (x0 + x, y0 - x * t1)


# paralel iki doğru + kesen: 1 üst-sol, 2 üst-sağ, 3 alt-sol, 4 alt-sağ (üstte), 5-8 altta aynı sırayla
T = 62


def kesisimler(cx, y1, y2, t=T):
    orta = (y1 + y2) / 2
    ct = 1 / math.tan(math.radians(t))
    return (cx + (orta - y1) * ct, y1), (cx + (orta - y2) * ct, y2)


def bolge(i, P, Q, t=T):
    v = P if i <= 4 else Q
    a = [(t, 180), (0, t), (180, 180 + t), (180 + t, 360)][(i - 1) % 4]
    return v, a


def sekiz(cx, y1, y2, x0, x1, renkli, t=T, r=30, mr=44, adlar=True, boy=15, etiketler=None):
    """renkli: {no: (dolgu, kenar)}."""
    P, Q = kesisimler(cx, y1, y2, t)
    g = []
    for i, (d, k) in renkli.items():
        v, a = bolge(i, P, Q, t)
        g.append(dilim(v, *a, r, d, k))
    g.append(cz(x0, y1, x1, y1, K, 3.2) + cz(x0, y2, x1, y2, K, 3.2))
    g.append(cz(*yon(P, 46, t), *yon(Q, 46, t + 180), KOYU, 3.2))
    g.append(daire(*P, 4.5) + daire(*Q, 4.5))
    if adlar:
        for i in range(1, 9):
            v, a = bolge(i, P, Q, t)
            g.append(etiket(v, *a, mr, (etiketler or {}).get(i, str(i)), KK, boy))
    return ''.join(g), P, Q


def adlandir(x1, y1, y2):
    return yazi(x1 - 6, y1 - 8, 'a', K, 16, 'end') + yazi(x1 - 6, y2 - 8, 'b', K, 16, 'end')


TURUNCU_D, MOR, MA = (AA, A), '#7b3fa0', '#ecdcf4'
TEAL_D, MOR_D = (KA, K), (MA, MOR)

# ================= 1. Sekiz açı, iki ölçü =================
dar = {i: TURUNCU_D for i in (2, 3, 6, 7)}
genis = {i: TEAL_D for i in (1, 4, 5, 8)}
g, P, Q = sekiz(300, 70, 190, 90, 510, {**dar, **genis}, r=34, mr=50, etiketler={i: ('62°' if i in (2, 3, 6, 7) else '118°') for i in range(1, 9)})
S1 = svg(660, 252, g, adlandir(510, 70, 190), yazi(525, 134, 'a // b', K, 18, 'start'),
         yazi(yon(P, 56, T)[0] + 8, 20, 'k (kesen)', KOYU, 15, 'start'),
         yazi(16, 120, 'turuncu: 62°', A, 15, 'start'), yazi(16, 146, 'turkuaz: 118°', K, 15, 'start'))
assert 62 + 118 == 180 and 4 * 62 + 4 * 118 == 720 and 180 - 40 == 140 and 180 - 85 == 95 and 180 - 150 == 30
B1 = kutu(1, 'Paralel Doğrular ve Kesen: 8 Açı',
    'Paralel iki doğruyu bir kesen keserse oluşan 8 açıda en çok iki farklı ölçü vardır; bu iki ölçünün toplamı 180°’dir.',
    S1 + not_('“a // b”, a ile b paraleldir demektir. İki doğruyu farklı noktalarda kesen doğruya <b>kesen</b> denir.'),
    ornek(1, 'Paralel doğrular ve kesenle oluşan açılardan biri 40°. 40° olan kaç açı var? Öbürleri kaç derece?', ['180 − 40 = 140'], '4 tane 40°, 4 tane 140°'),
    ornek(2, 'Kesen, paralel doğrulara dik ise 8 açının her biri kaç derece olur?', ['180 − 90 = 90'], '90°'),
    dene('Açılardan biri 85° ise öbür ölçü kaç derecedir?', '95°') + dene('Açılardan biri 150° ise 30° olan kaç açı vardır?', '4')
    + dene('Paralel doğrularda oluşan 8 açının toplamı kaç derecedir?', '720°')
    + hata('Kesen dik değilse 8 açının hepsi eşit midir?', 'Evet', 'Hayır', 'Dar açılar kendi arasında, geniş açılar kendi arasında eşittir.'))


# ================= 2. Yöndeş açılar =================
def yondes_model():
    g, P, Q = sekiz(150, 70, 190, 30, 290, {2: TURUNCU_D, 6: TURUNCU_D})
    out = [g, adlandir(290, 70, 190), yazi(246, 136, 'a // b', K, 15, 'start'), cz(*yon(P, 84, 8), *yon(Q, 84, 8), A, 2, True),
           f'<path d="M{yon(Q,84,8)[0]:.1f} {yon(Q,84,8)[1]:.1f}l-1 -13l10 7z" fill="{A}"/>',
           yazi(160, 248, 'Üstteki kesişimi kesen boyunca kaydır:', KK, 13.5), yazi(160, 268, 'alttakinin üstüne tam oturur.', KK, 13.5)]
    for k, (i, j, ad) in enumerate(((1, 5, 'sol üst'), (2, 6, 'sağ üst'), (3, 7, 'sol alt'), (4, 8, 'sağ alt'))):
        x, y = 350 + (k % 2) * 154, 10 + (k // 2) * 136
        h, P2, Q2 = sekiz(x + 72, y + 46, y + 96, x + 12, x + 136, {i: TURUNCU_D, j: TURUNCU_D}, r=20, adlar=False)
        out.append(kart(x, y, 148, 130) + _kirp(h, k) + yazi(x + 8, y + 122, f'{i} ve {j}', A, 14, 'start') + yazi(x + 140, y + 122, ad, SOLUK, 12, 'end'))
    return ''.join(out)


def _kirp(h, k):
    x, y = 350 + (k % 2) * 154, 10 + (k // 2) * 136
    return f'<clipPath id="kp{k}"><rect x="{x}" y="{y+4}" width="148" height="104"/></clipPath><g clip-path="url(#kp{k})">{h}</g>'


S2 = svg(660, 284, yondes_model())
assert 180 - 63 == 117
B2 = kutu(2, 'Yöndeş Açılar',
    'İki kesişimde aynı konumda duran açılar yöndeştir. a // b ise yöndeş açılar eşittir.',
    S2,
    ornek(1, 'Büyük şekilde 2 numaralı açı 65° ise 6 numaralı açı kaç derecedir?', ['2 ile 6 yöndeştir.'], '65°'),
    ornek(2, '3 numaralı açının yöndeşi hangisidir?', ['3 sol alttadır; alttaki sol alt açıyı bul.'], '7 numara'),
    dene('4 numaralı açının yöndeşi hangisidir?', '8') + dene('5 numaralı açı 112° ise 1 numaralı açı kaç derecedir?', '112°')
    + dene('2 numaralı açı 63° ise 8 numaralı açı kaç derecedir?', '117°')
    + hata('Doğrular paralel değilse yöndeş açılar', 'Yine eşittir', 'Eşit değildir', 'Kaydırınca üst üste oturmaları, doğrular paralel olduğu içindir.'))


# ================= 3, 4. İç ters, dış ters =================
def zincir(i, orta, j, baslik, harf_yolu):
    g, P, Q = sekiz(170, 80, 200, 40, 310, {i: TURUNCU_D, j: TURUNCU_D, orta: MOR_D}, r=32, mr=48)
    out = [g, harf_yolu(P, Q), adlandir(310, 80, 200), yazi(258, 145, 'a // b', K, 15, 'start')]
    out.append(kart(350, 24, 300, 222) + yazi(500, 52, baslik, KK, 16))
    for y, m, r in ((94, f'{i} = {orta}', MOR), (118, 'ters açılar (karşı karşıya)', SOLUK), (158, f'{orta} = {j}', MOR), (182, 'yöndeş açılar', SOLUK),
                    (226, f'O hâlde {i} = {j}', A)):
        out.append(yazi(500, y, m, r, 13 if r == SOLUK else 19))
    return ''.join(out)


def z_yolu(P, Q):
    return (f'<path d="M{P[0]-95:.1f} {P[1]}L{P[0]:.1f} {P[1]}L{Q[0]:.1f} {Q[1]}L{Q[0]+95:.1f} {Q[1]}" fill="none" stroke="{A}" '
            f'stroke-width="5" stroke-opacity=".55" stroke-linejoin="round"/>')


S3 = svg(660, 278, zincir(3, 2, 6, 'Neden eşit? (3 ve 6)', z_yolu), yazi(170, 272, 'Z harfine benzer: 3 ve 6', A, 14))
assert 180 - 49 == 131
B3 = kutu(3, 'İç Ters Açılar',
    'Paralellerin arasında, kesenin farklı yanlarında ve farklı kesişimlerde duran açılar iç terstir: a // b ise eşittirler.',
    S3 + not_('İç ters çiftleri: <b>3 ile 6</b> ve <b>4 ile 5</b>.'),
    ornek(1, '4 numaralı açı 128° ise 5 numaralı açı kaç derecedir?', ['4 ile 5 iç ters açılardır.'], '128°'),
    ornek(2, '3 numaralı açı 54° ise 6 numaralı açı kaç derecedir?', ['3 ile 6 iç ters açılardır.'], '54°'),
    dene('Paralellerin arasında kalan dört açı hangileridir?', '3, 4, 5, 6') + dene('4 numaralı açının iç tersi hangisidir?', '5')
    + dene('6 numaralı açı 49° ise 4 numaralı açı kaç derecedir?', '131°')
    + hata('3 ile 5 iç ters açılar mıdır?', 'Evet', 'Hayır', 'İkisi de kesenin aynı yanındadır; toplamları 180°’dir.'))


def dis_yolu(P, Q):
    s = yon(P, 46, T); t = yon(Q, 46, T + 180)
    return cz(*P, *s, A, 6) + cz(*Q, *t, A, 6)


g2, P4, Q4 = sekiz(170, 80, 200, 40, 310, {2: TURUNCU_D, 7: TURUNCU_D}, r=26, mr=40)
S4 = svg(660, 278, zincir(1, 4, 8, 'Neden eşit? (1 ve 8)', lambda P, Q: ''), yazi(170, 272, 'Dışta, çapraz: 1 ve 8', A, 14))
g, _, _ = sekiz(110, 34, 94, 30, 190, {2: TURUNCU_D, 7: TURUNCU_D}, r=20, mr=31, boy=13)
S4b = svg(660, 140, g, adlandir(190, 34, 94), yazi(230, 56, 'Öbür dış ters çifti de aynı yolla:', KK, 15, 'start'), yazi(230, 86, '2 = 3 = 7', A, 20, 'start'),
          yazi(230, 110, 'ters açılar, sonra yöndeş açılar', SOLUK, 13, 'start'))
assert 180 - 81 == 99
B4 = kutu(4, 'Dış Ters Açılar',
    'Paralellerin dışında, kesenin farklı yanlarında ve farklı kesişimlerde duran açılar dış terstir: a // b ise eşittirler.',
    S4 + S4b,
    ornek(1, '1 numaralı açı 104° ise 8 numaralı açı kaç derecedir?', ['1 ile 8 dış ters açılardır.'], '104°'),
    ornek(2, '2 numaralı açı 76° ise 7 numaralı açı kaç derecedir?', ['2 ile 7 dış ters açılardır.'], '76°'),
    dene('2 numaralı açının dış tersi hangisidir?', '7') + dene('8 numaralı açı 123° ise 1 numaralı açı kaç derecedir?', '123°')
    + dene('7 numaralı açı 81° ise 1 numaralı açı kaç derecedir?', '99°')
    + hata('1 ile 7 dış ters açılar mıdır?', 'Evet', 'Hayır', 'Kesenin aynı yanındadırlar; farklı yanlarda olmalıydılar.'))


# ================= 5. İç açılar toplamı =================
A5, B5_, C5 = ucgen(120, 236, 300, 64, 44)
L, R = (30, C5[1]), (510, C5[1])
al, be, ga = ic_aci(B5_, A5, C5), ic_aci(C5, B5_, A5), ic_aci(A5, C5, B5_)
g = [cok([A5, B5_, C5], '#fff'),
     aci(A5, al, 34, KA, K, '1', 50), aci(B5_, be, 34, AA, A, '2', 50), aci(C5, ga, 30, MA, MOR, '3', 46),
     aci(C5, (180, aci_yonu(C5, A5)), 40, KA, K, '1', 56), aci(C5, (aci_yonu(C5, B5_), 360), 40, AA, A, '2', 56),
     cz(*L, *R, A, 3), cz(*A5, *B5_, K, 3.4), cz(*A5, *C5), cz(*B5_, *C5),
     yazi(A5[0] - 14, A5[1] + 6, 'B', KK, 17), yazi(B5_[0] + 14, B5_[1] + 6, 'C', KK, 17), yazi(C5[0], C5[1] - 12, 'A', KK, 17),
     yazi(525, C5[1] + 5, 'd // [BC]', A, 15, 'start'),
     yazi(568, 112, 'İç ters açılar', KK, 14), yazi(568, 134, 'eşit: 1 ve 1,', KK, 14), yazi(568, 156, '2 ve 2.', KK, 14),
     yazi(330, 274, 'd üzerinde yan yana: 1 + 3 + 2 = doğru açı', KK, 15)]
S5 = svg(660, 282, *g)
assert 180 - 44 - 79 == 57 and 180 - 90 - 27 == 63 and 180 - 120 - 25 == 35
B5 = kutu(5, 'Üçgenin İç Açıları Neden 180°?',
    'Üçgenin iç açılarının toplamı 180°’dir. Bunu bir köşeden karşı kenara paralel çizerek görürsün.',
    S5,
    ornek(1, 'Bir üçgenin iki açısı 44° ve 79°. Üçüncü açı kaç derece?', ['180 − 44 − 79'], '57°'),
    ornek(2, 'Yukarıdaki şekilde d üzerinde soldaki açı 36° olsaydı B köşesindeki açı kaç olurdu?', ['İkisi iç ters açıdır.'], '36°'),
    dene('İki açısı 90° ve 27° olan üçgenin üçüncü açısı kaç derecedir?', '63°') + dene('Üç açısı birbirine eşit olan üçgende bir açı kaç derecedir?', '60°')
    + dene('İki açısı 120° ve 25° olan üçgenin üçüncü açısı kaç derecedir?', '35°')
    + hata('Büyük bir üçgenin iç açıları toplamı', '360°', '180°', 'Üçgen büyüse de küçülse de toplam değişmez.'))


# ================= 6. Dış açılar =================
def dis_model():
    a, b, c = (60, 208), (270, 208), (210, 62)
    ks = [a, b, c]
    g = [cok(ks, '#fff')]
    dislar = []
    for i, (p, q, r, d) in enumerate(((c, a, b, (KA, K)), (a, b, c, (AA, A)), (b, c, a, (MA, MOR)))):
        # p->q kenarının q'dan öteye uzantısı ile q->r kenarı arasındaki dış açı
        u, v = aci_yonu(p, q), aci_yonu(q, r)
        assert (v - u) % 360 < 180
        g.append(aci(q, (u, v), 28, *d, m='xyz'[i], mr=43, yr=d[1], boy=17))
        g.append(cz(*q, *yon(q, 56, u), KOYU, 2, True))
        dislar.append((v - u) % 360)
    assert abs(sum(dislar) - 360) < 1e-6
    g.append(cok(ks, 'none'))
    g.append(f'<path d="M352 130h40" stroke="{K}" stroke-width="3"/><path d="M406 130l-16 -8v16z" fill="{K}"/>')
    o, bas = (520, 130), 0
    for i, (d, renk) in enumerate(zip(dislar, ((KA, K), (AA, A), (MA, MOR)))):
        g.append(aci(o, (bas, bas + d), 72, *renk, m='xyz'[i], mr=46, yr=renk[1], boy=18))
        bas += d
    g.append(daire(*o, 4))
    g.append(yazi(520, 232, 'x + y + z = 360° (tam bir tur)', A, 15) + yazi(170, 276, 'Kenarı uzat: dış açı oluşur.', KK, 14))
    return ''.join(g)


S6 = svg(660, 284, dis_model())
assert 180 - 64 == 116 and 45 + 68 == 113 and 180 - 35 == 145 and 30 + 50 == 80
B6 = kutu(6, 'Üçgenin Dış Açıları',
    'Bir kenar uzatılınca köşede dış açı oluşur: iç açı + dış açı = 180°. Her köşeden birer dış açının toplamı 360°’dir.',
    S6 + not_('Bir dış açı, kendisine <b>komşu olmayan</b> iki iç açının toplamına eşittir (ikisi de iç açıyı 180°’ye tamamlar).'),
    ornek(1, 'Bir köşedeki iç açı 64°. O köşedeki dış açı kaç derece?', ['180 − 64'], '116°'),
    ornek(2, 'İki iç açı 45° ve 68°. Üçüncü köşedeki dış açı kaç derece?', ['45 + 68'], '113°'),
    dene('İç açısı 90° olan köşedeki dış açı kaç derecedir?', '90°') + dene('Eşkenar üçgenin bir dış açısı kaç derecedir?', '120°')
    + dene('Dış açısı 35° olan köşedeki iç açı kaç derecedir?', '145°')
    + hata('İç açısı 50° olan köşedeki dış açı', '310°', '130°', 'Dış açı, iç açıyı 360°’ye değil 180°’ye tamamlar.'))


# ================= 7. Dörtgenler =================
def dortgenler():
    g = []
    h = 76
    veri = [('Yamuk', 'en az bir çift', 'paralel kenar', (30, 150), (62, 118)),
            ('Paralelkenar', 'iki çift paralel kenar', 'kesenler de paralel', (20, 126), (58, 164)),
            ('Eşkenar dörtgen', 'paralelkenar +', '4 kenar eşit', None, None),
            ('Dikdörtgen', 'paralelkenar +', '4 açı 90°', (44, 156), (44, 156)),
            ('Kare', 'dikdörtgen +', '4 kenar eşit', (62, 138), (62, 138))]
    yer = [(6, 4), (226, 4), (446, 4), (116, 190), (336, 190)]
    for (ad, s1, s2, alt, ust), (x, y) in zip(veri, yer):
        y1, y2 = y + 42, y + 42 + h
        if alt is None:       # kenar = 95: eğik kenarın yatay bileşeni √(95² − 76²) = 57
            yatay = math.sqrt(95 ** 2 - h ** 2)
            alt, ust = (26, 121), (26 + yatay, 121 + yatay)
        p = [(x + alt[0], y2), (x + alt[1], y2), (x + ust[1], y1), (x + ust[0], y1)]
        g.append(kart(x, y, 208, 180) + yazi(x + 104, y + 22, ad, KK, 16))
        g.append(cok(p, KA, 'none'))
        g.append(cz(x + 10, y1, x + 198, y1, K, 2.4) + cz(x + 10, y2, x + 198, y2, K, 2.4))
        for a, b in ((p[0], p[3]), (p[1], p[2])):
            u = aci_yonu(a, b)
            g.append(cz(*yon(a, 10, u + 180), *yon(b, 10, u), KOYU, 2.4))
        g.append(yazi(x + 104, y + 152, s1, SOLUK, 12.5) + yazi(x + 104, y + 170, s2, A, 13))
    return ''.join(g)


S7 = svg(660, 374, dortgenler())
B7 = kutu(7, 'Paralel Doğrulardan Dörtgenler',
    'İki paralel doğruyu iki kesen keserse aralarında bir dörtgen kalır. Kesenlerin duruşu dörtgenin adını belirler.',
    S7,
    ornek(1, 'Kesenler birbirine paralel ve paralel doğrulara dik. Hangi dörtgen kesinlikle oluşur?', ['4 açı 90° olur.'], 'Dikdörtgen'),
    ornek(2, 'Paralelkenarın 4 kenarı eşit ama açıları 90° değil. Adı nedir?', ['Kenarlar eşit, açılar dik değil.'], 'Eşkenar dörtgen'),
    dene('Kare aynı zamanda paralelkenar mıdır?', 'evet') + dene('4 açısı 90° ve 4 kenarı eşit dörtgene ne denir?', 'kare')
    + dene('Paralelkenarın bir kenarı 8 cm ise karşısındaki kenar kaç cm’dir?', '8 cm')
    + hata('Eşkenar dörtgenin açıları 90° olmak zorunda mı?', 'Evet', 'Hayır', 'Yalnız kenarlarının eşit olması gerekir.'))


# ================= 8. Yamuk ve paralelkenarda açılar =================
def acilar8():
    g = []
    for x, ad, p, alt in ((6, 'Paralelkenar', [(56, 190), (216, 190), (276, 76), (116, 76)], 'karşılıklı açılar eşit'),
                          (336, 'Yamuk ([AB] // [DC])', [(40, 190), (286, 190), (222, 76), (112, 76)], 'yan kenarın iki ucu: 180°')):
        p = [(x + a, b) for a, b in p]
        a_, b_, c_, d_ = p
        g.append(kart(x, 6, 318, 236) + yazi(x + 159, 32, ad, KK, 16) + cok(p, '#fff'))
        g.append(cz(x + 10, 190, x + 308, 190, K, 1.6, True) + cz(x + 10, 76, x + 308, 76, K, 1.6, True))
        al, de = ic_aci(b_, a_, d_), ic_aci(a_, d_, c_)
        g.append(aci(a_, al, 28, AA, A, 'A', 16 + 28, A) + aci(d_, de, 28, KA, K, 'D', 44, K))
        if ad[0] == 'P':
            g.append(aci(c_, ic_aci(d_, c_, b_), 28, AA, A, 'C', 44, A) + aci(b_, ic_aci(c_, b_, a_), 28, KA, K, 'B', 44, K))
        else:
            g.append(yazi(b_[0] + 2, b_[1] + 18, 'B', KK, 15) + yazi(c_[0] + 8, c_[1] - 8, 'C', KK, 15))
        g.append(cok(p, 'none'))
        g.append(yazi(x + 159, 232, alt, A, 14))
    g.append(yazi(330, 270, 'Neden? Paralel kenarlar arasında yan kenar bir kesendir:', KK, 14))
    g.append(yazi(330, 292, 'A ile D’nin toplamı 180° eder.', A, 16))
    return ''.join(g)


S8 = svg(660, 300, acilar8())
assert 180 - 73 == 107 and 180 - 55 == 125 and 180 - 80 == 100 and 180 - 134 == 46
B8 = kutu(8, 'Yamuk ve Paralelkenarda Açılar',
    'Paralel iki kenarı birleştiren kenarın uçlarındaki iki açının toplamı 180°’dir.',
    S8,
    ornek(1, 'ABCD paralelkenarında A açısı 73°. B açısı kaç derece?', ['180 − 73'], '107°'),
    ornek(2, 'ABCD yamuğunda [AB] // [DC], A = 55°, B = 80°. D ve C kaç derece?', ['D = 180 − 55', 'C = 180 − 80'], '125° ve 100°'),
    dene('Paralelkenarın bir açısı 118° ise karşısındaki açı kaç derecedir?', '118°') + dene('Paralelkenarın bir açısı 90° ise öbür üçü kaç derecedir?', 'hepsi 90°')
    + dene('[AB] // [DC] olan yamukta D = 134° ise A kaç derecedir?', '46°')
    + hata('Her yamukta karşılıklı açılar eşit midir?', 'Evet', 'Hayır', 'Bu özellik paralelkenara aittir; yamukta genelde sağlanmaz.'))


# ================= 9. Köşegenler =================
def kosegen():
    g = []
    veri = [('Paralelkenar', [(16, 118), (108, 118), (146, 50), (54, 50)]), ('Dikdörtgen', [(22, 118), (140, 118), (140, 50), (22, 50)]),
            ('Eşkenar dörtgen', [(10, 84), (81, 122), (152, 84), (81, 46)]), ('Kare', [(44, 124), (118, 124), (118, 50), (44, 50)])]
    for i, (ad, p) in enumerate(veri):
        x = 3 + i * 165
        p = [(x + a, b) for a, b in p]
        o = ((p[0][0] + p[2][0]) / 2, (p[0][1] + p[2][1]) / 2)
        assert abs(o[0] - (p[1][0] + p[3][0]) / 2) < 1e-6 and abs(o[1] - (p[1][1] + p[3][1]) / 2) < 1e-6
        g.append(kart(x, 4, 159, 136) + yazi(x + 80, 26, ad, KK, 14) + cok(p))
        g.append(cz(*p[0], *p[2], A, 2.6) + cz(*p[1], *p[3], MOR, 2.6) + daire(*o, 4))
        if i >= 2:
            a = aci_yonu(o, p[2])
            s, t = yon(o, 10, a), yon(o, 10, a + 90)
            g.append(f'<path d="M{s[0]:.1f} {s[1]:.1f}L{s[0]+t[0]-o[0]:.1f} {s[1]+t[1]-o[1]:.1f}L{t[0]:.1f} {t[1]:.1f}" fill="none" stroke="{KOYU}" stroke-width="1.6"/>')
    # tablo
    xs = [6, 210, 360, 510]
    g.append(f'<rect x="6" y="150" width="648" height="34" rx="6" fill="{KK}"/>')
    for x, m in zip((108, 285, 435, 582), ('Köşegenler', 'birbirini ortalar', 'eşittir', 'dik kesişir')):
        g.append(yazi(x, 172, m, '#fff', 14))
    for r, (ad, v) in enumerate((('Paralelkenar', (1, 0, 0)), ('Dikdörtgen', (1, 1, 0)), ('Eşkenar dörtgen', (1, 0, 1)), ('Kare', (1, 1, 1)))):
        y = 184 + r * 30
        g.append(f'<rect x="6" y="{y}" width="648" height="30" fill="{"#ecf9fb" if r % 2 else "#fff"}" stroke="#b4dde4"/>')
        g.append(yazi(20, y + 20, ad, KK, 14, 'start'))
        for x, val in zip((285, 435, 582), v):
            g.append(yazi(x, y + 21, '✓' if val else '✗', '#12894f' if val else '#d02a2a', 18))
    return ''.join(g)


S9 = svg(660, 306, kosegen())
assert 2 * 6 == 12 and 18 / 2 == 9
B9 = kutu(9, 'Dörtgenlerde Köşegenler',
    'Birbirini ortalayan köşegenler paralelkenar oluşturur; ayrıca eşitse dikdörtgen, dikse eşkenar dörtgen, ikisi de ise kare olur.',
    S9 + not_('Tabloda ✓: her zaman öyledir. ✗: her zaman öyle olmak zorunda değildir.<br>“Ortalamak”: kesişme noktasının iki köşegeni de tam ortadan ikiye bölmesidir.'),
    ornek(1, 'ABCD paralelkenarında köşegenler O’da kesişiyor. |AO| = 6 cm ise |AC| kaç cm?', ['2 × 6'], '12 cm'),
    ornek(2, 'ABCD dikdörtgeninde |AC| = 18 cm. |BO| kaç cm? (O: kesişme noktası)', ['|BD| = 18', '18 ÷ 2'], '9 cm'),
    dene('Tablodaki üç özelliğin üçünü de taşıyan dörtgen hangisidir?', 'kare') + dene('Eşkenar dörtgenin köşegenleri arasındaki açı kaç derecedir?', '90°')
    + dene('Dikdörtgende |AC| = 7 cm ise |BD| kaç cm’dir?', '7 cm')
    + hata('Her paralelkenarın köşegenleri eşit midir?', 'Evet', 'Hayır', 'Eğik bir paralelkenarda köşegenin biri uzun, öbürü kısadır.'))


# ================= 10. Açı problemleri =================
def zikzak():
    y1, y2 = 40, 232
    p = (300, 136)
    a = (p[0] - (p[1] - y1) / math.tan(math.radians(35)), y1)
    b = (p[0] - (y2 - p[1]) / math.tan(math.radians(48)), y2)
    g = [aci(a, (aci_yonu(a, p), 0), 40, AA, A, '30°', 62, A), aci(b, (0, aci_yonu(b, p)), 34, KA, K, '45°', 55, K),
         aci(p, (aci_yonu(p, a), 180), 36, AA, A, '30°', 56, A),
         aci(p, (180, aci_yonu(p, b)), 30, KA, K, '45°', 50, K),
         cz(40, y1, 440, y1, K, 3.2), cz(40, y2, 440, y2, K, 3.2), cz(40, p[1], 440, p[1], MOR, 2, True),
         cz(*a, *p, KOYU, 3), cz(*p, *b, KOYU, 3), daire(*a, 4.5), daire(*p, 4.5), daire(*b, 4.5),
         yazi(30, y1 + 5, 'a', K, 16), yazi(30, y2 + 5, 'b', K, 16), yazi(446, p[1] + 5, 'c', MOR, 16, 'start'),
         yazi(p[0] + 14, p[1] + 26, 'P', KK, 16),
         kart(480, 46, 174, 176), yazi(567, 72, 'a // b', KK, 16), yazi(567, 102, '1. P’den c // a çiz', KK, 12.5),
         yazi(567, 130, '2. İç ters açıları', KK, 12.5), yazi(567, 147, 'P’ye taşı', KK, 12.5), yazi(567, 176, '3. Topla:', KK, 12.5),
         yazi(567, 206, '30° + 45° = 75°', A, 17)]
    return ''.join(g)


S10 = svg(660, 262, zikzak())
assert 30 + 45 == 75 and (180 - 90) / 2 == 45 and 22 + 51 == 73 and 180 - 68 == 112 and 180 - 100 - 35 == 45
B10 = kutu(10, 'Açı Problemleri',
    'Bilinen açıyı işaretle; ters, yöndeş, iç ters açılarla ve 180° kuralıyla adım adım aranan açıya yürü.',
    S10 + not_('Şekilde paralel yoksa ve işine yarayacaksa bir paralel de <b>sen</b> çizebilirsin.'),
    ornek(1, 'Yukarıdaki kırık çizgide P köşesindeki açı kaç derece?', ['30 + 45'], '75°'),
    ornek(2, 'Karenin bir köşegeni bir kenarla kaç derecelik açı yapar?', ['İkizkenar dik üçgen:', '(180 − 90) ÷ 2'], '45°'),
    dene('Aynı şekilde açılar 22° ve 51° olsaydı P’deki açı kaç derece olurdu?', '73°')
    + dene('Paralelkenarın bir açısı 68° ise komşu köşesindeki dış açı kaç derecedir?', '68°')
    + dene('Üçgenin bir dış açısı 100°, komşu olmayan bir iç açısı 35°. Üçgenin açıları nelerdir?', '35°, 65°, 80°')
    + hata('Ölçüsü verilmeyen açıyı bulurken', 'Açıölçerle ölçmek', 'Kuralla bulmak', 'Şekiller ölçekli olmayabilir; bakarak ya da ölçerek karar verme.'))

yaz(D, PID, 'Geometrik Şekiller', 'Geometrik Şekiller – Konu Özeti',
    ['Paralel doğrular ve kesen', 'Yöndeş ve ters açılar', 'Üçgende açılar', 'Dörtgenler', 'Köşegenler'],
    '', 'GEOMETRİK ŞEKİLLER', [[B1], [B2], [B3], [B4], [B5], [B6], [B7], [B8], [B9], [B10]], sinav='', ders='6. Sınıf Matematik', tema='lgs')
