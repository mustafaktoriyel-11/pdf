"""AYT Üçgenler yeni nesil test üreticisi. Kullanım: python3 uret.py  ->  test.html
Şekiller gerçek uzunluk/açılardan ölçekli çizilir; her cevap koordinatlardan hesaplanıp assert edilir; yazı çakışmaları denetlenir.
Çizim sınıfı (G) onaylı konu özetinden alınmıştır."""
import os,sys,math,re
from collections import Counter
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
def olc(g,p,q,m,d,z=11):
    "tam kenar olcu cizgisi: p->q yonunun ekran solunda d piksel (negatif: sag); yazi ortada"
    a,b=g.m(p),g.m(q);L=dist(a,b);u=((b[0]-a[0])/L,(b[1]-a[1])/L);n=(u[1],-u[0])
    P=(a[0]+n[0]*d,a[1]+n[1]*d);Q=(b[0]+n[0]*d,b[1]+n[1]*d);M=ara(P,Q,.5)
    yari=(abs(u[0])*(len(m)*z*.63+1)+abs(u[1])*z*.8)/2+4
    for x,y in((P,(M[0]-u[0]*yari,M[1]-u[1]*yari)),((M[0]+u[0]*yari,M[1]+u[1]*yari),Q)):
        g.o+=ln(x,y,GRI,1.1);g.cz.append((x,y))
    for x in(P,Q):
        t=((x[0]-n[0]*4,x[1]-n[1]*4),(x[0]+n[0]*4,x[1]+n[1]*4));g.o+=ln(*t,GRI,1.1);g.cz.append(t);g._k(*t)
    g.t(M,m,KOY,z);return g
def kesik(g,p,q,c_=GRI,w=1.3):return g.ln(p,q,c_,w,'4 3')
def ang(a_B,a_C,a):
    x=a/(1/math.tan(rad(a_B))+1/math.tan(rad(a_C)))
    A,B,C=(x/math.tan(rad(a_B)),x),(0,0),(a,0);yakin(aci(B,A,C),a_B);yakin(aci(C,A,B),a_C);return A,B,C
def nokta(R,der):return (R*math.cos(rad(der)),R*math.sin(rad(der)))
def nsuz(*p):return sum(x[0] for x in p)/len(p),sum(x[1] for x in p)/len(p)
W,Hh=272,122
def aet(g,v,p,q,et,r,c_=TUR,z=10.5):
    "aci etiketi: aciortay uzerinde cizgilere degmeyen ilk yer (yay ayrica cizilir)"
    V,P,Q=g.m(v),g.m(p),g.m(q);a=math.atan2(P[1]-V[1],P[0]-V[0]);b=math.atan2(Q[1]-V[1],Q[0]-V[0])
    d=(b-a+math.pi)%(2*math.pi)-math.pi
    w=len(et)*z*.63+1;h=z*.8
    for er in range(r+7,r+70,2):
        for f in(.5,.4,.6,.3,.7):
            x,y=V[0]+er*math.cos(a+d*f),V[1]+er*math.sin(a+d*f);R_=(x-w/2,y-h/2,x+w/2,y+h/2)
            if any(R_[0]<o[2] and o[0]<R_[2] and R_[1]<o[3] and o[1]<R_[3] for o,_ in g.yz):continue
            if any(R_[0]-1.5<t[0]<R_[2]+1.5 and R_[1]-1.5<t[1]<R_[3]+1.5 for u,v_ in g.cz for t in(ara(u,v_,j/120) for j in range(121))):continue
            g.t((x,y),et,c_,z);return g
    raise SystemExit('aci yeri yok '+et)

# ---------- soru kaydi ----------
def ifade(s):
    s=s.replace('−','-').replace('°','').replace('π','*PI').replace('²','**2')
    s=re.sub(r'√(\d+)',r'S(\1)',s)
    return re.sub(r'(?<=[0-9)])(?=[S(])','*',s)
def say(s):return eval(ifade(s),{'S':S,'PI':math.pi})
SORU=[];SENARYO=[]
def ekle(metin,g,soru_,v,dogru,yanlis,cozum,birim='',senaryo=False):
    n=len(SORU)+1
    sik=sorted([dogru]+yanlis,key=say)
    assert len(sik)==5 and len({round(say(s),7) for s in sik})==5,(n,sik)
    assert abs(say(dogru)-v)<1e-6,(n,dogru,v)
    h='ABCDE'[sik.index(dogru)]
    assert [abs(say(s)-v)<1e-6 for s in sik].count(True)==1,n
    SORU.append((metin,g.svg(3),soru_,[s+birim for s in sik],h,cozum))
    if senaryo:SENARYO.append(n)

# ===== 1 sinus teoremi =====
A,B,C=ang(45,105,6);yakin(aci(A,B,C),30)
g=G([A,B,C],W,Hh+30).poly([A,B,C]);koseler(g,A,B,C)
g.yay(A,B,C,1,18,TUR).yay(B,A,C,1,14,TUR).kn(B,C,'6',-8).kn(A,C,'x',7);aet(g,A,B,C,'30°',18);aet(g,B,A,C,'45°',14)
ekle('ABC üçgeninde verilen ölçüler şekildeki gibidir.',g,'|AC| = x kaç birimdir?',dist(A,C),'6√2',['6√3', '12', '9', '8√2'],
 'x / sin 45° = 6 / sin 30° → x = 6√2')

# ===== 2 S arsa, Heron -> h =====
A,B,C=ucgen(56,39,25);P=ayak(A,B,C);h=dist(A,P);assert 0<P[0]<56
g=G([A,B,C],W-10,Hh).poly([A,B,C]).ln(A,P,MAV,2).dik(P,A,C,7);koseler(g,A,B,C).ad(P,'H',0,11)
g.kn(B,A,'25 m',7).kn(A,C,'39 m',7).kn(P,A,'x',-6,MAV);olc(g,B,C,'56 m',-24)
ekle('Üçgen biçimli bir arsada A köşesindeki kuyudan [BC] kenarına dik bir su yolu [AH] açılacaktır.',g,'Su yolunun uzunluğu x kaç metredir?',h,'15',['9', '12', '13', '18'],
 'u = 60, Alan = √(60·4·21·35) = 420; 56 · x / 2 = 420 → x = 15',' m',True)

# ===== 3 kosinusten aci =====
A,B,C=ucgen(5,7,3*S(2))
g=G([A,B,C],W,Hh).poly([A,B,C]);koseler(g,A,B,C).yay(A,B,C,1,15,TUR,'θ',27)
g.kn(B,C,'5',-8).kn(B,A,'3√2',7).kn(A,C,'7',7)
ekle('Kenar uzunlukları şekilde verilen ABC üçgeninde m(BAC) = θ’dır.',g,'θ kaç derecedir?',aci(A,B,C),'45°',['30°', '60°', '75°', '90°'],
 'cos θ = (18 + 49 − 25) / (2 · 3√2 · 7) = √2/2 → θ = 45°')

# ===== 4 S bahce, IBC bolgesi =====
a_,top,al=10,36,15;r=2*al/a_;u=top/2;carp=r*r*u/(u-a_);x_=(a_+S(a_*a_-4*carp))/2;b_,c_=u-x_,u-(a_-x_)
A,B,C=ucgen(a_,b_,c_);I,ri=icm(A,B,C);yakin(ri,r);yakin(alan(I,B,C),al);yakin(a_+b_+c_,top)
g=G([A,B,C],W-30,Hh+24).poly([A,B,C],'#dff3e8').dol([I,B,C],'#fbd9b5').ln(B,C).ln(I,B,MAV,1.8).ln(I,C,MAV,1.8).nk(I,MAV);koseler(g,A,B,C).ad(I,'I',0,-11)
g.kn(B,C,'10 m',-9).t(g.m(nsuz(I,B,C)),'15 m²',KOY,11)
ekle('Çevresi 36 m olan üçgen bahçede iç teğet çemberin merkezi I’daki fıskiyeden B ve C’ye boru döşeniyor. IBC bölgesi 15 m²’dir.',g,'Bahçenin tamamının alanı kaç m²’dir?',u*r,'54',['36', '45', '48', '72'],
 '15 = ½ · 10 · r → r = 3; Alan = u · r = 18 · 3 = 54',' m²',True)

# ===== 5 sinus orani =====
A,B,C=ucgen(7,8,13)
g=G([A,B,C],W,Hh-30).poly([A,B,C]);koseler(g,A,B,C).yay(C,A,B,1,12,TUR,'θ',24)
ekle('ABC üçgeninde sin A / 7 = sin B / 8 = sin C / 13’tür.',g,'m(ACB) = θ kaç derecedir?',aci(C,A,B),'120°',['60°', '90°', '135°', '150°'],
 'a : b : c = 7 : 8 : 13 → cos C = (49 + 64 − 169) / 112 = −1/2 → 120°')

# ===== 6 S fener =====
A,B=(0,0),(12,0);x_=12*math.sin(rad(60))/math.sin(rad(45));C=(12+x_*math.cos(rad(105)),x_*math.sin(rad(105)))
yakin(aci(A,B,C),60);yakin(aci(B,A,C),75);yakin(aci(C,A,B),45)
g=G([A,B,C],W,Hh+22).poly([A,B,C],'#e8f3fc').ln(B,C,MAV,2.2)
g.ad(A,'A',-10,6).ad(B,'B',9,8).ad(C,'C',9,-8).nk(C,TUR,4)
g.yay(A,B,C,1,16,TUR,'60°',31).yay(B,A,C,1,13,TUR,'75°',28).kn(A,B,'12 km',-9).kn(B,C,'x',-7,MAV)
ekle('Doğrusal yolda A’dan B’ye giden bir gemiden, C’deki deniz feneri şekildeki açılarla görülüyor.',g,'Gemi B’deyken fenere uzaklığı x kaç km’dir?',dist(B,C),'6√6',['6√3', '12', '12√2', '18'],
 'm(C) = 45°; x / sin 60° = 12 / sin 45° → x = 6√6',' km',True)

# ===== 7 alandan aci, ucuncu kenar =====
A,B,C=ucgen(13,15,8);yakin(alan(A,B,C),30*S(3));yakin(aci(A,B,C),60)
g=G([A,B,C],W,Hh).poly([A,B,C]);koseler(g,A,B,C).kn(B,A,'8',7).kn(A,C,'15',7).kn(B,C,'x',-8)
g.t(g.m(nsuz(A,B,C)),'30√3',MAV,12)
ekle('Alanı 30√3 birimkare olan ABC üçgeninde A dar açıdır.',g,'|BC| = x kaç birimdir?',dist(B,C),'13',['14', '15', '16', '17'],
 '½ · 8 · 15 · sin A = 30√3 → A = 60°; x² = 64 + 225 − 120 → x = 13')

# ===== 8 teget ile kesilen kose =====
A,B,C=ucgen(7,8,9);I,r=icm(A,B,C)
a0=math.atan2(A[1]-I[1],A[0]-I[0])+rad(14);T=(I[0]+r*math.cos(a0),I[1]+r*math.sin(a0));T2=(T[0]-math.sin(a0),T[1]+math.cos(a0))
P,Q=kes(A,B,T,T2),kes(A,C,T,T2)
for p,q,m_ in((A,B,P),(A,C,Q)):assert abs(dist(p,m_)+dist(m_,q)-dist(p,q))<1e-9
cev=dist(A,P)+dist(P,Q)+dist(Q,A)
g=G([A,B,C],W-30,Hh+28).poly([A,B,C]).dol([A,P,Q],DOLG).cem(I,r).ln(P,Q,MAV,2.2).ln(A,P).ln(A,Q)
koseler(g,A,B,C).ad(P,'D',-10,-4).ad(Q,'E',10,-5)
g.kn(B,C,'7',-8);olc(g,B,A,'9',20);olc(g,A,C,'8',20)
ekle('[DE], ABC üçgeninin iç teğet çemberine teğettir.',g,'ADE üçgeninin çevresi kaç birimdir?',cev,'10',['6', '7', '8', '9'],
 'Teğet parçaları eşit: Çevre(ADE) = 2(u − a) = 2 · (12 − 7) = 10')

# ===== 9 S yukseklik orani =====
A,B,C=ucgen(8,12,16);K=alan(A,B,C);hh=[2*K/8,2*K/12,2*K/16];yakin(hh[0]/6,hh[1]/4);yakin(hh[1]/4,hh[2]/3)
g=G([A,B,C],W,Hh-14).poly([A,B,C],'#fff4e6');koseler(g,A,B,C).kn(B,C,'a',-8).kn(A,C,'b',7).kn(B,A,'c',7)
ekle('Çevresi 36 dm olan üçgen yelkende yükseklikler h<sub>a</sub> : h<sub>b</sub> : h<sub>c</sub> = 6 : 4 : 3’tür.',g,'Yelkenin en uzun kenarı kaç dm’dir?',dist(A,B),'16',['12', '18', '20', '24'],
 'a·h<sub>a</sub> = b·h<sub>b</sub> = c·h<sub>c</sub> → a : b : c = 2 : 3 : 4 → c = 36 · 4/9 = 16',' dm',True)

# ===== 10 abc/4R =====
R=6.5;s_=30/(2*R*R*math.sin(rad(80)));cf=math.acos(2*s_+math.cos(rad(100)));Bd=(rad(100)+cf)/2;Cd=rad(100)-Bd
A,B,C=nokta(R,90),None,None
B=nokta(R,90+2*math.degrees(Cd));C=nokta(R,90-2*math.degrees(Bd));yakin(alan(A,B,C),30);O=(0,0)
g=G([],128,128,[(O,R)]);g.poly([A,B,C]).cem(O,R).nk(O).ln(O,C,MAV,1.4,'4 3')
g.cad(A,'A').cad(B,'B').cad(C,'C').oto(O,'O').oto(ara(O,C,.5),'R',MAV,11,'Sans')
abc=dist(A,B)*dist(B,C)*dist(C,A)
ekle('Alanı 30 birimkare olan ABC üçgeninin çevrel çemberinin yarıçapı R = 13/2 birimdir.',g,'|AB| · |BC| · |CA| çarpımı kaçtır?',abc,'780',['195','390','585','1560'],
 '30 = abc / (4 · 13/2) → abc = 780')

# ===== 11 diklik merkezinden kenar =====
def dikm(A,B,C):
    Da,E,F=ayak(A,B,C),ayak(B,A,C),ayak(C,A,B);Hm=kes(A,Da,B,E);return Da,E,F,Hm
c_,b_=8,5*S(3);a_=S(c_*c_+b_*b_-2*b_*c_*math.cos(rad(30)));A,B,C=ucgen(a_,b_,c_)
_,_,_,Hm=dikm(A,B,C);yakin(aci(Hm,B,C),150)
g=G([A,B,C],W,Hh+104).poly([A,B,C]).ln(B,Hm,MAV,2).ln(Hm,C,MAV,2)
koseler(g,A,B,C).ad(Hm,'H',0,-11,MAV).nk(Hm,MAV).yay(Hm,B,C,1,8,TUR)
g.kn(B,A,'8',7).kn(A,C,'5√3',7).kn(B,C,'x',-9,t=.82)
hp,bp,cp_=g.m(Hm),g.m(B),g.m(C);yon=[(q[0]-hp[0])/dist(hp,q)+(q[1]-hp[1])/dist(hp,q)*1j for q in(bp,cp_)];yon=sum(yon);yon/=abs(yon);assert yon.imag>0
k0,k1=8,(bp[1]+22-hp[1])/yon.imag
q0,q1=[(hp[0]+yon.real*k,hp[1]+yon.imag*k) for k in(k0,k1)]
g.o+=ln(q0,q1,TUR,1);g.cz.append((q0,q1));g.t((q1[0]+yon.real*9,q1[1]+8),'150°',TUR,10.5)
ekle('H, dar açılı ABC üçgeninin diklik merkezidir ve m(BHC) = 150°’dir.',g,'|BC| = x kaç birimdir?',dist(B,C),'√19',['4', '√17', '√21', '7'],
 'm(A) = 180° − 150° = 30°; x² = 64 + 75 − 2·8·5√3·√3/2 = 19')

# ===== 12 S iki gemi =====
t=5;Lm=(0,0);P=nokta(10*t,60);Q=(16*t,0);yakin(dist(P,Q),70)
g=G([P,Lm,Q],W-20,Hh).poly([P,Lm,Q],'#e8f3fc')
g.ad(Lm,'liman',-21,8).ad(P,'K',-4,-11).ad(Q,'L',10,6).nk(P,TUR,4).nk(Q,TUR,4)
g.yay(Lm,P,Q,1,15,TUR).kn(Lm,P,'10 km/sa',11).kn(Lm,Q,'16 km/sa',-10).kn(P,Q,'70 km',7);aet(g,Lm,P,Q,'60°',15)
ekle('İki gemi aynı anda limandan ayrılıp şekildeki doğrusal rotalarda sabit hızla ilerliyor.',g,'Kaç saat sonra aralarındaki uzaklık 70 km olur?',t,'5',['6', '7', '8', '9'],
 'd² = (10t)² + (16t)² − 160t² = 196t² → 14t = 70 → t = 5','',True)

# ===== 13 yukseklik ayaklari =====
A,B,C=ang(70,50,14);yakin(aci(A,B,C),60);_,E,F,_=dikm(A,B,C);yakin(dist(E,F),7)
g=G([A,B,C],W-20,Hh+40).poly([A,B,C]).ln(B,E,GRI,1.4).ln(C,F,GRI,1.4).ln(E,F,MAV,2.4)
koseler(g,A,B,C).ad(E,'E',11,-4).ad(F,'F',-11,-4).dik(E,B,A,7).dik(F,C,B,7)
g.yay(A,B,C,1,11,TUR).kn(F,E,'x',-5,MAV,t=.5);g.kn(B,C,'14',-9);aet(g,A,B,C,'60°',11)
ekle('Dar açılı ABC üçgeninde [BE] ve [CF] yüksekliktir.',g,'|EF| = x kaç birimdir?',dist(E,F),'7',['4', '5', '6', '4√2'],
 '|AE| = c · cos 60° = c/2, |AF| = b/2 → AEF ~ ABC (oran ½) → x = 7')

# ===== 14 S iki olasi konum =====
B=(0,0);A=(-8,0)
def cp(t):return (A[0]+t*math.cos(rad(60)),t*math.sin(rad(60)))
kok=[3,5]
for t in kok:yakin(dist(cp(t),B),7)
Z=cp(9.6)
g=G([A,B,Z],W-70,Hh).ln(A,B,Y,2.2).ln(A,Z,'#8a5a33',3)
g.ad(A,'A',-10,6).ad(B,'B',10,6).nk(A).nk(B,TUR,4).yay(A,B,Z,1,16,TUR,'60°',30).kn(A,B,'8 km',-9).oto(Z,'yol',KOY,11,'Sans')
ekle('A kampından şekildeki gibi düz bir yol çıkıyor. Yol üzerindeki bir çeşmenin B kulesine uzaklığı 7 km’dir.',g,'Çeşmenin A’ya uzaklığının alabileceği değerlerin toplamı kaç km’dir?',sum(kok),'8',['5', '11', '13', '15'],
 '49 = 64 + x² − 8x → x² − 8x + 15 = 0 → toplam 8',' km',True)

# ===== 15 teget parcalarindan r =====
A,B,C=ucgen(9,8,7);I,r=icm(A,B,C);P,E,F=ayak(I,B,C),ayak(I,A,C),ayak(I,A,B)
yakin(dist(A,F),3);yakin(dist(B,P),4);yakin(dist(C,P),5)
g=G([A,B,C],W-30,Hh+26).poly([A,B,C]).cem(I,r);koseler(g,A,B,C).ad(P,'D',0,11).ad(E,'E',11,-5).ad(F,'F',-11,-5)
g.nk(P).nk(E).nk(F).nk(I,GRI,2.4).ln(I,E,GRI,1.3,'4 3').kn(I,E,'r',3,KOY).ad(I,'I',-8,-5)
g.kn(A,F,'3',-7).kn(B,P,'4',-8).kn(P,C,'5',-8)
ekle('İç teğet çember, ABC üçgeninin kenarlarına D, E ve F noktalarında teğettir.',g,'Çemberin yarıçapı r kaçtır?',r,'√5',['1', '3/2', '2', '√6'],
 'u = 3 + 4 + 5 = 12, Alan = √(12·3·4·5) = 12√5 → r = √5')

# ===== 16 S yarim daire =====
A,B,C=ucgen(14,15,13);M=(14*13/28,0);K1,K2=ayak(M,A,B),ayak(M,A,C);r=dist(M,K1);yakin(r,dist(M,K2));yakin(r,6)
g=G([A,B,C],W-20,Hh+30).poly([A,B,C])
q=[g.m((M[0]+r*math.cos(math.pi*i/90),r*math.sin(math.pi*i/90))) for i in range(91)]
g.o+='<polygon points="'+' '.join('%.1f %.1f'%p for p in q)+'" fill="#cdebd9" stroke="#12894f" stroke-width="1.6"/>';g.cz+=list(zip(q,q[1:]))
g.ln(B,C);koseler(g,A,B,C).ad(M,'O',0,11).nk(M).ln(M,K2,GRI,1.3,'4 3').dik(K2,M,A,6).kn(M,K2,'r',4,KOY,t=.6)
g.kn(B,A,'13 m',7).kn(A,C,'15 m',7);olc(g,B,C,'14 m',-24)
ekle('Üçgen bahçeye, merkezi [BC] üzerinde olan ve diğer iki kenara teğet yarım daire biçiminde çim ekiliyor.',g,'Yarım dairenin yarıçapı r kaç metredir?',r,'6',['4', '5', '13/2', '15/2'],
 'Alan = 84 (Heron) = ½ · r · (13 + 15) → r = 6',' m',True)

# ===== 17 kirisler dortgeni alani =====
R=7/S(3);O=(0,0)
a0=200;A=nokta(R,a0);C=nokta(R,a0+240)
def ara_aci(lo,hi):
    for _ in range(80):
        m=(lo+hi)/2
        if dist(A,nokta(R,m))>3:lo=m
        else:hi=m
    return lo
B=nokta(R,ara_aci(a0-120,a0));Dd=nokta(R,a0+120)
yakin(dist(A,B),3);yakin(dist(B,C),5);yakin(dist(A,C),7);yakin(aci(B,A,C),120);yakin(dist(C,Dd),dist(Dd,A))
S4=alan(A,B,C,Dd)
g=G([],150,150,[(O,R)]);g.poly([A,B,C,Dd]).cem(O,R);g.cad(A,'A').cad(B,'B').cad(C,'C').cad(Dd,'D')
g.cent(C,Dd).cent(Dd,A).yay(B,A,C,1,8,TUR).kn(B,A,'3',-8).kn(C,B,'5',8);aet(g,B,A,C,'120°',8,TUR,9.5)
ekle('ABCD kirişler dörtgeninde |CD| = |DA|’dır.',g,'ABCD dörtgeninin alanı kaç birimkaredir?',S4,'16√3',['18√3', '20√3', '21√3', '24√3'],
 '|AC| = 7, m(D) = 60° → ACD eşkenar; Alan = 15√3/4 + 49√3/4 = 16√3')

# ===== 18 AI =====
A,B,C=ucgen(14,10,16);yakin(aci(A,B,C),60);I,r=icm(A,B,C)
g=G([A,B,C],W-30,Hh+24).poly([A,B,C]).cem(I,r).ln(A,I,MAV,2.2).nk(I);koseler(g,A,B,C).ad(I,'I',8,5)
g.kn(B,A,'16',7).kn(A,C,'10',7).kn(A,I,'x',5,MAV,t=.42).kn(B,C,'14',-9)
ekle('I, ABC üçgeninin iç teğet çemberinin merkezidir ve m(BAC) = 60°’dir.',g,'|AI| = x kaç birimdir?',dist(A,I),'4√3',['5', '6', '4√2', '3√5'],
 'A’dan teğet parçası u − a = 20 − 14 = 6; x = 6 / cos 30° = 4√3')

# ===== 19 S kagit katlama =====
A,B,C=ucgen(9,9,9);Q_=(3,0);P=ara(A,B,21/5/9);Qq=ara(A,C,21/4/9);yakin(dist(P,A),dist(P,Q_));yakin(dist(Qq,A),dist(Qq,Q_))
g=G([A,B,C],W-70,Hh+34).poly([P,B,C,Qq],'#fff4e6').poly([P,Q_,Qq],'#fbd9b5',Y)
kesik(g,A,P);kesik(g,A,Qq);g.ln(P,Q_,MAV,2.4)
koseler(g,A,B,C).ad(Q_,'D',0,11).ad(P,'E',-10,-4).ad(Qq,'F',10,-4)
g.kn(B,Q_,'3 cm',-8).kn(Q_,C,'6 cm',-8).kn(P,Q_,'x',6,MAV,t=.55)
ekle('Eşkenar üçgen biçimli kâğıt, A köşesi [BC] üzerindeki D’ye gelecek biçimde [EF] boyunca katlanıyor.',g,'|ED| = x kaç santimetredir?',dist(P,Q_),'21/5',['18/5', '9/2', '24/5', '5'],
 '|BE| = 9 − x; x² = (9 − x)² + 9 − 3(9 − x) → 15x = 63 → x = 21/5',' cm',True)

# ===== 20 aciortay, uc kenar =====
A,B,C=ucgen(5,4,6);P=(3,0);yakin(aci(A,B,P),aci(A,P,C))
g=G([A,B,C],W-30,Hh+10).poly([A,B,C]).ln(A,P,MAV,2.2);koseler(g,A,B,C).ad(P,'D',0,11)
g.yay(A,B,P,1,17,TUR).yay(A,P,C,1,21,TUR)
g.kn(B,A,'6',7).kn(A,C,'4',7).kn(P,A,'x',5,MAV,t=.4);olc(g,B,C,'5',-24)
ekle('ABC üçgeninde [AD] açıortaydır.',g,'|AD| = x kaç birimdir?',dist(A,P),'3√2',['3', '√15', '4', '2√5'],
 '|BD| = 3, |DC| = 2; cos B = (36 + 25 − 16) / 60 = 3/4; x² = 36 + 9 − 27 = 18')

# ===== 21 aciortayin cevrel cemberi kestigi nokta =====
A,B,C=ucgen(7,3,5);O,R=dism(A,B,C);mv=lambda p:(p[0]-O[0],p[1]-O[1]);A,B,C=mv(A),mv(B),mv(C);I,_=icm(A,B,C)
u=(I[0]-A[0],I[1]-A[1]);k=-2*(A[0]*u[0]+A[1]*u[1])/(u[0]**2+u[1]**2);E=(A[0]+k*u[0],A[1]+k*u[1])
yakin(math.hypot(*E),R);yakin(aci(A,B,C),120);yakin(aci(A,B,E),60);yakin(dist(B,E),7);yakin(dist(B,C),7);yakin(25+dist(A,E)**2-5*dist(A,E),49)
g=G([],158,158,[((0,0),R)]);g.cem((0,0),R).poly([A,B,C]).ln(A,E,MAV,2.2);g.cad(A,'A').cad(B,'B').cad(C,'C').cad(E,'D')
g.yay(A,B,E,2,10,TUR).yay(A,E,C,2,10,TUR).kn(B,A,'5',6).kn(A,C,'3',9).kn(A,E,'x',6,MAV,t=.66)
ekle('m(BAC) = 120° ve A açısının açıortayı çevrel çemberi D’de kesiyor.',g,'|AD| = x kaç birimdir?',dist(A,E),'8',['6', '7', '9', '10'],
 '|BC| = 7, BCD eşkenar → |BD| = 7; ABD’de 49 = 25 + x² − 5x → x = 8')

# ===== 22 dis aciortay uzunlugu =====
A,B,C=ucgen(4*S(7),4,12);yakin(aci(A,B,C),60)
ub=((A[0]-B[0])/12,(A[1]-B[1])/12);uc=((C[0]-A[0])/4,(C[1]-A[1])/4);dv=(ub[0]+uc[0],ub[1]+uc[1])
E=kes(A,(A[0]+dv[0],A[1]+dv[1]),B,C);K=(A[0]+ub[0]*3.2,A[1]+ub[1]*3.2)
yakin(aci(A,K,E),aci(A,E,C));assert E[0]>C[0]
g=G([A,B,C,E,K],W,Hh+26).poly([A,B,C]).ln(C,E,Y,2).ln(A,E,MAV,2.2);kesik(g,A,K)
g.ad(A,'A',-11,-5).ad(B,'B',-10,7).ad(C,'C',0,12).ad(E,'E',9,7)
g.yay(A,K,E,1,15,TUR).yay(A,E,C,1,19,TUR).yay(A,B,C,1,10,MAV)
g.kn(B,A,'12',7).kn(A,C,'4',-7,t=.6).kn(A,E,'x',6,MAV);aet(g,A,B,C,'60°',10,MAV,10)
ekle('ABC üçgeninde m(BAC) = 60° ve [AE], A köşesindeki dış açının açıortayıdır.',g,'|AE| = x kaç birimdir?',dist(A,E),'6',['7', '8', '9', '6√3'],
 'Alan(ABE) = Alan(ACE) + Alan(ABC): ½·12x·sin 120° = ½·4x·sin 60° + ½·48·sin 60° → x = 6')

# ===== 23 kesen dogru ile kenarortay =====
A,B,C=(3.2,7),(0,0),(11,0);Dd=ara(A,B,4/6);E=ara(A,C,3/9);M=(5.5,0);P=kes(Dd,E,A,M)
v_=dist(A,P)/dist(P,M);yakin(v_,alan(A,Dd,E)/alan(M,Dd,E))
g=G([A,B,C],W-20,Hh+28).poly([A,B,C]).ln(Dd,E,TUR,2.2).ln(A,M,MAV,2.2);koseler(g,A,B,C).ad(M,'M',0,11).ad(Dd,'D',-11,-2).ad(E,'E',11,-3).nk(P).oto(P,'P')
g.kn(A,Dd,'4',-7).kn(Dd,B,'2',-7).kn(A,E,'3',7).kn(E,C,'6',7).cent(B,M).cent(M,C)
ekle('M, [BC] kenarının orta noktasıdır; [DE] ile [AM], P’de kesişiyor.',g,'|AP| / |PM| oranı kaçtır?',v_,'4/5',['1/2', '2/3', '3/5', '3/4'],
 'ABC = 18S: ADE = 4S, DBM = 3S, ECM = 6S, DME = 5S → AP/PM = ADE/DME = 4/5')

# ===== 24 S BHC cevrel yaricap =====
A,B,C=ucgen(7,5,8);yakin(aci(A,B,C),60);_,E,F,Hm=dikm(A,B,C);O2,R2=dism(B,Hm,C)
g=G([A,B,C],W-30,Hh+50).poly([A,B,C],'#dff3e8').ln(B,Hm,MAV,2.2).ln(Hm,C,MAV,2.2).ln(Hm,E,GRI,1.3,'4 3').ln(Hm,F,GRI,1.3,'4 3')
koseler(g,A,B,C).nk(Hm,MAV).dik(E,B,A,6).dik(F,C,B,6).oto(E,'E').oto(F,'F').oto(Hm,'H',MAV)
g.yay(A,B,C,1,11,TUR).kn(B,A,'8 m',7).kn(A,C,'5 m',7);aet(g,A,B,C,'60°',11)
ekle('Üçgen parkta yükseklik yollarının kesiştiği H’ye çeşme yapılmıştır. B, H ve C’den geçen dairesel bir koşu yolu çizilecektir.',g,'Koşu yolunun yarıçapı kaç metredir?',R2,'7√3/3',['7/2', '8√3/3', '7', '7√3'],
 '|BC|² = 64 + 25 − 40 → |BC| = 7; m(BHC) = 120°; 2R = 7 / sin 120° → R = 7√3/3',' m',True)

# ===== 25 C = 2A =====
A,B,C=ucgen(4,5,6);yakin(aci(C,A,B),2*aci(A,B,C))
g=G([A,B,C],W,Hh).poly([A,B,C]);koseler(g,A,B,C).yay(A,B,C,1,17,TUR,'α',30).yay(C,A,B,1,13,TUR,'2α',27)
g.kn(B,C,'4',-8).kn(B,A,'6',7).kn(A,C,'x',7)
ekle('ABC üçgeninde m(ACB) = 2 · m(BAC)’dir.',g,'|AC| = x kaç birimdir?',dist(A,C),'5',['7/2', '4', '9/2', '6'],
 '6 / sin 2α = 4 / sin α → cos α = 3/4; 16 = x² + 36 − 9x → x = 4 ya da 5; x = 4 ise α = 45° olur, çelişir → x = 5')

# ===== 26 diklik merkezinden BC =====
A,B,C=(-6,0),(0,6),(4,0);_,E,F,Hm=dikm(A,B,C);yakin(aci(Hm,B,C),135);yakin(dist(B,Hm),2);yakin(dist(Hm,E),4);yakin(E[0],0);yakin(E[1],0)
g=G([A,B,C],W-30,Hh+34).poly([A,B,C]).ln(B,Hm,TUR,2.2).ln(Hm,E,TUR,2.2).ln(Hm,C,GRI,1.6).ln(Hm,F,GRI,1.3,'4 3').ln(B,C,MAV,2.4)
g.ad(B,'B',0,-11).ad(A,'A',-10,7).ad(C,'C',10,7).ad(E,'E',0,11).dik(E,B,C,7).dik(F,C,A,7).nk(Hm,Y,3.2)
g.kn(B,Hm,'2',5).kn(Hm,E,'4',5).kn(B,C,'x',7,MAV,t=.74);g.yay(Hm,B,C,1,10,TUR)
hp,bp,cp_=g.m(Hm),g.m(B),g.m(C);yon=sum((q[0]-hp[0])/dist(hp,q)+(q[1]-hp[1])/dist(hp,q)*1j for q in(bp,cp_));yon/=abs(yon)
q0,q1=[(hp[0]+yon.real*k,hp[1]+yon.imag*k) for k in(10,48)];g.o+=ln(q0,q1,TUR,1);g.cz.append((q0,q1))
g.t((q1[0]+15,q1[1]),'135°',TUR,10.5);g.oto(F,'F').oto(Hm,'H')
ekle('H, ABC üçgeninin diklik merkezidir; [BE] yüksekliktir ve m(BHC) = 135°’dir.',g,'|BC| = x kaç birimdir?',dist(B,C),'2√13',['6', '2√10', '8', '2√17'],
 'm(A) = 45° → |AE| = |BE| = 6; m(EHC) = 45° → |EC| = |HE| = 4; x² = 36 + 16 → x = 2√13')

# ===== 27 S iki kare =====
A,B,C=ucgen(7,5,8);yakin(aci(A,B,C),60)
def dis(p,q,o):
    n=(-(q[1]-p[1]),q[0]-p[0])
    if (n[0]*(o[0]-p[0])+n[1]*(o[1]-p[1]))>0:n=(-n[0],-n[1])
    return (p[0]+n[0],p[1]+n[1]),(q[0]+n[0],q[1]+n[1])
E,E2=dis(A,B,C);F,F2=dis(A,C,B);yakin(dist(A,E),8);yakin(dist(A,F),5)
g=G([A,B,C,E,E2,F,F2],W-40,Hh+40).poly([A,E,E2,B],'#dff3e8').poly([A,F,F2,C],'#dff3e8').poly([A,B,C]).ln(E,F,MAV,2.4)
g.ad(A,'A',0,-12).ad(B,'B',-8,9).ad(C,'C',8,9).ad(E,'E',-6,-10).ad(F,'F',6,-10)
g.kn(B,A,'8 m',-8).kn(A,C,'5 m',-8).kn(B,C,'7 m',-9).kn(E,F,'x',7,MAV)
ekle('ABC üçgeni biçimli evin iki duvarı dışına şekildeki gibi kare bahçeler yapılıyor.',g,'E ile F köşeleri arasına çekilecek ışık teli |EF| = x kaç metredir?',dist(E,F),'√129',['√89', '12', '13', '14'],
 'cos A = (64 + 25 − 49)/80 = ½ → m(EAF) = 120°; x² = 64 + 25 + 40 = 129',' m',True)

# ===== 28 kirisler dortgeninde cos =====
def cevre_r(k):
    lo,hi=max(k)/2+1e-9,50
    for _ in range(200):
        m=(lo+hi)/2;s_=sum(2*math.asin(x/(2*m)) for x in k)
        if s_>2*math.pi:lo=m
        else:hi=m
    return lo
R=cevre_r([2,3,4,5]);acl=215;P4=[]
for x in(2,3,4,5):P4.append(nokta(R,acl));acl+=math.degrees(2*math.asin(x/(2*R)))
A,B,C,Dd=P4
for p,q,x in((A,B,2),(B,C,3),(C,Dd,4),(Dd,A,5)):yakin(dist(p,q),x)
cb=math.cos(rad(aci(B,A,C)))
g=G([],150,150,[((0,0),R)]);g.poly([A,B,C,Dd]).cem((0,0),R);g.cad(A,'A').cad(B,'B').cad(C,'C').cad(Dd,'D')
g.kn(A,B,'2',-10).kn(B,C,'3',9).kn(C,Dd,'4',-7).kn(Dd,A,'5',-7).yay(B,A,C,1,13,TUR)
ekle('Kenar uzunlukları şekilde verilen ABCD dörtgeni bir çemberin içine çizilmiştir.',g,'cos(ABC) kaçtır?',cb,'−7/13',['−11/13', '−9/13', '−8/13', '−5/7'],
 'm(D) = 180° − m(B): 13 − 12 cos B = 41 + 40 cos B → cos B = −7/13')

# ===== 29 uc kesen, ortadaki ucgen =====
A,B,C=(3.4,8),(0,0),(11,0);Dd=ara(B,C,1/3);E=ara(C,A,1/3);F=ara(A,B,1/3)
P1,P2,P3=kes(A,Dd,B,E),kes(B,E,C,F),kes(C,F,A,Dd);v_=42*alan(P1,P2,P3)/alan(A,B,C);yakin(v_,6)
g=G([A,B,C],W-20,Hh+42).poly([A,B,C],'#fff').dol([P1,P2,P3],DOLU).ln(A,Dd,MAV,1.8).ln(B,E,MAV,1.8).ln(C,F,MAV,1.8)
koseler(g,A,B,C).ad(Dd,'D',0,11).ad(E,'E',11,-5).ad(F,'F',-11,-5)
g.kn(B,Dd,'k',-8).kn(Dd,C,'2k',-8).kn(C,E,'m',-8).kn(E,A,'2m',-9).kn(A,F,'n',-8).kn(F,B,'2n',-9)
ekle('Alanı 42 birimkare olan ABC üçgeninde [AD], [BE] ve [CF] çizilmiştir.',g,'Üç doğru parçasının oluşturduğu boyalı üçgenin alanı kaç birimkaredir?',v_,'6',['7', '8', '9', '14'],
 '[AD] ∩ [BE] = P: AP : PD = 6 : 1 → Alan(ABP) = 42 · 1/3 · 6/7 = 12; boyalı = 42 − 3 · 12 = 6')

# ===== 30 iki ic teget cember =====
A,B,C=ucgen(16,13,11);P=(10,0);I1,r1=icm(A,B,P);I2,r2=icm(A,P,C);K,L=ayak(I1,A,P),ayak(I2,A,P);yakin(dist(K,L),3)
g=G([A,B,C],W,Hh+56).poly([A,B,C]).ln(A,P,Y,1.8).cem(I1,r1).cem(I2,r2).ln(K,L,MAV,3.4)
koseler(g,A,B,C).ad(P,'D',0,11).nk(K).nk(L).oto(K,'K').oto(L,'L').oto(ara(K,L,.5),'x',MAV,11,'Sans')
g.kn(B,A,'11',7).kn(A,C,'13',7).kn(B,P,'10',-8).kn(P,C,'6',-8)
ekle('ABD ve ADC üçgenlerinin iç teğet çemberleri [AD]’ye sırasıyla K ve L noktalarında teğettir.',g,'|KL| = x kaç birimdir?',dist(K,L),'3',['1', '3/2', '2', '5/2'],
 '|DK| = (|AD| + 10 − 11)/2, |DL| = (|AD| + 6 − 13)/2 → x = |DK| − |DL| = 3')

# ---------- sayfa ----------
assert len(SORU)==30 and len(SENARYO)==10,(len(SORU),SENARYO)
if G.hata:
    for h in G.hata:print(h)
    if '--zorla' not in sys.argv:sys.exit(f'{len(G.hata)} carpisma')
print(Counter(z[4] for z in SORU),''.join(z[4] for z in SORU))
KIRLAR=(25,28)
H=test_sayfa('Üçgenler','ayt-ucgenler-yeni-nesil-test',
 'Kosinüs ve sinüs&nbsp;• İç teğet çember&nbsp;• Alan&nbsp;• Açıortay uzunluğu&nbsp;• Yükseklikler&nbsp;• Alan&nbsp;oranı',SORU,kir=KIRLAR)
H=H.replace('TYT Geometri','AYT Geometri')
p=H.split('<div class="siklar">')
for i in range(1,len(p)):
    u=max(len(o) for o in SORU[i-1][3])
    k_=5 if u<=6 else 3 if u<=11 else 2
    p[i]=f'<div class="siklar" style="grid-template-columns:repeat({k_},1fr)">'+p[i]
H=p[0]+''.join(p[1:])
H=H.replace('</style></head>','.sik{white-space:nowrap}.siklar{column-gap:6px!important}</style></head>')
open(os.path.join(D,'test.html'),'w',encoding='utf-8').write(H)
