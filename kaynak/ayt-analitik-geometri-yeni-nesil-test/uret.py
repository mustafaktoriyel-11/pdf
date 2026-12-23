"""Analitik Geometri (nokta ve doğru) yeni nesil test üreticisi. Kullanım: python3 uret.py [-v]  ->  test.html
Her cevap koordinatlardan hesaplanıp şıklarla karşılaştırılır; yazı çakışmaları olc.js ile ölçülür."""
import os,sys,math,re,json,subprocess,tempfile
from collections import Counter
from fractions import Fraction as F
D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(D,'..','geo-akis'))
from sekil import *

S=math.sqrt;dist=math.dist
BOYA='#dfe6ee'
def yakin(a,b):return abs(a-b)<1e-9
def num(v):return str(v).replace('-','−')
def orta(a,b):return ara(a,b,.5)
def egim(a,b):return F(b[1]-a[1],b[0]-a[0])
def uzd(p,a,b,c_):return abs(a*p[0]+b*p[1]+c_)/math.hypot(a,b)
def alan(P):return abs(sum(P[i-1][0]*P[i][1]-P[i][0]*P[i-1][1] for i in range(len(P))))/2
def uz(a,b,c_,x0,x1):
    "ax+by+c=0 dogrusunun x0..x1 parcasinin iki ucu"
    return (x0,-(a*x0+c_)/b),(x1,-(a*x1+c_)/b)

class Duz:
    "olcekli dik koordinat duzlemi (matematik koordinati), x ve y'de ayni birim u (grafikte uy ayri)"
    def __init__(s,u,x0,x1,y0,y1,eksen=True,O=True,uy=None,ad=('x','y')):
        s.u,s.v=u,uy or u;s.o=''
        if eksen:
            a,b=s.p(x1,0),s.p(0,y1)
            s.o+=ok_(s.p(x0,0),a)+ok_(s.p(0,y0),b)
            s.o+=tx(a[0]+(2 if len(ad[0])<2 else -12),a[1]+11,ad[0],GR,11,'Serif')+tx(b[0]+(10 if len(ad[1])<2 else 24),b[1]+3,ad[1],GR,11,'Serif')
            if O:s.o+=tx(-8,9,'O',KOY,10.5,'Serif')
    def p(s,x,y):return (x*s.u,-y*s.v)
    def l(s,a,b,c_=Y,w=2,d=''):s.o+=ln(s.p(*a),s.p(*b),c_,w,d)
    def cok(s,P,f=BOYA,k=Y,w=2):s.o+=cok([s.p(*p) for p in P],f,k,w)
    def n(s,*ps):
        for a in ps:s.o+=nk(s.p(*a))
    def t(s,a,m,dx=0,dy=0,z=11,f='Sans',c_=KOY):q=s.p(*a);s.o+=tx(q[0]+dx,q[1]+dy,m,c_,z,f)
    def h(s,a,m,dx,dy):s.t(a,m,dx,dy,11.5,'Serif')
    def da(s,p,a,b,r=8):s.o+=da(s.p(*p),s.p(*a),s.p(*b),r)
def ok_(p,q):
    L=dist(p,q);a,b=(q[0]-p[0])/L,(q[1]-p[1])/L
    return ln(p,q,GR,1.3)+f'<polygon points="{q[0]+a*3:.1f},{q[1]+b*3:.1f} {q[0]-a*4-b*3:.1f},{q[1]-b*4+a*3:.1f} {q[0]-a*4+b*3:.1f},{q[1]-b*4-a*3:.1f}" fill="{GR}"/>'
def aciy(m,r,a0,a1):
    p=(m[0]+r*math.cos(math.radians(a0)),m[1]-r*math.sin(math.radians(a0)));q=(m[0]+r*math.cos(math.radians(a1)),m[1]-r*math.sin(math.radians(a1)))
    return f'<path d="M{p[0]:.1f} {p[1]:.1f} A{r} {r} 0 0 0 {q[0]:.1f} {q[1]:.1f}" fill="none" stroke="#444" stroke-width="1.5"/>'
def ev(p,s=1):
    x,y=p;return f'<polygon points="{x-9} {y-4} {x} {y-13} {x+9} {y-4}" fill="#a3432f"/>'+rc(x-7,y-4,14,11,'#e2b67e','#7a4a20')
def agac(p):x,y=p;return rc(x-2,y,4,8,'#8a5a33')+f'<circle cx="{x}" cy="{y-4}" r="8" fill="{YS}"/>'
def sv(ic):return f'<svg class="sk" data-n="0" xmlns="http://www.w3.org/2000/svg">{ic}</svg>'

SORU=[];SENARYO=[]
def deger(s):
    e=s.replace('−','-').replace(',','.').replace(' m²','')
    e=re.sub(r'√(\d+)',r'*S(\1)',e)
    e=re.sub(r'(^|[-+ (/])\*',r'\1',e)
    return eval(e,{'S':S})
def ekle(metin,g,soru_,sik,dogru,cozum,v,senaryo=False):
    n=len(SORU)+1;sik=sik.split('|')
    assert len(sik)==5 and len(set(sik))==5,n
    if isinstance(v,str):d=[h for h,o in zip('ABCDE',sik) if o==v]
    else:
        assert len({round(deger(s),6) for s in sik})==5,n
        d=[h for h,o in zip('ABCDE',sik) if yakin(deger(o),v)]
    assert d==[dogru],(n,d,dogru,v)
    SORU.append((metin,sv(g if isinstance(g,str) else g.o),soru_,sik,dogru,cozum))
    if senaryo:SENARYO.append(n)

# 1 orta nokta
A,B=(-4,5),(6,-1);C=orta(A,B)
g=Duz(12,-6,8,-3,7);g.l(A,B);g.n(A,B,C);g.t(A,'A(−4, 5)',4,-11);g.t(B,'B(6, −1)',2,13);g.h(C,'C',5,-10)
ekle('[AB] doğru parçasının orta noktası C(a, b) noktasıdır.',g,'a + b toplamı kaçtır?','1|2|3|4|5','C',
 'C = ((−4 + 6) / 2, (5 − 1) / 2) = (1, 2) → a + b = 3',sum(C))

# 2 eksenlerdeki iki nokta
a=3;A,B=(a,0),(0,2*a);assert yakin(dist(A,B),3*S(5))
g=Duz(22,-1.5,5,-1.2,7.4);g.l(A,B);g.n(A,B);g.t(A,'A(a, 0)',24,-11);g.t(B,'B(0, 2a)',30,-4);g.t(orta(A,B),'3√5',18,-6)
ekle('a pozitif olmak üzere A(a, 0) ve B(0, 2a) noktaları arasındaki uzaklık 3√5 birimdir.',g,'a kaçtır?','2|3|4|5|6','B',
 '|AB|² = a² + 4a² = 45 → a² = 9 → a = 3',a)

# 3 harita (senaryo)
E,M=(-4,7),(1,-5);assert yakin(dist(E,M),13)
g=Duz(11,-7,5,-6.5,8.5,O=False);g.t((0,0),'O',8,9,10.5,'Serif');g.l(E,M,Y,1.6,'5 3');g.o+=ev(g.p(*E))+rc(g.p(*M)[0]-8,g.p(*M)[1]-7,16,14,'#cfe6f7','#2f5f8a')
g.t(E,'Ev(−4, 7)',-6,-22);g.t(M,'Market(1, −5)',34,18)
ekle('Koordinat düzleminde 1 birim 100 metreyi göstermektedir. Ece evinden markete doğrusal bir yoldan yürüyor.',g,
 'Ece kaç metre yürür?','1100|1200|1300|1500|1700','C','√(5² + 12²) = 13 birim → 1300 m',100*dist(E,M),True)

# 4 egim
A,B=(-2,7),(4,-2)
g=Duz(11,-5,11.5,-3.5,9);g.l((-3,8.5),(4.8,-3.2));g.n(A,B);g.t(A,'A(−2, 7)',-30,4);g.t(B,'B(4, −2)',31,-8)
ekle('Şekildeki d doğrusu A ve B noktalarından geçmektedir.',g,'d doğrusunun eğimi kaçtır?','−3/2|−2/3|−1/2|2/3|3/2','A',
 'm = (−2 − 7) / (4 − (−2)) = −9/6 = −3/2',float(egim(A,B)))

# 5 ikizkenar ucgende egim acisi
A,T,B=(1,0),(4,6),(7,0);assert yakin(dist(T,A),dist(T,B)) and egim(T,B)==-2
g=Duz(23,-1,9,-1.2,7.6);g.l(A,T);g.l((3.6,6.8),(7.5,-1));g.o+=cen_(g.p(*A),g.p(*T))+cen_(g.p(*T),g.p(*B));g.n(A,T,B)
g.o+=aciy(g.p(*B),13,0,180-math.degrees(math.atan(2)));g.t(B,'α',14,-17,13)
g.t(A,'A(1, 0)',12,14);g.t(T,'T(4, 6)',29,-4);g.h(B,'B',-9,11)
ekle('TAB üçgeninde |TA| = |TB| ve [AB] x ekseni üzerindedir. TB doğrusu x ekseninin pozitif yönüyle α açısı yapmaktadır.',g,
 'tan α kaçtır?','−2|−1/2|1/2|2|3','A','B(7, 0) → tan α = (0 − 6) / (7 − 4) = −2',float(egim(T,B)))

# 6 rampa (senaryo)
a_,b_=(0,0),(192,0);c_=(192,-34)
ic=cok([a_,b_,c_],'#c9d0d8',Y,2)+rc(192,-34,44,34,'#e3d6c2','#7a4a20')+dim((0,17),(192,17),'4,8 m',-12)+da(b_,a_,c_,8)+tx(177,-17,'h',KOY,13)
ic+=tx(214,-44,'kapı girişi',KOY,10.5)
ekle('Bir kapı girişine yapılan rampanın eğimi 1/12’dir. Rampanın yatay uzunluğu 4,8 metredir.',ic,
 'Rampanın yüksekliği h kaç santimetredir?','24|30|32|36|40','E','h / 480 = 1/12 → h = 40 cm',480/12,True)

# 7 x keseni
P=(-1,6);Q=(2,0);assert egim(P,Q)==-2
g=Duz(14,-4,5,-2,8.5);g.l((-1.8,7.6),(2.7,-1.4));g.n(P,Q);g.t(P,'P(−1, 6)',-30,2);g.t(Q,'(a, 0)',20,-9)
ekle('Eğimi −2 olan d doğrusu P(−1, 6) noktasından geçmekte ve x eksenini (a, 0) noktasında kesmektedir.',g,'a kaçtır?','1|2|3|4|5','B',
 'y − 6 = −2(x + 1) → y = 0 için a = 2',Q[0])

# 8 genel denklem
a,b,cc=3,-4,24;m=F(-a,b);n=F(-cc,b)
g=Duz(9,-11,4,-2,10);g.l(*uz(a,b,cc,-10,3.4));g.n((-8,0),(0,6));g.t((-7,.75),'d',-4,-12,12);g.t((-8,0),'3x − 4y + 24 = 0',-4,26)
ekle('d doğrusunun eğimi m, y eksenini kestiği noktanın ordinatı n’dir.',g,'m · n çarpımı kaçtır?','−8|−9/2|3/4|9/2|8','D',
 'y = (3/4)x + 6 → m · n = 3/4 · 6 = 9/2',float(m*n))

# 9 paralel, k
A,B,C,Dd=(-2,1),(4,4),(2,-3),(10,1);assert egim(A,B)==egim(C,Dd)
g=Duz(12,-4,13.5,-4.5,6.5);g.l((-3.5,.25),(6,5),CA);g.l((.5,-3.75),(11,1.5),CB);g.n(A,B,C,Dd)
g.t(A,'A(−2, 1)',-28,-10);g.t(B,'B(4, 4)',-6,-13);g.t(C,'C(2, −3)',22,8);g.t(Dd,'D(10, k)',-18,-11);g.t((6,5),'d₁',10,-3);g.t((11,1.5),'d₂',9,-4)
ekle('Koordinat düzleminde d₁ // d₂’dir. A, B noktaları d₁ üzerinde; C, D noktaları d₂ üzerindedir.',g,'k kaçtır?','−2|−1|0|1|2','D',
 '(4 − 1) / 6 = (k + 3) / 8 → k = 1',Dd[1])

# 10 agirlik merkezi
A,B,C=(-2,6),(-5,-3),(10,3);G=((A[0]+B[0]+C[0])/3,(A[1]+B[1]+C[1])/3);assert G==(1,2)
g=Duz(10,-7,12,-5,8,O=False);g.cok([A,B,C],'none');g.n(A,B,C,G);g.t(A,'A(−2, 6)',-14,-12);g.t(B,'B(−5, −3)',2,13);g.t(C,'C(a, b)',8,-12);g.t(G,'G(1, 2)',24,-6)
ekle('ABC üçgeninin ağırlık merkezi G(1, 2) noktasıdır.',g,'a + b toplamı kaçtır?','13|15|17|19|21','A',
 'C = 3G − A − B = (10, 3) → a + b = 13',sum(C))

# 11 paralelkenar bahce (senaryo)
A,B,C=(-5,-1),(3,1),(7,9);Dd=(A[0]+C[0]-B[0],A[1]+C[1]-B[1]);assert Dd==(-1,7)
g=Duz(11,-7,10,-3,11);g.cok([A,B,C,Dd],'#d7efd9');g.n(A,B,C,Dd);g.t(A,'A(−5, −1)',0,13);g.t(B,'B(3, 1)',30,1);g.t(C,'C(7, 9)',6,-12);g.h(Dd,'D',-9,-9)
ekle('Paralelkenar biçimli ABCD bahçesinin köşelerine direk dikilmiştir. Bahçe planında çeşme O(0, 0) noktasındadır.',g,
 'D köşesindeki direğin çeşmeye uzaklığı kaç birimdir?','5|4√3|5√2|8|10','C','D = A + C − B = (−1, 7) → |OD| = √50 = 5√2',dist((0,0),Dd),True)

# 12 paralel dogrunun denklemi
A=(5,1);assert A[0]-2*A[1]-3==0
g=Duz(17,-7,8,-3.5,6.5);g.l(*uz(1,-2,6,-6.5,6),CA);g.l(*uz(1,-2,-3,-2.5,7.5),CB);g.n(A);g.t(A,'A(5, 1)',12,11)
g.t((-3.9,4.2),'e: x − 2y + 6 = 0');g.t((7.5,2.25),'d',8,-7,12)
ekle('Şekilde d // e’dir. d doğrusu A(5, 1) noktasından geçmektedir.',g,'d doğrusunun denklemi hangisidir?',
 'x − 2y + 3 = 0|x − 2y − 3 = 0|2x + y − 11 = 0|x + 2y − 7 = 0|x − 2y − 7 = 0','B',
 'd: x − 2y + c = 0 ve 5 − 2 + c = 0 → x − 2y − 3 = 0','x − 2y − 3 = 0')

# 13 dik dogrular
k=F(7,4);assert (2*k-1)*6+3*(-5)==0
m1,m2=-.83,1.2;P=(80,-55)
def yn_(m,s0,s1):
    L=math.hypot(1,m);u=(1/L,-m/L);return (P[0]+u[0]*s0,P[1]+u[1]*s0),(P[0]+u[0]*s1,P[1]+u[1]*s1)
p1,p2=yn_(m1,-80,80),yn_(-1/m1,-75,75)
ic=ln(*p1,CA,2.2)+ln(*p2,CB,2.2)+da(P,p1[1],p2[1],9)+tx(p1[1][0]+12,p1[1][1],'d₁',KOY,12)+tx(p2[1][0]+12,p2[1][1],'d₂',KOY,12)
ekle('d₁: (2k − 1)x + 3y + 5 = 0 ve d₂: 6x − 5y + 1 = 0 doğruları birbirine diktir.',ic,'k kaçtır?','−3/4|3/4|5/4|7/4|9/4','D',
 'm₁ · m₂ = −1 → (1 − 2k)/3 · 6/5 = −1 → k = 7/4',float(k))

# 14 depo (senaryo)
A,B=(3,420),(11,260);m=(B[1]-A[1])/(B[0]-A[0]);son=A[0]-A[1]/m
g=Duz(9,-1,27,-40,540,uy=.29,ad=('dakika','litre'),O=True);g.l((0,480),B,CA,2.4);g.n(A,B)
for p in(A,B):g.l(p,(p[0],0),GR,1,'3 3');g.l(p,(0,p[1]),GR,1,'3 3');g.t((p[0],0),str(p[0]),0,11,10.5);g.t((0,p[1]),str(p[1]),-13,0,10.5)
ekle('Bir depodaki su sabit hızla boşaltılıyor. Depodaki su miktarının zamana göre grafiği bir doğru parçasıdır.',g,
 'Boşaltma aynı hızla sürerse depo başlangıçtan kaç dakika sonra tamamen boşalır?','18|20|21|24|27','D','Dakikada 160/8 = 20 L → 11 + 260/20 = 24',son,True)

# 15 bolen noktadan uc nokta
A,P,B=(-5,9),(4,3),(7,1);assert egim(A,P)==egim(P,B) and yakin(dist(A,P),3*dist(P,B))
g=Duz(12,-7,10,-2,11);g.l(A,B);g.n(A,P,B);g.t(A,'A(−5, 9)',-4,-12);g.t(P,'P(4, 3)',24,-8);g.t(B,'B(a, b)',24,-7)
ekle('[AB] üzerindeki P(4, 3) noktası için |AP| = 3|PB|’dir. B noktasının koordinatları (a, b)’dir.',g,'a + b toplamı kaçtır?','6|7|8|9|10','C',
 'B = P + (P − A) / 3 = (7, 1) → a + b = 8',sum(B))

# 16 egim ve alan
a,b=9,6;assert F(-b,a)==F(-2,3) and a*b/2==27
g=Duz(14,-1.5,11.5,-1.5,8);g.cok([(0,0),(a,0),(0,b)],BOYA,'none',0);g.l((-1,b+2/3),(a+1.2,-.8));g.n((a,0),(0,b));g.t((a,0),'(a, 0)',8,-12);g.t((0,b),'(0, b)',-24,3);g.t((a/3,b/3),'27',0,0,13)
ekle('Eğimi −2/3 olan d doğrusunun eksenlerle oluşturduğu birinci bölgedeki boyalı üçgenin alanı 27 birimkaredir.',g,'a + b toplamı kaçtır?','15|16|18|20|24','A',
 'b / a = 2/3 ve a · b = 54 → a = 9, b = 6 → 15',a+b)

# 17 uzakligi verilen dogru
P=(-1,4);c_=-4;h=uzd(P,5,12,c_);assert yakin(h,3) and c_<0<5*P[0]+12*P[1]+c_
def ayak(p,a,b,c_):t=(a*p[0]+b*p[1]+c_)/(a*a+b*b);return (p[0]-a*t,p[1]-b*t)
H=ayak(P,5,12,c_);p1,p2=uz(5,12,c_,-5,5.5)
g=Duz(17,-6,6.5,-3,5.5);g.l(p1,p2);g.l(P,H,CB,2.2);g.da(H,p2,P);g.n(P);g.t(P,'P(−1, 4)',-28,-9);g.t(orta(P,H),'3',12,-6,12);g.t(p2,'d',8,-6,12)
ekle('P noktasının d: 5x + 12y + c = 0 doğrusuna uzaklığı 3 birimdir. O ve P noktaları d’nin farklı taraflarındadır.',g,'c kaçtır?','−82|−4|4|39|43','B',
 '|43 + c| / 13 = 3 ve c &lt; 0 &lt; 43 + c → c = −4',c_)

# 18 boru (senaryo)
E=(10,8);H=(5,3);assert yakin(uzd(E,1,1,-8),5*S(2)) and yakin(sum(H),8) and yakin(dist(E,H),5*S(2))
g=Duz(13,0,12,0,10,eksen=False);p1,p2=(1.5,6.5),(8.5,-.5);g.l(p1,p2,'#2f5f8a',5);g.l(E,H,Y,1.8,'5 3');g.da(H,p2,E);g.o+=ev(g.p(*E));g.t(E,'Ev(10, k)',0,-23);g.t(p1,'ana boru',38,-4);g.t(p2,'x + y − 8 = 0',-52,-2)
ekle('Planda 1 birim 10 metredir. Birinci bölgedeki evden x + y − 8 = 0 doğrusundaki ana boruya en kısa bağlantı 50√2 metredir.',g,
 'k kaçtır?','5|6|7|8|9','D','|10 + k − 8| / √2 = 5√2 → |k + 2| = 10 → k = 8',E[1],True)

# 19 esit uzaklik, x ekseni
A,B,P=(-2,5),(6,3),(1,0);assert yakin(dist(A,P),dist(B,P))
g=Duz(14,-4,8.5,-1.8,6.8);g.l(A,P,Y,1.8);g.l(B,P,Y,1.8);g.o+=cen_(g.p(*A),g.p(*P))+cen_(g.p(*B),g.p(*P));g.n(A,B,P);g.t(A,'A(−2, 5)',-6,-12);g.t(B,'B(6, 3)',4,-12);g.t(P,'P(a, 0)',18,14)
ekle('x ekseni üzerindeki P(a, 0) noktası A ve B noktalarına eşit uzaklıktadır.',g,'a kaçtır?','−1|0|1|2|3','C',
 '(a + 2)² + 25 = (a − 6)² + 9 → a = 1',P[0])

# 20 uc dogru bir noktada
K=(3,2);assert 2*K[0]-K[1]==4 and K[0]+3*K[1]==9 and 3*K[0]+K[1]-11==0
g=Duz(17,-1.5,7.5,-2,6);g.l((1,-2),(5,6),CA);g.l((-1,10/3),(7,2/3),CB);g.l((2,5),(4.2,-1.6),CC);g.n(K)
g.t((5,6),'d₁',11,3);g.t((7,2/3),'d₂',4,-10);g.t((2,5),'d₃',-11,-2)
ekle('d₁: 2x − y = 4, d₂: x + 3y = 9 ve d₃: kx + y − 11 = 0 doğruları aynı noktadan geçmektedir.',g,'k kaçtır?','3|4|5|6|7','A',
 'd₁ ve d₂ → (3, 2); 3k + 2 − 11 = 0 → k = 3',(11-K[1])/K[0])

# 21 orta serit (senaryo)
assert (6+(-14))/2==-4
p1,p2=uz(3,-4,6,-4,6);p3,p4=uz(3,-4,-14,-.5,9.5);o1,o2=uz(3,-4,-4,-2.5,8)
g=Duz(14,-5,10.5,-5,7);g.l(p1,p2,CA,3);g.l(p3,p4,CB,3);g.l(o1,o2,CC,2,'6 4')
g.t(p2,'d₁',8,-9);g.t(p4,'d₂',9,-7);g.t(o2,'d',9,-8)
ekle('İki paralel tramvay hattı d₁: 3x − 4y + 6 = 0 ve d₂: 3x − 4y − 14 = 0 doğrularıyla gösterilmiştir. İki hattın tam ortasından, hatlara paralel d bisiklet yolu geçecektir.',g,
 'd yolunun denklemi hangisidir?','3x − 4y + 4 = 0|3x − 4y − 8 = 0|3x − 4y + 10 = 0|3x − 4y − 10 = 0|3x − 4y − 4 = 0','E',
 'c = (6 + (−14)) / 2 = −4 → 3x − 4y − 4 = 0','3x − 4y − 4 = 0',True)

# 22 yukseklik
A,B,C=(-2,-1),(6,5),(0,8);h=uzd(C,3,-4,2);assert yakin(h,6) and dist(A,B)==10
H=ayak(C,3,-4,2)
g=Duz(14,-4,8.5,-2.5,9.5);g.cok([A,B,C],'none');g.l(C,H,CB,2);g.da(H,B,C);g.n(A,B,C);g.t(A,'A(−2, −1)',-4,15);g.t(B,'B(6, 5)',28,0);g.t(C,'C(0, 8)',26,-6);g.h(H,'H',9,10)
ekle('Köşeleri A, B ve C olan üçgende [CH] ⊥ [AB]’dir.',g,'|CH| kaç birimdir?','6|7|8|9|10','A',
 'AB: 3x − 4y + 2 = 0 → |CH| = |0 − 32 + 2| / 5 = 6',h)

# 23 kenarortay
A,B,C=(3,8),(-5,2),(3,-2);M=orta(B,C)
g=Duz(13,-7,7.5,-3.5,9.5,O=False);g.cok([A,B,C],'none');g.l(A,M,CB,2.2);g.o+=cen_(g.p(*B),g.p(*M))+cen_(g.p(*M),g.p(*C));g.n(A,B,C,M);g.t(A,'A(3, 8)',6,-12);g.t(B,'B(−5, 2)',-20,-12);g.t(C,'C(3, −2)',28,8);g.h(M,'D',-6,11)
ekle('ABC üçgeninde D noktası [BC] kenarının orta noktasıdır.',g,'|AD| kenarortay uzunluğu kaç birimdir?','3√5|8|4√5|4√6|10','C',
 'D = (−1, 0) → |AD| = √(4² + 8²) = 4√5',dist(A,M))

# 24 kargo ucretleri (senaryo)
x_=F(45-15,8-5);assert x_==10
g=Duz(15,-1,15,-12,135,uy=1.25,ad=('kg','TL'));g.l((0,45),(14,115),CA,2.4);g.l((0,15),(13,119),CB,2.4)
g.t((0,45),'45',-12,0,10.5);g.t((0,15),'15',-12,0,10.5);g.t((14,115),'A',10,3,12);g.t((13,119),'B',5,-9,12)
ekle('A kargo şirketi bir paket için 45 TL sabit ücrete kilogram başına 5 TL, B şirketi ise 15 TL sabit ücrete kilogram başına 8 TL ekliyor.',g,
 'Kaç kilogramlık paket için iki şirketin ücreti eşit olur?','7|8|9|10|11','D','45 + 5x = 15 + 8x → x = 10',float(x_),True)

# 25 kare
k=25;assert abs(k-(-5))/5==6
p1,p2=uz(3,4,-5,-5,5);p3,p4=uz(3,4,25,-9,1)
n_=(-3/5,-4/5);K1=(3,-1);K2=(-1,2);K3=(K2[0]+6*n_[0],K2[1]+6*n_[1]);K4=(K1[0]+6*n_[0],K1[1]+6*n_[1])
assert yakin(dist(K1,K2),5)
K2=(K1[0]-4.8,K1[1]+3.6);K3=(K2[0]+6*n_[0],K2[1]+6*n_[1]);assert yakin(dist(K1,K2),6) and yakin(uzd(K3,3,4,25),0) and yakin(uzd(K2,3,4,-5),0)
g=Duz(13,-9.5,6,-9,5.5);g.cok([K1,K2,K3,K4],BOYA,'none',0);g.l(p1,p2,CA);g.l(p3,p4,CB);g.l(K1,K4,Y,1.6);g.l(K2,K3,Y,1.6)
g.t(p1,'d₁',-11,-2);g.t(p4,'d₂',11,4)
ekle('Boyalı karenin iki kenarı d₁: 3x + 4y − 5 = 0 ve d₂: 3x + 4y + k = 0 doğruları üzerindedir. Karenin alanı 36 birimkaredir.',g,
 'k pozitif olduğuna göre kaçtır?','5|10|15|20|25','E','|k + 5| / 5 = 6 → k = 25',k)

# 26 cakisik dogrular
a,b=-3,18;assert F(2,6)==F(a,-9)==F(-6,-b)
p1,p2=(0,8),(150,-62);ic=ln(p1,p2,CA,5)+ln(p1,p2,CB,2.4,'7 7')+tx(30,-25,'d₁',CA,12)+tx(122,-30,'d₂',CB,12)
ekle('d₁: 2x + ay − 6 = 0 ve d₂: 6x − 9y − b = 0 doğruları çakışıktır.',ic,'a + b toplamı kaçtır?','6|9|12|15|18','D',
 '2/6 = a/(−9) = 6/b → a = −3, b = 18 → a + b = 15',a+b)

# 27 baz istasyonu (senaryo)
A,B,P=(1,8),(9,4),(5,6);assert yakin(dist(A,P),dist(B,P)) and P[1]==P[0]+1
g=Duz(14,-2,11,-2,10.5);g.l((-1.5,-.5),(8.6,9.6),'#8a8178',5);g.o+=ev(g.p(*A))+ev(g.p(*B));g.t(A,'A(1, 8)',26,-15);g.t(B,'B(9, 4)',0,18);g.t((8.6,9.6),'yol: y = x + 1',26,-12)
ekle('y = x + 1 doğrusuyla gösterilen yolun üzerindeki S(a, b) noktasına, A ve B köylerine eşit uzaklıkta olacak bir baz istasyonu kurulacaktır.',g,
 'a + b toplamı kaçtır?','3|5|7|9|11','E','(a − 1)² + (a − 7)² = (a − 9)² + (a − 3)² → a = 5, b = 6',sum(P),True)

# 28 alan orani
A,B,C=(1,9),(-3,-1),(12,4);Dd=ara(B,C,.4);assert yakin(Dd[0],3) and yakin(Dd[1],1) and yakin(alan([A,B,Dd])/alan([A,Dd,C]),2/3)
g=Duz(12,-5,14,-3,11);g.cok([A,B,Dd],'#fde0c2','none',0);g.cok([A,Dd,C],BOYA,'none',0);g.cok([A,B,C],'none');g.l(A,Dd,Y,2)
g.n(A,B,C,Dd);g.t(A,'A(1, 9)',26,-6);g.t(B,'B(−3, −1)',0,13);g.t(C,'C(12, 4)',14,-14);g.h(Dd,'D',12,4)
ekle('D noktası [BC] üzerindedir. ABD üçgeninin alanının ADC üçgeninin alanına oranı 2/3’tür.',g,'AD doğrusunun eğimi kaçtır?','−5|−4|−3|−2|−1','B',
 'BD / DC = 2/3 → D = (3, 1) → m = (1 − 9) / (3 − 1) = −4',(Dd[1]-A[1])/(Dd[0]-A[0]))

# 29 tarla (senaryo)
T=[(0,0),(12,0),(4,8)];assert T[2][1]==2*T[2][0] and sum(T[2])==12
g=Duz(12,-2,14.5,-2,11,O=False);g.cok(T,'#d7efd9','none',0);g.l((-.8,-1.6),(5.2,10.4),CA);g.l((2,10),(13.4,-1.4),CB);g.l((0,0),(12,0),'#8a8178',4)
g.t((5.2,10.4),'y = 2x',26,0);g.t((9,3),'x + y = 12',36,-6);g.t((6,0),'yol',0,12);g.t((5,3),'tarla',0,0)
ekle('Bir tarla; x ekseni boyunca uzanan yol ile y = 2x ve x + y = 12 doğrularındaki çitlerle sınırlıdır. Planda 1 birim 10 metredir.',g,
 'Tarlanın alanı kaç m²’dir?','2400|3600|4800|6000|9600','C','Köşeler (0, 0), (12, 0), (4, 8) → 12 · 8 / 2 = 48 → 48 · 100 = 4800 m²',100*alan(T),True)

# 30 iki robot (senaryo)
d2=lambda t:(3*t)**2+(20-4*t)**2
en=min(d2(i/1000) for i in range(5001));assert yakin(en,144)
g=Duz(10,-2,18,-2,23,O=False,uy=7);g.l((0,0),(3,0),CA,2);P,Q=(0,20),(0,0)
g.o+=ok_(g.p(0,.0),g.p(4.5,0)).replace(GR,CA)+ok_(g.p(0,20),g.p(0,15.5)).replace(GR,CB)
for p,c_ in(((0,0),CA),((0,20),CB)):q=g.p(*p);g.o+=rc(q[0]-6,q[1]-6,12,12,c_,'#222',3)
g.t((0,0),'K',-14,-10,12);g.t((0,0),'O',-13,11,10.5);g.t((0,20),'L(0, 20)',34,0);g.t((3,0),'3 br/sn',12,-12);g.t((0,17),'4 br/sn',30,0)
ekle('K robotu O’dan x ekseni boyunca saniyede 3 birim, L robotu (0, 20)’den y ekseni boyunca O’ya doğru saniyede 4 birim hızla aynı anda harekete başlıyor.',g,
 'İlk 5 saniyede robotlar arasındaki uzaklık en az kaç birim olur?','10|12|13|15|16','B','|KL|² = (3t)² + (20 − 4t)² = 25t² − 160t + 400; t = 3,2 → |KL| = 12',S(en),True)

# ---------- sayfa ----------
assert len(SORU)==30 and len(SENARYO)==10,SENARYO
# kolaydan zora son sira (numaralar yazim sirasi)
SIRA=[1,2,3,4,5,6,7,8,21,9,23,10,26,11,12,13,14,15,16,20,18,22,24,25,17,27,19,28,29,30]
assert sorted(SIRA)==list(range(1,31))
SORU=[SORU[i-1] for i in SIRA]
assert not re.search(r'(.)\1\1',''.join(z[4] for z in SORU))
def olc(sorular):
    svgs=[z[1] for z in sorular]
    with tempfile.TemporaryDirectory() as t:
        json.dump(svgs,open(t+'/i.json','w'))
        env=dict(os.environ,NODE_PATH=os.environ.get('NODE_PATH','/opt/node-tools/node_modules'))
        r=subprocess.run(['node',os.path.join(D,'olc.js'),t+'/i.json'],env=env,capture_output=True,text=True,check=True)
    return json.loads(r.stdout)
BOYLAR={}
for i,m in enumerate(olc(SORU)):
    x,y,w,h=m['kutu'];x,y,w,h=x-4,y-4,w+8,h+8
    k_=min(1,326/w,BOYLAR.get(i+1,170)/h)
    z=list(SORU[i]);z[1]=z[1].replace('class="sk" data-n="0"',f'viewBox="{x:.1f} {y:.1f} {w:.1f} {h:.1f}" width="{w*k_:.1f}" height="{h*k_:.1f}"');SORU[i]=tuple(z)
    if m['sorun']:print('soru',i+1,m['sorun'])
    if '-v' in sys.argv:print('soru',i+1,'w=%.0f h=%.0f k=%.2f'%(w,h,k_))
print(Counter(z[4] for z in SORU),''.join(z[4] for z in SORU))
KIRLAR=(25,27,29)
H=test_sayfa('Analitik Geometri','ayt-analitik-geometri-yeni-nesil-test',
 'Nokta ve uzaklık&nbsp;• Bölen nokta&nbsp;• Eğim&nbsp;• Doğru denklemi&nbsp;• İki&nbsp;doğru&nbsp;• Uzaklık&nbsp;• Alan',SORU,kir=KIRLAR).replace('TYT Geometri','AYT Geometri')
p=H.split('<div class="siklar">')
for i in range(1,len(p)):
    u=max(len(o) for o in SORU[i-1][3])
    p[i]=(f'<div class="siklar" style="grid-template-columns:repeat({2 if u>10 else 3},1fr)">' if u>6 else '<div class="siklar">')+p[i]
H=p[0]+''.join(p[1:])
H=H.replace('</style></head>','.sik{white-space:nowrap}</style></head>')
open(os.path.join(D,'test.html'),'w',encoding='utf-8').write(H)
