"""Geometrik cisimler çizim yardımcıları (özet, test ve blog ortak). Çok yüzlüler gerçek 3B izdüşümle çizilir;
görünmeyen ayrıtlar yüz normallerinden hesaplanıp kesikli yapılır; açınımlar ölçekli ve hesaplıdır."""
import re
from math import sin, cos, pi, sqrt, radians, atan2, hypot

K, KK, A, KOYU, SOLUK = '#007A91', '#00525F', '#a86400', '#222', '#5f7378'
ON, YAN, UST, TABAN = '#d4eef2', '#b9dfe6', '#ecf9fb', '#ffe6a8'


class S:
    """sahne: öğeleri toplar, sınır kutusunu kendisi hesaplar (kesik yazı/şekil olmaz)."""

    def __init__(self):
        self.g, self.p = [], []

    def nk(self, *ps):
        self.p += ps

    def cz(self, a, b, renk=KK, kal=1.8, kesik=False):
        ek = ' stroke-dasharray="5 4"' if kesik else ''
        self.g.append(f'<line x1="{a[0]:.2f}" y1="{a[1]:.2f}" x2="{b[0]:.2f}" y2="{b[1]:.2f}" stroke="{renk}" stroke-width="{kal}" stroke-linecap="round"{ek}/>')
        self.nk(a, b)

    def cok(self, ps, dolgu=ON, renk=KK, kal=1.8):
        d = ' '.join(f'{x:.2f},{y:.2f}' for x, y in ps)
        self.g.append(f'<polygon points="{d}" fill="{dolgu}" stroke="{renk}" stroke-width="{kal}" stroke-linejoin="round"/>')
        self.nk(*ps)

    def yol(self, d, ps, dolgu='none', renk=KK, kal=1.8, kesik=False):
        ek = ' stroke-dasharray="5 4"' if kesik else ''
        self.g.append(f'<path d="{d}" fill="{dolgu}" stroke="{renk}" stroke-width="{kal}" stroke-linejoin="round"{ek}/>')
        self.nk(*ps)

    def daire(self, c, r, dolgu=ON, renk=KK, kal=1.8):
        self.g.append(f'<circle cx="{c[0]:.2f}" cy="{c[1]:.2f}" r="{r:.2f}" fill="{dolgu}" stroke="{renk}" stroke-width="{kal}"/>')
        self.nk((c[0] - r, c[1] - r), (c[0] + r, c[1] + r))

    def yazi(self, x, y, m, boy=15, renk=KK, hiza='middle'):
        w = len(re.sub(r'<[^>]+>|&#?\w+;', '', m)) * boy * .68 + 2
        x0 = x - (w / 2 if hiza == 'middle' else w if hiza == 'end' else 0)
        self.g.append(f'<text x="{x:.2f}" y="{y:.2f}" text-anchor="{hiza}" font-family="DejaVu Sans" font-size="{boy}" font-weight="700" fill="{renk}">{m}</text>')
        self.nk((x0, y - boy), (x0 + w, y + boy * .3))

    def olcu(self, a, b):
        """ölçü çizgisi: uçlarda çizgiye dik kısa çentik."""
        dx, dy = b[0] - a[0], b[1] - a[1]
        u = hypot(dx, dy)
        nx, ny = -dy / u * 5, dx / u * 5
        self.cz(a, b, KOYU, 1.1)
        for x, y in (a, b):
            self.cz((x - nx, y - ny), (x + nx, y + ny), KOYU, 1.1)

    def svg(self, pay=5, kat=1.0, cls='graf'):
        x0 = min(x for x, _ in self.p) - pay
        y0 = min(y for _, y in self.p) - pay
        w = max(x for x, _ in self.p) + pay - x0
        h = max(y for _, y in self.p) + pay - y0
        return (f'<svg class="{cls}" viewBox="{x0:.1f} {y0:.1f} {w:.1f} {h:.1f}" width="{w * kat:.1f}" height="{h * kat:.1f}">'
                + ''.join(self.g) + '</svg>')


# ---------- çok yüzlüler ----------
def cokgen(n, R, z, faz=None):
    faz = -pi / 2 - pi / n if faz is None else faz
    return [(R * cos(faz + 2 * pi * i / n), R * sin(faz + 2 * pi * i / n), z) for i in range(n)]


def prizma_v(taban, h):
    n = len(taban)
    V = [(x, y, 0) for x, y, _ in taban] + [(x, y, h) for x, y, _ in taban]
    F = [list(range(n)), list(range(n, 2 * n))] + [[i, (i + 1) % n, (i + 1) % n + n, i + n] for i in range(n)]
    return V, F


def kutu_v(a, b, h):
    return prizma_v([(-a / 2, -b / 2, 0), (a / 2, -b / 2, 0), (a / 2, b / 2, 0), (-a / 2, b / 2, 0)], h)


def piramit_v(n, R, h, faz=None):
    V = cokgen(n, R, 0, faz) + [(0, 0, h)]
    F = [list(range(n))] + [[i, (i + 1) % n, n] for i in range(n)]
    return V, F


def cokyuzlu(sc, VF, ox, oy, s=1, don=20, eg=22):
    """dik izdüşüm: düşey eksende 'don' derece döndür, 'eg' derece yukarıdan bak. (ox,oy): tabanın merkezi.
    Dönüş: köşelerin ekran koordinatları."""
    V, F = VF
    c, sn = cos(radians(don)), sin(radians(don))
    W = [(x * c - y * sn, x * sn + y * c, z) for x, y, z in V]
    e = radians(eg)
    P = [(ox + s * x, oy - s * (z * cos(e) + y * sin(e))) for x, y, z in W]
    m = [sum(v[i] for v in W) / len(W) for i in range(3)]
    gor = []
    for f in F:
        a, b, d = W[f[0]], W[f[1]], W[f[2]]
        u = [b[i] - a[i] for i in range(3)]
        v = [d[i] - a[i] for i in range(3)]
        nm = [u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]]
        if sum(nm[i] * (a[i] - m[i]) for i in range(3)) < 0:
            nm = [-t for t in nm]
        L = sqrt(sum(t * t for t in nm))
        g = (-nm[1] * cos(e) + nm[2] * sin(e)) / L > 1e-6
        gor.append(g)
        if g:
            dolgu = UST if nm[2] / L > .9 else (ON if -nm[1] / L > .7 else YAN)
            sc.cok([P[i] for i in f], dolgu, 'none', 0)
    kenar = {}
    for f, g in zip(F, gor):
        for i in range(len(f)):
            k = tuple(sorted((f[i], f[(i + 1) % len(f)])))
            kenar[k] = kenar.get(k, False) or g
    for (i, j), g in sorted(kenar.items(), key=lambda t: t[1]):
        sc.cz(P[i], P[j], KK, 1.8 if g else 1.3, not g)
    return P


# ---------- dönel cisimler ----------
def elips_yay(sc, cx, cy, rx, ry, arka, renk=KK, kal=1.8, kesik=False):
    supurme = 1 if arka else 0
    sc.yol(f'M{cx - rx:.2f} {cy:.2f}A{rx:.2f} {ry:.2f} 0 0 {supurme} {cx + rx:.2f} {cy:.2f}',
           [(cx - rx, cy - ry if arka else cy), (cx + rx, cy if arka else cy + ry)], 'none', renk, kal, kesik)


def silindir(sc, cx, cy, r, h, k=.3, dolgu=ON, ust=UST):
    """(cx,cy): alt taban merkezi."""
    ry = r * k
    sc.yol(f'M{cx - r:.2f} {cy - h:.2f}V{cy:.2f}A{r:.2f} {ry:.2f} 0 0 0 {cx + r:.2f} {cy:.2f}V{cy - h:.2f}Z',
           [(cx - r, cy - h), (cx + r, cy + ry)], dolgu)
    elips_yay(sc, cx, cy, r, ry, True, kal=1.3, kesik=True)
    sc.yol(f'M{cx - r:.2f} {cy - h:.2f}a{r:.2f} {ry:.2f} 0 1 0 {2 * r:.2f} 0a{r:.2f} {ry:.2f} 0 1 0 {-2 * r:.2f} 0',
           [(cx - r, cy - h - ry), (cx + r, cy - h + ry)], ust)


def koni(sc, cx, cy, r, h, k=.3):
    """yan çizgiler taban elipsine teğettir."""
    b = r * k
    yt = -b * b / h
    xt = r * sqrt(1 - (b / h) ** 2)
    T, P, Q = (cx, cy - h), (cx - xt, cy + yt), (cx + xt, cy + yt)
    sc.yol(f'M{T[0]:.2f} {T[1]:.2f}L{P[0]:.2f} {P[1]:.2f}A{r:.2f} {b:.2f} 0 {0} 0 {cx - r:.2f} {cy:.2f}'
           f'A{r:.2f} {b:.2f} 0 0 0 {cx + r:.2f} {cy:.2f}A{r:.2f} {b:.2f} 0 0 0 {Q[0]:.2f} {Q[1]:.2f}Z',
           [T, (cx - r, cy), (cx + r, cy + b)], ON)
    sc.yol(f'M{P[0]:.2f} {P[1]:.2f}A{r:.2f} {b:.2f} 0 1 1 {Q[0]:.2f} {Q[1]:.2f}', [(cx, cy - b)], 'none', KK, 1.3, True)
    return T, P, Q


# ---------- açınımlar (düzlemde, ölçekli) ----------
def dikd(sc, x, y, w, h, dolgu=ON):
    sc.cok([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], dolgu)


def kutu_acinim(sc, x, y, a, b, h):
    """yan yüzler şeridi a,b,a,b (yükseklik h); ilk a yüzüne iki taban bitişik. (x,y): şeridin sol üstü."""
    xx = x
    for w, d in ((a, ON), (b, YAN), (a, ON), (b, YAN)):
        dikd(sc, xx, y, w, h, d)
        xx += w
    dikd(sc, x, y - b, a, b, TABAN)
    dikd(sc, x, y + h, a, b, TABAN)


def silindir_acinim(sc, x, y, r, h):
    """(x,y): dikdörtgenin sol üstü; uzun kenar 2πr."""
    w = 2 * pi * r
    dikd(sc, x, y, w, h)
    sc.daire((x + w / 2, y - r), r, TABAN)
    sc.daire((x + w / 2, y + h + r), r, TABAN)
    return w


def piramit_acinim(sc, cx, cy, n, a, ym, faz=None):
    """n kenarlı düzgün taban (kenar a) ve her kenarda yan yüz yüksekliği ym olan ikizkenar üçgen."""
    R = a / (2 * sin(pi / n))
    faz = pi / 2 - pi / n if faz is None else faz
    B = [(cx + R * cos(faz + 2 * pi * i / n), cy + R * sin(faz + 2 * pi * i / n)) for i in range(n)]
    uclar = []
    for i in range(n):
        p, q = B[i], B[(i + 1) % n]
        mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
        u = hypot(mx - cx, my - cy)
        T = (mx + (mx - cx) / u * ym, my + (my - cy) / u * ym)
        sc.cok([p, T, q], ON)
        uclar.append(T)
    sc.cok(B, TABAN)
    return B, uclar


def koni_acinim(sc, x, y, r, a):
    """tepe (x,y); dilim aşağı açılır, merkez açısı 360·r/a; taban dairesi yayın orta noktasına teğet."""
    aci = 360 * r / a
    t0, t1 = radians(90 + aci / 2), radians(90 - aci / 2)
    P, Q = (x + a * cos(t0), y + a * sin(t0)), (x + a * cos(t1), y + a * sin(t1))
    buyuk = 1 if aci > 180 else 0
    ps = [(x, y), P, Q] + [(x + a * cos(radians(90 + d)), y + a * sin(radians(90 + d)))
                           for d in range(int(-aci / 2), int(aci / 2) + 1, 3)]
    sc.yol(f'M{x:.2f} {y:.2f}L{P[0]:.2f} {P[1]:.2f}A{a:.2f} {a:.2f} 0 {buyuk} 0 {Q[0]:.2f} {Q[1]:.2f}Z', ps, ON)
    sc.daire((x, y + a + r), r, TABAN)
    return P, Q
