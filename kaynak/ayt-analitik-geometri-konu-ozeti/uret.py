"""Analitik Geometri (nokta ve doğru) konu özeti üreticisi. Yeni düzen: sayfa başına bir konu. Kullanım: python3 uret.py  ->  konu-ozeti.html"""
import os,sys,math
D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(D,'..','geo-akis'))
from sekil import *
from fractions import Fraction as F

dist=math.dist
# ---------- yardimcilar ----------
def yz(s):return s.replace('class="y"','class="y" style="line-height:17px"')
def H1(t,s,y):return yz(hu(t,s,y))
def yan(a,b,g=6):return f'<div style="display:flex;gap:{g}px;align-items:center">{a}{b}</div>'
def dizi(ogeler,n):
    "tam genislikte sekil + formul sutunlari, altta tek cumle"
    s=''.join(f'<div class="dz"><b class="dt">{t}</b>{f}<div class="df">{m}</div></div>' for t,f,m in ogeler)
    return f'<div class="dizi" style="grid-template-columns:repeat({len(ogeler)},1fr)">{s}</div><div class="dn">{n}</div>'
class Duz:
    "olcekli dik koordinat duzlemi: x ve y'de ayni birim u"
    def __init__(s,u,x0,x1,y0,y1,eksen=True,O=True,w=None,pad=(6,6,6,6)):
        s.u,s.b,s.w,s.pad=u,(x0,x1,y0,y1),w,pad;s.o=''
        if eksen:
            s.o+=ok_(s.p(x0,0),s.p(x1,0))+ok_(s.p(0,y0),s.p(0,y1))
            a,b=s.p(x1,0),s.p(0,y1);s.o+=tx(a[0]-2,a[1]+9,'x',GR,10.5,'Serif')+tx(b[0]+9,b[1]+4,'y',GR,10.5,'Serif')
            if O:s.o+=tx(-7,8,'O',KOY,10,'Serif')
    def p(s,x,y):return (x*s.u,-y*s.u)
    def l(s,a,b,c_=Y,w=2,d=''):s.o+=ln(s.p(*a),s.p(*b),c_,w,d)
    def n(s,a,ad='',dx=0,dy=0,c_=KOY):
        q=s.p(*a);s.o+=nk(q)
        if ad:s.o+=tx(q[0]+dx,q[1]+dy,ad,c_,11,'Serif')
    def t(s,a,m,dx=0,dy=0,c_=KOY,z=11,f='Sans'):q=s.p(*a);s.o+=tx(q[0]+dx,q[1]+dy,m,c_,z,f)
    def xs(s,v,m=None,alt=True):
        q=s.p(v,0);s.o+=ln((q[0],-3),(q[0],3),GR,1.2)+tx(q[0],10 if alt else -10,m or num(v),KOY,10)
    def ys(s,v,m=None,sol=True):
        q=s.p(0,v);m=m or num(v);s.o+=ln((-3,q[1]),(3,q[1]),GR,1.2)+tx(-5 if sol else 5,q[1],m,KOY,10,a='end' if sol else 'start')
    def iz(s,a,xm=None,ym=None,xalt=None,ysol=None):
        "noktadan eksenlere kesikli izdusum + sayilar"
        x,y=a
        s.l(a,(x,0),GR,1,'3 3');s.l(a,(0,y),GR,1,'3 3')
        if xm!='':s.xs(x,xm,y>=0 if xalt is None else xalt)
        if ym!='':s.ys(y,ym,x>=0 if ysol is None else ysol)
    def svg(s,ek=''):
        x0,x1,y0,y1=s.b;l,r,t,b=s.pad;X=x0*s.u-l;W=(x1-x0)*s.u+l+r
        if s.w:X-=(s.w-W)/2;W=s.w
        return svg(round(X,1),round(-y1*s.u-t,1),round(W,1),round((y1-y0)*s.u+t+b,1),s.o+ek)
def ok_(p,q):
    L=dist(p,q);a,b=(q[0]-p[0])/L,(q[1]-p[1])/L
    return ln(p,q,GR,1.3)+f'<polygon points="{q[0]+a*3:.1f},{q[1]+b*3:.1f} {q[0]-a*4-b*3:.1f},{q[1]-b*4+a*3:.1f} {q[0]-a*4+b*3:.1f},{q[1]-b*4-a*3:.1f}" fill="{GR}"/>'
def num(v):return str(v).replace('-','−')
def egim(a,b):return F(b[1]-a[1],b[0]-a[0])
def aciy(m,r,a0,a1,c_=CC):
    "m (piksel) merkezli, a0->a1 derece saat tersi yay"
    p=(m[0]+r*math.cos(math.radians(a0)),m[1]-r*math.sin(math.radians(a0)));q=(m[0]+r*math.cos(math.radians(a1)),m[1]-r*math.sin(math.radians(a1)))
    return f'<path d="M{p[0]:.1f} {p[1]:.1f} A{r} {r} 0 0 0 {q[0]:.1f} {q[1]:.1f}" fill="none" stroke="{c_}" stroke-width="2"/>'
def der(m):return math.degrees(math.atan(m))%180

sys.path.insert(0,D);sys.dont_write_bytecode=True
from e_ortak import H1,ht,kutu,bitir
from math import isclose, sqrt

# ---------- 1. Nokta ve uzaklik ----------
g=Duz(19,-3,3,-2.6,2.6,O=False,pad=(8,8,10,6))
for x,y,r,s in((1.6,1.7,'I','(+, +)'),(-1.6,1.7,'II','(−, +)'),(-1.6,-1.3,'III','(−, −)'),(1.6,-1.3,'IV','(+, −)')):
    g.t((x,y),r,c_=CA,z=13,f='Serif');g.t((x,y),s,dy=15,z=10)
g1=g.svg()
g=Duz(19,-.8,6.6,-.8,4.9,pad=(12,6,8,8))
A,B=(1.5,1.2),(5.5,4.2)
g.l(A,(B[0],A[1]),CB,2);g.l((B[0],A[1]),B,CC,2);g.l(A,B,CA,2.6);g.o+=da(g.p(B[0],A[1]),g.p(*A),g.p(*B),7)
g.n(A,'A',-9,3);g.n(B,'B',7,-8);g.t((3.5,1.2),'Δx',dy=10,c_=CB);g.t((5.5,2.7),'Δy',dx=13,c_=CC)
g2=g.svg()
A,B=(2,3),(8,11);assert dist(A,B)==10
g=Duz(9,-1.4,11,-1,12,w=216)
g.l(A,(8,3),CB,1.8);g.l((8,3),B,CC,1.8);g.l(A,B,CA,2.4);g.o+=da(g.p(8,3),g.p(*A),g.p(*B),7)
g.n(A,'',0,0);g.n(B);g.t(A,'A(2, 3)',14,9);g.t(B,'B(8, 11)',2,-9);g.t((5,7),'?',-9,-6,CA,14)
o11=g.svg()
assert (-3)**2+4**2==25
g=Duz(17,-4.6,3,-.8,5.2,w=216)
g.l((0,0),(-3,4),CA,2.4);g.iz((-3,4),'a','4');g.n((-3,4));g.t((-3,4),'P(a, 4)',-6,-11);g.t((-1.5,2),'5',9,-5,CA,13)
o12=g.svg()
def h1(d_):
    g=Duz(15,-1,4.6,-1,3.8,O=False,pad=(4,4,4,4))
    p=(3,2.4)
    if d_:g.l(p,(3,0),CB,3)
    else:g.l(p,(0,2.4),KIR,3)
    g.n(p);g.t(p,'(a, b)',0,-10,z=10)
    return g.svg()
B1=kutu(1,'Nokta ve Uzaklık',ustu(yan(g1,g2,10),'Uzaklık, dik üçgenin hipotenüsüdür',c('|AB| = √(Δx² + Δy²)',0),'P(a, b) noktasının x eksenine uzaklığı <b>|b|</b>,<br>y eksenine uzaklığı <b>|a|</b> olur.'),
 H1('Örnek 1: |AB| = ?',o11,'|AB|² = 6² + 8²<br>|AB| = 10')+H1('Örnek 2: |OP| = 5, a = ?',o12,'a² + 4² = 5² , II. bölge<br>a = −3')
 +ht((h1(0),h1(1)),'x eksenine<br>uzaklık |a|','x eksenine<br>uzaklık <b>|b|</b>'))

# ---------- 2. Orta ve bolen nokta ----------
def bos(ic,h=88):return svg(0,4,160,h+7,ic)
A,B=(20,72),(140,28);C_=ara(A,B,.5)
o=ln(A,B,Y,2)+tik(A,C_) if False else ln(A,B,Y,2)
def cent(p,q,n=1):
    M=ara(p,q,.5);L=dist(p,q);u=((q[0]-p[0])/L,(q[1]-p[1])/L);o=''
    for i in range(n):
        k=(i-(n-1)/2)*3.6;x,y=M[0]+u[0]*k,M[1]+u[1]*k;o+=ln((x-u[1]*5,y+u[0]*5),(x+u[1]*5,y-u[0]*5),KOY,1.6)
    return o
o+=cent(A,C_)+cent(C_,B)+nk(A,B)+nk(C_)+ko(A,'A',-8,8)+ko(B,'B',8,-8)+ko(C_,'C',-4,-12)
s1=bos(o)
A,B=(10,80),(94,48);P=ara(A,B,2/3);Q=ara(A,B,1.5)
o=ln(A,B,Y,2)+ln(B,Q,Y,1.6,'4 3')+nk(A,B)+''.join(f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="3.5" fill="{k}"/>' for p,k in((P,CA),(Q,CC)))
o+=ko(A,'A',-3,13)+ko(B,'B',2,13)+ko(P,'P',-4,-12)+ko(Q,'Q',-2,-13)+tx(P[0],P[1]+17,'içten',CA,10)+tx(Q[0]-4,Q[1]+15,'dıştan',CC,10)
s2=bos(o)
T=[(78,10),(18,82),(142,82)];A,B,C_=T
G=((A[0]+B[0]+C_[0])/3,(A[1]+B[1]+C_[1])/3)
o=cok(T,'#fde9d6',Y,1.8)+''.join(ln(T[i],ara(T[(i+1)%3],T[(i+2)%3],.5),CA,1.3) for i in range(3))+nk(G)+ko(A,'A',-10,0)+ko(B,'B',-8,3)+ko(C_,'C',8,3)+ko(G,'G',11,-17)
s3=bos(o)
P4=[(14,80),(108,80),(146,20),(52,20)];M=ara(P4[0],P4[2],.5)
o=cok(P4,'#e3ecff',Y,1.8)+ln(P4[0],P4[2],CA,1.5)+ln(P4[1],P4[3],CB,1.5)+nk(M)
for p,s,dx,dy in zip(P4,'ABCD',(-7,8,8,-8),(8,8,-7,-7)):o+=ko(p,s,dx,dy)
s4=bos(o)
top2=dizi([('Orta nokta',s1,c('C = (A + B) / 2',0)),('Bölen nokta',s2,c('|AP| / |PB| = m / n',0)),('Ağırlık merkezi',s3,c('G = (A + B + C) / 3',0)),('Paralelkenar',s4,c('A + C = B + D',0))],
 'İşlemler <b>x ve y için ayrı ayrı</b> yapılır; [AB] üzerinde x ve y farkları da <b>m : n</b> oranındadır.')
A,B=(1,1),(10,7);P=(7,5)
assert (P[0]-A[0])/(B[0]-P[0])==2 and (P[1]-A[1])/(B[1]-P[1])==2
g=Duz(11.5,-1,12,-1.4,8.6,w=216)
g.l(A,B,Y,2);g.n(A);g.n(B);g.n(P);g.t(A,'A(1, 1)',25,1);g.t(B,'B(10, 7)',-8,-12);g.t(P,'P(x, y)',-19,-11,CA)
o21=g.svg()
A,B,C_=(1,1),(5,3),(7,4)
assert egim(A,B)==egim(B,C_) and abs(dist(A,C_)/dist(B,C_)-3)<1e-9
g=Duz(17,-1,8.6,-1.2,5.4,w=216)
g.l(A,B,Y,2);g.l(B,C_,Y,2);g.n(A);g.n(B);g.n(C_);g.t(A,'A(1, 1)',27,2);g.t(B,'B(5, 3)',-6,-12);g.t(C_,'C',4,-11,CA,12,'Serif')
o22=g.svg()
def h2(d_):
    Q=[(8,46),(56,46),(70,8),(22,8)]
    o=cok(Q,'none',Y,1.6)+ln(Q[0],Q[2] if d_ else Q[1],CB if d_ else KIR,2.6)+ln(Q[1] if d_ else Q[2],Q[3],CB if d_ else KIR,2.6)
    for p,s,dx,dy in zip(Q,'ABCD',(-6,7,7,-7),(5,5,-4,-4)):o+=ko(p,s,dx,dy)
    return svg(-4,-1,86,56,o)
B2=kutu(2,'Orta ve Bölen Nokta',top2,
 H1('Örnek 1: |AP| = 2|PB|, P = ?',o21,'x = 1 + 9 · 2/3 = 7<br>y = 1 + 6 · 2/3 = 5')+H1('Örnek 2: |AC| = 3|BC|, C = ?',o22,'|AB| = 2 |BC|<br>C = (5 + 2, 3 + 1) = (7, 4)')
 +ht((h2(0),h2(1)),'Paralelkenarda<br>A + B = C + D','Karşı köşeler:<br><b>A + C = B + D</b>'))

# ---------- 3. Egim ----------
def eg(a,yazi=None):
    "a: egim acisi (derece)"
    g=Duz(1,-55,72,-18,66,O=False,pad=(6,6,8,4))
    if a==0:
        g.l((-48,34),(62,34),CA,2.6)
    elif a==90:
        g.l((34,-14),(34,60),CA,2.6);g.o+=da(g.p(34,0),g.p(60,0),g.p(34,40),8);g.t((34,0),'90°',17,-18,CC)
    else:
        m=math.tan(math.radians(a));x0=14 if a<90 else 22
        ya,yb=-14,58;g.l((x0+ya/m,ya),(x0+yb/m,yb),CA,2.6)
        g.o+=aciy(g.p(x0,0),13,0,a);g.t((x0,0),'α',(18 if a<90 else 14),-(10 if a<90 else 18),CC,13)
    return g.svg()
top3=dizi([('Pozitif',eg(52),c('m > 0 &nbsp;(α dar)',0)),('Negatif',eg(128),c('m &lt; 0 &nbsp;(α geniş)',0)),('Sıfır',eg(0),c('m = 0 &nbsp;(α = 0°)',0)),('Tanımsız',eg(90),c('α = 90°',0))],
 '<b style="font-size:14px">m = tan α = Δy / Δx</b> &nbsp; (α: doğrunun <b>x ekseninin pozitif yönüyle</b> yaptığı açı)')
A,B=(1,6),(5,2);assert egim(A,B)==-1
g=Duz(19,-1,8.6,-1.4,8,w=216)
g.l((-.3,7.3),(8,-1),Y,2);g.iz(A,'1','6');g.iz(B,'5','k');g.n(A,'A',8,-7);g.n(B,'B',8,-7)
g.o+=aciy(g.p(7,0),13,0,135);g.t((7,0),'135°',13,-19,CC)
o31=g.svg()
A,B,C_=(-3,-1),(3,2),(7,4);assert egim(A,B)==egim(B,C_)==F(1,2)
g=Duz(15,-4.4,8.6,-2.2,5.6,w=216,O=False)
g.l((-4,-1.5),(8,4.5),Y,2);g.iz(A,'−3','−1');g.iz(B,'3','2');g.iz(C_,'7','k')
g.n(A,'A',4,11);g.n(B,'B',-3,-10);g.n(C_,'C',-3,-10)
o32=g.svg()
def h3(d_):
    g=Duz(1,-30,46,-8,40,O=False,pad=(3,3,6,12))
    g.l((-6,-8),(26,35),Y,2)
    a=der(43/32);g.o+=aciy(g.p(0,0),12,0,a,CB) if d_ else aciy(g.p(0,0),12,a,180,KIR)
    g.t((0,0),'α',17 if d_ else -13,-9 if d_ else -15,CB if d_ else KIR,13)
    return g.svg()
B3=kutu(3,'Eğim',top3,
 H1('Örnek 1: k = ?',o31,'tan 135° = −1 = (k − 6) / (5 − 1)<br>k = 2')+H1('Örnek 2: A, B, C doğrusal, k = ?',o32,'3 / 6 = (k − 2) / 4<br>k = 4')
 +ht((h3(0),h3(1)),'α, x ekseninin<br>negatif yönüyle','α, x ekseninin<br><b>pozitif</b> yönüyle'))

# ---------- 4. Dogru denklemi ----------
def kd():return Duz(15,-1.8,5,-1.2,4.6,O=False,pad=(8,8,6,6))
g=kd();g.l((-.5,.75),(4.5,4.25),CA,2.4);g.n((2,2.5));g.t((2,2.5),'(x₁, y₁)',21,9,z=10);s1=g.svg()
g=kd();g.l((-1.5,3.6),(4.9,-.24),CA,2.4);s2=g.svg()
g=kd();g.l((-1,4),(3.8,-.8),CA,2.4);g.n((3,0));g.n((0,3));g.t((3,0),'a',-6,11,CC,12);g.t((0,3),'b',-9,3,CC,12);s3=g.svg()
g=kd();g.l((3,-1),(3,4),CA,2.4);g.l((-1.5,2),(4.6,2),CB,2.4);g.t((3,4),'x = a',19,3,CA,10.5);g.t((1.35,2),'y = b',0,-9,CB,10.5);s4=g.svg()
top4=dizi([('Eğim – nokta',s1,c('y − y₁ = m (x − x₁)',0)),('Genel denklem',s2,c('ax + by + c = 0<br>m = −a / b',0)),('Eksen kesenleri',s3,c('x / a + y / b = 1',0)),('Eksenlere paralel',s4,c('x = a , y = b',0))],
 'Nokta doğrunun üzerindeyse koordinatları <b>denklemi sağlar</b>.')
A=(2,3);assert 3==2*2-1
g=Duz(19,-1.6,5,-2,6,w=216,O=False)
g.l((-.4,-1.8),(3.4,5.8),Y,2);g.iz(A,'2','3');g.n(A,'A',10,3);g.t((3.4,5.8),'m = 2',24,4,CA)
o41=g.svg()
P=(2,2);assert F(2,6)+F(2,3)==1
g=Duz(23,-1,7.4,-1,4.4,w=216)
g.l((-.7,3.35),(7,-.5),Y,2);g.xs(6);g.t((0,3),'3',8,-7,z=10);g.iz(P,'a','a');g.n(P);g.t(P,'P(a, a)',20,-9)
o42=g.svg()
def h4(d_):
    g=Duz(13,-1,4.6,-1.4,4.5,O=False,pad=(4,4,4,6))
    if d_:g.l((3,-1),(3,3),CB,2.8)
    else:g.l((-.8,3),(4,3),KIR,2.8)
    g.t((1.6,1.2) if not d_ else (1.4,1.6),'x = 3',0,0,z=10.5)
    return g.svg()
B4=kutu(4,'Doğru Denklemi',top4,
 H1('Örnek 1: Doğrunun denklemi?',o41,'y − 3 = 2 (x − 2)<br>y = 2x − 1')+H1('Örnek 2: a = ?',o42,'a / 6 + a / 3 = 1<br>a = 2')
 +ht((h4(0),h4(1)),'x = 3 yatay<br>doğrudur','x = 3 <b>düşey</b><br>doğrudur'))

# ---------- 5. Iki dogru ----------
def cift(a,b,ek=None):
    g=Duz(1,-30,70,-14,64,O=False,pad=(10,10,8,4))
    g.l(*a,CA,2.4);g.l(*b,CB,2.4)
    if ek:ek(g)
    return g.svg()
s1=cift(((-22,5),(62,47)),((-5,58),(55,-8)),lambda g:g.n((19.57,31)))
s2=cift(((-22,8),(50,56)),((-4,-8),(64,37.33)))
g=Duz(1,-30,70,-14,64,O=False,pad=(10,10,8,4));g.l((-20,2),(60,52),CA,5);g.l((-20,2),(60,52),CB,2.4,'6 6');s3=g.svg()
def dk(g):
    P=(24,30);g.o+=da(g.p(*P),g.p(54,50),g.p(4,60),8);g.n(P)
s4=cift(((-18,2),(60,54)),((12,48),(48,-6)),dk)
top5=dizi([('Kesişen',s1,c('m₁ ≠ m₂',0)),('Paralel',s2,c('m₁ = m₂ , n₁ ≠ n₂',0)),('Çakışık',s3,c('m₁ = m₂ , n₁ = n₂',0)),('Dik',s4,c('m₁ · m₂ = −1',0))],
 '<b>y = mx + n</b> doğrusunda eğim m’dir; kesişim noktası iki denklem <b>birlikte çözülerek</b> bulunur.')
K=(2,3);assert K[1]==K[0]+1 and K[1]==-2*K[0]+7
g=Duz(19,-2,5.4,-1.2,6.2,w=216,O=False,pad=(6,40,6,12))
g.l((-1.8,-.8),(4.6,5.6),CA,2);g.l((1,5),(3.9,-.8),CB,2);g.n(K,'K',12,1)
g.t((4.6,5.6),'y = x + 1',37,2,CA,10.5);g.t((3.9,-.8),'y = −2x + 7',30,9,CB,10.5)
o51=g.svg()
assert F(2,3)*F(-3,2)==-1 and 3*4+2*1-14==0
g=Duz(19,-3.8,6.4,-1.6,5.8,w=216,O=False)
g.l((-3.6,-.4),(4.8,5.2),CA,2);g.l((1.4,4.9),(5.4,-1.1),CB,2)
H=(30/13,46/13);g.o+=da(g.p(*H),g.p(4.8,5.2),g.p(4,1),7);g.iz((4,1),'4','1');g.n((4,1),'A',10,-5)
g.t((-2,.67),'d₁',-6,-9,CA,12);g.t((5.4,-1.1),'d₂',10,-4,CB,12)
o52=g.svg()
def h5(d_):
    g=Duz(1,0,60,0,52,eksen=False,pad=(2,2,8,2))
    if d_:g.l((12,4),(36,52),CB,2.4);g.l((2,42),(58,14),CB,2.4);g.o+=da(g.p(26,30),g.p(36,50),g.p(48,19),7)
    else:g.l((12,2),(38,54),KIR,2.4);g.l((22,54),(48,2),KIR,2.4)
    return g.svg()
B5=kutu(5,'İki Doğru',top5,
 H1('Örnek 1: Kesişim noktası K = ?',o51,'x + 1 = −2x + 7<br>x = 2 , K(2, 3)')+H1('Örnek 2: d₂’nin denklemi?',o52+'<div style="font-size:10.5px;line-height:14px">d₁: 2x − 3y + 6 = 0 , d₂ ⊥ d₁</div>','m = −3/2 '+OK+' 3x + 2y − 14 = 0')
 +ht((h5(0),h5(1)),'Dik doğrularda<br>m₂ = −m₁','Dik doğrularda<br><b>m₁ · m₂ = −1</b>'))

# ---------- 6. Uzaklik ----------
def ayak(p,a,b,c_):
    t=(a*p[0]+b*p[1]+c_)/(a*a+b*b);return (p[0]-a*t,p[1]-b*t)
g=Duz(1,-14,104,-10,90,O=False,pad=(6,6,8,4))
P=(68,70);H=ayak(P,1,2,-100);g.l((-8,54),(100,0),Y,2.2);g.l(P,H,CB,2.4);g.o+=da(g.p(*H),g.p(100,0),g.p(*P),7);g.n(P);g.t(P,'P(x₀, y₀)',0,-10,z=10.5);g.t(ara(P,H,.5),'d',10,2,CB,13);g.t((40,-9),'ax + by + c = 0',z=9)
g1=g.svg()
g=Duz(1,-14,104,-10,90,O=False,pad=(6,6,8,4))
g.l((-8,49),(90,0),Y,2.2);g.l((16,77),(104,33),Y,2.2)
P=(40,65);H=ayak(P,1,2,-90);g.l(P,H,CB,2.4);g.o+=da(g.p(*H),g.p(90,0),g.p(*P),7);g.t(ara(P,H,.5),'d',10,2,CB,13);g.t((40,-9),'ax + by + c₂ = 0',z=9);g.t((66,81),'ax + by + c₁ = 0',z=9)
g2=g.svg()
P,H=(5,6),(1.4,1.2);assert 3*5+4*6-9==30 and abs(3*H[0]+4*H[1]-9)<1e-9 and abs(dist(P,H)-6)<1e-9
g=Duz(17,-1.2,7,-1.2,7.2,w=216)
g.l((-1,3),(4.6,-1.2),Y,2);g.l(P,H,CB,2.2);g.o+=da(g.p(*H),g.p(4.6,-1.2),g.p(*P),7);g.iz(P,'5','6');g.n(P,'P',9,-5);g.t((3.2,3.6),'h',10,4,CB,14)
o61=g.svg()+'<div style="font-size:10.5px;line-height:14px">3x + 4y − 9 = 0</div>'
# 4x-3y+12=0, 4x-3y-8=0
assert abs(12-(-8))/5==4
g=Duz(17,-4.6,6,-3.6,5.6,w=216,O=False)
g.l((-3.9,-1.2),(1,5.333),CA,2);g.l((-.4,-3.2),(5.6,4.8),CB,2)
P=(-1.5,2);H=ayak(P,4,-3,-8);assert abs(dist(P,H)-4)<1e-9
g.l(P,H,CC,2.2);g.o+=da(g.p(*H),g.p(5.6,4.8),g.p(*P),7);g.t(ara(P,H,.25),'h',3,-11,CC,14)
g.t((1,5.333),'d₁',11,1,CA,12);g.t((5.6,4.8),'d₂',10,3,CB,12)
o62=g.svg()
def h6(d_):
    g=Duz(1,0,66,0,52,eksen=False,pad=(2,2,6,2))
    g.l((2,6),(64,37),Y,2);P=(20,44)
    if d_:H=ayak(P,1,-2,10);g.l(P,H,CB,2.6);g.o+=da(g.p(*H),g.p(64,37),g.p(*P),6)
    else:g.l(P,(20,15),KIR,2.6)
    g.n(P)
    return g.svg()
B6=kutu(6,'Uzaklık',ustu(yan(g1,g2,8),'Uzaklık her zaman dik ölçülür',c('d = |ax₀ + by₀ + c| / √(a² + b²)',0).replace('<span ','<span style="font-size:14px" ',0)+'<br>d = |c₁ − c₂| / √(a² + b²)','İkinci bağıntı <b>paralel</b> iki doğru içindir;<br>x ve y katsayıları <b>aynı</b> olmalı.'),
 H1('Örnek 1: h kaç birim?',o61,'h = |3·5 + 4·6 − 9| / √(3² + 4²)<br>h = 30 / 5 = 6')+H1('Örnek 2: d₁ // d₂, h = ?',o62+'<div style="font-size:10.5px;line-height:14px">d₁: 4x − 3y + 12 = 0<br>d₂: 4x − 3y − 8 = 0</div>','h = |12 − (−8)| / 5<br>h = 4')
 +ht((h6(0),h6(1)),'Düşey uzunluk<br>alınır','<b>Dik</b> uzunluk<br>alınır'))

# ---------- 7. Alan ----------
g=Duz(1,-12,112,-10,88,O=False,pad=(8,8,10,4))
T=[(18,18),(96,30),(44,74)];g.o+=cok([g.p(*p) for p in T],'#fde9d6',Y,2)
for p,s,dx,dy in zip(T,('(x₁, y₁)','(x₂, y₂)','(x₃, y₃)'),(10,-2,0),(11,13,-11)):g.n(p);g.t(p,s,dx,dy,z=10)
g1=g.svg()
g=Duz(1,-14,104,-10,88,pad=(12,6,8,10))
g.o+=cok([g.p(0,0),g.p(76,0),g.p(0,60)],'#e3ecff','none',0);g.l((-10,67.9),(90,-11),Y,2);g.t((76,0),'a',2,11,CC,13);g.t((0,60),'b',-9,3,CC,13);g.n((76,0));g.n((0,60))
g2=g.svg()
A,B,C_=(1,1),(7,2),(3,6)
assert abs(A[0]*(B[1]-C_[1])+B[0]*(C_[1]-A[1])+C_[0]*(A[1]-B[1]))/2==14
g=Duz(21,-1,8.4,-1,7.2,w=216)
g.o+=cok([g.p(*A),g.p(*B),g.p(*C_)],'#fde9d6',Y,2);g.n(A);g.n(B);g.n(C_);g.t(A,'A(1, 1)',17,10);g.t(B,'B(7, 2)',4,11);g.t(C_,'C(3, 6)',6,-10)
o71=g.svg()
assert 2*(-10)+20==0 and -5*4+20==0 and abs(-10*4)/2==20
g=Duz(13.5,-11.8,3,-1.6,6,w=216)
g.o+=cok([g.p(0,0),g.p(-10,0),g.p(0,4)],'#e3ecff','none',0);g.l((-11.5,-.6),(2.4,4.96),Y,2);g.n((-10,0));g.n((0,4));g.xs(-10);g.t((0,4),'4',-7,-8,z=10)
g.t((-7,4),'2x − 5y + 20 = 0',0,0,z=10.5)
o72=g.svg()
def h7(d_):
    g=Duz(1,-44,16,-8,40,O=False,pad=(3,6,6,14))
    g.o+=cok([g.p(0,0),g.p(-34,0),g.p(0,24)],ACIK_ if d_ else '#ffd9d9','none',0);g.l((-42,-5.6),(3,26),Y,2)
    g.t((-34,0),'a',0,10,z=11);g.t((0,24),'b',-8,-3,z=11)
    return g.svg()
ACIK_='#def3e7'
B7=kutu(7,'Alan',ustu(yan(g1,g2,8),'Üç köşeden veya eksen kesenlerinden alan',c('Alan = ½ |x₁(y₂ − y₃) + x₂(y₃ − y₁) + x₃(y₁ − y₂)|',0).replace('<span ','<span class="kck" '),'Eksenlerle oluşan üçgende<br><b>Alan = |a · b| / 2</b> olur.'),
 H1('Örnek 1: ABC üçgeninin alanı?',o71,'½ |1·(−4) + 7·5 + 3·(−1)|<br>= 14')+H1('Örnek 2: Boyalı alan?',o72,'a = −10 , b = 4<br>|−10 · 4| / 2 = 20')
 +ht((h7(0),h7(1)),'a &lt; 0 ise<br>alan = a · b / 2','Mutlak değer:<br><b>|a · b| / 2</b>'))

# ---------- yeni duzen: kural, neden, sen dene, sik hata ----------
# cevap denetimi
assert dist((1,2),(4,6))==5 and dist((3,0),(1,4))==dist((3,0),(7,2))
assert ((1+4+7)/3,(2+0+7)/3)==(4,3) and (1+7-5,1+6-2)==(3,5)
assert egim((2,1),(5,10))==3 and isclose(math.tan(math.radians(120)),-sqrt(3)) and egim((1,2),(3,6))==egim((3,6),(6,12))
assert 3*1-1==2 and 2*6+3*0-12==0 and -2*1+8==6 and -2*3+8==2 and isclose(dist((4,0),(0,8)),4*sqrt(5))
assert all(F(a,3)==F(2,a+1) for a in (2,-3))
assert F(abs(-10),5)==2 and F(abs(5-(-10)),10)==F(3,2) and abs(4*2-3*F(19,3)+1)/5==2
alan=lambda A,B,C: abs(A[0]*(B[1]-C[1])+B[0]*(C[1]-A[1])+C[0]*(A[1]-B[1]))/2
assert alan((0,0),(4,0),(1,5))==10 and alan((1,1),(5,3),(3,7))==10 and alan((1,1),(5,3),(23,7))==10

E=[
('Analitik düzlemde her nokta <b>(x, y)</b> sıralı ikilisidir. İki nokta arasındaki uzaklığı yatay ve düşey farklardan bulursun.',
 '[AB] bir dik üçgenin hipotenüsüdür; dik kenarları Δx ve Δy’dir. Formül Pisagor’dan başka bir şey değildir.',
 [('A(1, 2) ve B(4, 6) ise |AB| kaçtır?','5'),('P(−7, 3) noktasının x eksenine uzaklığı kaç birimdir?','3'),
  ('x ekseni üzerindeki P noktası A(1, 4) ve B(7, 2) noktalarına eşit uzaklıktaysa P’nin apsisi kaçtır?','3')],
 [('P(a, b) noktasının x eksenine uzaklığı nedir?','x eksenine uzaklık düşey ölçülür, onu ordinat verir.','|a|','|b|')]),
('Bir doğru parçasını bölen noktayı bulurken x’leri ve y’leri <b>ayrı ayrı</b> işlersin.',
 'Bölen nokta doğru üzerinde hangi oranda ilerlerse, x ve y farklarında da aynı oranda ilerler (Thales).',
 [('A(2, −1) ile B(6, 5) noktalarının orta noktası nedir?','(4, 2)'),('A(1, 2), B(4, 0), C(7, 7) üçgeninin ağırlık merkezi nedir?','(4, 3)'),
  ('A(1, 1), B(5, 2), C(7, 6) veriliyor. ABCD paralelkenarında D köşesi nedir?','(3, 5)')],
 [('Paralelkenarda köşe bağıntısı hangisidir?','Köşegenler birbirini ortalar; karşı köşeler toplanır.','A+B=C+D','A+C=B+D'),
  ('|AP| / |PB| = 2/3, A(1, 1), B(11, 6) ise P’nin apsisi?','Parça : parça oranını parça : bütün oranına çevir: |AP| / |AB| = 2/5.','23/3','5')]),
('<b>Eğim</b>, doğrunun dikliğidir: x bir birim artınca y’nin ne kadar değiştiğini söyler.',
 'Δy / Δx oranı, eğim üçgeninde karşı dik kenar / komşu dik kenardır; bu da tan α’dır.',
 [('A(2, 1) ve B(5, 10) noktalarından geçen doğrunun eğimi kaçtır?','3'),('x ekseniyle pozitif yönde 120° açı yapan doğrunun eğimi kaçtır?','−√3'),
  ('A(1, 2), B(3, k), C(6, 12) noktaları doğrusal ise k kaçtır?','6')],
 [('Eğim açısı α hangi açıdır?','α, x ekseninin pozitif yönünden saat yönünün tersine ölçülür.','negatif yönle','pozitif yönle'),
  ('A(1, 2), B(5, 10) ise AB’nin eğimi?','Payda x farkı, pay y farkıdır: m = Δy / Δx.','1/2','2')]),
('Bir doğruyu yazmak için <b>bir nokta ve eğim</b> (ya da iki nokta) yeter.',
 'Doğrunun her noktası, verilen noktayla aynı eğimi verir: (y − y₁) / (x − x₁) = m. İçler dışlar yapınca denklem çıkar.',
 [('A(1, 2) noktasından geçen ve eğimi 3 olan doğrunun denklemi nedir?','y = 3x − 1'),('2x + 3y − 12 = 0 doğrusu x eksenini hangi apsiste keser?','6'),
  ('(1, 6) ve (3, 2) noktalarından geçen doğrunun eksenleri kestiği iki nokta arası kaç birimdir?','4√5')],
 [('x = 3 doğrusu nasıl bir doğrudur?','x sabit, y her değeri alır.','yatay','düşey'),
  ('2x + 3y − 6 = 0 doğrusunun eğimi?','y’yi yalnız bırak: y = −(2/3)x + 2.','2/3','−2/3')]),
('İki doğrunun durumunu önce <b>eğimlerine</b> bakarak anlarsın.',
 'Paralel doğrular x eksenine aynı açıyı yapar, eğimleri eşittir. Dik doğruda açı 90° artar: tan(α + 90°) = −1 / tan α.',
 [('y = 2x + 1 doğrusuna paralel bir doğrunun eğimi kaçtır?','2'),('y = 3x − 2 doğrusuna dik bir doğrunun eğimi kaçtır?','−1/3'),
  ('ax + 2y − 5 = 0 ile 3x + (a + 1)y + 1 = 0 paralel ise a’nın alabileceği değerlerin toplamı kaçtır?','−1')],
 [('Dik iki doğrunun eğimleri için hangisi doğru?','İşaret değişir ve sayı ters çevrilir.','m₂ = −m₁','m₁ · m₂ = −1')]),
('Bir noktanın doğruya uzaklığı, doğruya indirilen <b>dikmenin</b> boyudur.',
 'Noktadan doğruya giden yolların en kısası diktir. Paydadaki √(a² + b²), denklemin kaç katla yazıldığını dengeler.',
 [('Orijinin 3x + 4y − 10 = 0 doğrusuna uzaklığı kaçtır?','2'),('6x + 8y + 5 = 0 ile 3x + 4y − 5 = 0 doğruları arası kaç birimdir?','3/2'),
  ('P(2, k) noktasının 4x − 3y + 1 = 0 doğrusuna uzaklığı 2 ve k &gt; 0 ise k kaçtır?','19/3')],
 [('Noktadan doğruya uzaklık nasıl ölçülür?','Düşey uzunluk, doğru eğikse uzaklıktan büyüktür.','düşey','dik'),
  ('3x+4y−8=0 ile 6x+8y+4=0 arası?','Önce katsayıları eşitle: 3x + 4y + 2 = 0.','12/5','2')]),
('Köşeleri bilinen üçgenin alanını <b>koordinatlardan</b> doğrudan hesaplarsın.',
 'Formül, üçgeni çevreleyen dikdörtgenden köşedeki dik üçgenleri çıkarmanın kısa yazılışıdır. Mutlak değer, köşe sırasından gelen eksi işaretini siler.',
 [('Eksenleri 6 ve 4 noktalarında kesen doğrunun eksenlerle oluşturduğu üçgenin alanı kaçtır?','12'),('O(0, 0), A(4, 0), B(1, 5) üçgeninin alanı kaçtır?','10'),
  ('A(1, 1), B(5, 3), C(k, 7) üçgeninin alanı 10 ise k’nin alabileceği değerlerin toplamı kaçtır?','26')],
 [('Eksen kesenleri a ve b, a &lt; 0 ise alan?','Alan negatif olamaz.','a · b / 2','|a · b| / 2')]),
]
# ---------- sen dene sekilleri ----------
def sd(u,x0,x1,y0,y1,**k):return Duz(u,x0,x1,y0,y1,pad=(16,16,10,8),**k)
SK={}
g=sd(12,-.6,5.4,-.6,6.8);g.l((1,2),(4,6),CA,2.4);g.iz((1,2),'1','2');g.iz((4,6),'4','6');g.n((1,2),'A',-9,-3);g.n((4,6),'B',9,-3);g.t((2.5,4),'?',-9,-4,CC,13);SK[1,1]=g.svg()
g=sd(12,-.6,8.6,-.6,7);P4=[(1,1),(5,2),(7,6),(3,5)];g.o+=cok([g.p(*p) for p in P4],'none',Y,1.8)
for p,s_,dx,dy in zip(P4,('A(1, 1)','B(5, 2)','C(7, 6)','D = ?'),(14,16,0,-4),(9,8,-9,-9)):g.n(p);g.t(p,s_,dx,dy,z=10)
SK[2,3]=g.svg()
g=sd(12,-4,4,-1,6);g.l((2.6,-.6),(-.9,5.46),CA,2.4);g.o+=aciy(g.p(2.25,0),12,0,120);g.t((2.25,0),'120°',17,-17,CC,11);SK[3,2]=g.svg()
g=sd(9,-1,7,-1,9.4);g.l((-.4,8.8),(4.5,-1),Y,2);g.l((0,8),(4,0),CA,3);g.n((1,6),'(1, 6)',17,-4);g.n((3,2),'(3, 2)',17,-4);g.n((0,8));g.n((4,0));SK[4,3]=g.svg()
g=sd(13,-2,4.6,-2.4,3.6,O=False);g.l((-.1,-2.3),(1.8,3.4),CA,2.4);g.l((-2,1.67),(4.4,-.47),CB,2.4,'6 4');g.o+=da(g.p(.8,.4),g.p(1.8,3.4),g.p(4.4,-.8),7);g.pad=(16,56,14,8);g.t((1.8,3.4),'y = 3x − 2',31,3,CA,10.5);g.t((4.4,-.47),'?',8,0,CB,13);SK[5,2]=g.svg()
g=sd(1,-10,90,-10,70,eksen=False);g.l((0,40),(70,0),CA,2.2);g.l((14,66),(92,21.4),CB,2.2);P0=(35,20);g.l(P0,ayak(P0,-4,-7,0) if False else (49.6,45.6),CC,2);g.o+=da(g.p(35,20),g.p(70,0),g.p(49.6,45.6),6);g.t((42,33),'?',9,2,CC,13)
g.pad=(20,30,18,14);g.t((14,12),'3x + 4y − 5 = 0',0,4,CA,9.5);g.t((62,62),'6x + 8y + 5 = 0',0,0,CB,9.5);SK[6,2]=g.svg()
g=sd(14,-1,5.6,-.8,5.8);g.o+=cok([g.p(0,0),g.p(4,0),g.p(1,5)],'#fde9d6',Y,2);g.n((4,0),'A(4, 0)',6,11);g.n((1,5),'B(1, 5)',24,-3);SK[7,2]=g.svg()
bitir(D,'ayt-analitik-geometri-konu-ozeti','Analitik Geometri',
 ['Nokta ve uzaklık','Bölen nokta','Eğim','Doğru denklemi','İki doğru','Uzaklık','Alan'],[B1,B2,B3,B4,B5,B6,B7],E,sekiller=SK)
