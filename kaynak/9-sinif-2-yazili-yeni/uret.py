"""9. Sınıf 1. Dönem 2. Yazılı konu özeti (şekil ağırlıklı). Kullanım: python3 uret.py  ->  konu-ozeti.html"""
import os,sys,math
D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(D,'..','geo-akis'))
from sekil import tri,tx,ln,arc,svg,cok,rc,fr,COL,CSS_OZET

XR,YR,CV,KR='#1e3fd8','#12894f','#e8640c','#d02a2a'   # x, y, cevap, yanlış
K,GRI,EKS,MOR='#222','#9a9a9a','#555','#7a3db8'
def sp(s,c):return f'<span style="color:{c}">{s}</span>'
x_,y_,cv=lambda s:sp(s,XR),lambda s:sp(s,YR),lambda s:sp(s,CV)
def sayiyaz(v):return f'{v:g}'.replace('-','−').replace('.',',')
def nokta(p,c=K,dolu=True,r=4.2):
    return f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="{r}" fill="{c if dolu else "#fff"}" stroke="{c}" stroke-width="2"/>'
def okuc(p,q,c,w=2,b=7):
    "p'den q'ya oklu doğru parçası"
    a=math.atan2(q[1]-p[1],q[0]-p[0])
    u=lambda t,k:(q[0]-k*math.cos(a+t),q[1]-k*math.sin(a+t))
    return ln(p,(q[0]-b*.7*math.cos(a),q[1]-b*.7*math.sin(a)),c,w)+f'<polygon points="{q[0]:.1f},{q[1]:.1f} {u(.45,b)[0]:.1f},{u(.45,b)[1]:.1f} {u(-.45,b)[0]:.1f},{u(-.45,b)[1]:.1f}" fill="{c}"/>'
def et(x,y,s,c=K,z=11,a='middle'):return tx(x,y,s,c,z,'Sans',a)

# ---------- sayı doğrusu ----------
class SD:
    def __init__(s,lo,hi,W,x0=10):
        s.lo,s.hi,s.W,s.x0=lo,hi,W,x0;s.u=(W-2*x0-10)/(hi-lo)
    def X(s,v):return s.x0+(v-s.lo)*s.u+5
    def eksen(s,y=0,tik=(),etiket=(),z=11,renk=K):
        o=okuc((s.X(s.lo)-9,y),(s.X(s.hi)+13,y),EKS,1.4)
        for v in tik:o+=ln((s.X(v),y-4),(s.X(v),y+4),EKS,1.2)
        for v in etiket:
            t,c=(v,renk) if not isinstance(v,tuple) else v
            o+=et(s.X(t),y+17,sayiyaz(t),c,z)
        return o
    def aralik(s,a,b,y=0,c=XR,sol=True,sag=True,w=5,dash=''):
        assert s.lo<=a<b<=s.hi
        p,q=s.X(a),s.X(b)
        return ln((p+(0 if sol else 4),y),(q-(0 if sag else 4),y),c,w,dash)+nokta((p,y),c,sol)+nokta((q,y),c,sag)

# ---------- koordinat düzlemi ----------
class KD:
    def __init__(s,x1,x2,y1,y2,ux,uy=None):
        s.x1,s.x2,s.y1,s.y2,s.ux,s.uy=x1,x2,y1,y2,ux,uy or ux
    def P(s,x,y):return ((x-s.x1)*s.ux,(s.y2-y)*s.uy)
    def taban(s,ax=1,ay=1,xad=True):
        "ızgara + oklu eksenler; ax, ay ızgara adımı"
        o=''
        for i in range(math.ceil(s.x1/ax),math.floor(s.x2/ax)+1):
            a,b=s.P(i*ax,s.y1),s.P(i*ax,s.y2);o+=f'<line class="g" x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="#e3e6f2" stroke-width="1"/>'
        for i in range(math.ceil(s.y1/ay),math.floor(s.y2/ay)+1):
            a,b=s.P(s.x1,i*ay),s.P(s.x2,i*ay);o+=f'<line class="g" x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="#e3e6f2" stroke-width="1"/>'
        o+=okuc(s.P(s.x1,0),s.P(s.x2,0),EKS,1.4)+okuc(s.P(0,s.y1),s.P(0,s.y2),EKS,1.4)
        if xad:
            a,b=s.P(s.x2,0),s.P(0,s.y2);o+=et(a[0]+8,a[1],'x',XR,11)+et(b[0]+11,b[1]+4,'y',YR,11)
        return o
    def ciz(s,f,a,b,c=YR,w=2.8,dash='',kir=()):
        xs=sorted({a,b,*[k for k in kir if a<k<b]}|{a+(b-a)*i/60 for i in range(61)})
        pts=' '.join('%.1f,%.1f'%s.P(x,f(x)) for x in xs)
        for x in (a,b):assert s.y1-1e-9<=f(x)<=s.y2+1e-9,(x,f(x))
        return f'<polyline points="{pts}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linejoin="round"'+(f' stroke-dasharray="{dash}"' if dash else '')+'/>'
    def yaz(s,x,y,t,c=K,dx=0,dy=0,z=11,a='middle'):
        "beyaz zeminli etiket (ızgarayı keser)"
        p=s.P(x,y);X,Y=p[0]+dx,p[1]+dy;w=len(t)*z*.66+2
        x0=X-w/2 if a=='middle' else (X-1 if a=='start' else X-w+1)
        return f'<rect class="g" x="{x0:.1f}" y="{Y-z*.55:.1f}" width="{w:.1f}" height="{z*1.15:.1f}" fill="#fff"/>'+et(X,Y,t,c,z,a)
    def nk(s,x,y,c=K,dolu=True,r=4):return nokta(s.P(x,y),c,dolu,r)
    def kes(s,x1,y1,x2,y2,c=GRI):return ln(s.P(x1,y1),s.P(x2,y2),c,1.3,'4 3')
    def svg(s,ic,sol=4,sag=18,ust=6,alt=6):
        w=(s.x2-s.x1)*s.ux;h=(s.y2-s.y1)*s.uy
        return svg(-sol,-ust,round(w+sol+sag),round(h+ust+alt),ic)

# ---------- üçgen ----------
def aciT(A,B,C,u,x=0,y=0):
    "açıları A,B,C derece; en uzun kenar u piksel; [A,B,C]"
    assert abs(A+B+C-180)<1e-9
    s=[math.sin(math.radians(t)) for t in(A,B,C)];a,b,c=[v/max(s) for v in s]
    T=tri(c,b,a,u,x,y)
    for i,g in enumerate((A,B,C)):assert abs(derece(T[i],T[(i+1)%3],T[(i+2)%3])-g)<1e-6
    return T
def derece(v,p,q):
    a,b,c=math.dist(v,p),math.dist(v,q),math.dist(p,q);return math.degrees(math.acos((a*a+b*b-c*c)/(2*a*b)))
def yay(v,p,q,r,c,n=1):
    a=math.atan2(p[1]-v[1],p[0]-v[0]);b=math.atan2(q[1]-v[1],q[0]-v[0]);s=1 if (b-a+math.pi)%(2*math.pi)-math.pi>0 else 0
    f=lambda k,t:(v[0]+k*math.cos(t),v[1]+k*math.sin(t))
    o=f'<path d="M{v[0]:.1f} {v[1]:.1f} L{f(r,a)[0]:.1f} {f(r,a)[1]:.1f} A{r} {r} 0 0 {s} {f(r,b)[0]:.1f} {f(r,b)[1]:.1f} Z" fill="{c}" fill-opacity=".18"/>'
    for i in range(n):
        k=r-3.4*i;o+=f'<path d="M{f(k,a)[0]:.1f} {f(k,a)[1]:.1f} A{k} {k} 0 0 {s} {f(k,b)[0]:.1f} {f(k,b)[1]:.1f}" fill="none" stroke="{c}" stroke-width="1.6"/>'
    return o
def aciyaz(v,p,q,s,d,c=K,z=11):
    u=[((t[0]-v[0])/math.dist(t,v),(t[1]-v[1])/math.dist(t,v)) for t in(p,q)]
    x,y=u[0][0]+u[1][0],u[0][1]+u[1][1];L=math.hypot(x,y);return et(v[0]+x/L*d,v[1]+y/L*d,s,c,z)
def kenar(p,q,G,s,c=K,d=11,z=12):
    "kenar etiketi, G'den uzağa"
    nx,ny=p[1]-q[1],q[0]-p[0];L=math.hypot(nx,ny);nx/=L;ny/=L;mx,my=(p[0]+q[0])/2,(p[1]+q[1])/2
    if nx*(mx-G[0])+ny*(my-G[1])<0:nx,ny=-nx,-ny
    d+=abs(nx)*len(s)*z*.22
    return et(mx+nx*d,my+ny*d,s,c,z)
def mer(T):return (sum(p[0] for p in T)/3,sum(p[1] for p in T)/3)
def kose(T,adlar,d=13):
    G=mer(T);o=''
    for p,s in zip(T,adlar):
        L=math.dist(p,G);o+=tx(p[0]+(p[0]-G[0])/L*d,p[1]+(p[1]-G[1])/L*d,s,K,12,'Serif')
    return o
def kutuk(pts,ic,sol=6,sag=6,ust=6,alt=6):
    xs=[p[0] for p in pts];ys=[p[1] for p in pts]
    return svg(round(min(xs)-sol,1),round(min(ys)-ust,1),round(max(xs)-min(xs)+sol+sag),round(max(ys)-min(ys)+ust+alt),ic)

# ---------- kutu düzeni ----------
def kutu(no,ad,sekil,kural,cumle,o1,o2,h,cls=''):
    return (f'<div class="kutu {cls}"><div class="bas">{no}. {ad}</div><div class="ic"><div class="ust1"><div class="f">{sekil}</div>'
            f'<div class="k"><div class="b">{kural}</div><div class="n">{cumle}</div></div></div><div class="uc">{ornek(1,*o1)}{ornek(2,*o2)}{hata(*h)}</div></div></div>')
def ornek(n,soru,sek,*sat):
    return f'<div class="h"><b class="et">Örnek {n}: {soru}</b><div class="sk">{sek}</div><div class="y">{"<br>".join(sat)}</div></div>'
def hata(ys,yt,ds,dt,cls=""):
    "ys/ds: şekil, yt/dt: yazı"
    f=lambda i,c,s,t:f'<div class="s">{s}<div class="m"><b style="color:{c}">{i}</b> {t}</div></div>'
    return f'<div class="h hata {cls}"><b class="et">Sık hata</b>{f("✗",KR,ys,yt)}{f("✓",YR,ds,dt)}</div>'

# ========== 1. Aralıklar ==========
A,B=(-1,4),(2,9)
kes=(max(A[0],B[0]),min(A[1],B[1]));bir=(min(A[0],B[0]),max(A[1],B[1]))
assert kes==(2,4) and bir==(-1,9)
icA=lambda v:-1<=v<4
icB=lambda v:2<v<=9
assert not icA(4) and icA(-1) and not icB(2) and icB(9)
assert not(icA(2) and icB(2)) and not(icA(4) and icB(4)) and (icA(-1) or icB(-1)) and (icA(9) or icB(9))
s=SD(-3,6,400)
f=s.eksen(0,range(-3,7),range(-3,7),13)+s.aralik(-1,4,0,XR,True,False,7)
f+=et(s.X(-1),-22,'dâhil',XR,13)+et(s.X(4),-22,'hariç',XR,13)+et(s.X(1.5),-46,'A = [−1, 4)',XR,17)
f1=svg(0,-60,416,86,f)
def iki(sonuc,sol,sag):
    s=SD(-2,10,222)
    o=s.aralik(-1,4,-44,XR,True,False,5)+s.aralik(2,9,-22,MOR,False,True,5,'9 4')
    o+=et(s.X(-1)-16,-44,'A',XR,12)+et(s.X(9)+14,-22,'B',MOR,12)
    for v in sonuc:o+=ln((s.X(v),-55),(s.X(v),-4),GRI,1,'2 3')
    o+=s.eksen(0,range(-2,11),(-1,2,4,9),11)+s.aralik(*sonuc,0,CV,sol,sag,7)
    return svg(0,-60,226,86,o)
def mini4(dolu,c):
    s=SD(-1,4,112,8)
    return svg(0,-12,118,38,s.eksen(0,(),(-1,4),11)+s.aralik(-1,4,0,c,True,dolu,5))
B1=kutu(1,'Aralıklar',f1,'● dâhil &nbsp;[ ]<br>○ hariç &nbsp;( )','Nokta dolu mu, boş mu?',
 ('A ∩ B ?',iki(kes,False,False),f'B = {sp("(2, 9]",MOR)}',f'A ∩ B = {cv("(2, 4)")}'),
 ('A ∪ B ?',iki(bir,True,True),'aynı A ve B',f'A ∪ B = {cv("[−1, 9]")}'),
 (mini4(True,KR),'4 ∈ [−1, 4)',mini4(False,XR),'4 hariç:<br>boş nokta'))

# ========== 2. Sayı kümeleri ==========
o=''
for w,h,c,ad,orn,xx in((420,150,'#f4f5ff','ℝ','√2',378),(318,118,'#e8ebff','ℚ','1/2',278),(220,86,'#dbe0ff','ℤ','−3',180),(120,56,'#ccd4ff','ℕ','5',68)):
    o+=f'<rect x="0" y="{-h/2}" width="{w}" height="{h}" rx="16" fill="{c}" stroke="{XR}" stroke-width="1.6"/>'
for ad,orn,xx in(('ℕ','5',62),('ℤ','−3',170),('ℚ','1/2',269),('ℝ','√2',369)):
    o+=et(xx,-14,ad,'#0b1a7a',22)+et(xx,17,orn,K,15)
f2=svg(-3,-78,426,156,o)
tam=[v for v in range(-10,11) if -2.7<v<3.1];assert tam==[-2,-1,0,1,2,3] and len(tam)==6
s=SD(-3,4,222)
o=s.aralik(-2.7,3.1,-13,XR,False,False,5)+s.eksen(0,range(-3,5),range(-3,5),11)+''.join(nokta((s.X(v),0),CV,True,4.6) for v in tam)
o+=et(s.X(-2.7)+4,-29,'−2,7',XR,11.5)+et(s.X(3.1),-29,'3,1',XR,11.5)
o21=svg(0,-40,226,66,o)
assert .3<.35<.4
s=SD(0,1,222);o=s.eksen(0,[i/10 for i in range(11)],(0,1),11)+ln((s.X(.3),0),(s.X(.4),0),XR,6)
t=SD(.3,.4,222,30)
o+=ln((s.X(.3),7),(t.X(.3),38),GRI,1.2,'3 3')+ln((s.X(.4),7),(t.X(.4),38),GRI,1.2,'3 3')
o+=t.eksen(48,(.3,.35,.4),(.3,(.35,CV),.4),12)+t.aralik(.3,.4,48,XR,False,False,4)+nokta((t.X(.35),48),CV,True,5)
o22=svg(0,-9,226,85,o)
def mini7(d):
    s=SD(7,8,112,12);o=s.eksen(0,(7,8),(7,8),11)+nokta((s.X(7),0),K)+nokta((s.X(8),0),K)
    o+=(nokta((s.X(7.5),0),CV,True,5)+et(s.X(7.5),-17,'7,5',CV,11.5)) if d else et(s.X(7.5),-16,'?',KR,14)
    return svg(0,-28,118,54,o)
B2=kutu(2,'Sayı Kümeleri',f2,'ℕ ⊂ ℤ ⊂ ℚ ⊂ ℝ','ℚ ve ℝ’de iki sayının arasında hep başka sayı vardır.',
 ('kaç tam sayı?',o21,f'{x_("−2,7 &lt; x &lt; 3,1")}',f'−2, …, 3 → {cv("6 tane")}'),
 ('arada sayı?',o22,'0,3 ile 0,4 arasında',f'{cv("0,35")}'),
 (mini7(False),'7 ile 8 arasında tam sayı var',mini7(True),'ℤ’de yok,<br>ℚ’da 7,5 var'))

# ========== 3. Mutlak değer = uzaklık ==========
s=SD(0,10,420);o=s.eksen(0,(2,5,8),(),13)+s.aralik(2,8,0,XR,True,True,7)+nokta((s.X(5),0),K,True,5)
for v,t in((2,'a − r'),(5,'a'),(8,'a + r')):o+=et(s.X(v),22,t,XR if v!=5 else K,16)
o+=okuc((s.X(5),-25),(s.X(2),-25),CV,2.6,10)+okuc((s.X(5),-25),(s.X(8),-25),CV,2.6,10)
for v in(2,5,8):o+=ln((s.X(v),-33),(s.X(v),-9),GRI,1,'3 3')
o+=et(s.X(3.5),-42,'r',CV,18)+et(s.X(6.5),-42,'r',CV,18)
f3=svg(0,-60,426,100,o)
def merkez(a,r,c=XR,W=222,etk=True,dolu=True):
    lo,hi=a-r-1,a+r+1;s=SD(lo,hi,W,12)
    o=s.eksen(0,(a-r,a,a+r),(a-r,a,a+r),12)+s.aralik(a-r,a+r,0,c,dolu,dolu,5)+nokta((s.X(a),0),K)
    o+=okuc((s.X(a),-17),(s.X(a-r),-17),CV,2)+okuc((s.X(a),-17),(s.X(a+r),-17),CV,2)
    o+=et(s.X(a-r/2),-31,sayiyaz(r),CV,12)+et(s.X(a+r/2),-31,sayiyaz(r),CV,12)
    return svg(0,-42,W+4,68,o)
assert (2-6,2+6)==(-4,8) and all((abs(v-2)<=6)==(-4<=v<=8) for v in range(-20,21))
assert (12-.5,12+.5)==(11.5,12.5)
# terazi
o=rc(78,-92,66,32,'#dfe4f5',EKS,5)+et(111,-76,'x',XR,15)+rc(50,-60,122,8,'#aab3d0',EKS,2)+rc(62,-52,98,30,'#eef1ff',EKS,5)
o+=rc(80,-48,62,22,'#1b2147','',3)+et(111,-37,'12 kg','#8dffb0',12.5)
s=SD(11,13,222,14)
o+=s.eksen(18,(11.5,12,12.5),(11.5,12,12.5),11.5)+s.aralik(11.5,12.5,18,XR,True,True,5)+nokta((s.X(12),18),K)
o32=svg(0,-96,226,140,o)
assert all((abs(v/2-2)<=4)==(-2<=v/2<=6) for v in range(-20,21))
B3=kutu(3,'Mutlak Değer = Uzaklık',f3,f'|{x_("x")} − a| ≤ r<br>↓<br>a − r ≤ {x_("x")} ≤ a + r','a’ya uzaklık en çok r.',
 (f'|x − 2| ≤ 6',merkez(2,6),'2 − 6 ≤ x ≤ 2 + 6',f'x ∈ {cv("[−4, 8]")}'),
 ('sapma en çok 0,5',o32,f'|x − 12| ≤ 0,5',f'x ∈ {cv("[11,5; 12,5]")}'),
 (merkez(0,4,KR,206),'|x − 2| ≤ 4 için<br>−4 ≤ x ≤ 4',merkez(2,4,XR,206),'−2 ≤ x ≤ 6'))

# ========== 4. Doğrusal fonksiyon ==========
F=lambda x:2*x+1
g=KD(-3,4,-2,7,27)
o=g.taban()+g.ciz(F,-1.5,3)
o+=ln(g.P(1,F(1)),g.P(2,F(1)),XR,2.6)+ln(g.P(2,F(1)),g.P(2,F(2)),YR,2.6,'5 3')
o+=g.yaz(1.5,3,'1',XR,0,13,14)+g.yaz(2,4,'2',YR,13,0,14)+g.nk(1,3)+g.nk(2,5)+g.nk(0,1,CV,True,5.5)+g.yaz(0,1,'(0, 1)',CV,-39,-5,13)
o+=g.yaz(2.2,-1,'f(x) = 2x + 1',YR,0,0,12)
assert F(0)==1 and F(2)-F(1)==2
f4=g.svg(o)
a=(14-5)/(4-1);b=5-a*1;assert a==3 and b==2
g=KD(-1,5.6,-2,16,30,8)
o=g.taban()+g.ciz(lambda x:3*x+2,0,4.3)+ln(g.P(1,5),g.P(4,5),XR,2.4)+ln(g.P(4,5),g.P(4,14),YR,2.4,'5 3')
o+=g.nk(1,5)+g.nk(4,14)+g.nk(0,2,CV)+g.yaz(1,5,'(1, 5)',K,27,14)+g.yaz(4,14,'(4, 14)',K,-35,-2)+g.yaz(3,5,'3',XR,0,12,12)+g.yaz(4,9.5,'9',YR,12,0,12)+g.yaz(0,2,'2',CV,-14,-4,12)
o41=g.svg(o)
G=lambda x:-2*x+6;assert G(3)==0
g=KD(-1.6,5,-2,8,30,14.5)
o=g.taban()+g.ciz(G,-.8,3.8)+g.nk(3,0,CV,True,5.5)+g.yaz(3,0,'3',CV,-7,16,14)+g.nk(0,6)+g.yaz(0,6,'6',YR,-13,9,12)
o42=g.svg(o)
H=lambda x:-x+3;assert H(1)>H(2)
def mh(c):
    g=KD(-1,5,-1,4.5,15)
    return g.svg(g.taban(xad=False)+g.ciz(H,-.8,3.8,c),3,6,3,3)
B4=kutu(4,'Doğrusal Fonksiyon',f4,f'{y_("f(x)")} = a{x_("x")} + b<br><br>a = {fr(y_("Δy"),x_("Δx"))}','b: y eksenini kestiği yer.',
 ('f(x) = ?',o41,'f(1) = 5,&nbsp; f(4) = 14',f'a = {fr(9,3)} = 3,&nbsp; b = 2',cv('f(x) = 3x + 2')),
 ('sıfırı?',o42,'f(x) = −2x + 6',f'−2x + 6 = 0 → {cv("x = 3")}'),
 (mh(KR),'f(x) = −x + 3<br>artan',mh(YR),'a &lt; 0:<br>azalan'))

# ========== 5. Tanım ve görüntü ==========
N=[(-3,-3),(-1,3),(1,3),(3,-3),(5,-1)]
def P5(x):
    for (a,b),(c,d) in zip(N,N[1:]):
        if a<=x<=c:return b+(d-b)*(x-a)/(c-a)
kx=[p[0] for p in N]
assert P5(-2)==0 and P5(2)==0 and (min(kx),max(kx))==(-3,5) and (min(p[1] for p in N),max(p[1] for p in N))==(-3,3)
assert all((P5(i/100)>0)==(-200<i<200) for i in range(-300,501))
g=KD(-5.4,6,-4.9,4,32,21.5)
o=g.taban()
for x,y in((-3,-3),(5,-1)):o+=g.kes(x,y,x,-4.3,XR)
o+=g.kes(-3,-3,-4.3,-3,YR)+g.kes(-1,3,-4.3,3,YR)
o+=g.ciz(P5,-3,5,K,3,kir=kx)+g.nk(-3,-3)+g.nk(5,-1)
o+=ln(g.P(-3,-4.3),g.P(5,-4.3),XR,6)+g.nk(-3,-4.3,XR)+g.nk(5,-4.3,XR)+ln(g.P(-4.3,-3),g.P(-4.3,3),YR,6)+g.nk(-4.3,-3,YR)+g.nk(-4.3,3,YR)
o+=g.yaz(-3,-4.3,'−3',XR,-19,0,13)+g.yaz(5,-4.3,'5',XR,17,0,13)+g.yaz(-4.3,3,'3',YR,-16,0,13)+g.yaz(-4.3,-3,'−3',YR,-19,0,13)
o+=g.yaz(1,-4.3,'tanım',XR,0,-13,12)+g.yaz(-4.3,3.75,'görüntü',YR,0,0,11)
f5=g.svg(o,18,16,6,8)
L=lambda x:-x+5;assert L(1)==4 and L(6)==-1
g=KD(-1,7.6,-2.4,5.6,25,18)
o=g.taban()+g.kes(1,4,0,4,YR)+g.kes(6,-1,0,-1,YR)+g.kes(1,4,1,0,XR)+g.kes(6,-1,6,0,XR)+g.ciz(L,1,6)+g.nk(1,4)+g.nk(6,-1)
o+=ln(g.P(0,-1),g.P(0,4),YR,5)+g.yaz(0,4,'4',YR,-12,0,12)+g.yaz(0,-1,'−1',YR,-16,0,12)+g.yaz(1,0,'1',XR,-9,-10,12)+g.yaz(6,0,'6',XR,0,-13,12)
o51=g.svg(o)
g=KD(-4,6,-4,4.4,21,16)
o=g.taban()+g.ciz(P5,-3,5,K,2,kir=kx)+g.ciz(P5,-2,2,YR,4.5,kir=kx)+g.nk(-3,-3)+g.nk(5,-1)
o+=ln(g.P(-1.8,0),g.P(1.8,0),CV,5)+g.nk(-2,0,CV,False,4.5)+g.nk(2,0,CV,False,4.5)+g.yaz(-2,0,'−2',CV,-16,-12,12)+g.yaz(2,0,'2',CV,14,-12,12)
o52=g.svg(o)
def artan(d):
    g=KD(-1,5,-3,3,17,13)
    o=g.taban(xad=False)
    o+=g.ciz((lambda x:.5*x-2.6),0,4.6,YR) if not d else g.ciz(lambda x:2,0,4.6,YR)
    return g.svg(o,3,6,3,3)
B5=kutu(5,'Tanım ve Görüntü Kümesi',f5,f'{x_("x’e in: tanım")}<br>{x_("[−3, 5]")}<br><br>{y_("y’ye git: görüntü")}<br>{y_("[−3, 3]")}','Grafiği eksenlere düşür.',
 ('görüntü?',o51,'f: [1, 6] → ℝ, f(x) = −x + 5','f(1) = 4, f(6) = −1 → '+cv('[−1, 4]')),
 ('f(x) &gt; 0 nerede?',o52,'sıfırlar: −2 ve 2',f'x ∈ {cv("(−2, 2)")}'),
 (artan(False),'artan =<br>pozitif<br><br>bu artan,<br>ama negatif',artan(True),'artan: yükselir<br>pozitif: eksenin<br>üstünde<br>(bu sabit)','yan'),'kisa')

# ========== 6. Öteleme ve yansıma ==========
def don(f,a,b,oklar,yazi):
    g=KD(-3.4,4,-4,4.4,17.3)
    o=g.taban(xad=False)+g.ciz(lambda x:x,-3,3.4,GRI,2.4,'6 4')+g.ciz(f,a,b,YR)
    for p,q in oklar:o+=okuc(g.P(*p),g.P(*q),CV,2.6,9)
    return f'<div class="mg">{g.svg(o,2,4,3,3)}<b>{yazi}</b></div>'
assert all(f(x)==v for f,x,v in((lambda x:x+2,1,3),(lambda x:x-2,3,1),(lambda x:-x,2,-2)))
f6=('<div class="uclu">'+don(lambda x:x+2,-3,2.4,[((1,1),(1,3))],y_('f(x) + 2'))+don(lambda x:x-2,-2,3.4,[((1,1),(3,1))],y_('f(x − 2)'))
    +don(lambda x:-x,-3,3.4,[((2,2),(2,-2))],y_('−f(x)'))+'</div>')
g1=lambda x:2*(x+1)-4;g2=lambda x:-(x-2)-3
assert all(g1(x)==2*x-2 and g2(x)==-x-1 for x in range(-9,10)) and g1(0)==-2 and g1(1)==0 and g2(0)==-1 and g2(-1)==0
def gg(f,a,b,pts):
    g=KD(-4,4,-4,3.4,26,21)
    o=g.taban()+g.ciz(lambda x:x,-3,2.8,GRI,2,'6 4')+g.ciz(f,a,b)
    for x,y,dx,dy in pts:o+=g.nk(x,y,CV,True,5)+g.yaz(x,y,f'({sayiyaz(x)}, {sayiyaz(y)})',CV,dx,dy,12)
    return g.svg(o)
o61=gg(g1,-.9,2.6,[(0,-2,34,5),(1,0,27,11)])
o62=gg(g2,-3.6,2.8,[(0,-1,35,-5),(-1,0,-32,11)])
def vk(d):
    g=KD(-3,5,-1,3.6,14)
    o=g.taban(xad=False)+g.ciz(abs,-2.6,2.6,GRI,2,'5 3',(0,))+g.ciz(lambda x:abs(x-2) if d else abs(x+2),-.6 if d else -3,4.6 if d else .6 ,YR if d else KR,2.6,'',(2,-2))
    o+=okuc(g.P(0,-.55),g.P(2 if d else -2,-.55),CV,2.4,7)
    return g.svg(o,3,6,3,3)
B6=kutu(6,'Öteleme ve Yansıma',f6,f'{y_("f(x) + k")} ↑<br><br>{y_("f(x − r)")} →<br><br>{y_("−f(x)")} yansır','Gri kesikli: f(x) = x',
 ('g(x) = ?',o61,'g(x) = 2·f(x + 1) − 4, &nbsp;f(x) = x','2(x + 1) − 4 = '+cv('2x − 2')),
 ('g(x) = ?',o62,'g(x) = −f(x − 2) − 3, &nbsp;f(x) = x','−(x − 2) − 3 = '+cv('−x − 1')),
 (vk(False),'f(x − 2)<br>sola',vk(True),'f(x − 2)<br>sağa'))

# ========== 7. Mutlak değer fonksiyonu ==========
V=lambda x:abs(x-1)-3;W=lambda x:-abs(x+2)+3
assert V(1)==-3 and V(-2)==0 and V(4)==0 and W(-2)==3 and W(-5)==0 and W(1)==0
g=KD(-4,6,-4.4,4,18.2)
o=g.taban()+g.ciz(V,-3.6,5.6,kir=(1,))+g.nk(1,-3,CV,True,5)+g.nk(-2,0)+g.nk(4,0)
o+=g.yaz(1,-3,'(1, −3)',CV,13,19,12)+g.yaz(-2,0,'−2',XR,-15,13,12)+g.yaz(4,0,'4',XR,11,11,12)
a_=g.svg(o,4,16)
g=KD(-7,3,-4,4.4,18.2)
o=g.taban()+g.ciz(W,-6.6,2.6,kir=(-2,))+g.nk(-2,3,CV,True,5)+g.nk(-5,0)+g.nk(1,0)
o+=g.yaz(-2,3,'(−2, 3)',CV,0,-17,12)+g.yaz(-5,0,'−5',XR,-15,-13,12)+g.yaz(1,0,'1',XR,11,-11,12)
b_=g.svg(o,4,16)
f7=f'<div class="uclu"><div class="mg">{a_}<b>{y_("|x − 1| − 3")}</b></div><div class="mg">{b_}<b>{y_("−|x + 2| + 3")}</b></div></div>'
M=lambda x:abs(3*x-9);assert M(3)==0 and M(1)==6 and M(5)==6
g=KD(-1.2,7.2,-2,9,26,14)
o=g.taban()+g.kes(1,6,5,6,YR)+g.ciz(M,.4,5.8,kir=(3,))+g.nk(3,0,CV,True,5)+g.nk(1,6)+g.nk(5,6)
o+=g.yaz(3,0,'(3, 0)',CV,0,15,12)+g.yaz(1,6,'(1, 6)',K,27,-12,12)+g.yaz(5,6,'(5, 6)',K,-27,-12,12)
o71=g.svg(o)
assert [x for x in range(-30,31) if 2*abs(x-5)+1==9]==[1,9]
def dokuz(iki_,c,W=222):
    s=SD(0,10,W,8);o=s.eksen(0,(1,5,9),(1,5,9),12)+nokta((s.X(5),0),K)+nokta((s.X(9),0),c,True,5.5)
    o+=okuc((s.X(5),-17),(s.X(9),-17),c,2)+et(s.X(7),-31,'4',c,12)
    if iki_:o+=nokta((s.X(1),0),c,True,5.5)+okuc((s.X(5),-17),(s.X(1),-17),c,2)+et(s.X(3),-31,'4',c,12)
    return svg(0,-42,W+4,68,o)
B7=kutu(7,'Mutlak Değer Fonksiyonu',f7,'V: tepe<br>en küçük<br><br>ters V: tepe<br>en büyük','Tepede mutlak değerin içi 0.',
 ('f(x) = |3x − 9|',o71,f'3x − 9 = 0 → tepe {cv("(3, 0)")}','f(1) = 6,&nbsp; f(5) = 6'),
 ('x = ?',dokuz(True,CV),'2|x − 5| + 1 = 9','|x − 5| = 4',cv('x = 1 ya da x = 9')),
 (dokuz(False,KR,206),'|x − 5| = 4<br>yalnız x = 9',dokuz(True,CV,206),'x = 9 ve x = 1'))

# ========== 8. Doğrusal problemler ==========
TA=lambda x:50+8*x;TB=lambda x:20+11*x
assert TA(10)==TB(10)==130 and TB(9)<TA(9) and TA(11)<TB(11)
g=KD(0,16,0,200,23,.77)
o=g.taban(2,40,False)+g.kes(10,0,10,130)+g.kes(0,130,10,130)+g.ciz(TA,0,14.6)+g.ciz(TB,0,14.6,MOR,2.8,'8 4')+g.nk(10,130,CV,True,6)
o+=g.yaz(10,130,'(10, 130)',CV,-40,-17,13)+g.yaz(10,0,'10',XR,0,14,12)+g.yaz(0,130,'130',YR,-19,0,12)+g.yaz(0,50,'50',YR,-15,-2,12)+g.yaz(0,20,'20',MOR,-15,2,12)
o+=g.yaz(14.6,TA(14.6),'A: 50 + 8x',YR,-4,27,13)+g.yaz(14.6,TB(14.6),'B: 20 + 11x',MOR,-34,-13,13)
o+=g.yaz(5,30,'B ucuz',MOR,0,0,14)+g.yaz(13,70,'A ucuz',YR,0,0,14)+g.yaz(16,0,'x',XR,9,0,12)+g.yaz(0,200,'ücret',YR,24,3,11)
f8=g.svg(o,38,18,6,22)
assert min(x for x in range(0,200) if TA(x)<TB(x))==11
s=SD(7,14,222,10)
o=s.eksen(0,range(7,15),(8,9,10,(11,CV),12,13),12)+okuc((s.X(10)+4,0),(s.X(14)+8,0),CV,5,11)+nokta((s.X(10),0),CV,False,5)+nokta((s.X(11),0),CV,True,5.5)
o+=et(s.X(12),-16,'A ucuz',YR,11.5)+et(s.X(8.5),-16,'B ucuz',MOR,11.5)
o81=svg(0,-28,236,54,o)
kar=lambda x:130*x-(5000+80*x);assert kar(100)==0 and kar(101)>0 and min(x for x in range(1000) if kar(x)>0)==101
g=KD(0,160,0,21000,1.15,.0057)
o=g.taban(20,4000,False)+g.kes(100,0,100,13000)+g.ciz(lambda x:5000+80*x,0,150,MOR,2.6,'8 4')+g.ciz(lambda x:130*x,0,150)+g.nk(100,13000,CV,True,5)
o+=g.yaz(100,0,'100',XR,0,13,12)+g.yaz(0,5000,'5000',MOR,-21,0,11)+g.yaz(150,19500,'gelir',YR,-27,-6,11.5)+g.yaz(150,17000,'gider',MOR,-4,19,11.5)
o82=g.svg(o,36,14,6,20)
def yuz(d):
    s=SD(99.5,101.6,150,8);o=s.eksen(0,(100,101),(100,101),11)+okuc((s.X(100)+4,0),(s.X(101.6)+6,0),XR,4,9)
    o+=nokta((s.X(100),0),CV if d else KR,not d,5)+(nokta((s.X(101),0),CV,True,5) if d else '')
    return svg(0,-12,162,38,o)
B8=kutu(8,'Doğrusal Problemler',f8,f'Kesişim:<br>{x_("x = 10")}','Kesişimi bul, sonra hangisi altta bak.',
 ('A ne zaman ucuz?',o81,'50 + 8x &lt; 20 + 11x',f'x &gt; 10 → {cv("en az 11")}'),
 ('kâr için?',o82,'gider 5000, birim 80, fiyat 130','130x &gt; 5000 + 80x',f'x &gt; 100 → {cv("en az 101 ürün")}'),
 (yuz(False),'x &gt; 100:<br>en az 100',yuz(True),'en az 101<br>(100’de kâr 0)'))

# ========== 9. Üçgende kenarlar ==========
o='';x=0;boy=[]
for derece_,u in((35,20.5),(80,20.5),(130,20.5)):
    b,c=5,4;a=math.sqrt(b*b+c*c-2*b*c*math.cos(math.radians(derece_)));assert abs(b-c)<a<b+c;boy.append(a)
    T=tri(c,b,a,u,x,0);A,B,C=T;G=mer(T)
    o+=yay(A,B,C,15,CV)+ln(B,C,XR,4)+ln(A,B,K,3)+ln(A,C,K,3,'7 4')+kenar(A,B,G,'c',K,11,13)+kenar(A,C,G,'b',K,11,13)+kenar(B,C,G,'a',XR,13,15)
    x=max(p[0] for p in T)+28
    if derece_<130:o+=okuc((x-21,-30),(x-3,-30),CV,2.4,8);x+=12
assert boy==sorted(boy)
W9=x-28
f9=svg(-22,-126,round(W9+36),154,o)
vals=[v for v in range(1,40) if abs(11-4)<v<11+4];assert vals==list(range(8,15)) and len(vals)==7
T=tri(4,11,9,19,0,0);A,B,C=T;G=mer(T)
o91=kutuk(T,cok(T,'none',K,2.6)+kenar(A,B,G,'4')+kenar(A,C,G,'11')+kenar(B,C,G,'x',XR,12,14),20,20,8,24)
T=aciT(80,40,60,165);A,B,C=T;G=mer(T)
assert math.dist(A,C)<math.dist(A,B)<math.dist(B,C)
o=''
for i,(n,c) in enumerate(((3,XR),(2,YR),(1,CV))):
    o+=yay(T[i],T[(i+1)%3],T[(i+2)%3],17,c,n)
o+=ln(B,C,XR,3.4)+ln(C,A,YR,3.4,'8 4')+ln(A,B,CV,3.4,'2 4')+kose(T,'ABC')+aciyaz(A,B,C,'80°',31)+aciyaz(B,A,C,'40°',47)+aciyaz(C,A,B,'?',29,CV,14)
o92=kutuk(T,o,18,18,20,12)
assert 3+4==7 and not(3+4>7)
def duz(d):
    u=15
    if not d:
        o=''
        for i,(l,c) in enumerate(((3,CV),(4,YR),(7,XR))):o+=ln((0,i*16),(l*u,i*16),c,5)+et(l*u+12,i*16,str(l),c,12)
        return svg(-6,-10,130,52,o)
    o=ln((0,0),(105,0),XR,5)+ln((0,-14),(45,-14),CV,5)+ln((45,-14),(105,-14),YR,5,'9 3')+nokta((45,-14),K)
    o+=et(22,-30,'3',CV,12)+et(75,-30,'4',YR,12)+et(52,15,'7',XR,12)
    return svg(-10,-40,130,66,o)
B9=kutu(9,'Üçgende Kenarlar',f9,f'|b − c| &lt; {x_("a")} &lt; b + c','Büyük açının karşısında büyük kenar.',
 ('x tam sayı',o91,'11 − 4 &lt; x &lt; 11 + 4',f'8, …, 14 → {cv("7 değer")}'),
 ('kenarları sırala',o92,f'C = 180° − 80° − 40° = {cv("60°")}',cv('|AC| &lt; |AB| &lt; |BC|')),
 (duz(False),'3, 4, 7<br>üçgen olur',duz(True),'3 + 4 = 7:<br>düz çizgi'))

# ========== 10. Üçgende açılar ==========
def dis(Ad,Bd,u,etA,etB,etD,r=20,z=13,uz=.42,adlar=True,dB=19):
    T=aciT(Ad,Bd,180-Ad-Bd,u);A,B,C=T;Dk=(C[0]+uz*u,C[1])
    assert abs(derece(C,A,Dk)-(Ad+Bd))<1e-6
    o=yay(A,B,C,r,XR,2)+yay(B,A,C,r,YR,1)+yay(C,A,Dk,r,CV,1)
    o+=cok(T,'none',K,2.6)+ln(C,Dk,K,2.6,'7 4')
    o+=aciyaz(A,B,C,etA,r+15,XR,z)+aciyaz(B,A,C,etB,r+dB,YR,z)+aciyaz(C,A,Dk,etD,r+(21 if len(etD)>2 else 14),CV,z)
    if adlar:o+=tx(A[0],A[1]-12,'A',K,12,'Serif')+tx(B[0]-12,B[1],'B',K,12,'Serif')+tx(C[0],C[1]+14,'C',K,12,'Serif')+tx(Dk[0]+11,Dk[1],'D',K,12,'Serif')
    return T,Dk,o
T,Dk,o=dis(70,50,230,'α','β','α + β',26,17)
f10=kutuk([*T,Dk],o,26,24,22,26)
assert 35+70==105
T,Dk,o=dis(70,35,140,'70°','35°','?',18,12,.45,dB=33)
o101=kutuk([*T,Dk],o,20,20,20,22)
assert (180-100)/2==40
T=aciT(100,40,40,200);A,B,C=T;assert abs(math.dist(A,B)-math.dist(A,C))<1e-9
o=yay(A,B,C,18,XR,2)+yay(B,A,C,26,CV)+yay(C,A,B,26,CV)+cok(T,'none',K,2.6)
for p in(B,C):
    m=((A[0]+p[0])/2,(A[1]+p[1])/2);dx,dy=p[0]-A[0],p[1]-A[1];L=math.hypot(dx,dy);o+=ln((m[0]-dy/L*6,m[1]+dx/L*6),(m[0]+dy/L*6,m[1]-dx/L*6),K,2)
o+=aciyaz(A,B,C,'100°',33,XR,12)+aciyaz(B,A,C,'?',42,CV,15)+aciyaz(C,A,B,'?',42,CV,15)
o102=kutuk(T,o,10,10,10,10)
def md(d):
    T=aciT(70,50,60,80);A,B,C=T;Dk=(C[0]+42,C[1])
    o=(yay(C,A,B,14,XR)+yay(C,Dk,A,14,CV)) if d else (yay(C,A,B,14,KR)+yay(C,Dk,A,14,KR))
    o+=cok(T,'none',K,2.2)+ln(C,Dk,K,2.2,'6 3')
    return kutuk([*T,Dk],o,6,6,6,6)
B10=kutu(10,'Üçgende Açılar',f10,f'dış açı =<br>{cv("α + β")}','uzak iki iç açının toplamı',
 ('dış açı?',o101,'35° + 70° = '+cv('105°')),
 ('ikizkenar: taban?',o102,'(180° − 100°) / 2 = '+cv('40°')),
 (md(False),'dış açı =<br>yanındaki<br>iç açı',md(True),'yanındaki iç<br>+ dış = 180°'))

# ---------- sayfa (mavi tema) ----------
CSS=CSS_OZET+'''
.sy{height:962px;display:flex;flex-direction:column;gap:12px;break-before:page}.sy.ilk{height:767px;break-before:auto;gap:10px}
.sy>.kutu{flex:1 1 auto;min-height:0;margin:0 2px 0 0;display:flex;flex-direction:column}.kutu>.bas{flex:none}.kutu>.ic{flex:1;display:flex;flex-direction:column}
.ust1{flex:1;padding:4px 10px;gap:8px;justify-content:space-between}.ust1 .f{flex:none;width:440px}
.k .b{font-size:19px;line-height:25px;margin:0}.k .n{font-size:12.5px;line-height:17px;margin-top:12px;font-weight:700}
.uc{flex:none;grid-template-columns:234px 234px minmax(0,1fr)}.h{padding:5px 2px 6px}.h .et{font-size:12px;padding-left:5px}
.h .sk{flex:1;display:flex;align-items:center;justify-content:center;padding:3px 0}
.h .y{display:block;font-size:12.5px;line-height:18px;min-height:56px;font-weight:700;white-space:nowrap}
.sy.ilk .h .y,.kisa .h .y{min-height:38px}.hata.yan .s{flex-direction:row;justify-content:flex-start;text-align:left;padding-left:8px;gap:12px!important}.hata.yan svg{margin:0}
.hata .s{flex:1;flex-direction:column;justify-content:center;text-align:center;font-size:12px!important;line-height:15px;gap:2px!important}
.hata svg{margin:0 auto}.hata .m{font-weight:700}
.uclu{display:flex;justify-content:space-around;align-items:flex-end;text-align:center;font-size:14px}.mg b{display:block;margin-top:5px}
.frac{font-size:.95em}
.serit{background:#eef1ff;border-left-color:var(--mavi)}.bolum .t{color:#c9d2ff}'''
def sayfa(kutular,serit,alt):
    g=''.join(f'<div class="sy{"" if i else " ilk"}">{kutular[2*i]}{kutular[2*i+1]}</div>' for i in range(len(kutular)//2))
    return ('<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8"><meta name="ust-yazi" content="9. Sınıf Matematik • Konu Özeti">'
      '<meta name="qr" content="https://pdf.mustafaktoriyel.com/k/9-sinif-matematik-1-donem-2-yazili/"><link rel="stylesheet" href="../sablon.css">'
      f'<title>9. Sınıf Matematik 1. Dönem 2. Yazılı – Konu Özeti</title><style>{CSS}</style></head><body>'
      '<div class="baslik-kutusu"><img class="logo-tam" src="../logo-tam.png" alt="mustafaktoriyel"><div><h1>9. Sınıf Matematik<br>1. Dönem 2. Yazılı – Konu Özeti</h1>'
      f'<div class="alt">{alt}</div></div></div><div class="serit">{serit}</div><div class="bolum">1. DÖNEM 2. YAZILI <span class="t">(9. Sınıf)</span></div>{g}</body></html>')
H=sayfa([B1,B2,B3,B4,B5,B6,B7,B8,B9,B10],'<b>Önce şekle bak, sonra kuralı oku.</b> Örnekleri çözümü kapatıp kendin dene.',
 'Aralıklar • Sayı kümeleri • Mutlak değer • Doğrusal fonksiyon • Görüntü kümesi • Dönüşümler • V grafiği • Problemler • Üçgen')
open(os.path.join(D,'konu-ozeti.html'),'w',encoding='utf-8').write(H)
print('assert: tamam')
