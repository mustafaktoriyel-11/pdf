"""Birim küp yapıları, görünümler, prizma ve açınım çizimleri (özet, test ve yazı ortak kullanır).
Yapı = yükseklik planı H: satır 0 ARKA, son satır ÖN; sütunlar soldan sağa (üstten görünümle aynı düzen)."""
K, KK, DOLGU, ACIK, YAN, KOYU, SOLUK = '#007A91', '#00525F', '#c9ecf1', '#ecf9fb', '#8fcdd8', '#222', '#5f7378'
A, AA = '#a86400', '#ffe6a8'


def svg(w, h, *g, sinif='graf'):
    return (f'<svg class="{sinif}" viewBox="0 0 {w:g} {h:g}" width="{w:g}" height="{h:g}" '
            f'font-family="DejaVu Sans">{"".join(g)}</svg>')


def grup(x, y, ic, olcek=1):
    ek = f' scale({olcek:g})' if olcek != 1 else ''
    return f'<g transform="translate({x:g} {y:g}){ek}">{ic}</g>'


def yazi(x, y, m, boy=14, renk=KK, hiza='middle'):
    return (f'<text x="{x:g}" y="{y:g}" text-anchor="{hiza}" font-family="DejaVu Sans" font-size="{boy:g}" '
            f'font-weight="700" fill="{renk}">{m}</text>')


def cz(a, b, c, d, renk=KK, kal=1.4, kesik=False):
    ek = ' stroke-dasharray="4 3"' if kesik else ''
    return f'<line x1="{a:g}" y1="{b:g}" x2="{c:g}" y2="{d:g}" stroke="{renk}" stroke-width="{kal:g}"{ek}/>'


def dik(x, y, w, h, dolgu=DOLGU, renk=KK, kal=1.4, rx=0):
    return (f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{rx:g}" fill="{dolgu}" '
            f'stroke="{renk}" stroke-width="{kal:g}"/>')


def cok(ps, dolgu=DOLGU, renk=KK, kal=1.4):
    return (f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in ps)}" fill="{dolgu}" stroke="{renk}" '
            f'stroke-width="{kal:g}" stroke-linejoin="round"/>')


def ok(x1, y1, x2, y2, renk=A, kal=2.2):
    import math
    t = math.atan2(y2 - y1, x2 - x1)
    u = [(x2, y2)] + [(x2 - 9 * math.cos(t + s), y2 - 9 * math.sin(t + s)) for s in (.45, -.45)]
    return cz(x1, y1, x2 - 5 * math.cos(t), y2 - 5 * math.sin(t), renk, kal) + cok(u, renk, renk, .5)


# ---------- yapı ve görünümler ----------
def onden(H):
    return [max(r[c] for r in H) for c in range(len(H[0]))]


def sagdan(H):
    """sağdan bakınca soldan sağa: önden arkaya."""
    return [max(r) for r in reversed(H)]


def ustten(H):
    return [[1 if h else 0 for h in r] for r in H]


def kup_sayisi(H):
    return sum(map(sum, H))


def yapi(H, s=24, etiket=False, tam=False):
    """eğik (perspektifsiz) çizim; (w, h, ic) döndürür. Arka sıralar ön sıralardan alçak olamaz (gizli küp kalmaz)."""
    D, G = len(H), len(H[0])
    assert all(H[r][c] >= H[r + 1][c] for r in range(D - 1) for c in range(G)), ('arkada saklanan sütun', H)
    dx, dy = .5 * s, .42 * s
    yuzler, xs, ys = [], [], []

    def P(x, z, d):
        return (x * s + d * dx, -z * s - d * dy)

    for d in range(D - 1, -1, -1):
        r = H[D - 1 - d]
        for x in range(G):
            for z in range(r[x]):
                for ps, renk in (([P(x, z + 1, d), P(x + 1, z + 1, d), P(x + 1, z + 1, d + 1), P(x, z + 1, d + 1)], ACIK),
                                 ([P(x + 1, z, d), P(x + 1, z, d + 1), P(x + 1, z + 1, d + 1), P(x + 1, z + 1, d)], YAN),
                                 ([P(x, z, d), P(x + 1, z, d), P(x + 1, z + 1, d), P(x, z + 1, d)], DOLGU)):
                    yuzler.append((ps, renk))
                    xs += [p[0] for p in ps]
                    ys += [p[1] for p in ps]
    x0, y0 = min(xs) - 2, min(ys) - 2
    w, h = max(xs) - x0 + 2, max(ys) - y0 + 2
    ic = ''.join(cok([(a - x0, b - y0) for a, b in ps], renk, KK, 1.2) for ps, renk in yuzler)
    if etiket:
        taban = max(y for y in ys) - y0
        orta = G * s / 2 - x0
        sag = G * s - x0 + 2
        ic += ok(orta, taban + 30, orta, taban + 8) + yazi(orta, taban + 45, 'ÖN', 13, A)
        yy = taban - s * .45
        uc = w + 8
        ic += ok(uc + 28, yy, uc, yy) + yazi(uc + 32, yy + 5, 'SAĞ', 13, A, 'start')
        h += 50
        w = uc + 68
    return w, h, ic


def yapi_svg(H, s=24, etiket=False):
    w, h, ic = yapi(H, s, etiket)
    return svg(w, h, ic)


def sutunlar(v, s=18, yuk=None, renk=DOLGU):
    """görünüm: v[i] yüksekliğinde bitişik kare sütunları. (w, h, ic)"""
    yuk = yuk or max(v)
    ic = ''.join(dik(1 + i * s, 1 + (yuk - 1 - z) * s, s, s, renk) for i, n in enumerate(v) for z in range(n))
    return len(v) * s + 2, yuk * s + 2, ic


def plan(M, s=18, sayi=False, renk=DOLGU, bos=False):
    """üstten görünüm; sayi=True ise hücreye küp sayısı yazılır."""
    ic = ''
    for r, sat in enumerate(M):
        for c, h in enumerate(sat):
            if h:
                ic += dik(1 + c * s, 1 + r * s, s, s, renk)
                if sayi:
                    ic += yazi(1 + c * s + s / 2, 1 + r * s + s / 2 + s * .17, h, s * .48)
            elif bos:
                ic += dik(1 + c * s, 1 + r * s, s, s, '#fff', '#b4d3d9', 1)
    return len(M[0]) * s + 2, len(M) * s + 2, ic


def gor_svg(v, s=16, yuk=None):
    w, h, ic = sutunlar(v, s, yuk)
    return svg(w, h, ic)


def plan_svg(M, s=18, sayi=False):
    w, h, ic = plan(M, s, sayi)
    return svg(w, h, ic)


# ---------- prizma ----------
def prizma(a, b, c, dx=None, dy=None, yuz=(DOLGU, ACIK, YAN)):
    """ön yüz a×c piksel, derinlik b piksel (eğik). (w, h, ic, noktalar)"""
    dx = b * .7 if dx is None else dx
    dy = b * .55 if dy is None else dy
    x, y = 1, dy + 1
    ic = (cok([(x, y), (x + dx, y - dy), (x + a + dx, y - dy), (x + a, y)], yuz[1])
          + cok([(x + a, y), (x + a + dx, y - dy), (x + a + dx, y + c - dy), (x + a, y + c)], yuz[2])
          + dik(x, y, a, c, yuz[0]))
    return a + dx + 2, c + dy + 2, ic


def izgarali(nx, ny, nz, s=22, dolu=None):
    """nx×ny×nz birim küpten prizma. (w, h, ic)"""
    H = [[nz] * nx for _ in range(ny)]
    return yapi(H, s)


# ---------- küp açınımı ----------
def kup_olur(hucre):
    """6 karelik açınım küpe katlanır mı: küpü hücreler üzerinde yuvarlayıp yüzleri say."""
    hucre = set(hucre)
    assert len(hucre) == 6
    # (alt, üst, kuzey, güney, doğu, batı)
    def don(f, yon):
        alt, ust, k, g, d, b = f
        return {(1, 0): (d, b, k, g, ust, alt), (-1, 0): (b, d, k, g, alt, ust),
                (0, -1): (k, g, ust, alt, d, b), (0, 1): (g, k, alt, ust, d, b)}[yon]
    bas = next(iter(hucre))
    gor, yigin = {bas: (0, 1, 2, 3, 4, 5)}, [bas]
    while yigin:
        c, r = yigin.pop()
        for dc, dr in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            n = (c + dc, r + dr)
            if n in hucre and n not in gor:
                gor[n] = don(gor[(c, r)], (dc, dr))
                yigin.append(n)
    assert len(gor) == 6, 'bağlantısız'
    return len({f[0] for f in gor.values()}) == 6


def acinim(hucre, s=15):
    w = (max(c for c, _ in hucre) + 1) * s + 2
    h = (max(r for _, r in hucre) + 1) * s + 2
    return w, h, ''.join(dik(1 + c * s, 1 + r * s, s, s) for c, r in hucre)
