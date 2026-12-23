#!/usr/bin/env python3
"""11. sınıf 1. dönem 2. yazılı konu özeti (şekil ağırlıklı). Çalıştır: python3 uret.py"""
import os,sys,math
D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(D,'..','yazili-akis'))
import grafik
from grafik import *
from sekil import da,ara
grafik.CSS+='\n.k .b{font-size:17px;line-height:25px}.w400 .ust1 .f{width:398px}.ust1 .f svg{margin:0 auto}'
PI=math.pi
yakin=lambda a,b,t=1e-6:abs(a-b)<t

# ---------- yardımcılar (y aşağı; açılar matematik yönünde) ----------
def P(c,r,a):return (c[0]+r*math.cos(math.radians(a)),c[1]-r*math.sin(math.radians(a)))
def yazi(p,s,c=K,z=12,a='middle'):return et(p[0],p[1],s,c,z,a)
def duz(n,c,R,bas=90):return [P(c,R,bas+360*i/n) for i in range(n)]
def kenarli(n,x,y,s):
    "alt kenarı [(x,y),(x+s,y)] olan düzgün n-gen"
    pts=[(x,y),(x+s,y)]
    for i in range(1,n-1):pts.append(P(pts[-1],s,360*i/n))
    return pts
def centik(p,q,n=1,c=K,t=.5,L=4.5):
    m=ara(p,q,t);d=math.dist(p,q);ux,uy=(q[0]-p[0])/d,(q[1]-p[1])/d;o=''
    for i in range(n):
        k=(i-(n-1)/2)*3.6;x,y=m[0]+ux*k,m[1]+uy*k
        o+=ln((x-uy*L,y+ux*L),(x+uy*L,y-ux*L),c,1.6)
    return o
def pok(p,q,n=1,c=CV,t=.5,b=4):
    "paralellik oku"
    m=ara(p,q,t);d=math.dist(p,q);ux,uy=(q[0]-p[0])/d,(q[1]-p[1])/d;o=''
    for i in range(n):
        k=(i-(n-1)/2)*4.6;x,y=m[0]+ux*k,m[1]+uy*k
        pts=[(x-ux*b-uy*b,y-uy*b+ux*b),(x+ux*1.5,y+uy*1.5),(x-ux*b+uy*b,y-uy*b-ux*b)]
        o+='<polyline points="%s" fill="none" stroke="%s" stroke-width="1.6"/>'%(' '.join('%.1f,%.1f'%v for v in pts),c)
    return o
def kes(p,q,c=K,w=1.6,d='5 3'):return ln(p,q,c,w,d)
def cember(c,r,k=K,w=1.8,f='none'):return f'<circle cx="{c[0]:.1f}" cy="{c[1]:.1f}" r="{r}" fill="{f}" stroke="{k}" stroke-width="{w}"/>'
def cizgi(pts,c,w=2.4,d=''):
    return '<polyline points="%s" fill="none" stroke="%s" stroke-width="%s" stroke-linejoin="round"%s/>'%(' '.join('%.1f,%.1f'%p for p in pts),c,w,f' stroke-dasharray="{d}"' if d else '')
def egri(f,a,b,X,Y,c,w=2.4,d='',n=90):return cizgi([(X(a+(b-a)*i/n),Y(f(a+(b-a)*i/n))) for i in range(n+1)],c,w,d)
def S(x,y,w,h,o):return svg(x,y,w,h,o)

# ================= 1. Çokgende açı ve köşegen =================
H=duz(7,(82,82),78)
o=''
for i in range(1,6):
    T=(H[0],H[i],H[i+1])
    o+=cok(T,['#e3e9ff','#f4f6ff'][i%2],'none',0)
    a,b,c=math.dist(T[1],T[2]),math.dist(T[0],T[2]),math.dist(T[0],T[1])
    I=tuple((a*T[0][j]+b*T[1][j]+c*T[2][j])/(a+b+c) for j in (0,1))
    o+=yazi(I,str(i),XR,12)
for i in range(2,6):o+=kes(H[0],H[i])
o+=cok(H,k=K)
kos=sum(1 for i in range(7) for j in range(i+1,7) if (j-i)%7 not in (1,6))
assert kos==14==7*4//2 and len(range(2,6))==7-3 and (7-2)*180==900
C=(322,83);B=duz(5,C,50)
dis=[]
for i in range(5):
    p,v=B[i-1],B[i];u=((v[0]-p[0])/math.dist(p,v),(v[1]-p[1])/math.dist(p,v));q=(v[0]+u[0]*36,v[1]+u[1]*36);s=B[(i+1)%5]
    o+=kes(v,q,K,1.5,'4 3')+yay(v,q,s,17,CV)
    dis.append(180-derece(v,p,s))
assert all(yakin(d,72) for d in dis) and yakin(sum(dis),360)
o+=cok(B,k=K)+yazi(C,'360°',CV,17)
u1=S(0,0,420,165,o)
r1=f'iç toplam:<br>(n − 2) · 180°<br>dış toplam: {cv("360°")}<br>köşegen: {fr("n(n − 3)","2")}'
def yedi():
    H=duz(7,(50,50),47);o=''
    for i in range(7):
        for j in range(i+2,7):
            if not(i==0 and j==6):o+=ln(H[i],H[j],XR,1.1)
    return S(0,0,100,95,o+cok(H,k=K))
g13=duz(13,(48,48),46)
assert 1980/180==11 and (13-2)*180==1980
o13=S(0,0,96,95,cok(g13,'#eef1ff',K,2)+yazi((48,48),'1980°',CV,14))
def bes(hepsi):
    B=duz(5,(27,26),23);o=cok(B,k=K,w=1.8)
    cif=[(0,2),(0,3),(1,3),(1,4),(2,4)];assert len(cif)==5*2//2
    for i,j in (cif if hepsi else [(1,4)]):o+=ln(B[i],B[j],YR if hepsi else KR,1.4)
    if not hepsi:o+=nokta(B[1],KR,True,4)+nokta(B[4],KR,True,4)
    return S(0,0,54,49,o)
B1=kutu(1,'Çokgende Açı ve Köşegen',u1,r1,'Bir köşeden n − 3 köşegen çıkar.',
 ('yedigen',yedi(),'(7 − 2) · 180° = 900°',f'{fr("7 · 4","2")} = {cv("14 köşegen")}'),
 ('iç toplam 1980°, n = ?',o13,'1980 ÷ 180 = 11 = n − 2',cv('n = 13')),
 (bes(False),'5 · 2 = 10<br>köşegen',bes(True),'5 · 2 / 2 = 5','yan'))

# ================= 2. Düzgün çokgen =================
o=''
for n,x,s in ((3,4,60),(4,116,54),(5,231,46),(6,345,40)):
    pts=kenarli(n,x,112,s);V=pts[1];E=(V[0]+38,V[1]);ic=180-360/n;d=360/n
    assert yakin(derece(V,pts[0],pts[2%n]),ic) and yakin(derece(V,E,pts[2%n]),d)
    o+=cok(pts,'#f7f8ff',K,2.2)+kes(V,E,K,1.5,'4 3')+yay(V,pts[0],pts[2%n],13,XR)+yay(V,E,pts[2%n],16,CV)
    o+=yazi(P(V,27 if n==3 else 28,180-ic/2),f'{ic:g}°',XR,12)+yazi(P(V,31,d/2),f'{d:g}°',CV,12)
    o+=yazi((x+s/2,132),f'n = {n}',K,13)
o+=yazi((50,12),'mavi: iç açı',XR,12)+yazi((175,12),'turuncu: dış açı',CV,12)
u2=S(-4,0,440,143,o)
r2=f'{cv("dış açı")} = {fr("360°","n")}<br><br>{x_("iç")} + {cv("dış")} = 180°'
V=(100,70);E=(190,70);Q=P(V,86,24)
assert yakin(derece(V,(10,70),Q),156) and yakin(derece(V,E,Q),24) and 360/24==15
o=ln((10,70),V,K,2.4)+ln(V,Q,K,2.4)+kes(V,E,K,1.5,'4 3')+yay(V,(10,70),Q,17,XR)+yay(V,E,Q,42,CV)
o+=yazi((88,38),'156°',XR,13)+yazi(P(V,62,11.5),'24°',CV,12)
o61=S(5,22,190,56,o)
def altigen():
    o='';V=(52,54);s=27;top=0
    for a in (90,210,330):
        H=duz(6,P(V,s,a),s,a+180)
        assert min(math.dist(V,p) for p in H)<1e-6
        o+=cok(H,'#eef1ff',K,2)
    for a in (90,210,330):
        o+=yay(V,P(V,s,a-60),P(V,s,a+60),8,CV)+yazi(P(V,24,a),'120°',CV,11)
    assert 3*120==360
    return S(2,0,100,96,o)
def uc_bes(bosluk):
    V=(34,34);s=21;o=''
    for k in range(3):
        a=90+36+k*108  # beşgenin V'deki ilk kenar yönü
        pts=[V,P(V,s,a)]
        for i in range(1,4):pts.append(P(pts[-1],s,a+72*i))
        assert yakin(math.dist(pts[-1],V),s) and yakin(derece(V,pts[1],pts[-1]),108)
        o+=cok(pts,'#eef1ff',K,1.6)
    if bosluk:o+=yay(V,P(V,s,90),P(V,s,126),19,CV).replace('fill-opacity=".18"','fill-opacity=".9"')
    return S(-2,0,72,70,o)
assert 3*108==324 and 360-324==36
B2=kutu(2,'Düzgün Çokgen',u2,r2,'Önce dış açıyı bul.',
 ('iç açı 156°, n = ?',o61,f'180° − 156° = {cv("24°")}',f'360 ÷ 24 = {cv("15 kenar")}'),
 ('altıgen döşer mi?',altigen(),'3 · 120° = 360°',cv('→ boşluk yok')),
 (uc_bes(False),'beşgen de<br>döşer',uc_bes(True),f'3 · 108° = 324°,<br>{cv("36° boşluk")}','yan'))

# ================= 3. Dörtgen ailesi =================
def sek(tur,c,f='#fff',k=1.0):
    x,y=c
    Q=lambda *v:[(x+a*k,y+b*k) for a,b in v]
    pts={'dortgen':Q((-30,14),(34,17),(20,-17),(-18,-10)),'yamuk':Q((-34,16),(34,16),(14,-16),(-22,-16)),
         'par':Q((-36,16),(20,16),(36,-16),(-20,-16)),'delt':Q((0,-18),(-22,-4),(0,19),(22,-4)),
         'dik':Q((-30,16),(30,16),(30,-16),(-30,-16)),'eskenar':Q((-34,0),(0,18),(34,0),(0,-18)),
         'kare':Q((-18,18),(18,18),(18,-18),(-18,-18))}[tur]
    A=pts;o=cok(A,f,K,1.8);L=[math.dist(A[i],A[(i+1)%4]) for i in range(4)]
    if tur=='yamuk':o+=pok(A[0],A[1])+pok(A[3],A[2])
    if tur=='par':o+=pok(A[0],A[1])+pok(A[3],A[2])+pok(A[1],A[2],2)+pok(A[0],A[3],2)
    if tur in('dik','kare'):
        for i in range(4):
            assert yakin(derece(A[i],A[i-1],A[(i+1)%4]),90);o+=da(A[i],A[i-1],A[(i+1)%4],6)
    if tur in('eskenar','kare'):
        assert max(L)-min(L)<1e-6
        for i in range(4):o+=centik(A[i],A[(i+1)%4],1,CV,L=4)
    if tur=='delt':
        assert yakin(L[0],L[3]) and yakin(L[1],L[2]) and not yakin(L[0],L[1])
        for i,n in ((0,1),(3,1),(1,2),(2,2)):o+=centik(A[i],A[(i+1)%4],n,CV,L=4)
    return o
o=''
ag={'dortgen':(200,20,'Dörtgen'),'yamuk':(50,84,'Yamuk'),'par':(200,84,'Paralelkenar'),'delt':(350,84,'Deltoit'),
    'dik':(115,150,'Dikdörtgen'),'eskenar':(285,150,'Eşkenar dörtgen'),'kare':(200,218,'Kare')}
for t,(x,y,ad) in ag.items():
    o+=sek(t,(x,y),'#eef1ff')+yazi((x,y+29),ad,K,12)
for p,q in (((160,25),(68,61)),((200,57),(200,67)),((240,25),(332,62)),((161,91),(129,128)),((239,91),(271,128)),((125,189),(174,212)),((275,189),(226,212))):
    o+=okuc(p,q,XR,1.6,7)
u3=S(0,-2,400,256,o).replace('width="400" height="256"','width="378" height="242"')
r3=('<span style="font-size:17px">Kare ⊂ Dikdörtgen<br>⊂ Paralelkenar<br><br>Kare ⊂ Eşkenar dörtgen<br>⊂ Paralelkenar</span>')
def diko():
    A=[(20,85),(160,85),(160,10),(20,10)];o=cok(A,k=K)
    for i in range(4):
        r=da(A[i],A[i-1],A[(i+1)%4],11)
        o+=r.replace('stroke="#333" stroke-width="1.2"',f'stroke="{CV}" stroke-width="2.4"') if i==0 else r
    return S(14,4,152,88,o+pok(A[0],A[1],1,K)+pok(A[3],A[2],1,K)+pok(A[1],A[2],2,K)+pok(A[0],A[3],2,K))
def eskk():
    A=[(10,90),(80,90),P((80,90),70,60),P((10,90),70,60)]
    assert all(yakin(math.dist(A[i],A[(i+1)%4]),70) for i in range(4))
    o=cok(A,k=K)+ln(A[0],A[1],CV,3.4)+ln(A[0],A[3],CV,3.4)
    for i in range(4):o+=centik(A[i],A[(i+1)%4])
    return S(4,24,116,72,o)
def dlt(kose_=True):
    A=[(34,4),(8,24),(34,66),(60,24)];o=cok(A,k=K,w=1.8)+ln(A[0],A[2],XR,1.4)+ln(A[1],A[3],XR,1.4)+da((34,24),A[3],A[2],6)
    for i,n in ((0,1),(3,1),(1,2),(2,2)):o+=centik(A[i],A[(i+1)%4],n,L=3.5)
    assert yakin((A[2][0]-A[0][0])*(A[3][0]-A[1][0])+(A[2][1]-A[0][1])*(A[3][1]-A[1][1]),0)
    return S(2,0,64,70,o).replace('width="64" height="70"','width="48" height="52"')
B3=kutu(3,'Dörtgen Ailesi',u3,r3,'Ok yönünde özellik eklenir.',
 ('bir açısı 90° ise?',diko(),'4 açı da 90°',cv('dikdörtgen')),
 ('komşu kenarlar eşitse?',eskk(),'4 kenar eşit',cv('eşkenar dörtgen')),
 (dlt(),'köşegenler dik:<br>kesin eşkenar<br>dörtgen',dlt(),'deltoit de<br>olabilir','yan'),cls='w400')

# ================= 4. Köşegenler =================
def kosegenli(tur,A,o_=''):
    o=cok(A,'#f7f8ff',K,2.2)+ln(A[0],A[2],XR,1.8)+ln(A[1],A[3],YR,1.8)
    O=ara(A[0],A[2],.5);assert math.dist(O,ara(A[1],A[3],.5))<1e-6
    d1,d2=math.dist(A[0],A[2]),math.dist(A[1],A[3])
    dik=yakin((A[2][0]-A[0][0])*(A[3][0]-A[1][0])+(A[2][1]-A[0][1])*(A[3][1]-A[1][1]),0)
    assert yakin(d1,d2)==(tur in('dik','kare')) and dik==(tur in('esk','kare'))
    es=yakin(d1,d2)
    for i in range(4):o+=centik(O,A[i],1 if es else 1+i%2,K,.55)
    if dik:o+=da(O,A[2],A[1],8)
    if tur=='esk':
        a,b,c=A[0],A[1],A[3]
        assert yakin(derece(a,b,A[2]),derece(a,A[2],c))
        o+=yay(a,b,A[2],24,CV)+yay(a,A[2],c,24,CV)
    return o
def koy(x,y,ad,ozl):return yazi((x,y),ad,K,13)+yazi((x,y+16),ozl,CV,12)
o=kosegenli('par',[(20,88),(150,88),(190,10),(60,10)])+koy(105,103,'Paralelkenar','ortalar')
o+=kosegenli('esk',[(232,49),(327,91),(422,49),(327,7)])+koy(327,103,'Eşkenar dörtgen','dik ortalar, açıortay')
o+=kosegenli('dik',[(30,222),(180,222),(180,142),(30,142)])+koy(105,237,'Dikdörtgen','eşit, ortalar')
o+=kosegenli('kare',[(285,224),(369,224),(369,140),(285,140)])+koy(327,237,'Kare','eşit, dik ortalar')
u4=S(0,0,440,262,o).replace('width="440" height="262"','width="420" height="250"')
r4=f'Hepsinde köşegenler<br>birbirini ortalar<br><br>komşu iki açı: {cv("180°")}'
A=(10,90);B=(160,90);Dd=P(A,82,70);Cc=(B[0]+Dd[0]-A[0],Dd[1])
assert yakin(derece(A,B,Dd),70) and yakin(derece(B,A,Cc),110) and 70+110==180
o=cok([A,B,Cc,Dd],k=K)+yay(A,B,Dd,18,XR)+yay(B,Cc,A,16,XR)+yazi(P(A,31,35),'x',XR,13)+yazi((132,68),'x + 40°',XR,12)
o41=S(4,6,190,90,o)
s=12;A=(30,100);Dd=P(A,7*s,65);Cc=(Dd[0]+12*s,Dd[1]);B=(A[0]+12*s,A[1]);E=(Dd[0]+7*s,Dd[1])
assert yakin(math.dist(A,Dd),7*s) and yakin(math.dist(Dd,Cc),12*s) and yakin(math.dist(Dd,E),7*s) and yakin(math.dist(E,Cc),5*s)
assert yakin(derece(A,Dd,E),derece(A,E,B)) and yakin(derece(E,A,Dd),derece(A,E,B))
o=cok([A,B,Cc,Dd],k=K)+ln(A,E,XR,2)+yay(A,B,E,21,CV)+yay(A,E,Dd,21,CV)+yay(E,Dd,A,16,CV)+ln(E,Cc,CV,3.4)+nokta(E,K,True,3)
o+=kenar(A,Dd,mer([A,B,Cc]),'7',K,10)+yazi(ara(Dd,E,.5)[0:1]+(Dd[1]-9,),'7')+yazi((ara(E,Cc,.5)[0],Dd[1]-9),'?',CV,14)
o+=yazi((A[0]-9,A[1]+6),'A')+yazi((B[0]+9,B[1]+6),'B')+yazi((Cc[0]+9,Cc[1]-6),'C')+yazi((Dd[0]-9,Dd[1]-6),'D')+yazi((E[0],E[1]-10),'E')
o+=yazi((ara(A,B,.5)[0],A[1]+11),'12')
o42=S(8,0,224,118,o)
def ph():
    A=[(4,50),(74,50),(98,6),(28,6)]
    assert not yakin(math.dist(A[0],A[2]),math.dist(A[1],A[3]))
    return S(0,0,102,56,cok(A,k=K,w=1.8)+ln(A[0],A[2],KR,1.6)+ln(A[1],A[3],KR,1.6))
def dk():
    A=[(16,58),(96,58),(96,-2),(16,-2)]
    assert yakin(math.dist(A[0],A[2]),100) and yakin(math.hypot(6,8),10)
    o=cok(A,k=K,w=1.8)+ln(A[0],A[2],CV,2)+da(A[1],A[0],A[2],8)+yazi((56,68),'8')+yazi((7,28),'6')+yazi((45,21),'10',CV)
    return S(0,-6,104,82,o).replace('width="104" height="82"','width="96" height="76"')
B4=kutu(4,'Paralelkenar Ailesinde Köşegen',u4,r4,'Köşegenler eşitse: dikdörtgen ya da kare.',
 ('komşu açı farkı 40°',o41,'x + x + 40° = 180°',cv('x = 70°, diğeri 110°')),
 ('[AE] açıortay, |EC| = ?',o42,'|DE| = |AD| = 7',f'|EC| = 12 − 7 = {cv("5")}'),
 (ph(),'köşegenler hep eşit',dk(),f'dikdörtgende<br>eşit:<br>√(6² + 8²)<br>= {cv("10")}','yan'))

# ================= 5. Yamuk ve deltoit =================
# ikizkenar yamuk
A=(4,180);B=(164,180);Cc=(126,45);Dd=(42,45)
assert yakin(math.dist(A,Dd),math.dist(B,Cc)) and yakin(math.dist(A,Cc),math.dist(B,Dd))
al=derece(A,B,Dd);assert yakin(al,derece(B,A,Cc)) and yakin(derece(Dd,A,Cc),180-al)
o=cok([A,B,Cc,Dd],'#f7f8ff',K,2.2)+kes(A,Cc,XR,1.8)+kes(B,Dd,XR,1.8)+centik(A,Dd,1,CV)+centik(B,Cc,1,CV)
o+=yay(A,B,Dd,15,CV)+yay(B,Dd,A,15,CV)+yay(Dd,A,Cc,13,XR)
o+=yazi(P(A,28,22),'α',CV,14)+yazi(P(B,28,158),'α',CV,14)+yazi((45,31),'180° − α',XR,12)+yazi((84,200),'ikizkenar yamuk',K,12)
# dik yamuk
A=(196,180);B=(282,180);Cc=(248,45);Dd=(196,45)
o+=cok([A,B,Cc,Dd],'#f7f8ff',K,2.2)+ln(A,Dd,CV,3.6)+da(A,B,Dd,10)+da(Dd,A,Cc,10)+yazi((185,112),'h',CV,15)+yazi((237,200),'dik yamuk',K,12)
# deltoit
A=(366,12);Bb=(308,62);Cc=(366,178);Dd=(424,62);E=(366,62)
assert yakin(math.dist(A,Bb),math.dist(A,Dd)) and yakin(math.dist(Cc,Bb),math.dist(Cc,Dd)) and yakin(math.dist(Bb,E),math.dist(E,Dd))
o+=cok([A,Bb,Cc,Dd],'#f7f8ff',K,2.2)+ln(A,Cc,XR,1.8)+ln(Bb,Dd,YR,1.8)+da(E,Dd,Cc,9)+centik(Bb,E,1,CV)+centik(E,Dd,1,CV)
o+=yazi((366,2),'A')+yazi((298,62),'B')+yazi((366,188),'C')+yazi((434,62),'D')+yazi((366,206),'deltoit',K,12)
u5=S(0,-6,442,220,o)
r5=f'ikizkenar yamuk:<br>köşegenler eşit<br><br>deltoit:<br>{cv("AC ⊥ BD")}'
s=13;A=(16,70);B=(16+14*s,70);Dd=(16+3*s,70-4*s);Cc=(16+11*s,70-4*s);F=(Dd[0],70);G=(Cc[0],70)
assert yakin(math.dist(A,Dd),5*s) and yakin(math.dist(B,Cc),5*s) and yakin(math.dist(Dd,Cc),8*s) and math.sqrt(25-9)==4 and (14+8)/2*4==44
o=cok([A,B,Cc,Dd],k=K)+kes(Dd,F)+kes(Cc,G)+da(F,B,Dd,7)+da(G,A,Cc,7)
o+=yazi(((Dd[0]+Cc[0])/2,9),'8')+yazi((24,41),'5')+yazi((B[0]-8,41),'5')+yazi((ara(A,F,.5)[0],81),'3',CV)+yazi((ara(G,B,.5)[0],81),'3',CV)+yazi((107,81),'8')+yazi((Dd[0]+9,46),'h',CV,13)
o+=ln((A[0],96),(91,96),GRI,1.2)+ln((123,96),(B[0],96),GRI,1.2)+ln((A[0],91),(A[0],101),GRI,1.2)+ln((B[0],91),(B[0],101),GRI,1.2)+yazi((107,96),'14')
o51=S(2,0,212,104,o)
s=11;E=(80,45);A=(80,45-3*s);Bb=(80-6*s,45);Dd=(80+6*s,45);Cc=(80,45+6*s)
assert yakin(math.dist(A,Cc),9*s) and yakin(math.dist(Bb,Dd),12*s) and yakin(math.dist(A,Bb)/s,3*math.sqrt(5))
o=cok([A,Bb,Cc,Dd],k=K)+ln(A,Cc,XR,1.6)+ln(Bb,Dd,YR,1.6)+da(E,Dd,Cc,7)+ln(A,Bb,CV,3.4)
o+=yazi((73,31),'3')+yazi((48,55),'6')+yazi((42,19),'?',CV,15)+yazi((80,3),'A')+yazi((5,45),'B')+yazi((80,121),'C')+yazi((155,45),'D')+yazi((88,55),'E')
o52=S(0,-4,160,133,o).replace('height="133"','height="116"').replace('width="160"','width="140"')
def dlt2(dogru):
    A=(48,4);B=(10,24);Cc=(48,70);Dd=(86,24);E=(48,24);c=YR if dogru else KR
    o=cok([A,B,Cc,Dd],k=K,w=1.8)+ln(A,Cc,XR,1.4)+ln(B,Dd,XR,1.4)+centik(B,E,1,c)+centik(E,Dd,1,c)
    if not dogru:o+=centik(A,E,2,KR)+centik(E,Cc,2,KR)
    for q,h in (((48,-5),'A'),((2,24),'B'),((48,80),'C'),((95,24),'D'),((57,15),'E')):o+=yazi(q,h,K,12)
    assert not yakin(math.dist(A,E),math.dist(E,Cc))
    return S(-4,-13,106,101,o).replace('width="106" height="101"','width="94" height="90"')
B5=kutu(5,'Yamuk ve Deltoit',u5,r5,'Dik yamukta dik bacak yüksekliktir.',
 ('yamuk: h, alan?',o51,f'{fr("14 − 8","2")} = 3, &nbsp;h = √(25 − 9) = 4',f'alan = {fr("14 + 8","2")} · 4 = {cv("44")}'),
 ('deltoit: |AB| = ?',o52,'|AB| = √(3² + 6²)',f'= √45 = {cv("3√5")}'),
 (dlt2(False),'iki köşegen<br>de ortalanır',dlt2(True),'yalnız BD<br>ortalanır','yan'))

# ================= 6. Dörtgende alan =================
X=(118,118)
A=(X[0]-112,X[1]);Cc=(X[0]+118,X[1]);Bb=P(X,112,70);Dd=P(X,100,250)
Q=[A,Dd,Cc,Bb]
o=cok(Q,'#f7f8ff',K,2.4)+ln(A,Cc,XR,3)+ln(Bb,Dd,YR,3)+yay(X,Cc,Bb,24,CV)
o+=yazi((X[0]+39,X[1]-26),'θ',CV,17)+yazi((58,X[1]-11),'e',XR,17)+yazi((X[0]-27,X[1]+52),'f',YR,17)
assert yakin(derece(X,Cc,Bb),70)
# paralelkenar
p=[(268,82),(378,82),(402,27),(292,27)]
o+=cok(p,'#eef1ff',K,2)+kes(p[3],(292,82),CV,1.8)+da((292,82),p[1],p[3],7)+yazi((302,55),'h',CV,13)+yazi((323,93),'a',XR,13)+yazi((335,111),'a · h',K,14)
t=[(256,203),(406,203),(372,148),(286,148)]
o+=cok(t,'#eef1ff',K,2)+kes(t[3],(286,203),CV,1.8)+da((286,203),t[1],t[3],7)+yazi((296,176),'h',CV,13)+yazi((331,214),'a',XR,13)+yazi((329,139),'c',XR,13)+yazi((331,233),'(a + c)/2 · h',K,14)
u6=S(0,8,410,236,o)
r6=f'A = ½ · e · f · sin θ<br><br>θ = 90° →<br>{cv("A = e · f / 2")}'
s=15;X=(80,55);E1=P(X,4.6*s,0);E2=P(X,3.4*s,180);F1=P(X,4.8*s,150);F2=P(X,5.2*s,-30)
assert yakin(math.dist(E1,E2),8*s) and yakin(math.dist(F1,F2),10*s) and yakin(derece(X,E1,F1),150) and yakin(.5*8*10*math.sin(math.radians(150)),20)
o=cok([E1,F1,E2,F2],k=K)+ln(E1,E2,XR,2)+ln(F1,F2,YR,2)+yay(X,E1,F1,14,CV)+yazi((X[0]+14,X[1]-37),'150°',CV,12)
o+=yazi((E1[0]+9,E1[1]),'e',XR,13)+yazi((F1[0]-8,F1[1]-5),'f',YR,13)
o61b=S(6,8,168,92,o)
s=8.5;X=(80,62);E1=(X[0]-8*s,X[1]);E2=(X[0]+8*s,X[1]);F1=(X[0],X[1]-6*s);F2=(X[0],X[1]+6*s)
assert all(yakin(math.dist(a,b),10*s) for a in(E1,E2) for b in(F1,F2)) and 16*12/2==96
o=cok([E1,F1,E2,F2],k=K)+ln(E1,E2,XR,1.8)+ln(F1,F2,YR,1.8)+da(X,E2,F2,7)+yazi((34,31),'10')+yazi((46,71),'8',XR)+yazi((88,37),'6',YR)
o62=S(8,8,144,108,o)
def kr_(c):
    A=[(8,52),(50.4,52),(50.4,9.6),(8,9.6)];d=math.dist(A[0],A[2]);assert yakin(d,60,.1)
    return S(2,4,56,54,cok(A,k=K,w=1.8)+ln(A[0],A[2],c,2)+yazi((23,24),'10',c))
assert 10**2/2==50
B6=kutu(6,'Dörtgende Alan',u6,r6,'Kare, eşkenar dörtgen ve deltoitte θ = 90°.',
 ('e = 8, f = 10, θ = 150°',o61b,'sin 150° = ½',f'½ · 8 · 10 · ½ = {cv("20")}'),
 ('kenar 10, e = 16',o62,'√(10² − 8²) = 6 → f = 12',f'{fr("16 · 12","2")} = {cv("96")}'),
 (kr_(KR),'alan = 10² = 100',kr_(YR),'10² / 2 = 50','yan'))

# ================= 7. Serpilme =================
def kor(pts):
    n=len(pts);mx=sum(p[0] for p in pts)/n;my=sum(p[1] for p in pts)/n
    return sum((a-mx)*(b-my) for a,b in pts)/math.sqrt(sum((a-mx)**2 for a,_ in pts)*sum((b-my)**2 for _,b in pts))
xs=range(1,10)
V=[list(zip(xs,[1.5,2.6,2.8,4.4,4.6,6.3,6.4,8.2,8.6])),
   list(zip(xs,[8.7,7.9,7.6,6.0,5.9,4.1,4.0,2.2,1.6])),
   list(zip(xs,[5,8,2,6.5,4,7,2.5,7.5,4.7])),
   list(zip(xs,[1.5,4.2,6.4,7.9,8.5,7.9,6.4,4.2,1.5]))]
o='';rs=[]
for i,(pts,ad,rr) in enumerate(zip(V,('pozitif','negatif','ilişki yok','eğrisel'),('r > 0','r < 0','r ≈ 0','r ≈ 0'))):
    x0=6+i*111;X=lambda v:x0+v*9.4;Y=lambda v:90-v*9.2
    o+=okuc((x0,90),(x0+99,90),EKS,1.3,6)+okuc((x0,90),(x0,3),EKS,1.3,6)
    cz=[(X(a),Y(b)) for a,b in pts]
    for q in cz:o+=nokta(q,XR,True,3.4)
    rs.append(kor([((q[0]-x0)/9.4,(90-q[1])/9.2) for q in cz]))
    o+=yazi((x0+50,103),ad,K,12)+yazi((x0+50,119),rr,CV,13)
assert rs[0]>.9 and rs[1]<-.9 and abs(rs[2])<.1 and abs(rs[3])<.1,rs
o+=yazi((220,141),'güç: |r|',K,13)
X=lambda v:10+v*420
for a,b,ad,f,c in ((0,.3,'çok zayıf','#e3e9ff',K),(.3,.5,'zayıf','#b9c7fb',K),(.5,.7,'orta','#6d84ec','#fff'),(.7,1,'güçlü','#1e3fd8','#fff')):
    o+=rc(X(a),152,X(b)-X(a),30,f,K)+yazi(((X(a)+X(b))/2,167),ad,c,12)
for v in (0,.3,.5,.7,1):o+=yazi((X(v),195),sayiyaz(v),K,12)
u7=S(0,0,442,203,o)
r7=f'−1 ≤ r ≤ 1<br><br>işaret: {cv("yön")}<br>|r|: {cv("güç")}'
arac=[(1,90),(3,74),(5,58),(7,45),(9,30)];ra=kor(arac);assert -1<=ra<-.99
X=lambda v:34+v*16;Y=lambda v:98-(v-20)*1.1
o=okuc((34,98),(196,98),EKS,1.3,6)+okuc((34,98),(34,12),EKS,1.3,6)+yazi((208,98),'yaş',XR,11)+yazi((34,4),'bin TL',YR,11)
for a,b in arac:o+=nokta((X(a),Y(b)),CV,True,4)+yazi((X(a),110),str(a),K,11)+ln((31,Y(b)),(37,Y(b)),EKS,1.2)+yazi((19,Y(b)),str(b),K,11)
o71=S(4,-4,218,122,o).replace('width="218" height="122"','width="204" height="114"').replace('font-size="11"','font-size="12"')
assert abs(-.6)>.35
s_=SD(-1,1,206,6);o=s_.eksen(0,(-1,-.6,0,.35,1),(-1,0,1),12)+nokta((s_.X(0),0),K)+nokta((s_.X(-.6),0),CV,True,5.5)+nokta((s_.X(.35),0),MOR,True,5.5)
o+=okuc((s_.X(0),-15),(s_.X(-.6),-15),CV,2.2)+okuc((s_.X(0),-15),(s_.X(.35),-15),MOR,2.2)+yazi((s_.X(-.3),-28),'0,6',CV,12)+yazi((s_.X(.175),-28),'0,35',MOR,12)
o+=yazi((s_.X(-.6),17),'−0,6',CV,12)+yazi((s_.X(.35),17),'0,35',MOR,12)
o72=S(0,-40,214,68,o)
def kut(x,y,s,c=K):return rc(x-25,y-11,50,22,'#fff',c,5)+yazi((x,y),s,c,11)
def sema(dogru):
    if not dogru:o=kut(30,22,'el')+kut(130,22,'okuma')+okuc((57,22),(103,22),KR,2.2)+yazi((80,9),'r = 0,8',K,11);return S(0,0,158,36,o)
    o=kut(80,12,'yaş',YR)+kut(30,42,'el')+kut(130,42,'okuma')+okuc((55,18),(38,30),YR,2.2)+okuc((105,18),(122,30),YR,2.2)
    return S(0,0,158,54,o)
B7=kutu(7,'Serpilme ve Korelasyon',u7,r7,'r yüzde değildir, neden göstermez.',
 ('araç yaşı – fiyatı',o71,'yaş artar, fiyat düşer',f'negatif, güçlü {cv("(r ≈ −1)")}','yalnız 5 araç: genelleme yapma'),
 ('−0,6 mı 0,35 mi güçlü?',o72,'|−0,6| = 0,6 > 0,35',cv('−0,6 daha güçlü')),
 (sema(False),'büyük el hızlı okutur',sema(True),'ikisini de yaş artırır'))

# ================= 8. Birim çember =================
O=(175,128);R=100;Pn=P(O,R,60);F=(Pn[0],O[1])
assert yakin((F[0]-O[0])/R,.5) and yakin((O[1]-Pn[1])/R,math.sqrt(3)/2) and yakin(derece(O,F,Pn),60)
o=okuc((O[0]-R-6,O[1]),(O[0]+R+8,O[1]),EKS,1.3,6)+okuc((O[0],O[1]+R+6),(O[0],O[1]-R-8),EKS,1.3,6)+cember(O,R,K,2)
o+=ln(O,Pn,K,2)+ln(O,F,XR,4.5)+ln(F,Pn,YR,4.5)+da(F,O,Pn,8)+yay(O,F,Pn,20,CV)+nokta(Pn,CV,True,5.5)
o+=yazi((O[0]+28,O[1]-13),'θ',CV,13)+yazi((O[0]+27,O[1]+13),'cos θ',XR,12)+yazi((O[0]+68,O[1]-43),'sin θ',YR,11)
o+=yazi((Pn[0]+6,Pn[1]-9),'P(cos θ, sin θ)',CV,12,'start')
o+=yazi((O[0]+R+12,O[1]-10),'0°',K,11,'start')+yazi((O[0],O[1]-R-20),'90° = π/2',K,11)+yazi((O[0]-R-10,O[1]-11),'180° = π',K,11,'end')+yazi((O[0],O[1]+R+17),'270° = 3π/2',K,11)
for dx,dy,a,b in ((122,-66,'I','hepsi +'),(-48,-42,'II','sin +'),(-47,32,'III','tan, cot +'),(48,32,'IV','cos +')):
    o+=yazi((O[0]+dx,O[1]+dy),a,MOR,12)+yazi((O[0]+dx,O[1]+dy+15),b,MOR,10.5)
assert (-100)%360==260
o+=yazi((392,48),'saatin tersi: +',CV,11.5)+yazi((392,65),'saat yönü: −',MOR,11.5)+yazi((392,88),'−100° → 260°',K,11.5)
tab=[('x','30°','45°','60°'),('sin','½','√2/2','√3/2'),('cos','√3/2','√2/2','½'),('tan','√3/3','1','√3')]
for d,a in zip((30,45,60),range(1,4)):
    r=math.radians(d);dg={'½':.5,'√2/2':2**.5/2,'√3/2':3**.5/2,'√3/3':3**.5/3,'1':1,'√3':3**.5}
    assert all(yakin(dg[tab[i][a]],f(r)) for i,f in ((1,math.sin),(2,math.cos),(3,math.tan)))
for i,sat in enumerate(tab):
    for j,v in enumerate(sat):
        x=304+(0 if j==0 else 32+(j-1)*37);w=32 if j==0 else 37;y=112+i*28
        o+=rc(x,y,w,28,'#e6eaff' if i==0 or j==0 else '#fff','#8b9be0')+yazi((x+w/2,y+14),v,[K,YR,XR,K][i] if j==0 else K,11)
u8=S(0,-4,448,252,o).replace('width="448" height="252"','width="440" height="247"')
r8=f'180° = π rad<br><br>sin²x + cos²x = 1<br><br>tan x = {fr("sin x","cos x")}'
assert 1110-3*360==30
O=(48,48);sp_=[P(O,12+32*t/1110,t) for t in range(0,1111,6)]
o=ln(O,P(O,50,0),GRI,1.4)+cizgi(sp_,XR,1.8)+ln(O,sp_[-1],CV,2.6)+nokta(sp_[-1],CV,True,4)+yazi((103,23),'30°',CV,12)+yazi((12,7),'3 tur',XR,11)
o81=S(-8,-2,128,96,o)
s=6.3;O=(62,20);Q=(O[0]-5*s,O[1]+12*s);F=(Q[0],O[1])
assert yakin(math.dist(O,Q),13*s) and yakin(1-25/169,144/169) and yakin((-12/13)/(-5/13),12/5)
o=okuc((8,O[1]),(112,O[1]),EKS,1.3,6)+okuc((O[0],108),(O[0],4),EKS,1.3,6)+cok([O,F,Q],'#fff0e2',K,2)+da(F,O,Q,7)+nokta(Q,CV,True,4.5)
o+=yazi((46,10),'5',XR)+yazi((20,58),'12',YR)+yazi((43,36),'13',CV)+yazi((27,111),'(−5, −12)',K,11)+yazi((120,O[1]),'x',XR,11)+yazi((O[0]+10,6),'y',YR,11)
o82=S(-6,-2,132,122,o)
def c210(dogru):
    O=(38,38);R=30;Q=P(O,R,210 if dogru else 30);c=YR if dogru else KR
    assert yakin(math.sin(math.radians(210)),-.5)
    o=ln((4,38),(72,38),EKS,1.2)+ln((38,4),(38,72),EKS,1.2)+cember(O,R,K,1.6)+ln(O,Q,K,1.6)+ln((Q[0],38),Q,c,3.6)+nokta(Q,c,True,4)
    return S(2,2,72,72,o)
B8=kutu(8,'Birim Çember',u8,r8,'P’nin x’i cos, y’si sin.',
 ('1110° esas ölçü, radyan',o81,'1110° − 3 · 360° = 30°',f'30° · {fr("π","180°")} = {cv(fr("π","6"))}'),
 ('cos x = −5/13, III. bölge',o82,'sin²x = 1 − 25/169 = 144/169',f'sin x = {cv("−12/13")},&nbsp; tan x = {cv("12/5")}'),
 (c210(False),'sin 210° = ½',c210(True),'III. bölge:<br>sin 210° = −½','yan'))

# ================= 9. Grafikler =================
o=''
X=lambda t:30+t*56;Y=lambda v:58-v*36
o+=okuc((30,Y(0)),(398,Y(0)),EKS,1.3,6)+okuc((30,101),(30,10),EKS,1.3,6)
for v,s_ in ((1,'1'),(-1,'−1')):o+=kes((30,Y(v)),(X(2*PI),Y(v)),GRI,1,'2 4')+yazi((15,Y(v)),s_,K,11)
for t,s_ in ((PI/2,'π/2'),(PI,'π'),(3*PI/2,'3π/2'),(2*PI,'2π')):
    o+=ln((X(t),54),(X(t),62),EKS,1.3)+yazi((X(t),108),s_,K,11)
o+=egri(math.sin,0,2*PI,X,Y,YR,2.6)+egri(math.cos,0,2*PI,X,Y,MOR,2.4,'6 4')
o+=yazi((405,30),'sin x',YR,12)+ln((390,43),(420,43),YR,2.6)+yazi((405,76),'cos x',MOR,12)+ln((390,89),(420,89),MOR,2.4,'6 4')+yazi((220,8),'T = 2π,  görüntü [−1, 1]',CV,13)
for f,a,b,y in ((math.sin,-PI/2,PI/2,1),(math.sin,PI/2,3*PI/2,-1),(math.cos,0,PI,-1),(math.cos,PI,2*PI,1)):
    v=[f(a+(b-a)*i/50) for i in range(51)];assert all((q-p)*y>0 for p,q in zip(v,v[1:]))
o+=yazi((220,128),'sin: [−π/2, π/2] artan, [π/2, 3π/2] azalan',YR,12)+yazi((220,145),'cos: [0, π] azalan, [π, 2π] artan',MOR,12)
def tg(x0,f,a,asi,tik,ad,c,d=''):
    X=lambda t:x0+(t-a)*30;Y=lambda v:184-v*13;o=okuc((x0-4,184),(X(a+2*PI)+10,184),EKS,1.3,6)
    for t in asi:o+=kes((X(t),145),(X(t),223),GRI,1.4,'4 3')
    for k in (0,1):
        lo=asi[k];e=math.atan(1/3)
        o+=egri(f,lo+e,lo+PI-e,X,Y,c,2.4,d)
    for t,s_ in tik:o+=ln((X(t),181),(X(t),187),EKS,1.3)+yazi((X(t),234),s_,K,11)
    return '<g transform="translate(0,34)">'+o+yazi((x0+94,133),ad,c,11)+'</g>'
o+=tg(20,math.tan,-PI/2,(-PI/2,PI/2,3*PI/2),((-PI/2,'−π/2'),(0,'0'),(PI/2,'π/2'),(PI,'π'),(3*PI/2,'3π/2')),'tan x: T = π, her aralıkta artan',YR)
o+=tg(236,lambda t:1/math.tan(t),0,(0,PI,2*PI),((0,'0'),(PI/2,'π/2'),(PI,'π'),(3*PI/2,'3π/2'),(2*PI,'2π')),'cot x: T = π, her aralıkta azalan',XR)
u9=S(0,-2,440,280,o)
r9=f'g(x) =<br>k · sin(mx + r) + s<br>en büyük: s + |k|<br>en küçük: s − |k|<br>{cv("T = 2π/|m|")}<br><span style="font-size:14px">tan, cot: T = π/|m|<br>tan, cot görüntü: ℝ</span>'
h=lambda t:5+3*math.cos(PI*t/4)
assert yakin(h(0),8) and yakin(h(4),2) and yakin(h(2),5) and yakin(h(6),5) and yakin(2*PI/(PI/4),8)
X=lambda t:24+t*22;Y=lambda v:92-v*9.5
o=okuc((24,92),(212,92),EKS,1.3,6)+okuc((24,92),(24,6),EKS,1.3,6)+kes((24,Y(5)),(X(8),Y(5)),GRI,1.3)+egri(h,0,8,X,Y,YR)
for v in (2,5,8):o+=ln((21,Y(v)),(27,Y(v)),EKS,1.3)+yazi((12,Y(v)),str(v),K,11)
for t in (2,6,8):o+=ln((X(t),89),(X(t),95),EKS,1.3)+yazi((X(t),105),str(t),K,11)
o+=nokta((X(2),Y(5)),CV,True,4.5)+nokta((X(6),Y(5)),CV,True,4.5)+yazi((218,92),'t',XR,11)+yazi((36,4),'y',YR,11)
o91=S(4,-2,220,114,o)
g=lambda t:2*math.cos(t-PI/6)+1
assert yakin(g(PI/6),3) and yakin(g(7*PI/6),-1) and yakin(g(5*PI/6),0) and yakin(g(3*PI/2),0)
X=lambda t:24+t*29;Y=lambda v:70-v*21
o=okuc((24,Y(0)),(216,Y(0)),EKS,1.3,6)+okuc((24,96),(24,0),EKS,1.3,6)
o+=kes((24,Y(3)),(X(PI/6),Y(3)),GRI,1.2)+kes((24,Y(-1)),(X(7*PI/6),Y(-1)),GRI,1.2)+kes((X(PI/6),Y(3)),(X(PI/6),97),GRI,1.2)+kes((X(7*PI/6),Y(-1)),(X(7*PI/6),97),GRI,1.2)
o+=egri(g,0,2*PI,X,Y,YR)+nokta((X(PI/6),Y(3)),K,True,4)+nokta((X(7*PI/6),Y(-1)),K,True,4)+nokta((X(5*PI/6),Y(0)),CV,True,4.5)+nokta((X(3*PI/2),Y(0)),CV,True,4.5)
o+=yazi((12,Y(3)),'3',K,11)+yazi((11,Y(-1)),'−1',K,11)+yazi((X(PI/6),107),'π/6',K,11)+yazi((X(7*PI/6),107),'7π/6',K,11)+yazi((X(2*PI),107),'2π',K,11)+ln((X(2*PI),Y(0)-3),(X(2*PI),Y(0)+3),EKS,1.3)
o92=S(2,-4,220,118,o)
def kayma(dogru):
    X=lambda t:8+(t+PI/3)*34;Y=lambda v:30-v*22;d=PI/6 if dogru else PI/3;c=YR if dogru else KR
    f=lambda t:math.sin(2*(t+d))
    if dogru:assert all(yakin(f(t),math.sin(2*t+PI/3)) for t in (0,.3,1))
    else:assert not yakin(f(.3),math.sin(.6+PI/3))
    o=ln((4,30),(154,30),EKS,1.2)+ln((X(0),3),(X(0),57),EKS,1.2)+egri(lambda t:math.sin(2*t),-PI/3,PI,X,Y,GRI,1.8,'4 3')+egri(f,-PI/3,PI,X,Y,c,2.4)
    o+=okuc((X(PI/4),5),(X(PI/4-d),5),c,1.8,6)
    return S(0,-2,158,62,o)
B9=kutu(9,'Trigonometrik Grafikler',u9,r9,'cos çift, diğerleri tek. tan, cot kesikli çizgide tanımsız.',
 ('y = 5 + 3cos(πt/4)',o91,f'en büyük {cv("8")}, en küçük {cv("2")}',f'T = 2π ÷ π/4 = {cv("8")}',f'y = 5 → {cv("t = 2, t = 6")}'),
 ('2cos(x − π/6) + 1',o92,'π/6 sağa, 1 yukarı','en büyük 3, en küçük −1',f'sıfırlar {cv("5π/6, 3π/2")}'),
 (kayma(False),'sin(2x + π/3):<br>π/3 sola',kayma(True),'2(x + π/6):<br>π/6 sola'))

# ================= 10. Denklemler =================
o='';al=40
for k,(cx,ad) in enumerate(((74,'sin'),(220,'cos'),(366,'tan'))):
    O=(cx,100);R=54
    o+=ln((cx-R-8,100),(cx+R+8,100),EKS,1.2)+ln((cx,100-R-8),(cx,100+R+8),EKS,1.2)+cember(O,R,K,1.8)
    a2={'sin':180-al,'cos':-al,'tan':180+al}[ad];p,q=P(O,R,al),P(O,R,a2)
    f=getattr(math,ad);assert yakin(f(math.radians(al)),f(math.radians(a2)))
    if ad=='sin':o+=kes((cx-R-10,p[1]),(cx+R+10,p[1]),YR,2)
    if ad=='cos':o+=kes((p[0],100-R-8),(p[0],100+R+8),XR,2)
    if ad=='tan':o+=ln(P(O,R+12,al+180),P(O,R+12,al),MOR,2,'6 4')
    o+=ln(O,p,CV,2.2)+ln(O,q,CV,2.2)+nokta(p,CV,True,5)+nokta(q,CV,True,5)
    if ad=='sin':lab=(((cx+55,52),'α'),((cx-56,50),'π − α'))
    elif ad=='cos':lab=(((cx+57,56),'α'),((cx+56,146),'−α'))
    else:lab=(((cx+60,52),'α'),((cx-50,152),'α + π'))
    for pt,s_ in lab:o+=yazi(pt,s_,CV,13)
    o+=yazi((cx,188),f'{ad} x = {ad} α',K,13)
u10=S(0,26,440,176,o)
r10=f'{y_("sin")}: α + 2kπ,<br>π − α + 2kπ<br>{x_("cos")}: ±α + 2kπ<br>{sp("tan, cot",MOR)}: α + kπ'
X=lambda t:24+t*58;Y=lambda v:48-v*36
o=okuc((24,48),(216,48),EKS,1.3,6)+okuc((24,90),(24,2),EKS,1.3,6)+kes((24,Y(.5)),(X(PI),Y(.5)),CV,1.6)+egri(lambda t:math.sin(2*t),0,PI,X,Y,YR)
for t,s_ in ((PI/12,'π/12'),(5*PI/12,'5π/12')):
    assert yakin(math.sin(2*t),.5);o+=kes((X(t),Y(.5)),(X(t),90),GRI,1.2)+nokta((X(t),Y(.5)),CV,True,4.5)+yazi((X(t),101),s_,CV,11)
o+=yazi((12,Y(.5)),'½',CV,12)+yazi((12,Y(1)),'1',K,11)+ln((21,Y(1)),(27,Y(1)),EKS,1.3)+yazi((X(PI),101),'π',K,11)+ln((X(PI),45),(X(PI),51),EKS,1.3)
o101=S(2,-2,220,112,o)
X=lambda t:24+t*30;Y=lambda v:38-v*32
o=okuc((24,38),(222,38),EKS,1.3,6)+okuc((24,74),(24,0),EKS,1.3,6)+kes((24,Y(-.5)),(X(2*PI),Y(-.5)),CV,1.6)+egri(math.cos,0,2*PI,X,Y,YR)
for t,s_,v,row in ((PI/2,'π/2',0,82),(2*PI/3,'2π/3',-.5,97),(4*PI/3,'4π/3',-.5,97),(3*PI/2,'3π/2',0,82)):
    c=math.cos(t);assert yakin(2*c*c+c,0) and yakin(c,v)
    o+=kes((X(t),Y(v)),(X(t),row-7),GRI,1.2)+nokta((X(t),Y(v)),CV,True,4.5)+yazi((X(t),row),s_,CV,11)
o+=yazi((11,Y(-.5)),'−½',CV,11)+yazi((12,Y(1)),'1',K,11)+yazi((X(2*PI),28),'2π',K,11)
o102=S(1,-2,228,108,o)
def kok(n):
    O=(38,38);R=30;c=YR if n==4 else KR
    o=ln((4,38),(72,38),EKS,1.2)+ln((38,4),(38,72),EKS,1.2)+cember(O,R,K,1.6)
    for a in ([90,270,120,240] if n==4 else [120,240]):o+=nokta(P(O,R,a),c,True,4.5)
    return S(2,2,72,72,o)
B10=kutu(10,'Trigonometrik Denklem',u10,r10,'k yerine tam sayı ver, aralıktakileri al.',
 ('sin 2x = ½, [0, π]',o101,'2x = π/6 ya da 5π/6',f'x = {cv("π/12")} ya da {cv("5π/12")}'),
 ('2cos²x+cos x=0, [0, 2π]',o102,'cos x (2cos x + 1) = 0','cos x = 0 → π/2, 3π/2','cos x = −½ → 2π/3, 4π/3'),
 (kok(2),"cos x’e böl:<br>2 kök",kok(4),'çarpanlara ayır:<br>4 kök','yan'))

yaz_sayfa(D,'11. Sınıf Matematik','11-sinif-matematik-1-donem-2-yazili',[B1,B2,B3,B4,B5,B6,B7,B8,B9,B10],
 'Çokgenler • Dörtgenler • Yamuk ve deltoit • Alan • Serpilme ve korelasyon • Birim çember • Trigonometrik grafikler • Trigonometrik denklemler')
print('assert tamam; r =',[round(v,3) for v in rs],round(ra,4))
