"""Açı–Kenar Bağıntıları yeni nesil test üreticisi. Kullanım: python3 uret.py  ->  test.html
Her sorunun cevabı kaba kuvvetle doğrulanır; SVG çerçeveleri ve yazı çakışmaları olc.js (Playwright) ile ölçülür."""
import os,sys,math,re,json,subprocess,tempfile,itertools
from collections import Counter
D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(D,'..','geo-akis'))
from sekil import *

# ---------- geometri yardımcıları ----------
def var_mi(a,b,c_):return a+b>c_+1e-9 and a+c_>b+1e-9 and b+c_>a+1e-9
def kesis(P,Q,r1,r2,yon=-1):
    "P'ye r1, Q'ya r2 uzaklikta nokta; yon=-1: P solda ise ustte"
    d=math.dist(P,Q);assert var_mi(d,r1,r2),(d,r1,r2)
    a=(r1*r1-r2*r2+d*d)/(2*d);h=math.sqrt(r1*r1-a*a);ex,ey=(Q[0]-P[0])/d,(Q[1]-P[1])/d
    R=(P[0]+a*ex-yon*h*ey,P[1]+a*ey+yon*h*ex)
    assert abs(math.dist(P,R)-r1)<1e-6 and abs(math.dist(Q,R)-r2)<1e-6
    return R
def derece(v,p,q):
    a=math.dist(v,p);b=math.dist(v,q);c_=math.dist(p,q);return math.degrees(math.acos((a*a+b*b-c_*c_)/(2*a*b)))
S_=lambda t:math.sin(math.radians(t))
def yonde(p,ang,L):
    "ang derece, ekranda yukari pozitif"
    return (p[0]+L*math.cos(math.radians(ang)),p[1]-L*math.sin(math.radians(ang)))
def acidan(P,Q,aP,aQ,yon=-1):
    "P ve Q'daki acilari verilen ucgenin ucuncu kosesi"
    L=math.dist(P,Q);k=S_(180-aP-aQ)
    R=kesis(P,Q,L*S_(aQ)/k,L*S_(aP)/k,yon)
    assert abs(derece(P,Q,R)-aP)<1e-6 and abs(derece(Q,P,R)-aQ)<1e-6
    return R
def mer(*p):return (sum(a for a,b in p)/len(p),sum(b for a,b in p)/len(p))
def birim(p,q):
    d=math.dist(p,q);return ((q[0]-p[0])/d,(q[1]-p[1])/d)
def kay(p,u,k):return (p[0]+u[0]*k,p[1]+u[1]*k)

# ---------- çizim yardımcıları ----------
def et(p,q,s,G,d=5,z=12,t=.5,c_=KOY):
    "p-q kenar yazisi, G noktasinin ters tarafinda"
    m=ara(p,q,t);ux,uy=birim(p,q);nx,ny=-uy,ux
    if nx*(m[0]-G[0])+ny*(m[1]-G[1])<0:nx,ny=-nx,-ny
    k=d+abs(nx)*len(s)*z*.32+abs(ny)*z*.42
    return tx(m[0]+nx*k,m[1]+ny*k,s,c_,z)
def hf(p,G,s,d=12):
    u=birim(G,p);return ko(kay(p,u,d),s)
def yay(v,p,q,r=14,s='',d=None,z=11):
    "notr (gri) aci yayi ve yazisi"
    a=math.atan2(p[1]-v[1],p[0]-v[0]);b=math.atan2(q[1]-v[1],q[0]-v[0])
    sw=1 if (b-a+math.pi)%(2*math.pi)-math.pi>0 else 0
    P=(v[0]+r*math.cos(a),v[1]+r*math.sin(a));Q=(v[0]+r*math.cos(b),v[1]+r*math.sin(b))
    o=(f'<path d="M{v[0]:.1f} {v[1]:.1f} L{P[0]:.1f} {P[1]:.1f} A{r} {r} 0 0 {sw} {Q[0]:.1f} {Q[1]:.1f} Z" fill="#888" fill-opacity=".16"/>'
       f'<path d="M{P[0]:.1f} {P[1]:.1f} A{r} {r} 0 0 {sw} {Q[0]:.1f} {Q[1]:.1f}" fill="none" stroke="#444" stroke-width="1.3"/>')
    if s:
        u1=birim(v,p);u2=birim(v,q);x,y=u1[0]+u2[0],u1[1]+u2[1];L=math.hypot(x,y);x,y=x/L,y/L
        yari=math.radians(derece(v,p,q)/2);w=len(s)*z*.62/2
        k=d or max(r+9,(abs(x)*z*.42+abs(y)*w+2+w*abs(y)*0)/math.sin(yari)+abs(x)*w*.5)
        o+=tx(v[0]+x*k,v[1]+y*k,s,KOY,z)
    return o
def nok(p,r=3,f=KOY):return f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="{r}" fill="{f}"/>'
def da_(p,r,f,k='none',w=1.2):return f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="{r}" fill="{f}" stroke="{k}" stroke-width="{w}"/>'
def yol(d,f='none',k=KOY,w=2,dash=''):return f'<path d="{d}" fill="{f}" stroke="{k}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"{f" stroke-dasharray=\"{dash}\"" if dash else ""}/>'
def M(*p):return 'M'+' L'.join('%.1f %.1f'%q for q in p)
def boru(p,q,renk,w=7):return ln(p,q,'#3a3a3a',w+2)+ln(p,q,renk,w)
def vida(p):return da_(p,3.6,'#e9e9e9','#333',1.3)+da_(p,1,'#333')
def zem(a,b,y=0):return ln((a,y),(b,y),'#8a8178',2.2)+''.join(ln((x,y+2),(x-5,y+7),'#b6aea4',1) for x in range(int(a)+8,int(b),14))
def sv(ic):return f'<svg class="sk" data-n="0" xmlns="http://www.w3.org/2000/svg">{ic}</svg>'

SORU=[]
def ekle(metin,ic,soru_,sik,dogru,cozum,test=None):
    "test: sik -> bool (kaba kuvvet); tek dogru sik olmali"
    n=len(SORU)+1
    assert len(sik)==5 and len(set(sik))==5
    d=[h for h,o in zip('ABCDE',sik) if test(o)]
    assert d==[dogru],(n,d,dogru)
    SORU.append((metin,sv(ic),soru_,[str(x) for x in sik],dogru,cozum))
tamlar=lambda f,n=400:[x for x in range(1,n) if f(x)]

# ===== 1 üç çadır =====
def cadir(p,renk,ad):
    x,y=p
    return (cok([(x-19,y+9),(x,y-17),(x+19,y+9)],renk,KOY,1.4)+cok([(x-7,y+9),(x,y-7),(x+7,y+9)],'#4b4038',KOY,1)
            +ln((x-19,y+9),(x-26,y+12),'#555',1)+ln((x+19,y+9),(x+26,y+12),'#555',1)+ko((x,y),ad,0 if ad!='A' else -26,21 if ad!='A' else -4))
B_,C_=(0,0),(152,0);A_=acidan(B_,C_,75,57)
# A tepede, B sol, C sag: A=48
assert abs(derece(A_,B_,C_)-48)<1e-6
def kirp(p,q,k=30):u=birim(p,q);return kay(p,u,k),kay(q,u,-k)
ic=''.join(ln(*kirp(p,q),'#8a8178',1.6,'6 4') for p,q in((A_,B_),(A_,C_),(B_,C_)))
ic+=cadir(A_,'#e8894a','A')+cadir(B_,'#5b95c9','B')+cadir(C_,'#57a873','C')
def cyay(v,p,q,s,r,d):return yay(v,p,q,r,s,d)
ic+=cyay(A_,B_,C_,'48°',17,35)+cyay(B_,A_,C_,'75°',17,34)+cyay(C_,A_,B_,'57°',19,39)
uz={'AB':math.dist(A_,B_),'AC':math.dist(A_,C_),'BC':math.dist(B_,C_)}
dz=lambda o:(lambda k:uz[k[0]]>uz[k[1]]>uz[k[2]])(re.findall(r'\|(\w\w)\|',o))
ekle('Kamp alanına üç çadır kurulmuştur. Çadırların bulunduğu noktalardaki açılar şekilde verilmiştir.',ic,
 'Çadırlar arasındaki uzaklıkların doğru sıralanışı hangisidir?',
 ['|AB| &gt; |AC| &gt; |BC|','|AC| &gt; |AB| &gt; |BC|','|BC| &gt; |AC| &gt; |AB|','|AC| &gt; |BC| &gt; |AB|','|AB| &gt; |BC| &gt; |AC|'],'B',
 '75° &gt; 57° &gt; 48° → |AC| &gt; |AB| &gt; |BC|.',lambda o:dz(o))

# ===== 2 raf desteği =====
u=5.2;K=(40,-18*u);L=(40,0);Mm=(40+24*u,-18*u)
assert abs(math.dist(L,Mm)/u-30)<1e-9 and abs(math.dist(K,L)/u-18)<1e-9
ic=rc(14,K[1]-34,26,18*u+52,'#e5ded4','#9a8f82')+rc(40,K[1]-8,24*u+22,8,'#c98a4b','#8a5a33')
ic+=rc(56,K[1]-30,15,22,'#5b95c9','#2f5f8a')+rc(73,K[1]-26,11,18,'#e8894a','#a05520')+da_((125,K[1]-18),10,'#57a873','#2e6e45')
ic+=boru(K,L,'#8d939b',5)+boru(L,Mm,'#8d939b',5)+boru(K,Mm,'#8d939b',4)+vida(K)+vida(L)+vida(Mm)
G=mer(K,L,Mm)
ic+=ko(K,'K',11,13)+ko(L,'L',12,5)+ko(Mm,'M',6,15)+et(K,L,'18 cm',G,29)+et(L,Mm,'30 cm',G,6)+tx((K[0]+Mm[0])/2,K[1]-19,'',KOY)+dim((K[0],K[1]-42),(Mm[0],Mm[1]-42),'24 cm',9)
ac={'K':derece(K,L,Mm),'L':derece(L,K,Mm),'M':derece(Mm,K,L)}
def az(o):
    k=re.findall(r'm\((\w)',o);return ac[k[0]]>ac[k[1]]>ac[k[2]]
ekle('Duvardaki rafı, kenar uzunlukları verilen KLM üçgeni biçiminde metal bir destek taşımaktadır.',ic,
 'Desteğin iç açılarının doğru sıralanışı hangisidir?',
 ['m(L) &gt; m(K) &gt; m(M)','m(M) &gt; m(L) &gt; m(K)','m(K) &gt; m(M) &gt; m(L)','m(K) &gt; m(L) &gt; m(M)','m(L) &gt; m(M) &gt; m(K)'],'D',
 '30 &gt; 24 &gt; 18 → m(K) &gt; m(L) &gt; m(M).',az)

# ===== 3 vinç (iki kollu) =====
u=13.5;O=(92,-52);Dr=yonde(O,68,9*u);E=kesis(O,Dr,10.6*u,5*u,1) 
if E[0]<Dr[0]:E=kesis(O,Dr,10.6*u,5*u,-1)
assert abs(math.dist(O,Dr)/u-9)<1e-9 and abs(math.dist(Dr,E)/u-5)<1e-9
ic=zem(2,262)+rc(14,-34,104,22,'#e8a21c','#8a5a10',3)+rc(16,-58,36,26,'#f2b83a','#8a5a10',4)+rc(21,-53,22,13,'#bfe0f2','#4a7896')
ic+=''.join(da_((x,-11),11,'#333','#111')+da_((x,-11),4,'#bbb') for x in(34,96))+rc(80,-52,24,18,'#777','#333')+rc(118,-20,8,20,'#666','#333')+rc(112,-4,20,4,'#444')
ic+=boru(O,Dr,'#f2b83a',9)+boru(Dr,E,'#f2b83a',7)+vida(O)+vida(Dr)
ic+=ln(E,(E[0],E[1]+30),'#333',1.4)+yol(f'M{E[0]:.1f} {E[1]+30:.1f} q0 11 -7 8',w=2)+rc(E[0]-17,E[1]+40,30,18,'#b9774a','#6e4020')+vida(E)
ic+=ln(O,E,GR,1.3,'5 4')
G=mer(O,Dr,E)
ic+=et(O,Dr,'9 m',G,8)+et(Dr,E,'5 m',G,8)+et(O,E,'x',G,4,13,.62)
ekle('Vincin 9 m ve 5 m uzunluğundaki iki kolu bir mafsalla bağlıdır. Kollar aynı doğrultuda değildir.',ic,
 'Kolların boştaki uçları arasındaki uzaklık x kaç metre olabilir?',[3,4,11,14,15],'C','9 − 5 &lt; x &lt; 9 + 5 → 4 &lt; x &lt; 14 → 11.',lambda o:var_mi(9,5,o))

# ===== 4 pergel =====
u=8.6;Ig=(60,0);Ka=(60+11*u,0);T=kesis(Ig,Ka,12*u,9*u)
assert abs(math.dist(T,Ig)/u-12)<1e-9 and abs(math.dist(T,Ka)/u-9)<1e-9
u1=birim(T,Ig);u2=birim(T,Ka)
ic=rc(34,1,11*u+54,5,'#f4efe6','#b9ab97')
ic+=boru(T,kay(Ig,u1,-14),'#c3c9d1',7)+ln(kay(Ig,u1,-14),Ig,'#444',2)
ic+=boru(T,kay(Ka,u2,-30),'#c3c9d1',7)
kk=kay(Ka,u2,-30);uc=kay(Ka,u2,-9)
ic+=boru(kay(kk,u2,-8),uc,'#f2b83a',8)+cok([(uc[0]-u2[1]*4,uc[1]+u2[0]*4),Ka,(uc[0]+u2[1]*4,uc[1]-u2[0]*4)],'#e9c79d','#6e4020',1)+nok(kay(Ka,u2,-2),1.8)
ic+=rc(T[0]-4,T[1]-18,8,16,'#666','#333',2)+da_(T,7.5,'#d9dde2','#333',1.5)+da_(T,2,'#333')
G=mer(T,Ig,Ka)
ic+=et(T,Ig,'12 cm',G,8)+et(T,Ka,'9 cm',G,9)+dim((Ig[0],18),(Ka[0],18),'x',-11)
ekle('Pergelin iğneli kolu 12 cm, kalemli kolu 9 cm\'dir. Pergel bu iki kol bir üçgen oluşturacak biçimde açılıyor.',ic,
 'İğne ucu ile kalem ucu arasındaki uzaklık x, aşağıdakilerden hangisi <u>olamaz</u>?',[4,9,15,20,22],'E','12 − 9 &lt; x &lt; 12 + 9 → 3 &lt; x &lt; 21. 22 olamaz.',lambda o:not var_mi(12,9,o))

# ===== 5 köpek =====
u=22;P1=(20,0);P2=(20+9*u,0);Kp=kesis(P1,P2,7*u,5*u,1)  # asagida: kus bakisi
def kazik(p):return da_(p,7,'#c98a4b','#6e4020',2)+da_(p,2,'#6e4020')
def kopek(p,a):
    g=(da_((0,0),0,'none')+f'<ellipse cx="0" cy="0" rx="21" ry="12" fill="#c58a52" stroke="#5a3a1e" stroke-width="1.4"/>'
       +yol('M-20 0 q-12 -2 -14 -12',k='#5a3a1e',w=3.5)+''.join(f'<ellipse cx="{x}" cy="{y}" rx="4.5" ry="3.5" fill="#a86a38" stroke="#5a3a1e"/>' for x in(-12,11) for y in(-12,12))
       +da_((22,0),10,'#c58a52','#5a3a1e',1.4)+''.join(f'<ellipse cx="21" cy="{y}" rx="4" ry="6" fill="#6e4020"/>' for y in(-10,10))+da_((31,0),3,'#333')+ln((12,-9),(12,9),'#d02a2a',3))
    return f'<g transform="translate({p[0]:.1f} {p[1]:.1f}) rotate({a})">{g}</g>'
boy=(Kp[0],Kp[1])
ic=ln(P1,boy,'#b5422c',2.6)+ln(P2,boy,'#b5422c',2.6)+kazik(P1)+kazik(P2)+kopek((Kp[0],Kp[1]+12),-90)
G=mer(P1,P2,Kp)
ic+=et(P1,Kp,'7 m',G,7)+et(P2,Kp,'5 m',G,8)+ln((P1[0],-22),(P2[0],-22),GR,1.2)+ln((P1[0],-26),(P1[0],-18),GR,1.2)+ln((P2[0],-26),(P2[0],-18),GR,1.2)+tx((P1[0]+P2[0])/2,-33,'x',KOY,13)
ekle('Bahçedeki köpek, iki kazığa 7 m ve 5 m\'lik iplerle bağlıdır. İpler gergindir ve aynı doğrultuda değildir (üstten görünüm).',ic,
 'Kazıklar arasındaki uzaklık x, metre olarak <b>en çok</b> hangi tam sayı olabilir?',[10,11,12,13,14],'B','x &lt; 7 + 5 = 12 → en çok 11.',lambda o:o==max(tamlar(lambda x:var_mi(7,5,x))))

# ===== 6 futbol =====
u=12.6;A_,B_=(56,-22),(56+11.5*u,-22);C_=kesis(A_,B_,8*u,13*u)
assert abs(math.dist(A_,C_)/u-8)<1e-9 and abs(math.dist(B_,C_)/u-13)<1e-9
def futbolcu(p,ad,renk):
    return da_(p,11,renk,'#fff',2)+da_(p,4.5,'#e2b08c','#6e4020',1)+f'<text x="{p[0]:.1f}" y="{p[1]+4:.1f}" text-anchor="middle" font-size="1" fill="none">.</text>'
xs=[A_[0],B_[0],C_[0]];ys=[A_[1],B_[1],C_[1]];x0,x1,y0,y1=min(xs)-34,max(xs)+34,min(ys)-30,max(ys)+32
ic=rc(x0,y0,x1-x0,y1-y0,'#d8eecd','#3d7a34',3)+''.join(ln(p,q,'#555',1.6,'6 4') for p,q in((A_,B_),(A_,C_),(B_,C_)))
ic+=futbolcu(A_,'A','#d2752f')+futbolcu(B_,'B','#d2752f')+futbolcu(C_,'C','#d2752f')+da_((A_[0]+17,A_[1]+1),5.5,'#fff','#222',1.5)+da_((A_[0]+17,A_[1]+1),2,'#222')
G=mer(A_,B_,C_)
ic+=hf(A_,G,'A',20)+hf(B_,G,'B',20)+hf(C_,G,'C',20)+et(A_,C_,'8 m',G,6)+et(B_,C_,'13 m',G,6)+et(A_,B_,'x',G,5,13)
ekle('A, B ve C noktalarında duran üç futbolcu paslaşmaktadır. Futbolcular aynı doğru üzerinde değildir.',ic,
 'A\'dan B\'ye verilen pasın uzunluğu x, metre olarak <b>en az</b> hangi tam sayı olabilir?',[6,7,8,9,10],'A','x &gt; 13 − 8 = 5 → en az 6.',lambda o:o==min(tamlar(lambda x:var_mi(8,13,x))))

# ===== 7 gemi - fener =====
u=14.5;F1,F2=(40,-10),(40+13*u,-10);Gm=kesis(F1,F2,11*u,7*u,1)
def fener(p):
    x,y=p
    return (cok([(x-9,y),(x-5,y-34),(x+5,y-34),(x+9,y)],'#f4f1ea',KOY,1.3)+cok([(x-7.6,y-11),(x-6.4,y-21),(x+6.4,y-21),(x+7.6,y-11)],'#d0453a','none',0)
            +rc(x-6,y-43,12,9,'#ffd34d','#8a6a00')+cok([(x-8,y-43),(x,y-51),(x+8,y-43)],'#d0453a',KOY,1.2)+f'<ellipse cx="{x}" cy="{y+1}" rx="17" ry="5" fill="#a89a86" stroke="#6f665e"/>')
def gemi(p):
    x,y=p
    return (cok([(x-27,y-6),(x+29,y-6),(x+19,y+8),(x-19,y+8)],'#2f4f7a',KOY,1.4)+rc(x-13,y-18,24,12,'#f4f1ea',KOY)+rc(x-3,y-27,8,9,'#d0453a',KOY)
            +''.join(da_((x+i,y-12),2.3,'#7fc0e8','#333',.8) for i in(-7,0,6))+yol(f'M{x-32} {y+12} q8 -5 16 0 t16 0 t16 0 t16 0',k='#3b7fb5',w=1.6))
ic=ln(F1,Gm,GR,1.4,'6 4')+ln(F2,Gm,GR,1.4,'6 4')+ln(F1,F2,GR,1.4,'6 4')+fener(F1)+fener(F2)+gemi(Gm)
G=mer(F1,F2,Gm)
ic+=et(F1,Gm,'11 km',G,6)+et(F2,Gm,'7 km',G,7)+tx((F1[0]+F2[0])/2,F1[1]-13,'x',KOY,13)+ko(F1,'A',-22,-20)+ko(F2,'B',22,-20)
ekle('Denizdeki bir gemi, A fenerine 11 km, B fenerine 7 km uzaklıktadır. Gemi ve fenerler aynı doğru üzerinde değildir.',ic,
 'İki fener arasındaki uzaklık x, kilometre olarak kaç farklı tam sayı değeri alabilir?',[9,11,12,13,14],'D','4 &lt; x &lt; 18 → 5, 6, …, 17 → 13 değer.',lambda o:o==len(tamlar(lambda x:var_mi(11,7,x))))

# ===== 8 bahçe kapısı =====
u=1.35;Bb=(50,-22);Cc=(50+80*u,-22);Aa=kesis(Bb,Cc,60*u,103*u)
Dd=(Aa[0]+80*u,Aa[1])
assert abs(math.dist(Aa,Cc)/u-103)<1e-9
ic=zem(12,240)+rc(28,-112,13,112,'#8a5a33','#5a3a1e')+rc(Dd[0]+10,-112,13,112,'#8a5a33','#5a3a1e')
for t in(.2,.4,.6,.8):
    ic+=boru(ara(Aa,Dd,t),ara(Bb,Cc,t),'#e9c79d',8)
ic+=''.join(boru(p,q,'#c98a4b',7) for p,q in((Aa,Dd),(Bb,Cc),(Aa,Bb),(Dd,Cc)))+boru(Aa,Cc,'#c98a4b',6)+''.join(vida(p) for p in(Aa,Bb,Cc,Dd))
ic+=yay(Bb,Aa,Cc,15)
ic+=ko(Aa,'A',7,-13)+ko(Bb,'B',-2,13)+ko(Cc,'C',-4,13)+dim((8,Bb[1]),(8,Aa[1]),'60 cm',23)+dim((Bb[0],18),(Cc[0],18),'80 cm',-11)
m=ara(Aa,Cc,.5)
ic+=ln((m[0],m[1]),(m[0]+22,-124),GR,1)+tx(m[0]+52,-136,'|AC| = 103 cm')
aci=derece(Bb,Aa,Cc)
ekle('Ahşap bahçe kapısına bir çapraz tahta çakılmıştır. Usta, ölçtüğü uzunlukları şekle yazmıştır.',ic,
 'Kapının B köşesindeki ABC açısı için hangisi doğrudur?',['45°\'dir.','Dar açıdır.','Geniş açıdır.','Dik açıdır.','Ölçüsü 60°\'dir.'],'C',
 '103² = 10 609 &gt; 60² + 80² = 10 000 → geniş açı.',lambda o:{'45°\'dir.':abs(aci-45)<1,'Dar açıdır.':aci<90,'Geniş açıdır.':aci>90,'Dik açıdır.':abs(aci-90)<.01,'Ölçüsü 60°\'dir.':abs(aci-60)<1}[o])

# ===== 9 balon =====
Aa,Bb=(30,0),(114,0);P=acidan(Aa,Bb,58,68)
def balon(p):
    x,y=p;sep=y
    return (yol(f'M{x} {y-14} C{x-14} {y-26} {x-36} {y-38} {x-36} {y-58} C{x-36} {y-80} {x-18} {y-90} {x} {y-90} C{x+18} {y-90} {x+36} {y-80} {x+36} {y-58} C{x+36} {y-38} {x+14} {y-26} {x} {y-14} Z','#e8894a',KOY,1.5)
            +yol(f'M{x} {y-14} C{x-14} {y-36} {x-18} {y-70} {x} {y-90} C{x+18} {y-70} {x+14} {y-36} {x} {y-14} Z','#f6d365',KOY,1)+ln((x-5,y-15),(x-6,y-5),KOY,1)+ln((x+5,y-15),(x+6,y-5),KOY,1)+rc(x-8,y-6,16,11,'#a86a30','#5a3a1e',2))
ic=zem(6,160)+ln(Aa,P,AH,2.2)+ln(Bb,P,AH,2.2)+ln((Bb[0],0),(160,0),'#8a8178',2.2)+balon(P)+nok(Aa,4)+nok(Bb,4)+nok(P,3)
ic+=yay(Aa,Bb,P,19,'58°',31)+yay(Bb,(160,0),P,13,'112°',29)
ic+=ko(Aa,'A',-9,13)+ko(Bb,'B',0,15)+ko(P,'P',19,2)
uz={'AB':math.dist(Aa,Bb),'AP':math.dist(Aa,P),'BP':math.dist(Bb,P)}
ekle('Sıcak hava balonu, P noktasından yerdeki A ve B kazıklarına iki gergin iple bağlanmıştır.',ic,
 'Aşağıdaki sıralamalardan hangisi doğrudur?',['|AP| &gt; |BP| &gt; |AB|','|AB| &gt; |AP| &gt; |BP|','|BP| &gt; |AP| &gt; |AB|','|AP| &gt; |AB| &gt; |BP|','|BP| &gt; |AB| &gt; |AP|'],'A',
 'm(ABP) = 68°, m(APB) = 54°. 68° &gt; 58° &gt; 54° → |AP| &gt; |BP| &gt; |AB|.',dz)

# ===== 10 askı =====
u=5.4;Bb=(20,0);Cc=(20+38*u,0);Aa=kesis(Bb,Cc,23*u,23*u)
ic=boru(Aa,Bb,'#c98a4b',7)+boru(Aa,Cc,'#c98a4b',7)+boru(Bb,Cc,'#c98a4b',5)+da_(Aa,5,'#8d939b','#333')
ic+=yol(f'M{Aa[0]} {Aa[1]-4} v-11 q0 -7 8 -9 q10 -5 5 -14 q-8 -9 -17 -1 q-3 4 -2 8',k='#555',w=3.2)
G=mer(Aa,Bb,Cc)
ic+=ko(Aa,'A',-21,-1)+ko(Bb,'B',-12,4)+ko(Cc,'C',12,4)+et(Bb,Cc,'38 cm',G,8)+et(Aa,Bb,'x',G,8,13)+et(Aa,Cc,'x',G,8,13)
ekle('Elbise askısı, eşit kolları x santimetre, alt çubuğu 38 cm olan ikizkenar üçgen biçimindedir.',ic,
 'x tam sayı olduğuna göre askının çevresi <b>en az</b> kaç santimetredir?',[74,75,76,77,78],'E','2x &gt; 38 → x en az 20; 38 + 20 + 20 = 78.',
 lambda o:o==min(38+2*x for x in tamlar(lambda x:var_mi(x,x,38))))

# ===== 11 müzik üçgeni =====
u=9.2;Bb=(30,0);Cc=(30+16*u,0);Aa=kesis(Bb,Cc,11*u,19*u) 
Aa=kesis(Bb,Cc,11*u,19*u)
ub=birim(Bb,Aa);uc=birim(Bb,Cc)
ic=yol(M(kay(Bb,uc,15),Cc,Aa,Bb,kay(Bb,uc,3)) if False else M(kay(Bb,uc,14),Cc,Aa,Bb,kay(Bb,ub,0)),k='#4a5058',w=7)+yol(M(kay(Bb,uc,14),Cc,Aa,Bb),k='#c9d0d8',w=4)
ic+=ln((Aa[0],Aa[1]-4),(Aa[0],Aa[1]-30),'#d0453a',2)+da_((Aa[0],Aa[1]-34),4.5,'none','#d0453a',2)
ic+=boru((Cc[0]-8,-52),(Cc[0]+52,-84),'#c9d0d8',3.4)
G=mer(Aa,Bb,Cc)
ic+=et(Aa,Bb,'11 cm',G,8)+et(Bb,Cc,'16 cm',G,8)+et(Aa,Cc,'x',G,8,13,.3)
ekle('Çelik çubuk bükülerek müzik üçgeni yapılmıştır. İki kenarı 11 cm ve 16 cm, üçüncü kenarı x santimetredir.',ic,
 'x tam sayı olduğuna göre üçgenin çevresi <b>en çok</b> kaç santimetredir?',[52,53,54,55,59],'B','x &lt; 27 → x = 26; 11 + 16 + 26 = 53.',
 lambda o:o==max(27+x for x in tamlar(lambda x:var_mi(11,16,x))))

# ===== 12 çatı penceresi =====
x=35;an={'A':x+50,'B':2*x-5,'C':x-5+0}
x=40;an={'A':2*x-6,'B':x+25,'C':x-19+0}
x=35;an={'A':2*x+5,'B':x+10,'C':2*x-10}
assert sum(an.values())==180 and an=={'A':75,'B':45,'C':60}
Bb,Cc=(20,0),(228,0);Aa=acidan(Bb,Cc,45,60);G=mer(Aa,Bb,Cc)
ins=lambda p,k:ara(p,G,k)
ic=cok([(Aa[0],Aa[1]-36),(Bb[0]-44,20),(Cc[0]+44,20)],'#d9775a','#7a3a22',1.6)+cok([Aa,Bb,Cc],'#cfe6f7','#5a3a1e',5)
ic+=ln(ara(Aa,Bb,.62),ara(Aa,Cc,.62),'#8a5a33',2.4)
ic+=yay(Aa,Bb,Cc,15,'(2x+5)°',46)+yay(Bb,Aa,Cc,19,'(x+10)°',65)+yay(Cc,Aa,Bb,15,'(2x−10)°',60)
ic+=hf(Aa,G,'A',11)+ko(Bb,'B',-4,-11)+ko(Cc,'C',13,-11)
uz={'AB':math.dist(Aa,Bb),'AC':math.dist(Aa,Cc),'BC':math.dist(Bb,Cc)}
ekle('Çatıdaki üçgen pencerenin iç açıları x cinsinden verilmiştir.',ic,
 'Pencerenin kenarlarının doğru sıralanışı hangisidir?',['|AB| &gt; |BC| &gt; |AC|','|AC| &gt; |AB| &gt; |BC|','|BC| &gt; |AC| &gt; |AB|','|BC| &gt; |AB| &gt; |AC|','|AB| &gt; |AC| &gt; |BC|'],'D',
 '5x + 5 = 180 → x = 35; A = 75°, B = 45°, C = 60° → |BC| &gt; |AB| &gt; |AC|.',dz)

# ===== 13 köprü =====
def iki(a1,a2,a3,c1,c2,c3,L):
    "ABD: A,ABD,ADB ; BCD: C,DBC,BDC ; BD boyu L, egik"
    assert a1+a2+a3==180 and c1+c2+c3==180
    Aa=(0,0);Bb=(100,0);Dd=acidan(Aa,Bb,a1,a2)
    k=L/math.dist(Bb,Dd);Bb=(100*k,0);Dd=(Dd[0]*k,Dd[1]*k)
    C1=kesis(Bb,Dd,L*S_(c3)/S_(c1),L*S_(c2)/S_(c1),1);C2=kesis(Bb,Dd,L*S_(c3)/S_(c1),L*S_(c2)/S_(c1),-1)
    Cc=max((C1,C2),key=lambda p:math.dist(p,Aa))
    for g,h in((derece(Aa,Bb,Dd),a1),(derece(Bb,Aa,Dd),a2),(derece(Cc,Bb,Dd),c1),(derece(Bb,Cc,Dd),c2),(derece(Dd,Bb,Cc),c3)):assert abs(g-h)<1e-6
    return Aa,Bb,Cc,Dd
def uzk(Aa,Bb,Cc,Dd):return {'AB':math.dist(Aa,Bb),'AD':math.dist(Aa,Dd),'BD':math.dist(Bb,Dd),'BC':math.dist(Bb,Cc),'CD':math.dist(Cc,Dd)}
Aa,Bb,Cc,Dd=iki(64,56,60,58,50,72,148)
uz=uzk(Aa,Bb,Cc,Dd);assert max(uz,key=uz.get)=='BC'
xs=[p[0] for p in(Aa,Bb,Cc,Dd)];xa,xb=min(xs)-26,max(xs)+26
ys=max(p[1] for p in(Aa,Bb,Cc,Dd))
ic=yol(f'M{xa} {ys+46} q10 -6 20 0 '+'t20 0 '*int((xb-xa)/20-1),k='#3b7fb5',w=1.8)
ic+=''.join(rc(p[0]-9,p[1]+19,18,ys+27-p[1],'#c9bfb0','#8a8178') for p in(Aa,Bb))
P4=dict(A=Aa,B=Bb,C=Cc,D=Dd)
ic+=''.join(boru(P4[k[0]],P4[k[1]],'#b9694a',6) for k in uz)+''.join(vida(p) for p in P4.values())
ic+=yay(Aa,Bb,Dd,16,'64°',34)+yay(Bb,Aa,Dd,18,'56°',37)+yay(Dd,Aa,Bb,17,'60°',35)+yay(Cc,Bb,Dd,16,'58°',35)+yay(Bb,Cc,Dd,26,'50°',44)+yay(Dd,Bb,Cc,14,'72°',31)
G=mer(Aa,Bb,Cc,Dd)
ic+=''.join(hf(p,G,k,14) for k,p in P4.items())
ekle('Demir köprünün bir bölümü, BD kirişini ortak kullanan iki üçgenden oluşmaktadır.',ic,
 'Buna göre en uzun kiriş hangisidir?',['[AB]','[AD]','[BD]','[BC]','[CD]'],'D',
 'ABD\'de en uzun BD (64°). BCD\'de m(BDC) = 72° &gt; 58° → BC &gt; BD. En uzun BC.',lambda o:o.strip('[]')==max(uz,key=uz.get))

# ===== 14 trafo =====
def topl_aralik(a,b,c_,adim=240):
    Bb,Cc=(0,0),(a,0);Aa=kesis(Bb,Cc,c_,b);mn,mx=1e9,0;r=[]
    for i in range(1,adim):
        for j in range(1,adim-i):
            p=(Aa[0]*i/adim+Cc[0]*j/adim,Aa[1]*i/adim)
            r.append(math.dist(p,Aa)+math.dist(p,Bb)+math.dist(p,Cc))
    return min(r),max(r)
def ev(p,renk):
    x,y=p
    return rc(x-13,y-8,26,18,'#f3e3c8','#5a3a1e')+cok([(x-17,y-8),(x,y-23),(x+17,y-8)],renk,KOY,1.3)+rc(x-4,y-1,8,11,'#8a5a33','#5a3a1e')
u=2.7;Bb=(30,0);Cc=(30+90*u,0);Aa=kesis(Bb,Cc,60*u,70*u)
Pp=(Aa[0]*.36+Bb[0]*.27+Cc[0]*.37,Aa[1]*.36)
mn,mx=topl_aralik(90,70,60);assert mn<140<mx
ic=''.join(ln(Pp,q,'#333',1.8) for q in(Aa,Bb,Cc))+''.join(ln(p,q,GR,1.2,'5 4') for p,q in((Aa,Bb),(Aa,Cc),(Bb,Cc)))
ic+=ev(Aa,'#d0453a')+ev(Bb,'#5b95c9')+ev(Cc,'#57a873')
ic+=rc(Pp[0]-11,Pp[1]-10,22,20,'#9aa1a9','#333',3)+yol(f'M{Pp[0]+2} {Pp[1]-7} l-6 8 h5 l-3 7 l8 -10 h-5 z','#ffd34d','#7a5a00',.8)
G=mer(Aa,Bb,Cc)
ic+=ko(Aa,'A',-25,-6)+ko(Bb,'B',-25,5)+ko(Cc,'C',25,5)+et(Aa,Bb,'60 m',G,5,t=.55)+et(Aa,Cc,'70 m',G,6,t=.45)+et(Bb,Cc,'90 m',G,12)
ekle('A, B, C evlerinin ortasındaki trafodan her eve düz bir kablo çekilmiştir. Trafo, ABC üçgeninin içindedir.',ic,
 'Üç kablonun toplam uzunluğu kaç metre olabilir?',[90,105,140,225,250],'C','Çevre/2 = 110 &lt; toplam &lt; çevre = 220 → 140.',lambda o:mn<o<mx)

# ===== 15 parkur =====
Aa,Bb,Cc,Dd=iki(75,65,40,45,75,60,128)
uz=uzk(Aa,Bb,Cc,Dd);assert min(uz,key=uz.get)=='AB' and uz['BD']==min(uz['BD'],uz['BC'],uz['CD'])
P4=dict(A=Aa,B=Bb,C=Cc,D=Dd);G=mer(*P4.values())
ic=''.join(ln(P4[k[0]],P4[k[1]],'#b98d56',11) for k in uz)+''.join(ln(P4[k[0]],P4[k[1]],'#f0dcb8',8) for k in uz)
ic+=''.join(da_(p,10,'#fff','#2e6e45',2.4) for p in P4.values())+''.join(tx(p[0],p[1],k,KOY,11,'Serif') for k,p in P4.items())
ic+=yay(Aa,Bb,Dd,24,'75°',37)+yay(Bb,Aa,Dd,22,'65°',36)+yay(Cc,Bb,Dd,24,'45°',46)+yay(Bb,Cc,Dd,24,'75°',37)
def agacU(p,r=11):return rc(p[0]-2,p[1],4,r+3,'#8a5a33')+da_(p,r,'#57a873','#2e6e45')
ic+=agacU((Aa[0]-22,Dd[1]+12))+agacU((Cc[0]+24,Dd[1]+30),9)+agacU((Cc[0]-4,max(Aa[1],Bb[1])+4),10)
ekle('Parkta A, B, C, D noktalarını birleştiren beş düz yürüyüş yolu vardır.',ic,
 'Buna göre en kısa yol hangisidir?',['[AB]','[BC]','[CD]','[AD]','[BD]'],'A',
 'ABD: m(ADB) = 40° → AB en kısa, AB &lt; BD. BCD: en küçük açı 45° → BD en kısa. Sonuç: AB.',lambda o:o.strip('[]')==min(uz,key=uz.get))

# ===== 16 robot kol =====
u=1.7;O=(52,-26);E=yonde(O,62,70*u);U_=yonde(E,-20,45*u)
x_=math.dist(O,U_)/u
ic=zem(4,246)+rc(30,-12,44,12,'#555','#222',2)+rc(40,-28,24,16,'#8d939b','#333',3)
ic+=boru(O,E,'#e8a21c',13)+boru(E,U_,'#e8a21c',10)+vida(O)+vida(E)
a_=birim(E,U_);nx_=(-a_[1],a_[0]);b0=kay(U_,a_,6)
ic+=ln(U_,b0,'#444',7)+yol(M(kay(kay(b0,nx_,9),a_,11),kay(b0,nx_,8),kay(b0,nx_,-8),kay(kay(b0,nx_,-9),a_,11)),k='#444',w=3.4)+vida(U_)
ic+=ln(O,U_,GR,1.3,'5 4')
G=mer(O,E,U_)
ic+=et(O,E,'70 cm',G,13)+et(E,U_,'45 cm',G,9)+et(O,U_,'x',G,4,13)+ko(O,'O',-18,-14)+ko(U_,'T',2,22)
ekle('Robot kolun 70 cm ve 45 cm\'lik parçaları tamamen açılıp (aynı doğrultu) tamamen üst üste katlanabiliyor.',ic,
 'O ile uç noktası T arasındaki x uzaklığı kaç farklı tam sayı (cm) olabilir?',[45,51,89,90,91],'E','Uçlar dâhil: 25 ≤ x ≤ 115 → 115 − 25 + 1 = 91.',
 lambda o:o==len([x for x in range(1,300) if abs(70-45)<=x<=70+45]))

# ===== 17 asma köprü =====
u=12;Mn=(70,0);Uc=yonde(Mn,28,6*u);Tp=(70,-10*u)
ic=rc(4,0,66,30,'#c9bfb0','#8a8178')+rc(70+6*u+4,0,50,30,'#c9bfb0','#8a8178')+yol('M72 26 q10 -6 20 0 t20 0 t20 0 t20 0',k='#3b7fb5',w=1.8)
ic+=rc(52,-10*u-8,18,10*u+8,'#d8c4a2','#7a6440')+rc(48,-10*u-18,26,10,'#b9694a','#6e4020')+''.join(rc(57,y,8,12,'#7a6440') for y in(-106,-60))
ic+=ln(Tp,Uc,'#444',2,'3 2')+boru(Mn,Uc,'#c98a4b',9)+vida(Mn)+vida(Tp)+vida(Uc)
G=mer(Mn,Uc,Tp)
ic+=et(Mn,Uc,'6 m',G,10)+dim((34,0),(34,-10*u),'10 m',21)+et(Tp,Uc,'(2x − 1) m',G,7)
ekle('Kalkan köprünün 6 m\'lik tahtası, menteşeden 10 m yukarıdaki makaraya zincirle bağlıdır. Tahta yarı açıktır.',ic,
 'x tam sayı olduğuna göre x kaç farklı değer alabilir?',[4,5,6,11,12],'C','4 &lt; 2x − 1 &lt; 16 → 2,5 &lt; x &lt; 8,5 → 3, …, 8 → 6 değer.',
 lambda o:o==len(tamlar(lambda x:var_mi(6,10,2*x-1))))

# ===== 18 uçurtma =====
u=2.35;Bb,Dd=(0,0),(48*u,0);Aa=kesis(Bb,Dd,25*u,40*u);Cc=kesis(Bb,Dd,45*u,70*u,1)
P4=dict(A=Aa,B=Bb,C=Cc,D=Dd);G=mer(Aa,Bb,Cc,Dd)
ic=cok([Aa,Dd,Cc,Bb],'#f6b26b',KOY,2)+cok([Aa,Dd,Bb],'#8ecae6',KOY,2)+boru(Bb,Dd,'#c98a4b',4)
q=(Cc[0]+22,Cc[1]+34)
ic+=yol(f'M{Cc[0]:.1f} {Cc[1]:.1f} q16 8 8 20 t14 14',k='#555',w=1.4)+''.join(cok([(px-7,py-4),(px,py),(px-7,py+4)],'#d0453a','none',0)+cok([(px+7,py-4),(px,py),(px+7,py+4)],'#d0453a','none',0) for px,py in((Cc[0]+9,Cc[1]+17),(q[0],q[1])))
ic+=ko(Aa,'A',0,-11)+ko(Bb,'B',-12,0)+ko(Cc,'C',-11,7)+ko(Dd,'D',12,0)
ic+=et(Aa,Bb,'25 cm',G,5)+et(Aa,Dd,'40 cm',G,5)+et(Cc,Bb,'45 cm',G,5)+et(Cc,Dd,'70 cm',G,5)+tx((Bb[0]+Dd[0])/2,-10,'x',KOY,13)
ort=tamlar(lambda x:var_mi(25,40,x) and var_mi(45,70,x))
ekle('Uçurtmanın BD çıtası, iki üçgen parçanın ortak kenarıdır. Kenar uzunlukları şekilde verilmiştir.',ic,
 'BD çıtasının uzunluğu x, santimetre olarak kaç farklı tam sayı olabilir?',[39,40,49,64,89],'A','15 &lt; x &lt; 65 ve 25 &lt; x &lt; 115 → 25 &lt; x &lt; 65 → 39 değer.',lambda o:o==len(ort))

# ===== 19 sandık =====
u=2.9;H=(160,-30*u*0-66);Kk=(H[0]-30*u,H[1]);
Kk=(H[0]-30*u,H[1]);Lk=yonde(H,180-105,40*u) if False else yonde(H,180-108,40*u)
x_=math.dist(Kk,Lk)/u;assert 50<x_<70
ic=zem(50,224)+rc(H[0]-36*u,H[1],36*u,-H[1],'#c98a4b','#6e4020',3)+''.join(ln((H[0]-36*u+4,y),(H[0]-4,y),'#8a5a33',1.4) for y in(H[1]+22,H[1]+44))
ic+=rc(H[0]-19*u,H[1]+28,16,15,'#d9b23a','#6e4020',2)
ud=birim(H,Lk);nn=(-ud[1],ud[0])
if nn[0]<0:nn=(-nn[0],-nn[1])
ic+=cok([H,kay(H,ud,44*u),kay(kay(H,ud,44*u),nn,13),kay(H,nn,13)],'#b9774a','#6e4020',2)
ic+=ln(Kk,Lk,'#555',2.6,'5 2')+vida(H)+vida(Kk)+vida(Lk)
G=mer(H,Kk,Lk)
ic+=et(H,Kk,'30 cm',G,9)+tx(H[0]+23,(H[1]+Lk[1])/2+6,'',KOY)+et(H,Lk,'40 cm',G,17,t=.55)+et(Kk,Lk,'x',G,6,13)+ko(H,'M',12,13)+ko(Kk,'K',-11,-8)+ko(Lk,'L',-12,-6)
gen=tamlar(lambda x:var_mi(30,40,x) and x*x>2500)
ekle('Sandığın kapağı zincirle tutuluyor: |MK| = 30 cm, |ML| = 40 cm. Kapak, KML açısı geniş açı olacak kadar açılmıştır.',ic,
 'Gergin zincirin uzunluğu x, santimetre olarak kaç farklı tam sayı olabilir?',[15,17,18,19,59],'D','50 &lt; x &lt; 70 → 51, …, 69 → 19 değer.',lambda o:o==len(gen))

# ===== 20 havuz fıskiyesi =====
u=17;Bb=(20,0);Cc=(20+12*u,0);Aa=kesis(Bb,Cc,9*u,11*u);Pp=(Bb[0]+.56*12*u,-2.6*u)
G=mer(Aa,Bb,Cc)
def buyut(k):return [(G[0]+(p[0]-G[0])*k,G[1]+(p[1]-G[1])*k) for p in(Aa,Bb,Cc)]
ic=cok(buyut(1.13),'#d9d0c2','#8a8178',1.6)+cok([Aa,Bb,Cc],'#a9d8f0','#3b7fb5',2)
ic+=ln(Pp,Bb,'#7a4a20',2.2)+ln(Pp,Cc,'#7a4a20',2.2)+da_(Pp,8,'#d9dde2','#333',1.5)
ic+=''.join(yol(f'M{Pp[0]} {Pp[1]-6} q{d/2} -30 {d} -8',k='#2b7fc0',w=1.8) for d in(-18,18))+ln((Pp[0],Pp[1]-6),(Pp[0],Pp[1]-32),'#2b7fc0',1.8)
ic+=vida(Bb)+vida(Cc)+hf(Aa,G,'A',24)+hf(Bb,G,'B',33)+hf(Cc,G,'C',33)+ko(Pp,'P',0,15)
Bz,Az,Cz=buyut(1.13)[1],buyut(1.13)[0],buyut(1.13)[2]
ic+=et(Az,Bz,'9 m',G,6)+et(Az,Cz,'11 m',G,6)+et(Bz,Cz,'12 m',G,6)
ekle('Üçgen süs havuzundaki P fıskiyesi, B ve C köşelerine iki gergin halatla bağlıdır. P, havuzun içindedir.',ic,
 'İki halatın toplam uzunluğu |PB| + |PC|, metre olarak kaç farklı tam sayı olabilir?',[6,7,8,9,10],'B','12 &lt; |PB| + |PC| &lt; 9 + 11 = 20 → 13, …, 19 → 7 değer.',
 lambda o:o==len([s for s in range(1,60) if 12<s<20]))

# ===== 21 çıtalar =====
ci=[30,40,60,80,100];ic=''
for i,l in enumerate(ci):
    y=i*19
    ic+=rc(0,y,l*2.4,11,'#e2b67e','#7a4a20',2)+yol(f'M8 {y+4} q{l*.5} 4 {l} 0 t{l*.9} 1',k='#b8854a',w=.9)+da_((5,y+5.5),1.8,'#6e4020')+tx(l*2.4+8,y+5.5,f'{l} cm',KOY,11.5,a='start')
uc3=[t for t in itertools.combinations(ci,3) if var_mi(*t)]
ekle('Marangozun tezgâhında beş farklı çıta vardır. Üç çıta seçip uçlarını birleştirerek üçgen çerçeve yapacaktır.',ic,
 'Çıtaları kesmeden kaç farklı üçgen çerçeve yapabilir?',[2,3,4,5,6],'E','(30,40,60), (30,60,80), (30,80,100), (40,60,80), (40,80,100), (60,80,100) → 6.',lambda o:o==len(uc3))

# ===== 22 güneşlik =====
u=9.6;Aa=(40,-80);Bb=(40,Aa[1]+8*u);Cc=yonde(Aa,-90+105,12*u)
x_=math.dist(Bb,Cc)/u
assert math.sqrt(208)<x_<20 and abs(derece(Aa,Bb,Cc)-105)<1e-6
ic=rc(-2,-132,42,150,'#e5ded4','#9a8f82')
ua=birim(Aa,Cc);nA=(ua[1],-ua[0])
if nA[1]>0:nA=(-nA[0],-nA[1])
ic+=cok([kay(Aa,nA,4),kay(Cc,nA,4),kay(Cc,nA,13),kay(Aa,nA,13)],'#e8894a','#8a4a20',1.4)
ic+=''.join(yol(f'M{p[0]:.1f} {p[1]:.1f} q0 0 0 0',w=1) for p in[])
ic+=boru(Aa,Cc,'#c9d0d8',5)+boru(Bb,Cc,'#c9d0d8',5)+vida(Aa)+vida(Bb)+vida(Cc)
G=mer(Aa,Bb,Cc)
ic+=et(Aa,Cc,'12 dm',G,16)+et(Bb,Cc,'x',G,7,13)+dim((58,Aa[1]+10),(58,Bb[1]-3),'',0)*0+tx(22,(Aa[1]+Bb[1])/2,'8 dm')+yay(Aa,Bb,Cc,15)+ko(Aa,'A',-14,-5)+ko(Bb,'B',-14,6)+ko(Cc,'C',14,4)
gen=tamlar(lambda x:var_mi(8,12,x) and x*x>208)
ekle('Duvardaki güneşliğin kolu AC = 12 dm, duvardaki bağlantılar arası AB = 8 dm\'dir. BAC açısı geniş açıdır.',ic,
 'Destek çubuğunun |BC| = x uzunluğu, desimetre olarak kaç farklı tam sayı olabilir?',[5,6,7,11,15],'A','x² &gt; 8² + 12² = 208 → x &gt; 14,4; x &lt; 20 → 15, …, 19 → 5 değer.',lambda o:o==len(gen))

# ===== 23 ekskavatör =====
u=12.5;O=(84,-44);Cu=(O[0]+17*u,-18);Tp=kesis(O,Cu,9*u,14*u)
ic=zem(2,322)+rc(8,-24,104,22,'#444','#111',11)+''.join(da_((x,-13),7,'#999','#222') for x in(20,44,68,98))
ic+=rc(16,-52,78,28,'#f2b83a','#8a5a10',4)+rc(20,-80,38,30,'#f2b83a','#8a5a10',4)+rc(26,-75,27,19,'#bfe0f2','#4a7896')
ic+=boru(O,Tp,'#f2b83a',11)+boru(Tp,Cu,'#f2b83a',8)+vida(O)+vida(Tp)
ic+=yol(f'M{Cu[0]-4:.1f} {Cu[1]-4:.1f} l18 4 l-4 18 q-18 3 -28 -9 z','#8d939b','#333',1.6)+vida(Cu)
ic+=ln(O,Cu,GR,1.3,'5 4')
G=mer(O,Tp,Cu)
ic+=et(O,Tp,'9 m',G,10)+et(Tp,Cu,'14 m',G,9)+tx(ara(O,Cu,.55)[0],ara(O,Cu,.55)[1]+14,'x',KOY,13)+ko(O,'A',-9,-17)+ko(Tp,'B',0,-15)+ko(Cu,'C',24,-6)
uzn=tamlar(lambda x:var_mi(9,14,x) and x>14 and x>9)
ekle('Ekskavatörün kolları |AB| = 9 m, |BC| = 14 m\'dir. ABC üçgeninin <b>tek en uzun</b> kenarı [AC]\'dir.',ic,
 '|AC| = x, metre olarak kaç farklı tam sayı olabilir?',[7,8,9,17,22],'B','14 &lt; x &lt; 23 → 15, …, 22 → 8 değer.',lambda o:o==len(uzn))

# ===== 24 bisiklet kadrosu =====
u=1.95;S0=(100,-50);Sd=yonde(S0,103,52*u)  # oturma borusu
x_=52
def bis(x_):
    Bt=(130,-44);Se=yonde(Bt,104,x_*u)
    Hd=kesis(Bt,Se,62*u,56*u,1)
    if Hd[0]<Bt[0]:Hd=kesis(Bt,Se,62*u,56*u,-1)
    Ar=kesis(Bt,Se,42*u,54*u,-1)
    if Ar[0]>Bt[0]:Ar=kesis(Bt,Se,42*u,54*u,1)
    return Bt,Se,Hd,Ar
Bt,Se,Hd,Ar=bis(52)
on=(Hd[0]+32,Ar[1])
def teker(p):return da_(p,35,'none','#333',5)+da_(p,30,'none','#999',1)+''.join(ln(p,yonde(p,a,30),'#bbb',.8) for a in range(10,360,30))+da_(p,4,'#555')
ic=teker(Ar)+teker(on)+boru(Hd,on,'#8d939b',4)
ic+=''.join(boru(p,q,'#2b7fc0',6) for p,q in((Se,Hd),(Bt,Hd),(Se,Ar),(Bt,Ar),(Bt,Se)))
ic+=boru(Se,yonde(Se,104,12),'#444',3)+yol(f'M{yonde(Se,104,14)[0]-14:.1f} {yonde(Se,104,14)[1]-2:.1f} h28 q-4 8 -14 5 z','#333','#111',1)
ic+=yol(M(Hd,yonde(Hd,104,18),(yonde(Hd,104,18)[0]+16,yonde(Hd,104,18)[1])),k='#333',w=4)+da_(Bt,10,'none','#555',3)+ln(Bt,yonde(Bt,-50,17),'#333',3)+vida(Bt)
G1=mer(Bt,Se,Hd);G2=mer(Bt,Se,Ar)
def yz(p,s):return rc(p[0]-len(s)*3.9-3,p[1]-8,len(s)*7.8+6,16,'#fff','#999',3)+tx(p[0],p[1],s,KOY,11)
def disari(p,q,G,k,t=.5):
    m=ara(p,q,t);ux,uy=birim(p,q);nx,ny=-uy,ux
    if nx*(m[0]-G[0])+ny*(m[1]-G[1])<0:nx,ny=-nx,-ny
    return (m[0]+nx*k,m[1]+ny*k)
ic+=yz(disari(Se,Hd,G1,13),'56 cm')+yz(disari(Bt,Hd,G1,20,.45),'62 cm')+yz(disari(Se,Ar,G2,23,.4),'54 cm')+yz(disari(Bt,Ar,G2,13,.55),'42 cm')+yz(ara(Se,Bt,.55),'x')
ort=tamlar(lambda x:var_mi(56,62,x) and var_mi(54,42,x))
assert min(ort)+max(ort)==108
ekle('Bisiklet kadrosu, x uzunluğundaki boruyu ortak kullanan iki üçgenden oluşur. Boru uzunlukları şekildedir.',ic,
 'x\'in alabileceği <b>en küçük</b> ve <b>en büyük</b> tam sayı değerlerinin toplamı kaçtır?',[100,102,108,110,114],'C',
 'Ön: 6 &lt; x &lt; 118. Arka: 12 &lt; x &lt; 96. Ortak: 13 en küçük, 95 en büyük → 108.',lambda o:o==min(ort)+max(ort))

# ===== 25 yelken =====
Bb=(40,0);Cc=(40+200,0)
Aa=acidan(Bb,Cc,50,40)
Dd=None
# D, BC uzerinde: m(ADB)=70
t_=math.dist(Bb,Aa)*S_(60)/S_(70);Dd=(Bb[0]+t_,0)
assert abs(derece(Dd,Aa,Bb)-70)<1e-6
uz={'AB':math.dist(Aa,Bb),'AD':math.dist(Aa,Dd),'AC':math.dist(Aa,Cc),'BD':math.dist(Bb,Dd),'DC':math.dist(Dd,Cc)}
assert min(uz,key=uz.get)=='DC'
ic=cok([Aa,Bb,Cc],'#fdf0d8','#8a6a3a',1.6)+boru((Aa[0],Aa[1]-9),(Aa[0],0),'#fdf0d8',0) if False else cok([Aa,Bb,Cc],'#fdf0d8',KOY,2)
ic+=boru(Aa,Dd,'#c98a4b',4)
ic+=cok([(Bb[0]-14,17),(Cc[0]+22,17),(Cc[0]-12,36),(Bb[0]+12,36)],'#b9694a','#6e4020',1.6)+ln((Dd[0],2),(Dd[0],17),'#6e4020',4)
ic+=yol(f'M4 40 q10 -6 20 0 '+'t20 0 '*13,k='#3b7fb5',w=1.8)+ln(Bb,Cc,'#8a5a33',5)
ic+=yay(Bb,Aa,Dd,18,'50°',32)+yay(Cc,Aa,Dd,30,'40°',48)+yay(Dd,Aa,Bb,14,'70°',27)
ic+=ko(Aa,'A',0,-12)+ko(Bb,'B',-12,-3)+ko(Cc,'C',12,-3)+ko(Dd,'D',11,10)
ekle('Yelkenlinin üçgen yelkeninde AD çıtası vardır; D, [BC] üzerindedir ve m(BAC) = 90°\'dir.',ic,
 'Buna göre [AB], [AC], [AD], [BD], [DC] parçalarından en kısası hangisidir?',['[AB]','[AC]','[AD]','[BD]','[DC]'],'E',
 'ABD: AD &lt; BD &lt; AB. ADC: m(ADC) = 110°, m(DAC) = 30° &lt; 40° → DC &lt; AD. En kısa DC.',lambda o:o.strip('[]')==min(uz,key=uz.get))

# ===== 26 örümcek ağı =====
u=15;Bb=(30,0);Cc=(30+14*u,0);Aa=kesis(Bb,Cc,8*u,12*u);Pp=kesis(Bb,Cc,7*u,9*u)
def icte(P,T):
    s=[(T[(i+1)%3][0]-T[i][0])*(P[1]-T[i][1])-(T[(i+1)%3][1]-T[i][1])*(P[0]-T[i][0]) for i in range(3)]
    return all(v>0 for v in s) or all(v<0 for v in s)
assert icte(Pp,(Aa,Bb,Cc)),'P disarida'
ic=cok([Aa,Bb,Cc],'#eef4f8','#8a5a33',9)+cok([Aa,Bb,Cc],'none','#5a3a1e',1.4)
ic+=ln(Pp,Aa,'#999',1)+''.join(cok([ara(Pp,q,k) for q in(Aa,Bb,Cc)],'none','#b5b5b5',.8) for k in(.3,.52))
ic+=ln(Pp,Bb,'#333',1.8)+ln(Pp,Cc,'#333',1.8)
ic+=''.join(yol(f'M{Pp[0]} {Pp[1]} q{9*s} {dy-9} {14*s} {dy}',k='#222',w=1.3) for s in(-1,1) for dy in(-9,-2,6,12))+da_(Pp,5.5,'#222')+da_((Pp[0],Pp[1]-6),3.4,'#222')
G=mer(Aa,Bb,Cc)
def etz(p,q,s):
    m=ara(p,q,.5);return rc(m[0]-len(s)*3.8-2,m[1]-8,len(s)*7.6+4,16,'#fff','#bbb',3)+tx(m[0],m[1],s,KOY,11.5)
ic+=etz(Pp,Bb,'7 dm')+etz(Pp,Cc,'9 dm')+et(Aa,Bb,'8 dm',G,9)+et(Aa,Cc,'x',G,9,13)+hf(Aa,G,'A',15)+hf(Bb,G,'B',16)+hf(Cc,G,'C',16)+ko(Pp,'P',0,18)
def gec(x):  # PB=7, PC=9, AB=8, AC=x icin P icerde olan bir ucgen var mi (kaba tarama)
    for i in range(201,1600):
        a=i/100
        if not var_mi(a,7,9) or not var_mi(a,8,x):continue
        B0,C0=(0,0),(a,0);A0=kesis(B0,C0,8,x);P0=kesis(B0,C0,7,9)
        if icte(P0,(A0,B0,C0)):return True
    return False
gx=[x for x in range(1,25) if gec(x)]
ekle('Üçgen pencerenin ağındaki örümcek (P), B ve C köşelerine 7 dm ve 9 dm uzaklıktadır. P, ABC\'nin içindedir.',ic,
 '|AB| = 8 dm olduğuna göre |AC| = x, desimetre olarak <b>en az</b> hangi tam sayı olabilir?',[9,10,12,15,17],'A','|PB| + |PC| &lt; |AB| + |AC| → 16 &lt; 8 + x → x &gt; 8 → 9.',lambda o:o==min(gx))

# ===== 27 çatı makası =====
u=13;Bb=(30,0);Cc=(30+9*u,0);Aa=kesis(Bb,Cc,7*u,13*u)
Aa=kesis(Bb,Cc,7*u,13*u) if False else kesis(Bb,Cc,7*u,11*u)
x_=7
Bb=(30,0);Aa=(30+x_*u*1.0,0)
Aa,Bb=(30+7*u,0),(30,0);  # AB yatay
Cc=kesis(Bb,Aa,9*u,13*u)
assert abs(math.dist(Bb,Cc)/u-9)<1e-9 and abs(math.dist(Aa,Cc)/u-13)<1e-9
G=mer(Aa,Bb,Cc)
ic=''.join(boru(p,q,'#c98a4b',8) for p,q in((Aa,Bb),(Bb,Cc),(Aa,Cc)))
for t in(.34,.66):
    pa=ara(Bb,Aa,t);pc=ara(Aa,Cc,1-t)
    ic+=boru(pa,ara(Cc,Aa,.5 if t<.5 else .75),'#e2b67e',4)
ic+=vida(Aa)+vida(Bb)+vida(Cc)
ic+=rc(Bb[0]-8,9,16,36,'#c9bfb0','#8a8178')+rc(Aa[0]-8,9,16,36,'#c9bfb0','#8a8178')
ic+=ko(Aa,'A',18,2)+ko(Bb,'B',-18,2)+hf(Cc,G,'C',14)+et(Bb,Cc,'9 m',G,9)+et(Aa,Cc,'13 m',G,9)+et(Aa,Bb,'x',G,9,13)
def kos(x):
    if not var_mi(x,9,13):return False
    B0,A0=(0,0),(x,0);C0=kesis(B0,A0,9,13)
    return derece(B0,A0,C0)>derece(A0,B0,C0)+1e-7>derece(C0,A0,B0)+2e-7
v=tamlar(kos,100)
ekle('Ahşap çatı makasında |BC| = 9 m, |AC| = 13 m\'dir ve açılar m(B) &gt; m(A) &gt; m(C) koşulunu sağlar.',ic,
 '|AB| = x kaç farklı tam sayı olabilir?',[3,4,6,8,17],'B','13 &gt; 9 &gt; x ve x &gt; 13 − 9 = 4 → 5, 6, 7, 8 → 4 değer.',lambda o:o==len(v))

# ===== 28 eklemli çerçeve =====
u=14.5;Bb,Dd=(0,0),(12*u,0);Aa=kesis(Bb,Dd,6*u,8*u);Cc=kesis(Bb,Dd,9*u,7*u,1)
P4=dict(A=Aa,B=Bb,C=Cc,D=Dd);G=mer(*P4.values())
ic=''.join(boru(P4[a],P4[b],'#c98a4b',9) for a,b in('AB','AD','CB','CD'))+boru(Bb,Dd,'#c9d0d8',4)+''.join(vida(p) for p in P4.values())
ic+=yay(Aa,Bb,Dd,17)
ic+=ko(Aa,'A',0,-14)+ko(Bb,'B',-14,0)+ko(Cc,'C',0,16)+ko(Dd,'D',14,0)+et(Aa,Bb,'6',G,8)+et(Aa,Dd,'8',G,8)+et(Cc,Bb,'9',G,8)+et(Cc,Dd,'7',G,8)+tx((Bb[0]+Dd[0])/2-14,-11,'x',KOY,13)
v=tamlar(lambda x:var_mi(6,8,x) and var_mi(9,7,x) and x*x>100)
ekle('Köşeleri vidalı ahşap çerçevede BD çubuğu uzayıp kısalabiliyor. Ölçüler desimetredir ve BAD açısı geniş açıdır.',ic,
 '|BD| = x\'in alabileceği tam sayı değerlerinin toplamı kaçtır?',[23,24,25,33,36],'E','x² &gt; 36 + 64 → x &gt; 10; x &lt; 14 ve 2 &lt; x &lt; 16 → 11 + 12 + 13 = 36.',lambda o:o==sum(v))

# ===== 29 tel =====
u=14;Bb=(30,0);Cc=(30+6*u,0);Aa=kesis(Bb,Cc,4*u,5*u)
ic=rc(20,-92,0,0,'none')+yol(M((Aa[0]-3,Aa[1]+2.6),Bb,Cc,Aa,(Aa[0]-6,Aa[1]+5)),k='#6b737d',w=3.6)
# kargaburun
px,py=Aa[0]-9,Aa[1]+2
ic+=cok([(px,py-3),(px-24,py-12),(px-26,py-2)],'#8d939b','#333',1.2)+yol(f'M{px-26} {py-9} q-24 -10 -44 2',k='#d0453a',w=6)+yol(f'M{px-27} {py-3} q-22 2 -40 18',k='#d0453a',w=6)+vida((px-26,py-6))
# makara
ic+=''.join(f'<ellipse cx="{Cc[0]+62+i*4}" cy="-26" rx="12" ry="24" fill="none" stroke="#6b737d" stroke-width="2.4"/>' for i in range(5))+yol(f'M{Cc[0]+62} -2 q-14 8 -30 2',k='#6b737d',w=2.4)
ic+=tx(Cc[0]+70,-64,'Tel: 15 cm',KOY,11.5)
uc3=[(a,b,c_) for a in range(1,15) for b in range(a,15) for c_ in [15-a-b] if c_>=b and var_mi(a,b,c_)]
ekle('15 cm\'lik tel, hiç artmayacak biçimde bükülüp kenar uzunlukları santimetre olarak tam sayı olan bir üçgen yapılacaktır.',ic,
 'Birbirine eş olmayan kaç farklı üçgen yapılabilir?',[5,6,7,8,12],'C','(1,7,7), (2,6,7), (3,5,7), (3,6,6), (4,4,7), (4,5,6), (5,5,5) → 7.',lambda o:o==len(uc3))

# ===== 30 gölgelik branda =====
u=17;Bb,Dd=(0,0),(9.3*u,0);Aa=kesis(Bb,Dd,6*u,8*u);Cc=kesis(Bb,Dd,5*u,7*u,1)
P4=dict(A=Aa,B=Bb,C=Cc,D=Dd);G=mer(*P4.values())
def dir_(p):
    q=kay(p,birim(G,p),22);return ln(p,q,'#333',1.6)+rc(q[0]-3.5,q[1]-3,7,30,'#8a5a33','#5a3a1e')
def kavis(p,q):
    m=ara(ara(p,q,.5),G,.09);return f'Q{m[0]:.1f} {m[1]:.1f} {q[0]:.1f} {q[1]:.1f}'
ic=''.join(dir_(p) for p in P4.values())+yol(f'M{Aa[0]:.1f} {Aa[1]:.1f} '+kavis(Aa,Dd)+kavis(Dd,Cc)+kavis(Cc,Bb)+kavis(Bb,Aa)+'Z','#f6d9a8','#a06a20',2)
ic+=ln(Bb,Dd,'#555',2,'6 3')+''.join(ln(P4[a],P4[b],'#a06a20',1,'3 3') for a,b in('AB','AD','CB','CD'))+''.join(vida(p) for p in P4.values())
ic+=ko(Aa,'A',-14,-2)+ko(Bb,'B',-3,-15)+ko(Cc,'C',-15,3)+ko(Dd,'D',3,-15)
def yz2(p,q,s):m=ara(p,q,.5);return tx(*ara(m,G,.34),s,KOY,12)
ic+=yz2(Aa,Bb,'6 m')+yz2(Aa,Dd,'8 m')+yz2(Cc,Bb,'5 m')+yz2(Cc,Dd,'7 m')+tx((Bb[0]+Dd[0])/2,-11,'x',KOY,13)
v=tamlar(lambda x:var_mi(6,8,x) and x*x<100 and var_mi(5,7,x) and x*x>74)
assert v==[9]
ekle('Dört direğe gerilen brandada BD halatı gergindir. BAD açısı dar açı, BCD açısı ise geniş açıdır.',ic,
 '|BD| = x bir tam sayı olduğuna göre x kaçtır? (Köşeler arası uzaklıklar şekildedir.)',[6,7,8,9,10],'D','A dar: x² &lt; 100 → x &lt; 10. C geniş: x² &gt; 74 → x &gt; 8,6. x = 9.',lambda o:[o]==v)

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
    kc_={1:.92,6:.95,9:.95,12:.9,13:.88,18:.88,19:.9}.get(i+1,1);k_=min(kc_,326/w)
    z=list(SORU[i]);z[1]=z[1].replace('class="sk" data-n="0"',f'viewBox="{x:.1f} {y:.1f} {w:.1f} {h:.1f}" width="{w*k_:.1f}" height="{h*k_:.1f}"');SORU[i]=tuple(z)
    if m['sorun'] or w>326:print('soru',i+1,'w=%.0f h=%.0f'%(w,h),m['sorun'])
    elif '-v' in sys.argv:print('soru',i+1,'w=%.0f h=%.0f'%(w,h))
print(Counter(z[4] for z in SORU),''.join(z[4] for z in SORU))
KIRLAR=()
H=test_sayfa('Açı–Kenar Bağıntıları','tyt-aci-kenar-bagintilari-yeni-nesil-test',
 'Büyük açı–büyük kenar • Üçgen eşitsizliği • Tam sayı değerleri • Dar ve geniş açı • Ortak kenarlı üçgenler • En uzun, en kısa kenar • İçteki nokta • Sık tuzaklar',SORU,kir=KIRLAR)
H=re.sub(r'<div class="siklar">((?:<div class="sik"><b>\w\)</b> (?:(?!</div>).){11,}</div>){5})',r'<div class="siklar uzun">\1',H)
H=H.replace('</style></head>','.siklar.uzun{grid-template-columns:repeat(3,1fr);font-size:11.6px}.sik{white-space:nowrap}</style></head>')
parca=H.split('<div class="soru">')
for i_ in(1,2,9,12):parca[i_]=parca[i_].replace('siklar uzun','siklar iki')
parca[8]=parca[8].replace('class="siklar"','class="siklar uzun"')
H='<div class="soru">'.join(parca)
H=H.replace('</style></head>','.baslik-kutusu .alt{font-size:11.2px}.siklar.iki{grid-template-columns:repeat(2,1fr);font-size:11.8px}</style></head>')
open(os.path.join(D,'test.html'),'w',encoding='utf-8').write(H)
