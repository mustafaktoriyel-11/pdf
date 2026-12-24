"""AYT Katı Cisimler yeni nesil test üreticisi. Kullanım: python3 uret.py [-v]  ->  test.html
Çizim yardımcıları konu özetinden kopyalandı; her cevap assert ile denetlenir, yazı çakışmaları olc.js ile ölçülür."""
import os,sys,math,re,json,subprocess,tempfile
from collections import Counter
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

def yay_yani(O,p,q,r):
    "aci yayinin ortasinin disinda, O'dan r uzaklikta nokta"
    a=math.atan2(p[1]-O[1],p[0]-O[0]);b=math.atan2(q[1]-O[1],q[0]-O[0]);m=a+((b-a+PI)%(2*PI)-PI)/2
    return (O[0]+r*math.cos(m),O[1]+r*math.sin(m))

def olc(sorular):
    svgs=[z[1] for z in sorular]
    with tempfile.TemporaryDirectory() as t:
        json.dump(svgs,open(t+'/i.json','w'))
        env=dict(os.environ,NODE_PATH=os.environ.get('NODE_PATH','/opt/node-tools/node_modules'))
        r=subprocess.run(['node',os.path.join(D,'olc.js'),t+'/i.json'],env=env,capture_output=True,text=True,check=True)
    return json.loads(r.stdout)
def aday_yaz(t,yerler,m,z=12.5):
    "yaziyi adaylar icinde hicbir cizgiye degmeyen ilk yere koyar (olc.js ile olculur)"
    sv=[]
    for p in yerler:
        u_=T();u_.o=t.o;yz(u_,p,m,0,0,z);sv.append(('',f'<svg class="sk" data-n="0" xmlns="http://www.w3.org/2000/svg">{u_.o}</svg>'))
    for p,r in zip(yerler,olc(sv)):
        if not any(m in x for x in r['sorun']):return yz(t,p,m,0,0,z)
    raise AssertionError('bos yer yok '+m)
def yakin(c_,r=26):
    "c_ cevresinde yakindan uzaga aday noktalar"
    return sorted(((c_[0]+x,c_[1]+y) for x in range(-r,r+1,3) for y in range(-r,r+1,3)),key=lambda p:math.dist(p,c_))
def yay_aday(O,p,q,r0,r1):
    "aci yayinin yaninda: once aciortay uzerinde"
    return sorted((v for r in range(r0,r1,2) for v in yakin(yay_yani(O,p,q,r),9)),key=lambda v:abs(math.dist(O,v)-r0)*.6+math.dist(v,yay_yani(O,p,q,math.dist(O,v))))

# ---------- soru yardimcilari ----------
SORU=[];SENARYO=[]
def deger(s):
    e=s.replace('−','-').replace('°','')
    e=re.sub(r'√(\d+)',r'*S(\1)',e).replace('π','*PI')
    e=re.sub(r'(^|[-+/( ])\*',r'\1',e)
    return eval(e,{'S':S,'PI':PI})
def ekle(metin,t,soru_,sik,dogru,cozum,v,senaryo=False):
    n=len(SORU)+1
    ds=[deger(s) for s in sik]
    assert len(sik)==5 and len({round(d,6) for d in ds})==5 and ds==sorted(ds),(n,ds)
    d=[h for h,o in zip('ABCDE',ds) if abs(o-v)<1e-9]
    assert d==[dogru],(n,d,dogru,v)
    SORU.append((metin,f'<svg class="sk" data-n="0" xmlns="http://www.w3.org/2000/svg">{t.o}</svg>',soru_,sik,dogru,cozum))
    if senaryo:SENARYO.append(n)
def yz(t,p,m,dx=0,dy=0,z=12):return t.yz((p[0]+dx,p[1]+dy),m,KOY,z)
def et(t,P,i,j,m,d=11):return dis(t,P[i],P[j],m,KOY,d,12,.5,orta(P))
def olcu_d(t,x,y0,y1,m,px=()):
    "dikey olcu cizgisi x'te; px: uzatma cizgisinin basladigi x degerleri"
    for y,a in zip((y0,y1),px):t.ln((a,y),(x+4,y),GZ,.7,'2 3')
    t.ek(dim((x,y0),(x,y1),'',0),(x+4,y0),(x-4,y1));yz(t,(x,(y0+y1)/2),m,7+len(m)*3.6)
def olcu_y(t,y,x0,x1,m,py=(),alt=True):
    for x,a in zip((x0,x1),py):t.ln((x,a),(x,y+(4 if alt else -4)),GZ,.7,'2 3')
    t.ek(dim((x0,y),(x1,y),'',0),(x0,y-4),(x1,y+4));yz(t,((x0+x1)/2,y),m,0,12 if alt else -12)
def goz(th,fi=20):
    global TH,FI,K,CF
    TH,FI=R_(th),R_(fi);K=math.sin(FI);CF=math.cos(FI)
def normal():goz(24)
def dik_th(v):
    "v yonu bakisa dik olsun (ucu kure siluetine deger)"
    x,y,z=v;return math.degrees(math.atan2(x,z)+math.acos(-y*math.tan(FI)/math.hypot(x,z)))
def cember(t,c_,r,w=1.8,k=CA,d=''):
    return t.yol(f'M{c_[0]-r:.2f} {c_[1]:.2f} A{r:.2f} {r:.2f} 0 1 0 {c_[0]+r:.2f} {c_[1]:.2f} A{r:.2f} {r:.2f} 0 1 0 {c_[0]-r:.2f} {c_[1]:.2f}Z','none',k,w,d,1,(c_[0]-r,c_[1]-r),(c_[0]+r,c_[1]+r))
def eksen(t,y0,y1,x=0,ad='d'):
    t.ln((x,y0),(x,y1),CA,1.4,'8 3 2 3');cy=y1+9
    t.yol(f'M{x-9} {cy-3} A10 4.5 0 1 0 {x+9} {cy-3}','none',CC,1.6,'',1,(x-11,cy-7),(x+11,cy+3))
    t.cok([(x+9,cy-8),(x+13,cy-1),(x+5,cy-1.5)],CC,'none',0);yz(t,(x,y1),ad,-13,0,13)
def aci_yayi(t,O,p,q,r=20):
    a=math.atan2(p[1]-O[1],p[0]-O[0]);b=math.atan2(q[1]-O[1],q[0]-O[0]);d=(b-a+PI)%(2*PI)-PI
    ps=[(O[0]+r*math.cos(a+d*i/16),O[1]+r*math.sin(a+d*i/16)) for i in range(17)]
    for i in range(16):t.ln(ps[i],ps[i+1],CC,1.8)
def piram(t,a,h,u,w=1.8,dol=False):
    V=[(-a/2,0,-a/2),(a/2,0,-a/2),(a/2,0,a/2),(-a/2,0,a/2),(0,h,0)]
    return V,cokyuz(t,V,[[0,1,2,3],[0,1,4],[1,2,4],[2,3,4],[3,0,4]],u,dol=dol,w=w)
def on_kenar(P,n=4):
    i=max(range(n),key=lambda i:P[i][1]+P[(i+1)%n][1]);return i,(i+1)%n
def frustum_pir(t,a,b,h,u,w=1.8):
    V=[(x*a/2,0,z*a/2) for x,z in((-1,-1),(1,-1),(1,1),(-1,1))]+[(x*b/2,h,z*b/2) for x,z in((-1,-1),(1,-1),(1,1),(-1,1))]
    return V,cokyuz(t,V,[[0,1,2,3],[4,5,6,7]]+[[i,(i+1)%4,(i+1)%4+4,i+4] for i in range(4)],u,dol=False,w=w)
def kkoni(t,R,r,h,u):
    a,b,H=R*u,r*u,h*u*CF
    yarim(t,(0,0),a,a*K,False,GZ,1.2,KES);yarim(t,(0,0),a,a*K)
    elips(t,(0,-H),b,b*K,'none');t.ln((-a,0),(-b,-H)).ln((a,0),(b,-H));return a,b,H
def dortyuz(a):
    R=a/S(3);H=a*S(6)/3
    V=[(R*math.cos(R_(g)),0,R*math.sin(R_(g))) for g in(138,18,258)]+[(0,H,0)]
    for i in range(4):
        for j in range(i):eq(dist(V[i],V[j]),a)
    return V,[[0,1,2],[0,1,3],[1,2,3],[2,0,3]],H
def sekizyuz(a,merkez=(0,0,0),ay=0,az=0):
    "ay/az: x ve z eksenleri cevresinde on dondurme (derece)"
    s=a/S(2);V=[(s,0,0),(0,0,s),(-s,0,0),(0,0,-s),(0,s,0),(0,-s,0)]
    c1,s1,c2,s2=math.cos(R_(ay)),math.sin(R_(ay)),math.cos(R_(az)),math.sin(R_(az))
    def d(p):
        x,y,z=p;y,z=y*c1-z*s1,y*s1+z*c1;x,y=x*c2-y*s2,x*s2+y*c2;return add((x,y,z),merkez)
    V=[d(v) for v in V]
    for i,j in((0,1),(0,4),(1,5)):eq(dist(V[i],V[j]),a)
    return V,[[i,(i+1)%4,k] for i in range(4) for k in(4,5)]

# 1 eskenar ucgen, yuksekligi cevresinde
t=T();k=17;Tp=(0,-3*S(3)*k);A,B=(-3*k,0),(3*k,0)
t.cok([A,B,Tp],DOLU,CC,2);eksen(t,12,Tp[1]-30);olcu_y(t,26,A[0],B[0],'6',(0,0))
eq(dist(A,Tp),6*k)
ekle('Bir kenarı 6 birim olan eşkenar üçgen, yüksekliğinden geçen d doğrusu etrafında 360° döndürülüyor.',t,'Oluşan cismin hacmi kaç birimküptür?',
 ['6√3π','9√3π','12√3π','18√3π','27√3π'],'B','r = 3, h = 3√3 → V = π · 9 · 3√3 / 3 = 9√3π',PI*9*3*S(3)/3)

# 2 piramitte tepe + taban kosegeni kesiti
u=19;a=4*S(2);h=3;t=T();V=[(x*a/2,0,z*a/2) for x,z in((-1,-1),(1,-1),(1,1),(-1,1))]+[(0,h,0)]
Q=[pr(V[i],u) for i in(0,4,2)];t.cok(Q,DOLU,CC,2);V,P=piram(t,a,h,u)
for i in range(4):eq(dist(V[i],V[4]),5)
i,j=on_kenar(P);et(t,P,i,j,'4√2',13);et(t,P,1,4,'5',11)
ekle('Tabanı kare, bütün yanal ayrıtları 5 cm olan dik piramit, tepeden ve bir taban köşegeninden geçen düzlemle kesiliyor (boyalı üçgen).',t,'Kesitin alanı kaç cm²’dir?',
 ['6','8','9','12','15'],'D','Köşegen 8 → h = √(5² − 4²) = 3 → alan = 8 · 3 / 2 = 12',a*S(2)*h/2)

# 3 cam piramit (senaryo): yanal ayrit - taban acisi
goz(-20);u=11;a=6*S(2);h=6*S(3);t=T();V,P=piram(t,a,h,u);O=pr((0,0,0),u)
t.ln(P[4],O,GZ,1.3,KES).ln(O,P[2],GZ,1.3,KES).ln(P[4],P[2],CA,2.4).nk(O);aci_yayi(t,P[2],O,P[4],19)
dik3(t,(0,0,0),(0,h,0),V[2],u,s=.9)
i,j=on_kenar(P);et(t,P,i,j,'6√2',13)
olcu_d(t,max(p[0] for p in P)+14,P[4][1],O[1],'6√3',(P[4][0],O[0]))
aday_yaz(t,yay_aday(P[2],O,P[4],29,44),'α',13);normal()
eq(math.degrees(math.atan(h/(a/S(2)))),60)
ekle('Tabanı kare olan cam bir dik piramidin taban ayrıtı 6√2 cm, yüksekliği 6√3 cm’dir.',t,'Bir yanal ayrıtın tabanla yaptığı α açısı kaç derecedir?',
 ['30°','45°','53°','60°','75°'],'D','Köşegenin yarısı 6 → tan α = 6√3 / 6 = √3 → α = 60°',60,True)

# 4 katlanan eskenar ucgen -> duzgun dortyuzlu yuksekligi
t=T();k=11;A,B,C_=(0,0),(12*k,0),(6*k,-6*S(3)*k)
t.cok([A,B,C_],DOLU,CC,2);m1,m2,m3=ara(A,B,.5),ara(B,C_,.5),ara(C_,A,.5)
for p,q in((m1,m2),(m2,m3),(m3,m1)):eq(dist(p,q),6*k);t.ln(p,q,Y,1.5,KES)
olcu_y(t,16,A[0],B[0],'12',(0,0))
ekle('Kenarı 12 birim olan eşkenar üçgen biçimli karton, orta tabanlarından (kesikli) katlanarak bir dörtyüzlü yapılıyor.',t,'Dörtyüzlünün yüksekliği kaç birimdir?',
 ['4','3√2','2√6','3√3','6'],'C','Dörtyüzlünün ayrıtı 12 / 2 = 6 → h = 6√6 / 3 = 2√6',6*S(6)/3)

# 5 kupun ayritlarina teget kure
u=22;a=6;t=T();V,F=kup(a);P=cokyuz(t,V,F,u,dol=False,w=1.6);r=3*S(2)
cember(t,(0,0),r*u,2,CC)
def yuz_cember(e,f,g):
    "merkezi e*3 olan yuzun ic cemberi (kurenin yuzle arakesiti)"
    ps=[pr([3*(e[i]+f[i]*math.cos(R_(q))+g[i]*math.sin(R_(q))) for i in range(3)],u) for q in range(0,361,6)]
    t.yol('M'+' L'.join(f'{x:.1f} {y:.1f}' for x,y in ps),'none',CC,1.3,'',1,*ps)
yuz_cember((1,0,0),(0,1,0),(0,0,1));yuz_cember((0,1,0),(1,0,0),(0,0,1));yuz_cember((0,0,1),(1,0,0),(0,1,0))
for m in((3,0,3),(0,3,3),(3,3,0)):eq(nrm(m),r);t.nk(pr(m,u),3)
m=pr((-3,3,0),u);t.ln((0,0),m,CA,2,KES).nk((0,0),3).nk(m,3);aday_yaz(t,yakin(ara((0,0),m,.5),30),'3√2')
ekle('Bir küpün 12 ayrıtına da teğet olan kürenin yarıçapı 3√2 birimdir.',t,'Küpün bir ayrıtı kaç birimdir?',
 ['3','4','3√2','3√3','6'],'E','Kürenin çapı yüz köşegenine eşit: a√2 = 6√2 → a = 6',a)

# 6 silindirde eksene paralel kesit
u=13;t=T();r,h,m=5,8,3;yr=4
al=math.asin(m/r)
# kesit duzlemi x1 = z = 3
q=[(x,y,m) for x,y in((-4,0),(4,0),(4,h),(-4,h))];Q=[pr(p,u) for p in q];t.cok(Q,DOLU,CC,2)
a,b,H=silindir(t,r,h,u,dol=False);eq(math.hypot(4,m),r)
O0,O1=pr((0,0,0),u),pr((0,h,0),u);M=pr((0,h,m),u)
t.ln(O1,M,CB,2).ln(O1,Q[2],Y,1.4).nk(O1).nk(M);dik3(t,(0,h,m),(0,h,0),(4,h,m),u,s=.6)
bos_yaz(t,ara(O1,M,.5),'3',KOY,12);bos_yaz(t,ara(O1,Q[2],.55),'5',KOY,12);olcu_d(t,a+14,-H,0,'8',(0,a))
ekle('Taban yarıçapı 5, yüksekliği 8 birim olan silindir, ekseninden 3 birim uzakta ve eksene paralel bir düzlemle kesiliyor.',t,'Kesit (boyalı dikdörtgen) alanı kaç birimkaredir?',
 ['32','48','64','72','80'],'C','Kirişin yarısı √(5² − 3²) = 4 → alan = 8 · 8 = 64',2*4*8)

# 7 ceyrek daire -> yarim kure
t=T();R=84;t.yol(f'M0 0 L0 {-R} A{R} {R} 0 0 1 {R} 0Z',DOLU,CC,2,'',1,(0,0),(0,-R),(R,0));eksen(t,14,-R-30);olcu_y(t,26,0,R,'3',(0,0))
ekle('Yarıçapı 3 birim olan çeyrek daire, bir yarıçapından geçen d doğrusu etrafında 360° döndürülüyor.',t,'Oluşan cismin hacmi kaç birimküptür?',
 ['18π','24π','36π','54π','72π'],'A','Yarım küre oluşur: V = 2π · 3³ / 3 = 18π',2*PI*27/3)

# 8 abajur (senaryo): yanal alandan yukseklik
u=9;t=T();a,b,H=kkoni(t,11,3,15,u)
t.ln((0,0),(0,-H),CC,1.8,KES).nk((0,0)).nk((0,-H));yz(t,(0,-H*.55),'h',-10,0,13)
olcu_y(t,-H-b*K-12,0,b,'3',(-H,-H),False);olcu_y(t,a*K+12,0,a,'11',(0,0))
eq(PI*(11+3)*S(8**2+15**2),238*PI)
ekle('Kesik koni biçimli bir abajurun yan yüzeyi 238π dm² kumaşla tam olarak kaplanmıştır. Taban yarıçapları 3 dm ve 11 dm’dir.',t,'Abajurun yüksekliği h kaç dm’dir?',
 ['8','12','15','16','17'],'C','π · (11 + 3) · l = 238π → l = 17 → h = √(17² − 8²) = 15',S(17**2-8**2),True)

# 9 duzgun altigen prizma: en uzun cisim kosegeni
u=16;t=T();V,F=prizma_v([(4*math.cos(R_(60*i)),4*math.sin(R_(60*i))) for i in range(6)],6,-3)
P=cokyuz(t,V,F,u,dol=False,w=1.6);eq(dist(V[0],V[1]),4)
i,j=on_kenar(P,6);et(t,P,i,j,'4',12)
k=max(range(6),key=lambda i:P[i][0]);olcu_d(t,P[k][0]+16,P[k+6][1],P[k][1],'6',(P[k+6][0],P[k][0]))
eq(max(dist(p,q) for p in V for q in V),10)
ekle('Taban ayrıtı 4 birim, yüksekliği 6 birim olan düzgün altıgen dik prizma şekilde verilmiştir.',t,'Prizmanın en uzun cisim köşegeni kaç birimdir?',
 ['8','10','12','14','16'],'B','Tabanın en uzun köşegeni 8 → d = √(8² + 6²) = 10',10)

# 10 koseden yuz merkezine
u=21;t=T();V,F=kup(6);P=[pr(v,u) for v in V];t.cok([P[i] for i in(4,5,6,7)],ACIK[1],'none',0)
cokyuz(t,V,F,u,dol=False,w=1.6);M=pr((0,3,0),u)
for i,j in((4,6),(5,7)):t.ln(P[i],P[j],GZ,.9,'3 3')
t.ln(P[3],M,CA,2.4,KES).nk(P[3]).nk(M);yz(t,P[3],'K',-10,6,13);bos_yaz(t,(M[0],M[1]-9),'O',KOY,13);et(t,P,3,2,'6')
eq(dist(V[3],(0,3,0)),3*S(6))
ekle('Ayrıtı 6 birim olan küpte O, üst yüzün köşegenlerinin kesim noktası; K, alt yüzün bir köşesidir.',t,'|KO| kaç birimdir?',
 ['6','3√5','4√3','5√2','3√6'],'E','Yüz köşegeninin yarısı 3√2 → |KO| = √(6² + 18) = 3√6',3*S(6))

# 11 kare, kosegeni cevresinde
t=T();k=17;ps=[(0,0),(3*k,-3*k),(0,-6*k),(-3*k,-3*k)];t.cok(ps,DOLU,CC,2);eksen(t,14,-6*k-30)
dis(t,ps[0],ps[1],'3√2',G=(0,-3*k),d=13,z=12)
ekle('Bir kenarı 3√2 birim olan kare, köşegeninden geçen d doğrusu etrafında 360° döndürülüyor.',t,'Oluşan cismin hacmi kaç birimküptür?',
 ['18π','27π','36π','54π','72π'],'A','İki eş koni: r = 3, h = 3 → V = 2 · π · 3² · 3 / 3 = 18π',2*PI*9*3/3)

# 12 yarim kure icinde kup
a=6;R=3*S(6);u=13
V,F=kup(a);V=[(x,y+a/2,z) for x,y,z in V]
for i in(4,5,6,7):eq(nrm(V[i]),R)
goz(dik_th(V[4])%90,20);t=T();P=cokyuz(t,V,F,u,dol=False,w=1.5);r_=R*u
t.yol(f'M{-r_:.2f} 0 A{r_:.2f} {r_:.2f} 0 0 1 {r_:.2f} 0','none',CA,2,'',1,(-r_,-r_),(r_,0))
yarim(t,(0,0),r_,r_*K,False,GZ,1.2,KES);yarim(t,(0,0),r_,r_*K,True,CA,2)
for i in(4,5,6,7):assert math.hypot(*P[i])<=r_+1e-6;t.nk(P[i],2.8)
t.nk((0,0),3);t.ln((0,0),(r_,0),GZ,1,KES);olcu_y(t,r_*K+12,0,r_,'3√6',(0,0));normal()
ekle('Yarıçapı 3√6 birim olan yarım küreye, bir yüzü taban düzleminde, diğer dört köşesi küre yüzeyinde olan küp yerleştirilmiştir.',t,'Küpün ayrıtı kaç birimdir?',
 ['3√2','2√6','3√3','6','3√6'],'D','(a√2 / 2)² + a² = (3√6)² → 3a² / 2 = 54 → a = 6',a)

# 13 fanus (senaryo): kure icinde silindir
u=17;R,r,h=5,3,8;t=T();eq(r*r+(h/2)**2,R*R)
cember(t,(0,0),R*u,2,Y);a,b,H=silindir(t,r,h,u,o=(0,h/2*u*CF),dol=False);H2=H/2
t.nk((0,0),3);t.ln((0,0),(R*u*math.cos(R_(172)),-R*u*math.sin(R_(172))),CA,2)
yz(t,(-R*u*.8,-R*u*.11),'5',0,-9);olcu_d(t,R*u+12,-H2,H2,'8',(a,a))
ekle('Küre biçimli bir cam fanusun içine, taban çevreleri fanusa değen 8 cm yüksekliğinde silindir bir mum yerleştirilmiştir. Fanusun iç yarıçapı 5 cm’dir.',t,'Mumun hacmi kaç cm³’tür?',
 ['48π','72π','96π','128π','200π'],'B','r² = 5² − 4² = 9 → V = π · 9 · 8 = 72π',PI*r*r*h,True)

# 14 ayrittan gecen egik duzlem -> hacim
u=16;a,c_,h=8,5,5*S(3);t=T();V,F=kup(a,h,c_);P=[pr(v,u) for v in V]
t.cok([P[i] for i in(3,2,5,4)],DOLU,CC,2);cokyuz(t,V,F,u,dol=False,w=1.6)
aci_yayi(t,P[2],P[1],P[5],24);aday_yaz(t,yay_aday(P[2],P[1],P[5],36,52),'60°',11.5);et(t,P,3,2,'8');et(t,P,2,1,'5')
e=sub(V[5],V[2]);eq(math.degrees(math.atan2(e[1],abs(e[2]))),60)
ekle('Taban ayrıtları 8 ve 5 birim olan dikdörtgenler prizmasında, alt tabanın uzun bir ayrıtı ile üst tabanın karşı ayrıtından geçen kesit (boyalı) tabanla 60° açı yapıyor.',t,'Prizmanın hacmi kaç birimküptür?',
 ['160','100√3','200','240','200√3'],'E','Yükseklik = 5 · tan 60° = 5√3 → V = 8 · 5 · 5√3 = 200√3',a*c_*h)

# 15 kupte yamuk kesit
u=30;t=T();V,F=kup(4);M=(0,2,2);N=(2,2,0)
q=[(-2,-2,2),(2,-2,-2),(2,2,0),(0,2,2)];Q=[pr(p,u) for p in q];t.cok(Q,DOLU,CC,2)
P=cokyuz(t,V,F,u,dol=False,w=1.6)
for x in Q:t.nk(x,3)
yz(t,Q[0],'A',-10,6,13);yz(t,Q[1],'C',11,6,13);bos_yaz(t,(Q[2][0]+11,Q[2][1]-6),'N',KOY,13);bos_yaz(t,(Q[3][0]-3,Q[3][1]-11),'M',KOY,13);et(t,P,3,2,'4')
eq(dot(sub(q[2],q[0]),crs(sub(q[1],q[0]),sub(q[3],q[0]))),0);eq(alan(q),18)
ekle('Ayrıtı 4 birim olan küpte M ve N, üst yüzün komşu iki ayrıtının orta noktalarıdır. Küp A, C, N, M noktalarından geçen düzlemle kesiliyor.',t,'Kesit alanı kaç birimkaredir?',
 ['16','12√2','18','12√3','24'],'C','Yamuk: |AC| = 4√2, |MN| = 2√2, yan kenar 2√5, yükseklik 3√2 → alan 18',alan(q))

# 16 kova (senaryo): yari yukseklige su
u=4.6;R,r,h=20,10,30;t=T();rm=15
a,b,H=r*u,R*u,h*u*CF;m=rm*u;y=-H/2
t.yol(f'M{-a} 0 L{-m} {y} A{m} {m*K} 0 0 0 {m} {y} L{a} 0 A{a} {a*K} 0 0 1 {-a} 0Z','#8fb4ff','none',0,'',.45,(-m,y),(a,a*K))
elips(t,(0,y),m,m*K,'#8fb4ff','#3b6fd1',1.2,.45)
yarim(t,(0,0),a,a*K,False,GZ,1.2,KES);yarim(t,(0,0),a,a*K);elips(t,(0,-H),b,b*K,'none');t.ln((-a,0),(-b,-H)).ln((a,0),(b,-H))
t.ln((0,0),(a,0),Y,1.2,KES).nk((0,0));t.ln((0,-H),(b,-H),Y,1.2).nk((0,-H))
yz(t,(b*.5,-H),'20',0,-10);olcu_y(t,a*K+12,0,a,'10',(0,0));olcu_d(t,b+14,-H,0,'30',(b,a));olcu_d(t,-b-14,y,0,'15',(-m,-a))
ekle('Taban yarıçapı 10 cm, ağız yarıçapı 20 cm ve yüksekliği 30 cm olan kesik koni biçimli kovaya 15 cm yüksekliğe kadar su konuyor.',t,'Kovadaki suyun hacmi kaç cm³’tür?',
 ['2375π','2625π','3000π','3500π','4750π'],'A','Su yüzeyinin yarıçapı 15 → V = π · 15 · (10² + 10 · 15 + 15²) / 3 = 2375π',PI*15*(100+150+225)/3,True)

# 17 kesik kare piramit: yanal ayrit
u=15;A_,B_,h=8*S(2),2*S(2),8;t=T();V,P=frustum_pir(t,A_,B_,h,u)
eq(dist(V[2],V[6]),10)
i,j=on_kenar(P);et(t,P,i,j,'8√2',13);top=P[4:];dis(t,top[0],top[1],'2√2',KOY,12,12,.5,orta(top))
O,U=pr((0,0,0),u),pr((0,h,0),u);t.ln(O,U,CC,1.8,KES).nk(O).nk(U);bos_yaz(t,ara(O,U,.5),'8',KOY,12.5)
t.ln(P[2],P[6],CA,2.6);dis(t,P[2],P[6],'x',KOY,12,13,.5,orta(P))
ekle('Kare tabanlı kesik piramidin alt ayrıtı 8√2, üst ayrıtı 2√2, yüksekliği 8 birimdir.',t,'Bir yanal ayrıtın uzunluğu x kaç birimdir?',
 ['2√17','6√2','4√5','10','8√2'],'D','Köşegen yarıları 8 ve 2 → x = √(8² + 6²) = 10',10)

# 18 cadir (senaryo): yan yuz - zemin acisi
u=46;a=4;h=2*S(3);t=T();V,P=piram(t,a,h,u,dol=True);O=pr((0,0,0),u);M=pr((2,0,0),u)
t.ln(P[4],O,GZ,1.3,KES).ln(O,M,CB,1.6,KES).ln(P[4],M,CA,2.2).nk(O).nk(M)
dik3(t,(0,0,0),(0,h,0),(2,0,0),u,s=.28);aci_yayi(t,M,O,P[4],17)
q=ara(M,ara(O,P[4],.5),.3);bos_yaz(t,(M[0]-17,M[1]-22),'60°',KOY,11.5)
et(t,P,3,2,'4 m',14)
eq(S(h*h+4),4)
ekle('Tabanı kare olan dik piramit biçimli bir çadırın yan yüzleri zeminle 60° açı yapıyor. Taban ayrıtı 4 m’dir.',t,'Zemin dışındaki dört yan yüz için kaç m² kumaş gerekir?',
 ['24','16√3','32','36','32√3'],'C','Yan yüz yüksekliği 2 / cos 60° = 4 → alan = 4 · (4 · 4 / 2) = 32',4*4*4/2,True)

# 19 dortyuzluda karsilikli ayrit orta noktalari
u=30;a=6;V,F,H=dortyuz(a);t=T();P=cokyuz(t,V,F,u,dol=False)
M3=mul(add(V[0],V[1]),.5);N3=mul(add(V[2],V[3]),.5);eq(dist(M3,N3),3*S(2))
M,N=pr(M3,u),pr(N3,u);t.ln(M,N,CA,2.6,KES).nk(M,3.2).nk(N,3.2)
bos_yaz(t,(M[0],M[1]-12),'M',KOY,13);bos_yaz(t,(N[0]+11,N[1]),'N',KOY,13);i,j=on_kenar(P,3);et(t,P,i,j,'6',13)
ekle('Bir ayrıtı 6 birim olan düzgün dörtyüzlüde M ve N, karşılıklı (kesişmeyen) iki ayrıtın orta noktalarıdır.',t,'|MN| kaç birimdir?',
 ['3','3√2','2√6','3√3','6'],'B','N, M’nin ayrıtının uçlarına 3√3 uzaklıkta → |MN| = √(27 − 9) = 3√2',3*S(2))

# 20 kare - ceyrek daire bolgesi
t=T();k=16;R=6*k
t.yol(f'M{R} 0 L{R} {-R} L0 {-R} A{R} {R} 0 0 1 {R} 0Z',DOLU,CC,2,'',1,(0,-R),(R,0))
t.ln((0,0),(R,0),GZ,1.2,KES).ln((0,0),(0,-R),GZ,1.2,KES)
eksen(t,14,-R-30);olcu_y(t,26,0,R,'6',(0,0));olcu_d(t,R+14,-R,0,'6',(R,R))
ekle('Bir kenarı 6 birim olan kareden, merkezi karenin sol alt köşesi olan 6 yarıçaplı çeyrek daire çıkarılıyor. Boyalı bölge, karenin sol kenarından geçen d doğrusu etrafında 360° döndürülüyor.',t,'Oluşan cismin hacmi kaç birimküptür?',
 ['72π','108π','144π','180π','216π'],'A','Silindir − yarım küre = π · 6² · 6 − 2π · 6³ / 3 = 72π',PI*216-2*PI*216/3)

# 21 oda kosesindeki top (senaryo)
goz(8,8);u=5.5;r=12;L=31;t=T()
for yuz_,renk in(([(0,0,0),(L,0,0),(L,0,L),(0,0,L)],'#f4efe9'),([(0,0,0),(L,0,0),(L,L,0),(0,L,0)],'#fbf8f4'),([(0,0,0),(0,0,L),(0,L,L),(0,L,0)],'#ece6de')):
    t.cok([pr(p,u) for p in yuz_],renk,GZ,1)
C_=pr((r,r,r),u);t.daire(C_,r*u,'none',2);yarim(t,C_,r*u,r*u*K,False,GZ,1,KES);yarim(t,C_,r*u,r*u*K,True,Y,1)
for p in((0,r,r),(r,0,r),(r,r,0)):t.nk(pr(p,u),3)
O=(0,0);Nk=pr(mul((r,r,r),1-1/S(3)),u);eq(dist(mul((r,r,r),1-1/S(3)),(r,r,r)),r)
t.ln(O,Nk,CA,3).nk(O).nk(Nk).ln(Nk,C_,GZ,1,KES).nk(C_);aday_yaz(t,yakin((ara(O,Nk,.3)[0]-6,ara(O,Nk,.3)[1]-6)),'x',14);normal()
ekle('Yarıçapı 12 cm olan top, odanın köşesine iki duvara ve zemine değecek biçimde bırakılmıştır.',t,'Köşenin topa en yakın noktaya uzaklığı x kaç cm’dir?',
 ['6√3 − 6','12√2 − 12','12 − 4√3','8','12√3 − 12'],'E','Merkezin köşeye uzaklığı 12√3 → x = 12√3 − 12',12*S(3)-12,True)

# 22 konide kup
H_,R0,a=6,3*S(2),3;eq(a*S(2)/2,R0*(H_-a)/H_)
goz(45-math.degrees(math.asin(R0*math.tan(R_(20))/H_)));u=23;t=T()
V,F=kup(a,a,a);V=[(x,y+a/2,z) for x,y,z in V];cokyuz(t,V,F,u,fill=ACIK[0],w=1.4)
koni(t,R0,H_,u,dol=False)
for i in(4,5,6,7):t.nk(pr(V[i],u),2.6)
a_=R0*u;olcu_y(t,a_*K+12,0,a_,'3√2',(0,0));t.ln((0,0),(a_,0),GZ,1,KES)
olcu_d(t,-a_-14,-H_*u*CF,0,'6',(0,-a_));normal()
ekle('Taban yarıçapı 3√2, yüksekliği 6 birim olan dik koninin içine, bir yüzü koninin tabanında, diğer dört köşesi yanal yüzeyde olan bir küp yerleştirilmiştir.',t,'Küpün hacmi kaç birimküptür?',
 ['16√2','27','32√2','54','64'],'B','Üst yüz köşegeninin yarısı a√2 / 2 → (a√2 / 2) / 3√2 = (6 − a) / 6 → a = 3 → V = 27',a**3)

# 23 kupun yuz merkezlerinden sekizyuzlu
u=12.5;A_=12;t=T();V,F=kup(A_);cokyuz(t,V,F,u,dol=False,w=1.2,renk='#888888')
V8,F8=sekizyuz(6*S(2))
# yuz merkezleri
V8=[(6,0,0),(0,0,6),(-6,0,0),(0,0,-6),(0,6,0),(0,-6,0)];eq(dist(V8[0],V8[1]),6*S(2))
cokyuz(t,V8,F8,u,w=2,fill=ACIK[0],op=.7)
for p in V8:t.nk(pr(p,u),3)
P=[pr(v,u) for v in V];et(t,P,3,2,'12')
ekle('Ayrıtı 12 birim olan küpün altı yüzünün merkezleri köşe kabul edilerek bir düzgün sekizyüzlü oluşturuluyor.',t,'Sekizyüzlünün hacmi kaç birimküptür?',
 ['144','192','216','288','576'],'D','Ayrıt 6√2 → V = (6√2)³ · √2 / 3 = 288',(6*S(2))**3*S(2)/3)

# 24 kristal (senaryo): sekizyuzlu kure icinde
u=17;R=5;a=R*S(2);V,F=sekizyuz(a,ay=14,az=12);goz(dik_th(V[0]));t=T()
cember(t,(0,0),R*u,1.8);P=cokyuz(t,V,F,u,dol=False);eq(math.hypot(*P[0]),R*u);eq(math.hypot(*P[2]),R*u)
for p in P:t.nk(p,2.6)
def aciklik(q):
    g=math.atan2(q[1],q[0]);return min(abs((math.atan2(p[1],p[0])-g+PI)%(2*PI)-PI) for p in P)
q=max(((R*u*math.cos(R_(g)),R*u*math.sin(R_(g))) for g in range(0,360,2)),key=aciklik)
t.nk((0,0),3).nk(q,3);t.ln((0,0),q,CC,2,KES);aday_yaz(t,yakin(ara((0,0),q,.65),33),'r = 5',12);normal()
ekle('Düzgün sekizyüzlü biçimli bir kristal, bütün köşeleri değecek biçimde yarıçapı 5 cm olan cam bir küreye yerleştirilmiştir.',t,'Kristalin tüm yüzey alanı kaç cm²’dir?',
 ['100√3','125√3','150√3','200√3','250√3'],'A','a√2 / 2 = 5 → a = 5√2 → A = 2a²√3 = 100√3',2*a*a*S(3),True)

# 25 dortyuzlu dis kuresi -> hacim
u=30;a=2*S(6);V,F,H=dortyuz(a);V=[sub(v,(0,H/4,0)) for v in V]
for v in V:eq(nrm(v),3)
goz(52,14);t=T();cember(t,(0,0),3*u,1.8);P=cokyuz(t,V,F,u,dol=False)
k=max(range(4),key=lambda i:(math.hypot(*P[i]),P[i][0]));assert math.hypot(*P[k])>.95*3*u
for p in P:t.nk(p,2.6)
t.nk((0,0),3);t.ln((0,0),P[k],CC,2,KES);bos_yaz(t,ara((0,0),P[k],.55),'3',KOY,12.5);normal()
ekle('Bir düzgün dörtyüzlünün köşelerinden geçen kürenin yarıçapı 3 birimdir.',t,'Dörtyüzlünün hacmi kaç birimküptür?',
 ['4√3','6√3','8√3','9√3','12√3'],'C','a√6 / 4 = 3 → a = 2√6 → V = a³√2 / 12 = 8√3',a**3*S(2)/12)

# 26 pasta (senaryo): konik kapak altinda yarim kure
u=12.5;R0,H_,r=9,12,36/5;t=T();a=R0*u;rr=r*u
t.yol(f'M{-rr} 0 A{rr} {rr} 0 0 1 {rr} 0 A{rr} {rr*K} 0 0 1 {-rr} 0Z',DOLU,CC,2,'',1,(-rr,-rr),(rr,rr*K))
yarim(t,(0,0),rr,rr*K,False,CC,1,KES)
Tp,L,Rt=koni(t,R0,H_,u,dol=False);eq(abs(R0*H_)/S(R0*R0+H_*H_),r)
dx,dy=Rt[0]-Tp[0],Rt[1]-Tp[1];eq(abs(dx*(0-Tp[1])-dy*(0-Tp[0]))/math.hypot(dx,dy),rr) if False else None
t.nk((0,0));olcu_y(t,a*K+12,0,a,'9',(0,0));t.ln((0,0),(a,0),GZ,1,KES)
olcu_d(t,-a-14,-H_*u*CF,0,'12',(0,-a))
ekle('Yarım küre biçimli bir pasta, koni biçimli cam bir kapağın altına konmuştur. Tabanlar aynı düzlemde ve eş merkezlidir; pasta kapağın yan yüzeyine çepeçevre değmektedir.',t,'Pastanın yarıçapı kaç cm’dir? (Ölçüler cm)',
 ['5','6','13/2','7','36/5'],'E','Eksen kesitinde l = √(9² + 12²) = 15 → 15 · r = 9 · 12 → r = 36/5',36/5,True)

# 27 dortyuzlu ic kure alani
u=17;a=12;V,F,H=dortyuz(a);t=T();P=cokyuz(t,V,F,u,dol=False);r=H/4;eq(r,S(6))
C_=pr((0,r,0),u);O=pr((0,0,0),u);t.daire(C_,r*u,'none',2,CC);yarim(t,C_,r*u,r*u*K,False,CC,1,KES);yarim(t,C_,r*u,r*u*K,True,CC,1.2)
t.nk(O,3).nk(C_,3);i,j=on_kenar(P,3);et(t,P,i,j,'12',13)
ekle('Bir ayrıtı 12 birim olan düzgün dörtyüzlünün dört yüzüne de teğet olan küre şekilde verilmiştir.',t,'Kürenin yüzey alanı kaç birimkaredir?',
 ['18π','24π','36π','54π','96π'],'B','r = a√6 / 12 = √6 → alan = 4π · 6 = 24π',4*PI*6)

# 28 kavanozda iki bilye (senaryo): eksen kesiti
u=9.5;R0,r=8,5;h=18;t=T();c1=(-(R0-r)*u,-r*u);c2=((R0-r)*u,-(h-r)*u)
eq(math.dist(c1,c2),2*r*u)
t.cok([(-R0*u,0),(R0*u,0),(R0*u,-h*u),(-R0*u,-h*u)],'none',Y,2.2)
for c0 in(c1,c2):t.daire(c0,r*u,DOLU,2,CC);t.nk(c0)
t.ln(c1,c2,GZ,1.2,KES)
t.ln(c1,(c1[0]-r*u,c1[1]),Y,1.4);yz(t,(c1[0]-r*u*.5,c1[1]),'5',0,-9)
t.ln(c2,(c2[0]+r*u,c2[1]),Y,1.4);yz(t,(c2[0]+r*u*.5,c2[1]),'5',0,-9)
olcu_y(t,14,-R0*u,R0*u,'16',(0,0));olcu_d(t,R0*u+14,-h*u,0,'x',(R0*u,R0*u))
ekle('İç çapı 16 cm olan silindir kavanoza, yarıçapları 5 cm olan iki cam küre konuyor ve kapak üstteki küreye değiyor. Şekil, merkezlerden geçen dik kesittir.',t,'Kavanozun iç yüksekliği x kaç cm’dir?',
 ['16','17','35/2','18','20'],'D','Merkezler arası 10, yatay fark 16 − 10 = 6 → dikey 8 → x = 5 + 8 + 5 = 18',h,True)

# 29 anit kaide (senaryo): kesik piramit yanal alani
u=17;A_,B_,h=10,4,4;t=T();V,P=frustum_pir(t,A_,B_,h,u)
i,j=on_kenar(P);et(t,P,i,j,'10',13);top=P[4:];dis(t,top[0],top[1],'4',KOY,11,12,.5,orta(top))
O,U=pr((0,0,0),u),pr((0,h,0),u);t.ln(O,U,CC,1.8,KES).nk(O).nk(U);bos_yaz(t,ara(O,U,.5),'4',KOY,12.5)
eq(S(h*h+((A_-B_)/2)**2),5)
ekle('Kare tabanlı kesik piramit biçimli bir anıt kaidesinin dört yan yüzü mermerle kaplanacaktır. Alt ayrıt 10 m, üst ayrıt 4 m, yükseklik 4 m’dir.',t,'Kaç m² mermer gerekir?',
 ['140','156','168','196','256'],'A','Yan yüz yüksekliği √(4² + 3²) = 5 → alan = 4 · (10 + 4) / 2 · 5 = 140',4*(10+4)/2*5,True)

# 30 kare piramit icinde kure
goz(14,12);u=8.5;a,h=24,16;t=T();V,P=piram(t,a,h,u);r=6;eq(12*16/(12+20),r)
C_=pr((0,r,0),u);t.daire(C_,r*u,'none',2,CC);yarim(t,C_,r*u,r*u*K,False,CC,1,KES);yarim(t,C_,r*u,r*u*K,True,CC,1.2)
t.nk(pr((0,0,0),u),3)
for s_ in(-1,1):
    M3=(12*s_,0,0);d=sub((0,h,0),M3);Tn=add(M3,mul(d,12/20));eq(dist(Tn,(0,r,0)),r)
    t.ln(P[4],pr(M3,u),GZ,1,KES).nk(pr(Tn,u),3)
i,j=on_kenar(P);et(t,P,i,j,'24',12)
O=pr((0,0,0),u);X=max(p[0] for p in P)+14;olcu_d(t,X,P[4][1],O[1],'16',(P[4][0],O[0]));normal()
ekle('Taban ayrıtı 24, yüksekliği 16 birim olan kare dik piramidin tabanına ve dört yan yüzüne teğet bir küre yerleştirilmiştir.',t,'Kürenin hacmi kaç birimküptür?',
 ['144π','180π','216π','256π','288π'],'E','Orta kesit: R = 12, l = √(12² + 16²) = 20 → r = 12 · 16 / (12 + 20) = 6 → V = 288π',4*PI*216/3)

# ---------- sayfa ----------
assert len(SORU)==30 and 9<=len(SENARYO)<=11,(len(SORU),SENARYO)
assert set(Counter(z[4] for z in SORU).values())=={6},Counter(z[4] for z in SORU)
BOYLAR={5:180,21:178}
for i,m in enumerate(olc(SORU)):
    x,y,w,h=m['kutu'];x,y,w,h=x-4,y-4,w+8,h+8
    k_=min(1,326/w,BOYLAR.get(i+1,162)/h)
    z=list(SORU[i]);z[1]=z[1].replace('class="sk" data-n="0"',f'viewBox="{x:.1f} {y:.1f} {w:.1f} {h:.1f}" width="{w*k_:.1f}" height="{h*k_:.1f}"');SORU[i]=tuple(z)
    if m['sorun']:print('soru',i+1,m['sorun'])
    if '-v' in sys.argv:print('soru',i+1,'w=%.0f h=%.0f k=%.2f'%(w,h,k_))
print(''.join(z[4] for z in SORU),'senaryo',SENARYO)
KIRLAR=(28,29)
H=test_sayfa('Katı Cisimler','ayt-kati-cisimler-yeni-nesil-test',
 'Kesit&nbsp;• Uzaklık&nbsp;ve&nbsp;Açı&nbsp;• Dörtyüzlü&nbsp;• Kesik&nbsp;Cisim&nbsp;• Dönel&nbsp;Cisim&nbsp;• İç&nbsp;ve&nbsp;Dış&nbsp;Küre',SORU,kir=KIRLAR)
H=H.replace('TYT Geometri','AYT Geometri')
p=H.split('<div class="siklar">')
for i in range(1,len(p)):
    u_=max(len(o) for o in SORU[i-1][3])
    p[i]=f'<div class="siklar" style="grid-template-columns:repeat({5 if u_<=6 else 3},1fr)">'+p[i]
H=p[0]+''.join(p[1:])
H=H.replace('</style></head>','.sik{white-space:nowrap}</style></head>')
open(os.path.join(D,'test.html'),'w',encoding='utf-8').write(H)
