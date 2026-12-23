"""11. Sınıf Temel Matematik 1. Dönem 2. Yazılı konu özeti (şekil ağırlıklı). Kullanım: python3 uret.py  ->  konu-ozeti.html"""
import os,sys,math
D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(D,'..','yazili-akis'))
from grafik import *
from sekil import da

# ---------- bu özete özgü yardımcılar ----------
def tablo(x,y,xs,ys,vx=(),vy=(),b=44,h=27,z=14,ad=('x','y'),a0=30,vc=CV):
    "iki satırlı değer tablosu; vx/vy: renkli hücreler"
    o=''
    for r,(row,c,v,f) in enumerate(((xs,XR,vx,'#eef1ff'),(ys,YR,vy,'#e6f5ec'))):
        o+=rc(x,y+r*h,a0,h,f,'#b9c1ea')+et(x+a0/2,y+r*h+h/2,ad[r],c,z)
        for i,s in enumerate(row):
            k=i in v;o+=rc(x+a0+i*b,y+r*h,b,h,'#fdeadb' if k else '#fff','#b9c1ea')+et(x+a0+(i+.5)*b,y+r*h+h/2,str(s),vc if k else K,z)
    return o
def kavis(x1,x2,y,h,s,c,z=13):
    "x1'den x2'ye yay ok; h<0 üstten, h>0 alttan"
    t=1 if h>0 else -1
    return (f'<path d="M{x1:.1f} {y:.1f} Q{(x1+x2)/2:.1f} {y+2*h:.1f} {x2-2:.1f} {y+4*t:.1f}" fill="none" stroke="{c}" stroke-width="1.8"/>'
            f'<polygon points="{x2:.1f},{y:.1f} {x2-8:.1f},{y+4*t:.1f} {x2-1:.1f},{y+9*t:.1f}" fill="{c}"/>')+et((x1+x2)/2,y+h+10*t,s,c,z)
def hip(g,b,a,c,renk=YR,w=2.8,dash=''):
    "y=b/x, [a,c]"
    s=1 if a>0 else -1;p,q=sorted((abs(a),abs(c)))
    return g.ciz(lambda x:b/x,a,c,renk,w,dash,[s*p*(q/p)**(i/50) for i in range(1,50)])
def tara(g,f,h,a,b,renk):
    "f ile h arasındaki bölge"
    xs=[a+(b-a)*i/50 for i in range(51)]
    p=[g.P(x,f(x)) for x in xs]+[g.P(x,h(x)) for x in reversed(xs)]
    return f'<polygon points="{" ".join("%.1f,%.1f"%t for t in p)}" fill="{renk}"/>'
def dort(a,b,c,d,w,p):
    "açıları A,B,C,D olan dışbükey dörtgen; AB=w, AD=p piksel (ekran koordinatı, A sol alt)"
    assert a+b+c+d==360
    r=math.radians;Dn=(p*math.cos(r(a)),p*math.sin(r(a)));u=(math.cos(r(a+180+d)),math.sin(r(a+180+d)));v=(math.cos(r(180-b)),math.sin(r(180-b)))
    det=u[0]*-v[1]+u[1]*v[0];dx,dy=w-Dn[0],-Dn[1];t=(dx*-v[1]+dy*v[0])/det
    T=[(0,0),(w,0),(Dn[0]+t*u[0],-(Dn[1]+t*u[1])),(Dn[0],-Dn[1])]
    for i,g in enumerate((a,b,c,d)):assert abs(derece(T[i],T[i-1],T[(i+1)%4])-g)<1e-6,(i,g)
    return T
def dac(T,i,s,r=17,d=30,c=XR,z=12,n=1):return yay(T[i],T[(i+1)%4],T[i-1],r,c,n)+(aciyaz(T[i],T[(i+1)%4],T[i-1],s,d,c,z) if s else '')
def cent(p,q,n=1,c=K):
    "eş kenar çentiği"
    dx,dy=q[0]-p[0],q[1]-p[1];L=math.hypot(dx,dy);dx/=L;dy/=L;o=''
    for i in range(n):
        m=((p[0]+q[0])/2+dx*(i-(n-1)/2)*4,(p[1]+q[1])/2+dy*(i-(n-1)/2)*4);o+=ln((m[0]-dy*5,m[1]+dx*5),(m[0]+dy*5,m[1]-dx*5),c,1.7)
    return o
def pk(w,h,s,x=0,y=0):return [(x,y),(x+w,y),(x+w+s,y-h),(x+s,y-h)]
def esk(a,b,x=0,y=0):return [(x-a,y),(x,y+b),(x+a,y),(x,y-b)]
def yaziy(g,x,y,s,c,dx=0,dy=0,z=12):return g.yaz(x,y,s,c,dx,dy,z)

# ========== 1. Doğru orantı ==========
f=lambda x:3*x
assert f(1)==3 and f(2)==6 and f(4)==12 and f(7)==21
o=tablo(0,48,(1,2,4),(3,6,12),b=46,h=30,z=15)+kavis(53,99,46,-18,'× 2',XR)+kavis(53,99,110,18,'× 2',YR)+kavis(99,145,46,-18,'× 2',XR)+kavis(99,145,110,18,'× 2',YR)
g=KD(0,4.7,0,13.6,38,10.4)
q=g.taban(1,3)+g.ciz(f,0,4.45)+''.join(g.kes(x,f(x),x,0,XR)+g.kes(x,f(x),0,f(x),YR)+g.nk(x,f(x),K,True,4.5) for x in(1,2,4))
q+=''.join(yaziy(g,x,0,str(x),XR,0,12)+yaziy(g,0,f(x),str(f(x)),YR,-13,0) for x in(1,2,4))+yaziy(g,3,9,'y = 3x',YR,42,14,13)
f1=svg(-4,-8,436,168,'<g transform="translate(0,-10)">'+o+'</g>'+f'<g transform="translate(222,0)">{q}</g>')
g=KD(0,8,0,24,23,3.5)
o11=g.svg(g.taban(1,3,False)+g.ciz(f,0,7.7)+g.kes(4,12,4,0,XR)+g.kes(4,12,0,12,YR)+g.kes(7,21,7,0,CV)+g.kes(7,21,0,21,CV)+g.nk(4,12)+g.nk(7,21,CV,True,5)
 +yaziy(g,4,0,'4',XR,0,12)+yaziy(g,7,0,'7',XR,0,12)+yaziy(g,0,12,'12',YR,-13)+yaziy(g,0,21,'?',CV,-12),26,12,4,18)
assert 8/2==12/3==4 and 5*4==20
o12=svg(-2,-12,210,94,tablo(8,0,(2,3,5),(8,12,'?'),(),(2,),b=54,h=28,z=15)+et(65,70,'8/2 = 4',K,12)+et(146,70,'12/3 = 4',K,12))
def yan(d):
    g=KD(0,4,0,4.2,20,7.6);h=(lambda x:x) if d else (lambda x:x*.6+1.5)
    return g.svg(g.taban(xad=False)+g.ciz(h,0,3.8,YR if d else KR)+g.nk(0,h(0),YR if d else KR,True,4),6,6,2,5)
B1=kutu(1,'Doğru Orantı',f1,f'{fr(y_("y"),x_("x"))} = {cv("a")} &nbsp;(sabit)<br><br>{y_("f(x)")} = {cv("a")}{x_("x")}','Grafik orijinden geçen doğrudur.',
 ('doğru orantı, f(7) = ?',o11,f'a = 12 / 4 = 3 → f(x) = 3x',f'f(7) = 3 · 7 = {cv("21")}'),
 ('doğru orantı, ? = ?',o12,'oran hep 4',f'? = 4 · 5 = {cv("20")}'),
 (yan(0),'her doğru olur',yan(1),'orijinden geçmeli'))

# ========== 2. Ters orantı ==========
u=14.6;o='';x=0
for w,h,c,bg in((3,8,XR,'#e3e8ff'),(4,6,XR,'#eef1ff'),(6,4,XR,'#e3e8ff'),(8,3,XR,'#eef1ff')):
    assert w*h==24
    o+=''.join(rc(x+i*u,-(j+1)*u,u,u,bg,'#aab4ea') for i in range(w) for j in range(h))+cok([(x,0),(x+w*u,0),(x+w*u,-h*u),(x,-h*u)],'none',XR,2)
    o+=et(x+w*u/2,13,str(w),XR,14)+et(x+w*u+10,-h*u/2,str(h),YR,14);x+=w*u+31
f2=svg(-6,-120,440,144,o)
assert 3*24==4*18==6*12==9*8==72
o21=svg(-2,-10,224,92,tablo(0,0,(3,4,6,9),(24,18,12,'?'),(),(3,),b=47,h=28,z=14)+et(110,70,'3·24 = 4·18 = 6·12 = 72',K,12))
assert 40*3==60*2==80*1.5==120
o=''
for i,(v,t,s,c) in enumerate(((40,3,'3 sa',XR),(60,2,'2 sa',XR),(80,1.5,'?',CV))):
    y=i*27;o+=et(26,y+11,f'{v}',XR,13)+rc(52,y,t*44,21,'#fdeadb' if c==CV else '#e6f5ec',CV if c==CV else YR,3)+et(52+t*22,y+11,s,CV if c==CV else YR,13)
o22=svg(0,-20,222,97,o+et(26,-12,'km/sa',XR,11)+et(118,-12,'süre',YR,11))
def ik(a,b,c,d,r,s1,s2):return svg(0,-1,130,40,tablo(17,0,(a,c),(b,d),(1,),(1,),b=36,h=19,z=12,a0=24,vc=r))
assert 3+8==5+6 and 5*6!=24 and 3*8==6*4
B2=kutu(2,'Ters Orantı',f2,f'{x_("x")} · {y_("y")} = {cv("b")} &nbsp;(sabit)<br><br>{y_("y")} = {fr(cv("b"),x_("x"))}',f'{x_("x")} 2 katına çıkınca {y_("y")} yarıya iner.',
 ('ters orantı, ? = ?',o21,f'9 · ? = 72',f'? = {cv("8")}'),
 ('120 km, süre = ?',o22,f't(v) = 120 / v',f't(80) = {cv("1,5 saat")}'),
 (ik(3,8,5,6,KR,0,0),'2 arttı, 2 azaldı',ik(3,8,6,4,YR,0,0),'2 katı, yarısı'))

# ========== 3. g(x)=b/x ==========
def iki(b):
    g=KD(-5.2,5.4,-5.2,5.4,18.2,18.2);c=YR;o=g.taban();s=1 if b>0 else -1
    o+=hip(g,b,.8,5,c,3.2)+hip(g,b,-5,-.8,MOR,2.6,'7 5')
    for x in(1,2,4):o+=et(g.P(x,b/x)[0]+{1:28,2:27,4:2}[x]+(0 if s>0 else {1:4,2:5,4:4}[x]),g.P(x,b/x)[1]+{1:0,2:-12*s,4:-14*s}[x],f'({x}, {sayiyaz(b/x)})',K,12)
    o+=''.join(g.nk(x,b/x,K,True,4.3) for x in(1,2,4))
    ro=[('I',4.5,4.6),('III',-3.4,-4.3)] if b>0 else [('II',-3.4,4.3),('IV',4.5,-4.7)]
    return g.svg(o+et(*g.P(ro[0][1],ro[0][2]),ro[0][0],GRI if 0 else (YR if b>0 else MOR),14)+et(*g.P(ro[1][1],ro[1][2]),ro[1][0],MOR if b>0 else YR,14),2,16,8,2)
f3=f'<div class="uclu"><div class="mg">{iki(4)}<b>{cv("b &gt; 0")}: x &gt; 0’da azalan</b></div><div class="mg">{iki(-4)}<b>{cv("b &lt; 0")}: x &gt; 0’da artan</b></div></div>'
assert 2*3==6*1==6
g=KD(0,7,0,6.6,27,17.5)
o31=g.svg(g.taban()+hip(g,6,.95,6.7)+g.kes(2,3,2,0,XR)+g.kes(2,3,0,3,YR)+g.nk(2,3,K,True,5)+g.nk(6,1,CV,True,5)+g.kes(6,1,6,0,CV)+yaziy(g,2,3,'A(2, 3)',K,33,-9)+yaziy(g,6,1,'?',CV,0,-14,13)+yaziy(g,2,0,'2',XR,0,12)+yaziy(g,6,0,'6',XR,0,12)+yaziy(g,0,3,'3',YR,-10),20,16,8,18)
gm=lambda x:-6/x;assert gm(1)<gm(2)<gm(6)<0
g=KD(0,7,-6.6,.8,27,17)
o32=g.svg(g.taban(xad=False)+hip(g,-6,.95,6.7)+''.join(g.nk(x,gm(x),CV,True,4.5) for x in(1,2,6))+yaziy(g,1,-6,'(1, −6)',K,34,2)+yaziy(g,2,-3,'(2, −3)',K,35,6)+yaziy(g,6,-1,'(6, −1)',K,-4,17),12,14,6,4)
def sf(d):
    g=KD(-.6,4,-.6,4.3,20,11);c=YR if d else KR
    return g.svg(g.taban(xad=False)+(hip(g,2,.5,3.8,c) if d else g.ciz(lambda x:4*math.sin(x*1.1)*math.exp(-x*.35),0,2.7,KR)+g.nk(0,0,KR,True,4.5)),3,6,3,2)
B3=kutu(3,'g(x) = b/x ve Grafiği',f3,f'{y_("g(x)")} = {fr(cv("b"),x_("x"))}<br><br>{cv("b")} = {x_("x")} · {y_("y")}<br><br>{x_("x ≠ 0")}','Eğri eksenlere yaklaşır, hiç değmez.',
 ('g(x) = b/x, g(6) = ?',o31,'b = 2 · 3 = 6 → g(x) = 6/x',f'g(6) = {cv("1")}'),
 ('g(x) = −6/x, x > 0',o32,'−6 &lt; −3 &lt; −1',f'{cv("artan")}, IV. bölgede'),
 (sf(0),'g(0) = 0',sf(1),'x = 0’da tanımsız'),'kisa')

# ========== 4. Kesişim ve eşitsizlik ==========
G=lambda x:16/x;assert G(4)==4 and all((G(x/10)>x/10)==(x<40) for x in range(1,100) if x!=40)
g=KD(0,9.4,0,9.4,40,23)
ust=lambda x:min(G(x),8.5)
o=g.taban()+tara(g,ust,lambda x:x,.02,4,'#fdeadb')+tara(g,lambda x:x,G,4,8.8,'#f1e8fb')
o+=g.ciz(lambda x:x,0,8.9,MOR,3,'9 5')+hip(g,16,16/8.5,9)+g.kes(4,4,4,0,CV)+g.kes(4,4,0,4,CV)+g.nk(4,4,CV,True,6)
o+=et(*g.P(5.3,4.05),'(4, 4)',CV,14)+yaziy(g,4,0,'4',CV,0,13,13)+yaziy(g,0,4,'4',CV,-11,0,13)+yaziy(g,0,0,'0',K,-9,10,12)
o+=et(*g.P(1.5,5),'g üstte',CV,14)+et(*g.P(7.25,4.4),'f üstte',MOR,14)+et(*g.P(7.2,8.3),'f(x) = x',MOR,14)+et(*g.P(3.6,8.3),'g(x) = 16/x',YR,14)
f4=g.svg(o,24,20,8,20)
assert 2*3==18/3==6 and 18/1>2*1
def k18(ek,son=''):
    g=KD(0,6.4,0,12.6,30,9.3);t=lambda x:min(18/x,12)
    return g.svg(g.taban(1,2,False)+ek(g,t)+g.ciz(lambda x:2*x,0,6.1,MOR,2.6,'8 5')+hip(g,18,1.5,6.2)+g.kes(3,6,3,0,CV)+g.nk(3,6,CV,True,5)+yaziy(g,3,0,'3',CV,0,12)+et(*g.P(5.1,11.5),'f',MOR,14)+et(*g.P(2.25,11.2),'g',YR,14)+son,18,10,6,18)
o41=k18(lambda g,t:g.kes(3,6,0,6,CV)+yaziy(g,0,6,'6',CV,-10))
o42=k18(lambda g,t:tara(g,t,lambda x:2*x,.02,3,'#fdeadb')+ln(g.P(.12,0),g.P(2.88,0),CV,5)+g.nk(0,0,CV,False,4.5))
def bk(d):
    g=KD(0,6.2,0,10.6,20,5);a,b=((.02,3) if d else (3,5.2));c=YR if d else KR;t=lambda x:min(18/x,10)
    r=(tara(g,t,lambda x:2*x,a,b,'#cfeedb') if d else tara(g,lambda x:2*x,t,a,b,'#fbd0d0'))
    return g.svg(g.taban(1,2,False)+r+g.ciz(lambda x:2*x,0,5.2,MOR,2,'6 4')+hip(g,18,1.8,6,YR,2.2)+g.nk(3,6,K,True,3.5)+et(*g.P(5.85,1.9),'g',YR,11)+et(*g.P(5.65,9.8),'f',MOR,11),3,8,3,4)
B4=kutu(4,'Kesişim ve Eşitsizlik',f4,f'kesişim:<br>{sp("f(x)",MOR)} = {y_("g(x)")}<br><br>{y_("g(x)")} &gt; {sp("f(x)",MOR)}:<br>{cv("0 &lt; x &lt; 4")}','Büyük olanın grafiği üsttedir.',
 ('2x = 18/x, kesişim?',o41,'2x² = 18 → x² = 9, x > 0',f'x = 3, y = 6 → {cv("(3, 6)")}'),
 ('18/x > 2x ne zaman?',o42,'g, 3’ün solunda üstte',f'{cv("(0, 3)")}'),
 (bk(0),'18/x > 2x: x > 3',bk(1),'18/x > 2x: 0 &lt; x &lt; 3'),'kisa')

# ========== 5. En az / en çok ==========
assert min(x for x in range(1,99) if 48/x<=6)==8 and max(x for x in range(1,99) if 60/x>=5)==12 and min(x for x in range(1,99) if 50/x<=8)==7 and 50/8==6.25
g=KD(0,17,0,17.5,22.5,12)
o=g.taban(2,2,False)+rc(*g.P(8,6),(16.4-8)*g.ux,6*g.uy,'#fdeadb')+hip(g,48,3,16.4)+ln(g.P(0,6),g.P(16.4,6),MOR,2.4,'8 5')+g.kes(8,6,8,0,CV)+ln(g.P(8,0),g.P(16.4,0),CV,5)+g.nk(8,6,CV,True,6)
o+=yaziy(g,8,0,'8',CV,0,14,14)+yaziy(g,0,6,'6',MOR,-11,0,14)+et(*g.P(12.8,7.2),'en çok 6 gün',MOR,13)+et(*g.P(12.4,1.5),'x ≥ 8',CV,16)+et(*g.P(6.6,13.5),'g(x) = 48/x',YR,14)
o+=yaziy(g,17,0,'kişi',XR,2,13,12)+yaziy(g,0,17.5,'gün',YR,22,4,12)
f5=g.svg(o,24,20,8,22)
g=KD(0,21,0,13,9.4,8.6)
o51=g.svg(rc(*g.P(0,13),12*g.ux,8*g.uy,'#fff')+g.taban(3,1,False)+hip(g,60,5,20)+ln(g.P(0,5),g.P(20,5),MOR,2.2,'7 4')+g.kes(12,5,12,0,CV)+ln(g.P(.3,0),g.P(12,0),CV,5)+g.nk(12,5,CV,True,5)+yaziy(g,12,0,'12',CV,0,12)+yaziy(g,0,5,'5',MOR,-10)+yaziy(g,21,0,'TL',XR,0,12)+yaziy(g,0,13,'adet',YR,24,3)+et(*g.P(11.8,9.4),'60/x',YR,13),20,14,6,18)
s=SD(4,10,212,8)
o=s.eksen(0,range(4,11),(5,6,(7,CV),8,9),12)+ln((s.X(6.25),0),(s.X(10)+4,0),XR,3.4)+''.join(nokta((s.X(v),0),CV,True,5.5) for v in(7,8,9))+okuc((s.X(6.25),-30),(s.X(6.25),-6),XR,2)+et(s.X(6.25),-39,'6,25',XR,13)+et(s.X(7)+18,-22,'en az',CV,12)
o52=svg(0,-50,220,76,o)
def es(s,c):return svg(0,-15,130,30,et(65,0,s,c,16))
B5=kutu(5,'En Az / En Çok Problemleri',f5,f'en çok 6 gün:<br>{fr(48,x_("x"))} ≤ 6<br><br>48 ≤ 6{x_("x")}<br>{cv("x ≥ 8 kişi")}','x > 0: çarpınca yön değişmez.',
 ('60 TL, en az 5 adet?',o51,'60/x ≥ 5 → 60 ≥ 5x',f'x ≤ 12 → {cv("en çok 12 TL")}'),
 ('50/x ≤ 8, kaç kişi?',o52,'50 ≤ 8x → x ≥ 6,25',f'kişi tam sayı → {cv("en az 7")}'),
 (es('48/x ≥ 6',KR),'“en çok 6 gün”',es('48/x ≤ 6',YR),'“en çok 6 gün”'),'kisa')

# ========== 6. Dörtgende açı ==========
T=dort(80,75,95,110,170,120)
Ta=[(p[0]+14,p[1]) for p in T]
o=cok([Ta[0],Ta[1],Ta[2]],'#e3e8ff','none',0)+cok([Ta[0],Ta[2],Ta[3]],'#fdeadb','none',0)+ln(Ta[0],Ta[2],MOR,2.6,'8 5')+cok(Ta,'none',K,3)
m=lambda *P:(sum(p[0] for p in P)/3,sum(p[1] for p in P)/3)
o+=et(*m(Ta[0],Ta[1],Ta[2]),'180°',XR,17)+et(*m(Ta[0],Ta[2],Ta[3]),'180°',CV,17)
for p,s,dx,dy in zip(Ta,'ABCD',(-12,12,12,-8),(6,6,-6,-12)):o+=et(p[0]+dx,p[1]+dy,s,K,14)
Te=[(p[0]*.72+262,p[1]*.72-16) for p in T]
o2='';dis=0
for i in range(4):
    p,q=Te[i-1],Te[i];L=math.dist(p,q);e=(q[0]+(q[0]-p[0])/L*34,q[1]+(q[1]-p[1])/L*34);r=Te[(i+1)%4]
    o2+=ln(q,e,GRI,2,'5 4')+yay(q,e,r,19,(XR,YR,CV,MOR)[i],1+i%2);dis+=derece(q,e,r)
assert abs(dis-360)<1e-6
o2+=cok(Te,'#f7f8ff',K,3)+et(sum(p[0] for p in Te)/4,sum(p[1] for p in Te)/4,'dış: 360°',K,13)
f6=svg(-10,-150,440,180,o+o2)
assert 70+95+110+85==360 and sum(36*i for i in(1,2,3,4))==360
T=dort(70,95,110,85,128,116)
o61=kutuk(T,cok(T,'#f7f8ff',K,2.8)+''.join(dac(T,i,s,16,33,c,12.5) for i,(s,c) in enumerate((('70°',XR),('95°',XR),('110°',XR),('?',CV)))),8,8,8,8)
T=dort(36,72,108,144,205,102)
o62=kutuk(T,cok(T,'#f7f8ff',K,2.8)+''.join(dac(T,i,s,r,d,c,13) for i,(s,c,r,d) in enumerate((('k',XR,24,38),('2k',XR,14,30),('3k',XR,14,25),('4k',CV,14,25)))),8,8,8,8)
B6=kutu(6,'Dörtgende Açılar',f6,f'iç açılar: {cv("360°")}<br><br>dış açılar: {cv("360°")}','Köşegen dörtgeni 2 üçgene ayırır: 2 · 180°.',
 ('? = kaç derece?',o61,'70° + 95° + 110° = 275°',f'360° − 275° = {cv("85°")}'),
 ('açılar 1 : 2 : 3 : 4',o62,'10k = 360° → k = 36°',cv('36°, 72°, 108°, 144°')),
 (es('10k = 180°',KR),'üçgende 180°',es('10k = 360°',YR),'dörtgende 360°'),'kisa')

# ========== 7. Özel dörtgenler ==========
o=rc(0,0,430,232,'#fff',GRI,16)+rc(12,42,406,180,'#eef1ff',XR,16)
o+=f'<ellipse cx="146" cy="147" rx="122" ry="64" fill="{YR}" fill-opacity=".12" stroke="{YR}" stroke-width="2"/><ellipse cx="284" cy="147" rx="122" ry="64" fill="{MOR}" fill-opacity=".12" stroke="{MOR}" stroke-width="2" stroke-dasharray="8 5"/>'
o+=et(48,22,'yamuk',K,15)+cok([(100,33),(160,33),(145,11),(113,11)],'#fff',K,2)+et(290,22,'en az bir çift paralel kenar',K,12)
o+=et(76,62,'paralelkenar',XR,15)+cok(pk(42,20,12,138,72),'#fff',XR,2)+et(305,62,'karşılıklı kenarlar paralel ve eşit',XR,11)
R_=[(60,150),(128,150),(128,112),(60,112)];o+=cok(R_,'#fff',YR,2.4)+''.join(da(R_[i],R_[i-1],R_[(i+1)%4],7) for i in range(4))+et(94,167,'dikdörtgen',YR,14)+et(94,184,'4 dik açı',YR,11.5)
E=esk(36,20,336,131);o+=cok(E,'#fff',MOR,2.4)+''.join(cent(E[i],E[(i+1)%4],1,MOR) for i in range(4))+et(336,167,'eşkenar',MOR,14)+et(336,184,'4 eşit kenar',MOR,11.5)
S=[(197,150),(233,150),(233,114),(197,114)];o+=cok(S,'#fdeadb',CV,2.6)+''.join(da(S[i],S[i-1],S[(i+1)%4],6)+cent(S[i],S[(i+1)%4],1,CV) for i in range(4))+et(215,167,'kare',CV,15)
f7=svg(-3,-3,436,238,o)
def kd(T,ad,c,yaz,eq,dik):
    M=((T[0][0]+T[2][0])/2,(T[0][1]+T[2][1])/2);assert math.dist(M,((T[1][0]+T[3][0])/2,(T[1][1]+T[3][1])/2))<1e-9
    if dik:assert abs((T[2][0]-T[0][0])*(T[3][0]-T[1][0])+(T[2][1]-T[0][1])*(T[3][1]-T[1][1]))<1e-6
    if eq:assert abs(math.dist(T[0],T[2])-math.dist(T[1],T[3]))<1e-6
    o=cok(T,'#fff',c,2.2)+ln(T[0],T[2],K,1.6)+ln(T[1],T[3],K,1.6,'4 3')+(da(M,T[2],T[3],6) if dik else '')+nokta(M,CV,True,3)
    cx=sum(p[0] for p in T)/4;return o+et(cx,max(p[1] for p in T)+13,yaz,c,11.5)
o=kd(pk(62,36,18,8,40),0,XR,'ortalar',0,0)+kd([(130,40),(200,40),(200,4),(130,4)],0,YR,'ortalar, eşit',1,0)
o+=kd(esk(38,21,48,89),0,MOR,'ortalar, dik',0,1)+kd([(145,110),(185,110),(185,70),(145,70)],0,CV,'hepsi',1,1)
o71=svg(0,-2,222,134,o)
T=dort(70,70,110,110,170,88)
o72=kutuk(T,cok(T,'#f7f8ff',K,2.8)+cent(T[1],T[2])+cent(T[3],T[0])+dac(T,0,'70°',17,32,XR,13)+dac(T,1,'?',17,29,CV,14)+dac(T,2,'?',15,27,CV,14,2)+dac(T,3,'?',15,27,CV,14,2),8,8,8,8)
def dk(d):
    R=[(20,36),(80,36),(80,8),(20,8)];S=[(108,36),(136,36),(136,8),(108,8)]
    if d:R,S=[(20,36),(48,36),(48,8),(20,8)],[(76,36),(136,36),(136,8),(76,8)]
    c=YR if d else KR;return svg(10,3,136,38,cok(R,'#fff',c,2)+okuc((R[1][0]+5,22),(S[0][0]-4,22),K,2,7)+cok(S,'#fff',c,2))
B7=kutu(7,'Özel Dörtgenler',f7,f'{cv("kare")} ⊂ {y_("dikdörtgen")}<br>⊂ {x_("paralelkenar")}<br><br>{cv("kare")} ⊂ {sp("eşkenar",MOR)}<br>⊂ {x_("paralelkenar")}','İçteki, dıştakinin bütün özelliklerini taşır.',
 ('köşegenler nasıl?',o71,'paralelkenar: birbirini ortalar',f'{cv("kare")}: ortalar, eşit, dik'),
 ('ikizkenar yamuk, ? = ?',o72,'taban açıları eşit: 70°',f'180° − 70° = {cv("110°")}'),
 (dk(0),'her dikdörtgen kare',dk(1),'her kare dikdörtgen'),'kisa')

# ========== 8. Açı ve alan ==========
o=''
P=pk(128,62,34,12,78);o+=cok(P,'#e3e8ff',XR,2.8)+ln(P[3],(P[3][0],78),YR,2.2,'5 4')+da((P[3][0],78),P[3],P[1],8)+et(P[3][0]+12,47,'h',YR,15)+et(76,91,'a',XR,15)+et(94,110,f'a · h',K,15)
R_=[(250,78),(326,78),(326,16),(250,16)];o+=cok(R_,'#e6f5ec',YR,2.8)+et(288,91,'a',XR,15)+et(239,47,'b',YR,15)+et(288,110,'a · b',K,15)
S=[(364,78),(416,78),(416,26),(364,26)];o+=cok(S,'#fdeadb',CV,2.8)+et(390,91,'a',XR,15)+et(390,110,'a²',K,15)
E=esk(80,34,94,168);o+=cok(E,'#f1e8fb',MOR,2.8)+ln(E[0],E[2],XR,2.2)+ln(E[1],E[3],YR,2.2,'5 4')+da((94,168),E[2],E[3],8)+et(119,179,'d₁',XR,14)+et(82,152,'d₂',YR,14)+et(94,220,'(d₁ · d₂) / 2',K,15)
Y_=[(238,200),(414,200),(372,138),(278,138)];o+=cok(Y_,'#f7f8ff',K,2.8)+ln(Y_[3],(278,200),YR,2.2,'5 4')+da((278,200),Y_[3],Y_[1],8)+et(290,170,'h',YR,15)+et(325,127,'c',XR,15)+et(342,190,'a',XR,15)+et(326,220,'(a + c) · h / 2',K,15)
f8=svg(-2,8,436,224,o)
assert 65+65+50==180
T=dort(65,115,65,115,128,84)
o81=kutuk(T,cok(T,'#f7f8ff',K,2.8)+dac(T,0,'x',18,31,CV,15)+dac(T,1,'x + 50°',16,32,XR,12)+dac(T,2,'',18)+dac(T,3,'',16),8,8,8,8)
assert math.hypot(8,15)==17 and 4*17==68 and 16*30/2==240
E=esk(15*6.4,8*6.4);o82=kutuk(E,cok([(0,0),E[2],E[3]],'#fdeadb','none',0)+cok(E,'none',K,2.8)+ln(E[0],E[2],XR,2)+ln(E[1],E[3],YR,2,'5 4')+da((0,0),E[2],E[3],8)+et(42,12,'15',XR,13)+et(-11,-20,'8',YR,13)+et(58,-36,'?',CV,15),6,8,6,6)
def pa(d):
    c=YR if d else KR;h=30;sx=math.sqrt(36-25)*6;P=pk(54,h,sx,14,h);assert abs(math.dist(P[0],P[3])-36)<1e-9
    return svg(0,-6,112,54,cok(P,'#fff',K,2.2)+(ln(P[3],(P[3][0],h),YR,2.4,'4 3')+et(P[3][0]+9,16,'5',YR,12) if d else ln(P[0],P[3],KR,3)+et(P[0][0]+2,10,'6',KR,12))+et(41,h+11,'9',XR,12))
B8=kutu(8,'Dörtgende Açı ve Alan',f8,f'paralelkenarda<br>karşı açılar {cv("eşit")},<br>komşu açılar {cv("180°")}','Eşkenar dörtgende köşegenler dik ve birbirini ortalar.',
 ('paralelkenar, x = ?',o81,'x + x + 50° = 180° → x = 65°',f'açılar: {cv("65° ve 115°")}'),
 ('eşkenar: d₁=30, d₂=16',o82,f'√(8² + 15²) = {cv("17")}, çevre {cv("68")}',f'alan = 16 · 30 / 2 = {cv("240")}'),
 (pa(0),'9 · 6 = 54',pa(1),'9 · 5 = 45'),'kisa')

yaz_sayfa(D,'11. Sınıf Temel Matematik','11-sinif-temel-matematik-1-donem-2-yazili',[B1,B2,B3,B4,B5,B6,B7,B8],
 'Doğru orantı • Ters orantı • b/x grafiği • Kesişim ve eşitsizlik • En&nbsp;az&nbsp;/&nbsp;en&nbsp;çok • Dörtgenler • Açı ve alan')
print('tamam')
