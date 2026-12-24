"""AYT Çember ve Daire yeni nesil test üreticisi. Kullanım: python3 uret.py [-v]  ->  test.html
Her cevap geometriden hesaplanır (alanlar ayrıca ızgara sayımıyla), beş şık tek tek sınanır; yazı çakışmaları olc.js ile ölçülür."""
import os,sys,math,re,json,subprocess,tempfile
from collections import Counter
D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(D,'..','geo-akis'))
from sekil import *

S=math.sqrt;dist=math.dist;PI=math.pi;O=(0,0)
BOYA='#f9c08a';ACIK='#fde9d6';MAV='#e3ecff';SU='#cfe6fa'
def rad(a):return math.radians(a)
def pt(R,a,m=O):return (m[0]+R*math.cos(rad(a)),m[1]-R*math.sin(rad(a)))
def cem(R,m=O,f='none',k=Y,w=2):return f'<circle cx="{m[0]:.1f}" cy="{m[1]:.1f}" r="{R:.1f}" fill="{f}" stroke="{k}" stroke-width="{w}"/>'
def nok(*ps,k=Y,r=3):return ''.join(f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="{r}" fill="{k}"/>' for p in ps)
def yol(d,f='none',k=Y,w=2):return f'<path d="{d}" fill="{f}" stroke="{k}" stroke-width="{w}" stroke-linejoin="round"/>'
def P_(p):return f'{p[0]:.2f} {p[1]:.2f}'
def kes_(p,q,k=Y,w=1.5):return ln(p,q,k,w,'5 3')
def t(x,y,s,z=12,f='Sans',c=KOY):return tx(x,y,s,c,z,f)
def h(p,s,dx=0,dy=0):return tx(p[0]+dx,p[1]+dy,s,KOY,12.5,'Serif')
def yn(p,q,s,d,u=.5,z=12):
    "p->q uzerinde u noktasinda, gidis yonunun soluna d (eksi: sagina)"
    m=ara(p,q,u);L=dist(p,q);return tx(m[0]+(q[1]-p[1])/L*d,m[1]-(q[0]-p[0])/L*d,s,KOY,z)
def aciz(v,p,q):
    a=(p[0]-v[0],p[1]-v[1]);b=(q[0]-v[0],q[1]-v[1])
    return math.degrees(math.acos(max(-1,min(1,(a[0]*b[0]+a[1]*b[1])/math.hypot(*a)/math.hypot(*b)))))
def aci(v,p,q,s,d,r=14,z=11.5):
    u=[((p[i]-v[i])/dist(v,p)+(q[i]-v[i])/dist(v,q)) for i in(0,1)];n=math.hypot(*u)
    return arc(v,p,q,r,CC)+tx(v[0]+u[0]/n*d,v[1]+u[1]/n*d,s,KOY,z)
def es(a,b,tol=1e-7):
    assert abs(a-b)<tol,(a,b)
    return True
def alan_say(icinde,x0,x1,y0,y1,n=700):
    "izgara sayimi (matematik koordinati)"
    dx,dy=(x1-x0)/n,(y1-y0)/n
    return sum(icinde(x0+(i+.5)*dx,y0+(j+.5)*dy) for i in range(n) for j in range(n))*dx*dy
def yakin_say(v,*a):es(alan_say(*a)/v,1,6e-3)
def cevrel(A,B,C):
    ax,ay=A;bx,by=B;cx,cy=C;d=2*(ax*(by-cy)+bx*(cy-ay)+cx*(ay-by))
    s=lambda p:p[0]**2+p[1]**2
    M=((s(A)*(by-cy)+s(B)*(cy-ay)+s(C)*(ay-by))/d,(s(A)*(cx-bx)+s(B)*(ax-cx)+s(C)*(bx-ax))/d)
    return M,dist(M,A)
def icteg(A,B,C):
    a,b,c=dist(B,C),dist(C,A),dist(A,B);p=a+b+c
    I=((a*A[0]+b*B[0]+c*C[0])/p,(a*A[1]+b*B[1]+c*C[1])/p)
    x,y=B,C;r=abs((y[0]-x[0])*(I[1]-x[1])-(y[1]-x[1])*(I[0]-x[0]))/a
    return I,r
def alan3(A,B,C):return abs((B[0]-A[0])*(C[1]-A[1])-(B[1]-A[1])*(C[0]-A[0]))/2
def ucgen(a,b,c,u):
    "B=(0,0), C sagda (|BC|=a), A ustte; |CA|=b, |AB|=c"
    x=(c*c+a*a-b*b)/(2*a);return (x*u,-S(c*c-x*x)*u),O,(a*u,0)
def sv(ic):return f'<svg class="sk" data-n="0" xmlns="http://www.w3.org/2000/svg">{ic}</svg>'

# ---------- sik denetimi ----------
def say(s):
    s=s.replace('−','-').replace('°','').replace('π','P')
    s=re.sub(r'√(\d+)',r'S(\1)',s)
    s=re.sub(r'(?<=[0-9P)])(?=[PS(])','*',s)
    return eval(s,{'S':S,'P':PI})
SORU=[];SENARYO=[]
def ekle(metin,ic,soru_,sik,harf,cozum,v,senaryo=False):
    n=len(SORU)+1;ds=[say(s) for s in sik]
    assert len(sik)==5 and all(a<b-1e-9 for a,b in zip(ds,ds[1:])),(n,ds)
    dg=[h_ for h_,d in zip('ABCDE',ds) if abs(d-v)<1e-7]
    assert dg==[harf],(n,dg,harf,v)
    SORU.append((metin,sv(ic),soru_,sik,harf,cozum))
    if senaryo:SENARYO.append(n)

# 1 icten teget, alan farki
R,r=7,3;es(R-r,4);es(PI*(R*R-r*r),40*PI);u=13;C=((R-r)*u,0);T=(R*u,0);es(dist(C,T),r*u)
o=cem(R*u,f=ACIK)+cem(r*u,C,MAV)+ln(O,C,Y,1.8)+nok(O,C)+nok(T)+h(O,'O',-11,0)+h(C,'M',10,11)+t(C[0]/2,-11,'4')
ekle('O ve M merkezli çemberler içten teğettir. İki dairenin alanları farkı 40π birimkaredir.',o,'Büyük çemberin yarıçapı kaç birimdir?',
 ['7','8','9','10','11'],'A','R − r = 4, R² − r² = 40 → R + r = 10 → R = 7',R)

# 9 en yakin / en uzak nokta
R,r,d=6,2,10;es(d-R-r,2);es(d+R+r,18);es(R,3*r);u=12;M=(d*u,0)
o=cem(R*u,f=ACIK)+cem(r*u,M,MAV)+nok(O,M)+ln(O,pt(R*u,120),CC,1.8)+ln(M,pt(r*u,90,M),CA,1.8)+yn(O,pt(R*u,120),'3r',-12,.55,13)+t(M[0]+8,-r*u/2,'r',13)+h(O,'O',-4,12)+h(M,'M',0,11)
ekle('Birbirinin dışında olan O ve M merkezli çemberlerin üzerindeki iki nokta arasındaki uzaklık en az 2, en çok 18 birimdir. O merkezli çemberin yarıçapı öbürünün 3 katıdır.',o,'r kaç birimdir?',
 ['1/2','1','3/2','2','3'],'D','18 − 2 = 2 · (3r + r) → r = 2',(18-2)/8)

# 2 uc teget cember
u=10;A,B,C=O,(6*u,0),(0,-8*u);ra,rb,rc_=2,4,6
es(dist(A,B),(ra+rb)*u);es(dist(A,C),(ra+rc_)*u);es(dist(B,C),(rb+rc_)*u)
o=cem(ra*u,A,ACIK)+cem(rb*u,B,MAV)+cem(rc_*u,C,'#def3e7')+cok([A,B,C])+nok(A,B,C)
for M,rr,a,s in((A,ra,215,'2'),(B,rb,-35,'4'),(C,rc_,135,'6')):
    q=pt(rr*u,a,M);o+=ln(M,q,CA,1.8)+(t(*pt(rr*u+9,a,M),s) if rr==2 else yn(M,q,s,10,.55))
o+=h(A,'A',7,9)+h(B,'B',11,-3)+h(C,'C',9,-8)
ekle('A, B, C merkezli, yarıçapları sırasıyla 2, 4 ve 6 olan çemberler ikişer ikişer dıştan teğettir.',o,'ABC üçgeninin alanı kaç birimkaredir?',
 ['12','24','30','36','48'],'B','Kenarlar 6, 8, 10 → dik üçgen → alan = 6 · 8 / 2 = 24',alan3(A,B,C)/u**2)

# 3 dis ortak teget, R bilinmiyor
R,r,d,tg=13,3,26,24;es(S(d*d-(R-r)**2),tg);u=7;c_=(R-r)/d;s_=S(1-c_*c_);M=(d*u,0)
A=(R*u*c_,-R*u*s_);B=(M[0]+r*u*c_,-r*u*s_);es(dist(A,B),tg*u)
o=cem(R*u,f=ACIK)+cem(r*u,M,MAV)+ln(A,B,CA,2.6)+ln(O,A,Y,1.6)+ln(M,B,Y,1.6)+kes_(O,M)+da(A,O,B,8)+da(B,M,A,8)+nok(O,M)
o+=yn(O,A,'R',11,.55)+t(M[0]+r*u+10,-r*u/2,'3')+yn(A,B,'24',11,.5)+h(A,'A',-2,-10)+h(B,'B',5,-10)+dim((0,R*u+12),(M[0],R*u+12),'26',-11,12)
ekle('[AB], O ve M merkezli çemberlerin ortak teğetidir.',o,'R kaç birimdir?',
 ['7','9','11','13','15'],'D','24² + (R − 3)² = 26² → R − 3 = 10 → R = 13',3+S(26**2-24**2))

# 4 halka icinde cark (senaryo)
R,r=10,3;u=9;M=(0,(R-r)*u);es(M[1]+r*u,R*u)
o=cem(R*u,f='none',k='#7a6a55',w=4)+cem(r*u,M,BOYA)+nok(O,M)+ln(O,pt(R*u,180),Y,1.6)+ln(M,pt(r*u,30,M),CA,1.8)+t(-R*u/2,-10,'10 cm')+t(M[0]-2,M[1]+11,'3 cm',10.5)
ekle('10 cm yarıçaplı çember biçimli bir halkanın içinde, 3 cm yarıçaplı bir çark halkaya hep değerek bir tam dolanım yapıyor.',o,'Çarkın merkezi kaç cm yol alır?',
 ['7π','10π','13π','14π','26π'],'D','Merkez, 10 − 3 = 7 yarıçaplı çember çizer: 2π · 7 = 14π',2*PI*dist(O,M)/u,True)

# 5 sinus orani
R=68;B,C,A=pt(R,210),pt(R,300),pt(R,60);es(aciz(A,B,C),45);es(aciz(B,A,C),60)
x=4*math.sin(rad(60))/math.sin(rad(45));es(dist(A,C)/dist(B,C)*4,x)
o=cem(R,f=ACIK)+cok([A,B,C])+aci(A,B,C,'45°',37)+aci(B,A,C,'60°',29)+h(A,'A',7,-9)+h(B,'B',-10,5)+h(C,'C',7,11)+yn(B,C,'4',-11,.5)+yn(A,C,'x',10,.55,13)
ekle('Çember üzerindeki A, B, C noktaları için m(BAC) = 45°, m(ABC) = 60° ve |BC| = 4’tür.',o,'|AC| = x kaç birimdir?',
 ['2√2','2√3','2√6','4√2','6'],'C','4 / sin 45° = x / sin 60° → x = 2√6',x)

# 27 kamera ve havuz (senaryo)
r,d=6,12;u=13;K=(d*u,0);v=2*math.degrees(math.acos(r/d))*PI/180*r;es(v,4*PI)
o=cem(r*u,f=SU,k='#2f6f9f',w=3)+kes_(O,K)+ln(O,pt(r*u,120),CA,1.8)+yn(O,pt(r*u,120),'6 m',-17,.6)+nok(O)+rc(K[0]-2,-8,20,16,'#555',rx=2)+cok([(K[0]-2,0),(K[0]-11,-7),(K[0]-11,7)],'#555','#555',1)+t(K[0]+4,-19,'kamera',11)+kes_(O,(0,r*u+14),GR,1)+kes_((K[0],8),(K[0],r*u+14),GR,1)+dim((0,r*u+14),(K[0],r*u+14),'12 m',-11,12)+h(O,'O',-11,8)
ekle('Daire biçimli bir havuzun merkezinden 12 m uzağa, havuz kenarı yüksekliğinde bir kamera konuyor (üstten görünüm).',o,'Kamera, havuz kenarının kaç metrelik kısmını görür?',
 ['2π','5π/2','3π','7π/2','4π'],'E','Teğet noktaları: cos θ = 6/12 → θ = 60°; 120°’lik yay = 4π',v,True)

# 6 cevrel + ic teget (dik ucgen)
u=17;A,B_,C=(0,-5*u),O,(12*u,0);I,r=icteg(A,B_,C);M,R=cevrel(A,B_,C);es(r,2*u);es(R,6.5*u)
T=pt(R,70,M)
o=cem(R,M)+cok([A,B_,C])+cem(r,I,ACIK,CC)+da(B_,A,C,9)+ln(I,pt(r,35,I),CA,1.8)+ln(M,T,CC,1.8)+nok(I,M)+yn(I,pt(r,35,I),'2',9,.5)+yn(M,T,'13/2',-18,.6)+h(A,'A',-6,-10)+h(B_,'B',-9,8)+h(C,'C',11,5)
ekle('ABC dik üçgeninin ([AB] ⊥ [BC]) iç teğet çemberinin yarıçapı 2, çevrel çemberinin yarıçapı 13/2’dir.',o,'ABC üçgeninin alanı kaç birimkaredir?',
 ['30','32','34','36','39'],'A','|AC| = 13, a + b = 13 + 2 · 2 = 17 → u = 15 → alan = u · r = 30',alan3(A,B_,C)/u**2)

# 7 tegetler dortgeni
tp=[5,5,3,2]  # A, B, C, D koselerindeki teget parcalari
lo,hi=.5,20
for _ in range(80):
    md=(lo+hi)/2
    if sum(2*math.degrees(math.atan(v/md)) for v in tp)>360:lo=md
    else:hi=md
rr=lo;mer_=[2*math.degrees(math.atan(v/rr)) for v in tp];es(sum(mer_),360);u=22
ac=[270-mer_[0]]
for v in mer_[:-1]:ac.append(ac[-1]+v)
V=[pt(rr*u/math.cos(rad(v/2)),a+v/2) for a,v in zip(ac,mer_)]
A,B,C,E=V
for i,kn in enumerate((10,8,5,7)):es(dist(V[i],V[(i+1)%4])/u,kn)
es(dist(A,B),10*u);es(A[1],B[1])
o=cok(V)+cem(rr*u,f=ACIK)+nok(O)+''.join(h(p,s_,p[0]/dist(O,p)*12,p[1]/dist(O,p)*12) for p,s_ in zip(V,'ABCD'))
for i,s_ in enumerate(('10','8','5','x')):
    p,q=V[i],V[(i+1)%4];m_=ara(p,q,.5);L_=dist(p,q);n_=((q[1]-p[1])/L_,-(q[0]-p[0])/L_)
    if n_[0]*m_[0]+n_[1]*m_[1]<0:n_=(-n_[0],-n_[1])
    o+=t(m_[0]+n_[0]*12,m_[1]+n_[1]*12,s_,13)
ekle('Bir çember, ABCD dörtgeninin dört kenarına da teğettir.',o,'|AD| = x kaç birimdir?',
 ['5','6','7','8','9'],'C','Teğet parçaları eşit → |AB| + |CD| = |BC| + |AD| → 10 + 5 = 8 + x → x = 7',10+5-8)

# 8 telde kayan halka (senaryo)
u=24;W=10*u;hk=(4*u,0);kp=(hk[0]+1.8*u,2.4*u);es(dist(hk,kp),3*u)
o=ln(O,(W,0),'#555',2.4)+rc(-6,-14,8,28,'#8a5a33')+rc(W-2,-14,8,28,'#8a5a33')+ln(hk,kp,'#a86a30',2)+cem(5,hk,'#fff',Y,2)
q=kp;o+=f'<ellipse cx="{q[0]+9}" cy="{q[1]+5}" rx="13" ry="8" fill="#8a5a33"/><circle cx="{q[0]+23}" cy="{q[1]}" r="7" fill="#8a5a33"/>'
o+=t((hk[0]+kp[0])/2+18,(hk[1]+kp[1])/2-3,'3 m')+t(hk[0],-13,'halka',11)+dim((0,-32),(W,-32),'10 m',11,12)
def tel(x,y):return (x-max(0,min(10,x)))**2+y*y<=9
yakin_say(60+9*PI,tel,-3,13,-3,3)
ekle('Düz bir arazide 10 m’lik gergin telde kayabilen halkaya, 3 m’lik tasmayla bir köpek bağlıdır. Halka telin bir ucundan öbür ucuna gidebiliyor.',o,'Köpeğin ulaşabildiği bölgenin alanı kaç m²’dir?',
 ['60','60 + 9π','60 + 18π','90 + 9π','90 + 18π'],'B','10 · 6 dikdörtgen + uçlarda iki yarım daire: 60 + 9π',10*6+PI*9,True)

# 10 ikizkenar ucgenin cevrel cemberi
u=13;A,B,C=ucgen(12,10,10,u);M,R=cevrel(A,B,C);es(R,6.25*u)
o=cem(R,M,ACIK)+cok([A,B,C])+h(A,'A',0,-11)+h(B,'B',-10,7)+h(C,'C',10,7)+yn(B,A,'10',12)+yn(A,C,'10',12)+yn(B,C,'12',-12)
ekle('Kenar uzunlukları 10, 10 ve 12 olan ABC üçgeni şekildeki gibi bir çemberin içine çizilmiştir.',o,'Çemberin yarıçapı kaç birimdir?',
 ['6','25/4','13/2','7','8'],'B','Yükseklik 8; R² = 6² + (8 − R)² → R = 25/4',R/u)

# 11 paralel iki kiris arasi
u=22;R=4*u;A,B_,C,E=pt(R,120),pt(R,60),pt(R,-30),pt(R,210)
es(dist(A,B_),4*u);es(dist(C,E),4*S(3)*u)
o=yol(f'M{P_(A)} L{P_(B_)} A{R} {R} 0 0 1 {P_(C)} L{P_(E)} A{R} {R} 0 0 1 {P_(A)} Z',BOYA,'none',0)+cem(R)+ln(A,B_,Y,1.8)+ln(C,E,Y,1.8)
o+=''.join(kes_(O,p) for p in(A,B_,C,E))+aci(O,A,B_,'60°',29)+aci(O,E,C,'120°',23,12)+nok(O)+h(A,'A',-7,-9)+h(B_,'B',7,-9)+h(C,'C',11,6)+h(E,'D',-11,6)+yn(O,B_,'4',-10,.65)
def serit(x,y):return x*x+y*y<=16 and -2<=y<=2*S(3)
v=8*PI+8*S(3);yakin_say(v,serit,-4,4,-4,4)
ekle('O merkezli, 4 yarıçaplı dairede [AB] ∥ [DC]’dir; m(AOB) = 60°, m(DOC) = 120°’dir. Kirişler merkezin farklı taraflarındadır.',o,'Kirişler arasında kalan boyalı alan kaç birimkaredir?',
 ['8π','8π + 4√3','16π − 8√3','8π + 8√3','32π/3 + 8√3'],'D','İki 90°’lik dilim + 60°’lik ve 120°’lik üçgenler: 8π + 4√3 + 4√3',v)

# 12 ortak tegetler arasindaki aci
R,r,d=9,4,10;assert R-r<d<R+r;u=12;M=(d*u,0);c_=(R-r)/d;s_=S(1-c_*c_);P=(d*u*R/(R-r),0)
T1,T2=(R*u*c_,-R*u*s_),(R*u*c_,R*u*s_);U1,U2=(M[0]+r*u*c_,-r*u*s_),(M[0]+r*u*c_,r*u*s_)
al=aciz(P,T1,T2);es(al,60)
o=cem(R*u,f=ACIK)+cem(r*u,M,MAV)+ln(ara(P,T1,1.1),P,Y,1.8)+ln(ara(P,T2,1.1),P,Y,1.8)+ln(O,T1,CA,1.6)+ln(M,U1,CA,1.6)+kes_(O,M)+nok(O,M)+ln(P,ara(T1,P,1.25),Y,1.8)+ln(P,ara(T2,P,1.25),Y,1.8)+aci(P,ara(T1,P,1.25),ara(T2,P,1.25),'α',25,13,14)
o+=yn(O,T1,'9',-10,.55)+yn(M,U1,'4',-9,.55)+dim((0,R*u+12),(M[0],R*u+12),'10',-11,12)
ekle('Yarıçapları 9 ve 4, merkezleri arası 10 birim olan iki çemberin dış ortak teğetleri α açısıyla kesişiyor.',o,'α kaç derecedir?',
 ['30°','45°','60°','90°','120°'],'C','sin(α/2) = (9 − 4) / 10 = 1/2 → α = 60°',al)

# 13 iki boru arasi (senaryo)
R,r=20,5;u=3.6;M1,M2,M=(-R*u,-R*u),(R*u,-R*u),(0,-r*u);es(dist(M1,M),(R+r)*u);es(dist(M1,M2),2*R*u)
o=cem(R*u,M1,'#e4e7ea')+cem(R*u,M2,'#e4e7ea')+cem(r*u,M,BOYA)+nok(M1,M2)+nok(M,r=2)+ln((-2*R*u-12,0),(2*R*u+12,0),'#8a8178',2)
for m_,a,s in((M1,135,'20 cm'),(M2,45,'20 cm')):
    q=pt(R*u,a,m_);o+=ln(m_,q,CA,1.6)+t(m_[0],m_[1]+15,s,11.5)
o+=ln(M,(34,22),GR,1)+t(42,28,'r',13)
ekle('20 cm yarıçaplı iki eş boru yerde birbirine değerek duruyor. Altlarındaki boşluğa, yere ve iki boruya değen ince bir boru yerleştiriliyor (yandan görünüm).',o,'İnce borunun yarıçapı r kaç cm’dir?',
 ['5','6','8','9','10'],'A','20² + (20 − r)² = (20 + r)² → r = 5',r,True)

# 14 ortak kiris
a_,b_,d=13,15,14;u=9;x0=(a_*a_-b_*b_+d*d)/(2*d);y0=S(a_*a_-x0*x0)
M=(d*u,0);A,B=(x0*u,-y0*u),(x0*u,y0*u);es(dist(M,A),b_*u)
o=cem(a_*u)+cem(b_*u,M)+ln(A,B,CA,2.8)+ln(O,A,Y,1.6)+ln(M,A,Y,1.6)+kes_(O,M)+nok(O,M)+nok(A,B,k=CA)+h(O,'O',7,12)+h(M,'M',8,13)+h(A,'A',0,-13)+h(B,'B',0,13)
o+=yn(O,A,'13',-11,.5)+yn(A,M,'15',-11,.5)+t((A[0]+M[0])/2,-10,'14')
xs_=-a_*u-14;o+=kes_(A,(xs_-5,A[1]),GR,1)+kes_(B,(xs_-5,B[1]),GR,1)+dim((xs_,B[1]),(xs_,A[1]),'x',11,14)
ekle('O ve M merkezli, yarıçapları 13 ve 15 olan çemberler A ve B’de kesişiyor. |OM| = 14’tür.',o,'|AB| = x kaç birimdir?',
 ['16','18','20','22','24'],'E','13² − a² = 15² − (14 − a)² → a = 5 → x = 2 · √(13² − 5²) = 24',2*y0)

# 15 buyuyen halkalar (senaryo)
u=9;M=(18*u,0)
kesisen=[k/1000 for k in range(1,30000) if abs(2*(k/1000)-k/1000)<18<3*(k/1000)]
v=len(kesisen)/1000;es(v,12,2e-3)
o=cem(6*u,f=SU,k='#2f6f9f')+cem(3*u,M,SU,'#2f6f9f')+nok(O,M)+kes_(O,M)+t(M[0]*.5+14,-10,'18 m')+t(0,6*u+14,'2 m/s')+t(M[0],6*u+14,'1 m/s')
for m_,rr,a in((O,6*u,135),(M,3*u,45)):
    p=pt(rr+3,a,m_);q=pt(rr+19,a,m_);o+=ln(p,q,CA,1.8)+cok([pt(7,a,q),pt(4,a+90,q),pt(4,a-90,q)],CA,CA,1)
ekle('Bir gölde aralarında 18 m olan iki noktaya aynı anda taş atılıyor. Oluşan çember biçimli halkaların yarıçapları saniyede 2 m ve 1 m büyüyor.',o,'İki halka kaç saniye boyunca iki noktada kesişir?',
 ['12','14','15','16','18'],'A','2t − t < 18 < 2t + t → 6 < t < 18 → 12 saniye',12,True)

# 16 donen yarim daire
d,al=12,45;u=17;L=d*u;A=O;B_=(L,0);B2=pt(L,al);M,M2=ara(A,B_,.5),ara(A,B2,.5);R=L/2
o=yol(f'M0 0 L{P_(B_)} A{L} {L} 0 0 0 {P_(B2)} A{R} {R} 0 0 0 0 0 Z',BOYA,'none',0)
o+=yol(f'M0 0 A{R} {R} 0 0 1 {P_(B_)} Z','#fff')+yol(f'M0 0 A{R} {R} 0 0 1 {P_(B2)}',k=Y)+yol(f'M{P_(B_)} A{L} {L} 0 0 0 {P_(B2)}',k=Y)+kes_(A,B2)
o+=aci(A,B_,B2,'45°',38)+nok(A,B_,B2)+h(A,'A',-10,4)+h(B_,'B',11,4)+h(B2,'B′',11,-6)+dim((0,19),(L,19),'12',-11,12)
def donen(x,y):
    ust=lambda a,b:(a-6)**2+b*b<=36 and b>=0
    c_,s_=math.cos(rad(al)),math.sin(rad(al));xr,yr=x*c_+y*s_,-x*s_+y*c_
    dilim=x*x+y*y<=144 and y>=0 and x>=0 and y<=x
    return (dilim or ust(xr,yr)) and not ust(x,y)
v=PI*d*d*al/360;yakin_say(v,donen,-2,13,-1,13)
ekle('[AB] çaplı yarım daire A noktası etrafında 45° döndürülünce B noktası B′ noktasına geliyor. |AB| = 12 birimdir.',o,'Boyalı bölgenin alanı kaç birimkaredir?',
 ['9π','12π','18π','24π','36π'],'C','Boyalı = yarım daire + dilim − yarım daire = π · 12² · 45/360 = 18π',v)

# 17 donen sehpa (senaryo)
u=22;W,H=8*u,6*u;A=O
o=rc(0,-H,W,H,'#e6cfae',Y)+nok(A,r=4)+h(A,'A',-10,4)+t(W/2,14,'8 dm')+t(W+24,-H/2,'6 dm')
q=[pt(50,a) for a in range(95,156,5)];o+=f'<polyline points="{" ".join("%.1f %.1f"%p for p in q)}" fill="none" stroke="{CA}" stroke-width="2"/>'
o+=cok([pt(50,164),pt(46,154),pt(55,155)],CA,CA,1)+t(pt(68,128)[0],pt(68,128)[1],'90°')
def sup(x,y):
    rr=math.hypot(x,y);th=math.degrees(math.atan2(y,x))
    if rr<1e-9:return True
    # nokta, [th-90, th] araligindaki bir donme acisinda dikdortgenin icine duser mi
    lo,hi=th-90,th
    if rr>10:return False
    a0=0 if rr<=8 else math.degrees(math.acos(8/rr))
    a1=90 if rr<=6 else math.degrees(math.asin(6/rr))
    return max(lo,a0)<=min(hi,a1)
v=25*PI+48;yakin_say(v,sup,-10,9,-1,11)
ekle('Üstten görünümü 8 dm × 6 dm’lik dikdörtgen olan bir sehpa, A köşesi çevresinde zeminde 90° döndürülüyor.',o,'Sehpanın süpürdüğü zemin bölgesinin alanı kaç dm²’dir?',
 ['25π','25π + 24','25π + 48','50π','100π'],'C','İki yarım dikdörtgen (24 + 24) + 10 yarıçaplı çeyrek daire: 25π + 48',v,True)

# 18 uc banka esit uzaklik (senaryo)
u=2.1;A,B,C=O,(50*u,0),(80*u*.5,-80*u*S(3)/2);M,R=cevrel(A,B,C);es(dist(B,C),70*u)
def bank(p):return rc(p[0]-9,p[1]-5,18,10,'#8a5a33',rx=2)
o=cok([A,B,C],'#e4f2e4','#5d7d5d',1.6)+bank(A)+bank(B)+bank(C)+aci(A,B,C,'60°',31,16)+h(A,'A',-15,6)+h(B,'B',16,6)+h(C,'C',0,-15)+yn(A,B,'50 m',-12)+yn(A,C,'80 m',20)
ekle('Bir parkta A, B, C noktalarında birer bank vardır. Üç banka da eşit uzaklıktaki bir noktaya çeşme yapılacaktır.',o,'Çeşmenin her banka uzaklığı kaç m olur?',
 ['35','70√3/3','45','50','70'],'B','|BC|² = 50² + 80² − 50 · 80 → |BC| = 70; 70 / sin 60° = 2R → R = 70√3/3',R/u,True)

# 19 sinusler toplami
R=78;A,B,C=pt(R,105),pt(R,195),pt(R,345)
# cizim: 75, 60, 45 derecelik ucgen (sema)
o=cem(R)+cok([A,B,C],ACIK)+nok(O)+ln(O,pt(R,270),CA,1.8)+yn(O,pt(R,270),'4',10,.65)+h(O,'O',-10,-2)+h(A,'A',-3,-11)+h(B,'B',-11,5)+h(C,'C',11,5)
ekle('Yarıçapı 4 olan O merkezli çember üzerindeki A, B, C noktaları için sin A + sin B + sin C = 5/2’dir.',o,'ABC üçgeninin çevresi kaç birimdir?',
 ['20','24','28','30','32'],'A','a + b + c = 2R(sin A + sin B + sin C) = 8 · 5/2 = 20',2*4*5/2)

# 20 cember - eskenar ucgen
u=13;R=4*S(3)*u;A,B,C=pt(R,90),pt(R,210),pt(R,330);es(dist(B,C),12*u)
o=cem(R,f=BOYA)+cok([A,B,C],'#fff')+h(A,'A',0,-11)+h(B,'B',-11,5)+h(C,'C',11,5)+t(0,B[1]-11,'12')
v=48*PI-36*S(3)
ekle('Kenarı 12 birim olan ABC eşkenar üçgeni şekildeki çemberin içine çizilmiştir.',o,'Boyalı bölgelerin alanları toplamı kaç birimkaredir?',
 ['24π − 36√3','48π − 72√3','36π − 36√3','48π − 54√3','48π − 36√3'],'E','R = 12 / (2 sin 60°) = 4√3 → 48π − 36√3',PI*(R/u)**2-alan3(A,B,C)/u**2)

# 21 robot supurge (senaryo)
u=9;s_=20*u;r=2*u;M=(s_*.55,-r)
o=rc(0,-s_,s_,s_,'#fbf6ee')+cok([(0,0),(s_,0),(s_,-s_),(0,-s_)],'none',Y,3.5)+cem(r,M,'#b9c2cc')+nok(M,r=2.5)+ln(M,pt(r,35,M),CA,1.8)+t(M[0]+26,-r-22,'2 dm')+t(s_/2,13,'20 dm')+t(-25,-s_/2,'20 dm')
def bos(x,y):
    cx=min(max(x,2),18);cy=min(max(y,2),18);return (x-cx)**2+(y-cy)**2>4
v=16-4*PI;es(alan_say(bos,0,20,0,20,1500),v,.05)
ekle('Kare bir odada, tabanı 2 dm yarıçaplı daire olan robot süpürge odanın her yerine gidiyor, duvarlara kadar yanaşıyor. Yalnız tabanının altı temizleniyor.',o,'Temizlenemeyen alan toplam kaç dm²’dir?',
 ['4 − π','8 − 2π','12 − 3π','16 − 4π','16'],'D','Her köşede 2² − π · 2²/4 = 4 − π; dört köşe: 16 − 4π',v,True)

# 22 60 derecelik acida teget cemberler
u=10;L=19*u;P=O
ms=[((2*k)*u,0) for k in(1,3,9)];rs=[1,3,9]
for (m_,rr) in zip(ms,rs):es(m_[0]*math.sin(rad(30)),rr*u)
es(ms[1][0]-ms[0][0],4*u);es(ms[2][0]-ms[1][0],12*u)
o=''.join(cem(rr*u,m_,f) for m_,rr,f in zip(ms,rs,(MAV,'#def3e7',ACIK)))+ln(P,pt(L,30),Y,1.8)+ln(P,pt(L,-30),Y,1.8)+nok(*ms,r=2.2)+aci(P,pt(L,30),pt(L,-30),'',0,7)+t(-18,0,'60°')+h(P,'P',-4,14)
o+=ln(ms[0],(19,-33),GR,1)+t(17,-41,'1')+ln(ms[2],pt(9*u,-45,ms[2]),CA,1.8)+yn(ms[2],pt(9*u,-45,ms[2]),'r',11,.55,13)
ekle('Köşesi P olan 60°’lik açının kollarına teğet üç çember, sırayla birbirine dıştan teğettir. En küçüğünün yarıçapı 1’dir.',o,'En büyük çemberin yarıçapı r kaç birimdir?',
 ['5','6','7','8','9'],'E','Merkez P’den 2r uzakta → ardışık yarıçaplar 3 katı: 1, 3, 9',ms[2][0]/u/2)

# 23 iki fiskiye (senaryo)
u=22;R=4*u;M=(R,0);T1,T2=pt(R,60),pt(R,-60);es(dist(M,T1),R)
o=yol(f'M{P_(T1)} A{R} {R} 0 0 1 {P_(T2)} A{R} {R} 0 0 1 {P_(T1)} Z',SU,'none',0)+cem(R)+cem(R,M)+ln(O,M,Y,1.6)+nok(O,M,r=4,k=CA)+t(R/2,-11,'4 m')
def mer(x,y):return x*x+y*y<=16 and (x-4)**2+y*y<=16
v=32*PI/3-8*S(3);yakin_say(v,mer,0,4,-4,4)
ekle('Bir bahçede 4 m arayla duran iki fıskiyenin her biri, 4 m yarıçaplı daire biçimli bir alanı suluyor.',o,'İki fıskiyenin de suladığı bölgenin alanı kaç m²’dir?',
 ['16π/3 − 4√3','32π/3 − 8√3','8π','32π/3','16π'],'B','İki adet 120°’lik daire parçası: 2 · (16π/3 − 4√3) = 32π/3 − 8√3',v,True)

# 24 A=60, r ve a
u=15;A,B,C=ucgen(14,16,10,u);I,r=icteg(A,B,C);es(r,2*S(3)*u);es(aciz(A,B,C),60)
F=(I[0],0)
o=cok([A,B,C])+cem(r,I,ACIK,CC)+nok(I)+ln(I,F,CA,1.8)+da(F,I,C,8)+t(I[0]+19,-r/2,'2√3')+aci(A,B,C,'60°',31,16)+h(A,'A',0,-11)+h(B,'B',-10,5)+h(C,'C',10,5)+t(7*u,13,'14')
v=alan3(A,B,C)/u**2
ekle('İç teğet çemberinin yarıçapı 2√3 olan ABC üçgeninde m(BAC) = 60° ve |BC| = 14’tür.',o,'ABC üçgeninin alanı kaç birimkaredir?',
 ['20√3','28√3','34√3','40√3','48√3'],'D','u − a = r / tan 30° = 6 → u = 20 → alan = u · r = 40√3',v)

# 25 uc cember arasindaki bosluk
u=26;R=2*u;M1,M2,M3=O,(2*R,0),(R,-R*S(3))
m12,m23,m13=ara(M1,M2,.5),ara(M2,M3,.5),ara(M1,M3,.5)
o=cem(R,M1)+cem(R,M2)+cem(R,M3)+yol(f'M{P_(m12)} A{R} {R} 0 0 0 {P_(m13)} A{R} {R} 0 0 0 {P_(m23)} A{R} {R} 0 0 0 {P_(m12)} Z',BOYA)+nok(M1,M2,M3)
o+=ln(M1,pt(R,225,M1),CA,1.8)+yn(M1,pt(R,225,M1),'2',-10,.55)
def bsl(x,y):
    pts=((0,0),(4,0),(2,2*S(3)))
    if any((x-a)**2+(y-b)**2<=4 for a,b in pts):return False
    return y>=0 and S(3)*x-y>=0 and S(3)*(4-x)-y>=0
v=4*S(3)-2*PI;es(alan_say(bsl,0,4,0,3.5,1500)/v,1,1e-2)
ekle('Yarıçapları 2 birim olan üç eş çember ikişer ikişer dıştan teğettir.',o,'Üç çemberin arasında kalan boyalı bölgenin alanı kaç birimkaredir?',
 ['2√3 − π','4√3 − 2π','8√3 − 4π','8 − 2π','4√3 − π'],'B','Kenarı 4 olan eşkenar üçgen − üç tane 60°’lik dilim: 4√3 − 2π',v)

# 26 dikdortgende iki cember
u=22;W,H=9*u,8*u;M1=(4*u,-4*u);r=1;M2=(W-r*u,-r*u);es(dist(M1,M2),(4+r)*u)
es(r*r-26*r+25,0)
o=rc(0,-H,W,H,'#fff',Y)+cem(4*u,M1,ACIK)+cem(r*u,M2,MAV)+nok(M1)+nok(M2,r=2)+t(W/2,13,'9')+t(-13,-H/2,'8')+ln(M2,(W+14,-r*u-12),GR,1)+t(W+21,-r*u-18,'r',13)
ekle('9 × 8’lik dikdörtgende büyük çember üç kenara; küçük çember iki kenara ve büyük çembere teğettir.',o,'Küçük çemberin yarıçapı r kaç birimdir?',
 ['1/2','3/4','1','5/4','3/2'],'C','(5 − r)² + (4 − r)² = (4 + r)² → r² − 26r + 25 = 0 → r = 1',r)

# 28 buyuk cember icinde uc cember
r=3;R=r+2*r/S(3);u=19;es(R,3+2*S(3))
ms=[pt((R-r)*u,a) for a in(90,210,330)];es(dist(ms[0],ms[1]),2*r*u)
o=cem(R*u,f=ACIK)+''.join(cem(r*u,m_,MAV)+nok(m_) for m_ in ms)+ln(ms[1],pt(r*u,240,ms[1]),CA,1.8)+yn(ms[1],pt(r*u,240,ms[1]),'3',-10,.55)+nok(O)+ln(O,pt(R*u,30),CC,1.8)+t(pt(R*u+12,30)[0],pt(R*u+12,30)[1],'R',13)
ekle('Yarıçapları 3 birim olan üç eş çember birbirine dıştan, R yarıçaplı çembere içten teğettir.',o,'R kaç birimdir?',
 ['3 + √3','3 + 2√3','3 + 3√3','9','6 + 2√3'],'B','Merkezler kenarı 6 olan eşkenar üçgen; R = 3 + 2√3',3+dist(O,ms[0])/u)

# 29 dis ve ic teget uzunluklari
R,r=9,4;d=S(250);es(S(d*d-(R-r)**2),15);es(S(d*d-(R+r)**2),9);u=11;M=(d*u,0)
def uc(c_,ic,yon):
    s_=S(1-c_*c_)*yon;A=(R*u*c_,-R*u*s_)
    return A,((M[0]-r*u*c_,r*u*s_) if ic else (M[0]+r*u*c_,-r*u*s_))
A,B_=uc((R-r)/d,False,1);C,E=uc((R+r)/d,True,-1);es(dist(A,B_),15*u);es(dist(C,E),9*u)
o=cem(R*u,f=ACIK)+cem(r*u,M,MAV)+ln(A,B_,CA,2.4)+ln(C,E,CA,2.4)+nok(O,M)+nok(A,B_,C,E,k=CA)+yn(A,B_,'15',11,.5,13)+yn(C,E,'9',11,.73,13)
o+=ln(O,pt(R*u,180),CC,1.8)+yn(O,pt(R*u,180),'R',-11,.5,13)+ln(M,pt(r*u,0,M),CC,1.8)+yn(M,pt(r*u,0,M),'r',10,.5,13)
ekle('Yarıçapları R ve r olan iki çemberin dış ortak teğet parçasının uzunluğu 15, iç ortak teğet parçasının uzunluğu 9 birimdir.',o,'R · r çarpımı kaçtır?',
 ['24','28','32','36','48'],'D','d² = 15² + (R − r)² = 9² + (R + r)² → 4Rr = 144 → Rr = 36',(15**2-9**2)/4)

# 30 capraz kayis (senaryo)
R,r,d=4,2,12;u=19;M=(d*u,0);c_=(R+r)/d;s_=S(1-c_*c_)
A1,A2=(R*u*c_,-R*u*s_),(R*u*c_,R*u*s_);B1,B2=(M[0]-r*u*c_,r*u*s_),(M[0]-r*u*c_,-r*u*s_)
v=2*dist(A1,B1)/u+(R+r)*rad(360-2*math.degrees(math.acos(c_)));es(v,12*S(3)+8*PI)
o=cem(R*u,f='#e4e7ea',k=GR,w=1)+cem(r*u,M,'#e4e7ea',GR,1)+yol(f'M{P_(A1)} L{P_(B1)} A{r*u} {r*u} 0 1 0 {P_(B2)} L{P_(A2)} A{R*u} {R*u} 0 1 1 {P_(A1)} Z','none','#7a3b16',3.2)
o+=nok(O,M)+ln(O,pt(R*u,180),CA,1.8)+yn(O,pt(R*u,180),'4',-11,.5)+ln(M,pt(r*u,0,M),CA,1.8)+yn(M,pt(r*u,0,M),'2',10,.5)+kes_((0,6),(0,R*u+12),GR,1)+kes_((M[0],6),(M[0],R*u+12),GR,1)+dim((0,R*u+12),(M[0],R*u+12),'12',-11,12)
ekle('Yarıçapları 4 ve 2 dm, merkezleri arası 12 dm olan iki kasnak ters yönde dönsün diye kayış çapraz takılmıştır.',o,'Gergin kayışın uzunluğu kaç dm’dir?',
 ['6√3 + 4π','12√3 + 4π','6√3 + 8π','12√3 + 6π','12√3 + 8π'],'E','Düz parçalar 2√(12² − 6²) = 12√3; her kasnakta 240°’lik yay: 2π · 6 · 2/3 = 8π',v,True)

# ---------- sayfa ----------
assert len(SORU)==30 and len(SENARYO)==10,SENARYO
def olc(sorular):
    svgs=[z[1] for z in sorular]
    with tempfile.TemporaryDirectory() as t_:
        json.dump(svgs,open(t_+'/i.json','w'))
        env=dict(os.environ,NODE_PATH=os.environ.get('NODE_PATH','/opt/node-tools/node_modules'))
        r_=subprocess.run(['node',os.path.join(D,'olc.js'),t_+'/i.json'],env=env,capture_output=True,text=True,check=True)
    return json.loads(r_.stdout)
BOYLAR={4:220,8:220,13:215,15:235}
BOYLAR.update({n_:240 for n_ in range(23,31)})  # son iki sayfa: 2+2 soru, buyuk sekil
for i,m in enumerate(olc(SORU)):
    x,y,w,hh=m['kutu'];x,y,w,hh=x-3,y-3,w+6,hh+6
    k_=min(1.25 if i>=22 else 1,326/w,BOYLAR.get(i+1,172)/hh)
    z=list(SORU[i]);z[1]=z[1].replace('class="sk" data-n="0"',f'viewBox="{x:.1f} {y:.1f} {w:.1f} {hh:.1f}" width="{w*k_:.1f}" height="{hh*k_:.1f}"');SORU[i]=tuple(z)
    if m['sorun']:print('soru',i+1,m['sorun'])
    if '-v' in sys.argv:print('soru',i+1,'w=%.0f h=%.0f k=%.2f'%(w,hh,k_))
print(Counter(z[4] for z in SORU),''.join(z[4] for z in SORU))
KIRLAR=(25,27,29)
H=test_sayfa('Çember ve Daire','ayt-cember-ve-daire-yeni-nesil-test',
 'İki&nbsp;çember&nbsp;• Ortak&nbsp;teğet&nbsp;• Teğet&nbsp;çemberler&nbsp;• Çevrel&nbsp;ve&nbsp;iç&nbsp;teğet&nbsp;çember&nbsp;• Daire&nbsp;parçası&nbsp;• Yuvarlanma',SORU,kir=KIRLAR)
H=H.replace('TYT Geometri','AYT Geometri')
p=H.split('<div class="siklar">')
for i in range(1,len(p)):
    n_=max(len(o) for o in SORU[i-1][3])
    k_=5 if n_<=6 else 3 if n_<=12 else 2
    p[i]=f'<div class="siklar" style="grid-template-columns:repeat({k_},1fr)">'+p[i]
H=p[0]+''.join(p[1:])
H=H.replace('</style></head>','.sik{white-space:nowrap}.siklar{column-gap:6px!important}</style></head>')
open(os.path.join(D,'test.html'),'w',encoding='utf-8').write(H)
