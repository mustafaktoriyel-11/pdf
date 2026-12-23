"""Katı Cisimler yeni nesil test üreticisi. Kullanım: python3 uret.py [-v]  ->  test.html
Cisimler konu özetindeki yardımcılarla 3 boyutlu koordinatlardan çizilir; her cevap assert ile denetlenir, yazı çakışmaları olc.js ile ölçülür."""
import os,sys,math,re,json,subprocess,tempfile
from collections import Counter
D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(D,'..','geo-akis'))
from sekil import *
S=math.sqrt;PI=math.pi;R_=math.radians;dist=math.dist
ACIK=('#e6eaee','#d5dbe2','#f2f4f6');SU='#8fb4ff';GZ='#6f6f6f';KES='5 3.5'
TH,FI=R_(24),R_(20);K=math.sin(FI);CF=math.cos(FI)   # bakis: saga 24, yukaridan 20 derece
def yakin(a,b):return abs(a-b)<1e-9
def eq(a,b):assert yakin(a,b),(a,b)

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

# ---------- soru yardimcilari ----------
SORU=[];SENARYO=[]
def deger(s):
    "sik metnini sayiya cevirir: '22π + 60', '48π/5', '36√3'"
    e=s.replace('−','-').replace(',','.')
    e=re.sub(r'√(\d+)',r'*S(\1)',e).replace('π','*PI')
    e=re.sub(r'(^|[-+ (])\*',r'\1',e)
    return eval(e,{'S':S,'PI':PI})
def ekle(metin,t,soru_,sik,dogru,cozum,v,senaryo=False):
    n=len(SORU)+1
    assert len(sik)==5 and len({round(deger(s),6) for s in sik})==5,n
    d=[h for h,o in zip('ABCDE',sik) if yakin(deger(o),v)]
    assert d==[dogru],(n,d,dogru,v)
    SORU.append((metin,f'<svg class="sk" data-n="0" xmlns="http://www.w3.org/2000/svg">{t.o}</svg>',soru_,sik,dogru,cozum))
    if senaryo:SENARYO.append(n)
def boy(t,p,q,s,o=16):
    "p-q icin olcu cizgisi (o kadar kaydirilmis); yazi disarida"
    P,Q=of(p,q,o);t.ln(p,ara(p,P,1.2),GZ,.7,'2 3').ln(q,ara(q,Q,1.2),GZ,.7,'2 3')
    t.ek(dim(P,Q,'',0),P,Q);dis(t,P,Q,s,d=(11 if o>0 else -11)) if False else None
    M=ara(P,Q,.5);L=dist(p,q);n=((q[1]-p[1])/L,-(q[0]-p[0])/L);g=1 if o>0 else -1
    e=11+max(0,len(s)*3.5-4)*abs(n[0]);t.yz((M[0]+n[0]*g*e,M[1]+n[1]*g*e),s,KOY,12)
def yazi(t,p,s,z=12):return t.yz(p,s,KOY,z)
def kutu(a,b,h,u,o=(0,0),**k):
    t=k.pop('t',None) or T();V,F=kutu3(a,b,h);return t,cokyuz(t,V,F,u,o,**k)
def olculer(t,P,et,G=None):
    "kutunun on-alt (en), sag-alt (derinlik), sag-dikey (yukseklik) ayritlari"
    G=G or orta(P)
    for (i,j),s in zip(((3,2),(2,1),(1,5)),et):
        if s:dis(t,P[i],P[j],s,KOY,10,12,.5,G)
def sil(r,h,u,dol=True,o=(0,0),t=None):
    t=t or T();a,b,H=silindir(t,r,h,u,o,dol);return t,a,b,H
def yaricap(t,c_,a,s,yon=1,dy_=-8):
    t.ln(c_,(c_[0]+yon*a,c_[1]),Y,1.4).nk(c_);yazi(t,(c_[0]+yon*a*.5,c_[1]+dy_),s)
def yay_yol(t,d,f='none',k=Y,w=1.8,dash='',pts=(),op=1):return t.yol(d,f,k,w,dash,op,*pts)

# 1 kup, yuz alani
t,P=kutu(3,3,3,30);t.cok([P[3],P[2],P[6],P[7]],'#b9c2cc',Y,1.8);m=orta([P[3],P[2],P[6],P[7]]);yazi(t,m,'49 cm²',13)
a=S(49)
ekle('Şekildeki küpün boyalı yüzünün alanı 49 cm²’dir.',t,'Küpün hacmi kaç cm³’tür?',
 ['196','294','343','441','512'],'C','a² = 49 → a = 7 → V = 7³ = 343',a**3)

# 2 prizma, hacimden yukseklik
t,P=kutu(8,5,5.2,19);G=orta(P);olculer(t,P,('8 cm','5 cm','x'))
ekle('Şekildeki dikdörtgenler prizmasının hacmi 240 cm³’tür.',t,'x kaç santimetredir?',
 ['3','4','5','6','8'],'D','8 · 5 · x = 240 → x = 6',240/(8*5))

# 3 kurdele (senaryo)
u=8.5;t,P=kutu(20/2,15/2,8/2,u*2/1.2)
o2=(0,0)
def bant(t,u_):
    for q in([(0,0,3.75),(0,4,3.75),(0,4,-3.75)],[(-5,4,0),(5,4,0),(5,0,0)]):
        pts=[pr(v,u_) for v in q];t.ln(pts[0],pts[1],'#8a2f2f',4).ln(pts[1],pts[2],'#8a2f2f',4)
u_=u*2/1.2;bant(t,u_);c_=pr((0,4,0),u_)
for s_ in(-1,1):t.yol(f'M{c_[0]} {c_[1]} q{s_*26} {-24} {s_*24} {-4} q{-s_*4} {10} {-s_*24} {4}Z','none','#8a2f2f',3,'',1,(c_[0]+s_*28,c_[1]-24))
olculer(t,P,('20 cm','15 cm','8 cm'))
ekle('Kutuya kurdele, her yüzün ortasından geçecek biçimde iki yönde birer tur sarılıyor. Düğüm ve fiyonk için 30 cm kullanılıyor.',t,
 'Toplam kaç santimetre kurdele kullanılır?',['102','116','124','132','148'],'D','2 · 20 + 2 · 15 + 4 · 8 = 102 → 102 + 30 = 132',(2*20+2*15+4*8)+30,True)

# 4 silindir toplam alan
t,a,b,H=sil(4,7,19);yaricap(t,(0,-H),a,'4');boy(t,(a,0),(a,-H),'7',-14)
ekle('Şekildeki dik silindirin taban yarıçapı 4 cm, yüksekliği 7 cm’dir.',t,'Silindirin tüm yüzey alanı kaç cm²’dir?',
 ['72π','88π','96π','112π','120π'],'B','2π · 4² + 2π · 4 · 7 = 32π + 56π = 88π',2*PI*16+2*PI*4*7)

# 5 dikdortgeni dondurme
t=T();w,h=54,144
t.cok([(0,0),(w,0),(w,-h),(0,-h)],'#d5dbe2',Y,2).ln((0,22),(0,-h-24),Y,1.3,'8 3 2 3')
t.yol(f'M-20 {-h-10} A20 7 0 1 0 20 {-h-10}','none',Y,1.5,'',1,(-20,-h-20),(20,-h))
t.ek(f'<polygon points="20,{-h-15} 15,{-h-6} 25,{-h-6}" fill="{Y}"/>')
yazi(t,(w/2,11),'3 cm');yazi(t,(w+22,-h/2),'8 cm')
yazi(t,(-10,8),'d',13)
ekle('Kenarları 3 cm ve 8 cm olan dikdörtgen, uzun kenarından geçen d doğrusu etrafında 360° döndürülüyor.',t,'Oluşan cismin hacmi kaç cm³’tür?',
 ['72π','96π','144π','192π','216π'],'A','Silindir: r = 3, h = 8 → V = π · 3² · 8 = 72π',PI*3**2*8)

# 6 kup acinimi
t=T();s=34
kare=[(1,0),(0,1),(1,1),(2,1),(3,1),(1,2)]
for i,j in kare:t.cok([(i*s,j*s),((i+1)*s,j*s),((i+1)*s,(j+1)*s),(i*s,(j+1)*s)],'#e6eaee',GZ,1,'4 3')
dis_=[(1,0),(2,0),(2,1),(4,1),(4,2),(2,2),(2,3),(1,3),(1,2),(0,2),(0,1),(1,1)]
t.cok([(i*s,j*s) for i,j in dis_],'none',Y,2.8)
cevre=sum(dist(dis_[i-1],dis_[i]) for i in range(12));eq(cevre,14)
ekle('Bir küpün açınımı şekildeki gibidir. Açınımın çevresi (kalın çizgi) 70 cm’dir.',t,'Bu küpün hacmi kaç cm³’tür?',
 ['64','100','125','150','216'],'C','Çevre 14 ayrıttır: 14a = 70 → a = 5 → V = 125',(70/cevre)**3)

# 7 havuz (senaryo): tabani egimli, yamuk prizma
u=11;L,W,d1,d2=20,8,1,3
# gorunur olcek: derinlik 2 kat buyutulmus
k=2
V=[(x,y,z) for z in(-W/2,W/2) for x,y in((-L/2,(d2-d1)*k),(-L/2,d2*k),(L/2,d2*k),(L/2,0))]
F=[[0,1,2,3],[4,5,6,7],[0,1,5,4],[1,2,6,5],[2,3,7,6],[3,0,4,7]]
t=T();P=cokyuz(t,V,F,u,fill=SU,op=.35);G=orta(P)
dis(t,P[1],P[2],'20 m',KOY,12,12,.5,G)
dis(t,P[3],P[7],'8 m',KOY,14,12,.5,G)
boy(t,P[4],P[5],'1 m',9)
m=ara(P[7],P[6],.5);yazi(t,(m[0]-19,m[1]-4),'3 m')
ekle('Dikdörtgen biçimli bir havuzun derinliği bir uçta 1 m, diğer uçta 3 m’dir ve tabanı düzgün eğimlidir.',t,
 'Havuzu tamamen doldurmak için kaç m³ su gerekir?',['80','160','240','280','320'],'E','Taban yamuk: (1 + 3) / 2 · 20 = 40 → V = 40 · 8 = 320',(d1+d2)/2*L*W,True)

# 8 duzgun dortyuzlu
a=6;h=a*S(3)/2
V=[(-3,0,-h/3),(3,0,-h/3),(0,0,2*h/3),(0,a*S(2/3),0)]
for i in range(4):
    for j in range(i):eq(dist(V[i],V[j]),a)
t=T();P=cokyuz(t,V,[[0,1,2],[0,1,3],[1,2,3],[2,0,3]],25);dis(t,P[2],P[1],'6 cm',KOY,13,12,.5,orta(P))
ekle('Tüm ayrıtlarının uzunluğu 6 cm olan üçgen piramit şekilde verilmiştir.',t,'Piramidin tüm yüzey alanı kaç cm²’dir?',
 ['36√3','48√3','54√3','72√3','144√3'],'A','4 eşkenar üçgen: 4 · 6²√3 / 4 = 36√3',4*a*a*S(3)/4)

# 9 ust uste iki kup
u=24;t,P=kutu(4,4,4,u);V2,F2=kutu3(2,2,2,4);P2=cokyuz(t,V2,F2,u)
dis(t,P[3],P[2],'4 cm',KOY,11,12,.5,orta(P));dis(t,P2[3],P2[7],'2 cm',KOY,11,12,.5,orta(P2))
ekle('Ayrıtı 2 cm olan küp, ayrıtı 4 cm olan küpün üst yüzüne yapıştırılmıştır.',t,'Oluşan cismin tüm yüzey alanı kaç cm²’dir?',
 ['108','112','116','120','128'],'B','6 · 4² + 4 · 2² = 96 + 16 = 112 (yapışan yüzler dışarıda kalır)',6*16+6*4-2*4)

# 10 kartondan kutu (senaryo)
u=6.2;en,boy_,k=30,20,5
t=T();t.cok([(0,0),(en*u,0),(en*u,boy_*u),(0,boy_*u)],'#e6eaee',Y,2)
for x0,y0 in((0,0),(en-k,0),(0,boy_-k),(en-k,boy_-k)):
    t.cok([(x0*u,y0*u),((x0+k)*u,y0*u),((x0+k)*u,(y0+k)*u),(x0*u,(y0+k)*u)],'#fff',Y,1.3,'4 3')
t.cok([(k*u,k*u),((en-k)*u,k*u),((en-k)*u,(boy_-k)*u),(k*u,(boy_-k)*u)],'none',GZ,1.3,'7 4')
boy(t,(0,0),(en*u,0),'30 cm',14);boy(t,(en*u,0),(en*u,boy_*u),'20 cm',14)
yazi(t,(k*u/2,k*u+11),'5');yazi(t,(k*u+11,k*u/2),'5')
ekle('Kartonun köşelerinden kenarı 5 cm olan 4 kare kesilip atılıyor, kalan parçalar katlanarak üstü açık kutu yapılıyor.',t,
 'Kutunun hacmi kaç cm³’tür?',['450','600','750','900','1000'],'E','(30 − 10) · (20 − 10) · 5 = 1000',(en-2*k)*(boy_-2*k)*k,True)

# 11 uc yuz alani
t,P=kutu(5,4,3,29)
for f_,s,c_ in(([3,2,6,7],'15','#e6eaee'),([2,1,5,6],'12','#d5dbe2'),([7,6,5,4],'20','#f2f4f6')):m=orta([P[i] for i in f_]);yazi(t,(m[0]+(13 if s=='15' else 0),m[1]-(4 if s=='15' else 0)),s,13)
eq(5*3,15);eq(4*3,12);eq(5*4,20)
ekle('Dikdörtgenler prizmasının üç yüzünün alanları (cm²) şekilde yüzlerin üzerine yazılmıştır.',t,'Prizmanın hacmi kaç cm³’tür?',
 ['47','60','72','90','120'],'B','(abc)² = 15 · 12 · 20 = 3600 → V = 60',S(15*12*20))

# 12 altigen piramit
u=20;a=4;hp=6*S(3)
V=[(a*math.cos(R_(60*i-7)),0,a*math.sin(R_(60*i-7))) for i in range(6)]+[(0,hp,0)]
u=19;t=T();P=cokyuz(t,V,[[0,1,2,3,4,5]]+[[i,(i+1)%6,6] for i in range(6)],u*.8)
O=pr((0,0,0),u*.8);t.ln(P[6],O,Y,1.4,KES).nk(O);q=(O[0]+17,ara(O,P[6],.45)[1]);t.zemin(q,'6√3',12);yazi(t,q,'6√3',12)
i=max(range(6),key=lambda i:P[i][1]+P[(i+1)%6][1]);dis(t,P[i],P[(i+1)%6],'4',KOY,12,12,.5,orta(P))
al=sum(abs(V[i][0]*V[(i+1)%6][2]-V[(i+1)%6][0]*V[i][2]) for i in range(6))/2;eq(al,24*S(3))
ekle('Taban ayrıtı 4 cm, yüksekliği 6√3 cm olan düzgün altıgen dik piramit verilmiştir.',t,'Piramidin hacmi kaç cm³’tür?',
 ['48','72','96','144','216'],'D','Taban 6 · 4²√3 / 4 = 24√3 → V = 24√3 · 6√3 / 3 = 144',al*hp/3)

# 13 boru
u=19;t,a,b,H=sil(3,1,u) if False else (T(),0,0,0)
Rd,ri,h=5,3,12
t,a,b,H=sil(Rd,9,14);elips(t,(0,-H),ri*14,ri*14*K,'#9aa4ae')
t.ln((0,-H),(ri*14,-H),Y,1.4).nk((0,-H));yazi(t,(ri*14/2,-H-7),'3')
boy(t,(-a,-H),(a,-H),'10',b+12) if False else None
t.ek(dim((-a,-H-b-14),(a,-H-b-14),'',0),(-a,-H-b-18),(a,-H-b-10));yazi(t,(0,-H-b-25),'10')
t.ln((-a,-H),(-a,-H-b-14),GZ,.7,'2 3').ln((a,-H),(a,-H-b-14),GZ,.7,'2 3')
boy(t,(a,0),(a,-H),'20',-14)
ekle('Dış çapı 10 cm, iç yarıçapı 3 cm ve boyu 20 cm olan metal boru verilmiştir.',t,'Borunun yapımında kullanılan metalin hacmi kaç cm³’tür?',
 ['80π','180π','320π','500π','1280π'],'C','π · (5² − 3²) · 20 = 320π',PI*(5**2-3**2)*20)

# 14 dondurma (senaryo)
u=18;r,h=3,10;a=r*u;H=h*u;b=a*K
t=T();t.yol(f'M{-a} {-H} A{a} {a} 0 0 1 {a} {-H}Z','#f2f4f6','none',0,'',1,(-a,-H-a),(a,-H))
t.yol(f'M{-a} {-H} L0 0 L{a} {-H}Z','#d5dbe2',Y,1.8,'',1,(0,0),(-a,-H),(a,-H))
t.yol(f'M{-a} {-H} A{a} {a} 0 0 1 {a} {-H}','none',Y,1.8,'',1,(-a,-H-a),(a,-H))
yarim(t,(0,-H),a,b,False,GZ,1.2,KES);yarim(t,(0,-H),a,b,True)
yaricap(t,(0,-H),a,'3 cm');boy(t,(a,0),(a,-H),'10 cm',-14)
ekle('Külahın içi tamamen dondurmayla doldurulmuş, üstüne aynı yarıçaplı yarım küre biçiminde dondurma konmuştur.',t,
 'Toplam kaç cm³ dondurma vardır?',['30π','36π','39π','42π','48π'],'E','π · 3² · 10 / 3 + 2π · 3³ / 3 = 30π + 18π = 48π',PI*9*10/3+2*PI*27/3,True)

# 15 dikdortgen tabanli piramit, yanal ayrit
u=12;V=[(-4,0,-3),(4,0,-3),(4,0,3),(-4,0,3),(0,12,0)]
for i in range(4):eq(dist(V[i],V[4]),13)
t=T();P=cokyuz(t,V,[[0,1,2,3],[0,1,4],[1,2,4],[2,3,4],[3,0,4]],u)
dis(t,P[3],P[2],'8',KOY,11,12,.5,orta(P));dis(t,P[2],P[1],'6',KOY,11,12,.5,orta(P));dis(t,P[1],P[4],'13',KOY,13,12,.5,orta(P))
ekle('Tabanı 8 × 6 dikdörtgen olan dik piramidin bütün yanal ayrıtları 13 birimdir.',t,'Piramidin hacmi kaç birimküptür?',
 ['192','208','240','384','576'],'A','Taban köşegeninin yarısı 5 → h = √(13² − 5²) = 12 → V = 48 · 12 / 3 = 192',8*6*S(13**2-5**2)/3)

# 16 kure eritilip koni
u=18;t=T();a=kure(t,3,u);yaricap(t,(0,0),a,'3');x0=a+26
t.ek(ok(x0,0,38),(x0,-6),(x0+38,6))
cx=x0+38+26+a;koni(t,3,9.5,u,(cx,a));H=9.5*u*CF   # iki yaricap ayni olcekte; x bilerek 12 oraninda degil
t.ln((cx,a),(cx,a-H),Y,1.3,KES).nk((cx,a));yazi(t,(cx-9,a-H*.45),'x',14);yaricap(t,(cx,a),3*u,'3',1,-8)
ekle('Yarıçapı 3 cm olan metal küre eritilip taban yarıçapı 3 cm olan bir dik koni yapılıyor. Metal kaybı yoktur.',t,
 'Koninin yüksekliği x kaç cm’dir?',['4','6','9','12','18'],'D','4π · 3³ / 3 = π · 3² · x / 3 → x = 12',(4*PI*3**3/3)/(PI*9/3))

# 17 silo boyama (senaryo)
u=19;r,h=3,7;t=T();a=r*u;H=h*u*CF;b=a*K
t.yol(f'M{-a} {-H} L{-a} 0 A{a} {b} 0 0 0 {a} 0 L{a} {-H}Z','#e6eaee','none',0,'',1,(-a,0),(a,b))
t.yol(f'M{-a} {-H} A{a} {a} 0 0 1 {a} {-H}Z','#f2f4f6',Y,1.8,'',1,(-a,-H-a),(a,-H))
yarim(t,(0,0),a,b,False,GZ,1.2,KES);yarim(t,(0,0),a,b);t.ln((-a,0),(-a,-H)).ln((a,0),(a,-H))
yarim(t,(0,-H),a,b,False,GZ,1.2,KES);yarim(t,(0,-H),a,b)
yaricap(t,(0,-H),a,'3 m');boy(t,(a,0),(a,-H),'7 m',-14)
ekle('Silindir ve yarım küreden oluşan bir silonun taban dışındaki tüm dış yüzeyi boyanacaktır.',t,
 'Boyanacak alan kaç m²’dir?',['60π','69π','78π','87π','102π'],'A','2π · 3 · 7 + 2π · 3² = 42π + 18π = 60π',2*PI*3*7+2*PI*9,True)

# 18 kupten silindir
u=20;t,P=kutu(6,6,6,u,dol=False,w=1.6)
c0,c1=pr((0,0,0),u),pr((0,6,0),u);a=3*u;b=a*K
# silindirin elipsi ust yuze teget
t.yol(f'M{c0[0]-a} {c0[1]} L{c1[0]-a} {c1[1]} A{a} {b} 0 0 0 {c1[0]+a} {c1[1]} L{c0[0]+a} {c0[1]} A{a} {b} 0 0 1 {c0[0]-a} {c0[1]}Z','#d5dbe2','none',0,'',.6,(c0[0],c0[1]+b))
yarim(t,c0,a,b,False,GZ,1.2,KES);yarim(t,c0,a,b,True,GZ,1.4,KES)
t.ln((c0[0]-a,c0[1]),(c1[0]-a,c1[1]),Y,1.3,KES).ln((c0[0]+a,c0[1]),(c1[0]+a,c1[1]),Y,1.3,KES);elips(t,c1,a,b,'#d5dbe2',Y,1.5,.8)
dis(t,P[3],P[2],'6',KOY,11,12,.5,orta(P))
ekle('Ayrıtı 6 cm olan tahta küpten, hacmi en büyük olan dik silindir şekildeki gibi oyulup çıkarılıyor.',t,'Geriye kalan tahtanın hacmi kaç cm³’tür?',
 ['216 − 108π','216 − 54π','216 − 36π','216 − 27π','216 − 18π'],'B','Silindir: r = 3, h = 6 → 216 − π · 3² · 6 = 216 − 54π',216-PI*9*6)

# 19 akvaryum (senaryo)
u=11;t=T()
def tank(t,a,b,h,su,o):
    V,F=kutu3(a,b,su);cokyuz(t,V,F,u,o,w=1,fill=SU,op=.35,renk='#3b6fd1')
    V,F=kutu3(a,b,h);return cokyuz(t,V,F,u,o,dol=False)
P=tank(t,12,6,8,4,(0,0));G=orta(P);olculer(t,P,('12','6','8'));boy(t,P[3],ara(P[3],P[7],.5),'4',10)
ox=max(p[0] for p in P)+140
t.ek(ok(ox-108,-40,34),(ox-108,-46),(ox-74,-34))
Q=tank(t,8,6,12,6,(ox,0));olculer(t,Q,('8','6','12'));boy(t,Q[3],ara(Q[3],Q[7],6/12),'x',10)
ekle('Kapalı bir cam akvaryumda su yüksekliği 4 dm’dir. Akvaryum, ayrıtı 12 dm olan kenarı dik duracak biçimde çevriliyor (ölçüler dm).',t,
 'Yeni su yüksekliği x kaç dm’dir?',['3','4','4,5','5','6'],'E','Su hacmi değişmez: 12 · 6 · 4 = 8 · 6 · x → x = 6',12*6*4/(8*6),True)

# 20 koni eksen kesiti
u=17*6/9;t=T();Tp,L,R=koni(t,9,12,u);H=12*u*CF
t.cok([(-9*u,0),(9*u,0),Tp],'#aab4bf',Y,1.6,'',.55)
t.ln((0,0),(9*u,0),Y,1.4).nk((0,0));yazi(t,(4.5*u,-9),'9');
ekle('Taban yarıçapı 9 cm olan dik koninin tepesinden ve taban merkezinden geçen kesiti (boyalı üçgen) 108 cm²’dir.',t,'Koninin hacmi kaç cm³’tür?',
 ['162π','216π','243π','324π','432π'],'D','(18 · h) / 2 = 108 → h = 12 → V = π · 9² · 12 / 3 = 324π',PI*81*(2*108/18)/3)

# 21 karpuz dilimi (senaryo): ceyrek kure
u=9.5;t=T()
# tek dilim: kabuk altta, ortak cap (x ekseni) ustte, iki yarim daire yuzu 90 derece
AZ,EL=R_(65),R_(48)
def iz(x,y,z):
    return (u*(x*math.cos(AZ)-z*math.sin(AZ)),-u*(y*math.cos(EL)-math.sin(EL)*(x*math.sin(AZ)+z*math.cos(AZ))))
def dn(q,phi):
    a,f=R_(q),R_(phi);return (10*math.cos(a),-10*math.sin(a)*math.cos(f),10*math.sin(a)*math.sin(f))
def yol_(ps):return 'M'+' L'.join(f'{p[0]:.1f} {p[1]:.1f}' for p in ps)
def zarf(ps):
    "disbukey zarf"
    ps=sorted(set(ps));o=[]
    for dizi in(ps,ps[::-1]):
        h=[]
        for p in dizi:
            while len(h)>1 and (h[-1][0]-h[-2][0])*(p[1]-h[-2][1])-(h[-1][1]-h[-2][1])*(p[0]-h[-2][0])<=0:h.pop()
            h.append(p)
        o+=h[:-1]
    return o
kab=zarf([iz(*dn(q,f)) for q in range(0,181,3) for f in range(-45,46,3)])
t.yol(yol_(kab)+'Z','#aab4bf',Y,1.8,'',1,*kab)
for f,renk in((45,'#eef1f4'),(-45,'#d5dbe2')):
    yz_=[iz(*dn(q,f)) for q in range(0,181,3)];t.yol(yol_(yz_)+'Z',renk,Y,1.8,'',1,*yz_)
O=(0,0);r1,r2=dn(90,45),dn(90,-45);t.ln(O,iz(*r1),Y,1.4).ln(O,iz(*r2),Y,1.4).nk(O)
e1,e2=[c_*.2 for c_ in r1],[c_*.2 for c_ in r2];kose=iz(*[p+q for p,q in zip(e1,e2)])
t.ln(iz(*e1),kose,Y,1.1).ln(kose,iz(*e2),Y,1.1);yazi(t,iz(0,-4.9,0),'90°')
m_=ara(O,iz(*r1),.45);yazi(t,(m_[0]-22,m_[1]-13),'10 cm')
ekle('Küre biçimli, yarıçapı 10 cm olan bir karpuz merkezinden geçen kesimlerle 4 eş dilime ayrılıyor.',t,
 'Bir dilimin tüm yüzey alanı (kabuk ve kesik yüzler) kaç cm²’dir?',['100π','150π','200π','300π','400π'],'C','Kabuk 400π / 4 = 100π; kesik yüzler iki yarım daire = 100π → 200π',4*PI*100/4+2*PI*100/2,True)

# 22 koseleri kesilmis kup
u=20;V=[];
for i in range(3):
    for s1 in(-3,3):
        for s2 in(-3,3):
            p=[0,0,0];p[(i+1)%3]=s1;p[(i+2)%3]=s2;V.append((p[0],p[1]+3,p[2]))
def ix(p):return V.index((p[0],p[1]+3,p[2]))
F=[]
for i in range(3):
    for s in(-3,3):
        q=[]
        for dj,dk in((3,0),(0,3),(-3,0),(0,-3)):
            p=[0,0,0];p[i]=s;p[(i+1)%3]=dj;p[(i+2)%3]=dk;q.append(ix(p))
        F.append(q)
for sx in(-3,3):
    for sy in(-3,3):
        for sz in(-3,3):F.append([ix((0,sy,sz)),ix((sx,0,sz)),ix((sx,sy,0))])
t=T();Vk,Fk=kutu3(6,6,6);Pk=cokyuz(t,Vk,Fk,u,dol=False,w=.9,renk='#9a9a9a');cokyuz(t,V,F,u,w=1.8,op=.92)
dis(t,Pk[3],Pk[2],'6',KOY,11,12,.5,orta(Pk))
ekle('Ayrıtı 6 cm olan küpün her köşesinden, o köşedeki üç ayrıtın orta noktalarından geçen düzlemle birer parça kesiliyor.',t,'Kalan cismin hacmi kaç cm³’tür?',
 ['168','180','192','198','207'],'B','Her parça 3 · 3 · 3 / 6 = 9/2 → 216 − 8 · 9/2 = 180',216-8*(3*3*3/6))

# 23 tenis topu (senaryo)
u=9.5;t=T();a=3*u;b=a*K;H=18*u*CF*1.0
for k_ in range(3):
    c_=(0,-(3+6*k_)*u*CF);t.daire(c_,a*.98,'#d5dbe2',1.4);t.yol(f'M{-a*.98} {c_[1]} q{a} {a*.55} {1.96*a} 0','none',GZ,1.1,'',1)
silindir(t,3,18,u,dol=False);t.ln((0,-H),(a,-H),Y,1.4).nk((0,-H));yazi(t,(a+24,-H),'3 cm')
ekle('Üç tenis topu, silindir biçimli bir kutuya yan yüze, tabana, kapağa ve birbirine değecek biçimde yerleştirilmiştir.',t,
 'Kutunun içinde toplar dışında kalan hacim kaç cm³’tür?',['54π','63π','72π','81π','108π'],'A','h = 18 → π · 3² · 18 − 3 · 4π · 3³ / 3 = 162π − 108π = 54π',PI*9*18-3*4*PI*27/3,True)

# 24 piramidin tabana paralel kesiti
u=9.5;a,h=10,15;V=[(-5,0,-5),(5,0,-5),(5,0,5),(-5,0,5),(0,h,0)]
t=T();P=cokyuz(t,V,[[0,1,2,3],[0,1,4],[1,2,4],[2,3,4],[3,0,4]],u)
Q=[pr([V[i][0]*.4,h*.6,V[i][2]*.4],u) for i in range(4)];t.cok(Q,'#aab4bf',Y,1.4,'',.7)
O=pr((0,0,0),u);M=pr((0,h*.6,0),u);t.ln(P[4],O,Y,1.2,KES).nk(O).nk(M).nk(P[4])
X=max(p[0] for p in P)+22
for p in(P[4],M,O):t.ln((p[0]+4,p[1]),(X+5,p[1]),GZ,.7,'2 3')
t.ek(dim((X,P[4][1]),(X,M[1]),'',0),(X+5,P[4][1])).ek(dim((X,M[1]),(X,O[1]),'',0),(X+5,O[1]))
yazi(t,(X+17,(P[4][1]+M[1])/2),'6');yazi(t,(X+17,(M[1]+O[1])/2),'x',14)
eq(16/100,(6/h)**2)
ekle('Dik piramit tabana paralel bir düzlemle kesiliyor. Kesit alanı 16 cm², taban alanı 100 cm²’dir. Tepenin kesite uzaklığı 6 cm’dir.',t,
 'Kesitin tabana uzaklığı x kaç cm’dir?',['4','5','6','8','9'],'E','Uzunluk oranı √(16/100) = 2/5 → 6 / (6 + x) = 2/5 → x = 9',6/S(16/100)-6)

# 25 sera (senaryo): yatik yarim silindir
u=20;L_,r=10,2;t=T()
def yn_(x,q):return pr((x,r*math.sin(R_(q)),r*math.cos(R_(q))),u)
on=[yn_(L_/2,q) for q in range(0,181,6)];ar=[yn_(-L_/2,q) for q in range(0,181,6)]
def izg(q):return (yn_(-L_/2,q),yn_(L_/2,q))
# siluet: ekranda en ustteki dogurucu
qs=min(range(0,181),key=lambda q:yn_(0,q)[1])
t.yol(yol_([yn_(-L_/2,q) for q in range(qs,-1,-3)])+' L'+yol_([yn_(L_/2,q) for q in range(0,qs+1,3)])[1:]+'Z','#e6eaee','none',0,'',1)
t.yol(yol_(ar),'none',GZ,1.2,KES,1)
t.yol(yol_([yn_(-L_/2,q) for q in range(qs,181,3)]),'none',Y,1.8,'',1,*ar)
t.yol(yol_(on)+'Z','#d5dbe2',Y,1.8,'',1,*on)
t.ln(*izg(qs)).ln(*izg(0)).ln(izg(180)[0],izg(180)[1],GZ,1.2,KES).ln(ar[0],ar[-1],GZ,1.2,KES)
C_=pr((L_/2,0,0),u);tep=pr((L_/2,r,0),u);t.nk(C_).ln(C_,tep,Y,1.3,KES)
X=max(p[0] for p in on)+12
for p in(C_,tep):t.ln((p[0]+4,p[1]),(X+5,p[1]),GZ,.7,'2 3')
t.ek(dim((X,C_[1]),(X,tep[1]),'',0),(X+5,C_[1]));yazi(t,(X+19,(C_[1]+tep[1])/2),'2 m')
boy(t,yn_(-L_/2,0),yn_(L_/2,0),'10 m',-14)
ekle('Yarım silindir biçimli bir seranın üstü ve iki yarım daire ucu naylonla kaplanacaktır; zemin kaplanmayacaktır. (π = 3)',t,
 'Kaç m² naylon gerekir?',['48','60','66','72','84'],'D','π · 2 · 10 + π · 2² = 20π + 4π = 24π = 72',3*r*L_+3*r*r,True)

# 26 karinca (senaryo): yuzeyde en kisa yol
u=21;t,P=kutu(4,2,8,u)
t.nk(P[3],4).nk(P[5],4);yazi(t,(P[3][0]-13,P[3][1]+4),'K',13);yazi(t,(P[5][0]+13,P[5][1]-4),'L',13)
olculer(t,P,('4 dm','2 dm',''));dis(t,P[3],P[7],'8 dm',KOY,12,12,.5,orta(P))
eq(dist((-2,0,1),(2,8,-1))**2,84)
yol_en=min(S((4+2)**2+8**2),S((4+8)**2+2**2),S((2+8)**2+4**2));eq(yol_en,10)
ekle('Dikdörtgenler prizması biçimli bir kolonun K köşesindeki karınca, yalnız yan yüzeylerde yürüyerek L köşesine gidecektir.',t,
 'Karıncanın alacağı en kısa yol kaç dm’dir?',['2√21','10','12','8 + 2√5','14'],'B','İki komşu yüzü aç: √((4 + 2)² + 8²) = 10',yol_en,True)

# 27 koni yuvarlanmasi
u=11;t=T();l=13*u;SE=.45;CE=S(1-SE*SE);BT=R_(20);AL=math.atan2(5,12)
# masa duzlemi (x,z), y yukari; koni yan yuzeyi uzerinde yatiyor
def iz(p):return (u*p[0],u*(p[2]*SE-p[1]*CE))
dk_=(math.cos(BT),0,math.sin(BT));yn_=(-math.sin(BT),0,math.cos(BT))
nr=(-math.sin(AL)*dk_[0],math.cos(AL),-math.sin(AL)*dk_[2])
Mm=(12*math.cos(AL)*dk_[0],12*math.sin(AL),12*math.cos(AL)*dk_[2])
def cm(q):return tuple(Mm[i]+5*(math.cos(R_(q))*yn_[i]+math.sin(R_(q))*nr[i]) for i in range(3))
C_=cm(-90);eq(C_[1],0);eq(math.hypot(C_[0],C_[2]),13)     # degme noktasi yol cemberinde
t.yol(f'M{-l} 0 A{l} {l*SE} 0 1 0 {l} 0 A{l} {l*SE} 0 1 0 {-l} 0Z','none',GZ,1.3,KES,1,(-l,-l*SE),(l,l*SE))
taban=[iz(cm(q)) for q in range(0,360,4)];M_=iz(Mm)
kon=zarf(taban+[(0.0,0.0)])
t.yol(yol_(kon)+'Z','#e6eaee',Y,1.8,'',1,*kon);t.yol(yol_(taban)+'Z','#d5dbe2',Y,1.8,'',1,*taban)
ust_=iz(cm(90));t.ln((0,0),M_,Y,1.2,KES).ln(M_,ust_,Y,1.4).nk((0,0)).nk(M_).nk(iz(C_),3.2)
m_=ara((0,0),M_,.55);yazi(t,(m_[0]-3,m_[1]+11),'12');m_=ara(M_,ust_,.5);yazi(t,(m_[0]+9,m_[1]),'5');yazi(t,(-11,0),'T',13)
ekle('Taban yarıçapı 5 cm, yüksekliği 12 cm olan dik koni, masada T tepesi sabit kalacak biçimde kaymadan yuvarlanıyor.',t,
 'Koni başladığı yere ilk kez döndüğünde kendi ekseni etrafında kaç tur atmıştır?',['2','12/5','13/5','3','5'],'C','Ana doğru 13 → 2π · 13 / (2π · 5) = 13/5 tur',S(5**2+12**2)/5)

# 28 peynir dilimi (senaryo)
u=21;t=T();R=6*u;h=5*u*CF
def nok(q,y=0):
    p=pr((6*math.sin(R_(q)),y,6*math.cos(R_(q))),u);return p
alt=[nok(q) for q in range(-42,19,3)];ustk=[nok(q,5) for q in range(-42,19,3)]
O0,O1=pr((0,0,0),u),pr((0,5,0),u)
t.yol(yol_(ustk)+' '+' '.join(f'L{p[0]:.1f} {p[1]:.1f}' for p in alt[::-1])+'Z','#d5dbe2',Y,1.8,'',1,*alt,*ustk)
t.cok([O0,alt[-1],ustk[-1],O1],'#c3ccd5',Y,1.8)
t.yol(f'M{O1[0]} {O1[1]} L'+yol_(ustk)[1:]+'Z','#f2f4f6',Y,1.8,'',1,O1,*ustk)
t.ln(O0,O1,GZ,1.2,KES) if False else None
t.ln(O0,alt[0],GZ,1.2,KES)
t.ek(arc(O1,ustk[0],ustk[-1],22,CC) if False else '')
a0=ara(O1,ustk[0],22/dist(O1,ustk[0]));a1=ara(O1,ustk[-1],22/dist(O1,ustk[-1]))
t.yol(f'M{a0[0]} {a0[1]} Q{ara(a0,a1,.5)[0]} {ara(a0,a1,.5)[1]+8} {a1[0]} {a1[1]}','none',Y,1.3,'',1)
m=ara(O1,nok(-12,5),.55);yazi(t,m,'60°')
dis(t,O1,ustk[0],'6 cm',KOY,13,12,.5,orta(ustk));boy(t,alt[-1],ustk[-1],'5 cm',-14)
ekle('Yarıçapı 6 cm, yüksekliği 5 cm olan silindir biçimli peynirden, merkez açısı 60° olan bir dilim kesiliyor.',t,
 'Bu dilimin tüm yüzey alanı kaç cm²’dir?',['22π','16π + 60','22π + 30','22π + 60','30π + 60'],'D','Daire dilimleri 12π, eğri yüz 10π, iki dikdörtgen 60 → 22π + 60',
 2*PI*36/6+2*PI*6*5/6+2*6*5,True)

# 29 koni icinde silindir
u=11.5;t=T();Tp,L,R=koni(t,6,12,u,dol=False)
a=3*u;H=6*u*CF;b=a*K
t.yol(f'M{-a} {-H} L{-a} 0 A{a} {b} 0 0 0 {a} 0 L{a} {-H}Z','#d5dbe2','none',0,'',.8)
yarim(t,(0,0),a,b,False,GZ,1,KES);yarim(t,(0,0),a,b,True,GZ,1.3,KES);t.ln((-a,0),(-a,-H),Y,1.3).ln((a,0),(a,-H),Y,1.3);elips(t,(0,-H),a,a*K,'#e6eaee',Y,1.3,.9)
t.ln((0,0),(0,-12*u*CF),Y,1.2,KES).ln((0,0),(6*u,0),Y,1.2,KES).nk((0,0))
boy(t,(-6*u,0),(-6*u,-12*u*CF),'12',14);t.ek(dim((0,6*u*K+12),(6*u,6*u*K+12),'',0),(0,6*u*K+16),(6*u,6*u*K+8));yazi(t,(3*u,6*u*K+23),'6')
r_=6*12/(12+2*6);eq(r_,3);eq(12*(1-r_/6),2*r_)
ekle('Taban yarıçapı 6, yüksekliği 12 olan dik koninin içine, yüksekliği taban çapına eşit olan silindir şekildeki gibi yerleştirilmiştir.',t,
 'Silindirin hacmi kaç birimküptür?',['16π','27π','32π','48π','54π'],'E','Benzerlik: (12 − 2r) / 12 = r / 6 → r = 3 → V = π · 3² · 6 = 54π',PI*r_**2*2*r_)

# 30 dik ucgeni hipotenus etrafinda dondurme
u=26;t=T()
A,B=(0,0),(0,-5*u);C=(12/5*u,-16/5*u);eq(dist(A,C),4*u);eq(dist(B,C),3*u)
C2=(-C[0],C[1])
t.cok([A,C,B],'#d5dbe2',Y,2)
t.ln(A,C2,GZ,1.3,KES).ln(C2,B,GZ,1.3,KES)
yarim(t,(0,C[1]),C[0],C[0]*K,False,GZ,1.2,KES);yarim(t,(0,C[1]),C[0],C[0]*K,True,GZ,1.2,KES)
t.ln((0,22),(0,-5*u-22),Y,1.3,'8 3 2 3');yazi(t,(-10,-5*u-18),'d',13)
t.ek(da(C,A,B,9))
dis(t,A,C,'4',KOY,12,13,.45,(0,C[1]));dis(t,B,C,'3',KOY,12,13,.5,(0,C[1]))
ekle('Dik kenarları 3 ve 4 birim olan dik üçgen, hipotenüsünden geçen d doğrusu etrafında 360° döndürülüyor.',t,'Oluşan cismin hacmi kaç birimküptür?',
 ['48π/5','12π','16π','144π/5','30π'],'A','Hipotenüs 5, r = 3 · 4 / 5 = 12/5 → V = π · (12/5)² · 5 / 3 = 48π/5',PI*(12/5)**2*5/3)

# ---------- sayfa ----------
assert len(SORU)==30 and 9<=len(SENARYO)<=11,(len(SORU),SENARYO)
def olc(sorular):
    svgs=[z[1] for z in sorular]
    with tempfile.TemporaryDirectory() as t:
        json.dump(svgs,open(t+'/i.json','w'))
        env=dict(os.environ,NODE_PATH=os.environ.get('NODE_PATH','/opt/node-tools/node_modules'))
        r=subprocess.run(['node',os.path.join(D,'olc.js'),t+'/i.json'],env=env,capture_output=True,text=True,check=True)
    return json.loads(r.stdout)
BOYLAR={13:180,14:200}
for i,m in enumerate(olc(SORU)):
    x,y,w,h=m['kutu'];x,y,w,h=x-4,y-4,w+8,h+8
    k_=min(1,326/w,BOYLAR.get(i+1,165)/h)
    z=list(SORU[i]);z[1]=z[1].replace('class="sk" data-n="0"',f'viewBox="{x:.1f} {y:.1f} {w:.1f} {h:.1f}" width="{w*k_:.1f}" height="{h*k_:.1f}"');SORU[i]=tuple(z)
    if m['sorun'] and '-v' in sys.argv:print('soru',i+1,m['sorun'])
    if '-v' in sys.argv:print('soru',i+1,'w=%.0f h=%.0f k=%.2f'%(w,h,k_))
print(Counter(z[4] for z in SORU),''.join(z[4] for z in SORU),'senaryo',SENARYO)
KIRLAR=(28,30)
H=test_sayfa('Katı Cisimler','tyt-kati-cisimler-yeni-nesil-test',
 'Küp&nbsp;• Prizma&nbsp;• Silindir&nbsp;• Piramit&nbsp;• Koni&nbsp;• Küre',SORU,kir=KIRLAR)
p=H.split('<div class="siklar">')
for i in range(1,len(p)):
    uzun=max(len(o) for o in SORU[i-1][3])>6
    p[i]=('<div class="siklar" style="grid-template-columns:repeat(3,1fr)">' if uzun else '<div class="siklar">')+p[i]
H=p[0]+''.join(p[1:])
H=H.replace('</style></head>','.sik{white-space:nowrap}</style></head>')
open(os.path.join(D,'test.html'),'w',encoding='utf-8').write(H)
