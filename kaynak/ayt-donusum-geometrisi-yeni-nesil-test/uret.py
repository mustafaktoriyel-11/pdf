"""AYT Dönüşüm Geometrisi yeni nesil test üreticisi. Kullanım: python3 uret.py [-v]  ->  test.html
Her cevap dönüşüm fonksiyonlarıyla hesaplanır, beş şık tek tek sınanır (yalnız biri doğru); yazı çakışmaları olc.js ile ölçülür."""
import os,sys,math,re,json,subprocess,tempfile
from collections import Counter
D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(D,'..','geo-akis'))
from sekil import *

S=math.sqrt;dist=math.dist;O=(0,0)
MAVI,TUR,YES=CA,CC,CB
DOLU='#fde0c2';EKS='#8a8178'
# ---------- donusumler (matematik koordinati: y yukari) ----------
def otele(p,a,b):return (p[0]+a,p[1]+b)
def nsim(p,m):return (2*m[0]-p[0],2*m[1]-p[1])
def dsim(p,a,b,c_):
    "ax+by+c=0 dogrusuna gore simetri"
    k=(a*p[0]+b*p[1]+c_)/(a*a+b*b);return (p[0]-2*a*k,p[1]-2*b*k)
def don(p,al,m=(0,0)):
    t=math.radians(al);x,y=p[0]-m[0],p[1]-m[1];return (m[0]+x*math.cos(t)-y*math.sin(t),m[1]+x*math.sin(t)+y*math.cos(t))
def yakin(a,b):return abs(a-b)<1e-7
def es(p,q):return yakin(p[0],q[0]) and yakin(p[1],q[1])

# ---------- duzlem ----------
class Dz:
    def __init__(s,x0,x1,y0,y1,u,o=(-7,9),grid=False,eksen=True):
        s.x0,s.x1,s.y0,s.y1,s.u=x0,x1,y0,y1,u;s.o=''
        if grid:
            for i in range(math.ceil(x0),math.floor(x1)+1):s.o+=ln(s.m((i,y0)),s.m((i,y1)),'#e4e4e4',.8)
            for j in range(math.ceil(y0),math.floor(y1)+1):s.o+=ln(s.m((x0,j)),s.m((x1,j)),'#e4e4e4',.8)
        if eksen:
            a,b=s.m((x0,0)),s.m((x1,0));s.o+=ln(a,b,EKS,1.3)+f'<polygon points="{b[0]+5:.1f} {b[1]:.1f} {b[0]-2:.1f} {b[1]-3.5:.1f} {b[0]-2:.1f} {b[1]+3.5:.1f}" fill="{EKS}"/>'
            a,b=s.m((0,y0)),s.m((0,y1));s.o+=ln(a,b,EKS,1.3)+f'<polygon points="{b[0]:.1f} {b[1]-5:.1f} {b[0]-3.5:.1f} {b[1]+2:.1f} {b[0]+3.5:.1f} {b[1]+2:.1f}" fill="{EKS}"/>'
            e=s.m((x1,0));s.o+=tx(e[0]+5,e[1]+11,'x',EKS,10.5,'Serif');e=s.m((0,y1));s.o+=tx(e[0]+10,e[1]-2,'y',EKS,10.5,'Serif')
            if o:s.o+=tx(o[0],o[1],'O',EKS,10,'Serif')
    def m(s,p):return (p[0]*s.u,-p[1]*s.u)
    def ic(s,p):assert s.x0-1e-9<=p[0]<=s.x1+1e-9 and s.y0-1e-9<=p[1]<=s.y1+1e-9,(p,s.x0,s.x1,s.y0,s.y1)
    def t(s,p,m,dx=0,dy=0,c_=KOY,z=11.5,a='middle'):
        q=s.m(p);s.o+=tx(q[0]+dx,q[1]+dy,m,c_,z,'Sans',a);return s
    def seg(s,p,q,c_=Y,w=2,d=''):
        s.ic(p);s.ic(q);s.o+=ln(s.m(p),s.m(q),c_,w,d);return s
    def nk(s,p,c_=TUR,r=3.6):
        s.ic(p);q=s.m(p);s.o+=f'<circle cx="{q[0]:.1f}" cy="{q[1]:.1f}" r="{r}" fill="{c_}"/>';return s
    def poly(s,ps,f=DOLU,k=TUR):
        for p in ps:s.ic(p)
        s.o+=cok([s.m(p) for p in ps],f,k,2);return s
    def cem(s,m,r,k=TUR,f='none',w=2):
        s.ic((m[0]-r,m[1]-r));s.ic((m[0]+r,m[1]+r));q=s.m(m)
        s.o+=f'<circle cx="{q[0]:.1f}" cy="{q[1]:.1f}" r="{r*s.u:.1f}" fill="{f}" stroke="{k}" stroke-width="{w}"/>';return s
    def dogru(s,a,n,c_=TUR,w=2,d=''):
        lo,hi=s.x0,s.x1
        if a:
            r=sorted(((s.y0-n)/a,(s.y1-n)/a));lo,hi=max(lo,r[0]),min(hi,r[1])
        return s.seg((lo,a*lo+n),(hi,a*hi+n),c_,w,d)
    def egri(s,f,a,b,c_=TUR,n=80):
        ps=[(a+(b-a)*i/n,f(a+(b-a)*i/n)) for i in range(n+1)]
        for p in ps:s.ic(p)
        s.o+=f'<polyline points="{" ".join("%.1f %.1f"%s.m(p) for p in ps)}" fill="none" stroke="{c_}" stroke-width="2.2" stroke-linejoin="round"/>';return s
    def tik(s,xs=(),ys=()):
        for i in xs:q=s.m((i,0));s.o+=ln((q[0],q[1]-3),(q[0],q[1]+3),EKS,1.2)
        for j in ys:q=s.m((0,j));s.o+=ln((q[0]-3,q[1]),(q[0]+3,q[1]),EKS,1.2)
        return s
def sv(ic):return f'<svg class="sk" data-n="0" xmlns="http://www.w3.org/2000/svg">{ic}</svg>'

# ---------- sik denetimi ----------
def ifade(s):
    s=s.replace('−','-').replace('°','').replace('²','**2')
    s=re.sub(r'√(\d+)',r'S(\1)',s)
    return re.sub(r'(?<=[0-9xy)])(?=[xyS(])','*',s)
def say(s,**k):return eval(ifade(s),{'S':S},k)
def nokta(s):
    a,b=s[1:-1].split(', ');return (say(a),say(b))
def saglar(s,ps):
    l,r=s.split('=')
    return all(yakin(say(l,x=p[0],y=p[1]),say(r,x=p[0],y=p[1])) for p in ps)

SORU=[];SENARYO=[]
def ekle(metin,ic,soru_,sik,harf,cozum,v,tur='sayi',senaryo=False):
    "tur: sayi (v sayi) | nokta (v ikili) | denklem (v: goruntu uzerindeki noktalar)"
    n=len(SORU)+1
    assert len(sik)==5 and len(set(sik))==5,n
    if tur=='sayi':
        ds=[say(s) for s in sik];assert len({round(d,7) for d in ds})==5,n;d=[yakin(a,v) for a in ds]
    elif tur=='nokta':
        ds=[nokta(s) for s in sik];assert len({(round(a,7),round(b,7)) for a,b in ds})==5,n;d=[es(a,v) for a in ds]
    else:
        assert len(v)>=3;d=[saglar(s,v) for s in sik]
    dg=[h for h,o in zip('ABCDE',d) if o]
    assert dg==[harf],(n,dg,harf,v)
    SORU.append((metin,sv(ic),soru_,sik,harf,cozum))
    if senaryo:SENARYO.append(n)

# ===== 1 ucgen otelemesi =====
A,B,C,A2=(-3,1),(-1,-2),(1,2),(2,4);v=(A2[0]-A[0],A2[1]-A[1])
d=Dz(-5,4,-3,5,19,o=(8,9)).poly([A,B,C]).nk(A).nk(B).nk(C).nk(A2,MAVI)
d.t(A,'A(−3, 1)',-12,-12).t(B,'B(−1, −2)',-38,4).t(C,'C',11,-6).t(A2,"A′(2, 4)",30,-6,MAVI)
ekle('ABC üçgeni ötelendiğinde A köşesi A′ noktasına geliyor.',d.o,'B köşesinin görüntüsü olan B′ noktası hangisidir?',
 ['(−6, −5)','(2, 1)','(4, 1)','(4, 5)','(6, 5)'],'C','Öteleme (+5, +3) → B′ = (−1 + 5, −2 + 3) = (4, 1)',otele(B,*v),'nokta')

# ===== 2 y eksenine gore bilinmeyenler =====
a,b=-3,2;A,B=(a-2,3),(5,b+1);assert es(dsim(A,1,0,0),B)
d=Dz(-7,7,-1,5,17,o=(-8,9)).nk(A).nk(B).seg(A,B,GR,1.2,'4 3')
d.t(A,'A(a − 2, 3)',0,-13).t(B,'B(5, b + 1)',0,-13)
ekle('A ve B noktaları y eksenine göre birbirinin simetriğidir.',d.o,'a + b kaçtır?',
 ['−9','−7','−5','−3','−1'],'E','a − 2 = −5, b + 1 = 3 → a = −3, b = 2 → a + b = −1',a+b)

# ===== 3 donme dolap (senaryo) =====
M,A,B=(1,15),(-5,6),(7,24);assert es(nsim(A,M),B)
r=dist(M,A);a,b=A[0],B[1]
d=Dz(-13,16,-1,28,6.6,o=(-7,9)).cem(M,r,'#8d939b',w=2.5)
d.seg(A,B,'#555',1.6).seg(M,(-4,0),'#8a5a33',3).seg(M,(6,0),'#8a5a33',3).nk(M,Y).nk(A).nk(B)
d.t(A,'A(a, 6)',-26,8).t(B,'B(7, b)',24,-8).t(M,'M(1, 15)',-36,-4)
ekle('Koordinat sistemine yerleştirilen bir dönme dolabın merkezi M’dir. A ve B kabinleri M’ye göre simetriktir.',d.o,'a + b kaçtır?',
 ['9','11','13','17','19'],'E','a = 2 · 1 − 7 = −5, b = 2 · 15 − 6 = 24 → a + b = 19',a+b,senaryo=True)

# ===== 4 dogru otelemesi k =====
f=lambda x:(8-x)/2;k=5
assert yakin(f(-2)-k,0)
d=Dz(-2,10,-2,6,17).dogru(-.5,4).nk((8,0)).nk((0,4))
d.t((8,0),'8',0,13).t((0,4),'4',-10,3).t((5,1.5),'d',5,-10,TUR)
ekle('Şekildeki d doğrusu 2 birim sağa ve k birim aşağı ötelendiğinde orijinden geçiyor.',d.o,'k kaçtır?',
 ['2','3','4','5','6'],'D','d: x + 2y = 8 → (x − 2) + 2(y + k) = 8; (0, 0) için k = 5',k)

# ===== 5 iki simetriden P =====
P,Px,Py,Q=(1,4),(7,4),(1,-2),(3,0)
a,b=(P[0]+Px[0])/2,(P[1]+Py[1])/2;assert es(dsim(P,1,0,-a),Px) and es(dsim(P,0,1,-b),Py)
d=Dz(-2,9,-3,6,17).nk(P).nk(Px,MAVI).nk(Py,MAVI).nk(Q,YES)
d.t(P,'P(1, 4)',24,-11).t(Px,'P₁(7, 4)',4,-13,MAVI).t(Py,'P₂(1, −2)',36,0,MAVI).t(Q,'Q(3, 0)',14,13,YES)
ekle('P noktasının x = a doğrusuna göre simetriği P₁, y = b doğrusuna göre simetriği P₂’dir.',d.o,'Q noktasının (a, b) noktasına göre simetriği hangisidir?',
 ['(1, 2)','(3, 2)','(5, 2)','(5, 0)','(8, 1)'],'C','a = 4, b = 1 → (2 · 4 − 3, 2 · 1 − 0) = (5, 2)',nsim(Q,(a,b)),'nokta')

# ===== 6 susleme (senaryo) =====
P=(1,2);v=(4,1);son=otele(P,6*v[0],6*v[1])
d=Dz(-1,13,-1,7,21)
for i in range(3):
    q=otele(P,i*v[0],i*v[1])
    d.poly([q,otele(q,2,0),otele(q,2,.8),otele(q,.8,.8),otele(q,.8,2),otele(q,0,2)]).nk(q,Y,3)
d.t(P,'P(1, 2)',2,13).t(otele(P,*v),'(5, 3)',2,13).t((11.6,6),'…',8,0,KOY,16)
ekle('Bir duvar süslemesinde her motif, bir öncekinin aynı ötelemeyle elde edilmiş kopyasıdır. İlk motifin P köşesi ile ikinci motifte ona karşılık gelen köşe şekildeki gibidir.',d.o,
 'Yedinci motifte P’ye karşılık gelen köşe hangisidir?',['(21, 7)','(24, 8)','(25, 9)','(29, 9)','(25, 8)'],'E','Bir adım (+4, +1); 6 adım: (1 + 24, 2 + 6) = (25, 8)',son,'nokta',True)

# ===== 7 iki paralel dogrunun simetri merkezi =====
kes=[m for m in(1,2,3,4,6) if all(yakin((lambda q:q[1]+2*q[0]-12)(nsim((x,4-2*x),(m,0))),0) for x in(-1,0,3))];assert len(kes)==1
d=Dz(-2,8,-2,9,15,o=(-8,9)).dogru(-2,4).dogru(-2,12,MAVI)
d.t((-.5,5),'d',-10,-2,TUR,13).t((2,8),'d′',12,-2,MAVI,13).t((2,0),'2',-8,9).t((6,0),'6',8,-9).t((0,4),'4',-10,3)
ekle('d: y = −2x + 4 doğrusunun x ekseni üzerindeki M(m, 0) noktasına göre simetriği d′: y = −2x + 12 doğrusudur.',d.o,'m kaçtır?',
 ['1','2','3','4','6'],'D','(2, 0) noktasının görüntüsü (6, 0) → M, orta nokta: m = 4',kes[0])

# ===== 8 karenin kosesi =====
A,B=(2,1),(6,4);Dd=don(B,90,A);C=otele(Dd,B[0]-A[0],B[1]-A[1])
assert yakin(dist(A,Dd),dist(A,B)) and es(C,(3,8))
d=Dz(-2,8,-1,7,21).seg(A,B,TUR,2.4).nk(A).nk(B)
d.t(A,'A(2, 1)',4,12).t(B,'B(6, 4)',10,-12)
ekle('Köşeleri saat yönünün tersine A, B, C, D sırasıyla adlandırılan ABCD karesinin [AB] kenarı şekilde verilmiştir.',d.o,'D köşesi hangisidir?',
 ['(−2, 4)','(−1, 5)','(1, 7)','(3, 8)','(5, −3)'],'B','B − A = (4, 3), 90° → (−3, 4); D = A + (−3, 4) = (−1, 5)',Dd,'nokta')

# ===== 9 simetriklerden ucgen =====
A=(5,2);B=dsim(A,1,-1,0);C=nsim(A,O)
alan=abs((B[0]-A[0])*(C[1]-A[1])-(B[1]-A[1])*(C[0]-A[0]))/2
d=Dz(-4,7,-3,5,19,o=(8,9)).dogru(1,0,YES,1.6,'5 3').nk(A).t(A,'A(5, 2)',8,-12).t((3.6,4.6),'y = x',-28,0,YES)
ekle('A(5, 2) noktasının y = x doğrusuna göre simetriği B, orijine göre simetriği C’dir.',d.o,'ABC üçgeninin alanı kaç birimkaredir?',
 ['12','15','18','21','24'],'D','B(2, 5), C(−5, −2) → alan = |(−3)(−4) − 3 · (−10)| / 2 = 21',alan)

# ===== 10 radar (senaryo) =====
A=(4*S(3),4);A2=don(A,210)
d=Dz(-10,10,-10,10,8.6,o=(-8,10)).cem(O,8,'#2f7d57',w=2).cem(O,4.6,'#a9cdb9',w=1)
d.seg(O,A,YES,2.4).nk(A).t(A,'A(4√3, 4)',34,-9)
ekle('Radar ekranındaki tarama çizgisinin ucu A’dadır. Çizgi, O etrafında saat yönünün tersine 210° dönüyor.',d.o,'Çizginin ucu hangi noktaya gelir?',
 ['(−4√3, −4)','(4, −4√3)','(−4, 4√3)','(−4, −4√3)','(4√3, −4)'],'D','30° + 210° = 240° → 8 · (cos 240°, sin 240°) = (−4, −4√3)',A2,'nokta',True)

# ===== 11 grafik: h(x) = -f(x-2)+1 =====
V=[(-3,1),(-1,4),(2,-2),(5,1)]
def fp(x):
    for p,q in zip(V,V[1:]):
        if p[0]<=x<=q[0]:return p[1]+(q[1]-p[1])*(x-p[0])/(q[0]-p[0])
    raise ValueError(x)
h=lambda x:-fp(x-2)+1
d=Dz(-4,6,-3,5,21,o=(-8,9))
for p,q in zip(V,V[1:]):d.seg(p,q,TUR,2.4)
for p in V:d.nk(p)
d.t(V[0],'(−3, 1)',-16,11).t(V[1],'(−1, 4)',-18,-10).t(V[2],'(2, −2)',0,14).t(V[3],'(5, 1)',8,-13).t((-2,2.5),'f',-10,-4,TUR,13)
ekle('Şekilde f fonksiyonunun grafiği verilmiştir. h(x) = −f(x − 2) + 1’dir.',d.o,'h(1) + h(7) kaçtır?',
 ['−5','−3','−1','3','5'],'B','h(1) = −f(−1) + 1 = −3, h(7) = −f(5) + 1 = 0 → toplam −3',h(1)+h(7))

# ===== 12 d ve y=x simetrigi =====
f=lambda x:3*x-6
p1=dsim((2,0),1,-1,0);p2=dsim((0,-6),1,-1,0);m=(p2[1]-p1[1])/(p2[0]-p1[0]);n=p1[1]-m*p1[0]
xk=(n+6)/(3-m);x1,x2=2,-n/m;alan=abs(x1-x2)*abs(f(xk))/2
d=Dz(-7,6,-6.5,5,14,o=(-8,9)).dogru(3,-6).nk((2,0)).nk((0,-6))
d.t((2,0),'2',8,11).t((0,-6),'−6',-14,0).t((3.4,4.2),'d',-10,0,TUR,13)
ekle('d doğrusunun y = x doğrusuna göre simetriği d′ doğrusudur.',d.o,'d, d′ ve x ekseni arasında kalan üçgenin alanı kaçtır?',
 ['12','16','18','24','36'],'A','d′: y = (x + 6) / 3; d ∩ d′ = (3, 3), taban 2 − (−6) = 8 → alan 8 · 3 / 2 = 12',alan)

# ===== 13 cember eksenlere teget =====
M,r=(-4,6),3;M2=(r,r);a,b=M2[0]-M[0],M2[1]-M[1]
d=Dz(-8,7,-1,10,15,o=(8,9)).cem(M,r).nk(M).t(M,'M(−4, 6)',0,-13).seg(M,(-4-r,6),Y,1.4).t((-5.5,6),'3',0,10)
ekle('M merkezli, 3 birim yarıçaplı çember (x, y) → (x + a, y + b) ötelemesiyle birinci bölgede iki eksene de teğet oluyor.',d.o,'a + b kaçtır?',
 ['4','7','10','12','14'],'A','Yeni merkez (3, 3) → a = 7, b = −3 → a + b = 4',a+b)

# ===== 14 goldeki yansima (senaryo) =====
f=lambda x:-x*x/2+4*x+2
ps=[dsim((x,f(x)),0,1,-2) for x in(0,1,4,6,8)]
d=Dz(-1,12,-1,11,16,o=None)
d.o=rc(d.m((-1,2))[0],d.m((-1,2))[1],13*d.u,3*d.u,'#dcefff')+d.o
d.seg((-1,2),(12,2),'#2f5f8a',2).egri(f,0,8,'#3f7d3a').nk((0,2),Y,3).nk((8,2),Y,3).nk((4,10),Y,3)
d.t((4,10),'(4, 10)',28,-5).t((10.6,2),'y = 2',0,-10,'#2f5f8a').t((5,.6),'göl',0,0,'#2f5f8a').t((7,7),'f',10,-2,'#3f7d3a',13)
ekle('Bir tepenin kesiti f(x) = −x²/2 + 4x + 2 eğrisidir. Gölün yüzeyi y = 2 doğrusudur.',d.o,'Tepenin sudaki yansımasının (y = 2’ye göre simetriği) denklemi hangisidir?',
 ['y = x²/2 − 4x − 2','y = x²/2 − 4x + 4','y = −x²/2 + 4x − 2','y = x²/2 + 4x + 2','y = x²/2 − 4x + 2'],'E','g(x) = 2 · 2 − f(x) = x²/2 − 4x + 2',ps,'denklem',True)

# ===== 15 dogrunun 90 derece donmesi =====
ps=[don((x,2*x-4),90) for x in(0,1,2,3)]
d=Dz(-3,6,-5,5,15,o=(-8,9)).dogru(2,-4).nk((2,0)).nk((0,-4)).t((2,0),'2',9,10).t((0,-4),'−4',-13,0).t((4,4),'d',-10,0,TUR,13)
ekle('d doğrusu O etrafında saat yönünün tersine 90° döndürülüyor.',d.o,'Elde edilen doğrunun denklemi hangisidir?',
 ['y = −x/2 + 2','y = −x/2 − 2','y = x/2 + 2','y = −2x + 4','y = x/2 − 2'],'A','(2, 0) → (0, 2), (0, −4) → (4, 0) → y = −x/2 + 2',ps,'denklem')

# ===== 16 f(2-x) kokleri =====
f=lambda x:(x+4)*(x-1)*(x-3)/6
kok=[2-r for r in(-4,1,3)];assert all(yakin(f(2-x),0) for x in kok)
d=Dz(-5.2,4.5,-3,5.6,20,o=(-8,9)).egri(f,-4.4,3.8).nk((-4,0)).nk((1,0)).nk((3,0))
d.t((-4,0),'−4',-12,-9).t((1,0),'1',-5,12).t((3,0),'3',9,10).t((-2.2,f(-2.2)),'f',0,-13,TUR,13)
ekle('Şekilde grafiği verilen f fonksiyonu x eksenini yalnız −4, 1 ve 3 apsisli noktalarda kesiyor. g(x) = f(2 − x)’tir.',d.o,'g(x) = 0 denkleminin kökleri toplamı kaçtır?',
 ['−2','0','2','4','6'],'E','2 − x ∈ {−4, 1, 3} → x ∈ {6, 1, −1} → toplam 6',sum(kok))

# ===== 17 karsilikli aynalar (senaryo) =====
P=(3,2);son=dsim(dsim(dsim(P,1,0,-7),1,0,-1),1,0,-7);assert es(son,(23,2))
d=Dz(-1,9,-1,5,25,o=(-8,9)).seg((1,-.6),(1,4),'#5b7a94',4).seg((7,-.6),(7,4),'#5b7a94',4).nk(P)
d.t(P,'P(3, 2)',2,-11).t((1,4),'x = 1',0,-8,'#5b7a94').t((7,4),'x = 7',0,-8,'#5b7a94')
ekle('x = 1 ve x = 7 doğrularında birer düz ayna var. P noktasının sırasıyla x = 7, x = 1 ve yine x = 7 doğrusuna göre simetriği alınıyor.',d.o,'Son görüntü hangi noktadır?',
 ['(−9, 2)','(11, 2)','(15, 2)','(19, 2)','(23, 2)'],'E','(3, 2) → (11, 2) → (−9, 2) → (2 · 7 + 9, 2) = (23, 2)',son,'nokta',True)

# ===== 18 dogrunun y=x+3'e gore simetrigi =====
ps=[dsim((x,2*x),1,-1,3) for x in(-1,0,2,4)]
d=Dz(-5,6.5,-3,7,16,o=(8,9)).dogru(2,0).dogru(1,3,YES,1.8,'6 4')
d.t((3,6),'y = x + 3',36,6,YES).t((2,4),'d: y = 2x',34,2,TUR)
ekle('d doğrusunun y = x + 3 doğrusuna göre simetriği alınıyor.',d.o,'Elde edilen doğrunun denklemi hangisidir?',
 ['x − 2y + 9 = 0','x − 2y − 9 = 0','x − 2y + 3 = 0','2x − y + 9 = 0','x + 2y − 9 = 0'],'A','x → y − 3, y → x + 3: x + 3 = 2(y − 3) → x − 2y + 9 = 0',ps,'denklem')

# ===== 19 donme acisinin oranlari =====
A,A2=(7,1),(5,5);al=math.atan2(3,4);assert es(don(A,math.degrees(al)),A2)
d=Dz(-1,9,-1,7,23,o=(-8,9)).seg(O,A,TUR,2.2).seg(O,A2,MAVI,2.2).nk(A).nk(A2,MAVI)
a0=math.atan2(1,7)
q=[d.m((3*math.cos(a0+al*i/30),3*math.sin(a0+al*i/30))) for i in range(31)]
d.o+=f'<polyline points="{" ".join("%.1f %.1f"%p for p in q)}" fill="none" stroke="{YES}" stroke-width="1.6"/>'
d.t((3.7*math.cos(a0+al/2),3.7*math.sin(a0+al/2)),'α',0,4,YES,13).t(A,'A(7, 1)',8,-12).t(A2,"A′(5, 5)",0,-12,MAVI)
ekle('A noktası O etrafında saat yönünün tersine α dar açısı kadar döndürülünce A′ noktasına geliyor.',d.o,'sin α + cos α toplamı kaçtır?',
 ['1/5','24/25','7/5','8/5','9/5'],'C','7 cos α − sin α = 5, cos α + 7 sin α = 5 → cos α = 4/5, sin α = 3/5',math.sin(al)+math.cos(al))

# ===== 20 kagit katlama (senaryo) =====
A,B=(1,7),(7,3);M=ara(A,B,.5);m=-(B[0]-A[0])/(B[1]-A[1]);n=M[1]-m*M[0]
ps=[(x,m*x+n) for x in(0,2,4,6)]
assert all(es(dsim(A,m,-1,n),B) for _ in ps)
d=Dz(-1,10,-1,10,17,o=(-8,9));d.o+=cok([d.m(p) for p in((0,0),(9,0),(9,9),(0,9))],'none','#b9a98c',2)
d.nk(A).nk(B).t(A,'A(1, 7)',24,-13).t(B,'B(7, 3)',0,13)
ekle('Koordinat sistemine yerleştirilen bir kâğıt, A noktası B noktasının üstüne gelecek biçimde katlanıyor.',d.o,'Kat izinin üzerinde bulunduğu doğru hangisidir?',
 ['3x − 2y − 2 = 0','3x − 2y + 2 = 0','2x + 3y − 23 = 0','3x + 2y − 22 = 0','2x − 3y + 7 = 0'],'A','Orta nokta (4, 5), eğim 3/2 → 3x − 2y − 2 = 0',ps,'denklem',True)

# ===== 21 tersine bileske =====
son=(3,7)
def zincir(p):return otele(dsim(don(p,90),0,1,0),0,2)
A=don(dsim(otele(son,0,-2),0,1,0),-90);assert es(zincir(A),son)
def kut(x,y,w,a_,b_):return rc(x,y,w,38,'#fff4e8','#c9752f',6)+tx(x+w/2,y+12,a_,KOY,11)+tx(x+w/2,y+27,b_,KOY,11)
def okc(p,q):
    u=((q[0]-p[0])/dist(p,q),(q[1]-p[1])/dist(p,q))
    return ln(p,q,GR,1.6)+f'<polygon points="{q[0]:.1f} {q[1]:.1f} {q[0]-7*u[0]-3.5*u[1]:.1f} {q[1]-7*u[1]+3.5*u[0]:.1f} {q[0]-7*u[0]+3.5*u[1]:.1f} {q[1]-7*u[1]-3.5*u[0]:.1f}" fill="{GR}"/>'
ic=(tx(10,19,'A',TUR,14)+okc((20,19),(36,19))+kut(38,0,74,'90°','döndür')+okc((114,19),(130,19))+kut(132,0,86,'x eksenine','göre simetri')
    +okc((220,19),(236,19))+kut(238,0,66,'2 birim','yukarı')+okc((271,40),(271,56))+tx(271,68,'A′(3, 7)',MAVI,13))
ekle('A noktasına, O etrafında saat yönünün tersine 90° dönme ile başlayan üç dönüşüm sırayla uygulanıyor.',ic,'A noktası hangisidir?',
 ['(−5, 3)','(−5, −3)','(5, −3)','(5, 3)','(−9, −3)'],'B','Geriye: (3, 5) → (3, −5) → saat yönünde 90°: (−5, −3)',A,'nokta')

# ===== 22 iki cember arasi =====
M,r=(5,-1),2;M2=dsim(M,1,1,0);enk=dist(M,M2)-2*r;assert enk>0
d=Dz(-2,8,-4,4,21,o=(-8,9)).cem(M,r).nk(M).dogru(-1,0,YES,1.8,'6 4')
d.t(M,'(5, −1)',4,13).t((-1.5,1.5),'y = −x',-26,4,YES)
ekle('(x − 5)² + (y + 1)² = 4 çemberinin y = −x doğrusuna göre simetriği alınıyor.',d.o,'Biri ilk çember, diğeri görüntüsü üzerinde olan iki nokta arasındaki uzaklık en az kaçtır?',
 ['4√2 − 2','4√2 − 4','4 − 2√2','4√2','8 − 4√2'],'B','Yeni merkez (1, −5), merkezler arası 4√2 → 4√2 − 4',enk)

# ===== 23 iki simetri = tek donme =====
T=[(2,.6),(4.4,.6),(4.4,2)]
bil=lambda p:dsim(dsim(p,0,1,0),1,-1,0)
aci=[x for x in(45,90,135,180,270) if all(es(don(p,x),bil(p)) for p in T)];assert len(aci)==1
d=Dz(-3,6,-2,5,22,o=(8,9)).poly(T).dogru(1,0,YES,1.8,'6 4').t((3.6,4.4),'y = x',-28,-2,YES)
ekle('Bir şekle önce x eksenine göre, sonra y = x doğrusuna göre simetri uygulanıyor.',d.o,'Sonuç, şeklin O etrafında saat yönünün tersine kaç derece döndürülmesiyle aynıdır?',
 ['45°','90°','135°','180°','270°'],'B','(x, y) → (x, −y) → (−y, x), bu 90° dönmedir.',aci[0])

# ===== 24 vinc (senaryo) =====
A,A2=(7,1),(1,5)
# A2 - M = R90(A - M) denklem sisteminin cozumu
M=(((A[0]+A2[0])-(A2[1]-A[1]))/2,((A[1]+A2[1])+(A2[0]-A[0]))/2)
assert es(don(A,90,M),A2)
d=Dz(-1,9,-1,7,22,o=(-8,9)).nk(A).nk(A2,MAVI).t(A,'A(7, 1)',8,-12).t(A2,"A′(1, 5)",6,-12,MAVI)
ekle('Üstten görünümde bir vinç kolu M noktası etrafında saat yönünün tersine 90° dönünce ucundaki yük A’dan A′ noktasına geliyor.',d.o,'M noktası hangisidir?',
 ['(2, 0)','(0, 2)','(4, 3)','(3, −1)','(6, 8)'],'A','(1 − p, 5 − q) = (q − 1, 7 − p) → p + q = 2, p − q = 2 → M(2, 0)',M,'nokta',True)

# ===== 25 goruntusu x ekseninde olan nokta =====
a=-3;A=(a,4);A2=dsim(A,2,-1,0);assert es(A2,(5,0))
# A sematik yerde cizilir (gercek apsis degil)
d=Dz(-6,5,-2,7,19,o=(8,9)).dogru(2,0,YES,1.8,'6 4').seg((-5.4,4),(0,4),GR,1.2,'3 3').nk((-4.4,4))
d.t((-4.4,4),'A(a, 4)',0,-11).t((0,4),'4',10,4).t((3,6),'y = 2x',24,0,YES)
ekle('A(a, 4) noktasının y = 2x doğrusuna göre simetriği x ekseni üzerindedir.',d.o,'a kaçtır?',
 ['−6','−5','−4','−3','−2'],'D','A′(b, 0): orta nokta doğruda → a + b = 2; eğim −1/2 → b − a = 8 → a = −3',a)

# ===== 26 oyun karakteri (senaryo) =====
A=(3,1);p=A
for _ in range(2027):p=otele(don(p,90),2,0);p=(round(p[0]),round(p[1]))
d=Dz(-3,6,-3,5,20,o=(-8,9))
q=d.m(A);d.o+=f'<circle cx="{q[0]:.1f}" cy="{q[1]:.1f}" r="9" fill="#7b4fc4"/><circle cx="{q[0]-3:.1f}" cy="{q[1]-2:.1f}" r="2" fill="#fff"/><circle cx="{q[0]+3:.1f}" cy="{q[1]-2:.1f}" r="2" fill="#fff"/>'
d.t(A,'A(3, 1)',8,-19)
ekle('Bir oyun karakteri A noktasından başlıyor. Her hamlede O etrafında saat yönünün tersine 90° döndürülüp 2 birim sağa öteleniyor.',d.o,'2027. hamlenin sonunda karakter hangi noktadadır?',
 ['(3, 1)','(1, 3)','(1, −1)','(−1, 1)','(4055, 1)'],'C','(1, 3), (−1, 1), (1, −1), (3, 1): 4 hamlede başa döner; 2027 → 3. hamle',p,'nokta',True)

# ===== 27 parabolun noktaya gore simetrigi =====
f=lambda x:x*x-6*x+11;P=(1,4)
for x in(0,2,3,5):
    q=nsim((x,f(x)),P);assert yakin(q[1],-q[0]**2-2*q[0]+5)
g0=nsim((2,f(2)),P);assert yakin(g0[0],0)
d=Dz(-2,7,-1,9,23,o=(-8,9)).egri(f,.5,5.4).nk(P,YES)
d.t(P,'P(1, 4)',45,4,YES).t((5,f(5)),'f',12,4,TUR,13)
ekle('f(x) = x² − 6x + 11 parabolünün P(1, 4) noktasına göre simetriği g fonksiyonunun grafiğidir.',d.o,'g(0) kaçtır?',
 ['3','5','7','9','11'],'B','g(x) = 8 − f(2 − x) → g(0) = 8 − f(2) = 8 − 3 = 5',g0[1])

# ===== 28 lazer ve ayna (senaryo) =====
A,B=(1,6),(-1,4);A2=dsim(A,1,-1,1)
m=(B[1]-A2[1])/(B[0]-A2[0]);x=(A2[1]-m*A2[0]-1)/(1-m);P=(x,x+1)
top=lambda t:dist(A,(t,t+1))+dist((t,t+1),B)
assert all(top(x)<=top(x+k/50)+1e-12 for k in range(-200,201))
d=Dz(-3,5,-1,7,23,o=(8,9)).dogru(1,1,'#5b7a94',4).nk(A).nk(B,MAVI)
d.t(A,'A(1, 6)',8,-12).t(B,'B(−1, 4)',-12,-12,MAVI).t((3,2),'ayna: y = x + 1',18,0,'#5b7a94',11)
ekle('A’dan çıkan ışık ışını, y = x + 1 doğrusu üzerindeki düz aynada P noktasında yansıyıp B’den geçiyor.',d.o,'P noktası hangisidir?',
 ['(0, 1)','(1, 2)','(3/2, 5/2)','(2, 3)','(3, 4)'],'D','A’nın aynaya göre simetriği A′(5, 2); A′B doğrusu aynayı P(2, 3)’te keser.',P,'nokta',True)

# ===== 29 en kucuk cevre =====
A=(3,1);A1,A2=dsim(A,0,1,0),dsim(A,1,-1,0);enk=dist(A1,A2)
cev=lambda a,c_:dist(A,(a,0))+dist((a,0),(c_,c_))+dist((c_,c_),A)
kaba=min(cev(i/100,j/100) for i in range(100,401) for j in range(50,351));assert enk-1e-9<=kaba<enk+1e-3
d=Dz(-1,6,-2,5,26,o=(8,9)).dogru(1,0,YES,1.8,'6 4').nk(A).t(A,'A(3, 1)',22,-9).t((3.8,4.4),'y = x',-28,-2,YES)
ekle('Bir köşesi A olan ABC üçgeninin B köşesi x ekseni, C köşesi y = x doğrusu üzerindedir.',d.o,'ABC üçgeninin çevresi en az kaçtır?',
 ['√10','4','2√5','2√6','6'],'C','A₁(3, −1), A₂(1, 3) → çevre ≥ |A₁A₂| = 2√5',enk)

# ===== 30 bilardo (senaryo) =====
A,B=(3,6),(9,3);A1,B1=dsim(A,1,0,0),dsim(B,0,1,0);boy_=dist(A1,B1)
ky=ara(A1,B1,-A1[0]/(B1[0]-A1[0]));kx=ara(A1,B1,A1[1]/(A1[1]-B1[1]))
P,Q=ky,(kx[0],0);assert 0<P[1]<8 and 0<Q[0]<12 and yakin(dist(A,P)+dist(P,Q)+dist(Q,B),boy_)
d=Dz(-1,13.5,-1,10,17,o=(-8,9))
d.o+=cok([d.m(p) for p in((0,0),(12,0),(12,8),(0,8))],'#d9efdf','#7a4a20',5)
for p,c_,ad in((A,'#fff','A(3, 6)'),(B,'#f2c230','B(9, 3)')):
    q=d.m(p);d.o+=f'<circle cx="{q[0]:.1f}" cy="{q[1]:.1f}" r="7" fill="{c_}" stroke="{KOY}" stroke-width="1.4"/>';d.t(p,ad,0,-17)
ekle('Koordinat sistemine yerleştirilen bilardo masasında A’daki top önce y ekseni, sonra x ekseni üzerindeki banda çarpıp B’ye ulaşıyor. Birim dm’dir; top banttan eşit açıyla yansıyor.',d.o,
 'Topun aldığı yol kaç dm’dir?',['12','13','15','16','18'],'C','A′(−3, 6), B′(9, −3) → yol = |A′B′| = √(12² + 9²) = 15',boy_,senaryo=True)

# ---------- sayfa ----------
assert len(SORU)==30 and len(SENARYO)==10,SENARYO
def olc(sorular):
    svgs=[z[1] for z in sorular]
    with tempfile.TemporaryDirectory() as t:
        json.dump(svgs,open(t+'/i.json','w'))
        env=dict(os.environ,NODE_PATH=os.environ.get('NODE_PATH','/opt/node-tools/node_modules'))
        r=subprocess.run(['node',os.path.join(D,'olc.js'),t+'/i.json'],env=env,capture_output=True,text=True,check=True)
    return json.loads(r.stdout)
BOYLAR={27:196,3:196,14:196,28:188,29:186,30:192}
for i,m in enumerate(olc(SORU)):
    x,y,w,h=m['kutu'];x,y,w,h=x-3,y-3,w+6,h+6
    k_=min(1,326/w,BOYLAR.get(i+1,152)/h)
    z=list(SORU[i]);z[1]=z[1].replace('class="sk" data-n="0"',f'viewBox="{x:.1f} {y:.1f} {w:.1f} {h:.1f}" width="{w*k_:.1f}" height="{h*k_:.1f}"');SORU[i]=tuple(z)
    if m['sorun']:print('soru',i+1,m['sorun'])
    if '-v' in sys.argv:print('soru',i+1,'w=%.0f h=%.0f k=%.2f'%(w,h,k_))
print(Counter(z[4] for z in SORU),''.join(z[4] for z in SORU))
KIRLAR=()
H=test_sayfa('Dönüşüm Geometrisi','ayt-donusum-geometrisi-yeni-nesil-test',
 'Öteleme&nbsp;• Simetri&nbsp;• Dönme&nbsp;• Grafik dönüşümleri&nbsp;• Bileşke&nbsp;ve&nbsp;en&nbsp;kısa&nbsp;yol',SORU,kir=KIRLAR)
H=H.replace('TYT Geometri','AYT Geometri')
p=H.split('<div class="siklar">')
for i in range(1,len(p)):
    u=max(len(o) for o in SORU[i-1][3])
    k_=5 if u<=6 else 3 if u<=11 else 2 if u<=26 else 1
    p[i]=f'<div class="siklar" style="grid-template-columns:repeat({k_},1fr)">'+p[i]
H=p[0]+''.join(p[1:])
H=H.replace('</style></head>','.sik{white-space:nowrap}.siklar{column-gap:6px!important}</style></head>')
open(os.path.join(D,'test.html'),'w',encoding='utf-8').write(H)
