"""AYT Çemberin Analitiği yeni nesil test üreticisi. Kullanım: python3 uret.py [-v]  ->  test.html
Her cevap hesaplanıp assert ile denetlenir, beş şık tek tek sınanır (yalnız biri doğru); şekil yazıları boş yere yerleştirilir, olc.js ile ölçülür."""
import os,sys,math,re,json,subprocess,tempfile
from collections import Counter
from PIL import ImageFont
D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(D,'..','geo-akis'))
from sekil import *

S=math.sqrt;dist=math.dist;O=(0,0);PI=math.pi
MAVI,TUR,YES=CA,CC,CB
GRI,EKS='#6f665e','#8a8178'
def yakin(a,b):return abs(a-b)<1e-7
def es(a,b):assert yakin(a,b),(a,b);return True
def uz_dogru(p,A,B,C):return abs(A*p[0]+B*p[1]+C)/math.hypot(A,B)
def cp(m,r,ac):return (m[0]+r*math.cos(math.radians(ac)),m[1]+r*math.sin(math.radians(ac)))

_F={}
def gen(m,z,f):
    k=(z,f)
    if k not in _F:_F[k]=ImageFont.truetype(f'/usr/share/fonts/truetype/dejavu/DejaVu{"Serif" if f=="Serif" else "Sans"}-Bold.ttf',int(z*10))
    return _F[k].getlength(m)/10
def kes_dk(p,q,k):
    t0,t1=0.,1.
    for i in (0,1):
        d=q[i]-p[i]
        if abs(d)<1e-12:
            if not k[i]<=p[i]<=k[i+2]:return False
        else:
            a,b=sorted(((k[i]-p[i])/d,(k[i+2]-p[i])/d));t0,t1=max(t0,a),min(t1,b)
    return t0<=t1

# ---------- duzlem (olcek iki eksende ayni; yazilar cakismayacak yere konur) ----------
class Dz:
    def __init__(s,x0,x1,y0,y1,u,eksen=True,O=True):
        s.x0,s.x1,s.y0,s.y1,s.u=x0,x1,y0,y1,u;s.o='';s.sg=[];s.cr=[];s.nks=[];s.et=[]
        if eksen:
            for a,b in (((x0,0),(x1,0)),((0,y0),(0,y1))):
                s.seg(a,b,EKS,1.3);s.ucu(a,b,EKS)
            s.t((x1,0),'x',EKS,11,(-2,11),'Serif');s.t((0,y1),'y',EKS,11,(10,2),'Serif')
            if O:s.t((0,0),'O',EKS,10.5,(-9,10),'Serif')
    def m(s,p):return (p[0]*s.u,-p[1]*s.u)
    def ic(s,p):assert s.x0-1e-9<=p[0]<=s.x1+1e-9 and s.y0-1e-9<=p[1]<=s.y1+1e-9,(p,s.x0,s.x1,s.y0,s.y1)
    def pl(s,a,b,c_,w,d=''):s.o+=ln(a,b,c_,w,d);s.sg.append((a,b,w))
    def seg(s,p,q,c_=KOY,w=2,d=''):s.ic(p);s.ic(q);s.pl(s.m(p),s.m(q),c_,w,d);return s
    def ucu(s,p,q,c_):
        a,b=s.m(p),s.m(q);L=dist(a,b);u=((b[0]-a[0])/L,(b[1]-a[1])/L)
        v=[(b[0]+5*u[0],b[1]+5*u[1]),(b[0]-3*u[0]-3.8*u[1],b[1]-3*u[1]+3.8*u[0]),(b[0]-3*u[0]+3.8*u[1],b[1]-3*u[1]-3.8*u[0])]
        s.o+=f'<polygon points="{" ".join("%.1f %.1f"%x for x in v)}" fill="{c_}"/>';s.sg+=[(v[0],v[1],2),(v[0],v[2],2),(v[1],v[2],2)]
    def nk(s,p,c_=KOY,r=3.6):
        s.ic(p);q=s.m(p);s.o+=f'<circle cx="{q[0]:.1f}" cy="{q[1]:.1f}" r="{r}" fill="{c_}"/>';s.nks.append((q,r));return s
    def cem(s,m,r,c_=TUR,w=2.4,d=''):
        s.ic((m[0]-r,m[1]-r));s.ic((m[0]+r,m[1]+r));q=s.m(m)
        s.o+=f'<circle cx="{q[0]:.1f}" cy="{q[1]:.1f}" r="{r*s.u:.1f}" fill="none" stroke="{c_}" stroke-width="{w}"{f" stroke-dasharray=\"{d}\"" if d else ""}/>';s.cr.append((q,r*s.u,w));return s
    def yay(s,m,r,a0,a1,c_=TUR,w=2.6,d=''):
        n=int(abs(a1-a0)/3)+2;ps=[cp(m,r,a0+(a1-a0)*i/n) for i in range(n+1)]
        for p,q in zip(ps,ps[1:]):s.seg(p,q,c_,w,d)
        return s
    def dogru(s,A,B,C,c_=MAVI,w=2,d=''):
        "Ax+By=C dogrusunun pencere icindeki parcasi"
        ps=[]
        if B:
            for x in(s.x0,s.x1):
                y=(C-A*x)/B
                if s.y0-1e-9<=y<=s.y1+1e-9:ps.append((x,min(max(y,s.y0),s.y1)))
        if A:
            for y in(s.y0,s.y1):
                x=(C-B*y)/A
                if s.x0-1e-9<=x<=s.x1+1e-9:ps.append((min(max(x,s.x0),s.x1),y))
        ps.sort();return s.seg(ps[0],ps[-1],c_,w,d)
    def dik(s,p,a,b,k=8):
        p_,a_,b_=s.m(p),s.m(a),s.m(b)
        u=lambda q:((q[0]-p_[0])/dist(p_,q)*k,(q[1]-p_[1])/dist(p_,q)*k);A,B=u(a_),u(b_)
        assert abs(A[0]*B[0]+A[1]*B[1])<1e-6
        v=[(p_[0]+A[0],p_[1]+A[1]),(p_[0]+A[0]+B[0],p_[1]+A[1]+B[1]),(p_[0]+B[0],p_[1]+B[1])]
        s.pl(v[0],v[1],KOY,1.2);s.pl(v[1],v[2],KOY,1.2);return s
    def t(s,p,m,c_=KOY,z=11.5,pref=(0,-12),f='Sans'):
        s.et.append((s.m(p),m,c_,z,pref,f));return s
    def serbest(s,k,pay):
        k=(k[0]-pay,k[1]-pay,k[2]+pay,k[3]+pay)
        for a,b,w in s.sg:
            if kes_dk(a,b,(k[0]-w/2,k[1]-w/2,k[2]+w/2,k[3]+w/2)):return False
        for q,r,w in s.cr:
            yk=math.hypot(max(k[0]-q[0],0,q[0]-k[2]),max(k[1]-q[1],0,q[1]-k[3]))
            uzak=max(dist(q,(x,y)) for x in(k[0],k[2]) for y in(k[1],k[3]))
            if yk<=r+w/2 and uzak>=r-w/2:return False
        for q,r in s.nks:
            if math.hypot(max(k[0]-q[0],0,q[0]-k[2]),max(k[1]-q[1],0,q[1]-k[3]))<r:return False
        return True
    def son(s):
        kutular=[];out=''
        W=(s.x0*s.u-24,-s.y1*s.u-18,s.x1*s.u+24,-s.y0*s.u+18)
        for q,m,c_,z,pref,f in s.et:
            w=gen(m,z,f);h=z*.98
            adaylar=[pref]+sorted(((r*math.cos(a*math.pi/12),r*math.sin(a*math.pi/12)) for r in range(8,31,2) for a in range(24)),key=lambda d:dist(d,pref))
            for dx,dy in adaylar:
                cx,cy=q[0]+dx,q[1]+dy;k=(cx-w/2,cy-h/2,cx+w/2,cy+h/2)
                if k[0]<W[0] or k[1]<W[1] or k[2]>W[2] or k[3]>W[3]:continue
                if s.serbest(k,2.2) and all(k[2]+3<a[0] or a[2]+3<k[0] or k[3]+2<a[1] or a[3]+2<k[1] for a in kutular):break
            else:raise AssertionError('yazıya yer yok: %s (soru %d)'%(m,len(SORU)+1))
            if dist((dx,dy),pref)>9 and '-v' in sys.argv:print('kaydı soru',len(SORU)+1,m,[round(v) for v in pref],'->',round(dx),round(dy))
            kutular.append(k);out+=tx(cx,cy,m,c_,z,f)
        return f'<svg class="sk" data-n="0" xmlns="http://www.w3.org/2000/svg">{s.o+out}</svg>'

# ---------- sik denetimi ----------
def ifade(s):
    s=s.replace('−','-').replace('²','**2')
    s=re.sub(r'√(\d+)',r'S(\1)',s)
    return re.sub(r'(?<=[0-9xy)])(?=[xyS(π])','*',s).replace('π','PI')
def say(s,**k):return eval(ifade(s),{'S':S,'PI':PI},k)
def nokta(s):
    a,b=s[1:-1].split(', ');return (say(a),say(b))
def saglar(s,ps):
    l,r=s.split('=')
    return all(yakin(say(l,x=p[0],y=p[1]),say(r,x=p[0],y=p[1])) for p in ps)

SORU=[];SENARYO=[]
def ekle(metin,d,soru_,sik,harf,cozum,v,tur='sayi',senaryo=False):
    n=len(SORU)+1
    assert len(sik)==5 and len(set(sik))==5,n
    if tur=='sayi':
        ds=[say(s) for s in sik];assert ds==sorted(ds) and len({round(x,7) for x in ds})==5,(n,ds);dg_=[yakin(a,v) for a in ds]
    elif tur=='nokta':
        ds=[nokta(s) for s in sik];assert len({(round(a,7),round(b,7)) for a,b in ds})==5,n;dg_=[yakin(a[0],v[0]) and yakin(a[1],v[1]) for a in ds]
    else:
        assert len(v)>=3;dg_=[saglar(s,v) for s in sik]
    dg=[h for h,o in zip('ABCDE',dg_) if o]
    assert dg==[harf],(n,dg,harf,v)
    SORU.append((metin,d.son(),soru_,sik,harf,cozum))
    if senaryo:SENARYO.append(n)
def cevre(m,r):return [cp(m,r,a) for a in(10,100,200,290)]

# ===== 1 grafikten denklem =====
M,r=(2,-2),3;es(M[0]-r,-1);es(M[0]+r,5);es(M[1]+r,1)
d=Dz(-3,7,-5,3.6,19).cem(M,r)
for a,b in(((-1,-2),(-1,0)),((5,-2),(5,0)),((0,1),(2,1))):d.seg(a,b,GRI,1.2,'4 3')
d.t((-1,0),'−1',KOY,11.5,(-9,-9)).t((5,0),'5',KOY,11.5,(9,-9)).t((0,1),'1',KOY,11.5,(-10,0))
ekle('Şekildeki kesikli çizgiler, ucundaki noktalarda çembere teğettir.',d,'Çemberin denklemi hangisidir?',
 ['(x − 2)² + (y + 2)² = 9','(x + 2)² + (y − 1)² = 9','(x − 2)² + (y + 2)² = 3','(x − 2)² + (y − 1)² = 9','(x − 1)² + (y + 3)² = 9'],'A',
 'Merkez (2, −2), r = 3 → (x − 2)² + (y + 2)² = 9',cevre(M,r),'denklem')

# ===== 2 cevreden m =====
m=-6;M=(-3,1);r=S(9+1-m);es(2*PI*r,8*PI)
d=Dz(-8,3,-4,6,16).cem(M,r).nk(M,TUR).t(M,'M',TUR,11.5,(-10,-8))
ekle('Denklemi x² + y² + 6x − 2y + m = 0 olan çemberin çevresi 8π birimdir.',d,'m kaçtır?',
 ['−8','−6','−4','6','8'],'B','r = 4; M(−3, 1) → 9 + 1 − m = 16 → m = −6',m)

# ===== 3 logo (senaryo) =====
M,r=(4,-1),S(16+1-8);es(r,3)
d=Dz(0,8,-5,3,18,False)
for a,b in(((1,-4),(7,-4)),((7,-4),(7,2)),((7,2),(1,2)),((1,2),(1,-4))):d.seg(a,b,KOY,2)
d.cem(M,r)
ekle('Bir logo çizimindeki x² + y² − 8x + 2y + 8 = 0 çemberi, kare çerçevenin dört kenarına da teğettir.',d,'Karenin alanı kaç birimkaredir?',
 ['9','16','25','36','64'],'D','r² = 16 + 1 − 8 = 9 → kenar 2r = 6 → alan 36',(2*r)**2,senaryo=True)

# ===== 4 merkezden a, b, r =====
M=(2,3);a,b=-2*M[0],-2*M[1];r=S(4+9+12)
d=Dz(-4,8,-3,9,13).cem(M,r).nk(M,TUR).t(M,'M(2, 3)',TUR,11,(0,13))
ekle('Şekildeki M merkezli çemberin denklemi x² + y² + ax + by − 12 = 0’dır. Yarıçapı r’dir.',d,'a + b + r kaçtır?',
 ['−7','−5','−3','5','15'],'B','a = −4, b = −6, r² = 4 + 9 + 12 = 25 → a + b + r = −5',a+b+r)

# ===== 5 alani ikiye bolen dogru =====
M,r=(2,-3),S(4+9+1);k=2;es(3*M[0]+k*M[1],0)
d=Dz(-3,7,-8,3,15).cem(M,r).dogru(3,2,0).nk(M,TUR).t(M,'M',TUR,11.5,(10,6)).t((-1.6,2.4),'d',MAVI,12,(-10,0))
ekle('d: 3x + ky = 0 doğrusu, x² + y² − 4x + 6y − 1 = 0 çemberinin belirttiği daireyi alanları eşit iki parçaya ayırıyor.',d,'k kaçtır?',
 ['−2','−1','1','2','3'],'D','d merkezden geçer: M(2, −3) → 6 − 3k = 0 → k = 2',k)

# ===== 6 eksenleri kestigi noktalar =====
M,r=(4,-3),5;A,B=(8,0),(0,-6);es(dist(A,M),r);es(dist(B,M),r);es(dist(O,M),r)
d=Dz(-2,11,-9,3.4,13).cem(M,r).nk(A).nk(B).seg(A,B,MAVI,2).t(A,'A',KOY,11.5,(10,-9)).t(B,'B',KOY,11.5,(-11,8))
ekle('x² + y² − 8x + 6y = 0 çemberi, eksenleri O noktasından başka A ve B noktalarında kesiyor.',d,'|AB| kaç birimdir?',
 ['5','6','7','8','10'],'E','y = 0 → x = 8; x = 0 → y = −6 → |AB| = √(64 + 36) = 10',dist(A,B))

# ===== 7 fiskiye (senaryo) =====
M,r=(1,2),4;say_=len([x for x in range(-20,21) if (x-1)**2+4<=16])
d=Dz(-5,7,-3,7,15).cem(M,r,'#2f86c9',2,'5 3').nk(M,MAVI).seg(M,cp(M,r,40),GRI,1.4).t(M,'F(1, 2)',KOY,11,(0,-11)).t(ara(M,cp(M,r,40),.6),'4',KOY,11.5,(6,9))
ekle('F’deki fıskiye 4 birim uzağa kadar suluyor. x ekseni boyunca apsisi tam sayı olan her noktada bir fidan vardır.',d,'Bu fidanlardan kaç tanesi sulanır?',
 ['7','8','9','10','11'],'A','(x − 1)² + 2² ≤ 16 → |x − 1| ≤ √12 → x = −2, …, 4: 7 fidan',say_,senaryo=True)

# ===== 8 y eksenine teget, k =====
k=4;M=(5,-2);r=S(25+4-k);es(r,abs(M[0]))
d=Dz(-2,11.5,-8.5,4,13).cem(M,r).nk(M,TUR).nk((0,-2),MAVI).t(M,'M',TUR,11.5,(9,-9))
ekle('x² + y² − 10x + 4y + k = 0 çemberi y eksenine teğettir.',d,'k kaçtır?',
 ['−4','0','4','21','25'],'C','M(5, −2), r = 5 → 25 + 4 − k = 25 → k = 4',k)

# ===== 9 tunel (senaryo) =====
h=S(25-9);es(h,4)
d=Dz(-6,6,-1,6,19,False).yay(O,5,0,180,'#6b6b6b',3).seg((-5.8,0),(5.8,0),KOY,2).seg((0,0),(0,5),GRI,1.2,'5 4')
for a,b in(((0,0),(0,h)),((0,h),(3,h)),((3,h),(3,0))):d.seg(a,b,MAVI,2.4)
d.seg((-5,-.7),(5,-.7),GRI,1.1).seg((-5,-.95),(-5,-.45),GRI,1.1).seg((5,-.95),(5,-.45),GRI,1.1).t((0,-.7),'10 m',KOY,11,(0,11))
d.t((1.5,0),'3 m',KOY,11,(0,-10))
ekle('Ağzı yarım çember olan tünelin taban genişliği 10 m’dir. Eni 3 m olan dikdörtgen kesitli araç, bir yanı tam orta çizgide olacak biçimde giriyor; üst köşesi kemere değiyor.',d,'Aracın yüksekliği kaç metredir?',
 ['2','3','7/2','4','9/2'],'D','x² + y² = 25, x = 3 → y = 4',h,senaryo=True)

# ===== 10 kesisim ve OAB alani =====
A,B=(3,4),(-4,-3)
for p in(A,B):es(dist(p,O),5);es(p[1],p[0]+1)
alan=abs(A[0]*B[1]-A[1]*B[0])/2
d=Dz(-6.5,7,-6.5,6.5,13,O=False).cem(O,5).dogru(-1,1,1).seg(O,A,GRI,1.6).seg(O,B,GRI,1.6).nk(A).nk(B).t(A,'A',KOY,11.5,(11,3)).t(B,'B',KOY,11.5,(-11,0)).t(O,'O',EKS,10.5,(9,10),'Serif')
ekle('y = x + 1 doğrusu x² + y² = 25 çemberini A ve B noktalarında kesiyor.',d,'OAB üçgeninin alanı kaç birimkaredir?',
 ['3/2','2','5/2','3','7/2'],'E','x² + (x + 1)² = 25 → A(3, 4), B(−4, −3) → alan |3 · (−3) − 4 · (−4)| / 2 = 7/2',alan)

# ===== 11 gol ve yol (senaryo) =====
M,r=(1,2),3;yol=(uz_dogru(M,3,4,-36)-r)*100
d=Dz(-3,13,-2,8,17).cem(M,r,'#2f86c9').dogru(3,4,36,KOY,3).nk(M,MAVI).t(M,'M(1, 2)',KOY,10.5,(0,-12)).t((4,6),'3x + 4y = 36',KOY,11,(46,-7)).t((-.3,4),'göl',MAVI,11.5,(0,-12))
ekle('M merkezli, 3 birim yarıçaplı dairesel gölün kıyısından şekildeki düz yola en kısa iskele yapılacaktır. 1 birim 100 m’dir.',d,'İskele kaç metre olur?',
 ['50','100','200','300','500'],'C','d = |3 + 8 − 36| / 5 = 5 → 5 − 3 = 2 birim = 200 m',yol,senaryo=True)

# ===== 12 kirisin orta noktasi =====
M,H,r=(1,-1),(3,1),4;A,B=(3-2,1+2),(3+2,1-2);es(dist(A,M),r);es(dist(B,M),r)
d=Dz(-4,7,-6,5,18).cem(M,r).seg(A,B,MAVI,2.4).nk(M,TUR).nk(H).nk(A).nk(B).t(M,'M(1, −1)',TUR,11,(0,13)).t(H,'H',KOY,11.5,(9,-9)).t(A,'A',KOY,11.5,(-5,-12)).t(B,'B',KOY,11.5,(12,3))
ekle('M merkezli çemberin [AB] kirişinin orta noktası H(3,&nbsp;1)’dir.',d,'AB doğrusunun denklemi hangisidir?',
 ['x − y − 2 = 0','x + y − 2 = 0','x + y + 4 = 0','2x + y − 7 = 0','x + y − 4 = 0'],'E','m(MH) = 1, AB ⟂ MH → eğim −1 → x + y − 4 = 0',[A,B,H],'denklem')

# ===== 13 degme noktasi =====
M=(1,3);r=uz_dogru(M,2,1,-10);T=(3,4);es(dist(M,T),r);es(2*T[0]+T[1],10)
d=Dz(-3,7,-1,9,18).cem(M,r).dogru(2,1,10).nk(M,TUR).nk(T).t(M,'M(1, 3)',TUR,11,(-6,13)).t(T,'T',KOY,11.5,(10,-7)).t((1.4,7.2),'d',MAVI,12,(10,0))
ekle('d: 2x + y = 10 doğrusu, M merkezli çembere T noktasında teğettir.',d,'T noktası hangisidir?',
 ['(2, 6)','(3, 4)','(4, 2)','(7/2, 3)','(5/2, 5)'],'B','MT ⟂ d → y − 3 = (x − 1)/2; 2x + y = 10 ile T(3, 4)',T,'nokta')

# ===== 14 kirik tabak (senaryo) =====
M,r=(4,3),5;P=[(0,0),(8,0),(7,7)]
for p in P:es(dist(p,M),r)
d=Dz(-2.5,11,-2.5,9,15).yay(M,r,-165,72,'#a8552a',4)
for p in P:d.nk(p)
d.t(P[0],'A(0, 0)',KOY,11,(-27,8)).t(P[1],'B(8, 0)',KOY,11,(22,12)).t(P[2],'C(7, 7)',KOY,11,(24,-9))
ekle('Bir arkeolog, yuvarlak bir tabağın kırık kenarı üzerinde A, B, C noktalarını işaretliyor. Birim cm’dir.',d,'Tabağın yarıçapı kaç cm’dir?',
 ['4','9/2','5','11/2','6'],'C','Merkez x = 4 üzerinde: 16 + b² = 9 + (7 − b)² → b = 3 → r = 5',r,senaryo=True)

# ===== 15 merkez dogru uzerinde, iki eksene teget =====
rs=[]
for sx in(1,-1):
    for sy in(1,-1):
        k=2*sx+sy
        if k and 12/k>0:rs.append(12/k)
es(sum(rs),16)
d=Dz(-2,9,-3,14,10).dogru(2,1,12).t((2,8),'d',MAVI,12,(10,-4))
ekle('Merkezi d: 2x + y = 12 doğrusu üzerinde olup iki eksene de teğet olan çemberler çiziliyor.',d,'Bu çemberlerin yarıçapları toplamı kaçtır?',
 ['4','8','12','16','20'],'D','b = a → r = 4; b = −a → a = 12, r = 12 → toplam 16',sum(rs))

# ===== 16 pencere (senaryo) =====
R=10;es(S(R*R-64)+S(R*R-36),14)
d=Dz(-11,11,-11,11,8,False).cem(O,R,'#7a4a20',4)
for y,x,m_ in((6,8,'16 dm'),(-8,6,'12 dm')):d.seg((-x,y),(x,y),KOY,2.6).t((0,y),m_,KOY,11,(0,-10 if y>0 else 10))
d.nk(O,TUR).t(O,'M',TUR,11.5,(-11,0))
d.seg((3,6),(3,-8),GRI,1.1).seg((2.4,6),(3.6,6),GRI,1.1).seg((2.4,-8),(3.6,-8),GRI,1.1).t((3,-1),'14 dm',KOY,11,(24,0))
ekle('Yuvarlak bir pencerede merkezin iki yanında birbirine paralel iki demir çubuk vardır. Çubukların boyları ve aralarındaki uzaklık şekildeki gibidir.',d,'Pencerenin yarıçapı kaç dm’dir?',
 ['9','10','11','12','13'],'B','√(r² − 64) + √(r² − 36) = 14 → r = 10 (6 + 8)',R,senaryo=True)

# ===== 17 tam sayi uzunluklu kirisler =====
enk,enb=2*S(25-9),10;adet=sum(1 if L in(enk,enb) else 2 for L in range(int(enk),enb+1))
P=cp(O,3,25)
d=Dz(-6,6,-6,6,13,False).cem(O,5).nk(O,TUR).nk(P).seg(O,P,GRI,1.6,'4 3').seg(O,cp(O,5,140),TUR,1.6).t(O,'M',TUR,11.5,(0,12)).t(P,'P',KOY,11.5,(11,0)).t(ara(O,P,.5),'3',KOY,11.5,(0,-10)).t(cp(O,2.7,140),'5',TUR,11.5,(6,-9))
ekle('Yarıçapı 5 olan çemberde P noktasının merkeze uzaklığı 3’tür.',d,'P’den geçen kirişlerden kaç tanesinin uzunluğu tam sayıdır?',
 ['2','3','4','5','6'],'C','Uzunluk 8 ile 10 arasında: 8 (1), 9 (2), 10 (1) → 4 kiriş',adet)

# ===== 18 iki paralel teget =====
M,r=(4,0),2;es(uz_dogru(M,3,4,-2),r);es(uz_dogru(M,3,4,-22),r)
d=Dz(-2,10,-4,6.5,16).cem(M,r).dogru(3,4,2).dogru(3,4,22).nk(M,TUR).t(M,'M',TUR,11.5,(0,12)).t((-1.5,1.625),'d₁',MAVI,11.5,(-4,-11)).t((1,4.75),'d₂',MAVI,11.5,(8,-9))
ekle('Merkezi x ekseninde olan çember, d₁: 3x + 4y = 2 ve d₂: 3x + 4y = 22 doğrularına teğettir.',d,'Çemberin denklemi hangisidir?',
 ['(x − 4)² + y² = 2','(x − 4)² + y² = 4','(x − 4)² + y² = 16','(x + 4)² + y² = 4','(x − 8)² + y² = 4'],'B','r = (22 − 2) / (2 · 5) = 2; merkez orta doğruda: 3a = 12 → a = 4',cevre(M,r),'denklem')

# ===== 19 tekerlek (senaryo) =====
r=2;son_=(3*2*PI*r,r)
d=Dz(-3,14,-1,6,15,O=False).cem((0,2),2,KOY,3).nk((0,2),TUR).cem((9,2),2,GRI,1.6,'5 4').nk((9,2),GRI,2.6)
d.seg((0,2),(0,4),TUR,1.4).seg((3,3),(5.6,3),GRI,1.6).ucu((3,3),(5.6,3),GRI)
d.t((0,3),'2',TUR,11.5,(8,0))
ekle('Denklemi x² + (y − 2)² = 4 olan çember biçimindeki teker, x ekseni üzerinde kaymadan sağa doğru yuvarlanarak tam 3 tur atıyor.',d,'Tekerin son konumunun denklemi hangisidir?',
 ['(x − 12)² + (y − 2)² = 4','(x − 6π)² + (y − 2)² = 4','(x − 12π)² + y² = 4','(x − 2)² + (y − 12π)² = 4','(x − 12π)² + (y − 2)² = 4'],'E','Yol 3 · 2π · 2 = 12π → merkez (12π, 2)',cevre(son_,2),'denklem',True)

# ===== 20 iki teget arasindaki aci =====
M,r=(5,0),3;th=math.asin(3/5);T1,T2=(3.2,2.4),(3.2,-2.4);es(dist(T1,M),3);es(T1[0]*(T1[0]-5)+T1[1]**2,0)
d=Dz(-1,9.5,-4.6,4.6,17,O=False).cem(M,r).seg(O,(6.4,4.8),MAVI,2).seg(O,(6.4,-4.8) if False else (5.8,-4.35),MAVI,2) if False else Dz(-1,9.5,-5,5,17,O=False).cem(M,r).seg(O,(6,4.5),MAVI,2).seg(O,(6,-4.5),MAVI,2)
d.nk(M,TUR).t(M,'M(5, 0)',TUR,11,(0,13)).t(O,'O',EKS,10.5,(-9,10),'Serif').yay(O,1.4,-36.87,36.87,YES,1.6).t((1.4,0),'α',YES,13,(10,-9))
ekle('Şekilde O noktasından (x − 5)² + y² = 9 çemberine çizilen iki teğet arasındaki açı α’dır.',d,'cos α kaçtır?',
 ['7/25','9/25','3/5','4/5','24/25'],'A','sin(α/2) = 3/5 → cos α = 1 − 2 · 9/25 = 7/25',math.cos(2*th))

# ===== 21 degme noktalari arasi =====
M,P,r=(-1,0),(7,6),6;es(dist(M,P),10)
al=math.atan2(3,4);be=math.acos(6/10)
A,B=[cp(M,r,math.degrees(al+s*be)) for s in(1,-1)]
for q in(A,B):es((q[0]-M[0])*(P[0]-q[0])+(q[1]-M[1])*(P[1]-q[1]),0)
d=Dz(-7.5,9,-6.5,8,12).cem(M,r).seg(P,A,MAVI,2).seg(P,B,MAVI,2).seg(A,B,KOY,2).nk(M,TUR).nk(P).nk(A).nk(B)
d.t(M,'M(−1, 0)',TUR,11,(-10,13)).t(P,'P(7, 6)',KOY,11,(14,-12)).t(A,'A',KOY,11.5,(-6,-12)).t(B,'B',KOY,11.5,(11,6))
ekle('P noktasından M merkezli, 6 birim yarıçaplı çembere çizilen teğetler çembere A ve B noktalarında değiyor.',d,'|AB| kaç birimdir?',
 ['6','8','9','48/5','10'],'D','PM = 10, PA = 8; |AB|/2 = 6 · 8 / 10 → |AB| = 48/5',dist(A,B))

# ===== 22 cekic atma (senaryo) =====
P,T=(4,0),(1,S(3));es(dist(O,T),2);es(T[0]*(P[0]-T[0])-T[1]*T[1],0)
d=Dz(-3,5.4,-3,3.4,28,O=False).cem(O,2,GRI,1.6,'6 4').nk(P,MAVI).t(P,'P(4, 0)',KOY,11,(4,-12)).t(O,'O',EKS,10.5,(-9,10),'Serif')
q=cp(O,2,145);d.seg(O,q,KOY,1.6).nk(q,TUR,6)
d.yay(O,2.5,135,95,YES,1.8).ucu(cp(O,2.5,98),cp(O,2.5,95),YES)
ekle('Bir sporcu, ipin ucundaki topu x² + y² = 4 çemberi üzerinde saat yönünde döndürüyor. Bırakılan top teğet doğrultusunda gidip P’deki hedefi vuruyor.',d,'Top hangi noktada bırakılmıştır?',
 ['(1, −√3)','(1, √3)','(√3, 1)','(√2, √2)','(0, 2)'],'B','T’de yarıçap ⟂ TP → 4 · x = 4 → x = 1; saat yönü için y = √3',T,'nokta',True)

# ===== 23 3x+4y en buyuk =====
M,r=(1,2),3;enb=3*M[0]+4*M[1]+5*r;es(uz_dogru(M,3,4,-enb),r)
kaba=max(3*p[0]+4*p[1] for p in(cp(M,r,a/10) for a in range(3600)));assert abs(kaba-enb)<1e-3
d=Dz(-4,7,-3,7,15).cem(M,r).nk(M,TUR)
q=cp(M,r,155);d.nk(q).t(q,'P(x, y)',KOY,11,(-22,-10))
ekle('P(x, y) noktası x² + y² − 2x − 4y − 4 = 0 çemberi üzerinde hareket ediyor.',d,'3x + 4y ifadesinin en büyük değeri kaçtır?',
 ['11','14','20','23','26'],'E','M(1, 2), r = 3; 3x + 4y = k teğet: |11 − k| / 5 = 3 → k en çok 26',enb)

# ===== 24 |PA| = 2|PB| =====
A,B=(0,0),(6,0);M,r=(8,0),4
for p in cevre(M,r):es(dist(p,A),2*dist(p,B))
P=cp(M,r,125)
d=Dz(-1.5,9,-1.5,5,27,O=False).seg(A,P,MAVI,2).seg(B,P,MAVI,2).nk(A).nk(B).nk(P)
d.t(A,'A(0, 0)',KOY,11,(12,13)).t(B,'B(6, 0)',KOY,11,(0,13)).t(P,'P',KOY,11.5,(0,-12)).t(ara(A,P,.5),'2t',MAVI,11.5,(-8,-10)).t(ara(B,P,.5),'t',MAVI,11.5,(10,-6))
ekle('|PA| = 2 · |PB| koşulunu sağlayan P noktaları bir çember oluşturuyor.',d,'Bu çemberin yarıçapı kaçtır?',
 ['4','5','6','8','9'],'A','x² + y² = 4[(x − 6)² + y²] → (x − 8)² + y² = 16 → r = 4',r)

# ===== 25 masa (senaryo) =====
R=50;es(dist((10,20),(50,50)),R)
d=Dz(-34,108,-30,108,1.55,False).seg((0,106),(0,0),'#555',5).seg((0,0),(106,0),'#555',5).cem((50,50),50,'#a8552a',3)
P=(10,20);d.nk((50,50),TUR).nk(P).seg(P,(0,20),GRI,1.2,'4 3').seg(P,(10,0),GRI,1.2,'4 3')
# olcu cizgileri: yatay uzaklik (10) zeminin altinda, dikey uzaklik (20) duvarin solunda
d.seg((0,-10),(10,-10),KOY,1.3).seg((0,-4),(0,-14),KOY,1.1).seg((10,-4),(10,-14),KOY,1.1).seg((10,0),(10,-10),GRI,1,'3 3')
d.seg((-10,0),(-10,20),KOY,1.3).seg((-14,0),(-4,0),KOY,1.1).seg((-14,20),(-4,20),KOY,1.1).seg((0,20),(-4,20),GRI,1,'3 3')
d.t((50,50),'M',TUR,11.5,(0,-12)).t((-10,10),'20 cm',KOY,11,(-22,0)).t((5,-10),'10 cm',KOY,11,(0,11)).t(P,'K',KOY,11.5,(9,-8))
ekle('Yuvarlak bir masa odanın köşesinde iki duvara da değiyor. Kenarındaki K noktasının duvarlara uzaklıkları 10 cm ve 20 cm’dir; yarıçap 30 cm’den büyüktür.',d,'Masanın yarıçapı kaç cm’dir?',
 ['35','40','45','50','60'],'D','(r − 10)² + (r − 20)² = r² → r² − 60r + 500 = 0 → r = 50',R,senaryo=True)

# ===== 26 orta noktanin geometrik yeri =====
A=(8,4);M,r=(4,2),3
for a in(20,100,215):
    p=cp(O,6,a);es(dist(ara(p,A,.5),M),r)
P=cp(O,6,125);K=ara(P,A,.5)
d=Dz(-7.5,10,-7,7.5,12).cem(O,6).seg(P,A,MAVI,2).nk(P).nk(A).nk(K,YES)
d.t(A,'A(8, 4)',KOY,11,(4,-12)).t(P,'P',KOY,11.5,(-7,-10)).t(K,'K',YES,12,(3,-11))
ekle('P noktası x² + y² = 36 çemberi üzerinde hareket ediyor. K noktası [PA] doğru parçasının orta noktasıdır.',d,'K noktasının çizdiği çemberin denklemi hangisidir?',
 ['(x − 4)² + (y − 2)² = 9','(x − 4)² + (y − 2)² = 18','(x − 4)² + (y − 2)² = 36','(x − 8)² + (y − 4)² = 9','(x + 4)² + (y + 2)² = 9'],'A','P(2x − 8, 2y − 4) → (2x − 8)² + (2y − 4)² = 36 → (x − 4)² + (y − 2)² = 9',cevre(M,r),'denklem')

# ===== 27 en buyuk alan =====
A,B,M,r=(3,0),(0,4),(-1,-3),2
alan=lambda p:abs((B[0]-A[0])*(p[1]-A[1])-(B[1]-A[1])*(p[0]-A[0]))/2
enb=dist(A,B)*(uz_dogru(M,4,3,-12)+r)/2;assert abs(max(alan(cp(M,r,a/10)) for a in range(3600))-enb)<1e-3
P=cp(M,r,200)
d=Dz(-5,5,-6,5.5,17).cem(M,r).seg(A,B,MAVI,2).seg(A,P,GRI,1.6).seg(B,P,GRI,1.6).nk(A).nk(B).nk(P).nk(M,TUR)
d.t(A,'A(3, 0)',KOY,11,(14,-11)).t(B,'B(0, 4)',KOY,11,(27,-5)).t(P,'P',KOY,11.5,(-11,0)).t(M,'M',TUR,11.5,(10,6))
ekle('P noktası M(−1, −3) merkezli, 2 birim yarıçaplı çember üzerinde hareket ediyor.',d,'ABP üçgeninin alanı en çok kaç birimkaredir?',
 ['15/2','15','35/2','25','35'],'C','AB: 4x + 3y = 12, |AB| = 5, d(M) = 5 → yükseklik en çok 7 → alan 35/2',enb)

# ===== 28 deniz feneri (senaryo) =====
F=(-2,3);yol=24*.5;h=uz_dogru(F,3,4,-46);es(h,8);r=S(h*h+(yol/2)**2)
H0=(F[0]+h*.6,F[1]+h*.8);G1,G2=[(H0[0]+k*yol/2*.8,H0[1]-k*yol/2*.6) for k in(-1,1)]
for q in(G1,G2):es(dist(q,F),r);es(3*q[0]+4*q[1],46)
d=Dz(-13.5,17,-8,15.5,8.5).cem(F,r,'#d99a00',2,'6 4').dogru(3,4,46,KOY,2).nk(F,MAVI).nk(G1).nk(G2)
d.t(F,'F(−2, 3)',KOY,11,(0,13)).t((2,10),'3x + 4y = 46',KOY,11,(82,2))
ekle('F’deki fenerin ışığı dairesel bir alanda görülüyor. Saatte 24 km hızla şekildeki rotayı izleyen gemi, ışığı 30 dakika görüyor. 1 birim 1 km’dir.',d,'Işık en fazla kaç km uzaktan görülür?',
 ['6','8','10','12','14'],'C','Kiriş = 24 · ½ = 12; d = |−6 + 12 − 46| / 5 = 8 → r = √(8² + 6²) = 10',r,senaryo=True)

# ===== 29 en buyuk alanli uye =====
rk=lambda k:k*k+4-(2*k*k-6*k);enb=PI*max(rk(i/100) for i in range(-100,800));es(enb,13*PI)
M=(1.5,-2)
d=Dz(-2,7,-6,2,18).cem(M,S(rk(1.5))*.8 if False else 3).nk(M,TUR).seg((-1.8,-2),(6.6,-2),GRI,1.2,'5 4').t(M,'M(k, −2)',TUR,11,(10,-11))
ekle('x² + y² − 2kx + 4y + 2k² − 6k = 0 denklemi çember belirtmektedir.',d,'Bu çemberlerden alanı en büyük olanın alanı kaç birimkaredir?',
 ['4π','9π','10π','12π','13π'],'E','r² = k² + 4 − 2k² + 6k = −(k − 3)² + 13 → alan 13π',enb)

# ===== 30 dogru uzerindeki noktadan en kisa teget =====
M,r=(1,2),4;es(uz_dogru(M,1,1,-11),4*S(2));enk=S(32-16)
assert abs(min(S(dist((t,11-t),M)**2-16) for t in(i/1000 for i in range(0,11000)))-enk)<1e-5
P=(8,3)
ph=math.atan2(P[1]-M[1],P[0]-M[0]);T=cp(M,r,math.degrees(ph+math.acos(r/dist(M,P))));es((T[0]-M[0])*(P[0]-T[0])+(T[1]-M[1])*(P[1]-T[1]),0)
d=Dz(-4,12,-3,12,11).cem(M,r).dogru(1,1,11).seg(P,T,KOY,2).nk(M,TUR).nk(P).nk(T).t(M,'M',TUR,11.5,(-10,6)).t(P,'P',KOY,11.5,(8,-9)).t(T,'T',KOY,11.5,(0,-12)).t((3,8),'d',MAVI,12,(8,-9))
ekle('d: x + y = 11 doğrusu üzerindeki P noktasından, M(1,&nbsp;2) merkezli 4 birim yarıçaplı çembere PT teğeti çiziliyor.',d,'|PT| en az kaç birimdir?',
 ['4','5','√34','6','7'],'A','d(M, d) = 8 / √2 = 4√2 → |PT| = √(32 − 16) = 4',enk)

# ---------- sayfa ----------
assert len(SORU)==30 and len(SENARYO)==10,SENARYO
def olc(sorular):
    svgs=[z[1] for z in sorular]
    with tempfile.TemporaryDirectory() as t:
        json.dump(svgs,open(t+'/i.json','w'))
        env=dict(os.environ,NODE_PATH=os.environ.get('NODE_PATH','/opt/node-tools/node_modules'))
        r=subprocess.run(['node',os.path.join(D,'olc.js'),t+'/i.json'],env=env,capture_output=True,text=True,check=True)
    return json.loads(r.stdout)
BOYLAR={12:172,13:172,22:172,**{n:230 for n in range(23,31)}}  # son iki sayfa: sütunda 2 soru, büyük şekil
for i,m in enumerate(olc(SORU)):
    x,y,w,h=m['kutu'];x,y,w,h=x-3,y-3,w+6,h+6
    k_=min(1,326/w,BOYLAR.get(i+1,152)/h)
    z=list(SORU[i]);z[1]=z[1].replace('class="sk" data-n="0"',f'viewBox="{x:.1f} {y:.1f} {w:.1f} {h:.1f}" width="{w*k_:.1f}" height="{h*k_:.1f}"');SORU[i]=tuple(z)
    if m['sorun']:print('soru',i+1,m['sorun'])
    if '-v' in sys.argv:print('soru',i+1,'w=%.0f h=%.0f k=%.2f'%(w,h,k_))
print(Counter(z[4] for z in SORU),''.join(z[4] for z in SORU))
KIRLAR=()
H=test_sayfa('Çemberin Analitiği','ayt-cemberin-analitigi-yeni-nesil-test',
 'Çember denklemi&nbsp;• Genel denklem&nbsp;• Eksenler&nbsp;• Nokta&nbsp;• Doğru&nbsp;• Teğet ve normal&nbsp;• Kiriş',SORU,kir=KIRLAR)
H=H.replace('TYT Geometri','AYT Geometri')
for n in range(23,31):H=H.replace(f'<div class="soru"><span class="no">{n}</span>',f'<div class="soru" style="min-height:470px"><span class="no">{n}</span>')
p=H.split('<div class="siklar">')
for i in range(1,len(p)):
    u=max(len(o) for o in SORU[i-1][3])
    k_=5 if u<=6 else 3 if u<=11 else 2 if u<=23 else 1
    p[i]=f'<div class="siklar" style="grid-template-columns:repeat({k_},1fr)">'+p[i]
H=p[0]+''.join(p[1:])
H=H.replace('</style></head>','.sik{white-space:nowrap}.siklar{column-gap:6px!important}</style></head>')
open(os.path.join(D,'test.html'),'w',encoding='utf-8').write(H)
