"""Dörtgenler yeni nesil test üreticisi. Kullanım: python3 uret.py [-v]  ->  test.html
Her cevap şekildeki koordinatlardan ya da kaba kuvvetle doğrulanır; çerçeve ve yazı çakışmaları olc.js ile ölçülür."""
import os,sys,math,re,json,subprocess,tempfile
from collections import Counter
D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(D,'..','geo-akis'))
from sekil import *

# ---------- geometri ----------
def derece(v,p,q):
    a=math.dist(v,p);b=math.dist(v,q);c_=math.dist(p,q);return math.degrees(math.acos(max(-1,min(1,(a*a+b*b-c_*c_)/(2*a*b)))))
def icaci(P,i):return derece(P[i],P[i-1],P[(i+1)%len(P)])
def poly(acilar,L):
    "ic acilar + ilk n-2 kenar; son iki kenar cozulur"
    n=len(acilar);assert sum(acilar)==180*(n-2)
    d=[180.0]
    for i in range(1,n):d.append(d[-1]+180-acilar[i])
    u=[(math.cos(math.radians(t)),math.sin(math.radians(t))) for t in d]
    sx=sum(l*v[0] for l,v in zip(L,u));sy=sum(l*v[1] for l,v in zip(L,u))
    (a,b),(c_,e)=u[-2],u[-1];det=a*e-c_*b;s=(-sx*e+c_*sy)/det;t=(-a*sy+b*sx)/det
    assert s>10 and t>10,(s,t)
    P=[(0,0)]
    for l,v in zip(list(L)+[s,t],u):P.append((P[-1][0]+l*v[0],P[-1][1]+l*v[1]))
    assert math.dist(P[-1],P[0])<1e-6;P=P[:-1]
    for i in range(n):assert abs(icaci(P,i)-acilar[i])<1e-6
    return P
def mer(P):return (sum(p[0] for p in P)/len(P),sum(p[1] for p in P)/len(P))
def yon(v,p,d):
    L=math.dist(v,p);return (v[0]+(p[0]-v[0])/L*d,v[1]+(p[1]-v[1])/L*d)
def kutup(c_,t,r):return (c_[0]+r*math.cos(math.radians(t)),c_[1]+r*math.sin(math.radians(t)))
def alan(P):return abs(sum(P[i-1][0]*P[i][1]-P[i][0]*P[i-1][1] for i in range(len(P))))/2
def kesisim(a,b,c_,d):
    x1,y1=a;x2,y2=b;x3,y3=c_;x4,y4=d;den=(x1-x2)*(y3-y4)-(y1-y2)*(x3-x4)
    t=((x1-x3)*(y3-y4)-(y1-y3)*(x3-x4))/den;return (x1+t*(x2-x1),y1+t*(y2-y1))
def yakin(a,b):return abs(a-b)<1e-6
# ---------- cizim ----------
def yay(v,p,q,r=14,s='',d=None,z=11):
    "notr aci yayi ve yazisi"
    a=math.atan2(p[1]-v[1],p[0]-v[0]);b=math.atan2(q[1]-v[1],q[0]-v[0])
    sw=1 if (b-a+math.pi)%(2*math.pi)-math.pi>0 else 0
    P=(v[0]+r*math.cos(a),v[1]+r*math.sin(a));Q=(v[0]+r*math.cos(b),v[1]+r*math.sin(b))
    o=(f'<path d="M{v[0]:.1f} {v[1]:.1f} L{P[0]:.1f} {P[1]:.1f} A{r} {r} 0 0 {sw} {Q[0]:.1f} {Q[1]:.1f} Z" fill="#888" fill-opacity=".16"/>'
       f'<path d="M{P[0]:.1f} {P[1]:.1f} A{r} {r} 0 0 {sw} {Q[0]:.1f} {Q[1]:.1f}" fill="none" stroke="#444" stroke-width="1.3"/>')
    if s:
        x=math.cos(a)+math.cos(b);y=math.sin(a)+math.sin(b);L=math.hypot(x,y)
        o+=tx(v[0]+x/L*(d or r+15),v[1]+y/L*(d or r+15),s,KOY,z)
    return o
def yarim(v,kenar,orta,r,c_,g=8):
    "aciortayin bir yanindaki yay; aciortaydan g derece bosluk birakir"
    a=math.atan2(kenar[1]-v[1],kenar[0]-v[0]);b=math.atan2(orta[1]-v[1],orta[0]-v[0])
    s=1 if (a-b+math.pi)%(2*math.pi)-math.pi>0 else -1;t=b+s*math.radians(g)
    return arc(v,kenar,(v[0]+40*math.cos(t),v[1]+40*math.sin(t)),r,c_)
def da_(p,r,f,k='none',w=1.2):return f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="{r}" fill="{f}" stroke="{k}" stroke-width="{w}"/>'
def yol(d,f='none',k=KOY,w=2):return f'<path d="{d}" fill="{f}" stroke="{k}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"/>'
def vida(p):return da_(p,3.4,'#e9e9e9','#333',1.3)
def kose(P,ad,d=11,G=None):
    G=G or mer(P);o=''
    for p,s in zip(P,ad):
        if s:o+=ko(yon(p,G,-d),s)
    return o
def sv(ic):return f'<svg class="sk" data-n="0" xmlns="http://www.w3.org/2000/svg">{ic}</svg>'
AHSAP,AH2,MAVI,YESIL,SARI,KREM,METAL='#e2b67e','#7a4a20','#cfe6f7','#d5ecd0','#ffe6a0','#f6efe2','#c9d0d8'

SORU=[]
def ekle(metin,ic,soru_,sik,dogru,cozum,test):
    n=len(SORU)+1
    assert len(sik)==5 and len(set(sik))==5
    d=[h for h,o in zip('ABCDE',sik) if test(o)]
    assert d==[dogru],(n,d,dogru)
    SORU.append((metin,sv(ic),soru_,[str(x) for x in sik],dogru,cozum))
def es(v):return lambda o:yakin(float(str(o).replace(',','.')),v)
def st(s):return lambda o:o==s
def der(v):return st('%d°'%round(v))
def kok(v,k):a=round(v/math.sqrt(k));assert yakin(a*math.sqrt(k),v);return st(('' if a==1 else str(a))+'√%d'%k)

# ---------- yardimcilar ----------
S=math.sqrt;dist=math.dist
def M(pts,u):"matematik koordinati (y yukari) -> svg";return [(x*u,-y*u) for x,y in pts]
def boy(p,q,v,u):assert abs(dist(p,q)-v*u)<1e-6,(dist(p,q)/u,v)
def dis(p,q,s,G,d=11,c_=KOY,z=11.5):
    "p-q kenarinin G'den uzak tarafina yazi"
    m=ara(p,q,.5);dx,dy=q[0]-p[0],q[1]-p[1];L=math.hypot(dx,dy);nx,ny=-dy/L,dx/L
    if nx*(m[0]-G[0])+ny*(m[1]-G[1])<0:nx,ny=-nx,-ny
    e=d+max(0,len(s)-1)*2.8*abs(nx);return tx(m[0]+nx*e,m[1]+ny*e,s,c_,z)
def tik(p,q,n=1,t=.5):
    m=ara(p,q,t);L=dist(p,q);u=((q[0]-p[0])/L,(q[1]-p[1])/L);o=''
    for i in range(n):
        k=(i-(n-1)/2)*3.6;x,y=m[0]+u[0]*k,m[1]+u[1]*k
        o+=ln((x-u[1]*5,y+u[0]*5),(x+u[1]*5,y-u[0]*5),KOY,1.6)
    return o
def kes_(p,q):return ln(p,q,'#555',1.5,'5 3')
def yz(p,s,z=11.5,f='Sans'):return tx(p[0],p[1],s,KOY,z,f)
def harf(p,s):return ko(p,s)
def pisagor(a,b):return S(a*a+b*b)
def dy(p,dx,dy_):return (p[0]+dx,p[1]+dy_)
NOTR='#eef1f4'

# ===== 1 aci toplami, dis aci =====
P=[(-p[0],p[1]) for p in poly([60,80,120,100],[175,110])]
x=icaci(P,0);assert yakin(icaci(P,1),x+20) and yakin(icaci(P,2),2*x) and yakin(180-icaci(P,3),80)
ad=['x','x + 20°','2x']
U=yon(P[3],P[2],-48)
ic=cok(P,NOTR)+ln(P[3],U,GR,1.4,'4 3')+''.join(yay(P[i],P[i-1],P[(i+1)%4],14,ad[i],[30,42,29][i]) for i in range(3))+yay(P[3],U,P[0],17,'80°',32)+kose(P[:3],'ABC',11,mer(P))+harf(dy(P[3],3,-12),'D')
ekle('ABCD dörtgeninde [CD] uzatılmış, D köşesindeki dış açı 80° ölçülmüştür.',ic,'x kaç derecedir?',
 ['45°','50°','55°','60°','70°'],'D','m(D) = 100° → x + (x + 20°) + 2x + 100° = 360° → x = 60°',der(x))

# ===== 2 masa lambasi (senaryo) =====
A,B,C,Dd=M([(0,0),(140,0),(140+62,62*S(3)),(62,62*S(3))],1)
x=derece(A,B,Dd)-10;assert yakin(derece(B,A,C),2*x+20) and yakin(dist(A,Dd),dist(B,C))
kafa=(C[0]+34,C[1]-14)
ic=rc(-14,6,170,9,'#6f665e','',3)+ln(A,(A[0],6),'#555',3)+ln(B,(B[0],6),'#555',3)+ln(C,kafa,'#555',3)+cok([dy(kafa,-2,-12),dy(kafa,28,10),dy(kafa,4,26),dy(kafa,-8,4)],'#c9d0d8','#444',1.6)
ic+=cok([A,B,C,Dd],'none','#3b5f86',4)+''.join(vida(p) for p in(A,B,C,Dd))
ic+=yay(A,B,Dd,15,'x + 10°',50)+yay(B,A,C,13,'2x + 20°',37)+yay(C,B,Dd,15,'?',27,13)+harf(dy(A,-12,-4),'A')+harf(dy(B,12,-4),'B')+harf(dy(C,2,-13),'C')+harf(dy(Dd,-9,-10),'D')
ekle('Bir masa lambasının kolu, mafsallarla birleştirilmiş ABCD paralelkenarıdır.',ic,'C köşesindeki açı kaç derecedir?',
 ['50°','60°','70°','100°','120°'],'B','(x + 10°) + (2x + 20°) = 180° → x = 50° → C = A = 60°',der(x+10))

# ===== 3 ikizkenar yamukta cevre =====
u=13;hh=S(49-25);P=M([(0,0),(17,0),(12,hh),(5,hh)],u);A,B,C,Dd=P;K,L=ara(A,Dd,.5),ara(B,C,.5)
boy(A,Dd,7,u);boy(B,C,7,u);assert yakin(dist(K,L)/u,12)
cev=sum(dist(P[i],P[i-1]) for i in range(4))/u;assert yakin(cev,38);x=dist(A,Dd)/u
ic=cok(P,NOTR)+ln(K,L,KOY,2)+tik(A,K)+tik(K,Dd)+tik(B,L)+tik(L,C)+par(Dd,C,.7)+par(A,B,.7)+kose(P,'ABCD')
ic+=yz(dy(ara(K,L,.5),0,-10),'12')+harf(dy(K,-11,-3),'K')+harf(dy(L,11,-3),'L')+dm(A,Dd,'x',26,12)
ekle('ABCD ikizkenar yamuğunun [KL] orta tabanı 12, çevresi 38 birimdir.',ic,'Yan kenar |AD| = x kaç birimdir?',
 ['5','6','7','8','9'],'C','|AB| + |DC| = 24 → 2x = 38 − 24 → x = 7',es(x))

# ===== 4 merdiven raf (senaryo) =====
ws=[54-6*i for i in range(5)];assert ws[-1]==30
H=[-30*i for i in range(5)];k=1.8
sol=[(-w*k/2,h) for w,h in zip(ws,H)];sag=[(w*k/2,h) for w,h in zip(ws,H)]
ust=lambda P:ara(P[0],P[-1],1.14);alt_=lambda P:ara(P[0],P[-1],-.12)
ic=ln(alt_(sol),ust(sol),AH2,5)+ln(alt_(sag),ust(sag),AH2,5)+''.join(ln(p,q,'#b9774a',5) for p,q in zip(sol,sag))
ic+=yz((0,H[4]-12),'30 cm')+yz((0,H[0]+14),'54 cm')+rc(-14,H[2]-14,9,12,'#57a873','#2e6e45')+rc(-3,H[2]-18,7,16,'#5b95c9','#2f5f8a')
ekle('Merdiven rafın 5 basamağı birbirine paralel ve eşit aralıklıdır. En üsttekinin boyu 30 cm, en alttakinin boyu 54 cm’dir.',ic,
 '5 basamağın boyları toplamı kaç cm’dir?',['168','210','240','252','420'],'B','Ortadaki basamak orta tabandır: 42 → 5 · 42 = 210',es(sum(ws)))

# ===== 5 dikdortgen kosegen acisi =====
h=92;w=h*math.tan(math.radians(62));P=[(0,0),(w,0),(w,-h),(0,-h)];A,B,C,Dd=P;O=ara(A,C,.5)
assert yakin(derece(O,A,B),124)
x=derece(C,A,B)
ic=cok(P,NOTR)+ln(A,C,KOY,1.7)+ln(B,Dd,KOY,1.7)+yay(O,A,B,11,'124°',24)+yay(C,A,B,19,'x',31,13)+kose(P,'ABCD')+harf(dy(O,0,-13),'O')
ekle('ABCD dikdörtgeninde köşegenler O noktasında kesişiyor ve m(AOB) = 124°’dir.',ic,'m(ACB) = x kaç derecedir?',
 ['28°','56°','58°','62°','68°'],'D','|OB| = |OC| ve m(BOC) = 56° → x = 62°',der(x))

# ===== 6 otopark (senaryo) =====
o_=S(36-25);k=18
def cep(i):return M([(3*i,0),(3*i+3,0),(3*i+3+o_,5),(3*i+o_,5)],k)
boy(cep(0)[1],cep(0)[2],6,k)
ic=''.join(cok(cep(i),'#dfe3e8','#444',2.2) for i in range(4))+ln((-12,0),((12+o_)*k+10,0),'#8a8178',4)
g=mer(cep(2));ic+=f'<g transform="rotate(-56.4 {g[0]:.1f} {g[1]:.1f})">'+rc(g[0]-28,g[1]-12,56,24,'#5b95c9','#2f5f8a',8)+rc(g[0]-10,g[1]-9,22,18,'#cfe6f7','',4)+'</g>'
ic+=yz((1.5*k,14),'3 m')+yz((cep(0)[0][0]+o_*k/2-15,-2.5*k-6),'6 m')
xx=(12+o_)*k+14;ic+=dim((xx,0),(xx,-5*k),'',0)+yz((xx+18,-2.5*k),'5 m')+kes_(cep(3)[2],(xx,-5*k))
ekle('Kaldırım kenarına, paralelkenar biçiminde 4 özdeş park cebi çizilmiştir. Ceplerin içi boyanacaktır.',ic,
 'Toplam kaç m² alan boyanır?',['48','54','60','66','72'],'C','Yükseklik 5 m: 4 · 3 · 5 = 60',es(4*alan(cep(0))/k**2))

# ===== 7 eskenar dortgen aci =====
s=130;a=44
A=(0,0);B=kutup(A,-a/2+0,s) if False else None
C=(0,0);B=kutup(C,180-a/2,s);Dd=kutup(C,180+a/2,s);A=(B[0]+Dd[0],0)
P=[B,C,Dd,A];B,C,Dd,A=P
for i in range(4):assert yakin(dist(P[i],P[i-1]),s)
x=derece(Dd,A,B);assert yakin(derece(C,B,Dd),44)
ic=cok(P,NOTR)+ln(B,Dd,KOY,1.8)+yay(C,B,Dd,22,'44°',39)+yay(Dd,A,B,17,'x',29,13)+kose(P,'BCDA')+tik(A,B)+tik(B,C)+tik(C,Dd)+tik(Dd,A)
ekle('ABCD eşkenar dörtgeninde [BD] köşegeni çizilmiştir.',ic,'m(ADB) = x kaç derecedir?',
 ['56°','68°','72°','90°','112°'],'B','m(A) = m(C) = 44° ve |AB| = |AD| → x = (180° − 44°) / 2 = 68°',der(x))

# ===== 8 ucurtma (senaryo) =====
k=1.7;W,H_=50,80
R=M([(0,0),(W,0),(W,H_),(0,H_)],k);D4=M([(25,80),(0,54),(25,0),(50,54)],k)
assert yakin(alan(R)-alan(D4),2000*k*k)
ic=cok(R,KREM,'#9a8f82',1.6)+cok(D4,'#f6c95a','#8a6a00',2.2)+ln(D4[0],D4[2],AH2,2)+ln(D4[1],D4[3],AH2,2)+yol(f'M{D4[2][0]} 0 q 18 16 40 4 t 34 6',k='#b5524a',w=1.6)
ic+=yz((25*k,-80*k-11),'50 cm')+yz((-28,-40*k),'80 cm')
ekle('Dikdörtgen kâğıttan, köşeleri kâğıdın kenarlarında ve çıtaları kenarlara paralel olan deltoid biçiminde bir uçurtma kesiliyor.',ic,
 'Artan kâğıdın alanı kaç cm²’dir?',['2000','2200','2400','2600','3000'],'A','Deltoid: 50 · 80 / 2 = 2000 → artan 4000 − 2000 = 2000',es((alan(R)-alan(D4))/k**2))

# ===== 9 dik yamuk =====
u=11;P=M([(0,0),(15,0),(9,8),(0,8)],u);A,B,C,Dd=P;boy(B,C,10,u)
ic=cok(P,NOTR)+da(A,B,Dd,9)+da(Dd,A,C,9)+par(Dd,C,.7)+par(A,B,.55)+kose(P,'ABCD')
ic+=dis(Dd,C,'9',mer(P))+dis(A,B,'15',mer(P))+dis(B,C,'10',mer(P),12)
ekle('ABCD dik yamuğunda [AB] // [DC] ve m(A) = m(D) = 90°’dir.',ic,'Yamuğun alanı kaç birimkaredir?',
 ['84','96','108','120','192'],'B','Dikme indir: 6² + h² = 10² → h = 8; (9 + 15) · 8 / 2 = 96',es(alan(P)/u**2))

# ===== 10 iki aciortay =====
u=19;P=M([(0,0),(10,0),(11.4,4.8),(1.4,4.8)],u);A,B,C,Dd=P;E=M([(6.4,4.8)],u)[0]
boy(A,E,8,u);boy(B,E,6,u);assert yakin(derece(A,Dd,E),derece(A,E,B)) and yakin(derece(B,C,E),derece(B,E,A))
ic=cok(P,NOTR)+ln(A,E,KOY,1.8)+ln(B,E,KOY,1.8)+yarim(A,B,E,23,CB)+yarim(A,Dd,E,23,CB)+yarim(B,C,E,19,CC)+yarim(B,A,E,19,CC)+cok(P)
ic+=kose(P,'ABCD')+harf(dy(E,0,-12),'E')+yz(dy(ara(A,E,.55),-4,-10),'8')+yz(dy(ara(B,E,.5),11,-3),'6')
ekle('ABCD paralelkenarında A ve B açılarının açıortayları, [DC] üzerindeki E noktasında kesişiyor.',ic,
 'Paralelkenarın çevresi kaç birimdir?',['30','32','34','36','40'],'A','m(AEB) = 90° → |AB| = 10; |AD| = |DE| = |EC| = |BC| = 5 → 30',es(2*(dist(A,B)+dist(A,Dd))/u))

# ===== 11 kare + eskenar ucgen =====
a=190;P=[(0,0),(a,0),(a,-a),(0,-a)];A,B,C,Dd=P;E=(a/2,-a*S(3)/2)
x=derece(E,Dd,C);assert yakin(x,150)
ic=cok(P,NOTR)+ln(A,E,KOY,1.8)+ln(B,E,KOY,1.8)+ln(Dd,E,KOY,1.8)+ln(C,E,KOY,1.8)+tik(A,E)+tik(B,E)+tik(A,B)+yay(E,Dd,C,9)+yz(dy(E,0,-17),'x',14)+kose(P,'ABCD')+harf(dy(E,0,17),'E')
ekle('ABCD karesinin içinde ABE eşkenar üçgeni çizilmiştir.',ic,'m(DEC) = x kaç derecedir?',
 ['120°','130°','135°','140°','150°'],'E','|AD| = |AE| → m(AED) = 75° → x = 360° − (60° + 75° + 75°) = 150°',der(x))

# ===== 12 iki dik acili dortgen =====
u=7.6
def cem(AB_,AC_,ust_):
    x=AB_*AB_/AC_;y=S(AB_*AB_-x*x);return (x,y if ust_ else -y)
P=M([(0,0),cem(7,25,False),(25,0),cem(20,25,True)],u);A,B,C,Dd=P
boy(A,B,7,u);boy(B,C,24,u);boy(C,Dd,15,u);boy(A,Dd,20,u)
ic=cok(P,NOTR)+da(B,A,C,9)+da(Dd,A,C,9)+kose(P,'ABCD')+dis(A,B,'7',mer(P))+dis(B,C,'24',mer(P))+dis(C,Dd,'15',mer(P))+dis(Dd,A,'x',mer(P),z=13)
ekle('ABCD dörtgeninde m(B) = m(D) = 90°’dir.',ic,'|AD| = x kaç birimdir?',
 ['16','18','20','22','24'],'C','[AC] çiz: |AC|² = 7² + 24² = 625 → x² = 625 − 15² → x = 20',es(dist(A,Dd)/u))

# ===== 13 kosegenlerin ayirdigi alanlar =====
u=15;t=math.radians(55);c_,s_=math.cos(t),math.sin(t)
P=M([(-9,0),(-5*c_,-5*s_),(6,0),(6.25*c_,6.25*s_)],u);A,B,C,Dd=P;O=(0,0)
for tr,v in(((A,O,B),12),((B,O,C),8),((C,O,Dd),10)):assert yakin(12*alan(tr)/alan([A,O,B]),v)
x=12*alan([Dd,O,A])/alan([A,O,B])
ic=cok(P,NOTR)+cok([Dd,O,A],'#c9d0d8','none',0)+cok(P)+ln(A,C,KOY,1.7)+ln(B,Dd,KOY,1.7)+kose(P,'ABCD')+harf(dy(O,3,12),'O')
for tr,l in(((A,O,B),'12'),((B,O,C),'8'),((C,O,Dd),'10'),((Dd,O,A),'?')):ic+=yz((20,19) if l=='8' else mer(tr),l,13)
ekle('ABCD dörtgeninin köşegenleri O noktasında kesişiyor. Üç üçgenin alanı şekle yazılmıştır.',ic,'Boyalı AOD üçgeninin alanı kaçtır?',
 ['12','15','16','18','20'],'B','12 · 10 = 8 · S → S = 15',es(x))

# ===== 14 televizyon (senaryo) =====
w,h_=80*2.3,60*2.3;P=[(0,0),(w,0),(w,-h_),(0,-h_)];A,B,C,Dd=P
assert yakin(dist(A,C)/2.3,100) and yakin(w/h_,4/3);al=alan(P)/2.3**2
ic=rc(-7,-h_-7,w+14,h_+14,'#333','',5)+cok(P,'#cfe6f7','#2f5f8a',1.5)+kes_(A,C)+yz((w/2-22,-h_/2-12),'100 cm')+rc(w/2-8,7,16,14,'#555')+rc(w/2-40,21,80,6,'#555','',3)
ekle('Bir televizyon ekranı dikdörtgendir. Köşegeni 100 cm, genişliğinin yüksekliğine oranı 4 : 3’tür.',ic,
 'Ekranın alanı kaç cm²’dir?',['4800','5000','6400','7500','10000'],'A','Kenarlar 4k, 3k → köşegen 5k = 100 → 80 · 60 = 4800',es(al))

# ===== 15 utu masasi (senaryo) =====
k=2.5
C1,D1,A1,B1=M([(-20,50),(20,50),(-30,0),(30,0)],k);X=kesisim(A1,D1,B1,C1)
yuk=-X[1]/k;assert yakin(yuk,30)
ic=yer(-100,125)+ln(A1,D1,'#555',4)+ln(B1,C1,'#555',4)+vida(X)+yol(f'M{C1[0]-24} {C1[1]-12} H{D1[0]+6} q34 2 40 6 q-6 6 -40 6 H{C1[0]-24} Z','#b9cfe6','#2f5f8a',1.8)
ic+=yz((0,C1[1]-24),'40 cm')+yz((0,13),'60 cm')+dim((-92,0),(-92,-50*k),'',0)+yz((-118,-25*k),'50 cm')+kes_((-92,-50*k),(C1[0]-24,-50*k))
ic+=kes_(X,(112,X[1]))+dim((112,0),(112,X[1]),'',0)+yz((125,X[1]/2),'x',13)
ekle('Ütü masasının özdeş iki ayağı çaprazdır. Üst bağlantı noktalarının arası 40 cm, yerdeki uçların arası 60 cm, yükseklik 50 cm’dir.',ic,
 'Ayakların kesiştiği nokta yerden x kaç cm yüksektedir?',['15','18','20','25','30'],'E','Benzer üçgenler 40 : 60 = 2 : 3 → x = 50 · 3 / 5 = 30',es(yuk))

# ===== 16 eskenar dortgende yukseklik =====
u=14;P=M([(0,0),(10,0),(12.8,9.6),(2.8,9.6)],u);A,B,C,Dd=P;F=M([(2.8,0)],u)[0]
boy(A,C,16,u);boy(B,Dd,12,u);boy(A,Dd,10,u)
ic=cok(P,NOTR)+ln(A,C,KOY,1.6)+ln(B,Dd,KOY,1.6)+kes_(Dd,F)+da(F,B,Dd,8)+kose(P,'ABCD')+harf(dy(F,0,12),'H')+yz(dy(F,-9,-52),'h',13)
ekle('ABCD eşkenar dörtgeninde |AC| = 16, |BD| = 12 ve [DH] ⊥ [AB]’dir.',ic,'|DH| = h kaç birimdir?',
 ['4,8','7,2','8','9,6','10'],'D','Kenar 10, alan 16 · 12 / 2 = 96 → h = 96 / 10 = 9,6',st(('%.1f'%(dist(Dd,F)/u)).replace('.',',')))

# ===== 17 deltoid aci =====
w=50;h1=w/math.tan(math.radians(55));h2=w/math.tan(math.radians(27))
P=[(0,-h1),(-w,0),(0,h2),(w,0)];A,B,C,Dd=P
assert yakin(derece(A,B,Dd),110) and yakin(derece(C,B,Dd),54)
x=derece(B,A,C)
ic=cok(P,NOTR)+tik(A,B)+tik(A,Dd)+tik(C,B,2)+tik(C,Dd,2)+yay(A,B,Dd,13,'110°',27)+yay(C,B,Dd,20,'54°',40)+yay(B,A,C,14,'x',27,13)+kose(P,'ABCD')
ekle('ABCD deltoidinde |AB| = |AD| ve |CB| = |CD|’dir.',ic,'m(ABC) = x kaç derecedir?',
 ['82°','92°','96°','98°','108°'],'D','m(B) = m(D) → 2x = 360° − (110° + 54°) → x = 98°',der(x))

# ===== 18 tarla (senaryo) =====
u=23;P=M([(0,0),(12,0),(14,6),(2,6)],u);A,B,C,Dd=P;E=ara(Dd,C,14/36)
a1=alan([A,E,Dd])/u**2;a2=alan([B,C,E])/u**2;assert yakin(a1,14) and yakin(a2,22)
ic=cok([A,B,E],'#ffe6a0','none',0)+cok([A,E,Dd],'#d5ecd0','none',0)+cok([B,C,E],'#f3dcc0','none',0)+cok(P,'none',AH2,2.4)+ln(A,E,AH2,2)+ln(B,E,AH2,2)
def ek3(g,s1,s2):return yz(dy(g,0,-8),s1)+yz(dy(g,0,8),s2)
ic+=yz((86,-126),'mısır')+yz((80,-111),'14 dönüm')+ek3(dy(mer([B,C,E]),4,-12),'arpa','22 dönüm')+yz(dy(mer([A,B,E]),0,20),'buğday')+kose(P,'ABCD')+harf(dy(E,0,-12),'E')
ekle('Paralelkenar biçimindeki tarla, E noktasından karşı köşelere çekilen sınırlarla üçe ayrılmıştır.',ic,
 'Tarlanın tamamı kaç dönümdür?',['54','60','64','68','72'],'E','ABE yarım alandır; diğer yarı 14 + 22 = 36 → 72',es(alan(P)/u**2))

# ===== 19 yamukta 2 kat aci =====
u=21;al=58;dx_,h_=6*math.cos(math.radians(2*(90-al))),6*math.sin(math.radians(2*(90-al)))
al=58;dx_,h_=6*math.cos(math.radians(180-2*al)),6*math.sin(math.radians(180-2*al))
P=M([(0,0),(11,0),(dx_+5,h_),(dx_,h_)],u);A,B,C,Dd=P
boy(A,Dd,6,u);boy(Dd,C,5,u);assert yakin(derece(Dd,A,C),2*derece(B,A,C))
ic=cok(P,NOTR)+par(Dd,C,.75)+par(A,B,.55)+yay(B,A,C,22,'α',35,13)+yay(Dd,A,C,15,'2α',28,13)+kose(P,'ABCD')+dis(A,Dd,'6',mer(P))+dis(Dd,C,'5',mer(P))+dis(A,B,'x',mer(P),z=13)
ekle('ABCD yamuğunda [AB] // [DC] ve m(ADC) = 2 · m(ABC)’dir.',ic,'|AB| = x kaç birimdir?',
 ['8','9','10','11','12'],'D','D’nin açıortayı [AB]’yi E’de keser: |EB| = 5, |AE| = 6 → x = 11',es(dist(A,B)/u))

# ===== 20 ikizkenar yamuk, dik kosegen =====
u=11.5;P=M([(0,0),(16,0),(11,11),(5,11)],u);A,B,C,Dd=P;O=kesisim(A,C,B,Dd)
boy(A,Dd,dist(B,C)/u,u);assert yakin(derece(O,A,B),90)
ic=cok(P,NOTR)+ln(A,C,KOY,1.7)+ln(B,Dd,KOY,1.7)+da(O,B,C,9)+tik(A,Dd)+tik(B,C)+par(Dd,C,.7)+par(A,B,.7)+kose(P,'ABCD')+dis(Dd,C,'6',mer(P))+dis(A,B,'16',mer(P))
ekle('[AB] // [DC] olan ABCD ikizkenar yamuğunda köşegenler birbirine diktir.',ic,'Yamuğun alanı kaç birimkaredir?',
 ['100','110','121','132','144'],'C','Dik köşegenli ikizkenar yamukta h = (6 + 16) / 2 = 11 → 11 · 11 = 121',es(alan(P)/u**2))

# ===== 21 katlama (senaryo) =====
u=19;A,B,C,Dd,B2=M([(0,0),(8,0),(8,4),(0,4),(4.8,6.4)],u);E=kesisim(A,B2,Dd,C)
boy(A,B2,8,u);boy(C,B2,4,u);al=alan([A,E,C])/u**2;assert yakin(al,10)
ic=cok([A,C,Dd],KREM,'#8a6a00',2)+cok([A,C,B2],'#ffe6a0','#8a6a00',2)+cok([A,C,E],'#d9a441','#8a6a00',2)+kes_(A,B)+kes_(B,C)
ic+=harf(dy(A,-10,4),'A')+harf(dy(B,11,4),'B')+harf(dy(C,11,-2),'C')+harf(dy(Dd,-11,-2),'D')+harf(dy(B2,0,-12),'B′')+yz((4*u,13),'8 cm')+yz((8*u+24,-2*u),'4 cm')
ekle('Kenarları 8 cm ve 4 cm olan dikdörtgen kâğıt, [AC] boyunca katlanınca B köşesi B′ noktasına geliyor.',ic,
 'Üst üste gelen koyu bölgenin alanı kaç cm²’dir?',['8','10','12','16','20'],'B','|AE| = |EC| = x: 4² + (8 − x)² = x² → x = 5 → 5 · 4 / 2 = 10',es(al))

# ===== 22 karede dik dogrular =====
u=11.5;P=M([(0,0),(12,0),(12,12),(0,12)],u);A,B,C,Dd=P;E,F=M([(12,5),(7,12)],u);K=kesisim(A,E,B,F)
assert yakin(derece(K,A,B),90);x=dist(Dd,F)/u
ic=cok(P,NOTR)+ln(A,E,KOY,1.8)+ln(B,F,KOY,1.8)+da(K,E,F,9)+kose(P,'ABCD')+harf(dy(E,11,0),'E')+harf(dy(F,0,-12),'F')+yz((6*u,13),'12')+dis(B,E,'5',mer(P))+yz((3.5*u,-12*u-11),'x',13)
ekle('ABCD karesinde E ve F kenarlar üzerinde olup [AE] ⊥ [BF]’dir.',ic,'|DF| = x kaç birimdir?',
 ['7','8','9','10','11'],'A','ABE ≅ BCF → |CF| = 5 → x = 12 − 5 = 7',es(x))

# ===== 23 bahce orta noktalar (senaryo) =====
u=10.5;t=math.radians(72)
A0,C0=(0,0),(22,0);B0=(10-6*math.cos(t),-6*math.sin(t));D0=(10+8*math.cos(t),8*math.sin(t))
P=M([A0,B0,C0,D0],u);A,B,C,Dd=P;boy(A,C,22,u);boy(B,Dd,14,u)
Ms=[ara(P[i],P[(i+1)%4],.5) for i in range(4)]
cev=sum(dist(Ms[i],Ms[i-1]) for i in range(4))/u;assert yakin(cev,36)
ic=cok(P,YESIL,'#2e6e45',2.6)+cok(Ms,'#f3b0a0','#8a3b2a',2.4)+kes_(A,C)+kes_(B,Dd)
for i,n_ in enumerate((1,2,3,4)):ic+=tik(P[i],Ms[i],n_)+tik(Ms[i],P[(i+1)%4],n_)
ic+=kose(P,'ABCD')+yz(dy(ara(A,C,.66),0,-9),'22 m')+yz(dy(ara(B,Dd,.34),-26,0),'14 m')
ekle('Dörtgen bahçenin kenar orta noktaları birleştirilerek bir çiçek tarhı ayrılmıştır. Bahçenin köşegenleri 22 m ve 14 m’dir.',ic,
 'Tarhın çevresi kaç metredir?',['18','32','36','54','72'],'C','Karşılıklı kenarlar köşegenlerin yarısı: 11 + 11 + 7 + 7 = 36',es(cev))

# ===== 24 yamukta yan alan =====
u=17;P=M([(0,0),(12,0),(10,7.5),(2,7.5)],u);A,B,C,Dd=P;O=kesisim(A,C,B,Dd)
assert yakin(dist(Dd,C)/dist(A,B),2/3) and yakin(alan(P)/u**2,75)
x=alan([A,O,Dd])/u**2
ic=cok(P,NOTR)+cok([A,O,Dd],'#c9d0d8','none',0)+cok(P)+ln(A,C,KOY,1.7)+ln(B,Dd,KOY,1.7)+par(Dd,C,.75)+par(A,B,.7)+kose(P,'ABCD')+harf(dy(O,0,-13),'O')+yz(dy(mer([A,O,Dd]),-2,0),'?',14)
ekle('[AB] // [DC] olan ABCD yamuğunda 3 · |DC| = 2 · |AB| ve yamuğun alanı 75 birimkaredir.',ic,'Boyalı AOD üçgeninin alanı kaçtır?',
 ['12','15','18','24','27'],'C','DOC = 4k, AOB = 9k, yanlar 6k → 25k = 75 → 6k = 18',es(x))

# ===== 25 paralelkenar, orta nokta =====
u=17;P=M([(0,0),(8,0),(10.5,7.5),(2.5,7.5)],u);A,B,C,Dd=P;E=ara(Dd,C,.5);F=kesisim(A,E,B,Dd)
assert yakin(alan(P)/u**2,60);x=alan([Dd,E,F])/u**2
ic=cok(P,NOTR)+cok([Dd,E,F],'#c9d0d8','none',0)+cok(P)+ln(A,E,KOY,1.7)+ln(B,Dd,KOY,1.7)+tik(Dd,E)+tik(E,C)+kose(P,'ABCD')+harf(dy(E,0,-12),'E')+harf(dy(F,14,-1),'F')
ekle('Alanı 60 birimkare olan ABCD paralelkenarında E, [DC]’nin orta noktasıdır.',ic,'Boyalı DEF üçgeninin alanı kaçtır?',
 ['5','6','8','10','12'],'A','Alan(BDE) = 60 / 4 = 15, |DF| / |FB| = 1 / 2 → 15 / 3 = 5',es(x))

# ===== 26 iki kare karton (senaryo) =====
u=11;K1=M([(0,0),(8,0),(8,8),(0,8)],u);O=M([(4,4)],u)[0]
t=math.radians(22);e1=(math.cos(t),math.sin(t));e2=(-e1[1],e1[0])
K2=M([(4,4),(4+8*e1[0],4+8*e1[1]),(4+8*e1[0]+8*e2[0],4+8*e1[1]+8*e2[1]),(4+8*e2[0],4+8*e2[1])],u)
# ortak bolge
def kirp(P,a,b):
    f=lambda p:(b[0]-a[0])*(p[1]-a[1])-(b[1]-a[1])*(p[0]-a[0]);ref=f(mer(K1));o=[]
    for i in range(len(P)):
        p,q=P[i-1],P[i];fp,fq=f(p)*ref,f(q)*ref
        if fp*fq<0:o.append(kesisim(p,q,a,b))
        if fq>=0:o.append(q)
    return o
ort=K2
for i in range(4):ort=kirp(ort,K1[i-1],K1[i])
al=(alan(K1)+alan(K2)-alan(ort))/u**2;assert yakin(al,112)
ic=cok(K1,'#cfe6f7','#2f5f8a',2.2)+cok(K2,'#ffe6a0','#8a6a00',2.2)+cok(ort,'#d5ecd0','#444',1.6)+kes_(K1[0],K1[1])+da(O,K2[1],K2[3],10)+nk(O)+harf(dy(O,0,13),'O')+yz((4*u,14),'8 dm')
ekle('Kenarı 8 dm olan iki özdeş kare karton üst üste konmuştur. Üstteki kartonun bir köşesi, alttakinin merkezi O’dadır.',ic,
 'Kartonların kapladığı toplam alan kaç dm²’dir?',['112','116','120','124','128'],'A','Ortak bölge karenin 1/4’ü: 64 + 64 − 16 = 112',es(al))

# ===== 27 deltoid dik aci =====
u=5.8;P=M([(0,0),(-12,-9),(0,-25),(12,-9)],u);A,B,C,Dd=P;boy(A,B,15,u);boy(B,C,20,u);assert yakin(derece(B,A,C),90)
x=dist(B,Dd)/u
ic=cok(P,NOTR)+ln(B,Dd,KOY,1.7)+da(B,A,C,9)+da(Dd,A,C,9)+tik(A,B)+tik(A,Dd)+tik(C,B,2)+tik(C,Dd,2)+kose(P,'ABCD')+dis(A,B,'15',mer(P),13)+dis(B,C,'20',mer(P),13)+yz((0,B[1]-10),'x',13)
ekle('ABCD deltoidinde |AB| = |AD| = 15, |CB| = |CD| = 20 ve m(ABC) = 90°’dir.',ic,'|BD| = x kaç birimdir?',
 ['18','20','21','22','24'],'E','|AC| = 25 ve AC ⊥ BD → x / 2 = 15 · 20 / 25 = 12 → x = 24',es(x))

# ===== 28 iki aciortay, dortgen =====
P=poly([68,72,124,96],[190,120])
# P0=B (68), P1=A (72), P2=D (124), P3=C (96)
B,A,Dd,C=P;assert yakin(icaci(P,2),124) and yakin(icaci(P,3),96)
def aort(v,p,q):return ara(yon(v,p,100),yon(v,q,100),.5)
E=kesisim(A,aort(A,Dd,B),B,aort(B,A,C));x=derece(E,A,B)
ic=cok(P,NOTR)+ln(A,E,KOY,1.8)+ln(B,E,KOY,1.8)+yarim(A,B,E,26,CB)+yarim(A,Dd,E,26,CB)+yarim(B,A,E,22,CC)+yarim(B,C,E,22,CC)+cok(P)+yay(E,A,B,12)+yz(dy(E,0,22),'x',13)
ic+=yay(Dd,A,C,13,'124°',28)+yay(C,Dd,B,13,'96°',27)+kose(P,['B','A','D','C'])+harf(dy(E,0,-12),'E')
ekle('ABCD dörtgeninde [AE] ve [BE], A ve B açılarının açıortaylarıdır.',ic,'m(AEB) = x kaç derecedir?',
 ['96°','104°','108°','110°','124°'],'D','m(A) + m(B) = 140° → x = 180° − 70° = 110°',der(x))

# ===== 29 kriko (senaryo) =====
k=3.8
def kriko(cx,yat):
    dk=S(625-(yat/2)**2);P=M([(0,0),(-yat/2,dk),(0,2*dk),(yat/2,dk)],k);P=[(p[0]+cx,p[1]) for p in P]
    for i in range(4):boy(P[i],P[i-1],25,k)
    o=rc(cx-22,0,44,8,'#555','',2)+rc(cx-30,P[2][1]-10,60,10,'#8d939b','#333',2)+ln((P[1][0]-12,P[1][1]),(P[3][0]+8,P[3][1]),'#8a8178',2.6)
    o+=cok(P,'none','#3b5f86',4)+''.join(vida(p) for p in P)
    o+=dis(P[0],P[1],'25 cm',mer(P),20)+yz((cx,P[1][1]-(11 if yat==48 else 9)),'%d cm'%yat)
    return o,2*dk
o1,h1_=kriko(0,48);o2,h2_=kriko(195,30);art=h2_-h1_;assert yakin(art,26)
ic=o1+o2+yz((0,25),'önce')+yz((195,25),'sonra')
ekle('Kenarı 25 cm olan eşkenar dörtgen biçimli krikoda kol çevrilince yatay köşegen 48 cm’den 30 cm’ye iniyor.',ic,
 'Yük kaç cm yükselir?',['10','14','18','22','26'],'E','Dikey köşegen: 48 için 2 · 7 = 14, 30 için 2 · 20 = 40 → 40 − 14 = 26',es(art))

# ===== 30 orta tabanda kosegenler =====
u=13.5;P=M([(0,0),(17,0),(11,9),(4,9)],u);P=M([(0,0),(17,0),(10,9),(3,9)],u);A,B,C,Dd=P;K,L=ara(A,Dd,.5),ara(B,C,.5)
p1,p2=kesisim(K,L,B,Dd),kesisim(K,L,A,C);assert yakin(dist(p1,p2)/u,5) and yakin(dist(Dd,C)/u,7)
x=dist(A,B)/u
ic=cok(P,NOTR)+ln(K,L,KOY,1.7)+ln(A,C,KOY,1.7)+ln(B,Dd,KOY,1.7)+tik(A,K,1)+tik(K,Dd,1)+tik(B,L,2)+tik(L,C,2)+nk(p1,p2)+kose(P,'ABCD')
ic+=harf(dy(K,-11,0),'K')+harf(dy(L,11,0),'L')+harf(dy(p1,4,13),'R')+harf(dy(p2,-4,13),'P')+yz(dy(ara(p1,p2,.5),0,-9),'5')+dis(Dd,C,'7',mer(P))+dis(A,B,'x',mer(P),z=13)
ekle('[AB] // [DC] olan ABCD yamuğunda [KL] orta tabanı, köşegenleri P ve R noktalarında kesiyor.',ic,'|AB| = x kaç birimdir?',
 ['12','14','15','16','17'],'E','|KP| = |RL| = 7 / 2 → |PR| = (x − 7) / 2 = 5 → x = 17',es(x))

# ---------- sayfa ----------
assert len(SORU)==30
def olc(sorular):
    svgs=[z[1] for z in sorular]
    with tempfile.TemporaryDirectory() as t:
        json.dump(svgs,open(t+'/i.json','w'))
        env=dict(os.environ,NODE_PATH=os.environ.get('NODE_PATH','/opt/node-tools/node_modules'))
        r=subprocess.run(['node',os.path.join(D,'olc.js'),t+'/i.json'],env=env,capture_output=True,text=True,check=True)
    return json.loads(r.stdout)
for i,m in enumerate(olc(SORU)):
    x,y,w,h=m['kutu'];x,y,w,h=x-3,y-3,w+6,h+6
    k_=min(1,326/w,{10:210,28:200}.get(i,160)/h)
    z=list(SORU[i]);z[1]=z[1].replace('class="sk" data-n="0"',f'viewBox="{x:.1f} {y:.1f} {w:.1f} {h:.1f}" width="{w*k_:.1f}" height="{h*k_:.1f}"');SORU[i]=tuple(z)
    if m['sorun']:print('soru',i+1,m['sorun'])
    if '-v' in sys.argv:print('soru',i+1,'w=%.0f h=%.0f k=%.2f'%(w,h,k_))
print(Counter(z[4] for z in SORU),''.join(z[4] for z in SORU))
KIRLAR=(25,27,29)
H=test_sayfa('Dörtgenler','tyt-dortgenler-yeni-nesil-test',
 'Açı ve köşegen&nbsp;• Yamuk&nbsp;• Paralelkenar&nbsp;• Eşkenar dörtgen&nbsp;• Deltoid&nbsp;• Dikdörtgen ve kare',SORU,kir=KIRLAR)
H=H.replace('</style></head>','.sik{white-space:nowrap}</style></head>')
open(os.path.join(D,'test.html'),'w',encoding='utf-8').write(H)
