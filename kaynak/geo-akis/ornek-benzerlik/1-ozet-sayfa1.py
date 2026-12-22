import os as _os;_K=_os.environ.get('MF_KOK') or _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)),'../../..'))+'/'
import math,re,os
R=_K+'kaynak/'
src=open(R+'tyt-ucgende-alan-konu-ozeti/konu-ozeti.html',encoding='utf-8').read()
CA,CB,CC='#1e3fd8','#12894f','#e8640c'; KIR='#d02a2a'; KOY='#222'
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
# 1 ust
K=tri(4,5,6,17,18,0);G=tri(8,10,12,17,172,0)
f1=svg(0,-134,400,158,ciz(K,'ABC',['6','5','4'],z=13)+ciz(G,'DEF',['12','10','8'],r=25,w=3.6,z=13))
# o1 : 6,7,8 -> 9,10.5,12
a=tri(6,7,8,7.9,17,0);b=tri(9,10.5,12,7.9,115,0)
o1=svg(0,-90,228,114,ciz(a,'ABC',['8',None,'6'],r=13)+ciz(b,'DEF',['x',None,'9'],r=16))
# o2 : AB4 AC6 BC5 -> 8 12 10 donmus
a=tri(4,6,5,10.5,16,-6);b=tri(8,12,10,10.5,96,-6,rot=180)
o2=svg(0,-108,228,128,ciz(a,'ABC',[None,'6','4'],r=12)+ciz(b,'DEF',[None,'12','x'],r=17))
# hata1
gri='#b9b9b9'
def cift(dog):
    s=tri(4,6,5,10,4,0);t=tri(4,6,5,15,68,0,ayna=True)
    k1=[gri,gri,CC if dog else KIR]; k2=[gri,gri,CC] if dog else [gri,KIR,gri]
    return svg(0,-64,150,68,ciz(s,kr=k1,r=15,w=3,aci=(0,0,1))+ciz(t,kr=k2,r=19,w=3,aci=(0,0,1)))
h1=(cift(False),cift(True))
# 2 ust
K=tri(4,5,6,11,17,0);G=tri(8,10,12,11,124,0)
G2=tri(8,10,12,11,318,0);k2=[G2[0]]+[tuple((G2[0][i]+p[i])/2 for i in(0,1)) for p in G2[1:]]
kk=[KOY]*3
f2=svg(0,-96,456,118,ciz(K,'ABC',aci=(0,1,1),kr=kk,r=15,w=2.4,dol='#fde0c2')+ciz(G,'DEF',aci=(0,1,1),kr=kk,r=19,w=2.4)+ok(276,-42,34)
 +ciz(k2,'',aci=(0,0,0),kr=kk,w=2.4,dol='#fde0c2')+ciz(G2,'',aci=(0,1,1),kr=kk,r=19,w=2.4)+ciz(k2,'',aci=(0,1,1),kr=kk,r=14,w=2.4))
# agac 1m=9.4
m=9.4
def g(x,H,S,l1,l2,ag):
    A,B,C=(x,-H*m),(x,0),(x+S*m,0);o=''
    if ag:
        o+=f'<rect x="{x-3}" y="{-H*m*.3:.1f}" width="6" height="{H*m*.3:.1f}" fill="#8a5a33"/>'
        for p,q,w in((0,.42,11),(.2,.62,15),(.42,.8,19)):o+=f'<polygon points="{x} {-H*m*(1-p):.1f} {x-w} {-H*m*(1-q):.1f} {x+w} {-H*m*(1-q):.1f}" fill="#1FA463" stroke="#127a45" stroke-width=".8" stroke-linejoin="round"/>'
    o+=arc(C,A,B,19 if ag else 12,CC)+ln(A,C,'#e0a100',1.8,'4 4')+ln(B,C,CA,3)
    if not ag:o+=ln(A,B,CC,3)
    q=x+3 if ag else x+1.5
    o+=f'<polyline points="{q} -8 {q+6.5} -8 {q+6.5} -1.5" fill="none" stroke="#555" stroke-width="1.2"/>'
    if ag:
        for p_,q_ in(((x-24,0),(x-24,-H*m)),((x-27,0),(x-21,0)),((x-27,-H*m),(x-21,-H*m))):o+=ln(p_,q_,CC,1.6)
    return o+tx(x-(33 if ag else 16),-H*m/2,l1,CC)+tx(x+S*m/2,12,l2,CA)
o3=svg(0,-82,225,104,g(34,2,3,'2 m','3 m',0)+g(102,8,12,'x','12 m',1))
# AED ~ ABC
def ic(u,x0,w=3,r=15):
    T=tri(8,9,10,u,x0,0);A,B,C=T
    D=tuple(A[i]+(B[i]-A[i])*4.5/8 for i in(0,1));E=tuple(A[i]+(C[i]-A[i])*4/9 for i in(0,1));return A,B,C,D,E
A,B,C,D,E=ic(10.8,66);assert abs(math.dist(D,E)/10.8-5)<1e-9
o4=svg(0,-98,225,120,arc(A,B,C,13,CA)+arc(B,A,C,16,CB)+arc(E,A,D,13,CB)+ln(A,C,KOY,2.6)+ln(A,B,KOY,2.6)+ln(B,C,CA,3)+ln(D,E,CA,3)+ln(A,E,CC,3.6)
 +tx(A[0],A[1]-10,'A',z=11.5,f='Serif')+tx(B[0]-10,3,'B',z=11.5,f='Serif')+tx(C[0]+10,3,'C',z=11.5,f='Serif')+tx(D[0]-10,D[1]-1,'D',z=11.5,f='Serif')+tx(E[0]+10,E[1]-1,'E',z=11.5,f='Serif')
 +tx((A[0]+E[0])/2+12,(A[1]+E[1])/2-4,'4',CC)+tx((D[0]+E[0])/2+3,(D[1]+E[1])/2+12,'x',CA)+tx((B[0]+C[0])/2,12,'10',CA)
 +f'<path d="M{A[0]-32:.1f} {A[1]:.1f} L{B[0]-32:.1f} {B[1]:.1f}" stroke="{CC}" stroke-width="1" fill="none"/>'+f'<rect x="{(A[0]+B[0])/2-39:.1f}" y="{(A[1]+B[1])/2-8:.1f}" width="13" height="15" fill="#fff"/>'+tx((A[0]+B[0])/2-32,(A[1]+B[1])/2,'8',CC))
# hata2: solda paralel sanma, sagda cikar-cevir
u=8.4;A,B,C,D,E=ic(u,30)
P=tuple(A[i]+(C[i]-A[i])*4.5/8 for i in(0,1))
s=ln(A,B,gri,2.8)+ln(A,C,gri,2.8)+ln(B,C,KIR,3.2)+ln(D,P,KIR,2.8,'4 5')+ln(D,E,KOY,2.6)
t1=tri(4,4.5,5,u,4,0);t2=tri(8,9,10,u,60,0)
h2=(svg(0,-64,150,68,s),svg(0,-64,150,68,ciz(t1,aci=(0,1,0),kr=[CA,gri,CC],r=14,w=3)+ciz(t2,aci=(0,1,0),kr=[CA,gri,CC],r=17,w=3)))
ht=lambda h,a,b:f'<div class="h hata"><b class="et">Sık hata</b><div class="s">{h[0]}<div>{YOK} {a}</div></div><div class="s">{h[1]}<div>{VAR} {b}</div></div></div>'
hu=lambda t,s,y,e='':f'<div class="h {e}"><b class="et">{t}</b>{s}<div class="y">{y}</div></div>'
H=f'''<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8"><meta name="ust-yazi" content="TYT Geometri • Üçgende Benzerlik"><meta name="qr" content="https://pdf.mustafaktoriyel.com/k/tyt-ucgende-benzerlik-konu-ozeti/">
<meta name="tema" content="turuncu"><link rel="stylesheet" href="../sablon.css"><link rel="stylesheet" href="../geometri.css"><title>Üçgende Benzerlik – Konu Özeti</title><style>
.kutu+.kutu{{margin-top:11px}}.kutu>.ic{{padding:0;font-size:12px}}svg{{display:block;margin:0 auto}}
.ust1{{display:flex;align-items:center;padding:8px 14px 8px 10px;gap:12px}}.ust1 .f{{flex:none}}.ust1 .k{{flex:1;text-align:center}}
.k .b{{line-height:22px;font-size:17px;font-weight:700;color:var(--lacivert);margin-bottom:8px}}.k .o{{font-size:15px;font-weight:700;white-space:nowrap}}.k .n{{font-size:11.5px;line-height:16px;margin-top:10px}}
.uc{{display:grid;grid-template-columns:226px 226px minmax(0,1fr);border-top:1px solid var(--kenar)}}.h{{padding:6px 4px 8px;text-align:center;display:flex;flex-direction:column}}.h+.h{{border-left:1px solid var(--kenar)}}
.h svg{{margin:auto}}.h .et{{color:var(--mavi);font-size:11px;text-align:left;padding-left:6px}}.h .y{{font-size:12.5px;font-weight:700;white-space:nowrap;min-height:34px;display:flex;align-items:center;justify-content:center}}
.hata{{background:#fff5f5}}.hata .et{{color:{KIR}}}.hata .s{{display:flex;align-items:center;gap:4px;font-size:11px;line-height:15px;text-align:left;flex:1}}.hata svg{{margin:0;flex:none}}
</style></head><body>
<div class="baslik-kutusu"><img class="logo-tam" src="../logo-tam.png" alt="mustafaktoriyel"><div><h1>TYT Geometri<br>Üçgende Benzerlik – Konu Özeti</h1><div class="alt">Benzerlik oranı • A.A. • K.A.K. • K.K.K. • Temel orantı • Kelebek • Çevre ve alan oranı • Sık tuzaklar</div></div></div>
<div class="serit"><b>Aynı sayıda yayı olan açılar eşittir.</b> Karşılarındaki kenarlar eşleşir ve aynı renktedir.</div>
<div class="bolum">ÜÇGENDE BENZERLİK <span class="t">(TYT Geometri)</span></div>
<div class="kutu"><div class="bas">1. Benzerlik ve Benzerlik Oranı</div><div class="ic"><div class="ust1"><div class="f">{f1}</div><div class="k"><div class="b">ABC ~ DEF</div><div class="o">{c(fr(4,8),2)} = {c(fr(5,10),1)} = {c(fr(6,12),0)} = {fr(1,2)} = k</div><div class="n">Eşit açıların <b>karşısındaki</b><br>kenarlar eşleşir.</div></div></div>
<div class="uc">{hu('Örnek 1: x = ?',o1,c(fr(6,9),2)+'&nbsp;=&nbsp;'+c(fr(8,'x'),0)+'&nbsp; → &nbsp;x = 12')}{hu('Örnek 2: x = ?',o2,c(fr(4,'x'),2)+'&nbsp;=&nbsp;'+c(fr(6,12),1)+'&nbsp; → &nbsp;x = 8')}{ht(h1,'Sol kenarı<br>sol kenarla<br>eşleme','Aynı açının<br>karşısındaki<br>kenarı eşle')}</div></div></div>
<div class="kutu"><div class="bas">2. Açı – Açı (A.A.) Benzerliği</div><div class="ic"><div class="ust1"><div class="f">{f2}</div><div class="k"><div class="b">2 açı eşit<br>→ benzer</div><div class="n">Küçük üçgen, büyüğün<br>köşesine tam oturur.</div></div></div>
<div class="uc">{hu('Örnek 1: Ağacın boyu x = ?',o3,c(fr(2,'x'),2)+'&nbsp;=&nbsp;'+c(fr(3,12),0)+'&nbsp; → &nbsp;x = 8 m')}{hu('Örnek 2: x = ?',o4,c(fr(4,8),2)+'&nbsp;=&nbsp;'+c(fr('x',10),0)+'&nbsp; → &nbsp;x = 5')}{ht(h2,'Eğik çizgiyi<br>paralel<br>sanma','Küçüğü çıkar,<br>çevir, yan<br>yana koy')}</div></div></div>
</body></html>'''
open(R+'tyt-ucgende-benzerlik-konu-ozeti/konu-ozeti.html','w',encoding='utf-8').write(H)
