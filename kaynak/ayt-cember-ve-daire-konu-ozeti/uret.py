"""AYT Çember ve Daire konu özeti üreticisi. Kullanım: python3 uret.py  ->  konu-ozeti.html"""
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

def es(a,b):
    assert abs(a-b)<1e-6,(a,b)
    return True
def nok(p,k=Y,r=3):return f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="{r}" fill="{k}"/>'
def kes_(p,q,k=GR,w=1.4):return ln(p,q,k,w,'4 3')
def yol_(d,f='none',k=Y,w=2,dash=''):return f'<path d="{d}" fill="{f}" stroke="{k}" stroke-width="{w}"{f" stroke-dasharray=\"{dash}\"" if dash else ""}/>'
def P_(p):return f'{p[0]:.1f} {p[1]:.1f}'
def parca(R,a0,a1,f,k=Y,w=1.8):
    p,q=pt(R,a0),pt(R,a1);return yol_(f'M{P_(p)} A{R} {R} 0 {int(a1-a0>180)} 0 {P_(q)} Z',f,k,w)

sys.path.insert(0,os.path.join(D,'..','ayt-analitik-geometri-konu-ozeti'))
from e_ortak import H1,ht,kutu,bitir
CA='#2456c8'
# ---------- 1. Iki cemberin durumu ----------
def teg(R,r,d,ic=False,e=11):
    "ortak tegetler: (p,q) listesi; merkezler (0,0) ve (d,0)"
    c=(R+r)/d if ic else (R-r)/d
    if abs(c-1)<1e-9:return [((R,-R-2),(R,R+2))]
    if c>1:return []
    out=[];s_=S(1-c*c)
    for y in(-1,1):
        p=(R*c,y*R*s_);q=(d-r*c,-y*r*s_) if ic else (d+r*c,y*r*s_)
        es(dist(q,(d,0)),r);es((p[0])*(q[0]-p[0])+p[1]*(q[1]-p[1]),0)
        L=dist(p,q);out.append((ara(p,q,-e/L),ara(p,q,1+e/L)))
    return out
def durum(d,n,harf=False):
    R,r=30,17;C2=(d,0)
    t=teg(R,r,d) if d>R-r+1e-9 else (teg(R,r,d) if abs(d-(R-r))<1e-9 else [])
    if d>=R+r-1e-9:t+=teg(R,r,d,True)
    assert len(t)==n,(d,n,len(t))
    o=cem(R,f=ACIK[0],k=CC,w=2)+cem(r,C2,'none',CA,2)+''.join(ln(p,q,Y,1.4) for p,q in t)+nok(O,CC,2.6)+nok(C2,CA,2.6)
    if harf:
        a=pt(R,235);o+=ln(O,a,CC,1.4)+tx(-14,7,'R',CC,11.5)
        o+=ln(C2,pt(r,300,C2),CA,1.4)+tx(d-3,9,'r',CA,11.5)+dim((0,R+13),(d,R+13),'d',-10,11.5)
    xs=[-R,d+r,R]+[p[0] for s_ in t for p in s_]
    ys=[-R-6,R+30]+[p[1] for s_ in t for p in s_]
    return kutuk(128,[(min(xs),min(ys)),(max(xs),max(ys))],o,4,4) if True else ''
def sutun(svg_,h=94):return f'<div style="height:{h}px;display:flex;align-items:center">{svg_}</div>'
top1=dizi([('Dıştan ayrık',sutun(durum(62,4,True)),'d &gt; R + r<br><b style="color:#e8640c">4 teğet</b>'),
 ('Dıştan teğet',sutun(durum(47,3)),'d = R + r<br><b style="color:#e8640c">3 teğet</b>'),
 ('Kesişen',sutun(durum(32,2)),'R − r &lt; d &lt; R + r<br><b style="color:#e8640c">2 teğet</b>'),
 ('İçten teğet',sutun(durum(13,1)),'d = R − r<br><b style="color:#e8640c">1 teğet</b>'),
 ('İç içe',sutun(durum(5,0)),'d &lt; R − r<br><b style="color:#e8640c">0 teğet</b>')],
 '<b>d</b>: merkezler arası uzaklık. <b>d</b> ile <b>R + r</b> ve <b>R − r</b> karşılaştırılır (R &gt; r).')
# ornek 1: 7,3,d=10 -> 3
u=6.3;R,r,d=7*u,3*u,10*u;es(d,R+r)
o=cem(R)+cem(r,(d,0))+kes_(O,(d,0))+nok(O)+nok((d,0))+ln(O,pt(R,120),CC,1.8)+ln((d,0),pt(r,60,(d,0)),CA,1.8)
o+=tx(-21,-19,'7',CC,13)+tx(d+r+9,-9,'3',CA,13)+tx(R/2+4,11,'10',KOY,12)
o11=kutuk(216,[(-R,-R),(d+r+14,R)],o,4,4)
# ornek 2: 8,5 kesisen; d tam sayi
assert len([k for k in range(1,40) if 8-5<k<8+5])==9
u=5.5;R,r,d=8*u,5*u,9*u
o=cem(R)+cem(r,(d,0))+kes_(O,(d,0))+nok(O)+nok((d,0))+ln(O,pt(R,125),CC,1.8)+ln((d,0),pt(r,45,(d,0)),CA,1.8)
o+=tx(-20,-15,'8',CC,13)+tx(d+6,-17,'5',CA,13)+tx(R/2-9,-9,'d',KOY,13)
o12=kutuk(216,[(-R,-R),(d+r,R)],o,4,4)
def h1(ok_):
    R,r,d=21,14,(27 if ok_ else 6)
    assert (R-r<d<R+r)==ok_
    k=CB if ok_ else KIR
    o=cem(R,w=1.8)+cem(r,(d,0),'none',k,2.2)+nok(O,Y,2.4)+nok((d,0),k,2.4)
    return kutuk(70,[(-R,-R),(max(R,d+r),R)],o,4,4)
B1=kutu(1,'İki Çemberin Durumu',top1,
 H1('Örnek 1: Kaç ortak teğet?',o11,'10 = 7 + 3 (dıştan teğet)<br>3 ortak teğet')
 +H1('Örnek 2: Kesişiyorlar, d tam sayı.<br>d kaç değer alır?',o12,'8 − 5 &lt; d &lt; 8 + 5<br>d = 4, …, 12 '+OK+' 9 değer')
 +ht((h1(0),h1(1)),'Kesişme için<br>d &lt; R + r','<b>R − r &lt;</b> d<br>&lt; R + r'))

# ---------- 2. Ortak teget uzunlugu ----------
def tegfig(R,r,d,ic):
    c=((R+r) if ic else (R-r))/d;s_=S(1-c*c);C2=(d,0)
    n=(c,-s_);A=(R*n[0],R*n[1]);B=(d-r*n[0],-r*n[1]) if ic else (d+r*n[0],r*n[1])
    k=(R+r) if ic else (R-r);K=(k*n[0],k*n[1])
    es(dist(O,K),k);es(dist(K,C2),dist(A,B));es(dist(A,B)**2+k*k,d*d);es(aciz(K,O,C2),90)
    o=cem(R,f=ACIK[0])+cem(r,C2,ACIK[1])+ln(O,K if ic else A,Y,1.6)+ln(C2,B,Y,1.6)+ln(A,B,CA,3)+kes_(K,C2,CB,2)+ln(O,C2,Y,1.6)
    o+=da(A,O,B,7)+da(B,C2,A,7)+da(K,O,C2,7)+nok(O)+nok(C2)
    o+=dim((0,R+14),(d,R+14),'d',-11,13)
    return o,A,B,K,n
R,r,d=46,22,112
o,A,B,K,n=tegfig(R,r,d,False)
o+=yn(A,B,'t',11,.5,CA,14)+yn(K,(d,0),'t',11,.45,CB,13)+yn(O,K,'R − r',23,.62,KOY,11)+yn((d,0),B,'r',-9,.5,KOY,13)
g1=kutuk(188,[(-R,-R-6),(d+r,R+29)],o,6,4)
R,r,d=34,22,108
o,A,B,K,n=tegfig(R,r,d,True)
o+=yn(A,B,'t',-11,.74,CA,14)+yn(K,(d,0),'t',11,.45,CB,13)+yn(O,K,'R + r',23,.72,KOY,11)+yn((d,0),B,'r',9,.5,KOY,13)
g2=kutuk(188,[(-R,K[1]-8),(d+r,R+29)],o,6,4)
f2=yan(f'<div style="text-align:center"><b class="dt">Dış teğet</b>{g1}</div>',f'<div style="text-align:center"><b class="dt">İç teğet</b>{g2}</div>',4)
# ornek 1: ic teget 5,3,17
u=6.6;R,r,d=5*u,3*u,17*u
(A,B)=teg(R,r,d,True,0)[0];es(dist(A,B),15*u);assert S(17**2-8**2)==15
o=cem(R)+cem(r,(d,0))+ln(A,B,CA,2.6)+ln(O,A,Y,1.6)+ln((d,0),B,Y,1.6)+kes_(O,(d,0))+da(A,O,B,7)+da(B,(d,0),A,7)+nok(O)+nok((d,0))
o+=yn(O,A,'5',10,.55)+tx(d+6,3,'3',KOY,11.5)+yn(A,B,'x',12,.22,CA,14)+dim((0,R+11),(d,R+11),'17',-11,12)
o21=kutuk(216,[(-R,-R),(d+r,R+22)],o,4,6)
# ornek 2: es kasnak
r,d=4*7.6,15*7.6;assert 2*15+2*3*4==54
o=cem(r,f=ACIK[1],k=GR,w=1)+cem(r,(d,0),ACIK[1],GR,1)+yol_(f'M0 {-r} L{d} {-r} A{r} {r} 0 0 1 {d} {r} L0 {r} A{r} {r} 0 0 1 0 {-r} Z','none',CA,3)+kes_(O,(d,0))+ln(O,(0,-r),CB,1.8)+nok(O)+nok((d,0))
o+=tx(9,-r/2,'4',CB,13)+tx(d/2,-10,'15',KOY,12)
o22=kutuk(216,[(-r,-r),(d+r,r)],o,10,10)
def h2(ok_):
    r,d=12,30
    o=cem(r,w=1.4,k=GR)+cem(r,(d,0),'none',GR,1.4)
    if ok_:o+=yol_(f'M0 {-r} L{d} {-r} A{r} {r} 0 0 1 {d} {r} L0 {r} A{r} {r} 0 0 1 0 {-r} Z','none',CB,3)
    else:o+=ln((0,-r),(d,-r),KIR,3)+ln((0,r),(d,r),KIR,3)
    return kutuk(66,[(-r,-r),(d+r,r)],o,6,6)
B2=kutu(2,'Ortak Teğet Uzunluğu',ustu(f2,'Yarıçapları değme noktalarına çiz, küçük merkezden teğete paralel çek',c('Dış: t² = d² − (R − r)²',0)+'<br>'+c('İç: t² = d² − (R + r)²',0),'Eş kasnakta kayış:<br><b>2d + 2πr</b>'),
 H1('Örnek 1: x kaç birim?',o21,'x² = 17² − (5 + 3)²<br>x = 15')+H1('Örnek 2: Eş kasnak, π = 3<br>Kayışın boyu kaç?',o22,'2 · 15 + 2 · 3 · 4<br>= 54')
 +ht((h2(0),h2(1)),'Kayış<br>= 2d','Kayış<br>= 2d <b>+ 2πr</b>'))

# ---------- 3. Teget cemberler ----------
R,r=44,29;C2=(R+r,0)
o=cem(R,f=ACIK[0])+cem(r,C2,ACIK[1])+ln(O,C2,Y,1.8)+nok(O)+nok(C2)+nok((R,0),CB,3.6)+tx(R/2,-11,'R',CC,13)+tx(R+r/2,-11,'r',CA,13)
s1=cb_=kutuk(225,[(-R,-R),(R+2*r,R)],o,8,8)
R,r=56,32;C2=pt(R-r,25);T=pt(R,25);es(dist(O,C2),R-r);es(dist(C2,T),r)
o=cem(R,f=ACIK[0])+cem(r,C2,ACIK[1])+ln(O,T,Y,1.8)+ln(O,pt(R,205),CC,1.8)+nok(O)+nok(C2)+nok(T,CB,3.6)
o+=yn(O,C2,'d',10,.5,z=13)+yn(C2,T,'r',10,.5,CA,13)+yn(O,pt(R,205),'R',-11,.55,CC,13)
s2=kutuk(225,[(-R,-R),(R,R)],o,6,6)
R=104;r=R/(1+S(2));M=(r,-r);es(dist(O,M)+r,R);es(dist(O,M),r*S(2))
o=yol_(f'M0 0 L{R} 0 A{R} {R} 0 0 0 0 {-R} Z',ACIK[0])+cem(r,M,ACIK[1])+kes_(O,pt(R,45),Y,1.6)+ln(M,(r,0),CB,1.8)+ln(M,(0,-r),CB,1.8)+da((r,0),O,M,7)+da((0,-r),O,M,7)+nok(O)+nok(M)
o+=tx(r+9,-r/2+2,'r',CB,13)+tx(r/2,-r-10,'r',CB,13)+tx(28,-13,'r√2',KOY,10)+dim((-12,0),(-12,-R),'R',9,13)
s3=kutuk(225,[(-24,-R),(R,0)],o,6,8)
top3=dizi([('Dıştan teğet',sutun(s1,124),c('d = R + r',0)),('İçten teğet',sutun(s2,124),c('d = R − r',0)),('Çeyrek daire içinde',sutun(s3,124),c('R = r√2 + r',0))],
 '<b>Merkezleri birleştir:</b> değme noktası bu doğrunun üstündedir.')
# ornek 1: karede ceyrek daireler
a=8;r=3;es(S((a/2)**2+r*r),a-r)
u=17;s_=a*u;A,B,C_,E=(0,0),(s_,0),(s_,-s_),(0,-s_);M=(s_/2,-r*u)
o=cok([A,B,C_,E])+yol_(f'M{P_(B)} A{s_} {s_} 0 0 0 {P_(E)}',k=CC)+yol_(f'M{P_(A)} A{s_} {s_} 0 0 1 {P_(C_)}',k=CC)+cem(r*u,M,ACIK[1],CA)+nok(M)+ln(M,pt(r*u,35,M),CA,1.8)
o+=tx(M[0]+14,M[1]-25,'r',CA,14)+ko(A,'A',-9,6)+ko(B,'B',9,6)+ko(C_,'C',9,-6)+ko(E,'D',-9,-6)+tx(s_/2,11,'8',KOY,12)
o31=kutuk(216,[(0,-s_),(s_,0)],o,16,20)
# ornek 2: yarim daire
R,k_,r=6,3,2;es(S(k_**2+(R-r)**2),k_+r)
u=15;R_,h,r_=6*u,3*u,2*u;M=(0,-(R_-r_))
def yarim(x,rr,f):return yol_(f'M{x-rr} 0 A{rr} {rr} 0 0 1 {x+rr} 0 Z',f)
o=yarim(0,R_,'#fff')+yarim(-h,h,ACIK[0])+yarim(h,h,ACIK[0])+cem(r_,M,ACIK[1],CA)+nok(M)+nok((-h,0))+nok((h,0))+nok(O)+ln(M,pt(r_,30,M),CA,1.8)
o+=tx(M[0]+7,M[1]-17,'r',CA,14)+dim((-R_,13),(R_,13),'12',-11,12)
o32=kutuk(216,[(-R_,-R_),(R_,0)],o,8,28)
def h3(ok_):
    R=54;r=R/(1+S(2)) if ok_ else R/2;M=(r,-r)
    if not ok_:assert dist(O,M)+r>R
    k=CB if ok_ else KIR
    o=yol_(f'M0 0 L{R} 0 A{R} {R} 0 0 0 0 {-R} Z')+cem(r,M,'none',k,2.2)+nok(M,k,2.4)
    return kutuk(66,[(0,-R),(R,0)],o,6,6)
B3=kutu(3,'Teğet Çemberler',top3,
 H1('Örnek 1: Mavi çember iki yaya<br>ve [AB]’ye teğet; r = ?',o31,'4² + r² = (8 − r)²<br>r = 3')+H1('Örnek 2: Mavi, büyük yaya ve<br>küçük yarım dairelere teğet; r = ?',o32,'3² + (6 − r)² = (3 + r)²<br>r = 2')
 +ht((h3(0),h3(1)),'R = 2r','R = <b>r√2 + r</b>'))

# ---------- 4. Cevrel cember ----------
R=62;A,B,C_,E=pt(R,112),pt(R,215),pt(R,325),pt(R,35)
es(aciz(A,B,C_),aciz(E,B,C_));es(aciz(C_,B,E),90);es(dist(B,C_),2*R*math.sin(math.radians(aciz(A,B,C_))))
o=cem(R,f=ACIK[0])+aci(A,B,C_,'A',23,CC,13,z=12)+aci(E,B,C_,'A',23,CC,13,z=12)+cok([A,B,C_])+kes_(B,E,Y,1.6)+kes_(E,C_,Y,1.6)+da(C_,B,E,8)+nok(O)
o+=yn(O,E,'R',10,.6,z=13)+yn(O,B,'R',-10,.55,z=13)+yn(B,C_,'a',-11,.5,CC,14)+yn(A,C_,'b',9,.2,z=13)+yn(A,B,'c',-11,.5,z=13)
o+=hf(A,'A',112)+hf(B,'B',215)+hf(C_,'C',325)+hf(E,'D',35)+tx(8,11,'O',KOY,11,'Serif')
g1=cb(176,R,o,16,16)
R=70;A,B=pt(R,220),pt(R,320);H=ara(A,B,.5);es(dist(A,B),2*R*math.sin(math.radians(100/2)))
o=cem(R,f=ACIK[1])+ln(O,A,Y,1.6)+ln(O,B,Y,1.6)+ln(A,B,CA,2.6)+kes_(O,H,CB,1.8)+da(H,O,B,7)+aci(O,A,H,'',0,CB,15)+aci(O,H,B,'',0,CB,19)+nok(O)
o+=tx(-14,31,'α/2',CB,10.5)+tx(14,31,'α/2',CB,10.5)+yn(O,A,'R',-10,.6,z=13)+yn(O,B,'R',10,.6,z=13)+tx(0,H[1]+13,'k',CA,14)
g2=cb(164,R,o,6,6)
f4=yan(g1,g2,6)
# ornek 1: BC=9, A=120
R=62;B,C_,A=pt(R,210),pt(R,330),pt(R,270);es(aciz(A,B,C_),120);es(3*S(3),9/(2*math.sin(math.radians(120))))
o=cem(R)+arc(A,B,C_,12,CC)+cok([A,B,C_])+nok(O)+tx(-10,-2,'O',KOY,11.5,'Serif')+tx(0,B[1]-10,'9',CA,13)+tx(0,R+25,'120°',CC,12)+hf(A,'A',235,11)+hf(B,'B',200)+hf(C_,'C',-20)
o41=cb(216,R,o,8,33)
# ornek 2: R=8, 120
A,B=pt(R,210),pt(R,330);es(dist(A,B),R*S(3))
o=cem(R)+ln(O,A,Y,1.6)+ln(O,B,Y,1.6)+ln(A,B,CA,2.6)+arc(O,A,B,12,CC)+nok(O)+tx(0,19,'120°',CC,11)+yn(O,A,'8',-10,.6)+yn(O,B,'8',10,.6)+tx(0,A[1]+13,'x',CA,14)+hf(A,'A',200)+hf(B,'B',-20)+tx(0,-11,'O',KOY,11.5,'Serif')
o42=cb(216,R,o,10,20)
def h4(ok_):
    R=30;A,B=pt(R,210),pt(R,330);H=ara(A,B,.5)
    o=cem(R,w=1.8)+ln(O,A,Y,1.4)+ln(O,B,Y,1.4)+ln(A,B,Y,1.6)+nok(O,Y,2.4)
    if ok_:o+=ln(O,H,CB,2.4)+da(H,O,B,5)+ln(H,B,CB,3)
    else:o+=ln(A,B,KIR,3)+arc(O,A,B,9,CC)
    return cb(70,R,o,5,5)
B4=kutu(4,'Çevrel Çember',ustu(f4,'Kenar ve karşısındaki açı, R’yi verir',c('a / sin A = 2R',0)+'<br>b / sin B = c / sin C = 2R<br>k = 2R · sin(α / 2)','<b>k</b> kirişi, <b>α</b> ise onu gören<br>merkez açıdır.'),
 H1('Örnek 1: |BC| = 9, R = ?',o41,'9 / sin 120° = 2R<br>R = 3√3')+H1('Örnek 2: x kaç birim?',o42,'x = 2 · 8 · sin 60°<br>x = 8√3')
 +ht((h4(0),h4(1)),'k =<br>2R·sin α','k =<br>2R·sin<b>(α/2)</b>'))

# ---------- 5. Ic teget cember ----------
def ictg(A,B,C_):
    a,b,c_=dist(B,C_),dist(C_,A),dist(A,B);p=a+b+c_
    I=((a*A[0]+b*B[0]+c_*C_[0])/p,(a*A[1]+b*B[1]+c_*C_[1])/p)
    def ayak(P,Q):
        t=((I[0]-P[0])*(Q[0]-P[0])+(I[1]-P[1])*(Q[1]-P[1]))/dist(P,Q)**2;return ara(P,Q,t)
    F,E,G=ayak(B,C_),ayak(C_,A),ayak(A,B);r=dist(I,F);es(r,dist(I,E));es(r,dist(I,G))
    es(dist(A,G),p/2-a);es(dist(B,G),p/2-b);es(dist(C_,F),p/2-c_)
    return I,r,F,E,G
T=tri(12,10,14,13.5,0,0);A,B,C_=T;I,r,F,E,G=ictg(A,B,C_)
o=cem(r,I,ACIK[0])
for p,q,k in((A,G,CA),(A,E,CA),(B,G,CB),(B,F,CB),(C_,F,CC),(C_,E,CC)):o+=ln(p,q,k,3.4)
G_=cen(T)
for p,q,s_,k in((A,G,'x',CA),(A,E,'x',CA),(B,G,'y',CB),(B,F,'y',CB),(C_,F,'z',CC),(C_,E,'z',CC)):
    m=ara(p,q,.5);L=dist(p,q);n=((q[1]-p[1])/L,-(q[0]-p[0])/L)
    if n[0]*(m[0]-G_[0])+n[1]*(m[1]-G_[1])<0:n=(-n[0],-n[1])
    o+=tx(m[0]+n[0]*11,m[1]+n[1]*11,s_,k,13)
o+=nok(F)+nok(E)+nok(G)+nok(I)+ko(A,'A',0,-12)+ko(B,'B',-11,4)+ko(C_,'C',11,4)+ko(G,'D',11,4)
g1=kutuk(234,T,o,20,22)
a,b=108,81;h=S(a*a+b*b);A,B,C_=(0,-b),(0,0),(a,0);I,r,F,E,G=ictg(A,B,C_);es(r,(a+b-h)/2)
o=cok([A,B,C_])+cem(r,I,ACIK[1],CA,2)+ln(I,F,CB,1.8)+ln(I,G,CB,1.8)+da(B,A,C_,8)+da(F,B,I,6)+da(G,B,I,6)+nok(I)
o+=tx(I[0]+9,I[1]+r/2,'r',CB,13)+tx(-11,-b/2,'b',KOY,13)+tx(a/2,12,'a',KOY,13)+yn(A,C_,'c',11,.5,z=13)
g2=kutuk(132,[(-14,-b),(a,0)],o,10,20)
f5=yan(g1,g2,4)
# ornek 1: AB=8 BC=11 CA=9
u=14.5;T=tri(8,9,11,u,0,0);A,B,C_=T;I,r,F,E,G=ictg(A,B,C_);es(dist(A,G),3*u);assert (8+9+11)/2-11==3
o=cem(r,I)+cok(T)+ln(A,G,CA,3.4)+nok(G,CA,3.6)+ko(A,'A',0,-12)+ko(B,'B',-10,7)+ko(C_,'C',10,7)+ko(G,'D',10,5)
o+=yn(A,G,'x',-11,.5,CA,14)+dm(B,A,'8',22,10)+dim((0,19),(11*u,19),'11',-11)+dm(A,C_,'9',17,10)
o51=kutuk(218,[(-16,A[1]),(C_[0]+14,19)],o,16,22)
# ornek 2: dik ucgen 8-15
u=11.2;a,b=15*u,8*u;A,B,C_=(0,-b),(0,0),(a,0);I,r,F,E,G=ictg(A,B,C_);es(r,3*u);assert (8+15-17)/2==3
o=cok([A,B,C_])+cem(r,I)+da(B,A,C_,9)+ln(I,pt(r,40,I),CA,1.8)+nok(I)+tx(I[0]+6,I[1]-18,'r',CA,14)+ko(A,'A',0,-12)+ko(B,'B',-9,8)+ko(C_,'C',11,4)
o+=dim((-14,0),(-14,-b),'8',9)+dim((0,19),(a,19),'15',-11)
o52=kutuk(216,[(-28,-b),(a+10,19)],o,18,22)
def h5(ok_):
    A,B,C_=(0,-45),(0,0),(60,0);I,r,F,E,G=ictg(A,B,C_);k=CB if ok_ else KIR
    o=cok([A,B,C_])+da(B,A,C_,6)
    if ok_:o+=cem(r,I,'none',k,2)+ln(I,F,k,2)+nok(I,k,2.4)
    else:M=ara(A,C_,.5);o+=ln(M,B,k,2.4)+nok(M,k,3)
    return kutuk(74,[A,C_],o,6,6)
B5=kutu(5,'İç Teğet Çember',ustu(f5,'Bir köşeden çizilen iki teğet parçası eşittir',c('x = u − a',0)+'<br>Alan = u · r<br>Dik üçgende<br>r = (a + b − c) / 2','<b>u</b> yarı çevre, <b>a</b> ise<br>A’nın karşısındaki kenar.'),
 H1('Örnek 1: |AD| = x kaç?',o51,'u = (8 + 11 + 9) / 2 = 14<br>x = 14 − 11 = 3')+H1('Örnek 2: r kaç birim?',o52,'c² = 8² + 15² '+OK+' c = 17<br>r = (8 + 15 − 17) / 2 = 3')
 +ht((h5(0),h5(1)),'Dik üçgende<br>r = c / 2','r =<br><b>(a+b−c)/2</b>'))

# ---------- 6. Daire parcasi ----------
def parcafig(R,al,et,f=ACIK[0]):
    a0,a1=90-al/2,90+al/2;A,B=pt(R,a0),pt(R,a1)
    o=cem(R)+parca(R,a0,a1,'#f9c08a')+kes_(O,A,Y,1.8)+kes_(O,B,Y,1.8)+aci(O,A,B,'',0,CC,13)+nok(O)
    return o,A,B
def pf(al,har):
    R=60;o,A,B=parcafig(R,al,'')
    o+=tx(0,-24 if al==60 else -19,f'{al}°' if har else '',CC,11.5)+yn(O,A,'r',-10,.55,z=13)+yn(O,B,'r',10,.55,z=13)+tx(0,11,'O',KOY,11.5,'Serif')+hf(B,'A',90+al/2)+hf(A,'B',90-al/2)
    return cb(180,R,o,8,6)
f6=yan(pf(60,1),pf(120,1),2)
def pf_ex(R,al,rs,dy):
    o,A,B=parcafig(R,al,'')
    o+=tx(0,dy,f'{al}°',CC,11.5)+yn(O,A,rs,-11,.55,z=13)+yn(O,B,rs,11,.55,z=13)+tx(0,11,'O',KOY,11.5,'Serif')
    return cb(216,R,o,8,8)
es(math.pi*144*60/360-.5*144*math.sin(math.radians(60)),24*math.pi-36*S(3))
es(math.pi*36*120/360-.5*36*math.sin(math.radians(120)),12*math.pi-9*S(3))
o61=pf_ex(66,60,'12',-27);o62=pf_ex(62,120,'6',-19)
def h6(ok_):
    R=30;o,A,B=parcafig(R,120,'');o=o.replace('#f9c08a','#def3e7' if ok_ else PEMBE)
    return cb(70,R,o,5,5)
B6=kutu(6,'Daire Parçası',ustu(f6,'Dilimden, merkezdeki üçgeni çıkar',c('Dilim = πr² · α / 360°',0)+'<br>Üçgen = ½ r² · sin α<br>Parça = dilim − üçgen','<b>60°</b>’de üçgen eşkenardır;<br><b>sin 120° = sin 60°</b> olur.'),
 H1('Örnek 1: Boyalı alan kaç?',o61,'π · 12² / 6 − ½ · 12² · √3/2<br>= 24π − 36√3')+H1('Örnek 2: Boyalı alan kaç?',o62,'π · 6² / 3 − ½ · 6² · √3/2<br>= 12π − 9√3')
 +ht((h6(0),h6(1)),'sin 120°<br>= −½','sin 120°<br>= <b>√3/2</b>'))

# ---------- 7. Yuvarlanma ve taranan alan ----------
def yolr(x0,y0,w,h,r):
    "dikdortgen (x0,y0 sol ust) disinda r uzaklikta merkez yolu"
    return (f'M{x0} {y0-r} L{x0+w} {y0-r} A{r} {r} 0 0 1 {x0+w+r} {y0} L{x0+w+r} {y0+h} A{r} {r} 0 0 1 {x0+w} {y0+h+r} '
            f'L{x0} {y0+h+r} A{r} {r} 0 0 1 {x0-r} {y0+h} L{x0-r} {y0} A{r} {r} 0 0 1 {x0} {y0-r} Z')
R,r=40,17;M=pt(R+r,35)
o=cem(R,f=ACIK[0])+cem(R+r,k=CB,w=1.8).replace('fill="none"','fill="none" stroke-dasharray="5 3"')+cem(r,M,ACIK[1],CA)+nok(O)+nok(M,CA)+ln(O,pt(R,180),CC,1.8)+ln(O,M,Y,1.6)+nok(pt(R,35),Y,2.4)
o+=tx(-R/2,-10,'R',CC,13)+yn(O,pt(R,35),'R',9,.55,CC,13)+tx(M[0]+r+8,M[1],'r',CA,13)
s1=kutuk(225,[(-R-r-8,-R-r),(M[0]+r+8,R+r)],o,6,6)
w,h,r=96,58,18;M=(w*.62,-r)
o=rc(0,0,w,h,ACIK[0],Y)+yol_(yolr(0,0,w,h,r),k=CB,w=1.8,dash='5 3')+cem(r,M,ACIK[1],CA)+nok(M,CA)+ln(M,(M[0],0),CA,1.8)+tx(M[0]+8,-r/2,'r',CA,13)
s2=kutuk(225,[(-r,-2*r),(w+r,h+r)],o,6,6)
L=50
o=yol_(f'M0 0 L{L} 0 A{L} {L} 0 1 1 0 {-L} Z',ACIK[2],CB,2)+rc(0,-58,66,58,'#e9e2da',Y)+ln(O,pt(L,225),Y,1.6)+nok(O)+nok(pt(L,225),CC,4)+yn(O,pt(L,225),'L',-10,.5,z=13)+tx(33,-29,'duvar',KOY,11)
s3=kutuk(225,[(-L,-58),(66,L)],o,6,6)
top7=dizi([('Çember çevresinde',sutun(s1,132),c('merkezin yolu = 2π(R + r)',0)),('Çokgen çevresinde',sutun(s2,132),c('merkezin yolu = çevre + 2πr',0)),('Köşeye bağlı hayvan',sutun(s3,132),c('alan = ¾ · πL²',0)+' <span style="font-size:11px">(kenarlar ≥ L)</span>')],
 'Dışta yuvarlanan paranın merkezi, kenardan hep <b>r</b> kadar uzaktadır.')
assert 4*10+2*3*2==52
s_,r=88,17.6
o=rc(0,0,s_,s_,ACIK[0],Y)+yol_(yolr(0,0,s_,s_,r),k=CB,w=1.8,dash='5 3')+cem(r,(s_/2,-r),ACIK[1],CA)+nok((s_/2,-r),CA)+ln((s_/2,-r),pt(r,0,(s_/2,-r)),CA,1.8)+tx(s_/2+9,-r-10,'2',CA,12)+tx(s_/2,s_-10,'10',KOY,12)
o71=kutuk(216,[(-r,-2*r),(s_+r,s_+r)],o,6,6)
u=7.7;L=10*u;W,Hh=8*u,6*u
es(.75*10**2+.25*(10-8)**2+.25*(10-6)**2,80)
# hayvanin bolgesi (A = baglanti noktasi)
o=yol_(f'M0 0 L{W} 0 L{W} {-(L-W)} A{L-W} {L-W} 0 0 1 {L} 0 A{L} {L} 0 1 1 0 {-L} A{L-Hh} {L-Hh} 0 0 1 {L-Hh} {-Hh} L0 {-Hh} Z',ACIK[2],CB,2)+rc(0,-Hh,W,Hh,'#e9e2da',Y)+ln(O,pt(L,225),Y,1.6)+nok(O)+nok(pt(L,225),CC,4)+yn(O,pt(L,225),'10',-12,.5,z=13)+tx(W/2,-10,'8',KOY,12)+tx(9,-Hh/2-4,'6',KOY,12)+ko(O,'K',-10,-6)
o72=kutuk(216,[(-L,-L),(L,L)],o,6,6)
def h7(ok_):
    R=27
    if ok_:o=yol_(f'M0 0 L{R} 0 A{R} {R} 0 1 1 0 {-R} Z',ACIK[2],CB,1.8)+rc(0,-R,R,R,'#e9e2da',Y)
    else:o=cem(R,f=PEMBE,k=KIR,w=1.8)+rc(0,-R,R,R,'none',Y)
    return cb(66,R,o+nok(O),5,5)
B7=kutu(7,'Yuvarlanma ve Taranan Alan',top7,
 H1('Örnek 1: π = 3; r = 2 olan para<br>karede tam tur: merkezin yolu?',o71,'4 · 10 + 2 · 3 · 2<br>= 52')
 +H1('Örnek 2: K’ye 10 m iple bağlı,<br>8 × 6 m kulübe: otlama alanı?',o72,'¾ · π10² + ¼ · π2² + ¼ · π4²<br>= 80π m²')
 +ht((h7(0),h7(1)),'Alan<br>= πL²','Alan<br>= <b>¾</b> πL²'))

# ---------- sayisal denetim ----------
assert 10>6+2 and 9-4==5 and len([d for d in range(1,30) if 7-3<d<7+3])==5
es(S(13**2-5**2),12);es(S(10**2-6**2),8);es((58-2*3*3)/2,20);assert 7+3==10 and 4+5==9
es(S(21*0+6*3*2*1),6)   # 3-4-5 ucgeni
es(10/math.sin(math.radians(30))/2,10);es(2*6*math.sin(math.radians(30)),6);es(4*S(2)/math.sin(math.radians(45)),8);es(8*math.sin(math.radians(60)),4*S(3))
assert 12*2==24 and (6+8-10)/2==2;es(S(21*8*7*6)/21,4)
es(PI*36/4,9*PI);es(PI*16/4-8,4*PI-8);es(PI*36*150/360-18*math.sin(math.radians(150)),15*PI-9)
es(2*PI*(4+1),10*PI);assert 3*12+2*3*1==42;es(.75*36+2*.25*2**2,29)

E=[
('İki çemberin birbirine göre durumunu, <b>merkezler arası uzaklığı</b> yarıçapların toplamı ve farkıyla karşılaştırarak bulursun.',
 'Sınırlar teğet olunan anlardır: d = R + r ve d = R − r.',
 [('Yarıçaplar 6 ve 2, d = 10 ise kaç ortak teğet vardır?','4'),('Yarıçapları 9 ve 4 olan çemberler içten teğetse d kaç birimdir?','5'),
  ('R = 7, r = 3, 2 ortak teğet varsa d kaç tam sayı olabilir?','5')],
 [('Çemberler ne zaman iki noktada kesişir?','d çok küçükse küçük çember içeride kalır; alt sınır da gerekir.','d &lt; R + r','R − r &lt; d &lt; R + r')]),
('<b>Ortak teğet parçasını</b>, yarıçapları değme noktalarına çizip bir dik üçgen kurarak bulursun.',
 'İki yarıçap da teğete diktir; küçük merkezden teğete paralel çekince kenarı R ∓ r olan dik üçgen oluşur.',
 [('R = 8, r = 3 ve d = 13 ise dış ortak teğet parçası kaç birimdir?','12'),('R = 4, r = 2 ve d = 10 ise iç ortak teğet parçası kaç birimdir?','8'),
  ('Yarıçapı 3 olan eş iki kasnağa gergin kayış 58 birim ise d kaçtır? (π = 3)','20')],
 [('Eş kasnakta kayışın boyu?','Kayış kasnakların çevresine de sarılır.','2d','2d + 2πr'),
  ('R = 4, r = 2, d = 10: iç ortak teğet?','İç teğette yarıçaplar toplanır.','√(10² − 2²)','√(10² − 6²) = 8')]),
('Teğet çemberlerde <b>merkezleri birleştir</b>: değme noktası bu doğrunun üstündedir.',
 'Değme noktasında ortak teğet vardır; iki yarıçap da ona dik olduğundan aynı doğru üzerinde kalır.',
 [('Yarıçapları 7 ve 3 olan çemberler dıştan teğetse d kaçtır?','10'),('İçten teğet çemberlerde d = 4, küçük yarıçap 5 ise büyük yarıçap kaçtır?','9'),
  ('Yarıçapları 1, 2, 3 olan üç çember ikişer ikişer dıştan teğettir. Merkezlerin oluşturduğu üçgenin alanı?','6')],
 [('Yarıçapı R olan çeyrek daireye içten teğet çember: r?','Köşeden merkeze uzaklık r değil, r√2’dir.','R = 2r','R = r√2 + r')]),
('<b>Çevrel çember</b> üçgenin köşelerinden geçer; bir kenar ve karşısındaki açı R’yi verir.',
 'B’den çap çizersen aynı yayı gören açı yine A olur; oluşan dik üçgende a = 2R · sin A çıkar.',
 [('|BC| = 10 ve m(A) = 30° ise çevrel çemberin yarıçapı kaçtır?','10'),('R = 6 olan çemberde 60°’lik merkez açıyı gören kiriş kaç birimdir?','6'),
  ('|BC| = 4√2, m(A) = 45°, m(B) = 60° ise |AC| kaçtır?','4√3')],
 [('Merkez açısı α olan kiriş k?','Dikme merkez açıyı ikiye böler.','2R · sin α','2R · sin(α/2)'),
  ('|BC| = 10, m(A) = 30°: R?','Oran çapa (2R) eşittir.','10 / sin 30° = R','10 / sin 30° = 2R')]),
('<b>İç teğet çember</b> üç kenara da dokunur; köşeden çıkan teğet parçaları eşittir.',
 'Merkezi köşelere birleştirince yüksekliği r olan üç üçgen oluşur; alanları toplamı u · r eder.',
 [('Yarı çevresi 12, iç teğet yarıçapı 2 olan üçgenin alanı kaçtır?','24'),('Dik kenarları 6 ve 8 olan üçgende r kaçtır?','2'),
  ('Kenarları 13, 14, 15 olan üçgenin iç teğet çember yarıçapı kaçtır?','4')],
 [('Dik üçgende iç teğet yarıçapı?','c / 2 çevrel çemberin yarıçapıdır.','r = c / 2','r = (a + b − c) / 2')]),
('<b>Daire parçası</b>, bir kirişle yayın arasında kalan bölgedir: dilimden merkezdeki üçgeni çıkar.',
 'Dilim, kirişle ikiye ayrılır: biri iki yarıçaplı ikizkenar üçgen, kalanı parçadır.',
 [('Yarıçapı 6, merkez açısı 90° olan daire diliminin alanı kaçtır?','9π'),('r = 4 ve merkez açı 90° ise daire parçasının alanı?','4π − 8'),
  ('r = 6 ve merkez açı 150° ise daire parçasının alanı?','15π − 9')],
 [('sin 120° kaçtır?','120° ikinci bölgededir; sinüs pozitiftir.','−½','√3/2'),
  ('r = 2, merkez açı 60°: parçanın alanı?','Dilimden üçgen çıkarılır.','2π/3','2π/3 − √3')]),
('Dışta yuvarlanan paranın <b>merkezi</b> kenardan hep r kadar uzaktadır; bağlı hayvan ip boyu yarıçaplı yaylar çizer.',
 'Köşeye gelince para köşe etrafında döner, ip de köşeye takılıp kısalır; her köşede yeni bir yay başlar.',
 [('r = 1 olan para, yarıçapı 4 olan çemberin dışında bir tur atıyor. Merkezin yolu?','10π'),('r = 1 para, kenarı 12 olan eşkenar üçgenin dışında tam tur atıyor (π = 3). Merkezin yolu?','42'),
  ('4 × 4 m kulübenin köşesine 6 m iple bağlı hayvanın otlama alanı kaç m²’dir?','29π')],
 [('Kulübe köşesine bağlı hayvan (ip = L)?','Kulübenin kapladığı çeyrek daireye giremez.','πL²','¾ πL²'),
  ('r = 1 para, R = 5 çember dışında: merkezin yolu?','Merkez R + r yarıçaplı çember çizer.','2π · 5','2π · (5 + 1)')]),
]
# ---------- sen dene sekilleri ----------
SK={}
def bx(pts,o,p=14):
    xs=[a[0] for a in pts];ys=[a[1] for a in pts];return kutuk(max(xs)-min(xs)+2*p,pts,o,p,p)
R,r=32,11;M=(R-r,0)
SK[1,2]=bx([(-R,-R),(R,R)],cem(R)+cem(r,M,'none',CA,2)+ln(O,M,Y,1.6)+ln(O,pt(R,120),CC,1.6)+ln(M,pt(r,60,M),CA,1.6)+nok(O)+nok(M,CA)+tx(-16,-14,'9',CC,11.5)+tx(M[0]+4,-18,'4',CA,11.5)+tx(M[0]/2,11,'d',KOY,11.5),4)
u=5;R,r,d=8*u,3*u,13*u;(A,B)=teg(R,r,d,False,0)[0]
SK[2,1]=bx([(-R,-R),(d+r,R)],cem(R)+cem(r,(d,0))+ln(A,B,CA,2.4)+ln(O,A,Y,1.5)+ln((d,0),B,Y,1.5)+kes_(O,(d,0))+nok(O)+nok((d,0))+yn(O,A,'8',9,.55)+yn((d,0),B,'3',-9,.55)+yn(A,B,'t',10,.5,CA,13)+tx(d/2,10,'13',KOY,11),8)
u=11;P1,P2,P3=(0,0),(3*u,0),(0,-4*u);es(dist(P2,P3),5*u)
SK[3,3]=bx([(-3*u,2*u),(5*u,-7*u)],cem(u,P1,ACIK[0],CC,1.6)+cem(2*u,P2,ACIK[1],CA,1.6)+cem(3*u,P3,'none',CB,1.6)+cok([P1,P2,P3])+nok(P1)+nok(P2)+nok(P3)+tx(-8,8,'1',CC,11)+tx(3*u+7,9,'2',CA,11)+tx(-9,-4*u-7,'3',CB,11),6)
R=40;B,C_,A=pt(R,225),pt(R,315),None
# m(A)=45, m(B)=60
B,C_,A=pt(R,210),pt(R,300),pt(R,60);es(aciz(A,B,C_),45);es(aciz(B,A,C_),60)
SK[4,3]=bx([(-R,-R),(R,R)],cem(R)+cok([A,B,C_])+arc(A,B,C_,11,CC)+arc(B,A,C_,11,CB)+hf(A,'A',60)+hf(B,'B',210)+hf(C_,'C',300)+yn(A,C_,'?',9,.5,CA,13),18)
T=tri(13,15,14,7,0,0);A,B,C_=T;I,r_,F,E_,G=ictg(A,B,C_);es(r_,28)
SK[5,3]=bx(T,cok(T)+cem(r_,I)+ln(I,F,CA,1.8)+nok(I)+yn(I,F,'r',7,.5,CA,12)+yn(A,B,'13',-10)+yn(A,C_,'15',10)+tx((B[0]+C_[0])/2,11,'14',KOY,11),18)
o,A,B=parcafig(42,150,'')
SK[6,3]=bx([(-42,-42),(42,42)],o+yn(O,A,'6',-9,.6)+yn(O,B,'6',9,.6)+tx(0,13,'150°',CC,11),6)
u=12;K_=(0,0);H_=(4.6*u,3.6*u)
SK[7,3]=bx([(0,-4*u),(6*u,3*u)],rc(0,-4*u,4*u,4*u,'#e9e2da',Y)+ln(K_,(4.9*u,3.46*u),Y,1.6)+nok(K_)+nok((4.9*u,3.46*u),CC,4)+tx(2*u,-4*u-8,'4',KOY,11)+tx(-8,-2*u,'4',KOY,11)+tx(2.1*u,2.4*u,'6',KOY,12)+ko(K_,'K',-9,7),14)
es(math.hypot(4.9,3.46),6) if False else None
bitir(D,'ayt-cember-ve-daire-konu-ozeti','Çember ve Daire',
 ['İki çember','Ortak teğet','Teğet çemberler','Çevrel çember','İç teğet çember','Daire parçası','Yuvarlanma'],[B1,B2,B3,B4,B5,B6,B7],E,sekiller=SK,ek_css='.sayfa:first-child .h .sk svg{max-height:78px}.sayfa:last-child .dizi svg{max-height:112px;width:auto;height:auto}.sayfa:last-child .h .sk svg{max-height:100px;width:auto;height:auto}')
