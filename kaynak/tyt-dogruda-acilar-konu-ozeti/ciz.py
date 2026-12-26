"""Sen dene sorularının şekilleri: ölçekli küçük çizim + etiket çakışma denetimi."""
import sys
from math import sin, cos, tan, atan2, radians as R, degrees, hypot, sqrt, acos

CIZGI, VURGU, YAZI, SOLUK = '#222222', '#d2752f', '#b85a1c', '#888888'


def pol(o, deg, r):
    return (o[0] + r*cos(R(deg)), o[1] + r*sin(R(deg)))


def kesis(p, d1, q, d2):
    a, b = (cos(R(d1)), sin(R(d1))), (cos(R(d2)), sin(R(d2)))
    det = a[0]*(-b[1]) + b[0]*a[1]
    t = ((q[0]-p[0])*(-b[1]) + b[0]*(q[1]-p[1])) / det
    return (p[0]+t*a[0], p[1]+t*a[1])


class F:
    def __init__(self, w=300, h=72):
        self.W, self.H = w, h
        self.pt, self.seg, self.ang, self.dik, self.yan, self.metin, self.cember, self.tik, self.ad = {}, [], [], [], [], [], [], [], []

    def p(self, ad, x, y=None, yon=None, gizli=False):
        self.pt[ad] = (x, y) if y is not None else x
        if not gizli and not ad.startswith('_'):
            self.ad.append((ad, yon))
        return self

    def l(self, *a, kesik=False, renk=CIZGI):
        for u, v in zip(a, a[1:]):
            self.seg.append((u, v, kesik, renk))
        return self

    def c(self, *a, **k):
        return self.l(*a, a[0], **k)

    def a(self, v, p, q, m='', r=13, uzak=0):
        self.ang.append((v, p, q, m, r, uzak)); return self

    def d(self, v, p, q):
        self.dik.append((v, p, q)); return self

    def s(self, u, v, m, taraf=0, t=.5):
        self.yan.append((u, v, m, taraf, t)); return self

    def y(self, at, m, dx=0, dy=0, renk=YAZI):
        self.metin.append((at, m, dx, dy, renk)); return self

    def o(self, merkez, r):
        self.cember.append((merkez, r)); return self

    def e(self, u, v, n=1):
        self.tik.append((u, v, n)); return self

    def svg(self, kimlik=''):
        xs = [p[0] for p in self.pt.values()]; ys = [p[1] for p in self.pt.values()]
        for m, r in self.cember:
            cx, cy = self.pt[m]; xs += [cx-r, cx+r]; ys += [cy-r, cy+r]
        w, h = max(xs)-min(xs) or 1e-9, max(ys)-min(ys) or 1e-9
        k = min((self.W-40)/w, (self.H-24)/h)
        P = {n: ((x-min(xs))*k, (max(ys)-y)*k) for n, (x, y) in self.pt.items()}
        mx = sum(p[0] for p in P.values())/len(P); my = sum(p[1] for p in P.values())/len(P)
        g, kutular, cizgiler, kutu = [], [], [], []

        def cizgi(a, b, renk=CIZGI, kal=1.4, kesik=False, denet=True):
            g.append(f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="{renk}" stroke-width="{kal}"'
                     + (' stroke-dasharray="4 3"' if kesik else '') + '/>')
            kutu.extend([a, b])
            if denet:
                cizgiler.append((a, b))

        def yaz(x, y, m, renk=YAZI, boy=10.5):
            sade = m.replace('&lt;', '<').replace('&gt;', '>')
            gen = len(sade)*boy*.6
            g.append(f'<text x="{x:.1f}" y="{y+boy*.35:.1f}" text-anchor="middle" font-family="DejaVu Sans" font-size="{boy}" font-weight="700" fill="{renk}">{m}</text>')
            b = (x-gen/2, y-boy*.42, x+gen/2, y+boy*.42)
            kutular.append((b, m)); kutu.extend([(b[0], b[1]), (b[2], b[3])])

        def keser(a, b, k_):
            x0, y0, x1, y1 = k_[0]+1, k_[1]+1, k_[2]-1, k_[3]-1
            for i in range(61):
                px = a[0]+(b[0]-a[0])*i/60; py = a[1]+(b[1]-a[1])*i/60
                if x0 < px < x1 and y0 < py < y1:
                    return True
            return False

        def ceza(x, y, m, boy=10.5):
            gen = len(m.replace('&lt;', '<').replace('&gt;', '>'))*boy*.6
            b = (x-gen/2, y-boy*.42, x+gen/2, y+boy*.42)
            n = sum(keser(u, v, b) for u, v in cizgiler)
            n += 2*sum(b[0] < b2[2] and b2[0] < b[2] and b[1] < b2[3] and b2[1] < b[3] for b2, _ in kutular)
            return n

        def sec(adaylar, m):
            en = min(enumerate(adaylar), key=lambda t: (ceza(t[1][0], t[1][1], m), t[0]))[1]
            yaz(*en, m) if len(en) == 2 else None

        for u, v, kesik, renk in self.seg:
            cizgi(P[u], P[v], renk, 1.4 if renk == CIZGI else 1.3, kesik)
        for m, r in self.cember:
            cx, cy = P[m]
            g.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r*k:.1f}" fill="none" stroke="{CIZGI}" stroke-width="1.4"/>')
            kutu.extend([(cx-r*k, cy-r*k), (cx+r*k, cy+r*k)])
        bekleyen = []
        for v, p, q, m, r, uzak in self.ang:
            V = P[v]
            a1 = atan2(P[p][1]-V[1], P[p][0]-V[0]); a2 = atan2(P[q][1]-V[1], P[q][0]-V[0])
            d = (a2-a1) % (2*3.141592653589793)
            if d > 3.141592653589793:
                a1, d = a2, 2*3.141592653589793-d
            s = (V[0]+r*cos(a1), V[1]+r*sin(a1)); t = (V[0]+r*cos(a1+d), V[1]+r*sin(a1+d))
            g.append(f'<path d="M{s[0]:.1f} {s[1]:.1f}A{r} {r} 0 0 1 {t[0]:.1f} {t[1]:.1f}" fill="none" stroke="{VURGU}" stroke-width="1.3"/>')
            if m.strip():
                orta = a1+d/2; gen = len(m)*6.3/2
                u = abs(cos(orta))*gen + abs(sin(orta))*5
                mesafe = max(r+u+2, min((abs(sin(orta))*gen+abs(cos(orta))*5+2)/max(sin(min(d, 3.1)/2), .2), 60)) + uzak
                adaylar = [(V[0]+(mesafe+e)*cos(orta+da), V[1]+(mesafe+e)*sin(orta+da))
                           for e in (0, 4, 8, 13, -4, 19, 26) for da in (0, min(d*.18, .25), -min(d*.18, .25))]
                bekleyen.append((adaylar, m))
        for v, p, q in self.dik:
            V = P[v]
            u = [((P[n][0]-V[0])/hypot(P[n][0]-V[0], P[n][1]-V[1])*7, (P[n][1]-V[1])/hypot(P[n][0]-V[0], P[n][1]-V[1])*7) for n in (p, q)]
            a = (V[0]+u[0][0], V[1]+u[0][1]); b = (a[0]+u[1][0], a[1]+u[1][1]); c = (V[0]+u[1][0], V[1]+u[1][1])
            cizgi(a, b, CIZGI, 1, denet=False); cizgi(b, c, CIZGI, 1, denet=False)
        for u, v, n in self.tik:
            a, b = P[u], P[v]; L = hypot(b[0]-a[0], b[1]-a[1]); t = ((b[0]-a[0])/L, (b[1]-a[1])/L)
            for i in range(n):
                o = (i-(n-1)/2)*3.5
                c = ((a[0]+b[0])/2+t[0]*o, (a[1]+b[1])/2+t[1]*o)
                cizgi((c[0]-t[1]*4, c[1]+t[0]*4), (c[0]+t[1]*4, c[1]-t[0]*4), VURGU, 1.3, denet=False)
        for u, v, m, taraf, t in self.yan:
            a, b = P[u], P[v]; L = hypot(b[0]-a[0], b[1]-a[1]); n = (-(b[1]-a[1])/L, (b[0]-a[0])/L)
            c = (a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t)
            yon = taraf or (1 if (c[0]-mx)*n[0]+(c[1]-my)*n[1] >= 0 else -1)
            gen = len(m)*6.3/2
            o = 4 + abs(n[0])*gen + abs(n[1])*5
            adaylar = []
            for yy in (yon, -yon):
                for e in (0, 4, 9):
                    for tt in (t, t-.18, t+.18, t-.3, t+.3):
                        c = (a[0]+(b[0]-a[0])*tt, a[1]+(b[1]-a[1])*tt)
                        adaylar.append((c[0]+yy*n[0]*(o+e), c[1]+yy*n[1]*(o+e)))
            bekleyen.append((adaylar, m))
        for at, m, dx, dy, renk in self.metin:
            x, y = P[at]; yaz(x+dx, y+dy, m, renk)
        for adaylar, m in bekleyen:
            sec(adaylar, m)
        for ad, yon in self.ad:
            x, y = P[ad]
            if yon is None:
                dx, dy = x-mx, y-my; L = hypot(dx, dy) or 1; dx, dy = dx/L, dy/L
            else:
                dx, dy = cos(R(yon)), -sin(R(yon))
            a0 = atan2(dy, dx)
            adaylar = [(x+r*cos(a0+da), y+r*sin(a0+da)) for r in (9, 12) for da in (0, .6, -.6, 1.2, -1.2, 1.9, -1.9, 3.14)]
            en = min(enumerate(adaylar), key=lambda t: (ceza(*t[1], ad), t[0]))[1]
            yaz(*en, ad, CIZGI)

        # çakışma denetimi
        for i, (b, m) in enumerate(kutular):
            if any(keser(u, v, b) for u, v in cizgiler):
                print('  çakışma (çizgi):', kimlik, m, file=sys.stderr)
            for b2, m2 in kutular[i+1:]:
                if b[0] < b2[2]-1 and b2[0] < b[2]-1 and b[1] < b2[3]-1 and b2[1] < b[3]-1:
                    print('  çakışma (yazı):', kimlik, m, m2, file=sys.stderr)
        x0 = min(p[0] for p in kutu)-3; y0 = min(p[1] for p in kutu)-3
        W = max(p[0] for p in kutu)+3-x0; H = max(p[1] for p in kutu)+3-y0
        return (f'<svg class="graf" viewBox="{x0:.1f} {y0:.1f} {W:.1f} {H:.1f}" width="{W:.0f}" height="{H:.0f}" style="margin:auto">'
                + ''.join(g) + '</svg>')


# ---------- hazır kalıplar ----------
# Sayfa taşarsa yalnız o sayfadaki şekilleri küçültür (önce üstteki konu şekli).
SIGDIR = '''<script>addEventListener('load',()=>{document.body.style.width='701px';document.querySelectorAll('.sayfa').forEach(s=>{
const tasar=()=>s.querySelector('.hata').getBoundingClientRect().bottom>s.getBoundingClientRect().bottom-1;
const kucult=(q,alt)=>{const g=[...s.querySelectorAll(q)],w=g.map(e=>[+e.getAttribute('width'),+e.getAttribute('height')]);
for(let k=.96;k>=alt&&tasar();k-=.04)g.forEach((e,i)=>{e.setAttribute('width',w[i][0]*k);e.setAttribute('height',w[i][1]*k)})};
kucult('.ust-k svg.graf',.7);kucult('.kutu svg.graf:not(.ust-k svg)',.78);kucult('.ust-k svg.graf',.75);
if(tasar())s.querySelector('.kutu').classList.add('sik')})})</script><style>
.sik .ust-k{gap:1px;padding:2px 10px}.sik .kural{font-size:13px;line-height:17px}.sik .h p{font-size:12.5px;line-height:17px;margin:0 0 2px}
.sik .h .y{line-height:17px}.sik .formul{padding:2px 10px;font-size:15px}.sik svg.graf{zoom:.92}</style>'''
def ekle(B, SEK):
    """Her sayfanın üç Sen dene işlem alanına sırayla şekil koyar."""
    assert len(B) == len(SEK), (len(B), len(SEK))
    cikan = []
    for i, (kutu_, uc) in enumerate(zip(B, SEK), 1):
        parca = kutu_.split('İşlem alanın</span>')
        assert len(parca) == 4 and len(uc) == 3, i
        yeni = parca[0]
        for j, (f, kalan) in enumerate(zip(uc, parca[1:]), 1):
            yeni += 'İşlem alanın</span>' + (f.svg(f'{i}.{j}') if f else '') + kalan
        cikan.append(yeni.replace('flex:1;min-height:36px', 'flex:1 0 auto'))
    cikan[-1] += SIGDIR
    return cikan


def ucgen(B, C, **k):
    """B ve C açıları (derece) verilen üçgen: B=(0,0), C=(10,0)."""
    f = F(**k)
    A = kesis((0, 0), B, (10, 0), 180-C)
    return f.p('A', A).p('B', 0, 0).p('C', 10, 0).c('A', 'B', 'C')


def kenarli(a, b, c, ad='ABC', **k):
    """|BC|=a, |AC|=b, |AB|=c olan üçgen (B=(0,0), C=(a,0))."""
    f = F(**k)
    x = (c*c + a*a - b*b)/(2*a); y = sqrt(c*c - x*x)
    A, B, C = ad
    return f.p(A, x, y).p(B, 0, 0).p(C, a, 0).c(A, B, C)


def isinlar(aci, etiket, taban=180, **k):
    """O köşesinden ışınlar. aci: ışın açıları; etiket: ardışık iki ışın arasındaki yazılar."""
    f = F(**k).p('O', 0, 0, yon=270)
    for i, t in enumerate(aci):
        f.p(f'_{i}', pol((0, 0), t, 10)).l('O', f'_{i}')
    for i, m in enumerate(etiket):
        if m is not None:
            f.a('O', f'_{i}', f'_{i+1}', m, r=13 + 5*(i % 2))
    return f


def kesisen(egim, ust='', sol='', alt='', sag='', **k):
    """Kesişen iki doğru; sağ açıklığı `egim` derece: sag=egim'lik açı, ust=yanı, sol=tersi, alt."""
    f = F(**k).p('_O', 0, 0)
    for n, t in (('_a', 0), ('_b', egim), ('_c', 180), ('_d', 180+egim)):
        f.p(n, pol((0, 0), t, 10)).l('_O', n)
    for m, u, v in ((sag, '_a', '_b'), (ust, '_b', '_c'), (sol, '_c', '_d'), (alt, '_d', '_a')):
        if m:
            f.a('_O', u, v, m, r=12)
    return f


def paralel(egim, ust, alt, **k):
    """d₁ ∥ d₂ ve kesen. ust/alt: {bolge: yazı}; bölge 1 sağ üst, 2 sol üst, 3 sol alt, 4 sağ alt."""
    k.setdefault('h', 92)
    f = F(**k)
    d = 10/tan(R(egim))
    for n, pt in (('_a', (-9, 10)), ('_b', (19+d*0, 10)), ('_c', (-9, 0)), ('_e', (19, 0))):
        f.p(n, pt)
    f.p('_U', 2+d, 10).p('_L', 2, 0).p('_T', pol((2+d, 10), egim, 6)).p('_B', pol((2, 0), egim+180, 6))
    f.l('_a', '_U', '_b').l('_c', '_L', '_e').l('_B', '_L', '_U', '_T')
    f.y('_b', 'd₁', 11, 0, CIZGI).y('_e', 'd₂', 11, 0, CIZGI)
    for V, sozluk, yuk, asagi in (('_U', ust, '_T', '_L'), ('_L', alt, '_U', '_B')):
        sag, sol = ('_b', '_a') if V == '_U' else ('_e', '_c')
        uc = {1: (sag, yuk), 2: (yuk, sol), 3: (sol, asagi), 4: (asagi, sag)}
        for b, m in sozluk.items():
            f.a(V, *uc[b], m, r=10)
    return f


def zig(noktalar, etiket, **k):
    """Paraleller arası kırık çizgi: noktalar (x, y) üstten alta; etiket: her köşenin açısı yazısı."""
    k.setdefault('h', 80)
    f = F(**k)
    ust, alt = noktalar[0][1], noktalar[-1][1]
    xs = [p[0] for p in noktalar]; a, b = min(xs)-7, max(xs)+7
    f.p('_a', a, ust).p('_b', b, ust).p('_c', a, alt).p('_e', b, alt)
    ad = [f'_{i}' for i in range(len(noktalar))]
    for n, p in zip(ad, noktalar):
        f.p(n, p)
    f.l('_a', ad[0], '_b').l('_c', ad[-1], '_e').l(*ad)
    f.y('_b', 'd₁', 11, 0, CIZGI).y('_e', 'd₂', 11, 0, CIZGI)
    return f, ad


def zikzak(acilar, **k):
    """Kenar eğimlerinden kırık çizgi: acilar = her parçanın yön açısı (derece, aşağı)."""
    pts = [(0.0, 0.0)]
    dy = -10/len(acilar)
    for t in acilar:
        x, y = pts[-1]
        pts.append((x + dy/tan(R(t)), y+dy))
    return pts


def saat(h, m, **k):
    k.setdefault('h', 80)
    f = F(**k).p('_O', 0, 0).o('_O', 10)
    for i, ad in ((12, '12'), (3, '3'), (6, '6'), (9, '9')):
        f.p(f'_{i}', pol((0, 0), 90-30*i, 7.2)).y(f'_{i}', ad, 0, 0, CIZGI)
    f.p('_h', pol((0, 0), 90-30*(h % 12)-m/2, 4.6)).p('_m', pol((0, 0), 90-6*m, 7.6))
    return f.l('_O', '_h', renk=VURGU).l('_O', '_m', renk=CIZGI)


# ---------- üçgen yardımcıları ----------
def ayak(P, A, B):
    dx, dy = B[0]-A[0], B[1]-A[1]
    t = ((P[0]-A[0])*dx + (P[1]-A[1])*dy)/(dx*dx+dy*dy)
    return (A[0]+t*dx, A[1]+t*dy)


def ara(A, B, t=.5):
    return (A[0]+(B[0]-A[0])*t, A[1]+(B[1]-A[1])*t)


def yon_(A, B):
    return degrees(atan2(B[1]-A[1], B[0]-A[0]))


def kose(a, b, c):
    """|BC|=a, |AC|=b, |AB|=c için A noktası (B=(0,0), C=(a,0))."""
    x = (c*c + a*a - b*b)/(2*a)
    return (x, sqrt(c*c - x*x))


def uc(A, B=(0, 0), C=(10, 0), **k):
    return F(**k).p('A', A).p('B', B).p('C', C).c('A', 'B', 'C')


def dikucgen(p, q, ab='', ac='', bc='', **k):
    """Dik açı A'da; AB=p (düşey), AC=q (yatay)."""
    f = F(**k).p('A', 0, 0).p('B', 0, p).p('C', q, 0).c('A', 'B', 'C').d('A', 'B', 'C')
    for u, v, m in (('A', 'B', ab), ('A', 'C', ac), ('B', 'C', bc)):
        if m:
            f.s(u, v, m)
    return f
