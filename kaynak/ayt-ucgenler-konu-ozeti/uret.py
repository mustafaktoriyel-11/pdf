"""AYT Üçgenler konu özeti üreticisi. Kullanım: python3 uret.py  ->  konu-ozeti.html
Bütün şekiller gerçek uzunluk/açılardan ölçekli çizilir; hiçbir yazının çizgiye/yazıya değmediği denetlenir."""
import os,sys,math
D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(D,'..','geo-akis'))
from sekil import *
S=math.sqrt;dist=math.dist
TUR,MAV,YES_,GRI=CC,CA,CB,'#6f665e'
DOLU,DOLG,DOLY='#fdeede','#e3e9ff','#dff3e8'
rad=math.radians
def yakin(a,b):
    assert abs(a-b)<1e-7,(a,b)
    return True

# ---------- geometri ----------
def ucgen(a,b,c_):
    "A, B, C (y yukarı); B=(0,0), C=(a,0)"
    x=(a*a+c_*c_-b*b)/(2*a);A=(x,S(c_*c_-x*x))
    B,C=(0,0),(a,0);yakin(dist(A,B),c_);yakin(dist(A,C),b)
    return A,B,C
def aci(v,p,q):
    a=(p[0]-v[0],p[1]-v[1]);b=(q[0]-v[0],q[1]-v[1])
    return math.degrees(math.acos((a[0]*b[0]+a[1]*b[1])/math.hypot(*a)/math.hypot(*b)))
def kes(a,b,c_,d):
    x1,y1=a;x2,y2=b;x3,y3=c_;x4,y4=d
    t=((x1-x3)*(y3-y4)-(y1-y3)*(x3-x4))/((x1-x2)*(y3-y4)-(y1-y2)*(x3-x4))
    return (x1+t*(x2-x1),y1+t*(y2-y1))
def ayak(p,a,b):
    dx,dy=b[0]-a[0],b[1]-a[1];t=((p[0]-a[0])*dx+(p[1]-a[1])*dy)/(dx*dx+dy*dy);return (a[0]+t*dx,a[1]+t*dy)
def alan(*p):return abs(sum(p[i-1][0]*p[i][1]-p[i][0]*p[i-1][1] for i in range(len(p))))/2
def icm(A,B,C):
    a,b,c_=dist(B,C),dist(A,C),dist(A,B);u=(a+b+c_)/2
    return tuple((a*A[i]+b*B[i]+c_*C[i])/(2*u) for i in(0,1)),alan(A,B,C)/u
def dism(A,B,C):
    ax,ay=A;bx,by=B;cx,cy=C;d=2*(ax*(by-cy)+bx*(cy-ay)+cx*(ay-by))
    f=lambda p:p[0]**2+p[1]**2
    O=((f(A)*(by-cy)+f(B)*(cy-ay)+f(C)*(ay-by))/d,(f(A)*(cx-bx)+f(B)*(ax-cx)+f(C)*(bx-ax))/d)
    yakin(dist(O,B),dist(O,A));yakin(dist(O,C),dist(O,A));return O,dist(O,A)

# ---------- cizim ----------
class G:
    no=0
    def __init__(s,pts,w,h,cem=()):
        ps=list(pts)
        for m,r in cem:ps+=[(m[0]-r,m[1]-r),(m[0]+r,m[1]+r)]
        xs=[p[0] for p in ps];ys=[p[1] for p in ps]
        s.u=min(w/(max(xs)-min(xs)),h/(max(ys)-min(ys)));s.o='';s.cz=[];s.yz=[];s.kut=[]
        G.no+=1;s.no=G.no
    def m(s,p):return (p[0]*s.u,-p[1]*s.u)
    def _k(s,*ps):s.kut+=ps
    def ln(s,p,q,c_=Y,w=2,d=''):
        a,b=s.m(p),s.m(q);s.o+=ln(a,b,c_,w,d);s.cz.append((a,b));s._k(a,b);return s
    def dol(s,ps,f):
        q=[s.m(p) for p in ps];s.o+=f'<polygon points="{" ".join("%.1f %.1f"%p for p in q)}" fill="{f}"/>';return s
    def poly(s,ps,f=DOLU,c_=Y,w=2):
        s.dol(ps,f)
        for i in range(len(ps)):s.ln(ps[i-1],ps[i],c_,w)
        return s
    def cem(s,m,r,c_=YES_,w=1.6):
        q=s.m(m);R=r*s.u;s.o+=f'<circle cx="{q[0]:.1f}" cy="{q[1]:.1f}" r="{R:.1f}" fill="none" stroke="{c_}" stroke-width="{w}"/>'
        ps=[(q[0]+R*math.cos(i*math.pi/60),q[1]+R*math.sin(i*math.pi/60)) for i in range(121)]
        s.cz+=list(zip(ps,ps[1:]));s._k((q[0]-R,q[1]-R),(q[0]+R,q[1]+R));return s
    def nk(s,p,c_=Y,r=3):
        q=s.m(p);s.o+=f'<circle cx="{q[0]:.1f}" cy="{q[1]:.1f}" r="{r}" fill="{c_}"/>';return s
    def t(s,q,m,c_=KOY,z=11,f='Sans'):
        "q piksel"
        w=len(m)*z*(.6 if f=='Serif' else .63)+1;h=z*.8;r=(q[0]-w/2,q[1]-h/2,q[0]+w/2,q[1]+h/2)
        s.yz.append((r,m));s._k((r[0],r[1]-1),(r[2],r[3]+1));s.o+=tx(q[0],q[1],m,c_,z,f);return s
    def ad(s,p,m,dx,dy,c_=KOY):
        q=s.m(p);return s.t((q[0]+dx,q[1]+dy),m,c_,12,'Serif')
    def oto(s,p,m,c_=KOY,z=12,f='Serif'):
        "noktaya en yakin bos yere etiket"
        q=s.m(p)
        for d in(11,13,15,17,20):
            for k in range(16):
                a=-math.pi/4+k*math.pi/8;w=len(m)*z*.6+1;h=z*.8;x,y=q[0]+d*math.cos(a),q[1]+d*math.sin(a)
                bos=all(not(x-w/2-1<t[0]<x+w/2+1 and y-h/2-1.5<t[1]<y+h/2+1.5) for u,v in s.cz for t in(ara(u,v,j/150) for j in range(151)))
                if bos and all(x+w/2<r[0] or r[2]<x-w/2 or y+h/2<r[1] or r[3]<y-h/2 for r,_ in s.yz):return s.t((x,y),m,c_,z,f)
        raise SystemExit('yer yok '+m)
    def cad(s,p,m,d=12):
        "cember uzerindeki kose: merkezden disa"
        L=math.hypot(*p);q=s.m(p);return s.t((q[0]+p[0]/L*d,q[1]-p[1]/L*d),m,KOY,12,'Serif')
    def kn(s,p,q,m,d=10,c_=KOY,z=11,t=.5):
        "kenar etiketi: p->q yonunun ekran solunda d piksel (negatif: sag)"
        a,b=s.m(p),s.m(q);L=dist(a,b);n=((b[1]-a[1])/L,-(b[0]-a[0])/L);M=ara(a,b,t)
        w=len(m)*z*.63+1;e=(abs(n[0])*w/2+abs(n[1])*z*.4)*.75
        k=(abs(d)+e)*(1 if d>0 else -1);return s.t((M[0]+n[0]*k,M[1]+n[1]*k),m,c_,z)
    def yay(s,v,p,q,n=1,r=16,c_=TUR,et='',er=None,z=10.5,fill=True):
        V,P,Q=s.m(v),s.m(p),s.m(q);a=math.atan2(P[1]-V[1],P[0]-V[0]);b=math.atan2(Q[1]-V[1],Q[0]-V[0])
        d=(b-a+math.pi)%(2*math.pi)-math.pi;sw=1 if d>0 else 0
        for i in range(n):
            k=r+3.4*i;A=(V[0]+k*math.cos(a),V[1]+k*math.sin(a));B=(V[0]+k*math.cos(b),V[1]+k*math.sin(b))
            if i==0 and fill:s.o+=f'<path d="M{V[0]:.1f} {V[1]:.1f} L{A[0]:.1f} {A[1]:.1f} A{k} {k} 0 0 {sw} {B[0]:.1f} {B[1]:.1f} Z" fill="{c_}" fill-opacity=".16"/>'
            s.o+=f'<path d="M{A[0]:.1f} {A[1]:.1f} A{k} {k} 0 0 {sw} {B[0]:.1f} {B[1]:.1f}" fill="none" stroke="{c_}" stroke-width="1.4"/>'
            ps=[(V[0]+k*math.cos(a+d*j/16),V[1]+k*math.sin(a+d*j/16)) for j in range(17)];s.cz+=list(zip(ps,ps[1:]))
        if et:
            k=er or r+3.4*n+11;m=a+d/2;s.t((V[0]+k*math.cos(m),V[1]+k*math.sin(m)),et,c_,z)
        return s
    def dik(s,p,a,b,r=8):
        P,A,B=s.m(p),s.m(a),s.m(b);s.o+=da(P,A,B,r)
        u=lambda q:((q[0]-P[0])/dist(P,q)*r,(q[1]-P[1])/dist(P,q)*r);x,y=u(A),u(B)
        c_=(P[0]+x[0]+y[0],P[1]+x[1]+y[1]);s.cz+=[((P[0]+x[0],P[1]+x[1]),c_),(c_,(P[0]+y[0],P[1]+y[1]))];return s
    def cent(s,p,q,n=1,t=.5):
        a,b=s.m(p),s.m(q);L=dist(a,b);u=((b[0]-a[0])/L,(b[1]-a[1])/L)
        for i in range(n):
            M=ara(a,b,t);M=(M[0]+u[0]*(i-(n-1)/2)*4,M[1]+u[1]*(i-(n-1)/2)*4)
            s.o+=ln((M[0]-u[1]*5,M[1]+u[0]*5),(M[0]+u[1]*5,M[1]-u[0]*5),KOY,1.6)
        return s
    def denetle(s):
        for i,(r,m) in enumerate(s.yz):
            for r2,m2 in s.yz[i+1:]:
                if r[0]<r2[2] and r2[0]<r[2] and r[1]<r2[3] and r2[1]<r[3]:s.hata.append((s.no,m,'yazi',m2))
            for a,b in s.cz:
                n=int(dist(a,b)/1.2)+2
                if any(r[0]-1<p[0]<r[2]+1 and r[1]-1<p[1]<r[3]+1 for p in(ara(a,b,j/n) for j in range(n+1))):
                    s.hata.append((s.no,m,'cizgi',tuple(round(v) for v in a+b)));break
    hata=[]
    def svg(s,p=4):
        s.denetle();x0=min(q[0] for q in s.kut)-p;y0=min(q[1] for q in s.kut)-p
        w=max(q[0] for q in s.kut)+p-x0;h=max(q[1] for q in s.kut)+p-y0
        return svg(round(x0,1),round(y0,1),round(w),round(h),s.o)

def koseler(g,A,B,C,ad='ABC'):
    g.ad(A,ad[0],0,-11).ad(B,ad[1],-10,7).ad(C,ad[2],10,7);return g
def H(t,s,y):return hu(t,s,f'<span style="line-height:17px">{y}</span>')
def hata(f,a,b):return ht((f(0),f(1)),a,b)
TW,TH,EW,EH=270,172,188,112

TH,EH=124,82
# ---------- 1. Kosinus ile ic uzunluk ----------
def ic(AD,BD,DC,th):
    "D=(0,0), B solda, C sagda, m(ADB)=th"
    D_=(0,0);B=(-BD,0);C=(DC,0);A=(-AD*math.cos(rad(th)),AD*math.sin(rad(th)));yakin(aci(D_,A,B),th)
    return A,B,C,D_
A,B,C,P=ic(7,4,6,65)
g=G([A,B,C],TW-20,TH-24).poly([A,B,C]).ln(A,P,MAV,2.2)
koseler(g,A,B,C).ad(P,'D',0,11)
g.yay(P,A,B,1,17,TUR,'θ').yay(P,C,A,2,13,YES_,'180° − θ',33)
g.kn(B,P,'m',-8).kn(P,C,'n',-8).kn(P,A,'x',7,MAV,t=.66)
f1=g.svg()
A,B,C,P=ic(8,3,7,60);yakin(dist(A,B),7);yakin(dist(A,C),13)
g=G([A,B,C],EW,EH).poly([A,B,C]).ln(A,P,MAV,2.2);koseler(g,A,B,C).ad(P,'D',0,11)
g.yay(P,A,B,1,13,TUR,'60°',25,10).kn(B,P,'3',-8).kn(P,C,'7',-8).oto(ara(P,A,.65),'8',MAV,11,'Sans')
o11=g.svg()
x=6;yakin((x*x+9-49)/(6*x)+(x*x+36-64)/(12*x),0)
A,B,C=ucgen(9,8,7);P=(3,0);yakin(dist(A,P),6)
g=G([A,B,C],EW-20,EH).poly([A,B,C]).ln(A,P,MAV,2.2);koseler(g,A,B,C).ad(P,'D',0,11)
g.kn(B,P,'3',-8).kn(P,C,'6',-8).kn(B,A,'7',7).kn(A,C,'8',7).kn(P,A,'x',5,MAV,t=.45)
o12=g.svg()
def h1(ok):
    A,B,C,P=ic(6,4,5,70)
    g=G([A,B,C],66,34).poly([A,B,C]).ln(A,P,MAV,1.8)
    g.yay(P,A,B,1,9,TUR,fill=True).yay(P,C,A,2 if ok else 1,8,YES_ if ok else KIR)
    return g.svg(2)
B1=kutu(1,'Kosinüs Teoremiyle İç Uzunluk',ustu(f1,'D’deki iki açı bütünler',
 'c² = x² + m² − 2xm·cos θ<br>b² = x² + n² <b style="color:'+TUR+'">+</b> 2xn·cos θ','<b>Ortak kenar x</b>, iki küçük üçgeni birbirine bağlar.'),
 H('Örnek 1: |AB| = ? , |AC| = ?',o11,'64 + 9 − 24 = 49 → |AB| = 7<br>64 + 49 + 56 = 169 → |AC| = 13')
 +H('Örnek 2: |AD| = x = ?',o12,fr('x² − 40','6x')+' + '+fr('x² − 28','12x')+' = 0<br>x = 6')
 +hata(h1,'iki yanda<br>cos θ','bir yanda<br><b>−cos θ</b>'))

# ---------- 2. Sinus teoremi ----------
def nokta(R,der):return (R*math.cos(rad(der)),R*math.sin(rad(der)))
O=(0,0)
A,B,C=nokta(1,115),nokta(1,210),nokta(1,330)
g=G([],106,106,[(O,1)]);g.u=53
g.poly([A,B,C]).cem(O,1).nk(O).ln(O,C,GRI,1.3,'4 3')
g.ad(A,'A',-5,-12).ad(B,'B',-10,7).ad(C,'C',11,7).ad(O,'O',-8,-7).oto(ara(O,C,.55),'R',GRI,11,'Sans')
g.yay(A,B,C,1,15).kn(B,C,'a',-8).kn(B,A,'c',7).kn(A,C,'b',7)
f2=g.svg()
# ornek 1: a=7√3, A=120 -> R=7
R=7;A,B,C=nokta(R,80),nokta(R,150),nokta(R,30);yakin(aci(A,B,C),120);yakin(dist(B,C),7*S(3));yakin(7*S(3)/math.sin(rad(120)),2*R)
g=G([],98,98,[(O,R)]);g.poly([A,B,C]).cem(O,R).nk(O)
g.cad(A,'A').cad(B,'B').cad(C,'C').ad(O,'O',0,11).yay(A,B,C,1,8,TUR,'120°',19,9.5).kn(B,C,'7√3',-8)
o21=g.svg(2)
# ornek 2: ortak cember; m(ACB)=45, |AB|=4√2, m(CBD)=60, |CD|=?
R=4;A,B,C,E=nokta(R,160),nokta(R,250),nokta(R,340),nokta(R,100)
P_=E;yakin(aci(C,A,B),45);yakin(aci(B,C,P_),60);yakin(dist(A,B),4*S(2));yakin(dist(C,P_),4*S(3))
g=G([],106,106,[(O,R)]);g.cem(O,R)
g.ln(A,B,Y).ln(A,C,Y).ln(B,C,Y).ln(B,P_,Y).ln(C,P_,MAV,2.4)
g.ad(A,'A',-11,-1).ad(B,'B',-4,11).ad(C,'C',11,2).ad(P_,'D',-2,-11)
g.yay(C,A,B,1,13,TUR,'45°',30,9.5).yay(B,C,P_,2,10,YES_,'60°',28,9.5).kn(A,B,'4√2',-20,z=10).kn(C,P_,'x',-6,MAV)
o22=g.svg(2)
def h2(ok):
    A,B,C,P_=nokta(1,100),nokta(1,210),nokta(1,330),nokta(1,270)
    yakin(aci(P_,B,C),180-aci(A,B,C))
    g=G([],42,42,[(O,1)]);g.cem(O,1,w=1.2).ln(A,B,Y,1.5).ln(A,C,Y,1.5).ln(B,C,Y,1.5).ln(P_,B,YES_ if ok else KIR,1.5).ln(P_,C,YES_ if ok else KIR,1.5)
    g.ad(A,'A',0,-9).ad(P_,'D',0,11)
    return g.svg(2)
B2=kutu(2,'Sinüs Teoremi ve Çevrel Çember',ustu(f2,'Kenar ÷ karşı açının sinüsü = çap',
 c(fr('a','sin A')+' = '+fr('b','sin B')+' = '+fr('c','sin C')+' = 2R',0),'Aynı kirişi <b>aynı yaydan</b> gören açılar eşittir.'),
 H('Örnek 1: R = ?',o21,fr('7√3','sin 120°')+' = 14 = 2R<br>R = 7')
 +H('Örnek 2: |CD| = x = ?',o22,'2R = 4√2 ÷ sin 45° = 8<br>x = 8 · sin 60° = 4√3')
 +hata(h2,'karşı yayda<br>m(D) = m(A)','karşı yayda<br>m(D) =<br><b>180° − m(A)</b>'))

TH,EH=172,112
# ---------- 3. Ic teget cember ----------
def teget(A,B,C):
    I,r=icm(A,B,C);D_,E,F=ayak(I,B,C),ayak(I,A,C),ayak(I,A,B)
    a,b,c_=dist(B,C),dist(A,C),dist(A,B);u=(a+b+c_)/2
    yakin(dist(A,E),u-a);yakin(dist(A,F),u-a);yakin(dist(B,D_),u-b);yakin(dist(C,D_),u-c_)
    return I,r,D_,E,F
A,B,C=ucgen(10,8.6,8);I,r,P,E,F=teget(A,B,C)
g=G([A,B,C],TW-30,TH-22).poly([A,B,C]).cem(I,r)
koseler(g,A,B,C).ad(P,'D',0,11).ad(E,'E',11,-5).ad(F,'F',-11,-5)
for p,q,s_,d,k in((A,F,'x',-7,MAV),(A,E,'x',7,MAV),(B,F,'y',7,YES_),(B,P,'y',-8,YES_),(C,P,'z',8,TUR),(C,E,'z',-7,TUR)):g.kn(p,q,s_,d,k,12)
for p in(P,E,F):g.nk(p)
g.nk(I,GRI,2.4).ln(I,P,GRI,1.3,'4 3').kn(I,P,'r',5,GRI).ad(I,'I',-7,-7)
f3=g.svg()
A,B,C=ucgen(10,9,7);I,r,P,E,F=teget(A,B,C);yakin(dist(A,F),3)
g=G([A,B,C],EW-30,EH).poly([A,B,C]).cem(I,r);koseler(g,A,B,C).ad(F,'F',-9,-6).nk(F)
g.kn(B,C,'10',-9).kn(A,C,'9',7).kn(A,F,'x',-6,MAV,t=.55)
o31=g.svg()
A,B,C=ucgen(14,10,16);I,r,P,E,F=teget(A,B,C);yakin(aci(A,B,C),60);yakin(r,2*S(3));yakin(dist(A,F),6);yakin(alan(A,B,C),40*S(3))
g=G([A,B,C],EW-30,EH).poly([A,B,C]).cem(I,r);koseler(g,A,B,C)
g.ln(I,F,MAV,1.5).nk(I,GRI,2.4).nk(F).dik(F,I,A,6).ad(F,'F',-9,-6).yay(A,B,C,1,11,TUR,'60°',24,9.5).kn(I,F,'r',4,MAV,10.5).kn(B,C,'14',-9)
o32=g.svg()
def h3(ok):
    A,B,C=ucgen(10,6,9);I,r,P,E,F=teget(A,B,C);g=G([A,B,C],82,56).poly([A,B,C]).cem(I,r,w=1.2)
    if ok:g.cent(A,F).cent(A,E).nk(A,YES_).nk(E,YES_).nk(F,YES_)
    else:
        M=ara(B,C,.5);assert dist(M,P)>1;g.nk(M,KIR,3.4)
    return g.svg(2)
B3=kutu(3,'İç Teğet Çember',ustu(f3,'Köşeden çıkan teğet parçaları eşit',
 c('x = u − a , y = u − b , z = u − c',0)+'<br>Alan = u · r','u: <b>yarı çevre</b> = (a + b + c) / 2'),
 H('Örnek 1: |AB| = 7, x = ?',o31,'u = (10 + 9 + 7) / 2 = 13<br>x = 13 − 10 = 3')
 +H('Örnek 2: r = 2√3<br>Alan(ABC) = ?',o32,'|AF| = r · cot 30° = 6<br>u = 14 + 6, Alan = 40√3')
 +hata(h3,'D: kenarın<br>orta noktası','köşeden<br>teğetler <b>eşit</b>'))

# ---------- 4. Alan koprusu ----------
A,B,C=ucgen(10,8,7.4);I,r=icm(A,B,C);O,R=dism(A,B,C)
g=G([A,B,C],190,165,[(O,R)]);g.poly([A,B,C]).cem(O,R,MAV).cem(I,r).nk(O,MAV,2.6).nk(I,YES_,2.6)
P=ara(B,C,.0);g.ln(O,C,MAV,1.4,'4 3').ln(I,ayak(I,B,C),YES_,1.4,'4 3')
g.ad(A,'A',-4,-12).ad(B,'B',-10,7).ad(C,'C',11,7).kn(B,C,'a',-7,t=.66).kn(B,A,'c',7).kn(A,C,'b',7)
g.kn(I,ayak(I,B,C),'r',-4,YES_,t=.6).kn(O,C,'R',4,MAV,t=.45)
f4=g.svg()
def heron(a,b,c_):
    u=(a+b+c_)/2;return S(u*(u-a)*(u-b)*(u-c_))
yakin(heron(20,13,11),66);yakin(66/22,3)
A,B,C=ucgen(20,13,11);I,r=icm(A,B,C);yakin(r,3)
g=G([A,B,C],EW-16,EH).poly([A,B,C]).cem(I,r);koseler(g,A,B,C)
g.nk(I,GRI,2.4).ln(I,ayak(I,B,C),GRI,1.3,'3 3').kn(I,ayak(I,B,C),'r',3,GRI,10).kn(B,C,'20',-9).kn(B,A,'11',7).kn(A,C,'13',7)
o41=g.svg()
yakin(heron(7,15,20),42);yakin(7*15*20/(4*42),12.5)
A,B,C=ucgen(20,15,7);O,R=dism(A,B,C);yakin(R,12.5)
g=G([],140,140,[(O,R)]);g.poly([A,B,C]).cem(O,R,MAV).nk(O,MAV,2.4).ln(O,C,MAV,1.3,'3 3')
c0=lambda p:(p[0]-O[0],p[1]-O[1])
g.ad(A,'A',-7,-10).ad(B,'B',-13,5).ad(C,'C',13,5).oto(O,'O').kn(O,C,'R',4,MAV).kn(B,C,'20',-8).kn(B,A,'7',11).kn(A,C,'15',20,t=.5)
o42=g.svg(2)
def h4(ok):
    A,B,C=ucgen(10,8,7);P=ayak(A,B,C);g=G([A,B,C],70,50).poly([A,B,C]).ln(A,P,YES_ if ok else KIR,1.6).dik(P,A,C,6)
    g.kn(P,A,'h',3,z=10).kn(B,C,'a',-6,z=10)
    return g.svg(2)
B4=kutu(4,'Alan Köprüsü: r, R, h',ustu(f4,'Alanı bir kez bul, her yere taşı',
 c('Alan = √(u(u−a)(u−b)(u−c))',0)+'<br>= u · r = '+fr('abc','4R')+' = '+fr('a · h<sub>a</sub>','2'),'Üç kenar verilirse önce <b>Heron</b>.'),
 H('Örnek 1: r = ?',o41,'Alan = √(22·2·9·11) = 66<br>66 = 22 · r → r = 3')
 +H('Örnek 2: R = ?',o42,'Alan = √(21·14·6·1) = 42<br>42 = '+fr('7·15·20','4R')+' → R = '+fr('25','2'))
 +hata(h4,'h<sub>a</sub> = '+fr('Alan','a'),'h<sub>a</sub> = '+fr('<b>2</b> · Alan','a')))

# ---------- 5. Aciortay uzunlugu ----------
def aort(c_,b,der):
    "A tepede, |AB|=c, |AC|=b"
    h=rad(der/2);A=(0,0);B=(-c_*math.sin(h),-c_*math.cos(h));C=(b*math.sin(h),-b*math.cos(h))
    P=kes(A,(0,-1),B,C);yakin(aci(A,B,P),aci(A,P,C));yakin(dist(B,P)/dist(P,C),c_/b)
    yakin(c_*b*math.sin(rad(der)),(b+c_)*dist(A,P)*math.sin(h))
    return A,B,C,P
def aciA(g,A,B,C,P,r,et='',er=None,n=2):
    g.yay(A,B,P,n,r,TUR,et,er,10).yay(A,P,C,n,r,TUR,et,er,10)
A,B,C,P=aort(6.5,9,76)
g=G([A,B,C],TW-10,TH-20).poly([A,B,C]).ln(A,P,MAV,2.4)
koseler(g,A,B,C).ad(P,'D',0,11);aciA(g,A,B,C,P,20,'α',40)
g.kn(B,A,'c',7).kn(A,C,'b',7).kn(A,P,'n',5,MAV,t=.7)
f5=g.svg()
A,B,C,P=aort(3,6,60);yakin(dist(A,P),2*S(3))
g=G([A,B,C],EW-20,EH).poly([A,B,C]).ln(A,P,MAV,2.2);koseler(g,A,B,C).ad(P,'D',0,11)
aciA(g,A,B,C,P,13);g.kn(B,A,'3',7).kn(A,C,'6',7).kn(A,P,'n',4,MAV,t=.76)
o51=g.svg()
A,B,C,P=aort(10,15,120);yakin(dist(A,P),6)
g=G([A,B,C],EW-4,EH).poly([A,B,C]).ln(A,P,MAV,2.2);koseler(g,A,B,C).ad(P,'D',0,11)
aciA(g,A,B,C,P,10,'60°',27);g.kn(B,A,'10',6).kn(A,C,'x',7).kn(A,P,'6',4,MAV,t=.8)
o52=g.svg()
def h5(ok):
    A,B,C,P=aort(6,8,80);g=G([A,B,C],84,54).poly([A,B,C]).ln(A,P,MAV,1.8)
    k=YES_ if ok else KIR
    if ok:g.yay(A,B,P,1,11,k).yay(A,P,C,1,11,k)
    else:g.yay(A,B,C,1,11,k)
    return g.svg(2)
B5=kutu(5,'Açıortay Uzunluğu',ustu(f5,'Küçük alanların toplamı = büyük alan',
 c('½·bc·sin 2α = ½·cn·sin α + ½·bn·sin α',0)+'<br>n = '+fr('2bc · cos α','b + c'),'m(BAC) = 2α ; <b>sin 2α = 2 sin α cos α</b>'),
 H('Örnek 1: m(BAC) = 60°<br>|AD| = n = ?',o51,'n = '+fr('2·6·3·cos 30°','9')+'<br>n = 2√3')
 +H('Örnek 2: |AC| = x = ?',o52,'sin 120° = sin 60°<br>10x = (10 + x) · 6 → x = 15')
 +hata(h5,'parçada<br>sin 2α','parçada<br><b>sin α</b>'))

# ---------- 6. Yukseklikler ----------
def dikm(A,B,C):
    Da,E,F=ayak(A,B,C),ayak(B,A,C),ayak(C,A,B);Hm=kes(A,Da,B,E)
    yakin(aci(Hm,B,C),180-aci(A,B,C));assert dist(ayak(Hm,A,B),ayak(C,A,B))<1e-7
    return Da,E,F,Hm
def ang(a_B,a_C,a=10):
    x=a/(1/math.tan(rad(a_B))+1/math.tan(rad(a_C)))
    return (x/math.tan(rad(a_B)),x),(0,0),(a,0)
A,B,C=ang(68,50);P,E,F,Hm=dikm(A,B,C)
g=G([A,B,C],TW-30,TH-22).poly([A,B,C]).ln(A,P,GRI,1.5).ln(B,E,GRI,1.5).ln(C,F,GRI,1.5).ln(B,Hm,MAV,2.4).ln(Hm,C,MAV,2.4)
koseler(g,A,B,C).ad(P,'D',0,11).ad(E,'E',11,-5).ad(F,'F',-11,-5).dik(P,A,C,7).dik(E,B,A,7).dik(F,C,B,7).nk(Hm,MAV,3.4)
g.yay(A,B,C,1,17,TUR).yay(Hm,B,C,2,8,MAV).oto(Hm,'H',MAV)
f6=g.svg()
B,C=(0,0),(12,0);A=(6,8);P=ayak(A,B,C);E=ayak(B,A,C)
yakin(dist(A,C),10);yakin(dist(A,P),8);yakin(dist(B,E),9.6);assert 0<dist(C,E)<15
g=G([A,B,C,E],EW-30,EH).poly([B,C,A]).ln(A,P,GRI,1.6).ln(B,E,MAV,2.2)
g.ad(A,'A',-3,-11).ad(B,'B',-10,7).ad(C,'C',10,7).ad(P,'D',0,11).oto(E,'E').dik(P,A,C,7).dik(E,B,C,7)
g.kn(A,C,'10',7,t=.68).kn(P,A,'8',-7,t=.45).kn(B,E,'x',-6,MAV,t=.45)
o61=g.svg()
A,B,C=ang(75,60,8);P,E,F,Hm=dikm(A,B,C);yakin(aci(A,B,C),45);yakin(aci(Hm,B,C),135);O,R=dism(A,B,C);yakin(R,4*S(2))
g=G([A,B,C],EW-40,EH).poly([A,B,C]).ln(B,E,GRI,1.3).ln(C,F,GRI,1.3).ln(B,Hm,MAV,2).ln(C,Hm,MAV,2)
koseler(g,A,B,C).ad(Hm,'H',0,-13,MAV).nk(Hm,MAV).dik(E,B,A,6).dik(F,C,B,6).yay(Hm,B,C,1,8,MAV).kn(B,C,'8',-9)
o62=g.svg()
def h6(ok):
    A,B,C=ang(65,55);P,E,F,Hm=dikm(A,B,C);k=YES_ if ok else KIR
    g=G([A,B,C],82,58).poly([A,B,C]).ln(B,Hm,k,1.6).ln(C,Hm,k,1.6).nk(Hm,k)
    g.ln(Hm,E,GRI,1,'3 2').ln(Hm,F,GRI,1,'3 2')
    return g.svg(2)
B6=kutu(6,'Yükseklikler ve Diklik Merkezi',ustu(f6,'Yükseklikler H’de kesişir',
 c('m(BHC) = 180° − m(A)',0)+'<br>a · h<sub>a</sub> = b · h<sub>b</sub> = c · h<sub>c</sub>','(Açı kuralı <b>dar açılı</b> üçgen için.)'),
 H('Örnek 1: |BC| = 12, x = ?',o61,'12 · 8 = 10 · x<br>x = '+fr('48','5'))
 +H('Örnek 2: m(BHC) = 135°<br>çevrel çember R = ?',o62,'m(A) = 45°<br>2R = 8 ÷ sin 45° → R = 4√2')
 +hata(h6,'m(BHC) =<br>2 · m(A)','m(BHC) =<br><b>180° − m(A)</b>'))

# ---------- 7. Alan orani ----------
def kesisim(A,B,C,d,e):
    "|BD|/|BC|=d, |AE|/|AC|=e"
    P_,E=ara(B,C,d),ara(A,C,e);P=kes(A,P_,B,E)
    yakin(dist(A,P)/dist(P,P_),alan(A,B,E)/alan(P_,B,E));return P_,E,P
A,B,C=(3.2,7),(0,0),(11,0);Q,E,P=kesisim(A,B,C,.42,.55)
g=G([A,B,C],TW-10,TH-22).poly([A,B,C],'#fff').dol([A,B,E],DOLU).dol([Q,B,E],DOLG).ln(A,B).ln(A,C).ln(B,C).ln(A,Q,MAV,2.2).ln(B,E,TUR,2.2)
koseler(g,A,B,C).ad(Q,'D',0,11).ad(E,'E',11,-6).nk(P).oto(P,'P')
f7=g.svg()
A,B,C=(2.6,7),(0,0),(10,0);Q,E,P=kesisim(A,B,C,1/3,.5);yakin(dist(A,P)/dist(P,Q),3)
g=G([A,B,C],EW-14,EH).poly([A,B,C]).ln(A,Q,MAV,2).ln(B,E,TUR,2);koseler(g,A,B,C).ad(Q,'D',0,11).ad(E,'E',11,-6).oto(P,'P').nk(P)
g.cent(A,E).cent(E,C).kn(B,Q,'k',-8).kn(Q,C,'2k',-8)
o71=g.svg()
# APB=12, BPD=6, APE=8 verilen; P=(0,0) cevresinde kurulur
u,v=(1.0,4.0),(-4.0,0.0)
A=u;Q=(-u[0]/2,-u[1]/2);B=v;E=(-v[0]*2/3,0);P=(0,0)
k=12/alan(A,P,B);s_=S(k);A,Q,B,E=[(p[0]*s_,p[1]*s_) for p in(A,Q,B,E)]
C=kes(A,E,B,Q)
yakin(alan(A,P,B),12);yakin(alan(B,P,Q),6);yakin(alan(A,P,E),8);yakin(alan(P,Q,C,E),19)
assert dist(B,C)>dist(B,Q) and dist(A,C)>dist(A,E)
def rot(p):
    a=math.atan2(C[1]-B[1],C[0]-B[0]);x,y=p[0]-B[0],p[1]-B[1]
    return (x*math.cos(a)+y*math.sin(a),-x*math.sin(a)+y*math.cos(a))
A,B,C,Q,E,P=map(rot,(A,B,C,Q,E,P));assert A[1]>0
g=G([A,B,C],EW,EH+14).poly([A,B,C],'#fff').dol([A,B,P],DOLU).dol([B,P,Q],DOLG).dol([A,P,E],DOLY).ln(A,B).ln(A,C).ln(B,C).ln(A,Q,MAV,1.8).ln(B,E,TUR,1.8)
koseler(g,A,B,C).ad(Q,'D',0,11).ad(E,'E',11,-6)
def orta(ps):return g.m((sum(p[0] for p in ps)/len(ps),sum(p[1] for p in ps)/len(ps)))
g.t(orta([A,B,P]),'12').t(orta([B,P,Q]),'6').t(orta([A,P,E]),'8').t(orta([P,Q,C,E]),'S',MAV,12);g.oto(P,'P')
o72=g.svg()
def h7(ok):
    A,B,C=(2.6,7),(0,0),(10,0);Q,E,P=kesisim(A,B,C,.36,.6)
    g=G([A,B,C],76,56).poly([A,B,C],'#fff')
    if ok:g.dol([A,B,E],DOLU).dol([Q,B,E],DOLG)
    g.ln(A,B,Y,1.5).ln(A,C,Y,1.5).ln(B,C,Y,1.5).ln(A,Q,MAV,1.5).ln(B,E,TUR,1.5)
    if not ok:g.ln(A,E,KIR,3).ln(E,C,KIR,3)
    return g.svg(2)
B7=kutu(7,'Kesişen Doğrularda Alan Oranı',ustu(f7,'Ortak taban BE: oran = alan oranı',
 c(fr('|AP|','|PD|')+' = '+fr('Alan(ABE)','Alan(DBE)'),0),'Yüksekliği aynı üçgenlerde <b>alan oranı = taban oranı</b>.'),
 H('Örnek 1: |AE| = |EC|<br>|AP| / |PD| = ?',o71,'ABC = 6S: ABE = 3S, DBE = S<br>|AP| / |PD| = 3')
 +H('Örnek 2: sayılar alan<br>S = ?',o72,'[PC] çiz: PDC = 9, PEC = 10<br>S = 19')
 +hata(h7,fr('|AP|','|PD|')+' = '+fr('|AE|','|EC|'),fr('|AP|','|PD|')+' =<br><b>alan oranı</b>'))
# ornek 2 denetimi: (8+y)=2x, (6+x)=1.5y
yakin(8+10,2*9);yakin(6+9,1.5*10)

# ---------- 8. Sik tuzaklar ----------
yakin(S(9+25+15),7)
A,B,C=ucgen(7,3,5);yakin(aci(A,B,C),120)
g=G([A,B,C],190,80).poly([A,B,C]);koseler(g,A,B,C).yay(A,B,C,1,12,TUR,'120°',26,10).kn(B,A,'5',7).kn(A,C,'3',7).kn(B,C,'a',-8)
t1=g.svg()
R=8;A,B,C=nokta(R,110),nokta(R,240),nokta(R,300);O=(0,0);yakin(aci(A,B,C),30);yakin(dist(B,C),8)
g=G([],112,112,[(O,R)]);g.poly([A,B,C]).cem(O,R);g.ad(A,'A',-3,-11).ad(B,'B',-7,9).ad(C,'C',8,9).yay(A,B,C,1,22,TUR,'30°',60,10).kn(B,C,'8',8)
t2=g.svg(2)
yakin(heron(10,17,21),84);A,B,C=ucgen(21,17,10);I,r=icm(A,B,C);yakin(r,3.5)
g=G([A,B,C],196,90).poly([A,B,C]).cem(I,r);koseler(g,A,B,C).nk(I,GRI,2.4).ln(I,ayak(I,B,C),GRI,1.2,'3 3').kn(I,ayak(I,B,C),'r',3,GRI,10).kn(B,C,'21',-9).kn(B,A,'10',7).kn(A,C,'17',7)
t3=g.svg()
A,B,C=ucgen(9,8,4);P=(3,0);yakin(aci(A,B,P),aci(A,P,C))
g=G([A,B,C],190,88).poly([A,B,C]).ln(A,P,MAV,2.2);koseler(g,A,B,C).ad(P,'D',0,11).yay(A,B,P,1,13).yay(A,P,C,1,13)
g.kn(B,A,'4',7).kn(A,C,'8',7).kn(B,P,'x',-8,MAV).kn(P,C,'9 − x',-8)
t4=g.svg()
B8=kutu(8,'Sık Tuzaklar','',tz('a = ?',t1,'a² = 9 + 25 − 15','cos 120° = −½<br>a² = 49, <b>a = 7</b>')
 +tz('Çevrel çemberin R’si?',t2,'R = 8 ÷ sin 30°<br>= 16','8 ÷ sin 30° = 2R<br><b>R = 8</b>')
 +tz('Alan = 84 ise r = ?',t3,'84 = 48 · r<br>(çevre)','84 = <b>24</b> · r<br><b>r = '+'7/2</b>')
 +tz('[AD] açıortay: x = ?',t4,'D orta nokta<br>x = 9/2','x / (9 − x) = 4/8<br><b>x = 3</b>'),'iki')

if G.hata:
    for h in G.hata:print(h)
    if '--zorla' not in sys.argv:sys.exit(f'{len(G.hata)} carpisma')
Ht=ozet_sayfa('Üçgenler','ayt-ucgenler-konu-ozeti',
 'Kosinüs ve sinüs&nbsp;• İç teğet çember&nbsp;• Alan&nbsp;• Açıortay uzunluğu&nbsp;• Yükseklikler&nbsp;• Alan oranı',
 '<b>Şekle üçgen üçgen bak.</b> İki üçgenin ortak kenarı, açısı ya da alanı çözümü açar.',
 [[B1,B2],[B3,B4],[B5,B6],[B7,B8]])
Ht=Ht.replace('TYT Geometri','AYT Geometri')
Ht=Ht.replace('</style></head>','.k .b{font-size:15px}.k .o{font-size:14px;line-height:23px}.ust1{gap:6px}.h .y{text-align:center}.h .et{line-height:15px}.ust1 svg,.h svg{flex:none}'
 '.bk .h{padding:6px 4px 7px}.bk .h .y{min-height:40px}.bk .h .et{margin-bottom:3px}.bk .ust1{padding:8px 14px 8px 10px}.k .b{margin-bottom:5px}.k .n{margin-top:6px}body>.kutu .ust1{padding-top:4px;padding-bottom:4px}body>.kutu .h{padding-top:3px;padding-bottom:3px}</style></head>')
open(os.path.join(D,'konu-ozeti.html'),'w',encoding='utf-8').write(Ht)
