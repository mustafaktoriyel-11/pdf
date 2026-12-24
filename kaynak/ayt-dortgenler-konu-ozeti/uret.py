"""AYT Dörtgenler konu özeti üreticisi. Kullanım: python3 uret.py  ->  konu-ozeti.html"""
import os,sys,math
D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(D,'..','geo-akis'))
from sekil import *

S=math.sqrt;dist=math.dist
ACIK=('#fde9d6','#e3ecff','#def3e7');PEMBE='#ffd9d9'
def es(a,b):
    assert abs(a-b)<1e-6,(a,b)
    return True
sin=lambda d:math.sin(math.radians(d));cos=lambda d:math.cos(math.radians(d))
def mer(P):return (sum(p[0] for p in P)/len(P),sum(p[1] for p in P)/len(P))
def alan(P):return abs(sum(P[i-1][0]*P[i][1]-P[i][0]*P[i-1][1] for i in range(len(P))))/2
def aciz(v,p,q):
    a=(p[0]-v[0],p[1]-v[1]);b=(q[0]-v[0],q[1]-v[1])
    return math.degrees(math.acos((a[0]*b[0]+a[1]*b[1])/math.hypot(*a)/math.hypot(*b)))
def kes(a,b,c_,d):
    x1,y1=a;x2,y2=b;x3,y3=c_;x4,y4=d
    t=((x1-x3)*(y3-y4)-(y1-y3)*(x3-x4))/((x1-x2)*(y3-y4)-(y1-y2)*(x3-x4));return ara(a,b,t)
def yon(v,p,d):
    L=dist(v,p);return (v[0]+(p[0]-v[0])/L*d,v[1]+(p[1]-v[1])/L*d)
def kutuk(pts,ic,sol=14,sag=14,ust=14,alt=14,W=None):
    xs=[p[0] for p in pts];ys=[p[1] for p in pts];x0,x1=min(xs)-sol,max(xs)+sag;y0,y1=min(ys)-ust,max(ys)+alt
    return svg(round(x0,1),round(y0,1),round(x1-x0),round(y1-y0),ic)
def ad(P,harf,d=11,G=None):
    G=G or mer(P);return ''.join(ko(yon(p,G,-d),s) for p,s in zip(P,harf) if s)
def yaz(p,s,c_=KOY,z=12.5):return tx(p[0],p[1],s,c_,z)
def dis(p,q,s,G,d=12,c_=KOY,z=12.5):
    "p-q kenarinin G'den uzak tarafina yazi"
    m=ara(p,q,.5);dx,dy=q[0]-p[0],q[1]-p[1];L=math.hypot(dx,dy);nx,ny=-dy/L,dx/L
    if nx*(m[0]-G[0])+ny*(m[1]-G[1])<0:nx,ny=-nx,-ny
    e=d+max(0,len(s)-1)*3.6*abs(nx);return tx(m[0]+nx*e,m[1]+ny*e,s,c_,z)
def yayc(v,p,q,r,c_=CC,dol=True):
    a=math.atan2(p[1]-v[1],p[0]-v[0]);b=math.atan2(q[1]-v[1],q[0]-v[0]);s=1 if (b-a+math.pi)%(2*math.pi)-math.pi>0 else 0
    P=(v[0]+r*math.cos(a),v[1]+r*math.sin(a));Q=(v[0]+r*math.cos(b),v[1]+r*math.sin(b))
    o=f'<path d="M{v[0]:.1f} {v[1]:.1f} L{P[0]:.1f} {P[1]:.1f} A{r} {r} 0 0 {s} {Q[0]:.1f} {Q[1]:.1f} Z" fill="{c_}" fill-opacity=".18"/>' if dol else ''
    return o+f'<path d="M{P[0]:.1f} {P[1]:.1f} A{r} {r} 0 0 {s} {Q[0]:.1f} {Q[1]:.1f}" fill="none" stroke="{c_}" stroke-width="1.6"/>'
def aciyazi(v,p,q,s,d,c_=KOY,z=12):
    m=yon(v,ara(yon(v,p,10),yon(v,q,10),.5),d);return tx(m[0],m[1],s,c_,z)
def tik(p,q,n=1,c_=KOY,t=.5):
    M=ara(p,q,t);L=dist(p,q);u=((q[0]-p[0])/L,(q[1]-p[1])/L);o=''
    for i in range(n):
        k=(i-(n-1)/2)*4;x,y=M[0]+u[0]*k,M[1]+u[1]*k
        o+=ln((x-u[1]*5,y+u[0]*5),(x+u[1]*5,y-u[0]*5),c_,1.6)
    return o
def K(P,u):return [(p[0]*u,-p[1]*u) for p in P]      # matematik koordinati -> svg
def yz(s):return s.replace('class="y"','class="y" style="line-height:18px"')
def H1(t,s,y):return yz(hu(t,s,y))
def iki(a,b):return f'<div class="ikili"><div>{a[0]}<div class="df">{a[1]}</div></div><div>{b[0]}<div class="df">{b[1]}</div></div></div>'

# ---------- 1. Kosegenle alan ----------
def capraz(e1,e2,f1,f2,th,u):
    "kosegen kesisimi O: A(sol) C(sag) yatay; B, D th acili dogru uzerinde. D-O-C acisi th"
    d=(cos(th),sin(th));return K([(-e1,0),(-f1*d[0],-f1*d[1]),(e2,0),(f2*d[0],f2*d[1])],u)
P=capraz(84,112,42,57,62,1);A,B,C_,E=P;O=(0,0);G=mer(P)
es(alan(P),.5*dist(A,C_)*dist(B,E)*sin(62))
o=cok(P,ACIK[0])+ln(A,C_,CA,2)+ln(B,E,CB,2)+yayc(O,C_,E,20)+aciyazi(O,C_,E,'θ',32,CC,14)+cok(P)
o+=yaz((-46,12),'e',CA,15)+yaz(yon(O,E,50),'',CB)
m=ara(O,E,.52);o+=yaz((m[0]-12,m[1]-3),'f',CB,15)
f1=kutuk(P,o+ad(P,'ABCD'),22,22,20,20)
def orn1(e,f,th,u,lab,sol=20):
    P=capraz(e/2-.6,e/2+.6,f/2-.4,f/2+.4,th,u);A,B,C_,E=P;O=(0,0)
    es(dist(A,C_),e*u);es(dist(B,E),f*u)
    return P,cok(P)+ln(A,C_,CA,1.8)+ln(B,E,CB,1.8)
u=14.5
P,o=orn1(11,8,120,u,None);A,B,C_,E=P;O=(0,0)   # e=AC=11, f=BD=8
es(alan(P),22*S(3)*u*u)
o+=yayc(O,C_,E,13)+yaz((14,-23),'120°',CC,11.5)
def ustyazi(a,b,s,t,d,c_):
    "a->b uzerinde t noktasinda, normalde d uzakta"
    m=ara(a,b,t);L=dist(a,b);return yaz((m[0]+(b[1]-a[1])/L*d,m[1]-(b[0]-a[0])/L*d),s,c_,12.5)
o+=ustyazi(A,C_,'e',.3,-11,CA)+ustyazi(B,E,'f',.2,-11,CB)
o11=kutuk(P,o,12,12,12,12)
u=13.5
P,o=orn1(10,8,45,u,None);A,B,C_,E=P
es(alan(P),20*S(2)*u*u)
o+=yayc((0,0),C_,E,17)+aciyazi((0,0),C_,E,'θ',29,CC,13)+ustyazi(A,C_,'e',.22,-11,CA)+ustyazi(B,E,'f',.86,-12,CB)
o12=kutuk(P,o,16,12,12,12)
def h1(d):
    P=capraz(34,40,30,34,68,1);A,B,C_,E=P;O=(0,0);c_=CB if d else KIR
    o=cok(P)+ln(A,C_,Y,1.3)+ln(B,E,Y,1.3)
    o+=yayc(O,C_,E,13,c_) if d else yayc(A,B,E,14,c_)
    return kutuk(P,o,4,4,4,4)
B1=kutu(1,'Köşegenle Alan',ustu(f1,'Her dörtgende: iki köşegen ve aradaki açı',c('A = ½ · e · f · sin θ',0),'θ yerine 180° − θ da alınabilir:<br><b>sin θ = sin (180° − θ)</b>'),
 H1('Örnek 1: e = 11, f = 8<br>Alan = ?',o11,'½ · 11 · 8 · sin 120°<br>= 44 · √3/2 = 22√3')+H1('Örnek 2: e = 10, f = 8, θ dar<br>Alan = 20√2, θ = ?',o12,'½ · 10 · 8 · sin θ = 20√2<br>sin θ = √2/2 , θ = 45°')
 +ht((h1(0),h1(1)),'Kenarlar<br>arası açı','<b>Köşegenler</b><br>arası açı'))

# ---------- 2. Orta nokta dortgeni ----------
def ortalar(P):return [ara(P[i],P[(i+1)%4],.5) for i in range(4)]
def paral(M,P):
    A,B,C_,E=P
    for i in range(2):es(M[i+1][0]-M[i][0],M[(i+2)%4][0]-M[(i+3)%4][0]);es(M[i+1][1]-M[i][1],M[(i+2)%4][1]-M[(i+3)%4][1])
    es(dist(M[0],M[1]),dist(A,C_)/2);es(dist(M[1],M[2]),dist(B,E)/2);es(alan(M),alan(P)/2)
P=[(0,0),(62,47),(262,18),(96,-56)];A,B,C_,E=P;M=ortalar(P);paral(M,P)
o=cok(P,ACIK[0])+cok(M,ACIK[1],CB,2.4)+ln(A,C_,CA,1.6,'6 4')+ln(B,E,CA,1.6,'6 4')+cok(P)+nk(*M)
for i in range(4):o+=tik(P[i],M[i],i%4+1 if False else (1,2,3,4)[i])+tik(M[i],P[(i+1)%4],(1,2,3,4)[i])
o+=ad(P,'ABCD')+ad(M,'KLMN',11)
m=ara(A,C_,.84);o+=yaz((m[0],m[1]-9),'e',CA,14)
m=ara(B,E,.84);o+=yaz((m[0]+10,m[1]),'f',CA,14)
f2=kutuk(P,o,20,20,18,18)
u=14
P=K([(-4,0),(-1,-5),(5,0),(1.5,3)],u);M=ortalar(P)
def olcekli(e,f,th,u,sh=(.45,.55)):
    P=capraz(e*sh[0],e*(1-sh[0]),f*sh[1],f*(1-sh[1]),th,u);M=ortalar(P);paral(M,P);return P,M
P,M=olcekli(13,9,72,9.4);A,B,C_,E=P
o=cok(P)+cok(M,ACIK[1],CB,2)+ln(A,C_,CA,1.3,'5 3')+ln(B,E,CA,1.3,'5 3')+ad(P,'ABCD',10)+ad(M,'KLMN',9)
o21=kutuk(P,o,18,18,18,18)
es(9+13,22)
P,M=olcekli(8,6,90,11.5);A,B,C_,E=P;es(alan(M),12*11.5*11.5)
o=cok(P)+cok(M,ACIK[1],CB,2)+ln(A,C_,CA,1.3,'5 3')+ln(B,E,CA,1.3,'5 3')+da((0,0),C_,E,8)+ad(P,'ABCD',10)+ad(M,'KLMN',10)
o22=kutuk(P,o,18,18,18,18)
def h2(d):
    P=capraz(36,36,36,36,58,1) if False else capraz(26,46,30,42,66,1);M=ortalar(P)
    es(dist(P[0],P[2]),dist(P[1],P[3]));es(dist(M[0],M[1]),dist(M[1],M[2]))
    A,B,C_,E=P
    if d:o=cok(P,'none',Y,2)+cok(M,ACIK[2],CB,2)
    else:o=cok(P,'none',Y,2)+cok(M,PEMBE,KIR,2)
    return kutuk(P,o+ln(A,C_,Y,1,'4 3')+ln(B,E,Y,1,'4 3'),4,4,4,4)
B2=kutu(2,'Orta Nokta Dörtgeni',ustu(f2,'KLMN her zaman paralelkenar',c('|KL| = e/2 , |LM| = f/2',0)+'<br>Çevre = e + f<br>Alan(KLMN) = A / 2','e ⟂ f ise <b>dikdörtgen</b>,<br>e = f ise <b>eşkenar dörtgen</b>.'),
 H1('Örnek 1: AC = 13, BD = 9<br>Çevre(KLMN) = ?',o21,'e + f = 13 + 9<br>= 22')+H1('Örnek 2: AC ⟂ BD, AC = 8, BD = 6<br>Alan(KLMN) = ?',o22,'Dikdörtgen: 4 · 3<br>= 12')
 +ht((h2(0),h2(1)),'e = f ise<br>dikdörtgen','e = f ise<br><b>eşkenar<br>dörtgen</b>'))

# ---------- 3. Paralelkenarda sinus ----------
def pk(a,b,al,u):
    return K([(0,0),(a,0),(a+b*cos(al),b*sin(al)),(b*cos(al),b*sin(al))],u)
P=pk(200,128,62,1);A,B,C_,E=P;H=(E[0],0);es(alan(P),200*128*sin(62))
o=cok(P,ACIK[0])+yayc(A,B,E,24)+aciyazi(A,B,E,'α',37,CC,15)+ln(E,H,CA,1.6,'5 3')+da(H,B,E,9)+cok(P)
o+=dis(A,B,'a',mer(P),13,KOY,15)+dis(A,E,'b',mer(P),13,KOY,15)+yaz((H[0]+34,E[1]*.5),'b · sin α',CA,13)
f3=kutuk(P,o+ad(P,'ABCD'),34,20,20,26)
u=15;P=pk(8,5,120,u);A,B,C_,E=P;es(alan(P),20*S(3)*u*u)
o=cok(P)+yayc(A,B,E,17)+aciyazi(A,B,E,'120°',33,CC,11.5)+dis(A,B,'8',mer(P))+dis(B,C_,'5',mer(P))
o31=kutuk(P,o+ad(P,'ABCD'),18,18,18,28)
u=15;P=pk(7,6,68,u);A,B,C_,E=P
o=cok(P)+yayc(A,B,E,17)+aciyazi(A,B,E,'α',29,CC,13)+dis(A,B,'7',mer(P))+dis(A,E,'6',mer(P))
o32=kutuk(P,o+ad(P,'ABCD'),24,18,18,28)
def h3(d):
    P=pk(52,36,90 if d else 148,1)
    return kutuk(P,cok(P,ACIK[2] if d else PEMBE,CB if d else KIR,2),4,4,4,4)
B3=kutu(3,'Paralelkenarda Sinüs',ustu(f3,'İki komşu kenar ve aradaki açı',c('A = a · b · sin α',0),'Kenarlar sabitken alan en büyük:<br><b>α = 90°</b> (sin α = 1)'),
 H1('Örnek 1: Alan = ?',o31,'8 · 5 · sin 120°<br>= 40 · √3/2 = 20√3')+H1('Örnek 2: α değişiyor.<br>Alan en çok kaç?',o32,'sin α = 1 için<br>7 · 6 = 42')
 +ht((h3(0),h3(1)),'Açı büyürse<br>alan hep<br>büyür','En büyük<br><b>α = 90°</b>'))

# ---------- 4. Paralelkenarda kosinus ----------
P=pk(196,132,64,1);A,B,C_,E=P
es(dist(B,E)**2,196**2+132**2-2*196*132*cos(64));es(dist(A,C_)**2+dist(B,E)**2,2*(196**2+132**2))
o=cok(P,ACIK[0])+yayc(A,B,E,26)+yaz((A[0]+44*cos(44),A[1]-44*sin(44)),'α',CC,15)+ln(A,C_,CB,2)+ln(B,E,CA,2.6)+cok(P)
o+=dis(A,B,'a',mer(P),13,KOY,15)+dis(A,E,'b',mer(P),13,KOY,15)
def yanina(a,b,s,t,d,c_,z=15):
    m=ara(a,b,t);L=dist(a,b);return yaz((m[0]+(b[1]-a[1])/L*d,m[1]-(b[0]-a[0])/L*d),s,c_,z)
o+=yanina(E,B,'e',.26,13,CA)+yanina(A,C_,'f',.76,13,CB)
f4=kutuk(P,o+ad(P,'ABCD'),22,22,20,28)
u=19;P=pk(8,3,60,u);A,B,C_,E=P;es(dist(B,E),7*u)
o=cok(P)+yayc(A,B,E,15)+aciyazi(A,B,E,'60°',28,CC,11)+ln(B,E,CA,2)+dis(A,B,'8',mer(P))+dis(A,E,'3',mer(P))+yanina(E,B,'e',.4,11,CA,14)
o41=kutuk(P,o+ad(P,'ABCD'),18,18,18,28)
u=19;al=math.degrees(math.acos((16+49-49)/56));P=pk(7,4,al,u);A,B,C_,E=P;es(dist(B,E),7*u);es(dist(A,C_),9*u)
o=cok(P)+ln(B,E,CA,2)+ln(A,C_,CB,2)+dis(A,B,'7',mer(P))+dis(A,E,'4',mer(P))+yanina(E,B,'e',.27,11,CA,12.5)+yanina(A,C_,'f',.77,11,CB,14)
o42=kutuk(P,o+ad(P,'ABCD'),18,18,18,28)
def h4(d):
    P=pk(62,40,60,1);A,B,C_,E=P
    o=cok(P,'none',Y,2)+yayc(A,B,E,13)+(ln(B,E,CB,2.4) if d else ln(A,C_,KIR,2.4))
    return kutuk(P,o,4,4,4,4)
B4=kutu(4,'Paralelkenarda Kosinüs',ustu(f4,'e, α açısının karşısındaki köşegen',c('e² = a² + b² − 2ab · cos α',0)+'<br>'+c('e² + f²',0)+' = 2(a² + b²)','Öteki köşegende işaret değişir:<br><b>f² = a² + b² + 2ab · cos α</b>'),
 H1('Örnek 1: e = ?',o41,'e² = 64 + 9 − 2 · 8 · 3 · ½<br>= 49 , e = 7')+H1('Örnek 2: e = 7<br>f = ?',o42,'7² + f² = 2(7² + 4²)<br>f² = 81 , f = 9')
 +ht((h4(0),h4(1)),'α’yı görmeyen<br>köşegende<br>− işareti','− işareti<br><b>α’nın karşısında</b>'))

# ---------- 5. Yamukta ozel uzunluklar ----------
def yam(a,c_,h,x,u=1):return K([(0,0),(a,0),(x+c_,h),(x,h)],u)   # a alt, c ust
def kos(P):A,B,C_,E=P;return kes(A,C_,B,E)
def orta_kos(P):
    A,B,C_,E=P;return ara(A,C_,.5),ara(B,E,.5)
def paralel_kes(P):
    A,B,C_,E=P;O=kos(P);return kes(A,E,O,(O[0]+10,O[1])),O,kes(B,C_,O,(O[0]+10,O[1]))
def govde(P,w=2.2):
    A,B,C_,E=P;return cok(P,'none',Y,w)+ln(A,C_,Y,1.3)+ln(B,E,Y,1.3)+par(E,C_,.5)+par(A,B,.5)
P=yam(290,110,122,50);A,B,C_,E=P;M,N=orta_kos(P);es(dist(M,N),90)
o=cok(P,ACIK[0])+govde(P)+ln(M,N,CA,3)+nk(M,N)+dis(E,C_,'c',mer(P),13,KOY,15)+dis(A,B,'a',mer(P),13,KOY,15)
o+=yaz((M[0]-13,M[1]),'K',KOY,12)+yaz((N[0]+13,N[1]),'L',KOY,12)
g1=kutuk(P,o+ad(P,'ABCD'),18,18,22,26)
P=yam(290,150,122,40);A,B,C_,E=P;F,O,G_=paralel_kes(P);es(dist(F,G_),2*290*150/440);es(dist(F,O),dist(O,G_))
o=cok(P,ACIK[0])+govde(P)+ln(F,G_,CB,3)+nk(F,O,G_)+dis(E,C_,'c',mer(P),13,KOY,15)+dis(A,B,'a',mer(P),13,KOY,15)
o+=yaz((F[0]-13,F[1]),'E',KOY,12)+yaz((G_[0]+13,G_[1]),'F',KOY,12)+yaz((O[0],O[1]-17),'O',KOY,12)
g2=kutuk(P,o+ad(P,'ABCD'),20,20,22,26)
top5=iki((g1,'K, L: köşegen orta noktaları<br>'+c('|KL| = (a − c) / 2',0)),(g2,'EF ∥ AB, O’dan geçer (a: büyük taban)<br>'+c('|EF| = 2ac / (a + c) , |EO| = |OF|',1)))
u=11.5;P=yam(17,5,8,4,u);A,B,C_,E=P;M,N=orta_kos(P);es(dist(M,N),6*u)
o=govde(P,2)+ln(M,N,CA,2.6)+nk(M,N)+dis(E,C_,'5',mer(P))+dis(A,B,'17',mer(P))+yaz((M[0]-11,M[1]),'K',KOY,11)+yaz((N[0]+11,N[1]),'L',KOY,11)
o51=kutuk(P,o+ad(P,'ABCD',10),18,18,22,26)
u=13.5;P=yam(15,10,7,1.5,u);A,B,C_,E=P;F,O,G_=paralel_kes(P);es(dist(F,G_),12*u);es(dist(F,O),6*u)
o=govde(P,2)+ln(F,G_,CB,2.4)+nk(F,O,G_)+dis(E,C_,'10',mer(P))+dis(A,B,'15',mer(P))+yaz((F[0]-11,F[1]),'E',KOY,11)+yaz((G_[0]+11,G_[1]),'F',KOY,11)+yaz((O[0],O[1]-15),'O',KOY,11)
o52=kutuk(P,o+ad(P,'ABCD',10),18,18,22,26)
def h5(d):
    P=yam(86,30,52,20);M,N=orta_kos(P)
    return kutuk(P,govde(P,2)+ln(M,N,CB if d else KIR,2.6)+nk(M,N),4,4,4,4)
B5=kutu(5,'Yamukta Özel Uzunluklar',top5,
 H1('Örnek 1: |KL| = ?',o51,'(17 − 5) / 2<br>= 6')+H1('Örnek 2: EF ∥ AB, |EO| = ?',o52,'|EF| = 2 · 15 · 10 / 25 = 12<br>|EO| = 6')
 +ht((h5(0),h5(1)),'|KL| =<br>(a + c) / 2','|KL| =<br><b>(a − c) / 2</b>'))

# ---------- 6. Kare ----------
def kare(s):return [(0,-s),(0,0),(s,0),(s,-s)]   # A sol ust, B sol alt, C sag alt, D sag ust
P=kare(146);A,B,C_,E=P;M=ara(B,C_,.5);N=ara(C_,E,.5);Kk=kes(A,M,B,N)
es(aciz(Kk,A,B),90);es(math.tan(math.radians(aciz(A,M,N))),.75)
o=cok(P,ACIK[0])+yayc(A,M,N,44)+aciyazi(A,M,N,'θ',57,CC,15)+ln(A,M,CA,2)+ln(A,N,CA,2)+ln(B,N,CB,2)+da(Kk,A,N,9)+cok(P)
o+=tik(B,M)+tik(M,C_)+tik(C_,N)+tik(N,E)+ad(P,'ABCD')+yaz((M[0],13),'M',KOY,12)+yaz((N[0]+13,N[1]),'N',KOY,12)
f6=kutuk(P,o,24,26,18,24)
s=116;P=kare(s);A,B,C_,E=P;M=ara(B,C_,.5);N=ara(C_,E,.5);Kk=kes(A,M,B,N);u=s/(2*S(5));es(dist(A,Kk),4*u)
o=cok(P)+ln(A,M,CA,2)+ln(B,N,CB,2)+da(Kk,A,N,8)+tik(B,M)+tik(M,C_)+tik(C_,N)+tik(N,E)+ad(P,'ABCD',10)+yaz((M[0],13),'M',KOY,11)+yaz((N[0]+12,N[1]),'N',KOY,11)+yaz((Kk[0]-3,Kk[1]+15),'K',KOY,11)
o+=yaz((s/2,-s-11),'2√5')
o61=kutuk(P,o,22,24,22,22)
P=kare(116);A,B,C_,E=P;Ee=ara(B,C_,1/3);es(math.tan(math.radians(aciz(A,Ee,C_))),.5)
o=cok(P)+yayc(A,Ee,C_,44)+aciyazi(A,Ee,C_,'θ',58,CC,13)+ln(A,Ee,CA,2)+ln(A,C_,CA,2)+cok(P)+ad(P,'ABCD',10)+yaz((Ee[0],13),'E',KOY,11)
o+=yaz((19,11),'1')+yaz((77,11),'2')+nk(Ee)
o62=kutuk(P,o,22,22,20,22)
def h6(d):
    P=kare(60);A,B,C_,E=P;M=ara(B,C_,.5);N=ara(C_,E,.5);c_=CB if d else KIR
    o=cok(P,'none',Y,2)+yayc(A,M,N,24,c_)+ln(A,M,c_,1.8)+ln(A,N,c_,1.8)
    return kutuk(P,o,4,4,4,4)
B6=kutu(6,'Karede Açı ve Uzunluk',ustu(f6,'M ve N orta noktalar: açıyı parçala',c('AM ⟂ BN',1)+'<br>'+c('tan θ = 3/4',0),'tan (DAN) = tan (BAM) = ½<br><b>θ = 90° − 2β</b> (tan β = ½)'),
 H1('Örnek 1: M, N orta nokta<br>|AK| = ?',o61,'|AM| = √(20 + 5) = 5<br>|AK| · 5 = 20 , |AK| = 4')+H1('Örnek 2: |BE| = 1, |EC| = 2<br>tan θ = ?',o62,'θ = 45° − (BAE açısı)<br>(1 − ⅓) / (1 + ⅓) = ½')
 +ht((h6(0),h6(1)),'θ = 45°','<b>tan θ = 3/4</b>'))

# ---------- 7. Katlama ----------
def katla(W,H,u):
    "D, AE boyunca katlanip [BC] uzerindeki F'ye gelir"
    A,B,C_,E=(0,0),(W,0),(W,H),(0,H);bf=S(H*H-W*W);F=(W,bf);x=(W*W+(H-bf)*0+0,0)
    fc=H-bf;de=(fc*fc+W*W)/(2*W);P=(de,H)
    es(dist(A,F),H);es(dist(P,F),de)
    return K([A,B,C_,E,P,F],u)
def katsek(W,H,u,dolu=True):
    A,B,C_,E,P,F=katla(W,H,u)
    o=cok([A,F,P],ACIK[0],'none',0)+ln(A,E,GR,1.4,'5 3')+ln(E,P,GR,1.4,'5 3')+ln(A,B,Y,2.2)+ln(B,C_,Y,2.2)+ln(C_,P,Y,2.2)+ln(P,A,CA,2.2)+ln(A,F,CC,2.2)+ln(P,F,CC,2.2)
    return (A,B,C_,E,P,F),o
(A,B,C_,E,P,F),o=katsek(134.4,160,1)
o+=da(F,A,P,10)+da(B,A,F,9)+da(C_,B,P,9)+tik(A,E,2)+tik(A,F,2)+tik(E,P)+tik(P,F)
o+=ad([A,B,C_,E],'ABCD',11)+yaz((P[0],P[1]-13),'E',KOY,12)+yaz((F[0]+13,F[1]),'F',KOY,12)
f7=kutuk([A,B,C_,E],o,22,26,22,22)
u=13;(A,B,C_,E,P,F),o=katsek(8,10,u)
es(dist(E,P),5*u)
o+=da(F,A,P,8)+da(B,A,F,8)+ad([A,B,C_,E],'ABCD',10)+yaz((P[0],P[1]-12),'E',KOY,11)+yaz((F[0]+12,F[1]),'F',KOY,11)
o+=yaz((4*u,13),'8')+yaz((-13,-5*u),'10')+yaz((2.5*u,-10*u-11),'x',CA,14)
o71=kutuk([A,B,C_,E],o,26,24,22,22)
u=17;A,B,C_,E=K([(0,0),(9,0),(9,3),(0,3)],u)
# B, AC kosegeni boyunca katlanir: B'
B2_=(7.2*u,-5.4*u)
es(dist(A,B2_),9*u);es(dist(C_,B2_),3*u)
T=kes(A,B2_,E,C_);es(dist(E,T),4*u);es(dist(A,T),5*u);es(math.tan(math.radians(aciz(A,E,T))),4/3)
o=cok([A,T,C_],ACIK[1],'none',0)+yayc(A,E,T,19)+aciyazi(A,E,T,'θ',29,CC,12)+ln(A,B,GR,1.4,'5 3')+ln(B,C_,GR,1.4,'5 3')+ln(A,E,Y,2)+ln(E,C_,Y,2)+ln(A,C_,CA,2)+ln(A,B2_,CC,2)+ln(C_,B2_,CC,2)+da(B2_,A,C_,8)
o+=ko((-11,3),'A')+ko((B[0]+11,3),'B')+ko((C_[0]+11,C_[1]),'C')+ko((-11,E[1]),'D')+ko((B2_[0],B2_[1]-12),'B′')+ko((T[0]-4,T[1]-12),'T')+yaz((4.5*u,13),'9')+yaz((B[0]+13,B[1]*.5+C_[1]*.5),'3')
o72=kutuk([A,B,C_,E,B2_],o,22,24,22,22)
def h7(d):
    (A,B,C_,E,P,F),o=katsek(50,60,1)
    o+=tik(P,F,1,CB if d else KIR)+(tik(E,P,1,CB) if d else tik(P,C_,1,KIR))
    return kutuk([A,B,C_,E],o,6,6,6,6)
B7=kutu(7,'Dikdörtgende Katlama',ustu(f7,'Katlanan parça eştir',c('|AF| = |AD|',0)+'<br>'+c('|EF| = |ED|',0),'Kalan dik üçgende <b>Pisagor</b>,<br>açı sorulursa <b>tanjant</b>.'),
 H1('Örnek 1: AE boyunca katla<br>|DE| = x = ?',o71,'|BF| = 6 , |FC| = 4<br>x² = 4² + (8 − x)² , x = 5')+H1('Örnek 2: AC boyunca katla<br>tan θ = ?',o72,'|AT| = |TC| = y<br>y² = 3² + (9 − y)² , y = 5<br>|DT| = 4 , tan θ = 4/3')
 +ht((h7(0),h7(1)),'|EF| = |EC|','<b>|EF| = |ED|</b>'))

# ---------- 8. Sik tuzaklar ----------
P=pk(10,6,30,13);A,B,C_,E=P;es(alan(P),30*13*13)
o=cok(P)+yayc(A,B,E,24)+aciyazi(A,B,E,'30°',44,CC,11.5)+dis(A,B,'10',mer(P))+dis(B,C_,'6',mer(P))
t1=kutuk(P,o,16,20,14,22)
u=21;P=pk(6,4,60,u);A,B,C_,E=P;es(dist(A,C_),S(76)*u)
o=cok(P)+yayc(A,B,E,18)+yaz((A[0]+37*cos(42),A[1]-37*sin(42)),'60°',CC,11)+ln(A,C_,CA,2)+dis(A,B,'6',mer(P))+dis(A,E,'4',mer(P))+yanina(A,C_,'?',.7,12,CA,14)
t2=kutuk(P,o+ad(P,'ABCD',10),18,18,18,26)
P,M=olcekli(12,9,74,12);A,B,C_,E=P
o=cok(P)+cok(M,ACIK[1],CB,2)+ad(P,'ABCD',10)+ad(M,'KLMN',10)
t3=kutuk(P,o,18,18,18,18)
u=15;P=yam(12,4,5,3,u);A,B,C_,E=P;F,O,G_=paralel_kes(P);es(dist(F,G_),6*u)
o=govde(P,2)+ln(F,G_,CB,2.4)+nk(F,O,G_)+dis(E,C_,'4',mer(P))+dis(A,B,'12',mer(P))+yaz((F[0]-11,F[1]),'E',KOY,11)+yaz((G_[0]+11,G_[1]),'F',KOY,11)+yaz((O[0],O[1]+13),'O',KOY,11)
t4=kutuk(P,o,18,18,22,24)
es(2*4*12/16,6)
B8=kutu(8,'Sık Tuzaklar','',tz('Paralelkenarın alanı?',t1,'½ · 10 · 6 · ½ = 15','10 · 6 · sin 30° <b>= 30</b><br>½ yalnız köşegenlerde')
 +tz('|AC| = ?',t2,'AC² = 36 + 16 − 24<br>= 28','AC² = 36 + 16 <b>+</b> 24<br><b>AC = 2√19</b>')
 +tz('Alan(ABCD) = 72<br>Alan(KLMN) = ?',t3,'72 / 4 = 18','72 / 2 <b>= 36</b>')
 +tz('O’dan geçen EF ∥ AB, |EF| = ?',t4,'(4 + 12) / 2 = 8','2 · 4 · 12 / 16 <b>= 6</b>'),'iki')

H=ozet_sayfa('Dörtgenler','ayt-dortgenler-konu-ozeti',
 'Köşegenle alan&nbsp;• Orta nokta dörtgeni&nbsp;• Paralelkenar&nbsp;• Yamuk&nbsp;• Kare&nbsp;• Katlama&nbsp;• Sık tuzaklar',
 '<b>Köşegeni çiz, açıyı seç.</b> Sinüs alanı, kosinüs uzunluğu verir.',
 [[B1,B2],[B3,B4],[B5,B6],[B7,B8]])
H=H.replace('TYT Geometri','AYT Geometri')
H=H.replace('</style></head>','.k .b{font-size:15px}.k .o{font-size:15px;line-height:23px}.ust1{gap:6px}.h .y{text-align:center}.h .et{line-height:15px}'
 '.bk .ust1{padding:7px 16px 7px 12px}.bk .h{padding:5px 4px 6px}.bk .h .y{min-height:36px}.bk .h .et{margin-bottom:2px}.hata .s+.s{margin-top:4px}'
 '.ikili{display:grid;grid-template-columns:1fr 1fr;padding:6px 4px 6px}.ikili>div{text-align:center}.ikili>div+div{border-left:1px solid var(--kenar)}.df{font-size:13px;font-weight:700;line-height:20px}</style></head>')
open(os.path.join(D,'konu-ozeti.html'),'w',encoding='utf-8').write(H)
