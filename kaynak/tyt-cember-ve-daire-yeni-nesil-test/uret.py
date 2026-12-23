"""Çember ve Daire yeni nesil test üreticisi. Kullanım: python3 uret.py [-v]  ->  test.html
Her cevap şekildeki koordinatlardan hesaplanır ve şıklarla sayısal olarak karşılaştırılır; yazı çakışmaları olc.js ile ölçülür."""
import os,sys,math,re,json,subprocess,tempfile
from collections import Counter
D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(D,'..','geo-akis'))
from sekil import *

S=math.sqrt;dist=math.dist;PI=math.pi;O=(0,0)
NOTR,BOYA='#eef1f4','#c9d0d8'
# ---------- geometri ----------
def pt(R,a,m=O):
    "a: derece, saat yonunun tersine"
    return (m[0]+R*math.cos(math.radians(a)),m[1]-R*math.sin(math.radians(a)))
def derece(v,p,q):
    a=(p[0]-v[0],p[1]-v[1]);b=(q[0]-v[0],q[1]-v[1])
    return math.degrees(math.acos(max(-1,min(1,(a[0]*b[0]+a[1]*b[1])/math.hypot(*a)/math.hypot(*b)))))
def yon(v,p,d):
    L=dist(v,p);return (v[0]+(p[0]-v[0])/L*d,v[1]+(p[1]-v[1])/L*d)
def kesisim(a,b,c_,d):
    x1,y1=a;x2,y2=b;x3,y3=c_;x4,y4=d;den=(x1-x2)*(y3-y4)-(y1-y2)*(x3-x4)
    t=((x1-x3)*(y3-y4)-(y1-y3)*(x3-x4))/den;return (x1+t*(x2-x1),y1+t*(y2-y1))
def izd(p,a,b):
    "p'den ab dogrusuna dikme ayagi"
    dx,dy=b[0]-a[0],b[1]-a[1];t=((p[0]-a[0])*dx+(p[1]-a[1])*dy)/(dx*dx+dy*dy);return (a[0]+t*dx,a[1]+t*dy)
def cevrel(a,b,c_):
    d=2*(a[0]*(b[1]-c_[1])+b[0]*(c_[1]-a[1])+c_[0]*(a[1]-b[1]))
    f=lambda p:p[0]**2+p[1]**2
    m=((f(a)*(b[1]-c_[1])+f(b)*(c_[1]-a[1])+f(c_)*(a[1]-b[1]))/d,(f(a)*(c_[0]-b[0])+f(b)*(a[0]-c_[0])+f(c_)*(b[0]-a[0]))/d)
    return m,dist(m,a)
def alan(P):return abs(sum(P[i-1][0]*P[i][1]-P[i][0]*P[i-1][1] for i in range(len(P))))/2
def yakin(a,b):return abs(a-b)<1e-6
def cemberde(R,*ps,m=O):
    for p in ps:assert yakin(dist(p,m),R),(dist(p,m),R)
def teget_mi(a,b,R,m=O):assert yakin(dist(m,izd(m,a,b)),R),(dist(m,izd(m,a,b)),R)
# ---------- cizim ----------
def cem(R,m=O,f='none',k=Y,w=2.2,d=''):return f'<circle cx="{m[0]:.1f}" cy="{m[1]:.1f}" r="{R:.1f}" fill="{f}" stroke="{k}" stroke-width="{w}"{f" stroke-dasharray=\"{d}\"" if d else ""}/>'
def yol(d,f='none',k=KOY,w=2,dash=''):return f'<path d="{d}" fill="{f}" stroke="{k}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"{f" stroke-dasharray=\"{dash}\"" if dash else ""}/>'
def p_(p):return f'{p[0]:.1f} {p[1]:.1f}'
def yayd(R,a0,a1,m=O):return f'M{p_(pt(R,a0,m))} A{R:.1f} {R:.1f} 0 {int((a1-a0)%360>180)} 0 {p_(pt(R,a1,m))}'
def yayc(R,a0,a1,k=KOY,w=4.5,m=O):return yol(yayd(R,a0,a1,m),k=k,w=w)
def dilim(R,a0,a1,f,k='none',w=0,m=O):return yol(yayd(R,a0,a1,m)+f' L{p_(m)} Z',f,k,w)
def yay(v,p,q,r=14,s='',d=None,z=11):
    "notr aci yayi; yazi aciortay uzerinde d uzakta"
    a=math.atan2(p[1]-v[1],p[0]-v[0]);b=math.atan2(q[1]-v[1],q[0]-v[0])
    sw=1 if (b-a+PI)%(2*PI)-PI>0 else 0
    P=(v[0]+r*math.cos(a),v[1]+r*math.sin(a));Q=(v[0]+r*math.cos(b),v[1]+r*math.sin(b))
    o=(f'<path d="M{p_(v)} L{p_(P)} A{r} {r} 0 0 {sw} {p_(Q)} Z" fill="#888" fill-opacity=".16"/>'
       f'<path d="M{p_(P)} A{r} {r} 0 0 {sw} {p_(Q)}" fill="none" stroke="#444" stroke-width="1.3"/>')
    if s:
        x=math.cos(a)+math.cos(b);y=math.sin(a)+math.sin(b);L=math.hypot(x,y);e=d or r+15
        o+=tx(v[0]+x/L*e,v[1]+y/L*e,s,KOY,z)
    return o
def yz(p,s,z=11.5,f='Sans'):return tx(p[0],p[1],s,KOY,z,f)
def dy(p,dx,dy_):return (p[0]+dx,p[1]+dy_)
def harf(p,s):return ko(p,s)
def hf(p,s,a,d=11):return ko(pt(d,a,p),s)
def hr(p,s,m=O,d=11):
    "harf, m'den disari dogru"
    return ko(yon(p,m,-d),s)
def mrk(a=None,s='O',m=O,d=11):
    return nk(m)+(ko(pt(d,a,m),s) if a is not None else '')
def yn(p,q,s,d,t=.5,z=11.5):
    "p->q uzerinde t noktasinda, gidis yonunun soluna d (eksi: sagina)"
    m=ara(p,q,t);L=dist(p,q);return tx(m[0]+(q[1]-p[1])/L*d,m[1]-(q[0]-p[0])/L*d,s,KOY,z)
def kes_(p,q):return ln(p,q,'#555',1.5,'5 3')
def vida(p,r=3.4):return f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="{r}" fill="#e9e9e9" stroke="#333" stroke-width="1.3"/>'
def sv(ic):return f'<svg class="sk" data-n="0" xmlns="http://www.w3.org/2000/svg">{ic}</svg>'

SORU=[];SENARYO=[]
def deger(s):
    "sik metnini sayiya cevirir: '12π + 12√3', '54 − 9π', '81°'"
    e=s.replace('°','').replace('−','-').replace(',','.')
    e=re.sub(r'√(\d+)',r'*S(\1)',e).replace('π','*PI')
    e=re.sub(r'(^|[-+ (])\*',r'\1',e)
    return eval(e,{'S':S,'PI':PI})
def ekle(metin,ic,soru_,sik,dogru,cozum,v,senaryo=False):
    n=len(SORU)+1
    assert len(sik)==5 and len({round(deger(s),6) for s in sik})==5,n
    d=[h for h,o in zip('ABCDE',sik) if yakin(deger(o),v)]
    assert d==[dogru],(n,d,dogru,v)
    SORU.append((metin,sv(ic),soru_,sik,dogru,cozum))
    if senaryo:SENARYO.append(n)

# ===== 1 taban acisindan cevre aci =====
R=70;A,B,C=pt(R,215),pt(R,325),pt(R,100)
assert yakin(derece(A,O,B),35);x=derece(C,A,B);cemberde(R,A,B,C)
ic=cem(R,f=NOTR)+ln(O,A,Y,1.7)+ln(O,B,Y,1.7)+ln(A,B,Y,1.7)+ln(C,A,Y,1.7)+ln(C,B,Y,1.7)+yay(A,O,B,22,'35°',40,11)+yay(C,A,B,22,'x',36,13)+mrk(20)+hr(A,'A')+hr(B,'B')+hr(C,'C')
ekle('O merkezli çemberde A, B, C noktaları çember üzerindedir.',ic,'m(ACB) = x kaç derecedir?',
 ['35°','55°','70°','90°','110°'],'B','|OA| = |OB| → m(AOB) = 180° − 2 · 35° = 110° → x = 110° / 2 = 55°',x)

# ===== 2 noktadan gecen en kisa kiris =====
u=3.4;R=25*u;d=7*u;P=pt(d,0);T=pt(R,128)
kk=2*S(R*R-dist(O,P)**2)/u
ic=cem(R,f=NOTR)+ln(O,P,KOY,2)+ln(O,T,Y,1.6)+nk(P)+mrk(225)+harf(dy(P,11,0),'P')+yn(O,P,'7',-11)+yn(O,T,'25',13,.55)
ekle('Yarıçapı 25 birim olan O merkezli çemberin içindeki P noktası için |OP| = 7 birimdir.',ic,'P’den geçen en kısa kiriş kaç birimdir?',
 ['36','40','48','49','50'],'C','En kısa kiriş [OP]’ye diktir: 2 · √(25² − 7²) = 2 · 24 = 48',kk)

# ===== 3 saat (senaryo) =====
R=76;uc=pt(R,-30);dak=20
assert yakin(derece(O,pt(R,90),uc),dak*6)
ic=cem(R+12,f='#fff',k='#555',w=4)+''.join(ln(pt(R+9,30*i),pt(R+(3 if i%3 else 0),30*i),'#555',2) for i in range(12))
ic+=yz(pt(R-12,90),'12',12)+yz(pt(R-13,0),'3',12)+yz(pt(R-12,270),'6',12)+yz(pt(R-13,180),'9',12)
ic+=kes_(O,pt(R-22,90))+ln(O,uc,'#2f5f8a',4)+nk(O,uc)+yn(O,uc,'12 cm',-18,.5)
ekle('Bir duvar saatinin 12 cm’lik yelkovanı, tam 12’yi gösterirken harekete başlayıp 20 dakika ilerliyor.',ic,
 'Yelkovanın ucu kaç cm yol alır?',['8π','10π','12π','24π','48π'],'A','20 dakika = 120° → 2π · 12 · 120 / 360 = 8π',2*PI*12*derece(O,pt(R,90),uc)/360,True)

# ===== 4 iki teget, aci =====
R=55;al=52;P=(-R/math.sin(math.radians(al/2)),0);A,B=pt(R,90+al/2),pt(R,270-al/2)
assert yakin(derece(P,A,B),al) and yakin(derece(A,O,P),90) and yakin(derece(B,O,P),90)
x=derece(A,O,B)
ic=cem(R,f=NOTR)+ln(P,A,KOY,2)+ln(P,B,KOY,2)+ln(A,B,Y,1.7)+ln(O,A,Y,1.7)+yay(P,A,B,20,'52°',38)+yay(A,O,B,19,'x',31,13)+mrk(0)+hr(A,'A')+hr(B,'B')+hf(P,'P',180)
ekle('P noktasından O merkezli çembere A ve B’de teğet olan iki doğru parçası çizilmiştir.',ic,'m(OAB) = x kaç derecedir?',
 ['26°','32°','38°','52°','64°'],'A','|PA| = |PB| → m(PAB) = 64° → x = 90° − 64° = 26°',x)

# ===== 5 ayni yayi goren acilar =====
R=82;A,B,C,Dd=[pt(R,a) for a in(140,240,334,72)];E=kesisim(A,C,B,Dd)
assert yakin(derece(B,A,Dd),34) and yakin(derece(Dd,B,C),47)
x=derece(E,A,Dd)
ic=cem(R,f=NOTR)+cok([A,B,Dd],'none',Y,1.6)+ln(Dd,C,Y,1.6)+ln(A,C,Y,1.6)+yay(B,A,Dd,22,'34°',53)+yay(Dd,B,C,22,'47°',37)+yay(E,A,Dd,12,'x',23,13)+hr(A,'A')+hr(B,'B')+hr(C,'C')+hr(Dd,'D')+harf(dy(E,3,14),'E')
ekle('Çember üzerindeki A, B, C, D noktaları şekildeki gibi birleştirilmiştir. [AC] ve [BD], E’de kesişiyor.',ic,'m(AED) = x kaç derecedir?',
 ['34°','47°','68°','73°','81°'],'E','m(BAC) = m(BDC) = 47° → x = 34° + 47° = 81°',x)

# ===== 6 pizza (senaryo) =====
R=78;u=R/16
ic=cem(R+9,f='#c9d0d8',k='#8d939b',w=1.5)+''.join(dilim(R,45*i,45*i+45,'#e9b45f','#8a5a22',2)+dilim(R-9,45*i+2,45*i+43,'#f7d774') for i in range(8) if i not in(0,1,2))
for i in(3,4,5,6,7):
    for k_,a in((.45,14),(.68,31)):
        ic+=f'<circle cx="{pt(R*k_,45*i+a)[0]:.1f}" cy="{pt(R*k_,45*i+a)[1]:.1f}" r="6" fill="#c2463a"/>'
ic+=dim((-R,R+18),(R,R+18),'32 cm',-11)
ekle('Çapı 32 cm olan pizza 8 eş dilime ayrılmış ve dilimlerin 3’ü yenmiştir.',ic,'Yenen dilimlerin üst yüzünün toplam alanı kaç cm²’dir?',
 ['12π','48π','64π','96π','384π'],'D','3 · π · 16² / 8 = 96π',3*PI*(R/u)**2/8,True)

# ===== 7 dik acinin kollarina teget =====
u=11;r=10*u;M_=(r,-r);K=(4*u,-2*u);cemberde(r,K,m=M_)
for q in((0,-r),(r,0)):assert yakin(dist(M_,q),r)
Xu,Yu=(2*r+14,0),(0,-2*r-14)
ic=cem(r,M_,NOTR)+ln((0,0),Xu,KOY,2)+ln((0,0),Yu,KOY,2)+da((0,0),Xu,Yu,8)+mrk(45,'O',M_)
ic+=ln(K,(0,K[1]),Y,1.3,'4 3')+ln(K,(K[0],0),Y,1.3,'4 3')+nk(K)+harf(dy(K,9,-9),'K')+yz((1.2*u,K[1]-8),'4')+yz((K[0]-7,-u+1),'2')
ic+=hf((0,0),'P',225)+hf(Xu,'X',0)+hf(Yu,'Y',90)
ekle('O merkezli çember [PX ve [PY ışınlarına teğettir; [PX ⊥ [PY’dir. Çember üzerindeki K noktasının [PY’ye uzaklığı 4, [PX’e uzaklığı 2 birimdir.',ic,
 'Yarıçap 4’ten büyük olduğuna göre yarıçap kaç birimdir?',['8','10','12','13','15'],'B','(r − 4)² + (r − 2)² = r² → r² − 12r + 20 = 0 → r = 10',dist(M_,K)/u)

# ===== 8 capi goren aci =====
u=9;R=8.5*u;A,B=(-R,0),(R,0);cx=-R+64/17*u;C=(cx,-S(R*R-cx*cx))
cemberde(R,C);assert yakin(dist(A,C)/u,8) and yakin(derece(C,A,B),90)
ic=cem(R,f=NOTR)+cok([A,B,C],'none',Y,1.8)+ln(A,B,Y,1.8)+mrk(270)+hf(A,'A',180)+hf(B,'B',0)+hr(C,'C')+yn(A,C,'8',-11)+yn(C,B,'x',11,.5,14)+dim((-R,R+15),(R,R+15),'17',-11)
ekle('O merkezli çemberde [AB] çaptır, |AB| = 17 birimdir.',ic,'|BC| = x kaç birimdir?',
 ['9','12','15','16','18'],'C','m(C) = 90° → x² = 17² − 8² → x = 15',dist(B,C)/u)

# ===== 9 kirisler dortgeni dis aci =====
R=78
# m(A)=72: BD yayi 144 derece
A,B,C,Dd=pt(R,110),pt(R,200),pt(R,268),pt(R,344)
assert yakin(derece(A,B,Dd),72)
E=yon(C,B,-56);d_=derece(C,Dd,E);xx=(d_+6)/3;assert yakin(2*xx+20,derece(A,B,Dd))
ic=cem(R,f=NOTR)+cok([A,B,C,Dd],'none',Y,1.8)+ln(C,E,Y,1.8)+yay(A,B,Dd,17,'2x + 20°',54,11.5)+yay(C,Dd,E,17,'3x − 6°',60,11.5)+hr(A,'A')+hr(B,'B')+hf(C,'C',262,13)+hr(Dd,'D')+hf(E,'E',0,11)
ekle('ABCD kirişler dörtgeninde [BC] kenarı E’ye doğru uzatılmıştır.',ic,'m(BAD) kaç derecedir?',
 ['36°','48°','64°','72°','108°'],'D','Dış açı = karşı iç açı: 3x − 6 = 2x + 20 → x = 26 → 72°',derece(A,B,Dd))

# ===== 10 silecek (senaryo) =====
u=4.3;r1,r2=10*u,40*u
a0,a1=30,150;s=a1-a0
boyali=yol(yayd(r2,a0,a1)+f' L{p_(pt(r1,a1))} A{r1} {r1} 0 0 1 {p_(pt(r1,a0))} Z','#cfe6f7','#2f5f8a',1.6)
ic=boyali+kes_(O,pt(r1,a0))+ln(O,pt(r1,a1),'#555',3.5)+ln(pt(r1,a1),pt(r2,a1),'#222',5)+vida(O,5)+yay(O,pt(r1,a0),pt(r1,a1),16,'120°',28)
q=pt(1,a1)
ic+=yn(O,pt(r1,a1),'10 cm',24,.6)+yn(pt(r1,a1),pt(r2,a1),'30 cm',24,.5)
al=PI*(40**2-10**2)*s/360
ekle('Bir araç sileceğinde 10 cm’lik kolun ucuna 30 cm’lik lastik aynı doğrultuda takılmıştır. Silecek 120° dönüyor.',ic,
 'Lastiğin sildiği boyalı alan kaç cm²’dir?',['300π','400π','450π','500π','1500π'],'D','π (40² − 10²) · 120 / 360 = 500π',al,True)

# ===== 11 icteget cember, teget parcalari =====
u=14;B_,C_=(0,0),(14*u,0);ax=(11**2+14**2-9**2)/28;A=(ax*u,-S(11**2-ax**2)*u);Bk,Ck=B_,C_
a,b,c_=dist(Bk,Ck),dist(A,Ck),dist(A,Bk);I=((a*A[0]+b*Bk[0]+c_*Ck[0])/(a+b+c_),(a*A[1]+b*Bk[1]+c_*Ck[1])/(a+b+c_))
r=-I[1];Td,Te,Tf=izd(I,A,Bk),izd(I,Bk,Ck),izd(I,A,Ck);cemberde(r,Td,Te,Tf,m=I)
assert yakin(c_/u,11) and yakin(b/u,9)
ic=cok([A,Bk,Ck],NOTR)+cem(r,I,'#fff',Y,1.8)+nk(Td,Te,Tf)+hf(A,'A',90,12)+hf(Bk,'B',200,12)+hf(Ck,'C',-20,12)+harf(dy(Td,-11,-5),'D')+harf(dy(Te,0,13),'E')+harf(dy(Tf,10,-8),'F')
def kenar_olcu(p,q,s_,g):
    L=dist(p,q);n=((q[1]-p[1])/L*g,-(q[0]-p[0])/L*g);P_,Q_=dy(p,*n),dy(q,*n)
    return ln(p,P_,GR,.9,'3 3')+ln(q,Q_,GR,.9,'3 3')+dim(P_,Q_,s_,12)
ic+=kenar_olcu(Bk,A,'11',30)+kenar_olcu(A,Ck,'9',30)+dim((0,25),(14*u,25),'14',-11)+yn(Td,A,'x',11,.5,14)
ekle('Çember, ABC üçgeninin kenarlarına D, E, F noktalarında teğettir.',ic,'|AD| = x kaç birimdir?',
 ['2','3','4','5','6'],'B','x + (14 − (9 − x)) = 11 → x = 3',dist(A,Td)/u)

# ===== 12 teget - kiris aci =====
R=80;A,B,C=pt(R,270),pt(R,38),pt(R,168);Lf,Rg=(-R-14,R),(R+14,R)
assert yakin(derece(A,Rg,B),64) and yakin(derece(A,Lf,C),51)
x=derece(O,B,C)
ic=cem(R,f=NOTR)+ln(Lf,Rg,KOY,2)+cok([A,B,C],'none',Y,1.7)+ln(O,B,Y,1.7)+ln(O,C,Y,1.7)+yay(A,Rg,B,17,'64°',33)+yay(A,Lf,C,19)+yz((A[0]-34,A[1]-20),'51°',11)+yay(O,B,C,10,'x',17,13)+mrk(270)+harf(dy(A,0,13),'A')+hr(B,'B')+hr(C,'C')
ekle('O merkezli çembere A noktasında bir teğet çizilmiştir.',ic,'m(BOC) = x kaç derecedir?',
 ['65°','115°','120°','128°','130°'],'E','m(BAC) = 180° − (64° + 51°) = 65° → x = 130°',x)

# ===== 13 kosu pisti (senaryo) =====
k=2;L_,d_=90*k,40*k;r=d_/2
pist=f'M0 {-r} H{L_} A{r} {r} 0 0 1 {L_} {r} H0 A{r} {r} 0 0 1 0 {-r} Z'
ic=yol(pist,'#eef1f4','#a3432f',5)+yz((22,0),'40 m')
ic+=kes_((0,-r),(0,r))+kes_((L_,-r),(L_,r))+dim((0,r+20),(L_,r+20),'90 m',-11)
tur=2*90+3*40
ekle('Şekildeki koşu çizgisi, 90 m’lik iki düz parça ile çapı 40 m olan iki yarım çemberden oluşur.',ic,
 'Ece bu koşu çizgisi üzerinde 5 tur koşarsa kaç metre yol alır? (π = 3)',['1500','1650','1800','2100','2400'],'A','Bir tur: 2 · 90 + 3 · 40 = 300 → 5 · 300 = 1500',5*(2*L_/k+3*d_/k),True)

# ===== 14 capa dik kiris =====
u=8;R=10*u;A,B=(-R,0),(R,0);H=(-6*u,0);C,Dd=(-6*u,-8*u),(-6*u,8*u)
cemberde(R,C,Dd);assert yakin(dist(A,H)/u,4) and yakin(dist(H,B)/u,16)
ic=cem(R,f=NOTR)+ln(A,B,KOY,2)+ln(C,Dd,KOY,2)+da(H,B,C,9)+hf(A,'A',180)+hf(B,'B',0)+hr(C,'C')+hr(Dd,'D')+harf(dy(H,-9,11),'H')
ic+=yz((-8*u,-10),'4')+yz((2*u,-10),'16')
ekle('[AB] çaplı çemberde [CD] kirişi [AB]’ye H noktasında diktir.',ic,'|CD| = x kaç birimdir?',
 ['10','12','16','18','20'],'C','|CH| = |HD| ve |CH|² = 4 · 16 → |CH| = 8 → x = 16',dist(C,Dd)/u)

# ===== 15 ortak kiris uzantisindan teget ve kesen =====
u=9;Po=(0,0);C,Dd=(8*u,0),(18*u,0);T=pt(12*u,38)
e=(math.cos(math.radians(-24)),-math.sin(math.radians(-24)));A=(9*u*e[0],9*u*e[1]);B=(16*u*e[0],16*u*e[1])
m1,R1=cevrel(T,C,Dd);m2,R2=cevrel(A,C,Dd);cemberde(R2,B,m=m2);assert yakin(derece(T,m1,Po),90)
ic=cem(R1,m1,'none')+cem(R2,m2,'none')+ln(Po,Dd,KOY,2)+ln(Po,T,KOY,2)+ln(Po,B,KOY,2)+nk(T,A,B,C,Dd)
ic+=hf(Po,'P',180)+hr(T,'T',m1)+harf(dy(C,12,-9),'C')+harf(dy(Dd,-14,-8),'D')+hf(A,'A',232,13)+hr(B,'B',m2)+yn(Po,T,'12',11)+yn(Po,A,'9',-11)+yn(A,B,'x',11,.55,14)
ekle('İki çember C ve D’de kesişiyor. P, C, D doğrusaldır. [PT bir çembere T’de teğettir; [PB diğer çemberi A ve B’de kesiyor.',ic,'|AB| = x kaç birimdir?',
 ['3','4','5','6','7'],'E','|PT|² = |PC| · |PD| = |PA| · |PB| → 12² = 9 · (9 + x) → x = 7',dist(A,B)/u)

# ===== 16 kirik tabak (senaryo) =====
u=12;R=15*u;yh=-12*u;A,B=(-9*u,yh),(9*u,yh);cemberde(R,A,B)
a_=math.degrees(math.atan2(12,9));h_=R-12*u;assert yakin(h_/u,3)
kirik=yayd(R,a_,180-a_)+f' L{p_((-6*u,yh+9))} L{p_((-3*u,yh-3))} L{p_((0,yh+11))} L{p_((3.5*u,yh-2))} L{p_((6*u,yh+8))} Z'
ic=yol(kirik,'#cfe6f7','#2f5f8a',2)+kes_(A,B)+nk(A,B)
ic+=hf(A,'A',180)+hf(B,'B',0)+ln((0,-R),(0,yh),Y,1.5)+da((0,yh),(0,-R),B,7)+dim((-9*u,yh+26),(9*u,yh+26),'18 cm',-12)+yz((21,yh-19),'3 cm')
ekle('Kazıda, daire biçimli bir tabağın parçası bulunuyor. |AB| = 18 cm’dir; [AB]’nin orta noktasından yaya dik uzaklık 3 cm’dir.',ic,
 'Tabağın yarıçapı kaç cm’dir?',['12','15','18','24','30'],'B','r² = 9² + (r − 3)² → r = 15',dist(O,A)/u,True)

# ===== 17 ic aci =====
R=72;A,C,B,Dd=pt(R,132),pt(R,228),pt(R,-27),pt(R,27);E=kesisim(A,B,C,Dd)
assert yakin(derece(E,A,C),75) and yakin(derece(O,A,C),96)
x=derece(O,B,Dd)
ic=cem(R,f=NOTR)+yayc(R,132,228)+yayc(R,-27,27)+ln(A,B,Y,1.7)+ln(C,Dd,Y,1.7)+yay(E,A,C,14,'75°',31)+hr(A,'A')+hr(C,'C')+hr(B,'B')+hr(Dd,'D')+harf(dy(E,0,-15),'E')+yz(pt(R+17,180),'96°')+yz(pt(R+14,0),'x',14)
ekle('[AB] ve [CD] kirişleri E’de kesişiyor. AC yayı 96°’dir.',ic,'BD yayı x kaç derecedir?',
 ['21°','42°','54°','64°','75°'],'C','75° = (96° + x) / 2 → x = 54°',x)

# ===== 18 iki kesen =====
R=78;A,B,C,Dd=pt(R,159),pt(R,47),pt(R,201),pt(R,-47);Po=kesisim(A,B,C,Dd)
assert yakin(derece(Po,B,Dd),26) and yakin(derece(B,A,C),21)
x=derece(C,B,Dd)
ic=cem(R,f=NOTR)+ln(Po,B,Y,1.7)+ln(Po,Dd,Y,1.7)+ln(B,C,Y,1.7)+yay(Po,B,Dd,30,'26°',48)+yay(B,A,C,32,'21°',66)+yay(C,B,Dd,15,'x',27,13)+hf(Po,'P',180)+hf(A,'A',115,12)+hr(B,'B')+hf(C,'C',245,12)+hr(Dd,'D')
ekle('P noktasından çizilen iki kesen çemberi A, B ve C, D noktalarında kesiyor.',ic,'m(BCD) = x kaç derecedir?',
 ['26°','37°','42°','47°','73°'],'D','x, PBC üçgeninin dış açısıdır: x = 26° + 21° = 47°',x)

# ===== 19 uc kutu ip (senaryo) =====
u=9.5;r=4*u;M1,M2,M3=(-r,0),(r,0),(0,-r*S(3));G=[M1,M2,M3]
for i in range(3):assert yakin(dist(G[i],G[i-1]),2*r)
# dis tegetler ve yaylar
ip=(f'M{p_(pt(r,270,M1))} L{p_(pt(r,270,M2))} A{r} {r} 0 0 0 {p_(pt(r,30,M2))} L{p_(pt(r,30,M3))} '
    f'A{r} {r} 0 0 0 {p_(pt(r,150,M3))} L{p_(pt(r,150,M1))} A{r} {r} 0 0 0 {p_(pt(r,270,M1))} Z')
boy_=dist(pt(r,270,M1),pt(r,270,M2))+dist(pt(r,30,M2),pt(r,30,M3))+dist(pt(r,150,M3),pt(r,150,M1))+3*r*math.radians(120)
ic=''.join(cem(r,m,'#dfe3e8','#555',1.8)+cem(r-6,m,'none','#8d939b',1)+nk(m) for m in G)+yol(ip,k='#b5524a',w=3)+ln(M1,pt(r-6,210,M1),Y,1.5)+yz(dy(M1,-3,-13),'4 cm',11)
ekle('Yarıçapı 4 cm olan 3 özdeş konserve kutusu, birbirine değecek biçimde gergin bir iple sarılmıştır (üstten görünüm).',ic,
 'İpin bir tam turunun uzunluğu kaç cm’dir? (Düğüm payı yoktur.)',['12 + 8π','24 + 4π','24 + 8π','24 + 12π','48 + 8π'],'C','3 düz parça 3 · 8 = 24, 3 yay toplam bir çember: 8π',boy_/u,True)

# ===== 20 ikizkenar tegetler yamugu =====
u=12;A,B,C,Dd=(-9*u,0),(9*u,0),(4*u,-12*u),(-4*u,-12*u);M_=(0,-6*u);r=6*u
for p,q in((A,B),(B,C),(C,Dd),(Dd,A)):teget_mi(p,q,r,M_)
ic=cok([A,B,C,Dd],NOTR)+cem(r,M_,'#fff',Y,1.8)+mrk(0,'O',M_)+hf(A,'A',200)+hf(B,'B',-20)+hf(C,'C',40)+hf(Dd,'D',140)+yz((0,-12*u-11),'8')+yz((0,13),'18')
ekle('[AB] // [DC] ve |AD| = |BC| olan ABCD yamuğu, O merkezli çembere teğettir.',ic,'Çemberin sınırladığı dairenin alanı kaçtır?',
 ['25π','36π','49π','64π','144π'],'B','|BC| = (8 + 18) / 2 = 13 → h² = 13² − 5² → h = 12 → r = 6',PI*(dist(M_,izd(M_,B,C))/u)**2)

# ===== 21 dik ucgen icteget =====
u=17;A,B,C=(0,-9*u),(0,0),(12*u,0);r=3*u;I=(r,-r)
for p,q in((A,B),(B,C),(C,A)):teget_mi(p,q,r,I)
al=(alan([A,B,C])-PI*r*r)/u**2
ic=cok([A,B,C],BOYA)+cem(r,I,'#fff',Y,1.8)+da(B,A,C,10)+hf(A,'A',100)+hf(B,'B',220)+hf(C,'C',-20)+yz((-11,-4.5*u),'9')+yz((6*u,13),'12')
ekle('Dik kenarları 9 ve 12 olan ABC üçgeninin içine, üç kenara da teğet bir çember çizilmiştir.',ic,'Boyalı bölgenin alanı kaçtır?',
 ['54 − 9π','54 − 6π','54 − 4π','108 − 9π','108 − 36π'],'A','|AC| = 15, r = (9 + 12 − 15) / 2 = 3 → 54 − 9π',al)

# ===== 22 kulube kopek (senaryo) =====
u=15;K=[(0,0),(6*u,0),(6*u,-4*u),(0,-4*u)];P=(0,0);uc=pt(8*u,230)
assert yakin(dist(P,uc)/u,8)
al=PI*8**2*3/4+PI*(8-6)**2/4+PI*(8-4)**2/4
ic=cok(K,'#e2b67e','#7a4a20',2.4)+yz((3*u,-4*u-11),'6 m')+yz((6*u+18,-2*u),'4 m')+yz((3*u+5,-2*u-12),'kulübe')
ic+=ln(P,uc,'#8a5a33',2,'7 3')+vida(P,4.5)+yn(P,uc,'8 m',-17,.5)
g=uc
ic+=(f'<ellipse cx="{g[0]-7:.1f}" cy="{g[1]+12:.1f}" rx="14" ry="9" fill="#a97c50"/><circle cx="{g[0]:.1f}" cy="{g[1]+2:.1f}" r="8" fill="#a97c50"/>'
     f'<ellipse cx="{g[0]-8:.1f}" cy="{g[1]+2:.1f}" rx="3" ry="7" fill="#6e4a2a"/><ellipse cx="{g[0]+8:.1f}" cy="{g[1]+2:.1f}" rx="3" ry="7" fill="#6e4a2a"/>')
ekle('Dikdörtgen tabanlı kulübenin bir dış köşesine 8 m’lik iple bir köpek bağlanmıştır. Köpek kulübenin içine giremiyor.',ic,
 'Köpeğin dolaşabileceği bölgenin alanı kaç m²’dir?',['36π','48π','49π','52π','53π'],'E','3/4 · 64π + 1/4 · 2²π + 1/4 · 4²π = 53π',al,True)

# ===== 23 yarim cember, uzantilar =====
R=82;A,B,Dd,C=(-R,0),(R,0),pt(R,110),pt(R,66);P=kesisim(A,Dd,B,C)
assert yakin(derece(P,A,B),68)
x=derece(O,C,Dd)
ic=yol(yayd(R,0,180)+' Z',NOTR,Y,2.2)+ln(A,P,Y,1.7)+ln(B,P,Y,1.7)+ln(O,C,Y,1.7)+ln(O,Dd,Y,1.7)+yay(P,A,B,16,'68°',31)+yay(O,C,Dd,22,'x',35,13)+mrk(270)+hf(A,'A',180)+hf(B,'B',0)+hf(C,'C',30,13)+hf(Dd,'D',150,13)+hf(P,'P',90)
ekle('O merkezli, [AB] çaplı yarım çemberde [AD] ve [BC] uzatılınca P noktasında kesişiyor.',ic,'m(COD) = x kaç derecedir?',
 ['44°','56°','58°','62°','68°'],'A','m(A) + m(B) = 112° → AD ve BC yayları toplam 136° → x = 180° − 136° = 44°',x)

# ===== 24 yarim daireden iki kucuk yarim daire =====
u=14;A,C,B=(-6*u,0),(2*u,0),(6*u,0)
def yarim(p,q):
    rr=dist(p,q)/2;return f' A{rr} {rr} 0 0 1 {p_(q)}'
bolge=f'M{p_(A)}'+yarim(A,B)+f' A{2*u} {2*u} 0 0 0 {p_(C)} A{4*u} {4*u} 0 0 0 {p_(A)} Z'
al=PI*(dist(A,B)**2-dist(A,C)**2-dist(C,B)**2)/8/u**2
ic=yol(bolge,BOYA,Y,2)+nk(C)+hf(A,'A',180)+hf(B,'B',0)+harf(dy(C,0,13),'C')+dim((-6*u,24),(2*u,24),'8',-11)+dim((2*u,24),(6*u,24),'4',-11)
ekle('[AB], [AC] ve [CB] çaplı yarım çemberler şekildeki gibi çizilmiştir.',ic,'Boyalı bölgenin alanı kaçtır?',
 ['6π','8π','10π','12π','16π'],'B','π · 6² / 2 − π · 4² / 2 − π · 2² / 2 = 8π',al)

# ===== 25 havuz ve kalas (senaryo) =====
u=9;r,R=6*u,10*u;A,B=(-8*u,-r),(8*u,-r);cemberde(R,A,B);teget_mi(A,B,r)
al=PI*(R*R-r*r)/u**2
ic=cem(R,f='#e6d3b3',k='#7a4a20')+cem(r,f='#bfe0f5',k='#2f5f8a')+yol(f'M-28 8 q7 -7 14 0 t14 0 t14 0 t14 0',k='#2f5f8a',w=1.5)+yz((0,28),'havuz')
ic+=ln(A,B,'#8a5a33',5)+nk(A,B)+hr(A,'A')+hr(B,'B')+yz((0,-r-13),'16 m')
ekle('Daire biçimli havuzun çevresinde aynı merkezli yürüyüş yolu vardır. Uçları yolun dış kenarında olan 16 m’lik düz [AB] kalası havuza teğettir.',ic,
 'Yolun alanı kaç m²’dir?',['16π','28π','36π','48π','64π'],'E','R² − r² = 8² → alan = 64π',al,True)

# ===== 26 iki tomruk (senaryo) =====
u=8.5;r1,r2=4*u,9*u;M1=(0,-r1);M2=(12*u,-r2)
assert yakin(dist(M1,M2),r1+r2)
def tomruk(m,r):return cem(r,m,'#e2b67e','#7a4a20',4)+''.join(cem(r*k_,m,'none','#b9774a',1) for k_ in(.88,))+nk(m)
T1,T2=(0,0),(12*u,0)
ic=yer(-r1-12,12*u+r2+12)+tomruk(M1,r1)+tomruk(M2,r2)+ln(M1,pt(r1,180,M1),Y,1.5)+ln(M2,pt(r2,0,M2),Y,1.5)+yz((-r1-19,-r1),'4 dm',11)+yz((12*u+r2/2,-r2+10),'9 dm',11)+dim((0,17),(12*u,17),'x',-13,14)+kes_(T1,(0,23))+kes_(T2,(12*u,23))
ekle('Yarıçapları 4 dm ve 9 dm olan iki tomruk düz zeminde birbirine değmektedir (yandan görünüm).',ic,
 'Tomrukların zemine değdiği noktalar arası x kaç dm’dir?',['8','9','10','12','13'],'D','Merkezler arası 13, yarıçap farkı 5 → x² = 13² − 5² → x = 12',dist(T1,T2)/u,True)

# ===== 27 karede iki ceyrek cember =====
a=160;A,B,C,Dd=(0,0),(a,0),(a,-a),(0,-a)
mercek=f'M{p_(B)} A{a} {a} 0 0 0 {p_(Dd)} A{a} {a} 0 0 0 {p_(B)} Z'
al=(2*(PI*a*a/4)-a*a)/(a/8)**2
ic=cok([A,B,C,Dd],'#fff')+yol(mercek,BOYA,Y,2)+hf(A,'A',225)+hf(B,'B',-45)+hf(C,'C',45)+hf(Dd,'D',135)+yz((a/2,13),'8')
ekle('Kenarı 8 olan ABCD karesinde A ve C merkezli, 8 yarıçaplı çeyrek çemberler çizilmiştir.',ic,'Boyalı bölgenin alanı kaçtır?',
 ['16π − 16','16π − 32','32π − 64','64 − 16π','64π − 64'],'C','İki çeyrek daire − kare: 2 · 16π − 64',al)

# ===== 28 iki tegete ucuncu teget =====
u=11;Po=(0,0);C0=(9*u,0);cosP=(9**2+10**2-11**2)/(2*9*10);D0=(10*u*cosP,10*u*S(1-cosP**2))
s_=15;rA=S(15*5*6*4)/(15-11)
yarim_=math.acos(cosP)/2;J=pt(15*u/math.cos(yarim_),-math.degrees(yarim_))
rr=dist(J,izd(J,Po,C0));A=izd(J,Po,C0);B=izd(J,Po,D0);E=izd(J,C0,D0)
assert yakin(rr/u,rA);cemberde(rr,A,B,E,m=J);assert yakin(dist(Po,A)/u,15) and yakin(dist(C0,D0)/u,11)
# aciyi yatay eksene simetrik cevir
def dn(p):
    t=-yarim_;return (p[0]*math.cos(t)-p[1]*math.sin(t),p[0]*math.sin(t)+p[1]*math.cos(t))
Q,Cn,Dn,An,Bn,En,Jn=[dn(p) for p in(Po,C0,D0,A,B,E,J)]
ic=cem(rr,Jn,NOTR)+ln(Q,An,KOY,2)+ln(Q,Bn,KOY,2)+ln(Cn,Dn,KOY,2)+nk(An,Bn,En)+hf(Q,'P',180)+hr(An,'A',Jn)+hr(Bn,'B',Jn)+hf(Cn,'C',112,12)+hf(Dn,'D',248,12)+hf(En,'E',0,11)
def dis_(p,q,s,G,d=12,t=.5,z=11.5):
    m=ara(p,q,t);L=dist(p,q);nx,ny=-(q[1]-p[1])/L,(q[0]-p[0])/L
    if nx*(m[0]-G[0])+ny*(m[1]-G[1])<0:nx,ny=-nx,-ny
    return tx(m[0]+nx*d,m[1]+ny*d,s,KOY,z)
def olcu_cd():
    L=dist(Cn,Dn);n=((Dn[1]-Cn[1])/L,-(Dn[0]-Cn[0])/L)
    if (Q[0]-Cn[0])*n[0]+(Q[1]-Cn[1])*n[1]<0:n=(-n[0],-n[1])
    P_,Q_=dy(Cn,n[0]*19,n[1]*19),dy(Dn,n[0]*19,n[1]*19);m=ara(P_,Q_,.5)
    return ln(Cn,P_,GR,.9,'3 3')+ln(Dn,Q_,GR,.9,'3 3')+dim(P_,Q_,'')+tx(m[0]+n[0]*11,m[1]+n[1]*11,'11',KOY,11.5)
ic+=dis_(Q,Cn,'9',Jn)+dis_(Q,Dn,'10',Jn)+olcu_cd()+dis_(Bn,Dn,'x',Jn,z=14)
ekle('[PA, [PB ve [CD] çembere sırasıyla A, B ve E noktalarında teğettir.',ic,'|BD| = x kaç birimdir?',
 ['4','5','6','7','8'],'B','|PA| = |PB| = (9 + 10 + 11) / 2 = 15 → x = 15 − 10 = 5',dist(B,D0)/u)

# ===== 29 yarim daireye teget yamuk =====
u=7.5;r=10*u;A,B=(-r,0),(r,0);Dd,C=(-r,-5*u),(r,-20*u)
teget_mi(Dd,C,r);E=izd(O,Dd,C)
ic=yol(yayd(r,0,180)+' Z',BOYA,Y,2)+ln(A,Dd,KOY,2)+ln(Dd,C,KOY,2)+ln(C,B,KOY,2)+ln(A,B,KOY,2)+da(A,Dd,B,9)+da(B,C,A,9)+nk(E)+mrk(270)+hf(A,'A',180)+hf(B,'B',0)+hf(Dd,'D',135)+hf(C,'C',45)+hr(E,'E')+yz((-r-11,-2.5*u),'5')+yz((r+14,-10*u),'20')
ekle('[AB] çaplı yarım çember [DC]’ye E’de teğettir. [AD] ⊥ [AB] ve [BC] ⊥ [AB]’dir.',ic,'Boyalı yarım dairenin alanı kaçtır?',
 ['50π','75π','100π','150π','200π'],'A','|DC| = 5 + 20 = 25 → |AB|² = 25² − 15² → |AB| = 20 → π · 10² / 2',PI*(dist(O,E)/u)**2/2)

# ===== 30 kayis kasnak (senaryo) =====
u=10.5;r1,r2=8*u,2*u;M1,M2=(0,0),(12*u,0)
T1,T1a=pt(r1,60,M1),pt(r1,300,M1);T2,T2a=pt(r2,60,M2),pt(r2,300,M2)
for p,q in((T1,T2),(T1a,T2a)):teget_mi(p,q,r1,M1);teget_mi(p,q,r2,M2)
kay=(f'M{p_(T1)} L{p_(T2)} A{r2} {r2} 0 0 1 {p_(T2a)} L{p_(T1a)} A{r1} {r1} 0 1 1 {p_(T1)} Z')
uz=(dist(T1,T2)+dist(T1a,T2a))/u+8*math.radians(240)+2*math.radians(120)
ic=''.join(cem(r,m,'#dfe3e8','#555',1.6)+cem(r*.3,m,'none','#8d939b',2)+nk(m) for m,r in((M1,r1),(M2,r2)))+yol(kay,k='#333',w=3.5)
ic+=ln(M1,pt(r1,180,M1),Y,1.5)+yz((-r1*.62,-11),'8 cm')+ln(M2,pt(r2,270,M2),Y,1.5)+yz((12*u+r2+22,4),'2 cm')+kes_(M1,M2)+dim((0,r1+17),(12*u,r1+17),'12 cm',-11)+kes_(M1,(0,r1+22))+kes_(M2,(12*u,r1+22))
ekle('Yarıçapları 8 cm ve 2 cm olan iki kasnağa gergin bir kayış takılmıştır. Kasnak merkezleri arası 12 cm’dir.',ic,
 'Kayışın uzunluğu kaç cm’dir?',['10π + 12√3','12π + 6√3','12π + 12√3','14π + 12√3','20π + 12√3'],'C','Düz parça √(12² − 6²) = 6√3; yaylar 240° ve 120° → 32π/3 + 4π/3 + 12√3',uz,True)

# ---------- sayfa ----------
assert len(SORU)==30 and len(SENARYO)==10,SENARYO
def olc(sorular):
    svgs=[z[1] for z in sorular]
    with tempfile.TemporaryDirectory() as t:
        json.dump(svgs,open(t+'/i.json','w'))
        env=dict(os.environ,NODE_PATH=os.environ.get('NODE_PATH','/opt/node-tools/node_modules'))
        r=subprocess.run(['node',os.path.join(D,'olc.js'),t+'/i.json'],env=env,capture_output=True,text=True,check=True)
    return json.loads(r.stdout)
BOYLAR={7:212,9:215,11:190,12:195,28:215,29:185}
for i,m in enumerate(olc(SORU)):
    x,y,w,h=m['kutu'];x,y,w,h=x-3,y-3,w+6,h+6
    k_=min(1,326/w,BOYLAR.get(i+1,165)/h)
    z=list(SORU[i]);z[1]=z[1].replace('class="sk" data-n="0"',f'viewBox="{x:.1f} {y:.1f} {w:.1f} {h:.1f}" width="{w*k_:.1f}" height="{h*k_:.1f}"');SORU[i]=tuple(z)
    if m['sorun']:print('soru',i+1,m['sorun'])
    if '-v' in sys.argv:print('soru',i+1,'w=%.0f h=%.0f k=%.2f'%(w,h,k_))
print(Counter(z[4] for z in SORU),''.join(z[4] for z in SORU))
KIRLAR=(26,28,30)
H=test_sayfa('Çember ve Daire','tyt-cember-ve-daire-yeni-nesil-test',
 'Kiriş&nbsp;• Merkez ve çevre açı&nbsp;• Teğet&nbsp;• Çemberde uzunluk&nbsp;• Çevre ve yay&nbsp;• Daire alanı',SORU,kir=KIRLAR)
p=H.split('<div class="siklar">')
for i in range(1,len(p)):
    uzun=max(len(o) for o in SORU[i-1][3])>6
    p[i]=('<div class="siklar" style="grid-template-columns:repeat(3,1fr)">' if uzun else '<div class="siklar">')+p[i]
H=p[0]+''.join(p[1:])
H=H.replace('</style></head>','.sik{white-space:nowrap}</style></head>')
open(os.path.join(D,'test.html'),'w',encoding='utf-8').write(H)
