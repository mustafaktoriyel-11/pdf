"""Şekil ağırlıklı YAZILI özetleri için çizim ve sayfa kütüphanesi (9. sınıf pilotundan çıkarıldı, 23 Aralık 2026).
Kullanım (kaynak/<klasor>/uret.py içinde):
    import os,sys; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(D,'..','yazili-akis'))
    from grafik import *
Renk dili: XR mavi = x, YR yeşil = y/f(x), CV turuncu = cevap/bilinmeyen, KR kırmızı = yanlış, MOR = ikinci nesne (hep kesikli).
SD(lo,hi,genişlik): sayı doğrusu -> .eksen(y,tikler,etiketler) .aralik(a,b,y,renk,sol_dolu,sag_dolu) .X(değer)
KD(x1,x2,y1,y2,birim): koordinat düzlemi -> .taban(ax,ay) .ciz(f,a,b,renk,kir=kırılma x'leri) .nk nokta .kes kesikli .yaz beyaz zeminli etiket .svg(içerik)
merkez(a,r): |x-a|<=r sayı doğrusu | aciT(A,B,C,u): açıları verilen ölçekli üçgen | yay, aciyaz, kenar, kose, kutuk
kutu(no,ad,şekil,kural,cümle,(soru,şekil,satır..),(soru,şekil,satır..),(yanlış şekil,yazı,doğru şekil,yazı))
oksema(A,B,oklar,W,H): ok şeması (oklar: (i,j[,renk])) | karo(x,y,yazılar,renkler): rakam kutucukları | usler(satırlar,seçim): asal çarpan tablosu (min=EBOB, max=EKOK)
kutup(c,r,açı): matematik yönünde nokta | cizgi, egri, cember, kesik | zen('log_{a} b^{n}'): SVG'de alt/üst simge, zenh: HTML'de | cubuklar(...): yaylı sütunlar (dizi)
yaz_sayfa(D,sinif_adi,qr_id,kutular,alt): konu-ozeti.html yazar; kutu sayısı ÇİFT olmalı (sayfada 2 kutu).
Tam örnek: ../9-sinif-2-yazili-yeni/uret.py (baştan sona okuma; gereken kutuyu grep ile bul)."""
import os,sys,math
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','geo-akis'))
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

# ---------- ok şeması, rakam kutucuğu, asal çarpan tablosu ----------
def oksema(A,B,oklar,W=200,H=150,x=0,y=0,adlar=('A','B'),vurgu=(),acik=(),z=14,rx=None):
    "vurgu: B'de görüntü olan sıra numaraları (turuncu halka); acik: B'de açıkta kalanlar (kırmızı kesikli halka)"
    rx=rx or W*.17;xa,xb=x+rx+2,x+W-rx-2;yy=lambda n,i:y+H*(i+1)/(n+1)
    o=''.join(f'<ellipse cx="{c:.1f}" cy="{y+H/2:.1f}" rx="{rx:.1f}" ry="{H/2:.1f}" fill="#f4f5ff" stroke="{r}" stroke-width="1.8"/>' for c,r in((xa,XR),(xb,YR)))
    for ok_ in oklar:
        i,j,c=(*ok_,K)[:3];o+=okuc((xa+z*.8,yy(len(A),i)),(xb-z*.95,yy(len(B),j)),c,2,8)
    for i,s in enumerate(A):o+=et(xa,yy(len(A),i),s,XR,z)
    for j,s in enumerate(B):
        if j in vurgu or j in acik:o+=f'<circle cx="{xb:.1f}" cy="{yy(len(B),j):.1f}" r="{z*.86:.1f}" fill="#fff" stroke="{CV if j in vurgu else KR}" stroke-width="1.8"'+('' if j in vurgu else ' stroke-dasharray="3 2"')+'/>'
        o+=et(xb,yy(len(B),j),s,YR,z)
    if adlar:o+=et(xa,y-11,adlar[0],XR,12)+et(xb,y-11,adlar[1],YR,12)
    return o
def karo(x,y,yazilar,renkler,b=30,z=16):
    "yan yana rakam kutucukları; renk None ise soluk"
    o=''
    for i,(s,c) in enumerate(zip(yazilar,renkler)):
        o+=rc(x+i*(b+3),y,b,b,'#fff' if not c else ({CV:'#fdeadb',XR:'#e3e8ff',YR:'#dff3e7',KR:'#fde3e3'}.get(c,'#f1e8fb')),c or '#c9cce0',4)+et(x+i*(b+3)+b/2,y+b/2,s,c or GRI,z)
    return o
UST=str.maketrans('0123456789','⁰¹²³⁴⁵⁶⁷⁸⁹')
def usler(sayilar,asallar,sec,W=222,h=25):
    "her sayının asal kuvvetleri; sec=min (EBOB) / max (EKOK) seçilen turuncu. (svg, sonuç)"
    o='';n=len(asallar);sx=(W-52)/n;tab=[]
    for v in sayilar:
        r=[]
        for p in asallar:
            k=0
            while v%p==0:v//=p;k+=1
            r.append(k)
        assert v==1;tab.append(r)
    son=1
    for j,p in enumerate(asallar):
        k=sec(r[j] for r in tab);son*=p**k;i0=next(i for i,r in enumerate(tab) if r[j]==k)
        for i,r in enumerate(tab):
            cx=52+sx*(j+.5);se=i==i0 and k>0
            if se:o+=rc(cx-17,i*h-11,34,22,'#fdeadb',CV,6)
            o+=et(cx,i*h,(str(p)+(str(r[j]).translate(UST) if r[j]>1 else '')) if r[j] else '–',CV if se else K if r[j] else GRI,14)
    for i,v in enumerate(sayilar):o+=et(20,i*h,f'{v}',XR,14)+et(44,i*h,'=',K,13)
    return svg(0,-14,W+4,h*(len(sayilar)-1)+28,o),son

# ---------- 12. sınıfta eklenenler ----------
import re as _re
def kutup(c,r,a):return (c[0]+r*math.cos(math.radians(a)),c[1]-r*math.sin(math.radians(a)))
def cizgi(pts,c,w=2.4,d=''):
    return '<polyline points="%s" fill="none" stroke="%s" stroke-width="%s" stroke-linejoin="round"%s/>'%(' '.join('%.1f,%.1f'%p for p in pts),c,w,f' stroke-dasharray="{d}"' if d else '')
def egri(f,a,b,X,Y,c,w=2.4,d='',n=90):return cizgi([(X(a+(b-a)*i/n),Y(f(a+(b-a)*i/n))) for i in range(n+1)],c,w,d)
def cember(c,r,k=K,w=1.8,f='none'):return f'<circle cx="{c[0]:.1f}" cy="{c[1]:.1f}" r="{r}" fill="{f}" stroke="{k}" stroke-width="{w}"/>'
def kesik(p,q,c=GRI,w=1.4,d='4 3'):return ln(p,q,c,w,d)
def zen(s,z=12):
    "SVG içinde _{alt} ve ^{üst}"
    o='';k=0
    for t in _re.split(r'([_^]\{[^}]*\})',s):
        if not t:continue
        h=z*.28 if t[:2]=='_{' else -z*.38 if t[:2]=='^{' else 0
        o+=f'<tspan dy="{h-k:.1f}"'+(f' font-size="{z*.74:.1f}">{t[2:-1]}' if h else f'>{t}')+'</tspan>';k=h
    return o
def zenh(s):return _re.sub(r'\^\{([^}]*)\}',r'<sup>\1</sup>',_re.sub(r'_\{([^}]*)\}',r'<sub>\1</sub>',s))
def yayok(p,q,yuk,s='',c=CV,z=11,w=1.8):
    "p'den q'ya yukarı kavisli ok, tepesinde yazı"
    m=((p[0]+q[0])/2,min(p[1],q[1])-yuk*2);a=math.atan2(q[1]-m[1],q[0]-m[0]);u=lambda t:(q[0]-7*math.cos(a+t),q[1]-7*math.sin(a+t))
    o=f'<path d="M{p[0]:.1f} {p[1]:.1f} Q{m[0]:.1f} {m[1]:.1f} {q[0]:.1f} {q[1]:.1f}" fill="none" stroke="{c}" stroke-width="{w}"/>'
    o+=f'<polygon points="{q[0]:.1f},{q[1]:.1f} {u(.45)[0]:.1f},{u(.45)[1]:.1f} {u(-.45)[0]:.1f},{u(-.45)[1]:.1f}" fill="{c}"/>'
    return o+(et(m[0],(p[1]+q[1])/4+m[1]/2-8,s,c,z) if s else '')
def cubuklar(v,x,y,w,ara_,k,c=YR,yazilar=None,z=11,f='#dff3e7',dash=''):
    "tabanı y olan sütunlar, boy=k*değer; (svg, tepe noktaları)"
    o='';T=[]
    for i,a in enumerate(v):
        X=x+i*(w+ara_);h=a*k
        o+=rc(X,y-h,w,h,f,c)+(et(X+w/2,y-h-8,(yazilar or [sayiyaz(b) for b in v])[i],c,z) if yazilar!=() else '');T.append((X+w/2,y-h))
    return o,T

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

def merkez(a,r,c=XR,W=222,etk=True,dolu=True):
    lo,hi=a-r-1,a+r+1;s=SD(lo,hi,W,12)
    o=s.eksen(0,(a-r,a,a+r),(a-r,a,a+r),12)+s.aralik(a-r,a+r,0,c,dolu,dolu,5)+nokta((s.X(a),0),K)
    o+=okuc((s.X(a),-17),(s.X(a-r),-17),CV,2)+okuc((s.X(a),-17),(s.X(a+r),-17),CV,2)
    o+=et(s.X(a-r/2),-31,sayiyaz(r),CV,12)+et(s.X(a+r/2),-31,sayiyaz(r),CV,12)
    return svg(0,-42,W+4,68,o)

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
def yaz_sayfa(D,sinif_adi,qr_id,kutular,alt,donem='1. Dönem 2. Yazılı',serit='<b>Önce şekle bak, sonra kuralı oku.</b> Örnekleri çözümü kapatıp kendin dene.'):
    "sinif_adi: '10. Sınıf Matematik'; qr_id: '10-sinif-matematik-1-donem-2-yazili'"
    assert len(kutular)%2==0,'kutu sayısı çift olmalı'
    g=''.join(f'<div class="sy{"" if i else " ilk"}">{kutular[2*i]}{kutular[2*i+1]}</div>' for i in range(len(kutular)//2))
    h=('<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8">'
      f'<meta name="ust-yazi" content="{sinif_adi} • Konu Özeti"><meta name="qr" content="https://pdf.mustafaktoriyel.com/k/{qr_id}/">'
      f'<link rel="stylesheet" href="../sablon.css"><title>{sinif_adi} {donem} – Konu Özeti</title><style>{CSS}</style></head><body>'
      f'<div class="baslik-kutusu"><img class="logo-tam" src="../logo-tam.png" alt="mustafaktoriyel"><div><h1>{sinif_adi}<br>{donem} – Konu Özeti</h1>'
      f'<div class="alt">{alt}</div></div></div><div class="serit">{serit}</div><div class="bolum">{donem.replace("i","İ").upper()} <span class="t">({sinif_adi})</span></div>{g}</body></html>')
    open(os.path.join(D,'konu-ozeti.html'),'w',encoding='utf-8').write(h)
