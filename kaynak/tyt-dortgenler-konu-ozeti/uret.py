"""Dörtgenler konu özeti üreticisi. Kullanım: python3 uret.py  ->  konu-ozeti.html"""
import os,sys,math
D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(D,'..','geo-akis'))
from sekil import *

ACIK=('#fde9d6','#e3ecff','#def3e7');PEMBE='#ffd9d9'
S=math.sqrt;dist=math.dist
# ---------- yardimcilar ----------
def mer(P):return (sum(p[0] for p in P)/len(P),sum(p[1] for p in P)/len(P))
def kutuk(W,pts,ic,ust=6,alt=6):
    xs=[p[0] for p in pts];ys=[p[1] for p in pts];cx=(min(xs)+max(xs))/2;y0=min(ys)-ust
    return svg(round(cx-W/2,1),round(y0,1),W,round(max(ys)+alt-y0,1),ic)
def yon(v,p,d):
    L=dist(v,p);return (v[0]+(p[0]-v[0])/L*d,v[1]+(p[1]-v[1])/L*d)
def kose(P,ad,d=10):
    G=mer(P);o=''
    for p,s in zip(P,ad):
        if s:q=yon(p,G,-d);o+=ko(q,s)
    return o
def dis(p,q,s,G,d=11,c_=KOY,z=11.5):
    "p-q kenarinin G'den uzak tarafina yazi"
    m=ara(p,q,.5);dx,dy=q[0]-p[0],q[1]-p[1];L=math.hypot(dx,dy);nx,ny=-dy/L,dx/L
    if nx*(m[0]-G[0])+ny*(m[1]-G[1])<0:nx,ny=-nx,-ny
    e=d+max(0,len(s)-1)*3*abs(nx);return tx(m[0]+nx*e,m[1]+ny*e,s,c_,z)
def tik(p,q,n=1,c_=KOY,t=.5):
    M=ara(p,q,t);L=dist(p,q);u=((q[0]-p[0])/L,(q[1]-p[1])/L);o=''
    for i in range(n):
        k=(i-(n-1)/2)*3.6;x,y=M[0]+u[0]*k,M[1]+u[1]*k
        o+=ln((x-u[1]*5,y+u[0]*5),(x+u[1]*5,y-u[0]*5),c_,1.6)
    return o
def ic_aci(v,p,q,s,d,c_=KOY,z=11):
    a,b=yon(v,p,10),yon(v,q,10);m=yon(v,ara(a,b,.5),d);return tx(m[0],m[1],s,c_,z)
def kes(a,b,c_,d):
    x1,y1=a;x2,y2=b;x3,y3=c_;x4,y4=d
    t=((x1-x3)*(y3-y4)-(y1-y3)*(x3-x4))/((x1-x2)*(y3-y4)-(y1-y2)*(x3-x4));return ara(a,b,t)
def alan(P):return abs(sum(P[i-1][0]*P[i][1]-P[i][0]*P[i-1][1] for i in range(len(P))))/2
def aciz(v,p,q):
    a=(p[0]-v[0],p[1]-v[1]);b=(q[0]-v[0],q[1]-v[1])
    return math.degrees(math.acos((a[0]*b[0]+a[1]*b[1])/math.hypot(*a)/math.hypot(*b)))
def dik(a,b,c_,d):return abs((b[0]-a[0])*(d[0]-c_[0])+(b[1]-a[1])*(d[1]-c_[1]))<1e-6
def K(P,u,dx=0,dy=0):return [(p[0]*u+dx,p[1]*u+dy) for p in P]
def yz(s):return s.replace('class="y"','class="y" style="line-height:17px"')
def H1(t,s,y):return yz(hu(t,s,y))
def yan(a,b,g=6):return f'<div style="display:flex;gap:{g}px;align-items:center">{a}{b}</div>'

# ---------- 1. Aci ve kosegen ----------
def dikk(p,q,r,s):return [(-p,0),(0,q),(r,0),(0,-s)]   # A sol, B alt, C sag, D ust
P=dikk(78,62,112,70);A,B,C_,E=P;O=(0,0);G=mer(P)
assert abs(dist(A,B)**2+dist(C_,E)**2-dist(B,C_)**2-dist(E,A)**2)<1e-6
o=cok(P,ACIK[0])+ln(A,C_,CA,2)+ln(B,E,CB,2)+da(O,C_,E,9)
o+=dis(A,B,'a',G,11,z=13)+dis(B,C_,'b',G,11,z=13)+dis(C_,E,'c',G,11,z=13)+dis(E,A,'d',G,11,z=13)
o+=tx(62,-10,'e',CA,13)+tx(10,-36,'f',CB,13)
f1=kutuk(235,P,o,8,8)
# ornek 1: acilar
def poly(acilar,L):
    d=[180.0]
    for i in range(1,4):d.append(d[-1]+180-acilar[i])
    u=[(math.cos(math.radians(t)),math.sin(math.radians(t))) for t in d]
    sx=sum(l*v[0] for l,v in zip(L,u));sy=sum(l*v[1] for l,v in zip(L,u))
    (a,b),(c_,e)=u[-2],u[-1];det=a*e-c_*b;s=(-sx*e+c_*sy)/det;t=(-a*sy+b*sx)/det
    assert s>10 and t>10
    P=[(0,0)]
    for l,v in zip(list(L)+[s,t],u):P.append((P[-1][0]+l*v[0],P[-1][1]+l*v[1]))
    assert dist(P[-1],P[0])<1e-6;P=P[:-1]
    for i in range(4):assert abs(aciz(P[i],P[i-1],P[(i+1)%4])-acilar[i])<1e-6
    return P
ac=[112,74,96,78];assert sum(ac)==360
P=poly(ac,[112,82])
o=cok(P)
for i,s in enumerate(['112°','74°','96°','x']):
    o+=arc(P[i],P[i-1],P[(i+1)%4],13,CC)+ic_aci(P[i],P[i-1],P[(i+1)%4],s,28 if s!='x' else 24,KOY if s!='x' else CA,11 if s!='x' else 14)
o11=kutuk(216,P,o,8,8)
# ornek 2: dik kosegenler
r=2;q=S(25-4);p=S(36-q*q);s=S(9-4)
P=K(dikk(p,q,r,s),17);A,B,C_,E=P;G=mer(P)
for a_,b_,v in((A,B,6),(B,C_,5),(C_,E,3),(E,A,2*S(5))):assert abs(dist(a_,b_)-v*17)<1e-6
o=cok(P)+ln(A,C_,CA,1.8)+ln(B,E,CA,1.8)+da((0,0),C_,E,8)+dis(A,B,'6',G)+dis(B,C_,'5',G)+dis(C_,E,'3',G)+dis(E,A,'x',G,11,CA,14)
o12=kutuk(216,P,o,14,12)
assert 36+9-25==20
def h1(d):
    P=dikk(30,26,36,28) if d else [(-30,6),(-14,26),(32,-8),(8,-28)]
    A,B,C_,E=P
    assert dik(A,C_,B,E)==bool(d)
    O=kes(A,C_,B,E);c_=CB if d else KIR
    o=cok(P)+ln(A,C_,c_,1.8)+ln(B,E,c_,1.8)+(da(O,C_,E,7) if d else '')
    return kutuk(84,P,o,5,5)
B1=kutu(1,'Açı ve Köşegen',ustu(f1,'İç açılar toplamı 360°',c('a² + c² = b² + d²',0)+'<br>Alan = e · f / 2','Bu iki bağıntı için<br><b>köşegenler dik</b> olmalı.'),
 H1('Örnek 1: x kaç derece?',o11,'360° − (112° + 74° + 96°)<br>x = 78°')+H1('Örnek 2: Köşegenler dik, x = ?',o12,'6² + 3² = 5² + x²<br>x = 2√5')
 +ht((h1(0),h1(1)),'Her dörtgende<br>e · f / 2','Yalnız <b>dik</b><br>köşegende'))

# ---------- 2. Yamuk ----------
def yam(a,c_,h,x):return [(0,0),(c_,0),(x+a,-h),(x,-h)]   # A sol alt, B sag alt, C sag ust, D sol ust
P=yam(105,215,90,45);A,B,C_,E=P;G=mer(P);M=ara(A,E,.5);N=ara(B,C_,.5)
assert abs(N[0]-M[0]-(105+215)/2)<1e-6
o=cok(P,ACIK[0])+ln(M,N,CA,2.6)+par(E,C_,.5)+par(A,B,.5)+tik(A,M)+tik(M,E)+tik(B,N,2)+tik(N,C_,2)
o+=ln(E,(45,0),GR,1.3,'5 3')+da((45,0),B,E,8)+tx(56,-22,'h',KOY,13)
o+=tx(97,-102,'a',KOY,13)+tx(107,13,'c',KOY,13)+tx((M[0]+N[0])/2+8,M[1]-11,'m',CA,14)
f2=kutuk(248,P,o,22,22)
# ornek 1
P=K(yam(7,15,8,3),10);A,B,C_,E=P;M=ara(A,E,.5);N=ara(B,C_,.5)
assert (7+15)/2==11
o=cok(P)+ln(M,N,CA,2.2)+par(E,C_,.6)+par(A,B,.6)+tik(A,M)+tik(M,E)+tik(B,N,2)+tik(N,C_,2)
o+=tx(65,-91,'x',CA,14)+tx((M[0]+N[0])/2,M[1]-10,'11',KOY,11.5)+tx(75,11,'15',KOY,11.5)
o21=kutuk(216,P,o,22,20)
# ornek 2: ikizkenar
u=11;P=K(yam(6,14,3,4),u);A,B,C_,E=P
assert abs(dist(A,E)-5*u)<1e-6 and abs(dist(B,C_)-5*u)<1e-6 and (6+14)*3/2==30
o=cok(P)+tik(A,E)+tik(B,C_)+par(E,C_,.55)+par(A,B,.55)
for X,F,o_ in((E,(4*u,0),B),(C_,(10*u,0),A)):o+=ln(X,F,GR,1.3,'4 3')+da(F,o_,X,6)
o+=tx(7*u,-3*u-10,'6',KOY,11.5)+tx(7*u,12,'14',KOY,11.5)+dis(A,E,'5',mer(P),13)+dis(B,C_,'5',mer(P),13)
o22=kutuk(216,P,o,24,20)
def h2(d):
    a,c_,h=24,44,30
    P=yam(a,c_,h,10)
    if d:o=cok(P,ACIK[2],Y,2)
    else:
        Q=[(c_,0),(c_+a,0),(c_+10+a,-h),(10+a,-h)]
        assert abs(alan(P)+alan(Q)-(a+c_)*h)<1e-6
        o=cok(P,PEMBE,Y,2)+cok(Q,PEMBE,KIR,1.6,'4 3');P=P+Q
    return kutuk(84,P,o,5,5)
B2=kutu(2,'Yamuk',ustu(f2,'Orta taban: iki tabanın ortalaması',c('m = (a + c) / 2',0)+'<br>Alan = (a + c) · h / 2','İkizkenar yamukta iki dikme indir:<br>uçlarda <b>(c − a) / 2</b> kalır.'),
 H1('Örnek 1: x kaç birim?',o21,'(x + 15) / 2 = 11<br>x = 7')+H1('Örnek 2: İkizkenar yamuğun alanı?',o22,'(14 − 6) / 2 = 4 '+OK+' h = 3<br>(6 + 14) · 3 / 2 = 30')
 +ht((h2(0),h2(1)),'(a + c) · h:<br>iki yamuğun alanı','Yarısını al:<br><b>/ 2</b>'))

# ---------- 3. Yamukta kosegenler ----------
def kos(P):A,B,C_,E=P;return kes(A,C_,B,E)
P=yam(105,200,132,38);A,B,C_,E=P;O=kos(P)
assert abs(dist(O,C_)/dist(O,A)-105/200)<1e-6 and abs(alan([A,O,E])-alan([B,O,C_]))<1e-6
assert abs(alan([A,O,E])**2-alan([E,O,C_])*alan([A,O,B]))<1e-3
o=cok([E,O,C_],ACIK[0],'none',0)+cok([A,O,B],ACIK[1],'none',0)+cok([A,O,E],ACIK[2],'none',0)+cok([B,O,C_],ACIK[2],'none',0)
o+=arc(A,B,C_,24,CC)+arc(C_,E,A,24,CC)+arc(B,A,E,22,CB)+arc(E,C_,B,22,CB)
o+=cok(P)+ln(A,C_,Y,1.8)+ln(B,E,Y,1.8)+par(E,C_,.5)+par(A,B,.5)
for t,s,k in(([E,O,C_],'S₁',CC),([A,O,B],'S₂',CA),([A,O,E],'S',CB),([B,O,C_],'S',CB)):
    g=cen(t);o+=tx(g[0],g[1],s,k,13)
o+=tx(90,-143,'a',KOY,13)+tx(100,13,'c',KOY,13)+kose(P,'ABCD',11)+tx(O[0]+14,O[1],'O',KOY,11.5,'Serif')
f3=kutuk(232,P,o,20,22)
# ornek 1: DC=6, AB=9, AC=10
u=14;P=K(yam(6,9,6,2),u);A,B,C_,E=P;O=kos(P)
assert abs(dist(A,C_)-10*u)<1e-6 and abs(dist(O,C_)-4*u)<1e-6
o=cok(P)+ln(A,C_,CA,2)+ln(B,E,Y,1.5)+par(E,C_,.5)+par(A,B,.5)+nk(O)
o+=tx(5*u,-6*u-10,'6',KOY,11.5)+tx(4.5*u,12,'9',KOY,11.5)+kose(P,'ABCD',11)+tx(O[0]-1,O[1]-12,'O',KOY,11.5,'Serif')
o31=kutuk(216,P,o+'',24,22)
# ornek 2
P=K(yam(4,10,7,2),15);A,B,C_,E=P;O=kos(P)
assert abs(alan([A,O,B])/alan([E,O,C_])-25/4)<1e-6 and 4+25+10+10==49
o=cok(P)+ln(A,C_,Y,1.6)+ln(B,E,Y,1.6)+par(E,C_,.7)+par(A,B,.7)
g=cen([E,O,C_]);o+=tx(g[0],g[1]-1,'4',CA,13);g=cen([A,O,B]);o+=tx(g[0],g[1]+2,'25',CA,13)
o32=kutuk(216,P,o,8,8)
def h3(d):
    P=yam(36,70,52,12);A,B,C_,E=P;O=kos(P)
    if d:o=cok([A,O,E],ACIK[2],'none',0)+cok([B,O,C_],ACIK[2],'none',0)
    else:o=cok([E,O,C_],PEMBE,'none',0)+cok([A,O,B],PEMBE,'none',0)
    o+=cok(P,'none',Y,2)+ln(A,C_,Y,1.4)+ln(B,E,Y,1.4)
    return kutuk(86,P,o,5,5)
B3=kutu(3,'Yamukta Köşegenler',ustu(f3,'Yan alanlar eşittir',c('S² = S₁ · S₂',0)+'<br>OC / OA = a / c','Üst ve alt üçgen <b>benzerdir</b>,<br>benzerlik oranı <b>a / c</b>.'),
 H1('Örnek 1: |AC| = 10 ise |OC| = ?',o31,'OC / OA = 6 / 9 = 2 / 3<br>|OC| = 10 · 2 / 5 = 4')+H1('Örnek 2: Yamuğun alanı?',o32,'S² = 4 · 25 '+OK+' S = 10<br>4 + 25 + 10 + 10 = 49')
 +ht((h3(0),h3(1)),'Üst alan =<br>alt alan','<b>Yan</b> alanlar<br>eşit'))

# ---------- 4. Paralelkenar ----------
def pk(a,x,h):return [(0,0),(a,0),(a+x,-h),(x,-h)]
P=pk(212,66,142);A,B,C_,E=P;O=ara(A,C_,.5);G=mer(P)
assert dist(O,ara(B,E,.5))<1e-6
o=cok(P,ACIK[0])+arc(A,B,E,20,CC)+arc(C_,E,B,20,CC)+arc(B,A,C_,17,CB)+arc(E,C_,A,17,CB)
o+=ln(A,C_,CA,1.8)+ln(B,E,CB,1.8)+nk(O)+cok(P)+tik(A,B,1)+tik(E,C_,1)+tik(A,E,2)+tik(B,C_,2)
o+=ic_aci(A,C_,E,'α',37,z=14)+ic_aci(C_,A,B,'α',37,z=14)+ic_aci(B,C_,E,'β',34,z=14)+ic_aci(E,A,B,'β',34,z=14)
for X,s,k in((A,'p',CA),(C_,'p',CA),(B,'q',CB),(E,'q',CB)):
    m=ara(X,O,.6);L=dist(X,O);n=(-(O[1]-X[1])/L,(O[0]-X[0])/L);o+=tx(m[0]+n[0]*11,m[1]+n[1]*11,s,k,14)
f4=kutuk(300,P,o,8,8)
# ornek 1: AB=7, AC=10, BD=8
a=7;ox=(25-16+49)/(2*a);oy=S(25-ox*ox);u=17
A,B,O=(0,0),(a*u,0),(ox*u,-oy*u);C_,E=ara(A,O,2),ara(B,O,2);P=[A,B,C_,E]
assert abs(dist(A,C_)-10*u)<1e-6 and abs(dist(B,E)-8*u)<1e-6 and 7+5+4==16
o=cok([A,B,O],ACIK[1],'none',0)+cok(P)+ln(A,C_,CA,1.8)+ln(B,E,CA,1.8)+kose(P,'ABCD',10)+tx(O[0],O[1]-12,'O',KOY,11.5,'Serif')+tx(a*u/2,12,'7',KOY,11.5)
o41=kutuk(216,P,o+nk(O),18,22)
# ornek 2: aciortay AD=5, EC=3
u=17;x=2.4;h=S(25-x*x);A,B,C_,E=P=K(pk(8,x,h),u);F=(E[0]+5*u,E[1])
assert abs(dist(E,F)-dist(E,A))<1e-6 and abs(aciz(A,E,F)-aciz(A,F,B))<1e-6
o=cok(P)+ln(A,F,CA,2)+arc(A,B,F,24,CC)+arc(A,F,E,21,CC)+dis(A,E,'5',mer(P))+dis(F,C_,'3',mer(P))+kose(P,'ABCD',10)+tx(F[0],F[1]-11,'E',KOY,11.5,'Serif')
o42=kutuk(216,P,o+nk(F),22,14)
assert 2*(8+5)==26
def h4(d):
    A,B,C_,E=P=pk(108,24,56);L=dist(A,E)
    F=(E[0]+L,E[1]) if d else ara(E,C_,.5)
    o=cok(P,'none',Y,2)+ln(A,F,CB if d else KIR,2)+nk(F)
    if d:o+=tik(E,A,1)+tik(E,F,1)
    else:o+=tik(E,F,1,KIR)+tik(F,C_,1,KIR)
    return kutuk(136,P,o+tx(F[0],F[1]-10,'E',KOY,11.5,'Serif'),18,6)
B4=kutu(4,'Paralelkenar',ustu(f4,'Karşılıklı kenar ve açılar eşit',c('α + β = 180°',0)+'<br>Köşegenler ortalar','<b>Açıortay</b>, paralelkenardan<br>ikizkenar üçgen ayırır.'),
 H1('Örnek 1: AC = 10, BD = 8. Çevre(AOB)?',o41,'|AO| = 5, |BO| = 4<br>7 + 5 + 4 = 16')+H1('Örnek 2: AE açıortay, çevre?',o42,'|DE| = 5 '+OK+' |AB| = 8<br>2 · (8 + 5) = 26')
 +ht((h4(0),h4(1)),'Açıortay<br>orta noktaya<br>gider','<b>|DE| = |AD|</b>'))

# ---------- 5. Paralelkenarda alan ----------
def ic_nokta(P,u,v):
    A,B,C_,E=P;return (A[0]+u*(B[0]-A[0])+v*(E[0]-A[0]),A[1]+v*(E[1]-A[1]))
def dort(P,p):A,B,C_,E=P;return [[E,C_,p],[B,C_,p],[A,B,p],[A,E,p]]  # ust, sag, alt, sol
P=pk(176,52,126);p=ic_nokta(P,.45,.55);T=dort(P,p)
assert abs(alan(T[0])+alan(T[2])-alan(P)/2)<1e-6
o=''
for t,f in zip(T,(ACIK[1],ACIK[0],ACIK[1],ACIK[0])):o+=cok(t,f,GR,1.2)
o+=cok(P)+nk(p)+tx(p[0]+11,p[1],'P',KOY,11.5,'Serif')
for t,s,k in zip(T,('S₁','S₂','S₃','S₄'),(CA,CC,CA,CC)):g=cen(t);o+=tx(g[0],g[1]+1,s,k,13)
f5=kutuk(244,P,o,8,8)
# ornek 1: AB=20, AD=24, AB'ye ait yukseklik 18, AD'ye ait h=15; iki yukseklik de B'den, ayaklar kenar ustunde
u=5.8;x=S(24**2-18**2);A,B,C_,E=P=K(pk(20,x,18),u)
assert abs(dist(A,E)-24*u)<1e-6 and 20*18==24*15
d_=((E[0]-A[0])/dist(A,E),(E[1]-A[1])/dist(A,E));t=(B[0]-A[0])*d_[0]+(B[1]-A[1])*d_[1];F2=(A[0]+d_[0]*t,A[1]+d_[1]*t)
F1=(B[0],E[1])
assert abs(dist(B,F2)-15*u)<1e-6 and .2<t/dist(A,E)<.8 and .2<(F1[0]-E[0])/(C_[0]-E[0])<.8
o=cok(P)+ln(B,F1,CA,1.8,'5 3')+da(F1,B,C_,8)+ln(B,F2,CB,1.8,'5 3')+da(F2,A,B,8)
o+=tx(F1[0]+13,F1[1]*.64,'18',CA,12)+tx(10*u,13,'20',KOY,11.5)
m=ara(A,E,.28);o+=tx(m[0]-13,m[1]-6,'24',KOY,11.5)
m=ara(B,F2,.55);o+=tx(m[0]+7,m[1]-10,'h',CB,14)
o51=kutuk(216,P,o,10,20)
# ornek 2: ust 7, sag 12, alt 14, sol 9
P=pk(160,40,108);p=ic_nokta(P,9/21,2/3);T=dort(P,p)
for t,v in zip(T,(7,12,14,9)):assert abs(alan(t)/alan(P)-v/42)<1e-6
o=cok(P)+''.join(ln(p,q,Y,1.5) for q in P)+nk(p)
for t,s in zip(T,('7','12','x','9')):g=cen(t);o+=tx(g[0],g[1]+1,s,KOY if s!='x' else CA,13 if s!='x' else 15)
o52=kutuk(216,P,o,8,8)
assert 9+12-7==14
def h5(d):
    P=pk(62,14,42);p=ic_nokta(P,.45,.55);T=dort(P,p);k=(0,2) if d else (0,1)
    o=''.join(cok(t,(ACIK[2] if d else PEMBE) if i in k else 'none',Y,1.2) for i,t in enumerate(T))+cok(P,'none',Y,2)
    return kutuk(86,P,o+nk(p),5,5)
B5=kutu(5,'Paralelkenarda Alan',ustu(f5,'Alan = taban · yükseklik',c('S₁ + S₃',0)+' = '+c('S₂ + S₄',2)+'<br>= Alan / 2','İki köşegen çizilirse<br><b>dört eşit alan</b> oluşur.'),
 H1('Örnek 1: h kaç birim?',o51,'20 · 18 = 24 · h<br>h = 15')+H1('Örnek 2: x kaçtır? (alanlar)',o52,'7 + x = 12 + 9<br>x = 14')
 +ht((h5(0),h5(1)),'Komşu iki<br>üçgen<br>yarım alan','<b>Karşılıklı</b><br>iki üçgen'))

# ---------- 6. Eskenar dortgen ve deltoid ----------
def del_(w,ust,alt_):return [(0,-ust),(-w,0),(0,alt_),(w,0)]   # A ust, B sol, C alt, D sag
def kite(P,rh):
    A,B,C_,E=P;O=(0,0);o=cok(P,ACIK[0])+ln(A,C_,CA,1.8)+ln(B,E,CB,1.8)+da(O,E,A,8)
    o+=tik(A,B)+tik(A,E)+tik(C_,B,1 if rh else 2)+tik(C_,E,1 if rh else 2)
    o+=tx(B[0]/2,11,'p',CB,12)+tx(E[0]/2,11,'p',CB,12)
    if rh:o+=tx(9,A[1]*.5,'q',CA,12)+tx(9,C_[1]*.55,'q',CA,12)
    return o
P=del_(48,72,72);g1=kutuk(116,P,kite(P,1),5,5)
P=del_(48,44,100);g2=kutuk(116,P,kite(P,0),5,5)
f6=yan(g1,g2,8)
# ornek 1: kenar 13, kosegen 10
u=5.2;P=del_(12*u,5*u,5*u)   # yatay kosegen 24
A,B,C_,E=P;assert abs(dist(A,B)-13*u)<1e-6 and 10*24/2==120
o=cok(P)+ln(A,C_,CA,1.8)+ln(B,E,GR,1.2,'4 3')+dis(A,E,'13',(0,0),11)+tx(-14,13,'10',CA,11.5)
for a_,b_ in((A,B),(B,C_),(C_,E),(E,A)):o+=tik(a_,b_)
o61=kutuk(216,P,o,16,16)
# ornek 2: deltoid 10,17, BD=16
u=6.6;P=del_(8*u,6*u,15*u);A,B,C_,E=P
assert abs(dist(A,B)-10*u)<1e-6 and abs(dist(C_,B)-17*u)<1e-6 and 16*21/2==168
o=cok(P)+ln(B,E,CA,1.8)+tik(A,B)+tik(A,E)+tik(C_,B,2)+tik(C_,E,2)+dis(A,B,'10',(0,0))+dis(A,E,'10',(0,0))+dis(B,C_,'17',(0,0))+dis(E,C_,'17',(0,0))+tx(0,10,'16',CA,11.5)
o62=kutuk(216,P,o,12,6)
def h6(d):
    P=del_(19,30,30) if d else del_(27,27,27)
    A,B,C_,E=P;c_=CB if d else KIR
    o=cok(P,'none',Y,2)+ln(A,C_,c_,1.8)+ln(B,E,c_,1.8)+da((0,0),E,A,6)
    return kutuk(84,P,o,5,5)
B6=kutu(6,'Eşkenar Dörtgen ve Deltoid',ustu(f6,'Köşegenler diktir',c('Alan = e · f / 2',0),'Eşkenar dörtgende ikisi de,<br>deltoidde <b>yalnız biri</b> ortalanır.'),
 H1('Örnek 1: Eşkenar dörtgenin alanı?',o61,'Yarımlar 5 ve 12 '+OK+' f = 24<br>10 · 24 / 2 = 120')+H1('Örnek 2: Deltoidin alanı?',o62,'Dik kenarlar: 6 ve 15<br>16 · (6 + 15) / 2 = 168')
 +ht((h6(0),h6(1)),'Köşegenler<br>hep eşit','Dik ama<br><b>eşit olmak<br>zorunda değil</b>'))

# ---------- 7. Dikdortgen ve kare ----------
def dd(W,H):return [(0,0),(W,0),(W,-H),(0,-H)]
P=dd(148,112);p=(78,-27)
assert all(abs(112*p[0]+s_*148*p[1]+k_)/dist((0,0),(112,148))>18 for s_,k_ in((1,0),(-1,-112*148)))
def pc(P,p,lab,cols):
    o=''
    for q,k in zip(P,cols):o+=ln(p,q,k,1.8)
    return o
assert abs(dist(p,P[0])**2+dist(p,P[2])**2-dist(p,P[1])**2-dist(p,P[3])**2)<1e-6
o=cok(P,ACIK[0])+pc(P,p,0,(CA,CB,CA,CB))+nk(p)+tx(p[0],p[1]-13,'P',KOY,11.5,'Serif')+kose(P,'ABCD',10)
g1=kutuk(172,P,o,18,18)
Q=dd(72,72);o=cok(Q,ACIK[1])+ln(Q[0],Q[2],CA,2)+da(Q[1],Q[0],Q[2],8)+tx(36,11,'a',KOY,13)+tx(83,-36,'a',KOY,13)+tx(23,-45,'a√2',CA,13)
g2=kutuk(106,Q+[(92,0),(-8,0)],o,6,20)
f7=yan(g1,g2,4)
# ornek 1: PA=9 PB=15 PC=13 PD=x=5 ; ox,oy: P'nin A'ya gore yeri
oy=8.6;ox=S(81-oy*oy);W=ox+S(225-oy*oy);Hh=oy+S(169-(225-oy*oy))
u=10.5;P=K(dd(W,Hh),u);p=(ox*u,-oy*u)
assert abs(ox/W+oy/Hh-1)/math.hypot(1/W,1/Hh)*u>14
assert 0<ox<W and 0<oy<Hh and W>1.1*Hh and 9**2+13**2==15**2+5**2
for q,v in zip(P,(9,15,13,5)):assert abs(dist(p,q)-v*u)<1e-6
o=cok(P)+pc(P,p,0,(Y,Y,Y,CA))+nk(p)+tx(p[0]+3,p[1]-13,'P',KOY,11,'Serif')+kose(P,'ABCD',10)
def seg(q,s,t,d,c_=KOY,z=11.5):
    m=ara(p,q,t);L=dist(p,q);n=(-(q[1]-p[1])/L,(q[0]-p[0])/L);return tx(m[0]+n[0]*d,m[1]+n[1]*d,s,c_,z)
o+=seg(P[0],'9',.5,-11)+seg(P[1],'15',.55,-11)+seg(P[2],'13',.55,11)+seg(P[3],'x',.6,11,CA,14)
o71=kutuk(216,P,o,17,17)
# ornek 2: kare kosegeni 10
Q=[(0,0),(80,0),(80,-80),(0,-80)]
o=cok(Q)+ln(Q[0],Q[2],CA,2)+tx(30,-50,'10',CA,13)
for i in range(4):o+=da(Q[i],Q[i-1],Q[(i+1)%4],8) if i!=0 and i!=2 else ''
for i in range(4):o+=tik(Q[i],Q[(i+1)%4])
o72=kutuk(216,Q,o,14,14)
assert abs((10/S(2))**2-50)<1e-9
def h7(d):
    Q=dd(52,52);c_=CB if d else KIR
    o=cok(Q,'none',Y,2)+ln(Q[0],Q[2],c_,2)+tx(26,9,'a',KOY,11)+tx(19 if d else 20,-33,'a√2' if d else '2a',c_,11)
    return kutuk(84,Q,o,5,17)
B7=kutu(7,'Dikdörtgen ve Kare',ustu(f7,'Köşegenler eşittir',c('PA² + PC²',0)+' = '+c('PB² + PD²',1),'Karenin köşegeni<br><b>a√2</b> olur.'),
 H1('Örnek 1: ABCD dikdörtgen, x = ?',o71,'9² + 13² = 15² + x²<br>x = 5')+H1('Örnek 2: Köşegeni 10 olan kare',o72,'a√2 = 10<br>Alan = a² = 50')
 +ht((h7(0),h7(1)),'Köşegen<br>= 2a','Köşegen<br><b>= a√2</b>'))

# ---------- 8. Sik tuzaklar ----------
u=9;P=K(yam(4,16,7,5),u);A,B,C_,E=P;M=ara(A,E,.5);N=ara(B,C_,.5)
o=cok(P)+ln(M,N,CA,2.2)+tik(A,M)+tik(M,E)+tik(B,N,2)+tik(N,C_,2)+par(E,C_,.75)+par(A,B,.7)
o+=tx(7*u,-7*u-10,'4',KOY,12)+tx(8*u,12,'16',KOY,12)+tx((M[0]+N[0])/2,M[1]-11,'?',CA,14)
t1=kutuk(280,P,o,22,20)
u=14;P=K(pk(8,3,4),u);A,B,C_,E=P
assert abs(dist(A,E)-5*u)<1e-6
o=cok(P)+ln(E,(3*u,0),CA,1.8,'5 3')+da((3*u,0),B,E,7)+tx(3*u+10,-2*u,'4',CA,12)+dis(A,E,'5',mer(P),12)+tx(4*u,12,'8',KOY,12)
t2=kutuk(280,P,o,10,20)
assert 8*4==32
u=6.4;P=del_(7*u,3*u,3*u);A,B,C_,E=P   # kosegenler 14 ve 6
o=cok(P)+ln(A,C_,CA,1.8)+ln(B,E,CB,1.8)+da((0,0),E,A,7)+dim((B[0],C_[1]+14),(E[0],C_[1]+14),'14',-11,12)+dim((E[0]+12,A[1]),(E[0]+12,C_[1]),'6',11,12)
t3=kutuk(280,P,o,8,42)
assert 6*14/2==42
u=10;P=del_(5*u,3*u,9*u);A,B,C_,E=P;Kk=(0,0)
o=cok(P)+ln(A,C_,CA,1.8)+ln(B,E,CB,1.8)+da(Kk,E,A,7)+tik(A,B)+tik(A,E)+tik(C_,B,2)+tik(C_,E,2)+kose(P,'ABCD',10)+tx(9,11,'K',KOY,11.5,'Serif')
o+=tx(9,-13,'3',KOY,12)+dim((72,A[1]),(72,C_[1]),'12',-12,12)
t4=kutuk(280,P,o,18,16)
assert 12-3==9
B8=kutu(8,'Sık Tuzaklar','',tz('Orta taban kaç?',t1,'16 − 4 = 12','(4 + 16) / 2 <b>= 10</b>')
 +tz('Paralelkenarın alanı?',t2,'8 · 5 = 40','8 · 4 <b>= 32</b>')
 +tz('Eşkenar dörtgenin alanı?',t3,'14 · 6 = 84','14 · 6 / 2 <b>= 42</b>')
 +tz('Deltoidde |AC| = 12, |KC| = ?',t4,'12 / 2 = 6','12 − 3 <b>= 9</b>'),'iki')

H=ozet_sayfa('Dörtgenler','tyt-dortgenler-konu-ozeti',
 'Açı ve köşegen&nbsp;• Yamuk&nbsp;• Paralelkenar&nbsp;• Eşkenar dörtgen&nbsp;• Deltoid&nbsp;• Dikdörtgen ve kare&nbsp;• Sık tuzaklar',
 '<b>Köşegeni çiz, dikmeyi indir.</b> Dörtgeni üçgenlere ayırıp eşit uzunlukları ara.',
 [[B1,B2],[B3,B4],[B5,B6],[B7,B8]])
H=H.replace('</style></head>','.k .b{font-size:15.5px}.k .o{font-size:14px;line-height:21px}.ust1{gap:6px}.h .y{text-align:center}</style></head>')
open(os.path.join(D,'konu-ozeti.html'),'w',encoding='utf-8').write(H)
