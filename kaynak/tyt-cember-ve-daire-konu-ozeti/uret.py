"""Çember ve Daire konu özeti üreticisi. Kullanım: python3 uret.py  ->  konu-ozeti.html"""
import os,sys,math
D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(D,'..','geo-akis'))
from sekil import *

ACIK=('#fde9d6','#e3ecff','#def3e7');PEMBE='#ffd9d9'
S=math.sqrt;dist=math.dist;PI=math.pi;O=(0,0)
# ---------- yardimcilar ----------
def pt(R,a,m=O):return (m[0]+R*math.cos(math.radians(a)),m[1]-R*math.sin(math.radians(a)))
def cem(R,m=O,f='none',k=Y,w=2.2):return f'<circle cx="{m[0]:.1f}" cy="{m[1]:.1f}" r="{R:.1f}" fill="{f}" stroke="{k}" stroke-width="{w}"/>'
def yay(R,a0,a1,k=CA,w=4,m=O):
    "a0'dan a1'e saat yonunun tersine"
    p,q=pt(R,a0,m),pt(R,a1,m)
    return f'<path d="M{p[0]:.1f} {p[1]:.1f} A{R} {R} 0 {int((a1-a0)%360>180)} 0 {q[0]:.1f} {q[1]:.1f}" fill="none" stroke="{k}" stroke-width="{w}"/>'
def dilim(R,a0,a1,f,m=O):
    p,q=pt(R,a0,m),pt(R,a1,m)
    return f'<path d="M{m[0]:.1f} {m[1]:.1f} L{p[0]:.1f} {p[1]:.1f} A{R} {R} 0 {int((a1-a0)%360>180)} 0 {q[0]:.1f} {q[1]:.1f} Z" fill="{f}"/>'
def kutuk(W,pts,ic,ust=6,alt=6):
    xs=[p[0] for p in pts];ys=[p[1] for p in pts];cx=(min(xs)+max(xs))/2;y0=min(ys)-ust
    return svg(round(cx-W/2,1),round(y0,1),W,round(max(ys)+alt-y0,1),ic)
def cb(W,R,ic,ust=14,alt=14):return kutuk(W,[(-R,-R),(R,R)],ic,ust,alt)
def aciz(v,p,q):
    a=(p[0]-v[0],p[1]-v[1]);b=(q[0]-v[0],q[1]-v[1])
    return math.degrees(math.acos(max(-1,min(1,(a[0]*b[0]+a[1]*b[1])/math.hypot(*a)/math.hypot(*b)))))
def aci(v,p,q,s,d,c_=CC,r=13,tc=KOY,z=11):
    "v kosesinde yay + aciortay uzerinde d uzakta yazi"
    L,M=dist(v,p),dist(v,q);u=((p[0]-v[0])/L+(q[0]-v[0])/M,(p[1]-v[1])/L+(q[1]-v[1])/M);n=math.hypot(*u)
    return arc(v,p,q,r,c_)+(tx(v[0]+u[0]/n*d,v[1]+u[1]/n*d,s,tc,z) if s else '')
def yn(p,q,s,d,t=.5,c_=KOY,z=11.5):
    "p->q uzerinde t noktasinda, gidis yonunun soluna d (eksi: sagina)"
    m=ara(p,q,t);L=dist(p,q);return tx(m[0]+(q[1]-p[1])/L*d,m[1]-(q[0]-p[0])/L*d,s,c_,z)
def hf(p,s,a,d=10):q=pt(d,a,p);return ko(q,s)
def tik(p,q,n=1,c_=KOY,t=.5):
    M=ara(p,q,t);L=dist(p,q);u=((q[0]-p[0])/L,(q[1]-p[1])/L);o=''
    for i in range(n):
        k=(i-(n-1)/2)*3.6;x,y=M[0]+u[0]*k,M[1]+u[1]*k
        o+=ln((x-u[1]*5,y+u[0]*5),(x+u[1]*5,y-u[0]*5),c_,1.6)
    return o
def kes(a,b,c_,d):
    x1,y1=a;x2,y2=b;x3,y3=c_;x4,y4=d
    t=((x1-x3)*(y3-y4)-(y1-y3)*(x3-x4))/((x1-x2)*(y3-y4)-(y1-y2)*(x3-x4));return ara(a,b,t)
def yz(s):return s.replace('class="y"','class="y" style="line-height:17px"')
def H1(t,s,y):return yz(hu(t,s,y))
def yan(a,b,g=6):return f'<div style="display:flex;gap:{g}px;align-items:center">{a}{b}</div>'
def dizi(ogeler,n):
    "tam genislikte sekil + formul sutunlari, altta tek cumle"
    s=''.join(f'<div class="dz"><b class="dt">{t}</b>{f}<div class="df">{m}</div></div>' for t,f,m in ogeler)
    return f'<div class="dizi" style="grid-template-columns:repeat({len(ogeler)},1fr)">{s}</div><div class="dn">{n}</div>'

# ---------- 1. Kiris ve merkez ----------
R=56;A,B=pt(R,215),pt(R,325);C_,E=pt(R,35),pt(R,145)
H,K_=ara(A,B,.5),ara(C_,E,.5)
assert abs(dist(A,B)-dist(C_,E))<1e-6 and abs(dist(O,H)-dist(O,K_))<1e-6
o=cem(R,f=ACIK[0])+ln(A,B,CA,2.4)+ln(C_,E,CA,2.4)+ln(O,H,CB,2)+ln(O,K_,CB,2)+da(H,O,B,8)+da(K_,O,C_,8)
o+=tik(A,H)+tik(H,B)+tik(E,K_)+tik(K_,C_)+tik(O,H,2)+tik(O,K_,2)+ln(O,A,Y,1.6)+nk(O)
o+=tx(12,0,'O',KOY,11.5,'Serif')+hf(A,'A',215)+hf(B,'B',325)+hf(C_,'C',35)+hf(E,'D',145)+tx(H[0],H[1]+12,'H',KOY,11.5,'Serif')
o+=yn(O,A,'r',-10,.55,z=13)+tx(13,H[1]*.74,'d',CB,13)+tx((A[0]+H[0])/2,H[1]+14,'k',CA,13)
f1=cb(230,R,o,13,13)
# ornek 1: r=10, d=6
u=5.0;R=10*u;d=6*u;A,B=(-8*u,d),(8*u,d);H=(0,d)
assert abs(dist(O,B)-R)<1e-6 and S(10**2-6**2)*2==16
o=cem(R)+ln(A,B,CA,2.2)+ln(O,H,CB,1.8)+ln(O,B,Y,1.6)+da(H,O,B,7)+nk(O)+tx(-10,-4,'O',KOY,11.5,'Serif')+hf(A,'A',215)+hf(B,'B',325)
o+=tx(-9,d/2,'6',CB)+yn(O,B,'10',10,.5)+tx(0,d+13,'x',CA,14)
o11=cb(216,R,o,8,12)
# ornek 2: r=13, paralel kirisler 10 ve 24, merkezin iki yaninda
u=3.85;R=13*u;A,B=(-5*u,-12*u),(5*u,-12*u);C_,E=(-12*u,5*u),(12*u,5*u)
for p in(A,B,C_,E):assert abs(dist(O,p)-R)<1e-6
assert S(13**2-5**2)+S(13**2-12**2)==17
o=cem(R)+ln(A,B,CA,2.2)+ln(C_,E,CA,2.2)+ln((0,-12*u),(0,5*u),CB,1.8,'5 3')+da((0,-12*u),O,B,6)+da((0,5*u),O,E,6)+ln(O,B,Y,1.4)+nk(O)
o+=tx(-9,0,'O',KOY,11.5,'Serif')+tx(0,-12*u-10,'10',CA)+tx(-18,5*u+10,'24',CA)+yn(O,B,'13',-10,.45)+tx(-10,-30,'x',CB,14)
o12=cb(216,R,o,12,8)
def h1(d_):
    R=30;A,B=pt(R,217),pt(R,323);H=ara(A,B,.5);u_=CB if d_ else KIR
    o=cem(R,w=1.8)+ln(A,B,Y,1.6)+ln(O,H,Y,1.4)+ln(O,B,Y,1.4)+da(H,O,B,5)+nk(O)
    o+=ln(H if d_ else A,B,u_,3)
    return cb(84,R,o,5,5)
B1=kutu(1,'Kiriş ve Merkez',ustu(f1,'Merkezden inen dikme kirişi ortalar',c('r² = d² + k²',0)+'<br>|AH| = |HB|','Eşit kirişler merkeze <b>eşit uzaklıkta</b>;<br>en uzun kiriş <b>çaptır</b>.'),
 H1('Örnek 1: x kaç birim?',o11,'10² = 6² + (x / 2)²<br>x = 16')+H1('Örnek 2: [AB] // [CD], x = ?',o12.replace('</svg>',hf(A,'A',120,9)+hf(B,'B',60,9)+hf(C_,'C',200,9)+hf(E,'D',-20,9)+'</svg>'),'13² − 5² = 12² , 13² − 12² = 5²<br>x = 12 + 5 = 17')
 +ht((h1(0),h1(1)),'Dik üçgende<br>kirişin tamamı','Dik üçgende<br>kirişin <b>yarısı</b>'))

# ---------- 2. Merkez ve cevre aci ----------
R=52;A,B,C_,E=pt(R,220),pt(R,320),pt(R,112),pt(R,58)
assert abs(aciz(O,A,B)-100)<1e-6 and abs(aciz(C_,A,B)-50)<1e-6 and abs(aciz(E,A,B)-50)<1e-6
o=cem(R,f=ACIK[0])+yay(R,220,320)+aci(O,A,B,'2α',24,CB,13,z=12)+aci(C_,A,B,'α',25,CC,15,z=12)+aci(E,A,B,'α',25,CC,15,z=12)
o+=ln(O,A,CB,1.8)+ln(O,B,CB,1.8)+ln(C_,A,Y,1.6)+ln(C_,B,Y,1.6)+ln(E,A,Y,1.6)+ln(E,B,Y,1.6)+nk(O)
o+=tx(9.5,0,'O',KOY,10.5,'Serif')+hf(A,'A',220)+hf(B,'B',320)+hf(C_,'C',112)+hf(E,'D',58)+tx(0,R+11,'2α',CA,12)
g1=cb(150,R,o,14,18)
R2=44;A,B,C_=pt(R2,180),pt(R2,0),pt(R2,65)
assert abs(aciz(C_,A,B)-90)<1e-6
o=cem(R2,f=ACIK[1])+ln(A,B,CA,2.2)+ln(A,C_,Y,1.6)+ln(B,C_,Y,1.6)+da(C_,A,B,9)+nk(O)+tx(0,11,'O',KOY,11.5,'Serif')+hf(A,'A',180)+hf(B,'B',0)+hf(C_,'C',65)
g2=cb(128,R2,o,16,8)
f2=yan(g1,g2,2)
# ornek 1
R=46;A,B,C_=pt(R,205),pt(R,335),pt(R,80)
assert abs(aciz(O,A,B)-130)<1e-6 and abs(aciz(C_,A,B)-65)<1e-6
o=cem(R)+aci(O,A,B,'130°',23,CB,9)+aci(C_,A,B,'x',28,CC,14,CA,14)+ln(O,A,Y,1.6)+ln(O,B,Y,1.6)+ln(C_,A,Y,1.6)+ln(C_,B,Y,1.6)+nk(O)+tx(-11,-1,'O',KOY,11.5,'Serif')+hf(A,'A',205)+hf(B,'B',335)+hf(C_,'C',80)
o21=cb(216,R,o,14,6)
# ornek 2: AB cap, CAB=38, D alt yayda
R=47;A,B,C_,E=pt(R,180),pt(R,0),pt(R,76),pt(R,270)
assert abs(aciz(A,C_,B)-38)<1e-6 and abs(aciz(E,A,C_)-52)<1e-6 and 90-38==52
o=cem(R)+aci(A,C_,B,'38°',29,CB,15)+aci(E,A,C_,'x',22,CC,11,CA,13)+ln(A,B,Y,1.8)+ln(A,C_,Y,1.6)+ln(B,C_,Y,1.6)+ln(E,A,Y,1.6)+ln(E,C_,Y,1.6)+nk(O)
o+=tx(-9,10,'O',KOY,11.5,'Serif')+hf(A,'A',180)+hf(B,'B',0)+hf(C_,'C',76)+hf(E,'D',270,11)
o22=cb(216,R,o,14,16)
def h2(d_):
    R=29;A,B,P=pt(R,225),pt(R,315),pt(R,90)
    v=P if d_ else O
    o=cem(R,w=1.8)+yay(R,225,315,CA,3)+ln(v,A,CB if d_ else KIR,1.8)+ln(v,B,CB if d_ else KIR,1.8)+nk(O)
    return cb(84,R,o,5,5)
B2=kutu(2,'Merkez ve Çevre Açı',ustu(f2,'Çevre açı, yayın yarısıdır',c('Merkez açı = yay',0)+'<br>Çevre açı = yay / 2','Aynı yayı gören çevre açılar <b>eşit</b>,<br>çapı gören çevre açı <b>90°</b>.'),
 H1('Örnek 1: x kaç derece?',o21,'x = 130° / 2<br>x = 65°')+H1('Örnek 2: [AB] çap, x = ?',o22,'m(ACB) = 90° '+OK+' m(ABC) = 52°<br>Aynı yay: x = 52°')
 +ht((h2(0),h2(1)),'Merkez açı<br>= yay / 2','Yarıya inen<br><b>çevre açı</b>'))

# ---------- 3. Diger acilar ----------
R=44
def tk(o):return cb(160,R,o,15,15)
# teget-kiris
T,B,C_=pt(R,270),pt(R,30),pt(R,140);L_,Rg=(-58,R),(62,R)
assert abs(aciz(T,Rg,B)-60)<1e-6 and abs(aciz(C_,T,B)-60)<1e-6
o=cem(R)+yay(R,270,30)+aci(T,Rg,B,'α',24,CC,14,z=13)+aci(C_,T,B,'α',24,CC,14,z=13)+ln(L_,Rg,Y,2)+ln(T,B,Y,1.6)+ln(C_,T,Y,1.4)+ln(C_,B,Y,1.4)+hf(T,'T',270,11)
s1=cb(160,R,o,15,20)
# ic aci
A,C_,B,E=pt(R,140),pt(R,220),pt(R,-10),pt(R,60);P=kes(A,B,C_,E)
x_,y_=(220-140),(60+10);assert abs(aciz(P,A,C_)-(x_+y_)/2)<1e-6
o=cem(R)+yay(R,140,220)+yay(R,-10,60,CB)+aci(P,E,B,'α',20,CC,11,z=13)+ln(A,B,Y,1.6)+ln(C_,E,Y,1.6)+nk(P)+tx(*pt(R+10,180),'x',CA,13)+tx(*pt(R+10,25),'y',CB,13)
s2=tk(o)
# dis aci
P=(-92,0)
def ikinci(P,A,R):
    u=((A[0]-P[0])/dist(P,A),(A[1]-P[1])/dist(P,A));t=-(P[0]*u[0]+P[1]*u[1]);h=S(R*R-(P[0]**2+P[1]**2-t*t))
    return (P[0]+u[0]*(t-h),P[1]+u[1]*(t-h)),(P[0]+u[0]*(t+h),P[1]+u[1]*(t+h))
def der(p):return math.degrees(math.atan2(-p[1],p[0]))%360
B,E_=pt(R,35),pt(R,-35);A=ikinci(P,B,R)[0];C_=ikinci(P,E_,R)[0]
yak,uzak=der(C_)-der(A),70
assert abs(aciz(P,B,E_)-(uzak-yak)/2)<1e-6
o=cem(R)+yay(R,-35,35)+yay(R,der(A),der(C_),CB)+aci(P,B,E_,'',0,CC,22)+tx(P[0]+31,0,'α',KOY,13)+ln(P,B,Y,1.6)+ln(P,E_,Y,1.6)+tx(R+10,0,'x',CA,13)+tx(-R+10,0,'y',CB,13)+hf(P,'P',180)
s3=kutuk(174,[(-104,-R),(62,R)],o,15,15)
# kirisler dortgeni
Q=[pt(R,a) for a in(140,225,320,55)];A,B,C_,E=Q
assert abs(aciz(A,B,E)+aciz(C_,B,E)-180)<1e-6
o=cem(R)+aci(A,B,E,'α',23,CC,13,z=13)+aci(C_,B,E,'β',24,CB,13,z=13)+cok(Q,'none',Y,1.6)
for p,s,a in zip(Q,'ABCD',(140,225,320,55)):o+=hf(p,s,a)
s4=tk(o)
top3=dizi([('Teğet – kiriş açı',s1,c('α = yay / 2',0)),('İç açı',s2,c('α = (x + y) / 2',0)),('Dış açı',s3,c('α = (x − y) / 2',0)),('Kirişler dörtgeni',s4,c('α + β = 180°',0))],
 'Aranan açıyı önce <b>gördüğü yaylara</b> bağla.')
# ornek 1: dis aci, yaylar 110 ve 40
R=48;B,E_=pt(R,55),pt(R,-55)
P=(R*math.cos(math.radians(55))-R*math.sin(math.radians(55))/math.tan(math.radians(17.5)),0)
A=ikinci(P,B,R)[0];C_=ikinci(P,E_,R)[0]
assert abs(aciz(P,B,E_)-35)<1e-6 and abs(der(C_)-der(A)-40)<1e-6
o=cem(R)+yay(R,-55,55)+yay(R,der(A),der(C_),CB)+aci(P,B,E_,'',0,CC,20)+tx(P[0]+33,0,'x',CA,14)+ln(P,B,Y,1.6)+ln(P,E_,Y,1.6)+tx(R+19,0,'110°',CA)+tx(-R+17,0,'40°',CB)+hf(P,'P',180)
o31=kutuk(216,[(P[0],-R),(R+32,R)],o,8,8)
# ornek 2: kirisler dortgeni
x=50;assert (2*x+10)+(x+20)==180
def dortgen2(A_,B_,R,ab):
    # A = (BC+CD)/2 , B = (CD+DA)/2
    cd=ab+2*A_+2*B_-360;bc=2*A_-cd;da_=2*B_-cd;assert abs(ab+bc+cd+da_-360)<1e-9 and min(bc,cd,da_)>30
    a=[150,150+ab,150+ab+bc,150+ab+bc+cd];return [pt(R,v) for v in a],a
Q,ang=dortgen2(110,85,66,80);A,B,C_,E=Q
assert abs(aciz(A,B,E)-110)<1e-6 and abs(aciz(C_,B,E)-70)<1e-6
o=cem(66)+aci(A,B,E,'2x + 10°',34,CC,11,z=10.5)+aci(C_,B,E,'x + 20°',37,CB,12,z=10.5)+cok(Q,'none',Y,1.6)
for p,s,a in zip(Q,'ABCD',ang):o+=hf(p,s,a)
o32=cb(216,66,o,15,15)
def h3(d_):
    R=29
    Q=[pt(R,135),pt(R,225),pt(R,315),pt(R,40)] if d_ else [O,pt(R,200),pt(R,280),pt(R,350)]
    A,B,C_,E=Q;k=CB if d_ else KIR
    o=cem(R,w=1.8)+cok(Q,'none',Y,1.5)+''.join(f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="3.5" fill="{k}"/>' for p in(A,C_))
    if not d_:o+=tx(-3,-10,'O',KOY,10.5,'Serif')
    return cb(84,R,o,6,6)
B3=kutu(3,'Diğer Açılar',top3,
 H1('Örnek 1: x kaç derece?',o31,'x = (110° − 40°) / 2<br>x = 35°')+H1('Örnek 2: x kaç derece?',o32,'(2x + 10°) + (x + 20°) = 180°<br>x = 50°')
 +ht((h3(0),h3(1)),'Köşe merkezde:<br>toplam 180°','Dört köşe de<br><b>çemberde</b>'))

# ---------- 4. Teget ----------
R=40;P=(-90,0);th=math.degrees(math.acos(R/90))
A,B=pt(R,180-th),pt(R,180+th)
assert abs(aciz(A,O,P)-90)<1e-6 and abs(dist(P,A)-dist(P,B))<1e-6
o=cem(R,f=ACIK[0])+ln(P,A,CA,2.2)+ln(P,B,CA,2.2)+ln(O,A,CB,1.8)+ln(O,B,CB,1.8)+da(A,O,P,7)+da(B,O,P,7)+tik(P,A)+tik(P,B)+nk(O)
o+=tx(12,0,'O',KOY,11.5,'Serif')+hf(P,'P',180)+hf(A,'A',100,11)+hf(B,'B',260,11)+yn(O,A,'r',-9,.5,CB,13)
g1=kutuk(152,[(-100,-R),(R,R)],o,16,16)
def tegetsel(ts,u):
    lo,hi=.01,100
    for _ in range(80):
        r=(lo+hi)/2
        if sum(math.atan(r/t) for t in ts)>PI:hi=r
        else:lo=r
    f=0;V=[];M=[]
    for i,t in enumerate(ts):
        if i:f+=math.atan(ts[i-1]/r)+math.atan(t/r)
        V.append((f,S(r*r+t*t)))
    # AB kenari altta
    f0=-PI/2-math.atan(ts[0]/r)
    V=[(d*u*math.cos(f0+a),-d*u*math.sin(f0+a)) for a,d in V]
    for i in range(4):assert abs(dist(V[i],V[(i+1)%4])-(ts[i]+ts[(i+1)%4])*u)<1e-5
    return V,r*u
Q,r=tegetsel([6,7,4,5],7.4)
o=cok(Q,ACIK[1])+cem(r,f='#fff',w=1.8)+nk(O)+ln(O,(0,r),CB,1.8)+da((0,r),O,Q[1],6)+tx(9,r*.5,'r',CB,13)
for i,s in enumerate('abcd'):
    p,q=Q[i],Q[(i+1)%4];m=ara(p,q,.5);L=dist(O,m);o+=tx(m[0]+m[0]/L*11,m[1]+m[1]/L*11,s,KOY,13)
g2=kutuk(150,Q,o,18,18)
f4=yan(g1,g2,2)
# ornek 1: r=5, PO=13
u=6.4;R=5*u;P=(-13*u,0);A=(-25/13*u,-60/13*u)
assert abs(dist(O,A)-R)<1e-6 and abs(dist(P,A)-12*u)<1e-6 and abs(aciz(A,O,P)-90)<1e-6
o=cem(R)+ln(P,A,CA,2)+ln(O,A,Y,1.6)+ln(P,O,Y,1.6)+da(A,O,P,7)+nk(O,A)+tx(10,0,'O',KOY,11.5,'Serif')+hf(P,'P',180)+hf(A,'A',100,11)
o+=yn(P,A,'x',10,.5,CA,14)+yn(O,A,'5',-9,.55)+tx(-7.5*u,11,'13',KOY)
o41=kutuk(216,[(P[0]-12,-R),(R,R)],o,14,12)
# ornek 2: tegetler dortgeni AB=9 BC=12 CD=11 DA=x=8
Q,r=tegetsel([3,6,6,5],9.2);assert 9+11==12+8
o=cok(Q)+cem(r,w=1.6)
for i,s in enumerate(['9','12','11','x']):
    p,q=Q[i],Q[(i+1)%4];m=ara(p,q,.5);L=dist(O,m);o+=tx(m[0]+m[0]/L*12,m[1]+m[1]/L*12,s,KOY if s!='x' else CA,11.5 if s!='x' else 14)
o42=kutuk(216,Q,o,18,18)
def h4(d_):
    Q,r=tegetsel([5,8,4,6],2.9 )
    o=cok(Q)+cem(r,w=1.4)
    for i,k in enumerate((CB,KIR,CB,KIR) if d_ else (KIR,KIR,'#e8640c','#e8640c')):
        o+=ln(Q[i],Q[(i+1)%4],k if not d_ else (CB if i%2==0 else CA),3.2)
    for i,s in enumerate('abcd'):
        p,q=Q[i],Q[(i+1)%4];m=ara(p,q,.5);L=dist(O,m);o+=tx(m[0]+m[0]/L*9,m[1]+m[1]/L*9,s,KOY,11)
    return kutuk(86,Q,o,14,14)
B4=kutu(4,'Teğet',ustu(f4,'Yarıçap, teğete değme noktasında dik',c('|PA| = |PB|',0)+'<br>a + c = b + d<br>Alan = u · r','Alan bağıntısında<br><b>u</b> yarı çevredir.'),
 H1('Örnek 1: [PA teğet, x = ?',o41,'x² + 5² = 13²<br>x = 12')+H1('Örnek 2: x kaç birim?',o42,'9 + 11 = 12 + x<br>x = 8')
 +ht((h4(0),h4(1)),'a + b =<br>c + d','<b>Karşılıklı</b>:<br>a + c = b + d'))

# ---------- 5. Cemberde uzunluk ----------
def kiris(R,u,P,p,q,isaret=1):
    "P'den gecen, parcalari p (A tarafi) q (B tarafi) olan kiris"
    d=math.hypot(*P)/u;assert abs(R*R-d*d-p*q)<1e-9
    f=math.atan2(P[1],P[0])+isaret*math.acos(((q-p)/2)/d)
    # P'nin kiris uzerindeki izdusumu: orta nokta yonu A'ya dogru
    e=(math.cos(f),math.sin(f));A=(P[0]+e[0]*p*u,P[1]+e[1]*p*u);B=(P[0]-e[0]*q*u,P[1]-e[1]*q*u)
    for X in(A,B):assert abs(math.hypot(*X)-R*u)<1e-6
    return A,B
def kesen(R,u,d,p,q,isaret):
    "disaridaki P=(-d,0)'dan; yakin A (|PA|=p), uzak B (|PB|=q)"
    P=(-d*u,0);f=isaret*math.acos((p+q)/2/d);e=(math.cos(f),-math.sin(f))
    A=(P[0]+e[0]*p*u,e[1]*p*u);B=(P[0]+e[0]*q*u,e[1]*q*u)
    for X in(A,B):assert abs(math.hypot(*X)-R*u)<1e-6
    return P,A,B
def ciftk(R,u,d,a,b,harf=True,dA=None):
    P,A,B=kesen(R,u,d,a[0],a[1],1);_,C_,E=kesen(R,u,d,b[0],b[1],-1)
    o=cem(R*u)+ln(P,B,CA,1.8)+ln(P,E,CB,1.8)+nk(P,A,B,C_,E)
    if harf:o+=hf(P,'P',180)+hf(A,'A',115,11)+hf(B,'B',der(B))+hf(C_,'C',245,11)+hf(E,'D',der(E) if dA is None else dA)
    return o,P,A,B,C_,E
# genel kiris
R=44;A,C_,B,E=pt(R,160),pt(R,225),pt(R,-10),pt(R,65);P=kes(A,B,C_,E)
assert abs(dist(P,A)*dist(P,B)-dist(P,C_)*dist(P,E))<1e-6
o=cem(R)+ln(A,B,CA,1.8)+ln(C_,E,CB,1.8)+nk(P,A,B,C_,E)+hf(A,'A',160)+hf(B,'B',-10)+hf(C_,'C',225)+hf(E,'D',65)+tx(P[0]+2,P[1]+13,'P',KOY,11.5,'Serif')
s1=cb(225,R,o,15,15)
o,*_=ciftk(4,11,S(40),(3,8),(4,6));s2=kutuk(225,[(-S(40)*11-12,-56),(56,52)],o,7,7)
u=11;R=4;d=S(52);P,A,B=kesen(R,u,d,4,9,1)
T=pt(R*u,180+math.degrees(math.acos(R/d)))
assert abs(dist(P,T)**2-dist(P,A)*dist(P,B))<1e-6 and abs(aciz(T,O,P)-90)<1e-6
o=cem(R*u)+ln(P,B,CA,1.8)+ln(P,T,CB,1.8)+nk(P,A,B,T)+hf(P,'P',180)+hf(A,'A',115,11)+hf(B,'B',der(B))+hf(T,'T',255,11)
s3=kutuk(225,[(P[0]-12,-56),(56,52)],o,7,13)
top5=dizi([('İki kiriş',s1,c('|PA| · |PB| = |PC| · |PD|',0)),('İki kesen',s2,c('|PA| · |PB| = |PC| · |PD|',0)),('Teğet ve kesen',s3,c('|PT|² = |PA| · |PB|',0))],
 'Her uzunluğu <b>P noktasından başlat</b>.')
# ornek 1: kirisler 3,8 ve 4,x=6
u=10;R=6;P=(0,S(12)*u)
A,B=kiris(R,u,P,3,8,1);C_,E=kiris(R,u,P,4,6,-1)
assert 3*8==4*6
o=cem(R*u)+ln(A,B,Y,1.6)+ln(C_,E,Y,1.6)+nk(P)
def koy(P,X,s,isr,c_=KOY,z=11.5,t=.5):return yn(P,X,s,10*isr,t,c_,z)
o_e=[(A,'3'),(B,'8'),(C_,'4'),(E,'x')]
for X,s in o_e:
    cands=[]
    for isr in(1,-1):
        m=ara(P,X,.6);L=dist(P,X);q=(m[0]+(X[1]-P[1])/L*10*isr,m[1]-(X[0]-P[0])/L*10*isr)
        md=99
        for Y_ in(A,B,C_,E):
            if Y_!=X:
                for i in range(2,21):md=min(md,dist(q,ara(P,Y_,i/20)))
        cands.append((md,isr))
    isr=max(cands)[1]
    o+=koy(P,X,s,isr,CA if s=='x' else KOY,14 if s=='x' else 11.5)
o+=hf(A,'A',der(A))+hf(B,'B',der(B))+hf(C_,'C',der(C_))+hf(E,'D',der(E))
o51=cb(216,R*u,o,15,15)
# ornek 2: teget 6
u=10.5;R=5;d=S(61);P,A,B=kesen(R,u,d,4,9,1);T=pt(R*u,180+math.degrees(math.acos(R/d)))
assert abs(dist(P,T)-6*u)<1e-6 and 4*9==6**2
o=cem(R*u)+ln(P,B,Y,1.6)+ln(P,T,CA,2)+nk(P,A,B,T)+hf(P,'P',180)+hf(A,'A',115,11)+hf(B,'B',der(B))+hf(T,'T',255,11)
o+=yn(P,A,'4',10,.55)+yn(A,B,'5',10,.5)+yn(P,T,'x',-11,.5,CA,14)
o52=kutuk(216,[(P[0]-12,-R*u),(R*u+12,R*u)],o,20,17)
def h5(d_):
    R=29;A,C_,B,E=pt(R,160),pt(R,220),pt(R,-15),pt(R,70);P=kes(A,B,C_,E)
    o=cem(R,w=1.8)+ln(A,P,CB if d_ else KIR,2.4)+ln(P,B,CB if d_ else KIR,2.4)+ln(C_,E,Y,1.5)+nk(P)+tx(P[0]+3,P[1]+10,'P',KOY,10.5,'Serif')+hf(A,'A',160,8)+hf(B,'B',-15,8)+hf(C_,'C',220,8)+hf(E,'D',70,8)
    return cb(92,R,o,11,11)
B5=kutu(5,'Çemberde Uzunluk',top5,
 H1('Örnek 1: x kaç birim?',o51,'3 · 8 = 4 · x<br>x = 6')+H1('Örnek 2: [PT teğet, x = ?',o52,'x² = 4 · (4 + 5)<br>x = 6')
 +ht((h5(0),h5(1)),'|PA| + |PB|<br>= |PC| + |PD|','|PA| <b>·</b> |PB|<br>= |PC| <b>·</b> |PD|'))

# ---------- 6. Cevre ve yay ----------
R=58
o=cem(R,f=ACIK[0])+yay(R,20,100,CA,5)+ln(O,pt(R,20),Y,1.8)+ln(O,pt(R,100),Y,1.8)+aci(O,pt(R,20),pt(R,100),'α',26,CC,15,z=13)+nk(O)+tx(-10,6,'O',KOY,11.5,'Serif')
o+=tx(*pt(R+12,60),'l',CA,14)+yn(O,pt(R,20),'r',-10,.6,z=13)
g1=cb(150,R,o,18,8)
def teker(x,r):
    o=cem(r,(x,-r),ACIK[1],Y,3)+nk((x,-r))+ln((x,-r),(x,0),CB,1.8)
    for a in(30,150):o+=ln((x,-r),pt(r,a,(x,-r)),GR,1.2)
    return o
r=24;Lk=2*PI*r
o=yer(-r-4,Lk+r+4)+teker(0,r)+teker(Lk,r).replace(f'stroke="{Y}" stroke-width="3"',f'stroke="{GR}" stroke-width="2" stroke-dasharray="5 3"')+dim((0,14),(Lk,14),'2πr',-11,12)+tx(9,-10,'r',CB,13)
g2=kutuk(212,[(-r,-2*r),(Lk+r,0)],o,8,32)
f6=yan(g1,g2,4)
R=54;A,B=pt(R,50),pt(R,130)
o=cem(R)+yay(R,50,130)+ln(O,A,Y,1.6)+ln(O,B,Y,1.6)+aci(O,A,B,'80°',27,CC,14)+nk(O)+tx(0,11,'O',KOY,11.5,'Serif')+hf(A,'A',50)+hf(B,'B',130)+yn(O,A,'9',-9,.55)+tx(0,-R-11,'x',CA,14)
assert abs(2*9*80/360-4)<1e-9
o61=cb(216,R,o,20,8)
r=24;Lk=150
o=yer(-r-4,Lk+r+4)+teker(0,r)+teker(Lk,r)+ln((0,-r),pt(r,0,(0,-r)),CB,0)+tx(-9,-10,'30',CB,10.5)+dim((0,14),(Lk,14),'5 tur = x',-11,11.5)
assert 2*3*30*5==900
o62=kutuk(216,[(-r,-2*r),(Lk+r,0)],o,30,32)
def h6(d_):
    r=15;x=-30
    o=yer(-48,48,0)+cem(r,(x+2,-r),'none',Y,1.8)+nk((x+2,-r))
    if d_:o+=yay(r,0,359.9,CB,3.5,(x+2,-r))+tx(20,-r,'2πr',CB,12)
    else:o+=ln((x+2,-r),(x+2+r,-r),KIR,3)+tx(20,-r,'r',KIR,13)
    return svg(-48,-36,96,44,o)
B6=kutu(6,'Çevre ve Yay',ustu(f6,'Bir turda alınan yol = çevre',c('Çevre = 2πr',0)+'<br>l = 2πr · α / 360°','Yay uzunluğu, çemberin<br><b>α / 360°</b> kadarıdır.'),
 H1('Örnek 1: |AB yayı| = x = ?',o61,'x = 2π · 9 · 80 / 360<br>x = 4π')+H1('Örnek 2: r = 30 cm, π = 3, x = ?',o62,'x = 5 · 2 · 3 · 30<br>x = 900 cm')
 +ht((h6(0),h6(1)),'Tur sayısı<br>= yol / r','Tur sayısı<br>= yol / <b>2πr</b>'))

# ---------- 7. Alan ----------
R=44
o=cem(R,f='none')+dilim(R,20,110,ACIK[0])+cem(R)+ln(O,pt(R,20),Y,1.8)+ln(O,pt(R,110),Y,1.8)+yay(R,20,110)+aci(O,pt(R,20),pt(R,110),'α',23,CC,13,z=13)+nk(O)+yn(O,pt(R,20),'r',-10,.6,z=13)+tx(*pt(R+11,65),'l',CA,14)
s1=cb(225,R,o,18,6)
o=cem(R,f=ACIK[0])+cem(24,f='#fff')+nk(O)+ln(O,pt(R,35),CA,1.8)+ln(O,pt(24,215),CB,1.8)+tx(*pt(34,54),'R',CA,13)+tx(1,11,'r',CB,13)
s2=cb(225,R,o,18,6)
A,B=pt(R,20),pt(R,110)
def parca(R,a0,a1,f):
    p,q=pt(R,a0),pt(R,a1);return f'<path d="M{p[0]:.1f} {p[1]:.1f} A{R} {R} 0 0 0 {q[0]:.1f} {q[1]:.1f} Z" fill="{f}" stroke="{Y}" stroke-width="1.6"/>'
o=cem(R)+parca(R,20,110,'#f9c08a')+ln(O,A,Y,1.6,'5 3')+ln(O,B,Y,1.6,'5 3')+nk(O)+tx(-9,5,'O',KOY,11.5,'Serif')+hf(A,'A',20)+hf(B,'B',110)
s3=cb(225,R,o,18,6)
top7=dizi([('Daire dilimi',s1,c('πr² · α / 360° = l · r / 2',0)),('Halka',s2,c('π (R² − r²)',0)),('Daire parçası',s3,c('dilim − üçgen AOB',0))],
 'Dairenin tamamının alanı <b>πr²</b> olur.')
u=8;o=cem(7*u,f=ACIK[0])+cem(5*u,f='#fff')+nk(O)+ln(O,(7*u,0),CA,1.6)+ln(O,(-5*u,0),CB,1.6)+tx(48,-11,'7',CA)+tx(-20,-10,'5',CB)
assert 7**2-5**2==24
o71=cb(216,7*u,o,6,6)
u=10;R=6*u;A,B=(R,0),(0,-R)
o=cem(R)+parca(R,0,90,'#f9c08a')+ln(O,A,Y,1.6)+ln(O,B,Y,1.6)+da(O,A,B,9)+nk(O)+tx(-10,8,'O',KOY,11.5,'Serif')+hf(A,'A',0)+hf(B,'B',90)+tx(R/2,11,'6',KOY)+tx(-9,-R/2,'6',KOY)
assert abs(36*PI/4-18-(9*PI-18))<1e-9
o72=cb(216,R,o,16,8)
def h7(d_):
    k=CB if d_ else KIR
    if d_:o=cem(29,f=ACIK[2],w=1.8)+cem(16,f='#fff',w=1.8)+nk(O)+ln(O,pt(29,35),k,2)+ln(O,pt(16,215),k,2)
    else:o=cem(29,w=1.8)+cem(16,w=1.8)+nk(O)+ln(pt(16,0),pt(29,0),KIR,3.5)
    return cb(84,29,o,5,5)
B7=kutu(7,'Alan',top7,
 H1('Örnek 1: Boyalı halkanın alanı?',o71,'π (7² − 5²)<br>= 24π')+H1('Örnek 2: Boyalı parçanın alanı?',o72,'π · 6² / 4 − 6 · 6 / 2<br>= 9π − 18')
 +ht((h7(0),h7(1)),'Halka<br>= π (R − r)²','Halka<br>= π (<b>R² − r²</b>)'))

# ---------- 8. Sik tuzaklar ----------
R=58;A,B,C_=pt(R,230),pt(R,310),pt(R,95)
assert abs(aciz(C_,A,B)-40)<1e-6
o=cem(R)+yay(R,230,310)+aci(C_,A,B,'x',34,CC,18,CA,14)+ln(C_,A,Y,1.8)+ln(C_,B,Y,1.8)+hf(A,'A',230)+hf(B,'B',310)+hf(C_,'C',95)+tx(0,R+12,'80°',CA,12)
t1=cb(280,R,o,18,20)
assert 3*(3+5)==4*6
o,P,A,B,C_,E=ciftk(4,14,S(40),(3,8),(4,6),dA=10)
o+=yn(P,A,'3',10,.55)+yn(A,B,'5',-11,.55)
n=((E[1]-P[1])/dist(P,E)*-24,(E[0]-P[0])/dist(P,E)*24)
P2,E2=(P[0]+n[0],P[1]+n[1]),(E[0]+n[0],E[1]+n[1]);assert P2[1]>P[1]
o+=yn(P,C_,'4',-10,.55)+ln(P2,E2,GR,1.2)+ln(P,ara(P,P2,1.15),GR,.8,'3 3')+ln(E,ara(E,E2,1.15),GR,.8,'3 3')
m=ara(P2,E2,.5);o+=tx(m[0]+n[0]*.5,m[1]+n[1]*.5,'x',CA,14)
t2=kutuk(280,[(P[0]-12,-68),(70,max(E2[1],62))],o,8,14)
R=92;A,B=pt(R,60),pt(R,120)
o=dilim(R,60,120,ACIK[0])+yay(R,60,120,Y,2.2)+ln(O,A,Y,2.2)+ln(O,B,Y,2.2)+aci(O,A,B,'60°',34,CC,17,z=12)+yn(O,A,'6',-10,.55,z=12)+hf(A,'A',50)+hf(B,'B',130)+tx(0,11,'O',KOY,11.5,'Serif')
assert abs(2*6*60/360-2)<1e-9
t3=kutuk(280,[(-50,-R),(50,0)],o,14,18)
R=56
o=cem(R,f=ACIK[1])+ln((-R,0),(R,0),Y,1.6,'5 3')+nk(O)+tx(0,11,'O',KOY,11.5,'Serif')+dim((-R,R+10),(R,R+10),'10',-11,12)
assert (10/2)**2==25
t4=kutuk(280,[(-R,-R),(R,R)],o,8,32)
B8=kutu(8,'Sık Tuzaklar','',tz('x kaç derece?',t1,'x = 80°','x = 80° / 2 <b>= 40°</b>')
 +tz('|PD| = x kaç?',t2,'3 · 5 = 4 · x','3 · 8 = 4 · x<br><b>x = 6</b>')
 +tz('Dilimin çevresi?',t3,'2π','2π + 6 + 6<br><b>= 2π + 12</b>')
 +tz('Dairenin alanı? (çap 10)',t4,'π · 10² = 100π','π · 5² <b>= 25π</b>'),'iki')

H=ozet_sayfa('Çember ve Daire','tyt-cember-ve-daire-konu-ozeti',
 'Kiriş&nbsp;• Merkez ve çevre açı&nbsp;• Teğet&nbsp;• Çemberde uzunluk&nbsp;• Çevre ve yay&nbsp;• Daire alanı&nbsp;• Sık tuzaklar',
 '<b>Merkezi işaretle, yarıçapı çiz.</b> Açıyı yaya, uzunluğu dik üçgene bağla.',
 [[B1,B2],[B3,B4],[B5,B6],[B7,B8]])
H=H.replace('</style></head>','.k .b{font-size:15.5px}.k .o{font-size:14px;line-height:21px}.ust1{gap:6px}.h .y{text-align:center}'
 '.dizi{display:grid;padding:8px 4px 0}.dz{text-align:center;display:flex;flex-direction:column}.dz+.dz{border-left:1px solid var(--kenar)}.dt{color:var(--lacivert);font-size:12.5px}.dz svg{margin:auto}.df{font-size:13.5px;font-weight:700;white-space:nowrap}.dn{text-align:center;font-size:11.5px;padding:7px 0 8px}</style></head>')
open(os.path.join(D,'konu-ozeti.html'),'w',encoding='utf-8').write(H)
