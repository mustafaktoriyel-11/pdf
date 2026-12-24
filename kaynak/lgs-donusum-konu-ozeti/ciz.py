"""Dönüşüm Geometrisi çizim yardımcıları: kareli / noktalı kâğıt ve koordinat düzlemi.
Bütün köşeler matematik koordinatıyla verilir; görüntüler aşağıdaki dönüşümlerle hesaplanır."""
K, KK, A, KOYU, SOLUK = '#007A91', '#00525F', '#a86400', '#222', '#5f7378'
DOLGU, SARI, BEYAZ = '#bfe6ed', '#ffe6a8', '#fff'


# ---------- dönüşümler ----------
def otele(P, dx=0, dy=0):
    return [(x + dx, y + dy) for x, y in P]


def yx(P):
    """x eksenine göre yansıma."""
    return [(x, -y) for x, y in P]


def yy(P):
    """y eksenine göre yansıma."""
    return [(-x, y) for x, y in P]


def dikey(P, a):
    """x = a düşey doğrusuna göre yansıma."""
    return [(2 * a - x, y) for x, y in P]


def yatay(P, b):
    """y = b yatay doğrusuna göre yansıma."""
    return [(x, 2 * b - y) for x, y in P]


def norm(P):
    """ötelemeden bağımsız biçim (köşe kümesi)."""
    mx, my = min(x for x, _ in P), min(y for _, y in P)
    return frozenset((x - mx, y - my) for x, y in P)


def ayni(P, Q):
    return set(P) == set(Q)


def m(n):
    return str(n).replace('-', '−')


def nk(p):
    return f'({m(p[0])}, {m(p[1])})'


# ---------- çizim ----------
class Izgara:
    def __init__(self, x0, x1, y0, y1, c, tur='kare', pay=12, sayi=True, boy=None):
        """tur: 'kare', 'nokta', 'eksen' (koordinat düzlemi), 'bos'."""
        self.x0, self.x1, self.y0, self.y1, self.c, self.pay = x0, x1, y0, y1, c, pay
        self.w, self.h = (x1 - x0) * c + 2 * pay, (y1 - y0) * c + 2 * pay
        self.g, self.ust = [], []
        if tur in ('kare', 'eksen'):
            for i in range(x0, x1 + 1):
                self.cz((i, y0), (i, y1), '#bcd9de', 1)
            for j in range(y0, y1 + 1):
                self.cz((x0, j), (x1, j), '#bcd9de', 1)
        if tur == 'nokta':
            for i in range(x0, x1 + 1):
                for j in range(y0, y1 + 1):
                    self.g.append(f'<circle cx="{self.X(i):g}" cy="{self.Y(j):g}" r="1.7" fill="#7fa9b1"/>')
        if tur == 'eksen':
            self.cz((x0, 0), (x1, 0), KOYU, 1.6)
            self.cz((0, y0), (0, y1), KOYU, 1.6)
            X, Y = self.X(x1), self.Y(y1)
            self.g.append(f'<path d="M{X+9:g} {self.Y(0):g}l-9 -4.5v9zM{self.X(0):g} {Y-9:g}l-4.5 9h9z" fill="{KOYU}"/>')
            self.yazi_px(X + 6, self.Y(0) - 8, 'x', KOYU, 13)
            self.yazi_px(self.X(0) + 11, Y - 1, 'y', KOYU, 13)
            if sayi:
                s = boy or max(9, min(12, c * .5))
                for i in range(x0, x1 + 1):
                    if i:
                        self.yazi_px(self.X(i), self.Y(0) + s + 2, m(i), KOYU, s, ince=True)
                for j in range(y0, y1 + 1):
                    if j:
                        self.yazi_px(self.X(0) - 4, self.Y(j) + s * .36, m(j), KOYU, s, 'end', ince=True)
                self.yazi_px(self.X(0) - 4, self.Y(0) + s + 2, '0', KOYU, s, 'end', ince=True)
                n = sum(1 for i in range(x0, x1 + 1) if i) + sum(1 for j in range(y0, y1 + 1) if j) + 1
                self.ust, self.g = self.g[-n:], self.g[:-n]

    def X(self, x):
        return self.pay + (x - self.x0) * self.c

    def Y(self, y):
        return self.pay + (self.y1 - y) * self.c

    def kontrol(self, P):
        for x, y in P:
            assert self.x0 <= x <= self.x1 and self.y0 <= y <= self.y1, ('çerçeve dışı', x, y)

    def cz(self, p, q, renk=KK, kal=2, kesik=False):
        ek = ' stroke-dasharray="6 4"' if kesik else ''
        self.g.append(f'<line x1="{self.X(p[0]):g}" y1="{self.Y(p[1]):g}" x2="{self.X(q[0]):g}" y2="{self.Y(q[1]):g}" '
                      f'stroke="{renk}" stroke-width="{kal}"{ek}/>')

    def cok(self, P, dolgu=DOLGU, renk=KK, kal=2, kesik=False, sef=.85):
        self.kontrol(P)
        ek = ' stroke-dasharray="6 4"' if kesik else ''
        pts = ' '.join(f'{self.X(x):g},{self.Y(y):g}' for x, y in P)
        self.g.append(f'<polygon points="{pts}" fill="{dolgu}" fill-opacity="{sef}" stroke="{renk}" stroke-width="{kal}" '
                      f'stroke-linejoin="round"{ek}/>')

    def yazi_px(self, x, y, t, renk=KK, boy=14, hiza='middle', ince=False):
        self.g.append(f'<text x="{x:g}" y="{y:g}" text-anchor="{hiza}" font-family="DejaVu Sans" font-size="{boy:g}" '
                      f'font-weight="{400 if ince else 700}" fill="{renk}" paint-order="stroke" stroke="#fff" '
                      f'stroke-width="3" stroke-linejoin="round">{t}</text>')

    def yazi(self, x, y, t, renk=KK, boy=14, hiza='middle', dx=0, dy=0):
        self.yazi_px(self.X(x) + dx, self.Y(y) + dy, t, renk, boy, hiza)

    def nokta(self, p, ad=None, renk=KK, dx=8, dy=-8, boy=14, hiza='start', r=4.5):
        self.kontrol([p])
        self.g.append(f'<circle cx="{self.X(p[0]):g}" cy="{self.Y(p[1]):g}" r="{r}" fill="{renk}"/>')
        if ad:
            self.yazi(p[0], p[1], ad, renk, boy, hiza, dx, dy)

    def ok(self, p, q, renk=A, kal=2.4, kesik=False, bosluk=0):
        import math
        x1, y1, x2, y2 = self.X(p[0]), self.Y(p[1]), self.X(q[0]), self.Y(q[1])
        a = math.atan2(y2 - y1, x2 - x1)
        x2, y2 = x2 - bosluk * math.cos(a), y2 - bosluk * math.sin(a)
        ek = ' stroke-dasharray="6 4"' if kesik else ''
        ux, uy = x2 - 7 * math.cos(a), y2 - 7 * math.sin(a)
        self.g.append(f'<line x1="{x1:g}" y1="{y1:g}" x2="{ux:g}" y2="{uy:g}" stroke="{renk}" stroke-width="{kal}"{ek}/>')
        p1 = (x2 - 10 * math.cos(a - .42), y2 - 10 * math.sin(a - .42))
        p2 = (x2 - 10 * math.cos(a + .42), y2 - 10 * math.sin(a + .42))
        self.g.append(f'<path d="M{x2:g} {y2:g}L{p1[0]:.1f} {p1[1]:.1f}L{p2[0]:.1f} {p2[1]:.1f}z" fill="{renk}"/>')

    def dikisaret(self, x, y, yx_=1, yy_=1, s=8):
        X, Y = self.X(x), self.Y(y)
        self.g.append(f'<path d="M{X+s*yx_:g} {Y:g}v{-s*yy_:g}h{-s*yx_:g}" fill="none" stroke="{KOYU}" stroke-width="1.2"/>')

    def svg(self, sinif='graf'):
        return (f'<svg class="{sinif}" viewBox="0 0 {self.w:g} {self.h:g}" width="{self.w:g}" height="{self.h:g}">'
                + ''.join(self.g + self.ust) + '</svg>')
