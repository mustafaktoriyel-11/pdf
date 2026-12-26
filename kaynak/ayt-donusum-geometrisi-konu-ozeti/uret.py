"""AYT Dönüşüm Geometrisi konu özeti üreticisi. Yeni düzen: sayfa başına bir konu. Kullanım: python3 uret.py  ->  konu-ozeti.html"""
import os,sys,math
D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(D,'..','geo-akis'))
from sekil import *

S=math.sqrt;dist=math.dist
MAVI,TUR,YES='#2456c8',CC,CB
DOLU,DOLG='#fde0c2','#dfe7ff'
# ---------- donusumler (math koordinati: y yukari) ----------
def otele(p,a,b):return (p[0]+a,p[1]+b)
def nsim(p,m):return (2*m[0]-p[0],2*m[1]-p[1])
def dsim(p,a,b,c_):
    "ax+by+c=0 dogrusuna gore simetri; orta nokta ve diklik denetimi"
    k=(a*p[0]+b*p[1]+c_)/(a*a+b*b);q=(p[0]-2*a*k,p[1]-2*b*k);m=ara(p,q,.5)
    assert abs(a*m[0]+b*m[1]+c_)<1e-9 and abs((q[0]-p[0])*(-b)+(q[1]-p[1])*a)<1e-9
    return q
def don(p,al,m=(0,0)):
    t=math.radians(al);x,y=p[0]-m[0],p[1]-m[1];q=(m[0]+x*math.cos(t)-y*math.sin(t),m[1]+x*math.sin(t)+y*math.cos(t))
    assert abs(dist(q,m)-dist(p,m))<1e-9
    return q
def es(p,q):
    assert dist(p,q)<1e-9,(p,q)
    return True

# ---------- duzlem ----------
class Dz:
    def __init__(s,x0,x1,y0,y1,u,grid=True,xl=True,o=(-6,8)):
        s.x0,s.x1,s.y0,s.y1,s.u=x0,x1,y0,y1,u;s.o=''
        if grid:
            for i in range(math.ceil(x0),math.floor(x1)+1):s.o+=ln(s.m((i,y0)),s.m((i,y1)),'#ececec',.8)
            for j in range(math.ceil(y0),math.floor(y1)+1):s.o+=ln(s.m((x0,j)),s.m((x1,j)),'#ececec',.8)
        g='#8a8178'
        a,b=s.m((x0,0)),s.m((x1,0));s.o+=ln(a,b,g,1.3)+f'<polygon points="{b[0]+5:.1f} {b[1]:.1f} {b[0]-2:.1f} {b[1]-3.5:.1f} {b[0]-2:.1f} {b[1]+3.5:.1f}" fill="{g}"/>'
        a,b=s.m((0,y0)),s.m((0,y1));s.o+=ln(a,b,g,1.3)+f'<polygon points="{b[0]:.1f} {b[1]-5:.1f} {b[0]-3.5:.1f} {b[1]+2:.1f} {b[0]+3.5:.1f} {b[1]+2:.1f}" fill="{g}"/>'
        e=s.m((x1,0));s.o+=tx(e[0]+2,e[1]+9,'x',g,10,'Serif');e=s.m((0,y1));s.o+=tx(e[0]+9,e[1]-1,'y',g,10,'Serif')
        s.o+=tx(o[0],o[1],'O',g,9.5,'Serif')
    def m(s,p):return (p[0]*s.u,-p[1]*s.u)
    def ic(s,p):assert s.x0-1e-9<=p[0]<=s.x1+1e-9 and s.y0-1e-9<=p[1]<=s.y1+1e-9,(p,s.x0,s.x1,s.y0,s.y1)
    def t(s,p,m,dx=0,dy=0,c_=KOY,z=11,a='middle',f='Sans'):
        q=s.m(p);s.o+=tx(q[0]+dx,q[1]+dy,m,c_,z,f,a);return s
    def seg(s,p,q,c_=Y,w=2,d=''):
        s.ic(p);s.ic(q);s.o+=ln(s.m(p),s.m(q),c_,w,d);return s
    def nk(s,p,c_=TUR,r=3.6):
        s.ic(p);q=s.m(p);s.o+=f'<circle cx="{q[0]:.1f}" cy="{q[1]:.1f}" r="{r}" fill="{c_}"/>';return s
    def poly(s,ps,g=False):
        for p in ps:s.ic(p)
        k,f=(MAVI,DOLG) if g else (TUR,DOLU)
        s.o+=cok([s.m(p) for p in ps],f,k,2,'5 3' if g else '');return s
    def cem(s,m,r,g=False):
        s.ic((m[0]-r,m[1]-r));s.ic((m[0]+r,m[1]+r));q=s.m(m);k,f=(MAVI,DOLG) if g else (TUR,DOLU)
        s.o+=f'<circle cx="{q[0]:.1f}" cy="{q[1]:.1f}" r="{r*s.u:.1f}" fill="{f}" stroke="{k}" stroke-width="2"{" stroke-dasharray=\"5 3\"" if g else ""}/>';return s.nk(m,k,2.6)
    def dogru(s,a,n,c_=TUR,w=2,d=''):
        "y=ax+n, pencereye kirpilir"
        lo,hi=s.x0,s.x1
        if a:
            r=sorted(((s.y0-n)/a,(s.y1-n)/a));lo,hi=max(lo,r[0]),min(hi,r[1])
        return s.seg((lo,a*lo+n),(hi,a*hi+n),c_,w,d)
    def egri(s,f,a,b,g=False,n=60):
        ps=[(a+(b-a)*i/n,f(a+(b-a)*i/n)) for i in range(n+1)]
        for p in ps:s.ic(p)
        s.o+=f'<polyline points="{" ".join("%.1f %.1f"%s.m(p) for p in ps)}" fill="none" stroke="{MAVI if g else TUR}" stroke-width="2.2" stroke-linejoin="round"{" stroke-dasharray=\"5 3\"" if g else ""}/>';return s
    def ok(s,p,q,c_='#6f665e',kisa=5):
        "A -> A' oku"
        a,b=s.m(p),s.m(q);L=dist(a,b);a,b=ara(a,b,kisa/L),ara(a,b,1-kisa/L);u=((b[0]-a[0])/dist(a,b),(b[1]-a[1])/dist(a,b))
        s.o+=ln(a,b,c_,1.2,'3 3')+f'<polygon points="{b[0]:.1f} {b[1]:.1f} {b[0]-7*u[0]-3.2*u[1]:.1f} {b[1]-7*u[1]+3.2*u[0]:.1f} {b[0]-7*u[0]+3.2*u[1]:.1f} {b[1]-7*u[1]-3.2*u[0]:.1f}" fill="{c_}"/>';return s
    def yay(s,m,p,al,c_=YES):
        "m etrafinda p'den al derece (saat yonunun tersi) donme oku"
        r=dist(p,m);a0=math.atan2(p[1]-m[1],p[0]-m[0]);ps=[(m[0]+r*math.cos(a0+math.radians(al)*i/40),m[1]+r*math.sin(a0+math.radians(al)*i/40)) for i in range(41)]
        for q in ps:s.ic(q)
        s.o+=f'<polyline points="{" ".join("%.1f %.1f"%s.m(q) for q in ps[2:-2])}" fill="none" stroke="{c_}" stroke-width="1.6"/>'
        a,b=s.m(ps[-6]),s.m(ps[-2]);u=((b[0]-a[0])/dist(a,b),(b[1]-a[1])/dist(a,b))
        s.o+=f'<polygon points="{b[0]+2*u[0]:.1f} {b[1]+2*u[1]:.1f} {b[0]-6*u[0]-3.5*u[1]:.1f} {b[1]-6*u[1]+3.5*u[0]:.1f} {b[0]-6*u[0]+3.5*u[1]:.1f} {b[1]-6*u[1]-3.5*u[0]:.1f}" fill="{c_}"/>';return s
    def svg(s,pl=4,pr=10,pt=8,pb=4):
        x=s.x0*s.u-pl;y=-s.y1*s.u-pt
        return svg(round(x,1),round(y,1),round((s.x1-s.x0)*s.u+pl+pr),round((s.y1-s.y0)*s.u+pt+pb),s.o)

def yz(s):return s.replace('class="y"','class="y" style="line-height:17px"')
def H1(t,s,y):return yz(hu(t,s,y))
def yan(*a):return f'<div style="display:flex;gap:8px;align-items:center">{"".join(a)}</div>'
def dizi(ogeler,n):
    s=''.join(f'<div class="dz"><b class="dt">{t}</b>{f}<div class="df">{m}</div></div>' for t,f,m in ogeler)
    return f'<div class="dizi" style="grid-template-columns:repeat({len(ogeler)},minmax(0,1fr))">{s}</div><div class="dn">{n}</div>'

sys.path.insert(0,os.path.join(D,'..','ayt-analitik-geometri-konu-ozeti'));sys.dont_write_bytecode=True
from e_ortak import H1,ht,kutu,bitir

# ---------- 1. Oteleme ----------
T=[(-4,1),(-1,1),(-4,3)];a,b=5,1;T2=[otele(p,a,b) for p in T]
assert all(es((q[0]-p[0],q[1]-p[1]),(a,b)) for p,q in zip(T,T2))
d=Dz(-5,5,-1,5,15).poly(T).poly(T2,True).ok(T[2],T2[2]).ok(T[1],T2[1])
d.nk(T[2]).nk(T2[2],MAVI).t(T[2],'A',-8,-6,TUR).t(T2[2],"A′",10,-7,MAVI).t((-1.5,4.4),'+a, +b',-6,-2,KOY,10.5)
f1=d.svg()
# ornek 1
f=lambda x:2*x+1;g=lambda x:2*x-7
for x in(-1,0,2,5):es((x+3,f(x)-2),(x+3,g(x+3)))
d=Dz(-2,7,-3,6,10,o=(7,8)).dogru(2,1).t((2.2,5.4),'d',9,0,TUR,11.5).ok((1,3),(4,3)).ok((4,3),(4,1)).t((2.5,3),'3',0,-8).t((4,2),'2',9,0)
o11=d.svg()
# ornek 2
m,m2=(1,-2),(-3,3);assert es(otele(m,-4,5),m2)
for al in(0,70,200):
    p=don((m[0]+3,m[1]),al,m);q=otele(p,-4,5);assert abs((q[0]+3)**2+(q[1]-3)**2-9)<1e-9
d=Dz(-7,5,-6,7,8).cem(m,3).ok(m,m2).t(m,'(1, −2)',0,11,TUR,9.5)
o12=d.svg()
def h1(ok_):
    d=Dz(-3,4,-2,3,9,False,o=(-7,-7) if ok_ else (7,8));d.y1=2.2;d.dogru(1,0).dogru(1,-2 if ok_ else 2,YES if ok_ else KIR,2,'5 3')
    d.ok((-.5,-.5),(1.5,-.5)) if ok_ else d.ok((.5,.5),(-1.5,.5))
    d.y1=3
    return d.svg(2,8,6,2)
B1=kutu(1,'Öteleme',ustu(f1,'Her nokta aynı yönde, aynı miktarda kayar',c('(x, y) → (x + a, y + b)',0),'Doğru ve çember denkleminde <b>x yerine x − a</b>,<br><b>y yerine y − b</b> yazılır.'),
 H1('Örnek 1: y = 2x + 1; 3 sağa, 2 aşağı',o11,'y = 2(x − 3) + 1 − 2<br>y = 2x − 7')
 +H1('Örnek 2: (x − 1)² + (y + 2)² = 9<br>4 sola, 5 yukarı',o12,'Merkez: (1, −2) → (−3, 3)<br>(x + 3)² + (y − 3)² = 9')
 +ht((h1(0),h1(1)),'2 sağa:<br>x + 2','2 sağa:<br>x <b>−</b> 2'))

# ---------- 2. Eksen, orijin, y=±x ----------
T=[(.8,2.8),(2,2.8),(.8,4.2)]   # A = (.8, 4.2) kosesi
def pan(fn,dogr,esit):
    T2=[fn(p) for p in T]
    for p,q in zip(T,T2):es(q,esit(p))
    d=Dz(-5,5,-4.6,5.2,12.5,False,o=(7,8) if dogr==1 else (-6,8))
    if dogr is not None:d.dogru(dogr,0,YES,1.6,'5 3')
    d.poly(T).poly(T2,True);A,A2=T[2],T2[2]
    d.ok(A,A2).nk(A).nk(A2,MAVI)
    d.t(A,'A',10,-4,TUR)
    d.t(A2,"A′",*((-3,11) if dogr==-1 else (-10 if A2[0]<0 else 9,0 if A2[1]<0 else -7)),MAVI)
    return d.svg(2,9,8,2)
s=[pan(lambda p:dsim(p,0,1,0),None,lambda p:(p[0],-p[1])),
   pan(lambda p:dsim(p,1,0,0),None,lambda p:(-p[0],p[1])),
   pan(lambda p:nsim(p,(0,0)),None,lambda p:(-p[0],-p[1])),
   pan(lambda p:dsim(p,1,-1,0),1,lambda p:(p[1],p[0])),
   pan(lambda p:dsim(p,1,1,0),-1,lambda p:(-p[1],-p[0]))]
top2=dizi([('x ekseni',s[0],c('(x, −y)',0)),('y ekseni',s[1],c('(−x, y)',0)),('Orijin',s[2],c('(−x, −y)',0)),('y = x doğrusu',s[3],c('(y, x)',0)),('y = −x doğrusu',s[4],c('(−y, −x)',0))],
 'Doğru ve çember denkleminde de <b>x ile y yerine aynı değişimi</b> yaz.')
A=(3,-5);A2=dsim(A,1,1,0);assert es(A2,(5,-3))
d=Dz(-6,6,-7.5,6,7.8).dogru(-1,0,YES,1.6,'5 3').nk(A).t(A,'A(3, −5)',1,12,TUR,9.5).t((3,3.5),'y = −x',0,0,YES,10)
o21=d.svg()
# 2x-3y+6=0 orijine gore
for x in(-3,0,3):
    p=(x,(2*x+6)/3);q=nsim(p,(0,0));assert abs(2*q[0]-3*q[1]-6)<1e-9
d=Dz(-5,5,-4,4,10.5).dogru(2/3,2).t((3,4),'d',9,5,TUR,11.5).nk((0,0),YES)
o22=d.svg()
def h2(ok_):
    A=(2,1.5);A2=(2,-1.5) if ok_ else (-2,1.5);assert es(dsim(A,0,1,0),(2,-1.5))
    d=Dz(-3,3,-2,2.5,11,False).nk(A).nk(A2,YES if ok_ else KIR).ok(A,A2).t(A,'A',8,-6,TUR)
    return d.svg(2,8,6,2)
B2=kutu(2,'Eksen, Orijin, y = ±x Simetrisi',top2,
 H1('Örnek 1: A′ = ?  (y = −x’e göre)',o21,'(x, y) → (−y, −x)<br>A′(5, −3)')
 +H1('Örnek 2: d: 2x − 3y + 6 = 0<br>orijine göre simetriği?',o22,'2(−x) − 3(−y) + 6 = 0<br>2x − 3y − 6 = 0')
 +ht((h2(0),h2(1)),'x eksenine göre:<br>(−x, y)','x eksenine göre:<br>(x, <b>−y</b>)'))

# ---------- 3. Noktaya ve x=a, y=b ----------
def pan3(mod):
    d=Dz(-1,7,-1,5,15.5,False);A=(1,3.2)
    if mod==0:
        P=(3.5,2);A2=nsim(A,P);assert es(ara(A,A2,.5),P)
        d.seg(A,A2,'#6f665e',1.2,'3 3').nk(P,YES).t(P,'P(a, b)',20,-11,YES,10.5)
    elif mod==1:
        A2=dsim(A,1,0,-3.5);assert es(A2,(7-1,3.2));d.seg((3.5,-.8),(3.5,4.7),YES,1.8,'5 3').t((3.5,.6),'x = a',21,0,YES,10.5).ok(A,A2)
    else:
        A=(2.5,4);A2=dsim(A,0,1,-2.2);assert es(A2,(2.5,.4));d.seg((-.8,2.2),(6.6,2.2),YES,1.8,'5 3').t((5.3,2.2),'y = b',0,-9,YES,10.5).ok(A,A2)
    d.nk(A).nk(A2,MAVI).t(A,'A',-7,-8,TUR).t(A2,"A′",10,(-3,-6,-7)[mod],MAVI)
    return d.svg(2,9,8,2)
top3=dizi([('P(a, b) noktasına göre',pan3(0),c('(2a − x, 2b − y)',0)),('x = a doğrusuna göre',pan3(1),c('(2a − x, y)',0)),('y = b doğrusuna göre',pan3(2),c('(x, 2b − y)',0))],
 'Nokta ya da doğru, <b>[AA′] parçasının tam ortasından</b> geçer.')
A,P=(5,1),(2,3);A2=nsim(A,P);assert es(A2,(-1,5))
d=Dz(-3,7,-1,6,11).nk(A).nk(P,YES).seg(P,A,'#6f665e',1.2,'3 3').t(A,'A(5, 1)',14,-11,TUR).t(P,'P(2, 3)',14,-9,YES)
o31=d.svg(4,18)
g=lambda x:11-3*x
for x in(2,3,4):
    q=dsim((x,3*x-1),1,0,-2);assert abs(q[1]-g(q[0]))<1e-9
d=Dz(-2,5,-3,7,9).dogru(3,-1).seg((2,-3),(2,7),YES,1.8,'5 3').t((2,6.3),'x = 2',24,0,YES,10.5).t((-.5,-2.5),'d',-10,0,TUR,11.5)
o32=d.svg(16,16)
def h3(ok_):
    A,P=(.8,.8),(2.8,2);A2=nsim(A,P) if ok_ else (P[0]-A[0],P[1]-A[1])
    d=Dz(-1,5.4,-.8,3.8,15,False).nk(A).nk(P,'#333').nk(A2,YES if ok_ else KIR).t(A,'A',-7,7,TUR).t(P,'P',0,-10)
    if ok_:d.seg(A,A2,'#6f665e',1.2,'3 3')
    return d.svg(2,8,6,2)
B3=kutu(3,'Noktaya ve x = a, y = b Doğrusuna Simetri',top3,
 H1('Örnek 1: A’nın P’ye göre<br>simetriği?',o31,'(2 · 2 − 5 , 2 · 3 − 1)<br>A′(−1, 5)')
 +H1('Örnek 2: d: y = 3x − 1<br>x = 2’ye göre simetriği?',o32,'y = 3(4 − x) − 1<br>y = 11 − 3x')
 +ht((h3(0),h3(1)),'(a − x,<br>b − y)','(<b>2a</b> − x,<br><b>2b</b> − y)'))

# ---------- 4. Egik dogru ----------
A=(1,3);A2=dsim(A,1,-2,0);H=ara(A,A2,.5);assert es(A2,(3,-1)) and es(H,(2,1))
assert abs((A2[1]-A[1])/(A2[0]-A[0])*.5+1)<1e-9
d=Dz(-2,6,-2,4,21,o=(6,8)).dogru(.5,0,YES,2).seg(A,A2,'#6f665e',1.4,'4 3')
d.o+=da(d.m(H),d.m(A),d.m((4,2)),8)
for p,q in((A,H),(H,A2)):
    M=d.m(ara(p,q,.5));d.o+=ln((M[0]-4.5,M[1]-2.25),(M[0]+4.5,M[1]+2.25),KOY,1.7)
d.nk(A).nk(A2,MAVI).nk(H,YES).t(A,'A',-9,-6,TUR).t(A2,"A′",11,3,MAVI).t(H,'H',-7,13,YES).t((5.4,2.7),'d',0,-9,YES,11.5)
f4=d.svg()
# ornek 1: y=2x
A=(6,2);A2=dsim(A,2,-1,0);assert es(A2,(-2,6)) and es(ara(A,A2,.5),(2,4))
d=Dz(-3,7,-1,7,10.5,o=(7,8)).dogru(2,0,YES,1.8).nk(A).t(A,'A(6, 2)',0,-11,TUR).t((3,6),'y = 2x',26,0,YES,10.5)
o41=d.svg()
A=(4,1);A2=dsim(A,1,1,-2);assert es(A2,(2-1,2-4)) and es(A2,(1,-2))
d=Dz(-2,6,-3,5,10.5).dogru(-1,2,YES,1.8).nk(A).t(A,'A(4, 1)',0,-11,TUR).t((4,3.6),'y = −x + 2',0,0,YES,10.5)
o42=d.svg(8,14)
def h4(ok_):
    A=(1,3);A2=dsim(A,1,-1,0) if ok_ else (1,-1)
    d=Dz(-1,4,-1.5,4.4,11,False,o=(-7,-7)).dogru(1,0,'#555',1.6).seg(A,A2,YES if ok_ else KIR,1.5,'4 3').nk(A).nk(A2,YES if ok_ else KIR).t(A,'A',9,-6,TUR)
    if ok_:d.o+=da(d.m((2,2)),d.m(A),d.m((3,3)),6)
    return d.svg(2,8,6,2)
B4=kutu(4,'Eğik Doğruya Göre Simetri',ustu(f4,'[AA′] doğruya dik, orta noktası doğru üstünde',c('m<sub>d</sub> · m<sub>AA′</sub> = −1',0)+'<br>H = (A + A′) / 2','Eğim <b>±1</b> ise pratik yol: doğru denkleminden<br>x ve y’yi çek, noktayı <b>yerine yaz</b>.'),
 H1('Örnek 1: A′ = ?',o41,'H(t, 2t): (t − 6) + 2(2t − 2) = 0<br>t = 2, H(2, 4), A′(−2, 6)')
 +H1('Örnek 2: A′ = ?',o42,'x′ = 2 − 1 = 1<br>y′ = 2 − 4 = −2 , A′(1, −2)')
 +ht((h4(0),h4(1)),'Görüntü<br>tam altında','Görüntü<br><b>dik</b> doğrultuda'))
assert (2-6)+2*(2*2-2)==0

# ---------- 5. Donme ----------
A=(3,1.5)
def pan5(al,esit):
    A2=don(A,al);es(A2,esit(*A))
    d=Dz(-4,4,-4,4,15,False,o=(6,9) if al==180 else (-6,8)).seg((0,0),A,TUR,1.8).seg((0,0),A2,MAVI,1.8,'5 3')
    k=.42;d.yay((0,0),(A[0]*k,A[1]*k),al)
    d.nk(A).nk(A2,MAVI).t(A,'A',7,-7,TUR).t(A2,"A′",-9 if A2[0]<0 else (14 if al==50 else 10),7 if A2[1]<0 else -7,MAVI)
    mid=don((A[0]*k,A[1]*k),al/2);L=math.hypot(*mid);d.t((mid[0]/L*(L+.9),mid[1]/L*(L+.9)),f'{al}°' if al!=50 else 'α',0,0,YES,10.5)
    return d.svg(2,9,8,2)
s=[pan5(90,lambda x,y:(-y,x)),pan5(180,lambda x,y:(-x,-y)),pan5(270,lambda x,y:(y,-x)),
   pan5(50,lambda x,y:(x*math.cos(math.radians(50))-y*math.sin(math.radians(50)),x*math.sin(math.radians(50))+y*math.cos(math.radians(50))))]
top5=dizi([('90°',s[0],c('(−y, x)',0)),('180°',s[1],c('(−x, −y)',0)),('270°',s[2],c('(y, −x)',0)),('α açısı',s[3],c('(x cos α − y sin α ,<br>x sin α + y cos α)',0))],
 '<b>Saat yönünün tersi pozitiftir.</b> Merkez P ise: P’yi çıkar, döndür, P’yi geri ekle.')
A,P=(4,2),(1,1);A2=don(A,90,P);assert es(A2,(0,4))
d=Dz(-2,6,-1,5,12).seg(P,A,TUR,1.8).nk(A).nk(P,YES).yay(P,ara(P,A,.5),90).t(A,'A(4, 2)',4,-11,TUR).t(P,'P(1, 1)',14,21,YES)
o51=d.svg(8,18)
A=(4,2);A2=don(A,60);assert es(A2,(2-S(3),2*S(3)+1))
d=Dz(-2,5,-1,6,11).seg((0,0),A,TUR,1.8).nk(A).yay((0,0),(A[0]*.5,A[1]*.5),60).t(A,'A(4, 2)',8,-11,TUR).t((1.3,2.9),'60°',0,0,YES,10.5)
o52=d.svg(8,26)
def h5(ok_):
    A,P=(3,1),(1.5,1);A2=don(A,90,P) if ok_ else don(A,90)
    d=Dz(-2,4,-.8,3.6,13,False).seg(P,A,TUR,1.8).nk(A).nk(P,'#333').t(P,'P',-8,5).t(A,'A',8,-6,TUR)
    if ok_:d.seg(P,A2,YES,1.8,'4 3')
    d.nk(A2,YES if ok_ else KIR)
    return d.svg(2,8,6,2)
B5=kutu(5,'Dönme',top5,
 H1('Örnek 1: P etrafında 90°<br>A′ = ?',o51,'A − P = (3, 1) → (−1, 3)<br>(−1, 3) + P: A′(0, 4)')
 +H1('Örnek 2: O etrafında 60°<br>A′ = ?',o52,'x′ = 4 · 1/2 − 2 · √3/2 = 2 − √3<br>y′ = 4 · √3/2 + 2 · 1/2 = 2√3 + 1')
 +ht((h5(0),h5(1)),'Merkez P iken<br>(−y, x)','Önce P’ye<br>göre <b>taşı</b>'))

# ---------- 6. Grafik ----------
def fp(x):
    "kirik cizgi grafik: (0,0)-(1,2)-(3,1)"
    return 2*x if x<=1 else 2-(x-1)/2
def pan6(mod):
    d=Dz(-4,5,-3,4,14,False)
    d.egri(fp,0,3,n=60)
    if mod==0:
        a,b=1.5,1.2;g=lambda x:fp(x-a)+b;d.egri(g,a,3+a,True,60).ok((1,2),(1+a,2+b));assert es((2.5,g(2.5)),(1+a,2+b))
    elif mod==1:
        g=lambda x:-fp(x);d.egri(g,0,3,True).ok((1,2),(1,-2))
    else:
        g=lambda x:fp(-x);d.egri(g,-3,0,True).ok((1,2),(-1,2));assert g(-1)==2
    d.t((3,1),'f',9,0,TUR,12)
    return d.svg(2,9,8,2)
top6=dizi([('y = f(x − a) + b',pan6(0),c('a sağa, b yukarı',0)),('y = −f(x)',pan6(1),c('x eksenine göre simetri',0)),('y = f(−x)',pan6(2),c('y eksenine göre simetri',0))],
 'a &lt; 0 ise <b>sola</b>, b &lt; 0 ise <b>aşağı</b> ötelenir.')
f=lambda x:(x-2)**2/2+2 ;assert f(4)==4
d=Dz(-1,8,-1,7,10).egri(f,.0,5).nk((4,4)).t((4,4),'(4, 4)',20,5,TUR).t((5,6.5),'f',9,0,TUR,12)
o61=d.svg(8,14)
g=lambda x:f(x-3)+1;assert g(7)==5
f2=lambda x:x*x-4*x;g2=lambda x:-x*x+4*x
for x in(-1,0,1,3,4):assert g2(x)==-f2(x)
d=Dz(-2,6,-5,5,8.5).egri(f2,-1,5).t((5,5),'f',9,4,TUR,12)
o62=d.svg(8,14)
def h6(ok_):
    d=Dz(-3,3,-2.5,2.5,11,False);f=lambda x:x*x/2+.0
    fx=lambda x:(x-.3)*.8
    d.egri(fp,0,2.6)
    d.egri((lambda x:fp(-x)) if ok_ else (lambda x:-fp(x)),-2.6 if ok_ else 0,0 if ok_ else 2.6,True)
    return d.svg(2,8,6,2).replace(f'stroke="{MAVI}" stroke-width="2.2"',f'stroke="{YES if ok_ else KIR}" stroke-width="2.2"')
B6=kutu(6,'Grafik Dönüşümleri',top6,
 H1('Örnek 1: g(x) = f(x − 3) + 1<br>(4, 4) nereye gider?',o61,'(4 + 3, 4 + 1)<br>(7, 5)')
 +H1('Örnek 2: f(x) = x² − 4x<br>x eksenine göre simetriği?',o62,'g(x) = −f(x)<br>g(x) = −x² + 4x')
 +ht((h6(0),h6(1)),'f(−x): x eksenine<br>göre simetri','f(−x): <b>y eksenine</b><br>göre simetri'))

# ---------- 7. Bileske ve en kisa yol ----------
A=(1,3);p1=otele(A,3,0);p2=dsim(p1,1,0,0);q1=dsim(A,1,0,0);q2=otele(q1,3,0)
assert es(p2,(-4,3)) and es(q2,(2,3))
def bp(ilk):
    d=Dz(-5.4,5,-.6,4.4,19,False)
    m,son=(p1,p2) if ilk else (q1,q2)
    A=(1,3)
    P,M,Sn=d.m(A),d.m(m),d.m(son)
    for p,q,dy,no,nx in((P,M,-15,'1',(P[0]+M[0])/2 if ilk else -10),(M,Sn,15,'2',-38 if ilk else 19)):
        a,b=(p[0],p[1]+dy),(q[0],q[1]+dy);yon=1 if b[0]>a[0] else -1
        for n_ in(p,q):d.o+=ln((n_[0],n_[1]+dy*.3),(n_[0],n_[1]+dy),'#8a8178',1,'2 2')
        d.o+=ln(a,(b[0]-6*yon,b[1]),GR,1.6)+f'<polygon points="{b[0]:.1f} {b[1]:.1f} {b[0]-9*yon:.1f} {b[1]-4:.1f} {b[0]-9*yon:.1f} {b[1]+4:.1f}" fill="{GR}"/>'
        d.o+=tx(nx,a[1]+(-9 if dy<0 else 10),no,KOY,11.5)
    d.nk(A).nk(m,'#999',3.4).nk(son,MAVI).t(A,'A',-10 if ilk else -9,0,TUR).t(son,"A′",-12 if ilk else 12,0,MAVI)
    cap='önce 3 sağa, sonra y eksenine' if ilk else 'önce y eksenine, sonra 3 sağa'
    return f'<div style="text-align:center;font-size:10.5px">{cap}{d.svg(2,9,6,2)}</div>'
def yol(u,A,B,adlar=True):
    A2=dsim(A,0,1,0);t=-A2[1]/(B[1]-A2[1]);P=ara(A2,B,t);assert abs(P[1])<1e-9
    for k in(-1,-.3,.3,1):
        Q=(P[0]+k,0);assert dist(A,Q)+dist(Q,B)>dist(A2,B)
    assert abs(dist(A,P)+dist(P,B)-dist(A2,B))<1e-9
    return A2,P
A,B=(1,2),(6,3);A2,P=yol(1,A,B)
d=Dz(-1,7,-3,4,15).seg(A,P,TUR,2).seg(P,B,TUR,2).seg(A2,P,MAVI,1.8,'5 3').seg(A,A2,'#6f665e',1,'3 3').nk(A).nk(B).nk(A2,MAVI).nk(P,YES)
d.t(A,'A',0,-11,TUR).t(B,'B',8,-7,TUR).t(A2,"A′",11,5,MAVI).t(P,'P',5,10,YES)
yf=d.svg()
top7=f'<div style="display:flex;justify-content:space-around;align-items:center;padding:8px 6px 0"><div><b class="dt">Sıra sonucu değiştirir</b>{bp(1)}{bp(0)}</div><div style="text-align:center"><b class="dt">En kısa yol (P, x ekseninde)</b>{yf}<div class="df">{c("en az |PA| + |PB| = |A′B|",0)}</div><div style="font-size:11px">(A ve B doğrunun aynı tarafındaysa)</div></div></div><div class="dn">Bileşke dönüşümde adımları <b>verilen sırayla</b> uygula; en kısa yolda bir noktanın <b>simetriğini al</b>.</div>'
A=(2,1);m=don(A,90);son=dsim(m,1,-1,0);assert es(m,(-1,2)) and es(son,(2,-1))
d=Dz(-3,4,-2,3,14,o=(7,8)).dogru(1,0,YES,1.6,'5 3').nk(A).t(A,'A(2, 1)',22,-11,TUR).t((-1.5,1),'y = x',0,0,YES,10.5)
o71=d.svg(4,18)
A,B=(0,2),(6,6);A2,P=yol(1,A,B);assert abs(dist(A2,B)-10)<1e-9 and es(P,(1.5,0))
d=Dz(-1,7,-1,7,10).nk(A).nk(B).t(A,'A(0, 2)',24,-5,TUR).t(B,'B(6, 6)',-5,-11,TUR)
o72=d.svg(8,18)
def h7(ok_):
    A,B=(1.3,1.6),(4.4,2.4);A2,P=yol(1,A,B)
    d=Dz(-.6,5,-2.4,3.6,12,False).nk(A).nk(B).t(A,'A',-3,-10,TUR).t(B,'B',8,-6,TUR)
    if ok_:d.nk(A2,YES).seg(A2,B,YES,2,'4 3').t(A2,"A′",13,3,YES)
    else:d.seg(A,B,KIR,2.4)
    return d.svg(2,8,6,2)
B7=kutu(7,'Bileşke Dönüşüm ve En Kısa Yol',top7,
 H1('Örnek 1: O etrafında 90°,<br>sonra y = x’e göre simetri',o71,'(2, 1) → (−1, 2)<br>→ (2, −1)')
 +H1('Örnek 2: P, x ekseninde<br>en az |PA| + |PB| = ?',o72,'A′(0, −2)<br>|A′B| = √(6² + 8²) = 10')
 +ht((h7(0),h7(1)),'En az yol<br>= |AB|','En az yol<br>= <b>|A′B|</b>'))

# ---------- yeni duzen: kural, neden, sen dene, sik hata ----------
# cevap denetimi
assert es(otele((2,-3),4,5),(6,2)) and 3*(0-2)+2+4==0
assert es(dsim((-3,7),0,1,0),(-3,-7)) and es(dsim((2,5),1,-1,0),(5,2)) and es(dsim((2,-3),1,0,0),(-2,-3))
for x in(0,2,5): q=dsim((x,2*x-4),1,-1,0); assert abs(q[1]-(q[0]/2+2))<1e-9
assert es(nsim((1,2),(4,0)),(7,-2)) and es(dsim((5,3),1,0,-2),(-1,3))
for x in(0,1,3): q=nsim((x,2*x+1),(1,2)); assert abs(q[1]-(2*q[0]-1))<1e-9
assert es(dsim((3,0),1,-1,0),(0,3)) and es(dsim((2,1),1,1,0),(-1,-2)) and es(dsim((0,5),2,-1,0),(4,3))
assert es(don((3,4),180),(-3,-4)) and es(don((5,2),90),(-2,5)) and es(don((5,1),270,(2,1)),(2,-2))
assert es(dsim(otele((1,2),0,0),0,1,0),(1,-2)) and es(dsim(don((4,1),180),1,0,0),(4,-1)) and abs(dist((1,-3),(5,5))-4*S(5))<1e-9

E=[
('<b>Öteleme</b>, şekli döndürmeden ve ters çevirmeden kaydırmaktır.',
 'Yeni eğrideki (x, y) noktası eskiden (x − a, y − b) idi; eski denklemi o nokta sağladığı için x − a ve y − b yazarsın.',
 [('A(2, −3) noktası 4 birim sağa, 5 birim yukarı ötelenirse hangi nokta olur?','(6, 2)'),('y = x² parabolü 2 birim sola, 1 birim aşağı ötelenirse denklemi ne olur?','y = (x + 2)² − 1'),
  ('y = 3x + k doğrusu 2 birim sağa, 4 birim yukarı ötelenince orijinden geçiyor. k kaçtır?','2')],
 [('y = 2x doğrusu 3 birim sağa ötelenirse?','Sağa a birim ötelemede x yerine x − a yazılır.','y = 2(x+3)','y = 2(x−3)')]),
('Eksene, orijine ya da y = ±x doğrusuna göre simetride koordinatlar <b>yer veya işaret</b> değiştirir.',
 'Simetri ekseni, nokta ile görüntüsünü birleştiren parçanın orta dikmesidir; bu yüzden uzaklık korunur, yalnız yön ters döner.',
 [('(−3, 7) noktasının x eksenine göre simetriği nedir?','(−3, −7)'),('(2, 5) noktasının y = x doğrusuna göre simetriği nedir?','(5, 2)'),
  ('y = 2x − 4 doğrusunun y = x doğrusuna göre simetriğinin denklemi nedir?','y = x/2 + 2')],
 [('x eksenine göre simetri hangisidir?','x eksenine göre yansımada apsis aynı kalır.','(−x, y)','(x, −y)'),
  ('A(4, 1)’in y = −x’e göre simetriği?','y = −x için hem yer hem işaret değişir.','(1, 4)','(−1, −4)')]),
('Noktaya göre simetride merkez, x = a ve y = b simetrisinde ise doğru <b>tam ortada</b> kalır.',
 'Orta nokta bağıntısı: (x + x′) / 2 = a olduğundan x′ = 2a − x çıkar.',
 [('A(1, 2) noktasının P(4, 0) noktasına göre simetriği nedir?','(7, −2)'),('(5, 3) noktasının x = 2 doğrusuna göre simetriği nedir?','(−1, 3)'),
  ('y = 2x + 1 doğrusunun P(1, 2) noktasına göre simetriğinin denklemi nedir?','y = 2x − 1')],
 [('P(a, b)’ye göre simetri hangisidir?','P, [AA′]’nün orta noktasıdır.','(a−x, b−y)','(2a−x, 2b−y)')]),
('Eğik bir doğruya göre simetride [AA′] doğruya <b>diktir</b> ve orta noktası doğrunun üstündedir.',
 'Doğru ayna gibidir: görüntü aynaya en kısa yoldan, yani dik doğrultuda, aynı uzaklıkta oluşur.',
 [('A(3, 0) noktasının y = x doğrusuna göre simetriği nedir?','(0, 3)'),('A(2, 1) noktasının y = −x doğrusuna göre simetriği nedir?','(−1, −2)'),
  ('A(0, 5) noktasının 2x − y = 0 doğrusuna göre simetriği nedir?','(4, 3)')],
 [('A’nın görüntüsü doğruya göre nerede oluşur?','Eğik doğruda görüntü tam altta değil, dik doğrultudadır.','tam altında','dik yönde'),
  ('A(0, 5)’in x − 2y = 0’a göre simetriği?','(2, 1) yalnız dikme ayağıdır; aynı yolu bir daha git.','(2, 1)','(4, −3)')]),
('<b>Dönmede</b> her noktanın merkeze uzaklığı aynı kalır; yalnız açısı α kadar artar.',
 'Döndürme, eksenleri de birlikte döndürmek gibidir: (x, 0) → x(cos α, sin α), (0, y) → y(−sin α, cos α); ikisini toplarsın.',
 [('(3, 4) noktası orijin etrafında 180° döndürülürse ne olur?','(−3, −4)'),('(5, 2) noktası orijin etrafında 90° döndürülürse ne olur?','(−2, 5)'),
  ('A(5, 1) noktası P(2, 1) etrafında 270° döndürülürse ne olur?','(2, −2)')],
 [('Merkez P iken doğrudan (−y, x) yazılır mı?','(−y, x) yalnız merkez orijinken geçerlidir.','yazılır','önce taşı'),
  ('A(3, 1), O etrafında 90° döndürülürse?','Artı yön saat yönünün tersidir.','(1, −3)','(−1, 3)')]),
('Grafiği dönüştürmek, üstündeki <b>her noktayı</b> aynı kurala göre taşımaktır.',
 'f(x − a) yazınca eski değer, x a kadar büyüyünce elde edilir; bu yüzden grafik sağa kayar.',
 [('f(x) = x² grafiği 3 birim sağa, 2 birim yukarı ötelenirse kural ne olur?','(x − 3)² + 2'),('f grafiği (2, 5)’ten geçiyorsa y = f(−x) hangi noktadan geçer?','(−2, 5)'),
  ('f’nin tepe noktası (1, 4) ise g(x) = −f(x − 2) + 1 fonksiyonunun tepe noktası nedir?','(3, −3)')],
 [('y = f(−x) neye göre simetridir?','Değişen x’in işaretidir; nokta y ekseninin öbür yanına geçer.','x ekseni','y ekseni')]),
('<b>Bileşke dönüşümde</b> adımlar sırayla uygulanır. <b>En kısa yol</b> için noktalardan birini yansıtırsın.',
 'P eksen üzerindeyken |PA| = |PA′| olur; A′, P ve B doğrusal olunca toplam en küçüktür.',
 [('(1, 2) noktası x eksenine göre yansıtılıp 3 birim sağa ötelenirse ne olur?','(4, −2)'),('(4, 1) noktası O etrafında 180° döndürülüp y eksenine göre yansıtılırsa ne olur?','(4, −1)'),
  ('A(1, 3), B(5, 5) ve P x ekseni üzerinde ise |PA| + |PB| en az kaçtır?','4√5')],
 [('A ve B doğrunun aynı tarafında; en az |PA|+|PB|?','|AB| yolu doğruya uğramaz; A’yı yansıt.','|AB|','|A′B|')]),
]
# ---------- sen dene sekilleri ----------
SK={}
d=Dz(-1,8,-4,4,9).nk((2,-3)).nk((6,2),MAVI).seg((2,-3),(6,-3),YES,1.4,'4 3').seg((6,-3),(6,2),YES,1.4,'4 3').t((2,-3),'A(2, −3)',-22,0,TUR,10).t((4,-3),'4',0,-7,YES,10).t((6,-.5),'5',8,0,YES,10).t((6,2),'A′',11,-4,MAVI);SK[1,1]=d.svg(8,14)
d=Dz(-2,6,-5,5,9).dogru(1,0,YES,1.6,'5 3').dogru(2,-4).t((4.4,4.4),'y = x',17,6,YES,10).t((0,-4),'y = 2x − 4',30,3,TUR,10);SK[2,3]=d.svg(8,22)
d=Dz(-1,8,-4,4,9).nk((1,2)).nk((4,0),YES).t((1,2),'A(1, 2)',2,-9,TUR,10).t((4,0),'P(4, 0)',8,-9,YES,10);SK[3,1]=d.svg(8,14)
d=Dz(-2,6,-1,6,11,o=(7,9)).dogru(2,0,YES,1.8).nk((0,5)).t((0,5),'A(0, 5)',-25,0,TUR,10).t((2.6,5.2),'2x − y = 0',30,6,YES,10);SK[4,3]=d.svg(30,44)
d=Dz(-1,7,-3,3,12).seg((2,1),(5,1),TUR,1.8).nk((5,1)).nk((2,1),YES).yay((2,1),(3.4,1),270).t((5,1),'A(5, 1)',2,-10,TUR,10).t((2,1),'P(2, 1)',20,12,YES,10).t((1.2,-.8),'270°',-14,4,YES,10);SK[5,3]=d.svg(8,14)
d=Dz(-2,4,-1,5,11).egri(lambda x:4-(x-1)**2,-1,3).nk((1,4)).t((1,4),'(1, 4)',21,-2,TUR,10).t((3,0),'f',9,-6,TUR,11);SK[6,3]=d.svg(8,14)
d=Dz(-1,7,-1,6,11).nk((1,3)).nk((5,5)).seg((1,3),(2.4,0),TUR,1.8,'5 3').seg((2.4,0),(5,5),TUR,1.8,'5 3').nk((2.4,0),YES).t((1,3),'A(1, 3)',4,-10,TUR,10).t((5,5),'B(5, 5)',-6,-10,TUR,10).t((2.4,0),'P',7,9,YES,10);SK[7,3]=d.svg(8,14)
bitir(D,'ayt-donusum-geometrisi-konu-ozeti','Dönüşüm Geometrisi',
 ['Öteleme','Simetri','Dönme','Grafik dönüşümleri','Bileşke ve en kısa yol'],[B1,B2,B3,B4,B5,B6,B7],E,sekiller=SK)
