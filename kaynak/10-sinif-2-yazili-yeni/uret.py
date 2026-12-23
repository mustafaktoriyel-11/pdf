"""10. Sınıf 1. Dönem 2. Yazılı konu özeti (şekil ağırlıklı). Kullanım: python3 uret.py  ->  konu-ozeti.html"""
import os,sys,math
D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(D,'..','yazili-akis'))
from grafik import *
from sekil import da
bolen=lambda n:[d for d in range(1,n+1) if n%d==0]

# ========== 1. Asal çarpanlar ==========
assert 2*3*3*5==90 and len(bolen(90))==2*3*2==12
def dal(p,q):return ln((p[0],p[1]+13),(q[0],q[1]-14),GRI,1.6)
def yuvar(p,s,asal):return f'<circle cx="{p[0]}" cy="{p[1]}" r="13" fill="{"#fdeadb" if asal else "#fff"}" stroke="{CV if asal else XR}" stroke-width="1.8"/>'+et(*p,s,CV if asal else XR,13)
N=[((70,0),'90',0),((38,42),'2',1),((100,42),'45',0),((68,84),'3',1),((130,84),'15',0),((98,126),'3',1),((160,126),'5',1)]
o=''.join(dal(N[a][0],N[b][0]) for a,b in((0,1),(0,2),(2,3),(2,4),(4,5),(4,6)))+''.join(yuvar(*n) for n in N)
for x,p,us in((232,'2',(0,1)),(305,'3',(0,1,2)),(378,'5',(0,1))):
    for i,k in enumerate(us):o+=rc(x-22,14+i*31,44,25,'#eef1ff',XR,6)+et(x,26.5+i*31,p+str(k).translate(UST),XR,14)
    o+=et(x,126,f'{len(us)} seçim',CV,13)
for x in(268.5,341.5):o+=et(x,56,'×',K,17)
f1=svg(18,-16,400,158,o)
b150=bolen(150);assert len(b150)==12 and 150==2*3*5**2 and len([d for d in b150 if d%2==0])==6
o='';X=lambda i:7+i*18.3+(6 if i==11 else 0)
for i in range(6):
    a,b=X(i),X(11-i);h=(b-a)*.27;o+=f'<path d="M{a:.1f} -11 C{a:.1f} {-11-h*1.2:.1f} {b:.1f} {-11-h*1.2:.1f} {b:.1f} -11" fill="none" stroke="{XR if i%2 else MOR}" stroke-width="1.5"{"" if i%2 else " stroke-dasharray=\'4 3\'"}/>'
for i,d in enumerate(b150):o+=et(X(i),0,str(d),K,10)
o11=svg(-4,-62,228,72,o)
o=''
tek=[d for d in b150 if d%2]
for i,d in enumerate(tek):
    x=22+i*36;o+=et(x,0,str(d),K,13)+okuc((x,11),(x,31),CV,1.8,6)+et(x,43,str(2*d),CV,13)
assert sorted(2*d for d in tek)==[d for d in b150 if d%2==0]
o12=svg(0,-12,226,66,o)
def cip(ys,c):
    return svg(0,-13,124,26,''.join(et(20+i*42,0,s,c,16)+(et(41+i*42,0,'·',K,16) if i<2 else '') for i,s in enumerate(ys)))
B1=kutu(1,'Asal Çarpanlar ve Bölen Sayısı',f1,f'90 = 2{cv("¹")} · 3{cv("²")} · 5{cv("¹")}<br><br>{cv("2 · 3 · 2")} = 12 bölen','Üsleri 1 artır, çarp.',
 ('150’nin kaç böleni var?',o11,'150 = 2 · 3 · 5²',f'2 · 2 · 3 = {cv("12 bölen")}'),
 ('kaçı çift?',o12,'tek bölenler (3 · 5²): 2 · 3 = 6',f'12 − 6 = {cv("6 çift bölen")}'),
 (cip('112',KR),'150 için: üsleri çarp',cip('223',YR),'üsleri 1 artırıp çarp'))

# ========== 2. EBOB ve EKOK ==========
assert math.gcd(84,126)==42 and 126//42*84//42==6 and math.lcm(15,20)==60
u=1.18;o=''
for i in range(3):
    for j in range(2):o+=rc(24+i*42*u,j*42*u,42*u,42*u,'#e3e8ff' if (i+j)%2 else '#f7f8ff',XR)
o+=et(24+21*u,21*u,'42',CV,15)+et(24+63*u,-12,'126',K,13)+et(9,42*u,'84',K,13)
o+=et(24+63*u,84*u+18,'EBOB = 42 → 6 karo',CV,13)
s=SD(0,60,190,8);q=lambda v:s.X(v)+214
for y,k,c,ad in((8,15,XR,'15 sn'),(62,20,MOR,'20 sn')):
    o+=ln((q(0),y),(q(60),y),c,2.6,'' if k==15 else '7 4')
    for v in range(0,61,k):o+=nokta((q(v),y),CV if v in(0,60) else c,True,6 if v in(0,60) else 4.5)
    for v in range(k,60,k):o+=et(q(v),y+16,str(v),c,11)
    o+=et(q(30),y-13,ad,c,12)
for v in(0,60):o+=ln((q(v),-4),(q(v),78),CV,1.4,'3 3')
o+=et(q(0),88,'0',CV,13)+et(q(60),88,'60',CV,13)+et(q(30),84*u+18,'EKOK = 60 saniye',CV,13)
f2=svg(-3,-22,426,150,o)
a_,v=usler((84,126),(2,3,7),min);assert v==42
b_,v=usler((8,12,14),(2,3,7),max);assert v==168
assert 84*126==42*math.lcm(84,126)==42*252 and 8*12*14!=math.gcd(8,12,14)*168
def carp(s,c):return svg(0,-12,206,24,et(103,0,s,c,13))
B2=kutu(2,'EBOB ve EKOK',f2,f'{x_("EBOB")}: eşit parça<br>{y_("EKOK")}: yine birlikte<br><br>a · b =<br>EBOB · EKOK','Son eşitlik yalnız iki sayı için.',
 ('EBOB(84, 126) = ?',a_,'ortak olanın küçük üssü',f'2 · 3 · 7 = {cv("42")}'),
 ('EKOK(8, 12, 14) = ?',b_,'hepsinin büyük üssü',f'2³ · 3 · 7 = {cv("168")}'),
 (carp('8 · 12 · 14 = 2 · 168',KR),'üç sayıda da geçerli',carp('84 · 126 = 42 · 252',YR),'yalnız iki sayıda'))

# ========== 3. Bölünebilme ve kalan ==========
n=3960;assert all(n%k==0 for k in(2,3,4,5,8,9,10,11)) and 60%4==0 and 960%8==0 and 3+9+6+0==18 and 3-9+6-0==0
o='';g=GRI
for i,(ad,r,ac) in enumerate((('2, 5, 10',(0,0,0,CV),'son rakam: 0'),('4',(0,0,XR,XR),'60 = 4 · 15'),('8',(0,YR,YR,YR),'960 = 8 · 120'),('3, 9',(MOR,)*4,'3 + 9 + 6 + 0 = 18'),('11',(XR,CV,XR,CV),'3 − 9 + 6 − 0 = 0'))):
    y=i*41;c=[t for t in r if t][0];o+=et(38,y+15,ad,K,16)+karo(84,y,'3960',r)+et(232,y+15,ac,c,14,'start')
f3=svg(-2,-3,430,202,o)
assert 60//4==15 and 960//8==120
va=[a for a in range(10) if (5000+100*a+47)%3==0];assert va==[2,5,8]
s=SD(0,9,222,8)
o=karo(47,-74,['5','a','4','7'],(None,CV,None,None),30,16)+s.eksen(0,range(10),range(10),11)+''.join(nokta((s.X(v),0),CV,True,5.5) for v in va)
o31=svg(0,-78,228,104,o)
sn=[v for v in range(100) if v%6==5 and v%8==7];assert sn[:2]==[23,47]
s=SD(0,24,222,10);o=ln((s.X(24),-74),(s.X(24),0),GRI,1.3,'3 3')
for y,k,c in((-58,6,XR),(-24,8,MOR)):
    o+=ln((s.X(0),y),(s.X(24),y),c,2.4,'' if k==6 else '7 4')
    for v in range(0,25,k):o+=nokta((s.X(v),y),c)
    for v in range(0,24,k):o+=et(s.X(v+k/2),y-11,str(k),c,11)
o+=s.eksen(6,(0,),(0,),11)+nokta((s.X(23),6),CV,True,5)+et(s.X(23)-2,24,'23',CV,13)+et(s.X(24)-1,-83,'24',K,12)
o32=svg(0,-92,228,126,o)
assert 12%4==0 and 12%6==0 and 12%24 and math.lcm(4,6)==12
def kr(s1,s2,s3,c):return svg(0,-18,190,40,karo(6,-14,[s1,s2],(XR,MOR),28,14)+okuc((76,0),(108,0),K,2,8)+karo(116,-14,[s3],(c,),34,15))
B3=kutu(3,'Bölünebilme ve Kalan',f3,f'3’e ve 8’e<br>bölünüyorsa<br>↓<br>{cv("24’e bölünür")}','Çünkü 3 ile 8 aralarında asal.',
 ('5a47, 3’e bölünüyor',o31,'a rakam','5 + a + 4 + 7 = 16 + a',f'a ∈ {cv("{2, 5, 8}")}'),
 ('en küçük N = ?',o32,'6 ile kalan 5, 8 ile kalan 7','N + 1 = EKOK(6, 8) · k = 24k',f'N = {cv("23, 47, …")}'),
 (kr('4','6','24',KR),'çarpımına bölünür',kr('4','6','12',YR),'aralarında asal değil:<br>EKOK’a bölünür'))

# ========== 4. Fonksiyon olma ==========
o=oksema('abc','123',((0,0),(1,0),(2,2)),206,176,0,0,('A: tanım','B: değer'),(0,2),z=17,rx=38)+et(103,196,'görüntü: {1, 3}',CV,13)
g=KD(-2.4,2.8,-1,4.6,33,33)
Q=lambda x:x*x-.4;ic=g.taban()+g.kes(1.4,-1,1.4,4.4,CV)+ln(g.P(1.4,-1),g.P(1.4,4.4),CV,2.2,'7 4')+g.ciz(Q,-2.2,2.2)+g.yaz(1.4,Q(1.4),'1 nokta',CV,36,0,12)+g.nk(1.4,Q(1.4),CV,True,6)
f4=f'<div class="uclu" style="align-items:center">{svg(-2,-22,212,232,o)}{g.svg(ic,4,20)}</div>'
f_=lambda x:x*x-3*x;assert [f_(x) for x in range(4)]==[0,-2,-2,0]
o41=svg(0,-20,226,150,oksema(['0','1','2','3'],['0','−2'],((0,0),(3,0),(1,1),(2,1)),200,128,13,0,('x','f(x)'),(0,1),z=13,rx=30))
o42=svg(0,-20,226,150,oksema('ab','123',((0,0,KR),(0,1,KR),(1,2)),200,128,13,0,('A','B'),z=13,rx=30))
def gel(d):return svg(0,0,150,66,oksema('ab','1',((0,0),(1,0)),130,62,10,2,None,z=12,rx=20)) if not d else svg(0,0,150,66,oksema('a','12',((0,0,KR),(0,1,KR)),130,62,10,2,None,z=12,rx=20))
B4=kutu(4,'Fonksiyon Olma Şartı',f4,f'A’daki her {x_("x")}’ten<br>{cv("tek ok")} çıkar','Dikey doğru, grafiği tek noktada keser.',
 ('f(x) = x² − 3x, görüntü?',o41,'f(0) = f(3) = 0, &nbsp;f(1) = f(2) = −2',f'f(A) = {cv("{−2, 0}")}'),
 ('fonksiyon mu?',o42,'{(a, 1), (a, 2), (b, 3)}',f'a’dan iki ok → {cv("değil")}'),
 (gel(0),'iki ok gelemez',gel(1),'gelebilir,<br>iki ok çıkamaz'),'kisa')

# ========== 5. Bire bir, örten ==========
def uc(A,B,ok_,ac,ad,c):return f'<div class="mg">{svg(-1,-4,136,142,oksema(A,B,ok_,134,134,0,0,None,(),ac,z=15,rx=27))}<b>{ad}</b></div>'
f5='<div class="uclu">'+uc('ab','123',((0,0),(1,1)),(2,),'bire bir ✓<br>örten ✗',K)+uc('abc','12',((0,0),(1,0),(2,1)),(),'bire bir ✗<br>örten ✓',K)+uc('abc','123',((0,1),(1,0),(2,2)),(),'bire bir ✓<br>örten ✓',K)+'</div>'
P4=lambda x:x**4;assert P4(-1)==P4(1)==1
g=KD(-2.3,2.4,-.7,3,40,28)
o51=g.svg(g.taban()+g.ciz(P4,-1.3,1.3)+ln(g.P(-2.2,1),g.P(2.1,1),CV,2.2,'7 4')+g.nk(-1,1,CV,True,5.5)+g.nk(1,1,CV,True,5.5)+g.yaz(-1,0,'−1',XR,0,12,12)+g.yaz(1,0,'1',XR,0,12,12),4,16)
Z=[(-2,2),(0,-1),(2,3),(4,1)]
def parca(N):
    def f(x):
        for (a,b),(c,d) in zip(N,N[1:]):
            if a<=x<=c:return b+(d-b)*(x-a)/(c-a)
    return f
E_=parca(Z);assert E_(-2)==E_(1.5)==E_(3)==2
def eski(ek,c=YR,uy=20):
    g=KD(-3.6,5,-1.9,3.9,23,uy)
    return g.svg(g.taban()+ek(g)+g.ciz(E_,-2,4,c,kir=(0,2))+g.nk(-2,2)+g.nk(4,1))
def e1(g):
    o=g.kes(0,-1,-2.9,-1,YR)+g.kes(2,3,-2.9,3,YR)+ln(g.P(-2.9,-1),g.P(-2.9,3),YR,5)
    return o+g.yaz(-2.9,3,'3',YR,-9,0,12)+g.yaz(-2.9,-1,'−1',YR,0,13,12)
o52=eski(e1)
def yt(d):
    L=lambda x:3*x+1;g=KD(-2,2.4,-2,3.8,17,9.5)
    return g.svg(g.taban(xad=False)+g.ciz(L,-1,.9)+(ln(g.P(-2,2),g.P(2.2,2),CV,2.2,'6 3') if d else ln(g.P(.6,-2.2),g.P(.6,3.6),KR,2.2,'6 3'))+(g.nk(1/3,2,CV,True,4.5) if d else g.nk(.6,2.8,KR,True,4.5)),3,6,3,3)
B5=kutu(5,'Bire Bir ve Örten',f5,f'bire bir:<br>{cv("çıktılar farklı")}<br><br>örten:<br>{cv("B’de açıkta yok")}','Bire birde yatay doğru en çok bir kez keser.',
 ('f(x) = x⁴ bire bir mi?',o51,'f(−1) = f(1) = 1',f'yatay doğru 2 kez kesti → {cv("değil")}'),
 ('f örten ise B = ?',o52,'değer kümesi = görüntü kümesi',f'B = {cv("[−1, 3]")}'),
 (yt(0),'dikey doğruyla bak',yt(1),'yatay doğruyla bak:<br>3x + 1 bire bir'),'kisa')

# ========== 6. Tek ve çift ==========
def sim(f,a,p,q,yazi,yol):
    g=KD(-2.8,2.9,-4.4,4.8,33,17)
    o=g.taban()+(ln(g.P(0,-4.4),g.P(0,4.2),MOR,3,'8 5') if yol=='y' else '')+g.ciz(f,-a,a)
    o+=ln(g.P(*p),g.P(*q),CV,2,'5 4')
    if yol!='y':o+=g.nk(0,0,MOR,True,6)
    for (x,y),dx,dy in((p,*yazi[0]),(q,*yazi[1])):o+=g.yaz(x,y,f'({sayiyaz(x)}, {sayiyaz(y)})',CV,dx,dy,12)
    return g.svg(o+g.nk(*p,CV,True,5.5)+g.nk(*q,CV,True,5.5))
C3=lambda x:x**3;assert C3(-1.5)==-C3(1.5)
S2=lambda x:x*x;kub=lambda x:x**3/2;assert kub(2)==4 and kub(-2)==-4
f6='<div class="uclu">'+f'<div class="mg">{sim(S2,2.1,(-1,1),(1,1),((-35,4),(32,4)),"y")}<b>çift: {y_("x²")}</b></div>'+f'<div class="mg">{sim(kub,2.03,(-2,-4),(2,4),((41,0),(-34,12)),"o")}<b>tek: {y_("x³ / 2")}</b></div></div>'
F5=lambda x:x**5-x;F4=lambda x:x**4-3
assert all(abs(F5(-x)+F5(x))<1e-9 and F4(-x)==F4(x) for x in(.5,1,2,3))
g=KD(-2,2.1,-2,2,46,24);o61=g.svg(g.taban()+g.ciz(F5,-1.25,1.25)+g.nk(0,0,MOR,True,5)+g.nk(-1,0)+g.nk(1,0)+g.yaz(-1,0,'−1',XR,-13,-12,12)+g.yaz(1,0,'1',XR,11,12,12))
g=KD(-2.6,2.7,-3.6,2,36,17);o62=g.svg(g.taban()+ln(g.P(0,-3.6),g.P(0,1.6),MOR,2.6,'7 4')+g.ciz(F4,-1.48,1.48)+g.nk(0,-3)+g.yaz(0,-3,'−3',YR,15,-14,12))
F2=lambda x:x*x+x;assert F2(1)==2 and F2(-1)==0
def nt(d):
    g=KD(-3,2.6,-.8,3.4,19,12.5);c=YR if d else KR
    return g.svg(g.taban(xad=False)+g.ciz(F2,-2.2,1.3,c)+(g.nk(1,2,CV)+g.nk(-1,0,CV) if d else ''),3,6,3,3)
B6=kutu(6,'Tek ve Çift Fonksiyon',f6,f'çift:<br>f({x_("−x")}) = {y_("f(x)")}<br><br>tek:<br>f({x_("−x")}) = {y_("−f(x)")}','Tanım kümesi de 0’a göre simetrik olmalı.',
 ('f(x) = x⁵ − x',o61,'f(−x) = −x⁵ + x = −f(x)',f'{cv("tek")} (orijine göre simetrik)'),
 ('f(x) = x⁴ − 3',o62,'f(−x) = x⁴ − 3 = f(x)',f'{cv("çift")} (y eksenine göre simetrik)'),
 (nt(0),'x² + x: çift',nt(1),'f(1) = 2, f(−1) = 0:<br>ne tek ne çift'),'kisa')

# ========== 7. Grafikten okuma ==========
R=[(-4,0),(-2,-2),(1,4),(5,0)];r_=parca(R)
assert r_(-1)==0 and max(p[1] for p in R)==4 and min(p[1] for p in R)==-2
g=KD(-5.4,6.2,-2.9,5,34,24)
o=g.taban()+g.kes(1,4,0,4,YR)+g.kes(-2,-2,0,-2,YR)
o+=g.ciz(r_,-4,-2,MOR,3,'8 5')+g.ciz(r_,-2,1,YR,3.4)+g.ciz(r_,1,5,MOR,3,'8 5')
o+=g.nk(-4,0,K,False,5)+g.nk(-1,0,XR,True,5)+g.nk(5,0,XR,True,5)
o+=g.yaz(1,4,'en büyük: 4',CV,56,-6,13)+g.yaz(-2,-2,'en küçük: −2',CV,-62,4,13)+g.yaz(-1,0,'−1',XR,13,13,13)+g.yaz(5,0,'5',XR,0,17,13)+g.yaz(-4,0,'−4',XR,0,-17,13)
o+=g.yaz(-.5,1,'artan',YR,-33,-10,13)+g.yaz(3,2,'azalan',MOR,36,-8,13)+g.yaz(0,-2,'−2',YR,15,0,12)+g.yaz(0,4,'4',YR,-12,0,12)
f7=g.svg(o+g.nk(1,4,CV,True,6)+g.nk(-2,-2,CV,True,6))
def e2(g):return ln(g.P(-3.4,2),g.P(4.7,2),CV,2.2,'7 4')+''.join(g.kes(x,2,x,0,CV) for x in(-2,1.5,3))
g=KD(-3.6,5,-1.9,3.9,23,20)
o71=g.svg(g.taban()+e2(g)+g.ciz(E_,-2,4,kir=(0,2))+g.nk(4,1)+''.join(g.nk(x,2,CV,True,5.5) for x in(-2,1.5,3))+g.yaz(-2,0,'−2',XR,0,13,12)+g.yaz(1.5,0,'1,5',XR,0,13,12)+g.yaz(3,0,'3',XR,0,13,12)+g.yaz(0,2,'2',CV,9,-9,12))
H_=parca([(0,0),(2,40),(5,40),(7,0)]);g=KD(0,8,0,54,23,1.9)
o72=g.svg(g.taban(1,10,False)+g.kes(2,0,2,40,XR)+g.kes(5,0,5,40,XR)+g.kes(0,40,2,40,YR)+g.ciz(H_,0,7,kir=(2,5))+ln(g.P(2,40),g.P(5,40),CV,5)+g.yaz(2,0,'2',XR,0,13,12)+g.yaz(5,0,'5',XR,0,13,12)+g.yaz(7,0,'7',XR,0,13,12)+g.yaz(0,40,'40',YR,-14,0,12)+g.yaz(8,0,'t',XR,9,0,12)+g.yaz(0,54,'yükseklik',YR,36,3,11),28,16,8,22)
def enb(d):
    g=KD(-2.4,5.6,-1,4.9,14,9.5);o=g.taban(xad=False)+g.ciz(r_,-1.5,5,YR,2.4,kir=(1,))
    o+=(g.kes(1,4,0,4,CV)+g.nk(1,4,CV)+g.yaz(0,4,'4',CV,-10,0,12)) if d else (g.kes(1,4,1,0,KR)+g.nk(1,0,KR)+g.yaz(1,0,'1',KR,0,13,12))
    return g.svg(o,3,6,3,10)
B7=kutu(7,'Grafikten Okuma',f7,f'{x_("tanım: (−4, 5]")}<br>{y_("görüntü: [−2, 4]")}<br><br>{y_("artan: [−2, 1]")}<br>{x_("sıfırlar: −1 ve 5")}','Boş nokta hariç: −4 sıfır sayılmaz.',
 ('f(x) = 2 kaç çözüm?',o71,'y = 2 doğrusunu çiz',f'x = −2; 1,5; 3 → {cv("3 çözüm")}'),
 ('ne zaman sabit?',o72,f'{cv("2 ≤ t ≤ 5")} arası, 40 m','düz kısım var → bire bir değil'),
 (enb(0),'en büyük değer 1',enb(1),'en büyük değer 4<br>(x = 1’de)'),'kisa')

# ========== 8. Üçgende alan ==========
w,h=190,122;bx=70;o=ln((0,-h),(410,-h),MOR,2,'9 5')+ln((0,0),(410,0),K,1.4)
P_=[(110,-h),(215,-h),(345,-h)];BB,CC_=(bx,0),(bx+w,0)
o+=cok([P_[1],BB,CC_],'#e3e8ff',XR,3)
for p in(P_[0],P_[2]):o+=cok([p,BB,CC_],'none',GRI,2,'6 4')
o+=ln(P_[1],(215,0),YR,2.4,'5 4')+da((215,0),P_[1],CC_,9)+et(224,-50,'h',YR,16,'start')+ln(BB,CC_,XR,5)+et(bx+w/2,19,'a',XR,17)
o+=''.join(nokta(p,CV,True,5) for p in P_)+et(110,-h-16,'A₁',CV,14)+et(215,-h-16,'A',CV,14)+et(345,-h-16,'A₂',CV,14)+et(bx-14,8,'B',K,13)+et(bx+w+14,8,'C',K,13)+et(392,-h-13,'d ∥ BC',MOR,12)
f8=svg(-4,-150,426,180,o)
assert 84*3/7==36
T=[(80,-88),(8,0),(8+203,0)];Dd=(8+203*3/7,0)
o=cok([T[0],T[1],Dd],'#fdeadb',CV,2.4)+cok([T[0],Dd,T[2]],'none',K,2.4)+kose(T,'ABC',12)+et(Dd[0],14,'D',K,12)+et((T[1][0]+Dd[0])/2,13,'3k',CV,13)+et((Dd[0]+T[2][0])/2,13,'4k',K,13)+et(66,-26,'?',CV,15)
o81=svg(-10,-108,240,132,o)
ky=[(0,0),(4,1),(2,3)];al=abs(ky[1][0]*ky[2][1]-ky[2][0]*ky[1][1])/2;assert al==5==12-2-2-3
g=KD(-.4,4.4,-.4,3.4,35,35);q=g.P
o=''.join(ln(q(i,0),q(i,3),'#c9cce0',1) for i in range(5))+''.join(ln(q(0,j),q(4,j),'#c9cce0',1) for j in range(4))
o+=cok([q(0,0),q(4,0),q(4,3),q(0,3)],'none',MOR,2,'7 4')+cok([q(*p) for p in ky],'#fdeadb',CV,2.6)+et(*q(3.1,.33),'2',MOR,14)+et(*q(3.45,2.5),'2',MOR,14)+et(*q(.55,2.1),'3',MOR,14)+et(*q(2,1.35),'?',CV,17)
o82=g.svg(o,4,4,0,0)
assert abs(1.25*.6-.75)<1e-12
def dk(d,c):
    o=rc(6,-40,60,40,'#fff',K)+et(36,-20,'100',K,12)+okuc((76,-20),(100,-20),K,2,7)
    return svg(0,-43,196,46,o+rc(110,-40*.6,75,40*.6,'#fde3e3' if not d else '#dff3e7',c)+et(147,-12,'85' if not d else '75',c,13))
B8=kutu(8,'Üçgende Alan',f8,f'Alan = {fr(x_("a")+" · "+y_("h"),2)}','A, d üzerinde kaysa da alan değişmez.',
 ('A(ABC) = 84 cm²',o81,'yükseklik ortak → alanlar 3 : 4',f'A(ABD) = 84 · {fr(3,7)} = {cv("36 cm²")}'),
 ('kareli zemin',o82,'dikdörtgen − köşe üçgenleri',f'12 − (2 + 2 + 3) = {cv("5 br²")}'),
 (dk(0,KR),'taban %25 ↑, h %40 ↓:<br>%15 azalır',dk(1,YR),'1,25 · 0,6 = 0,75:<br>%25 azalır'),'kisa')

# ========== 9. Sinüs, kosinüs ==========
T=aciT(68,64,48,185);A,B,C=T;G=mer(T)
o=''.join(yay(T[i],T[(i+1)%3],T[(i+2)%3],22,c,m) for i,c,m in((0,XR,3),(1,YR,2),(2,CV,1)))
o+=ln(B,C,XR,3.6)+ln(C,A,YR,3.6)+ln(A,B,CV,3.6)+kose(T,'ABC',15)+kenar(B,C,G,'a',XR,14,17)+kenar(C,A,G,'b',YR,14,17)+kenar(A,B,G,'c',CV,14,17)
ucg_=kutuk(T,o,20,18,22,26)
q3=math.sqrt(3)/2;q2=math.sqrt(2)/2
for d,s_,c_ in((30,.5,q3),(45,q2,q2),(60,q3,.5),(90,1,0),(120,q3,-.5),(150,.5,-q3)):assert abs(math.sin(math.radians(d))-s_)<1e-9 and abs(math.cos(math.radians(d))-c_)<1e-9
sat=[('','sin','cos'),('30°','1/2','√3/2'),('45°','√2/2','√2/2'),('60°','√3/2','1/2'),('90°','1','0'),('120°','√3/2','−1/2'),('150°','1/2','−√3/2')]
o=''
for i,r in enumerate(sat):
    y=i*26;o+=rc(0,y,186,26,'#e3e8ff' if i==0 else '#fff' if i%2 else '#f7f8ff','#c9cce0')
    for j,s_ in enumerate(r):o+=et(30+j*60,y+13,s_,KR if s_[:1]=='−' else XR if i==0 or j==0 else K,13)
f9=f'<div class="uclu" style="align-items:center">{ucg_}{svg(-2,-2,190,186,o)}</div>'
assert abs(8*.5/q2-4*math.sqrt(2))<1e-9 and 49+64-2*7*8*(-.5)==169 and abs(.5*7*8*q3-14*math.sqrt(3))<1e-9 and 49+64-56==57
T=aciT(45,30,105,190);A,B,C=T;G=mer(T)
o91=kutuk(T,yay(A,B,C,20,XR,3)+yay(B,A,C,26,YR,2)+cok(T,'none',K,2.4)+aciyaz(A,B,C,'45°',36,XR,12)+aciyaz(B,A,C,'30°',44,YR,12)+kenar(B,C,G,'8',XR,12,15)+kenar(C,A,G,'b = ?',CV,15,14)+kose(T,'ABC',12),18,48,18,24)
def acili_(b,c,d,u):return tri(c,b,math.sqrt(b*b+c*c-2*b*c*math.cos(math.radians(d))),u,0,0)
T=acili_(7,8,120,15.5);A,B,C=T;G=mer(T);assert abs(math.dist(B,C)/15.5-13)<1e-9 and abs(derece(A,B,C)-120)<1e-9
o92=kutuk(T,yay(A,B,C,14,XR,2)+cok(T,'none',K,2.4)+et(A[0],A[1]+29,'120°',XR,12)+kenar(A,B,G,'8',K,11,14)+kenar(C,A,G,'7',K,11,14)+kenar(B,C,G,'a = ?',CV,13,14)+kose(T,'ABC',12),18,18,20,26)
def bc(d,c):
    r=34;o=okuc((-46,0),(50,0),EKS,1.3)+okuc((0,6),(0,-44),EKS,1.3);p=lambda t,k=r:(k*math.cos(math.radians(t)),-k*math.sin(math.radians(t)))
    o+=f'<path d="M{r} 0 A{r} {r} 0 0 0 {-r} 0" fill="none" stroke="{GRI}" stroke-width="1.3"/>'
    t=120 if d else 60;o+=ln((0,0),p(t),c,2.4)+ln(p(t),(p(t)[0],0),GRI,1.2,'3 2')+ln((0,0),(p(t)[0],0),c,4.5)+et(p(t)[0]+(-14 if d else 14),p(t)[1]-7,f'{t}°',c,11.5)
    return svg(-60,-50,124,60,o)
B9=kutu(9,'Sinüs, Kosinüs ve Alan',f9,f'<span style="font-size:17px">{fr(x_("a"),"sin A")} = {fr(y_("b"),"sin B")} = {fr(cv("c"),"sin C")}</span><br><br><span style="font-size:15.5px;white-space:nowrap">{x_("a²")} = {y_("b²")} + {cv("c²")} − 2{y_("b")}{cv("c")}·cos A</span><br><br><span style="font-size:17px">Alan = {fr(1,2)}{y_("b")}{cv("c")}·sin A</span>','İki kenar ve aradaki açı: kosinüs.',
 ('b = ?',o91,f'{fr(8,"sin 45°")} = {fr("b","sin 30°")}',f'b = {cv("4√2")}'),
 ('a = ? &nbsp;Alan = ?',o92,f'a² = 49 + 64 + 56 → {cv("a = 13")}',f'Alan = {fr(1,2)}·7·8·{fr("√3",2)} = {cv("14√3")}'),
 (bc(0,KR),'cos 120° = 1/2',bc(1,YR),'cos 120° = −1/2'),'kisa')

# ========== 10. Çapraz tablo ==========
assert 30+20==50 and 10+30==40 and 30/50==.6 and 10/40==.25
o='';X0=[0,150,276];W_=[150,126,126]
for i,r in enumerate((('','9. sınıf','10. sınıf'),('servis kullanır','30','10'),('kullanmaz','20','30'),('toplam','50','40'))):
    for j,s_ in enumerate(r):
        v=j>0 and i in(1,3);c=(XR if j==1 else MOR);o+=rc(X0[j],i*42,W_[j],42,'#e3e8ff' if i==0 else ('#eef1ff' if j==1 else '#f1e8fb') if v else '#fff','#b9c0e6')
        o+=et(X0[j]+W_[j]/2,i*42+21,s_,c if i==0 or v else K,14 if j==0 or i==0 else 18)
for j,c,t in((1,XR,'30/50 = %60'),(2,MOR,'10/40 = %25')):o+=okuc((X0[j]+W_[j]/2,172),(X0[j]+W_[j]/2,190),c,2.2,8)+et(X0[j]+W_[j]/2,203,t,c,15)
f10=svg(-3,-3,410,220,o)
def cub(x,y0,h,p,c,ad,H=92):
    return rc(x,-H,54,H,'#f3f4fa','#b9c0e6')+rc(x,-H*p/100,54,H*p/100,c,c)+et(x+27,-H*p/100-10,f'%{p}',c,14)+et(x+27,15,ad,K,12)
o101=svg(0,-100,226,126,cub(40,0,0,60,XR,'9. sınıf')+cub(132,0,0,25,MOR,'10. sınıf')+ln((20,0),(206,0),EKS,1.4))
import random;random.seed(4)
o=''
for k in range(4):
    x=6+k*55;o+=rc(x,0,49,86,'#f7f8ff','#b9c0e6',5)+et(x+24.5,99,f'{9+k}.',K,12);se=random.sample(range(12),3)
    for m in range(12):o+=nokta((x+10+(m%3)*14.5,13+(m//3)*20),CV if m in se else '#b9bfd6',m in se,4.6)
o102=svg(0,-3,230,112,o)
def nd(d):
    if not d:return svg(0,-18,180,36,rc(4,-13,62,26,'#fff',K,5)+et(35,0,'ilişki',K,12)+okuc((70,0),(106,0),KR,2.4,8)+rc(110,-13,62,26,'#fff',KR,5)+et(141,0,'neden',KR,12))
    o=rc(4,-13,50,26,'#fff',K,5)+et(29,0,'rastgele',K,9.5)
    for y,s_,c in((-19,'etken var',YR),(19,'etken yok',MOR)):o+=okuc((57,0),(88,y),K,1.8,7)+rc(92,y-13,82,26,'#fff',c,5)+et(133,y,s_,c,11.5)
    return svg(0,-36,180,72,o)
B10=kutu(10,'Çapraz Tablo ve Yorum',f10,f'oran = {fr("hücre","sütun toplamı")}','Kişi sayısını değil, oranı karşılaştır.',
 ('ilişki var mı?',o101,'%60 ile %25 belirgin farklı',f'→ {cv("ilişki olabilir")}'),
 ('okulda anket: kime?',o102,'gönüllü ya da tek sınıf: yanlı',f'{cv("her sınıftan rastgele seç")}'),
 (nd(0),'ilişki varsa neden odur',nd(1),'neden için deney gerekir'),'kisa')

yaz_sayfa(D,'10. Sınıf Matematik','10-sinif-matematik-1-donem-2-yazili',[B1,B2,B3,B4,B5,B6,B7,B8,B9,B10],
 'Asal çarpan • EBOB–EKOK • Bölünebilme • Fonksiyon • Grafik okuma • Üçgende alan • Sinüs–kosinüs • Çapraz tablo')
print('assert: tamam')
