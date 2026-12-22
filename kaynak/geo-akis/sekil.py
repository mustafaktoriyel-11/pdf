"""Şekil ağırlıklı geometri özeti ve testi için çizim kütüphanesi (Üçgende Benzerlik'ten çıkarıldı, 23 Aralık 2026).
Kullanım: sys.path'e kaynak/geo-akis ekle, `from sekil import *`. Tam örnekler: ornek-benzerlik/.
Koordinat: x sağa, y AŞAĞI; taban y=0, şekil eksi y'de. Üçgen hep [A,B,C] = [tepe, sol alt, sağ alt].
Renk kuralı: A=mavi 3 yay, B=yeşil 2 yay, C=turuncu 1 yay; kenar, KARŞISINDAKİ açının renginde.
tri(ab,ac,bc,ölçek,x,y,rot,ayna) ölçekli üçgen | ciz(T,'ABC',[bc,ac,ab etiketleri],aci=(1,1,1)) | lb(p,q,yazı,renk,±uzaklık) kenar etiketi
dim(p,q,yazı,±uzaklık) ölçü çizgisi: soldan sağa çizilende eksi = alta; aşağıdan yukarı çizilende artı = sola | dm(p,q,yazı,kaydırma,uzaklık) eğik
par paralel oku | da dik açı | ara(p,q,t) ara nokta | rc dikdörtgen | cok çokgen | insan(x,boy,renk) | agc(x,boy) ağaç | kel/kc kelebek
Sayfa: ozet_sayfa(...), test_sayfa(...)."""
import math
CA,CB,CC='#1e3fd8','#12894f','#e8640c'
KIR='#d02a2a'
KOY='#222'
COL=[CA,CB,CC]
def tri(ab,ac,bc,u,x0,y0,rot=0,ayna=False):
    "sol-alt kutu kosesi (x0,y0)"
    x=(ab*ab+bc*bc-ac*ac)/(2*bc);h=math.sqrt(ab*ab-x*x)
    P=[(x,-h),(0,0),(bc,0)]
    if ayna:P=[(-a,b) for a,b in P]
    r=math.radians(rot);P=[((a*math.cos(r)-b*math.sin(r))*u,(a*math.sin(r)+b*math.cos(r))*u) for a,b in P]
    mx=min(p[0] for p in P);my=max(p[1] for p in P)
    return [(p[0]-mx+x0,p[1]-my+y0) for p in P]
def cen(T):return (sum(p[0] for p in T)/3,sum(p[1] for p in T)/3)
def tx(x,y,s,c=KOY,z=11,f='Sans',a='middle'):
    return f'<text x="{x:.1f}" y="{y+z*.36:.1f}" text-anchor="{a}" fill="{c}" font-size="{z}" font-weight="700" font-family="\'DejaVu {f}\'">{s}</text>'
def ln(p,q,c,w=3,d=''):
    return f'<line x1="{p[0]:.1f}" y1="{p[1]:.1f}" x2="{q[0]:.1f}" y2="{q[1]:.1f}" stroke="{c}" stroke-width="{w}" stroke-linecap="round"{f" stroke-dasharray=\"{d}\"" if d else ""}/>'
def arc(v,p,q,r,c):
    a=math.atan2(p[1]-v[1],p[0]-v[0]);b=math.atan2(q[1]-v[1],q[0]-v[0])
    s=1 if (b-a+math.pi)%(2*math.pi)-math.pi>0 else 0
    n={CC:1,CB:2,CA:3}[c];o=''
    f=lambda k:[(v[0]+k*math.cos(t),v[1]+k*math.sin(t)) for t in (a,b)]
    P,Q=f(r)
    o+=f'<path d="M{v[0]:.1f} {v[1]:.1f} L{P[0]:.1f} {P[1]:.1f} A{r} {r} 0 0 {s} {Q[0]:.1f} {Q[1]:.1f} Z" fill="{c}" fill-opacity=".2"/>'
    for i in range(n):
        k=r-3.4*i;P,Q=f(k);o+=f'<path d="M{P[0]:.1f} {P[1]:.1f} A{k} {k} 0 0 {s} {Q[0]:.1f} {Q[1]:.1f}" fill="none" stroke="{c}" stroke-width="1.5"/>'
    return o
def ciz(T,ad='',et=(None,)*3,aci=(1,1,1),kr=None,r=17,w=3,dol=None,z=11):
    "et: BC, AC, AB etiketleri; kr: BC,AC,AB renkleri"
    kr=kr or COL;G=cen(T);o=''
    if dol:o+=f'<polygon points="{" ".join("%.1f %.1f"%p for p in T)}" fill="{dol}"/>'
    for i in range(3):
        if aci[i]:o+=arc(T[i],T[(i+1)%3],T[(i+2)%3],r,COL[i])
    for i in range(3):o+=ln(T[(i+1)%3],T[(i+2)%3],kr[i],w)
    for i,s in enumerate(ad):
        dx,dy=T[i][0]-G[0],T[i][1]-G[1];L=math.hypot(dx,dy);o+=tx(T[i][0]+dx/L*11,T[i][1]+dy/L*11,s,KOY,11.5,'Serif')
    for i in range(3):
        if et[i]:
            p,q=T[(i+1)%3],T[(i+2)%3];mx,my=(p[0]+q[0])/2,(p[1]+q[1])/2
            nx,ny=p[1]-q[1],q[0]-p[0];L=math.hypot(nx,ny);nx/=L;ny/=L
            if nx*(mx-G[0])+ny*(my-G[1])<0:nx,ny=-nx,-ny
            d=10.5+4.5*abs(nx)*(len(et[i])>1)+(z-11)*.8;o+=tx(mx+nx*d,my+ny*d+.5,et[i],COL[i] if kr is COL else kr[i],z)
    return o
def svg(x,y,w,h,ic):return f'<svg style="max-width:100%" viewBox="{x} {y} {w} {h}" width="{w}" height="{h}" xmlns="http://www.w3.org/2000/svg">{ic}</svg>'
def ok(x,y,L):return ln((x,y),(x+L-6,y),'#b85a1c',2.4)+f'<polygon points="{x+L} {y} {x+L-9} {y-5} {x+L-9} {y+5}" fill="#b85a1c"/>'
c=lambda s,k:f'<span style="color:{COL[k]}">{s}</span>'
fr=lambda a,b:f'<span class="frac"><span>{a}</span><span>{b}</span></span>'
YOK,VAR=f'<b style="color:{KIR}">✗</b>',f'<b style="color:{CB}">✓</b>'
gri='#b9b9b9'
ht=lambda h,a,b:f'<div class="h hata"><b class="et">Sık hata</b><div class="s">{h[0]}<div>{YOK} {a}</div></div><div class="s">{h[1]}<div>{VAR} {b}</div></div></div>'
hu=lambda t,s,y,e='':f'<div class="h {e}"><b class="et">{t}</b>{s}<div class="y">{y}</div></div>'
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
OK=' &nbsp;→&nbsp; '
ES='&nbsp;=&nbsp;'
def acili(b_,c_,der,u,x,y,**k):return tri(b_,c_,math.sqrt(b_*b_+c_*c_-2*b_*c_*math.cos(math.radians(der))),u,x,y,**k)
def acik(T,s):
    G=cen(T);dx,dy=T[0][0]-G[0],T[0][1]-G[1];L=math.hypot(dx,dy);return tx(T[0][0]+dx/L*13,T[0][1]+dy/L*13,s,CA,11.5)
def ucg(T,t,l,w=3,renk=(CC,CB,CA)):
    A,B,C=T;D,E=bol(T,t);return ln(A,B,renk[0],w)+ln(A,C,renk[1],w)+ln(B,C,renk[2],w)+ln(D,E,renk[2],w)+par(D,E,.3,renk[2])+par(B,C,.3,renk[2])+ko(A,'A',0,-12)+ko(B,'B',-11,3)+ko(C,'C',11,3)+ko(D,'D',-12,-2)+ko(E,'E',12,-2)+l(A,B,C,D,E)
def kel(ca,cb,ab,k,u,cx,cy):
    P=tri(ca,cb,ab,u,0,0);A,B=[(cx+p[0]-P[0][0],cy-(p[1]-P[0][1])) for p in P[1:]];f=lambda p:(cx-(p[0]-cx)*k,cy-(p[1]-cy)*k)
    return (cx,cy),A,B,f(B),f(A)
def kc(X,et,aci=(1,1,1),kr=COL,ad=1,r=15,z=11,w=3,pr=1):
    Cc,A,B,D,E=X;o=ciz([Cc,A,B],'',et[0],aci,kr,r,w,z=z)+ciz([Cc,E,D],'',et[1],aci,kr,r+3,w,z=z)
    if ad:o+=ko(A,'A',-11,-2)+ko(B,'B',11,-2)+ko(D,'D',-11,3)+ko(E,'E',11,3)+ko(Cc,'C',17,0)
    if pr:o+=par(A,B,.64,kr[0])+par(D,E,.64,kr[0])
    return o
def dose(T):
    A,B,C=T;D,E=bol(T,.5);F=ara(B,C,.5);return ''.join(f'<polygon points="{" ".join("%.1f %.1f"%p for p in t)}" fill="{r}" stroke="{KOY}" stroke-width="1.6" stroke-linejoin="round"/>' for t,r in(((A,D,E),'#fde0c2'),((D,B,F),'#fde0c2'),((E,F,C),'#fde0c2'),((D,E,F),'#f9c08a')))
def yuk(b_,h,x,u,off):return [(x+off*b_*u,-h*u),(x,0),(x+b_*u,0)]
def tz(t,s,y,d):return f'<div class="h tz"><b class="et">{t}</b>{s}<div class="z"><div>{YOK} {y}</div><div>{VAR} {d}</div></div></div>'
def cen_(p,q):
    M=ara(p,q,.5);dx,dy=q[0]-p[0],q[1]-p[1];L=math.hypot(dx,dy);return ln((M[0]-dy/L*5,M[1]+dx/L*5),(M[0]+dy/L*5,M[1]-dx/L*5),KOY,1.8)
GR='#6f665e'
Y='#333'
def dim(p,q,s,d=0,z=11.5):
    "p-q olcu cizgisi; yazi normal yonunde d uzakta (d>0: p->q yonunun solu)"
    dx,dy=q[0]-p[0],q[1]-p[1];L=math.hypot(dx,dy);nx,ny=dy/L,-dx/L
    o=ln(p,q,GR,1.2)
    for m_ in(p,q):o+=ln((m_[0]-nx*4,m_[1]-ny*4),(m_[0]+nx*4,m_[1]+ny*4),GR,1.2)
    return o+tx((p[0]+q[0])/2+nx*d,(p[1]+q[1])/2+ny*d,s,KOY,z)
def rc(x,y,w,h,f,k='',rx=0):return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{f}" rx="{rx}"{f" stroke=\"{k}\" stroke-width=\"1.2\"" if k else ""}/>'
def insan(x,h,renk,yon=1):
    k=h/40;p=lambda a,b:(x+a*k*yon,-b*k)
    o=ln(p(-1,16),p(-4,1),'#2b3a67',4*k)+ln(p(1,16),p(4,1),'#2b3a67',4*k)
    o+=f'<path d="M{p(-5,30)[0]:.1f} {p(0,30)[1]:.1f} Q{x:.1f} {p(0,33)[1]:.1f} {p(5,30)[0]:.1f} {p(0,30)[1]:.1f} L{p(4,15)[0]:.1f} {p(0,15)[1]:.1f} L{p(-4,15)[0]:.1f} {p(0,15)[1]:.1f} Z" fill="{renk}"/>'
    return o+f'<circle cx="{x:.1f}" cy="{-35*k:.1f}" r="{5*k:.1f}" fill="#e2b08c"/>'
def da(p,a,b,r=7):
    u=lambda q:((q[0]-p[0])/math.dist(p,q)*r,(q[1]-p[1])/math.dist(p,q)*r);A,B=u(a),u(b)
    return f'<polyline points="{p[0]+A[0]:.1f} {p[1]+A[1]:.1f} {p[0]+A[0]+B[0]:.1f} {p[1]+A[1]+B[1]:.1f} {p[0]+B[0]:.1f} {p[1]+B[1]:.1f}" fill="none" stroke="{Y}" stroke-width="1.2"/>'
def soru(n,p,s,q,opt):return f'<div class="soru"><span class="no">{n}</span><p>{p}</p>{s}<p>{q}</p><div class="siklar">'+''.join(f'<div class="sik"><b>{h})</b> {o}</div>' for h,o in zip('ABCDE',opt))+'</div></div>'
TU,AH,YS='#d2752f','#a86a30','#1FA463'
def cok(ps,f='none',k=Y,w=2.2,dash=''):return f'<polygon points="{" ".join("%.1f %.1f"%p for p in ps)}" fill="{f}" stroke="{k}" stroke-width="{w}" stroke-linejoin="round"{f" stroke-dasharray=\"{dash}\"" if dash else ""}/>'
def yer(a,b,y=0):return ln((a,y),(b,y),'#8a8178',2)
def nk(*ps):return ''.join(f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="3" fill="{Y}"/>' for p in ps)
def of(p,q,d):
    L=math.dist(p,q);nx,ny=(q[1]-p[1])/L*d,-(q[0]-p[0])/L*d;return (p[0]+nx,p[1]+ny),(q[0]+nx,q[1]+ny)
def dm(p,q,s,o,d):a,b=of(p,q,o);return dim(a,b,s,d)
def agc(x,h):return rc(x-3,-h*.3,6,h*.3,'#8a5a33')+''.join(cok([(x,-h*(1-p)),(x-w,-h*(1-q)),(x+w,-h*(1-q))],YS,'#127a45',.8) for p,q,w in((0,.42,11),(.2,.62,15),(.42,.8,19)))
CSS_OZET='\n.kutu+.kutu{margin-top:11px}.kutu>.ic{padding:0;font-size:12px}svg{display:block;margin:0 auto}\n.ust1{display:flex;align-items:center;padding:8px 14px 8px 10px;gap:12px}.ust1 .f{flex:none}.ust1 .k{flex:1;text-align:center}\n.k .b{line-height:22px;font-size:17px;font-weight:700;color:var(--lacivert);margin-bottom:8px}.k .o{font-size:15px;font-weight:700;white-space:nowrap}.k .n{font-size:11.5px;line-height:16px;margin-top:10px}\n.uc{display:grid;grid-template-columns:226px 226px minmax(0,1fr);border-top:1px solid var(--kenar)}.h{padding:6px 4px 8px;text-align:center;display:flex;flex-direction:column}.h+.h{border-left:1px solid var(--kenar)}\n.h svg{margin:auto}.h .et{color:var(--mavi);font-size:11px;text-align:left;padding-left:6px}.h .y{font-size:12.5px;font-weight:700;white-space:nowrap;min-height:34px;display:flex;align-items:center;justify-content:center}\n.hata{background:#fff5f5}.hata .et{color:#d02a2a}.hata .s{display:flex;align-items:center;gap:4px;font-size:11px;line-height:15px;text-align:left;flex:1}.hata svg{margin:0;flex:none}\n.hata .s{font-size:10.5px!important;gap:2px!important}body>.serit,body>.bolum,.baslik-kutusu,.kutu{margin-right:2px}.gn .bk .ust1{padding-top:28px;padding-bottom:28px}.gn .bk .h{padding-top:13px;padding-bottom:22px}.gn .hata .s+.s{margin-top:8px}.sy{break-before:page}.bk .ust1{padding:14px 16px 12px 12px}.bk .h{padding:8px 4px 11px}.bk .h .y{min-height:44px;font-size:12px}.bk .h .et{margin-bottom:5px}\n.uc.iki{grid-template-columns:1fr 1fr;border-top:0}.uc.iki .h:nth-child(3){border-left:0}.uc.iki .h:nth-child(n+3){border-top:1px solid var(--kenar)}\n.tz .z{display:grid;grid-template-columns:auto auto;justify-content:center;gap:18px;align-items:center;margin-top:8px;font-size:11.8px;line-height:16px;text-align:left}.tz .z .frac{font-weight:700}'
CSS_TEST='.soru{margin:0;padding-bottom:14px}.soru p{margin:0 0 4px}.siklar{margin-top:4px;gap:3px 0;grid-template-columns:repeat(5,1fr)}.soru svg{display:block;margin:4px auto 6px}.anahtar{width:calc(100% - 2px)!important}body>.serit,body>.bolum,.baslik-kutusu{margin-right:2px}'
def _bas(konu,pid,css,baslik,alt):
    return (f'<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8"><meta name="ust-yazi" content="TYT Geometri • {konu}"><meta name="qr" content="https://pdf.mustafaktoriyel.com/k/{pid}/">'
     f'<meta name="tema" content="turuncu"><link rel="stylesheet" href="../sablon.css"><link rel="stylesheet" href="../geometri.css"><title>{baslik}</title><style>{css}</style></head><body>'
     f'<div class="baslik-kutusu"><img class="logo-tam" src="../logo-tam.png" alt="mustafaktoriyel"><div><h1>TYT Geometri<br>{baslik}</h1><div class="alt">{alt}</div></div></div>')
def ozet_sayfa(konu,pid,alt,serit,sayfalar):
    """sayfalar: [[kutu,kutu],[kutu,kutu],...]; kutular kutu(no,ad,ustu(...),hu(...)+hu(...)+ht(...)) ile. 1. sayfaya başlık yüzünden ~345px'lik iki kutu sığar."""
    g=''.join(f'<div class="sy">{"".join(s)}</div>' if i else ''.join(s).replace('kutu bk','kutu') for i,s in enumerate(sayfalar))
    return _bas(konu,pid,CSS_OZET,konu+' – Konu Özeti',alt)+f'<div class="serit">{serit}</div><div class="bolum">{konu.replace("i","İ").upper()} <span class="t">(TYT Geometri)</span></div>{g}</body></html>'
def test_sayfa(konu,pid,alt,sorular,kir=()):
    """sorular: [(metin,svg,soru,[5 şık],'harf','kısa çözüm')]; kir: önünde sütun kırılacak soru numaraları."""
    s=''.join(('<div style="break-after:column"></div>' if i in kir else '')+soru(i,*z[:4]) for i,z in enumerate(sorular,1));n=len(sorular)
    tb='<table class="anahtar">'+''.join('<tr>'+''.join(f'<th>{i+j+1}</th>' for j in range(10))+'</tr><tr>'+''.join(f'<td>{sorular[i+j][4]}</td>' for j in range(10))+'</tr>' for i in range(0,n,10))+'</table>'
    cz=''.join(f'<div class="cozum"><b>{i}.</b> {z[5]}</div>' for i,z in enumerate(sorular,1))
    return (_bas(konu,pid,CSS_TEST,konu+' – Yeni Nesil Test',alt)+'<div class="bilgi"><span class="a">Adı Soyadı:</span><span class="b">Sınıf:</span><span class="c">No:</span><span class="d">Süre: 50 dk</span></div>'
     f'<div class="serit">Bu test <b>{n} sorudan</b> oluşmaktadır. Her sorunun yalnızca bir doğru cevabı vardır. Önce <b>{konu} Konu Özetini</b> gözden geçirmen önerilir.</div>'
     f'<div class="bolum">{konu.replace("i","İ").upper()} <span class="t">(Sorular 1–{n})</span></div><div class="sorular">{s}</div><div style="break-before:page"></div><div class="bolum">CEVAP ANAHTARI</div>{tb}<div class="bolum">KISA ÇÖZÜMLER</div><div class="cozumler">{cz}</div></body></html>')
