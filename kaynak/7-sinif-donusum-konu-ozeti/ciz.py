"""7. Sınıf Yansıma, Orta Dikme, Açıortay: ortak SVG çizim yardımcıları (özet, test ve yazı kullanır)."""
import math
from fractions import Fraction as Q

K, KK, DOLGU, ACIK, KOYU, SOLUK = '#007A91', '#00525F', '#c9ecf1', '#ecf9fb', '#222', '#5f7378'
A, SARI, IZ = '#a86400', '#ffe6a8', '#b9d9df'


def svg(w, h, *g):
    return (f'<svg class="graf" viewBox="0 0 {w:g} {h:g}" width="{w:g}" height="{h:g}" '
            f'font-family="DejaVu Sans">{"".join(g)}</svg>')


def yazi(x, y, m, boy=15, renk=KK, hiza='middle'):
    return (f'<text x="{x:g}" y="{y:g}" text-anchor="{hiza}" font-family="DejaVu Sans" font-size="{boy:g}" '
            f'font-weight="700" fill="{renk}">{m}</text>')


def cz(a, b, c, d, renk=KK, kal=1.6, kesik=False):
    ek = ' stroke-dasharray="6 4"' if kesik else ''
    return f'<line x1="{a:g}" y1="{b:g}" x2="{c:g}" y2="{d:g}" stroke="{renk}" stroke-width="{kal:g}"{ek}/>'


def cok(ps, dolgu=DOLGU, renk=KK, kal=1.8):
    return (f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in ps)}" fill="{dolgu}" stroke="{renk}" '
            f'stroke-width="{kal:g}" stroke-linejoin="round"/>')


def kutu_(x, y, w, h, dolgu='#fff', renk=KK, kal=1.4, rx=0):
    return (f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{rx}" fill="{dolgu}" '
            f'stroke="{renk}" stroke-width="{kal:g}"/>')


def daire(x, y, r, dolgu=DOLGU, renk=KK, kal=1.6):
    return f'<circle cx="{x:g}" cy="{y:g}" r="{r:g}" fill="{dolgu}" stroke="{renk}" stroke-width="{kal:g}"/>'


def nokta(x, y, renk=KK, r=4):
    return f'<circle cx="{x:g}" cy="{y:g}" r="{r:g}" fill="{renk}"/>'


def eksen(a, b, c, d, renk=A, kal=2.6):
    """simetri doğrusu: kalın kesik çizgi."""
    return (f'<line x1="{a:g}" y1="{b:g}" x2="{c:g}" y2="{d:g}" stroke="{renk}" stroke-width="{kal:g}" '
            f'stroke-dasharray="9 4"/>')


def pol(c, r, aci):
    """merkez c, yarıçap r, açı (derece; saat yönünün tersi)."""
    return c[0] + r * math.cos(math.radians(aci)), c[1] - r * math.sin(math.radians(aci))


def yay(c, r, a1, a2, renk=K, kal=1.8, kesik=False):
    p, q = pol(c, r, a1), pol(c, r, a2)
    buyuk = 1 if (a2 - a1) % 360 > 180 else 0
    ek = ' stroke-dasharray="4 3"' if kesik else ''
    return (f'<path d="M{p[0]:.1f} {p[1]:.1f}A{r:g} {r:g} 0 {buyuk} 0 {q[0]:.1f} {q[1]:.1f}" fill="none" '
            f'stroke="{renk}" stroke-width="{kal:g}"{ek}/>')


def diklik(x, y, dx, dy, boy=11, renk=KOYU):
    """(x, y) köşesinde yatay/dikey dik açı işareti; dx, dy: ±1 yönler."""
    return (f'<path d="M{x + dx * boy:g} {y:g}v{dy * boy:g}h{-dx * boy:g}" fill="none" stroke="{renk}" stroke-width="1.4"/>')


def centik(p, q, adet=1, renk=KOYU, boy=6):
    """pq parçasının ortasına eşlik çentiği."""
    mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
    u = math.hypot(q[0] - p[0], q[1] - p[1])
    tx, ty = (q[0] - p[0]) / u, (q[1] - p[1]) / u
    g = ''
    for i in range(adet):
        o = (i - (adet - 1) / 2) * 5
        cx, cy = mx + tx * o, my + ty * o
        g += cz(cx - ty * boy, cy + tx * boy, cx + ty * boy, cy - tx * boy, renk, 1.6)
    return g


def yans(p, a, b):
    """p noktasının a ve b'den geçen doğruya göre görüntüsü (tam/kesirli aritmetik)."""
    px, py, ax, ay, bx, by = map(Q, (*p, *a, *b))
    dx, dy = bx - ax, by - ay
    t = ((px - ax) * dx + (py - ay) * dy) / (dx * dx + dy * dy)
    fx, fy = ax + t * dx, ay + t * dy
    return 2 * fx - px, 2 * fy - py


class Kare:
    """Kareli zemin; (i, j): soldan i, yukarıdan j birim."""

    def __init__(self, x, y, n, m, h):
        self.x, self.y, self.n, self.m, self.h = x, y, n, m, h

    def P(self, p):
        return float(self.x + p[0] * self.h), float(self.y + p[1] * self.h)

    def zemin(self):
        w, y = self.n * self.h, self.m * self.h
        g = kutu_(self.x, self.y, w, y, '#fff', IZ, 1)
        for i in range(1, self.n):
            g += cz(self.x + i * self.h, self.y, self.x + i * self.h, self.y + y, IZ, 1)
        for j in range(1, self.m):
            g += cz(self.x, self.y + j * self.h, self.x + w, self.y + j * self.h, IZ, 1)
        return g

    def cok(self, ps, dolgu=DOLGU, renk=KK, kal=1.8):
        return cok([self.P(p) for p in ps], dolgu, renk, kal)

    def boya(self, hucreler, dolgu=K):
        return ''.join(kutu_(*self.P((i, j)), self.h, self.h, dolgu, '#fff', 1.2) for i, j in hucreler)

    def nokta(self, p, ad='', dx=0, dy=-8, renk=KK, boy=14, r=4):
        x, y = self.P(p)
        return nokta(x, y, renk, r) + (yazi(x + dx, y + dy, ad, boy, renk) if ad else '')

    def eksen(self, p, q):
        return eksen(*self.P(p), *self.P(q))


# ---------- pergel-cetvel çizimleri ----------
def orta_dikme(cx, cy, yari, adim=3, adlar=True, boy=14):
    """AB yatay; adim 1: A yayları, 2: B yayları, 3: doğru."""
    a, b = (cx - yari, cy), (cx + yari, cy)
    r = yari * 1.45
    aci = math.degrees(math.acos(yari / r))
    g = cz(*a, *b, KOYU, 2)
    for s in (aci, -aci):
        g += yay(a, r, s - 13, s + 13)
    if adim >= 2:
        for s in (180 - aci, 180 + aci):
            g += yay(b, r, s - 13, s + 13, A)
    if adim >= 3:
        h = math.sqrt(r * r - yari * yari)
        g += cz(cx, cy - h - 16, cx, cy + h + 16, KK, 2.4) + nokta(cx, cy - h) + nokta(cx, cy + h) + nokta(cx, cy)
        g += diklik(cx, cy, 1, -1, 10) + centik(a, (cx, cy)) + centik((cx, cy), b)
        if adlar:
            g += (yazi(cx - 17, cy - h + 3, 'K', boy) + yazi(cx - 17, cy + h + 7, 'L', boy)
                  + yazi(cx - 9, cy + 18, 'M', boy))
    g += nokta(*a, KOYU) + nokta(*b, KOYU)
    if adlar:
        g += yazi(a[0] - 11, cy + 5, 'A', boy, KOYU) + yazi(b[0] + 11, cy + 5, 'B', boy, KOYU)
    return g


def aciortay(o, aci, kol, adim=3, adlar=True, boy=14):
    """O köşeli açı; bir kolu yatay. adim 1: D, E yayı; 2: D ve E'den yaylar; 3: ışın."""
    r = kol * .55
    D, E = pol(o, r, 0), pol(o, r, aci)
    r2 = r * .72
    yari = aci / 2
    # D ve E merkezli yayların açıortay üzerindeki uzak kesişimi
    u = r * math.cos(math.radians(yari))
    d = r * math.sin(math.radians(yari))
    assert r2 > d
    t = u + math.sqrt(r2 * r2 - d * d)
    F = pol(o, t, yari)
    bit_b, bit_a = pol(o, kol, 0), pol(o, kol, aci)
    g = cz(*o, *bit_b, KOYU, 2) + cz(*o, *bit_a, KOYU, 2)
    g += yay(o, r, -9, aci + 9)
    g += nokta(*D, KK) + nokta(*E, KK)
    if adim >= 2:
        for c in (D, E):
            s = math.degrees(math.atan2(c[1] - F[1], F[0] - c[0]))
            g += yay(c, r2, s - 16, s + 16, A)
    if adim >= 3:
        g += cz(*o, *pol(o, kol, yari), KK, 2.4) + nokta(*F)
        g += yay(o, kol * .2, 0, yari, A, 2) + yay(o, kol * .25, yari, aci, A, 2)
    g += nokta(*o, KOYU)
    if adlar:
        g += (yazi(o[0] - 11, o[1] + 6, 'O', boy, KOYU) + yazi(D[0], D[1] + 19, 'D', boy)
              + yazi(E[0] - 13, E[1] - 3, 'E', boy))
        if adim >= 3:
            p = pol(o, kol + 11, yari)
            g += yazi(F[0] + 2, F[1] - 10, 'F', boy) + yazi(p[0], p[1] + 5, 'C', boy, KOYU)
    return g
