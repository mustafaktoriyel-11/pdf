#!/usr/bin/env python3
"""12. sınıf 1. dönem 2. yazılı konu özeti (şekil ağırlıklı). Çalıştır: python3 uret.py"""
import os,sys,math
D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(D,'..','yazili-akis'))
import grafik
from grafik import *
from sekil import da,ara
grafik.CSS+='\n.k .b{font-size:17px;line-height:26px}.ust1 .f svg{margin:0 auto;display:block}.k sup,.k sub,.y sup,.y sub,.m sup{font-size:.72em;line-height:0}'
PI=math.pi
yakin=lambda a,b,t=1e-9:abs(a-b)<t
def yz(x,y,s,c=K,z=12,a='middle'):return et(x,y,zen(s,z),c,z,a)
H=zenh
us=lambda a:(lambda x:a**x)
lg=lambda a:(lambda x:math.log(x)/math.log(a))

# ================= 1. Üstel ve logaritma grafiği =================
def duzlem(a,x0,ad):
    k=KD(-2.6,4.6,-2.6,4.6,22);o=k.taban()
    o+=kesik(k.P(-2.5,-2.5),k.P(4.4,4.4),GRI,1.4)
    e=2.6 if a<1 else -2.6;m=lg(a)(4.55)
    lo,hi=(a**2.6,4.55)
    f,g=us(a),lg(a)
    o+=k.ciz(f,min(m,2.6) if a<1 else -2.6,2.6*1.7 if a<1 else m,YR)
    o+=k.ciz(g,min(a**2.55,a**-2.55),4.5,MOR,2.4,'6 4')
    for p,c in(((0,1),YR),((1,0),MOR)):o+=k.nk(*p,c)
    o+=et(k.P(0,1)[0]-9,k.P(0,1)[1]-7 if a>1 else k.P(0,1)[1]+8,'1',YR,11)+et(k.P(1,0)[0]+(7 if a>1 else -7),k.P(1,0)[1]+10,'1',MOR,11)
    assert f(0)==1 and g(1)==0 and yakin(g(f(1.3)),1.3)
    if a>1:
        o+=k.nk(1,2,K,True,3.4)+k.nk(2,1,K,True,3.4)+k.yaz(1,2,'(1, 2)',K,-26,-3,10)+k.yaz(2,1,'(2, 1)',K,24,6,10)
        assert f(1)==2 and yakin(g(2),1)
        o+=k.yaz(2.2,4.4,'aˣ',YR,-19,2,14)+k.yaz(4.2,2.1,'logₐx',MOR,-6,14,12)+k.yaz(4.2,4.2,'y = x',GRI,-2,18,10)
    else:o+=k.yaz(-2.1,4.3,'aˣ',YR,25,2,14)+k.yaz(3.8,-2,'logₐx',MOR,0,-14,12)+k.yaz(4,4,'y = x',GRI,-24,-3,10)
    return f'<g transform="translate({x0},22)">{o}</g>'+yz(x0+80,6,ad,CV,12)
u1=svg(-4,-4,420,188,duzlem(2,8,'a &gt; 1: artan')+duzlem(.5,216,'0 &lt; a &lt; 1: azalan'))
r1=f'{sp("y = a<sup>x</sup>",YR)}: hep (0, 1)<br>görüntü (0, ∞)<br>{sp("y = log<sub>a</sub> x",MOR)}: hep (1, 0)<br>tanım (0, ∞)'
k=KD(-2.6,3.6,0,9,24,10);assert 2**3==8 and 2**-2==.25
o=k.taban(1,2)+k.ciz(us(2),-2.6,3.1,YR)+k.kes(3,0,3,8)+k.kes(0,8,3,8)+k.nk(3,8,K)+k.nk(-2,.25,CV)+k.yaz(-2,.25,'¼',CV,0,-14,14)+k.yaz(3,8,'(3, 8)',K,-27,-1,11)
o+=et(*[k.P(-2,0)[0],k.P(0,0)[1]+10],'−2',K,11)+et(k.P(3,0)[0],k.P(0,0)[1]+10,'3',K,11)
o11=k.svg(o,4,18,6,16)
def terskut():
    o=rc(6,20,58,30,'#e3e8ff',XR,6)+et(35,35,'4',XR,16)+rc(140,20,58,30,'#dff3e7',YR,6)+et(169,35,'81',YR,16)
    assert 3**4==81
    o+=okuc((68,28),(136,28),YR,2)+yz(102,15,'3ˣ',YR,14)+okuc((136,43),(68,43),MOR,2)+yz(102,59,'log_{3} x',MOR,13)
    return svg(0,2,204,70,o)
def sayi(dogru):
    s=SD(1,5,150,4);o=s.eksen(0,(2,3),(2,3),11);c=YR if dogru else KR
    o+=ln((s.X(2),0),(s.X(4.9),0),c,4.5)+nokta((s.X(2),0),c,False)
    if dogru:o+=nokta((s.X(3),0),c,False)
    return svg(0,-8,156,34,o)
B1=kutu(1,'Üstel ve Logaritma Grafiği',u1,r1,'Birbirinin tersi: y = x’e göre simetrik.',
 (H('y = a^{x}, (3, 8), f(−2) = ?'),o11,H('a^{3} = 8 → a = 2'),H(f'f(−2) = 2^{{−2}} = {cv("1/4")}')),
 (H('f(x) = 3^{x}, f^{−1}(81) = ?'),terskut(),H('f^{−1}(x) = log_{3} x'),H(f'3^{{4}} = 81 → {cv("4")}')),
 (sayi(False),H('(a − 2)^{x}: a &gt; 2'),sayi(True),'a &gt; 2 ve a ≠ 3'))

# ================= 2. Logaritma özellikleri =================
assert yakin(math.log10(4)+math.log10(25),2) and yakin(math.log(54,3)-math.log(2,3),3) and math.log2(32)==5 and yakin(math.log(27,9),1.5)
kart=[('çarpım → toplam','log (xy) = log x + log y','log 4 + log 25 = log 100 = 2'),
 ('bölüm → fark','log (x/y) = log x − log y','log_{3} 54 − log_{3} 2 = log_{3} 27 = 3'),
 ('üs → başa','log x^{n} = n · log x','log_{2} 32 = log_{2} 2^{5} = 5'),
 ('taban üssü → payda','log_{a^m} b^{n} = (n/m) · log_{a} b'.replace('a^m','aᵐ'),'log_{9} 27 = 3/2'),
 ('taban değiştir','log_{a} b = log_{c} b ÷ log_{c} a','log_{9} 27 = log_{3} 27 ÷ log_{3} 9 = 3/2'),
 ('zincir','log_{a} b · log_{b} c = log_{a} c','ortadaki b gider')]
o=''
for i,(a,b,c) in enumerate(kart):
    x,y=(i%2)*220,(i//2)*58
    o+=rc(x,y,214,53,'#f4f6ff','#b9c7fb',6)+yz(x+107,y+11,a,CV,11)+yz(x+107,y+27,b,XR,12)+yz(x+107,y+43,c,K,9.5)
u2=svg(-2,-2,438,173,o)
r2=H(f'log_{{a}} b = c ⇔ a^{{c}} = b<br>log_{{a}} 1 = 0, log_{{a}} a = 1<br><span style="font-size:14px">log: taban 10, ln: taban e<br>log 0,001 = −3, ln e^{{5}} = 5</span>')
assert yakin(math.log2(48)-math.log2(3),4) and yakin(math.log(4,5)*math.log(125,4),3) and yakin(math.log10(.001),-3)
o='';v=[16,8,4,2,1]
for i,a in enumerate(v):
    x=20+i*44;o+=cember((x,40),14,YR,1.8,'#dff3e7')+et(x,40,str(a),YR,13)
    if i<4:o+=yayok((x+5,25),(x+39,25),8,'÷2',CV,11);assert v[i]/2==v[i+1]
o21=svg(2,-2,214,60,o)
o=''
for x,a,b in((4,'5','4'),(114,'4','125')):
    o+=rc(x,14,92,34,'#e3e8ff',XR,6)+yz(x+46,30,f'log_{{{a}}} {b}',XR,15)
o+=et(105,31,'·',K,18)
o+=ln((60,22),(80,40),KR,2)+ln((146,27),(160,43),KR,2)
o22=svg(0,6,210,50,o)
def lk(isl,c):
    o='';x=0
    for s,w in(('4',26),(isl,16),('25',30)):
        if s==isl:o+=et(x+w/2,13,s,c,16)
        else:o+=rc(x,0,w,26,'#fff',c,4)+et(x+w/2,13,s,c,14)
        x+=w
    return svg(-2,-2,76,30,o)
B2=kutu(2,'Logaritma Özellikleri',u2,r2,'Şart: a &gt; 0, a ≠ 1, b &gt; 0.',
 (H('log_{2} 48 − log_{2} 3'),o21,H('= log_{2} (48 ÷ 3) = log_{2} 16'),H(f'16 = 2^{{4}} → {cv("4")}')),
 (H('log_{5} 4 · log_{4} 125'),o22,H('= log_{5} 125'),H(f'125 = 5^{{3}} → {cv("3")}')),
 (lk('+',KR),'log 4 + log 25<br>= log 29',lk('·',YR),'log 4 + log 25<br>= log 100 = 2'))

# ================= 3. Denklem ve eşitsizlik =================
def yon(a,x0,ad,c,d,alt):
    k=KD(-2.4,2.4,0,4.6,42,32);f=us(a);o=k.taban()
    m=2.2;o+=k.ciz(f,-2.4 if a>1 else -m,m if a>1 else 2.4,c,3,d)
    p,q=(-.5,1.5) if a>1 else (-1.5,.5)
    for t,s in((p,'x₁'),(q,'x₂')):
        o+=k.kes(t,0,t,f(t))+k.kes(0,f(t),t,f(t))+k.nk(t,f(t),K)+et(k.P(t,0)[0],k.P(0,0)[1]+11,s,XR,13)
    o+=okuc((k.P(p,0)[0]+11,k.P(0,0)[1]+11),(k.P(q,0)[0]-11,k.P(0,0)[1]+11),XR,2)
    X=k.P(2.4,0)[0]-(10 if a>1 else -2)
    X=k.P(-2.2 if a>1 else 1.9,0)[0]
    o+=okuc((X,k.P(0,f(p))[1]),(X,k.P(0,f(q))[1]),CV,3,9)
    assert (f(q)>f(p))==(a>1)
    return f'<g transform="translate({x0},24)">{o}</g>'+yz(x0+100,6,ad,CV,13)+yz(x0+100,197,alt[0],K,13)+yz(x0+100,215,alt[1],K,13)
assert all((3**(x+1)<81)==(x<3) for x in range(-5,8)) and all((.5**(x-1)>4)==(x<-1) for x in range(-8,8))
u3=svg(-4,-4,442,230,yon(2,0,'a &gt; 1: yön aynı',YR,'',('3ˣ⁺¹ &lt; 3⁴','x + 1 &lt; 4 → x &lt; 3'))+yon(.5,222,'0 &lt; a &lt; 1: yön değişir',MOR,'7 4',('(½)ˣ⁻¹ &gt; (½)⁻²','x − 1 &lt; −2 → x &lt; −1')))
assert 9**3==27**2 and 2**5+2**3==40 and all(4**x-6*2**x+8==0 for x in(1,2))
r3=H(f'Tabanları eşitle:<br>9^{{x}} = 27^{{x−1}}<br>2x = 3x − 3 → {cv("x = 3")}<br><br>Ortak çarpan:<br>2^{{x+2}} + 2^{{x}} = 5 · 2^{{x}}')
k=KD(-.6,5.8,-1.6,8.6,30,9.6)
o=k.taban(1,2,False)+k.ciz(lambda t:t*t-6*t+8,0,5.6,YR)+k.nk(2,0,CV)+k.nk(4,0,CV)+et(k.P(2,0)[0]-9,k.P(0,0)[1]+11,'2',CV,13)+et(k.P(4,0)[0]+10,k.P(0,0)[1]+11,'4',CV,13)
o+=et(k.P(5.8,0)[0]+8,k.P(0,0)[1],'t',XR,12)+k.yaz(2.6,6,'t² − 6t + 8',YR,14,0,12)
o31=k.svg(o)
assert all((math.log2(t-3)<=2+1e-12)==(t<=7) for t in(3.01,5,7,7.01,9))
s=SD(2,8,206,4);o=s.eksen(0,range(3,8),(3,7),13)+s.aralik(3,7,0,CV,False,True)
o+=et(s.X(3)-2,-32,'tanım: x &gt; 3',XR,11,'start')+okuc((s.X(3),-17),(s.X(7.9),-17),XR,2)+nokta((s.X(3),-17),XR,False,3.6)
o32=svg(0,-42,214,68,o)
def kok(dogru):
    s=SD(-3,6,150,4);o=s.eksen(0,(-2,0,3,5),(-2,3,5),11)
    o+=kesik((s.X(3),-14),(s.X(3),8),XR,1.6)+nokta((s.X(5),0),YR if dogru else KR,True,5)
    p=(s.X(-2),0)
    o+=nokta(p,KR,True,5) if not dogru else ln((p[0]-5,-5),(p[0]+5,5),KR,2.4)+ln((p[0]-5,5),(p[0]+5,-5),KR,2.4)
    if dogru:o+=okuc((s.X(3),-12),(s.X(5.8),-12),XR,1.8)
    return svg(0,-18,156,44,o)
assert 5*2==10 and (-2)*(-5)==10 and yakin(math.log10(5)+math.log10(2),1)
B3=kutu(3,'Üstel ve Logaritmik Denklem, Eşitsizlik',u3,r3,'Logaritmada önce tanım kümesini yaz.',
 (H('4^{x} − 6 · 2^{x} + 8 = 0'),o31,H('t = 2^{x} &gt; 0 → t = 2, t = 4'),cv('x = 1, x = 2')),
 (H('log_{2} (x − 3) ≤ 2'),o32,H('0 &lt; x − 3 ≤ 2^{2}'),cv('3 &lt; x ≤ 7')),
 (kok(False),'log x + log (x−3) = 1<br>x = −2, x = 5',kok(True),'x &gt; 3 → yalnız 5'))

# ================= 4. Modeller =================
X=lambda t:26+t*12.2;Y=lambda v:196-v*2.1;f=lambda t:80*.5**(t/3)
o=okuc((26,196),(222,196),EKS,1.4)+okuc((26,196),(26,14),EKS,1.4)+egri(f,0,15.3,X,Y,YR,2.8)
for t in range(0,16,3):
    o+=kesik((X(t),196),(X(t),Y(f(t))))+nokta((X(t),Y(f(t))),CV if t==15 else K,True,4)+et(X(t),208,str(t),XR,11)+et(X(t)+(13 if t<12 else 2),Y(f(t))-(9 if t<12 else 11),sayiyaz(f(t)),CV if t==15 else YR,12)
    if t:assert yakin(f(t),f(t-3)/2)
assert f(15)==2.5
o+=et(236,196,'gün',XR,11)+et(26,4,'gram',YR,11)+et(132,30,'yarı ömür: 3 gün',CV,12)+et(120,226,'her 3 günde yarısı kalır',K,12)
# deprem ×10
o+=et(346,4,'pH ve deprem: 1 birim = 10 kat',K,11)
kx=272
for i,(m,w) in enumerate(((4,1),(5,10),(6,100))):
    y=34+i*34;o+=et(kx,y,f'M = {m}',XR,12)+rc(kx+30,y-10,1.05*w if w>1 else 1.6,20,'#fdeadb',CV)+et(kx+30+max(1.05*w,2)+6,y,f'{w}',CV,12,'start')
o+=et(kx+75,132,'deprem genliği',K,12)
px=lambda h:262+h*12.2
for h in range(14):
    r=['#f6b7a8','#fdeadb','#fff','#dfe6ff','#b9c7fb'][min(4,h//3 if h<6 else 2 if h<8 else 3 if h<11 else 4)]
    o+=rc(px(h),160,12.2,20,r,'#8b9be0')
for h in(0,7,14):o+=et(px(h),192,str(h),K,11)
o+=et(px(2.5),150,'asit',KR,12)+et(px(7),150,'nötr',K,12)+et(px(11.5),150,'baz',XR,12)+et(px(7),208,'pH küçüldükçe [H⁺] artar',K,11)
u4=svg(-2,-6,446,242,o)
r4=H(f'<span style="font-size:14px">faiz:</span> P(1 + r)^{{t}}<br><span style="font-size:14px">çoğalma:</span> N₀ · a^{{t/k}}<br><span style="font-size:14px">bozunma:</span> A₀ · (½)^{{t/T}}<br><span style="font-size:14px">asitlik:</span> pH = −log[H^{{+}}]')
P0=[2000,2000*1.1,2000*1.1**2];assert yakin(P0[1],2200) and yakin(P0[2],2420,1e-6)
o,T=cubuklar([2000,2200,2420],16,100,42,28,.024,YR,['2000','2200','2420'],12)
for i in range(2):o+=yayok((T[i][0]+4,T[i][1]-18),(T[i+1][0]-4,T[i+1][1]-18),9,'×1,1',CV,11)
for i in range(3):o+=et(T[i][0],112,f'{i}. yıl',XR,11)
o41=svg(4,-12,206,130,o)
ph=6-.3;assert yakin(ph,5.7)
s=SD(4,8,206,4);o=s.eksen(0,range(4,9),(4,5,6,7,8),12)+nokta((s.X(5.7),0),CV,True,6)+et(s.X(5.7),-18,'5,7',CV,14)
o42=svg(0,-30,214,56,o)
def dep(dogru):
    o='';y=0
    n,c=(100,YR) if dogru else (2,KR)
    if dogru:
        for i in range(100):o+=f'<rect x="{(i%20)*6}" y="{(i//20)*6}" width="4.6" height="4.6" fill="{c}"/>'
        return svg(-1,-1,121,31,o)
    for i in range(2):o+=f'<rect x="{i*6}" y="0" width="4.6" height="4.6" fill="{c}"/>'
    return svg(-1,-3,13,12,o)
B4=kutu(4,'Gerçek Hayat Modelleri',u4,r4,'t/T: geçen yarı ömür sayısı.',
 ('2000 TL, %10 faiz, 2 yıl',o41,H('yıllık: 2000 · 1,1^{2}'),f'= {cv("2420 TL")}'),
 (H('[H^{+}] = 2 · 10^{−6}, pH = ?'),o42,'log 2 = 0,3 alınır',f'−(0,3 − 6) = {cv("5,7")}'),
 (dep(False),'M = 4’ten 6’ya:<br>genlik 2 kat',dep(True),'10 · 10 = 100 kat'))

# ================= 5. Dizi ve indirgeme =================
o=''
for i,(a,b) in enumerate((('1','a₁'),('2','a₂'),('3','a₃'),('4','a₄'),('…','…'))):
    x=52+i*40;o+=et(x,10,a,XR,14)+et(x,52,b,YR,15)+(okuc((x,20),(x,41),EKS,1.6,6) if i<4 else '')
o+=et(14,10,'sıra',XR,12)+et(14,52,'terim',YR,12)
o+=et(266,10,'sonlu dizi: 2, 4, 6, 8',K,12,'start')+et(266,31,'sabit dizi: 5, 5, 5, …',K,12,'start')+et(266,52,'Fibonacci: 1, 1, 2, 3, 5, 8, …',CV,11,'start')
w=[1,2]
while len(w)<5:w.append(w[-1]+w[-2])
assert w==[1,2,3,5,8]
for i,v in enumerate(w):
    x=14+i*36;h=22*(i+1);o+=rc(x,214-h,36,h,'#eef1ff',K)+et(x+18,214-h+12,str(v),CV,14)
o+=okuc((x-54,214-22*3-6),(x-14,214-22*4-6),YR,2)+okuc((x-52,214-22*3-24),(x+12,214-22*5-7),MOR,2)
o+=et(-2,100,'1 ya da 2 basamak çık',K,11,'start')+et(104,227,'n basamağa kaç yolla?',K,12)
u_=13.5;fx,fy=240,86
kar=[(0,0,8),(8,0,5),(10,5,3),(8,6,2),(8,5,1),(9,5,1)]
hu=set()
for a,b,s_ in kar:
    for i in range(s_):
        for j in range(s_):assert (a+i,b+j) not in hu;hu.add((a+i,b+j))
    o+=rc(fx+a*u_,fy+b*u_,s_*u_,s_*u_,{8:'#e3e8ff',5:'#dff3e7',3:'#fdeadb',2:'#f1e8fb',1:'#fff'}[s_],K)+et(fx+(a+s_/2)*u_,fy+(b+s_/2)*u_,str(s_),K,{8:22,5:18,3:15,2:13,1:10}[s_])
assert len(hu)==13*8
o+=et(fx+6.5*u_,210,'kenarlar: Fibonacci',K,12)+et(fx+6.5*u_,227,'papatya spirali: 13, 21',K,12)
u5=svg(-4,-4,446,242,o)
r5=H(f'<span style="font-size:14px">genel terim:</span> a_{{n}}<br><span style="font-size:14px">indirgeme:</span><br>a_{{1}} ve a_{{n+1}} = f(a_{{n}})<br><span style="font-size:14px">Fibonacci:</span><br>{cv("a_{n+2} = a_{n+1} + a_{n}")}')
an=lambda n:2*n*n-n;assert [an(i) for i in(1,2,3,4)]==[1,6,15,28]
k=KD(0,5.4,0,31,33,3.3);o=k.taban(1,5,False)+et(k.P(5.4,0)[0]+8,k.P(0,0)[1],'n',XR,12)+et(k.P(0,31)[0]+13,4,'aₙ',YR,12)+k.kes(0,15,3,15,CV)+k.kes(3,0,3,15,CV)
for i in range(1,5):
    c=CV if i==3 else YR;o+=k.nk(i,an(i),c,True,4.6)+et(k.P(i,0)[0],k.P(0,0)[1]+11,str(i),XR,11)+k.yaz(i,an(i),str(an(i)),c,-15 if i!=3 else 15,-3,12)
o51=k.svg(o,4,18,6,18)
v=[3]
while len(v)<4:v.append(2*v[-1]-1)
assert v==[3,5,9,17]
o=''
for i,a in enumerate(v):
    x=22+i*56;o+=cember((x,40),16,YR,1.8,'#dff3e7')+et(x,40,str(a),CV if i==3 else YR,14)+et(x,68,'a'+'₁₂₃₄'[i],K,13)
    if i<3:o+=yayok((x+6,23),(x+50,23),9,'·2 − 1',CV,11)
o52=svg(0,-4,212,82,o)
def kk(dogru):
    s=SD(-3,4,150,4);o=s.eksen(0,range(-3,5),(),11);c=YR if dogru else KR
    if dogru:
        for i in(1,2,3,4):o+=nokta((s.X(i),0),YR if i==3 else GRI,i==3,5 if i==3 else 3.4)
        o+=et(s.X(3),16,'3',YR,12)
    else:o+=nokta((s.X(-2.5),0),KR,True,5)+nokta((s.X(3),0),KR,True,5)+et(s.X(-2.5),16,'−5/2',KR,12)+et(s.X(3),16,'3',KR,12)
    return svg(0,-9,156,34,o)
assert 2*6.25+2.5==15
B5=kutu(5,'Dizi ve İndirgeme Bağıntısı',u5,r5,'n hep pozitif tam sayıdır.',
 (H('a_{n} = 2n² − n = 15, n = ?'),o51,'(2n + 5)(n − 3) = 0',cv('n = 3')),
 (H('a_{1} = 3, a_{n+1} = 2a_{n} − 1'),o52,'her terim öncekinden',H(f'a_{{4}} = 2 · 9 − 1 = {cv("17")}')),
 (kk(False),'n = −5/2 de olur',kk(True),'n = 1, 2, 3, …'))

# ================= 6. Aritmetik dizi =================
v=[7+4*i for i in range(5)];assert v==[7,11,15,19,23]
o,T=cubuklar(v,4,196,26,16,5.2,YR,None,12)
for i in range(4):o+=yayok((T[i][0]+4,T[i][1]-18),(T[i+1][0]-4,T[i+1][1]-18),9,'+d',CV,12)
for i in range(5):o+=et(T[i][0],208,'a'+'₁₂₃₄₅'[i],K,12)
o+=et(104,228,'11 = (7 + 15) / 2: ortanca',K,12)
ux,uy=22,5.0;x0,y0=252,196
for i,a in enumerate(v):
    o+=rc(x0+i*ux,y0-a*uy,ux,a*uy,'#dff3e7',YR)
    o+=f'<rect x="{x0+i*ux}" y="{y0-30*uy}" width="{ux}" height="{(30-a)*uy}" fill="#f1e8fb" stroke="{MOR}" stroke-width="1.3" stroke-dasharray="4 3"/>';assert 30-a==v[4-i]
assert 5*(7+23)/2==sum(v)
o+=et(x0+5*ux/2,208,'n sütun',XR,12)+okuc((x0+5*ux+12,y0-15*uy),(x0+5*ux+12,y0-30*uy),CV,2)+okuc((x0+5*ux+12,y0-15*uy),(x0+5*ux+12,y0),CV,2)
o+=et(x0+5*ux+20,y0-15*uy,'a₁ + aₙ',CV,12,'start')+et(x0+5*ux/2,34,'2 kopya = dikdörtgen',K,12)+et(x0+5*ux/2,228,'toplam: yarısı',K,12)
u6=svg(-2,16,440,222,o)
r6=H(f'a_{{n}} = a_{{1}} + (n − 1)d<br>a_{{m}} − a_{{k}} = (m − k)d<br><br>S_{{n}} = {fr("n","2")} (a_{{1}} + a_{{n}})<br><br><span style="font-size:14px">a, b, c ardışık:</span> {cv("2b = a + c")}')
assert (27-11)/4==4 and 11+18*4==83==7+19*4
X=lambda n:16+(n-1)*36
o=ln((X(1),40),(X(6),40),EKS,1.4)
for n in range(1,7):
    b=n in(2,6);o+=nokta((X(n),40),YR if b else GRI,b,5 if b else 3.6)+et(X(n),57,'a'+'₁₂₃₄₅₆'[n-1],K,12)
    if 2<=n<6:o+=yayok((X(n)+4,33),(X(n+1)-4,33),7,'+d',CV,11)
o+=et(X(2)-3,15,'11',YR,13)+et(X(6)+3,15,'27',YR,13)
o61=svg(2,2,208,64,o)
tt=list(range(4,41,3));assert len(tt)==13 and sum(tt)==286==13*44/2
o=''
xs=[14,48,82,130,164,198];lb=['4','7','10','34','37','40']
for a,b,h in((0,5,30),(1,4,20),(2,3,10)):
    assert int(lb[a])+int(lb[b])==44
    o+=f'<path d="M{xs[a]} 60 Q{(xs[a]+xs[b])/2} {60-h*2.3} {xs[b]} 60" fill="none" stroke="{CV}" stroke-width="1.8"/>'
for x,s_ in zip(xs,lb):o+=et(x,72,s_,YR,13)
o+=et(106,72,'…',K,13)+et(106,16,'44',CV,14)
o62=svg(0,6,212,76,o)
def at(d):
    c=YR if d else KR;n=5;X=lambda i:10+i*32;o=ln((X(0),30),(X(4),30),EKS,1.3)
    for i in range(n):o+=nokta((X(i),30),c,True,3.8)+et(X(i),44,'a'+'₁₂₃₄₅'[i],K,11)
    for i in range(4):o+=yayok((X(i)+3,24),(X(i+1)-3,24),6,str(i+1) if d else '',c,11)
    return svg(0,4,150,48,o)
B6=kutu(6,'Aritmetik Dizi',u6,r6,'Her adımda aynı sayı eklenir.',
 (H('a_{2} = 11, a_{6} = 27, a_{20} = ?'),o61,'4d = 16 → d = 4',H(f'a_{{20}} = 11 + 18 · 4 = {cv("83")}')),
 ('4 + 7 + 10 + … + 40',o62,'(40 − 4) ÷ 3 + 1 = 13 terim',f'13 · 44 ÷ 2 = {cv("286")}'),
 (at(False),H('a_{5} = a_{1} + 5d'),at(True),H('4 adım: a_{5} = a_{1} + 4d')))

# ================= 7. Geometrik dizi =================
v=[3*2**i for i in range(6)];assert v[2]==12 and v[5]==96
o,T=cubuklar(v,4,204,26,14,1.62,YR,None,12)
for i in range(5):o+=yayok((T[i][0]+3,T[i][1]-18),(T[i+1][0]-(6 if i<3 else 15),T[i+1][1]-(18 if i<3 else 8)),8 if i<3 else 4,'' if i>2 else '×r',CV,12)
o+=et(T[5][0]-36,T[5][1]+14,'×r',CV,12)
for i in range(6):o+=et(T[i][0],216,'a'+'₁₂₃₄₅₆'[i],K,12)
X=lambda n:282+n*24;Y=lambda a:196-a*1.62
o+=okuc((282,196),(420,196),EKS,1.4)+okuc((282,196),(282,24),EKS,1.4)
g=[3*2**i for i in range(6)];a=[3+3*i for i in range(6)]
o+=cizgi([(X(i),Y(q)) for i,q in enumerate(g)],YR,1.6)+cizgi([(X(i),Y(q)) for i,q in enumerate(a)],MOR,1.6,'5 3')
for i in range(6):o+=nokta((X(i),Y(g[i])),YR,True,4)+nokta((X(i),Y(a[i])),MOR,False,3.6)
o+=et(340,62,'2 katı:',YR,12)+et(340,77,'geometrik',YR,12)+et(352,212,'3 fazlası: aritmetik',MOR,12)
u7=svg(-2,14,442,214,o)
r7=H(f'a_{{n}} = a_{{1}} · r^{{n−1}}<br>a_{{m}} = a_{{k}} · r^{{m−k}}<br><br>S_{{n}} = a_{{1}} · {fr("r<sup>n</sup> − 1","r − 1")}<br><br><span style="font-size:14px">a, b, c ardışık:</span> {cv("b² = ac")}')
assert 96/12==2**3 and 96*4==384==3*2**7
X=lambda n:14+(n-3)*37
o=ln((X(3),40),(X(8),40),EKS,1.4)
for n in range(3,9):
    b=n in(3,6,8);o+=nokta((X(n),40),CV if n==8 else YR if b else GRI,b,5 if b else 3.6)+et(X(n),57,'a'+'₃₄₅₆₇₈'[n-3],K,12)
    if n<8:o+=yayok((X(n)+4,33),(X(n+1)-4,33),7,'×2',CV,11)
o+=et(X(3),74,'12',YR,13)+et(X(6),74,'96',YR,13)+et(X(8),74,'384',CV,13)
o71=svg(0,6,214,78,o)
q=[4*3**i for i in range(5)];assert sum(q)==484==4*(3**5-1)//2 and q==[4,12,36,108,324]
o,T=cubuklar(q,8,104,30,12,.27,YR,None,12)
o72=svg(0,0,214,108,o)
def alan(d):
    if d:return svg(-2,-2,52,52,rc(0,0,46,46,'#dff3e7',YR)+et(23,23,'10×10',YR,11))
    return svg(-2,-2,122,26,rc(0,0,115,18.4,'#fde3e3',KR)+et(57,9.2,'4 × 25',KR,11))
assert yakin(46*46,115*18.4) and 10*10==4*25
B7=kutu(7,'Geometrik Dizi',u7,r7,'Her adımda aynı sayıyla çarpılır.',
 (H('a_{3} = 12, a_{6} = 96, a_{8} = ?'),o71,H('r^{3} = 96 ÷ 12 = 8 → r = 2'),H(f'a_{{8}} = 96 · 2^{{2}} = {cv("384")}')),
 (H('4 + 12 + 36 + …, S_{5} = ?'),o72,H(f'r = 3, S_{{5}} = 4 · {fr("3<sup>5</sup> − 1","3 − 1")}'),f'= 4 · 121 = {cv("484")}'),
 (alan(False),'4, x, 25 geometrik:<br>x = 29/2',alan(True),'x² = 100 → x = 10<br>(terimler pozitif)'))

# ================= 8. Toplam–fark ve iki kat açı =================
O=(10,118);A=O;p0=kutup(O,150,0);p1=kutup(O,150,25);p2=kutup(O,128,60)
assert yakin(derece(O,p0,p1)+derece(O,p1,p2),60,1e-6)
o=yay(O,p0,p1,52,XR)+yay(O,p1,p2,40,MOR)+ln(O,p0,K,2.4)+ln(O,p1,K,2.4)+ln(O,p2,K,2.4)
o+=et(*kutup(O,66,12),'a',XR,16)+et(*kutup(O,54,42),'b',MOR,16)
q0,q1=kutup(O,104,2),kutup(O,104,58)
o+=f'<path d="M{q0[0]:.1f} {q0[1]:.1f} A104 104 0 0 0 {q1[0]:.1f} {q1[1]:.1f}" fill="none" stroke="{CV}" stroke-width="2.4"/>'+et(*kutup(O,130,42),'a + b',CV,14)
tab=[('x','30°','45°','60°'),('sin','½','√2/2','√3/2'),('cos','√3/2','√2/2','½'),('tan','√3/3','1','√3')]
dg={'½':.5,'√2/2':2**.5/2,'√3/2':3**.5/2,'√3/3':3**.5/3,'1':1,'√3':3**.5}
for d,j in zip((30,45,60),range(1,4)):assert all(yakin(dg[tab[i][j]],fn(math.radians(d))) for i,fn in((1,math.sin),(2,math.cos),(3,math.tan)))
for i,sat in enumerate(tab):
    for j,s_ in enumerate(sat):
        x=226+(0 if j==0 else 44+(j-1)*54);w=44 if j==0 else 54
        o+=rc(x,8+i*28,w,28,'#e6eaff' if i==0 or j==0 else '#fff','#8b9be0')+et(x+w/2,22+i*28,s_,K,12)
a_,b_=f'<tspan fill="{XR}">a</tspan>',f'<tspan fill="{MOR}">b</tspan>'
fo=[f'sin ({a_} ± {b_}) = sin {a_} cos {b_} ± cos {a_} sin {b_}',f'cos ({a_} ± {b_}) = cos {a_} cos {b_} ∓ sin {a_} sin {b_}',f'tan ({a_} ± {b_}) = (tan {a_} ± tan {b_}) ÷ (1 ∓ tan {a_} · tan {b_})']
for i,s_ in enumerate(fo):o+=rc(0,134+i*34,434,30,'#f4f6ff','#b9c7fb',6)+et(217,149+i*34,s_,K,14)
for a,b in((.4,.3),(1.1,.5)):
    for s_ in(1,-1):
        assert yakin(math.sin(a+s_*b),math.sin(a)*math.cos(b)+s_*math.cos(a)*math.sin(b)) and yakin(math.cos(a+s_*b),math.cos(a)*math.cos(b)-s_*math.sin(a)*math.sin(b)) and yakin(math.tan(a+s_*b),(math.tan(a)+s_*math.tan(b))/(1-s_*math.tan(a)*math.tan(b)))
u8=svg(-2,-2,440,240,o)
r8=H(f'<span style="font-size:16px">sin 2x = 2 sin x cos x<br><br>cos 2x = cos²x − sin²x<br>= 2cos²x − 1<br>= 1 − 2sin²x<br><br>tan 2x = {fr("2 tan x","1 − tan²x")}</span>')
def dik(x,y,a,b,s,et_,ad,c):
    "dik açı sağ altta; a yatay, b düşey"
    A,B,C=(x,y),(x+a*s,y),(x+a*s,y-b*s)
    o=cok([A,B,C],'#f7f8ff',K,2)+da(B,A,C,7)+yay(A,B,C,18,c)
    return o+et((A[0]+B[0])/2,y+11,et_[0],K,12)+et(B[0]+11,(y+C[1])/2,et_[1],K,12)+et((A[0]+C[0])/2-9,(y+C[1])/2-8,et_[2],K,12)+et(*kutup(A,28,math.degrees(math.atan2(b,a))/2),ad,c,13)
assert 8**2+15**2==17**2 and 15*3-8*4==13 and 17*5==85
o81=svg(0,0,214,92,dik(6,76,15,8,5.6,('15','8','17'),'a',XR)+dik(128,76,3,4,16,('3','4','5'),'b',MOR))
assert 2*5*12==120 and 144-25==119 and yakin(math.cos(2*math.asin(5/13)),119/169)
o82=svg(0,0,170,86,dik(10,70,12,5,10.6,('12','5','13'),'x',XR))
assert yakin(math.tan(math.radians(15)),2-3**.5) and abs(1-1/3**.5-(2-3**.5))>.1
def aci15(d):
    O=(6,46);c=YR if d else KR;o=''
    p,q,r=kutup(O,84,0),kutup(O,78,30),kutup(O,50,45)
    o=(yay(O,q,r,44,c) if d else '')+ln(O,p,K,1.8)+ln(O,q,MOR,1.8,'5 3')+ln(O,r,XR,1.8)
    return svg(0,-2,150,54,o+et(q[0]+14,q[1],'30°',MOR,11)+et(r[0]+14,r[1]-1,'45°',XR,11))
B8=kutu(8,'Toplam–Fark ve İki Kat Açı',u8,r8,'b = a alırsan iki kat açı çıkar.',
 ('cos (a + b) = ?',o81,f'{fr("15","17")} · {fr("3","5")} − {fr("8","17")} · {fr("4","5")} = {cv(fr("13","85"))}'),
 ('sin 2x, cos 2x = ?',o82,f'sin 2x = 2 · {fr("5","13")} · {fr("12","13")} = {cv(fr("120","169"))}',f'cos 2x = 1 − 2 · {fr("25","169")} = {cv(fr("119","169"))}'),
 (aci15(False),'tan 15° =<br>tan 45° − tan 30°',aci15(True),'tan (45° − 30°)<br>= 2 − √3'))

# ================= 9. Trigonometrik denklem =================
o='';al=40
for ad,cx in(('sin',74),('cos',220),('tan',366)):
    O=(cx,88);R=54;c={'sin':YR,'cos':XR,'tan':MOR}[ad]
    o+=ln((cx-R-9,88),(cx+R+9,88),EKS,1.2)+ln((cx,88-R-9),(cx,88+R+9),EKS,1.2)+cember(O,R,K,1.8)
    a2={'sin':180-al,'cos':-al,'tan':180+al}[ad];p,q=kutup(O,R,al),kutup(O,R,a2);fn=getattr(math,ad)
    assert yakin(fn(math.radians(al)),fn(math.radians(a2)))
    if ad=='sin':o+=ln((cx-R-10,p[1]),(cx+R+10,p[1]),YR,2,'5 3')
    if ad=='cos':o+=ln((p[0],88-R-8),(p[0],88+R+8),XR,2,'5 3')
    o+=ln(O,p,CV,2.2)+ln(O,q,CV,2.2)+nokta(p,CV,True,5)+nokta(q,CV,True,5)
    L={'sin':((kutup(O,R+17,25),'α'),((cx-54,p[1]-13),'π − α')),'cos':((kutup(O,R+16,28),'α'),(kutup(O,R+20,-30),'−α')),'tan':((kutup(O,R+15,28),'α'),((cx-46,q[1]+15),'π + α'))}[ad]
    for (x,y),s_ in L:o+=et(x,y,s_,CV,13)
    o+=et(cx,8,f'{ad} x = {ad} α',c,14)
    o+=et(cx,166,{'sin':'+ : I ve II','cos':'+ : I ve IV','tan':'+ : I ve III'}[ad],K,12)
sat=[('sin','x = α + 2kπ','x = π − α + 2kπ'),('cos','x = α + 2kπ','x = −α + 2kπ'),('tan, cot','x = α + kπ','tan x = −1: 135°, 315°')]
for i,(a,b,c_) in enumerate(sat):
    x=2+i*146;o+=rc(x,182,142,48,'#f4f6ff','#b9c7fb',6)+et(x+71,196,b,CV,13)+et(x+71,216,c_,CV if i<2 else K,13 if i<2 else 10.5)
assert yakin(math.tan(math.radians(135)),-1) and yakin(math.tan(math.radians(315)),-1)
u9=svg(-4,-4,446,240,o)
r9='<span style="font-size:15px;line-height:23px;display:block">1. sin x = a biçimine getir<br>2. α açısını bul<br>3. genel çözümü yaz<br>4. k = 0, 1, −1, … dene<br><br>2kπ = k · 360°<br>kπ = k · 180°</span>'
Xk=lambda t:12+t*14.6;Yk=lambda v:50-v*32;d3=math.sqrt(3)/2
ks=[PI/3,2*PI/3,7*PI/3,8*PI/3];assert all(yakin(math.sin(t),d3) for t in ks) and ks[3]<4*PI
o=okuc((8,50),(206,50),EKS,1.3,6)+okuc((12,88),(12,6),EKS,1.3,6)+egri(math.sin,0,4*PI,Xk,Yk,YR)+kesik((12,Yk(d3)),(200,Yk(d3)),XR,1.8)
for t in ks:o+=nokta((Xk(t),Yk(d3)),CV,True,4.4)
for t,s_ in((2*PI,'2π'),(4*PI,'4π')):o+=ln((Xk(t),46),(Xk(t),54),EKS,1.3)+et(Xk(t)-11,41,s_,K,11)
o+=et(108,12,'√3/2',XR,12)
o91=svg(2,2,212,90,o)
O=(86,62);R=46;o=ln((28,62),(144,62),EKS,1.2)+ln((86,8),(86,114),EKS,1.2)+cember(O,R,K,1.8)
for t in(30,90,150):
    s_=math.sin(math.radians(t));assert yakin(2*s_*s_-3*s_+1,0)
    o+=ln(O,kutup(O,R,t),CV,2)+nokta(kutup(O,R,t),CV,True,4.8)
o+=et(*kutup(O,R+20,30),'30°',CV,13)+et(86+17,8,'90°',CV,13)+et(*kutup(O,R+22,150),'150°',CV,13)
o92=svg(10,0,152,114,o)
def cift(d):
    O=(40,34);R=24;c=YR if d else KR;o=ln((8,34),(72,34),EKS,1.1)+ln((40,5),(40,63),EKS,1.1)+cember(O,R,K,1.5)
    for t in((45,225) if d else (45,)):
        assert yakin(math.sin(math.radians(2*t)),1);o+=ln(O,kutup(O,R,t),c,2)+nokta(kutup(O,R,t),c,True,4.2)
    return svg(4,3,72,62,o)
B9=kutu(9,'Trigonometrik Denklem',u9,r9,'k bir tam sayıdır.',
 ('2 sin x = √3, [0, 4π)',o91,'α = π/3, k = 0 ve k = 1',cv('π/3, 2π/3, 7π/3, 8π/3')),
 ('2sin²x − 3sin x + 1 = 0',o92,'t = sin x → t = 1, t = ½',f'[0°, 360°): {cv("30°, 90°, 150°")}'),
 (cift(False),'sin 2x = 1:<br>x = 45°',cift(True),'2x = 90°, 450°<br>x = 45°, 225°','yan'))

# ================= 10. Dönüşümler =================
k=KD(-3.9,3.9,-3.9,3.9,29);o=k.taban()+kesik(k.P(-3.7,-3.7),k.P(3.7,3.7),YR,1.6,'6 4')+kesik(k.P(-3.7,3.7),k.P(3.7,-3.7),MOR,1.6,'2 3')
don=[('x ekseni',lambda x,y:(x,-y),'(x, −y)'),('y ekseni',lambda x,y:(-x,y),'(−x, y)'),('orijin (180°)',lambda x,y:(-x,-y),'(−x, −y)'),('y = x',lambda x,y:(y,x),'(y, x)'),('y = −x',lambda x,y:(-y,-x),'(−y, −x)'),('90° ↺',lambda x,y:(-y,x),'(−y, x)'),('90° ↻',lambda x,y:(y,-x),'(y, −x)')]
P0=(3,1);gor=[f(*P0) for _,f,_ in don];assert len(set(gor+[P0]))==8 and gor==[(3,-1),(-3,1),(-3,-1),(1,3),(-1,-3),(-1,3),(1,-3)]
o+=k.nk(3,1,CV,True,6)+k.yaz(3,1,'P(3, 1)',CV,-4,-15,12)
for i,(x,y) in enumerate(gor):
    p=k.P(x,y);o+=cember(p,9,XR,1.8,'#fff')+et(p[0],p[1],str(i+1),XR,12)
s_=f'<g transform="translate(2,2)">{o}</g>'
for i,(a,_,b) in enumerate(don):
    y=6+i*28;s_+=rc(250,y,186,28,'#fff' if i%2 else '#f4f6ff','#c9d0ee')+cember((264,y+14),8.5,XR,1.6,'#fff')+et(264,y+14,str(i+1),XR,11)+et(279,y+14,a,K,12,'start')+et(430,y+14,b,CV,12,'end')
s_+=rc(250,202,186,28,'#fff0e2',CV)+et(256,216,'öteleme (a, b)',K,11,'start')+et(431,216,'(x + a, y + b)',CV,11,'end')
u10=svg(-2,-4,442,238,s_)
r10='<span style="font-size:15px">doğrunun x eksenine<br>göre simetriği: y → −y<br>y = 3x + 2 → '+cv('y = −3x − 2')+'<br>öteleme: iki noktasını taşı<br><br>T₂∘T₁: önce T₁, sonra T₂</span>'
k=KD(-5.8,5.8,-5.6,3.4,15);o=k.taban()+kesik(k.P(-5.4,-5.4),k.P(3.2,3.2),YR,1.5,'6 4')+k.kes(-5,2,2,-5,XR)
o+=yay(k.P(0,0),k.P(2,-5),k.P(5,2),22,MOR)+k.kes(0,0,2,-5,MOR)+k.kes(0,0,5,2,MOR)
o+=k.nk(-5,2,K)+k.nk(2,-5,XR)+k.nk(5,2,CV,True,5)
o+=k.yaz(-5,2,'P(−5, 2)',K,24,-14,11)+k.yaz(2,-5,'(2, −5)',XR,33,1,11)+k.yaz(5,2,'(5, 2)',CV,-12,-15,12)
assert (lambda x,y:(-y,x))(*(2,-5))==(5,2)
o101=k.svg(o)
f1,f2=lambda x:3*x+2,lambda x:3*x-3
assert f1(0)==2 and f1(1)==5 and f2(2)==3 and f2(3)==6
k=KD(-1.8,4.4,-3.6,7.4,26,10.5);o=k.taban(1,2)+k.ciz(f1,-1.7,1.7,XR)+k.ciz(f2,-.15,3.4,CV)
for a in((0,2),(1,5)):
    p,q=k.P(*a),k.P(a[0]+2,a[1]+1);o+=okuc(p,(q[0]-5,q[1]+1),MOR,1.8)+nokta(p,XR,True,4)+nokta(q,CV,True,4)
o102=k.svg(o)
def bil(d):
    k=KD(-6.8,6.8,-.4,2.4,11);c=YR if d else KR;o=okuc(k.P(-6.8,0),k.P(6.8,0),EKS,1.1,5)+okuc(k.P(0,-.4),k.P(0,2.4),EKS,1.1,5)
    T1,T2=lambda p:(-p[0],p[1]),lambda p:(p[0]+4,p[1])
    A=(2,1);b=T1(A) if d else T2(A);s=T2(b) if d else T1(b);assert s==((2,1) if d else (-6,1))
    if d:o+=yayok(k.P(*A),(k.P(*b)[0]+4,k.P(*b)[1]-3),7,'',GRI,10,1.4)+okuc((k.P(*b)[0]+4,k.P(*b)[1]+5),(k.P(*s)[0]-3,k.P(*s)[1]+5),c,1.8,6)
    else:o+=okuc(k.P(*A),(k.P(*b)[0]-3,k.P(*b)[1]),GRI,1.6,6)+yayok((k.P(*b)[0],k.P(*b)[1]-3),(k.P(*s)[0]+3,k.P(*s)[1]-4),8,'',c,10,1.8)
    ust='' if d else et(75,-20,'T₁: y ekseni, T₂: (4, 0)',K,11)
    return svg(-6 if not d else -2,-12 if d else -27,164 if not d else 156,42 if d else 58,ust+o+nokta(k.P(*A),K,True,3.6)+nokta(k.P(*b),GRI,True,3.4)+(nokta(k.P(*s),c,False,6) if d else nokta(k.P(*s),c,True,4.4)))
B10=kutu(10,'Öteleme, Simetri, Dönme',u10,r10,'Sıra değişirse sonuç değişebilir.',
 ('önce y = x, sonra 90° ↺',o101,'(−5, 2) → (2, −5)',f'(−y, x) → {cv("(5, 2)")}'),
 ('y = 3x + 2, ötele: (2, 1)',o102,'(0, 2) → (2, 3), eğim 3',cv('y = 3x − 3')),
 (bil(False),'T₂∘T₁ için önce T₂:<br>(2, 1) → (6, 1) → (−6, 1)',bil(True),'önce T₁:<br>(2, 1) → (−2, 1) → (2, 1)'))

yaz_sayfa(D,'12. Sınıf Matematik','12-sinif-matematik-1-donem-2-yazili',[B1,B2,B3,B4,B5,B6,B7,B8,B9,B10],
 'Üstel ve logaritma • Denklem ve eşitsizlik • Modeller • Diziler • Toplam–fark ve iki kat açı • Trigonometrik denklem • Dönüşümler')
print('assert tamam')
