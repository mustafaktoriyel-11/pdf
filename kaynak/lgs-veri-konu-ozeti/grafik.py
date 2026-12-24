"""LGS Veri Analizi: sütun, çizgi ve daire grafiği SVG parçaları (özet, test ve yazı ortak kullanır)."""
import math

K, KK, AMBER, AK, MOR, KOYU, SOLUK, IZGARA = '#007A91', '#00525F', '#f2b441', '#8a5a00', '#5b4a86', '#1d2b30', '#5f7378', '#cfe3e7'
# (dolgu, kenar, yazı): 0 koyu turkuaz, 1 amber, 2 taralı açık
STIL = [(K, KK, KK), (AMBER, AK, AK), ('#ece6f6', MOR, MOR)]


def yazi(x, y, m, boy=13, renk=KK, hiza='middle', kalin=700):
    return (f'<text x="{x:g}" y="{y:g}" text-anchor="{hiza}" font-family="DejaVu Sans" font-size="{boy}" '
            f'font-weight="{kalin}" fill="{renk}">{m}</text>')


def cz(a, b, c, d, renk=KOYU, kal=1.4, kesik=''):
    ek = f' stroke-dasharray="{kesik}"' if kesik else ''
    return f'<line x1="{a:.1f}" y1="{b:.1f}" x2="{c:.1f}" y2="{d:.1f}" stroke="{renk}" stroke-width="{kal}"{ek}/>'


def dik(x, y, w, h, dolgu='#fff', renk=KK, kal=1.4, rx=0):
    return (f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{dolgu}" '
            f'stroke="{renk}" stroke-width="{kal}"/>')


def cubuk(x, y, w, h, i):
    """i. veri grubunun sütunu; üçüncü grup taralıdır (siyah-beyaz çoktıda da ayrılır)."""
    d, r, _ = STIL[i]
    g = dik(x, y, w, h, d, r, 1.3)
    if i == 2:
        t = 6
        while t < w + h:
            # x+y sabit doğrular, dikdörtgene kırpılmış
            x1, x2 = max(0, t - h), min(w, t)
            g += cz(x + x1, y + t - x1, x + x2, y + t - x2, r, 1)
            t += 7
    return g


def anahtar(x, y, adlar, ara=92, boy=12.5, cizgi=False):
    g = ''
    for i, ad in enumerate(adlar):
        px = x + i * ara
        if cizgi:
            g += cz(px, y - 4, px + 24, y - 4, STIL[i][1] if i else K, 2.6, ['', '7 4', '2 3'][i]) + isaretci(px + 12, y - 4, i)
            g += yazi(px + 30, y, ad, boy, KOYU, 'start')
        else:
            g += cubuk(px, y - 11, 13, 13, i) + yazi(px + 19, y, ad, boy, KOYU, 'start')
    return g


def eksen(x, y, w, h, ymax, adim, y_ad='', sayi=True, ymin=0):
    """(x, y) çizim alanının sol üst köşesi. Dönüş: (parçalar, Y(değer) fonksiyonu)."""
    assert (ymax - ymin) % adim == 0
    Y = lambda v: y + h - (v - ymin) / (ymax - ymin) * h
    g = ''
    for v in range(ymin, ymax + 1, adim):
        if v > ymin:
            g += cz(x, Y(v), x + w, Y(v), IZGARA, 1)
        if sayi:
            g += yazi(x - 7, Y(v) + 4, str(v), 12, KOYU, 'end')
    g += cz(x, y - 8, x, y + h, KOYU, 1.6) + cz(x, y + h, x + w, y + h, KOYU, 1.6)
    if y_ad:
        g += yazi(x - 4, y - 14, y_ad, 12, SOLUK, 'start')
    return g, Y


def sutun(x, y, w, h, kat, seriler, ymax, adim, y_ad='', sayi=True, ymin=0, deger=False, en=0.62, boy=12.5, bos=()):
    """kat: kategori adları; seriler: [[değerler], ...] (en çok 3). bos: {(seri, kategori)} '?' olarak kesik çizilir."""
    assert 1 <= len(seriler) <= 3
    g, Y = eksen(x, y, w, h, ymax, adim, y_ad, sayi, ymin)
    gw = w / len(kat)
    bw = gw * en / len(seriler)
    for j, ad in enumerate(kat):
        x0 = x + j * gw + gw * (1 - en) / 2
        for i, s in enumerate(seriler):
            v, bx = s[j], x0 + i * bw
            assert ymin <= v <= ymax
            if (i, j) in bos:
                # yalnız '?': kesik sütun çizilirse boyu cevabı yanlış sezdirir
                g += yazi(bx + bw / 2, y + h - 8, '?', 18)
                continue
            g += cubuk(bx, Y(v), bw, Y(ymin) - Y(v), i)
            if deger:
                g += yazi(bx + bw / 2, Y(v) - 5, str(v), 12.5, STIL[i][2])
        g += yazi(x + j * gw + gw / 2, y + h + 17, ad, boy, KOYU)
    return g


def isaretci(x, y, i):
    r = STIL[i][1] if i else K
    if i == 0:
        return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.6" fill="{K}" stroke="{KK}" stroke-width="1.2"/>'
    if i == 1:
        return dik(x - 4.6, y - 4.6, 9.2, 9.2, AMBER, r, 1.4)
    return f'<path d="M{x:.1f} {y - 6:.1f}l5.6 10h-11.2z" fill="#fff" stroke="{r}" stroke-width="1.8"/>'


def cizgi(x, y, w, h, kat, seriler, ymax, adim, y_ad='', sayi=True, ymin=0, boy=12.5):
    assert 1 <= len(seriler) <= 3
    g, Y = eksen(x, y, w, h, ymax, adim, y_ad, sayi, ymin)
    gw = w / len(kat)
    X = lambda j: x + j * gw + gw / 2
    for j, ad in enumerate(kat):
        g += cz(X(j), y + h, X(j), y + h + 4, KOYU, 1.2) + yazi(X(j), y + h + 18, ad, boy, KOYU)
    for i, s in enumerate(seriler):
        r = STIL[i][1] if i else K
        for j in range(len(s) - 1):
            g += cz(X(j), Y(s[j]), X(j + 1), Y(s[j + 1]), r, 2.6, ['', '7 4', '2 3'][i])
        for j, v in enumerate(s):
            assert ymin <= v <= ymax
            g += isaretci(X(j), Y(v), i)
    return g


def nokta(cx, cy, r, aci):
    """saat 12'den başlayıp saat yönünde aci derece."""
    t = math.radians(aci - 90)
    return cx + r * math.cos(t), cy + r * math.sin(t)


def pasta(cx, cy, r, dilimler, boy=13):
    """dilimler: [(açı, dolgu, iç yazı, dış yazı)]; açılar toplamı 360."""
    assert abs(sum(d[0] for d in dilimler) - 360) < 1e-6
    g, a = '', 0
    yazilar = ''
    for aci, dolgu, ic, dis in dilimler:
        x1, y1 = nokta(cx, cy, r, a)
        x2, y2 = nokta(cx, cy, r, a + aci)
        g += (f'<path d="M{cx} {cy}L{x1:.1f} {y1:.1f}A{r} {r} 0 {int(aci > 180)} 1 {x2:.1f} {y2:.1f}Z" '
              f'fill="{dolgu}" stroke="{KK}" stroke-width="1.5"/>')
        orta = a + aci / 2
        renk = '#fff' if dolgu in (K, KK, MOR) else KOYU
        if ic:
            ix, iy = nokta(cx, cy, r * .64, orta)
            yazilar += yazi(ix, iy + 4.5, ic, boy, renk)
        if dis:
            dx, dy = nokta(cx, cy, r + 9, orta)
            s = math.sin(math.radians(orta))
            hiza = 'start' if s > .25 else 'end' if s < -.25 else 'middle'
            c = math.cos(math.radians(orta))
            yazilar += yazi(dx, dy + 4.5 + (5 if c < -.8 else -2 if c > .8 else 0), dis, boy, KOYU, hiza)
        a += aci
    return g + yazilar


def dik_aci(cx, cy, b=11):
    """merkezde, saat 12 ile 3 arasındaki dik açı işareti."""
    return f'<path d="M{cx} {cy - b}h{b}v{b}" fill="none" stroke="{KOYU}" stroke-width="1.4"/>'
