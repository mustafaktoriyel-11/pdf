"""AYT Çemberin Analitiği konu özeti üreticisi. Yeni düzen: sayfa başına bir konu. Kullanım: python3 uret.py  ->  konu-ozeti.html
Şekillerdeki her yazı, çizgi/çember/nokta/yazı çakışması hesaplanarak yerleştirilir; boş yer yoksa hata verir."""
import os,sys,math,re
from PIL import ImageFont
D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(D,'..','geo-akis'))
from sekil import *

S=math.sqrt;dist=math.dist
MAVI,TUR,YES='#2456c8',CC,CB
GRI,EKS='#6f665e','#8a8178'
def es(a,b):assert abs(a-b)<1e-9,(a,b);return True
def uz_dogru(p,A,B,C):return abs(A*p[0]+B*p[1]+C)/math.hypot(A,B)

_F={}
def gen(m,z,f):
    k=(z,f)
    if k not in _F:_F[k]=ImageFont.truetype(f'/usr/share/fonts/truetype/dejavu/DejaVu{"Serif" if f=="Serif" else "Sans"}-Bold.ttf',int(z*10))
    return _F[k].getlength(m)/10

def kes_dk(p,q,k):
    "dogru parcasi p-q, k=(x0,y0,x1,y1) dikdortgenine degiyor mu"
    t0,t1=0.,1.
    for i in (0,1):
        d=q[i]-p[i]
        if abs(d)<1e-12:
            if not k[i]<=p[i]<=k[i+2]:return False
        else:
            a,b=sorted(((k[i]-p[i])/d,(k[i+2]-p[i])/d));t0,t1=max(t0,a),min(t1,b)
    return t0<=t1

SC=[1]
def olcek(k):SC[0]=k
class Dz:
    def __init__(s,x0,x1,y0,y1,u,eksen=True,O=True):
        s.x0,s.x1,s.y0,s.y1,s.u=x0,x1,y0,y1,u*SC[0];s.o='';s.sg=[];s.cr=[];s.nks=[];s.et=[]
        if eksen:
            for a,b in (((x0,0),(x1,0)),((0,y0),(0,y1))):
                s.seg(a,b,EKS,1.3);s.ucu(a,b,EKS)
            s.t((x1,0),'x',EKS,11,(-2,11),'Serif');s.t((0,y1),'y',EKS,11,(10,2),'Serif')
            if O:s.t((0,0),'O',EKS,10.5,(-9,10),'Serif')
    def m(s,p):return (p[0]*s.u,-p[1]*s.u)
    def ic(s,p):assert s.x0-1e-9<=p[0]<=s.x1+1e-9 and s.y0-1e-9<=p[1]<=s.y1+1e-9,(p,s.x0,s.x1,s.y0,s.y1)
    def pl(s,a,b,c_,w,d=''):s.o+=ln(a,b,c_,w,d);s.sg.append((a,b,w))
    def seg(s,p,q,c_=KOY,w=2,d=''):s.ic(p);s.ic(q);s.pl(s.m(p),s.m(q),c_,w,d);return s
    def ucu(s,p,q,c_):
        a,b=s.m(p),s.m(q);L=dist(a,b);u=((b[0]-a[0])/L,(b[1]-a[1])/L)
        v=[(b[0]+5*u[0],b[1]+5*u[1]),(b[0]-3*u[0]-3.8*u[1],b[1]-3*u[1]+3.8*u[0]),(b[0]-3*u[0]+3.8*u[1],b[1]-3*u[1]-3.8*u[0])]
        s.o+=f'<polygon points="{" ".join("%.1f %.1f"%x for x in v)}" fill="{c_}"/>';s.sg+=[(v[0],v[1],2),(v[0],v[2],2),(v[1],v[2],2)]
    def nk(s,p,c_=KOY,r=3.8):
        s.ic(p);q=s.m(p);s.o+=f'<circle cx="{q[0]:.1f}" cy="{q[1]:.1f}" r="{r}" fill="{c_}"/>';s.nks.append((q,r));return s
    def cem(s,m,r,c_=TUR,w=2.6,d=''):
        s.ic((m[0]-r,m[1]-r));s.ic((m[0]+r,m[1]+r));q=s.m(m)
        s.o+=f'<circle cx="{q[0]:.1f}" cy="{q[1]:.1f}" r="{r*s.u:.1f}" fill="none" stroke="{c_}" stroke-width="{w}"{f" stroke-dasharray=\"{d}\"" if d else ""}/>';s.cr.append((q,r*s.u,w));return s
    def dik(s,p,a,b,k=9):
        p_,a_,b_=s.m(p),s.m(a),s.m(b)
        u=lambda q:((q[0]-p_[0])/dist(p_,q)*k,(q[1]-p_[1])/dist(p_,q)*k);A,B=u(a_),u(b_)
        assert abs(A[0]*B[0]+A[1]*B[1])<1e-6
        v=[(p_[0]+A[0],p_[1]+A[1]),(p_[0]+A[0]+B[0],p_[1]+A[1]+B[1]),(p_[0]+B[0],p_[1]+B[1])]
        s.pl(v[0],v[1],KOY,1.2);s.pl(v[1],v[2],KOY,1.2);return s
    def t(s,p,m,c_=KOY,z=12,pref=(0,-12),f='Sans'):
        "p noktasinin yanina yazi; pref: istenen piksel kaymasi (merkez)"
        s.et.append((s.m(p),m,c_,z,pref,f));return s
    def serbest(s,k,pay):
        k=(k[0]-pay,k[1]-pay,k[2]+pay,k[3]+pay)
        for a,b,w in s.sg:
            if kes_dk(a,b,(k[0]-w/2,k[1]-w/2,k[2]+w/2,k[3]+w/2)):return False
        for q,r,w in s.cr:
            yakin=math.hypot(max(k[0]-q[0],0,q[0]-k[2]),max(k[1]-q[1],0,q[1]-k[3]))
            uzak=max(dist(q,(x,y)) for x in(k[0],k[2]) for y in(k[1],k[3]))
            if yakin<=r+w/2 and uzak>=r-w/2:return False
        for q,r in s.nks:
            if math.hypot(max(k[0]-q[0],0,q[0]-k[2]),max(k[1]-q[1],0,q[1]-k[3]))<r:return False
        return True
    def svg(s,pay=16):
        kutular=[];out=''
        W=(s.x0*s.u-pay,-s.y1*s.u-pay,s.x1*s.u+pay,-s.y0*s.u+pay)
        for q,m,c_,z,pref,f in s.et:
            w=gen(m,z,f);h=z*.98
            adaylar=[pref]+sorted(((r*math.cos(a*math.pi/12),r*math.sin(a*math.pi/12)) for r in range(8,31,2) for a in range(24)),key=lambda d:dist(d,pref))
            for dx,dy in adaylar:
                cx,cy=q[0]+dx,q[1]+dy;k=(cx-w/2,cy-h/2,cx+w/2,cy+h/2)
                if k[0]<W[0] or k[1]<W[1] or k[2]>W[2] or k[3]>W[3]:continue
                if s.serbest(k,2.2) and all(k[2]+3<a[0] or a[2]+3<k[0] or k[3]+2<a[1] or a[3]+2<k[1] for a in kutular):break
            else:raise AssertionError('yazıya yer yok: '+m)
            if dist((dx,dy),pref)>9:print('kaydı',m,[round(v) for v in pref],'->',round(dx),round(dy))
            kutular.append(k);out+=tx(cx,cy,m,c_,z,f)
        x0=min([W[0]+pay-5]+[k[0]-2 for k in kutular]);y0=min([W[1]+pay-7]+[k[1]-2 for k in kutular])
        x1=max([W[2]-pay+7]+[k[2]+2 for k in kutular]);y1=max([W[3]-pay+5]+[k[3]+2 for k in kutular])
        return svg(round(x0,1),round(y0,1),round(x1-x0),round(y1-y0),s.o+out)

# ---------- yardimcilar ----------
def ust(f,b,o,n):return f'<div class="ust1"><div class="f">{f}</div><div class="k"><div class="b">{b}</div><div class="o">{o}</div><div class="n">{n}</div></div></div>'
def dizi(og,n):
    s=''.join(f'<div class="dz"><b class="dt">{t}</b>{f}<div class="df">{m}</div></div>' for t,f,m in og)
    return f'<div class="dizi">{s}</div><div class="dn">{n}</div>'
def H(t,s,y):return hu(t,s,f'<span>{y}</span>')
M_='#2456c8'
def mavi(x):return f'<span style="color:{M_}">{x}</span>'
def hata(a,fa,b,fb):return ht((fa,fb),a,b)

sys.path.insert(0,os.path.join(D,'..','ayt-analitik-geometri-konu-ozeti'));sys.dont_write_bytecode=True
from e_ortak import H1,ht,kutu,bitir
H=H1

# ========== 1. Cember denklemi ==========
olcek(0.88)
M,r=(3.6,3),2.9;P=(M[0]+r*.6,M[1]+r*.8);es(dist(P,M),r)
d=Dz(-.8,7.4,-.8,6.4,24).cem(M,r).seg(M,P,YES,2.4).seg((M[0],0),M,GRI,1.2,'4 3').seg((0,M[1]),M,GRI,1.2,'4 3').nk(M,TUR).nk(P,M_)
d.t(M,'M(a, b)',TUR,13,(8,13)).t(P,'P(x, y)',M_,13,(22,-10)).t(ara(M,P,.5),'r',YES,14,(-9,-6)).t((4,0),'a',KOY,13,(0,13)).t((0,3),'b',KOY,13,(-11,0))
f1=d.svg()
olcek(0.58)
M,r=(3,2),2;d=Dz(-.8,6,-1,5,26).cem(M,r).seg(M,(5,2),YES,2.2).nk(M,TUR)
d.t(M,'M',TUR,12,(-8,10)).t((4,2),'2',YES,12,(0,-10))
o11=d.svg()
M,A=(-2,1),(1,5);es(dist(M,A),5)
d=Dz(-8,5,-5,7,13).cem(M,5).seg(M,A,YES,2.2).nk(M,TUR).nk(A,M_)
d.t(M,'M',TUR,12,(-12,-2)).t(A,'A',M_,12,(13,-4))
o12=d.svg()
A,B=(-3,0),(3,0)
def h1(ok_):
    d=Dz(-4,4,-3.6,3.6,11,False);d.cem((0,0),3).seg(A,B,YES if ok_ else KIR,2.2).nk((0,0),TUR,2.8).nk(A).nk(B)
    d.t(A,'A',KOY,10.5,(-10,0),'Serif').t(B,'B',KOY,10.5,(10,0),'Serif')
    return d.svg(14)
es(dist(A,B)/2,3)
B1=kutu(1,'Çember Denklemi',ust(f1,'Merkeze uzaklığı r olan noktalar',mavi('(x − a)² + (y − b)² = r²'),'Merkez <b>O(0, 0)</b> ise<br><b>x² + y² = r²</b>'),
 H('Örnek 1: M(3, 2), r = 2<br>Denklemi?',o11,'(x − 3)² + (y − 2)² = 4')
 +H('Örnek 2: M(−2, 1) merkezli,<br>A(1, 5)’ten geçen?',o12,'r² = 3² + 4² = 25<br>(x + 2)² + (y − 1)² = 25')
 +hata('çap [AB]:<br>r = |AB|',h1(0),'çap [AB]:<br>r = |AB| / 2',h1(1)))

# ========== 2. Genel denklem ==========
olcek(0.56)
M,r=(3.8,3.3),3.1
d=Dz(-.8,7.6,-.8,6.8,33).cem(M,r).seg(M,(M[0]+r,M[1]),YES,2.4).nk(M,TUR)
d.t(M,'M(−D/2, −E/2)',TUR,11.5,(0,17)).t((M[0]+r/2,M[1]),'r',YES,14,(0,-11))
f2=d.svg()
olcek(0.66)
M=(3,-2);r=S(36+16+12)/2;es(r,4);es((0-3)**2+(0+2)**2-16,-3)
d=Dz(-2,8,-7,3,14).cem(M,4).nk(M,TUR).seg(M,(7,-2),YES,2.2)
d.t(M,'M',TUR,12,(-9,-9)).t((5,-2),'4',YES,12,(0,-10))
o21=d.svg()
M=(-1,4);es(1+16-17,0)
d=Dz(-6,4,-1,9,14.5)
for rr in(1.4,2.7,4):d.cem(M,rr,TUR,1.8,'' if rr==4 else '5 4')
d.nk(M,TUR)
o22=d.svg()
es(S((-8)**2)/4,2)
def h2(ok_):
    d=Dz(-1,9,-4.6,4.6,9.5);m,r=((2,0),2) if ok_ else ((4,0),4)
    d.cem(m,r,YES if ok_ else KIR,2.2).nk(m,YES if ok_ else KIR,3)
    d.t(m,str(m[0]),YES if ok_ else KIR,10.5,(0,-10))
    return d.svg(14)
B2=kutu(2,'Genel Denklem',ust(f2,'x² + y² + Dx + Ey + F = 0',mavi('M(−D/2, −E/2)<br>r = ½ · √(D² + E² − 4F)'),'Çember olması için <b>D² + E² − 4F &gt; 0</b><br>= 0 ise tek nokta, &lt; 0 ise boş küme'),
 H('Örnek 1: M ve r?<br>x² + y² − 6x + 4y − 3 = 0',o21,'M(3, −2)<br>r = ½ · √(36 + 16 + 12) = 4')
 +H('Örnek 2: Çember için k?<br>x² + y² + 2x − 8y + k = 0',o22,'4 + 64 − 4k &gt; 0<br>k &lt; 17')
 +hata('2x² + 2y² − 8x = 0<br>M(4, 0)',h2(0),'önce 2’ye böl:<br>M(2, 0)',h2(1)))

# ========== 3. Eksenler ==========
olcek(0.69)
def p3(mod):
    m,r=[((3.5,2.4),2.4),((2.4,3.3),2.4),((2.8,2.8),2.8)][mod]
    d=Dz(-.8,7,-.8,6.4,27,O=False).cem(m,r).nk(m,TUR)
    d.t(m,'M(a, b)',TUR,12,(6,-13))
    if mod!=1:
        T=(m[0],0);es(dist(m,T),r);d.seg(m,T,YES,2.2).nk(T,M_).t(ara(m,T,.5),'r',YES,13,(10,0))
    if mod!=0:
        T=(0,m[1]);es(dist(m,T),r);d.seg(m,T,YES,2.2).nk(T,M_).t(ara(m,T,.45),'r',YES,13,(0,-11))
    return d.svg()
top3=dizi([('x eksenine teğet',p3(0),mavi('r = |b|')),('y eksenine teğet',p3(1),mavi('r = |a|')),('İki eksene teğet',p3(2),mavi('r = |a| = |b|'))],
 'Eksenle kesişim: x ekseni için <b>y = 0</b>, y ekseni için <b>x = 0</b> yaz.')
olcek(0.73)
M=(4,3)
d=Dz(-1,8,-1,7,22).cem(M,3).seg(M,(4,0),YES,2.2).nk(M,TUR).nk((4,0),M_)
d.t(M,'M',TUR,12,(-9,-9))
o31=d.svg()
M=(5,3);A,B=(1,0),(9,0);es(dist(M,A),5);es(dist(M,B),5)
d=Dz(-1,11,-3,9,15).cem(M,5).seg(A,B,M_,4).nk(M,TUR).nk(A,M_).nk(B,M_)
d.t(M,'M',TUR,12,(-9,-9)).t(A,'1',M_,11.5,(9,12)).t(B,'9',M_,11.5,(-9,12))
o32=d.svg()
def h3(ok_):
    m=(3,2);d=Dz(-1,7,-1,6,13.5,O=False).cem(m,3,TUR,2.2).nk(m,TUR,3)
    T=(0,2);es(dist(m,T),3);d.seg(m,T if ok_ else (3,0),YES if ok_ else KIR,2.2)
    return d.svg(14)
B3=kutu(3,'Eksenler ve Çember',top3,
 H('Örnek 1: M(4, 3), x eksenine<br>teğet çember?',o31,'r = |3| = 3<br>(x − 4)² + (y − 3)² = 9')
 +H('Örnek 2: M(5, 3), r = 5<br>x ekseninde kiriş?',o32,'(x − 5)² + 9 = 25 → x = 1, 9<br>Uzunluk: 8')
 +hata('y eksenine teğet:<br>r = |b|',h3(0),'y eksenine teğet:<br>r = |a|',h3(1)))

# ========== 4. Nokta ve cember ==========
olcek(0.67)
M,r=(0,0),3;P=(7,0);Y_,U=(3,0),(-3,0);K=(-.8,-1.3);L=(r*math.cos(math.radians(65)),r*math.sin(math.radians(65)))
assert dist(K,M)<r<dist(P,M);es(dist(L,M),r)
d=Dz(-3.7,7.8,-3.5,3.7,32,False).cem(M,r).seg(U,P,GRI,1.6).nk(M,TUR).nk(P,M_).nk(Y_,YES).nk(U,YES).nk(K).nk(L)
d.t(M,'M',TUR,13,(0,-12)).t(P,'P',M_,13,(6,-12)).t(Y_,'Y',YES,13,(11,-12)).t(U,'U',YES,13,(-12,-10)).t(K,'K',KOY,13,(11,7)).t(L,'L',KOY,13,(7,-11))
d.seg(M,(r*math.cos(math.radians(-55)),r*math.sin(math.radians(-55))),TUR,1.6,'5 3').t((r*.5*math.cos(math.radians(-55)),r*.5*math.sin(math.radians(-55))),'r',TUR,13,(11,-3))
f4=d.svg()
olcek(0.74)
M,A=(1,2),(4,5);assert (3**2+3**2)<25
d=Dz(-5,7,-4,8,14).cem(M,5).nk(M,TUR).nk(A,M_).seg(M,A,GRI,1.3,'4 3')
d.t(M,'M',TUR,12,(-9,-9)).t(A,'A(4, 5)',M_,11,(-4,-13))
o41=d.svg()
P=(3,4);es(dist(P,(0,0)),5);Y_,U=(1.2,1.6),(-1.2,-1.6);es(dist(P,Y_),3);es(dist(P,U),7)
d=Dz(-2.8,4.6,-2.8,4.8,23,O=False).cem((0,0),2).seg(U,P,GRI,1.6).nk((0,0),TUR,3).nk(Y_,YES).nk(U,YES).nk(P,M_)
d.t(P,'P(3, 4)',M_,11,(-27,-5)).t(Y_,'Y',YES,12,(12,5)).t(U,'U',YES,12,(-11,6))
o42=d.svg()
def h4(ok_):
    d=Dz(-3.4,3.4,-3.4,3.4,13,False).cem((0,0),3,TUR,2.2).nk((0,0),TUR,3).nk((1.4,0),M_)
    d.seg((1.4,0),(3,0),YES,2.4) if ok_ else d.seg((0,0),(1.4,0),KIR,2.4)
    d.t((0,0),'M',TUR,10.5,(-2,-11)).t((1.4,0),'P',M_,10.5,(0,-11))
    return d.svg(8)
B4=kutu(4,'Nokta ve Çember',ust(f4,'PM ile r’yi karşılaştır',mavi('PM &lt; r : içinde (K)<br>PM = r : üzerinde (L)<br>PM &gt; r : dışında (P)'),'En yakın uzaklık: <b>PY = |PM − r|</b><br>En uzak uzaklık: <b>PU = PM + r</b>'),
 H('Örnek 1: A nerede?<br>(x − 1)² + (y − 2)² = 25',o41,'3² + 3² = 18 &lt; 25<br>A içeride')
 +H('Örnek 2: En yakın, en uzak?<br>x² + y² = 4, P(3, 4)',o42,'PO = 5, r = 2<br>PY = 3, PU = 7')
 +hata('P içerideyse<br>en yakın: PM − r',h4(0),'P içerideyse<br>en yakın: r − PM',h4(1)))

# ========== 5. Dogru ve cember ==========
olcek(0.62)
def p5(h):
    m,r=(0,0),2.4;d=Dz(-3.3,3.3,-3.8,2.8,31,False).cem(m,r).seg((-3.2,-h),(3.2,-h),M_,2.4).seg(m,(0,-h),YES,2.2).dik((0,-h),m,(3,-h)).nk(m,TUR)
    d.t(m,'M',TUR,13,(0,-12)).t((0,-h/2),'d',YES,13,(-11,0))
    if h<r:
        x=S(r*r-h*h);d.nk((x,-h)).nk((-x,-h))
    elif h==r:d.nk((0,-h))
    th=math.radians(40);q=(r*math.cos(th),r*math.sin(th));d.seg(m,q,TUR,1.6,'5 3').t(ara(m,q,.55),'r',TUR,13,(-4,-11))
    return d.svg()
top5=dizi([('d &lt; r : iki nokta',p5(1.2),mavi('Δ &gt; 0')),('d = r : teğet',p5(2.4),mavi('Δ = 0')),('d &gt; r : kesmez',p5(3.4),mavi('Δ &lt; 0'))],
 'Merkezin Ax + By + C = 0 doğrusuna uzaklığı: <b>d = |Aa + Bb + C| / √(A² + B²)</b><br>Δ: ortak çözümde çıkan ikinci dereceden denklemin diskriminantı')
olcek(0.69)
es(uz_dogru((0,0),3,4,-20),4)
g=lambda x:(20-3*x)/4
d=Dz(-4,8,-4,7,15).cem((0,0),3).seg((-2.6,g(-2.6)),(7.6,g(7.6)),M_,2.4).seg((0,0),(2.4,3.2),YES,2.2).dik((2.4,3.2),(0,0),(6,g(6))).nk((0,0),TUR,3)
es(3*2.4+4*3.2,20);d.t((1.2,1.6),'4',YES,12,(-10,-2))
o51=d.svg()
es(uz_dogru((0,0),1,-1,4),S(8));es(uz_dogru((0,0),1,-1,-4),S(8))
d=Dz(-5.6,5.6,-5.6,5.6,16).cem((0,0),S(8)).seg((-5.4,-1.4),(1.4,5.4),M_,2.4).seg((-1.4,-5.4),(5.4,1.4),M_,2.4).nk((-2,2),M_).nk((2,-2),M_)
d.t((0,4),'4',M_,11.5,(10,-2)).t((0,-4),'−4',M_,11.5,(-13,2))
o52=d.svg()
def h5(ok_):
    m=(2.6,1.6);d=Dz(-1,6,-1,5,14.5,O=False);d.cem(m,1.6,TUR,2.2).seg((-.8,4),(5.8,4),M_,2.2).nk(m,TUR,3)
    a=(m[0],m[1]) if ok_ else (0,0);b=(m[0],4) if ok_ else (0,4)
    d.seg(a,b,YES if ok_ else KIR,3).t(ara(a,b,.5),'d',YES if ok_ else KIR,11.5,(9,0))
    return d.svg(14)
B5=kutu(5,'Doğru ve Çember',top5,
 H('Örnek 1: Durum?<br>x² + y² = 9, 3x + 4y − 20 = 0',o51,'d = |−20| / 5 = 4 &gt; 3<br>Kesmez')
 +H('Örnek 2: y = x + k teğet ise k?<br>x² + y² = 8',o52,'|k| / √2 = 2√2<br>k = 4 ya da k = −4')
 +hata('d orijinden<br>ölçülür',h5(0),'d merkezden<br>ölçülür',h5(1)))

# ========== 6. Teget ve normal ==========
olcek(0.57)
M,r=(0,0),3;th=math.radians(60);n=(math.cos(th),math.sin(th));v=(n[1],-n[0])
T=(r*n[0],r*n[1]);nok=lambda t:(T[0]+v[0]*t,T[1]+v[1]*t);P=nok(4.6);es(dist(M,P)**2,r*r+dist(P,T)**2);es((T[1]-M[1])/(T[0]-M[0])*((P[1]-T[1])/(P[0]-T[0])),-1)
N0,N1=(-.45*T[0],-.45*T[1]),(1.65*T[0],1.65*T[1])
d=Dz(-3.6,6.2,-3.5,5,31,False).cem(M,r).seg(nok(-2.4),nok(5.2),M_,2.4).seg(N0,N1,YES,2.4).seg(M,P,GRI,1.4,'5 3').dik(T,M,P).nk(M,TUR).nk(T).nk(P,M_)
d.t(M,'M',TUR,13,(-13,-2)).t(T,'T',KOY,13,(1,-17)).t(P,'P',M_,13,(6,-12)).t(N1,'normal',YES,12,(30,2)).t(nok(-2.4),'teğet',M_,12,(-4,-13)).t(ara(M,T,.5),'r',TUR,13,(-11,-5))
f6=d.svg()
olcek(0.71)
M,T=(1,2),(4,6);es(dist(M,T),5);es(3*4+4*6-36,0);es(uz_dogru(M,3,4,-36),5)
g=lambda x:(36-3*x)/4
d=Dz(-5,10,-4,10,12).cem(M,5).seg((0,g(0)),(9.6,g(9.6)),M_,2.4).seg(M,T,YES,2.2).dik(T,M,(8,g(8))).nk(M,TUR).nk(T)
d.t(M,'M',TUR,12,(-10,8)).t(T,'T(4, 6)',KOY,11,(16,-13))
o61=d.svg()
M,P,r=(1,1),(6,1),3;T=(1+9/5,1+12/5);es(dist(M,T),3);es(dist(P,T),4);es((T[0]-M[0])*(P[0]-T[0])+(T[1]-M[1])*(P[1]-T[1]),0)
d=Dz(-3,7.6,-3,5.4,19).cem(M,r).seg(M,P,GRI,1.3,'4 3').seg(M,T,TUR,2.2).seg(T,P,M_,2.6).dik(T,M,P).nk(M,TUR).nk(P,M_).nk(T)
d.t(M,'M',TUR,12,(-9,8)).t(P,'P(6, 1)',M_,11,(4,14)).t(T,'T',KOY,12,(0,-13)).t(ara(M,T,.55),'3',TUR,12,(-10,-3))
o62=d.svg()
def h6(ok_):
    d=Dz(-3,4.4,-1.2,4.6,16,False);m,T=(0,0),(1.5,2);es(dist(m,T),2.5)
    d.seg(m,T,YES,2.4).nk(m,TUR,3).nk(T)
    if ok_:d.seg((-1.1,3.95),(4.1,.05),M_,2.4).dik(T,m,(4.1,.05))
    else:d.seg((.2,.267),(3,4),KIR,2.4)
    d.t(m,'M',TUR,10.5,(-10,0)).t(T,'T',KOY,10.5,(10,-6))
    return d.svg(10)
B6=kutu(6,'Teğet ve Normal',ust(f6,'Teğet, yarıçapa T’de diktir',mavi('m<sub>teğet</sub> · m<sub>MT</sub> = −1'),'<b>Normal:</b> T’de teğete dik doğru; merkezden geçer.<br>Dış noktadan teğet uzunluğu:<br><b>|PT| = √(PM² − r²)</b>'),
 H('Örnek 1: T’deki teğet?<br>(x − 1)² + (y − 2)² = 25',o61,'m<sub>MT</sub> = 4/3 → m = −3/4<br>3x + 4y − 36 = 0')
 +H('Örnek 2: |PT| = ?  P(6, 1)<br>(x − 1)² + (y − 1)² = 9',o62,'PM = 5, r = 3<br>|PT| = √(25 − 9) = 4')
 +hata('teğetin eğimi<br>m<sub>MT</sub>',h6(0),'teğetin eğimi<br>−1 / m<sub>MT</sub>',h6(1)))

# ========== 7. Kiris ==========
olcek(0.66)
M,r=(0,0),3.2;h=1.8;x=S(r*r-h*h);A,B,H_=(-x,-h),(x,-h),(0,-h);es(dist(A,M),r)
d=Dz(-3.7,3.7,-3.6,3.6,34,False).cem(M,r).seg(A,B,M_,3).seg(M,H_,YES,2.4).seg(M,B,TUR,2.2).dik(H_,M,B).nk(M,TUR).nk(A).nk(B).nk(H_)
d.t(M,'M',TUR,13,(0,-12)).t(A,'A',KOY,13,(-13,6)).t(B,'B',KOY,13,(13,6)).t(H_,'H',KOY,13,(0,14)).t((0,-h/2),'d',YES,14,(-11,0)).t(ara(M,B,.5),'r',TUR,14,(5,-11))
f7=d.svg()
olcek(0.77)
M=(2,1);es(uz_dogru(M,3,4,5),3);H_=(.2,-1.4);A,B=(H_[0]-3.2,H_[1]+2.4),(H_[0]+3.2,H_[1]-2.4);es(dist(A,M),5);es(dist(B,M),5)
d=Dz(-4,8,-5,7,14).cem(M,5).seg(A,B,M_,3).seg(M,H_,YES,2.2).dik(H_,M,B).nk(M,TUR).nk(A).nk(B)
d.t(M,'M',TUR,12,(-9,-9)).t(A,'A',KOY,11.5,(-11,-5)).t(B,'B',KOY,11.5,(7,11)).t(ara(M,H_,.5),'3',YES,12,(-9,-7))
o71=d.svg()
P=(2,1);A,B=(2-2/S(5),1+4/S(5)),(2+2/S(5),1-4/S(5));es(dist(A,(0,0)),3);es(dist(B,(0,0)),3);es(dist(A,B),4);es(2*A[0]+A[1],5);es(2*B[0]+B[1],5)
d=Dz(-3.8,4.2,-3.8,4.2,23,O=False).cem((0,0),3).seg((0,0),P,GRI,1.6,'4 3').seg(A,B,M_,3).dik(P,(0,0),A,8).nk((0,0),TUR,3).nk(P).nk(A,M_).nk(B,M_)
d.t((0,0),'O',TUR,12,(-9,-9)).t(P,'P',KOY,12,(10,-5)).t(A,'A',KOY,11.5,(7,-11)).t(B,'B',KOY,11.5,(10,9))
o72=d.svg()
def h7(ok_):
    d=Dz(-3.3,3.3,-3.3,3.3,13,False);x=S(9-2.25);A,B,H_=(-x,-1.5),(x,-1.5),(0,-1.5)
    d.cem((0,0),3,TUR,2.2).seg((0,0),H_,GRI,1.3,'4 3').seg((0,0),B,GRI,1.3,'4 3').nk((0,0),TUR,3)
    d.seg(A if ok_ else H_,B,YES if ok_ else KIR,3.4).nk(H_,KOY,3)
    return d.svg(8)
B7=kutu(7,'Kiriş Uzunluğu',ust(f7,'Merkezden inen dikme kirişi ortalar',mavi('|AB| = 2 · √(r² − d²)'),'H orta nokta ise <b>MH ⟂ AB</b><br>İçteki P’den geçen en kısa kiriş <b>MP’ye diktir</b>.'),
 H('Örnek 1: |AB| = ?  3x + 4y + 5 = 0<br>(x − 2)² + (y − 1)² = 25',o71,'d = |6 + 4 + 5| / 5 = 3<br>|AB| = 2 · √(25 − 9) = 8')
 +H('Örnek 2: P(2, 1)’den geçen<br>en kısa kiriş? (x² + y² = 9)',o72,'OP² = 5<br>|AB| = 2 · √(9 − 5) = 4')
 +hata('|AB| =<br>√(r² − d²)',h7(0),'|AB| =<br>2 · √(r² − d²)',h7(1)))

# ---------- yeni duzen: kural, neden, sen dene, sik hata ----------
# cevap denetimi
assert dist((-1,2),(5,10))==10 and ((-1+5)/2,(2+10)/2)==(2,6)
es(S(4+1+4),3);es(S(9+4-(-12)),5);es((2-1)**2+(1-1)**2,1);es((2-5)**2+(1-5)**2,25)
es((8-4)**2+9,25);es(dist((6,8),(0,0))+3,13);assert len([k for k in range(-20,21) if 4+k*k<13])==5
es(uz_dogru((1,2),3,4,4),3);es(uz_dogru((1,0),3,-4,12),3);assert len([k for k in range(-50,51) if abs(k)/5<2])==19
es(3*5+2,17);es((5-2)**2+(2-1)**2,10);es((2-1)*3+(5-2)*(-1),0);es(S(100-36),8);es(S(100-64),6);es(2*S(25-10),2*S(15))

E=[
('Çember, düzlemde bir <b>merkeze</b> eşit uzaklıktaki noktaların kümesidir; bu uzaklık <b>yarıçaptır</b>.',
 'Denklem, P ile M arasındaki uzaklık formülünün karesi alınmış hâlidir: |PM| = r.',
 [('Merkezi orijin, yarıçapı 5 olan çemberin denklemi nedir?','x² + y² = 25'),('(x − 2)² + (y + 1)² = 49 çemberinin yarıçapı kaçtır?','7'),
  ('Bir çapının uçları A(−1, 2) ve B(5, 10) olan çemberin denklemi nedir?','(x − 2)² + (y − 6)² = 25')],
 [('Çapı [AB] olan çemberde r nedir?','Yarıçap çapın yarısıdır.','|AB|','|AB| / 2')]),
('Parantezleri açılmış denklemden <b>merkez ve yarıçapı</b> katsayılardan okursun.',
 'Denklemi x ve y için tam kareye tamamlarsan (x + D/2)² + (y + E/2)² = (D² + E² − 4F) / 4 olur.',
 [('x² + y² − 4x + 2y − 4 = 0 çemberinin yarıçapı kaçtır?','3'),('x² + y² + 8x − 6y = 0 çemberinin merkezi nedir?','(−4, 3)'),
  ('x² + y² − 6x + 4y + k = 0 çemberinin yarıçapı 5 ise k kaçtır?','−12')],
 [('2x² + 2y² − 8x = 0 çemberinin merkezi?','x² ve y²’nin katsayısı 1 olmalı: önce 2’ye böl.','(4, 0)','(2, 0)'),
  ('(x + 3)² + (y − 2)² = 16 çemberinin merkezi?','Parantezdeki işaretler değişir.','(3, −2)','(−3, 2)'),
  ('x² + y² + 4x − 6y = 0 çemberinin merkezi?','Merkez (−D/2, −E/2): yarıya böl, işaret değiştir.','(4, −6)','(−2, 3)'),
  ('(x − 1)² + y² = 9 çemberinin yarıçapı?','Sağ taraf r²’dir.','9','3')]),
('Eksene <b>teğet</b> çemberde merkezin o eksene uzaklığı yarıçapa eşittir.',
 'Teğet noktasına giden yarıçap eksene diktir; merkezden x eksenine dik uzaklık |b|, y eksenine |a|’dır.',
 [('M(−2, 5) merkezli, x eksenine teğet çemberin yarıçapı kaçtır?','5'),('(x − 3)² + (y − 4)² = 25 çemberinin y ekseninden ayırdığı kiriş kaç birimdir?','8'),
  ('İki eksene teğet ve A(2, 1)’den geçen çemberlerin yarıçapları toplamı kaçtır?','6')],
 [('M(a, b) merkezli çember y eksenine teğetse r?','y eksenine uzaklığı apsis verir.','|b|','|a|')]),
('Bir noktanın yerini anlamak için <b>merkeze uzaklığını</b> yarıçapla karşılaştır.',
 'Merkez, nokta ve çember üzerindeki en yakın nokta aynı doğrudadır; bu yüzden yarıçap uzaklıktan çıkarılır veya eklenir.',
 [('P(1, 1) noktası x² + y² = 4 çemberinin neresindedir?','içinde'),('P(6, 8) noktasının x² + y² = 9 çemberine en uzak uzaklığı kaçtır?','13'),
  ('P(2, k), x² + y² = 13 çemberinin iç bölgesindeyse k kaç farklı tam sayı olabilir?','5')],
 [('P içerideyse çembere en yakın uzaklık?','Uzaklık negatif olamaz; büyük olan r’dir.','PM − r','r − PM')]),
('Doğrunun çemberi kaç noktada kestiğini <b>merkezin doğruya uzaklığı</b> belirler.',
 'Merkezden doğruya en kısa yol d’dir. Bu bile r’den uzunsa doğrunun hiçbir noktası çembere ulaşamaz.',
 [('x = 5 doğrusunun x² + y² = 25 çemberine göre durumu nedir?','teğet'),('(x − 1)² + (y − 2)² = 9 merkezinin 3x + 4y + 4 = 0 doğrusuna uzaklığı kaçtır?','3'),
  ('3x + 4y + k = 0 doğrusu x² + y² = 4 çemberini iki noktada kesiyorsa k kaç farklı tam sayı olabilir?','19')],
 [('d uzaklığı nereden ölçülür?','Formülde orijin değil, çemberin merkezi yazılır.','orijinden','merkezden')]),
('<b>Teğet</b> çembere bir noktada dokunur ve o noktadaki yarıçapa diktir.',
 'Teğet üzerindeki diğer noktalar çemberin dışındadır; merkeze en yakın nokta T olduğundan MT dikmedir.',
 [('x² + y² = 25 çemberine T(3, 4) noktasında çizilen teğetin denklemi nedir?','3x + 4y = 25'),('Yarıçapı 6 olan çemberin merkezine 10 birim uzaktaki noktadan çizilen teğet parçası kaç birimdir?','8'),
  ('(x − 2)² + (y − 1)² = 10 çemberine T(5, 2)’de çizilen teğet y eksenini hangi ordinatta keser?','17')],
 [('Teğetin eğimi nedir?','Teğet MT’ye diktir.','m<sub>MT</sub>','−1 / m<sub>MT</sub>'),
  ('r = 5, PM = 13 ise |PT|?','PMT dik üçgendir; çıkarma değil Pisagor yapılır.','8','12')]),
('<b>Kiriş</b>, çemberin iki noktasını birleştirir; merkezden inilen dikme onu iki eş parçaya böler.',
 'MAB ikizkenar üçgendir (MA = MB = r), tabana inen yükseklik tabanı ortalar; sonrası Pisagor’dur.',
 [('r = 5 ve merkezin kirişe uzaklığı 3 ise kiriş kaç birimdir?','8'),('r = 10 ve kiriş 16 birim ise merkezin kirişe uzaklığı kaçtır?','6'),
  ('x² + y² = 25 çemberinde P(3, 1)’den geçen en kısa kiriş kaç birimdir?','2√15')],
 [('Kiriş uzunluğu hangisi?','√(r² − d²) yarım kiriştir.','√(r²−d²)','2√(r²−d²)')]),
]
# ---------- sen dene sekilleri ----------
SK={}
olcek(1)
d=Dz(-5,5,-5,5,9,False).cem((0,0),4).seg((-2.4,-3.2),(2.4,3.2),M_,2.4).nk((0,0),TUR,3).nk((-2.4,-3.2),M_).nk((2.4,3.2),M_)
d.t((-2.4,-3.2),'A(−1, 2)',M_,10,(-27,4)).t((2.4,3.2),'B(5, 10)',M_,10,(27,-4));SK[1,3]=d.svg(8)
d=Dz(-2,9,-1.6,10,8).cem((3,4),5).seg((0,0),(0,8),M_,3).nk((3,4),TUR).nk((0,0),M_).nk((0,8),M_)
d.t((3,4),'M(3, 4)',TUR,10,(6,-10)).t((0,4),'?',M_,13,(-9,-6));SK[3,2]=d.svg(8)
d=Dz(-6,12,-6,10,7.5,O=False).cem((0,0),3).seg((-1.8,-2.4),(6,8),GRI,1.4,'4 3').nk((0,0),TUR,3).nk((6,8),M_).nk((-1.8,-2.4),YES)
d.t((6,8),'P(6, 8)',M_,10,(26,0)).t((2.6,3.5),'?',YES,13,(10,4));SK[4,2]=d.svg(8)
d=Dz(-6,6,-3,3.6,15).cem((0,0),2).seg((-1.2,2.9),(2.9,-.175),M_,2.2).nk((0,0),TUR,3)
SK[5,3]=d.svg(8)
d=Dz(-3.6,11,-3.6,3.6,11,False).cem((0,0),3).seg((0,0),(5,0),GRI,1.4,'4 3').seg((0,0),(1.8,2.4),TUR,2).seg((1.8,2.4),(5,0),M_,2.6).dik((1.8,2.4),(0,0),(5,0),7).nk((0,0),TUR,3).nk((5,0),M_).nk((1.8,2.4))
d.t((2.5,0),'10',GRI,10.5,(0,10)).t((.9,1.2),'6',TUR,11,(-9,-3)).t((3.4,1.2),'?',M_,13,(8,-7)).t((5,0),'P',M_,11,(10,0));SK[6,2]=d.svg(10)
d=Dz(-6,6,-6,6,7.6,False).cem((0,0),5).seg((-4,-3),(4,-3),M_,2.6).seg((0,0),(0,-3),YES,2).seg((0,0),(4,-3),TUR,2).dik((0,-3),(0,0),(4,-3),6).nk((0,0),TUR,3).nk((-4,-3)).nk((4,-3))
d.t((0,-1.5),'3',YES,11,(-9,0)).t((2,-1.5),'5',TUR,11,(6,-8)).t((0,-3),'?',M_,13,(-14,11));SK[7,1]=d.svg(8)
bitir(D,'ayt-cemberin-analitigi-konu-ozeti','Çemberin Analitiği',
 ['Çember denklemi','Genel denklem','Eksenler','Nokta ve çember','Doğru ve çember','Teğet ve normal','Kiriş'],[B1,B2,B3,B4,B5,B6,B7],E,sekiller=SK)
