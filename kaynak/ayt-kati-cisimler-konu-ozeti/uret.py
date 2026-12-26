"""AYT Katı Cisimler konu özeti üreticisi. Yeni düzen: sayfa başına bir konu. Kullanım: python3 uret.py  ->  konu-ozeti.html
Cisimler dik izdüşümle çizilir (arkadaki ayrıtlar kesikli). Cisimlerin yüzleri boş bırakılır; yalnız anlatılan kesit boyanır,
yazılar çizgiye ve dolguya değmeyecek yere konur. Her sayısal cevap assert ile denetlenir."""
import os,sys,math
D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(D,'..','geo-akis'))
from sekil import *
S=math.sqrt;PI=math.pi;R_=math.radians;dist=math.dist
ACIK=('#fde9d6','#fbdcbe','#fef3e8');GZ='#8a8178';KES='5 3.5';DOLU='#fde0c2'
TH,FI=R_(24),R_(20);K=math.sin(FI);CF=math.cos(FI)
def eq(a,b):assert abs(a-b)<1e-9,(a,b)

# ---------- cizim tuvali (sinir kutusu kendiliginden hesaplanir) ----------
class T:
    def __init__(s):s.o='';s.p=[]
    def ek(s,ic,*p):s.o+=ic;s.p+=p;return s
    def ln(s,p,q,c=Y,w=1.8,d=''):return s.ek(ln(p,q,c,w,d),p,q)
    def yz(s,p,m,c=KOY,z=11.5,f='Sans'):
        w=len(m)*z*.34
        return s.ek(tx(p[0],p[1],m,c,z,f),(p[0]-w,p[1]-z*.62),(p[0]+w,p[1]+z*.62))
    def zemin(s,p,m,z):
        "yazinin arkasina beyaz zemin (cizgilerin ustunde okunsun)"
        w=len(m)*z*.33+2
        return s.ek(f'<rect x="{p[0]-w:.1f}" y="{p[1]-z*.62:.1f}" width="{2*w:.1f}" height="{z*1.24:.1f}" rx="4" fill="#fff" fill-opacity=".93"/>')
    def cok(s,ps,f='none',k=Y,w=1.8,dash='',op=1):
        return s.ek(f'<g fill-opacity="{op}">'+cok(ps,f,k,w,dash)+'</g>',*ps)
    def nk(s,p,r=2.6):return s.ek(f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="{r}" fill="{Y}"/>',(p[0]-r,p[1]-r),(p[0]+r,p[1]+r))
    def daire(s,c_,r,f='none',w=1.8,k=Y):
        return s.ek(f'<circle cx="{c_[0]:.1f}" cy="{c_[1]:.1f}" r="{r:.1f}" fill="{f}" stroke="{k}" stroke-width="{w}"/>',(c_[0]-r,c_[1]-r),(c_[0]+r,c_[1]+r))
    def yol(s,d,f='none',k=Y,w=1.8,dash='',op=1,*p):
        return s.ek(f'<path d="{d}" fill="{f}" fill-opacity="{op}" stroke="{k}" stroke-width="{w}"{f" stroke-dasharray=\"{dash}\"" if dash else ""} stroke-linejoin="round"/>',*p)
    def svg(s,pad=3):
        xs=[p[0] for p in s.p];ys=[p[1] for p in s.p]
        return svg(round(min(xs)-pad,1),round(min(ys)-pad,1),round(max(xs)-min(xs)+2*pad),round(max(ys)-min(ys)+2*pad),s.o)

# ---------- 3 boyut ----------
def pr(P,u,o=(0,0)):
    x,y,z=P;x1=x*math.cos(TH)-z*math.sin(TH);z1=x*math.sin(TH)+z*math.cos(TH)
    return (o[0]+x1*u,o[1]-(y*CF-z1*K)*u)
def don(n):
    x,y,z=n;return (x*math.cos(TH)-z*math.sin(TH),y,x*math.sin(TH)+z*math.cos(TH))
def cokyuz(t,V,F,u,o=(0,0),dol=True,w=1.8,op=1,renk=Y,fill=None):
    "disbukey cokyuzlu: V kose listesi, F yuz kose indisleri. Gizli ayrit kesikli."
    G=[sum(v[i] for v in V)/len(V) for i in range(3)];P=[pr(v,u,o) for v in V];gor=[];E={}
    for f in F:
        a,b,c_=(V[i] for i in f[:3]);e=[b[i]-a[i] for i in range(3)];g=[c_[i]-a[i] for i in range(3)]
        n=[e[1]*g[2]-e[2]*g[1],e[2]*g[0]-e[0]*g[2],e[0]*g[1]-e[1]*g[0]]
        if sum(n[i]*(a[i]-G[i]) for i in range(3))<0:n=[-q for q in n]
        r=don(n);L=math.hypot(*n);v=(r[1]*K+r[2]*CF)/L;gor.append(v>1e-6)
        for i in range(len(f)):E.setdefault(frozenset((f[i],f[(i+1)%len(f)])),[]).append(v>1e-6)
        if dol and v>1e-6:
            renkli=fill or (ACIK[2] if r[1]/L>.5 else ACIK[0] if r[2]/L>.6 else ACIK[1])
            t.cok([P[i] for i in f],renkli,'none',0,op=op)
    for e,v in E.items():
        a,b=sorted(e)
        if not any(v):t.ln(P[a],P[b],GZ if renk==Y else renk,1.2,KES)
    for e,v in E.items():
        a,b=sorted(e)
        if any(v):t.ln(P[a],P[b],renk,w)
    return P
def prizma_v(taban,h,y0=0):
    n=len(taban);V=[(x,y0,z) for x,z in taban]+[(x,y0+h,z) for x,z in taban]
    F=[list(range(n)),list(range(n,2*n))]+[[i,(i+1)%n,(i+1)%n+n,i+n] for i in range(n)]
    return V,F
def kutu3(a,b,h,y0=0):
    "a: en (x), b: derinlik (z), h: yukseklik; 0-3 alt, 4-7 ust; 0 arka-sol,1 arka-sag,2 on-sag,3 on-sol"
    return prizma_v([(-a/2,-b/2),(a/2,-b/2),(a/2,b/2),(-a/2,b/2)],h,y0)
def dis(t,p,q,m,c=KOY,d=11,z=11.5,tt=.5,G=None):
    "p-q ayritinin ortasina, sekil merkezinden (G) disari dogru etiket"
    M=ara(p,q,tt);dx,dy=q[0]-p[0],q[1]-p[1];L=math.hypot(dx,dy);nx,ny=dy/L,-dx/L
    if G and nx*(M[0]-G[0])+ny*(M[1]-G[1])<0:nx,ny=-nx,-ny
    e=d+max(0,len(m)*z*.3-4)*abs(nx)
    t.yz((M[0]+nx*e,M[1]+ny*e),m,c,z)
def orta(P):return (sum(p[0] for p in P)/len(P),sum(p[1] for p in P)/len(P))
def dik3(t,v,a,b,u,o=(0,0),s=.5):
    "v kosesinde a ve b yonlerine dik aci isareti (3 boyutlu)"
    def ilr(y):
        d=[y[i]-v[i] for i in range(3)];L=math.hypot(*d);return [d[i]/L*s for i in range(3)]
    e,g=ilr(a),ilr(b)
    q=[pr([v[i]+e[i] for i in range(3)],u,o),pr([v[i]+e[i]+g[i] for i in range(3)],u,o),pr([v[i]+g[i] for i in range(3)],u,o)]
    t.ln(q[0],q[1],Y,1).ln(q[1],q[2],Y,1)

# ---------- donel cisimler (ekran koordinati) ----------
def yarim(t,c_,a,b,on=True,k=Y,w=1.8,d=''):
    "elipsin on (alt) ya da arka (ust) yarisi"
    x,y=c_;return t.yol(f'M{x-a:.1f} {y:.1f} A{a:.1f} {b:.1f} 0 0 {0 if on else 1} {x+a:.1f} {y:.1f}','none',k,w,d,1,(x-a,y),(x+a,y),(x,y+b if on else y-b))
def elips(t,c_,a,b,f,k=Y,w=1.8,op=1):
    x,y=c_;return t.yol(f'M{x-a:.1f} {y:.1f} A{a:.1f} {b:.1f} 0 1 0 {x+a:.1f} {y:.1f} A{a:.1f} {b:.1f} 0 1 0 {x-a:.1f} {y:.1f}Z',f,k,w,'',op,(x-a,y-b),(x+a,y+b))
def silindir(t,r,h,u,o=(0,0),dol=True):
    x,y=o;a=r*u;b=a*K;H=h*u*CF
    if dol:t.yol(f'M{x-a} {y-H} L{x-a} {y} A{a} {b} 0 0 0 {x+a} {y} L{x+a} {y-H}Z',ACIK[0],'none',0,'',1,(x-a,y-H),(x+a,y+b))
    yarim(t,(x,y),a,b,False,GZ,1.2,KES);yarim(t,(x,y),a,b)
    t.ln((x-a,y),(x-a,y-H)).ln((x+a,y),(x+a,y-H));elips(t,(x,y-H),a,b,ACIK[2] if dol else 'none')
    return a,b,H
def koni(t,r,h,u,o=(0,0),dol=True):
    x,y=o;a=r*u;b=a*K;H=h*u*CF;assert H>b
    ty=y-b*b/H;tx_=a*S(1-(b/H)**2)    # tepeden taban elipsine teget noktalari
    L,R=(x-tx_,ty),(x+tx_,ty);Tp=(x,y-H)
    if dol:t.yol(f'M{Tp[0]} {Tp[1]} L{L[0]} {L[1]} A{a} {b} 0 1 0 {R[0]} {R[1]}Z',ACIK[0],'none',0,'',1,Tp,(x-a,y),(x+a,y+b))
    t.yol(f'M{L[0]} {L[1]} A{a} {b} 0 0 1 {R[0]} {R[1]}','none',GZ,1.2,KES,1,L,R,(x,y-b))
    t.yol(f'M{L[0]} {L[1]} A{a} {b} 0 1 0 {R[0]} {R[1]}','none',Y,1.8,'',1,(x-a,y),(x+a,y),(x,y+b))
    t.ln(Tp,L).ln(Tp,R);return Tp,L,R
def koni_olcu(t,r,h,u,o=(0,0),hs='h',rs='r',ls='l',lc=CA,rc_=CB,hc=CC):
    x,y=o;Tp,L,R=koni(t,r,h,u,o);a=r*u
    t.ln(Tp,(x,y),hc,1.6,KES).ln((x,y),(x+a,y),rc_,1.6,KES).ek(da((x,y),Tp,(x+a,y),7)).nk((x,y))
    if ls:t.ln(Tp,R,lc,2.6);dis(t,Tp,R,ls,lc,10,13,.5,(x,y-h*u/2))
    if hs:t.yz((x-4-len(hs)*4,y-h*u*CF*.36),hs,hc,12.5)
    if rs:t.yz((x+a*.5,y-9),rs,rc_,12.5)
def kure(t,R,u,o=(0,0),f=ACIK[0]):
    x,y=o;a=R*u;t.daire(o,a,f,2);yarim(t,o,a,a*K,False,GZ,1.2,KES);yarim(t,o,a,a*K,True,Y,1.2);return a
def yarimkure(t,r,u,o=(0,0)):
    x,y=o;a=r*u;b=a*K
    t.yol(f'M{x-a} {y} A{a} {a} 0 0 0 {x+a} {y}Z',ACIK[0],Y,2,'',1,(x-a,y),(x+a,y+a));elips(t,o,a,b,ACIK[2]);return a


# ---------- ortak yardimcilar ----------
def v_(*a):return tuple(a)
def add(p,q):return tuple(a+b for a,b in zip(p,q))
def sub(p,q):return tuple(a-b for a,b in zip(p,q))
def mul(p,k):return tuple(a*k for a in p)
def dot(p,q):return sum(a*b for a,b in zip(p,q))
def crs(a,b):return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
def nrm(a):return S(dot(a,a))
def alan(ps):
    "duzlemsel uzay cokgeninin alani (Newell)"
    s=(0,0,0)
    for i in range(len(ps)):s=add(s,crs(ps[i],ps[(i+1)%len(ps)]))
    return nrm(s)/2
def bos_yaz(t,capa,m,c=KOY,z=13):
    "capaya en yakin, hicbir cizgiye degmeyen yere yazar (sekil cizildikten SONRA cagrilir)"
    import re
    seg=[((float(a),float(b)),(float(c_),float(d))) for a,b,c_,d in re.findall(r'<line x1="([-\d.]+)" y1="([-\d.]+)" x2="([-\d.]+)" y2="([-\d.]+)"',t.o)]
    w=len(m)*z*.33+2.5;h_=z*.42+2.5
    def bos(x,y):
        return not any(abs(a[0]+(b[0]-a[0])*i/200-x)<w and abs(a[1]+(b[1]-a[1])*i/200-y)<h_ for a,b in seg for i in range(201))
    ad=sorted(((dx,dy) for dx in range(-40,41) for dy in range(-22,23)),key=lambda d:d[0]**2+2*d[1]**2)
    for dx,dy in ad:
        if bos(capa[0]+dx,capa[1]+dy):return t.yz((capa[0]+dx,capa[1]+dy),m,c,z)
    raise AssertionError('bos yer yok '+m)
def kup(a,b=None,c_=None):
    b=b or a;c_=c_ or a
    return kutu3(a,c_,b,-b/2)    # a: en, b: yukseklik, c_: derinlik; merkez orijinde
def kdis(t,P,i,j,m,G,c=KOY,d=11,z=12.5,tt=.5):dis(t,P[i],P[j],m,c,d,z,tt,G)
def cizgi(t,p,q,c=CA,w=2.4,d=''):return t.ln(p,q,c,w,d)
def yazi(t,p,m,dx=0,dy=0,c=KOY,z=12.5):return t.yz((p[0]+dx,p[1]+dy),m,c,z)
def sira(*f,gap=8,al='flex-end'):return f'<div style="display:flex;gap:{gap}px;justify-content:space-around;align-items:{al};width:100%">{"".join(f)}</div>'
def pan(svg_,ad,fm=''):return f'<div class="pn">{svg_}<div class="pa">{ad}</div>'+(f'<div class="pf">{fm}</div>' if fm else '')+'</div>'
def ust(figs,fm,cumle):return f'<div class="ustk">{sira(*figs)}<div class="alt2"><span class="fm">{fm}</span><span class="cm">{cumle}</span></div></div>'

sys.path.insert(0,os.path.join(D,'..','ayt-analitik-geometri-konu-ozeti'));sys.dont_write_bytecode=True
from e_ortak import H1,ht,kutu,bitir
H=H1
hu=H1

# ---------- 1. Cisim kesitleri ----------
def kup_kesit(u,a,pts,noktalar=True,w=1.6):
    t=T();V,F=kup(a);P=[pr(v,u) for v in V]
    Q=[pr(p,u) for p in pts];t.cok(Q,DOLU,TUR_,2.2)
    cokyuz(t,V,F,u,dol=False,w=w)
    if noktalar:
        for q in Q:t.nk(q,3)
    return t,V,P
TUR_=CC
h=.5
kos=[(-h,-h,-h),(h,-h,h),(h,h,h),(-h,h,-h)]
uc=[(-h,h,h),(h,h,-h),(h,-h,h)]   # (h,h,h) kosesinin uc komsusu
alti=[(h,h,0),(0,h,h),(-h,0,h),(-h,-h,0),(0,-h,-h),(h,0,-h)]
eq(alan(kos),S(2));eq(alan(uc),S(3)/2);eq(alan(alti),3*S(3)/4)
for i in range(6):eq(dist(alti[i],alti[(i+1)%6]),S(2)/2)
def buyut(ps,a):return [mul(p,a) for p in ps]
def fig1(ps):
    t,V,P=kup_kesit(21,3,buyut(ps,3));G=orta(P);kdis(t,P,3,2,'a',G);return t.svg()
g1=[pan(fig1(kos),'Köşegen düzlemi','A = a²√2'),pan(fig1(uc),'Bir köşenin üç komşusu','A = a²√3 / 2'),pan(fig1(alti),'Altı ayrıt ortası','A = 3√3a² / 4')]
# ornek 1: 6 x 8 tabanli, 9 yukseklikli prizma
def pr689(u):
    t=T();V,F=kup(6,9,8);P=[pr(v,u) for v in V]
    t.cok([P[0],P[2],P[6],P[4]],DOLU,CC,2);cokyuz(t,V,F,u,dol=False,w=1.6);G=orta(P)
    kdis(t,P,3,2,'6',G);kdis(t,P,2,1,'8',G);kdis(t,P,1,5,'9',G);return t,V
t,V=pr689(6.4);eq(alan([V[0],V[2],V[6],V[4]]),90);o11=t.svg()
# ornek 2: kup 4, uc komsu kose
t,V,P=kup_kesit(13.5,4,buyut(uc,4));G=orta(P);kdis(t,P,3,2,'4',G);o12=t.svg();eq(alan(buyut(uc,4)),8*S(3))
def h1(d_):
    t=T();u=11;V,F=kup(3);P=[pr(v,u) for v in V]
    t.cok([P[i] for i in ((0,2,6,4) if d_ else (3,2,6,7))],'#e2f3ea' if d_ else '#fbdada',CB if d_ else KIR,2);cokyuz(t,V,F,u,dol=False,w=1.2);return t.svg()
B1=kutu(1,'Cisim Kesitleri',ust(g1,'Küpün ayrıtı: a','Kesitin kenarlarını Pisagor ile bul.'),
 hu('Örnek 1: Taralı kesitin alanı?',o11,'√(6² + 8²) = 10<br>10 · 9 = 90')+hu('Örnek 2: Küpte üçgenin alanı?',o12,'Kenar 4√2<br>(4√2)²√3 / 4 = 8√3')
 +ht((h1(0),h1(1)),'Köşegen<br>düzlemi: a²','Bir kenar a√2:<br><b>a²√2</b>'))

# ---------- 2. Uzaklik ve aci ----------
def aci_yayi(t,O,p,q,r=20,c=CC):
    a=math.atan2(p[1]-O[1],p[0]-O[0]);b=math.atan2(q[1]-O[1],q[0]-O[0]);d=(b-a+PI)%(2*PI)-PI
    ps=[(O[0]+r*math.cos(a+d*i/16),O[1]+r*math.sin(a+d*i/16)) for i in range(17)]
    for i in range(16):t.ln(ps[i],ps[i+1],c,2)
def kose_aci(u,a,b,c_,et,th=True,hs=''):
    "taban kosegeni + cisim kosegeni"
    t=T();V,F=kup(a,b,c_);P=cokyuz(t,V,F,u,dol=False,w=1.6);G=orta(P)
    cizgi(t,P[3],P[1],CB,2.2,KES);cizgi(t,P[3],P[5],CA);cizgi(t,P[1],P[5],CC)
    aci_yayi(t,P[3],P[1],P[5],30);t.nk(P[3]).nk(P[5])
    for (i,j),s in zip(((3,2),(2,1),(1,5)),et):
        if s:kdis(t,P,i,j,s,G)
    if th:yazi(t,P[3],'θ',-11,-7,CC,13)
    return t,V,P
t,V,P=kose_aci(21,3,3,3,('a','',''));f21=t.svg()
d_=sub(V[5],V[3]);tb=sub(V[1],V[3]);eq(d_[1]/nrm(tb),1/S(2))
def ayak(p,a,b):
    e=sub(b,a);return add(a,mul(e,dot(sub(p,a),e)/dot(e,e)))
t=T();V,F=kup(3);P=cokyuz(t,V,F,21,dol=False,w=1.6)
H=ayak(V[1],V[3],V[5]);eq(dist(V[1],H),3*S(6)/3);h_=pr(H,21)
cizgi(t,P[3],P[5]);cizgi(t,P[1],h_,CC,2.6);t.nk(P[1]).nk(h_);kdis(t,P,3,2,'a',orta(P));yazi(t,P[1],'K',10,8);f22=t.svg()
t=T();V,F=kup(3);P=[pr(v,21) for v in V]
# K: siluette kalan ust kose; uc komsusunun duzlemi boyanir
K3=V[7];N=[V[4],V[6],V[3]];M=mul(add(add(N[0],N[1]),N[2]),1/3);eq(dist(K3,M),3*S(3)/3)
t.cok([pr(p,21) for p in N],DOLU,CC,2);cokyuz(t,V,F,21,dol=False,w=1.6)
cizgi(t,pr(K3,21),pr(M,21),CA,2.6,KES);t.nk(pr(K3,21)).nk(pr(M,21));kdis(t,P,3,2,'a',orta(P));yazi(t,pr(K3,21),'K',-11,-4);f23=t.svg()
g2=[pan(f21,'Köşegen–taban açısı','tanθ = 1 / √2'),pan(f22,'K’nin köşegene uzaklığı','a√6 / 3'),pan(f23,'K’nin düzleme uzaklığı','a√3 / 3')]
# ornek 1: 9 x 12 taban, yukseklik 5√3
t,V,P=kose_aci(5,9,5*S(3),12,('9','12','5√3'));o21=t.svg()
tb=sub(V[1],V[3]);eq(nrm(tb),15);eq(math.degrees(math.atan(5*S(3)/15)),30)
# ornek 2: kup 3√6
a=3*S(6);t=T();V,F=kup(a);P=cokyuz(t,V,F,7.6,dol=False,w=1.6);H=ayak(V[1],V[3],V[5]);eq(dist(V[1],H),6);h_=pr(H,7.6)
cizgi(t,P[3],P[5]);cizgi(t,P[1],h_,CC,2.6);t.nk(P[1]).nk(h_);kdis(t,P,3,2,'3√6',orta(P));yazi(t,P[1],'x',11,6,CC,13);o22=t.svg()
def h2(ok_):
    t=T();u=10;V,F=kup(4,2.4,3);P=cokyuz(t,V,F,u,dol=False,w=1.2);i=3;j=1 if ok_ else 2;k=5 if ok_ else 6
    c_=CB if ok_ else KIR;cizgi(t,P[i],P[j],c_,2.6);cizgi(t,P[i],P[5],CA,2);cizgi(t,P[j],P[5],c_,1.6,'' if ok_ else KES);return t.svg()
B2=kutu(2,'Uzaklık ve Açı',ust(g2,'Cisim köşegeni: a√3','Uzaklık, dik olarak ölçülür.'),
 hu('Örnek 1: θ kaç derece?',o21,'Taban köşegeni 15<br>tanθ = 5√3 / 15 → 30°')+hu('Örnek 2: Küpte x kaç?',o22,'x = a√6 / 3<br>= 3√6 · √6 / 3 = 6')
 +ht((h2(0),h2(1)),'Açı, taban<br>ayrıtıyla','Açı, taban<br><b>köşegeniyle</b>'))

# ---------- 3. Duzgun dortyuzlu ve sekizyuzlu ----------
def dortyuz_v(a):
    R=a/S(3);H=a*S(6)/3
    V=[(R*math.cos(R_(g)),0,R*math.sin(R_(g))) for g in (138,18,258)]+[(0,H,0)]
    for i in range(4):
        for j in range(i):eq(dist(V[i],V[j]),a)
    return V,[[0,1,2],[0,1,3],[1,2,3],[2,0,3]],H
def dortyuz(u,a,hs='',as_='',w=1.8):
    t=T();V,F,H=dortyuz_v(a);P=cokyuz(t,V,F,u,dol=False,w=w);O=pr((0,0,0),u)
    if hs:
        cizgi(t,P[3],O,CC,2.2,KES);t.nk(O);dik3(t,(0,0,0),(0,H,0),V[0],u,s=a*.09)
    if as_:
        i,j=max([(0,1),(1,2),(2,0)],key=lambda e:P[e[0]][1]+P[e[1]][1]);kdis(t,P,i,j,as_,orta(P),d=12)
    return t,V,P,O
def hacim4(V):return abs(dot(sub(V[1],V[0]),crs(sub(V[2],V[0]),sub(V[3],V[0]))))/6
def sekiz(u,a,as_='',boya=True):
    t=T();s=a/S(2)
    V=[(s,0,0),(0,0,s),(-s,0,0),(0,0,-s),(0,s,0),(0,-s,0)]
    F=[[i,(i+1)%4,k] for i in range(4) for k in (4,5)]
    P=[pr(v,u) for v in V]
    if boya:t.cok(P[:4],DOLU,'none',0)
    cokyuz(t,V,F,u,dol=False,w=1.8)
    for i,j in F and ((0,1),(1,2),(2,3),(3,0)):pass
    eq(dist(V[0],V[1]),a);eq(dist(V[0],V[4]),a)
    if as_:
        i,j=max([(0,4),(1,4),(2,4),(3,4)],key=lambda e:P[e[0]][0]);kdis(t,P,i,j,as_,orta(P),d=12)
    return t,V,P
t,V,P,O=dortyuz(34.5,3,hs='h',as_='a')
bos_yaz(t,ara(P[3],O,.6),'h',CC);f31=t.svg()
V4,_,H4=dortyuz_v(1);eq(hacim4(V4),S(2)/12);eq(H4,S(6)/3);eq(4*S(3)/4,S(3))
t,V,P=sekiz(34.5,3,'a');f32=t.svg()
s=1/S(2);eq(2*((2*s*s)*s)/3,S(2)/3);eq(8*S(3)/4,2*S(3))
g3=[pan(f31,'Düzgün dörtyüzlü','h = a√6 / 3<br>V = a³√2 / 12 &nbsp; A = a²√3'),pan(f32,'Düzgün sekizyüzlü','İki kare piramit<br>V = a³√2 / 3 &nbsp; A = 2a²√3')]
a=6*S(2);t,V,P,O=dortyuz(12.5,a,as_='6√2');o31=t.svg();eq(hacim4(dortyuz_v(a)[0]),72)
a=3*S(2);t,V,P=sekiz(17,a,'3√2');o32=t.svg();eq(a**3*S(2)/3,36)
def h3(ok_):
    t,V,P,O=dortyuz(19,3,w=1.2);F_=pr(ara3(V[0],V[1],.5),19) if not ok_ else O
    cizgi(t,P[3],F_,CB if ok_ else KIR,2.6);t.nk(F_);return t.svg()
def ara3(p,q,k):return add(p,mul(sub(q,p),k))
B3=kutu(3,'Dörtyüzlü ve Sekizyüzlü',ust(g3,'Tüm ayrıtlar: a','Yükseklik, tabanın ağırlık merkezine iner.'),
 hu('Örnek 1: Dörtyüzlünün hacmi?',o31,'V = (6√2)³ · √2 / 12<br>= 72')+hu('Örnek 2: Sekizyüzlünün hacmi?',o32,'V = (3√2)³ · √2 / 3<br>= 36')
 +ht((h3(0),h3(1)),'h = a√3 / 2<br>(yüz yüksekliği)','Cisim yüksekliği<br><b>a√6 / 3</b>'))

# ---------- 4. Kesik piramit ve kesik koni ----------
def kpir(u,a,b,h,et=(),hs='',w=1.8,o=(0,0)):
    "a: alt, b: ust kare ayriti"
    t=T();V=[(x*a/2,0,z*a/2) for x,z in((-1,-1),(1,-1),(1,1),(-1,1))]+[(x*b/2,h,z*b/2) for x,z in((-1,-1),(1,-1),(1,1),(-1,1))]
    F=[[0,1,2,3],[4,5,6,7]]+[[i,(i+1)%4,(i+1)%4+4,i+4] for i in range(4)]
    P=cokyuz(t,V,F,u,dol=False,w=w);G=orta(P)
    if hs:
        O,U=pr((0,0,0),u),pr((0,h,0),u);cizgi(t,O,U,CC,2.2,KES);t.nk(O).nk(U)
    return t,V,P,G
def fkoni(u,R,r,h,dol=False,w=1.8):
    "kesik koni; taban merkezi (0,0)"
    t=T();a,b,H=R*u,r*u,h*u*CF
    yarim(t,(0,0),a,a*K,False,GZ,1.2,KES);yarim(t,(0,0),a,a*K,True,Y,w)
    elips(t,(0,-H),b,b*K,'none',Y,w);t.ln((-a,0),(-b,-H),Y,w).ln((a,0),(b,-H),Y,w);return t,a,b,H
def fkoni_olcu(u,R,r,h,Rs,rs,hs,ls,w=1.8):
    t,a,b,H=fkoni(u,R,r,h,w=w)
    cizgi(t,(0,0),(0,-H),CC,2,KES);cizgi(t,(0,0),(a,0),CB,2,KES);cizgi(t,(0,-H),(b,-H),CB,2);t.nk((0,0)).nk((0,-H))
    if ls:cizgi(t,(a,0),(b,-H),CA,2.8);M=ara((a,0),(b,-H),.5);yazi(t,M,ls,9+len(ls)*4,0,CA,13)
    if hs:bos_yaz(t,(0,-H*.55),hs,CC)
    if Rs:
        y=a*K+10;t.ek(dim((0,y),(a,y),'',0),(0,y-4),(a,y+4));yazi(t,(a/2,y),Rs,0,12,CB,13)
    if rs:
        y=-H-b*K-10;t.ek(dim((0,y),(b,y),'',0),(0,y-4),(b,y+4));yazi(t,(b/2,y),rs,0,-12,CB,13)
    return t
t,V,P,G=kpir(17.5,4.4,2.4,3,hs='h');q=ara(pr((0,0,0),30),pr((0,3,0),30),.5);bos_yaz(t,q,'h',CC)
eq(4.4*4.4,19.36)
yazi(t,orta(P[4:]),'',0,0)
top_=orta(P[4:]);yazi(t,(top_[0],min(p[1] for p in P[4:])),'A₂',0,-12,KOY,13);bot=orta(P[:4]);yazi(t,(bot[0],max(p[1] for p in P[:4])),'A₁',0,13,KOY,13);f41=t.svg()
f42=fkoni_olcu(18.5,2.4,1.3,3,'R','r','h','l').svg()
g4=[pan(f41,'Kesik piramit','V = h(A₁ + A₂ + √(A₁·A₂)) / 3'),pan(f42,'Kesik koni','V = πh(R² + Rr + r²) / 3<br>Yanal = π(R + r)l')]
t=fkoni_olcu(5,7,2,12,'7','2','12','x');o41=t.svg();eq(S(12**2+5**2),13);eq((7+2)*13,117)
t,V,P,G=kpir(11,6,3,4,hs='4');q=ara(pr((0,0,0),19),pr((0,4,0),19),.5);bos_yaz(t,q,'4',CC)
kdis(t,P,3,2,'6',G,d=12);t4=orta(P[4:]);yazi(t,(t4[0],min(p[1] for p in P[4:])),'üst ayrıt 3',0,-11,KOY,12);o42=t.svg();eq(4*(36+9+S(36*9))/3,84)
def h4(ok_):
    t,V,P,G=kpir(9,3.6,1.8,2.6,w=1.3)
    if ok_:
        for i in range(4):cizgi(t,P[i],P[i+4],CB,2)
    else:
        for i in range(4):cizgi(t,P[i],P[i+4],KIR,2)
    return t.svg()
B4=kutu(4,'Kesik Cisimler',ust(g4,'l² = h² + (R − r)²','Büyük cisimden küçük cisim kesilip atılır.'),
 hu('Örnek 1: Yanal alan kaç?',o41,'x² = 12² + 5² → x = 13<br>π · (7 + 2) · 13 = 117π')+hu('Örnek 2: Kare kesik piramit, V = ?',o42,'4 · (36 + 9 + 18) / 3<br>= 84')
 +ht((h4(0),h4(1)),'V = h(A₁ + A₂)<br>/ 2','Kökü ekle,<br><b>3’e böl</b>'))

# ---------- 5. Donel cisimler (ekran koordinati) ----------
def eksen(t,x,y0,y1):
    t.ln((x,y0),(x,y1),CA,1.4,'8 3 2 3')
    cx,cy=x,y0+9;t.yol(f'M{cx-9:.1f} {cy-3:.1f} A10 4.5 0 1 0 {cx+9:.1f} {cy-3:.1f}','none',CC,1.6,'',1,(cx-11,cy-7),(cx+11,cy+3))
    t.cok([(cx+9,cy-8),(cx+13,cy-1),(cx+5,cy-1.5)],CC,'none',0)
def ok_(t,x,y):t.ln((x,y),(x+16,y),'#b85a1c',2.4).cok([(x+23,y),(x+14,y-5),(x+14,y+5)],'#b85a1c','none',0)
def yatayE(t,y,a,x=0):
    yarim(t,(x,y),a,a*K,False,GZ,1.2,KES);yarim(t,(x,y),a,a*K,True,Y,1.8)
def cift(sekil_,cisim):return f'<div style="display:flex;align-items:center;gap:6px">{sekil_}<b class="okc">→</b>{cisim}</div>'
def duz(ps,x0,x1,y0,y1,et=()):
    t=T();t.cok(ps,DOLU,CC,2);eksen(t,0,y0,y1)
    for p,m in et:yazi(t,p,m)
    return t.svg()
# dik kenar -> koni
def d_koni():
    a=duz([(0,0),(34,0),(0,-64)],0,0,-90,10)
    t=T();koni(t,34/20,64/20/CF,20,dol=False);return cift(a,t.svg())
# hipotenus -> cift koni
def d_cift():
    k=3.7;top,foot,bot=(0,-25*k),(0,-9*k),(0,0);P_=(12*k,-9*k);eq(dist(P_,top),20*k);eq(dist(P_,bot),15*k)
    a=duz([bot,P_,top],0,0,-25*k-26,8)
    t=T();r=12*k;y=-9*k;t.ln((-r,y),top).ln((r,y),top).ln((-r,y),bot).ln((r,y),bot);yatayE(t,y,r);return cift(a,t.svg())
# yarim daire -> kure
def d_kure():
    t=T();R=34;t.yol(f'M0 {-R} A{R} {R} 0 0 1 0 {R}Z',DOLU,CC,2,'',1,(0,-R),(R,0),(0,R));eksen(t,0,-R-26,R+8)
    t2=T();kure(t2,R/20,20,f='none');return cift(t.svg(),t2.svg())
# dik yamuk -> kesik koni
def d_yamuk():
    a=duz([(0,0),(36,0),(18,-56),(0,-56)],0,0,-82,10)
    t,_,_,_=fkoni(18,2,1,56/18/CF);return cift(a,t.svg())
g5=[pan(d_koni(),'Dik kenar → koni'),pan(d_kure(),'Yarım daire → küre'),pan(d_cift(),'Hipotenüs → çift koni'),pan(d_yamuk(),'Dik yamuk → kesik koni')]
def ust5():
    return (f'<div class="ustk"><div style="display:grid;grid-template-columns:repeat(4,auto);justify-content:space-around;gap:6px;align-items:end;width:100%">{"".join(g5)}</div>'
      '<div class="alt2"><span class="fm">r = eksene dik uzaklık</span><span class="cm">Şeklin en uzak noktası en geniş daireyi çizer.</span></div></div>')
# ornek 1: 15-20-25 hipotenus etrafinda
def uc1520(k,et=True,yuk=None):
    t=T();top,bot,foot,P_=(0,-25*k),(0,0),(0,-9*k),(12*k,-9*k)
    t.cok([bot,P_,top],DOLU,CC,2);eksen(t,0,-25*k-24,8)
    if et:
        dis(t,top,P_,'20',G=(3*k,-12*k));dis(t,P_,bot,'15',G=(3*k,-12*k));yazi(t,(0,-12.5*k),'25',-13,0)
    return t,top,bot,foot,P_
t,*_=uc1520(3.8);o51=t.svg();eq(15*20/25,12);eq(12**2*25/3,1200)
t=T();t.cok([(0,0),(5*12,0),(2*12,-6*12),(0,-6*12)],DOLU,CC,2);eksen(t,0,-6*12-38,9)
yazi(t,(30,0),'5',0,13);yazi(t,(12,-72),'2',0,-11);yazi(t,(0,-36),'6',-10,0);o52=t.svg();eq(6*(25+4+10)/3,78)
def h5(ok2):
    k=2.2;t,top,bot,foot,P_=uc1520(k,False)
    if ok2:t.ln(foot,P_,CB,2.6).ek(da(foot,P_,top,6))
    else:t.ln(bot,P_,KIR,3)
    return t.svg()
B5=kutu(5,'Dönel Cisimler',ust5(),
 hu('Örnek 1: Hipotenüs çevresinde V?',o51,'r = 15 · 20 / 25 = 12<br>V = π · 12² · 25 / 3 = 1200π')+hu('Örnek 2: Yamuk dönerse V = ?',o52,'π · 6 · (25 + 10 + 4) / 3<br>= 78π')
 +ht((h5(0),h5(1)),'r = dik kenar','r = eksene<br><b>dik</b> uzaklık'))

# ---------- 6. Kure ve cokyuzluler ----------
def cember(t,c_,r,k=CA,w=2.2,d=''):
    return t.yol(f'M{c_[0]-r:.1f} {c_[1]:.1f} A{r:.1f} {r:.1f} 0 1 0 {c_[0]+r:.1f} {c_[1]:.1f} A{r:.1f} {r:.1f} 0 1 0 {c_[0]-r:.1f} {c_[1]:.1f}Z','none',k,w,d,1,(c_[0]-r,c_[1]-r),(c_[0]+r,c_[1]+r))
def yaricap(t,c_,p,m,dx,dy,k=CA):
    cizgi(t,c_,p,k,2.2);t.nk(c_);yazi(t,p,m,dx,dy,k,13)
def ic_kup(u,a):
    t=T();V,F=kup(a);cokyuz(t,V,F,u,dol=False,w=1.6);r=a/2*u;cember(t,(0,0),r,CC,2.2)
    yarim(t,(0,0),r,r*K,False,CC,1,KES);yarim(t,(0,0),r,r*K,True,CC,1.4)
    M=pr((a/2,0,0),u);cizgi(t,(0,0),M,CB,2.4);t.nk((0,0)).nk(M);return t,V,M
def dik_bakis(v):
    "v=(x,y,-z) cisim kosegenine dik bakan TH (FI sabit): bu kosegenin uclari dis kure cemberine deger"
    x,y,z=v;return math.acos(y*math.tan(FI)/math.hypot(x,z))-math.atan2(x,z)
def dis_kup(u,a,b=None,c_=None,uc_=5):
    global TH
    t=T();V,F=kup(a,b,c_);R=dist(V[uc_],(0,0,0));eski=TH;TH=dik_bakis((a,b or a,c_ or a))
    P=cokyuz(t,V,F,u,dol=False,w=1.6);TH=eski;cember(t,(0,0),R*u,CA,2)
    # uc_ ve karsisi (3) cemberin ustunde, hicbir kose disinda degil
    eq(math.hypot(*P[uc_]),R*u);eq(math.hypot(*P[3]),R*u);assert all(math.hypot(*p)<=R*u+1e-9 for p in P)
    return t,V,P,R
def dis_kup_R(u,a):
    "R cizgisi merkezden cembere degen koseye"
    t,V,P,R=dis_kup(u,a);cizgi(t,(0,0),P[5],CB,2.4);t.nk((0,0)).nk(P[5]);return t,V,P,R
t,V,M=ic_kup(31,3);f61=t.svg();eq(dist(M,M),0)
t,V,P,R=dis_kup_R(25,3);eq(R,3*S(3)/2);f62=t.svg()
def dort_kure(u,a):
    t,V,P,O=dortyuz(u,a,w=1.6);Vv,F,H=dortyuz_v(a);G3=(0,H/4,0)
    Rr=dist(Vv[3],G3);r=H/4;eq(Rr,a*S(6)/4);eq(r,a*S(6)/12)
    for v in Vv:eq(dist(v,G3),Rr)
    g=pr(G3,u);cizgi(t,P[3],g,CA,2.6);cizgi(t,g,O,CC,2.6);t.nk(g).nk(O).nk(P[3])
    bos_yaz(t,ara(P[3],g,.55),'R',CA);bos_yaz(t,ara(g,O,.5),'r',CC);return t
f63=dort_kure(46,3).svg()
g6=[pan(f61,'Küpte iç küre','r = a / 2'),pan(f62,'Küpte dış küre','R = a√3 / 2'),pan(f63,'Dörtyüzlüde','r = a√6 / 12<br>R = a√6 / 4')]
t,V,P,Rp=dis_kup(11,2,9,6);eq(Rp,11/2);G=orta(P)
cizgi(t,P[3],P[5],CB,2,KES);t.nk(P[3]).nk(P[5])
o61=sira(t.svg(),'<div class="olc">Ayrıtlar<br><b>2, 6, 9</b></div>',al='center');eq(4*PI*Rp**2,121*PI)
a=4*S(3);t,V,P,R=dis_kup_R(9.6,a);eq(R,6);yazi(t,(0,-R*9.6),'R = 6',0,-11,CA,13);o62=t.svg();eq(a/2,2*S(3))
def h6(ok2):
    t,V,P,O=dortyuz(22,3,w=1.2);Vv,F,H=dortyuz_v(3);g=pr((0,H/4 if ok2 else H/2,0),22)
    cizgi(t,P[3],O,GZ,1.2,KES);cizgi(t,g,O,CB if ok2 else KIR,3);t.nk(g).nk(O);return t.svg()
B6=kutu(6,'Küre ve Çokyüzlüler',ust(g6,'Prizmada: R = cisim köşegeni / 2','İç küre yüzlere, dış küre köşelere değer.'),
 hu('Örnek 1: Prizmanın dış küre alanı?',o61,'√(2² + 6² + 9²) = 11<br>4π · (11 / 2)² = 121π')+hu('Örnek 2: Küpte iç küre yarıçapı?',o62,'a√3 / 2 = 6 → a = 4√3<br>r = a / 2 = 2√3')
 +ht((h6(0),h6(1)),'Dörtyüzlüde<br>r = h / 2','Merkez h’yi 1’e 3<br>böler: <b>r = h / 4</b>'))

# ---------- 7. Kure, koni, silindir (eksen kesiti) ----------
def koni_kure(u,R,h,et,rs='r',w=2):
    t=T();l=math.hypot(R,h);r=R*h/(R+l);A,B,C=(0,-h*u),(-R*u,0),(R*u,0)
    t.cok([A,B,C],'none',Y,w);cember(t,(0,-r*u),r*u,CC,2.2)
    eq(abs(h*0+R*r-R*h)/l,r)   # merkezden (R,0)-(0,h) dogrusuna uzaklik
    cizgi(t,A,(0,0),GZ,1.2,KES)
    if rs:cizgi(t,(0,-r*u),(r*u,-r*u),CB,2.2);t.nk((0,-r*u));yazi(t,(r*u/2,-r*u),rs,0,-10,CB,13)
    if et:
        hs,Rs,ls=et
        if Rs:
            t.ek(dim((0,11),(R*u,11),'',0),(0,15));yazi(t,(R*u/2,11),Rs,0,12)
        if hs:t.ek(dim((-R*u-10,0),(-R*u-10,-h*u),'',0),(-R*u-14,0));yazi(t,(-R*u-10,-h*u/2),hs,-11,0)
        if ls:dis(t,A,C,ls,G=(0,-h*u/3))
    return t,r
def koni_sil(u,R,H,y,xs,Hs,ys,Rs,w=2,dogru=True):
    t=T();x=R*(H-y)/H;A,B,C=(0,-H*u),(-R*u,0),(R*u,0)
    t.cok([A,B,C],'none',Y,w);t.cok([(-x*u,0),(x*u,0),(x*u,-y*u),(-x*u,-y*u)],DOLU,CC,2)
    cizgi(t,A,(0,-y*u),GZ,1.2,KES);eq((R-x)/y,R/H)
    if xs:cizgi(t,(0,-y*u),(x*u,-y*u),CB,2.6);yazi(t,(x*u/2,-y*u),xs,0,-10,CB,13)
    if ys:
        X=R*u+11;t.ek(dim((X,0),(X,-y*u),'',0),(X+4,0));t.ln((x*u+3,-y*u),(X-6,-y*u),GZ,.8,'2 3');yazi(t,(X,-y*u/2),ys,11,0)
    if Rs:
        t.ek(dim((0,11),(R*u,11),'',0),(0,15));yazi(t,(R*u/2,11),Rs,0,12)
    if Hs:t.ek(dim((-R*u-10,0),(-R*u-10,-H*u),'',0),(-R*u-14,0));yazi(t,(-R*u-10,-H*u/2),Hs,-11,0)
    return t,x
def sil_kure(u,r):
    t=T();a=r*u;t.cok([(-a,-a),(a,-a),(a,a),(-a,a)],'none',Y,2);cember(t,(0,0),a,CC,2.2)
    cizgi(t,(0,0),(a,0),CB,2.2);t.nk((0,0));yazi(t,(a/2,0),'r',0,-10,CB,13);yazi(t,(0,a),'2r',0,13)
    t.ek(dim((a+10,a),(a+10,-a),'',0),(a+14,0));yazi(t,(a+10,0),'2r',14,0);return t
eq((4*PI/3)/(PI*1*2),2/3)
t,_=koni_kure(20,3,4.6,('h','R','l'));f71=t.svg()
t,_=koni_sil(20,3,4.6,1.9,'x','H','y','R');f72=t.svg()
f73=sil_kure(42,1).svg()
g7=[pan(f71,'Koninin iç küresi','r = R·h / (R + l)'),pan(f72,'Koni içinde silindir','x / R = (H − y) / H'),pan(f73,'Silindir içinde küre','V<sub>küre</sub> / V<sub>sil.</sub> = 2 / 3')]
t,r=koni_kure(12,6,8,('8','6','10'),'x');eq(r,3);o71=t.svg()
t,x=koni_sil(8,6,15,5,'x','15','5','6');eq(x,4);o72=t.svg()
def h7(ok2):
    t,x=koni_sil(10,3.4,6,2,'','','','',1.4)
    A=(0,-6*10)
    if ok2:cizgi(t,A,(0,-20),CB,3)
    else:cizgi(t,(0,-20),(0,0),KIR,3)
    return t.svg()
B7=kutu(7,'Küre, Koni, Silindir',ust(g7,'l² = R² + h²','Eksen kesitini çiz, soru düzleme iner.'),
 hu('Örnek 1: İç küre yarıçapı x?',o71,'x = 6 · 8 / (6 + 10)<br>= 3')+hu('Örnek 2: Silindirin yarıçapı x?',o72,'x / 6 = (15 − 5) / 15<br>x = 4')
 +ht((h7(0),h7(1)),'x / R = y / H','Tepeden ölç:<br><b>(H − y) / H</b>'))

# ---------- yeni duzen: kural, neden, sen dene, sik hata ----------
# cevap denetimi
eq(2*2*S(2),4*S(2));eq((6*S(2))**2*S(3)/4,18*S(3));eq(3*S(3)*16/4,12*S(3))
eq(S(3*16),4*S(3));eq(S(9+16+144),13);eq(6*S(3)/3,2*S(3))
eq(6*S(6)/3,2*S(6));eq(4*4*S(3)/4,4*S(3));eq(216*S(2)/3,72*S(2))
eq(S(16+9),5);eq(3*(9+3+1)/3,13);eq(4*(8+2)/2*S(16+9),100)
eq(9*5,45);eq(9*4/3,12);eq((12/5)**2*5/3,48/5)
eq(S(4+9+36)/2,7/2);eq(4*S(6)*S(6)/12,2)
eq(9*6,54);eq(5*12/(5+13),10/3);eq(4*(12-3)/12,3)

E=[
('Cismi düzlemle kesince oluşan şekil <b>kesittir</b>.',
 'Kesitin her kenarı bir yüzün üzerindedir; o yüzde dik üçgen kurup Pisagor uygularsın.',
 [('Ayrıtı 2 olan küpün köşegen düzlemiyle kesitinin alanı kaçtır?','4√2'),('Ayrıtı 6 olan küpte bir köşenin üç komşusundan geçen kesitin alanı kaçtır?','18√3'),
  ('Ayrıtı 4 olan küpte altı ayrıtın orta noktasından geçen altıgenin alanı kaçtır?','12√3')],
 [('Küpün köşegen düzlemi kesitinin alanı?','Kesit kare değildir; bir kenarı yüz köşegenidir.','a²','a²√2'),
  ('Ayrıtı 8 olan küpte altıgen kesitin kenarı?','Ardışık iki orta nokta bir yüzde dik üçgen oluşturur.','4','4√2')]),
('Uzayda <b>uzaklık ve açıyı</b>, ilgili noktalardan geçen bir dik üçgende hesaplarsın.',
 'Cisim köşegeni, taban köşegeni ve yükseklik dik üçgen oluşturur: köşegen² = a² + b² + c².',
 [('Ayrıtı 4 olan küpün cisim köşegeni kaç birimdir?','4√3'),('Ayrıtları 3, 4, 12 olan dikdörtgenler prizmasının cisim köşegeni kaçtır?','13'),
  ('Ayrıtı 6 olan küpte bir köşenin, üç komşu köşesinden geçen düzleme uzaklığı kaçtır?','2√3')],
 [('Cisim köşegeninin tabanla açısı hangi doğruyla ölçülür?','Açı, doğru ile taban üzerindeki izdüşümü arasındadır.','taban ayrıtı','taban köşegeni')]),
('<b>Düzgün dörtyüzlü</b> dört, <b>düzgün sekizyüzlü</b> sekiz eşkenar üçgenden oluşur.',
 'Dörtyüzlüde tabanın ağırlık merkezi köşelere a√3 / 3 uzaktır; Pisagor’dan h² = a² − a² / 3 çıkar.',
 [('Ayrıtı 6 olan düzgün dörtyüzlünün yüksekliği kaçtır?','2√6'),('Ayrıtı 2 olan düzgün dörtyüzlünün yüzey alanı kaçtır?','4√3'),
  ('Ayrıtı 6 olan düzgün sekizyüzlünün hacmi kaçtır?','72√2')],
 [('Düzgün dörtyüzlünün yüksekliği hangisidir?','a√3 / 2 yalnız bir yüzün yüksekliğidir.','a√3 / 2','a√6 / 3')]),
('Piramit ya da koniyi tabana paralel kesip küçük parçayı atınca <b>kesik cisim</b> kalır.',
 'Küçük cisim büyüğüne benzerdir; hacim, büyük hacimden küçüğünü çıkarınca bulunur ve üç terimli formül buradan gelir.',
 [('Yarıçapları 5 ve 2, yüksekliği 4 olan kesik koninin ana doğrusu kaçtır?','5'),('Yarıçapları 3 ve 1, yüksekliği 3 olan kesik koninin hacmi kaçtır?','13π'),
  ('Taban ayrıtları 8 ve 2, yüksekliği 4 olan kare kesik piramidin yanal alanı kaçtır?','100')],
 [('Kesik piramidin hacmi nasıl bulunur?','Ortalama alan yetmez.','h(A₁+A₂)/2','kök terimi, ÷3'),
  ('R = 10, r = 4, ana doğru 10 ise kesik koninin yüksekliği?','Dik üçgenin tabanı R − r = 6’dır.','10','8')]),
('Düzlemsel bir şekil bir eksen etrafında dönünce <b>dönel cisim</b> oluşur.',
 'Her nokta eksene dik düzlemde bir çember çizer; çemberin yarıçapı noktanın eksene dik uzaklığıdır.',
 [('3 × 5 boyutlu dikdörtgen 5’lik kenarı etrafında dönerse hacim kaçtır?','45π'),('Dik kenarları 3 ve 4 olan üçgen 4’lük kenarı etrafında dönerse hacim kaçtır?','12π'),
  ('3-4-5 üçgeni hipotenüsü etrafında döndürülürse hacim kaçtır?','48π/5')],
 [('Hipotenüs etrafında dönmede r nedir?','Yarıçap eksene dik uzaklıktır: hipotenüse inen yükseklik.','dik kenar','yükseklik'),
  ('5-12-13 üçgeni hipotenüs etrafında dönerse r?','r = 5 · 12 / 13 olur.','5','60/13')]),
('<b>İç küre</b> yüzlere, <b>dış küre</b> köşelere değer; merkez bunlara eşit uzaklıktadır.',
 'Prizmada merkez cisim köşegenlerinin ortasıdır. Dörtyüzlü, merkezden dört eş piramide ayrılır; bu yüzden r = h / 4’tür.',
 [('Ayrıtı 4 olan küpün iç küresinin yarıçapı kaçtır?','2'),('Ayrıtları 2, 3, 6 olan prizmanın dış küresinin yarıçapı kaçtır?','7/2'),
  ('Ayrıtı 4√6 olan düzgün dörtyüzlünün iç küre yarıçapı kaçtır?','2')],
 [('Düzgün dörtyüzlüde iç küre yarıçapı?','Merkez yüksekliği 3’e 1 böler.','h / 2','h / 4'),
  ('Ayrıtı 10 olan küpün dış küre yarıçapı?','Dış küre köşelerden geçer; cisim köşegeninin yarısı alınır.','5','5√3')]),
('Küre, koni ve silindir iç içeyse soruyu <b>eksen kesitinde</b> çöz.',
 'Eksenden geçen düzlem, cisimleri üçgen, dikdörtgen ve çembere indirir; benzerlik kurman yeter.',
 [('Yarıçapı 3 olan küreyi saran silindirin hacmi kaçtır?','54π'),('Taban yarıçapı 5, yüksekliği 12 olan koninin iç küresinin yarıçapı kaçtır?','10/3'),
  ('R = 4, H = 12 olan konide yüksekliği 3 olan iç silindirin hacmi kaçtır?','27π')],
 [('Koni içindeki silindirde hangi oran doğru?','Benzer küçük üçgen silindirin üstündedir; yüksekliği H − y’dir.','x/R = y/H','x/R = (H−y)/H')]),
]
# ---------- sen dene sekilleri ----------
SK={}
t,V,P=kup_kesit(17,4,buyut(alti,4),True);kdis(t,P,3,2,'4',orta(P));SK[1,3]=t.svg()
t=T();V,F=kup(3);P=[pr(v,23) for v in V];K3=V[7];N=[V[4],V[6],V[3]];t.cok([pr(p,23) for p in N],DOLU,CC,2);cokyuz(t,V,F,23,dol=False,w=1.6);t.nk(pr(K3,23));kdis(t,P,3,2,'6',orta(P));yazi(t,pr(K3,23),'K',-10,-3);SK[2,3]=t.svg()
t,V,P,O=dortyuz(27,3,hs='?',as_='6');bos_yaz(t,ara(P[3],O,.6),'?',CC);SK[3,1]=t.svg()
t,V,P,G=kpir(10,8,2,4,hs='4');q=ara(pr((0,0,0),10),pr((0,4,0),10),.5);bos_yaz(t,q,'4',CC);kdis(t,P,3,2,'8',G,d=11);kdis(t,P,4,5,'2',G,d=10);SK[4,3]=t.svg()
k=17;top,bot,P_=(0,-5*k),(0,0),(2.4*k,-1.8*k);eq(dist(P_,bot),3*k);eq(dist(P_,top),4*k)
t=T();t.cok([bot,P_,top],DOLU,CC,2);eksen(t,0,-5*k-18,8);Gm=(.8*k,-2.3*k);dis(t,top,P_,'4',G=Gm);dis(t,P_,bot,'3',G=Gm);yazi(t,(0,-2.5*k),'5',-10,0);SK[5,3]=t.svg()
t,V,P,O=dortyuz(29,3,as_='4√6');gm=pr((0,dortyuz_v(3)[2]/4,0),29);cizgi(t,gm,O,CC,2.6);t.nk(gm).nk(O);bos_yaz(t,ara(gm,O,.5),'?',CC);SK[6,3]=t.svg()
t,x=koni_sil(8.5,4,12,3,'','12','3','4');SK[7,3]=t.svg()
bitir(D,'ayt-kati-cisimler-konu-ozeti','Katı Cisimler',
 ['Kesit','Uzaklık ve açı','Dörtyüzlü','Kesik cisim','Dönel cisim','İç ve dış küre'],[B1,B2,B3,B4,B5,B6,B7],E,
 '.ustk{display:flex;flex-direction:column;align-items:center}.pn{display:flex;flex-direction:column;align-items:center;text-align:center}.pn svg{margin:0 auto}'
 '.pa{font-size:12px;color:var(--lacivert);font-weight:700;margin-top:5px}.pf{font-size:13.5px;font-weight:700;line-height:18px;margin-top:2px}'
 '.alt2{display:flex;gap:18px;align-items:baseline;justify-content:center;margin-top:7px}.fm{font-size:13px;font-weight:700;color:var(--lacivert)}.cm{font-size:12px}'
 '.sayfa:first-child .pn svg{max-height:66px;width:auto;height:auto}.sayfa:first-child .ds svg{max-height:66px}.okc{color:#b85a1c;font-size:19px}.olc{font-size:12px;line-height:17px;text-align:center}.h .sk>div{justify-content:center}',sekiller=SK)
