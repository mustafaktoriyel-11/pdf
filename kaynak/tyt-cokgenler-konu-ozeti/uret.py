"""Çokgenler konu özeti üreticisi. Kullanım: python3 uret.py  ->  konu-ozeti.html"""
import os,sys,math
D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(D,'..','geo-akis'))
from sekil import *

ACIK=('#fde9d6','#e3ecff','#def3e7')
# ---------- yardimcilar ----------
def reg(n,a):
    "tabani y=0'da yatay, x=0'a ortali duzgun n-gen; 0: sag alt, saat yonunde (1: sol alt)"
    R=a/(2*math.sin(math.pi/n));h=R*math.cos(math.pi/n)
    P=[(R*math.cos(math.pi/2-math.pi/n+k*2*math.pi/n),R*math.sin(math.pi/2-math.pi/n+k*2*math.pi/n)-h) for k in range(n)]
    for k in range(n):assert abs(math.dist(P[k],P[k-1])-a)<1e-6
    return P
def icaci(P,i):
    v,p,q=P[i],P[i-1],P[(i+1)%len(P)];a,b,c_=math.dist(v,p),math.dist(v,q),math.dist(p,q)
    return math.degrees(math.acos(max(-1,min(1,(a*a+b*b-c_*c_)/(2*a*b)))))
def poly(acilar,L):
    "ic acilar (saat yonunde) + ilk n-2 kenar; son iki kenar cozulur. Ilk kenar tabanda."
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
    for i in range(n):assert abs(icaci(P,i)-acilar[i])<1e-6,(i,icaci(P,i))
    return P
def mer(P):return (sum(p[0] for p in P)/len(P),sum(p[1] for p in P)/len(P))
def kutuk(W,pts,ic,ust=6,alt=6):
    xs=[p[0] for p in pts];ys=[p[1] for p in pts];cx=(min(xs)+max(xs))/2;y0=min(ys)-ust
    return svg(round(cx-W/2,1),round(y0,1),W,round(max(ys)+alt-y0,1),ic)
def yon(v,p,d):
    L=math.dist(v,p);return (v[0]+(p[0]-v[0])/L*d,v[1]+(p[1]-v[1])/L*d)
def acyaz(P,i,s,d,z=11,renk=KOY):
    q=yon(P[i],mer(P),d);return tx(q[0],q[1],s,renk,z)
def kose(P,ad,d=10):
    G=mer(P);o=''
    for p,s in zip(P,ad):
        if s:q=yon(p,G,-d);o+=ko(q,s)
    return o
def yay(P,i,r,c_):return arc(P[i],P[i-1],P[(i+1)%len(P)],r,c_)
def dil(v,p,q,r,renk=CC):
    a=math.atan2(p[1]-v[1],p[0]-v[0]);b=math.atan2(q[1]-v[1],q[0]-v[0])
    s=1 if (b-a+math.pi)%(2*math.pi)-math.pi>0 else 0
    A=(v[0]+r*math.cos(a),v[1]+r*math.sin(a));B=(v[0]+r*math.cos(b),v[1]+r*math.sin(b))
    return f'<path d="M{v[0]:.1f} {v[1]:.1f} L{A[0]:.1f} {A[1]:.1f} A{r} {r} 0 0 {s} {B[0]:.1f} {B[1]:.1f} Z" fill="{renk}" fill-opacity=".22" stroke="{renk}" stroke-width="1.4"/>'
def uzat(P,i,L):
    "P[i-1]->P[i] kenarinin P[i]'den sonraki uzantisi"
    return yon(P[i],P[i-1],-L)
def dis_aci(P,i,r,L,c_=None,yaz=None,dy=14,z=11):
    U=uzat(P,i,L);N=P[(i+1)%len(P)];o=ln(P[i],U,GR,1.3,'5 3')
    o+=arc(P[i],U,N,r,c_) if c_ else dil(P[i],U,N,r)
    if yaz:
        u=yon((0,0),(U[0]-P[i][0],U[1]-P[i][1]),1);w=yon((0,0),(N[0]-P[i][0],N[1]-P[i][1]),1)
        b=yon((0,0),(u[0]+w[0],u[1]+w[1]),1);o+=tx(P[i][0]+b[0]*(r+dy),P[i][1]+b[1]*(r+dy),yaz,KOY,z)
    return o
def kosegen(P,i,c_=CA,w=1.8):
    n=len(P);return ''.join(ln(P[i],P[j],c_,w) for j in range(n) if (j-i)%n not in(0,1,n-1))
def tum(P,c_=CA,w=1.5):
    n=len(P);L=[(i,j) for i in range(n) for j in range(i+2,n) if not(i==0 and j==n-1)]
    assert len(L)==n*(n-3)//2
    return ''.join(ln(P[i],P[j],c_,w) for i,j in L)
def kay(P,dx,dy=0):return [(p[0]+dx,p[1]+dy) for p in P]
def yz(s):return s.replace('class="y"','class="y" style="line-height:17px"')
def H1(t,s,y):return yz(hu(t,s,y))

# ---------- 1. Kosegen sayisi ----------
P=reg(7,62);T=3  # ust kose
i0=max(range(7),key=lambda i:-P[i][1])
def ucgenler(P,i0):
    n=len(P);return [(P[i0],P[(i0+k)%n],P[(i0+k+1)%n]) for k in range(1,n-1)]
o=''
for k,t in enumerate(ucgenler(P,i0)):o+=cok(t,ACIK[k%2],'none',0)
o+=cok(P)+kosegen(P,i0,CA,2.2)+nk(P[i0])
for k,t in enumerate(ucgenler(P,i0)):
    g=cen(t);o+=tx(g[0],g[1]+(4 if k in(0,4) else 6),str(k+1),CC,12)
assert len(ucgenler(P,i0))==5
f1=kutuk(250,P,o,10,6)
n=8;assert n*(n-3)//2==20
P=reg(8,37);o11=kutuk(216,P,cok(P)+kosegen(P,3)+nk(P[3]),8,8)
assert 9-3==6 and 9*6//2==27
P=reg(9,34);i=max(range(9),key=lambda i:-P[i][1]);o12=kutuk(216,P,cok(P)+kosegen(P,i)+nk(P[i]),8,8)
def h1(kr):
    P=reg(6,33);i=4
    return kutuk(84,P,cok(P)+kosegen(P,i,kr,2)+nk(P[i]),6,6)
B1=kutu(1,'Köşegen Sayısı',ustu(f1,'Bir köşeden n − 3 köşegen',c('n − 2 üçgen',0)+'<br>Toplam: n(n − 3) / 2','Her köşegen iki köşeden sayılır,<br><b>2’ye bölünür.</b>'),
 H1('Örnek 1: Sekizgende kaç köşegen?',o11,'8 · 5 / 2 = 20')+H1('Örnek 2: Bir köşeden 6 köşegen: toplam kaç?',o12,'n − 3 = 6 '+OK+' n = 9<br>9 · 6 / 2 = 27')
 +ht((h1(KIR),h1(CA)),'Altıgende bir<br>köşeden 4','6 − 3 = 3 köşegen,<br>4 üçgen'))

# ---------- 2. Ic acilar toplami ----------
P=poly([115,125,120,120,115,125],[82,66,74,76])
i0=min(range(6),key=lambda i:P[i][1])
o=''
for k,t in enumerate(ucgenler(P,i0)):o+=cok(t,ACIK[k%2],'none',0)
o+=cok(P)+kosegen(P,i0,CA,2.2)+nk(P[i0])
for t in ucgenler(P,i0):
    l=[math.dist(t[1],t[2]),math.dist(t[0],t[2]),math.dist(t[0],t[1])]
    g=[sum(w*v[j] for w,v in zip(l,t))/sum(l) for j in(0,1)];o+=tx(g[0],g[1],'180°',CC,8.5)
f2=kutuk(265,P,o,8,6)
assert (6-2)*180==720
P=poly([100,120,90,130,100],[84,62,66])
assert 540-(100+120+90+130)==100
o=cok(P)
for i,s in enumerate(['100°','120°','90°','130°','x']):
    o+=(da(P[i],P[i-1],P[(i+1)%5],9) if s=='90°' else dil(P[i],P[i-1],P[(i+1)%5],11))+acyaz(P,i,s,27 if s!='x' else 22,11 if s!='x' else 13)
o21=kutuk(216,P,o,6,6)
assert (10-2)*180==1440
def zincir(n,a,k,ic=''):
    P=reg(n,a);o=''
    for i in range(n):o+=ln(P[i],P[(i+1)%n],Y,2.2) if i in k else ln(P[i],P[(i+1)%n],GR,1.3,'2 5')
    return P,o
P,o=zincir(14,24,[8,9,10,11,12,13,0,1])
g=mer(P);o22=kutuk(216,P,o+tx(g[0],g[1]-8,'İç açılar toplamı',KOY,11)+tx(g[0],g[1]+10,'1440°',CA,15),8,8)
def h2(d):
    P=reg(5,46);g=mer(P)
    if d:return kutuk(90,P,cok(P)+kosegen(P,max(range(5),key=lambda i:-P[i][1]),CA,2),6,6)
    return kutuk(90,P,cok(P)+''.join(ln(g,p,KIR,1.8) for p in P)+nk(g),6,6)
B2=kutu(2,'İç Açılar Toplamı',ustu(f2,'Üçgenlere ayır',c('(n − 2) · 180°',0),'Altıgen: 4 üçgen,<br><b>4 · 180° = 720°</b>'),
 H1('Örnek 1: x kaç derece?',o21,'(5 − 2) · 180° = 540°<br>540° − 440° = 100°')+H1('Örnek 2: Kaç kenarlı?',o22,'(n − 2) · 180° = 1440°<br>n − 2 = 8 '+OK+' n = 10')
 +ht((h2(0),h2(1)),'5 · 180°<br>= 900°','3 · 180°<br>= 540°'))

# ---------- 3. Dis acilar toplami ----------
ds=[70,85,60,75,70];assert sum(ds)==360
P=poly([180-d for d in ds],[82,66,70])
o=cok(P)
for i,s in enumerate('abcde'):o+=dis_aci(P,i,15,32,yaz=s,dy=10,z=13)
f3=kutuk(250,P+[uzat(P,i,32) for i in range(5)],o,8,8)
ds=[70,110,80,100];assert sum(ds)==360
P=poly([180-d for d in ds],[82,60])
o=cok(P)
for i,s in enumerate(['70°','110°','80°','x']):o+=dis_aci(P,i,13,30,yaz=s,dy=13 if s!='110°' else 15,z=11 if s!='x' else 13)
o31=kutuk(216,P+[uzat(P,i,32) for i in range(4)],o,8,8)
ds=[40,80,40,120,80];assert sum(ds)==360 and 9*40==360
P=poly([180-d for d in ds],[62,48,100])
o=cok(P)
for i,(s,k) in enumerate(zip(['x','2x','x','3x','2x'],[CC,CB,CC,CA,CB])):o+=dis_aci(P,i,13,27,k,s,11,12)
o32=kutuk(216,P+[uzat(P,i,30) for i in range(5)],o,8,8)
def h3(d):
    P=reg(5,40);i=1;o=cok(P)
    U=uzat(P,i,26);N=P[(i+1)%5]
    if d:o+=ln(P[i],U,GR,1.3,'4 3')+dil(P[i],U,N,14,CB)
    else:
        # ic acinin 360'a tumleyeni (yanlis aci)
        a=math.atan2(P[i-1][1]-P[i][1],P[i-1][0]-P[i][0]);b=math.atan2(N[1]-P[i][1],N[0]-P[i][0])
        m=math.atan2(mer(P)[1]-P[i][1],mer(P)[0]-P[i][0])
        A=(P[i][0]+13*math.cos(a),P[i][1]+13*math.sin(a));B=(P[i][0]+13*math.cos(b),P[i][1]+13*math.sin(b))
        s=0 if (b-a+math.pi)%(2*math.pi)-math.pi>0 else 1
        o+=f'<path d="M{A[0]:.1f} {A[1]:.1f} A13 13 0 1 {s} {B[0]:.1f} {B[1]:.1f}" fill="none" stroke="{KIR}" stroke-width="2.4"/>'
    return kutuk(98,P+[U],o,8,16)
B3=kutu(3,'Dış Açılar Toplamı',ustu(f3,'Her çokgende aynı',c('a + b + c + d + e = 360°',0),'Her köşede<br><b>iç açı + dış açı = 180°</b>'),
 H1('Örnek 1: x kaç derece?',o31,'x = 360° − (70° + 110° + 80°)<br>x = 100°')+H1('Örnek 2: En büyük dış açı?',o32,'9x = 360° '+OK+' x = 40°<br>3x = 120°')
 +ht((h3(0),h3(1)),'Dışarıdaki<br>büyük açı','Kenar ile<br><b>uzantının</b><br>arası'))

# ---------- 4. Duzgun cokgen ----------
P=reg(9,50);g=mer(P);i=0
o=cok([g,P[2],P[3]],ACIK[1],'none',0)+cok(P)+ln(g,P[2],CA,2)+ln(g,P[3],CA,2)+nk(g)+arc(g,P[2],P[3],22,CC)
b=yon(g,((P[2][0]+P[3][0])/2,(P[2][1]+P[3][1])/2),36);o+=tx(b[0],b[1],'40°',KOY,11)
o+=dis_aci(P,0,18,36,CC,'40°',14)
o+=yay(P,7,14,CB)+acyaz(P,7,'140°',31)
f4=kutuk(250,P+[uzat(P,0,48)],o,8,8)
assert 360/9==40 and 180-40==140
assert 180-360/12==150
P=reg(12,28);i=min(range(12),key=lambda i:(P[i][1],P[i][0]))
o41=kutuk(216,P,cok(P)+dil(P[i],P[i-1],P[(i+1)%12],13)+acyaz(P,i,'?',24,14,CA),8,8)
assert 360/(180-156)==15
P,o=zincir(15,23,[9,10,11,12,13,14,0])
i=12;o+=dil(P[i],P[i-1],P[(i+1)%15],13)+acyaz(P,i,'156°',31)
g=mer(P);o42=kutuk(216,P,o+tx(g[0]-10,g[1]+22,'düzgün',CA,12)+tx(g[0]-10,g[1]+37,'n = ?',CA,12),8,8)
def h4(d):
    if d:
        P=reg(6,30);o=cok(P,ACIK[2])+''.join(yay(P,i,9,CB) for i in range(6))
    else:
        P=poly([90,135,135,90,135,135],[34]*4)
        for i in range(6):assert abs(math.dist(P[i],P[i-1])-34)<1e-6
        o=cok(P,'#fff')+''.join(da(P[i],P[i-1],P[(i+1)%6],8) if i in(0,3) else yay(P,i,9,CA) for i in range(6))
    for i in range(6):o+=cen_(P[i],P[(i+1)%6])
    return kutuk(94,P,o,8,8)
B4=kutu(4,'Düzgün Çokgen',ustu(f4,'Kenarlar ve açılar eşit','Dış = merkez = '+c('360° / n',2)+'<br>İç = 180° − 360° / n','Dokuzgen: 360° / 9 = 40°,<br>iç açı <b>140°</b>'),
 H1('Örnek 1: Düzgün onikigen',o41,'180° − 360° / 12<br>= 150°')+H1('Örnek 2: Kenar sayısı?',o42,'Dış açı 180° − 156° = 24°<br>n = 360° / 24° = 15')
 +ht((h4(0),h4(1)),'Kenarlar eşit,<br>düzgündür','Açılar da eşit<br>olmalı'))

# ---------- 5. Besgen ve sekizgen ----------
P=reg(5,86);t=min(range(5),key=lambda i:P[i][1]);assert t==3
A,B,Cc,Dk,E=P[3],P[2],P[1],P[0],P[4]  # A tepe, B sol, C sol alt, D sag alt, E sag
o=cok([A,Cc,Dk],ACIK[0],'none',0)+cok(P)+ln(A,Cc,CA,2)+ln(A,Dk,CA,2)
for p,q in((B,Cc),(Cc,Dk),(Dk,E)):o+=arc(A,p,q,22,CC)
o+=arc(Cc,A,Dk,15,CB)+arc(Dk,A,Cc,15,CB)
for p,q in((B,Cc),(Cc,Dk),(Dk,E)):
    m=yon(A,((yon(A,p,50)[0]+yon(A,q,50)[0])/2,(yon(A,p,50)[1]+yon(A,q,50)[1])/2),40);o+=tx(m[0],m[1],'36°',KOY,9.5)
o+=acyaz(P,1,'',0)
for v,p,q in((Cc,A,Dk),(Dk,A,Cc)):
    u1,u2=yon(v,p,28),yon(v,q,28);m=yon(v,((u1[0]+u2[0])/2,(u1[1]+u2[1])/2),29);o+=tx(m[0],m[1],'72°',KOY,10)
o+=acyaz(P,2,'108°',24,10)+yay(P,2,11,CA)
g1=kutuk(160,P,o,6,6)
def sekiz(a,dolu=True):
    P=reg(8,a);k=a*math.sqrt(2)/2;s=a/2+k
    h=-mer(P)[1]
    Q=[(s,0),(-s,0),(-s,-2*s),(s,-2*s)];Q=[(x,y+(s-h)) for x,y in Q]
    assert abs((s-h))<1e-6
    return P,Q,k
P,Q,k=sekiz(42)
o=''
for q in Q:
    near=sorted(P,key=lambda p:math.dist(p,q))[:2]
    for p in near:assert abs(math.dist(p,q)-k)<1e-6
    o+=cok([q]+near,ACIK[1],GR,1.2,'4 3')+da(q,near[0],near[1],7)
o+=cok(P)
i=max(range(8),key=lambda i:(-P[i][1]+P[i][0]*.01))
o+=yay(P,i,11,CC)+acyaz(P,i,'135°',25,10)
i=4
o+=tx(0,9,'a',KOY,12)
g2=kutuk(140,Q,o,6,18)
f5=f'<div style="display:flex;gap:4px;align-items:center">{g1}{g2}</div>'
assert 180*3/5==108 and 180-360/8==135 and 108-36==72
P=reg(5,70);A,B,Cc,Dk,E=P[3],P[2],P[1],P[0],P[4]
o=cok(P)+ln(A,Cc,CA,2)+dil(Cc,A,Dk,17)
m=yon(Cc,((yon(Cc,A,30)[0]+yon(Cc,Dk,30)[0])/2,(yon(Cc,A,30)[1]+yon(Cc,Dk,30)[1])/2),29);o+=tx(m[0],m[1],'?',CA,14)+kose([A,B,Cc,Dk,E],'ABCDE')
o51=kutuk(216,P,o,18,18)
P,Q,k=sekiz(44);assert abs((2+2*math.sqrt(2))-2*(Q[0][0])/22)<1e-9
o=cok(Q,'none',GR,1.3,'5 3')+cok(P)+tx(0,-10,'2',KOY,12)+kose(Q,['','','P','Q'],9)
o+=dim((Q[2][0],Q[2][1]-18),(Q[3][0],Q[3][1]-18),'?',11,13)
o52=kutuk(216,Q,o,34,8)
def h5(d):
    a=54;k=a*math.sqrt(2)/2;A,B,C_=(0,0),(k,-k),(0,-k)
    A,B,C_=(0,0),(k,-k),(0,-k)
    assert abs(math.dist(A,B)-a)<1e-9
    o=cok([A,B,C_],ACIK[1],Y,2)+da(C_,A,B,7)+tx(k/2+8,-k/2+7,'a',KOY,12)
    s='a√2/2' if d else 'a/2'
    o+=tx(k/2,-k-9,s,CB if d else KIR,10.5)
    return svg(-22,-k-19,82,k+25,o)
B5=kutu(5,'Düzgün Beşgen ve Sekizgen',ustu(f5,'İç açı: 108° ve 135°',c('Beşgen: 36°-72°-72°',0)+'<br>Sekizgen: a√2/2','Beşgende <b>köşegen çiz</b>,<br>sekizgende <b>kenarı uzat</b>.'),
 H1('Örnek 1: Düzgün beşgende ACD?',o51,'ACB = 36°<br>108° − 36° = 72°')+H1('Örnek 2: Düzgün sekizgende |PQ|?',o52,'Dik kenar 2√2/2 = √2<br>√2 + 2 + √2 = 2 + 2√2')
 +ht((h5(0),h5(1)),'Köşedeki<br>kenar yarım','İkizkenar<br>dik üçgen'))

# ---------- 6. Duzgun altigen ----------
def alti(a):
    P=reg(6,a);return P,mer(P)   # 0 sag alt,1 sol alt,2 sol,3 sol ust,4 sag ust,5 sag
P,g=alti(74)
o=''
for i in range(6):o+=cok([g,P[i],P[(i+1)%6]],ACIK[i%2],GR,1)
o+=cok(P)+ln(P[2],P[5],CA,3)+ln(P[1],P[3],CB,3)+nk(g)
o+=tx(g[0]+38,g[1]-10,'2a',CA,13)+tx(P[1][0]+20,g[1]+22,'a√3',CB,12)+tx((P[0][0]+P[1][0])/2,10,'a',KOY,13)+tx(g[0]+14,(g[1]+P[4][1])/2+4,'a',KOY,12)
f6=kutuk(220,P,o,8,18)
assert 6*16/4==24
P,g=alti(56);o=cok(P)+''.join(ln(g,p,GR,1,'4 3') for p in P)+tx((P[0][0]+P[1][0])/2,10,'4',KOY,12)
o61=kutuk(216,P,o,8,18)
assert abs(math.dist(*[alti(6)[0][i] for i in(3,1)])-6*math.sqrt(3))<1e-9
P,g=alti(56);o=cok(P)+ln(P[3],P[1],CA,2.2)+kose(P,['D','C','B','A','F','E'],10)+tx(P[1][0]+24,g[1],'6√3',CA,13)
o62=kutuk(216,P,o,17,17)
def h6(d):
    P,g=alti(36);o=cok(P)
    for i in range(6):o+=cok([g,P[i],P[(i+1)%6]],ACIK[2] if d else '#ffe3e3',GR,1)
    o+=cok(P)+tx((P[0][0]+P[1][0])/2,9,'a',KOY,11)
    return kutuk(82,P,o,6,16)
B6=kutu(6,'Düzgün Altıgen',ustu(f6,'6 eşkenar üçgen','Köşegen: '+c('2a',0)+' ve '+c('a√3',1)+'<br>Alan: 3√3a² / 2','Merkezi köşelere birleştir,<br><b>her kenar a</b> olsun.'),
 H1('Örnek 1: Alan kaç br²?',o61,'6 · 4²√3 / 4<br>= 24√3')+H1('Örnek 2: Çevre kaç birim?',o62,'a√3 = 6√3 '+OK+' a = 6<br>6 · 6 = 36')
 +ht((h6(0),h6(1)),'Alan<br>= 6 · a²/2','Alan =<br>6 · a²√3/4'))

# ---------- 7. Yan yana cokgenler ----------
def dis_reg(p,q,n,uzak):
    "p-q kenari uzerine, uzak noktasinin karsi tarafina duzgun n-gen (p,q,...)"
    for s in(1,-1):
        P=[p,q];d=math.atan2(q[1]-p[1],q[0]-p[0]);a=math.dist(p,q)
        for k in range(n-2):
            d+=s*2*math.pi/n;P.append((P[-1][0]+a*math.cos(d),P[-1][1]+a*math.sin(d)))
        f=lambda z:(q[0]-p[0])*(z[1]-p[1])-(q[1]-p[1])*(z[0]-p[0])
        if f(mer(P))*f(uzak)<0:return P
def aci3(v,p,q):return icaci([p,v,q],1)
# ust: kare + altigen, ortak AB
a=78;A,B=(0,-a),(0,0);D_,C_=(-a,-a),(-a,0)
H=dis_reg(A,B,6,C_);E=H[2]  # B'nin komsusu
assert abs(aci3(B,C_,E)-150)<1e-6 and abs(math.dist(B,E)-a)<1e-6
o=cok([C_,B,E],ACIK[0],'none',0)+cok([D_,A,B,C_],'none')+cok(H)+ln(C_,E,CA,2.2)
o+=arc(C_,B,E,24,CB)+arc(E,B,C_,24,CB)
for p,q in((C_,A),(A,E)):pass
o+=dil(B,C_,E,8)+tx(-3,12.6,'150°',KOY,9)
def acit(v,p,q,s,d,z=10.5):
    u1,u2=yon(v,p,1),yon(v,q,1);m=yon(v,((u1[0]+u2[0])/2,(u1[1]+u2[1])/2),d);return tx(m[0],m[1],s,KOY,z)
def alt_(t):q=ara(C_,E,t);return tx(q[0]-4,q[1]+14,'15°',KOY,10.5)
o+=alt_(.08)+alt_(.86)
o+=cen_(C_,B)+cen_(B,E)+cen_(A,B)
f7=kutuk(250,[D_,C_]+H,o,8,14)
# ornek 1: kare icinde eskenar ucgen
s=104;A,B,C_,D_=(0,0),(s,0),(s,-s),(0,-s);E=(s/2,-s*math.sqrt(3)/2)
assert abs(aci3(E,A,D_)-75)<1e-6
o=cok([A,B,E],ACIK[0],'none',0)+cok([A,B,C_,D_])+ln(A,E,Y,2)+ln(B,E,Y,2)+ln(D_,E,CA,2.2)+cen_(A,B)+cen_(A,E)+cen_(B,E)+cen_(A,D_)
o+=dil(E,A,D_,14)+tx(E[0]-22,E[1]+4,'?',CA,14)+ko(A,'A',-9,3)+ko(B,'B',9,3)+ko(C_,'C',9,-3)+ko(D_,'D',-9,-3)+ko(E,'E',11,-7)
o71=kutuk(216,[A,B,C_,D_],o,10,8)
# ornek 2: besgen + altigen
a=44;A,B=(0,-a),(0,0)
P5=dis_reg(A,B,5,(50,0));H=dis_reg(A,B,6,(-50,0))
p,q=P5[2],H[2];assert abs(aci3(B,p,q)-132)<1e-6 and 360-108-120==132
o=cok(P5)+cok(H)+dil(B,p,q,13)
u=yon(B,mer([p,q]),-1);o+=tx(B[0],B[1]+25,'x',CA,14)
o72=kutuk(216,P5+H,o,8,22)
def h7(d):
    a=30;A,B=(0,-a),(0,0);Q=[(-a,-a),A,B,(-a,0)];P5=dis_reg(A,B,5,(-50,0))
    p,q=(-a,0),P5[2];assert abs(aci3(B,p,q)-162)<1e-6
    o=cok(Q)+cok(P5)+dil(B,p,q,10,CB if d else KIR)+tx(0,18,'x',CB if d else KIR,12)
    return kutuk(88,Q+P5,o,6,27)
B7=kutu(7,'Yan Yana Çokgenler',ustu(f7,'Ortak kenar eşitliği taşır',c('İkizkenar üçgen ara',0)+'<br>Bir noktada: 360°','Kare + altıgen: 360° − 90° − 120°<br><b>= 150°</b>, tabanlar <b>15°</b>'),
 H1('Örnek 1: Karede eşkenar ABE',o71,'DAE = 30°, |AD| = |AE|<br>AED = 75°')+H1('Örnek 2: Düzgün beşgen, altıgen',o72,'x = 360° − 108° − 120°<br>x = 132°')
 +ht((h7(0),h7(1)),'x = 90° + 108°<br>= 198°','x = 360° −<br>90° − 108°<br>= 162°'))

# ---------- 8. Sik tuzaklar ----------
P=reg(6,52);t1=kutuk(280,P,cok(P)+tum(P),8,8)
assert 6*3//2==9
P=reg(10,33);i=min(range(10),key=lambda i:(P[i][1],P[i][0]))
assert 180-36==144
t2=kutuk(280,P,cok(P)+dil(P[i],P[i-1],P[(i+1)%10],14)+acyaz(P,i,'?',26,14,CA),8,8)
P=reg(7,36);o=cok(P)
for i in range(7):o+=dis_aci(P,i,11,22)
t3=kutuk(280,P+[uzat(P,i,24) for i in range(7)],o,6,6)
P,g=alti(52);o=cok(P)+ln(P[3],P[1],CA,2.4)+kose(P,['D','C','B','A','F','E'],10)+tx(P[1][0]+17,g[1],'?',CA,14)+tx((P[0][0]+P[1][0])/2,10,'5',KOY,12)
t4=kutuk(280,P,o,17,19)
B8=kutu(8,'Sık Tuzaklar','',tz('Altıgende kaç köşegen?',t1,'6 · 3 = 18','6 · 3 / 2 <b>= 9</b>')
 +tz('Düzgün ongenin iç açısı?',t2,'360° / 10 = 36°','180° − 36° <b>= 144°</b>')
 +tz('Yedigende dış açılar toplamı?',t3,'7 · 360°','Her zaman <b>360°</b>')
 +tz('Düzgün altıgende |AC| = ?',t4,'2 · 5 = 10','Kısa köşegen <b>5√3</b>'),'iki')

H=ozet_sayfa('Çokgenler','tyt-cokgenler-konu-ozeti',
 'Köşegen sayısı • İç ve dış açılar • Düzgün çokgen • Beşgen ve sekizgen • Düzgün altıgen • Yan yana çokgenler • Sık tuzaklar',
 '<b>Çokgeni üçgenlere ayır.</b> Köşegen çiz, kenarı uzat ya da merkezi köşelere birleştir.',
 [[B1,B2],[B3,B4],[B5,B6],[B7,B8]])
H=H.replace('</style></head>','.k .b{font-size:15.5px}.k .o{font-size:14px;line-height:21px}.ust1{gap:6px}.h .y{text-align:center}</style></head>')
open(os.path.join(D,'konu-ozeti.html'),'w',encoding='utf-8').write(H)
