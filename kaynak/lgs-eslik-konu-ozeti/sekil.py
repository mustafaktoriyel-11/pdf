"""Eşlik ve Benzerlik şekilleri (özet, test ve blog ortak): gerçek ölçülerden koordinat, tek ölçekle çizim."""
from math import cos, sin, radians, degrees, acos, hypot, dist

K, KK, DOLGU, ACIK, KOYU = '#007A91', '#00525F', '#d4eef2', '#ecf9fb', '#222'
AMBER, AMBERZ, SOLUK = '#a86400', '#ffe6a8', '#5f7378'


# ---------- geometri (birim cinsinden, y yukarı) ----------
def ucgen(c, a, b):
    """|AB|=c, |BC|=a, |CA|=b → [A, B, C]."""
    assert a + b > c and a + c > b and b + c > a
    x = (b * b + c * c - a * a) / (2 * c)
    return [(0, 0), (c, 0), (x, (b * b - x * x) ** .5)]


def cokgen_aci(acilar, k1, k2=None):
    """iç açıları (A, B, C, ...) verilen dışbükey çokgen; ilk n−2 kenar verilir, son iki kenar kapanıştan bulunur."""
    n = len(acilar)
    assert sum(acilar) == 180 * (n - 2)
    bilinen = [k1, k2] if k2 is not None else list(k1) if isinstance(k1, (list, tuple)) else [k1]
    assert len(bilinen) == n - 2
    yon, t = [], 0
    for i in range(n):
        yon.append((cos(radians(t)), sin(radians(t))))
        t += 180 - acilar[(i + 1) % n]
    sx = sum(l * yon[i][0] for i, l in enumerate(bilinen))
    sy = sum(l * yon[i][1] for i, l in enumerate(bilinen))
    (a, c), (b, d) = yon[n - 2], yon[n - 1]
    det = a * d - b * c
    u, v = (-sx * d + sy * b) / det, (-a * sy + c * sx) / det
    assert u > 0 and v > 0
    p = [(0, 0)]
    for i, l in enumerate(bilinen + [u]):
        p.append((p[-1][0] + l * yon[i][0], p[-1][1] + l * yon[i][1]))
    return p


def aci(p, i):
    a, o, b = p[i - 1], p[i], p[(i + 1) % len(p)]
    u, v = (a[0] - o[0], a[1] - o[1]), (b[0] - o[0], b[1] - o[1])
    return degrees(acos(max(-1, min(1, (u[0] * v[0] + u[1] * v[1]) / hypot(*u) / hypot(*v)))))


def kenarlar(p):
    return [dist(p[i], p[(i + 1) % len(p)]) for i in range(len(p))]


def dondur(p, t):
    c, s = cos(radians(t)), sin(radians(t))
    return [(x * c - y * s, x * s + y * c) for x, y in p]


def ayna(p):
    return [(-x, y) for x, y in p]


def buyut(p, k):
    return [(x * k, y * k) for x, y in p]


def yerlestir(sekiller, x, y, w, h, bosluk=46, olcek=None):
    """sekilleri yan yana, TEK ölçekle (boyut oranı doğru kalır), (x,y,w,h) kutusuna yerleştirir; piksel noktaları döner."""
    gen = [max(a for a, _ in s) - min(a for a, _ in s) for s in sekiller]
    yuk = [max(b for _, b in s) - min(b for _, b in s) for s in sekiller]
    m = min((w - bosluk * (len(sekiller) - 1)) / sum(gen), h / max(yuk))
    if olcek:
        m = min(m, olcek)
    cx = x + (w - sum(gen) * m - bosluk * (len(sekiller) - 1)) / 2
    alt = y + h - (h - max(yuk) * m) / 2
    cikti = []
    for s, g in zip(sekiller, gen):
        x0, y0 = min(a for a, _ in s), min(b for _, b in s)
        cikti.append([(cx + (a - x0) * m, alt - (b - y0) * m) for a, b in s])
        cx += g * m + bosluk
    return cikti


# ---------- SVG (piksel) ----------
def svg(w, h, *g, sinif='graf'):
    return f'<svg class="{sinif}" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{"".join(g)}</svg>'


def yazi(x, y, m, boy=15, renk=KK, hiza='middle'):
    return (f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{hiza}" font-family="DejaVu Sans" font-size="{boy}" '
            f'font-weight="700" fill="{renk}">{m}</text>')


def cz(a, b, renk=KK, kal=1.6, kesik=False):
    ek = ' stroke-dasharray="5 4"' if kesik else ''
    return (f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="{renk}" '
            f'stroke-width="{kal}" stroke-linecap="round"{ek}/>')


def cokgen(p, dolgu=DOLGU, renk=KK, kal=2):
    return (f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in p)}" fill="{dolgu}" stroke="{renk}" '
            f'stroke-width="{kal}" stroke-linejoin="round"/>')


def daire(c, r, dolgu=KK, renk=KK, kal=1.4):
    return f'<circle cx="{c[0]:.1f}" cy="{c[1]:.1f}" r="{r}" fill="{dolgu}" stroke="{renk}" stroke-width="{kal}"/>'


def _disari(p, i):
    """i. kenarın dışa dönük birim normali."""
    a, b = p[i], p[(i + 1) % len(p)]
    dx, dy = b[0] - a[0], b[1] - a[1]
    l = hypot(dx, dy)
    nx, ny = dy / l, -dx / l
    alan = sum(p[j][0] * p[(j + 1) % len(p)][1] - p[(j + 1) % len(p)][0] * p[j][1] for j in range(len(p)))
    if alan < 0:
        nx, ny = -nx, -ny
    return nx, ny


def koseler(p, adlar, boy=15, ara=13, renk=KOYU):
    g = ''
    n = len(p)
    for i, ad in enumerate(adlar):
        if not ad:
            continue
        a, b = _disari(p, (i - 1) % n), _disari(p, i)
        vx, vy = a[0] + b[0], a[1] + b[1]
        l = hypot(vx, vy) or 1
        g += yazi(p[i][0] + vx / l * ara, p[i][1] + vy / l * ara + boy * .36, ad, boy, renk)
    return g


def kenar(p, i, m, boy=14, ara=10, renk=KK):
    nx, ny = _disari(p, i)
    a, b = p[i], p[(i + 1) % len(p)]
    mx, my = (a[0] + b[0]) / 2 + nx * ara, (a[1] + b[1]) / 2 + ny * ara
    hiza = 'start' if nx > .45 else 'end' if nx < -.45 else 'middle'
    return yazi(mx, my + boy * (.36 + .34 * ny), m, boy, renk, hiza)


def aci_yay(p, i, m='', r=17, boy=12.5, renk=AMBER, uzak=None, kat=1):
    """dışbükey çokgenin i. köşesinde açı yayı (kat: yay sayısı) ve açı yazısı."""
    o, a, b = p[i], p[i - 1], p[(i + 1) % len(p)]
    u = ((a[0] - o[0]) / dist(a, o), (a[1] - o[1]) / dist(a, o))
    v = ((b[0] - o[0]) / dist(b, o), (b[1] - o[1]) / dist(b, o))
    s = 1 if u[0] * v[1] - u[1] * v[0] > 0 else 0
    g = ''
    for k in range(kat):
        q = r + 4 * k
        g += (f'<path d="M{o[0]+u[0]*q:.1f} {o[1]+u[1]*q:.1f}A{q} {q} 0 0 {s} {o[0]+v[0]*q:.1f} {o[1]+v[1]*q:.1f}" '
              f'fill="none" stroke="{renk}" stroke-width="1.8"/>')
    if m:
        wx, wy = u[0] + v[0], u[1] + v[1]
        l = hypot(wx, wy)
        d = uzak or r + 15
        g += yazi(o[0] + wx / l * d, o[1] + wy / l * d + boy * .36, m, boy, renk)
    return g


def dik_isaret(p, i, r=10):
    o, a, b = p[i], p[i - 1], p[(i + 1) % len(p)]
    u = ((a[0] - o[0]) / dist(a, o) * r, (a[1] - o[1]) / dist(a, o) * r)
    v = ((b[0] - o[0]) / dist(b, o) * r, (b[1] - o[1]) / dist(b, o) * r)
    return (f'<path d="M{o[0]+u[0]:.1f} {o[1]+u[1]:.1f}l{v[0]:.1f} {v[1]:.1f}l{-u[0]:.1f} {-u[1]:.1f}" fill="none" '
            f'stroke="{KK}" stroke-width="1.3"/>')


def cizik(p, i, n, renk=AMBER, boy=6):
    """eş kenar işareti: kenarın ortasında n kısa çizgi."""
    a, b = p[i], p[(i + 1) % len(p)]
    l = dist(a, b)
    u = ((b[0] - a[0]) / l, (b[1] - a[1]) / l)
    g = ''
    for k in range(n):
        t = l / 2 + (k - (n - 1) / 2) * 5
        x, y = a[0] + u[0] * t, a[1] + u[1] * t
        g += cz((x - u[1] * boy, y + u[0] * boy), (x + u[1] * boy, y - u[0] * boy), renk, 2)
    return g


def noktali(x0, y0, sut, sat, b, r=1.7):
    return ''.join(daire((x0 + i * b, y0 + j * b), r, '#7fa9b1', 'none', 0) for i in range(sut + 1) for j in range(sat + 1))


def izgara_cokgen(x0, y0, b, p, dolgu=DOLGU, renk=KK, kal=2.2):
    """p: ızgara birimi (sağa, aşağı) köşeler."""
    q = [(x0 + i * b, y0 + j * b) for i, j in p]
    return cokgen(q, dolgu, renk, kal), q
