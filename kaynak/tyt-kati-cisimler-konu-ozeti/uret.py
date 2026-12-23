"""Katı Cisimler konu özeti üreticisi. Kullanım: python3 uret.py  ->  konu-ozeti.html
Cisimler dik (ortografik) izdüşümle 3 boyutlu koordinatlardan çizilir; arkada kalan ayrıtlar kesikli."""
import os,sys,math
D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(D,'..','geo-akis'))
from sekil import *
S=math.sqrt;PI=math.pi;R_=math.radians
ACIK=('#fde9d6','#fbdcbe','#fef3e8');SU='#8fb4ff';GZ='#7a7068';KES='5 3.5'
TH,FI=R_(24),R_(20);K=math.sin(FI);CF=math.cos(FI)   # bakis: saga 24, yukaridan 20 derece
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

# ---------- 1. Kup ve dikdortgenler prizmasi ----------
def kosegen(a,b,c_,u,et,yuz=False,uz=None,w=1.8,harf=True,dk=CA):
    t=T();V,F=kutu3(a,b,c_);P=cokyuz(t,V,F,u,w=w);G=orta(P)
    if yuz:t.ln(P[3],P[6],yuz,2.6)          # on yuz kosegeni
    elif dk:
        t.ln(P[3],P[5],dk,2.4,KES).nk(P[3]).nk(P[5])
        if uz:t.yz((ara(P[3],P[5],.56)[0]-8,ara(P[3],P[5],.56)[1]-8),uz,dk,13)
    if et:
        for (i,j),s in zip(((3,2),(2,1),(1,5)),et):
            if s:dis(t,P[i],P[j],s,KOY,10,12,.5,G)
    return t
f1a=kosegen(5,3.2,3.4,22,('a','b','c'),uz='d').svg()
f1b=kosegen(3.4,3.4,3.4,22,('a','a','a'),uz='d').svg()
top1=f'<div style="display:flex;gap:14px;align-items:flex-end">{f1a}{f1b}</div>'
eq(S(3**2+4**2+12**2),13)
o11=kosegen(4,3,12,9.2,('4','3','12'),uz='x').svg()
eq(S(3)*5,S(3*5**2));eq(6*5**2,150)
t=kosegen(5,5,5,18,None);V,F=kutu3(5,5,5);P=[pr(v,18) for v in V]
M=ara(P[3],P[5],.56);M=ara(P[3],P[5],.62);q=(M[0]-17,M[1]-6);t.zemin(q,'5√3',12.5).yz(q,'5√3',CA,12.5);o12=t.svg()
h1a=kosegen(3,3,3,13,None,yuz=KIR,w=1.3).svg();h1b=kosegen(3,3,3,13,None,w=1.3,dk=CB).svg()
B1=kutu(1,'Küp ve Dikdörtgenler Prizması',ustu(top1,'Üç ayrıt her şeyi verir',
 c('V = a·b·c',0)+'<br>A = 2(ab + ac + bc)<br>d = √(a² + b² + c²)','<b>Küpte:</b> V = a³ , A = 6a² , d = a√3'),
 hu('Örnek 1: Cisim köşegeni x = ?',o11,'x² = 3² + 4² + 12²<br>x = 13')+hu('Örnek 2: Küpün alanı kaç?',o12,'a√3 = 5√3 → a = 5<br>A = 6 · 5² = 150')
 +ht((h1a,h1b),'Yüz köşegeni<br>(a√2)','<b>Cisim</b> köşegeni<br>(a√3)'))

# ---------- 2. Dik prizma ----------
def ucgen_pr(t,h,u,o=(0,0),**k):
    "taban: dik kenarlari 4 (x) ve 3 (z), dik aci arka solda"
    V,F=prizma_v([(-2,-1.5),(2,-1.5),(-2,1.5)],h);return V,cokyuz(t,V,F,u,o,**k)
def altigen(a):return [(a*math.cos(R_(60*i-7)),a*math.sin(R_(60*i-7))) for i in range(6)]
def alt_on(P):
    "gorunen en on alt ayrit ve en sag yanal ayrit"
    i=max(range(6),key=lambda i:P[i][1]+P[(i+1)%6][1]);j=max(range(6),key=lambda i:P[i][0]);return i,j
t=T();V,P=ucgen_pr(t,4.6,19);dis(t,P[1],P[4],'h',CC,10,13,.5,orta(P));t.ln(P[1],P[4],CC,2.6);g2a=t.svg()
t=T();V,F=prizma_v(altigen(2),4.6);P=cokyuz(t,V,F,21);i,j=alt_on(P);t.ln(P[j],P[j+6],CC,2.6);dis(t,P[j],P[j+6],'h',CC,10,13,.5,orta(P));g2b=t.svg()
eq(5**2,3**2+4**2);eq((3+4+5)*10,120)
t=T();V,F=prizma_v([(-2,-1.5),(2,-1.5),(-2,1.5)],6.5);P=cokyuz(t,V,F,19);G=orta(P)
dik3(t,V[3],V[4],V[5],19,s=.7)
# ust taban olculeri
dis(t,P[3],P[4],'4',KOY,9,G=orta(P[3:]));dis(t,P[5],P[3],'3',KOY,9,G=orta(P[3:]));t.yz((ara(P[4],P[5],.5)[0]+5,ara(P[4],P[5],.5)[1]+8),'5')
dis(t,P[1],P[4],'10',KOY,10,G=G);o21=t.svg()
eq(6*S(3)/4*2**2*5,30*S(3))
t=T();V,F=prizma_v(altigen(2),5);P=cokyuz(t,V,F,21);i,j=alt_on(P);G=orta(P)
dis(t,P[i],P[(i+1)%6],'2',KOY,10,G=G);dis(t,P[j],P[j+6],'5',KOY,10,G=G);o22=t.svg()
def yatik(d_):
    "yatik ucgen prizma: taban ucgenleri uclarda (x yonunde)"
    t=T();L=5;V=[(x,y,z) for x in(-L/2,L/2) for y,z in((0,1.3),(0,-1.3),(2.3,0))]
    P=cokyuz(t,V,[[0,1,2],[3,4,5],[0,3,4,1],[1,4,5,2],[2,5,3,0]],13,w=1.3)
    if d_:t.ln(P[0],P[3],CB,3);t.yz((ara(P[0],P[3],.5)[0],ara(P[0],P[3],.5)[1]+10),'h',CB,13)
    else:
        m=pr((L/2,0,0),13);a=P[5];t.ln(a,m,KIR,2.6);t.yz((a[0]+14,(a[1]+m[1])/2),'h',KIR,13)
    return t.svg()
B2=kutu(2,'Dik Prizma',ustu(f'<div style="display:flex;gap:20px;align-items:flex-end">{g2a}{g2b}</div>','Tabanı yükseklikle çarp',
 c('V = taban alanı · h',0)+'<br>Yanal alan = taban çevresi · h','Toplam alan = yanal alan + <b>2 · taban</b>'),
 hu('Örnek 1: Yanal alan kaç?',o21,'(3 + 4 + 5) · 10<br>= 120')+hu('Örnek 2: Düzgün altıgen, V = ?',o22,'6 · (2²√3 / 4) · 5<br>= 30√3')
 +ht((yatik(0),yatik(1)),'h, üçgenin<br>yüksekliği','h, <b>iki taban</b><br>arası uzaklık'))

# ---------- 3. Silindir ----------
def sil(r,h,u,rs,hs,dol=True):
    t=T();a,b,H=silindir(t,r,h,u,dol=dol);t.ln((0,-H),(a,-H),CB,2.2).nk((0,-H))
    t.yz((a/2,-H-7),rs,CB,12.5);t.ln((a,0),(a,-H),CC,2.6);t.yz((a+5+len(hs)*4,-H/2),hs,CC,12.5);return t
g3a=sil(2,4.4,23,'r','h').svg()
def acinim(r,h,u,harf=True,en='2πr',hs='h'):
    t=T();W=2*PI*r*u;H=h*u;a=r*u;eq(W/u,2*PI*r)
    t.cok([(0,0),(W,0),(W,H),(0,H)],ACIK[0]);t.daire((W/2,-a),a,ACIK[2]);t.daire((W/2,H+a),a,ACIK[2])
    t.ln((0,0),(W,0),CA,2.6);t.yz((W*.13,-9),en,CA,12);t.ln((W,0),(W,H),CC,2.6);t.yz((W+9,H/2),hs,CC,12.5)
    t.ln((W/2,-a),(W/2+a,-a),CB,1.8).nk((W/2,-a));t.yz((W/2+a/2,-a-7),'r',CB,12);return t.svg()
g3b=acinim(1,2.6,26)
eq(PI*3**2*5,45*PI)
o31=sil(3,5,20,'3','5').svg()
r=8*PI/(2*PI);eq(r,4);eq(PI*r*r*5,80*PI)
t=T();t.cok([(0,0),(150,0),(150,5*150/(8*PI)),(0,5*150/(8*PI))],ACIK[0]);h_=5*150/(8*PI)
t.yz((75,h_+11),'8π',KOY,12);t.yz((159,h_/2),'5',KOY,12);o32=t.svg()
def h3(d_):
    u=13;W=2*PI*u;a=u;t=T()
    t.cok([(0,0),(W,0),(W,34),(0,34)],ACIK[0],Y,1.3)
    t.ln((0,0),(W,0),CB if d_ else KIR,3);t.yz((W/2,-9),'2πr' if d_ else '2r',CB if d_ else KIR,12);return t.svg()
B3=kutu(3,'Silindir',ustu(f'<div style="display:flex;gap:16px;align-items:center">{g3a}{g3b}</div>','Yan yüz açılınca dikdörtgen olur',
 c('V = πr²h',0)+'<br>Yanal alan = 2πrh<br>Toplam = 2πr² + 2πrh','Dikdörtgenin bir kenarı <b>taban çevresidir</b>.'),
 hu('Örnek 1: Hacim kaç?',o31,'V = π · 3² · 5<br>= 45π')+hu('Örnek 2: Yanal yüz açınımı, V = ?',o32,'2πr = 8π → r = 4 , h = 5<br>V = π · 4² · 5 = 80π')
 +ht((h3(0),h3(1)),'Açınımda<br>kenar = çap','Açınımda<br>kenar = <b>çevre</b>'))

# ---------- 4. Piramit ----------
def piramit(a,h,u,o=(0,0),w=1.8):
    t=T();V=[(-a/2,0,-a/2),(a/2,0,-a/2),(a/2,0,a/2),(-a/2,0,a/2),(0,h,0)]
    P=cokyuz(t,V,[[0,1,2,3],[0,1,4],[1,2,4],[2,3,4],[3,0,4]],u,w=w);return t,V,P
def pir_olcu(a,h,u,hs,ys,as_,dx=0):
    t,V,P=piramit(a,h,u);O=pr((0,0,0),u);M=pr((0,0,a/2),u)
    t.ln(P[4],O,CC,2,KES).ln(O,M,CB,1.8,KES).ln(P[4],M,CA,2.4).nk(O)
    dik3(t,(0,0,0),(0,h,0),(0,0,a/2),u,s=a*.09);dik3(t,(0,0,a/2),(a/2,0,a/2),(0,h,0),u,s=a*.09)
    if hs:q=ara(P[4],O,.64);q=(q[0]+7+len(hs)*4.5+dx,q[1]);t.zemin(q,hs,12.5).yz(q,hs,CC,12.5)
    if ys:q=ara(P[4],M,.6);q=(q[0]-8-len(ys)*4.5,q[1]);t.zemin(q,ys,12.5).yz(q,ys,CA,12.5)
    if as_:dis(t,P[3],P[2],as_,KOY,10,12,.5,orta(P))
    return t
g4=pir_olcu(6,5.4,23,'h',"h'",'a').svg()
eq(6**2*4/3,48)
t,V,P=piramit(6,4,19);O=pr((0,0,0),19);t.ln(P[4],O,CC,2,KES).ln(O,pr((3,0,0),19),GZ,1,KES).nk(O);dik3(t,(0,0,0),(0,4,0),(3,0,0),19,s=.55)
t.yz((O[0]-8,ara(O,P[4],.45)[1]),'4',CC,12.5);dis(t,P[3],P[2],'6',G=orta(P));dis(t,P[2],P[1],'6',G=orta(P));o41=t.svg()
eq(S(12**2+5**2),13);eq(4*10*13/2,260)
o42=pir_olcu(10,12,10.4,'12','x','10').svg()
def h4(d_):
    u=14;t,V,P=piramit(3,3.2,u,w=1.3);t.ln(P[4],pr((0,0,0),u),CB if d_ else KIR,2.6,KES);return t.svg()
B4=kutu(4,'Piramit',ustu(g4,"h içeride, h' yan yüzde",
 c('V = taban alanı · h / 3',0)+"<br>h'² = h² + (a / 2)²<br>Yanal alan = 4 · a · h' / 2","Formüller <b>kare dik piramit</b> içindir; <b>h'</b> yanal yüksekliktir."),
 hu('Örnek 1: Kare piramit, V = ?',o41,'V = 6² · 4 / 3<br>= 48')+hu("Örnek 2: h' = x ve yanal alan?",o42,"x² = 12² + 5² → x = 13<br>4 · 10 · 13 / 2 = 260")
 +ht((h4(0),h4(1)),'Prizma gibi:<br>V = a²h','Piramitte:<br>V = a²h <b>/ 3</b>'))

# ---------- 5. Koni ----------
t=T();koni_olcu(t,3,6,23);g5a=t.svg()
def dilim_ac(l,al,u,ls,als,rs=None,r=None):
    t=T();L=l*u;a0=270-al/2;a1=270+al/2
    p=lambda a:(L*math.cos(R_(a)),-L*math.sin(R_(a)))
    A,B=p(a0),p(a1);alt=[p(a0+(a1-a0)*i/24) for i in range(25)]
    t.yol(f'M0 0 L{A[0]:.1f} {A[1]:.1f} A{L} {L} 0 {int(al>180)} 0 {B[0]:.1f} {B[1]:.1f}Z',ACIK[0],Y,1.8,'',1,(0,0),*alt)
    t.ek(arc((0,0),A,B,17,CC));t.yz((0,28),als,CC,12);t.ln((0,0),B,CA,2.6);dis(t,(0,0),B,ls,CA,10,13,.55,(0,L*.6))
    if r:
        eq(2*PI*r,2*PI*l*al/360);c_=(0,L+r*u);t.daire(c_,r*u,ACIK[2]);t.ln(c_,(r*u,L+r*u),CB,1.8).nk(c_);t.yz((r*u/2,L+r*u-7),rs,CB,12)
    return t.svg()
g5b=dilim_ac(3,120,27,'l','α','r',1)
eq(S(6**2+8**2),10);eq(PI*6*10,60*PI)
t=T();koni_olcu(t,6,8,11.5,hs='8',rs='6',ls='x');o51=t.svg()
eq(12*120/360,4)
o52=dilim_ac(12,120,7.6,'12','120°')
def h5(d_):
    t=T();u=6.4;koni(t,5,9,u);k=CB if d_ else KIR
    y=5*u*K+9;t.ek(dim((-5*u,y),(5*u,y),'',0),(-5*u,y+4),(5*u,y+4));t.yz((0,y+10),'10',KOY,11.5)
    a=(-5*u,0) if not d_ else (0,0);t.ln(a,(5*u,0),k,2.6).nk((0,0));return t.svg()
B5=kutu(5,'Koni',ustu(f'<div style="display:flex;gap:14px;align-items:center">{g5a}{g5b}</div>','Ana doğru, dik üçgenden bulunur',
 c('V = πr²h / 3',0)+'<br>l² = r² + h²<br>Yanal alan = πrl<br>α / 360° = r / l','Dilimin yayı <b>taban çevresidir</b>.'),
 hu('Örnek 1: Yanal alan kaç?',o51,'x² = 6² + 8² → x = 10<br>π · 6 · 10 = 60π')+hu('Örnek 2: Koni açınımı, r = ?',o52,'120° / 360° = r / 12<br>r = 4')
 +ht((h5(0),h5(1)),'Çap 10 ise<br>r = 10','Çap 10 ise<br>r = <b>5</b>'))

# ---------- 6. Kure ----------
def kesit(t,R,d,u,f=True):
    r=S(R*R-d*d);y=-d*u*CF;a=r*u;elips(t,(0,y),a,a*K,'#f9c08a' if f else 'none',CC,1.6,.75);return r,(0,y),a
t=T();a=kure(t,3,21);t.ln((0,0),(a,0),CA,2.4).nk((0,0));t.yz((a/2,-9),'R',CA,13);g6a=t.svg()
t=T();a=kure(t,5,12.6,f='#fef3e8');r,H,ar=kesit(t,5,3,12.6);eq(r,4);P=(ar,H[1])
t.ln((0,0),H,CC,1.8,KES).ln(H,P,CB,2.2).ln((0,0),P,CA,2.2).ek(da(H,(0,0),P,6)).nk((0,0)).nk(H)
t.yz((-9,H[1]*.77),'d',CC,12.5);t.yz((ar/2,H[1]-8),'r',CB,12.5);t.yz((31,-9.5),'R',CA,12.5);g6b=t.svg()
t=T();a=yarimkure(t,3,19);t.ln((0,0),(a,0),CA,2.4).nk((0,0));t.yz((a/2,-7),'R',CA,12);g6c=t.svg()
eq(4*6**3/3,288)
t=T();a=kure(t,6,10.5);t.ln((0,0),(a,0),CA,2.2).nk((0,0));t.yz((a/2,-9),'6',CA,13);o61=t.svg()
eq(17**2-15**2,8**2)
t=T();a=kure(t,17,4,f='#fef3e8');r,H,ar=kesit(t,17,15,4);P=(ar,H[1])
t.ln((0,0),H,GZ,1.4,KES).ln(H,P,Y,1.6).ln((0,0),P,Y,1.6).ek(da(H,(0,0),P,6)).nk((0,0)).nk(H)
t.yz((-11,H[1]*.69),'15');t.yz((ar*.69+13,H[1]*.69),'17');o62=t.svg()
def h6(d_):
    t=T();u=7;a=kure(t,5,u,f='#fef3e8');r,H,ar=kesit(t,5,3,u)
    if d_:t.ln(H,(ar,H[1]),CB,2.6).ln((0,0),(ar,H[1]),Y,1.2).ln((0,0),H,Y,1.2,KES).nk((0,0))
    else:t.ln((0,0),(a,0),KIR,2.6).nk((0,0))
    return t.svg()
B6=kutu(6,'Küre',ustu(f'<div style="display:flex;gap:12px;align-items:center">{g6a}{g6b}{g6c}</div>','Tek ölçü yeter: yarıçap',
 c('V = 4πR³ / 3',0)+'<br>Alan = 4πR²<br>Yarım küre toplam alan = 3πR²<br>r² = R² − d²','<b>d</b>: kesitin merkeze uzaklığı'),
 hu('Örnek 1: Kürenin hacmi?',o61,'V = 4π · 6³ / 3<br>= 288π')+hu('Örnek 2: Kesit alanı kaç?',o62,'r² = 17² − 15² = 64<br>Alan = 64π')
 +ht((h6(0),h6(1)),'Kesit yarıçapı<br>= R','Kesit yarıçapı<br>r² = R² <b>− d²</b>'))

# ---------- 7. Sivi ve benzer cisimler ----------
def kap(a,b,H,su,u,kup=0,kup_et=None,w=1.5):
    "ustu acik kap; su: su yuksekligi; kup: dipteki kupun ayriti"
    t=T();V,F=kutu3(a,b,su);cokyuz(t,V,F,u,w=1,fill=SU,op=.35,renk='#3b6fd1')
    if kup:
        assert kup<min(a,b) and kup<su
        V2,F2=kutu3(kup,kup,kup);cokyuz(t,V2,F2,u,w=1.4,op=.9)
    V3,F3=kutu3(a,b,H);P=cokyuz(t,V3,F3,u,dol=False,w=w);return t,P
g7a,_=kap(5,4,6,3,15);g7b,_=kap(5,4,6,3+2.4**3/20,15,2.4)
p0,p1=pr((2.5,3,2),15),pr((2.5,3+2.4**3/20,2),15);X=pr((2.5,0,-2),15)[0]+9
g7b.ln((X,p0[1]),(X,p1[1]),CC,2.4)
for p in(p0,p1):g7b.ln((p[0],p[1]),(X+4,p[1]),CC,.8,'2 2')
g7b.yz((X+13,(p0[1]+p1[1])/2),'Δh',CC,11.5)
def benzer(k,u,a,h):
    t=T();koni(t,a,h,u);koni(t,a*k,h*k,u,(a*u+a*k*u+16,0));return t,a*u+a*k*u+16
t,x=benzer(2,13,1.3,2.4);t.yz((0,1.3*13*K+11),'1',KOY,12);t.yz((x,2.6*13*K+11),'k = 2',KOY,12);g7c=t.svg()
eq(6**3/(8*9),3)
t,P=kap(8,9,10,5+3,11,6)
dis(t,P[3],P[2],'8',G=orta(P));dis(t,P[2],P[1],'9',G=orta(P))
V2,F2=kutu3(6,6,6);Q=[pr(v,11) for v in V2];m=ara(Q[3],Q[2],.5);t.yz((m[0],m[1]-16),'6',KOY,12);o71=t.svg()
eq((3/2)**3*16,54)
t,x=benzer(1.5,12,2,4);t.ln((0,0),(0,-4*12*CF),CC,1.6,KES);t.yz((-7,-18),'2',CC,12.5)
t.ln((x,0),(x,-6*12*CF),CC,1.6,KES);t.yz((x-8,-24),'3',CC,12.5);t.yz((0,2*12*K+12),'V = 16');t.yz((x,3*12*K+12),'V = x');o72=t.svg()
eq((1/2)**3,1/8)
def h7(d_):
    "sivri ucu asagida koni kap, su yarim yukseklikte"
    t=T();u=6.6;r,h=5,11;a=r*u;H=h*u*CF;y=-H
    s=a/2;t.yol(f'M0 0 L{-s} {-H/2} A{s} {s*K} 0 0 0 {s} {-H/2}Z',SU,'none',0,'',.7,(0,0))
    elips(t,(0,-H/2),s,s*K,SU,'#3b6fd1',1,.55)
    t.ln((0,0),(-a,y),Y,1.5).ln((0,0),(a,y),Y,1.5);elips(t,(0,y),a,a*K,'none',Y,1.5)
    t.ek(dim((a+9,0),(a+9,-H/2),'',0),(a+13,0));t.yz((a+22,-H/4),'h/2',CB if d_ else KIR,11)
    return t.svg()
B7=kutu(7,'Sıvı ve Benzer Cisimler',ustu(f'<div style="display:flex;gap:10px;align-items:flex-end">{g7a.svg()}{g7b.svg()}{g7c}</div>','Hacim kaybolmaz, yer değiştirir',
 c('Δh = batan hacim / taban alanı',0)+'<br>Uzunluk k → alan k²<br>Uzunluk k → hacim k³','Su taşmıyor, cisim <b>tamamen batıyor</b>.'),
 hu('Örnek 1: Küp batınca su kaç yükselir?',o71,'Δh = 6³ / (8 · 9)<br>= 3')+hu('Örnek 2: Benzer koniler, x = ?',o72,'x = 16 · (3 / 2)³<br>x = 54')
 +ht((h7(0),h7(1)),'Su hacmi<br>= kap / 2','Su hacmi<br>= kap / <b>8</b>'))

# ---------- 8. Sik tuzaklar ----------
eq(6**2+8**2,10**2);eq(16**2*6/3,512)
t1=pir_olcu(16,6,9.6,'6','10','16',dx=5).svg()
eq(8**2+15**2,17**2);eq(8*17,136)
t=T();koni_olcu(t,8,15,7.4,hs='15',rs='8',ls='17');t2=t.svg()
eq(2*5**2+5**2,75)
t=T();a=yarimkure(t,5,17);t.ln((0,0),(a,0),CA,2.4).nk((0,0));t.yz((a/2,-8),'5',CA,13);t3=t.svg()
eq(2**3,8)
t=T();a=kure(t,1,34);t.ln((0,0),(a,0),CA,2.2).nk((0,0));t.yz((a/2,-9),'r',CA,13);t.yz((0,a+14),'hacim V')
b=kure(t,2,34,(a+118,-a));t.ln((a+118,-a),(a+118+b,-a),CA,2.2).nk((a+118,-a));t.yz((a+118+b/2,-a-9),'2r',CA,13);t.yz((a+118,-a+b+14),'hacim x');t4=t.svg()
B8=kutu(8,'Sık Tuzaklar','',tz('Kare piramidin hacmi?',t1,'16² · 10 / 3','16² · 6 / 3 <b>= 512</b>')
 +tz('Koninin yanal alanı?',t2,'π · 8 · 15 = 120π','π · 8 · 17 <b>= 136π</b>')
 +tz('Yarım kürenin toplam alanı?',t3,'2π · 5² = 50π','50π + π · 5²<br><b>= 75π</b>')
 +tz('x kaç V olur?',t4,'x = 2V','x = 2³ · V <b>= 8V</b>'),'iki')

H=ozet_sayfa('Katı Cisimler','tyt-kati-cisimler-konu-ozeti',
 'Küp&nbsp;• Prizma&nbsp;• Silindir&nbsp;• Piramit&nbsp;• Koni&nbsp;• Küre&nbsp;• Sık tuzaklar',
 '<b>Önce tabanı tanı, sonra dik yüksekliği bul.</b> Uzunluğu dik üçgenden çıkar.',
 [[B1,B2],[B3,B4],[B5,B6],[B7,B8]])
H=H.replace('</style></head>','.k .b{font-size:15px}.k .o{font-size:13.5px;line-height:20px}.ust1{gap:6px}.h .y{text-align:center}</style></head>')
open(os.path.join(D,'konu-ozeti.html'),'w',encoding='utf-8').write(H)
