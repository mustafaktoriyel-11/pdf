"""Çokgenler yeni nesil test üreticisi. Kullanım: python3 uret.py [-v]  ->  test.html
Her cevap şekildeki koordinatlardan ya da kaba kuvvetle doğrulanır; çerçeve ve yazı çakışmaları olc.js ile ölçülür."""
import os,sys,math,re,json,subprocess,tempfile
from collections import Counter
D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(D,'..','geo-akis'))
from sekil import *

# ---------- geometri ----------
def reg(n,a,c_=(0,0)):
    "duzgun n-gen, merkez c_, tabani yatay; 0: sag alt, 1: sol alt, saat yonunde"
    R=a/(2*math.sin(math.pi/n))
    P=[(c_[0]+R*math.cos(math.pi/2-math.pi/n+k*2*math.pi/n),c_[1]+R*math.sin(math.pi/2-math.pi/n+k*2*math.pi/n)) for k in range(n)]
    for k in range(n):assert abs(math.dist(P[k],P[k-1])-a)<1e-6
    return P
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
def kenarlar(cokgenler):
    "bitisik cokgenlerde yalnizca bir kez gecen (dis) kenar sayisi"
    k=Counter()
    for P in cokgenler:
        for i in range(len(P)):k[frozenset((round(p[0],2)+0,round(p[1],2)+0) for p in(P[i],P[i-1]))]+=1
    return sum(1 for v in k.values() if v==1)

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
def es(v):return lambda o:yakin(o,v)
def st(s):return lambda o:o==s
def der(v):return st('%d°'%round(v))
def kok(v,k):return st('%d√%d'%(round(v/math.sqrt(k)),k))
def kosegenler(n):return [(i,j) for i in range(n) for j in range(i+2,n) if not(i==0 and j==n-1)]

# ===== 1 meydan isiklari (senaryo) =====
P=poly([125,135,120,130,128,134,128],[78,60,66,62,66])
def direk(p):return da_(p,7,'#8d939b','#333',1.4)+da_(p,2.6,SARI)
ic=cok([yon(p,mer(P),-16) for p in P],KREM,'#b6aea4',1.2)+cok(P,'none',AH2,3,'9 4')+''.join(direk(p) for p in P)
ekle('Meydandaki yedi direkten komşu olanların arasında çit vardır. Komşu olmayan her iki direk arasına bir ışık teli gerilecektir.',ic,
 'Kaç ışık teli gerekir?',[7,12,14,21,28],'C','7 · (7 − 3) / 2 = 14',es(len(kosegenler(7))))

# ===== 2 hali =====
P=reg(16,30)
ic=cok(P,'#f3d9d0','#8a3b2a',2.4)+''.join(ln(p,yon(p,mer(P),-8),'#8a3b2a',1.4) for p in P)+da_(P[12],4,KOY)+ko(yon(P[12],mer(P),-17),'A')+tx(0,0,'16 köşeli halı',KOY,11.5)
ekle('16 köşeli bir halıya, A köşesinden geçen bütün köşegenler boyunca dikiş atılarak halı üçgen bölgelere ayrılıyor.',ic,
 'Kaç üçgen bölge oluşur?',[13,14,15,16,17],'B','n − 2 = 14',es(16-2))

# ===== 3 vitray =====
P=reg(11,42);i=min(range(11),key=lambda k:P[k][1])
dig=[j for j in range(11) if (j-i)%11 not in(0,1,10)];assert len(dig)==8
ic=cok(P,MAVI,'#2f5f8a',2.4)+''.join(ln(P[i],P[j],'#555',2) for j in dig)+vida(P[i])
ic+=yol('M-84 -92 h44 q-6 60 10 106 q6 30 -14 46 h-40 z','#b5524a','#7a2a24',1.6)+''.join(yol(f'M{x} -88 q-4 66 8 140',k='#8f3a33',w=1.2) for x in(-72,-56))+ln((-88,-92),(70,-92),'#555',3)
ekle('Bir kısmı perdeli vitrayda, bir köşeden komşu olmayan her köşeye birer şerit çekilmiş ve 8 şerit kullanılmıştır.',ic,
 'Pencere kaç kenarlıdır?',[8,9,10,11,12],'D','n − 3 = 8 → n = 11',es(len(dig)+3))

# ===== 4 cicek tarhi =====
P=poly([110,110,84,110,126],[80,90,100])
ad=['x','x','84°','x','126°']
ic=cok(P,YESIL,'#2e6e45',2.6)+''.join(yay(P[i],P[i-1],P[(i+1)%5],13,ad[i],29) for i in range(5))
m=mer(P);ic+=''.join(yol(f'M{m[0]+dx:.1f} {m[1]+30:.1f} q2 -9 0 -14 m0 6 q-6 -2 -7 -7 m7 4 q6 -2 7 -7',k='#127a45',w=1.4) for dx in(-9,9))
ekle('Beşgen biçimindeki çiçek tarhının üç açısı birbirine eşittir.',ic,'x kaç derecedir?',
 ['110°','115°','120°','125°','130°'],'A','3x = 540° − (84° + 126°) = 330° → x = 110°',der(icaci(P,0)))

# ===== 5 altigen oda =====
P=poly([90,90,130,140,150,120],[160,75,58,66])
ad=['','','130°','140°','150°','x']
ic=cok(P,KREM,'#5a3a1e',5)+da(P[0],P[-1],P[1],10)+da(P[1],P[0],P[2],10)
ic+=''.join(yay(P[i],P[i-1],P[(i+1)%6],13,ad[i],23 if ad[i]=='x' else 29) for i in(2,3,4,5))
g=mer(P);g=(g[0],g[1]+12);ic+=''.join(rc(g[0]+dx-6,g[1]+dy,12,7,AHSAP,AH2,2) for dx in(-9,9) for dy in(-18,11))+rc(g[0]-18,g[1]-9,36,18,'#b9774a','#6e4020',3)
ekle('Altıgen biçimindeki bir odanın planı verilmiştir. Odanın iki köşesi diktir.',ic,'x kaç derecedir?',
 ['90°','100°','110°','115°','120°'],'E','720° − (90° + 90° + 130° + 140° + 150°) = 120°',der(icaci(P,5)))

# ===== 6 robot supurge (senaryo) =====
dis=[65,80,95,50,70];assert sum(dis)==360
P=poly([180-d for d in dis],[96,96,96])
ic=''.join(ln(P[i],P[(i+1)%5],'#3b7fb5',2.4,'7 4') for i in range(5))
ad=['65°','80°','95°','50°','x']
for i in range(5):
    U=yon(P[i],P[i-1],-30);ic+=ln(P[i],U,GR,1.2,'3 3')+yay(P[i],U,P[(i+1)%5],13,ad[i],24 if ad[i]=='x' else 29)
m=ara(P[0],P[1],.45);ic+=da_(m,12,'#555','#222')+da_(m,5,METAL)+da_((m[0]-7,m[1]),2,'#d02a2a')
ekle('Robot süpürge dışbükey beşgen bir yol izliyor; her köşede şekildeki açı kadar dönüyor ve turu başladığı doğrultuda bitiriyor.',ic,
 'x kaç derecedir?',['60°','70°','75°','80°','85°'],'B','Dış açılar toplamı 360° → x = 360° − 290° = 70°',der(360-sum(dis[:4])))

# ===== 7 trambolin =====
P=reg(12,30)
ic=cok(P,'#3d4550','#222',2)+cok([yon(p,mer(P),10) for p in P],'none','#8d939b',5)
ic+=''.join(ln(P[i],(P[i][0],P[i][1]+22),'#555',3) for i in(0,1))
ic+=cok([(-62,6),(58,-22),(66,66),(-52,70)],KREM,'#9a8f82',1.4)+tx(5,27,'örtü',GR,11.5)
ekle('Bir kısmı örtülü trambolinin çokgen çerçevesinde iç açıların toplamı, dış açıların toplamının 5 katıdır.',ic,
 'Çerçeve kaç kenarlıdır?',[12,13,14,15,16],'A','(n − 2) · 180° = 5 · 360° → n = 12',
 lambda o:o==[n for n in range(3,60) if (n-2)*180==5*360][0])

# ===== 8 kesilen karton =====
W,H=170,100;k=30;x2=k*math.tan(math.radians(62))
A,B,C,Dd,E=(0,0),(W,0),(W,-H+x2),(W-k,-H),(0,-H)
P=[B,A,E,Dd,C];assert yakin(derece(C,B,Dd),152)
ic=cok([Dd,(W,-H),C],'#fff',GR,1.2,'4 3')+cok(P,SARI,'#8a6a00',2)+yay(C,B,Dd,15,'152°',33)+yay(Dd,E,C,15,'x',27,13)+da(A,B,E,10)+da(B,A,C,10)+da(E,A,Dd,10)
sx,sy=W+30,-H+10
ic+=da_((sx+16,sy-8),7,'none','#555',2.4)+da_((sx+22,sy+8),7,'none','#555',2.4)+ln((sx+10,sy-5),(sx-20,sy+10),'#555',2.4)+ln((sx+15,sy+8),(sx-22,sy-2),'#555',2.4)
ekle('Dikdörtgen biçimindeki kartonun bir köşesi düz bir çizgi boyunca kesilip atılmıştır.',ic,'x kaç derecedir?',
 ['108°','112°','118°','122°','128°'],'C','540° − 3 · 90° = 270° → x = 270° − 152° = 118°',der(icaci(P,3)))

# ===== 9 bardak altligi =====
P=reg(6,58)
p,q=ara(P[4],P[3],.42),ara(P[4],P[5],.42)
Yeni=[P[0],P[1],P[2],P[3],p,q,P[5]]
ic=cok(Yeni,AHSAP,AH2,2.4)+cok([p,P[4],q],'none',GR,1.2,'4 3')
ic+=''.join(da_((x,y),1.6,'#a9773f') for x,y in((-24,-18),(10,20),(30,4),(-8,28),(-34,12),(2,-22),(14,-2),(-16,4)))
ekle('Altıgen mantar bardak altlığının bir köşesi, iki komşu kenarından geçen düz bir çizgiyle kesilip atılmıştır.',ic,
 'Altlığın iç açıları toplamı kaç derece artmıştır?',['0°','180°','270°','360°','540°'],'B','Kenar sayısı 6 → 7; toplam 180° artar.',der((len(Yeni)-2)*180-4*180))

# ===== 10 somun-anahtar =====
P=reg(6,50);h=50*math.sqrt(3)/2
assert yakin(max(p[1] for p in P),h)
ic=rc(-190,-17,80,34,METAL,'#555',8)+rc(-112,-h-20,30,2*h+40,METAL,'#555',8)+rc(-90,-h-20,138,20,METAL,'#555',6)+rc(-90,h,138,20,METAL,'#555',6)
ic+=cok(P,'#a9b0b8','#333',2.4)+da_((0,0),18,'#fff','#333',2)
ic+=ln((48,-h),(72,-h),GR,1,'3 3')+ln((48,h),(72,h),GR,1,'3 3')+dim((64,h),(64,-h),'',0)+tx(78,0,'x',KOY,13)+tx(0,h-9,'8 mm',KOY,11)
ekle('Düzgün altıgen somunun bir kenarı 8 mm\'dir. Anahtarın ağzı, somunun karşılıklı iki kenarına tam oturmaktadır.',ic,
 'Anahtarın ağız açıklığı x kaç mm\'dir?',['8','8√2','12','8√3','16'],'D','x = a√3 = 8√3',
 kok((max(p[1] for p in P)-min(p[1] for p in P))/50*8,3))

# ===== 11 robot yol (senaryo) =====
P=reg(12,44)
ic=''.join(ln(P[i],P[i+1],'#3b7fb5',2.4) for i in(0,1,2))
for i in(1,2):
    U=yon(P[i],P[i-1],-52);ic+=ln(P[i],U,GR,1.2,'3 3')+yay(P[i],U,P[i+1],28,'30°' if i==1 else '',44,13)
m=ara(P[0],P[1],.5);ic+=rc(m[0]-13,m[1]-10,26,20,'#e8894a','#8a4a20',4)+da_((m[0]-6,m[1]),3,'#fff','#222')+da_((m[0]+6,m[1]),3,'#fff','#222')+tx(m[0],m[1]+23,'3 m',KOY,11.5)
ekle('Robot 3 metre düz gidip hep aynı yöne 30° dönüyor. Bunu başladığı noktaya gelene kadar yineliyor.',ic,
 'Robot toplam kaç metre yol alır?',[36,39,42,45,48],'A','n = 360° / 30° = 12 → 12 · 3 = 36',es(360/30*3))

# ===== 12 donme dolap =====
P=reg(20,26);R=math.dist((0,0),P[0])
ic=ln((0,0),(-52,R+22),'#555',4)+ln((0,0),(52,R+22),'#555',4)+ln((-80,R+22),(80,R+22),'#8a8178',2.2)+cok(P,'none','#b9694a',3)+''.join(ln((0,0),p,GR,1) for p in P)+da_((0,0),6,METAL,'#333')
ic+=''.join(rc(p[0]-6,p[1]-1,12,10,['#5b95c9','#57a873','#e8a21c','#d0453a'][i%4],KOY,3) for i,p in enumerate(P))
ekle('Dönme dolabın 20 kabini, düzgün bir yirmigenin köşelerine asılıdır. Komşu köşeler demirlerle birleştirilmiştir.',ic,
 'Komşu iki çevre demiri arasındaki iç açı kaç derecedir?',['144°','150°','156°','160°','162°'],'E','180° − 360° / 20 = 162°',der(icaci(P,0)))

# ===== 13 kameriye (senaryo) =====
P2=[(x,y*.62) for x,y in reg(10,46)];tepe=(0,-92)
ic=''.join(ln(p,(p[0],p[1]+46),'#8a5a33',4) for p in P2 if p[1]>-5)+cok(P2,KREM,'#6e4020',2)+''.join(ln(tepe,p,'#b9694a',3) for p in P2)+da_(tepe,4,'#6e4020')
P=reg(10,34,(188,-20));ic+=cok(P,KREM,'#6e4020',2.4)+''.join(vida(p) for p in P)+tx(188,-20,'taban planı',KOY,11.5)
top=len(kosegenler(10));merk=sum(1 for i,j in kosegenler(10) if j-i==5);assert (top,merk)==(35,5)
ekle('Kameriyenin tabanı düzgün ongendir. Tabanda merkezden geçmeyen her köşegen boyunca bir çıta döşenecektir.',ic,
 'Kaç çıta döşenir?',[25,30,35,40,45],'B','10 · 7 / 2 = 35 köşegenin 5’i merkezden geçer → 30',es(top-merk))

# ===== 14 madeni para =====
P=reg(13,30)
ic=cok(P,'#d9dde2','#666',2.4)+da_((0,0),48,'none','#8d939b',1.4)
ic+=yol('M8 -74 q50 6 72 44 q-4 46 -30 76 q-22 -8 -36 6 q-20 -46 -6 -126z','#e2b08c','#6e4020',1.6)
ekle('Bir kısmı parmakla kapanan çokgen biçimli paranın köşegen sayısı, kenar sayısının 5 katıdır.',ic,
 'Para kaç kenarlıdır?',[11,12,13,14,15],'C','n(n − 3) / 2 = 5n → n = 13',lambda o:o==[n for n in range(4,60) if n*(n-3)/2==5*n][0])

# ===== 15 altigen masalar (senaryo) =====
a=34;h=a*math.sqrt(3)/2
def dik_alti(c_,r):return [kutup(c_,30+60*k,r) for k in range(6)]
T=[dik_alti((2*h*i,0),a) for i in range(3)]
ic=''
for i,P in enumerate(T):
    ic+=cok(P,AHSAP,AH2,2.6)
    for k in range(6):
        m=ara(P[k],P[k-1],.5)
        if any(math.dist(m,(2*h*j,0))<h+1 for j in range(3) if j!=i):continue
        q=yon((2*h*i,0),m,h+11);ic+=da_(q,7.5,'#5b95c9','#2f5f8a',1.6)
assert kenarlar(T)==14
ic+=''.join(da_((2*h*3+x,0),2.6,'#555') for x in(-8,4,16))
san=kenarlar([dik_alti((2*h*i,0),a) for i in range(8)]);assert san==34
ekle('Altıgen masalar şekildeki gibi tek sıra birleştirilip boşta kalan her kenara bir sandalye konuyor.',ic,
 '8 masalık sıraya kaç sandalye konur?',[28,30,32,34,36],'D','8 · 6 − 7 · 2 = 34',es(san))

# ===== 16 katlama (senaryo) =====
P=reg(6,66);B_,A,C=P[2],P[1],P[3]
O=(0,0);assert yakin(math.dist(yon(B_,ara(A,C,.5),2*math.dist(B_,ara(A,C,.5))),O),0)
ic=cok([A,C,P[4],P[5],P[0]],KREM,'#8a6a00',2.4)+cok([A,O,C],'#f6c95a','#8a6a00',2)+ln(A,B_,GR,1.2,'4 3')+ln(B_,C,GR,1.2,'4 3')+ln(A,C,'#8a6a00',2.4)
ic+=yol(f'M{B_[0]-4} -12 q22 -30 56 -10',k='#555',w=1.4)+cok([(-14,-24),(-8,-19),(-17,-17)],'#555','#555',1)+tx((P[0][0]+P[1][0])/2,P[0][1]+12,'6 cm',KOY,11.5)
cev=(4*66+math.dist(A,C))*6/66;assert yakin(cev,24+6*math.sqrt(3))
ekle('Düzgün altıgen kâğıdın bir köşesi, kat izi o köşeye komşu iki köşeden geçecek biçimde içe katlanınca merkeze geliyor.',ic,
 'Katlanmış kâğıdın dış çevresi kaç cm’dir?',['30','36','24 + 3√3','24 + 6√3','24 + 12√3'],'D','Kat izi a√3 = 6√3 → 4 · 6 + 6√3',st('24 + %d√3'%round((cev-24)/math.sqrt(3))))

# ===== 17 kirik tepsi (senaryo) =====
Q=reg(18,70);A,B,C,Dd=Q[5],Q[6],Q[7],Q[8]
mid=ara(B,C,.5);t=math.atan2(C[1]-B[1],C[0]-B[0])
def don(p):
    x,y=p[0]-mid[0],p[1]-mid[1];return (x*math.cos(-t)-y*math.sin(-t),x*math.sin(-t)+y*math.cos(-t))
A,B,C,Dd=map(don,(A,B,C,Dd))
if A[1]<0:A,B,C,Dd=[(x,-y) for x,y in(A,B,C,Dd)]
X=kesisim(A,B,C,Dd);assert yakin(derece(X,B,C),140)
ic=yol(f'M{A[0]:.1f} {A[1]:.1f} L{B[0]:.1f} {B[1]:.1f} L{C[0]:.1f} {C[1]:.1f} L{Dd[0]:.1f} {Dd[1]:.1f} l-24 26 l-12 -8 l-20 24 l-22 -10 l-16 14 l-20 -18 l-18 6 Z',METAL,'#555',2.4)
ic+=ln(B,X,GR,1.3,'5 3')+ln(C,X,GR,1.3,'5 3')+yay(X,B,C,13)+tx(X[0],X[1]-13,'140°',KOY,11.5)+kose([A,B,C,Dd],'ABCD',12,(0,40))
ekle('Kırılan düzgün çokgen tepsinin ardışık üç kenarı kalmıştır. [AB] ve [DC] uzatmaları 140°’lik açı yapmaktadır.',ic,
 'Tepsi kırılmadan önce kaç kenarlıydı?',[10,12,14,15,18],'E','Dış açı: (180° − 140°) / 2 = 20° → n = 18',es(360/((180-derece(X,B,C))/2)))

# ===== 18 kurdeleli kutu =====
P=reg(5,100);A,B,C,Dd,E=P[3],P[2],P[1],P[0],P[4]
X=kesisim(A,C,B,Dd);assert yakin(derece(X,A,B),72) and yakin(derece(X,B,C),108)
ic=cok(P,'#f3d9d0','#8a3b2a',2.6)+ln(A,C,'#3b7fb5',5)+ln(B,Dd,'#3b7fb5',5)+yay(X,B,C,13,'x',25,13)+kose(P,['D','C','B','A','E'])
ekle('Düzgün beşgen hediye kutusunun kapağına [AC] ve [BD] boyunca iki kurdele yapıştırılmıştır.',ic,
 'Kurdeleler arasındaki x açısı kaç derecedir?',['108°','120°','126°','132°','144°'],'A','m(ACB) = m(DBC) = 36° → x = 180° − 72° = 108°',der(derece(X,B,C)))

# ===== 19 petek =====
a=40;h=a*math.sqrt(3)/2
cs=[(0,0),(2*h,0),(h,1.5*a)]
T=[dik_alti(c_,a) for c_ in cs];dis_=kenarlar(T);assert dis_==12
ic=''.join(cok(P,SARI,'#b8860b',3.4) for P in T)+tx(-h-22,0,'2 cm',KOY,11.5)
bx,by=h,.5*a
ic+=da_((bx-5,by-11),5,'#fff','#555',1)+da_((bx+5,by-11),5,'#fff','#555',1)+da_((bx,by),9,'#f2c31c','#333',1.4)+ln((bx-3,by-8),(bx-3,by+8),'#333',2.6)+ln((bx+3,by-8),(bx+3,by+8),'#333',2.6)
ekle('Kenarı 2 cm olan üç özdeş düzgün altıgen petek gözü, şekildeki gibi birbirine bitişiktir.',ic,
 'Oluşan şeklin çevresi kaç cm’dir?',[18,24,28,30,36],'B','Dışta 12 kenar → 12 · 2 = 24',es(dis_*2))

# ===== 20 sekizgen levha kesimi (senaryo) =====
s=150;k=s/(2+math.sqrt(2))
K=[(0,0),(s,0),(s,-s),(0,-s)]
P=[(k,0),(s-k,0),(s,-k),(s,-s+k),(s-k,-s),(k,-s),(0,-s+k),(0,-k)]
for i in range(8):assert yakin(math.dist(P[i],P[i-1]),math.dist(P[0],P[1]))
kes=(alan(K)-alan(P))*(3*math.sqrt(2)/math.dist(P[0],P[1]))**2
ic=cok(K,'none',GR,1.3,'5 3')+cok(P,AHSAP,AH2,2.4)+tx(s/2,13,'3√2 dm',KOY,11.5)+''.join(yol(f'M{x} {y} l{dx} 0',k='#a9773f',w=1) for x,y,dx in((38,-108,60),(28,-70,80),(52,-36,50)))
ekle('Marangoz, kare tahtanın köşelerinden özdeş dört üçgen keserek kenarı 3√2 dm olan düzgün sekizgen masa tablası yapıyor.',ic,
 'Kesilip atılan parçaların toplam alanı kaç dm²’dir?',[9,12,18,24,36],'C','Dik kenar 3 dm → 4 · (3 · 3 / 2) = 18',es(kes))

# ===== 21 sekizgen cerceve =====
P=reg(8,66);I=[(x*.7,y*.7) for x,y in P]
ic=''.join(cok([P[i-1],P[i],I[i],I[i-1]],AHSAP if i%2 else '#d5a564',AH2,1.6) for i in range(8))
ic+=cok(I,MAVI,AH2,1.6)+yol('M-34 26 l20 -30 l14 18 l12 -12 l22 24 z','#57a873','#2e6e45',1.2)+da_((14,-24),8,SARI,'#8a6a00')
ic+=yay(P[0],P[1],I[0],17,'x',28,13)
x_=derece(P[0],P[1],I[0]);assert yakin(x_,67.5)
ekle('Düzgün sekizgen çerçeve, sekiz özdeş tahta parçasının uç uca birleştirilmesiyle yapılmıştır.',ic,
 'Parçanın kesim açısı x kaç derecedir?',['67,5°','70°','72°','75°','80°'],'A','x = 135° / 2 = 67,5°',st(('%.1f°'%x_).replace('.',',')))

# ===== 22 yildiz =====
P=reg(5,56)
tips=[kesisim(P[i-1],P[i],P[(i+2)%5],P[(i+1)%5]) for i in range(5)]
for i in range(5):assert yakin(derece(tips[i],P[i],P[(i+1)%5]),36)
ic=''.join(cok([P[i],tips[i],P[(i+1)%5]],SARI,'#b8860b',2) for i in range(5))+cok(P,'#f6c95a','#8a6a00',2)
i=min(range(5),key=lambda k:tips[k][1]);ic+=yay(tips[i],P[i],P[(i+1)%5],19,'x',33,19)
ekle('Düzgün beşgen kartonun kenarları uzatılıp oluşan üçgenler eklenerek bir yıldız süsü yapılmıştır.',ic,
 'Yıldızın uç açısı x kaç derecedir?',['30°','36°','45°','54°','72°'],'B','Taban açıları 72° → x = 180° − 144° = 36°',der(derece(tips[0],P[0],P[1])))

# ===== 23 cikolata kutusu =====
P=reg(6,62)
ic=cok([yon(p,(0,0),-9) for p in P],'#b9774a','#6e4020',2)+cok(P,KREM,'#6e4020',1.6)+ln(P[2],P[5],'#555',1.6,'6 3')+tx(0,-10,'20 cm',KOY,12)
ic+=''.join(da_(p,11,'#8a5a33','#5a3a1e')+da_((p[0]-3,p[1]-3),3,'#c98a4b') for p in((-24,20),(4,26),(28,16),(-14,-34),(18,-32)))
al=alan(P)*(20/124)**2;assert yakin(al,150*math.sqrt(3))
ekle('Düzgün altıgen çikolata kutusunun tabanında, karşılıklı iki köşe arasındaki uzaklık 20 cm’dir.',ic,
 'Kutunun taban alanı kaç cm²’dir?',['75√3','100√3','120√3','125√3','150√3'],'E','a = 10 → 6 · 10²√3 / 4 = 150√3',kok(al,3))

# ===== 24 vitray ucgen =====
P=reg(6,66);T3=[P[1],P[3],P[5]]
al=alan(T3)*(6/66)**2;assert yakin(al,27*math.sqrt(3))
ic=cok(P,MAVI,'#444',4)+cok(T3,'#f3b0a0','#444',3)+kose(P,['E','D','C','B','A','F'])+tx(0,P[0][1]+12,'6 dm',KOY,11.5)
ekle('Düzgün altıgen pencerede, birer atlanarak seçilen üç köşe birleştirilip arası kırmızı camla kaplanmıştır.',ic,
 'Kırmızı camın alanı kaç dm²’dir?',['18√3','24√3','27√3','36√3','54√3'],'C','Altıgenin yarısı: 6 · 6²√3 / 4 / 2 = 27√3',kok(al,3))

# ===== 25 banyo fayansi (senaryo) =====
def disa(p,q,n,uzak):
    "p-q kenari uzerine, uzak noktasinin karsi tarafina duzgun n-gen"
    for sg in(1,-1):
        P=[p,q];d=math.atan2(q[1]-p[1],q[0]-p[0]);a=math.dist(p,q)
        for k in range(n-2):
            d+=sg*2*math.pi/n;P.append((P[-1][0]+a*math.cos(d),P[-1][1]+a*math.sin(d)))
        f=lambda z:(q[0]-p[0])*(z[1]-p[1])-(q[1]-p[1])*(z[0]-p[0])
        if f(mer(P))*f(uzak)<0:return P
a=40;O=(0,0)
K=[O,kutup(O,45,a),kutup(O,90,a*math.sqrt(2)),kutup(O,135,a)]
S1=disa(O,K[1],8,K[2]);S2=disa(O,K[3],8,K[2])
assert yakin(90+2*icaci(S1,0),360) and min(math.dist(p,q) for p in S1 for q in S2 if math.dist(p,O)>1)<1e-6
ic=''
for S in(S1,S2):
    g=mer(S);u=ara(S[2],S[3],.45);v=ara(S[-2],S[-3],.45);m=ara(ara(u,v,.5),g,-.25)
    Q=[S[-2],S[-1],O,S[1],S[2],u]
    d='M'+' L'.join('%.1f %.1f'%p for p in [v]+Q)
    ic+=f'<path d="{d} Q{m[0]:.1f} {m[1]:.1f} {v[0]:.1f} {v[1]:.1f} Z" fill="{KREM}" stroke="none"/>'+f'<path d="{d}" fill="none" stroke="#6f665e" stroke-width="2.2" stroke-linejoin="round"/>'
ic+=cok(K,'#7fa8c9','#2f5f8a',2.2)+da(O,K[1],K[3],10)+da_(O,4,KOY)
for S in(S1,S2):g=ara(mer(S),O,.22);ic+=tx(g[0],g[1]-4,'özdeş',KOY,11.5)
ekle('Banyo zemininde bir noktada, bir kare fayans ile iki özdeş düzgün çokgen fayans boşluksuz birleşmektedir.',ic,
 'Özdeş fayanslardan birinin kaç kenarı vardır?',[8,9,10,12,15],'A','(360° − 90°) / 2 = 135° → n = 8',es(360/(180-(360-90)/2)))

# ===== 26 besgen icinde ucgen =====
P=reg(5,96);A,B,C,Dd,E=P[1],P[0],P[4],P[3],P[2]
F=kutup(A,-60,96);assert yakin(math.dist(F,B),96)
x_=derece(E,A,F);assert yakin(x_,66)
ic=cok(P,MAVI,'#5a3a1e',5)+cok([A,B,F],'#f9d9a0','#5a3a1e',2.6)+ln(E,F,'#5a3a1e',2.6)+yay(E,A,F,17,'x',31,13)+kose(P,['B','A','E','D','C'],13)+ko(F,'F',9,-9)
ekle('Düzgün beşgen ABCDE biçimindeki pencereye, ABF eşkenar üçgen olacak şekilde çıtalar ve [EF] çıtası çakılmıştır.',ic,
 'm(AEF) = x kaç derecedir?',['48°','54°','60°','66°','72°'],'D','m(EAF) = 108° − 60° = 48°, |AE| = |AF| → x = 66°',der(x_))

# ===== 27 iki havuz =====
a=64;A,B=(0,-a),(0,0)
S8=disa(A,B,8,(a,-a/2));S6=disa(A,B,6,(-a,-a/2))
p,q=S8[2],S6[2];x_=derece(p,B,q);assert yakin(derece(B,p,q),105) and yakin(x_,37.5)
ic=cok(S8,YESIL,'#2e6e45',2.4)+cok(S6,MAVI,'#2f5f8a',2.4)+ln(p,q,'#444',2.4)+yay(p,B,q,24)
m=yon(p,ara(yon(p,B,40),yon(p,q,40),.5),40);ic+=tx(m[0],m[1],'x',KOY,13)
ic+=ko(A,'A',0,-15)+ko(B,'B',0,14)+ko(p,'C',7,12)+ko(q,'D',-7,12)
ekle('Düzgün sekizgen ve düzgün altıgen biçimli iki havuz [AB] kenarında bitişiktir. C ile D arasına ip gerilmiştir. C ve D, B’ye komşu köşelerdir.',ic,
 'm(BCD) = x kaç derecedir?',['22,5°','30°','32,5°','35°','37,5°'],'E','m(CBD) = 360° − 135° − 120° = 105° → x = 37,5°',st(('%.1f°'%x_).replace('.',',')))

# ===== 28 icteki fiskiye =====
a=72;P=reg(6,a);h=a*math.sqrt(3)/2
br=2*h/12;Pn=(-14,-h+5*br);ust,alt_=(Pn[0],-h),(Pn[0],h)
assert yakin((Pn[1]+h)/br,5) and yakin((h-Pn[1])/br,7)
cev=6*a/br;assert yakin(cev,24*math.sqrt(3))
ic=cok(P,YESIL,'#2e6e45',3)+ln(ust,Pn,'#444',1.6,'5 3')+ln(Pn,alt_,'#444',1.6,'5 3')+da(ust,(ust[0]+20,ust[1]),Pn,8)+da(alt_,(alt_[0]+20,alt_[1]),Pn,8)
ic+=''.join(yol(f'M{Pn[0]+8} {Pn[1]} q{d} -22 {2*d} -2',k='#2b7fc0',w=1.6) for d in(8,13))+da_(Pn,6,METAL,'#333')+ko(Pn,'P',12,13)
ic+=tx(Pn[0]-17,(ust[1]+Pn[1])/2,'5 m',KOY,11.5)+tx(Pn[0]-17,(alt_[1]+Pn[1])/2,'7 m',KOY,11.5)
ekle('Düzgün altıgen parktaki P fıskiyesinin, karşılıklı iki kenara dik uzaklıkları 5 m ve 7 m’dir.',ic,
 'Parkın çevresi kaç metredir?',['12√3','18√3','24√3','36√3','72'],'C','a√3 = 5 + 7 → a = 4√3 → çevre 24√3',kok(cev,3))

# ===== 29 besgen halka (senaryo) =====
a=44;ap=a/(2*math.tan(math.pi/5));R=ap/math.sin(math.pi/10)
def hpent(k):
    th=-90+36*k;c_=kutup((0,0),th,R);rv=a/(2*math.sin(math.pi/5))
    return [kutup(c_,th+108+36+72*j,rv) for j in range(5)]
H=[hpent(k) for k in range(10)]
for k in range(10):
    assert sum(1 for p in H[k] if any(math.dist(p,q)<1e-6 for q in H[(k+1)%10]))==2
ic=''
for k in(-1,0,1):ic+=cok(H[k%10],'#f6c95a' if k%2 else '#f3b0a0','#6e4020',2.4)+da_(mer(H[k%10]),3.4,'#fff','#6e4020')
ekle('Özdeş düzgün beşgen levhalar, kenarlarından şekildeki gibi yan yana yapıştırılarak kapalı bir halka süs yapılacaktır.',ic,
 'Halkayı tamamlamak için toplam kaç levha gerekir?',[8,9,10,12,15],'C','İçte kalan çokgenin iç açısı 360° − 2 · 108° = 144° → n = 10',es(360/(180-(360-2*108))))

# ===== 30 sahne (senaryo) =====
a=40;P=reg(6,a);dp=[];ic=''
for i in range(6):
    p,q=P[i-1],P[i];n_=yon((0,0),ara(p,q,.5),a)
    p2,q2=(p[0]+n_[0],p[1]+n_[1]),(q[0]+n_[0],q[1]+n_[1]);assert yakin(math.dist(p2,p),a)
    ic+=cok([p,q,q2,p2],AHSAP,AH2,1.8);dp+=[p2,q2]
for i in range(6):ic+=cok([P[i],dp[2*i+1],dp[(2*i+2)%12]],YESIL,'#2e6e45',1.8)
for i in range(12):assert yakin(math.dist(dp[i],dp[i-1]),a)
ic+=cok(P,KREM,AH2,2)+tx(0,P[0][1]-11,'2 m',KOY,11.5)
al=alan(dp)*(2/a)**2;assert yakin(al,24+12*math.sqrt(3))
ekle('Kenarı 2 m olan düzgün altıgen sahnenin her kenarına kare, karelerin arasına da üçgen platformlar eklenmiştir.',ic,
 'Oluşan sahnenin toplam alanı kaç m²’dir?',['12 + 12√3','18 + 6√3','24 + 6√3','24 + 12√3','24 + 18√3'],'D','6√3 + 6 · 4 + 6 · √3 = 24 + 12√3',st('24 + %d√3'%round((al-24)/math.sqrt(3))))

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
    k_=min(1,326/w,160/h)
    z=list(SORU[i]);z[1]=z[1].replace('class="sk" data-n="0"',f'viewBox="{x:.1f} {y:.1f} {w:.1f} {h:.1f}" width="{w*k_:.1f}" height="{h*k_:.1f}"');SORU[i]=tuple(z)
    if m['sorun']:print('soru',i+1,m['sorun'])
    if '-v' in sys.argv:print('soru',i+1,'w=%.0f h=%.0f k=%.2f'%(w,h,k_))
print(Counter(z[4] for z in SORU),''.join(z[4] for z in SORU))
KIRLAR=(22,27)
H=test_sayfa('Çokgenler','tyt-cokgenler-yeni-nesil-test',
 'Köşegen sayısı • İç ve dış açılar • Düzgün çokgen • Beşgen ve sekizgen • Düzgün altıgen • Yan yana çokgenler',SORU,kir=KIRLAR)
H=re.sub(r'<div class="siklar">((?:<div class="sik"><b>\w\)</b> (?:(?!</div>).){8,}</div>){5})',r'<div class="siklar uzun">\1',H)
parca=H.split('<div class="soru">');assert 'siklar uzun' not in parca[16]
parca[16]=parca[16].replace('class="siklar"','class="siklar uzun"');H='<div class="soru">'.join(parca)
H=H.replace('</style></head>','.siklar.uzun{grid-template-columns:repeat(3,1fr);font-size:11.6px}.sik{white-space:nowrap}</style></head>')
open(os.path.join(D,'test.html'),'w',encoding='utf-8').write(H)
