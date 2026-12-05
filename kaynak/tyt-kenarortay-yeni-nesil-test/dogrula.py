#!/usr/bin/env python3
"""TYT Geometri - Kenarortay Yeni Nesil Test: bağımsız doğrulama.
Her soru koordinatlı kurulum / kök bulma ile python'da çözülür (kenarortay kesişimi doğru kesişimiyle bulunur, 2:1 ya da
Apollonius formülü yerine mümkün olduğunca koordinat kullanılır); test.html'deki şıklar sayıya çevrilip tam olarak bir
şıkkın doğru olduğu, şıkların artan ve farklı olduğu, anahtarın uyduğu denetlenir. Sonuç: 30/30."""
import math, os, re
from collections import Counter
H = math.hypot
def seg(a, b): return H(a[0] - b[0], a[1] - b[1])
def mid(a, b): return ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
def area(*pts):
    s = 0
    for i in range(len(pts)):
        x1, y1 = pts[i]; x2, y2 = pts[(i + 1) % len(pts)]; s += x1 * y2 - x2 * y1
    return abs(s) / 2
def inter(p1, p2, p3, p4):
    x1, y1 = p1; x2, y2 = p2; x3, y3 = p3; x4, y4 = p4
    d = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
    t = ((x1 - x3) * (y3 - y4) - (y1 - y3) * (x3 - x4)) / d
    return (x1 + t * (x2 - x1), y1 + t * (y2 - y1))
def tri(a, b, c):  # B=(0,0), C=(a,0), |AC|=b, |AB|=c
    x = (a * a + c * c - b * b) / (2 * a); y = math.sqrt(c * c - x * x); return (x, y), (0, 0), (a, 0)
def root(f, lo, hi):
    flo = f(lo)
    for _ in range(300):
        m = (lo + hi) / 2
        if flo * f(m) <= 0: hi = m
        else: lo = m; flo = f(lo)
    return (lo + hi) / 2
def G_of(A, B, C):  # iki kenarortayın kesişimi
    return inter(A, mid(B, C), B, mid(C, A))
def scaled_ratio(num, tot_pts=None): pass
T0 = ((3.0, 7.0), (0.0, 0.0), (11.0, 0.0))   # genel örnek üçgen
def parts():
    A, B, C = T0; G = G_of(A, B, C); D, E, F = mid(B, C), mid(C, A), mid(A, B)
    return dict(tot=area(A, B, C), AGF=area(A, G, F), FGB=area(F, G, B), BGD=area(B, G, D), DGC=area(D, G, C), CGE=area(C, G, E), EGA=area(E, G, A), G=G)
def t1():
    x = root(lambda x: (2 * x + 3) - (5 * x - 9), 0, 100); return 2 * (2 * x + 3)
def t2():
    A, B, C = tri(24, 20, 18); return seg(A, mid(A, B)) + seg(B, mid(B, C)) + seg(C, mid(C, A))
def t3():
    A, B, C = tri(20, 11, 17); D = mid(B, C)
    return (seg(A, B) + seg(B, D) + seg(A, D)) - (seg(A, C) + seg(C, D) + seg(A, D))
def t4():
    A, B, C = (0, 30), (-12, 0), (12, 0); E = mid(C, A); G = inter(A, mid(B, C), B, E); return seg(A, G)
def t5():
    def f(L):
        A, B, C = (0, L), (-9, 0), (9, 0); G = inter(A, mid(B, C), B, mid(C, A)); return seg(A, G) - seg(G, mid(B, C)) - 6
    return root(f, 1, 200)
def t6():
    def f(x):
        L = (3 * x + 2) + (x + 2); A, B, C = (0, L), (-9, 0), (9, 0); G = inter(A, mid(B, C), B, mid(C, A))
        return seg(A, G) - (3 * x + 2)
    x = root(f, 0, 50); return (3 * x + 2) + (x + 2)
def t7():
    p = 3.0
    def q_(q): return H((24 + p) / 2 + p, 1.5 * q) - 30
    q = root(q_, 0.1, 100)
    A, D = (24, 0), (0, 0); B, C = (-p, q), (p, -q); E = mid(C, A)
    assert abs(seg(A, D) - 24) < 1e-9 and abs(seg(B, E) - 30) < 1e-9
    G = inter(A, D, B, E); return seg(A, G) + seg(B, G)
def t8():
    A, B, C = T0; k = 540 / area(A, B, C); return area(A, mid(B, C), C) * k
def t9():
    A, B, C = T0; D = mid(B, C); assert abs(area(A, B, D) - area(A, D, C)) < 1e-9
    x = root(lambda x: (3 * x + 4) - (5 * x - 8), 0, 100); return (3 * x + 4) + (5 * x - 8)
def t10():
    A, B, C = T0; D = mid(B, C); E = mid(A, D); k = 96 / area(A, B, C); return area(A, B, E) * k
def t11(): p = parts(); return p['BGD'] / p['tot'] * 72
def t12(): p = parts(); return 28 / ((p['AGF'] * 0 + p['EGA'] + p['CGE']) / p['tot'])
def t13():
    A, B, C = T0; G = G_of(A, B, C); F, E = mid(A, B), mid(C, A); return area(A, F, G, E) / area(A, B, C) * 90
def t14(): p = parts(); return (p['AGF'] + p['BGD'] + p['CGE']) / p['tot'] * 144
def t15(): A, B, C = tri(18, 11, 13); return seg(A, mid(B, C))
def t16():
    def f(a): A, B, C = tri(a, 14, 12); return seg(A, mid(B, C)) - 7
    return root(f, 3, 25.9)
def t17():
    B, C = (-5, 0), (5, 0); r = []
    for A in ((6, 8), (0, 10), (-8, 6)):
        assert abs(seg(A, B) ** 2 + seg(A, C) ** 2 - 250) < 1e-9; r.append(seg(A, (0, 0)))
    assert max(r) - min(r) < 1e-9; return r[0]
def t18():
    def f(b): A, B, C = tri(24, b, 13); return seg(A, mid(B, C)) - 11
    return root(f, 11.01, 36.9)
def t19(): A, B, C = tri(18, 14, 15); return seg(mid(A, B), mid(A, C))
def t20():
    def f(x):
        a = 5 * x - 11; A = (0.3 * a, 0.7 * a); B, C = (0, 0), (a, 0); return seg(mid(A, B), mid(A, C)) - (2 * x - 1)
    x = root(f, 3, 50); return 5 * x - 11
def t21():
    A, B, C = tri(24, 16, 20); D, E = mid(A, B), mid(A, C); return seg(D, B) + seg(B, C) + seg(C, E) + seg(E, D)
def t22():
    def f(x):
        a = 5 * x - 2; th = math.radians(35); B, C = (0, 0), (a, 0); A = (a * math.cos(th) ** 2, a * math.cos(th) * math.sin(th))
        return seg(A, mid(B, C)) - (2 * x + 1)
    x = root(f, 1, 50); return 5 * x - 2
def t23():
    A, B, C = tri(26, 24, 10); assert abs((B[0] - A[0]) * (C[0] - A[0]) + (B[1] - A[1]) * (C[1] - A[1])) < 1e-9
    return seg(A, mid(B, C))
def t24():
    A, B, C = tri(30, 24, 18); assert abs((B[0] - A[0]) * (C[0] - A[0]) + (B[1] - A[1]) * (C[1] - A[1])) < 1e-9
    return seg(A, G_of(A, B, C))
def t25():
    B, C = (0, 0), (18, 0); A = (3, 2 * 108 / 18); assert abs(area(A, B, C) - 108) < 1e-9
    G = G_of(A, B, C); return G[1]
def t26():
    A, B, C = (0, 0), (12, 0), (0, 18); G = inter(B, mid(A, C), C, mid(A, B)); return seg(B, G)
def t27():
    A, B, C = T0; G = G_of(A, B, C); F, E = mid(A, B), mid(C, A); k = 18 / area(A, F, G, E); return area(B, E, C) * k
def t28():
    G = (0, 0); B = (-14, 0); th = math.radians(55); F = (5 * math.cos(th), 5 * math.sin(th)); A = (2 * F[0] - B[0], 2 * F[1] - B[1])
    # C, F-G dogrusu uzerinde (G, F ile C arasinda); E=mid(A,C) B-G dogrusu uzerinde olmali
    u = (-F[0] / 5, -F[1] / 5)
    def cr(t):
        C = (t * u[0], t * u[1]); E = mid(A, C); return B[0] * E[1] - B[1] * E[0]
    t = root(cr, 0.1, 60); C = (t * u[0], t * u[1]); E = mid(A, C)
    G2 = inter(B, E, C, F); assert seg(G, G2) < 1e-7 and abs(seg(B, G) - 14) < 1e-9 and abs(seg(G, F) - 5) < 1e-9
    return seg(B, E) + seg(C, F)
def t29():
    A, B, C = (5, 12), (0, 0), (20, 0); assert abs(seg(A, B) - 13) < 1e-9 and A[0] == 5; return seg(A, mid(B, C))
def t30(): A, B, C = tri(22, 19, 13); return seg(A, G_of(A, B, C))
S = {n: globals()['t%d' % n] for n in range(1, 31)}
def val(txt):
    t = txt.strip().replace(',', '.')
    t = re.sub(r'\s*(m²|cm²|km|m|cm)$', '', t)
    return float(eval(t))
if __name__ == '__main__':
    here = os.path.dirname(os.path.abspath(__file__))
    html = open(os.path.join(here, 'test.html'), encoding='utf-8').read()
    a = html[html.index('<table class="anahtar">'):html.index('<div class="cozumler">')]
    rows = re.findall(r'<tr>(.*?)</tr>', a, re.S)
    hk = ''.join(''.join(re.findall(r'<td>([A-E])</td>', r)) for r in rows[1::2])
    assert len(hk) == 30
    key = ''; ok = 0
    for n in range(1, 31):
        blk = re.search(r'<span class="no">%d</span>.*?<div class="siklar"[^>]*>(.*?)</div></div>\n' % n, html, re.S).group(1)
        opts = re.findall(r'<div class="sik"><b>[A-E]\)</b> (.*?)</div>', blk)
        assert len(opts) == 5, n
        v = S[n](); vals = [val(o) for o in opts]
        hit = [i for i, x in enumerate(vals) if math.isclose(x, v, rel_tol=1e-9, abs_tol=1e-9)]
        assert len(hit) == 1, (n, v, opts)
        assert len({round(x, 6) for x in vals}) == 5, ('yinelenen şık', n)
        assert vals == sorted(vals), ('şıklar artan değil', n)
        key += 'ABCDE'[hit[0]]
        if hk[n - 1] == key[-1]: ok += 1
        else: print('anahtar uyuşmuyor', n, hk[n - 1], key[-1])
    print(key, dict(sorted(Counter(key).items())), 'ardışık 3:', any(key[i] == key[i + 1] == key[i + 2] for i in range(28)))
    print('%d/30' % ok)
