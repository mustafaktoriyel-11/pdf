"""Açı–Kenar Bağıntıları konu özeti üreticisi. Kullanım: python3 uret.py  ->  konu-ozeti.html"""
import os,sys,math
D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(D,'..','geo-akis'))
from sekil import *

# ---------- yardimcilar ----------
def var_mi(a,b,c_):return a+b>c_ and a+c_>b and b+c_>a
def T3(ab,ac,bc,u,x=0,y=0,**k):
    assert var_mi(ab,ac,bc),(ab,ac,bc)
    T=tri(ab,ac,bc,u,x,y,**k);A,B,C=T
    for p,q,l in((A,B,ab),(A,C,ac),(B,C,bc)):assert abs(math.dist(p,q)/u-l)<1e-9
    return T
def aciT(A,B,C,u,x=0,y=0,**k):
    "koseleri A,B,C derece olan ucgen; en uzun kenar u piksel"
    assert A+B+C==180
    s=[math.sin(math.radians(t)) for t in(A,B,C)];m=max(s);a,b,c_=[v/m for v in s]
    T=T3(c_,b,a,u,x,y,**k)
    for i,g in enumerate((A,B,C)):assert abs(derece(T[i],T[(i+1)%3],T[(i+2)%3])-g)<1e-6
    return T
def derece(v,p,q):
    a=math.dist(v,p);b=math.dist(v,q);c_=math.dist(p,q);return math.degrees(math.acos((a*a+b*b-c_*c_)/(2*a*b)))
def kutuk(W,pts,ic,ust=6,alt=6):
    "pts'ye gore ortalanmis W genisliginde svg"
    xs=[p[0] for p in pts];ys=[p[1] for p in pts];cx=(min(xs)+max(xs))/2;y0=min(ys)-ust
    return svg(round(cx-W/2,1),round(y0,1),W,round(max(ys)+alt-y0,1),ic)
def dilim(v,p,q,r,renk):
    "yaysiz acik dolgu (esitlik ima etmez)"
    a=math.atan2(p[1]-v[1],p[0]-v[0]);b=math.atan2(q[1]-v[1],q[0]-v[0])
    s=1 if (b-a+math.pi)%(2*math.pi)-math.pi>0 else 0
    P=(v[0]+r*math.cos(a),v[1]+r*math.sin(a));Q=(v[0]+r*math.cos(b),v[1]+r*math.sin(b))
    return f'<path d="M{v[0]:.1f} {v[1]:.1f} L{P[0]:.1f} {P[1]:.1f} A{r} {r} 0 0 {s} {Q[0]:.1f} {Q[1]:.1f} Z" fill="{renk}" fill-opacity=".25"/>'
def ayaz(v,p,q,s,d,renk=KOY,z=10.5):
    "aci yazisi: aciortay uzerinde d uzakta"
    u=[((t[0]-v[0])/math.dist(t,v),(t[1]-v[1])/math.dist(t,v)) for t in(p,q)]
    x,y=u[0][0]+u[1][0],u[0][1]+u[1][1];L=math.hypot(x,y);x,y=x/L,y/L
    w,h=len(s)*z*.66/2+2,z*.38+2.5
    def bos(k):
        for i in range(-4,5):
            for j in range(-2,3):
                px,py=x*k+w*i/4,y*k+h*j/2
                for ux,uy in u:
                    t=max(0,px*ux+py*uy)
                    if math.hypot(px-t*ux,py-t*uy)<1.8:return False
                if u[0][0]*py-u[0][1]*px and (u[0][0]*py-u[0][1]*px)*(u[0][0]*u[1][1]-u[0][1]*u[1][0])<0:return False
        return True
    while not bos(d):d+=1
    return tx(v[0]+x*d,v[1]+y*d,s,renk,z)
def nokta(p,r=3,f=KOY,k=None):return f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="{r}" fill="{f}"'+(f' stroke="{k}" stroke-width="2"' if k else '')+'/>'
def kesis(P,Q,r1,r2,yon):
    "P'ye r1, Q'ya r2 uzaklikta nokta; yon=-1 ustte (P solda)"
    d=math.dist(P,Q);assert var_mi(d,r1,r2)
    a=(r1*r1-r2*r2+d*d)/(2*d);h=math.sqrt(r1*r1-a*a);ex,ey=(Q[0]-P[0])/d,(Q[1]-P[1])/d
    R=(P[0]+a*ex-yon*h*ey,P[1]+a*ey+yon*h*ex)
    assert abs(math.dist(P,R)-r1)<1e-6 and abs(math.dist(Q,R)-r2)<1e-6
    return R
def dortgen(x,ab,ad,cb,cd,u):
    "B(0,0), D(x*u,0) kosegen; A ustte, C altta"
    B,Dk=(0,0),(x*u,0)
    return kesis(B,Dk,ab*u,ad*u,-1),B,kesis(B,Dk,cb*u,cd*u,1),Dk
def dciz(Q,et,u,xyaz,W,w=2.6,z=11,vurgu=None,harf=False):
    "et: AB, AD, CB, CD, BD yazilari"
    A,B,C,Dk=Q;G1=cen((A,B,Dk));G2=cen((C,B,Dk));o=''
    kn=[(A,B,G1,CC),(A,Dk,G1,CB),(C,B,G2,CB),(C,Dk,G2,CC),(B,Dk,None,CA)]
    for i,(p,q,G,r) in enumerate(kn):o+=ln(p,q,r,w)
    for i,(p,q,G,r) in enumerate(kn[:4]):
        if et[i]:o+=dis(p,q,G,et[i],r,z)
    if et[4]:o+=tx((B[0]+Dk[0])/2+xyaz,-9,et[4],CA,z)
    return o
def dis(p,q,G,s,r,z=11,d=10):
    mx,my=(p[0]+q[0])/2,(p[1]+q[1])/2;nx,ny=p[1]-q[1],q[0]-p[0];L=math.hypot(nx,ny);nx/=L;ny/=L
    if nx*(mx-G[0])+ny*(my-G[1])<0:nx,ny=-nx,-ny
    d+=3.5*abs(nx)*len(s)*(z/11);return tx(mx+nx*d,my+ny*d,s,r,z)
def sayi(lo,hi,u,a,b,acik_=True,tam=True,y=0,renk=CA,etik=None,z=10.5):
    "sayi dogrusu lo..hi; a-b araligi"
    X=lambda v:(v-lo)*u
    o=ln((-6,y),(X(hi)+6,y),'#8a8178',1.6)+ln((X(a),y),(X(b),y),renk,4.5)
    if tam:
        for v in range(a+1,b):o+=nokta((X(v),y),3.6,renk)
    for v in (a,b):o+=nokta((X(v),y),4.4,'#fff' if acik_ else renk,renk)
    for v in (etik if etik is not None else range(lo,hi+1)):o+=tx(X(v),y+15,str(v),KOY,z)
    return o

# ---------- 1. Buyuk aci - buyuk kenar ----------
T=aciT(80,60,40,160);A,B,C=T
assert math.dist(B,C)>math.dist(A,C)>math.dist(A,B)
f1=kutuk(280,T,ciz(T,'ABC',['a','b','c'],r=19,z=14,w=3.4)+ayaz(A,B,C,'80°',33,CA)+ayaz(B,A,C,'60°',36,CB)+ayaz(C,A,B,'40°',46,CC),17,24)
T=aciT(50,60,70,110);A,B,C=T
assert 180-50-60==70 and max((math.dist(A,B),'AB'),(math.dist(B,C),'BC'),(math.dist(A,C),'AC'))[1]=='AB'
o11=kutuk(216,T,dilim(A,B,C,14,CA)+dilim(B,A,C,14,CB)+dilim(C,A,B,14,CC)+ciz(T,'ABC',aci=(0,0,0),kr=[KOY]*3,w=2.6)+ayaz(A,B,C,'50°',29)+ayaz(B,A,C,'60°',28)+ayaz(C,A,B,'?',24,CC,13),18,16)
T=T3(5,9,7,13);A,B,C=T
g=sorted([(derece(A,B,C),'A'),(derece(B,A,C),'B'),(derece(C,A,B),'C')],reverse=True);assert [k for _,k in g]==['B','A','C']
o12=kutuk(216,T,ciz(T,'ABC',['7','9','5'],aci=(0,0,0),w=2.6),18,16)
T=aciT(100,45,35,88);A,B,C=T;assert math.dist(B,C)>max(math.dist(A,B),math.dist(A,C))
def h1f(kr):return kutuk(128,T,dilim(A,B,C,15,CA)+ciz(T,'',aci=(0,0,0),kr=kr,w=2.6)+ayaz(A,B,C,'100°',24,CA,9.5)+ko(A,'A',0,-11)+ko(B,'B',-10,2)+ko(C,'C',10,2),18,9)
h1=(h1f([gri,gri,KIR]),h1f([CA,gri,gri]))
B1=kutu(1,'Büyük Açı – Büyük Kenar',ustu(f1,'Büyük açı → büyük kenar',c('A &gt; B &gt; C',0)+OK+c('a &gt; b &gt; c',0),'Her kenar, <b>karşısındaki</b><br>açının renginde.'),
 hu('Örnek 1: En uzun kenar?',o11,'C = 180° − 50° − 60° = 70°<br>→ AB').replace('class="y"','class="y" style="line-height:17px;text-align:center"')
 +hu('Örnek 2: Açıları sırala.',o12,'9 &gt; 7 &gt; 5 '+OK+' B &gt; A &gt; C')
 +ht(h1,'A büyük,<br>AB en uzun','En uzun,<br>A’nın<br><b>karşısı</b>'))

# ---------- 2. Ucgen esitsizligi ----------
u=15;b_,c_,a_=6,4,7
assert var_mi(a_,b_,c_) and not var_mi(b_-c_,b_,c_) and not var_mi(b_+c_,b_,c_)
# kapali
o=ln((0,0),(b_*u,0),CB,4)+ln((0,-9),(c_*u,-9),CC,4)+ln((0,0),(0,-9),KOY,1.2)+nokta((0,-4.5),4)
o+=tx(c_*u/2,-21,'4',CC,11.5)+tx(b_*u/2,13,'6',CB,11.5)+ln((c_*u,-9),(c_*u,-22),GR,1,'3 3')+ln((b_*u,0),(b_*u,-22),GR,1,'3 3')+dim((c_*u,-22),(b_*u,-22),'2',9)
o+=tx(45,38,'a = 2',CA,12)+tx(45,55,'üçgen yok',KIR,11)
# acik ucgen
T=T3(c_,b_,a_,u,128,0);A,B,C=T
o+=ln(B,C,CA,3,'6 4')+ln(A,B,CC,4)+ln(A,C,CB,4)+nokta(A,4)+dis(A,B,cen(T),'4',CC,11.5)+dis(A,C,cen(T),'6',CB,11.5)+dis(B,C,cen(T),'a',CA,13)
o+=tx(128+a_*u/2,38,'2 &lt; a &lt; 10',CA,12)+tx(128+a_*u/2,55,'üçgen var',CB,11)
# dogru
x0=268;P=(x0+c_*u,0)
o+=ln((x0,0),P,CC,4)+ln(P,(x0+10*u,0),CB,4)+nokta(P,4)+tx(x0+c_*u/2,-13,'4',CC,11.5)+tx(P[0]+b_*u/2,-13,'6',CB,11.5)+ln((x0,6),(x0,19),GR,1)+ln((x0+10*u,6),(x0+10*u,19),GR,1)
o+=tx(x0+5*u,38,'a = 10',CA,12)+tx(x0+5*u,55,'üçgen yok',KIR,11)
f2=svg(-10,-66,436,130,o)
T=T3(3,7,9,14);assert var_mi(3,7,9)
o21=kutuk(216,T,ciz(T,'',['9','7','3'],aci=(0,0,0),w=2.6),20,20)
assert [v for v in(6,11,14) if var_mi(4,10,v)]==[11]
T=T3(4,10,8.5,13.5)
o22=kutuk(216,T,ciz(T,'',['x','10','4'],aci=(0,0,0),w=2.6,z=12),20,20)
assert not var_mi(3,4,8) and 3+8>4
o=''
for i,(l,r) in enumerate(((8,CA),(4,CB),(3,CC))):o+=ln((0,i*17),(l*11,i*17),r,4)+tx(l*11+11,i*17,str(l),r,11)
h2a=svg(-8,-12,122,58,o)
B,C=(0,0),(8*11,0)
o=ln(B,C,CA,4)+ln(B,(3*11*math.cos(math.radians(38)),-33*math.sin(math.radians(38))),CC,4)+ln(C,(88-44*math.cos(math.radians(38)),-44*math.sin(math.radians(38))),CB,4)
o+=tx(7,-20,'3',CC)+tx(80,-27,'4',CB)+tx(44,11,'8',CA)
h2b=svg(-17,-40,122,60,o)
B2=kutu(2,'Üçgen Eşitsizliği',ustu(f2,'İki kenar sabit',c('|b − c| &lt; a &lt; b + c',0),'Uçlarda üçgen<br><b>düz çizgiye</b> döner.'),
 hu('Örnek 1: 3, 7, 9 üçgen olur mu?',o21,'9 &lt; 3 + 7 = 10 '+OK+' olur')+hu('Örnek 2: x = 6, 11, 14?',o22,'10 − 4 &lt; x &lt; 10 + 4<br>→ x = 11').replace('class="y"','class="y" style="line-height:17px"')
 +ht((h2a,h2b),'8 + 3 &gt; 4,<br>olur','3 + 4 &lt; 8,<br>olmaz'))

# ---------- 3. Tam sayi degerleri ----------
vals=[x for x in range(1,30) if var_mi(5,8,x)];assert (vals[0],vals[-1],len(vals))==(4,12,9)
T=T3(5,8,7,11,0,-6)
f3=svg(-14,-110,420,140,ciz(T,'',['x','8','5'],aci=(0,0,0),w=2.8,z=12)+'<g transform="translate(130,-42)">'+sayi(2,14,21.5,3,13)+'</g>')
def tsvg(ab,ac,x,u,et):
    T=T3(ab,ac,x,u);return kutuk(216,T,ciz(T,'',et,aci=(0,0,0),w=2.6,z=12),20,20)
assert max(x for x in range(1,40) if var_mi(6,11,x))==16
assert min(x for x in range(1,30) if var_mi(7,4,x))+11==15
o31=tsvg(6,11,9.5,12,['x','11','6'])
o32=tsvg(4,7,8,14,['x','7','4'])
assert [x for x in range(1,20) if var_mi(2,6,x)]==[5,6,7]
def h3(d):
    o=sayi(3,9,17,4,8,tam=d,etik=(4,8) if not d else (4,5,6,7,8),renk=CA if d else KIR)
    return svg(-10,-12,122,38,o)
B3=kutu(3,'Kenarın Tam Sayı Değerleri',ustu(f3,'5 ve 8 verilirse',c('3 &lt; x &lt; 13',0),'En küçük 4, en büyük 12:<br><b>12 − 4 + 1 = 9</b> değer'),
 hu('Örnek 1: x tam sayı, en çok?',o31,'5 &lt; x &lt; 17 '+OK+' x = 16')+hu('Örnek 2: x tam sayı, çevre en az?',o32,'3 &lt; x &lt; 11 '+OK+' x = 4<br>4 + 7 + 4 = 15').replace('class="y"','class="y" style="line-height:17px"')
 +ht((h3(0),h3(1)),'4 &lt; x &lt; 8:<br>8 − 4 = 4<br>değer','5, 6, 7:<br>3 değer'))

# ---------- 4. Dar / genis aci ----------
u=23;o=''
for i,(a,ad,fm) in enumerate(((4,'A dar','a² &lt; b² + c²'),(5,'A dik','a² = b² + c²'),(6,'A geniş','a² &gt; b² + c²'))):
    T=T3(3,4,a,u,0,0);A,B,C=T;g=derece(A,B,C)
    assert (g<90,abs(g-90)<1e-6,g>90+1e-6)[i]
    x0=i*148+(138-a*u)/2;T=[(p[0]+x0,p[1]) for p in T];A,B,C=T;G=cen(T)
    o+=(da(A,B,C,11) if i==1 else dilim(A,B,C,15,CA)+arc(A,B,C,15,CA).split('/>',1)[1])
    o+=ln(A,B,CC,3)+ln(A,C,CB,3)+ln(B,C,CA,3.4)+ko(A,'A',0,-12)+dis(A,B,G,'c',CC,12)+dis(A,C,G,'b',CB,12)+dis(B,C,G,'a',CA,12)
    o+=tx(i*148+69,34,fm,KOY,12)+tx(i*148+69,52,ad,CA,12)
f4=svg(-6,-92,446,154,o)
assert var_mi(5,6,9) and 81>25+36
o41=tsvg(5,6,9,17,['9','6','5'])
v=[x for x in range(1,40) if var_mi(5,12,x) and x*x>25+144];assert v==[14,15,16]
T=T3(5,12,15,11.6);A,B,C=T;assert derece(A,B,C)>90
o42=kutuk(216,T,dilim(A,B,C,13,CA)+ciz(T,'',['x','12','5'],aci=(0,0,0),w=2.6,z=12)+tx(A[0],A[1]-13,'A &gt; 90°',CA,10.5),22,20)
assert var_mi(4,5,8) and 64>16+25
def h4(d):
    T=T3(4,5,8,13.5);return kutuk(122,T,ciz(T,'',['8','5','4'],aci=(0,0,0),kr=[CA if d else gri,gri,gri if d else KIR],w=2.6,z=10),15,15)
B4=kutu(4,'Dar ve Geniş Açı',ustu(f4,'a², A açısını söyler',c('a² ? b² + c²',0),'a, A’nın<br><b>karşısındaki</b> kenar.'),
 hu('Örnek 1: Dar mı, geniş mi?',o41,'9² = 81 &gt; 5² + 6² = 61<br>→ geniş').replace('class="y"','class="y" style="line-height:17px"')+hu('Örnek 2: x kaç tam sayı olur?',o42,'x² &gt; 5² + 12² ve x &lt; 17<br>14, 15, 16 '+OK+' 3 değer').replace('class="y"','class="y" style="line-height:17px"')
 +ht((h4(0),h4(1)),'4² &lt; 5² + 8²,<br>dar üçgen','En uzuna bak:<br>8² &gt; 4² + 5²,<br>geniş'))

# ---------- 5. Ortak kenar ----------
def aralik(p,q):return [x for x in range(1,60) if var_mi(p,q,x)]
def ortak(p,q,r,s):return [x for x in aralik(p,q) if x in aralik(r,s)]
assert ortak(4,9,6,5)==list(range(6,11))
Q=dortgen(8,4,9,6,5,17);A,B,C,Dk=Q
o=dciz(Q,['4','9','6','5','x'],17,-6,0,w=3,z=12.5)+ko(A,'A',0,-12)+ko(B,'B',-12,0)+ko(C,'C',0,13)+ko(Dk,'D',12,0)
def serit_(y,a,b,r,ad):
    X=lambda v:172+(v-1)*13
    return ln((X(a),y),(X(b),y),r,6)+nokta((X(a),y),4.4,'#fff',r)+nokta((X(b),y),4.4,'#fff',r)+tx(X(a),y-13,str(a),r,11)+tx(X(b),y-13,str(b),r,11)+tx(X(13)+30,y,ad,r,11)
o+=serit_(-42,5,13,CC,'üst')+serit_(-6,1,11,CB,'alt')+serit_(30,5,11,CA,'ortak')
f5=svg(-20,-86,404,178,o)
assert ortak(3,8,4,6)==[6,7,8,9]
def d5(x,p,q,r,s,u,xy=0):
    Q=dortgen(x,p,q,r,s,u);return kutuk(216,Q,dciz(Q,[str(p),str(q),str(r),str(s),'x'],u,xy,0,z=12),17,17)
o51=d5(7,3,8,4,6,14)
assert ortak(7,10,2,8)[-1]==9
o52=d5(8.7,7,10,2,8,12.5)
assert ortak(2,5,6,8)==[4,5,6] and aralik(2,5)[0]==4 and aralik(6,8)[-1]==13
def h5(d):
    Q=dortgen(5,2,5,6,8,9.4);A,B,C,Dk=Q;r1=CA if d else gri
    o=ln(A,B,r1,2.6)+ln(A,Dk,r1,2.6)+ln(C,B,CA,2.6)+ln(C,Dk,CA,2.6)+ln(B,Dk,KOY,2.6)
    G1=cen((A,B,Dk));G2=cen((C,B,Dk))
    o+=dis(A,B,G1,'2',r1,10,8)+dis(A,Dk,G1,'5',r1,10,8)+dis(C,B,G2,'6',CA,10,8)+dis(C,Dk,G2,'8',CA,10,8)+tx((B[0]+Dk[0])/2,9,'x',KOY,10.5)
    return kutuk(108,Q,o,13,13)
B5=kutu(5,'Ortak Kenarlı İki Üçgen',ustu(f5,'x iki üçgende de var','<span style="color:%s">5 &lt; x &lt; 13</span> ve <span style="color:%s">1 &lt; x &lt; 11</span><br>'%(CC,CB)+c('→ 5 &lt; x &lt; 11',0),'İki aralığın<br><b>ortak kısmını</b> al.'),
 hu('Örnek 1: x kaç tam sayı olur?',o51,'5 &lt; x &lt; 11 ve 2 &lt; x &lt; 10<br>5 &lt; x &lt; 10 '+OK+' 4 değer').replace('class="y"','class="y" style="line-height:17px"')
 +hu('Örnek 2: x tam sayı, en çok?',o52,'3 &lt; x &lt; 17 ve 6 &lt; x &lt; 10<br>→ x = 9').replace('class="y"','class="y" style="line-height:17px"')
 +ht((h5(0),h5(1)),'Yalnız alt:<br>2 &lt; x &lt; 14','İkisi birden:<br>3 &lt; x &lt; 7'))

# ---------- 6. En uzun / en kisa ----------
def iki(a1,a2,a3,c1,c2,c3,L):
    "ABD: A, ABD, ADB ; BCD: C, DBC, BDC ; BD yatay L"
    assert a1+a2+a3==180 and c1+c2+c3==180
    B,Dk=(0,0),(L,0);s=lambda t:math.sin(math.radians(t))
    A=kesis(B,Dk,L*s(a3)/s(a1),L*s(a2)/s(a1),-1);C=kesis(B,Dk,L*s(c3)/s(c1),L*s(c2)/s(c1),1)
    for g,h in((derece(A,B,Dk),a1),(derece(B,A,Dk),a2),(derece(Dk,A,B),a3),(derece(C,B,Dk),c1),(derece(B,C,Dk),c2),(derece(Dk,B,C),c3)):assert abs(g-h)<1e-6
    d=math.dist
    return (A,B,C,Dk),{'AB':d(A,B),'AD':d(A,Dk),'BC':d(B,C),'CD':d(C,Dk),'BD':L}
def sira(k):return sorted(k,key=k.get,reverse=True)
def acilar(Q,liste,w=2.6,kr=None,z=10.5,r=13):
    "liste: (kose, p, q, yazi, uzaklik)"
    A,B,C,Dk=Q;P=dict(A=A,B=B,C=C,D=Dk);o=''
    for v,p,q,s,d in liste:o+=dilim(P[v],P[p],P[q],r,CA if v in 'AC' or p in 'A' or q=='A' else CB)
    kr=kr or {}
    for k in('AB','AD','BC','CD','BD'):o+=ln(P[k[0]],P[k[1]],kr.get(k,KOY),w+(.8 if k in kr else 0))
    for v,p,q,s,d in liste:
        if s:o+=ayaz(P[v],P[p],P[q],s,d,KOY,z)
    return o
def yat(Q):return tuple((p[1],p[0]) for p in Q)
def harf(Q,z=1):
    A,B,C,Dk=Q;return ko(A,'A',-11,0)+ko(B,'B',0,-11)+ko(C,'C',11,0)+ko(Dk,'D',0,13)
Q,k=iki(70,60,50,45,80,55,138);assert sira(k)==['CD','BC','BD','AD','AB'];Q=yat(Q)
f6=kutuk(330,Q,acilar(Q,[('A','B','D','70°',27),('B','A','D','60°',29),('D','A','B','50°',31),('C','B','D','45°',33),('B','C','D','80°',26),('D','B','C','55°',29)],w=2.8,r=15,z=11)+harf(Q),18,19)
Q,k=iki(80,55,45,75,65,40,110);assert sira(k)[0]=='BD';Q=yat(Q)
o61=kutuk(216,Q,acilar(Q,[('A','B','D','80°',23),('B','A','D','55°',27),('C','B','D','75°',23),('B','C','D','65°',26)])+harf(Q),17,18)
Q,k=iki(40,75,65,70,50,60,80);assert sira(k)[-1]=='CD' and sira(k)==['AD','AB','BD','BC','CD'];Q=yat(Q)
o62=kutuk(216,Q,acilar(Q,[('A','B','D','40°',31),('B','A','D','75°',24),('C','B','D','70°',24),('D','B','C','60°',26)])+harf(Q),17,18)
Q,k=iki(100,45,35,50,60,70,60);assert sira(k)[0]=='BC' and k['BC']>k['BD']*1.15
def h6(kr):A=Q[0];return kutuk(118,Q,acilar(Q,[('A','B','D','',0),('D','B','C','70°',21),('C','B','D','50°',25)],kr=kr,z=9,r=10)+tx(A[0],A[1]-9,'100°',KOY,9.5)+ko(Q[1],'B',-9,0)+ko(Q[3],'D',9,0)+ko(Q[2],'C',0,10),17,18)
B6=kutu(6,'En Uzun, En Kısa Kenar',ustu(f6,'Ortak kenar BD ile bağla',c('CD &gt; BC &gt; BD &gt; AD &gt; AB',0),'Önce her üçgeni<br><b>kendi içinde</b> sırala.'),
 hu('Örnek 1: En uzun kenar?',o61,'80° ve 75°’nin karşısı<br>→ BD').replace('class="y"','class="y" style="line-height:17px"')+hu('Örnek 2: En kısa kenar?',o62,'CD &lt; BC &lt; BD &lt; AB &lt; AD<br>→ CD').replace('class="y"','class="y" style="line-height:17px"')
 +ht((h6({'BD':KIR}),h6({'BC':CA})),'100° en büyük,<br>BD en uzun','Alt üçgende<br>BC &gt; BD,<br>en uzun BC'))

# ---------- 7. Icteki nokta ----------
def ic_mi(P,T):
    s=[(T[(i+1)%3][0]-T[i][0])*(P[1]-T[i][1])-(T[(i+1)%3][1]-T[i][1])*(P[0]-T[i][0]) for i in range(3)]
    return all(v>0 for v in s) or all(v<0 for v in s)
def pic(T,P,w=2.8,ad=True,r=(CA,CA,CA),kr=None):
    A,B,C=T;kr=kr or [KOY]*3
    o=ln(B,C,kr[0],w)+ln(A,C,kr[1],w)+ln(A,B,kr[2],w)+''.join(ln(P,V,k,w-.4) for V,k in zip(T,r))+nokta(P,3.6)
    return o
T=T3(13,15,14,11.5);A,B,C=T;P=(B[0]+.47*14*11.5,-44)
assert ic_mi(P,T);S=sum(math.dist(P,V) for V in T)/11.5;assert 21<S<42
f7=kutuk(250,T,pic(T,P,3)+ko(A,'A',0,-12)+ko(B,'B',-11,3)+ko(C,'C',11,3)+ko(P,'P',0,14),18,12)
assert var_mi(7,8,9) and 11<(7+8+9)/2
def nsvg(ab,ac,bc,u,px,py,et,r,kr=None):
    T=T3(ab,ac,bc,u);A,B,C=T;P=(B[0]+px*bc*u,-py*u);assert ic_mi(P,T)
    G=cen(T);o=pic(T,P,2.6,r=r,kr=kr)
    for p,q,s in((B,C,et[0]),(A,C,et[1]),(A,B,et[2])):o+=dis(p,q,G,s,KOY,12)
    return kutuk(216,T,o+ko(A,'A',0,-12)+ko(B,'B',-11,3)+ko(C,'C',11,3)+ko(P,'P',0,13),19,20)
o71=nsvg(7,8,9,15,.46,2.3,['9','8','7'],(CA,CA,CA))
v=list(x for x in range(1,40) if 10<x<7+9);assert v==[11,12,13,14,15]
o72=nsvg(7,9,10,13.5,.45,2.4,['10','9','7'],(gri,CA,CA))
T=T3(6,6.5,7,9.5)
def h7(d):
    A,B,C=T
    P=(B[0]+33,-27) if d else (B[0]+74,-92)
    assert ic_mi(P,T)==bool(d)
    big=math.dist(P,B)+math.dist(P,C)>math.dist(A,B)+math.dist(A,C);assert big==(not d)
    o=ln(B,C,KOY,2.4)+ln(A,C,CB,2.4)+ln(A,B,CB,2.4)+ln(P,B,CA if d else KIR,2.4)+ln(P,C,CA if d else KIR,2.4)+nokta(P,3.4)
    o+=ko(P,'P',0 if d else 11,13 if d else 0)+ko(A,'A',-3 if not d else 0,-11)+ko(B,'B',-9,3)+ko(C,'C',9,3)
    return kutuk(118,[(-6,-94),(82,0)],o,8,10)
B7=kutu(7,'Üçgenin İçindeki Nokta',ustu(f7,'P içerideyse','<span style="color:%s">Çevre / 2 &lt; PA + PB + PC &lt; Çevre</span><br>'%CA+'<span style="color:%s">BC &lt; PB + PC &lt; AB + AC</span>'%CB,'Toplam bu sınırların<br><b>dışına çıkamaz</b>.'),
 hu('Örnek 1: Toplam 11 olur mu?',o71,'PA + PB + PC &gt; 24 / 2 = 12<br>11 &lt; 12 '+OK+' olmaz').replace('class="y"','class="y" style="line-height:17px"')
 +hu('Örnek 2: PB+PC kaç tam sayı?',o72,'10 &lt; PB + PC &lt; 7 + 9 = 16<br>11, …, 15 '+OK+' 5 değer').replace('class="y"','class="y" style="line-height:17px"')
 +ht((h7(0),h7(1)),'P dışarıda da<br>PB + PC &lt;<br>AB + AC','Kural yalnız<br>P <b>içerideyken</b><br>geçerli'))

# ---------- 8. Sik tuzaklar ----------
assert max(x for x in range(1,30) if var_mi(4,9,x))==12
T=T3(4,9,7.5,19);t1=kutuk(280,T,ciz(T,'',['x','9','4'],aci=(0,0,0),w=2.8,z=13),22,22)
assert not var_mi(2,3,5)
o=ln((0,0),(200,0),CA,5)+ln((0,-13),(80,-13),CC,5)+ln((80,-13),(200,-13),CB,5)+nokta((80,-13),4)+tx(40,-28,'2',CC,13)+tx(140,-28,'3',CB,13)+tx(100,16,'5',CA,13)
t2=svg(-40,-44,280,70,o)
T=aciT(75,63,42,160);A,B,C=T;assert math.dist(B,C)>math.dist(A,C)*1.07
t3=kutuk(280,T,dilim(A,B,C,18,CA)+dilim(B,A,C,18,CB)+ciz(T,'ABC',aci=(0,0,0),w=2.8)+ayaz(A,B,C,'75°',33)+ayaz(B,A,C,'63°',34),18,16)
assert aralik(3,5)==[3,4,5,6,7]
t4=svg(-44,-22,280,52,sayi(1,9,24,2,8,tam=False,etik=range(1,10),z=12))
B8=kutu(8,'Sık Tuzaklar','',tz('4 ve 9: x tam sayı, en çok?',t1,'x = 4 + 9 = 13','x &lt; 13 '+OK+' <b>x = 12</b>')
 +tz('2, 3, 5 üçgen olur mu?',t2,'2 + 3 = 5,<br>olur','2 + 3 &gt; 5 değil<br><b>olmaz</b>')
 +tz('Hangisi uzun: BC mi, AC mi?',t3,'Gözle bak:<br>“aynı gibi”','75° &gt; 63°<br><b>BC &gt; AC</b>')
 +tz('3 ve 5: x kaç değer alır?',t4,'3, 4, 5, 6, 7:<br>5 değer','2 &lt; x &lt; 8: <b>sonsuz</b><br>(tam sayı denirse 5)'),'iki')

H=ozet_sayfa('Açı–Kenar Bağıntıları','tyt-aci-kenar-bagintilari-konu-ozeti',
 'Büyük açı–büyük kenar • Üçgen eşitsizliği • Tam sayı değerleri • Dar ve geniş açı • Ortak kenarlı üçgenler • En uzun, en kısa kenar • İçteki nokta • Sık tuzaklar',
 '<b>Kenarı karşısındaki açıyla oku.</b> Büyük açı büyük kenarı görür; her kenar diğer ikisinin toplamından kısadır.',
 [[B1,B2],[B3,B4],[B5,B6],[B7,B8]])
H=H.replace('</style></head>','.k .b{font-size:15.5px}.k .o{font-size:14px;line-height:21px}.ust1{gap:6px}.h .y{text-align:center}</style></head>')
# 3. sayfa (kutu 5-6) alt bilgiye tasmasin diye biraz sikilastirilir
i=H.index(B5);j=H.rindex('<div class="sy">',0,i);H=H[:j]+'<div class="sy sik">'+H[j+16:]
H=H.replace('</style></head>','.sik .bk .ust1{padding-top:5px;padding-bottom:5px}.sik .bk .h{padding-top:6px;padding-bottom:5px}</style></head>')
open(os.path.join(D,'konu-ozeti.html'),'w',encoding='utf-8').write(H)
