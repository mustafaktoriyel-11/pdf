"""Ölçekli üçgen çizimi: noktalar gerçek ölçülerle (y yukarı) verilir, ekrana tek ölçekle sığdırılır.
Özet, test ve blog betiği ortak kullanır."""
from math import atan2, cos, sin, pi, hypot, sqrt, radians, degrees

K, KK, DOLGU, ACIK, KOYU, A, AA, SOLUK = '#007A91', '#00525F', '#d4eef2', '#ecf9fb', '#222', '#a86400', '#ffe6a8', '#5f7378'


# ---------- geometri (gerçek ölçüler) ----------
def uzak(p, q):
    return hypot(p[0] - q[0], p[1] - q[1])


def aci(v, a, b):
    """AVB açısı (derece)."""
    d = abs(degrees(atan2(a[1] - v[1], a[0] - v[0]) - atan2(b[1] - v[1], b[0] - v[0]))) % 360
    return min(d, 360 - d)


def kenarlardan(c, a, b):
    """A(0,0), B(c,0); |BC|=a, |AC|=b."""
    x = (b * b + c * c - a * a) / (2 * c)
    return (0, 0), (c, 0), (x, sqrt(b * b - x * x))


def acilardan(c, alfa, beta):
    """A(0,0), B(c,0); A açısı alfa, B açısı beta."""
    al, be = radians(alfa), radians(beta)
    b = c * sin(be) / sin(al + be)
    return (0, 0), (c, 0), (b * cos(al), b * sin(al))


def orta(p, q):
    return ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)


def izdusum(p, a, b):
    dx, dy = b[0] - a[0], b[1] - a[1]
    t = ((p[0] - a[0]) * dx + (p[1] - a[1]) * dy) / (dx * dx + dy * dy)
    return (a[0] + t * dx, a[1] + t * dy)


def aciortay_ayagi(v, a, b):
    """v köşesinden çizilen açıortayın [ab] üzerindeki ayağı."""
    m, n = uzak(v, a), uzak(v, b)
    return ((a[0] * n + b[0] * m) / (m + n), (a[1] * n + b[1] * m) / (m + n))


def sigdir(ps, x, y, w, h):
    """gerçek noktaları (y yukarı) [x,y,w,h] ekran kutusuna tek ölçekle yerleştirir."""
    xs, ys = [p[0] for p in ps], [p[1] for p in ps]
    gw, gh = max(xs) - min(xs) or 1, max(ys) - min(ys) or 1
    s = min(w / gw, h / gh)
    ox, oy = x + (w - gw * s) / 2, y + (h - gh * s) / 2
    return [(ox + (p[0] - min(xs)) * s, oy + (max(ys) - p[1]) * s) for p in ps]


# ---------- SVG (ekran noktaları) ----------
def svg(w, h, *g, sinif=''):
    return f'<svg class="graf" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{"".join(g)}</svg>'


def yazi(x, y, m, boy=15, renk=KK, hiza='middle'):
    return (f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{hiza}" font-family="DejaVu Sans" font-size="{boy}" '
            f'font-weight="700" fill="{renk}">{m}</text>')


def cz(p, q, renk=KK, kal=2, kesik=False):
    ek = ' stroke-dasharray="6 4"' if kesik else ''
    return (f'<line x1="{p[0]:.1f}" y1="{p[1]:.1f}" x2="{q[0]:.1f}" y2="{q[1]:.1f}" stroke="{renk}" '
            f'stroke-width="{kal}" stroke-linecap="round"{ek}/>')


def cok(ps, dolgu=DOLGU, renk=KK, kal=2):
    return (f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in ps)}" fill="{dolgu}" stroke="{renk}" '
            f'stroke-width="{kal}" stroke-linejoin="round"/>')


def nokta(p, renk=KK, r=3.2):
    return f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="{r}" fill="{renk}"/>'


def birim(p, q):
    d = uzak(p, q)
    return ((q[0] - p[0]) / d, (q[1] - p[1]) / d)


def dik_isaret(v, a, b, boy=11, renk=KK):
    u, w = birim(v, a), birim(v, b)
    p = (v[0] + u[0] * boy, v[1] + u[1] * boy)
    q = (v[0] + w[0] * boy, v[1] + w[1] * boy)
    r = (p[0] + w[0] * boy, p[1] + w[1] * boy)
    return f'<path d="M{p[0]:.1f} {p[1]:.1f}L{r[0]:.1f} {r[1]:.1f}L{q[0]:.1f} {q[1]:.1f}" fill="none" stroke="{renk}" stroke-width="1.5"/>'


def yay(v, a, b, r=22, m='', renk=A, boy=13, uzakta=13):
    """v'deki açının yayı ve (varsa) açıortayı yönünde etiketi."""
    u, w = birim(v, a), birim(v, b)
    p = (v[0] + u[0] * r, v[1] + u[1] * r)
    q = (v[0] + w[0] * r, v[1] + w[1] * r)
    yon = 1 if u[0] * w[1] - u[1] * w[0] > 0 else 0
    g = f'<path d="M{p[0]:.1f} {p[1]:.1f}A{r} {r} 0 0 {yon} {q[0]:.1f} {q[1]:.1f}" fill="none" stroke="{renk}" stroke-width="1.8"/>'
    if m:
        ox, oy = u[0] + w[0], u[1] + w[1]
        d = hypot(ox, oy)
        g += yazi(v[0] + ox / d * (r + uzakta), v[1] + oy / d * (r + uzakta) + boy * .36, m, boy, renk)
    return g


def cizgicik(p, q, n=1, renk=A):
    """eşit uzunluk işareti."""
    u = birim(p, q)
    m = orta(p, q)
    g = ''
    for i in range(n):
        c = (m[0] + u[0] * (i - (n - 1) / 2) * 5, m[1] + u[1] * (i - (n - 1) / 2) * 5)
        g += cz((c[0] - u[1] * 6, c[1] + u[0] * 6), (c[0] + u[1] * 6, c[1] - u[0] * 6), renk, 1.8)
    return g


def kose(p, merkez, ad, d=14, boy=15, renk=KOYU):
    u = birim(merkez, p)
    return yazi(p[0] + u[0] * d, p[1] + u[1] * d + boy * .36, ad, boy, renk)


def kenar(p, q, ters, m, d=13, boy=14, renk=KK):
    """[pq] kenarının, 'ters' noktasına göre dış yanına yazı."""
    o = orta(p, q)
    u = birim(p, q)
    n = (-u[1], u[0])
    if (ters[0] - o[0]) * n[0] + (ters[1] - o[1]) * n[1] > 0:
        n = (-n[0], -n[1])
    hiza = 'middle' if abs(n[0]) < .45 else ('start' if n[0] > 0 else 'end')
    k = d if hiza == 'middle' else d * .7
    return yazi(o[0] + n[0] * k, o[1] + n[1] * k + boy * .36, m, boy, renk, hiza)


def agirlik(ps):
    return (sum(p[0] for p in ps) / len(ps), sum(p[1] for p in ps) / len(ps))
