from ayt import *
from sympy import symbols,sqrt,Rational as R,limit,solve,integrate,diff,Abs,log,cos,sin,pi,expand,binomial,simplify,Poly,S as SS
from math import gcd,comb,factorial
E=Ay(1,'#6D3FD1',33); E.SN='AYT'; E.SURE='40 soru • 90 dakika'; E.DAG='32 matematik, 8 geometri'; a=E.a
x,k_,t_=symbols('x k t',real=True)
R3=['I','II','III']
onc=lambda *l:'<div class="onc">'+''.join(f'<div><b>{r}.</b> {cev(v)}</div>' for r,v in zip(R3,l))+'</div>'
# 1
n=sum(1 for v in range(-50,51) if abs(v-5)+abs(v+3)==8)
a('$x$ bir tam sayı olmak üzere,\n@$\\sqrt{x^2-10x+25}+|x+3|=8$\neşitliği veriliyor.','Buna göre, $x$’in alabileceği kaç farklı değer vardır?',['5','6','7','8','9'],[5,6,7,8,9].index(n))
# 2
def z(m): 
    c=0
    while m%10==0: m//=10; c+=1
    return c
n=sum(i for i in range(1,80) if z(factorial(i)+factorial(i+1))==7)
a('$n$ bir pozitif tam sayı olmak üzere,\n@$n!+(n+1)!$\nsayısının sondan 7 basamağı 0, sondan 8. basamağı ise 0’dan farklıdır.','Buna göre, $n$’nin alabileceği değerler toplamı kaçtır?',['127','150','155','158','160'],[127,150,155,158,160].index(n))
# 3
n=sum(1 for p in range(1,10) for q in range(1,p) if gcd(10*p+q,10*q+p)==p+q)
a('$AB$ ve $BA$ iki basamaklı doğal sayılar ve $A>B$ olmak üzere,\n@$\\text{EBOB}(AB,\\ BA)=A+B$\neşitliği sağlanmaktadır.'.replace('\\ ',''),'Buna göre, kaç farklı $AB$ sayısı yazılabilir?',list('45678'),[4,5,6,7,8].index(n))
# 4
n=sum(1 for r in range(1,9) for c in combinations(range(1,9),r) if min(c)==r)
a('Boştan farklı bir kümenin en küçük elemanı, kümenin eleman sayısına eşitse bu kümeye “düzenli küme” denir.\nÖrneğin, $\\{2,7\\}$ ve $\\{3,4,6\\}$ birer düzenli kümedir.','Buna göre, $\\{1,2,3,4,5,6,7,8\\}$ kümesinin kaç farklı alt kümesi düzenli kümedir?',['21','24','28','30','34'],[21,24,28,30,34].index(n))
# 5
ok=[(p,q) for p in range(1,7) for q in range(1,7) if (p*q%2==0 and not (p+q)%2) and p**q%2==0]
tr=[all((p*p+q+1)%2 for p,q in ok),all((p+q)//2%2 for p,q in ok),all((p+1)**q%2 for p,q in ok)]; assert tr==[True,False,True]
a('$a$ ve $b$ birer pozitif tam sayı olmak üzere,\n<div class="md">p: “$a·b$ çift sayıdır.”<br>q: “$a+b$ tek sayıdır.”<br>r: “$a^b$ tek sayıdır.”</div>'.replace('$a·b$',cev('$a\\cdot b$')).replace('$a+b$',cev('$a+b$')).replace('$a^b$',cev('$a^b$'))+'\nönermeleri veriliyor. $(p\\wedge q\')\\Rightarrow r\\equiv 0$ olduğuna göre,\n'+onc('$a^2+b+1$','$\\dfrac{a+b}{2}$','$(a+1)^b$'),'ifadelerinden hangileri <u>her zaman</u> tek sayıdır?',['Yalnız I','Yalnız II','I ve II','I ve III','I, II ve III'],3)
# 6
P=[(-4,0),(-2,4),(2,-4),(4,4)]
def pw(v):
    for (p,q),(r,s) in zip(P,P[1:]):
        if p<=v<=r: return F(q)+F(s-q,r-p)*(F(v)-p)
def inv(y): return {F(p)+F(r-p,s-q)*(F(y)-q) for (p,q),(r,s) in zip(P,P[1:]) if min(q,s)<=y<=max(q,s)}
n=len({v for z0 in inv(0) if -4<=z0<=4 for v in inv(z0)})
X=lambda v:180+v*34; Y_=lambda v:112-v*22
f=eks(180,112,20,345,212,6)+''.join(ln(X(p),Y_(q),X(p),112,GR,1.2,'4 4')+ln(X(p),Y_(q),180,Y_(q),GR,1.2,'4 4') for p,q in P[1:])+path('M'+'L'.join(f'{X(p)} {Y_(q)}' for p,q in P),s=M,k=3)+''.join(ci(X(p),Y_(q),4.5,T,L,1.5) for p,q in P)+tx(X(-4),130,'−4',13)+tx(X(-2),130,'−2',13)+tx(X(2),104,'2',13)+tx(X(4)+4,130,'4',13)+tx(X(3)-8,130,'3',13)+tx(168,Y_(4)+5,'4',13)+tx(166,Y_(-4)+5,'−4',13)+tx(X(4)+16,Y_(4)+5,'f',17,M)
a('$[-4,4]$ aralığında tanımlı ve doğru parçalarından oluşan $f$ fonksiyonunun grafiği verilmiştir. Grafik orijinden geçmektedir.','Buna göre, $(f\\circ f)(x)=0$ denkleminin kaç farklı kökü vardır?',['6','7','8','9','10'],[6,7,8,9,10].index(n),S(370,216,f))
# 7  f(x)=x²+cx, 9+3c=15
c=F(15-9,3); a('Tam sayılar kümesinde tanımlı bir $f$ fonksiyonu her $x$ ve $y$ tam sayısı için\n@$f(x+y)=f(x)+f(y)+2xy$\neşitliğini sağlamaktadır. $f(3)=15$ olduğu bilinmektedir.','Buna göre, $f(-4)$ değeri kaçtır?',['8','10','12','14','16'],[8,10,12,14,16].index(16-4*c))
# 8
w=(3+1j)/(1-1j); n=round((-2*w.real)*abs(w)**2)
a('$a$ ve $b$ birer gerçel sayı ve $i^2=-1$ olmak üzere,\n@$x^2+ax+b=0$\ndenkleminin köklerinden biri $\\dfrac{3+i}{1-i}$ sayısıdır.','Buna göre, $a\\cdot b$ çarpımı kaçtır?',['$10$','$6$','$5$','$-6$','$-10$'],[10,6,5,-6,-10].index(n))
# 9
qa,qb,qc,qd=symbols('qa qb qc qd'); p=qa*x**3+qb*x**2+qc*x+qd; so=solve([p.subs(x,1)+2,diff(p,x).subs(x,1),p.subs(x,-1)-2,diff(p,x).subs(x,-1)],[qa,qb,qc,qd])
a('Üçüncü dereceden gerçel katsayılı bir $P(x)$ polinomu için\n'+'<div class="md">• '+cev('$P(x)+2$ polinomu $(x-1)^2$ ile,')+'<br>• '+cev('$P(x)-2$ polinomu $(x+1)^2$ ile')+'</div>\ntam bölünebilmektedir.','Buna göre, $P(3)$ değeri kaçtır?',['12','15','18','21','24'],[12,15,18,21,24].index(p.subs(so).subs(x,3)))
# 10
n=sum(m for m in range(-20,20) if m>0 and len({2,m,5})==3 and abs(5-2)<m<7)
a('$m$ bir tam sayı olmak üzere,\n@$x^2-(m+2)x+2m=0$\ndenkleminin kökleri ile 5 sayısı, <b>çeşitkenar</b> bir üçgenin kenar uzunluklarıdır.'.replace('<b>çeşitkenar</b>','çeşitkenar'),'Buna göre, $m$’nin alabileceği değerler toplamı kaçtır?',['9','10','11','12','15'],[9,10,11,12,15].index(n))
# 11
X=lambda v:220+v*22; Y_=lambda v:196-v*18; kf=lambda v:(36-v*v)/4
f=fill(kf,-6,6,X,Y_,'#eef1ff')+crv(kf,-6,6,X,Y_,L,6)+ground(50,390,196)+ln(X(-4),Y_(5),X(4),Y_(5),T,5)+ln(X(-2),Y_(8),X(2),Y_(8),PE,5)+tx(220,Y_(5)-9,'8 m',14,G)+tx(220,Y_(8)+20,'4 m',14,PE)+dim(X(4)+0,Y_(5)+4,X(4),194,'5 m',-22,5)+dim(X(-2),Y_(8)+4,X(-2),194,'?',-13,30,PE)+dim(X(-6),222,X(6),222,'12 m',0,18)
a('Zemindeki genişliği 12 metre olan parabol biçimindeki bir kemere, zemine paralel iki kiriş yerleştirilmiştir. Uçları kemer üzerinde olan bu kirişlerden 8 metre uzunluğundakinin zeminden yüksekliği 5 metredir.','Buna göre, 4 metre uzunluğundaki kirişin zeminden yüksekliği kaç metredir?',['6','$\\dfrac{13}{2}$','7','$\\dfrac{15}{2}$','8'],[6,6.5,7,7.5,8].index(F(5,36-16)*(36-4)),S(430,244,f))
# 12
n=sum(1 for v in range(-50,51) if v!=2 and F((v*v-4*v-12)*(v-9)**2,(v-2)**2)<=0)
a('@$\\dfrac{(x^2-4x-12)\\cdot(x-9)^2}{(x-2)^2}\\le 0$','eşitsizliğini sağlayan kaç farklı $x$ tam sayısı vardır?',['6','7','8','9','10'],[6,7,8,9,10].index(n))
# 13
yak={(0,1),(1,2),(3,4),(4,5),(0,3),(1,4),(2,5)}
n=sum(1 for p in permutations(range(6)) if tuple(sorted(p[:2])) not in yak)
f=rc(40,62,320,56,W2,W1,2.4,8)+tx(200,96,'MASA',16)+''.join(rc(x0,y0,48,40,A,M,2,8)+rc(x0+4,y0+(-6 if y0<60 else 38),40,8,M,M,1,3) for x0 in(66,176,286) for y0 in(14,126))
a('Aralarında Ayşe ile Burak’ın da bulunduğu 6 kişi, karşılıklı iki kenarında üçer sandalye bulunan şekildeki masaya oturacaktır.','Ayşe ile Burak yan yana veya tam karşı karşıya <u>oturmayacağına</u> göre, bu 6 kişi masaya kaç farklı biçimde oturabilir?',['240','288','336','384','480'],[240,288,336,384,480].index(n),S(400,178,f))
# 14
n=solve(Poly(expand((x+qa)*(2*x-1)**5),x).coeff_monomial(x**4)-240,qa)[0]
a('$a$ bir gerçel sayı olmak üzere,\n@$(x+a)\\cdot(2x-1)^5$\nifadesinin açılımında $x^4$’lü terimin katsayısı 240’tır.','Buna göre, $a$ kaçtır?',['$-3$','$-2$','$-1$','$1$','$2$'],[-3,-2,-1,1,2].index(n))
# 15
p1,p2=F(3,5)*F(3,7),F(2,5)*F(2,7)
def torba(x0,kr,by,ad): 
    s=path(f'M{x0} 40h120l12 108q2 14-14 14h-116q-16 0-14-14z',TA,T,2.6)+tx(x0+60,26,ad,15)
    for i,c in enumerate([PE]*kr+['#fff']*by): s+=ci(x0+28+(i%3)*32,136-(i//3)*32,13,c,L,1.8)
    return s
f=torba(40,3,2,'A torbası')+arrow(186,100,266,100)+tx(226,88,'1 top',14)+torba(292,2,4,'B torbası')
a('A torbasında 3 kırmızı, 2 beyaz; B torbasında 2 kırmızı, 4 beyaz top vardır. A torbasından rastgele bir top çekilip rengine bakılmadan B torbasına atılıyor. Ardından B torbasından rastgele bir top çekiliyor.','B torbasından çekilen topun kırmızı olduğu bilindiğine göre, A torbasından çekilen topun da kırmızı olma olasılığı kaçtır?',['$\\dfrac{9}{35}$','$\\dfrac{4}{13}$','$\\dfrac{13}{35}$','$\\dfrac{3}{5}$','$\\dfrac{9}{13}$'],[F(9,35),F(4,13),F(13,35),F(3,5),F(9,13)].index(p1/(p1+p2)),S(450,170,f))
# 16
d=[d for d in (F(i,2) for i in range(-20,20)) if 10*23+45*d==14*23+91*d][0]; n=max(m*23+F(m*(m-1),2)*d for m in range(1,40))
a('İlk $n$ teriminin toplamı $S_n$ olan bir aritmetik dizinin ilk terimi 23’tür ve\n@$S_{10}=S_{14}$\neşitliği sağlanmaktadır.','Buna göre, $S_n$ <u>en çok</u> kaçtır?',['144','150','156','160','169'],[144,150,156,160,169].index(n))
# 17
v,s0=F(1),F(0)
for m in range(1,10): s0+=v; v*=F(m,m+2)
a('Bir $(a_n)$ dizisi için $a_1=1$ ve her $n$ pozitif tam sayısı için\n@$a_{n+1}=\\dfrac{n}{n+2}\\cdot a_n$\neşitliği sağlanmaktadır.','Buna göre, bu dizinin ilk 9 teriminin toplamı kaçtır?',['$\\dfrac{8}{5}$','$\\dfrac{17}{10}$','$\\dfrac{9}{5}$','$\\dfrac{19}{10}$','2'],[F(8,5),F(17,10),F(9,5),F(19,10),2].index(s0))
# 18
kk=[m for m in range(1,9) if 4**m-2**m==56][0]
X=lambda v:50+v*34; Y_=lambda v:186-v*42; l2=lambda v:math.log2(v)
Ax,Bx=2.0**1.75,11.3; yk=1.75*1.0; f4=lambda v:1.75*math.log(v*1.0+0)/math.log(Bx) if v>0 else 0
f=pg([(X(0),Y_(0)),(X(Ax),Y_(1.75*2)),(X(Bx),Y_(1.75*2))],'#fff1c9','none',0)
g2=lambda v:2*math.log2(v); g4=lambda v:3.5*math.log(v)/math.log(Bx)
f=pg([(X(0),Y_(0)),(X(Ax),Y_(3.5)),(X(Bx),Y_(3.5))],SA,L,2)+eks(X(0),Y_(0),24,484,212,8)+ln(X(0),Y_(3.5),X(12.2),Y_(3.5),GR,1.5,'6 4')+crv(g2,.78,4.1,X,Y_,M)+crv(g4,.7,12.2,X,Y_,PE)+ci(X(Ax),Y_(3.5),5,L)+ci(X(Bx),Y_(3.5),5,L)+tx(X(Ax)-12,Y_(3.5)-9,'A',15)+tx(X(Bx),Y_(3.5)-10,'B',15)+tx(X(12.4)+4,Y_(3.5)+5,'y = k',14,L,'start')+tx(X(4.3),Y_(4.05)+2,'y = log₂x',14,M,'start')+tx(X(6),Y_(1.0),'y = log₄x',14,PE,'start')+ln(X(6.6),Y_(1.4),X(5.6),Y_(g4(5.6))+3,PE,1.3)
a('Dik koordinat düzleminde $y=k$ doğrusu, $y=\\log_2x$ eğrisini A noktasında, $y=\\log_4x$ eğrisini B noktasında kesmektedir. $|AB|=56$ birimdir. (Şekil ölçekli çizilmemiştir.)','Buna göre, OAB üçgeninin alanı kaç birimkaredir?',['72','84','96','112','120'],[72,84,96,112,120].index(56*kk//2),S(520,216,f))
# 19
n=[q-p for p in range(2,256) for q in range(p+1,257) if p*q==256 and abs(math.log(q,p)+math.log(p,q)-10/3)<1e-9][0]
a('$1<a<b$ olmak üzere,\n@$\\log_ab+\\log_ba=\\dfrac{10}{3}$\n@$a\\cdot b=256$\neşitlikleri veriliyor.','Buna göre, $b-a$ farkı kaçtır?',['48','56','60','62','64'],[48,56,60,62,64].index(n))
# 20
aa=7;bb=3; assert limit((sqrt(x+aa)-bb)/(x**2-4),x,2)==R(1,24)
a('$a$ ve $b$ birer gerçel sayı olmak üzere,\n@$\\lim_{x\\to 2}\\dfrac{\\sqrt{x+a}-b}{x^2-4}=\\dfrac{1}{24}$\neşitliği veriliyor.','Buna göre, $a+b$ toplamı kaçtır?',['6','7','8','9','10'],[6,7,8,9,10].index(aa+bb))
# 21  3+a=-(b-1)
a('$a$ ve $b$ birer gerçel sayı olmak üzere, gerçel sayılar kümesinde\n<div class="f1">'+cev('$f(x)=$')+' <span class="pr"><b>{</b><span><span>'+cev('$3x+a$')+'</span><span>, '+cev('$x<1$')+'</span><span>'+cev('$x^2-2x+b$')+'</span><span>, '+cev('$x\\ge 1$')+'</span></span></span></div>\nbiçiminde tanımlanan $f$ fonksiyonu $x=1$ noktasında süreksiz, $|f(x)|$ fonksiyonu ise her $x$ gerçel sayısı için süreklidir.','Buna göre, $a+b$ toplamı kaçtır?',['$-2$','$-1$','$0$','$1$','$2$'],[-2,-1,0,1,2].index(1-3))
# 22
X=lambda v:70+v*52; Y_=lambda v:206-v*13.6
h=lambda v:3+2*(v-1)+(v-1)**2*.5   # f(1)=3,f'(1)=2,f'(4)=5, f(4)=13.5 -> düzelt
h=lambda v:3+2*(v-1)+F(13-9,9)*0+((v-1)**2)*(4/9)+((v-1)**2)*(v-4)*(1/27)
assert abs(h(1)-3)<1e-9 and abs(h(4)-13)<1e-9 and abs((h(4.0001)-h(3.9999))/.0002-5)<1e-3,(h(4),(h(4.0001)-h(3.9999))/.0002)
f=eks(70,206,40,370,222,4)+crv(lambda v:2*v+1,-.3,3.1,X,Y_,Y,2.4)+crv(lambda v:5*v-7,1.75,4.35,X,Y_,T,2.4)+crv(h,-.2,4.35,X,Y_,M,3.2)+''.join(ln(X(p),206,X(p),Y_(q),GR,1.2,'4 4')+ci(X(p),Y_(q),5,L)+tx(X(p),223,p,13) for p,q in((1,3),(4,13)))+tx(X(3.1)+6,Y_(7.2)+5,'y = 2x + 1',13,Y,'start')+tx(X(4.4),Y_(13.6),'y = 5x − 7',13,G,'start')+tx(X(3.35)-6,Y_(12),'f',17,M)
gg=5*(2*1+2)
a('Gerçel sayılar kümesinde türevlenebilir bir $f$ fonksiyonunun grafiğine $x=1$ ve $x=4$ apsisli noktalarında çizilen teğetler ve bu teğetlerin denklemleri şekilde verilmiştir.','$g(x)=f(x^2+f(x))$ olduğuna göre, $g\'(1)$ değeri kaçtır?',['8','10','15','20','25'],[8,10,15,20,25].index(gg),S(440,230,f))
# 23
X=lambda v:180+v*36; Y_=lambda v:88-v*2.1; h=lambda v:(v+3)*(v-1)**2*(v-4)*.72
f=eks(180,88,30,360,206,4)+crv(h,-3.42,4.42,X,Y_,M)+''.join(ci(X(v),88,5,T,L,1.5) for v in(-3,1,4))+tx(X(-3)-14,106,'−3',13)+tx(X(1),78,'1',13)+tx(X(4)+13,106,'4',13)+tx(X(4.42)+14,30,'f ′',16,M)
assert min(h(v/10) for v in range(-29,40))<0 and h(0)<0 and h(2)<0
a('Gerçel sayılar kümesinde türevlenebilir bir $f$ fonksiyonunun <b>türevinin</b> grafiği verilmiştir.'.replace('<b>','').replace('</b>','')+' $f\'$ fonksiyonunun grafiği $x$ eksenine $x=1$ noktasında teğettir.\n<div class="f">'+S(400,210,f)+'</div>\n'+onc('$f$ fonksiyonunun $x=1$ noktasında yerel ekstremumu vardır.','$f(0)>f(2)$’dir.','$f\'\'(1)=0$’dır.'.replace("''","'\\,'").replace('\\,','')),'Buna göre, yukarıdaki ifadelerden hangileri doğrudur?',['Yalnız I','Yalnız II','I ve II','II ve III','I, II ve III'],3)
# 24
f=rc(40,14,340,24,'#c9cdd6','#777',2)+''.join(ln(40+i*28,14,40+i*28,38,'#999',1) for i in range(1,12))+tx(210,32,'DUVAR',13)+rc(90,38,240,120,'#dff3e8','none',0)+''.join(ln(p,38,p,158,Y,5) for p in(90,210,330))+ln(88,158,332,158,Y,5)+dim(90,176,330,176,'x',0,18)+dim(350,40,350,158,'y',15,5)
n=min(R(108,1)/v+0 for v in [1]) and solve(diff(x+R(324)/x,x),x); n=[v+324/v for v in n if v>0][0]
a('Bir kenarı duvar olan, 108 m² alanlı dikdörtgen biçimindeki bir bahçe, duvara dik bir çitle iki eş bölmeye ayrılacaktır. Duvar kenarına çit çekilmeyecek; diğer üç kenara ve bölmelerin arasına birer sıra çit çekilecektir.','Buna göre, bu iş için <u>en az</u> kaç metre çit gerekir?',['30','36','42','45','48'],[30,36,42,45,48].index(n),S(420,200,f))
# 25
fx=x**3-6*x**2+9*x+2; assert diff(fx,x).subs(x,2)==-3 and fx.subs(x,2)==4==-3*2+10
X=lambda v:70+v*60; Y_=lambda v:186-v*22; h=lambda v:v**3-6*v*v+9*v+2
f=eks(70,186,40,380,206,6)+crv(h,-.18,4.2,X,Y_,M,3.2)+crv(lambda v:-3*v+10,.75,3.5,X,Y_,T,2.6)+ci(X(2),Y_(4),5,L)+tx(X(.85)+58,Y_(7.4)+4,'y = −3x + 10',13,G,'start')+tx(X(4.2)+14,Y_(h(4.15)),'f',17,M)
a('$a$ ve $b$ birer gerçel sayı olmak üzere,\n@$f(x)=x^3-6x^2+ax+b$\nfonksiyonunun grafiğine çizilen teğetlerden <u>eğimi en küçük</u> olanın denklemi $y=-3x+10$’dur.','Buna göre, $a+b$ toplamı kaçtır?',['11','12','13','14','15'],[11,12,13,14,15].index(9+2),S(410,212,f))
# 26
X=lambda v:60+v*40; Y_=lambda v:112-v*22
h1=lambda v:1.98*v*(3-v)*.75; h2=lambda v:(v-3)*(v-9)*(.06+.012*v)*.8
f=fill(h1,0,3,X,Y_,SA)+fill(h2,3,9,X,Y_,MV)+eks(60,112,34,470,182,6)+crv(h1,-.12,3,X,Y_)+crv(h2,3,9.8,X,Y_)+tx(X(1.5),84,'10',16)+tx(X(6.4),130,'4',16)+tx(X(3)+4,104,'3',13,L,'start')+tx(X(9)-10,104,'9',13)+tx(X(9.6)-10,60,'y = f(x)',14,M)
a('Gerçel sayılar kümesinde sürekli $f$ fonksiyonunun grafiği verilmiştir. Sarı bölgenin alanı 10 birimkare, mavi bölgenin alanı 4 birimkaredir.','Buna göre, $\\int_0^3(x\\cdot f(x^2)+2x)\\,dx$ integralinin değeri kaçtır?'.replace('\\,',''),['9','12','15','16','21'],[9,12,15,16,21].index((10-4)//2+9),S(500,190,f))
# 27
c=symbols('c'); K=6; cc=solve(integrate(6*x**2-K*x+c,(x,0,2))-K,c)[0]; fx=6*x**2-K*x+cc; assert expand(fx-(6*x**2-x*integrate(fx,(x,0,2))+fx.subs(x,1)))==0
a('Gerçel sayılar kümesinde sürekli bir $f$ fonksiyonu için\n@$f(x)=6x^2-x\\cdot\\int_0^2f(t)dt+f(1)$\neşitliği sağlanmaktadır.','Buna göre, $f(3)$ değeri kaçtır?',['31','34','37','40','43'],[31,34,37,40,43].index(fx.subs(x,3)))
# 28
m=1; ar=integrate(4*x-x**2-x*m,(x,0,3)); assert ar==R(9,2)
X=lambda v:110+v*62; Y_=lambda v:186-v*42; h=lambda v:4*v-v*v
f=fill(h,0,3,X,Y_,MV,lambda v:v)+pg([(X(0),Y_(0)),(X(3),Y_(3)),(X(3),Y_(0))],SA,'none',0)+fill(h,3,4,X,Y_,SA)+eks(110,186,70,420,206,6,False)+tx(120,203,'O',13)+crv(h,-.1,4.1,X,Y_)+crv(lambda v:v,-.4,4,X,Y_,PE,2.6)+tx(X(4)+8,203,'4',13,L,'start')+tx(X(4)+8,Y_(4)+8,'y = mx',14,PE,'start')+tx(X(3.55)+8,Y_(1.7),'y = 4x − x²',14,M,'start')
a('$y=4x-x^2$ parabolü ile $x$ ekseni arasında kalan bölge, $y=mx$ doğrusuyla şekildeki gibi mavi ve sarı iki bölgeye ayrılmıştır. Mavi bölgenin alanı $\\dfrac92$ birimkaredir.','Buna göre, sarı bölgenin alanı kaç birimkaredir?',[f'$\\dfrac{{{v}}}{{6}}$' for v in(25,29,31,35,37)],[25,29,31,35,37].index((R(32,3)-ar)*6),S(460,212,f))
# 29
u=40; D0=(60,30)
f=rc(60,30,6*u,4*u,'#f3f5fd',L,2.2)+pg([(60+2*u,30),(60,30+4*u),(60+6*u,30+4*u)],A,M,2.4)+ang((60+2*u,30),-116.6,-45,26,'α',42)+''.join(tx(p,q,s,15) for p,q,s in((46,32,'D'),(314,32,'C'),(46,198,'A'),(314,198,'B'),(140,20,'E')))+tx(100,22,'2',14,G)+tx(222,22,'4',14,G)+tx(314,115,'4',14,G)
a('ABCD bir dikdörtgen ve $E\\in[DC]$ olmak üzere, $|DE|=2$ birim, $|EC|=4$ birim, $|BC|=4$ birim ve $m(\\widehat{AEB})=\\alpha$’dır.','Buna göre, $\\tan\\alpha$ değeri kaçtır?',['3','$\\dfrac72$','4','$\\dfrac92$','5'],[3,3.5,4,4.5,5].index(round(math.tan(math.atan(.5)+math.atan(1)),6)),S(360,206,f))
# 30
xx=math.pi/4+math.asin(.5/math.sqrt(2)); assert 0<xx<math.pi/2
a('$0<x<\\dfrac{\\pi}{2}$ olmak üzere,\n@$\\sin x-\\cos x=\\dfrac12$','olduğuna göre, $\\cos 2x$ değeri kaçtır?',['$-\\dfrac34$','$-\\dfrac{\\sqrt7}{4}$','$-\\dfrac14$','$\\dfrac{\\sqrt7}{4}$','$\\dfrac34$'],[i for i,v in enumerate((-.75,-7**.5/4,-.25,7**.5/4,.75)) if abs(v-math.cos(2*xx))<1e-9][0])
# 31
r=[i for i in range(0,16*2+1) if abs(math.sin(2*i*math.pi/16)+2*math.cos(i*math.pi/16)**2)<1e-9]; assert len(r)==4
a('$0\\le x\\le 2\\pi$ olmak üzere,\n@$\\sin 2x+2\\cos^2x=0$','denklemini sağlayan $x$ değerlerinin toplamı kaçtır?',['$\\dfrac{5\\pi}{2}$','$\\dfrac{7\\pi}{2}$','$\\dfrac{9\\pi}{2}$','$5\\pi$','$\\dfrac{11\\pi}{2}$'],[F(5,2),F(7,2),F(9,2),5,F(11,2)].index(F(sum(r),16)))
# 32
def saat(cx,h_,l,t):
    s=ci(cx,96,80,'#fffdf5',L,5)+''.join(tx(cx+66*math.sin(i*math.pi/6),101-66*math.cos(i*math.pi/6),i,12) for i in range(1,13))
    e=(cx+30*math.sin(h_*math.pi/6),96-30*math.cos(h_*math.pi/6)); mx,my=(cx+e[0])/2,(46+e[1])/2
    return s+ln(cx,46,*e,T,2.2,'5 4')+ln(cx,96,cx,46,M,5)+ln(cx,96,*e,PE,7)+ci(cx,96,6,L)+tx(mx+(13 if h_==4 else -11),my+4,l,14,G)+tx(cx,198,t,15)
n=9+25-15; assert 9+25+15==49
a('Bir duvar saatinde yelkovanın uzunluğu 5 cm’dir. Saat tam 04.00’ü gösterdiğinde akrep ile yelkovanın uç noktaları arasındaki uzaklık 7 cm olmaktadır.','Buna göre, saat tam 10.00’u gösterdiğinde akrep ile yelkovanın uç noktaları arasındaki uzaklık kaç cm’dir?',[f'$\\sqrt{{{v}}}$' for v in(13,15,17,19,21)],[13,15,17,19,21].index(n),S(440,206,saat(100,4,'7','04.00')+saat(330,10,'?','10.00')))
# 33
u=17; q0=lambda p,q:(50+p*u,190-q*u); FF=(12,9); e0=(15-0)*3/9; EE=(15,5); assert math.dist(EE,FF)==5 and math.dist((0,0),FF)==15
f=pg([q0(0,0),q0(0,9),q0(12,9)],'#f3f5fd','none',0)+pg([q0(0,0),q0(15,5),q0(12,9)],SA,G,2.6)+ln(*q0(0,0),*q0(0,9),L,2.2)+ln(*q0(0,9),*q0(12,9),L,2.2)+ln(*q0(12,9),*q0(15,9),GR,1.8,'6 4')+ln(*q0(15,9),*q0(15,0),GR,1.8,'6 4')+ln(*q0(0,0),*q0(15,0),GR,1.8,'6 4')+rt(q0(12,9),q0(0,0),q0(15,5))+''.join(tx(q0(p,q)[0]+dx,q0(p,q)[1]+dy,s,15) for p,q,s,dx,dy in((0,0,'A',-13,8),(15,0,'B',13,8),(15,9,'C',13,0),(0,9,'D',-13,0),(15,5,'E',14,5),(12,9,'F',0,-9)))+tx(34,118,'9',14,G)+tx(178,209,'15',14,G)
a('Kısa kenarı 9 birim, uzun kenarı 15 birim olan dikdörtgen biçimindeki ABCD kâğıdı, [AE] boyunca katlandığında B köşesi [DC] kenarı üzerindeki F noktası ile çakışmaktadır. $(E\\in[BC])$','Buna göre, AEF üçgeninin alanı kaç birimkaredir?',['30','$\\dfrac{65}{2}$','35','$\\dfrac{75}{2}$','40'],[30,32.5,35,37.5,40].index(15*5/2),S(340,214,f))
# 34
sh=lambda P_:abs(sum(P_[i][0]*P_[(i+1)%len(P_)][1]-P_[(i+1)%len(P_)][0]*P_[i][1] for i in range(len(P_))))/2
def kes(p,q,r,s):
    d=(q[0]-p[0])*(s[1]-r[1])-(q[1]-p[1])*(s[0]-r[0]); t=((r[0]-p[0])*(s[1]-r[1])-(r[1]-p[1])*(s[0]-r[0]))/d; return (p[0]+t*(q[0]-p[0]),p[1]+t*(q[1]-p[1]))
sA=96/100; cA=math.sqrt(1-sA*sA); bc=math.sqrt(100+400-400*cA); xA=(100+bc*bc-400)/(2*bc); yA=math.sqrt(100-xA*xA)
u=300/bc; w=lambda p:(50+p[0]*u,40+(yA-p[1])*u); a0,b0,c0=(xA,yA),(0,0),(bc,0); dd=(bc/3,0); ee=((xA+bc)/2,yA/2); ff=kes(a0,dd,b0,ee)
assert abs(sh([a0,b0,c0])-96)<1e-6
A1,B1,C1,D1,E1,F1=map(w,(a0,b0,c0,dd,ee,ff)); an=lambda o,p:math.degrees(math.atan2(o[1]-p[1],p[0]-o[0]))%360
tik=lambda p,q:(lambda m,t:ln(m[0]-7*math.sin(t),m[1]+7*math.cos(t),m[0]+7*math.sin(t),m[1]-7*math.cos(t),R0,2.4))(((p[0]+q[0])/2,(p[1]+q[1])/2),math.atan2(q[1]-p[1],q[0]-p[0]))
R0='#d93a3a'
f=pg([A1,B1,C1],'#fff',L,2.4)+pg([F1,D1,C1,E1],MV,L,1.6)+ln(*A1,*D1,T,2.6)+ln(*B1,*E1,Y,2.6)+pg([A1,B1,C1],'none',L,2.4)+tik(A1,E1)+tik(E1,C1)+ang(A1,an(A1,B1),an(A1,D1),26)+ang(A1,an(A1,D1),an(A1,C1),32)+tx(A1[0],A1[1]-9,'A',15)+tx(B1[0]-13,B1[1]+6,'B',15)+tx(C1[0]+13,C1[1]+6,'C',15)+tx(D1[0],D1[1]+19,'D',15)+tx(E1[0]+8,E1[1]-10,'E',15)+tx(F1[0]-16,F1[1]-5,'F',15)+tx((A1[0]+B1[0])/2-18,(A1[1]+B1[1])/2,'10',14,G)
h_=B1[1]+26
a('ABC üçgeninde [AD] açıortay, [BE] kenarortay ve $[AD]\\cap[BE]=\\{F\\}$’dir. $|AB|=10$ birim, $|AC|=20$ birimdir. ABC üçgeninin alanı 96 birimkaredir.','Buna göre, mavi FDCE dörtgeninin alanı kaç birimkaredir?',['40','42','44','45','48'],[40,42,44,45,48].index(round(sh([ff,dd,c0,ee]))),S(400,round(h_),f))
# 35
u=16; o_=(60,206); r0=4; cc=(o_[0]+8*math.cos(math.pi/6)*u,o_[1]-4*u); p60=(o_[0]+6*u,o_[1]-12*u*math.sin(math.pi/3)); 
f=path(f'M{o_[0]} {o_[1]}H{o_[0]+12*u}A{12*u} {12*u} 0 0 0 {p60[0]:.1f} {p60[1]:.1f}Z',SA,L,2.6)+ci(*cc,4*u,'#fff',M,2.6)+ci(*cc,3.5,M)+ang(o_,0,60,24,'60°',44)+tx(o_[0]-13,o_[1]+7,'O',15)+tx(o_[0]+12*u+13,o_[1]+7,'A',15)+tx(p60[0],p60[1]-9,'B',15)+tx(o_[0]+6*u,o_[1]+19,'12',14,G)
assert abs(math.dist(cc,o_)/u+4-12)<1e-9
a('O merkezli, 12 birim yarıçaplı ve merkez açısı 60° olan AOB daire diliminin içine; [OA], [OB] ve AB yayına teğet olan bir çember çizilmiştir.','Buna göre, sarı boyalı bölgelerin alanları toplamı kaç birimkaredir?',['$4\\pi$','$6\\pi$','$8\\pi$','$9\\pi$','$10\\pi$'],[4,6,8,9,10].index(144//6-16),S(290,232,f))
# 36  dik köşegenler: taban a+c=15, h=12*9/15
hh=F(108,15); u=20; AB_,DC_=9.6,5.4; xd=0
# A(0,0), C: |AC|=12, y=h ; B(ab,0), D=(bd)
hy=7.2; cxx=math.sqrt(144-hy*hy); dx9=math.sqrt(81-hy*hy); ab=9.9; dc=15-ab; pA,pB,pC,pD=(0,0),(ab,0),(cxx,hy),(ab-dx9,hy)
assert abs(pC[0]-pD[0]-(15-ab))<1e-9
u=22; w=lambda p:(60+p[0]*u,190-p[1]*u); A1,B1,C1,D1=map(w,(pA,pB,pC,pD)); kk=kes(A1,C1,B1,D1)
f=pg([A1,B1,C1,D1],TA,L,2.4)+ln(*A1,*C1,M,2.6)+ln(*B1,*D1,PE,2.6)+rt(kk,A1,B1)+tx(A1[0]-13,A1[1]+6,'A',15)+tx(B1[0]+13,B1[1]+6,'B',15)+tx(C1[0]+13,C1[1],'C',15)+tx(D1[0]-13,D1[1],'D',15)+tx(A1[0]+(kk[0]-A1[0])*.5-12,A1[1]+(kk[1]-A1[1])*.5-6,'12',15,M)+tx(B1[0]+(kk[0]-B1[0])*.45+14,B1[1]+(kk[1]-B1[1])*.45,'9',15,PE)
a('ABCD bir yamuk, $[AB]\\parallel[DC]$ ve $[AC]\\perp[BD]$’dir. Köşegen uzunlukları $|AC|=12$ birim ve $|BD|=9$ birimdir.'.replace('\\parallel','\\parallel '),'Buna göre, yamuğun yüksekliği kaç birimdir?',['6','$\\dfrac{32}{5}$','$\\dfrac{34}{5}$','7','$\\dfrac{36}{5}$'],[6,F(32,5),F(34,5),7,F(36,5)].index(hh),S(340,212,f))
# 37
def kap(x0,w_,h0,lev):
    dx,dy=22,14
    return rc(x0,176-lev,w_,lev,'#a9d3f7','none',0)+pg([(x0+w_,176),(x0+w_+dx,176-dy),(x0+w_+dx,176-dy-lev),(x0+w_,176-lev)],'#7fb9ec','none',0)+pg([(x0,176-lev),(x0+w_,176-lev),(x0+w_+dx,176-lev-dy),(x0+dx,176-lev-dy)],'#cfe7fb','#5a9bd0',1.2)+rc(x0,176-h0,w_,h0,'none',L,2.2)+path(f'M{x0} {176-h0}l{dx} {-dy}h{w_}v{h0}l{-dx} {dy}M{x0+w_} {176-h0}l{dx} {-dy}',s=L,k=2.2)
u=13; o_=(290,176); r2=math.sqrt(.5)*u
bl=lambda p,q:(o_[0]+(p-q)*-r2*1 if 0 else o_[0]-p*r2+q*r2,o_[1]-p*r2-q*r2)   # p: taban (6), q: yan yüz (10)
# taban köşesi yerde; yan yüz yatayla 45° (sağa yukarı), taban sola yukarı
c1,c2,c3,c4=bl(0,0),bl(6,0),bl(6,10),bl(0,10); su=bl(6,4)
assert abs(su[1]-c4[1])<1e-9
f=kap(50,6*u,10*u,10*u)+tx(36,176-5*u,'10',14,G)+tx(50+3*u,193,'6',14,G)+tx(50+6*u+18,183,'6',14,G)+ln(220,176,400,176,'#777',2)+pg([c1,c2,su,c4],'#a9d3f7','none',0)+ln(*su,*c4,'#5a9bd0',1.6)+ln(*c4,*c1,L,2.4)+ln(*c1,*c2,L,2.4)+ln(*c2,*c3,L,2.4)+ln(*c3,*c4,GR,1.5,'5 4')+ang(o_,0,45,30,'45°',50)+kap(450,6*u,10*u,7*u)+dim(436,176-7*u,436,176,'?',-13,5,PE)+tx(100,218,'Şekil 1',14)+tx(300,218,'Şekil 2 (yandan)',14)+tx(500,218,'Şekil 3',14)
a('Taban ayrıtı 6 birim, yüksekliği 10 birim olan kare dik prizma biçimindeki üstü açık kap ağzına kadar su doludur (Şekil 1). Kap, bir taban ayrıtı etrafında, yan yüzü yatayla 45°’lik açı yapana kadar eğiliyor ve bir miktar su dökülüyor (Şekil 2). Sonra kap yeniden düz konuma getiriliyor (Şekil 3).','Buna göre, son durumda kaptaki suyun yüksekliği kaç birimdir?',['6','7','$\\dfrac{15}{2}$','8','9'],[6,7,7.5,8,9].index(10-6/2),S(565,226,f))
# 38
X=lambda v:70+v*38; Y_=lambda v:206-v*28; Cq=(0,8/3); assert abs((3*0+4*8/3-24)/-5-8/3)<1e-9
Dq=(0+3*(8/3)/5,8/3+4*(8/3)/5); assert abs(3*Dq[0]+4*Dq[1]-24)<1e-9
f=pg([(X(0),Y_(6)),(X(0),Y_(8/3)),(X(Dq[0]),Y_(Dq[1]))],SA,'none',0)+eks(70,206,40,420,222,8,False)+tx(58,222,'O',13)+ln(X(-.8),Y_(6.6),X(8.8),Y_(-.6),M,2.8)+ln(X(-.9),Y_(8/3+.3),X(8.9),Y_(-.3),PE,2.6)+ln(X(0),Y_(8/3),X(Dq[0]),Y_(Dq[1]),Y,2.6)+''.join(ci(X(p),Y_(q),4.5,L) for p,q in((0,6),(0,8/3),Dq,(8,0)))+tx(X(0)-14,Y_(6)+12,'B',15)+tx(X(0)-14,Y_(8/3)+16,'C',15)+tx(X(Dq[0])+6,Y_(Dq[1])-10,'D',15)+tx(X(8)+4,Y_(0)-12,'A',15)+tx(X(4),Y_(4.1),'3x + 4y = 24',14,M,'start')+tx(X(3.4),Y_(.75)+4,'d',16,PE)
cD=(Y_(Dq[1]));f+=rt((X(Dq[0]),Y_(Dq[1])),(X(0),Y_(8/3)),(X(8),Y_(0)))
n=sh([(0,6),Cq,Dq])
a('Dik koordinat düzleminde $3x+4y=24$ doğrusu $x$ eksenini A, $y$ eksenini B noktasında kesmektedir. OAB açısının açıortayı olan $d$ doğrusu $y$ eksenini C noktasında kesmektedir. C noktasından AB doğrusuna inilen dikmenin ayağı D noktasıdır.','Buna göre, BCD üçgeninin alanı kaç birimkaredir?',['$\\dfrac43$','$\\dfrac53$','2','$\\dfrac73$','$\\dfrac83$'],[i for i,v in enumerate((4/3,5/3,2,7/3,8/3)) if abs(v-n)<1e-9][0],S(440,228,f))
# 39  d: (x,y)->(-y,x): y=2x+4 -> d: x=-y'... 
ds=solve([symbols('y')-2*x-4,-x-2*symbols('y')-4],[x,symbols('y')]); n=R(1,2)*abs(-2-(-4))*abs(ds[symbols('y')])
X=lambda v:250+v*44; Y_=lambda v:140-v*26
f=eks(250,140,40,330,206,8,False)+tx(262,156,'O',13)+ln(X(-2.9),Y_(-1.8),X(.12),Y_(4.24),M,3)+tx(X(.35),Y_(3.3)-8,'y = 2x + 4',14,M,'start')+tx(X(-2)+8,155,'−2',13)+tx(X(0)-14,Y_(4)-2,'4',13)+ci(X(-2),140,4.5,L)+ci(X(0),Y_(4),4.5,L)+path(f'M{X(.0)+34} 140A34 34 0 0 0 250 106',s=T,k=2)+pg([(250,106),(261,101),(261,112)],T,T,1)+tx(286,112,'90°',13,G)
a('Dik koordinat düzleminde $y=2x+4$ doğrusu orijin etrafında, saat yönünün tersine 90° döndürüldüğünde $d$ doğrusu elde ediliyor.','Buna göre, $y=2x+4$ doğrusu, $d$ doğrusu ve $x$ ekseni arasında kalan üçgensel bölgenin alanı kaç birimkaredir?',['$\\dfrac45$','1','$\\dfrac65$','$\\dfrac85$','2'],[R(4,5),1,R(6,5),R(8,5),2].index(n),S(400,212,f))
# 40
u=17; q0=lambda p,q:(60+p*u,200-q*u)
f=eks(60,200,34,290,222,6,False)+tx(50,217,'O',13)+ci(*q0(5,5),5*u,'rgba(30,63,216,.08)',M,2.6)+ci(*q0(1,1),u,'rgba(255,138,31,.25)',G,2.4)+ci(*q0(5,5),3.5,M)+ci(*q0(1,1),2.5,G)+ci(*q0(2,1),4.5,L)+tx(q0(2,1)[0]+10,q0(2,1)[1]+8,'P(2, 1)',14,L,'start')
r=[v for v in range(1,20) if (2-v)**2+(1-v)**2==v*v]; assert r==[1,5]
a('Dik koordinat düzleminin birinci bölgesinde, her iki eksene de teğet olan ve $P(2,1)$ noktasından geçen iki farklı çember çizilmiştir.','Buna göre, bu çemberlerin merkezleri arasındaki uzaklık kaç birimdir?',['4','$3\\sqrt2$','5','$4\\sqrt2$','6'],3 if r[1]-r[0]==4 else -1,S(310,226,f))
if __name__=='__main__': E.build()
