import os as _os;_K=_os.environ.get('MF_KOK') or _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)),'../../..'))+'/'
exec(open(_K+'kaynak/geo-akis/ornek-benzerlik/1-ozet-sayfa1.py',encoding='utf-8').read())
def ara(p,q,t):return (p[0]+(q[0]-p[0])*t,p[1]+(q[1]-p[1])*t)
def lb(p,q,s,c=KOY,d=11,z=11):
    dx,dy=q[0]-p[0],q[1]-p[1];L=math.hypot(dx,dy);nx,ny=dy/L,-dx/L
    e=(4.5*abs(nx) if len(s)>1 else 0)*(1 if d>0 else -1);return tx((p[0]+q[0])/2+nx*(d+e),(p[1]+q[1])/2+ny*(d+e),s,c,z)
def ko(p,s,dx=0,dy=0):return tx(p[0]+dx,p[1]+dy,s,KOY,11.5,'Serif')
def par(p,q,t=.5,c=KOY):
    m=ara(p,q,t);return f'<polyline points="{m[0]-4:.1f} {m[1]-4.5:.1f} {m[0]+3:.1f} {m[1]:.1f} {m[0]-4:.1f} {m[1]+4.5:.1f}" fill="none" stroke="{c}" stroke-width="1.8"/>'
def olcu(p,q,d,s,c,z=11):
    dx,dy=q[0]-p[0],q[1]-p[1];L=math.hypot(dx,dy);nx,ny=dy/L*d,-dx/L*d
    P,Q=(p[0]+nx,p[1]+ny),(q[0]+nx,q[1]+ny);g=9/L
    return ln(P,ara(P,Q,.5-g),c,1.1)+ln(ara(P,Q,.5+g),Q,c,1.1)+tx((P[0]+Q[0])/2,(P[1]+Q[1])/2,s,c,z)
def bol(T,t,u=None):return ara(T[0],T[1],t),ara(T[0],T[2],t if u is None else u)
def kutu(no,ad,ust,hucre,cls=''):return f'<div class="kutu bk"><div class="bas">{no}. {ad}</div><div class="ic">{ust}<div class="uc {cls}">{hucre}</div></div></div>'
def ustu(f,b,o,n):return f'<div class="ust1"><div class="f">{f}</div><div class="k"><div class="b">{b}</div><div class="o">{o}</div><div class="n">{n}</div></div></div>'
OK=' &nbsp;→&nbsp; ';ES='&nbsp;=&nbsp;'
# ---- 3 KAK
def acili(b_,c_,der,u,x,y,**k):return tri(b_,c_,math.sqrt(b_*b_+c_*c_-2*b_*c_*math.cos(math.radians(der))),u,x,y,**k)
K=acili(4,6,65,17,20,0);G=acili(6,9,65,17,165,0)
f3=svg(0,-116,345,134,ciz(K,'ABC',[None,'6','4'],aci=(1,0,0),z=13,kr=[gri,CB,CC],r=20)+ciz(G,'DEF',[None,'9','6'],aci=(1,0,0),z=13,kr=[gri,CB,CC],r=24,w=3.6))
T=tri(8,10,12,13.6,30,0);A,B,C=T;D,E=ara(A,B,5/8),ara(A,C,4/10);assert abs(math.dist(D,E)/13.6-6)<1e-9
o31=svg(0,-112,224,132,arc(A,B,C,16,CA)+ln(A,B,KOY,2.6)+ln(A,C,KOY,2.6)+ln(B,C,CA,3.2)+ln(D,E,CA,3.2)+ko(A,'A',0,-12)+ko(B,'B',-11,3)+ko(C,'C',11,3)+ko(D,'D',-13,-7)+ko(E,'E',12,-3)
 +lb(A,D,'5',KOY,-11)+lb(D,B,'3',KOY,-11)+lb(A,E,'4',KOY,11)+lb(E,C,'6',KOY,11)+lb(D,E,'6',CA,-11)+lb(B,C,'x',CA,-12))
a=tri(6,8,7,6.8,18,0);b=tri(12,16,14,6.8,104,-4,rot=180)
o32=svg(0,-96,224,118,ciz(a,'ABC',['7','8','6'],aci=(1,0,0),r=14)+ciz(b,'DEF',['x','16','12'],aci=(1,0,0),r=18))
def c3(d):
    if d:
        s=tri(5,6.4,6,9,4,-3);t=tri(5,6.4,6,13.5,66,-3)
        return svg(0,-68,150,70,ciz(s,kr=[gri,CB,CC],aci=(1,0,0),r=14)+ciz(t,kr=[gri,CB,CC],aci=(1,0,0),r=17))
    co=6*math.cos(math.radians(50));f=math.sqrt(25-(6*math.sin(math.radians(50)))**2)
    s=tri(6,5,co+f,8.6,6,-3);t=tri(9,7.5,1.5*(co-f),8.6,82,-3)
    return svg(0,-68,150,70,ciz(s,kr=[gri,KIR,KIR],aci=(0,1,0),r=14)+ciz(t,kr=[gri,KIR,KIR],aci=(0,1,0),r=14))
B3=kutu(3,'Kenar – Açı – Kenar (K.A.K.) Benzerliği',ustu(f3,'2 oran + aradaki açı',c(fr(4,6),2)+ES+c(fr(6,9),1)+ES+fr(2,3),'Eşit açı, bu iki kenarın<br><b>arasında</b> olmalı.'),
 hu('Örnek 1: x = ?',o31,fr(4,'5+3')+ES+fr(5,'4+6')+ES+c(fr(6,'x'),0)+OK+'x = 12')+hu('Örnek 2: x = ?',o32,c(fr(6,12),2)+ES+c(fr(8,16),1)+ES+c(fr(7,'x'),0)+OK+'x = 14')+ht((c3(0),c3(1)),'Açı arada<br>değilse K.A.K.<br>olmaz','Açı, oranlı iki<br>kenarın arasında'))
# ---- 4 KKK
K=tri(10,12,14,8.2,20,0);G=tri(15,18,21,8.2,182,0)
f4=svg(0,-124,372,144,ciz(K,'ABC',['14','12','10'],aci=(0,0,0),z=13)+ciz(G,'DEF',['21','18','15'],aci=(0,0,0),z=13,w=3.6))
a=tri(4,6,7,8.8,14,0);b=tri(8,12,14,8.8,92,-8,rot=180)
o41=svg(0,-90,224,112,ciz(a,'',['7','6','4'],aci=(0,0,0))+ciz(b,'',['14','12','8'],aci=(0,0,0)))
a=tri(5,8,7,7.6,16,0);b=tri(10,16,14,7.6,96,-6,rot=180)
def acik(T,s):
    G=cen(T);dx,dy=T[0][0]-G[0],T[0][1]-G[1];L=math.hypot(dx,dy);return tx(T[0][0]+dx/L*13,T[0][1]+dy/L*13,s,CA,11.5)
o42=svg(0,-98,224,122,ciz(a,'',['7','8','5'],aci=(1,0,0),r=16)+acik(a,'60°')+ciz(b,'',['14','16','10'],aci=(1,0,0),r=19)+acik(b,'x'))
def c4(d):
    s=tri(4,6,5,5.6,12,-12);t=tri(8,12,10 if d else 15,5.6,64,-12)
    return svg(0,-72,150,74,ciz(s,'',['5','6','4'],aci=(0,0,0),kr=[CA if d else KIR,CB,CC],w=2.6,z=9)+ciz(t,'',['10' if d else '15','12','8'],aci=(0,0,0),kr=[CA if d else KIR,CB,CC],w=2.6,z=9))
B4=kutu(4,'Kenar – Kenar – Kenar (K.K.K.) Benzerliği',ustu(f4,'3 oran eşit → benzer',c(fr(10,15),2)+ES+c(fr(12,18),1)+ES+c(fr(14,21),0)+ES+fr(2,3),'Açı bilmene gerek yok;<br>açılar kendiliğinden eşit çıkar.'),
 hu('Örnek 1: Benzer mi?',o41,c(fr(4,8),2)+ES+c(fr(6,12),1)+ES+c(fr(7,14),0)+OK+'benzer')+hu('Örnek 2: x açısı = ?',o42,c(fr(5,10),2)+ES+c(fr(8,16),1)+ES+c(fr(7,14),0)+OK+'x = 60°')+ht((c4(0),c4(1)),'İki oranla<br>yetinme:<br>5/15 farklı','Üç oran da<br>1/2, benzer'))
# ---- 5 temel oranti
T=tri(12,15,18,10,24,0);A,B,C=T;D,E=bol(T,2/3)
f5=svg(0,-116,222,136,ln(B,C,CA,3.2)+ln(D,E,CA,3.2)+ln(A,D,CC,3.2)+ln(D,B,CC,3.2)+ln(A,E,CB,3.2)+ln(E,C,CB,3.2)+par(D,E,.3,CA)+par(B,C,.3,CA)+ko(A,'A',0,-12)+ko(B,'B',-11,3)+ko(C,'C',11,3)+ko(D,'D',-12,-2)+ko(E,'E',12,-2)
 +lb(A,D,'8',CC,-12,12)+lb(D,B,'4',CC,-12,12)+lb(A,E,'10',CB,12,12)+lb(E,C,'5',CB,12,12)+lb(D,E,'12',CA,12,12)+lb(B,C,'18',CA,-13,12))
v=9.3;g1=36;L1,L2=(48,-g1*2.5),None
def kes(x,l,yon):dx=math.sqrt((l*v)**2-g1**2)*yon;return (x,-g1*2.5),(x+dx,-g1*1.5),(x+dx*2.5,0)
p=kes(50,4,-1);q=kes(76,6,1)
f5b=svg(0,-104,208,124,''.join(ln((4,y),(204,y),CA,2.4)+par((4,y),(204,y),.95,CA) for y in(-g1*2.5,-g1*1.5,0))+ln(p[0],p[2],CC,3.2)+ln(q[0],q[2],CB,3.2)+lb(p[0],p[1],'4',CC,-11,12)+lb(p[1],p[2],'6',CC,-11,12)+lb(q[0],q[1],'6',CB,12,12)+lb(q[1],q[2],'9',CB,12,12))
u5=f'<div class="ust1"><div class="f">{f5}</div><div class="k"><div class="b">DE ∥ BC</div><div class="o">{c(fr(8,4),2)}{ES}{c(fr(10,5),1)}</div><div class="o" style="margin-top:9px">{c(fr(8,12),2)}{ES}{c(fr(10,15),1)}{ES}{c(fr(12,18),0)}</div></div><div class="f" style="text-align:center">{f5b}<div style="font-weight:700;font-size:13px;margin-top:3px">3 paralel: &nbsp;{c(fr(4,6),2)}{ES}{c(fr(6,9),1)}</div></div></div>'
def ucg(T,t,l,w=3,renk=(CC,CB,CA)):
    A,B,C=T;D,E=bol(T,t);return ln(A,B,renk[0],w)+ln(A,C,renk[1],w)+ln(B,C,renk[2],w)+ln(D,E,renk[2],w)+par(D,E,.3,renk[2])+par(B,C,.3,renk[2])+ko(A,'A',0,-12)+ko(B,'B',-11,3)+ko(C,'C',11,3)+ko(D,'D',-12,-2)+ko(E,'E',12,-2)+l(A,B,C,D,E)
o51=svg(0,-126,224,146,ucg(tri(9,12,12,12,40,0),6/9,lambda A,B,C,D,E:lb(A,D,'6',CC,-11)+lb(D,B,'3',CC,-11)+lb(A,E,'8',CB,11)+lb(E,C,'x',CB,11),renk=(CC,CB,KOY)))
o52=svg(0,-112,224,132,ucg(tri(10,12,15,11,30,0),4/10,lambda A,B,C,D,E:lb(A,D,'4',CC,-11)+lb(D,B,'6',CC,-11)+lb(D,E,'x',CA,-11)+lb(B,C,'15',CA,-12),renk=(CC,KOY,CA)))
def c5(d):
    T=tri(8,9,10,8,34,-4);A,B,C=T;D,E=bol(T,.4);r=[CC,CA] if d else [KIR,KIR]
    o=ln(A,C,gri,2.6)+ln(B,C,r[1],3)+ln(D,E,r[1],3)+ln(A,D,r[0],3)
    o+=(ln(D,B,gri,2.6)+ln((A[0]-9,A[1]),(B[0]-9,B[1]),CC,2)) if d else ln(D,B,KIR,3)
    o+=f'<circle cx="{D[0]:.1f}" cy="{D[1]:.1f}" r="3" fill="{KOY}"/>'
    return svg(0,-72,150,74,o)
B5=kutu(5,'Temel Orantı',u5,hu('Örnek 1: DE ∥ BC, x = ?',o51,c(fr(6,3),2)+ES+c(fr(8,'x'),1)+OK+'x = 4')+hu('Örnek 2: DE ∥ BC, x = ?',o52,c(fr(4,'4+6'),2)+ES+c(fr('x',15),0)+OK+'x = 6')
 +ht((c5(0),c5(1)),'Üst / alt oranı<br>taban oranına<br>eşitleme','Taban için<br>üst parçayı <b>tüm<br>kenara</b> böl'))
# ---- 6 kelebek
def kel(ca,cb,ab,k,u,cx,cy):
    P=tri(ca,cb,ab,u,0,0);A,B=[(cx+p[0]-P[0][0],cy-(p[1]-P[0][1])) for p in P[1:]];f=lambda p:(cx-(p[0]-cx)*k,cy-(p[1]-cy)*k)
    return (cx,cy),A,B,f(B),f(A)   # C,A,B,D(sol alt),E(sag alt)
def kc(X,et,aci=(1,1,1),kr=COL,ad=1,r=15,z=11,w=3,pr=1):
    Cc,A,B,D,E=X;o=ciz([Cc,A,B],'',et[0],aci,kr,r,w,z=z)+ciz([Cc,E,D],'',et[1],aci,kr,r+3,w,z=z)
    if ad:o+=ko(A,'A',-11,-2)+ko(B,'B',11,-2)+ko(D,'D',-11,3)+ko(E,'E',11,3)+ko(Cc,'C',17,0)
    if pr:o+=par(A,B,.64,kr[0])+par(D,E,.64,kr[0])
    return o
X=kel(4,5,6,2,14.5,128,-96);assert abs(math.dist(X[3],X[4])/14.5-12)<1e-9
f6=svg(0,-168,250,188,kc(X,(['6','5','4'],['12','10','8']),r=18,z=13,w=3.4))
X=kel(6,7,8,1.5,9.6,112,-73)
o61=svg(0,-138,224,158,kc(X,(['8',None,'6'],['x',None,'9']),r=13))
m=1.75;cy=-30*m;cx=113;tp=-50*m
o62=svg(0,-112,228,132,arc((cx,cy),(cx-30*m,tp),(cx+30*m,tp),15,CA)+arc((cx,cy),(cx-45*m,0),(cx+45*m,0),17,CA)+ln((cx-30*m,tp),(cx+45*m,0),'#8a5a33',4)+ln((cx+30*m,tp),(cx-45*m,0),'#8a5a33',4)+ln((cx-30*m,tp),(cx+30*m,tp),CA,5)+ln((cx-45*m,0),(cx+45*m,0),CA,2.4)
 +''.join(ln((cx-93,p),(cx-93,q),CC,1.6) for p,q in((cy,tp),(cy,0)))+''.join(ln((cx-97,p),(cx-89,p),CC,1.6) for p in(cy,tp,0))+par((cx-30*m,tp),(cx+30*m,tp),.75)+par((cx-45*m,0),(cx+45*m,0),.75)+tx(cx-105,(cy+tp)/2,'20',CC)+tx(cx-105,cy/2,'h',CC)+tx(cx,tp-11,'60',CA)+tx(cx,12,'90',CA)
 +ln((cx+95,0),(cx+95,tp),KOY,1.6)+ln((cx+91,0),(cx+99,0),KOY,1.6)+ln((cx+91,tp),(cx+99,tp),KOY,1.6)+tx(cx+107,tp/2,'x'))
def c6(d):
    X=kel(4,5,6,1.6,9.5,72,-52);Cc,A,B,D,E=X;o=ln(A,B,gri,2.6)+ln(D,E,gri,2.6)
    o+=ln(Cc,B,gri,3)+(ln(Cc,D,gri,3)+ln(A,E,CC,3.4) if d else ln(Cc,E,gri,3)+ln(A,Cc,KIR,3.4)+ln(Cc,D,KIR,3.4))
    return svg(0,-88,150,92,o)
B6=kutu(6,'Kelebek Benzerliği',ustu(f6,'AB ∥ DE → benzer',c(fr(4,8),2)+ES+c(fr(5,10),1)+ES+c(fr(6,12),0),'Kanatlar C\'de <b>çapraz</b> eşleşir:<br>|AC| ile |CE|, |BC| ile |CD|.'),
 hu('Örnek 1: AB ∥ DE, x = ?',o61,c(fr(6,9),2)+ES+c(fr(8,'x'),0)+OK+'x = 12')+hu('Örnek 2: Sehpa boyu x = ? (cm)',o62,'<span>'+c(fr(60,90),0)+ES+c(fr(20,'h'),2)+OK+'h = 30<br>x = 20 + 30 = 50</span>')
 +ht((c6(0),c6(1)),'Aynı yandaki<br>kolları eşleme','Aynı doğru<br>üstündeki<br>kolları eşle'))
# ---- 7 cevre alan
def dose(T):
    A,B,C=T;D,E=bol(T,.5);F=ara(B,C,.5);return ''.join(f'<polygon points="{" ".join("%.1f %.1f"%p for p in t)}" fill="{r}" stroke="{KOY}" stroke-width="1.6" stroke-linejoin="round"/>' for t,r in(((A,D,E),'#fde0c2'),((D,B,F),'#fde0c2'),((E,F,C),'#fde0c2'),((D,E,F),'#f9c08a')))
K=tri(4,5,6,16,8,0);G=tri(8,10,12,16,130,0)
f7=svg(0,-114,334,134,ciz(K,'',['6',None,None],aci=(0,0,0),kr=[KOY]*3,dol='#fde0c2',w=2.4,z=13)+dose(G)+ciz(G,'',['12',None,None],aci=(0,0,0),kr=[KOY]*3,w=2.8,z=13))
tab=f'<table class="tablo" style="font-size:13px;margin:0"><tr><th>Kenar</th><th>Çevre</th><th>Alan</th></tr><tr><td>k</td><td>k</td><td><b>k²</b></td></tr><tr><td>{fr(1,2)}</td><td>{fr(1,2)}</td><td><b>{fr(1,4)}</b></td></tr></table>'
u7=f'<div class="ust1"><div class="f">{f7}</div><div class="k"><div class="b">Kenar 2 kat → alan 4 kat</div>{tab}<div class="n">Eşleşen yükseklik, açıortay ve<br>kenarortayların oranı da k\'dir.</div></div></div>'
def yuk(b_,h,x,u,off):return [(x+off*b_*u,-h*u),(x,0),(x+b_*u,0)]
a=yuk(4,6,24,12,.4);b=yuk(6,9,108,12,.4);S12=lambda T,s:tx(cen(T)[0],cen(T)[1]+8,s,KOY,13)
o71=svg(0,-116,200,136,ciz(a,'',['4',None,None],kr=[CA,KOY,KOY],aci=(0,1,1),r=12,dol='#fef3e6',w=2.8)+S12(a,'12')+ciz(b,'',['6',None,None],kr=[CA,KOY,KOY],aci=(0,1,1),r=15,dol='#fef3e6',w=2.8)+S12(b,'x'))
AC=math.sqrt(36+39.0625-2*6*6.25*.28);T=tri(6,AC,6.25,18,58,0);A,B,C=T;D,E=bol(T,2/3)
assert abs((B[1]-A[1])/18*6.25/2-18)<1e-6
o72=svg(0,-116,224,136,f'<polygon points="{" ".join("%.1f %.1f"%p for p in(D,E,C,B))}" fill="#fde0c2"/>'+ln(A,B,CC,3)+ln(A,C,KOY,2.6)+ln(B,C,KOY,2.6)+ln(D,E,KOY,2.6)+par(D,E,.75)+par(B,C,.75)+ko(A,'A',0,-12-0)*0+lb(A,D,'4',CC,-11)+lb(D,B,'2',CC,-11)+tx(cen((A,D,E))[0],cen((A,D,E))[1]+3,'8',KOY,14)+tx((B[0]+C[0])/2-6,-17,'x',KOY,14))
def c7(d):
    s=tri(4,5,6,7,6,-4);t=tri(8,10,12,7,62,-4);kk=[KOY]*3
    return svg(0,-64,150,66,ciz(s,aci=(0,0,0),kr=kk,dol='#fde0c2',w=2)+(dose(t) if d else ciz(t,aci=(0,0,0),kr=kk,dol='#fbd3d3',w=2)))
B7=kutu(7,'Çevre ve Alan Oranı',u7,hu('Örnek 1: Büyük alan x = ?',o71,fr(12,'x')+ES+'('+c(fr(4,6),0)+')²'+ES+fr(4,9)+OK+'x = 27')+hu('Örnek 2: Boyalı alan x = ?',o72,'<span>'+fr(8,'S')+ES+'('+c(fr(4,6),2)+')²'+ES+fr(4,9)+OK+'S = 18<br><span style="font-weight:400;font-size:10.5px">(S: tüm alan)</span> x = 18 − 8 = 10</span>')
 +ht((c7(0),c7(1)),'Kenar 2 kat,<br>alan 2 kat<br>deme','Kenar 2 kat,<br>alan <b>4 kat</b>'))
# ---- 8 tuzaklar
def tz(t,s,y,d):return f'<div class="h tz"><b class="et">{t}</b>{s}<div class="z"><div>{YOK} {y}</div><div>{VAR} {d}</div></div></div>'
m=11
def gol(x,H_,S,l1,l2,bay):
    A,B,C=(x,-H_*m),(x,0),(x+S*m,0);o=arc(C,A,B,9 if not bay else 16,CC)
    if bay:o+=f'<polygon points="{x} {A[1]} {x-26} {A[1]+9} {x} {A[1]+18}" fill="{KIR}"/>'
    return o+ln(A,C,'#e0a100',1.8,'4 4')+ln(B,C,CA,3)+ln(A,B,CC,3)+tx(x-14-(4 if len(l1)>1 else 0),-H_*m/2+(8 if bay else 0),l1,CC)+tx(x+S*m/2,13,l2,CA)
t1=svg(0,-96,250,116,gol(50,2,1.5,'2 m','150 cm',0)+gol(150,8,6,'x','6 m',1))
r20=math.tan(math.radians(20));a=[(60,-88),(60-88*r20,0),(60+88*r20,0)];h40=75*math.tan(math.radians(40));b=[(195,-h40),(120,0),(270,0)]
def cen_(p,q):
    M=ara(p,q,.5);dx,dy=q[0]-p[0],q[1]-p[1];L=math.hypot(dx,dy);return ln((M[0]-dy/L*5,M[1]+dx/L*5),(M[0]+dy/L*5,M[1]-dx/L*5),KOY,1.8)
kk=[KOY]*3
t2=svg(0,-108,290,114,ciz(a,aci=(0,0,0),kr=kk,w=2.6)+arc(a[0],a[1],a[2],20,CC)+tx(60,-99,'40°',CC)+cen_(a[0],a[1])+cen_(a[0],a[2])+ciz(b,aci=(0,0,0),kr=kk,w=2.6)+arc(b[1],b[0],b[2],20,CC)+tx(158,-9.5,'40°',CC)+cen_(b[0],b[1])+cen_(b[0],b[2]))
a=yuk(6,3,24,14.5,.4);b=yuk(10,5,130,14.5,.4)
t3=svg(0,-84,290,104,ciz(a,'',['6',None,None],kr=[CA,KOY,KOY],r=13,dol='#fef3e6',w=2.8)+tx(cen(a)[0],cen(a)[1]+1,'9',KOY,13)+ciz(b,'',['x',None,None],kr=[CA,KOY,KOY],r=17,dol='#fef3e6',w=2.8)+tx(cen(b)[0],cen(b)[1]+3,'25',KOY,14))
a=tri(4,5,6,14,24,0);b=tri(6,7.5,9,14,136,0)
t4=svg(0,-84,290,104,ciz(a,'',['x',None,'4'],kr=[CA,gri,CC],r=15)+ciz(b,'',['9',None,'6'],kr=[CA,gri,CC],r=18))
B8=kutu(8,'Sık Tuzaklar','',tz('Birimleri eşitle: bayrak direği x = ?',t1,fr(2,'x')+ES+fr(150,6),fr(2,'x')+ES+fr('1,5',6)+OK+'<b>x = 8 m</b>')+tz('İki ikizkenarda da 40° var, benzer mi?',t2,'İkisinde de 40°<br>var diye benzer deme','40°-70°-70° ile<br>40°-40°-100° <b>benzer değil</b>')
 +tz('Alanlar 9 ve 25: x = ?',t3,fr(6,'x')+ES+fr(9,25),fr(6,'x')+ES+fr('√9','√25')+ES+fr(3,5)+OK+'<b>x = 10</b>')+tz('Küçük / büyük sırasını bozma: x = ?',t4,c(fr(4,6),2)+ES+c(fr(9,'x'),0),c(fr(4,6),2)+ES+c(fr('x',9),0)+OK+'<b>x = 6</b>'),'iki')
css='''.hata .s{font-size:10.5px!important;gap:2px!important}body>.serit,body>.bolum,.baslik-kutusu,.kutu{margin-right:2px}.gn .bk .ust1{padding-top:28px;padding-bottom:28px}.gn .bk .h{padding-top:13px;padding-bottom:22px}.gn .hata .s+.s{margin-top:8px}.sy{break-before:page}.bk .ust1{padding:14px 16px 12px 12px}.bk .h{padding:8px 4px 11px}.bk .h .y{min-height:44px;font-size:12px}.bk .h .et{margin-bottom:5px}
.uc.iki{grid-template-columns:1fr 1fr;border-top:0}.uc.iki .h:nth-child(3){border-left:0}.uc.iki .h:nth-child(n+3){border-top:1px solid var(--kenar)}
.tz .z{display:grid;grid-template-columns:auto auto;justify-content:center;gap:18px;align-items:center;margin-top:8px;font-size:11.8px;line-height:16px;text-align:left}.tz .z .frac{font-weight:700}'''
H=H.replace('</style></head>',css+'</style></head>').replace('</body>',f'<div class="sy gn">{B3}{B4}</div><div class="sy"></div>{B5}{B6}<div class="sy gn">{B7}{B8}</div></body>')
open(R+'tyt-ucgende-benzerlik-konu-ozeti/konu-ozeti.html','w',encoding='utf-8').write(H)
