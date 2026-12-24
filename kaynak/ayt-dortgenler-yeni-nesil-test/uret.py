"""AYT Dörtgenler yeni nesil test üreticisi. Kullanım: python3 uret.py [-v]  ->  test.html
Her cevap koordinatlardan ya da kaba kuvvetle hesaplanır, beş şık tek tek sınanır (yalnız biri doğru); yazı çakışmaları olc.js ile ölçülür."""
import os,sys,math,re,json,subprocess,tempfile
from collections import Counter
D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(D,'..','geo-akis'))
from sekil import *

S=math.sqrt;dist=math.dist
NOTR,KOYU,DOLU='#eef1f4','#c9d0d8','#fde0c2'
sin=lambda d:math.sin(math.radians(d));cos=lambda d:math.cos(math.radians(d))
def yakin(a,b):return abs(a-b)<1e-7
def M(pts,u):"matematik koordinati (y yukari) -> svg";return [(x*u,-y*u) for x,y in pts]
def pol(o,r,t):return (o[0]+r*cos(t),o[1]+r*sin(t))
def mer(P):return (sum(p[0] for p in P)/len(P),sum(p[1] for p in P)/len(P))
def yon(v,p,d):
    L=dist(v,p);return (v[0]+(p[0]-v[0])/L*d,v[1]+(p[1]-v[1])/L*d)
def alan(P):return abs(sum(P[i-1][0]*P[i][1]-P[i][0]*P[i-1][1] for i in range(len(P))))/2
def kes(a,b,c_,d):
    x1,y1=a;x2,y2=b;x3,y3=c_;x4,y4=d
    t=((x1-x3)*(y3-y4)-(y1-y3)*(x3-x4))/((x1-x2)*(y3-y4)-(y1-y2)*(x3-x4));return ara(a,b,t)
def derece(v,p,q):
    a=(p[0]-v[0],p[1]-v[1]);b=(q[0]-v[0],q[1]-v[1])
    return math.degrees(math.acos((a[0]*b[0]+a[1]*b[1])/math.hypot(*a)/math.hypot(*b)))
def disbukey(P):
    z=[(P[i][0]-P[i-1][0])*(P[(i+1)%4][1]-P[i][1])-(P[i][1]-P[i-1][1])*(P[(i+1)%4][0]-P[i][0]) for i in range(4)]
    assert all(v>0 for v in z) or all(v<0 for v in z),P
def yansi(p,a,b):
    dx,dy=b[0]-a[0],b[1]-a[1];t=((p[0]-a[0])*dx+(p[1]-a[1])*dy)/(dx*dx+dy*dy)
    return (2*(a[0]+t*dx)-p[0],2*(a[1]+t*dy)-p[1])

# ---------- cizim ----------
def yay(v,p,q,r=14,s='',d=None,z=11.5):
    a=math.atan2(p[1]-v[1],p[0]-v[0]);b=math.atan2(q[1]-v[1],q[0]-v[0])
    sw=1 if (b-a+math.pi)%(2*math.pi)-math.pi>0 else 0
    P=(v[0]+r*math.cos(a),v[1]+r*math.sin(a));Q=(v[0]+r*math.cos(b),v[1]+r*math.sin(b))
    o=(f'<path d="M{v[0]:.1f} {v[1]:.1f} L{P[0]:.1f} {P[1]:.1f} A{r} {r} 0 0 {sw} {Q[0]:.1f} {Q[1]:.1f} Z" fill="#888" fill-opacity=".16"/>'
       f'<path d="M{P[0]:.1f} {P[1]:.1f} A{r} {r} 0 0 {sw} {Q[0]:.1f} {Q[1]:.1f}" fill="none" stroke="#444" stroke-width="1.3"/>')
    if s:
        m=yon(v,ara(yon(v,p,10),yon(v,q,10),.5),d or r+14);o+=tx(m[0],m[1],s,KOY,z)
    return o
def kose(P,ad,d=11,G=None):
    G=G or mer(P);return ''.join(ko(yon(p,G,-d),s) for p,s in zip(P,ad) if s)
def dis(p,q,s,G,d=11,z=11.5):
    "p-q kenarinin G'den uzak tarafina yazi"
    m=ara(p,q,.5);dx,dy=q[0]-p[0],q[1]-p[1];L=math.hypot(dx,dy);nx,ny=-dy/L,dx/L
    if nx*(m[0]-G[0])+ny*(m[1]-G[1])<0:nx,ny=-nx,-ny
    e=d+max(0,len(s)-1)*3*abs(nx);return tx(m[0]+nx*e,m[1]+ny*e,s,KOY,z)
def kdim(p,q,s,pts,yan,gap=18,z=11.5):
    "p-q'nun tamami icin sekil disinda olcu cizgisi; yan=+1/-1: p->q'nun solu/sagi (ekranda)"
    dx,dy=q[0]-p[0],q[1]-p[1];L=math.hypot(dx,dy);nx,ny=dy/L*yan,-dx/L*yan
    off=max((v[0]-p[0])*nx+(v[1]-p[1])*ny for v in pts)+gap
    P=(p[0]+nx*off,p[1]+ny*off);Q=(q[0]+nx*off,q[1]+ny*off)
    o=''.join(ln((a[0]+nx*4,a[1]+ny*4),(b[0]+nx*4,b[1]+ny*4),'#aaa29a',.9,'3 3') for a,b in((p,P),(q,Q)))
    o+=ln(P,Q,GR,1.2)+''.join(ln((m[0]-nx*4,m[1]-ny*4),(m[0]+nx*4,m[1]+ny*4),GR,1.2) for m in(P,Q))
    e=11+max(0,len(s)-1)*3*abs(nx);m=ara(P,Q,.5);return o+tx(m[0]+nx*e,m[1]+ny*e,s,KOY,z)
def tik(p,q,n=1,t=.5):
    m=ara(p,q,t);L=dist(p,q);u=((q[0]-p[0])/L,(q[1]-p[1])/L);o=''
    for i in range(n):
        k=(i-(n-1)/2)*3.6;x,y=m[0]+u[0]*k,m[1]+u[1]*k
        o+=ln((x-u[1]*5,y+u[0]*5),(x+u[1]*5,y-u[0]*5),KOY,1.6)
    return o
def kesik(p,q,c_='#555'):return ln(p,q,c_,1.5,'5 3')
def yz(p,s,z=11.5):return tx(p[0],p[1],s,KOY,z)
def dy(p,a,b):return (p[0]+a,p[1]+b)
def dolu(P,f=NOTR,k=Y,w=2.2):return cok(P,f,k,w)
def kos(P,w=1.7):return ln(P[0],P[2],KOY,w)+ln(P[1],P[3],KOY,w)
def okbas(p,q,c_,w=2.4):
    u=((q[0]-p[0])/dist(p,q),(q[1]-p[1])/dist(p,q))
    return ln(p,(q[0]-u[0]*7,q[1]-u[1]*7),c_,w)+f'<polygon points="{q[0]:.1f} {q[1]:.1f} {q[0]-10*u[0]-5*u[1]:.1f} {q[1]-10*u[1]+5*u[0]:.1f} {q[0]-10*u[0]+5*u[1]:.1f} {q[1]-10*u[1]-5*u[0]:.1f}" fill="{c_}"/>'
def sv(ic):return f'<svg class="sk" data-n="0" xmlns="http://www.w3.org/2000/svg">{ic}</svg>'
def dondur(Q,t):return [(x*cos(t)-y*sin(t),x*sin(t)+y*cos(t)) for x,y in Q]
def yam(a,c_,h,x):return [(0,0),(a,0),(x+c_,h),(x,h)]
def capraz(e1,e2,f1,f2,th):
    "O orijinde; A sol, C sag; B altta, D ustte; m(COD)=th (matematik koordinati)"
    return [(-e1,0),(-f1*cos(th),-f1*sin(th)),(e2,0),(f2*cos(th),f2*sin(th))]

# ---------- sik denetimi ----------
def say(s):
    s=s.replace(',','.').replace('°','').replace('−','-')
    s=re.sub(r'√(\d+)',r'S(\1)',s);s=re.sub(r'(?<=\d)(?=S\()','*',s)
    return eval(s,{'S':S})
SORU=[];SENARYO=[]
def ekle(metin,ic,soru_,sik,harf,cozum,v,senaryo=False):
    n=len(SORU)+1;ds=[say(s) for s in sik]
    assert len(sik)==5 and len({round(d,7) for d in ds})==5,n
    assert ds==sorted(ds),(n,'sik sirasi')
    dg=[h for h,d in zip('ABCDE',ds) if yakin(d,v)]
    assert dg==[harf],(n,dg,harf,v)
    SORU.append((metin,sv(ic),soru_,sik,harf,cozum))
    if senaryo:SENARYO.append(n)

# ===== 1 eskenar dortgen, alan -> cevre =====
u=15;a=8;Q=[(0,0),(a,0),pol((a,0),a,150),pol((0,0),a,150)];assert yakin(alan(Q),32)
P=M(Q,u);A,B,C,Dd=P;assert yakin(derece(A,B,Dd),150)
ic=dolu(P)+yay(A,B,Dd,13,'150°',30)+''.join(tik(P[i-1],P[i]) for i in range(4))+kose(P,'ABCD')
ekle('Alanı 32 birimkare olan ABCD eşkenar dörtgeninde m(A) = 150°’dir.',ic,'Eşkenar dörtgenin çevresi kaç birimdir?',
 ['28','32','36','40','48'],'B','a² · sin 150° = 32 → a = 8, çevre 32',sum(dist(Q[i-1],Q[i]) for i in range(4)))

# ===== 2 dikdortgen, kosegenler 30 derece =====
u=24;w,h=10*cos(15),10*sin(15);Q=[(0,0),(w,0),(w,h),(0,h)];P=M(Q,u);A,B,C,Dd=P;O=ara(A,C,.5)
assert yakin(derece(O,B,C),30)
ic=dolu(P)+kos(P)+yay(O,B,C,22,'30°',42)+kose(P,'ABCD')+kdim(A,C,'10',P,1,20)
ekle('ABCD dikdörtgeninde köşegen uzunluğu 10, köşegenler arasındaki dar açı 30°’dir.',ic,'Dikdörtgenin alanı kaç birimkaredir?',
 ['25','25√3','50','50√3','100'],'A','½ · 10 · 10 · sin 30° = 25',alan(Q))

# ===== 3 kesisen yollar (senaryo) =====
u=6.5;w1,w2,th=6,8,30
d=(cos(th),sin(th));n=(-sin(th),cos(th))
def nokta(y,k):  # yatay yolun y duzeyi ile egik yolun k kenari
    s=(y-k*n[1])/d[1];return (s*d[0]+k*n[0],y)
K4=[nokta(-w1/2,-w2/2),nokta(-w1/2,w2/2),nokta(w1/2,w2/2),nokta(w1/2,-w2/2)]
K4=[K4[1],K4[0],K4[3],K4[2]];assert yakin(alan(K4),96)
def bant(k,s):return (s*d[0]+k*n[0],s*d[1]+k*n[1])
egik=M([bant(-4,-24),bant(-4,24),bant(4,24),bant(4,-24)],u)
ic=cok(egik,'#dfe3e8','none',0)+rc(-24*u,-3*u,48*u,6*u,'#dfe3e8')
for y in(-3,3):
    xs=sorted(nokta(y,k)[0] for k in(-4,4));ic+=ln(M([(-24,y)],u)[0],M([(xs[0],y)],u)[0],'#555',2)+ln(M([(xs[1],y)],u)[0],M([(24,y)],u)[0],'#555',2)
for k in(-4,4):
    s0,s1=sorted(((y-k*n[1])/d[1]) for y in(-3,3))
    ic+=ln(M([bant(k,-24)],u)[0],M([bant(k,s0)],u)[0],'#555',2)+ln(M([bant(k,s1)],u)[0],M([bant(k,24)],u)[0],'#555',2)
P=M(K4,u);ic+=cok(P,'#f6c95a','#8a6a00',2)
ic+=dim(M([(-19,-3)],u)[0],M([(-19,3)],u)[0],'',0)+yz(M([(-21.8,0)],u)[0],'6 m')
a1,a2=M([bant(-4,18),bant(4,18)],u);ic+=dim(a1,a2,'',0)+yz(M([bant(8,18)],u)[0],'8 m')
alt_=[p for p in K4 if yakin(p[1],-3)];v0=min(alt_);v=M([v0],u)[0]
ic+=yay(v,(v[0]+60,v[1]),(v[0]+60*d[0],v[1]-60*d[1]),30)
ic+=yz((v[0]+52,v[1]-13),'30°')
ekle('Genişlikleri 6 m ve 8 m olan iki düz yol, aralarında 30° açı olacak biçimde kesişiyor. Kesişim bölgesi boyanacaktır.',ic,
 'Boyanacak alan kaç m²’dir?',['48','64','48√3','96','96√3'],'D','Kenarlar 16 ve 12 → 16 · 12 · sin 30° = 96',alan(K4),True)

# ===== 4 orta nokta dortgeni, aci -> alan =====
u=18;Q=[(0,0),None,(10,0),None];O=(4.5,0);Q[1]=(O[0]-7*cos(120),-7*sin(120));Q[3]=(O[0]+9*cos(120),9*sin(120))
Q=dondur(Q,-120);disbukey(Q);ort=[ara(Q[i],Q[(i+1)%4],.5) for i in range(4)]
K_,L,Mm,N=ort;assert yakin(dist(K_,L),5) and yakin(dist(L,Mm),8) and yakin(derece(L,K_,Mm),60)
P=M(Q,u);R=M(ort,u);A,B,C,Dd=P;K,L,Mm,N=R
ic=dolu(P)+dolu(R,DOLU,'#8a4a10',2)+''.join(tik(P[i],R[i],i+1)+tik(R[i],P[(i+1)%4],i+1) for i in range(4))+yay(L,K,Mm,14,'60°',29)
ic+=kose(P,'ABCD')+kose(R,'KLMN',11)+dis(K,L,'5',mer(R),-11)+dis(L,Mm,'8',mer(R),-11)
ekle('K, L, M, N; ABCD dörtgeninin kenar orta noktalarıdır. |KL| = 5, |LM| = 8 ve m(KLM) = 60°’dir.',ic,'ABCD dörtgeninin alanı kaç birimkaredir?',
 ['20√3','40','40√3','80','80√3'],'C','Alan(KLMN) = 5 · 8 · sin 60° = 20√3 → iki katı 40√3',alan(Q))

# ===== 5 kosinusten aci =====
u=30;Q=[(0,0),(5,0),pol((5,0),3,60),pol((0,0),3,60)];assert yakin(dist(Q[0],Q[2]),7)
P=M(Q,u);A,B,C,Dd=P
ic=dolu(P)+ln(A,C,KOY,1.7)+yay(B,A,C,15,'?',27)+kose(P,'ABCD')+dis(A,B,'5',mer(P))+dis(B,C,'3',mer(P),12)+kdim(A,C,'7',P,1,18)
ekle('ABCD paralelkenarında |AB| = 5, |BC| = 3 ve |AC| = 7’dir.',ic,'m(ABC) kaç derecedir?',
 ['60°','90°','120°','135°','150°'],'C','49 = 25 + 9 − 30 · cos B → cos B = −½ → 120°',derece(Q[1],Q[0],Q[2]))

# ===== 6 alandan aciya, aciden kosegene =====
u=22;Q=[(0,0),(8,0),pol((8,0),5,60),pol((0,0),5,60)];assert yakin(alan(Q),20*S(3))
P=M(Q,u);A,B,C,Dd=P
ic=dolu(P)+ln(B,Dd,KOY,1.8)+kose(P,'ABCD')+dis(A,B,'8',mer(P))+dis(A,Dd,'5',mer(P),12)+yz(dy(ara(B,Dd,.5),9,-7),'x',13)
ekle('Alanı 20√3 birimkare olan ABCD paralelkenarında |AB| = 8, |AD| = 5 ve A açısı dar açıdır.',ic,'|BD| = x kaç birimdir?',
 ['5','6','√39','7','√129'],'D','8 · 5 · sin A = 20√3 → A = 60°; x² = 64 + 25 − 40 = 49 → x = 7',dist(Q[1],Q[3]))

# ===== 7 ayarlanabilir cubuklar (senaryo) =====
u=19
def cubuk(th):return capraz(3,5,2,3,th)
al30,al90=alan(cubuk(30)),alan(cubuk(90));assert yakin(al30,10) and yakin(al90,20)
ic=''
for th,dx,ad in((30,0,'önce'),(90,205,'sonra')):
    P=[dy(p,dx,0) for p in M(cubuk(th),u)];O=(dx,0)
    ic+=cok(P,DOLU,'#b5524a',1.6)+ln(P[0],P[2],'#7a4a20',4)+ln(P[1],P[3],'#7a4a20',4)+f'<circle cx="{O[0]}" cy="0" r="4" fill="#e9e9e9" stroke="#333" stroke-width="1.3"/>'
    ic+=yay(O,P[2],P[3],17,f'{th}°',46) if th==30 else da(O,P[2],P[3],11)+yz((dx+22,-19),'90°')
    ic+=yz((dx+19,3.6*u),ad)
ekle('8 dm ve 5 dm’lik iki çıta bir vidayla tutturulmuş, uçlarına ip gerilmiştir. Çıtalar arasındaki açı 30°’den 90°’ye getiriliyor.',ic,
 'İpin çevirdiği alan kaç dm² artar?',['5','8','10','15','20'],'C','½ · 8 · 5 · (sin 90° − sin 30°) = 10',al90-al30,True)

# ===== 8 ikizkenar yamukta orta nokta dortgeni =====
u=13;Q=yam(21,9,8,6);assert yakin(dist(Q[0],Q[3]),10) and yakin(dist(Q[1],Q[2]),10)
ort=[ara(Q[i],Q[(i+1)%4],.5) for i in range(4)];cev=sum(dist(ort[i-1],ort[i]) for i in range(4))
P=M(Q,u);R=M(ort,u);A,B,C,Dd=P
ic=dolu(P)+dolu(R,DOLU,'#8a4a10',2)+par(Dd,C,.8)+par(A,B,.78)+kose(P,'ABCD')+kose(R[:3],'KLM',-15,mer(R))+ko(dy(R[3],19,0),'N')+dis(Dd,C,'9',mer(P),22)+dis(A,B,'21',mer(P),22)+dis(A,Dd,'10',mer(P),13)+dis(B,C,'10',mer(P),13)
ekle('[AB] // [DC] olan ABCD ikizkenar yamuğunda K, L, M, N kenar orta noktalarıdır.',ic,'KLMN dörtgeninin çevresi kaç birimdir?',
 ['26','28','30','32','34'],'E','h = 8, köşegen √(15² + 8²) = 17 → çevre 17 + 17 = 34',cev)

# ===== 9 egilen cerceve (senaryo) =====
u=2.2
once=[(0,0),(50,0),(50,40),(0,40)];son=[(0,0),(50,0),pol((50,0),40,30),pol((0,0),40,30)]
assert yakin(alan(son),alan(once)/2);dus=40-son[3][1]
P=M(once,u);R=[dy(p,165,0) for p in M([(0,0),(50,0),pol((50,0),40,30),pol((0,0),40,30)],u)]
ic=yer(-30,R[2][0]+20,4)
for Z in(P,R):ic+=cok(Z,'#f6efe2','#7a4a20',5)+nk(*Z)
ic+=dis(P[3],P[2],'50 cm',mer(P),14)+dis(P[0],P[3],'40 cm',mer(P),16)+yz((P[1][0]/2,18),'önce')+yz((165+50*u/2,18),'sonra')+okbas((122,-45),(155,-45),GR,1.8)
ekle('Köşeleri menteşeli dikdörtgen çerçeve, alt çıtası sabit tutulup yana eğiliyor. İçinde kalan alan yarıya iniyor.',ic,
 'Üst çıta yere doğru kaç cm alçalır?',['15','20','25','30','35'],'B','50 · h = 50 · 40 / 2 → h = 20 → 40 − 20 = 20',dus,True)

# ===== 10 karede iki dogru arasindaki aci =====
u=25;Q=[(0,0),(6,0),(6,6),(0,6)];Eo,Fo=(2,0),(6,3);P=M(Q,u);A,B,C,Dd=P;e_,f_=M([Eo,Fo],u)
th=derece(Q[3],Eo,Fo)
ic=dolu(P)+ln(Dd,e_,KOY,1.8)+ln(Dd,f_,KOY,1.8)+yay(Dd,e_,f_,26,'θ',40,13)+tik(B,f_)+tik(f_,C)+kose(P,'ABCD')+ko(dy(e_,0,13),'E')+ko(dy(f_,12,0),'F')+dis(A,e_,'2',mer(P))+dis(e_,B,'4',mer(P))
ekle('ABCD karesinde |AE| = 2, |EB| = 4 ve F, [BC]’nin orta noktasıdır.',ic,'m(EDF) = θ kaç derecedir?',
 ['30°','37°','45°','53°','60°'],'C','tan(ADE) = ⅓, tan(CDF) = ½ → toplamın tanjantı 1 → θ = 90° − 45° = 45°',th)

# ===== 11 kosegen toplami sabit, en buyuk alan =====
u=24;Q=capraz(4,7,3.6,4.4,150);disbukey(Q);P=M(Q,u);A,B,C,Dd=P;O=(0,0)
enb=max(.5*(i/100)*(16-i/100)*sin(150) for i in range(1,1600))
ic=dolu(P)+kos(P)+yay(O,C,Dd,13,'150°',25)+kose(P,'ABCD')
ekle('ABCD dışbükey dörtgeninde |AC| + |BD| = 16 ve köşegenler arasındaki açılardan biri 150°’dir.',ic,'Dörtgenin alanı en çok kaç birimkare olur?',
 ['16','24','32','48','64'],'A','½ · e · f · ½, e + f = 16 → en çok e = f = 8 → 16',enb)

# ===== 12 kosegen ve aciyla uzun kenar =====
u=23;Q=[(-5,0),pol((0,0),3,-60),(5,0),pol((0,0),3,120)];P=M(Q,u);A,B,C,Dd=P;O=(0,0)
assert yakin(derece(O,P[1],C),60) and dist(Q[0],Q[1])>dist(Q[1],Q[2])
ic=dolu(P)+kos(P)+yay(O,B,C,17,'60°',31)+kose(P,['A','B','','D'])+ko(dy(C,0,-13),'C')+dis(A,B,'x',mer(P),13,13)+kdim(A,C,'10',P,-1,18)+kdim(B,Dd,'6',P,-1,18)
ekle('ABCD paralelkenarında |AC| = 10, |BD| = 6 ve köşegenler arasındaki dar açı 60°’dir.',ic,'Uzun kenar |AB| = x kaç birimdir?',
 ['√19','5','2√10','7','8'],'D','x² = 5² + 3² − 2 · 5 · 3 · cos 120° = 49 → x = 7',dist(Q[0],Q[1]))

# ===== 13 park yolu (senaryo) =====
u=3.4;Bo,Ao,Co=(0,0),(80,0),pol((0,0),50,60);ac=dist(Ao,Co);assert yakin(ac,70)
# D: |CD|=42, m(D)=90
ad_=S(ac**2-42**2)
x_=(ad_**2-42**2+ac**2)/(2*ac);h_=S(ad_**2-x_**2);e=((Co[0]-Ao[0])/ac,(Co[1]-Ao[1])/ac);nv=(e[1],-e[0])
Do=(Ao[0]+e[0]*x_+nv[0]*h_,Ao[1]+e[1]*x_+nv[1]*h_)
assert yakin(dist(Co,Do),42) and yakin(derece(Do,Ao,Co),90);disbukey([Ao,Bo,Co,Do])
P=M([Ao,Bo,Co,Do],u);A,B,C,Dd=P
ic=dolu(P,'#d5ecd0','#2e6e45',2.6)+ln(A,C,'#a86a30',3,'7 4')+yay(B,A,C,17,'60°',33)+da(Dd,A,C,11)+kose(P,'ABCD')
ic+=dis(B,A,'80 m',mer(P))+dis(B,C,'50 m',mer(P))+dis(C,Dd,'42 m',mer(P))+dis(Dd,A,'x',mer(P),13,13)
ekle('Dörtgen biçimli parkın A ve C köşeleri arasında düz bir yol vardır. Kenar uzunlukları ve iki açı şekildeki gibidir.',ic,
 '|AD| = x kaç metredir?',['50','56','60','64','70'],'B','|AC|² = 80² + 50² − 80 · 50 → |AC| = 70; x² = 70² − 42² → x = 56',dist(Ao,Do),True)

# ===== 14 O'dan gecen paralel -> kosegen ortalari =====
u=16;Q=yam(18,9,12,3);O=kes(Q[0],Q[2],Q[1],Q[3]);Eo=kes(Q[0],Q[3],O,(O[0]+1,O[1]));Fo=kes(Q[1],Q[2],O,(O[0]+1,O[1]))
assert yakin(dist(Eo,Fo),12)
Ko,Lo=sorted([ara(Q[0],Q[2],.5),ara(Q[1],Q[3],.5)]);P=M(Q,u);A,B,C,Dd=P;o_,e_,f_,k_,l_=M([O,Eo,Fo,Ko,Lo],u)
ic=dolu(P)+kos(P,1.4)+ln(e_,f_,KOY,1.8)+ln(k_,l_,KOY,2.2)+nk(o_,k_,l_)+par(Dd,C,.7)+par(A,B,.7)+kose(P,'ABCD')
ic+=ko(dy(e_,-11,0),'E')+ko(dy(f_,11,0),'F')+ko(dy(o_,0,-16),'O')+ko(dy(k_,-8,-11),'K')+ko(dy(l_,8,-11),'L')+yz(dy(ara(k_,l_,.5),0,13),'x',13)+dis(A,B,'18',mer(P))+yz(dy(f_,58,0),'|EF| = 12')
ekle('ABCD yamuğunda [EF] // [AB] köşegenlerin kesişim noktası O’dan geçiyor. K ve L köşegen orta noktalarıdır.',ic,'|KL| = x kaç birimdir?',
 ['3','4','9/2','5','6'],'C','12 = 2 · 18c / (18 + c) → c = 9; x = (18 − 9) / 2 = 9/2',dist(Ko,Lo))

# ===== 15 kare kagitta iki katlama (senaryo) =====
u=11;Q=[(0,0),(15,0),(15,15),(0,15)];Eo,Fo=(15,3),(10,15);G=yansi(Q[1],Q[0],Eo)
G2=yansi(Q[3],Q[0],Fo);assert dist(G,G2)<1e-7 and yakin(dist(Eo,G)+dist(G,Fo),dist(Eo,Fo))
P=M(Q,u);A,B,C,Dd=P;e_,f_,g_=M([Eo,Fo,G],u)
ic=cok([A,e_,C,f_],'#f6efe2','#8a6a00',2)+cok([A,e_,g_],'#ffe6a0','#8a6a00',2)+cok([A,g_,f_],'#ffe6a0','#8a6a00',2)+kesik(A,B)+kesik(B,e_)+kesik(A,Dd)+kesik(Dd,f_)
ic+=ko(dy(A,-10,8),'A')+ko(dy(B,11,6),'B')+ko(dy(C,11,-8),'C')+ko(dy(Dd,-11,-8),'D')+ko(dy(e_,13,0),'E')+ko(dy(f_,0,-13),'F')+ko(dy(g_,-15,-2),'G')+dis(B,e_,'3',mer(P))+dis(Dd,f_,'10',mer(P))
ekle('Kare kâğıdın B köşesi [AE], D köşesi [AF] boyunca katlanınca ikisi de G noktasına geliyor. |BE| = 3, |DF| = 10’dur.',ic,
 'Karenin bir kenarı kaç birimdir?',['12','15','16','18','20'],'B','|EF| = 13 → (a − 3)² + (a − 10)² = 13² → a = 15',dist(Q[0],Q[1]),True)

# ===== 16 orta nokta dortgeninin kosegeni =====
u=18;O=(4,0);Q=[(0,0),pol(O,7,-60),(10,0),pol(O,9,120)]
assert yakin(dist(Q[1],Q[3]),16) and yakin(derece(O,Q[0],Q[1]),120);disbukey(Q)
Q=dondur(Q,-120);O=dondur([O],-120)[0]
Ko,Mo=ara(Q[0],Q[1],.5),ara(Q[2],Q[3],.5);P=M(Q,u);A,B,C,Dd=P;o_,k_,m_=M([O,Ko,Mo],u)
ic=dolu(P)+kos(P,1.4)+ln(k_,m_,'#8a4a10',2.6)+nk(k_,m_)+tik(A,k_)+tik(k_,B)+tik(C,m_,2)+tik(m_,Dd,2)+yay(o_,A,B,15,'120°',31)+kose(P,'ABCD')+ko(dy(k_,0,14),'K')+ko(dy(m_,0,-14),'M')
ic+=yz(dy(ara(k_,m_,.75),15,-4),'x',13)+ko(dy(o_,17,-9),'O')+kdim(A,C,'10',P,-1,20)+kdim(B,Dd,'16',P,-1,20)
ekle('ABCD dörtgeninde köşegenler O’da kesişiyor. |AC| = 10, |BD| = 16 ve m(AOB) = 120°’dir. K, [AB]’nin; M, [CD]’nin orta noktasıdır.',ic,'|KM| = x kaç birimdir?',
 ['6','7','8','9','√129'],'B','Orta nokta dörtgeninde kenarlar 5, 8 ve aradaki açı 60° → x² = 25 + 64 − 40 = 49',dist(Ko,Mo))

# ===== 17 kurdele (senaryo) =====
u=19;p_=(10,0);q_=(10+4/math.tan(math.radians(75)),4)
d2=(cos(150),sin(150));r_=(p_[0]+d2[0]*8,p_[1]+d2[1]*8);assert yakin(r_[1],4)
assert dist(yansi((12,0),p_,q_),(p_[0]+2*d2[0],p_[1]+2*d2[1]))<1e-7
u1=(p_[0]+d2[0]*13,p_[1]+d2[1]*13);u2=(q_[0]+d2[0]*11,q_[1]+d2[1]*11)
kol=M([p_,q_,u2,u1],u);alt_=M([(-3,0),p_,q_,(-3,4)],u);P,Qq,R=M([p_,q_,r_],u)
ic=cok(alt_,'#f7b7b0','#8a3b2a',2)+cok(kol,'#f7b7b0','#8a3b2a',2)+cok([P,Qq,R],'#e07a6c','#8a3b2a',2)+kesik(R,alt_[3],'#8a3b2a')
ic+=yay(P,(P[0]-60,P[1]),R,34,'30°',50)+dim(M([(-4,0)],u)[0],M([(-4,4)],u)[0],'',0)+yz(M([(-5.6,2)],u)[0],'4 cm')
ekle('4 cm eninde düz bir kurdele, iki parçası arasında 30° açı kalacak biçimde bir kez katlanıyor.',ic,
 'Üst üste gelen koyu bölgenin alanı kaç cm²’dir?',['8','12','8√3','16','16√3'],'D','Üst üste gelen üçgende taban 4 / sin 30° = 8, yükseklik 4 → 16',alan([p_,q_,r_]),True)

# ===== 18 B kosesi kosegene katlaniyor =====
u=24;Q=[(0,0),(6,0),(6,8),(0,8)];Eo=(6,3);Bk=yansi(Q[1],Q[0],Eo)
assert yakin(Bk[0]*8,Bk[1]*6)
P=M(Q,u);A,B,C,Dd=P;e_,b_=M([Eo,Bk],u)
ic=dolu(P,'#f6efe2','#8a6a00')+cok([A,e_,b_],'#ffe6a0','#8a6a00',2)+ln(A,C,KOY,1.4)+kesik(e_,A)
ic+=ko(dy(A,-10,8),'A')+ko(dy(B,10,8),'B')+ko(dy(C,10,-8),'C')+ko(dy(Dd,-10,-8),'D')+ko(dy(e_,12,0),'E')+ko(dy(b_,-13,-6),'B′')+dis(A,B,'6',mer(P))+dis(B,e_,'x',mer(P),10,13)+kdim(B,C,'8',P,-1,28)
ekle('ABCD dikdörtgen kâğıdı [AE] boyunca katlanınca B köşesi [AC] köşegeni üzerindeki B′ noktasına geliyor.',ic,'|BE| = x kaç birimdir?',
 ['2','9/4','5/2','8/3','3'],'E','|AC| = 10, |B′C| = 4 → x² + 4² = (8 − x)² → x = 3',dist(Q[1],Eo))

# ===== 19 yan yana iki kare =====
u=24;Q=[(0,0),(6,0),(6,6),(0,6)];Eo,Fo,Go=(8,0),(8,2),(6,2);P=M(Q,u);A,B,C,Dd=P;e_,f_,g_=M([Eo,Fo,Go],u)
th=derece(Fo,Q[0],Q[3])
ic=dolu(P)+dolu([B,e_,f_,g_])+ln(f_,A,KOY,1.8)+ln(f_,Dd,KOY,1.8)+yay(f_,A,Dd,22)+yz(dy(f_,-34,-8),'θ',13)
ic+=ko(dy(A,-10,6),'A')+ko(dy(B,0,13),'B')+ko(dy(C,10,-8),'C')+ko(dy(Dd,-10,-8),'D')+ko(dy(e_,10,6),'E')+ko(dy(f_,11,-6),'F')+ko(dy(g_,-11,-12),'G')+dis(A,B,'6',mer(P))+dis(B,e_,'2',(f_[0]-24,f_[1]))
ekle('ABCD ve BEFG kareleri şekildeki gibi yan yanadır. |AB| = 6, |BE| = 2 ve m(AFD) = θ’dır.',ic,'tan θ kaçtır?',
 ['6/7','1','8/7','5/4','4/3'],'A','Açıyı F’den geçen yatayla böl: (¼ + ½) / (1 − ⅛) = 6/7',math.tan(math.radians(th)))

# ===== 20 romorkorler (senaryo) =====
u=.34;Q=[(0,0),(500,0),(500+300*cos(60),300*sin(60)),(300*cos(60),300*sin(60))]
P=M(Q,u);A,B,C,Dd=P;bil=dist(Q[0],Q[2])
ic=f'<path d="M{A[0]-52:.1f} -15 L{A[0]-8:.1f} -15 L{A[0]:.1f} 0 L{A[0]-8:.1f} 15 L{A[0]-52:.1f} 15 Z" fill="#8d939b" stroke="#333" stroke-width="1.4"/>'
ic+=kesik(B,C)+kesik(Dd,C)+okbas(A,B,'#2f5f8a')+okbas(A,Dd,'#2f5f8a')+okbas(A,C,'#b5524a',3)+yay(A,B,Dd,30)+yz(pol(A,44,-43),'60°')
ic+=dis(A,B,'500 N',mer(P),13)+dis(A,Dd,'300 N',mer(P),13)+yz(dy(ara(A,C,.62),-4,-13),'R',13)
ekle('Bir gemiyi iki römorkör, aralarında 60° açı olan halatlarla çekiyor. Bileşke R, kuvvetlerin oluşturduğu paralelkenarın köşegenidir.',ic,
 'R kaç newtondur?',['100√19','500','100√34','700','800'],'D','R² = 500² + 300² + 500 · 300 → R = 700',bil,True)

# ===== 21 set kesiti (senaryo) =====
u=13;Q=yam(21,11,12,5);assert yakin(dist(Q[0],Q[3]),13)
Ko,Lo=sorted([ara(Q[0],Q[2],.5),ara(Q[1],Q[3],.5)]);Mo,No=ara(Q[0],Q[3],.5),ara(Q[1],Q[2],.5)
assert yakin(dist(Ko,Lo),5) and yakin(dist(Mo,No),16)
P=M(Q,u);A,B,C,Dd=P;k_,l_,m_,n_=M([Ko,Lo,Mo,No],u)
ic=yer(-22,21*u+22,0)+dolu(P,'#e7ddcb','#7a4a20',2.6)+kos(P,1.3)+ln(m_,n_,'#2f5f8a',1.6,'6 4')+ln(k_,l_,KOY,2.4)+nk(k_,l_)+kose([A,B],['A','B'],11,mer(P))+ko(dy(C,-3,-12),'C')+ko(dy(Dd,3,-12),'D')
ic+=ko(dy(m_,-11,0),'M')+ko(dy(n_,11,0),'N')+ko(dy(k_,-8,-11),'K')+ko(dy(l_,8,-11),'L')+yz(dy(ara(k_,l_,.5),0,12),'5 m')+kdim(A,Dd,'13 m',P,1,22)+kdim(B,C,'13 m',P,-1,22)+kdim(m_,n_,'16 m',P,-1,22)
ekle('Bir toprak setin kesiti ikizkenar yamuktur. K ve L, köşegenlerin orta noktaları; [MN] orta tabandır.',ic,
 'Kesitin alanı kaç m²’dir?',['156','168','192','208','240'],'C','Yan kenarın yataydaki payı 5 → h = 12 → 16 · 12 = 192',alan(Q),True)

# ===== 22 gergin bez (senaryo) =====
u=19;th=math.degrees(math.asin(15/(.25*12*10)));assert yakin(th,30)
Q=capraz(5,7,4.6,5.4,30);disbukey(Q);P=M(Q,u);A,B,C,Dd=P;O=(0,0);R=[ara(P[i],P[(i+1)%4],.5) for i in range(4)]
ic=cok(P,'none','#7a4a20',4)+cok(R,'#f6c95a','#8a6a00',2)+ln(A,C,'#7a4a20',2)+ln(B,Dd,'#7a4a20',2)+yay(O,C,Dd,24,'θ',43,13)+''.join(tik(P[i],R[i],i+1)+tik(R[i],P[(i+1)%4],i+1) for i in range(4))
ic+=kdim(A,C,'12 m',P,-1,18)+kdim(B,Dd,'10 m',P,1,18)
ekle('Dörtgen çerçevenin kenar orta noktalarına gergin bir bez bağlanmıştır. Köşegen çubuklar 12 m ve 10 m, bezin alanı 15 m²’dir.',ic,
 'Çubuklar arasındaki dar açı θ kaç derecedir?',['30°','45°','60°','75°','90°'],'A','½ · (½ · 12 · 10 · sin θ) = 15 → sin θ = ½ → 30°',th,True)

# ===== 23 davetiye (senaryo) =====
u=30;Q=[(0,0),(8,0),(8,6),(0,6)];O=(4,3)
e1=kes(Q[0],Q[1],O,(O[0]-6,O[1]+8));e2=kes(Q[3],Q[2],O,(O[0]-6,O[1]+8))
assert yakin(dist(e1,Q[0]),dist(e1,Q[2])) and yakin(dist(e2,Q[0]),dist(e2,Q[2]))
P=M(Q,u);A,B,C,Dd=P;a_,b_=M([e1,e2],u)
ic=dolu(P,'#f6efe2','#8a6a00')+ln(a_,b_,'#b5524a',2.4,'8 4')+f'<path d="M{A[0]+10:.1f} {A[1]-10:.1f} Q{A[0]+40:.1f} {C[1]+20:.1f} {C[0]-12:.1f} {C[1]+9:.1f}" fill="none" stroke="{GR}" stroke-width="1.6"/>'+okbas((C[0]-34,C[1]+8),(C[0]-10,C[1]+9),GR,1.6)
ic+=kose(P,'ABCD')+dis(A,B,'8 cm',mer(P),14)+dis(B,C,'6 cm',mer(P),12)+yz(dy(ara(a_,b_,.3),13,0),'x',14)
ekle('Dikdörtgen bir davetiye kartı, A köşesi C köşesinin üstüne gelecek biçimde katlanıyor.',ic,
 'Kat izinin uzunluğu x kaç cm’dir?',['5','6','13/2','7','15/2'],'E','Kat izi [AC]’nin orta dikmesidir: x / 2 = 5 · ¾ → x = 15/2',dist(e1,e2),True)

# ===== 24 iki yukseklik ve 60 derece =====
u=22;a,b=8,6;Q=[(0,0),(a,0),pol((a,0),b,60),pol((0,0),b,60)];P=M(Q,u);A,B,C,Dd=P
Ho=(Q[3][0],0);Go=((Q[1][0]*cos(60))*cos(60),(Q[1][0]*cos(60))*sin(60));h_,g_=M([Ho,Go],u)
assert yakin(dist(Q[3],Ho),3*S(3)) and yakin(dist(Q[1],Go),4*S(3)) and yakin(derece(Ho,Q[3],Q[1]),90) and yakin(derece(Go,Q[1],Q[0]),90)
ic=dolu(P)+kesik(Dd,h_)+kesik(B,g_)+da(h_,B,Dd,9)+da(g_,A,B,9)+yay(A,B,Dd,20,'60°',34)+kose(P,'ABCD')+yz(dy(ara(Dd,h_,.74),-18,0),'3√3')+yz(dy(ara(B,g_,.3),12,-11),'4√3')
ekle('ABCD paralelkenarında m(A) = 60°’dir. [AB]’ye ait yükseklik 3√3, [AD]’ye ait yükseklik 4√3 birimdir.',ic,'Paralelkenarın alanı kaç birimkaredir?',
 ['12√3','24','24√2','36','24√3'],'E','|AB| = 4√3 / sin 60° = 8 → alan = 8 · 3√3 = 24√3',alan(Q))

# ===== 25 KM^2 + LN^2 =====
u=20;Q=capraz(2.6,3.4,3.4,4.6,68);disbukey(Q);assert yakin(dist(Q[0],Q[2]),6) and yakin(dist(Q[1],Q[3]),8)
ort=[ara(Q[i],Q[(i+1)%4],.5) for i in range(4)];v=dist(ort[0],ort[2])**2+dist(ort[1],ort[3])**2
Q=dondur(Q,-68);ort=dondur(ort,-68)
P=M(Q,u);R=M(ort,u);A,B,C,Dd=P
ic=dolu(P)+ln(R[0],R[2],'#8a4a10',2.2)+ln(R[1],R[3],'#8a4a10',2.2)+nk(*R)+''.join(tik(P[i],R[i],i+1)+tik(R[i],P[(i+1)%4],i+1) for i in range(4))+kose(P,'ABCD')+kose(R,'KLMN',12,mer(R))
ic+=kesik(A,C)+kesik(B,Dd)+kdim(A,C,'6',P,1,30)+kdim(B,Dd,'8',P,-1,30)
ekle('ABCD dörtgeninde |AC| = 6, |BD| = 8 ve K, L, M, N kenar orta noktalarıdır.',ic,'|KM|² + |LN|² kaçtır?',
 ['25','28','36','50','100'],'D','KLMN paralelkenar, kenarları 3 ve 4 → 2 · (3² + 4²) = 50',v)

# ===== 26 orta nokta dikdortgeni, alan ve kosegen toplami =====
u=22;Q=capraz(2,4,3,5,90);disbukey(Q);assert yakin(alan(Q),24) and yakin(dist(Q[0],Q[2])+dist(Q[1],Q[3]),14)
ort=[ara(Q[i],Q[(i+1)%4],.5) for i in range(4)];v=dist(ort[0],ort[2])
assert yakin(derece(ort[1],ort[0],ort[2]),90)
Q=dondur(Q,-35);ort=dondur(ort,-35);P=M(Q,u);R=M(ort,u);A,B,C,Dd=P
ic=dolu(P)+dolu(R,DOLU,'#8a4a10',2)+ln(R[0],R[2],KOY,1.8)+''.join(tik(P[i],R[i],i+1)+tik(R[i],P[(i+1)%4],i+1) for i in range(4))+kose(P,'ABCD')+kose(R,'KLMN',11,mer(R))+yz(dy(ara(R[0],R[2],.72),0,-10),'x',13)
ekle('Alanı 24 birimkare olan ABCD dörtgeninde |AC| + |BD| = 14’tür. Kenar orta noktalarının oluşturduğu KLMN dikdörtgendir.',ic,'|KM| = x kaç birimdir?',
 ['5','6','13/2','7','8'],'A','e ⟂ f → e · f = 48, e + f = 14 → x² = (e² + f²) / 4 = 25 → x = 5',v)

# ===== 27 dikdortgende tan =====
u=25;Q=[(0,0),(8,0),(8,6),(0,6)];P=M(Q,u);A,B,C,Dd=P;O=ara(A,C,.5);th=derece(O,B,C)
ic=dolu(P)+kos(P)+yay(O,B,C,19,'θ',33,13)+kose(P,'ABCD')+dis(A,B,'8',mer(P))+dis(B,C,'6',mer(P))
ekle('ABCD dikdörtgeninde köşegenler arasındaki dar açı θ’dır.',ic,'tan θ kaçtır?',
 ['3/4','4/3','12/7','12/5','24/7'],'E','tan (θ/2) = 3/4 → tan θ = (3/2) / (1 − 9/16) = 24/7',math.tan(math.radians(th)))

# ===== 28 iki ucgene ayirma =====
u=25;Bo=(0,0);Ao=(-4,0);Co=pol(Bo,4,60);assert yakin(derece(Bo,Ao,Co),120)
t=math.atan2(Co[1]-Ao[1],Co[0]-Ao[0]);Do=(Ao[0]+6*math.cos(t+math.pi/2),Ao[1]+6*math.sin(t+math.pi/2))
Q=[Ao,Bo,Co,Do];disbukey(Q);P=M(Q,u);A,B,C,Dd=P;assert yakin(derece(A,C,Dd),90)
ic=dolu(P)+ln(A,C,KOY,1.7)+da(A,C,Dd,11)+yay(B,A,C,13,'120°',28)+kose(P,'ABCD')+dis(A,B,'4',mer(P))+dis(B,C,'4',mer(P),12)+dis(A,Dd,'6',mer(P),12)
ekle('ABCD dörtgeninde |AB| = |BC| = 4, |AD| = 6, m(ABC) = 120° ve [AC] ⊥ [AD]’dir.',ic,'Dörtgenin alanı kaç birimkaredir?',
 ['14√3','16√3','18√3','20√3','24√3'],'B','|AC| = 4√3 → ½ · 16 · sin 120° + ½ · 4√3 · 6 = 16√3',alan(Q))

# ===== 29 tam sayi kenarli paralelkenar =====
u=23;Q=[(0,0),(7,0),pol((7,0),3,30),pol((0,0),3,30)];P=M(Q,u);A,B,C,Dd=P
degerler={round(a*(10-a)*sin(30),6) for a in range(1,10)}
ic=dolu(P)+yay(A,B,Dd,30,'30°',48)+kose(P,'ABCD')
ekle('Çevresi 20 birim, kenar uzunlukları tam sayı olan ABCD paralelkenarında m(A) = 30°’dir.',ic,'Alan kaç farklı değer alabilir?',
 ['1','2','3','4','5'],'E','a + b = 10, alan ab / 2: ab = 9, 16, 21, 24, 25 → 5 değer',len(degerler))

# ===== 30 AB^2 - BC^2 =====
u=33;e_,f_=8,3*S(2);Q=[(-e_/2,0),pol((0,0),f_/2,-45),(e_/2,0),pol((0,0),f_/2,135)];assert yakin(alan(Q),12)
P=M(Q,u);A,B,C,Dd=P;O=(0,0);assert yakin(derece(O,P[1],C),45)
v=dist(Q[0],Q[1])**2-dist(Q[1],Q[2])**2
ic=dolu(P)+kos(P)+yay(O,B,C,20,'45°',36)+kose(P,'ABCD')+ko((-3,13),'O')
ekle('Alanı 12 birimkare olan ABCD paralelkenarında köşegenler O’da kesişiyor ve m(BOC) = 45°’dir.',ic,'|AB|² − |BC|² kaçtır?',
 ['24','24√2','36','48','48√2'],'A','a² − b² = e · f · cos 45°; ½ · e · f · sin 45° = 12 → 24',v)

# ---------- sayfa ----------
assert len(SORU)==30 and len(SENARYO)==10,SENARYO
def olc(sorular):
    svgs=[z[1] for z in sorular]
    with tempfile.TemporaryDirectory() as t:
        json.dump(svgs,open(t+'/i.json','w'))
        env=dict(os.environ,NODE_PATH=os.environ.get('NODE_PATH','/opt/node-tools/node_modules'))
        r=subprocess.run(['node',os.path.join(D,'olc.js'),t+'/i.json'],env=env,capture_output=True,text=True,check=True)
    return json.loads(r.stdout)
BOYLAR={4:170,14:180,16:230,25:200}
for i,m in enumerate(olc(SORU)):
    x,y,w,h=m['kutu'];x,y,w,h=x-3,y-3,w+6,h+6
    k_=min(1,326/w,BOYLAR.get(i+1,160)/h)
    z=list(SORU[i]);z[1]=z[1].replace('class="sk" data-n="0"',f'viewBox="{x:.1f} {y:.1f} {w:.1f} {h:.1f}" width="{w*k_:.1f}" height="{h*k_:.1f}"');SORU[i]=tuple(z)
    if m['sorun']:print('soru',i+1,m['sorun'])
    if '-v' in sys.argv:print('soru',i+1,'w=%.0f h=%.0f k=%.2f'%(w,h,k_))
print(Counter(z[4] for z in SORU),''.join(z[4] for z in SORU))
KIRLAR=()
H=test_sayfa('Dörtgenler','ayt-dortgenler-yeni-nesil-test',
 'Köşegenle alan&nbsp;• Orta nokta dörtgeni&nbsp;• Paralelkenar&nbsp;• Yamuk&nbsp;• Kare&nbsp;• Katlama',SORU,kir=KIRLAR)
H=H.replace('TYT Geometri','AYT Geometri')
p=H.split('<div class="siklar">')
for i in range(1,len(p)):
    u=max(len(o) for o in SORU[i-1][3])
    k_=5 if u<=6 else 3
    p[i]=f'<div class="siklar" style="grid-template-columns:repeat({k_},1fr)">'+p[i]
H=p[0]+''.join(p[1:])
H=H.replace('</style></head>','.sik{white-space:nowrap}.siklar{column-gap:6px!important}</style></head>')
open(os.path.join(D,'test.html'),'w',encoding='utf-8').write(H)
